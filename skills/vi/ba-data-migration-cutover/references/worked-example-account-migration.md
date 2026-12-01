# Ví dụ Thực tế: Chuyển đổi Tài khoản & Số dư CASA Core Banking + Kịch bản Cutover Go-Live

- **Tên dự án:** Hiện đại hóa Sổ cái Tài khoản Thanh toán Bán lẻ (`Legacy Core v4` → `NextGen Core v9`)
- **Phiên bản:** `v1.0 (Baseline Ký duyệt)`
- **Tác giả (BA):** Principal Core Banking ITBA
- **Khung giờ Cutover mục tiêu:** `Chủ nhật, 2026-06-14 00:00 – 05:00 UTC+07:00` (`300 phút`)

---

## 1. Phạm vi Chuyển đổi, Chiến lược & Thứ tự Nạp
- **Chiến lược Cutover:** Nạp trước lịch sử tĩnh (`T-7 ngày`) + **Big-Bang Delta & Chốt số dư** trong khung bảo trì 5 giờ sáng Chủ nhật.
- **Tập dữ liệu trong phạm vi (`Target Live OLTP`):**
  - Toàn bộ khách hàng cá nhân (`cust_type = 'IND'`) có ít nhất 1 tài khoản CASA ở trạng thái `ACTIVE`, `DORMANT` hoặc `FROZEN` (`~1.240.000` tài khoản).
  - Tài khoản đã đóng (`status = 'C'`) từ ngày `2024-06-01` trở lại đây (phục vụ tra cứu sao kê 24 tháng, `~185.000` tài khoản).
- **Tập dữ liệu ngoài phạm vi (`Cold Archive`):**
  - Tài khoản đóng trước `2024-06-01` có số dư `0.00` (chuyển sang `dwh_cold_archive.legacy_casa`).
- **Thứ tự nạp theo phụ thuộc Khóa ngoại:**
  1. `STEP-L1`: Bảng tham chiếu Chi nhánh & Mã kế toán GL (`ref_branch`, `ref_product_gl`)
  2. `STEP-L2`: Hồ sơ Khách hàng đã khử trùng (`cif_customers`)
  3. `STEP-L3`: Tài khoản CASA & Số dư gốc/lãi dự thu (`casa_accounts`)
  4. `STEP-L4`: Các khoản Phong tỏa/Tạm giữ đang hiệu lực (`casa_account_holds`)

---

## 2. Bảng Ánh xạ Dữ liệu Nguồn–Đích (DMS — `MAP-xx`)

