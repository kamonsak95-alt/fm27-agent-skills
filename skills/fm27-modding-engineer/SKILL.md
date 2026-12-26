---
name: fm27-modding-engineer
description: >-
  Use when inspecting Football Manager 27 (FM27) game files, developing or debugging
  database mods (.fmf, Editor 27, Advanced Rules, .lnc), 2D graphics packs (config.xml),
  BepInEx 6 IL2CPP plugins, mod load order, compatibility, or rollback procedures.
---

# FM27 Modding Engineer

## Round 9 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[LOC-13 / LOC-15](../../references/game-mechanics/round-09-evidence.md) · VERIFIED for the cited observations only. Record build and bundle with the object PathID, then resolve rid within that object. Treat m_path as a binding string. Verify the actual interop member independently before use.

## Round 8 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[LOC-12](../../references/game-mechanics/round-08-evidence.md) · VERIFIED source observations only. For IL2CPP, verify types and members on this build. Skip automation on type failure, condition -1 outside the plugin range or fatigue timeout. Log the missing field and retry count. Never substitute zero or issue training changes with incomplete data.

## Purpose
Develop, validate, debug, and maintain Football Manager 27 (`27.2.1`, Unity `6000.3.18f1-custom2`, Editor `27.2.1+2536568`) mods safely across Database, Graphics, and BepInEx IL2CPP layers without corrupting live installations.

## When to Activate
- Creating or troubleshooting Editor 27 `.fmf` database/league mods or Advanced Rules.
- Validating or fixing 2D graphics packs (`config.xml` faces, logos, kits).
- Auditing FM27 runtime logs (`Player.log`, `BepInEx\LogOutput.log`) or resolving patch breakage and mod conflicts.

## Required Inputs
1. Mod tier (Tier 1 DB/Editor `.fmf`/`.lnc`, Tier 2 Graphics `config.xml`, Tier 3 USS Skin, Tier 4 BepInEx IL2CPP `.dll`/`.bundle`).
2. Target FM27 patch version (`27.2.1`) and relevant log/directory paths.

