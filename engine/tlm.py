import cairocffi as cairo, math, subprocess, os, sys, random

W, H, FPS = 1080, 1920, 30
_sc = cairo.Context.scale
def _safe_scale(self, sx, sy=None):
    sy = sx if sy is None else sy
    f = lambda v: v if abs(v) > 1e-4 else (1e-4 if v >= 0 else -1e-4)
    _sc(self, f(sx), f(sy))
cairo.Context.scale = _safe_scale
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(os.path.dirname(HERE), "assets")

C = dict(
    bg1=(0.05, 0.17, 0.16), bg2=(0.015, 0.06, 0.055),
    cream=(0.97, 0.95, 0.90), teal=(0.06, 0.34, 0.31), tealL=(0.20, 0.66, 0.59),
    maroon=(0.56, 0.09, 0.22), maroonL=(0.82, 0.20, 0.34), gold=(0.99, 0.75, 0.22),
    ink=(0.07, 0.08, 0.09), grey=(0.62, 0.66, 0.66), map=(0.93, 0.92, 0.87),
    bk=(0.88, 0.45, 0.12), mc=(0.80, 0.15, 0.15),
)

# ---------- easing ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def seg(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)
def eout(x): return 1 - (1 - x) ** 3
def eio(x): return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def eback(x):
    c1 = 1.9; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def pop(t, a, d=0.4): return eback(seg(t, a, a + d)) if t >= a else 0.0

# ---------- primitives ----------
def rgba(ctx, col, a=1.0): ctx.set_source_rgba(col[0], col[1], col[2], a)

def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()

def text_w(ctx, s, size, font="Anton", bold=False):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    return ctx.text_extents(s)[2]

def text(ctx, s, x, y, size, col, a=1.0, scale=1.0, font="Anton", bold=False, anchor="c", stroke=None, sw=10):
    if a <= 0 or scale <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(scale, scale)
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    xb, yb, w, h, _, _ = ctx.text_extents("HXg" if False else s)
    asc = ctx.font_extents()[0] * 0.72
    fx = {"c": -xb - w / 2, "l": -xb, "r": -xb - w}[anchor]
    ctx.move_to(fx, asc / 2)
    ctx.text_path(s)
    if stroke is not None:
        rgba(ctx, stroke, a); ctx.set_line_width(sw); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
    rgba(ctx, col, a); ctx.fill()
    ctx.restore()

def pill_text(ctx, s, x, y, size, fg, bgc, a=1.0, scale=1.0, padx=34, pady=18):
    if a <= 0 or scale <= 0: return
    w = text_w(ctx, s, size)
    h = size * 0.95 + pady * 2
    ctx.save(); ctx.translate(x, y); ctx.scale(scale, scale)
    rrect(ctx, -w / 2 - padx, -h / 2, w + padx * 2, h, h / 2); rgba(ctx, bgc, a); ctx.fill()
    ctx.restore()
    text(ctx, s, x, y, size, fg, a, scale)

# ---------- background ----------
random.seed(7)
PARTS = [(random.uniform(0, W), random.uniform(0, H), random.uniform(3, 9), random.uniform(0.02, 0.07), random.uniform(0, 6.28)) for _ in range(40)]

def bg(ctx, T):
    g = cairo.RadialGradient(W / 2, H * 0.40, 60, W / 2, H * 0.45, H * 0.85)
    g.add_color_stop_rgb(0, *C["bg1"]); g.add_color_stop_rgb(1, *C["bg2"])
    ctx.set_source(g); ctx.paint()
    for (px, py, r, al, ph) in PARTS:
        y = (py - T * 18 * (r / 6)) % H
        x = px + math.sin(T * 0.5 + ph) * 14
        rgba(ctx, C["tealL"], al); ctx.arc(x, y, r, 0, 6.283); ctx.fill()
    # brand tag at top
    text(ctx, "TOWNLIGHT MEDIA", W / 2, 1745, 30, C["cream"], 0.35, font="Poppins", bold=True)

def glow(ctx, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 6.283); ctx.fill()

# ---------- props ----------
def burger(ctx, x, y, s, rot=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -150, 62, 300, 58, 28); rgba(ctx, (0.86, 0.56, 0.24)); ctx.fill()
    rrect(ctx, -168, 12, 336, 58, 29); rgba(ctx, (0.36, 0.19, 0.11)); ctx.fill()
    # cheese
    ctx.move_to(-165, -2); ctx.line_to(165, -2); ctx.line_to(165, 22)
    for i, xx in enumerate(range(150, -170, -60)):
        ctx.line_to(xx, 22); ctx.line_to(xx - 18, 52); ctx.line_to(xx - 36, 22)
    ctx.line_to(-165, 22); ctx.close_path(); rgba(ctx, (1, 0.80, 0.18)); ctx.fill()
    # lettuce
    ctx.move_to(-178, -6)
    for i in range(13):
        xx = -178 + i * 29.6
        ctx.curve_to(xx + 7, 16, xx + 22, 16, xx + 29.6, -6)
    ctx.line_to(178, -22); ctx.line_to(-178, -22); ctx.close_path(); rgba(ctx, (0.36, 0.74, 0.30)); ctx.fill()
    # top bun
    ctx.move_to(-165, -12); ctx.curve_to(-168, -165, 168, -165, 165, -12); ctx.close_path()
    rgba(ctx, (0.94, 0.63, 0.26)); ctx.fill()
    ctx.move_to(-110, -90); ctx.curve_to(-80, -125, -30, -132, 10, -130)
    ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgba(ctx, (1, 0.82, 0.5), 0.7); ctx.stroke()
    for (sx, sy, a) in [(-90, -60, .4), (-30, -95, -.3), (40, -70, .5), (95, -45, -.2), (-120, -30, .1), (20, -30, .2), (80, -100, .6), (-50, -40, -.5)]:
        ctx.save(); ctx.translate(sx, sy); ctx.rotate(a); ctx.scale(1, 0.55); ctx.arc(0, 0, 11, 0, 6.283); ctx.restore()
        rgba(ctx, (1, 0.96, 0.85)); ctx.fill()
    ctx.restore()

