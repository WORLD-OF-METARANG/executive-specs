# Executive Architecture Charter — `WORLD-OF-METARANG/ci-actions` (`REPO-003`)

> **Governance Tier:** `Tier-0-Constitutional` · **Science Branch:** `devops-cybersecurity` · **Execution Plane:** `AI-Governance-Specs`  
> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Readiness Score:** `81%` · **Baseline SHA:** `fab0cb9a3b7ce9c0eab16b868247a1d2af7e8708`  
> **Charter Authority:** `WORLD-OF-METARANG/executive-specs` · **Parent Task:** `MR-README-00-INTEL-MESH` (`task-hub#100`)

---

## 1. Strategic Mandate & System Boundaries

`WORLD-OF-METARANG/ci-actions` (`REPO-003` / operational alias `REPO-038`, `AGPL-3.0-only`) is the immutable central DevSecOps, Governance, and CI/CD engine orchestrating all 40 **WORLD-OF-METARANG** repositories via the floating tag `@v2`. It exposes **14 workflows** (11 reusable `workflow_call` pipelines plus `ci-and-floating-tag.yml`, `daily-matrix-audit.yml`, and self-governing `metarang-core.yml`), **12 composite actions**, a **258-LOC Gemini AI Red Team pentesting agent** (`agents/redteam_agent.py` + `agents/context_collector.py` + 6 stack-specialized prompts), centralized Zero-Override security policies (`configs/gate-status.json`, `gitleaks.toml`, `semgrep-custom-rules.yml`, `trivy-policy.yaml`, `nuclei-profile.yaml`), and a CI-for-CI verification suite enforcing 40-char Action SHA pinning and LF line endings.

### Architectural Non-Negotiables
1. **Zero-Override Security Enforcement:** No inline SAST or secret-scanner suppressions, no `secrets: inherit`, strict LF line endings, and full 40-character Commit SHA pinning on every third-party GitHub Action.
2. **Cryptographic & Supply-Chain Integrity:** All security checks, hashes, and webhook verifications must use SHA-256 or stronger with constant-time comparisons and fail-closed defaults when credentials are absent.
3. **Atomic-Lock Blast-Radius Control:** Breaking modifications affecting `task-hub`, `github-bale-router`, `security-http3-api`, `audit-engine`, `.github`, `code-graph` require pre-merge blast-radius verification via `WORLD-OF-METARANG/code-graph` and linked `task-hub` governance.
4. **7-Language & Bilingual Traceability:** Public documentation maintains full 7-locale parity (`en, fa, ar, ru, zh, tr, ja`) and bilingual task handoff (`docs/tasks/<TASK-UID>/README.md`).

---

## 2. Ground-Truth Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Baseline Measurement | Target Enterprise SLA | Status |
| :--- | :--- | :--- | :---: |
| **Source & Workflow Footprint** | `56` files (`3,009` source/workflow LOC, `44` symbols) | Clean source tree (zero `.pyc` binaries, modular code) | Clean Source |
| **Automated Test Coverage** | `5` test cases across `2` test file(s) (`201` LOC) | `>= 90%` branch & negative-path coverage | **Expansion Needed** |
| **Audit Readiness Score** | **`81%`** (`AUDIT-v2026.12.19-R3`) | `>= 95%` Constitutional Tier Target | Hardening Required |
| **Security Findings Identified** | `5` verified findings (`2` Critical/High) | `0` Critical/High open findings | **Actionable Roadmap** |
| **Cross-Repo Contract Parity** | Audited against 40-repo topology & `ci-actions@v2` | `100%` 40-repo alignment | **Tracked in `task-hub`** |

---

## 3. Executive Remediation Directives

