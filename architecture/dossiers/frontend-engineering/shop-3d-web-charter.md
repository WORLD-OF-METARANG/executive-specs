# Executive Architectural Charter — `WORLD-OF-METARANG/shop-3d-web` (`REPO-015`)

> **Governance Authority:** `WORLD-OF-METARANG/executive-specs` · **Audit Baseline:** `AUDIT-v2026.12.19-R3` (`stage5b-portals`)  
> **Baseline Commit SHA:** `f30023c647be6fef5e41de82a727929baaafe7f8` · **Criticality Tier:** `Tier-2-Core-Domain` · **Readiness:** `85%`

---

## 1. Executive Mandate & Architectural Boundaries

`WORLD-OF-METARANG/shop-3d-web` (`REPO-015`, `3drgb-frontend@0.1.0`, `AGPL-3.0-only`) is the **3D RGB (`سه‌بعدی متا`) 3D Digital Asset Marketplace Storefront & Admin UI** built on **Next.js 16.3.8** (`output: 'standalone'`), **React 19.2.4**, **TypeScript 5**, **Tailwind CSS 4**, and **Three.js 0.185.1** fronting `WORLD-OF-METARANG/shop-3d-api` (`/api/v1` OpenAPI 3.1.0). Spanning **238** tracked files (`15,133` non-test LOC, `342` Playwright E2E LOC across `12` spec files / `23` cases, **357** exported symbols, `38` App Router pages including `16` `/admin/*` pages, plus `/api/health` and `/api/sentry-test`), it renders interactive GLB avatars via `AvatarViewer.tsx` (`WebGLRenderer` + `GLTFLoader` + `OrbitControls`), uses Laravel Sanctum cookie/XSRF authentication (`lib/api-client.ts`), and shows high-priority hardening opportunities in HTTP security headers/CSP, regex HTML sanitization, client-only `/admin/*` gating (`proxy.ts` no-op), WebGL GPU disposal, and `package-lock.json` registry reproducibility.

- **Science Branch:** `frontend-engineering` (`Web-Portal-SSR-SPA` / `nextjs16-standalone-threejs-storefront`)
- **Atomic-Lock Peers:** `shop-3d-api`, `sso-core`, `assets-3d-models`, `shared-sdk`, `i18n-engine`, `ui-ux`, `ci-actions`
- **Mapped Bale Working Group:** `repo:shop-3d-web (routed via github-bale-router/kv-seed.json)`

---

## 2. SLA & Forensic Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Current Measured Baseline | Target SLA (`100M+` Scale) | Status |
| :--- | :--- | :--- | :---: |
| **Audit Readiness Score** | `85%` | `>= 95%` | **Hardening Required** |
| **Codebase & Export Surface** | `238` files · `15,133` LOC · `357` symbols | Strict typing + tree-shaken bundles | **Indexed** |
| **Automated Test Coverage** | `12` files · `23` test cases | Unit + E2E + security regression gate | **Strong E2E / Unit Gap** |
| **Shared SDK & 7-Lang Parity** | `0` `@world-of-metarang/shared-sdk` imports · `0/7` `i18n-engine` | `100%` Time-Tunnel SSO + 7-locale `i18n-engine` | **Expansion (`P1`)** |
| **Security Headers & Auth** | `SEC-S3W-01` (`HIGH`) | Strict CSP + HSTS + HttpOnly BFF/Sanctum | **Remediation (`P0`)** |

---

## 3. Executive Remediation Directives (`task-hub` Work Packages)

