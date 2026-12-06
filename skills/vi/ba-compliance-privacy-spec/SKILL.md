---
name: ba-compliance-privacy-spec
description: >-
  Dùng khi đặc tả tuân thủ dữ liệu cá nhân. Soạn thảo đặc tả Bảo vệ Dữ liệu Cá nhân, Đánh giá
  Tác động Xử lý Dữ liệu (DPIA) và Tuân thủ Pháp lý gồm Danh mục PII (PII-xx), Ma trận Cơ sở
  Pháp lý & Sự Đồng ý (Nghị định 13/2023/NĐ-CP, GDPR, PDPA, APPI, PIPL), Lịch Lưu trữ & SLA Xóa
  dữ liệu DSAR, Kiểm soát Chuyển dữ liệu Xuyên biên giới và ánh xạ PCI-DSS / ISO 27001. KHÔNG
  dùng cho ma trận phân quyền RBAC (dùng ba-rbac-audit-spec) hay ERD (dùng ba-erd-data-model).
license: MIT
compatibility: Designed for AI coding agents supporting the agentskills.io 5-component specification
metadata:
  author: itba-agent-skills
  version: "1.1.0"
  language: vi
  category: business-analysis
---

# Đặc tả Bảo vệ Dữ liệu Cá nhân, DPIA & Tuân thủ Pháp lý (`PII-xx`)

## Khi KHÔNG Nên Dùng Skill Này
- Với ma trận phân quyền vai trò & nguyên tắc 4 mắt SoD -> dùng `ba-rbac-audit-spec`.
- Với lược đồ bảng cơ sở dữ liệu ERD -> dùng `ba-erd-data-model`.
- Với sổ đăng ký rủi ro dự án chung -> dùng `ba-risk-analysis`.

## Cổng Khảo sát Đầu vào
Xác nhận: (1) khung pháp lý áp dụng (Nghị định 13/2023/NĐ-CP, GDPR, PDPA, APPI, PIPL, PCI-DSS), (2) danh sách dữ liệu cá nhân cơ bản và nhạy cảm, (3) lưu trữ/chuyển dữ liệu xuyên biên giới, và (4) thời hạn lưu trữ luật định. Mọi quy định chưa chốt gắn `[CẦN XÁC NHẬN]`.

## Quy trình Thực thi
1. **Lập Danh mục Dữ liệu Cá nhân (`PII-xx`):** Phân loại dữ liệu cơ bản và nhạy cảm theo [references/privacy-dpia-frameworks-guide.md](./references/privacy-dpia-frameworks-guide.md) và [assets/privacy-frameworks-config.json](./assets/privacy-frameworks-config.json).
2. **Ánh xạ Cơ sở Pháp lý & Sự Đồng ý (Consent):** Hoàn thiện [templates/privacy-compliance-template.md](./templates/privacy-compliance-template.md), tách bạch xử lý bắt buộc theo hợp đồng khỏi sự đồng ý tiếp thị (opt-in tách rời, rút lại được).
3. **Quy định Lưu trữ, SLA Xóa dữ liệu DSAR & DPIA:** Nêu rõ lịch lưu trữ, kỹ thuật ẩn danh/crypto-shredding cho quyền xóa (`72 giờ` theo Nghị định 13 / `30 ngày` theo GDPR), kiểm soát xuyên biên giới và giảm thiểu rủi ro DPIA (xem [references/worked-example-fintech-dpia.md](./references/worked-example-fintech-dpia.md)).
4. **Cổng Kiểm chứng Tự động:**
   ```bash
   python3 ./scripts/validate_privacy_compliance.py <duong-dan/privacy-compliance.md>
   ```

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG gộp đồng ý tiếp thị vào Điều khoản Sử dụng bắt buộc:** sự đồng ý phải tách rời, chủ động tick chọn, ghi nhận timestamp và rút lại được.
- **KHÔNG chạy `DELETE` cứng trên bảng sổ cái tài chính/kiểm toán:** dùng ẩn danh hóa hoặc crypto-shredding để vẫn bảo toàn thời hạn lưu trữ kế toán luật định.
- **KHÔNG bỏ sót SLA xử lý yêu cầu chủ thể dữ liệu (DSAR):** Nghị định 13 yêu cầu `72 giờ`.
- **KHÔNG tự bịa thời hạn lưu trữ pháp lý:** gắn `[CẦN XÁC NHẬN]` nếu chưa có ý kiến Pháp chế.

## Đầu ra chuẩn
1. Đặc tả Bảo vệ Dữ liệu & DPIA (`PII-xx`) vượt qua [scripts/validate_privacy_compliance.py](./scripts/validate_privacy_compliance.py).
