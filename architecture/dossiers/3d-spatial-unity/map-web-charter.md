# Executive Architectural Charter — `WORLD-OF-METARANG/map-web` (`REPO-017`)

> **Governance Authority:** `WORLD-OF-METARANG/executive-specs` · **Audit Baseline:** `AUDIT-v2026.12.19-R3` (`stage7b-gis`)  
> **Baseline Commit SHA:** `5484ee3887b0a86144906ce66a37656195f9b864` · **Criticality Tier:** `Tier-2-Core-Domain` · **Readiness:** `83%`

---

## 1. Executive Mandate & Architectural Boundaries

`WORLD-OF-METARANG/map-web` (`REPO-017`, `meli-map-frontend`, `AGPL-3.0-only`) — Standalone MapLibre GL JS 6.16.0 and Three.js 0.186.1 National Map ('Meli MAP') 3D GIS frontend for World of MetaRang (`map.metarang.com`). Ships a self-hosted 93-layer Positron v8 vector style (`public/styleMap.json`), 16-layer OpenMapTiles TileJSON (`public/tile.json`, `z0..z14`), locally bundled MapLibre Web Worker (`maplibre-gl-worker.mjs`), and a custom Three.js WebGL 3D layer rendering Qazvin `.fbx` landmarks (`public/shahid.fbx`, `public/office.fbx`) at `zoom >= 16` via Mercator coordinate transforms while rewriting tile (`/tiles/{z}/{x}/{y}.mvt`) and glyph (`/fonts/{fontstack}/{range}`) URLs to `WORLD-OF-METARANG/map-api` (`https://api-map.metarang.com`).

- **Science Branch:** `3d-spatial-unity`
- **Execution Plane:** `Spatial-Unity-GIS` (`container-cluster-horizontal`)
- **Verified Footprint:** `21` tracked files, `8` non-test source/config modules (`481` LOC), `18` indexed symbols, `0` test files.
- **Offline-Sovereignty Posture:** `PARTIAL (FRONTEND_ISOLATED_UPSTREAM_DEPENDENT)`
- **Atomic-Lock Peers:** `map-api`, `geo-maps`, `app-reactjs`, `web-nextjs`, `ci-actions`

## 2. SLA & Audit Readiness Scorecard (`AUDIT-v2026.12.19-R3`)

| Pillar | Current Baseline | Executive Target | Status |
| :--- | :--- | :--- | :---: |
| **Composite Audit Readiness** | `83%` | `>= 95%` | REMEDIATION_QUEUED |
| **Offline-Sovereignty GIS Readiness** | `PARTIAL (FRONTEND_ISOLATED_UPSTREAM_DEPENDENT)` | `100%` Local PMTiles/MBTiles (`z0..z20`) + RFC 7946 | ACTION_REQUIRED |
| **Zero-Override CI Queueing** | `ai-spec-gate.needs: [governance]` | `[governance, security-gate]` | ACTION_REQUIRED |
| **Automated Test Coverage** | 0 automated unit/E2E tests (`0` test files, no `test`/`lint` scripts in `package.json`); `npm ci && npm run build` passes cleanly in `1.55s` (`15` modules transformed, `dist/assets/index-*.js` `1,070.95 kB` > `500 kB` chunk warning); `public/styleMap.json` and `public/tile.json` pass strict JSON validation; `node --check src/main.js` fails because `package.json` declares `"type": "commonjs"`. | Automated CI Gate (`0 fail`) | ACTION_REQUIRED |

## 3. Non-Negotiable Architectural & Security Findings

