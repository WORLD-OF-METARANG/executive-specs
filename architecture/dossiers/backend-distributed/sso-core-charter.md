# Executive Architectural Charter — `WORLD-OF-METARANG/sso-core` (`REPO-020`)

> **Governance Authority:** `WORLD-OF-METARANG/executive-specs` · **Audit Baseline:** `AUDIT-v2026.12.19-R3` (`stage6-backend`)  
> **Baseline Commit SHA:** `cf378af1fedb8160ec6d28642aad169631602e00` · **Criticality Tier:** `Tier-0-Constitutional` · **Readiness:** `83%`

---

## 1. Executive Mandate & Architectural Boundaries

`WORLD-OF-METARANG/sso-core` (`REPO-020`, Go module `github.com/iranpsc/SSO-Paradise-Supply-Chain-Go`, `AGPL-3.0-only`) is the **MetaRang Time-Tunnel Single Sign-On & Identity Provider Core** (`accounts.irpsc.com`) implemented in **Go 1.26.12** across 7 CLI/server binaries (`cmd/api`, `cmd/worker`, `cmd/migrate`, `cmd/manage`, `cmd/import`, `cmd/seed-local`, `cmd/testdb`) backed by MySQL 8.4, Redis 7 (`go-redis/v9`), and SQLite (`modernc.org/sqlite`). Across **218** tracked files (`21,521` non-test LOC across `125` modules, **311** indexed symbols, **51** test files / `126` `Test*` functions / `5,710` test LOC), it enforces parameterized SQL queries, `RS256` JWT signature checks immune to `alg:none`/HS256 confusion, `FOR UPDATE` auth-code/refresh-token replay revocation, BIP-62 low-S Ethereum `personal_sign` verification, and CIDR-walked proxy IP resolution — while carrying critical remediation priorities: 3 committed production/staging MySQL dumps (`~15.3 MB`, 8,207 bcrypt hashes & KYC PII) on `origin/main`, global rate-limit bypass on all legacy web routes with email enumeration on `POST /password/email`, OAuth 2.1 drift (accepting `plain` PKCE, optional PKCE for confidential clients, live `grant_type=password`), absence of `kid`/`iss`/`citizen_id`/JWKS/key rotation, breaking scope/field incompatibility with `shared-sdk/src/sso/timeTunnelClient.ts`, and `0%` implementation of `CanonicalAuthBridgeService` (`auth_bridge.proto`).

- **Science Branch:** `backend-distributed` (`Backend-Go-Laravel` / `go-http-oauth21-sso-core`)
- **Atomic-Lock Peers:** `sso-web`, `shared-sdk`, `shared-contracts`, `core-microservices`, `ci-actions`
- **Mapped Bale Working Group:** `repo:sso-core (team_chat_id: 5893559597, github-bale-router/kv-seed.json)`

---

## 2. SLA & Forensic Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Current Measured Baseline | Target SLA (`100M+` Scale) | Status |
| :--- | :--- | :--- | :---: |
| **Audit Readiness Score** | `83%` | `>= 95%` | **Hardening Required** |
| **Codebase & Export Surface** | `218` files · `21,521` LOC · `311` symbols | Clean contracts + strict typing | **Indexed** |
| **Automated Test Coverage** | `51` files · `126` test cases | Adversarial security + concurrency gates | **Hardening Required (`P0/P1`)** |
| **Cross-Repo Contract Parity** | Cross-checked vs `shared-contracts` & peer apps | `100%` OpenAPI 3.1 + `CanonicalAuthBridgeService` | **Remediation (`P0/P1`)** |
| **Security & Transport Posture** | `SEC-SSO-01` (`CRITICAL`) | Zero-trust TLS 1.3 mTLS + strict auth/validation | **Immediate Remediation (`P0`)** |

---

## 3. Executive Remediation Directives (`task-hub` Work Packages)

