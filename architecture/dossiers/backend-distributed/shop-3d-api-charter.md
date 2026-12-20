# Executive Architectural Charter — `WORLD-OF-METARANG/shop-3d-api` (`REPO-022`)

> **Governance Authority:** `WORLD-OF-METARANG/executive-specs` · **Audit Baseline:** `AUDIT-v2026.12.19-R3` (`stage6-backend`)  
> **Baseline Commit SHA:** `8e83d14a7d6f2c019af4a55c3e550b5ac6caeab1` · **Criticality Tier:** `Tier-2-Core-Domain` · **Readiness:** `89%`

---

## 1. Executive Mandate & Architectural Boundaries

`WORLD-OF-METARANG/shop-3d-api` (`REPO-022`, `AGPL-3.0-only`) is the **MetaRang 3D Digital Asset Marketplace Backend** (`model3d.ir` / 3D RGB) built on **Laravel 13.46**, **PHP 8.4-FPM + Nginx**, **Laravel Sanctum 4.3**, **Pion Chunk Upload**, and **Parsian IPG SOAP** serving `shop-3d-web` and 3D world asset clients across **69 OpenAPI 3.1.0 paths / 91 operations**. Across **330** tracked files (`15,791` non-test LOC across `234` modules, **653** indexed symbols, **49** test files / `290` test cases / `6,922` test LOC), `routes/api.php` achieves 100% path alignment with local `openapi.yaml` and `shop-3d-web`, **yet deep forensic inspection uncovered 4 CRITICAL production security flaws masked by mock-heavy '100% statement coverage'**: (1) zero-cost payment bypass in `CheckoutService::verify()` writing untrusted query param `status=0` on failed Parsian SOAP verification to mark orders paid; (2) zero-cost paid 3D download bypass in `ProductPolicy::download()` failing to check `orders.status = 0`; (3) unauthenticated arbitrary file upload on `POST /api/v1/submit-order` stored on the public webroot while Nginx executes `*.php` under `/storage/` (RCE / Stored XSS); and (4) IDOR in `UserAssetController::getProduct()` returning permanent non-expiring signed URLs for any paid 3D asset — alongside SSRF in `DownloadFileJob`, a hardcoded Parsian merchant ID fallback, zero database transactions or enforced rate limiting, `0` PSC/PSD wallet rails, and `shared-contracts/openapi/shop-3d-api/openapi.yaml` security-scheme drift.

- **Science Branch:** `backend-distributed` (`Backend-Go-Laravel` / `laravel13-php84-3d-marketplace-api`)
- **Atomic-Lock Peers:** `shop-3d-web`, `sso-core`, `shared-contracts`, `world-3d-client`, `ci-actions`
- **Mapped Bale Working Group:** `repo:shop-3d-api (team_chat_id: 5336516852, github-bale-router/kv-seed.json)`

---

## 2. SLA & Forensic Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Current Measured Baseline | Target SLA (`100M+` Scale) | Status |
| :--- | :--- | :--- | :---: |
| **Audit Readiness Score** | `89%` | `>= 95%` | **Hardening Required** |
| **Codebase & Export Surface** | `330` files · `15,791` LOC · `653` symbols | Clean contracts + strict typing | **Indexed** |
| **Automated Test Coverage** | `49` files · `290` test cases | Adversarial security + concurrency gates | **Hardening Required (`P0/P1`)** |
| **Cross-Repo Contract Parity** | Cross-checked vs `shared-contracts` & peer apps | `100%` OpenAPI 3.1 + `CanonicalAuthBridgeService` | **Remediation (`P0/P1`)** |
| **Security & Transport Posture** | `SEC-S3A-01` (`CRITICAL`) | Zero-trust TLS 1.3 mTLS + strict auth/validation | **Immediate Remediation (`P0`)** |

---

## 3. Executive Remediation Directives (`task-hub` Work Packages)

