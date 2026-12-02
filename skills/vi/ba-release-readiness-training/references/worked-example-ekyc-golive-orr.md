# Ví dụ Thực tế: Sẵn sàng Go-Live eKYC Ngân hàng số (`ORR-01`..`ORR-03`)

- **`ORR-01` (Canary & Kill-Switch):** Mở cờ `ekyc_v2_enabled` (`5%` nội bộ Ngày 1 -> `25%` Ngày 3 -> `100%` Ngày 7); tắt cờ ngay nếu lỗi OCR `> 3%`.
- **`ORR-02` (SOP & Đào tạo):** 40 chuyên viên vận hành hoàn tất thực hành sandbox 3 giờ (`100%` đạt).
- **`ORR-03` (Hypercare 14 ngày):** Trực chiến `08:00–22:00`, phản hồi `P1 <= 15 phút`, leo thang L1 -> L2 -> L3.
