---
name: ba-rbac-audit-spec
description: >-
  Đặc tả Phân quyền Truy cập RBAC/ABAC (Vai trò x Tài nguyên x C/R/U/D/Approve/Export kèm phạm vi
  Chi nhánh/Tenant), Phân tách Nhiệm vụ (SoD / Kiểm soát chéo 4-Mắt Maker-Checker), Ma trận Thông báo
  Đa kênh (EVT-xx qua Push, Zalo ZNS, SMS, Email, In-App có kênh dự phòng) và Lược đồ Nhật ký Kiểm toán
  Bất biến (WORM Audit Trail JSON Schema) che giấu PII. Kích hoạt khi yêu cầu "ma trận phân quyền RBAC",
  "Maker-Checker", "phân tách nhiệm vụ SoD", "ma trận thông báo", hoặc "đặc tả audit log".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: technical-design
  sdlc_phase: phase-4-technical-design
---

# Chuyên gia Đặc tả Phân quyền RBAC/ABAC, SoD, Thông báo & Nhật ký Kiểm toán

## Mục đích & Bối cảnh
Thiết lập nền tảng quản trị rủi ro vận hành và an toàn thông tin cho các hệ thống Ngân hàng, FinTech, SaaS B2B và Thương mại điện tử thông qua 4 đặc tả xuyên suốt:
1. **Ma trận Phân quyền RBAC kết hợp ABAC** (`Vai trò × Tài nguyên × Tạo/Xem/Sửa/Xóa/Phê duyệt/Xuất dữ liệu × Phạm vi Chi nhánh/Tenant`).
2. **Phân tách Nhiệm vụ (`SoD` / Kiểm soát chéo 4-Mắt Maker–Checker)** ngăn chặn gian lận nội bộ và tự phê duyệt giao dịch nhạy cảm.
3. **Ma trận Thông báo Đa kênh (`EVT-xx`)** điều phối Push, Zalo ZNS, SMS Brandname, Email và In-App kèm luồng chuyển kênh dự phòng.
4. **Lược đồ JSON Nhật ký Kiểm toán Bất biến (WORM Audit Log)** che giấu PII trong ảnh chụp `before`/`after` và lưu trữ 5–10 năm theo quy định pháp luật.

### Khi nào KHÔNG sử dụng (Điều hướng Phân tách Kỹ năng)
- **Xác định danh sách các bên liên quan dự án hoặc ma trận trách nhiệm RACI:** Chuyển sang `ba-stakeholder-scope` hoặc `ba-brd-writer`.
- **Thiết kế bố cục màn hình Wireframe, 5 trạng thái UI và kiểm tra trường nhập liệu:** Chuyển sang `ba-screen-ui-spec`.
- **Vẽ sơ đồ quy trình nghiệp vụ BPMN Swimlane hoặc máy trạng thái UML:** Chuyển sang `ba-bpmn-architect` hoặc `ba-uml-state-activity`.
- **Thiết kế bảng CSDL vật lý 3NF và sơ đồ thực thể Crow's Foot `.puml`:** Chuyển sang `ba-erd-data-model`.
- **Đặc tả hợp đồng tích hợp OpenAPI 3.1 YAML và sơ đồ tuần tự API:** Chuyển sang `ba-api-integration-spec`.

## Cổng Kiểm tra Đầu vào (Input Discovery Gate)
Trước khi lập đặc tả quản trị phân quyền và kiểm toán, kiểm tra tài liệu BRD/SRS đầu vào:
1. **Danh mục vai trò tổ chức:** Khách hàng, Giao dịch viên, Chuyên viên Khởi tạo (`Maker`), Cấp Phê duyệt (`Checker`), Tuân thủ AML, Chăm sóc khách hàng, Quản trị hệ thống (`IAM Admin`), Kiểm toán nội bộ.
2. **Mô hình cô lập dữ liệu (ABAC):** Đa thuê bao (`tenant_id`), phân vùng chi nhánh/khu vực (`branch_code`), quyền sở hữu bản ghi (`created_by`) hoặc hạn mức phê duyệt theo cấp bậc.
3. **Danh mục nghiệp vụ rủi ro cao:** Duyệt ngoại lệ eKYC, hoàn tiền/điều chỉnh số dư, nâng hạn mức giao dịch, mở khóa tài khoản, xuất tệp dữ liệu hàng loạt và cấp quyền nhân sự.
4. **Hạ tầng kênh thông báo & Thời hạn lưu trữ pháp lý:** Cổng ZNS/SMS/Push đã ký kết và thời hạn lưu trữ Audit Log bắt buộc (5 năm, 7 năm hoặc 10 năm theo quy định NHNN / PCI-DSS).

