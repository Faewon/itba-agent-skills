# Quy tắc Kỹ thuật: Phân quyền RBAC/ABAC, Kiểm soát 4-Mắt SoD, Thông báo Đa kênh & Audit WORM

Tài liệu tham chiếu này hướng dẫn ITBA thiết kế cơ chế kiểm soát truy cập chặt chẽ, phòng chống gian lận nội bộ, điều phối thông báo đa kênh và lưu trữ nhật ký kiểm toán tuân thủ pháp규.

---

## 1. Mô hình Kết hợp RBAC + ABAC

Phân quyền theo vai trò (`RBAC`) trả lời câu hỏi *"Vai trò này được làm hành động gì?"* (`kyc:approve`), trong khi Phân quyền theo thuộc tính (`ABAC`) trả lời câu hỏi *"Được thao tác trên BẢN GHI NÀO và trong ĐIỀU KIỆN NÀO?"* (`record.branch_code == actor.branch_code AND amount <= actor.approval_limit`).

### Cấu trúc Bắt buộc của Ma trận Phân quyền
1. **Sáu Cột Thao tác Nguyên tử:**
   - `Tạo / Khởi tạo (Create / Initiate)`: Dành cho `Maker` lập phiếu hoặc khách hàng gửi yêu cầu.
   - `Xem (Read)`: Phân biệt rõ **Xem che mờ PII** (`********1234`) và **Xem mở khóa PII có ghi Audit**.
   - `Cập nhật (Update)`: Chỉnh sửa bản ghi chưa khóa sổ.
   - `Xóa (Delete)`: Chỉ cho phép hủy nháp / xóa mềm logic; nghiêm cấm xóa vật lý hồ sơ giao dịch.
   - `Phê duyệt (Approve / Authorize)`: Dành riêng cho `Checker` duyệt, từ chối hoặc trả lại bổ sung.
   - `Xuất dữ liệu (Export)`: Xuất tệp CSV/Excel/PDF — luôn tách độc lập khỏi quyền `Xem`.
2. **Các Thuộc tính Phạm vi Dữ liệu (ABAC Scope):**
   - `SELF_ONLY`: Khách hàng chỉ truy cập đúng `customer_id == jwt.sub`.
   - `BRANCH_SCOPE`: Nhân sự chi nhánh chỉ truy cập `record.branch_code IN actor.branches`.
   - `TENANT_SCOPE`: Cô lập dữ liệu đa thuê bao B2B theo `tenant_id` (kết hợp Row-Level Security).
   - `LIMIT_TIER_SCOPE`: Kiểm soát viên cấp 1 duyệt `<= 50.000.000 VND`; Trưởng phòng duyệt `> 50.000.000 VND`.

---

## 2. Phân tách Nhiệm vụ (`SoD` / Kiểm soát Chéo 4-Mắt Maker–Checker)

### 2.1. Danh mục Nghiệp vụ Bắt buộc Áp dụng 4-Mắt
- Phê duyệt thủ công hồ sơ định danh eKYC/KYB hoặc gỡ cảnh báo nhầm danh sách AML.
- Hoàn tiền thủ công, điều chỉnh bút toán, miễn giảm phí hoặc giải tỏa phong tỏa tài khoản.
- Nâng hạn mức giao dịch ngày / hạn mức tín dụng.
- Cấp quyền vai trò nhân viên (`IAM`) hoặc thay đổi tham số biểu phí/lãi suất trên Production.

### 2.2. Bảo vệ Kép Hai Lớp (Static & Dynamic SoD)
1. **SoD Tĩnh trên Ma trận:** Tách biệt hoàn toàn dòng vai trò `OPS_MAKER` (`Tạo/Khởi tạo = Có`, `Phê duyệt = Không`) và `OPS_CHECKER` (`Tạo/Khởi tạo = Không`, `Phê duyệt = Có`).
2. **SoD Động lúc Thực thi:**
   ```sql
   CHECK (checker_user_id IS NULL OR checker_user_id <> maker_user_id)
   ```
   Tầng API bắt buộc từ chối (`HTTP 403 SOD_SELF_APPROVAL_FORBIDDEN`) nếu `actor.user_id == approval_request.maker_user_id`, ngăn chặn rủi ro một nhân sự kiêm nhiệm hoặc đổi vai trò tự duyệt phiếu cũ do chính mình lập.

---

## 3. Ma trận Điều phối Thông báo Đa kênh (`EVT-xx`)

| Phân nhóm Ưu tiên | Cam kết Độ trễ SLA | Chuỗi Kênh Chính → Kênh Dự phòng (Fallback) | Chính sách Giờ Yên lặng | Chống Gửi Trùng & Thử lại |
| :--- | :--- | :--- | :--- | :--- |
| **`P0_SECURITY_OTP`** | `< 5 giây` (`p95`) | `Zalo ZNS` (`8s` xác nhận) → dự phòng `SMS Brandname` | **Bỏ qua** giờ yên lặng (24/7) | Khử trùng theo `otp_session_id`; hủy tin nếu quá `90s` |
| **`P1_TRANSACTIONAL`** | `< 15 giây` (`p95`) | `Push` + `In-App` → dự phòng `ZNS` / `Email` | **Bỏ qua** giờ yên lặng (24/7) | Khóa bất biến `event_id`; thử lại `3` lần (`5s, 30s, 2p`) |
| **`P2_OPS_WORKFLOW`** | `< 60 giây` (`p95`) | `In-App` + `Webhook Vận hành` → dự phòng `Email` | Theo ca trực vận hành | Leo thang cảnh báo Trưởng ca nếu treo `> 2 giờ` |
| **`P3_PROMO_REMINDER`** | `< 15 phút` | `Push` / `Email` | **Áp dụng** giờ yên lặng (`21:00–08:00`) | Tôn trọng cờ từ chối quảng cáo của khách hàng |

---

## 4. Đặc tả Nhật ký Kiểm toán Bất biến (Immutable WORM Audit Log)

### 4.1. Quy tắc Che giấu Dữ liệu Cá nhân (PII Masking)
Trước khi đóng gói JSON lưu vào kho kiểm toán, bắt buộc xử lý che mờ:
- Số CCCD / Hộ chiếu: `"079095001234"` → `"********1234"` (lưu kèm mã băm `HMAC-SHA256` nếu cần tra cứu điều tra số).
- Số điện thoại: `"+84901234567"` → `"+8490****567"`.
- Mật khẩu, mã PIN, mã OTP, khóa bí mật: Loại bỏ hoàn toàn thành `"[REDACTED]"`.

### 4.2. Kiến trúc Lưu trữ Bất biến WORM (5–10 Năm)
- Phân vùng nóng (`90 ngày`) trên CSDL chỉ cấp quyền `INSERT` cho tài khoản ứng dụng (`REVOKE UPDATE, DELETE, TRUNCATE`).
- Đồng bộ thời gian thực sang kho lưu trữ đối tượng bật **Object Lock chế độ `COMPLIANCE` (WORM)** trong `10 năm` kèm chuỗi băm liên kết `prev_hash` → `record_hash` đảm bảo tính toàn vẹn pháp lý khi thanh tra.