1. **Directive P0 (`MR-CI-01-GITLEAKS-SHA256` · `MR-INFRA-08-AUDIT`):** Pin expected SHA-256 digest and verify `sha256sum -c` before installing `gitleaks_8.21.2_linux_x64.tar.gz` in `actions/scan-secrets/action.yml`. *Impact:* Eliminates binary supply-chain tampering across all 40 repos.
2. **Directive P0 (`MR-CI-02-GITLEAKS-ALLOWLIST-TIGHTEN` · `MR-ALN-14-SEC-VIP`):** Remove blanket `^\.github/workflows/` and `^docs/` path exclusions from `configs/gitleaks.toml` (scope exceptions strictly to verified fixture files). *Impact:* Closes secret-leak blind spot across workflows and docs.
3. **Directive P1 (`MR-CI-03-SEMGREP-ERROR-AND-40REPOS` · `MR-ALN-15-CI-TESTS`):** Upgrade `metarang-github-actions-unpinned-external-action` to `severity: ERROR`, update `configs/gate-status.json` to `total_enforced_repositories: 40`, and scope job-level permissions. *Impact:* Hardens Zero-Override enforcement to full 40-repo parity.
4. **Directive P1 (`MR-CI-04-REDTEAM-UNIT-TESTS` · `MR-ALN-15-CI-TESTS`):** Add deterministic pytest unit tests mocking Gemini API 200/429/500 responses, missing-key fail-closed behavior, and diff context truncation for `redteam_agent.py` & `context_collector.py`. *Impact:* Raises audit readiness from `81%` to `95%+`.
5. **Directive P2 (`MR-CI-05-SCANNER-CACHE` · `MR-ALN-15-CI-TESTS`):** Cache verified scanner binaries (Gitleaks/Semgrep/Trivy) with SHA-keyed tool caching to reduce PR wall-clock latency across 40-repo waves. *Impact:* Accelerates CI throughput for multi-repo autonomous waves.

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/ci-actions` (`REPO-003`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/ci-actions`** (`REPO-003` / شناسه عملیاتی `REPO-038` با مجوز `GNU AGPL-3.0`) موتور مرکزی و تغییرناپذیر DevSecOps، حاکمیت کد و CI/CD است که تمام ۴۰ مخزن **متاورس رنگ (متارنگ)** را از طریق تگ شناور `@v2` هدایت می‌کند. این مخزن شامل **۱۴ ورک‌فلو** (۱۱ ورک‌فلو قابل استفاده مجدد `workflow_call` به‌علاوه `ci-and-floating-tag.yml`، `daily-matrix-audit.yml` و `metarang-core.yml`)، **۱۲ اکشن ترکیبی (Composite Actions)**، ایجنت تیم قرمز هوش مصنوعی جمینای (`agents/redteam_agent.py` با ۲۵۸ خط کد و ۶ پرامپت تخصصی پشته)، سیاست‌های متمرکز بدون استثنا در `configs/` و مجموعه تست CI-for-CI برای تضمین پین‌کردن ۴۰ کاراکتری SHA و پایان خط LF است.

### فرامین اولویت‌دار معماری سازمانی
- **اولویت P0 (`MR-CI-01-GITLEAKS-SHA256`):** Pin expected SHA-256 digest and verify `sha256sum -c` before installing `gitleaks_8.21.2_linux_x64.tar.gz` in `actions/scan-secrets/action.yml`.
- **اولویت P0 (`MR-CI-02-GITLEAKS-ALLOWLIST-TIGHTEN`):** Remove blanket `^\.github/workflows/` and `^docs/` path exclusions from `configs/gitleaks.toml` (scope exceptions strictly to verified fixture files).
- **اولویت P1 (`MR-CI-03-SEMGREP-ERROR-AND-40REPOS`):** Upgrade `metarang-github-actions-unpinned-external-action` to `severity: ERROR`, update `configs/gate-status.json` to `total_enforced_repositories: 40`, and scope job-level permissions.
- **اولویت P1 (`MR-CI-04-REDTEAM-UNIT-TESTS`):** Add deterministic pytest unit tests mocking Gemini API 200/429/500 responses, missing-key fail-closed behavior, and diff context truncation for `redteam_agent.py` & `context_collector.py`.

</div>
