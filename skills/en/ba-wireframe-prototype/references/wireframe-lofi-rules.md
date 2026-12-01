# Low-Fidelity Interactive HTML Wireframe Rules for ITBA

## 1. Why Monochrome Low-Fi Beats High-Fi During Requirements Sign-Off
1. **Focuses Stakeholders on Logic, Not Cosmetics:** Grayscale boxes prevent 40-minute meetings about button colors while exposing missing fields, wrong mandatory markers, and unclear error copy.
2. **Exposes Hidden Edge States Immediately:** Clicking `[Empty]`, `[Loading]`, `[Error]`, and `[Read-Only]` live in a browser makes Ops staff immediately ask *"Wait—what if the OCR vendor times out?"*
3. **Zero-Friction Offline Review:** A single self-contained `.html` file with inline `<style>` and `<script>` can be emailed or opened on air-gapped bank laptops with zero build steps.

## 2. Mandatory Checklist Before Demoing a Wireframe
- `SCR-xx` screen ID & linked `FR-xx` / `BR-xx` visible in the wireframe header/notes.
- All 5 `data-state` views (`success`, `empty`, `loading`, `error`, `readonly`) interactive via the top state bar.
- Realistic domain data (masked PII `********1234`, formatted VND/USD amounts, exact inline error text).
- Zero external `<script src="http...">` or `<link href="http...">` CDN references.
