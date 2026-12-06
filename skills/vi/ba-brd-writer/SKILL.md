---
name: ba-brd-writer
description: >-
  Kích hoạt khi cần "viết BRD", "tạo BRD", "đặc tả yêu cầu nghiệp vụ", "Function List",
  "MoSCoW", "write BRD". Viết tài liệu đặc tả yêu cầu nghiệp vụ (BRD) chuẩn ITBA liên kết mục
  tiêu OBJ-xx tới luật nghiệp vụ BR-xx, yêu cầu chức năng FR-xx tách kênh App vs. Ops Portal (ưu
  tiên MoSCoW trần Must <=70%), yêu cầu phi chức năng NFR-xx lượng hóa bằng con số và cổng kiểm
  soát bảo mật/toàn vẹn dữ liệu.
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: business-analysis
  sdlc_phase: phase-2-analysis
---

# BA BRD Writer (ITBA Standard)

## Mục tiêu & Ngữ cảnh
Chuyển đổi biên bản khảo sát, tài liệu Stakeholder/Scope hoặc đề bài nghiệp vụ thành bản **BRD** chặt chẽ, truy vết xuyên suốt từ mục tiêu kinh doanh (`OBJ-xx`) đến luật nghiệp vụ (`BR-xx`), yêu cầu chức năng (`FR-xx`) và yêu cầu phi chức năng lượng hóa (`NFR-xx`).

### Bộ tài nguyên đi kèm (4-Pillar Kit)
- **Mẫu tài liệu BRD chuẩn:** [templates/brd-template.md](./templates/brd-template.md)
- **Chuẩn lượng hóa NFR & MoSCoW:** [references/brd-nfr-moscow.md](./references/brd-nfr-moscow.md)
- **Checklist Bảo mật & Tuân thủ theo ngành:** [references/domain-guardrails.md](./references/domain-guardrails.md)
- **Script kiểm chứng tự động:** [scripts/validate_brd.py](./scripts/validate_brd.py)

## Khi nào KHÔNG sử dụng (Negative Routing)
- **KHÔNG dùng** để viết đặc tả chi tiết từng trường giao diện (UI field validation), bảng mã lỗi API hay thiết kế kỹ thuật → dùng `ba-srs-writer` hoặc `ba-usecase-spec`.
- **KHÔNG dùng** để viết User Story kèm tiêu chí nghiệm thu Given/When/Then cho Sprint Backlog → dùng `ba-user-story`.
- **KHÔNG dùng** khi mới chỉ có ghi chú họp thô chưa chốt với khách hàng → chạy `ba-meeting-minutes` trước để khóa các quyết định `DEC-xx`.
- **KHÔNG dùng** để vẽ sơ đồ quy trình BPMN 2.0 Swimlane xuất `.drawio` → dùng `ba-bpmn-architect`.

## Quy trình thực hiện

1. **Discovery Gate (Kiểm tra độ đủ đầu vào):**
   - Rà soát xem đã có **Mục tiêu kinh doanh (`OBJ-xx`)**, **Stakeholder chính**, và **In-Scope / Out-of-Scope** chưa.
   - Nếu thiếu thông tin, vẫn dựng đầy đủ khung BRD từ [templates/brd-template.md](./templates/brd-template.md) nhưng gắn nhãn `[CẦN XÁC NHẬN]` rõ ràng — **tuyệt đối không tự bịa KPI, SLA hay chính sách**.

2. **Biên soạn đủ 7 phần cốt lõi của BRD:**
   - Bám sát [templates/brd-template.md](./templates/brd-template.md): Tổng quan & `OBJ-01..` → Phạm vi (In/Out, tách **App vs. Ops Portal**) → Key Stakeholders → **Business Rules (`BR-01..`)** → **Functional Requirements (`FR-01..`, MoSCoW)** → **Non-Functional Requirements (`NFR-01..`, lượng hóa)** → Giả định, Cảnh báo Bảo mật & Câu hỏi mở.

