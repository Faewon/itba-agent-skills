---
name: ba-uat-test-suite
description: >-
  Soạn Kế hoạch Kiểm thử Nghiệm thu (UAT Plan), bộ Kịch bản Kiểm thử 6 nhóm (TC-xx: Happy Path,
  Luồng thay thế, Tiêu cực/Ngoại lệ, Giá trị biên BVA, Phân quyền RBAC/4-Mắt, Bất đồng bộ / Chống
  bấm đúp Idempotency), Ma trận Dữ liệu Test, Ma trận Truy vết RTM toàn trình (OBJ -> BR -> FR ->
  UC/US -> TC) và Biên bản Ký duyệt Nghiệm thu kiểm định bằng scripts/validate_uat_coverage.py.
  Dùng khi cần "viết UAT", "test case nghiệm thu", "kế hoạch UAT", "ma trận RTM", "sign-off UAT".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: quality-governance
  sdlc_phase: phase-6-qa-governance
---

# BA Kế hoạch UAT, Bộ Kịch bản Kiểm thử 6 Nhóm (`TC-xx`) & Ma trận RTM Toàn trình

## Mục tiêu & Ngữ cảnh
Chuẩn hóa giai đoạn **Đánh giá Giải pháp & Kiểm thử Chấp nhận Người dùng (UAT)** trước giờ phát hành — kết hợp **Tiêu chí Bắt đầu / Kết thúc UAT (Entry/Exit Criteria)**, **Bộ Test Case 6 nhóm rủi ro (`TC-xx`)**, **Ma trận Dữ liệu Test ẩn danh**, **Ma trận Truy vết 2 chiều (`OBJ -> BR -> FR -> UC/US -> TC`)**, và **Biên bản Nghiệm thu (Sign-Off Pack)** được kiểm chứng tự động bởi [scripts/validate_uat_coverage.py](./scripts/validate_uat_coverage.py).

Lý do phổ biến nhất khiến lỗi nghiêm trọng lọt qua UAT lên Production là kịch bản UAT chỉ kiểm tra mỗi luồng suôn sẻ (Happy Path) mà bỏ qua điểm biên (`17 tuổi 364 ngày` vs. `đủ 18 tuổi`), không thử trường hợp người khởi tạo tự bấm duyệt (vi phạm 4 mắt), và không thử bấm đúp gửi trùng `Idempotency-Key`.

### Khi KHÔNG dùng (Negative Routing)
- **Rà soát chất lượng tài liệu BRD/SRS/UML/BPMN *trước khi* bàn giao cho Dev code** → Dùng `ba-spec-reviewer`.
- **Viết User Story (`US-xx`) và tiêu chí chấp nhận `Given/When/Then` cấp độ Sprint** → Dùng `ba-user-story`.
- **Thiết kế đối soát SQL chuyển đổi dữ liệu lịch sử & kịch bản Cutover đêm Go-Live** → Dùng `ba-data-migration-cutover`.

## Cổng Kiểm tra Đầu vào
Trước khi lập bộ tài liệu UAT, kiểm tra rõ 3 nhóm thông tin:
1. **Tài liệu Baseline đã chốt** (`FR-xx`, `BR-xx`, `UC-xx`/`US-xx`, bảng validation màn hình, bảng mã lỗi API).
2. **Cấu hình Môi trường UAT Sandbox** (giả lập hay kết nối thật cổng SMS OTP/OCR/Napas, danh sách tài khoản test cho từng quyền RBAC).
3. **Hội đồng Nghiệm thu Ký duyệt** (Product Owner, Vận hành, Tuân thủ/Quản trị rủi ro, QA Lead).

Nếu chưa chốt cấu hình sandbox hoặc SLA xử lý lỗi, vẫn dựng đầy đủ tài liệu theo mẫu [templates/uat-test-suite-template.md](./templates/uat-test-suite-template.md) và đánh dấu điểm chờ chốt là `[CẦN XÁC NHẬN]` (dùng cờ `--allow-tbc` khi kiểm tra bản nháp; giải quyết sạch `100%` trước khi ký nghiệm thu).

## Quy trình thực hiện

1. **Thiết lập Phạm vi, Môi trường & Tiêu chí Bắt đầu / Kết thúc UAT:**
   - Quy định rõ **Tiêu chí Bắt đầu (Entry Criteria)** (`100%` ca kiểm thử SIT đã chạy, `0` lỗi Blocker/Critical tồn đọng, đủ dữ liệu & tài khoản phân quyền UAT) và **Tiêu chí Kết thúc (Exit Criteria)** (`100%` ca `Must-Have` `FR-xx` đạt `PASS`, `0` lỗi Critical & `0` lỗi Major mở) theo [references/uat-bva-rtm-rules.md](./references/uat-bva-rtm-rules.md).

