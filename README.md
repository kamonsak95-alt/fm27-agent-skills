# FM27 Agent Skills

Evidence-based AI Agent Skills, Project Rules, Workflows, Reference Docs, and Read-Only CLI Tools for **Football Manager 2027 (FM27 `27.2.1`, Unity `6000.3.18f1-custom2`)**.

Works with **Antigravity**, **Codex**, **Claude Code**, **Cursor**, and any agent supporting the [Agent Skills](https://agentskills.io/) specification.

## Quick Install (`npx skills`)

```bash
# Install all 10 FM27 skills (5 Macro + 5 Micro)
npx skills add kamonsak95-alt/fm27-agent-skills -g -y

# Or install a single skill
npx skills add kamonsak95-alt/fm27-agent-skills@fm27-tactical-engineer -g -y
```

## Two-Tier Architecture (5 Macro + 5 Micro Skills)

### Macro Skills (System-Level Strategy & Architecture)
| Skill | Purpose |
| :--- | :--- |
| `fm27-tactical-engineer` | Dual-phase IP (`40` active) + OOP (`39` active) tactical design, 5 compatibility invariants, Tactical Effectiveness (`50/25/15/10`) & Complexity (`60/30/10`) |
| `fm27-match-engine-analyst` | Match Engine `27.2.x` behavior, `27_1_0_47` xG model analysis, physical meta, sample-size discipline, CSV comparison |
| `fm27-modding-engineer` | Editor 27 (`27.2.1`) `.fmf` / Advanced Rules, `config.xml` graphics, BepInEx 6 IL2CPP plugins, backup & rollback safety |
| `fm27-skin-ui-engineer` | Unity 6 UI Toolkit (UXML/USS) skinning, `skin.json` + `main.uss`, Addressables CRC32 diagnostics (`Player.log`) |
| `fm27-research-analyst` | Evidence classification (`VERIFIED` → `UNKNOWN`), patch-aware verification, Knowledge Base maintenance |

### Micro Skills (Fast Single-Task Specialists)
| Skill | Purpose |
| :--- | :--- |
| `fm27-in-match-adjuster` | Live matchday fixes: 60'+ stamina fade, protecting a 1–0 lead, chasing vs low block, red-card reshapes |
| `fm27-set-piece-designer` | Attacking/defending corners, free kicks, throw-ins using verified `tables.fmf` height thresholds (`≥189 cm` / `≥195 cm`) |
| `fm27-squad-recruiter` | Dual-phase scouting, physical/height screening, age development curve, wage-tier & contract hygiene |
| `fm27-crash-triage` | One-pass root-cause diagnosis from `Player.log`, `com.unity.addressables`, and `BepInEx\LogOutput.log` |
| `fm27-graphics-fixer` | Read-only scan, backup, and repair of malformed `config.xml` files and missing `preload="false"` flags |

## Included Assets
- **`skills/`**: 10 TDD-verified Agent Skills (`SKILL.md`)
- **`rules/`** & **`AGENTS.md`**: 7 evidence, patch-awareness, tactical-validation, and modding-safety rules
- **`workflows/`**: 9 step-by-step operational runbooks
- **`references/`**: Evidence-classified technical documentation (FM27 `27.2.1`)
- **`tools/`**: 5 zero-dependency Python 3 utilities (`audit_fm27_logs.py`, `validate_config_xml.py`, `fm27_mod_guard.py`, `inspect_fm27_assets.py`, `analyze_tactics.py`) + plain-USS starter skin (`uss-skin-starter/`)

## Disclaimer & License
- Unofficial community research & tooling — not affiliated with Sports Interactive or SEGA.
- No copyrighted game binaries, `.bundle`, `.fmf`, or `.lnc` files are included.
- Licensed under the [MIT License](LICENSE).
