# Executive Architectural Charter — `WORLD-OF-METARANG/faqhub-web` (`REPO-016`)

> **Governance Authority:** `WORLD-OF-METARANG/executive-specs` · **Audit Baseline:** `AUDIT-v2026.12.19-R3` (`stage5b-portals`)  
> **Baseline Commit SHA:** `1f6465a870198f54b0d421998d09656f7f2a7933` · **Criticality Tier:** `Tier-3-Experience-Edge` · **Readiness:** `83%`

---

## 1. Executive Mandate & Architectural Boundaries

`WORLD-OF-METARANG/faqhub-web` (`REPO-016`, `faq-frontend@0.1.0`, `AGPL-3.0-only`) is the **MetaRang / Anjoman-Ham (`انجمن حم`) Community Q&A & Knowledge Base Frontend** (`faqhub.ir`) built on **Next.js 15.5.27** (`output: 'standalone'`), **React 19.1.0**, **TypeScript 5**, **Tailwind CSS 3.4.17**, and **CKEditor 5** fronting `WORLD-OF-METARANG/faqhub-api` (`api.faqhub.ir/api`). Across **149** tracked files (`17,349` non-test LOC, `13` App Router pages, `42` UI components, `1` session route handler `/api/auth/session`, **181** exported symbols, **`0` automated tests**), it implements structured JSON-LD SEO (`src/lib/schema.ts`), `xss`-backed UGC sanitization (`SanitizedContent.tsx`), and baseline CSP/security headers in `next.config.ts`, while carrying critical remediation items: SSR-to-CSR bearer token leakage into `localStorage`, unvalidated `POST /api/auth/session` cookie setting, `279` `liara.ir` lockfile URLs breaking `npm ci`, missing HSTS and `.env.example`, zero automated tests, and a completely stale `origin/main` `README.md` describing a legacy Laravel + Vue 3 app.

- **Science Branch:** `frontend-engineering` (`Web-Portal-SSR-SPA` / `nextjs15-standalone-qa-portal`)
- **Atomic-Lock Peers:** `faqhub-api`, `sso-core`, `shared-sdk`, `i18n-engine`, `ui-ux`, `ci-actions`
- **Mapped Bale Working Group:** `repo:faqhub-web (routed via github-bale-router/kv-seed.json)`

---

## 2. SLA & Forensic Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Current Measured Baseline | Target SLA (`100M+` Scale) | Status |
| :--- | :--- | :--- | :---: |
| **Audit Readiness Score** | `83%` | `>= 95%` | **Hardening Required** |
| **Codebase & Export Surface** | `149` files · `17,349` LOC · `181` symbols | Strict typing + tree-shaken bundles | **Indexed** |
| **Automated Test Coverage** | `0` files · `0` test cases | Unit + E2E + security regression gate | **Critical Zero-Test Gap (`P1`)** |
| **Shared SDK & 7-Lang Parity** | `0` `@world-of-metarang/shared-sdk` imports · `0/7` `i18n-engine` | `100%` Time-Tunnel SSO + 7-locale `i18n-engine` | **Expansion (`P1`)** |
| **Security Headers & Auth** | `SEC-FHW-01` (`HIGH`) | Strict CSP + HSTS + HttpOnly BFF/Sanctum | **Remediation (`P0`)** |

---

## 3. Executive Remediation Directives (`task-hub` Work Packages)

