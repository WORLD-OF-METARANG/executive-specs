# Task Handoff — `MR-GOV-PRIV13-ARB-DEDUP-PR242` (`executive-specs`)

- **Task-UID:** `MR-GOV-PRIV13-ARB-DEDUP-PR242`
- **Master Hub Issue:** `WORLD-OF-METARANG/task-hub#180`
- **Sub-Issue:** `WORLD-OF-METARANG/executive-specs#27`
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)

## English Summary
Ratifies Supreme Privilege Anti-Escalation Law **`GOV-PRIV-13`** (*Zero Unauthorized Admin/Super-Admin Panel Access & Citizen Database Privilege Escalation*) and upgrades the Living Governance Constitution to **`v2.4.0`** (`13` constitutional laws, `44` arbiter rule codes including `PRIV-01`, `PRIV-02`, `PRIV-03`, and `PRIV-04`). Re-renders `constitution/CONSTITUTION.md` with its canonical SHA-256 digest and adds unit tests verifying all `GOV-PRIV-13` invariants and P0 Bale Cyber-Security channel (`5598386950`) escalation metadata.

<div dir="rtl">

## خلاصه فارسی
تصویب قانون عالی منع ارتقای دسترسی **`GOV-PRIV-13`** (ممنوعیت مطلق دسترسی غیرمجاز ادمین/سوپرادمین به پنل‌ها و دستکاری دیتابیس شهروندان) و ارتقای قانون اساسی زنده حاکمیتی به نسخه **`v2.4.0`** (`13` قانون، `44` کد داوری شامل `PRIV-01..04`). بازتولید `constitution/CONSTITUTION.md` با هش قطعی SHA-256 و افزودن تست‌های واحد کامل در `tests/test_living_constitution.py`.

</div>

## Verification Commands
```bash
python3 scripts/render_constitution_digest.py --check
pytest -v tests/
```
