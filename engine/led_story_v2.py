"""Story 2: two clothing shops on one road (example story). s(i) = start of beat i in the voice; beats listed in L."""
import json, os
import led_story_v1 as V
from led_story_v1 import *
L = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "led_story_v2_beats.json")))
def s(i): return L[i]

SHIRT = (.93, .66, .28); BROWN = (.33, .23, .18); NIGHTC = (.02, .04, .09)
DC = [C["maroonL"], BLUE, C["tealL"], C["gold"], (.55, .30, .65), (.90, .50, .62)]
def sunil(ctx, x, y, sc, T, **k):
    acc = k.pop("acc", ()); fig(ctx, x, y, sc, T, top=SHIRT, bottom=BROWN, acc=("mou",) + tuple(acc), **k)


def dress(ctx, x, y, sc, col, a=1.0, sway=0.0):
    """hanging dress, y = neckline"""
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(sway); ctx.scale(sc, sc)
    ctx.move_to(-34, 0); ctx.curve_to(-15, 22, 15, 22, 34, 0); ctx.line_to(72, 34); ctx.line_to(52, 68); ctx.line_to(36, 56); ctx.line_to(34, 112); ctx.line_to(86, 262); ctx.curve_to(40, 282, -40, 282, -86, 262)
    ctx.line_to(-34, 112); ctx.line_to(-36, 56); ctx.line_to(-52, 68); ctx.line_to(-72, 34); ctx.close_path(); rgba(ctx, col, a); ctx.fill()
    ctx.move_to(-34, 106); ctx.line_to(34, 106); ctx.line_to(34, 122); ctx.line_to(-34, 122); ctx.close_path(); rgba(ctx, C["cream"], .85 * a); ctx.fill()
    for i in range(5): ctx.new_sub_path(); ctx.arc(-46 + i * 23, 225 - abs(i - 2) * 5, 6, 0, 6.283); rgba(ctx, C["cream"], .7 * a); ctx.fill()
    ctx.restore()


_ad = V.ad
def ad2(ctx, w, h, kind, T):
    if not kind.startswith("d:") and kind not in ("offer", "school", "party", "newyear"): return _ad(ctx, w, h, kind, T)
    u = h / 300; col = {"offer": C["maroon"], "school": (.16, .42, .75), "party": (.38, .14, .45), "newyear": (.93, .60, .12)}.get(kind) or [(.98, .86, .70), (.80, .90, .97), (.80, .94, .88), (.45, .18, .28), (.93, .86, .97), (.98, .90, .92)][int(kind[2:])]
    rgba(ctx, col); ctx.rectangle(0, 0, w, h); ctx.fill()
    for i in range(6):
        xx = (i * w / 3 + T * w * .13) % (w * 1.6) - w * .3; ctx.move_to(xx, 0); ctx.line_to(xx + w * .1, 0); ctx.line_to(xx - w * .06, h); ctx.line_to(xx - w * .16, h); ctx.close_path(); rgba(ctx, WHITE, .14); ctx.fill()
    sw = .06 * math.sin(T * 4)
    if kind.startswith("d:"):
        for q, dx in ((0, -.28), (1, 0), (2, .28)): dress(ctx, w * (.5 + dx), h * (.10 if q == 1 else .2), u * (.95 if q == 1 else .72), DC[(int(kind[2:]) + (q - 1) * 2) % 6] if q != 1 else DC[int(kind[2:])], sway=sw)
    elif kind == "offer": text(ctx, "OFFER", w / 2, h / 2, 170 * u, C["gold"], 1, 1 + .05 * math.sin(T * 6), stroke=C["ink"], sw=12 * u)
    else:
        lab = {"school": "SCHOOL", "party": "PARTY", "newyear": "NEW YEAR"}[kind]; cols = {"school": [WHITE, WHITE], "party": [C["maroonL"], C["gold"]], "newyear": [C["maroon"], C["teal"]]}[kind]
        for q in (0, 1): dress(ctx, w * (.32 + .36 * q), h * .06, u * .68, cols[q], sway=sw)
        text(ctx, lab, w / 2, h * .85, 74 * u, C["cream"], stroke=C["ink"], sw=8 * u)
V.ad = ad2


def store(ctx, x, y, sc, T, name, col, lit=1.0, banner=None, screen=None, prev=None, mix=1.0, board_old=False, stock=0):
    """Clothing shop front, origin = ground centre, 600 x 480 before scale. banner: 0 fresh .. 1 torn."""
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    if lit > .6: glow(ctx, 0, -180, 480, C["gold"], .16 * lit)
    rrect(ctx, -300, -430, 600, 430, 14); rgba(ctx, (.90, .87, .80)); ctx.fill()
    for i, wx in enumerate((-270, 90)):
        rrect(ctx, wx, -300, 180, 235, 10); rgba(ctx, (1, .92, .68) if lit > .5 else (.36, .44, .46)); ctx.fill()
        for q in (0, 1): dress(ctx, wx + 50 + q * 80, -272, .62, DC[(i * 2 + q + stock) % 6])
    rrect(ctx, -65, -270, 130, 270, 10); rgba(ctx, C["teal"]); ctx.fill(); ctx.arc(42, -130, 8, 0, 6.283); rgba(ctx, C["gold"]); ctx.fill()
    for i in range(10):
        ctx.move_to(-310 + i * 62, -400); ctx.line_to(-248 + i * 62, -400); ctx.line_to(-248 + i * 62, -340); ctx.arc(-279 + i * 62, -340, 31, 0, math.pi); ctx.close_path(); rgba(ctx, col if i % 2 == 0 else C["cream"]); ctx.fill()
    ctx.save(); ctx.translate(0, -455)
    if board_old: ctx.rotate(-.035)
    rrect(ctx, -260, -48, 520, 96, 10); rgba(ctx, tuple(c * .7 + .12 for c in col) if board_old else col); ctx.fill(); text(ctx, name, 0, 0, 66, C["cream"], .55 if board_old else 1); ctx.restore()
    if banner is not None:
        b = banner; c1 = tuple(p * (1 - b) + q * b for p, q in zip((.95, .30, .20), (.66, .60, .55)))
        ctx.save(); ctx.translate(-250, -330); ctx.rotate(.16 * b); ctx.move_to(0, 0); ctx.line_to(500, 0)
        if b > .5: ctx.line_to(500, 70); ctx.line_to(455, 112); ctx.line_to(430, 60); ctx.line_to(385, 118); ctx.line_to(330, 92)
        else: ctx.line_to(500, 110)
        ctx.line_to(0, 110); ctx.close_path(); rgba(ctx, c1); ctx.fill(); text(ctx, "SALE", 190, 55, 84, C["cream"], 1 - .55 * b); ctx.restore()
    if lit < 1: rrect(ctx, -315, -515, 630, 515, 10); rgba(ctx, NIGHTC, .62 * (1 - lit)); ctx.fill()
    ctx.restore()
    if screen: led(ctx, x, y - 690 * sc, 640 * sc, 350 * sc, T, screen, prev=prev, mix=mix)


