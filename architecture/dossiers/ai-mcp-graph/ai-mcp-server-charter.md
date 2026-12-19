# Executive Architecture Charter — `WORLD-OF-METARANG/ai-mcp-server` (`REPO-038`)

> **Governance Tier:** `Tier-1-Mission-Critical` · **Science Branch:** `ai-mcp-graph` · **Execution Plane:** `Edge-Worker`  
> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Readiness Score:** `93%` · **Baseline SHA:** `bf4e5852bec5d7e04da860f152ba90aa9a71b286`  
> **Charter Authority:** `WORLD-OF-METARANG/executive-specs` · **Parent Task:** `MR-README-00-INTEL-MESH` (`task-hub#100`)

---

## 1. Strategic Mandate & System Boundaries

`WORLD-OF-METARANG/ai-mcp-server` (`REPO-038`, `v2.0.0`, `AGPL-3.0-only`) is the zero-dependency Cloudflare Workers dual-plane Streamable HTTP Model Context Protocol (MCP `2025-03-26`) gateway serving public AI assistants (`/mcp`, 5 public tools, 3 resources, 2 prompts) and authenticated Gemini CLI engineering agents (`/mcp/dev`, 10 engineering tools). It orchestrates cross-repo blast-radius and symbol queries over `CodeGraphRPC`, inspects `shared-contracts` ABIs/OpenAPI/i18n manifests and `task-hub` ledgers via GitHub raw endpoints, and layers L1 isolate memory, L2 Cloudflare Cache API, and L3 KV edge caching across `1,338` source/workflow LOC.

### Architectural Non-Negotiables
1. **Zero-Override Security Enforcement:** No inline SAST or secret-scanner suppressions, no `secrets: inherit`, strict LF line endings, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), and full 40-character Commit SHA pinning on every third-party GitHub Action.
2. **Fail-Closed Auth, Prompt-Injection & Deserialization Integrity:** All engineering/admin endpoints, WebSockets, and RPCs must fail closed with constant-time/JWKS auth; untrusted inputs, RSS/code docstrings, and crawler artifacts must be strictly escaped/bounded; unsafe pickle/`torch.load`/`eval` paths must be eliminated.
3. **Atomic-Lock Blast-Radius Control:** Breaking modifications affecting `code-graph`, `shared-contracts`, `task-hub`, `repo-topology`, `github-bale-router`, `core-microservices`, `sso-core` require pre-merge blast-radius verification via `WORLD-OF-METARANG/code-graph` and linked `task-hub` governance.
4. **7-Language & Bilingual Traceability:** Public documentation maintains full 7-locale parity (`en, fa, ar, ru, zh, tr, ja`) and bilingual task handoff (`docs/tasks/<TASK-UID>/README.md`).

---

## 2. Ground-Truth Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Baseline Measurement | Target Enterprise SLA | Status |
| :--- | :--- | :--- | :---: |
| **Source & Workflow Footprint** | `31` files (`1338` source/workflow LOC, `31` symbols) | Clean source tree (zero `.pyc`/runtime binaries, modular code) | Clean Source |
| **Automated Test Coverage** | `4` test cases across `1` test file(s) (`243` LOC) | `>= 90%` branch & negative-path security coverage | **Expansion Needed** |
| **Audit Readiness Score** | **`93%`** (`AUDIT-v2026.12.19-R3`) | `>= 95%` Enterprise Tier Target | Near Target |
| **Security Findings Identified** | `6` verified findings (`6` Critical/High) | `0` Critical/High open findings | **Actionable Roadmap** |
| **Cross-Repo Contract Parity** | Audited against 40-repo topology, RPCs & `ci-actions@v2` | `100%` 40-repo alignment | **Tracked in `task-hub`** |

---

## 3. Executive Remediation Directives

