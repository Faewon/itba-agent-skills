# Ví dụ Thực tế: `CR-01` Mở rộng Mở Tài khoản eKYC Bằng Hộ chiếu Cho Người Nước Ngoài

- **Mã & Tiêu đề CR:** `CR-01 — Hỗ trợ Mở tài khoản eKYC bằng Hộ chiếu (Passport) cho Người nước ngoài cư trú`
- **Tài liệu Baseline bị ảnh hưởng:** `BRD_ABC_EKYC v1.0`, `SRS_ABC_EKYC v1.0` (Đang trong giai đoạn UAT — còn 10 ngày trước ngày Go-Live)
- **Đơn vị đề xuất & Động lực:** Khối Khách hàng Cá nhân Nước ngoài (phục vụ trả lương doanh nghiệp FDI; kỳ vọng `+8.000` tài khoản/quý)

---

## 1. Bảng Đối chiếu Trước Thay đổi (`As-Specified`) vs. Sau Thay đổi (`Proposed`)

| Mã gốc | Trước thay đổi (`Baseline v1.0` đã ký) | Đề xuất sau thay đổi (`CR-01`) |
| :---: | :--- | :--- |
| `BR-01` / `FR-02` | Chỉ chấp nhận CCCD gắn chip 12 số của công dân Việt Nam; người nước ngoài phải ra quầy. | Bổ sung giấy tờ `PASSPORT` chuẩn ICAO kèm Thị thực/Thẻ tạm trú còn hạn `>= 6 tháng`. |
| `SCR-02` | Màn hình chụp cố định 2 mặt CCCD (`^\d{12}$`). | Thêm bước chọn loại giấy tờ (`CCCD` vs. `PASSPORT` `[A-Z0-9]{6,9}`) + màn hình chụp Thị thực/Thẻ tạm trú. |

---

## 2. Phân tích Tác động Lan truyền 6 Tầng

| Tầng đánh giá | Mức độ | Chi tiết Tác động Kỹ thuật & Vận hành |
| :--- | :---: | :--- |
| **1. Luật Nghiệp vụ & Tuân thủ (`BR-xx`)** | **CAO** | Phát sinh `BR-04` (khai báo cư trú thuế FATCA/CRS bắt buộc) và `BR-05` (`100%` hồ sơ người nước ngoài không qua STP tự động mà bắt buộc duyệt 4 mắt bởi Tuân thủ). |
| **2. Phạm vi, BRD/SRS & Batch (`FR-xx`)** | **CAO** | Sửa `FR-02`, `SYS-02`; thêm mới `FR-04` và tiến trình `CRON-03` quét cảnh báo trước 30 ngày khi Thị thực hết hạn để tạm khóa chiều ghi nợ theo quy định NHNN. |
| **3. Giao diện Màn hình & Phân quyền (`SCR-xx`, RBAC)** | **TRUNG BÌNH** | Sửa `SCR-02` (App) + `SCR-03` (Ops Portal đối chiếu vùng MRZ hộ chiếu & ảnh visa); bổ sung quyền `ROLE_COMPLIANCE_APPROVER` vào ma trận RBAC. |
| **4. CSDL (`ERD`) & Chuyển đổi Dữ liệu** | **TRUNG BÌNH** | Mở rộng enum `identity_document.doc_type` (`'PASSPORT'`, `'TRC'`); thêm cột nullable `nationality_iso3 CHAR(3)` và `visa_expiry_date DATE` (`0` ảnh hưởng tới dữ liệu CCCD đã tạo). |
| **5. API & Đối tác Ngoài (`API-xx`)** | **CAO** | Gói hợp đồng đối tác OCR hiện tại mới mở cổng CCCD Việt Nam; cần ký phụ lục mở thêm API bóc tách MRZ Passport (`POST /v2/ocr/passport`, timeout `8s`). |
| **6. Kiểm thử UAT (`TC-xx`), Nguồn lực & Tiến độ** | **CAO** | Viết mới `12` ca UAT (`TC-09..20`) + chạy hồi quy `4` ca cũ. **Nỗ lực:** `24 man-day` (`BA 3d, Mobile 6d, BE 7d, Ops FE 3d, QA 5d`). **Lùi Go-Live:** `+3 tuần` nếu ép vào Release 1.0. |

---

## 3. Danh sách Tài liệu Cần Nâng Phiên bản (Sau khi CCB Duyệt)
- `BRD_ABC_EKYC`: `v1.0 -> v1.1`
- `SRS_ABC_EKYC`: `v1.0 -> v1.1`
- `ERD_ABC_EKYC.puml`: `v1.0 -> v1.1`
- `UAT_Test_Suite.md`: `v1.0 -> v1.1`

---

## 4. Khuyến nghị của BA & Quyết định của Hội đồng CCB
- **Khuyến nghị của BA:** **`HOÃN (Defer)` sang Release 1.1 (sau Go-Live 4 tuần)** để giữ nguyên mốc phát hành Release 1.0 ngày `2026-06-14` cho tệp khách hàng Việt Nam và có đủ thời gian ký phụ lục với đối tác OCR.
- **Quyết định CCB (`Phê duyệt / Hoãn / Từ chối`):** **`HOÃN SANG RELEASE 1.1` (Đưa vào Sprint 1 giai đoạn kế tiếp)** — Đã ký bởi Chủ dự án, Trưởng khối Tuân thủ và Giám đốc Dự án (`2026-06-05`).
