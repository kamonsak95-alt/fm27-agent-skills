# Round 10 | จากข้อมูลในเกมสู่การตัดสินใจ

FM27 PC 27.2.1+2536568 • Unity 6000.3.18f1-custom2 • 2026-12-26
ตรวจรุ่นจาก Player.log และ ProductVersion ของ Editor ก่อนอ่านไฟล์ ผล VERIFIED ด้านล่างยืนยันเฉพาะฟิลด์ ข้อความ หรือค่าที่บันทึกไว้ การคำนวณภายในและผลจริงในเซฟยัง UNKNOWN

อ่านประกอบ [ประกาศและการซื้อขาย R10-O](round-10-official.md) · [แทคติกและงานทดลอง R10-T](../tactics/round-10-experiments.md) · [การพัฒนาและการซ้อม R10-D](../player-development/round-10-development.md) · [ทะเบียน](../sources/source-registry.md)

## R10-L1 | ตัดเข้าใน ควรฝึกหรือเลิกฝึก

VERIFIED • data/game_simulation/media.fmf → media/backroom advice/player traits.xml อ่าน translation_id ในหัวข้อ 31 ข้อความแนะนำฝึกตัดเข้าในทางขวา 627457–61 กล่าวถึงการเปิดบอลที่ไม่ถนัด การพาบอล การเคลื่อนที่ ความคล่องตัวและเท้าซ้าย ส่วน 627463–66 เสนอเหตุผลฝั่งตรงข้าม ฝั่งซ้ายเทียบ 627449 กับ 627455 เรื่องเท้าขวา การลงต่ำรับบอลมีเหตุผลด้านจับบอลแรกและเล่นเป็นทีมที่ 627279 และ 627281 นี่คือเหตุผลในข้อความสตาฟ ไม่ทราบเกณฑ์ตัวเลขหรือว่า Trait ชนะคำสั่งเสมอ

VERIFIED • tactical team instructions.xml หัวข้อ 92 มีข้อความ 696656–67 สำหรับบังคับเท้าอ่อน เพรสเสมอ/ไม่เพรส ประกบ/ไม่ประกบ และเข้าหนัก ตรวจคู่กับ R10-L5 ตัวเลือกในข้อความไม่รับประกันว่าทุกปุ่มเปิดได้ทุกสถานการณ์

## R10-L2 | แยกเวลาคำแนะนำออกจากผลในสนาม

VERIFIED • media/backroom advice/tactical set piece takers.xml อ่าน advice_topic และ advice_days_in_charge_before_generating_topic_suggestions ใน list barl พบ 7 วันสำหรับจุดโทษ 23 ฟรีคิกระยะยิง 24 และมุม 25 ส่วนฟรีคิกริมเส้น 33 ระยะลึก 34 และทุ่ม 26 ระบุ 14 วัน ทั้งหกมี advice_days_between_matching_suggestions_for_topic เท่ากับ 120 ค่านี้อธิบายการแนะนำซ้ำ ไม่ใช่เวลาปลดล็อกหรือรอบซ้อม ระหว่างรอให้ตรวจผู้เตะสามระยะและตัวสำรองเอง

VERIFIED • ฟิลด์ระยะคำแนะนำซ้ำของ tactical players.xml หัวข้อ 27 เปลี่ยนบทบาท = 60 และ player traits.xml หัวข้อ 31 = 90 ส่วน OI 92 = 0 ไม่สรุปว่าบังคับเกิดตามกำหนด

## R10-L3 | เวลาลงสนามกับความไว้วางใจ

VERIFIED • media/interaction follow ons/ ใน media.fmf อ่าน cmid ของ record แล้วไล่ list id=foll
- set preemptive playing time pathway target follow ons.xml แถว 3087 อ้าง 36270–72 เปรียบเทียบก่อนให้คำมั่นกับ player playing time change follow ons.xml แถว 3037 ที่มี 9 ตัวเลือก รวม 36402 และ 36403 ซึ่งใน interaction/conversation/own player/club/player agreed playing time change.xml แยกฟอร์มกับเหตุผลทางแทคติก
- broken promises response list.xml แถว 2008 อ้าง 51301–04 เทียบ player happiness/history of breaking promises.xml ใต้ club มีทั้งขอโทษและเสนอขาย จำนวนตัวเลือกไม่บอกโอกาสสำเร็จ
- shared/data/simatch.fmf → generated_tactical_effectiveness_constants.jsb → root.Weights.Match.PLAYER_BUY_IN = 0.25 เป็นน้ำหนักองค์ประกอบ การผิดสัญญาหนึ่งครั้งเสียเท่าไร UNKNOWN เช่นเดียวกับผลของน้ำเสียง แยก root.Weakness Focus (MAX_SESSIONS_MOVED_PER_WEEK 2, MIN_POINTS_BEHIND_OTHER_AREAS 15) จากจำนวนคาบที่ผู้เล่นต้องจัดเอง

