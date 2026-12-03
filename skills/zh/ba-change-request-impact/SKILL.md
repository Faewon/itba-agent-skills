---
name: ba-change-request-impact
description: >-
  编写基线签收后的正式变更请求书（CR-xx），包含变更前（As-Specified）与变更后（Proposed）
  精准差异对比、6 层业务与技术影响评估（业务合规规则、BRD/SRS 范围、UI 与 RBAC、数据库 ERD
  与迁移、API 与外部伙伴、UAT 回归与工作量排期）、受影响交付物版本升级清单以及变更控制委员会
  （CCB）审批决议，经 scripts/validate_cr_impact.py 校验。适用于"变更请求"、"CR 影响评估"、
  "需求变更分析"、"基线后变更"、"change request"、"impact analysis"。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: change-governance
  sdlc_phase: phase-7-change-governance
---

# 变更请求（CR-xx）与六层全栈影响评估专家

## 定位与适用场景
当项目已签收 `v1.0` 基线后业务方提出新增或修改需求时，坚决杜绝口头“顺手改一下”，通过规范的 **变更请求书（`CR-xx`）** 系统穿透评估 **6 大业务与技术影响层**，量化工作量与延期代价，并提交变更控制委员会（CCB）做出书面批准、延期或驳回裁决。

### 配套资产包（5 组件结构）
- **变更请求模板：** [templates/change-request-template.md](./templates/change-request-template.md)
- **6 层影响评估法则：** [references/cr-6-layer-impact-rules.md](./references/cr-6-layer-impact-rules.md)
- **实战范例（eKYC 变更请求）：** [references/worked-example-ekyc-cr.md](./references/worked-example-ekyc-cr.md)
- **6 层评估静态配置：** [assets/cr-impact-layers-config.json](./assets/cr-impact-layers-config.json)
- **确定性校验脚本：** [scripts/validate_cr_impact.py](./scripts/validate_cr_impact.py)

### 不适用场景（负向路由）
- **不要用于** 首次起草项目范围或 `v1.0` 初版 BRD → 请调用 `ba-stakeholder-scope` / `ba-brd-writer`。

## 执行工作流

1. **明确变更基线对比（变更前 vs. 变更后）：**
   - 分配唯一 `CR-xx` 编号，清晰列出 **变更前当前基线（Before / As-Specified）** 与 **变更后拟定方案（After / Proposed）** 及商业驱动理由。

2. **执行 6 层全栈影响评估（缺一不可）：**
   - 依据 [references/cr-6-layer-impact-rules.md](./references/cr-6-layer-impact-rules.md) 与 [assets/cr-impact-layers-config.json](./assets/cr-impact-layers-config.json) 逐层扫描（即使无影响也必须显式写明“经评估无影响”）：
     - **Layer 1：** 业务规则与合规政策（`BR-xx`）
     - **Layer 2：** BRD / SRS 范围与功能需求（`FR-xx` / `SYS-xx`）
     - **Layer 3：** 前端 UI 画面与 RBAC 权限（`SCR-xx` / SoD）
     - **Layer 4：** 数据库 ERD 与历史数据迁移/回填（Backfill）
     - **Layer 5：** REST API、Webhook 与外部合作伙伴联调
     - **Layer 6：** QA/UAT 回归测试范围（`TC-xx`）、人天工作量（Man-days）与上线进度影响

3. **列出受影响文档版本升级清单与 CCB 审批决议：**
   - 明确各受影响基线文档版本升级（如 `BRD v1.0 -> v1.1`），并给出 **CCB 决议栏（批准 Approve / 延期至下期 Defer / 驳回 Reject）**。参考 [references/worked-example-ekyc-cr.md](./references/worked-example-ekyc-cr.md)。

4. **确定性脚本校验闭环：**
   ```bash
   python3 ./scripts/validate_cr_impact.py <path/to/cr-01.md>
   ```
   确认 `CR-xx`、变更前后对比、全部 6 层评估、版本升级清单及 CCB 决议全部齐全，退出码为 `0`。

## Anti-Patterns 与业务红线
- **严禁跳过数据库迁移、外部伙伴或 UAT 回归影响评估：** 看似简单的界面改动往往牵连字段加列、存量回填与外部契约升级。
- **严禁未获 CCB 书面批准就擅自篡改已签收基线文档。**
- **严禁省略受影响文档的版本号升级映射（`v1.0 -> v1.1`）。**

## 预期交付物
1. 经 [scripts/validate_cr_impact.py](./scripts/validate_cr_impact.py) 验证通过的正式变更请求与六层影响评估书。
2. **下游衔接建议：** 若 CCB 批准，按版本清单同步更新受影响文档并重新运行 `ba-spec-reviewer`。
