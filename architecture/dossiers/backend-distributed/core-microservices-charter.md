# Executive Architectural Charter — `WORLD-OF-METARANG/core-microservices` (`REPO-019`)

> **Governance Authority:** `WORLD-OF-METARANG/executive-specs` · **Audit Baseline:** `AUDIT-v2026.12.19-R3` (`stage6-backend`)  
> **Baseline Commit SHA:** `0e66b3540b94a59cdce52fe5ea94067404e1f8f3` · **Criticality Tier:** `Tier-0-Constitutional` · **Readiness:** `95%`

---

## 1. Executive Mandate & Architectural Boundaries

`WORLD-OF-METARANG/core-microservices` (`REPO-019`, `AGPL-3.0-only`) is the **Tier-0 Constitutional Go Microservices Backbone** of MetaRang — a Go **1.26.0** multi-module workspace (`go.work`) comprising **16 independently deployable services** (`auth`, `buildings`, `calendar`, `commercial`, `dynasty`, `features`, `financial`, `health-check`, `levels`, `notifications`, `sitemap-generator`, `social`, `storage`, `support`, `training`, `websocket-gateway`), a `shared/` module (`14` `.proto` contracts byte-identical to `shared-contracts/proto/core/*` and `openapi/openapi.yaml` byte-identical to `shared-contracts`), Kong 3.0 declarative gateway, and Kubernetes/Istio manifests. Across **1,335** tracked files (`169,896` non-test LOC across `645` modules, **3,773** indexed symbols, **504** test files / `2,388` test cases / `95,768` test LOC), it exhibits strong architectural modularity and idempotent wallet settlement in `SettleFeaturePurchase`, while carrying critical remediation priorities: predictable `math/rand` Sanctum bearer tokens paired with a publicly exposed `/api/auth/validate` oracle, unauthenticated unthrottled arbitrary file upload & Stored XSS in `storage-service`, double-refund/double-spend race conditions in `features-service` and missing `RowsAffected()` check in `commercial-service` `UnlockBalance`, missing or fail-open gRPC auth interceptors in 12 of 13 gRPC services, `0%` `CanonicalAuthBridgeService` implementation, complete non-compliance with `security-http3-api` (default plaintext gRPC, TLS 1.2 floor, plaintext HTTP/1.1), `GOSUMDB=off` across all 16 Dockerfiles, broken Istio VirtualService port drift, and an outdated `README.md` declaring 'Proprietary' in contradiction to AGPL-3.0.

- **Science Branch:** `backend-distributed` (`Backend-Go-Laravel` / `go-grpc-rest-kong-istio-mesh`)
- **Atomic-Lock Peers:** `shared-contracts`, `sso-core`, `security-http3-api`, `ai-mcp-server`, `app-reactjs`, `web-nextjs`, `ci-actions`
- **Mapped Bale Working Group:** `repo:core-microservices (team_chat_id: 5703121948, github-bale-router/kv-seed.json)`

---

## 2. SLA & Forensic Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Current Measured Baseline | Target SLA (`100M+` Scale) | Status |
| :--- | :--- | :--- | :---: |
| **Audit Readiness Score** | `95%` | `>= 95%` | **Hardening Required** |
| **Codebase & Export Surface** | `1335` files · `169,896` LOC · `3773` symbols | Clean contracts + strict typing | **Indexed** |
| **Automated Test Coverage** | `504` files · `2388` test cases | Adversarial security + concurrency gates | **Hardening Required (`P0/P1`)** |
| **Cross-Repo Contract Parity** | Cross-checked vs `shared-contracts` & peer apps | `100%` OpenAPI 3.1 + `CanonicalAuthBridgeService` | **Remediation (`P0/P1`)** |
| **Security & Transport Posture** | `SEC-CORE-01` (`CRITICAL`) | Zero-trust TLS 1.3 mTLS + strict auth/validation | **Immediate Remediation (`P0`)** |

---

## 3. Executive Remediation Directives (`task-hub` Work Packages)

