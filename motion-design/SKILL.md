# Motion Design（迪士尼 12 法則動效）

來源：LottieFiles/motion-design-skill（MIT，授權檔見 LICENSE-upstream-motion-design-skill），2026-12-28 依 Tsai 情景改寫為繁中版。上游內含的 Creator MCP 導流段落已依安全清單剝除，不連新 MCP、不登入外部服務，渲染一律用本機 ffmpeg／Remotion。

分工：本技能管「motions 怎麼動」（字卡、轉場、字幕彈跳的緩動與 timing 規則）；promo_video_production 管腳本、配音、剪輯成片與發布；muse_video_prompt 管生成段提示詞。做推廣／家庭影片的 motions 段落時，先用本技能定參數，再交 promo_video_production 成片。

## Tsai 快節奏預設（優先於一般建議）

Tsai 2026-12-27 回饋「節奏太慢」後的定版，衝突時以此為準：

- 照片短停約 3 秒、快切、只留笑點／重點 beats；章節字卡停留 2–3 秒，不靠拉長停留湊總長。
- 字卡入場 250–400ms、出場為入場的 65–75%（約 180–300ms）；字幕彈跳 200–300ms 內落定，不拖。
- Stagger 總預算 <500ms（每元素間隔 50–100ms）；同一時刻活躍元素不超過畫面元素的 1/3。
- 動效是節奏的一部分：入場完成點對齊旁白重音或音樂拍點，寧可短而準，不要慢而糊。

## 迪士尼 12 法則 → 字卡／轉場／字幕彈跳對照

| # | 法則 | 字卡／轉場／字幕的具體做法 | 參數 |
|---|---|---|---|
| 1 | Squash & Stretch 擠壓伸展 | 字卡落地瞬間壓扁再回彈；字幕彈跳落點壓 Y、展 X，保體積感 | 落地 2–4 幀 scale [1.10–1.20, 0.85–0.92]，回彈 4–8 幀；正式／法規內容不用 |
| 2 | Anticipation 預備動作 | 字卡彈出前先反向微縮／下沉；轉場前畫面先往反方向推一點 | 100–200ms，幅度為主動作 10–20%（scale 先到 0.96）；<150ms 的微回饋跳過 |
| 3 | Staging 舞台呈現 | 一個 beat 只有一個主角：字卡出現時背景壓暗／模糊，次要元素降透明度 | 非主角降至 40–60% 不透明；主角晚配角 100–200ms 入場壓軸 |
| 4 | Straight Ahead / Pose to Pose | 字卡與轉場用 pose-to-pose（定關鍵幀、系統補間）；粒子／ambient 用 straight-ahead 逐幀感 | Remotion 定 keyframe；ffmpeg 用 easing 表達式分段 |
| 5 | Follow Through / Overlapping 跟隨重疊 | 副標、陰影、圖示晚主字卡一點落定；出場時尾巴拖一點 | 子元素延遲 50–150ms；陰影晚 50ms；stagger 50–100ms／元素 |
| 6 | Slow In / Slow Out 緩入緩出 | 入場 ease-out（快進慢停）、出場 ease-in（慢起快走）、畫面內移動 ease-in-out；空間移動永遠不用 linear | 見下方緩動表 |
| 7 | Arcs 弧線 | 徽章／圖示／字卡沿微弧進場，不走直線（機械感） | 路徑中點垂直偏移 10–20px（直式 1080 寬可到 30px）；正式內容 5px 以內 |
| 8 | Secondary Action 次要動作 | 主字卡入場後，星星／光暈／底線描繪跟上，幅度小於主動作 | 幅度為主動作 30–50%，晚 50–100ms，不同緩動 |
| 9 | Timing 時序 | 輕元素快、重元素慢；入場比出場長 30–50% | 字幕彈跳 200–300ms；字卡入場 250–400ms；章節轉場 400–600ms；戲劇性揭曉 600–1200ms（少用） |
| 10 | Exaggeration 誇張 | 推廣片字卡 overshoot 衝過頭再回來；兒童／家庭內容可放大，法規／正式內容收斂 | Playful overshoot 10–20%；Energetic 15–30%；Corporate 0–3%；Premium 0% |
| 11 | Solid Drawing 扎實造型 | 縮放時比例與錨點一致（transform-origin 固定），陰影方向全片一致，不忽大忽小漂移 | 全片同一錨點規則（字卡中心或底邊）；陰影角度固定 |
| 12 | Appeal 吸引力 | 同一支片同一種動效語言：固定招牌緩動＋3 檔時長＋固定入場方式 | 招牌緩動佔 80% 動效；不一致＝廉價感主因 |

