---
name: fm27-editor-specialist
description: Use when checking FM27 Editor competition rules, squad lists, eligibility, permits or season changes.
---

# Editor and registration rules

## Round 10 · FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2

1. Read game build, Editor product version, selected database and save start date separately. Identify competition, season, rule index and any custom editor files.
2. Trace the year range and database bounds in fxry, then inspect fxrl and sqsr. Distinguish recommended from maximum squad size and match eligibility from registration. For permits inspect the relevant wprl branch. A schema field is VERIFIED only for existence.
3. Example: when a new signing misses Europe, compare league and continental deadlines, homegrown categories, exemptions and actual list status before blaming a permit.
4. Give a field checklist and boundary tests before and after rollover. Use isolated prototypes, report untested rules as UNKNOWN and require approval, timestamped backup and rollback before deployment.

Report the build, supporting evidence and missing save data. Treat the game and Documents as read-only.

[Evidence and limitations](../../references/game-mechanics/round-10-evidence.md)
