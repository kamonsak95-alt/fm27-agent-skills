# Workflow: Debugging an FM27 Mod

1. **Run Read-Only Health Audit**: Execute `py tools/mod-health-auditor\audit_fm27_logs.py`.
2. **Triage by Log Signature**:
   - `Player.log` `CRC Mismatch` -> Stock `.bundle` mismatch vs `catalog.bin`; restore via Steam Verify or update bundle mod.
   - `BepInEx\LogOutput.log` `[Error]` / `[Fatal]` -> Stale `BepInEx\interop\` or patch-broken Harmony hook; isolate plugin via binary search or toggle `enabled=false` in `doorstop_config.ini`.
   - Graphics missing -> Run `py tools/graphics-validator\validate_config_xml.py <graphics_path>` and clear `AppData\Local\Sports Interactive\Football Manager 27\Caches\`.
   - Editor `.fmf` invalid -> Re-run `Test Rules` in Editor 27.
3. **Verify Rollback**: Confirm vanilla FM27 boots cleanly before re-enabling mods one by one.
