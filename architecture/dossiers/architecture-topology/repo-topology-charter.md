# Executive Architecture Charter — `WORLD-OF-METARANG/repo-topology` (`REPO-004`)

> **Governance Tier:** `Tier-0-Constitutional` · **Science Branch:** `architecture-topology` · **Execution Plane:** `AI-Governance-Specs`  
> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Readiness Score:** `97%` · **Baseline SHA:** `c0d510d55e0f1adcbfae1fe094567ced57c843f5`  
> **Charter Authority:** `WORLD-OF-METARANG/executive-specs` · **Parent Task:** `MR-README-00-INTEL-MESH` (`task-hub#100`)

---

## 1. Strategic Mandate & System Boundaries

`WORLD-OF-METARANG/repo-topology` (`REPO-004`, `AGPL-3.0-only`) is the constitutional macro-topology registry, per-repository DNA contract vault (`topology/dna/*.dna.json`), cross-repository edge graph (`topology/edges.json`, `104` edges validated by `schemas/edges.schema.json`), and Vault 3 host for canonical `AGENTS.md` / `GEMINI.md` guides. Four Python CLI scripts (`scripts/init_repo_list.py`, `scan_repo_batch.py`, `analyze_snapshots.py`, `distribute_dna_wave.py`, `402` LOC) maintain repository snapshots, infer dependency edges, and distribute DNA waves across the organization.

### Architectural Non-Negotiables
1. **Zero-Override Security Enforcement:** No inline SAST or secret-scanner suppressions, no `secrets: inherit`, strict LF line endings, and full 40-character Commit SHA pinning on every third-party GitHub Action.
2. **Cryptographic & Contract Integrity:** All security checks, hashes, and webhook verifications must use SHA-256 or stronger with constant-time comparisons, fail-closed defaults, and canonical serialization across Python and Node.js runtimes.
3. **Atomic-Lock Blast-Radius Control:** Breaking modifications affecting `task-hub`, `code-graph`, `ai-mcp-server`, `audit-engine`, `executive-specs` require pre-merge blast-radius verification via `WORLD-OF-METARANG/code-graph` and linked `task-hub` governance.
4. **7-Language & Bilingual Traceability:** Public documentation maintains full 7-locale parity (`en, fa, ar, ru, zh, tr, ja`) and bilingual task handoff (`docs/tasks/<TASK-UID>/README.md`).

---

## 2. Ground-Truth Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Baseline Measurement | Target Enterprise SLA | Status |
| :--- | :--- | :--- | :---: |
| **Source & Workflow Footprint** | `135` files (`490` source/workflow LOC, `11` symbols) | Clean source tree (zero `.pyc` binaries, modular code) | Clean tree |
| **Automated Test Coverage** | `0` test cases across `0` test file(s) (`0` LOC) | `>= 90%` branch & negative-path coverage | **Expansion Needed** |
| **Audit Readiness Score** | **`97%`** (`AUDIT-v2026.12.19-R3`) | `>= 95%` Constitutional Tier Target | Constitutional Target Met |
| **Security Findings Identified** | `5` verified findings (`4` Critical/High) | `0` Critical/High open findings | **Actionable Roadmap** |
| **Cross-Repo Contract Parity** | Audited against 40-repo topology & `ci-actions@v2` | `100%` 40-repo alignment | **Tracked in `task-hub`** |

---

## 3. Executive Remediation Directives

