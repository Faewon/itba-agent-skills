---
name: ba-meeting-minutes
description: >-
  Kích hoạt khi có ghi chú họp ("biên bản họp", "meeting minutes", "MoM", "tổng hợp khảo sát",
  "email xác nhận họp"). Chuyển ghi chú thô hoặc transcript buổi họp khảo sát thành Biên bản họp
  chuẩn ITBA (MoM) gồm thành phần tham dự, tóm tắt As-Is/To-Be, quyết định đã chốt DEC-xx,
  Action Items (người phụ trách + thời hạn cụ thể), câu hỏi mở OQ-xx và email xác nhận gửi khách
  hàng.
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: discovery-elicitation
  sdlc_phase: phase-1-initiation
---

# BA Elicitation Meeting Minutes & Confirmation Email

## Mục tiêu & Ngữ cảnh
Chuẩn hóa ghi chú thô hoặc transcript sau mỗi buổi họp khảo sát (*Elicitation*) thành **Biên bản họp (MoM)** và **Email xác nhận** có giá trị đối chiếu nghiệp vụ để làm căn cứ viết BRD—đảm bảo **không bỏ sót quyết định, người phụ trách, deadline hay câu hỏi chưa chốt**.

### Bộ tài nguyên đi kèm (4-Pillar Kit)
- **Biểu mẫu đầu ra chuẩn:** [templates/mom-template.md](./templates/mom-template.md)
- **Khung chuẩn & Mẫu Email xác nhận:** [references/elicitation-template.md](./references/elicitation-template.md)
- **Ví dụ chuyển đổi Ghi chú thô → MoM:** [references/worked-example-mom.md](./references/worked-example-mom.md)
- **Script kiểm chứng tự động:** [scripts/validate_mom.py](./scripts/validate_mom.py)

## Khi nào KHÔNG sử dụng (Negative Routing)
- **KHÔNG dùng** *trước* buổi họp để lên kịch bản câu hỏi phỏng vấn / kế hoạch khảo sát → dùng `ba-elicitation-plan`.
- **KHÔNG dùng** để lập Ma trận Power–Interest hoặc bảng Stakeholder Register 10 cột → dùng `ba-stakeholder-scope`.
- **KHÔNG dùng** để viết tài liệu đặc tả yêu cầu nghiệp vụ hoàn chỉnh (`BR-xx`, `FR-xx`, `NFR-xx`) → dùng `ba-brd-writer`.
- **KHÔNG dùng** để lập ma trận phân tích khoảng cách 5 khía cạnh hoặc bảng đối tượng OOA → dùng `ba-gap-ooa`.

## Quy trình thực hiện

1. **Trích xuất thông tin hành chính:**
   - Ghi nhận Tên dự án, chủ đề buổi họp, ngày/giờ, hình thức/địa điểm (online/offline), thành phần tham dự (`Họ tên + Vai trò`).
   - Bất kỳ thông tin nào không có trong ghi chú thô → gắn `[CẦN XÁC NHẬN]`, **tuyệt đối không tự điền bừa**.

2. **Phân loại rạch ròi 4 khối nội dung theo [templates/mom-template.md](./templates/mom-template.md):**
   - **Hiện trạng & Khó khăn (As-Is):** Quy trình thủ công và các điểm nghẽn hiện tại khách hàng đang gặp.
   - **Yêu cầu & Kỳ vọng (To-Be):** Mong muốn nghiệp vụ — đánh dấu rõ *(Đề xuất — chờ chốt)* với các ý tưởng chưa được phê duyệt.
   - **Các quyết định đã chốt (`DEC-01..`):** Chỉ đưa vào các điểm đã được thống nhất dứt khoát tại buổi họp.
   - **Câu hỏi mở / Điểm chưa chốt (`OQ-01..`):** Mọi điểm còn lưỡng lự, thiếu chính sách hoặc chưa có câu trả lời (kèm nhãn `[CẦN XÁC NHẬN]`).

3. **Lập bảng `Action Items` theo dõi được:**
   - Đủ 4 cột: `STT | Nội dung công việc | Người phụ trách | Thời hạn`.
   - Mọi dòng phải có tên cá nhân phụ trách và ngày hạn cụ thể (`YYYY-MM-DD` hoặc `DD/MM`); nếu ghi chú thiếu → ghi rõ `[CẦN XÁC NHẬN]`.

4. **Soạn Email xác nhận gửi khách hàng (Confirmation Email):**
   - Ngắn gọn, chuyên nghiệp theo [references/elicitation-template.md](./references/elicitation-template.md), tóm tắt rõ `DEC-xx`, Action Items và `OQ-xx`.
   - Nêu rõ mốc phản hồi mặc định: *"Nếu không có phản hồi điều chỉnh sau 24–48 giờ làm việc, team dự án xin phép ghi nhận biên bản trên làm căn cứ triển khai bước tiếp theo"*.

5. **Kiểm chứng tự động bằng Script:**
   - Khi lưu biên bản ra file Markdown, chạy kiểm tra trước khi bàn giao:
     ```bash
     python3 ./scripts/validate_mom.py <duong-dan/meeting-minutes.md>
     ```
   - Khắc phục mọi lỗi thiếu `DEC-xx` / `OQ-xx`, thiếu Owner, deadline mơ hồ hoặc thiếu mục Email xác nhận cho đến khi exit code bằng `0`.

- **Cấu hình / Schema tĩnh (`assets/`):** [mom-governance-config.json](./assets/mom-governance-config.json) — Cấu hình tiền tố biên bản họp, trạng thái & từ khóa hạn chót bị cấm.

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG tự bịa quyết định chưa có trong ghi chú:** Nếu ghi chú nói *"Thanh toán trước: chị Lan chưa quyết"*, bắt buộc đưa vào **Câu hỏi mở (`OQ-xx`)** gắn `[CẦN XÁC NHẬN]`, tuyệt đối không tự viết thành *"Hệ thống hỗ trợ thanh toán trước"*.
- **KHÔNG trộn lẫn Đề xuất đang bàn với Quyết định đã chốt (`DEC-xx`):** Đây là nguyên nhân số 1 gây tranh chấp phình phạm vi (*scope creep*).
- **KHÔNG để Action Item chung chung** kiểu *"Team IT kiểm tra thêm"* mà không gắn tên cá nhân cụ thể hoặc `[CẦN XÁC NHẬN]`.
- **KHÔNG ghi deadline mơ hồ** kiểu `sớm`, `gấp`, `ASAP`, `tuần sau` mà không có ngày cụ thể hoặc `[CẦN XÁC NHẬN]`.

## Đầu ra chuẩn
1. **Biên bản họp khảo sát (MoM)** theo [templates/mom-template.md](./templates/mom-template.md), pass [scripts/validate_mom.py](./scripts/validate_mom.py).
2. **Dự thảo Email xác nhận sau buổi họp** sẵn sàng gửi khách hàng.
3. **Bước tiếp theo:** Chuyển các quyết định đã chốt (`DEC-xx`) sang `ba-gap-ooa` hoặc `ba-brd-writer`.
