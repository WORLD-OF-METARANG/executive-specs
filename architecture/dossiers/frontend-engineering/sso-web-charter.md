# Executive Architectural Charter — `WORLD-OF-METARANG/sso-web` (`REPO-014`)

> **Governance Authority:** `WORLD-OF-METARANG/executive-specs` · **Audit Baseline:** `AUDIT-v2026.12.19-R3` (`stage5a-portals`)  
> **Baseline Commit SHA:** `24f44ac2864a242b66cfdb33eba5234284b0e704` · **Criticality Tier:** `Tier-1-Mission-Critical` · **Readiness:** `91%`

---

## 1. Executive Mandate & Architectural Boundaries

`WORLD-OF-METARANG/sso-web` (`REPO-014`, `paradise-sso-web@0.1.0`, `AGPL-3.0-only`) is the **Time-Tunnel (`تونل زمان`)** centralized Single Sign-On frontend (`accounts.irpsc.com`) fronting the Go `sso-core` identity provider. Engineered cleanly in **113** tracked files (`4,256` TypeScript/TSX LOC, `724` Playwright E2E test LOC across `11` spec files / `23` cases, **63** exported symbols), it runs Next.js `16.4.6` (`output: 'standalone'`) with a strict same-origin BFF proxy (`src/proxy.ts` rewriting `/api/*`, `/oauth/*`, `/web3/*`, `/sanctum/csrf-cookie`, and auth actions to validated `API_ORIGIN` with fail-closed HTTP `503`), HttpOnly session cookies (`credentials: 'same-origin'`), zero `dangerouslySetInnerHTML`, registered OAuth redirect URI validation (`src/features/auth/oauth-consent.tsx`), and MetaMask/WalletConnect Web3 login.

- **Science Branch:** `frontend-engineering` (`Web-Portal-SSR-SPA` / `nextjs-standalone-bff-proxy`)
- **Atomic-Lock Peers:** `sso-core`, `shared-sdk`, `web-nextjs`, `app-reactjs`, `i18n-engine`, `ui-ux`, `ci-actions`
- **Mapped Bale Working Group:** `5893559597` (`repo:sso-web`)

---

## 2. SLA & Forensic Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Current Measured Baseline | Target SLA (`100M+` Scale) | Status |
| :--- | :--- | :--- | :---: |
| **Audit Readiness Score** | `91%` | `>= 95%` | **Hardening Required** |
| **Codebase & Export Surface** | `113` files · `4,256` LOC · `63` symbols | Strict TS + tree-shaken bundles | **Indexed** |
| **Automated Test Coverage** | `12` files · `23` test cases | Unit + E2E + security regression gate | **Strong E2E / Unit Gap** |
| **Shared SDK & 7-Lang Parity** | `0` `@world-of-metarang/shared-sdk` imports | `100%` Time-Tunnel PKCE + 7-locale `i18n-engine` | **Expansion (`P1`)** |
| **Security Headers & Auth** | `SEC-SW-01` (`HIGH`) | Strict CSP + HSTS + Fail-Closed Auth/HMAC | **Remediation (`P0`)** |

---

## 3. Executive Remediation Directives (`task-hub` Work Packages)

