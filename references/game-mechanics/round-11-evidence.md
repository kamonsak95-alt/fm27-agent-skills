# Round 11 · 2026-12-27 · FM27 PC 27.2.1+2536568 · Unity 6000.3.18f1-custom2

## Scope and reproduction

VERIFIED only for observed text, files and documented examples. Each recommendation is a diagnostic procedure. Gameplay outcomes remain HYPOTHESIS. Active strings, precedence, internal weights and effects in a save remain UNKNOWN.

P — Player.log plugin version and engine initialization, 2026-12-27. Use Python 3.14 and prototypes/skin-inspector/inspect_fm27_assets.py parse_fmf_toc on data/game_simulation/languages.fmf. Select languages/english.ltc, read csz bytes at 26 + offset and decompress Zstandard. Check 23774738 bytes and SHA-256 880778c700bdcf66a81b6ce2f35a587a016f8069b1c906c9f2878685754291d2. Read printable text from each decimal byte offset below, starting at zero. Localization may contain inactive content.

## tactical-engineer

VERIFIED · 10761640,10761712,10762276,10762350,22165875 · Separate add/remove directions and weak grasp message.

Distinguish adding an inside/outside pressing trap from removing it. Check player familiarity separately. Forcing outside is not implied by removing inside. Recheck the far-side cover in the full XI.

## in-match-adjuster

VERIFIED · 9145708,19627098,19627246 · Mentality-linked press wording and Always/Never options.

When mentality changes, capture the displayed team Trigger Press setting and any Always/Never opposition overrides separately. For Swap Wings plus Exploit The Width, log two interventions. Attribute neither effect in isolation.

## match-engine-analyst

VERIFIED · 8722287,8722350,8722407,20567173,21283130 · Comparative shot quality, keeper per 90 and non-penalty metric.

Separate xG per shot, non-penalty xG and keeper goals prevented per 90. For pooled shot quality divide total matching xG by total matching attempts. Report zero attempts as undefined and flag unknown penalty inclusion.

## set-piece-designer

VERIFIED · 12146403,12146443,20560691 · Taker list responsibility and two-sided preview.

Preview delivery from both sides. Record the staff owner of taker priorities, first eligible taker and next available deputy. Recheck the preview with that deputy before attributing changes to the routine.

## squad-recruiter

VERIFIED · 19504386,19505020,21328148 · Frequency cost warning repeated and scouting budget categories.

Before increasing report refresh frequency, check the budget for packages and trips outside scouting range. Record report date and next decision deadline. Two identical warnings do not establish two charges.

## transfer-negotiator

VERIFIED · 19313040,19313086,19313209,19313256,19313382,19313429,19313473 · Two payment intervals, threshold and per-game clauses.

Model six- and twelve-month instalments separately. Confirm first due date. Separate a threshold fee from a capped per-league-appearance fee. For the latter use rate × min(eligible appearances, cap) only if the terms match.

## training-specialist

VERIFIED · 20560916,20561014,6879526 · Manual override, condition-based Auto and dissatisfaction text.

When Auto seems ineffective, check individual intensity overrides first. Record condition and existing rest orders. If returning to Auto, verify the next scheduled intensity and watch for feedback on drastic changes.

## man-management

VERIFIED · 11258788,11259117,16406454,16406581 · Future tiers and next-period registration promise.

Separate a future playing-time pathway from current minutes and a registration promise. Capture promised tier, competition and next window. Verify actual registration before treating the commitment as met.

## editor-specialist

VERIFIED · 20408190,20151857,20662085,22132947 · Full-time domestic/foreign placeholders and timing warning.

Test registration with a domestic and foreign full-time player separately. Read the competition-specific cap and filing date. A completed signing alone cannot establish eligibility. Never substitute a number for a template placeholder.

## modding-engineer

VERIFIED · 1587993 · Record removal and reload guidance.

In an isolated Editor copy, remove only the relevant record change, save under a new name, reload both database and saved editor data, and compare the record and unrelated changes against baseline. Preserve the original.

## graphics-fixer

VERIFIED · G · Three distinct XML target forms.

Resolve source stems relative to each XML. Compare full targets including club versus team, logo versus kit_textures and home/away suffix. Do not merge records by numeric ID alone. Check actual file and case before diagnosis.

## skin-ui-engineer

VERIFIED · U · Generic Unity fallback order.

For missing Thai glyphs first distinguish a rejected bundle from a loaded font. Test a base character plus above/below marks and tone marks. Inspect local then global fallback and compare clipping at two scales. Preserve the Thai font.

## crash-triage

VERIFIED · C · Two load refusals.

Group CRC events by bundle and supplied/calculated pair within one session. Report rejection separately from process termination. Verify replay context and subsequent logs before claiming a match crash. Keep both originals untouched.

## research-analyst

VERIFIED · P · Build and payload identity.

Record build, decoded language hash and offset. Check indexed announcements against accessible originals. Count repeated localization strings and translated announcements once. Re-extract changed payloads before reusing offsets.

## Additional sources and limits

G — Documents graphics, first config.xml by sorted full path in each category. Observed logos 18046196_club → club/18046196/logo, kits 899_away_3D → team/899/kit_textures/away, trophies 1001959 → comp/1001959/trophy under graphics/pictures/. These are local pack examples only. Rendering and conflicts UNKNOWN.

C — LocalLow/Sports Interactive/Football Manager 27/Player.log lines 24 and 245 in this snapshot. ui-fonts_assets_production.bundle 6a9696c4 → 72c28fdc and ui-visualtreeassets_assets_matchvisualtreeassetpreload.bundle 95ee3bfb → 63218f91 (provided → calculated). No replay marker found by literal search. No runtime repair or attribution to a specific mod.

U — [Unity 6000.0 TextCore](https://docs.unity3d.com/6000.0/Documentation/Manual/UIE-fallback-font.html) documents local, global, default sprite, dynamic OS and missing character stages. Actual custom FM27 setup UNKNOWN.

VERIFIED example only · [FM27 Tactical Tweaks](https://www.footballmanager.com/the-dugout/how-use-tactical-tweaks-win-fm27-matches) scenario 2 combines a wing swap and width change. Scenario 1 combines narrower play with patience. Neither isolates a causal effect.

UNKNOWN · Later PC rollout. [SI changelist](https://community.sports-interactive.com/forums/topic/614008-fm27-update-2721-changelist/) indexed only this round, direct access failed. [SortitoutSI](https://sortitoutsi.net/content/82083/fm27-hotfix-2721-changelist-revealed) and [FM Scout](https://www.fmscout.com/a-fm27-update-27.2.1.html) index results concern 27.2.1. Do not count these as independent tests. Searches including Steam, FM-Arena, GitHub and Reddit supplied no additional build-matched primary proof used here.

## Next tests

GAP-13 compare a single tweak with unchanged mentality, recording OI and substitutions. GAP-14 compare individual override and Auto at matched condition. GAP-15/16 obtain a timestamped post-replay log and rendered Thai sample. GAP-17 check publisher rollout against fresh plugin version. For tactical efficacy use at least 20 matched games per arm and report CA tier, Tactical Effectiveness, xGD/90, xG/shot, box shots faced and GA 70–90.
