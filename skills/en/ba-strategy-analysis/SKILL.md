---
name: ba-strategy-analysis
description: >-
  Conduct BABOK v3 Strategy Analysis covering the 6-concept BACCM framework (Change, Need, Solution,
  Stakeholder, Value, Context), Current State Analysis (6.1), Future State Definition (6.2), Business
  Model Canvas (9 blocks), SWOT Analysis (4 quadrants), Business Capability Mapping (CAP-xx), Root
  Cause Analysis (5 Whys & Fishbone), Enterprise Readiness Assessment, Change Strategy (6.4), and
  temporary Transition Requirements (TRN-xx), verified by scripts/validate_strategy_analysis.py.
  Trigger when asked for "strategy analysis", "BACCM", "business model canvas", "SWOT analysis",
  "root cause analysis", "5 whys", "fishbone", "capability map", "change strategy", "enterprise
  readiness", or "transition requirements".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: strategy-analysis
  sdlc_phase: phase-0-strategy
---

# BABOK v3 Strategy Analysis, BACCM & Change Strategy Specialist (Ch 2 & Ch 6)

## Purpose & Context
Operationalizes **BABOK® Guide v3 Chapter 2 (BACCM™ & Transition Requirements)** and **Chapter 6 (Strategy Analysis Tasks `6.1`, `6.2`, `6.4`)** to ensure teams understand the true business need and root cause *before* jumping into software features. Connects Current State, Future State, Capabilities, SWOT, Enterprise Readiness, and temporary **Transition Requirements (`TRN-xx`)**.

### Bundled Resources (5-Component Kit)
- **Strategy Analysis Template:** [templates/strategy-analysis-template.md](./templates/strategy-analysis-template.md)
- **BACCM, SWOT, RCA & Readiness Guide:** [references/babok-strategy-baccm-guide.md](./references/babok-strategy-baccm-guide.md)
- **Worked Example (eKYC Strategy):** [references/worked-example-ekyc-strategy.md](./references/worked-example-ekyc-strategy.md)
- **Static Strategy Config:** [assets/baccm-strategy-config.json](./assets/baccm-strategy-config.json)
- **Deterministic Validator:** [scripts/validate_strategy_analysis.py](./scripts/validate_strategy_analysis.py)

### When NOT to Use (Negative Routing)
- **Do NOT use** for detailed financial ROI/NPV/IRR/TCO comparisons or Vendor RFP scoring → use `ba-business-case-value`.
- **Do NOT use** for detailed Risk Register scoring (`RSK-xx`) and risk treatments → use `ba-risk-analysis`.
- **Do NOT use** for screen-level functional specs or MoSCoW FR lists → use `ba-brd-writer` / `ba-srs-writer`.

## Workflow

1. **Frame the Initiative with BACCM™ (All 6 Core Concepts):**
   - Explicitly document **Change**, **Need**, **Solution**, **Stakeholder**, **Value** (tangible + intangible), and **Context**.

2. **Analyze Current State & Root Causes (BABOK 6.1, 10.40, 10.46, 10.6, 10.8):**
   - Capture Current State capabilities, processes, technology, policies, and external influencers.
   - Perform **Root Cause Analysis** (5 Whys and/or Fishbone categories: People, Process, Technology, Policy) to avoid solving surface symptoms.
   - Complete a 4-quadrant **SWOT Analysis** (`Strengths`, `Weaknesses`, `Opportunities`, `Threats`) and Business Capability Map (`CAP-xx`) / Business Model Canvas where relevant.

3. **Define Future State & Change Strategy (BABOK 6.2, 6.4):**
   - Define target Business Objectives (`OBJ-xx`), Future State capabilities, and Potential Value.
   - Conduct an **Enterprise Readiness Assessment** (culture, skills, operational capacity, technology).
   - Define Transition States, Release Strategy, and explicit temporary **Transition Requirements (`TRN-xx`)** (data conversion, parallel run, training, cutover continuity).
   - Refer to [references/babok-strategy-baccm-guide.md](./references/babok-strategy-baccm-guide.md) and [references/worked-example-ekyc-strategy.md](./references/worked-example-ekyc-strategy.md).

4. **Deterministic Validation Loop:**
   ```bash
   python3 ./scripts/validate_strategy_analysis.py <path/to/strategy-analysis.md>
   ```

## Anti-Patterns & Guardrails
- **NEVER jump straight to IT features without Root Cause Analysis:** Automating a broken process locks in waste.
- **NEVER omit temporary Transition Requirements (`TRN-xx`):** Data conversion, staff training, and parallel-run controls are mandatory for safe cutover.
- **NEVER skip Enterprise Readiness Assessment:** Cultural or operational unreadiness kills technically sound launches.
- **NEVER fabricate baseline metrics or market share:** Flag unknown figures as `[TO BE CONFIRMED]`.

## Expected Deliverables
1. Complete Strategy Analysis & Change Strategy document validated by [scripts/validate_strategy_analysis.py](./scripts/validate_strategy_analysis.py).
2. **Next Step Handoff:** Proceed to `ba-risk-analysis`, `ba-business-case-value`, or `ba-brd-writer`.
