---
name: ba-bpmn-architect
description: >-
  Design BPMN 2.0 business process diagrams (White-box vs. Black-box Pools, Swimlanes, Sequence vs.
  Message Flows, Transactions, and balanced Gateways) and export editable Draw.io (.drawio mxGraphModel XML)
  files verified by scripts/validate_drawio_xml.py. Use when asked for "BPMN", "process flow",
  "swimlane diagram", "drawio XML", or "workflow diagram".
---

# BA BPMN 2.0 Architect (Editable Draw.io XML)

## Purpose & Context
Converts textual process descriptions or BRDs into **BPMN 2.0 compliant** process models with clean Pool/Lane separation and produces **editable `.drawio` (`mxGraphModel`) XML** files that open directly in Draw.io or VS Code (`hediet.vscode-drawio`) without broken geometry or dangling arrows.

Refer to [references/bpmn-drawio-rules.md](./references/bpmn-drawio-rules.md) for BPMN 2.0 notation rules, White-box vs. Black-box Pool separation, and the required `mxGraphModel` XML skeleton.

## Workflow

1. **Identify Pools & Swimlanes (White-box vs. Black-box):**
   - Use a **White-box Pool** with internal Lanes for the system/organization under our control (e.g., `Customer`, `Mobile App`, `Ops Portal — Verify`, `Ops Portal — Approve`).
   - Use a **Black-box Pool** (collapsed rectangle, no internal tasks shown) for external third parties/systems (e.g., `National ID / OCR Vendor`, `Core Banking`, `SMS Gateway`).

2. **Model BPMN 2.0 Control Flow & Transactions:**
   - Start with explicit Start Event, end every path with an End Event.
   - Use **Solid Sequence Flows** strictly *within* the same Pool; use **Dashed Message Flows** strictly *between* different Pools.
   - Wrap atomic all-or-nothing financial steps (e.g., *Debit + Credit + Allocate Account*) in a **Transaction Subprocess** with Cancel/Compensation handling.
   - Balance every split Gateway (`XOR` / `AND`) with a matching merge Gateway to avoid token deadlocks.

3. **Generate Valid `.drawio` (`mxGraphModel`) XML:**
   - Always include required root cells `<mxCell id="0"/>` and `<mxCell id="1" parent="0"/>`.
   - Ensure globally unique `id` attributes, explicit `<mxGeometry x="..." y="..." width="..." height="..." as="geometry"/>` on every vertex, and valid `source` / `target` IDs on every edge.

4. **Self-Healing Validation Loop:**
   - Run `python3 scripts/validate_drawio_xml.py <output.drawio>`.
   - If any XML error, duplicate ID, missing geometry, or dangling edge is reported, fix the XML and re-run until exit code `0`.

## Anti-Patterns & Guardrails
- **NEVER draw solid Sequence Flows crossing Pool boundaries:** Cross-pool communication must always be a dashed **Message Flow**.
- **NEVER leave an unmerged Parallel Gateway (`AND`)** or an orphan task with no outgoing path to an End Event (causes BPMN token deadlocks).
- **NEVER draw internal tasks inside an external partner's Black-box Pool** if we do not own or specify their internal workflow.
- **NEVER ship unvalidated `.drawio` XML** missing `<mxCell id="0"/>`, `<mxCell id="1" parent="0"/>`, or `<mxGeometry>` tags.

## Expected Deliverables
1. **BPMN 2.0 Process Summary** (Pools, Lanes, Gateways, Transaction boundaries, and `[TO BE CONFIRMED]` points).
2. **Editable `.drawio` XML file** verified with `scripts/validate_drawio_xml.py`.
