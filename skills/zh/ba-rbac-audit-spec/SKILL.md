---
name: ba-rbac-audit-spec
description: >-
  编写企业级访问控制与内控治理规格说明书，覆盖 RBAC/ABAC 权限矩阵（增删改查/审批/导出与
  租户/分行数据范围）、职责分离（SoD 四眼经办-复核原则）、多渠道消息通知矩阵（EVT-xx 涵盖
  App 推送、短信、邮件、站内信与备用降级渠道）以及含 PII 脱敏与 WORM 留存期限的不可篡改审计日志
  Schema。适用于"RBAC 权限矩阵"、"权限表"、"四眼复核"、"职责分离 SoD"、"消息通知矩阵"、
  "审计日志规范"、"RBAC matrix"、"Maker-Checker"。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: technical-design
  sdlc_phase: phase-4-technical-design
---

# RBAC/ABAC 权限治理、职责分离（SoD）与审计日志专家

## 定位与适用场景
在系统详细设计阶段（Phase 4）构建经得起信息安全与监管审计检验的治理蓝图：强制消除 **经办-复核同人越权（SoD 冲突）**，定义多渠道事件通知及降级策略（`EVT-xx`），并固化符合 WORM 不可篡改与 PII 脱敏标准的审计日志结构。

### 配套资产包（5 组件结构）
- **权限与审计规格模板：** [templates/rbac-notification-audit-template.md](./templates/rbac-notification-audit-template.md)
- **RBAC / SoD / 审计设计法则：** [references/rbac-sod-notification-audit.md](./references/rbac-sod-notification-audit.md)
- **实战范例（运营后台权限治理）：** [references/worked-example-ops-rbac.md](./references/worked-example-ops-rbac.md)
- **审计日志 JSON Schema：** [assets/audit-log-schema.json](./assets/audit-log-schema.json)
- **确定性校验脚本：** [scripts/validate_rbac_matrix.py](./scripts/validate_rbac_matrix.py)

### 不适用场景（负向路由）
- **不要用于** 数据库物理表结构 ERD 建模 → 请调用 `ba-erd-data-model`。
- **不要用于** 单个页面的按钮防抖与字段校验 → 请调用 `ba-screen-ui-spec`。

## 执行工作流

1. **构建 RBAC/ABAC 权限矩阵并落实四眼原则（SoD）：**
   - 明确每个角色（Role）在核心资源上的 **创建/发起（Maker）**、查看、编辑、**审批/授权（Checker）**、导出及数据范围（本人/本机构/全行）。
   - **刚性 SoD 红线：** 任何非系统定时任务的人类角色不得在同一敏感资源上同时拥有 `创建/发起` 与 `审批/授权` 权限（确因特殊场景需豁免时，须在同一行显式写明 `SOD_OVERRIDE: <合规理由>`）。

2. **设计多渠道事件通知矩阵（`EVT-01..`）：**
   - 为关键业务事件定义主发送渠道（Push / 站内信 / 邮件）与 **备用降级渠道（Fallback，例如 Push 超时 60 秒降级 SMS）**，严禁在通知正文暴露完整敏感 PII。

3. **固化不可篡改审计日志（Audit Trail）与留存策略：**
   - 对照 [assets/audit-log-schema.json](./assets/audit-log-schema.json) 与 [references/rbac-sod-notification-audit.md](./references/rbac-sod-notification-audit.md) 明确记录操作人、动作、前后快照（PII 脱敏掩码）、时间戳、IP/设备号、仅追加 WORM 存储及合规保留年限（如 `5 年`）。参考 [references/worked-example-ops-rbac.md](./references/worked-example-ops-rbac.md)。

4. **确定性脚本校验闭环：**
   ```bash
   python3 ./scripts/validate_rbac_matrix.py <path/to/rbac-audit.md>
   ```
   自动扫描是否存在经办-复核 SoD 冲突、通知备用渠道缺失或审计脱敏/WORM 缺失，退出码为 `0`。

## Anti-Patterns 与业务红线
- **严禁将“超级管理员”同时赋予创建业务单与审批业务单权限：** 业务审批必须与系统运维权限彻底隔离。
- **严禁通知机制缺乏备用降级渠道（Fallback）：** 强依赖单一 App Push 必导致关键状态通知丢失。
- **严禁审计日志明文落盘密码/完整证件号或允许业务管理员删除日志。**

## 预期交付物
1. 经 [scripts/validate_rbac_matrix.py](./scripts/validate_rbac_matrix.py) 验证通过的 RBAC/SoD、通知矩阵与审计日志规格书。
2. **下游衔接建议：** 进入 `ba-erd-data-model` 或 `ba-api-integration-spec` 落地权限拦截与审计写入。
