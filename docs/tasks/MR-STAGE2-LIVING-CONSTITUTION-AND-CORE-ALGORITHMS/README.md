# Task Handoff — `MR-STAGE2-LIVING-CONSTITUTION-AND-CORE-ALGORITHMS` (`WORLD-OF-METARANG/executive-specs`)

- **Task-UID:** `MR-STAGE2-LIVING-CONSTITUTION-AND-CORE-ALGORITHMS`
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)
- **Master Hub Issue:** `Refs WORLD-OF-METARANG/task-hub#141`
- **Sub-Issue:** `Closes WORLD-OF-METARANG/executive-specs#14`

## English — Architectural Deliverables
1. **Machine-Readable Living Governance Constitution (`constitution/governance-constitution.json`)**:
   - Codifies all 10 active constitutional governance laws (`GOV-ISSUE-01` through `GOV-ALGO-10`) with severity, enforcement planes, arbiters, invariants, verification hooks, and clickable GitHub references.
   - Publishes the authoritative `arbiter_rule_registry` mapping all 28 active rule codes (`TH-*`, `CI-*`, `TOPO-*`, `CG-ALGO-01`, `AUD-*`, `DOC-*`, `CONS-*`, `LOCKSTEP_READY`) enforced by `task-hub` and `ci-actions`.
   - Enforces dynamic repository discovery from `task-hub/schema/repo-registry.json` with zero hardcoded repository counts.
2. **JSON Schema & Deterministic Bilingual Digest**:
   - `constitution/governance-constitution.schema.json` (JSON Schema 2020-12).
   - `constitution/CONSTITUTION.md` rendered deterministically via `scripts/render_constitution_digest.py` with SHA-256 digest header.
3. **Autonomous Preflight Bootloader**:
   - Added to `GEMINI.md` instructing autonomous agents to invoke `metarang_preflight.py` / `metarang_get_live_governance_context` before designing or editing code.
4. **Automated Verification (`tests/test_living_constitution.py`)**:
   - Validates schema completeness, all 10 laws, all 28 arbiter rule codes, zero hardcoded repo counts, LF endings, and `CONSTITUTION.md` parity.

<div dir="rtl">

## فارسی — خلاصه تحویل مهندسی
۱. **قانون اساسی زنده و ماشینی (`constitution/governance-constitution.json`)**:
   - تدوین کامل ۱۰ قانون حاکمیتی `GOV-ISSUE-01` تا `GOV-ALGO-10` به همراه جدول قطعی ۲۸ کد داوری (`TH-*`, `CI-*`, `TOPO-*`, `CG-ALGO-01`, `AUD-*`, `DOC-*`, `CONS-*`).
   - حذف کامل اعداد ثابت مخازن و ارجاع پویا به `task-hub/schema/repo-registry.json`.
۲. **اسکیمای اعتبارسنجی و خلاصه دوزبانه**:
   - افزودن اسکیمای `constitution/governance-constitution.schema.json` و اسکریپت تولید قطعی `scripts/render_constitution_digest.py` برای همگام‌سازی `constitution/CONSTITUTION.md`.
۳. **بوت‌لودر خودکاشف پیش‌پرواز در `GEMINI.md`** و تست‌های رگرسیون در `tests/test_living_constitution.py`.

</div>

## Local Verification Commands
```bash
python3 scripts/render_constitution_digest.py --check
python3 -m unittest discover -s tests -v
```
