# Executive Architectural Charter — `WORLD-OF-METARANG/world-3d-server` (`REPO-029`)

> **Governance Authority:** `WORLD-OF-METARANG/executive-specs` · **Audit Baseline:** `AUDIT-v2026.12.19-R3` (`stage7a-spatial`)  
> **Baseline Commit SHA:** `d9c507b86296a2f5469cfc8c12427370d3596cd1` · **Criticality Tier:** `Tier-1-Mission-Critical` · **Readiness:** `95%`

---

## 1. Executive Mandate & Architectural Boundaries

`WORLD-OF-METARANG/world-3d-server` (`REPO-029`, `metaverse-grpc-server`, `AGPL-3.0-only`) — Production monorepo for the MetaRang 3D Metaverse backend, native gRPC & bidirectional gRPC-Streaming realtime engine (`metaverse.v1.AuthService`, `HealthService`, `RealtimeStreamService.Open`), WebSocket gameplay router, Dedicated Linux Game Server allocator & warm-pool manager (`gameServerControl` + single-use client tickets + service tokens), RS256 JWT + `/.well-known/jwks.json` authority, AES-256-GCM encrypted `sso-core`/microservice OAuth bridge, Envoy `1.32.2` gRPC-Web & Nginx Brotli WebGL edge configs, and a 77-module Voice V4–V8 + Directional Routing + NPC Voice Publisher (`metaverse.voice.npc.v1.VoiceNpcPublisher`) subsystem.

- **Science Branch:** `3d-spatial-unity`
- **Execution Plane:** `Spatial-Unity-GIS` (`nodejs-grpc-envoy-dedicated-gameserver`)
- **Verified Footprint:** `300` tracked files, `211` non-test modules (`53,392` LOC), `785` exported symbols, `24` test/selftest files.
- **Atomic-Lock Peers:** `world-3d-client`, `shared-contracts`, `core-microservices`, `sso-core`, `ai-npc-engine`, `ci-actions`

## 2. SLA & Audit Readiness Scorecard (`AUDIT-v2026.12.19-R3`)

| Pillar | Current Baseline | Executive Target | Status |
| :--- | :--- | :--- | :---: |
| **Composite Audit Readiness** | `95%` | `>= 95%` | PASS |
| **Cross-Repo Contract Parity** | Verified against `shared-contracts` & spatial peers | `100%` Zero-Drift | PASS (7/7 SHA-256) |
| **Zero-Override CI Queueing** | `ai-spec-gate.needs: [governance]` | `[governance, security-gate]` | ACTION_REQUIRED |
| **Automated Test Coverage** | 24 test/selftest JS scripts across voice & gameServerControl: 2/2 Voice suites (`runVoiceProtocolV1Tests.js`, `runVoiceCompleteRoadmapTests.js`) PASS (`rc=0`), while 7/7 `gameServerControl/*.selftest.js` scripts FAIL (`rc=1`) because `gameServerServiceToken.js` enforces `serviceSecret >= 64 chars` whereas selftest fixtures still pass 26-char secrets; `server/package.json` omits a `test` script entirely. | Automated CI Gate (`0 fail`) | ACTION_REQUIRED |

## 3. Non-Negotiable Architectural & Security Findings

- **`SEC-W3S-01` (HIGH) — `infrastructure/envoy/envoy.vps.yaml:24-30; infrastructure/nginx/sites-available/metaverse-server:7-13`:** The production VPS Envoy configuration whitelists four local HTTP origins (`http://localhost:3000`, `http://127.0.0.1:3000`, `http://localhost:3001`, `http://127.0.0.1:3001`) alongside `https://dev-world-3d.metarang.com`, while Nginx exposes `/completed-buildings.json` with `Access-Control-Allow-Origin "*"`.
- **`SEC-W3S-02` (HIGH) — `server/src/gameServerControl/gameServerControlConfig.js:9,98,132; server/src/gameServerControl/*.selftest.js`:** `gameServerServiceToken.js` enforces `serviceSecret >= 64 chars`, breaking all 7 committed `gameServerControl/*.selftest.js` suites (which pass 26-char secrets like `phase1_selftest_secret_123`). Furthermore, `server/package.json:7-9` defines only `"start": "nodemon src/index.js"` with no `test` script, so `ci-actions@v2` `ci-node` cannot execute either the passing voice suites or the broken control-plane selftests.
- **`SEC-W3S-03` (MEDIUM) — `server/src/integrations/microservice/microservice.config.js:24-30; infrastructure/nginx/sites-available/metaverse-server:3`:** Nginx server config targets `dev-world-3d.metarang.com` and microservice defaults point to `accounts.irpsc.com`; `server/src/http/jwks.js` exposes a single static RSA public key from disk without dual-key zero-downtime rotation.
- **`SEC-W3S-04` (HIGH) — `.github/workflows/metarang-core.yml:16-36`:** `ai-spec-gate` declares `needs: [governance]` instead of `[governance, security-gate]`, risking concurrent Gemini `429` rate-limit collisions with `security-gate/ai-redteam`, and top-level permissions grant `contents/pull-requests/issues/security-events: write` across all jobs.

## 4. Prioritized `task-hub` Remediation Directives

| `Task-UID` | Priority | Target Scope | Acceptance Criteria | Verification |
| :--- | :---: | :--- | :--- | :--- |
| `MR-W3S-01-TEST-RUNNER` | **P0** | `WORLD-OF-METARANG/world-3d-server` | Update all 7 `server/src/gameServerControl/*.selftest.js` test fixtures to >=64-char test secrets and wire `npm test` in `server/package.json` to execute both `gameServerControl` selftests and `src/voice/tests/runVoice*Tests.js` cleanly in CI. | `cd server && npm test` |
| `MR-W3S-02-EDGE-HARDEN` | **P1** | `WORLD-OF-METARANG/world-3d-server (atomic peer: world-3d-client, ci-actions)` | Remove `http://localhost:*` / `127.0.0.1:*` CORS origins from `infrastructure/envoy/envoy.vps.yaml`, restrict Nginx `/completed-buildings.json` CORS to MetaRang origins, implement multi-key JWKS rotation in `server/src/http/jwks.js`, and fix `.github/workflows/metarang-core.yml` (`needs: [governance, security-gate]`). | `! grep -q 'http://localhost' infrastructure/envoy/envoy.vps.yaml && grep -q 'needs: \[governance, security-gate\]' .github/workflows/metarang-core.yml` |
