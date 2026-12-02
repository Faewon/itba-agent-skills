# 参考规范：ITBA 16 条分级规格审计准则（`REV-01..REV-16`）

| 编号 | 级别 | 审计检查要点 |
| :-: | :---: | :--- |
| `REV-01` | Critical | 是否存在未关闭的 `[待确认]` / `[TO BE CONFIRMED]` 基线占位符 |
| `REV-02` | Critical | 端到端 RTM 可追溯性：每个 `FR-xx` 是否映射到下游 `SYS`/`UC`/`US` 与 `TC-xx` |
| `REV-03` | Critical | 安全与隐私红线：是否存在外部聊天代收证件照、明文 PII 或缺失审计日志 |
| `REV-04` | Critical | 职责分离（SoD）：运营后台是否落实经办-复核（4-Eyes）隔离 |
| `REV-05` | Critical | 金融精度与幂等：金额是否用 `DECIMAL`（禁 `FLOAT`），写接口是否强制 `Idempotency-Key` |
| `REV-06` | Major | BRD MoSCoW 纪律：`Must` 类 `FR-xx` 是否控制在 `<= 70%` |
| `REV-07` | Major | NFR 量化：性能、并发、SLA、`RTO/RPO` 均须带可测试数值 |
| `REV-08` | Major | 客户端 App 与运营后台 Ops Portal 是否清晰分离 |
| `REV-09` | Major | 干系人登记册策略负责人是否仅限交付团队（PM/BA/Tech Lead） |
| `REV-10` | Major | 状态机图是否无死胡同状态且覆盖异常/过期/取消终态 |
| `REV-11` | Major | 用例图是否杜绝 `<<include>> 登录`，且规格区分触发条件与前置条件 |
| `REV-12` | Major | 页面规格是否完整覆盖 5 大 UI 状态及按钮防抖防重 |
| `REV-13` | Major | API 集成是否明确超时降级为 `PENDING_RECONCILIATION` 与 Webhook HMAC 验签 |
| `REV-14` | Major | 批处理 `CRON-xx` 是否具备调度表达式、分布式锁、重试与 DLQ 告警 |
| `REV-15` | Major | 数据迁移是否强制 `COUNT` + `0.00` 财务 `SUM` 双核与限时回滚 |
| `REV-16` | Minor | 术语一致性、标准化错误码/驳回码及文档版本历史完整 |
