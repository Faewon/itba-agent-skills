# Báo cáo Rà soát Chất lượng & Kiểm chứng Truy vết Đặc tả

- **Dự án / Phân hệ:** `<Tên Dự án hoặc Phân hệ>`
- **Bộ tài liệu kiểm tra (Baseline):** `brd.md`, `usecase-spec.md`, `state-lifecycle.puml`, `api-spec.md`, `uat-test-suite.md`
- **Chế độ kiểm định:** `Trình ký Sign-Off (Nghiêm ngặt)`
- **Ngày rà soát:** `YYYY-MM-DD`

---

## 1. Kết luận Tổng quát (Executive Verdict)

- **Phán quyết Cổng Chất lượng:** **CHƯA ĐẠT (`FAIL`)** *(Chỉ chuyển sang **ĐẠT (`PASS`)** khi `Critical == 0` VÀ `Major <= 2`)*
- **Lý do chặn cổng:** Tồn tại 2 lỗi `Critical` (`REV-01` bỏ sót yêu cầu `FR-04` mồ côi; `REV-02` thiếu cơ chế `Idempotency-Key` trên API hạch toán) và 1 lỗi `Major` (`REV-15` thiếu ma trận phân quyền RBAC trên màn hình vận hành).

### Thống kê Số lượng Lỗi theo Mức độ

| Critical | Major | Minor | Tổng số Lỗi | Điều kiện Đạt chuẩn (`PASS`) |
| :---: | :---: | :---: | :---: | :--- |
| **2** | **1** | **1** | **4** | `0 Critical` và `<= 2 Major` |

---

## 2. Bảng Tóm tắt Độ phủ Truy vết Chéo (Traceability Summary)

*(Trích xuất từ lệnh `python3 ./scripts/audit_spec_traceability.py <thu-muc-dac-ta> --require-tc`)*

| Chỉ số Truy vết | Số lượng | Chi tiết Mã định danh / Trạng thái |
| :--- | :---: | :--- |
| **Quy tắc Nghiệp vụ đã khai báo (`BR-xx`)** | 5 | `BR-01`, `BR-02`, `BR-03`, `BR-04`, `BR-05` |
| **Yêu cầu Chức năng đã khai báo (`FR-xx`)** | 4 | `FR-01`, `FR-02`, `FR-03`, `FR-04` |
| **Yêu cầu Phi chức năng (`NFR-xx`)** | 3 | `NFR-01`, `NFR-04`, `NFR-07` |
| **Use Case / User Story đã ánh xạ (`UC-xx` / `US-xx`)** | 3 | `UC-01`, `UC-02`, `US-01` (đã phủ `FR-01..FR-03`) |
| **Kịch bản Kiểm thử UAT (`TC-xx`)** | 6 | `TC-01`..`TC-06` (đã phủ `FR-01..FR-03`) |
| **Yêu cầu `FR-xx` mồ côi (Chưa có UC/US/TC)** | **1** | `FR-04` (Thiếu đặc tả `UC-xx` / `US-xx` và `TC-xx`) |
| **Mã `BR-xx` không tồn tại nhưng bị tham chiếu** | 0 | Không có |
| **Điểm chờ xác nhận còn tồn đọng (`CẦN XÁC NHẬN`)** | 0 | Đã đóng sạch (`0` điểm treo) |

---

## 3. Danh mục Lỗi Xếp theo Mức độ Nghiêm trọng (`REV-xx`)

| Mã Lỗi | Quy tắc | Mức độ | Tài liệu & Vị trí | Mô tả Chi tiết Lỗi | Giải pháp Khắc phục Cụ thể | Phụ trách & Hạn xử lý |
| :---: | :---: | :---: | :--- | :--- | :--- | :--- |
| `DEF-01` | `REV-01` | **Critical** | `brd.md §4.2` / `usecase-spec.md` | Yêu cầu Must-Have `FR-04` (Hậu kiểm hồ sơ eKYC vùng xám) chưa được ánh xạ sang bất kỳ `UC-xx`, `US-xx` hay `TC-xx` nào. | Bổ sung `UC-03` (Thẩm định hồ sơ eKYC cần hậu kiểm) và gắn `TC-07..TC-09` phủ `FR-04`. | Lead BA · `YYYY-MM-DD` |
| `DEF-02` | `REV-02` / `REV-14` | **Critical** | `api-spec.md §3.1 POST /v1/transfers` | API hạch toán chuyển tiền thiếu header `Idempotency-Key` và chưa đặc tả phản hồi `409 Conflict` khi gửi trùng lệnh. | Bắt buộc truyền `Idempotency-Key` chuẩn UUIDv4 (TTL 24h) và bổ sung mã phản hồi `409` chống trừ tiền hai lần. | Tech Lead + BA · `YYYY-MM-DD` |
| `DEF-03` | `REV-15` | **Major** | `screen-spec.md §2.4` | Màn hình Hậu kiểm thiếu trạng thái *Không đủ quyền (`403`)* và chưa tách quyền xuất báo cáo PII giữa `Chuyên viên Hậu kiểm` với `Cấp Phê duyệt`. | Bổ sung đủ 5 trạng thái UI và bảng phân quyền RBAC (`Xem / Duyệt / Từ chối / Xuất PII`). | Product BA · `YYYY-MM-DD` |
| `DEF-04` | `REV-07` | **Minor** | `usecase-spec.md UC-02` | Nhánh luồng thay thế đang đánh ký hiệu `Nhánh B` thay vì bám theo bước Luồng chính `4a`. | Đổi mã nhánh thành `4a` và ghi rõ bước quay lại (`Quay lại Bước 5 Luồng chính`). | Product BA · `YYYY-MM-DD` |

---

## 4. Danh mục Kiểm tra Tái thẩm định (Re-Audit Checklist)
- [ ] Toàn bộ lỗi `Critical` đã được khắc phục trực tiếp trên bộ tài liệu đặc tả.
- [ ] Chạy lại `python3 ./scripts/audit_spec_traceability.py <thu-muc-dac-ta> --require-tc` trả về exit code `0`.
- [ ] Toàn bộ biểu đồ trạng thái `.puml` đảm bảo liên thông, không có trạng thái cụt.
