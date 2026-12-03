---
name: ba-uat-test-suite
description: >-
  编写企业级用户验收测试（UAT）计划、6 大类别 UAT 测试用例集（TC-xx：正向主路径、备选分支、
  负向异常、边界值分析 BVA、RBAC/SoD 权限与并发幂等测试）、测试数据矩阵、双向需求可追溯性矩阵
  （OBJ -> BR -> FR -> UC/US -> TC）以及 UAT 验收签字包，经 scripts/validate_uat_coverage.py
  校验。适用于"UAT 测试用例"、"UAT 测试计划"、"验收测试场景"、"RTM 追踪矩阵"、"UAT 签字验收"、
  "UAT test cases"、"UAT plan"、"RTM traceability"。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: quality-governance
  sdlc_phase: phase-6-qa-governance
---

# 用户验收测试（UAT）用例集与 RTM 追溯矩阵专家

## 定位与适用场景
确保业务需求在上线前得到 100% 可验证的业务验收，系统产出包含 **准入/准出标准**、**6 大维度测试用例（`TC-xx`）**、**双向 RTM 追溯矩阵** 及 **UAT 验收签字表** 的完整测试套件，杜绝“只测正向 happy path”或漏测关键 `FR-xx`。

### 配套资产包（5 组件结构）
- **UAT 套件模板：** [templates/uat-test-suite-template.md](./templates/uat-test-suite-template.md)
- **BVA 边界值与 RTM 规范：** [references/uat-bva-rtm-rules.md](./references/uat-bva-rtm-rules.md)
- **实战范例（eKYC UAT 套件）：** [references/worked-example-ekyc-uat.md](./references/worked-example-ekyc-uat.md)
- **6 类测试配置：** [assets/uat-6-categories-config.json](./assets/uat-6-categories-config.json)
- **确定性覆盖率校验脚本：** [scripts/validate_uat_coverage.py](./scripts/validate_uat_coverage.py)

### 不适用场景（负向路由）
- **不要用于** 编写研发单元测试代码 → UAT 面向业务场景与端到端验收。
- **不要用于** 需求静态文档评审 → 请先调用 `ba-spec-reviewer`。

## 执行工作流

1. **定义 UAT 准入标准（Entry Criteria）与准出标准（Exit Criteria）：**
   - 明确 SIT 零 P0/P1 遗留、UAT 脱敏环境就绪等准入条件，以及 `100%` 关键用例执行通过、业务负责人正式签署等准出条件。

2. **覆盖 6 大 UAT 测试类别（`TC-01..`）：**
   - 参照 [assets/uat-6-categories-config.json](./assets/uat-6-categories-config.json) 与 [references/uat-bva-rtm-rules.md](./references/uat-bva-rtm-rules.md) 设计：
     1. **正向主路径（Positive / Happy Path）**
     2. **备选流程（Alternative）**
     3. **负向异常（Negative）**
     4. **边界值分析（Boundary / BVA，如 17 岁 vs. 18 岁、限额 `50,000.00` vs. `50,000.01`）**
     5. **RBAC / 四眼 SoD 权限拦截**
     6. **并发双击 / 幂等防重测试**

3. **建立 100% `FR-xx -> TC-xx` 双向 RTM 与验收签字包：**
   - 每条上游 `FR-xx` 必须至少映射至一条 `TC-xx` 用例行；附上正式 UAT 验收签字表。参考 [references/worked-example-ekyc-uat.md](./references/worked-example-ekyc-uat.md)。

4. **确定性脚本校验闭环：**
   ```bash
   python3 ./scripts/validate_uat_coverage.py <path/to/uat-suite.md> [path/to/brd.md]
   ```
   确认准入/准出标准、正向+负向/边界类别、100% `FR-xx` 覆盖、签字区及 0 未关闭 `[待确认]` 全部通过，退出码为 `0`。

## Anti-Patterns 与业务红线
- **严禁只写正向用例而缺少负向/边界值（BVA）测试：** 真实线上故障 80% 爆发在边界值、权限越权与重复提交。
- **严禁出现未映射到 `TC-xx` 的孤儿 `FR-xx`：** 任何未被 UAT 覆盖的需求均不可上线。
- **严禁缺少明确的 UAT 准出标准与业务签署栏。**

## 预期交付物
1. 经 [scripts/validate_uat_coverage.py](./scripts/validate_uat_coverage.py) 验证通过的完整 UAT 验收测试套件与签字表。
2. **下游衔接建议：** UAT 签字放行后锁定 `v1.0` 基线；后续任何范围调整走 `ba-change-request-impact`。
