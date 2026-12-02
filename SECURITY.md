# Security Policy

## Supported Versions
| Version | Supported |
| :--- | :---: |
| `1.0.x` | Yes |

## Security Design Principles
- All scripts in `scripts/`, `mcp/`, and `skills/*/scripts/` use **Python 3 standard library only** (zero third-party runtime dependencies, zero network telemetry, zero API keys).
- All HTML exporters (`export_html_portal.py`, `build_docs_site.py`, `ba-wireframe-prototype`) emit **100% offline, zero-CDN** HTML with HTML-escaped content.

## Reporting a Vulnerability
Please report suspected security issues privately via GitHub Security Advisories on `Faewon/itba-agent-skills` rather than opening a public issue. Include reproduction steps and affected file paths; we aim to acknowledge reports within 72 hours.
