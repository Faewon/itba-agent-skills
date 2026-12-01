---
name: ba-brd-writer
description: >-
  Viết tài liệu đặc tả yêu cầu nghiệp vụ (BRD - Business Requirements Document) chuẩn ITBA,
  gồm mã định danh BR-xx / FR-xx / NFR-xx, phân mức ưu tiên MoSCoW, tách rõ phạm vi App vs. Ops Portal,
  lượng hóa yêu cầu phi chức năng (NFR) và kiểm soát bảo mật/toàn vẹn dữ liệu.
  Dùng khi người dùng gửi mô tả nghiệp vụ hoặc biên bản khảo sát và nói "viết BRD", "tạo BRD",
  "đặc tả yêu cầu nghiệp vụ", "Function List", "Non-Function List", "MoSCoW".
---

# BA BRD Writer (ITBA Standard)

## Mục tiêu & Ngữ cảnh
Chuyển đổi biên bản khảo sát, tài liệu Stakeholder/Scope hoặc mô tả bài toán thành một bản **BRD** chặt chẽ, truy vết được (traceable) từ mục tiêu kinh doanh đến yêu cầu chức năng (**FR**), luật nghiệp vụ (**BR**) và yêu cầu phi chức năng (**NFR**).

Tham khảo mẫu tài liệu tại [assets/brd-template.md](./assets/brd-template.md), chuẩn NFR/MoSCoW tại [references/brd-nfr-moscow.md](./references/brd-nfr-moscow.md), và bộ kiểm soát theo ngành tại [references/domain-guardrails.md](./references/domain-guardrails.md).

## Quy trình thực hiện

1. **Discovery Gate (Kiểm tra đầu vào trước khi viết):**
   - Kiểm tra xem đã có **Mục tiêu kinh doanh**, **Stakeholder chính**, và **In-Scope / Out-of-Scope** chưa.
   - Nếu thiếu mục nào, vẫn tạo khung BRD nhưng gắn nhãn `[CẦN XÁC NHẬN]` rõ ràng — không tự bịa số liệu KPI hay chính sách nghiệp vụ.

2. **Xây dựng theo mẫu chuẩn tại [assets/brd-template.md](./assets/brd-template.md):**
   - Đủ 7 phần cốt lõi: Tổng quan & Mục tiêu → Phạm vi (In/Out, tách **App vs. Ops Portal**) → Stakeholder → **Business Rules (`BR-01..`)** → **Functional Requirements (`FR-01..`, ưu tiên MoSCoW)** → **Non-Functional Requirements (`NFR-01..` lượng hóa)** → Giả định, Ràng buộc & Câu hỏi mở.

3. **Tách rạch ròi 3 nhóm yêu cầu (`BR` vs. `FR` vs. `NFR`):**
   - **`BR-xx` (Business Rule):** Luật/chính sách bắt buộc (VD: *"Khách hàng dưới 18 tuổi không được mở tài khoản eKYC"*).
   - **`FR-xx` (Functional Requirement):** Chức năng hệ thống phải thực hiện, phân tách rõ theo phân hệ (VD: `App` vs. `Ops Portal`), gắn ưu tiên **MoSCoW** (`Must / Should / Could / Won't`).
   - **`NFR-xx` (Non-Functional Requirement):** Hiệu năng, tải đồng thời, bảo mật, toàn vẹn dữ liệu, sẵn sàng — **bắt buộc lượng hóa bằng con số cụ thể** theo hướng dẫn tại [references/brd-nfr-moscow.md](./references/brd-nfr-moscow.md).

4. **Security & Data Integrity Gate (Tư duy ITBA thực chiến):**
   - Chủ động kiểm tra xem có yêu cầu nào của khách hàng **vi phạm bảo mật hoặc toàn vẹn dữ liệu** không (VD: cho nhân viên nhận ảnh KYC qua chat ngoài rồi upload hộ trên Ops Portal, lưu mật khẩu/PII không mã hóa, thiếu `Idempotency Key` khi gọi API giao dịch).
   - Nếu phát hiện, **không đưa mù quáng vào FR** — ghi nhận vào mục **Rủi ro & Khuyến nghị từ chối khéo** kèm giải pháp thay thế an toàn.

## Anti-Patterns & Guardrails (Bắt buộc tránh)
- **KHÔNG viết NFR mơ hồ** kiểu *"Hệ thống chạy nhanh, bảo mật cao, dễ dùng"* — phải lượng hóa (`< 1s` p95, `1000 CCU`, uptime `99.9%`, mã hóa AES-256/TLS 1.3, `Idempotency Key`).
- **KHÔNG gắn tất cả FR là `Must Have`:** Nếu >70% là `Must`, nhắc khách hàng rà soát lại MVP theo MoSCoW.
- **KHÔNG trộn chức năng tra cứu/duyệt của Ops Portal vào App khách hàng.**
- **KHÔNG quên mã định danh (`BR-xx`, `FR-xx`, `NFR-xx`)** vì các skill sau (`ba-usecase-spec`, `ba-spec-reviewer`) dùng mã này để kiểm tra chéo (RTM).

## Đầu ra chuẩn
1. Tài liệu **BRD hoàn chỉnh** bám sát [assets/brd-template.md](./assets/brd-template.md).
2. **Bảng rà soát Security / NFR & Câu hỏi mở `[CẦN XÁC NHẬN]`**.
3. **Gợi ý bước tiếp theo:** Chuyển sang `ba-gap-ooa`, `ba-bpmn-architect` hoặc `ba-usecase-spec`.