3. **Tách rạch ròi 3 nhóm yêu cầu (`BR` vs. `FR` vs. `NFR`):**
   - **`BR-xx` (Business Rule):** Luật/chính sách bắt buộc (VD: *"Khách hàng dưới 18 tuổi không được mở tài khoản eKYC"*).
   - **`FR-xx` (Functional Requirement):** Chức năng hệ thống tách rõ theo phân hệ (`App` vs. `Ops Portal`), gắn ưu tiên **MoSCoW** (`Must / Should / Could / Won't`) với tỷ lệ `Must <= 70%`.
   - **`NFR-xx` (Non-Functional Requirement):** Hiệu năng, chịu tải, độ sẵn sàng, bảo mật, toàn vẹn dữ liệu — **bắt buộc lượng hóa bằng con số cụ thể** theo [references/brd-nfr-moscow.md](./references/brd-nfr-moscow.md).

4. **Security & Data Integrity Gate (Tư duy ITBA thực chiến):**
   - Đối chiếu với [references/domain-guardrails.md](./references/domain-guardrails.md) để phát hiện các yêu cầu vi phạm bảo mật hoặc toàn vẹn dữ liệu (VD: cho nhân viên nhận ảnh CCCD/KYC qua chat ngoài rồi upload hộ trên Ops Portal, lưu PII không mã hóa, thiếu `Idempotency Key` ở API giao dịch).
   - Tuyệt đối không đưa mù quáng vào `FR-xx` — ghi vào mục **Cảnh báo Bảo mật & Khuyến nghị từ chối khéo** kèm phương án thay thế an toàn.

5. **Kiểm chứng tự động bằng Script:**
   - Khi lưu BRD ra file Markdown, chạy script kiểm chứng trước khi bàn giao:
     ```bash
     python3 ./scripts/validate_brd.py <duong-dan/brd.md>
     ```
   - Sửa triệt để nếu thiếu mã `OBJ-/BR-/FR-/NFR-`, lạm phát `Must > 70%` hoặc còn dòng NFR mơ hồ cho tới khi exit code bằng `0`.

- **Cấu hình / Schema tĩnh (`assets/`):** [brd-moscow-nfr-config.json](./assets/brd-moscow-nfr-config.json) — Cấu hình trần MoSCoW (<=70%) & danh mục lượng hóa NFR.
- **Chuẩn BABOK v3 (`references/`):** [babok-req-schema-prioritization.md](./references/babok-req-schema-prioritization.md) — Lược đồ phân loại yêu cầu 4 tầng, 8 cơ sở ưu tiên & 13 nhóm NFR BABOK `10.30`.

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG viết NFR mơ hồ** kiểu *"Hệ thống chạy nhanh, bảo mật cao, dễ dùng"* — phải lượng hóa (`p95 < 1.0s`, `1,000 CCU`, uptime `>= 99.9%`, `RPO <= 15 phút`, `RTO <= 2h`, `AES-256` / `TLS 1.3`, `Idempotency Key`).
- **KHÔNG gắn quá 70% dòng FR là `Must`:** Phải phân bổ hợp lý sang `Should`, `Could`, `Won't` để bảo vệ phạm vi MVP.
- **KHÔNG trộn chức năng hậu kiểm/phê duyệt của Ops Portal vào danh sách App khách hàng.**
- **KHÔNG bỏ sót mã định danh (`OBJ-xx`, `BR-xx`, `FR-xx`, `NFR-xx`)** phục vụ ma trận truy vết RTM ở các bước sau.
- **KHÔNG tự bịa chỉ số SLA hay quy định pháp lý:** Gắn `[CẦN XÁC NHẬN]` cho mọi thông số chưa chốt.

## Đầu ra chuẩn
1. **Tài liệu BRD hoàn chỉnh** theo [templates/brd-template.md](./templates/brd-template.md), pass [scripts/validate_brd.py](./scripts/validate_brd.py).
2. **Ghi chú rà soát Security / Data Integrity & Danh sách `[CẦN XÁC NHẬN]`**.
3. **Bước tiếp theo:** Chuyển sang `ba-gap-ooa`, `ba-bpmn-architect`, `ba-srs-writer` hoặc `ba-usecase-spec`.
