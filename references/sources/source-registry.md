# FM27 Research Lab — Master Source Registry

Every external and local source used across the FM27 Research Lab is cataloged here with verification type and reliability level.

## 1. Primary Local Ground-Truth Sources (`VERIFIED`)

| ID | Source | Path / Location | Version | Date Verified |
| :--- | :--- | :--- | :--- | :--- |
| LOC-01 | FM27 Steam Installation | `<FM27_INSTALL_DIR>` | Unity `6000.3.18f1-custom2`, Patch `27.2.1` | 2026-12-25 |
| LOC-02 | FM27 Pre-Game Editor Installation | `<STEAM_LIBRARY>\steamapps\common\Football Manager 27 Editor` | `27.2.1+2536568` | 2026-12-25 |
| LOC-03 | FM27 User Documents | `%USERPROFILE%\Documents\Sports Interactive\Football Manager 27` | FM27 | 2026-12-25 |
| LOC-04 | FM27 AppData Local & LocalLow | `%LOCALAPPDATA%\Sports Interactive\Football Manager 27`, `%USERPROFILE%\AppData\LocalLow\Sports Interactive\Football Manager 27` | FM27 | 2026-12-25 |
| LOC-05 | Live Unity Runtime Log | `AppData\LocalLow\Sports Interactive\Football Manager 27\Player.log` | Unity `6000.3.18f1-custom2` | 2026-12-25 |
| LOC-06 | BepInEx Interop DLL Metadata | `<FM27_INSTALL_DIR>\BepInEx\interop\` (`FM.UI.dll`, `SI.UI.dll`, `FM.GamePlugin.dll`, `SI.Addressables.dll`, `FM.Graphics.dll`, `SIShared.Skinning.dll`, `SI.Match.dll`, `SI.MatchTypes.dll`) | FM27 `27.2.1+2536568`, BepInEx `6.0.0-be.785` | 2026-12-25 |
| LOC-07 | Live `catalog.bin` & Stock `.fmf` Headers | `fm_Data\StreamingAssets\aa\catalog.bin`, `data\game_simulation\training.fmf`, `constants.fmf`, `shared\data\simatch.fmf`, `languages.fmf` | FM27 `27.2.1` | 2026-12-25 |
| LOC-08 | Live BepInEx Log & Graphics XML Tree | `BepInEx\LogOutput.log`, `Documents\Sports Interactive\Football Manager 27\graphics\` (10,077 `config.xml`, 1,259,974 mappings) | FM27 `27.2.1` | 2026-12-25 |
| LOC-09 | Decoded `.fmf` v8 Archives & `.jsb` Tables | `shared\data\simatch.fmf` (`326` files incl. `qme_distribution_data.jsb`, `player_ratings_data.jsb`, `momentum_weightings_data.jsb`, `weights.jsb` [`v0`/`v1`], `tactics\styles.xml`, `.stra`/`.tac`), `data\game_simulation\languages.fmf` (`english.ltc`), `training.fmf` (`training_sessions.jsb`, `training_schedule_templates*.jsb`, `training_session_categories.jsb`), `constants.fmf`, `shared\data\shared\tables.fmf` (`jumping_reach.jsb`, `aerial_reach.jsb`) | FM27 `27.2.1+2536568` | 2026-12-25 |

## 2. Official Sports Interactive / Sega Sources (`VERIFIED`)

| ID | Topic | Source / Publisher | Game Version | Notes |
| :--- | :--- | :--- | :--- | :--- |
| OFF-01 | FM27 Global Release & Early Access | Steam / Epic Games / HardwareZone / GamesPress | FM27 Launch (Nov 10, 2026; Early Access Oct 29, 2026) | Launch date, Unity matchday atmosphere, UI widgets/tiles |
| OFF-02 | FM27 Update 27.2.0 & 27.2.1 Patch Notes | Sega / Sports Interactive / SteamDB (`sega.com`, `steampowered.com`, `steamdb.info`) | FM27 `27.2.0` & `27.2.1` (Dec 15, 2026) | `27.2.0`: ME attacking/defending fixes. `27.2.1`: reloaded match details, Instant Result fix, legacy-save soft-lock fix. No `27.2.2`/`27.3` released as of `2026-12-25`. |
| OFF-03 | FM27 Tactical Effectiveness & Dual-Phase Tactics | Sports Interactive (`footballmanager.com`) | FM27 | Four pillars of Tactical Effectiveness, IP/OOP tactical separation, recruitment integration |
| OFF-04 | FM27 Contract Negotiations & Backroom Support | Sports Interactive (`footballmanager.com` / `sega.com`) | FM27 | Redesigned negotiation UI, "Find Similar Players To...", Deadline Day |

## 3. Community Technical & Analytical Sources (`STRONGLY SUPPORTED` / `EXPERIMENTAL`)

| ID | Topic | Source | Game Version | Reliability |
| :--- | :--- | :--- | :--- | :--- |
| COM-01 | FM27 IP/OOP Role Taxonomy & Newer Role Attributes | FM Portugal (`fmportugal.net`), FM Workbench (`fmworkbench.com`), AssMan AI (`assman.ai`), SortitoutSI, FM Challenger | FM27 | `STRONGLY SUPPORTED` (exact enum identifiers cross-verified with `LOC-06`: 50 IP / 39 OOP) |
| COM-02 | FM27 Attribute Meta & Match-Engine Simulations | FM-Arena (`fm-arena.com`), DeliciousFM, FM Match Lab, FM Workbench | FM27 | `EXPERIMENTAL` / `STRONGLY SUPPORTED` |
| COM-03 | FM27 Tactical Complexity, Set Pieces & Training | FM Tweak (`fmtweak.com`), FM Zone (`fmzone.co.uk`), RateMyFMTactic | FM27 | `STRONGLY SUPPORTED` |
| COM-04 | Unity UXML/USS Skinning & BepInEx IL2CPP Modding | SortitoutSI (`sortitoutsi.net`), GitHub (FM Dugout / BepInEx IL2CPP templates) | FM26/FM27 Unity era | `STRONGLY SUPPORTED` (cross-verified with `LOC-01` & `LOC-05`) |
| COM-05 | Pre-Game Editor & Advanced Rules / `.fmf` / `.lnc` | FM Portugal, Reddit FM communities, SortitoutSI Real Name Fix | FM27 | `STRONGLY SUPPORTED` (cross-verified with `LOC-02` & `LOC-03`) |
| COM-06 | FM27 Finances/FFP, Media/Team Talks, Medical/Injuries, Data Hub & NewGen Youth Ratings | FM Portugal, FM Tweak, FMScout, SortitoutSI, Reddit (`r/footballmanagergames`), Steam Community | FM27 `27.2.x` | `STRONGLY SUPPORTED` |
| COM-07 | FM27 `27.2.x` Meta Formations, Player Traits Override, Known Bugs & Open-Source Tools (`FMMatchLens`, `FMLibreEditor`, `fmsave`, `FM27AutoReadMessages`) | FM-Arena, FMScout, Reddit (`r/footballmanagergames`), SI Forums, GitHub (`FM Dugout` / BepInEx IL2CPP repos) | FM27 `27.2.x` | `EXPERIMENTAL` / `STRONGLY SUPPORTED` |
| COM-06 | FM-Arena FM27 Attribute & Pre-Match Roll Tests | `fm-arena.com` ("FM27 New Player Attribute Test", "FM27 match engine: what we know so far", Work Rate/Pressure/Consistency studies) | FM27 | `EXPERIMENTAL` (isolated simulations, not official SI code) |

## Round 8 • 2026-12-26 • FM27 27.2.1+2536568 • Unity 6000.3.18f1-custom2

- LOC-10 VERIFIED • LOC-01/data/game_simulation/languages.fmf → english.ltc • inspector TOC + decoded offsets, text only.
- LOC-11 VERIFIED • LOC-01/data/game_simulation/training.fmf → training_sessions.jsb • inspector fmf-jsb, raw fields only.
- LOC-12 VERIFIED • LOC-01/fm_Data/StreamingAssets/aa/StandaloneWindows64/ui-styles_assets_default.bundle raw fragments + LOC-03/05/08 snapshot. Runtime selectors and post-match status UNKNOWN.
- WEB-08 VERIFIED [SI 27.2.1](https://community.sports-interactive.com/forums/topic/614023-fm27-update-2721-changelist/) • [forum reply](https://community.sports-interactive.com/forums/topic/613933-details-on-upcoming-minor-fm27-update/) 27.2.2 HYPOTHESIS only. Later release UNKNOWN.
- [Methods and limitations](../game-mechanics/round-08-evidence.md)

## Round 9 • 2026-12-26 • FM27 27.2.1+2536568 • Unity 6000.3.18f1-custom2

- LOC-13 VERIFIED • LOC-01/fm_Data/StreamingAssets/aa/StandaloneWindows64/ui-visualtreeassets_assets_gameworldvisualtreeassetpreload.bundle • UnityPy 1.25.2 typetree, m_path only, SHA256 prefix 187fda11a002093c.
- LOC-14 VERIFIED • LOC-09 training_schedule_templates.jsb and training_schedule_templates_fmc.jsb counted separately across three slots, english.ltc decoded offsets. Static templates and text only.
- LOC-15 VERIFIED • Same directory as LOC-13, ui-styles_assets_default.bundle (SHA256 prefix d42b04aa0c576133) and ui-visualtreeassets_assets_matchvisualtreeassetpreload.bundle (ddc192e4c76aa32c). Serialized selector and class matches only.
- LOC-16 VERIFIED • LOC-05 lines 23/244, LOC-08 lines 194–237/774, LOC-07 catalog + decompressed CRC32. Replay context STRONGLY SUPPORTED, successful rendering UNKNOWN.
- WEB-09 VERIFIED • [Kyle Brown, SI Staff, 15 Dec 2026](https://community.sports-interactive.com/forums/topic/614008-fm27-update-2721-changelist/) indexed announcement 27.2.1, same publisher as WEB-08. Subsequent release UNKNOWN.
- [Round 9 methods and limitations](../game-mechanics/round-09-evidence.md)

## Round 10 • 2026-12-26 • FM27 27.2.1+2536568 • Unity 6000.3.18f1-custom2

- R10-O1–O10 • [Official publication dates and limitations](../game-mechanics/round-10-official.md) • VERIFIED for cited announcements only. Later PC release UNKNOWN.
- R10-T1–T7 • [Original experiments, languages and comparison limits](../tactics/round-10-experiments.md) • EXPERIMENTAL / HYPOTHESIS. No validated match outcomes in the target save.
- R10-D • [Schedules, language offsets and training sources](../player-development/round-10-development.md) • VERIFIED records, training outcomes UNKNOWN.
- R10-L1–L7 • [Read-only methods, field IDs and primary technical links](../game-mechanics/round-10-evidence.md) • LOC-01/02/05/07/08, media.fmf, filters.fmf, format.fmf, 2700_fm.xml, gameworld UI, Unity and BepInEx documentation. VERIFIED file contents only.
- R10-Q • [CSV checks](../experiments/tactical-testing-framework.md) • VERIFIED on synthetic fixtures only.
