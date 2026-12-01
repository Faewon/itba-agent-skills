# Tài liệu tham chiếu: Bộ Tiêu chuẩn Review Đặc tả Độc lập 16 Quy tắc (`REV-01`..`REV-16`)

## 1. Phân loại Mức độ Lỗi & Quy tắc Kết luận Nghiệm thu

| Mức độ | Bản chất & Tác động | Ví dụ Điển hình |
| :---: | :--- | :--- |
| **Critical** | Chặn đứng tiến độ Dev/QC hoặc gây rủi ro bảo mật, tuân thủ, sai lệch tiền tệ, treo hệ thống | Thiếu `Idempotency-Key` trên API thanh toán; State Diagram bị cụt (`dead-end`); `FR-xx` Must-Have mồ côi; bản chốt còn sót `[CẦN XÁC NHẬN]`; thiếu khóa ngoại PK/FK hoặc Audit Log giao dịch |
| **Major** | Gây hiểu sai nghiệp vụ, phải đập đi làm lại trong Sprint hoặc không viết được kịch bản test | NFR cảm tính (*"nhanh, bảo mật"*); nhầm `Trigger` với `Pre-Condition`; vẽ Sequence Flow nét liền xuyên Pool BPMN; thiếu ma trận phân quyền RBAC hoặc thiếu bảng mã lỗi API |
| **Minor** | Lỗi trình bày, đánh số thứ tự hoặc thiếu thông tin quản lý phiên bản | Đánh số nhánh rẽ không đồng nhất (`4a`/`5b`); thiếu ngày cập nhật hoặc mã phiên bản tài liệu |

### Ngưỡng Phán quyết (Sign-Off Gate)
- **ĐẠT (`PASS`):** `0 Critical` **VÀ** `<= 2 Major` (mỗi lỗi `Major` phải gán rõ người chịu trách nhiệm và hạn khắc phục).
- **CHƯA ĐẠT (`FAIL — Yêu cầu chỉnh sửa`):** Có từ `1 Critical` trở lên **HOẶC** `>= 3 Major`.

---

## 2. Danh mục 16 Quy tắc Kiểm soát Chất lượng ITBA (`REV-01` .. `REV-16`)

