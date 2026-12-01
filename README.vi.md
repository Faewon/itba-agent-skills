<div align="center">

<img src="assets/banner.png" alt="ITBA Agent Skills Banner" width="100%"/>

# ITBA Agent Skills

**Bộ Agent Skills Song Ngữ (VI / EN) Chuẩn Mở cho IT Business Analyst & Business Analyst**

*Đóng gói quy trình phân tích nghiệp vụ lặp lại, luật chống suy diễn, template thực chiến và script kiểm chứng tự động thành các module `SKILL.md` dùng đa nền tảng.*

<br/>

<p align="center">
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/Standard-agentskills.io-0284C7.svg?style=for-the-badge" alt="agentskills.io Standard"/></a>
  <a href="README.md"><img src="https://img.shields.io/badge/Editions-VI%20%2B%20EN%20Parity-10B981.svg?style=for-the-badge" alt="VI and EN Parity"/></a>
  <a href="scripts/validate_skills.py"><img src="https://img.shields.io/badge/Validator-Python%203.10%2B-3776AB.svg?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+"/></a>
  <a href=".github/workflows/skills-checks.yml"><img src="https://img.shields.io/badge/CI-GitHub%20Actions-475569.svg?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions CI"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-059669.svg?style=for-the-badge" alt="MIT License"/></a>
</p>

**Ngôn ngữ:** [English](README.md) | **Tiếng Việt**

