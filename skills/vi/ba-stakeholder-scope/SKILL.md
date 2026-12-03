---
name: ba-stakeholder-scope
description: >-
  Phân tích Stakeholder theo ma trận Power-Interest (4 nhóm), lập bảng Stakeholder Register 10 cột
  chuẩn ITBA và phân định phạm vi dự án In-Scope vs. Out-of-Scope tách rõ Customer App và Ops Portal.
  Kích hoạt khi khởi động dự án, xác định các bên liên quan hoặc chốt phạm vi ("bên liên quan",
  "stakeholder register", "power-interest", "phạm vi dự án", "in-scope", "out-of-scope").
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: discovery-elicitation
  sdlc_phase: phase-1-initiation
---

# BA Stakeholder & Scope Analyst

## Mục tiêu & Ngữ cảnh
Giúp ITBA xác định đầy đủ các bên liên quan, xây dựng chiến lược tương tác theo **Ma trận Power – Interest**, và khoanh vùng phạm vi (**In-Scope / Out-of-Scope**) rạch ròi theo phân hệ trước khi khảo sát sâu hoặc viết BRD.

### Bộ tài nguyên đi kèm (4-Pillar Kit)
- **Biểu mẫu đầu ra chuẩn:** [templates/stakeholder-scope-template.md](./templates/stakeholder-scope-template.md)
- **Quy chuẩn 10 cột & Ma trận Power–Interest:** [references/stakeholder-10-cols.md](./references/stakeholder-10-cols.md)
- **Ví dụ thực chiến eKYC:** [references/worked-example-ekyc.md](./references/worked-example-ekyc.md)
- **Script kiểm chứng tự động:** [scripts/validate_stakeholder_register.py](./scripts/validate_stakeholder_register.py)

## Khi nào KHÔNG sử dụng (Negative Routing)
- **KHÔNG dùng** để lập kế hoạch câu hỏi phỏng vấn / kịch bản khảo sát trước buổi họp → dùng `ba-elicitation-plan`.
- **KHÔNG dùng** để tổng hợp ghi chú thô / transcript sau cuộc họp thành biên bản và email xác nhận → dùng `ba-meeting-minutes`.
- **KHÔNG dùng** để viết đặc tả chi tiết `BR-xx`, `FR-xx`, `NFR-xx` → dùng `ba-brd-writer` (hoặc `ba-srs-writer` nếu đặc tả màn hình/API kỹ thuật).
- **KHÔNG dùng** để phân tích khoảng cách As-Is/To-Be 5 khía cạnh hoặc lập bảng đối tượng OOA → dùng `ba-gap-ooa`.
- **KHÔNG dùng** để vẽ sơ đồ quy trình BPMN 2.0 Swimlane xuất Draw.io → dùng `ba-bpmn-architect`.

## Quy trình thực hiện

1. **Nhận diện & Phân loại Stakeholder (`Key` / `Primary` / `Secondary`):**
   - Quét đủ các nhóm: Sponsor/Ban lãnh đạo, PO/Trưởng nghiệp vụ, Người dùng cuối (Khách hàng/Nhân viên), Vận hành nội bộ (*Ops Portal*), IT/Hạ tầng/Tích hợp, Pháp chế/Tuân thủ/Bảo mật, và Đối tác bên thứ 3 (nếu có).
   - Nếu chưa biết tên cá nhân cụ thể, gắn nhãn `[CẦN XÁC NHẬN]` — **tuyệt đối không tự bịa tên người**.

2. **Đánh giá trên Ma trận Power – Interest (4 nhóm):**
   - Áp dụng đúng chiến lược tại [references/stakeholder-10-cols.md](./references/stakeholder-10-cols.md):
     - **High Power – High Interest:** Họp *Elicitation* và demo thường xuyên; xin phê duyệt (*sign-off*) trước mọi thay đổi lớn về scope hoặc luật nghiệp vụ.
     - **High Power – Low Interest:** Gửi báo cáo *high-level* định kỳ (VD: 2 tuần/lần); chỉ escalate khi vướng ngân sách/chính sách; tránh kéo vào tranh luận chi tiết vụn vặt.
     - **Low Power – High Interest:** Khảo sát sâu để lấy *edge-case* thực tế; thống nhất luồng giải pháp với họ trước khi trình cấp trên.
     - **Low Power – Low Interest:** Cập nhật thông tin vừa đủ theo mốc, không bỏ quên hoàn toàn để tránh thành *"ngòi nổ tiềm ẩn"* khi Go-live.

