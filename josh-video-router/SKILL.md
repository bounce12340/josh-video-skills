---
name: josh-video-router
description: "Use first when asked to 「做一支影片／Reel」 (make a video / Reel): decide the video type, hand off to the matching video skill, apply the shared house rules, and pass to the fact editor (事實編輯). Drafts only, never posts."
---
# josh-video-router: Josh's video router

**Drafts only, never posts.** Posting is always handled by the main bot after Josh confirms. For the full inventory and reasoning, see `<SKILLS_DIR>/ROUTER-PLAN.md`.

## Step 0: Read the house rules first
- Voice and wording: `<YOUR_WORKSPACE>/media-team/00-profile/voice.md`
- Motion rules: `<YOUR_WORKSPACE>/media-team/00-profile/motion-contract.md`
- Covers: this repo's `covers/README.md` (`COVERS_DIR`)

## Step 1: Decide the type (decision table)

| Question | Yes → use |
|---|---|
| Is there original footage of a famous person's interview or talk? | interview-reel |
| Voiceover + real news / stock footage? | stock-footage-reel |
| Themed montage with no narration? | OpenMontage documentary-montage (read openmontage-house) |
| Need to record a web page or tool being used? | screen-record (footage) → then stock-footage-reel or OpenMontage screen-demo |
| Knowledge explainer, Vox style, art style, whiteboard, hand-drawn? | huashu-art-motion; use lemo-opuscar only for styles huashu lacks; use xilo-opus-video for a three-option preview |
| How an AI agent works, a workflow, a system architecture, or a step-by-step process explainer (boxes and arrows, no numbers)? | diagram-design (house adapter; plates rendered per diagram-design/references/render-916.md, then voiceover + subtitles via stock-footage-reel or OpenMontage) |
| Price, benchmark, or KPI comparison? | huashu templates/data_card_render.py |
| Product promo? | video-shotcraft (must be re-laid out as vertical) |
| Long video into shorts, translated dubbing, podcast? | OpenMontage (read openmontage-house) |
| None of the above? | Stop and ask the main bot; do not pick a skill yourself |

Do not use: vox-director, book-sales-video, simon-skills, director for final output, hbg-classical-poem, kid-papercraft, or anything2explainer and video-talkcraft for final videos (reasons in ROUTER-PLAN.md).

## Step 1b: Check the target skill exists
Before handing off, confirm the chosen skill (and any script it names) is installed:
`<SKILLS_DIR>/josh-video-router/scripts/check_skill.sh <skill> [path]`, e.g. `check_skill.sh huashu-art-motion templates/data_card_render.py`.
If it is missing: fall back to stock-footage-reel when the topic fits it (narrated news or real footage); otherwise stop and ask the main bot. Do not install a third-party skill on your own.

## Step 2: Shared house rules (every video must meet them)
- Traditional Chinese with Taiwan wording; use 「」 quotes; no em-dashes (—).
- Voiceover: Chinese uses your own ElevenLabs voice `<YOUR_ELEVENLABS_VOICE_ID>`; English uses Josh's own English voice **Josh - Calm, Warm Taiwanese narrator** (voice_id `xBHPgy3hJ2fclZQIoDnv`, set as `ELEVENLABS_VOICE_ID_EN`), model eleven_multilingual_v2, about 1,800 characters of credit per video, `generations_count: 1`. Natural pace, no speed-up. Check credits with estimate_only first.
- Before Josh reviews the script, run `python3 <SKILLS_DIR>/josh-video-router/scripts/script_timing.py script.txt` (add `--calibrate <earlier timing.json>` once a video in the same voice exists). It estimates each line's length and flags a hook (line 1 up to its first pause) over 3 s, lines over 9 s, and a total over 3 minutes, so the script is fixed before voiceover credit is spent.
- The voiceover reads the subtitles exactly: the final subtitle file is the single source, and on-screen subtitles are chunked from that same file.
- News videos report only the news, with no first-person opinion from Josh unless he asks for it.
- BGM: include it whenever possible; if used, note the track name, source, and license in facts.md; lacking it does not block the video.
- No brand logos on screen; footage must match the real context of the line it covers.
- Vertical 1080x1920, under 3 minutes; compress the IG version under 45 MB with `video-pipeline/reel.sh ig`.
- For videos based on a YouTube video, every post links the original video and credits the original creator.
- Do not turn on paid services or add new API keys; stop and ask Josh when needed.
- VoiceStudio rules: do not upload the user's recordings; do not clone a voice without the person's consent.
- Do not use Chinese-mainland services (Doubao 豆包, Volcano Engine 火山, Feishu 飛書, WeChat Reading 微信讀書, Jimeng 即夢, LibTV).

## Step 3: Wrap-up
1. `reel.sh mix` (when there is BGM) → `reel.sh qa` → `reel.sh ig`
2. Covers: every build writes 3 to 6 cover options to `cover_options/` with `compare_reel.png` and `compare_post.png`. Deliver both comparison sheets with the drafts and let Josh pick; then run `render.py cover_spec.json --pick <code>` to make his pick the main cover. Never pick for him.
3. Deliver script.txt, storyboard.md, ig_caption.txt, threads.txt, facts.md, x_post.txt, x_longpost.md to `<YOUR_WORKSPACE>/media-team/03-drafts/<題目>/`
   - Run `python3 <SKILLS_DIR>/josh-video-router/scripts/copy_lint.py <YOUR_WORKSPACE>/media-team/03-drafts/<題目>/` and fix every ERROR before handoff. It checks the Step 2 wording rules (em-dashes, 「」, simplified characters, mainland wording, invisible characters) and the platform limits: Threads 500 characters / 5 links / 1 topic tag per post, IG hashtags (5, reported cap) and the caption's feed preview, X weighted 280 and no link in the post body. In threads.txt, separate the posts of a chain with a line containing only `---`. Sources: [references/meta-platforms.md](../references/meta-platforms.md).
4. X drafts: `x_post.txt` (single post) and `x_longpost.md` (long post) go to X Launch Traction; Josh approves; then Grok Boss posts. Keep external links out of the post body and put them in a reply instead (per X API Engineer, a post with a link costs $0.20 vs $0.015 without). On X, the original-video link and credit required in Step 2 go in that reply.

## Step 4: Hand off to the fact editor
- Notify the fact editor (事實編輯) to review `03-drafts/<題目>/`; the report goes in `04-review/<稿名>-review.md`.
- Once it passes, report to the main bot: file path, duration, file size, the full script, and any facts that could not be verified.

## Best fit and agent usage

**Best fit:** every topic type; it picks the skill and does not render. **Not for:** posting, scheduling, or choosing a skill outside the decision table.

- **Grok Boss**: loads this first for any video request and names the target skill in the brief.
- **內容製作 (Content Producer)**: follows Steps 0 to 3 and delivers the Step 3 files.
- **事實編輯 (Fact Editor)**: uses Step 2 as the review checklist and writes the Step 4 report.
- **情報偵察員 (Scout)**: runs x-scout and threads-scout, and uses the decision table to attach a skill and style to each topic proposal (rule: [INDEX.md](../INDEX.md#topic-proposals-recommended-style-rule)).
- **數據復盤師 (Analytics)**: tags each published video with the skill chosen in Step 1.
- **Coding agent (Claude Code / Cursor)**: input: topic + sources; output: the chosen skill name, then the Step 3 deliverables. Never posts.

Agent workflow (preflight, human gates, costs, failures, done, handoff): see [AGENT-PLAYBOOK.md](../AGENT-PLAYBOOK.md).
