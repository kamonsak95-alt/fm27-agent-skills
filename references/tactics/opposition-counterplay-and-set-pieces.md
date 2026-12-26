# FM27 Opposition Counterplay Matrix & Set-Piece Templates (`27.2.1`)

- **Topic**: 6×6 tactical counterplay matrix for the lab's six blueprints (`3-4-2-1`, `3-4-1-2`, `4-2-3-1`, `4-3-3`, `4-4-2`, `4-1-4-1`), mapped to verified `FM.UI.TacticalTweak` dugout tweaks and `TacticTeamInstructionOptions`, plus reusable set-piece routine templates aligned with `SI.Match.SetPieceType`.
- **Game Version**: FM27 `27.2.1`
- **Confidence Level**: **`HYPOTHESIS`** (tactical blueprints & matchup logic not yet validated with 20-match controlled runs per `GAP-08`) / `VERIFIED` (referenced enum names from `FM.UI.dll` & `SI.Match.dll`)
- **Last Verification Date**: `2026-12-25`

> [!WARNING]
> Treat every matchup advantage below as a **pre-test tactical `HYPOTHESIS`**. Validate with `experiments/` protocols and `prototypes/tactical-analyzer/analyze_tactics.py` before marking any counterplay adjustment as proven.

---

## 1. 6×6 Opposition Counterplay Matrix (Row = Your Shape vs Column = Enemy Shape)

| Your Shape \ Enemy | vs `3-4-2-1` | vs `3-4-1-2` | vs `4-2-3-1` | vs `4-3-3` | vs `4-4-2` | vs `4-1-4-1` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`3-4-2-1`** | Mirror match: win wide WB duels; target enemy outer CB space with `ChannelForward`. | Outnumber their flanks 2v1; `PressingTrapOut` + force away from central 10/2-ST diamond. | Natural 3-2 vs 4-2-3-1 press (`+1` at back); watch enemy `IF`/`WF` pinning WBs deep. | Risky vs 3-man midfield overload if enemy plays direct over wing; invert one AM deeper (`OPTrackingAttackingMidfielder`). | Strong central 3v2/4v2 box vs flat 2 CMs; keep 3 CBs vs 2 STs (`+1` rest defence). | Very patient build-up needed; switch flanks fast (`ExploitTheWidth`) to stretch flat 4-1-4. |
| **`3-4-1-2`** | Box 2 ST + 1 AM vs 3 CBs pins back 3; exposed on flanks — use `WideCoverDefensiveMidfielder`. | Central chaos; test `GoNarrower` + `FocusPlayDownTheMiddle` only if superior in technical duels. | Punish space beside enemy double pivot with `SplittingOutletCentreForward` + high `10`. | Weak defending wide triangles (`WB` isolated 1v2); shift OOP to `OPTrackingWideMidfielder` / low cross invite (`CrossStop`). | Dominates centre (3v2 + 3v2 CB-vs-ST), vulnerable only to early diagonal switches. | Struggles breaking 5-midfield low block without WBs holding max width (`SetupWiderInPossession`). |
| **`4-2-3-1`** | Drop 10 to screen pivot or trap wide (`PressingTrapOut`); watch 2 AMs occupying both half-spaces. | Overloads flanks 2v1 (`FB` + `W`) against lone enemy `WB`; punish aggressively down both wings. | Neutral mirror; decide via rest defence (3-2 vs 3-1) and `27.2.0` far-post `WF` runs. | Watch enemy single DM screening your `10`; swap `10` to `ChannelMidfielder`-style half-space drift / `SwapWings`. | Beats flat 4-4-2 centrally (`3v2`); keep 1 FB holding (`InsideFullBack`) vs 2-ST counter threat. | Patient probe (`WorkBallIntoBox` / `PlayWithMorePatience`) to pull enemy DM horizontally. |
| **`4-3-3`** | Strong central 3v2 vs enemy pivot if WMs track WBs; watch `3-4-2-1` box midfield overload in build-up. | Huge 2v1 wide overloads; `FocusPlayDownBothFlanks` + `CrossStop` to deny supply to 2 STs. | Natural matchup: single `DM` screens enemy `10`, two `8`s duel enemy double pivot. | Mirror; edge comes from GK+CB build-up vs first press (`PlayThroughPress`) and `27.2.0` far-post runs. | Central 3v2 superiority (`FocusPlayDownTheMiddle`); keep CB-CB + DM (`3+0`/`2+1`) vs 2 STs. | High possession battle; avoid low-xG long shots (`StayPatient` / `WorkBallIntoBox`). |
| **`4-4-2`** | Narrow mid block gets bypassed centrally; tuck wide mids inward (`OPTrackingWideMidfielder`) and counter early. | Vulnerable centrally (`2v3`) unless strikers split channels directly behind WBs (`PassingReceptionIntoSpace`). | Classic underdog counter setup: double banks screen `10`; hit enemy exposed FB space on transition. | Must keep narrow compact distances between lines (`DropOff` if slow CBs) and punish space behind `8`s. | Pure duel quality + set pieces; use `SupportingRunsCombinedOverlap*` on stronger flank. | Very cagey low-xG match; rely on direct 2-ST combinations & dead balls (`PlayForSetPieces`). |
| **`4-1-4-1`** | Excellent OOP shield (5 midfielders vs 2 AMs + 2 WBs); struggles progressing unless an `8` surges late. | Strong central screen against 10 + 2 STs; force play wide and deny crosses (`CrossStop`). | Neutralizes enemy `10` via single `DM`; need `ChannelForward` or `WideForward` to avoid sterile possession. | Solid defensive control; must commit at least one CM (`ChannelMidfielder` / `BoxToBoxMidfielder`) to box. | Controls centre (`3v2` vs flat 2 CMs); slow to break down if strikers isolated (`BypassPress` option). | Stalemate risk; trigger `MakeSomethingHappen` or `SwapWings` + near-post corners to break deadlock. |

