---
name: ba-sql-analytics-report
description: >-
  Viết truy vấn SQL chẩn đoán & đối soát dữ liệu an toàn cho ITBA (bắt bản ghi mồ côi LEFT JOIN IS NULL,
  tìm trùng lặp ROW_NUMBER, kiểm tra NULL/trạng thái treo, đối soát sổ cái vs. giao dịch chuẩn DECIMAL)
  và đặc tả Báo cáo Vận hành / BI KPI (RPT-xx, KPI-xx) chặt chẽ gồm công thức tử/mẫu số, giờ khóa sổ
  T+0/T+1, múi giờ, làm tròn HALF_UP, phân quyền che mờ PII và giới hạn xuất Excel/CSV.
  Dùng khi cần "viết SQL đối soát", "đặc tả báo cáo", "BI dashboard spec", "công thức KPI", "data profiling".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: data-analytics
  sdlc_phase: phase-5-data-cutover
---

# Truy vấn SQL Chẩn đoán Đối soát & Đặc tả Báo cáo BI / Vận hành (ITBA Standard)

## Mục tiêu & Ngữ cảnh
Trang bị cho IT Business Analyst năng lực kép: (1) viết **truy vấn SQL chỉ đọc (read-only) phục vụ chẩn đoán lỗi dữ liệu và đối soát tài chính chính xác**, và (2) đặc tả chặt chẽ **Báo cáo Vận hành & Chỉ số BI/KPI (`RPT-xx` / `KPI-xx`)** để Khối Tài chính - Kế toán, Vận hành và Kỹ thuật Dữ liệu luôn ra khớp một con số duy nhất.

Phần lớn lỗi sai lệch số liệu trên Dashboard hay báo cáo đối soát không phải do kỹ sư viết sai cú pháp SQL, mà do BA bỏ ngỏ định nghĩa *"Doanh thu ngày"* có trừ giao dịch hoàn hủy hay không, lấy theo giờ tạo (`created_at`) hay ngày hạch toán (`posting_date`), dùng số thực dấu phẩy động gây lệch xu lẻ, hoặc quên giới hạn dòng khi xuất Excel.

### Khi KHÔNG dùng skill này (When NOT to Use — Negative Routing)
- **Lập tài liệu ánh xạ chuyển đổi dữ liệu (DMS), quy tắc làm sạch và kịch bản Cutover Golive từ hệ thống cũ sang mới** -> Chuyển sang `ba-data-migration-cutover`.
- **Viết đặc tả yêu cầu chức năng tổng thể (`FR-xx`, `BR-xx`, `NFR-xx`) cấp dự án** -> Chuyển sang `ba-brd-writer`.
- **Thiết kế bộ kịch bản kiểm thử nghiệm thu UAT (`TC-xx`) và ma trận truy vết RTM** -> Chuyển sang `ba-uat-test-suite`.

## Cổng Kiểm tra Đầu vào
Trước khi viết truy vấn SQL hoặc đặc tả `RPT-xx` / `KPI-xx`, kiểm tra 3 nhóm thông tin đầu vào:
1. **Cấu trúc Bảng & Độ mịn dữ liệu (Grain)** (tên bảng, khóa chính/khóa ngoại, danh mục mã trạng thái, kiểu dữ liệu cột số tiền, mỗi dòng đại diện cho đơn hàng hay bút toán).
2. **Quy tắc Khóa sổ Kế toán & Múi giờ (Cut-Off & Timezone)** (`T+0` vận hành tức thời hay `T+1` chốt sổ cuối ngày EOD, giờ khóa sổ chính xác và múi giờ chuẩn như `UTC+07:00`).
3. **Vai trò Xem báo cáo, Dữ liệu nhạy cảm PII & Giới hạn Xuất file** (phân quyền theo chi nhánh/đối tác, quy tắc che mờ CCCD/tài khoản, số dòng tối đa xuất đồng bộ).

