# ĐẶC TẢ PHÂN QUYỀN RBAC/ABAC, SoD, THÔNG BÁO ĐA KÊNH & NHẬT KÝ KIỂM TOÁN

- **Dự án / Phân hệ:** `<Tên Hệ thống / Cổng Vận hành>`
- **Mã Tài liệu & Phiên bản:** `SEC-RBAC-<PHAN_HE>-v1.0`
- **Ngày lập:** `<YYYY-MM-DD>`
- **Người biên soạn (ITBA):** `<Họ tên ITBA>`
- **Tài liệu Cơ sở:** `<Mã tài liệu BRD / SRS>`

---

## 1. Danh mục Vai trò & Mô hình Cô lập Dữ liệu
- `CUSTOMER`: Người dùng cuối đã xác thực (`SELF_ONLY` — chỉ truy cập dữ liệu cá nhân).
- `OPS_MAKER`: Chuyên viên vận hành khởi tạo phiếu yêu cầu (`Tạo/Cập nhật`, không có quyền `Phê duyệt`).
- `OPS_CHECKER`: Kiểm soát viên phê duyệt yêu cầu của Maker (`Phê duyệt`, không có quyền `Tạo/Cập nhật`).
- `AUDITOR`: Kiểm toán viên nội bộ chỉ đọc và kết xuất báo cáo có kiểm soát.
- `IAM_ADMIN`: Quản trị viên cấu hình phân quyền (không có quyền phê duyệt nghiệp vụ tài chính).

---

## 2. Ma trận Phân quyền RBAC & ABAC

| Vai trò | Tài nguyên | Tạo / Khởi tạo | Xem | Cập nhật | Xóa | Phê duyệt | Xuất dữ liệu | Phạm vi Dữ liệu (ABAC) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `CUSTOMER` | Tài khoản & Giao dịch cá nhân | Có | Có | Có | Không | Không | Không | `owner_id == jwt.sub` |
| `OPS_MAKER` | Phiếu Hoàn tiền / Điều chỉnh | Có | Có (Che giấu PII) | Có | Không | Không | Không | `branch_id IN actor.branches` |
| `OPS_CHECKER` | Phiếu Hoàn tiền / Điều chỉnh | Không | Có (Che giấu PII) | Không | Không | Có | Không | `branch_id IN actor.branches` & `maker_id != actor.user_id` |
| `AUDITOR` | Nhật ký Kiểm toán & Báo cáo | Không | Có (Che giấu PII) | Không | Không | Không | Có | Toàn hệ thống chỉ đọc (`<= 10.000 dòng`, đóng dấu watermark) |
| `IAM_ADMIN` | Cấu hình Vai trò & Chính sách | Có | Có | Có | Không | Không | Không | Chỉ không gian cấu hình IAM (cần Security Checker duyệt 4-Mắt) |

---

## 3. Quy tắc Phân tách Nhiệm vụ (`SoD` / Kiểm soát Chéo 4-Mắt)
- **`SOD-01` (Tách biệt vai trò tĩnh):** Không một vai trò vận hành con người nào được cấp đồng thời `Tạo / Khởi tạo = Có` và `Phê duyệt = Có` trên tài nguyên tài chính, KYC hoặc cấp quyền.
- **`SOD-02` (Kiểm tra động trên từng bản ghi):** Máy chủ bắt buộc kiểm tra `approver_user_id != maker_user_id` (`HTTP 403 SOD_VIOLATION`) ngay cả khi nhân sự thay đổi vai trò theo ca.
- **`SOD-03` (Thời hạn chờ duyệt & Lý do từ chối):** Phiếu chờ duyệt tự động hết hạn sau `24 giờ`; thao tác `REJECT` bắt buộc nhập lý do tối thiểu `10` ký tự.

---

## 4. Ma trận Thông báo Đa kênh (`EVT-xx`)

| Mã Sự kiện | Điều kiện Kích hoạt | Người nhận | Ưu tiên | Kênh Chính | Kênh Dự phòng (Fallback) | Biến Mẫu & Quy tắc Che giấu |
| :-: | :--- | :--- | :---: | :--- | :--- | :--- |
| `EVT-01` | Yêu cầu mã OTP xác thực giao dịch | Khách hàng | `P0_SECURITY` | `ZNS` (SLA `8s`) | `SMS Brandname` | `{{otp_code}}`, `{{ttl_sec}}` (ẩn tuyệt đối `otp_code` trên log) |
| `EVT-02` | Duyệt & Chi hoàn tiền thành công | Khách hàng | `P1_TRANSACTIONAL` | `Push` + `In-App` | `Email` | `{{amount_vnd}}`, `{{masked_account}}`, `{{tx_ref}}` |
| `EVT-03` | Phát sinh phiếu hoàn tiền chờ duyệt | `OPS_CHECKER` | `P2_OPS` | `In-App` + Webhook | `Email` | `{{request_id}}`, `{{maker_id}}`, `{{amount_vnd}}` |

---

## 5. Lược đồ Nhật ký Kiểm toán Bất biến & Chính sách Che giấu PII
- **Lưu trữ bất biến (WORM Retention):** Phân vùng nóng chỉ cho phép ghi thêm (`90 ngày`, thu hồi quyền `UPDATE/DELETE`), sao lưu sang kho **WORM Object Lock lưu trữ `10 năm`**.
- **Quy tắc che giấu PII:** Bắt buộc che mờ số CCCD (`********1234`), số điện thoại (`+8490****567`), số thẻ (`4111 **** **** 1234`) và ẩn hoàn toàn OTP/mật khẩu (`[REDACTED]`) trong ảnh chụp `before`/`after`; ghi nhận đầy đủ sự kiện mở khóa PII (`PII_REVEAL`) và xuất tệp (`EXPORT`).

```json
{
  "audit_id": "01938500-0000-7000-8000-000000000001",
  "occurred_at": "2026-12-01T11:00:00Z",
  "actor": { "user_id": "usr_checker_01", "role": "OPS_CHECKER", "ip": "10.10.1.25" },
  "sod_context": { "maker_user_id": "usr_maker_02", "checker_user_id": "usr_checker_01" },
  "action": "REFUND_REQUEST_APPROVE",
  "resource": { "type": "refund_request", "id": "rfd_90012" },
  "diff": {
    "before": { "status": "PENDING_CHECKER", "account_masked": "******8899" },
    "after": { "status": "APPROVED", "account_masked": "******8899" }
  }
}
```
