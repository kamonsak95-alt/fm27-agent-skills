---
name: fm27-tactical-engineer
description: >-
  Use when designing, analyzing, troubleshooting, or optimizing Football Manager 27 (FM27)
  tactics, formations, In-Possession/Out-of-Possession roles, Team/Player Instructions,
  set pieces, or Tactical Effectiveness for a specific squad.
---

# FM27 Tactical Engineer

## Focus review · FM27 PC 27.2.1+2536568 · Unity 6000.3.18f1-custom2

- **VERIFIED · F3-L1/L2** Audit three separate inputs: the IP/OOP role pairings, the stored Role/TI/PI/OI costs and component weights, and the training slot split. The stored Complexity weights are Team/Player/Opposition 60/30/10. The stored training split is 100 for one plan, 80/20 for two, and 80/10/10 for three. Actual learning and match effects for a particular squad are **UNKNOWN**.
- **HYPOTHESIS** For 4-2-3-1 and 4-2-4, check all 11 players including the GK. For 4-4-1 after dismissal, account for all 10 including the GK, protect the central screen, and name the outlet. Identify the width provider, half-space user, stopper and cover, pressing and covering players, and rest defence in both phases. Test slot allocation with the primary tactic held fixed. Label a shape change that alters multiple roles or instructions as a whole-plan comparison.
- **HYPOTHESIS** Use opponent OPPDA >20 and <12 as trial cohorts only, corroborated by block depth and where pressure starts in replay. Record provider, zones, time window and eligible actions. Leave 12–20 separate and use N/A for missing data or zero denominator. Against a confirmed low block, trial Work Ball Into Box (TI) or Shoot Less for one player (PI), measuring box entries, blocked attempts and xG/Shot. Against a confirmed high press, trial one build-up TI or one player's passing-risk PI, measuring defensive-third turnovers and first-line exits per build-up. Hold the other instructions and mentality fixed.
- **UNKNOWN · GAP-13** Player versus position OI precedence and inheritance after a flank swap or substitution. Record both occupants and their IP/OOP positions. [Earlier published evidence](../../references/game-mechanics/round-12-evidence.md)

## Round 12 · FM27 PC 27.2.1+2536568 · Unity 6000.3.18f1-custom2

Record opponent IP/OOP slots and both occupants before and after a swap. Treat player-versus-position OI precedence as UNKNOWN pending controlled observation (R12-L1). [Evidence and limits](../../references/game-mechanics/round-12-evidence.md)

## Round 11 · FM27 PC 27.2.1+2536568 · Unity 6000.3.18f1-custom2

