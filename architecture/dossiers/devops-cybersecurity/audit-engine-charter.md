# Executive Architecture Charter — `WORLD-OF-METARANG/audit-engine` (`REPO-040`)

> **Governance Tier:** `Tier-0-Constitutional` · **Science Branch:** `devops-cybersecurity` · **Execution Plane:** `AI-Governance-Specs`  
> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Readiness Score:** `87%` · **Baseline SHA:** `93f32ecd9cf7c13e5a7d37aa5fb3f4644f636375`  
> **Charter Authority:** `WORLD-OF-METARANG/executive-specs` · **Parent Task:** `MR-README-00-INTEL-MESH` (`task-hub#100`)

---

## 1. Strategic Mandate & System Boundaries

`WORLD-OF-METARANG/audit-engine` (`REPO-040`, `AGPL-3.0-only`) is the autonomous Two-Plane Enterprise Audit, Self-Healing & Polyrepo Intelligence Engine for the 40-repository **WORLD-OF-METARANG** ecosystem. It executes **408 combined signals** (Plane A: `40 repos x 10 structural layers = 400` deterministic checks via `engine/ten_layer_auditor.py`; Plane B: `8` live operational flow probes via `engine/operational_flow_probes.py`), enforces anti-loop and anti-domino circuit-breakers (`engine/self_healing_orchestrator.py`), generates live SVG badges (`engine/badge_generator.py`), serves a local JSON-RPC 2.0 STDIO MCP server (`mcp/polyrepo-stdio-server.mjs`), and orchestrates staged Gemini CLI + MCP forensic and 7-language README pipelines (`engine/cloud_gemini_7lang_worker.py`).

### Architectural Non-Negotiables
1. **Zero-Override Security Enforcement:** No inline SAST or secret-scanner suppressions, no `secrets: inherit`, strict LF line endings, and full 40-character Commit SHA pinning on every third-party GitHub Action.
2. **Cryptographic & Supply-Chain Integrity:** All security checks, hashes, and webhook verifications must use SHA-256 or stronger with constant-time comparisons and fail-closed defaults when credentials are absent.
3. **Atomic-Lock Blast-Radius Control:** Breaking modifications affecting `ci-actions`, `github-bale-router`, `repo-topology`, `code-graph`, `executive-specs`, `metarang-media`, `task-hub` require pre-merge blast-radius verification via `WORLD-OF-METARANG/code-graph` and linked `task-hub` governance.
4. **7-Language & Bilingual Traceability:** Public documentation maintains full 7-locale parity (`en, fa, ar, ru, zh, tr, ja`) and bilingual task handoff (`docs/tasks/<TASK-UID>/README.md`).

---

## 2. Ground-Truth Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Baseline Measurement | Target Enterprise SLA | Status |
| :--- | :--- | :--- | :---: |
| **Source & Workflow Footprint** | `47` files (`1,371` source/workflow LOC, `71` symbols) | Clean source tree (zero `.pyc` binaries, modular code) | Attention (`.pyc` cleanup) |
| **Automated Test Coverage** | `3` test cases across `2` test file(s) (`46` LOC) | `>= 90%` branch & negative-path coverage | **Expansion Needed** |
| **Audit Readiness Score** | **`87%`** (`AUDIT-v2026.12.19-R3`) | `>= 95%` Constitutional Tier Target | Hardening Required |
| **Security Findings Identified** | `5` verified findings (`1` Critical/High) | `0` Critical/High open findings | **Actionable Roadmap** |
| **Cross-Repo Contract Parity** | Audited against 40-repo topology & `ci-actions@v2` | `100%` 40-repo alignment | **Tracked in `task-hub`** |

---

## 3. Executive Remediation Directives

