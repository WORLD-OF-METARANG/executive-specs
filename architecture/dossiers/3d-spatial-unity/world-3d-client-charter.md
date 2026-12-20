# Executive Architectural Charter — `WORLD-OF-METARANG/world-3d-client` (`REPO-028`)

> **Governance Authority:** `WORLD-OF-METARANG/executive-specs` · **Audit Baseline:** `AUDIT-v2026.12.19-R3` (`stage7a-spatial`)  
> **Baseline Commit SHA:** `0880bc19065ebca306704de673cd259ff618f58e` · **Criticality Tier:** `Tier-1-Mission-Critical` · **Readiness:** `83%`

---

## 1. Executive Mandate & Architectural Boundaries

`WORLD-OF-METARANG/world-3d-client` (`REPO-028`, `Meta_Linked_World (com.metargb.linkedworld)`, `AGPL-3.0-only`) — Multi-platform Unity 6 (`6000.2.6f2`, URP `17.2.0`) 3D Metaverse client supporting Windows Standalone, Android/Quest 3 OpenXR (`1.15.1` + `androidxr-openxr 1.0.1` + `XR Hands 1.6.1`), and Browser WebGL via dual transport stacks (Native gRPC + Bidirectional gRPC Streaming `RealtimeStreamService.Open`, WebGL `.jslib` WebSocket bridges, and Mirror Networking), Addressables `2.7.6` dynamic scene streaming, Ready Player Me avatars, vehicle/minimap/day-night extensions, and dedicated game server ticket handshakes.

- **Science Branch:** `3d-spatial-unity`
- **Execution Plane:** `Spatial-Unity-GIS` (`unity6-urp-openxr-webgl-client`)
- **Verified Footprint:** `5881` tracked files, `254` non-test modules (`50,709` LOC), `414` exported symbols, `35` test/selftest files.
- **Atomic-Lock Peers:** `world-3d-server`, `assets-3d-models`, `shared-contracts`, `sso-core`, `ci-actions`

## 2. SLA & Audit Readiness Scorecard (`AUDIT-v2026.12.19-R3`)

