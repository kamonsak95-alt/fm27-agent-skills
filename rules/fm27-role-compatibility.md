---
name: fm27-role-compatibility
description: Enforce system-level evaluation of FM27 dual-phase IP and OOP roles rather than isolated role picks.
---

# Rule: FM27 Role Compatibility

- Evaluate every FM27 tactic across BOTH **In-Possession (IP)** and **Out-of-Possession (OOP)** phases simultaneously.
- Check all 5 system invariants before finalizing any XI:
  1. **Flank pairing**: Inverted WB requires a touchline winger; Inside Forward requires an overlapping WB or drifting CM.
  2. **Stopper–Cover balance**: Never pair two `Stopping` CBs without central cover.
  3. **Pressing–Covering balance**: Pair `Pressing` FBs/WBs with `Wide Covering` DMs/CMs or `Covering Wide` CBs.
  4. **Outlet budget**: Cap non-tracking `Outlet` OOP roles at 1–2 players.
  5. **Rest defence**: Maintain at least `3+1`, `3+2`, or `2+3` players behind the ball in sustained attacks.
