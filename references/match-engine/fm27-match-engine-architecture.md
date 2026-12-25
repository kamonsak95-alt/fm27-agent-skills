# FM27 Match Engine Architecture & Patch 27.2.0/27.2.1 Behavior

- **Topic**: Football Manager 27 Match Engine architecture, simulation loop, physics/animation pipeline, and verified patch 27.2.0/27.2.1 behavior
- **Game Version**: FM27 `27.2.0` / `27.2.1` (Unity `6000.3.18f1-custom2`)
- **Last Verification Date**: `2026-12-25`

---

## 1. Architecture Separation: Simulation vs. Presentation

| Layer | Assemblies / Data | Evidence | Notes |
| :--- | :--- | :--- | :--- |
| Native Simulation Core | Native C++ plugin (`game_plugin_impl.cpp`) & IL2CPP `GameAssembly.dll`; managed enum/bridge wrappers `FM.GameSimulation.dll`, `SI.Match.dll`, `SI.MatchTypes.dll` | `VERIFIED` | Core simulation logic runs natively (managed DLLs expose enums/types only, e.g., `SetPieceType`, `CommentaryEventDefinitions`), decoupled from Unity rendering. |
| Unity 6 Presentation & Physics | `UnityPlayer.dll` (`6000.3.18f1-custom2`), PhysX `4.1.2` (multi-threaded), `SI.Anim.dll`, `shared\data\sianim\schemas\*.json` | `VERIFIED` | Renders 3D matchday visuals, dynamic crowd reactions, weather, flags/kits, and maps simulation events to animation schemas (e.g., `kick_rabona.json`, `gk_save_parry_dive.json`, `tackle_sliding.json`). |
| Match Replays | `.pkm` (`test match\match_female.pkm`, `Documents\...\matches\*.pkm`) | `VERIFIED` | Compact match event recordings replayed through the match engine. |

---

## 2. Verified Patch 27.2.0 Match Engine Changes

Source: Official Sega / Sports Interactive FM27 Update 27.2.0 patch notes (`OFF-02`, `VERIFIED`).

### Attacking Behavior
- Improved attacker decision-making in front of goal.
- Improved wide player runs toward the far post and runs in behind the defensive line.
- Reduced uninstructed long-shot frequency (improves shot quality / xG discipline when `Shoot Less Often` or `Work Ball Into Box` is active).
- Defensive Midfielders venture less far forward during attacking phases (strengthens baseline rest defence).
- Adjusted frequency of first-time passes.
- Slight deflections no longer misattributed as own goals; fixed rare incorrect disallowed-goal bug on deflections.

### Defending Behavior
- Improved defensive jockeying mechanics.
- Improved out-of-possession positioning from goal kicks.
- Goalkeepers attempt fewer high-risk passes inside their own penalty area.
- Full-backs no longer drop noticeably deeper than centre-backs during opposition counter-attacks (fixes offside-trap breaks).
- Centre-backs no longer step out wide prematurely (preserves central box protection).

### General
- Fixed players getting stuck off-pitch when attempting to keep the ball in play.
- Scoreboard updates goals before VAR/offside disallowance to preserve suspense.

---

## 3. Simulation Principles & Key Mechanics

### Effective Attribute Calculation & Fatigue Decay (`STRONGLY SUPPORTED` / `EXPERIMENTAL` — `COM-02`, `COM-06`)
- At kick-off and stoppages, raw attributes are scaled into **effective values** by current **Match Condition** and **Match Sharpness** (community match-engine analysis: FM-Arena, FM Match Lab, FM Portugal).
- Unmanaged fatigue causes roughly ~10% decay in explosive physical attributes (`Acceleration`, `Agility`, `Balance`) across 90 minutes.
- **Stamina** governs the player's "sprint tank" and inter-sprint recovery rate; low Stamina causes high `Pace`/`Acceleration` players to degrade sharply after ~60 minutes.

