# FM27 Back-Four Tactical Blueprints (4-2-3-1, 4-3-3, 4-4-2, 4-1-4-1)

- **Topic**: Complete 13-point FM27 tactical blueprints for `4-2-3-1`, `4-3-3`, `4-4-2`, and `4-1-4-1`
- **Game Version**: FM27 `27.2.x`
- **Confidence Level**: `HYPOTHESIS` (engineered from verified FM27 `27.2.1` mechanics; validate via `experiments/tactical-testing-framework.md`)
- **Role Naming**: Normalized to exact active FM27 `27.2.1` `FM.UI` / `english.ltc` identifiers (`40` active IP / `39` active OOP) with `[c=X]` Tactical Complexity weights from `generated_tactical_complexity_constants.jsb` (`LOC-09`).
- **Last Verification Date**: `2026-12-25`

---

## Blueprint 3: 4-2-3-1 — Modern Asymmetric Control & Press

### 1. Formation
- **In-Possession (IP)**: `4-2-3-1` (2 DMs, 1 AM, 2 Wingers, 1 ST) -> morphs into `3-2-5` in build-up.
- **Out-of-Possession (OOP)**: `4-4-2` (AM steps alongside ST to press) or `4-2-3-1` mid-high block.

### 2. Player Roles (IP / OOP — `27.2.1` Verified Names `[IP c + OOP c]`)
- **GK**: `BallPlayingGoalkeeper` (`[2]`, `BGK`) / `OPSweeperKeeper` (`[2]`)
- **LB**: `InsideFullBack` (`[1]`, `IFB`) / `OPHoldingFullBack` (`[1]`, `HFB`)
- **LCB**: `BallPlayingCentreBack` (`[2]`, `BCB`) / `OPCoveringCentreBack` (`[1]`, `CCB`)
- **RCB**: `CentreBack` (`[1]`, `CB`) / `OPStoppingCentreBack` (`[1]`, `SCB`)
- **RB**: `AdvancedWingBack` (`[1]`, `AWB`) / `OPPressingFullBack` (`[2]`, `PFB`)
- **LDM**: `DeepLyingPlaymaker` (`[1]`) / `OPScreeningDefensiveMidfielder` (`[1]`, `SDM`)
- **RDM**: `BoxToBoxMidfielder` (`[1]`) / `OPWideCoverDefensiveMidfielder` (`[2]`, `WDM`, *"Wide Covering DM"*)
- **LW**: `Winger` (`[0]`) / `OPTrackingWinger` (`[1]`, `TW`)
- **AM**: `AttackingMidfielder` (`[0]`, `AM`) or `AdvancedPlaymaker` (`[2]`) / `OPTrackingAttackingMidfielder` (`[1]`, `TAM`)
- **RW**: `InsideForward` (`[2]`) or `WideForward` (`[1]`, `WFD`) / `OPInsideOutletWinger` (`[2]`, `IOW`)
- **ST**: `ChannelForward` (`[1]`, `CHF`) / `OPCentralOutletCentreForward` (`[1]`, `OCF`)

*(Role-only Player Complexity sum = **12 IP + 14 OOP = 26** across 11 players; avg `2.36` vs `Player MAX = 9`.)*

### 3. Role Compatibility
- **Left Flank**: `Holding FB` forms back-3 rest defence while `Touchline Winger` holds width; AM drifts into left half-space.
- **Right Flank**: `Inside Forward` cuts into right half-space while `Attacking WB` overlaps wide; `Wide Covering RDM` covers behind RB.
- **Double Pivot**: Post-27.2.0 DM positioning keeps the double pivot disciplined behind attacks.

### 4. Team Instructions
- **Mentality**: Positive.
- **In Possession**: Slightly Shorter Passing, Higher Tempo, Play Out of Defence, Work Ball Into Box (situational).
- **Transition**: Counter-Press, Counter, Distribute Quickly to CBs.
- **Out of Possession**: High Press, Higher Defensive Line, More Often Trigger Press, Prevent Short GK Distribution.

