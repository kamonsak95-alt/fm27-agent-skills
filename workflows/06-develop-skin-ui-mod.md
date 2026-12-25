# Workflow: Developing an FM27 Skin / UI Mod

1. **Choose Safe Tier**:
   - *Colors, typography, spacing*: Use plain USS skin (`skin.json` + `main.uss` + `theme.uss` + `custom.uss` — see `prototypes/uss-skin-starter/`).
   - *Runtime UI overlays / data injection*: Use a BepInEx 6 IL2CPP plugin (`FM.UI.dll` / `UnityEngine.UIElementsModule.dll`).
   - *Avoid overwriting stock `.bundle` files* unless Addressables `catalog.bin` CRC32 verification is explicitly handled and backed up.
2. **Build in Isolation**: Prototype inside `tools/`.
3. **Verify Runtime Logs**: After testing, run `py prototypes/mod-health-auditor/audit_fm27_logs.py` to confirm zero `CRC Mismatch` and zero `No Theme Style Sheet` errors in `Player.log`.
4. **Multi-Resolution Check**: Verify layout at 1080p (100%), 1440p (100%/125%), and 4K (150%).
