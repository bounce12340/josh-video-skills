# Muse Video Prompt（真人動畫生成提示詞）

來源：masonmosen/muse-video-prompt-skill（MIT，授權檔見 LICENSE-upstream-muse-video-prompt-skill），2026-12-28 依 Tsai 情景改寫為繁中版並併入既有影片流程。與 promo_video_production 分工：本技能管「生成段」（Muse Video 真人動畫片段的提示詞、生成、抽幀驗證），promo_video_production 管配音、字幕、剪輯成片。

## 何時用

- 要用 Muse Video 生成真人風格動畫片段（app 推廣片的生成段、家庭影片的動畫段落、社群短片）時，先用本技能寫提示詞，不要憑經驗即興寫。
- 實拍剪輯、配音、燒字幕、motions 字卡走 promo_video_production 與 本機 ffmpeg／Remotion 工具鏈，不在本技能範圍。

## 六段式提示詞模板

每支生成提示詞依序寫滿六段，缺段是重擲主因：

```
[時長/畫幅] [一句話場景]
人物：年齡 / 性別 / 外貌特徵 / 服裝 / 髮型（精確到顏色款式；全片各段逐字複用同一段描述，改寫是變臉第一誘因）
場景：地點 / 時間 / 光線 / 氛圍
劇情/節拍（帶時間軸，寫滿目標總時長）：
  0-2秒：...
  2-5秒：...
鏡頭語言：機位 / 運鏡 / 景別 / 手持或穩定 / 禁止的運鏡
聲音：環境音 / 擬音 / 台詞（注明語氣與口型同步；無台詞寫明只要環境音與音樂、不要旁白）
參考圖說明：（只參考人物/服裝/場景中的哪部分；檔名須為 ASCII，中文檔名會被上游 400 拒絕）
限制：不要……（逐條列禁止項：穿模、變形、磨皮、畫面文字/字幕、手指畸形、臉部漂移）
```

變體：
- POV 生活流：開頭強約束「全程嚴格第一人稱，鏡頭就是拍攝者的眼睛，本人絕不入鏡，只允許手或前臂偶爾出現在畫面邊緣」，弱約束會被模型忽略。
- 口播 talking-head：人物正對鏡頭、視線看鏡頭，注明「非自拍，畫面中不出現相機/手機」；台詞用引號標出並注明語氣、口型同步。
- 多段長片（>30 秒）：每段一個獨立提示詞，段首聲明「本段為全片第 N 段（X-Y 秒），延續上一段同一人物/場景/光線/質感，服裝髮型面容嚴格一致」；每段只寫本段鏡頭；生成時用上一段的 resume_from_snapshot_id 接續。

## 真人感配方（人物段必查）

來源：lonely-dance-lab/muse-real-person-skill（MIT），2027-01-01 依 Tsai 核准吸收十條配方，改寫併入六段式模板。目標：人物段像手機真拍，不像 CG、不像擺拍海報。寫人物提示詞時逐條對照，缺哪條補哪條：

1. **核心動態一句話定調**：整段只做一個核心動作（如「慢慢抬眼看鏡頭」），開頭一句話寫死；動作一多就假。
2. **先鎖人，再動**：人物描述逐字複用（見模板人物段），首幀先定人再給動態，不要邊變臉邊演。
3. **皮膚寫瑕疵，不寫完美**：寫毛孔、細紋、泛紅、痘印、油光，禁止磨皮與完美肌膚；限制段固定加 no airbrushed skin。
4. **景深和燈光是命門**：單一光源寫明方向與色溫（如窗邊自然光、傍晚暖光），淺景深但不要奶油化到像 CG；多光源均勻打光是假感來源。
5. **眼神弧線寫死**：視線路徑逐拍寫（如先看地面→緩慢抬眼→對上鏡頭停留），不要只寫「看鏡頭」。
6. **不整理頭髮**：碎髮、被風吹亂、貼臉的髮絲都保留，寫明頭髮自然凌亂，不要髮廊造型。
7. **次級運動寫物理**：衣角、髮絲、耳環、背景人物的次級運動寫明受什麼力（風向、走路晃動），不要懸浮亂飄。
8. **相機瑕疵成套**：手持微晃、輕微過曝/欠曝、對焦呼吸、鏡頭邊緣畸變、手機感光噪點，成套寫進鏡頭語言段；全穩定全銳利＝CG 感。
9. **場景加雜物**：背景留生活雜物（桌上的杯子、亂放的包、路人），空無一物的完美場景一眼假。
10. **負面清單單獨成段**：限制段逐條列（磨皮、塑膠感皮膚、手指畸形、臉部漂移、畫面文字、過度對稱的臉），不要混在正文裡。

背景音樂意境（甜美／淡淡的／憂傷／復古）決定加不加、加什麼，仍走後製（ElevenLabs 或授權曲庫），不入生成提示詞。

## 複刻參考影片四步法

來源：@LiEvancool（Eric）X 長文《用 Muse 1:1 复刻爆款视频》（2026-12-08），2027-01-01 依 Tsai 核准吸收方法（案例場景不照搬）。要複刻一支參考影片的格式/鏡頭時照此走，不要把影片丟給多模態模型概括提示詞——「高級感、氛圍感、絕美、流暢」等抽象詞會讓模型隨機補全，造成臉型漂移、鏡頭亂推、手腳穿模；抽象詞一律改寫成可執行的攝影與物理參數（焦段、景深、光源色溫、速度、重心、轉身方式）。

