# FM27 Player Development, Training Schedules, Mentoring & Youth

- **Topic**: CA/PA progression mechanics, FM27 training overhaul (Tactical Effectiveness linkage), individual training, mentoring, and youth intake optimization
- **Game Version**: FM27 `27.2.x`
- **Confidence Level**: `STRONGLY SUPPORTED`
- **Last Verification Date**: `2026-12-25`

---

## 1. Current Ability (CA) & Potential Ability (PA)

- **Scale**: 1–200 (hidden unless using an in-game editor; inferred via scout/coach star ratings relative to your squad).
- **The High-PA Trap**: A 180 PA teenager will stagnate if left in reserves with poor facilities or zero competitive minutes after age 18.
- **Hidden Growth Drivers**: `Professionalism` (highest impact on training effort), `Ambition`, and `Determination`.

---

## 2. Age-Based Development Curve (The 18-Year-Old Rule)

| Age Bracket | Primary Growth Driver | Practical Action |
| :--- | :--- | :--- |
| **15–17** | Intensive training + top facilities + youth matches + occasional sub cameos | Keep at club if Youth/Training Facilities & Coaches are strong; avoid overloading senior match minutes. |
| **18–21** | **Competitive senior match minutes** (at appropriate league reputation) | Play 20+ senior matches/year OR loan to a club with Good+ facilities and guaranteed Regular Starter playing time. |
| **22–25** | Consistent first-team football + targeted role refinement | Peak physical/technical maturation; fine-tune weak individual attributes. |
| **26+** | Mental attributes continue slight growth; physicals plateau then decline (30+) | Prioritize `Natural Fitness` and rotation to slow physical decay. |

---

## 3. FM27 Training Schedules & Tactical Effectiveness Linkage (`VERIFIED` — `LOC-09`, `27.2.1`)

