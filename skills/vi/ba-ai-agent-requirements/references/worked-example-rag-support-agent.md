# Ví dụ Thực tế: Trợ lý RAG Chăm sóc Khách hàng Ngân hàng (`AI-01`..`AI-03`)

- **`AI-01` (Hỏi đáp Chính sách có Trích dẫn):** Trả lời biểu phí/thẻ từ Kho Chính sách phê duyệt cập nhật trong `15 phút`, kèm tên tài liệu + mã mục.
- **`AI-02` (Rào chắn Prompt-Injection & Từ chối):** Chặn `>= 99%` mẫu tấn công trích xuất system prompt trên bộ red-team 50 ca; từ chối tư vấn đầu tư/pháp lý ngoài phạm vi.
- **`AI-03` (Chuyển người HITL):** Chuyển sang nhân viên trực trong `< 5s` khi điểm tin cậy `< 0.72` hoặc khách yêu cầu tra soát thẻ/hủy lệnh chuyển tiền.
- **SLO:** Faithfulness `>= 96%`, ảo giác `<= 1.5%`, `p95 <= 2.8s`, chi phí token `<= $0.012/lượt`, ẩn danh PII trước khi gọi model.