def eye(ctx, x, y, sc, crossed=0.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.move_to(-170, 0); ctx.curve_to(-80, -120, 80, -120, 170, 0); ctx.curve_to(80, 120, -80, 120, -170, 0); ctx.close_path(); rgba(ctx, WHITE); ctx.fill_preserve(); ctx.set_line_width(12); rgba(ctx, C["ink"]); ctx.stroke()
    ctx.arc(0, 0, 66, 0, 6.283); rgba(ctx, C["teal"]); ctx.fill(); ctx.arc(0, 0, 30, 0, 6.283); rgba(ctx, C["ink"]); ctx.fill(); ctx.arc(20, -20, 12, 0, 6.283); rgba(ctx, WHITE); ctx.fill()
    if crossed > 0: limb(ctx, [(-160, 130), (-160 + 320 * crossed, 130 - 260 * crossed)], 32, C["maroonL"])
    ctx.restore()


def say(ctx, x, y, w, h, k, tail=-1):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); rrect(ctx, -w / 2, -h / 2, w, h, 60); rgba(ctx, C["cream"]); ctx.fill()
    ctx.move_to(tail * w * .16, h / 2 - 5); ctx.line_to(tail * w * .30, h / 2 + 75); ctx.line_to(tail * w * .34, h / 2 - 5); ctx.close_path(); ctx.fill(); ctx.restore()


def night(ctx, T, moon=True, n=1.0):
    for i in range(26):
        x = (i * 197) % W; y = 250 + (i * 131) % 620; ctx.arc(x, y, 3 + (i % 3), 0, 6.283); rgba(ctx, C["cream"], n * (.35 + .3 * math.sin(T * 2 + i))); ctx.fill()
    if moon: crescent(ctx, 890, 255, n)


def crescent(ctx, x, y, a=1.0):
    ctx.push_group(); ctx.arc(x, y, 72, 0, 6.283); rgba(ctx, C["cream"]); ctx.fill(); ctx.set_operator(cairo.OPERATOR_CLEAR); ctx.arc(x + 34, y - 22, 64, 0, 6.283); ctx.fill(); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)


def bed(ctx, x, y, sc, T):
    """Sunil awake in bed."""
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -400, -250, 44, 330, 14); rgba(ctx, (.42, .28, .20)); ctx.fill(); rrect(ctx, -400, 0, 800, 80, 16); ctx.fill(); rrect(ctx, 370, -110, 34, 190, 12); ctx.fill()
    rrect(ctx, -350, -95, 210, 100, 42); rgba(ctx, WHITE); ctx.fill()
    ctx.arc(-225, -110, 66, 0, 6.283); rgba(ctx, SKIN); ctx.fill(); ctx.arc(-245, -122, 68, math.pi * .75, math.pi * 1.75); ctx.close_path(); rgba(ctx, HAIR); ctx.fill()
    bl = .1 if (T * .5) % 1 < .05 else 1
    for ex in (-222, -186): ctx.save(); ctx.translate(ex, -125); ctx.scale(1, bl); ctx.arc(0, 0, 13, 0, 6.283); ctx.restore(); rgba(ctx, WHITE); ctx.fill(); ctx.save(); ctx.translate(ex + 2, -128); ctx.scale(1, bl); ctx.arc(0, 0, 7, 0, 6.283); ctx.restore(); rgba(ctx, HAIR); ctx.fill()
    limb(ctx, [(-212, -88), (-186, -88)], 9, HAIR); ctx.new_sub_path(); ctx.arc(-198, -62, 9, math.pi * 1.1, math.pi * 1.9); ctx.set_line_width(5); rgba(ctx, (.35, .12, .12)); ctx.stroke()
    ctx.save(); ctx.translate(100, 0); ctx.scale(1, 1 + .03 * math.sin(T * 2.2)); rrect(ctx, -270, -110, 535, 120, 52); rgba(ctx, C["teal"]); ctx.fill(); ctx.restore(); ctx.restore()


def rack(ctx, x, y, sc, T, hi=None, n=6):
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    for px in (-330, 330): limb(ctx, [(px, 0), (px, -430)], 16, C["grey"])
    limb(ctx, [(-350, -430), (350, -430)], 18, C["grey"]); ctx.restore()
    if hi is not None: glow(ctx, x + (-275 + hi * 550 / (n - 1)) * sc, y - 250 * sc, 260 * sc, C["gold"], .6)
    for i in range(n):
        dx = (-275 + i * 550 / (n - 1)) * sc; up = 0 if hi != i else 1
        limb(ctx, [(x + dx, y - 430 * sc), (x + dx, y - 405 * sc)], 6 * sc, C["grey"]); dress(ctx, x + dx, y - 408 * sc, .92 * sc, DC[(i + 4) % 6] if not up else DC[1], sway=.03 * math.sin(T * 2 + i))


def rain(ctx, T, a=.7, y1=GY + 100):
    rgba(ctx, (.60, .84, .96), a); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(70):
        x = (i * 173 % 1140) - 20; y = 200 + ((i * 251 + T * 1700) % (y1 - 200)); ctx.move_to(x, y); ctx.line_to(x - 12, y + 46)
    ctx.stroke()


def clock(ctx, x, y, sc, h, m):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc); ctx.arc(0, 0, 130, 0, 6.283); rgba(ctx, C["cream"]); ctx.fill_preserve(); ctx.set_line_width(16); rgba(ctx, C["maroon"]); ctx.stroke()
    for i in range(12): q = i * math.pi / 6; limb(ctx, [(104 * math.sin(q), -104 * math.cos(q)), (92 * math.sin(q), -92 * math.cos(q))], 6, C["ink"])
    q = (h + m / 60) * math.pi / 6; limb(ctx, [(0, 0), (56 * math.sin(q), -56 * math.cos(q))], 14, C["ink"]); q = m * math.pi / 30; limb(ctx, [(0, 0), (86 * math.sin(q), -86 * math.cos(q))], 9, C["maroonL"]); ctx.restore()


def rays(ctx, x, y, T, a=.10, col=None):
    for i in range(14):
        q = i * 6.283 / 14 + T * .22; ctx.move_to(x, y); ctx.line_to(x + 1600 * math.cos(q), y + 1600 * math.sin(q)); ctx.line_to(x + 1600 * math.cos(q + .2), y + 1600 * math.sin(q + .2)); ctx.close_path(); rgba(ctx, col or C["gold"], a); ctx.fill()


def flow(ctx, T, x0, x1, y, n, sc, spd=.35, ph=0, shrink=.3):
    d = 1 if x1 > x0 else -1
    for i in range(n):
        q = (T * spd + i / n + ph) % 1; folk(ctx, i, x0 + (x1 - x0) * q, y - 60 * q + (i % 2) * 30, sc * (1 - shrink * q) * (1 - seg(q, .93, 1)) * seg(q, 0, .04), T, walk=1, face=d)


def cam(ctx, z, cx, cy): ctx.translate(W / 2, 960); ctx.scale(z, z); ctx.translate(-cx, -cy)


