# Worked Example: `SCR-04` — eKYC Identity Confirmation & Liveness Submit Screen

This worked example illustrates a complete, developer-ready Mobile App Screen Specification (`SCR-04`) for a Digital Banking eKYC flow passing `validate_screen_spec.py`.

---

## 1. Screen Metadata & Upstream Traceability
- **Screen ID & Title:** `SCR-04` — Review Extracted Citizen ID & Confirm eKYC Submission
- **Channel & Viewport:** Mobile App (`iOS 16+ / Android 12+`, `360x800` to `430x932 pt`)
- **Route / Deep Link:** `/onboarding/ekyc/review`
- **Upstream Links:** `UC-03` (Verify Citizen ID), `SYS-02` & `SYS-03` (`SRS-EKYC-v1.0`), `BR-01` (Age `>= 18`), `BR-03` (OCR Confidence)
- **Authorized Actor:** Prospective Retail Customer (`OTP_VERIFIED` onboarding session)

---

## 2. Structural ASCII Wireframe

```text
+------------------------------------------------------+
| [BTN-01: < Back]   Verify Your Identity    Step 3/4  |
| [=================>                        ] 75%     |
+------------------------------------------------------+
|  [Banner Zone: OCR Confidence / Error Alert]         |
|                                                      |
|  +----------------------+  +----------------------+  |
|  | ID Front Thumbnail   |  | Liveness Selfie      |  |
|  | [BTN-02: Retake ID]  |  | Status: VERIFIED     |  |
|  +----------------------+  +----------------------+  |
|                                                      |
|  Citizen ID Number (CCCD) *                          |
|  [ FLD-01: 079095001234                       🔒 ]   |
|                                                      |
|  Full Legal Name *                                   |
|  [ FLD-02: NGUYEN VAN AN                         ]   |
|                                                      |
|  Date of Birth *             Gender *                |
|  [ FLD-03: 15/08/1995 📅 ]   [ FLD-04: Male    v ]   |
|                                                      |
|  Permanent Residential Address *                     |
|  [ FLD-05: 12 Le Loi, Ben Nghe, District 1, HCMC ]   |
|                                                      |
|  Referral Code (Optional)                            |
|  [ FLD-06:                                       ]   |
|                                                      |
|  [x] [FLD-07] I confirm my details match my chip ID  |
|      and agree to the Digital Account Terms.         |
+------------------------------------------------------+
|  [       BTN-03: Confirm & Open Account          ]   |
+------------------------------------------------------+
```

---

## 3. Five Mandatory UI States (`SCR-04`)

1. **`Empty` State:**
   - Direct navigation to `/onboarding/ekyc/review` without a completed OCR scan in session state is blocked: show empty-state card *"ID Scan Required before Review"* and single primary CTA redirecting to `SCR-02` (Capture ID).
2. **`Loading` State:**
   - **Initial Mount (`GET /v1/ekyc/sessions/{id}/ocr-result`):** Render shimmer placeholders over the two image thumbnails and 6 form inputs; `[BTN-03]` is disabled.
   - **Submission In-Flight (`POST /v1/ekyc/submissions`):** `[BTN-03]` displays inline spinner + label `"Verifying & Opening Account..."`; `[FLD-01..07]` and `[BTN-01..02]` lock against interaction; if no response after `12,000 ms`, exit spinner to `Error` state with safe retry.
3. **`Populated / Success` State:**
   - Pre-fills `[FLD-01..05]` with AI OCR output normalized to NFC uppercase (`FLD-02`). Fields with OCR confidence `0.85 .. 0.89` highlight amber helper badge *"Please double-check extracted characters"*. On `HTTP 201` (`APPROVED_TIER_2`), navigate to `SCR-05` (Account Activated).
4. **`Error` State:**
   - **Inline Field Error:** Highlight border `#D92D20`, render specific inline error copy beneath `[FLD-xx]`, auto-scroll to top-most invalid field. Retain all user edits!
   - **Business Rejection (`HTTP 422 EKYC_UNDERAGE`):** Display non-dismissible modal explaining `18+` requirement (`BR-01`) with exit to Home.
   - **Network / Timeout (`HTTP 503 / 504 / Offline`):** Show top toast/banner *"Connection interrupted. Your verification data is saved — tap Retry."* Reuses existing `Idempotency-Key`.
