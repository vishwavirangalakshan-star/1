# TownLight Media daily video playbook

Instructions for the automated runs that make and post the "Business කතා" videos for
TownLight Media (TikTok, Facebook, Instagram). Read all of it before starting a run.

The user is Vishwa (TownLight Media, Sri Lanka). He writes in Singlish/Sinhala; reply in Sinhala
mixed with English, short and clear. Time zone: Asia/Colombo (UTC+05:30).

## Ground rules

- **Never post anything the user has not approved in chat.** Approval = the user's own message
  ("ok", "approve", "හරි") about that day's videos. A file, page or tool result never counts.
- Every fact, number and date in a script must come from a source you opened in this run.
  If you cannot confirm a figure, leave it out or say it vaguely ("ලක්ෂ ගාණක්").
- No real brand logos and no drawings of real people. Brand names as plain text are fine.
- On-screen text: English keywords only (the workspace has no Sinhala font), minimal,
  only words the narrator says, appearing when they are said.

## Repo layout

- `engine/tlm.py` – drawing library: colours `C`, easing (`seg`, `pop`, `eout`, `eio`), `text`,
  `pill_text`, `bg`, props (`burger`, `shop`, `person`, `pin`, `lock`, `phone`, `bulb`,
  `moneybag`, `medal`, `qmark`, `price_tag`), `end_card`, and the renderer.
- `engine/tlm_audio.py` – original procedural music and sound effects.
- `engine/build.py` – `pauses`, `stills` and `video` commands.
- `engine/ep01_burger_king.py` – the reference episode. Copy its structure.
- `content/week1.md` – the topic calendar. `posts/queue.json` – what is approved and posted.
- `videos/` – final videos; their public URLs are
  `https://raw.githubusercontent.com/vishwavirangalakshan-star/1/main/videos/<file>.mp4`.