- **`SEC-MW-01` (HIGH) — `nginx.conf:1-16; Dockerfile:1-19; .env:1`** *(Commit `0ef13ed | 2026-10-28 | parsa | refactor: modernize national map frontend (#7)`)*: `nginx.conf:1-16` omits Content-Security-Policy, Strict-Transport-Security, X-Frame-Options, X-Content-Type-Options, Referrer-Policy, gzip/brotli compression, and immutable `Cache-Control` headers; `Dockerfile:1,13` uses floating `node:22-alpine` and `nginx:alpine` images running as `root`; `.env` (`VITE_API_BASE_URL=http://localhost:3001`) is committed on `origin/main` despite `.gitignore:3`, while `.env.example` referenced in `README.md` is missing.
- **`SEC-MW-02` (HIGH) — `src/main.js:91,117-159,184,226; public/tile.json:8,11`** *(Commit `f16a97f | 2026-10-31 | parsa | fix url map (#9) & 0ef13ed | 2026-10-28 | parsa`)*: `addModelLocations()` (`src/main.js:117-159`) creates GeoJSON source `fbx-model-locations` and binds `click`/`mouseenter`/`mouseleave` handlers to `fbx-model-location-points`, but never calls `map.addLayer()` for that layer—leaving click-to-fly markers completely dead. `public/tile.json:8` embeds invalid JSX-like HTML `&copy; <p style={color:red}>نقشه ملی </p>` in attribution and caps vector tiles at `maxzoom: 14` (forcing overzoom above z14 where FBX models load at `z >= 16`), while `src/main.js:91` locks `projection: { type: 'mercator' }` instead of 3D `globe`.
- **`SEC-MW-03` (HIGH) — `src/main.js:205-273; public/office.fbx; public/shahid.fbx`** *(Commit `f16a97f | 2026-10-31 | parsa | fix url map (#9) & 0ef13ed | 2026-10-28 | parsa`)*: `loadModels()` dynamically imports Three.js `FBXLoader` for two legacy `.fbx` files (`office.fbx` 439 KB, `shahid.fbx` 126 KB) rather than `MR-3D-EXEC-V5.0` compressed `.glb`/`.ktx2` models; `modelsLoading = true` (`src/main.js:230`) is never reset when individual `loader.load()` callbacks fail asynchronously (`src/main.js:266`), blocking retry; and `onRemove()` (`src/main.js:205-222`) disposes geometries/materials but leaks embedded GPU textures (`material.map`, `normalMap`, etc.).
- **`SEC-MW-04` (MEDIUM) — `package.json:5-10; .github/workflows/metarang-core.yml:32-46`** *(Commit `0ef13ed | 2026-10-28 | parsa & 5484ee3 | 2026-12-17 | hosseinqadiri`)*: `package.json` omits `test`, `lint`, and `typecheck` scripts (drifting from `map-web.dna.json`), sets `"type": "commonjs"` even though `src/main.js` uses ESM `import`, emits a `1,070.95 kB` main bundle (`>500 kB` Vite threshold), and `.github/workflows/metarang-core.yml:34` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`.

## 4. Prioritized `task-hub` Remediation Directives

| `Task-UID` | Priority | Target Scope | Acceptance Criteria | Verification |
| :--- | :---: | :--- | :--- | :--- |
| `MR-MW-01-SOVEREIGN-GLOBE-Z20` | **P0** | `WORLD-OF-METARANG/map-web (atomic peers: map-api, geo-maps)` | Fix dead `fbx-model-location-points` circle/symbol layer in `src/main.js:117-159`, sanitize `public/tile.json:8` attribution HTML, enable MapLibre 3D `globe` projection toggle and `z0..z20` PMTiles/MVT tile consumption from offline `map-api` v2, migrate legacy `.fbx` models to `GLTFLoader` + KTX2/Draco (`MR-3D-EXEC-V5.0`), and release GPU textures + `modelsLoading` on error. | `npm ci && npm run build && npm test` |
| `MR-MW-02-NGINX-SEC-CI` | **P1** | `WORLD-OF-METARANG/map-web (atomic peer: ci-actions)` | Remove tracked `.env` from Git index and add `.env.example`, harden `nginx.conf` with strict CSP/HSTS/XFO/nosniff/gzip/Cache-Control, pin digest-locked non-root Docker images (`nginxinc/nginx-unprivileged`), switch `package.json` to `"type": "module"` with Vitest + ESLint, and update `.github/workflows/metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). | `git ls-files --error-unmatch .env 2>/dev/null && exit 1 || true; npm ci && npm run lint && npm test && npm run build` |
