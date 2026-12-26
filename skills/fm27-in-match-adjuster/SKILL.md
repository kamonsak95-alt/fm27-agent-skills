---
name: fm27-in-match-adjuster
description: >-
  Use when making live in-match tactical adjustments in Football Manager 27 (FM27):
  60'+ fatigue/stamina management, red-card reshapes, protecting a 1-0 lead, chasing
  a goal against a low block, or countering live opposition shifts.
---

# FM27 In-Match Adjuster (Micro Skill)

## Round 9 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[LOC-13 / LOC-14](../../references/game-mechanics/round-09-evidence.md) · VERIFIED for the cited observations only. Separate team and player tweaks using the visible selection. If a goal intervenes, record pending, cancelled or confirmed before measuring the effect. The prompt at 22059656 does not establish automatic application.

## Round 8 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[LOC-10](../../references/game-mechanics/round-08-evidence.md) · VERIFIED source observations only. Record player and position Opposition Instructions (OI) before and after a flank swap. Overlap precedence is UNKNOWN. Test urgency separately at matched minute and score with mentality fixed. The prompt alone cannot establish button effects.

Untested tactics are HYPOTHESIS. Change one variable over at least 20 matches per arm. Report squad CA tier, Tactical Effectiveness, xGD/90, xG/Shot, shots faced inside the box and goals conceded in minutes 70–90.

## Purpose
Deliver fast, single-variable live matchday adjustments for FM27 (`27.2.1`) without breaking **Tactical Understanding** or rest defence.

## Playbook by Live Match Situation

| Situation | Immediate Surgical Adjustment | Why (FM27 `27.2.1` Grounding) |
| :--- | :--- | :--- |
| **Minute 60–70' Fatigue / Late Fade** | Sub lowest-`Stamina` pressing roles (`Pressing WB/FB`, `Channel Forward`, `Pressing DM/CM`) first; drop `Trigger Press` one notch or switch `Counter-Press` → `Regroup`. | Unmanaged fatigue decays explosive attributes ~10% post-60'; fresh high-`Pace` subs shred tired backlines (`STRONGLY SUPPORTED`). |
| **Protecting a 1–0 Lead (75'+)** | Shift Mentality down (`Positive` → `Balanced`/`Cautious`); raise **Time Wasting** (`Frequent`/`Maximum`); drop **Tempo** to Lower + **Shorter Passing**; set FBs/DMs to `Hold Position` / `Dribble Less` (`Holding Full-Back/Wing-Back` OOP); swap `Counter-Press` → `Regroup`; keep 1 rapid `Splitting Outlet` ST to pin 2 CBs. | Prevents late 70–90' transition concessions while burning clock safely (`STRONGLY SUPPORTED`). |
| **Chasing a Goal vs. Low Block** | Check `xG/Shot` first — if `< 0.09` despite tall Momentum Graph (`15+` shots, high corners), drop `Attacking` → `Positive` + `Work Ball Into Box` + `Wider` + low/far-post crosses. If trailing at `70'+`, switch to twin strikers (`3-4-1-2` / `4-2-4`) + `Attacking` + `Counter-Press`; escalate to `Very Attacking` + `Hit Early Crosses` at `80'+`. | FM27 `27_1_0_47` xG model penalizes blocked/crowded shots `2–3.7×` harder than FM24, while blocked shots (`30` pts) falsely inflate visual Momentum (`VERIFIED`). |
| **Down to 10 Men (Red Card)** | Sacrifice the AM (or second ST) to preserve back-4 + double pivot (`4-4-1` or `4-2-3-0` OOP); drop lines deeper + `Regroup` + **Lower Tempo & Shorter Passing** to conserve 10-man stamina. | Keeps horizontal compactness and central screening intact without burning out 10 players. |
| **Conceding Counters Down One Flank** | Switch exposed flank's FB to `Holding Full-Back` (OOP) and assign same-side DM/CM to `Wide Covering` (OOP). | Fixes broken Pressing–Covering flank balance without changing formation. |

## Rules
- Change **1–2 levers at a time** — never overhaul the whole formation mid-match (tanks `Tactical Understanding` `50%` match weight). Use FM27's live **Tactical Tweaks** & **Box Attacking Instructions** for quick touchline shifts.
- **Medical Sub Guardrail (`STRONGLY SUPPORTED`)**: Pull pressing players dropping below `70%` condition after 60'; ramp major-injury returnees via `15–30'` sub cameos over 2–3 weeks (never 90' at 75% sharpness).
- **Context-Matched Team Talks (`STRONGLY SUPPORTED`)**: Heavy favorites → assertive ("Expect a win"); underdogs → "No pressure" / "Express yourselves"; half-time trailing despite strong xG → calm/focused or individual targets (never thrash the whole XI).
- Never use FM24 legacy duties (`Support`/`Attack`/`Defend`).

## Output Format
1. **Live Symptom** (1 line)
2. **Exact In-Match Changes** (IP/OOP role or TI — max 3 actions)
3. **Sub Priority** (which position/stamina profile to sub at 60'–75')

## Reference
- `references/tactics\opposition-counterplay-and-set-pieces.md`
- `references/match-engine\fm27-match-engine-architecture.md`
- `references/game-mechanics\media-team-talks-morale.md`
- `references/game-mechanics\medical-injuries-sports-science.md`
