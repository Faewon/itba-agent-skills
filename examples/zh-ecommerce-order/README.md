# 实战示例：电商订单结算与履约系统（ZH）

本目录展示完整的 **原始业务需求（Input）→ Agent Skills → 可审计规格文档套件（Output）** 中文端到端示例，覆盖电商下单、库存预占、支付幂等、履约发货与退款闭环。

## 1. 原始干系人输入（Input Prompt）

> “我们需要设计一套电商订单结算与履约系统：用户下单时实时校验并锁定库存，调用第三方支付网关（必须具备幂等键与超时关单回滚库存机制），支付成功后触发仓库履约与物流追踪，并支持部分/全额退款对账。请输出完整的战略分析、BRD、3NF 数据模型 ERD、订单生命周期状态机、UAT 验收用例及上线后方案评估。”

## 2. 复现与校验命令

```bash
# 1. 生成电商领域蓝图
python3 scripts/itba.py blueprint "ecommerce order checkout fulfillment" -p "Order Fulfillment"

# 2. 计算规格质量评分卡与端到端追踪审计
python3 scripts/itba.py score examples/zh-ecommerce-order/
python3 scripts/itba.py audit examples/zh-ecommerce-order/
```

## 3. 生成的规格文档（Output Artifacts）

| 文件 | 对应 Skill | 核心内容 |
|---|---|---|
| [strategy-analysis.md](./strategy-analysis.md) | `ba-strategy-analysis` | 现状/目标态分析与 BACCM 战略框架 |
| [brd.md](./brd.md) | `ba-brd-writer` | 可追踪商业目标、业务规则、MoSCoW 功能清单与量化 NFR |
| [erd.puml](./erd.puml) | `ba-erd-data-model` | 第三范式（3NF）实体关系图 |
| [lifecycle.puml](./lifecycle.puml) | `ba-uml-state-activity` | 订单与履约状态机流转图 |
| [use-cases.md](./use-cases.md) | `ba-usecase-spec` | 用例规格说明（主流程、备选与异常流） |
| [uat-cases.md](./uat-cases.md) | `ba-uat-test-suite` | 正向、异常与并发防超卖 UAT 测试用例 |
| [solution-evaluation.md](./solution-evaluation.md) | `ba-solution-evaluation` | 上线后 KPI 与业务价值评估 |
