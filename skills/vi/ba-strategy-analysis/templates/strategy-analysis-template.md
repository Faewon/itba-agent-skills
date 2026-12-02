# Đặc tả Phân tích Chiến lược, BACCM & Chiến lược Thay đổi

- **Tên dự án:** `<Tên dự án>`
- **Phiên bản:** `v1.0`

---

## 1. Khung BACCM™ (6 Khái niệm Cốt lõi)
- **Nhu cầu (Need):** Tỷ lệ khách hàng bỏ dở đăng ký cao và chi phí xử lý thủ công lớn.
- **Thay đổi (Change):** Chuyển dịch từ tiếp nhận giấy tại quầy sang tự phục vụ số hóa + Cổng vận hành 4 mắt.
- **Giải pháp (Solution):** Ứng dụng di động eKYC, bộ OCR/Liveness tự động và Ops Portal phê duyệt 4 mắt.
- **Bên liên quan (Stakeholder):** Khách hàng cá nhân, Sponsor, Product Owner, Vận hành Ops, Tuân thủ, IT Core.
- **Giá trị (Value):** Hữu hình: giảm `65%` chi phí mở mới & rút thời gian `< 5 phút`; Vô hình: tăng mức độ tin cậy và sẵn sàng kiểm toán.
- **Bối cảnh (Context):** Môi trường tài chính chịu giám sát chặt về KYC/AML và bảo mật dữ liệu cá nhân PII.

---

## 2. Phân tích Hiện trạng & Nguyên nhân gốc (BABOK 6.1)
- **Hiện trạng (`CAP-01`):** Quy trình hồ sơ giấy mất 2 ngày làm việc, theo dõi thủ công trên bảng tính.
- **Phân tích Nguyên nhân gốc (5 Tại sao / 5 Whys):** Bỏ dở > 60% vì phải ra quầy -> phải ra quầy vì chưa có OCR/Liveness tự động -> duyệt chậm vì Ops thiếu hàng đợi kiểm soát 4 mắt.
- **Phân tích SWOT:**
  - **Điểm mạnh (Strengths):** Thương hiệu uy tín và hạ tầng Core Banking ổn định.
  - **Điểm yếu (Weaknesses):** Chuyển giao thủ công, thiếu nhật ký kiểm toán Ops.
  - **Cơ hội (Opportunities):** Thu hút khách hàng số 24/7 với chi phí thấp.
  - **Thách thức (Threats):** Đối thủ FinTech mở tài khoản 3 phút và chế tài AML ngày càng chặt.

---

## 3. Trạng thái Tương lai & Mức độ Sẵn sàng Doanh nghiệp (BABOK 6.2 & 6.4)
- **Trạng thái Tương lai (`OBJ-01`, `CAP-02`):** `>= 80%` xử lý tự động trong `< 5 phút`, `100%` Audit Log bất biến.
- **Đánh giá Mức độ Sẵn sàng Doanh nghiệp (Enterprise Readiness):** Văn hóa & Vận hành ở mức Trung bình (cần đào tạo SOP 4 mắt); Công nghệ & Tuân thủ ở mức Cao.

---

## 4. Chiến lược Thay đổi & Yêu cầu Chuyển đổi (`TRN-xx`)
- **`TRN-01` (Đào tạo):** Đào tạo và cấp chứng nhận quy trình 4 mắt + mã từ chối chuẩn cho 100% nhân sự Ops trước ngày Go-Live.
- **`TRN-02` (Chạy song song):** Duy trì kênh quầy dự phòng trong 30 ngày đầu sau Go-Live kèm đối soát hàng ngày.
