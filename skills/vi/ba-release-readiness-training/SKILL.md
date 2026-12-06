---
name: ba-release-readiness-training
description: >-
  Dùng khi chuẩn bị Go-Live và bàn giao vận hành. Lập Kế hoạch Sẵn sàng Phát hành (ORR-xx),
  triển khai từng phần Canary & Cờ tính năng Feature Flag kèm Kill-Switch, Hướng dẫn Vận hành
  theo vai trò (SOP) & Đào tạo Người dùng, Lịch trực chiến Hypercare War-Room SLA L1/L2/L3 và
  biên bản phê duyệt Go/No-Go. KHÔNG dùng cho ánh xạ chuyển đổi dữ liệu ETL (dùng
  ba-data-migration-cutover) hay kiểm thử UAT (dùng ba-uat-test-suite).
license: MIT
compatibility: Designed for AI coding agents supporting the agentskills.io 5-component specification
metadata:
  author: itba-agent-skills
  version: "1.1.0"
  language: vi
  category: business-analysis
---

# Kế hoạch Sẵn sàng Go-Live, SOP, Đào tạo & Hypercare (`ORR-xx`)

## Khi KHÔNG Nên Dùng Skill Này
- Với ánh xạ trường ETL và đối soát số dư `0.00` khi chuyển hệ thống -> dùng `ba-data-migration-cutover`.
- Với bộ test case UAT & ma trận RTM -> dùng `ba-uat-test-suite`.
- Với đánh giá hiệu quả ROI 90 ngày sau vận hành -> dùng `ba-solution-evaluation`.

## Cổng Khảo sát Đầu vào
Xác nhận: (1) khung giờ Go-Live & nhóm người dùng thí điểm, (2) các vai trò cần SOP/đào tạo, (3) thời lượng Hypercare (`14–30 ngày`), và (4) người ký Go/No-Go. Điểm chưa rõ gắn `[CẦN XÁC NHẬN]`.

## Quy trình Thực thi
1. **Lập Checklist Đánh giá Sẵn sàng Vận hành (`ORR-xx`):** Tham khảo [references/orr-hypercare-sop-guide.md](./references/orr-hypercare-sop-guide.md) và [assets/orr-readiness-checklist.json](./assets/orr-readiness-checklist.json) phủ giám sát, phân quyền, runbook và ký duyệt.
2. **Thiết kế Triển khai Canary, Feature Flag & Kill-Switch:** Điền [templates/release-readiness-template.md](./templates/release-readiness-template.md) với lộ trình `5% -> 25% -> 100%` và ngưỡng ngắt cờ tức thời.
3. **Lập Kế hoạch SOP, Đào tạo & Ma trận Hypercare L1/L2/L3:** Gắn SLA phản hồi/xử lý cụ thể cho từng mức sự cố (xem [references/worked-example-ekyc-golive-orr.md](./references/worked-example-ekyc-golive-orr.md)).
4. **Cổng Kiểm chứng Tự động:**
   ```bash
   python3 ./scripts/validate_release_readiness.py <duong-dan/release-readiness.md>
   ```

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG phát hành Big-Bang 100% không có Feature Flag / Kill-Switch** cho luồng khách hàng trọng yếu.
- **KHÔNG bỏ qua đào tạo SOP cho L1 Help Desk và Vận hành** trước Go-Live.
- **KHÔNG để Hypercare thiếu SLA định lượng** (`P1 <= 15 phút`).
- **KHÔNG tự bịa ngày Go-Live hay tên người phê duyệt:** gắn `[CẦN XÁC NHẬN]`.

## Đầu ra chuẩn
1. Kế hoạch Sẵn sàng Phát hành, SOP & Hypercare (`ORR-xx`) vượt qua [scripts/validate_release_readiness.py](./scripts/validate_release_readiness.py).
