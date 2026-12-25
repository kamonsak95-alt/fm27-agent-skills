# FM27 BepInEx IL2CPP Interop API Surface & Container Formats (`27.2.1`)

- **Topic**: Verified C# metadata surface of FM27 BepInEx 6 interop DLLs, safe UI/tactics/graphics hook targets, `catalog.bin` CRC32 storage, and `.fmf` v8 Zstandard container header (`GAP-09` closed).
- **Game Version**: FM27 `27.2.1+2536568` (Unity `6000.3.18f1-custom2`, BepInEx `6.0.0-be.785`)
- **Inspection Method**: Pure-Python read-only ECMA-335 PE/.NET CLI metadata parsing of `<FM27_INSTALL_DIR>\BepInEx\interop\*.dll` (zero code execution, zero writes).
- **Confidence Level**: `VERIFIED` (local ground truth `LOC-01`)
- **Last Verification Date**: `2026-12-25`

> [!IMPORTANT]
> **Critical Correction from Round 1**: `SIShared.Skinning.dll` is **NOT** a UI stylesheet/skinning assembly! Metadata inspection proves it holds **3D skeletal mesh bone skinning** types (`SavedAnimationState`, `SIShared.Skinning.UpdateBoneTransforms`, `SIShared.Skinning.CustomAnimationState`). UI stylesheet and skin management live in **`SI.UI.dll`** and **`FM.UI.dll`**.

---

## 1. Key Interop Assembly Inventory (`VERIFIED`)

| Assembly | Size | TypeDefs | Methods | Fields | Primary Responsibility |
| :--- | ---: | ---: | ---: | ---: | :--- |
| `FM.UI.dll` | 10,144,768 B | 2,786 | 49,918 | 37,498 | Game UI screens, tactics enums/modules, binding/panel-driven stylesheet configs, `GameUISkinManager` |
| `SI.Bindable.dll` | 5,373,952 B | — | — | — | SI data-binding handlers connecting native sim data to UI Toolkit |
| `FM.Graphics.dll` | 2,151,424 B | — | — | — | 3D kits, character builder, `AppearanceOutfitObject` |
| `FM.Match.dll` | 1,828,352 B | 528 | 8,760 | 5,912 | 3D match presentation, cameras, cutscenes, crowd mood, `CommentaryEventDefinitionsGroup` (64 values) |
| `SI.UI.dll` | 1,681,408 B | 502 | 7,653 | 5,366 | Core UI Toolkit orchestration (`StylesheetManager`, `PanelLayerSettings`, `AsyncUIPanel`, focus/animation) |
| `FM.GamePlugin.dll` | 444,416 B | 146 | 1,292 | 2,246 | Managed↔native bridge (`GamePlugin`, `GameInteropSubsystem`, `ActionID`, `InteropEventIDs`, `UiRecordID`) |
| `SI.Match.dll` | 91,648 B | 73 | 161 | 1,271 | Match enums (`SetPieceType` 18, `TacticsPanelClosingState` 3, `CrowdMood` 69, `SkinTone` 21, `StageType` 12) |
| `FM.GameSimulation.dll` | 70,144 B | 21 | 325 | 246 | Simulation-side `FM.UI` bridge types |
| `SI.MatchTypes.dll` | 54,272 B | 2 | 0 | 1,238 | `SI.MatchTypes.CommentaryEventDefinitions` (1,237 values) |
| `SI.Addressables.dll` | 28,160 B | 15 | 118 | 67 | `SIAssetBundleProvider`, `CatalogInfoData`, `MappingUtils`, **`Force.Crc32`** |
| `SIShared.Skinning.dll` | 20,992 B | 5 | 93 | 54 | **3D skeletal animation bone skinning** (NOT UI skins!) |

*Note*: Proprietary match-simulation decision logic lives natively inside `GameAssembly.dll` / native C++ plugin (`game_plugin_impl.cpp`); `SI.Match.dll` and `SI.MatchTypes.dll` expose enums/types only, not attribute-weighting formulas (`GAP-06` remains `UNKNOWN`).

---

## 2. Verified C# Hook Points by Modding Task

