# Worked Example: Digital Banking Retail eKYC Onboarding Elicitation Plan

- **Project Name:** Retail Digital Account Opening & NFC eKYC Upgrade (Phase 1)
- **Version:** `v1.0`
- **Prepared By (BA):** Senior Lead ITBA
- **Target Discovery Window:** `2026-05-04` to `2026-05-12`

---

## 1. Elicitation Objectives & Scope Context
- **Initiative Summary:** Replace manual branch-dependent KYC review with automated OCR + NFC Chip Verification + Liveness Detection on Mobile App, paired with an exception review queue on Ops Portal.
- **Elicitation Objectives:**
  - `EOBJ-01`: Confirm quantified conversion & STP rate targets (`OBJ-01`, `OBJ-02`) and regulatory Circular compliance deadline with Retail Banking Sponsor.
  - `EOBJ-02`: Uncover exact Liveness/NFC confidence score thresholds, AML/PEP screening holds, and Maker-Checker rules with Compliance & KYC Operations.
  - `EOBJ-03`: Verify Core Banking CIF creation API idempotency, National Population DB gateway timeouts, and EOD maintenance behavior with Core IT & InfoSec.
- **Discovery Guardrails:** Corporate/SME multi-signatory onboarding is explicitly **Out-of-Scope** for Phase 1 discovery unless escalated by the Sponsor.

---

## 2. Pre-Interview Document Analysis & Gap Log

| Ref ID | Source Artifact Reviewed | Verified Baseline Fact (`DOC-xx`) | Identified Ambiguity / Contradiction (`GAP-xx`) | Target Role to Clarify |
| :-: | :--- | :--- | :--- | :--- |
| `GAP-01` | Retail Onboarding SOP v3.2 (2024) | Applicants must be Vietnamese citizens aged `>= 18` holding a valid 12-digit Chipped Citizen ID (CCCD). | SOP v3.2 still permits legacy 9-digit CMND cards in Section 4.2, contradicting recent central bank biometric regulations. | Compliance (`OPS-RISK`) |
| `GAP-02` | Q1 Ops Incident Log (`INC-402..489`) | Average manual KYC queue volume is `3,200 cases/day`; current SLA target in SOP is `15 minutes`. | Peak campaign Mondays hit `11,500 cases/day` with 38% SLA breaches, and `142` duplicate CIF tickets occurred during mobile retries. | KYC Ops & Core IT (`OPS-RISK`, `IT-CORE`) |
| `GAP-03` | Core Banking CIF API Spec v1.8 | `POST /core/v1/cif` creates retail customer profile and CASA account synchronously. | Spec documents no `Idempotency-Key` header and lists an EOD batch lock window (`[TO BE CONFIRMED]` exact start/end minutes). | Core Banking IT (`IT-CORE`) |
| `GAP-04` | Project Charter Draft v0.4 | Target Straight-Through Processing (STP) rate listed as `>= 85%`. | Unclear whether daily transaction tier limits differ between NFC-verified accounts vs. OCR-only fallback accounts (`[TO BE CONFIRMED]`). | Product Sponsor & Risk (`EXEC`, `OPS-RISK`) |

---

## 3. Stakeholder & Elicitation Session Schedule

| Session ID | BABOK Technique | Target Participants & Persona | Duration & Format | Primary Focus & Linked Gaps |
| :-: | :--- | :--- | :--- | :--- |
| `SES-01` | Structured 1-on-1 Interview | Head of Digital Retail Banking (`EXEC`) | 45 min (In-person) | Lock KPI baselines, regulatory deadline, NFC-mandatory vs. fallback policy (`GAP-04`), MVP cut-line. |
| `SES-02` | Process Observation (Shadowing) | 2 Senior KYC Makers + 1 Checker (`OPS-RISK`) | 60 min (Ops Floor) | Observe live review queue, rejection reason selection, side-by-side photo inspection, and Excel tracking habits (`GAP-02`). |
| `SES-03` | Structured Small-Group Interview | AML/Compliance Manager + KYC Ops Lead (`OPS-RISK`) | 60 min (Hybrid) | Define score bands (Auto-Approve / Manual Queue / Auto-Reject), PEP/Watchlist holds, Maker-Checker triggers (`GAP-01`, `GAP-04`). |
| `SES-04` | Interface Analysis & Tech Interview | Core Banking Lead + eKYC Vendor SA + InfoSec (`IT-CORE`) | 60 min (Online) | Audit CIF API idempotency, NFC signature verification, PII encryption, and Core EOD queueing (`GAP-02`, `GAP-03`). |
| `SES-05` | Facilitated Alignment Workshop | Product Owner, Compliance, KYC Ops Lead, Core IT Lead | 90 min (War Room) | Resolve conflicts between STP conversion goals (`EXEC`) and strict NFC/liveness thresholds (`OPS-RISK`). |

