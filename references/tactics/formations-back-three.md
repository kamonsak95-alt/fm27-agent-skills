# FM27 Back-Three Tactical Blueprints (3-4-2-1 & 3-4-1-2)

- **Topic**: Complete 13-point FM27 tactical blueprints for `3-4-2-1` and `3-4-1-2` using dual-phase IP/OOP design
- **Game Version**: FM27 `27.2.x`
- **Confidence Level**: `HYPOTHESIS` (engineered from verified FM27 `27.2.1` mechanics; requires controlled multi-match validation per `experiments/tactical-testing-framework.md`)
- **Role Naming**: Normalized to exact active FM27 `27.2.1` `FM.UI` / `english.ltc` identifiers (`40` active IP / `39` active OOP) with `[c=X]` Tactical Complexity weights from `generated_tactical_complexity_constants.jsb` (`LOC-09`).
- **Last Verification Date**: `2026-12-25`

---

## Blueprint 1: 3-4-2-1 — Balanced Control / Aggressive Mid-High Press

### 1. Formation
- **In-Possession (IP)**: `3-4-2-1` (3 CBs, 2 WBs, 2 DMs, 2 AMs, 1 ST) -> morphs into `3-2-4-1` / `3-2-5` in final third.
- **Out-of-Possession (OOP)**: `5-2-2-1` (WBs drop to back 5; AMs screen half-spaces) or `3-4-2-1` high press.

### 2. Player Roles (IP / OOP — `27.2.1` Verified Names `[IP c + OOP c]`)
- **GK**: `BallPlayingGoalkeeper` (`[2]`, `BGK`) / `OPSweeperKeeper` (`[2]`)
- **LCB / RCB**: `WideCentreBack` (`[1]`, `WCB`) or `BallPlayingCentreBack` (`[2]`, `BCB`) / `OPStoppingWideCentreBack` (`[1]`, `SWD`)
- **CCB**: `CentreBack` (`[1]`, `CB`) / `OPCoveringCentreBack` (`[1]`, `CCB`)
- **LWB / RWB**: `AdvancedWingBack` (`[1]`, `AWB`) / `OPPressingWingBack` (`[2]`, `PWB`)
- **LDM**: `DeepLyingPlaymaker` (`[1]`) / `OPScreeningDefensiveMidfielder` (`[1]`, `SDM`)
- **RDM**: `BoxToBoxMidfielder` (`[1]`) or `DefensiveMidfielder` (`[0]`) *(note: legacy `BallWinningMidfielder` absent from `27.2.1` complexity table)* / `OPPressingDefensiveMidfielder` (`[2]`, `PDM`)
- **LAM / RAM**: `AttackingMidfielder` (`[0]`, `AM`) or `ChannelMidfielder` (`[1]`, `CHM`) or `FreeRole` (`[3]`, `FR`) *(FM24 `"Shadow Striker"` has `0` hits in `27.2.1` `english.ltc`)* / `OPTrackingAttackingMidfielder` (`[1]`, `TAM`)
- **ST**: `ChannelForward` (`[1]`, `CHF`) / `OPCentralOutletCentreForward` (`[1]`, `OCF`)

*(Role-only Player Complexity sum using first-listed options = **10 IP + 15 OOP = 25** across 11 players; rises fast if adding `BCB`/`OverlappingCentreBack` `[3]` or `FreeRole` `[3]`.)*

### 3. Role Compatibility
- **Width**: Provided exclusively by LWB/RWB so LAM/RAM occupy the left/right half-spaces without collision.
- **Box Overload**: Twin AMs + Channel Forward attack the 3 central lanes while 3 CBs + 2 DMs form a rock-solid `3-2` rest defence.
- **OOP Balance**: Outer CBs (`Stopping Wide CB`) step out to cover behind `Pressing Wing-Backs`, while CCB (`Covering CB`) sweeps centrally.

