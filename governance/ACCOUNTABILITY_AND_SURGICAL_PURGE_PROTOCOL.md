# WORLD-OF-METARANG — 6-Part Engineering Accountability, Finder Bounty & Surgical Purge Protocol

> **Document ID:** `GOV-PROTO-2026-001`  
> **Version:** `1.0.0` (Ratified Executive Governance Standard)  
> **Effective Date:** `2026-12-20`  
> **Ratified By:** `Hossein Qadiri` (`@hosseinqadiri` · `Citizen-ID: HM-2000001` · Principal Enterprise Architect & Chief Security Officer)  
> **Canonical Scope:** All 40 repositories of `WORLD-OF-METARANG`, `task-hub` XP & Resume Accountability Ledger, and `audit-engine` Forensic Incident Archive  
> **First Binding Enforcement Case:** `INC-2026-001` (`WORLD-OF-METARANG/sso-core`, `task-hub#108` / `sso-core#55`)

---

## English Specification (Authoritative Normative Standard)

### Purpose & Core Philosophy
`WORLD-OF-METARANG` operates as a transparent, hyperscale open-source engineering ecosystem (`40` repositories, `100M+` concurrent user architecture) where contributor performance directly shapes internationally verifiable open-source engineering resumes. To align security hygiene, architectural rigor, peer-review discipline, and proactive vulnerability discovery without erasing historical contributor attribution, the following **6-Part Engineering Accountability, Finder Bounty & Surgical Purge Protocol** is hereby ratified as binding executive policy.

---

### Part 1 — Severity Base Penalties (Contributor Resume Recording)
All three severity tiers (`CRITICAL`, `HIGH`, `MEDIUM`) are permanently recorded on the responsible open-source contributor's verifiable engineering resume ledger (`task-hub/ledger/accountability-log.json` and `audit-engine/incidents/incident-ledger.json`) alongside educational root-cause remediation analysis:

| Severity Tier | Base XP Penalty | Resume Ledger Visibility | Typical Qualifying Incident Classes |
| :---: | :---: | :---: | :--- |
| **`CRITICAL`** | **`-800 XP`** | Permanent (with remediation status) | Production DB/PII dumps committed to public repos, leaked private keys / OAuth secrets / live credentials, remote code execution, auth bypass |
| **`HIGH`** | **`-400 XP`** | Permanent (with remediation status) | Unauthenticated enumeration, broken RBAC/OAuth PKCE downgrade, unguarded SSRF/SQLi, critical CI/CD Zero-Override bypass |
| **`MEDIUM`** | **`-150 XP`** | Permanent (with remediation status) | Missing input/body size limits, unsafe cache of sensitive hashes, broken RFC/schema contracts, missing regression guards on sensitive paths |

---

### Part 2 — Exponential Repeat Escalation
Repeated occurrences within the **same incident category** by the same contributor trigger deterministic exponential escalation:

| Occurrence # (Same Category) | Escalation Multiplier | `CRITICAL` Effective Base | `HIGH` Effective Base | `MEDIUM` Effective Base | Governance Action |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **1st Occurrence** | **`1.0x`** | `-800 XP` | `-400 XP` | `-150 XP` | Recorded on contributor resume + educational remediation note |
| **2nd Occurrence** | **`1.5x`** | `-1,200 XP` | `-600 XP` | `-225 XP` | Mandatory pre-merge peer security checklist |
| **3rd Occurrence** | **`2.25x`** | `-1,800 XP` | `-900 XP` | `-338 XP` | Mandatory Tier-0/Security-Architect review on next 3 PRs |
| **4th+ Occurrence** | **`3.5x`** | `-2,800 XP` | `-1,400 XP` | `-525 XP` | **`3.5x` penalty + Direct-Merge Privilege Suspension** pending re-certification |

Formula:
- Occurrence `k = 1`: `multiplier = 1.0`
- Occurrence `k = 2`: `multiplier = 1.5`
- Occurrence `k = 3`: `multiplier = 2.25`
- Occurrence `k >= 4`: `multiplier = 3.5` + automatic direct-merge privilege suspension (`direct_merge_suspended = true`).

---

### Part 3 — Reviewer / Merger Shared Liability (`Preview Miss`)
Code review and merge authority carry shared engineering accountability. Whenever a qualifying incident enters a protected branch via a Pull Request approved or merged by a distinct reviewer/merger:
- The approving reviewer or executing merger incurs **`33%` of the author's base severity penalty** under the **`Preview Miss`** classification:
  - `CRITICAL` Preview Miss: `-264 XP` (`round(0.33 * -800)`)
  - `HIGH` Preview Miss: `-132 XP` (`round(0.33 * -400)`)
  - `MEDIUM` Preview Miss: `-50 XP` (`round(0.33 * -150)`)
- **Zero-Exception Executive Parity:** This rule applies equally to all maintainers, architects, and executives without exemption.
- **Self-Merged PRs:** When the author self-merges their own PR with zero external reviewers, no external reviewer shares liability; `preview_miss_reviewer` is recorded as `null` (`self_merged: true`), and the violation flags branch-protection enforcement review.