---

## 4. Role-Segmented Interview Question Bank (`Q-xx`)

| Question ID | Target Persona / Role | Linked Gap | Open / Scenario-Based Primary Question | Conditional Follow-Up Probe |
| :-: | :--- | :-: | :--- | :--- |
| `Q-01` | Sponsor / Executive (`EXEC`) | `GAP-04` | How is the current onboarding funnel drop-off measured from ID capture to first funded CASA transaction, and what 90-day target defines Phase 1 success? | Which user segment contributes the highest abandonment today (non-NFC devices or manual review wait time)? |
| `Q-02` | Sponsor / Executive (`EXEC`) | `GAP-04` | When an applicant's phone lacks an NFC reader or NFC chip reading fails 3 times, what business policy should govern fallback versus branch referral? | If Compliance restricts OCR-only fallback to lower daily transfer limits, what tier cap keeps the product commercially viable? |
| `Q-03` | Sponsor / Executive (`EXEC`) | — | If integration constraints require deferring 20% of requested scope to hit the regulatory deadline, which capabilities are strictly non-negotiable for Day 1? | Who holds final tie-breaking authority when Product conversion targets conflict with Risk threshold rules? |
| `Q-04` | Compliance & Risk (`OPS-RISK`) | `GAP-01` | Which identity document types are legally permissible under the latest biometric circular, and how must expired or damaged chipped IDs be rejected? | How many days prior to ID expiration must the system block onboarding or trigger post-onboarding re-verification? |
| `Q-05` | KYC Operations Lead (`OPS-RISK`) | `GAP-02` | Walk me through what happens step by step when OCR data mismatches the NFC chip payload or Liveness confidence falls into the grey zone. | Which exact fields are Operators allowed to correct manually, and which mismatches mandate an immediate hard rejection? |
| `Q-06` | Compliance & Risk (`OPS-RISK`) | `GAP-04` | Under what risk conditions (PEP match, fuzzy sanctions hit, borderline face match, high-risk occupation) is Maker-Checker dual approval mandatory? | What audit evidence (timestamps, reason codes, masked snapshots) must be retained for central bank inspection, and for how many years? |
| `Q-07` | KYC Operations Lead (`OPS-RISK`) | `GAP-02` | During campaign spikes of 11,000+ daily applications, how does your team prioritize the manual queue, and what customer communication fires when the 15-minute SLA is breached? | Why do operators currently maintain external spreadsheets alongside the Ops Portal, and what queue filters are missing? |
| `Q-08` | Core Banking IT (`IT-CORE`) | `GAP-02`, `GAP-03` | What caused the 142 duplicate CIF creation incidents in Q1, and how does `/core/v1/cif` currently deduplicate retries by National ID + request token? | If Core Banking lacks native idempotency keys today, where in the middleware layer can atomic deduplication lock on `national_id`? |
| `Q-09` | Core Banking IT (`IT-CORE`) | `GAP-03` | What is the exact Core Banking EOD cut-off window (including month-end/year-end extensions), and how should approved eKYC requests behave during that lock? | Can CIF reservation succeed asynchronously with deferred CASA account activation once EOD finishes, and what status sees the user? |
| `Q-10` | InfoSec & eKYC SA (`IT-CORE`) | — | How are raw biometric face videos, NFC SOD cryptographic signatures, and unmasked ID images encrypted in transit/at rest and purged or masked for Ops viewers? | What rate-limiting and replay-attack protections guard the public liveness upload endpoint against emulator injection? |

---

## 5. Session Logistics & Readiness Checklist
- [x] Pre-read brief (`GAP-01..04`) and session-specific questions distributed `24 hours` prior to each slot.
- [x] Screen-recording / note-taking consent protocol confirmed with KYC Operations floor supervisor for `SES-02`.
- [x] Parking Lot board prepared for `SES-05` to capture Phase 2 requests without derailing Phase 1 scope.
- [x] Post-session MoM turnaround SLA set to `24 business hours` (handoff to `ba-meeting-minutes`).
