# FM27 Database Architecture & Modifiable Boundaries

- **Topic**: FM27 database storage, entities, relationships, `.fmf`/`.dbc`/`.lnc`/`.edt` files, and editable vs restricted elements
- **Game Version**: FM27 `27.2.1` (Base DB `2700`)
- **Confidence Level**: `VERIFIED` (local disk layout) / `STRONGLY SUPPORTED` (entity relationships & modding behavior)
- **Last Verification Date**: `2026-12-25`

---

## 1. Verified Local Database Layout (`VERIFIED`)

Located at `<FM27_INSTALL_DIR>\shared\data\database\db\`:
- Active FM27 base database: `db\2700\` containing:
  - `2700_fm\` — Core binary database tables (players, clubs, staff, nations, competitions, cities, stadiums, awards, injuries, languages)
  - `dbc\` — Database Change files (SI official rule/licensing overrides)
  - `edt\` — Plain-text Editor Data files (e.g., team/transfer/future-regen directives)
  - `lnc\` — Plain-text Language / Name Change files (`lnc\all\*.lnc`, used for licensing & Real Name Fixes)
- Backward-compatibility folders (`2300`, `2330`, `2340`, `2400`, `2430`, `2600`, `2620`) are shipped alongside `2700` to support save-game carry-over from FM23/FM24/FM26.
- Core competition rules archive: `shared\data\sicomps\comps.dbc`.

---

## 2. Core Database Entities & Relationships

| Entity | Key Editable Fields | Relational Links |
| :--- | :--- | :--- |
| **Person (Player / Staff / Non-Player)** | UID, DOB, Nationality, CA/PA, Attributes (0–20 / 0–200), Hidden Traits, Positions, Contract, Club, Reputation | Links to `Club`, `Nation`, `City`, `Language`, `Favourite People/Clubs`, `History` |
| **Club** | UID, Name, Reputation, Finances, Stadium, Facilities (Training/Youth/Junior Coaching), Kits/Colors, Rivalries, Affiliates | Links to `Nation`, `Division (Competition)`, `Stadium`, `Board/Staff`, `Players` |
| **Nation** | UID, Continent, Youth Rating, Game Importance, Economic Factor, Tax Rules, Transfer Windows, Work Permits | Links to `Continent`, `Clubs`, `Competitions`, `Cities`, `Languages` |
| **Competition** | UID, Type (League/Cup/Continental), Reputation, Teams, Fixture Rules, Prize Money, Squad Registration, Discipline, Promotion/Relegation | Links to `Nation`/`Continent`, `Clubs`, `Awards`, `Parent/Child Comps` |

---

## 3. Editable vs. Hardcoded / Restricted Elements

| Modifiable via Editor 27 / `.fmf` / `.lnc` (`VERIFIED`) | Hardcoded / Restricted (Requires Engine or BepInEx IL2CPP) |
| :--- | :--- |
| Players, Staff, Clubs, Stadiums, Cities, Nations, Awards, Injuries, Languages | Match Engine physics, attribute weights, and AI tactical decision trees |
| Club finances, reputations, facilities, affiliations, kits/colors, transfer budgets | Core financial/inflation algorithms and dynamic board AI formulas |
| League structures, pyramids, playoffs, squad registration, foreign limits, fixture schedules (Advanced Rules) | Core UI layout logic (compiled Unity Addressables / `FM.UI.dll`) |
| Licensed club/competition/award names via `.lnc` files | Save-game `.fm` internal binary format (requires In-Game Editor or runtime memory/BepInEx hooks) |

---

## 4. Real-World Load Order (`Documents\...\editor data\`)

Verified on local machine (`editor data\*.fmf`):
- FM27 loads `.fmf` files from `Documents\Sports Interactive\Football Manager 27\editor data\` in **alphanumeric filename order** (hence community packs prefix files `00.`, `01.`, `02.`, `03.` to control precedence).
- Conflicting edits to the same UID or same Nation Rules between two `.fmf` files will cause either silent last-writer-wins overrides or Nation Rule verification failure on new-game creation.
