# Executive Architectural Charter — `WORLD-OF-METARANG/web-nextjs` (`REPO-012`)

> **Governance Authority:** `WORLD-OF-METARANG/executive-specs` · **Audit Baseline:** `AUDIT-v2026.12.19-R3` (`stage5a-portals`)  
> **Baseline Commit SHA:** `2131b66eb100ab13ec20d700cb9f4d6a18d58bd3` · **Criticality Tier:** `Tier-1-Mission-Critical` · **Readiness:** `85%`

---

## 1. Executive Mandate & Architectural Boundaries

`WORLD-OF-METARANG/web-nextjs` (`REPO-012`, `AGPL-3.0-only`) is the public multilingual SSR/ISR web portal of the **WORLD-OF-METARANG** ecosystem (`metarang.com`), engineered on Next.js `16.4.3` (App Router, `output: 'standalone'`), React `19.2.8`, TypeScript `5.9.3`, Tailwind CSS `4.3.3`, MUI v6, MapLibre GL `6.4.1`, and Three.js `0.185`. Across **871** tracked files (`67,774` non-test code LOC, `5,960` test LOC, **707** exported symbols, `31` localized App Router pages under `src/app/[lang]/`, `8` API Route Handlers, and `22` JSON-LD schemas validated via `@schemaorg-rs/wasm`), it delivers SEO-indexed citizen profiles, citizen levels, news/articles, education video academies, calendar events, whitepaper, and 3D model/video proxy endpoints backed by `179` automated Vitest + Playwright tests.

- **Science Branch:** `frontend-engineering` (`Web-Portal-SSR-SPA` / `nextjs-standalone-ssr-isr`)
- **Atomic-Lock Peers:** `shared-sdk`, `i18n-engine`, `ui-ux`, `core-microservices`, `admin-panel`, `sso-web`, `ci-actions`
- **Mapped Bale Working Group:** `5243326621` (`repo:web-nextjs`)

---

## 2. SLA & Forensic Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Current Measured Baseline | Target SLA (`100M+` Scale) | Status |
| :--- | :--- | :--- | :---: |
| **Audit Readiness Score** | `85%` | `>= 95%` | **Hardening Required** |
| **Codebase & Export Surface** | `871` files · `67,774` LOC · `707` symbols | Strict TS + tree-shaken bundles | **Indexed** |
| **Automated Test Coverage** | `25` files · `179` test cases | Unit + E2E + security regression gate | **Strong E2E / Unit Gap** |
| **Shared SDK & 7-Lang Parity** | `0` `@world-of-metarang/shared-sdk` imports | `100%` Time-Tunnel PKCE + 7-locale `i18n-engine` | **Expansion (`P1`)** |
| **Security Headers & Auth** | `SEC-WN-01` (`CRITICAL`) | Strict CSP + HSTS + Fail-Closed Auth/HMAC | **Remediation (`P0`)** |

---

## 3. Executive Remediation Directives (`task-hub` Work Packages)

