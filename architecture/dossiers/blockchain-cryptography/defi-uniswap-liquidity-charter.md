# Executive Architectural Charter — `WORLD-OF-METARANG/defi-uniswap-liquidity` (`REPO-035`)

> **Governance Authority:** `WORLD-OF-METARANG/executive-specs` · **Audit Baseline:** `AUDIT-v2026.12.19-R3` (`stage8a-web3`)  
> **Baseline Commit SHA:** `5b2b79c7cc4670b5a64c820a3aba0e73e5348601` · **Criticality Tier:** `Tier-1-Mission-Critical` · **Readiness:** `83%`

---

## 1. Executive Mandate & Architectural Boundaries

`WORLD-OF-METARANG/defi-uniswap-liquidity` (`REPO-035`, `Metaverse-Rang-UNISWAP`, `AGPL-3.0-only (root LICENSE; mocks/MockPSC.sol declares MIT)`) — Atomic Uniswap V3 liquidity bootstrapping & Gnosis Safe 2-of-3 LP NFT custody automation suite for **World of MetaRang** (`REPO-035`), targeting Arbitrum One (`chainId: 42161`) and Arbitrum Sepolia (`421614`) with canonical `0.30%` fee tier (`tickSpacing: 60`, full range `[-887220, 887220]`), `4,000,000 PSC : 3.0 ETH` locked initial liquidity (`sqrtPriceX96 = 68613601432514898801242805` if `PSC < WETH` or `91484801910019865068323741258981` if `WETH < PSC`), exact BigInt Q64.96 math, `staticCall` dry-run, and single-tx `multicall([createAndInitializePoolIfNecessary, mint, refundETH])`. Forensic Trail of Bits `sharp-edges` & `insecure-defaults` audit uncovered **3 HIGH defects**: divergent stale root duplicate scripts with a 4x mispriced `1,000,000 PSC : 3.0 ETH` ratio & missing Safe check, unbounded `SLIPPAGE_BPS` (`10000` zeroes `amount0Min`/`amount1Min`, `0` silently falls back to `100`) & non-verifying Safe threshold/ERC721Receiver check + pre-init TOCTOU race, and missing `package.json`/`hardhat.config.js`.

- **Science Branch:** `blockchain-cryptography`
- **Execution Plane:** `OnChain-Web3-Arbitrum` (`arbitrum-one-defi-script`)
- **Verified Footprint:** `17` tracked files, `5` non-test modules (`966` LOC), `15` indexed symbols, `3` test files (`3` test cases).
- **Web3 & ABI Posture:** `REQUIRES_HIGH_DEFI_HARDENING_AND_DEDUP` (`Arbitrum One (chainId: 42161) / Arbitrum Sepolia (421614)`)
- **Atomic-Lock Peers:** `token-psc`, `blockchain-abi`, `shared-contracts`, `shared-sdk`, `ci-actions`

## 2. SLA & Audit Readiness Scorecard (`AUDIT-v2026.12.19-R3`)

| Pillar | Current Baseline | Executive Target | Status |
| :--- | :--- | :--- | :---: |
| **Composite Audit Readiness** | `83%` | `>= 95%` | REMEDIATION_QUEUED |
| **On-Chain Arbitrum One (`42161`) & ABI Parity** | `REQUIRES_HIGH_DEFI_HARDENING_AND_DEDUP` | `100%` Compiled ABI + RFC 8785 SHA-256 Parity | ACTION_REQUIRED |
| **Zero-Override CI Queueing** | `ai-spec-gate.needs: [governance]` | `[governance, security-gate]` | ACTION_REQUIRED |
| **Automated Test & SAST Coverage** | `python3 -m unittest discover -s tests -v` passes (`1/1 OK`, file-existence check only); all `6` JS files pass `node --check`; Hardhat fork suite (`test/testuniswap-pool.fork.test.js`, `2` Mocha cases) cannot execute in a clean clone because `package.json`, `package-lock.json`, and `hardhat.config.js` are absent (`SEC-DEFI-03`), and root `testuniswap-pool.fork.test.js` references an obsolete config schema (`SEC-DEFI-01`). | `>= 95%` Foundry/Node + Slither 0 HIGH | ACTION_REQUIRED |

## 3. Non-Negotiable Smart-Contract, `sharp-edges` & Security Findings

