# Executive Architectural Charter — `WORLD-OF-METARANG/token-psc` (`REPO-031`)

> **Governance Authority:** `WORLD-OF-METARANG/executive-specs` · **Audit Baseline:** `AUDIT-v2026.12.19-R3` (`stage8a-web3`)  
> **Baseline Commit SHA:** `60164d31087a9c49d3248d5874251ced2559107b` · **Criticality Tier:** `Tier-0-Constitutional` · **Readiness:** `83%`

---

## 1. Executive Mandate & Architectural Boundaries

`WORLD-OF-METARANG/token-psc` (`REPO-031`, `Metaverse-Rang-PSC-Governance-Coin`, `AGPL-3.0-only (root LICENSE; .sol headers declare MIT)`) — Core ERC-20 economic token suite for **World of MetaRang** (`REPO-031`, `Paradise Supply Chain` / `PSC`), implementing a fixed `200,000,000 * 1e18` cap in `PSCToken` (`ERC20`, `ERC20Burnable`, `ERC20Permit`), a Year-1 `20,000,000` PSC launch release plus `10%` annual exponential-decay emission in `PSCTreasury` (starting `INITIAL_RELEASE_DATE + 365 days`, Nov 2028, splitting `10%` developer / `40%` founders / `10%` consultant / `40%` public), a `10%` burn / `90%` treasury fee router in `SupplyChainModule`, and a `90`-day claim + `60`-day cliff + `365`-day linear vesting `MerkleAirdrop`. Forensic audit uncovered 3 HIGH defects (`DEFAULT_ADMIN_ROLE` self-revocation lockout when `timelock == msg.sender`, two-step custody exact-balance brick & pre-launch release bypass, unbounded `OPERATOR_ROLE` allowance drain surface, and `0/21` ABI overlap with `blockchain-abi/PSCToken.abi.json`).

- **Science Branch:** `blockchain-cryptography`
- **Execution Plane:** `OnChain-Web3-Arbitrum` (`arbitrum-one-smart-contract`)
- **Verified Footprint:** `22` tracked files, `4` non-test modules (`652` LOC), `30` indexed symbols, `1` test files (`10` test cases).
- **Web3 & ABI Posture:** `REQUIRES_HIGH_SECURITY_AND_ABI_REMEDIATION` (`Arbitrum One (chainId: 42161)`)
- **Atomic-Lock Peers:** `blockchain-abi`, `defi-uniswap-liquidity`, `shared-contracts`, `shared-sdk`, `ci-actions`

## 2. SLA & Audit Readiness Scorecard (`AUDIT-v2026.12.19-R3`)

| Pillar | Current Baseline | Executive Target | Status |
| :--- | :--- | :--- | :---: |
| **Composite Audit Readiness** | `83%` | `>= 95%` | REMEDIATION_QUEUED |
| **On-Chain Arbitrum One (`42161`) & ABI Parity** | `REQUIRES_HIGH_SECURITY_AND_ABI_REMEDIATION` | `100%` Compiled ABI + RFC 8785 SHA-256 Parity | ACTION_REQUIRED |
| **Zero-Override CI Queueing** | `ai-spec-gate.needs: [governance]` | `[governance, security-gate]` | ACTION_REQUIRED |
| **Automated Test & SAST Coverage** | 1 Foundry test file (`src/testPSC.t.sol`, `10` `test_*` functions, `335` LOC) is currently UNCOMPILABLE on `origin/main` because it resides in `src/` with broken `../src/contracts/*.sol` import paths and uninitialized git submodules (`lib/forge-std`, `lib/openzeppelin-contracts`); static Solidity, Trail of Bits `sharp-edges`/`insecure-defaults`, and ABI parity audits executed across all 4 production contracts (`652` LOC). | `>= 95%` Foundry/Node + Slither 0 HIGH | ACTION_REQUIRED |

## 3. Non-Negotiable Smart-Contract, `sharp-edges` & Security Findings

