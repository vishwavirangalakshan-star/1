"""Burnt-in Sinhala subtitles for TLM videos.

Sinhala runs use AF Sigiri (Unicode, shaped with Raqm); other runs (English words, numbers)
use Benmore Bold. Fonts are looked up in <repo>/fonts/ (not committed: the playbook stages
them from the user's Downloads folder), with system fallbacks.
"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont, features

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
W = 1080
Y_CENTER = 1640          # subtitle centre line (keeps clear of TikTok's bottom UI and the art)
SIZE_SI, SIZE_EN = 64, 52
MAX_W = 940


def _font(names, size, fallback):
    for n in names:
        p = os.path.join(ROOT, "fonts", n)
        if os.path.exists(p):
            return ImageFont.truetype(p, size, layout_engine=ImageFont.Layout.RAQM if features.check("raqm") else ImageFont.Layout.BASIC)
    return ImageFont.truetype(fallback, size)


def fonts():
    si = _font(["AF Sigiri.ttf", "sigiri.ttf"], SIZE_SI, "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf")
    en = _font(["BenmoreTrial-Bold.otf", "benmore.otf"], SIZE_EN, "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf")
    return si, en


def _is_si(ch):
    return 0x0D80 <= ord(ch) <= 0x0DFF or ch in "‍‌"


def runs(text):
    out, cur, cur_si = [], "", None
    for ch in text:
        kind = cur_si if ch in " .,?!:;'" and cur_si is not None else _is_si(ch)
        if cur_si is None or kind == cur_si:
            cur += ch; cur_si = kind
        else:
            out.append((cur, cur_si)); cur, cur_si = ch, kind
    if cur:
        out.append((cur, cur_si))
    return out


def render_line(text, path, f_si, f_en):
    parts = runs(text)
    d = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    widths = [d.textlength(t, font=(f_si if si else f_en)) for t, si in parts]
    total = sum(widths)
    scale = min(1.0, MAX_W / max(total, 1))
    if scale < 1.0:   # shrink long lines
        f_si = f_si.font_variant(size=int(SIZE_SI * scale)); f_en = f_en.font_variant(size=int(SIZE_EN * scale))
        widths = [d.textlength(t, font=(f_si if si else f_en)) for t, si in parts]; total = sum(widths)
    h = 170
    im = Image.new("RGBA", (W, h), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    pad = 34
    x0 = (W - total) / 2
    dr.rounded_rectangle([x0 - pad, 22, x0 + total + pad, h - 22], radius=36, fill=(8, 22, 20, 175))
    x = x0
    for (t, si), w in zip(parts, widths):
        f = f_si if si else f_en
        col = (255, 255, 255, 255) if si else (253, 191, 56, 255)
        dr.text((x, h / 2), t, font=f, fill=col, anchor="lm", stroke_width=4, stroke_fill=(0, 0, 0, 255))
        x += w
    im.save(path)


def burn(video_in, video_out, subs, workdir):
    """subs: list of (start, end, text). Re-encodes the video once with all lines overlaid."""
    if not subs:
        os.replace(video_in, video_out); return
    f_si, f_en = fonts()
    os.makedirs(workdir, exist_ok=True)
    inputs, chain = ["-i", video_in], ""
    prev = "[0:v]"
    for i, (a, b, t) in enumerate(subs):
        p = os.path.join(workdir, f"sub{i:03d}.png")
        render_line(t, p, f_si, f_en)
        inputs += ["-i", p]
        lab = f"[v{i}]"
        chain += f"{prev}[{i + 1}:v]overlay=0:{Y_CENTER - 85}:enable='between(t,{a:.2f},{b:.2f})'{lab};"
        prev = lab
    chain = chain.rstrip(";")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", chain, "-map", prev,
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", video_out], check=True)
