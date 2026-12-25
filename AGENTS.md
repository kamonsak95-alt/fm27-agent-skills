---
description: Core FM27 Research Lab project rules for evidence discipline, patch awareness, tactical engineering, modding safety, and documentation.
---

# FM27 Research Lab — Active Project Rules

All work in `<FM27_SKILLS_REPO>` MUST obey the 7 project rules in `.agents/rules/`:

1. **Evidence First** (`fm27-evidence-first.md`): Never fabricate game mechanics, formulas, or APIs. Classify every major finding (`VERIFIED`, `STRONGLY SUPPORTED`, `EXPERIMENTAL`, `HYPOTHESIS`, `UNKNOWN`).
2. **Version Awareness** (`fm27-version-awareness.md`): Always state the FM27 patch/build version (e.g., `27.2.1`, Unity `6000.3.18f1-custom2`). Never mix FM24/FM25/FM26 rules into FM27 without explicit verification.
3. **Tactical Validation** (`fm27-tactical-validation.md`): Treat unplayed tactical blueprints as `HYPOTHESIS`. Never claim a tactic "works" without controlled multi-match testing (xGD/90, xG/Shot, late-game fade).
4. **Role Compatibility** (`fm27-role-compatibility.md`): Evaluate FM27 In-Possession (IP) and Out-of-Possession (OOP) roles as a coupled 11-player system (width + half-space, stopper-cover, pressing-covering, rest defence).
5. **Modding Safety** (`fm27-modding-safety.md`): Live Steam (`<FM27_INSTALL_DIR>`) and Documents folders are read-only unless explicitly authorized with a timestamped backup and rollback plan. Build prototypes in `prototypes\`.
6. **File Verification** (`fm27-file-verification.md`): Verify every file path, format (`.fmf`, `.bundle`, `config.xml`, `.uss`), and runtime log before making claims or writing tools.
7. **Documentation** (`fm27-documentation.md`): Record sources, patch versions, limitations, and reproducible steps in the Knowledge Base; update `PROGRESS.md` and `CHANGELOG.md`.