## R10-L4 | ก่อนซื้อและต่อสัญญา

VERIFIED • filters.fmf → filters/person_filter_metadata.xml ใน list items มีรหัสไม่ซ้ำ 443 ตัว แต่เหลือ 410 เมื่อแปลงเป็นตัวเล็กทั้งหมด จึงต้องคงตัวพิมพ์และ category ในเครื่องมืออ่านข้อมูล

|แยกเรื่อง|ID และความหมาย|
|---|---|
|รายงานแมวมอง|Pcab / Ppab คือความเห็นปัจจุบันและศักยภาพ ส่วน PCAB / PPAB อยู่หมวด Hidden ไม่แปลงดาวเป็นค่า CA/PA|
|ราคา|Pdva มูลค่า, Papr ราคาที่ตั้งขาย, Pnar ชื่อ Asking Price เหมือนกันแต่อยู่ Hidden|
|ค่าเหนื่อย|Pmnd / Pmxd ช่วงประเมินแมวมอง, Pwof ข้อเสนอ, Pcww ค่าเหนื่อย, Pwwg หลังลงลีกครบ, Pmhe เท่าคนรับสูงสุด|
|ขายต่อ|Psof คิดจากค่าขาย, Psfp คิดจากกำไร ตรวจ english.ltc ที่ 1460200, 1460243 และ 4602816|
|สิทธิ์|itrd เซ็นได้, WPrq ต้องมีใบอนุญาต, WPch โอกาสผ่าน, Phgs โฮมโกรน|
|ทีม|Pcpt เวลาที่ตกลง, Pctp เวลาจริง, inDT บาดเจ็บจนซ้อมไม่ได้, inRI บาดเจ็บซ้ำ|

ตัวอย่างสมมติ ซื้อ 30 ล้าน ขาย 50 ล้าน ที่ 20% เฉพาะฐานเต็มได้ 10 ล้าน ฐานกำไรส่วนต่างได้ 4 ล้าน ต้องอ่านฐาน ผู้รับ และเงื่อนไขจริงก่อนคำนวณ แยกเงินสดวันนี้ งวดภายหลัง โบนัส ค่าจ้าง และเพดานการเงินในหน้ากฎลีกเสมอ

## R10-L5 | UI และใบอนุญาต

VERIFIED • ui-visualtreeassets_assets_gameworldvisualtreeassetpreload.bundle ตรวจ m_path แบบ recursive ด้วย UnityPy 1.25.2 ตาม [วิธี Round 9](round-09-evidence.md) ในวัตถุ MonoBehaviour ต่อไปนี้
- OppositionInstructions{Marking,TriggerPress,ShowOnWeakFoot,Tackling}ToggleCell ทุกตัวมี binding.Index และ binding.Position แต่แยก tactic.oppositionplayer ตามท้าย marking, pressingtrigger, showontofoot, tackling ตามลำดับ ควรจดแยกสี่ค่าเมื่อคู่แข่งเปลี่ยนตัว ลำดับทับกันยัง UNKNOWN
- PlayingTimeBlock มี contract.ExpectedPlayingTimeNextFiveMatches.DisplayValue, contract.AgreedPlayingTimePathway, player.ActivePromisesCount และ player.TargetsList แยกกัน อย่าใช้ห้านัดเป็นสูตรตัดสินความสุข
- WorkPermitBlock ใต้ Player.WorkPermitData แยก WorkPermitHasCurrentApplication, WorkPermitDaysBeforeApplicationAllowed, WorkPermitEscSlotHolders และ WorkPermitFutureApplicationWouldBeGranted ออกจากกัน SquadRegistrationRulesBlock มี squadreg.Competition และ squadreg.RegistrationDaysLeft
- ตัวข้อความ languages.fmf/english.ltc ที่ 9078217 กล่าวถึงระยะรอหลังอุทธรณ์ไม่ผ่าน 12401320 กล่าวถึงช่อง ESC เต็ม และ 12401394 ใช้ทั้งสัดส่วนเกมและนาทีเมื่อผ่านหนึ่งปี ห้ามใช้เปอร์เซ็นต์อย่างเดียวหรือเหมารวมทุกลีก ตรวจเงื่อนไขที่มีผลในเซฟก่อน

## R10-L6 | Editor และการเปลี่ยนแพตช์

