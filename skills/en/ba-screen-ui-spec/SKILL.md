---
name: ba-screen-ui-spec
description: >-
  Specify developer-ready UI/UX Screen Specifications (SCR-xx) featuring ASCII/Markdown
  wireframe layouts, all 5 mandatory UI states (Empty, Loading, Populated/Success, Error,
  Disabled/Read-Only), exhaustive 10-column Field Validation Matrices (mandatory rules,
  min/max length, regex/format, PII masking, inline error copy), and Button/Event Action
  tables with double-click debounce and UC-xx/API-xx bindings. Trigger when users ask for
  "screen spec", "UI spec", "field validation matrix", "wireframe specification", or "SCR-xx".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: technical-design
  sdlc_phase: phase-4-technical-design
---

# BA Screen & UI Specification Architect (`SCR-xx`)

## Purpose & Context
Eliminates frontend guesswork and QA rework by translating Use Cases (`UC-xx`), User Stories (`US-xx`), and System Specs (`SYS-xx`) into deterministic **UI/UX Screen Specifications (`SCR-xx`)**. Every screen specification pairs a structural wireframe with all **5 UI States**, a **10-column Field Validation Matrix**, and an **Event/Button Action Table** explicitly wired to backend contracts (`API-xx`) and anti-double-submit protections.

### When NOT to Use (Negative Routing)
- **Actor-system conversational flows without field-level UI controls:** Route to `ba-usecase-spec`.
- **High-level business scope, KPIs, or MoSCoW feature lists:** Route to `ba-brd-writer`.
- **Backend calculation engines, EOD cron jobs (`CRON-xx`), or RTO/RPO targets:** Route to `ba-srs-writer`.
- **Role-level CRUD/Approve permission matrices across portals or WORM audit schemas:** Route to `ba-rbac-audit-spec`.
- **Backend OpenAPI 3.1 payloads, HTTP error catalogs, and sequence diagrams:** Route to `ba-api-integration-spec`.
- **3NF database tables and column-level encryption dictionaries:** Route to `ba-erd-data-model`.

## Input Discovery Gate
Before specifying `SCR-xx` screens, inspect upstream artifacts for:
1. **Channel & Viewport Target:** Mobile Native (`iOS/Android`), Responsive Web, or Internal Back-Office (`Ops Portal` desktop table-heavy layout).
2. **Upstream Traceability:** Linked `UC-xx`, `SYS-xx`, `BR-xx`, and downstream `API-xx` endpoints.
3. **Domain Field Constraints:** Official character limits, National ID / IBAN / phone formats, currency input formatting, PII masking rules, and localization languages.
4. **Role & Editability Rules:** Which fields lock after approval or depend on user permission scope.

**Zero-Hallucination Rule:** Never invent regulatory regex rules (e.g., tax codes, bank account lengths) or legal consent copy when unverified. Build the full specification using [templates/screen-spec-template.md](./templates/screen-spec-template.md) and tag uncertain rules or copy strings as `[TO BE CONFIRMED]`.

## Workflow

1. **Assign `SCR-xx` Metadata & Render Structural ASCII Wireframe:**
   - Initialize from [templates/screen-spec-template.md](./templates/screen-spec-template.md) and follow the engineering standards in [references/ui-validation-states-rules.md](./references/ui-validation-states-rules.md).
   - Draw a clean **ASCII / Markdown Box Wireframe** labeling every visual zone (`Header`, `Stepper`, `Form Body`, `Sticky CTA Bar`, `Modal/Drawer`) with `[FLD-xx]` and `[BTN-xx]` anchors.
   - Why: Figma mockups show only the "happy populated screen" at a single resolution; text-based structural anchors bind visual components 1:1 to validation and API rows in Git-diffable Markdown.

