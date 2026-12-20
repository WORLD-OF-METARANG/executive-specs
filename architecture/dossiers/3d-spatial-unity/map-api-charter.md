# Executive Architectural Charter — `WORLD-OF-METARANG/map-api` (`REPO-026`)

> **Governance Authority:** `WORLD-OF-METARANG/executive-specs` · **Audit Baseline:** `AUDIT-v2026.12.19-R3` (`stage7b-gis`)  
> **Baseline Commit SHA:** `108f670422c3023347e1a740f1a659674b07b696` · **Criticality Tier:** `Tier-2-Core-Domain` · **Readiness:** `83%`

---

## 1. Executive Mandate & Architectural Boundaries

`WORLD-OF-METARANG/map-api` (`REPO-026`, `map-api (Meli MAP Backend)`, `AGPL-3.0-only`) — Vector tile (`.mvt`) and font glyph (`.pbf`) HTTP caching gateway (`api-map.metarang.com`) serving `map-web`, `app-reactjs`, and `web-nextjs` across World of MetaRang. Implemented as a `200`-LOC Node.js 22 Express service (`index.js`) backed by a 2-table MySQL `8.4` `LONGBLOB` cache (`schema.sql`: `tiles`, `fonts`). Critically, despite `.github/readme.md` describing an aspirational 100% local Go/PostGIS/PMTiles zoom-20 architecture, the deployed runtime performs pull-through fetches against external CartoCDN endpoints (`tiles-a.basemaps.cartocdn.com` & `tiles.basemaps.cartocdn.com`) on cache miss, failing offline sovereignty during international internet disruptions.

- **Science Branch:** `3d-spatial-unity`
- **Execution Plane:** `Backend-Go-Laravel` (`container-cluster-horizontal`)
- **Verified Footprint:** `18` tracked files, `6` non-test source/config modules (`344` LOC), `12` indexed symbols, `0` test files.
- **Offline-Sovereignty Posture:** `CRITICAL_FAILURE (HARD_EXTERNAL_CDN_ON_CACHE_MISS)`
- **Atomic-Lock Peers:** `map-web`, `geo-maps`, `app-reactjs`, `web-nextjs`, `shared-contracts`, `ci-actions`

## 2. SLA & Audit Readiness Scorecard (`AUDIT-v2026.12.19-R3`)

| Pillar | Current Baseline | Executive Target | Status |
| :--- | :--- | :--- | :---: |
| **Composite Audit Readiness** | `83%` | `>= 95%` | REMEDIATION_QUEUED |
| **Offline-Sovereignty GIS Readiness** | `CRITICAL_FAILURE (HARD_EXTERNAL_CDN_ON_CACHE_MISS)` | `100%` Local PMTiles/MBTiles (`z0..z20`) + RFC 7946 | ACTION_REQUIRED |
| **Zero-Override CI Queueing** | `ai-spec-gate.needs: [governance]` | `[governance, security-gate]` | ACTION_REQUIRED |
| **Automated Test Coverage** | 0 automated unit/integration tests (`0` test files, no `test`/`lint` scripts in `package.json`); `npm ci --omit=dev` installs `96` lockfile packages cleanly and `node --check index.js` exits `0`; `package.json` and `vercel.json` pass `python3 -m json.tool`. | Automated CI Gate (`0 fail`) | ACTION_REQUIRED |

## 3. Non-Negotiable Architectural & Security Findings

