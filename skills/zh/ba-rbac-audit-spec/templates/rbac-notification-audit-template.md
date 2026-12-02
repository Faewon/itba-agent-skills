# RBAC/ABAC 权限矩阵、多渠道通知与不可篡改审计规范

- **项目名称：** `<项目名称>`
- **版本：** `v1.0`

---

## 1. RBAC/ABAC 权限矩阵与四眼职责分离（SoD）

| 角色（Role） | 资源对象（Resource） | 创建/发起（Maker） | 查看 | 修改 | 审批/授权（Checker） | 导出 | 数据范围（ABAC） |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| 运营经办员（Ops Maker） | eKYC 审核工单 | 是 | 是 | 是 | 否 | 否 | 本机构（`branch_id`） |
| 运营复核主管（Ops Checker） | eKYC 审核工单 | 否 | 是 | 否 | 是 | 否 | 本机构（`branch_id`） |
| 合规审计员（Auditor） | 审计日志与工单 | 否 | 是 | 否 | 否 | 是（脱敏） | 全行只读 |
| 系统批处理（System Cron） | 超时工单过期 | 是 | 是 | 是 | 否 | 否 | 全域系统任务 |

> **四眼约束：** 除明确标注 `SOD_OVERRIDE:` 合规豁免外，任何人类角色不可同时拥有“创建/发起”与“审批/授权”权限。

---

## 2. 多渠道消息通知矩阵（Notification Matrix）

| 事件 ID | 业务触发时机 | 接收对象 | 主渠道 | 备用渠道（Fallback） | 模板内容要点（PII 脱敏） |
| :-: | :--- | :--- | :--- | :--- | :--- |
| `EVT-01` | 申请单审批通过 | 客户 | App Push + 站内信 | SMS（Push 60 秒未达降级） | “您的申请单尾号 ****1234 已通过审核” |
| `EVT-02` | 工单驳回需补件 | 客户 | App Push | SMS + 邮件 | 附标准化驳回原因文案与 App 加密补件深链 |

---

## 3. 不可篡改审计日志规范（Immutable Audit Trail）
- **存储特性：** 仅追加写入（WORM / append-only），数据库层面禁止 `UPDATE` 与 `DELETE`，合规保留期限 `5 年`。
- **PII 脱敏规则：** 日志快照中的身份证号、手机号与银行卡号强制执行脱敏掩码（masked），严禁记录明文密钥或 OTP。
- **核心字段：** `event_id`, `timestamp_utc`, `actor_id`, `actor_role`, `action`, `resource_id`, `before_snapshot_masked`, `after_snapshot_masked`, `source_ip`。
