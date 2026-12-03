# 战略分析（Strategy Analysis）— 电商订单结算与履约系统

- **关联项目：** 电商订单结算与履约系统（`DOM-06` / `OBJ-01`）

## 1. 现状分析（Current State — As-Is & BACCM Framing）
- **BACCM：** **Need** = 消除大促超卖与对账延迟 / **Change** = 从非原子扣减升级为 TTL 锁库与幂等结算 / **Solution** = 电商订单与履约核心服务 / **Stakeholder** = 买家・运营・财务・仓储 / **Value** = 支付成功率 `>= 99.5%`、资损 `0%` / **Context** = 5,000 TPS 高并发大促场景。
- **核心痛点：** 大促峰值期间采用非原子"先查后扣"库存逻辑，导致超卖率达 `2.4%`，客服人工退款对账耗时超过 `48 小时`。
- **根因分析（5 Whys）：** 缺少带 TTL 的原子锁库机制、支付接口缺少 `Idempotency-Key` 防重，且售后退款缺乏四眼审批审计链。

## 2. 目标态（Future State — To-Be）
- **目标状态：** 通过 `FR-01`〜`FR-03` 实现 `15 分钟` 原子锁库、幂等支付核销与退款四眼审批，将支付成功率提升至 `>= 99.5%`、超卖率降至 `0%`。
- **核心 KPI：** 下单接口 `p95 < 400ms`，峰值承载 `5,000 TPS`，库存对账零差异（`0.00`）。

## 3. 风险评估（Risk Assessment）
| 风险编号 | 风险描述 | 处置策略（Treatment & Mitigation） |
| :-: | :--- | :--- |
| `RSK-01` | 第三方支付回调超时导致订单状态挂起 | 定时补偿对账任务 + 幂等状态机（Mitigate） |
| `RSK-02` | 热点 SKU 锁竞争引起 DB 吞吐下降 | Redis 原子预占 + 数据库最终一致校对（Mitigate） |

## 4. 过渡需求（Transition Requirements — `TRN-xx`）
- `TRN-01`：上线前执行全量在售 SKU 库存盘点与在途订单快照对账（误差 `0`）。
- `TRN-02`：完成运营与客服团队退款四眼审批 SOP 培训与灰度演练。

## 5. 变更策略与企业就绪度评估（Change Strategy & Enterprise Readiness Assessment）
- **Enterprise Readiness Assessment：** 运营与客服团队具备基础工单系统经验（就绪度 `88%`），上线前重点补齐四眼退款 SOP 演练与应急值守排班。
- **SWOT Analysis：**
  - **Strengths:** 现有高并发支付网关与分布式缓存集群已就位。
  - **Weaknesses:** 历史库存服务存在非原子扣减逻辑债务。
  - **Opportunities:** 大促峰值支付成功率提升至 `>= 99.5%` 并消除超卖资损。
  - **Threats:** 大促流量突发导致第三方支付回调延迟。
- 采用 `10%` 品类灰度切流 → 全量切换 → 14 天大促护航（Hypercare）的分阶段发布策略。
