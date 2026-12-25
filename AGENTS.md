# AGENTS.md — Autonomous Agent Charter (`WORLD-OF-METARANG/executive-specs` · `REPO-008`)

## 0. Autonomous Preflight Bootloader
Before designing, editing, or opening Pull Requests in `WORLD-OF-METARANG/executive-specs` (`REPO-008`, operational alias `REPO-035`), AI agents MUST load live governance context:
- **Local CLI Preflight:** `python3 ../task-hub/scripts/metarang_preflight.py --repos executive-specs`
- **Edge MCP Tool (`/mcp/dev`):** `metarang_get_live_governance_context({ "repos": ["executive-specs"] })`
- **Canonical Constitution (`v2.9.0`):** `constitution/governance-constitution.json` -> rendered deterministically to `constitution/CONSTITUTION.md` via `python3 scripts/render_constitution_digest.py`.

## 1. Mandatory Invariants & Verification Commands
- Resolve active repositories dynamically from `WORLD-OF-METARANG/task-hub/schema/repo-registry.json` without hardcoding counts.
- Enforce strict LF (`\n`) line endings, DCO sign-off (`git commit -s`), valid `Task-UID` & `Citizen-ID`, and Zero-Override `ci-actions@v2` gates.
- Run before committing:
  - `python3 scripts/render_constitution_digest.py --check`
  - `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v`