- FM27 ties senior training directly to **Tactical Effectiveness** (`Tactical Understanding` **`50%`**, `Player Buy-In` **`25%`**, `Next Match Information` **`15%`**, `Player Ability` **`10%`** — full weights in [tactical-effectiveness-cohesion-morale.md](file:///game-mechanics/tactical-effectiveness-cohesion-morale.md)).
- **Tactics Slot Split (`generated_training_contribution_constants.jsb`)**: `1` loaded tactic = **`100%`** training contribution, `2` tactics = **`80%` / `20%`**, `3` tactics = **`80%` / `10%` / `10%`**. Load **1 primary tactic** during pre-season rebuilds until Understanding clears `66–80`.
- **Verified `training.fmf` Catalog (`59` sessions across `6` categories)**:

| Category | `max_sessions_per_week` | Count | Sessions |
| :--- | :---: | :---: | :--- |
| `Tactical Understanding` | `16` *(ignores category limits)* | `8` | `Passing Style`, `Build Up`, `Chance Creation`, `In Possession Shape`, `Line of Engagement`, `Pressing Intensity`, `Pressing Trap`, `Out Of Possession Shape` (`max=8` each) |
| `Match Preparation` | `9` | `9` | `Press Avoidance`, `Ball Progression`, `Final Third`, `Defensive Block`, `Defensive Positioning`, `Defensive Engagement`, `Corners`, `Free Kicks`, `Penalties` (`max=1` each) |
| `Footballing Development` | `21` | `29` | `Individual Development`, `Attacking/Defensive/Possession Ball Work`, `Attacking/Defending` (4 each), `Theory` (2), `Technical` (5), `Transition` (3), `GK` (5), `Set Pieces` (2) (`max=7` each) |
| `Physical & Recovery` | `21` | `9` | `Rest`, `Recovery`, `Light Conditioning`, `Conditioning`, `Heavy Conditioning`, `(IM)` variants (3), `Not Available` |
| `Extra-Curricular` | `2` | `3` | `Team Bonding` (`max=2`), `Community Outreach` (`max=2`), `Travel` (`max=21`) |
| `Match` | `7` | `1` | `Match` (`max=7`) |

- **Verified Stock Schedule Templates (`99` Full + `56` FMC in `training_schedule_templates*.jsb`)**:
  Each week stores `days[0..6]` with `session1`, `session2`, and `extra` slots across `0`, `1`, `2`, or `3` match weeks:

| Stock Template (`Club Pro Senior`) | Matches | `TU` Slots | `Rest/Rec` Slots | Structure Highlights |
| :--- | :---: | :---: | :---: | :--- |
| `Pre-Season - Early` | `0` | **`8`** | `3` | `3× Heavy Conditioning` + `Conditioning` + `Light Conditioning` + all `8` TU sessions + `3× Ball Work` + `2× Individual Dev`. |
| `Pre-Season - Mid` | `1` | **`8`** | `5` | Drops 2 `Heavy Conditioning` slots for `Match` + `Recovery`/`Rest`; retains all `8` TU sessions (`≤6d` recency = max score `12`). |
| `Pre-Season - Late` | `1` | **`8`** | `6` | Single `Light Conditioning` + `Conditioning`, all `8` TU sessions, `3× Ball Work`, `Match`. |
| `Tactical Focus - Balanced` | `1` | **`8`** | `6` | All `8` TU sessions (D1–D4) + `1× Light Conditioning` + `2× Individual Dev` + full D5 `Match Preparation` + `Match`/`Recovery`. |
| `Tactical Focus - Balanced` | `0` | **`16`** | `3` | Every one of the `8` TU sessions scheduled **twice** across D1–D6 + `1× Light Conditioning` + `1× Individual Dev`. |
| `Tactical And Match Focus Mix` | `1` | `0` *(macro)* | `6` | Uses dynamic macro slots: D1 `3× Tactical Understanding IP`, D2 `3× Tactical Understanding OOP`, D4–D5 `6× Match Preparation`. |
| `Development Focus - Balanced` | `1` | `0` | `6` | `2× Conditioning`, `2× Attacking/Defensive/Possession Ball Work`, `3× Individual Dev`, D5 `Match Preparation`. |
| `Fixture Congestion` | `3` | `0` | **`12`** | Pure `Match` + `Recovery/Rest` + `2×` full `Match Preparation` days (zero conditioning or TU overload). |
| `Full Week of Rest` | `0` | `0` | `21` | `21× Rest`. |

- **Recency Hygiene**: Keep `≤6` days between repeating a `Tactical Understanding` pillar for max recency score (`12`); `≤13d = 9`, `≤20d = 7`, `≤41d = 6`.
- **Individual Training**:
  - Assign **Position/Role** matching both IP and OOP tactical needs.
  - Use **Additional Focus** surgically (e.g., `Quickness` for Pace/Acceleration, `Endurance` for Stamina/Work Rate, `Final Third` / `Shooting`) while monitoring workload fatigue.
- **Verified Engine Constants (`constants.fmf/constants/generated_training_constants.jsb`, `VERIFIED`)**:
  - **Tactical Effectiveness Thresholds**: `THRESHOLD_MODERATE_TACTICAL_EFFECTIVENESS = 66`, `THRESHOLD_HIGH_TACTICAL_EFFECTIVENESS = 80`.
  - **Tactical Effectiveness Trend**: `MAX_DAYS_KEPT = 363`, `TREND_MATCHES_TO_AVERAGE = 3`, `TREND_MIN_CHANGE = 10`.
  - **Match Position Training Cutoff**: `MAX_DAYS_WITHOUT_MATCH_FOR_MATCH_POSITION_TRAINING = 28` (going >28 days without a match in that position halts match-based positional familiarity gain).
  - **Schedule & Match Prep**: `MAX_DAYS_TO_CONSIDER = 14`, `MAX_SESSION_TYPES = 9`, `MIN_SESSIONS_FOR_AI = 3`, `MIN_MATCHES_FOR_CONGESTED_SCHEDULE = 3` (matches/week), `MAX_DAYS_BEFORE_TOURNAMENT_FOR_PRE_TOURNAMENT_CAMP = 14`.
  - **Pre-Season Split**: Early `<33%`, Mid `33%–66%`, Late `>66%`; AI Tactical Style schedule selection chance `33%` (FM & FMC).

---

## 4. Mentoring Groups & Youth Intake

### Mentoring
- Group **1–2 influential veterans** (`Model Citizen`, `Model Professional`, `Perfectionist`, `Resolute`, `Professional`) with **2–3 young prospects** in the same senior training unit.
- Avoid placing low-professionalism / `Casual` / `Temperamental` high-influence veterans into youth mentoring groups (negative personality contagion).

### Youth Intake Optimization
- Upgrade **Youth Facilities**, **Junior Coaching**, and **Youth Recruitment** via board requests.
- Hire a **Head of Youth Development (HoYD)** with elite personality (`Model Citizen` / `Perfectionist` / `Professional`) and a **Preferred Formation / Tactical Style** matching your club's IP/OOP blueprint.
- Evaluate Intake Day signings on **Personality + Determination + Physical baseline**, not just current star rating.
