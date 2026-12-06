<div align="center">

<img src="assets/banner.png" alt="ITBA Agent Skills Banner" width="100%"/>

# ITBA Agent Skills

**面向 IT 业务分析师（ITBA）与系统分析师（SA）的 31 项 BABOK® v3 + 现代企业四语（EN / VI / 简体中文 / 日本語 — 124 个包）5 组件 Agent Skills 套件、本地 MCP Server、离线知识引擎与 Jira/RTM/HTML/Word/Excel 导出器**

*将原始业务简报高效转化为战略与商业论证、双向可追溯 BRD、ISO/IEC/IEEE 29148 SRS、BPMN 2.0 Draw.io XML、3NF 鸦爪 ERD、OpenAPI 与时序图契约、离线可交互 HTML 线框原型、RBAC/四眼职责分离矩阵、生产安全对账 SQL、UAT 套件、上线后解决方案评估及 Word/Excel 交付包，无缝支持 6 大 AI 编码平台。*

<br/>

<p align="center">
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/Standard-agentskills.io%20(5--Component)-0284C7.svg?style=for-the-badge" alt="agentskills.io Standard"/></a>
  <a href="#技能目录31-项技能--4-语种--124-个独立包"><img src="https://img.shields.io/badge/Skills-31%20x%204%20Langs%20(124%20Packages)-059669.svg?style=for-the-badge" alt="31 Multilingual Skills"/></a>
  <a href="#离线知识引擎与蓝图预览"><img src="https://img.shields.io/badge/BABOK_v3_KB-286%20Rules%20(16%20Domains)-111827.svg?style=for-the-badge" alt="286 Structured Rules"/></a>
  <a href="mcp/README.md"><img src="https://img.shields.io/badge/MCP_Server-8%20Tools%20%2B%204%20Prompts-7C3AED.svg?style=for-the-badge" alt="Local MCP Server"/></a>
  <a href="https://faewon.github.io/itba-agent-skills/"><img src="https://img.shields.io/badge/Live_Catalog-GitHub%20Pages-0284C7.svg?style=for-the-badge" alt="Live Interactive Catalog"/></a>
  <a href=".github/workflows/skills-checks.yml"><img src="https://img.shields.io/badge/CI-GitHub%20Actions-475569.svg?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions CI"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-059669.svg?style=for-the-badge" alt="MIT License"/></a>
</p>

