# Executive Architectural Charter — `WORLD-OF-METARANG/token-psd` (`REPO-032`)

> **Governance Authority:** `WORLD-OF-METARANG/executive-specs` · **Audit Baseline:** `AUDIT-v2026.12.19-R3` (`stage8a-web3`)  
> **Baseline Commit SHA:** `fcaa2d76257dcd3ef244aad5ebcc7a37c1324963` · **Criticality Tier:** `Tier-0-Constitutional` · **Readiness:** `92%`

---

## 1. Executive Mandate & Architectural Boundaries

`WORLD-OF-METARANG/token-psd` (`REPO-032`, `Metaverse-Rang-PSD-Governance-Token`, `MISSING_LICENSE_FILE (PSD.sol declares MIT; README cites MIT; org target AGPL-3.0-only)`) — Constitutional governance token repository for **World of MetaRang** (`REPO-032`, `PSD`), currently containing a single `343`-line Solidity monolith (`PSD.sol`) bundling 6 contracts (`ParadiasToken` with `200,000 * 1e18` cap, `LinearVesting`, `Treasury`, `SimpleDAO`, `MerkleAirdrop`, and `ParadiasSupplyChain` orchestrator). Deep Trail of Bits `sharp-edges` and Solidity forensics uncovered **2 CRITICAL production blockers**: (1) `ParadiasSupplyChain`'s constructor reverts 100% of deployments because `ParadiasToken` mints all `200,000` PSD to `initialOwner` while the constructor tries to approve/transfer from `address(this)`, permanently locks `20,000` PSD (`10%`) inside `SimpleDAO` (no withdraw), and traps ownership of all 4 sub-contracts inside `ParadiasSupplyChain` with zero proxy functions; (2) `SimpleDAO.vote()` allows 1-wei Sybil / flash-loan infinite vote multiplication (`balanceOf > 0` -> `forVotes++`, no `ERC20Votes` snapshot, no quorum, no-op `executeProposal()`). Additionally, `0` tests, `0` build files, `0` `LICENSE` file, and `0%` ABI registration exist.

- **Science Branch:** `blockchain-cryptography`
- **Execution Plane:** `OnChain-Web3-Arbitrum` (`arbitrum-one-smart-contract`)
- **Verified Footprint:** `4` tracked files, `1` non-test modules (`343` LOC), `24` indexed symbols, `0` test files (`0` test cases).
- **Web3 & ABI Posture:** `CRITICAL_UNDEPLOYABLE_DO_NOT_DEPLOY` (`Arbitrum One (chainId: 42161)`)
- **Atomic-Lock Peers:** `blockchain-abi`, `dao-governance`, `shared-contracts`, `shared-sdk`, `ci-actions`

## 2. SLA & Audit Readiness Scorecard (`AUDIT-v2026.12.19-R3`)

| Pillar | Current Baseline | Executive Target | Status |
| :--- | :--- | :--- | :---: |
| **Composite Audit Readiness** | `92%` | `>= 95%` | REMEDIATION_QUEUED |
| **On-Chain Arbitrum One (`42161`) & ABI Parity** | `CRITICAL_UNDEPLOYABLE_DO_NOT_DEPLOY` | `100%` Compiled ABI + RFC 8785 SHA-256 Parity | ACTION_REQUIRED |
| **Zero-Override CI Queueing** | `ai-spec-gate.needs: [governance]` | `[governance, security-gate]` | ACTION_REQUIRED |
| **Automated Test & SAST Coverage** | 0 automated test files (`0` tests, `0` Foundry/Hardhat config, `0` LICENSE file) contradicting the static `Tests-Passing` badge in legacy `README.md:6`; deep static Solidity + Trail of Bits `sharp-edges`/`insecure-defaults` audit uncovered `2` CRITICAL deployment/security blockers (`SEC-PSD-01`, `SEC-PSD-02`) and `2` HIGH findings (`SEC-PSD-03`, `SEC-PSD-04`). | `>= 95%` Foundry/Node + Slither 0 HIGH | ACTION_REQUIRED |

## 3. Non-Negotiable Smart-Contract, `sharp-edges` & Security Findings

