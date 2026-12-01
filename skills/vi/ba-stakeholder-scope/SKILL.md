---
name: ba-stakeholder-scope
description: >-
  Phân tích Stakeholder theo ma trận Power-Interest (4 nhóm), lập bảng Stakeholder Register 10 cột chuẩn ITBA,
  và chốt phạm vi dự án (In-Scope / Out-of-Scope, tách rõ App vs. Ops Portal).
  Dùng khi người dùng bắt đầu tiếp cận dự án mới, xác định các bên liên quan, làm Stakeholder Register,
  hoặc chốt scope ("stakeholder", "bên liên quan", "power interest", "phạm vi dự án", "in-scope", "out-of-scope").
---

# BA Stakeholder & Scope Analyst

## Mục tiêu & Ngữ cảnh
Giúp ITBA/BA xác định đầy đủ các bên liên quan, phân nhóm chiến lược tương tác theo **Ma trận Power – Interest**, và khoanh vùng phạm vi (**In-Scope / Out-of-Scope**) rõ ràng trước khi khảo sát sâu hay viết BRD.

Tham khảo quy chuẩn 10 cột tại [references/stakeholder-10-cols.md](./references/stakeholder-10-cols.md) và ví dụ đầu ra chuẩn tại [references/worked-example-ekyc.md](./references/worked-example-ekyc.md).

## Quy trình thực hiện

1. **Đọc bối cảnh & phân loại Stakeholder (Primary / Secondary / Key):**
   - Liệt kê toàn bộ nhóm liên quan: Sponsor/Ban lãnh đạo, PO/Nghiệp vụ, Người dùng cuối (Khách hàng/Nhân viên), Vận hành (*Ops Portal*), IT/Hạ tầng/Tích hợp, Pháp chế/Tuân thủ/Bảo mật, Đối tác bên thứ 3 (nếu có).
   - Nếu thiếu thông tin cá nhân cụ thể, ghi `[CẦN XÁC NHẬN]` hoặc tạm bỏ cột `Tên` — **tuyệt đối không tự bịa tên người**.

2. **Đánh giá trên Ma trận Power – Interest (4 nhóm):**
   - Đối chiếu chi tiết chiến lược tại [references/stakeholder-10-cols.md](./references/stakeholder-10-cols.md).
   - **High Power – High Interest:** Họp *Elicitation* thường xuyên; xin phê duyệt trước mọi thay đổi lớn.
   - **High Power – Low Interest:** Báo cáo *high-level* định kỳ (VD: 2 tuần/lần); chỉ escalate khi bế tắc nghiêm trọng; tránh làm phiền chi tiết vụn vặt.
   - **Low Power – High Interest:** Khảo sát chi tiết để lấy *insight* thực tế; thống nhất giải pháp với họ trước khi trình cấp trên.
   - **Low Power – Low Interest:** Cập nhật vừa đủ, không bỏ quên hoàn toàn để tránh thành *"ngòi nổ tiềm ẩn"*.

3. **Xuất bảng `Stakeholder Register` 10 cột chuẩn:**
   - Đủ 10 cột: `STT | Tên | Vai trò | Phân loại | Nhu cầu | Mức độ ảnh hưởng | Mức độ quan tâm | Chiến lược quản lý | Tần suất trao đổi | Người thực thi chiến lược`.

4. **Khoanh vùng Scope (In-Scope / Out-of-Scope) & Tách kênh hệ thống:**
   - Tách rõ 2 bảng: **In-Scope (Giai đoạn hiện tại)** và **Out-of-Scope (Để giai đoạn sau / Không làm)**.
   - Với hệ thống có cả khách hàng và vận hành, **bắt buộc tách rõ phân hệ** (VD: **Mobile App / Web Khách hàng** vs. **Ops Portal nội bộ** gồm *Verify → Approve*, phân quyền, Audit Log).

5. **Quality Gate & Câu hỏi mở (Socratic Check):**
   - Tự rà soát theo mục *Anti-Patterns* bên dưới.
   - Kết thúc bằng mục **Câu hỏi cần làm rõ với khách hàng** cho mọi điểm đang gắn `[CẦN XÁC NHẬN]`.

## Anti-Patterns & Guardrails (Bắt buộc tránh)
- **KHÔNG điền stakeholder phía khách hàng vào cột `Người thực thi chiến lược`:** Cột này **chỉ** ghi thành viên đội dự án/team phát triển (`PM`, `BA`, `Tech Lead`), vì đây là người chủ động thực hiện chiến lược giao tiếp.
- **KHÔNG đặt lịch họp cứng vô nghĩa với bộ phận IT/Tích hợp:** Tần suất trao đổi với IT nên là **"Khi nào có nhu cầu"** (dày ở đầu dự án khi hỏi NFR/API và cuối dự án khi deploy/UAT), và phải có `Tech Lead` đi cùng `BA`.
- **KHÔNG bỏ quên nhóm Vận hành (*Ops*) và Pháp chế/Bảo mật:** Đặc biệt với domain FinTech/Banking/Healthcare.
- **KHÔNG gộp chung tính năng End-User với Ops Portal** trong cùng một danh sách không phân kênh.

## Đầu ra chuẩn
1. **Tóm tắt Ma trận Power – Interest** (4 nhóm).
2. **Bảng `Stakeholder Register` 10 cột** (Markdown table sẵn sàng copy sang Excel).
3. **Bảng Phân định Phạm vi (In-Scope vs. Out-of-Scope)** chia theo phân hệ.
4. **Danh sách `[CẦN XÁC NHẬN]` & Câu hỏi mở** trước khi chuyển sang skill `ba-meeting-minutes` hoặc `ba-brd-writer`.
