# Executive Architecture Charter — `WORLD-OF-METARANG/metarang-media` (`REPO-011`)

> **Governance Tier:** `Tier-2-Core-Domain` · **Science Branch:** `ai-mcp-graph` · **Execution Plane:** `AI-Governance-Specs`  
> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Readiness Score:** `86%` · **Baseline SHA:** `5e358511c219b2df9dbf875371a435de7d4ebe87`  
> **Charter Authority:** `WORLD-OF-METARANG/executive-specs` · **Parent Task:** `MR-README-00-INTEL-MESH` (`task-hub#100`)

---

## 1. Strategic Mandate & System Boundaries

`WORLD-OF-METARANG/metarang-media` (`REPO-011` / operational alias `REPO-035`) is the centralized bilingual SEO/GEO knowledge hub, AI-crawler index (`llms.txt`, `llms-full.txt`, `sitemap-discussions.xml`), 16-category GitHub Discussions registry, and Governance Vault #5 (`geo-dossiers/`) for **WORLD-OF-METARANG**. Its zero-dependency Node.js 22 ESM builder (`scripts/build-seo-geo-index.mjs`, `160` LOC) enforces the uncapped `>350` pure-prose-word bilingual depth gate (`MIN_PROSE_WORDS_PER_LANG = 351`), generates `Schema.org TechArticle` JSON-LD + HTML5 Microdata records, and pairs with daily automated `media-status.json` and `specialist-rankings.json` archives (`archives/2026/...`) across `42` tracked files (`220` source/workflow LOC, `1` automated test).

### Architectural Non-Negotiables
1. **Zero-Override Security Enforcement:** No inline SAST or secret-scanner suppressions, no `secrets: inherit`, strict LF line endings, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), and full 40-character Commit SHA pinning on every third-party GitHub Action.
2. **Fail-Closed Auth, Prompt-Injection & Deserialization Integrity:** All engineering/admin endpoints, WebSockets, and RPCs must fail closed with constant-time/JWKS auth; untrusted inputs, RSS/code docstrings, and crawler artifacts must be strictly escaped/bounded; unsafe pickle/`torch.load`/`eval` paths must be eliminated.
3. **Atomic-Lock Blast-Radius Control:** Breaking modifications affecting `task-hub`, `github-bale-router`, `audit-engine`, `repo-topology`, `i18n-engine` require pre-merge blast-radius verification via `WORLD-OF-METARANG/code-graph` and linked `task-hub` governance.
4. **7-Language & Bilingual Traceability:** Public documentation maintains full 7-locale parity (`en, fa, ar, ru, zh, tr, ja`) and bilingual task handoff (`docs/tasks/<TASK-UID>/README.md`).

---

## 2. Ground-Truth Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Baseline Measurement | Target Enterprise SLA | Status |
| :--- | :--- | :--- | :---: |
| **Source & Workflow Footprint** | `42` files (`220` source/workflow LOC, `6` symbols) | Clean source tree (zero `.pyc`/runtime binaries, modular code) | Clean Source |
| **Automated Test Coverage** | `1` test cases across `1` test file(s) (`43` LOC) | `>= 90%` branch & negative-path security coverage | **Expansion Needed** |
| **Audit Readiness Score** | **`86%`** (`AUDIT-v2026.12.19-R3`) | `>= 95%` Enterprise Tier Target | Remediation Required |
| **Security Findings Identified** | `5` verified findings (`3` Critical/High) | `0` Critical/High open findings | **Actionable Roadmap** |
| **Cross-Repo Contract Parity** | Audited against 40-repo topology, RPCs & `ci-actions@v2` | `100%` 40-repo alignment | **Tracked in `task-hub`** |

---

## 3. Executive Remediation Directives