1. **Directive P0 (`MR-S3A-01-PAYMENT-AND-DOWNLOAD-HOTFIX`):** Never trust client status in CheckoutService::verify(); wrap initiatePayment/verify/repay in DB::transaction() + lockForUpdate(); move verify to authenticated/signed POST; enforce paid order check (status=0) in ProductPolicy::download(); scope UserAssetController::getProduct() to user ownership; restrict AvatarController::download() & BuildPackageController; migrate File::getUrlAttribute() to short-lived temporarySignedRoute(); purge and rotate hardcoded Parsian merchant ID. *(Verify: `php artisan test tests/Feature/CheckoutTest.php tests/Unit/Services/CheckoutServiceTest.php`)*
2. **Directive P0 (`MR-S3A-02-UPLOAD-RCE-SSRF-HARDENING`):** Enforce SecureFile allowlist + private local disk download on POST /api/v1/submit-order and StoreTicketResponseRequest; block PHP execution under /storage/ in docker/nginx/default.conf; remove unused POST /upload; add magic-byte 3D validation (glb/gltf/fbx/ktx2) & streaming scan >10MB; harden DownloadFileJob against SSRF (HTTPS allowlist, private CIDR block, timeout, size/MIME caps). *(Verify: `php artisan test tests/Unit/Rules/SecureFileTest.php tests/Feature/SubmitOrderTest.php`)*
3. **Directive P1 (`MR-S3A-03-AUTH-CORS-THROTTLE-HARDENING`):** Attach throttle:api & strict endpoint limiters; fix IntendedUrl/LoginController open redirect via strict parse_url(); encrypt & hide User access_token/refresh_token and remove role from $fillable; remove dev CORS origins in production & tighten trustProxies; fix ProductService ungrouped orWhere leak & cap pagination; fail fast on missing APP_KEY. *(Verify: `vendor/bin/pint --test && php artisan test`)*
4. **Directive P1 (`MR-S3A-04-CONTRACT-PARITY-AND-SECURITY-TESTS`):** Sync shared-contracts/openapi/shop-3d-api/openapi.yaml (assetBearerAuth); align composer.json PHP ^8.4 or migrate shop-3d-web PUT+FormData to POST+_method=PUT; add adversarial PHPUnit tests covering SEC-S3A-01..07 and remove tracked coverage.xml. *(Verify: `php artisan test && git diff --exit-code openapi.yaml`)*
5. **Directive P2 (`MR-S3A-05-GOVERNANCE-CI-AND-PSC-READINESS`):** Fix .github/workflows/metarang-core.yml:37 (needs: [governance, security-gate]); replace Runflare mirror & stale iranpsc/3drgb labels in Dockerfile; add metarang.dna.json & AGENTS.md; clean unused spatie/laravel-permission or wire RBAC; specify PSC/PSD wallet rail alongside Parsian IPG. *(Verify: `vendor/bin/pint --test && composer test`)*

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/shop-3d-api` (`REPO-022`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/shop-3d-api`** (`REPO-022` با مجوز `GNU AGPL-3.0-only`) **بک‌اند فروشگاه دارایی‌های سه‌بعدی متارنگ (`model3d.ir` / 3D RGB)** بر پایه **Laravel 13.46**، **PHP 8.4-FPM + Nginx**، **Laravel Sanctum 4.3**، آپلود تکه‌ای Pion و درگاه پرداخت SOAP پارسیان با **۶۹ مسیر و ۹۱ عملیات OpenAPI 3.1.0** است که به `shop-3d-web` و کلاینت‌های دنیای سه‌بعدی سرویس می‌دهد. در **۳۳۰** فایل ثبت‌شده (`۱۵٬۷۹۱` خط کد غیرآزمونی در `۲۳۴` ماژول، **۶۵۳** نماد و **۴۹** فایل آزمون با `۲۹۰` تست)، با وجود پوشش ۱۰۰ درصدی ظاهری در `coverage.xml`، کالبدشکافی عمیق **۴ آسیب‌پذیری بحرانی (CRITICAL)** را آشکار کرد: (۱) دور زدن پرداخت با هزینه صفر در `CheckoutService::verify()` که مقدار `status=0` ارسالی کاربر را هنگام شکست تأیید پارسیان در پایگاه‌داده ثبت و سفارش را پرداخت‌شده علامت می‌زند؛ (۲) دور زدن مجوز دانلود در `ProductPolicy::download()` به‌دلیل عدم بررسی `status = 0` روی سفارش؛ (۳) آپلود فایل دلخواه بدون احراز هویت در `POST /api/v1/submit-order` روی دیسک عمومی در حالی‌که Nginx اجرای `*.php` زیر `/storage/` را مسدود نکرده است (RCE / Stored XSS)؛ و (۴) آسیب‌پذیری IDOR در `UserAssetController::getProduct()` که لینک دانلود امضاشده دائمی هر مدل سه‌بعدی پولی را بدون بررسی مالکیت برمی‌گرداند؛ همراه با SSRF در `DownloadFileJob`، شناسه پذیرنده هاردکدشده در `config/payment-gateway.php`، نبود تراکنش دیتابیس و محدودکننده نرخ، و انحراف OpenAPI با `shared-contracts`.

