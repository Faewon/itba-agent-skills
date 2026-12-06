<div align="center">

<img src="assets/banner.png" alt="ITBA Agent Skills Banner" width="100%"/>

# ITBA Agent Skills

**Trọn Bộ 31 Agent Skills Chuẩn BABOK® v3 + Doanh nghiệp Hiện đại Đa Ngữ (VI / EN / 简体中文 / 日本語 — 124 Gói), Local MCP Server, Knowledge Engine Offline & Trình Xuất Jira/RTM/HTML/Word/Excel**

*Biến yêu cầu thô thành Chiến lược & Business Case, BRD, SRS (IEEE 29148), BPMN 2.0 Draw.io XML, ERD chân chim 3NF, API Mapping & Sequence Diagram, Wireframe HTML tương tác, Ma trận Phân quyền RBAC/4-Mắt, SQL Đối soát, UAT, Đánh giá Giải pháp sau Go-Live & Hồ sơ Word/Excel trên 6 nền tảng AI.*

<br/>

<p align="center">
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/Standard-agentskills.io%20(5--Component)-0284C7.svg?style=for-the-badge" alt="agentskills.io Standard"/></a>
  <a href="#danh-mục-31-skills-4-ngôn-ngữ--124-gói-tự-thân"><img src="https://img.shields.io/badge/Skills-31%20x%204%20Langs%20(124%20Packages)-059669.svg?style=for-the-badge" alt="31 Multilingual Skills"/></a>
  <a href="#knowledge-engine-offline--xem-trước-blueprint"><img src="https://img.shields.io/badge/BABOK_v3_KB-286%20Rules%20(16%20Domains)-111827.svg?style=for-the-badge" alt="286 Structured Rules"/></a>
  <a href="mcp/README.md"><img src="https://img.shields.io/badge/MCP_Server-8%20Tools%20%2B%204%20Prompts-7C3AED.svg?style=for-the-badge" alt="Local MCP Server"/></a>
  <a href="https://faewon.github.io/itba-agent-skills/"><img src="https://img.shields.io/badge/Live_Catalog-GitHub%20Pages-0284C7.svg?style=for-the-badge" alt="Live Interactive Catalog"/></a>
  <a href=".github/workflows/skills-checks.yml"><img src="https://img.shields.io/badge/CI-GitHub%20Actions-475569.svg?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions CI"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-059669.svg?style=for-the-badge" alt="MIT License"/></a>
</p>

