# ĐẶC TẢ BÁO CÁO VẬN HÀNH / BI & TỪ ĐIỂN CÔNG THỨC KPI

- **Dự án / Phân hệ:** `<Tên dự án>`
- **Phiên bản tài liệu:** `v1.0 (Bản nháp)`
- **Người lập (BA):** `<Họ tên BA>`
- **Đơn vị khai thác:** `<Tài chính Kế toán / Vận hành / Kinh doanh / Ban Giám đốc>`

---

## 1. Tổng quan & Quản trị Báo cáo (`RPT-xx`)

| Mã Báo cáo | Tên Báo cáo | Độ mịn (1 Dòng Đại diện cho) | Độ tươi & Giờ Khóa sổ (Cut-Off) | Múi giờ | Nguồn Dữ liệu |
| :-: | :--- | :--- | :--- | :---: | :--- |
| `RPT-01` | `<Tên báo cáo vận hành / đối soát>` | `<1 dòng / mã giao dịch hoặc tài khoản / ngày>` | `T+1` EOD Snapshot lúc `00:30` (`00:00:00–23:59:59` theo `posting_date`) | `UTC+07:00` (`Asia/Ho_Chi_Minh`) | `<Read Replica / Bảng DWH [CẦN XÁC NHẬN]>` |

---

## 2. Từ điển Công thức Chỉ số Đo lường (`KPI-xx`)

| Mã KPI | Tên Chỉ số | Công thức Chính xác (`Tử số / Mẫu số` & Quy tắc loại trừ) | Giờ Khóa sổ & Múi giờ | Kiểu Số & Quy tắc Làm tròn |
| :-: | :--- | :--- | :--- | :--- |
| `KPI-01` | `<Chỉ số tỷ lệ chính>` | **Tử số:** `<Điều kiện SQL chính xác cho tử số>`<br>**Mẫu số:** `NULLIF(<Tập mẫu số chuẩn>, 0)` — loại trừ trạng thái `CANCELLED`, `REVERSED` và tài khoản test nội bộ. | `T+1` EOD (`UTC+07:00`) | `DECIMAL(5,2)`, làm tròn `HALF_UP` (`0.01%`) |
| `KPI-02` | `<Tổng giá trị quyết toán / chênh lệch>` | **Công thức:** `SUM(CAST(COALESCE(settled_amount, 0) AS DECIMAL(18,2)))` với `status = 'SETTLED'` trong khung ngày hạch toán `posting_date`. | `T+1` EOD (`UTC+07:00`) | `DECIMAL(18,2)`, `HALF_UP` (Dung sai = `0.00`) |

---

## 3. Ánh xạ Trường Hiển thị, Bộ lọc & Quy tắc Che mờ Dữ liệu

| STT | Tên Cột Giao diện | Bảng.Cột Nguồn | Quy tắc Biến đổi / Định dạng | Quy tắc Che mờ PII |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Ngày hạch toán | `fact_txn.posting_date` | `YYYY-MM-DD` (`UTC+07:00`) | Nội bộ |
| 2 | Mã tham chiếu | `fact_txn.txn_ref` | Chuỗi chính xác, đánh index tìm kiếm | Nội bộ |
| 3 | Số tài khoản KH | `dim_cust.account_no` | Che các số giữa với vai trò ngoài Kế toán | `******1234` |
| 4 | Số tiền quyết toán | `fact_txn.settled_amount` | `CAST(settled_amount AS DECIMAL(18,2))` | Theo phân quyền |

- **Rào chắn Bộ lọc Bắt buộc:** Bắt buộc chọn khoảng `posting_date` (mặc định `T-1`, giới hạn truy vấn trực tiếp tối đa `31 ngày`).

---

## 4. Phân quyền RBAC, Trần Xuất File & Nhật ký Kiểm toán
- **Phân quyền dòng dữ liệu:**
  - `OPS_VIEWER`: Chỉ xem dữ liệu thuộc `branch_code` / `channel_code` được gán; tự động che mờ PII.
  - `FINANCE_RECON`: Xem toàn hệ thống để đối soát sổ cái GL; vẫn che mờ thông tin định danh khách hàng khi xuất file trừ khi có phê duyệt đặc biệt (`[CẦN XÁC NHẬN]`).
- **Quy định Xuất CSV / XLSX:**
  - Xuất đồng bộ trực tiếp trên giao diện: Tối đa `<= 10.000 dòng`.
  - Xuất bất đồng bộ qua hàng đợi ngầm (`10.001 .. 500.000 dòng`): Sinh đường dẫn tải mã hóa có hiệu lực trong `24 giờ`.
  - Mọi thao tác xuất báo cáo đều ghi log bất biến `REPORT_EXPORT` (`actor_id`, `report_id`, `filters`, `row_count`, `timestamp`).

---

## 5. Truy vấn SQL Tham chiếu Chuẩn cho Báo cáo

```sql
WITH daily_settled AS (
    SELECT
        t.posting_date,
        t.channel_code,
        COUNT(t.txn_ref) AS settled_count,
        SUM(CAST(COALESCE(t.settled_amount, 0) AS DECIMAL(18, 2))) AS total_settled_amount
    FROM fact_txn AS t
    WHERE t.posting_date >= DATE '2026-05-01'
      AND t.posting_date <= DATE '2026-05-31'
      AND t.status = 'SETTLED'
      AND t.is_test_account = FALSE
    GROUP BY t.posting_date, t.channel_code
)
SELECT
    posting_date,
    channel_code,
    settled_count,
    total_settled_amount
FROM daily_settled
ORDER BY posting_date DESC, channel_code ASC
LIMIT 1000;
```
