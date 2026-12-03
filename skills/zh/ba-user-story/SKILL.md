---
name: ba-user-story
description: >-
  编写冲刺就绪的敏捷用户故事（US-xx：作为<角色>，我希望<目标>，以便<业务价值>），
  配套可测试的 BDD 验收标准（Given/When/Then 或 假设/当/那么）并向上追溯至 FR-xx/BR-xx，
  遵循 INVEST 垂直切片拆分原则，由确定性脚本校验格式与验收标准完整性。适用于"写用户故事"、
  "User Story"、"验收标准 AC"、"Given When Then"、"BDD"、"INVEST 拆分"、"待办梳理"。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: agile-backlog
  sdlc_phase: phase-3-functional-spec
---

# 敏捷用户故事（User Story）与 BDD 验收标准专家

## 定位与适用场景
将高层业务需求（`FR-xx` / `BR-xx`）垂直拆分为研发与测试团队可直接拉入 Sprint 迭代的 **INVEST 敏捷用户故事（`US-xx`）**，每条故事均配备清晰的角色价值陈述与至少 2 组可自动化测试的 **BDD（假设/当/那么）验收标准**（覆盖正向场景与负向/边界场景）。

### 配套资产包（5 组件结构）
- **用户故事待办模板：** [templates/user-story-backlog-template.md](./templates/user-story-backlog-template.md)
- **INVEST 拆分与 BDD 指南：** [references/invest-gwt-guide.md](./references/invest-gwt-guide.md)
- **静态拆分配置：** [assets/invest-splitting-config.json](./assets/invest-splitting-config.json)
- **确定性校验脚本：** [scripts/validate_user_stories.py](./scripts/validate_user_stories.py)

### 不适用场景（负向路由）
- **不要用于** 编写瀑布式 13 要素用例规格书 → 请调用 `ba-usecase-spec`。
- **不要用于** 编写管理层审批用 BRD → 请调用 `ba-brd-writer`。

## 执行工作流

1. **按 INVEST 原则垂直切片：**
   - 依据 [references/invest-splitting-config.json](./assets/invest-splitting-config.json) 避免按“前端任务/后端任务/建表任务”水平切分，而是按端到端可演示的业务切片拆出 `US-01`, `US-02`... 并绑定上游 `FR-xx` / `BR-xx`。

2. **撰写规范用户故事陈述：**
   - 每条故事严格采用规范句式：
     > **作为** `<具体角色>`，**我希望** `<核心功能目标>`，**以便** `<可衡量业务价值>`。

3. **编写可测试 BDD 验收标准（AC >= 2 组）：**
   - 每条 `US-xx` 必须至少包含 2 组完整的 **假设（Given）/ 当（When）/ 那么（Then）** 场景：至少 1 组正向主路径 + 至少 1 组负向校验/异常边界场景。参考 [references/invest-gwt-guide.md](./references/invest-gwt-guide.md)。

4. **确定性脚本校验闭环：**
   ```bash
   python3 ./scripts/validate_user_stories.py <path/to/user-stories.md>
   ```
   确认每条 `US-xx` 均符合规范角色价值句式且具备 `>= 2` 组完整 GWT 验收标准，退出码为 `0`。

## Anti-Patterns 与业务红线
- **严禁水平技术切片：** 不要写“作为开发，我希望建一张用户表”——用户故事必须交付对真实角色可见的端到端业务价值。
- **严禁缺少“以便（价值）”子句：** 没有业务价值陈述的故事无法在 Backlog 中做优先级排序。
- **严禁验收标准只有 1 条正向场景或写模糊口号：** 必须用明确的 `假设 / 当 / 那么` 量化系统输入、触发动作与可观测结果。

## 预期交付物
1. 经 [scripts/validate_user_stories.py](./scripts/validate_user_stories.py) 校验通过的 Sprint-Ready 用户故事待办清单。
2. **下游衔接建议：** 进入 `ba-screen-ui-spec` 或 `ba-uat-test-suite` 细化交互与验收测试。