### 4. Team Instructions
- **Mentality**: Positive (vs equals/weaker) or Balanced (away vs elites).
- **In Possession**: Slightly Shorter Passing, Standard-to-Higher Tempo, Play Out of Defence, Pass Into Space (when opponent plays high line), Work Ball Into Box (if long-shot spam appears).
- **Transition**: Counter-Press, Counter (selective), Distribute Quickly to CBs/WBs.
- **Out of Possession**: Higher Line of Engagement (or Mid Block away), Higher Defensive Line, More Often Trigger Press, Trap Outside.

### 5. Player Instructions
- **LWB / RWB**: Stay Wider, Cross From Byline / Aim Far Post (leverages 27.2.0 far-post movement).
- **LAM / RAM**: Sit Narrower / Move Into Channels, Shoot Less Often (if low Long Shots).
- **LDM**: Hold Position, Take Fewer Risks (if pressed heavily).

### 6. In-Possession Structure
- Forms a **3-2-5** (3 CBs + 2 DMs forming a box base; LWB, LAM, ST, RAM, RWB occupying all 5 vertical lanes).

### 7. Out-of-Possession Structure
- Compacts into a **5-2-2-1** (or **5-4-1** when AMs drop deep), denying central progression and forcing opponents wide where WBs + outer CBs trap them.

### 8. Transition Behavior
- **Attacking**: Direct vertical pass into LAM/RAM in half-space or diagonal into `Channel Forward`; WBs sprint wide immediately.
- **Defensive**: Immediate 5-second counter-press from AMs + RDM; if bypassed, `3-2` base delays until WBs recover into back 5.

### 9. Strengths
- Elite central box control (`3-2-5` numerical superiority in half-spaces).
- Strongest natural rest defence (`3-2`) against 1- and 2-striker counter-attacks.
- Seamless transition between 3-back build-up and 5-back defensive solidity.

### 10. Weaknesses
- Extreme physical load on Wing-Backs (if WBs fatigue, flank width and defensive tracking collapse simultaneously).
- Vulnerable to quick diagonal switches from flank to flank if WBs are caught high.

### 11. Squad Requirements
- **Critical**: Two elite-Stamina, high-Pace Wing-Backs (`Stamina ≥15`, `Pace ≥14`, `Work Rate ≥14`).
- **Core**: 3 CBs with at least 1 strong `Jumping Reach` CCB + 2 mobile outer CBs; 2 press-resistant DMs; 2 agile half-space AMs; 1 fast `Channel Forward`.

### 12. Tactical Counters
- **Opponent 4-3-3 with wide wingers pinning WBs**: Switch one WB to `Holding Wing-Back` (OOP) and drop to Mid Block.
- **Opponent low 5-4-1**: Increase width, add `Underlap` / `Overlap`, bring on aerial Striker or push one CB into midfield.

### 13. Testing Recommendations
- Run 20-match controlled test vs `4-2-3-1` and `4-3-3` baselines; monitor WB fatigue at 65', `xG conceded from wide crosses`, and `xG per Shot` in half-spaces.

---

## Blueprint 2: 3-4-1-2 — Vertical Twin-Striker Overload

### 1. Formation
- **In-Possession (IP)**: `3-4-1-2` (3 CBs, 2 WBs, 2 DMs/CMs, 1 AM, 2 STs).
- **Out-of-Possession (OOP)**: `5-3-2` / `5-2-1-2` compact central block.