| Mã Map | Bảng.Cột Nguồn (`Kiểu`) | Bảng.Cột Đích (`Kiểu & Ràng buộc`) | Quy tắc Biến đổi & Ánh xạ Enum | Xử lý Null / Dữ liệu bẩn (`CLN-xx`) |
| :-: | :--- | :--- | :--- | :--- |
| `MAP-01` | `TBL_CIF.CIF_NO` (`CHAR(10)`) | `cif_customers.legacy_cif_no` (`VARCHAR(12) UNIQUE NOT NULL`) | `TRIM(CIF_NO)`; sinh khóa chính `UUIDv7` cho `customer_id`. | Khóa bắt buộc ở nguồn (`0` dòng null). |
| `MAP-02` | `TBL_CIF.ID_NUM` (`VARCHAR(20)`) | `cif_customers.national_id` (`VARCHAR(20) UNIQUE NULL`) | Xóa khoảng trắng/dấu gạch; giữ nguyên CCCD 12 số hoặc CMND 9 số cũ. | Theo `CLN-01`: Nếu trùng giữa 2 CIF thì gộp về CIF chính; nếu trống để `NULL` + bật `rekyc_lock = TRUE`. |
| `MAP-03` | `TBL_AC.ACCT_NO` (`CHAR(14)`) | `casa_accounts.account_no` (`VARCHAR(14) UNIQUE NOT NULL`) | Giữ nguyên 14 chữ số tài khoản để không hỏng mã VietQR khách hàng đang dùng. | Bắt buộc (`0` null); đặt `seq_acct_no` cao hơn dãy số cũ. |
| `MAP-04` | `TBL_AC.STAT_CD` (`CHAR(1)`) | `casa_accounts.status` (`VARCHAR(16) NOT NULL`) | `'A'->'ACTIVE'`, `'D'->'DORMANT'`, `'F'->'FROZEN'`, `'C'->'CLOSED'`. | Theo `CLN-02`: Mã `'9'` (nháp chưa kích hoạt, số dư `0.00`) đưa sang bảng cách ly. |
| `MAP-05` | `TBL_AC.CUR_BAL` (`NUMBER(18,2)`) | `casa_accounts.ledger_balance` (`DECIMAL(18,2) NOT NULL`) | Sao chép nguyên vẹn dấu phẩy tĩnh `CAST(CUR_BAL AS DECIMAL(18,2))`. | Dừng ngay batch ETL nếu phát sinh bất kỳ dòng `CUR_BAL IS NULL`. |
| `MAP-06` | `TBL_AC.HOLD_AMT` (`NUMBER(18,2)`) | `casa_accounts.hold_amount` (`DECIMAL(18,2) NOT NULL`) | `COALESCE(CAST(HOLD_AMT AS DECIMAL(18,2)), 0.00)`; tính `available_balance = ledger_balance - hold_amount`. | Xử lý trước Go-Live nếu `HOLD_AMT < 0` (`CLN-03`). |

---

## 3. Quy tắc Làm sạch & Cách ly Dữ liệu (`CLN-xx`)
- **`CLN-01` (Trùng CCCD trên nhiều CIF cũ):** Đã gộp `1.140` cặp CIF trùng trước `T-3`. Các trường hợp còn treo giữ `national_id` ở CIF chính, gán `NULL` + `rekyc_lock = TRUE` ở CIF phụ (bảo toàn nguyên vẹn số dư nhưng chặn ghi nợ cho tới khi xác minh tại quầy).
- **`CLN-02` (Tài khoản nháp mã `'9'` số dư `0.00`):** Cách ly `4.812` bản ghi vào `etl_quarantine_archive` có xác nhận của Khối Vận hành Bán lẻ.
- **`CLN-03` (Lỗi bảng mã tên tiếng Việt TCVN3):** Chuyển đổi tự động sang `UTF-8 NFC` in hoa chuẩn trước khi nạp.

---

## 4. Điểm Kiểm soát Đối soát Trước & Sau ETL (`REC-xx`)

| Mã đối soát | Hạng mục đối soát | Công thức đối soát chính xác | Ngưỡng cho phép | Đầu mối ký duyệt |
| :-: | :--- | :--- | :---: | :--- |
| `REC-01` | Đầy đủ số lượng bản ghi | `COUNT(Legacy TBL_AC trong phạm vi) - COUNT(CLN-02 Cách ly) = COUNT(Target casa_accounts)` theo trạng thái. | **`0` dòng** | Lead ITBA + ETL Lead |
| `REC-02` | Tổng số dư & Phong tỏa | `SUM(Legacy CUR_BAL) = SUM(Target ledger_balance)` và `SUM(HOLD_AMT) = SUM(hold_amount)` theo từng loại tiền. | **`0.00`** | Kế toán trưởng |
| `REC-03` | Tổng lãi dự thu cộng dồn | `SUM(Legacy ACCR_INT) = SUM(Target accrued_interest)` kiểu `DECIMAL(18,4)`. | **`0.0000`** | Kế toán + Nguồn vốn |
| `REC-04` | Kiểm thử 30 tài khoản mẫu | Kiểm tra truy vấn số dư, khóa phong tỏa và giao dịch thử 1.000 VND (đảo bút toán) trên `30` tài khoản đại diện. | `30 / 30 ĐẠT` | Vận hành + QA Lead |

---

## 5. Kịch bản Cutover Từng Phút & Cổng Go/No-Go (`UTC+07:00`)