- **`SEC-MA-01` (CRITICAL) — `index.js:67-78, 84-122, 154-195; .github/readme.md:1-130`** *(Commit `00cdb48 | 2026-10-28 | parsa | refactor: optimize backend and strengthen security (#9); fbce50e | 2026-11-16 | Hossein Ghadiri`)*: `downloadTile()` (`index.js:67-78`) and `downloadFontData()` (`index.js:154-169`) fetch uncached MVT vector tiles and PBF glyphs from external `tiles-a.basemaps.cartocdn.com` / `tiles.basemaps.cartocdn.com`. During international internet outages or CDN blocks, every cache miss returns HTTP `500` across `map-web`, `app-reactjs`, and `web-nextjs`. Meanwhile `.github/readme.md` documents a non-existent 100% offline Go/PostGIS/PMTiles zoom-20 architecture (`cmd/`, `internal/`, `data/tiles/`, `/api/v1/geocode/*`).
- **`SEC-MA-02` (HIGH) — `index.js:70-122, 171-195`** *(Commit `00cdb48 | 2026-10-28 | parsa | refactor: optimize backend and strengthen security (#9)`)*: `GET /tiles/:zoom/:x/:y` (`index.js:84-99`) checks only `/^\d+$/` and `Number.isSafeInteger`, never bounding `0 <= zoom <= 20` or `0 <= x,y < 2^zoom`; `downloadTile()` (`index.js:72-76`) calls `axios()` with NO `timeout` and NO `maxRedirects: 0` (unlike `downloadFontData()` at lines 164-165); there is zero rate limiting (`express-rate-limit` absent) and no storage quota/eviction on MySQL `LONGBLOB` tables, allowing unauthenticated attackers to exhaust upstream quotas and fill the MySQL disk.
- **`SEC-MA-03` (HIGH) — `index.js:11-65, 80-82; .env.example:3`** *(Commit `00cdb48 | 2026-10-28 | parsa & eeda109 | 2026-11-16 | parsa | fix: cors (#23)`)*: `handleDisconnect()` (`index.js:27-51`) opens a single `mysql.createConnection()` instead of `mysql.createPool()`, serializing all concurrent spatial tile queries across 3 frontend apps and risking dropped queries during reconnect; `GET /health` (`index.js:80-82`) never pings MySQL; `.env.example:3` contains a broken bare origin `5175` and insecure `http://` production origins (`http://map.metarang.com`, `http://world.metarang.com`); Express omits `helmet`, `X-Powered-By` removal, `Cache-Control`, `ETag`, and `Content-Encoding`.
- **`SEC-MA-04` (MEDIUM) — `package.json:1-14; Dockerfile:1-14; vercel.json:1-16; .github/workflows/metarang-core.yml:32-46`** *(Commit `66e7a23 | 2026-11-17 | parsa; f6267ba | 2026-06-20 | root; 108f670 | 2026-12-17 | hosseinqadiri`)*: `package.json` lacks `name`, `version`, `test`, and `lint` scripts; `Dockerfile:1` uses floating `docker.arvancloud.ir/node:22-alpine` as `root` without `HEALTHCHECK`; legacy `vercel.json` is incompatible with stateful MySQL caching; no OpenAPI 3.1 contract exists in `shared-contracts`; and `.github/workflows/metarang-core.yml:34` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`.

## 4. Prioritized `task-hub` Remediation Directives

| `Task-UID` | Priority | Target Scope | Acceptance Criteria | Verification |
| :--- | :---: | :--- | :--- | :--- |
| `MR-MA-01-OFFLINE-PMTILES-Z20` | **P0** | `WORLD-OF-METARANG/map-api (atomic peers: map-web, geo-maps, shared-contracts)` | Eliminate hard CartoCDN runtime egress by introducing a 100% local PMTiles/MBTiles (`z0..z20`) + local glyph/sprite disk engine (with explicit `OFFLINE_ONLY=true` sovereign mode), publish OpenAPI 3.1 spec in `shared-contracts/openapi/map-api/openapi.yaml`, and reconcile `.github/readme.md` with actual implemented routes (`/tiles`, `/fonts`, `/api/v1/*`). | `OFFLINE_ONLY=true npm test && ! grep -q 'basemaps.cartocdn.com' index.js` |
| `MR-MA-02-POOL-RATELIMIT-HARDEN` | **P1** | `WORLD-OF-METARANG/map-api (atomic peer: ci-actions)` | Replace `mysql.createConnection` with `mysql.createPool`, enforce `0 <= zoom <= 20` and `0 <= x,y < 2^zoom`, add `express-rate-limit`, `helmet`, `Cache-Control`/`ETag`, `timeout` + `maxRedirects: 0` on upstream fetches, real DB ping on `/health`, remove invalid `5175` from `.env.example`, remove stale `vercel.json`, add Node `node:test` unit suite, and fix `metarang-core.yml` `needs: [governance, security-gate]`. | `npm ci && npm test && node --check index.js` |