Distinguish adding an inside/outside pressing trap from removing it. Check player familiarity separately. Forcing outside is not implied by removing inside. Recheck the far-side cover in the full XI. [VERIFIED source observations](../../references/game-mechanics/round-11-evidence.md#tactical-engineer). Save-specific effects remain UNKNOWN.

## Round 10 · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

## Round 10 · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

Use the paired trait reasons in R10-L1. For a right winger cutting in, compare left foot, carrying and delivery, then name both width provider and covering player. Test one change. [Evidence](../../references/tactics/round-10-experiments.md) · [Local fields](../../references/game-mechanics/round-10-evidence.md)

## Round 9 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[LOC-13](../../references/game-mechanics/round-09-evidence.md) · VERIFIED for the cited observations only. For each OI target record binding.Index, binding.Position and the personalised toggle before and after a swap. Recheck both phases of the XI. Which instruction follows the player remains UNKNOWN.

## Round 8 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[LOC-10](../../references/game-mechanics/round-08-evidence.md) · VERIFIED source observations only. Check each trait against player and team instructions (PI/TI) across the entire IP/OOP XI. For Cuts Inside From Both Wings identify who holds width and who covers after loss. Check half-space, stopper cover, pressing cover, outlets and rest defence. Trait precedence is UNKNOWN.

Untested tactics are HYPOTHESIS. Change one variable over at least 20 matches per arm. Report squad CA tier, Tactical Effectiveness, xGD/90, xG/Shot, shots faced inside the box and goals conceded in minutes 70–90.

## Purpose
Engineer, audit, and optimize Football Manager 27 (`27.2.x`) dual-phase tactics using verified IP/OOP mechanics, role compatibility invariants, Tactical Effectiveness management, and controlled match validation.

## When to Activate
- Designing a new FM27 tactic or adapting one of the 6 core shapes (`3-4-2-1`, `3-4-1-2`, `4-2-3-1`, `4-3-3`, `4-4-2`, `4-1-4-1`).
- Auditing an existing tactic for structural flaws, lane collisions, or late-game collapse.
- Matching player roles to squad attributes across both In-Possession (IP) and Out-of-Possession (OOP) phases.

## Required Inputs
1. Target FM27 patch version (default verified baseline: `27.2.1`).
2. Club tier / squad quality (Elite, Mid-Table, Underdog/Newly Promoted) and key player attribute profiles (`Pace`, `Acceleration`, `Stamina`, `Jumping Reach`, `Work Rate`).
3. Objective (new blueprint, tactical audit, opposition counter, or Tactical Effectiveness fix).

## Step-by-Step Workflow
1. **Verify Dual-Phase Context**: FM27 has **no legacy Defend/Support/Attack UI duties** — every slot has an independent **IP role** (**40 active IP roles** in `simatch.fmf/generated_tactical_complexity_constants.jsb`; `FM.UI.InPossessionRole` holds 50 non-duty enums incl. 10 legacy/unmapped: `NoNonsenseFullBack`, `BallWinningMidfielder`, `Anchor`, `Enganche`, `Regista`, `Mezzala`, `SegundoVolante`, `DefensiveWinger`, `WideTargetForward`, `CompleteForward`) and **OOP role** (**28 specialized + 11 base = 39**; `english.ltc` shows `0` hits for `Raumdeuter`/`Carrilero`/`Shadow Striker`/`Advanced Forward`/`Pressing Forward`/`Inverted Winger`). Tactics export as `.fmf` (v8 Zstandard) in `Documents\Sports Interactive\Football Manager 27\tactics\`.
2. **Audit Squad Fit (IP + OOP) & Player Traits**: Check Key & Preferable attributes for BOTH phases. Flag high-IP / low-OOP mismatches (e.g., creative winger with low Stamina/Work Rate in a high press) and **conflicting Player Traits** (*Shoots From Distance*, *Dwells On Ball*, *Stops Play* — possible build-up conflicts, HYPOTHESIS). Note `27.2.x` batch-simulation meta (`EXPERIMENTAL`): 3-at-the-back shapes (`3-4-2-1`/`3-4-3` morphing to back-5 OOP) sit atop community leaderboards alongside balanced `4-2-3-1`.
3. **Design/Audit the 5 System Invariants**:
   - **Flank Width + Half-Space**: `InsideWingBack` (`IWB`) requires a touchline `Winger`; `InsideForward` / `WideForward` requires an overlapping `AdvancedWingBack`/`WingBack` or drifting CM.
   - **Stopper–Cover Balance**: Pair `Stopping Centre-Back` with `Covering Centre-Back` (or `Dropping DM`).
   - **Pressing–Covering Balance**: Pair `Pressing Full-Back`/`Wing-Back` with `Wide Covering DM/CM` or `Covering Wide CB`.
   - **Outlet Budget**: Maximum 1–2 non-tracking `Outlet` OOP roles (`Central/Splitting/Wide/Inside Outlet`).
   - **Rest Defence**: Lock at least `3-2`, `3-1`, or `2-3` players behind the ball (note: 27.2.0 keeps DMs deeper and FBs aligned on counters).
4. Inspect Tactical Understanding, Buy-In, Next Match Information and Player Ability separately. The 0.25 Buy-In weight is not a 25% penalty per promise. Check the weakest area before changing training.
5. Separate OIs from marking PIs. Test one set-piece delivery at a time with counter cover.
6. **Attach Controlled Test Plan**: Tag every untested blueprint as `HYPOTHESIS` and define a ≥20-match single-variable test tracking `xGD/90`, `xG/Shot`, `Shots Faced Inside Box`, and `Minutes 70-90 GA`.

## Quality Checks
- Every tactical blueprint includes all 13 sections (Formation IP/OOP, Roles IP/OOP, Compatibility, TIs, PIs, IP Structure, OOP Structure, Transitions, Strengths, Weaknesses, Squad Requirements, Counters, Testing Recommendations).
- Zero FM24 legacy duty terminology (`Support`, `Attack`, `Defend` duties).
- Explicit evidence tag (`HYPOTHESIS` until tested in-game).

## Common Mistakes
- **HYPOTHESIS** Review condition and delayed recovery runs when a high press opens gaps. Check the number of covering players available when multiple OOP outlets stay high.
- Evaluating a tactic on 3–5 matches of raw W/D/L instead of 20+ matches of `xGD/90`.

## Output Format
1. **Patch & Evidence Tag** (e.g., `FM27 27.2.1 | HYPOTHESIS`)
2. **Complete 13-Point Tactical Blueprint** (or 5-Invariant Audit Report)
3. **Prioritized Single-Variable Adjustments & Test Protocol**

## Reference Files
- `references/player-roles\fm27-dual-phase-role-system.md`
- `references/player-roles\fm27-ip-role-catalog.md`
- `references/tactics\fm27-tactical-engineering-principles.md`
- `references/tactics\opposition-counterplay-and-set-pieces.md`
- `references/tactics\formations-back-three.md`
- `references/tactics\formations-back-four.md`
- `references/game-mechanics\tactical-effectiveness-cohesion-morale.md`
- `references/experiments\tactical-testing-framework.md`
- `references/player-development\fm27-player-development-and-training.md`
- `references/game-mechanics\attributes-and-physical-meta.md`
