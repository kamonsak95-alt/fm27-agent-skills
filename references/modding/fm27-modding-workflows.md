# FM27 Mod Development Workflows (Phase 6)

- **Topic**: Complete mod development workflows across Database, Graphics, Skins/UI, Custom Views, and BepInEx IL2CPP Code Mods
- **Game Version**: FM27 `27.2.1` (Unity `6000.3.18f1-custom2`, IL2CPP)
- **Confidence Level**: `VERIFIED` (local mod structures & `config.xml`) / `STRONGLY SUPPORTED` (workflows)
- **Last Verification Date**: `2026-12-25`

---

## 1. Modding Layers in FM27

FM27 supports **four distinct modding tiers**, from zero-code user data to full IL2CPP runtime plugins:

| Tier | Mod Type | Target Location | File Formats | Requires Game Restart / Patch Risk |
| :--- | :--- | :--- | :--- | :--- |
| **Tier 1** | Database / League / Competition Mods | `Documents\Sports Interactive\Football Manager 27\editor data\` | `.fmf`, `config.xml` | New save required; low patch risk (re-verify on DB updates) |
| **Tier 1** | Real Name / Licensing Fixes | `<FM27>\shared\data\database\db\2700\lnc\all\` & `dbc\` | `.lnc`, `.dbc`, `.edt` | New save for full effect; **overwritten by Steam patches** |
| **Tier 2** | 2D Graphics (Faces, Logos, 2D Kits, Trophies) | `Documents\Sports Interactive\Football Manager 27\graphics\` | `.png`, `.dds`, `config.xml` | Reload skin / clear cache; very high stability across patches |
| **Tier 3** | Plain USS Skins / Theme Overrides | `Documents\Sports Interactive\Football Manager 27\skins\<SkinName>\` | `skin.json`, `main.uss`, `theme.uss`, `custom.uss` | Select in Preferences; moderate patch risk if USS class names change |
| **Tier 4** | BepInEx 6 IL2CPP Runtime Plugins & 3D Asset Injection | `<FM27>\BepInEx\plugins\` & `BepInEx\config\` | `.dll` (.NET 6), `.cfg`, `.bundle` | High power (3D kits, trophies, HUD, AutoTraining, matchday audio/FX); **must re-test after every `GameAssembly.dll` patch** |

---

## 2. 2D Graphics Mods (`config.xml` — `VERIFIED`)

Verified directly from local FM27 graphics packs:
FM27 retains the classic SI resource-mapping `config.xml` format inside `Documents\Sports Interactive\Football Manager 27\graphics\<pack>\`:

```xml
<record>
  <boolean id="preload" value="false"/>
  <boolean id="amap" value="false"/>
  <list id="maps">
    <record from="1039643" to="graphics/pictures/person/1039643/portrait"/>
  </list>
</record>
```

Common verified target paths:
- Player/Staff Faces: `graphics/pictures/person/<UID>/portrait`
- Club Logos (normal/small/icon): `graphics/pictures/club/<UID>/logo` (and `/icon`)
- 2D Kits: `graphics/pictures/team/<UID>/kits/home` (`/away`, `/third`)
- Competition Logos: `graphics/pictures/comp/<UID>/logo`

**Rule**: Never duplicate the same `to="..."` mapping across two active packs without understanding folder load order — duplicate mappings cause silent overrides.

---

## 3. BepInEx 6 IL2CPP Code Mods (`VERIFIED` on Local Install)

Verified from `<FM27>\BepInEx\`:
- **Bootstrap**: `version.dll` proxy + `doorstop_config.ini` + `.NET 6.0` CoreCLR (`dotnet\`) + IL2CPP interop stubs (`BepInEx\interop\`).
- **Real FM27 Plugin Capabilities Observed**:
  - 3D Kit / National Kit / Tracksuit / Ball / Trophy bundle injection (`FMKitSwitcher.dll`, `FM27NationalKitInject.dll`, `FMTigrottoTrophies.dll` + custom `.bundle` files).
  - UI/HUD overlays & popups (`PitchHUD`, `PopupMod`, `MVPGraphicsJGT.dll`).
  - Training / QoL automation (`FM27AutoTraining.dll`, `yoshialfie.fm27.skipintro.cfg`, `yoshialfie.fm27.matchoptions.cfg`).
- **Configuration**: Standard BepInEx `.cfg` files in `BepInEx\config\`.
- **Golden Safety Rule**: Never distribute or directly overwrite `fm_Data\StreamingAssets\aa\StandaloneWindows64\*.bundle` without accounting for Addressables CRC checks (see `skin-ui/fm27-skin-and-ui-engineering.md`). Prefer runtime BepInEx hooks or custom additive `.bundle` files.

---

## 4. Custom Views, Schedules & Set Pieces

Verified local storage (`AppData\Local\Sports Interactive\Football Manager 27\cloud\` & `AppData\LocalLow\Sports Interactive\Football Manager 27\`):
- Cloud-synced folders: `views`, `schedules`, `set pieces`, `tactical_styles`, `player_instructions`, `player search filters`, `staff search filters`, `shortlists`.
- Unity table view collections (LocalLow): `PlayerSearchResultsViewCollection`, `TacticTeamSelectionTableViewCollectionOverview`, `TacticTeamSelectionTableViewCollectionPossessionInMatch`.
