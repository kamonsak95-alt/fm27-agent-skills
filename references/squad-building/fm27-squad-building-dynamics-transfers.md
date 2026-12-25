# FM27 Squad Building, Dynamics, Contracts & Transfers

- **Topic**: Recruitment integrated with Tactical Effectiveness, squad dynamics, morale, contracts, wage structures, transfer strategies, and registration rules
- **Game Version**: FM27 `27.2.x`
- **Confidence Level**: `STRONGLY SUPPORTED`
- **Last Verification Date**: `2026-12-25`

---

## 1. Tactical-First Squad Construction (`VERIFIED` — `OFF-03`, `OFF-04`)

FM27 tightly integrates **Recruitment Focuses** with **Tactical Effectiveness**:
- Never recruit purely by overall Star Rating or raw CA. Filter targets for **both IP and OOP role key attributes** (e.g., an elite IP winger with 8 Stamina and 7 Work Rate will break a high-pressing OOP structure).
- Use FM27's **"Find Similar Players To..."** search workflow to maintain instant succession pipelines for every key starter.
- **Squad Depth Blueprint (22–25 Senior Players)**:
  - 2 GKs (+ 1 U21/homegrown emergency GK)
  - 2 players per outfield position (1 Starter + 1 Rotation/High-PA Prospect)
  - At least 2–3 versatile utility players to cover dual-phase injury crises without inflating the wage bill.

---

## 2. Squad Dynamics, Morale & Player Buy-In

- **Hierarchy**: Protect relationships with **Team Leaders** and **Highly Influential Players** — their backing directly drives the **Player Buy-In** pillar of Tactical Effectiveness.
- **Promises**: Make as few promises as possible during contract/transfer talks. A broken playing-time or squad-reinforcement promise triggers cascading morale drops across the player's Social Group.
- **Playing Time Pathways**: Match agreed Playing Time (`Star Player`, `Important Player`, `Regular Starter`, `Squad Player`, `Impact Sub`, `Fringe Player`) realistically to actual rotation share.

---

## 3. Contracts, Wage Structures & Financial Sustainability

- FM27's redesigned contract negotiation UI surfaces wage-structure comparisons and live backroom staff advice (`OFF-04`, `VERIFIED`).
- **Wage Tier Discipline**: Establish hard wage ceilings per playing-time tier (`Star` > `Important` > `Regular` > `Squad` > `Youth`). Breaking the structure for one signing triggers parity demands from existing stars.
- **Clause Hygiene**: Avoid `Match Highest Earner`, steep `Yearly Wage Rise %` (cap at 5% or 0%), and low `Minimum Fee Release Clauses` on wonderkids. Use optional club contract extensions (`+1`/`+2` years) to protect resale value.

---

## 4. Transfer Strategies & Registration Rules

- **Buy Low, Sell at Peak (Age 25–27)**: Acquire 18–21 high-PA targets from undervalued scouting markets; sell 26–28 non-core starters before their value drops at 29+.
- **Deadline Day**: FM27 enhances live Deadline Day pacing and AI panic bidding (`OFF-04`, `VERIFIED`) — keep pre-scouted shortlist targets ready to avoid overpaying under time pressure.
- **Registration Planning**: Always audit competition rules (Home-Grown at Club `HGC`, Home-Grown in Nation `HGN`, Foreign/Non-EU caps, U21 exemptions) **before** completing summer/winter signings.

---

## 5. Verified Height Thresholds & AI Selection Weights (`tables.fmf` & `weights.jsb` — `VERIFIED`, `27.2.1`)

Primary read-only data decoded via `inspect_fm27_assets.py` from `shared\data\shared\tables.fmf` and `shared\data\simatch.fmf\weights.jsb` (`LOC-09`):

### Scouting Height Thresholds (Aerial Ceilings)
- **Outfield `Jumping Reach` (`jumping_reach.jsb`)**:
  - **Male**: **`≥189 cm`** jumps `+2` over `186 cm` (`good=16` vs `14`), unlocking elite aerial brackets (`191 cm → 17`, `194 cm → 18`, `199 cm → 20`). Avoid sub-`184 cm` (`good=13`) pure aerially exposed CBs or Target Forwards without partner cover.
  - **Female**: **`≥175 cm`** (`good=15`), `≥178 cm` (`16`), `≥181 cm` (`17`), `≥188 cm` (`20`).
- **Goalkeeper `Aerial Reach` (`aerial_reach.jsb`)**:
  - **Male**: **`≥195 cm`** (`good=16`), `≥200 cm` (`18`), `≥205 cm` (`20`).
  - **Female**: **`≥184 cm`** (`good=16`), `≥189 cm` (`18`), `≥194 cm` (`20`).
- Full bracket tables live in [attributes-and-physical-meta.md](file:///game-mechanics/attributes-and-physical-meta.md).

### AI Squad-Picking Priorities (`weights.jsb` — `v0` vs `v1`)
`weights.jsb` ships two versioned tables (`WEIGHTS_DATA_VERSION: 0` and `1`; exact runtime selector in native code is `UNKNOWN`). Only two factors differ between `v0` and `v1`: **`TSF_POSITION_ABILITY_IN_ROLE`** (`80 → 110` First Team; `70 → 110` Reserves) and **`TSF_PPMS`** (`25 → 15`).

| Selection Factor | `TPS_FIRST_TEAM_PICKING` (`v0` / `v1`) | `TPS_TOTAL_RESERVE_PICKING` (`v0` / `v1`) | Squad-Building Implication |
| :--- | :---: | :---: | :--- |
| `TSF_HUMAN_SELECTION` / `TSF_CUP_KEEPER` | `500` / `310` | `500` / `310` | Assistant/AI respects locked picks and cup-GK designation first. |
| `TSF_POSITION_ABILITY` | `150` | `130` | Natural positional familiarity outweighs raw CA slightly. |
| `TSF_CA` / `TSF_PA` | `120` / `90` | `90` / `120` | First team favors current level; reserves invert to favor PA. |
| `TSF_POSITION_ABILITY_IN_ROLE` | `80` / **`110`** | `70` / **`110`** | Role-specific suitability matters heavily (especially if `v1` active). |
| `TSF_LAST_RATINGS` / `TSF_CONDITION` | `95` / `80` | `60` / `80` | Recent form (`6.70` baseline) and freshness strongly drive AI XIs. |
| `TSF_POSITION_TACTICAL_FAMILARITY` | `60` | `60` | Low tactical familiarity penalizes fringe signings and loans. |
| `TSF_PPMS` | `25` / **`15`** | `25` / **`15`** | Player Traits carry lower weight in `v1` than `v0`. |
| `TSF_NEED_MATCH_XP` / `TSF_YOUNG_PLAYERS` | `15` / `5` | **`95` / `50`** | Reserve/rotation AI prioritizes youth match minutes aggressively. |
| `TSF_UPCOMING_SUSPENSION` / `TSF_REST_PROMISES` / `TSF_ALLOWED_MINS` | `-90` / `-190` / `-250` | `-150` / `-250` / `-250` | Rest promises and minute caps act as hard AI-selection brakes. |