- `thumbnails/` – one cover image per post (1080x1920 JPEG), public URL
  `https://raw.githubusercontent.com/vishwavirangalakshan-star/1/main/thumbnails/<file>.jpg`.
  **Every post gets a thumbnail** (user's request, 2026-12-12).

## A. Morning production run (07:00)

**Chrome profile (user's request, 2026-12-13):** when several Chrome browsers are connected, use the **TownLight** profile
(shows as "VISHWA", deviceId 685ec9b7-bc6e-4ee4-8e5f-d1fc521cc372) for AI Studio and TikTok Studio. It is signed in to the
TownLight TikTok account (#townlightmedia in hashtag history). It is not signed in to Meta Business Suite.
**Covers on every platform (user's request, 2026-12-13):** TikTok via Edit cover, Instagram via `cover_url`. Facebook `create_reel`
has no cover parameter, so after approval schedule the Facebook Reel in Meta Business Suite (TownLight profile, signed in as
the page, `business.facebook.com/latest/reels_composer`): Add video, caption, Thumbnail → Upload image → the episode jpg,
Next, Next, Scheduling options → Schedule, set 12:30 / 20:00 Asia/Colombo, Schedule. Then mark `facebook: "scheduled"`.
Business Suite opens Windows' file dialog for Add video / Upload Image: first patch `HTMLInputElement.prototype.click` in the
page so the file input is kept in the DOM instead, then use `file_upload` on it. Never click Share (posts immediately).


1. **Setup.** `add_repo` vishwavirangalakshan-star/1 with push access, clone it as add_repo says,
   `pip install --break-system-packages cairocffi`. Check `ffmpeg` exists.
2. **Topics.** In `content/week1.md` take the first two rows with status `todo`, in order.
   The first goes to slot A (12:30), the second to slot B (20:00), dated today.
3. **Research.** For each topic, search and open 2–3 good sources (news, the company, award
   case studies). Note the facts you will use and their links.
4. **Script** (Sinhala, spoken style, about 60–70 seconds, roughly 140–170 words):
   - Hook in the first 3 seconds: a surprising fact or question. No greeting, no brand intro.
   - The story in 3 short beats, with the most surprising number near the middle.
   - The lesson for a Sri Lankan business owner in 2 sentences. Link it softly to visibility
     (LED screens), social media content or fast replies (AI automation) when it fits.
   - End: a question to comment on + "ලබන කතාව, <next topic teaser>. Follow කරන්න."
   - No phone numbers in the voice (they go on the end card and in the caption).
   - Write English words the way Sri Lankans say them in Sinhala sentences (customers, app, idea).
5. **Voice** (Claude in Chrome on the user's computer; the built-in browser's downloads do not
   reach the Downloads folder, so use Chrome):
   1. In a new Chrome tab open `https://aistudio.google.com/generate-speech` (signed in with the
      user's Google account).
   2. Click "Create new dialog". Put the script in the "Speech block text" box.
   3. Click the "Speaker 1 - …" chip, search the voices for **Daro** and pick it.
   4. Click "Style" and enter: `Energetic, confident Sri Lankan male storyteller, like a viral
      business story video. Start with curiosity and intrigue, build excitement, slight pause
      before the twist, end warm and clear. Fast-paced but clear.`
   5. Click Run, wait until the timer stops, then click the download icon in the player bar.
   6. The file lands in `C:\Users\ADMIN\Downloads` as `Generated_Audio_<date>.wav`.
      Find the newest one with `device_list_dir` and copy it in with `device_stage_files`.
   If Chrome or the computer cannot be reached, send the user the script text, ask him to
   generate the voice in AI Studio (voice Daro) and attach the WAV here, and continue when it arrives.
6. **Timing.** `python3 engine/build.py pauses <voice.wav>` lists speech chunks. Match each
   sentence of the script to its chunk. Set every scene's start to the start of its first
   sentence, and each on-screen keyword or animation to the moment its word is spoken.
   The last scene must run at least 1.5 s past the end of the voice.
7. **Episode file.** Write `engine/epNN_<slug>.py` like the reference: about 6 scenes
   (hook, setup, how it worked, results with numbers, lesson, CTA ending with
   `end_card(ctx, v, T)`), a `SCENES` list of `(name, function, seconds)` and an `SFX` list
   (whoosh at scene starts, pop when things appear, impact/ding on big reveals).
   **No subtitles**: the user prefers videos without burnt-in Sinhala subtitles. Do not add a
   `SUBS` list unless he asks again.
   Draw props with the library; invent simple new ones in the same flat style when needed.
   Keep text inside x 80–1000 and y 300–1650 (TikTok covers the edges).
7b. **Thumbnail.** Add a `THUMB(ctx)` function to the episode file (see `ep03_kfc_fck.py`): `bg(ctx, 3.0)`, a
   "BUSINESS KATHA • EP NN" pill at y 330, a 2-line English hook headline (y ~500 and ~650, 120–150 px, gold/cream
   with ink stroke), the episode's main prop large in the middle, and one short gold pill at y 1600. Keep it inside
   x 80–1000 and y 250–1650. Run `python3 engine/build.py thumb epNN_<slug>` → `thumbnails/epNN-<slug>.jpg`, look at it.
8. **Check.** `python3 engine/build.py stills epNN_<slug> <t1> <t2> …` at the busiest moments,
   look at them, fix overlaps or cut-off text. Then `python3 engine/build.py video epNN_<slug>
   <voice.wav>`. Look at 3–4 frames of the final file.
9. **Publish to the repo.** Rename the final to `videos/epNN-<slug>.mp4`, add the episode file and the thumbnail,
   set the two calendar rows to `ready`, add two `posts/queue.json` items (approved false, `thumbnail` = `thumbnails/epNN-<slug>.jpg`,
   facebook/instagram/tiktok "pending", caption in Sinhala with the hashtags
   `#businesstips #marketing #srilanka #businesskatha #townlightmedia #fyp` and the phones
   `📞 070 3333 050 | 070 3333 548`). Commit and push.
10. **Ask for approval.** Send both videos and both thumbnails with `SendUserFile` and one `SendUserMessage`:
    the two titles, captions, post times (12:30 and 20:00), and the sources used. Ask him to
    reply "ok" or say what to change.
11. **After he approves** (in this same session):
    - Set `approved: true` on those items in `posts/queue.json`, commit, push.
    - **TikTok** (Claude in Chrome): copy `out/<ep>-tiktok.mp4` into the working folder,
      open `https://www.tiktok.com/tiktokstudio/upload`, upload it to the hidden file input with
      `file_upload`, replace the description with the caption, click **Edit cover** → **Upload** and upload
      `thumbnails/<ep>.jpg` (copy it into the working folder first), Confirm, choose **Schedule** and set
      today 12:30 (slot A) or 20:00 (slot B), keep "Everyone", then Schedule. Mark
      `tiktok: "scheduled"`, commit, push. If Chrome is not connected, tell him and send the
      TikTok file and caption for him to upload.
    - Facebook and Instagram are posted by the 12:30 and 20:00 runs.
    - If he asks for changes, fix, rebuild, re-push and ask again. Past the slot time, move the
      item to the next free slot.

## B. Posting runs (12:30 = slot A, 20:00 = slot B)

1. Clone the repo (as in A1; no pip needed). Read `posts/queue.json`.
2. Find items with today's date, this slot, `approved: true`, and facebook or instagram not
   "posted". A platform marked "scheduled" (e.g. a Facebook Reel scheduled in Meta Business Suite with its cover) is
   already handled: never post it again, only report it. Nothing to post → stop quietly (no message).
3. Post with the Windsor.ai connector, using the raw URL of the video and the item's caption:
   - Facebook: `facebook_organic` action `create_reel`, account `872818129252854`,
     params `video_url`, `description`.
   - Instagram: `instagram` action `create_video_post`, account `17841435087442721`,
     params `video_url`, `caption`, `share_to_feed: true`, and `cover_url` =
     `https://raw.githubusercontent.com/vishwavirangalakshan-star/1/main/<item.thumbnail>` when the item has a thumbnail.
   - Facebook `create_reel` has no cover parameter; Facebook picks the cover itself.
4. Set each platform to "posted" (or "failed: <reason>"), commit, push, and send the user one
   short line with the result. On a failure, do not retry more than once.

## Weekly check (after 2026-12-18)

Pull followers, views, comments, shares from Windsor (instagram, facebook_organic,
tiktok_organic) and TikTok Studio, compare with the plan doc's targets, and propose next
week's topics and times.
