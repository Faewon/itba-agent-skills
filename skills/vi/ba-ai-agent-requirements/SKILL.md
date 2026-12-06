---
name: ba-ai-agent-requirements
description: >-
  Dùng khi thiết kế sản phẩm AI copilot, chatbot RAG hoặc tác tử tự động. Đặc tả yêu cầu hệ
  thống AI, LLM, RAG và Agentic (AI-xx), bộ kiểm thử vàng Golden Eval Dataset, chỉ số SLO lượng
  hóa độ chính xác/tỷ lệ ảo giác/độ trễ p95/chi phí token, rào chắn chống Prompt-Injection & từ
  chối ngoài phạm vi, hợp đồng trích dẫn RAG và quy trình chuyển người Human-in-the-Loop (HITL).
  KHÔNG dùng cho bảng luật tất định DMN (dùng ba-decision-rules-model) hay API REST thông thường
  (dùng ba-api-integration-spec).
license: MIT
compatibility: Designed for AI coding agents supporting the agentskills.io 5-component specification
metadata:
  author: itba-agent-skills
  version: "1.1.0"
  language: vi
  category: business-analysis
---

# Đặc tả Yêu cầu Hệ thống AI / LLM & Agentic (`AI-xx`)

## Khi KHÔNG Nên Dùng Skill Này
- Với quy tắc nghiệp vụ tất định hoặc bảng quyết định DMN -> dùng `ba-decision-rules-model`.
- Với hợp đồng REST/Webhook CRUD thông thường -> dùng `ba-api-integration-spec`.
- Với đánh giá tác động dữ liệu cá nhân DPIA / Nghị định 13 -> dùng `ba-compliance-privacy-spec`.

## Cổng Khảo sát Đầu vào
Trước khi viết đặc tả, cần chốt: (1) loại tác vụ AI (hỏi đáp RAG, phân loại, trích xuất, agent gọi công cụ), (2) nguồn tri thức chuẩn & tần suất làm mới, (3) kịch bản lỗi không chấp nhận được (ảo giác, gọi công cụ trái phép, rò rỉ PII), và (4) ngân sách độ trễ/chi phí token. Mọi thông số chưa có phải gắn `[CẦN XÁC NHẬN]`.

## Quy trình Thực thi
1. **Xác định Năng lực & Phạm vi AI (`AI-xx`):** Áp dụng [references/ai-agent-requirements-guide.md](./references/ai-agent-requirements-guide.md) và [references/worked-example-rag-support-agent.md](./references/worked-example-rag-support-agent.md) để tách bạch logic tất định khỏi suy luận xác suất của LLM.
2. **Lượng hóa SLO Đánh giá & Bộ Kiểm thử Vàng:** Điền [templates/ai-agent-spec-template.md](./templates/ai-agent-spec-template.md) kèm ngưỡng faithfulness/accuracy, tỷ lệ ảo giác, độ trễ `p95` và trần chi phí token dựa trên [assets/ai-eval-rubric.json](./assets/ai-eval-rubric.json).
3. **Đặc tả Trích dẫn RAG, Rào chắn & Chuyển người HITL:** Ghi rõ SLA làm mới dữ liệu, định dạng trích dẫn bắt buộc, chống Prompt-Injection, ẩn danh PII trước khi gọi LLM và điều kiện chuyển nhân viên xử lý (HITL).
4. **Cổng Kiểm chứng Tự động:**
   ```bash
   python3 ./scripts/validate_ai_agent_spec.py <duong-dan/ai-agent-spec.md>
   ```

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG viết mục tiêu chất lượng AI cảm tính** kiểu *"AI trả lời chính xác, hữu ích"* — bắt buộc có bộ Golden Eval (`>= 100` ca), faithfulness `>= 95%`, ảo giác `<= 2%`, `p95` độ trễ và trần chi phí token.
- **KHÔNG cho phép Agent tự thực thi thao tác rủi ro cao** (hoàn tiền, xóa tài khoản, chuyển khoản) nếu thiếu xác nhận HITL và khóa lũy đẳng.
- **KHÔNG gửi PII/thông tin nhạy cảm dạng rõ ra endpoint LLM bên ngoài** khi chưa ẩn danh (masking) và ký cam kết Zero-Data-Retention.
- **KHÔNG tự bịa ngưỡng benchmark:** gắn `[CẦN XÁC NHẬN]` cho mọi con số chưa chốt.

## Đầu ra chuẩn
1. Đặc tả Yêu cầu AI/Agentic (`AI-xx`) vượt qua [scripts/validate_ai_agent_spec.py](./scripts/validate_ai_agent_spec.py).
