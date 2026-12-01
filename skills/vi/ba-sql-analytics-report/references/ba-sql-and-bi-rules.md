# Mẫu Truy vấn SQL Chẩn đoán cho ITBA & Quy tắc Quản trị Đặc tả Báo cáo BI

## 1. Bốn Mẫu SQL Chẩn đoán Cốt lõi Mọi ITBA Thực chiến Cần Nắm Vững

### Mẫu 1: Phát hiện Bản ghi Mồ côi (`LEFT JOIN ... IS NULL`)
- **Ứng dụng:** Tìm giao dịch phát sinh nhưng thiếu mã khách hàng CIF gốc, bút toán thanh toán thiếu đơn hàng đầu nguồn, hoặc tài khoản mở xong nhưng thiếu hồ sơ KYC.
- **Vì sao CẤM dùng `NOT IN`:** Trong chuẩn SQL, `WHERE child.parent_id NOT IN (SELECT id FROM parent)` sẽ trả về tập rỗng (`0` dòng) ngay lập tức nếu cột `parent.id` có chứa dù chỉ một giá trị `NULL`. Luôn dùng `LEFT JOIN ... WHERE p.id IS NULL` hoặc `NOT EXISTS`.

### Mẫu 2: Phát hiện Trùng lặp Khóa Nghiệp vụ (`ROW_NUMBER() OVER (PARTITION BY ...)`)
- **Ứng dụng:** Bóc tách giao dịch bị trừ tiền hai lần, hồ sơ trùng số CCCD, hoặc webhook đối tác gọi lặp khi thiếu kiểm soát `Idempotency`.
- **Quy tắc:** Phân vùng (`PARTITION BY`) theo **khóa nghiệp vụ tự nhiên** (`national_id`, `idempotency_key`, `partner_txn_ref`) và sắp xếp tất định (`ORDER BY created_at ASC, id ASC`) để Vận hành biết chính xác dòng nào là bản gốc (`rn = 1`) và dòng nào là bản trùng (`rn > 1`).

### Mẫu 3: Khảo sát Tỷ lệ NULL & Thời gian Treo Trạng thái (`Stuck Aging`)
- **Ứng dụng:** Đánh giá độ sạch dữ liệu trước khi migrate hoặc khoanh vùng sự cố (VD: có bao nhiêu lệnh chi hộ đang kẹt `PENDING` quá `15 phút`?).
- **Quy tắc:** Gom nhóm một lần bằng biểu thức có điều kiện (`SUM(CASE WHEN ... THEN 1 ELSE 0 END)`) đi kèm bộ lọc khoảng thời gian có đánh index (`WHERE created_at >= ... AND created_at < ...`).

### Mẫu 4: Đối soát Tài chính Đa chiều (Gom nhóm trước bằng CTE + `DECIMAL`)
- **Ứng dụng:** Đối soát `T+1` giữa Bảng Giao dịch Kênh số vs. Bút toán Sổ cái Core Banking vs. File Thanh toán Bù trừ của Đối tác chuyển mạch.
- **Quy tắc bắt buộc:**
  1. Quy đổi mọi mốc thời gian về đúng **múi giờ chốt sổ nghiệp vụ** (VD: `UTC+07:00` / `Asia/Ho_Chi_Minh`).
  2. Gom nhóm từng nguồn về độ mịn `1 dòng / khóa đối soát` bên trong từng CTE độc lập *trước khi* `JOIN` — triệt tiêu hoàn toàn lỗi nhân bản dòng `1:N`.
  3. Ép kiểu tiền tệ sang `DECIMAL(18,2)` (hoặc `DECIMAL(18,0)` với VND), bọc `COALESCE(..., 0)` trước khi trừ chênh lệch và phân loại mã lệch (`MISSING_IN_CORE`, `MISSING_IN_PARTNER`, `AMOUNT_MISMATCH`, `MATCHED`).

---

## 2. Bảy Thuộc tính Bắt buộc Khi Đặc tả `RPT-xx` & `KPI-xx`