1. **Directive P0 (`MR-MCP-01`):** Fail-Closed `/mcp/dev` Auth, Time-Tunnel JWKS & Plane Isolation — Fail closed on absent `MCP_DEV_TOKEN`, implement `RS256/ES256` Time-Tunnel JWKS verification + constant-time token check, authenticate `GET /mcp/dev`, restrict `/mcp/dev` CORS origins, remove unknown-tool fallthrough to `executeDevTool`, and scope dev resources/prompts to `/mcp/dev`.
2. **Directive P0 (`MR-MCP-02`):** Repair `CodeGraphRPC` Service Binding & Positional Signatures — Update `wrangler.toml:22` to `metarang-code-graph`, align `traceCallChain`/`findSymbolReferences`/`searchSymbols` arity and `{ subject, tier: 'internal' }` caller envelope, and add strict RPC contract tests.
3. **Directive P1 (`MR-MCP-03`):** JSON-RPC Crash Guard, Batch/Schema Validation & Distributed Rate Limiter — Return `-32600` on malformed/null JSON-RPC payloads, cap batch size and body bytes, replace isolate `Map` with Cloudflare Rate Limiting/Durable Objects, validate all tool arguments with regex/bounds, harden `fetchGitHubJson` timeouts/redirects, and sanitize `dev_analyze_task_spec`.
4. **Directive P1 (`MR-MCP-04`):** Wire Non-Blocking Edge Cache (`waitUntil`) & Reconcile On-Chain Tokenomics — Provision `MCP_EDGE_CACHE` KV + custom route `mcp.metarang.com`, pass `ctx.waitUntil` with safe `try/catch` to `withEdgeCache`, reconcile `tokenomics.json` against `token-psc`/`token-psd`, and wire stubbed tools to live endpoints.
5. **Directive P2 (`MR-MCP-05`):** Fix CI Sequential AI Gate, Pin Wrangler & Expand Test Suite to >=90% — Set `ai-spec-gate.needs: [governance, security-gate]`, scope job permissions, pin `wrangler` in `devDependencies` with deploy concurrency, sync `metarang.dna.json` (`AGPL-3.0-only`, 40 repos, peers), and test all 15 tools + negative security paths.

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/ai-mcp-server` (`REPO-038`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/ai-mcp-server`** (`REPO-038`، نسخه `2.0.0` با مجوز `AGPL-3.0-only`) دروازه دوصفحه‌ای Streamable HTTP مبتنی بر Cloudflare Workers برای پروتکل MCP (`2025-03-26`) در **متاورس رنگ (متارنگ)** است که صفحه عمومی `/mcp` (۵ ابزار عمومی، ۳ منبع، ۲ پرامپت) و صفحه مهندسی `/mcp/dev` (۱۰ ابزار ویژه Gemini CLI) را ارائه می‌دهد. این سرویس از طریق `CodeGraphRPC` تحلیل شعاع انفجار و گراف نمادها را فراخوانی می‌کند، قراردادهای `shared-contracts` و دفترکل `task-hub` را بررسی می‌نماید و از کش سه‌لایه لبه (حافظه ایزوله + Cache API + KV) در `۱٬۳۳۸` خط کد منبع و ورک‌فلو بهره می‌برد.

### فرامین اولویت‌دار معماری سازمانی
- **اولویت P0 (`MR-MCP-01` — Fail-Closed `/mcp/dev` Auth, Time-Tunnel JWKS & Plane Isolation):** Fail closed on absent `MCP_DEV_TOKEN`, implement `RS256/ES256` Time-Tunnel JWKS verification + constant-time token check, authenticate `GET /mcp/dev`, restrict `/mcp/dev` CORS origins, remove unknown-tool fallthrough to `executeDevTool`, and scope dev resources/prompts to `/mcp/dev`.
- **اولویت P0 (`MR-MCP-02` — Repair `CodeGraphRPC` Service Binding & Positional Signatures):** Update `wrangler.toml:22` to `metarang-code-graph`, align `traceCallChain`/`findSymbolReferences`/`searchSymbols` arity and `{ subject, tier: 'internal' }` caller envelope, and add strict RPC contract tests.
- **اولویت P1 (`MR-MCP-03` — JSON-RPC Crash Guard, Batch/Schema Validation & Distributed Rate Limiter):** Return `-32600` on malformed/null JSON-RPC payloads, cap batch size and body bytes, replace isolate `Map` with Cloudflare Rate Limiting/Durable Objects, validate all tool arguments with regex/bounds, harden `fetchGitHubJson` timeouts/redirects, and sanitize `dev_analyze_task_spec`.
- **اولویت P1 (`MR-MCP-04` — Wire Non-Blocking Edge Cache (`waitUntil`) & Reconcile On-Chain Tokenomics):** Provision `MCP_EDGE_CACHE` KV + custom route `mcp.metarang.com`, pass `ctx.waitUntil` with safe `try/catch` to `withEdgeCache`, reconcile `tokenomics.json` against `token-psc`/`token-psd`, and wire stubbed tools to live endpoints.
- **اولویت P2 (`MR-MCP-05` — Fix CI Sequential AI Gate, Pin Wrangler & Expand Test Suite to >=90%):** Set `ai-spec-gate.needs: [governance, security-gate]`, scope job permissions, pin `wrangler` in `devDependencies` with deploy concurrency, sync `metarang.dna.json` (`AGPL-3.0-only`, 40 repos, peers), and test all 15 tools + negative security paths.

</div>