**Nguyên tắc Không Bịa Đặt:** Tuyệt đối không tự giả định một vai trò được phép vừa tạo vừa duyệt giao dịch tài chính, không tự bịa hạn mức phê duyệt hay thời hạn lưu trữ pháp lý. Sử dụng mẫu [templates/rbac-notification-audit-template.md](./templates/rbac-notification-audit-template.md) và gắn nhãn `[CẦN XÁC NHẬN]` cho mọi chính sách chờ Khối Rủi ro / Pháp chế chốt.

## Quy trình Thực hiện (Workflow)

1. **Xây dựng Ma trận Phân quyền Kết hợp RBAC + ABAC:**
   - Khởi tạo từ mẫu [templates/rbac-notification-audit-template.md](./templates/rbac-notification-audit-template.md) và áp dụng nguyên tắc đặc quyền tối thiểu tại [references/rbac-sod-notification-audit.md](./references/rbac-sod-notification-audit.md).
   - Ánh xạ từng dòng `Vai trò × Tài nguyên bảo vệ` trên đủ **6 thao tác chuẩn** (`Tạo/Khởi tạo`, `Xem`, `Cập nhật`, `Xóa`, `Phê duyệt`, `Xuất dữ liệu`) kèm cột **Phạm vi Dữ liệu ABAC** (`Bản ghi cá nhân`, `Chi nhánh phụ trách`, `Tenant hiện tại`, `Toàn hệ thống che PII`).
   - Lý do kỹ thuật: Chỉ dùng RBAC thuần túy mà thiếu điều kiện lọc phạm vi ABAC sẽ dẫn tới lỗ hổng `BOLA (OWASP API1)`, khiến nhân viên Chi nhánh A truy cập trái phép hồ sơ của Chi nhánh B.

2. **Thiết lập Quy tắc Phân tách Nhiệm vụ (`SoD` / Kiểm soát 4-Mắt Maker–Checker):**
   - Với mọi tài nguyên tài chính, hậu kiểm KYC, điều chỉnh phí/hạn mức và phân quyền hệ thống:
     - **SoD Tĩnh (Cấp Vai trò):** `OPS_MAKER` có `Tạo/Khởi tạo = Có`, `Phê duyệt = Không`; `OPS_CHECKER` có `Phê duyệt = Có`, `Tạo/Khởi tạo = Không`.
     - **SoD Động (Cấp Bản ghi Thực thi):** Ràng buộc cứng ở tầng Backend/CSDL `checker_user_id != maker_user_id` (`HTTP 403 SOD_VIOLATION`) ngay cả khi nhân sự được luân chuyển vai trò giữa các ca trực.
   - Quy định rõ trạng thái vòng đời yêu cầu duyệt (`PENDING_CHECKER`, `APPROVED`, `REJECTED`, `EXPIRED`) và yêu cầu nhập lý do bắt buộc khi từ chối.

3. **Đặc tả Ma trận Thông báo Đa kênh (`EVT-xx`):**
   - Định nghĩa từng sự kiện thông báo (`EVT-01..`) gồm: đối tượng nhận, mức ưu tiên (`P0_SECURITY_OTP`, `P1_TRANSACTIONAL`, `P2_OPS`), **chuỗi kênh chính → kênh dự phòng** (ví dụ `ZNS (8s)` → dự phòng `SMS Brandname`), danh sách biến mẫu (`{{otp_code}}`, `{{amount_vnd}}`) và quy tắc giờ yên lặng (Quiet Hours).

