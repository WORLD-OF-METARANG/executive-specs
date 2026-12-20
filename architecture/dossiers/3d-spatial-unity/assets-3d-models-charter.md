# Executive Architectural Charter — `WORLD-OF-METARANG/assets-3d-models` (`REPO-030`)

> **Governance Authority:** `WORLD-OF-METARANG/executive-specs` · **Audit Baseline:** `AUDIT-v2026.12.19-R3` (`stage7a-spatial`)  
> **Baseline Commit SHA:** `d777125652905c296981bf145a59dcf4d2b540c7` · **Criticality Tier:** `Tier-2-Core-Domain` · **Readiness:** `91%`

---

## 1. Executive Mandate & Architectural Boundaries

`WORLD-OF-METARANG/assets-3d-models` (`REPO-030`, `Model3d-Metaverse-Rang (MR-3D-EXEC-V5.0)`, `Dual (CC BY-NC-SA 4.0 + 3DMeta-Shop Commercial)`) — Official `MR-3D-EXEC-V5.0` GitOps 3D Asset Factory & Automated Contract Validator for MetaRang & Ariana Island across 5 ownership tiers (`01-investors-assets` through `05-forked-developments`) and 12 specialized asset categories (`building`, `avatar`, `vehicle` with 10 Unity 6 subtypes, `wearable`, `urban-prop`, `interior-decor`, `foliage-nature`, `tech-gadget`, `art-sculpture`, `modular-kit`, `animation-pack`, `environment-vfx`). Implements binary GLB/glTF polygon/dimension/skeleton inspection, CIELAB `Delta-E` render palette verification, Git LFS enforcement (`<=100MB`), offline Tkinter tester GUI, catalog builder, and HMAC-SHA256 signed webhook dispatch (`X-MetaRang-Signature-256` + `X-MetaRang-Idempotency-Key`) into `WORLD-OF-METARANG/shop-3d-api`.

- **Science Branch:** `3d-spatial-unity`
- **Execution Plane:** `Spatial-Unity-GIS` (`python-glb-validator-gitops-lfs`)
- **Verified Footprint:** `41` tracked files, `9` non-test modules (`1,432` LOC), `35` exported symbols, `0` test/selftest files.
- **Atomic-Lock Peers:** `world-3d-client`, `shop-3d-api`, `shop-3d-web`, `ci-actions`

## 2. SLA & Audit Readiness Scorecard (`AUDIT-v2026.12.19-R3`)

| Pillar | Current Baseline | Executive Target | Status |
| :--- | :--- | :--- | :---: |
| **Composite Audit Readiness** | `91%` | `>= 95%` | REMEDIATION_QUEUED |
| **Cross-Repo Contract Parity** | Verified against `shared-contracts` & spatial peers | `100%` Zero-Drift | ACTION_REQUIRED |
| **Zero-Override CI Queueing** | `ai-spec-gate.needs: [governance]` | `[governance, security-gate]` | ACTION_REQUIRED |
| **Automated Test Coverage** | 0 automated pytest/unittest tests (`0` test files); all 9 Python scripts (`1,432` LOC) pass `python3 -m py_compile` with `0` syntax errors, and `analyze_3d_model.py --help` / `deploy_webhook.py --help` exit `0`. | Automated CI Gate (`0 fail`) | ACTION_REQUIRED |

## 3. Non-Negotiable Architectural & Security Findings

- **`SEC-A3D-01` (HIGH) — `schemas/category-registry.json:175-270; scripts/validators/`:** `schemas/category-registry.json` declares dedicated validator module paths (`scripts/validators/wearable.py`, `urban_prop.py`, `interior_decor.py`, `foliage_nature.py`, `tech_gadget.py`, `art_sculpture.py`, `modular_kit.py`, `animation_pack.py`, `environment_vfx.py`) that do not exist on disk; runtime silently routes them to `scripts/validators/generic.py`.
- **`SEC-A3D-02` (HIGH) — `scripts/analyze_3d_model.py:340-356`:** `inspect_textures()` whitelists `.ktx2`, `.exr`, and `.hdr` in `valid_exts`, but line 349 only decodes dimensions via Pillow for `.png/.jpg/.jpeg/.webp`. Consequently, `.ktx2` textures bypass resolution caps (`max_dim` stays `0` -> `N/A`) and 7-tier Basis Universal/UASTC/ETC1S header verification.
- **`SEC-A3D-03` (HIGH) — `scripts/deploy_webhook.py:37,65,68; scripts/apply-branch-protection.sh:4-5`:** `send_webhook()` passes `THREEDMETA_WEBHOOK_URL` directly to `urllib.request.urlopen()` without enforcing `https://` scheme or host allowlist (SSRF / `file://` scheme risk in misconfigured environments); `apply-branch-protection.sh:4-5` and `deploy_webhook.py:65` still default to legacy `iranpsc/Model3d-Metaverse-Rang`.
- **`SEC-A3D-04` (MEDIUM) — `requirements.txt:1; .github/workflows/metarang-core.yml:16-36; scripts/generate_catalog.py`:** Zero unit tests cover GLB binary parsing, Delta-E color tolerances, validator plugins, or webhook HMAC signatures; `generate_catalog.py` lacks `--help`/`argparse` guards (executing write side effects immediately on `--help`); `.github/workflows/metarang-core.yml` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]`.

## 4. Prioritized `task-hub` Remediation Directives

| `Task-UID` | Priority | Target Scope | Acceptance Criteria | Verification |
| :--- | :---: | :--- | :--- | :--- |
| `MR-A3D-01-KTX2-VALIDATOR` | **P0** | `WORLD-OF-METARANG/assets-3d-models (atomic peer: world-3d-client)` | Implement pure-Python KTX2 binary header parser (`\xABKTX 20\xBB\r\n\x1A\n`, `pixelWidth`, `pixelHeight`, `supercompressionScheme`, `vkFormat`) in `scripts/analyze_3d_model.py:340-356` to enforce 7-tier KTX2/Basis Universal resolution budgets, and reconcile `schemas/category-registry.json` `validator_module` paths with `scripts/validators/generic.py`. | `python3 -m pytest -v tests/test_ktx2_and_validators.py` |
| `MR-A3D-02-WEBHOOK-TESTS-CI` | **P1** | `WORLD-OF-METARANG/assets-3d-models (atomic peer: shop-3d-api, ci-actions)` | Enforce strict `https://` URL validation in `scripts/deploy_webhook.py`, migrate legacy `iranpsc/Model3d-Metaverse-Rang` defaults to `WORLD-OF-METARANG/assets-3d-models`, add `argparse` to `generate_catalog.py`, pin `requirements.txt`, add unit tests for all 4 validator modules + webhook HMAC signing, and fix `.github/workflows/metarang-core.yml` (`needs: [governance, security-gate]`). | `python3 -m unittest discover -s tests -v && ! grep -q 'iranpsc/Model3d-Metaverse-Rang' scripts/apply-branch-protection.sh scripts/deploy_webhook.py` |
