---
name: ba-erd-data-model
description: >-
  适用于"画
  ERD"、"数据模型"、"数据库表设计"、"数据字典"、"实体关系图"、"ERD"、"data
  dictionary"。使用 PlantUML 鸦爪记法（Crow's
  Foot）设计符合第三范式（3NF）的逻辑实体关系图（ERD）并编写企业级数据字典（主键 PK
  / 外键 FK / 唯一键 UK、多对多关联桥表、DECIMAL(19,4) 精确金额、PII
  加密与脱敏、逻辑删除 Soft Delete 与仅追加账本），经
  scripts/validate_erd_puml.py 校验。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: technical-design
  sdlc_phase: phase-4-technical-design
---

# 逻辑 ERD（3NF 鸦爪记法）与企业级数据字典专家

## 定位与适用场景
将 OOA 领域对象与业务需求精准沉淀为研发与 DBA 可直接评审落表的 **PlantUML 3NF 实体关系图（ERD）** 与 **企业级数据字典**，严格守住金融级数据建模红线（严禁浮点存金额、严禁物理删除账务流水、严禁裸存未消解的多对多关系）。

### 配套资产包（5 组件结构）
- **ERD 模板：** [templates/erd-template.puml](./templates/erd-template.puml)
- **数据字典模板：** [templates/data-dictionary-template.md](./templates/data-dictionary-template.md)
- **3NF 与数据字典规范：** [references/erd-data-dictionary-rules.md](./references/erd-data-dictionary-rules.md)
- **实战范例（eKYC ERD）：** [references/worked-example-ekyc-erd.md](./references/worked-example-ekyc-erd.md)
- **SQL 类型映射表：** [assets/sql-type-mapping.json](./assets/sql-type-mapping.json)
- **确定性 ERD 校验脚本：** [scripts/validate_erd_puml.py](./scripts/validate_erd_puml.py)

### 不适用场景（负向路由）
- **不要用于** 编写业务概念级 OOA 领域对象与 5 维度差距分析 → 请调用 `ba-gap-ooa`。
- **不要用于** 编写存量老库迁移映射与割接计划 → 请调用 `ba-data-migration-cutover`。

## 执行工作流

1. **设计 3NF 逻辑实体关系图（`.puml`）：**
   - 遵循 [templates/erd-template.puml](./templates/erd-template.puml) 与 [references/erd-data-dictionary-rules.md](./references/erd-data-dictionary-rules.md) 明确所有实体的 `<<PK>>`、`<<FK>>`、`<<UK>>` 及基数连线（`||--o{` 等）。
   - 所有多对多（`M:N`）关系必须通过显式关联桥表（Associative Junction Table）拆解为两条 `1:N` 关系。
   - **财务与隐私红线：** 所有金额/余额/手续费字段强制使用 `DECIMAL(19,4)` 或 `DECIMAL(18,2)`（严禁 `FLOAT`/`DOUBLE`/`REAL`）；敏感 PII 标注 `<<PII-AES256>>` 并配合哈希检索列。

2. **编制企业级数据字典：**
   - 基于 [templates/data-dictionary-template.md](./templates/data-dictionary-template.md) 与 [assets/sql-type-mapping.json](./assets/sql-type-mapping.json) 写明字段类型、可空性、枚举值、PII 加密/脱敏规则及逻辑删除/不可篡改策略。参考 [references/worked-example-ekyc-erd.md](./references/worked-example-ekyc-erd.md)。

3. **确定性脚本校验闭环：**
   ```bash
   python3 ./scripts/validate_erd_puml.py <path/to/erd.puml>
   ```
   自动检查是否缺失主键 `PK`、是否出现金额浮点类型或未消解的 `M:N` 关系，直至退出码为 `0`。

## Anti-Patterns 与业务红线
- **严禁使用 `FLOAT` / `DOUBLE` / `REAL` 存储金额、余额或费率：** 必须使用定点 `DECIMAL(19,4)` 或 `NUMERIC`。
- **严禁在 ERD 中直接保留未拆解的多对多（`M:N`）连线：** 必须建关联桥表以承载时间与审计字段。
- **严禁账务流水与审计日志采用物理删除（Hard Delete）：** 账本类表只增不改（Append-Only），主档表采用 `deleted_at` 逻辑删除。
- **严禁漏标主键（`<<PK>>`）与审计时间戳（`created_at` / `updated_at`）。**

## 预期交付物
1. 经 [scripts/validate_erd_puml.py](./scripts/validate_erd_puml.py) 验证通过的 PlantUML `.puml` ERD 与数据字典 `.md`。
2. **下游衔接建议：** 进入 `ba-api-integration-spec` 对齐字段映射，或进入 `ba-data-migration-cutover`。
