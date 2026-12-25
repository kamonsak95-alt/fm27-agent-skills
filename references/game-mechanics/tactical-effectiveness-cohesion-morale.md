# FM27 Tactical Effectiveness, Familiarity, Cohesion & Morale

- **Topic**: FM27's headline Tactical Effectiveness system, Tactical Complexity weights, Training Contribution curves, Team Cohesion, and Player Buy-In
- **Game Version**: FM27 `27.2.1+2536568`
- **Primary Sources**: `shared\data\simatch.fmf` (`generated_tactical_effectiveness_constants.jsb`, `generated_tactical_complexity_constants.jsb`, `generated_training_contribution_constants.jsb`), `data\game_simulation\constants.fmf` (`generated_training_constants.jsb`), `data\game_simulation\training.fmf` (`training_sessions.jsb`) — read-only decoded (`LOC-09`)
- **Confidence Level**: **`VERIFIED`** (exact formula weights, thresholds, and complexity points from `27.2.1` game data)
- **Last Verification Date**: `2026-12-25`

---

## 1. Exact Four-Pillar Tactical Effectiveness Weights (`VERIFIED`)

From `simatch/constants/generated_tactical_effectiveness_constants.jsb` (`0..100` scale, `DEFAULT_VALUE = 50`, achievement target `OVERALL_EFFECTIVENESS_FOR_ACHIEVEMENT = 80`):

| Pillar | Exact Match Weight | Sub-Components & Exact Weights | Primary Levers |
| :--- | :---: | :--- | :--- |
| **1. Tactical Understanding** | **`50%`** (`0.50`) | **Tactical Comprehension**: `Match Exposure` `50%` (`-2.0%/week` decay, `10%` cutoff) + `Player Attributes` `25%` (`ref=12`) + `Tactical Complexity` `25%`. Scale: `MATCH_EXPOSURE = 0.6`, `TRAINING_CONTRIBUTION = 0.6`. | Dedicated TU training sessions, match minutes, lower complexity. |
| **2. Player Buy-In** | **`25%`** (`0.25`) | `Managerial Support` **`70%`** + `Teammate & Staff Relationship` **`20%`** (`Relationships` `80%` / `Partnerships` `20%`, max 2 partnerships) + `Manager Tendencies` **`10%`** (`5` games analysis window). | Dressing room morale, promises, leader backing, stable partnerships. |
| **3. Next Match Information** | **`15%`** (`0.15`) | `Quality of Report` **`75%`** + `Opposition Player Knowledge` **`25%`** (modified by scout/analyst `Player Ability Modifier`: `≤8→0.775` .. `20→1.00`). | Stronger scouts/analysts, Next Opposition report assignments. |
| **4. Player Ability** | **`10%`** (`0.10`) | `Raw Ability` (`GOOD ≥66`, `POOR ≤34`) + `Role Suitability` (`GOOD ≥95`, `POOR ≤80`). | Role-to-attribute fit (IP + OOP), sharpness, rotation. |

### Score Rating Bands (`Score Thresholds` — `VERIFIED`)
`0`: Very Poor · `16`: Poor · `34`: Below Average · `41`: Average · `51`: Good · `67`: Very Good · `81`: Excellent · `91`: Outstanding.

### Conversation & Projection Thresholds (`VERIFIED`)
- `WEEKS_TO_LEARN_TACTIC`: **`26`** weeks.
- `Weakness Focus`: `MAX_SESSIONS_MOVED_PER_WEEK = 2`, `MIN_POINTS_BEHIND_OTHER_AREAS = 15`.
- `Projected Training Contribution`: `MAX_WEEKS_FOR_PROJECTION = 16` (club) / `2` (national); `TACTICAL_STYLE_DECREASE = 0.8`, `TACTICAL_STYLE_INCREASE = 1.2`; `AI_NATIONAL_TEAM_SCALE = 0.5`.
- `constants.fmf` (`generated_training_constants.jsb`): `THRESHOLD_HIGH_TACTICAL_EFFECTIVENESS = 80`, `THRESHOLD_MODERATE_TACTICAL_EFFECTIVENESS = 66`, `TREND_MATCHES_TO_AVERAGE = 3`, `TREND_MIN_CHANGE = 10`, `MAX_DAYS_KEPT = 363`, `MIN_MATCHES_FOR_CONGESTED_SCHEDULE = 3`.

---

## 2. Exact Tactical Complexity Weights (`VERIFIED`)

Overall Complexity blend (`generated_tactical_effectiveness_constants.jsb`):
- **`Team` = `60%`** (`0..49`, default `1`) · **`Player` = `30%`** (`0..9`, default `1`) · **`Opposition` = `10%`** (`MAX_COMPLEXITY_PER_PLAYER = 4`, `MAX_PLAYERS_FOR_COMPLEXITY = 11`).