# ================= scenes =================
def B1(ctx, t, T, d):   # one sentence from a customer; 15 years; no sleep; what was it?
    a, b = s(0), s(1)
    if T < b:
        m = a + (b - a) * .36
        if T < m:
            skyline(ctx, T, 100); ground(ctx); folk(ctx, 6, 330, GY + 110, 2.2, T, arm="point"); sunil(ctx, 800, GY + 110, 2.1, T, face=-1)
            say(ctx, 520, 500, 760, 260, pop(T, .05), -1)
            for i in range(5): rrect(ctx, 210 + i * 128, 478, 104 * clamp((T - .3 - i * .16) / .16), 44, 20); rgba(ctx, C["maroon"] if i % 2 == 0 else C["teal"]); ctx.fill()
            return
        night(ctx, T); bed(ctx, W / 2, 1400, 1.2, T); veil(ctx, .22 * math.sin(math.pi * seg(T, m, m + .5)))
        head(ctx, "15 YEARS", T, m + .15, 640, 220)
        for i in range(3): text(ctx, "?", 330 + i * 130, 1060 - i * 70 + 12 * math.sin(T * 4 + i), 110, C["cream"], .9, pop(T, a + (b - a) * .75 + i * .15))
        return
    night(ctx, T); say(ctx, W / 2, 800, 800, 420, pop(T, b), -1); text(ctx, "?", W / 2, 800, 360, C["maroon"], 1, pop(T, b + .15) * (1 + .05 * math.sin(T * 8)))


def B2(ctx, t, T, d):   # meet Sunil; example story; it may be happening in your town
    if T < s(4):
        street(ctx, T, 200); store(ctx, 640, GY + 10, 1.25, T, "SUNIL TEX", C["maroon"])
        sunil(ctx, 230, GY + 130, 2.2 * pop(T, s(2) - .1), T, arm="up" if T < s(3) - .4 else "down")
        if T > s(3): tag(ctx, "EXAMPLE STORY", W / 2, 440, T, s(3), 110, C["ink"], C["gold"])
        return
    k = seg(T, s(4), s(4) + 2.2); street(ctx, T, 200 + 700 * eout(k), lit=.3 + .4 * k); pin(ctx, W / 2, 1130 - 60 * abs(math.sin(T * 4)), 4.2 * pop(T, s(4) + .3), C["maroonL"]); head(ctx, "YOUR TOWN?", T, s(4) + .8, 480, 180)
    for i in range(6): folk(ctx, i, 120 + i * 170, GY + 90 + (i % 2) * 50, 1.15, T, walk=.4)


def B3(ctx, t, T, d):   # the shop, good stock, fair price, smile, good years, New Year rush
    street(ctx, T, 200, lit=.5); store(ctx, W / 2, GY + 10, 1.45 * (pop(T, s(5)) if T < s(5) + 1 else 1), T, "SUNIL TEX", C["maroon"])
    if T < s(9):
        if T > s(6): [dress(ctx, 180 + i * 170, 390, 1.0 * pop(T, s(6) + i * .12), DC[i], sway=.06 * math.sin(T * 3 + i)) for i in range(3)]
        if T > s(7): price_tag(ctx, 850, 520, 1.25 * pop(T, s(7)), "Rs.")
        sunil(ctx, 250, GY + 140, 1.9, T, arm="up" if T > s(8) else "down", hop=10 * abs(math.sin(T * 6)) if T > s(8) else 0); folk(ctx, 1, 800, GY + 140, 1.8 * pop(T, s(8) - .3), T, face=-1)
        return
    if T < s(10): flow(ctx, T, -150, W / 2 - 20, GY + 110, 4, 1.35); flow(ctx, T, W + 150, W / 2 + 20, GY + 130, 4, 1.35, ph=.12); return head(ctx, "15 YEARS", T, s(9), 480, 180)
    for i in range(24):
        r, c = divmod(i, 8); folk(ctx, i + r, 60 + c * 138 + r * 26, GY + 20 + r * 62, (1.0 + r * .1) * pop(T, s(10) + i * .03), T, hop=12 * abs(math.sin(T * 6 + i)), arm="up" if i % 4 == 0 else "down")
    head(ctx, "NEW YEAR", T, s(10) + .1, 480, 190)


def two(ctx, T, k=1.0, scr=None, prev=None, mix=1.0, ban=None, lit=1.0, oldb=False):
    street(ctx, T, 420, lit=.45); store(ctx, 262, GY - 10, .82, T, "SUNIL TEX", C["maroon"], lit=lit, banner=ban, board_old=oldb); store(ctx, 806, GY - 10, .86 * k, T, "NEW SHOP", C["teal"], screen=scr, prev=prev, mix=mix)


def adcycle(T, t0, ks, st=.9):
    n = int(max(0, T - t0) / st); return ks[n % len(ks)], (ks[(n - 1) % len(ks)] if n else None), clamp((max(0, T - t0) - n * st) / .28)


def B4(ctx, t, T, d):   # new shop opens across; he doesn't care
    o = s(11) + 2.6; k = pop(T, o) if T < o + 1 else 1; q = adcycle(T, o, ["d:0", "d:1", "offer", "d:2"])
    two(ctx, T, k, q[0] if T > o + .3 else None, q[1], q[2])
    if T < s(12):
        head(ctx, "OPEN", T, o + 1.0, 400, 180)
        for i in range(26):
            if T > o: x = 806 + ((i * 97) % 520 - 260); y = 600 + ((i * 61 + (T - o) * 420) % 900); ctx.save(); ctx.translate(x, y); ctx.rotate(T * 4 + i); ctx.rectangle(-10, -5, 20, 10); rgba(ctx, DC[i % 6]); ctx.fill(); ctx.restore()
        sunil(ctx, 250, GY + 140, 1.55, T, arm="down"); return
    flow(ctx, T, 420, 830, GY + 150, 6, 1.15, spd=.3)
    sunil(ctx, 190, GY + 150, 1.75, T, arm="think" if T < s(13) else "point")
    if T > s(13): say(ctx, 330, 560, 480, 210, pop(T, s(13)), -1); text(ctx, "NEW...", 330, 560, 130, C["maroon"], 1, pop(T, s(13) + .1))


