# Workflow: Testing Mod Compatibility

1. **Inventory Active Mods**: List all `.fmf` files in `editor data\` (alphanumeric load order), all graphics packs (`config.xml` duplicate `to="..."` check), all skins, and all `BepInEx\plugins\*.dll`.
2. **Check Overlap Risks**:
   - Two `.fmf` files editing the same Nation Rules -> incompatible.
   - Two graphics packs mapping identical `to="..."` UIDs -> last-loaded wins.
   - Two BepInEx plugins Harmony-patching the same method -> test together and inspect `BepInEx\LogOutput.log`.
3. **Run Validation Suite**: Execute `audit_fm27_logs.py` + `validate_config_xml.py`, then test-boot FM27 and advance 1 match + 1 season rollover.