2. **Define All 5 Mandatory UI States per Screen:**
   - Every `SCR-xx` MUST explicitly specify behavior for all 5 states:
     1. **`Empty` (Initial / Zero-Data State):** Blank form defaults or zero-record illustration + primary onboarding CTA.
     2. **`Loading` (Skeleton / In-Flight State):** Shimmer skeletons for initial fetch; button spinner + input lock during submission (`> 200 ms`).
     3. **`Populated / Success` (Nominal State):** Data formatting (thousand separators, timezone conversion, pagination/infinite scroll, toast confirmation).
     4. **`Error` (Field, Banner & Network Failure State):** Inline red helper text below invalid fields, non-destructive form retention on `HTTP 422/500`, and retry banner on offline/timeout.
     5. **`Disabled / Read-Only` (Permission or Lifecycle Locked State):** Visual grey-out, hidden/disabled CTA tooltip reason (e.g., *"Pending Checker Approval"*), and masked PII view.

3. **Author the 10-Column Field Validation Matrix (`FLD-xx`):**
   - Document every visible or hidden-computed control with exact columns:
     `Field ID | Label | Control | Type | Mandatory | Min/Max Length | Regex/Format | Default/Masking | Editable Rule | Inline Error Message`
   - Why: Specifying *validation trigger timing* (`onBlur` vs. `onChange` vs. `onSubmit`), whitespace trimming (`trim()`), paste sanitization, and exact user-facing error copy prevents inconsistent client-vs-server rejections.

4. **Specify the Button / Event Action Table (`BTN-xx`):**
   - For every interactive trigger (`Button`, `Link`, `Toggle`, `Row Action`, `Pull-to-Refresh`), define:
     - **Pre-Action Client Check:** Form dirty/valid check, confirmation modal for destructive actions.
     - **Debounce & Double-Submit Guard:** Mandatory `300–500 ms` debounce + immediate button disable until `API-xx` resolves (vital for payment/OTP/submission buttons).
     - **Target Binding & Navigation:** Invoked `UC-xx` / `API-xx` contract and post-success / post-error `SCR-xx` route.
   - Consult [references/worked-example-ekyc-screen.md](./references/worked-example-ekyc-screen.md) for a complete FinTech eKYC Review Screen example.

5. **Validate Screen Spec Completeness:**
   - Run [scripts/validate_screen_spec.py](./scripts/validate_screen_spec.py) on the generated Markdown file to verify `SCR-xx` identifiers, all 5 UI states, mandatory Field Validation Matrix columns, and Button/Action bindings.

- **Static Config / Schema (`assets/`):** [field-validation-presets.json](./assets/field-validation-presets.json) — Reusable UI field regex, mask & 5-state presets config.

## Anti-Patterns & Guardrails
- **NEVER ship a "Happy-Path Only" screen spec:** Omitting `Empty`, `Loading`, `Error`, or `Disabled/Read-Only` states forces frontend developers to improvise UX during bug triage.
- **NEVER write `"Invalid input"` as an inline error message:** Write actionable, field-specific copy (e.g., *"Enter a valid 12-digit Citizen ID number"*).
- **NEVER rely on client-side validation alone for security:** Explicitly note that every `FLD-xx` constraint is mirrored server-side in `API-xx`.
- **NEVER leave financial or state-changing CTA buttons without double-click protection:** Always require button lock + spinner + backend `Idempotency-Key` handoff.
- **NEVER display unmasked sensitive PII by default on Ops screens:** Mask National IDs (`********1234`), cards (`4111 **** **** 1234`), and phones unless an audited *"Reveal"* action is triggered.

## Expected Deliverables
1. **Screen Specification Document (`SCR-xx`)** adhering to [templates/screen-spec-template.md](./templates/screen-spec-template.md) and passing [scripts/validate_screen_spec.py](./scripts/validate_screen_spec.py).
2. **Traceability & Open UX Copy Log (`[TO BE CONFIRMED]`)**.
3. **Downstream Handoff:**
   - Backend endpoint payload & error code alignment → `ba-api-integration-spec`
   - Role visibility, field-level PII reveal & Maker–Checker buttons → `ba-rbac-audit-spec`
   - Persisted column lengths & data types → `ba-erd-data-model`
