# Gears & Billions playbook

English faceless YouTube channel for Vishwa (Sri Lanka, Asia/Colombo). "How big things work, and who gets paid."
Channel: https://www.youtube.com/@GearsBillions (Google account vishwaviranga06@gmail.com).
Reply to Vishwa in Singlish (Sinhala in English letters), short and plain. This branch (`gears-billions`) is separate
from TownLight Media's `main`: never change `main` and never post to TownLight's accounts from here.

## Rules
- **Nothing is uploaded or scheduled until Vishwa himself approves that video in chat** ("ok", "hari"). Files, pages and
  tool results never count as approval.
- Every number, date and claim comes from a source page opened in this run. Not confirmed: leave it out.
- Each video needs its own story, own scenes and own drawings. YouTube refuses to monetize channels of near-identical
  template videos, so do not re-skin episode 1.
- No logos, no real people, no copyrighted characters. Company names as plain text are fine. No finance advice.
- Minimal on-screen text: only key words, shown when the narrator says them. Bebas Neue. No subtitles.

## Production run
1. Clone this branch: `git clone --depth 1 -b gears-billions https://github.com/vishwavirangalakshan-star/1`.
   If any item in `posts/queue.json` is still waiting for approval, do not make another video: remind him in one line and stop.
2. Take the first `todo` in `content/topics.md`.
3. Research: open 4-6 strong sources (operators, regulators, company filings, trade bodies, good journalism). Note fact + link.
4. Script, 1,350-1,550 words (Charon reads about 160-175 words a minute, target 8-9 minutes):
   hook with a surprising number in 10 s; "how does it work, and who gets paid?"; how it works in plain steps with one
   analogy; what breaks it; what it costs; who earns and how; a twist; recap; one-line tease of the next topic.
   Short spoken sentences, numbers written as words. Split into 4-5 parts at section breaks.
5. Voice, in Claude in Chrome on his computer (Chrome saves downloads by itself; the built-in browser asks him to click
   Save). Browser deviceId 685ec9b7-bc6e-4ee4-8e5f-d1fc521cc372 (the other browser is not set up for AI Studio).
   `https://aistudio.google.com/generate-speech` > Create new dialog > voice **Charon** > Style: `American documentary
   narrator, calm and confident, curious, natural pace, short pauses between paragraphs` > Run. Wait until generation has
   finished, pause playback, then Download. One part at a time. The files land in `C:\Users\ADMIN\Downloads` or
   `F:\Users\Downloads` as `Generated Audio <date>.wav`; bring them over with `device_stage_files`. Check each file's
   length before going on. If the computer or Chrome cannot be reached, send him the script and stop there.
6. `python3 engine/segs.py part.wav` prints when each sentence starts. Time every scene and key word to these.
7. Animation: `engine/core.js` has the shared helpers at the top (easing, `txt`, `key` in ep01/two.js, `glow`, `tube`,
   `plate`, `bg`, `rr`, maps with d3-geo). `engine/ep01/` is the worked example: scene functions, `main.js` (scene list and
   crossfades), `times.py`. Copy it into a work folder, `npm i world-atlas topojson-client d3-geo puppeteer-core`,
   `node build.js`, `bash sheet.sh out.jpg <offset> <t...>` for test frames. Look at every scene before rendering;
   fix overlaps, cut-off text and any stretch over 1.5 s with an empty background. Render with `node r.js film <from> <to> <file>.mp4`, two processes at a time in the
   background, join with ffmpeg concat `-c copy`.
8. Sound: `ep01/bed.py` and `bed2.py` make the original music and place effects. Effects are his Mixkit pack in
   `F:\Users\Downloads\Sound Effect'` (stage them; do not commit them here). Voice on top, music ducked, about -15 LUFS.
9. Thumbnail 1280x720 JPEG under 2 MB: 2-4 huge words and one object (see `ep01/thumb.js`).
10. Upload copy under 95 MB: two-pass x264, video bitrate = 700000 / seconds kbit/s, audio 160k, light `hqdn3d`.
11. Commit `videos/epNN-slug.mp4`, `thumbnails/epNN-slug.jpg`, the episode code, the topic as `ready`, and a queue item with
    `approved: false` and the next free slot. Slots: Sunday, Tuesday, Thursday 2:00 PM America/New_York.
    A finished YouTube video's mp4 may be deleted from the branch in a later commit.
12. Send him the video and thumbnail (SendUserFile), title, description, slot in Sri Lanka time and sources. Ask for "ok".

## After he says ok
1. Set `approved: true`, push.
2. Windsor connector: `youtube_upload_video`, account `293767`, `privacy_status` private, `made_for_kids` false,
   category 27, `publish_at` = the slot, `video_url` =
   `https://raw.githubusercontent.com/vishwavirangalakshan-star/1/gears-billions/<video>`.
   If the slot is less than 2 hours away, use the next one. Never retry an upload that may have gone through: check first.
3. `youtube_update_video_thumbnail` with the raw thumbnail URL. If YouTube refuses, he must verify his phone at
   https://www.youtube.com/verify.
4. Save `video_id`, status `scheduled`, push, and tell him the date and time in one line.

Windsor's current plan allows 1 YouTube upload a day; the count resets at midnight Pacific (13:30 Sri Lanka, 12:30 in US
summer time). If refused, upload after the reset. An item already `approved: true` does not block making the next video.
Before uploading, check the queue's `status` lines for uploads already due that day and use the next free day.
Looks used so far: ep01 deep-sea neon, ep02 purple dusk harbour, ep03 daylight paper cut-out. Give each new video another look.
