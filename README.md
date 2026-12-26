# FM27 Agent Skills

[English](#english) · [ภาษาไทย](#thai) · [Round 10](references/game-mechanics/round-10-evidence.md) · [MIT](LICENSE)

**FM27 `27.2.1+2536568` · Unity `6000.3.18f1-custom2` · 2026-12-26**

<a id="english"></a>
## English

![FM27 Agent Skills — 14 skills for Football Manager 27 in Codex and Antigravity](assets/fm27-en.png)

Fourteen [Agent Skills](https://agentskills.io/) for Football Manager 2027. Use them with Codex, Antigravity or another compatible agent to review tactics, plan player development and investigate mod issues. Bring a screenshot, match CSV or log from your own save.

### Quick start

With Node.js and npm installed, pick one option from the [Skills CLI](https://github.com/vercel-labs/skills) examples below.

```bash
# Install all fourteen skills globally
npx skills add kamonsak95-alt/fm27-agent-skills --skill "*" -g -y

# Or install only the tactical engineer
npx skills add kamonsak95-alt/fm27-agent-skills --skill fm27-tactical-engineer -g -y
```

**For the full research library**, clone the repository and open its root in your agent. A skills-only installation may omit the linked references, rules and Python tools.

```bash
git clone https://github.com/kamonsak95-alt/fm27-agent-skills.git
```

**Try this with a tactics screenshot**

> Use fm27-tactical-engineer. My right winger cuts inside and we concede counters down that flank. Who holds the width in possession and who covers after we lose the ball? Suggest one change and explain how to test it.

### Choose a skill

| Skill | When to use it |
| --- | --- |
| [`fm27-tactical-engineer`](skills/fm27-tactical-engineer/SKILL.md) | Build an XI for both phases. Check width, pressing cover and rest defence. |
| [`fm27-match-engine-analyst`](skills/fm27-match-engine-analyst/SKILL.md) | Compare match CSVs using xGD/90, xG per shot and late goals conceded. |
| [`fm27-modding-engineer`](skills/fm27-modding-engineer/SKILL.md) | Plan Editor changes and BepInEx compatibility checks with a rollback plan. |
| [`fm27-skin-ui-engineer`](skills/fm27-skin-ui-engineer/SKILL.md) | Trace USS selectors to UI elements and investigate font and layout issues. |
| [`fm27-research-analyst`](skills/fm27-research-analyst/SKILL.md) | Check patch claims against game files and dated announcements. |
| [`fm27-in-match-adjuster`](skills/fm27-in-match-adjuster/SKILL.md) | Recheck opposition instructions after a position swap and track pending tweaks. |
| [`fm27-set-piece-designer`](skills/fm27-set-piece-designer/SKILL.md) | Design and test corners, free kicks and throw-ins by zone. |
| [`fm27-squad-recruiter`](skills/fm27-squad-recruiter/SKILL.md) | Assess role fit, wages and development plans across all three training slots. |
| [`fm27-crash-triage`](skills/fm27-crash-triage/SKILL.md) | Read Unity and BepInEx logs. Separate repeated warnings from crash evidence. |
| [`fm27-graphics-fixer`](skills/fm27-graphics-fixer/SKILL.md) | Check missing images, duplicate XML mappings and bundle CRC mismatches. |
| [`fm27-training-specialist`](skills/fm27-training-specialist/SKILL.md) | Training and development |
| [`fm27-transfer-negotiator`](skills/fm27-transfer-negotiator/SKILL.md) | Transfers and contracts |
| [`fm27-man-management`](skills/fm27-man-management/SKILL.md) | Dressing room and promises |
| [`fm27-editor-specialist`](skills/fm27-editor-specialist/SKILL.md) | Editor and registration rules |

### Round 10

Four new specialists cover schedules, contracts, player conversations and registration. Try asking which players a club can register after a transfer, or compare two offers with different sell-on terms. The CSV analyzer supports actual match duration and shots faced inside the box.

[Field guide and Man Utd example](references/game-mechanics/round-10-evidence.md) · [SI updates](references/game-mechanics/round-10-official.md) · [Training](references/player-development/round-10-development.md) · [Tactics studies](references/tactics/round-10-experiments.md) (Thai reports)

### What changed in Round 9

- **Opposition instructions** — The UI stores separate player and position fields. Which instruction takes priority after a swap remains `UNKNOWN`.
- **Training** — 21 of 99 main templates schedule Individual Development only in the Extra slot. Check all three slots before concluding a plan has none.
- **UI diagnostics** — Four class names share the suffix `__item--selected`. Check the full selector and the target element. For bundle errors, compare the catalog CRC, decompressed data and `Player.log` after a match or replay.

Read [Round 8](references/game-mechanics/round-08-evidence.md) and [Round 9](references/game-mechanics/round-09-evidence.md) for methods and limits. Both reports are in Thai. The [source registry](references/sources/source-registry.md) lists the evidence.

### Evidence and safety

`VERIFIED` applies only to the observation described. Other labels are `STRONGLY SUPPORTED`, `EXPERIMENTAL`, `HYPOTHESIS` and `UNKNOWN`. Untested tactics start as hypotheses. For comparisons, change one variable and use at least 20 matches per group. [Testing guide](references/experiments/tactical-testing-framework.md)

Treat game files and Documents as read-only by default. Require approval, a timestamped backup and a rollback plan before changing live files. Remove personal details before sharing logs.

Browse [7 rules](rules/), [9 workflows](workflows/) and [5 Python tools plus a USS starter](tools/). The [asset inspector](tools/skin-inspector/inspect_fm27_assets.py) uses Python 3.14+ for Zstandard decoding. The starter is experimental.

Unofficial community project, independent of Sports Interactive and SEGA. No game binaries are bundled. [MIT License](LICENSE)

---

<a id="thai"></a>
## ภาษาไทย

![FM27 Agent Skills — 14 สกิลสำหรับ Football Manager 27 บน Codex และ Antigravity](assets/fm27-th.png)

ชุด [Agent Skills](https://agentskills.io/) 14 ตัวสำหรับ Football Manager 2027 ใช้กับ Codex, Antigravity หรือผู้ช่วยที่รองรับมาตรฐานเดียวกัน เพื่อวิเคราะห์แผน วางแนวทางพัฒนานักเตะ และหาสาเหตุปัญหาม็อด เริ่มได้จากภาพหน้าจอ ไฟล์สถิติ CSV หรือ log จากเซฟของคุณ

### เริ่มใช้งาน

ติดตั้ง Node.js และ npm แล้วเลือกใช้คำสั่ง [Skills CLI](https://github.com/vercel-labs/skills) ข้อใดข้อหนึ่งด้านล่าง

```bash
# ติดตั้งทั้ง 14 สกิลสำหรับทุกโปรเจกต์
npx skills add kamonsak95-alt/fm27-agent-skills --skill "*" -g -y

# หรือเลือกติดตั้งเฉพาะสกิลวางแผนการเล่น
npx skills add kamonsak95-alt/fm27-agent-skills --skill fm27-tactical-engineer -g -y
```

**หากต้องการใช้เอกสารวิจัยครบชุด** ให้โคลน repo แล้วเปิดโฟลเดอร์หลักในแอป เพราะการติดตั้งเฉพาะสกิลอาจไม่รวมเอกสารอ้างอิง กฎ และเครื่องมือ Python

```bash
git clone https://github.com/kamonsak95-alt/fm27-agent-skills.git
```

**ลองแนบภาพหน้าแทคติกแล้วถามแบบนี้**

> ใช้ fm27-tactical-engineer ช่วยดูแผนนี้หน่อย ปีกขวาชอบตัดเข้าในแล้วทีมโดนสวนฝั่งนั้นบ่อย ตอนมีบอลใครควรยืนกว้าง แล้วตอนเสียบอลใครคอยซ้อน ขอปรับแค่จุดเดียวพร้อมวิธีวัดผล

### เลือกสกิลตามงาน

| สกิล | ใช้ทำอะไร |
| --- | --- |
| [`fm27-tactical-engineer`](skills/fm27-tactical-engineer/SKILL.md) | จัด 11 ตัวจริงทั้งตอนมีบอลและไม่มีบอล ตรวจความกว้าง ตัวซ้อนเมื่อเพรส และแนวรับกันสวน |
| [`fm27-match-engine-analyst`](skills/fm27-match-engine-analyst/SKILL.md) | เทียบ CSV ด้วยผลต่าง xG ต่อ 90 นาที คุณภาพโอกาสยิง และประตูที่เสียท้ายเกม |
| [`fm27-modding-engineer`](skills/fm27-modding-engineer/SKILL.md) | วางแผนแก้ฐานข้อมูลด้วย Editor ตรวจความเข้ากันได้ของ BepInEx และเตรียมวิธีย้อนกลับ |
| [`fm27-skin-ui-engineer`](skills/fm27-skin-ui-engineer/SKILL.md) | ตามหาองค์ประกอบหน้าจอจากชื่อคลาส USS และตรวจปัญหาฟอนต์กับการจัดวาง |
| [`fm27-research-analyst`](skills/fm27-research-analyst/SKILL.md) | ตรวจข้ออ้างเกี่ยวกับแพตช์จากไฟล์เกมและประกาศที่ระบุวันที่ |
| [`fm27-in-match-adjuster`](skills/fm27-in-match-adjuster/SKILL.md) | ทบทวนคำสั่งรับมือคู่แข่งหลังสลับตำแหน่ง และเช็กการปรับเกมที่รอยืนยัน |
| [`fm27-set-piece-designer`](skills/fm27-set-piece-designer/SKILL.md) | ออกแบบและทดสอบลูกเตะมุม ฟรีคิก และลูกทุ่มแยกตามพื้นที่ |
| [`fm27-squad-recruiter`](skills/fm27-squad-recruiter/SKILL.md) | ประเมินความเหมาะกับบทบาท ค่าเหนื่อย และแผนพัฒนาจากทั้งสามช่องซ้อม |
| [`fm27-crash-triage`](skills/fm27-crash-triage/SKILL.md) | อ่าน log ของ Unity และ BepInEx แยกคำเตือนซ้ำออกจากหลักฐานเกมล่ม |
| [`fm27-graphics-fixer`](skills/fm27-graphics-fixer/SKILL.md) | ตรวจภาพหาย การจับคู่ ID ซ้ำใน XML และค่า CRC ของ bundle ที่ไม่ตรงกัน |
| [`fm27-training-specialist`](skills/fm27-training-specialist/SKILL.md) | จัดซ้อม พัฒนาเยาวชน และตรวจความพร้อม |
| [`fm27-transfer-negotiator`](skills/fm27-transfer-negotiator/SKILL.md) | เปรียบเทียบดีล ค่าเหนื่อย และเงื่อนไขสัญญา |
| [`fm27-man-management`](skills/fm27-man-management/SKILL.md) | จัดการคำสัญญา เวลาลงสนาม และขวัญกำลังใจ |
| [`fm27-editor-specialist`](skills/fm27-editor-specialist/SKILL.md) | ตรวจ Editor กฎลงทะเบียนและใบอนุญาต |

### Round 10 เพิ่มอะไร

เพิ่มผู้ช่วยเฉพาะทาง 4 ตัว ลองถามว่าซื้อนักเตะแล้วลงทะเบียนได้หรือยัง หรือให้เทียบสองดีลที่คิดส่วนแบ่งขายต่อต่างกัน เครื่องมือ CSV รองรับนาทีแข่งจริงและจำนวนลูกยิงที่เสียในกรอบแล้ว

[หลักฐานและกรณี Man Utd](references/game-mechanics/round-10-evidence.md) · [ประกาศทางการ](references/game-mechanics/round-10-official.md) · [ตารางซ้อม](references/player-development/round-10-development.md) · [งานทดลองแทคติก](references/tactics/round-10-experiments.md)

### Round 9 พบอะไรเพิ่ม

- **คำสั่งรับมือคู่แข่ง** — หน้าจอมีช่องข้อมูลแยกผู้เล่นกับตำแหน่ง แต่ยังไม่ทราบว่าคำสั่งใดมีผลก่อนเมื่อสลับตำแหน่ง (`UNKNOWN`)
- **การฝึกซ้อม** — 21 จาก 99 แผนหลักมีคาบ Individual Development เฉพาะช่อง Extra จึงควรดูให้ครบสามช่องก่อนสรุปว่าไม่มีคาบพัฒนารายบุคคล
- **การตรวจหน้าจอเกม** — มีชื่อคลาส 4 ชื่อที่ลงท้ายด้วย `__item--selected` ต้องตรวจชื่อเต็มและองค์ประกอบที่ใช้ หากพบปัญหา bundle ให้เทียบ CRC ใน catalog กับข้อมูลหลังคลายไฟล์และ `Player.log` หลังเข้าแมตช์หรือดูรีเพลย์

อ่านวิธีตรวจและข้อจำกัดใน [Round 8](references/game-mechanics/round-08-evidence.md) และ [Round 9](references/game-mechanics/round-09-evidence.md) พร้อม [ทะเบียนแหล่งข้อมูล](references/sources/source-registry.md)

### หลักฐานและความปลอดภัย

`VERIFIED` ยืนยันเฉพาะสิ่งที่ตรวจพบ ส่วนระดับอื่นคือ `STRONGLY SUPPORTED`, `EXPERIMENTAL`, `HYPOTHESIS` และ `UNKNOWN` แผนที่ยังไม่ได้ทดลองถือเป็นสมมติฐาน เมื่อเปรียบเทียบให้เปลี่ยนทีละตัวแปรและเก็บอย่างน้อยกลุ่มละ 20 นัด ดู [คู่มือทดสอบ](references/experiments/tactical-testing-framework.md)

เริ่มจากอ่านไฟล์เกมและ Documents เท่านั้น ก่อนแก้ไฟล์จริงต้องได้รับอนุญาต สำรองไฟล์พร้อมวันเวลา และเตรียมวิธีย้อนกลับ ลบข้อมูลส่วนตัวก่อนแชร์ log

อ่าน [กฎ 7 ข้อ](rules/), [คู่มือทำงาน 9 ชุด](workflows/) และ [เครื่องมือ Python 5 ตัวพร้อมตัวอย่าง USS](tools/) โดย [ตัวตรวจไฟล์เกม](tools/skin-inspector/inspect_fm27_assets.py) ใช้ Python 3.14 ขึ้นไปสำหรับคลายข้อมูล Zstandard ส่วนตัวอย่าง USS ยังอยู่ในขั้นทดลอง

โครงการชุมชนอิสระ ไม่มีความเกี่ยวข้องอย่างเป็นทางการกับ Sports Interactive หรือ SEGA และไม่มีไฟล์ไบนารีของเกมรวมอยู่ด้วย [สัญญาอนุญาต MIT](LICENSE)
