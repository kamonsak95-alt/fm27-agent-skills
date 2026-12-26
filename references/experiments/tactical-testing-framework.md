# FM27 Controlled Tactical Experimentation Framework (Phase 9)

- **Topic**: Repeatable scientific methodology for testing FM27 tactics, isolating variables, and separating causation from correlation
- **Game Version**: FM27 `27.2.x`
- **Confidence Level**: `VERIFIED` (methodology) / `EXPERIMENTAL` (results require in-game execution)
- **Last Verification Date**: `2026-12-25`

---

## 1. Core Principle: Never Trust Theory Alone

A tactic that looks geometrically sound on the FM27 tactics board is a `HYPOTHESIS` until validated under controlled match-engine execution.

---

## 2. Controlled Experimental Protocol

### Step 1: Lock the Test Harness (Control Variables)
To isolate tactical impact from noise, hold these variables constant across all test variants:
1. **Same FM27 Patch Version** (record exact version, e.g., `27.2.1`).
2. **Same Save Checkpoint / Match Schedule** (use a dedicated clean test save or Versus Mode exported teams via `Documents\...\exported teams\`).
3. **Same Starting XI, Fitness & Morale** (freeze or standardize condition/sharpness and disable transfer churn during test windows).
4. **Equalized Tactical Understanding** (wait until both Control and Variant reach comparable Tactical Effectiveness, or use a pre-warmed save; otherwise low familiarity biases against the new variant).
5. **Single-Variable Mutation**: Change **one** variable per test (e.g., `Counter-Press` vs `Regroup`, OR `Inverted Wing-Back` vs `Holding Full-Back`, OR `3-4-2-1` vs `4-2-3-1`).

### Step 2: Minimum Sample Size
- **Quick Directional Check**: 10 matches (high variance — only flags catastrophic flaws).
- **Standard Comparison**: 20–30 matches (half-season / full league cycle home+away).
- **High-Confidence Benchmark**: 38+ matches (full league season × 2–3 squads: Elite, Mid-Table, Underdog).

### Step 3: Metrics to Record (Beyond Raw Wins/Points)
Raw W/D/L has high finishing variance. Always record underlying process metrics:

| Metric | What It Diagnoses |
| :--- | :--- |
| `Points / Game` & `Goal Difference / Game` | Overall outcome |
| `xG For / 90` & `xG Against / 90` | Underlying chance creation & defensive solidity |
| `xG Differential (xGD / 90)` | Best predictor of repeatable tactical quality |
| `xG per Shot For` & `xG per Shot Against` | Shot quality (flags long-shot spam vs high-percentage box chances) |
| `Possession %` & `Pass Completion %` | Control vs directness |
| `Shots Faced Inside Box / 90` | Rest defence & central box protection |
| `Goals Conceded Mins 70–90` | Stamina decay / pressing sustainability |
| `Set Piece xG For / Against` | Isolates dead-ball noise from open-play performance |

### Step 4: Causation vs. Correlation Checklist
Before claiming Variant B beats Control A:
1. Did `xGD / 90` improve alongside Points, or did the goalkeeper/striker merely overperform xG?
2. Were fixture difficulties identical (home/away split, opposition CA)?
3. Did an injury, red card, or morale spike skew a small sample?
4. Does the improvement replicate across at least two different squad tiers (e.g., Elite + Underdog)?

---

## 3. Automated Companion Tool

Use `tools/tactical-analyzer\analyze_tactics.py` (built in Phase 10) to ingest CSV match logs from Control vs Variant runs and automatically compute `xGD/90`, `xG/Shot`, late-game fade, and statistical confidence deltas.

## Round 10 • 2026-12-26 • FM27 27.2.1+2536568 • Unity 6000.3.18f1-custom2

VERIFIED for synthetic data only. Run python -B test_analyze_tactics.py from the tactical-analyzer directory, then analyze_tactics.py --control A.csv --variant B.csv. Supply one complete match per row. Use gf, ga, xg_for, xg_against, shots_for, shots_against, minutes, ga_70_90 and shots_faced_inside_box. Minutes must be positive. If the column is absent the tool warns and assumes 90 per match. Omit shootouts and use a consistent stoppage-time convention. Missing late or box observations anywhere in an arm leave that metric UNKNOWN. Pool goals and xG by exposure, and xG by total shots for shot quality. Example: +2 xGD over 210 minutes = +0.857 per 90. Zero shots gives undefined xG per shot. Late GA is per match.

Keep patch, CA tier, Tactical Effectiveness, opponent, venue and the single changed instruction in the experiment record. The calculator does not verify matching, duplicate rows, independence or causality. Use at least 20 matches per arm and flag extra time and red cards separately.
