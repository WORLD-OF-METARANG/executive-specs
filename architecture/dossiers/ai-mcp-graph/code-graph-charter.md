# Executive Architecture Charter — `WORLD-OF-METARANG/code-graph` (`REPO-009`)

> **Governance Tier:** `Tier-1-Mission-Critical` · **Science Branch:** `ai-mcp-graph` · **Execution Plane:** `Edge-Worker`  
> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Readiness Score:** `81%` · **Baseline SHA:** `819c3c1ae5a56a0af420f0f1dc61c61dd6a4d7c5`  
> **Charter Authority:** `WORLD-OF-METARANG/executive-specs` · **Parent Task:** `MR-README-00-INTEL-MESH` (`task-hub#100`)

---

## 1. Strategic Mandate & System Boundaries

`WORLD-OF-METARANG/code-graph` (`REPO-009`, `AGPL-3.0-only`) is the polyrepo AST symbol indexer, cross-repository blast-radius engine, and Cloudflare D1/FTS5 edge RPC gateway (`CodeGraphRPC`) for the **WORLD-OF-METARANG** ecosystem. It combines a zero-dependency Go 1.23 concurrent AST/regex scanner, cross-repo linker, ephemeral PR overlay engine, and `task-hub` topology exporter (`indexer/`) with a TypeScript Cloudflare Worker (`gateway/`, `metarang-code-graph`) exposing 7 RPC methods over D1 SQLite recursive CTEs, FTS5 BM25 search, context-window governance, and `BaleRouterRPC` critical alerts across `1,702` source/workflow LOC.

### Architectural Non-Negotiables
1. **Zero-Override Security Enforcement:** No inline SAST or secret-scanner suppressions, no `secrets: inherit`, strict LF line endings, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), and full 40-character Commit SHA pinning on every third-party GitHub Action.
2. **Fail-Closed Auth, Prompt-Injection & Deserialization Integrity:** All engineering/admin endpoints, WebSockets, and RPCs must fail closed with constant-time/JWKS auth; untrusted inputs, RSS/code docstrings, and crawler artifacts must be strictly escaped/bounded; unsafe pickle/`torch.load`/`eval` paths must be eliminated.
3. **Atomic-Lock Blast-Radius Control:** Breaking modifications affecting `ai-mcp-server`, `task-hub`, `repo-topology`, `ci-actions`, `github-bale-router`, `audit-engine` require pre-merge blast-radius verification via `WORLD-OF-METARANG/code-graph` and linked `task-hub` governance.
4. **7-Language & Bilingual Traceability:** Public documentation maintains full 7-locale parity (`en, fa, ar, ru, zh, tr, ja`) and bilingual task handoff (`docs/tasks/<TASK-UID>/README.md`).

---

## 2. Ground-Truth Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Baseline Measurement | Target Enterprise SLA | Status |
| :--- | :--- | :--- | :---: |
| **Source & Workflow Footprint** | `45` files (`1702` source/workflow LOC, `51` symbols) | Clean source tree (zero `.pyc`/runtime binaries, modular code) | Clean Source |
| **Automated Test Coverage** | `7` test cases across `6` test file(s) (`245` LOC) | `>= 90%` branch & negative-path security coverage | **Expansion Needed** |
| **Audit Readiness Score** | **`81%`** (`AUDIT-v2026.12.19-R3`) | `>= 95%` Enterprise Tier Target | Remediation Required |
| **Security Findings Identified** | `6` verified findings (`6` Critical/High) | `0` Critical/High open findings | **Actionable Roadmap** |
| **Cross-Repo Contract Parity** | Audited against 40-repo topology, RPCs & `ci-actions@v2` | `100%` 40-repo alignment | **Tracked in `task-hub`** |

---

## 3. Executive Remediation Directives

