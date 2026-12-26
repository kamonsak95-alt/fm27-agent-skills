---
description: Core FM27 Research Lab project rules for evidence discipline, patch awareness, tactical engineering, modding safety, and documentation.
---

# FM27 Research Lab — Active Project Rules

All work in `<FM27_SKILLS_REPO>` MUST obey the 7 project rules in `rules/`:

1. **Evidence First** (`fm27-evidence-first.md`): Never fabricate game mechanics, formulas, or APIs. Classify every major finding (`VERIFIED`, `STRONGLY SUPPORTED`, `EXPERIMENTAL`, `HYPOTHESIS`, `UNKNOWN`).
2. **Version Awareness** (`fm27-version-awareness.md`): Always state the FM27 patch/build version (e.g., `27.2.1`, Unity `6000.3.18f1-custom2`). Never mix FM24/FM25/FM26 rules into FM27 without explicit verification.
3. **Tactical Validation** (`fm27-tactical-validation.md`): Treat unplayed tactical blueprints as `HYPOTHESIS`. Never claim a tactic "works" without controlled multi-match testing (xGD/90, xG/Shot, late-game fade).
4. **Role Compatibility** (`fm27-role-compatibility.md`): Evaluate FM27 In-Possession (IP) and Out-of-Possession (OOP) roles as a coupled 11-player system (width + half-space, stopper-cover, pressing-covering, rest defence).
5. **Modding Safety** (`fm27-modding-safety.md`): Live Steam (`<FM27_INSTALL_DIR>`) and Documents folders are read-only unless explicitly authorized with a timestamped backup and rollback plan. Build prototypes in `tools\`.
6. **File Verification** (`fm27-file-verification.md`): Verify every file path, format (`.fmf`, `.bundle`, `config.xml`, `.uss`), and runtime log before making claims or writing tools.
7. **Documentation** (`fm27-documentation.md`): Record sources, patch versions, limitations, and reproducible steps in the Knowledge Base; update `PROGRESS.md` and `CHANGELOG.md`.

## FM27 skill selection

Apply the seven rules above to every route. Choose one lead by the requested outcome, in Thai or English. Read its SKILL.md before answering. For each distinct secondary decision read only the supporting skills needed. The lead reconciles the advice. Explicit user selection wins. For separate questions route each independently. If evidence is missing, name the missing input and keep the recommendation conditional.

| Requested decision | Lead | Add support only when relevant |
| --- | --- | --- |
| Build or audit the XI across IP and OOP | fm27-tactical-engineer | Match analyst for statistics, recruiter for personnel |
| Interpret xG, compare CSVs or evaluate engine claims | fm27-match-engine-analyst | Tactical engineer for redesign |
| Change something now at a given minute or score | fm27-in-match-adjuster | Tactical engineer for shape, training for player load |
| Design a corner, free kick or throw-in routine | fm27-set-piece-designer | Recruiter for taker scouting |
| Identify, rank or shortlist signings | fm27-squad-recruiter | Tactical engineer for system fit, negotiator for cost, editor for eligibility |
| Price a deal, negotiate wages, clauses or loan terms | fm27-transfer-negotiator | Recruiter for suitability, editor for permits |
| Plan weekly sessions, youth, mentoring or return to play | fm27-training-specialist | Man management for commitments |
| Resolve unhappiness, promises, hierarchy or team talks | fm27-man-management | Training for availability, negotiator for a new deal |
| Interpret registration, permits, competition rules or season changes | fm27-editor-specialist | Modding for deployment |
| Build, package or validate a mod, plugin or database deployment | fm27-modding-engineer | Editor for rule content, skin for layout |
| Style a screen, inspect USS, font rendering or layout | fm27-skin-ui-engineer | Graphics for image mapping |
| Resolve missing or duplicated kits, logos, faces and XML mappings | fm27-graphics-fixer | Skin for UI layout |
| Diagnose crash, freeze or rejected bundle from logs | fm27-crash-triage | Route to skin, graphics or modding once isolated |
| Verify patch chronology, reconcile sources or maintain research records | fm27-research-analyst | Relevant domain specialist for interpretation |

A match minute alone does not turn a team talk into a tactical change. A named club alone does not require scouting. For a combined signing brief, shortlist first, check IP/OOP fit, price and registration, then give one conditional decision. For a crash, gather logs before proposing a repair. Never infer authorization to edit live game files from skill selection.
