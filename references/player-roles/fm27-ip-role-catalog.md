# FM27 Complete Role, Instruction & Tweak Catalog (`27.2.1`)

- **Topic**: Verbatim enum catalog of FM27 `InPossessionRole`, `OutOfPossessionRole`, legacy `RoleID`, `TacticMentalities`, `TacticalStyles`, `TacticTeamInstructions`, `TacticTeamInstructionOptions`, and `TacticalTweak`, plus IP↔OOP synergy pairings and Key/Preferable attributes for newly named FM27 IP roles.
- **Game Version**: FM27 `27.2.1+2536568` (Unity `6000.3.18f1-custom2`)
- **Primary Source**: `<FM27_INSTALL_DIR>\BepInEx\interop\FM.UI.dll` (`LOC-01`, read-only ECMA-335 metadata extraction)
- **Confidence Level**: `VERIFIED` (enum identifiers & counts from `FM.UI.dll`) / `STRONGLY SUPPORTED` (attribute profiles & synergy pairings from community sources)
- **Last Verification Date**: `2026-12-25`

> [!NOTE]
> **Count reconciliation (`GAP-07` & `GAP-12` resolved):** Community guides cite "~40 In-Possession roles" and "28 core / 39 total Out-of-Possession roles." Both are now **fully reconciled** against FM27 `27.2.1` primary files:
> - `FM.UI.dll` defines **50** non-duty `InPossessionRole` enums (`+ NoRole + 6 *Duty` tokens), **BUT** `simatch.fmf` (`generated_tactical_complexity_constants.jsb`) defines exactly **40 active IP roles** (`+ NO_ROLE`). The 10 extra `FM.UI.InPossessionRole` enums (`NoNonsenseFullBack`, `BallWinningMidfielder`, `Anchor`, `Enganche`, `Regista`, `Mezzala`, `SegundoVolante`, `DefensiveWinger`, `WideTargetForward`, `CompleteForward`) are absent from the complexity table and their 3-letter codes (`BWM`, `RGA`, `MEZ`, `VOL`, `NFB`, `CF`, `DW`) appear only in legacy earlier offsets (`1.7M–6.9M`) of `languages.fmf/english.ltc`, NOT the active FM27 role-code block (`18.9M`).
> - `FM.UI.OutOfPossessionRole` defines **39** roles (**28 specialized + 11 base**, `+ OPNoRole + 6 OP*Duty`), matching `oop_attributes_scoring.jsb` (**39** `RolePosition` bitmasks) and `generated_tactical_complexity_constants.jsb` (`41` keys = `NO_ROLE` + 39 OOP roles + SI typo key `PRESSING_WNG_BACK`).
> - Six FM24 labels have **0 hits** in `languages.fmf/english.ltc`: `Raumdeuter`, `Carrilero`, `Shadow Striker`, `Advanced Forward`, `Pressing Forward`, `Inverted Winger`.
> - Legacy `RoleID` (46 entries) remains in `FM.UI.dll` for internal/DB compatibility.

---

## 1. Active FM27 `InPossessionRole` Catalog (40 Active + 10 Legacy/Unmapped = 50 Enums — `VERIFIED`)

Numbers in brackets `[c=X]` are exact **Player IP Role Tactical Complexity points** from `simatch/constants/generated_tactical_complexity_constants.jsb` (`27.2.1`; `Player` range `0..9`, default `1`).

| Stratum | Active (40) | Exact Active `InPossessionRole` Identifiers (`[c=X]` Complexity) | In `FM.UI.dll` Only — Absent from Complexity Table (10) |
| :--- | :---: | :--- | :--- |
| **GK** | 3 | `Goalkeeper` `[1]`, `BallPlayingGoalkeeper` `[2]`, `NoNonsenseGoalkeeper` `[0]` | — |
| **FB / WB** | 6 | `FullBack` `[0]`, `WingBack` `[0]`, `AdvancedWingBack` `[1]`, `InsideWingBack` `[2]`, `InsideFullBack` `[1]`, `PlaymakingWingBack` `[3]` | `NoNonsenseFullBack` |
| **CB** | 6 | `CentreBack` `[1]`, `AdvancedCentreBack` `[3]`, `BallPlayingCentreBack` `[2]`, `NoNonsenseCentreBack` `[0]`, `WideCentreBack` `[1]`, `OverlappingCentreBack` `[3]` | — |
| **DM / CM** | 8 | `MidfieldPlaymaker` `[2]`, `DefensiveMidfielder` `[0]`, `CentralMidfielder` `[0]`, `DeepLyingPlaymaker` `[1]`, `BoxToBoxMidfielder` `[1]`, `HalfBack` `[2]`, `BoxToBoxPlaymaker` `[3]`, `WideCentralMidfielder` `[1]` | `BallWinningMidfielder`, `Anchor`, `Enganche`, `Regista`, `Mezzala`, `SegundoVolante` |
| **WM / W / AM** | 10 | `WideMidfielder` `[0]`, `Winger` `[0]`, `AttackingMidfielder` `[0]`, `ChannelMidfielder` `[1]`, `AdvancedPlaymaker` `[2]`, `InsideForward` `[2]`, `InsideWinger` `[1]`, `FreeRole` `[3]`, `PlaymakingWinger` `[2]`, `WideForward` `[1]` | `DefensiveWinger`, `WideTargetForward` |
| **ST / CF** | 7 | `DeepLyingForward` `[2]`, `CentreForward` `[0]`, `TargetForward` `[1]`, `Poacher` `[1]`, `ChannelForward` `[1]`, `FalseNine` `[3]`, `SecondStriker` `[1]` | `CompleteForward` |

