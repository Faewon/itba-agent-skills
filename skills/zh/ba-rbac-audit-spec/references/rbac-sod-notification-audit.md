# 参考规范：RBAC/ABAC、四眼职责分离（SoD）与 WORM 审计规范

1. **职责分离（Segregation of Duties — 4-Eyes）：** 在资金调拨、开户终审、黑名单解冻、费率修改等高危资源上，必须拆分为 **经办（Maker：创建/初审）** 与 **复核（Checker：审批/放行）** 两个互斥角色，且服务端校验 `checker_id != maker_id`。
2. **ABAC 数据范围隔离：** 除了功能权限，还需声明数据可见域（如仅限本网点 `branch_id` 或本租户 `tenant_id`）。
3. **多渠道通知与降级（Fallback）：** 为每条 `EVT-xx` 明确主渠道、触发时机、备用降级渠道（如 Push 失败 60 秒后转 SMS）及脱敏模板。
4. **WORM 不可篡改审计日志：** 审计表仅允许 `INSERT` 禁止 `UPDATE/DELETE`，对身份证号/手机号/卡号执行掩码脱敏，按监管要求保存 `>= 5 年`。
