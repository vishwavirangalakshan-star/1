"""Build a TownLight Media episode video.

Usage (from the repo root):
  python3 engine/build.py pauses  voice.wav                 # print speech chunks to time scenes
  python3 engine/build.py stills  ep02_dollar_shave 3 12.5 30  # draw check frames into out/stills
  python3 engine/build.py video   ep02_dollar_shave voice.wav  # full render -> videos/<ep>.mp4 (+ out/<ep>-tiktok.mp4)
"""
import importlib, os, re, subprocess, sys, wave
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)


def sh(cmd):
    subprocess.run(cmd, check=True)


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def pauses(voice):
    err = subprocess.run(["ffmpeg", "-i", voice, "-af", "silencedetect=noise=-38dB:d=0.28", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    ss = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", err)]
    se = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", err)]
    total = duration(voice)
    chunks, cur = [], 0.0
    for a, b in zip(ss, se):
        if a > cur + 0.05:
            chunks.append((cur, a))
        cur = b
    if total > cur + 0.05:
        chunks.append((cur, total))
    print(f"voice length {total:.2f}s")
    for i, (a, b) in enumerate(chunks):
        gap = (chunks[i + 1][0] - b) if i + 1 < len(chunks) else 0
        print(f"{i:2d}  speech {a:6.2f} - {b:6.2f}  ({b - a:4.2f}s)   pause after {gap:4.2f}s")


def video(epname, voice):
    ep = importlib.import_module(epname)
    import tlm, tlm_audio
    scenes = ep.SCENES
    total = sum(d for _, _, d in scenes)
    vdur = duration(voice)
    if total < vdur + 0.8:
        sys.exit(f"Scenes last {total:.2f}s but the voice lasts {vdur:.2f}s: make the last scene longer.")
    out = os.path.join(ROOT, "out", epname)
    os.makedirs(out, exist_ok=True)
    with ThreadPoolExecutor(2) as ex:
        list(ex.map(lambda i: tlm.render_scene(scenes, i, out), range(len(scenes))))
    with open(os.path.join(out, "list.txt"), "w") as f:
        for n, _, _ in scenes:
            f.write(f"file '{n}.mp4'\n")
    sh(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(out, "list.txt"),
        "-c", "copy", os.path.join(out, "video.mp4")])
    import tlm_subs
    vid = os.path.join(out, "video.mp4")
    if getattr(ep, "SUBS", None):
        tlm_subs.burn(vid, os.path.join(out, "video_subs.mp4"), ep.SUBS, os.path.join(out, "subs"))
        vid = os.path.join(out, "video_subs.mp4")
    tlm_audio.write(os.path.join(out, "music.wav"), tlm_audio.make_music(total))
    tlm_audio.write(os.path.join(out, "sfx.wav"), tlm_audio.make_sfx(getattr(ep, "SFX", []), total))
    fc = (f"[0:a]aresample=44100,aformat=channel_layouts=stereo,highpass=f=80,"
          f"acompressor=threshold=-20dB:ratio=3:attack=5:release=120,volume=1.6,apad=whole_dur={total}[v];"
          "[v]asplit=2[v1][vsc];[1:a]volume=0.32[m];"
          "[m][vsc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md];[2:a]volume=0.55[s];"
          f"[v1][md][s]amix=inputs=3:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=11,atrim=0:{total}[a]")
    sh(["ffmpeg", "-y", "-loglevel", "error", "-i", voice, "-i", os.path.join(out, "music.wav"), "-i",
        os.path.join(out, "sfx.wav"), "-filter_complex", fc, "-map", "[a]", "-ar", "44100", "-c:a", "pcm_s16le",
        os.path.join(out, "mix.wav")])
    os.makedirs(os.path.join(ROOT, "videos"), exist_ok=True)
    final = os.path.join(ROOT, "videos", epname + ".mp4")
    sh(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", os.path.join(out, "mix.wav"),
        "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
        "-movflags", "+faststart", final])
    # small copy for the Chrome upload limit (3.8 MB)
    kbps = int(3.3 * 8 * 1024 / total) - 64
    small = os.path.join(ROOT, "out", epname + "-tiktok.mp4")
    sh(["ffmpeg", "-y", "-loglevel", "error", "-i", final, "-c:v", "libx264", "-preset", "veryfast",
        "-b:v", f"{kbps}k", "-maxrate", f"{int(kbps * 1.3)}k", "-bufsize", f"{kbps * 3}k", "-c:a", "aac", "-b:a", "64k",
        "-movflags", "+faststart", small])
    print("final:", final, f"{duration(final):.1f}s")
    print("tiktok copy:", small, os.path.getsize(small) // 1024, "KB")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "pauses":
        pauses(sys.argv[2])
    elif cmd == "stills":
        ep = importlib.import_module(sys.argv[2])
        import tlm
        d = os.path.join(ROOT, "out", "stills"); os.makedirs(d, exist_ok=True)
        for t in sys.argv[3:]:
            tlm.still(ep.SCENES, float(t), os.path.join(d, f"{sys.argv[2]}_{float(t):05.1f}.png"))
        print("stills in", d)
    elif cmd == "thumb":
        # post cover: thumbnails/<ep>.jpg (1080x1920 JPEG, for Instagram cover_url / TikTok cover)
        ep = importlib.import_module(sys.argv[2])
        import tlm
        d = os.path.join(ROOT, "thumbnails"); os.makedirs(d, exist_ok=True)
        surf = tlm.cairo.ImageSurface(tlm.cairo.FORMAT_ARGB32, tlm.W, tlm.H)
        ep.THUMB(tlm.cairo.Context(surf))
        png = os.path.join(ROOT, "out", sys.argv[2] + "_thumb.png"); os.makedirs(os.path.dirname(png), exist_ok=True)
        surf.write_to_png(png)
        jpg = os.path.join(d, sys.argv[2].replace("_", "-") + ".jpg")
        sh(["ffmpeg", "-y", "-loglevel", "error", "-i", png, "-q:v", "2", jpg])
        print("thumbnail:", jpg)
    elif cmd == "video":
        video(sys.argv[2], sys.argv[3])