*Excluded non-role sentinel/modifier values (7)*: `NoRole`, `DefendDuty`, `DefendStopperDuty`, `DefendCoveringDuty`, `SupportDuty`, `AttackDuty`, `FloatDuty`.

### Verified `languages.fmf/english.ltc` Active 3-Letter Codes (`GAP-12` — `VERIFIED`)
- **IP New/Core Block (`@18941930+`)**: `CB`, `IFB` (Inside Full-Back), `IW` (Inside Winger), `CHM` (Channel Midfielder), `BGK` (Ball-Playing GK), `NGK` (No-Nonsense GK), `ACB` (Advanced CB), `BCB` (Ball-Playing CB), `OCB` (Overlapping CB), `WCM` (Wide Central Midfielder), `CHF` (Channel Forward), `FR` (Free Role), `AWB` (Advanced WB), `PW` (Playmaking Winger), `IWB` (Inside WB), `PWB` (Playmaking WB), `WFD` (Wide Forward), `BBP` (Box-To-Box Playmaker), `MPM` (Midfield Playmaker).
- **OOP Block (`@18941670+` + `@19566653`)**: `GK`, `LHK` (Line-Holding Goalkeeper), `CB`, `CCB` (Covering CB), `SCB` (Stopping CB), `CWD` (Covering Wide CB), `SWD` (Stopping Wide CB), `WCB`, `FB`, `HFB`, `PFB`, `WB`, `HWB`, `PWB`, `DM`, `DDM`, `PDM`, `SDM`, `WDM`, `CM`, `PCM`, `SCM`, `WCM`, `TWM` (Tracking WM), `WMF` (Wide Midfielder), `OWM` (Wide Outlet WM), `AM`, `OAM` (Central Outlet AM), `SAM` (Splitting Outlet AM), `TAM` (Tracking AM), `TW` (Tracking Winger), `WOW` (Wide Outlet Winger), `IOW` (Inside Outlet Winger), `CFD` (Centre Forward), `TCF`, `OCF`, `SCF`. *(Note: `english.ltc` renders `OPWideCover*` as `"Wide Covering Defensive Midfielder"` / `"Wide Covering Central Midfielder"`, and `OPLineKeeper` as `"Line-Holding Goalkeeper"` / `"Line Keeper"`.)*

---

## 2. Complete `FM.UI.OutOfPossessionRole` Catalog (28 Specialized + 11 Base — `VERIFIED`)

Numbers in brackets `[c=X]` are exact **Player OOP Role Tactical Complexity points** from `generated_tactical_complexity_constants.jsb` (`SI` ships an extra typo key `PRESSING_WNG_BACK: 2` alongside `PRESSING_WING_BACK: 2`).

