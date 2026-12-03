---
name: ba-elicitation-plan
description: >-
  Prepare a structured Pre-Meeting Elicitation Plan, Pre-Interview Document Analysis gap log,
  BABOK technique selection matrix, and Role-Segmented Open/Probing Interview Question Bank
  (Sponsor, Operations/Risk/Compliance, IT/Core Systems) before stakeholder workshops or interviews.
  Use when asked to "prepare interview questions", "create elicitation plan", "plan stakeholder
  workshop", "discovery plan", "pre-interview analysis", or "what to ask stakeholders".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: discovery-elicitation
  sdlc_phase: phase-1-initiation
---

# BA Elicitation Plan & Role-Tailored Interview Guide

## Purpose & Context
Prepares rigorous discovery **before** stakeholder sessions begin—selecting the right **BABOK v3 Elicitation Techniques**, extracting baseline facts vs. gaps from existing documents, and crafting non-leading, persona-tailored interview questions (`Q-xx`) that uncover hidden business rules, operational exceptions, and legacy system constraints.

Unprepared BAs walk into discovery asking generic *"What features do you want?"* or closed Yes/No questions, resulting in wishlist order-taking, missed compliance gates, and expensive mid-sprint rework.

### When NOT to Use (Negative Routing)
- **Summarizing raw notes or transcripts AFTER a meeting has already occurred** -> Use `ba-meeting-minutes` to produce auditable Meeting Minutes (MoM), `DEC-xx` decisions, and confirmation emails.
- **Drafting formal Stakeholder RACI matrices or Project Scope Charters** -> Use `ba-stakeholder-scope`.
- **Authoring formal `BR-xx`, `FR-xx`, and `NFR-xx` specifications once discovery is complete** -> Use `ba-brd-writer`.

## Input Discovery Gate
Before generating the elicitation plan, verify what pre-discovery context is available:
1. **Business Initiative / Problem Statement** (why the project exists, target go-live window, or regulatory trigger).
2. **Available Pre-Read Artifacts** (existing SOPs, circulars, legacy user manuals, incident logs, or As-Is flowcharts).
3. **Target Stakeholder Roster** (known departments, decision-makers, SMEs, and technical owners).

If any input is missing or unverified, still build the full plan using [templates/elicitation-plan-template.md](./templates/elicitation-plan-template.md), but tag unknown metrics, policies, SLAs, or stakeholder names explicitly as `[TO BE CONFIRMED]`—**never invent organizational hierarchies, regulatory thresholds, or legacy system capabilities**.

## Workflow

1. **Perform Pre-Interview Document Analysis First (`DOC-xx` vs. `GAP-xx`):**
   - Never waste executive or SME interview minutes asking facts already written in internal SOPs or public regulations.
   - Extract **Verified Baseline Facts (`DOC-xx`)** and log contradictions, outdated rules, or missing edge cases as **Pre-Read Gaps (`GAP-xx`)** inside [templates/elicitation-plan-template.md](./templates/elicitation-plan-template.md).
   - *Why:* Grounding questions in existing documentation (e.g., *"SOP v2.1 states manual review takes 24h, yet ticket logs show 72h spikes—what triggers the bottleneck?"*) earns immediate stakeholder credibility.

2. **Select BABOK v3 Elicitation Techniques & Session Sequence:**
   - Apply the selection rules in [references/babok-elicitation-techniques.md](./references/babok-elicitation-techniques.md) to match techniques (`Document Analysis`, `1-on-1 Structured Interview`, `Facilitated Cross-Functional Workshop`, `Process Observation / Job Shadowing`, `Interface Analysis`, `Targeted Survey`) to stakeholder seniority and cross-team conflict risk.
   - Sequence sessions intentionally: **Document Analysis -> Sponsor Alignment -> Ops/Compliance Deep-Dive + Observation -> IT/Core Constraints -> Joint Conflict-Resolution Workshop**.
   - *Why:* Mixing frontline operators and senior executives in the very first session suppresses honest discussion of manual workarounds and operational pain points.

