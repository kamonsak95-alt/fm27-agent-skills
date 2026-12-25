---
name: fm27-crash-triage
description: >-
  Use when Football Manager 27 (FM27) crashes, freezes, fails to load UI/fonts/faces,
  or throws Unity Addressables CRC Mismatch or BepInEx IL2CPP errors.
---

# FM27 Crash Triage (Micro Skill)

## Purpose
Pinpoint the exact root cause of an FM27 (`27.2.1`, Unity `6000.3.18f1-custom2`) crash, freeze, or missing asset in one pass using verified runtime logs — never guess before reading logs.

## Fast Triage Procedure (Read-Only First)
1. **Run the Read-Only Auditor Immediately**:
   ```powershell
   py tools/mod-health-auditor\audit_fm27_logs.py
   ```
2. **Inspect Tail of Unity `Player.log`** (`%USERPROFILE%\AppData\LocalLow\Sports Interactive\Football Manager 27\Player.log`) and **`BepInEx\LogOutput.log`** (`<FM27>\BepInEx\LogOutput.log`).
3. **Match Exact Verified Failure Signatures**:

| Log Signature | Verified Root Cause | Exact Safe Fix |
| :--- | :--- | :--- |
| `CRC Mismatch` on `AddrData\portraits_assets_all.bundle` + `NullReferenceException` in `FM.UI.NewGenPortraitTextureLoader` | Stale cached `catalog_info.bin` (`-231113053.bin`) in `LocalLow\...\com.unity.addressables\` OR outdated Photoreal Faces mod after Steam Verify | Close FM27 → back up & clear `%USERPROFILE%\AppData\LocalLow\Sports Interactive\Football Manager 27\com.unity.addressables\` → re-run Photoreal Faces `INSTALL.bat` if using that mod. |
| `CRC Mismatch` on `aa\StandaloneWindows64\ui-*.bundle` | Modded stock `.bundle` (e.g., Thai font or match UI preload) mismatching `catalog.bin` | Back up `.bundle` + `db\2700\lnc\` + `db\2700\dbc\` → Steam Verify → restore `.lnc`/remove licensing `.dbc` → restore/update font mod. |
| `No Theme Style Sheet set to PanelSettings` (4 warnings, 0 exceptions) | **Normal vanilla FM27 `27.2.1` startup behavior** (`VERIFIED`) | Ignore — not a crash cause. |
| `[Error :Il2CppInterop]` / startup crash after Steam patch | Stale `BepInEx\interop\` or patch-broken Harmony plugin | Delete `BepInEx\interop\` to regenerate; test vanilla boot via `enabled=false` in `doorstop_config.ini`; binary-search `BepInEx\plugins\`. |
| Pre-match lineup intro stutter (45–50 FPS, smooth in match) | Normal CPU draw-call spike from `RealFaces` + `FMKitSwitcher` injecting 25 models + crowd/weather | Lower Crowd/Shadows quality 1 notch in Preferences; not a crash/file bug. |

## Safety Rule
- Always verify `fm.exe` is closed and back up modified files via `fm27_mod_guard.py` before fixing live Steam/AppData files.
- After fixing match UI bundles, enter **at least 1 match/replay** before trusting `CRC Mismatch : 0` (menu-only launches hide `matchvisualtreeassetpreload.bundle`).

## Reference
- `references/testing\fm27-mod-testing-and-debugging.md`
- `tools/mod-health-auditor\audit_fm27_logs.py`
- `tools/mod-tools\fm27_mod_guard.py`
