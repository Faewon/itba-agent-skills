---
name: ba-event-architecture-spec
description: >-
  Dùng khi thiết kế luồng sự kiện bất đồng bộ. Đặc tả Kiến trúc Hướng Sự kiện (EDA) và nhắn tin
  bất đồng bộ Kafka/RabbitMQ/PubSub gồm Danh mục Sự kiện Miền (DE-xx), ánh xạ
  Producer/Consumer/Topic & Khóa phân vùng Partition Key, hợp đồng AsyncAPI/JSON Schema
  (event_id, occurred_at, schema_version), Transactional Outbox & lũy đẳng Consumer, Hàng đợi
  Thư chết (DLQ) retry/replay và trải nghiệm Nhất quán Cuối cùng (Eventual Consistency UX).
  KHÔNG dùng cho REST API đồng bộ (dùng ba-api-integration-spec).
license: MIT
compatibility: Designed for AI coding agents supporting the agentskills.io 5-component specification
metadata:
  author: itba-agent-skills
  version: "1.1.0"
  language: vi
  category: business-analysis
---

# Đặc tả Kiến trúc Hướng Sự kiện & Nhắn tin Bất đồng bộ (`DE-xx`)

## Khi KHÔNG Nên Dùng Skill Này
- Với hợp đồng REST/Webhook đồng bộ -> dùng `ba-api-integration-spec`.
- Với thiết kế bảng quan hệ ERD -> dùng `ba-erd-data-model`.
- Với sơ đồ trạng thái đơn thực thể -> dùng `ba-uml-state-activity`.

## Cổng Khảo sát Đầu vào
Xác nhận: (1) message broker (Kafka, RabbitMQ, Pub/Sub), (2) yêu cầu thứ tự & khóa phân vùng (`partition_key`), (3) cơ chế giao nhận (`at-least-once` + consumer lũy đẳng), và (4) chính sách DLQ & replay. Điểm chưa rõ gắn `[CẦN XÁC NHẬN]`.

## Quy trình Thực thi
1. **Lập Danh mục Sự kiện Miền (`DE-xx`):** Đặt tên sự kiện ở thì quá khứ (`OrderPaid`, `KycApproved`), ánh xạ Producer, Consumer, Topic và Partition Key theo [references/event-driven-asyncapi-guide.md](./references/event-driven-asyncapi-guide.md) và [assets/event-delivery-guarantees.json](./assets/event-delivery-guarantees.json).
2. **Định nghĩa Schema Bao bì & Outbox Lũy đẳng:** Điền [templates/event-architecture-template.md](./templates/event-architecture-template.md) với `event_id`, `occurred_at`, `schema_version`, Transactional Outbox và bảng chống xử lý trùng ở Consumer.
3. **Đặc tả Retry, DLQ Replay & Eventual Consistency UX:** Quy định backoff theo hàm mũ, quy trình replay DLQ và trạng thái UI chờ đồng bộ (xem [references/worked-example-payment-events.md](./references/worked-example-payment-events.md)).
4. **Cổng Kiểm chứng Tự động:**
   ```bash
   python3 ./scripts/validate_event_spec.py <duong-dan/event-spec.md>
   ```

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG ghi kép (dual-write) DB rồi gọi broker trực tiếp:** bắt buộc dùng Transactional Outbox hoặc CDC để tránh mất sự kiện.
- **KHÔNG giả định giao đúng 1 lần mà bỏ qua lũy đẳng:** Consumer bắt buộc khử trùng theo `event_id`.
- **KHÔNG thiếu Partition Key:** thiếu khóa phân vùng sẽ làm đảo thứ tự cập nhật trạng thái cùng thực thể.
- **KHÔNG bỏ mặc Hàng đợi Thư chết (DLQ):** phải có ngưỡng cảnh báo, thời hạn lưu và quy trình replay.

## Đầu ra chuẩn
1. Đặc tả Kiến trúc Sự kiện (`DE-xx`) vượt qua [scripts/validate_event_spec.py](./scripts/validate_event_spec.py).
