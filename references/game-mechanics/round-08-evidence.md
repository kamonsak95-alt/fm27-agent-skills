# รอบ 8 | ตรวจคำสั่งในเกมและข้อมูลฝึกซ้อม

ตรวจล่าสุด 2026-12-26 เวลาไทย • FM27 27.2.1+2536568 • Unity 6000.3.18f1-custom2 • แหล่ง LOC-10 ถึง LOC-12 และ WEB-08 ใน [ทะเบียน](../sources/source-registry.md)

VERIFIED ในตารางหมายถึงข้อมูลที่อ่านพบในไฟล์เท่านั้น ข้อความภาษาอังกฤษอาจรวมข้อความเก่า ยังไม่ได้ทดสอบการแสดงผลในเซฟหรือการตัดสินใจของ Match Engine

## คำสั่งและบทบาท | LOC-10

ตำแหน่งเป็น byte offset ฐานสิบ เริ่มที่ 0 ใน english.ltc หลังคลายข้อมูล

|หลักฐาน VERIFIED|ข้อสรุปที่ใช้ได้|ขอบเขต|
|---|---|---|
|18870690, 17013488, 17013564|สารานุกรมอธิบายว่าการใช้ Trait ขึ้นกับสถานการณ์ และให้ตรวจความเข้ากันกับคำสั่งทีมและรายคน มีข้อความประเมินทั้งเหมาะและไม่เหมาะกับบทบาท|UNKNOWN ลำดับชนะกันระหว่าง Trait, PI, TI และบทบาท IP/OOP จึงยังใช้ COM-07 ยืนยันว่า Trait override เสมอไม่ได้|
|3928030, 7285|พบชื่อ Cuts Inside From Both Wings และ Comes Deep To Get Ball|UNKNOWN ความถี่และผลต่อการยืนตำแหน่งจริง|
|18910769, 356722, 6172362, 6172386|คำอธิบาย OI กล่าวถึงเป้าหมายรายคน ตามตำแหน่ง และแบบผสม พบ Show Onto Foot ซ้ายและขวา|UNKNOWN ถ้าคำสั่งซ้อนกัน หรือเป้าหมายสลับฝั่ง เกมเลือกชุดใด|
|19592786, 19592863|ข้อความห้ามตั้งคำสั่งรายบุคคลสำหรับลูกทุ่มแดนกลาง และสำหรับฝ่ายครองบอลที่ทุ่มในแดนรับตนเอง|อย่าขยายข้อห้ามไปทุกโซน ทุกฝ่าย หรือคำสั่งระดับทีม|
|11794010, 19302819|พบ Wide Free Kick Routines และข้อความเสนอให้เพิ่ม tempo กับ urgency เพื่อไล่ผล|UNKNOWN การผูกข้อความกับปุ่ม PlayWithMoreUrgency หรือค่าที่ปุ่มเปลี่ยน เกณฑ์ 13/14 ในคู่มือเดิมเป็น HYPOTHESIS|
|21483484, 16831572|ข้อความระบุให้วางคาบ Individual ในตารางทีมสำหรับงานเพิ่มเติมนอกเหนือจากตำแหน่งและบทบาทพื้นฐาน และมีรายงานรายเดือนที่บุคลิกได้รับทั้งอิทธิพลบวกและลบพร้อมกัน|UNKNOWN ความน่าจะเป็นของการส่งต่อ Trait และอัตรา CA/PA|

### แผนตรวจในเซฟ | HYPOTHESIS

- เทียบปีกที่มี Cuts Inside กับหน้าที่รักษาความกว้าง IP และแบบมี WingBack เติมกว้าง คง OPTrackingWinger เดิม วัดจำนวนครั้งรับบอลริมเส้น การเข้า half-space และช่องว่างเมื่อเสียบอล การเปลี่ยนแบ็กทดสอบผลของแบ็กภายใต้ Trait เดิม ยังแยกเหตุจาก Trait ไม่ได้
- ตรวจ XI สองเฟสทุกครั้ง ทั้งคู่ริมเส้น ตัวซ้อนกลางหลัง stopper ตัวคุมพื้นที่หลังตัวเพรส outlet ไม่เกินสอง และ rest defence 3+1, 3+2 หรือ 2+3 ตามเกณฑ์โครงการ
- ตั้ง OI บังคับเท้าข้างเดียวกับเป้าหมายรายคน จดหน้าจอก่อนและหลังสลับตำแหน่ง แล้วเทียบกับการตั้งตามตำแหน่งแยกชุด ทดสอบ urgency แยกอีกชุด ณ นาทีและสถานะสกอร์เดียวกัน ห้ามเปลี่ยน mentality พร้อมกัน
- แยกฟรีคิกด้านกว้างจากลูกยิงตรง คงผู้เตะ เปลี่ยนเฉพาะจุดส่ง บันทึกสัมผัสแรกของทีม โอกาสยิงและโดนสวนต่อครั้ง ตรวจหน้าจอลูกทุ่มทั้งสามแดนแยกฝ่าย
- ใช้ขั้นต่ำ 20 นัดต่อชุด บันทึกระดับ CA ทีมและ Tactical Effectiveness พร้อม xGD/90, xG/Shot, Shots Faced Inside Box และ GA นาที 70–90 ยังไม่มีผลจริง (GAP-08)