---

### Part 4 — Self-Remediation Forgiveness (`Self-Remediated`)
Engineering accountability exists to cultivate mastery and rapid ownership, not punitive paralysis. When the responsible author proactively delivers both:
1. The complete verified remediation fix (passing all 4 `ci-actions@v2` hard gates), **and**
2. A deterministic automated regression test preventing recurrence,

the author receives:
- **`75%` penalty forgiveness** (net retained penalty reduced to `25%`, e.g., `CRITICAL` `-800 XP` -> `-200 XP` net), **and**
- The verifiable **`Self-Remediated`** badge recorded directly alongside the incident entry on their open-source engineering resume.

---

### Part 5 — High-Multiplier Finder Bounty
Proactive security researchers and architectural auditors who uncover qualifying defects and file compliant `[MR-PURGE-*]` or `[MR-SEC-*]` issues receive a **`1.75x`–`2.5x` high-multiplier discovery reward** relative to the base severity magnitude, plus the **`Verified Security/Architecture Researcher`** resume badge:

| Severity Tier | Base Magnitude | Finder Bounty Multiplier | Awarded Finder Bounty XP | Resume Badge Awarded |
| :---: | :---: | :---: | :---: | :--- |
| **`CRITICAL`** | `800 XP` | **`2.5x`** | **`+2,000 XP`** | `Verified Security/Architecture Researcher` |
| **`HIGH`** | `400 XP` | **`2.5x`** | **`+1,000 XP`** | `Verified Security/Architecture Researcher` |
| **`MEDIUM`** | `150 XP` | **`2.67x` (capped in `1.75x–2.5x` band / fixed `400 XP` tier)** | **`+400 XP`** | `Verified Security/Architecture Researcher` |

*Compliance Requirement:* To qualify for Finder Bounty XP, the report MUST be filed without public disclosure of raw PII/secrets, include reproducible line/file evidence and severity classification, and follow the `[MR-PURGE-*]` or `[MR-SEC-*]` issue template in `WORLD-OF-METARANG/task-hub`.

---

### Part 6 — Surgical Purge Issue Standard (`[MR-PURGE-*]`)
Whenever sensitive blobs (database dumps, private keys, credential archives) must be excised from public Git history, `WORLD-OF-METARANG` strictly forbids destructive repository re-initialization or commit-graph erasure. Every history purge MUST follow the **Surgical Purge Standard (`[MR-PURGE-*]`)**:

1. **Preserve Commit History Graph:** Retain every commit message, author/committer history, and all legitimate tracked files (e.g., DDL schemas, migrations, source code). Excise **only** the explicitly enumerated target blob paths using `git filter-repo --invert-paths --path <target>`.
2. **Pre-Purge Forensic Attribution Capture (Mandatory Before Deletion):** Record exact byte sizes, SHA-256 digests of every target blob, introducing commit SHA(s), author/committer identity, GitHub username(s), PR number(s), approving reviewer / merger metadata, and SHA-256 baseline integrity hashes of all preserved adjacent files (such as legitimate `.sql` schema/migration files).
3. **Strict Redaction Invariant:** Never print, log, or commit raw email addresses, password hashes, PII rows, or OAuth client secrets extracted from purged blobs. Only filenames, byte sizes, SHA-256 digests, aggregate table/row counts, and Git/GitHub attribution metadata may be archived.
4. **Finder Credit & Accountability Archival:** Permanently commit the incident record in `audit-engine/incidents/incident-ledger.json` + `audit-engine/incidents/<YYYY>/<INC-ID>-<repo>.md` and `task-hub/ledger/accountability-log.json` before executing history rewrite.
5. **Explicit Executive Sign-Off (`Purge-Authorized-By`):** History rewrites require explicit recorded executive authorization (`Purge-Authorized-By: <Full Name> | @<github_login> | Citizen-ID: <HM-ID>`) posted on both the Hub Issue and target repository issue prior to force-pushing.
6. **Hardening, Protection Restoration & Rotation Checklist:** Merge a `.gitignore` + automated regression-guard test PR before rewriting history, restore exact branch protection settings immediately after the surgical push, record pre-purge and post-purge HEAD SHAs, and issue a mandatory live-server credential/token rotation checklist.

---

<div dir="rtl" lang="fa-IR">

## مشخصات رسمی فارسی — پروتکل ۶ بخشی پاسخگویی مهندسی، پاداش کاشف (Finder Bounty) و پاک‌سازی جراحی (Surgical Purge)

> **شناسه سند:** `GOV-PROTO-2026-001`  
> **تصویب و تنفیذ اجرایی:** `حسین قدیری` (`@hosseinqadiri` · `Citizen-ID: HM-2000001` · معمار ارشد سازمانی و مدیر ارشد امنیت اطلاعات)  
> **نخستین پرونده اجرایی ثبت‌شده:** `INC-2026-001` (`WORLD-OF-METARANG/sso-core` · `task-hub#108` / `sso-core#55`)