1. **Directive P0 (`MR-CORE-01-AUTH-CRYPTO-AND-GRPC-HARDENING`):** Replace math/rand with crypto/rand in token_repository.go and id_generator.go; remove public Kong exposure of POST /api/auth/validate; move OAuth/WS tokens out of query strings; enforce fail-closed UnaryServerInterceptor & StreamServerInterceptor across all 13 gRPC services; fix credentialed CORS reflection in websocket-gateway and k8s Kong config. *(Verify: `make test-unit && make test-services && make lint`)*
2. **Directive P0 (`MR-CORE-02-FINANCIAL-CONCURRENCY-AND-OUTBOX`):** Wrap RejectBuyRequest, DeleteBuyRequest, handleLimitedFeature, and buyFromRGB in MySQL transactions with FOR UPDATE locks and deterministic IdempotencyKey; fix commercial-service UnlockBalance (delete first + require RowsAffected()==1) and enforce validWalletAsset + decimalFromAmount; pass IdempotencyKey in financial-service WalletAdapter; verify Sadad callback Token before failing orders, redact Sadad logs, implement Transactional Outbox, and remove dead buy_request_service.go. *(Verify: `make test-database && make test-services`)*
3. **Directive P0 (`MR-CORE-03-STORAGE-UPLOAD-SECURITY`):** Require auth & rate limiting on /api/upload, enforce http.MaxBytesReader, chunk bounds, strict magic-byte/extension allowlists, and nosniff + Content-Disposition: attachment on /uploads/; upgrade storage-service FTP to FTPS with mutex safety and path traversal checks; add USER appuser to storage-service/Dockerfile, remove GOSUMDB=off in all 16 Dockerfiles, add k8s securityContext, and configure HTTP timeouts across all 16 services. *(Verify: `cd services/storage-service && go test ./... -race && make lint`)*
4. **Directive P1 (`MR-CORE-04-CANONICAL-AUTH-AND-MTLS-HTTP3`):** Implement metarang.canonical.v1.CanonicalAuthBridgeService (VerifyAccessToken, IntrospectCitizenSession) with stateless ES256/RS256 JWTs; upgrade shared/pkg/grpc/tls.go to TLS 1.3 + mandatory mTLS by default, enable GRPC_TLS_ENABLED=true, align Kong/Caddy h3 ingress & Idempotency-Key mutations, fix k8s/istio/virtual-services.yaml ports, sync k8s/kong/kong-config.yaml, and add k8s/sitemap-generator-service. *(Verify: `make kong-validate && make test-unit`)*
5. **Directive P2 (`MR-CORE-05-CI-GOVERNANCE-AND-DOC-PARITY`):** Fix .github/workflows/metarang-core.yml:37 (needs: [governance, security-gate]), remove stray query and .gopls/settings.json, add metarang.dna.json, expand tests/database concurrency coverage, and debounce/cache auth-service last_used_at updates. *(Verify: `make test-all && make lint`)*

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/core-microservices` (`REPO-019`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/core-microservices`** (`REPO-019` با مجوز `GNU AGPL-3.0-only`) **ستون فقرات میکروسرویس‌های Go سطح صفر (Tier-0)** منظومه متارنگ است که در قالب یک فضای کاری چندماژوله Go **1.26.0** (`go.work`) شامل **۱۶ میکروسرویس مستقل** (`auth`، `buildings`، `calendar`، `commercial`، `dynasty`، `features`، `financial`، `health-check`، `levels`، `notifications`، `sitemap-generator`، `social`، `storage`، `support`، `training` و `websocket-gateway`)، ماژول مشترک `shared/` (دارای ۱۴ فایل `.proto` و `openapi.yaml` با تطابق ۱۰۰٪ بایت‌به‌بایت با `shared-contracts`)، دروازه Kong 3.0 و مانیفست‌های Kubernetes/Istio سازمان‌دهی شده است. در **۱٬۳۳۵** فایل ثبت‌شده (`۱۶۹٬۸۹۶` خط کد غیرآزمونی در `۶۴۵` ماژول، **۳٬۷۷۳** نماد و **۵۰۴** فایل آزمون با `۲٬۳۸۸` تست)، با وجود ساختار ماژولار قوی، یافته‌های بحرانی زیر احصا شدند: تولید توکن‌های Bearer با `math/rand` غیررمزنگاری همراه با افشای عمومی `/api/auth/validate`، آپلود فایل دلخواه بدون احراز هویت و XSS ذخیره‌شده در `storage-service`، شرایط مسابقه بازپرداخت/خرج دوباره در `features-service` و نبود بررسی `RowsAffected()` در `UnlockBalance`، نبود یا خطاپذیری باز (Fail-Open) رهگیرهای احراز هویت gRPC در ۱۲ از ۱۳ سرویس، پیاده‌سازی صفر درصدی `CanonicalAuthBridgeService`، عدم انطباق با سیاست `security-http3-api` (gRPC متن‌ساده پیش‌فرض و کف TLS 1.2)، تنظیم `GOSUMDB=off` در هر ۱۶ Dockerfile و تناقض لایسنس در README قبلی.

