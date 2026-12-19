# Executive Architecture Charter — `WORLD-OF-METARANG/shared-contracts` (`REPO-006`)

> **Governance Tier:** `Tier-0-Constitutional` · **Science Branch:** `architecture-topology` · **Execution Plane:** `AI-Governance-Specs`  
> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Readiness Score:** `74%` · **Baseline SHA:** `9ad017ad5bd355cf2bd1a8ac3ece3e097fa1e0b9`  
> **Charter Authority:** `WORLD-OF-METARANG/executive-specs` · **Parent Task:** `MR-README-00-INTEL-MESH` (`task-hub#100`)

---

## 1. Strategic Mandate & System Boundaries

`WORLD-OF-METARANG/shared-contracts` (`REPO-006`, `AGPL-3.0-only`) is the constitutional Single Source of Truth for cross-repository binary, HTTP, Web3, and i18n contracts across MetaRang: **23 `.proto` definitions** (`2` `proto/canonical/v1/*`, `14` `proto/core/*`, `7` `proto/world3d/*`), **11 normalized Arbitrum One (`chainId: 42161`) Solidity ABIs** (`abis/index.json` `v1.1.0`), **4 OpenAPI 3.1 specifications** (`core-microservices`, `sso-core`, `admin-panel`, `shop-3d-api`), and the **7-locale i18n manifest** (`i18n/locales-manifest.json`, `1,819` keys/locale), guarded by `scripts/validate_contracts.py` (`97` LOC) and `.github/workflows/contract-breaking-gate.yml`.

### Architectural Non-Negotiables
1. **Zero-Override Security Enforcement:** No inline SAST or secret-scanner suppressions, no `secrets: inherit`, strict LF line endings, and full 40-character Commit SHA pinning on every third-party GitHub Action.
2. **Cryptographic & Contract Integrity:** All security checks, hashes, and webhook verifications must use SHA-256 or stronger with constant-time comparisons, fail-closed defaults, and canonical serialization across Python and Node.js runtimes.
3. **Atomic-Lock Blast-Radius Control:** Breaking modifications affecting `shared-sdk`, `blockchain-abi`, `core-microservices`, `world-3d-server`, `sso-core`, `i18n-engine` require pre-merge blast-radius verification via `WORLD-OF-METARANG/code-graph` and linked `task-hub` governance.
4. **7-Language & Bilingual Traceability:** Public documentation maintains full 7-locale parity (`en, fa, ar, ru, zh, tr, ja`) and bilingual task handoff (`docs/tasks/<TASK-UID>/README.md`).

---

## 2. Ground-Truth Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Baseline Measurement | Target Enterprise SLA | Status |
| :--- | :--- | :--- | :---: |
| **Source & Workflow Footprint** | `57` files (`4671` source/workflow LOC, `63` symbols) | Clean source tree (zero `.pyc` binaries, modular code) | Attention (`.pyc` cleanup) |
| **Automated Test Coverage** | `1` test cases across `1` test file(s) (`19` LOC) | `>= 90%` branch & negative-path coverage | **Expansion Needed** |
| **Audit Readiness Score** | **`74%`** (`AUDIT-v2026.12.19-R3`) | `>= 95%` Constitutional Tier Target | Hardening Required |
| **Security Findings Identified** | `5` verified findings (`3` Critical/High) | `0` Critical/High open findings | **Actionable Roadmap** |
| **Cross-Repo Contract Parity** | Audited against 40-repo topology & `ci-actions@v2` | `100%` 40-repo alignment | **Tracked in `task-hub`** |

---

## 3. Executive Remediation Directives

