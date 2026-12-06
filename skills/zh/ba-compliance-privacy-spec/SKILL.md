---
name: ba-compliance-privacy-spec
description: >-
  适用于数据隐私与合规设计。编写企业级隐私保护、个人信息保护影响评估（DPIA / PIA）与合规
  规格书，覆盖个人数据清单（PII-xx）、合法性基础与授权同意矩阵（PIPL、GDPR、PDPA
  、越南第 13
  号法令、APPI）、数据保留期限与删除权（DSAR）SLA、跨境传输控制及PCI-DSS /
  ISO 27001 映射。切勿用于 RBAC 权限矩阵（请用
  ba-rbac-audit-spec）或数据库 ERD（请用
  ba-erd-data-model）。
license: MIT
compatibility: Designed for AI coding agents supporting the agentskills.io 5-component specification
metadata:
  author: itba-agent-skills
  version: "1.1.0"
  language: zh
  category: business-analysis
---

# 隐私保护、DPIA 与法规合规规格（`PII-xx`）

## 切勿使用本技能的场景
- 角色权限矩阵与四眼职责分离 -> 请用 `ba-rbac-audit-spec`。
- 逻辑/物理数据库表设计 -> 请用 `ba-erd-data-model`。
- 通用项目风险登记册 -> 请用 `ba-risk-analysis`。

## 输入调研关卡
确认：(1) 适用法规（PIPL 个人信息保护法、GDPR、PDPA、越南第 13 号法令、APPI、PCI-DSS），(2) 一般与敏感个人信息清单，(3) 跨境托管与子处理方，(4) 法定保留年限。缺失条款一律标注 `[待确认]`。

## 执行工作流
1. **建立个人数据清单（`PII-xx`）：** 依据 [references/privacy-dpia-frameworks-guide.md](./references/privacy-dpia-frameworks-guide.md) 与 [assets/privacy-frameworks-config.json](./assets/privacy-frameworks-config.json) 分级分类。
2. **编制合法性基础与同意矩阵：** 填充 [templates/privacy-compliance-template.md](./templates/privacy-compliance-template.md)，将履约必需处理与营销单独同意（可撤回）彻底分离。
3. **明确数据保留、DSAR 删除 SLA 与 DPIA 缓释：** 规定法定保留期、匿名化/密钥销毁方案、跨境安全评估与风险控制（参见 [references/worked-example-fintech-dpia.md](./references/worked-example-fintech-dpia.md)）。
4. **确定性脚本校验：**
   ```bash
   python3 ./scripts/validate_privacy_compliance.py <path/to/privacy-compliance.md>
   ```

## Anti-Patterns 与业务红线
- **严禁将营销授权捆绑进强制服务条款：** 同意必须单独勾选、带时间戳且支持随时撤回。
- **严禁对法定留存账务表执行物理 `DELETE`：** 应采用匿名化或密钥销毁以兼顾合规留存。
- **严禁遗漏主体权利响应（DSAR）SLA：** 如 PIPL 15 个工作日、GDPR 30 天、越南第 13 号法令 72 小时。
- **严禁杜撰法定年限：** 未经法务确认标注 `[待确认]`。

## 预期交付物
1. 通过 [scripts/validate_privacy_compliance.py](./scripts/validate_privacy_compliance.py) 校验的隐私与 DPIA 合规规格书（`PII-xx`）。