### 5. Player Instructions
- **LW**: Stay Wider, Aim Crosses Far Post.
- **RW**: Sit Narrower, Cut Inside.
- **LB**: Stay Back / Sit Narrower (forms back 3).

### 6. In-Possession Structure
- Clean **3-2-5**: LB+LCB+RCB (3) + LDM+RDM (2) + LW, AM, ST, RW, RB (5 lanes).

### 7. Out-of-Possession Structure
- **4-2-3-1** / **4-4-2** high press; `Inside Outlet RW` + `Central Outlet ST` provide dual counter threat while 8 players lock down defensive shape.

### 8. Transition Behavior
- **Attacking**: Immediate diagonal to RW/ST or overlap to RB; high-tempo verticality.
- **Defensive**: Aggressive 4-man front counter-press backed by 3-2 rest defence.

### 9. Strengths
- Most versatile, balanced FM27 meta formation; low-to-moderate Tactical Complexity; excels against both 4-back and 3-back shapes.

### 10. Weaknesses
- Can be overloaded in central midfield by a 3-man midfield (`4-3-3`) if the AM fails to track back.
- High stamina drain on RW/LW/RB in relentless pressing.

### 11. Squad Requirements
- Fast `Channel Forward` (`Pace/Acc ≥15`), high-Work-Rate double pivot, at least 1 strong aerial CB (`Jumping Reach ≥14`), 1 attacking RB + 1 defensively sound LB.

### 12. Tactical Counters
- **Against 4-3-3 midfield overload**: Keep AM as `OPTrackingAttackingMidfielder` (`TAM`) and drop Line of Engagement to Mid Block.
- **Against deep low block**: Switch LB to `InsideWingBack` (`IWB`, `[2]`) to push LDM higher.

### 13. Testing Recommendations
- Use as primary control benchmark in 20-match runs; test `Holding FB + Overlapping WB` vs `Double Inverted WB` variants.

---

## Blueprint 4: 4-3-3 — Positional Dominance & Midfield Control

### 1. Formation
- **In-Possession (IP)**: `4-3-3` (1 DM, 2 CMs, 2 Wingers, 1 ST) -> morphs into `3-2-5` or `2-3-5`.
- **Out-of-Possession (OOP)**: `4-3-3` / `4-1-4-1` compact midfield screen.

### 2. Player Roles (IP / OOP — `27.2.1` Verified Names `[IP c + OOP c]`)
- **GK**: `BallPlayingGoalkeeper` (`[2]`, `BGK`) / `OPSweeperKeeper` (`[2]`)
- **LB**: `InsideWingBack` (`[2]`, `IWB`) / `OPHoldingFullBack` (`[1]`, `HFB`)
- **LCB / RCB**: `BallPlayingCentreBack` (`[2]`) + `CentreBack` (`[1]`) / `OPCoveringCentreBack` (`[1]`) + `OPStoppingCentreBack` (`[1]`)
- **RB**: `AdvancedWingBack` (`[1]`, `AWB`) / `OPPressingFullBack` (`[2]`, `PFB`)
- **DM**: `DefensiveMidfielder` (`[0]`) or `HalfBack` (`[2]`) *(note: legacy `Anchor` absent from `27.2.1` complexity table)* / `OPScreeningDefensiveMidfielder` (`[1]`, `SDM`)
- **LCM**: `ChannelMidfielder` (`[1]`, `CHM`) or `MidfieldPlaymaker` (`[2]`, `MPM`) *(note: legacy `Mezzala` absent from `27.2.1` complexity table)* / `OPPressingCentralMidfielder` (`[2]`, `PCM`)
- **RCM**: `BoxToBoxMidfielder` (`[1]`) or `WideCentralMidfielder` (`[1]`, `WCM`) / `OPWideCoverCentralMidfielder` (`[2]`)
- **LW**: `Winger` (`[0]`) / `OPTrackingWinger` (`[1]`, `TW`)
- **RW**: `InsideForward` (`[2]`) / `OPTrackingWinger` (`[1]`, `TW`)
- **ST**: `DeepLyingForward` (`[2]`) or `ChannelForward` (`[1]`, `CHF`) / `OPCentralOutletCentreForward` (`[1]`, `OCF`)

