# Executive Architecture Charter — `WORLD-OF-METARANG/shared-sdk` (`REPO-007`)

> **Governance Tier:** `Tier-1-Mission-Critical` · **Science Branch:** `frontend-engineering` · **Execution Plane:** `Web-Portal-SSR-SPA`  
> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Readiness Score:** `93%` · **Baseline SHA:** `361c05761616fe150fbbd6cc7e2d6eb4ede317b6`  
> **Charter Authority:** `WORLD-OF-METARANG/executive-specs` · **Parent Task:** `MR-README-00-INTEL-MESH` (`task-hub#100`)

---

## 1. Strategic Mandate & System Boundaries

`@world-of-metarang/shared-sdk` (`AGPL-3.0-only`, TypeScript ESM) is the single constitutional runtime adapter layer between WORLD-OF-METARANG's declarative contract sources (`shared-contracts`, `blockchain-abi`, `i18n-engine`) and all citizen-facing web/edge runtimes (`web-nextjs`, `app-reactjs`, `ai-mcp-server`).

### Architectural Non-Negotiables
1. **Zero Secret / Zero Key Custody:** Browser wallet signing (`@wagmi/core` v2 + `viem` v2) MUST occur strictly within citizen-controlled EIP-6963 injected wallets. No private key material may ever enter SDK memory or SSR layers.
2. **Universal Edge Compatibility:** Authentication (`./sso`) and localization (`./i18n`) MUST depend solely on standard Web Platform APIs (`globalThis.crypto`, `URL`, `fetch`, `TextEncoder`) so identical bundles execute across Browsers, Next.js Edge Runtime, and Cloudflare Workers (`/mcp`).
3. **Cryptographic Contract Traceability:** Every synced ABI and 7-locale registry MUST carry SHA-256 bundle digests (`ABI_BUNDLE_SHA256`, `I18N_BUNDLE_SHA256`) matching `WORLD-OF-METARANG/shared-contracts`.
4. **Atomic-Lock Change Governance:** Breaking changes to any of the 5 ESM subpath exports (`.`, `./contracts`, `./web3`, `./sso`, `./i18n`) or 47 exported symbols require coordinated blast-radius verification across `shared-contracts`, `sso-core`, `app-reactjs`, `web-nextjs`, and `ai-mcp-server`.

---

## 2. Ground-Truth Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Baseline Measurement | Target Enterprise SLA | Status |
| :--- | :--- | :--- | :---: |
| **Source Footprint** | `12` `.ts` files (`3,292` TS LOC), `1` script (`77` LOC), `1` test (`105` LOC) | Modular subpath tree-shakeable ESM (`sideEffects: false`) | Attention (`TD-02`) |
| **Exported API Surface** | `47` symbols across 5 ESM entrypoints | SemVer-governed via `@semantic-release/github` | Compliant |
| **7-Language i18n Parity** | `7/7` locales (`fa` default, `fa`/`ar` RTL), `1,819` keys/locale | `100%` SHA-256 parity with `shared-contracts` & `i18n-engine` | **100% Compliant** |
| **Arbitrum ABI Parity** | `8` exported ABIs vs `11` upstream in `shared-contracts` | `11/11` auto-generated via `scripts/sync-contracts.mjs` | **Drift (`P0`)** |
| **Auth Proto Parity** | `4/7` messages from `auth_bridge.proto` + `common.proto` | `7/7` mirrored interfaces (`IntrospectCitizenSession*`, `PaginationRequest`) | **Partial (`P1`)** |
| **CI Gate Integrity** | Broken `${ secrets.GEMINI_API_KEY }` & missing `security-gate` dep | 100% `ci-actions@v2` 4-gate Zero-Override compliance | **Critical Fix (`P0`)** |
| **Hyperscale Readiness** | `fallback({ rank: false })` hammers `arb1.arbitrum.io/rpc`; unused `wagmi` dep | Edge-ranked RPC routing, zero unused React peer deps | **Hardening (`P1`)** |
| **Automated Test Coverage** | `5` happy-path unit tests (`node:test`) | `>= 95%` branch coverage incl. negative paths | **Expansion (`P2`)** |

---

## 3. Executive Remediation Directives (`EP-02-SDK`)

1. **Directive P0-A (`MR-SDK-01-CI-GATE-FIX`):** Remediate `.github/workflows/metarang-core.yml` secret interpolation (`${{ secrets.GEMINI_API_KEY }}`) and sequential AI queueing (`needs: [governance, security-gate]`).
2. **Directive P0-B (`MR-SDK-02-ABI-CODEGEN`):** Extend `scripts/sync-contracts.mjs` to auto-generate `src/contracts/abis.ts` for all 11 contracts (`+CitizenLevelsPele`, `+LevelAssets1155`, `+LevelRewardNFTLegacy`).
3. **Directive P1-A (`MR-SDK-03-SSO-HARDENING`):** Protect OAuth 2.1 / PKCE parameters from `extraParams` overwrite in `TimeTunnelSsoClient.buildAuthorizationUrl()`, enforce HTTPS `URL` parsing, add fetch timeouts, and expose state verification + refresh helpers.
4. **Directive P1-B (`MR-SDK-04-HYPERSCALE-BUNDLE`):** Remove unused `wagmi` runtime dependency, declare `"sideEffects": false`, and enable edge-ranked Arbitrum RPC failover for `1M+` concurrent citizens.
5. **Directive P2/P3 (`MR-SDK-05-COVERAGE-95`, `MR-SDK-06-AA-EXECUTION`):** Enforce `>= 95%` branch test coverage and complete ERC-4337 v0.7 / EIP-7702 Paymaster `UserOperation` execution builders.

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/shared-sdk` (`REPO-007`) — خلاصه فارسی

پکیج رسمی **`@world-of-metarang/shared-sdk`** به‌عنوان لایه آداپتور زمان‌اجرای سطح یک (`Tier-1-Mission-Critical`) در شاخه علمی `frontend-engineering`، قراردادهای تایپ‌شده آربیتروم (`shared-contracts`)، سامانه **احراز هویت یکپارچه تونل زمان (SSO)** (`accounts.irpsc.com`) و رجیستری ۷ زبان رسمی (`i18n-engine`) را با **۴۷ نماد صادرشده** در اختیار `web-nextjs`، `app-reactjs` و `ai-mcp-server` قرار می‌دهد.

### فرامین اولویت‌دار معماری سازمانی (`EP-02-SDK`)
- **اولویت P0:** اصلاح فوری خطای `${ secrets.GEMINI_API_KEY }` و صف‌بندی `ai-spec-gate` در ورک‌فلو، و تکمیل تولید خودکار ۳ قرارداد جاافتاده ABI (`CitizenLevelsPele`، `LevelAssets1155`، `LevelRewardNFTLegacy`) جهت تطابق ۱۱ از ۱۱ با `shared-contracts`.
- **اولویت P1:** سخت‌سازی کلاینت OAuth 2.1 در برابر بازنویسی `extraParams`، حذف وابستگی بلااستفاده `wagmi` برای کاهش حجم باندل و فعال‌سازی مسیریابی هوشمند RPC برای مقیاس +۱ میلیون شهروند همزمان.
- **اولویت P2/P3:** ارتقای پوشش تست به بالای `95%` و تکمیل سازنده تراکنش‌های بدون کارمزد `ERC-4337 v0.7` و `EIP-7702`.

</div>