| Pillar | Current Baseline | Executive Target | Status |
| :--- | :--- | :--- | :---: |
| **Composite Audit Readiness** | `83%` | `>= 95%` | REMEDIATION_QUEUED |
| **Cross-Repo Contract Parity** | Verified against `shared-contracts` & spatial peers | `100%` Zero-Drift | ACTION_REQUIRED |
| **Zero-Override CI Queueing** | `ai-spec-gate.needs: [governance]` | `[governance, security-gate]` | ACTION_REQUIRED |
| **Automated Test Coverage** | 0 NUnit [Test]/[UnityTest] automated EditMode/PlayMode tests (35 C# files / 13,200+ LOC under Assets/Scripts/Network_A/Tests/ are manual MonoBehaviour smoke-test controllers); Unity 6000.2.6f2 headless editor is required for compilation and PlayMode execution. | Automated CI Gate (`0 fail`) | ACTION_REQUIRED |

## 3. Non-Negotiable Architectural & Security Findings

- **`SEC-W3C-01` (CRITICAL) — `Packages/manifest.json:26`:** `org.khronos.unitygltf` resolves to `file:E:/Meta RGB/Packages/UnityGLTF-release-2.15.0/UnityGLTF-release-2.15.0`, guaranteeing Unity Package Manager resolution failure on every Linux CI runner, macOS workstation, or external open-source contributor machine.
- **`SEC-W3C-02` (CRITICAL) — `Assets/Script/Login/Runtime/Meta_LoginManager.cs:87-107`:** `Meta_LoginManager.cs` reads and writes raw citizen passwords in plaintext via `PlayerPrefs.SetString("SavedPassword", PasswordInput.text)` (stored unencrypted in Windows Registry / macOS plist / Android XML / browser IndexedDB).
- **`SEC-W3C-03` (HIGH) — `Assets/Scripts/Network_A/Core/GrpcNativeUnaryClient.cs:127; Assets/Scripts/Network_A/Realtime/Transport/GrpcStreaming/GrpcStreamingRealtimeTransport.cs:284-287; Assets/Scripts/Network_A/Auth/ServerConfig.cs:24,71,183; Assets/Scripts/Network_A/Realtime/Core/RealtimeConfig.cs:9,38,132`:** Native unary and streaming gRPC clients silently fall back to `ChannelCredentials.Insecure` whenever `UseTls` is false or URI begins with `http://`/`grpc://`; `RealtimeConfig` defaults to `ws://127.0.0.1:8080`, and `Meta_AutoStart.cs:35,44` / `Meta_LoginManager.cs:163,168` hardcode legacy `3ddevelop.irpsc.com` and `accounts.irpsc.com`.
- **`SEC-W3C-04` (HIGH) — `Packages/manifest.json:1-70; ProjectSettings/ProjectSettings.asset`:** Zero `com.unity.cloud.ktx` (KTX2/Basis Universal) or Meta XR Audio SDK / VME2 spatializer dependencies exist in `Packages/manifest.json`; Standalone, VisionOS, and iOS `applicationIdentifier` entries still retain `com.Default-Company.VR-Template`.
- **`SEC-W3C-05` (HIGH) — `.github/workflows/metarang-core.yml:16-36; Assets/Scripts/Network_A/Tests/`:** All 35 test scripts under `Assets/Scripts/Network_A/Tests/` are manual MonoBehaviour smoke controllers (`0` `[Test]`/`[UnityTest]` methods); `.github/workflows/metarang-core.yml` sets `ai-spec-gate.needs: [governance]` instead of `[governance, security-gate]` and uses broad top-level `write` permissions.

## 4. Prioritized `task-hub` Remediation Directives

| `Task-UID` | Priority | Target Scope | Acceptance Criteria | Verification |
| :--- | :---: | :--- | :--- | :--- |
| `MR-W3C-01-UPM-KTX2` | **P0** | `WORLD-OF-METARANG/world-3d-client (atomic peer: assets-3d-models)` | Replace `file:E:/Meta RGB/...` in `Packages/manifest.json:26` with OpenUPM/git-tagged `org.khronos.unitygltf` and install `com.unity.cloud.ktx` (KTX2/Basis Universal) + update Standalone/iOS/VisionOS bundle IDs to `com.metargb.linkedworld`. | `! grep -q 'file:E:/' Packages/manifest.json && grep -q 'com.unity.cloud.ktx' Packages/manifest.json` |
| `MR-W3C-02-AUTH-TLS` | **P0** | `WORLD-OF-METARANG/world-3d-client (atomic peer: world-3d-server, sso-core)` | Remove plaintext `SavedPassword` from `PlayerPrefs` (`Meta_LoginManager.cs:87-107`) in favor of OS-backed refresh-token storage, enforce TLS-only (`SslCredentials` / `wss://`) in non-`UNITY_EDITOR` builds (`GrpcNativeUnaryClient.cs`, `GrpcStreamingRealtimeTransport.cs`), and externalize all `dev-world-3d.metarang.com` / `irpsc.com` URLs into ScriptableObject environment profiles. | `! rg -n 'SavedPassword|ChannelCredentials\.Insecure' Assets/Script Assets/Scripts/Network_A/Core Assets/Scripts/Network_A/Realtime/Transport` |
| `MR-W3C-03-AUDIO-TESTS-CI` | **P1** | `WORLD-OF-METARANG/world-3d-client (atomic peer: ci-actions, world-3d-server)` | Integrate Meta XR Audio SDK / VME2 spatial audio bindings aligned with `world-3d-server` V8 directional voice, add NUnit EditMode tests (`[Test]`) for `ServerConfig`, `AuthDtos`, `RealtimeEnvelope`, and fix `.github/workflows/metarang-core.yml` (`ai-spec-gate.needs: [governance, security-gate]`). | `grep -q 'needs: \[governance, security-gate\]' .github/workflows/metarang-core.yml && rg -q '\[Test\]' Assets/` |