[![M8ven Score](https://m8ven.ai/badge/mcp/faewon-itba-agent-skills-xvtq4g?v=e6888d72f7dfed66630088f2d1f6d03d)](https://m8ven.ai/mcp/faewon-itba-agent-skills-xvtq4g?s=readme)

**Ngôn ngữ:** [English](README.md) | **Tiếng Việt** | [简体中文](README.zh.md) | [日本語](README.ja.md)

[Blueprint Preview](#knowledge-engine-offline--xem-trước-blueprint) •
[Cấu trúc 5 Thành phần](#cấu-trúc-chuẩn-5-thành-phần-tự-thân-của-mỗi-skill) •
[Danh mục 31 Skills](#danh-mục-31-skills-4-ngôn-ngữ--124-gói-tự-thân) •
[Ma trận BABOK v3](docs/en/BABOK-V3-COVERAGE-MATRIX.md) •
[Local MCP Server](mcp/README.md) •
[Catalog Offline](docs/index.html) •
[Xuất Word / Excel](#xuất-file-word-docx--excel-xlsx-offline) •
[Cài đặt đa nền tảng](#cài-đặt-đa-nền-tảng) •
[Kiểm thử & CI](#kiểm-thử--ci) •
[Changelog](CHANGELOG.md) •
[Contributing](CONTRIBUTING.md)

</div>

---

> [!IMPORTANT]
> **VÌ SAO CẦN ITBA AGENT SKILLS?**
>
> Dùng prompt rời rạc cho công việc ITBA & System Analyst rất dễ thủng chuẩn kỹ thuật: mỗi phiên chat mới AI quên bảng `Stakeholder Register` 10 cột, trộn đề xuất chưa chốt vào quyết định họp, viết NFR cảm tính (*"nhanh, bảo mật"*), dùng `FLOAT` lưu tiền tệ gây sai số làm tròn, cấp trùng quyền khởi tạo & tự duyệt (vi phạm nguyên tắc 4 mắt), hoặc tự bịa quy định thay vì gắn nhãn `[CẦN XÁC NHẬN]`.
>
> **ITBA Agent Skills v1.1** đóng gói **31 bộ skill chuẩn BABOK® v3 + Doanh nghiệp hiện đại tự thân đủ 5 thành phần** (đồng bộ 100% 4 bản Tiếng Việt, English, 简体中文 & 日本語 — **124 gói độc lập**), **9 bảng tri thức CSV (286 quy tắc trên 16 miền nghiệp vụ & toàn bộ BABOK® v3)** kèm **bộ máy tìm kiếm BM25 & sinh Blueprint theo Perspective offline**, **CLI thống nhất (`scripts/itba.py`)**, **Local MCP Server 8 công cụ + 4 Prompts**, **Bảng chấm điểm chất lượng đặc tả 0–100 (`score_spec_suite.py`)**, và **trình xuất Word/Excel/Jira/ADO/Linear/GitHub/Confluence/Notion/RTM/HTML Portal thuần Python**.

---

## Cấu trúc Chuẩn 5 Thành phần Tự thân của Mỗi Skill

Mọi thư mục skill trong `skills/vi/`, `skills/en/`, `skills/zh/` và `skills/ja/` đều đóng gói đủ 5 thành phần chuẩn để hoạt động độc lập hoàn toàn ngay cả khi cài rời sang dự án khác:

```text
<skill-name>/
├── SKILL.md            # Bắt buộc: YAML metadata + hướng dẫn quy trình & Anti-Patterns (<= 500 dòng)
├── scripts/            # Script kiểm định Python 3 chuẩn (0 dependency, hỗ trợ --help & mã thoát 0/1)
├── references/         # Tài liệu chuyên sâu, quy chuẩn kỹ thuật, rubric & ví dụ thực tế (1 cấp thư mục)
├── assets/             # File tĩnh, JSON schema, bảng cấu hình regex/style & thông số nghiệp vụ
└── templates/          # Boilerplate & file mẫu đầu ra sạch (.md, .drawio, .puml, .yaml, .sql)
```

---

## Knowledge Engine Offline & Xem trước Blueprint

Sinh ngay **ITBA Master Blueprint** theo đúng ngành hoàn toàn offline (không cần API key, chỉ dùng Python chuẩn):

```bash
python3 scripts/ba_blueprint.py "online eKYC banking onboarding" --project "Digital Bank eKYC" --perspective it --persist ./ba-spec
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
python3 scripts/search.py "decimal erd float money" --domain anti-patterns --top 3
python3 scripts/search.py "maker checker sod" --domain glossary --top 3
```

---

## Danh mục 31 Skills (4 Ngôn ngữ = 124 Gói Tự thân)

Bốn phiên bản (`skills/vi/`, `skills/en/`, `skills/zh/`, `skills/ja/`) đóng gói trọn bộ **31 skill chuẩn BABOK® v3 + Doanh nghiệp Hiện đại 5 thành phần (124 gói)** (`100%` 30 tác vụ, 50 kỹ thuật, 29 năng lực & 5 góc nhìn BABOK — xem [BABOK-V3-COVERAGE-MATRIX.md](docs/en/BABOK-V3-COVERAGE-MATRIX.md)) được CI khóa đồng bộ cấu trúc 100%:

| Giai đoạn SDLC | Skill | Chuẩn nghiệp vụ & Kỹ thuật áp dụng | Script kiểm định nhúng sẵn (`scripts/`) | VI | EN | ZH | JA |
| :---: | :--- | :--- | :--- | :-: | :-: | :-: | :-: |
| **0. Điều phối** | **`ba-project-orchestrator`** | Điều phối đầu-cuối qua 6 Cổng Chất lượng (Greenfield / Migration / CR) & theo dõi `ba-spec/MASTER.md` | `validate_master_tracker.py` | [VI](skills/vi/ba-project-orchestrator/SKILL.md) | [EN](skills/en/ba-project-orchestrator/SKILL.md) | [ZH](skills/zh/ba-project-orchestrator/SKILL.md) | [JA](skills/ja/ba-project-orchestrator/SKILL.md) |
| **1. Khảo sát** | **`ba-stakeholder-scope`** | Ma trận Power–Interest 4 nhóm, bảng `Stakeholder Register` 10 cột (`Người thực thi = đội dự án`), tách App vs. Ops | `validate_stakeholder_register.py` | [VI](skills/vi/ba-stakeholder-scope/SKILL.md) | [EN](skills/en/ba-stakeholder-scope/SKILL.md) | [ZH](skills/zh/ba-stakeholder-scope/SKILL.md) | [JA](skills/ja/ba-stakeholder-scope/SKILL.md) |
| **1. Khảo sát** | **`ba-elicitation-plan`** | Kế hoạch khảo sát BABOK trước buổi họp, phân tích tài liệu nền, bộ câu hỏi mở phân tầng theo vai trò (`Q-xx`) | `validate_elicitation_plan.py` | [VI](skills/vi/ba-elicitation-plan/SKILL.md) | [EN](skills/en/ba-elicitation-plan/SKILL.md) | [ZH](skills/zh/ba-elicitation-plan/SKILL.md) | [JA](skills/ja/ba-elicitation-plan/SKILL.md) |
| **1. Khảo sát** | **`ba-meeting-minutes`** | Biên bản họp tách rõ `DEC-xx`, Action Items có Owner + Deadline, câu hỏi mở `[CẦN XÁC NHẬN]` `OQ-xx` & email xác nhận | `validate_mom.py` | [VI](skills/vi/ba-meeting-minutes/SKILL.md) | [EN](skills/en/ba-meeting-minutes/SKILL.md) | [ZH](skills/zh/ba-meeting-minutes/SKILL.md) | [JA](skills/ja/ba-meeting-minutes/SKILL.md) |
| **2. Phân tích** | **`ba-gap-ooa`** | GAP Analysis 5 khía cạnh + OOA 5 bước phân biệt cứng `Actor` bên ngoài và `Object` dữ liệu lưu trữ | `validate_gap_ooa.py` | [VI](skills/vi/ba-gap-ooa/SKILL.md) | [EN](skills/en/ba-gap-ooa/SKILL.md) | [ZH](skills/zh/ba-gap-ooa/SKILL.md) | [JA](skills/ja/ba-gap-ooa/SKILL.md) |
| **2. Phân tích** | **`ba-bpmn-architect`** | BPMN 2.0 (White-box vs. Black-box Pool, Sequence vs. Message Flow, Transaction) → file `.drawio` XML sửa được | `validate_drawio_xml.py` | [VI](skills/vi/ba-bpmn-architect/SKILL.md) | [EN](skills/en/ba-bpmn-architect/SKILL.md) | [ZH](skills/zh/ba-bpmn-architect/SKILL.md) | [JA](skills/ja/ba-bpmn-architect/SKILL.md) |
| **2. Phân tích** | **`ba-brd-writer`** | BRD chuẩn mã `OBJ/BR/FR/NFR`, ưu tiên MoSCoW (`Must <= 70%`), lượng hóa NFR và chặn rủi ro Bảo mật / PII | `validate_brd.py` | [VI](skills/vi/ba-brd-writer/SKILL.md) | [EN](skills/en/ba-brd-writer/SKILL.md) | [ZH](skills/zh/ba-brd-writer/SKILL.md) | [JA](skills/ja/ba-brd-writer/SKILL.md) |
| **3. Chức năng** | **`ba-srs-writer`** | Đặc tả hệ thống SRS / FSD chuẩn IEEE 29148 (`SYS-xx`), Decision Tables, tiến trình ngầm `CRON-xx`, RTO/RPO | `validate_srs_doc.py` | [VI](skills/vi/ba-srs-writer/SKILL.md) | [EN](skills/en/ba-srs-writer/SKILL.md) | [ZH](skills/zh/ba-srs-writer/SKILL.md) | [JA](skills/ja/ba-srs-writer/SKILL.md) |
| **3. Chức năng** | **`ba-usecase-spec`** | Sơ đồ PlantUML Use Case (`<<include>>`, `<<extend>>`) + Đặc tả 13 mục `UC-xx` (`Trigger` vs `Pre-Condition`, `Alt` vs `Exc`) | `validate_usecase_spec.py` | [VI](skills/vi/ba-usecase-spec/SKILL.md) | [EN](skills/en/ba-usecase-spec/SKILL.md) | [ZH](skills/zh/ba-usecase-spec/SKILL.md) | [JA](skills/ja/ba-usecase-spec/SKILL.md) |
| **3. Chức năng** | **`ba-uml-state-activity`** | PlantUML State Machine & Swimlane Activity Diagram + kiểm định đồ thị bắt lỗi trạng thái cụt / unreachable | `validate_state_puml.py` | [VI](skills/vi/ba-uml-state-activity/SKILL.md) | [EN](skills/en/ba-uml-state-activity/SKILL.md) | [ZH](skills/zh/ba-uml-state-activity/SKILL.md) | [JA](skills/ja/ba-uml-state-activity/SKILL.md) |
| **3. Chức năng** | **`ba-user-story`** | Backlog `US-xx` kèm Acceptance Criteria `Given/When/Then` và tách nhỏ story theo tiêu chí **INVEST** | `validate_user_stories.py` | [VI](skills/vi/ba-user-story/SKILL.md) | [EN](skills/en/ba-user-story/SKILL.md) | [ZH](skills/zh/ba-user-story/SKILL.md) | [JA](skills/ja/ba-user-story/SKILL.md) |
| **4. Kỹ thuật** | **`ba-screen-ui-spec`** | Đặc tả màn hình (`SCR-xx`), Wireframe ASCII, 5 trạng thái UI (`Empty/Loading/Success/Error/Read-Only`), Ma trận Validation | `validate_screen_spec.py` | [VI](skills/vi/ba-screen-ui-spec/SKILL.md) | [EN](skills/en/ba-screen-ui-spec/SKILL.md) | [ZH](skills/zh/ba-screen-ui-spec/SKILL.md) | [JA](skills/ja/ba-screen-ui-spec/SKILL.md) |
| **4. Kỹ thuật** | **`ba-wireframe-prototype`** | Sinh 1 file Wireframe HTML đen-trắng tương tác offline tích hợp thanh chuyển nhanh 5 trạng thái UI từ `SCR-xx` | `validate_wireframe_html.py` | [VI](skills/vi/ba-wireframe-prototype/SKILL.md) | [EN](skills/en/ba-wireframe-prototype/SKILL.md) | [ZH](skills/zh/ba-wireframe-prototype/SKILL.md) | [JA](skills/ja/ba-wireframe-prototype/SKILL.md) |
| **4. Kỹ thuật** | **`ba-rbac-audit-spec`** | Ma trận phân quyền RBAC/ABAC, kiểm tra nguyên tắc 4 mắt Maker–Checker SoD, Notification Matrix (`EVT-xx`) & Audit Log | `validate_rbac_matrix.py` | [VI](skills/vi/ba-rbac-audit-spec/SKILL.md) | [EN](skills/en/ba-rbac-audit-spec/SKILL.md) | [ZH](skills/zh/ba-rbac-audit-spec/SKILL.md) | [JA](skills/ja/ba-rbac-audit-spec/SKILL.md) |
| **4. Kỹ thuật** | **`ba-erd-data-model`** | PlantUML Crow's Foot ERD chuẩn 3NF + Data Dictionary (`PK/FK`, tách bảng trung gian `N-N`, `DECIMAL(19,4)` tiền tệ, Soft Delete) | `validate_erd_puml.py` | [VI](skills/vi/ba-erd-data-model/SKILL.md) | [EN](skills/en/ba-erd-data-model/SKILL.md) | [ZH](skills/zh/ba-erd-data-model/SKILL.md) | [JA](skills/ja/ba-erd-data-model/SKILL.md) |
| **4. Kỹ thuật** | **`ba-api-integration-spec`** | Hợp đồng REST/Webhook (`API-xx`), OpenAPI 3.1, Source-to-Target Field Mapping, bảng mã lỗi, `Idempotency-Key` & Sequence Diagram | `validate_sequence_puml.py` | [VI](skills/vi/ba-api-integration-spec/SKILL.md) | [EN](skills/en/ba-api-integration-spec/SKILL.md) | [ZH](skills/zh/ba-api-integration-spec/SKILL.md) | [JA](skills/ja/ba-api-integration-spec/SKILL.md) |
| **5. Dữ liệu & Go-Live** | **`ba-sql-analytics-report`** | Truy vấn SQL Profiling/Đối soát cho BA + Đặc tả Báo cáo BI & Từ điển Công thức KPI (`RPT-xx`, `Cut-off T+0/T+1`) | `validate_sql_and_report.py` | [VI](skills/vi/ba-sql-analytics-report/SKILL.md) | [EN](skills/en/ba-sql-analytics-report/SKILL.md) | [ZH](skills/zh/ba-sql-analytics-report/SKILL.md) | [JA](skills/ja/ba-sql-analytics-report/SKILL.md) |
| **5. Dữ liệu & Go-Live** | **`ba-data-migration-cutover`** | Bảng ánh xạ chuyển đổi dữ liệu (DMS), quy tắc làm sạch, đối soát lệch số dư = `0.00`, kịch bản Cutover & Rollback | `validate_migration_plan.py` | [VI](skills/vi/ba-data-migration-cutover/SKILL.md) | [EN](skills/en/ba-data-migration-cutover/SKILL.md) | [ZH](skills/zh/ba-data-migration-cutover/SKILL.md) | [JA](skills/ja/ba-data-migration-cutover/SKILL.md) |
| **6. QA & Kiểm toán** | **`ba-spec-reviewer`** | Cổng rà soát đặc tả trước khi code (`Critical/Major/Minor`), kiểm tra chéo mã truy vết, kết luận `ĐẠT / CHƯA ĐẠT` | `audit_spec_traceability.py` | [VI](skills/vi/ba-spec-reviewer/SKILL.md) | [EN](skills/en/ba-spec-reviewer/SKILL.md) | [ZH](skills/zh/ba-spec-reviewer/SKILL.md) | [JA](skills/ja/ba-spec-reviewer/SKILL.md) |
| **6. QA & Kiểm toán** | **`ba-uat-test-suite`** | Kế hoạch UAT, bộ Test Cases (`TC-xx`) phủ đủ 6 nhóm (Happy/Alt/Negative/Boundary/RBAC/Concurrency), RTM toàn trình & Sign-off | `validate_uat_coverage.py` | [VI](skills/vi/ba-uat-test-suite/SKILL.md) | [EN](skills/en/ba-uat-test-suite/SKILL.md) | [ZH](skills/zh/ba-uat-test-suite/SKILL.md) | [JA](skills/ja/ba-uat-test-suite/SKILL.md) |
| **7. Quản trị CR** | **`ba-change-request-impact`** | Tài liệu Yêu cầu Thay đổi (`CR-xx`) đối chiếu Trước/Sau + Phân tích Tác động 6 Tầng (BR, Scope, UI, DB, API, UAT/Timeline) | `validate_cr_impact.py` | [VI](skills/vi/ba-change-request-impact/SKILL.md) | [EN](skills/en/ba-change-request-impact/SKILL.md) | [ZH](skills/zh/ba-change-request-impact/SKILL.md) | [JA](skills/ja/ba-change-request-impact/SKILL.md) |
| **0. Kế hoạch BABOK** | **`ba-planning-governance`** | BABOK Ch 3 & 7.4: BA Approach (Predictive/Adaptive), Quản trị phê duyệt, Tái sử dụng yêu cầu, BA KPIs & Viewpoints | `validate_ba_plan.py` | [VI](skills/vi/ba-planning-governance/SKILL.md) | [EN](skills/en/ba-planning-governance/SKILL.md) | [ZH](skills/zh/ba-planning-governance/SKILL.md) | [JA](skills/ja/ba-planning-governance/SKILL.md) |
| **0. Chiến lược** | **`ba-strategy-analysis`** | BABOK Ch 2 & 6: BACCM (6 khái niệm), Hiện trạng/Tương lai, BMC, SWOT, 5 Whys/Fishbone, Sẵn sàng tổ chức & `TRN-xx` | `validate_strategy_analysis.py` | [VI](skills/vi/ba-strategy-analysis/SKILL.md) | [EN](skills/en/ba-strategy-analysis/SKILL.md) | [ZH](skills/zh/ba-strategy-analysis/SKILL.md) | [JA](skills/ja/ba-strategy-analysis/SKILL.md) |
| **0. Rủi ro & RAID** | **`ba-risk-analysis`** | BABOK 6.3 & 10.38: Sổ Rủi ro định lượng (`RSK-xx` L×I), Ngưỡng chấp nhận, 5 chiến lược ứng phó & nhật ký `ASM/CON/DEP` | `validate_risk_register.py` | [VI](skills/vi/ba-risk-analysis/SKILL.md) | [EN](skills/en/ba-risk-analysis/SKILL.md) | [ZH](skills/zh/ba-risk-analysis/SKILL.md) | [JA](skills/ja/ba-risk-analysis/SKILL.md) |
| **2. Giá trị & ROI** | **`ba-business-case-value`** | BABOK 7.5–7.6 & 10.20/10.49: Phương án Build vs. Buy, Tài chính ROI/NPV/IRR/Payback/TCO & Chấm điểm Vendor RFP | `validate_business_case.py` | [VI](skills/vi/ba-business-case-value/SKILL.md) | [EN](skills/en/ba-business-case-value/SKILL.md) | [ZH](skills/zh/ba-business-case-value/SKILL.md) | [JA](skills/ja/ba-business-case-value/SKILL.md) |
| **3. Quy tắc & DMN** | **`ba-decision-rules-model`** | BABOK 10.9/10.17/10.11/10.13: Tách Quy tắc Định nghĩa/Hành vi, Bảng quyết định DMN (Hit Policy), Concept Model & DFD | `validate_decision_rules.py` | [VI](skills/vi/ba-decision-rules-model/SKILL.md) | [EN](skills/en/ba-decision-rules-model/SKILL.md) | [ZH](skills/zh/ba-decision-rules-model/SKILL.md) | [JA](skills/ja/ba-decision-rules-model/SKILL.md) |
| **8. Hậu Go-Live** | **`ba-solution-evaluation`** | BABOK Ch 8 (Đủ 5 Tác vụ): Balanced Scorecard 4 chiều, `SLIM-xx` vs. `ELIM-xx`, Kỷ luật Chi phí chìm & Đề xuất tăng giá trị | `validate_solution_eval.py` | [VI](skills/vi/ba-solution-evaluation/SKILL.md) | [EN](skills/en/ba-solution-evaluation/SKILL.md) | [ZH](skills/zh/ba-solution-evaluation/SKILL.md) | [JA](skills/ja/ba-solution-evaluation/SKILL.md) |
| **4. AI / LLM** | **`ba-ai-agent-requirements`** | Đặc tả AI/LLM/RAG & Agent (`AI-xx`), Bộ kiểm thử vàng Golden Eval, SLO ảo giác/độ trễ/chi phí token, Guardrails & HITL | `validate_ai_agent_spec.py` | [VI](skills/vi/ba-ai-agent-requirements/SKILL.md) | [EN](skills/en/ba-ai-agent-requirements/SKILL.md) | [ZH](skills/zh/ba-ai-agent-requirements/SKILL.md) | [JA](skills/ja/ba-ai-agent-requirements/SKILL.md) |
| **4. Bảo mật & DPIA** | **`ba-compliance-privacy-spec`** | Danh mục PII (`PII-xx`), Cơ sở pháp lý & Consent (Nghị định 13/GDPR/PDPA/APPI/PIPL), Lưu trữ/Xóa DSAR & DPIA | `validate_privacy_compliance.py` | [VI](skills/vi/ba-compliance-privacy-spec/SKILL.md) | [EN](skills/en/ba-compliance-privacy-spec/SKILL.md) | [ZH](skills/zh/ba-compliance-privacy-spec/SKILL.md) | [JA](skills/ja/ba-compliance-privacy-spec/SKILL.md) |
| **4. Sự kiện EDA** | **`ba-event-architecture-spec`** | Kiến trúc hướng sự kiện (`DE-xx`), Kafka/PubSub Topic & Partition Key, AsyncAPI, Outbox/Lũy đẳng, DLQ & Eventual UX | `validate_event_spec.py` | [VI](skills/vi/ba-event-architecture-spec/SKILL.md) | [EN](skills/en/ba-event-architecture-spec/SKILL.md) | [ZH](skills/zh/ba-event-architecture-spec/SKILL.md) | [JA](skills/ja/ba-event-architecture-spec/SKILL.md) |
| **7. Sẵn sàng Go-Live** | **`ba-release-readiness-training`** | Checklist sẵn sàng vận hành (`ORR-xx`), Canary/Feature Flag Kill-Switch, SOP & Đào tạo, Hypercare L1/L2/L3 SLA | `validate_release_readiness.py` | [VI](skills/vi/ba-release-readiness-training/SKILL.md) | [EN](skills/en/ba-release-readiness-training/SKILL.md) | [ZH](skills/zh/ba-release-readiness-training/SKILL.md) | [JA](skills/ja/ba-release-readiness-training/SKILL.md) |

---

## Phạm vi Ngành Hỗ trợ (10 Miền Nghiệp vụ)

Kho dữ liệu [`data/domains.csv`](data/domains.csv) phủ sẵn 10 nhóm nghiệp vụ trọng yếu:

| Nhóm ngành | Các miền nghiệp vụ | Kiểm soát tích hợp sẵn |
| :--- | :--- | :--- |
| **Tài chính, Ngân hàng & Bảo hiểm** | Ngân hàng số eKYC, Ví điện tử & Thanh toán, Vay số & BNPL, InsurTech Bảo hiểm & Bồi thường | Liveness, Maker–Checker 4 mắt SoD, sổ cái kép nguyên tử, `DECIMAL(19,4)`, Idempotency Key, log IFRS9/Basel |
| **Doanh nghiệp & Chuyển đổi Core** | SaaS HRM / CRM / ERP đa khách hàng, Hiện đại hóa Core & Chuyển đổi Dữ liệu | Cô lập multi-tenant, ma trận RBAC/ABAC, Soft Delete, đối soát ETL sai số `0.00`, Cutover Rollback định giờ |
| **Y tế (Healthcare)** | Đặt lịch khám & Hồ sơ bệnh án (EHR) | Tách quyền Lễ tân vs. Bác sĩ, khóa tạm khung giờ 5–10 phút chống đặt trùng |
| **Thương mại, Logistics & Giáo dục** | E-Commerce, Logistics & Đội xe, EdTech LMS | Khóa tồn kho có TTL, nhận voucher nguyên tử, đồng bộ POD offline, tự nộp bài khi hết giờ |

---

## Kiến trúc Hệ thống

```mermaid
flowchart TD
    subgraph KB["1. KHO TRI THỨC CẤU TRÚC (9 CSVs — 264 Quy tắc)"]
        D1["domains (10) · nfr-benchmarks (22) · anti-patterns (32) · glossary (56) · checklist (30)"]
        D2["babok-tasks (30) · babok-techniques (50) · babok-competencies (29) · babok-perspectives (5)"]
    end

    subgraph Engine["2. BỘ MÁY TÌM KIẾM & BLUEPRINT OFFLINE (scripts/)"]
        Search["search.py (BM25 đa ngữ EN/VI/ZH/JA)"]
        Blue["ba_blueprint.py (Perspective + BACCM + MASTER.md)"]
    end

    subgraph Pipeline["3. TỔ HỢP 27 SKILLS CHUẨN 5 THÀNH PHẦN (en / vi / zh / ja — 108 Gói)"]
        P1["0-2. Chiến lược & Phân tích: plan · strategy · risk · stakeholder · elicitation · mom · gap-ooa · bpmn · brd · business-case"]
        P2["3. Chức năng & Quy tắc: srs · usecase · uml-state-activity · user-story · decision-rules"]
        P3["4. Thiết kế Kỹ thuật: screen-ui · wireframe · rbac-audit · erd-data-model · api-integration"]
        P4["5-8. Dữ liệu, UAT, CR & Đánh giá: sql-report · migration-cutover · spec-reviewer · uat · cr-impact · solution-evaluation"]
    end

    subgraph Auditors["4. BỘ KIỂM ĐỊNH TỰ ĐỘNG & CI"]
        V1["validate_skills.py (Chuẩn 5 Thành phần & Đồng bộ EN/VI/ZH/JA)"]
        V2["validate_data.py (Toàn vẹn CSV RFC-4180)"]
        V3["Kiểm định State · ERD · Sequence · Draw.io XML · Truy vết RTM"]
    end

    D1 & D2 --> Search --> Blue
    Search -.-> P1 & P2 & P3 & P4
    P1 --> P2 --> P3 --> P4
    P2 & P3 & P4 --> V3
    P1 & P2 & P3 & P4 --> V1
    D1 & D2 --> V2
```

---

## Cài đặt Đa Nền tảng

### Yêu cầu hệ thống
- `bash` (macOS / Linux / Git Bash) hoặc PowerShell 5.1+ / 7+ (Windows `scripts/install.ps1`)
- Python 3.9+ (chỉ dùng thư viện chuẩn — không cần cài gói ngoài)

### Cài đặt 1 lệnh (macOS / Linux & Windows)

```bash
git clone https://github.com/Faewon/itba-agent-skills.git
cd itba-agent-skills

# macOS / Linux: cài trọn bộ 27 skill Tiếng Việt vào global cho Antigravity
./scripts/install.sh --lang vi --target antigravity --global

# Cài chọn lọc vài skill lẻ vào thư mục dự án
./scripts/install.sh --lang vi --target claude --skill ba-brd-writer,ba-erd-data-model --workspace /path/to/project

# Windows PowerShell: cài toàn bộ hoặc cài chọn lọc theo tên skill
.\scripts\install.ps1 -Lang vi -Target cursor -Global
.\scripts\install.ps1 -Lang vi -Target claude -Skill ba-srs-writer,ba-api-integration-spec -Workspace C:\Projects\MyApp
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

---

## Xuất File Word (`.docx`) & Excel (`.xlsx`) Offline

Chuyển trực tiếp hồ sơ BRD, SRS, Stakeholder Register, Field Mapping hoặc RTM từ Markdown sang file Word `.docx` và Excel `.xlsx` nhiều sheet chuẩn OpenXML (0 thư viện ngoài):

```bash
python3 scripts/export_office.py --docx examples/dat-lich-phong-kham/ -o ./out/phong-kham.docx
python3 scripts/export_office.py --xlsx examples/dat-lich-phong-kham/ -o ./out/phong-kham-tables.xlsx
```

---

## Hồ sơ Mẫu Đã Kiểm chứng End-to-End (VI & EN)

- **Showcase Tiếng Việt (Y tế) — [`examples/dat-lich-phong-kham/`](examples/dat-lich-phong-kham/):** Trọn bộ 8 tài liệu đã kiểm định (`brd.md`, `use-cases.md`, `erd.puml`, `lifecycle.puml`, `uat-cases.md`, `strategy-analysis.md`, `business-case.md`, `solution-evaluation.md`).
- **Showcase Tiếng Anh (Ngân hàng số eKYC) — [`examples/ekyc-onboarding/`](examples/ekyc-onboarding/):** Trọn bộ 11 tài liệu đã kiểm định (`brd.md`, `srs.md`, `use-cases.md`, `uat-cases.md`, `lifecycle.puml`, `erd.puml`, `api-sequence.puml`, `process.drawio`, `strategy-analysis.md`, `business-case.md`, `solution-evaluation.md`).
- **Showcase Tiếng Trung (E-Commerce) — [`examples/zh-ecommerce-order/`](examples/zh-ecommerce-order/):** 5 tài liệu đã kiểm định.
- **Showcase Tiếng Nhật (B2B SaaS) — [`examples/ja-expense-approval/`](examples/ja-expense-approval/):** 5 tài liệu đã kiểm định.

---

## Kiểm thử & CI

Chạy trọn bộ kiểm chứng tại thư mục gốc repository:

```bash
python3 scripts/validate_skills.py
python3 scripts/validate_data.py
python3 scripts/validate_triggers.py
python3 scripts/validate_state_puml.py examples/ekyc-onboarding/lifecycle.puml
python3 scripts/validate_erd_puml.py examples/ekyc-onboarding/erd.puml
python3 scripts/validate_sequence_puml.py examples/ekyc-onboarding/api-sequence.puml
python3 scripts/validate_drawio_xml.py examples/ekyc-onboarding/process.drawio
python3 scripts/audit_spec_traceability.py examples/ekyc-onboarding/ --require-tc
python3 -m unittest discover -s tests -v
```

GitHub Actions tự động chạy toàn bộ kiểm tra chuẩn 5 thành phần, dữ liệu CSV, hồ sơ mẫu và unit tests trên mỗi `push` và `pull_request` qua [`.github/workflows/skills-checks.yml`](.github/workflows/skills-checks.yml).

---

## Giấy phép

MIT License — xem chi tiết tại [LICENSE](LICENSE).
