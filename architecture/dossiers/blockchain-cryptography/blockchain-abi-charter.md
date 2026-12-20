# Executive Architectural Charter — `WORLD-OF-METARANG/blockchain-abi` (`REPO-036`)

> **Governance Authority:** `WORLD-OF-METARANG/executive-specs` · **Audit Baseline:** `AUDIT-v2026.12.19-R3` (`stage8a-web3`)  
> **Baseline Commit SHA:** `b0b6cb5dbc642be5fe6e8b746068f88ffb883533` · **Criticality Tier:** `Tier-1-Mission-Critical` · **Readiness:** `89%`

---

## 1. Executive Mandate & Architectural Boundaries

`WORLD-OF-METARANG/blockchain-abi` (`REPO-036`, `@world-of-metarang/blockchain-abi`, `MIT`) — Canonical Arbitrum One (`chainId: 42161`) ABI registry and deterministic SHA-256 build pipeline (`@world-of-metarang/blockchain-abi@1.1.0`, `REPO-036`) for **World of MetaRang**, normalizing `11` legacy `.abi`/`.json.txt` source artifacts into typed ESM (`dist/index.mjs`, `dist/index.d.ts`), per-contract envelopes (`dist/abis/*.abi.json`), and `dist/index.json` (`bundle_sha256 = 19082e2373813c11d122093a71fabe70abaa42b3132d20bf883d9d459b62dbd4`). Three-way forensic reconciliation against `shared-contracts`, `shared-sdk`, and live Stage-8a Solidity repositories uncovered **2 HIGH parity defects**: (1) `PSCToken.abi.json` (`PSC_ABI.json.txt`) is a legacy `StepVestingWallet` ABI (`0/21` overlap with live `token-psc/src/ParadiseSupplyChain.sol`) and `UniswapV3Liquidity.abi.json` (`LqABI.json.txt`) is a Uniswap **V2** Factory ABI (`createPair`, `getPair`, `0/7` overlap with Uniswap V3 `defi-uniswap-liquidity`), while `PSCTreasury`, `SupplyChainModule`, `MerkleAirdrop`, and `token-psd` are completely absent; (2) `11/11` ABI ASTs match `shared-contracts/abis/*.abi.json` identically yet `0/11` SHA-256 hashes match (`19082e23...` vs `cf221a91...`) due to compact JS `JSON.stringify` vs spaced Python `json.dumps` canonicalization drift, and `shared-sdk` omits 3 of 11 contracts (`CitizenLevelsPele`, `LevelAssets1155`, `LevelRewardNFTLegacy`).

- **Science Branch:** `blockchain-cryptography`
- **Execution Plane:** `OnChain-Web3-Arbitrum` (`declarative-schema-or-ci`)
- **Verified Footprint:** `38` tracked files, `3` non-test modules (`288` LOC), `21` indexed symbols, `1` test files (`2` test cases).
- **Web3 & ABI Posture:** `PIPELINE_GREEN_SEMANTIC_AND_SHA256_DRIFT` (`Arbitrum One (chainId: 42161)`)
- **Atomic-Lock Peers:** `shared-contracts`, `shared-sdk`, `token-psc`, `token-psd`, `defi-uniswap-liquidity`, `contracts-citizen-levels`, `contracts-sovereign-assets`, `ci-actions`

## 2. SLA & Audit Readiness Scorecard (`AUDIT-v2026.12.19-R3`)

| Pillar | Current Baseline | Executive Target | Status |
| :--- | :--- | :--- | :---: |
| **Composite Audit Readiness** | `89%` | `>= 95%` | REMEDIATION_QUEUED |
| **On-Chain Arbitrum One (`42161`) & ABI Parity** | `PIPELINE_GREEN_SEMANTIC_AND_SHA256_DRIFT` | `100%` Compiled ABI + RFC 8785 SHA-256 Parity | ACTION_REQUIRED |
| **Zero-Override CI Queueing** | `ai-spec-gate.needs: [governance]` | `[governance, security-gate]` | ACTION_REQUIRED |
| **Automated Test & SAST Coverage** | `npm run lint` (`[ABI-CHECK-PASS] 11/11 contracts verified, bundle_sha256=19082e2373813c11...`) and `npm test` (`2/2` `node --test` cases passing in `140ms`); 3-way reconciliation proved `11/11` AST equality vs `0/11` SHA-256 parity against `shared-contracts` (compact JS vs spaced Python JSON serialization), `8/11` export coverage in `shared-sdk`, and `0%` semantic overlap for `PSCToken` (`StepVestingWallet`) and `UniswapV3Liquidity` (`UniswapV2Factory`) against live Solidity repos. | `>= 95%` Foundry/Node + Slither 0 HIGH | ACTION_REQUIRED |

## 3. Non-Negotiable Smart-Contract, `sharp-edges` & Security Findings