- **`SEC-PSC-01` (HIGH) — `src/PSCTreasury.sol:171-175; src/MerkleAirdrop.sol:86-88`** *(Commit `ef0af3af | 2026-11-17 | Parsa.Rad | Add files via upload (#10)`)*: Both `PSCTreasury.initialize()` (lines 171-175) and `MerkleAirdrop.initializeAirdrop()` (lines 86-88) call `_grantRole(DEFAULT_ADMIN_ROLE, timelock)` and immediately call `_revokeRole(DEFAULT_ADMIN_ROLE, msg.sender)`. If `timelock == msg.sender`, `DEFAULT_ADMIN_ROLE` is permanently revoked from the only administrator (irrecoverable lockout). Neither function validates `timelock.code.length > 0`, allowing an EOA to control `updateWallets()`, `rescueTokens()`, and `executeClawback()` without a real TimelockController.
- **`SEC-PSC-02` (HIGH) — `src/ParadiseSupplyChain.sol:32,39-52; src/PSCTreasury.sol:139,210-253`** *(Commit `ef0af3af | 2026-11-17 | Parsa.Rad | Add files via upload (#10)`)*: `PSCToken` mints all `200,000,000 * 1e18` PSC to deployer EOA; `setTreasury()` checks only `balance == 0` instead of `balance == TOTAL_SUPPLY`, while `PSCTreasury.initialize()` enforces strict equality `balanceOf(address(this)) != TOTAL_SUPPLY_CAP`, so any 1-wei transfer/burn or premature fee transfer bricks initialization forever. `initialize()` also omits `block.timestamp >= INITIAL_RELEASE_DATE` (allowing early release of 20M PSC before Nov 6, 2027), and `releaseAnnual()` omits `if (annualAmount == 0) revert` when `currentBalance < 10`.
- **`SEC-PSC-03` (HIGH) — `src/SupplyChainModule.sol:62-88; blockchain-abi/PSC_ABI.json.txt`** *(Commit `ef0af3af | 2026-11-17 | Parsa.Rad (#10); e46f869d | 2026-06-16 | Parsa.Rad`)*: `SupplyChainModule.processFee()` and `processFeeWithPermit()` allow `OPERATOR_ROLE` to pull any pre-approved PSC balance from `payer` (burning 10%, sending 90% to Treasury), and the `catch` fallback silently proceeds on invalid/expired permit signatures whenever allowance suffices — creating catastrophic blast radius if users grant unlimited approvals and an operator key leaks. Additionally, `blockchain-abi/dist/abis/PSCToken.abi.json` is actually a `StepVestingWallet` ABI (`0/21` overlap with `PSCToken`), and `PSCTreasury`/`SupplyChainModule`/`MerkleAirdrop` have zero ABIs.
- **`SEC-PSC-04` (MEDIUM) — `src/testPSC.t.sol:5-8; .env.example:2-7; package.json.json:1-5; .github/workflows/metarang-core.yml:34`** *(Commit `667277d5 | 2026-11-18 | Parsa.Rad (#13); 41217b67 | 2026-11-18 | theAwmin (#24); ef1a4ae1 | 2026-09-30 | Parsa.Rad; 60164d31 | 2026-12-17 | hosseinqadiri`)*: `src/testPSC.t.sol` sits in `src/` with nonexistent `../src/contracts/*.sol` imports and empty submodules (`lib/forge-std`, `lib/openzeppelin-contracts`); `.env.example` configures Ethereum Mainnet/Sepolia instead of Arbitrum One (`42161`); `package.json.json` has a double extension pointing to deleted scripts; all 4 `.sol` files have `CRLF` (`\r\n`) and `SPDX-License-Identifier: MIT` vs root `AGPL-3.0`; and `.github/workflows/metarang-core.yml:34` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`.

## 4. Prioritized `task-hub` Remediation Directives

| `Task-UID` | Priority | Target Scope | Acceptance Criteria | Verification |
| :--- | :---: | :--- | :--- | :--- |
| `MR-PSC-01-SECURITY-HARDEN` | **P0** | `WORLD-OF-METARANG/token-psc (atomic peers: blockchain-abi, defi-uniswap-liquidity)` | Guard `timelockAddress != msg.sender && timelockAddress.code.length > 0` in `PSCTreasury.initialize()` and `MerkleAirdrop.initializeAirdrop()`; enforce `balance == TOTAL_SUPPLY` in `PSCToken.setTreasury()`; enforce launch timestamp & `annualAmount > 0` in `PSCTreasury`; include `block.chainid` & `address(this)` in `MerkleAirdrop` leaf domain; restrict `SupplyChainModule` fee pulls via per-tx signed permit or user-initiated `payFee()`. | `forge test -vvv && slither src/ --fail-high` |
| `MR-PSC-02-FOUNDRY-ARB-ABI` | **P1** | `WORLD-OF-METARANG/token-psc (atomic peers: blockchain-abi, shared-contracts, ci-actions)` | Move `src/testPSC.t.sol` to `test/PSCTest.t.sol` with valid `../src/*.sol` imports, pin OpenZeppelin v5 & `forge-std`, remove broken `package.json.json`, update `.env.example` for Arbitrum One (`42161`) / Arbitrum Sepolia (`421614`), normalize CRLF to LF, export compiled ABIs for all 4 contracts to `blockchain-abi`, and update `metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). | `forge build --sizes && forge test --gas-report && ! grep -rn $'\r' src/ test/` |
