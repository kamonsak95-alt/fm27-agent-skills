---
name: fm27-set-piece-designer
description: >-
  Use when designing, auditing, or fixing Football Manager 27 (FM27) attacking and
  defending set pieces: corners, free kicks, and throw-ins tailored to squad Jumping
  Reach, Heading, and delivery profiles.
---

# FM27 Set Piece Designer (Micro Skill)

## Purpose
Design high-xG attacking set-piece routines and counter-proof defending setups tailored to a squad's actual aerial (`Jumping Reach`, `Heading`, height) and delivery (`Corners`, `Free Kick Taking`, `Crossing`) profiles in FM27 (`27.2.1`).

## Core Verified Grounding
- **Height/Aerial Thresholds (`tables.fmf`, `VERIFIED`)**: Outfield `Jumping Reach` jumps cleanly at **Male `≥189 cm`** (`good=16`, `+2` over `186 cm`) and **Female `≥175 cm`**; GK `Aerial Reach` at **Male `≥195 cm`** / **Female `≥184 cm`**.
- **FM27 `27_1_0_47` Header xG (`VERIFIED`)**: Occlusion (`closest_occluding_player`) and players-between-shot-and-goal (`2.21×`) penalize crowded headers heavily; clear sight of goal (`3.72×`) and central angle reward unobstructed near-post/central runs.
- **Free Kicks (`27_1_0_47`, `VERIFIED`)**: Lower base intercept (`-59.53M`) and `1.74×` stronger distance penalty — prioritize direct shots only from prime central range with high `Free Kick Taking`; otherwise use angled indirect deliveries.

## Standard FM27 Templates

### Attacking Corners (Near-Post Overload)
- **Delivery**: In-swinging to **Near Post** (right-footer on left, left-footer on right).
- **Attack Near Post**: #1 `Jumping Reach` + `Heading` + `Bravery` player.
- **Challenge / Screen GK**: High `Strength` + `Jumping Reach` player (clears line of sight / disrupts GK claim).
- **Attack Far Post + Central**: #2 and #3 aerial threats attacking open space behind the pack.
- **Edge of Area**: High `Long Shots` / `First Touch` + `Anticipation` player for second balls.
- **Stay Back (Mandatory Rest Defence)**: **2–3 fastest defenders** (`Pace`/`Acceleration`) — never leave 1v1 against fast opposition outlets.

### Defending Corners (Hybrid Zonal + Man)
- **Zonal 6-Yard Box (3 players)**: Top 3 `Jumping Reach` + `Positioning` players across near-post, central, and far-post 6-yard zones.
- **Man-Mark (3–4 players)**: Assign directly to opponent's highest aerial threats.
- **Edge of Area (1–2 players)**: Block short-corner and cutback shooters.
- **Stay Forward (1 player)**: Fastest `Outlet` forward — forces opponent to keep 2 defenders back.

## Output Format
1. **Squad Aerial Audit** (Top 3 aerial targets + Taker)
2. **Attacking Routine** (Corner / Free Kick / Throw-In slot assignments)
3. **Defending Routine** (Zonal + Man + Rest-Defence split)

## Reference
- `references/tactics\opposition-counterplay-and-set-pieces.md`
- `references/game-mechanics\attributes-and-physical-meta.md`
