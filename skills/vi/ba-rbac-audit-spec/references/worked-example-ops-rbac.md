# Ví dụ Thực tế: Phân quyền Hậu kiểm eKYC & Quản trị Hạn mức trên Cổng Vận hành Ngân hàng Số

Ví dụ dưới đây minh họa đặc tả đầy đủ Ma trận Phân quyền RBAC/ABAC, Kiểm soát chéo 4-Mắt Maker–Checker (`SoD`), Ma trận Thông báo (`EVT-xx`) và Nhật ký Kiểm toán WORM đạt chuẩn `validate_rbac_matrix.py`.

---

## 1. Phạm vi & Danh mục Vai trò
- **Hệ thống:** Cổng Vận hành Nội bộ (`Ops Portal`) & Trung tâm Thông báo Ngân hàng Số
- **Các vai trò định nghĩa:**
  - `RETAIL_CUSTOMER`: Khách hàng cá nhân trên Mobile App (`SELF_ONLY`).
  - `KYC_OPS_MAKER`: Chuyên viên Hậu kiểm eKYC kiểm tra hồ sơ nghi vấn và lập đề xuất duyệt/từ chối.
  - `KYC_OPS_CHECKER`: Kiểm soát viên Hậu kiểm phê duyệt cuối cùng đề xuất của Maker (4-Mắt).
  - `AML_OFFICER`: Chuyên gia Phòng chống Rửa tiền thẩm định các hồ sơ trùng danh sách cấm vận.
  - `INTERNAL_AUDITOR`: Kiểm toán viên nội bộ chỉ có quyền tra cứu và xuất báo cáo kiểm toán.
  - `IAM_SYSADMIN`: Quản trị viên phân quyền kỹ thuật (không có quyền phê duyệt tài chính/khách hàng).

---

## 2. Ma trận Phân quyền RBAC & ABAC

| Vai trò | Tài nguyên | Tạo / Khởi tạo | Xem | Cập nhật | Xóa | Phê duyệt | Xuất dữ liệu | Phạm vi Dữ liệu (ABAC) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `RETAIL_CUSTOMER` | Hồ sơ eKYC cá nhân | Có | Có | Có | Không | Không | Không | `customer_id == jwt.sub` (chỉ khi `DRAFT/RESUBMIT`) |
| `KYC_OPS_MAKER` | Hồ sơ Hậu kiểm eKYC | Có | Có (Che PII) | Có | Không | Không | Không | Hàng đợi khu vực được giao (`branch_region IN actor.regions`) |
| `KYC_OPS_CHECKER` | Hồ sơ Hậu kiểm eKYC | Không | Có (Che PII) | Không | Không | Có | Không | Khu vực được giao & `maker_id != actor.user_id` |
| `KYC_OPS_MAKER` | Yêu cầu Nâng hạn mức ngày | Có | Có | Không | Không | Không | Không | `proposed_limit <= 500.000.000 VND` |
| `KYC_OPS_CHECKER` | Yêu cầu Nâng hạn mức ngày | Không | Có | Không | Không | Có | Không | `proposed_limit <= 500.000.000 VND` & `maker_id != actor.user_id` |
| `AML_OFFICER` | Hồ sơ Cảnh báo Cấm vận AML | Không | Có (Mở khóa PII có Audit) | Có | Không | Có | Có | `status = COMPLIANCE_HOLD`; `NGOẠI_LỆ_SOD: Yêu cầu Trưởng phòng AML duyệt cấp 2 khi gỡ cờ Hạng 3` |
| `INTERNAL_AUDITOR` | Nhật ký Audit & Lưu trữ KYC | Không | Có (Che PII) | Không | Không | Không | Có | Toàn hệ thống chỉ đọc; tối đa `10.000 dòng/lần` gắn watermark |
| `IAM_SYSADMIN` | Cấu hình Vai trò Nhân viên | Có | Có | Có | Không | Không | Không | Chỉ phạm vi cấu hình IAM; bắt buộc Cán bộ An ninh mạng phê duyệt |

---

## 3. Quy tắc Phân tách Nhiệm vụ (`SoD` / Kiểm soát Chéo 4-Mắt)

1. **`SOD-01` (Hậu kiểm eKYC & Thay đổi Hạn mức Tài chính):**
   - `KYC_OPS_MAKER` lập đề xuất (`APPROVE_PROPOSED` hoặc `REJECT_PROPOSED`) kèm ghi chú thẩm định tối thiểu `15` ký tự.
   - `KYC_OPS_CHECKER` đối chiếu độc lập ảnh CCCD, video Liveness và ghi chú của Maker để ra quyết định `APPROVE` hoặc `REJECT`.
   - **Bất biến SoD Động:** Hệ thống chặn cứng `request.maker_user_id != current_checker.user_id` (`HTTP 403 EKYC_SOD_VIOLATION`).
