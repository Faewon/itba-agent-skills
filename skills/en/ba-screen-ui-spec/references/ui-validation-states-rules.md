# UI/UX Screen Specification Rules: 5 UI States, Validation & Action Guards

This engineering reference standardizes how ITBAs specify frontend screens (`SCR-xx`) across Mobile Apps, Customer Web Portals, and Enterprise Back-Office (`Ops Portal`) consoles.

---

## 1. The 5 Mandatory UI States Framework

Frontend defects cluster heavily around unmodeled non-nominal states. Every `SCR-xx` MUST explicitly document all five states:

| UI State | Trigger Condition | Visual & Behavioral Requirements | Data Retention & Accessibility Rule |
| :--- | :--- | :--- | :--- |
| **1. `Empty`** | First-time visit, zero search matches, or fresh form entry. | Distinguish **Zero-Data Onboarding** (illustration + primary CTA) from **No Filter Results** (*"No transactions match your filter"* + *"Clear Filters"* button). | Focus first interactive input on desktop modals; announce empty region via `aria-live="polite"`. |
| **2. `Loading`** | Initial API query (`GET`), pagination fetch, or `POST/PUT` submission in flight. | Use layout-preserving **Skeleton Shimmers** for initial loads; show inline button spinner + `aria-busy="true"` during form submission; lock inputs to prevent mid-flight edits. | Define timeout threshold (e.g., `10s`) transitioning `Loading -> Error` rather than infinite spinner. |
| **3. `Populated / Success`** | Nominal data returned (`200 OK`) or action succeeded (`201 Created`). | Specify sort order (e.g., `created_at DESC`), page size (`20 rows/page`), thousand separators (`1,250,000 VND`), timestamp format (`DD/MM/YYYY HH:mm GMT+7`), and truncation (`ellipsis` + tooltip). | Preserve scroll position or focus confirmation banner after modal close. |
| **4. `Error`** | Client validation failure, `HTTP 4xx/5xx`, or network disconnect. | **Never clear user-typed form values on error!** Map `400/422` field errors to inline red helper text beneath `[FLD-xx]` and scroll to first invalid field; map `500/503/Offline` to non-blocking banner with **Retry** CTA. | Never expose raw stack traces, SQL errors, or internal microservice hostnames to end users. |
| **5. `Disabled / Read-Only`** | User lacks `Update/Approve` RBAC permission, record is in terminal state (`APPROVED`/`CLOSED`), or step-up lock is active. | Render inputs as non-editable read-only text or disabled controls; hide or disable action buttons with explanatory tooltip (*"You cannot approve a request you initiated — SoD policy"*). | Ensure disabled controls cannot be triggered via browser DevTools (`API-xx` enforces identical server-side check). |

---

## 2. Field Validation Matrix Engineering Rules (`FLD-xx`)

Every column in the **10-Column Field Validation Matrix** prevents a specific class of production defect:

1. **`Field ID` (`FLD-01..`):** Immutable anchor referenced by wireframes, error mappings, and QA test scripts.
2. **`Label`:** Exact UI label text (plus optional unit/currency badge such as `(VND)`).
3. **`Control`:** Concrete widget (`Text Input`, `Numeric Keypad Input`, `Select Dropdown`, `Async Combobox`, `Date Picker`, `OTP 6-Box`, `File Upload Dropzone`, `Toggle Switch`).
4. **`Type`:** Logical data type (`String`, `Digits`, `Decimal`, `ISO Date`, `Boolean`, `Enum`, `Binary File`).
5. **`Mandatory`:** `Yes`, `No`, or `Conditional (when FLD-03 = 'CORPORATE')`.
6. **`Min/Max Length`:** Character count (`min..max`), numeric range (`10,000 .. 100,000,000`), or file size limit (`<= 5 MB`). Must match `VARCHAR(N)` / `DECIMAL` in `ba-erd-data-model`!
7. **`Regex / Format`:**
   - Trim leading/trailing whitespace (`trim()`) before validation unless field is a password.
   - Normalize Unicode (`NFC`) for Vietnamese/multilingual names so composed vs. decomposed diacritics never fail regex checks.
   - Strip formatting masks (spaces, commas,Separators) prior to API serialization.
8. **`Default / Masking`:** Initial value on `Empty` state + display/input masking (e.g., Citizen ID masked `********5678`, amount auto-formatted `1,000,000` as user types, OTP paste auto-fill from SMS/clipboard).
9. **`Editable Rule`:** Lifecycle and role conditions (`Editable in DRAFT; Read-Only when status != DRAFT or role = AUDITOR`).
10. **`Inline Error Message`:** Exact human-readable string per failure mode (`Required`, `Format/Length`, `Business Rule/API 422`).

### Validation Trigger Timing Standard
- **`onChange`:** Input character filtering (e.g., numeric-only keypad), live character counter (`142/200`), and clearing an existing error once valid.
- **`onBlur`:** Format/regex validation (email, phone, Citizen ID) — avoids annoying red errors while the user is still typing character #1.
- **`onSubmit`:** Full-form mandatory sweep + cross-field rules (`End Date >= Start Date`, `Min Amount <= Max Amount`).

---

## 3. Button / Event Action & Double-Submit Protection (`BTN-xx`)

Financial and transactional UIs suffer severe UX and reconciliation bugs when users double-tap on slow mobile 4G networks:
- **Mandatory Debounce & In-Flight Lock:** Every network-triggering button (`POST`, `PUT`, `PATCH`, `DELETE`) must apply a `300 ms` click debounce AND transition immediately to `Loading/Disabled` until a response or client timeout occurs.
- **Idempotency Key Lifecycle:** Generate `Idempotency-Key` (`UUIDv4`) when the user enters the confirmation step (or first clicks Submit). Reuse the *same* key if the user clicks **"Retry"** after a network timeout; generate a *new* key only when the user intentionally edits form payload fields.
- **Destructive & Irreversible Actions:** Any `Reject`, `Delete`, `Freeze Account`, or `Transfer Confirm` action requires an explicit confirmation modal or biometric/OTP step-up challenge, with mandatory reason capture (`FLD-xx`) on back-office rejections.
