<!-- METARANG-7LANG-HEADER-START -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / executive-specs" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/executive-specs" />
  <meta itemprop="programmingLanguage" content="Markdown Architecture Specifications (ADR/RFC), JSON Schema (Draft 2020-12), GitHub Actions YAML" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="ru-RU" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![Org Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Официальные языки (7/7):** [English](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.ja.md)
> **Архитектурная роль (`architecture-topology` · `REPO-008`):** Конституционные исполнительные архитектурные спецификации (двухэндпоинтный `MCP V2`), жизненный цикл `ADR/RFC` с `dao-governance`, плейбук мультирепозиторного ИИ-рефакторинга и Хранилище 4 уставов.
<!-- METARANG-7LANG-HEADER-END -->

# Метавселенная Метаранг / `executive-specs` (`REPO-008`)

Репозиторий **`WORLD-OF-METARANG/executive-specs`** (`REPO-008` / операционный псевдоним `REPO-035`, лицензия `AGPL-3.0-only`) — конституционный центр спецификаций уровня `Tier-0-Constitutional` для **исполнительной архитектуры** (`specs/MCP_V2_EXECUTIVE_SPEC.md` с двойным шлюзом `/mcp` и `/mcp/dev` на Cloudflare Workers для 100M+ граждан), **архитектурных решений ADR/RFC** (`adr/ADR-0001-dao-governance-rfc-lifecycle.md`, `adr/TEMPLATE-ADR.md`) и **машиночитаемого плейбука ИИ-рефакторинга** (`playbooks/refactor-protocol.schema.json`), выступающий также **Хранилищем управления 4** для уставов 8 научных ветвей **Метавселенной Метаранг** в связке с **Единым входом «Туннель времени» (SSO)**, **Четырьмя обязательными шлюзами `ci-actions@v2`** и **Реестром опыта XP и международного резюме**.

---

## 1. Архитектурная роль и 4D-таксономия управления

Все показатели ниже верифицированы напрямую по базовому коммиту `bb214b0ddf1d6a5fcce8432fb69631a2c32455d5` (`origin/main`) и снимку `code-graph/snapshots/repos/executive-specs.symbols.json`.

| Измерение управления | Верифицированное значение (Ground-Truth) | Источник доказательств |
| :--- | :--- | :--- |
| **ID и слаг репозитория** | `REPO-008` / alias `REPO-035` · `WORLD-OF-METARANG/executive-specs` | `audit-engine/catalog/index-40-repos.json` |
| **Измерение 1 — Научная ветвь** | `architecture-topology` | `catalog/index-40-repos.json` |
| **Измерение 2 — Плоскость исполнения** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **Измерение 3 — Уровень критичности** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **Измерение 4 — Версия аудита и готовность** | `AUDIT-v2026.12.19-R3` · **`89%`** | `audit-engine` |
| **Базовый SHA коммита (`main`)** | `bb214b0ddf1d6a5fcce8432fb69631a2c32455d5` | `git rev-parse origin/main` |
| **Лицензия и владение** | `AGPL-3.0-only` · `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `.github/CODEOWNERS` |
| **Объём кодовой базы** | **10** files (`0` `.pyc`) · **119** src/wf LOC (`119` total code LOC) | AST scan (`origin/main`) |
| **Набор автотестов** | **0** file(s) (`0` LOC, **0** tests) | `python3 -c "import json; s=json.load(open('playbooks/refactor-protocol.schema.json')); assert s['type']=='object' and 'ordered_waves' in s['required']; print('Schema OK')"` |
| **Проиндексированные AST / контрактные символы** | **2** symbols / services / workflows / schemas | `code-graph/snapshots/repos/executive-specs.symbols.json` |
| **Связанные узлы атомарной блокировки** | `dao-governance`, `task-hub`, `ai-mcp-server`, `repo-topology`, `code-graph`, `audit-engine` | `repo-topology/topology/edges.json` |

---

## 2. Межрепозиторная архитектура и потоки выполнения

Диаграммы `mermaid` ниже отражают фактические зависимости времени выполнения, контракты и контуры управления из `origin/main` и `repo-topology/topology/edges.json`.

### 2.1 Топология зависимостей и радиус поражения (Flowchart)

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

### 2.2 Сквозная последовательность выполнения (Sequence Diagram)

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

## 3. Анатомия кодовой базы и полная таблица экспортируемых символов

Каждый производственный модуль, workflow YAML, сервис Protobuf и JSON Schema из `origin/main` (`bb214b0ddf1d`) проиндексирован ниже и зеркалирован в `code-graph/snapshots/repos/executive-specs.symbols.json`.

| Путь к файлу | Строк (LOC) | Тип | Экспортируемые символы / сервисы / схемы |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 58 | `workflow` | `MetaRang Unified Governance & CI` |
| `playbooks/refactor-protocol.schema.json` | 61 | `json_schema` | `MetaRang Multi-Repo AI Refactor Plan` |

### 3.1 Полный справочник проиндексированных символов (`2`)

| Имя символа | Тип | Файл и строка | Сигнатура / описание |
| :--- | :--- | :--- | :--- |
| `.github/workflows/metarang-core.yml` | `workflow` | `.github/workflows/metarang-core.yml:1` | `MetaRang Unified Governance & CI` |
| `MetaRang Multi-Repo AI Refactor Plan` | `json_schema` | `playbooks/refactor-protocol.schema.json:1` | `—` |

---

## 4. Матрица верификации контрактов, схем и ABI

Сверка межрепозиторных контрактов, выполненная на этапе `stage2-arch` (`AUDIT-v2026.12.19-R3`), включая хэши SHA-256, инварианты схем и исполняемый фрагмент проверки.

| Свойство контракта / инвариант | Верифицированное значение |
| :--- | :--- |
| `mcp_spec_version` | `2.0.0` |
| `mcp_endpoints` | `["/mcp (public edge-cached <50ms P99)", "/mcp/dev (private Service Binding RPC: CODE_GRAPH, BALE_ROUTER)"]` |
| `adr_count_on_main` | `1` |
| `adr_0001_lifecycle` | `dao-governance -> executive-specs (ADR) -> task-hub (Epic/Sub-Issues) -> ci-actions@v2` |
| `refactor_schema_required_fields` | `["epic_uid", "adr_id", "rollback_tag", "ordered_waves"]` |
| `refactor_schema_regex_bug` | `epic_uid pattern '^EP-[0-9]{2,}$' rejects live alphanumeric task-hub epics (EP-README-SYNC-00, EP-ORG-AUDIT-00, EP-ALN-00, EP-ENTRY-00)` |
| `repo_count_drift` | `All 4 Markdown specs aligned to dynamic 41 active repositories governed via `task-hub/schema/repo-registry.json`` |
| `ci_gate_count_drift` | `MULTI_REPO_AI_REFACTOR_PLAYBOOK.md cites 3 CI gates instead of 4 (omitting security-gate)` |

### 4.1 Канонический фрагмент верификации и интеграции

```bash
# Validate refactor-protocol.schema.json structure & required keys
python3 -c "import json; s=json.load(open('playbooks/refactor-protocol.schema.json')); assert s['type']=='object' and {'epic_uid','adr_id','rollback_tag','ordered_waves'}<=set(s['required']); print('Schema valid:', s['title'])"

# Demonstrate live alphanumeric Epic regex mismatch (finding SEC-ES-02)
python3 -c "import json,re; pat=json.load(open('playbooks/refactor-protocol.schema.json'))['properties']['epic_uid']['pattern']; print('Pattern:', pat, 'matches EP-02:', bool(re.match(pat,'EP-02')), 'matches EP-README-SYNC-00:', bool(re.match(pat,'EP-README-SYNC-00')))"
```

---

## 5. Точные команды установки, синхронизации, сборки и тестирования

Запускайте эти локальные команды перед коммитом или открытием Pull Request. Все файлы обязаны использовать переводы строк `LF` и не оставлять неотслеживаемых `.pyc`.

```bash
# 1. Clone repository
git clone https://github.com/WORLD-OF-METARANG/executive-specs.git
cd executive-specs

# 2. Validate JSON Schema & LF-only line endings
python3 -c "import json; json.load(open('playbooks/refactor-protocol.schema.json')); print('playbooks/refactor-protocol.schema.json OK')"
! grep -rU $'\r' adr/ playbooks/ specs/ README.md docs/i18n/ .github/
```

---

## 6. Матрица переменных окружения и конфигурации среды

Никогда не коммитьте `.env`, приватные ключи или секреты вебхуков. Настраивайте секреты исключительно через `wrangler secret put` или GitHub Actions Secrets.

| Переменная / привязка | Область | Обязательно | Назначение и ограничение безопасности |
| :--- | :--- | :---: | :--- |
| `GEMINI_API_KEY` | GitHub Actions Secret | Yes | Passed to `ai-spec-gate` and `security-gate` (fix single-brace bug `${ secrets.GEMINI_API_KEY }` in `metarang-core.yml:55`). |
| Runtime secrets | None on `origin/main` | No | Declarative Markdown + JSON Schema constitutional vault; zero runtime secrets required. |

---

## 7. Четыре обязательных шлюза `ci-actions@v2` и активные находки аудита

Каждый Pull Request проходит четыре обязательных шлюза `WORLD-OF-METARANG/ci-actions@v2` (`governance`, `auto-ci`, `security-gate`, `ai-spec-gate`), обеспечивающих DCO (`git commit -s`), Conventional Commits, `Citizen-ID`, фиксацию Actions по 40-символьному SHA, LF, SHA-256 и полный запрет встроенных исключений сканеров.

| Слой шлюза | Вызываемый workflow | Область контроля |
| :--- | :--- | :--- |
| **Слой 1 — Управление (Governance)** | `reusable-pr-governance.yml@v2` | Проверка заголовка Conventional Commit, `Citizen-ID` (`HM-*`), подписи DCO (`Signed-off-by`), `Task-UID` и связанной подзадачи `task-hub`. |
| **Слой 2 — Авто-CI (Auto-CI)** | `reusable-auto-ci.yml@v2` | Определение стека (Python / Node.js / Go / Solidity / JSON / YAML), запуск модульных тестов и валидация JSON/схем. |
| **Слой 3 — Шлюз безопасности (Security Gate)** | `reusable-security-gate.yml@v2` | Поиск секретов Gitleaks, SAST Semgrep (обязательный SHA-256, ноль встроенных подавлений), сканер Trivy и AI Redteam. |
| **Слой 4 — Жёсткий AI-шлюз спецификаций** | `reusable-ai-spec-gate.yml@v2` | Архитектурный аудит Gemini по критериям приёмки подзадачи с последовательной очередью (`needs: [governance, security-gate]`). |

### 7.1 Подтверждённые находки безопасности, дрейфа и CI (`AUDIT-v2026.12.19-R3`)

| ID находки | Критичность | Расположение | Криминалистическое наблюдение |
| :--- | :---: | :--- | :--- |
| **SEC-ES-01** | **CRITICAL** | `.github/workflows/metarang-core.yml:34, 55` | `security-gate` passes malformed single-brace `GEMINI_API_KEY: ${ secrets.GEMINI_API_KEY }` instead of `${{ secrets.GEMINI_API_KEY }}`, silently disabling AI Redteam secret injection; `ai-spec-gate` also omits `security-gate` from `needs:`. |
| **SEC-ES-02** | **HIGH** | `playbooks/refactor-protocol.schema.json:15-58` | `epic_uid` regex `^EP-[0-9]{2,}$` rejects all real alphanumeric `task-hub` epics (`EP-README-SYNC-00`, `EP-ORG-AUDIT-00`, `EP-ALN-00`, `EP-ENTRY-00`, `EP-NEXT-QA-00`); schema also omits `additionalProperties: false`, `citizen_id` pattern (`^HM-[0-9]+$`), and non-empty `verification_commands` (`minItems: 1`). |
| **SEC-ES-03** | **MEDIUM** | `README.md, adr/ADR-0001-dao-governance-rfc-lifecycle.md, playbooks/MULTI_REPO_AI_REFACTOR_PLAYBOOK.md, specs/MCP_V2_EXECUTIVE_SPEC.md` | Resolved: all 4 constitutional specifications aligned to the dynamic 41 active repositories governed via `task-hub/schema/repo-registry.json`, and `MULTI_REPO_AI_REFACTOR_PLAYBOOK.md:10` references `3` CI gates instead of the mandatory `4` Zero-Override `ci-actions@v2` gates. |
| **SEC-ES-04** | **MEDIUM** | `Repository root (missing AGENTS.md, GEMINI.md, metarang.dna.json, tests/)` | Root `AGENTS.md`, `GEMINI.md`, `metarang.dna.json`, and automated JSON Schema / ADR lint tests (`tests/`) are absent on `origin/main`; catalog ID `REPO-008` aliases operational ID `REPO-035`. |
| **SEC-ES-05** | **LOW** | `adr/ADR-0001-dao-governance-rfc-lifecycle.md:12` | References legacy `METARANG-HUB-META v2.1.0` while live `task-hub` templates and epics operate on `v2.2.0` / `v2.3.0`. |

---

## 8. Процесс Issue-First в `task-hub`, начисление XP и пять хранилищ управления

Прямые коммиты в `main` запрещены. Любое инженерное изменение начинается с утверждённой задачи в `WORLD-OF-METARANG/task-hub`, привязывается к подзадаче репозитория до push ветки и после слияния автоматически начисляет XP в **Реестр опыта XP и международного резюме**.

1. Создайте или проверьте подзадачу репозитория, назначьте исполнителя и свяжите её с родительским эпиком `WORLD-OF-METARANG/task-hub` через GitHub Sub-Issues API **до** push любой ветки.
2. Внесите изменения в тематической ветке (`feat/...` или `fix/...`), прогоните локальные тесты без генерации `.pyc` и убедитесь в наличии только LF.
3. Подпишите каждый коммит `git commit -s` (DCO) в формате Conventional Commits с указанием `(TASK-UID)`, а в описании PR укажите `Task-UID`, `Citizen-ID` и `Closes WORLD-OF-METARANG/executive-specs#<issue>`.
4. Пройдите все 4 шлюза `ci-actions@v2` (`0 fail`, `0 pending`), чтобы верифицированный XP (`S_final = S_task × Q_exec`) автоматически зафиксировался в **Реестре опыта XP и международного резюме**.

### 8.1 Приоритетная дорожная карта развития в `task-hub`

| Приоритет | Предлагаемый Task-UID | Родительский эпик | Результат и критерии приёмки | Ожидаемый эффект |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-ES-01-FIX-SECRET-EXPR-AND-GATE-ORDER` | `MR-INFRA-03-CI` | Fix `${{ secrets.GEMINI_API_KEY }}` and `ai-spec-gate.needs: [governance, security-gate]` in `.github/workflows/metarang-core.yml`. | Restores Zero-Override AI Redteam and sequential Gemini queueing. |
| **P0** | `MR-ES-02-SCHEMA-V2-ALPHANUM-EPICS` | `EP-02-SPECS` | Upgrade `playbooks/refactor-protocol.schema.json` to `epic_uid` pattern `^EP-[A-Z0-9-]+$`, add `citizen_id` (`^HM-[0-9]+$`), `additionalProperties: false`, and `minItems: 1` on `ordered_waves` & `verification_commands`. | Makes refactor schema compatible with all live `task-hub` epics. |
| **P1** | `MR-ES-03-SYNC-40-REPOS-AND-4-GATES` | `EP-02-SPECS` | Completed: updated all 4 constitutional docs to reflect the dynamic 41 active repositories governed via `task-hub/schema/repo-registry.json`, `4` mandatory `ci-actions@v2` gates, and `METARANG-HUB-META v2.3.0`. | Eliminates constitutional documentation drift across vaults. |
| **P1** | `MR-ES-04-JSON-SCHEMA-TEST-SUITE` | `EP-02-SPECS` | Add `tests/test_executive_specs.py` validating `refactor-protocol.schema.json` (positive + negative fixtures) and ADR metadata consistency. | Raises audit readiness from `89%` to `97%+`. |
| **P2** | `MR-ES-05-MCP-V2-SLA-K6-ANNEX` | `EP-02-SPECS` | Add formal `<50ms` P99 cache-TTL, rate-limit, and Service Binding timeout annex to `specs/MCP_V2_EXECUTIVE_SPEC.md` and commit root `AGENTS.md` + `metarang.dna.json`. | Turns hyperscale SLA targets into enforceable runtime budgets. |

### 8.2 Синхронизированный архив пяти хранилищ управления

| Хранилище управления | Репозиторий и ветка | Путь к синхронизированному артефакту |
| :--- | :--- | :--- |
| **Vault 1 — `audit-engine`** | `feat/forensic-catalog-stages` (`PR #10`) | `catalog/architecture-topology/executive-specs/FORENSIC_DOSSIER.md` & `technical-analysis.json` |
| **Vault 2 — `code-graph`** | `feat/mr-readme-00-intel-mesh` (`PR #8`) | `snapshots/repos/executive-specs.symbols.json` |
| **Vault 3 — `repo-topology`** | `feat/mr-readme-00-intel-mesh` (`PR #7`) | `topology/agents-guides/executive-specs.GEMINI.md` |
| **Vault 4 — `executive-specs`** | `feat/mr-readme-00-intel-mesh` (`PR #4`) | `architecture/dossiers/architecture-topology/executive-specs-charter.md` |
| **Vault 5 — `metarang-media`** | `feat/mr-readme-00-intel-mesh` (`PR #109`) | `geo-dossiers/executive-specs.md` |

---

<!-- METARANG-GOV-GRAPH:START -->
## Живой граф управления, межрепозиторной топологии и Master Sheet

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **Каноническая роль и слой:** `executive-specs` · `core` / `executive-architecture-rfcs` (`ci_profile: governance-specs`) — Living Governance Constitution, ratified domain parameters (B2-01..12) & ADRs | قانون اساسی زنده حاکمیتی، پارامترهای مصوب معماری و ADRهای متارنگ
- **Маршрут доставки GOV-STAGE-11:** Стандартный защищённый `PR -> main` (`dokploy_stage_enabled: false`)
- **Репозитории плоскости управления:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [Живая Конституция `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **Поставщики вверх по потоку (Upstream):** [`dao-governance`](https://github.com/WORLD-OF-METARANG/dao-governance) · [`shared-contracts`](https://github.com/WORLD-OF-METARANG/shared-contracts) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **Потребители вниз по потоку (`LOCKSTEP`):** Нет (независимый узел)
- **Каталогизированные алгоритмы ядра (`GOV-ALGO-10`):** [`ALG-AI-09`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/scripts/render_constitution_digest.py#L22-L100) (render_digest) · [Центральный реестр](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **Единая таблица Master Google Sheet (10 вкладок, публичные ссылки):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
