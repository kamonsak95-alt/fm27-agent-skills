# FM27 Player Attributes, Hidden Attributes & Physical Meta

- **Topic**: Technical, Mental, Physical, and Hidden attributes; community match-engine testing results; positional attribute priorities
- **Game Version**: FM27 `27.2.x`
- **Last Verification Date**: `2026-12-25`

---

## 1. Attribute Categories

| Category | Core Attributes | Primary Match Engine Role | Evidence |
| :--- | :--- | :--- | :--- |
| **Physical** | `Pace`, `Acceleration`, `Stamina`, `Agility`, `Balance`, `Strength`, `Jumping Reach`, `Natural Fitness` | Governs footraces, spatial separation, aerial duels, physical jostling, and 90-minute fatigue resistance. | `STRONGLY SUPPORTED` |
| **Mental** | `Anticipation`, `Composure`, `Concentration`, `Decisions`, `Determination`, `Off the Ball`, `Positioning`, `Teamwork`, `Vision`, `Work Rate`, `Aggression`, `Bravery`, `Flair`, `Leadership` | Governs decision-making checks, spatial reading, pressing compliance, and composure under pressure. | `STRONGLY SUPPORTED` |
| **Technical** | `Passing`, `First Touch`, `Dribbling`, `Finishing`, `Crossing`, `Tackling`, `Marking`, `Heading`, `Technique`, `Long Shots`, `Free Kick Taking`, `Corners`, `Penalty Taking`, `Long Throws` | Directly feeds execution accuracy for ball actions (passes, shots, tackles, crosses). | `STRONGLY SUPPORTED` |
| **Hidden** | `Consistency`, `Important Matches`, `Injury Proneness`, `Versatility`, `Adaptability`, `Ambition`, `Controversy`, `Loyalty`, `Pressure`, `Professionalism`, `Sportsmanship`, `Temperament`, `Dirtiness` | Governs match-to-match variance, big-game performance, training progression rate (`Professionalism` + `Ambition` + `Determination`), and injury frequency. | `STRONGLY SUPPORTED` |

---

## 2. Community Match-Engine Testing Findings — Physical Meta (`EXPERIMENTAL`)

Large-scale FM27 community simulations (`FM-Arena`, `DeliciousFM`, `FM Match Lab` — **isolated test environments**, tagged `EXPERIMENTAL`, **not** SI source-code guarantees):
1. **Pace & Acceleration dominate outfield xPts**:
   - FM-Arena FM27 attribute tests indicate **Pace** and **Acceleration** carry roughly **~2× the per-point expected-points (`xPts`) impact** of most other attributes across outfield positions.
   - Example benchmark: `+1` Pace on a striker translates to roughly **`+0.9` goals/season** in controlled FM-Arena simulations (earlier isolated sweeps also reported ~`+0.21` league-points/attribute-point on pace-reliant roles).
   - Technical attributes register lower marginal weight in isolated sweeps, often acting as failure-avoidance checks (e.g., avoiding botched passes) with flatter returns once a baseline threshold is cleared.
2. **Stamina is the Two-Way Fatigue Multiplier**:
   - Reduces fatigue accumulation above ~75% top speed **and** speeds recovery while jogging. Because match condition scales down effective `Pace`/`Acceleration`/`Agility`, high `Stamina` preserves explosive speed past minute 60.
   - Counterplay: strategic 60th–70th minute substitutions let explosive lower-stamina attackers shred fatigued back lines.
3. **Non-Linear Thresholds & Convex Scaling (`EXPERIMENTAL` — FM-Arena 1/4/8/12/16/20 sweeps)**:
   - **Jumping Reach**: Flat-to-moderate impact at low values (`≤9`), then **convex/steep returns** at high brackets for CBs and STs (stock height-to-JR lookup tables confirmed in `shared\data\shared\tables.fmf\jumping_reach.jsb` & `aerial_reach.jsb`).
   - **Work Rate & Hidden `Pressure`**: Steep diminishing returns past very low values — jumping `1 → 4` captures a major share of total engine benefit in FM-Arena sweeps, with smaller marginal gains above baseline.
   - **Consistency & Important Matches (Pre-Match Roll)**: Community engine tracing indicates neither ticks dynamically during match minutes; both execute **once pre-kick-off** (weighted by fixture magnitude), rolling for an "off day" uniform penalty across attributes.
4. **Positional Overrides**:
   - **Centre-Backs**: `Jumping Reach` + `Acceleration`/`Pace` for high lines.
   - **Full-Backs / Wing-Backs**: `Pace` + `Stamina` + `Work Rate` baseline for dual-phase transition coverage.
   - **Target Forwards**: `Jumping Reach` + `Strength` + `Balance` when fed deliberate crossing/aerial service.
   - **Playmakers / Central Creators**: `Vision` + `Passing` + `First Touch` + `Decisions` + `Composure` govern progression quality, though poor physicals cap pressing viability.

---

## 3. Verified Stat-to-Attribute Mapping (`simatch.fmf/qme_stat_relevant_attribute_data.jsb` — `VERIFIED`)

Exact `22` Quick Match Engine (QME) stat-type attribute pairs read directly from FM27 `27.2.1` (`LOC-09`):

