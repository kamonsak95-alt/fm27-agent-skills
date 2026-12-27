---
name: fm27-set-piece-designer
description: >-
  Use when designing, auditing, or fixing Football Manager 27 (FM27) attacking and
  defending set pieces: corners, free kicks, and throw-ins tailored to squad Jumping
  Reach, Heading, and delivery profiles.
---

# FM27 Set Piece Designer (Micro Skill)

## Round 12 · FM27 PC 27.2.1+2536568 · Unity 6000.3.18f1-custom2

Separate delivery target, attacking movement and standing position. Compare near-post and far-post corners under the matched protocol. Label untested effects HYPOTHESIS (R12-L3). [Evidence and limits](../../references/game-mechanics/round-12-evidence.md)

## Round 11 · FM27 PC 27.2.1+2536568 · Unity 6000.3.18f1-custom2

Preview delivery from both sides. Record the staff owner of taker priorities, first eligible taker and next available deputy. Recheck the preview with that deputy before attributing changes to the routine. [VERIFIED source observations](../../references/game-mechanics/round-11-evidence.md#set-piece-designer). Save-specific effects remain UNKNOWN.

## Round 10 · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

## Round 10 · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

Check shooting-range, wide and deep free kicks separately. Staff suggestion timing in R10-L2 is not a cooldown. Count goals per delivery by restart type and compare like zones. [Evidence](../../references/tactics/round-10-experiments.md) · [Local fields](../../references/game-mechanics/round-10-evidence.md)

## Round 9 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[LOC-15 / LOC-16](../../references/game-mechanics/round-09-evidence.md) · VERIFIED for the cited observations only. ClubCorners rid 1001 carries width-100-percent in the inspected match bundle. Its load failed. Verify available throw-in controls in the save and evaluate corner outcomes separately from layout.

## Round 8 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[LOC-10 / LOC-11](../../references/game-mechanics/round-08-evidence.md) · VERIFIED source observations only. Check the throw-in zone and side first. Text rules out individual instructions in the middle third and for attacking throws in the defensive third. Verify controls in the save. Separate wide routines from direct shots. Free Kicks and Corners each have max_sessions_per_week = 1 in training_sessions.jsb. This is a row limit, not evidence of optimal training.

Untested tactics are HYPOTHESIS. Change one variable over at least 20 matches per arm. Report squad CA tier, Tactical Effectiveness, xGD/90, xG/Shot, shots faced inside the box and goals conceded in minutes 70–90.

## Purpose
Design high-xG attacking set-piece routines and counter-proof defending setups tailored to a squad's actual aerial (`Jumping Reach`, `Heading`, height) and delivery (`Corners`, `Free Kick Taking`, `Crossing`) profiles in FM27 (`27.2.1`).

## Core Verified Grounding
- Use actual aerial attributes and availability. Record substitutions and the resulting priority list.
- **Headers (HYPOTHESIS)**: Track crowding and visibility at contact. The native conversion from model coefficients to probabilities is UNKNOWN.
- **Free Kicks (HYPOTHESIS)**: Test central direct shots and angled deliveries separately. Compare outcomes within matched zones.

## Standard FM27 Templates

### Attacking routines (HYPOTHESIS)
- **HYPOTHESIS**: Compare near-post crowding and shot quality against far-post deliveries. No verified match-loop multipliers.
- **Primary Routine (Near-Post Decoy → Far-Post Aerial Threat)**:
  - **Delivery**: In-swinging to **Far Post** (or mixed near/far) OR **Short Corner** to reset angle into an uncongested box.
  - **Attack Far Post**: #1 `Jumping Reach` + `Heading` *Aerial Threat* attacking open space behind the pack.
  - **Near-Post Decoy + Challenge GK**: #2 physical/aerial player occupying near-post markers & screening the goalkeeper.
  - **Edge of Area**: High `Long Shots` / `First Touch` + `Anticipation` *Creator* for second balls.
  - **Stay Back (Mandatory Rest Defence)**: **2–3 fastest defenders** (`Pace`/`Acceleration`).
- **Dynamic Role Category Check**: FM27 auto-re-ranks *Aerial Threat* / *Box Threat* / *Recovery Defender* / *Creators* after substitutions — always verify designated takers weren't auto-swapped to weak kickers.
- **Long Throw-Ins**: With `Long Flat Throw` trait + high `Long Throws`/`Strength`, treat attacking-third throw-ins like short corners (crowd 6-yard box, keep 2 fast defenders back).
- **Training (UNKNOWN)**: Measure routine familiarity in the save. Verify pack format and destination before any import.

### Defending Corners (HYPOTHESIS)
- **Zonal 6-Yard Box (3 players)**: Top 3 `Jumping Reach` + `Positioning` players across near-post, central, and far-post 6-yard zones.
- **Man-Mark (3–4 players)**: Assign directly to opponent's highest aerial threats.
- **Edge of Area (1–2 players)**: Block short-corner and cutback shooters.
- **Stay Forward (1 player)**: Fastest `Outlet` forward — check how many opponents stay back.

## Output Format
1. **Squad Aerial Audit** (Top 3 aerial targets + Taker)
2. **Attacking Routine** (Corner / Free Kick / Throw-In slot assignments)
3. **Defending Routine** (Zonal + Man + Rest-Defence split)

## Reference
- `references/tactics\opposition-counterplay-and-set-pieces.md`
- `references/game-mechanics\attributes-and-physical-meta.md`
