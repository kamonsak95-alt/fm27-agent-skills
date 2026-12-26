# Round 9 | คำสั่ง การฝึกซ้อม โครงสร้าง UI และการตรวจ CRC

ตรวจ 2026-12-26 เวลาไทย • FM27 27.2.1+2536568 • Unity 6000.3.18f1-custom2 • [ทะเบียน LOC-13 ถึง LOC-16 และ WEB-09](../sources/source-registry.md)

ต่อจาก [Round 8](round-08-evidence.md) โดยตรวจ binding และชนิดข้อมูลที่ถอดจากไฟล์จริง สถานะ VERIFIED จำกัดที่ข้อมูลสถิตหรือเหตุการณ์ใน log ของเครื่องนี้ ไม่รับรองการทำงานในทุกเซฟ

## GAP-13 | แยก OI รายคนออกจากคำสั่งประจำตำแหน่ง

**VERIFIED • LOC-13** ใน gameworld พบองค์ประกอบต่อไปนี้ ตัวเลขเป็น PathID แบบ signed ภายใน bundle นี้เท่านั้น ค่า m_path เป็นชื่อที่ UI อ้างถึง ห้ามใช้เป็นชื่อ API โดยอัตโนมัติ

|องค์ประกอบ|PathID|m_path ที่ตรวจพบ|
|---|---:|---|
|OppositionInstructionsPersonalisedInstructionsToggleCell|5596224709707505710|binding.Index, binding.Position, Tactic.OppositionPlayerPersonalisedInstructionsUsed|
|TacticalTweakInstructionRow|−5105227901548461407|isteamtweak, row.ID, tactic.SelectedPlayerInstruction, tactic.SelectedTeamInstructionOption|
|TacticalTweakSwapWingsPlayerRow|2091683031209867991|row.Player.name|

**VERIFIED • LOC-14** english.ltc ตำแหน่ง 22059510 มีคำอธิบายสลับรายคนกับตำแหน่ง ส่วน 22059578, 22059656 และ 22059718 มีข้อความยกเลิก ถามว่าจะใช้การปรับหลังเกิดประตูหรือไม่ และยืนยัน ตามลำดับ ความใกล้กันของ offset ไม่พิสูจน์ว่าข้อความใช้ร่วมกันทุกครั้ง

**UNKNOWN** การสืบทอด OI เมื่อสลับปีกหรือเปลี่ยนตัว ลำดับ Trait/PI/TI การผูก urgency กับค่าจริง และสิทธิ์ตั้งรายคนแต่ละแดนลูกทุ่มในเซฟ

**HYPOTHESIS • วิธีทดสอบ** จดตัวผู้เล่น ช่องตำแหน่ง สถานะสวิตช์และค่าคำสั่งก่อนและหลังสลับปีก คงคู่แข่งคนเดิมแล้วแยกการเปลี่ยนตัวเป็นอีกกรณี เก็บสถานะคำสั่งที่รอยืนยันเมื่อเกิดประตูแยกจากคำสั่งที่ใช้แล้ว ตรวจผล UI ก่อนวัดประสิทธิภาพตาม GAP-08 ตรวจ XI ทั้ง IP/OOP ทั้งความกว้างและ half-space ตัวซ้อน stopper ตัวซ้อนการเพรส outlet ไม่เกิน 2 และ rest defence 3+1, 3+2 หรือ 2+3 คุมตัวแปรเดียวอย่างน้อย 20 นัดต่อชุด รายงาน CA tier, Tactical Effectiveness, xGD/90, xG/Shot, shots faced inside box และ GA นาที 70–90

## GAP-14 | Individual Development อยู่ช่องไหน

**VERIFIED • LOC-14** นับชื่อ Individual Development แบบตรงตัวในทุกวันของแต่ละ template ไม่รวม day_type และไม่รวมสองชุดเข้าด้วยกัน

|ไฟล์ใน training.fmf|จำนวนแผน|ไม่มีเลย|พบเฉพาะ extra|session1 / session2 / extra (จำนวนคาบ)|รวมคาบ|
|---|---:|---:|---:|---:|---:|
|training_schedule_templates.jsb|99|27|21|18 / 54 / 67|139|
|training_schedule_templates_fmc.jsb|56|15|3|27 / 40 / 25|92|

ในชุดหลักมี 72 แผนที่พบคาบนี้ หากอ่านแค่สองช่องแรกจะพลาด 21 จาก 72 แผนทั้งหมด และนับตก 67 จาก 139 คาบเมื่อรวมแผนที่มีหลายช่องด้วย จำนวนแผนเรียงตามจำนวนคาบ 0 ถึง 4 คือ 27, 25, 29, 16, 2 ตัวเลขนี้อธิบายไฟล์ต้นแบบ ไม่บอกว่าเซฟใช้งานแผนใด

