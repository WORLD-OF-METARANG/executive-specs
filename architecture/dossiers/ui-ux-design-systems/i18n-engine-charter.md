# Executive Architecture Charter — `WORLD-OF-METARANG/i18n-engine` (`REPO-024`)

> **Governance Tier:** `Tier-1-Mission-Critical` · **Science Branch:** `ui-ux-design-systems` · **Execution Plane:** `AI-Governance-Specs`  
> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Readiness Score:** `89%` · **Baseline SHA:** `6ad6bca3cdce71ce09eab2c80c6aa106544b5541`  
> **Charter Authority:** `WORLD-OF-METARANG/executive-specs` · **Parent Task:** `MR-README-00-INTEL-MESH` (`task-hub#100`)

---

## 1. Strategic Mandate & System Boundaries

`WORLD-OF-METARANG/i18n-engine` (`REPO-024`, `@world-of-metarang/i18n-engine@1.1.0`, `AGPL-3.0-only`) is the authoritative 7-language (`fa-IR`, `en-US`, `ar-SA`, `ru-RU`, `zh-CN`, `tr-TR`, `ja-JP`) localization registry, deterministic key-parity synchronizer (`scripts/sync-i18n-keys.mjs`), SHA-256 contract manifest publisher, and SVG flag repository for **WORLD-OF-METARANG**. Anchored on **Persian (`fa-IR`, RTL)** as the default locale (`isDefault: true`), it synchronizes `1,819` keys across all 7 dictionaries (`678.9 KB`) with verified `100%` byte-for-byte `bundle_sha256` parity (`dce100d2e74e3609a89bb7e4de4b044de8bc044cde9c78950c698ea9f91b06f9`) against `shared-contracts/i18n/locales-manifest.json` and `shared-sdk/src/i18n/locales.ts`.

### Architectural Non-Negotiables
1. **Zero-Override Security Enforcement:** No inline scanner bypasses, strict LF line endings, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), prototype-safe locale dispatch (`Object.create(null)` + `Object.hasOwn()`), and XSS/HTML/SVG sanitization gates on every translation PR.
2. **Cryptographic 3-Repo Contract Lock:** Every change to `registry/locales.json` or `lang/*.json` must atomically update `bundle_sha256` across `i18n-engine`, `shared-contracts`, and `shared-sdk` with zero silent `dist/` drift.
3. **Isomorphic 100M+ Scale Delivery:** Runtime dictionary access must support memoized caching, namespace splitting, and browser/Edge Workers environments without synchronous blocking `node:fs` reads.
4. **7-Language & Bilingual Traceability:** Public documentation maintains full 7-locale parity (`en, fa, ar, ru, zh, tr, ja`) and bilingual task handoff (`docs/tasks/<TASK-UID>/README.md`).

---

## 2. Ground-Truth Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Baseline Measurement | Target Enterprise SLA | Status |
| :--- | :--- | :--- | :---: |
| **Cross-Repo SHA-256 Parity** | `100%` match (`dce100d2e74e3609...`, `7` locales, `1,819` keys) | `100%` deterministic parity across `i18n-engine` / `shared-contracts` / `shared-sdk` | **Verified Green** |
| **Source & Asset Footprint** | `293` files (`272` SVGs = `1.84 MB`, `313` script/workflow LOC) | Pruned active SVGs (`< 100 KB`), zero corrupt SVG (`flags/svg.svg`), isomorphic `./edge` entry | **Cleanup Required** |
| **Automated Test Coverage** | `2` tests across `1` test file (`26` LOC, `100%` pass) | `>= 90%` branch, negative-path security, XSS, ICU & drift coverage | **Expansion Needed** |
| **Audit Readiness Score** | **`89%`** (`AUDIT-v2026.12.19-R3`) | `>= 95%` Enterprise Tier Target | Remediation Required |
| **Security & Quality Findings** | `6` verified findings (`3` High, `3` Medium) | `0` Critical/High open findings | **Actionable Roadmap** |

---

## 3. Executive Remediation Directives

1. **Directive P0 (`MR-I18N-01`):** Harden `SAFE_PATHS` with null-prototype lookup, add XSS/HTML/ICU validators, enforce byte-exact `--check` for `dist/index.mjs` and `dist/index.d.ts`, and remove mutating `pretest`.
2. **Directive P0 (`MR-I18N-02`):** Enforce `ai-spec-gate.needs: [governance, security-gate]`, least-privilege job permissions, `.github/CODEOWNERS:11` fix, and missing constitutional files (`SECURITY.md`, `metarang.dna.json`, `AGENTS.md`, `.gitattributes`).
3. **Directive P1 (`MR-I18N-03`):** Translate leaked Persian key `"1000"` across 6 locales and `29` untranslated English keys in `lang/fa.json`, harmonize `"MetaRGB"` -> `"MetaRang"`, and atomically resync `shared-contracts` & `shared-sdk`.
4. **Directive P1 (`MR-I18N-04`):** Deliver memoized isomorphic `./edge` entry (zero `node:fs`), safe ICU/bidi formatter, and dynamic `7+N` generation from `registry/locales.json`.
5. **Directive P2 (`MR-I18N-05`):** Delete corrupted `flags/svg.svg`, prune `265` unreferenced SVGs (`1.83 MB` bloat) with SVGO/XSS CI gate, and reconcile `repo-topology/topology/repos.json` science branch.

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/i18n-engine` (`REPO-024`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/i18n-engine`** (`REPO-024`) رجیستری رسمی ۷ زبانه (`fa, en, ar, ru, zh, tr, ja`) و موتور همگام‌سازی `۱٬۸۱۹` کلید ترجمه **متاورس رنگ (متارنگ)** است که با زبان **فارسی (`fa-IR`، RTL)** به‌عنوان پیش‌فرض، تطابق ۱۰۰٪ بایت‌به‌بایت (`bundle_sha256: dce100d2e74e3609...`) با `shared-contracts` و `shared-sdk` برقرار می‌کند.

### فرامین اولویت‌دار معماری سازمانی
- **فرمان P0 (`MR-I18N-01`):** ایمن‌سازی `SAFE_PATHS` در برابر زنجیره پروتوتایپ، افزودن اعتبارسنج XSS/HTML/ICU و بررسی بایت‌به‌بایت `--check` برای `dist/index.mjs` و `dist/index.d.ts`.
- **فرمان P0 (`MR-I18N-02`):** اصلاح `ai-spec-gate.needs: [governance, security-gate]`، محدودسازی مجوزها، اصلاح `.github/CODEOWNERS:11` و استقرار فایل‌های حاکمیتی.
- **فرمان P1 (`MR-I18N-03`):** رفع نشت ترجمه‌نشده کلید `"1000"` در ۶ زبان و `29` کلید انگلیسی در `fa.json` همراه با همگام‌سازی اتمی `shared-contracts` و `shared-sdk`.
- **فرمان P1 (`MR-I18N-04`):** ارائه ورودی ایزومورفیک `./edge` با کش حافظه، فرمت‌ساز ایمن ICU/Bidi و توسعه پویا به `7+N` زبان.
- **فرمان P2 (`MR-I18N-05`):** حذف `flags/svg.svg` خراب، پاک‌سازی `265` پرچم بلااستفاده (`1.83 MB`) و همگام‌سازی شاخه علمی در `repo-topology`.

</div>