- **`SEC-DEFI-01` (HIGH) — `uniswap-config.js:44,52,71; deploy-uniswap-pool.js:90-105; testuniswap-pool.fork.test.js:1-167`** *(Commit `5a0c856d | 2026-11-27 | Parsa.Rad; 6dc33fbb | 2026-11-27 | Parsa.Rad; 06083827 | 2026-11-18 | Parsa.Rad`)*: Root `uniswap-config.js` retains outdated `pscMaxSupply: '20000000'` (`10x` off) and `initialPscLiquidity: '1000000'` (`4x` mispriced vs canonical `4,000,000 PSC : 3.0 ETH` in `scripts/uniswap-config.js`), silently falls back invalid `UNISWAP_V3_FEE_TIER` to `FEE_TIERS.MEDIUM` (`sharp-edges`), and root `deploy-uniswap-pool.js` omits both the `pscAddress === wethAddress` check and `getCode(safeRecipient)` Gnosis Safe contract verification. Root `testuniswap-pool.fork.test.js` crashes immediately against the current config API.
- **`SEC-DEFI-02` (HIGH) — `scripts/uniswap-config.js:49-50; scripts/deploy-uniswap-pool.js:94-104,170-182,211-215`** *(Commit `3e9ea5d3 | 2026-12-02 | Parsa.Rad; 1b87efd6 | 2026-12-02 | Parsa.Rad`)*: `SLIPPAGE_BPS` has zero `[1..500]` bounds validation (`SLIPPAGE_BPS=10000` yields `amount0Min=0, amount1Min=0`, eliminating MEV sandwich protection, while `SLIPPAGE_BPS=0` silently falls back to `100` via falsy `||`); `TX_DEADLINE_SECONDS` lacks an upper cap. On Arbitrum One (`42161`), `getCode(safeRecipient) !== '0x'` never verifies `IGnosisSafe.getThreshold() >= 2`, `getOwners().length === 3`, or ERC-721 receiver safety (any arbitrary contract passes, risking permanent LP NFT lock). Furthermore, off-chain `factory.getPool()` check (line 170) precedes broadcast (line 264), leaving a TOCTOU pool pre-initialization race unless wrapped in an atomic on-chain bootstrapper verifying `slot0.sqrtPriceX96`.
- **`SEC-DEFI-03` (HIGH) — `Repository Root (missing package.json, package-lock.json, hardhat.config.js); mocks/MockPSC.sol:1`** *(Commit `5b2b79c7 | 2026-12-19 | Hossein Ghadiri (#7); 76103c75 | 2026-12-02 | Parsa.Rad`)*: Despite `README.md` documenting `npm install` and `npx hardhat test`, the repository commits no `package.json`, `package-lock.json`, or `hardhat.config.js`. Only the 10-line `tests/test_audit_baseline.py` file-existence check executes in CI, leaving the Uniswap V3 math, slippage, and custody fork test unverified.
- **`SEC-DEFI-04` (MEDIUM) — `scripts/deploy-uniswap-pool.js:123-128,166-167,198-205; .github/workflows/metarang-core.yml:34`** *(Commit `1b87efd6 | 2026-12-02 | Parsa.Rad; 78672ac9 | 2026-12-17 | hosseinqadiri`)*: `blockchain-abi/LqABI.json.txt` exports Uniswap V2 (`createPair`/`getPair`) instead of Uniswap V3 (`INonfungiblePositionManager`, `IUniswapV3Factory`, `IUniswapV3Pool`), forcing inline ABI fragments in `deploy-uniswap-pool.js`. `.github/workflows/metarang-core.yml:34` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`.

## 4. Prioritized `task-hub` Remediation Directives

| `Task-UID` | Priority | Target Scope | Acceptance Criteria | Verification |
| :--- | :---: | :--- | :--- | :--- |
| `MR-DEFI-01-DEDUP-SAFE-SLIPPAGE` | **P0** | `WORLD-OF-METARANG/defi-uniswap-liquidity (atomic peers: token-psc, blockchain-abi)` | Delete stale root duplicates (`uniswap-config.js`, `deploy-uniswap-pool.js`, `testuniswap-pool.fork.test.js`); enforce strict `1 <= slippageBps <= 300` and `60 <= deadlineSeconds <= 1800` using nullish coalescing (`??`) with explicit NaN/range rejection; verify `IGnosisSafe.getThreshold() >= 2` and `getOwners().length >= 3` on Arbitrum One (`42161`); add on-chain atomic `slot0` price-assertion bootstrapper or strict `sqrtPriceX96` check. | `npm ci && npx hardhat test && node --test tests/config-bounds.test.mjs` |
| `MR-DEFI-02-HARDHAT-ABI-CI` | **P1** | `WORLD-OF-METARANG/defi-uniswap-liquidity (atomic peers: blockchain-abi, ci-actions)` | Add reproducible `package.json`, `package-lock.json`, and `hardhat.config.js` (Arbitrum One `42161` + Sepolia `421614` + fork), consume canonical Uniswap V3 ABIs from `@world-of-metarang/blockchain-abi` once V3 ABIs replace V2 `LqABI.json.txt`, and update `metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). | `npm ci && npx hardhat compile && npx hardhat test` |
