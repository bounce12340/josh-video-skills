# Promo Video Production

## Settle the brief and the resources first

- For a family or event video, design the emotion first and get the design table approved before writing the script or editing, as the emotion section below describes. For a promo or explainer, settle the brief first.

- Confirm the choices that change the build before producing anything. Cover target length, aspect ratio, audience, language, structure such as hook then pain points then help then call to action, voice, music, and whether the result stays unpublished until the user decides.

- Check memory and the workspace operating notes for standing decisions before asking again. Read any toolchain notes the workspace keeps, and follow recorded decisions such as a service the user chose to skip or a voice the user found unclear.

- Verify each tool and connected service with a harmless test before promising it in the plan. Check what is already installed before installing anything, and report the verified version or test result for each piece.

- Ask which voice to use when more than one is plausible, such as a clear professional voice or the user's own cloned voice. When clarity is in doubt or the user rejects a delivered narration as unclear, make listening samples before generating the full narration. Have each candidate voice read the same short passage from the real script at natural speed, and let the user pick by ear.

- Compare speech model versions as well as voices when the service offers more than one. Test the same voice and passage on each model first, since a newer model can change clarity in the target language more than the voice choice does.

- Transcribe each sample back with speech recognition and report the character error rate as an objective reference beside the audio. Normalize script variants the recognizer confuses, such as simplified and traditional characters, before scoring. Warn that the same voice can score differently on regeneration, so the user's ear decides and the score only ranks candidates.

- Estimate the cost before using any service that bills per generation from a prepaid balance. Get the user's confirmation on that estimate, and track character counts and generation counts so retries do not quietly waste quota.

## Write the script from verified facts

- Gather the facts from the source the user points to, such as the repository, store listing, or product page for a promo, and the user's own photos, footage and account of the day for a family or event video. Build claims only from what those sources state, and mark any illustrative screen as an illustration rather than a real screenshot.

- Write the script as numbered sentences in a file the user can read. Spell out numbers and awkward terms the way the voice should say them, and keep each sentence short enough to carry one subtitle and one visual beat.

- Fit the script to the target length by sentence count and expected speaking rate, then adjust after real narration timing is measured. Cut or add sentences rather than forcing the voice to fit a fixed timeline.

## Generate final narration before locking the timeline

- Generate the narration with the final chosen voice first, one audio file per sentence. Measure each file's real duration and build the scene and subtitle timeline from those durations plus short pauses.

- Never lock the timeline to placeholder text to speech and then speed up the final voice to fit it. A placeholder voice speaks at a different rate, and compressing the final narration to match makes sentences sound rushed.

- When a better voice or music service arrives mid-production, re-time the timeline to the new audio instead of compressing it. Accept a small tempo adjustment only when re-timing is not practical, and name the largest adjustment in the delivery report. Control total length by shortening the pauses between sentences before touching speaking speed.

- Trim leading and trailing silence from each sentence before measuring, so pauses between sentences stay even.

- Score the finished narration sentence by sentence with the same transcription check used for the samples. Regenerate only the worst scoring sentences, keep a replacement only when it scores clearer, and fix misread words by respelling or rewording that sentence. Report the before and after error rate for a reworked version, and treat remaining homophone errors as a recognizer limit rather than proof of unclear speech.

- Check the transcription for completeness as well as error rate. A segment can score well while dropping a whole sentence, so confirm every script sentence appears in the transcript before calling the narration clear.

- Generate at least two takes of every sentence up front when re-voicing a cut the user found unclear. Score each take, keep the clearest, and regenerate again only when every take of a sentence scores poorly. Keep the scores with the production files so the choice can be audited later.

- Mix background music well under the narration with fades at both ends, and normalize the final loudness to about minus 16 LUFS. Use only music the user has rights to use, such as generated or licensed tracks.

## Build in the open

