# Workflow: Updating Knowledge After a New FM27 Patch

1. **Capture New Versions**: Re-check `fm.exe` (Unity version), `editor.exe` (`ProductVersion`), and `shared\data\database\db\` for new DB folders.
2. **Ingest Official Patch Notes**: Log all Match Engine, UI, Training, and Editor changes in `sources/source-registry.md` and `match-engine/`.
3. **Audit Mod Breakage**: Run `audit_fm27_logs.py` immediately after patching to detect `CRC Mismatch` on bundles or broken BepInEx plugins (`GameAssembly.dll` changes).
4. **Re-Verify Affected Claims**: Downgrade any affected tactical or modding findings to `HYPOTHESIS` until re-tested on the new patch.
5. **Update Skills, Rules & Changelog**: Update affected reference files first, then Skills/Rules if warranted, and log changes in `CHANGELOG.md`.