1. **Directive P0 (`MR-WN-01-LOCK-INSPECTOR-AND-HMAC`):** Enforce `isWebhookInspectorAdmin(request)` on `GET`/`DELETE /api/dev/webhook-inspector`, consolidate duplicate webhook routes, verify HMAC-SHA256 (`CACHE_INVALIDATION_HMAC_SECRET`) via `crypto.timingSafeEqual`, and redact secrets from captured observations. *(Verify: `npm run test:unit -- src/app/[lang]/api/webhook/route.test.ts src/lib/webhook-inspector/store.test.ts && npm run typecheck`)*
2. **Directive P0 (`MR-WN-02-CSP-AND-XSS-SANITIZATION`):** Add strict `Content-Security-Policy`, `HSTS`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, and `Permissions-Policy` in `next.config.js`, remove plaintext `http://` `remotePatterns`, and route all 20+ `dangerouslySetInnerHTML` sinks through a single DOMPurify/HTML sanitizer. *(Verify: `npm run lint && npm run test:unit && npm run build`)*
3. **Directive P1 (`MR-WN-03-CI-QUEUE-AND-7LANG-HTML-DIR`):** Set `ai-spec-gate.needs: [governance, security-gate]` in `.github/workflows/metarang-core.yml`, move `dir={langData.direction}` onto `<html lang={lang} dir={langData.direction}>` in `src/app/[lang]/layout.tsx`, and expand `MOCK_ACTIVE_LANGUAGES` to all 7 official locales (`fa,en,ar,ru,zh,tr,ja`). *(Verify: `npm run test:unit -- src/middleware.test.ts && npm run typecheck`)*
4. **Directive P1 (`MR-WN-04-SHARED-SDK-SSO-INTEGRATION`):** Adopt `@world-of-metarang/shared-sdk` (`./i18n`, `./sso`, `./contracts`) for `I18N_BUNDLE_SHA256` verification, `isValidCitizenId()`, and Time-Tunnel OAuth 2.1 + PKCE sign-in buttons instead of hardcoded links. *(Verify: `npm run typecheck && npm run test:unit && npm run build`)*
5. **Directive P2 (`MR-WN-05-CAROUSEL-UI-CONSOLIDATION`):** Consolidate 4 redundant carousel libraries (`swiper`, `react-slick`, `keen-slider`, `embla-carousel-react`) to a single tree-shaken primitive aligned with `ui-ux` tokens and remove duplicate root `env.example` / `LICENSE.txt`. *(Verify: `ANALYZE=true npm run build && npm run test:unit`)*

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/web-nextjs` (`REPO-012`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/web-nextjs`** (`REPO-012` با مجوز `GNU AGPL-3.0`) پرتال عمومی چندزبانه و مبتنی بر SSR/ISR زیست‌بوم **متاورس رنگ (متارنگ)** روی دامنه `metarang.com` است که با Next.js `16.4.3` (معماری App Router و خروجی `standalone`)، React `19.2.8`، TypeScript `5.9.3`، Tailwind CSS `4.3.3`، MUI v6، MapLibre GL `6.4.1` و Three.js `0.185` ساخته شده است. این مخزن شامل **۸۷۱** فایل ثبت‌شده (`۶۷٬۷۷۴` خط کد غیرتستی، `۵٬۹۶۰` خط تست، **۷۰۷** نماد صادرشده، `۳۱` صفحه بومی‌سازی‌شده زیر `src/app/[lang]/`، `۸` مسیر API، `۲۲` اسکیمای JSON-LD با اعتبارسنج `@schemaorg-rs/wasm` و `۱۷۹` آزمون خودکار Vitest و Playwright) برای صفحات شهروندان، سطوح شهروندی، اخبار، مقالات، آموزش، تقویم و وایت‌پیپر است.

### فرامین اولویت‌دار معماری سازمانی (`stage5a-portals`)
- **اولویت P0 (`MR-WN-01-LOCK-INSPECTOR-AND-HMAC`):** Enforce `isWebhookInspectorAdmin(request)` on `GET`/`DELETE /api/dev/webhook-inspector`, consolidate duplicate webhook routes, verify HMAC-SHA256 (`CACHE_INVALIDATION_HMAC_SECRET`) via `crypto.timingSafeEqual`, and redact secrets from captured observations.
- **اولویت P0 (`MR-WN-02-CSP-AND-XSS-SANITIZATION`):** Add strict `Content-Security-Policy`, `HSTS`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, and `Permissions-Policy` in `next.config.js`, remove plaintext `http://` `remotePatterns`, and route all 20+ `dangerouslySetInnerHTML` sinks through a single DOMPurify/HTML sanitizer.
- **اولویت P1 (`MR-WN-03-CI-QUEUE-AND-7LANG-HTML-DIR`):** Set `ai-spec-gate.needs: [governance, security-gate]` in `.github/workflows/metarang-core.yml`, move `dir={langData.direction}` onto `<html lang={lang} dir={langData.direction}>` in `src/app/[lang]/layout.tsx`, and expand `MOCK_ACTIVE_LANGUAGES` to all 7 official locales (`fa,en,ar,ru,zh,tr,ja`).
- **اولویت P1 (`MR-WN-04-SHARED-SDK-SSO-INTEGRATION`):** Adopt `@world-of-metarang/shared-sdk` (`./i18n`, `./sso`, `./contracts`) for `I18N_BUNDLE_SHA256` verification, `isValidCitizenId()`, and Time-Tunnel OAuth 2.1 + PKCE sign-in buttons instead of hardcoded links.
- **اولویت P2 (`MR-WN-05-CAROUSEL-UI-CONSOLIDATION`):** Consolidate 4 redundant carousel libraries (`swiper`, `react-slick`, `keen-slider`, `embla-carousel-react`) to a single tree-shaken primitive aligned with `ui-ux` tokens and remove duplicate root `env.example` / `LICENSE.txt`.

</div>