3. **Xuất bảng `Stakeholder Register` 10 cột chuẩn:**
   - Khởi tạo theo [templates/stakeholder-scope-template.md](./templates/stakeholder-scope-template.md) với đủ 10 cột:
     `STT | Tên | Vai trò | Phân loại | Nhu cầu | Mức độ ảnh hưởng | Mức độ quan tâm | Chiến lược quản lý | Tần suất trao đổi | Người thực thi chiến lược`.

4. **Khoanh vùng Scope (In-Scope / Out-of-Scope) & Tách kênh hệ thống:**
   - Tách rõ 2 phần: **In-Scope (Trong phạm vi — Giai đoạn hiện tại)** và **Out-of-Scope (Ngoài phạm vi — Để giai đoạn sau / Không làm)**.
   - Với hệ thống có cả khách hàng và vận hành, **bắt buộc tách rõ phân hệ** (VD: **Mobile App / Web Khách hàng** vs. **Ops Portal nội bộ** gồm *Verify → Approve*, phân quyền RBAC, Audit Log).

5. **Kiểm chứng tự động & Cổng Câu hỏi mở:**
   - Đối chiếu mục *Anti-Patterns* bên dưới và tổng hợp mọi điểm `[CẦN XÁC NHẬN]` vào bảng **Câu hỏi mở**.
   - Khi xuất ra file Markdown, chạy script kiểm chứng trước khi bàn giao:
     ```bash
     python3 ./scripts/validate_stakeholder_register.py <duong-dan/stakeholder-scope.md>
     ```
   - Sửa triệt để nếu thiếu cột, gán sai `Người thực thi chiến lược` hoặc thiếu In/Out Scope cho tới khi exit code bằng `0`.

- **Cấu hình / Schema tĩnh (`assets/`):** [stakeholder-register-config.json](./assets/stakeholder-register-config.json) — Cấu hình tĩnh bảng 10 cột & ma trận Power–Interest.
- **Chuẩn BABOK v3 (`references/`):** [babok-11-roles-raci-personas.md](./references/babok-11-roles-raci-personas.md) — 11 vai trò Stakeholder chuẩn BABOK v3, RACI, Sơ đồ Hành tây & Personas.

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG điền stakeholder phía khách hàng vào cột `Người thực thi chiến lược`:** Cột này **chỉ** được ghi thành viên đội dự án phát triển (`PM`, `BA`, `Tech Lead`) — tuyệt đối không ghi Sponsor, Khách hàng hay PO phía nghiệp vụ.
- **KHÔNG đặt lịch họp cứng vô nghĩa với bộ phận IT/Tích hợp:** Tần suất trao đổi với IT phải là **"Khi nào có nhu cầu"** (tập trung đầu dự án khi chốt NFR/API và cuối dự án khi SIT/Deploy), có `Tech Lead` đi cùng `BA`.
- **KHÔNG bỏ quên nhóm Vận hành (*Ops*) và Pháp chế/Bảo mật** trong các domain nhạy cảm (FinTech, Banking, Healthcare).
- **KHÔNG gộp chung tính năng End-User App với Ops Portal** trong một danh sách phẳng không phân kênh.
- **KHÔNG tự suy diễn thẩm quyền ký duyệt hay lộ trình Phase:** Mọi thông tin chưa rõ bắt buộc gắn `[CẦN XÁC NHẬN]`.

## Đầu ra chuẩn
1. **Tóm tắt Ma trận Power – Interest** (4 nhóm).
2. **Bảng `Stakeholder Register` 10 cột** đạt chuẩn [scripts/validate_stakeholder_register.py](./scripts/validate_stakeholder_register.py).
3. **Bảng Phân định Phạm vi (In-Scope vs. Out-of-Scope)** chia rõ App vs. Ops Portal.
4. **Danh sách `[CẦN XÁC NHẬN]` & Câu hỏi mở** sẵn sàng chuyển sang `ba-meeting-minutes` hoặc `ba-brd-writer`.