## ค่าดิบรายคาบ | LOC-11 • VERIFIED

training.fmf → training_sessions.jsb → data_array คอลัมน์สุดท้ายเป็น max_sessions_per_week ของแถว ยังมีข้อจำกัดระดับหมวด

|name|condition|fatigue|injuries|sharpness|สูงสุด|
|---|---:|---:|---:|---:|---:|
|Corners|−1|0|−1|2|1|
|Free Kicks|−1|0|−1|2|1|
|Individual Development|−1|−1|−1|0|7|
|Rest|3|1|0|−3|21|
|Recovery|1|2|1|−2|7|
|Light Conditioning|−1|−1|−2|−1|7|
|Conditioning|−3|−2|−2|−1|7|
|Heavy Conditioning|−3|−3|−2|−1|7|
|Rest (IM)|0|0|0|0|21|
|Recovery (IM)|0|0|0|0|7|

VERIFIED ระหว่าง Conditioning กับ Heavy Conditioning ต่างเฉพาะ fatigue ในห้าคอลัมน์นี้ ห้ามรวมแถว IM กับแถวปกติ UNKNOWN หน่วย เครื่องหมายในสูตรจริง ผลสะสม อัตราบาดเจ็บ และตารางที่เหมาะที่สุด การจับคู่คำว่า Individual กับ Individual Development โดยตรงยังเป็น HYPOTHESIS

HYPOTHESIS สำหรับสัปดาห์หนึ่งนัด เทียบ Rest กับ Recovery วันถัดจากแข่งโดยคงนาทีลงเล่นและคาบอื่น แยกสัปดาห์สองนัด บันทึกสภาพก่อนและหลัง 24/48 ชั่วโมง ความคม และวันเจ็บต่อ 1,000 ชั่วโมงสัมผัสการฝึกหรือแข่งขัน แยกประเภทกิจกรรม เปรียบเทียบ Focus เป็นอีกการทดลองโดยคุมอายุ โค้ช นาทีและกลุ่ม mentoring ตรวจรายเดือน แยกค่าพลังที่เห็นจาก CA/PA ที่ไม่มีข้อมูล

## สกินและการอ่าน log | LOC-12

- VERIFIED ใน fm_Data/StreamingAssets/aa/StandaloneWindows64 พบ ui-styles_assets_default.bundle หัว UnityFS v8 และข้อความดิบที่ 94025 คือ --visualiser-pitch-default-border ที่ 116530 คือ __item--selected อาจเป็นเพียงส่วนของชื่อในข้อมูลบีบอัด UNKNOWN selector เต็ม ชนิด token และโหนด UXML ที่ใช้จริง ห้ามนำ fragment ไปทำกฎ USS ก่อนตรวจ StyleSheet และ VisualTreeAsset ที่ deserialize แล้ว ไม่พบโฟลเดอร์ skins ที่ LOC-03 ขณะตรวจ จึงยังยืนยันการโหลด main.uss ที่เครื่องนี้ไม่ได้
- VERIFIED Player.log รอบที่มีเวลา 10:32:54 +07 ยืนยัน plugin build และ Unity พบ CRC ของ ui-fonts_assets_production.bundle ที่คาด 6a9696c4 แต่คำนวณได้ 72c28fdc เก็บผลเดิม GAP-11 ไว้ตามเวลาที่ตรวจ UNKNOWN สถานะหลังเข้าแมตช์หรือ replay และสาเหตุของความต่าง
- VERIFIED LogOutput.log ระบุ BepInEx 6.0.0-be.785 x64 พบ HarmonyX ReflectionTypeLoadException ที่ UnityEngine.CoreModule และ FM27 Auto Training รายงาน condition −1 นอกช่วงที่ปลั๊กอินคาด 0–100 และ fatigue ไม่มีคำตอบใน 3 วินาที มี Retry 3/3 ด้วย UNKNOWN ความเกี่ยวข้องระหว่างสองอาการและสถานะจริงของผู้เล่น
- ข้อเสนอด้านความปลอดภัยสำหรับต้นแบบ IL2CPP ให้ตรวจชนิดและสมาชิกที่ต้องใช้บนบิลด์เดียวกันก่อนเปิดส่วนเสริม หากโหลดชนิดไม่ได้หรือค่าไม่ครบ ให้ข้ามรายการและบันทึกสาเหตุ ห้ามใช้ −1 หรือ timeout เป็นศูนย์หรือสั่งซ้อมอัตโนมัติ ยังไม่มีการทดสอบปลั๊กอินใหม่