*(Role-only Player Complexity sum using first-listed options = **14 IP + 15 OOP = 29** across 11 players.)*

### 3. Role Compatibility
- `Inverted LB` pairs with `DM` to create a 2-man pivot in build-up, freeing `LCM` to attack the left half-space while `LW` holds touchline width.
- On the right, `RW` cuts inside while `RB` overlaps and `RCM` (`Wide Covering`) protects the right channel.

### 4. Team Instructions
- **Mentality**: Positive / Control.
- **In Possession**: Shorter Passing, Standard Tempo, Play Out of Defence, Be More Expressive (elite squads only).
- **Transition**: Counter-Press, Distribute to CBs/DM.
- **Out of Possession**: High Press, Higher Defensive Line, More Often Trigger Press.

### 5. Player Instructions
- **LW**: Stay Wider; **RW**: Sit Narrower; **DM**: Hold Position, Take Fewer Risks.

### 6. In-Possession Structure
- **2-3-5** or **3-2-5** with supreme central triangle density, dominating possession (58–65%+) and suffocating opposition build-up.

### 7. Out-of-Possession Structure
- **4-1-4-1** mid-high block: 3 central midfielders deny vertical passes through the middle; wingers track opposing full-backs.

### 8. Transition Behavior
- **Attacking**: Controlled progression through half-spaces or quick switch to isolated LW.
- **Defensive**: Instant surrounding counter-press via midfield triangle + IWB.

### 9. Strengths
- Best midfield control in FM27; low concession rate; naturally counters `4-2-3-1` by outnumbering the double pivot.

### 10. Weaknesses
- Can isolate the lone striker if wingers and LCM don't make timely box runs.
- High Tactical Complexity when using `InsideWingBack` (`[2]`, `IWB`) + `HalfBack` (`[2]`) (slower Tactical Understanding gain).

### 11. Squad Requirements
- Press-resistant DM (`Composure/Decisions/Positioning ≥14`), intelligent technical IWB, dynamic box-crashing LCM, elite wide forwards.

### 12. Tactical Counters
- **Against 3-4-2-1 twin AMs**: Switch DM to `Dropping Defensive Midfielder` (OOP) or drop into `4-1-4-1` low/mid block.

### 13. Testing Recommendations
- Measure `Possession %`, `Field Tilt`, `Passes Allowed Per Defensive Action (PPDA)`, and `ST Touches in Box` over 20 matches.

---

## Blueprint 5: 4-4-2 — Direct Transition & Twin-Striker Press

### 1. Formation
- **In-Possession (IP)**: `4-4-2` (2 CBs, 2 FBs, 2 CMs, 2 Wide Midfielders, 2 STs).
- **Out-of-Possession (OOP)**: Classic two-bank `4-4-2` mid block.

### 2. Player Roles (IP / OOP — `27.2.1` Verified Names `[IP c + OOP c]`)
- **GK**: `Goalkeeper` (`[1]`, `GK`) / `OPLineKeeper` (`[0]`, `LHK`, *"Line-Holding Goalkeeper"*)
- **LB / RB**: `FullBack` (`[0]`) + `WingBack` (`[0]`) / `OPHoldingFullBack` (`[1]`, `HFB`) + `OPPressingFullBack` (`[2]`, `PFB`)
- **LCB / RCB**: `CentreBack` (`[1]`) + `CentreBack` (`[1]`) / `OPStoppingCentreBack` (`[1]`, `SCB`) + `OPCoveringCentreBack` (`[1]`, `CCB`)
- **LCM**: `DeepLyingPlaymaker` (`[1]`) / `OPScreeningCentralMidfielder` (`[1]`, `SCM`)
- **RCM**: `BoxToBoxMidfielder` (`[1]`) / `OPPressingCentralMidfielder` (`[2]`, `PCM`)
- **LM**: `Winger` (`[0]`) or `WideMidfielder` (`[0]`, `WMF`) / `OPTrackingWideMidfielder` (`[1]`, `TWM`)
- **RM**: `InsideWinger` (`[1]`, `IW`) or `PlaymakingWinger` (`[2]`, `PW`) / `OPWideOutletWideMidfielder` (`[1]`, `OWM`)
- **LST**: `ChannelForward` (`[1]`, `CHF`) / `OPSplittingOutletCentreForward` (`[2]`, `SCF`)
- **RST**: `TargetForward` (`[1]`) or `DeepLyingForward` (`[2]`) / `OPTrackingCentreForward` (`[1]`, `TCF`)

