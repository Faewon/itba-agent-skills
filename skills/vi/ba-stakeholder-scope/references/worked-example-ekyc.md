# Ví dụ mẫu chuẩn: Stakeholder Register & Scope (Dự án Mở tài khoản eKYC)

> Ví dụ minh họa Ma trận Power–Interest, bảng Stakeholder Register 10 cột và phân định phạm vi App vs. Ops Portal cho bài toán Ngân hàng số.

## 1. Tóm tắt Ma trận Power – Interest (4 nhóm)

| Nhóm Ma trận | Stakeholder thuộc nhóm | Chiến lược tiếp cận cốt lõi |
| :--- | :--- | :--- |
| **High Power – High Interest (Quản lý sát)** | Trưởng phòng Sản phẩm (PO), Pháp chế & Tuân thủ | Họp khảo sát & demo hàng tuần; gửi rà soát sớm Business Rules & NFR bảo mật trước khi đóng băng BRD |
| **High Power – Low/Medium Interest (Giữ hài lòng)** | Giám đốc Khối Ngân hàng số (Sponsor), Bộ phận IT / Core Banking | Báo cáo tóm tắt 1 trang 2 tuần/lần cho Sponsor; làm việc "Khi nào có nhu cầu" cùng Tech Lead với đội IT |
| **Low Power – High Interest (Cập nhật thường xuyên)** | Chuyên viên Vận hành / Hậu kiểm (Ops), Khách hàng cá nhân | Khảo sát sâu các ca ngoại lệ trên Ops Portal và chạy UAT nhóm nhỏ cho người dùng cuối |
| **Low Power – Low Interest (Theo dõi định kỳ)** | Bộ phận Lễ tân / Hướng dẫn tại quầy | Gửi tài liệu hướng dẫn ngắn trước Go-live để nắm thông tin hỗ trợ khách hàng vãng lai |

## 2. Bảng Stakeholder Register (10 cột)

| STT | Tên | Vai trò | Phân loại | Nhu cầu | Mức độ ảnh hưởng | Mức độ quan tâm | Chiến lược quản lý | Tần suất trao đổi | Người thực thi chiến lược |
| :-: | :--- | :--- | :---: | :--- | :---: | :---: | :--- | :--- | :---: |
| 1 | `[CẦN XÁC NHẬN]` | Giám đốc Khối Ngân hàng số (Sponsor) | Key | Tăng trưởng CASA, giảm chi phí mở tài khoản tại quầy, đảm bảo tiến độ Go-live | Cao | Trung bình / Thấp | Báo cáo *high-level* ngắn gọn (1 trang) về KPI, tiến độ, rủi ro lớn; chỉ escalate khi cần duyệt ngân sách/chính sách | 2 tuần / lần | PM |
| 2 | `[CẦN XÁC NHẬN]` | Trưởng phòng Sản phẩm (Product Owner) | Key | Ra mắt luồng eKYC mượt < 3 phút, tỉ lệ hoàn tất (conversion) cao | Cao | Cao | Họp *Elicitation* & demo prototype thường xuyên; xin sign-off trước mọi thay đổi scope/BR | Hàng tuần | BA, PM |
| 3 | `[CẦN XÁC NHẬN]` | Chuyên viên Vận hành / Hậu kiểm (Ops) | Primary | Tra cứu hồ sơ nhanh theo CCCD/SĐT, duyệt tay rõ ràng (*Verify → Approve*), giảm thao tác thừa | Thấp | Cao | Khảo sát sâu các ca ngoại lệ (ảnh mờ, sai OCR, nghi ngờ giả mạo); thống nhất luồng Ops Portal trước khi trình PO | Hàng tuần (giai đoạn phân tích) | BA |
| 4 | `[CẦN XÁC NHẬN]` | Pháp chế & Tuân thủ (Compliance/Risk) | Key | Tuân thủ quy định định danh điện tử (hạn mức giao dịch, lưu trữ log, chống giả mạo Liveness) | Cao | Cao | Gửi sớm danh sách Business Rules & NFR bảo mật để rà soát trước khi chốt BRD | Theo mốc (Milestone Review) | BA, PM |
| 5 | `[CẦN XÁC NHẬN]` | Bộ phận IT / Core Banking & Đối tác eKYC | Primary | Đảm bảo API ổn định, rõ ràng đặc tả tích hợp, tải CCU và xử lý lỗi timeout/retry | Cao | Trung bình | Phối hợp trực tiếp giữa `BA + Tech Lead`; trao đổi tập trung đầu dự án (NFR/API) và cuối dự án (SIT/Deploy) | **Khi nào có nhu cầu** | Tech Lead, BA |
| 6 | Khách hàng cá nhân | Người dùng cuối (End-User) | Primary | Mở tài khoản nhanh trên điện thoại, ít bước, phản hồi lỗi chụp ảnh dễ hiểu | Thấp | Cao | Thu thập qua khảo sát hành vi / UAT thử nghiệm nhóm nhỏ | Giai đoạn Discovery & UAT | BA, PM |

## 3. Phân định Phạm vi (In-Scope vs. Out-of-Scope)

| Phân hệ | In-Scope (Phase 1 — Trong phạm vi) | Out-of-Scope (Phase sau — Ngoài phạm vi) |
| :--- | :--- | :--- |
| **Mobile App (Khách hàng)** | Nhập SĐT + OTP, chụp CCCD gắn chip + OCR, xác thực khuôn mặt (Liveness), kiểm tra/bổ sung thông tin, chọn số tài khoản, ký hợp đồng điện tử, xem trạng thái hồ sơ | Mở tài khoản cho người nước ngoài/doanh nghiệp; phát hành thẻ vật lý giao tận nhà; gọi Video Call KYC |
| **Ops Portal (Vận hành)** | Tra cứu hồ sơ theo Họ tên / SĐT / CCCD / Trạng thái / Khoảng ngày; luồng hậu kiểm **Verify → Approve / Reject** kèm lý do chuẩn hóa; xem Audit Log | Tích hợp báo cáo BI nâng cao; cấu hình động biểu phí/hạn mức theo chiến dịch marketing |

## 4. Câu hỏi mở (`[CẦN XÁC NHẬN]`)
- `OQ-01`: `[CẦN XÁC NHẬN]` Xác nhận danh tính cụ thể của Sponsor, Product Owner, Trưởng nhóm Vận hành, đầu mối Pháp chế và đầu mối IT Core Banking.
- `OQ-02`: `[CẦN XÁC NHẬN]` Xác nhận hạn mức giao dịch ngày/tháng tối đa cho tài khoản eKYC trước khi định danh quầy.
