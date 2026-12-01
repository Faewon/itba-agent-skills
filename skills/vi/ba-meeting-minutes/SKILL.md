---
name: ba-meeting-minutes
description: >-
  Chuyển ghi chú thô hoặc transcript buổi họp khảo sát nghiệp vụ thành Biên bản họp chuẩn ITBA
  gồm thành phần tham dự, nội dung chính, quyết định đã chốt, action items (người phụ trách + hạn),
  câu hỏi mở [CẦN XÁC NHẬN] và email xác nhận gửi khách hàng.
  Dùng khi người dùng gửi ghi chú họp, transcript và nói "biên bản họp", "meeting minutes", "MoM",
  "tổng hợp khảo sát", "email xác nhận họp".
---

# BA Elicitation Meeting Minutes & Confirmation Email

## Mục tiêu & Ngữ cảnh
Chuẩn hóa kết quả sau mỗi buổi họp khảo sát (*Elicitation*) thành tài liệu có giá trị pháp lý/nghiệp vụ để làm căn cứ viết BRD, đảm bảo **không bỏ sót quyết định, đầu việc và điểm chưa chốt**.

Tham khảo mẫu chuẩn tại [references/elicitation-template.md](./references/elicitation-template.md) và ví dụ chuyển đổi từ ghi chú thô sang biên bản hoàn chỉnh tại [references/worked-example-mom.md](./references/worked-example-mom.md).

## Quy trình thực hiện

1. **Trích xuất thông tin hành chính:**
   - Tên buổi họp, ngày/giờ, hình thức (online/offline), thành phần tham dự (Tên + Vai trò).
   - Bất kỳ thông tin nào không có trong ghi chú → ghi `[CẦN XÁC NHẬN]`, **không tự điền bừa**.

2. **Phân loại rạch ròi 4 khối nội dung từ ghi chú thô:**
   - **Hiện trạng & Pain-points (As-Is):** Khó khăn hiện tại khách hàng đang gặp.
   - **Yêu cầu & Mong muốn (To-Be):** Tính năng, quy trình mong muốn (đánh dấu rõ cái nào mới đề xuất, chưa chốt).
   - **Quyết định đã chốt (Decisions):** Chỉ đưa những điểm các bên đã thống nhất rõ ràng.
   - **Câu hỏi mở / Điểm chưa chốt (Open Questions):** Mọi điểm còn lưỡng lự, chưa có câu trả lời hoặc thiếu thông tin.

3. **Tách bảng `Action Items` có thể theo dõi được:**
   - Đủ 4 cột: `STT | Nội dung công việc | Người phụ trách | Thời hạn (Deadline)`.
   - Nếu ghi chú thiếu người phụ trách hoặc thiếu deadline → ghi rõ `[CẦN XÁC NHẬN]`.

4. **Soạn mẫu Email xác nhận gửi khách hàng (Confirmation Email):**
   - Ngắn gọn, chuyên nghiệp, nêu rõ thời hạn phản hồi (mặc định: *"Nếu không có phản hồi điều chỉnh sau 24–48 giờ làm việc, team dự án xin phép ghi nhận nội dung trên làm căn cứ triển khai"*).
   - Tham khảo mẫu đầy đủ tại [references/elicitation-template.md](./references/elicitation-template.md).

## Anti-Patterns & Guardrails (Bắt buộc tránh)
- **KHÔNG tự bịa thông tin chưa có trong ghi chú:** Nếu ghi chú chỉ nói *"Thanh toán trước: chị Lan chưa quyết"*, phải đưa vào **Câu hỏi mở**, tuyệt đối không tự viết thành *"Hệ thống hỗ trợ thanh toán trước"*.
- **KHÔNG gộp lẫn Quyết định đã chốt với Đề xuất còn mở:** Đây là lỗi gây tranh chấp scope (*scope creep*) phổ biến nhất của BA.
- **KHÔNG để Action Item chung chung** kiểu *"Team IT kiểm tra thêm"* mà không gắn tên người cụ thể hoặc `[CẦN XÁC NHẬN]`.

## Đầu ra chuẩn
1. **Biên bản họp khảo sát (MoM)** đầy đủ theo mẫu trong [references/elicitation-template.md](./references/elicitation-template.md).
2. **Email xác nhận sau buổi họp** sẵn sàng copy gửi khách hàng.
3. **Gợi ý bước tiếp theo:** Chuyển các quyết định đã chốt sang `ba-gap-ooa` hoặc `ba-brd-writer`.
