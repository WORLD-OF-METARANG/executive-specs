# Executive Architecture Charter — `WORLD-OF-METARANG/core-algorithms` (`REPO-005`)

> **Governance Tier:** `Tier-1-Mission-Critical` · **Science Branch:** `architecture-topology` · **Execution Plane:** `AI-Governance-Specs`  
> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Readiness Score:** `88%` · **Baseline SHA:** `126e54228b8edb656e26012802c41fe26980580c`  
> **Charter Authority:** `WORLD-OF-METARANG/executive-specs` · **Parent Task:** `MR-README-00-INTEL-MESH` (`task-hub#100`)

---

## 1. Strategic Mandate & System Boundaries

`WORLD-OF-METARANG/core-algorithms` (`REPO-005` / operational alias `REPO-015`) is the canonical mathematical specification and security-proof registry covering all **8 core algorithmic domains** of MetaRang (`ALG-01` Tokenomics & Economy, `ALG-02` Real Estate & VOD Pricing, `ALG-03` Governance & `Had-e-Tasar`, `ALG-04` 13-Tier Citizen Levels & Reputation, `ALG-05` Family Dynasty & Minors, `ALG-06` AI/NPC Automation, `ALG-07` Security & Compliance, `ALG-08` Spatial & 3D Ecosystem). On `origin/main` (`126e54228b8e`), the repository contains **15 tracked files** (`10` Markdown specs, `2` issue templates, `1` CI caller workflow, `.gitignore`, `CODEOWNERS`) and **0 executable reference implementations or deterministic test harnesses** (PR `#3` is currently open with TypeScript drafts for `ALG-02/04/05`).

### Architectural Non-Negotiables
1. **Zero-Override Security Enforcement:** No inline SAST or secret-scanner suppressions, no `secrets: inherit`, strict LF line endings, and full 40-character Commit SHA pinning on every third-party GitHub Action.
2. **Cryptographic & Contract Integrity:** All security checks, hashes, and webhook verifications must use SHA-256 or stronger with constant-time comparisons, fail-closed defaults, and canonical serialization across Python and Node.js runtimes.
3. **Atomic-Lock Blast-Radius Control:** Breaking modifications affecting `core-microservices`, `dao-governance`, `token-psc`, `token-psd`, `contracts-citizen-levels`, `world-3d-server` require pre-merge blast-radius verification via `WORLD-OF-METARANG/code-graph` and linked `task-hub` governance.
4. **7-Language & Bilingual Traceability:** Public documentation maintains full 7-locale parity (`en, fa, ar, ru, zh, tr, ja`) and bilingual task handoff (`docs/tasks/<TASK-UID>/README.md`).

---

## 2. Ground-Truth Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Baseline Measurement | Target Enterprise SLA | Status |
| :--- | :--- | :--- | :---: |
| **Source & Workflow Footprint** | `15` files (`58` source/workflow LOC, `1` symbols) | Clean source tree (zero `.pyc` binaries, modular code) | Clean tree |
| **Automated Test Coverage** | `0` test cases across `0` test file(s) (`0` LOC) | `>= 90%` branch & negative-path coverage | **Expansion Needed** |
| **Audit Readiness Score** | **`88%`** (`AUDIT-v2026.12.19-R3`) | `>= 95%` Constitutional Tier Target | Hardening Required |
| **Security Findings Identified** | `5` verified findings (`3` Critical/High) | `0` Critical/High open findings | **Actionable Roadmap** |
| **Cross-Repo Contract Parity** | Audited against 40-repo topology & `ci-actions@v2` | `100%` 40-repo alignment | **Tracked in `task-hub`** |

---

## 3. Executive Remediation Directives

