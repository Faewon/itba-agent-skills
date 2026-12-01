# Reference: Specification Review Rubric & Defect Report Template

## 1. Severity Definitions & Sign-Off Verdict

| Severity | Definition | Examples |
| :---: | :--- | :--- |
| **Critical** | Blocks development or causes compliance, security, or runtime failure | Missing `Idempotency Key` on payment API; dead-end State Diagram; orphan Must-Have `FR-xx`; unresolved `[TO BE CONFIRMED]` in sign-off spec |
| **Major** | Causes ambiguity, rework, or QA testability gaps | Vague NFR (*"fast, secure"*); `Trigger` confused with `Pre-Condition`; solid Sequence Flow crossing BPMN Pools; client listed as `Strategy Owner` |
| **Minor** | Formatting, numbering, or clarity polish | Inconsistent step numbering (`4a`/`5b`); missing document version/date metadata |

**Verdict Rule:**
- **PASS:** `0 Critical` AND `<= 2 Major`.
- **FAIL:** `>= 1 Critical` OR `>= 3 Major`.

## 2. Standard Defect Report Template

```markdown
# SPECIFICATION REVIEW REPORT
- **Reviewed Artifacts:** <file list>
- **Verdict:** **PASS / FAIL** (`Critical: X | Major: Y | Minor: Z`)

## Traceability Summary
- Total `FR-xx` defined: ...
- Mapped to `UC-xx` / `US-xx`: ...
- Orphan `FR-xx`: ...
- Unresolved `[TO BE CONFIRMED]`: ...

## Defect Log
| ID | Rule | Severity | Location | Finding | Recommended Fix |
| :-: | :-: | :---: | :--- | :--- | :--- |
| D-01 | `REV-02` | Critical | `brd.md §5` | Missing Idempotency Key on submit API | Add `NFR-04` Idempotency Key (24h TTL) |
```

## 3. Automated Traceability Command
```bash
python3 scripts/audit_spec_traceability.py path/to/spec-folder/
```