| Mã Quy tắc | Mức độ Mặc định | Chiều Kiểm tra | Yêu cầu Đạt chuẩn / Nội dung Soát lỗi |
| :---: | :---: | :--- | :--- |
| **`REV-01`** | **Critical** | **Truy vết Yêu cầu (`BR` ↔ `FR` ↔ `UC/US`)** | Mọi `FR-xx` nhóm `Must Have` phải liên kết ngược về `BR-xx` và ánh xạ xuôi sang ít nhất một `UC-xx`, `US-xx` hoặc `SYS-xx`; không có `FR-xx` mồ côi hay mã `BR-xx` ma. |
| **`REV-02`** | **Critical** | **Bảo mật, PII & Toàn vẹn Giao dịch Tài chính** | Mã hóa/che mờ PII trong DB & log; bắt buộc `Idempotency-Key` cho API biến đổi số dư/trạng thái; áp dụng Maker–Checker cho thao tác nhạy cảm; cấm nhận hồ sơ KYC qua ứng dụng chat ngoài. |
| **`REV-03`** | **Critical** | **Đóng toàn bộ Điểm Chưa Chốt ở Bản Ký duyệt** | Tài liệu trình ký (Sign-Off) không còn bất kỳ nhãn `[CẦN XÁC NHẬN]` / `[TO BE CONFIRMED]` nào chưa giải quyết. |
| **`REV-04`** | **Major** | **Lượng hóa Yêu cầu Phi chức năng (`NFR-xx`)** | Độ trễ (`p95`/`p99` ms), thông lượng TPS, cam kết SLA (`99.9%`), thời hạn lưu trữ và giới hạn tần suất (rate limit) phải có con số đo được — cấm từ cảm tính (*"nhanh, mượt, chịu tải tốt"*). |
| **`REV-05`** | **Major** | **Tách bạch Phạm vi Đa kênh (App vs. Ops Portal)** | Tách rõ chức năng dành cho Khách hàng cuối (App/Web) với công cụ Hậu kiểm/Quản trị nội bộ (Ops/Admin Portal). |
| **`REV-06`** | **Major** | **Phân nhóm Stakeholder & Ma trận RACI** | Không gán nhầm Khách hàng bên ngoài hoặc Đối tác làm `Strategy Owner` hay cấp phê duyệt nghiệm thu nội bộ. |
| **`REV-07`** | **Major** | **Chuẩn Ngữ nghĩa Use Case (`UC-xx`)** | Phân biệt đúng `Trigger` (sự kiện kích hoạt) vs `Pre-Condition` (trạng thái sẵn có), `Alternative Flow` (`4a` — vẫn thành công) vs `Exception Flow` (`E1` — lỗi); đúng chiều `<<extend>>`; cấm `<<include>> Đăng nhập`. |
| **`REV-08`** | **Major** | **Chuẩn User Story Agile & BDD (`US-xx`)** | Vai trò cụ thể (không viết *"Là người dùng"*), tách lát cắt dọc theo INVEST (`<= 5` AC), tối thiểu `>= 2` khối `Giả sử/Khi/Thì` (`Given/When/Then`) bao phủ cả Happy Path, biên và lỗi. |
| **`REV-09`** | **Critical** | **Đồ thị Trạng thái UML State Diagram** | Mỗi sơ đồ chỉ biểu diễn 1 Object; mọi trạng thái đều đi tới được từ `[*]`, không có trạng thái cụt (`dead-end`), đủ nhánh `Rejected`, `Expired`, `Cancelled`. |
| **`REV-10`** | **Major** | **Luồng Điều khiển UML Activity Diagram** | Phân làn Swimlane rõ ràng, nhánh rẽ điều kiện có nhãn loại trừ nhau, cặp `fork`/`end fork` cân xứng và vòng lặp có điều kiện dừng. |
| **`REV-11`** | **Major** | **Chuẩn Cấu trúc BPMN 2.0** | Mũi tên nét liền (Sequence Flow) tuyệt đối không cắt qua ranh giới Pool (giao tiếp liên Pool bắt buộc dùng Message Flow nét đứt); đủ Gateway và Boundary Timer/Error Event. |
| **`REV-12`** | **Major** | **Nhất quán Thuật ngữ Nghiệp vụ & OOA** | Tên thực thể và tập trạng thái đồng nhất xuyên suốt từ BRD, SRS đến DB và API (không gọi lẫn lộn một thực thể bằng nhiều tên khác nhau). |
| **`REV-13`** | **Critical** | **Toàn vẹn Mô hình Dữ liệu ERD & Data Dictionary** | Khai báo đủ khóa PK/FK & Unique, bội số quan hệ khớp `BR-xx`, gắn nhãn dữ liệu nhạy cảm PII, đủ cột truy vết (`created_at`, `updated_at`, `status`) khớp State Diagram. |
| **`REV-14`** | **Critical** | **Hợp đồng Tích hợp API & Sequence Diagram** | Đủ HTTP Method/Endpoint, kiểu dữ liệu & ràng buộc Request/Response, bảng mã lỗi (`400/401/403/404/409/422/429/5xx`), cơ chế timeout/retry và Sequence Diagram bao phủ cả luồng callback bất đồng bộ lẫn nhánh lỗi. |
| **`REV-15`** | **Major** | **Đặc tả Màn hình UI/UX & Phân quyền RBAC** | Đặc tả kiểu trường/ràng buộc nhập liệu, đủ 5 trạng thái giao diện (*Đang tải, Trống, Có dữ liệu, Báo lỗi, Không đủ quyền*) và bảng ma trận phân quyền RBAC (`Xem / Tạo / Sửa / Duyệt / Xuất file`). |
| **`REV-16`** | **Critical** | **Truy vết Kiểm thử Nghiệm thu UAT (`TC-xx`)** | Mọi `FR-xx` và `BR-xx` trọng yếu phải được phủ bởi ít nhất một kịch bản UAT `TC-xx` bao quát luồng chuẩn, biên, ngoại lệ và phân quyền (`--require-tc`). |

---

## 3. Các Lệnh Kiểm chứng Truy vết Tự động

```bash
# Kiểm tra nghiêm ngặt bản trình ký Sign-Off (bắt lỗi FR mồ côi, BR ma và nhãn CẦN XÁC NHẬN còn sót)
python3 ./scripts/audit_spec_traceability.py duong_dan/thu_muc_dac_ta/

# Kiểm tra cổng bàn giao UAT bắt buộc độ phủ TC-xx cho toàn bộ FR-xx
python3 ./scripts/audit_spec_traceability.py brd.md use-cases.md uat-test-cases.md --require-tc

# Kiểm tra bản nháp giai đoạn phân tích sớm (cho phép còn nhãn CẦN XÁC NHẬN)
python3 ./scripts/audit_spec_traceability.py duong_dan/ban_nhap/ --allow-tbc
```
