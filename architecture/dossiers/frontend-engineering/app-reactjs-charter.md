# Executive Architectural Charter — `WORLD-OF-METARANG/app-reactjs` (`REPO-013`)

> **Governance Authority:** `WORLD-OF-METARANG/executive-specs` · **Audit Baseline:** `AUDIT-v2026.12.19-R3` (`stage5a-portals`)  
> **Baseline Commit SHA:** `87e3b0572173d32959a24dd37bfa6c1c478a9098` · **Criticality Tier:** `Tier-1-Mission-Critical` · **Readiness:** `83%`

---

## 1. Executive Mandate & Architectural Boundaries

`WORLD-OF-METARANG/app-reactjs` (`REPO-013`, `metaverse-rang@1.1.119`, `AGPL-3.0-only`) is the interactive citizen metaverse web application (`world.metarang.com`), built as a React `19.0.0` + Vite `7.3.1` SPA served via Nginx (`nginx.conf`, `dockerfile`). Spanning **509** tracked files (`38,355` JS/JSX LOC across `325` `.jsx` and `33` `.js` files, **190** exported symbols, `12` nested React Context providers in `src/App.jsx`, `15` feature page domains in `src/pages/`), it powers the interactive 2D/3D MapLibre GL + Three.js (`@react-three/fiber`, `react-three-map`) real-estate parcel explorer, live Socket.IO `4.8.3` updates (`ws.metarang.com`), citizen profiles, dynasties, VOD documents, KYC verification, marketplace store, hour-meter profits, and MetaMask/WalletConnect wallet linking.

- **Science Branch:** `frontend-engineering` (`Web-Portal-SSR-SPA` / `vite-spa-nginx-container`)
- **Atomic-Lock Peers:** `shared-sdk`, `core-microservices`, `sso-web`, `sso-core`, `i18n-engine`, `ui-ux`, `map-api`, `ci-actions`
- **Mapped Bale Working Group:** `5619503559` (`repo:app-reactjs`)

---

## 2. SLA & Forensic Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Current Measured Baseline | Target SLA (`100M+` Scale) | Status |
| :--- | :--- | :--- | :---: |
| **Audit Readiness Score** | `83%` | `>= 95%` | **Hardening Required** |
| **Codebase & Export Surface** | `509` files · `38,355` LOC · `190` symbols | Strict TS + tree-shaken bundles | **Indexed** |
| **Automated Test Coverage** | `0` files · `0` test cases | Unit + E2E + security regression gate | **CRITICAL GAP (P0)** |
| **Shared SDK & 7-Lang Parity** | `0` `@world-of-metarang/shared-sdk` imports | `100%` Time-Tunnel PKCE + 7-locale `i18n-engine` | **Expansion (`P1`)** |
| **Security Headers & Auth** | `SEC-AR-01` (`CRITICAL`) | Strict CSP + HSTS + Fail-Closed Auth/HMAC | **Remediation (`P0`)** |

---

## 3. Executive Remediation Directives (`task-hub` Work Packages)

