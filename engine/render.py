import cairocffi as cairo, math, subprocess, os, sys, random

W, H, FPS = 1080, 1920, 30
_sc = cairo.Context.scale
def _safe_scale(self, sx, sy=None):
    sy = sx if sy is None else sy
    f = lambda v: v if abs(v) > 1e-4 else (1e-4 if v >= 0 else -1e-4)
    _sc(self, f(sx), f(sy))
cairo.Context.scale = _safe_scale
HERE = os.path.dirname(os.path.abspath(__file__))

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

# ---------- scenes (local time t) ----------
def S1(ctx, t, T, d):  # hook
    b = pop(t, 0.05, 0.5)
    by = -300 + (900 + 300) * eout(seg(t, 0.05, 0.45))
    if t >= 0.05:
        glow(ctx, W / 2, 900, 420, C["gold"], 0.25)
        burger(ctx, W / 2, by if t < 0.45 else 900 + math.sin((t - .45) * 14) * 12 * math.exp(-(t - .45) * 4), 1.45)
    text(ctx, "BURGER KING", W / 2, 470, 96, C["cream"], seg(t, 0.2, 0.5), scale=pop(t, 0.2))
    price_tag(ctx, 760, 1130, pop(t, 1.3, 0.35), "1¢")
    # catch
    k = pop(t, 4.1, 0.45)
    if t > 4.0:
        rgba(ctx, C["bg2"], 0.9 * seg(t, 4.0, 4.3)); ctx.paint()
        shop(ctx, W / 2, 1000, 1.25 * k, "McDONALD'S", C["mc"], seg(t, 4.1, 4.3))
        text(ctx, "?!", W / 2 + 330, 680, 220, C["gold"], seg(t, 5.0, 5.2), scale=pop(t, 5.0), stroke=C["ink"], sw=14)
        pill_text(ctx, "BUT... ONLY AT McDONALD'S", W / 2, 470, 64, C["cream"], C["maroon"], seg(t, 4.2, 4.4), pop(t, 4.2))

def S2(ctx, t, T, d):  # crazy plan
    a = seg(t, 0, .3)
    shop(ctx, 250, 1050, 0.95 * pop(t, 0.0), "BURGER KING", C["bk"], a)
    shop(ctx, 830, 1050, 0.95 * pop(t, 0.15), "McDONALD'S", C["mc"], a)
    # people walking from BK to McD
    cols = [C["tealL"], C["maroonL"], C["gold"], (0.5, 0.6, 0.9), C["cream"]]
    for i in range(5):
        st = 0.5 + i * 0.45
        if t > st:
            p = clamp((t - st) / 3.2)
            x = 330 + (880 - i * 75 - 330) * p
            person(ctx, x, 1300, 1.0, cols[i], T + i, walk=1 if p < 1 else 0)
    text(ctx, "CRAZY?", W / 2, 470, 150, C["gold"], seg(t, 0.4, 0.6), pop(t, 0.4), stroke=C["ink"], sw=12)
    if t > 4.6:
        pill_text(ctx, "IT WAS A PLAN", W / 2, 640, 70, C["cream"], C["maroon"], seg(t, 4.6, 4.8), pop(t, 4.6))
        bulb(ctx, W / 2, 1560, 0.55 * pop(t, 4.9), seg(t, 5.3, 5.7))