def B5(ctx, t, T, d):   # a month, price cut, designs, banner: nothing works
    if T < s(16):
        street(ctx, T, 200, lit=.3); store(ctx, W / 2, GY + 10, 1.3, T, "SUNIL TEX", C["maroon"], lit=.7); n = int(1 + 29 * seg(T, s(14), s(15)))
        ctx.save(); ctx.translate(W / 2, 520); z = pop(T, s(14)); ctx.scale(z, z); rrect(ctx, -170, -170, 340, 330, 30); rgba(ctx, C["cream"]); ctx.fill(); rrect(ctx, -170, -170, 340, 90, 30); rgba(ctx, C["maroon"]); ctx.fill(); ctx.restore(); text(ctx, str(n), W / 2, 560, 200, C["teal"], 1, z)
        sunil(ctx, 230, GY + 140, 1.8, T, arm="think", acc=("worry",))
        if T > s(15): xmark(ctx, W / 2 + 230, 1330, 1.2, seg(T, s(15), s(15) + .3))
        return
    if T < s(20):
        street(ctx, T, 200, lit=.3); store(ctx, W / 2, GY + 10, 1.3, T, "SUNIL TEX", C["maroon"], lit=.75, stock=0 if T < s(18) else 3); sunil(ctx, 200, GY + 140, 1.75, T, acc=("worry",), arm="up" if T < s(17) or s(18) < T < s(19) else "think")
        if T < s(18):
            z = pop(T, s(16)); price_tag(ctx, W / 2, 520, 1.9 * z, "Rs.", -.05 + .04 * math.sin(T * 4)); y = 500 + 50 * abs(math.sin(T * 5)); limb(ctx, [(900, y - 90), (900, y + 70)], 32, C["maroonL"]); limb(ctx, [(845, y + 20), (900, y + 78), (955, y + 20)], 32, C["maroonL"]); xmark(ctx, W / 2, 520, 1.9, seg(T, s(17), s(17) + .3))
        else:
            for i in range(4): dress(ctx, 195 + i * 230, 390, 1.15 * pop(T, s(18) + i * .1), DC[(i + 3) % 6], sway=.07 * math.sin(T * 3 + i))
            xmark(ctx, W / 2, 520, 1.9, seg(T, s(19), s(19) + .3))
        return
    b = eio(seg(T, s(22) - .2, s(22) + 2.0)); street(ctx, T, 200, lit=.3); drop = 1 if T > s(20) + .5 else 0
    store(ctx, W / 2, GY + 10, 1.5, T, "SUNIL TEX", C["maroon"], lit=.8, banner=b if drop else None)
    if T > s(22) - .2: sun(ctx, 210, 470, 1.0 * pop(T, s(22) - .2), T); [limb(ctx, [((T * 900 + i * 420) % 1500 - 250, 600 + i * 110), ((T * 900 + i * 420) % 1500 - 90, 600 + i * 110)], 8, C["cream"]) for i in range(4) if T > s(22) + 1]
    if T < s(22) - .2: head(ctx, "BANNER", T, s(20) + .5, 480, 190)
    if T > s(21) and T < s(22) - .2: check(ctx, 880, 720, 1.1, seg(T, s(21), s(21) + .4))
    sunil(ctx, 180, GY + 140, 1.75, T, arm="up" if T < s(22) else "think", acc=() if T < s(22) else ("worry",))


def B6(ctx, t, T, d):   # evening: watches the crowd at the other shop
    q = adcycle(T, s(23), ["d:3", "offer", "d:0", "d:1"]); two(ctx, T, 1, q[0], q[1], q[2], ban=1, lit=.25)
    flow(ctx, T, -120, 820, GY + 165, 8, 1.1, spd=.22); sunil(ctx, 230, GY + 60, 1.35, T, arm="think", acc=("worry",))
    if T > s(24): thought(ctx, 330, 520, 500, 330, pop(T, s(24))); [dress(ctx, 220 + i * 150, 400, .72, DC[i]) for i in range(2)]; text(ctx, "?", 510, 520, 230, C["maroonL"], 1, pop(T, s(24) + .4) * (1 + .06 * math.sin(T * 7)))


def B7(ctx, t, T, d):   # a woman shelters from the rain and says the sentence
    if T < s(26):
        street(ctx, T, 200, lit=.35); store(ctx, W / 2, GY + 10, 1.45, T, "SUNIL TEX", C["maroon"], lit=.5, banner=1); cloud(ctx, 300, 420, 1.5, (.55, .63, .68)); cloud(ctx, 790, 390, 1.7, (.48, .56, .62)); rain(ctx, T)
        q = eout(seg(T, s(25), s(26) - .4)); folk(ctx, 6, -80 + 600 * q, GY + 130 - 60 * q, 1.75, T, walk=1 - seg(T, s(26) - .5, s(26) - .3), arm="up"); return
    # inside the shop
    rgba(ctx, (.20, .15, .13)); ctx.rectangle(0, 0, W, GY + 50); ctx.fill(); rgba(ctx, (.32, .23, .18)); ctx.rectangle(0, GY + 50, W, 140); ctx.fill(); glow(ctx, W / 2, 450, 700, C["gold"], .20)
    rack(ctx, W / 2, GY + 40, 1.32, T)
    q = T > s(27); folk(ctx, 6, 300, GY + 150, 1.95, T, arm="up" if s(27) < T < s(29) else ("point" if T > s(30) else "down")); sunil(ctx, 800, GY + 150, 1.95, T, face=-1, acc=("worry",) if T > s(32) else ())
    if q and T < s(30): dress(ctx, 520, 820 - 15 * math.sin(T * 3), 1.35 * pop(T, s(27)), DC[1], sway=.06 * math.sin(T * 3))
    if s(28) < T < s(30): price_tag(ctx, 830, 560, 1.2 * pop(T, s(28)), "Rs.")
    if s(29) < T < s(30): text(ctx, "!", 330, 560, 260, C["gold"], 1, pop(T, s(29)), stroke=C["ink"], sw=18)
    if T > s(30):
        kk = 2 if T > s(32) else (1 if T > s(31) else 0); t0 = [s(30), s(31), s(32)][kk]; say(ctx, W / 2, 480, 860, 330, pop(T, s(30)), -1)
        if kk < 2: text(ctx, ["NEW SHOP?", "3 YEARS"][kk], W / 2, 480, 190, [C["teal"], C["maroon"]][kk], 1, pop(T, t0 + .1))
        else: eye(ctx, W / 2, 480, 1.15 * pop(T, t0), seg(T, t0 + 1.0, t0 + 1.4))


def B8(ctx, t, T, d):   # 15 years, never seen; the real problem
    night(ctx, T)
    if T < s(35):
        head(ctx, "15 YEARS", T, s(33), 620, 260); eye(ctx, W / 2, 1000, 2.0 * pop(T, s(34)), seg(T, s(34) + .5, s(34) + .9)); return
    bed(ctx, W / 2, 1450, 1.15, T)
    if T < s(36): bulb(ctx, 400, 800, 1.3 * pop(T, s(35) + .7), 1); return
    if T < s(39):
        for i, (t0, x) in enumerate(((s(36), 285), (s(37), 795))):
            z = pop(T, t0); ctx.save(); ctx.translate(x, 680); ctx.scale(z, z); rrect(ctx, -200, -230, 400, 460, 40); rgba(ctx, C["cream"]); ctx.fill(); ctx.restore()
            if i == 0: dress(ctx, x, 520, 1.15 * z, DC[0])
            else: price_tag(ctx, x, 680, .95 * z, "Rs.")
            xmark(ctx, x + 130, 860, .8, seg(T, t0 + .5, t0 + .8))
        if T > s(38): [folk(ctx, i, 260 + i * 140, 1225, .6 * pop(T, s(38) + i * .1), T, walk=.4) for i in range(5)]
        return
    rays(ctx, W / 2, 700, T, .10, C["maroonL"]); eye(ctx, W / 2, 680, 2.3 * pop(T, s(39)), seg(T, s(39) + .9, s(39) + 1.3)); head(ctx, "NOT SEEN", T, s(39) + .9, 1080, 200, C["maroonL"])