1. **Directive P0 (`MR-CA-01-HAD-E-TASAR-FORMAL-SPEC` · `MR-ALN-01-ALGO`):** Publish formal mathematical specification, anti-collusion threat model, `Big-O` complexity bounds, and deterministic golden vectors for `ALG-03` (`Had-e-Tasar`) and `ALG-01` (PSC/PSD tokenomics). *Impact:* Unblocks verifiable DAO governance and tokenomics implementation.
2. **Directive P0 (`MR-CA-02-FIXED-POINT-DETERMINISM-HARNESS` · `MR-ALN-01-ALGO`):** Establish canonical 18-decimal `BigInt`/fixed-point arithmetic standard and cross-language golden-vector test runner (`tests/`) guaranteeing bit-exact parity across Go, Solidity, and TypeScript. *Impact:* Prevents IEEE-754 floating-point drift and rounding exploits.
3. **Directive P1 (`MR-CA-03-MERGE-PR3-WITH-CI-GATES` · `MR-ALN-01-ALGO`):** Audit and harden open PR `#3` (`ALG-02/04/05` TypeScript algorithms), strip unversioned binary `.xlsx` blobs in favor of deterministic JSON/CSV fixtures, and add full unit tests. *Impact:* Promotes first 3 executable reference algorithms to `main`.
4. **Directive P1 (`MR-CA-04-FIX-WORKFLOW-AND-LICENSE` · `MR-INFRA-03-CI`):** Add `GNU AGPL-3.0` `LICENSE`, `.gitattributes`, `AGENTS.md`, `metarang.dna.json`, add `issues:` trigger and `security-gate` dependency to `metarang-core.yml`. *Impact:* Brings repository into 100% constitutional compliance.
5. **Directive P2 (`MR-CA-05-CLEAN-HEALTHCHECK-AND-SPATIAL` · `MR-ALN-01-ALGO`):** Remove stale `E2E_HEALTHCHECK.md` and publish `ALG-06`/`ALG-07`/`ALG-08` spatial VOD and alliance territory complexity proofs. *Impact:* Completes 8/8 domain specification parity.

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/core-algorithms` (`REPO-005`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/core-algorithms`** (`REPO-005` / شناسه عملیاتی `REPO-015`) مرجع رسمی طراحی ریاضی، ممیزی ضدتقلب و نسخه‌گذاری تمامی **۸ حوزه اصلی الگوریتم‌های متارنگ** (`ALG-01` توکنومیکس، `ALG-02` قیمت‌گذاری املاک و VOD، `ALG-03` حکمرانی و الگوریتم **حد تأثیر / Had-e-Tasar**، `ALG-04` ۱۳ سطح شهروندی و امتیازدهی، `ALG-05` سلسله خانوادگی و افراد زیر ۱۸ سال، `ALG-06` هوش مصنوعی و NPC، `ALG-07` امنیت و انطباق، `ALG-08` اکوسیستم فضایی و سه‌بعدی) است. در شاخه `origin/main` (`126e54228b8e`)، مخزن دارای ۱۵ فایل (۸ فایل راهنمای ۳-خطی در دامنه‌ها و ۰ کد اجرایی یا تست خودکار) است و پیاده‌سازی‌های تایپ‌اسکریپت حوزه‌های `02/04/05` فعلاً در PR باز `#3` قرار دارند.

### فرامین اولویت‌دار معماری سازمانی
- **اولویت P0 (`MR-CA-01-HAD-E-TASAR-FORMAL-SPEC`):** Publish formal mathematical specification, anti-collusion threat model, `Big-O` complexity bounds, and deterministic golden vectors for `ALG-03` (`Had-e-Tasar`) and `ALG-01` (PSC/PSD tokenomics).
- **اولویت P0 (`MR-CA-02-FIXED-POINT-DETERMINISM-HARNESS`):** Establish canonical 18-decimal `BigInt`/fixed-point arithmetic standard and cross-language golden-vector test runner (`tests/`) guaranteeing bit-exact parity across Go, Solidity, and TypeScript.
- **اولویت P1 (`MR-CA-03-MERGE-PR3-WITH-CI-GATES`):** Audit and harden open PR `#3` (`ALG-02/04/05` TypeScript algorithms), strip unversioned binary `.xlsx` blobs in favor of deterministic JSON/CSV fixtures, and add full unit tests.
- **اولویت P1 (`MR-CA-04-FIX-WORKFLOW-AND-LICENSE`):** Add `GNU AGPL-3.0` `LICENSE`, `.gitattributes`, `AGENTS.md`, `metarang.dna.json`, add `issues:` trigger and `security-gate` dependency to `metarang-core.yml`.

</div>
