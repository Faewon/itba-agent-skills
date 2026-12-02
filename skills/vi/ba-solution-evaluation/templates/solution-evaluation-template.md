# Báo cáo Đánh giá Giải pháp & Hiện thực hóa Giá trị sau Go-Live (BABOK Chương 8)

- **Tên giải pháp:** `<Tên giải pháp>`
- **Kỳ đánh giá:** `90 ngày sau Go-Live`

---

## 1. Phân tích Hiệu suất theo Thẻ Điểm Cân bằng (BABOK 8.1, 8.2 & 10.3)

| Mã KPI | Chiều Thẻ Điểm Cân bằng | Chỉ số đo lường | Mục tiêu | Thực tế | Chênh lệch | Xu hướng |
| :-: | :--- | :--- | :---: | :---: | :---: | :---: |
| `KPI-01` | Tài chính | Chi phí mở mới mỗi tài khoản kích hoạt | `$4.00` | `$4.40` | `+$0.40` | Cải thiện |
| `KPI-02` | Khách hàng | Tỷ lệ hoàn tất eKYC trực tuyến | `>= 80%` | `74%` | `-6.0%` | Đi ngang |
| `KPI-03` | Quy trình nội bộ | Thời gian duyệt tay 4 mắt (p95) | `< 15 phút` | `11 phút` | `-4 phút (Đạt)` | Ổn định |
| `KPI-04` | Học hỏi & Phát triển | Tỷ lệ nhân sự Ops đạt chứng chỉ SOP 4 mắt | `100%` | `96%` | `-4.0%` | Tăng |

---

## 2. Giới hạn Giải pháp (`SLIM-xx` — BABOK 8.3)
- **`SLIM-01`:** Màn hình chụp giấy tờ chưa cảnh báo lóa sáng, gây 11% lượt chụp lại OCR trên thiết bị Android cũ.

---

## 3. Giới hạn Doanh nghiệp (`ELIM-xx` — BABOK 8.4)
- **`ELIM-01`:** Cơ chế thưởng chi nhánh chỉ ghi nhận tài khoản mở tại quầy, làm giảm động lực giới thiệu khách dùng App.

---

## 4. Khuyến nghị Hành động gia tăng Giá trị (BABOK 8.5)
- **Nguyên tắc Chi phí chìm (Sunk Cost):** Khoản đầu tư máy scan quầy cũ được xem là chi phí chìm, không làm ảnh hưởng quyết định tương lai.
- **`REC-01` (Bổ sung năng lực):** Mở `CR-02` thêm cảnh báo lóa sáng trên `SCR-01`.
- **`REC-02` (Thay đổi tổ chức):** Đồng bộ KPI thưởng chi nhánh cho cả tài khoản mở qua App và **Ngừng vận hành** biểu mẫu giấy cũ.