def S3(ctx, t, T, d):  # the mechanic
    # phase A: app download
    if t < 3.6:
        phone(ctx, W / 2, 1000, 1.5 * pop(t, 0), math.sin(T * 2) * 0.03)
        ctx.save(); ctx.translate(W / 2, 1000); ctx.scale(1.5, 1.5)
        rrect(ctx, -60, -120, 120, 120, 28); rgba(ctx, C["bk"]); ctx.fill()
        ctx.restore()
        text(ctx, "BK", W / 2, 1000 - 90, 90, C["cream"], seg(t, 0.2, 0.4))
        text(ctx, "NEW APP", W / 2, 1000 + 60, 60, C["ink"], seg(t, 0.3, 0.5))
        p = eio(seg(t, 0.8, 2.6))
        rrect(ctx, W / 2 - 120, 1000 + 130, 240, 26, 13); rgba(ctx, (0.85, 0.85, 0.85)); ctx.fill()
        rrect(ctx, W / 2 - 120, 1000 + 130, max(26, 240 * p), 26, 13); rgba(ctx, C["tealL"]); ctx.fill()
        text(ctx, "DOWNLOAD THE APP", W / 2, 470, 90, C["cream"], seg(t, 0.2, 0.4), pop(t, 0.2))
        return
    u = t - 3.6
    # map card
    cx, cy, cw, ch = 90, 600, 900, 1000
    ca = seg(u, 0, 0.3)
    ctx.save()
    rrect(ctx, cx, cy, cw, ch, 40); ctx.clip()
    rgba(ctx, C["map"], ca); ctx.paint()
    rgba(ctx, (1, 1, 1), ca); ctx.set_line_width(46)
    for xx in (260, 640, 900): ctx.move_to(xx, cy); ctx.line_to(xx, cy + ch); ctx.stroke()
    for yy in (760, 1150, 1450): ctx.move_to(cx, yy); ctx.line_to(cx + cw, yy); ctx.stroke()
    for (bx, by, bw, bh) in [(120, 820, 110, 300), (300, 820, 300, 120), (300, 990, 140, 130), (680, 1190, 190, 230), (300, 1190, 300, 230), (120, 1190, 110, 230), (680, 640, 190, 90)]:
        rrect(ctx, bx, by, bw, bh, 14); rgba(ctx, (0.84, 0.86, 0.80), ca); ctx.fill()
    ctx.restore()
    mx, my = 640, 1150      # McD
    bkx, bky = 260, 760     # BK
    # 600ft radius
    if u > 0.5:
        rr = 230 * eout(seg(u, 0.5, 1.1))
        pulse = 0.5 + 0.5 * math.sin(T * 5)
        rgba(ctx, C["mc"], 0.16 + 0.06 * pulse); ctx.arc(mx, my, rr, 0, 6.283); ctx.fill()
        ctx.set_dash([18, 14]); ctx.set_line_width(6); rgba(ctx, C["mc"], 0.9); ctx.arc(mx, my, rr, 0, 6.283); ctx.stroke(); ctx.set_dash([])
    pin(ctx, mx, my, 1.0 * pop(u, 0.2), C["mc"])
    if u > 0.3:
        pill_text(ctx, "McDONALD'S", mx, my + 50, 40, C["cream"], C["mc"], seg(u, 0.3, 0.5), padx=20, pady=10)
    text(ctx, "600 FT", W / 2, 470, 150, C["gold"], seg(u, 1.4, 1.6), pop(u, 1.4), stroke=C["ink"], sw=12)
    # user dot path: from bottom-right into circle
    ux0, uy0 = 900, 1550
    ux1, uy1 = 760, 1250
    p1 = eio(seg(u, 0.9, 2.7))
    ux, uy = ux0 + (ux1 - ux0) * p1, uy0 + (uy1 - uy0) * p1
    # unlock
    unl = seg(u, 3.3, 3.8)
    # route to BK
    route = [(ux1, uy1), (900, 1150), (900, 1150)]
    pts = [(ux1, uy1), (640, 1250), (640, 1150), (640, 760), (bkx, 760)]
    rp = eio(seg(u, 5.1, 8.6))
    if u > 5.1:
        # draw partial polyline
        L = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
        tot = sum(L); dist = tot * rp
        ctx.move_to(*pts[0]); acc = 0; ex, ey = pts[0]
        for i in range(len(L)):
            if acc + L[i] <= dist:
                ctx.line_to(*pts[i + 1]); acc += L[i]; ex, ey = pts[i + 1]
            else:
                f = (dist - acc) / L[i]
                ex = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f; ey = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f
                ctx.line_to(ex, ey); break
        ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        rgba(ctx, (0.15, 0.45, 0.95)); ctx.stroke()
        ux, uy = ex, ey
    pin(ctx, bkx, bky, 1.0 * pop(u, 4.8), C["bk"])
    if u > 4.9:
        pill_text(ctx, "BURGER KING", bkx, bky + 50, 40, C["cream"], C["bk"], seg(u, 4.9, 5.1), padx=20, pady=10)
    # user dot
    if u > 0.8:
        s = pop(u, 0.8)
        rgba(ctx, (0.15, 0.45, 0.95), 0.25); ctx.arc(ux, uy, 44 * s, 0, 6.283); ctx.fill()
        rgba(ctx, (1, 1, 1)); ctx.arc(ux, uy, 24 * s, 0, 6.283); ctx.fill()
        rgba(ctx, (0.15, 0.45, 0.95)); ctx.arc(ux, uy, 17 * s, 0, 6.283); ctx.fill()
    # unlock popup
    if 2.9 < u < 4.9:
        k = pop(u, 2.9) * (1 - seg(u, 4.5, 4.9))
        rrect(ctx, W / 2 - 300 * k, 300 + 0, 600 * k, 0, 0)
        ctx.save(); ctx.translate(W / 2, 1000)
        ctx.scale(k, k)
        rrect(ctx, -300, -230, 600, 460, 40); rgba(ctx, C["ink"], 0.92); ctx.fill()
        ctx.restore()
        lock(ctx, W / 2, 950, 1.1 * k, unl)
        text(ctx, "1¢ WHOPPER UNLOCKED", W / 2, 1130, 56 * k if k > 0 else 0, C["gold"], seg(u, 3.2, 3.4))
    if u > 7.6:
        pill_text(ctx, "→ NEAREST BURGER KING", W / 2, 640, 56, C["cream"], (0.15, 0.45, 0.95), seg(u, 7.6, 7.8), pop(u, 7.6))