## Step-by-Step Workflow
1. **Enforce Safety & Backup First**:
   - Live Steam (`<FM27_INSTALL_DIR>`) and Documents folders are **read-only** unless explicitly authorized with a timestamped backup and rollback plan.
   - Prototype inside `tools/` first.
   - **WARNING — Stock Bundle CRC Lock**: Never blindly overwrite stock `.bundle` files in `fm_Data\StreamingAssets\aa\StandaloneWindows64\` — `catalog.bin` enforces CRC32 and logs `CRC Mismatch ... Will not load AssetBundle` in `Player.log`!
2. **Verify Local Architecture**:
   - Game: Unity `6000.3.18f1-custom2` (IL2CPP `GameAssembly.dll`, Addressables `catalog.bin` little-endian uint32 CRC32 via `Force.Crc32` / `SIAssetBundleProvider`).
   - `.fmf` archives: v8 header (`\x02\x01fmf.\x08\x00`, `u64@9` `toc_off`, zstd TOC frame at `toc_off + 18`, payloads from byte `26`, Python `3.14+` `compression.zstd`). SI `.jsb` files inside `.fmf` use nibble-tagged binary JSON (`0xA/0x9/0x8/0x7/0x5/0x4/0x2/0x1/0x0`; `0x7` inline floats `hi=1/2/3` = `0.0/0.5/1.0`). Tactics/strategy binary headers inside `simatch/tactics/`: `styles.xml` `preferred_roles` uses `18` legacy `TPRF_*` IDs (`3..47`, NOT `FM.UI.InPossessionRole`), `.stra` (`\x03\x01rts.`), `.tac` (`\x03\x01cat.`, embeds `.stra` `ETAC` block; full slot offset map stays `UNKNOWN`).
   - Editor 27: Native C++ (`editor.exe` `27.2.1+2536568`). **Advanced Rules conversion is one-way** — always back up the Basic Rules `.fmf` first, run `Rules -> Test Rules` (0 errors), and holiday-test 2–3 seasons.
   - `editor data\*.fmf` loads in alphanumeric order (use `00.`, `01.`, `02.` prefixes). Note that `.fmf` gameplay tweaks (e.g., 50% Reduced Injuries, Youth Rating edits) require starting a **new save**.
   - **Open-Source FM27 Ecosystem (`STRONGLY SUPPORTED`)**: Telemetry (`FMMatchLens`), live memory editors (`FMLibreEditor` / `fm27-live-editor`), save parsers (`fmsave`, `FMSuperScout`, `fmpy27`), and BepInEx QoL plugins (`FM27AutoReadMessages`).
3. **Run Read-Only Diagnostic Tools**:
   - Backup/snapshot/diff/conflicts: `py tools/mod-tools\fm27_mod_guard.py <snapshot|backup|diff|rollback|conflicts> ...`
   - Logs & load order: `py tools/mod-health-auditor\audit_fm27_logs.py`
   - Graphics XML hygiene: `py tools/graphics-validator\validate_config_xml.py "<graphics_dir>"`
   - Catalog CRC32, USS lint, `.fmf` v8 TOC & `.jsb` decode: `py tools/skin-inspector\inspect_fm27_assets.py <catalog|fmf|fmf-toc|fmf-jsb|skin> ...` *(requires Python 3.14+; Windows Store stub may shadow `python` on PATH)*.
4. **Isolate & Fix Failures**:
   - `CRC Mismatch` / **Post-Steam-Verify Playbook (`VERIFIED`)**: Back up modified `.bundle` + `db\2700\lnc\` before Steam Verify. Remember Steam Verify ALSO re-downloads **14 licensing `.dbc` files** (`brazil_kits.dbc`, `Licensing2.dbc`, `licensing_fm27.dbc`, `fm_27_italy_kits.dbc`, `japan_fake.dbc`, etc.) + `edt\permanent\fake.edt` (reverting Brazilian clubs to 3-letter names) AND resets custom `AddrData` bundles (e.g., Photoreal Faces `portraits_assets_all.bundle` — re-run `INSTALL.bat`). Always clear **all 3 cache folders** (`AppData\Local\...\Caches\`, `AppData\LocalLow\...\Caching\`, **AND `AppData\LocalLow\...\com.unity.addressables\`** — stale `-231113053.bin` causes `NewGenPortraitTextureLoader` crash on search!). Verify `Player.log` **after entering at least 1 live match/replay**, because menu-only launches mask `matchvisualtreeassetpreload.bundle`.
   - `BepInEx` error / `method not found` after patch (e.g., `AppearanceOutfitObject.SetOutfitMaterial` absent in `27.2.1`) -> Regenerate `BepInEx\interop\`, binary-search `plugins\`, check plugin update, or set `enabled=false` in `doorstop_config.ini` for instant vanilla rollback.
   - Missing graphics -> Fix malformed `config.xml`, ensure `<boolean id="preload" value="false"/>`, clear `AppData\Local\Sports Interactive\Football Manager 27\Caches\`.

## Quality Checks
- Verified backup + explicit rollback step included before any file edit.
- Exact verified FM27 paths and log outputs cited (never guess).
- Every script/mod tested before claiming success.

## Common Mistakes
- Overwriting stock Unity `.bundle` files without handling Addressables CRC32.
- Converting Editor 27 rules to Advanced Rules without a backup `.fmf`.
- Leaving `preload="true"` in large graphics `config.xml` packs (high RAM/stutter).

## Output Format
1. **Safety & Backup Check**
2. **Verified Findings / Log Diagnostics**
3. **Step-by-Step Implementation or Fix**
4. **Verification & Rollback Procedure**

## Reference Files
- `references/file-formats\local-fm27-architecture.md`
- `references/file-formats\editor27-and-userdata.md`
- `references/database\fm27-database-architecture.md`
- `references/editor\fm27-pre-game-editor-and-advanced-rules.md`
- `references/modding\fm27-modding-workflows.md`
- `references/modding\fm27-interop-api-surface.md`
- `references/testing\fm27-mod-testing-and-debugging.md`
- `references/testing\fm27-mod-testing-and-debugging.md`
- `tools/mod-tools\fm27_mod_guard.py`
- `tools/skin-inspector\inspect_fm27_assets.py`
- `tools/mod-health-auditor\audit_fm27_logs.py`
- `tools/graphics-validator\validate_config_xml.py`