| Bước | Khung giờ (`UTC+07:00`) | Nội dung thực hiện | Phụ trách | Tiêu chí hoàn thành |
| :-: | :---: | :--- | :--- | :--- |
| `CUT-01` | `00:00 – 00:20` | **Đóng băng dữ liệu (Data Freeze):** Bật màn hình bảo trì App/Web, tạm ngưng cổng Napas, dừng cron job, xả hàng đợi Kafka, chuyển DB Nguồn sang `READ ONLY`. | Infra Lead | `0` phiên ghi; lag hàng đợi = `0`. |
| `CUT-02` | `00:20 – 00:35` | **Chụp Baseline Trước ETL:** Chạy tính lãi cuối ngày hệ thống cũ và xuất biên bản tổng `REC-01..03` phía Nguồn. | Core DBA + Kế toán | Biên bản checksum gốc đã ký. |
| `CUT-03` | `00:35 – 02:35` | **Chạy Pipeline ETL:** Thực thi `STEP-L1..L4` (diễn tập thực tế `94 phút`), cập nhật lại `sequence` và `index`. | Data Migration Lead | Mọi job thoát mã `0`. |
| `CUT-04` | `02:35 – 03:20` | **Đối soát Sau ETL:** Chạy bộ SQL tự động so khớp `REC-01..03` với mốc `CUT-02`. | ITBA + Kế toán trưởng | Sai lệch dòng = `0`, tiền = `0.00`. |
| `CUT-05` | `03:20 – 03:50` | **Smoke UAT nội bộ (`REC-04`):** Kiểm thử whitelist trên Mobile App, Ops Portal và màn hình GL. | QA Lead + Vận hành | `30/30` kịch bản đạt; `0` lỗi Sev-1/2. |
| `CUT-06` | `03:50 – 04:05` | **Cổng Go / No-Go (Điểm không thể quay lui PoNR = `04:05`):** Biểu quyết bởi Giám đốc Dự án, Kế toán trưởng, Rủi ro và CIO. | Chỉ huy Cutover | Ký `GO` mở `CUT-07`; `NO-GO` kích hoạt `RBK-01..04`. |
| `CUT-07` | `04:05 – 05:00` | **Mở Kênh Giao dịch & Hypercare:** Trỏ API Gateway sang `NextGen Core v9`, mở lại Napas 24/7, gỡ banner bảo trì, giám sát 500 giao dịch thật đầu tiên. | Infra + War Room | Tỷ lệ lỗi `< 0.1%`. |

---

## 6. Điều kiện Kích hoạt & Kịch bản Quay lui (`Rollback Plan — RBK-xx`)
- **Điều kiện bắt buộc tuyên bố `NO-GO` / Kích hoạt quay lui (trước mốc `04:05` PoNR):**
  1. Phát sinh sai lệch số dư tài chính `<> 0.00` ở `REC-02` hoặc `REC-03` chưa giải trình được lúc `03:50`.
  2. Lỗi ETL kéo dài dự kiến vượt mốc `04:05` hoặc phát hiện lỗi `Sev-1` hiển thị sai số dư / bỏ lọt phong tỏa.
- **Các bước quay lui (`04:05 – 04:50 UTC+07:00`, quỹ dự phòng `45 phút`):**
  - `RBK-01` (`04:05–04:15`): Giữ nguyên màn hình bảo trì; cô lập cụm `NextGen Core v9` để điều tra log.
  - `RBK-02` (`04:15–04:25`): Giữ định tuyến API Gateway & Napas ở `Legacy Core v4`, chuyển DB Nguồn từ `READ ONLY` về `READ WRITE`.
  - `RBK-03` (`04:25–04:40`): Khởi động lại cron job hệ thống cũ và chạy 10 ca smoke test kiểm tra.
  - `RBK-04` (`04:40–04:50`): Gỡ màn hình bảo trì, phục hồi dịch vụ bình thường trên hệ thống cũ với `0` mất mát dữ liệu.