Nếu chưa rõ tên cột thực tế hoặc quy định khóa sổ, vẫn sinh đầy đủ tài liệu và câu lệnh SQL mẫu theo [templates/report-spec-template.md](./templates/report-spec-template.md) và [templates/diagnostic-queries-template.sql](./templates/diagnostic-queries-template.sql), đồng thời gắn nhãn `[CẦN XÁC NHẬN]` rõ ràng — **tuyệt đối không tự suy diễn quy tắc loại trừ kế toán hay tự bịa tên cột như sự thật đã chốt**.

## Quy trình thực hiện

1. **Khảo sát Chất lượng Dữ liệu & Bóc tách Lệch Đối soát bằng SQL An toàn:**
   - Sử dụng bộ mẫu chuẩn tại [templates/diagnostic-queries-template.sql](./templates/diagnostic-queries-template.sql) và quy tắc trong [references/ba-sql-and-bi-rules.md](./references/ba-sql-and-bi-rules.md):
     - **Bắt bản ghi mồ côi (Orphan Detection):** Dùng `LEFT JOIN parent p ON c.parent_id = p.id WHERE p.id IS NULL` (an toàn hơn `NOT IN` vì `NOT IN` trả về 0 dòng nếu tập con dính bất kỳ giá trị `NULL` nào).
     - **Phát hiện bản ghi trùng lặp (Duplicate Detection):** Dùng `ROW_NUMBER() OVER (PARTITION BY business_key ORDER BY created_at ASC)` để tách bản ghi gốc (`rn = 1`) và các bản ghi bị nhân bản (`rn > 1`).
     - **Thống kê NULL & Giao dịch treo quá SLA:** Gom nhóm bằng `SUM(CASE WHEN ... THEN 1 ELSE 0 END)` kết hợp bộ lọc khoảng thời gian có đánh chỉ mục (index).
     - **Đối soát Sổ cái vs. Giao dịch (Ledger Reconciliation):** Gom nhóm từng bảng về cùng độ mịn (grain) bên trong các khối CTE riêng biệt *trước khi* nối bảng, ép kiểu tiền tệ sang `DECIMAL(18,2)` kèm `COALESCE(..., 0)`.
   - *Lý do:* Nối trực tiếp hai bảng quan hệ `1:N` trước khi gọi hàm `SUM()` sẽ gây nhân bản dòng (fan-out), tạo ra số lệch đối soát giả.

2. **Đặc tả Báo cáo (`RPT-xx`) & Công thức Chỉ số (`KPI-xx`) Không Đa nghĩa:**
   - Soạn thảo theo khung [templates/report-spec-template.md](./templates/report-spec-template.md):
     - **Công thức Tử số / Mẫu số Tường minh:** Viết rõ cả lời văn nghiệp vụ lẫn biểu thức SQL (`Numerator / NULLIF(Denominator, 0)`), chỉ định rõ các trạng thái loại trừ (`CANCELLED`, `REVERSED`, tài khoản test nội bộ).
     - **Độ mịn (Grain), Chiều phân tích & Bộ lọc bắt buộc:** Định nghĩa 1 dòng báo cáo là gì, khoảng ngày tra cứu mặc định và trần tối đa cho phép truy vấn trực tiếp (VD: tối đa `31 ngày`).
     - **Khung giờ Khóa sổ, Độ tươi dữ liệu & Múi giờ:** Tách bạch báo cáo vận hành `T+0` (độ trễ replica `<= 60s`) với báo cáo đối soát tài chính `T+1` (`00:30 UTC+07:00` sau khi chạy xong EOD Core) và chốt cột thời gian neo (`posting_date` vs. `created_at`).
     - **Độ chính xác & Quy tắc Làm tròn (`HALF_UP`):** Bắt buộc dùng `DECIMAL`, làm tròn `HALF_UP` sau khi cộng tổng để tổng các dòng chi tiết khớp tuyệt đối (`0.00` sai số) với thẻ tổng hợp đầu trang.