1. **Directive P0 (`MR-S3W-01-SECURITY-HEADERS-AND-DOMPURIFY`):** Add strict `headers()` in `next.config.ts` (CSP, HSTS, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy`), remove `**.example.com` remotePattern, and replace regex `lib/sanitize-html.ts` with `isomorphic-dompurify` or `sanitize-html` backed by XSS unit tests. *(Verify: `npx tsc --noEmit && npm run lint && npm run build`)*
2. **Directive P0 (`MR-S3W-02-NPMJS-LOCKFILE-AND-BFF-ADMIN-PROXY`):** Regenerate `package-lock.json` against `https://registry.npmjs.org/` (`0` `liara.ir` entries so `npm ci` passes everywhere) and proxy `/api/v1/*` + `/sanctum/*` through `proxy.ts` to enforce server-side session checks on `/admin/*`. *(Verify: `npm ci && npx tsc --noEmit && npm run build`)*
3. **Directive P1 (`MR-S3W-03-WEBGL-DISPOSAL-UNIT-TESTS-AND-CI-QUEUE`):** Dispose Three.js geometry/materials/textures and pause rAF on `visibilitychange` in `AvatarViewer.tsx`; add `typecheck` + Vitest unit suite; update `.github/workflows/metarang-core.yml:37` to `needs: [governance, security-gate]`. *(Verify: `npx tsc --noEmit && npm run lint && npm run build`)*
4. **Directive P1 (`MR-S3W-04-7LANG-I18N-DARK-DEFAULT-AND-SDK`):** Integrate `i18n-engine` 7-locale switching, adopt `@world-of-metarang/shared-sdk` for Time-Tunnel SSO, and align `AppShell.tsx` to MetaRang Dark-Mode default without light-mode flash. *(Verify: `npx tsc --noEmit && npm run lint && npm run build`)*

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/shop-3d-web` (`REPO-015`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/shop-3d-web`** (`REPO-015`، بسته `3drgb-frontend@0.1.0` با مجوز `GNU AGPL-3.0-only`) **فروشگاه آنلاین و پنل مدیریت دارایی‌های سه‌بعدی متارنگ (`سه‌بعدی متا` / 3D RGB)** است که بر پایه **Next.js 16.3.8** (`output: 'standalone'`)، **React 19.2.4**، **TypeScript 5**، **Tailwind CSS 4** و **Three.js 0.185.1** در برابر API مخزن `WORLD-OF-METARANG/shop-3d-api` (`/api/v1` با مشخصات OpenAPI 3.1.0) پیاده‌سازی شده است. این مخزن در **۲۳۸** فایل ثبت‌شده (`۱۵٬۱۳۳` خط کد عملیاتی، `۳۴۲` خط تست Playwright در `۱۲` فایل و `۲۳` سناریو، **۳۵۷** نماد صادرشده، `۳۸` صفحه App Router شامل `۱۶` صفحه `/admin/*`) آواتارهای GLB را با `AvatarViewer.tsx` رندر کرده و نشست کوکی Sanctum/XSRF را مدیریت می‌کند و نیازمند مقاوم‌سازی در هدرهای امنیتی/CSP، پاکسازی HTML با پارسر استاندارد، محافظت سمت سرور مسیرهای ادمین، آزادسازی VRAM در WebGL و اصلاح رجیستری `package-lock.json` است.

### فرامین اولویت‌دار معماری سازمانی (`stage5b-portals`)
- **اولویت P0 (`MR-S3W-01-SECURITY-HEADERS-AND-DOMPURIFY`):** Add strict `headers()` in `next.config.ts` (CSP, HSTS, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy`), remove `**.example.com` remotePattern, and replace regex `lib/sanitize-html.ts` with `isomorphic-dompurify` or `sanitize-html` backed by XSS unit tests.
- **اولویت P0 (`MR-S3W-02-NPMJS-LOCKFILE-AND-BFF-ADMIN-PROXY`):** Regenerate `package-lock.json` against `https://registry.npmjs.org/` (`0` `liara.ir` entries so `npm ci` passes everywhere) and proxy `/api/v1/*` + `/sanctum/*` through `proxy.ts` to enforce server-side session checks on `/admin/*`.
- **اولویت P1 (`MR-S3W-03-WEBGL-DISPOSAL-UNIT-TESTS-AND-CI-QUEUE`):** Dispose Three.js geometry/materials/textures and pause rAF on `visibilitychange` in `AvatarViewer.tsx`; add `typecheck` + Vitest unit suite; update `.github/workflows/metarang-core.yml:37` to `needs: [governance, security-gate]`.
- **اولویت P1 (`MR-S3W-04-7LANG-I18N-DARK-DEFAULT-AND-SDK`):** Integrate `i18n-engine` 7-locale switching, adopt `@world-of-metarang/shared-sdk` for Time-Tunnel SSO, and align `AppShell.tsx` to MetaRang Dark-Mode default without light-mode flash.

</div>
