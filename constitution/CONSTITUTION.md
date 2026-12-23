<!-- METARANG-CONSTITUTION-REV 2.4.0 sha256:a2691aca489f4ce6 -->
# WORLD-OF-METARANG — Living Governance Constitution (قانون اساسی زنده حاکمیتی)

> **Version:** `v2.4.0` · **Effective:** `2026-12-23T08:00:00Z` · **Canonical JSON:** [`constitution/governance-constitution.json`](./governance-constitution.json) · **Digest SHA-256:** `a2691aca489f4ce65090dc0fb2f7d5b1b0bd93c053cdd7e65acc345c2ea9d65d`
> **Dynamic Repository Resolution:** Always resolve active repositories dynamically from [`WORLD-OF-METARANG/task-hub/schema/repo-registry.json`](https://github.com/WORLD-OF-METARANG/task-hub/blob/main/schema/repo-registry.json) — never hardcode repository counts.

---

## 1. Autonomous Agent Preflight Bootloader (دستورالعمل خودکاشف پیش‌پرواز)

Before designing, editing, or opening Pull Requests in any `WORLD-OF-METARANG` repository, AI agents and engineers MUST load live governance context directly from the repositories:

```bash
python3 task-hub/scripts/metarang_preflight.py --repos <slug1,slug2>
```

- **Edge MCP Tool:** `metarang_get_live_governance_context` on `https://mcp.metarang.com/mcp/dev`
- **Control-Plane Repositories:** `.github`, `task-hub`, `ci-actions`, `executive-specs`, `repo-topology`, `code-graph`, `audit-engine`, `ai-mcp-server`, `github-bale-router`, `core-algorithms`

<div dir="rtl">

پیش از هرگونه طراحی، ویرایش کد یا ثبت Pull Request در هر مخزن سازمان `WORLD-OF-METARANG`، اجرای دستور پیش‌پرواز `metarang_preflight.py` یا فراخوانی ابزار MCP زنده `metarang_get_live_governance_context` الزامی است تا تمامی قوانین فعال، قراردادهای بالادستی/پایین‌دستی، وضعیت صف `TH-04`، پرونده‌های باز جرم‌شناسی و الگوریتم‌های ثبت‌شده در `core-algorithms` به‌صورت زنده استخراج شوند.

</div>

---

## 2. Constitutional Laws (`GOV-ISSUE-01` .. `GOV-PRIV-13`)

| Law ID | Severity | Plane | Arbiters | Rule Codes | Summary (EN / FA) |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **`GOV-ISSUE-01`** | `CONSTITUTIONAL` | `task-hub + ci-actions` | `arbiter:task-hub` | `TH-01`, `TH-02`, `TH-03`, `TH-PASS` | **Pre-Push Task-Hub Master Issue & Native Sub-Issues Linkage** — ثبت پیش‌پرواز ایشو در task-hub و اتصال بومی زیر-ایشوها با برچسب‌های استاندارد |
| **`GOV-PR-TIMELINE-02`** | `CRITICAL` | `task-hub + ci-actions + github-bale-router` | `arbiter:ci-actions`, `arbiter:task-hub` | `CI-01`, `CI-02`, `CI-03`, `CI-04`, `CI-PASS` | **Multi-Bot Append-Only Chronological PR Timeline** — جدول زمانی پیوست‌شونده و غیرقابل‌ویرایش دیدگاه‌های چندرباتی در PR |
| **`GOV-REGTEST-03`** | `CRITICAL` | `audit-engine + ci-actions + task-hub` | `arbiter:audit-engine` | `AUD-01`, `AUD-02`, `AUD-03`, `AUD-04`, `AUD-PASS` | **Mandatory Automated Regression Test on Non-Docs Bugfix PRs** — الزام تست رگرسیون خودکار در تمامی PRهای رفع باگ غیرمستندی |
| **`GOV-LEASE-04`** | `CRITICAL` | `task-hub + ci-actions` | `arbiter:task-hub` | `TH-04`, `TH-04-LEASE`, `TH-04-QUEUED` | **TH-04 Deterministic Priority-Lease & Post-Merge Auto-Unblock** — صف اولویت‌دار قطعی TH-04 (تک‌اجاره‌دار) و بازگشایی خودکار پس از ادغام |
| **`GOV-CONSUMER-05`** | `CRITICAL` | `task-hub + ci-actions + repo-topology + code-graph` | `arbiter:repo-topology-code-graph`, `arbiter:consumer:<repo>` | `TOPO-01`, `TOPO-02`, `TOPO-PASS`, `CONS-01`, `LOCKSTEP_READY`, `CONS-PASS` | **Cross-Repo Consumer Contract Arbiters & Lockstep Parallel Merge** — داورهای قرارداد مخازن مصرف‌کننده و ادغام موازی هماهنگ (LOCKSTEP) |
| **`GOV-DOCS-06`** | `HIGH` | `ci-actions + executive-specs + metarang-media` | `arbiter:executive-specs-docs` | `DOC-01`, `DOC-02`, `DOC-03`, `DOC-PASS` | **Monotonic METARANG-DOC-REV, Isolated PR Handoffs & 7-Language Parity** — تک‌نوایی نسخه مستندات (METARANG-DOC-REV)، گزارش‌های ایزوله PR و هم‌ترازی ۷ زبانه |
| **`GOV-MODULAR-07`** | `HIGH` | `task-hub + repo-topology + audit-engine` | `arbiter:repo-topology-code-graph`, `arbiter:audit-engine` | `TOPO-02`, `AUD-PASS`, `AE-MOD-01`, `AE-HC-02`, `AE-ISO-03`, `AE-SIM-04` | **Dynamic Repo Registry Resolution & Modular Script Architecture** — حل پویا از رجیستری مخازن (بدون عدد ثابت) و معماری ماژولار اسکریپت‌ها |
| **`GOV-EDGE-08`** | `HIGH` | `task-hub + github-bale-router + ai-mcp-server + code-graph` | `arbiter:audit-engine`, `arbiter:ci-actions` | `AUD-PASS`, `CI-PASS` | **SafeKV Fail-Open LRU Quota Shield on Edge Workers** — سپر سهمیه SafeKV با حافظه LRU و صفر نوشتن KV در وب‌هوک‌های غیرمرج |
| **`GOV-LEDGER-09`** | `HIGH` | `task-hub` | `arbiter:task-hub`, `arbiter:audit-engine` | `TH-PASS`, `AUD-04` | **Flat Citizen Profiles, +20% Supervisor Credit, 75% Self-Remediation & Appeals** — پروفایل تک‌حسابی شهروندان، پاداش ۲۰٪ ناظر، بخشش ۷۵٪ خوداصلاحی و اعتراض احرازهویت‌شده |
| **`GOV-ALGO-10`** | `CRITICAL` | `core-algorithms + ci-actions + task-hub` | `arbiter:repo-topology-code-graph` | `CG-ALGO-01` | **Mandatory Core Algorithm Registry & Automated Post-Merge Drift Sync** — ثبت الزامی الگوریتم‌های هسته و همگام‌سازی خودکار انحراف پس از ادغام در core-algorithms |
| **`GOV-STAGE-11`** | `CRITICAL` | `task-hub + ci-actions + audit-engine` | `arbiter:task-hub`, `arbiter:audit-engine`, `arbiter:ci-actions` | `TH-05`, `AUD-05`, `CI-05` | **Dokploy Stage-First Runtime Bugfix Routing, Stage-Verified Promotion & Pre-Merge Auth Contract Guard** — مسیریابی پیش‌فرض باگ‌فیکس‌های اجرایی به شاخه staging (Dokploy)، ارتقای تأییدشده به main و گیت پیش‌ادغام قرارداد احراز هویت |
| **`GOV-RCA-12`** | `CRITICAL` | `task-hub + executive-specs + repo-topology + code-graph` | `arbiter:task-hub`, `arbiter:audit-engine`, `arbiter:repo-topology-code-graph` | `RCA-INV-01`, `RCA-INV-02`, `RCA-INV-03`, `RCA-INV-04`, `RCA-INV-05` | **Autonomous Comment Root-Cause Analysis, Stage-First Milestone Task Synthesis & Privacy-Safe Citizen Roster Verification** — تحلیل خودکار ریشه‌یابی دیدگاه‌ها (RCA)، سنتز تسک و مایلستون با اولویت staging و احراز هویت ایمن فهرست شهروندی |
| **`GOV-PRIV-13`** | `CONSTITUTIONAL` | `executive-specs + ci-actions + task-hub` | `arbiter:ci-actions`, `arbiter:task-hub` | `PRIV-01`, `PRIV-02`, `PRIV-03`, `PRIV-04` | **Zero Unauthorized Admin/Super-Admin Panel Access & Citizen Database Privilege Escalation** — ممنوعیت مطلق دسترسی غیرمجاز ادمین/سوپرادمین به پنل‌ها و ارتقای دسترسی در دیتابیس شهروندان |

### `GOV-ISSUE-01` — Pre-Push Task-Hub Master Issue & Native Sub-Issues Linkage
<div dir="rtl"><strong>ثبت پیش‌پرواز ایشو در task-hub و اتصال بومی زیر-ایشوها با برچسب‌های استاندارد</strong> — هر تغییر مهندسی (انسانی یا هوش مصنوعی) باید پیش از پوش کد، یک ایشوی مادر در `WORLD-OF-METARANG/task-hub` با برچسب‌های تاکسونومی استاندارد ثبت کرده، زیر-ایشوهای مخازن مقصد را از طریق API بومی Sub-Issues متصل کند و `Task-UID`، `Citizen-ID` و ارجاع معتبر `Refs`/`Closes` را در متن PR درج نماید.</div>

- **English:** Every human or AI engineering change MUST register a Master Issue in WORLD-OF-METARANG/task-hub with canonical taxonomy labels before pushing code, attach native GitHub Sub-Issues for multi-repo deliveries, declare Task-UID and Citizen-ID in the PR body, and reference valid `Refs`/`Closes WORLD-OF-METARANG/<repo>#<N>` links. Authorized dependabot[bot] PRs auto-bind to `MR-MAINT-DEPS-<REPO>`.
- **Enforcing Arbiters:** `arbiter:task-hub`
- **Rule Codes:** `TH-01`, `TH-02`, `TH-03`, `TH-PASS`
- **Invariants:**
  - No direct pushes to main; all changes arrive via DCO-signed PRs (`git commit -s`) under GNU AGPL-3.0-only.
  - Every non-bot PR must declare a valid `Task-UID` (`EP-*` or `MR-*`), `Citizen-ID` (`HM-XXXXXXX`), and `#`-prefixed issue reference.
  - Multi-repo initiatives must attach native GitHub Sub-Issues to the Master Hub Issue before opening PRs.
  - Authorized `dependabot[bot]` PRs auto-bind to `MR-MAINT-DEPS-<REPO_SLUG>` while remaining subject to security, TH-04, and consumer arbiters.

### `GOV-PR-TIMELINE-02` — Multi-Bot Append-Only Chronological PR Timeline
<div dir="rtl"><strong>جدول زمانی پیوست‌شونده و غیرقابل‌ویرایش دیدگاه‌های چندرباتی در PR</strong> — تمامی ربات‌های حاکمیتی باید برای هر Commit SHA جدید یک دیدگاه زمانی جدید (Append-Only) ثبت کنند و انجام هرگونه ویرایش `PATCH` روی دیدگاه‌های قبلی ممنوع است. حذف تکرار تنها برای ارسال مجدد وب‌هوک با SHA یکسان مجاز است.</div>

- **English:** All governance bots (Arbitration Council, Security Gate, AI Spec Gate, Bale Router) MUST append new chronological comments on every distinct commit SHA and MUST perform zero `PATCH` edits on earlier comments. Idempotency deduplication is permitted strictly for same-SHA webhook redeliveries.
- **Enforcing Arbiters:** `arbiter:ci-actions`, `arbiter:task-hub`
- **Rule Codes:** `CI-01`, `CI-02`, `CI-03`, `CI-04`, `CI-PASS`
- **Invariants:**
  - Zero `PATCH /issues/comments/{id}` mutations on historical PR governance or AI review comments.
  - Every new commit SHA produces an immutable chronological audit entry in the PR conversation.
  - Zero-Override policy bans inline SAST/secret-scanner bypass annotations and enforces 40-char Commit SHA pinning for third-party GitHub Actions with LF line endings.

### `GOV-REGTEST-03` — Mandatory Automated Regression Test on Non-Docs Bugfix PRs
<div dir="rtl"><strong>الزام تست رگرسیون خودکار در تمامی PRهای رفع باگ غیرمستندی</strong> — هر PR رفع باگ که کد اجرایی را تغییر می‌دهد باید دست‌کم یک فایل تست رگرسیون خودکار اضافه یا به‌روزرسانی کند. حذف فایل‌های تست، کاهش خالص بیش از ۴۰ خط تست بدون توجیه جایگزینی یا کامیت فایل‌های باینری `.pyc` موجب وتوی فوری `arbiter:audit-engine` می‌شود.</div>

- **English:** Every non-docs bugfix PR modifying runtime source code MUST include or update at least one automated regression test file (`*test*`, `*spec*`, `tests/**`, `__tests__/**`). Deleting automated test files, stripping >=40 net test lines without replacement rationale, or committing compiled `.pyc` artifacts triggers an immediate VETO from `arbiter:audit-engine`.
- **Enforcing Arbiters:** `arbiter:audit-engine`
- **Rule Codes:** `AUD-01`, `AUD-02`, `AUD-03`, `AUD-04`, `AUD-PASS`
- **Invariants:**
  - Non-docs bugfix PRs touching runtime code without a regression test file are vetoed under `AUD-04`.
  - Deleting automated test files is vetoed under `AUD-01`; unmotivated large test deletions are vetoed under `AUD-02`.
  - Committed `.pyc` / `__pycache__` binaries are vetoed under `AUD-03`.

### `GOV-LEASE-04` — TH-04 Deterministic Priority-Lease & Post-Merge Auto-Unblock
<div dir="rtl"><strong>صف اولویت‌دار قطعی TH-04 (تک‌اجاره‌دار) و بازگشایی خودکار پس از ادغام</strong> — در صورت هم‌پوشانی فایلی بین چند PR باز در یک مخزن، قاعده `TH-04` به‌صورت قطعی تنها یک PR را به‌عنوان `LEASE_HOLDER` برمی‌گزیند و سایر PRهای هم‌پوشان را بدون بن‌بست متقارن در صف `TH-04-QUEUED` قرار می‌دهد. پس از بسته یا ادغام شدن دارنده مجوز، صف به‌صورت خودکار باز و بازداوری می‌شود.</div>

- **English:** When multiple open PRs in the same repository modify overlapping files, `TH-04` resolves precedence deterministically: exactly one PR holds `LEASE_HOLDER` (`TH-04-LEASE`) and all lower-priority overlapping PRs enter `TH-04-QUEUED` without symmetric deadlocks. When the lease-holder closes or merges, the governance worker automatically triggers branch update / `@dependabot rebase` and re-arbitrates queued followers.
- **Enforcing Arbiters:** `arbiter:task-hub`
- **Rule Codes:** `TH-04`, `TH-04-LEASE`, `TH-04-QUEUED`
- **Invariants:**
  - Exactly one deterministic `LEASE_HOLDER` per overlapping file set (priority: L4/critical security > human feature > bot/dependabot, tie-broken by lowest PR number).
  - Stale duplicate/workflow PRs superseded by a newer active PR on identical files are automatically closed to prevent queue stalls.
  - On `pull_request.closed`, `handlePullRequestClosedUnblockQueue` refreshes and re-evaluates queued followers.

### `GOV-CONSUMER-05` — Cross-Repo Consumer Contract Arbiters & Lockstep Parallel Merge
<div dir="rtl"><strong>داورهای قرارداد مخازن مصرف‌کننده و ادغام موازی هماهنگ (LOCKSTEP)</strong> — تغییرات بالادستی در مسیرهای API، DTOها، فایل‌های `.proto`، ABIها، خروجی SDK یا سیاست‌های Auth/CORS/CSP توسط داورهای مصرف‌کننده (`arbiter:consumer:<repo>`) ارزیابی می‌شوند. تغییرات ناسازگار بدون آداپتور سازگار تحت `CONS-01` وتو شده و تا سبز شدن PRهای همراه در گروه `LOCKSTEP-<REPO>-PR<N>` قفل می‌مانند.</div>

- **English:** Upstream provider PRs changing REST routes, DTO schemas, `.proto` contracts, Solidity ABIs, SDK exports, or Auth/CORS/CSP policies invoke virtual downstream consumer arbiters (`arbiter:consumer:<repo>`). Breaking changes without backward-compatible adapters trigger `CONS-01` VETO and idempotently spawn `[MR-SYNC-<UPSTREAM>-TO-<CONSUMER>-PR<N>]` issues linked by `LOCKSTEP-<REPO>-PR<N>` until all companion consumer PRs are green (`LOCKSTEP_READY`).
- **Enforcing Arbiters:** `arbiter:repo-topology-code-graph`, `arbiter:consumer:<repo>`
- **Rule Codes:** `TOPO-01`, `TOPO-02`, `TOPO-PASS`, `CONS-01`, `LOCKSTEP_READY`, `CONS-PASS`
- **Invariants:**
  - Contract-plane deletions without deprecation tombstones are vetoed under `TOPO-01`; undocumented blast radius is vetoed under `TOPO-02`.
  - Breaking upstream contract deltas spawn idempotent `[MR-SYNC-...]` downstream sync issues carrying `Lockstep-Group-UID: LOCKSTEP-<UPSTREAM>-PR<N>`.
  - Upstream and downstream PRs unlock parallel merge together once all companions reach `LOCKSTEP_READY`.

### `GOV-DOCS-06` — Monotonic METARANG-DOC-REV, Isolated PR Handoffs & 7-Language Parity
<div dir="rtl"><strong>تک‌نوایی نسخه مستندات (METARANG-DOC-REV)، گزارش‌های ایزوله PR و هم‌ترازی ۷ زبانه</strong> — PRهای فیچر خروجی خود را در مسیر ایزوله `docs/tasks/<TASK-UID>/README.md` مستند می‌کنند و مجاز به کاهش `METARANG-DOC-REV` یا حذف `LICENSE` نیستند. همگام‌سازی ۷ زبانه بخش‌های خودکار `README.md` پس از ادغام و با محافظ ضدحلقه `[skip-doc-sync]` انجام می‌شود.</div>

- **English:** Feature PRs document task deliverables in isolated bilingual `docs/tasks/<TASK-UID>/README.md` handoffs without regressing `METARANG-DOC-REV` or removing `LICENSE`. Post-merge `reusable-post-merge-doc-sync.yml` refreshes bounded auto-sections across `README.md` and the 7-language parity set (`en, fa, ar, ru, zh, tr, ja` with `dir="rtl"` for `fa`/`ar`) using `[skip-doc-sync]` loop protection.
- **Enforcing Arbiters:** `arbiter:executive-specs-docs`
- **Rule Codes:** `DOC-01`, `DOC-02`, `DOC-03`, `DOC-PASS`
- **Invariants:**
  - Monotonic `METARANG-DOC-REV` downgrades or stripping are vetoed (`DOC-01` / `DOC-03`).
  - Constitutional `GNU AGPL-3.0-only` `LICENSE` removal is unconditionally vetoed (`DOC-02`).
  - Every merged task includes bilingual `docs/tasks/<TASK-UID>/README.md`.

### `GOV-MODULAR-07` — Dynamic Repo Registry Resolution & Modular Script Architecture
<div dir="rtl"><strong>حل پویا از رجیستری مخازن (بدون عدد ثابت) و معماری ماژولار اسکریپت‌ها</strong> — تمامی اسکریپت‌ها، اسکیماها و ورکرها باید فهرست و تعداد مخازن فعال سازمان را به‌صورت پویا از `task-hub/schema/repo-registry.json` بخوانند و از هاردکد کردن تعداد مخازن، آرایه‌های ایستا یا نگاشت ستون‌های شیت خارج از `schema/` خودداری کنند. ماژول‌های `.gs` باید حداکثر `140` خط و اسکریپت‌های عملیاتی جدید حداکثر `300` خط بوده و همراه با تست شبیه‌ساز `SpreadsheetApp` در Node `vm` باشند.</div>

- **English:** Automation scripts, schemas, and workers MUST resolve active organization repositories dynamically from `WORLD-OF-METARANG/task-hub/schema/repo-registry.json` rather than hardcoding repository counts, static repo-slug arrays, or sheet column maps outside `schema/`. New Apps Script `.gs` modules MUST stay `<= 140 LOC` and newly added operational scripts `<= 300 LOC` unless decomposed into single-responsibility modules with blast-radius isolation and mandatory Node `vm` `SpreadsheetApp` simulator tests.
- **Enforcing Arbiters:** `arbiter:repo-topology-code-graph`, `arbiter:audit-engine`
- **Rule Codes:** `TOPO-02`, `AUD-PASS`, `AE-MOD-01`, `AE-HC-02`, `AE-ISO-03`, `AE-SIM-04`
- **Invariants:**
  - AE-MOD-01: Each `.gs` module MUST be `<= 140 LOC`; newly added operational scripts MUST be `<= 300 LOC` unless decomposed into single-responsibility sub-modules.
  - AE-HC-02: Zero hardcoded org repository counts (`40`/`41`), static repo-slug arrays, or hardcoded sheet column maps outside `schema/`.
  - AE-ISO-03: Enforce single-responsibility blast-radius isolation so one script/module failure cannot corrupt unrelated tabs or subsystems.
  - AE-SIM-04: Every `.gs` or sheet-contract edit MUST include/pass a Node `vm` `SpreadsheetApp` simulator test suite.

### `GOV-EDGE-08` — SafeKV Fail-Open LRU Quota Shield on Edge Workers
<div dir="rtl"><strong>سپر سهمیه SafeKV با حافظه LRU و صفر نوشتن KV در وب‌هوک‌های غیرمرج</strong> — ورکرهای کلودفلر باید دسترسی به KV را پشت لایه `SafeKV` و کش LRU محافظت کنند به‌طوری‌که وب‌هوک‌های عادی غیرمرج صفر عملیات نوشتن در KV انجام دهند و هرگز باعث اتمام سهمیه لبه نشوند.</div>

- **English:** Cloudflare Edge Workers (`task-hub`, `github-bale-router`, `ai-mcp-server`, `code-graph`) MUST shield KV namespaces with bounded in-memory LRU caching and fail-open `SafeKV` wrappers so routine non-merging webhook deliveries perform `0` KV writes and never trigger Cloudflare Free-Tier quota exhaustion.
- **Enforcing Arbiters:** `arbiter:audit-engine`, `arbiter:ci-actions`
- **Rule Codes:** `AUD-PASS`, `CI-PASS`
- **Invariants:**
  - Routine non-merging webhook deliveries execute `0` KV writes and `0` KV list calls.
  - KV read/write errors fail open with structured JSON logging and never crash webhook/MCP request handlers.
  - Webhook HMAC-SHA256 verification and admin/dev bearer checks fail closed using constant-time comparison.

### `GOV-LEDGER-09` — Flat Citizen Profiles, +20% Supervisor Credit, 75% Self-Remediation & Appeals
<div dir="rtl"><strong>پروفایل تک‌حسابی شهروندان، پاداش ۲۰٪ ناظر، بخشش ۷۵٪ خوداصلاحی و اعتراض احرازهویت‌شده</strong> — دفترکل شایسته‌سالاری پروفایل هر مشارکت‌کننده را به‌صورت یکتا در `contributors/profiles/` نگهداری می‌کند، `+20%` اعتبار بازبینی بدون نقص به ناظر می‌دهد، `75%` بخشش خوداصلاحی با تست رگرسیون اعمال می‌کند، اعتراض `[APPEAL-DEFENSE]` را با احراز هویت مالک می‌سنجد و زنجیره تاریخی را با `Evolves-From: HT-*` پیوند می‌دهد.</div>

- **English:** The Meritocracy & Accountability Ledger maintains flat 1-account-1-profile files under `contributors/profiles/`, awards `+20%` defect-free supervisor review credit, grants `75% Self-Remediated` penalty forgiveness when the original author merges a CI-green fix with regression tests, enforces owner-authenticated `[APPEAL-DEFENSE]` appeals, and anchors legacy history via `Evolves-From: HT-*`.
- **Enforcing Arbiters:** `arbiter:task-hub`, `arbiter:audit-engine`
- **Rule Codes:** `TH-PASS`, `AUD-04`
- **Invariants:**
  - Flat 1-account-1-profile storage under `contributors/profiles/` with automatic claim migration upon first signed PR merge.
  - `+20%` defect-free supervisor review credit and `75% Self-Remediated` forgiveness requiring both CI pass and regression test file.
  - Owner-authenticated `[APPEAL-DEFENSE]` verification and `Evolves-From: HT-*` historical lineage anchors.

### `GOV-ALGO-10` — Mandatory Core Algorithm Registry & Automated Post-Merge Drift Sync
<div dir="rtl"><strong>ثبت الزامی الگوریتم‌های هسته و همگام‌سازی خودکار انحراف پس از ادغام در core-algorithms</strong> — تمامی الگوریتم‌های هسته و دامنه در کل مخازن سازمان باید در `core-algorithms/catalog/algorithms-registry.json` همراه با لینک خطی گیت‌هاب، ناوردها، پیچیدگی و اثرانگشت `SHA-256` ثبت شوند. تغییر الگوریتم‌های ثبت‌شده اعلان `CG-ALGO-01` (و در صورت قفل ناورد بدون تست، وتو) صادر کرده و پس از ادغام از طریق `algorithm-registry-sync` به‌صورت خودکار همگام‌سازی می‌شود.</div>

- **English:** Every concrete domain or core algorithm across all active repositories MUST be cataloged in `WORLD-OF-METARANG/core-algorithms/catalog/algorithms-registry.json` with clickable GitHub line permalinks, invariants, complexity bounds, and SHA-256 AST fingerprints. PRs modifying registered algorithms trigger a `CG-ALGO-01` Algorithm Impact Notice (and VETO if an invariant-locked core algorithm changes without test coverage), while merged PRs automatically dispatch `algorithm-registry-sync` to keep `core-algorithms` continuously synchronized.
- **Enforcing Arbiters:** `arbiter:repo-topology-code-graph`
- **Rule Codes:** `CG-ALGO-01`
- **Invariants:**
  - All algorithms in `catalog/algorithms-registry.json` validate against `schema/algorithm-entry.schema.json` with verified GitHub `#Lstart-Lend` permalinks and `sha256_ast_fingerprint`.
  - Modifying an invariant-locked core algorithm without accompanying automated test coverage triggers `CG-ALGO-01` VETO in `arbiter:repo-topology-code-graph`.
  - Post-merge pushes touching registered or newly added algorithms emit `repository_dispatch` (`algorithm-registry-sync`) to `WORLD-OF-METARANG/core-algorithms`.

### `GOV-STAGE-11` — Dokploy Stage-First Runtime Bugfix Routing, Stage-Verified Promotion & Pre-Merge Auth Contract Guard
<div dir="rtl"><strong>مسیریابی پیش‌فرض باگ‌فیکس‌های اجرایی به شاخه staging (Dokploy)، ارتقای تأییدشده به main و گیت پیش‌ادغام قرارداد احراز هویت</strong> — در مخازن اجرایی Dokploy (`dokploy_stage_enabled: true` استخراج‌شده به‌صورت پویا از `task-hub/schema/repo-registry.json`)، تمامی PRهای رفع باگ اجرایی غیررباتی باید ابتدا شاخه `stage_branch` (`staging`) را هدف بگیرند (`TH-05`) مگر آنکه برچسب `hotfix:emergency-main` داشته باشند یا PR رسمی ارتقا باشند. ادغام در `staging` ایشوی باگ را با برچسب `stage:staging-qa` باز نگه داشته و تسویه XP را تا ادغام PR ارتقای تأییدشده با شواهد `k6` (`AUD-05`) به تعویق می‌اندازد. همچنین تغییرات احراز هویت و نشست پیش از ادغام با گیت `CI-05` کنترل می‌شوند.</div>

- **English:** On Dokploy runtime repositories (`dokploy_stage_enabled: true` resolved dynamically from `task-hub/schema/repo-registry.json`), non-bot runtime bugfix PRs MUST target `stage_branch` (`staging`) first (`TH-05`) unless labeled `hotfix:emergency-main` or opened as an official stage promotion PR. Merging into `staging` keeps the linked bug issue open under `stage:staging-qa` and defers XP settlement until a stage-verified promotion PR (`staging -> main` or isolated `promote/<TASK-UID> -> main`) passes Stage CI + Grafana `k6` evidence (`<!-- METARANG-STAGE-K6-EVIDENCE {...} -->`, `AUD-05`). All auth/SSO/session runtime changes are additionally guarded pre-merge by `CI-05` (`auth_contract_gate.py` + Semgrep AST rules).
- **Enforcing Arbiters:** `arbiter:task-hub`, `arbiter:audit-engine`, `arbiter:ci-actions`
- **Rule Codes:** `TH-05`, `AUD-05`, `CI-05`
- **Invariants:**
  - Non-bot runtime bugfix PRs on `dokploy_stage_enabled: true` repositories MUST target `stage_branch` (`staging`) rather than `main` (`TH-05`); docs/CI/governance PRs and non-Dokploy repositories are never blocked.
  - Official stage promotion PRs (`staging -> main` or isolated `promote/<TASK-UID> -> main`) are protected from auto-closure in `TH-04` and require verified Stage CI plus `<!-- METARANG-STAGE-K6-EVIDENCE {...} -->` (`thresholds_passed: true`, `unexpected_403: 0`, `unexpected_5xx: 0`) under `AUD-05`.
  - Pre-merge Auth Contract Gate (`CI-05`) blocks `AUTH-REDIRECT-EXACT`, `AUTH-COOKIE-PATH`, `AUTH-SILENT-CATCH`, and `AUTH-CITIZEN-ID-CASE` regressions across Go/TS/PHP runtime code.

### `GOV-RCA-12` — Autonomous Comment Root-Cause Analysis, Stage-First Milestone Task Synthesis & Privacy-Safe Citizen Roster Verification
<div dir="rtl"><strong>تحلیل خودکار ریشه‌یابی دیدگاه‌ها (RCA)، سنتز تسک و مایلستون با اولویت staging و احراز هویت ایمن فهرست شهروندی</strong> — گزارش‌های باگ انسانی، پیگیری‌های متنی و خطاهای تکرارشونده میان‌مخزنی در تمامی مخازن فعال رجیستری باید به‌صورت خودکار و با صفر عملیات خواندن/نوشتن Cloudflare KV به تسک‌های ریشه‌یابی (RCA) در `task-hub`، زیر-ایشوهای بومی و مایلستون‌های دارای SLA تبدیل شوند. اولویت گزارش‌دهنده و جلوگیری از جعل `Citizen-ID` از طریق فهرست ایمن و بدون PII (`schema/citizen-roster.json`) انجام می‌شود و هر رفع باگ اجرایی به چرخه `GOV-STAGE-11` متصل بوده و ایشوی گزارش‌دهنده را تا ارتقای کامل به `main` باز نگه می‌دارد.</div>

- **English:** Human bug reports, follow-up pings, and cross-repo recurring symptoms across all dynamically registered repositories MUST be triaged autonomously into structured Root-Cause Analysis (RCA) Master Issues in `WORLD-OF-METARANG/task-hub`, native GitHub Sub-Issues, and SLA-bound GitHub Milestones with zero Cloudflare KV reads/writes. Reporter priority and anti-spoof Citizen-ID verification resolve against privacy-safe `task-hub/schema/citizen-roster.json` (zero PII, zero wallet/phone/email, never renaming unclaimed profile files). Every runtime RCA fix binds to `GOV-STAGE-11` (`staging + CI-05` -> `Dokploy Stage + k6 AUD-05` -> `main Promotion & Reporter Verification Reply`) while keeping the reporter's issue open until production promotion completes.
- **Enforcing Arbiters:** `arbiter:task-hub`, `arbiter:audit-engine`, `arbiter:repo-topology-code-graph`
- **Rule Codes:** `RCA-INV-01`, `RCA-INV-02`, `RCA-INV-03`, `RCA-INV-04`, `RCA-INV-05`
- **Invariants:**
  - RCA-INV-01 (Zero-KV Budget): All RCA cursor and triage state MUST reside strictly in Git (`task-hub/ledger/rca-triage-cursor.json`, `task-hub/ledger/rca-triage-ledger.json`) plus GitHub Issues/Milestones with `0` Cloudflare KV reads/writes.
  - RCA-INV-02 (No Silent Archival Drop): Cross-repo symptom recurrence spanning `legacy:archived`/closed and open issues MUST auto-escalate with explicit `Supersedes:` historical linkage rather than silently dropping legacy reports.
  - RCA-INV-03 (Upstream-Before-Downstream LOCKSTEP & Repository Boundary Check): Every synthesized RCA task MUST name implicated upstream/downstream repositories from `repo-topology/topology/edges.json` and `code-graph` snapshots, state whether existing boundaries suffice or an `IDEA-RFC` new repo/module is required, and declare non-regression guardrails.
  - RCA-INV-04 (Stage-First GOV-STAGE-11 & Regression Gate Binding): Runtime fixes on `dokploy_stage_enabled` repositories MUST schedule `M1: staging + CI-05` -> `M2: Dokploy Stage + k6 AUD-05` -> `M3: main Promotion & Reporter Verification Reply`, keeping the reporter issue OPEN until `main` promotion completes.
  - RCA-INV-05 (Idempotent Anti-Spam & Bot-Issue Shield): Skip bot-dispatched `[SEC-*]`/`[ARCH-*]`/`[MR-*]` issues unless a human posts an escalation follow-up comment; enforce `MAX_ESCALATIONS_PER_RUN = 3` and `<!-- METARANG-RCA-ID:<sha256> -->` deduplication with `0` duplicate issues or comments.

### `GOV-PRIV-13` — Zero Unauthorized Admin/Super-Admin Panel Access & Citizen Database Privilege Escalation
<div dir="rtl"><strong>ممنوعیت مطلق دسترسی غیرمجاز ادمین/سوپرادمین به پنل‌ها و ارتقای دسترسی در دیتابیس شهروندان</strong> — تمامی متخصصان انسانی، مشارکت‌کنندگان، ورک‌فلوهای CI و ربات‌های خودکار (`BOT-1001`، آنتی‌گراویتی، ابزارهای MCP و اسکریپت‌ها) در کل مخازن فعال رجیستری مشمول این قانون عالی هستند: اعطا، سیدینگ یا تزریق دسترسی `Super Admin` یا `Admin` در `admin-panel` یا هر پنل و سرویس دیگر متارنگ و نیز هرگونه ویرایش حساب‌های کاربری یا شهروندی (`HM-*`) یا اتصال نقش/مجوز در دیتابیس از طریق مایگریشن، سیدر، دستورات CLI/Artisan/tinker، هوک ORM یا SQL خام مطلقاً ممنوع است. گاردهای فقط‌خواندنی احراز مجوز (بازگرداندن `401`/`403`) و موک‌های ایزوله تست زیر `tests/` مجاز می‌مانند. هر تخلف موجب وتوی فوری `ZERO_OVERRIDE` و ارسال هشدار P0 امنیت سایبری به کانال بله `5598386950` با منشن `[مدیریت گیت](uid:1296860573)` می‌شود.</div>

- **English:** Binds every human specialist, contributor, CI workflow, and autonomous bot (`BOT-1001`, Antigravity, MCP tools, scripts) across all active repositories resolved dynamically from `task-hub/schema/repo-registry.json`: strictly prohibits granting, seeding, or injecting `Super Admin` (`super_admin`, `super-admin`, `supper_admin`, `root`, `owner`, `system_admin`) or `Admin` (`admin`, `administrator`, `panel_admin`) access into `admin-panel` or any ecosystem panel/service, and strictly prohibits modifying user or citizen (`HM-*`) accounts or attaching roles/permissions in any database via migrations, seeders, CLI/Artisan/tinker commands, ORM hooks, or raw SQL. Read-only authorization guards returning `401`/`403` and isolated unit-test mocks under `tests/` remain valid. Any violation triggers immediate `ZERO_OVERRIDE` VETO plus P0 Cyber-Security alert dispatch to Bale channel `5598386950` mentioning `[مدیریت گیت](uid:1296860573)`.
- **Enforcing Arbiters:** `arbiter:ci-actions`, `arbiter:task-hub`
- **Rule Codes:** `PRIV-01`, `PRIV-02`, `PRIV-03`, `PRIV-04`
- **Invariants:**
  - PRIV-01: Strictly bans granting, seeding, or injecting `super_admin`/`super-admin`/`supper_admin`/`admin`/`root`/`owner`/`system_admin`/`panel_admin` privileges, JWT/OAuth admin claim injections, or hardcoded `HM-*`/email/user-ID privilege bypasses across `admin-panel` and all ecosystem panels/services.
  - PRIV-02: Strictly bans modifying user or citizen (`HM-*`) accounts or attaching roles/permissions in any database via SQL migrations, `DatabaseSeeder`s, CLI commands (`php artisan`, `tinker`, `assignRole`, `syncRoles`, `givePermissionTo`, `attachRole`, Go/Python CLI), ORM hooks, or raw SQL (`UPDATE users/citizens/admins`, `INSERT INTO model_has_roles/role_user/model_has_permissions/admins`); read-only `401`/`403` authorization guards and isolated `tests/` mocks remain permitted.
  - PRIV-03: Permanently prohibits bots (`BOT-1001`), AI agents, CI workflows, and MCP tools from generating, executing, or approving any DB/CLI account or role mutation command, locking identity/RBAC tables and admin guards out of autonomous modification.
  - PRIV-04: Every `PRIV-01..03` violation enforces an immediate `ZERO_OVERRIDE` VETO and dispatches a deduplicated P0 Cyber-Security alert via `BaleRouterRPC` to Bale channel `5598386950` (`امنیت سایبری و دروازه امنیتی`) mentioning `[مدیریت گیت](uid:1296860573)`.

---

## 3. Authoritative Arbiter Rule Registry (جدول قطعی کدهای داوری)

| Rule Code | Law ID | Arbiter | Outcome | Description (EN) | شرح (فارسی) |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `TH-01` | `GOV-ISSUE-01` | `arbiter:task-hub` | `veto` | Missing valid Task-UID (`EP-*` or `MR-*`) in non-bot PR body. | نبود شناسه معتبر `Task-UID` (`EP-*` یا `MR-*`) در متن PR غیررباتی. |
| `TH-02` | `GOV-ISSUE-01` | `arbiter:task-hub` | `veto` | Malformed Hub reference missing `#` before issue number. | ارجاع ناقص به ایشوی task-hub بدون علامت `#` پیش از شماره ایشو. |
| `TH-03` | `GOV-ISSUE-01` | `arbiter:task-hub` | `veto` | Missing linked `Refs` or `Closes WORLD-OF-METARANG/<repo>#<N>` reference. | نبود ارجاع معتبر `Refs` یا `Closes` به ایشوی مادر یا زیر-ایشو. |
| `TH-04` | `GOV-LEASE-04` | `arbiter:task-hub` | `advisory` | Concurrent file overlap priority-lease arbitration umbrella rule. | قاعده جامع داوری صف اولویت‌دار هم‌پوشانی فایلی هم‌زمان. |
| `TH-04-LEASE` | `GOV-LEASE-04` | `arbiter:task-hub` | `pass` | PR holds active deterministic merge priority lease over queued overlapping PRs. | این PR دارنده فعال مجوز ادغام در برابر PRهای هم‌پوشان در صف است. |
| `TH-04-QUEUED` | `GOV-LEASE-04` | `arbiter:task-hub` | `veto` | PR is deterministically queued behind an active higher-priority Lease-Holder PR on overlapping files. | این PR به‌صورت قطعی پشت سر PR دارنده مجوز فعال روی فایل‌های هم‌پوشان در صف انتظار قرار دارد. |
| `TH-PASS` | `GOV-ISSUE-01` | `arbiter:task-hub` | `pass` | Task-UID scope, issue linkage, and concurrent-PR isolation verified with zero blockers. | هم‌ترازی Task-UID، ارجاع ایشو و ایزوله‌سازی هم‌زمان بدون مانع تایید شد. |
| `CI-01` | `GOV-PR-TIMELINE-02` | `arbiter:ci-actions` | `veto` | Attempted deletion of mandatory governance, workflow, or CODEOWNERS guard file. | تلاش برای حذف فایل‌های الزامی حاکمیتی، ورک‌فلو یا CODEOWNERS. |
| `CI-02` | `GOV-PR-TIMELINE-02` | `arbiter:ci-actions` | `veto` | Workflow introduces forbidden implicit secret-inheritance directive instead of explicit secret passing. | ورک‌فلو از دستور ممنوعه وراثت ضمنی کلیدهای محرمانه به‌جای ارسال صریح استفاده کرده است. |
| `CI-03` | `GOV-PR-TIMELINE-02` | `arbiter:ci-actions` | `veto` | Workflow references a third-party GitHub Action without a 40-char commit SHA pin. | ورک‌فلو بدون پین ۴۰ کاراکتری Commit SHA به اکشن شخص ثالث ارجاع داده است. |
| `CI-04` | `GOV-PR-TIMELINE-02` | `arbiter:ci-actions` | `veto` | Runtime code introduces forbidden inline SAST or secret-scanner Zero-Override bypass annotation. | کد اجرایی شامل حاشیه‌نویسی ممنوعه دور زدن اسکنر امنیتی (Zero-Override) است. |
| `CI-PASS` | `GOV-PR-TIMELINE-02` | `arbiter:ci-actions` | `pass` | Workflow integrity, 40-char SHA pinning, and Zero-Override non-bypass invariants verified. | سلامت ورک‌فلو، پین SHA و پایبندی کامل به Zero-Override تایید شد. |
| `TOPO-01` | `GOV-CONSUMER-05` | `arbiter:repo-topology-code-graph` | `veto` | Deleted cross-repo contract or schema artifact without deprecation tombstone. | حذف قرارداد یا اسکیمای میان‌مخزنی بدون سنگ‌قبر منسوخ‌سازی (Deprecation Tombstone). |
| `TOPO-02` | `GOV-CONSUMER-05` | `arbiter:repo-topology-code-graph` | `veto` | Contract-plane repository modified shared contracts without documenting cross-repo blast-radius parity. | تغییر قرارداد مشترک در مخزن قراردادی بدون مستندسازی شعاع انفجار و هم‌ترازی میان‌مخزنی. |
| `CG-ALGO-01` | `GOV-ALGO-10` | `arbiter:repo-topology-code-graph` | `veto` | Registered core-algorithms file/symbol modified: emits Algorithm Impact Notice and casts VETO if an invariant-locked core algorithm is changed without automated test coverage. | تغییر در فایل/نماد ثبت‌شده در `core-algorithms`: اعلان اثر الگوریتمی صادر کرده و در صورت تغییر الگوریتم قفل‌ناورد بدون پوشش تست، وتو صادر می‌کند. |
| `TOPO-PASS` | `GOV-CONSUMER-05` | `arbiter:repo-topology-code-graph` | `pass` | Cross-repo contract parity, blast-radius boundaries, and core algorithm invariants intact. | هم‌ترازی قراردادهای میان‌مخزنی، مرز شعاع انفجار و ناوردهای الگوریتم‌های هسته برقرار است. |
| `AUD-01` | `GOV-REGTEST-03` | `arbiter:audit-engine` | `veto` | Automated test file deleted in PR, risking stability regression. | حذف فایل تست خودکار در PR و ایجاد ریسک افت پایداری. |
| `AUD-02` | `GOV-REGTEST-03` | `arbiter:audit-engine` | `veto` | High net deletion of automated test lines (>=40) without documented replacement rationale. | حذف خالص گسترده خطوط تست (>=40) بدون توجیه مستند جایگزینی. |
| `AUD-03` | `GOV-REGTEST-03` | `arbiter:audit-engine` | `veto` | Committed compiled binary artifact (`.pyc` / `__pycache__`) detected. | وجود آرتیفکت باینری کامپایل‌شده (`.pyc` / `__pycache__`) در PR. |
| `AUD-04` | `GOV-REGTEST-03` | `arbiter:audit-engine` | `veto` | Non-docs bugfix PR modifies runtime code without adding or updating a regression test. | PR رفع باگ کد اجرایی را بدون افزودن یا به‌روزرسانی تست رگرسیون تغییر داده است. |
| `AUD-PASS` | `GOV-REGTEST-03` | `arbiter:audit-engine` | `pass` | Zero stability regression, test deletion, missing regression test, or compiled artifact risk. | هیچ‌گونه ریسک افت پایداری، حذف تست یا باینری کامپایل‌شده مشاهده نشد. |
| `DOC-01` | `GOV-DOCS-06` | `arbiter:executive-specs-docs` | `veto` | Monotonic `METARANG-DOC-REV` downgrade detected between base and head branch. | کاهش تک‌نوایی نسخه `METARANG-DOC-REV` میان شاخه پایه و شاخه PR. |
| `DOC-02` | `GOV-DOCS-06` | `arbiter:executive-specs-docs` | `veto` | Attempted removal of constitutional GNU AGPL-3.0-only `LICENSE` file. | تلاش برای حذف فایل قانون اساسی لایسنس GNU AGPL-3.0-only (`LICENSE`). |
| `DOC-03` | `GOV-DOCS-06` | `arbiter:executive-specs-docs` | `veto` | Diff patch strips or downgrades `METARANG-DOC-REV` token inside README files. | تغییرات Diff نشانگر `METARANG-DOC-REV` را در فایل‌های README حذف یا تنزل داده است. |
| `DOC-PASS` | `GOV-DOCS-06` | `arbiter:executive-specs-docs` | `pass` | Constitutional license and monotonic `METARANG-DOC-REV` documentation invariants preserved. | لایسنس قانون اساسی و تک‌نوایی `METARANG-DOC-REV` کاملاً حفظ شده است. |
| `CONS-01` | `GOV-CONSUMER-05` | `arbiter:consumer:<repo>` | `veto` | Breaking upstream API/schema/ABI/header delta without backward-compatible adapter or green LOCKSTEP companion PR. | تغییر ناسازگار قرارداد بالادستی بدون آداپتور سازگار یا PR همراه سبز در گروه LOCKSTEP. |
| `LOCKSTEP_READY` | `GOV-CONSUMER-05` | `arbiter:consumer:<repo>` | `pass` | All required downstream companion PRs for the Lockstep-Group-UID are green and ready for parallel merge. | تمامی PRهای همراه مخازن مصرف‌کننده در گروه LOCKSTEP سبز و آماده ادغام موازی هستند. |
| `CONS-PASS` | `GOV-CONSUMER-05` | `arbiter:consumer:<repo>` | `pass` | No breaking downstream consumer contract delta detected. | تغییر ناسازگار در قرارداد مخازن مصرف‌کننده مشاهده نشد. |
| `TH-05` | `GOV-STAGE-11` | `arbiter:task-hub` | `veto` | Non-bot runtime bugfix PR on a Dokploy stage-enabled repository targeted `main` instead of `stage_branch` (`staging`) without `hotfix:emergency-main` or official promotion workflow. | PR رفع باگ اجرایی در مخزن Dokploy دارای `staging` به‌جای هدف گرفتن شاخه `staging` مستقیماً شاخه `main` را بدون برچسب اضطراری `hotfix:emergency-main` هدف گرفته است. |
| `AUD-05` | `GOV-STAGE-11` | `arbiter:audit-engine` | `veto` | Official stage-to-main promotion PR (`staging -> main` or isolated `promote/<TASK-UID> -> main`) lacks verified Stage CI or valid `<!-- METARANG-STAGE-K6-EVIDENCE {...} -->` (`thresholds_passed: true`, `unexpected_403: 0`, `unexpected_5xx: 0`, matching `staging` SHA). | PR رسمی ارتقا به `main` (`staging -> main` یا `promote/<TASK-UID> -> main`) فاقد تأییدیه CI شاخه `staging` یا شواهد معتبر `k6` (`METARANG-STAGE-K6-EVIDENCE` با صفر خطای 403/5xx) است. |
| `CI-05` | `GOV-STAGE-11` | `arbiter:ci-actions` | `veto` | Pre-merge Auth Contract Gate (`auth_contract_gate.py`) detected an auth/SSO/session contract violation (`AUTH-REDIRECT-EXACT`, `AUTH-COOKIE-PATH`, `AUTH-SILENT-CATCH`, or `AUTH-CITIZEN-ID-CASE`). | گیت پیش‌ادغام قرارداد احراز هویت (`CI-05`) تخلفی در منطق ریدایرکت، مسیر کوکی، بلعیدن خطای لاگین یا حساسیت حروف شناسه شهروندی کشف کرده است. |
| `RCA-INV-01` | `GOV-RCA-12` | `arbiter:task-hub` | `veto` | Zero-KV Budget invariant: RCA triage state MUST be persisted strictly in Git (`task-hub/ledger/rca-triage-ledger.json` and `rca-triage-cursor.json`) plus GitHub Issues/Milestones with `0` Cloudflare KV reads or writes. | ناورد بودجه صفر KV: وضعیت ریشه‌یابی و تریاژ باید صرفاً در Git (`ledger/rca-triage-ledger.json`) و ایشو/مایلستون‌های گیت‌هاب ذخیره شود با صفر خواندن/نوشتن Cloudflare KV. |
| `RCA-INV-02` | `GOV-RCA-12` | `arbiter:audit-engine` | `advisory` | No Silent Archival Drop invariant: cross-repo symptom recurrence across `legacy:archived`/closed and open issues auto-escalates with explicit `Supersedes:` historical linkage. | ناورد منع حذف خاموش آرشیو: تکرار نشانه‌های باگ در ایشوهای `legacy:archived`/بسته‌شده و ایشوهای باز به‌صورت خودکار با پیوند تاریخی `Supersedes:` تشدید می‌شود. |
| `RCA-INV-03` | `GOV-RCA-12` | `arbiter:repo-topology-code-graph` | `advisory` | Upstream-Before-Downstream LOCKSTEP and Repository Boundary Check: synthesized RCA tasks declare implicated upstream/downstream repos, existing-boundary vs `IDEA-RFC` new-repo decision, and non-regression guardrails. | ناورد تقدم بالادستی بر پایین‌دستی (LOCKSTEP) و مرز مخزن: هر تسک RCA مخازن درگیر، تصمیم مرز موجود در برابر `IDEA-RFC` و گاردهای عدم رگرسیون را مشخص می‌کند. |
| `RCA-INV-04` | `GOV-RCA-12` | `arbiter:task-hub` | `advisory` | Stage-First `GOV-STAGE-11` & Regression Gate Binding: runtime fixes on `dokploy_stage_enabled` repos schedule `M1: staging + CI-05` -> `M2: Dokploy Stage + k6 AUD-05` -> `M3: main Promotion & Reporter Verification Reply`. | ناورد اتصال اولویت staging (`GOV-STAGE-11`): رفع باگ‌های اجرایی در مخازن `dokploy_stage_enabled` در سه مایلستون `M1` تا `M3` زمان‌بندی شده و ایشوی گزارش‌دهنده تا ارتقای `main` باز می‌ماند. |
| `RCA-INV-05` | `GOV-RCA-12` | `arbiter:task-hub` | `veto` | Idempotent Anti-Spam & Bot-Issue Shield: skips un-pinged bot-dispatched `[SEC-*]`/`[ARCH-*]`/`[MR-*]` issues, caps escalations at `MAX_ESCALATIONS_PER_RUN = 3`, and enforces `<!-- METARANG-RCA-ID:<sha256> -->` deduplication with `0` duplicates. | ناورد ضداسپم و سپر ایشوهای رباتی: ایشوهای `[SEC-*]`/`[ARCH-*]`/`[MR-*]` بدون پیگیری انسانی رد می‌شوند، سقف `MAX_ESCALATIONS_PER_RUN = 3` اعمال شده و نشانگر `<!-- METARANG-RCA-ID:<sha256> -->` مانع هرگونه تکرار می‌شود. |
| `AE-MOD-01` | `GOV-MODULAR-07` | `arbiter:audit-engine` | `veto` | Modular LOC Ceiling: Apps Script `.gs` modules MUST stay `<= 140 LOC` and newly added operational scripts MUST stay `<= 300 LOC` unless decomposed into single-responsibility sub-modules. | سقف ماژولاریت خطوط کد: هر ماژول `.gs` حداکثر `140` خط و هر اسکریپت عملیاتی جدید حداکثر `300` خط مجاز است مگر آنکه به زیرماژول‌های تک‌مسئولیتی تفکیک شود. |
| `AE-HC-02` | `GOV-MODULAR-07` | `arbiter:audit-engine` | `veto` | Anti-Hardcode Guard: vetoes hardcoded org repo counts (`40`/`41`), static repo-slug arrays, or hardcoded sheet column maps placed outside `schema/`. | گارد ضدهاردکد: هرگونه عدد ثابت تعداد مخازن (`40`/`41`)، آرایه ایستا از اسلاگ مخازن یا نگاشت ثابت ستون‌های شیت خارج از `schema/` را وتو می‌کند. |
| `AE-ISO-03` | `GOV-MODULAR-07` | `arbiter:audit-engine` | `veto` | Single-Responsibility Blast-Radius Isolation: rejects monolithic multi-tab/multi-domain imperative script blocks lacking per-unit fault isolation. | ایزوله‌سازی شعاع انفجار و تک‌مسئولیتی: از ادغام چند دامنه یا چند تب در یک بلوک اجرایی یکپارچه بدون ایزوله‌سازی خطا جلوگیری می‌کند. |
| `AE-SIM-04` | `GOV-MODULAR-07` | `arbiter:audit-engine` | `veto` | Mandatory Node `vm` `SpreadsheetApp` Simulator Gate: every `.gs` or sheet-contract edit MUST be verified by a passing Node `vm` `SpreadsheetApp` simulator test suite. | الزام شبیه‌ساز `SpreadsheetApp` در Node `vm`: هرگونه ویرایش فایل‌های `.gs` یا قرارداد شیت نیازمند پاس شدن تست شبیه‌ساز `SpreadsheetApp` است. |
| `PRIV-01` | `GOV-PRIV-13` | `arbiter:ci-actions` | `veto` | Prohibits adding/granting `super_admin`/`super-admin`/`supper_admin`/`admin`/`root`/`owner`/`system_admin`/`panel_admin` panel privileges, JWT/OAuth admin claim injections, or hardcoded `HM-*`/email/user-ID privilege bypasses across `admin-panel` and all ecosystem panels (enforced in parity by `arbiter:ci-actions` and `arbiter:task-hub`). | ممنوعیت افزودن یا اعطای دسترسی `super_admin`/`admin`/`root`/`system_admin`، تزریق Claim ادمین در JWT/OAuth یا دور زدن مجوز با `HM-*`/ایمیل/شناسه هاردکدشده در `admin-panel` و تمامی پنل‌های متارنگ (اجرای هم‌تراز توسط `arbiter:ci-actions` و `arbiter:task-hub`). |
| `PRIV-02` | `GOV-PRIV-13` | `arbiter:ci-actions` | `veto` | Prohibits modifying user or citizen (`HM-*`) accounts or attaching roles/permissions in any database via SQL migrations, seeders (`DatabaseSeeder`), CLI commands (`php artisan`, `tinker`, `assignRole`, `syncRoles`, `givePermissionTo`, Go/Python CLI), ORM hooks, or raw SQL (`UPDATE users/citizens`, `INSERT INTO model_has_roles/role_user/admins/permissions`); read-only `401`/`403` authorization guards and isolated `tests/` mocks remain valid (enforced in parity by `arbiter:ci-actions` and `arbiter:task-hub`). | ممنوعیت تغییر حساب‌های کاربری یا شهروندی (`HM-*`) یا اتصال نقش/مجوز در دیتابیس از طریق مایگریشن SQL، سیدر (`DatabaseSeeder`)، دستورات CLI (`php artisan`، `tinker`، `assignRole`، `syncRoles`، `givePermissionTo`)، هوک ORM یا SQL خام؛ گاردهای فقط‌خواندنی `401`/`403` و موک‌های ایزوله `tests/` مجازند (اجرای هم‌تراز توسط `arbiter:ci-actions` و `arbiter:task-hub`). |
| `PRIV-03` | `GOV-PRIV-13` | `arbiter:task-hub` | `veto` | Prohibits bots (`BOT-1001`), AI agents, CI workflows, and MCP tools from executing any DB/CLI account or role mutation command, permanently locking identity/RBAC tables and admin guards out of autonomous modification. | ممنوعیت اجرای هرگونه دستور تغییر حساب یا نقش دیتابیسی/CLI توسط ربات‌ها (`BOT-1001`)، ایجنت‌های هوش مصنوعی، ورک‌فلوهای CI و ابزارهای MCP و قفل دائمی جداول هویت/RBAC و گاردهای ادمین در برابر تغییر خودکار. |
| `PRIV-04` | `GOV-PRIV-13` | `arbiter:task-hub` | `veto` | Mandates immediate `ZERO_OVERRIDE` block plus P0 Cyber-Security alert dispatch to Bale channel `5598386950` (`امنیت سایبری و دروازه امنیتی`) mentioning `[مدیریت گیت](uid:1296860573)` on any `PRIV-01..03` violation. | الزام مسدودسازی فوری `ZERO_OVERRIDE` به همراه ارسال هشدار P0 امنیت سایبری به کانال بله `5598386950` (`امنیت سایبری و دروازه امنیتی`) با منشن `[مدیریت گیت](uid:1296860573)` در صورت کشف هرگونه تخلف `PRIV-01..03`. |