*(Role-only Player Complexity sum using first-listed options = **8 IP + 13 OOP = 21** — lowest IP burden of all 6 blueprints!)*

### 3. Role Compatibility
- **Classic Big-and-Fast Strike Pair**: `Target/DLF` holds up play and wins aerial duels (`Jumping Reach/Strength`) while `Channel Forward` attacks space behind CBs (`Pace/Acc`).
- **Low Tactical Complexity**: Fastest Tactical Understanding gain in FM27 — ideal for underdog, newly promoted, or lower-league squads.

### 4. Team Instructions
- **Mentality**: Balanced / Positive.
- **In Possession**: Standard-to-More Direct Passing, Higher Tempo, Pass Into Space, Hit Early Crosses (situational).
- **Transition**: Counter, Regroup (or selective Counter-Press), Distribute Quickly to Target/Flanks.
- **Out of Possession**: Mid Block, Standard Defensive Line, Standard Trigger Press, Trap Outside.

### 5. Player Instructions
- **LCM**: Hold Position; **LST**: Move Into Channels; **LM**: Cross From Deep / Far Post.

### 6. In-Possession Structure
- **4-2-4** / **3-2-5** in attack: direct vertical lanes into twin strikers + wide delivery from LM/RB.

### 7. Out-of-Possession Structure
- Compact **4-4-2** two banks of four — ultra-resilient horizontal compactness, low stamina burn.

### 8. Transition Behavior
- **Attacking**: Immediate 2–3 pass vertical counter into `Splitting Outlet LST` or `Wide Outlet RM`.
- **Defensive**: Fast `Regroup` into two banks of four, absorbing pressure without leaving space behind.

### 9. Strengths
- Minimal Tactical Complexity -> rapid max Tactical Effectiveness.
- Devastating on transitions and aerial crosses; sustainable stamina over 90 minutes.

### 10. Weaknesses
- Outnumbered 2v3 in central midfield against `4-3-3` or `4-2-3-1` with a dropping AM.
- Lower possession share; requires clinical finishing.

### 11. Squad Requirements
- Disciplined CMs with high `Work Rate`/`Positioning`, 1 rapid `Channel Forward`, 1 aerial/linking striker, solid aerial CBs.

### 12. Tactical Counters
- **Against 3-man midfield dominance**: Pull RST into `Tracking Centre Forward` to screen opponent DM, or shift to `4-1-4-1` when protecting a lead.

### 13. Testing Recommendations
- Test specifically with underdog/mid-table squads over 20 matches; track `xG per Shot`, `Counter-Attack Goals`, and `Minutes 70–90 Goals Conceded`.

---

## Blueprint 6: 4-1-4-1 — Defensive Fortress & Counter-Attacking Block

### 1. Formation
- **In-Possession (IP)**: `4-1-4-1` (1 DM, 2 CMs, 2 Wide Midfielders, 1 ST) -> morphs into `3-2-5` or `4-3-3` in possession.
- **Out-of-Possession (OOP)**: Ultra-compact `4-1-4-1` low/mid block.

