<div align="center">

<img src="assets/banner.png" alt="ITBA Agent Skills Banner" width="100%"/>

# ITBA Agent Skills

**Bộ Agent Skills Song Ngữ (VI / EN) Chuẩn Mở & Knowledge Engine Offline cho IT Business Analyst**

*Biến yêu cầu thô từ khách hàng thành BRD truy vết được, BPMN 2.0 Draw.io XML, State Diagram PlantUML đã kiểm chứng đồ thị, User Story chuẩn INVEST và báo cáo review trên 6 nền tảng AI.*

<br/>

<p align="center">
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/Standard-agentskills.io-0284C7.svg?style=for-the-badge" alt="agentskills.io Standard"/></a>
  <a href="#danh-mục-9-skills-vi--en"><img src="https://img.shields.io/badge/Skills-9%20x%20VI%2FEN%20(18%20Dirs)-059669.svg?style=for-the-badge" alt="9 Bilingual Skills"/></a>
  <a href="#knowledge-engine-offline--xem-trước-blueprint"><img src="https://img.shields.io/badge/Knowledge_Base-62%20Structured%20Rules-111827.svg?style=for-the-badge" alt="62 Structured Rules"/></a>
  <a href=".github/workflows/skills-checks.yml"><img src="https://img.shields.io/badge/CI-GitHub%20Actions-475569.svg?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions CI"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-059669.svg?style=for-the-badge" alt="MIT License"/></a>
</p>

**Ngôn ngữ:** [English](README.md) | **Tiếng Việt**

