# Executive Architecture Charter — `WORLD-OF-METARANG/ai-npc-engine` (`REPO-039`)

> **Governance Tier:** `Tier-2-Core-Domain` · **Science Branch:** `ai-mcp-graph` · **Execution Plane:** `Backend-Go-Laravel`  
> **Audit Baseline:** `AUDIT-v2026.12.19-R3` · **Readiness Score:** `77%` · **Baseline SHA:** `d65cf3925e49a8708623a0b87eb704a528ff9e1d`  
> **Charter Authority:** `WORLD-OF-METARANG/executive-specs` · **Parent Task:** `MR-README-00-INTEL-MESH` (`task-hub#100`)

---

## 1. Strategic Mandate & System Boundaries

`WORLD-OF-METARANG/ai-npc-engine` (`REPO-039`, `AGPL-3.0-only`) is the dual-architecture real-time conversational AI NPC voice-avatar backend (`Whisper STT -> Ollama/FAISS RAG LLM -> Coqui VITS TTS -> optional FreeVC/WavLM Voice Conversion`) serving **WORLD-OF-METARANG** 3D citizens. It pairs a modern LiveKit WebRTC control plane (`AgentAPI/` + `realtime_agent/worker.py` emitting `metarang.events.v1` + FastAPI `stt`/`llm` microservices) with legacy Django HTTP/WebSocket apps (`LLM/`, `STT/`, `TTS/`, `VC/`, `UnityWebSocketClient.cs`) across `298` tracked files (`16` committed `.pyc` binaries, `10,777` source/workflow LOC, `18` automated tests).

### Architectural Non-Negotiables
1. **Zero-Override Security Enforcement:** No inline SAST or secret-scanner suppressions, no `secrets: inherit`, strict LF line endings, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), and full 40-character Commit SHA pinning on every third-party GitHub Action.
2. **Fail-Closed Auth, Prompt-Injection & Deserialization Integrity:** All engineering/admin endpoints, WebSockets, and RPCs must fail closed with constant-time/JWKS auth; untrusted inputs, RSS/code docstrings, and crawler artifacts must be strictly escaped/bounded; unsafe pickle/`torch.load`/`eval` paths must be eliminated.
3. **Atomic-Lock Blast-Radius Control:** Breaking modifications affecting `world-3d-client`, `world-3d-server`, `sso-core`, `shared-contracts`, `ai-mcp-server` require pre-merge blast-radius verification via `WORLD-OF-METARANG/code-graph` and linked `task-hub` governance.
4. **7-Language & Bilingual Traceability:** Public documentation maintains full 7-locale parity (`en, fa, ar, ru, zh, tr, ja`) and bilingual task handoff (`docs/tasks/<TASK-UID>/README.md`).

---

## 2. Ground-Truth Baseline Scorecard (`AUDIT-v2026.12.19-R3`)

| Dimension | Baseline Measurement | Target Enterprise SLA | Status |
| :--- | :--- | :--- | :---: |
| **Source & Workflow Footprint** | `298` files (`10777` source/workflow LOC, `163` symbols) | Clean source tree (zero `.pyc`/runtime binaries, modular code) | **Artifact Cleanup Needed (`16` `.pyc`)** |
| **Automated Test Coverage** | `18` test cases across `13` test file(s) (`625` LOC) | `>= 90%` branch & negative-path security coverage | **Expansion Needed** |
| **Audit Readiness Score** | **`77%`** (`AUDIT-v2026.12.19-R3`) | `>= 95%` Enterprise Tier Target | Remediation Required |
| **Security Findings Identified** | `6` verified findings (`6` Critical/High) | `0` Critical/High open findings | **Actionable Roadmap** |
| **Cross-Repo Contract Parity** | Audited against 40-repo topology, RPCs & `ci-actions@v2` | `100%` 40-repo alignment | **Tracked in `task-hub`** |

---

## 3. Executive Remediation Directives

1. **Directive P0 (`MR-NPC-01`):** Decommission/Harden Legacy `LLM/` & `STT/` RCE, `rmtree`, SSRF & XSS — Eliminate arbitrary `vector_store_path`/`dataset_path`/`model` inputs, enforce root-containment + SHA-256 user isolation, block private/metadata IPs in RSS/URL fetchers, validate audio MIME/extensions, fix `temp_optimized.wav`/ZIP/header injection, and sanitize HTML with DOMPurify.
2. **Directive P0 (`MR-NPC-02`):** Enforce `sso-core` Auth, Rate Limiting, Origin Validation & Secrets Hygiene — Replace `AllowAny` on `AgentAPI` with JWT auth + ownership checks + DRF throttling, default `DEBUG=False`/`CORS_ALLOW_ALL_ORIGINS=False`, add `AllowedHostsOriginValidator` to ASGI, restrict `/api/v1/metrics/` & `/api/docs/` in Nginx, enable Redis ACLs + internal mTLS, allowlist Ollama models, and scrub `.env.example`.
3. **Directive P1 (`MR-NPC-03`):** Upgrade PyTorch (`>=2.6.0`), Fix `torch.load`/`eval` & Purge Committed Artifacts — Resolve CVE-2025-32434 across all requirements, retire EOL `pytorch:1.13.1` in `VC/`, pass `weights_only=True`, replace `eval()` in `WavLM.py:229`, remove `subprocess.getoutput`, split web vs GPU requirements, align OTel versions, and `git rm` all 16 `.pyc` files, `celerybeat-schedule`, `TTS/tts_serverlog`, and `staticfiles/`.
4. **Directive P1 (`MR-NPC-04`):** Prompt-Injection Guardrails & Multi-Turn Memory Isolation — Separate system/user/context messages via `ChatOllama`, bound & sanitize ingested RSS chunks, validate outputs before TTS/UI delivery, and add TTL/sanitized session memory.
5. **Directive P1 (`MR-NPC-05`):** CI Compliance, Governance Files, Shared Contracts & Test Suite >=80% — Fix `metarang-core.yml:37` (`needs: [governance, security-gate]`), remove/pin `.github/add-to-project.yml`, add `metarang.dna.json`/`AGENTS.md`/`GEMINI.md`, export OpenAPI+AsyncAPI to `shared-contracts`, replace `UnityWebSocketClient.cs` with LiveKit SDK client, and expand unit/security tests.
6. **Directive P2 (`MR-NPC-06`):** Hyperscale Stateless Persistence, GPU Backpressure & Barge-In Audio — Migrate SQLite->PostgreSQL, media->S3/MinIO, FAISS->Qdrant/pgvector, move TTS/VC to bounded-queue FastAPI with `429` shedding, enable CUDA FP16 Whisper, Silero VAD + barge-in, and polyphase resampling.