### 2. Player Roles (IP / OOP — `27.2.1` Verified Names `[IP c + OOP c]`)
- **GK**: `NoNonsenseGoalkeeper` (`[0]`, `NGK`) or `Goalkeeper` (`[1]`) / `OPLineKeeper` (`[0]`, `LHK`, *"Line-Holding Goalkeeper"*)
- **LB / RB**: `InsideFullBack` (`[1]`, `IFB`) or `FullBack` (`[0]`) / `OPHoldingFullBack` (`[1]`, `HFB`) ×2
- **LCB / RCB**: `NoNonsenseCentreBack` (`[0]`) + `CentreBack` (`[1]`) / `OPStoppingCentreBack` (`[1]`, `SCB`) + `OPCoveringCentreBack` (`[1]`, `CCB`)
- **DM**: `DefensiveMidfielder` (`[0]`) *(note: legacy `Anchor` absent from `27.2.1` complexity table)* / `OPScreeningDefensiveMidfielder` (`[1]`, `SDM`)
- **LCM**: `DeepLyingPlaymaker` (`[1]`) / `OPPressingCentralMidfielder` (`[2]`, `PCM`)
- **RCM**: `BoxToBoxMidfielder` (`[1]`) / `OPWideCoverCentralMidfielder` (`[2]`, `WCM`)
- **LM / RM**: `WideMidfielder` (`[0]`) or `Winger` (`[0]`) / `OPTrackingWideMidfielder` (`[1]`, `TWM`) + `OPWideOutletWideMidfielder` (`[1]`, `OWM`)
- **ST**: `ChannelForward` (`[1]`, `CHF`) / `OPSplittingOutletCentreForward` (`[2]`, `SCF`)

*(Role-only Player Complexity sum using first-listed options = **4 IP + 13 OOP = 17** — lowest total role complexity of all 6 blueprints!)*

### 3. Role Compatibility
- The dedicated `Screening DM` sits permanently in "Zone 14" (between CBs and CMs), neutralizing opposition #10s and shadow strikers.
- Two wide midfielders + 2 CMs form a 4-man second line, preventing both central and flank penetration.

### 4. Team Instructions
- **Mentality**: Cautious / Balanced.
- **In Possession**: More Direct Passing, Higher Tempo, Pass Into Space, Run At Defence (on counters).
- **Transition**: Counter, Regroup, Distribute Quickly to Flanks / Over Opposition Defence.
- **Out of Possession**: Low Block (vs elites) or Mid Block (vs equals), Standard Defensive Line, Step Up Less / Drop Off (vs rapid strikers).

### 5. Player Instructions
- **DM**: Hold Position, Shoot Less Often, Tackle Harder (if high Tackling).
- **ST**: Move Into Channels, Tackle Less (save stamina for sprints).
- **Wide Outlet RM**: Stay Wider, Get Further Forward.

### 6. In-Possession Structure
- **4-1-2-3** / **3-2-4-1** on the break: fast vertical release to `ST` and `Wide Outlet RM`, supported by late-arriving `RCM`.

### 7. Out-of-Possession Structure
- **4-1-4-1** double-shielded block: 9 outfield players behind the ball (or 8 if 1 winger stays as outlet), starving opponents of central xG.

### 8. Transition Behavior
- **Attacking**: Direct, ruthless 3-second counters into space behind high-pressing opponents.
- **Defensive**: Zero chasing; instant `Regroup` into compact vertical/horizontal spacing.

### 9. Strengths
- Best giant-killing / away-game / lead-protection system in FM27.
- Completely neutralizes `4-2-3-1` AMs and `3-4-2-1` twin half-space creators.

### 10. Weaknesses
- Struggles to break down other low blocks when expected to dominate possession.
- Lone striker can be starved if `RCM` and wingers don't break forward fast enough.

### 11. Squad Requirements
- Elite `Positioning`/`Tackling` Anchor DM, two high-`Jumping Reach` CBs, rapid `Channel Forward` (`Pace/Acc ≥15`), at least one rapid counter-attacking winger.

### 12. Tactical Counters
- **When trailing or facing a low block**: Push LM/RM to AML/AMR (`4-3-3`), switch mentality to Positive, enable `Counter-Press`.

### 13. Testing Recommendations
- Test specifically as an underdog (lower CA squad vs top-6 opposition) over 20 matches; track `xGA (Expected Goals Against)`, `Shots Faced Inside Box`, and `Points vs Top-Half`.
