# Executive Architecture Charter — `WORLD-OF-METARANG/github-bale-router` (`REPO-010`)

> **Governance Tier:** `Tier-1-Mission-Critical` · **Science Branch:** `devops-cybersecurity` · **Execution Plane:** `Edge-Worker`  
> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Readiness Score:** `90%` · **Baseline SHA:** `2cd784babb29c0be93b1f4ed50aaa70128201673`  
> **Charter Authority:** `WORLD-OF-METARANG/executive-specs` · **Parent Task:** `MR-README-00-INTEL-MESH` (`task-hub#100`)

---

## 1. Strategic Mandate & System Boundaries

`WORLD-OF-METARANG/github-bale-router` (`REPO-010` / operational alias `REPO-039`, `v2.2.0`, `AGPL-3.0-only`) is the centralized Cloudflare Edge Worker (`metarang-github-bale-router`) routing GitHub Organization webhooks and internal `BaleRouterRPC` (`WorkerEntrypoint`) fan-out calls across **WORLD-OF-METARANG** to Bale Messenger groups (`tapi.bale.ai`). Engineered in a `1,702`-LOC Worker (`worker.js`), it implements a 3-Bot failover pool (`BALE_BOT_TOKEN_1..3`) with plain-text payloads (zero `parse_mode: 'Markdown'` 400 errors), dual-layer semantic deduplication (`180s` isolate + KV content-hash lock), 2-stage English-to-Persian glossary-masked translation (Gemini -> Workers AI `@cf/meta/m2m100-1.2b`), KV-persisted Bale delivery receipts (`GET /audit/bale-receipts`, 7-day TTL), 22-column Media Brief formatting, and dedicated Infrastructure Audit Group (`6129972728`) routing.

### Architectural Non-Negotiables
1. **Zero-Override Security Enforcement:** No inline SAST or secret-scanner suppressions, no `secrets: inherit`, strict LF line endings, and full 40-character Commit SHA pinning on every third-party GitHub Action.
2. **Cryptographic & Supply-Chain Integrity:** All security checks, hashes, and webhook verifications must use SHA-256 or stronger with constant-time comparisons and fail-closed defaults when credentials are absent.
3. **Atomic-Lock Blast-Radius Control:** Breaking modifications affecting `task-hub`, `ci-actions`, `audit-engine`, `metarang-media` require pre-merge blast-radius verification via `WORLD-OF-METARANG/code-graph` and linked `task-hub` governance.
4. **7-Language & Bilingual Traceability:** Public documentation maintains full 7-locale parity (`en, fa, ar, ru, zh, tr, ja`) and bilingual task handoff (`docs/tasks/<TASK-UID>/README.md`).

---

## 2. Ground-Truth Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Baseline Measurement | Target Enterprise SLA | Status |
| :--- | :--- | :--- | :---: |
| **Source & Workflow Footprint** | `21` files (`1,827` source/workflow LOC, `35` symbols) | Clean source tree (zero `.pyc` binaries, modular code) | Clean Source |
| **Automated Test Coverage** | `8` test cases across `2` test file(s) (`391` LOC) | `>= 90%` branch & negative-path coverage | **Expansion Needed** |
| **Audit Readiness Score** | **`90%`** (`AUDIT-v2026.12.19-R3`) | `>= 95%` Constitutional Tier Target | Near Target |
| **Security Findings Identified** | `5` verified findings (`4` Critical/High) | `0` Critical/High open findings | **Actionable Roadmap** |
| **Cross-Repo Contract Parity** | Audited against 40-repo topology & `ci-actions@v2` | `100%` 40-repo alignment | **Tracked in `task-hub`** |

---

## 3. Executive Remediation Directives

