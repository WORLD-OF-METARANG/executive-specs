# Executive Architectural Charter — `WORLD-OF-METARANG/admin-panel` (`REPO-021`)

> **Governance Authority:** `WORLD-OF-METARANG/executive-specs` · **Audit Baseline:** `AUDIT-v2026.12.19-R3` (`stage5b-portals`)  
> **Baseline Commit SHA:** `3392406d7161df69d310f8b34976adf549310580` · **Criticality Tier:** `Tier-2-Core-Domain` · **Readiness:** `91%`

---

## 1. Executive Mandate & Architectural Boundaries

`WORLD-OF-METARANG/admin-panel` (`REPO-021`, `AGPL-3.0-only`) is the centralized **Metarang Operations & Microservices Administration Portal** pairing a **Laravel 13 / PHP 8.4** JSON API (`52` API controllers, `83` Eloquent models, `33` domain services, `100` migrations, `17` Spatie RBAC roles, Spatie Activitylog, SQLite-backed game translation studio, and HMAC/secret content-invalidation webhooks documented in `docs/content-webhooks.openapi.json`) with a **Vue 3.5.44 / Vite 8.3.5 / PrimeVue 4 / Tailwind CSS 4** RTL Persian SPA (`52` Vue pages, `53` reusable components, Dark-Mode default via `themeStore.js`). Across **881** tracked files (`67,755` non-test LOC, `44,786` PHPUnit test LOC covering `1,865` test cases, **513** indexed PHP/JS/TS/Vue/workflow symbols), it maintains an exceptional **98%** backend coverage gate while exhibiting specific SPA token storage, CSP, container runtime (`php artisan serve`), and cross-repo alignment debt.

- **Science Branch:** `frontend-engineering` (`Web-Portal-SSR-SPA` / `laravel13-vue3-spa-docker`)
- **Atomic-Lock Peers:** `core-microservices`, `web-nextjs`, `app-reactjs`, `sso-core`, `shared-contracts`, `i18n-engine`, `ui-ux`, `ci-actions`
- **Mapped Bale Working Group:** `repo:admin-panel (routed via github-bale-router/kv-seed.json)`

---

## 2. SLA & Forensic Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Current Measured Baseline | Target SLA (`100M+` Scale) | Status |
| :--- | :--- | :--- | :---: |
| **Audit Readiness Score** | `91%` | `>= 95%` | **Hardening Required** |
| **Codebase & Export Surface** | `881` files · `67,755` LOC · `513` symbols | Strict typing + tree-shaken bundles | **Indexed** |
| **Automated Test Coverage** | `148` files · `1,865` test cases | Unit + E2E + security regression gate | **98% Backend Gate / 0 Frontend Tests** |
| **Shared SDK & 7-Lang Parity** | `0` `@world-of-metarang/shared-sdk` imports · `0/7` `i18n-engine` | `100%` Time-Tunnel SSO + 7-locale `i18n-engine` | **Expansion (`P1`)** |
| **Security Headers & Auth** | `SEC-AP-01` (`HIGH`) | Strict CSP + HSTS + HttpOnly BFF/Sanctum | **Remediation (`P0`)** |

---

## 3. Executive Remediation Directives (`task-hub` Work Packages)

