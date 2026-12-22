<div dir="rtl" lang="fa-IR">

<!-- METARANG-7LANG-HEADER-START -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / executive-specs" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/executive-specs" />
  <meta itemprop="programmingLanguage" content="Markdown Architecture Specifications (ADR/RFC), JSON Schema (Draft 2020-12), GitHub Actions YAML" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="fa-IR" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![Org Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**زبان‌های رسمی (۷/۷):** [English](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.ja.md)
> **نقش معماری (`architecture-topology` · `REPO-008`):** مشخصات اجرایی معماری قانونی (`MCP V2` دواندپوینتی)، چرخه حیات `ADR/RFC` متصل به `dao-governance`، دستورالعمل ماشین‌خوان بازآرایی چندمخزنی AI و خزانه چهارم منشورهای معماری.
<!-- METARANG-7LANG-HEADER-END -->

# متاورس رنگ (متارنگ) / `executive-specs` (`REPO-008`)

مخزن **`WORLD-OF-METARANG/executive-specs`** (`REPO-008` / شناسه عملیاتی `REPO-035` با مجوز `AGPL-3.0-only`) مرجع قانونی سطح `Tier-0-Constitutional` برای **مشخصات اجرایی معماری** (`specs/MCP_V2_EXECUTIVE_SPEC.md` شامل معماری دواندپوینتی `/mcp` و `/mcp/dev` کلودفلر برای بیش از ۱۰۰ میلیون شهروند)، **سوابق تصمیمات معماری** (`adr/ADR-0001-dao-governance-rfc-lifecycle.md` و `adr/TEMPLATE-ADR.md`) و **دستورالعمل ماشین‌خوان بازآرایی چندمخزنی AI** (`playbooks/refactor-protocol.schema.json`) است و هم‌زمان به عنوان **خزانه چهارم حاکمیت** میزبان منشورهای اجرایی ۸ شاخه علمی در **متاورس رنگ (متارنگ)** در پیوند با **احراز هویت یکپارچه تونل زمان (SSO)**، **دروازه‌های چهارگانه بدون استثنای `ci-actions@v2`** و **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** می‌باشد.

---

## ۱. نقش معماری و طبقه‌بندی حاکمیتی چهاربعدی (4D Governance Taxonomy)

تمامی شاخص‌های جدول زیر مستقیماً از کامیت پایه `bb214b0ddf1d6a5fcce8432fb69631a2c32455d5` (`origin/main`) و اسنپ‌شات `code-graph/snapshots/repos/executive-specs.symbols.json` راستی‌آزمایی شده‌اند.

| بُعد حاکمیتی | مقدار تأییدشده از کد منبع (Ground-Truth) | منبع شواهد |
| :--- | :--- | :--- |
| **شناسه و اسلاگ مخزن** | `REPO-008` / alias `REPO-035` · `WORLD-OF-METARANG/executive-specs` | `audit-engine/catalog/index-40-repos.json` |
| **بُعد ۱ — شاخه علمی** | `architecture-topology` | `catalog/index-40-repos.json` |
| **بُعد ۲ — صفحه اجرا (Execution Plane)** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **بُعد ۳ — سطح بحرانیت (Criticality Tier)** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **بُعد ۴ — نسخه ممیزی و امتیاز آمادگی** | `AUDIT-v2026.12.19-R3` · **`89%`** | `audit-engine` |
| **هش کامیت پایه (`main`)** | `bb214b0ddf1d6a5fcce8432fb69631a2c32455d5` | `git rev-parse origin/main` |
| **مجوز و مالکیت کد** | `AGPL-3.0-only` · `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `.github/CODEOWNERS` |
| **ابعاد کدبیس و فایل‌ها** | **10** files (`0` `.pyc`) · **119** src/wf LOC (`119` total code LOC) | AST scan (`origin/main`) |
| **مجموعه آزمون‌های خودکار** | **0** file(s) (`0` LOC, **0** tests) | `python3 -c "import json; s=json.load(open('playbooks/refactor-protocol.schema.json')); assert s['type']=='object' and 'ordered_waves' in s['required']; print('Schema OK')"` |
| **نمادهای استخراج‌شده AST و قراردادها** | **2** symbols / services / workflows / schemas | `code-graph/snapshots/repos/executive-specs.symbols.json` |
| **همتایان قفل اتمی (Atomic-Lock Peers)** | `dao-governance`, `task-hub`, `ai-mcp-server`, `repo-topology`, `code-graph`, `audit-engine` | `repo-topology/topology/edges.json` |

---

## ۲. معماری میان‌مخزنی و نمودارهای جریان اجرا

نمودارهای `mermaid` زیر وابستگی‌های واقعی زمان اجرا، قراردادهای بین‌مخزنی و مسیرهای حاکمیتی مستخرج از شاخه `origin/main` و `repo-topology/topology/edges.json` را نمایش می‌دهند.

### ۲.۱ نمودار توپولوژی میان‌مخزنی و شعاع انفجار (Flowchart)

```mermaid
flowchart LR
    subgraph DAO["Public Deliberation"]
        DG["dao-governance\n(ImpactEngineDO & Public RFCs)"]
    end

    subgraph Specs["executive-specs (Tier-0 · REPO-008 / Alias REPO-035)"]
        ADR["adr/ADR-0001 & TEMPLATE-ADR.md"]
        MCP["specs/MCP_V2_EXECUTIVE_SPEC.md\n(/mcp & /mcp/dev Dual-Endpoint)"]
        PB["playbooks/MULTI_REPO_AI_REFACTOR_PLAYBOOK.md\n+ refactor-protocol.schema.json"]
        V4["Vault 4: architecture/\nMASTER_ARCHITECTURE_INDEX.md\n& dossiers/<branch>/*-charter.md"]
    end

    subgraph Exec["Execution & Enforcement"]
        HUB["task-hub (Dependency-Locked Epics)"]
        AIMCP["ai-mcp-server (Cloudflare Workers)"]
        CG["code-graph (CodeGraphRPC)"]
        CI["ci-actions@v2 (4 Zero-Override Gates)"]
    end

    DG --> ADR --> HUB --> CI
    MCP --> AIMCP --> CG
    PB --> HUB
    V4 -.->|"Executive Charters"| HUB
```

### ۲.۲ نمودار توالی اجرایی سرتاسری (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    participant DAO as dao-governance (Public RFC)
    participant ES as executive-specs (ADR + Refactor Schema)
    participant Hub as task-hub (Epic & Sub-Issues)
    participant AI as Gemini CLI / Antigravity
    participant CI as ci-actions@v2 (4 Hard Gates)

    DAO->>ES: Approve breaking architectural proposal -> codify ADR-XXXX
    ES->>ES: Validate multi-repo refactor plan against refactor-protocol.schema.json
    ES->>Hub: Materialize dependency-locked Epic & ordered wave sub-issues
    AI->>ES: Read 6-step Playbook + target metarang.dna.json & code-graph blast radius
    AI->>CI: Execute Contract -> SDK -> Consumer waves & pass all 4 CI gates
    CI-->>Hub: Settle verified XP & update Vault 4 charter scorecards
```

---

## ۳. کالبدشکافی کدبیس و جدول کامل نمادهای استخراج‌شده

تمامی ماژول‌های عملیاتی، ورک‌فلوهای YAML، سرویس‌های Protobuf و اسکیماهای JSON روی شاخه `origin/main` (`bb214b0ddf1d`) در جداول زیر و فایل `code-graph/snapshots/repos/executive-specs.symbols.json` ثبت شده‌اند.

| مسیر فایل | خطوط کد (LOC) | نوع | نمادها / سرویس‌ها / اسکیماهای صادرشده |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 58 | `workflow` | `MetaRang Unified Governance & CI` |
| `playbooks/refactor-protocol.schema.json` | 61 | `json_schema` | `MetaRang Multi-Repo AI Refactor Plan` |

### ۳.۱ مرجع کامل نمادهای ایندکس‌شده (`2` نماد)

| نام نماد | نوع | فایل منبع و خط | امضا / جزئیات |
| :--- | :--- | :--- | :--- |
| `.github/workflows/metarang-core.yml` | `workflow` | `.github/workflows/metarang-core.yml:1` | `MetaRang Unified Governance & CI` |
| `MetaRang Multi-Repo AI Refactor Plan` | `json_schema` | `playbooks/refactor-protocol.schema.json:1` | `—` |

---

## ۴. ماتریس راستی‌آزمایی قراردادها، اسکیماها و ABIها

هم‌ترازی قراردادهای میان‌مخزنی تأییدشده در مرحله `stage2-arch` (`AUDIT-v2026.12.19-R3`) شامل هش‌های SHA-256، قفل‌های اسکیما و دستورالعمل اجرایی اعتبارسنجی.

| ویژگی قرارداد / قاعده حاکمیتی | مقدار واقعی راستی‌آزمایی‌شده |
| :--- | :--- |
| `mcp_spec_version` | `2.0.0` |
| `mcp_endpoints` | `["/mcp (public edge-cached <50ms P99)", "/mcp/dev (private Service Binding RPC: CODE_GRAPH, BALE_ROUTER)"]` |
| `adr_count_on_main` | `1` |
| `adr_0001_lifecycle` | `dao-governance -> executive-specs (ADR) -> task-hub (Epic/Sub-Issues) -> ci-actions@v2` |
| `refactor_schema_required_fields` | `["epic_uid", "adr_id", "rollback_tag", "ordered_waves"]` |
| `refactor_schema_regex_bug` | `epic_uid pattern '^EP-[0-9]{2,}$' rejects live alphanumeric task-hub epics (EP-README-SYNC-00, EP-ORG-AUDIT-00, EP-ALN-00, EP-ENTRY-00)` |
| `repo_count_drift` | `All 4 Markdown specs aligned to dynamic 41 active repositories governed via `task-hub/schema/repo-registry.json`` |
| `ci_gate_count_drift` | `MULTI_REPO_AI_REFACTOR_PLAYBOOK.md cites 3 CI gates instead of 4 (omitting security-gate)` |

### ۴.۱ نمونه کد و دستور استاندارد اعتبارسنجی و یکپارچه‌سازی

```bash
# Validate refactor-protocol.schema.json structure & required keys
python3 -c "import json; s=json.load(open('playbooks/refactor-protocol.schema.json')); assert s['type']=='object' and {'epic_uid','adr_id','rollback_tag','ordered_waves'}<=set(s['required']); print('Schema valid:', s['title'])"

# Demonstrate live alphanumeric Epic regex mismatch (finding SEC-ES-02)
python3 -c "import json,re; pat=json.load(open('playbooks/refactor-protocol.schema.json'))['properties']['epic_uid']['pattern']; print('Pattern:', pat, 'matches EP-02:', bool(re.match(pat,'EP-02')), 'matches EP-README-SYNC-00:', bool(re.match(pat,'EP-README-SYNC-00')))"
```

---

## ۵. دستورات دقیق نصب، همگام‌سازی، ساخت و اجرای تست‌ها

پیش از ثبت کامیت یا ارسال Pull Request، دستورات زیر را به‌صورت محلی اجرا کنید. تمامی فایل‌ها باید پایان خط `LF` داشته باشند و هیچ فایل باینری `.pyc` ردیابی‌نشده باقی نماند.

```bash
# 1. Clone repository
git clone https://github.com/WORLD-OF-METARANG/executive-specs.git
cd executive-specs

# 2. Validate JSON Schema & LF-only line endings
python3 -c "import json; json.load(open('playbooks/refactor-protocol.schema.json')); print('playbooks/refactor-protocol.schema.json OK')"
! grep -rU $'\r' adr/ playbooks/ specs/ README.md docs/i18n/ .github/
```

---

## ۶. ماتریس متغیرهای محیطی و پیکربندی زمان اجرا

هرگز فایل‌های `.env`، کلیدهای خصوصی یا رمزهای Webhook را کامیت نکنید. تمامی اسرار اجرایی منحصراً از طریق `wrangler secret put` یا Secrets گیت‌هاب تنظیم می‌شوند.

| متغیر / اتصال (Binding) | دامنه اجرا | الزامی | کاربرد و الزام امنیتی |
| :--- | :--- | :---: | :--- |
| `GEMINI_API_KEY` | GitHub Actions Secret | Yes | Passed to `ai-spec-gate` and `security-gate` (fix single-brace bug `${ secrets.GEMINI_API_KEY }` in `metarang-core.yml:55`). |
| Runtime secrets | None on `origin/main` | No | Declarative Markdown + JSON Schema constitutional vault; zero runtime secrets required. |

---

## ۷. حاکمیت چهاردروازه‌ای بدون استثنای `ci-actions@v2` و یافته‌های فعال ممیزی

هر Pull Request مشمول چهار دروازه اجباری `WORLD-OF-METARANG/ci-actions@v2` (`governance`، `auto-ci`، `security-gate`، `ai-spec-gate`) است که امضای DCO (`git commit -s`)، کامیت استاندارد، شناسه شهروندی (`Citizen-ID`)، پین ۴۰-کاراکتری SHA اکشن‌ها، پایان خط LF، هش SHA-256 و ممنوعیت کامل دور زدن اسکنرهای امنیتی را اعمال می‌کنند.

| لایه دروازه | ورک‌فلو فراخوانی‌شده | دامنه کنترل و اعتبارسنجی |
| :--- | :--- | :--- |
| **لایه ۱ — حاکمیت (Governance)** | `reusable-pr-governance.yml@v2` | اعتبارسنجی عنوان Conventional Commit، شناسه `Citizen-ID` (`HM-*`)، امضای DCO (`Signed-off-by`)، شناسه `Task-UID` و اتصال به ساب‌ایشو در `task-hub`. |
| **لایه ۲ — آزمون خودکار (Auto-CI)** | `reusable-auto-ci.yml@v2` | تشخیص خودکار پشته (Python / Node.js / Go / Solidity / JSON / YAML)، اجرای آزمون‌های واحد و بررسی صحت ساختار JSON/Schema. |
| **لایه ۳ — دروازه امنیت (Security Gate)** | `reusable-security-gate.yml@v2` | اسکن اسرار با Gitleaks، تحلیل ایستای Semgrep SAST (الزام SHA-256 و صفر استثنای درون‌خطی)، اسکن وابستگی Trivy و تیم قرمز هوشمند (AI Redteam). |
| **لایه ۴ — دروازه سخت مشخصات AI** | `reusable-ai-spec-gate.yml@v2` | ممیزی انطباق معماری توسط Gemini بر اساس معیارهای پذیرش ساب‌ایشو با صف‌بندی ترتیبی (`needs: [governance, security-gate]`). |

### ۷.۱ یافته‌های تأییدشده امنیت، انحراف قرارداد و CI (`AUDIT-v2026.12.19-R3`)

| شناسه یافته | شدت | موقعیت دقیق در کد | مشاهده کالبدشکافی |
| :--- | :---: | :--- | :--- |
| **SEC-ES-01** | **CRITICAL** | `.github/workflows/metarang-core.yml:34, 55` | `security-gate` passes malformed single-brace `GEMINI_API_KEY: ${ secrets.GEMINI_API_KEY }` instead of `${{ secrets.GEMINI_API_KEY }}`, silently disabling AI Redteam secret injection; `ai-spec-gate` also omits `security-gate` from `needs:`. |
| **SEC-ES-02** | **HIGH** | `playbooks/refactor-protocol.schema.json:15-58` | `epic_uid` regex `^EP-[0-9]{2,}$` rejects all real alphanumeric `task-hub` epics (`EP-README-SYNC-00`, `EP-ORG-AUDIT-00`, `EP-ALN-00`, `EP-ENTRY-00`, `EP-NEXT-QA-00`); schema also omits `additionalProperties: false`, `citizen_id` pattern (`^HM-[0-9]+$`), and non-empty `verification_commands` (`minItems: 1`). |
| **SEC-ES-03** | **MEDIUM** | `README.md, adr/ADR-0001-dao-governance-rfc-lifecycle.md, playbooks/MULTI_REPO_AI_REFACTOR_PLAYBOOK.md, specs/MCP_V2_EXECUTIVE_SPEC.md` | Resolved: all 4 constitutional specifications aligned to the dynamic 41 active repositories governed via `task-hub/schema/repo-registry.json`, and `MULTI_REPO_AI_REFACTOR_PLAYBOOK.md:10` references `3` CI gates instead of the mandatory `4` Zero-Override `ci-actions@v2` gates. |
| **SEC-ES-04** | **MEDIUM** | `Repository root (missing AGENTS.md, GEMINI.md, metarang.dna.json, tests/)` | Root `AGENTS.md`, `GEMINI.md`, `metarang.dna.json`, and automated JSON Schema / ADR lint tests (`tests/`) are absent on `origin/main`; catalog ID `REPO-008` aliases operational ID `REPO-035`. |
| **SEC-ES-05** | **LOW** | `adr/ADR-0001-dao-governance-rfc-lifecycle.md:12` | References legacy `METARANG-HUB-META v2.1.0` while live `task-hub` templates and epics operate on `v2.2.0` / `v2.3.0`. |

---

## ۸. گردش‌کار ایشومحور `task-hub`، تخصیص XP و پنج خزانه حاکمیتی

کامیت مستقیم روی شاخه `main` ممنوع است. هر تغییر مهندسی از یک تسک مصوب در `WORLD-OF-METARANG/task-hub` آغاز می‌شود، پیش از Push شاخه به ساب‌ایشوی مخزن متصل می‌گردد و پس از مرج، امتیاز XP آن در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** ثبت می‌شود.

۱. پیش از Push هر شاخه جدید، ساب‌ایشوی مخزن را ایجاد یا تأیید کرده، به مجری تخصیص دهید و از طریق GitHub Sub-Issues API به اپیک والد در `WORLD-OF-METARANG/task-hub` متصل کنید.
۲. تغییرات را روی شاخه استاندارد (`feat/...` یا `fix/...`) پیاده‌سازی کنید، تست‌های محلی را بدون تولید `.pyc` اجرا نمایید و پایان خط LF را بررسی کنید.
۳. تمامی کامیت‌ها را با `git commit -s` (امضای DCO) و قالب Conventional Commits شامل `(TASK-UID)` ثبت کرده و در متن PR فیلدهای `Task-UID`، `Citizen-ID` و `Closes WORLD-OF-METARANG/executive-specs#<issue>` را درج نمایید.
۴. پس از پاس کامل هر ۴ دروازه `ci-actions@v2` (صفر خطا و صفر در انتظار)، امتیاز نهایی (`S_final = S_task × Q_exec`) به‌صورت خودکار در **دفترکل منصفانه امتیاز XP و رزومه بین‌المللی** تسویه می‌شود.

### ۸.۱ نقشه راه اولویت‌بندی‌شده تکامل مهندسی در `task-hub`

| اولویت | شناسه تسک پیشنهادی | اپیک والد | شرح تحویل‌دادنی و معیار پذیرش | اثر سازمانی |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-ES-01-FIX-SECRET-EXPR-AND-GATE-ORDER` | `MR-INFRA-03-CI` | Fix `${{ secrets.GEMINI_API_KEY }}` and `ai-spec-gate.needs: [governance, security-gate]` in `.github/workflows/metarang-core.yml`. | Restores Zero-Override AI Redteam and sequential Gemini queueing. |
| **P0** | `MR-ES-02-SCHEMA-V2-ALPHANUM-EPICS` | `EP-02-SPECS` | Upgrade `playbooks/refactor-protocol.schema.json` to `epic_uid` pattern `^EP-[A-Z0-9-]+$`, add `citizen_id` (`^HM-[0-9]+$`), `additionalProperties: false`, and `minItems: 1` on `ordered_waves` & `verification_commands`. | Makes refactor schema compatible with all live `task-hub` epics. |
| **P1** | `MR-ES-03-SYNC-40-REPOS-AND-4-GATES` | `EP-02-SPECS` | Completed: updated all 4 constitutional docs to reflect the dynamic 41 active repositories governed via `task-hub/schema/repo-registry.json`, `4` mandatory `ci-actions@v2` gates, and `METARANG-HUB-META v2.3.0`. | Eliminates constitutional documentation drift across vaults. |
| **P1** | `MR-ES-04-JSON-SCHEMA-TEST-SUITE` | `EP-02-SPECS` | Add `tests/test_executive_specs.py` validating `refactor-protocol.schema.json` (positive + negative fixtures) and ADR metadata consistency. | Raises audit readiness from `89%` to `97%+`. |
| **P2** | `MR-ES-05-MCP-V2-SLA-K6-ANNEX` | `EP-02-SPECS` | Add formal `<50ms` P99 cache-TTL, rate-limit, and Service Binding timeout annex to `specs/MCP_V2_EXECUTIVE_SPEC.md` and commit root `AGENTS.md` + `metarang.dna.json`. | Turns hyperscale SLA targets into enforceable runtime budgets. |

### ۸.۲ بایگانی همگام‌سازی‌شده پنج خزانه حاکمیتی

| خزانه حاکمیتی | مخزن و شاخه فعال | مسیر فایل بایگانی‌شده |
| :--- | :--- | :--- |
| **Vault 1 — `audit-engine`** | `feat/forensic-catalog-stages` (`PR #10`) | `catalog/architecture-topology/executive-specs/FORENSIC_DOSSIER.md` & `technical-analysis.json` |
| **Vault 2 — `code-graph`** | `feat/mr-readme-00-intel-mesh` (`PR #8`) | `snapshots/repos/executive-specs.symbols.json` |
| **Vault 3 — `repo-topology`** | `feat/mr-readme-00-intel-mesh` (`PR #7`) | `topology/agents-guides/executive-specs.GEMINI.md` |
| **Vault 4 — `executive-specs`** | `feat/mr-readme-00-intel-mesh` (`PR #4`) | `architecture/dossiers/architecture-topology/executive-specs-charter.md` |
| **Vault 5 — `metarang-media`** | `feat/mr-readme-00-intel-mesh` (`PR #109`) | `geo-dossiers/executive-specs.md` |

---

<!-- METARANG-GOV-GRAPH:START -->
## گراف زندهٔ حاکمیت، توپولوژی میان‌مخزنی و گوگل‌شیت مرکزی

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **نقش رسمی و لایهٔ معماری:** `executive-specs` · `core` / `executive-architecture-rfcs` (`ci_profile: governance-specs`) — Living Governance Constitution, ratified domain parameters (B2-01..12) & ADRs | قانون اساسی زنده حاکمیتی، پارامترهای مصوب معماری و ADRهای متارنگ
- **مسیر تحویل GOV-STAGE-11:** مسیر استاندارد `PR -> main` با گیت‌های حاکمیتی (`dokploy_stage_enabled: false`)
- **مخزن‌های صفحهٔ کنترل حاکمیت:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [قانون اساسی زنده `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **تأمین‌کنندگان بالادستی:** [`dao-governance`](https://github.com/WORLD-OF-METARANG/dao-governance) · [`shared-contracts`](https://github.com/WORLD-OF-METARANG/shared-contracts) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **مصرف‌کنندگان پایین‌دستی (همتایان `LOCKSTEP`):** ندارد (گره مستقل یا صفحهٔ کنترل)
- **الگوریتم‌های ثبت‌شدهٔ هسته (`GOV-ALGO-10`):** [`ALG-AI-09`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/scripts/render_constitution_digest.py#L22-L100) (render_digest) · [رجیستری مرکزی](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **گوگل‌شیت مرکزی ۱۰ تبه (لینک‌های مستقیم عمومی با سطح Commenter):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->

</div>
