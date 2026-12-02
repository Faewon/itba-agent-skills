# Worked Example: eKYC Auto-Decisioning DMN Table (`DMN-01`)

- **Hit Policy:** `First` (evaluated top-to-bottom).
- Rows cleanly partition `Age < 18` -> `AUTO_REJECT`, `Blacklist = True` -> `AUTO_REJECT`, `Liveness >= 0.85` -> `AUTO_APPROVE`, `0.70 <= Liveness < 0.85` -> `MANUAL_REVIEW`, `Liveness < 0.70` -> `AUTO_REJECT`.
