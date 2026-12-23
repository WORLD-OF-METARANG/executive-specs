# Task Handoff — `MR-AUTON-W2-GOV-DATA-14-AND-SECURITY-HARDENING` (`executive-specs`)

- **Task-UID:** `MR-AUTON-W2-GOV-DATA-14-AND-SECURITY-HARDENING`
- **Master Hub Issue:** `WORLD-OF-METARANG/task-hub#183`
- **Sub-Issue:** `WORLD-OF-METARANG/executive-specs#29`
- **Citizen-ID:** `HM-2000001` (`@hosseinqadiri`)

## English Summary
Ratifies Sovereign Data Law **`GOV-DATA-14`** (*Sovereign Citizen Level, Digital Asset, Valuation, Content & Central Database Evolution Governance*) and upgrades the Living Governance Constitution to **`v2.5.0`** (`14` constitutional laws, `48` distinct arbiter rule codes including `DATA-01`, `DATA-02`, `DATA-03`, and `DATA-04`, all `veto`, enforced in parity by `arbiter:ci-actions` and `arbiter:task-hub`):

| Rule | Arbiter | Scope |
| :--- | :--- | :--- |
| `DATA-01` | `arbiter:ci-actions` | Hard veto on citizen-level (`1..13`), points/XP/RGB, wallet, `PSC`/`PSD`, VOD, parcel, ERC-721/1155, Merkle snapshot, or digital-asset grants/mutations in code, migrations, seeders, CLI, or bots. |
| `DATA-02` | `arbiter:ci-actions` | Hard veto on mutating/deleting `admin-panel` valuation/pricing/treasury/pool parameters or registered editorial/platform content. |
| `DATA-03` | `arbiter:task-hub` | `HOLD: ARCHITECT_DATA_ARBITRATION_REQUIRED` (label `arbitration:architect-data-review`) on destructive or data-mutating schema/data changes until an `APPROVED` review by `hosseinqadiri` on the current `head_sha` contains `[ARCHITECT-DATA-APPROVED: HM-2000001]`; additive nullable/defaulted `ADD COLUMN` and `CREATE INDEX` allowed when `DATA-04` passes. |
| `DATA-04` | `arbiter:task-hub` | Mandatory `<!-- METARANG-DATA-IMPACT-MANIFEST -->` for SQL/migration/seeder/ORM-schema/central-ledger PRs plus Bale notification to `[مدیریت گیت](uid:1296860573)`. |

Also: reserves (does **not** ratify) `GOV-AUTONOMY-15` for Wave 3 via a new optional `reserved_laws` array (schema + digest section 4); aligns `playbooks/refactor-protocol.schema.json` `epic_uid` and wave `task_uid` to ratified parameter `B2-07` extended to canonical `MR-*` Task-UIDs (`^(EP|MR)-[A-Z0-9-]{2,}$`); re-renders `constitution/CONSTITUTION.md` with its canonical SHA-256 digest; and expands `tests/test_living_constitution.py`.

<div dir="rtl">

## خلاصه فارسی
تصویب قانون عالی حاکمیت داده **`GOV-DATA-14`** (حاکمیت مستقل بر سطوح شهروندی، دارایی‌های دیجیتال، ارزش‌گذاری، محتوا و تکامل دیتابیس مرکزی) و ارتقای قانون اساسی زنده حاکمیتی به نسخه **`v2.5.0`** (`14` قانون، `48` کد داوری یکتا شامل `DATA-01..04` با پیامد `veto` و اجرای هم‌تراز توسط `arbiter:ci-actions` و `arbiter:task-hub`). همچنین جایگاه `GOV-AUTONOMY-15` برای موج سوم صرفاً رزرو شد (بدون تصویب)، الگوی `epic_uid` و `task_uid` در `playbooks/refactor-protocol.schema.json` مطابق پارامتر مصوب `B2-07` و شناسه‌های `MR-*` اصلاح شد، `constitution/CONSTITUTION.md` با هش قطعی SHA-256 بازتولید شد و تست‌های واحد در `tests/test_living_constitution.py` گسترش یافت.

</div>

## Verification Commands
```bash
python3 scripts/render_constitution_digest.py --check
python3 -m pytest -v tests/
```