1. **Directive P0 (`MR-CG-01`):** Align `CodeGraphRPC` Contract & Lock Down `/internal/alert-test` — Unify Worker name (`metarang-code-graph`), RPC method signatures, and `{ subject, tier }` normalization with `zod` validation; authenticate or remove `POST /internal/alert-test`, guard `invalidateRepoCache`, and fix `Number.isFinite` in `contextGovernor.ts`.
2. **Directive P0 (`MR-CG-02`):** Replace KV Rate Limiter & Harden FTS5, CTEs & Prompt-Injection Bounds — Migrate per-request KV counter to Cloudflare `[[ratelimits]]` / Durable Object, quote all FTS5 tokens, escape `LIKE` wildcards, add cycle guards to all 3 recursive CTEs, and cap/sanitize `SlicedSymbol` fields.
3. **Directive P1 (`MR-CG-03`):** Fix All 5 CI Workflows & Remove 12 Inline `G304` Suppressions — Fix `${{ secrets.GEMINI_API_KEY }}` (`metarang-core.yml:55`), add `security-gate` to `ai-spec-gate.needs`, fix `deploy-worker.yml:27`, validate `TARGET_REPO` in `incremental-index.yml`, quote `$GH_BASE_REF`, and replace all 12 inline `G304` annotations with root-containment validation.
4. **Directive P1 (`MR-CG-04`):** Harden Go Scanner, Add External-Content FTS5 & Wire Real D1 Ingestion — Reject symlinks, enforce pre-read `os.Stat` caps for `.go` and all languages, eliminate $O(M\cdot L)$ line counting, use rune-safe UTF-8 slicing, add migration `0003` (external-content FTS5 + indexes), raise 39-repo cap to 40+, and write D1 batch SQL in CI.
5. **Directive P2 (`MR-CG-05`):** Real SQLite/Miniflare Gateway & Indexer Test Suite — Cover all 7 `CodeGraphRPC` methods, FTS5 operator/hyphen/dot queries, cyclic CTEs, `sliceSymbolRow`, rate-limit edge cases, and `cmd/codegraph-indexer` CLI modes + symlink/oversize Go scanner tests.

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/code-graph` (`REPO-009`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/code-graph`** (`REPO-009` با مجوز `AGPL-3.0-only`) نمایه‌ساز چندمخزنی AST، موتور محاسبه شعاع انفجار (Blast Radius) و دروازه لبه Cloudflare D1/FTS5 (`CodeGraphRPC`) در **متاورس رنگ (متارنگ)** است. این مخزن یک نمایه‌ساز هم‌زمان Go 1.23 بدون وابستگی خارجی (اسکنر، لینکر بین‌مخزنی، همپوشانی موقت PR و خروجی گراف `task-hub`) را با ورکر TypeScript کلودفلر (`gateway/`, `metarang-code-graph`) ترکیب می‌کند که ۷ متد RPC را روی CTEهای بازگشتی D1، جستجوی FTS5، کنترل‌کننده پنجره زمینه و هشدارهای `BaleRouterRPC` در `۱٬۷۰۲` خط کد و ورک‌فلو ارائه می‌دهد.

### فرامین اولویت‌دار معماری سازمانی
- **اولویت P0 (`MR-CG-01` — Align `CodeGraphRPC` Contract & Lock Down `/internal/alert-test`):** Unify Worker name (`metarang-code-graph`), RPC method signatures, and `{ subject, tier }` normalization with `zod` validation; authenticate or remove `POST /internal/alert-test`, guard `invalidateRepoCache`, and fix `Number.isFinite` in `contextGovernor.ts`.
- **اولویت P0 (`MR-CG-02` — Replace KV Rate Limiter & Harden FTS5, CTEs & Prompt-Injection Bounds):** Migrate per-request KV counter to Cloudflare `[[ratelimits]]` / Durable Object, quote all FTS5 tokens, escape `LIKE` wildcards, add cycle guards to all 3 recursive CTEs, and cap/sanitize `SlicedSymbol` fields.
- **اولویت P1 (`MR-CG-03` — Fix All 5 CI Workflows & Remove 12 Inline `G304` Suppressions):** Fix `${{ secrets.GEMINI_API_KEY }}` (`metarang-core.yml:55`), add `security-gate` to `ai-spec-gate.needs`, fix `deploy-worker.yml:27`, validate `TARGET_REPO` in `incremental-index.yml`, quote `$GH_BASE_REF`, and replace all 12 inline `G304` annotations with root-containment validation.
- **اولویت P1 (`MR-CG-04` — Harden Go Scanner, Add External-Content FTS5 & Wire Real D1 Ingestion):** Reject symlinks, enforce pre-read `os.Stat` caps for `.go` and all languages, eliminate $O(M\cdot L)$ line counting, use rune-safe UTF-8 slicing, add migration `0003` (external-content FTS5 + indexes), raise 39-repo cap to 40+, and write D1 batch SQL in CI.
- **اولویت P2 (`MR-CG-05` — Real SQLite/Miniflare Gateway & Indexer Test Suite):** Cover all 7 `CodeGraphRPC` methods, FTS5 operator/hyphen/dot queries, cyclic CTEs, `sliceSymbolRow`, rate-limit edge cases, and `cmd/codegraph-indexer` CLI modes + symlink/oversize Go scanner tests.

</div>
