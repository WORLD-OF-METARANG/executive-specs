# Executive Architectural Charter — `WORLD-OF-METARANG/faqhub-api` (`REPO-023`)

> **Governance Authority:** `WORLD-OF-METARANG/executive-specs` · **Audit Baseline:** `AUDIT-v2026.12.19-R3` (`stage6-backend`)  
> **Baseline Commit SHA:** `d897e832ee15686ece2f82cecc74155de9f4f557` · **Criticality Tier:** `Tier-3-Experience-Edge` · **Readiness:** `89%`

---

## 1. Executive Mandate & Architectural Boundaries

`WORLD-OF-METARANG/faqhub-api` (`REPO-023`, `AGPL-3.0-only`) is the **MetaRang / Anjoman-Ham (`انجمن حم`) Community Q&A & Knowledge Base REST API** (`api.faqhub.ir`) built on **PHP 8.4**, **Laravel 13**, **Laravel Sanctum 4.3**, **Spatie Activitylog 5.0**, and **13-tier MetaRang citizen level moderation** serving `faqhub-web` (`faqhub.ir`). Across **365** tracked files (`13,475` non-test LOC across `141` modules, **373** indexed symbols, **97** test files / `897` test methods / `923` cases / `16,608` test LOC), all raw SQL clauses are static literals (zero direct SQLi) and `/api/auth/me` is properly guarded by `auth:sanctum` — **yet deep forensic audit revealed critical server-side security & contract defects**: (1) global non-session-bound `oauth_state` cache key (OAuth Login CSRF + 2-user race), missing PKCE (`S256`), and `#token=` fragment delivery directly causing `faqhub-web` `SEC-FHW-01`; (2) complete server-side XSS sanitization bypass on Question store/update and Answer store because controllers read raw `$request->content` instead of `$request->validated()`, plus `HtmlSanitizer::unwrapNode()` & `div#sanitizer-wrapper` bypasses; (3) complete removal of API rate limiting on `origin/main` (commit `d43115aa`); (4) `OptionalAuthSanctum` ignoring `expires_at` (expired 1h tokens work forever); (5) unpublished-content IDOR disclosure chain (`QuestionController::show`, `CategoryController::questions`, `ActivityService`), dead-code bypass in `CommentPolicy::publish`, and public email enumeration in `AuthorController::index`; (6) production `docker-compose.yml` running `php artisan serve`; and (7) 8 concrete API contract mismatches with `faqhub-web` plus `0` live calls from `ai-mcp-server`.

- **Science Branch:** `backend-distributed` (`Backend-Go-Laravel` / `laravel13-php84-qa-knowledge-api`)
- **Atomic-Lock Peers:** `faqhub-web`, `sso-core`, `ai-mcp-server`, `shared-contracts`, `ci-actions`
- **Mapped Bale Working Group:** `repo:faqhub-api (team_chat_id: 5592462467, github-bale-router/kv-seed.json)`

---

## 2. SLA & Forensic Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Current Measured Baseline | Target SLA (`100M+` Scale) | Status |
| :--- | :--- | :--- | :---: |
| **Audit Readiness Score** | `89%` | `>= 95%` | **Hardening Required** |
| **Codebase & Export Surface** | `365` files · `13,475` LOC · `373` symbols | Clean contracts + strict typing | **Indexed** |
| **Automated Test Coverage** | `97` files · `897` test cases | Adversarial security + concurrency gates | **Hardening Required (`P0/P1`)** |
| **Cross-Repo Contract Parity** | Cross-checked vs `shared-contracts` & peer apps | `100%` OpenAPI 3.1 + `CanonicalAuthBridgeService` | **Remediation (`P0/P1`)** |
| **Security & Transport Posture** | `SEC-FHA-01` (`CRITICAL`) | Zero-trust TLS 1.3 mTLS + strict auth/validation | **Immediate Remediation (`P0`)** |

---

## 3. Executive Remediation Directives (`task-hub` Work Packages)

