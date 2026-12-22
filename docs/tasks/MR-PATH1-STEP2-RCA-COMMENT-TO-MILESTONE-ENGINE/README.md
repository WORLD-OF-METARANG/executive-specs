# Task Handoff — `MR-PATH1-STEP2-RCA-COMMENT-TO-MILESTONE-ENGINE` (`executive-specs`)

- **Task-UID:** `MR-PATH1-STEP2-RCA-COMMENT-TO-MILESTONE-ENGINE`
- **Master Hub Issue:** `WORLD-OF-METARANG/task-hub#147`
- **Sub-Issue:** `WORLD-OF-METARANG/executive-specs#17`
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)

## English — Deliverables
- Upgraded `constitution/governance-constitution.json` to **`v2.2.0`** registering constitutional law **`GOV-RCA-12`** (*Autonomous Comment Root-Cause Analysis, Stage-First Milestone Task Synthesis & Privacy-Safe Citizen Roster Verification*).
- Registered all 5 invariants in `arbiter_rule_registry`:
  - `RCA-INV-01` (Zero-KV Budget: Git ledger + GitHub Issues/Milestones, `0` KV reads/writes)
  - `RCA-INV-02` (No Silent Archival Drop: cross-repo recurrence across `legacy:archived`/closed + open issues with `Supersedes:` linkage)
  - `RCA-INV-03` (Upstream-Before-Downstream `LOCKSTEP` + Repository Boundary Check / `IDEA-RFC` decision)
  - `RCA-INV-04` (Stage-First `GOV-STAGE-11` & Regression Gate Binding: `M1: staging + CI-05` -> `M2: Dokploy Stage + k6 AUD-05` -> `M3: main Promotion & Reporter Verification Reply`)
  - `RCA-INV-05` (Idempotent Anti-Spam & Bot-Issue Shield: skip un-pinged `[SEC-*]`/`[ARCH-*]`/`[MR-*]`, `MAX_ESCALATIONS_PER_RUN = 3`, `<!-- METARANG-RCA-ID:<sha256> -->` deduplication)
- Re-rendered `constitution/CONSTITUTION.md` (`12 laws`, `36 arbiter rules`) with canonical SHA-256 digest.
- Updated `tests/test_living_constitution.py` to enforce `v2.2.0`, `GOV-RCA-12`, and `RCA-INV-01`..`RCA-INV-05`.

## فارسی — خلاصه تحویل
- ارتقای `constitution/governance-constitution.json` به نسخه **`v2.2.0`** و ثبت قانون **`GOV-RCA-12`** به همراه هر ۵ ناورد قطعی **`RCA-INV-01`** تا **`RCA-INV-05`** در `arbiter_rule_registry`.
- بازتولید خلاصه دوزبانه `constitution/CONSTITUTION.md` با اثرانگشت SHA-256 یکتا و به‌روزرسانی آزمون‌های واحد در `tests/test_living_constitution.py`.

## Verification
```bash
python3 -B scripts/render_constitution_digest.py --check
python3 -B -m unittest discover -s tests -v
```
