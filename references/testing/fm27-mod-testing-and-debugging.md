# FM27 Mod Testing, Validation, Logging & Rollback (Phase 8)

- **Topic**: Repeatable mod verification, log triage, conflict detection, backup/rollback procedures, and performance diagnostics
- **Game Version**: FM27 `27.2.1`
- **Confidence Level**: `VERIFIED` (log paths & error signatures) / `STRONGLY SUPPORTED` (testing protocols)
- **Last Verification Date**: `2026-12-25`

---

## 1. Master Log Directory Reference (`VERIFIED`)

| Log File | Exact Path | What It Captures |
| :--- | :--- | :--- |
| **Unity Runtime Log** | `%USERPROFILE%\AppData\LocalLow\Sports Interactive\Football Manager 27\Player.log` (`Player-prev.log`) | Unity engine init, D3D11/12 device, **Addressables CRC mismatches**, UI Toolkit / `PanelSettings` warnings, managed exceptions |
| **SI Native Log** | `%LOCALAPPDATA%\Sports Interactive\Football Manager 27\Logs\default.txt` | Native SI simulation/core errors |
| **BepInEx Plugin Log** | `<FM27>\BepInEx\LogOutput.log` | Plugin load order, Harmony patch successes/failures, IL2CPP interop errors |
| **BepInEx Fatal Log** | `<FM27>\BepInEx\ErrorLog.log` | Fatal crashes during Doorstop/BepInEx startup |
| **Crash Dumps** | `%USERPROFILE%\Documents\Sports Interactive\Football Manager 27\crash dumps\*.dmp` | Native C++/IL2CPP crash dumps |

---

## 2. Mandatory Backup & Rollback Protocol

Before installing, updating, or testing ANY mod:
1. **Never edit stock files in `<FM27>\` without a timestamped backup** (use `prototypes\mod-tools\fm27_mod_guard.py` for automated manifest + backup).
2. **Rollback Plan**:
   - **Tier 1/2/3 (Documents mods)**: Move mod out of `editor data\` / `graphics\` / `skins\` and clear `AppData\Local\Sports Interactive\Football Manager 27\Caches\`.
   - **Tier 4 (BepInEx plugins)**: Move suspect `.dll` out of `BepInEx\plugins\` (or disable `enabled=false` in `doorstop_config.ini` to boot vanilla FM27 instantly without uninstalling BepInEx!).
   - **Corrupted stock bundles / CRC Mismatch**: Run Steam **Verify integrity of game files** (restores stock `catalog.bin` and `.bundle` files; note this also resets `.lnc` Real Name Fixes).

---

## 3. Common FM27 Mod Failure Signatures & Fixes

| Symptom / Log Signature | Root Cause | Verified Fix |
| :--- | :--- | :--- |
| `CRC Mismatch ... Will not load AssetBundle` in `Player.log` | Modified/out-of-date stock `.bundle` OR stale cached `catalog_info.bin` in `LocalLow\...\com.unity.addressables\` (causes `NewGenPortraitTextureLoader` crash on `portraits_assets_all.bundle` after Steam Verify) | Clear `%USERPROFILE%\AppData\LocalLow\Sports Interactive\Football Manager 27\com.unity.addressables\` alongside `Caches\` and `Caching\`; restore stock `.bundle` via Steam Verify or match `catalog.bin`. |
| Missing faces/logos/kits in-game | Malformed `config.xml`, wrong UID, or duplicate `to="..."` mapping | Run `prototypes\graphics-validator\validate_config_xml.py` and clear FM27 Caches. |
| Editor `.fmf` greyed out on New Game screen | Unverified Nation/Advanced Rules or DB version mismatch | Open in Editor 27 -> `Rules -> Test Rules` -> fix errors -> re-save. |
| Game crashes at startup after FM27 Steam patch | Stale `BepInEx\interop\` or broken Harmony patch against updated `GameAssembly.dll` | Delete `BepInEx\interop\` to force regeneration, update plugins, or binary-search `plugins\`. |
| Stuttering / high RAM usage | Oversized uncompressed PNG facepacks or `preload="true"` in `config.xml` | Ensure `<boolean id="preload" value="false"/>` in every `config.xml`. |
