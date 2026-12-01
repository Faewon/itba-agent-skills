# SCREEN & UI SPECIFICATION (`SCR-xx`)

- **Screen ID & Name:** `SCR-01` — `<Screen Title>`
- **Channel & Viewport:** `<Mobile iOS/Android | Responsive Web | Ops Portal Desktop 1440px>`
- **Route / URL Path:** `</module/screen-path>`
- **Upstream Traceability:** `UC-01`, `SYS-01`, `BR-01`
- **Authorized Roles:** `<Customer / Maker / Checker / Viewer>`

---

## 1. Structural ASCII Wireframe

```text
+------------------------------------------------------------------+
| [BTN-01: < Back]       <Screen Heading>          [Status Badge]  |
+------------------------------------------------------------------+
|  [Alert / Notification Banner Zone]                              |
|                                                                  |
|  <Field 1 Label> *                 <Field 2 Label> *             |
|  [ FLD-01: Text Input          ]   [ FLD-02: Amount Input VND ]  |
|                                                                  |
|  <Field 3 Label>                                                 |
|  [ FLD-03: Dropdown / Selector                             v ]   |
|                                                                  |
|  [ ] [FLD-04] <Attestation / Confirmation Checkbox>              |
+------------------------------------------------------------------+
|  [BTN-02: Cancel / Reset]          [BTN-03: Primary Submit CTA]  |
+------------------------------------------------------------------+
```

---

## 2. Five Mandatory UI States

1. **`Empty` State (Initial / Zero Data):**
   - Render blank form defaults (`FLD-01..04`) or empty-state illustration with primary onboarding prompt when list has `0` records.
2. **`Loading` State (Skeleton / In-Flight):**
   - Initial `GET` renders layout-preserving skeleton shimmers; `POST` submission locks inputs and renders inline spinner inside `BTN-03` (`timeout = 10,000 ms`).
3. **`Populated / Success` State (Nominal):**
   - Display formatted values (thousand separators, `DD/MM/YYYY HH:mm` local time) and show confirmation toast before routing to target `SCR-xx`.
4. **`Error` State (Inline Field, Business & Network Failure):**
   - Retain all user-typed form values; highlight invalid `FLD-xx` in red with inline error text and scroll to first error; show non-blocking Retry banner on `HTTP 503/504` or offline disconnect.
5. **`Disabled / Read-Only` State (Permission / Lifecycle Locked):**
   - Render controls read-only and disable `BTN-03` with explanatory tooltip when record status is finalized or user role lacks edit permission; mask sensitive PII fields (`********1234`).

---

## 3. Field Validation Matrix (`FLD-xx`)

| Field ID | Label | Control | Type | Mandatory | Min/Max Length | Regex / Format | Default / Masking | Editable Rule | Inline Error Message |
| :-: | :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- | :--- |
| `FLD-01` | Recipient Account | Text Input | Digits | Yes | `8..19` chars | `^\d{8,19}$` (`trim()`, strip spaces) | Empty `""` | Editable in `DRAFT` | `"Enter a valid 8–19 digit account number."` |
| `FLD-02` | Transfer Amount (VND) | Numeric Input | Decimal | Yes | `10,000 .. 100,000,000` | Integer VND `^[1-9]\d{4,8}$` | Empty; live comma mask `1,000,000` | Editable in `DRAFT` | `"Enter an amount between 10,000 and 100,000,000 VND."` |
| `FLD-03` | Transfer Category | Select Dropdown | Enum | No | `1` option | `LIVING \| BILL \| OTHER` | `OTHER` | Editable in `DRAFT` | `"Select a valid transfer category."` |
| `FLD-04` | Terms Confirmation | Checkbox | Boolean | Yes | `true` | Must equal `true` | `false` (unchecked) | Editable in `DRAFT` | `"Please confirm transaction details before continuing."` |

---

## 4. Button & Event Action Table (`BTN-xx`)

| Action ID | Control & Label | Event | Client Pre-Check | Debounce & Double-Click Protection | Target `UC-xx` / `API-xx` | Resulting Navigation / UI Feedback |
| :-: | :--- | :---: | :--- | :--- | :--- | :--- |
| `BTN-01` | `< Back` Button | Click / Tap | Prompt discard confirmation if form is dirty | `300 ms` debounce | `UC-01` | Navigate back to previous screen |
| `BTN-02` | `Reset` Secondary Button | Click / Tap | Confirm reset modal | `300 ms` debounce | Client state reset | Restore `Empty` state defaults |
| `BTN-03` | `Continue` Primary CTA | Click / Tap | All mandatory `FLD-01..04` valid; attach `Idempotency-Key` | `500 ms` debounce + immediate spinner lock until API completes | `UC-01`, `API-01` (`POST /v1/transfers/prepare`) | `200 OK` → `SCR-02` (OTP Step-Up); `422/503` → `Error` state |

---

## 5. Accessibility, Security & Open Copy Notes
- **Security & Privacy:** Disable OS screenshot/screen-recording overlay on sensitive OTP/PII screens where supported; mask account/ID values when app enters background switcher.
- **Open UX / Copy Items:** `<Document any pending legal wording or localization items>`
