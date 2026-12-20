# Executive Architecture Charter — `WORLD-OF-METARANG/security-http3-api` (`REPO-025`)

> **Governance Tier:** `Tier-0-Constitutional` · **Science Branch:** `devops-cybersecurity` · **Execution Plane:** `Edge-Worker`  
> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Readiness Score:** `78%` · **Baseline SHA:** `d2f0fbb3e6d3c5c777aa85b6eb8e557be8d8ce29`  
> **Charter Authority:** `WORLD-OF-METARANG/executive-specs` · **Parent Task:** `MR-README-00-INTEL-MESH` (`task-hub#100`)

---

## 1. Strategic Mandate & System Boundaries

`WORLD-OF-METARANG/security-http3-api` (`REPO-025` / operational alias `REPO-019`, `AGPL-3.0-only`) is the Zero-Override HTTP/3 + QUIC + TLS 1.3 + Dual-Hop mTLS API Gateway specification, hardened Caddy reference configuration (`configs/Caddyfile.h3-strict`), declarative machine-readable policy (`policies/http3-zero-override-policy.json`), and automated Python compliance auditor (`scripts/validate_http3_security.py`, `87` LOC + `tests/test_http3_security_policy.py`, `3` pytest cases). It mandates pure QUIC/HTTP/3 (`h3` over `udp/443`), forbids public TCP/80 and TCP/443 downgrade listeners, pins TLS strictly to `tls1.3`, bans QUIC 0-RTT early data (`allow_0rtt false`), and requires dual-hop mTLS (`require_and_verify` at edge + upstream `tls_client_auth` & `tls_trusted_ca_certs` to `api-backend.internal`).

### Architectural Non-Negotiables
1. **Zero-Override Security Enforcement:** No inline SAST or secret-scanner suppressions, no `secrets: inherit`, strict LF line endings, and full 40-character Commit SHA pinning on every third-party GitHub Action.
2. **Cryptographic & Supply-Chain Integrity:** All security checks, hashes, and webhook verifications must use SHA-256 or stronger with constant-time comparisons and fail-closed defaults when credentials are absent.
3. **Atomic-Lock Blast-Radius Control:** Breaking modifications affecting `ci-actions`, `core-microservices`, `sso-core` require pre-merge blast-radius verification via `WORLD-OF-METARANG/code-graph` and linked `task-hub` governance.
4. **7-Language & Bilingual Traceability:** Public documentation maintains full 7-locale parity (`en, fa, ar, ru, zh, tr, ja`) and bilingual task handoff (`docs/tasks/<TASK-UID>/README.md`).

---

## 2. Ground-Truth Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Baseline Measurement | Target Enterprise SLA | Status |
| :--- | :--- | :--- | :---: |
| **Source & Workflow Footprint** | `19` files (`183` source/workflow LOC, `4` symbols) | Clean source tree (zero `.pyc` binaries, modular code) | Attention (`.pyc` cleanup) |
| **Automated Test Coverage** | `3` test cases across `1` test file(s) (`43` LOC) | `>= 90%` branch & negative-path coverage | **Expansion Needed** |
| **Audit Readiness Score** | **`78%`** (`AUDIT-v2026.12.19-R3`) | `>= 95%` Constitutional Tier Target | Hardening Required |
| **Security Findings Identified** | `5` verified findings (`2` Critical/High) | `0` Critical/High open findings | **Actionable Roadmap** |
| **Cross-Repo Contract Parity** | Audited against 40-repo topology & `ci-actions@v2` | `100%` 40-repo alignment | **Tracked in `task-hub`** |

---

## 3. Executive Remediation Directives

