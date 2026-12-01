# Ví dụ Thực tế: Kế hoạch UAT, Ma trận RTM & Bộ Kịch bản Nghiệm thu Mở Tài khoản eKYC

- **Dự án:** Ngân hàng Số ABC — Mở tài khoản thanh toán trực tuyến eKYC (`v1.0 Sign-Off`)
- **Môi trường UAT:** `uat-ekyc.abcbank.internal` (Sandbox OTP, Sandbox chấm điểm OCR, Core Banking UAT)

---

## 1. Tiêu chí Bắt đầu & Tiêu chí Kết thúc UAT
- **Tiêu chí bắt đầu (Entry Criteria):** `100%` test case SIT đã thực thi (`0` lỗi Critical/Major mở); đã cấp tài khoản `maker_uat_01`, `checker_uat_02`, `dual_role_uat_03` và bộ ảnh CCCD mẫu giả lập.
- **Tiêu chí kết thúc (Exit Criteria):** `100%` ca kiểm thử của các `FR-01..03` đạt `PASS`; `0` lỗi Critical và `0` lỗi Major tồn đọng; đầy đủ chữ ký của PO, Vận hành và Tuân thủ.

---

## 2. Ma trận Truy vết Yêu cầu 2 Chiều (RTM)

| Mục tiêu | Mã BR | Mã FR | Mã UC / US | Danh sách Kịch bản UAT (`TC-xx`) |
| :-: | :-: | :-: | :-: | :--- |
| `OBJ-01` | `BR-02` | `FR-01` | `UC-01`, `US-01` | `TC-01` (Happy Path), `TC-02` (Tiêu cực — Khóa OTP) |
| `OBJ-01` | `BR-01` | `FR-02` | `UC-02`, `US-02` | `TC-03` (Happy STP), `TC-04` (Thay thế — Vùng xám), `TC-05` (Giá trị biên tuổi), `TC-06` (Đồng thời) |
| `OBJ-01` | `BR-03` | `FR-03` | `UC-03`, `US-03` | `TC-07` (Happy 4 mắt), `TC-08` (RBAC Chặn tự duyệt) |

---

## 3. Bộ Kịch bản Kiểm thử Nghiệm thu 6 Nhóm (`TC-01..08`)

| Mã TC | Nhóm kiểm thử | Mã liên kết | Điều kiện & Dữ liệu Test | Các bước thực hiện | Kết quả mong đợi (UI + Trạng thái + Audit) |
| :-: | :---: | :---: | :--- | :--- | :--- |
| `TC-01` | Happy Path | `FR-01`, `UC-01`, `BR-02` | SĐT mới `0900000101` | Bấm gửi OTP, nhập đúng 6 số trong `120s`. | Chuyển sang bước chụp CCCD; trạng thái `PendingEKYC`. |
| `TC-02` | Tiêu cực | `FR-01`, `UC-01`, `BR-02` | Đã gửi OTP tới `0900000102` | Nhập sai `000000` liên tiếp 3 lần. | Khóa tạm `15 phút` (`ERR_OTP_LOCKED`); lần thứ 4 nhập mã đúng vẫn bị từ chối. |
| `TC-03` | Happy Path | `FR-02`, `UC-02`, `BR-01` | `PendingEKYC`, sinh `1999-05-10`, điểm OCR/Liveness `0.97` | Chụp CCCD mẫu + khuôn mặt, bấm *Gửi hồ sơ*. | Duyệt tự động STP `Active` trong `< 3.0s`; hiển thị số tài khoản Core. |
| `TC-04` | Luồng thay thế | `FR-02`, `UC-02` | `PendingEKYC`, giả lập điểm OCR `0.84` | Nộp hồ sơ eKYC. | Trạng thái `PendingOpsReview` (`202`); hồ sơ xuất hiện trên hàng đợi Ops Portal. |
| `TC-05` | Giá trị biên (BVA) | `FR-02`, `UC-02`, `BR-01` | Thẻ mẫu A (`17 tuổi 364 ngày`) vs. Thẻ B (`đúng 18 tuổi 0 ngày`) | Lần lượt nộp Thẻ A và Thẻ B. | Thẻ A bị từ chối (`422 ERR_UNDERAGE_BR01`); Thẻ B được chấp nhận. |
| `TC-06` | Đồng thời | `FR-02`, `UC-02` | Gửi song song 2 request trùng `Idempotency-Key` | Kích hoạt gửi đồng thời. | Chỉ tạo đúng `1` hồ sơ và `1` tài khoản Core; không bị nhân đôi CIF. |
| `TC-07` | Happy Path | `FR-03`, `UC-03`, `BR-03` | Hồ sơ `TC-04` ở trạng thái `PendingOpsReview` | `maker_uat_01` bấm *Verify*; `checker_uat_02` bấm *Approve*. | Hồ sơ sang `Active`; bảng `audit_log` lưu đủ mã 2 nhân viên. |
| `TC-08` | RBAC / 4 mắt | `FR-03`, `UC-03`, `BR-03` | Hồ sơ vừa được `dual_role_uat_03` bấm *Verify* | Chính `dual_role_uat_03` bấm tiếp *Approve*. | Hệ thống chặn cứng `403 ERR_SOD_SELF_APPROVAL`; giữ nguyên `UnderVerification`. |

---

## 4. Biên bản Ký duyệt Nghiệm thu UAT (Sign-Off)

| Vai trò | Họ và Tên | Kết luận | Ngày ký |
| :--- | :--- | :---: | :---: |
| Product Owner (Ngân hàng số) | Nguyễn Minh Anh | `ĐỒNG Ý NGHIỆM THU` | `2026-06-10` |
| Trưởng bộ phận Tuân thủ & Rủi ro | Trần Hoàng Nam | `ĐỒNG Ý NGHIỆM THU` | `2026-06-10` |
| Trưởng phòng Vận hành Hậu kiểm | Lê Thu Hà | `ĐỒNG Ý NGHIỆM THU` | `2026-06-10` |