1. **機器量測硬數據**：先用 ffprobe/ffmpeg 量真實畫幅、精確秒數、幀率、是否一鏡到底；抽帶時間戳的幀拼圖；分離音軌看節奏峰值（BPM、切鏡點）。量到的數字寫進提示詞，不要憑感覺估。
2. **讀座標與真實瑕疵**：用 10% 座標網格記人物頭頂、雙眼、身體在畫面中的百分比位置，寫明固定機位、禁止數位變焦；觀察並寫入噪點、動態拖影、眨眼間隔、陰影方向。首幀避開貼紙、水印、眨眼半閉眼廢幀。
3. **依景別分流套模板**：近景特寫/自拍用長模板（微生理細節寫滿：皮膚、眼神弧線、呼吸、髮絲）；全身動作/多鏡頭/變裝用短模板（強動詞＋切鏡節奏為主，細節讓位給動作）。不要一套模板打天下。
4. **五個硬坑**：參考圖檔名 ASCII（同硬規則）；複刻段以 10 秒內為佳，超過還原精度明顯下降（生成上限 30 秒是另一回事）；聲音必須明寫、拿不到原曲（後製配樂）；原生輸出約 720p/24fps，不要承諾 4K/60fps；劇烈動作避小包、大面積鏡面反射、複雜手部近景（變形/分身高發）。

不適合複刻法的情況：大量中文口播/劇情對白、20 秒以上複雜多人群體動作、大鏡面＋手部近景、要求原生 4K 60fps 的商用成片。成片與原片有偏差時，回到第 1 步重量測、定向改對應段，不要整段重擲。

## 硬規則（實測參數）

- **提示詞必須明寫目標時長**（如「20 秒」），不寫模型預設 10 秒、節拍會被壓縮。單次生成上限 30 秒；超過才分段生成再 ffmpeg 拼接。
- 畫幅在提示詞明寫：橫式 16:9（X/Threads/YouTube）或直式 9:16（IG Reels）；同一支片要雙版本時，生成段優先橫式，IG 版後製直式化（模糊背景填滿），除非 Tsai 指定原生直式。
- 成片後用 ffprobe 核實際時長再下結論——提示詞寫 20 秒不等於成片 20 秒。
- 參考圖檔名必須 ASCII；傳圖前確認檔案存在（/tmp 可能被清）。
- 不接受音訊輸入：「用這首歌/配這段音」做不到，音樂與配音一律後製（ElevenLabs）。
- 人物鎖臉弱：參考圖人物可能不像、跨段可能換臉。動手前先向 Tsai 說明，不承諾鎖臉；用逐字複用人物描述＋snapshot 接續＋限制清單盡量穩。
- 403 video_not_available 是地區/帳號可用性，不要換參數重試；model_overloaded 是上游繁忙，稍後再試。

## Tsai 情景預設

- **繁中字幕不入生成畫面**：限制段固定加「no text, no captions, no subtitles」，字幕後製燒入繁體中文。
- **兒童出現時**：限制段加兒童安全句（衣著完整、日常家庭場景、無危險動作），人物描述用年齡段與服裝，不寫可識別個資。
- **接既有流程**：生成片段是素材不是成片；成片照 promo_video_production 的配音、字幕、motions 字卡與快節奏預設走（Tsai 2026-12-27 回饋「節奏太慢」）。
- 對白預設台灣腔國語（Tsai 指定英文台詞時除外）；無台詞片段寫明只要笑聲/環境音/音樂、不要旁白。
- 生成前若涉及付費生成服務（如 Higgsfield）先估價給 Tsai 確認；Muse Video 生成後抽幀看過才交付，沒看過不說「沒問題」。
- 音訊、口型、動態連貫性無法由抽幀完全驗證，交付時明列「待 Tsai 終驗」項。

## 生成後驗證

1. 每段用 `scripts/extract_frames.py <段檔案> <幀數> <輸出前綴>` 抽幀（腳本只呼叫本機 ffprobe/ffmpeg，不聯網、不讀憑證），逐幀看人物/服裝/場景是否吃進提示詞。
2. 多段拼接後在段交界 ±1 秒與關鍵節拍點抽幀，查換臉、服裝跳變、場景斷裂；拼接前 ffprobe 確認各段尺寸一致。
3. 寫結論：吃進項 / 偏差項 / 偏差原因推測；重擲前先改提示詞對應段，不要原樣重擲。
4. 每支片在專案目錄留提示詞定稿與抽幀結論（案例沉澱），供下次複用人物描述與限制清單。

## 交付

- 生成段檔案與（若有）拼接版放專案目錄 專案目錄，保留分段檔。
- 回報含：提示詞定稿、實際時長（ffprobe）、抽幀結論、待 Tsai 終驗項（音訊/口型/動態）。
- 未經 Tsai 指示不發布到任何平台。

## Available connectors

- ElevenLabs for the narration and music laid over generated segments in post-production when connected.

- Higgsfield for generated clips through a prepaid service when connected, with a cost estimate confirmed before generating.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Generate one short segment first and extract its frames before generating the rest of a batch, since a character or scene description that misses will miss the same way in every segment.

- Hand the finished segments to the promo video production skill for narration, subtitles, motion cards and pacing instead of treating a generated segment as the finished video.

## References

- `references/example-prompt.md` holds a worked six-part prompt for a generated promo segment. Open it with `muse.read` when writing a first prompt in this form or when a prompt needs a concrete model to follow.

- `scripts/extract_frames.py` extracts verification frames with local ffprobe and ffmpeg only. Run it as shown under 生成後驗證 after each generation, and open it with `muse.read` before changing how frames are sampled.

- `LICENSE-upstream` holds the upstream MIT license for the adapted method. Open it with `muse.read` when the provenance or license of this skill is in question.