1. **Directive P0 (`MR-FHW-01-BFF-SESSION-AND-NO-LOCALSTORAGE-TOKEN`):** Stop passing `initialToken` from `layout.tsx` to client RSC props and remove `localStorage['auth_token']`; proxy authenticated mutations via a same-origin BFF route that injects the `HttpOnly` cookie as `Authorization: Bearer` server-side; validate tokens in `POST /api/auth/session` against `faqhub-api /auth/me` with strict Origin/CSRF checks. *(Verify: `npm run type-check && npm run lint && npm run build`)*
2. **Directive P0 (`MR-FHW-02-NPMJS-LOCKFILE-HSTS-AND-ENV-EXAMPLE`):** Regenerate `package-lock.json` against `https://registry.npmjs.org/` (`0` `liara.ir` entries); add `Strict-Transport-Security` and nonce-based CSP in `next.config.ts`; add canonical `.env.example`; clean `ecosystem.config.js` port/URL drift and remove deprecated `next export` script. *(Verify: `npm ci && npm run type-check && npm run lint && npm run build`)*
3. **Directive P1 (`MR-FHW-03-UNIT-E2E-TEST-SUITE-AND-CI-QUEUE`):** Establish Vitest unit tests (`sanitize.ts`, `schema.ts`, `api.ts`, `/api/auth/session`) and Playwright smoke E2E specs; update `.github/workflows/metarang-core.yml:37` to `needs: [governance, security-gate]`. *(Verify: `npm run type-check && npm run lint && npm test && npm run build`)*
4. **Directive P1 (`MR-FHW-04-7LANG-I18N-DARK-DEFAULT-AND-SDK`):** Integrate `i18n-engine` 7-locale switching, adopt `@world-of-metarang/shared-sdk` for Time-Tunnel SSO, default `AppLayout.tsx` to MetaRang Dark Mode without flash, and plan Tailwind CSS v4 alignment. *(Verify: `npm run type-check && npm run lint && npm run build`)*

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/faqhub-web` (`REPO-016`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/faqhub-web`** (`REPO-016`، بسته `faq-frontend@0.1.0` با مجوز `GNU AGPL-3.0-only`) **رابط کاربری سامانه پرسش‌وپاسخ و پایگاه دانش متارنگ (`انجمن حم` / `faqhub.ir`)** است که بر پایه **Next.js 15.5.27** (`output: 'standalone'`)، **React 19.1.0**، **TypeScript 5**، **Tailwind CSS 3.4.17** و **CKEditor 5** در برابر API مخزن `WORLD-OF-METARANG/faqhub-api` (`api.faqhub.ir/api`) توسعه یافته است. این مخزن در **۱۴۹** فایل ثبت‌شده (`۱۷٬۳۴۹` خط کد عملیاتی، `۱۳` صفحه App Router، `۴۲` کامپوننت، **۱۸۱** نماد صادرشده و **`۰` تست خودکار**) از پاکسازی محتوای کاربر با کتابخانه `xss`، میکرودیتای JSON-LD و هدرهای پایه CSP بهره می‌برد اما دارای یافته‌های حیاتی شامل نشت توکن SSR به `localStorage`، نبود اعتبارسنجی در `POST /api/auth/session`، وجود ۲۷۹ آدرس آینه `liara.ir` در `package-lock.json`، نبود HSTS و `.env.example`، صفر تست خودکار و قدیمی بودن کامل README قبلی (که به اشتباه یک پروژه Laravel+Vue3 را توصیف می‌کرد) است.

### فرامین اولویت‌دار معماری سازمانی (`stage5b-portals`)
- **اولویت P0 (`MR-FHW-01-BFF-SESSION-AND-NO-LOCALSTORAGE-TOKEN`):** Stop passing `initialToken` from `layout.tsx` to client RSC props and remove `localStorage['auth_token']`; proxy authenticated mutations via a same-origin BFF route that injects the `HttpOnly` cookie as `Authorization: Bearer` server-side; validate tokens in `POST /api/auth/session` against `faqhub-api /auth/me` with strict Origin/CSRF checks.
- **اولویت P0 (`MR-FHW-02-NPMJS-LOCKFILE-HSTS-AND-ENV-EXAMPLE`):** Regenerate `package-lock.json` against `https://registry.npmjs.org/` (`0` `liara.ir` entries); add `Strict-Transport-Security` and nonce-based CSP in `next.config.ts`; add canonical `.env.example`; clean `ecosystem.config.js` port/URL drift and remove deprecated `next export` script.
- **اولویت P1 (`MR-FHW-03-UNIT-E2E-TEST-SUITE-AND-CI-QUEUE`):** Establish Vitest unit tests (`sanitize.ts`, `schema.ts`, `api.ts`, `/api/auth/session`) and Playwright smoke E2E specs; update `.github/workflows/metarang-core.yml:37` to `needs: [governance, security-gate]`.
- **اولویت P1 (`MR-FHW-04-7LANG-I18N-DARK-DEFAULT-AND-SDK`):** Integrate `i18n-engine` 7-locale switching, adopt `@world-of-metarang/shared-sdk` for Time-Tunnel SSO, default `AppLayout.tsx` to MetaRang Dark Mode without flash, and plan Tailwind CSS v4 alignment.

</div>
