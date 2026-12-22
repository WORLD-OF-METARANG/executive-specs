# ADR-0001: Public Decision (`dao-governance`) to `task-hub` Execution Lifecycle

- **Status:** Accepted
- **Date:** 2026-12-14
- **Bound Repositories:** `dao-governance`, `executive-specs`, `task-hub`, `ci-actions`

## Context
`WORLD-OF-METARANG` operates as a self-evolving 41-repository open-source mesh (governed dynamically via `task-hub/schema/repo-registry.json`) where architectural or tokenomic breaking changes require transparent public deliberation and deterministic execution.

## Decision
1. **Deliberation (`dao-governance`):** Breaking cross-repo proposals or core algorithm revisions (`core-algorithms`) enter via Public Decision Discussions and are evaluated by `ImpactEngineDO`.
2. **Codification (`executive-specs`):** Approved decisions are codified as immutable ADRs/RFCs in `executive-specs/adr/` with explicit `impacted_repos` and `breaking_change_contracts`.
3. **Task Materialization (`task-hub`):** Each approved ADR spawns a dependency-locked Epic and Sub-Issues (`METARANG-HUB-META` v2.1.0 with `depends_on` ordering) in `WORLD-OF-METARANG/task-hub`.
4. **Verification (`ci-actions@v2`):** Pull requests referencing those tasks are gated by `reusable-pr-governance.yml`, `reusable-auto-ci.yml`, and `reusable-ai-spec-gate.yml` before KPI rewards settle.
