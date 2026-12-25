---
name: fm27-modding-safety
description: Mandate backups, rollback plans, and read-only protection of live FM27 installation and user folders.
---

# Rule: FM27 Modding Safety

- Treat live FM27 Steam installation (`<FM27_INSTALL_DIR>`) and user data (`Documents\Sports Interactive\Football Manager 27`) as **read-only** unless explicitly authorized for deployment.
- Never modify stock game files (`.bundle`, `catalog.bin`, `GameAssembly.dll`, `.dbc`) without a verified timestamped backup and documented rollback procedure.
- Author and test all prototypes inside `tools/` first.
- After Steam Verify, always check/restore backed-up `db\2700\lnc\` files, audit the 14 Steam-restored licensing `.dbc` files + `fake.edt`, and clear all 3 cache folders (`AppData\Local\...\Caches\`, `LocalLow\...\Caching\`, and `LocalLow\...\com.unity.addressables\`).
- Never claim a mod or script works until executed and verified against real logs/outputs.
