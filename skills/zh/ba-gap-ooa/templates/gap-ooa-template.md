# 5 维度差距分析（GAP）与面向对象分析（OOA）报告

- **项目名称：** `<项目名称>`
- **版本：** `v1.0`

---

## 1. 五维度差距分析表（5-Dimension GAP Analysis）

| GAP 编号 | 维度 | 现状（As-Is） | 目标（To-Be） | 识别差距（Identified Gap） | 改进与落地方案 |
| :-: | :--- | :--- | :--- | :--- | :--- |
| `GAP-01` | 流程（Process） | 线下纸质提交与人工逐级传递 | 线上自助提交 + 异常工单四眼复核 | 缺少标准化异常分流与超时升级流 | 重构 BPMN 2.0 泳道流程并设定 SLA |
| `GAP-02` | 系统（System） | 无运营审核后台，仅靠 Excel 记录 | 上线带工单队列与驳回码的 Ops Portal | 缺少状态机管控与标准化审核界面 | 开发 Ops Portal 审核模块与字段校验 |
| `GAP-03` | 数据（Data） | 客户证件号与手机号存在多套重复记录 | 统一主键唯一约束与 PII 加密存储 | 历史数据存在空值与重复记录 | 制定数据清洗、去重与加密迁移策略 |
| `GAP-04` | 集成（Integration） | 人工导出文件批量上传外部机构 | 实时 REST API 对接并支持幂等防重 | 缺少超时重试、降级与对账机制 | 设计同步/异步 API 契约与幂等键 |
| `GAP-05` | 人员与运营（People & Operations） | 单人既录入又审批，无系统操作规范 | 强制经办-复核职责分离并完成全员培训 | 运营人员不熟悉四眼复核新流程 | 编写 SOP 手册并开展 UAT 前实操培训 |

---

## 2. 外部参与者区分（Actors）

| 参与者编号 | 参与者名称 | 类型 | 主要交互职责 |
| :-: | :--- | :---: | :--- |
| `ACT-01` | 个人客户 | 人类角色 | 在客户端提交业务申请、补充材料并查看状态 |
| `ACT-02` | 运营初审员（Maker） | 人类角色 | 核验异常工单材料并提交初审意见 |
| `ACT-03` | 运营复核主管（Checker） | 人类角色 | 对高风险工单执行四眼终审批准或驳回 |
| `ACT-04` | 外部 OCR / 核验服务 | 外部系统 | 提供证件识别与活体置信度评分 |

---

## 3. OOA 领域对象模型（Domain Objects）

| 领域对象 | 核心属性（Attributes） | 核心方法/行为（Methods / Behaviors） | 关联关系 |
| :--- | :--- | :--- | :--- |
| `Application（业务申请单）` | `application_id`, `customer_id`, `status`, `submitted_at`, `reject_reason_code` | `submit()`, `routeToManualReview()`, `approve()`, `reject()` | 1 对多关联 `AuditEvent` |
| `CustomerAccount（客户账户）` | `account_id`, `cif_no`, `account_status`, `created_at` | `activate()`, `freeze()`, `close()` | 由已批准的 `Application` 触发创建 |
| `AuditEvent（审计日志）` | `event_id`, `actor_id`, `action`, `timestamp`, `source_ip` | `appendRecord()`, `exportMaskedTrail()` | 仅追加不可篡改 |