## 緩動與 timing 速查

方向規則：入場 ease-out、出場 ease-in、畫面內 ease-in-out、ambient 循環 sine ease-in-out、旋轉／進度條才用 linear。

| 用途 | Cubic Bezier／曲線 | 說明 |
|---|---|---|
| 字卡入場（預設） | (0.2, 0, 0, 1) | MD3 standard，快而穩 |
| 字幕彈跳／Playful | ease-out-back (0.175, 0.885, 0.32, 1.275) | overshoot 落定 |
| 強調入場 | (0.05, 0.7, 0.1, 1) | MD3 emphasized |
| 出場 | (0.3, 0, 1, 1) | MD3 accelerate，乾脆離開 |
| 正式／Premium | (0.4, 0, 0.2, 1)，overshoot 0% | 法規、品牌正式內容 |
| Ambient 呼吸 | sine，scale 0.98–1.02，2–4 秒／循環 | 幅度 >±5% 就搶戲 |

時長依元素：微回饋 80–120ms、圖示 150–250ms、字卡 250–400ms（Tsai 快節奏取下限）、轉場 400–600ms。距離越大時長越長（100px 為基準，400px 約 1.6 倍），但字卡位移不超過畫面 1/3，超過要加中間關鍵幀。

個性檔位（一支片選一檔，90% 一致）：Playful（150–300ms、ease-out-back、overshoot 10–20%，兒童 app／家庭影片預設）、Energetic（100–250ms、ease-out-expo、15–30%，推廣 hook）、Corporate（200–400ms、0–3%，法規／工作內容）、Premium（350–600ms、0%，品牌形象）。

## 三層動效（缺層＝扁平）

每段 motions 檢查三層：Primary 主動作（觀眾跟著看的，100% 幅度）、Secondary 次要（陰影、副標、圖示，30–50%，晚 50–100ms）、Ambient 環境（背景漸變、微光呼吸，10–20%，慢而持續）。只有主動作的畫面會顯得廉價；ambient 超過主動作 20% 能量就搶戲。

## 字卡／字幕安全規則

- 字卡不蓋臉：人物臉部區域（上三分之一或偵測框）不放字卡；字卡放下半部或側邊安全區，抽幀驗證。
- 字幕在平台安全區內（直式避開底部介面），燒入繁體中文；生成段不帶文字（見 muse_video_prompt）。
- 重要狀態變化不用純 opacity：位置或 scale 至少加一項。
- 同一支片入場方向一致（同側進），混方向＝混亂；出場方向與入場呼應。
- 減少動態替代：正式交付若對象需要，提供淡入版（去位移、去彈跳、時長減半）。

## 實作路徑（本機，不付費）

- Remotion：用 interpolate＋Easing.bezier／spring 定關鍵幀，stagger 用 delay；spring 參數 bouncy 用 stiffness 150–250、damping 10–15。
- ffmpeg：zoompan／overlay 位置表達式分段套 easing（先 anticipation 段、再主段、再 settle 段），或先用 PIL／程式逐幀渲染字卡層再疊加。
- 驗證：ffprobe 核時長／尺寸／fps，抽幀看字卡不蓋臉、文字正確、落點幀有 squash、settle 後靜止；動態連貫性留 Tsai 終驗。

## 品質檢查（交付前）

- [ ] 無 linear 空間移動；入場 ease-out、出場 ease-in 且出場較短
- [ ] Stagger 總量 <500ms；同時活躍元素 ≤1/3
- [ ] 三層齊全；主角明確（staging）
- [ ] Overshoot 符合個性檔位；字卡停留符合快節奏預設
- [ ] 抽幀確認不蓋臉、文字無誤、安全區內

## 標籤與貼紙元件庫（家庭／活動影片）

- 每支家庭或活動影片挑 5 到 8 種元件，不要全部上。同一畫面同時活躍的貼紙不超過 2 個，標籤貼在人物側邊或上方安全區，不蓋臉，抽幀驗證。

