---
name: ba-bpmn-architect
description: >-
  Trigger on "BPMN 2. Design BPMN 2.0 business process diagrams (White-box vs. Black-box Pools,
  Swimlanes, Solid Sequence vs. Dashed Message Flows, Atomic Transactions, and balanced
  Gateways) and export editable Draw.io (.drawio mxGraphModel XML) verified by
  ./scripts/validate_drawio_xml.py. 0", "swimlane", "process flow", "drawio XML", "vẽ BPMN",
  "quy trình nghiệp vụ".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: process-modeling
  sdlc_phase: phase-2-analysis
---

# BA BPMN 2.0 Architect (Editable Draw.io XML)

## Purpose & Context
Converts textual process descriptions or BRDs into **BPMN 2.0 compliant** process models with clean White-box vs. Black-box Pool/Lane separation and produces **editable `.drawio` (`mxGraphModel`) XML** files that open directly in Draw.io or VS Code (`hediet.vscode-drawio`) without broken geometry or dangling edges.

### Bundled Resources (5-Component Kit)
- **Editable Starter Template:** [templates/bpmn-starter.drawio](./templates/bpmn-starter.drawio)
- **BPMN 2.0 & `mxGraphModel` Rules:** [references/bpmn-drawio-rules.md](./references/bpmn-drawio-rules.md)
- **Deterministic XML Validator:** [scripts/validate_drawio_xml.py](./scripts/validate_drawio_xml.py)

## When NOT to Use (Negative Routing)
- **Do NOT use** to author textual Business Rules (`BR-xx`), Functional Requirements (`FR-xx`), or NFR tables → use `ba-brd-writer`.
- **Do NOT use** for 5-dimension As-Is/To-Be GAP tables or Object-Oriented Analysis (`Attributes + Methods`) → use `ba-gap-ooa`.
- **Do NOT use** for step-by-step Use Case flow narratives, UML Sequence diagrams, or screen specifications → use `ba-usecase-spec` or `ba-srs-writer`.

## Workflow

1. **Identify Pools & Swimlanes (White-Box vs. Black-Box):**
   - Model the organization/system under our control as a **White-Box Pool** divided into internal Swimlanes (e.g., `Customer / Mobile App`, `Ops Portal — Verify`, `Ops Portal — Approve`).
   - Model external third parties or vendor systems as collapsed **Black-Box Pools** (no internal tasks shown; e.g., `External eKYC / OCR Vendor`, `Core Banking`, `SMS Gateway`).
   - Flag any unconfirmed actor handoff or exception branch as `[TO BE CONFIRMED]` in the companion summary.

2. **Model BPMN 2.0 Control Flow & Transactions:**
   - Start with an explicit Start Event and terminate every branch at a labeled End Event.
   - Use **Solid Sequence Flows** strictly *within* the same Pool; use **Dashed Message Flows** (`dashed=1`) strictly *between* different Pools.
   - Wrap atomic all-or-nothing financial steps (e.g., *Debit + Credit + Issue Account*) inside a **Transaction Subprocess** with Cancel/Compensation handling.
   - Balance split Gateways (`XOR` / `AND`) with explicit labels on every outgoing `XOR` condition so no token deadlocks occur.

3. **Generate Valid `.drawio` (`mxGraphModel`) XML from [templates/bpmn-starter.drawio](./templates/bpmn-starter.drawio):**
   - Always include required root cells `<mxCell id="0"/>` and `<mxCell id="1" parent="0"/>` per [references/bpmn-drawio-rules.md](./references/bpmn-drawio-rules.md).
   - Ensure globally unique `id` attributes, explicit `<mxGeometry x="..." y="..." width="..." height="..." as="geometry"/>` on every vertex, and valid `source` / `target` IDs on every edge.

4. **Self-Healing Validation Loop:**
   - Validate every generated `.drawio` file using the bundled portable script:
     ```bash
     python3 ./scripts/validate_drawio_xml.py <output.drawio>
     ```
   - If any XML parse error, duplicate ID, missing `<mxGeometry>`, or dangling edge is reported, fix the XML and re-run `./scripts/validate_drawio_xml.py` until exit code is `0`.

- **Static Config / Schema (`assets/`):** [drawio-bpmn-styles.json](./assets/drawio-bpmn-styles.json) — Canonical Draw.io mxCell style presets for BPMN 2.0.

## Anti-Patterns & Guardrails
- **NEVER draw solid Sequence Flows crossing Pool boundaries:** Cross-pool API/message exchanges must always use dashed **Message Flows**.
- **NEVER leave an unmerged Parallel Gateway (`AND`)** or an orphan task with no outgoing path to an End Event (causes BPMN token deadlocks).
- **NEVER draw internal tasks inside an external partner's Black-Box Pool** when we do not own or specify their internal workflow.
- **NEVER ship unvalidated `.drawio` XML** missing `<mxCell id="0"/>`, `<mxCell id="1" parent="0"/>`, or `<mxGeometry>` tags.
- **NEVER invent undocumented retry/compensation policies:** Mark unconfirmed exception rules as `[TO BE CONFIRMED]`.

## Expected Deliverables
1. **BPMN 2.0 Process Summary** (Pools, Lanes, Gateways, Transaction boundaries, and `[TO BE CONFIRMED]` open points).
2. **Editable `.drawio` XML file** verified with [scripts/validate_drawio_xml.py](./scripts/validate_drawio_xml.py).
