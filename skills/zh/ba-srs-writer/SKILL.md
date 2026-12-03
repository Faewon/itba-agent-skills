---
name: ba-srs-writer
description: >-
  编写符合 ISO/IEC/IEEE 29148 标准的软件需求规格说明书（SRS）或企业级功能规格说明书
  （FSD），将业务需求（FR-xx、BR-xx）精准转化为系统需求（SYS-xx）、系统上下文与外部接口、
  精确计算与舍入公式、决策表、定时批处理任务规范（CRON-xx）、并发控制及可量化 RTO/RPO
  非功能指标。适用于"写 SRS"、"编写 FSD"、"软件需求规格说明书"、"系统需求规格"、
  "定时任务规范"、"write SRS"、"create FSD"。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: technical-design
  sdlc_phase: phase-3-functional-spec
---

# ISO/IEC/IEEE 29148 软件需求规格说明书（SRS / FSD）专家

## 定位与适用场景
在完成 BRD 后，充当业务需求与工程研发之间的确定性桥梁，将业务层 `FR-xx` 与 `BR-xx` 拆解为研发可直接编码测试的 **系统级规格（`SYS-xx`）**，完整覆盖系统上下文边界、精确数学舍入逻辑、决策表、批处理定时任务（`CRON-xx` 含调度表达式与容错重试/死信告警）、并发锁机制及量化 `RTO/RPO` 指标。

### 配套资产包（5 组件结构）
- **SRS 标准模板：** [templates/srs-template.md](./templates/srs-template.md)
- **ISO 29148 与批处理规则指南：** [references/ieee29148-srs-rules.md](./references/ieee29148-srs-rules.md)
- **实战范例（eKYC SRS）：** [references/worked-example-ekyc-srs.md](./references/worked-example-ekyc-srs.md)
- **静态校验配置：** [assets/srs-cron-rto-config.json](./assets/srs-cron-rto-config.json)
- **确定性校验脚本：** [scripts/validate_srs_doc.py](./scripts/validate_srs_doc.py)

### 不适用场景（负向路由）
- **不要用于** 面向高管审批的商业目标与 MoSCoW BRD → 请调用 `ba-brd-writer`。
- **不要用于** 物理表字段级 ERD 设计 → 请调用 `ba-erd-data-model`。

## 执行工作流

1. **定义系统上下文与外部接口边界：**
   - 明确上游调用方、内部核心模块及外部第三方接口（认证、支付、OCR、核心账务），标明同步/异步模式、超时秒数与降级策略。

2. **将每条 `FR-xx` 映射为确定性 `SYS-xx`：**
   - 每条 `SYS-xx` 必须显式追溯至少 1 条 `FR-xx`，精确说明输入校验、精确计算公式（如 `HALF_UP` / `DECIMAL(18,2)`）、决策表、状态变更与幂等锁策略。

3. **规范全部定时与批处理任务（`CRON-xx`）：**
   - 每个 `CRON-xx` 必须同时定义 **调度表达式/时区**（如 `0 2 * * * Asia/Shanghai`）以及 **容错韧性机制**（分布式锁、幂等重跑、重试退避、死信队列 DLQ 与值班告警）。

4. **量化系统级非功能与灾备指标：**
   - 明确写出 `p95` 延迟、吞吐（TPS/CCU）、可用性 SLA，以及显式的 `RTO` 与 `RPO` 数值目标。未确认项在草稿期标 `[待确认]`，基线签收前须清零。参考 [references/ieee29148-srs-rules.md](./references/ieee29148-srs-rules.md) 与 [references/worked-example-ekyc-srs.md](./references/worked-example-ekyc-srs.md)。

5. **确定性脚本校验闭环：**
   ```bash
   python3 ./scripts/validate_srs_doc.py <path/to/srs.md>
   ```
   草稿阶段可附加 `--allow-tbc`，签收基线时严禁跳过。

## Anti-Patterns 与业务红线
- **严禁出现无上游 `FR-xx` 溯源的孤儿 `SYS-xx`：** 任何系统需求都必须能追溯至已批准的业务需求。
- **严禁批处理任务漏写容错机制：** 没有调度表达式、分布式锁、重试与告警的 `CRON-xx` 一律不准上线。
- **严禁遗漏 `RTO` / `RPO` 量化指标：** 灾备指标必须给出可演练的具体时长。
- **严禁带着未关闭 `[待确认]` 签收最终 SRS 基线。**

## 预期交付物
1. 经 [scripts/validate_srs_doc.py](./scripts/validate_srs_doc.py) 验证通过的完整 SRS/FSD 规格说明书。
2. **下游衔接建议：** 进入 `ba-usecase-spec`、`ba-screen-ui-spec`、`ba-erd-data-model` 或 `ba-api-integration-spec`。
