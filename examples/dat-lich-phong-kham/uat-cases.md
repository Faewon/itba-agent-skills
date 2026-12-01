# Bộ Kịch bản Kiểm thử Nghiệm thu (UAT) & Ma trận RTM — Phòng khám Medi

- **Phiên bản:** `v1.0 (Sign-Off)`
- **Tiêu chí bắt đầu (Entry Criteria):** `100%` SIT đạt (`0` lỗi Critical mở); tài khoản test `benhnhan_01`, `letan_01`, `bacsi_01` đã cấu hình.
- **Tiêu chí kết thúc (Exit Criteria):** `100%` ca `FR-01..03` đạt `PASS`; `0` lỗi Critical & `0` lỗi Major mở; PO & Giám đốc Phòng khám ký duyệt.

## 1. Ma trận Truy vết Yêu cầu 2 Chiều (RTM)
| Mục tiêu | Mã BR | Mã FR | Mã UC / US | Danh sách Test Case (`TC-xx`) |
| :-: | :-: | :-: | :-: | :--- |
| `OBJ-01` | `BR-01` | `FR-01` | `UC-01`, `US-01` | `TC-01` (Happy Path), `TC-02` (Đồng thời chống đặt trùng), `TC-03` (Tiêu cực hết 5 phút giữ chỗ) |
| `OBJ-01` | `BR-02` | `FR-02` | `UC-02`, `US-02` | `TC-04` (Giá trị biên hủy trước 120 vs 119 phút) |
| `OBJ-01` | `BR-03` | `FR-03` | `UC-03`, `US-03` | `TC-05` (Happy Check-in & Khám), `TC-06` (RBAC Chặn Lễ tân xem bệnh án) |

## 2. Kịch bản Kiểm thử Chi tiết (`TC-01..06`)
| Mã TC | Nhóm kiểm thử | Mã liên kết | Dữ liệu Test | Các bước thực hiện | Kết quả Mong đợi |
| :-: | :---: | :---: | :--- | :--- | :--- |
| `TC-01` | Happy Path | `FR-01`, `UC-01`, `BR-01` | Slot `09:00` còn trống | Chọn slot, nhập thông tin và xác nhận trong `5 phút`. | Lịch chuyển `Confirmed`, gửi SMS thành công. |
| `TC-02` | Đồng thời | `FR-01`, `UC-01`, `BR-01` | 2 bệnh nhân cùng bấm chọn 1 slot `09:30` | Gửi đồng thời 2 request đặt cùng `slot_id`. | Chỉ 1 người giữ chỗ thành công; người thứ 2 nhận `409 ERR_SLOT_ALREADY_LOCKED`. |
| `TC-03` | Tiêu cực | `FR-01`, `UC-01`, `BR-01` | Slot đang `HoldLocked` quá `300s` | Bấm xác nhận ở giây `305`. | Chuyển `Expired`, trả slot về `AVAILABLE`, báo lỗi hết thời gian giữ chỗ. |
| `TC-04` | Giá trị biên (BVA) | `FR-02`, `UC-02`, `BR-02` | 2 lịch: cách giờ khám `120 phút` vs `119 phút` | Thử hủy cả 2 lịch hẹn. | Lịch `120 phút` hủy thành công (`Cancelled`); lịch `119 phút` bị từ chối (`422 ERR_CANCEL_CUTOFF`). |
| `TC-05` | Happy Path | `FR-03`, `UC-03`, `BR-03` | `letan_01` + `bacsi_01` | Lễ tân check-in; Bác sĩ nhập chẩn đoán & hoàn tất khám. | Chuyển `CheckedIn -> Completed`; lưu `medical_record` mã hóa AES-256. |
| `TC-06` | RBAC / Bảo mật | `FR-03`, `UC-03`, `BR-03` | Tài khoản `letan_01` gọi API xem chi tiết `medical_record` | Gửi `GET /api/v1/medical-records/{id}` bằng token Lễ tân. | Bị chặn cứng `403 ERR_FORBIDDEN_CLINICAL_DATA`; không rò rỉ dữ liệu bệnh án. |

## 3. Biên bản Ký duyệt Nghiệm thu UAT (Sign-Off)
- **Giám đốc Phòng khám (Sponsor):** Đã phê duyệt
- **Trưởng nhóm QA / UAT:** Đã phê duyệt (`6/6` kịch bản sẵn sàng)