3. **Thiết lập Phân quyền RBAC, Che mờ PII & Giới hạn Xuất CSV/Excel:**
   - Quy định rõ phạm vi dữ liệu theo vai trò (chi nhánh/merchant), che mờ thông tin nhạy cảm (`079******412`), giới hạn xuất file trực tiếp trên giao diện (`<= 10.000 dòng`), cơ chế đẩy hàng đợi bất đồng bộ cho tập dữ liệu lớn và ghi nhật ký kiểm toán bắt buộc.
   - Xem ví dụ hoàn chỉnh đối soát Cổng thanh toán QR vs. Sổ cái Core tại [references/worked-example-reconciliation-report.md](./references/worked-example-reconciliation-report.md).

4. **Kiểm định Tự động Cú pháp SQL & Đặc tả Báo cáo:**
   - Chạy script kiểm tra tại [scripts/validate_sql_and_report.py](./scripts/validate_sql_and_report.py) cho cả file `.md` và `.sql`:
     ```bash
     python3 scripts/validate_sql_and_report.py <report-spec.md> <diagnostic-queries.sql>
     ```
   - Sửa triệt để mọi lỗi `SELECT *` thiếu `LIMIT`, `JOIN` thiếu `ON`/`USING`, ép kiểu tiền sang `FLOAT`/`REAL`, hoặc thiếu công thức/giờ khóa sổ/múi giờ trong `RPT-xx`/`KPI-xx`.

- **Cấu hình / Schema tĩnh (`assets/`):** [kpi-cutoff-rounding-config.json](./assets/kpi-cutoff-rounding-config.json) — Cấu hình mốc chốt sổ KPI, quy tắc làm tròn HALF_UP & giới hạn xuất báo cáo.

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG viết `SELECT *` không có `LIMIT` trên bảng giao dịch thực tế:** Quét toàn bộ bảng (full-table scan) gây nghẽn I/O và treo DB replica; luôn chỉ định rõ tên cột và lọc theo phân vùng ngày.
- **KHÔNG ép kiểu cột tiền tệ hoặc hàm `SUM()` sang `FLOAT`, `REAL` hay `DOUBLE`:** Sai số nhị phân dấu phẩy động làm lệch số dư đối soát cuối kỳ; bắt buộc dùng `DECIMAL` / `NUMERIC`.
- **KHÔNG viết `JOIN` thiếu điều kiện `ON` hoặc `USING`** (tích Đề-các làm nổ số dòng) hoặc nối trực tiếp hai bảng chi tiết `1:N` trước khi gom nhóm trong CTE.
- **KHÔNG dùng `NOT IN (SELECT cot_co_the_null ...)` để tìm bản ghi mồ côi:** Chỉ cần 1 dòng `NULL` trong truy vấn con sẽ khiến kết quả trả về rỗng hoàn toàn; hãy dùng `LEFT JOIN ... IS NULL` hoặc `NOT EXISTS`.
- **KHÔNG bỏ trống múi giờ hoặc cột mốc thời gian chốt sổ:** Lệch giữa `UTC` trong CSDL và `UTC+07:00` trên file đối soát đối tác sẽ đẩy toàn bộ giao dịch khung `00:00–06:59` sang sai ngày kế toán.

## Đầu ra chuẩn
1. **Tài liệu Đặc tả Báo cáo & KPI (`RPT-xx`, `KPI-xx`)** theo mẫu [templates/report-spec-template.md](./templates/report-spec-template.md).
2. **Bộ Truy vấn SQL Chẩn đoán & Đối soát Chỉ đọc** theo mẫu [templates/diagnostic-queries-template.sql](./templates/diagnostic-queries-template.sql).
3. **Kết quả kiểm định PASS (`0` lỗi)** từ [scripts/validate_sql_and_report.py](./scripts/validate_sql_and_report.py).
4. **Bàn giao Bước tiếp theo (Handoff):** Chuyển hóa truy vấn đối soát vào kịch bản chuyển đổi dữ liệu tại `ba-data-migration-cutover` hoặc sinh ca kiểm thử báo cáo `TC-xx` tại `ba-uat-test-suite`.
