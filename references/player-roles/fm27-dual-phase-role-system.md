# FM27 Dual-Phase Player Role System & Compatibility Matrix

- **Topic**: In-Possession (IP) and Out-of-Possession (OOP) roles, removal of legacy Duties, and role compatibility rules
- **Game Version**: FM27 `27.2.1`
- **Confidence Level**: `VERIFIED` (enum counts/names from `FM.UI.dll` in Round 2) / `STRONGLY SUPPORTED` (compatibility rules)
- **Full Verbatim Catalog**: See [fm27-ip-role-catalog.md](file:///player-roles/fm27-ip-role-catalog.md) for all 50 `InPossessionRole` + 39 `OutOfPossessionRole` enums, Key/Preferable attributes, and `TacticTeamInstructions` / `TacticalTweak` enums.
- **Last Verification Date**: `2026-12-25`

---

## 1. Architectural Shift: No Legacy Duties (`VERIFIED`)

FM27 uses a **dual-phase tactical architecture**:
- Legacy static `Defend / Support / Attack` duties are **removed**.
- Every starting XI slot has an independent **In-Possession (IP) Role** (**40 active IP roles** in `simatch.fmf/generated_tactical_complexity_constants.jsb`; `FM.UI.InPossessionRole` defines **50** non-duty enum identifiers including 10 legacy/unmapped roles, `+ NoRole + 6 *Duty` tokens) and **Out-of-Possession (OOP) Role** (**28 specialized named roles + 11 base positional slots = 39** in `FM.UI.OutOfPossessionRole` + `OPNoRole` + 6 `OP*Duty` tokens).
- Role dropdowns filter dynamically based on the player's OOP block placement.

---

## 2. Verified Out-of-Possession (OOP) Role Catalog

| Stratum | Named OOP Roles | Primary Defensive Behavior |
| :--- | :--- | :--- |
| **GK** | `Sweeper Keeper`, `Line-Holding Goalkeeper` | Sweeps behind high line vs protects 6-yard box in mid/low blocks. |
| **CB** | `Stopping Centre-Back`, `Covering Centre-Back`, `Stopping Wide Centre-Back`, `Covering Wide Centre-Back` | Steps up to engage receivers vs drops to cover space in behind. |
| **FB / WB** | `Pressing Full-Back`, `Holding Full-Back`, `Pressing Wing-Back`, `Holding Wing-Back` | Jumps out to press opposing wide players vs holds back-line alignment. |
| **DM** | `Pressing Defensive Midfielder`, `Dropping Defensive Midfielder`, `Screening Defensive Midfielder`, `Wide Covering Defensive Midfielder` | Hunts ball carrier / drops into back line / screens central lanes / shuffles wide to cover advancing FBs. |
| **CM** | `Pressing Central Midfielder`, `Screening Central Midfielder`, `Wide Covering Central Midfielder` | Steps into high/mid press / holds central zone / shifts to protect half-space & flank. |
| **WM / W** | `Tracking Wide Midfielder`, `Wide Outlet Wide Midfielder`, `Tracking Winger`, `Wide Outlet Winger`, `Inside Outlet Winger` | Tracks opposing FB all the way back vs stays higher as a wide or inside counter-attacking outlet. |
| **AM** | `Tracking Attacking Midfielder`, `Central Outlet Attacking Midfielder`, `Splitting Outlet Attacking Midfielder` | Drops into midfield block vs stays high centrally or splits channels on transition. |
| **ST** | `Tracking Centre Forward`, `Central Outlet Centre Forward`, `Splitting Outlet Centre Forward` | Drops to press/screen DM vs stays central on CBs vs drifts into channels to threaten counters. |

---

## 3. Core In-Possession (IP) Archetypes

| Stratum | Key IP Archetypes | Structural Function |
| :--- | :--- | :--- |
| **GK** | Ball-playing / Sweeper build-up vs safe distributor | Creates +1 against first line of press (note: 27.2.0 reduced risky box passes). |
| **CB** | `BallPlayingCentreBack` (`BCB`), `CentreBack`, `WideCentreBack`, `AdvancedCentreBack`, `OverlappingCentreBack` | Vertical line-breaking passes, diagonal switches, stepping into midfield pivot, or overlapping flank. |
| **FB / WB** | `InsideWingBack` (`IWB`), `PlaymakingWingBack` (`PWB`), `AdvancedWingBack` (`AWB`), `InsideFullBack` (`IFB`) | Inverts into central pivot (3-2 / 2-3 build-up), holds width high, or forms back-3 rest defence. |
| **DM / CM** | `DeepLyingPlaymaker`, `HalfBack`, `MidfieldPlaymaker` (`MPM`), `BoxToBoxPlaymaker` (`BBP`), `ChannelMidfielder` (`CHM`), `WideCentralMidfielder` (`WCM`) | Dictates tempo, secures rest defence (27.2.0: DMs venture less far forward), or crashes half-spaces/box. |
| **W / AM** | `Winger`, `InsideForward`, `InsideWinger` (`IW`), `WideForward` (`WFD`), `PlaymakingWinger` (`PW`), `AdvancedPlaymaker`, `FreeRole` (`FR`) | Pins opposition FB wide vs attacks half-space/far post (boosted in 27.2.0; note FM24 `"Shadow Striker"` / `"Inverted Winger"` have 0 hits in `english.ltc`). |
| **ST** | `ChannelForward` (`CHF`), `DeepLyingForward`, `FalseNine`, `SecondStriker`, `Poacher`, `TargetForward` | Stretches CB–FB channels, drops to link midfield, attacks box space, or pins CBs aerially. |

---

## 4. Role Compatibility Rules (System-Level Engineering)

Never pick roles in isolation. Check these **5 mandatory compatibility invariants** on every tactic:

1. **Width + Half-Space Pairing (Per Flank)**:
   - If the wide forward cuts inside (Inside Forward / Half-Space Creator), the same-side FB/WB must provide width (Overlapping WB), OR a CM must drift wide.
   - If the FB/WB inverts (`InsideWingBack`, `IWB`), the same-side winger MUST hold touchline width — otherwise both occupy the same half-space and kill flank progression.
2. **Stopper–Cover Balance (OOP)**:
   - Pair a `Stopping Centre-Back` with a `Covering Centre-Back` (or `Dropping DM`). Two stoppers stepping out simultaneously leave an empty central corridor.
3. **Pressing–Covering Balance (OOP Flanks)**:
   - Pair a `Pressing Full-Back` / `Pressing Wing-Back` with a `Wide Covering DM/CM` or `Covering Wide CB` on the same side.
4. **Outlet vs Tracking Budget (OOP)**:
   - Maximum 1–2 `Outlet` roles (players who do not track back) in a balanced/high-block system. Assigning 3+ `Outlet` roles creates a 7v10 defensive overload against your block.
5. **Rest Defence Minimum (IP -> Defensive Transition)**:
   - Always keep at least **3+1** (3 back-line + 1 DM) or **2+2** / **3+2** players behind the ball during sustained attacks.
