---
name: ba-meeting-minutes
description: >-
  Trigger on raw notes or transcripts ("meeting minutes", "MoM", "confirmation email", "biên bản
  họp", "tổng hợp khảo sát"). Convert raw elicitation notes or meeting transcripts into
  auditable ITBA Meeting Minutes (MoM) with attendees, As-Is/To-Be summary, DEC-xx confirmed
  decisions, tracked action items (named owner + concrete deadline), OQ-xx open questions, and a
  client confirmation email.
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: discovery-elicitation
  sdlc_phase: phase-1-initiation
---

# BA Elicitation Meeting Minutes & Confirmation Email

## Purpose & Context
Standardizes raw discovery notes or workshop transcripts into an auditable **Meeting Minutes (MoM)** record and **Client Confirmation Email** that serve as the contractual baseline for downstream GAP Analysis and BRD authoring—without losing decisions, owners, deadlines, or unresolved questions.

### Bundled Resources (5-Component Kit)
- **Output Template:** [templates/mom-template.md](./templates/mom-template.md)
- **Authoring Structure & Email Guide:** [references/elicitation-template.md](./references/elicitation-template.md)
- **Worked Raw-Notes-to-MoM Example:** [references/worked-example-mom.md](./references/worked-example-mom.md)
- **Deterministic Validator:** [scripts/validate_mom.py](./scripts/validate_mom.py)

## When NOT to Use (Negative Routing)
- **Do NOT use** *before* a meeting to design interview questionnaires or workshop agendas → use `ba-elicitation-plan`.
- **Do NOT use** to map project stakeholders on a Power–Interest Matrix or charter overall project scope → use `ba-stakeholder-scope`.
- **Do NOT use** to author formal Business Rules (`BR-xx`), Functional Requirements (`FR-xx`), or quantified NFRs (`NFR-xx`) → use `ba-brd-writer`.
- **Do NOT use** to perform 5-dimension As-Is/To-Be GAP matrices or OOA domain object modeling → use `ba-gap-ooa`.

## Workflow

1. **Extract Administrative Metadata:**
   - Capture Project name, meeting topic, date/time, format/channel (online/onsite), and attendees (`Full Name + Role`).
   - Mark any missing metadata as `[TO BE CONFIRMED]` — **never fabricate facts, attendees, or timestamps**.

2. **Separate Raw Notes into 4 Strict Buckets (using [templates/mom-template.md](./templates/mom-template.md)):**
   - **Current State & Pain Points (As-Is):** Existing bottlenecks and manual workarounds reported by stakeholders.
   - **Requirements & Expectations (To-Be):** Desired capabilities—explicitly tag unapproved ideas as *(Proposal — pending confirmation)*.
   - **Confirmed Decisions (`DEC-01..`):** Only items explicitly agreed upon during the meeting.
   - **Open Questions (`OQ-01..`):** Any undecided policy, stakeholder hesitation, or missing detail tagged with `[TO BE CONFIRMED]`.

3. **Build a Trackable `Action Items` Table:**
   - Include all 4 columns: `No. | Action Item | Owner | Due Date`.
   - Every row must name a specific `Owner` and concrete `Due Date` (`YYYY-MM-DD` / explicit calendar date); if missing from raw notes, mark `[TO BE CONFIRMED]`.

4. **Draft the Client Confirmation Email:**
   - Concise, professional recap of `DEC-xx`, Action Items, and `OQ-xx` following [references/elicitation-template.md](./references/elicitation-template.md).
   - Include an explicit baseline review window (default: *"Please share any corrections within 24–48 business hours; otherwise, we will proceed with this record as our agreed baseline"*).

5. **Deterministic Validation Loop:**
   - When writing the MoM to a Markdown file, validate it before delivery:
     ```bash
     python3 ./scripts/validate_mom.py <path/to/meeting-minutes.md>
     ```
   - Resolve any missing `DEC-xx` / `OQ-xx` IDs, unnamed owners, vague deadlines, or missing email sections until exit code is `0`.

- **Static Config / Schema (`assets/`):** [mom-governance-config.json](./assets/mom-governance-config.json) — MoM ID prefixes, status enums & anti-vague-deadline config.

## Anti-Patterns & Guardrails
- **NEVER hallucinate unstated agreements:** If raw notes say *"Online prepayment: Lan hasn't decided"*, place it in **Open Questions (`OQ-xx`)** with `[TO BE CONFIRMED]`—never write *"System supports prepayment"*.
- **NEVER mix tentative proposals into Confirmed Decisions (`DEC-xx`):** Blurring proposals and decisions is the #1 root cause of scope creep.
- **NEVER leave Action Items ownerless or vaguely assigned** (e.g., *"IT team to check"*) without a named person or `[TO BE CONFIRMED]`.
- **NEVER accept vague deadlines** like `ASAP`, `soon`, or `next week` without a concrete date or `[TO BE CONFIRMED]`.

## Expected Deliverables
1. **Structured Meeting Minutes (MoM)** adhering to [templates/mom-template.md](./templates/mom-template.md) and verified by [scripts/validate_mom.py](./scripts/validate_mom.py).
2. **Client Confirmation Email Draft** ready to send.
3. **Next Step Handoff:** Feed confirmed `DEC-xx` items into `ba-gap-ooa` or `ba-brd-writer`.