def price_tag(ctx, x, y, s, label, rot=-0.18):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-150, -80); ctx.line_to(110, -80); ctx.line_to(170, 0); ctx.line_to(110, 80); ctx.line_to(-150, 80); ctx.close_path()
    rgba(ctx, C["gold"]); ctx.fill_preserve(); rgba(ctx, C["ink"]); ctx.set_line_width(8); ctx.stroke()
    ctx.arc(110, 0, 14, 0, 6.283); rgba(ctx, C["ink"]); ctx.fill()
    ctx.restore()
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    text(ctx, label, -25 * s, 0, 120 * s, C["ink"])
    ctx.restore()

def shop(ctx, x, y, s, name, sign, a=1.0, lit=1.0):
    if a <= 0 or s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.push_group()
    rrect(ctx, -170, -150, 340, 300, 16); rgba(ctx, (0.90, 0.88, 0.83)); ctx.fill()
    # awning
    for i in range(8):
        ctx.move_to(-180 + i * 45, -150); ctx.line_to(-135 + i * 45, -150); ctx.line_to(-135 + i * 45, -95)
        ctx.arc(-157.5 + i * 45, -95, 22.5, 0, math.pi); ctx.close_path()
        rgba(ctx, sign if i % 2 == 0 else C["cream"]); ctx.fill()
    rrect(ctx, -50, 10, 100, 140, 8); rgba(ctx, C["teal"]); ctx.fill()
    for wx in (-145, 70):
        rrect(ctx, wx, -50, 75, 90, 8); rgba(ctx, (0.55, 0.78, 0.80)); ctx.fill()
    rrect(ctx, -205, -255, 410, 95, 18); rgba(ctx, sign); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()
    fs = 54 if len(name) < 12 else 46
    text(ctx, name, x, y - 207 * s, fs * s, C["cream"], a)

def person(ctx, x, y, s, col, T=0, walk=0.0, face=1):
    bob = abs(math.sin(T * 9)) * 8 * walk
    ctx.save(); ctx.translate(x, y - bob); ctx.scale(s * face, s)
    rrect(ctx, -32, -60, 64, 110, 30); rgba(ctx, col); ctx.fill()
    ctx.arc(0, -95, 30, 0, 6.283); rgba(ctx, (0.80, 0.60, 0.45)); ctx.fill()
    lg = math.sin(T * 9) * 18 * walk
    ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgba(ctx, C["ink"])
    ctx.move_to(-12, 45); ctx.line_to(-12 + lg, 90); ctx.stroke()
    ctx.move_to(12, 45); ctx.line_to(12 - lg, 90); ctx.stroke()
    ctx.restore()

def pin(ctx, x, y, s, col, a=1.0):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.curve_to(-20, -40, -45, -55, -45, -85)
    ctx.arc(0, -85, 45, math.pi, 0); ctx.curve_to(45, -55, 20, -40, 0, 0); ctx.close_path()
    rgba(ctx, col, a); ctx.fill()
    ctx.arc(0, -85, 18, 0, 6.283); rgba(ctx, C["cream"], a); ctx.fill()
    ctx.restore()

def lock(ctx, x, y, s, openv):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.translate(30 * openv, -38 * openv)
    ctx.arc(0, -40, 42, math.pi, 0); ctx.set_line_width(20); rgba(ctx, C["cream"]); ctx.stroke()
    ctx.move_to(-42, -40); ctx.line_to(-42, 0); ctx.move_to(42, -40); ctx.line_to(42, 0); ctx.stroke()
    ctx.restore()
    rrect(ctx, -70, -20, 140, 110, 18); rgba(ctx, C["gold"]); ctx.fill()
    ctx.arc(0, 25, 13, 0, 6.283); rgba(ctx, C["ink"]); ctx.fill()
    ctx.restore()

def phone(ctx, x, y, s, rot=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -115, -220, 230, 440, 34); rgba(ctx, C["ink"]); ctx.fill()
    rrect(ctx, -100, -200, 200, 400, 22); rgba(ctx, (0.96, 0.96, 0.95)); ctx.fill()
    ctx.restore()

