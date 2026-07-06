# Security Policy

## Supported versions
Only the latest tagged release (currently v0.2.1) receives fixes. Pre-1.0 drafts may change without notice.

## Scope & threat model
This project ships **offline tooling and data** — no servers, no accounts, no telemetry, no network I/O. Relevant risks:

1. **Data poisoning** — malicious lexicon/data PRs introducing confusable, offensive, or trademark-colliding roots. Controls: `tools/lexicon_audit.py` runs in CI (dangerous-minimal-pair ban, phonotactics, family quotas) and every lexicon PR requires human maintainer review for meaning and sourcing.
2. **Generated-asset injection** — SVG/JSON outputs must remain free of scripts, event handlers, and external references. `tools/glyphs.py` emits static path data only; report any output that does not.
3. **Tooling vulnerabilities** — the scripts parse repo-local JSON/CSV only and never execute data. Dependencies are limited to `pillow` and `numpy`, pinned in `requirements.txt`. Report any code path that reads outside the repo, writes outside `assets/`, or reaches the network.
4. **Impersonation / provenance** — releases should be tagged and (recommended) signed by maintainers. Fonts or keyboards distributed elsewhere claiming to be "official Sema/Seli" are out of scope but may be reported for a public advisory.

## Reporting a vulnerability
Please use **GitHub → Security → "Report a vulnerability"** (private advisory) on this repository. Do **not** open a public issue for security reports. Include reproduction steps and affected files. You can expect an acknowledgement within 7 days. Coordinated disclosure appreciated; there is no bug bounty.

## For contributors
- Never commit secrets, tokens, or personal data. The repo must stay credential-free (it needs none to function).
- Never add dependencies without maintainer discussion.
- CI must pass (`lexicon_audit.py` exit 0, `generate_tables.py` assertions) before merge.