1. **Directive P0 (`MR-AP-01-COOKIE-ONLY-AUTH-AND-CSP`):** Eliminate `localStorage['admin_token']` in `resources/js/utils/api.ts` and `authStore.js` in favor of strict HttpOnly Sanctum SPA session cookies + CSRF; add strict `Content-Security-Policy` (nonce `script-src`, `frame-ancestors 'none'`, `object-src 'none'`) in `SecurityHeaders.php`. *(Verify: `composer test && npm run build`)*
2. **Directive P0 (`MR-AP-02-PRODUCTION-PHP-FPM-NONROOT`):** Replace `php artisan serve` in `docker/php/Dockerfile:177` with PHP-FPM + Nginx (or FrankenPHP/Octane) running under non-root `USER www-data`; replace `env('FRONT_END_URL')` in `app.blade.php:18` with `config('app.frontend_url')`; redact `.env.example:91` Sentry DSN and sync `composer.json` license to `AGPL-3.0-only`. *(Verify: `docker build -f docker/php/Dockerfile . && composer test:coverage`)*
3. **Directive P1 (`MR-AP-03-FRONTEND-TESTS-CI-QUEUE-AND-RBAC-SYNC`):** Add Vitest + ESLint (`npm run lint`, `npm run typecheck`, `npm test`) for `resources/js/`; fix `menuConfig.js:34,38` (`super-admin` inclusion & permission typo); update `.github/workflows/metarang-core.yml:37` to `needs: [governance, security-gate]`. *(Verify: `npm run build && composer test`)*
4. **Directive P2 (`MR-AP-04-DROP-JQUERY-AND-7LANG-ADMIN-UI`):** Remove legacy `jquery`/`select2` (`161 kB`) in favor of PrimeVue 4, resolve `ckeditor5` 46.x/47.x license alignment, and wire `i18n-engine` 7-locale switching into the Admin SPA shell. *(Verify: `npm run build && composer test`)*

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/admin-panel` (`REPO-021`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/admin-panel`** (`REPO-021` با مجوز `GNU AGPL-3.0-only`) **پرتال مرکزی مدیریت عملیات و میکروسرویس‌های متارنگ** است که یک API مبتنی بر **Laravel 13 / PHP 8.4** (`۵۲` کنترلر API، `۸۳` مدل Eloquent، `۳۳` سرویس دامنه، `۱۰۰` مایگریشن، `۱۷` نقش Spatie RBAC، ثبت وقایع Spatie Activitylog، استودیوی ترجمه مبتنی بر SQLite و وب‌هوک‌های بازسازی کش مستندشده در `docs/content-webhooks.openapi.json`) را با یک SPA راست‌به‌چپ فارسی بر پایه **Vue 3.5.44 / Vite 8.3.5 / PrimeVue 4 / Tailwind CSS 4** (`۵۲` صفحه Vue، `۵۳` کامپوننت، پیش‌فرض حالت تاریک در `themeStore.js`) ترکیب می‌کند. این مخزن در **۸۸۱** فایل ثبت‌شده (`۶۷٬۷۵۵` خط کد عملیاتی، `۴۴٬۷۸۶` خط کد تست PHPUnit شامل `۱٬۸۶۵` سناریوی آزمون، **۵۱۳** نماد نمایه‌سازی‌شده) از پوشش تست بک‌اند کم‌نظیر ۹۸٪ برخوردار است و بدهی‌های مشخصی در ذخیره توکن SPA، هدر CSP، سرور کانتینری تولید و هم‌ترازی بین‌مخزنی دارد.

### فرامین اولویت‌دار معماری سازمانی (`stage5b-portals`)
- **اولویت P0 (`MR-AP-01-COOKIE-ONLY-AUTH-AND-CSP`):** Eliminate `localStorage['admin_token']` in `resources/js/utils/api.ts` and `authStore.js` in favor of strict HttpOnly Sanctum SPA session cookies + CSRF; add strict `Content-Security-Policy` (nonce `script-src`, `frame-ancestors 'none'`, `object-src 'none'`) in `SecurityHeaders.php`.
- **اولویت P0 (`MR-AP-02-PRODUCTION-PHP-FPM-NONROOT`):** Replace `php artisan serve` in `docker/php/Dockerfile:177` with PHP-FPM + Nginx (or FrankenPHP/Octane) running under non-root `USER www-data`; replace `env('FRONT_END_URL')` in `app.blade.php:18` with `config('app.frontend_url')`; redact `.env.example:91` Sentry DSN and sync `composer.json` license to `AGPL-3.0-only`.
- **اولویت P1 (`MR-AP-03-FRONTEND-TESTS-CI-QUEUE-AND-RBAC-SYNC`):** Add Vitest + ESLint (`npm run lint`, `npm run typecheck`, `npm test`) for `resources/js/`; fix `menuConfig.js:34,38` (`super-admin` inclusion & permission typo); update `.github/workflows/metarang-core.yml:37` to `needs: [governance, security-gate]`.
- **اولویت P2 (`MR-AP-04-DROP-JQUERY-AND-7LANG-ADMIN-UI`):** Remove legacy `jquery`/`select2` (`161 kB`) in favor of PrimeVue 4, resolve `ckeditor5` 46.x/47.x license alignment, and wire `i18n-engine` 7-locale switching into the Admin SPA shell.

</div>
