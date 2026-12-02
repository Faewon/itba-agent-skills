# Tham khảo: Hướng dẫn Đánh giá Sẵn sàng Vận hành (ORR), SOP & Hypercare

## 1. Các Trụ cột Go/No-Go ORR
- **Sẵn sàng Kỹ thuật:** Dashboard giám sát, cảnh báo `5xx`, lịch trực on-call, diễn tập backup/restore và kiểm thử Kill-Switch.
- **Sẵn sàng Vận hành:** Ban hành SOP theo vai trò, đào tạo `100%` nhân sự L1/Ops, kiểm thử luồng leo thang L1 -> L2 -> L3.
- **Kỷ luật Phát hành:** Canary `5% -> 25% -> 100%` với ngưỡng tự động rollback khi `5xx > 1%` hoặc độ trễ `p95 > 2x` chuẩn.