def B9(ctx, t, T, d):   # crosses the road, looks back at his own dark shop
    if T < s(41) - .1:
        two(ctx, T, 1, "d:2", lit=.1, ban=1, oldb=True); q = eio(seg(T, s(40), s(41) - .2)); sunil(ctx, 230 + 480 * q, GY + 80 + 80 * q, 1.5 + .25 * q, T, walk=1 - seg(T, s(41) - .4, s(41) - .2)); return
    z = 1 + .10 * eout(seg(T, s(41), s(45))); night(ctx, T, True); skyline(ctx, T, 420, lit=.12); ground(ctx); ctx.save(); ctx.translate(W / 2, GY); ctx.scale(z, z); ctx.translate(-W / 2, -GY); store(ctx, W / 2, GY + 10, 1.5, T, "SUNIL TEX", C["maroon"], lit=0, banner=1, board_old=True)
    if T > s(43): ctx.new_sub_path(); ctx.arc(W / 2, GY - 670, 1, 0, .01); rrect(ctx, 130, GY - 770, 820, 180, 30); ctx.set_line_width(12); rgba(ctx, C["maroonL"], seg(T, s(43), s(43) + .2) * (1 - seg(T, s(44), s(44) + .2))); ctx.stroke()
    if T > s(44): rrect(ctx, 130, GY - 520, 850, 280, 30); ctx.set_line_width(12); rgba(ctx, C["maroonL"], seg(T, s(44), s(44) + .2)); ctx.stroke()
    ctx.restore(); head(ctx, "DARK", T, s(42), 470, 200, C["cream"]) if T > s(42) else None; sunil(ctx, 190, GY + 175, 1.55, T, arm="think", acc=("worry",))


def B10(ctx, t, T, d):   # the other shop: LED screen, dresses, offer, bus; visibility
    if T < s(50):
        skyline(ctx, T, 500, lit=.4); ground(ctx); k = "d:0"; pv = None; mx = 1
        if T > s(48): k, pv, mx = "offer", "d:2", clamp((T - s(48)) / .3)
        elif T > s(47): k, pv, mx = adcycle(T, s(47), ["d:1", "d:3", "d:2"], max(.5, (s(48) - s(47)) / 3))
        rays(ctx, W / 2, 700, T, .07, (.5, .85, 1)); store(ctx, W / 2, GY + 10, 1.18, T, "NEW SHOP", C["teal"], screen=k, prev=pv, mix=mx)
        if T < s(47): head(ctx, "LED SCREEN", T, s(46) + .5, 380, 150)
        if T > s(49) - .3: bus(ctx, 1500 - 950 * eout(seg(T, s(49) - .3, s(49) + 1.2)), GY + 150, 1.2, T); [text(ctx, "!", 330 + i * 125, 1110, 110, C["gold"], 1, pop(T, s(49) + .9 + i * .1), stroke=C["ink"], sw=10) for i in range(4)]
        else: flow(ctx, T, -150, W / 2, GY + 150, 5, 1.25); sunil(ctx, 930, GY + 170, 1.45, T, face=-1)
        return
    if T < s(51):
        for i, (x, nm, c) in enumerate(((285, "SUNIL TEX", C["maroon"]), (795, "NEW SHOP", C["teal"]))): z = pop(T, s(50) + i * .3); rrect(ctx, x - 215, 560, 430, 640 * z + .1, 40); rgba(ctx, C["cream"]); ctx.fill(); dress(ctx, x, 700, 1.55 * z, DC[i], sway=.04 * math.sin(T * 3)); pill_text(ctx, nm, x, 600, 62, C["cream"], c, 1, z)
        text(ctx, "=", W / 2, 880, 260, C["gold"], 1, pop(T, s(50) + 1.2), stroke=C["ink"], sw=18); return
    two(ctx, T, 1, "d:1", lit=.1, ban=1, oldb=True); eye(ctx, 806, 520, .95 * pop(T, s(51)), 0); check(ctx, 960, 620, .7, seg(T, s(51) + .7, s(51) + 1.0)); eye(ctx, 262, 800, .8 * pop(T, s(51) + .2), 1)


def crew(ctx, i, x, y, sc, T, **k): fig(ctx, x, y, sc, T, top=C["tealL"], bottom=NAVY, acc=("helmet", "vest"), ph=i, **k)


def B11(ctx, t, T, d):   # calls us; we look at the road first; then install
    if T < s(53):
        skyline(ctx, T, 300); ground(ctx); sunil(ctx, 270, GY + 130, 2.0, T, arm="phone"); draw_logo_card(ctx, 740, 760, .72 * pop(T, s(52) + .8))
        for i in range(4): q = (T * .8 + i / 4) % 1; ctx.new_sub_path(); ctx.arc(420, 830, 30 + 150 * q, -.75, .35); ctx.set_line_width(14); rgba(ctx, C["gold"], 1 - q); ctx.stroke()
        crew(ctx, 1, 800, GY + 130, 1.35 * pop(T, s(52) + 1.0), T, arm="phone", face=-1); return
    if T < s(58):
        street(ctx, T, 200, lit=.4); store(ctx, 690, GY - 10, 1.0, T, "SUNIL TEX", C["maroon"], lit=.7, board_old=True)
        if T < s(54):
            led(ctx, W / 2, 560, 560 * pop(T, s(53) + .3), 310 * pop(T, s(53) + .3), T, "blank"); price_tag(ctx, 800, 690, .9 * pop(T, s(53) + .6), "Rs."); xmark(ctx, W / 2, 560, 1.7, seg(T, s(53) + 1.6, s(53) + 1.95)); [crew(ctx, i, 200 + i * 230, GY + 140, 1.45, T) for i in range(2)]; return
        crew(ctx, 0, 230, GY + 140, 1.65, T, arm="point" if T < s(56) else "up"); sunil(ctx, 470, GY + 150, 1.5, T, arm="think")
        if T > s(55) and T < s(56):
            q = .5 + .5 * math.sin(T * 5)
            for sd in (-1, 1): x = W / 2 + sd * (230 + 60 * q); limb(ctx, [(x + sd * 170, 560), (x, 560)], 38, C["gold"]); limb(ctx, [(x + sd * 65, 495), (x, 560), (x + sd * 65, 625)], 38, C["gold"])
            for i in range(4): folk(ctx, i, W / 2 + (i - 1.5) * 105, 690, .55 * pop(T, s(55) + i * .08), T, walk=1)
        if T > s(56) and T < s(57):
            q = eout(seg(T, s(56), s(56) + 1.2)); limb(ctx, [(170, 700), (170 + 740 * q, 700)], 12, C["gold"]); limb(ctx, [(170, 670), (170, 730)], 12, C["gold"]); limb(ctx, [(170 + 740 * q, 670), (170 + 740 * q, 730)], 12, C["gold"]); bus(ctx, 330, 640, .62 * pop(T, s(56)), T); eye(ctx, 800, 520, .7 * pop(T, s(56) + .4)); 
        if T > s(57): sun(ctx, 250 + 60 * seg(T, s(57), s(58)), 560, 1.2 * pop(T, s(57)), T); [limb(ctx, [(420 + i * 14, 610 + i * 44), (420 + 210 * seg(T, s(57) + .3, s(57) + .9) + i * 14, 700 + i * 44)], 12, C["gold"]) for i in range(3)]
        head(ctx, "VIEW", T, s(54) + .4, 430, 170) if T < s(55) else None; return
    street(ctx, T, 200, lit=.4); z = .6 + .4 * eout(seg(T, s(58), s(59))); fx = T > s(60)
    store(ctx, W / 2, GY + 10, 1.18, T, "SUNIL TEX", C["maroon"], lit=.8); y0 = GY + 10 - 690 * 1.18; w_ = 755 * z; off = 0 if fx else -60 + 14 * math.sin(T * 4)
    led(ctx, W / 2, y0 + off, w_, w_ * .547, T, "d:1", on=0 if T < s(59) else .95, mods=1.0 if not fx else None)
    if T < s(59): [limb(ctx, [(W / 2 + a * (w_ / 2 + 45) - a * 70, y0 + off + b * (w_ * .27 + 45)), (W / 2 + a * (w_ / 2 + 45), y0 + off + b * (w_ * .27 + 45)), (W / 2 + a * (w_ / 2 + 45), y0 + off + b * (w_ * .27 + 45) - b * 70)], 13, C["gold"]) for a in (-1, 1) for b in (-1, 1)]
    head(ctx, "SIZE", T, s(58), 330, 130) if T < s(59) else (head(ctx, "QUALITY", T, s(59), 330, 130) if not fx else None)
    crew(ctx, 0, 140, GY + 130, 1.4, T, arm="up"); crew(ctx, 1, 940, GY + 130, 1.4, T, arm="up", face=-1); check(ctx, W / 2, y0, 1.4, seg(T, s(60) + .5, s(60) + .9))


