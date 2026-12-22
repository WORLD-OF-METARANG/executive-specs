<div dir="rtl" lang="ar-SA">

<!-- METARANG-7LANG-HEADER-START -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / executive-specs" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/executive-specs" />
  <meta itemprop="programmingLanguage" content="Markdown Architecture Specifications (ADR/RFC), JSON Schema (Draft 2020-12), GitHub Actions YAML" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="ar-SA" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![Org Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**اللغات الرسمية (7/7):** [English](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.ja.md)
> **الدور المعماري (`architecture-topology` · `REPO-008`):** المواصفات المعمارية التنفيذية الدستورية (`MCP V2` ثنائي النقاط)، دورة حياة `ADR/RFC` المرتبطة بـ `dao-governance`، دليل إعادة الهيكلة الآلي متعدد المستودعات والخزينة الرابعة للمواثيق.
<!-- METARANG-7LANG-HEADER-END -->

# عالم متارنغ (ميتافيرس الألوان) / `executive-specs` (`REPO-008`)

يُعد مستودع **`WORLD-OF-METARANG/executive-specs`** (`REPO-008` / المعرّف التشغيلي `REPO-035`، ترخيص `AGPL-3.0-only`) السلطة الدستورية من المستوى `Tier-0-Constitutional` لمواصفات **المعمارية التنفيذية** (`specs/MCP_V2_EXECUTIVE_SPEC.md` لبوابة Cloudflare Workers ثنائية النقاط `/mcp` و`/mcp/dev` لـ 100 مليون+ مستخدم) وسجلات القرارات المعمارية (`adr/ADR-0001-dao-governance-rfc-lifecycle.md` و`adr/TEMPLATE-ADR.md`) ودليل إعادة الهيكلة متعدد المستودعات (`playbooks/refactor-protocol.schema.json`)، فضلاً عن عمله بوصفه **الخزينة الرابعة للحوكمة** لمواثيق الفروع العلمية الثمانية في **عالم متارنغ (ميتافيرس الألوان)** بالتكامل مع **بوابة الدخول الموحد نفق الزمن (SSO)** و**بوابات الجودة والأمان الأربع `ci-actions@v2`** و**سجل نقاط الخبرة XP والسيرة الدولية**.

---

## ١. الدور المعماري والتصنيف الحوكمي رباعي الأبعاد (4D Governance Taxonomy)

جميع المقاييس أدناه موثّقة مباشرةً من الالتزام الأساسي `bb214b0ddf1d6a5fcce8432fb69631a2c32455d5` (`origin/main`) ولقطة `code-graph/snapshots/repos/executive-specs.symbols.json`.

| البُعد الحوكمي | القيمة الموثّقة من الشيفرة المصدرية (Ground-Truth) | مصدر الدليل |
| :--- | :--- | :--- |
| **معرّف واسم المستودع** | `REPO-008` / alias `REPO-035` · `WORLD-OF-METARANG/executive-specs` | `audit-engine/catalog/index-40-repos.json` |
| **البُعد ١ — الفرع العلمي** | `architecture-topology` | `catalog/index-40-repos.json` |
| **البُعد ٢ — مستوى التنفيذ (Execution Plane)** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **البُعد ٣ — مستوى الحرجية (Criticality Tier)** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **البُعد ٤ — إصدار التدقيق ونسبة الجاهزية** | `AUDIT-v2026.12.19-R3` · **`89%`** | `audit-engine` |
| **بصمة الالتزام الأساسي (`main`)** | `bb214b0ddf1d6a5fcce8432fb69631a2c32455d5` | `git rev-parse origin/main` |
| **الترخيص والملكية** | `AGPL-3.0-only` · `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `.github/CODEOWNERS` |
| **حجم الشيفرة والملفات** | **10** files (`0` `.pyc`) · **119** src/wf LOC (`119` total code LOC) | AST scan (`origin/main`) |
| **مجموعة الاختبارات الآلية** | **0** file(s) (`0` LOC, **0** tests) | `python3 -c "import json; s=json.load(open('playbooks/refactor-protocol.schema.json')); assert s['type']=='object' and 'ordered_waves' in s['required']; print('Schema OK')"` |
| **الرموز المفهرسة AST والعقود** | **2** symbols / services / workflows / schemas | `code-graph/snapshots/repos/executive-specs.symbols.json` |
| **أقران القفل الذري (Atomic-Lock Peers)** | `dao-governance`, `task-hub`, `ai-mcp-server`, `repo-topology`, `code-graph`, `audit-engine` | `repo-topology/topology/edges.json` |

---

## ٢. المعمارية العابرة للمستودعات ومخططات التدفق والتنفيذ

تعرض مخططات `mermaid` التالية الاعتماديات التشغيلية والعقود والحوكمة المستخرجة مباشرة من فرع `origin/main` وملف `repo-topology/topology/edges.json`.

### ٢.١ مخطط طوبولوجيا المستودعات ونطاق التأثير (Flowchart)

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

### ٢.٢ تسلسل التنفيذ التشغيلي الشامل (Sequence Diagram)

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

## ٣. تشريح الشيفرة المصدرية وجدول الرموز المصدّرة الكامل

جميع الوحدات الإنتاجية وسير العمل YAML وخدمات Protobuf ومخططات JSON في `origin/main` (`bb214b0ddf1d`) مفهرسة أدناه ومتزامنة في `code-graph/snapshots/repos/executive-specs.symbols.json`.

| مسار الملف | عدد الأسطر (LOC) | النوع | الرموز / الخدمات / المخططات المصدّرة |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 58 | `workflow` | `MetaRang Unified Governance & CI` |
| `playbooks/refactor-protocol.schema.json` | 61 | `json_schema` | `MetaRang Multi-Repo AI Refactor Plan` |

### ٣.١ المرجع الكامل للرموز المفهرسة (`2` رمزاً)

| اسم الرمز | النوع | الملف والسطر | التوقيع / التفاصيل |
| :--- | :--- | :--- | :--- |
| `.github/workflows/metarang-core.yml` | `workflow` | `.github/workflows/metarang-core.yml:1` | `MetaRang Unified Governance & CI` |
| `MetaRang Multi-Repo AI Refactor Plan` | `json_schema` | `playbooks/refactor-protocol.schema.json:1` | `—` |

---

## ٤. مصفوفة التحقق من العقود والمخططات وملفات ABI

توافق العقود العابرة للمستودعات الموثّق خلال مرحلة `stage2-arch` (`AUDIT-v2026.12.19-R3`) شاملاً بصمات SHA-256 وثوابت المخططات ومقتطف التحقق التنفيذي.

| خاصية العقد / القاعدة الموثّقة | القيمة الموثّقة من الشيفرة |
| :--- | :--- |
| `mcp_spec_version` | `2.0.0` |
| `mcp_endpoints` | `["/mcp (public edge-cached <50ms P99)", "/mcp/dev (private Service Binding RPC: CODE_GRAPH, BALE_ROUTER)"]` |
| `adr_count_on_main` | `1` |
| `adr_0001_lifecycle` | `dao-governance -> executive-specs (ADR) -> task-hub (Epic/Sub-Issues) -> ci-actions@v2` |
| `refactor_schema_required_fields` | `["epic_uid", "adr_id", "rollback_tag", "ordered_waves"]` |
| `refactor_schema_regex_bug` | `epic_uid pattern '^EP-[0-9]{2,}$' rejects live alphanumeric task-hub epics (EP-README-SYNC-00, EP-ORG-AUDIT-00, EP-ALN-00, EP-ENTRY-00)` |
| `repo_count_drift` | `All 4 Markdown specs aligned to dynamic 41 active repositories governed via `task-hub/schema/repo-registry.json`` |
| `ci_gate_count_drift` | `MULTI_REPO_AI_REFACTOR_PLAYBOOK.md cites 3 CI gates instead of 4 (omitting security-gate)` |

### ٤.١ مقتطف التحقق والتكامل القياسي

```bash
# Validate refactor-protocol.schema.json structure & required keys
python3 -c "import json; s=json.load(open('playbooks/refactor-protocol.schema.json')); assert s['type']=='object' and {'epic_uid','adr_id','rollback_tag','ordered_waves'}<=set(s['required']); print('Schema valid:', s['title'])"

# Demonstrate live alphanumeric Epic regex mismatch (finding SEC-ES-02)
python3 -c "import json,re; pat=json.load(open('playbooks/refactor-protocol.schema.json'))['properties']['epic_uid']['pattern']; print('Pattern:', pat, 'matches EP-02:', bool(re.match(pat,'EP-02')), 'matches EP-README-SYNC-00:', bool(re.match(pat,'EP-README-SYNC-00')))"
```

---

## ٥. أوامر التثبيت والمزامنة والبناء والاختبار الدقيقة

نفّذ الأوامر المحلية التالية قبل الالتزام أو فتح طلب سحب (Pull Request)، مع الحفاظ على نهايات الأسطر `LF` وعدم ترك ملفات `.pyc` ثنائية.

```bash
# 1. Clone repository
git clone https://github.com/WORLD-OF-METARANG/executive-specs.git
cd executive-specs

# 2. Validate JSON Schema & LF-only line endings
python3 -c "import json; json.load(open('playbooks/refactor-protocol.schema.json')); print('playbooks/refactor-protocol.schema.json OK')"
! grep -rU $'\r' adr/ playbooks/ specs/ README.md docs/i18n/ .github/
```

---

## ٦. مصفوفة متغيرات البيئة وتكوين وقت التشغيل

لا تلتزم أبداً بملفات `.env` أو المفاتيح الخاصة أو أسرار Webhook؛ اضبط الأسرار حصرياً عبر `wrangler secret put` أو أسرار GitHub Actions.

| المتغير / الربط (Binding) | النطاق | إلزامي | الغرض والقيد الأمني |
| :--- | :--- | :---: | :--- |
| `GEMINI_API_KEY` | GitHub Actions Secret | Yes | Passed to `ai-spec-gate` and `security-gate` (fix single-brace bug `${ secrets.GEMINI_API_KEY }` in `metarang-core.yml:55`). |
| Runtime secrets | None on `origin/main` | No | Declarative Markdown + JSON Schema constitutional vault; zero runtime secrets required. |

---

## ٧. حوكمة بوابات الجودة والأمان الأربع `ci-actions@v2` ونتائج التدقيق النشطة

يخضع كل طلب سحب للبوابات الإلزامية الأربع في `WORLD-OF-METARANG/ci-actions@v2` (`governance` و`auto-ci` و`security-gate` و`ai-spec-gate`) التي تفرض توقيع DCO (`git commit -s`)، والالتزامات القياسية، ومعرّف المواطن (`Citizen-ID`)، وتثبيت إجراءات GitHub ببصمة 40 محرفاً، ونهايات `LF`، وتجزئة SHA-256، ومنع أي استثناءات مضمّنة للماسحات الأمنية.

| طبقة البوابة | سير العمل المستدعى | نطاق الإنفاذ والتحقق |
| :--- | :--- | :--- |
| **الطبقة ١ — الحوكمة (Governance)** | `reusable-pr-governance.yml@v2` | التحقق من عنوان Conventional Commit ومعرّف `Citizen-ID` (`HM-*`) وتوقيع DCO (`Signed-off-by`) ومعرّف `Task-UID` وربط القضية الفرعية في `task-hub`. |
| **الطبقة ٢ — التكامل التلقائي (Auto-CI)** | `reusable-auto-ci.yml@v2` | اكتشاف المكدس التقني (Python / Node.js / Go / Solidity / JSON / YAML)، وتشغيل اختبارات الوحدة والتحقق من سلامة المخططات. |
| **الطبقة ٣ — بوابة الأمان (Security Gate)** | `reusable-security-gate.yml@v2` | فحص الأسرار عبر Gitleaks والتحليل الساكن Semgrep SAST (إلزام SHA-256 ومنع الاستثناءات المضمّنة) وفحص Trivy واختبار الفريق الأحمر بالذكاء الاصطناعي. |
| **الطبقة ٤ — بوابة مواصفات AI الصارمة** | `reusable-ai-spec-gate.yml@v2` | تدقيق الامتثال المعماري عبر Gemini مقابل معايير قبول القضية الفرعية بترتيب تسلسلي (`needs: [governance, security-gate]`). |

### ٧.١ نتائج التدقيق الأمني وانحراف العقود وCI (`AUDIT-v2026.12.19-R3`)

| معرّف النتيجة | الخطورة | الموقع في الشيفرة | الملاحظة الجنائية الموثّقة |
| :--- | :---: | :--- | :--- |
| **SEC-ES-01** | **CRITICAL** | `.github/workflows/metarang-core.yml:34, 55` | `security-gate` passes malformed single-brace `GEMINI_API_KEY: ${ secrets.GEMINI_API_KEY }` instead of `${{ secrets.GEMINI_API_KEY }}`, silently disabling AI Redteam secret injection; `ai-spec-gate` also omits `security-gate` from `needs:`. |
| **SEC-ES-02** | **HIGH** | `playbooks/refactor-protocol.schema.json:15-58` | `epic_uid` regex `^EP-[0-9]{2,}$` rejects all real alphanumeric `task-hub` epics (`EP-README-SYNC-00`, `EP-ORG-AUDIT-00`, `EP-ALN-00`, `EP-ENTRY-00`, `EP-NEXT-QA-00`); schema also omits `additionalProperties: false`, `citizen_id` pattern (`^HM-[0-9]+$`), and non-empty `verification_commands` (`minItems: 1`). |
| **SEC-ES-03** | **MEDIUM** | `README.md, adr/ADR-0001-dao-governance-rfc-lifecycle.md, playbooks/MULTI_REPO_AI_REFACTOR_PLAYBOOK.md, specs/MCP_V2_EXECUTIVE_SPEC.md` | Resolved: all 4 constitutional specifications aligned to the dynamic 41 active repositories governed via `task-hub/schema/repo-registry.json`, and `MULTI_REPO_AI_REFACTOR_PLAYBOOK.md:10` references `3` CI gates instead of the mandatory `4` Zero-Override `ci-actions@v2` gates. |
| **SEC-ES-04** | **MEDIUM** | `Repository root (missing AGENTS.md, GEMINI.md, metarang.dna.json, tests/)` | Root `AGENTS.md`, `GEMINI.md`, `metarang.dna.json`, and automated JSON Schema / ADR lint tests (`tests/`) are absent on `origin/main`; catalog ID `REPO-008` aliases operational ID `REPO-035`. |
| **SEC-ES-05** | **LOW** | `adr/ADR-0001-dao-governance-rfc-lifecycle.md:12` | References legacy `METARANG-HUB-META v2.1.0` while live `task-hub` templates and epics operate on `v2.2.0` / `v2.3.0`. |

---

## ٨. سير عمل `task-hub` القائم على القضايا وتخصيص XP والخزائن الحوكمية الخمس

تُمنع الالتزامات المباشرة على الفرع `main`. يبدأ كل تعديل هندسي بقضية معتمدة في `WORLD-OF-METARANG/task-hub`، تُربط بقضية فرعية في المستودع قبل دفع الفرع، وتُسوّى نقاط XP الموثّقة تلقائياً في **سجل نقاط الخبرة XP والسيرة الدولية** بعد الدمج.

١. أنشئ أو تحقّق من القضية الفرعية للمستودع، وعيّن المنفّذ، واربطها بالملحمة الأب في `WORLD-OF-METARANG/task-hub` عبر GitHub Sub-Issues API **قبل** دفع أي فرع.
٢. نفّذ التغييرات على فرع مخصّص (`feat/...` أو `fix/...`)، وشغّل الاختبارات المحلية دون توليد `.pyc`، وتحقّق من نهايات الأسطر `LF`.
٣. وقّع كل التزام بـ `git commit -s` (DCO) وفق Conventional Commits مع تضمين `(TASK-UID)`، واذكر `Task-UID` و`Citizen-ID` و`Closes WORLD-OF-METARANG/executive-specs#<issue>` في وصف طلب السحب.
٤. اجتز بوابات `ci-actions@v2` الأربع (0 أخطاء و0 معلّق) لتسوية نقاط الخبرة (`S_final = S_task × Q_exec`) تلقائياً في **سجل نقاط الخبرة XP والسيرة الدولية**.

### ٨.١ خارطة طريق التطوير ذات الأولوية في `task-hub`

| الأولوية | معرّف المهمة المقترح | الملحمة الأب | المخرجات ومعايير القبول | الأثر المؤسسي |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-ES-01-FIX-SECRET-EXPR-AND-GATE-ORDER` | `MR-INFRA-03-CI` | Fix `${{ secrets.GEMINI_API_KEY }}` and `ai-spec-gate.needs: [governance, security-gate]` in `.github/workflows/metarang-core.yml`. | Restores Zero-Override AI Redteam and sequential Gemini queueing. |
| **P0** | `MR-ES-02-SCHEMA-V2-ALPHANUM-EPICS` | `EP-02-SPECS` | Upgrade `playbooks/refactor-protocol.schema.json` to `epic_uid` pattern `^EP-[A-Z0-9-]+$`, add `citizen_id` (`^HM-[0-9]+$`), `additionalProperties: false`, and `minItems: 1` on `ordered_waves` & `verification_commands`. | Makes refactor schema compatible with all live `task-hub` epics. |
| **P1** | `MR-ES-03-SYNC-40-REPOS-AND-4-GATES` | `EP-02-SPECS` | Completed: updated all 4 constitutional docs to reflect the dynamic 41 active repositories governed via `task-hub/schema/repo-registry.json`, `4` mandatory `ci-actions@v2` gates, and `METARANG-HUB-META v2.3.0`. | Eliminates constitutional documentation drift across vaults. |
| **P1** | `MR-ES-04-JSON-SCHEMA-TEST-SUITE` | `EP-02-SPECS` | Add `tests/test_executive_specs.py` validating `refactor-protocol.schema.json` (positive + negative fixtures) and ADR metadata consistency. | Raises audit readiness from `89%` to `97%+`. |
| **P2** | `MR-ES-05-MCP-V2-SLA-K6-ANNEX` | `EP-02-SPECS` | Add formal `<50ms` P99 cache-TTL, rate-limit, and Service Binding timeout annex to `specs/MCP_V2_EXECUTIVE_SPEC.md` and commit root `AGENTS.md` + `metarang.dna.json`. | Turns hyperscale SLA targets into enforceable runtime budgets. |

### ٨.٢ الأرشيف الجنائي المتزامن عبر الخزائن الخمس

| الخزينة الحوكمية | المستودع والفرع | مسار الملف المؤرشف |
| :--- | :--- | :--- |
| **Vault 1 — `audit-engine`** | `feat/forensic-catalog-stages` (`PR #10`) | `catalog/architecture-topology/executive-specs/FORENSIC_DOSSIER.md` & `technical-analysis.json` |
| **Vault 2 — `code-graph`** | `feat/mr-readme-00-intel-mesh` (`PR #8`) | `snapshots/repos/executive-specs.symbols.json` |
| **Vault 3 — `repo-topology`** | `feat/mr-readme-00-intel-mesh` (`PR #7`) | `topology/agents-guides/executive-specs.GEMINI.md` |
| **Vault 4 — `executive-specs`** | `feat/mr-readme-00-intel-mesh` (`PR #4`) | `architecture/dossiers/architecture-topology/executive-specs-charter.md` |
| **Vault 5 — `metarang-media`** | `feat/mr-readme-00-intel-mesh` (`PR #109`) | `geo-dossiers/executive-specs.md` |

---

<!-- METARANG-GOV-GRAPH:START -->
## مخطط الحوكمة الحي وطوبولوجيا المستودعات وجدول البيانات المركزي

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **الدور المعماري والطبقة:** `executive-specs` · `core` / `executive-architecture-rfcs` (`ci_profile: governance-specs`) — Living Governance Constitution, ratified domain parameters (B2-01..12) & ADRs | قانون اساسی زنده حاکمیتی، پارامترهای مصوب معماری و ADRهای متارنگ
- **مسار التسليم GOV-STAGE-11:** مسار قياسي محكوم بالبوابات `PR -> main` (`dokploy_stage_enabled: false`)
- **مستودعات مستوى التحكم الحوكمي:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [الدستور الحي `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **المزودون الأعلى (Upstream):** [`dao-governance`](https://github.com/WORLD-OF-METARANG/dao-governance) · [`shared-contracts`](https://github.com/WORLD-OF-METARANG/shared-contracts) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **المستهلكون الأدنى (أقران `LOCKSTEP`):** لا يوجد (عقدة مستقلة أو مستوى تحكم)
- **الخوارزميات الأساسية المسجلة (`GOV-ALGO-10`):** [`ALG-AI-09`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/scripts/render_constitution_digest.py#L22-L100) (render_digest) · [السجل المركزي](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **جدول Google المركزي ذو 10 علامات تبويب (روابط مباشرة للتعليق):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->

</div>
