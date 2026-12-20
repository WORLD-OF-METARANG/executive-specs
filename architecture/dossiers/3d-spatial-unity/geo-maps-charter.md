# Executive Architectural Charter — `WORLD-OF-METARANG/geo-maps` (`REPO-027`)

> **Governance Authority:** `WORLD-OF-METARANG/executive-specs` · **Audit Baseline:** `AUDIT-v2026.12.19-R3` (`stage7b-gis`)  
> **Baseline Commit SHA:** `45114abc79b801ee7a3ccc1b6b4adaaf7e85c334` · **Criticality Tier:** `Tier-2-Core-Domain` · **Readiness:** `86%`

---

## 1. Executive Mandate & Architectural Boundaries

`WORLD-OF-METARANG/geo-maps` (`REPO-027`, `Metaverse-Rang-Geographical-Maps`, `AGPL-3.0-only`) — Official open-source offline-sovereign geospatial polygon archive for World of MetaRang (`REPO-027`), housing `356` tracked files including `176` `.geojson` feature collections (`6.21 MB`, `9,386` `MultiPolygon` features across 10 standardized parcel attributes: `id`, `owner`, `karbari`, `Region`, `stability`, `rgb`, `density`, `date`, `area`, `address`) and `176` paired QGIS `3.26.0` `.qmd` metadata sidecars for Ariana Island (`Airport`, `Park`, `Tejari`, `ArianaTower F1..F40`, `OneTower F0..F51`, `ZeroTower F1..F12`, `MiddleTower F1..F7`). Forensic scan revealed critical CRS non-conformance (`174/176` files in projected `EPSG:32640` UTM 40N meters vs. `2/176` in RFC 7946 `CRS84`), `124` exact SHA-256 duplicate files between root directories and `Earh/AryanaIsland/`, and `1` non-UTF-8 `.qmd` XML failure (`TowerOne_F0.qmd`).

- **Science Branch:** `3d-spatial-unity`
- **Execution Plane:** `Spatial-Unity-GIS` (`declarative-schema-or-ci`)
- **Verified Footprint:** `356` tracked files, `1` non-test source/config modules (`60` LOC), `16` indexed symbols, `0` test files.
- **Offline-Sovereignty Posture:** `SOVEREIGN_RAW_DATA_REQUIRES_CRS_NORMALIZATION`
- **Atomic-Lock Peers:** `map-web`, `map-api`, `core-microservices`, `world-3d-client`, `ci-actions`

## 2. SLA & Audit Readiness Scorecard (`AUDIT-v2026.12.19-R3`)

| Pillar | Current Baseline | Executive Target | Status |
| :--- | :--- | :--- | :---: |
| **Composite Audit Readiness** | `86%` | `>= 95%` | REMEDIATION_QUEUED |
| **Offline-Sovereignty GIS Readiness** | `SOVEREIGN_RAW_DATA_REQUIRES_CRS_NORMALIZATION` | `100%` Local PMTiles/MBTiles (`z0..z20`) + RFC 7946 | ACTION_REQUIRED |
| **Zero-Override CI Queueing** | `ai-spec-gate.needs: [governance]` | `[governance, security-gate]` | ACTION_REQUIRED |
| **Automated Test Coverage** | 0 automated GIS/CI validation scripts (`0` test files); forensic Python scan verified `176/176` `.geojson` files parse as valid JSON (`9,386` `MultiPolygon` features, `0` empty collections, `0` missing `.qmd` pairs), while detecting `174/176` projected `EPSG:32640` RFC 7946 CRS violations, `124` byte-identical SHA-256 duplicates, and `1/176` invalid non-UTF-8 `.qmd` XML (`Earh/AryanaIsland/OneTower/TowerOne_F0.qmd:23`). | Automated CI Gate (`0 fail`) | ACTION_REQUIRED |

## 3. Non-Negotiable Architectural & Security Findings