def bulb(ctx, x, y, s, lit):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if lit > 0:
        glow(ctx, 0, -40, 260, C["gold"], 0.55 * lit)
        ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(8):
            ang = -math.pi / 2 + (i - 3.5) * 0.36
            r1, r2 = 150, 150 + 55 * lit
            ctx.move_to(math.cos(ang) * r1, -40 + math.sin(ang) * r1); ctx.line_to(math.cos(ang) * r2, -40 + math.sin(ang) * r2)
            rgba(ctx, C["gold"], lit); ctx.stroke()
    ctx.arc(0, -40, 110, math.pi * 0.78, math.pi * 2.22)
    ctx.line_to(48, 90); ctx.line_to(-48, 90); ctx.close_path()
    mix = tuple(C["grey"][i] * (1 - lit) + (1, 0.88, 0.35)[i] * lit for i in range(3))
    rgba(ctx, mix); ctx.fill()
    for i in range(3):
        rrect(ctx, -52, 95 + i * 26, 104, 20, 10); rgba(ctx, (0.55, 0.58, 0.60)); ctx.fill()
    ctx.restore()

def moneybag(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 20, 95, 0, 6.283); rgba(ctx, (0.55, 0.42, 0.25)); ctx.fill()
    ctx.move_to(-35, -70); ctx.line_to(35, -70); ctx.line_to(55, -115); ctx.line_to(-55, -115); ctx.close_path(); ctx.fill()
    rrect(ctx, -45, -82, 90, 20, 8); rgba(ctx, C["gold"]); ctx.fill()
    ctx.restore()
    text(ctx, "$", x, y + 22 * s, 120 * s, C["gold"])

def medal(ctx, x, y, s):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sx, col in ((-1, C["maroon"]), (1, C["maroonL"])):
        ctx.move_to(sx * 30, -60); ctx.line_to(sx * 95, -260); ctx.line_to(sx * 35, -260); ctx.line_to(sx * -20, -80); ctx.close_path()
        rgba(ctx, col); ctx.fill()
    glow(ctx, 0, 40, 260, C["gold"], 0.35)
    ctx.arc(0, 40, 150, 0, 6.283); rgba(ctx, C["gold"]); ctx.fill()
    ctx.arc(0, 40, 118, 0, 6.283); rgba(ctx, (0.93, 0.62, 0.12)); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()
    text(ctx, "#1", x, y + 40 * s, 150 * s, C["ink"])

def qmark(ctx, x, y, s, a):
    text(ctx, "?", x, y, 120 * s, C["gold"], a, stroke=C["ink"], sw=12)

LOGO = cairo.ImageSurface.create_from_png(os.path.join(ASSETS, "logo.png"))

def draw_logo_card(ctx, cx, cy, k=1.0):
    """Cream rounded card with the TLM logo, centred at (cx, cy)."""
    if k < 0.02: return
    ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
    rrect(ctx, -380, -330, 760, 660, 60); rgba(ctx, C["cream"]); ctx.fill()
    ls = 640 / LOGO.get_width()
    ctx.translate(-320, -LOGO.get_height() * ls / 2)
    ctx.scale(ls, ls); ctx.set_source_surface(LOGO, 0, 0); ctx.paint()
    ctx.restore()

def end_card(ctx, v, T, phones="070 3333 050  |  070 3333 548"):
    """Standard end card: logo, pulsing + FOLLOW, phone numbers. v = local time since it starts."""
    draw_logo_card(ctx, W / 2, 860, pop(v, 0.0, 0.5))
    fb = pop(v, 0.5) * (1 + 0.05 * math.sin(T * 7))
    pill_text(ctx, "+ FOLLOW", W / 2, 1330, 84, C["cream"], C["maroon"], seg(v, 0.5, 0.7), fb, padx=60)
    text(ctx, phones, W / 2, 1490, 54, C["cream"], seg(v, 0.8, 1.0), font="Poppins", bold=True)

OUTDUR = 0.22

def _frame(ctx, scenes, si, t, T):
    name, fn, d = scenes[si]
    bg(ctx, T)
    k = 1 - eio(seg(t, d - OUTDUR, d)) if si < len(scenes) - 1 else 1
    if k < 1:
        ctx.push_group(); fn(ctx, t, T, d); ctx.pop_group_to_source(); ctx.paint_with_alpha(k)
    else:
        fn(ctx, t, T, d)

def starts(scenes):
    s, out = 0, []
    for n, f, d in scenes: out.append(s); s += d
    return out

def still(scenes, Tg, path):
    st = starts(scenes)
    si = max(i for i in range(len(scenes)) if st[i] <= Tg)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    _frame(ctx, scenes, si, Tg - st[si], Tg); surf.write_to_png(path)

def render_scene(scenes, si, outdir):
    name, fn, d = scenes[si]; st = starts(scenes)[si]
    n = round(d * FPS)
    tmp = os.path.join(outdir, name + ".tmp.mp4"); fin = os.path.join(outdir, name + ".mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    for i in range(n):
        t = i / FPS
        ctx.save(); _frame(ctx, scenes, si, t, st + t); ctx.restore()
        surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, fin)
    else: sys.exit("ffmpeg failed " + name)
