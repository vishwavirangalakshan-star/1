# Story reel playbook (TownLight Media)

> The reels of 31 Dec 2026 - 6 Jan 2027 are finished and wait in `posts/queue.json` (slot 08:00). Do not make new ones for those days; only post them (section 6).

One cut-paper story reel a day. Finished example: `engine/story_cart.py` (reel `videos/story-cart.mp4`). Vishwa's own rules:
the reels of 31 Dec 2026 - 6 Jan 2027 are posted without waiting for his ok (he asked for this in chat on 30 Dec 2026), but
only when every check in section 5 passes; any other reel needs his ok in chat first; a cover on every platform; real logo only from `assets/logo.png`;
accurate facts; no subtitles; on screen only a few English key words that match what the voice says at that moment.
Write to him in Singlish, short and plain.

## 1. Script (Sinhala, spoken; about 2:00-2:30, never over 2:50)
- 16-18 short paragraphs, about 1,700 characters. Paragraph 1 is the hook: a surprising true fact about something everyone sees.
  Then promise ("this works in your shop too"), the story, the twist, why it works, three things a shop owner can do today
  ("එක. ... දෙක. ... තුන."), and only then TownLight Media (LED screens: we build and install), a call to WhatsApp a photo of
  the shop front, the number `බිංදුවයි හතයි බිංදුවයි, තුනයි තුනයි තුනයි තුනයි, බිංදුවයි පහයි බිංදුවයි.` and
  `TownLight Media. Be Seen, Be Remembered.`
- Years and numbers in Sinhala words. English words the way Sri Lankans use them (customers, trick, screen).
- Every fact from at least two sources opened in this run; prefer museums, encyclopedias, papers, big newspapers. Leave out what
  only one weak page says. No invented prices, clients or results for TLM.
- Caption: one surprising line + emoji, a question + "Comment කරන්න 👇", `📞 070 3333 050 | 070 3333 548`, about six hashtags
  (`#businesstips #marketing #srilanka #businesskatha #townlightmedia #fyp`).

## 2. Voice (Claude in Chrome on his computer; Chrome saves downloads by itself)
`https://aistudio.google.com/generate-speech` > new dialog > voice **Daro** > Style: `Lively storyteller, Sri Lankan Sinhala,
warm and playful, confident, energetic pace, short natural pauses` > paste the whole script with a blank line between paragraphs >
Run > wait until it is finished > pause > Download. It lands in `F:\Users\Downloads` or `C:\Users\ADMIN\Downloads` as
`Generated Audio <date> - <time>.wav`; list with `device_list_dir`, bring it with `device_stage_files`. If Chrome is not
available use the built-in browser; there he must press Save in a window on his PC, so ask him. Generate again if the length is
far from what the text needs. If the computer cannot be reached, send him the script and stop there.
Sounds: stage his Mixkit pack from `F:\Users\Downloads\Sound Effect'` and `export MIXKIT=<folder with the staged wavs>`.
Never commit those files or his voice wav.

## 3. Timing
`pip install --break-system-packages cairocffi`; the font Anton must be installed (`fc-list | grep -i anton`).
Work folder `out/<x>/`: `raw.wav`, `lines.txt` (one paragraph per line, every word written in Sinhala letters, see
`examples/story_cart/`). `python3 engine/align.py out/<x>` writes `ph.json`; read its printout and check that the exp and d
values agree. Then a copy of `engine/story_cart_voice.py` for the new name adds pauses between paragraphs (`G`) and writes
`engine/<name>_beats.json` and the voice wav.

## 4. Scenes
Copy `engine/story_cart.py`, `_build.py`, `_stills.py`, `_voice.py` to the new name (replace `story_cart` everywhere) and draw
**new** scenes for the new topic, one per paragraph; do not reuse the trolley pictures. `X(i,k,o)` = start of phrase k of
paragraph i. Tools in `engine/paper.py` (cut, word, pup, led, strip, logo) and `engine/story_pole.py` (rays, shop, street, bub,
eye, tick, cross). Characters are invented, never drawn like a named real person; no brand logos. Something should change on
screen every 2-3 seconds. Text between y 220 and 1650. Give each day another main colour and opening move. Update `NP`, the
smooth scenes (`in(14,16)`), the sound cues in `_build.py` and `THUMB` (cover: big 2-line English hook, main object large).
Look at stills of every phrase before rendering; fix overlaps and empty frames. Then
`nohup python3 engine/<name>_build.py out/<x>/voice.wav &` (about 8 minutes) and `engine/story_finish.sh <name> <public-name>`.
Look at frames of the finished file; check size 1080x1920, length, sound about -15 LUFS and peak under -1 dB.

## 5. Checks before posting (all must pass)
1. Every fact, year and number in the voice text was seen in at least two sources opened in this run.
2. Voice: made from the final text with voice Daro; `align.py` finds every paragraph, no phrase is missing, cut off or said twice
   (exp and d agree for every line), and the last line is complete. You cannot hear it, so when in doubt generate it again.
3. Phone numbers in voice text, picture and caption are exactly 070 3333 050 and 070 3333 548; the logo is right.
4. Frames of the finished file (one every 3 s) show no overlap, cut-off text, empty frame, wrong spelling or real brand logo.
5. 1080x1920, 1:45-2:50 long, sound about -15 LUFS, peak under -1 dB; the cover file opens; public links answer 200.
6. Nothing about politics, religion, a tragedy, a living person's private life or a competitor; no invented claim about TLM.
Push the engine files, video, cover copy and thumbnail (each under 100 MB) to `main` with a `posts/queue.json` item. All passed:
`approved: true` with `"approval": "standing, user in chat 2026-12-30"`. Not passed and not fixable: `approved: false`, do not
post, send him the video and say in one line what is wrong.

## 6. Posting
Post as soon as the checks pass with Windsor.ai, once each, after checking `get_action_history` for a post already made:
- Instagram `instagram_create_video_post` 17841435087442721: `videos/<p>.mp4`, `cover_url` = the thumbnail, share_to_feed true.
- Facebook `facebook_organic_create_video_post` 872818129252854: `videos/<p>-cover.mp4`, caption as description.
- TikTok `tiktok_organic_create_video_post` `_000T_ktxY_ujYw-cg76k1r7UxR-U7SBhDhk`: `videos/<p>-cover.mp4`, is_ai_generated true.
URLs: `https://raw.githubusercontent.com/vishwavirangalakshan-star/1/main/<path>`. Then mark the queue item posted, the
topic `posted`, push, and send him the video, the cover and the links, with the sources in one line. If he then asks to change
or remove it, do that in the same chat.
