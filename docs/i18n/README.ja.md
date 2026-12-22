<!-- METARANG-7LANG-HEADER-START -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / executive-specs" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/executive-specs" />
  <meta itemprop="programmingLanguage" content="Markdown Architecture Specifications (ADR/RFC), JSON Schema (Draft 2020-12), GitHub Actions YAML" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="ja-JP" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![Org Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**公式言語 (7/7):** [English](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/docs/i18n/README.ja.md)
> **アーキテクチャ役割 (`architecture-topology` · `REPO-008`):** 憲法的エグゼクティブアーキテクチャ仕様（デュアルエンドポイント `MCP V2`）、`dao-governance` 連動 `ADR/RFC` ライフサイクル、機械可読マルチリポジトリ AI リファクタ手順書、および第4保管庫憲章。
<!-- METARANG-7LANG-HEADER-END -->

# Metarang オープンソースメタバース / `executive-specs` (`REPO-008`)

**`WORLD-OF-METARANG/executive-specs`** (`REPO-008` / 運用エイリアス `REPO-035`, `AGPL-3.0-only`) は、**Metarang オープンソースメタバース** の `Tier-0-Constitutional` 層における憲法的仕様保管庫であり、1億人超規模の **MCP V2 デュアルエンドポイント仕様**（`specs/MCP_V2_EXECUTIVE_SPEC.md`：`/mcp` および `/mcp/dev` Cloudflare Workers RPC ゲートウェイ）、**アーキテクチャ決定記録（ADR/RFC）**（`adr/ADR-0001`・`TEMPLATE-ADR.md`）、および **機械可読マルチリポジトリ AI リファクタ手順書**（`playbooks/refactor-protocol.schema.json`）を規定するとともに、**第4ガバナンス保管庫**として8科学ブランチの憲章を管理し、**タイムトンネル統合認証 (Time-Tunnel SSO)**・**`ci-actions@v2` 4段階ゼロオーバーライド品質ゲート**・**XP貢献台帳および国際エンジニア実績** と連動します。

---

## 1. アーキテクチャ役割および 4D ガバナンス分類体系

以下のすべての指標は、ベースラインコミット `bb214b0ddf1d6a5fcce8432fb69631a2c32455d5` (`origin/main`) および `code-graph/snapshots/repos/executive-specs.symbols.json` から直接検証されています。

| ガバナンス次元 | ソースコード検証済みの値 (Ground-Truth) | 根拠ソース |
| :--- | :--- | :--- |
| **リポジトリ ID・スラッグ** | `REPO-008` / alias `REPO-035` · `WORLD-OF-METARANG/executive-specs` | `audit-engine/catalog/index-40-repos.json` |
| **次元 1 — 科学ブランチ** | `architecture-topology` | `catalog/index-40-repos.json` |
| **次元 2 — 実行プレーン** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **次元 3 — 重要度ティア** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **次元 4 — 監査バージョン・準備度スコア** | `AUDIT-v2026.12.19-R3` · **`89%`** | `audit-engine` |
| **ベースライン Commit SHA (`main`)** | `bb214b0ddf1d6a5fcce8432fb69631a2c32455d5` | `git rev-parse origin/main` |
| **ライセンス・コード所有者** | `AGPL-3.0-only` · `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `.github/CODEOWNERS` |
| **コードベース規模** | **10** files (`0` `.pyc`) · **119** src/wf LOC (`119` total code LOC) | AST scan (`origin/main`) |
| **自動テストスイート** | **0** file(s) (`0` LOC, **0** tests) | `python3 -c "import json; s=json.load(open('playbooks/refactor-protocol.schema.json')); assert s['type']=='object' and 'ordered_waves' in s['required']; print('Schema OK')"` |
| **インデックス済み AST・契約シンボル数** | **2** symbols / services / workflows / schemas | `code-graph/snapshots/repos/executive-specs.symbols.json` |
| **アトミックロック連携ピア** | `dao-governance`, `task-hub`, `ai-mcp-server`, `repo-topology`, `code-graph`, `audit-engine` | `repo-topology/topology/edges.json` |

---

## 2. リポジトリ間アーキテクチャおよび実行フロー

以下の `mermaid` 図は、`origin/main` の実ソースファイルおよび `repo-topology/topology/edges.json` に基づくランタイム・契約・ガバナンス依存関係を示します。

### 2.1 リポジトリ間トポロジ・影響範囲フローチャート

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

### 2.2 エンドツーエンド運用シーケンス図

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

## 3. コードベース解剖およびエクスポートシンボル完全一覧

`origin/main` (`bb214b0ddf1d`) 上のすべての本番モジュール、YAML ワークフロー、Protobuf サービス、JSON Schema を以下に網羅し、`code-graph/snapshots/repos/executive-specs.symbols.json` に同期しています。

| ファイルパス | 行数 (LOC) | 種別 | エクスポートシンボル / サービス / スキーマ |
| :--- | :---: | :--- | :--- |
| `.github/workflows/metarang-core.yml` | 58 | `workflow` | `MetaRang Unified Governance & CI` |
| `playbooks/refactor-protocol.schema.json` | 61 | `json_schema` | `MetaRang Multi-Repo AI Refactor Plan` |

### 3.1 インデックス済みシンボル完全リファレンス（全 `2` 件）

| シンボル名 | 種別 | ソースファイル・行番号 | シグネチャ / 詳細 |
| :--- | :--- | :--- | :--- |
| `.github/workflows/metarang-core.yml` | `workflow` | `.github/workflows/metarang-core.yml:1` | `MetaRang Unified Governance & CI` |
| `MetaRang Multi-Repo AI Refactor Plan` | `json_schema` | `playbooks/refactor-protocol.schema.json:1` | `—` |

---

## 4. 契約・スキーマ・ABI 検証マトリクスと統合スニペット

`stage2-arch` (`AUDIT-v2026.12.19-R3`) において検証されたリポジトリ間契約整合性、SHA-256 ダイジェスト、スキーマ不変条件、および実行可能な検証コマンド。

| 検証済み契約プロパティ / 不変条件 | ソースコード検証済みの値 |
| :--- | :--- |
| `mcp_spec_version` | `2.0.0` |
| `mcp_endpoints` | `["/mcp (public edge-cached <50ms P99)", "/mcp/dev (private Service Binding RPC: CODE_GRAPH, BALE_ROUTER)"]` |
| `adr_count_on_main` | `1` |
| `adr_0001_lifecycle` | `dao-governance -> executive-specs (ADR) -> task-hub (Epic/Sub-Issues) -> ci-actions@v2` |
| `refactor_schema_required_fields` | `["epic_uid", "adr_id", "rollback_tag", "ordered_waves"]` |
| `refactor_schema_regex_bug` | `epic_uid pattern '^EP-[0-9]{2,}$' rejects live alphanumeric task-hub epics (EP-README-SYNC-00, EP-ORG-AUDIT-00, EP-ALN-00, EP-ENTRY-00)` |
| `repo_count_drift` | `All 4 Markdown specs aligned to dynamic 41 active repositories governed via `task-hub/schema/repo-registry.json`` |
| `ci_gate_count_drift` | `MULTI_REPO_AI_REFACTOR_PLAYBOOK.md cites 3 CI gates instead of 4 (omitting security-gate)` |

### 4.1 標準検証および統合スニペット

```bash
# Validate refactor-protocol.schema.json structure & required keys
python3 -c "import json; s=json.load(open('playbooks/refactor-protocol.schema.json')); assert s['type']=='object' and {'epic_uid','adr_id','rollback_tag','ordered_waves'}<=set(s['required']); print('Schema valid:', s['title'])"

# Demonstrate live alphanumeric Epic regex mismatch (finding SEC-ES-02)
python3 -c "import json,re; pat=json.load(open('playbooks/refactor-protocol.schema.json'))['properties']['epic_uid']['pattern']; print('Pattern:', pat, 'matches EP-02:', bool(re.match(pat,'EP-02')), 'matches EP-README-SYNC-00:', bool(re.match(pat,'EP-README-SYNC-00')))"
```

---

## 5. 正確なインストール・同期・ビルド・テストコマンド

コミットまたは Pull Request 作成前に以下の検証済みローカルコマンドを実行してください。すべてのファイルは `LF` 改行のみを使用し、未追跡の `.pyc` を残さないでください。

```bash
# 1. Clone repository
git clone https://github.com/WORLD-OF-METARANG/executive-specs.git
cd executive-specs

# 2. Validate JSON Schema & LF-only line endings
python3 -c "import json; json.load(open('playbooks/refactor-protocol.schema.json')); print('playbooks/refactor-protocol.schema.json OK')"
! grep -rU $'\r' adr/ playbooks/ specs/ README.md docs/i18n/ .github/
```

---

## 6. 環境変数およびランタイム構成マトリクス

`.env` ファイル、秘密鍵、Webhook シークレットを絶対にコミットしないでください。機密情報は `wrangler secret put` または GitHub Actions Secrets のみで設定します。

| 変数 / バインディング | スコープ | 必須 | 用途およびセキュリティ制約 |
| :--- | :--- | :---: | :--- |
| `GEMINI_API_KEY` | GitHub Actions Secret | Yes | Passed to `ai-spec-gate` and `security-gate` (fix single-brace bug `${ secrets.GEMINI_API_KEY }` in `metarang-core.yml:55`). |
| Runtime secrets | None on `origin/main` | No | Declarative Markdown + JSON Schema constitutional vault; zero runtime secrets required. |

---

## 7. `ci-actions@v2` 4段階ゼロオーバーライド品質ゲートと現行監査所見

すべての Pull Request は `WORLD-OF-METARANG/ci-actions@v2` の4つの必須ゲート（`governance`、`auto-ci`、`security-gate`、`ai-spec-gate`）によって統制され、DCO (`git commit -s`)、Conventional Commits、`Citizen-ID`、40文字 Commit SHA 固定、LF 改行、SHA-256 ハッシュ、インライン除外禁止を強制します。

| ゲート層 | 呼び出しワークフロー | 強制検証範囲 |
| :--- | :--- | :--- |
| **層 1 — ガバナンス (Governance)** | `reusable-pr-governance.yml@v2` | Conventional Commit タイトル、`Citizen-ID` (`HM-*`)、DCO `Signed-off-by`、`Task-UID`、`task-hub` サブイシュー連携の検証。 |
| **層 2 — 自動 CI (Auto-CI)** | `reusable-auto-ci.yml@v2` | スタック自動判定（Python / Node.js / Go / Solidity / JSON / YAML）、単体テストおよび JSON/スキーマ構文検証。 |
| **層 3 — セキュリティゲート (Security Gate)** | `reusable-security-gate.yml@v2` | Gitleaks 機密検出、Semgrep SAST（SHA-256 必須・インライン除外禁止）、Trivy 依存脆弱性スキャン、AI Redteam 監査。 |
| **層 4 — AI 仕様ハードゲート** | `reusable-ai-spec-gate.yml@v2` | 直列キュー（`needs: [governance, security-gate]`）によるサブイシュー受入基準に対する Gemini アーキテクチャ準拠監査。 |

### 7.1 確認済みセキュリティ・契約ドリフト・CI 所見 (`AUDIT-v2026.12.19-R3`)

| 所見 ID | 深刻度 | ソース箇所 | フォレンジック所見 |
| :--- | :---: | :--- | :--- |
| **SEC-ES-01** | **CRITICAL** | `.github/workflows/metarang-core.yml:34, 55` | `security-gate` passes malformed single-brace `GEMINI_API_KEY: ${ secrets.GEMINI_API_KEY }` instead of `${{ secrets.GEMINI_API_KEY }}`, silently disabling AI Redteam secret injection; `ai-spec-gate` also omits `security-gate` from `needs:`. |
| **SEC-ES-02** | **HIGH** | `playbooks/refactor-protocol.schema.json:15-58` | `epic_uid` regex `^EP-[0-9]{2,}$` rejects all real alphanumeric `task-hub` epics (`EP-README-SYNC-00`, `EP-ORG-AUDIT-00`, `EP-ALN-00`, `EP-ENTRY-00`, `EP-NEXT-QA-00`); schema also omits `additionalProperties: false`, `citizen_id` pattern (`^HM-[0-9]+$`), and non-empty `verification_commands` (`minItems: 1`). |
| **SEC-ES-03** | **MEDIUM** | `README.md, adr/ADR-0001-dao-governance-rfc-lifecycle.md, playbooks/MULTI_REPO_AI_REFACTOR_PLAYBOOK.md, specs/MCP_V2_EXECUTIVE_SPEC.md` | Resolved: all 4 constitutional specifications aligned to the dynamic 41 active repositories governed via `task-hub/schema/repo-registry.json`, and `MULTI_REPO_AI_REFACTOR_PLAYBOOK.md:10` references `3` CI gates instead of the mandatory `4` Zero-Override `ci-actions@v2` gates. |
| **SEC-ES-04** | **MEDIUM** | `Repository root (missing AGENTS.md, GEMINI.md, metarang.dna.json, tests/)` | Root `AGENTS.md`, `GEMINI.md`, `metarang.dna.json`, and automated JSON Schema / ADR lint tests (`tests/`) are absent on `origin/main`; catalog ID `REPO-008` aliases operational ID `REPO-035`. |
| **SEC-ES-05** | **LOW** | `adr/ADR-0001-dao-governance-rfc-lifecycle.md:12` | References legacy `METARANG-HUB-META v2.1.0` while live `task-hub` templates and epics operate on `v2.2.0` / `v2.3.0`. |

---

## 8. `task-hub` イシュー優先ワークフロー、XP 付与および5大ガバナンス保管庫

`main` ブランチへの直接コミットは禁止されています。すべての変更は `WORLD-OF-METARANG/task-hub` の承認済みタスクから開始し、ブランチ push 前にサブイシューを紐付け、マージ後に認証済み XP を **XP貢献台帳および国際エンジニア実績** へ自動計上します。

1. ブランチを push する**前**にリポジトリのサブイシューを作成・確認し、担当者を割り当て、GitHub Sub-Issues API で `WORLD-OF-METARANG/task-hub` の親エピックに紐付けます。
2. 専用ブランチ（`feat/...` または `fix/...`）で実装し、`.pyc` を残さずローカルテストを実行し、LF 改行のみであることを確認します。
3. すべてのコミットに `git commit -s` (DCO) と `(TASK-UID)` 付き Conventional Commits を適用し、PR 本文に `Task-UID`、`Citizen-ID`、`Closes WORLD-OF-METARANG/executive-specs#<issue>` を明記します。
4. 4つすべての `ci-actions@v2` ゲートを `0 fail`・`0 pending` で通過させ、認証済み XP（`S_final = S_task × Q_exec`）を **XP貢献台帳および国際エンジニア実績** へ自動計上します。

### 8.1 `task-hub` 優先改善ロードマップ

| 優先度 | 提案 Task-UID | 親エピック | 成果物および受入基準 | 期待効果 |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-ES-01-FIX-SECRET-EXPR-AND-GATE-ORDER` | `MR-INFRA-03-CI` | Fix `${{ secrets.GEMINI_API_KEY }}` and `ai-spec-gate.needs: [governance, security-gate]` in `.github/workflows/metarang-core.yml`. | Restores Zero-Override AI Redteam and sequential Gemini queueing. |
| **P0** | `MR-ES-02-SCHEMA-V2-ALPHANUM-EPICS` | `EP-02-SPECS` | Upgrade `playbooks/refactor-protocol.schema.json` to `epic_uid` pattern `^EP-[A-Z0-9-]+$`, add `citizen_id` (`^HM-[0-9]+$`), `additionalProperties: false`, and `minItems: 1` on `ordered_waves` & `verification_commands`. | Makes refactor schema compatible with all live `task-hub` epics. |
| **P1** | `MR-ES-03-SYNC-40-REPOS-AND-4-GATES` | `EP-02-SPECS` | Completed: updated all 4 constitutional docs to reflect the dynamic 41 active repositories governed via `task-hub/schema/repo-registry.json`, `4` mandatory `ci-actions@v2` gates, and `METARANG-HUB-META v2.3.0`. | Eliminates constitutional documentation drift across vaults. |
| **P1** | `MR-ES-04-JSON-SCHEMA-TEST-SUITE` | `EP-02-SPECS` | Add `tests/test_executive_specs.py` validating `refactor-protocol.schema.json` (positive + negative fixtures) and ADR metadata consistency. | Raises audit readiness from `89%` to `97%+`. |
| **P2** | `MR-ES-05-MCP-V2-SLA-K6-ANNEX` | `EP-02-SPECS` | Add formal `<50ms` P99 cache-TTL, rate-limit, and Service Binding timeout annex to `specs/MCP_V2_EXECUTIVE_SPEC.md` and commit root `AGENTS.md` + `metarang.dna.json`. | Turns hyperscale SLA targets into enforceable runtime budgets. |

### 8.2 5大ガバナンス保管庫 同期アーカイブ

| ガバナンス保管庫 | リポジトリおよびブランチ | 同期アーカイブパス |
| :--- | :--- | :--- |
| **Vault 1 — `audit-engine`** | `feat/forensic-catalog-stages` (`PR #10`) | `catalog/architecture-topology/executive-specs/FORENSIC_DOSSIER.md` & `technical-analysis.json` |
| **Vault 2 — `code-graph`** | `feat/mr-readme-00-intel-mesh` (`PR #8`) | `snapshots/repos/executive-specs.symbols.json` |
| **Vault 3 — `repo-topology`** | `feat/mr-readme-00-intel-mesh` (`PR #7`) | `topology/agents-guides/executive-specs.GEMINI.md` |
| **Vault 4 — `executive-specs`** | `feat/mr-readme-00-intel-mesh` (`PR #4`) | `architecture/dossiers/architecture-topology/executive-specs-charter.md` |
| **Vault 5 — `metarang-media`** | `feat/mr-readme-00-intel-mesh` (`PR #109`) | `geo-dossiers/executive-specs.md` |

---

<!-- METARANG-GOV-GRAPH:START -->
## ライブ・ガバナンス、リポジトリ間トポロジー＆マスターシート・グラフ

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **標準ロールとアーキテクチャ層:** `executive-specs` · `core` / `executive-architecture-rfcs` (`ci_profile: governance-specs`) — Living Governance Constitution, ratified domain parameters (B2-01..12) & ADRs | قانون اساسی زنده حاکمیتی، پارامترهای مصوب معماری و ADRهای متارنگ
- **GOV-STAGE-11 デリバリー経路:** 標準ガバナンス保護 `PR -> main` (`dokploy_stage_enabled: false`)
- **ガバナンス制御プレーン:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [リビング憲法 `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **上流プロバイダー:** [`dao-governance`](https://github.com/WORLD-OF-METARANG/dao-governance) · [`shared-contracts`](https://github.com/WORLD-OF-METARANG/shared-contracts) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **下流コンシューマー（`LOCKSTEP` ピア）:** なし（独立ノード）
- **登録済みコアアルゴリズム（`GOV-ALGO-10`）:** [`ALG-AI-09`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/scripts/render_constitution_digest.py#L22-L100) (render_digest) · [中央レジストリ](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **ライブ 10 タブ Master Google Sheet（公開コメント権限ディープリンク）:** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
