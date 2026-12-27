---
name: fm27-in-match-adjuster
description: >-
  Use when making live in-match tactical adjustments in Football Manager 27 (FM27):
  60'+ fatigue/stamina management, red-card reshapes, protecting a 1-0 lead, chasing
  a goal against a low block, or countering live opposition shifts.
---

# FM27 In-Match Adjuster (Micro Skill)

## Focus review · FM27 PC 27.2.1+2536568 · Unity 6000.3.18f1-custom2

- **VERIFIED · F3-U1/W1** UI evidence distinguishes player/position OI selection and team/individual tweaks. Record marking, trigger press, tackling and show onto foot separately. Log the displayed TI/PI delta, pending state, confirmation and first stoppage, active state, and cancellation. Run one tweak as a bundle when it changes multiple instructions.
- **UNKNOWN · GAP-13** Player-versus-position precedence, OI inheritance after a swap or substitution, and tweak persistence through goals, dismissals and substitutions. **HYPOTHESIS** Compare no OI, player-only, position-only, and both directions of a conflict in one field. Record both players and slots in both phases, the personalised toggle and OI owner before and after the event. Keep same-slot substitutions and flank swaps separate. Compare confirmed UI values and actions per opportunity. If the UI clears a conflicting value, record that result and mark the two-value trial unavailable.
- **HYPOTHESIS** Capture goals, dismissals and substitutions separately for pending and active tweaks. Keep mentality and other edits fixed in the comparison. Log Team Talk and Shout separately from tactical changes. At half-time record talk wording, tone, target and displayed reaction. Hold the talk fixed in a tactical comparison. Its causal effect on xG is **UNKNOWN**. [Earlier published evidence](../../references/game-mechanics/round-12-evidence.md)

## Round 12 · FM27 PC 27.2.1+2536568 · Unity 6000.3.18f1-custom2

Record pending and active Tactical Tweak states and confirmation time separately from goals, dismissals and substitutions. Post-event persistence is UNKNOWN (R12-L1). [Evidence and limits](../../references/game-mechanics/round-12-evidence.md)

## Round 11 · FM27 PC 27.2.1+2536568 · Unity 6000.3.18f1-custom2

When mentality changes, capture the displayed team Trigger Press setting and any Always/Never opposition overrides separately. For Swap Wings plus Exploit The Width, log two interventions. Attribute neither effect in isolation. [VERIFIED source observations](../../references/game-mechanics/round-11-evidence.md#in-match-adjuster). Save-specific effects remain UNKNOWN.

## Round 10 · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

## Round 10 · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

Track marking, pressing, tackling and foot separately. Distinguish a player marking assignment from OI. Inspect what urgency actually changed and whether it was confirmed after a goal. [Evidence](../../references/tactics/round-10-experiments.md) · [Local fields](../../references/game-mechanics/round-10-evidence.md)

## Round 9 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[LOC-13 / LOC-14](../../references/game-mechanics/round-09-evidence.md) · VERIFIED for the cited observations only. Separate team and player tweaks using the visible selection. If a goal intervenes, record pending, cancelled or confirmed before measuring the effect. The prompt at 22059656 does not establish automatic application.

## Round 8 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[LOC-10](../../references/game-mechanics/round-08-evidence.md) · VERIFIED source observations only. Record player and position Opposition Instructions (OI) before and after a flank swap. Overlap precedence is UNKNOWN. Test urgency separately at matched minute and score with mentality fixed. The prompt alone cannot establish button effects.

Untested tactics are HYPOTHESIS. Change one variable over at least 20 matches per arm. Report squad CA tier, Tactical Effectiveness, xGD/90, xG/Shot, shots faced inside the box and goals conceded in minutes 70–90.

## Match decisions (HYPOTHESIS)

Record score, minute, dismissals, condition, recurring chances and both shapes. Give one adjustment, when it takes effect, a review window, an observable target and a reversal condition.

| Window | Trigger and first action | Review |
| --- | --- | --- |
| Half-time | Repeated entries behind the same full-back: add cover on that flank. | Check entries down that flank over the first 10–15 minutes. Revert if width is lost and the gap persists. |
| 60'+ | Condition drops and recovery runs arrive late: replace the player in the same role, or trial lower pressing if a replacement is unavailable. | Monitor breaks through the first line and counters conceded. |
| Leading 70'+ | Quick turnovers and rising box entries: reduce passing risk at the turnover point while preserving an outlet. | Revert if the team gets pinned back and loses its route out. |
| Trailing 70–85' | Identify whether progression or finishing positions are limiting chances. Change one route forward or one receiving position. | Check box entries, xG/Shot and counter xGA. Revert if exposure increases without better chances. |
| Red card | Restore the central screen. Trial 4-4-1 OOP if the remaining 10 fit the roles and record the resulting IP shape. | Check the next 2–3 opposition build-ups for central entries and outlet access. |

Review width, half-space, stopper cover, press cover, 1–2 outlets and rest defence (3+1, 3+2 or 2+3). Give one change, observable success criterion and reversal condition. For substitutions check the in-game medical recommendation and actual fatigue.

## Reference
- `references/tactics\opposition-counterplay-and-set-pieces.md`
- `references/match-engine\fm27-match-engine-architecture.md`
- `references/game-mechanics\media-team-talks-morale.md`
- `references/game-mechanics\medical-injuries-sports-science.md`
