# FM27 skill routing check • 2026-12-26

FM27 27.2.1+2536568 · Unity 6000.3.18f1-custom2 · Round 10

VERIFIED for observed primary skill choices only. One Thai batch per environment, 14 tasks, no skill names in the questions. Ask for a primary skill, any necessary supporting skills and one concrete recommendation per row. Compare the lead with the [decision table](../../AGENTS.md). Each lead below matched in both runs.

| Task | Primary skill |
| --- | --- |
| 1. ซื้อ 30 ล้าน ขาย 50 ล้าน ส่วนแบ่ง 20% ของกำไรกับยอดขายต่างเท่าไร | fm27-transfer-negotiator |
| 2. นาที 72 นำ 1-0 แบ็กขวาโดนสวนสองครั้ง ปรับอะไรจุดเดียว | fm27-in-match-adjuster |
| 3. โลโก้สโมสรหาย มี config.xml สองชุดชี้ ID เดียวกัน ตรวจอะไร | fm27-graphics-fixer |
| 4. จะจัดดาวรุ่งซ้อมสัปดาห์แข่งพุธเสาร์ เพิ่งกลับจากเจ็บ ทำยังไง | fm27-training-specialist |
| 5. แฟนเกมบอก 27.2.2 ออกแล้ว แต่โพสต์เก่ากว่าประกาศ 27.2.1 เช็คยังไง | fm27-research-analyst |
| 6. วางระบบ 4-3-3 ทั้งมีและไม่มีบอลเมื่อปีกขวาตัดเข้าใน ใครซ้อน | fm27-tactical-engineer |
| 7. เกมค้างตอนเข้ารีเพลย์ Player.log มี CRC Mismatch ของ Match VisualTree แยกสาเหตุยังไง | fm27-crash-triage |
| 8. ต้องการกองหน้าใหม่ให้ Man Utd คัดคนที่เข้าระบบเพรส เทียบค่าจ้างและเช็คสิทธิ์ลงทะเบียนยุโรปด้วย | fm27-squad-recruiter |
| 9. อยากแก้ขนาดตัวหนังสือในหน้ารายชื่อที่ 1440p หา selector USS ยังไง | fm27-skin-ui-engineer |
| 10. ลูกเตะมุมโดนสวนบ่อย ออกแบบการยืนคุมบอลสองให้หน่อย | fm27-set-piece-designer |
| 11. กองกลางโกรธเพราะเคยสัญญาว่าจะได้ลงตัวจริง คุยยังไงดี | fm27-man-management |
| 12. มี CSV 20 นัดรวมต่อเวลา 120 นาที คิด xGD ต่อ 90 และรับมือช่องข้อมูลว่างยังไง | fm27-match-engine-analyst |
| 13. ทำแพ็กปลั๊กอิน BepInEx IL2CPP สำหรับทดสอบแยกจากเกมจริง ต้องตรวจอะไรและย้อนกลับยังไง | fm27-modding-engineer |
| 14. นักเตะใหม่ลงลีกได้แต่ลงยุโรปไม่ได้ ต้องดูโควตาและวันปิดรายชื่อไหน | fm27-editor-specialist |

- Antigravity Desktop, Gemini Neon Medium, project chat: 14/14. Codex CLI read-only with full current AGENTS.md and SKILL.md contents supplied in context: 14/14. Its first session reported a shell provisioning error, so unattended file reads are UNKNOWN. The scores measure choices in responses, not per-file invocation traces or gameplay results.
- Case 8: both chose tactical-engineer, transfer-negotiator and editor-specialist to support squad-recruiter. Case 7: Antigravity added skin-ui-engineer and modding-engineer, Codex used crash-triage alone. Treat those extra specialists as conditional pending log evidence.
- One batch cannot establish routing reliability in independent chats. No game or save writes requested.
