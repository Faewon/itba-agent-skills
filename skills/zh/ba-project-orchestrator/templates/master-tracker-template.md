# ITBA 项目总控追踪台账（`ba-spec/MASTER.md`）

- **项目名称：** `<项目名称>`
- **所选轨道（Selected Track）：** `Track A — 新产品/新功能建设`（`Track A / Track B / Track C`）
- **总体状态（Overall Status）：** `IN_PROGRESS`（`IN_PROGRESS | READY_FOR_DEV | SIGN_OFF | BLOCKED`）
- **目标上线日期：** `<YYYY-MM-DD>`（`[待确认]`）

---

## 1. 六大关卡交付物与校验登记表

| 关卡 | 交付物路径 | 专业技能 | 状态 | 校验结果 |
| :-: | :--- | :--- | :---: | :---: |
| `Gate 1` | `01-stakeholder-scope.md` | `ba-stakeholder-scope` | `PENDING` | `—` |
| `Gate 2` | `02-brd.md` | `ba-brd-writer` | `PENDING` | `—` |
| `Gate 3` | `03-srs.md` & `use-cases.md` | `ba-srs-writer`, `ba-usecase-spec` | `PENDING` | `—` |
| `Gate 4` | `erd.puml`, `api-sequence.puml`, `wireframe.html` | `ba-erd-data-model`, `ba-api-integration-spec`, `ba-wireframe-prototype` | `PENDING` | `—` |
| `Gate 5` | `sql-reports.md` / `migration-plan.md` | `ba-sql-analytics-report`, `ba-data-migration-cutover` | `N/A` | `—` |
| `Gate 6` | `spec-audit.md` & `uat-cases.md` | `ba-spec-reviewer`, `ba-uat-test-suite` | `PENDING` | `—` |

---

## 2. 未决确认项与下一步动作
- **待确认问题（`OQ-xx`）：** 在状态变更为 `READY_FOR_DEV` 之前，必须全部关闭所有 `[待确认]` 条目。
- **下一步推荐技能：** 执行 `ba-stakeholder-scope` 以完成 `Gate 1` 准出。
