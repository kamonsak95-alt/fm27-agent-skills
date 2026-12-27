---
name: fm27-in-match-adjuster
description: >-
  Use when making live in-match tactical adjustments in Football Manager 27 (FM27):
  60'+ fatigue/stamina management, red-card reshapes, protecting a 1-0 lead, chasing
  a goal against a low block, or countering live opposition shifts.
---

# FM27 In-Match Adjuster (Micro Skill)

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

Record score, minute, dismissals, load, shot map, and both shapes. When leading, check outlet and cover before slowing play. Against a low block inspect shot quality and receiving lanes. After a red card restore a central screen. For a leaking flank test a single covering assignment.

Review width, half-space, stopper cover, press cover, 1–2 outlets and rest defence (3+1, 3+2 or 2+3). Give one change, observable success criterion and reversal condition. For substitutions check the in-game medical recommendation and actual fatigue.

## Reference
- `references/tactics\opposition-counterplay-and-set-pieces.md`
- `references/match-engine\fm27-match-engine-architecture.md`
- `references/game-mechanics\media-team-talks-morale.md`
- `references/game-mechanics\medical-injuries-sports-science.md`