## วิธีทำซ้ำแบบอ่านอย่างเดียว

1. ตรวจ Initialize engine version และ Football Manager 27 plugin version ที่ LOC-05 ก่อน ใช้ Python 3.14 จากรากแล็บ และแทน GAME ด้วย LOC-01
2. เรียก python -B tools/skin-inspector/inspect_fm27_assets.py fmf-jsb "GAME/data/game_simulation/training.fmf" training_sessions.jsb แล้วกรอง name ตามตาราง
3. ใช้ parse_fmf_toc ของ inspector กับ languages.fmf ในโฟลเดอร์เดียวกัน เลือก path ลงท้าย english.ltc อ่าน csz ไบต์จาก 26 + offset คลาย Zstandard หากขึ้นต้น 28 b5 2f fd ตรวจ ASCII รอบตำแหน่งที่ให้ไว้ ขนาดหลังคลาย 23,774,738 ไบต์
4. ใช้ rg -abo กับข้อความดิบสองรายการใน bundle ข้างต้น ค้น CRC Mismatch ใน LOC-05 และ ReflectionTypeLoadException กับ out of range ใน LOC-08 ไฟล์ log หมุนเวียนได้ ต้องตรวจซ้ำหลังเข้าแมตช์ก่อนสรุป runtime

## ติดตามแพตช์ | WEB-08

VERIFIED [SI changelist 15 ธันวาคม](https://community.sports-interactive.com/forums/topic/614023-fm27-update-2721-changelist/) ระบุ 27.2.1 และการแก้ Instant Result ส่วน [กระทู้ SI](https://community.sports-interactive.com/forums/topic/613933-details-on-upcoming-minor-fm27-update/) มีผู้ใช้กล่าวถึง 27.2.2 (HYPOTHESIS) สถานะรุ่นถัดไป UNKNOWN จากการค้นครั้งนี้ ไม่ย้ายฐานเวอร์ชัน

## แนวทางสำหรับ 10 สกิล | อนุมัติแล้ว

ปรับสกิลตามหลักฐาน VERIFIED ตามขอบเขตข้างต้น ผลแทคติกยังเป็น HYPOTHESIS

|สกิล fm27-|สิ่งที่จะเพิ่ม|หลักฐาน|
|---|---|---|
|tactical-engineer|ตรวจ Trait คู่กับ PI/TI ทั้งสองเฟสและตัวรักษาความกว้าง|LOC-10 @18870690|
|match-engine-analyst|แยกคำประเมินความเหมาะกับบทบาทออกจากข้ออ้างว่า Trait ชนะคำสั่งเสมอ|LOC-10 @17013488|
|in-match-adjuster|จด OI รายคนและตำแหน่งหลังสลับฝั่ง แยกการทดลอง urgency|LOC-10 @18910769, 19302819|
|set-piece-designer|ตรวจโซนลูกทุ่มก่อนให้คำสั่งรายคน แยกฟรีคิกริมเส้นและเพดานคาบ|LOC-10 @19592786, 19592863, 11794010 และ LOC-11|
|squad-recruiter|ตรวจตารางรองรับ Focus และทบทวนอิทธิพล mentoring ทั้งสองด้าน|LOC-10 @21483484, 16831572|
|skin-ui-engineer|ยืนยัน selector จากโครงสร้างที่ถอดแล้วก่อนแนะนำ USS|LOC-12 @94025, 116530|
|modding-engineer|ข้ามข้อมูลปลั๊กอินที่ผิดช่วงหรือ timeout ก่อนใช้ตัดสินใจ|LOC-12 Auto Training|
|crash-triage|แยกคำเตือนโหลดชนิดจาก CRC และเหตุเกมล่ม ต้องมีเวลาและหลักฐานเชื่อมโยง|LOC-12 HarmonyX|
|graphics-fixer|แยก CRC ฟอนต์จาก XML ภาพและตรวจซ้ำหลังเข้าแมตช์|LOC-12 Player.log|
|research-analyst|บันทึก offset และแยกผู้ตอบกระทู้จากผู้ประกาศแพตช์|LOC-10 และ WEB-08|
