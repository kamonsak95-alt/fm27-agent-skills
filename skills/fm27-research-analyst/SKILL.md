---
name: fm27-research-analyst
description: >-
  Use when researching Football Manager 27 (FM27) features, verifying community claims,
  classifying evidence reliability, updating the FM27 Research Lab Knowledge Base,
  or tracking unresolved gaps across patches.
---

# FM27 Research Analyst

## Round 12 · FM27 PC 27.2.1+2536568 · Unity 6000.3.18f1-custom2

Record the build, decoded hash and zero-based offsets. Separate localization, JSB fields, TOC entries and controlled A/B outcomes. Keep unobserved precedence and effects UNKNOWN (R12-L1/L2/L3/J1/T1). [Evidence and limits](../../references/game-mechanics/round-12-evidence.md)

## Round 11 · FM27 PC 27.2.1+2536568 · Unity 6000.3.18f1-custom2

Record build, decoded language hash and offset. Check indexed announcements against accessible originals. Count repeated localization strings and translated announcements once. Re-extract changed payloads before reusing offsets. [VERIFIED source observations](../../references/game-mechanics/round-11-evidence.md#research-analyst). Save-specific effects remain UNKNOWN.

## Round 10 · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

## Round 10 · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

Compare announcement and rollout dates against the timestamp and author of each claim. Use R10-O1–O3 for patch scope. Recheck changed archive entries independently before carrying a finding forward. [Evidence](../../references/game-mechanics/round-10-official.md) · [Local fields](../../references/game-mechanics/round-10-evidence.md)

## Round 9 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[WEB-09](../../references/game-mechanics/round-09-evidence.md) · VERIFIED for the cited observations only. Group patch notices by publisher, author, date, version and platform. Treat cross-posts as one source and record whether only indexed text was available. A rollout announcement cannot identify the installed build.

## Round 8 evidence · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

[LOC-10 / WEB-08](../../references/game-mechanics/round-08-evidence.md) · VERIFIED source observations only. Record archive, entry, decoded byte offset (zero-based), build, date and extraction method. Separate SI staff announcements from replies. A forum mention of 27.2.2 leaves release status UNKNOWN pending an official changelist.

## Purpose
Conduct evidence-first FM27 technical research, verify claims across independent sources and local game files, prevent cross-edition contamination, and maintain `<FM27_SKILLS_REPO>` as a living Knowledge Base.

## When to Activate
- Investigating a new FM27 patch, feature, mechanic, or modding technique.
- Auditing unverified forum/Reddit claims before promoting them into Skills or Rules.
- Resuming a research session from `PROGRESS.md` or closing items in `KNOWLEDGE-GAPS.md`.

## Required Inputs
1. Research question or target FM27 patch/feature.
2. Local research checkpoints if available, otherwise the bundled Round 8 evidence and source registry.

## Step-by-Step Workflow
1. **Session Recovery**: Read README.md, references/sources/source-registry.md and references/game-mechanics/round-08-evidence.md plus any local progress, roadmap and gap files before starting new work. Never repeat verified work without a patch change or new evidence.
2. **Apply Source Priority Hierarchy**:
   1) Direct local FM27/Editor 27 read-only file, binary & log verification (`VERIFIED`) — use `py tools/skin-inspector\inspect_fm27_assets.py <fmf-toc|fmf-jsb|catalog|skin>` to decode `.fmf` v8 Zstandard archives and SI `.jsb` nibble-tagged binary JSON directly. For UI/match bundle claims, always verify `Player.log` **after entering a live match/replay** (never menu-only launch).
   2) Official SI / Sega documentation & patch notes (`VERIFIED`).
   3) Multiple independent reliable community/technical sources — SI Forums, FM-Arena, FM Workbench, FM Portugal, SortitoutSI, GitHub repos (`STRONGLY SUPPORTED` / `EXPERIMENTAL`).
   4) Single forum/Reddit post -> **`HYPOTHESIS` at best; NEVER promote directly into a mandatory Rule**.
3. **Classify Every Major Finding**:
   - `VERIFIED` | `STRONGLY SUPPORTED` | `EXPERIMENTAL` | `HYPOTHESIS` | `UNKNOWN`.
   - Record Source, Date, FM27 Patch Version (`27.2.1`), Verification Method, and Limitations.
4. **Update Knowledge Base & Checkpoints**:
   - Store detailed findings in topic directories (`match-engine/`, `tactics/`, `file-formats/`, etc.) — keep `SKILL.md` concise.
   - Log new sources in `sources/source-registry.md`.
   - Update `PROGRESS.md`, `KNOWLEDGE-GAPS.md`, and `CHANGELOG.md`.

## Quality Checks
- Zero fabricated mechanics, formulas, or URLs.
- Explicit FM27 patch version on every document.
- Single-source rumors stay `HYPOTHESIS`, never promoted to Rules.

## Common Mistakes
- Treating FM24/FM26 community guides as FM27 facts without verification.
- Promoting a single Reddit thread into a permanent project Rule.
- Bloating `SKILL.md` instead of placing deep documentation in reference files.

## Output Format
1. **Research Question & Patch Version**
2. **Evidence-Classified Findings Table** (`VERIFIED` .. `UNKNOWN`)
3. **Sources & Limitations**
4. **Knowledge Base Files Updated & Remaining Gaps**

## Reference Files
- `README.md`
- `references/sources\source-registry.md`
- `references/compatibility\fm27-compatibility-and-versioning.md`
- `references/game-mechanics\finances-board-ffp-culture.md`
- `references/game-mechanics\media-team-talks-morale.md`
- `references/game-mechanics\medical-injuries-sports-science.md`
- `references/game-mechanics\data-hub-world-meta-and-bugs.md`
