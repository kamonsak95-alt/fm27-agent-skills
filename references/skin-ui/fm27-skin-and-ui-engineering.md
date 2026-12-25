# FM27 Skin & UI Engineering (Unity 6 UI Toolkit)

- **Topic**: FM27 UI architecture (`UIElements`, `UIDocument`, `PanelSettings`, `ThemeStyleSheet`), Addressables `.bundle` CRC enforcement, USS skinning, and debugging
- **Game Version**: FM27 `27.2.1` (Unity `6000.3.18f1-custom2`)
- **Confidence Level**: `VERIFIED` (local bundles, assemblies, and `Player.log`) / `STRONGLY SUPPORTED` (USS skinning workflow)
- **Last Verification Date**: `2026-12-25` (updated Round 2 with `SI.UI.dll` / `FM.UI.dll` / `catalog.bin` inspection)

---

## 1. Verified FM27 UI Stack (`VERIFIED`)

FM27 does **NOT** use FM24's legacy loose `.xml` panel skinning engine. It runs on **Unity 6 UI Toolkit (`UnityEngine.UIElementsModule.dll`)** backed by SI's custom binding layer:

| Component | Verified Artifact | Function |
| :--- | :--- | :--- |
| UI Runtime | `UnityEngine.UIElementsModule.dll`, `FM.UI.dll`, `SI.UI.dll` (`StylesheetManager`, `PanelLayerSettings`, `AsyncUIPanel`) | Renders `UIDocument` trees with `PanelSettings` and `ThemeStyleSheet`. *(Note: `SIShared.Skinning.dll` is **3D bone skinning**, NOT UI skinning — verified in Round 2!)* |
| Data Binding | `SI.Bindable.dll`, `SI.Bindable.Reference.Core.dll`, `sibindable` bundle | Connects native SI simulation data to UI Toolkit visual elements. |
| Compiled Layouts (UXML) | `ui-visualtreeassets` (6 `.bundle` files) | Compiled `VisualTreeAsset` definitions for screens, panels, widgets/tiles. |
| Compiled Styles (USS) | `ui-styles` (8 `.bundle` files) | Compiled `StyleSheet` rules (colors, typography, flexbox layout, spacing). |
| Fonts, Icons & Backgrounds | `ui-fonts` (10), `ui-icons` (6), `ui-iconspriteatlases` (4), `ui-backgrounds` (6), `ui-prematch-backgrounds` (5) | Visual assets packed in `fm_Data\StreamingAssets\aa\StandaloneWindows64\`. |

---

## 2. CRITICAL DISCOVERY: Unity Addressables CRC Verification (`VERIFIED`)

Observed directly in live `AppData\LocalLow\Sports Interactive\Football Manager 27\Player.log` (`27.2.1`):
```text
CRC Mismatch. Provided 6a9696c4, calculated 72c28fdc from data. Will not load AssetBundle 'aa\StandaloneWindows64\ui-fonts_assets_production.bundle'
CRC Mismatch. Provided 95ee3bfb, calculated 63218f91 from data. Will not load AssetBundle 'aa\StandaloneWindows64\ui-visualtreeassets_assets_matchvisualtreeassetpreload.bundle'
Advanced text system cannot use static font asset FM-Thai-Regular SDF as fallback.
No Theme Style Sheet set to PanelSettings NavigationLayerSettings, UI will not render properly
```

**Engineering Implications**:
1. `fm_Data\StreamingAssets\aa\catalog.bin` stores strict **little-endian uint32 CRC32** hashes (e.g., `\xc4\x96\x96j` = `0x6a9696c4`; `\xfb;\xee\x95` = `0x95ee3bfb`) checked via `Force.Crc32` / Unity Addressables (`SIAssetBundleProvider`).
2. Blindly replacing a stock `.bundle` (e.g., Thai font mod replacing `ui-fonts_assets_production.bundle` or match UI mod replacing `matchvisualtreeassetpreload.bundle`) **silently fails to load** and logs `CRC Mismatch` in `Player.log`, breaking fonts or layouts! Static SDF fonts also trigger `Advanced text system cannot use static font asset ... as fallback`.
3. Safe approaches for UI/Skin modding:
   - **Approach A (Recommended for styling/theming)**: Plain USS skins in `Documents\Sports Interactive\Football Manager 27\skins\<SkinName>\` (`skin.json` + `main.uss` importing `theme.uss` / `custom.uss`), selected via *Preferences > Skin*. Zero bundle tampering.
   - **Approach B (Advanced layout/injection)**: Use a **BepInEx IL2CPP** plugin hooking **`SI.UI.StylesheetManager`** (`SetAdditionalStyleSheets`, `ApplyStyleSheets`) or `RulesBasedStyleSheetConfigBase` subclasses (`PanelDrivenStylesheetConfig`, `BindingDrivenStylesheetConfig`, etc.) — see [fm27-interop-api-surface.md](file:///modding/fm27-interop-api-surface.md). Never overwrite stock bundles without a verified backup and catalog CRC handling.

---

## 3. Plain USS Skin Structure (`STRONGLY SUPPORTED`)

```text
Documents/Sports Interactive/Football Manager 27/skins/<SkinName>/
├── skin.json          # Skin metadata (name, author, version, entry stylesheet)
├── main.uss           # Root entry importing modular stylesheets in order
├── theme.uss          # Color palette CSS/USS custom properties (--color-*)
├── styles/
│   ├── fm-contracts.uss  # Maps native FM variable names to theme roles
│   ├── fm-defaults.uss   # Fallback native data defaults
│   └── *.uss             # Component-specific rules (navigation, panels, inbox, tactics)
└── custom.uss         # User overrides loaded last
```

Key USS styling rules (Unity UI Toolkit):
- Supports CSS-like selectors (`.class`, `#id`, `TypeName`, `:hover`, `:active`, `:disabled`, `:checked`), Flexbox layout (`flex-direction`, `flex-grow`, `align-items`, `justify-content`), and custom variables (`--var-name`).
- Does **NOT** support all browser CSS features (e.g., no CSS Grid, limited pseudo-elements, `-unity-font-definition` instead of standard `font-family`).
- **Font Atlas Caveat (`VERIFIED`)**: Replacing stock `ui-fonts_assets_production.bundle` with a Latin+Thai SDF atlas (e.g., `FM-Thai-Regular SDF`) drops Greek (`Ελληνικά`) and Cyrillic (`Русский`) glyphs in the language dropdown (causing 2 blank rows between `Türkçe` and `العربية`), while CJK/Arabic retain their separate fallback bundles.
- **BepInEx IL2CPP UI Hook Safety (`STRONGLY SUPPORTED`)**: Never mutate `VisualElement` trees off the Unity main thread or without IL2CPP null guards (risks native `AccessViolationException`).

---

## 4. Skin & UI Debugging Checklist

1. Inspect `AppData\LocalLow\Sports Interactive\Football Manager 27\Player.log` immediately after launch for:
   - `CRC Mismatch` (stale or patched stock bundle)
   - `No Theme Style Sheet set to PanelSettings`
   - USS parse errors / unknown selector warnings
2. Inspect `BepInEx\LogOutput.log` if using UI-injecting plugins.
3. Clear UI/Addressables caches (`AppData\Local\Sports Interactive\Football Manager 27\Caches\` and `AppData\LocalLow\Sports Interactive\Football Manager 27\Caching\`) after skin updates.
4. Test across multiple resolutions & UI scaling factors (1080p 100%, 1440p 100%/125%, 4K 150%) to catch clipped tiles/widgets and overflowing tables.