### فرامین اولویت‌دار معماری سازمانی (`stage6-backend`)
- **اولویت P0 (`MR-CORE-01-AUTH-CRYPTO-AND-GRPC-HARDENING`):** Replace math/rand with crypto/rand in token_repository.go and id_generator.go; remove public Kong exposure of POST /api/auth/validate; move OAuth/WS tokens out of query strings; enforce fail-closed UnaryServerInterceptor & StreamServerInterceptor across all 13 gRPC services; fix credentialed CORS reflection in websocket-gateway and k8s Kong config.
- **اولویت P0 (`MR-CORE-02-FINANCIAL-CONCURRENCY-AND-OUTBOX`):** Wrap RejectBuyRequest, DeleteBuyRequest, handleLimitedFeature, and buyFromRGB in MySQL transactions with FOR UPDATE locks and deterministic IdempotencyKey; fix commercial-service UnlockBalance (delete first + require RowsAffected()==1) and enforce validWalletAsset + decimalFromAmount; pass IdempotencyKey in financial-service WalletAdapter; verify Sadad callback Token before failing orders, redact Sadad logs, implement Transactional Outbox, and remove dead buy_request_service.go.
- **اولویت P0 (`MR-CORE-03-STORAGE-UPLOAD-SECURITY`):** Require auth & rate limiting on /api/upload, enforce http.MaxBytesReader, chunk bounds, strict magic-byte/extension allowlists, and nosniff + Content-Disposition: attachment on /uploads/; upgrade storage-service FTP to FTPS with mutex safety and path traversal checks; add USER appuser to storage-service/Dockerfile, remove GOSUMDB=off in all 16 Dockerfiles, add k8s securityContext, and configure HTTP timeouts across all 16 services.
- **اولویت P1 (`MR-CORE-04-CANONICAL-AUTH-AND-MTLS-HTTP3`):** Implement metarang.canonical.v1.CanonicalAuthBridgeService (VerifyAccessToken, IntrospectCitizenSession) with stateless ES256/RS256 JWTs; upgrade shared/pkg/grpc/tls.go to TLS 1.3 + mandatory mTLS by default, enable GRPC_TLS_ENABLED=true, align Kong/Caddy h3 ingress & Idempotency-Key mutations, fix k8s/istio/virtual-services.yaml ports, sync k8s/kong/kong-config.yaml, and add k8s/sitemap-generator-service.
- **اولویت P2 (`MR-CORE-05-CI-GOVERNANCE-AND-DOC-PARITY`):** Fix .github/workflows/metarang-core.yml:37 (needs: [governance, security-gate]), remove stray query and .gopls/settings.json, add metarang.dna.json, expand tests/database concurrency coverage, and debounce/cache auth-service last_used_at updates.

</div>