def S4(ctx, t, T, d):  # results
    if t < 7.4:
        # confused staff
        a = seg(t, 0, .3) * (1 - seg(t, 7.1, 7.4))
        ctx.save(); ctx.translate(W / 2, 1050); ctx.rotate(math.sin(T * 2.5) * 0.08)
        rrect(ctx, -150, -60, 300, 380, 120); rgba(ctx, C["mc"], a); ctx.fill()
        ctx.arc(0, -170, 125, 0, 6.283); rgba(ctx, (0.80, 0.60, 0.45), a); ctx.fill()
        # cap
        ctx.arc(0, -205, 130, math.pi, 2 * math.pi); rgba(ctx, C["ink"], a); ctx.fill()
        rrect(ctx, 0, -215, 190, 30, 14); ctx.fill()
        # eyes + mouth
        for ex in (-45, 45):
            rgba(ctx, (1, 1, 1), a); ctx.arc(ex, -160, 26, 0, 6.283); ctx.fill()
            rgba(ctx, C["ink"], a); ctx.arc(ex + math.sin(T * 3) * 8, -160, 12, 0, 6.283); ctx.fill()
        ctx.set_line_width(10); ctx.move_to(-35, -90); ctx.curve_to(-15, -105, 15, -75, 35, -95); ctx.stroke()
        ctx.restore()
        for i, (qx, qy) in enumerate([(300, 720), (790, 690), (860, 900), (220, 930)]):
            k = pop(t, 0.4 + i * 0.6)
            qmark(ctx, qx, qy + math.sin(T * 4 + i) * 10, 1.1 * k, a)
        text(ctx, "STAFF: ???", W / 2, 470, 120, C["cream"], a * seg(t, 0.2, 0.4), pop(t, 0.2))
        return
    u = t - 7.4
    # 9 days badge
    pill_text(ctx, "IN JUST 9 DAYS", W / 2, 470, 72, C["cream"], C["maroon"], seg(u, 0.2, 0.4), pop(u, 0.2))
    if u < 6.4:
        p = eio(seg(u, 1.0, 3.8))
        n = int(1500000 * p)
        s = "{:,}".format(n)
        sc = 1 + 0.06 * math.sin(T * 10) * (1 if 1.0 < u < 3.8 else 0)
        glow(ctx, W / 2, 900, 450, C["gold"], 0.18 * seg(u, 3.6, 4.0))
        text(ctx, s, W / 2, 880, 190, C["gold"], seg(u, 0.4, 0.6), sc, stroke=C["ink"], sw=10)
        text(ctx, "APP DOWNLOADS", W / 2, 1040, 76, C["cream"], seg(u, 0.5, 0.7))
        if u > 4.4:
            medal(ctx, W / 2, 1380, 0.8 * pop(u, 4.4))
            text(ctx, "APP STORE", W / 2, 1600, 64, C["cream"], seg(u, 4.6, 4.8))
    else:
        v = u - 6.4
        text(ctx, "FOOT TRAFFIC", W / 2, 680, 100, C["cream"], seg(v, 0, .2), pop(v, 0))
        vals = [0.42, 0.50, 0.46, 0.55, 1.0]
        bw, gap, base = 120, 40, 1450
        x0 = W / 2 - (5 * bw + 4 * gap) / 2
        for i, vv in enumerate(vals):
            hh = 560 * vv * eout(seg(v, 0.2 + i * 0.12, 0.8 + i * 0.12))
            rrect(ctx, x0 + i * (bw + gap), base - hh, bw, hh, 18)
            rgba(ctx, C["maroonL"] if i == 4 else C["tealL"], 1 if i == 4 else 0.55); ctx.fill()
        text(ctx, "HIGHEST IN 4+ YEARS", W / 2, 1560, 66, C["gold"], seg(v, 1.0, 1.2), pop(v, 1.0))