### هدف و فلسفه حاکمیتی
اکوسیستم متن‌باز `WORLD-OF-METARANG` (شامل ۴۰ مخزن در مقیاس بیش از ۱۰۰ میلیون کاربر همزمان) بر پایه شفافیت، مهندسی تراز اول و رزومه بین‌المللی قابل‌راستی‌آزمایی مشارکت‌کنندگان بنا شده است. به منظور تضمین بهداشت امنیتی، انضباط بازبینی کد (Code Review)، تشویق کشف آسیب‌پذیری و پاک‌سازی دقیق فایل‌های حساس بدون تخریب تاریخچه گیت، **پروتکل ۶ بخشی پاسخگویی مهندسی، پاداش کاشف و پاک‌سازی جراحی** به‌عنوان استاندارد رسمی و لازم‌الاجرای حاکمیتی تصویب می‌گردد:

1. **جرائم پایه بر اساس شدت خطا (Severity Base Penalties):**
   - سطح **`CRITICAL`:** **`-800 XP`**
   - سطح **`HIGH`:** **`-400 XP`**
   - سطح **`MEDIUM`:** **`-150 XP`**
   - هر سه سطح در دفتر کل رزومه متن‌باز مشارکت‌کننده (`task-hub/ledger/accountability-log.json` و `audit-engine/incidents/incident-ledger.json`) همراه با تحلیل آموزشی علت ریشه‌ای ثبت می‌شوند.

2. **تصاعد نمایی در تکرار خطا (Exponential Repeat Escalation):**
   - وقوع اول در یک دسته‌بندی: ضریب **`1.0x`**
   - وقوع دوم در همان دسته‌بندی: ضریب **`1.5x`**
   - وقوع سوم در همان دسته‌بندی: ضریب **`2.25x`**
   - وقوع چهارم و بیشتر: ضریب **`3.5x`** به همراه **تعلیق دسترسی مرج مستقیم (Direct-Merge Privilege Suspension)** تا زمان احراز مجدد صلاحیت.

3. **مسئولیت مشترک بازبین و ادغام‌کننده (`Preview Miss`):**
   - در صورتی که خطا از طریق یک Pull Request وارد شاخه اصلی شده باشد، **`33%`** از جریمه پایه نویسنده تحت برچسب **`Preview Miss`** در کارنامه بازبین تاییدکننده (Approving Reviewer) یا ادغام‌کننده (Merger) ثبت می‌شود (بدون هیچ استثنای مدیریتی یا سازمانی). در PRهای خودادغام‌شده (Self-Merged)، مسئولیت خارجی ثبت نمی‌شود.

4. **بخشودگی خوداصلاحی (`Self-Remediated`):**
   - هرگاه مشارکت‌کننده مسئول، خود اقدام به ارائه اصلاح کامل (عبور از هر ۴ گیت `ci-actions@v2`) به همراه تست خودکار جلوگیری از بازگشت خطا (Regression Test) نماید، **`75%`** از جریمه وی بخشوده شده و نشان افتخاری **`Self-Remediated`** در کنار رکورد رزومه ثبت می‌گردد.

5. **پاداش کاشف با ضریب بالا (High-Multiplier Finder Bounty):**
   - پژوهشگران امنیت و معماری که خطاهای واجد شرایط را کشف کرده و بدون افشای داده‌های حساس، ایشوهای استاندارد `[MR-PURGE-*]` یا `[MR-SEC-*]` را ثبت کنند، پاداش کشف با ضریب **`1.75x` تا `2.5x`** و نشان **`Verified Security/Architecture Researcher`** دریافت می‌کنند:
     - **`CRITICAL`:** **`+2,000 XP`**
     - **`HIGH`:** **`+1,000 XP`**
     - **`MEDIUM`:** **`+400 XP`**

6. **استاندارد پاک‌سازی جراحی تاریخچه گیت (`[MR-PURGE-*]`):**
   - حفظ کامل گراف تاریخچه کامیت‌ها، اسامی مشارکت‌کنندگان و تمامی فایل‌های معتبر (مانند اسکیماها و مایگریشن‌های DDL).
   - حذف دقیق و جراحی تنها فایل‌ها/بلاب‌های حساس هدف (`git filter-repo --invert-paths`) **پس از** ثبت کامل انتساب گیت (Attribution)، اثر انگشت `SHA-256`، ثبت اعتبار کاشف (`Finder`) و اخذ مجوز صریح اجرایی (`Purge-Authorized-By`).
   - ممنوعیت مطلق ثبت یا چاپ هرگونه ایمیل، هش رمز عبور، داده هویتی (PII) یا سکرت OAuth خام در لاگ‌ها و کامیت‌ها.
   - بازگردانی فوری تنظیمات حفاظت شاخه (`Branch Protection`) پس از پوش جراحی و صدور چک‌لیست چرخش کامل کلیدها و سکرت‌های سرور عملیاتی.

</div>
