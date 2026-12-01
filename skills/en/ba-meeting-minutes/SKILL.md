---
name: ba-meeting-minutes
description: >-
  Convert raw elicitation notes or meeting transcripts into structured ITBA Meeting Minutes (MoM)
  containing attendees, As-Is/To-Be summary, confirmed decisions, tracked action items (owner + deadline),
  open questions [TO BE CONFIRMED], and a client confirmation email. Use when the user shares raw notes
  or transcripts and asks for "meeting minutes", "MoM", "elicitation summary", or "confirmation email".
---

# BA Elicitation Meeting Minutes & Confirmation Email

## Purpose & Context
Standardizes raw discovery notes into an auditable **Meeting Minutes (MoM)** record that serves as the contractual baseline for downstream BRD and specification work—without losing decisions, owners, or unresolved questions.

Refer to the standard template in [references/elicitation-template.md](./references/elicitation-template.md) and the full raw-notes-to-MoM example in [references/worked-example-mom.md](./references/worked-example-mom.md).

## Workflow

1. **Extract Administrative Metadata:**
   - Project name, meeting topic, date/time, format (online/onsite), attendees (Name + Role).
   - Mark any missing metadata as `[TO BE CONFIRMED]` — **never fabricate facts**.

2. **Separate Raw Notes into 4 Strict Buckets:**
   - **Current State & Pain Points (As-Is):** Existing bottlenecks reported by stakeholders.
   - **Requests & Expectations (To-Be):** Desired capabilities (explicitly distinguish proposals from approved items).
   - **Confirmed Decisions (`DEC-xx`):** Only items explicitly agreed upon during the meeting.
   - **Open Questions (`OQ-xx`):** Any undecided topic, hesitation, or missing policy.

3. **Build a Trackable `Action Items` Table:**
   - Include 4 columns: `No. | Action Item | Owner | Due Date`.
   - If owner or due date is missing from the raw notes, mark `[TO BE CONFIRMED]`.

4. **Draft a Client Confirmation Email:**
   - Concise, professional, stating a clear review window (default: *"Please share any corrections within 24–48 business hours; otherwise, we will proceed with this record as our baseline"*).
   - Follow the structure in [references/elicitation-template.md](./references/elicitation-template.md).

## Anti-Patterns & Guardrails
- **NEVER hallucinate unstated agreements:** If notes say *"Prepayment: Lan hasn't decided"*, place it in **Open Questions (`OQ-xx`)**—never write *"System supports prepayment"*.
- **NEVER mix tentative proposals into Confirmed Decisions (`DEC-xx`):** Blurring this boundary is the #1 root cause of scope creep.
- **NEVER leave Action Items ownerless** (e.g., *"IT team to check"*) without a specific person or `[TO BE CONFIRMED]`.

## Expected Deliverables
1. **Structured Meeting Minutes (MoM)** following [references/elicitation-template.md](./references/elicitation-template.md).
2. **Client Confirmation Email** ready to send.
3. **Next Step Handoff:** Feed confirmed `DEC-xx` items into `ba-gap-ooa` or `ba-brd-writer`.