### Pressing, Counter-Pressing & Transitions (`STRONGLY SUPPORTED` — `OFF-03`, `COM-02`)
- Pressing intensity is a composite of: **Line of Engagement**, **Trigger Press** frequency, **Out-of-Possession Role** behavior (`Pressing` vs `Holding`/`Screening`/`Tracking`), and **Transition Instruction** (`Counter-Press` vs `Regroup`).
- High-intensity pressing is now gated by **Tactical Complexity** and **Tactical Understanding**: squads with low familiarity or poor Stamina/Work Rate suffer severe structural gaps behind midfield and rapid late-match collapse.

### Build-Up, Space Occupation, Width & Depth (`STRONGLY SUPPORTED` — `OFF-02`, `OFF-03`)
- FM27's dual-phase system decouples **In-Possession (IP)** shape (width, depth, half-space occupation, rest defence) from **Out-of-Possession (OOP)** shape (defensive block height and pressing triggers).
- Because DMs push less far forward in 27.2.0 and FBs hold the line better on counters, structured 3-2 or 2-3 rest-defence shapes are measurably more resilient against vertical counter-attacks than in launch builds.

### Expected Goals (xG) & Stock Match Data (`simatch.fmf` — `VERIFIED`)
- `shared\data\simatch.fmf` (`326` files, `27.2.1`, decoded read-only via `inspect_fm27_assets.py`, `LOC-09`) contains:
  - **18 versioned xG model folders** (`24_5_2_2` .. `27_0_3_26`, latest **`27_1_0_47`**). Each ships **11 shot-type `.jsb` models**: `regular`, `headers`, `volleys`, `free_kicks`, `penalties`, `obscured_{regular,headers,volleys}`, `open_goal_{regular,headers,volleys}`.
  - Regular xG (`27_1_0_47/coefficient_output_regular.jsb`) stores an `intercept` plus **6 geometric/occlusion features** as fixed-point `int32`: `fraction_of_goal_visible`, `normalised_distance_to_closest_occluding_player`, `normalised_distance_to_goal`, `normalised_players_between_shot_and_goal`, `transformed_angle_from_player_facing_to_centre_of_goal`, `transformed_angle_from_shot_location_to_centre_of_goal`. *(Exact fixed-point scale divisor not yet verified — `UNKNOWN`.)*
  - **`oop_attributes_scoring.jsb`**: 39 OOP `RolePosition` bitmasks mapped to internal attribute IDs.
  - **`qme_stat_relevant_attribute_data.jsb`**: 22 stat types mapped to relevant attributes (see [attributes-and-physical-meta.md](file:///game-mechanics/attributes-and-physical-meta.md)).
  - **`qme_distribution_data.jsb`**: **`3,307` rows** (`22` unique `stat_types` × `14` `positions` × `3` `ability_windows` `[0, 99]`, `[100, 129]`, `[130, 200]` × `attribute_window` quantiles). Distribution mix: `poisson` (`1,956` rows, `17` stats), `normal` (`699` rows, `8` stats), `binned` (`601` rows, `4` completion-rate stats — `cross_completion`, `header_completion`, `pass_completion`, `tackle_completion` — each a **10-bin probability vector summing to `1.00000000`**), and `zero` (`51` rows across `key_headers`, `key_tackles`, `offsides`). *(Individual stat types use different distributions across position/CA slices, so per-type counts sum to `32` across `22` unique stats.)* Sample scaling (`sprints`, `midfielder_centre`): CA `0–99` `4.43→7.88`, CA `100–129` `7.68→9.16`, CA `130–200` `10.46→11.90`. *(Note: `0x07` `hi=1` inline float confirmed `0.0` across `1,706` occurrences.)*
  - **`weights.jsb`**: `2` versioned AI team-selection tables (`WEIGHTS_DATA_VERSION: 0` & `1`; exact runtime selector `UNKNOWN`). `TPS_FIRST_TEAM_PICKING`: `TSF_HUMAN_SELECTION=500`, `TSF_CUP_KEEPER=310`, `TSF_DECLARED_FOR_RESERVES=170`, `TSF_POSITION_ABILITY=150`, `TSF_CA=120`, `TSF_EXTRA_ADJ=110`, `TSF_LAST_RATINGS=95`, `TSF_PA=90`, `TSF_CONDITION=80`, `TSF_POSITION_ABILITY_IN_ROLE=80 (v0) / 110 (v1)`, `TSF_POSITION_TACTICAL_FAMILARITY=60`, `TSF_PPMS=25 (v0) / 15 (v1)`, `TSF_UPCOMING_SUSPENSION=-90`, `TSF_REST_PROMISES=-190`, `TSF_ALLOWED_MINS=-250`. Across `TPS_FIRST_TEAM_PICKING` (`80→110`) and the 3 reserve picking styles (`TPS_SEMI/SLIGHTLY/TOTAL_RESERVE_PICKING`, `70→110`), `v0 → v1` changes only `TSF_POSITION_ABILITY_IN_ROLE` and `TSF_PPMS` (`25→15`).
  - **`player_ratings_data.jsb`**: `5` versioned rating tables (`y=26`: `6.0.0`, `4.10.1`, `4.29.8`; `y=27`: **`3.27.0`** [`34` roles], **`0.48.1`** [`36` roles]) sharing **`52` action coefficients** and **`start_value = 6700`** (`6.70` inferred rating scale `÷1000`):
    - **Asymmetric Result-vs-Expectation Multipliers (`expected_score_data`, `11` states)**: `Exceed Significant with Win/Draw` = `pos 1200 / neg 1000` (`+20%` upside only); `Exceed with Win/Draw` = `pos 1100 / neg 1000`; `Neutral` / all `Deceed` states = `1000 / 1000` (penalties are **not** amplified when underperforming).
    - **Notable Coefficients (`y=27` `3.27.0` / `0.48.1`)**: `Goals = +500..+600`, `Assists = +300..+350`, `Key Passes = +30..+40`, `Clean Sheet = +25..+500` (GK `R0=500`), `Saves = +100` (`Good +200`, `Great +400`, `Pen Saved +450`, `<5 shot boost = +125`), `Mistakes Leading to Goals = -200..-300`, `Own Goal = -300`, `Red Card = -300`, `90min Adjuster = -860..-250` (`3.27.0`) / `-860..-350` (`0.48.1`, GK `R0=-820`), and **`Goals minus xG times 100 (only if negative) = 4`** *(penalizes underperforming xG; exact sign/clamping inside native code remains `UNKNOWN` — `role_lookup_data` bitmask-to-FM27-role mapping also `UNKNOWN`)*.
  - **`momentum_weightings_data.jsb`**: `48` rows across `7` event types × pitch thirds × vertical sixths (`FOURTH_SIXTH`, SI typo `FIVTH_SIXTH`, `FINAL_SIXTH`): `CBE_TOUCH` (`2..4`), `CBE_END_PASS_COMPLETED` (`2..5`), `CBE_END_SHOT_MISSED_TARGET` (`5..20`), `CBE_END_SHOT_BLOCKED` (`5..30`), `CBE_END_SHOT_SAVED` (`5..30`), `CBE_END_SHOT_HIT_WOODWORK` (`5..35`), `CBE_END_SHOT_GONE_IN` (`10..50`).
  - **`tactics/`**: `styles.xml` (`11` styles incl. `clean_slate` with empty `preferred_roles`), `11` `.stra` strategy files (magic `\x03\x01rts.`, reversed FourCC tail e.g. `ETAC`, `TNOC`, `GEGE`), and **`90` stock `.tac` presets** (`9` per active style, magic `\x03\x01cat.`, embedding a `.stra` block with `ETAC` marker; filenames encode **`<n>--<IP> _ <OOP> - <style>.tac`**, with minor SI whitespace typos in 2 filenames). **`preferred_roles` uses `18` unique legacy `TPRF_*` integer IDs (`3..47`), NOT `FM.UI.InPossessionRole` or `RoleID`** (`TPRF_WING_BACK=3`, `WINGER=7`, `DLF=10`, `SWEEPER_KEEPER=12`, `LIBERO=14`, `DLP=15`, `BBM=16`, `AP=17`, `TARGET_MAN=18`, `BPD=24`, `IF=27`, `NNCB=29`, `DEFENSIVE_WINGER=30`, `PRESSING_FORWARD=31`, `REGISTA=39`, `FALSE_NUMBER_NINE=40`, `SHADOW_STRIKER=41`, `MEZZALA=47`). Favoured attributes in `styles.xml`:
    - `CONTROL_POSSESSION`: `Passing, Composure, Vision` · `GEGENPRESS`: `Stamina, Acceleration, Dribbling` · `TIKI_TAKA`: `Composure, Passing, Flair` · `VERTICAL_TIKI_TAKA`: `Vision, Technique, Stamina` · `WING_PLAY`: `Dribbling, Crossing, Anticipation` · `ROUTE_ONE`: `Strength, Set Piece Ability, Aggression` · `FLUID_COUNTER_ATTACK`: `Pace, Work Rate, Technique` · `DIRECT_COUNTER_ATTACK`: `Work Rate, Pace, Strength` · `CATENACCIO`: `Concentration, Positioning, Set Piece Ability` · `PARK_THE_BUS`: `Teamwork, Work Rate, Aggression`.
- FM27 strongly rewards **high-xG box creation** (cutbacks, far-post runs, channel through-balls) over volume long shots (further reinforced by the 27.2.0 long-shot reduction). Track `xG per Shot` (`Total xG / Shots`), `NPxG`, and `Action Zones` in the Data Hub rather than raw shot count.

---

## 4. Known Limitations & Unanswered Questions

- **Patch `27.2.1` (Dec 15, 2026, SteamDB Build `27314995` / SI `Player.log` `27.2.1+2536568`)**: Fixed reloaded match details/highlights display bug, Instant Result outcome-altering exploit, and legacy-save start-screen soft lock (`OFF-02`, `LOC-05`, `VERIFIED`). No `27.2.2`/`27.3` released as of `2026-12-25`.
- Exact proprietary internal match-loop weighting equations live inside native compiled code (`GameAssembly.dll` / C++ plugin) and are closed-source (`UNKNOWN` — never fabricate exact formula coefficients). `SI.Match.dll` and `SI.MatchTypes.dll` expose enums/types only.
- Community datasets (FM-Arena / DeliciousFM / FM Match Lab) provide large-sample statistical correlations (`EXPERIMENTAL` / `STRONGLY SUPPORTED`), not official SI source-code guarantees.

---

## 5. Round 6 Verified Deep-Dive: FM24 (`24_5_2_2`) vs. FM27 (`27_1_0_47`) xG Models, OOP Proximity & Crowd Constants (`VERIFIED`)

Decoded read-only from `shared\data\simatch.fmf` and `data\game_simulation\constants.fmf` (`2026-12-25`, FM27 `27.2.1`):

### A. xG Model Coefficient Shifts (`24_5_2_2` → `27_1_0_47`, fixed-point `int32` scale — exact divisor `UNKNOWN`)

| Shot Type | Feature | FM24 (`24_5_2_2`) | FM27 (`27_1_0_47`) | Shift |
| :--- | :--- | ---: | ---: | :---: |
| **Regular** | `fraction_of_goal_visible` | `-18,113,122` | `-39,613,976` | **2.19×** |
| **Regular** | `normalised_distance_to_closest_occluding_player` | `-7,000,068` | `-22,322,283` | **3.19×** |
| **Regular** | `normalised_players_between_shot_and_goal` | `-42,080,250` | `-68,740,831` | **1.63×** |
| **Regular** | `transformed_angle_from_shot_location_to_centre_of_goal` | `+15,949,030` | `+31,546,351` | **1.98×** |
| **Regular** | `normalised_distance_to_goal` | `+149,335,434` | `+130,229,527` | **0.87×** |
| **Headers** | `fraction_of_goal_visible` | `-2,307,381` | `-8,590,272` | **3.72×** |
| **Headers** | `normalised_players_between_shot_and_goal` | `-24,441,009` | `-54,067,432` | **2.21×** |
| **Headers** | `normalised_distance_to_closest_occluding_player` | `+759,593` | `-4,114,867` | Sign flip |
| **Headers** | `transformed_angle_from_shot_location_to_centre_of_goal` | `-5,172,943` | `+7,979,226` | Sign flip |
| **Volleys** | `fraction_of_goal_visible` / `closest_occluding_player` | `-7.04M` / `-5.91M` | `-25.99M` / `-20.66M` | **3.69× / 3.50×** |
| **Free Kicks** | `intercept` / `normalised_distance_to_goal` | `-32.71M` / `+40.66M` | `-59.53M` / `+70.86M` | Lower base / **1.74×** dist |
| **Penalties** | `intercept` | `+12,173,762` | `+16,968,006` | Higher base |

- **Tactical Implication (`STRONGLY SUPPORTED`)**: FM27's `27_1_0_47` xG model penalizes blocked/crowded-box shots and tight wide angles **2–3.7× harder** than FM24. Creating unobstructed central chances (cutbacks, far-post arrivals into open space) yields far higher xG quality than shooting through traffic.

### B. Out-of-Possession Pitch Proximity Matrix (`simatch/oop_pitch_proximity_scores.jsb`)
- Contains **`118` `(Position, Role)` entries × `24` `(Position, Side, Min, Max)` couples** defining positional proximity compatibility scores across pitch zones.

### C. Matchday Crowd Constants (`constants.fmf/constants/generated_match_crowd_constants.jsb`)
- Mood thresholds: `SUPPORTER_BAD_MOOD_THRESHOLD = 400`, `SUPPORTER_GOOD_MOOD_THRESHOLD = 600`, `SUPPORTER_IMPORTANT_MATCH_THRESHOLD = 1.5`.
- Crowd kits baseline: `NORMAL_PERCENTAGE_OF_KITS_IN_CROWD = 50` (`+25` derby, `+20` non-derby rivalry, `+10` important/international, `+5` passionate fans; `-20` friendly, `-10` low rep).
- Surfer flag thresholds: `MINIMUM_STADIUM_SIZE_FOR_SURFER_FLAG = 10000`, `MINIMUM_SUPPORTER_CONFIDENCE_FOR_SURFER_FLAG = 650`.

### D. Match Momentum & Player Ratings Internals (`simatch.fmf`, `VERIFIED`)
- **`momentum_weightings_data.jsb` (`48` rows, 7 event types)**: `CBE_END_SHOT_GONE_IN` (`10..50`), `CBE_END_SHOT_HIT_WOODWORK` (`5..35`), `CBE_END_SHOT_BLOCKED` (`5..30`), `CBE_END_SHOT_SAVED` (`5..30`), `CBE_END_SHOT_MISSED_TARGET` (`5..20`), `CBE_END_PASS_COMPLETED` (`2..5`), `CBE_TOUCH` (`2..4`). **Diagnostic implication**: Blocked/missed shot spam inflates the visual Momentum Graph (`20–30` pts/shot) without generating high xG — always verify `xG/Shot` before trusting visual momentum.
- **`player_ratings_data.jsb` (`start_value = 6700` = `6.7`)**: Upside-only underdog multiplier — `Exceed Significant with Win/Draw` = `pos=1200 (+20%), neg=1000`; `Exceed with Win/Draw` = `pos=1100 (+10%), neg=1000`; `Deceed` (favorite loss/draw) = `1000/1000` (no extra negative rating penalty).
