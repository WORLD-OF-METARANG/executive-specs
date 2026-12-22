# Task Handoff — `MR-PATH1-STEP1-KV-SHIELD-AND-GOV-STAGE11` (`executive-specs`)

- **Task-UID:** `MR-PATH1-STEP1-KV-SHIELD-AND-GOV-STAGE11`
- **Master Hub Issue:** `WORLD-OF-METARANG/task-hub#145`
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)

## English — Deliverables
- Registered constitutional law **`GOV-STAGE-11`** (*Dokploy Stage-First Runtime Bugfix Routing, Stage-Verified Promotion & Pre-Merge Auth Contract Guard*) in `constitution/governance-constitution.json` (`v2.1.0`).
- Registered arbiter rule codes **`TH-05`** (`arbiter:task-hub`), **`AUD-05`** (`arbiter:audit-engine`), and **`CI-05`** (`arbiter:ci-actions`) in `arbiter_rule_registry`.
- Updated `scripts/render_constitution_digest.py` to render dynamic law ranges and regenerated `constitution/CONSTITUTION.md` with verified SHA-256 digest.
- Updated `tests/test_living_constitution.py` to enforce all 11 constitutional laws and all 31 arbiter rule codes.

## فارسی — خلاصه تحویل
- ثبت قانون **`GOV-STAGE-11`** و کدهای داوری **`TH-05`**، **`AUD-05`** و **`CI-05`** در `constitution/governance-constitution.json` (نسخه `2.1.0`) و بازتولید خلاصه دوزبانه `constitution/CONSTITUTION.md` به همراه پوشش تست کامل.

## Verification
```bash
python3 scripts/render_constitution_digest.py --check
pytest -v tests/
```