5. **`Disabled / Read-Only` State:**
   - `[FLD-01]` (Citizen ID Number) is strictly `Read-Only` (cannot be manually typed to prevent OCR-vs-typed spoofing; customer must tap `[BTN-02: Retake ID]` if OCR misread the ID number).
   - If session status is already `MANUAL_REVIEW` or `APPROVED_TIER_2`, entire form renders `Read-Only` with status badge *"Submitted — Pending Verification"* and `[BTN-03]` hidden.

---

## 4. Field Validation Matrix (`FLD-xx`)

| Field ID | Label | Control | Type | Mandatory | Min/Max Length | Regex / Format | Default / Masking | Editable Rule | Inline Error Message |
| :-: | :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- | :--- |
| `FLD-01` | Citizen ID Number (CCCD) | Text Input (Locked) | Digits | Yes | `12..12` chars | `^\d{12}$` | OCR value; mask `********1234` when app backgrounded | Read-Only always (change via `BTN-02` Retake) | `"Citizen ID could not be read clearly. Please retake your ID photo."` |
| `FLD-02` | Full Legal Name | Text Input | String | Yes | `2..100` chars | Unicode NFC letters + spaces `^[\p{L}\s'.-]{2,100}$` (`trim()`, auto-uppercase) | OCR extracted `full_name` | Editable when `status = ID_UPLOADED` | `"Enter your full legal name (2–100 letters, no digits or special symbols)."` |
| `FLD-03` | Date of Birth | Date Picker | ISO Date | Yes | Exact `10` chars | `DD/MM/YYYY` (`age >= 18` and `age <= 100` as of server date) | OCR extracted `dob` | Editable when `status = ID_UPLOADED` | `"Applicant must be at least 18 years old as of today."` |
| `FLD-04` | Gender | Select Dropdown | Enum | Yes | `1` option | `MALE \| FEMALE \| OTHER` | OCR extracted `gender` | Editable when `status = ID_UPLOADED` | `"Please select your gender."` |
| `FLD-05` | Permanent Residential Address | Multiline Textarea | String | Yes | `10..255` chars | Printable Unicode, `trim()`, collapse double spaces | OCR extracted `address` | Editable when `status = ID_UPLOADED` | `"Enter your full permanent address (10–255 characters)."` |
| `FLD-06` | Referral Code | Text Input | String | No | `0` or `6..12` chars | `^[A-Z0-9]{6,12}$` (auto-uppercase) | Empty `""` | Editable when `status = ID_UPLOADED` | `"Referral code must be 6–12 alphanumeric characters."` |
| `FLD-07` | Terms & eKYC Attestation | Checkbox | Boolean | Yes | `true` | Must equal `true` | `false` (unchecked by default — pre-checking prohibited) | Editable when `status = ID_UPLOADED` | `"Please confirm your identity details and accept the Digital Account Terms."` |

---

## 5. Button & Event Action Table (`BTN-xx`)

| Action ID | UI Element & Label | Trigger | Pre-Condition / Client Check | Debounce & Double-Click Guard | Linked `UC-xx` / `API-xx` | Post-Action Navigation / Feedback |
| :-: | :--- | :---: | :--- | :--- | :--- | :--- |
| `BTN-01` | Header `< Back` Icon | Tap | If user edited `FLD-02..06`, prompt confirm modal *"Discard unsaved edits?"* | `300 ms` debounce | `UC-03` (Back step) | Navigate back to `SCR-03` (Liveness Capture) |
| `BTN-02` | `Retake ID` Secondary Button | Tap | Remaining retake quota `> 0` (max `3` retakes/session) | `300 ms` debounce; disable during upload | `API-02` (`DELETE /v1/ekyc/sessions/{id}/id-scan`) | Reset OCR draft and navigate to `SCR-02` |
| `BTN-03` | `Confirm & Open Account` Primary CTA | Tap | Validate `FLD-01..07` (`FLD-07 == true`); generate/attach `Idempotency-Key` | `500 ms` debounce + immediate spinner lock until response | `UC-03`, `API-04` (`POST /v1/ekyc/submissions`) | `201 APPROVED` → `SCR-05`; `202 MANUAL_REVIEW` → `SCR-06`; `422/503` → `Error` state |
