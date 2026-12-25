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

### Attacking Corners (FM27 Far-Post Blend / Short Corner Meta)
- **Why Not Pure Near-Post Spam (`STRONGLY SUPPORTED` + `VERIFIED`)**: FM27 defensive AI aggressively stacks bodies & zonal markers at the Near Post, and `27_1_0_47` penalizes crowded headers (`2.21×` occlusion, `3.72×` goal visibility).
- **Primary Routine (Near-Post Decoy → Far-Post Aerial Threat)**:
  - **Delivery**: In-swinging to **Far Post** (or mixed near/far) OR **Short Corner** to reset angle into an uncongested box.
  - **Attack Far Post**: #1 `Jumping Reach` + `Heading` *Aerial Threat* attacking open space behind the pack.
  - **Near-Post Decoy + Challenge GK**: #2 physical/aerial player occupying near-post markers & screening the goalkeeper.
  - **Edge of Area**: High `Long Shots` / `First Touch` + `Anticipation` *Creator* for second balls.
  - **Stay Back (Mandatory Rest Defence)**: **2–3 fastest defenders** (`Pace`/`Acceleration`).
- **Dynamic Role Category Check**: FM27 auto-re-ranks *Aerial Threat* / *Box Threat* / *Recovery Defender* / *Creators* after substitutions — always verify designated takers weren't auto-swapped to weak kickers.
- **Long Throw-Ins**: With `Long Flat Throw` trait + high `Long Throws`/`Strength`, treat attacking-third throw-ins like short corners (crowd 6-yard box, keep 2 fast defenders back).
- **Training & Pack Import (`STRONGLY SUPPORTED`)**: Routine geometry matters far more than heavy weekly set-piece training (1 session/cycle suffices for familiarity); custom set-piece packs drop into `Documents\Sports Interactive\Football Manager 27\set pieces\`.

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