def B12(ctx, t, T, d):   # change ads from the cloud
    if T < s(63):
        street(ctx, T, 200, lit=.4); store(ctx, 730, GY - 10, .95, T, "SUNIL TEX", C["maroon"], screen="d:1"); sunil(ctx, 270, GY + 140, 2.0, T, arm="think", acc=("worry",))
        ctx.save(); ctx.translate(290, 560); z = pop(T, s(61)); ctx.scale(z, z); rrect(ctx, -165, -120, 330, 215, 18); rgba(ctx, C["cream"]); ctx.fill(); rrect(ctx, -145, -102, 290, 178, 8); rgba(ctx, NAVY); ctx.fill(); rrect(ctx, -205, 105, 410, 32, 14); rgba(ctx, C["grey"]); ctx.fill(); ctx.restore(); text(ctx, "?", 290, 548, 150, C["gold"], 1, z); return
    skyline(ctx, T, 1200, lit=.4, a=.7); ground(ctx); ks = [(s(63), "d:1"), (s(64) + .7, "d:3"), (s(65), "school"), (s(66), "party"), (s(67), "newyear")]; n = max(i for i, (a, _) in enumerate(ks) if a <= T); cur = ks[n][1]; pv = ks[n - 1][1] if n else None
    led(ctx, 690, 1010, 690, 385, T, cur, base=GY - 20, prev=pv, mix=clamp((T - ks[n][0]) / .3))
    if T < s(65): cloud(ctx, W / 2, 570, 1.7 * pop(T, s(63)), C["cream"]); text(ctx, "CLOUD", W / 2, 575, 125, C["teal"], 1, pop(T, s(63) + .1))
    elif T < s(66): sun(ctx, W / 2, 560, 1.15 * pop(T, s(65)), T)
    elif T < s(67): crescent(ctx, W / 2, 560, seg(T, s(66), s(66) + .2)); [glow(ctx, 200 + i * 140, 620 + 60 * math.sin(T * 5 + i), 90, DC[i % 6], .5) for i in range(6)]
    else: [limb(ctx, [(x, y), (x + 60 * math.cos(q), y + 60 * math.sin(q))], 9, DC[j]) for j, (x, y) in enumerate(((260, 560), (540, 480), (820, 570))) for q in [i * .628 + T for i in range(10)]]
    fr = clamp((T - ks[n][0]) / .3); phone(ctx, 200, 1240, 1.2, -.05); [(rrect(ctx, 108, 1060 + i * 118, 184, 92, 14), rgba(ctx, DC[(i + n) % 6]), ctx.fill()) for i in range(3)]; ctx.arc(205, 1290 - 90 * fr, 36, 0, 6.283); rgba(ctx, C["ink"], .55); ctx.fill()
    for i in range(6): q = (T * .9 + i / 6) % 1; ctx.arc(230 + 260 * q, 950 - 180 * math.sin(math.pi * q) , 12, 0, 6.283); rgba(ctx, C["gold"]); ctx.fill()
    sunil(ctx, 420, GY + 160, 1.15, T, arm="phone")


def B13(ctx, t, T, d):   # 6.30, dark, the button, the road lights up
    ON = s(71) - .1; dk = seg(T, s(68), s(70)); on = T >= ON
    if s(70) <= T < ON:
        z = pop(T, s(70)); pr = 1 - .14 * math.sin(math.pi * seg(T, ON - .5, ON)); rgba(ctx, NIGHTC, .6); ctx.paint(); glow(ctx, W / 2, 950, 520, C["maroonL"], .4); ctx.arc(W / 2, 980, 250 * z, 0, 6.283); rgba(ctx, (.45, .48, .50)); ctx.fill(); ctx.arc(W / 2, 960, 195 * z * pr, 0, 6.283); rgba(ctx, C["maroonL"]); ctx.fill(); text(ctx, "ON", W / 2, 960, 170 * pr, C["cream"], 1, z)
        q = eout(seg(T, s(70) + .2, ON - .25)); hx, hy = 900 - 300 * q, 1560 - 520 * q; limb(ctx, [(1150, 1950), (hx, hy)], 120, SHIRT); limb(ctx, [(hx + 30, hy + 45), (hx - 30, hy - 60)], 74, SKIN); return
    skyline(ctx, T, 420, lit=.15 + (.6 if on else 0)); ground(ctx)
    if on: rays(ctx, W / 2, 690, T, .10, (.5, .85, 1))
    q = adcycle(T, ON + 1.4, ["d:1", "d:0", "offer", "d:3"], 1.1); store(ctx, W / 2, GY - 5, 1.18, T, "SUNIL TEX", C["maroon"], lit=1 if on else 1 - .85 * dk); y0 = GY - 5 - 690 * 1.18; led(ctx, W / 2, y0, 755, 413, T, q[0], on=1 if on else 0, prev=q[1], mix=q[2])
    if not on:
        veil(ctx, .45 * dk, NIGHTC); clock(ctx, 230, 480, 1.15 * pop(T, s(68)), 6, 30); text(ctx, "6:30", 640, 480, 200, C["gold"], 1, pop(T, s(68) + .3), stroke=C["ink"], sw=16)
    else:
        for i in range(8):
            st = seg(T, s(72), s(72) + .3); x0 = 70 + i * 135; x = x0 + (1 if i % 2 else -1) * 200 * (1 - eout(seg(T, ON, s(72) + .2))); folk(ctx, i, x, GY + 75 + (i % 2) * 70, 1.1, T, walk=1 - st, face=1 if x < W / 2 else -1, arm="point" if st and i % 3 == 0 else "down")
        if T > s(73) - .3: bus(ctx, 1500 - 980 * eout(seg(T, s(73) - .3, s(73) + .9)), GY + 175, 1.15, T); [fig(ctx, 1500 - 980 * eout(seg(T, s(73) - .3, s(73) + .9)) - 294 + i * 120, 1500, .62, T, ph=i, **{a: b for a, b in CROWD[i].items()}) for i in range(0)]
        veil(ctx, .9 * (1 - seg(T, ON, ON + .35)), WHITE)