| Stratum | Base Slot Enum (11) `[c]` | Specialized OOP Enums (28) `[c]` |
| :--- | :--- | :--- |
| **GK** | `OPGoalkeeper` `[1]` | `OPSweeperKeeper` `[2]`, `OPLineKeeper` `[0]` |
| **CB** | `OPCentreBack` `[0]`, `OPWideCentreBack` `[0]` | `OPStoppingCentreBack` `[1]`, `OPCoveringCentreBack` `[1]`, `OPStoppingWideCentreBack` `[1]`, `OPCoveringWideCentreBack` `[1]` |
| **FB / WB** | `OPFullBack` `[0]`, `OPWingBack` `[0]` | `OPPressingFullBack` `[2]`, `OPHoldingFullBack` `[1]`, `OPPressingWingBack` `[2]`, `OPHoldingWingBack` `[1]` |
| **DM** | `OPDefensiveMidfielder` `[0]` | `OPDroppingDefensiveMidfielder` `[3]`, `OPPressingDefensiveMidfielder` `[2]`, `OPScreeningDefensiveMidfielder` `[1]`, `OPWideCoverDefensiveMidfielder` `[2]` |
| **CM** | `OPCentralMidfielder` `[0]` | `OPPressingCentralMidfielder` `[2]`, `OPScreeningCentralMidfielder` `[1]`, `OPWideCoverCentralMidfielder` `[2]` |
| **AM** | `OPAttackingMidfielder` `[0]` | `OPTrackingAttackingMidfielder` `[1]`, `OPCentralOutletAttackingMidfielder` `[1]`, `OPSplittingOutletAttackingMidfielder` `[2]` |
| **WM** | `OPWideMidfielder` `[0]` | `OPTrackingWideMidfielder` `[1]`, `OPWideOutletWideMidfielder` `[1]` |
| **W** | `OPWinger` `[0]` | `OPTrackingWinger` `[1]`, `OPInsideOutletWinger` `[2]`, `OPWideOutletWinger` `[1]` |
| **CF** | `OPCentreForward` `[0]` | `OPTrackingCentreForward` `[1]`, `OPCentralOutletCentreForward` `[1]`, `OPSplittingOutletCentreForward` `[2]` |

*Excluded non-role sentinel/modifier values (7)*: `OPNoRole`, `OPDefendDuty`, `OPSupportDuty`, `OPAttackDuty`, `OPDefendStopperDuty`, `OPDefendCoveringDuty`, `OPFloatDuty`.

---

## 3. Legacy Compatibility Enum (`RoleID`, 46 entries — `VERIFIED`)

Still compiled in `FM.UI.dll` (likely for DB/import/compatibility): `None`, `GK`, `SK`, `FB`, `WB`, `NFB`, `CWB`, `IWB`, `CD`, `L`, `BPD`, `NCB`, `WCB`, `DM`, `DLP`, `BWM`, `A`, `HB`, `RGA`, `RP`, `SV`, `WM`, `W`, `DW`, `WP`, `IW`, `CM`, `BBM`, `MEZ`, `CAR`, `AP`, `IF`, `T`, `WT`, `RMD`, `AM`, `EG`, `SS`, `DLF`, `AF`, `TF`, `P`, `CF`, `PF`, `F9`, `Count`. Do **not** assume all legacy `RoleID` abbreviations (e.g., `RMD`, `CAR`) map 1:1 to visible FM27 UI dropdown labels without verifying in-game.

---

## 4. Key & Preferable Attributes for Newer FM27 IP Roles (`STRONGLY SUPPORTED`)

Cross-referenced from community guides (`sortitoutsi.net`, `footballmanager.com`, `fmchallenger.com`, `assman.ai`). Exact weighting inside native compiled simulation code (`GameAssembly.dll` / C++ plugin) remains `UNKNOWN` (`GAP-06`).

