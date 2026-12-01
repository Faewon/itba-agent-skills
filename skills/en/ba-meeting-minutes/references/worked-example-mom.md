# Worked Example: Raw Notes → Structured MoM & Confirmation Email

## 1. Input (Raw Notes)
```text
Discovery call – Medi Clinic – Nov 15, 9:00-10:00
Attendees: Lan (Clinic Manager), Tu (IT), Hung (BA)
- Currently patients book by phone; peak hours lines are busy, patients drop off
- Want patients to pick doctor + time slot online
- SMS reminder 1 day prior? -> Tu to check SMS gateway cost, due Nov 20
- Online prepayment: Lan undecided
- Agreed: Phase 1 Web only, Mobile App later
- Hung to send draft BRD by Nov 25
```

## 2. Output (Structured MoM — Zero Hallucination)

### ELICITATION MEETING MINUTES (MOM)
- **Project:** Medi Clinic Online Appointment Booking
- **Topic:** Initial Requirements Elicitation (Phase 1)
- **Date & Time:** Nov 15, 09:00 – 10:00
- **Location / Channel:** `[TO BE CONFIRMED]`
- **Prepared By (BA):** Hung (BA)

#### 1. Attendees
| No. | Full Name | Role / Department |
| :-: | :--- | :--- |
| 1 | Lan | Clinic Manager |
| 2 | Tu | IT Department |
| 3 | Hung | Business Analyst (BA) |

#### 2. Key Discussion Summary
- **Current State (As-Is):** Appointments are booked via phone; busy lines during peak hours cause patient drop-offs.
- **Desired State (To-Be):**
  - Enable patients to select a doctor and available time slot online.
  - Proposed SMS appointment reminder 1 day in advance *(pending cost evaluation)*.

#### 3. Confirmed Decisions
| ID | Agreed Decision | Approved By |
| :-: | :--- | :--- |
| `DEC-01` | Phase 1 will be delivered as a **Web application**; Mobile App is deferred to a later phase. | Lan (`[TO BE CONFIRMED]` if executive sign-off is required) |

#### 4. Action Items
| No. | Action Item | Owner | Due Date |
| :-: | :--- | :--- | :---: |
| 1 | Evaluate SMS gateway pricing for appointment reminders | Tu (IT) | Nov 20 |
| 2 | Deliver draft BRD for review | Hung (BA) | Nov 25 |

#### 5. Open Questions & Pending Confirmations
| ID | Unresolved Item / Missing Detail | Target Stakeholder |
| :-: | :--- | :--- |
| `OQ-01` | `[TO BE CONFIRMED]` Will Phase 1 require **online prepayment** during booking? | Lan |
| `OQ-02` | `[TO BE CONFIRMED]` Pending SMS pricing, will SMS reminders be included in Phase 1 scope? | Lan, Tu |
| `OQ-03` | `[TO BE CONFIRMED]` What are the cancellation/rescheduling cutoffs and max bookings per slot? | Lan |

#### 6. Client Confirmation Email Draft
- **Subject:** `[Medi Clinic Online Booking] Meeting Minutes Confirmation – Nov 15 (Phase 1 Elicitation)`
- **Body:**
  > Dear Ms. Lan and Mr. Tu,
  >
  > Thank you for joining today's elicitation session. Please find below a summary of our confirmed decision, action items, and open points:
  > - **Confirmed Decision (`DEC-01`):** Phase 1 will launch on Web only; Mobile App is deferred to a future phase.
  > - **Action Items:** Mr. Tu to share SMS gateway pricing by **Nov 20**; Hung (BA) to circulate the draft BRD by **Nov 25**.
  > - **Pending Confirmations (`OQ-01`..`OQ-03`):** Decision on online prepayment, Phase 1 SMS inclusion, and cancellation/slot capacity rules.
  >
  > Please reply with any corrections within **48 business hours**; otherwise, we will proceed with these minutes as our agreed baseline for the draft BRD.
  >
  > Best regards,
  > Hung (Business Analyst)
