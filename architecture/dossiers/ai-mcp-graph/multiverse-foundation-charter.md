# Executive Architecture Charter — `WORLD-OF-METARANG/multiverse-foundation` (`REPO-041`)

> **Governance Tier:** `Tier-1-Mission-Critical` · **Science Branch:** `ai-mcp-graph` · **Execution Plane:** `Compiler-IoT-Mesh`
> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Readiness Score:** `96%` · **Baseline SHA:** `56ce372b908901515ae7c49c05bdf6ac7689f85f`
> **Charter Authority:** `WORLD-OF-METARANG/executive-specs` · **Parent RFC:** `IDEA-RFC-001` (`task-hub#126`) · **Central Epic:** `EP-MFL-CORE-00` (`task-hub#127`)

---

## 1. Strategic Mandate & System Boundaries
`WORLD-OF-METARANG/multiverse-foundation` (`REPO-041`, `PUBLIC`, `GNU AGPL-3.0-only`) is the constitutional `<1,000 LOC` (`849 LOC`) **MFL (Multiverse Foundation Language) Micro-Compiler**, stateless real-time presence engine (`!enter`, `!pulse`, `!shift`, `!leave` + `MFL1` CRC16 wire framing), **4-Tier Universal IoT Device Tool Synthesizer**, and **41-Repository Commonality Extractor**.

### Architectural Non-Negotiables
1. **Strict `<1,000 LOC` Core Compiler Budget:** `src/mflc/` must remain `<1,000 LOC` with zero heavy external runtime dependencies.
2. **4-Tier Device Compatibility Reach:** Every MFL world compiles cleanly across Tier 1 (zero-`malloc` C99 MCU), Tier 2 (POSIX OpenWrt offline ring-buffer gateway), Tier 3 (Wasm/TS protocol downgrade), and Tier 4 (Unity 6 C# / Quest 3 + `ai-mcp-server` MCP tool definitions).
3. **Controlled Rollout Safety:** `scripts/sync_mfl_branches.py` defaults to `--dry-run`, and `MFL_CASCADE_AUTO_SPAWN_ENABLED` remains `false` until Architect wave-0 sign-off.
4. **Zero-Override CI & 7-Language Parity:** Protected `main` enforces `ci-actions@v2` (`governance`, `auto-ci`, `security-gate`, `arbitration-gate`, `ai-spec-gate`, `post-merge-doc-sync`) and full 7-language README parity.
