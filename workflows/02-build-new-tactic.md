# Workflow: Building a New FM27 Tactic

1. **Audit Squad Profile**: Identify top 11–16 players' IP and OOP key attributes (`Pace`, `Acceleration`, `Stamina`, `Work Rate`, plus height-bracket checks in `game-mechanics/attributes-and-physical-meta.md`: Male CB/ST `≥189 cm` / Female `≥175 cm` unlocks `Jumping Reach 16–20` / `15+`; Male GK `≥195 cm` / Female GK `≥184 cm` unlocks `Aerial Reach 16–20`).
2. **Choose Dual-Phase Shapes**: Select compatible **In-Possession (IP)** and **Out-of-Possession (OOP)** formations (e.g., IP `3-2-5` / OOP `5-2-2-1` or `4-2-3-1`). Check stock `simatch/tactics/<style>/` naming patterns as baselines.
3. **Assign IP & OOP Roles**: Apply the 5 Role Compatibility invariants (`player-roles/fm27-dual-phase-role-system.md`) — flank width+half-space, stopper-cover, pressing-covering, max 1–2 OOP outlets, `3+2`/`3+1`/`2+3` rest defence. Pick **only** from the `40` active IP / `39` active OOP roles (`player-roles/fm27-ip-role-catalog.md`).
4. **Run Tactical Complexity Budget Check (`60/30/10` — `VERIFIED`)**:
   - Tally `[c=X]` costs across **Team (`60%`, range `0..49`)**, **Player (`30%`, range `0..9`, IP+OOP+PIs)**, and **Opposition (`10%`)**.
   - Flag stacked `3`-pt Team Instructions (`COUNTER_PRESS`, `BE_MORE_DISCIPLINED`, `MUCH_HIGHER` D-Line, `DOWN_THE_MIDDLE`, `PLAY_THROUGH_THE_PRESS`, `MUCH_SHORTER` Passing, `MUCH_HIGHER` Pressing), `3`-pt Player Instructions (`SPECIFIC_PLAYER` Marking, `TAKE_MORE` Risks), and `3`-pt roles (`ACB`, `BBP`, `FalseNine`, `FreeRole`, `OCB`, `PWB`, `OPDroppingDM`).
   - Cut non-essential `3`-pt items early so **Tactical Understanding (`50%` of Match Effectiveness)** rises fast toward `66–80`.
5. **Align Tactic Slot Split, Training & Set Pieces**:
   - **Tactics Slot Split (`VERIFIED`)**: `1` loaded tactic = **`100%`** training contribution vs `2` (`80/20`) or `3` (`80/10/10`). Start pre-season rebuilds with **1 primary tactic slot**.
   - Schedule `Club Pro Senior - Tactical Focus - Balanced` (`8` TU sessions in 1-match weeks / `16` in 0-match weeks; keep `≤6d` recency = max score `12`) and switch to `Fixture Congestion` (`12` Rest/Rec, `0` TU) during 3-match weeks.
   - Configure hybrid zonal+man corner defence (`tactics/opposition-counterplay-and-set-pieces.md`).
6. **Validate**: Label as `HYPOTHESIS` until tested across ≥20 controlled matches (`experiments/tactical-testing-framework.md`, `testing/tactical-testing-framework.md`).