Highest-cost settings (`generated_tactical_complexity_constants.jsb` — full per-role table in [fm27-ip-role-catalog.md](file:///player-roles/fm27-ip-role-catalog.md)):
- **Team Instructions (`3` pts each)**: `COUNTER_PRESS`, `BE_MORE_DISCIPLINED`, `MUCH_HIGHER` Defensive Line, `DOWN_THE_MIDDLE` Focus Play, `PLAY_THROUGH_THE_PRESS`, `MUCH_SHORTER` Passing Style, `MUCH_HIGHER` Pressing Intensity.
- **Team Instructions (`2` pts each)**: `WORK_BALL_INTO_BOX`, `BE_MORE_EXPRESSIVE`, `HIGHER` Defensive Line, `RUN_AT_DEFENCE`, `DOWN_THE_LEFT/RIGHT_FLANK`, `QUICK` GK Distribution, `SPECIFIC_TEAMMATE` GK Target, `HOLD_LINE`, `HIGHER` Line of Engagement, `SHORTER` Passing, `HIGHER`/`MUCH_LOWER` Pressing, `MUCH_HIGHER`/`MUCH_LOWER` Tempo, `COUNTER`, `EXTREME` Waste Time, `MUCH_NARROWER`/`MUCH_WIDER`.
- **Player Instructions (`3` pts)**: `SPECIFIC_PLAYER` Marking, `TAKE_MORE` Risks.
- **Player Instructions (`2` pts)**: `MOVE_INTO_CHANNELS`, `TARGET_MAN` Cross To, `SPECIFIC_POSITION`/`TIGHTER` Marking, `SHORTER` Pass, `GET_FORWARD_OFTEN`, `ROAM_FROM_POSITION`, `HIGHER` Pressing Intensity.
- **IP Roles (`3` pts)**: `ADVANCED_CENTRE_BACK`, `BOX_TO_BOX_PLAYMAKER`, `FALSE_NINE`, `FREE_ROLE`, `OVERLAPPING_CENTRE_BACK`, `PLAYMAKING_WING_BACK`.
- **OOP Roles (`3` pts)**: `DROPPING_DEFENSIVE_MIDFIELDER`.

---

## 3. Exact Training Contribution Curves (`VERIFIED`)

From `simatch/constants/generated_training_contribution_constants.jsb`:
- **Session Weight**: Dedicated = **`1.0`**, Residual = **`0.333333`** (`1/3`).
- **Tactics Slot Split (`Tactics Modifier`)**:
  - 1 tactic: **`100%`**
  - 2 tactics: **`80%` / `20%`**
  - 3 tactics: **`80%` / `10%` / `10%`**
- **Time-at-Team Multiplier** (takes **3 full years** to peak!):
  - `0w = 0.70`, `4w = 0.725`, `8w = 0.75`, `26w = 0.775`, `52w = 0.80`, `78w = 0.85`, `104w = 0.90`, `130w = 0.95`, `156w = 1.00`. *(Fallback when missing: `0.75`.)*
- **Coach Quality & Player Tactical Ability Multiplier** (identical curve; `AVERAGE_COACH_QUALITY = 12`):
  - `≤8 = 0.775`, `10 = 0.80`, `12 = 0.825`, `13 = 0.85`, `14 = 0.875`, `15 = 0.90`, `16 = 0.925`, `17 = 0.95`, `18 = 0.975`, `20 = 1.00`.
- **Recency Decay Bands (`Club` & `Nation` — max days since session → score)**:
  - `≤6d = 12`, `≤13d = 9`, `≤20d = 7`, `≤41d = 6`, `≤83d = 4`, `≤193d = 3`, `≤251d = 2`.
- **8 Dedicated `Tactical Understanding` Sessions** (`training.fmf/training_sessions.jsb`, each `max_sessions_per_week = 8`): `Passing Style`, `Build Up`, `Chance Creation`, `In Possession Shape`, `Line of Engagement`, `Pressing Intensity`, `Pressing Trap`, `Out Of Possession Shape`.
- **Practical Engineering Insight**: Training **1 primary tactic** grants `100%` focus vs `80%` when keeping 2–3 tactics loaded. Early pre-season rebuilds should start with **1 tactic** + minimal `3`-pt complexity instructions until Understanding crosses `66–80`.

*(Note: Inline `0x?7` nibble floats in `.jsb` were empirically decoded as `hi=2 → 0.5` and `hi=3 → 1.0`, verified by exact `1.00` sums on `Match`, `Tactical Comprehension`, and `Tactical Complexity` weight vectors and monotonic multiplier progressions.)*

---

## 4. Team Cohesion, Relationships & Diagnostic Matrix

- **Team Cohesion** builds through consistent starting XIs, Match Preparation / Team Bonding / Community Outreach sessions, and stable social groups (`STRONGLY SUPPORTED`).
- **Player Relationships** (`SCALED_PARTNERSHIP_MIN = -50`, `MAX = +50`, `RELATIONSHIP_SCALE_FACTOR = 10.0`, `MAX_PARNERSHIPS_TO_CONSIDER = 2` — exact SI key spelling) directly feed `20%` of **Player Buy-In** (`5%` of total Match Effectiveness).

| Symptom on Pitch | Likely Root Pillar | Corrective Action |
| :--- | :--- | :--- |
| Misplaced routine build-up passes / broken spacing | Low **Tactical Understanding** (`50%` weight!) | Trim `3`-pt Team/Role complexity items, focus 1 tactic slot (`100%`), schedule the 8 TU sessions weekly (`≤6d` recency = max score `12`). |
| Lost duels, missed runners, fade at 60' | Low **Player Ability** (`10%`) / Stamina | Match IP+OOP Role Suitability (target `≥95`), rotate, manage late subs. |
| Sluggish starts, collapse after conceding | Low **Player Buy-In** (`25%` weight!) | Address Managerial Support (`70%` of Buy-In), keep promises, avoid breaking Team Leader partnerships. |
| Surprised by enemy set pieces / wing overloads | Weak **Next Match Information** (`15%`) | Upgrade analyst/scout (`Quality of Report = 75%` of NMI), scout Next Opposition. |
