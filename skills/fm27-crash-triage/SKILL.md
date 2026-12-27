---
name: fm27-crash-triage
description: >-
  Use when Football Manager 27 (FM27) crashes, freezes, fails to load UI/fonts/faces,
  or throws Unity Addressables CRC Mismatch or BepInEx IL2CPP errors.
---

# FM27 Crash Triage (Micro Skill)

## Round 11 · FM27 PC 27.2.1+2536568 · Unity 6000.3.18f1-custom2

Group CRC events by bundle and supplied/calculated pair within one session. Report rejection separately from process termination. Verify replay context and subsequent logs before claiming a match crash. Keep both originals untouched. [VERIFIED source observations](../../references/game-mechanics/round-11-evidence.md#crash-triage). Save-specific effects remain UNKNOWN.

## Round 10 · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

## Round 10 · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

Locate the active LogOutput.log or LogOutput.txt by session and timestamp. Report missing match coverage separately from a clean replay. Preserve security settings and require the fatal trace before assigning cause. [Evidence](../../references/game-mechanics/round-10-evidence.md)

## Round 9 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[LOC-16](../../references/game-mechanics/round-09-evidence.md) · VERIFIED for the cited observations only. Group retries by session, request and ID. Here 44 lines covered 11 IDs with three retries each. Separate FMKitSwitcher replay markers from successful rendering and require a fatal trace for crash attribution.

## Round 8 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[LOC-12](../../references/game-mechanics/round-08-evidence.md) · VERIFIED source observations only. Correlate HarmonyX ReflectionTypeLoadException, CRC Mismatch and the fatal stack by session, timestamp and reproduction step. Without a causal trace, report separate symptoms and UNKNOWN cause.

## Read-only triage

Record build, reproduction step, last working state, installed changes and log timestamps. Pair Player.log with the active BepInEx log. Compare catalog, decompressed CRC and runtime messages per bundle. A mismatch establishes rejection when the log says so, not who modified it. Keep Thai fonts intact.

Separate missing methods, portrait loading, theme warnings and OS exceptions. Return ranked hypotheses, contrary evidence and one reversible isolation test. Never change security settings, clear caches or reinstall plugins based on a warning. Live changes require explicit permission, timestamped backup and rollback.

## Reference
- `references/testing\fm27-mod-testing-and-debugging.md`
- `tools/mod-health-auditor\audit_fm27_logs.py`
- `tools/mod-tools\fm27_mod_guard.py`