def B14(ctx, t, T, d):   # a couple asks for the blue dress; it was there four months
    if T < s(76):
        street(ctx, T, 420, lit=.6); store(ctx, 690, GY - 10, 1.05, T, "SUNIL TEX", C["maroon"], screen="d:1"); q = eout(seg(T, s(74), s(75) - .2)); w_ = 1 - seg(T, s(75) - .4, s(75) - .2)
        fig(ctx, -100 + 330 * q, GY + 140, 1.75, T, top=BLUE, bottom=NAVY, walk=w_); fig(ctx, -270 + 710 * q, GY + 150, 1.65, T, top=C["maroonL"], bottom=(.45, .20, .55), acc=("skirt", "long"), walk=w_, ph=2, arm="point" if T > s(75) else "down"); sunil(ctx, 890, GY + 150, 1.75, T, face=-1)
        if T > s(75): say(ctx, 360, 560, 520, 420, pop(T, s(75)), -1); dress(ctx, 360, 410, 1.12 * pop(T, s(75) + .3), DC[1], sway=.05 * math.sin(T * 4))
        return
    rgba(ctx, (.20, .15, .13)); ctx.rectangle(0, 0, W, GY + 50); ctx.fill(); rgba(ctx, (.32, .23, .18)); ctx.rectangle(0, GY + 50, W, 140); ctx.fill(); glow(ctx, W / 2, 450, 700, C["gold"], .2)
    rack(ctx, W / 2 + 60, GY + 40, 1.4, T, hi=3 if T > s(77) else None); sunil(ctx, 220, GY + 160, 2.0, T, arm="up" if T < s(77) else "point", hop=14 * abs(math.sin(T * 7)) if T < s(77) else 0)
    if s(77) < T < s(78): head(ctx, "4 MONTHS", T, s(77) + .6, 480, 200)
    if s(78) < T < s(79): head(ctx, "1 CHANGE", T, s(78), 480, 200)
    if T > s(79): eye(ctx, W / 2, 500, 1.35 * pop(T, s(79)), 0); check(ctx, W / 2 + 270, 590, 1.0, seg(T, s(79) + .4, s(79) + .7))


def B15(ctx, t, T, d):   # lesson
    if T < s(81): 
        for i in range(4): dress(ctx, 195 + i * 230, 700, 1.5 * pop(T, s(80) + i * .1), DC[i], sway=.05 * math.sin(T * 3 + i))
        xmark(ctx, W / 2, 900, 2.0, seg(T, s(80) + .85, s(80) + 1.15)); return
    m = s(81) + (s(82) - s(81)) * .5; k = seg(T, s(81) + .2, m); skyline(ctx, T, 420, lit=.6); ground(ctx); [folk(ctx, i, (i * 190 + T * 190) % 1400 - 160, GY + 120, 1.3, T, walk=1) for i in range(7)] if T < m + .5 else None
    a = 1 - eio(seg(T, m, m + 1.0)) * .92; ctx.push_group(); store(ctx, W / 2, GY - 30, 1.35, T, "BUSINESS", C["maroon"], lit=1 - .9 * k); ctx.pop_group_to_source(); ctx.paint_with_alpha(a); eye(ctx, W / 2, 520, 1.4 * pop(T, s(81) + .4), seg(T, s(81) + 1.2, s(81) + 1.6))
    if T > m + .5: text(ctx, "?", W / 2, 1180, 420, C["gold"], 1, pop(T, m + .5), stroke=C["ink"], sw=26)


def B16(ctx, t, T, d):   # tonight's 3-second test
    night(ctx, T); skyline(ctx, T, 420, lit=.35); ground(ctx)
    if T < s(85):
        store(ctx, 700, GY - 10, 1.1, T, "YOUR SHOP", C["maroon"], lit=.45)
        head(ctx, "TONIGHT", T, s(82), 440, 190) if T < s(83) else None
        q = eio(seg(T, s(83), s(84))); r = eio(seg(T, s(84), s(85) - .2)); x = 700 - 260 * q - 220 * r; y = GY - 5 + 90 * q + 70 * r; fig(ctx, x, y, 1.0 + .5 * q + .35 * r, T, top=C["gold"], bottom=NAVY, walk=1 if T > s(83) and T < s(85) - .2 else 0, face=-1)
        for i, (t0, tx) in enumerate(((s(83), 700), (s(84), 300))):
            if T > t0 and (i == 1 or T < s(84)): pill_text(ctx, str(i + 1), W / 2, 460, 170, C["ink"], C["gold"], 1, pop(T, t0), padx=70)
        return
    if T < s(86):
        store(ctx, W / 2, GY - 10, 1.35, T, "YOUR SHOP", C["maroon"], lit=.35); fig(ctx, 190, GY + 170, 1.7, T, top=C["gold"], bottom=NAVY)
        u = clamp((T - s(85)) / (s(86) - s(85) - .1)); n = 3 - min(2, int(u * 3)); ctx.new_sub_path(); ctx.arc(W / 2, 520, 160, -math.pi / 2, -math.pi / 2 + 6.283 * (1 - u) + .001); ctx.set_line_width(28); rgba(ctx, C["gold"]); ctx.stroke(); text(ctx, str(n), W / 2, 520, 210, C["cream"], 1, 1 + .25 * (1 - seg((u * 3) % 1, 0, .3))); return
    store(ctx, W / 2, GY - 10, 1.35, T, "YOUR SHOP", C["maroon"], lit=.2); q = seg(T, s(86), s(87)); folk(ctx, 3, -80 + 560 * q, GY + 150, 1.85, T, walk=1 - seg(T, s(87) - .1, s(87)), acc=("bag",))
    if T > s(87): eye(ctx, W / 2, 500, 1.3 * pop(T, s(87)), 0); text(ctx, "?", 850, 500, 260, C["gold"], 1, pop(T, s(87) + .4) * (1 + .06 * math.sin(T * 8)), stroke=C["ink"], sw=18)


