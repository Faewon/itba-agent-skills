# 变更请求与六层影响评估书（`CR-01`）

- **变更编号：** `CR-01`
- **关联基线：** `BRD v1.0 / SRS v1.0`
- **发起人：** `<姓名与部门>` ｜ **提交日期：** `<YYYY-MM-DD>`

---

## 1. 变更前后对比（Before vs. After）
- **变更前（当前基线 / Before）：** `BR-01` 仅支持单一证件类型与单级人工审批。
- **变更后（拟定变更 / After）：** 新增支持高额申请双级四眼审批，并扩展证件类型枚举。

---

## 2. 六层业务与技术影响评估（6-Layer Impact Assessment）

| 评估层级 | 影响领域 | 具体影响分析与变更点 | 影响等级 |
| :-: | :--- | :--- | :---: |
| `Layer 1` | 业务规则与合规（`BR-xx`） | 修订 `BR-01` 与 `BR-02` 合规阈值与复核规则 | 高 |
| `Layer 2` | BRD / SRS 范围（`FR-xx`） | 更新 `FR-03` 与 `SYS-02` 审批流条件分支 | 中 |
| `Layer 3` | 前端界面与 RBAC 权限（`SCR-xx`） | 更新 `SCR-01` 证件下拉选项并新增复核角色权限项 | 中 |
| `Layer 4` | 数据库 ERD 与数据迁移 | `customer` 表新增 `id_type` 列并执行存量默认值回填（Backfill） | 高 |
| `Layer 5` | API 接口与外部合作伙伴 | 升级 `API-01` 请求参数并与外部 OCR 伙伴联调新枚举 | 高 |
| `Layer 6` | UAT 回归、工作量与进度 | 新增 5 条 `TC-xx` 回归用例；总评估工作量 `6 person-days`，上线顺延 3 天 | 高 |

---

## 3. 受影响交付物版本升级清单（Affected Artifact Version Bump）
- `BRD`: `v1.0 -> v1.1`
- `SRS`: `v1.0 -> v1.1`
- `ERD & API Spec`: `v1.0 -> v1.1`
- `UAT Test Suite`: `v1.0 -> v1.1`

---

## 4. 变更控制委员会（CCB）决议
- **审批决议：** `[ ] 批准（Approve）` / `[x] 延期下期（Defer）` / `[ ] 驳回（Reject）`
- **签批人：** `<Sponsor / PM / Tech Lead>` ｜ **决议日期：** `<YYYY-MM-DD>`
