# FM27 Compatibility & Cross-Version Migration Matrix

- **Topic**: Breaking differences between FM24, FM26, and FM27; patch compatibility rules for `27.2.x`
- **Game Version**: FM27 `27.2.1`
- **Confidence Level**: `VERIFIED` (local file format checks) / `STRONGLY SUPPORTED` (cross-version migration)
- **Last Verification Date**: `2026-12-25`

---

## 1. FM24 vs. FM26 vs. FM27 Technical Comparison

| Subsystem | FM24 (Legacy SI Engine) | FM26 (Unity Transition) | FM27 (`27.2.1`, Unity `6000.3.18f1`) |
| :--- | :--- | :--- | :--- |
| **Game Engine** | Proprietary SI C++ | Unity (IL2CPP) | Unity `6000.3.18f1-custom2` (IL2CPP + Addressables) (`VERIFIED`) |
| **Pre-Game Editor** | Native C++ | Native C++ | Native C++ (`editor.exe` `27.2.1+2536568`) (`VERIFIED`) |
| **Tactics System** | Single formation + Defend/Support/Attack duties | Dual-phase IP/OOP introduced | Dual-phase IP/OOP + **Tactical Effectiveness** (4 pillars) + **Tactical Complexity** (`VERIFIED`) |
| **Tactic File Format** | `.fmf` | `.fmf` | `.fmf` (`VERIFIED` locally; NOT compatible with legacy FM24 single-phase tactics) |
| **2D Graphics (`config.xml`)** | Supported (`graphics/`) | Supported (`graphics/`) | **Still Supported** (`VERIFIED` locally: `<record from="..." to="graphics/pictures/..."/>`) |
| **Skins / UI** | Loose `.xml` panels in `skins/` | Unity UI Toolkit (UXML/USS) + Addressables | Unity UI Toolkit + Addressables (strict CRC32 check) + `skin.json`/`main.uss` (`VERIFIED`) |
| **Code Modding** | Memory tools / FMRTE | BepInEx 6 IL2CPP | BepInEx 6 IL2CPP (`.NET 6` CoreCLR + `version.dll` Doorstop) (`VERIFIED`) |
| **Save-Game Import** | N/A | Imports FM24 saves | Ships DB schemas `2300`..`2700` for multi-edition save carry-over (`VERIFIED`) |

---

## 2. Patch Compatibility Rules (FM27 `27.x.x`)

- **Always pin findings to the exact patch** (e.g., `27.2.0` / `27.2.1`):
  - Minor hotfixes (`27.2.0 -> 27.2.1`) rarely break 2D graphics or `.fmf` data mods, **but CAN break** `BepInEx` IL2CPP plugins and stock `.bundle` replacements because `GameAssembly.dll` and `catalog.bin` hashes change.
  - Major data updates (e.g., winter transfer update) add a new `db\27xx\` folder and require re-verifying custom `.fmf` Nation Rules in Editor 27 and re-applying `.lnc` Real Name Fixes.
- **Never apply FM24 tactical advice blindly to FM27**:
  - FM24's "Defend/Support/Attack" duties do not exist in FM27.
  - FM27's `Tactical Complexity` penalty and sharper `Stamina` decay punish copy-pasted FM24 max-intensity Gegenpress setups unless the squad has matching OOP roles and conditioning.
