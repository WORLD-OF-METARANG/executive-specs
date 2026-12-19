# Executive Architecture Charter — `WORLD-OF-METARANG/task-hub` (`REPO-001`)

> **Governance Tier:** `Tier-0-Constitutional` · **Science Branch:** `architecture-topology` · **Execution Plane:** `AI-Governance-Specs`  
> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Readiness Score:** `95%` · **Baseline SHA:** `e2819ebdf3709605298d7ec0b67afea93d348135`  
> **Charter Authority:** `WORLD-OF-METARANG/executive-specs` · **Parent Task:** `MR-README-00-INTEL-MESH` (`task-hub#100`)

---

## 1. Strategic Mandate & System Boundaries

`WORLD-OF-METARANG/task-hub` (`REPO-001`, `AGPL-3.0-only`) is the Single Point of Entry, Autonomous Governance Orchestrator, and Verified **XP Equity Ledger** governing all 40 public repositories of the MetaRang ecosystem. It combines a 5-module Cloudflare Worker (`worker/src/index.js` 1,614 LOC + `fanout-utils.js`, `media-discussions.js`, `projects-sync.js`, `staged-publication-queue.js`), 11 Python lifecycle/ledger scripts (`scripts/task_lifecycle_orchestrator.py` 802 LOC, `rebuild_ledgers.py` 294 LOC, etc.), a bidirectional Google Sheets bridge (`apps-script/Code.gs`), 6 domain YAML issue templates, and 5 GitHub Actions workflows that mirror multi-repo sub-issues, compute 5-KPI `S_final = S_task * Q_exec` scores with effort-preserving multi-repo `gamma = min(2.0, 1 + 0.25*(N-1))`, and publish live developer portfolios.

### Architectural Non-Negotiables
1. **Zero-Override Security Enforcement:** No inline SAST or secret-scanner suppressions, no `secrets: inherit`, strict LF line endings, and full 40-character Commit SHA pinning on every third-party GitHub Action.
2. **Cryptographic & Contract Integrity:** All security checks, hashes, and webhook verifications must use SHA-256 or stronger with constant-time comparisons, fail-closed defaults, and canonical serialization across Python and Node.js runtimes.
3. **Atomic-Lock Blast-Radius Control:** Breaking modifications affecting `repo-topology`, `ci-actions`, `github-bale-router`, `metarang-media`, `audit-engine` require pre-merge blast-radius verification via `WORLD-OF-METARANG/code-graph` and linked `task-hub` governance.
4. **7-Language & Bilingual Traceability:** Public documentation maintains full 7-locale parity (`en, fa, ar, ru, zh, tr, ja`) and bilingual task handoff (`docs/tasks/<TASK-UID>/README.md`).

---

## 2. Ground-Truth Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Baseline Measurement | Target Enterprise SLA | Status |
| :--- | :--- | :--- | :---: |
| **Source & Workflow Footprint** | `210` files (`6621` source/workflow LOC, `129` symbols) | Clean source tree (zero `.pyc` binaries, modular code) | Clean tree |
| **Automated Test Coverage** | `13` test cases across `5` test file(s) (`321` LOC) | `>= 90%` branch & negative-path coverage | **Expansion Needed** |
| **Audit Readiness Score** | **`95%`** (`AUDIT-v2026.12.19-R3`) | `>= 95%` Constitutional Tier Target | Constitutional Target Met |
| **Security Findings Identified** | `5` verified findings (`3` Critical/High) | `0` Critical/High open findings | **Actionable Roadmap** |
| **Cross-Repo Contract Parity** | Audited against 40-repo topology & `ci-actions@v2` | `100%` 40-repo alignment | **Tracked in `task-hub`** |

---

## 3. Executive Remediation Directives