- **`SEC-GM-01` (HIGH) — `Earh/AryanaIsland/{ArianaTower,MiddleTower,OneTower,Park,Tejari,ZeroTower}/*.geojson (174/176 files)`** *(Commit `8875a1b | 2026-11-19 | marzieh | feat: add polygon aryanaisland (#15); 299a22b | 2026-11-06 | theAwmin`)*: Only `2` files (`Earh/AryanaIsland/Airport/airport.geojson` and `airport/airport.geojson`) use WGS84 `OGC:1.3:CRS84` (`[54.228015, 25.210513, 54.240532, 25.217893]`). The remaining `174` GeoJSON files declare legacy `urn:ogc:def:crs:EPSG::32640` with meter coordinates (`[217853.42, 2791948.52, 221822.68, 2795637.51]`), violating RFC 7946 §4 and breaking direct Leaflet, MapLibre GL JS, and Tippecanoe ingestion.
- **`SEC-GM-02` (HIGH) — `Earh/AryanaIsland/ vs. {airport,aryana-tower,middle-tower,park,tejari,zero-tower}/`** *(Commit `299a22b | 2026-11-06 | theAwmin | feat: add frist files (#11); 8875a1b | 2026-11-19 | marzieh`)*: All `62` `.geojson` and `62` `.qmd` files under root `airport/`, `aryana-tower/`, `middle-tower/`, `park/`, `tejari/`, and `zero-tower/` are `100%` byte-for-byte SHA-256 duplicates of `Earh/AryanaIsland/*`, while `OneTower/` (`52` floors) exists only inside `Earh/AryanaIsland/OneTower/`. Maintaining two parallel trees causes silent parcel divergence.
- **`SEC-GM-03` (MEDIUM) — `Earh/AryanaIsland/OneTower/TowerOne_F0.qmd:23; 175/176 *.qmd files`** *(Commit `8875a1b | 2026-11-19 | marzieh | feat: add polygon aryanaisland (#15)`)*: `Earh/AryanaIsland/OneTower/TowerOne_F0.qmd` fails UTF-8 / XML parsing at line 23 col 1273 due to raw Latin-1 degree byte `0xb0` (`Between 54\xb0E and 60\xb0E`), and `175` of `176` `.qmd` sidecars contain empty `<wkt></wkt><proj4></proj4>` tags (`151/176` also have empty `<title>`).
- **`SEC-GM-04` (MEDIUM) — `.github/workflows/metarang-core.yml:32-46; README.md:6-9,86,193`** *(Commit `45114ab | 2026-12-17 | hosseinqadiri; c3e240e | 2026-12-04 | Hossein Ghadiri`)*: No Python/GDAL CI script validates RFC 7946 WGS84 coordinates, right-hand winding order, unique parcel `id`s, or UTF-8 `.qmd` XML; no Tippecanoe script compiles `.geojson` layers into `.pmtiles` for `map-api`; and `.github/workflows/metarang-core.yml:34` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`.

## 4. Prioritized `task-hub` Remediation Directives

| `Task-UID` | Priority | Target Scope | Acceptance Criteria | Verification |
| :--- | :---: | :--- | :--- | :--- |
| `MR-GM-01-RFC7946-DEDUP` | **P0** | `WORLD-OF-METARANG/geo-maps (atomic peers: map-api, map-web, core-microservices)` | Reproject all `174` `EPSG:32640` `.geojson` layers to strict RFC 7946 WGS84 (`EPSG:4326`, removing deprecated `crs` member), rename `Earh/` to `Earth/` with migration manifest, remove the `124` duplicate legacy root files, and fix non-UTF-8 `0xb0` byte in `TowerOne_F0.qmd` + populate `<wkt>` across all `.qmd` sidecars. | `python3 scripts/validate_geojson_rfc7946.py --strict-wgs84 --check-qmd-xml --forbid-duplicates` |
| `MR-GM-02-PMTILES-CI-GATE` | **P1** | `WORLD-OF-METARANG/geo-maps (atomic peers: map-api, ci-actions)` | Add automated GeoJSON/QMD validator (`scripts/validate_geojson_rfc7946.py`) and Tippecanoe `.pmtiles` (`z0..z20`) build script producing SHA-256 signed parcel tile archives for `map-api`, add `qa31`/`to11` schema templates, and fix `.github/workflows/metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). | `python3 -m unittest discover -s tests -v && python3 scripts/validate_geojson_rfc7946.py` |