- Keep the whole production under `the workspace in a folder named for the project. Keep the brief, script, narration files, timing data, source code, extracted frames, and a production report together so a restart or a later revision can resume from them.

- Hand the coding and rendering to the local coding CLI or model the user designated when one exists, after verifying it is logged in and reporting the model it actually calls. Give it a self-contained brief with the verified facts, the sentence timing, the visual style, and the rule that it must not publish anything.

- Give progress updates at real milestones without waiting to be asked, such as script done, narration done, rendering started. A multi-minute render with no word reads as stalled.

- Take in resources and decisions the user adds mid-production and pass them to the builder in the same turn. Confirm back what changed and what it affects, such as a new voice replacing the placeholder narration.

- Choose visuals for consistency over variety. Programmatic animation and illustration suit subtitle-led explainer videos, stock footage suits real-world scenes, and generated clips suit shots neither can make. Say which route you chose and why.

## Build an animated version from generated clips

- Show a storyboard for approval before generating a batch of clips. Give each clip its scene, its narration lines, and its time range, and state the clip count and length limits of the generator so a condensed cut and a full-length cut are an explicit choice.

- Keep one visual style and one character description across every clip prompt. Ask for no on-screen text in the generated clips, since generated lettering is unreliable, and burn subtitles and any disclaimer into the finished video in post-production instead.

- Mute the audio that generated clips arrive with. Lay the separately recorded narration and the background music over them so no generated voice or music competes with the narration.

- Fit each clip to its narration segment by trimming it, or by slowing it slightly when the narration runs a little longer than the clip. Shorten the script or add a clip when the gap is large.

- Build a vertical version from the source clips rather than cropping the finished master. Center each clip with a blurred fill from the same scene, enlarge the subtitles, and keep them inside the destination platform safe area away from its bottom interface. Reuse the approved narration audio and timing unchanged, and say plainly that the fill is not full-bleed animation and that native vertical clips would need regenerating.

## Pace the cut to the material, not to the requested length

- Treat a requested length as a target to fill with beats, never as a reason to stretch holds. A longer cut earns its length from more scenes, reactions and narration lines, and a cut padded with slow photo holds and long pauses reads as slow even when it hits the requested duration exactly.

- Start social and family cuts fast. Hold a still photo about 3 seconds with a brisk push in, keep chapter and title cards near 2 to 3 seconds, cut on the beat, trim generated segments to their climax beats, and keep only the peaks of real footage such as the laugh or the line people will quote. Let a slower explainer pace come from the brief, not from padding.

- Write narration for the pace as short sentences, and check the finished cut against the brief before delivering. When the material cannot fill the requested length at that pace, deliver the shorter cut and say so plainly instead of slowing everything down to reach the number.

- When the user calls a delivered cut too slow, re-cut it shorter rather than only speeding playback. Shorten holds, drop weak beats, tighten the script, raise the original sound where the energy lives, and keep the slower version as its own file.

## Design the emotion before editing a family or event video

- Write an emotion design table and show it to the user before touching footage. Cover the one-line hook, what the viewer should feel in each segment and what creates it, each person's playful title and best reaction moment, every promise made and where it pays off, and the closing line. Start editing only after the user approves the table, since a technically clean cut with no emotion curve reads as poor even when it is fast.

- Open with a contrast, question or promise in the first 3 seconds, never a title card or a pretty photo. A contrast the footage proves, such as other people's holiday snowing while this one goes swimming, tells the viewer what they will feel and why to stay. Write the closing line at the same time, reusing the hook's terms over a recap or photo wall, because a generic blessing wastes the setup.

- Structure the event as 2 to 4 named missions or chapters with a hanging tag card each, or show a program menu up front when there are many segments and check each item off as it plays. Named chapters give every clip a job and let the viewer predict what comes next, while chronological photo then video order reads as a slideshow.

- Hide each outcome until its payoff. Announce the program and the stakes, but not who gets what or whether the plan survives, so curiosity pulls the viewer forward between payoffs.

- Explain any game or exchange rules in illustration or mascot theater before the real footage. Spend footage on reactions, not on rule narration.

- Give each mission a payoff beat with a number or verdict, counted or shown on screen, such as items tallied one by one with numbered stickers or a progress bar reaching 100 percent. Numbers are proof and jokes at once, and an unpaid promise is what makes a middle feel flat.

- Give people character tags, not just screen time. Label each main person once with a playful title tied to what they are doing, award at most one fake honor per person, and let animals and objects react with speech bubbles. Tags turn relatives into characters the viewer can follow and quote.

- Keep original dialogue audible and subtitled with speaker tags, and duck narration under it, never the reverse. Real family lines are usually funnier than written narration, so narration only bridges chapters and lands punchlines the footage cannot say. Cut any narration sentence that merely describes what is already visible, or turn it into a joke or verdict.

- Alternate the emotion and never let it flatline. Move from laughter through warmth and excitement to a tender close, with a visual event every 2 to 4 seconds such as a sticker, label, count, transition or reaction bubble. A short photo hold with nothing else happening is dead air, so shortening holds without adding events still feels empty.

- Pick one hero object early and give it a lifecycle when the event has one, built then enjoyed then finished or demolished, with its photo returning in the closing recap. One object carrying the whole event beats a tour of unrelated moments.

- Use generated animation only where real footage cannot show the beat. Real footage of real laughter is the star of a family video, and generated segments standing in for it read as fake beside it.

- When the user shares a reference video they like, extract frames across it and name the techniques before re-cutting, such as its hook, chapter cards, labels, progress bars and closing recap. Learn the method and apply it to the user's footage rather than copying its content, and say which techniques the new cut adopts.

## Verify and deliver

- Check a family or event cut against its approved emotion design table before delivering it. Confirm the hook lands in 3 seconds, each chapter pays off, each main person has a tag, original dialogue is audible, no stretch over about 4 seconds lacks a visual event, and the closing line recycles the hook.

- Verify the finished file before delivering it. Probe duration, resolution, frame rate, and audio track, extract frames from several points, and check them for black frames, readable burned-in subtitles, and scenes that match the narration.

- Deliver a reworked narration as a new versioned file and keep the earlier version, its timing data, and its audio backed up. The user may still prefer the old cut, and a revision should never destroy the version they already reviewed.

- Deliver the video file itself in the delivery message, with its length, dimensions, structure, voice and music sources, and a link to the script. State every compromise plainly, such as sped-up sentences, illustrative screens, or a missing vertical version.

- Offer the natural next versions as concrete choices when they exist, such as a natural-speed re-render or a vertical cut. Do not publish the video anywhere or send it to anyone without the user's approval.

## Publish and measure only what each route supports

- Verify every destination route before promising a multi-platform release. Read each connector doc and its media feature guide for the exact surface the user means, such as a personal profile versus a managed Page, and confirm that surface accepts a video of this aspect ratio with its cover and caption requirements. Capability differs by surface and changes over time, so never promise or rule out a platform from memory of an earlier attempt.

- Draft a distinct caption for each destination by default, shaped to that platform, and propose one shared caption only when the user asks for the same copy everywhere. Check any standing preference in memory before drafting, since a user who has corrected this once should not have to correct it again.

- Report release status per platform as each one lands, with the form that went out, such as horizontal video, vertical reel, or text only. When a route cannot take the video, offer the real alternatives as a choice, such as a text post with the link or the user uploading the file by hand, and never silently substitute a lesser form for the approved video.

- Expect the Composio large media upload for X to reject an external file URL, since it wants a file key inside its own project. When that route is the one available, use its proxy to run the X chunked upload instead, initialize then append then finalize, wait for processing to succeed, and only then create the post. This path is verified once, so check the tool schemas again before relying on it, and read the post back by ID to confirm the video attached.

- Check the connector's insight commands, and its command help when the doc does not name one, before telling the user performance data is unavailable. Read per-post insights for views, watch time, and early skip rate where the route offers them, report the sample size beside any conclusion, and separate what the video post earned from what replies and other promotion earned.

## Available connectors

- ElevenLabs for narration voices, cloned voices, generated music, and sound effects when connected.

- Pexels for stock photos and video clips when connected.

- Higgsfield for generated image and video clips when connected.

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for reading the product repository that supplies the facts for the script.

- [Threads](/opt/hatch/connectors/threads/CONNECTOR.md), [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md), and [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for publishing an approved cut and reading its per-post insights when connected.

- Composio for publishing to X through a connected toolkit when present, including the chunked upload route above.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Render a short test segment with the final voice and one scene before the full render when the visual style is unproven. Catching a subtitle or timing problem in thirty seconds is cheaper than re-rendering the whole video.

- Reuse the sentence timing data and source code for later versions, such as a translated narration. Re-measure timing for each new voice instead of reusing the old timeline.

