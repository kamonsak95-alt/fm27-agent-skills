---
name: fm27-squad-recruiter
description: >-
  Use when scouting, shortlisting, comparing transfer targets, auditing squad depth,
  or negotiating contracts and wage structures in Football Manager 27 (FM27).
---

# FM27 Squad Recruiter (Micro Skill)

## Purpose
Evaluate FM27 (`27.2.1`) transfer targets, squad depth, and contracts using verified physical/height thresholds, dual-phase IP+OOP role fit, and sustainable wage-tier rules.

## Recruitment & Screening Checklist
1. **Dual-Phase Fit First (`VERIFIED`)**: Never sign on IP stars alone — audit BOTH **In-Possession** and **Out-of-Possession** Key/Preferable attributes. Reject high-IP creators with weak `Stamina`/`Work Rate` if signing for a high-pressing OOP role.
2. **Verified Physical & Height Benchmarks**:
   - **Outfield Speed Meta (`EXPERIMENTAL`)**: Prioritize `Pace` + `Acceleration` on Wingers, Wing-Backs, and `Channel Forwards`; protect with `Stamina` for 60'+ output.
   - **Height Thresholds (`tables.fmf`, `VERIFIED`)**:
     - CB / Target Forward `Jumping Reach`: **Male `≥189 cm`** (`good=16`), **Female `≥175 cm`**.
     - GK `Aerial Reach`: **Male `≥195 cm`** (`good=16`), **Female `≥184 cm`**.
   - **Hidden Traits**: Avoid `Injury Proneness`, low `Consistency`, low `Professionalism`; value `Model Citizen` / `Model Professional` / `Resolute` for development and mentoring.
3. **Age, Wonderkids & Staff Optimization**:
   - `15–17`: Pre-arrange deals for foreign wonderkids at 16–17 so they arrive at 18 without rival hijacking; prioritize facilities + youth training + occasional sub minutes.
   - `18–21`: Must get **20+ competitive senior matches/yr** (first team or loan with Good+ facilities & Regular Starter time); avoid >28 days without a match in trained position (`MAX_DAYS_WITHOUT_MATCH_FOR_MATCH_POSITION_TRAINING = 28`, `VERIFIED`).
   - `25–27`: Peak resale window for non-core starters. **`30+` Aging Squad Leaders**: If a backup veteran (`30+`) clashes with a new tactical shape (e.g., winger in a back-3), never break promises (`25%` Buy-In hit) — sell proactively next window to fund high-`Stamina`/`Pace` wing-backs or core spine upgrades.
   - **Staff Screening (`STRONGLY SUPPORTED`)**: Coaches (`Working with Youngsters` + matching `Model Citizen`/`Determined` personality + keep workloads `Light`/`Average`); Scouts (`JPA`, `JPP`, `Adaptability`); Medical (`Physiotherapy`).
4. **Wage & Contract Hygiene**:
   - Enforce strict tiers (`Star` > `Important` > `Regular` > `Squad` > `Youth`).
   - Reject `Match Highest Earner`, steep `Yearly Wage Rise %` (cap ≤5%), and unnecessary promises (broken promises tank `Player Buy-In` = `25%` of Match Effectiveness).
   - Audit competition registration (`HGC`, `HGN`, Foreign caps, U21 exemptions) BEFORE finalizing bids.

## Output Format
1. **Target Verdict** (`SIGN` / `LOAN` / `PASS`) + Dual-Phase IP/OOP Fit Score
2. **Attribute & Physical Audit** (Strengths, Red Flags, Height/JR/AR check)
3. **Contract & Registration Guardrails** (Max wage tier, playing time, clauses to exclude)

## Reference
- `references/squad-building\fm27-squad-building-dynamics-transfers.md`
- `references/player-development\fm27-player-development-and-training.md`
- `references/game-mechanics\attributes-and-physical-meta.md`