[Blueprint Preview](#knowledge-engine-offline--xem-trước-blueprint) •
[Danh mục 9 Skills](#danh-mục-9-skills-vi--en) •
[Phạm vi ngành](#phạm-vi-ngành-hỗ-trợ) •
[Kiến trúc](#kiến-trúc-hệ-thống) •
[Cài đặt đa nền tảng](#cài-đặt-đa-nền-tảng) •
[Kiểm thử & CI](#kiểm-thử--ci) •
[Mục lục Docs](docs/README.md)

</div>

---

> [!IMPORTANT]
> **VÌ SAO CẦN ITBA AGENT SKILLS?**
>
> Dùng prompt rời rạc cho công việc ITBA thường gặp lỗi lặp đi lặp lại: mỗi phiên chat mới AI quên bảng `Stakeholder Register` 10 cột, trộn đề xuất chưa chốt vào quyết định họp, viết NFR chung chung (*"nhanh, bảo mật"*), hoặc tự bịa luật nghiệp vụ thay vì gắn nhãn `[CẦN XÁC NHẬN]`.
>
> **ITBA Agent Skills** kết hợp **9 module `SKILL.md` độc lập** (đồng bộ 2 bản Tiếng Việt & English), **5 bảng tri thức CSV (62 quy tắc chuẩn hóa)** kèm **bộ máy tìm kiếm BM25 & sinh Blueprint offline**, và **5 script kiểm chứng Python** giúp đầu ra BA nhất quán và kiểm chứng được.

---

## Knowledge Engine Offline & Xem trước Blueprint

Sinh ngay **ITBA Master Blueprint** theo đúng ngành hoàn toàn offline (không cần API key, chỉ dùng Python chuẩn):

```bash
python3 scripts/ba_blueprint.py "online eKYC banking onboarding" --project "Digital Bank eKYC" --persist ./ba-spec
```

```text
+--------------------------------------------------------------------------------------+
| ITBA MASTER BLUEPRINT: DIGITAL BANK EKYC                                             |
| DOMAIN: Digital Banking eKYC Onboarding (Finance)  |  ID: DOM-01                     |
+--------------------------------------------------------------------------------------+
|                                                                                      |
|   CHANNEL SPLIT:                                                                     |
|      Customer Mobile App (self-service eKYC) vs. Ops Portal (Verify ->               |
|      Approve/Reject, standardized reason codes, Audit Log)                           |
|                                                                                      |
|   KEY STAKEHOLDERS:                                                                  |
|      Sponsor (Head of Digital); Product Owner; Ops Verification Staff; Compliance &  |
|      Risk; Core Banking & eKYC IT; Retail Customers                                  |
|                                                                                      |
|   CORE OOA OBJECTS:                                                                  |
|      Customer; OnboardingApplication; IdentityDocument; PaymentAccount; AuditLog     |
|                                                                                      |
|   MANDATORY CONTROLS:                                                                |
|      Liveness anti-spoofing; TLS 1.3 + AES-256 PII encryption; Maker-Checker 4-eyes  |
|      approval; immutable Audit Log; Idempotency Key on submission                    |
|                                                                                      |
|   QUANTIFIED NFR TARGETS:                                                            |
|      - [NFR-06 Security PII] TLS 1.3 in transit; AES-256 at rest for PII (National   |
|        ID, phone, DOB); zero plaintext PII in application logs                       |
|      - [NFR-08 Auditability] Immutable Audit Log recording actor_id, role, action,   |
|        entity_id, before/after state, timestamp (UTC), and IP/Device ID              |
|      - [NFR-04 Data Integrity] All create/payment/submission APIs enforce an         |
|        Idempotency Key (24h TTL) preventing duplicate execution on retry             |
|      - [NFR-01 Performance] API p95 response time < 1.0s for standard reads/lookups; |
|        < 3.0s for external OCR/eKYC verification                                     |
|                                                                                      |
|   ANTI-PATTERNS TO AVOID:                                                            |
|      x [DOMAIN] Never allow staff to receive KYC photos via Zalo/chat to upload on   |
|        Ops Portal; never require CIF before account creation                         |
|      x [AP-10] Accepting requests for staff to collect KYC photos via chat apps and  |
|        upload on Ops Portal                                                          |
|                                                                                      |
|   PRE-DELIVERY QUALITY GATES:                                                        |
|      [ ] (Critical) Zero dead-end states, zero unreachable states, and explicit      |
|          timeout/cancel/reject transitions                                           |
|      [ ] (Critical) Every Must-Have FR-xx has a unique ID and maps to at least one   |
|          UC-xx or US-xx                                                              |
|                                                                                      |
+--------------------------------------------------------------------------------------+
```

Tra cứu trực tiếp kho tri thức bằng tìm kiếm BM25 (hỗ trợ tiếng Việt không phân biệt dấu):

```bash
python3 scripts/search.py "đặt lịch phòng khám" --domain domains --top 2
python3 scripts/search.py "idempotency pii" --domain nfr --top 4
python3 scripts/search.py "actor object" --domain glossary --top 3
```

---

## Danh mục 9 Skills (VI / EN)

Hai thư mục `skills/vi/` và `skills/en/` đóng gói trọn bộ **9 skill độc lập (18 thư mục)** được CI khóa đồng bộ 100%:

| Giai đoạn | Skill | Chuẩn nghiệp vụ được áp dụng | Tài liệu & Validator đi kèm | VI | EN |
| :---: | :--- | :--- | :--- | :---: | :---: |
| **1. Discovery** | **`ba-stakeholder-scope`** | Ma trận Power–Interest 4 nhóm, bảng `Stakeholder Register` 10 cột, `Người thực thi = team dự án`, lịch IT *"Khi nào có nhu cầu"*, tách App vs. Ops Portal | `stakeholder-10-cols.md`, `worked-example-ekyc.md` | [VI](skills/vi/ba-stakeholder-scope/SKILL.md) | [EN](skills/en/ba-stakeholder-scope/SKILL.md) |
| **1. Discovery** | **`ba-meeting-minutes`** | Tách ghi chú thô thành As-Is, To-Be, Quyết định (`DEC-xx`), Action Items, Câu hỏi mở `[CẦN XÁC NHẬN]` (`OQ-xx`) và Email xác nhận khách hàng | `elicitation-template.md`, `worked-example-mom.md` | [VI](skills/vi/ba-meeting-minutes/SKILL.md) | [EN](skills/en/ba-meeting-minutes/SKILL.md) |
| **2. Analysis** | **`ba-gap-ooa`** | GAP Analysis 5 khía cạnh (không nhảy cóc sang Solution) + OOA 5 bước phân biệt cứng `Actor` vs. `Object` | `gap-5-dimensions-ooa.md` | [VI](skills/vi/ba-gap-ooa/SKILL.md) | [EN](skills/en/ba-gap-ooa/SKILL.md) |
| **2. Analysis** | **`ba-brd-writer`** | BRD chuẩn mã `OBJ/BR/FR/NFR`, ưu tiên MoSCoW, lượng hóa NFR và cổng chặn rủi ro Bảo mật / Toàn vẹn dữ liệu | `brd-template.md`, `brd-nfr-moscow.md`, `domain-guardrails.md` | [VI](skills/vi/ba-brd-writer/SKILL.md) | [EN](skills/en/ba-brd-writer/SKILL.md) |
| **3. Modeling** | **`ba-bpmn-architect`** | BPMN 2.0 (White-box vs. Black-box Pool, Sequence vs. Message Flow, Transaction, cân bằng Gateway) → file `.drawio` XML sửa được | `bpmn-drawio-rules.md`, `validate_drawio_xml.py` | [VI](skills/vi/ba-bpmn-architect/SKILL.md) | [EN](skills/en/ba-bpmn-architect/SKILL.md) |
| **3. Modeling** | **`ba-uml-state-activity`** | PlantUML State Diagram & Activity Diagram Swimlane (10 ký hiệu chuẩn) + kiểm tra đồ thị bắt lỗi trạng thái cụt / unreachable | `plantuml-state-activity.md`, `validate_state_puml.py` | [VI](skills/vi/ba-uml-state-activity/SKILL.md) | [EN](skills/en/ba-uml-state-activity/SKILL.md) |
| **3. Modeling** | **`ba-usecase-spec`** | PlantUML Use Case Diagram (`<<include>>`, `<<extend>>`, Generalization) + Đặc tả `UC-xx` phân biệt `Trigger` vs. `Pre-Condition` và `Alternative` vs. `Exception` | `usecase-rules-template.md` | [VI](skills/vi/ba-usecase-spec/SKILL.md) | [EN](skills/en/ba-usecase-spec/SKILL.md) |
| **4. Backlog** | **`ba-user-story`** | User Story (`US-xx`) kèm 2–4 AC `Given/When/Then` kiểm thử được và tự tách nhỏ story theo tiêu chí **INVEST** | `invest-gwt-guide.md` | [VI](skills/vi/ba-user-story/SKILL.md) | [EN](skills/en/ba-user-story/SKILL.md) |
| **4. Quality Gate** | **`ba-spec-reviewer`** | Rà soát theo 12 tiêu chí (`Critical / Major / Minor`), kiểm tra chéo mã `FR <-> UC/US` và kết luận `ĐẠT / CHƯA ĐẠT` | `review-rubric.md`, `audit_spec_traceability.py` | [VI](skills/vi/ba-spec-reviewer/SKILL.md) | [EN](skills/en/ba-spec-reviewer/SKILL.md) |

---

## Phạm vi Ngành Hỗ trợ

Kho dữ liệu [`data/domains.csv`](data/domains.csv) phủ sẵn 8 nhóm nghiệp vụ cốt lõi:

| Nhóm ngành | Các miền nghiệp vụ | Kiểm soát tích hợp sẵn |
| :--- | :--- | :--- |
| **Tài chính & Ngân hàng** | Ngân hàng số eKYC, Ví điện tử & Thanh toán, Vay số & BNPL | Liveness, Maker–Checker 4 mắt, sổ cái kép nguyên tử, Idempotency Key, chống TOCTOU, log tuân thủ IFRS9/Basel |
| **Enterprise SaaS** | HRM / CRM / ERP đa khách hàng | Cô lập dữ liệu multi-tenant, phân quyền RBAC, Soft Delete giữ lịch sử, báo lỗi import theo dòng |
| **Y tế (Healthcare)** | Đặt lịch khám & Hồ sơ bệnh án (EHR) | Tách quyền Lễ tân vs. Bác sĩ, khóa tạm khung giờ 5–10 phút chống đặt trùng |
| **Thương mại & Vận hành** | E-Commerce, Logistics & Giao nhận, EdTech LMS | Khóa tồn kho có TTL, nhận voucher nguyên tử, đồng bộ POD offline, tự nộp bài khi hết giờ |

---

## Kiến trúc Hệ thống

```mermaid
flowchart TD
    subgraph KB["1. KHO TRI THỨC CẤU TRÚC (data/*.csv — 62 Quy tắc)"]
        D1["domains.csv (8) · nfr-benchmarks.csv (12)"]
        D2["ba-anti-patterns.csv (14) · glossary-itba.csv (16) · review-checklist.csv (12)"]
    end

    subgraph Engine["2. BỘ MÁY TÌM KIẾM & BLUEPRINT OFFLINE (scripts/)"]
        Search["search.py (BM25 không phân biệt dấu VI/EN)"]
        Blue["ba_blueprint.py (Xuất ASCII + MASTER.md)"]
    end

    subgraph Pipeline["3. PIPELINE 9 SKILLS SONG NGỮ (skills/vi & skills/en)"]
        P1["Discovery: ba-stakeholder-scope · ba-meeting-minutes"]
        P2["Analysis: ba-gap-ooa · ba-brd-writer"]
        P3["Modeling: ba-bpmn-architect · ba-uml-state-activity · ba-usecase-spec"]
        P4["Backlog & QA: ba-user-story · ba-spec-reviewer"]
    end

    subgraph Auditors["4. BỘ KIỂM CHỨNG TỰ ĐỘNG & CI"]
        V1["validate_skills.py (Schema & Đồng bộ EN<->VI)"]
        V2["validate_data.py (Toàn vẹn CSV)"]
        V3["validate_state_puml.py · validate_drawio_xml.py · audit_spec_traceability.py"]
    end

    D1 & D2 --> Search --> Blue
    Search -.-> P1 & P2 & P3 & P4
    P1 --> P2 --> P3 --> P4
    P3 & P4 --> V3
    P1 & P2 & P3 & P4 --> V1
    D1 & D2 --> V2
```

---

## Cài đặt Đa Nền tảng

### Yêu cầu hệ thống
- `bash` (cho `scripts/install.sh`)
- Python 3.10+ (chỉ dùng thư viện chuẩn — không cần cài gói ngoài)

### Cài đặt 1 lệnh

```bash
git clone https://github.com/Faewon/itba-agent-skills.git
cd itba-agent-skills

# Cài bản Tiếng Việt vào global cho Antigravity (~/.gemini/config/skills/)
./scripts/install.sh --lang vi --target antigravity --global

# Hoặc cài vào dự án cho Claude Code, Cursor, Copilot, Codex, Windsurf hoặc tất cả
./scripts/install.sh --lang vi --target claude --workspace /path/to/your-project
./scripts/install.sh --lang vi --target all --workspace /path/to/your-project
```

| `--target` | Đường dẫn Global (`--global`) | Đường dẫn Dự án (`--workspace <dir>`) |
| :--- | :--- | :--- |
| `antigravity` *(mặc định)* | `~/.gemini/config/skills/` | `<dir>/.agents/skills/` |
| `claude` | `~/.claude/skills/` | `<dir>/.claude/skills/` |
| `cursor` | `~/.cursor/skills/` | `<dir>/.cursor/skills/` |
| `copilot` | `~/.copilot/skills/` | `<dir>/.github/skills/` |
| `codex` | `~/.codex/skills/` | `<dir>/.codex/skills/` |
| `windsurf` | `~/.codeium/windsurf/skills/` | `<dir>/.windsurf/skills/` |
| `all` | Cài đồng thời cả 6 vị trí global | Cài đồng thời cả 6 vị trí workspace |

> [!NOTE]
> `scripts/install.sh` sẽ ghi đè thư mục skill trùng tên đã tồn tại tại thư mục đích.

---

## Hồ sơ Mẫu Đã Kiểm chứng End-to-End

Xem thư mục [`examples/ekyc-onboarding/`](examples/ekyc-onboarding/) chứa trọn bộ tài liệu mẫu (`brd.md`, `use-cases.md`, `lifecycle.puml`, `process.drawio`) đã vượt qua cả 3 bộ kiểm chứng tự động trong CI.

---

## Kiểm thử & CI

Chạy trọn bộ kiểm chứng tại thư mục gốc repository:

```bash
python3 scripts/validate_skills.py
python3 scripts/validate_data.py
python3 scripts/validate_state_puml.py examples/ekyc-onboarding/lifecycle.puml
python3 scripts/validate_drawio_xml.py examples/ekyc-onboarding/process.drawio
python3 scripts/audit_spec_traceability.py examples/ekyc-onboarding/
python3 -m unittest discover -s tests -v
```

GitHub Actions tự động chạy toàn bộ kiểm tra trên mỗi `push` và `pull_request` qua [`.github/workflows/skills-checks.yml`](.github/workflows/skills-checks.yml).

---

## Giấy phép

MIT License — xem chi tiết tại [LICENSE](LICENSE).
