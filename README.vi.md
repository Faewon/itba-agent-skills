# itba-agent-skills

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Ngôn ngữ:** [English](README.md) | **Tiếng Việt**

Bộ Agent Skills song ngữ (Tiếng Việt và English) dành cho IT Business Analyst (ITBA) và Business Analyst (BA) theo chuẩn mở `agentskills.io` (`SKILL.md`). Mỗi skill kết hợp quy trình phân tích từng bước với quy tắc chống tự bịa (`[CẦN XÁC NHẬN]`), checklist, template và ví dụ mẫu để AI xuất tài liệu BA nhất quán ngay từ bản nháp đầu tiên.

## Yêu cầu hệ thống

- `bash` (để chạy `scripts/install.sh`)
- Python 3.10+ (chỉ dùng thư viện chuẩn, để chạy `scripts/validate_skills.py`)
- Công cụ AI hỗ trợ nạp thư mục `SKILL.md` (như Antigravity, Gemini CLI, Claude Code, Cursor, GitHub Copilot hoặc OpenAI Codex)

## Cài đặt

Clone repository và cài bản Tiếng Việt (`vi`) hoặc English (`en`, mặc định):

```bash
git clone https://github.com/Faewon/itba-agent-skills.git
cd itba-agent-skills

# Cài bản Tiếng Việt vào global (~/.gemini/config/skills/)
./scripts/install.sh --lang vi --global

# Hoặc cài bản English vào một dự án cụ thể (<project>/.agents/skills/)
./scripts/install.sh --lang en --workspace /path/to/your-project
```

> **Lưu ý:** `scripts/install.sh` sẽ ghi đè thư mục skill trùng tên đã tồn tại tại thư mục đích.

## Bắt đầu nhanh

Sau khi cài đặt, gửi ngữ cảnh bài toán hoặc ghi chú thô để AI tự kích hoạt skill tương ứng:

```text
Phân tích Stakeholder theo ma trận Power-Interest, lập bảng Stakeholder Register 10 cột
và tách phạm vi In-Scope / Out-of-Scope (App vs. Ops Portal) cho dự án mở tài khoản eKYC.
```

Hoặc chuyển ghi chú họp khảo sát thành biên bản chuẩn kèm email xác nhận:

```text
Lập biên bản họp và email xác nhận khách hàng từ ghi chú thô sau:
- Họp khảo sát Phòng khám Medi, 15/11, 9h-10h (chị Lan - QL, anh Tú - IT, Hùng - BA)
- Chốt: Giai đoạn 1 làm Web, App để sau
- Thanh toán trước: chị Lan chưa quyết
- Anh Tú kiểm tra chi phí SMS trước 20/11; Hùng gửi BRD nháp trước 25/11
```

## Các skill hiện có

Hai thư mục `skills/vi/` và `skills/en/` duy trì đồng bộ 100% cùng bộ skill độc lập:

| Skill | Chức năng chính | Tài liệu tham chiếu & template đi kèm | VI | EN |
| :--- | :--- | :--- | :---: | :---: |
| `ba-stakeholder-scope` | Ma trận Power–Interest (4 nhóm), bảng `Stakeholder Register` 10 cột và tách phạm vi App vs. Ops Portal | Quy chuẩn 10 cột, ví dụ mẫu dự án eKYC | [VI](skills/vi/ba-stakeholder-scope/SKILL.md) | [EN](skills/en/ba-stakeholder-scope/SKILL.md) |
| `ba-meeting-minutes` | Biên bản họp khảo sát tách rõ quyết định (`DEC-xx`), action items, câu hỏi mở (`OQ-xx`) và email xác nhận | Mẫu MoM & email, ví dụ mẫu phòng khám | [VI](skills/vi/ba-meeting-minutes/SKILL.md) | [EN](skills/en/ba-meeting-minutes/SKILL.md) |
| `ba-brd-writer` | Viết BRD chuẩn mã `BR-xx`, `FR-xx`, `NFR-xx`, ưu tiên MoSCoW, lượng hóa NFR và kiểm soát Bảo mật / Toàn vẹn dữ liệu | Mẫu BRD, chuẩn NFR/MoSCoW, Domain Guardrails (Banking/SaaS/Healthcare) | [VI](skills/vi/ba-brd-writer/SKILL.md) | [EN](skills/en/ba-brd-writer/SKILL.md) |

## Tài liệu

- [Quy chuẩn ITBA, mã định danh & Quality Gates (VI)](docs/vi/METHODOLOGY.md)
- [Methodology, ID conventions & Quality Gates (EN)](docs/en/METHODOLOGY.md)
- [English README (`README.md`)](README.md)

## Kiểm thử

Kiểm tra YAML frontmatter, giới hạn độ dài Progressive Disclosure (`<= 500` dòng), mục Anti-Patterns, liên kết nội bộ và đồng bộ `en` ↔ `vi`:

```bash
python3 scripts/validate_skills.py
```

## Giấy phép

MIT License — xem chi tiết tại [LICENSE](LICENSE).
