# Tham khảo: Hướng dẫn Đặc tả Yêu cầu Hệ thống AI / LLM & Agentic

## 1. Tách Logic Tất định khỏi AI Xác suất
- **Giữ Tất định:** Công thức tính phí, kiểm tra phân quyền RBAC, hạch toán sổ cái, điều kiện duyệt tuân thủ (`ba-decision-rules-model`).
- **Dùng AI/LLM:** Phân loại ý định, hỏi đáp RAG có trích dẫn, tóm tắt tài liệu, trích xuất dữ liệu có kiểm tra schema và điều phối công cụ có rào chắn.

## 2. Các Trụ cột Đánh giá & An toàn Bắt buộc
1. **Golden Eval Dataset:** Tối thiểu `100` câu kiểm thử gồm luồng chuẩn, từ chối ngoài phạm vi, câu hỏi mơ hồ và tấn công Prompt-Injection.
2. **Hợp đồng RAG:** Quy định SLA cập nhật chỉ mục (`<= 15 phút`), trích dẫn bắt buộc kèm tiêu đề/mục tài liệu và câu từ chối chuẩn khi thiếu nguồn.
3. **An toàn Gọi Công cụ (Tool-Call):** Công cụ chỉ đọc có thể chạy tự động; công cụ ghi dữ liệu bắt buộc có kiểm tra tất định, `Idempotency-Key` và xác nhận HITL.
4. **Bảo mật PII:** Ẩn danh CCCD, số thẻ, mật khẩu, bệnh án trước khi gửi ra LLM; yêu cầu hợp đồng không lưu dữ liệu huấn luyện (ZDR).