[![M8ven Score](https://m8ven.ai/badge/mcp/faewon-itba-agent-skills-xvtq4g?v=e6888d72f7dfed66630088f2d1f6d03d)](https://m8ven.ai/mcp/faewon-itba-agent-skills-xvtq4g?s=readme)

**语言版本：** [English](README.md) | [Tiếng Việt](README.vi.md) | **简体中文** | [日本語](README.ja.md)

[蓝图预览](#离线知识引擎与蓝图预览) •
[5 组件架构](#标准-5-组件独立技能包结构) •
[技能目录 (31)](#技能目录31-项技能--4-语种--124-个独立包) •
[BABOK v3 矩阵](docs/en/BABOK-V3-COVERAGE-MATRIX.md) •
[Word / Excel 导出](#离线导出-word-docx-与-excel-xlsx) •
[多平台安装](#多平台一键安装) •
[校验与 CI](#自动化校验与-ci) •
[方法论](docs/zh/METHODOLOGY.md) •
[更新日志](CHANGELOG.md)

</div>

---

> [!IMPORTANT]
> **为什么需要 ITBA AGENT SKILLS？**
>
> 零散的对话提示词在真实企业级 ITBA 与系统分析工作中极易失控：每次新对话 AI 都会遗忘 10 列干系人登记册、把未拍板的提议混入已确认决策、写出无法测试的空泛 NFR（如“系统快速、安全”）、用 `FLOAT` 存金额导致精度丢失、给同一人同时授予创建与审批权限（违反四眼原则），或自行编造政策阈值而非显式标注 `[待确认]`。
>
> **ITBA Agent Skills v1.1** 封装了 **31 项 BABOK® v3 + 现代企业级独立 5 组件技能**（100% 同步 **English / Tiếng Việt / 简体中文 / 日本語** 四语版本 — 共 **124 个可移植技能包**）、**9 张结构化 CSV 知识库（16 大行业与完整 BABOK® v3 共 286 条验证规则）**、**统一离线 CLI（`scripts/itba.py`）**、**8 工具 + 4 工作流提示词本地 MCP Server**、**0–100 分规格质量评分卡（`score_spec_suite.py`）**，以及零依赖 **Word/Excel/Jira/ADO/Linear/GitHub/Confluence/Notion/RTM/HTML Portal 导出器**。

---

## 标准 5 组件独立技能包结构

`skills/zh/<skill-name>/`（以及 `en/`、`vi/`、`ja/`）中的每一个技能都严格遵循完整 5 组件封装规范，安装到任意平台后均可独立运行：

```text
<skill-name>/
├── SKILL.md            # 必备：YAML 元数据 + 负向路由 + 工作流 + Anti-Patterns 红线（<= 500 行）
├── scripts/            # 可执行 Python 3 标准库校验器（零外部依赖，支持 --help 与 0/1 退出码）
├── references/         # 单层深度参考文档、工程准则、审计细则与行业实战范例
├── assets/             # 静态 JSON Schema、正则/样式预设与领域配置表
└── templates/          # 规范化交付物输出模板（.md, .drawio, .puml, .yaml, .sql, .html）
```

---

## 离线知识引擎与蓝图预览

单条命令离线生成行业级 **ITBA Master Blueprint**（无需任何 API Key，纯 Python 标准库）：

```bash
python3 scripts/ba_blueprint.py "online eKYC banking onboarding" --project "Digital Bank eKYC" --perspective it --persist ./ba-spec
```

支持中/日/英/越跨语种分词的离线 BM25 知识检索：

```bash
python3 scripts/search.py "online eKYC banking" --domain domains --top 2
python3 scripts/search.py "decimal erd float money" --domain anti-patterns --top 3
python3 scripts/search.py "maker checker sod" --domain glossary --top 3
```

---

## 技能目录（31 项技能 × 4 语种 = 124 个独立包）

四套语言目录（`skills/zh/`、`skills/en/`、`skills/vi/`、`skills/ja/`）完整覆盖 BABOK® v3（30 任务、50 技术、29 能力、5 视角 — 详见 [BABOK-V3-COVERAGE-MATRIX.md](docs/en/BABOK-V3-COVERAGE-MATRIX.md)）及 4 项现代企业 ITBA 技能，并由 CI 强制锁定 **100% 5 组件结构对等**：

| SDLC 阶段 | 技能名称 | 核心交付物与内控红线 | 内置校验脚本（`scripts/`） | 中文 | EN | VI | 日本語 |
| :---: | :--- | :--- | :--- | :-: | :-: | :-: | :-: |
| **0. 总控编排** | **`ba-project-orchestrator`** | 端到端 6 关卡协调官，选择新建/迁移/变更轨道并维护 `ba-spec/MASTER.md` | `validate_master_tracker.py` | [ZH](skills/zh/ba-project-orchestrator/SKILL.md) | [EN](skills/en/ba-project-orchestrator/SKILL.md) | [VI](skills/vi/ba-project-orchestrator/SKILL.md) | [JA](skills/ja/ba-project-orchestrator/SKILL.md) |
| **1. 启动调研** | **`ba-stakeholder-scope`** | 权力-利益四象限矩阵、10 列干系人登记册（策略负责人仅限交付团队）、双端范围拆分 | `validate_stakeholder_register.py` | [ZH](skills/zh/ba-stakeholder-scope/SKILL.md) | [EN](skills/en/ba-stakeholder-scope/SKILL.md) | [VI](skills/vi/ba-stakeholder-scope/SKILL.md) | [JA](skills/ja/ba-stakeholder-scope/SKILL.md) |
| **1. 启动调研** | **`ba-elicitation-plan`** | BABOK 会前调研计划、资料缺口记录、按角色分组开放式问题库（`Q-xx`） | `validate_elicitation_plan.py` | [ZH](skills/zh/ba-elicitation-plan/SKILL.md) | [EN](skills/en/ba-elicitation-plan/SKILL.md) | [VI](skills/vi/ba-elicitation-plan/SKILL.md) | [JA](skills/ja/ba-elicitation-plan/SKILL.md) |
| **1. 启动调研** | **`ba-meeting-minutes`** | 可审计会议纪要：分离 `DEC-xx` / `OQ-xx`、具名负责人+精确日期行动项与确认邮件 | `validate_mom.py` | [ZH](skills/zh/ba-meeting-minutes/SKILL.md) | [EN](skills/en/ba-meeting-minutes/SKILL.md) | [VI](skills/vi/ba-meeting-minutes/SKILL.md) | [JA](skills/ja/ba-meeting-minutes/SKILL.md) |
| **2. 业务分析** | **`ba-gap-ooa`** | 5 维度 As-Is/To-Be 差距分析 + 5 步 OOA（严分外部参与者与领域对象） | `validate_gap_ooa.py` | [ZH](skills/zh/ba-gap-ooa/SKILL.md) | [EN](skills/en/ba-gap-ooa/SKILL.md) | [VI](skills/vi/ba-gap-ooa/SKILL.md) | [JA](skills/ja/ba-gap-ooa/SKILL.md) |
| **2. 业务分析** | **`ba-bpmn-architect`** | BPMN 2.0 泳道图（白盒池/黑盒池、顺序流/消息流）→ 可编辑 `.drawio` XML | `validate_drawio_xml.py` | [ZH](skills/zh/ba-bpmn-architect/SKILL.md) | [EN](skills/en/ba-bpmn-architect/SKILL.md) | [VI](skills/vi/ba-bpmn-architect/SKILL.md) | [JA](skills/ja/ba-bpmn-architect/SKILL.md) |
| **2. 业务分析** | **`ba-brd-writer`** | 可追溯 BRD（`OBJ/BR/FR/NFR`）、MoSCoW `Must <= 70%`、量化 NFR 与安全驳回门禁 | `validate_brd.py` | [ZH](skills/zh/ba-brd-writer/SKILL.md) | [EN](skills/en/ba-brd-writer/SKILL.md) | [VI](skills/vi/ba-brd-writer/SKILL.md) | [JA](skills/ja/ba-brd-writer/SKILL.md) |
| **3. 功能规格** | **`ba-srs-writer`** | ISO/IEC/IEEE 29148 SRS/FSD（`SYS-xx`）、决策表、批处理 `CRON-xx` 与量化 `RTO/RPO` | `validate_srs_doc.py` | [ZH](skills/zh/ba-srs-writer/SKILL.md) | [EN](skills/en/ba-srs-writer/SKILL.md) | [VI](skills/vi/ba-srs-writer/SKILL.md) | [JA](skills/ja/ba-srs-writer/SKILL.md) |
| **3. 功能规格** | **`ba-usecase-spec`** | PlantUML 用例图（禁 `<<include>> 登录`）+ 13 要素用例规格（`UC-xx`） | `validate_usecase_spec.py` | [ZH](skills/zh/ba-usecase-spec/SKILL.md) | [EN](skills/en/ba-usecase-spec/SKILL.md) | [VI](skills/vi/ba-usecase-spec/SKILL.md) | [JA](skills/ja/ba-usecase-spec/SKILL.md) |
| **3. 功能规格** | **`ba-uml-state-activity`** | PlantUML 状态机图与泳道活动图 + 有向图死胡同/不可达状态审计 | `validate_state_puml.py` | [ZH](skills/zh/ba-uml-state-activity/SKILL.md) | [EN](skills/en/ba-uml-state-activity/SKILL.md) | [VI](skills/vi/ba-uml-state-activity/SKILL.md) | [JA](skills/ja/ba-uml-state-activity/SKILL.md) |
| **3. 功能规格** | **`ba-user-story`** | 敏捷用户故事（`US-xx`）、可测试 BDD 验收标准与 INVEST 垂直切片 | `validate_user_stories.py` | [ZH](skills/zh/ba-user-story/SKILL.md) | [EN](skills/en/ba-user-story/SKILL.md) | [VI](skills/vi/ba-user-story/SKILL.md) | [JA](skills/ja/ba-user-story/SKILL.md) |
| **4. 系统设计** | **`ba-screen-ui-spec`** | 页面规格（`SCR-xx`）、5 种强制 UI 状态、字段校验矩阵与防抖绑定 | `validate_screen_spec.py` | [ZH](skills/zh/ba-screen-ui-spec/SKILL.md) | [EN](skills/en/ba-screen-ui-spec/SKILL.md) | [VI](skills/vi/ba-screen-ui-spec/SKILL.md) | [JA](skills/ja/ba-screen-ui-spec/SKILL.md) |
| **4. 系统设计** | **`ba-wireframe-prototype`** | 单文件零外链低保真可交互 HTML 线框原型（实时 5 状态切换器） | `validate_wireframe_html.py` | [ZH](skills/zh/ba-wireframe-prototype/SKILL.md) | [EN](skills/en/ba-wireframe-prototype/SKILL.md) | [VI](skills/vi/ba-wireframe-prototype/SKILL.md) | [JA](skills/ja/ba-wireframe-prototype/SKILL.md) |
| **4. 系统设计** | **`ba-rbac-audit-spec`** | RBAC/ABAC 权限矩阵、四眼职责分离（SoD）、多渠道通知（`EVT-xx`）与 WORM 审计日志 | `validate_rbac_matrix.py` | [ZH](skills/zh/ba-rbac-audit-spec/SKILL.md) | [EN](skills/en/ba-rbac-audit-spec/SKILL.md) | [VI](skills/vi/ba-rbac-audit-spec/SKILL.md) | [JA](skills/ja/ba-rbac-audit-spec/SKILL.md) |
| **4. 系统设计** | **`ba-erd-data-model`** | PlantUML 3NF 鸦爪 ERD + 数据字典（`DECIMAL(19,4)` 精确金额、PII 加密、逻辑删除） | `validate_erd_puml.py` | [ZH](skills/zh/ba-erd-data-model/SKILL.md) | [EN](skills/en/ba-erd-data-model/SKILL.md) | [VI](skills/vi/ba-erd-data-model/SKILL.md) | [JA](skills/ja/ba-erd-data-model/SKILL.md) |
| **4. 系统设计** | **`ba-api-integration-spec`** | REST/Webhook 契约（`API-xx`）、OpenAPI 3.1、字段映射、幂等防重与 PlantUML 时序图 | `validate_sequence_puml.py` | [ZH](skills/zh/ba-api-integration-spec/SKILL.md) | [EN](skills/en/ba-api-integration-spec/SKILL.md) | [VI](skills/vi/ba-api-integration-spec/SKILL.md) | [JA](skills/ja/ba-api-integration-spec/SKILL.md) |
| **5. 数据割接** | **`ba-sql-analytics-report`** | 生产安全诊断/对账 SQL + BI 报表与 KPI 口径字典（`RPT-xx`、`T+0/T+1` 截点与时区） | `validate_sql_and_report.py` | [ZH](skills/zh/ba-sql-analytics-report/SKILL.md) | [EN](skills/en/ba-sql-analytics-report/SKILL.md) | [VI](skills/vi/ba-sql-analytics-report/SKILL.md) | [JA](skills/ja/ba-sql-analytics-report/SKILL.md) |
| **5. 数据割接** | **`ba-data-migration-cutover`** | 源到目标数据迁移映射（DMS）、清洗隔离、`0.00` 财务零差额对账与限时回滚手册 | `validate_migration_plan.py` | [ZH](skills/zh/ba-data-migration-cutover/SKILL.md) | [EN](skills/en/ba-data-migration-cutover/SKILL.md) | [VI](skills/vi/ba-data-migration-cutover/SKILL.md) | [JA](skills/ja/ba-data-migration-cutover/SKILL.md) |
| **6. 质量审计** | **`ba-spec-reviewer`** | 16 条分级审校准则（`REV-01..16`）、跨文档 RTM 追溯扫描与 `PASS/FAIL` 放行裁决 | `audit_spec_traceability.py` | [ZH](skills/zh/ba-spec-reviewer/SKILL.md) | [EN](skills/en/ba-spec-reviewer/SKILL.md) | [VI](skills/vi/ba-spec-reviewer/SKILL.md) | [JA](skills/ja/ba-spec-reviewer/SKILL.md) |
| **6. 质量审计** | **`ba-uat-test-suite`** | UAT 测试计划、6 大类测试用例（`TC-xx` 含 BVA/权限/幂等）、100% RTM 与验收签字 | `validate_uat_coverage.py` | [ZH](skills/zh/ba-uat-test-suite/SKILL.md) | [EN](skills/en/ba-uat-test-suite/SKILL.md) | [VI](skills/vi/ba-uat-test-suite/SKILL.md) | [JA](skills/ja/ba-uat-test-suite/SKILL.md) |
| **7. 变更治理** | **`ba-change-request-impact`** | 基线后变更请求（`CR-xx`）前后对比 + 6 层影响评估、版本升级与 CCB 审批决议 | `validate_cr_impact.py` | [ZH](skills/zh/ba-change-request-impact/SKILL.md) | [EN](skills/en/ba-change-request-impact/SKILL.md) | [VI](skills/vi/ba-change-request-impact/SKILL.md) | [JA](skills/ja/ba-change-request-impact/SKILL.md) |
| **0. BABOK 规划** | **`ba-planning-governance`** | BABOK 第 3 章 & 7.4：预测/适应型 BA 方法、治理审批、需求复用库、BA KPI 与架构视图 | `validate_ba_plan.py` | [ZH](skills/zh/ba-planning-governance/SKILL.md) | [EN](skills/en/ba-planning-governance/SKILL.md) | [VI](skills/vi/ba-planning-governance/SKILL.md) | [JA](skills/ja/ba-planning-governance/SKILL.md) |
| **0. 战略分析** | **`ba-strategy-analysis`** | BABOK 第 2 & 6 章：BACCM 六概念、现状/未来态、BMC、SWOT、5 Whys、准备度与过渡需求 `TRN-xx` | `validate_strategy_analysis.py` | [ZH](skills/zh/ba-strategy-analysis/SKILL.md) | [EN](skills/en/ba-strategy-analysis/SKILL.md) | [VI](skills/vi/ba-strategy-analysis/SKILL.md) | [JA](skills/ja/ba-strategy-analysis/SKILL.md) |
| **0. 风险与 RAID** | **`ba-risk-analysis`** | BABOK 6.3 & 10.38：量化风险登记册（`RSK-xx` L×I）、风险容忍度、5 种应对策略与 `ASM/CON/DEP` | `validate_risk_register.py` | [ZH](skills/zh/ba-risk-analysis/SKILL.md) | [EN](skills/en/ba-risk-analysis/SKILL.md) | [VI](skills/vi/ba-risk-analysis/SKILL.md) | [JA](skills/ja/ba-risk-analysis/SKILL.md) |
| **2. 价值与 ROI** | **`ba-business-case-value`** | BABOK 7.5–7.6 & 10.20/10.49：自研/外购方案、ROI/NPV/IRR/回收期/TCO 与加权供应商 RFP 评分卡 | `validate_business_case.py` | [ZH](skills/zh/ba-business-case-value/SKILL.md) | [EN](skills/en/ba-business-case-value/SKILL.md) | [VI](skills/vi/ba-business-case-value/SKILL.md) | [JA](skills/ja/ba-business-case-value/SKILL.md) |
| **3. 规则与 DMN** | **`ba-decision-rules-model`** | BABOK 10.9/10.17/10.11/10.13：定义/行为型业务规则、DMN 决策表（命中策略）、概念模型与 DFD | `validate_decision_rules.py` | [ZH](skills/zh/ba-decision-rules-model/SKILL.md) | [EN](skills/en/ba-decision-rules-model/SKILL.md) | [VI](skills/vi/ba-decision-rules-model/SKILL.md) | [JA](skills/ja/ba-decision-rules-model/SKILL.md) |
| **8. 上线后评估** | **`ba-solution-evaluation`** | BABOK 第 8 章（全 5 任务）：四维平衡计分卡、`SLIM-xx` 与 `ELIM-xx`、沉没成本纪律与价值提升建议 | `validate_solution_eval.py` | [ZH](skills/zh/ba-solution-evaluation/SKILL.md) | [EN](skills/en/ba-solution-evaluation/SKILL.md) | [VI](skills/vi/ba-solution-evaluation/SKILL.md) | [JA](skills/ja/ba-solution-evaluation/SKILL.md) |
| **4. AI / LLM** | **`ba-ai-agent-requirements`** | AI/LLM/RAG 与智能体需求（`AI-xx`）、黄金评测集、幻觉/延迟/Token 成本 SLO、防注入护栏与 HITL | `validate_ai_agent_spec.py` | [ZH](skills/zh/ba-ai-agent-requirements/SKILL.md) | [EN](skills/en/ba-ai-agent-requirements/SKILL.md) | [VI](skills/vi/ba-ai-agent-requirements/SKILL.md) | [JA](skills/ja/ba-ai-agent-requirements/SKILL.md) |
| **4. 隐私与 DPIA** | **`ba-compliance-privacy-spec`** | 个人数据清单（`PII-xx`）、PIPL/GDPR/PDPA/第 13 号法令合法性基础与同意、保留/DSAR 删除与 DPIA | `validate_privacy_compliance.py` | [ZH](skills/zh/ba-compliance-privacy-spec/SKILL.md) | [EN](skills/en/ba-compliance-privacy-spec/SKILL.md) | [VI](skills/vi/ba-compliance-privacy-spec/SKILL.md) | [JA](skills/ja/ba-compliance-privacy-spec/SKILL.md) |
| **4. 异步事件** | **`ba-event-architecture-spec`** | 事件驱动架构（`DE-xx`）、Kafka/PubSub 分区键、AsyncAPI 信封、Outbox 幂等、DLQ 回放与最终一致性 UX | `validate_event_spec.py` | [ZH](skills/zh/ba-event-architecture-spec/SKILL.md) | [EN](skills/en/ba-event-architecture-spec/SKILL.md) | [VI](skills/vi/ba-event-architecture-spec/SKILL.md) | [JA](skills/ja/ba-event-architecture-spec/SKILL.md) |
| **7. 上线就绪** | **`ba-release-readiness-training`** | 运维就绪评审（`ORR-xx`）、灰度/特性开关 Kill-Switch、分角色 SOP 与培训、护航 L1/L2/L3 SLA | `validate_release_readiness.py` | [ZH](skills/zh/ba-release-readiness-training/SKILL.md) | [EN](skills/en/ba-release-readiness-training/SKILL.md) | [VI](skills/vi/ba-release-readiness-training/SKILL.md) | [JA](skills/ja/ba-release-readiness-training/SKILL.md) |

---

## 多平台一键安装

```bash
git clone https://github.com/Faewon/itba-agent-skills.git
cd itba-agent-skills

# macOS / Linux：全局安装全部 27 项简体中文 5 组件技能（Antigravity / Claude / Cursor / Copilot / Codex / Windsurf）
./scripts/install.sh --lang zh --target antigravity --global

# 按需安装指定技能到项目工作区
./scripts/install.sh --lang zh --target claude --skill ba-brd-writer,ba-erd-data-model --workspace /path/to/project

# Windows PowerShell 安装
.\scripts\install.ps1 -Lang zh -Target cursor -Global
```

---

## 离线导出 Word (`.docx`) 与 Excel (`.xlsx`)

```bash
python3 scripts/export_office.py --docx examples/ekyc-onboarding/ -o ./out/ekyc-spec.docx
python3 scripts/export_office.py --xlsx examples/ekyc-onboarding/ -o ./out/ekyc-tables.xlsx
```

---

## 自动化校验与 CI

```bash
python3 scripts/validate_skills.py
python3 scripts/validate_data.py
python3 scripts/validate_triggers.py
python3 -m unittest discover -s tests -v
```

---

## 开源协议

MIT License — 详见 [LICENSE](LICENSE)。