1. **Directive P0 (`MR-SSO-01-DUMP-PURGE-AND-CI-HARDENING`):** Purge mysql_backup_2026-11-06_10-21-27.sql, ssogo-backup.sql, and ssogo-backup.sql.gz from main and git history; rotate all exposed DB/OAuth/session/APP_KEY/RSA secrets; fix metarang-core.yml (needs: [governance, security-gate], least-privilege permissions) and remove 19 inline static-analysis suppression comments. *(Verify: `git log --all -- '*.sql' '*.sql.gz' && go test ./...`)*
2. **Directive P0 (`MR-SSO-02-OAUTH21-JWKS-AND-SDK-CONTRACT`):** Reject PKCE plain, require S256 PKCE for all clients, disable grant_type=password, bind POST /api/oauth/authorize to auth_token, fix expired-JWT grant revocation; add kid/iss/citizen_id claims, RSA/Ed25519 key ring rotation, and /.well-known/jwks.json + /.well-known/openid-configuration; align /oauth/authorize scopes (openid, profile, citizen:read) and token payload with shared-sdk. *(Verify: `go test ./internal/application/... ./internal/infrastructure/security/... ./internal/transport/httpapi/...`)*
3. **Directive P0 (`MR-SSO-03-CANONICAL-AUTH-BRIDGE-GRPC`):** Implement metarang.canonical.v1.CanonicalAuthBridgeService (VerifyAccessToken, IntrospectCitizenSession) from shared-contracts/proto/canonical/v1/auth_bridge.proto with TLS 1.3 mTLS, mapping users.code to CitizenIdentityRef. *(Verify: `go test ./internal/transport/grpcapi/... && go vet ./...`)*
4. **Directive P1 (`MR-SSO-04-SECURITY-HARDENING-RATE-LIMIT-WEB3`):** Apply IP/account rate limiting to all isLegacyWeb endpoints; eliminate email enumeration in POST /password/email; enforce EmailVerifiedAt != nil in POST /api/web3/verify; wrap PUT /api/account/avatar with http.MaxBytesReader + RemoveAll(); honor s.secure on cookies, enforce SMTP TLS in cmd/worker, add MySQL TLS config, and extend HIBP check to Register/Reset. *(Verify: `go test ./internal/transport/httpapi/... ./internal/application/...`)*
5. **Directive P1 (`MR-SSO-05-REDIS-HOTPATH-PERF-AND-TESTS`):** Move rate limiting and sliding-session hot-path lookups to Redis, deduplicate 3x per-request auth lookups, strip password_hash from Redis user cache, remove dead sso:session writes, make MySQL MaxOpenConns configurable, purge stale rate_limits/mail_outbox rows in Cleanup, and add tests for cmd/*, cache/*, and OpenAPI 3.1 parity. *(Verify: `go test -race ./... && go vet ./...`)*

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/sso-core` (`REPO-020`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/sso-core`** (`REPO-020`، ماژول Go با مسیر قدیمی `github.com/iranpsc/SSO-Paradise-Supply-Chain-Go` و مجوز `GNU AGPL-3.0-only`) **هسته احراز هویت یکپارچه تونل زمان (SSO)** منظومه متارنگ (`accounts.irpsc.com`) است که با **Go 1.26.12** در قالب ۷ باینری (`cmd/api`، `cmd/worker`، `cmd/migrate`، `cmd/manage`، `cmd/import`، `cmd/seed-local`، `cmd/testdb`) و با پشتیبانی MySQL 8.4، Redis 7 و SQLite پیاده‌سازی شده است. این مخزن در **۲۱۸** فایل ثبت‌شده (`۲۱٬۵۲۱` خط کد عملیاتی در `۱۲۵` ماژول، **۳۱۱** نماد صادرشده و **۵۱** فایل آزمون با `۱۲۶` تست واحد) از کوئری‌های پارامتریک SQL، اعتبارسنجی سخت‌گیرانه `RS256`، ابطال زنجیره توکن در برابر حمله Replay با `FOR UPDATE`، امضای وب۳ اتریوم با کنترل BIP-62 Low-S و تشخیص امن IP پشت پروکسی بهره می‌برد؛ اما دارای یافته‌های بحرانی شامل وجود ۳ فایل پشتیبان کامل MySQL روی شاخه `origin/main` (~۱۵.۳ مگابایت شامل هش رمز عبور و اطلاعات هویتی)، دور زدن محدودکننده نرخ در مسیرهای وب قدیمی و افشای وجود ایمیل در `POST /password/email`، انحراف از OAuth 2.1 (پذیرش `plain` PKCE و فعال بودن `grant_type=password`)، نبود `kid`/JWKS و چرخش کلید، ناسازگاری شکسته‌کننده اسکوپ با `shared-sdk` و پیاده‌سازی صفر درصدی `CanonicalAuthBridgeService` است.

### فرامین اولویت‌دار معماری سازمانی (`stage6-backend`)
- **اولویت P0 (`MR-SSO-01-DUMP-PURGE-AND-CI-HARDENING`):** Purge mysql_backup_2026-11-06_10-21-27.sql, ssogo-backup.sql, and ssogo-backup.sql.gz from main and git history; rotate all exposed DB/OAuth/session/APP_KEY/RSA secrets; fix metarang-core.yml (needs: [governance, security-gate], least-privilege permissions) and remove 19 inline static-analysis suppression comments.
- **اولویت P0 (`MR-SSO-02-OAUTH21-JWKS-AND-SDK-CONTRACT`):** Reject PKCE plain, require S256 PKCE for all clients, disable grant_type=password, bind POST /api/oauth/authorize to auth_token, fix expired-JWT grant revocation; add kid/iss/citizen_id claims, RSA/Ed25519 key ring rotation, and /.well-known/jwks.json + /.well-known/openid-configuration; align /oauth/authorize scopes (openid, profile, citizen:read) and token payload with shared-sdk.
- **اولویت P0 (`MR-SSO-03-CANONICAL-AUTH-BRIDGE-GRPC`):** Implement metarang.canonical.v1.CanonicalAuthBridgeService (VerifyAccessToken, IntrospectCitizenSession) from shared-contracts/proto/canonical/v1/auth_bridge.proto with TLS 1.3 mTLS, mapping users.code to CitizenIdentityRef.
- **اولویت P1 (`MR-SSO-04-SECURITY-HARDENING-RATE-LIMIT-WEB3`):** Apply IP/account rate limiting to all isLegacyWeb endpoints; eliminate email enumeration in POST /password/email; enforce EmailVerifiedAt != nil in POST /api/web3/verify; wrap PUT /api/account/avatar with http.MaxBytesReader + RemoveAll(); honor s.secure on cookies, enforce SMTP TLS in cmd/worker, add MySQL TLS config, and extend HIBP check to Register/Reset.
- **اولویت P1 (`MR-SSO-05-REDIS-HOTPATH-PERF-AND-TESTS`):** Move rate limiting and sliding-session hot-path lookups to Redis, deduplicate 3x per-request auth lookups, strip password_hash from Redis user cache, remove dead sso:session writes, make MySQL MaxOpenConns configurable, purge stale rate_limits/mail_outbox rows in Cleanup, and add tests for cmd/*, cache/*, and OpenAPI 3.1 parity.

</div>
