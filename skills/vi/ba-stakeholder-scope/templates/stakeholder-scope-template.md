# PHÂN TÍCH STAKEHOLDER & XÁC ĐỊNH PHẠM VI DỰ ÁN (SCOPE)

- **Tên dự án:** `<Tên dự án>`
- **Phiên bản:** `v1.0 (Draft)`
- **Ngày lập:** `<YYYY-MM-DD>`
- **Người lập (BA):** `<Tên BA>`

---

## 1. Tóm tắt Ma trận Power – Interest (4 nhóm)

| Nhóm Power – Interest | Vai trò điển hình | Chiến lược tương tác & Phê duyệt |
| :--- | :--- | :--- |
| **High Power – High Interest (Quản lý sát)** | Product Owner, Trưởng khối nghiệp vụ, Pháp chế / Tuân thủ | Họp khảo sát (*Elicitation*) và demo thường xuyên; xin **phê duyệt (sign-off)** trước mọi thay đổi về scope hoặc luật nghiệp vụ |
| **High Power – Low Interest (Giữ hài lòng)** | Nhà tài trợ dự án (Sponsor), Ban Giám đốc | Báo cáo *high-level* ngắn gọn (1 trang) định kỳ 2 tuần/lần về KPI, tiến độ, rủi ro lớn; chỉ escalate khi vướng ngân sách/chính sách |
| **Low Power – High Interest (Cập nhật thường xuyên)** | Nhân viên Vận hành (Ops), CSKH, Người dùng cuối | Khảo sát sâu các ca ngoại lệ (*edge cases*) hàng ngày; thống nhất luồng Ops Portal trước khi trình lãnh đạo ký duyệt |
| **Low Power – Low Interest (Theo dõi định kỳ)** | Các bộ phận phụ trợ / liên quan gián tiếp | Gửi thông báo cập nhật tối thiểu theo mốc để tránh trở thành rào cản phát sinh lúc triển khai (Go-live) |

---

## 2. Bảng Stakeholder Register (10 cột chuẩn ITBA)

> **Rào chắn bắt buộc:** Nếu chưa rõ tên cá nhân, ghi `[CẦN XÁC NHẬN]` (tuyệt đối không tự bịa tên). Cột `Người thực thi chiến lược` **CHỈ** điền thành viên đội dự án (`PM`, `BA`, `Tech Lead`) — không bao giờ điền stakeholder phía khách hàng.

| STT | Tên | Vai trò | Phân loại | Nhu cầu | Mức độ ảnh hưởng | Mức độ quan tâm | Chiến lược quản lý | Tần suất trao đổi | Người thực thi chiến lược |
| :-: | :--- | :--- | :---: | :--- | :---: | :---: | :--- | :--- | :---: |
| 1 | `[CẦN XÁC NHẬN]` | Nhà tài trợ dự án (Sponsor) | Key | Đạt mục tiêu KPI kinh doanh, kiểm soát ngân sách và mốc Go-live | Cao | Thấp | Gửi báo cáo tóm tắt 1 trang về tiến độ & rủi ro lớn; chỉ escalate khi cần quyết sách cấp cao | 2 tuần / lần | PM |
| 2 | `[CẦN XÁC NHẬN]` | Product Owner / Trưởng nghiệp vụ | Key | Xây dựng đúng luồng nghiệp vụ cốt lõi, tối ưu tỷ lệ chuyển đổi | Cao | Cao | Họp *Elicitation* & review prototype hàng tuần; xin sign-off chính thức khi chốt scope/BR | Hàng tuần | BA, PM |
| 3 | `[CẦN XÁC NHẬN]` | Chuyên viên Vận hành / Hậu kiểm (Ops) | Primary | Tra cứu nhanh hồ sơ, luồng *Verify → Approve* rõ ràng, chuẩn hóa lý do từ chối, giảm thao tác tay | Thấp | Cao | Khảo sát chi tiết các ca ngoại lệ; thống nhất giao diện và phân quyền Ops Portal sớm | Hàng tuần (giai đoạn phân tích) | BA |
| 4 | `[CẦN XÁC NHẬN]` | Pháp chế, Tuân thủ & Bảo mật | Key | Đảm bảo quy định pháp lý, mã hóa PII, phân quyền RBAC, lưu vết Audit Log | Cao | Cao | Gửi rà soát sớm Business Rules (`BR-xx`) và NFR bảo mật trước khi đóng băng BRD | Theo mốc (Milestone Review) | BA, PM |
| 5 | `[CẦN XÁC NHẬN]` | Bộ phận IT / Hạ tầng & Tích hợp | Primary | Đặc tả API rõ ràng, chỉ tiêu tải CCU/SLA cụ thể, cơ chế timeout/retry | Cao | Trung bình | Phối hợp cặp `BA + Tech Lead`; trao đổi tập trung đầu dự án (NFR/API) và cuối dự án (SIT/Deploy) | Khi nào có nhu cầu | Tech Lead, BA |
| 6 | `[CẦN XÁC NHẬN]` | Người dùng cuối (Khách hàng) | Primary | Thao tác tự phục vụ đơn giản, phản hồi nhanh, thông báo lỗi dễ hiểu | Thấp | Cao | Thu thập pain-point hành trình trải nghiệm và kiểm thử UAT nhóm nhỏ | Discovery & UAT | BA |

