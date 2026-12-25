# FM27 Local File & Runtime Architecture (Verified Read-Only Inspection)

- **Topic**: Verified Football Manager 27 installation, Unity 6 runtime, Addressables, native SI core resource roots, and BepInEx IL2CPP ecosystem
- **Game Version**: FM27 Patch `27.2.1` (Editor `27.2.1+2536568`, Unity `6000.3.18f1-custom2 (e059c674ff0f)`)
- **Verification Method**: Direct read-only filesystem inspection of `<FM27_INSTALL_DIR>`
- **Confidence Level**: `VERIFIED`
- **Last Verification Date**: `2026-12-25`

---

## 1. Hybrid Architecture Overview

Football Manager 27 runs on a **hybrid architecture**:
1. **Unity 6 Frontend & Presentation Layer** (`fm.exe`, `UnityPlayer.dll`, `GameAssembly.dll` 61.96 MB):
   - Engine build: `6000.3.18f1-custom2 (e059c674ff0f)`.
   - Scripting backend: **IL2CPP** (`fm_Data\il2cpp_data`, `ScriptingAssemblies.json` with 208 assemblies).
   - Rendering: Direct3D 12 (`D3D12\D3D12Core.dll`), graphics jobs enabled (`gfx-enable-gfx-jobs=1`, `gfx-threading-mode=6` in `boot.config`).
   - UI Framework: **Unity UI Toolkit (`UnityEngine.UIElementsModule.dll`)** paired with SI's proprietary UI & binding assemblies (`FM.UI.dll`, `SI.UI.dll`, `SI.Bindable.dll`, `SI.Bindable.Reference.Core.dll`). *(Note: `SIShared.Skinning.dll` is **3D skeletal animation bone skinning**, NOT UI skins — verified in Round 2!)*
2. **Native Sports Interactive Simulation Core** (`FM.GameSimulation.dll`, `SI.Match.dll`, `SI.MatchShared.dll`, `SI.Data.dll`, `SI.Interop.dll`, `SI.Marshalling.dll`):
   - Controlled via `special folders.xml` (`sicore::FILE_MANAGER` / `siapplication::RESOURCE_MANAGER`), where earlier `resource_root="true"` entries override later roots.

---

## 2. Verified Installation Directory Map

