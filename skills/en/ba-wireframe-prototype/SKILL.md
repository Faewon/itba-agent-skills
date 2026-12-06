---
name: ba-wireframe-prototype
description: >-
  Use when asked for "HTML wireframe", "interactive prototype", "clickable mockup", "low-fi
  wireframe", or "demo screen flow". Generate a self-contained, offline interactive Low-Fidelity
  HTML Wireframe prototype from Screen Specifications (SCR-xx) with a live 5-State UI Switcher
  (Populated/Success, Empty, Loading, Error, Disabled/Read-Only), monochrome architectural
  styling, and inline BA traceability annotations (FR-xx, BR-xx) verified by
  scripts/validate_wireframe_html.py.
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: technical-design
  sdlc_phase: phase-4-technical-design
---

# BA Interactive Low-Fidelity HTML Wireframe Prototype Builder

## Purpose & Context
Turns textual Screen Specifications (`SCR-xx`) into a **single, zero-dependency, offline clickable HTML Wireframe (`wireframe.html`)** that stakeholders can open directly in any browser during elicitation or UAT sign-off meetings.

Unlike high-fidelity colorful UI mockups that derail requirement meetings into debates over brand colors and button shadows, a monochrome Low-Fi HTML prototype with a live **5-State Switcher** (`Success / Empty / Loading / Error / Read-Only`) forces stakeholders to validate field visibility, validation messages, Maker–Checker controls, and error paths before Figma/Frontend begins.

### When NOT to Use (Negative Routing)
- **Writing the full tabular Field Validation Matrix (Regex, MaxLength, DB type, Debounce rules)** → Use `ba-screen-ui-spec` first, then pass `SCR-xx` here.
- **Designing visual brand palettes, design systems, or production React/Tailwind UI polish** → Hand off the signed wireframe to UI/UX Designers or frontend styling skills.

## Input Discovery Gate
Before generating `wireframe.html`, verify:
1. **Target Screen IDs & Channel (`SCR-xx`):** Mobile App (`390px` frame) vs. Ops Web Portal (`1200px` desktop layout).
2. **Fields, Controls & Inline Error Copy:** Required indicators (`*`), masks, and exact `BR-xx` inline error strings.
3. **Role-Driven Read-Only / Disabled Rules:** Which buttons disable for `Viewer` or during Maker–Checker states.

If exact copy or field order is unconfirmed, scaffold from [templates/wireframe-template.html](./templates/wireframe-template.html) and annotate open UX items directly in the wireframe's BA Notes panel as `[TO BE CONFIRMED]`.

## Workflow

1. **Enforce Monochrome Low-Fidelity Discipline:**
   - Follow [assets/wireframe-tokens-config.json](./assets/wireframe-tokens-config.json) and [references/wireframe-lofi-rules.md](./references/wireframe-lofi-rules.md): grayscale canvas (`#F8FAFC`, `#E2E8F0`, `#0F172A`), crisp `1–2px` wire borders, zero decorative gradients, and **zero external CDN links** (`100%` self-contained single HTML file).

2. **Build All 5 Interactive UI States (`data-state`):**
   - Start from [templates/wireframe-template.html](./templates/wireframe-template.html) and populate every required `data-state` panel toggled by the top reviewer toolbar:
     - `data-state="success"` — Populated happy-path form/table with realistic synthetic domain data (never Lorem Ipsum!).
     - `data-state="empty"` — First-time / zero-results state with clear primary CTA.
     - `data-state="loading"` — Skeleton placeholders + disabled submit button (`Submitting...`).
     - `data-state="error"` — Inline field validation errors (`BR-xx`) + top recoverable banner (e.g., partner timeout).
     - `data-state="readonly"` — Disabled controls / Viewer-only / post-submission audit view.
   - Study the worked eKYC Ops Portal walkthrough in [references/worked-example-ekyc-wireframe.md](./references/worked-example-ekyc-wireframe.md).

3. **Embed Inline BA Traceability Callouts:**
   - Include a collapsible or side **BA Spec Notes** panel linking each wireframe section to `SCR-xx`, `FR-xx`, `BR-xx`, and `API-xx` IDs.

4. **Self-Healing HTML Wireframe Validation Loop:**
   - Run [scripts/validate_wireframe_html.py](./scripts/validate_wireframe_html.py) on the generated `.html` file:
     ```bash
     python3 scripts/validate_wireframe_html.py <path-to-wireframe.html>
     ```
   - Fix any missing `data-state` panel, missing `SCR-xx` tag, or forbidden external CDN URL until exit code `0`.

- **Static Config / Schema (`assets/`):** [wireframe-tokens-config.json](./assets/wireframe-tokens-config.json) — Monochrome low-fi CSS tokens, 5 mandatory `data-state` keys & offline policy.

## Anti-Patterns & Guardrails
- **NEVER rely on external CDNs** (`unpkg`, `jsdelivr`, `googleapis`, `cdnjs`)—wireframe prototypes must open cleanly offline on restricted corporate/banking networks.
- **NEVER use Lorem Ipsum placeholder text**—always populate realistic domain fields, numbers, and error strings so stakeholders spot real business gaps.
- **NEVER omit `empty`, `loading`, `error`, or `readonly` states**—building only the populated screen hides 60% of frontend edge cases.
- **NEVER over-style with brand gradients or marketing photography**—keep attention locked on layout hierarchy, fields, and flows.

## Expected Deliverables
1. **Self-Contained Interactive HTML Wireframe (`wireframe.html`)** built from [templates/wireframe-template.html](./templates/wireframe-template.html).
2. **Deterministic Validator Pass (`0` errors)** from [scripts/validate_wireframe_html.py](./scripts/validate_wireframe_html.py).
3. **Next Step Handoff:** Validate prototype with PO/Ops during walkthrough, then hand off finalized `SCR-xx` + `wireframe.html` to UI/UX Designers and `ba-uat-test-suite`.
