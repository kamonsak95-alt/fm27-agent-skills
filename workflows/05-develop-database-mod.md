# Workflow: Developing an FM27 Database Mod

1. **Pin Base DB**: Confirm active FM27 DB version (`2700`) and Editor 27 version (`27.2.1+2536568`).
2. **Modularize Scope**: Separate transfer/data edits from Nation/Competition Rules into distinct `.fmf` files with numeric prefixes (`00.`, `01.`, `02.`).
3. **Backup Before Advanced Rules**: Save a clean Basic Rules `.fmf` backup before converting to Advanced Rules (one-way conversion).
4. **Validate in Editor 27**: Run `Rules -> Test Rules` until 0 errors across all tiers and cups.
5. **Holiday Simulation Test**: Run a 2–3 season holiday test in FM27 to verify season rollovers, continental qualifiers, registration windows, and fixture calendars.
6. **Document**: Record DB version, load order, conflicts, and rollback steps.