1. **Directive P0 (`MR-SC-01-FIX-SECRET-EXPR-AND-ABI-CANON` · `MR-INFRA-07-CONTRACTS`):** Fix `${{ secrets.GEMINI_API_KEY }}` + `needs: [governance, security-gate]` in `metarang-core.yml`, standardize ABI hashing to compact `json.dumps(abi, separators=(',', ':'))` matching `blockchain-abi` (`19082e2373813c11...`), and verify `bundle_sha256`. *Impact:* Eliminates cross-repo SHA-256 divergence and restores CI security gate.
2. **Directive P0 (`MR-SC-02-SDK-11-ABI-PARITY` · `EP-02-SDK`):** Update `shared-sdk/scripts/sync-contracts.mjs` to auto-generate all 11 ABI exports (`CitizenLevelsPeleAbi`, `LevelAssets1155Abi`, `LevelRewardNFTLegacyAbi` + existing 8) in `shared-sdk/src/contracts/abis.ts` directly from `shared-contracts/abis/*.abi.json`. *Impact:* Closes the 11-vs-8 contract ABI export drift across Web3 frontends.
3. **Directive P1 (`MR-SC-03-LOCK-CANONICAL-V1-PROTOS` · `MR-ENTRY-01-PROTO`):** Add `proto/canonical/v1/common.proto` and `proto/canonical/v1/auth_bridge.proto` (`CanonicalAuthBridgeService`) to `schemas/contracts-baseline.lock.json` and integrate `buf lint` + `buf breaking` in `contract-breaking-gate.yml`. *Impact:* Protects canonical cross-service auth bridge against wire-breaking edits.
4. **Directive P1 (`MR-SC-04-CLEAN-PYC-AND-GITIGNORE` · `MR-INFRA-08-AUDIT`):** Add `.gitignore`, purge both committed `.pyc` files from `main`, and add `AGENTS.md`, `GEMINI.md`, and `metarang.dna.json`. *Impact:* Eliminates binary pollution and raises audit readiness from 74% to 95%+.
5. **Directive P2 (`MR-SC-05-OPENAPI-NEGATIVE-TESTS` · `EP-02-CONTRACTS`):** Add OpenAPI 3.1 JSON/YAML validation, `i18n/locales-manifest.json` SHA-256 verification, and >= 12 negative-path unit tests in `tests/test_contracts_gate.py`. *Impact:* Guarantees deterministic contract integrity across all 4 protocol planes.

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/shared-contracts` (`REPO-006`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/shared-contracts`** (`REPO-006` با مجوز `GNU AGPL-3.0`) منبع حقیقت واحد و قانونی برای تمامی قراردادهای میان‌مخزنی متارنگ است: **۲۳ فایل Protobuf** (`۲` قرارداد کانونیکال `metarang.canonical.v1`، `۱۴` سرویس `core-microservices` و `۷` سرویس `world-3d-server`)، **۱۱ فایل ABI استانداردشده Arbitrum One (`chainId: 42161`)**، **۴ مشخصه OpenAPI 3.1** (`core-microservices`، `sso-core`، `admin-panel`، `shop-3d-api`) و **مانیفست ۷ زبانه i18n** (`۱٬۸۱۹` کلید در هر زبان) که توسط `scripts/validate_contracts.py` و دروازه شکست قراردادها (`contract-breaking-gate.yml`) پایش می‌شوند.

### فرامین اولویت‌دار معماری سازمانی
- **اولویت P0 (`MR-SC-01-FIX-SECRET-EXPR-AND-ABI-CANON`):** Fix `${{ secrets.GEMINI_API_KEY }}` + `needs: [governance, security-gate]` in `metarang-core.yml`, standardize ABI hashing to compact `json.dumps(abi, separators=(',', ':'))` matching `blockchain-abi` (`19082e2373813c11...`), and verify `bundle_sha256`.
- **اولویت P0 (`MR-SC-02-SDK-11-ABI-PARITY`):** Update `shared-sdk/scripts/sync-contracts.mjs` to auto-generate all 11 ABI exports (`CitizenLevelsPeleAbi`, `LevelAssets1155Abi`, `LevelRewardNFTLegacyAbi` + existing 8) in `shared-sdk/src/contracts/abis.ts` directly from `shared-contracts/abis/*.abi.json`.
- **اولویت P1 (`MR-SC-03-LOCK-CANONICAL-V1-PROTOS`):** Add `proto/canonical/v1/common.proto` and `proto/canonical/v1/auth_bridge.proto` (`CanonicalAuthBridgeService`) to `schemas/contracts-baseline.lock.json` and integrate `buf lint` + `buf breaking` in `contract-breaking-gate.yml`.
- **اولویت P1 (`MR-SC-04-CLEAN-PYC-AND-GITIGNORE`):** Add `.gitignore`, purge both committed `.pyc` files from `main`, and add `AGENTS.md`, `GEMINI.md`, and `metarang.dna.json`.

</div>
