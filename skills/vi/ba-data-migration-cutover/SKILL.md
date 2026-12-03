---
name: ba-data-migration-cutover
description: >-
  Soạn đặc tả Chuyển đổi Dữ liệu (Data Migration DMS) & Kịch bản Cutover Go-Live khép kín gồm Phạm vi
  chuyển đổi (live OLTP vs. lưu trữ lạnh), Bảng ánh xạ Nguồn–Đích (MAP-xx), Quy tắc làm sạch & cách ly
  dữ liệu bẩn (CLN-xx), Đối soát trước/sau ETL về Số dòng & Tổng số dư tài chính (sai số 0.00), và
  Cutover/Rollback Runbook từng phút (Đóng băng dữ liệu, cổng Go/No-Go, Điểm không thể quay lui). Dùng khi
  cần "chuyển đổi dữ liệu", "data migration", "mapping nguồn đích", "kịch bản cutover", "rollback go-live".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: data-migration
  sdlc_phase: phase-5-data-cutover
---

# BA Đặc tả Chuyển đổi Dữ liệu (DMS), Đối soát & Kịch bản Cutover Go-Live

## Mục tiêu & Ngữ cảnh
Kiểm soát giai đoạn rủi ro cao nhất khi nâng cấp Core Banking, Ví điện tử, ERP hoặc CRM: kết hợp **Bảng Ánh xạ Dữ liệu Nguồn–Đích (DMS)** tới từng cột, **Quy tắc Làm sạch & Cách ly Dữ liệu Bẩn (`CLN-xx`)**, **Đối soát Tài chính Sai số `0.00` (`REC-xx`)**, và **Kịch bản Cutover & Rollback từng phút (`CUT-xx` / `RBK-xx`)**.

Thực tế triển khai hệ thống lõi hiếm khi thất bại vì lỗi giao diện mới, mà thường vỡ trận lúc 03:00 sáng ngày Go-Live do dữ liệu `NULL`/trùng khóa từ hệ thống cũ làm gãy ràng buộc bảng đích, lệch vài đồng lãi dự thu, hoặc quá giờ mở cửa giao dịch mà không có mốc **Điểm không thể quay lui (Point of No Return)** và kịch bản Rollback đã diễn tập.

### Khi KHÔNG dùng (Negative Routing)
- **Đặc tả báo cáo BI/vận hành định kỳ (`RPT-xx`, `KPI-xx`) hoặc viết SQL đối soát giao dịch hàng ngày không gắn với chuyển đổi hệ thống** → Dùng `ba-sql-analytics-report`.
- **Phân tích khoảng cách hiện trạng – mục tiêu (`GAP`) hoặc xác định đối tượng nghiệp vụ (`OOA`)** → Dùng `ba-gap-ooa`.
- **Đánh giá tác động Yêu cầu Thay đổi (`CR-xx`) trên tài liệu đã chốt baseline** → Dùng `ba-change-request-impact`.

## Cổng Kiểm tra Đầu vào
Trước khi viết đặc tả chuyển đổi dữ liệu và cutover, kiểm tra đủ 3 nhóm đầu vào:
1. **Schema Hệ thống Nguồn & Đích** (danh sách bảng, khóa chính/khóa duy nhất, bảng mã ký tự TCVN3/UTF-8, danh mục mã trạng thái, sản lượng bản ghi lịch sử).
2. **Chính sách Lưu trữ & Cắt dữ liệu** (nhóm bản ghi đang hoạt động vs. đã đóng trong bao nhiêu tháng được đưa sang DB OLTP mới vs. đưa sang Kho lưu trữ lạnh).
3. **Khung giờ Bảo trì & Ràng buộc Vận hành** (thời gian downtime tối đa cho phép, hàng đợi đối tác liên thông, đầu mối Tài chính/Kế toán ký duyệt).

Nếu thiếu thống kê dữ liệu bẩn hoặc khung giờ bảo trì, vẫn sinh khung kế hoạch đầy đủ từ [templates/migration-cutover-template.md](./templates/migration-cutover-template.md) và đánh dấu điểm chưa rõ là `[CẦN XÁC NHẬN]` — **tuyệt đối không tự bịa giá trị PII giả hoặc cho phép sai số đối soát tài chính lớn hơn `0.00`**.

## Quy trình thực hiện

1. **Khoanh vùng Phạm vi Chuyển đổi, Chiến lược & Thứ tự Nạp theo Khóa ngoại:**
   - Chọn chiến lược phù hợp (`Big-Bang trong khung bảo trì`, `Cuốn chiếu theo Chi nhánh/Tập khách hàng`, hoặc `Chạy song song Dual-Write`) theo hướng dẫn tại [references/migration-reconciliation-cutover.md](./references/migration-reconciliation-cutover.md).
   - Tách bạch **Tập dữ liệu nạp vào DB OLTP Đích** (tài khoản `ACTIVE`/`FROZEN` + tài khoản `CLOSED` trong 24 tháng) với **Tập lưu trữ lạnh (`Cold Archive`)**.
   - Quy định cứng **Thứ tự nạp phụ thuộc khóa ngoại**: `Danh mục tham chiếu/GL → Hồ sơ Khách hàng (CIF) → Tài khoản & Số dư → Phong tỏa/Tạm giữ → Lệnh treo chưa tất toán`.

2. **Thiết lập Bảng Ánh xạ Nguồn–Đích (`MAP-xx`) & Quy tắc Làm sạch (`CLN-xx`):**
   - Điền đầy đủ bảng DMS theo mẫu [templates/migration-cutover-template.md](./templates/migration-cutover-template.md): `Bảng.Cột Nguồn + Kiểu`, `Bảng.Cột Đích + Ràng buộc`, `Quy tắc Biến đổi / Ánh xạ Enum`, và `Xử lý Null / Dữ liệu bẩn`.
   - Tuyệt đối không nhồi chuỗi hằng số giả như `'000000000000'` vào cột CCCD/SĐT có ràng buộc `UNIQUE` (sẽ nổ lỗi ngay ở bản ghi bẩn thứ 2); dùng `NULL` kèm cờ `rekyc_required = TRUE` hoặc đẩy bản ghi nháp không số dư sang bảng `etl_quarantine`.

