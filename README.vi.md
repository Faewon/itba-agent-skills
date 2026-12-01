# ITBA Agent Skills (`itba-agent-skills`)

**Ngôn ngữ:** [English](README.md) | **Tiếng Việt**

**Bộ Agent Skills chuẩn mở [`agentskills.io`](https://agentskills.io) dành cho IT Business Analyst (ITBA) & Business Analyst (BA)** — đóng gói trọn vẹn quy trình phân tích nghiệp vụ từ khảo sát, đặc tả, mô hình hóa đến kiểm chứng chéo thành các module độc lập, tái sử dụng trên **Antigravity**, **Claude Code**, **Cursor**, **GitHub Copilot**, **OpenAI Codex** và **Gemini CLI**.

---

## Kiến trúc & Nguyên tắc thiết kế

1. **Một Skill — Một nhiệm vụ (Atomic Workflow):** Mỗi skill đảm nhận đúng một mắt xích trong vòng đời ITBA, nối tiếp nhau qua đầu vào/đầu ra chuẩn hóa và có **Quality Gate** trước khi chuyển bước.
2. **Chống suy diễn nghiệp vụ (Anti-Hallucination Gate):** Mọi thông tin thiếu hoặc chưa được khách hàng chốt đều bắt buộc gắn nhãn `[CẦN XÁC NHẬN]` và gom vào danh sách câu hỏi mở (`OQ-xx`) thay vì tự bịa.
3. **Tài liệu tham chiếu thực chiến (`references/` & `assets/`):** Mỗi skill đi kèm checklist, bảng mẫu, domain guardrails (Banking/FinTech, SaaS, Healthcare) và ví dụ mẫu đầy đủ để AI cho đầu ra nhất quán ngay từ bản nháp đầu tiên.
4. **Kiểm chứng tự động bằng Python (`scripts/`):** Kiểm tra cấu trúc skill, đối chiếu đồng bộ 2 bản `en` / `vi`, kiểm tra đồ thị trạng thái PlantUML và độ phủ mã truy vết (`BR ↔ FR ↔ UC`).
5. **Tách riêng 2 phiên bản (`skills/en/` & `skills/vi/`):** Bản tiếng Anh và bản tiếng Việt độc lập hoàn toàn, cài đặt linh hoạt theo ngôn ngữ dự án.

---

## Danh mục Skills (Tiếng Việt & English)

```mermaid
flowchart LR
    S1["1. ba-stakeholder-scope"] --> S2["2. ba-meeting-minutes"]
    S2 --> S3["3. ba-gap-ooa"]
    S3 --> S4["4. ba-brd-writer"]
    S4 --> S5["5. ba-user-story"]
    S4 --> S6["6. ba-bpmn-architect"]
    S4 --> S7["7. ba-uml-state-activity"]
    S4 --> S8["8. ba-usecase-spec"]
    S5 & S6 & S7 & S8 --> S9["9. ba-spec-reviewer"]
```

| Giai đoạn | Skill | Tiếng Việt (`skills/vi/`) | English (`skills/en/`) | Trạng thái |
| :--- | :--- | :--- | :--- | :---: |
| **1. Discovery** | `ba-stakeholder-scope` | [VI SKILL](skills/vi/ba-stakeholder-scope/SKILL.md) | [EN SKILL](skills/en/ba-stakeholder-scope/SKILL.md) | ✅ Sẵn sàng |
| **1. Discovery** | `ba-meeting-minutes` | [VI SKILL](skills/vi/ba-meeting-minutes/SKILL.md) | [EN SKILL](skills/en/ba-meeting-minutes/SKILL.md) | ✅ Sẵn sàng |
| **2. Analysis** | `ba-brd-writer` | [VI SKILL](skills/vi/ba-brd-writer/SKILL.md) | [EN SKILL](skills/en/ba-brd-writer/SKILL.md) | ✅ Sẵn sàng |
| **2. Analysis** | `ba-gap-ooa` | Đang lên kế hoạch | Đang lên kế hoạch | 🔜 Tiếp theo |
| **3. Modeling** | `ba-bpmn-architect` | Đang lên kế hoạch | Đang lên kế hoạch | 🔜 Tiếp theo |
| **3. Modeling** | `ba-uml-state-activity` | Đang lên kế hoạch | Đang lên kế hoạch | 🔜 Tiếp theo |
| **3. Modeling** | `ba-usecase-spec` | Đang lên kế hoạch | Đang lên kế hoạch | 🔜 Tiếp theo |
| **4. Backlog & QA** | `ba-user-story` | Đang lên kế hoạch | Đang lên kế hoạch | 🔜 Tiếp theo |
| **4. Backlog & QA** | `ba-spec-reviewer` | Đang lên kế hoạch | Đang lên kế hoạch | 🔜 Tiếp theo |

---

## Cài đặt & Kiểm thử nhanh

```bash
# Cài bản Tiếng Việt vào global (~/.gemini/config/skills/)
./scripts/install.sh --lang vi --global

# Hoặc cài bản English vào thư mục dự án hiện tại (.agents/skills/)
./scripts/install.sh --lang en --workspace /path/to/your-project

# Kiểm tra tính hợp lệ toàn bộ skills EN + VI và kiểm tra đồng bộ
python3 scripts/validate_skills.py
```

Xem quy ước đặt mã, chuẩn truy vết và Quality Gate tại [`docs/vi/METHODOLOGY.md`](docs/vi/METHODOLOGY.md).
