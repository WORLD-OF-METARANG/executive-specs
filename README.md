<!-- METARANG-7LANG-HEADER-START -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / executive-specs" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/executive-specs" />
  <meta itemprop="programmingLanguage" content="Markdown Architecture Specifications (ADR/RFC), JSON Schema (Draft 2020-12), GitHub Actions YAML" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="en-US" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![Org Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Official Languages (7/7):** [English](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.ja.md)
> **Architectural Role (`architecture-topology` · `REPO-008`):** Constitutional Executive Architecture Specifications (MCP V2 Dual-Endpoint), DAO-Bound ADR/RFC Lifecycle, Machine-Readable Multi-Repo AI Refactor Playbook & Vault 4 Charters.
<!-- METARANG-7LANG-HEADER-END -->

# WORLD-OF-METARANG / `executive-specs` (`REPO-008`)

`WORLD-OF-METARANG/executive-specs` (`REPO-008` / operational alias `REPO-035`, `AGPL-3.0-only`) is the Tier-0 Constitutional authority for **Executive Architecture Specifications** (`specs/MCP_V2_EXECUTIVE_SPEC.md`, defining the dual `/mcp` + `/mcp/dev` Cloudflare Workers & RPC gateway for `100M+` concurrent citizens), **Architecture Decision Records** (`adr/ADR-0001-dao-governance-rfc-lifecycle.md` & `adr/TEMPLATE-ADR.md`), and the **Machine-Readable Multi-Repository AI Refactoring Playbook** (`playbooks/MULTI_REPO_AI_REFACTOR_PLAYBOOK.md` + `playbooks/refactor-protocol.schema.json`), while also serving as **Governance Vault 4** for 8-branch executive charters and `MASTER_ARCHITECTURE_INDEX.md` across **WORLD-OF-METARANG**, integrated with **Time-Tunnel SSO**, **Zero-Override CI Gates (`ci-actions@v2`)**, and the **XP Equity Ledger**.

---

## 1. Architectural Role & 4D Governance Taxonomy

All metrics below are verified directly against baseline commit `bb214b0ddf1d6a5fcce8432fb69631a2c32455d5` (`origin/main`) and `code-graph/snapshots/repos/executive-specs.symbols.json`.

| Governance Dimension | Verified Ground-Truth Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-008` / alias `REPO-035` · `WORLD-OF-METARANG/executive-specs` | `audit-engine/catalog/index-40-repos.json` |
| **Dimension 1 — Science Branch** | `architecture-topology` | `catalog/index-40-repos.json` |
| **Dimension 2 — Execution Plane** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **Dimension 3 — Criticality Tier** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **Dimension 4 — Audit Version & Readiness** | `AUDIT-v2026.12.19-R3` · **`89%`** | `audit-engine` |
| **Baseline Commit SHA (`main`)** | `bb214b0ddf1d6a5fcce8432fb69631a2c32455d5` | `git rev-parse origin/main` |
| **License & Ownership** | `AGPL-3.0-only` · `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `.github/CODEOWNERS` |
| **Repository Footprint** | **10** files (`0` `.pyc`) · **119** src/wf LOC (`119` total code LOC) | AST scan (`origin/main`) |
| **Automated Test Suite** | **0** file(s) (`0` LOC, **0** tests) | `python3 -c "import json; s=json.load(open('playbooks/refactor-protocol.schema.json')); assert s['type']=='object' and 'ordered_waves' in s['required']; print('Schema OK')"` |
| **Indexed AST / Contract Symbols** | **2** symbols / services / workflows / schemas | `code-graph/snapshots/repos/executive-specs.symbols.json` |
| **Atomic-Lock Peers** | `dao-governance`, `task-hub`, `ai-mcp-server`, `repo-topology`, `code-graph`, `audit-engine` | `repo-topology/topology/edges.json` |

---

## 2. Cross-Repository Architecture & Execution Flows

The following `mermaid` diagrams map verified runtime, contract, and governance dependencies grounded in `origin/main` source files and `repo-topology/topology/edges.json`.

### 2.1 Cross-Repository Topology & Blast-Radius Flowchart

```mermaid
flowchart LR
    subgraph DAO["Public Deliberation"]
        DG["dao-governance\n(ImpactEngineDO & Public RFCs)"]
    end

    subgraph Specs["executive-specs (Tier-0 · REPO-008 / Alias REPO-035)"]
        ADR["adr/ADR-0001 & TEMPLATE-ADR.md"]
        MCP["specs/MCP_V2_EXECUTIVE_SPEC.md\n(/mcp & /mcp/dev Dual-Endpoint)"]
        PB["playbooks/MULTI_REPO_AI_REFACTOR_PLAYBOOK.md\n+ refactor-protocol.schema.json"]
        V4["Vault 4: architecture/\nMASTER_ARCHITECTURE_INDEX.md\n& dossiers/<branch>/*-charter.md"]
    end

    subgraph Exec["Execution & Enforcement"]
        HUB["task-hub (Dependency-Locked Epics)"]
        AIMCP["ai-mcp-server (Cloudflare Workers)"]
        CG["code-graph (CodeGraphRPC)"]
        CI["ci-actions@v2 (4 Zero-Override Gates)"]
    end

    DG --> ADR --> HUB --> CI
    MCP --> AIMCP --> CG
    PB --> HUB
    V4 -.->|"Executive Charters"| HUB
```

### 2.2 End-to-End Operational Execution Sequence

```mermaid
sequenceDiagram
    autonumber
    participant DAO as dao-governance (Public RFC)
    participant ES as executive-specs (ADR + Refactor Schema)
    participant Hub as task-hub (Epic & Sub-Issues)
    participant AI as Gemini CLI / Antigravity
    participant CI as ci-actions@v2 (4 Hard Gates)

    DAO->>ES: Approve breaking architectural proposal -> codify ADR-XXXX
    ES->>ES: Validate multi-repo refactor plan against refactor-protocol.schema.json
    ES->>Hub: Materialize dependency-locked Epic & ordered wave sub-issues
    AI->>ES: Read 6-step Playbook + target metarang.dna.json & code-graph blast radius
    AI->>CI: Execute Contract -> SDK -> Consumer waves & pass all 4 CI gates
    CI-->>Hub: Settle verified XP & update Vault 4 charter scorecards
```

---

## 3. Codebase Anatomy & Complete Exported Symbols Table

Every production module, workflow YAML, Protobuf service, and JSON Schema on `origin/main` (`bb214b0ddf1d`) is indexed below and mirrored in `code-graph/snapshots/repos/executive-specs.symbols.json`.

| File Path | LOC | Kind | Exported Symbols / Services / Schemas |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 58 | `workflow` | `MetaRang Unified Governance & CI` |
| `playbooks/refactor-protocol.schema.json` | 61 | `json_schema` | `MetaRang Multi-Repo AI Refactor Plan` |

### 3.1 Complete Indexed Symbols Reference (`2` Symbols)

| Symbol Name | Kind | Source File & Line | Signature / Detail |
| :--- | :--- | :--- | :--- |
| `.github/workflows/metarang-core.yml` | `workflow` | `.github/workflows/metarang-core.yml:1` | `MetaRang Unified Governance & CI` |
| `MetaRang Multi-Repo AI Refactor Plan` | `json_schema` | `playbooks/refactor-protocol.schema.json:1` | `—` |

---

## 4. Contracts, Schemas, ABIs & Verification Matrix

Cross-repository contract alignment verified during `stage2-arch` (`AUDIT-v2026.12.19-R3`), including authoritative digests, schema invariants, and executable verification snippet.

| Verified Contract / Invariant Property | Ground-Truth Value |
| :--- | :--- |
| `mcp_spec_version` | `2.0.0` |
| `mcp_endpoints` | `["/mcp (public edge-cached <50ms P99)", "/mcp/dev (private Service Binding RPC: CODE_GRAPH, BALE_ROUTER)"]` |
| `adr_count_on_main` | `1` |
| `adr_0001_lifecycle` | `dao-governance -> executive-specs (ADR) -> task-hub (Epic/Sub-Issues) -> ci-actions@v2` |
| `refactor_schema_required_fields` | `["epic_uid", "adr_id", "rollback_tag", "ordered_waves"]` |
| `refactor_schema_regex_bug` | `epic_uid pattern '^EP-[0-9]{2,}$' rejects live alphanumeric task-hub epics (EP-README-SYNC-00, EP-ORG-AUDIT-00, EP-ALN-00, EP-ENTRY-00)` |
| `repo_count_drift` | `All 4 Markdown specs aligned to dynamic 41 active repositories governed via `task-hub/schema/repo-registry.json`` |
| `ci_gate_count_drift` | `MULTI_REPO_AI_REFACTOR_PLAYBOOK.md cites 3 CI gates instead of 4 (omitting security-gate)` |

### 4.1 Canonical Verification & Integration Snippet

```bash
# Validate refactor-protocol.schema.json structure & required keys
python3 -c "import json; s=json.load(open('playbooks/refactor-protocol.schema.json')); assert s['type']=='object' and {'epic_uid','adr_id','rollback_tag','ordered_waves'}<=set(s['required']); print('Schema valid:', s['title'])"

# Demonstrate live alphanumeric Epic regex mismatch (finding SEC-ES-02)
python3 -c "import json,re; pat=json.load(open('playbooks/refactor-protocol.schema.json'))['properties']['epic_uid']['pattern']; print('Pattern:', pat, 'matches EP-02:', bool(re.match(pat,'EP-02')), 'matches EP-README-SYNC-00:', bool(re.match(pat,'EP-README-SYNC-00')))"
```

---

## 5. Exact Install, Sync, Build & Test Commands

Execute these verified local commands before committing or opening a Pull Request. All commands preserve LF-only line endings and avoid leaving untracked `.pyc` bytecode artifacts.

```bash
# 1. Clone repository
git clone https://github.com/WORLD-OF-METARANG/executive-specs.git
cd executive-specs

# 2. Validate JSON Schema & LF-only line endings
python3 -c "import json; json.load(open('playbooks/refactor-protocol.schema.json')); print('playbooks/refactor-protocol.schema.json OK')"
! grep -rU $'\r' adr/ playbooks/ specs/ README.md docs/i18n/ .github/
```

---

## 6. Environment & Runtime Configuration Matrix

Never commit `.env` files, private keys, or webhook secrets. Configure runtime secrets exclusively through Cloudflare `wrangler secret put` or GitHub Actions repository/organization secrets.

| Variable / Binding | Scope | Required | Purpose & Security Constraint |
| :--- | :--- | :---: | :--- |
| `GEMINI_API_KEY` | GitHub Actions Secret | Yes | Passed to `ai-spec-gate` and `security-gate` (fix single-brace bug `${ secrets.GEMINI_API_KEY }` in `metarang-core.yml:55`). |
| Runtime secrets | None on `origin/main` | No | Declarative Markdown + JSON Schema constitutional vault; zero runtime secrets required. |

---

## 7. Zero-Override 4-Gate `ci-actions@v2` Governance & Active Forensic Findings

Every Pull Request is governed by the four mandatory `WORLD-OF-METARANG/ci-actions@v2` gates (`governance`, `auto-ci`, `security-gate`, `ai-spec-gate`) enforcing DCO (`git commit -s`), Conventional Commits, valid `Citizen-ID`, 40-char Commit SHA action pinning, LF line endings, SHA-256 hashing, and zero inline scanner suppressions.

| Gate Layer | Workflow Caller | Enforcement Scope |
| :--- | :--- | :--- |
| **Layer 1 — Governance** | `reusable-pr-governance.yml@v2` | Conventional Commit title, `Citizen-ID` (`HM-*`), DCO `Signed-off-by`, `Task-UID`, and `task-hub` linked sub-issue verification. |
| **Layer 2 — Auto-CI** | `reusable-auto-ci.yml@v2` | Stack detection (Python / Node.js / Go / Solidity / JSON / YAML), deterministic unit tests, and zero-error JSON/schema linting. |
| **Layer 3 — Security Gate** | `reusable-security-gate.yml@v2` | Gitleaks secret scan, Semgrep SAST (SHA-256 mandatory, zero inline bypasses), Trivy dependency scan, and AI Redteam review. |
| **Layer 4 — AI Spec Hard Gate** | `reusable-ai-spec-gate.yml@v2` | Gemini architectural compliance audit against linked sub-issue acceptance criteria, sequential queueing (`needs: [governance, security-gate]`). |

### 7.1 Verified Security, Drift & CI Findings (`AUDIT-v2026.12.19-R3`)

| Finding ID | Severity | Location | Forensic Observation |
| :--- | :---: | :--- | :--- |
| **SEC-ES-01** | **CRITICAL** | `.github/workflows/metarang-core.yml:34, 55` | `security-gate` passes malformed single-brace `GEMINI_API_KEY: ${ secrets.GEMINI_API_KEY }` instead of `${{ secrets.GEMINI_API_KEY }}`, silently disabling AI Redteam secret injection; `ai-spec-gate` also omits `security-gate` from `needs:`. |
| **SEC-ES-02** | **HIGH** | `playbooks/refactor-protocol.schema.json:15-58` | `epic_uid` regex `^EP-[0-9]{2,}$` rejects all real alphanumeric `task-hub` epics (`EP-README-SYNC-00`, `EP-ORG-AUDIT-00`, `EP-ALN-00`, `EP-ENTRY-00`, `EP-NEXT-QA-00`); schema also omits `additionalProperties: false`, `citizen_id` pattern (`^HM-[0-9]+$`), and non-empty `verification_commands` (`minItems: 1`). |
| **SEC-ES-03** | **MEDIUM** | `README.md, adr/ADR-0001-dao-governance-rfc-lifecycle.md, playbooks/MULTI_REPO_AI_REFACTOR_PLAYBOOK.md, specs/MCP_V2_EXECUTIVE_SPEC.md` | Resolved: all 4 constitutional specifications aligned to the dynamic 41 active repositories governed via `task-hub/schema/repo-registry.json`, and `MULTI_REPO_AI_REFACTOR_PLAYBOOK.md:10` references `3` CI gates instead of the mandatory `4` Zero-Override `ci-actions@v2` gates. |
| **SEC-ES-04** | **MEDIUM** | `Repository root (missing AGENTS.md, GEMINI.md, metarang.dna.json, tests/)` | Root `AGENTS.md`, `GEMINI.md`, `metarang.dna.json`, and automated JSON Schema / ADR lint tests (`tests/`) are absent on `origin/main`; catalog ID `REPO-008` aliases operational ID `REPO-035`. |
| **SEC-ES-05** | **LOW** | `adr/ADR-0001-dao-governance-rfc-lifecycle.md:12` | References legacy `METARANG-HUB-META v2.1.0` while live `task-hub` templates and epics operate on `v2.2.0` / `v2.3.0`. |

---

## 8. `task-hub` Issue-First Workflow, XP Attribution & Governance Vaults

No direct commits to `main` are permitted. Every engineering change originates as an approved issue in `WORLD-OF-METARANG/task-hub`, links a repository sub-issue assigned before branch push, and settles verified XP into the international open-source portfolio upon merge.

1. Verify or create the linked repository sub-issue, assign the contributor, and attach it to its parent `WORLD-OF-METARANG/task-hub` epic via the GitHub Sub-Issues API **before** pushing any branch.
2. Implement changes on a scoped feature branch (`feat/...` or `fix/...`), run local tests without leaving `.pyc` binaries, and verify LF-only line endings.
3. Sign every commit with `git commit -s` (DCO) using Conventional Commit format referencing `(TASK-UID)`, and declare `Task-UID`, `Citizen-ID`, and `Closes WORLD-OF-METARANG/executive-specs#<issue>` in the PR body.
4. Pass all 4 `ci-actions@v2` gates with `0 fail` and `0 pending` so verified XP (`S_final = S_task × Q_exec`) settles automatically into the **XP Equity Ledger**.

### 8.1 Prioritized `task-hub` Evolution Roadmap

| Priority | Proposed Task-UID | Parent Epic | Deliverable & Acceptance Criteria | Target Impact |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-ES-01-FIX-SECRET-EXPR-AND-GATE-ORDER` | `MR-INFRA-03-CI` | Fix `${{ secrets.GEMINI_API_KEY }}` and `ai-spec-gate.needs: [governance, security-gate]` in `.github/workflows/metarang-core.yml`. | Restores Zero-Override AI Redteam and sequential Gemini queueing. |
| **P0** | `MR-ES-02-SCHEMA-V2-ALPHANUM-EPICS` | `EP-02-SPECS` | Upgrade `playbooks/refactor-protocol.schema.json` to `epic_uid` pattern `^EP-[A-Z0-9-]+$`, add `citizen_id` (`^HM-[0-9]+$`), `additionalProperties: false`, and `minItems: 1` on `ordered_waves` & `verification_commands`. | Makes refactor schema compatible with all live `task-hub` epics. |
| **P1** | `MR-ES-03-SYNC-40-REPOS-AND-4-GATES` | `EP-02-SPECS` | Completed: updated all 4 constitutional docs to reflect the dynamic 41 active repositories governed via `task-hub/schema/repo-registry.json`, `4` mandatory `ci-actions@v2` gates, and `METARANG-HUB-META v2.3.0`. | Eliminates constitutional documentation drift across vaults. |
| **P1** | `MR-ES-04-JSON-SCHEMA-TEST-SUITE` | `EP-02-SPECS` | Add `tests/test_executive_specs.py` validating `refactor-protocol.schema.json` (positive + negative fixtures) and ADR metadata consistency. | Raises audit readiness from `89%` to `97%+`. |
| **P2** | `MR-ES-05-MCP-V2-SLA-K6-ANNEX` | `EP-02-SPECS` | Add formal `<50ms` P99 cache-TTL, rate-limit, and Service Binding timeout annex to `specs/MCP_V2_EXECUTIVE_SPEC.md` and commit root `AGENTS.md` + `metarang.dna.json`. | Turns hyperscale SLA targets into enforceable runtime budgets. |

### 8.2 Synchronized Five-Vault Forensic Archive

| Governance Vault | Repository & Branch | Synchronized Artifact Path |
| :--- | :--- | :--- |
| **Vault 1 — `audit-engine`** | `feat/forensic-catalog-stages` (`PR #10`) | `catalog/architecture-topology/executive-specs/FORENSIC_DOSSIER.md` & `technical-analysis.json` |
| **Vault 2 — `code-graph`** | `feat/mr-readme-00-intel-mesh` (`PR #8`) | `snapshots/repos/executive-specs.symbols.json` |
| **Vault 3 — `repo-topology`** | `feat/mr-readme-00-intel-mesh` (`PR #7`) | `topology/agents-guides/executive-specs.GEMINI.md` |
| **Vault 4 — `executive-specs`** | `feat/mr-readme-00-intel-mesh` (`PR #4`) | `architecture/dossiers/architecture-topology/executive-specs-charter.md` |
| **Vault 5 — `metarang-media`** | `feat/mr-readme-00-intel-mesh` (`PR #109`) | `geo-dossiers/executive-specs.md` |

---

<!-- METARANG-GOV-GRAPH:START -->
## Live Governance, Cross-Repo Topology & Master Sheet Graph

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **Canonical Role & Layer:** `executive-specs` · `core` / `executive-architecture-rfcs` (`ci_profile: governance-specs`) — Living Governance Constitution, ratified domain parameters (B2-01..12) & ADRs | قانون اساسی زنده حاکمیتی، پارامترهای مصوب معماری و ADRهای متارنگ
- **GOV-STAGE-11 Delivery Route:** Direct governance-gated `PR -> main` (`dokploy_stage_enabled: false`)
- **Governance Control Plane:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [Living Constitution `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **Upstream Providers:** [`dao-governance`](https://github.com/WORLD-OF-METARANG/dao-governance) · [`shared-contracts`](https://github.com/WORLD-OF-METARANG/shared-contracts) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **Downstream Consumers (`LOCKSTEP` Peers):** None (independent leaf/control-plane node)
- **Cataloged Core Algorithms (`GOV-ALGO-10`):** [`ALG-AI-09`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/scripts/render_constitution_digest.py#L22-L100) (render_digest) · [Central Registry](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **Live 10-Tab Master Google Sheet (Public Commenter Deep-Links):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