### فرامین اولویت‌دار معماری سازمانی (`stage6-backend`)
- **اولویت P0 (`MR-S3A-01-PAYMENT-AND-DOWNLOAD-HOTFIX`):** Never trust client status in CheckoutService::verify(); wrap initiatePayment/verify/repay in DB::transaction() + lockForUpdate(); move verify to authenticated/signed POST; enforce paid order check (status=0) in ProductPolicy::download(); scope UserAssetController::getProduct() to user ownership; restrict AvatarController::download() & BuildPackageController; migrate File::getUrlAttribute() to short-lived temporarySignedRoute(); purge and rotate hardcoded Parsian merchant ID.
- **اولویت P0 (`MR-S3A-02-UPLOAD-RCE-SSRF-HARDENING`):** Enforce SecureFile allowlist + private local disk download on POST /api/v1/submit-order and StoreTicketResponseRequest; block PHP execution under /storage/ in docker/nginx/default.conf; remove unused POST /upload; add magic-byte 3D validation (glb/gltf/fbx/ktx2) & streaming scan >10MB; harden DownloadFileJob against SSRF (HTTPS allowlist, private CIDR block, timeout, size/MIME caps).
- **اولویت P1 (`MR-S3A-03-AUTH-CORS-THROTTLE-HARDENING`):** Attach throttle:api & strict endpoint limiters; fix IntendedUrl/LoginController open redirect via strict parse_url(); encrypt & hide User access_token/refresh_token and remove role from $fillable; remove dev CORS origins in production & tighten trustProxies; fix ProductService ungrouped orWhere leak & cap pagination; fail fast on missing APP_KEY.
- **اولویت P1 (`MR-S3A-04-CONTRACT-PARITY-AND-SECURITY-TESTS`):** Sync shared-contracts/openapi/shop-3d-api/openapi.yaml (assetBearerAuth); align composer.json PHP ^8.4 or migrate shop-3d-web PUT+FormData to POST+_method=PUT; add adversarial PHPUnit tests covering SEC-S3A-01..07 and remove tracked coverage.xml.
- **اولویت P2 (`MR-S3A-05-GOVERNANCE-CI-AND-PSC-READINESS`):** Fix .github/workflows/metarang-core.yml:37 (needs: [governance, security-gate]); replace Runflare mirror & stale iranpsc/3drgb labels in Dockerfile; add metarang.dna.json & AGENTS.md; clean unused spatie/laravel-permission or wire RBAC; specify PSC/PSD wallet rail alongside Parsian IPG.

</div>