def S5(ctx, t, T, d):  # lesson
    # seesaw
    px, py = W / 2, 1300
    ang = -0.20 * eback(seg(t, 3.2, 4.0)) if t > 3.2 else 0.12 * seg(t, 0.4, 0.9)
    a = seg(t, 0, .3)
    ctx.move_to(px, py); ctx.line_to(px - 70, py + 130); ctx.line_to(px + 70, py + 130); ctx.close_path(); rgba(ctx, C["grey"], a); ctx.fill()
    ctx.save(); ctx.translate(px, py); ctx.rotate(ang)
    rrect(ctx, -420, -22, 840, 44, 22); rgba(ctx, C["cream"], a); ctx.fill()
    ctx.restore()
    # objects on ends
    lx, ly = px - 330 * math.cos(ang), py - 330 * math.sin(ang)
    rx, ry = px + 330 * math.cos(ang), py + 330 * math.sin(ang)
    moneybag(ctx, rx, ry - 120, 1.0 * pop(t, 0.3))
    bulb(ctx, lx, ly - 160, 0.95 * pop(t, 2.6), seg(t, 3.0, 3.4))
    text(ctx, "BUDGET", rx, ry + 90, 52, C["cream"], seg(t, 0.5, 0.7))
    text(ctx, "IDEA", lx, ly + 90, 52, C["gold"], seg(t, 2.8, 3.0))
    if t < 6.5:
        text(ctx, "IDEA > BUDGET", W / 2, 470, 140, C["gold"], seg(t, 3.6, 3.8) * (1 - seg(t, 6.2, 6.5)), pop(t, 3.6), stroke=C["ink"], sw=12)
    else:
        text(ctx, "DON'T FIGHT YOUR COMPETITOR", W / 2, 440, 72, C["cream"], seg(t, 6.5, 6.7), pop(t, 6.5))
        pill_text(ctx, "MAKE THEM YOUR AD", W / 2, 620, 92, C["cream"], C["maroon"], seg(t, 9.5, 9.7), pop(t, 9.5))