def B17(ctx, t, T, d):   # photo -> WhatsApp -> we tell you which screen fits -> end card
    if T < s(90):
        night(ctx, T); skyline(ctx, T, 420, lit=.35); ground(ctx)
        if T < s(89): store(ctx, W / 2, GY - 10, 1.35, T, "YOUR SHOP", C["maroon"], lit=.2); eye(ctx, W / 2, 500, 1.3 * pop(T, s(88)), seg(T, s(88) + .3, s(88) + .6)); return
        m = s(89) + (s(90) - s(89)) * .55; z = pop(T, s(89)); phone(ctx, W / 2, 1000, 2.35 * z)
        if z > .5:
            ctx.save(); rrect(ctx, W / 2 - 228, 540, 456, 920, 45); ctx.clip()
            if T < m: rgba(ctx, NIGHTC); ctx.paint(); skyline(ctx, T, 420, y=1180); store(ctx, W / 2, 1220, .68, T, "YOUR SHOP", C["maroon"], lit=.45); rgba(ctx, WHITE); ctx.arc(W / 2, 1370, 48, 0, 6.283); ctx.fill(); veil(ctx, 1 - seg(T, s(89) + .5, s(89) + .75) if T > s(89) + .5 else 0, WHITE)
            else:
                rgba(ctx, (.88, .93, .89)); ctx.paint(); rgba(ctx, C["teal"]); ctx.rectangle(300, 540, 480, 115); ctx.fill(); text(ctx, "TOWNLIGHT MEDIA", W / 2, 600, 52, C["cream"]); y = 720 + 260 * (1 - eout(seg(T, m, m + .4))); rrect(ctx, 400, y, 345, 330, 26); rgba(ctx, (.72, .92, .76)); ctx.fill(); rrect(ctx, 418, y + 18, 309, 294, 16); rgba(ctx, NAVY); ctx.fill(); store(ctx, 572, y + 300, .46, T, "YOUR SHOP", C["maroon"], lit=.5)
            ctx.restore()
        head(ctx, "PHOTO", T, s(89) + .05, 400, 160) if T < m else head(ctx, "WHATSAPP", T, m + .1, 400, 160); return
    if T < s(91):
        skyline(ctx, T, 420, lit=.6); ground(ctx); rays(ctx, W / 2, 690, T, .07, (.5, .85, 1)); q = adcycle(T, s(90), ["d:0", "ads", "offer", "d:2", "d:1"], .8); z = [.62, 1.12, .9][min(2, int((T - s(90)) / .75))]; zp = [.3, .62, 1.12][min(2, int((T - s(90)) / .75))]; f = eout(clamp(((T - s(90)) % .75) / .3)) if T < s(90) + 2.2 else 1; ww = 755 * (zp + (z - zp) * f)
        store(ctx, W / 2, GY - 5, 1.18, T, "YOUR SHOP", C["maroon"]); led(ctx, W / 2, GY - 5 - 690 * 1.18, ww, ww * .547, T, q[0], prev=q[1], mix=q[2]); check(ctx, W / 2 + 330, 900, 1.0, seg(T, s(90) + 2.4, s(90) + 2.8)); crew(ctx, 0, 150, GY + 130, 1.45, T, arm="point"); fig(ctx, 930, GY + 130, 1.45, T, top=C["gold"], bottom=NAVY, face=-1, arm="up" if T > s(90) + 2.4 else "down"); return
    v = T - s(91); rays(ctx, W / 2, 800, T, .06); draw_logo_card(ctx, W / 2, 800, pop(v, 0, .5) * 1.05)
    pill_text(ctx, "CALL / WHATSAPP", W / 2, 1270, 90, C["cream"], C["maroon"], seg(v, .3, .45), pop(v, .3) * (1 + .04 * math.sin(T * 7)), padx=60)
    for i, p in enumerate(("070 3333 050", "070 3333 548")): text(ctx, p, W / 2, 1430 + i * 115, 104, C["gold"], seg(v, .6 + i * .2, .8 + i * .2), pop(v, .6 + i * .2), stroke=C["ink"], sw=9)
    text(ctx, "BE SEEN,", 258, 360, 88, C["cream"], seg(T, s(92), s(92) + .15), pop(T, s(92))); text(ctx, "BE REMEMBERED", 708, 360, 88, C["gold"], seg(T, s(93), s(93) + .15), pop(T, s(93)))


def THUMB(ctx):
    bg(ctx, 3.0); skyline(ctx, 3, 420, lit=.4); ground(ctx); store(ctx, 262, GY - 10, .82, 3.0, "OLD SHOP", C["maroon"], lit=.05, banner=1, board_old=True); store(ctx, 806, GY - 10, .86, 3.0, "NEW SHOP", C["teal"], screen="d:1")
    text(ctx, "15 YEARS", W / 2, 400, 200, C["gold"], stroke=C["ink"], sw=16); text(ctx, "NOBODY SAW IT", W / 2, 590, 140, C["cream"], stroke=C["ink"], sw=12)
    sunil(ctx, 250, GY + 150, 1.6, 1.0, arm="think", acc=("worry",)); [folk(ctx, i, 600 + i * 130, GY + 130, 1.15, 1.0, walk=.6) for i in range(4)]


_B = [0, 2, 5, 11, 14, 23, 25, 33, 40, 45, 52, 61, 68, 74, 80, 82, 88]
CUTS = [0.0] + [round((s(i) - .12) * 30) / 30 for i in _B[1:]] + [round((L[-1] + 4) * 30) / 30]
FN = [B1, B2, B3, B4, B5, B6, B7, B8, B9, B10, B11, B12, B13, B14, B15, B16, B17]
SCENES = [(f"b{i + 1:02d}", f, CUTS[i + 1] - CUTS[i]) for i, f in enumerate(FN)]

tlm_audio.KINDS.update(boom=V._mx("cinematic-tunnel-reverb-woosh-1486", dur=2.5, g=.5, fade=1.0))
SFX = [(max(0, c - .25), ["w1", "w2", "w4", "w3"][i % 4], 1, None) for i, c in enumerate(CUTS[:-1])]
SFX += [(s(i) + .05, "pop", .75, 850 + (i * 97) % 400) for i in (3, 6, 7, 8, 9, 13, 14, 16, 18, 21, 24, 27, 28, 30, 31, 36, 37, 38, 43, 44, 48, 50, 55, 56, 57, 58, 59, 63, 65, 66, 67, 75, 78, 83, 84, 86, 87, 90, 92, 93)]
SFX += [(s(i) + o, "thump", .9, None) for i, o in ((15, 0), (17, 0), (19, 0), (32, 1.0), (34, .5), (36, .5), (37, .5), (53, 1.6), (80, .85), (88, .3))]
SFX += [(s(i) + o, "impact", .85, None) for i, o in ((10, .1), (39, .9), (42, 0), (46, .5), (81, 1.2), (71, -.1))]
SFX += [(s(i) + o, "ding", .6, f) for i, o, f in ((4, .8, 1320), (11, 3.6, 1568), (35, .7, 1760), (51, .7, 1568), (60, .5, 1568), (77, .6, 1320), (79, .4, 1760), (90, 2.4, 1760), (92, 0, 1320), (93, 0, 1760))]
SFX += [(max(0, s(33) - 2.0), "heart", .7, None), (s(70), "boom", .8, None), (s(52) + .3, "note", .8, None), (s(89) + .5, "tick", 2, None), (s(72), "clap", .9, None), (s(10) + .2, "clap", .5, None)] + [(s(85) + i * (s(86) - s(85)) / 3, "note", .6, None) for i in range(3)]