- 大字標題用粗圓體、彩色描邊加白邊深色外框，逐字彈入，每字間隔 60 到 90ms，ease-out-back，overshoot 15% 到 25%，落定後可輕微呼吸。標題壓在實拍畫面上方或角落，不用全屏字卡蓋掉畫面，全屏只留給片頭 hook 的對比場景。同一支片只用一種字體與描邊語言，顏色跟場景走。

- 任務牌在章節開頭掛牌，吊牌造型加繩子，從上方掉落擺盪落定。榮譽標籤用紅底白字膠囊貼在人物旁，pop 彈入加星星閃爍。人物標籤是名字加稱號，跟隨人物位置，淡入加微彈。

- 梗標籤把日常行為戲劇化，例如自首現場、嫌疑犯通緝令，用蓋章式砸入，scale 由 2 到 1，ease-in，微旋轉。對話泡泡給動物或物件反應，泡泡彈出加尾巴指向主體。

- 數字計數把戰利品逐個編號貼紙 pop 出來，計數跳動，最後大字總數 overshoot。資訊膠囊用白底圓角小標，滑入停留約 2 秒淡出。

- 進度條用在移動與任何有起訖的過程，例如施工、拆解、專心度，頂部細條加百分比，切點跳字，完工時大字 overshoot。進度填充是 linear 的例外。快轉段必加快轉中標示加進度條，否則觀眾只覺得畫面壞掉。

- 假 UI 儀表包含深度儀表、生物偵測標籤、受歡迎度指數表盤，掃描框描繪加數據跳字。假數據膠囊成對出現作 hook 的視覺版，例如降雪機率 0% 對廚房熱度 100%，依序彈入並與旁白同步。

- 節目單卡在開頭列出今晚節目加編號彩點，逐項彈入，章節開始時對應項目打勾。前後對照用圓形 inset 加時間標籤疊在成品畫面角落。菜名或物件標籤在全景鏡頭上依序彈出，把靜態全景變成盤點事件。

- 食材或物件擬人貼紙加對話泡泡，廚房等場景專用。角色介紹卡用去背特寫加放射背景與副標，把人物當節目來賓介紹。

- 表演段落用舞台布幕、安可標籤與底部等化器條框起來，等化器在音樂段落全程保留。分割畫面三聯用同一時刻三個角度並排，中間大字標題，邊框用主題色。

- 片頭與片尾用同一插畫場景作 bookend，吉祥物在角落與結尾重複出現當系列主持人。地點日期膠囊在結尾滑入。結尾照片牆逐張掛上並各加一句回顧標籤。

## 字幕設計

- 說話者標籤用小色膠囊置於字幕行首，每人一色，觀眾不用猜誰在說話。

- 關鍵字上色，數字、任務名與笑點詞換色，其餘白字黑邊，一列最多 2 個上色詞。

- 字幕跟原聲對話走，旁白字幕弱化，較小或半透明底，讓真人對話是主角。

## 主題轉場

- 選 3 到 4 種主題轉場重用，不要隨機混用。候選包含葉子合攏、彩色斜條、泡泡上浮、放射線背景、禮物包裝紙、舞台布幕、雪花牆與拍立得照片牆，依內容選。

- 主題轉場 400 到 800ms，比一般章節轉場的 400 到 600ms 可略長，因為圖案本身有小動畫，入場 ease-out，圖案元素先到、文字後到，轉場本身要有一個小動畫，例如蝴蝶結綁好或布幕拉開，不是靜圖切換。轉場本身算一個視覺事件，可頂替該段的貼紙。

## 節奏密度

- 每 2 到 4 秒至少一個視覺事件，貼紙、標籤、計數、轉場、反應泡泡或變速都算。照片短停若無事件疊加，縮到 2 秒以內或加標籤。

## References

- `LICENSE-upstream` holds the upstream MIT license (LottieFiles). Open it with `muse.read` when provenance or license is in question.



## Available connectors

- ElevenLabs for narration timing that title-card beats align to, when connected.

- Pexels for background footage under motion cards, when connected.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Render one title card first and extract its landing and settle frames before applying the motion language to the whole video. A wrong overshoot or anchor point repeats in every card.

- When a cut feels slow, shorten holds and stagger budgets before removing motion. Flat cuts lose the beats that make fast pacing readable.

- When the user shares a reference video, extract frames at regular intervals and inventory its labels, transitions and visual event density before designing the new cut. Match the density and component system, not the reference's content.