---

## 3. Phân định Phạm vi Dự án theo Kênh (In-Scope vs. Out-of-Scope)

### 3.1. Trong phạm vi — In-Scope (Phase hiện tại)

| Phân hệ / Kênh hệ thống | Các chức năng thuộc phạm vi triển khai |
| :--- | :--- |
| **Phân hệ Khách hàng (Customer App / Web)** | Luồng tự phục vụ của người dùng cuối: đăng ký/tạo yêu cầu, kiểm tra hợp lệ, theo dõi trạng thái, nhận thông báo `[CẦN XÁC NHẬN]` |
| **Phân hệ Vận hành (Ops Portal nội bộ)** | Tra cứu đa tiêu chí, quy trình duyệt 4 mắt **Maker–Checker (Verify → Approve / Reject)**, phân quyền RBAC, lưu vết Audit Log bất biến `[CẦN XÁC NHẬN]` |
| **Tích hợp bên ngoài (Integrations)** | Các kết nối API bắt buộc phục vụ luồng cốt lõi Phase 1 `[CẦN XÁC NHẬN]` |

### 3.2. Ngoài phạm vi — Out-of-Scope (Để Phase sau / Không thực hiện)

| Phân hệ / Kênh hệ thống | Các hạng mục loại trừ hoặc dời sang giai đoạn sau | Lý do / Lộ trình dự kiến |
| :--- | :--- | :--- |
| **Phân hệ Khách hàng (Customer App / Web)** | Phân khúc khách hàng đặc thù hoặc kênh phụ chưa ưu tiên trong MVP `[CẦN XÁC NHẬN]` | Phase 2 |
| **Phân hệ Vận hành (Ops Portal nội bộ)** | Hệ thống báo cáo quản trị BI nâng cao, công cụ cấu hình chiến dịch động `[CẦN XÁC NHẬN]` | Phase 2 |

---

## 4. Câu hỏi mở & Điểm cần làm rõ (`[CẦN XÁC NHẬN]`)

| Mã | Nội dung cần xác nhận với khách hàng | Đầu mối phản hồi | Trạng thái |
| :-: | :--- | :--- | :---: |
| `OQ-01` | `[CẦN XÁC NHẬN]` Xác nhận danh sách nhân sự cụ thể cho các vai trò Sponsor, PO, Trưởng nhóm Ops, Pháp chế và đầu mối IT. | Sponsor / PM | Mở |
| `OQ-02` | `[CẦN XÁC NHẬN]` Xác nhận thẩm quyền ký nghiệm thu phạm vi (Scope Sign-off) giữa khối Nghiệp vụ và Pháp chế/Tuân thủ. | Product Owner | Mở |