**VERIFIED • LOC-13/14** PlayerIndividualTrainingFocusDropdownRow (1565228166364056103) อ้าง AdditionalFocus.IndividualTrainingType.Name และ binding.team.TeamTraining ส่วน MentoringGroupPlayersRow (3797442890441321969) อ้าง mentoringgroup.Players และ MentoringGroupRelationshipContent (−7706648668055490048) อ้าง selectedmentoringgroup.Players ข้อความ english.ltc ที่ 20389233 กล่าวถึงการฝึก focus ถึงเพดาน และ 20389437 กับ 20389587 ระบุ attribute เป้าหมาย

**UNKNOWN** ไม่มีหลักฐานว่าเพดาน focus คือ PA เต็ม หรือคาบที่นับได้เพิ่ม CA ตามจำนวนครั้ง ยังขาด mapping จาก dropdown ถึงการประมวลผลคาบ ความน่าจะเป็น mentoring และหน่วย injuries ควรเก็บข้อความเตือนพร้อมชื่อ attribute วันและแผนที่ใช้จริง

## GAP-15 | จากเศษข้อความสู่โครงสร้างจริง

**VERIFIED • LOC-15** ใน ui-styles_assets_default.bundle วัตถุ AlwaysAppliedStyleSheet (−1868520061851585845) มี m_Rules[5] ส่วน selector เป็น root ชนิด 4 และ m_Properties มี m_CustomName เท่ากับ `--visualiser-pitch-default-border` ที่ m_Line 760, m_Id −1 คู่ m_ValueType/valueIndex คือ 10/1, 2/306, 8/47 ยังไม่ตีความเป็นค่าสีหรือหน่วย

เศษ `__item--selected` ตรงท้าย m_Value ชนิด 3 ถึงสี่ชื่อ ได้แก่ unity-collection-view__item--selected, unity-list-view__item--selected, virtualised-list__item--selected และ nested-list__item--selected ภายในวัตถุ default กฎ 233 พบชื่อแรก กฎ 234 เพิ่ม hover และ enabled ส่วนกฎ 380 พบชื่อที่สอง จึงเลือกชื่อจาก suffix ลำพังไม่ได้

**VERIFIED • LOC-15/16** ตัวอย่างจับคู่ข้ามไฟล์แบบสถิต ใน match พบ ClubCorners (8782577771595084972) → references.RefIds ที่ rid 1001 → data.m_FullTypeName เป็น UnityEngine.UIElements.VisualElement และ m_Classes มี width-100-percent ชื่อนี้พบใน AlwaysAppliedStyleSheet กฎ 3942 และ FigmaGeneratedStyles กฎ 2997 ด้วย

**UNKNOWN** selector ชนะตัวใดตอนแสดงผลจริง รวมถึงการโหลด loose USS และตำแหน่งที่ใช้ border token ตัวอย่าง ClubCorners มาจากไฟล์ที่ถูกปฏิเสธใน log จึงห้ามอ้างว่าเกมแสดงหน้าจอนี้สำเร็จ หรือว่าเป็นไฟล์ stock

## GAP-16 | เทียบ CRC สามทาง

**VERIFIED • LOC-16** Player.log บิลด์ข้างต้น เริ่มมีข้อความ plugin เวลา 10:32:54 ไฟล์ที่อ่านขนาด 42,694 ไบต์ แก้ไขล่าสุด 10:50:08 ตารางใช้ชื่อย่อของไฟล์ใน fm_Data/StreamingAssets/aa/StandaloneWindows64

|ไฟล์|catalog.bin|คำนวณจากข้อมูลคลายแล้ว|Player.log|
|---|---|---|---|
|ui-styles_assets_default.bundle|a72315ba|a72315ba|ค่าเท่ากัน ยังไม่ยืนยัน render|
|ui-visualtreeassets_assets_gameworldvisualtreeassetpreload.bundle|9d60a1d9|9d60a1d9|ค่าเท่ากัน ยังไม่ยืนยัน render|
|ui-fonts_assets_production.bundle|6a9696c4|72c28fdc|บรรทัด 23 ปฏิเสธโหลด|
|ui-visualtreeassets_assets_matchvisualtreeassetpreload.bundle|95ee3bfb|63218f91|บรรทัด 244 ปฏิเสธโหลด|

**VERIFIED** BepInEx/LogOutput.log บรรทัด 774 พบ FMKitSwitcher รายงาน replay ส่วน 194–237 พบ Auto Training แจ้ง condition −1 และ fatigue ไม่ตอบร่วมกัน 44 บรรทัด แบ่งเป็น 11 ID คนละ 4 บรรทัด รอบแรก 11 และ Retry 1/3, 2/3, 3/3 รอบละ 11 ไม่ใช้ ID เหล่านี้ระบุตัวผู้เล่นจริง

**STRONGLY SUPPORTED** มีการผ่านเส้นทางที่เกี่ยวข้องกับ replay จากข้อความปลั๊กอินประกอบกับการพยายามโหลด match bundle **UNKNOWN** เวลาสัมพันธ์ข้าม log การเล่นจนจบ สาเหตุที่ไฟล์ต่างจาก catalog และสาเหตุของ timeout ห้ามอนุมานว่า CRC ทำให้ปลั๊กอินล้มเหลวหรือเกมล่ม ไม่ปิด GAP-16 จนมีหลักฐานโหลดผ่านหลังเข้าชมหรือเล่นแมตช์รอบใหม่