def S6(ctx, t, T, d):  # CTA
    if t < 4.0:
        k = pop(t, 0.0) * (1 - seg(t, 3.7, 4.0))
        ctx.save(); ctx.translate(W / 2, 950); ctx.scale(k, k); ctx.rotate(math.sin(T * 3) * 0.03)
        rrect(ctx, -380, -230, 760, 400, 60); rgba(ctx, C["cream"]); ctx.fill()
        ctx.move_to(-180, 160); ctx.line_to(-260, 290); ctx.line_to(-60, 160); ctx.close_path(); ctx.fill()
        ctx.restore()
        text(ctx, "SRI LANKA?", W / 2, 880, 110 * k if k else 0, C["maroon"])
        for i in range(3):
            yy = 1010 - abs(math.sin(T * 6 + i * 0.8)) * 22
            rgba(ctx, C["teal"], k); ctx.arc(W / 2 - 70 + i * 70, yy, 22 * k, 0, 6.283); ctx.fill()
        pill_text(ctx, "COMMENT YOUR IDEA", W / 2, 470, 76, C["cream"], C["maroon"], seg(t, 2.3, 2.5) * (1 - seg(t, 3.7, 4.0)), pop(t, 2.3))
        return
    u = t - 4.0
    if u < 5.6:
        a = 1 - seg(u, 5.3, 5.6)
        text(ctx, "NEXT STORY", W / 2, 470, 90, C["gold"], seg(u, 0, .2) * a, pop(u, 0))
        ctx.save(); ctx.translate(W / 2, 950); k = pop(u, 0.2); ctx.scale(k * a, k * a)
        rrect(ctx, -420, -260, 840, 520, 50); rgba(ctx, C["ink"], 0.85); ctx.fill()
        ctx.restore()
        text(ctx, "$4,000 VIDEO", W / 2, 820, 110, C["cream"], seg(u, 1.4, 1.6) * a)
        text(ctx, "↓", W / 2, 950, 100, C["gold"], seg(u, 2.2, 2.4) * a)
        text(ctx, "$1 BILLION COMPANY", W / 2, 1080, 92, C["gold"], seg(u, 2.8, 3.0) * a, pop(u, 2.8))
        return
    v = u - 5.6
    # end card with logo
    k = pop(v, 0.0, 0.5)
    if k < 0.02: return
    ctx.save(); ctx.translate(W / 2, 860); ctx.scale(k, k)
    rrect(ctx, -380, -330, 760, 660, 60); rgba(ctx, C["cream"]); ctx.fill()
    ls = 640 / LOGO.get_width()
    ctx.translate(-320, -LOGO.get_height() * ls / 2)
    ctx.scale(ls, ls); ctx.set_source_surface(LOGO, 0, 0); ctx.paint()
    ctx.restore()
    fb = pop(v, 0.5) * (1 + 0.05 * math.sin(T * 7))
    pill_text(ctx, "+ FOLLOW", W / 2, 1330, 84, C["cream"], C["maroon"], seg(v, 0.5, 0.7), fb, padx=60)
    text(ctx, "070 3333 050  |  070 3333 548", W / 2, 1490, 54, C["cream"], seg(v, 0.8, 1.0), font="Poppins", bold=True)

LOGO = cairo.ImageSurface.create_from_png(os.path.join(HERE, "logo.png"))

# durations (seconds) — re-timed to the voice file later
SCENES = [("s1", S1, 7.0), ("s2", S2, 7.6), ("s3", S3, 13.8), ("s4", S4, 16.9), ("s5", S5, 12.4), ("s6", S6, 12.8)]
OUTDUR = 0.22

def frame(ctx, si, t, T):
    name, fn, d = SCENES[si]
    bg(ctx, T)
    k = 1 - eio(seg(t, d - OUTDUR, d)) if si < len(SCENES) - 1 else 1
    if k < 1:
        ctx.push_group(); fn(ctx, t, T, d); ctx.pop_group_to_source(); ctx.paint_with_alpha(k)
    else:
        fn(ctx, t, T, d)

def starts():
    s, out = 0, []
    for n, f, d in SCENES: out.append(s); s += d
    return out

def still(Tg, path):
    st = starts()
    si = max(i for i in range(len(SCENES)) if st[i] <= Tg)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    frame(ctx, si, Tg - st[si], Tg); surf.write_to_png(path)

def render_scene(si, outdir):
    name, fn, d = SCENES[si]; st = starts()[si]
    n = round(d * FPS)
    tmp = os.path.join(outdir, name + ".tmp.mp4"); fin = os.path.join(outdir, name + ".mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    for i in range(n):
        t = i / FPS
        ctx.save(); frame(ctx, si, t, st + t); ctx.restore()
        surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, fin)
    else: sys.exit("ffmpeg failed " + name)

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "stills":
        os.makedirs("stills", exist_ok=True)
        for tg in sys.argv[2:]:
            still(float(tg), f"stills/{float(tg):05.1f}.png")
    elif cmd == "scene":
        os.makedirs("out", exist_ok=True)
        for s in sys.argv[2:]: render_scene(int(s), "out")