3. **Build a Role-Segmented Open/Probing Question Bank (`Q-xx`):**
   - Structure every question in [templates/elicitation-plan-template.md](./templates/elicitation-plan-template.md) with a traceable ID (`Q-01`, `Q-02`, ...), linked `GAP-xx`, target persona, primary open question, and conditional follow-up probe:
     - **Sponsor / Executive (`EXEC`):** Business KPIs (`OBJ-xx`), target ROI, regulatory penalties/deadlines, budget/timeline guardrails, and explicit MVP scope trade-offs (*What is out-of-scope for Day 1?*).
     - **Operations / Risk / Compliance (`OPS-RISK`):** Exception handling, Maker-Checker segregation of duties, fraud/AML scenarios, peak vs. average daily volumes, cut-off times, SLA breach escalations, and unofficial Excel/chat workarounds.
     - **IT / Core Systems / Security (`IT-CORE`):** Legacy API vs. batch file reality, Core Banking EOD maintenance windows, source-of-truth schemas, idempotency, rate limits, PII encryption, and audit logging constraints.
   - Reference [references/worked-example-ekyc-elicitation.md](./references/worked-example-ekyc-elicitation.md) for concrete Banking/FinTech question phrasing.

4. **Eliminate Leading, Solution-Biased, and Closed Yes/No Questions:**
   - Rewrite closed questions (*"Do you want an auto-reject toggle?"*) into behavioral/scenario probes (*"Walk me through how Operations currently handles borderline liveness scores between 70% and 85%, and who holds authority to override?"*).
   - *Why:* Stakeholders rarely know optimal system architecture, but they know every painful exception that broke last quarter's audit.

5. **Run Deterministic Plan Validation:**
   - Validate the completed Markdown plan with [scripts/validate_elicitation_plan.py](./scripts/validate_elicitation_plan.py):
     ```bash
     python3 scripts/validate_elicitation_plan.py <path-to-elicitation-plan.md>
     ```
   - Fix any missing structural sections, unmapped `Q-xx` roles, or excessive closed Yes/No question ratios (`> 40%`) before circulating the agenda to stakeholders.

- **Static Config / Schema (`assets/`):** [babok-technique-matrix.json](./assets/babok-technique-matrix.json) — BABOK elicitation technique & persona focus config.

## Anti-Patterns & Guardrails
- **NEVER ask >40% closed Yes/No questions (`Do you want...`, `Is there...`, `Should the system...` without open follow-up probes):** Closed questions confirm BA biases instead of uncovering edge cases.
- **NEVER ask technical schema/API payload questions to Business Sponsors, or business ROI policy questions to junior DBAs:** Misaligned questions destroy interview momentum and yield guesswork answers.
- **NEVER embed premature UI/solution bias into discovery questions** (e.g., *"Should we put a Kafka queue or cron job here?"* during business elicitation). Focus on latency/freshness needs (`T+0` vs. `T+1`) first.
- **NEVER schedule a 20-person mega-workshop without a pre-read agenda, timeboxed topics, and named decision owners.**
- **NEVER fabricate baseline metrics, volumes, or regulatory thresholds:** Keep unconfirmed figures marked `[TO BE CONFIRMED]` until verified in session.

## Expected Deliverables
1. **Complete Elicitation Plan & Interview Guide** following [templates/elicitation-plan-template.md](./templates/elicitation-plan-template.md) (`Objectives`, `Pre-Read Document Analysis & Gaps`, `Session & Technique Schedule`, `Role-Segmented Question Bank Q-xx`, and `Session Preparation Checklist`).
2. **Validation Pass Output** from [scripts/validate_elicitation_plan.py](./scripts/validate_elicitation_plan.py) (`0` errors, closed-question ratio `<= 40%`).
3. **Next Step Handoff:** Execute the sessions, capture outcomes using `ba-meeting-minutes` (`DEC-xx` & `OQ-xx`), formalize scope with `ba-stakeholder-scope`, and author traceable requirements with `ba-brd-writer`.