| IP Role | Key Attributes | Preferable / Secondary | Tactical Function & Ideal OOP Pairing |
| :--- | :--- | :--- | :--- |
| `PlaymakingWingBack` | First Touch, Passing, Tackling, Technique, Composure, Decisions, Positioning, Teamwork, Vision, Acceleration | Crossing, Dribbling, Marking, Anticipation, Concentration, Off the Ball, Work Rate, Agility, Pace, Stamina | Dictates build-up from wide/half-space channels; pair with `OPHoldingWingBack` (safer) or `OPPressingWingBack` + `OPWideCoverDefensiveMidfielder`. |
| `AdvancedCentreBack` | Heading, Marking, Passing, Tackling, Technique, Anticipation, Composure, Decisions, Positioning, Teamwork, Jumping Reach, Strength | Dribbling, First Touch, Aggression, Bravery, Concentration, Vision, Pace, Stamina | Steps from back line into midfield pivot during IP; pair with `OPStoppingCentreBack` only alongside a `OPCoveringCentreBack` partner. |
| `OverlappingCentreBack` | Crossing, Heading, Marking, Tackling, Anticipation, Work Rate, Jumping Reach, Pace, Stamina, Strength | Dribbling, Technique, Aggression, Bravery, Composure, Concentration, Decisions, Off the Ball, Positioning, Acceleration, Agility | Back-3 wide CB surging past WB into final third; pair with `OPCoveringWideCentreBack` or `OPWideCoverDefensiveMidfielder` covering flank. |
| `BoxToBoxPlaymaker` | Passing, First Touch, Tackling, Work Rate, Teamwork, Decisions, Positioning, Vision, Stamina, Pace, Acceleration | Aggression, Determination, Off the Ball, Technique | High-engine creative pivot linking boxes; pair with `OPPressingCentralMidfielder` or `OPScreeningDefensiveMidfielder` (watch stamina decay). |
| `ChannelMidfielder` | Off the Ball, Anticipation, Decisions, Teamwork, Passing, First Touch, Tackling, Stamina, Pace, Acceleration | Finishing, Dribbling, Composure | Attacks CB–FB half-space channels from CM strata; pair with `OPWideCoverCentralMidfielder` or `OPTracking*` flank support. |
| `WideCentralMidfielder` | First Touch, Passing, Tackling, Decisions, Teamwork, Positioning, Work Rate, Stamina, Agility | Crossing, Dribbling, Technique, Anticipation, Composure, Concentration, Off the Ball, Vision | Lateral CM shuttler stabilizing wide build-up; natural pairing with `OPWideCoverCentralMidfielder` to guard attacking WB. |
| `PlaymakingWinger` | Passing, Technique, Vision, First Touch, Dribbling, Flair, Decisions, Off the Ball, Composure, Agility, Acceleration | Crossing, Teamwork | Drifts off touchline to create; pair with overlapping `WingBack` / `AdvancedWingBack` and `OPTrackingWinger`. |
| `WideForward` | Off the Ball, Composure, Anticipation, Acceleration, Pace, Balance, Finishing, Dribbling, First Touch | Technique, Agility | Hybrid wide striker attacking box/far post (boosted in `27.2.0`); pair with `OPWideOutletWinger` or `OPInsideOutletWinger` (max 1–2 outlets). |
| `ChannelForward` | Acceleration, Pace, Off the Ball, Anticipation, Composure | Finishing, First Touch, Dribbling, Stamina | Stretches CB–FB channel vertically; pair with `OPSplittingOutletCentreForward` (counters) or `OPTrackingCentreForward` (high press). |

---

## 5. High-Synergy IP ↔ OOP Pairing Matrix (`STRONGLY SUPPORTED` / `HYPOTHESIS` until multi-match tested)

| Tactical Pattern | IP Slot Pairing | OOP Slot Pairing | Structural Invariant Satisfied |
| :--- | :--- | :--- | :--- |
| **Inverted Flank (Left)** | `InsideWingBack` + `Winger` | `OPHoldingFullBack` + `OPTrackingWinger` | Width + Half-Space (no collision); 3-2 rest defence preserved. |
| **Overlapping Flank (Right)** | `AdvancedWingBack` + `InsideForward` / `WideForward` | `OPPressingFullBack` + `OPWideCoverDefensiveMidfielder` | Width + Half-Space; Pressing–Covering balance on flank. |
| **Back-3 Asymmetric Overlap** | `OverlappingCentreBack` + `InsideWinger` / `ChannelMidfielder` | `OPCoveringWideCentreBack` + `OPScreeningDefensiveMidfielder` | Recovers flank transition while keeping central corridor protected. |
| **Double Pivot Control** | `DeepLyingPlaymaker` + `Anchor` / `BoxToBoxPlaymaker` | `OPPressingDefensiveMidfielder` + `OPScreeningDefensiveMidfielder` | Aggressive ball-winner paired with lane screener. |
| **CB Stopper–Cover Duo** | `BallPlayingCentreBack` + `CentreBack` | `OPStoppingCentreBack` + `OPCoveringCentreBack` | Never two stoppers stepping out simultaneously. |
| **Transition Threat Front 2** | `ChannelForward` + `FalseNine` / `DeepLyingForward` | `OPSplittingOutletCentreForward` + `OPTrackingCentreForward` | Keeps ≤2 OOP Outlets; stretches back line + tracks enemy DM. |

---

## 6. Tactical Complexity Budget & Slot Split Quick Check (`VERIFIED` — `27.2.1`)

- **Complexity Blend**: `Team` **`60%`** (`0..49`) · `Player` **`30%`** (`0..9`) · `Opposition` **`10%`** (`MAX_COMPLEXITY_PER_PLAYER = 4`).
- **Highest-Cost (`3`-pt) Items**:
  - **IP Roles**: `AdvancedCentreBack`, `BoxToBoxPlaymaker`, `FalseNine`, `FreeRole`, `OverlappingCentreBack`, `PlaymakingWingBack`.
  - **OOP Role**: `OPDroppingDefensiveMidfielder`.
  - **Team Instructions**: `COUNTER_PRESS`, `BE_MORE_DISCIPLINED`, `MUCH_HIGHER` D-Line, `DOWN_THE_MIDDLE`, `PLAY_THROUGH_THE_PRESS`, `MUCH_SHORTER` Passing, `MUCH_HIGHER` Pressing.
  - **Player Instructions**: `SPECIFIC_PLAYER` Marking, `TAKE_MORE` Risks.