---

## 2. In-Match Dugout Tweak Playbook (`FM.UI.TacticalTweak` — `VERIFIED` names, `HYPOTHESIS` triggers)

| Match State / Symptom | Recommended `TacticalTweak` | Complementary `TacticTeamInstructionOptions` | Watch-Out |
| :--- | :--- | :--- | :--- |
| Chasing goal after 70' vs low block | `ThrowTheKitchenSink` / `PlayWithMoreUrgency` | `PassingReceptionIntoSpace`, `WhippedCrosses`, `AttackingTransitionCounter` | Rest defence drops below 3-1; vulnerable to `OPSplittingOutlet` counters. |
| Protecting 1-goal lead after 75' | `LockItDown` / `TakeABreather` | `WasteTimeMoreOften`, `DefenceTransitionRegroup`, `HoldShape` | Invites sustained pressure if you remove ALL forward outlet threat. |
| Getting pressed off the ball in own third | `GoLong` *(bypass)* OR `PlayOutTheBack` *(if elite composure)* | `BypassPress`, `GoalKicksLong`, `GKDistributionTargetTargetman` | Switching to `GoLong` without an aerial ST/target loses second balls. |
| Enemy packing central corridor (5-mid block) | `ExploitTheWidth` / `SwapWings` | `SetupWiderInPossession`, `FocusPlayDownBothFlanks`, `LookForOverlapBoth` | Ensure opposite FB holds (`InsideFullBack` / `OPHoldingFullBack`). |
| Enemy wingers pinning FBs back & whipping crosses | `EngageYourOpponent` (if superior duels) / `GoNarrower` | `CrossStop`, `PressingTrapOut` | Verify FB has `WideCoverDM` protection. |
| High fatigue / yellow cards after 60' | `PressLessAggressively` / `EaseOff` | `PressingIntensityLower`, `StayOnFeet`, `TakeABreather` | Mandatory watch in FM27 due to sharper stamina decay. |
| Over-shooting low-xG efforts from 25 yards | `PlayWithMorePatience` / `KeepItSimple` | `ShotsFromDistanceStayPatient`, `WorkBallIntoBox` | Patch `27.2.0` already trimmed poor long shots, so monitor shot map first. |

---

## 3. Set-Piece Routine Templates (`SI.Match.SetPieceType` — `VERIFIED` categories)

`SI.Match.SetPieceType` exposes 18 categories (`Corner`, `ThrowDefensive`, `ThrowMidfield`, `ThrowAttacking`, `ThrowAttackingFlatThrow`, `Penalty`, `GoalKick`, 7 `FreeKick*` zones, `KickOff`).

### A. Attacking Corner Template (`STRONGLY SUPPORTED` / `HYPOTHESIS`)
- **Delivery**: `Inswinging` to **Near Post** (right-footer from left, left-footer from right).
- **Roles (11 players)**:
  - `1` Taker (best `Corners` + `Crossing` + `Technique`).
  - `1` **Near-Post Primary Target** (highest `Jumping Reach` + `Heading` + `Bravery`).
  - `1` **Goalkeeper Disrupter / Challenge Keeper** (high `Strength` + `Jumping Reach` + `Aggression`).
  - `1` **Far-Post Runner** (second-best aerial threat / `Off the Ball`).
  - `1` **Near-Post Flick/Lurk** (decent `Anticipation` + `Finishing`).
  - `1` **Edge of Area** (high `Long Shots` / `First Touch` / `Decisions` to recycle cleared balls).
  - `2` **Stay Back** (**Fastest** defenders by `Pace` + `Acceleration` — non-negotiable for counter prevention).
  - `2` **Stay Back if Needed** (balanced midfielders ready to sprint back or close down transition).
  - `1` **GK** (back).

### B. Defending Corner Template
- **Hybrid Structure**:
  - `3` **Zonal (6-yard box / Near, Centre, Far)** — highest `Jumping Reach` + `Heading` + `Positioning`.
  - `3` **Man-Mark Tall/Dangerous** — assigned automatically to enemy's top 3 aerial threats.
  - `1` **Close Short / Edge** — stops short corner combinations & screens cutbacks.
  - `2` **Edge / Counter Release** — agile players clearing second balls.
  - `1` **Stay Forward** — fastest `Outlet` forward (forces 2 enemy defenders to stay back, reducing box congestion by 2v2!).
  - `1` **GK**.

### C. Attacking Throw-In (`ThrowAttackingFlatThrow` / Long Throw) & Free Kicks
- **HYPOTHESIS**: Test `ThrowAttackingFlatThrow` when the squad has a dedicated `Long Throws` ≥14 taker + ≥2 high-`Jumping Reach` targets; otherwise prefer short recycled possession (`KeepItSimple`) to protect rest defence.
- **`FreeKickWideQuiteNearOppGoal` / `FreeKickCornerPosition`**: Mirror attacking corner assignments (keep 2 fastest defenders back — wide FKs cause the highest transition-goal risk in FM).
- **HYPOTHESIS** for `FreeKickShootingChance`: Assign highest `Free Kick Taking` + `Technique` + `Composure`; switch off direct shooting if angle is extreme and player has `<13` Free Kick Taking.
