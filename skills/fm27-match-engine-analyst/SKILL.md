---
name: fm27-match-engine-analyst
description: >-
  Use when analyzing Football Manager 27 (FM27) Match Engine behavior, patch changes,
  attribute impact, fatigue decay, match statistics (xG, xGA, xGD/90, shot quality),
  or evaluating controlled tactical experiments.
---

# FM27 Match Engine Analyst

## Focus review · FM27 PC 27.2.1+2536568 · Unity 6000.3.18f1-custom2

- **VERIFIED · F3-U1/L3** Keep selected UI bindings, confirmed settings, archived model fields, replay observations and controlled outcomes distinct. The archive contains 11 entries for 27_1_0_47. Regular, obscured regular and open-goal regular have different stored coefficients. **UNKNOWN** runtime model selection, feature transforms, shot classification, probability conversion and OI precedence (GAP-13).
- **HYPOTHESIS** In the shot log record pre-shot obstruction separately from a post-shot block. Log delivery height, cutback or cross direction, and target post independently. For 1v1s note goalkeeper position, angle, distance and pressure. Compare matched shots with the same shot type and context. Use xG per delivery alongside xG/Shot for crosses, including deliveries that produce zero shots and flagging sequences with missing xG.
- **HYPOTHESIS** Treat short-run goals versus xG gaps as a finishing or goalkeeping variance candidate when comparable chance creation and prevention hold up. Recurring low-quality attempts or high-quality chances conceded from the same lane support a structural hypothesis. Audit replay, score state, opponent, penalties, set pieces and dismissals before a one-variable test. Report both hypotheses when both fit. [Earlier published evidence](../../references/game-mechanics/round-12-evidence.md)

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
1. **Match each claim to its evidence**: Cite the observed fields in simatch.fmf or tables.fmf, the build and the verification method. Runtime formulas and internal weights require independent evidence. Use official patch notes for announced changes and label community findings by evidence quality.
2. **Check Sample Size First**:
   - `<10 matches`: High noise — do not declare a tactic "broken" on 3–5 games; diagnose structural symptoms as `HYPOTHESIS`.
   - `10–19 matches`: Directional `EXPERIMENTAL` signal only.
   - `≥20 matches`: Standard controlled comparison.
3. **Check metric coverage**: Pool xG/Shot as the sum of observed xG divided by the number of shots with observed xG. Report eligible attempts, missing xG and penalty scope. Use N/A when there are no eligible observed shots. Pool xGD/90 over matching minutes.
4. **Inspect process and compare cohorts**: Use 3–5 matches to find patterns for testing. Inspect shot maps and passing networks alongside replay. Run the existing tactical-analyzer on compatible CSVs. Compare xGD/90, xG/Shot for and against, box shots faced and GA 70–90. Disclose CA tier, Tactical Effectiveness and sample size.
5. **Test one change**: Match opponent, game state and manpower. Log whether the intervention changed the suspected mechanism and whether the pattern recurs. Use at least 20 matches per arm for standard tactic comparisons.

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
