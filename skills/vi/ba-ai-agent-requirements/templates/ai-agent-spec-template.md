# Đặc tả Yêu cầu Hệ thống AI / LLM & Agentic

## 1. Năng lực & Phạm vi AI (`AI-xx`)
| Mã AI | Năng lực | Chế độ | Nguồn Tri thức Chuẩn | Quyền Công cụ |
| :-: | :--- | :---: | :--- | :--- |
| `AI-01` | Hỏi đáp Kho Chính sách có Trích dẫn | RAG | Kho Chính sách (làm mới `<= 15 phút`) | Chỉ đọc |
| `AI-02` | Phân loại & Gắn nhãn Yêu cầu Hỗ trợ | Extraction | Dữ liệu Ticket JSON | Gắn nhãn & điều tuyến |

## 2. Bộ Kiểm thử Vàng (Golden Eval Dataset) & Chỉ số SLO Lượng hóa
| Chỉ số | Mục tiêu SLO | Phương pháp Đánh giá | Cổng Phát hành |
| :--- | :-: | :--- | :-: |
| Độ chính xác / Faithfulness | `>= 95%` | Bộ đánh giá Golden Eval `150` ca | Bắt buộc |
| Tỷ lệ Ảo giác (Hallucination) | `<= 2.0%` | Kiểm định trích dẫn tự động + rà soát mẫu | Bắt buộc |
| Độ trễ Đầu-cuối (`p95`) | `<= 3.0s` | Kiểm thử tải tại `200` phiên đồng thời | Bắt buộc |
| Chi phí Token Trung bình | `<= $0.015` / lượt | Trần `4,096` tokens (input + output) | Bắt buộc |

## 3. Rào chắn, Chống Prompt-Injection & Chính sách Từ chối
- **Chống Prompt-Injection:** Tách biệt đầu vào người dùng khỏi chỉ dẫn hệ thống; chặn `>= 99%` ca kiểm thử red-team.
- **Từ chối Ngoài phạm vi:** Trả thông báo từ chối chuẩn khi điểm tin cậy truy xuất `< 0.75`.

## 4. Chuyển người Xử lý (HITL) & Phương án Dự phòng (Fallback)
- Tự động chuyển hàng đợi nhân viên hỗ trợ (`fallback`) khi độ tin cậy `< 0.75`, gọi công cụ lỗi 2 lần liên tiếp hoặc khách yêu cầu thao tác tài chính nhạy cảm.

## 5. Ẩn danh PII & Ranh giới Bảo mật Mô hình
- Ẩn danh CCCD, SĐT, email, số thẻ trước khi gửi ra LLM; áp dụng cam kết Zero-Data-Retention (ZDR) và lưu nhật ký kiểm toán đã che PII.