- **Tactics Slot Split**: `1` tactic = **`100%`** · `2` tactics = **`80% / 20%`** · `3` tactics = **`80% / 10% / 10%`**. Load **1 primary tactic** during tactical rebuilds and repeat all `8` TU sessions every `≤6` days (max recency score `12`).

---

## 7. Verified Tactical System Enums (`FM.UI.dll` — `VERIFIED`)

### `FM.UI.TacticMentalities` (7 active)
`VeryDefensive`, `Defensive`, `Cautious`, `Balanced`, `Positive`, `Attacking`, `VeryAttacking` *(plus `None`)*.

### `FM.UI.TacticalStyles` (11 active)
`ControlPossession`, `Gegenpress`, `TikiTaka`, `VerticalTikiTaka`, `WingPlay`, `RouteOne`, `FluidCounterAttack`, `DirectCounterAttack`, `Catenaccio`, `ParkTheBus`, `BlankSlate` *(plus `Invalid`, `Max`)*.

### `FM.UI.TacticSection` (4)
`Tactics`, `SetPieces`, `Penalties`, `OppositionInstructions`.

### `FM.UI.TacticTeamInstructions` (34 active + `Invalid`)
- **Structure & Style**: `Formation`, `TacticalStyle`, `Mentality`, `TeamWidth`, `CreativeFreedom`, `PlayForSetPieces`, `TimeWasting`, `GoalkeeperUpForAttackingSetPieces`
- **Build-Up & GK**: `BuildUpStrategy` (`PlayThroughPress`/`BypassPress`), `GoalKicks` (`Short`/`Long`), `GoalkeeperDistributionSpeed` (`Slow`/`Quick`), `GoalkeeperDistributionTarget` (`Centrebacks`/`Fullbacks`/`Flanks`/`Playmaker`/`Targetman`/`ClearOppositionDefence`)
- **Progression & Passing**: `PassingDirectness`, `PassingVerticality`, `Tempo`, `PassReception` (`IntoSpace`/`IntoFeet`), `ProgressThrough` (`LeftFlank`/`RightFlank`/`Middle`/`BothFlanks`), `Dribbling` (`RunAtDefence`/`DribbleLess`), `SupportingRuns`, `SupportingRunsSecondary`, `SupportingRunsCombined` *(includes asymmetric `UnderlapLeftOverlapRight` & `UnderlapRightOverlapLeft`!)*
- **Final Third**: `Patience` (`WorkBallIntoBox`/`HitEarlyCrosses`), `CrossingStyle` (`LowCrosses`/`FloatCrosses`/`WhippedCrosses`), `ShotsFromDistance` (`ShootOnSight`/`StayPatient`), `AttackingTransition` (`Counter`/`HoldShape`)
- **Out of Possession**: `LineOfEngagement` (`High`/`Mid`/`Low`), `DefensiveLine` (`MuchHigher`/`Higher`/`Standard`/`Deeper`/`MuchDeeper`), `DefensiveLineBehaviour` (`HoldLine`/`DropOff`), `PressingTrigger` (`MuchLower`..`MuchHigher`), `DefensiveTransition` (`Counterpress`/`Regroup`), `Tackling` (`GetStuckIn`/`StayOnFeet`), `PreventShortGKDistribution`, `PressingTrap` (`In`/`Out`), `CrossEngagement` (`CrossStop`/`CrossInvite`)

*(Total `FM.UI.TacticTeamInstructionOptions` values = **113**.)*

### `FM.UI.TacticalTweak` (21 dugout/in-match tweaks + `Invalid`)
`TakeABreather`, `PlayOutTheBack`, `ThrowTheKitchenSink`, `LockItDown`, `GkUpForSetPieces`, `GoLong`, `PlayWithMoreUrgency`, `PlayWithMorePatience`, `GetPhysical`, `ExploitTheWidth`, `GoNarrower`, `Disrupt`, `PressLessAggressively`, `PressAggressively`, `KeepItSimple`, `MakeSomethingHappen`, `ExpressYourself`, `StickToThePlan`, `EngageYourOpponent`, `EaseOff`, `SwapWings`.
*(Axes: `Team`, `Individual`. Categories: `Goalkeeper`, `Defender`, `Midfielder`, `Forward`, `Outfield`, `All`.)*