| # | Thuộc tính | Đặc tả Mơ hồ (Gây lỗi nghiệm thu) | Đặc tả Chuẩn ITBA Thực chiến |
| :-: | :--- | :--- | :--- |
| 1 | **Công thức & Chống chia cho 0** | *"Tỷ lệ thành công = đơn thành công / tổng đơn"* | `ROUND(100.0 * COUNT(CASE WHEN status = 'SETTLED' THEN 1 END) / NULLIF(COUNT(CASE WHEN status IN ('SETTLED','FAILED') THEN 1 END), 0), 2)` — loại trừ `DRAFT` và tài khoản test. |
| 2 | **Cột Mốc Thời gian Neo** | *"Lọc theo ngày giao dịch"* | Lọc cố định theo `posting_date` (ngày hạch toán Core), KHÔNG lọc theo `created_at` hay `updated_at`. |
| 3 | **Giờ Khóa sổ & Múi giờ** | *"Báo cáo đối soát ngày T+1"* | Chốt snapshot lúc `00:30 UTC+07:00`, bao phủ `posting_date` từ `00:00:00.000` đến `23:59:59.999 UTC+07:00` sau khi job `JOB_EOD_GL` hoàn tất. |
| 4 | **Nguồn dữ liệu & Độ trễ SLA** | *"Lấy từ DB hệ thống"* | Đọc từ `analytics_replica` (`T+0`, độ trễ `<= 60 giây`) hoặc `dwh_gold.fact_settlement` (`T+1` phục vụ Kế toán ký duyệt). |
| 5 | **Độ chính xác & Làm tròn** | *"Hiển thị số tiền VND / USD"* | `DECIMAL(18,0)` cho VND, `DECIMAL(18,2)` cho USD; làm tròn `HALF_UP` **sau khi** cộng tổng để dòng Tổng cộng khớp `100%` với chi tiết (`sai số = 0.00`). |
| 6 | **Phân quyền RBAC & Che mờ PII** | *"Vận hành và Kế toán đều xem được"* | `Branch_Ops` chỉ thấy chi nhánh phụ trách, che số CCCD `079******412`; `Finance_Recon` thấy toàn hàng, che SĐT khách hàng khi xuất file. |
| 7 | **Phân trang & Trần Xuất file** | *"Cho phép xuất ra Excel"* | Giao diện phân trang `50 dòng/trang`; xuất trực tiếp `.xlsx`/`.csv` tối đa `<= 10.000 dòng` và `<= 31 ngày`; vượt ngưỡng đẩy xử lý ngầm kèm ghi log kiểm toán `AUD_RPT_EXPORT`. |

---

## 3. Các Lỗi Nghiệp vụ Báo cáo & SQL Nghiêm trọng Cần Chặn Ngay

1. **Dùng kiểu `FLOAT` / `REAL` / `DOUBLE` cho tiền tệ:** Số thực nhị phân chuẩn IEEE-754 không biểu diễn chính xác `0.01`, khi cộng dồn hàng triệu bút toán phí sẽ sinh chênh lệch làm rớt nghiệm thu Kế toán.
2. **Nối bảng gây nhân bản (`Fan-Out Join`):** Tính `SUM(orders.total_amount)` sau khi nối trực tiếp bảng `order_items` và `payment_attempts` làm tổng doanh thu bị nhân gấp nhiều lần.
3. **Trôi ngày lúc nửa đêm do lệch múi giờ:** CSDL lưu `UTC` nhưng truy vấn `DATE(created_at) = '2026-05-01'` không quy đổi `UTC+07:00` khiến mọi giao dịch từ `00:00` đến `06:59` sáng giờ Việt Nam bị đẩy lùi về ngày hôm trước.
4. **Đọc cột trạng thái biến động cho báo cáo chốt kỳ `T+1`:** Nếu báo cáo tháng trước truy vấn trực tiếp cột `status` hiện hành, khi tháng này phát sinh hoàn tiền (chargeback), số liệu báo cáo tháng trước đã ký duyệt sẽ tự động nhảy số.