VERIFIED • shared/data/database/db/2700/2700_fm/2700_fm.xml มี version และ required_version 27.0.0 ต่างจากเลขโปรแกรม ฐานที่เซฟใช้อยู่ต้องตรวจในเซฟ ตรวจ Editor data/format.fmf ใต้ format/rule group/
- work permit rules.xml → wprl มี initial_without_permit, initial_with_permit, appeal_bid, contract_renewal และ staff_work_permit ห้ามใช้เงื่อนไขผู้เล่นใหม่กับทุกกรณี
- advanced/fixture rules for year.xml → fxry ระบุ index, start_year, end_year, db_verson_start และ db_verson_end (สะกดตามไฟล์) ส่วน advanced/fixture rules.xml → fxrl แยก max_squad_size และ recommended_squad_size
- squad selection rules.xml → sqsr มี base_year_interval และ loan rules.xml → lrrl มี window_start กับ window_end นี่เป็น schema เท่านั้น การแก้กฎต้องทดสอบก่อนและหลังเปลี่ยนฤดูกาลในสำเนาทดสอบ

## R10-L7 | ตรวจซ้ำและวินิจฉัย

ใช้ Python 3.14 เรียก parse_fmf_toc จาก inspect_fm27_assets.py เลือก path ตรงตัวใน FMF v8 อ่าน csz ไบต์จาก 26 + offset คลาย Zstandard เมื่อมี magic 28 b5 2f fd ใช้ ElementTree อ่าน XML และ decode_jsb สำหรับ JSB ส่วน offset ภาษาเริ่ม 0 หลังคลาย คำนวณ SHA-256 ของไฟล์เก็บไว้ก่อนเทียบข้ามแพตช์ ตัวอย่าง prefix 16 ตัว media b308b0c5003cad41, filters e2a797f10163070c, Editor format e876b8fd05478f78 ถ้าค่าเปลี่ยนให้ถอดตรวจใหม่

VERIFIED • [BepInEx IL2CPP](https://docs.bepinex.dev/master/articles/user_guide/installation/unity_il2cpp.html) ยกตัวอย่าง LogOutput.txt แต่ชุด 6.0.0-be.785 ที่ตรวจพบ LogOutput.log ให้ตรวจไฟล์จริงและเวลา แยก log ของปลั๊กอินออกจาก log หลัก [Unity CRC](https://docs.unity3d.com/ja/current/ScriptReference/AssetBundle.RecompressAssetBundleAsync.html) อธิบายกรณีบีบอัดซ้ำแบบเดิมแล้วข้ามการตรวจ จึงไม่ใช้การคัดลอกสำเร็จยืนยัน CRC
ตัวตรวจ validate_config_xml.py ตรวจชื่อ stem ในโฟลเดอร์เดียวและนับเป้าหมายซ้ำด้วยตัวเล็ก การแจ้งเตือนจึงต้องดูเส้นทางย่อยและแยกซ้ำภายในไฟล์กับข้ามแพ็ก ไม่มีหลักฐานลำดับผู้ชนะจากการสแกนนี้

## Man Utd | HYPOTHESIS สำหรับเซฟสมมติ

1. ถ้าปีกขวาตัดในแล้วโดนสวน ตรวจเท้าซ้าย การเปิดบอล และตำแหน่งตัวซ้อน ดู XI ทั้ง IP/OOP ให้มีคนรักษาความกว้างและ half-space ตัวคุมหลัง stopper ตัวซ้อนเมื่อเพรส outlet 1–2 และ rest defence 3+1, 3+2 หรือ 2+3 ทดสอบเพียงเปลี่ยนหน้าที่ตัวซ้อนฝั่งขวา คงปีกและ OI ไว้ นับจังหวะสวนทางขวาต่อเสียบอลฝั่งนั้น
2. หากจะซื้อปีกต่างชาติ ตรวจใบอนุญาต ช่อง ESC และการลงทะเบียนลีกกับบอลยุโรปแยกกัน แล้วเทียบต้นทุนสองกรณีขายต่อ ตรวจเวลาที่สัญญาไว้กับปีกเดิมก่อนเพิ่มผู้เล่น
3. ถ้าปีกเดิมไม่พอใจ ให้ดูเวลาจริง ความคาดหวังห้านัด และสัญญาค้างก่อนเลือกคุยหรือปล่อยยืม อย่ารับปากสิ่งที่แผนโรเตชันทำไม่ได้

รุ่นและบริบทตามหัวรายงาน CA tier และ Tactical Effectiveness ในเซฟ UNKNOWN ยังไม่มีข้อมูลจริงอย่างน้อย 20 นัดต่อกลุ่ม คุมคู่แข่งและตัวแปรอื่น เก็บ xGD/90, xG/Shot, Shots Faced Inside Box และ GA 70–90 ห้ามใช้ผลจากไฟล์สังเคราะห์รับรองแผน