1. **Directive P0 (`MR-RT-01-FIX-SECRET-EXPR-AND-SHA256` · `MR-INFRA-03-CI`):** Fix `${{ secrets.GEMINI_API_KEY }}` and `ai-spec-gate.needs: [governance, security-gate]` in `metarang-core.yml`, and migrate `analyze_snapshots.py` from `hashlib.sha1` to `hashlib.sha256`. *Impact:* Restores CI secret integrity and eliminates Semgrep weak-hash violations.
2. **Directive P0 (`MR-RT-02-SYNC-40TH-REPO-AUDIT-ENGINE` · `MR-INFRA-02-TOPO`):** Add `audit-engine` (`REPO-040`) to `topology/repos.json`, `topology/state.json`, `topology/dna/audit-engine.dna.json`, `topology/dna/index.json`, `topology/snapshots/audit-engine.json`, and `topology/edges.json`, and load `ORG_REPOS` dynamically from `repos.json`. *Impact:* Closes the 39-to-40 repository synchronization drift across the mesh.
3. **Directive P0 (`MR-RT-03-FIX-REPOSITORIES-KEY-BUG` · `MR-INFRA-02-TOPO`):** Align `init_repo_list.py`, `scan_repo_batch.py`, and `analyze_snapshots.py` to read/write the canonical `repositories` key in `topology/repos.json` and remove hardcoded `D:/WORLD-OF-METARANG/`. *Impact:* Prevents silent registry corruption during batch topology scans.
4. **Directive P1 (`MR-RT-04-PYTEST-TOPOLOGY-VALIDATOR` · `MR-INFRA-02-TOPO`):** Add `tests/test_topology_integrity.py` enforcing `edges.schema.json`, 40/40 DNA/snapshot parity, zero orphan edges, and `analyze_snapshots.py` determinism. *Impact:* Establishes automated regression protection for Tier-0 topology.
5. **Directive P2 (`MR-RT-05-GRAPHQL-BATCH-SCANNER` · `EP-02-DNA`):** Replace per-file `gh api` loops with batched GitHub GraphQL queries and update `metarang.dna.json` (`has_agents_md: true`, `abi_json: 0`, verification commands). *Impact:* Cuts topology refresh latency by >10x and aligns DNA metadata.

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/repo-topology` (`REPO-004`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/repo-topology`** (`REPO-004` با مجوز `GNU AGPL-3.0`) رجیستری قانونی کلان‌توپولوژی سازمان، خزانه پرونده‌های `metarang.dna.json` مخازن، گراف ۱۰۴ یال وابستگی میان‌مخزنی (`topology/edges.json` با اسکیمای `schemas/edges.schema.json`) و خزانه سوم راهنماهای رسمی ایجنت‌ها (`AGENTS.md` و `GEMINI.md`) است. چهار اسکریپت پایتونی (`init_repo_list.py`، `scan_repo_batch.py`، `analyze_snapshots.py` و `distribute_dna_wave.py` مجموعاً ۴۰۲ خط کد) پایش اسنپ‌شات‌ها، استخراج یال‌های وابستگی و توزیع موجی فایل‌های DNA را انجام می‌دهند.

### فرامین اولویت‌دار معماری سازمانی
- **اولویت P0 (`MR-RT-01-FIX-SECRET-EXPR-AND-SHA256`):** Fix `${{ secrets.GEMINI_API_KEY }}` and `ai-spec-gate.needs: [governance, security-gate]` in `metarang-core.yml`, and migrate `analyze_snapshots.py` from `hashlib.sha1` to `hashlib.sha256`.
- **اولویت P0 (`MR-RT-02-SYNC-40TH-REPO-AUDIT-ENGINE`):** Add `audit-engine` (`REPO-040`) to `topology/repos.json`, `topology/state.json`, `topology/dna/audit-engine.dna.json`, `topology/dna/index.json`, `topology/snapshots/audit-engine.json`, and `topology/edges.json`, and load `ORG_REPOS` dynamically from `repos.json`.
- **اولویت P0 (`MR-RT-03-FIX-REPOSITORIES-KEY-BUG`):** Align `init_repo_list.py`, `scan_repo_batch.py`, and `analyze_snapshots.py` to read/write the canonical `repositories` key in `topology/repos.json` and remove hardcoded `D:/WORLD-OF-METARANG/`.
- **اولویت P1 (`MR-RT-04-PYTEST-TOPOLOGY-VALIDATOR`):** Add `tests/test_topology_integrity.py` enforcing `edges.schema.json`, 40/40 DNA/snapshot parity, zero orphan edges, and `analyze_snapshots.py` determinism.

</div>
