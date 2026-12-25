# FM27 Pre-Game Editor & Advanced Rules Engineering

- **Topic**: `Football Manager 27 Editor` (`27.2.1+2536568`) architecture, Basic vs Advanced Rules, `.fmf` workflow, validation, and common pitfalls
- **Game Version**: Editor 27 `27.2.1+2536568`
- **Confidence Level**: `VERIFIED` (installation/files) / `STRONGLY SUPPORTED` (Advanced Rules workflow)
- **Last Verification Date**: `2026-12-25`

---

## 1. Editor 27 Technical Profile (`VERIFIED`)

- Path: `<STEAM_LIBRARY>\steamapps\common\Football Manager 27 Editor\editor.exe`
- Engine: Native C++ SI application (52.24 MB), NOT Unity.
- Key data archives in `data\`:
  - `format.fmf` (375 KB) — Defines every exposed database field, widget type, and validation range in Editor 27.
  - `basic comps.fmf` (96 KB) — Templates for Basic Nation/Continental Rules.
  - `panels.fmf`, `skins.fmf`, `menus.fmf`, `graphics.fmf`.
- User output folder: `Documents\Sports Interactive\Football Manager 27\editor data\` (`.fmf` files).

---

## 2. Basic Rules vs. Advanced Rules

| Feature | Basic Rules | Advanced Rules |
| :--- | :--- | :--- |
| **Use Case** | Simple league additions, basic promotion/relegation, standard cups | Complex multi-tier pyramids, split seasons, custom playoffs, custom squad registration, continental qualification, TV/prize structures |
| **Reversibility** | Can convert Basic -> Advanced | **One-way conversion** — cannot revert to Basic without losing custom rules. Always back up the `.fmf` file first! |
| **Validation** | Fast automatic check | Requires explicit **Test Rules** verification for every division/cup before FM27 will allow selecting the `.fmf` in a new save |

---

## 3. Safe Database Modding Workflow

1. **Backup First**: Save versioned snapshots (`my_mod_v01_basic.fmf`, `my_mod_v02_advanced.fmf`) before converting to Advanced Rules or making bulk edits.
2. **Modular Separation**: Keep **Data/Transfer edits** separate from **Nation/Competition Rule edits** (mirrors verified community pattern: `00.Transfers.fmf`, `01.EnhancedDB.fmf`, `02.LeagueRules.fmf`).
3. **Verify Rules in Editor 27**: Run `Rules -> Test Rules` until **0 errors** across all tiers (verify team counts, promotion/relegation parity, fixture date clashes, and season update day).
4. **In-Game Holiday Simulation Test**: Start a clean test save in FM27 with the `.fmf` enabled and holiday **2–3 full seasons** to catch:
   - Season rollover hangs (wrong season update day or unresolved playoff)
   - Missing continental qualifiers
   - Broken squad registration windows or invalid fixture dates.
5. **Version Pinning**: Record the exact FM27 DB version (`2700`, `2720`, etc.) and patch (`27.2.1`) in the mod's changelog; major winter data updates can shift UIDs or break Nation Rules.
