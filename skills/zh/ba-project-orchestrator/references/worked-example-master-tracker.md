# 实战范例：`ba-spec/MASTER.md` — 数字银行移动端 eKYC 开户项目

- **项目名称：** ABC 数字银行 — 移动端 eKYC 在线开户
- **所选轨道：** `Track A — 新产品/新功能建设`
- **总体状态：** `READY_FOR_DEV`
- **未决确认项（`[待确认]`）：** `0`

## 1. 六大关卡交付物与校验台账

| 关卡 | 交付物路径 | 专业技能 | 状态 | 校验结果 |
| :-: | :--- | :--- | :---: | :---: |
| `Gate 1` | `01-stakeholder-scope.md` | `ba-stakeholder-scope` | `DONE` | `PASS` |
| `Gate 2` | `02-brd.md` & `process.drawio` | `ba-brd-writer`, `ba-bpmn-architect` | `DONE` | `PASS` |
| `Gate 3` | `03-srs.md`, `use-cases.md`, `lifecycle.puml` | `ba-srs-writer`, `ba-usecase-spec`, `ba-uml-state-activity` | `DONE` | `PASS` |
| `Gate 4` | `screen-ui.md`, `wireframe.html`, `rbac.md`, `erd.puml`, `api-sequence.puml` | `ba-screen-ui-spec`, `ba-wireframe-prototype`, `ba-rbac-audit-spec`, `ba-erd-data-model`, `ba-api-integration-spec` | `DONE` | `PASS` |
| `Gate 5` | `reconciliation-report.md` | `ba-sql-analytics-report` | `DONE` | `PASS` |
| `Gate 6` | `spec-audit.md` & `uat-cases.md` | `ba-spec-reviewer`, `ba-uat-test-suite` | `DONE` | `PASS` |

## 2. 放行摘要
- 所有 `OBJ-01..03 → BR-01..04 → FR-01..08 → SYS-01..05 → SCR-01..04 → API-01..03 → TC-01..16` 链路双向可追溯。
- 已完成安全合规审校（禁止经办人员通过外部聊天软件代收身份证照片），具备移交研发与测试条件。
