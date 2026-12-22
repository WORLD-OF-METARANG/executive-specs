# Task Handoff — `MR-PATH1-STEP3-ZERO-HARDCODE-10TAB-SHEETS-AND-ABOUT-SCHEMA`

- **Task-UID:** `MR-PATH1-STEP3-ZERO-HARDCODE-10TAB-SHEETS-AND-ABOUT-SCHEMA`
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)
- **Master Hub Issue:** `WORLD-OF-METARANG/task-hub#152`
- **Sub-Issue:** `WORLD-OF-METARANG/executive-specs#19`

## English Summary
1. Persisted Chief Architect's 12 ratified Bucket-2 domain parameters (`B2-01..B2-12`) in `constitution/ratified-domain-parameters.json` validated by `constitution/ratified-domain-parameters.schema.json`.
2. Upgraded `constitution/governance-constitution.json` to **`v2.3.0`** and re-rendered `constitution/CONSTITUTION.md`:
   - Added `executive-specs/constitution/ratified-domain-parameters.json` to `preflight_contract.required_sources`.
   - Registered 4 modular anti-hardcode arbiter rule codes under `GOV-MODULAR-07` (`arbiter:audit-engine`):
     - **`AE-MOD-01`**: `<= 140 LOC` per `.gs` module; `<= 300 LOC` for newly added operational scripts unless decomposed.
     - **`AE-HC-02`**: Veto hardcoded org repository counts (`40`/`41`), static repo-slug arrays, or hardcoded sheet column maps outside `schema/`.
     - **`AE-ISO-03`**: Single-responsibility blast-radius isolation across modular automation scripts.
     - **`AE-SIM-04`**: Mandatory Node `vm` `SpreadsheetApp` simulator pass on `.gs` or sheet-contract edits.
3. Expanded `tests/test_living_constitution.py` to assert `v2.3.0`, all 4 `AE-*` rule codes, and complete `B2-01..B2-12` ratification parity.

## خلاصه فارسی
<div dir="rtl">

۱. هر ۱۲ پارامتر مصوب معمار ارشد (`B2-01` تا `B2-12`) در فایل ماشین‌خوان `constitution/ratified-domain-parameters.json` همراه با اسکیمای `constitution/ratified-domain-parameters.schema.json` ثبت شد.
۲. قانون اساسی زنده (`constitution/governance-constitution.json`) به نسخه **`v2.3.0`** ارتقا یافت و خلاصه `constitution/CONSTITUTION.md` بازتولید شد؛ چهار کد داوری جدید `AE-MOD-01`، `AE-HC-02`، `AE-ISO-03` و `AE-SIM-04` ذیل قانون `GOV-MODULAR-07` ثبت شدند.
۳. تست‌های خودکار `tests/test_living_constitution.py` جهت راستی‌آزمایی `v2.3.0`، کدهای `AE-*` و پارامترهای `B2-01..B2-12` توسعه یافتند.

</div>

## Local Verification
```bash
python3 scripts/render_constitution_digest.py --check
python3 -B -m unittest discover -s tests -v
```
