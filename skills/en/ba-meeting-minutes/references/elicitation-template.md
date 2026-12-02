# Template: Elicitation Meeting Minutes (MoM) & Confirmation Email

## Part 1: Meeting Minutes Template

```markdown
# ELICITATION MEETING MINUTES (MOM)

- **Project:** <Project Name>
- **Topic:** <Meeting Topic>
- **Date & Time:** <YYYY-MM-DD, HH:MM – HH:MM>
- **Location / Channel:** <[TO BE CONFIRMED] if not specified>
- **Prepared By (BA):** <BA Name>

## 1. Attendees
| No. | Full Name | Role / Department | Notes |
| :-: | :--- | :--- | :--- |
| 1 | | | |

## 2. Key Discussion Summary
### 2.1. Current State & Pain Points (As-Is)
- ...

### 2.2. Requirements & Expectations (To-Be)
- ...

## 3. Confirmed Decisions
| ID | Agreed Decision | Approved By |
| :-: | :--- | :--- |
| `DEC-01` | | |

## 4. Action Items
| No. | Action Item | Owner | Due Date |
| :-: | :--- | :--- | :---: |
| 1 | | | |

## 5. Open Questions & Pending Confirmations
| ID | Unresolved Item / Missing Detail | Target Stakeholder |
| :-: | :--- | :--- |
| `OQ-01` | `[TO BE CONFIRMED]` ... | |
```

## Part 2: Client Confirmation Email Template

```text
Subject: [<Project Name>] Meeting Minutes Confirmation – <YYYY-MM-DD> (<Topic>)

Dear <Stakeholder Name / Team>,

Thank you for joining today's elicitation session. Please find below a summary of confirmed decisions, action items, and open points for your review:

1. Confirmed Decisions:
   - ...
2. Action Items:
   - ...
3. Pending Confirmations:
   - ...

Please reply with any adjustments before <Review Deadline>. If we do not hear back by then, we will treat these minutes as the agreed baseline for the next specification phase.

Best regards,
<BA Name>
```

---

## BABOK v3 Extensions: Item Tracking (BABOK 10.26) & Lessons Learned (10.27)
- **Item Tracking (`10.26`):** Track every unresolved issue, assumption, constraint, or risk (`OQ-xx`, `RSK-xx`, `ASM-xx`) with ID, Summary, Category, Priority, Named Owner, Due Date, and Closure Status until resolved.
- **Lessons Learned (`10.27`):** At phase-gate wrap-up meetings, record what worked well, friction points, and concrete BA process improvements.
