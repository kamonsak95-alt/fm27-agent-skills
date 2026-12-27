---
name: fm27-graphics-fixer
description: >-
  Use when validating, troubleshooting, or fixing Football Manager 27 (FM27) 2D/3D
  graphics packs (faces, logos, kits, tracksuits): malformed config.xml, missing
  preload="false" flags, missing images, or duplicate UID mappings.
---

# FM27 Graphics Fixer (Micro Skill)

## Round 11 · FM27 PC 27.2.1+2536568 · Unity 6000.3.18f1-custom2

Resolve source stems relative to each XML. Compare full targets including club versus team, logo versus kit_textures and home/away suffix. Do not merge records by numeric ID alone. Check actual file and case before diagnosis. [VERIFIED source observations](../../references/game-mechanics/round-11-evidence.md#graphics-fixer). Save-specific effects remain UNKNOWN.

## Round 10 · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

## Round 10 · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

Classify duplicate targets within one XML versus across packs. The validator checks sibling stems only. Resolve nested paths manually and treat winner order as UNKNOWN. [Evidence](../../references/game-mechanics/round-10-evidence.md)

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
   - Separate a bundle-backed pack from XML mappings before proposing repairs.
2. **Back Up Before Any Edit**:
   - Copy every target `config.xml` into `./backups/<timestamp>/` and record SHA-256 hashes.
3. Test only a copy. Fix XML syntax at the parser location, verify relative paths and compare competing mappings before proposing a change. A preload warning alone is not a measured memory issue.
4. Re-run the validator with image checks enabled. Report outstanding findings separately from XML errors.

## Safety Rule
- Never edit files inside `Documents\...\graphics\` without user authorization and a verified timestamped backup.

## Reference
- `references/modding\fm27-modding-workflows.md`
- `tools/graphics-validator\validate_config_xml.py`