### A. Managed ↔ Native Simulation Bridge (`FM.GamePlugin.dll`)
- `FM.GamePlugin.GamePlugin` (`: SI.Marshalling.Plugin`): `Tick`, `WaitForReplies`, `SendEvent`, `SendSicoreEvent`, `OpenChannels`, `PerformChannelActions`, `UpdateChannelData`, `HandleInputMethodChange`, `OnPreShutdown`, `add_OnChannelDataChange`.
- `FM.GamePlugin.GameInteropSubsystem`: `RegisterActionHandler`, `RegisterConditionalActionHandler`, `OpenChannel`, `CloseChannel`, `AddData`, `SetData`, `ReleaseData`, `ProcessReplies`.
- `FM.GamePlugin.GameReceiver` (`: IPluginDataReceiver`): `SendEvent`, `SendDataResponse`, `LanguageChanged`.
- Core bridge enums:
  - `FM.GamePlugin.ActionID`: **236 values** (e.g., `ScoutTeam`, `Editor`, `BecomeUnsackable`, `CompetitionFixturesLink`, `CompetitionTeamStatsLink`).
  - `FM.GamePlugin.InteropEventIDs`: **895 values** (e.g., `EventFmxCreateGame`, `EventFmxLoadGame`, `EventFmxDatabaseLoadedQuickStart`).
  - `FM.GamePlugin.UiRecordID`: **146 values** (`Calendar`, `ClubBudgetAdjustment`, `ArrangeFriendly`, `BuyOrSellPlayerImmediately`, etc.).
  - `FM.GamePlugin.ChannelActionMode`: **10 values** (`AddNode`, `RemoveNode`, `OpenChannels`, `AddData`, `SetData`, etc.).
  - `FM.GamePlugin.InputType`: **3 values** (`Mouse`, `Touch`, `Gamepad`).

### B. UI Toolkit Stylesheet & Skinning Hooks (`SI.UI.dll` & `FM.UI.dll`)
- `SI.UI.StylesheetManager`:
  - Key methods: `get_CurrentStyleSheets`, `SetAdditionalStyleSheets`, `CollectConfigStyleSheets`, `ClearAdditionalStyleSheets`, `UpdateAllConfigStyling`, `ApplyStyleSheets`, `GetClearStyleCacheMethod`, `ComputeScaleLevel`.
  - **Best safe Harmony/BepInEx injection point** for runtime USS stylesheet overrides without touching `.bundle` files on disk!
- `SI.UI.RulesBasedStyleSheetConfigBase` (`: UnityEngine.ScriptableObject`) subclasses:
  - In `SI.UI.dll`: `AlwaysApplyStylesheetConfig`, `ColourBlindSettingStylesheetConfig`, `InputTypeStylesheetConfig`, `PlatformResolutionScaleStylesheetConfig`, `ResolutionScaleStylesheetConfig`, `EditorOnlyStylesheetConfig`, `FM.UI.ConfigDependantStylesheetConfig`, `FM.UI.DebugOnlyStylesheetConfig`.
  - In `FM.UI.dll`: `BindingDrivenStylesheetConfig`, `BindingSelectableStylesheetConfig`, `BindingSelectionDrivenStylesheetConfig`, `LanguageDirectionStylesheetConfig`, `LanguageNameOrderStylesheetConfig`, `PanelDrivenStylesheetConfig`.
- `SI.UI.PanelLayerSettings`: `GetLayer`, `GetLayerNames`, `GetLayerAtSortOrder`, `GetLayerSettings`.
- `SI.UI.AsyncUIPanel` (`: UnityEngine.MonoBehaviour`): `Start`, `OnDestroy` (holds `m_panelSettings`, `m_sourceAsset`).
- `FM.UI.GameUISkinManager`: `get_Skin` returning `FM.UI.GameUISkin` (`FM`, `FMC`).

### C. Tactics UI Modules & Debug References (`FM.UI.dll`)
- `FM.UI.TacticRoleHandlerModule` (`: UnityEngine.ScriptableObject`): `Init`, `Destroy` (`m_rolePanel`, `m_instructionsPanel`).
- `FM.UI.TacticRoleMenuModule` (`: UnityEngine.ScriptableObject`): `Init`, `Destroy`, `m_roleOptionRowTemplate`.
- `FM.UI.TacticTeamInstructionData`, `TacticTeamInstructionEntry`, `TacticalTweakData`, `TacticalTweakEntry`.
- Diagnostic references present: `DebugPlayerWeeklyTacticalEffectivenessReference`, `DebugTeamMatchTacticalEffectivenessReference`, `BoardTacticsFeedbackReference`.