2. **`SOD-02` (Quản trị Quyền Truy cập IAM):**
   - `IAM_SYSADMIN` khởi tạo gán quyền; `SECURITY_CHECKER` phê duyệt kích hoạt. `IAM_SYSADMIN` hoàn toàn không có quyền xem số dư hay duyệt giao dịch khách hàng.
3. **`SOD-03` (Tự động Hết hạn Yêu cầu Treo):**
   - Yêu cầu nâng hạn mức quá `24 giờ` chưa được Checker xử lý sẽ tự động chuyển sang `EXPIRED` qua job quét định kỳ.

---

## 4. Ma trận Thông báo Đa kênh (`EVT-xx`)

| Mã Sự kiện | Sự kiện Kích hoạt | Người nhận | Ưu tiên | Kênh Chính | Kênh Dự phòng (Fallback) | Biến Mẫu & Quy tắc Bảo mật |
| :-: | :--- | :--- | :---: | :--- | :--- | :--- |
| `EVT-01` | Phát hành mã OTP mở tài khoản | Khách hàng | `P0_SECURITY` | `Zalo ZNS` (`8s`) | `SMS Brandname` | `{{otp_code}}`, `{{ttl_seconds}}` (ẩn tuyệt đối `otp_code` khỏi log) |
| `EVT-02` | Kích hoạt thành công tài khoản Hạng 2 | Khách hàng | `P1_TRANSACTIONAL` | `Push` + `In-App` | `ZNS` → `Email` | `{{customer_name}}`, `{{masked_account_no}}`, `{{activated_at}}` |
| `EVT-03` | Có phiếu nâng hạn mức chờ duyệt | Nhóm `KYC_OPS_CHECKER` | `P2_OPS` | `In-App` + Webhook | `Email` nội bộ | `{{case_id}}`, `{{maker_id}}`, `{{proposed_limit_vnd}}` |
| `EVT-09` | Phát hiện hồ sơ trùng danh sách AML | Nhóm `AML_OFFICER` | `P0_SECURITY` | PagerDuty + `In-App` | `Email` nội bộ | `{{case_id}}`, `{{match_score}}` (**Tuyệt đối không báo cho người đăng ký — chống lộ tin AML**) |

---

## 5. Lược đồ JSON Nhật ký Kiểm toán Bất biến & Che giấu PII

- **Chính sách lưu trữ bất biến:** Phân vùng nóng PostgreSQL (`90 ngày`, tài khoản DB chỉ có quyền `INSERT`) đồng bộ sang kho **S3 Object Lock chế độ `COMPLIANCE` WORM lưu trữ `10 năm`**.
- **Quy tắc che giấu PII:** Số CCCD, số điện thoại và số tài khoản trong khối `before` / `after` bắt buộc được che giấu (`********1234`, `+8490****567`) trước khi ghi nhật ký.

```json
{
  "audit_id": "019384e2-7c90-7b12-9a44-8f012c34d567",
  "occurred_at": "2026-12-01T10:42:19.412Z",
  "service": "ekyc-ops-service",
  "action": "KYC_MANUAL_REVIEW_APPROVE",
  "outcome": "SUCCESS",
  "actor": {
    "user_id": "usr_checker_0892",
    "role": "KYC_OPS_CHECKER",
    "branch_region": "VN-SOUTH",
    "session_id": "sess_991a02f"
  },
  "sod_context": {
    "approval_request_id": "apr_55019",
    "maker_user_id": "usr_maker_0314",
    "checker_user_id": "usr_checker_0892",
    "reason": "Đã đối chiếu phôi chip CCCD và khuôn mặt khớp rõ nét"
  },
  "network": {
    "client_ip": "10.42.18.91",
    "user_agent": "Mozilla/5.0 (OpsPortal/3.2)",
    "trace_id": "4bf92f3577b34da6a3ce929d0e0e4736"
  },
  "resource": {
    "type": "kyc_application",
    "id": "kyc_019384a0-1122-7000-8000-000000000101"
  },
  "diff": {
    "before": {
      "status": "MANUAL_REVIEW",
      "id_number_masked": "********1234",
      "phone_masked": "+8490****567",
      "daily_limit_vnd": 0
    },
    "after": {
      "status": "APPROVED_TIER_2",
      "id_number_masked": "********1234",
      "phone_masked": "+8490****567",
      "daily_limit_vnd": 100000000
    }
  },
  "integrity": {
    "prev_hash": "sha256:9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08",
    "record_hash": "sha256:4e07408562bedb8b60ce05c1decfe3ad16b72230967de01f640b7e4729b49fce"
  }
}
```
