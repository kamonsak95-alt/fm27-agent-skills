---
name: fm27-graphics-fixer
description: >-
  Use when validating, troubleshooting, or fixing Football Manager 27 (FM27) 2D/3D
  graphics packs (faces, logos, kits, tracksuits): malformed config.xml, missing
  preload="false" flags, missing images, or duplicate UID mappings.
---

# FM27 Graphics Fixer (Micro Skill)

## Round 9 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[LOC-16](../../references/game-mechanics/round-09-evidence.md) · VERIFIED for the cited observations only. Compare catalog CRC, CRC32 accumulated across decompressed streams in bundle order and Player.log Provided/calculated for each file. Preserve Thai font assets. Report a mismatch without assigning blame or changing the catalog.

## Round 8 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[LOC-12](../../references/game-mechanics/round-08-evidence.md) · VERIFIED source observations only. Check ui-fonts_assets_production.bundle CRC separately from graphics config.xml. Record expected and calculated values per run. Recheck Player.log after entering a match or replay before declaring success.

## Purpose
Audit and safely repair FM27 `graphics\` packs (`Documents\Sports Interactive\Football Manager 27\graphics\`) with zero data loss and verified `XML parse errors : 0`.

## Step-by-Step Procedure
1. **Scan Read-Only First**:
   ```powershell
   py tools/graphics-validator\validate_config_xml.py "%USERPROFILE%\Documents\Sports Interactive\Football Manager 27\graphics" --no-image-check
   ```
   *(Use `--no-image-check` for fast full-tree scans of `10,000+` XML files in <60s; omit it on a single pack folder to verify referenced image files. Note: some valid 3D kit packs store textures in alternate subfolders/extensions.)*
   - **`AddrData` vs `config.xml` Distinction (`VERIFIED`)**: NewGen face packs like **FM27 Photoreal Faces** do NOT use `config.xml` — they patch `fm_Data\StreamingAssets\AddrData\portraits_assets_all.bundle` + `catalog_info.bin` via `INSTALL.bat`. Re-run `INSTALL.bat` after any Steam update/Verify.
2. **Back Up Before Any Edit**:
   - Copy every target `config.xml` into `./backups/<timestamp>/` and record SHA-256 hashes.
3. **Fix by Issue Type**:
   - **Malformed XML (`not well-formed`)**: Inspect exact `line:col` reported by `validate_config_xml.py` (common culprits: doubled quote `gk_home""/>`, stray `<`, unescaped `&` → `&amp;`).
   - **Missing `preload="false"`**: Insert `<boolean id="preload" value="false"/>` right under `<record>` so large 3D/2D packs do not bloat RAM at boot.
   - **Duplicate `to="..."` mappings**: Explain folder load order (alphanumeric last-writer-wins); only deduplicate if the user explicitly chooses which pack should win.
4. **Re-Verify & Clear Cache**:
   - Re-run `validate_config_xml.py` on every edited folder and confirm **`XML parse errors : 0`** and **`Preload warnings : 0`**.
   - Clear `%LOCALAPPDATA%\Sports Interactive\Football Manager 27\Caches\` while `fm.exe` is closed so FM27 reloads the fixed `config.xml`.
   - **Pre-Match Warm-Up Hang Check (`27.2.x`)**: If FM27 hangs infinitely on the pre-match Warm-Up screen, temporarily move custom skins/outdated graphics packs out of `Documents\...\Football Manager 27\` and clear caches to isolate the culprit.

## Safety Rule
- Never edit files inside `Documents\...\graphics\` without user authorization and a verified timestamped backup.

## Reference
- `references/modding\fm27-modding-workflows.md`
- `tools/graphics-validator\validate_config_xml.py`