---

<div dir="rtl" lang="fa-IR">

## منشور معماری اجرایی `WORLD-OF-METARANG/ai-npc-engine` (`REPO-039`) — خلاصه فارسی

مخزن **`WORLD-OF-METARANG/ai-npc-engine`** (`REPO-039` با مجوز `AGPL-3.0-only`) بک‌اند مکالمه صوتی بلادرنگ آواتارهای هوش مصنوعی (`Whisper STT -> Ollama/FAISS RAG -> Coqui VITS TTS -> تبدیل صدای FreeVC/WavLM`) برای دنیای سه‌بعدی **متاورس رنگ (متارنگ)** است. این مخزن یک صفحه کنترل مدرن LiveKit WebRTC (`AgentAPI/` + `realtime_agent/worker.py` با رویدادهای `metarang.events.v1` و میکروسرویس‌های FastAPI) را در کنار اپلیکیشن‌های موروثی Django HTTP/WebSocket (`LLM/`, `STT/`, `TTS/`, `VC/`, `UnityWebSocketClient.cs`) در `۲۹۸` فایل (`۱۶` فایل باینری `.pyc` کامیت‌شده، `۱۰٬۷۷۷` خط کد و `۱۸` تست خودکار) ترکیب می‌کند.

### فرامین اولویت‌دار معماری سازمانی
- **اولویت P0 (`MR-NPC-01` — Decommission/Harden Legacy `LLM/` & `STT/` RCE, `rmtree`, SSRF & XSS):** Eliminate arbitrary `vector_store_path`/`dataset_path`/`model` inputs, enforce root-containment + SHA-256 user isolation, block private/metadata IPs in RSS/URL fetchers, validate audio MIME/extensions, fix `temp_optimized.wav`/ZIP/header injection, and sanitize HTML with DOMPurify.
- **اولویت P0 (`MR-NPC-02` — Enforce `sso-core` Auth, Rate Limiting, Origin Validation & Secrets Hygiene):** Replace `AllowAny` on `AgentAPI` with JWT auth + ownership checks + DRF throttling, default `DEBUG=False`/`CORS_ALLOW_ALL_ORIGINS=False`, add `AllowedHostsOriginValidator` to ASGI, restrict `/api/v1/metrics/` & `/api/docs/` in Nginx, enable Redis ACLs + internal mTLS, allowlist Ollama models, and scrub `.env.example`.
- **اولویت P1 (`MR-NPC-03` — Upgrade PyTorch (`>=2.6.0`), Fix `torch.load`/`eval` & Purge Committed Artifacts):** Resolve CVE-2025-32434 across all requirements, retire EOL `pytorch:1.13.1` in `VC/`, pass `weights_only=True`, replace `eval()` in `WavLM.py:229`, remove `subprocess.getoutput`, split web vs GPU requirements, align OTel versions, and `git rm` all 16 `.pyc` files, `celerybeat-schedule`, `TTS/tts_serverlog`, and `staticfiles/`.
- **اولویت P1 (`MR-NPC-04` — Prompt-Injection Guardrails & Multi-Turn Memory Isolation):** Separate system/user/context messages via `ChatOllama`, bound & sanitize ingested RSS chunks, validate outputs before TTS/UI delivery, and add TTL/sanitized session memory.
- **اولویت P1 (`MR-NPC-05` — CI Compliance, Governance Files, Shared Contracts & Test Suite >=80%):** Fix `metarang-core.yml:37` (`needs: [governance, security-gate]`), remove/pin `.github/add-to-project.yml`, add `metarang.dna.json`/`AGENTS.md`/`GEMINI.md`, export OpenAPI+AsyncAPI to `shared-contracts`, replace `UnityWebSocketClient.cs` with LiveKit SDK client, and expand unit/security tests.
- **اولویت P2 (`MR-NPC-06` — Hyperscale Stateless Persistence, GPU Backpressure & Barge-In Audio):** Migrate SQLite->PostgreSQL, media->S3/MinIO, FAISS->Qdrant/pgvector, move TTS/VC to bounded-queue FastAPI with `429` shedding, enable CUDA FP16 Whisper, Silero VAD + barge-in, and polyphase resampling.

</div>
