# Kế hoạch Tiếp cận, Quản trị BA & Kiến trúc Yêu cầu

- **Tên dự án:** `<Tên dự án>`
- **Phiên bản:** `v1.0`
- **Phương pháp tiếp cận BA:** `Kết hợp (Hybrid)` (`Dự báo / Thích nghi / Kết hợp`)

---

## 1. Phương pháp Tiếp cận BA (BABOK 3.1)
- **Lý do lựa chọn:** Áp dụng mô hình Kết hợp (Hybrid) — chốt đặc tả chặt chẽ cho quy định tuân thủ, ERD, API; triển khai lặp 2 tuần cho giao diện UI và User Story.

---

## 2. Quản trị BA & Phê duyệt (BABOK 3.3)
- **Ra quyết định & Phê duyệt:** Product Owner phê duyệt phạm vi MVP và UAT; Trưởng bộ phận Tuân thủ phê duyệt quy định pháp lý.
- **Kiểm soát thay đổi (Change Control):** Mọi thay đổi sau khi chốt baseline v1.0 phải lập `CR-xx` đánh giá 6 tầng trình CCB phê duyệt.

---

## 3. Quản lý Thông tin BA & Kiến trúc Yêu cầu (BABOK 3.4, 5.2, 7.4)
- **Phương pháp Truy vết (Traceability):** Duy trì ma trận RTM 2 chiều theo 4 quan hệ chuẩn BABOK (`Derive`, `Depends`, `Satisfy`, `Validate`).
- **Thuộc tính & Tái sử dụng:** Chuẩn hóa thuộc tính (`ID`, `Loại`, `Ưu tiên`, `Trạng thái`, `Chủ sở hữu`, `Phiên bản`) và lưu kho tái sử dụng các luật `BR-xx`, `NFR-xx`.
- **Kiến trúc Yêu cầu (Viewpoints):** Góc nhìn Chiến lược, Quy trình (BPMN), Hành vi (State/UC), Dữ liệu (ERD), Giao diện (SCR/API) và Phân quyền (RBAC).

---

## 4. Chỉ số Hiệu suất BA & Bài học Kinh nghiệm (BABOK 3.5)
- **Chỉ số KPI BA:** `100%` độ phủ truy vết `FR -> TC`, `0` lỗi Critical tại Gate 6, thời gian gửi MoM xác nhận `<= 48h`.
- **Bài học kinh nghiệm (Lessons Learned):** Họp đánh giá 30 phút sau Gate 2, Gate 4 và giai đoạn Đánh giá Giải pháp sau Go-Live.