[Danh mục Skills](#danh-mục-skills) •
[Năng lực cốt lõi](#bảng-năng-lực-cốt-lõi) •
[Kiến trúc](#kiến-trúc-hệ-thống) •
[Cài đặt nhanh](#hướng-dẫn-cài-đặt--sử-dụng) •
[Cấu trúc Repo](#cấu-trúc-repository) •
[Kiểm thử & CI](#kiểm-thử--ci) •
[Mục lục Docs](docs/README.md)

</div>

---

> [!IMPORTANT]
> **VÌ SAO CẦN BỘ AGENT SKILLS CHO ITBA?**
>
> Khi dùng prompt rời rạc cho công việc ITBA thực tế, mỗi cuộc chat mới AI lại quên mẫu `Stakeholder Register` 10 cột, trộn đề xuất chưa chốt vào quyết định họp, viết NFR chung chung (*"nhanh, bảo mật cao"*), hoặc tự bịa chính sách nghiệp vụ thay vì đánh dấu điểm thiếu.
>
> **ITBA Agent Skills** đóng gói quy trình ITBA thành các module `SKILL.md` chuẩn **Progressive Disclosure** (`SKILL.md` + `references/` + `assets/`) đi kèm **script kiểm chứng Python** giúp AI tạo tài liệu đồng nhất, truy vết được trên Antigravity, Claude Code, Cursor, GitHub Copilot, Codex và Gemini CLI.

> [!WARNING]
> **Phạm vi & Trạng thái hiện tại**
> - **Đã hoàn thiện & kiểm chứng (Milestone 1–2):** 7 skill độc lập có đủ cả 2 bản `skills/vi/` và `skills/en/` (`ba-stakeholder-scope`, `ba-meeting-minutes`, `ba-gap-ooa`, `ba-brd-writer`, `ba-bpmn-architect`, `ba-uml-state-activity`, `ba-usecase-spec` — tổng 14 thư mục skill), kèm kiểm tra schema/đồng bộ (`scripts/validate_skills.py`), kiểm tra đồ thị trạng thái PlantUML (`scripts/validate_state_puml.py`), kiểm tra XML Draw.io (`scripts/validate_drawio_xml.py`), script cài đặt (`scripts/install.sh`), unit tests (`tests/`) và CI GitHub Actions.
> - **Đang lên kế hoạch (Milestone 3):** Viết backlog (`ba-user-story`) và kiểm chứng chéo toàn bộ tài liệu (`ba-spec-reviewer` + `audit_spec_traceability.py`).
> - Các skill giúp chuẩn hóa bản nháp và bắt lỗi cấu trúc tự động; BA vẫn cần trực tiếp review và xin khách hàng phê duyệt trước khi bàn giao.

---

## Danh mục Skills

Hai phiên bản `skills/vi/` và `skills/en/` được duy trì đồng bộ 100% và kiểm tra tự động qua CI:

| Skill | Chuẩn nghiệp vụ được áp dụng | Tài liệu tham chiếu & script kiểm chứng | VI | EN |
| :--- | :--- | :--- | :---: | :---: |
| **`ba-stakeholder-scope`** | Phân loại 4 nhóm Power–Interest, lập bảng `Stakeholder Register` 10 cột, chặn lỗi ghi khách hàng vào *Người thực thi chiến lược*, đặt lịch IT *"Khi nào có nhu cầu"*, và tách phạm vi **App vs. Ops Portal**. | `stakeholder-10-cols.md`, `worked-example-ekyc.md` | [VI](skills/vi/ba-stakeholder-scope/SKILL.md) | [EN](skills/en/ba-stakeholder-scope/SKILL.md) |
| **`ba-meeting-minutes`** | Tách ghi chú họp thô thành Hiện trạng (As-Is), Mong muốn (To-Be), Quyết định đã chốt (`DEC-xx`), Action Items có người/hạn và Câu hỏi mở `[CẦN XÁC NHẬN]` (`OQ-xx`), kèm Email xác nhận khách hàng. | `elicitation-template.md`, `worked-example-mom.md` | [VI](skills/vi/ba-meeting-minutes/SKILL.md) | [EN](skills/en/ba-meeting-minutes/SKILL.md) |
| **`ba-gap-ooa`** | Thực hiện GAP Analysis 5 khía cạnh (Quy trình, Hệ thống, Dữ liệu, Tích hợp, Vận hành/Đào tạo) không nhảy cóc sang Solution, kèm OOA 5 bước tách cứng `Actor` vs. `Object`. | `gap-5-dimensions-ooa.md` | [VI](skills/vi/ba-gap-ooa/SKILL.md) | [EN](skills/en/ba-gap-ooa/SKILL.md) |
| **`ba-brd-writer`** | Viết BRD truy vết được theo mã `OBJ-xx`, `BR-xx`, `FR-xx` (MoSCoW + phân kênh App/Ops) và `NFR-xx` lượng hóa (`1000 CCU`, `< 1s`, `Idempotency Key`, `TLS 1.3`/`AES-256`), kèm cổng chặn rủi ro Bảo mật & Toàn vẹn dữ liệu. | `brd-template.md`, `brd-nfr-moscow.md`, `domain-guardrails.md` | [VI](skills/vi/ba-brd-writer/SKILL.md) | [EN](skills/en/ba-brd-writer/SKILL.md) |
| **`ba-bpmn-architect`** | Thiết kế BPMN 2.0 (White-box vs. Black-box Pool, Sequence vs. Message Flow, Transaction, cân bằng Gateway) và xuất file `.drawio` (`mxGraphModel` XML) chỉnh sửa được. | `bpmn-drawio-rules.md`, `validate_drawio_xml.py` | [VI](skills/vi/ba-bpmn-architect/SKILL.md) | [EN](skills/en/ba-bpmn-architect/SKILL.md) |
| **`ba-uml-state-activity`** | Sinh State Diagram và Activity Diagram Swimlane (10 ký hiệu chuẩn) bằng PlantUML, tự động kiểm tra đồ thị bắt lỗi trạng thái cụt (*dead-end*) và không tới được (*unreachable*). | `plantuml-state-activity.md`, `validate_state_puml.py` | [VI](skills/vi/ba-uml-state-activity/SKILL.md) | [EN](skills/en/ba-uml-state-activity/SKILL.md) |
| **`ba-usecase-spec`** | Vẽ Use Case Diagram (`<<include>>`, `<<extend>>`, Generalization) và bảng Đặc tả `UC-xx` phân biệt cứng `Trigger` vs. `Pre-Condition` và `Alternative` vs. `Exception` Flow. | `usecase-rules-template.md` | [VI](skills/vi/ba-usecase-spec/SKILL.md) | [EN](skills/en/ba-usecase-spec/SKILL.md) |

---

## Bảng Năng lực Cốt lõi

| Chống AI tự bịa | Chuẩn mã truy vết | Bảo vệ Bảo mật theo ngành | Kiểm chứng tự động (CI) |
| :--- | :--- | :--- | :--- |
| • Bắt buộc gắn `[CẦN XÁC NHẬN]`<br/>• Gom câu hỏi mở theo mã `OQ-xx`<br/>• Tách rõ đề xuất khỏi `DEC-xx`<br/>• Không tự chế tên người, SLA, KPI | • Chuẩn mã `OBJ`, `DEC`, `OQ`<br/>• Ánh xạ `BR-xx`, `FR-xx`, `NFR-xx`<br/>• Tách rạch ròi App vs. Ops Portal<br/>• Sẵn sàng nối tiếp sang `UC` / `US` | • Banking/FinTech: eKYC & PII<br/>• Quy tắc 4 mắt (`Verify -> Approve`)<br/>• Từ chối upload KYC qua chat ngoài<br/>• SaaS RBAC & khóa slot Healthcare | • Kiểm tra YAML frontmatter & tên<br/>• Giới hạn `<= 500` dòng `SKILL.md`<br/>• Kiểm tra link nội bộ không gãy<br/>• Khóa đồng bộ `skills/vi/` ↔ `skills/en/` |

---

## Kiến trúc Hệ thống

```mermaid
flowchart TD
    subgraph Input_Layer["1. ĐẦU VÀO THÔ TỪ DỰ ÁN"]
        Brief["Bối cảnh & Mục tiêu dự án"]
        Notes["Ghi chú / Transcript họp khảo sát"]
    end

    subgraph Skill_Pipeline["2. PIPELINE AGENT SKILLS SONG NGỮ (skills/vi & skills/en)"]
        S1["ba-stakeholder-scope<br/>(Power-Interest · Bảng 10 cột · App vs. Ops Scope)"]
        S2["ba-meeting-minutes<br/>(DEC-xx · Action Items · OQ-xx · Email xác nhận)"]
        S3["ba-brd-writer<br/>(BR / FR MoSCoW / NFR lượng hóa · Security Gate)"]
    end

    subgraph Reference_Layer["3. TRI THỨC PROGRESSIVE DISCLOSURE"]
        Refs["references/<br/>(Checklist · Domain Guardrails · Ví dụ mẫu)"]
        Assets["assets/<br/>(Template BRD & biểu mẫu chuẩn)"]
    end

    subgraph Quality_Layer["4. KIỂM CHỨNG TỰ ĐỘNG & PHÂN PHỐI"]
        Val["scripts/validate_skills.py<br/>(Schema · Link · Đồng bộ EN <-> VI)"]
        Tests["tests/test_validate_skills.py<br/>(Unittest Suite · GitHub Actions CI)"]
        Install["scripts/install.sh<br/>(--lang vi|en -> Global hoặc Workspace)"]
    end

    Brief --> S1
    Notes --> S2
    S1 --> S3
    S2 --> S3
    Refs -.-> S1 & S2 & S3
    Assets -.-> S3
    S1 & S2 & S3 --> Val --> Tests
    S1 & S2 & S3 --> Install
```

---

## Hướng dẫn Cài đặt & Sử dụng

### Yêu cầu hệ thống
- `bash` (để chạy `scripts/install.sh`)
- Python 3.10+ (chỉ dùng thư viện chuẩn, để chạy `scripts/validate_skills.py` và `tests/`)
- Công cụ AI hỗ trợ nạp chuẩn `agentskills.io` (Antigravity, Gemini CLI, Claude Code, Cursor, GitHub Copilot hoặc OpenAI Codex)

### Cài đặt

```bash
git clone https://github.com/Faewon/itba-agent-skills.git
cd itba-agent-skills

# Cài bản Tiếng Việt vào global (~/.gemini/config/skills/)
./scripts/install.sh --lang vi --global

# Hoặc cài bản English vào một dự án cụ thể (<project>/.agents/skills/)
./scripts/install.sh --lang en --workspace /path/to/your-project
```

> [!NOTE]
> `scripts/install.sh` sẽ ghi đè thư mục skill trùng tên đã tồn tại tại thư mục đích.

### Ví dụ sử dụng nhanh

Sau khi cài xong, nhắn trực tiếp yêu cầu tự nhiên để AI tự kích hoạt đúng skill:

```text
Phân tích Stakeholder theo ma trận Power-Interest, lập bảng Stakeholder Register 10 cột
và tách phạm vi In-Scope / Out-of-Scope (App vs. Ops Portal) cho dự án mở tài khoản eKYC.
```

---

## Cấu trúc Repository

```text
itba-agent-skills/
├── .github/workflows/skills-checks.yml   # GitHub Actions CI (validate skills + unittest)
├── assets/
│   └── banner.png                        # Hero banner tái tạo được bằng code
├── docs/
│   ├── README.md                         # Mục lục điều hướng tài liệu
│   ├── en/METHODOLOGY.md                 # Quy chuẩn đặt mã & Quality Gates (EN)
│   └── vi/METHODOLOGY.md                 # Quy chuẩn đặt mã & Quality Gates (VI)
├── scripts/
│   ├── build_banner.py                   # Script Pillow tạo assets/banner.png
│   ├── install.sh                        # Script cài 1 lệnh (--lang vi|en)
│   └── validate_skills.py                # Script kiểm tra schema, link & đồng bộ EN/VI
├── skills/
│   ├── en/                               # Phiên bản English
│   │   ├── ba-stakeholder-scope/
│   │   ├── ba-meeting-minutes/
│   │   └── ba-brd-writer/
│   └── vi/                               # Phiên bản Tiếng Việt
│       ├── ba-stakeholder-scope/
│       ├── ba-meeting-minutes/
│       └── ba-brd-writer/
├── tests/
│   └── test_validate_skills.py           # Unit test kiểm tra toàn vẹn repo
├── README.md                             # Trang chủ English
├── README.vi.md                          # Trang chủ Tiếng Việt
└── LICENSE                               # MIT License
```

---

## Kiểm thử & CI

Chạy trọn bộ kiểm chứng tại thư mục gốc repository:

```bash
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests -v
```

GitHub Actions tự động chạy cả 2 lệnh trên mỗi khi có `push` hoặc `pull_request` qua [`.github/workflows/skills-checks.yml`](.github/workflows/skills-checks.yml).

---

## Giấy phép

MIT License — xem chi tiết tại [LICENSE](LICENSE).