1. **Directive P0 (`MR-SW-01-FULL-CSP-AND-HTTPS-REDIRECTS`):** Expand `Content-Security-Policy` in `next.config.ts:22-24` with nonce-based `script-src`, `default-src 'self'`, `connect-src` (including WalletConnect relay), and `form-action 'self'`; restrict `oauth-consent.tsx:48` to `https:` in production and externalize `verificationTarget` allowed hosts. *(Verify: `npm run typecheck && npm run build`)*
2. **Directive P0 (`MR-SW-02-SIWE-ARBITRUM-AND-ENV-HYGIENE`):** Replace live WalletConnect ID in `.env.example` with a placeholder, configure Arbitrum One (`42161`) via `@world-of-metarang/shared-sdk`, and upgrade raw nonce `personal_sign` to domain-bound EIP-4361 (SIWE) messages. *(Verify: `npm run typecheck && npm run build`)*
3. **Directive P1 (`MR-SW-03-7LANG-I18N-AND-DARK-DEFAULT`):** Integrate `i18n-engine` 7-locale switching (`fa,en,ar,ru,zh,tr,ja` with dynamic `<html lang dir>`) across all 13 auth/account pages and default `app-shell.tsx` to Dark Mode unless user explicitly picks Light. *(Verify: `npm run typecheck && npm run build`)*
4. **Directive P1 (`MR-SW-04-UNIT-TESTS-LINT-AND-CI-QUEUE`):** Add ESLint (`npm run lint`) and Vitest unit tests covering `src/proxy.ts`, `src/lib/navigation.ts`, `src/lib/persian-validation.ts`, and `registration-validation.ts`; set `ai-spec-gate.needs: [governance, security-gate]` in `.github/workflows/metarang-core.yml`. *(Verify: `npm run typecheck && npm run lint && npm run build`)*

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/sso-web` (`REPO-014`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/sso-web`** (`REPO-014`، بسته `paradise-sso-web@0.1.0` با مجوز `GNU AGPL-3.0`) رابط کاربری رسمی **احراز هویت یکپارچه تونل زمان (SSO)** روی دامنه `accounts.irpsc.com` در برابر هسته Go مخزن `sso-core` است. این مخزن با معماری بسیار تمیز در **۱۱۳** فایل ثبت‌شده (`۴٬۲۵۶` خط کد TypeScript/TSX، `۷۲۴` خط تست Playwright در `۱۱` فایل و `۲۳` سناریوی واقعی، **۶۳** نماد صادرشده) روی Next.js `16.4.6` با پروکسی BFF هم‌مبدا (`src/proxy.ts` با رفتار fail-closed `503`)، کوکی نشست HttpOnly (`credentials: 'same-origin'`)، صفر مورد `dangerouslySetInnerHTML`، اعتبارسنجی دقیق آدرس بازگشت OAuth (`oauth-consent.tsx`) و ورود کیف‌پول وب۳ ساخته شده است.

### فرامین اولویت‌دار معماری سازمانی (`stage5a-portals`)
- **اولویت P0 (`MR-SW-01-FULL-CSP-AND-HTTPS-REDIRECTS`):** Expand `Content-Security-Policy` in `next.config.ts:22-24` with nonce-based `script-src`, `default-src 'self'`, `connect-src` (including WalletConnect relay), and `form-action 'self'`; restrict `oauth-consent.tsx:48` to `https:` in production and externalize `verificationTarget` allowed hosts.
- **اولویت P0 (`MR-SW-02-SIWE-ARBITRUM-AND-ENV-HYGIENE`):** Replace live WalletConnect ID in `.env.example` with a placeholder, configure Arbitrum One (`42161`) via `@world-of-metarang/shared-sdk`, and upgrade raw nonce `personal_sign` to domain-bound EIP-4361 (SIWE) messages.
- **اولویت P1 (`MR-SW-03-7LANG-I18N-AND-DARK-DEFAULT`):** Integrate `i18n-engine` 7-locale switching (`fa,en,ar,ru,zh,tr,ja` with dynamic `<html lang dir>`) across all 13 auth/account pages and default `app-shell.tsx` to Dark Mode unless user explicitly picks Light.
- **اولویت P1 (`MR-SW-04-UNIT-TESTS-LINT-AND-CI-QUEUE`):** Add ESLint (`npm run lint`) and Vitest unit tests covering `src/proxy.ts`, `src/lib/navigation.ts`, `src/lib/persian-validation.ts`, and `registration-validation.ts`; set `ai-spec-gate.needs: [governance, security-gate]` in `.github/workflows/metarang-core.yml`.

</div>
