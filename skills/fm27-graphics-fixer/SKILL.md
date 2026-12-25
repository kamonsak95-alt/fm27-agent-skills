---
name: fm27-graphics-fixer
description: >-
  Use when validating, troubleshooting, or fixing Football Manager 27 (FM27) 2D/3D
  graphics packs (faces, logos, kits, tracksuits): malformed config.xml, missing
  preload="false" flags, missing images, or duplicate UID mappings.
---

# FM27 Graphics Fixer (Micro Skill)

## Purpose
Audit and safely repair FM27 `graphics\` packs (`Documents\Sports Interactive\Football Manager 27\graphics\`) with zero data loss and verified `XML parse errors : 0`.

## Step-by-Step Procedure
1. **Scan Read-Only First**:
   ```powershell
   py tools/graphics-validator\validate_config_xml.py "%USERPROFILE%\Documents\Sports Interactive\Football Manager 27\graphics" --no-image-check
   ```
   *(Omit `--no-image-check` on a single pack folder to also verify referenced image files.)*
2. **Back Up Before Any Edit**:
   - Copy every target `config.xml` into `./backups/<timestamp>/` and record SHA-256 hashes.
3. **Fix by Issue Type**:
   - **Malformed XML (`not well-formed`)**: Inspect exact `line:col` reported by `validate_config_xml.py` (common culprits: doubled quote `gk_home""/>`, stray `<`, unescaped `&` → `&amp;`).
   - **Missing `preload="false"`**: Insert `<boolean id="preload" value="false"/>` right under `<record>` so large 3D/2D packs do not bloat RAM at boot.
   - **Duplicate `to="..."` mappings**: Explain folder load order (alphanumeric last-writer-wins); only deduplicate if the user explicitly chooses which pack should win.
4. **Re-Verify & Clear Cache**:
   - Re-run `validate_config_xml.py` on every edited folder and confirm **`XML parse errors : 0`** and **`Preload warnings : 0`**.
   - Clear `%LOCALAPPDATA%\Sports Interactive\Football Manager 27\Caches\` while `fm.exe` is closed so FM27 reloads the fixed `config.xml`.

## Safety Rule
- Never edit files inside `Documents\...\graphics\` without user authorization and a verified timestamped backup.

## Reference
- `references/modding\fm27-modding-workflows.md`
- `tools/graphics-validator\validate_config_xml.py`
