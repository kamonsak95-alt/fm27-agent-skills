---
name: fm27-file-verification
description: Require direct verification of FM27 file paths, formats, schemas, and runtime logs before acting.
---

# Rule: FM27 File Verification

- Never assume a file extension, directory path, XML/USS schema, Addressables bundle name, or BepInEx interop symbol exists without checking it on disk or in verified docs.
- Remember verified FM27 specifics: tactics and editor data are `.fmf`; 2D graphics use `config.xml`; UI assets are Unity Addressables `.bundle` files protected by CRC32 in `catalog.bin`; Unity logs live at `AppData\LocalLow\Sports Interactive\Football Manager 27\Player.log`.
- Check actual runtime logs (`Player.log`, `BepInEx\LogOutput.log`) before diagnosing mod failures.
