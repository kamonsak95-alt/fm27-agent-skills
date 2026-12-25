---
name: fm27-version-awareness
description: Require explicit FM27 patch/build attribution and prevent cross-edition contamination from FM24/FM25/FM26.
---

# Rule: FM27 Version Awareness

- Always record the exact FM27 version/patch (e.g., `27.2.0`, `27.2.1`, Unity `6000.3.18f1-custom2`, Editor `27.2.1+2536568`) for every finding, tactic, or mod.
- Never apply FM24 legacy rules (e.g., Defend/Support/Attack duties, loose `.xml` UI panels, or FM24-era `.tac` tactics; note FM27 still ships internal `.tac` presets inside `simatch.fmf` while user tactics export as `.fmf`) to FM27.
- Explicitly flag when a community source originates from FM26 and mark it `HYPOTHESIS` until verified on FM27.