1. **Directive P0 (`MR-FHA-01-OAUTH-PKCE-STATE-AND-BFF-SESSION-EXCHANGE`):** Bind OAuth state + PKCE (S256) to session/short-TTL nonce with hash_equals; replace #token= fragment redirect with one-time auth code exchanged server-to-server by faqhub-web BFF; enforce expires_at & sanctum.expiration in OptionalAuthSanctum; align token TTL; encrypt OAuth tokens at rest and add access_token to User::$hidden. *(Verify: `php artisan test tests/Feature/Auth tests/Unit/Middleware/OptionalAuthSanctumTest.php`)*
2. **Directive P0 (`MR-FHA-02-SERVER-XSS-SANITIZATION-AND-HTML-PURIFIER`):** Switch QuestionController::{store,update}, AnswerController::store, and CommentController::store to $request->validated(); replace custom HtmlSanitizer with HTML Purifier (fixing unwrapNode() child-skip, div#sanitizer-wrapper, data:image/svg+xml); reduce max content size; flip QuestionSecurityTest & AnswerSecurityTest to assert strict XSS stripping. *(Verify: `php artisan test tests/Unit/Services/HtmlSanitizerTest.php tests/Feature/Question tests/Feature/Answer`)*
3. **Directive P0 (`MR-FHA-03-RATE-LIMITING-RBAC-IDOR-AND-QUERY-HARDENING`):** Restore named Laravel RateLimiter tiers (api, auth, search, write, upload); enforce QuestionPolicy::view in show(), ->visible($user) on comments, and ->published() in CategoryController::questions & ActivityService; fix CommentPolicy::publish dead code & processTags admin guard; remove email from AuthorController search, escape LIKE wildcards, bound per_page/limit, and hide raw $e->getMessage(). *(Verify: `php artisan test tests/Feature tests/Unit/Policies`)*
4. **Directive P1 (`MR-FHA-04-PROD-FPM-NGINX-N1-PERF-AND-REVERB-CLEANUP`):** Switch docker-compose.yml from php artisan serve to PHP-FPM + Nginx; remove weak default secrets; disable/restrict unused Reverb; remove global StartSession from stateless /api/*; remove routes/web.php app()->version() catch-all; batch-preload policy quotas & is_solved/user_vote to eliminate N+1 queries. *(Verify: `docker compose config && php artisan test`)*
5. **Directive P2 (`MR-FHA-05-CONTRACT-PARITY-OPENAPI-MCP-AND-CI-SYNC`):** Resolve all 8 faqhub-web API contract mismatches; publish OpenAPI 3.1 contract in shared-contracts; wire ai-mcp-server search_metarang_docs to faqhub-api /api/questions/search; fix metarang-core.yml:37 (needs: [governance, security-gate]), composer.json AGPL-3.0 metadata & ybazli/faker, .env.example, and remove tracked build/junit.xml. *(Verify: `vendor/bin/pint --test && composer test`)*

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/faqhub-api` (`REPO-023`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/faqhub-api`** (`REPO-023` با مجوز `GNU AGPL-3.0-only`) **بک‌اند API سامانه پرسش‌وپاسخ و پایگاه دانش متارنگ (`انجمن حم` / `api.faqhub.ir`)** بر پایه **PHP 8.4**، **Laravel 13**، **Laravel Sanctum 4.3**، Spatie Activitylog 5 و سیستم نظارت ۱۳ سطحی شهروندی متارنگ است که به `faqhub-web` سرویس می‌دهد. در **۳۶۵** فایل ثبت‌شده (`۱۳٬۴۷۵` خط کد غیرآزمونی در `۱۴۱` ماژول، **۳۷۳** نماد و **۹۷** فایل آزمون با `۸۹۷` متد تست و `۹۲۳` سناریوی آزمون)، اگرچه تزریق مستقیم SQL وجود ندارد و `/api/auth/me` به درستی با `auth:sanctum` محافظت شده است، اما یافته‌های بحرانی زیر کشف شدند: (۱) ذخیره کلید سراسری و غیرمقید به نشست `oauth_state` (آسیب‌پذیری OAuth Login CSRF و تداخل ورود همزمان)، نبود PKCE (`S256`) و ارسال توکن در فرگمنت `#token=` که ریشه مستقیم آسیب‌پذیری `SEC-FHW-01` در `faqhub-web` است؛ (۲) دور زده شدن کامل پاکسازی XSS سمت سرور در ایجاد/ویرایش پرسش و ایجاد پاسخ به‌دلیل خواندن `$request->content` به‌جای `$request->validated()` به همراه حفره `unwrapNode()` در `HtmlSanitizer`؛ (۳) حذف کامل محدودکننده نرخ API روی `origin/main` در کامیت `d43115aa`؛ (۴) بی‌توجهی `OptionalAuthSanctum` به انقضای توکن (`expires_at`)؛ (۵) زنجیره افشای محتوای منتشرنشده (IDOR)، کد مرده در `CommentPolicy::publish` و افشای ایمیل در جستجوی نویسندگان؛ (۶) اجرای `php artisan serve` در `docker-compose.yml` تولیدی؛ و (۷) ۸ عدم تطابق قراردادی با `faqhub-web` و صفر فراخوانی زنده از `ai-mcp-server`.

### فرامین اولویت‌دار معماری سازمانی (`stage6-backend`)
- **اولویت P0 (`MR-FHA-01-OAUTH-PKCE-STATE-AND-BFF-SESSION-EXCHANGE`):** Bind OAuth state + PKCE (S256) to session/short-TTL nonce with hash_equals; replace #token= fragment redirect with one-time auth code exchanged server-to-server by faqhub-web BFF; enforce expires_at & sanctum.expiration in OptionalAuthSanctum; align token TTL; encrypt OAuth tokens at rest and add access_token to User::$hidden.
- **اولویت P0 (`MR-FHA-02-SERVER-XSS-SANITIZATION-AND-HTML-PURIFIER`):** Switch QuestionController::{store,update}, AnswerController::store, and CommentController::store to $request->validated(); replace custom HtmlSanitizer with HTML Purifier (fixing unwrapNode() child-skip, div#sanitizer-wrapper, data:image/svg+xml); reduce max content size; flip QuestionSecurityTest & AnswerSecurityTest to assert strict XSS stripping.
- **اولویت P0 (`MR-FHA-03-RATE-LIMITING-RBAC-IDOR-AND-QUERY-HARDENING`):** Restore named Laravel RateLimiter tiers (api, auth, search, write, upload); enforce QuestionPolicy::view in show(), ->visible($user) on comments, and ->published() in CategoryController::questions & ActivityService; fix CommentPolicy::publish dead code & processTags admin guard; remove email from AuthorController search, escape LIKE wildcards, bound per_page/limit, and hide raw $e->getMessage().
- **اولویت P1 (`MR-FHA-04-PROD-FPM-NGINX-N1-PERF-AND-REVERB-CLEANUP`):** Switch docker-compose.yml from php artisan serve to PHP-FPM + Nginx; remove weak default secrets; disable/restrict unused Reverb; remove global StartSession from stateless /api/*; remove routes/web.php app()->version() catch-all; batch-preload policy quotas & is_solved/user_vote to eliminate N+1 queries.
- **اولویت P2 (`MR-FHA-05-CONTRACT-PARITY-OPENAPI-MCP-AND-CI-SYNC`):** Resolve all 8 faqhub-web API contract mismatches; publish OpenAPI 3.1 contract in shared-contracts; wire ai-mcp-server search_metarang_docs to faqhub-api /api/questions/search; fix metarang-core.yml:37 (needs: [governance, security-gate]), composer.json AGPL-3.0 metadata & ybazli/faker, .env.example, and remove tracked build/junit.xml.

</div>