### D. Addressables Bundle Loading & CRC Verification (`SI.Addressables.dll`)
- `SI.Addressables.Runtime.SIAssetBundleProvider` (`: AssetBundleProvider`): `Provide`, `Retry`, `add_OnRetry`, `add_OnLoadFailed`.
- `SI.Addressables.CatalogInfoData`: `CatalogUID`, `AliasTable`, `Filename`.
- `Force.Crc32` namespace (2 types) confirms CRC32 verification integration.
- **Direct byte verification inside `aa\catalog.bin` (3,326,884 B)**:
  - Each bundle entry stores the path string (e.g. `StandaloneWindows64\ui-fonts_assets_production.bundle`), a length-prefixed 32-char MD5 hex string, metadata uint32 fields, and a **little-endian uint32 CRC32** value:
    - `ui-fonts_assets_production.bundle`: bytes `\xc4\x96\x96j` → `0x6a9696c4` (exact match to `Player.log`: `Provided 6a9696c4`).
    - `ui-visualtreeassets_assets_matchvisualtreeassetpreload.bundle`: bytes `\xfb;\xee\x95` → `0x95ee3bfb` (exact match to `Player.log`: `Provided 95ee3bfb`).
  - Raw whole-file `zlib.crc32` differs from Unity's `calculated` CRC (`4cc116d0` vs `72c28fdc`; `49012a3f` vs `63218f91`) because Unity computes AssetBundle CRC over internal uncompressed/content data rather than raw compressed container bytes. Do **not** blindly patch raw file CRCs into `catalog.bin`.

### E. Character Appearance Hook Regression Check (`FM.Graphics.dll`)
- `FM.Graphics.CharacterBuilder.AppearanceController.AppearanceOutfitObject` methods in `27.2.1`:
  `get_IsSuit`, `get_HasTie`, `get_OutfitRenderers`, `get_SkinMaterialRenderers`, `get_RecolourableRenderers`, `get_BlendShapeRenderers`, `Awake`, `OnDestroy`, `Recolour`, `Colourise`, `ColouriseMaskRegion`, `DecodeLutIndex`, `IsColourisable`, `IsMaskColourisable`, `RestoreTransforms`, `SetGIEnabledState`.
- **`SetOutfitMaterial` does NOT exist** in FM27 `27.2.1`, proving why `Tracksuit Manager 0.1.0` logs a method-not-found warning on startup.

---

## 3. Verified `.fmf` v8 Container Format (`VERIFIED`)

Tested read-only with Python `3.14.6` built-in `compression.zstd`:
- Magic header (bytes `0..7`): `b'\x02\x01fmf.\x08\x00'` (format version `8`).
- Zstandard frames (`28 B5 2F FD`) begin at byte offset **`26`** and are concatenated multi-frame streams:
  - `constants.fmf` (`1,218` B): `5` zstd magic hits, `frame0` decompresses `51` → `38` bytes (`DARK_LUMINANCE_CUTOFF`).
  - `training.fmf` (`6,496` B): `frame0` decompresses to UTF-8 XML (`<boolean id="preload" value="false"/>`).
  - `simatch.fmf` (`1,349,976` B): `327` zstd magic hits, `frame0` decompresses `1,767` → `3,880` bytes (contains instruction/complexity keys such as `MAX_COMPLEXITY_PER_PLAYER`, `MAX_PLAYERS_FOR_COMPLEXITY`).
  - `languages.fmf` (`209,716,074` B): same `fmf.\x08` + Zstandard signature.
- Prototype reader/inspector can inspect read-only metadata cleanly using Python `3.14+` `compression.zstd` with zero third-party packages.

---

## 4. Compatibility Notice: BepInEx Regeneration Rule

Every FM27 Steam patch (`27.2.0` → `27.2.1`, `27.2.1` → future) updates `GameAssembly.dll` and `catalog.bin`. After a Steam patch:
1. Check `BepInEx\LogOutput.log` for `method not found` or `Il2CppInterop` warnings.
2. Delete `BepInEx\interop\` only when instructed by the loader/author to regenerate interop wrappers against the new `GameAssembly.dll`.
3. Never assume plugins built for `27.2.0` remain hook-compatible on `27.2.1`+.
