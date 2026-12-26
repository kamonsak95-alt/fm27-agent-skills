---
name: fm27-crash-triage
description: >-
  Use when Football Manager 27 (FM27) crashes, freezes, fails to load UI/fonts/faces,
  or throws Unity Addressables CRC Mismatch or BepInEx IL2CPP errors.
---

# FM27 Crash Triage (Micro Skill)

## Round 9 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[LOC-16](../../references/game-mechanics/round-09-evidence.md) · VERIFIED for the cited observations only. Group retries by session, request and ID. Here 44 lines covered 11 IDs with three retries each. Separate FMKitSwitcher replay markers from successful rendering and require a fatal trace for crash attribution.

## Round 8 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[LOC-12](../../references/game-mechanics/round-08-evidence.md) · VERIFIED source observations only. Correlate HarmonyX ReflectionTypeLoadException, CRC Mismatch and the fatal stack by session, timestamp and reproduction step. Without a causal trace, report separate symptoms and UNKNOWN cause.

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
| UI bundle CRC mismatch | Catalog and loaded data differ. Origin UNKNOWN. | Verify the three CRC readings per file, preserve Thai assets and request explicit approval before any repair. Require a timestamped backup and rollback plan. |
| Brazilian clubs revert to 3-letter names (`FLA`, `SEP`, `CEC`) after Steam Verify | Steam Verify re-downloaded **14 licensing `.dbc` files** (`brazil_kits.dbc`, `Licensing2.dbc`, `licensing_fm27.dbc`, etc.) + `fake.edt` (`VERIFIED`) | Close FM27 → move those 14 Steam-restored `.dbc` files + `fake.edt` to backup → clear `Caches\dbcs\`. |
| 2 blank rows between `Türkçe` and `العربية` in Language dropdown | Custom Latin+Thai font bundle (`FM-Thai-Regular SDF`) omits Greek (`Ελληνικά`) & Cyrillic (`Русский`) glyphs (`VERIFIED`) | Cosmetic only — does not affect Thai/English gameplay or CJK/Arabic fallback bundles. |
| `No Theme Style Sheet set to PanelSettings` (4 warnings, 0 exceptions) | **Normal vanilla FM27 `27.2.1` startup behavior** (`VERIFIED`) | Ignore — not a crash cause. |
| `[Error :Il2CppInterop]` / startup crash after Steam patch | Stale `BepInEx\interop\` or patch-broken Harmony plugin | Delete `BepInEx\interop\` to regenerate; test vanilla boot via `enabled=false` in `doorstop_config.ini`; binary-search `BepInEx\plugins\`. |
| Pre-match lineup intro stutter (45–50 FPS, smooth in match) | Normal CPU draw-call spike from `RealFaces` + `FMKitSwitcher` injecting 25 models + crowd/weather | Lower Crowd/Shadows quality 1 notch in Preferences; not a crash/file bug. |
| Windows startup `Access Violation` crash (`27.2.x` community workaround) | Hypervisor/VBS conflict on Windows | Admin CMD: `bcdedit /set hypervisorlaunchtype off` & `bcdedit /set vsmlaunchtype off` → restart PC + clear AppData caches + Steam Verify. |
| Pre-Match **Player Warm-Up** infinite hang / macOS **Leave Match** crash | Known `27.2.x` engine transition bug or outdated skin/mod | Isolate outdated skins/mods, verify files, or bypass locked fixture via **Instant Result / Holiday**; restart FM27 every few hours to clear long-session UI RAM retention. |

## Safety Rule
- Always verify `fm.exe` is closed and back up modified files via `fm27_mod_guard.py` before fixing live Steam/AppData files.
- After fixing match UI bundles, enter **at least 1 match/replay** before trusting `CRC Mismatch : 0` (menu-only launches hide `matchvisualtreeassetpreload.bundle`).

## Reference
- `references/testing\fm27-mod-testing-and-debugging.md`
- `tools/mod-health-auditor\audit_fm27_logs.py`
- `tools/mod-tools\fm27_mod_guard.py`