- **`SEC-ABI-01` (HIGH) — `PSC_ABI.json.txt; LqABI.json.txt; dist/abis/PSCToken.abi.json; dist/abis/UniswapV3Liquidity.abi.json`** *(Commit `e46f869d | 2026-06-16 | Parsa.Rad | Add files via upload; b0b6cb5d | 2026-12-18 | Hossein Ghadiri (#13)`)*: `dist/abis/PSCToken.abi.json` (`11` functions: `beneficiary`, `release`, `stepDuration`, `totalSteps`, `vestedAmount`, etc.) is a legacy `StepVestingWallet` ABI with `0/21` overlap against live `token-psc/src/ParadiseSupplyChain.sol` (`ERC20`/`ERC20Burnable`/`ERC20Permit`/`setTreasury`). `dist/abis/UniswapV3Liquidity.abi.json` (`createPair`, `getPair`) is a Uniswap V2 Factory ABI with `0/7` overlap against Uniswap V3 `defi-uniswap-liquidity`. `PSCTreasury`, `SupplyChainModule`, `MerkleAirdrop`, and `token-psd` are completely absent from the registry, and `CitizenLevelCore`/`CitizenLevelsPele` are 1-function stubs.
- **`SEC-ABI-02` (HIGH) — `scripts/build-abi-registry.mjs:46-47,76-78; dist/index.json:6 vs shared-contracts/abis/index.json:6`** *(Commit `b0b6cb5d | 2026-12-18 | Hossein Ghadiri | feat(abi): add canonical 11-contract SHA-256 ABI build pipeline (#13)`)*: All `11/11` ABI ASTs are 100% identical between `blockchain-abi/dist/abis/*.abi.json` and `shared-contracts/abis/*.abi.json`, yet `0/11` per-contract digests match (`bundle_sha256` = `19082e2373813c11d122093a71fabe70abaa42b3132d20bf883d9d459b62dbd4` vs `cf221a919611fdd4d2733cbad59b95d46368a9d4b2a783ab40ef207900be8e66`). `build-abi-registry.mjs:46` hashes compact JS `JSON.stringify(abi)`, whereas `shared-contracts` hashed Python's default spaced `json.dumps(abi)`, breaking cross-repo cryptographic provenance verification.
- **`SEC-ABI-03` (MEDIUM) — `dist/index.json vs shared-sdk/src/contracts/abis.ts; Pele.jason.txt`** *(Commit `b0b6cb5d | 2026-12-18 | Hossein Ghadiri (#13); e46f869d | 2026-06-16 | Parsa.Rad`)*: `shared-sdk/src/contracts/abis.ts` exports only `8/11` contracts (omitting `CitizenLevelsPele`, `LevelAssets1155`, `LevelRewardNFTLegacy`); `dist/index.json` carries no Arbitrum One (`42161`) / Arbitrum Sepolia (`421614`) deployment address map; and `5` root legacy ABI files (`LevelRewardNFT_ABI.json.txt`, `LqABI.json.txt`, `PSC_ABI.json.txt`, `Pele.jason.txt`, `levelABI.json.txt`) retain `CRLF` endings and typo extensions.
- **`SEC-ABI-04` (MEDIUM) — `scripts/build-abi-registry.mjs:96-109; .github/workflows/metarang-core.yml:34`** *(Commit `b0b6cb5d | 2026-12-18 | Hossein Ghadiri (#13); 49462f5c | 2026-12-17 | hosseinqadiri`)*: `scripts/build-abi-registry.mjs:96-109` checks only `dist/index.json`'s `bundle_sha256` without verifying individual `dist/abis/*.abi.json`, `dist/index.mjs`, or `dist/index.d.ts` byte-for-byte against regenerated output; `.github/workflows/metarang-core.yml:34` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`.

## 4. Prioritized `task-hub` Remediation Directives

| `Task-UID` | Priority | Target Scope | Acceptance Criteria | Verification |
| :--- | :---: | :--- | :--- | :--- |
| `MR-ABI-01-CANONICAL-SYNC` | **P0** | `WORLD-OF-METARANG/blockchain-abi (atomic peers: shared-contracts, shared-sdk, token-psc, token-psd, defi-uniswap-liquidity)` | Replace `PSC_ABI.json.txt` (`StepVestingWallet`) and `LqABI.json.txt` (`UniswapV2Factory`) with Foundry-compiled ABIs for `PSCToken`, `PSCTreasury`, `SupplyChainModule`, `MerkleAirdrop`, `PSDToken`, and Uniswap V3 `INonfungiblePositionManager`/`IUniswapV3Factory`/`IUniswapV3Pool`; standardize compact sorted RFC 8785 JSON SHA-256 across `blockchain-abi` and `shared-contracts` (`100%` hash parity); export all contracts + typed Arbitrum `42161`/`421614` address registries to `shared-sdk`. | `npm run lint && npm test && node scripts/verify-shared-contracts-parity.mjs` |
| `MR-ABI-02-DEEP-CHECK-CI` | **P1** | `WORLD-OF-METARANG/blockchain-abi (atomic peers: ci-actions)` | Extend `build-abi-registry.mjs --check` to verify every `dist/abis/*.abi.json`, `dist/index.mjs`, and `dist/index.d.ts` byte-for-byte, normalize legacy `CRLF` files to `LF`, deprecate `Pele.jason.txt` typo alias, and fix `.github/workflows/metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). | `npm run build && npm run lint && npm test` |
