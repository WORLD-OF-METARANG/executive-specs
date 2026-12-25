# MetaRang MCP V2 — Executive Architecture Specification (Hyperscale Dual-Endpoint)

- **Version:** `2.0.0`
- **Organization:** `WORLD-OF-METARANG` (Dynamic Active Public Repositories governed dynamically via `task-hub/schema/repo-registry.json`, `GNU AGPL-3.0`)
- **Target Scale:** `100,000,000+` concurrent ecosystem citizens and external AI clients

## 1. Dual-Endpoint Edge Gateway (`WORLD-OF-METARANG/ai-mcp-server`)
Deployed natively on **Cloudflare Workers** behind `https://mcp.metarang.com`:

1. **Public Citizen & Ecosystem Endpoint (`/mcp`):**
   - Exposes read-heavy, edge-cached ecosystem capabilities: documentation (`faqhub-api`), 3D asset catalog (`shop-3d-api`), spatial/GIS queries (`map-api`), tokenomics (`PSC`/`PSD` read models), and citizen public profiles.
   - Multi-tier edge caching (Cloudflare Cache API + KV) ensuring `<50ms` P99 latency at 100M+ user scale without saturating origin clusters (`api.metarang.com`).
   - Authenticated write/personal tools gated via OAuth 2.1 Time-Tunnel (`accounts.irpsc.com`).

2. **Internal Engineering & Self-Evolution Endpoint (`/mcp/dev`):**
   - Privately federated via **Cloudflare Service Bindings (RPC)** (`workers_dev = false` on downstream workers; zero external HMAC overhead):
     - `CODE_GRAPH` (`WORLD-OF-METARANG/code-graph` -> `CodeGraphRPC`): AST symbol graph, `get_blast_radius`, `trace_call_chain`, `find_symbol_references`, D1 FTS5 BM25 search, and `architecture-graph.json` v2.0.0 export.
     - `BALE_ROUTER` (`metarang-github-bale-router` -> `BaleRouterRPC`): Automated team dispatch.
   - Integrates read models from `task-hub` (task dependency ledger & verified KPI scores), `repo-topology` (macro runtime contracts), and `dao-governance` (approved public decisions).

## 2. Pre-Merge Atomic Gate & Zero-Regression Guarantee
- Every repository carries a machine-readable `metarang.dna.json` and `AGENTS.md`.
- No multi-repository refactor PR may merge before upstream `depends_on` tasks in `task-hub/ledger/tasks-index.json` reach completion and `code-graph` ephemeral PR blast-radius analysis passes inside `ci-actions@v2`.