1. **Directive P0 (`MR-AE-01-GITIGNORE-PYC` · `EP-ORG-AUDIT-00`):** Add `.gitignore` and remove all 9 tracked `__pycache__/*.pyc` binary artifacts from `main`. *Impact:* Eliminates binary pollution and cross-Python bytecode drift.
2. **Directive P0 (`MR-AE-02-CLOUD-WORKFLOW-PIN` · `EP-ORG-AUDIT-00`):** Pin `@google/gemini-cli` to an exact version, align `actions/checkout` & `actions/setup-python` SHAs with `ci-actions@v2`, set canonical `gemini-2.5-flash` default, and replace `--force` push with `--force-with-lease`. *Impact:* Closes CI supply-chain and model-drift risks in cloud forensic runs.
3. **Directive P1 (`MR-AE-03-REGISTRY-PARITY` · `EP-ORG-AUDIT-00`):** Normalize `registry/repos-40.json` schema keys across all 40 entries, fix `security-http3-api` `ci_profile` (`python`), and compute `badges/audit-engine.svg` dynamically from real report data. *Impact:* Restores 100% ground-truth consistency across badges and catalogs.
4. **Directive P1 (`MR-AE-04-TEST-COVERAGE-90` · `EP-ORG-AUDIT-00`):** Add unit tests for `mcp/polyrepo-stdio-server.mjs`, `badge_generator.py`, `readme_7lang_synchronizer.py`, `adaptive_scheduler.py`, and `cloud_gemini_7lang_worker.py` parsers/sanitizers. *Impact:* Raises audit readiness from `87%` to `96%+`.
5. **Directive P2 (`MR-AE-05-PROBE-AUTH` · `EP-ORG-AUDIT-00`):** Pass scoped `X-Audit-Key` header in `operational_flow_probes.py` when probing `github-bale-router` `/audit/bale-receipts` and enforce strict response schema checks. *Impact:* Hardens Plane B live operational flow verification.

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/audit-engine` (`REPO-040`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/audit-engine`** (`REPO-040` با مجوز `GNU AGPL-3.0`) موتور خودکار ممیزی دوصفحه‌ای، خودترمیمی ضددومینو و هوش چندمخزنی (Polyrepo Intelligence) برای ۴۰ مخزن **متاورس رنگ (متارنگ)** است. این مخزن **۴۰۸ سیگنال ترکیبی** (صفحه A: `۴۰ مخزن × ۱۰ لایه ساختاری = ۴۰۰` شاخص در `engine/ten_layer_auditor.py` و صفحه B: `۸` کاوشگر زنده فرآیندی در `engine/operational_flow_probes.py`) را اجرا می‌کند، قفل ضدحلقه و ضددومینو (`engine/self_healing_orchestrator.py`) را اعمال می‌نماید، نشان‌های SVG زنده تولید می‌کند، سرور محلی MCP مبتنی بر JSON-RPC 2.0 STDIO (`mcp/polyrepo-stdio-server.mjs`) را ارائه می‌دهد و خط لوله مرحله‌ای تحلیل عمیق و مستندات ۷ زبانه (`engine/cloud_gemini_7lang_worker.py`) را راهبری می‌کند.

### فرامین اولویت‌دار معماری سازمانی
- **اولویت P0 (`MR-AE-01-GITIGNORE-PYC`):** Add `.gitignore` and remove all 9 tracked `__pycache__/*.pyc` binary artifacts from `main`.
- **اولویت P0 (`MR-AE-02-CLOUD-WORKFLOW-PIN`):** Pin `@google/gemini-cli` to an exact version, align `actions/checkout` & `actions/setup-python` SHAs with `ci-actions@v2`, set canonical `gemini-2.5-flash` default, and replace `--force` push with `--force-with-lease`.
- **اولویت P1 (`MR-AE-03-REGISTRY-PARITY`):** Normalize `registry/repos-40.json` schema keys across all 40 entries, fix `security-http3-api` `ci_profile` (`python`), and compute `badges/audit-engine.svg` dynamically from real report data.
- **اولویت P1 (`MR-AE-04-TEST-COVERAGE-90`):** Add unit tests for `mcp/polyrepo-stdio-server.mjs`, `badge_generator.py`, `readme_7lang_synchronizer.py`, `adaptive_scheduler.py`, and `cloud_gemini_7lang_worker.py` parsers/sanitizers.

</div>
