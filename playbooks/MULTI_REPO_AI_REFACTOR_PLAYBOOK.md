# Machine-Readable Multi-Repository AI Refactoring Playbook

This playbook defines the deterministic 6-step execution protocol for AI engineering agents (`Gemini CLI` for horizontal batch operations across all active repositories governed dynamically via `task-hub/schema/repo-registry.json`; `Google Antigravity` for vertical interactive multi-file refactoring).

## Execution Sequence
1. **Baseline Lock:** Verify or create an immutable annotated Git tag (`vX.Y.Z-pre-refactor`) on every target repository before modifying core contracts.
2. **DNA & Topology Read:** Load `metarang.dna.json` from target repos and query `/mcp/dev` (`get_blast_radius` + `repo-topology/topology/edges.json`) to enumerate `atomic_lock_peers`.
3. **Contract-First Mutation:** Apply `.proto`, `OpenAPI 3.1`, or `Solidity ABI` changes in `WORLD-OF-METARANG/shared-contracts` first; run breaking-change checks.
4. **SDK Regeneration:** Update `@world-of-metarang/shared-sdk` (`viem + wagmi` Web3 bindings / Time-Tunnel SSO types) and publish a semantic version.
5. **Downstream Consumer Wave:** Refactor downstream services (`core-microservices`, `world-3d-server`, `app-reactjs`, `web-nextjs`) in dependency order defined by `task-hub/ledger/tasks-index.json`.
6. **Pre-Merge Gate Verification:** Execute `mandatory_verification_commands` from each repo's `metarang.dna.json` locally and pass all `4` Zero-Override `ci-actions@v2` hard gates plus `reusable-arbitration-gate.yml` in `metarang-core.yml` before merge.