- **`SEC-PSD-01` (CRITICAL) — `PSD.sol:280-325`** *(Commit `18da8dfd | 2026-07-25 | Parsa.Rad | Update and rename PSD.sol.txt to PSD.sol`)*: `ParadiasSupplyChain` constructor deploys `new ParadiasToken(initialOwner)` (minting all `200,000 * 1e18` PSD to `initialOwner`), then calls `token.approve(address(this), vestingAmount)`, `new LinearVesting(...)` (which calls `transferFrom(msg.sender, ...)` from `ParadiasSupplyChain` with `0` balance and `0` allowance — guaranteed revert!), and `token.transfer(...)` from `address(this)`. Furthermore, `token.transfer(address(dao), daoAmount)` permanently traps `20,000` PSD (`10%`) inside `SimpleDAO` (no withdrawal function exists), and all 4 sub-contracts assign `Ownable(msg.sender)` to `ParadiasSupplyChain`, which has zero admin proxy functions — permanently bricking `Treasury.setWhitelist`, `SimpleDAO.createProposal`, and `MerkleAirdrop.updateMerkleRoot`.
- **`SEC-PSD-02` (CRITICAL) — `PSD.sol:145-216`** *(Commit `18da8dfd | 2026-07-25 | Parsa.Rad | Update and rename PSD.sol.txt to PSD.sol`)*: `SimpleDAO.vote()` checks only `token.balanceOf(msg.sender) > 0` (line 186) and increments `p.forVotes++` / `p.againstVotes++` without `ERC20Votes` historical snapshots, token locking, or `proposalId` bounds validation. An attacker with `1 wei` of PSD can relay it across arbitrary newly created addresses in a single transaction to fabricate unlimited votes. `executeProposal()` enforces zero quorum and performs no on-chain state execution beyond `p.executed = true`.
- **`SEC-PSD-03` (HIGH) — `PSD.sol:14-29, 62, 109-136, 220-261`** *(Commit `18da8dfd | 2026-07-25 | Parsa.Rad | Update and rename PSD.sol.txt to PSD.sol`)*: `ParadiasToken` mints `100%` of `MAX_SUPPLY` in constructor yet exposes `mint()` checking `totalSupply() + amount <= MAX_SUPPLY`, allowing the single EOA `owner` to re-mint tokens whenever holders call `burn()` (`ERC20Burnable`). `LinearVesting` constructor (line 62) uses raw `transferFrom` instead of `safeTransferFrom`; `Treasury` (line 109) and `MerkleAirdrop` (line 230) lack `_token != address(0)` checks; `MerkleAirdrop` uses single-hash `keccak256(abi.encodePacked(msg.sender, amount))` without `chainid`/`address(this)` domain separation and permits instant un-timelocked `updateMerkleRoot()`.
- **`SEC-PSD-04` (HIGH) — `PSD.sol:1,18; README.md:6,182; .github/workflows/metarang-core.yml:34`** *(Commit `18da8dfd | 2026-07-25 | Parsa.Rad; 886bf5c9 | 2026-07-28 | Parsa.Rad; fcaa2d76 | 2026-12-17 | hosseinqadiri`)*: Repository contains only 4 tracked files with `0` unit tests (contradicting fake `Tests-Passing` badge in `README.md:6`), no `foundry.toml` or `package.json`, no `LICENSE` file (contradicting `README.md:182` and org `AGPL-3.0-only` standard), misspelled `'Paradias Supply Chain'` ERC-20 name, zero ABI entry in `blockchain-abi`, and `metarang-core.yml:34` setting `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`.

## 4. Prioritized `task-hub` Remediation Directives

| `Task-UID` | Priority | Target Scope | Acceptance Criteria | Verification |
| :--- | :---: | :--- | :--- | :--- |
| `MR-PSD-01-CONTRACT-REWRITE` | **P0** | `WORLD-OF-METARANG/token-psd (atomic peers: dao-governance, blockchain-abi)` | Split `PSD.sol` into modular `src/` contracts under Foundry (`foundry.toml`); fix `ParadiasSupplyChain` funding & ownership handoff to Timelock/Safe (`Ownable2Step`/`AccessControl`); remove post-burn `mint()` or implement immutable cap; replace `SimpleDAO` with `ERC20Votes` snapshot-weighted Governor integration (or remove stub); enforce `SafeERC20`, zero-address checks, and double-hashed domain-separated Merkle leaves; correct spelling to `Paradise Supply Chain` / PSD charter. | `forge build --sizes && forge test -vvv && slither src/ --fail-high` |
| `MR-PSD-02-LICENSE-ABI-CI` | **P1** | `WORLD-OF-METARANG/token-psd (atomic peers: blockchain-abi, shared-contracts, ci-actions)` | Add canonical `LICENSE` (`AGPL-3.0-only`), achieve `>= 95%` Foundry branch/fuzz test coverage, publish verified PSD ABIs into `blockchain-abi` and `shared-contracts`, and fix `.github/workflows/metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). | `forge coverage --fail-under 95 && test -s LICENSE` |
