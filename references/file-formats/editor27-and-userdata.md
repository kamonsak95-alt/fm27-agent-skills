# FM27 Pre-Game Editor & User Data Architecture (Verified)

- **Topic**: Verified file layouts for `Football Manager 27 Editor`, User Documents, AppData Local, and AppData LocalLow
- **Game Version**: FM27 `27.2.1` / Editor 27 `27.2.1+2536568`
- **Verification Method**: Direct read-only filesystem inspection
- **Confidence Level**: `VERIFIED`
- **Last Verification Date**: `2026-12-25`

---

## 1. Football Manager 27 Editor (`<STEAM_LIBRARY>\steamapps\common\Football Manager 27 Editor`)

Unlike the Unity-based main game (`fm.exe`), **Editor 27 remains a native C++ Sports Interactive executable**:
- Executable: `editor.exe` (52.24 MB, `FileVersion=27.2.1`, `ProductVersion=27.2.1+2536568`)
- Dependencies: `steam_api64.dll`, `EOSSDK-Win64-Shipping.dll`, ICU65 (`icudt65.dll`, `icuin65.dll`, `icuuc65.dll`, `icudt65l.dat`), `special folders.xml`.
- Core `.fmf` data archives in `data\`:
  - `format.fmf` (375 KB) — Database schema & editor field definitions (defines what fields are editable in Editor 27)
  - `basic comps.fmf` (96 KB) — Basic Nation/Competition Rules templates
  - `graphics.fmf` (4.11 MB), `panels.fmf` (34 KB), `skins.fmf` (6.7 KB), `menus.fmf`, `configs.fmf`, `settings.fmf`, `shortcuts.fmf`

---

## 2. User Data Locations (Windows)

### A. User Documents (`%USERPROFILE%\Documents\Sports Interactive\Football Manager 27\`)
| Subfolder | Verified File Format(s) | Purpose |
| :--- | :--- | :--- |
| `tactics\` | `.fmf` + `config.xml` | Saved tactical files (FM27 saves tactics as `.fmf`, NOT legacy `.tac`) |
| `editor data\` | `.fmf` + `config.xml` | Custom database, transfer, competition, and league structure mods |
| `graphics\` | `.png` / `.dds` + `config.xml` | 2D graphics packs (faces, logos, kits, trophies) mapped by `config.xml` |
| `games\` | `.fm` | Save game files |
| `matches\` | `.pkm` | Exported match replay recordings |
| `exported teams\` | `.fmf` | Exported squad snapshots (usable in Versus mode / tactical testing) |
| `db setups\` | `.fmf` | Saved database setup presets |
| `languages\` | `.ltf` | Custom language translation files |
| `crash dumps\` | `.dmp` | Native crash dumps for debugging |

### B. AppData Local (`%LOCALAPPDATA%\Sports Interactive\Football Manager 27\`)
- `Caches\` — Compiled caches (`dbcs`, `events`, `media`, `narratives`, `press_conferences`, `backroom_advice`, `matchevents.mec`). Clearing caches here is part of troubleshooting stale DB/UI state.
- `Logs\` — SI native engine logs (`default.txt`, `MULTIPLAYER_CHANNEL.txt`, `USER_ACCOUNT_PLAYFAB_CHANNEL.txt`).
- `Preferences\version 6\` — Game preferences and settings.
- `cloud\` — Steam Cloud synced user artifacts (`views`, `schedules`, `set pieces`, `tactical_styles`, `player_instructions`, `match plans`, `shortlists`, `player search filters`, `staff search filters`, `attribute templates`, `team_profiles`, `versus comp rules`).

### C. AppData LocalLow (`%USERPROFILE%\AppData\LocalLow\Sports Interactive\Football Manager 27\`)
- `Player.log` & `Player-prev.log` — **Primary Unity 6 runtime log** (records Addressables errors, UI Toolkit exceptions, graphics device init, and crashes).
- `com.unity.addressables\` & `Caching\` — Unity Addressables runtime cache.
- Custom view collections stored directly here (e.g., `PlayerSearchResultsViewCollection`, `TacticTeamSelectionTableViewCollectionOverview`, `TacticTeamSelectionTableViewCollectionPossessionInMatch`).

### D. BepInEx Logs (When BepInEx IL2CPP is Installed)
- `<FM27_ROOT>\BepInEx\LogOutput.log` — Primary IL2CPP plugin load & Harmony patch log.
- `<FM27_ROOT>\BepInEx\ErrorLog.log` — Fatal plugin errors.