4. **Định nghĩa Lược đồ JSON Nhật ký Kiểm toán Bất biến & Lưu trữ WORM:**
   - Đặc tả cấu trúc bản ghi JSON gồm `audit_id`, `occurred_at` (ISO-8601 UTC), `actor`, `sod_context` (`maker_user_id`, `checker_user_id`), `network` (`ip`, `user_agent`), `action`, `resource` và cặp giá trị **`before` / `after` đã che giấu PII**.
   - Bắt buộc cơ chế lưu trữ **Chỉ ghi thêm (Append-Only / WORM)** thu hồi quyền `UPDATE/DELETE` của ứng dụng, kết hợp chuỗi băm SHA-256 lưu trữ `5–10 năm`. Ghi log kiểm toán cả với hành vi nhấn xem thông tin nhạy cảm (`PII_REVEAL`) và xuất tệp (`EXPORT`). Tham khảo ví dụ chi tiết tại [references/worked-example-ops-rbac.md](./references/worked-example-ops-rbac.md).

5. **Kiểm định Tự động Vi phạm SoD & Quản trị:**
   - Chạy công cụ [scripts/validate_rbac_matrix.py](./scripts/validate_rbac_matrix.py) để tự động phát hiện mọi dòng vai trò vi phạm SoD (vừa có quyền `Tạo/Khởi tạo` vừa có quyền `Phê duyệt`), thiếu kênh dự phòng `EVT-xx` hoặc thiếu chính sách che giấu PII / lưu trữ WORM.

- **Cấu hình / Schema tĩnh (`assets/`):** [audit-log-schema.json](./assets/audit-log-schema.json) — JSON Schema chuẩn cho Audit Log bất biến WORM & luật 4 mắt SoD.

## Anti-Patterns & Rào chắn Nghiệp vụ
- **TUYỆT ĐỐI KHÔNG cấp đồng thời quyền `Tạo/Khởi tạo` VÀ `Phê duyệt` cho cùng một vai trò con người** trên các nghiệp vụ tiền tệ, KYC hoặc cấp quyền (vi phạm nguyên tắc 4-Mắt SoD).
- **TUYỆT ĐỐI KHÔNG biến `IAM_ADMIN` / `IT_ADMIN` thành "Siêu tài khoản" được duyệt chi tiền hoặc xem toàn bộ PII khách hàng** mà không qua quy trình phê duyệt khẩn cấp (Break-Glass).
- **TUYỆT ĐỐI KHÔNG gộp quyền `Xuất dữ liệu (Export)` chung vào quyền `Xem (Read)`:** Kết xuất Excel/CSV hàng loạt là kênh rò rỉ dữ liệu nội bộ lớn nhất; phải tách cột riêng, giới hạn số dòng và gắn watermark.
- **TUYỆT ĐỐI KHÔNG lưu mật khẩu, mã PIN, mã OTP, CVV hoặc số CCCD nguyên bản vào trường `before`/`after` của Audit Log:** Bắt buộc che mờ (`********1234`) hoặc loại bỏ (`[REDACTED]`) trước khi ghi đĩa.
- **TUYỆT ĐỐI KHÔNG hiển thị số dư chi tiết hoặc thông tin định danh trên tiêu đề Push Notification màn hình khóa.**

## Sản phẩm Đầu ra Kỳ vọng (Expected Deliverables)
1. **Tài liệu Đặc tả Phân quyền RBAC/ABAC, SoD, Thông báo & Nhật ký Kiểm toán** theo mẫu [templates/rbac-notification-audit-template.md](./templates/rbac-notification-audit-template.md) đạt kiểm định [scripts/validate_rbac_matrix.py](./scripts/validate_rbac_matrix.py).
2. **Danh mục Ngoại lệ SoD / Break-Glass & Câu hỏi Chờ Xác nhận (`[CẦN XÁC NHẬN]`)**.
3. **Bàn giao Hạ nguồn:**
   - Quy tắc ẩn/khóa nút bấm giao diện & hộp thoại xem PII → `ba-screen-ui-spec`
   - Kiểm tra quyền `401/403`, JWT Claims & Middleware ghi Audit → `ba-api-integration-spec`
   - Thiết kế bảng `roles`, `permissions`, `approval_requests`, `audit_logs` → `ba-erd-data-model`
