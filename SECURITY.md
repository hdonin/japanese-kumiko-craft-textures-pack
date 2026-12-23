# Security Policy — Orca AI Optimizer Pro

## Supported Versions

| Version | Supported |
| :--- | :---: |
| `1.5.x` | ✅ Active |
| `< 1.5.0` | ❌ Upgrade via Orca Cloud |

## Security Architecture & Guarantees

- **Zero Dynamic Code Execution:** No `eval()`, `exec()`, `pickle`, `subprocess`, or `os.system()`.
- **Strict Network Allowlist:** All external AI calls route through a single JSON-only HTTPS client (`_https_json_request`) with explicit TLS verification (`ssl.create_default_context()`), port `443` enforcement, cross-host redirect blocking, `8 MB` response cap, and exact hostname allowlisting:
  - `generativelanguage.googleapis.com` (Google Gemini)
  - `api.openai.com` (OpenAI ChatGPT)
  - `dashscope-intl.aliyuncs.com` / `dashscope.aliyuncs.com` (Alibaba Qwen)
  - `api.x.ai` (xAI Grok)
  - `api.anthropic.com` (Anthropic Claude)
  - `127.0.0.1` / `localhost` (Local Ollama — 100% offline, no key required)
- **Offline-First Mode:** The Local Physics Engine runs 100% offline and transmits zero data over the network.
- **Data Privacy & EXIF Removal:** When cloud AI optimization or photo defect diagnosis is explicitly triggered by the user, uploaded photos are re-encoded through an offscreen canvas to strip EXIF/GPS metadata before transmission.
- **API Key Handling:** Keys are stored locally within OrcaSlicer's plugin storage (`0600` permissions on POSIX) and masked in UI/logs. Users who prefer zero disk persistence can enable **"Keep keys in memory only (session-only)"** in the plugin Configuration screen.
- **Backup Integrity:** Exported bench memory and recipe backups include a mandatory **SHA-256 integrity check** and strict schema validation on import (credentials are never exported or imported).

## Reporting a Vulnerability

Please report security issues privately via **GitHub Security Advisories** at:
https://github.com/hdonin/orca-ai-optimizer-pro/security/advisories/new

We aim to acknowledge reports within 72 hours and release fixes via Orca Cloud OIDC publishing.