1. **Directive P0 (`MR-BR-01-LOCK-TEST-ENDPOINT` · `MR-AUDIT-03-BALE-RECEIPTS`):** Require authenticated `ADMIN_API_SECRET` bearer token (constant-time) on `GET /?test=1` and restrict `chat_id` to allowlisted MetaRang group IDs. *Impact:* Closes critical unauthenticated Bale spam & AI quota-drain vector.
2. **Directive P0 (`MR-BR-02-FAIL-CLOSED-HMAC` · `MR-AUDIT-03-BALE-RECEIPTS`):** Fail closed (HTTP 500/401) when `GITHUB_WEBHOOK_SECRET` is absent, separate `AUDIT_API_KEY` from webhook secret, and use Web Crypto constant-time comparison for all admin/audit tokens. *Impact:* Hardens webhook and admin authentication boundaries.
3. **Directive P1 (`MR-BR-03-KV-40REPO-PARITY` · `MR-INFRA-04-WORKER`):** Add `repo:audit-engine` (`6129972728`) to `kv-seed.json`, mark `repo:security-gate` explicitly as legacy alias, and update `tests/router.test.mjs` to assert 40/40 coverage. *Impact:* Restores 100% KV parity with `repo-topology/topology/repos.json`.
4. **Directive P1 (`MR-BR-04-MODULARIZE-WORKER` · `MR-INFRA-18-BALE-DEDUP`):** Refactor `worker.js` (1,702 LOC) into focused ES modules (`src/auth.js`, `src/bale-pool.js`, `src/dedup.js`, `src/translator.js`, `src/formatters/*`, `src/rpc.js`) and add negative-path security tests. *Impact:* Reduces regression blast radius and improves maintainability.
5. **Directive P2 (`MR-BR-05-RECEIPT-SHARDING` · `MR-AUDIT-03-BALE-RECEIPTS`):** Replace single-key `bale_recent_receipts` RMW with Durable Object or KV list prefix pagination (`bale_receipt:<ts>:<id>`) to eliminate KV 1-write/sec contention. *Impact:* Supports bursty 40-repo parallel release waves without lost receipts.

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/github-bale-router` (`REPO-010`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/github-bale-router`** (`REPO-010` / شناسه عملیاتی `REPO-039`، نسخه `2.2.0` با مجوز `GNU AGPL-3.0`) ورکر متمرکز کلودفلر (`metarang-github-bale-router`) برای مسیردهی وب‌هوک‌های گیت‌هاب و فراخوانی‌های داخلی `BaleRouterRPC` (`WorkerEntrypoint`) به گروه‌های پیام‌رسان بله (`tapi.bale.ai`) در کل سازمان **متاورس رنگ (متارنگ)** است. فایل `worker.js` (`۱٬۷۰۲` خط) شامل استخر ۳ رباته با تحمل خطا (`BALE_BOT_TOKEN_1..3`) و ارسال متن ساده بدون `parse_mode: 'Markdown'`، قفل حذف تکرار معنایی دولایه (`۱۸۰` ثانیه در ایزوله + KV)، موتور ترجمه دوزبانه با واژه‌نامه اختصاصی (Gemini -> Workers AI)، ثبت رسید تحویل قطعی در KV (`GET /audit/bale-receipts`)، قالب‌بندی ۲۲ ستونی اخبار رسانه و مسیردهی اختصاصی گروه بازرسی زیرساخت (`6129972728`) است.

### فرامین اولویت‌دار معماری سازمانی
- **اولویت P0 (`MR-BR-01-LOCK-TEST-ENDPOINT`):** Require authenticated `ADMIN_API_SECRET` bearer token (constant-time) on `GET /?test=1` and restrict `chat_id` to allowlisted MetaRang group IDs.
- **اولویت P0 (`MR-BR-02-FAIL-CLOSED-HMAC`):** Fail closed (HTTP 500/401) when `GITHUB_WEBHOOK_SECRET` is absent, separate `AUDIT_API_KEY` from webhook secret, and use Web Crypto constant-time comparison for all admin/audit tokens.
- **اولویت P1 (`MR-BR-03-KV-40REPO-PARITY`):** Add `repo:audit-engine` (`6129972728`) to `kv-seed.json`, mark `repo:security-gate` explicitly as legacy alias, and update `tests/router.test.mjs` to assert 40/40 coverage.
- **اولویت P1 (`MR-BR-04-MODULARIZE-WORKER`):** Refactor `worker.js` (1,702 LOC) into focused ES modules (`src/auth.js`, `src/bale-pool.js`, `src/dedup.js`, `src/translator.js`, `src/formatters/*`, `src/rpc.js`) and add negative-path security tests.

</div>