| Path (relative to FM27 root) | Role & Verified Contents | Evidence |
| :--- | :--- | :--- |
| `fm.exe` | Unity 6000.3.18f1-custom2 launcher (682 KB) | `VERIFIED` |
| `GameAssembly.dll` | Compiled IL2CPP game logic (61.96 MB) | `VERIFIED` |
| `special folders.xml` | Maps native SI resource roots (`app_data_folder`, `database_folder`, `comps_folder`, `editor_folder`, `sianim_folder`, `match_folder`, `simatchshared_folder`, `tables_folder`) | `VERIFIED` |
| `fm_Data\StreamingAssets\aa\` | Unity Addressables catalog (`catalog.bin`, `catalog.hash`, `settings.json`, `AddressablesLink\link.xml`) | `VERIFIED` |
| `fm_Data\StreamingAssets\aa\StandaloneWindows64\` | AssetBundles (`.bundle`) for UI, characters, stadiums, shaders, scenes, gamemodules | `VERIFIED` |
| `data\game_simulation\` | Native simulation assets (`test match\match_female.pkm`, `versus comps\*.xml`) | `VERIFIED` |
| `shared\data\database\db\2700\` | FM27 base database (`2700_fm`, `dbc`, `edt`, `lnc`); older folders `2300`..`2620` retained for save-game import compatibility | `VERIFIED` |
| `shared\data\sicomps\comps.dbc` | Core competition definitions | `VERIFIED` |
| `shared\data\sianim\` | JSON animation schemas (`schemas\*.json` e.g., `kick_rabona.json`, `tackle_sliding.json`, `gk_save_parry_dive.json`) + `skeletons\male`, `female` | `VERIFIED` |
| `BepInEx\` (modded install) | IL2CPP mod loader (`version.dll` + `doorstop_config.ini` + `.NET 6.0` CoreCLR in `dotnet\`, `BepInEx\interop\`, `BepInEx\plugins\`, `BepInEx\config\`) | `VERIFIED` |

---

## 3. Verified Unity Addressables Bundle Groups (`StreamingAssets\aa\StandaloneWindows64`)

Key UI & Skinning bundles discovered directly on disk:
- `ui-visualtreeassets` (6 bundles) — Compiled UXML layouts (VisualTreeAssets)
- `ui-styles` (8 bundles) — Compiled USS stylesheets (StyleSheets)
- `ui-fonts` (10 bundles) — Font assets
- `ui-icons` (6 bundles) & `ui-iconspriteatlases` (4 bundles) — Icon textures and sprite atlases
- `ui-backgrounds` (6 bundles) & `ui-prematch-backgrounds` (5 bundles) — Background graphics
- `ui-factoryxml` (1 bundle), `ui-datacollections` (1 bundle), `ui-calendar` (1 bundle), `ui-bounds` (1 bundle), `ui-credits` (1 bundle)
- `sibindable` (1 bundle), `gamemodules` (7 bundles), `shaders` (66 bundles), `scenes` (12 bundles)

**Implication for Skinning**: Unlike FM24 (loose `.xml` panel files in `Documents\...\skins\`), FM27 compiles its UI layouts and styles into **Unity Addressables `.bundle` archives** (`ui-visualtreeassets`, `ui-styles`, `ui-fonts`, etc.) using Unity UI Toolkit (`UIElements`).

---

## 4. Key C# / IL2CPP Assemblies (`fm_Data\ScriptingAssemblies.json`)

Out of 208 assemblies, the core SI/FM assemblies are:
- **Simulation & Match**: `FM.GameSimulation.dll`, `FM.Match.dll`, `SI.Match.dll`, `SI.MatchShared.dll`, `SI.MatchTypes.dll`, `SI.MatchDevUI.dll`
- **UI & Binding**: `FM.UI.dll`, `SI.UI.dll`, `SI.Bindable.dll`, `SI.Bindable.Reference.Core.dll`, `UnityEngine.UIElementsModule.dll`
- **Data & Interop**: `SI.Core.dll`, `SI.Data.dll`, `SI.Interop.dll`, `SI.Marshalling.dll`, `SI.Addressables.dll`, `FM.GameConfig.dll`, `FM.GamePlugin.dll`
- **Graphics, Animation & World**: `FM.Graphics.dll`, `SI.Graphics.dll`, `SI.Anim.dll`, `SIShared.Skinning.dll` *(3D bone skinning)*, `SI.CityGen.dll`, `SI.Audio.dll`

---

## 5. Verified `.fmf` v8 & `.jsb` Container Formats (Round 3 — `VERIFIED`)

Verified read-only on `constants.fmf`, `training.fmf`, `tables.fmf`, `simatchshared.fmf`, `simatch.fmf`, `editor.fmf`, `format.fmf`, `basic comps.fmf`, `settings.fmf`, and `languages.fmf` (`209.7 MB`):

1. **`.fmf` v8 Archive Layout**:
   - Bytes `0..5`: magic `\x02\x01fmf.` · Byte `6`: version `0x08` · Bytes `7..8`: `0x0000`.
   - Bytes `9..16`: `u64` LE `toc_off` (**actual TOC zstd frame begins at `toc_off + 18`**).
   - Bytes `17..24`: `u64` LE header size (`17`) · Byte `25`: flag (`0x03` standard archives; `0x04` `languages.fmf`).
   - Data payloads start at byte **`26`** (each entry independently compressed with Zstandard `\x28\xb5\x2f\xfd`, decoded natively in Python `3.14` `compression.zstd`).
   - Decompressed TOC is a recursive directory tree: `u32 name_len + name`, `u32 file_count`, files (`name`, `ext`, `u64 off`, `u64 csz`, `u64 usz`, `u64 t1`, `u64 t2`), `u32 subdir_count`, child directories.
2. **SI `.jsb` Compact Binary JSON Format**:
   - 1-byte tag: `low nibble = type`, `high nibble = inline count/value`.
   - `0xA` object (`hi-1` keys, bare `u8 len + key`; `hi=0 → u32 count`) · `0x9` array (`hi-1`; `hi=0 → u32 count`) · `0x8` string (`hi-1`; `hi=0 → u32 len`) · `0x7` float64 (`hi=0 → 8B LE`; inline `hi=1 → 0.0` [verified `1,706×` in `qme_distribution_data.jsb`, `601/601` 10-bin vectors sum to `1.00000000`], `hi=2 → 0.5`, `hi=3 → 1.0`) · `0x5` u64 LE · `0x4` u32 LE · `0x2` i32 (`hi=0 → 4B LE`; inline `hi-8`) · `0x1` bool · `0x0` false/null.
3. **Key Stock Archives Verified**: `shared\data\simatch.fmf` (`326` files: xG models, Tactical Effectiveness/Complexity/Training constants, `oop_attributes_scoring.jsb`, `qme_distribution_data.jsb` [`3,307` rows], `player_ratings_data.jsb`, `momentum_weightings_data.jsb`, `weights.jsb` [`v0`/`v1`], `tactics\styles.xml` [`preferred_roles` uses legacy `TPRF_*` IDs `3..47`], `11` `.stra` [`\x03\x01rts.`], `90` `.tac` presets [`\x03\x01cat.`]), `data\game_simulation\languages.fmf` (`26` files incl. `english.ltc` `23.7 MB` decompressed, magic `\x03\x01ctl.`), `data\game_simulation\training.fmf` (`5` files: `6` categories, `59` sessions, `99` full + `56` FMC templates), `data\game_simulation\constants.fmf` (`4` files), `shared\data\shared\tables.fmf` (`3` files: `aerial_reach.jsb`, `jumping_reach.jsb`, `config.xml`).
4. **`.stra` / `.tac` Binary Headers (Round 4 — `VERIFIED`)**:
   - `.stra` (`simatch/tactics/*.stra`): magic `\x03\x01rts.`, carries style flags and reversed FourCC tag (`ETAC`, `TNOC`, `GEGE`, `IKIT`, `TREV`, `GNIW`, `TUOR`, `IULF`, `ERID`, `KRAP`, `LLUN`) + string label (e.g., `LATEST_catenaccio`).
   - `.tac` (`simatch/tactics/<style>/*.tac`): magic `\x03\x01cat.`, embeds a `.stra` strategy block (`ETAC` marker + label e.g. `Custom Catenaccio`). *(Full byte-level IP/OOP slot layout inside `.tac` remains `UNKNOWN` — read-only header check only.)*

## 6. Round 2–5 Resolution & Remaining Limitations

- **Resolved in Round 2 (`2026-12-25`)**: `catalog.bin` little-endian uint32 CRC32 layout verified (`Force.Crc32`), `FM.GamePlugin.dll` / `FM.UI.dll` / `SI.UI.dll` / `SI.Addressables.dll` / `FM.Graphics.dll` metadata documented in [fm27-interop-api-surface.md](file:///modding/fm27-interop-api-surface.md).
- **Resolved in Round 3 (`2026-12-25`)**: Full `.fmf` v8 TOC + `.jsb` decoding built into `prototypes/skin-inspector/inspect_fm27_assets.py`. Binary `.bundle` asset contents remain read-only/unmodified (safety boundary respected).