3. **Đặc tả Khung Đối soát 3 Tầng Trước & Sau ETL (`REC-xx`):**
   - Bắt buộc vượt qua đủ 3 tầng đối soát tự động trước khi mở luồng giao dịch:
     - **Tầng 1 (Đầy đủ số lượng bản ghi — `COUNT`):** `COUNT(Nguồn trong phạm vi) - COUNT(Cách ly đã duyệt) = COUNT(Đích đã nạp)` (`sai lệch không giải trình = 0`).
     - **Tầng 2 (Tổng kiểm soát tài chính — `SUM`):** Nhóm theo `loại tiền`, `mã sản phẩm`, `trạng thái` so khớp `SUM(số dư sổ cái)`, `SUM(số tiền phong tỏa)`, `SUM(lãi dự thu)`. **Sai số cho phép bắt buộc = `0.00`**.
     - **Tầng 3 (Kiểm thử mẫu chuẩn — Golden Sample):** Kiểm tra hiển thị UI/API trên `20–50` tài khoản đại diện (VIP, đóng băng, thấu chi, ngoại tệ).
   - Xem ví dụ thực tế chuyển đổi tài khoản CASA tại [references/worked-example-account-migration.md](./references/worked-example-account-migration.md).

4. **Xây dựng Kịch bản Cutover Từng Phút & Kế hoạch Quay lui (`CUT-xx` / `RBK-xx`):**
   - Đặc tả mốc giờ (`UTC+07:00`), người chịu trách nhiệm và tiêu chí hoàn thành qua 5 cổng:
     1. **Đóng băng dữ liệu (Data Freeze):** Chặn ghi từ App/Web, dừng cron job/webhook, xả hết message queue, chuyển DB Nguồn sang `READ ONLY` và chụp số liệu gốc.
     2. **Thực thi ETL & Reset Sequence:** Chạy pipeline nạp dữ liệu, cập nhật lại `sequence` / `index`.
     3. **Đối soát & Smoke UAT:** Chạy `REC-01..03` và kịch bản smoke test nghiệp vụ.
     4. **Cổng Quyết định Go / No-Go & Điểm không thể quay lui (Point of No Return — PoNR):** Chốt cứng mốc giờ giới hạn cần Kế toán trưởng + Nghiệp vụ + IT ký duyệt *trước khi* mở kết nối khách hàng thật.
     5. **Kịch bản Rollback / Hoàn tác (`RBK-xx`):** Các bước cụ thể trỏ lại API Gateway/DNS về DB Nguồn nguyên vẹn nếu tuyên bố `No-Go` trước mốc PoNR.

5. **Tự kiểm định bằng Script:**
   - Chạy [scripts/validate_migration_plan.py](./scripts/validate_migration_plan.py) trên tài liệu đầu ra:
     ```bash
     python3 scripts/validate_migration_plan.py <duong-dan-file-migration.md>
     ```
   - Sửa triệt để mọi cảnh báo thiếu bảng DMS, thiếu quy tắc làm sạch, thiếu đối soát `COUNT`/`SUM`, thiếu cửa sổ Đóng băng dữ liệu, cổng Go/No-Go hoặc kế hoạch Rollback.

- **Cấu hình / Schema tĩnh (`assets/`):** [reconciliation-gates-config.json](./assets/reconciliation-gates-config.json) — Cấu hình ngưỡng đối soát sai số 0.00 & quỹ thời gian dự phòng Rollback.

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG BAO GIỜ chấp nhận sai số số dư tài chính `<> 0.00` khi chuyển đổi:** Dù chỉ lệch `1 VND` chưa có chứng từ hạch toán điều chỉnh được ký duyệt cũng sẽ trượt kiểm toán.
- **KHÔNG BAO GIỜ Go-Live mà chưa diễn tập toàn tải (Dress Rehearsal)** trên dữ liệu kích thước thật để đo chính xác thời gian chạy ETL.
- **KHÔNG BAO GIỜ ghi đè hoặc sửa trực tiếp trên CSDL Nguồn trong quá trình ETL:** Hệ thống cũ phải giữ nguyên vẹn ở chế độ `READ ONLY` để đảm bảo khả năng Rollback tức thì trước mốc PoNR.
- **KHÔNG BAO GIỜ quên cập nhật lại bộ đếm tự tăng (`sequence` / `serial`)** trên bảng Đích sau khi nạp khóa cũ.
- **KHÔNG BAO GIỜ đặt mốc Go/No-Go sát 100% khung giờ bảo trì:** Phải dành tối thiểu `40–60 phút` dự phòng để kịp chạy Rollback và kiểm tra lại hệ thống cũ trước giờ mở cửa.

## Đầu ra chuẩn
1. **Tài liệu Đặc tả Chuyển đổi Dữ liệu & Cutover Runbook** theo mẫu [templates/migration-cutover-template.md](./templates/migration-cutover-template.md).
2. **Kết quả kiểm định `PASS` (`0` lỗi)** từ [scripts/validate_migration_plan.py](./scripts/validate_migration_plan.py).
3. **Bàn giao bước tiếp theo:** Kết hợp `ba-sql-analytics-report` để viết bộ câu lệnh SQL đối soát chi tiết và `ba-uat-test-suite` cho kịch bản kiểm thử nghiệm thu sau chuyển đổi (`TC-xx`).