1. **Directive P0 (`MR-H3-01-VALIDATOR-HARDEN` · `MR-INFRA-03-CI`):** Validate `token_requirements` (forbid `none`/`HS256`, enforce `ES256`/`ES384`/`RS256` & idempotency), strip Caddyfile `#` comments before regex checks, enforce `admin off`, `bind udp/`, HSTS, `tls_server_name`, and `1 <= max_leaf_validity_days <= 90`. *Impact:* Closes policy-bypass and comment-spoofing gaps in Zero-Override enforcement.
2. **Directive P0 (`MR-H3-02-CLEAN-PYC-AND-PIN` · `MR-INFRA-08-AUDIT`):** Add `.gitignore`, remove all 3 committed `.pyc` files from `main`, and pin `pytest==9.2.0` (with hashes) in `requirements.txt`. *Impact:* Eliminates binary artifacts and unpinned test dependencies.
3. **Directive P1 (`MR-H3-03-DNA-METADATA-SYNC` · `EP-02-DNA`):** Align `metarang.dna.json` (`tier-1-core-runtime`, `edge`, `http3-quic-mtls-gateway`, `stateless_execution: true`) and `audit-engine/registry/repos-40.json` (`ci_profile: python`). *Impact:* Restores 100% 4D taxonomy consistency across vaults.
4. **Directive P1 (`MR-H3-04-CADDY-VALIDATE-CI` · `MR-INFRA-03-CI`):** Add containerized `caddy validate --config configs/Caddyfile.h3-strict` and expand pytest negative-path coverage to >= 15 assertions. *Impact:* Raises audit readiness from `78%` to `96%+`.
5. **Directive P2 (`MR-H3-05-HYPERSCALE-UPSTREAM` · `MR-INFRA-08-AUDIT`):** Parameterize upstream pool via env/DNS SRV with active mTLS health probes, UDP buffer tuning, and per-client-cert rate limiting. *Impact:* Prepares gateway reference config for multi-node production traffic.

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/security-http3-api` (`REPO-025`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/security-http3-api`** (`REPO-025` / شناسه عملیاتی `REPO-019` با مجوز `GNU AGPL-3.0`) مرجع معماری دروازه API بدون استثنا (Zero-Override) بر بستر HTTP/3 + QUIC + TLS 1.3 + mTLS دومرحله‌ای است. این مخزن پیکربندی سخت‌سازی‌شده Caddy (`configs/Caddyfile.h3-strict`)، سیاست ماشین‌خوان (`policies/http3-zero-override-policy.json`) و ممیز خودکار پایتونی (`scripts/validate_http3_security.py` به همراه ۳ آزمون `pytest`) را نگهداری می‌کند و اجرای انحصاری `h3` روی `udp/443`، مسدودسازی کامل پورت‌های TCP/80 و TCP/443، قفل سخت روی `tls1.3`، ممنوعیت `allow_0rtt` و احراز هویت متقابل دومرحله‌ای (`require_and_verify` در لبه و `tls_client_auth` در بالادست) را اجباری می‌سازد.

### فرامین اولویت‌دار معماری سازمانی
- **اولویت P0 (`MR-H3-01-VALIDATOR-HARDEN`):** Validate `token_requirements` (forbid `none`/`HS256`, enforce `ES256`/`ES384`/`RS256` & idempotency), strip Caddyfile `#` comments before regex checks, enforce `admin off`, `bind udp/`, HSTS, `tls_server_name`, and `1 <= max_leaf_validity_days <= 90`.
- **اولویت P0 (`MR-H3-02-CLEAN-PYC-AND-PIN`):** Add `.gitignore`, remove all 3 committed `.pyc` files from `main`, and pin `pytest==9.2.0` (with hashes) in `requirements.txt`.
- **اولویت P1 (`MR-H3-03-DNA-METADATA-SYNC`):** Align `metarang.dna.json` (`tier-1-core-runtime`, `edge`, `http3-quic-mtls-gateway`, `stateless_execution: true`) and `audit-engine/registry/repos-40.json` (`ci_profile: python`).
- **اولویت P1 (`MR-H3-04-CADDY-VALIDATE-CI`):** Add containerized `caddy validate --config configs/Caddyfile.h3-strict` and expand pytest negative-path coverage to >= 15 assertions.

</div>