1. **Directive P0 (`MR-AR-01-PKCE-SSO-AND-TOKEN-HARDENING`):** Replace URL query `?token=` handoff (`AuthMiddleware.jsx:9-25`) and `localStorage['user']` bearer persistence with `@world-of-metarang/shared-sdk` (`TimeTunnelSsoClient` OAuth 2.1 + PKCE `S256`) and HttpOnly BFF/session cookie exchange. *(Verify: `npm run lint && npm run build && npm test`)*
2. **Directive P0 (`MR-AR-02-NGINX-CSP-AND-ENV-CONFIG`):** Add strict CSP, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, and `Permissions-Policy` to `nginx.conf`; move `PROD_BASE_URL`, `DEV_BASE_URL`, `WALLETCONNECT_PROJECT_ID`, and Arbitrum chain ID (`42161`) into `import.meta.env.VITE_*` with `.env.example`. *(Verify: `nginx -t -c $(pwd)/nginx.conf || npm run lint && npm run build`)*
3. **Directive P0 (`MR-AR-03-VITEST-PLAYWRIGHT-TEST-SUITE`):** Bootstrap Vitest + React Testing Library and Playwright smoke specs covering `AuthMiddleware`, `useAuth`, `useRequest`, `useWalletLink`, `socket.js`, and `Routers.jsx`, wire `npm test` in `package.json`, and fix `ai-spec-gate.needs: [governance, security-gate]`. *(Verify: `npm run lint && npm test && npm run build`)*
4. **Directive P1 (`MR-AR-04-DARK-DEFAULT-METADATA-AND-CLEANUP`):** Default `ThemeProviderContext` to `'dark'`, replace placeholder meta description in `index.html:9`, remove duplicate `<Route path='verification'>` in `Routers.jsx:327`, move `jscpd`/`knip` to `devDependencies`, and validate `i18n` bundles against `i18n-engine` `I18N_BUNDLE_SHA256`. *(Verify: `npm run lint && npm run knip && npm run build`)*
5. **Directive P2 (`MR-AR-05-TS-MIGRATION-AND-BUNDLE-CHUNKING`):** Adopt incremental TypeScript strict mode for `src/hooks/` and `src/services/`, split `maplibre-gl`/`three`/`@turf/turf` via Vite `rollupOptions.output.manualChunks`, and reduce 12-deep Context nesting via atomic store slices. *(Verify: `npm run build`)*

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/app-reactjs` (`REPO-013`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/app-reactjs`** (`REPO-013`، بسته `metaverse-rang@1.1.119` با مجوز `GNU AGPL-3.0`) اپلیکیشن وب تعاملی شهروندان متارنگ (`world.metarang.com`) به صورت SPA روی React `19.0.0` و Vite `7.3.1` با سرور استاتیک Nginx است. این مخزن در **۵۰۹** فایل ثبت‌شده (`۳۸٬۳۵۵` خط کد JS/JSX شامل `۳۲۵` فایل `.jsx` و `۳۳` فایل `.js`، **۱۹۰** نماد صادرشده، `۱۲` لایه React Context در `src/App.jsx` و `۱۵` دامنه صفحه‌ای در `src/pages/`) نقشه تعاملی ۲بعدی و ۳بعدی املاک (MapLibre GL + Three.js / `@react-three/fiber`)، رویدادهای زنده Socket.IO (`ws.metarang.com`)، پروفایل، سلسله‌ها، اسناد VOD، احراز هویت KYC، فروشگاه و اتصال کیف‌پول MetaMask/WalletConnect را اجرا می‌کند.

### فرامین اولویت‌دار معماری سازمانی (`stage5a-portals`)
- **اولویت P0 (`MR-AR-01-PKCE-SSO-AND-TOKEN-HARDENING`):** Replace URL query `?token=` handoff (`AuthMiddleware.jsx:9-25`) and `localStorage['user']` bearer persistence with `@world-of-metarang/shared-sdk` (`TimeTunnelSsoClient` OAuth 2.1 + PKCE `S256`) and HttpOnly BFF/session cookie exchange.
- **اولویت P0 (`MR-AR-02-NGINX-CSP-AND-ENV-CONFIG`):** Add strict CSP, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, and `Permissions-Policy` to `nginx.conf`; move `PROD_BASE_URL`, `DEV_BASE_URL`, `WALLETCONNECT_PROJECT_ID`, and Arbitrum chain ID (`42161`) into `import.meta.env.VITE_*` with `.env.example`.
- **اولویت P0 (`MR-AR-03-VITEST-PLAYWRIGHT-TEST-SUITE`):** Bootstrap Vitest + React Testing Library and Playwright smoke specs covering `AuthMiddleware`, `useAuth`, `useRequest`, `useWalletLink`, `socket.js`, and `Routers.jsx`, wire `npm test` in `package.json`, and fix `ai-spec-gate.needs: [governance, security-gate]`.
- **اولویت P1 (`MR-AR-04-DARK-DEFAULT-METADATA-AND-CLEANUP`):** Default `ThemeProviderContext` to `'dark'`, replace placeholder meta description in `index.html:9`, remove duplicate `<Route path='verification'>` in `Routers.jsx:327`, move `jscpd`/`knip` to `devDependencies`, and validate `i18n` bundles against `i18n-engine` `I18N_BUNDLE_SHA256`.
- **اولویت P2 (`MR-AR-05-TS-MIGRATION-AND-BUNDLE-CHUNKING`):** Adopt incremental TypeScript strict mode for `src/hooks/` and `src/services/`, split `maplibre-gl`/`three`/`@turf/turf` via Vite `rollupOptions.output.manualChunks`, and reduce 12-deep Context nesting via atomic store slices.

</div>