| Stat Type | Verified Relevant Attributes |
| :--- | :--- |
| `passes_attempted` / `pass_completion` / `key_passes` / `progressive_passes` | `passing, work_rate` / `passing, decisions` / `passing, vision` / `passing, vision` |
| `crosses_attempted` / `cross_completion` | `crossing, work_rate` / `crossing, vision, technique` |
| `tackles_attempted` / `tackle_completion` / `key_tackles` | `tackling, positioning, work_rate` / `tackling, positioning` / `tackling, positioning, work_rate` |
| `interceptions` / `blocks` / `clearances` | `anticipation, positioning` / `anticipation, positioning, bravery` / `positioning` |
| `headers_attempted` / `header_completion` / `key_headers` | `positioning, jumping` / `heading, strength, jumping` / `positioning, jumping` |
| `dribbles` / `fouls_made` / `offsides` | `dribbling, flair, pace, acceleration` / `dirtiness, aggression` / `movement, work_rate, acceleration, concentration` |
| `distance_run` / `sprints` | `work_rate, stamina, pace` / `work_rate, stamina` |
| `pressures_attempted` / `pressures_completion` | `work_rate, anticipation` / `work_rate, anticipation, acceleration` |

*(Additionally, `simatch/oop_attributes_scoring.jsb` stores **39** OOP `RolePosition` bitmasks mapping to internal attribute ID lists — proving OOP role scoring evaluates role-specific attribute subsets.)*

---

## 4. Verified Height-to-Reach Lookup Tables (`tables.fmf` — `VERIFIED`, `LOC-09`)

Exact height brackets (`max_height` in cm) governing generated player attribute ceilings/distributions across `male_data` and `female_data` in FM27 `27.2.1` (`shared\data\shared\tables.fmf`):

### `jumping_reach.jsb` (Outfield / Aerial Duels — Scouting Key Brackets)

| Male `max_h` (cm) | `poor` | `below` | `avg` | `above` | `good` | Female `max_h` (cm) | `poor` | `below` | `avg` | `above` | `good` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `168` | `3` | `4` | `5` | `6` | `7` | `156` | `3` | `4` | `5` | `6` | `7` |
| `176` | `6` | `7` | `8` | `9` | `10` | `163` | `6` | `7` | `8` | `9` | `10` |
| `181` | `8` | `9` | `10` | `11` | `12` | `170` | `9` | `10` | `11` | `12` | `13` |
| `184` | `9` | `10` | `11` | `12` | `13` | `175` | `11` | `12` | `13` | `14` | `15` |
| `186` | `10` | `11` | `12` | `13` | `14` | `178` | `12` | `13` | `14` | `15` | `16` |
| **`189`** | **`12`** | **`13`** | **`14`** | **`15`** | **`16`** | `181` | `13` | `14` | `15` | `16` | `17` |
| `191` | `13` | `14` | `15` | `16` | `17` | `185` | `15` | `16` | `17` | `18` | `19` |
| `194` | `14` | `15` | `16` | `17` | `18` | `188` | `16` | `17` | `18` | `19` | `20` |
| `196` | `15` | `16` | `17` | `18` | `19` | `191` | `17` | `18` | `19` | `20` | `20` |
| `199` | `16` | `17` | `18` | `19` | `20` | `194` | `18` | `19` | `20` | `20` | `20` |
| `200` | `17` | `18` | `19` | `20` | `20` | `195` | `19` | `20` | `20` | `20` | `20` |

*(Full table spans Male `17` rows `161–200 cm`, Female `23` rows `141–195 cm`. Notable step: Male jumps `+2` across `186 → 189 cm` [`good 14 → 16`], unlocking elite aerial brackets.)*

### `aerial_reach.jsb` (Goalkeeper — Scouting Key Brackets)

| Male `max_h` (cm) | `poor` | `below` | `avg` | `above` | `good` | Female `max_h` (cm) | `poor` | `below` | `avg` | `above` | `good` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `181` | `6` | `7` | `8` | `9` | `10` | `170` | `6` | `7` | `8` | `9` | `10` |
| `186` | `8` | `9` | `10` | `11` | `12` | `175` | `8` | `9` | `10` | `11` | `12` |
| `190` | `10` | `11` | `12` | `13` | `14` | `181` | `11` | `12` | `13` | `14` | `15` |
| `192` | `11` | `12` | `13` | `14` | `15` | `184` | `12` | `13` | `14` | `15` | `16` |
| **`195`** | **`12`** | **`13`** | **`14`** | **`15`** | **`16`** | `186` | `13` | `14` | `15` | `16` | `17` |
| `200` | `14` | `15` | `16` | `17` | `18` | `189` | `14` | `15` | `16` | `17` | `18` |
| `205` | `16` | `17` | `18` | `19` | `20` | `194` | `16` | `17` | `18` | `19` | `20` |
| `210` | `19` | `20` | `20` | `20` | `20` | `199` | `19` | `20` | `20` | `20` | `20` |

*(Full table spans Male `23` rows `158–210 cm`, Female `23` rows `147–199 cm`.)*

---

## 5. Dual-Phase Suitability (FM27-Specific)

In FM27, the **Tactical Effectiveness** screen splits **Key** and **Preferable** attributes across **In-Possession (IP)** and **Out-of-Possession (OOP)** roles (`VERIFIED`):
- `Player Ability` contributes **`10%`** of overall Match Effectiveness (`Role Suitability` thresholds: `GOOD ≥95`, `POOR ≤80`; `Raw Ability`: `GOOD ≥66`, `POOR ≤34`).
- **Engineering Rule**: Never evaluate a player on IP role stars alone; audit both IP and OOP attribute fit before assigning pressing or tracking duties.

---

## 6. Known Limitations (`GAP-06`)

- Controlled attribute-isolation tests (`FM-Arena`) measure marginal effect under fixed templates and seeds (`EXPERIMENTAL`); patch version parity, hidden `Consistency`, and squad morale add variance.
- Exact internal attribute-weighting equations inside native compiled code (`GameAssembly.dll` / C++ plugin `game_plugin_impl.cpp`) remain proprietary and closed-source (**`UNKNOWN`**).
