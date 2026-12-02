# 参考规范：低保真 HTML 线框原型设计准则

1. **零外部依赖：** 100% 内联 `<style>` 与 `<script>`，禁止出现 `<script src="https://...">` 或 `<link href="https://...">`。
2. **单色架构风格：** 采用高对比度深灰/白线框，把干系人注意力集中在信息架构、必填规则与异常反馈，而非视觉配色。
3. **五态同屏可切换：** 顶部工具栏必须一键切换 `success` / `empty` / `loading` / `error` / `readonly` 五种 `data-state`。
4. **内联 BA 追溯卡片：** 右侧保留虚线批注区，直观呈现 `SCR-xx`、`FR-xx`、`BR-xx`、`API-xx` 与防抖说明。
