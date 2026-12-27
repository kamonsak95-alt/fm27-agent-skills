---
name: fm27-match-engine-analyst
description: >-
  Use when analyzing Football Manager 27 (FM27) Match Engine behavior, patch changes,
  attribute impact, fatigue decay, match statistics (xG, xGA, xGD/90, shot quality),
  or evaluating controlled tactical experiments.
---

# FM27 Match Engine Analyst

## Round 12 · FM27 PC 27.2.1+2536568 · Unity 6000.3.18f1-custom2

Report xG/Shot, xG per restart, shots per restart and missing xG counts. Use N/A for xG/Shot with zero eligible shots. Treat the free-kick model TOC entries as file evidence only (R12-T1). [Evidence and limits](../../references/game-mechanics/round-12-evidence.md)

## Round 11 · FM27 PC 27.2.1+2536568 · Unity 6000.3.18f1-custom2

Separate xG per shot, non-penalty xG and keeper goals prevented per 90. For pooled shot quality divide total matching xG by total matching attempts. Report zero attempts as undefined and flag unknown penalty inclusion. [VERIFIED source observations](../../references/game-mechanics/round-11-evidence.md#match-engine-analyst). Save-specific effects remain UNKNOWN.

## Round 10 · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

## Round 10 · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

Keep test environment, patch and TTS version separate. Use total minutes for rates and total shots for shot quality. Missing observations are UNKNOWN. Compare equal cohorts, never infer causal effects from leaderboards. [Evidence](../../references/tactics/round-10-experiments.md) · [Local fields](../../references/game-mechanics/round-10-evidence.md)

## Round 9 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[LOC-13](../../references/game-mechanics/round-09-evidence.md) · VERIFIED for the cited observations only. Treat tactic.SelectedPlayerInstruction and tactic.SelectedTeamInstructionOption as UI selections. Record the effective change and on-pitch actions separately. A selected option cannot establish engine precedence.

## Round 8 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[LOC-10](../../references/game-mechanics/round-08-evidence.md) · VERIFIED source observations only. Role suitability text at 17013488 and 17013564 describes fit. Trait precedence over PI or TI is UNKNOWN. Compare matched contexts and record actual actions per opportunity before attributing changes to a trait.

Untested tactics are HYPOTHESIS. Change one variable over at least 20 matches per arm. Report squad CA tier, Tactical Effectiveness, xGD/90, xG/Shot, shots faced inside the box and goals conceded in minutes 70–90.

## Purpose
Diagnose FM27 (`27.2.x`) match performance, separate Match Engine mechanics from sample variance, interpret Data Hub / CSV match metrics, and evaluate controlled tactical experiments with strict evidence discipline.

## When to Activate
- Explaining how FM27 attributes, fatigue, pressing, or patch `27.2.0`/`27.2.1` changes affect on-pitch outcomes.
- Interpreting match stats (possession vs xG, xG/Shot, late-game concessions, set-piece variance).
- Comparing Control vs Variant tactical experiment CSV logs.

## Required Inputs
1. FM27 patch version (baseline: `27.2.1`).
2. Match sample size and metrics (`GF/GA`, `xG/xGA`, `Shots`, `Action Zones`, `70-90' GA`), or CSV logs for `analyze_tactics.py`.
3. Tactical context (block height, pressing intensity, squad condition/stamina).

## Step-by-Step Workflow
1. **Enforce Proprietary Boundary**: Internal SI Match Engine loop formulas live inside native compiled code (`GameAssembly.dll` / native C++ plugin `game_plugin_impl.cpp`) — **not** readable C# (`SI.Match.dll` / `SI.MatchTypes.dll` expose enums/types only). Never invent exact match-loop attribute weights. **Do** cite verified `simatch.fmf` / `tables.fmf` data (`27_1_0_47` xG model w/ 11 shot types & 7 fixed-point regular coeffs, `qme_stat_relevant_attribute_data.jsb` 22 stat mappings, `qme_distribution_data.jsb` `3,307` rows [`poisson 1,956`, `normal 699`, 10-bin `binned 601`, `zero 51`], `oop_attributes_scoring.jsb` 39 OOP bitmasks, `weights.jsb` `v0`/`v1` AI picking weights [`TSF_POSITION_ABILITY_IN_ROLE`: First Team `80/110`, Reserves `70/110`; `TSF_PPMS=25/15`; runtime selector `UNKNOWN`], `player_ratings_data.jsb` `start_value=6700` [`6.70` inferred `÷1000`] / `y=27` `3.27.0`+`0.48.1` / asymmetric `expected_score_data` `1200`/`1100` upside vs `1000` neg / `Goals minus xG times 100 (only if negative) = 4` [native sign/clamping & `role_lookup_data` mapping `UNKNOWN`], `momentum_weightings_data.jsb` 48 rows, `styles.xml` `preferred_roles` = `18` legacy `TPRF_*` IDs `3..47` [NOT `FM.UI.InPossessionRole`], `jumping_reach.jsb` / `aerial_reach.jsb`) plus official patch notes (`VERIFIED`) and community tests (`EXPERIMENTAL` / `STRONGLY SUPPORTED`).
2. **Check Sample Size First**:
   - `<10 matches`: High noise — do not declare a tactic "broken" on 3–5 games; diagnose structural symptoms as `HYPOTHESIS`.
   - `10–19 matches`: Directional `EXPERIMENTAL` signal only.
   - `≥20 matches`: Standard controlled comparison.
3. Treat model coefficients as file observations. The conversion to probabilities is UNKNOWN. Compare shot location, obstruction and shot type. Separate momentum from shot quality.
4. **Analyze Process Metrics & Data Hub**: Evaluate Data Hub visuals in **3–5 match blocks** (`STRONGLY SUPPORTED`): Shot Maps (high shots / low xG = low-block spam; low shots conceded / high xGA = exposed high line / cutbacks) and Passing Networks (zero thick lines to ST = isolated striker; single-flank clustering = predictable build-up). For live telemetry beyond default UI, note community tools like `FMMatchLens`. Run `py tools/tactical-analyzer\analyze_tactics.py --control <ctrl.csv> --variant <var.csv>` when CSVs are available. Compare `xGD/90`, `xG/Shot For`, `xG/Shot Against`, and `Late GA (70-90')`.
5. **Separate Causation from Correlation**: Rule out finishing luck (Goals vs xG), red cards, set-piece spikes, fixture difficulty, and low Tactical Understanding before blaming the tactical shape.

## Quality Checks
- Never fabricate internal formulas or claim causation from sample size alone.
- Distinguish `VERIFIED` patch behavior from `EXPERIMENTAL` community findings.
- Provide concrete next diagnostic metric or single-variable test.

## Common Mistakes
- Treating 60% possession as proof of dominance (check `xG/Shot` for sterile possession).
- Overreacting to 3 narrow losses caused by xG variance.
- Ignoring Stamina / 70-90' fatigue decay in high-pressing FM27 systems.

## Output Format
1. **Patch & Evidence Classification**
2. **Sample Validity & Metric Breakdown** (`xGD/90`, `xG/Shot`, `Late GA`)
3. **Root-Cause Hypotheses** (ranked) + **Next Controlled Test**

## Reference Files
- `references/match-engine\fm27-match-engine-architecture.md`
- `references/game-mechanics\attributes-and-physical-meta.md`
- `references/experiments\tactical-testing-framework.md`
- `tools/tactical-analyzer\analyze_tactics.py`
