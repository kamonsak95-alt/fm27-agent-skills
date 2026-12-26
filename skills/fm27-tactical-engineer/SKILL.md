---
name: fm27-tactical-engineer
description: >-
  Use when designing, analyzing, troubleshooting, or optimizing Football Manager 27 (FM27)
  tactics, formations, In-Possession/Out-of-Possession roles, Team/Player Instructions,
  set pieces, or Tactical Effectiveness for a specific squad.
---

# FM27 Tactical Engineer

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
4. **Control Tactical Complexity, Slot Split & Training** (`VERIFIED` `simatch.fmf` / `training.fmf` / `constants.fmf`): Match Effectiveness = **`50%` Tactical Understanding + `25%` Player Buy-In + `15%` Next Match Info + `10%` Player Ability** (thresholds: Moderate `66`, High `80`; trend `3` matches / `±10`). Complexity = **`60%` Team (`0..49`) + `30%` Player (`0..9`) + `10%` Opposition**. Training slot split: `1` tactic = **`100%`**, `2` = `80/20`, `3` = `80/10/10`. Weekly session caps: `Tactical Understanding ≤16`, `Match Prep ≤9`, `Physical & Recovery ≤21` — watch for the **Recovery Overload Trap** (e.g., 13 recovery vs 1 tactical session stalling Understanding below `66`). Keep `Club Pro Senior - Tactical Focus - Balanced` (`TU=8` in 1-match / `TU=16` in 0-match weeks; avoid `3`-pt items like `COUNTER_PRESS`, `MUCH_SHORTER`, `PLAY_THROUGH_THE_PRESS`, `FALSE_NINE`, `FREE_ROLE`, `DROPPING_DEFENSIVE_MIDFIELDER` early in rebuilds); switch to `Fixture Congestion` in `≥3`-match weeks. Never break promises to Team Leaders (`25%` Buy-In hit). Design final-third patterns for unobstructed central cutbacks & far-post arrivals (`27_1_0_47` xG penalizes blocked/angled shots `2–3.7×` harder than FM24). Aerial height scouting (`tables.fmf`): Male CB/ST **`≥189 cm`** unlocks `JR 16–20`; Female **`≥175 cm`** (`15+`); Male GK **`≥195 cm`** (`AR 16–20`).
5. **Define Set Pieces & OIs**: Blend near-post decoys with **far-post aerial threats** or **short corners** (FM27 AI stacks the near post heavily); hybrid 6-yard zonal + man-marking on defending corners; targeted OIs only (`Show Onto Weaker Foot`, selective press on slow DLPs).
6. **Attach Controlled Test Plan**: Tag every untested blueprint as `HYPOTHESIS` and define a ≥20-match single-variable test tracking `xGD/90`, `xG/Shot`, `Shots Faced Inside Box`, and `Minutes 70-90 GA`.

## Quality Checks
- Every tactical blueprint includes all 13 sections (Formation IP/OOP, Roles IP/OOP, Compatibility, TIs, PIs, IP Structure, OOP Structure, Transitions, Strengths, Weaknesses, Squad Requirements, Counters, Testing Recommendations).
- Zero FM24 legacy duty terminology (`Support`, `Attack`, `Defend` duties).
- Explicit evidence tag (`HYPOTHESIS` until tested in-game).

## Common Mistakes
- Copying FM24 max-intensity Gegenpress onto a newly promoted FM27 squad -> tanks Tactical Complexity and causes 60'+ stamina collapse.
- Stacking 3+ OOP `Outlet` roles -> creates a 7v10 defensive block.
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