1. **Directive P0 (`MR-TH-01-FAILCLOSED-WEBHOOK` · `MR-INFRA-04-WORKER`):** Fail-closed `verifyGithubSignature()` when `GITHUB_WEBHOOK_SECRET` is empty, switch all secret/HMAC checks to constant-time `crypto.subtle.timingSafeEqual`, and remove or formally gate dead `handleAutoApproveGreenPr()`. *Impact:* Eliminates critical XP-forgery and unauthenticated webhook takeover vector.
2. **Directive P0 (`MR-TH-02-RESTORE-SEC-GATE` · `MR-INFRA-03-CI`):** Add `security-gate` (`reusable-security-gate.yml@v2`) to `.github/workflows/metarang-core.yml` with `ai-spec-gate.needs: [governance, security-gate]` and add `-s` DCO sign-off to automated bot commits. *Impact:* Restores full 4-gate Zero-Override DevSecOps protection on Tier-0 hub.
3. **Directive P1 (`MR-TH-03-REGISTRY-40-SYNC` · `MR-AUDIT-05-RESUME-CI-FIX`):** Correct `audit-engine` URL (`https://github.com/WORLD-OF-METARANG/audit-engine`) and `ci_profile: python` in `schema/repo-registry.json`, and exclude `'all-40-repos'` in `worker/src/index.js:1259`. *Impact:* Ensures 40/40 repository metadata parity and accurate multi-repo XP math.
4. **Directive P1 (`MR-TH-04-XP-GAMMA-TEST-SUITE` · `MR-INFRA-04-WORKER`):** Add deterministic unit tests for `verifyGithubSignature`, `Q_exec` bounds `[0.70, 1.25]`, `multiRepoGamma` ceiling `2.0`, and `task_lifecycle_orchestrator.py` state transitions. *Impact:* Raises confidence on XP accounting and autonomous issue orchestration.
5. **Directive P2 (`MR-TH-05-DO-LEDGER-SERIALIZER` · `MR-INFRA-04-WORKER`):** Introduce a Cloudflare Durable Object write queue for `ledger/*.json` commits and refresh `metarang.dna.json` (`has_agents_md: true`, peers, verify commands). *Impact:* Eliminates GitHub 409 SHA conflicts under concurrent contributor merges.

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/task-hub` (`REPO-001`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/task-hub`** (`REPO-001` با مجوز `GNU AGPL-3.0`) نقطه ورود واحد (Single Point of Entry)، موتور حکمرانی خودکار و **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** برای تمامی ۴۰ مخزن عمومی زیست‌بوم متارنگ است. این مخزن شامل ورکر ۵-ماژوله کلودفلر (`worker/src/index.js` با ۱٬۶۱۴ خط کد)، ۱۱ اسکریپت پایتونی ارکستراسیون و بازسازی دفترکل (`task_lifecycle_orchestrator.py`، `rebuild_ledgers.py`)، پل دوطرفه گوگل شیت (`apps-script/Code.gs`)، ۶ قالب رسمی تسک و ۵ ورک‌فلو گیت‌هاب اکشنز برای توزیع ساب‌ایشوهای چندمخزنی، محاسبه ضریب ۵ شاخص `Q_exec` به همراه ضریب چندمخزنی `gamma` و انتشار زنده تالار افتخارات و رزومه‌های بین‌المللی توسعه‌دهندگان است.

### فرامین اولویت‌دار معماری سازمانی
- **اولویت P0 (`MR-TH-01-FAILCLOSED-WEBHOOK`):** Fail-closed `verifyGithubSignature()` when `GITHUB_WEBHOOK_SECRET` is empty, switch all secret/HMAC checks to constant-time `crypto.subtle.timingSafeEqual`, and remove or formally gate dead `handleAutoApproveGreenPr()`.
- **اولویت P0 (`MR-TH-02-RESTORE-SEC-GATE`):** Add `security-gate` (`reusable-security-gate.yml@v2`) to `.github/workflows/metarang-core.yml` with `ai-spec-gate.needs: [governance, security-gate]` and add `-s` DCO sign-off to automated bot commits.
- **اولویت P1 (`MR-TH-03-REGISTRY-40-SYNC`):** Correct `audit-engine` URL (`https://github.com/WORLD-OF-METARANG/audit-engine`) and `ci_profile: python` in `schema/repo-registry.json`, and exclude `'all-40-repos'` in `worker/src/index.js:1259`.
- **اولویت P1 (`MR-TH-04-XP-GAMMA-TEST-SUITE`):** Add deterministic unit tests for `verifyGithubSignature`, `Q_exec` bounds `[0.70, 1.25]`, `multiRepoGamma` ceiling `2.0`, and `task_lifecycle_orchestrator.py` state transitions.

</div>