### 2. Player Roles (IP / OOP — `27.2.1` Verified Names `[IP c + OOP c]`)
- **GK**: `BallPlayingGoalkeeper` (`[2]`, `BGK`) / `OPSweeperKeeper` (`[2]`)
- **LCB / RCB**: `BallPlayingCentreBack` (`[2]`, `BCB`) / `OPStoppingWideCentreBack` (`[1]`, `SWD`)
- **CCB**: `CentreBack` (`[1]`, `CB`) / `OPCoveringCentreBack` (`[1]`, `CCB`)
- **LWB / RWB**: `AdvancedWingBack` (`[1]`, `AWB`) / `OPPressingWingBack` (`[2]`, `PWB`)
- **LDM**: `DefensiveMidfielder` (`[0]`) or `DeepLyingPlaymaker` (`[1]`) *(note: legacy `Anchor` absent from `27.2.1` complexity table)* / `OPScreeningDefensiveMidfielder` (`[1]`, `SDM`)
- **RDM**: `BoxToBoxPlaymaker` (`[3]`, `BBP`) or `BoxToBoxMidfielder` (`[1]`) / `OPWideCoverDefensiveMidfielder` (`[2]`, `WDM`, *"Wide Covering DM"*)
- **AM**: `AdvancedPlaymaker` (`[2]`) / `OPTrackingAttackingMidfielder` (`[1]`, `TAM`)
- **LST**: `ChannelForward` (`[1]`, `CHF`) / `OPSplittingOutletCentreForward` (`[2]`, `SCF`)
- **RST**: `TargetForward` (`[1]`) or `Poacher` (`[1]`) / `OPTrackingCentreForward` (`[1]`, `TCF`)

*(Role-only Player Complexity sum using first-listed options = **16 IP + 16 OOP = 32** — highest base complexity among all 6 blueprints if deploying `BoxToBoxPlaymaker` `[3]`!)*

### 3. Role Compatibility
- **Strike Partnership**: One striker stretches channels (`Channel Forward`), the other pins CBs or links play; AM feeds the triangle between them.
- **Width**: Entirely dependent on WBs; RDM (`Wide Covering`) protects the flank when RWB pushes high.

### 4. Team Instructions
- **Mentality**: Positive / Balanced.
- **In Possession**: Standard-to-More Direct Passing, Higher Tempo, Pass Into Space, Focus Play Through the Middle (or Mixed to keep WB switches alive).
- **Transition**: Counter, Counter-Press (or Regroup when protecting a lead), Distribute Quickly to Playmaker/Flanks.
- **Out of Possession**: Mid Block (or High Press vs weak build-up), Standard-to-Higher Defensive Line, Trap Outside.

### 5. Player Instructions
- **LWB / RWB**: Stay Wider, Cross More Often (Aim for Target/Far Post).
- **AM**: Roam From Position, Take More Risks.
- **LST**: Move Into Channels.

### 6. In-Possession Structure
- Forms a **3-2-1-4** / **3-2-5** with twin strikers pinning both opposition CBs, creating a 2v2 central mismatch and freeing the AM at the edge of the box.

### 7. Out-of-Possession Structure
- **5-2-1-2** / **5-3-2**: Ultra-compact central wall; `Splitting Outlet` LST stays ready for direct vertical counters.

### 8. Transition Behavior
- **Attacking**: Explosive vertical transitions — 1 pass from DM/CB to AM -> immediate through-ball to twin strikers.
- **Defensive**: Central triangle (AM + 2 DMs) blocks middle; WBs drop into back 5.

### 9. Strengths
- Brutal against 4-back systems (2 strikers + 1 AM create 3v2/3v3 overload against 2 CBs).
- High-xG central chance creation and dangerous fast breaks.

### 10. Weaknesses
- Exposed wide flanks against teams with double-width (FB + Winger 2v1 vs lone WB).
- Predictable if the AM is man-marked out of the game.

### 11. Squad Requirements
- Two complementary strikers (at least one with `Pace/Acceleration ≥15`), creative AM (`Vision/Passing/Decisions ≥14`), tireless WBs (`Stamina ≥15`), 3 solid CBs.

### 12. Tactical Counters
- **Opponent 2v1 on flanks**: Drop WBs to `OPHoldingWingBack` (`[1]`, `HWB`) and assign DMs to `OPWideCoverDefensiveMidfielder` / `OPScreeningDefensiveMidfielder`.
- **Opponent man-marking your AM**: Switch AM to `ChannelMidfielder`-style runner / `AttackingMidfielder` (`[0]`) *(or `SecondStriker` `[1]` if moved to ST)* and let one striker drop deep (`DeepLyingForward` `[2]`).

### 13. Testing Recommendations
- Compare `3-4-1-2` vs `3-4-2-1` over 20 matches on `Big Chances Created`, `xG from Counter-Attacks`, and `Crosses Conceded`.
