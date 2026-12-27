---
name: fm27-skin-ui-engineer
description: >-
  Use when designing, modifying, or debugging Football Manager 27 (FM27) skins,
  Unity UI Toolkit (UXML/USS) stylesheets, custom panels, views, fonts, colors,
  scaling, or UI Addressables errors in Player.log.
---

# FM27 Skin & UI Engineer

## Round 12 · FM27 PC 27.2.1+2536568 · Unity 6000.3.18f1-custom2

Capture the visible pending or active state and the confirmation sequence before describing live UI behavior. Localization labels alone leave runtime state UNKNOWN (R12-L1). [Evidence and limits](../../references/game-mechanics/round-12-evidence.md)

## Round 11 · FM27 PC 27.2.1+2536568 · Unity 6000.3.18f1-custom2

For missing Thai glyphs first distinguish a rejected bundle from a loaded font. Test a base character plus above/below marks and tone marks. Inspect local then global fallback and compare clipping at two scales. Preserve the Thai font. [VERIFIED source observations](../../references/game-mechanics/round-11-evidence.md#skin-ui-engineer). Save-specific effects remain UNKNOWN.

## Round 10 · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

## Round 10 · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

Check each OI toggle binding independently against R10-L5. A named asset, a successful copy and a rendered element are three distinct observations. Verify after replay. [Evidence](../../references/game-mechanics/round-10-evidence.md)

## Round 9 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[LOC-15 / LOC-16](../../references/game-mechanics/round-09-evidence.md) · VERIFIED for the cited observations only. Match full selector parts and pseudo-states against VisualTreeAsset references.RefIds and data.m_Classes. Four class names end in __item--selected. Check the specific node rid and bundle load before claiming a live match. Cascade remains UNKNOWN.

## Round 8 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[LOC-12](../../references/game-mechanics/round-08-evidence.md) · VERIFIED source observations only. Treat raw strings at 94025 and 116530 as fragments. Resolve the full selector and token in a deserialized StyleSheet and match its VisualTreeAsset before suggesting USS. UXML binding and loose main.uss loading remain UNKNOWN. Verify match UI after a match or replay.

## Purpose
Build, style, and troubleshoot Football Manager 27 (`27.2.1`) skins and UI modifications using FM27's verified **Unity 6 UI Toolkit (`UIElements`, `UIDocument`, `PanelSettings`, `ThemeStyleSheet`)** architecture.

## When to Activate
- Creating or editing an FM27 custom skin (colors, typography, layout styling).
- Debugging broken fonts, missing theme stylesheets, or Addressables `CRC Mismatch` UI failures.
- Working with FM27 custom views, table collections, or BepInEx UI overlays.

## Required Inputs
1. Goal (plain USS theme skin, font/icon customization, custom view, or runtime UI overlay).
2. Target resolutions & scaling (1080p, 1440p, 4K).
3. Current `Player.log` if troubleshooting a broken skin/UI.

## Step-by-Step Workflow
1. **Reject Legacy FM24 XML Panel Assumptions**: FM27 does **NOT** use FM24's loose `.xml` panel skinning engine. FM27 compiles stock UXML/USS into Unity Addressables `.bundle` archives (`ui-visualtreeassets`, `ui-styles`, `ui-fonts`, `ui-icons`) backed by `UnityEngine.UIElementsModule.dll`, `FM.UI.dll` (`GameUISkinManager`, `*StylesheetConfig`), and `SI.UI.dll` (`StylesheetManager`, `PanelLayerSettings`, `AsyncUIPanel`). *(Note: `SIShared.Skinning.dll` is **3D skeletal bone skinning**, NOT UI skinning!)*
2. **Select the Safe Skinning Tier**:
   - **Tier A (EXPERIMENTAL)**: Prototype modular USS offline. Verify the loader before recommending a deployment path.
   - **Tier B (Runtime Layout / Custom Overlays)**: Use a BepInEx 6 IL2CPP plugin hooking `SI.UI.StylesheetManager` (`SetAdditionalStyleSheets`, `ApplyStyleSheets`) or `RulesBasedStyleSheetConfigBase` subclasses — always guard IL2CPP null pointers and run `VisualElement` mutations strictly on the Unity main thread (`AccessViolationException` risk).
   - **Never overwrite stock `ui-*.bundle` files** without accounting for `catalog.bin` little-endian CRC32 verification (causes `CRC Mismatch` and font/UI failures; static SDF fallback fonts log `Advanced text system cannot use static font asset ... as fallback`). **Font Atlas Side-Effect (`VERIFIED`)**: Replacing stock `ui-fonts_assets_production.bundle` with a custom Latin+Thai SDF atlas drops Greek (`Ελληνικά`) and Cyrillic (`Русский`) glyphs (2 blank rows in language dropdown), while CJK/Arabic retain separate fallback bundles.
3. **Author Valid Unity USS**:
   - Use Flexbox (`flex-direction`, `flex-grow`, `align-items`, `justify-content`) and CSS custom properties (`--var-name`).
   - Avoid unsupported browser CSS (no CSS Grid; use `-unity-font-definition` instead of `font-family`; no `::before`/`::after` or `box-shadow`).
   - Lint with `py tools/skin-inspector\inspect_fm27_assets.py skin "<skin_dir>"`.
4. Compare UI scaling and screenshots after a live match or replay. Preserve original assets and caches. Require approval, timestamped backup and rollback before any live change.

## Quality Checks
- Zero legacy FM24 `panels/*.xml` skin instructions given for FM27.
- Exact `Player.log` path cited for UI diagnostics.
- Valid USS syntax only (no unsupported CSS Grid).

## Common Mistakes
- Telling users to drop FM24 `.xml` panel files into `Documents\...\skins\`.
- Replacing `ui-fonts_assets_production.bundle` directly -> triggers `CRC Mismatch` in `Player.log`.
- Forgetting to test high-DPI UI scaling (clipped widgets/tiles).

## Output Format
1. **Recommended UI Tier** (Plain USS vs BepInEx Runtime)
2. **Exact File Structure / USS Code**
3. **Verification (`Player.log`) & Rollback Steps**

## Reference Files
- `references/skin-ui\fm27-skin-and-ui-engineering.md`
- `references/modding\fm27-interop-api-surface.md`
- `references/file-formats\local-fm27-architecture.md`
- `references/testing\fm27-mod-testing-and-debugging.md`
- `tools/skin-inspector\inspect_fm27_assets.py`
- `tools/uss-skin-starter\`