## GAP-17 | แยกเวอร์ชันที่ติดตั้งกับรุ่นที่เผยแพร่

**VERIFIED • WEB-09** ผลค้น [SI Staff, Kyle Brown, FM27 Updates](https://community.sports-interactive.com/forums/topic/614008-fm27-update-2721-changelist/) วันที่ 15 ธ.ค. ระบุ 27.2.1 และการทยอยเผยแพร่ตามแพลตฟอร์ม เป็นประกาศหัวข้อเดียวกับ WEB-08 ไม่เพิ่มน้ำหนักเสมือนเป็นผู้เผยแพร่อิสระอีกคน

**UNKNOWN** ค้น SI Community, Football Manager และ Sega ด้วย FM27 Update Changelist, 27.2.2 และ 27.2.3 หลัง 15 ธ.ค. ยังยืนยันแพตช์ถัดไปไม่ได้ ใช้ข้อความที่จัดทำดัชนีได้ การเปิด URL เดิม WEB-08 โดยตรงไม่สำเร็จ ห้ามสรุปว่าไม่มีแพตช์หรือใช้เลข Hotfix แทน build

## วิธีตรวจซ้ำโดยไม่แก้ไฟล์เกม

1. ตรวจ plugin version และ Initialize engine version ใน LOC-05 ก่อน ใช้ inspector ที่ tools/skin-inspector/inspect_fm27_assets.py กับ Python 3.14 ตามวิธี Round 8 สำหรับ english.ltc (offset เริ่มศูนย์หลังคลาย) และ fmf-jsb กับสองไฟล์ในตาราง นับ data_array → days → session1, session2, extra ตรวจผลรวมอีกทางด้วยจำนวนแผนคูณจำนวนคาบแต่ละกลุ่ม
2. ใช้ Python 3.12 และ UnityPy 1.25.2 ที่ติดตั้งแยกในแล็บ (ไม่รวมใน repository) อ่านทีละ bundle ด้วย UnityPy.load เลือก objects ชนิด MonoBehaviour แล้ว read_typetree() ตาม PathID ด้านบน ค้น m_path แบบ recursive ใน gameworld หรือ m_Rules → m_ComplexSelectors → m_Selectors → m_Parts ใน default และ references → RefIds → data ใน match ระวัง rid ไม่ใช่ PathID
3. ใช้ inspector catalog --catalog กับไฟล์ aa/catalog.bin และ --filter ชื่อไฟล์ เทียบกับค่าใน log แยก Provided และ calculated อีกทางให้เริ่ม CRC ที่ 0 วนตามลำดับ files.values() ของ BundleFile ภายใน environment เรียก zlib.crc32 กับ reader.bytes ของ SerializedFile หรือ bytes ของ stream อื่นโดยส่งผลสะสมต่อกัน default มี 2 streams ที่เหลือไฟล์ละ 1 ห้ามใช้ CRC ของไฟล์บีบอัดแทน
4. นับบรรทัด log เริ่ม 1 ก่อนจัดกลุ่มตาม ID และระดับ Retry เก็บเฉพาะผลรวม ตรวจซ้ำตามเหตุการณ์เมื่อ log หมุนเวียน การอ่านทั้งหมดทำแบบออฟไลน์โดยไม่สั่งเข้าเกม ไม่แก้ catalog และไม่เขียน bundle

## แนวทางอัปเกรด 10 สกิล | อนุมัติแล้ว

|fm27-*|สิ่งที่ควรเพิ่ม|หลักฐาน|
|---|---|---|
|tactical-engineer|บันทึก OI ตาม index และตำแหน่งแยกกันเมื่อประเมิน XI สองเฟส|LOC-13|
|in-match-adjuster|แยกคำสั่งทีม รายบุคคล และสถานะรอยืนยันหลังประตู|LOC-13/14|
|match-engine-analyst|แยกฟิลด์ที่ UI เลือกจากผลของคำสั่งในสนาม|LOC-13|
|set-piece-designer|แยกหลักฐาน ClubCorners ด้าน UI ออกจากผล routine และข้อจำกัดลูกทุ่ม|LOC-15/16|
|squad-recruiter|ตรวจ extra ด้วย และแยกเพดาน attribute จาก PA|LOC-14|
|skin-ui-engineer|ตรวจ selector เต็มพร้อม pseudo-state และ rid ของโหนดก่อนเสนอ USS|LOC-15|
|modding-engineer|แยก PathID, rid และ m_path พร้อมตรวจบิลด์ก่อนใช้|LOC-13/15|
|graphics-fixer|เทียบ CRC ของข้อมูลคลายแล้วกับ catalog และ log รายไฟล์|LOC-16|
|crash-triage|รวม retry ต่อ ID แยก replay marker จากหลักฐาน crash|LOC-16|
|research-analyst|รวมประกาศซ้ำตามผู้เขียน วันที่ รุ่นและแพลตฟอร์ม|WEB-09|