1. **Directive P0 (`MR-MED-01`):** Harden SEO/GEO Microdata, JSON-LD, XML & `llms.txt` Sanitization — Escape all HTML/attribute values in `microdataHtml`, escape `<` as `\u003c` for JSON-LD, validate `https://` URLs and slug/repo allowlists, XML-escape `sitemap-discussions.xml`, filter `c.enabled`, strip invisible Unicode/HTML tags, and achieve JSON-LD/Microdata parity.
2. **Directive P0 (`MR-MED-02`):** Fix CI Sequential AI Gate, Archive Path-Ignore & Missing Constitutional Files — Set `ai-spec-gate.needs: [governance, security-gate]`, add `paths-ignore: ['archives/**']` on `push.main`, scope job permissions, reconcile `AGPL-3.0` license, add `LICENSE`, `SECURITY.md`, `metarang.dna.json`, `GEMINI.md`, `.gitattributes`, and fix `.github/CODEOWNERS:11`.
3. **Directive P1 (`MR-MED-03`):** Enforce Byte-Exact `--check` Drift Gate & Sync 40-Repo GEO Artifacts — Upgrade `--check` to compare generated vs disk bytes + validate XML/JSON schemas, remove mutating `pretest`, update `total_repositories` to `40`, expand `llms-full.txt` and `sitemap-discussions.xml` (`<lastmod>` + individual discussions).
4. **Directive P1 (`MR-MED-04`):** Eliminate Git Bloat, Bot Leaderboard Pollution & `state.json` 1 MB Ceiling — Store SHA-256 digest in `last_archive_hash`, exclude `*[bot]` from XP rankings, debounce `429`/`999` channel flaps, and commit atomic snapshots via Git Trees API or move 30-min telemetry to R2/KV with monthly rollups.
5. **Directive P2 (`MR-MED-05`):** Unify Cross-Repo Discussion/Bale/Sheet Contracts & Expand Tests to >=95% — Consolidate `staged-publication-queue.js` and `github-bale-router` (`pure prose words` regex + 22-col Sheet channel mapping) on `metarang-media` schemas and add comprehensive unit, security/XSS, CLI drift, and schema tests.

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/metarang-media` (`REPO-011`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/metarang-media`** (`REPO-011` / شناسه عملیاتی `REPO-035`) قطب مرکزی رسانه دوزبانه SEO/GEO، نمایه‌ساز خزنده‌های هوش مصنوعی (`llms.txt`, `llms-full.txt`, `sitemap-discussions.xml`)، رجیستری ۱۶ دسته دیسکاشن گیت‌هاب و خزانه حاکمیتی شماره ۵ (`geo-dossiers/`) در **متاورس رنگ (متارنگ)** است. موتور ESM مبتنی بر Node.js 22 بدون وابستگی خارجی (`scripts/build-seo-geo-index.mjs`، `۱۶۰` خط) دروازه عمق نثر خالص بیش از `۳۵۰` کلمه در هر زبان (`MIN_PROSE_WORDS_PER_LANG = 351`) را اعمال کرده، رکوردهای `Schema.org TechArticle` (JSON-LD و Microdata) را تولید می‌کند و در کنار آرشیوهای روزانه `media-status.json` و `specialist-rankings.json` در `۴۲` فایل (`۲۲۰` خط کد/ورک‌فلو و `۱` تست واحد) عمل می‌نماید.

### فرامین اولویت‌دار معماری سازمانی
- **اولویت P0 (`MR-MED-01` — Harden SEO/GEO Microdata, JSON-LD, XML & `llms.txt` Sanitization):** Escape all HTML/attribute values in `microdataHtml`, escape `<` as `\u003c` for JSON-LD, validate `https://` URLs and slug/repo allowlists, XML-escape `sitemap-discussions.xml`, filter `c.enabled`, strip invisible Unicode/HTML tags, and achieve JSON-LD/Microdata parity.
- **اولویت P0 (`MR-MED-02` — Fix CI Sequential AI Gate, Archive Path-Ignore & Missing Constitutional Files):** Set `ai-spec-gate.needs: [governance, security-gate]`, add `paths-ignore: ['archives/**']` on `push.main`, scope job permissions, reconcile `AGPL-3.0` license, add `LICENSE`, `SECURITY.md`, `metarang.dna.json`, `GEMINI.md`, `.gitattributes`, and fix `.github/CODEOWNERS:11`.
- **اولویت P1 (`MR-MED-03` — Enforce Byte-Exact `--check` Drift Gate & Sync 40-Repo GEO Artifacts):** Upgrade `--check` to compare generated vs disk bytes + validate XML/JSON schemas, remove mutating `pretest`, update `total_repositories` to `40`, expand `llms-full.txt` and `sitemap-discussions.xml` (`<lastmod>` + individual discussions).
- **اولویت P1 (`MR-MED-04` — Eliminate Git Bloat, Bot Leaderboard Pollution & `state.json` 1 MB Ceiling):** Store SHA-256 digest in `last_archive_hash`, exclude `*[bot]` from XP rankings, debounce `429`/`999` channel flaps, and commit atomic snapshots via Git Trees API or move 30-min telemetry to R2/KV with monthly rollups.
- **اولویت P2 (`MR-MED-05` — Unify Cross-Repo Discussion/Bale/Sheet Contracts & Expand Tests to >=95%):** Consolidate `staged-publication-queue.js` and `github-bale-router` (`pure prose words` regex + 22-col Sheet channel mapping) on `metarang-media` schemas and add comprehensive unit, security/XSS, CLI drift, and schema tests.

</div>