2. **Lập Ma trận Truy vết Yêu cầu 2 Chiều (RTM):**
   - Ánh xạ mọi `FR-xx` và `BR-xx` sang danh sách mã `TC-xx` tương ứng ngay ở bảng đầu của [templates/uat-test-suite-template.md](./templates/uat-test-suite-template.md) để đảm bảo không sót bất kỳ chức năng nào chưa được nghiệm thu.

3. **Thiết kế Bộ Kịch bản `TC-xx` Phủ Đủ 6 Nhóm Bắt buộc:**
   1. **Luồng chính (Happy Path / Tích cực):** Xử lý thành công đầu-cuối theo luồng chuẩn.
   2. **Luồng thay thế (Alternative):** Nhánh nghiệp vụ hợp lệ khác (ví dụ: hồ sơ vùng xám chuyển sang Ops Portal thẩm định 4 mắt).
   3. **Tiêu cực / Ngoại lệ (Negative):** Nhập sai định dạng, OTP hết hạn, đối tác ngoài timeout `504`.
   4. **Phân tích Giá trị Biên (Boundary Value Analysis — BVA):** Cặp điểm sát biên `(min - 1, min)` và `(max, max + 1)` cho độ tuổi, hạn mức tiền, số ký tự, số lần nhập sai liên tiếp.
   5. **Phân quyền RBAC & Nguyên tắc 4 mắt (SoD):** Cố tình dùng tài khoản thiếu quyền hoặc dùng cùng 1 nhân viên vừa kiểm tra (`Verify`) vừa tự bấm phê duyệt (`Approve` → phải bị chặn `403`).
   6. **Đồng thời & Chống ghi trùng (Concurrency / Idempotency):** Bấm đúp nút gửi hoặc bắn song song 2 request trùng `Idempotency-Key` (chỉ được sinh đúng `1` bản ghi/bút toán).
   - Xem ví dụ hoàn chỉnh cho bài toán eKYC tại [references/worked-example-ekyc-uat.md](./references/worked-example-ekyc-uat.md).

4. **Chuẩn bị Ma trận Dữ liệu Test Ẩn danh & Biên bản Ký duyệt:**
   - Tuyệt đối dùng dữ liệu giả lập (cấm lấy CCCD/SĐT khách hàng thật tránh gửi nhầm SMS/email thật); đính kèm bảng ký duyệt nghiệm thu của các bên liên quan.

5. **Vòng lặp Tự kiểm định Độ phủ UAT:**
   - Chạy [scripts/validate_uat_coverage.py](./scripts/validate_uat_coverage.py) trên file UAT (có thể truyền kèm `brd.md` để đối chiếu chéo):
     ```bash
     python3 scripts/validate_uat_coverage.py <duong-dan-uat.md> [brd.md]
     ```
   - Bổ sung ngay nếu phát hiện `FR-xx` chưa có `TC-xx`, thiếu nhóm kiểm thử Tiêu cực/Giá trị biên, thiếu mục Entry/Exit hoặc thiếu bảng Ký duyệt.

- **Cấu hình / Schema tĩnh (`assets/`):** [uat-6-categories-config.json](./assets/uat-6-categories-config.json) — Cấu hình 6 nhóm kịch bản UAT, mốc giá trị biên BVA & SLA xử lý lỗi.

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG BAO GIỜ viết kịch bản UAT chỉ toàn ca Happy Path** — bắt buộc có ca Tiêu cực, Giá trị biên (`min-1`/`min`/`max`/`max+1`), Phân quyền 4 mắt, và Chống bấm đúp.
- **KHÔNG BAO GIỜ chép dữ liệu PII thật từ Production** sang môi trường UAT mà chưa ẩn danh hóa.
- **KHÔNG BAO GIỜ ghi Kết quả mong đợi mơ hồ** kiểu *"Hệ thống chạy đúng"* hay *"Báo lỗi hợp lệ"* — phải ghi rõ trạng thái đích, tác động số dư/audit và mã lỗi cụ thể.
- **KHÔNG BAO GIỜ ký biên bản nghiệm thu UAT khi còn lỗi Critical/Major mở hoặc còn nhãn `[CẦN XÁC NHẬN]`.**

## Đầu ra chuẩn
1. **Hồ sơ Kế hoạch UAT, Ma trận RTM, Bộ Kịch bản `TC-xx` 6 nhóm & Biên bản Nghiệm thu** theo mẫu [templates/uat-test-suite-template.md](./templates/uat-test-suite-template.md).
2. **Kết quả kiểm định `PASS` (`0` lỗi)** từ [scripts/validate_uat_coverage.py](./scripts/validate_uat_coverage.py).
3. **Bàn giao bước tiếp theo:** Chuyển danh sách ca smoke test sang `ba-data-migration-cutover` hoặc lập `CR-xx` qua `ba-change-request-impact` nếu khách hàng yêu cầu đổi nghiệp vụ trong lúc UAT.
