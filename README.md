# FM27 Agent Skills

**Language / ภาษา:** [English](#english) | [ภาษาไทย](#ภาษาไทย)

---

<a id="english"></a>
## English

Evidence-based AI Agent Skills, Project Rules, Workflows, Reference Docs, and Read-Only CLI Tools for **Football Manager 2027 (FM27 `27.2.1`, Unity `6000.3.18f1-custom2`)**.

Works with **Antigravity**, **Codex**, **Claude Code**, **Cursor**, and any agent supporting the [Agent Skills](https://agentskills.io/) specification.

### Quick Install (`npx skills`)

```bash
# Install all 10 FM27 skills (5 Macro + 5 Micro) globally
npx skills add kamonsak95-alt/fm27-agent-skills -g -y

# Or install a single skill
npx skills add kamonsak95-alt/fm27-agent-skills@fm27-tactical-engineer -g -y
```

### Two-Tier Architecture (5 Macro + 5 Micro Skills)

#### Macro Skills (System-Level Strategy & Architecture)
| Skill | Purpose |
| :--- | :--- |
| `fm27-tactical-engineer` | Dual-phase IP (`40` active) + OOP (`39` active) tactical design, 5 compatibility invariants, Tactical Effectiveness (`50/25/15/10`) & Complexity (`60/30/10`) |
| `fm27-match-engine-analyst` | Match Engine `27.2.x` behavior, `27_1_0_47` xG model analysis, physical meta, sample-size discipline, CSV comparison |
| `fm27-modding-engineer` | Editor 27 (`27.2.1`) `.fmf` / Advanced Rules, `config.xml` graphics, BepInEx 6 IL2CPP plugins, backup & rollback safety |
| `fm27-skin-ui-engineer` | Unity 6 UI Toolkit (UXML/USS) skinning, `skin.json` + `main.uss`, Addressables CRC32 diagnostics (`Player.log`) |
| `fm27-research-analyst` | Evidence classification (`VERIFIED` → `UNKNOWN`), patch-aware verification, Knowledge Base maintenance |

#### Micro Skills (Fast Single-Task Specialists)
| Skill | Purpose |
| :--- | :--- |
| `fm27-in-match-adjuster` | Live matchday fixes: 60'+ stamina fade, protecting a 1–0 lead, chasing vs low block, red-card reshapes |
| `fm27-set-piece-designer` | Attacking/defending corners, free kicks, throw-ins using verified `tables.fmf` height thresholds (`≥189 cm` / `≥195 cm`) |
| `fm27-squad-recruiter` | Dual-phase scouting, physical/height screening, age development curve, wage-tier & contract hygiene |
| `fm27-crash-triage` | One-pass root-cause diagnosis from `Player.log`, `com.unity.addressables`, and `BepInEx\LogOutput.log` |
| `fm27-graphics-fixer` | Read-only scan, backup, and repair of malformed `config.xml` files and missing `preload="false"` flags |

### Repository Contents
- **`skills/`**: 10 TDD-verified Agent Skills (`SKILL.md`)
- **`rules/`** & **`AGENTS.md`**: 7 evidence, patch-awareness, tactical-validation, and modding-safety rules
- **`workflows/`**: 9 step-by-step operational runbooks
- **`references/`**: Evidence-classified technical documentation (FM27 `27.2.1`)
- **`tools/`**: 5 zero-dependency Python 3 utilities (`audit_fm27_logs.py`, `validate_config_xml.py`, `fm27_mod_guard.py`, `inspect_fm27_assets.py`, `analyze_tactics.py`) + plain-USS starter skin (`uss-skin-starter/`)

---

<a id="ภาษาไทย"></a>
## ภาษาไทย

ชุด **AI Agent Skills**, กฎการทำงาน (Rules), ขั้นตอนงาน (Workflows), เอกสารอ้างอิงเชิงประจักษ์ และเครื่องมือ Python CLI สำหรับ **Football Manager 2027 (FM27 `27.2.1`, Unity `6000.3.18f1-custom2`)**

ใช้งานได้กับ **Antigravity**, **Codex**, **Claude Code**, **Cursor** และ Agent ที่รองรับมาตรฐาน [Agent Skills](https://agentskills.io/)

### วิธีติดตั้งด่วน (`npx skills`)

```bash
# ติดตั้งครบทั้ง 10 สกิล (5 Macro + 5 Micro) แบบ Global
npx skills add kamonsak95-alt/fm27-agent-skills -g -y

# หรือเลือกติดตั้งเฉพาะสกิลที่ต้องการ
npx skills add kamonsak95-alt/fm27-agent-skills@fm27-tactical-engineer -g -y
```

### โครงสร้างสกิล 2 ชั้น (5 Macro + 5 Micro)

#### Macro Skills (สกิลภาพรวมระดับระบบใหญ่)
| สกิล | ใช้ทำอะไร |
| :--- | :--- |
| `fm27-tactical-engineer` | ออกแบบและวิเคราะห์แผน Dual-Phase (IP `40` + OOP `39` บทบาท), เช็กสมดุล 5 ข้อ, คุม Tactical Effectiveness (`50/25/15/10`) และ Complexity (`60/30/10`) |
| `fm27-match-engine-analyst` | วิเคราะห์ Match Engine `27.2.x`, โมเดล xG `27_1_0_47`, เมต้าค่าพลัง, ตีความสถิติแข่ง (`xGD/90`, `xG/Shot`) และเปรียบเทียบ CSV 20 นัด |
| `fm27-modding-engineer` | ทำ/ซ่อมม็อด Editor 27 (`.fmf` / Advanced Rules), แพ็กกราฟิก `config.xml`, BepInEx 6 IL2CPP, ระบบสำรองและ Rollback ปลอดภัย |
| `fm27-skin-ui-engineer` | สร้างสกิน Unity 6 UI Toolkit (`skin.json` + `main.uss`), แก้ปัญหาฟอนต์/สเกล 1080p–4K และตรวจ `CRC Mismatch` ใน `Player.log` |
| `fm27-research-analyst` | วิจัยแพตช์ใหม่, จัดระดับหลักฐาน (`VERIFIED` → `UNKNOWN`), ป้องกันการปนข้อมูลจาก FM24/FM26 |

#### Micro Skills (สกิลเฉพาะจุด ทำงานเร็วและแม่น)
| สกิล | ใช้ทำอะไร |
| :--- | :--- |
| `fm27-in-match-adjuster` | แก้เกมสดระหว่างแข่ง: ความล้าหลังนาที 60, ปิดเกมนำ 1–0, เจาะรถบัส, โดนใบแดง, อุดริมเส้นรั่ว |
| `fm27-set-piece-designer` | ออกแบบลูกเตะมุม/ฟรีคิก/ทุ่มไกล ตามเกณฑ์ส่วนสูงจริงจาก `tables.fmf` (`≥189 ซม.` / `≥195 ซม.`) |
| `fm27-squad-recruiter` | คัดตัว/สเก๊าต์แบบ Dual-Phase (IP+OOP), เช็กเมต้าความเร็ว/ส่วนสูง, แผนพัฒนาดาวรุ่ง, เพดานค่าเหนื่อยและกฎลงทะเบียน |
| `fm27-crash-triage` | แกะ `Player.log`, `com.unity.addressables` และ `BepInEx\LogOutput.log` หาต้นเหตุเกมเด้ง/CRC Mismatch ในรอบเดียว |
| `fm27-graphics-fixer` | สแกน สำรอง และซ่อม `config.xml` ที่พัง เติม `preload="false"` และตรวจ ID ซ้ำในแพ็กกราฟิก |

### สิ่งที่รวมอยู่ใน Repo
- **`skills/`**: สกิล FM27 ผ่านการทดสอบ TDD ครบ 10 ตัว (`SKILL.md`)
- **`rules/`** และ **`AGENTS.md`**: กฎควบคุมคุณภาพ 7 ข้อ (หลักฐานมาก่อน, อ้างอิงเวอร์ชันแพตช์, ความปลอดภัยม็อด ฯลฯ)
- **`workflows/`**: คู่มือขั้นตอนงานซ้ำ 9 ชุด
- **`references/`**: เอกสารวิจัยเชิงเทคนิค FM27 `27.2.1` แยกหมวดชัดเจน
- **`tools/`**: เครื่องมือ Python 3 ไม่ต้องลงแพ็กเกจเสริม 5 ตัว (`audit_fm27_logs.py`, `validate_config_xml.py`, `fm27_mod_guard.py`, `inspect_fm27_assets.py`, `analyze_tactics.py`) + โครงสกิน USS (`uss-skin-starter/`)

---

## Disclaimer & License / ข้อสงวนสิทธิ์และสัญญาอนุญาต
- Unofficial community research & tooling — not affiliated with Sports Interactive or SEGA. / โปรเจกต์วิจัยและเครื่องมือจากชุมชน ไม่มีความเกี่ยวข้องอย่างเป็นทางการกับ Sports Interactive หรือ SEGA
- No copyrighted game binaries, `.bundle`, `.fmf`, or `.lnc` files are included. / ไม่มีไฟล์เกมหรือไฟล์ม็อดที่มีลิขสิทธิ์รวมอยู่ใน Repo นี้
- Licensed under the [MIT License](LICENSE).
