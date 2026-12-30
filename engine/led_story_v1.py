"""LED screen story, variation 1 (2:30 reel). Every time below is a global voice time in seconds."""
import math, os, random, wave
import numpy as np
from tlm import *
import tlm, tlm_audio
from ep08_dominos_turnaround import xmark, check

SKIN = (0.72, 0.50, 0.36); HAIR = (0.10, 0.08, 0.08); WHITE = (0.96, 0.96, 0.94)
NAVY = (0.13, 0.20, 0.34); BLUE = (0.30, 0.55, 0.85); GREEN = (0.36, 0.74, 0.30)
GY = 1500  # ground line


# ================= figures (origin = feet) =================
def limb(ctx, pts, w, col):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.set_line_width(w); rgba(ctx, col); ctx.stroke()


def fig(ctx, x, y, s, T, top=BLUE, bottom=NAVY, walk=0.0, face=1, arm="down", acc=(), ph=0.0, hop=0.0, skin=SKIN):
    if s <= 0.01: return
    w = math.sin(T * 8 + ph); breathe = 2.5 * math.sin(T * 2.2 + ph)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, .16); ctx.arc(0, 0, 85, 0, 6.283); ctx.restore(); rgba(ctx, (0, 0, 0), .28); ctx.fill()
    ctx.translate(0, -abs(w) * 9 * walk - hop); ctx.scale(face, 1)
    lg = w * 42 * walk
    if "sari" in acc or "skirt" in acc:
        limb(ctx, [(-16, -60), (-16 + lg * .4, -6)], 20, skin); limb(ctx, [(16, -60), (16 - lg * .4, -6)], 20, skin)
        ctx.move_to(-46, -185); ctx.line_to(46, -185); ctx.line_to(66, -28 if "sari" in acc else -80)
        ctx.line_to(-66, -28 if "sari" in acc else -80); ctx.close_path(); rgba(ctx, bottom); ctx.fill()
    else:
        limb(ctx, [(-22, -175), (-22 + lg, -12)], 36, bottom); limb(ctx, [(22, -175), (22 - lg, -12)], 36, bottom)
        limb(ctx, [(-22 + lg, -6), (-6 + lg, -6)], 20, C["ink"]); limb(ctx, [(22 - lg, -6), (38 - lg, -6)], 20, C["ink"])
    ctx.translate(0, breathe)
    if "bag" in acc: rrect(ctx, -82, -318, 60, 120, 22); rgba(ctx, C["maroonL"]); ctx.fill()
    limb(ctx, [(-50, -308), (-64 - w * 22 * walk, -245), (-58 - w * 38 * walk, -188)], 27, top)  # back arm
    ctx.arc(-58 - w * 38 * walk, -182, 15, 0, 6.283); rgba(ctx, skin); ctx.fill()
    rrect(ctx, -58, -335, 116, 175, 34); rgba(ctx, top); ctx.fill()
    if "sari" in acc:
        ctx.move_to(-52, -322); ctx.line_to(-12, -335); ctx.line_to(56, -180); ctx.line_to(10, -165); ctx.close_path(); rgba(ctx, bottom); ctx.fill()
        limb(ctx, [(-46, -318), (32, -172)], 7, C["gold"])
    if "tie" in acc:
        ctx.move_to(-9, -332); ctx.line_to(9, -332); ctx.line_to(14, -230); ctx.line_to(0, -212); ctx.line_to(-14, -230); ctx.close_path(); rgba(ctx, C["maroon"]); ctx.fill()
        rrect(ctx, 22, -290, 24, 30, 4); rgba(ctx, C["tealL"]); ctx.fill()
    if "vest" in acc:
        rgba(ctx, C["gold"]); ctx.rectangle(-58, -262, 116, 16); ctx.fill(); ctx.rectangle(-34, -334, 13, 172); ctx.fill(); ctx.rectangle(21, -334, 13, 172); ctx.fill()
    # head
    rrect(ctx, -16, -360, 32, 40, 10); rgba(ctx, tuple(c * .85 for c in skin)); ctx.fill()
    if "sari" in acc or "long" in acc: ctx.arc(-26, -372, 26, 0, 6.283); rgba(ctx, HAIR); ctx.fill()
    ctx.arc(0, -396, 50, 0, 6.283); rgba(ctx, skin); ctx.fill()
    ctx.arc(-4, -404, 53, math.pi * 1.0, math.pi * 1.92); ctx.curve_to(20, -420, -20, -425, -50, -385); ctx.close_path(); rgba(ctx, HAIR); ctx.fill()
    blink = 0.12 if (T * .37 + ph) % 1 < .035 else 1
    for ex in (8, 32):
        ctx.save(); ctx.translate(ex, -394); ctx.scale(1, blink); ctx.arc(0, 0, 5.5, 0, 6.283); ctx.restore(); rgba(ctx, HAIR); ctx.fill()
    if "glasses" in acc:
        for ex in (7, 33): ctx.new_sub_path(); ctx.arc(ex, -394, 12.5, 0, 6.283)
        ctx.set_line_width(3.5); rgba(ctx, HAIR); ctx.stroke()
    if "mou" in acc: limb(ctx, [(9, -374), (31, -374)], 8, HAIR)
    if "worry" in acc: ctx.arc(20, -355, 10, math.pi * 1.15, math.pi * 1.85)
    else: ctx.arc(20, -371, 12, .3, math.pi - .3)
    ctx.set_line_width(4); rgba(ctx, (.35, .12, .12)); ctx.stroke()
    if "helmet" in acc:
        ctx.arc(0, -412, 56, math.pi, 0); ctx.close_path(); rgba(ctx, C["gold"]); ctx.fill(); rrect(ctx, -58, -418, 134, 13, 6); ctx.fill()
    # front arm
    P = {"down": [(50, -308), (66 + w * 22 * walk, -245), (60 + w * 38 * walk, -188)], "think": [(48, -305), (88, -238), (34, -345)],
         "up": [(48, -308), (98, -355), (104, -440)], "point": [(48, -305), (98, -300), (160, -335)], "phone": [(48, -305), (98, -285), (58, -378)]}[arm]
    limb(ctx, P, 27, top); hx, hy = P[-1]
    if arm == "phone": rrect(ctx, hx - 12, hy - 34, 20, 62, 6); rgba(ctx, C["ink"]); ctx.fill()
    ctx.arc(hx, hy, 16, 0, 6.283); rgba(ctx, skin); ctx.fill()
    ctx.restore()


def sir(ctx, x, y, s, T, **k):
    acc = k.pop("acc", ()); fig(ctx, x, y, s, T, top=WHITE, bottom=NAVY, acc=("tie", "glasses", "mou") + tuple(acc), **k)


CROWD = [dict(top=BLUE, bottom=NAVY), dict(top=C["gold"], bottom=C["maroon"], acc=("sari",)), dict(top=WHITE, bottom=(.20, .35, .70), acc=("bag",)),
         dict(top=C["tealL"], bottom=(.25, .22, .2)), dict(top=WHITE, bottom=WHITE, acc=("skirt", "long", "bag")), dict(top=(.85, .45, .2), bottom=NAVY),
         dict(top=C["maroonL"], bottom=(.45, .20, .55), acc=("sari",)), dict(top=(.55, .7, .35), bottom=HAIR)]


def folk(ctx, i, x, y, s, T, **k):
    d = dict(CROWD[i % 8]); d.update(k); fig(ctx, x, y, s * (.78 if i % 8 in (2, 4) else 1), T, ph=i * 1.7, **d)


# ================= town =================
random.seed(21)
BLD = [(i * 118 - 60, random.uniform(150, 420), random.uniform(96, 122), random.randint(0, 3)) for i in range(22)]
BCOL = [(0.09, .27, .26), (.11, .32, .30), (.13, .25, .31), (.17, .24, .27)]


def skyline(ctx, T, off=0.0, grow=1.0, lit=.35, y=GY - 60, a=1.0):
    L_ = 22 * 118
    for i, (bx, h, w, c) in enumerate(BLD):
        x = (bx - off) % L_ - 160
        if x > W + 20: continue
        hh = h * (grow if grow <= 1 else 1 + (grow - 1) * (0.5 + (i * 37 % 10) / 10))
        rgba(ctx, BCOL[c], a); ctx.rectangle(x, y - hh, w, hh); ctx.fill()
        for r in range(int(hh // 48)):
            for q in range(3):
                on = ((i * 7 + r * 5 + q * 3) % 10) / 10 < lit
                rgba(ctx, C["gold"] if on else (.05, .15, .15), (.75 if on else .7) * a); ctx.rectangle(x + 15 + q * 27, y - hh + 18 + r * 48, 15, 22); ctx.fill()


def ground(ctx, off=0.0, y=GY):
    rgba(ctx, (.16, .36, .32)); ctx.rectangle(0, y - 62, W, 62); ctx.fill()
    rgba(ctx, (.10, .13, .14)); ctx.rectangle(0, y, W, 190); ctx.fill()
    rgba(ctx, C["cream"], .55)
    for i in range(8): ctx.rectangle((i * 190 - off) % (8 * 190) - 190, y + 100, 95, 10); ctx.fill()


def street(ctx, T, off=0.0, **k):
    skyline(ctx, T, off * .45, **k); ground(ctx, off)


def tree(ctx, x, y, s):
    limb(ctx, [(x, y), (x, y - 130 * s)], 20 * s, (.36, .24, .16))
    for dx, dy, r in ((-42, -150, 56), (42, -150, 56), (0, -200, 68)): ctx.arc(x + dx * s, y + dy * s, r * s, 0, 6.283); rgba(ctx, (.20, .52, .34)); ctx.fill()


def bus(ctx, x, y, s, T, moving=1):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y + (3 * math.sin(T * 22) if moving else 0)); ctx.scale(s, s)
    rrect(ctx, -330, -300, 660, 265, 34); rgba(ctx, (.78, .16, .16)); ctx.fill()
    rgba(ctx, C["cream"]); ctx.rectangle(-330, -140, 660, 22); ctx.fill()
    for i in range(5): rrect(ctx, -300 + i * 104, -270, 88, 95, 10); rgba(ctx, (.62, .82, .86)); ctx.fill(); ctx.arc(-256 + i * 104, -200, 22, 0, 6.283); rgba(ctx, SKIN); ctx.fill()
    rrect(ctx, 226, -270, 88, 220, 10); rgba(ctx, (.42, .62, .68)); ctx.fill()
    for wx in (-205, 175):
        ctx.arc(wx, -34, 50, 0, 6.283); rgba(ctx, C["ink"]); ctx.fill(); ctx.arc(wx, -34, 22, 0, 6.283); rgba(ctx, C["grey"]); ctx.fill()
    ctx.restore()


def shelter(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for px in (-330, 330): limb(ctx, [(px, 0), (px, -500)], 22, C["grey"])
    rgba(ctx, (.10, .25, .25), .8); ctx.rectangle(-330, -470, 660, 330); ctx.fill()
    rrect(ctx, -400, -560, 800, 90, 18); rgba(ctx, C["teal"]); ctx.fill()
    ctx.restore(); text(ctx, "BUS STAND", x, y - 515 * s, 62 * s, C["cream"])


def stall(ctx, x, y, s, kind, T, col):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for px in (-190, 190): limb(ctx, [(px, 0), (px, -390)], 14, (.45, .32, .22))
    rrect(ctx, -205, -170, 410, 170, 10); rgba(ctx, (.52, .36, .24)); ctx.fill()
    for i in range(8):
        ctx.move_to(-220 + i * 55, -440); ctx.line_to(-165 + i * 55, -440); ctx.line_to(-165 + i * 55, -370); ctx.arc(-192.5 + i * 55, -370, 27.5, 0, math.pi); ctx.close_path()
        rgba(ctx, col if i % 2 == 0 else C["cream"]); ctx.fill()
    if kind == "veg":
        for i in range(13):
            vc = [(.90, .25, .18), GREEN, (.95, .60, .15), (.55, .25, .55)][i % 4]
            ctx.arc(-165 + (i % 7) * 55 + (27 if i > 6 else 0), -190 - (40 if i > 6 else 0), 29, 0, 6.283); rgba(ctx, vc); ctx.fill()
    else:
        for i in range(5):
            fx, fy = -150 + i * 75, -192 - (i % 2) * 32
            ctx.save(); ctx.translate(fx, fy); ctx.rotate(.15 * math.sin(T * 3 + i)); ctx.save(); ctx.scale(1, .42); ctx.arc(0, 0, 52, 0, 6.283); ctx.restore(); rgba(ctx, (.60, .74, .82)); ctx.fill()
            ctx.move_to(-42, 0); ctx.line_to(-76, -22); ctx.line_to(-76, 22); ctx.close_path(); ctx.fill(); ctx.arc(30, -5, 5, 0, 6.283); rgba(ctx, C["ink"]); ctx.fill(); ctx.restore()
    ctx.restore()


def gov(ctx, x, y, s, a=1.0):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rgba(ctx, C["cream"], a); ctx.rectangle(-230, -250, 460, 250); ctx.fill()
    ctx.move_to(-265, -250); ctx.line_to(0, -390); ctx.line_to(265, -250); ctx.close_path(); rgba(ctx, (.84, .80, .70), a); ctx.fill()
    for i in range(6): rrect(ctx, -212 + i * 77, -240, 38, 215, 8); rgba(ctx, (.76, .72, .62), a); ctx.fill()
    rrect(ctx, -42, -150, 84, 150, 8); rgba(ctx, C["teal"], a); ctx.fill()
    rgba(ctx, (.70, .66, .57), a); ctx.rectangle(-265, -25, 530, 25); ctx.fill()
    limb(ctx, [(0, -390), (0, -505)], 8, C["grey"]); ctx.move_to(0, -505); ctx.line_to(88, -485); ctx.line_to(0, -450); ctx.close_path(); rgba(ctx, C["gold"], a); ctx.fill()
    ctx.restore()


# ================= LED screen =================
def ad(ctx, w, h, kind, T):
    bgc = {"bakery": (.93, .55, .30), "salon": (.72, .20, .48), "tuition": (.16, .36, .72), "phones": (.10, .52, .50), "shop": (.62, .12, .22), "logo": C["cream"], "blank": (.12, .42, .72), "ads": (.12, .42, .72), "sale": C["gold"]}[kind]
    rgba(ctx, bgc); ctx.rectangle(0, 0, w, h); ctx.fill()
    for i in range(7):   # moving light stripes
        xx = (i * w / 4 + T * w * .14) % (w * 1.75) - w * .4
        ctx.move_to(xx, 0); ctx.line_to(xx + w * .10, 0); ctx.line_to(xx - w * .08, h); ctx.line_to(xx - w * .18, h); ctx.close_path(); rgba(ctx, WHITE, .10); ctx.fill()
    b = 1 + .05 * math.sin(T * 5); u = h / 300
    if kind == "logo":
        ls = h * .86 / LOGO.get_height(); ctx.save(); ctx.translate(w / 2 - LOGO.get_width() * ls / 2, h * .07); ctx.scale(ls, ls); ctx.set_source_surface(LOGO, 0, 0); ctx.paint(); ctx.restore(); return
    if kind == "blank": return
    if kind in ("ads", "sale"):
        text(ctx, "ADS" if kind == "ads" else "SALE", w / 2, h / 2, 190 * u, C["cream"] if kind == "ads" else C["maroon"], 1, b, stroke=C["ink"] if kind == "ads" else None, sw=12 * u); return
    ctx.save(); ctx.translate(w / 2, h * .37); ctx.scale(u * b, u * b)
    if kind == "bakery":
        ctx.arc(0, 20, 82, math.pi, 0); ctx.close_path(); rgba(ctx, (.98, .82, .52)); ctx.fill(); rrect(ctx, -86, 12, 172, 46, 16); rgba(ctx, (.80, .48, .22)); ctx.fill()
        for i in (-40, 0, 40): limb(ctx, [(i - 10, -22), (i + 10, -44)], 9, (.86, .58, .30))
    elif kind == "salon":
        for sx in (-1, 1): limb(ctx, [(sx * 30, 45), (-sx * 42, -78)], 14, WHITE); ctx.new_sub_path(); ctx.arc(sx * 40, 58, 23, 0, 6.283); ctx.set_line_width(12); rgba(ctx, C["gold"]); ctx.stroke()
    elif kind == "tuition":
        for sx in (-1, 1): ctx.move_to(0, -40); ctx.curve_to(sx * 40, -70, sx * 80, -60, sx * 112, -48); ctx.line_to(sx * 112, 52); ctx.curve_to(sx * 80, 38, sx * 40, 32, 0, 62); ctx.close_path(); rgba(ctx, WHITE if sx > 0 else C["cream"]); ctx.fill()
        for i in range(3): limb(ctx, [(26, -28 + i * 24), (90, -34 + i * 24)], 6, C["grey"]); limb(ctx, [(-26, -28 + i * 24), (-90, -34 + i * 24)], 6, C["grey"])
    elif kind == "phones":
        rrect(ctx, -46, -88, 92, 160, 16); rgba(ctx, C["ink"]); ctx.fill(); rrect(ctx, -37, -76, 74, 132, 8); rgba(ctx, (.45, .82, .92)); ctx.fill()
    else:
        rrect(ctx, -90, -30, 180, 95, 8); rgba(ctx, C["cream"]); ctx.fill(); rrect(ctx, -102, -78, 204, 52, 12); rgba(ctx, C["gold"]); ctx.fill(); rrect(ctx, -22, 0, 44, 65, 5); rgba(ctx, C["teal"]); ctx.fill()
    ctx.restore()
    text(ctx, {"bakery": "BAKERY", "salon": "SALON", "tuition": "TUITION", "phones": "PHONES", "shop": "SHOP"}[kind], w / 2, h * .80, 76 * u, C["cream"])


def led(ctx, x, y, w, h, T, kind="ads", on=1.0, base=None, prev=None, mix=1.0, mods=None, a=1.0, frame=1.0):
    """x,y = screen centre, base = ground y for the poles, mods = share of modules mounted."""
    if w <= 4: return
    if a < 1: ctx.push_group()
    if base:
        for px in (-w * .3, w * .3): rgba(ctx, C["grey"]); ctx.rectangle(x + px - w * .02, y + h / 2, w * .04, base - y - h / 2); ctx.fill()
        rgba(ctx, (.42, .46, .47)); ctx.rectangle(x - w * .36, base - 16, w * .72, 16); ctx.fill()
    if on > .05: glow(ctx, x, y, w * .85, (.35, .75, 1) if kind != "sale" else C["gold"], .30 * on)
    p = max(8, w * .022); rrect(ctx, x - w / 2 - p, y - h / 2 - p, w + 2 * p, h + 2 * p, p * 1.3); rgba(ctx, C["ink"]); ctx.fill()
    ctx.save(); ctx.translate(x - w / 2, y - h / 2); ctx.rectangle(0, 0, w, h); ctx.clip()
    rgba(ctx, (.06, .08, .10)); ctx.paint()
    if on > 0:
        if prev and mix < 1:
            ctx.save(); ctx.translate(-w * eio(mix), 0); ad(ctx, w, h, prev, T); ctx.restore(); ctx.save(); ctx.translate(w * (1 - eio(mix)), 0); ad(ctx, w, h, kind, T); ctx.restore()
        else: ad(ctx, w, h, kind, T)
        if on < 1: rgba(ctx, (.05, .07, .09), 1 - on); ctx.paint()
    if mods is not None:
        for i in range(24):
            r, c = divmod(i, 6)
            if i >= mods * 24: rgba(ctx, (.05, .16, .16)); ctx.rectangle(c * w / 6, r * h / 4, w / 6, h / 4); ctx.fill()
            rgba(ctx, C["grey"], .5); ctx.rectangle(c * w / 6, r * h / 4, w / 6, h / 4); ctx.set_line_width(3); ctx.stroke()
    st = 12; rgba(ctx, (0, 0, 0), .13); ctx.set_line_width(2)
    for i in range(int(w // st) + 1): ctx.move_to(i * st, 0); ctx.line_to(i * st, h)
    for i in range(int(h // st) + 1): ctx.move_to(0, i * st); ctx.line_to(w, i * st)
    ctx.stroke(); ctx.restore()
    if a < 1: ctx.pop_group_to_source(); ctx.paint_with_alpha(a)


def coin(ctx, x, y, r, T, ph=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(max(.15, abs(math.cos(T * 4 + ph))), 1)
    ctx.arc(0, 0, r, 0, 6.283); rgba(ctx, C["gold"]); ctx.fill(); ctx.arc(0, 0, r * .72, 0, 6.283); ctx.set_line_width(r * .13); rgba(ctx, (.80, .52, .08)); ctx.stroke()
    ctx.restore(); text(ctx, "Rs", x, y, r * .85, (.55, .34, .04), scale=max(.15, abs(math.cos(T * 4 + ph))))


def coins(ctx, x0, y0, x1, y1, T, t0, t1, n=7, r=34, arc=260):
    for i in range(n * 3):
        q = (T - t0 - i * .2) / .95
        if 0 < q < 1 and t0 + i * .2 < t1:
            e = eio(q); coin(ctx, x0 + (x1 - x0) * e, y0 + (y1 - y0) * e - arc * math.sin(math.pi * e), r, T, i)


def cloud(ctx, x, y, s, col=C["cream"], a=1.0):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for dx, dy, r in ((-95, 10, 62), (-28, -38, 84), (62, -18, 70), (112, 22, 50)): ctx.new_sub_path(); ctx.arc(dx, dy, r, 0, 6.283)
    rgba(ctx, col, a); ctx.fill(); rrect(ctx, -155, 5, 315, 68, 34); ctx.fill(); ctx.restore()


def sun(ctx, x, y, s, T, a=1.0):
    if s <= 0: return
    glow(ctx, x, y, 260 * s, C["gold"], .35 * a)
    for i in range(12):
        q = i * math.pi / 6 + T * .4; limb(ctx, [(x + 98 * s * math.cos(q), y + 98 * s * math.sin(q)), (x + 128 * s * math.cos(q), y + 128 * s * math.sin(q))], 13 * s, C["gold"])
    ctx.arc(x, y, 76 * s, 0, 6.283); rgba(ctx, C["gold"], a); ctx.fill()


def head(ctx, s_, T, t0, y=440, size=150, col=C["gold"]):
    text(ctx, s_, W / 2, y, size, col, seg(T, t0, t0 + .15), pop(T, t0), stroke=C["ink"], sw=size * .09)


def tag(ctx, s_, x, y, T, t0, size=70, fg=C["cream"], b=C["maroon"]):
    pill_text(ctx, s_, x, y, size, fg, b, seg(T, t0, t0 + .15), pop(T, t0))


def veil(ctx, a, col=(.01, .04, .04)):
    if a > 0: rgba(ctx, col, a); ctx.paint()


def thought(ctx, x, y, w, h, k):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); rrect(ctx, -w / 2, -h / 2, w, h, 90); rgba(ctx, C["cream"]); ctx.fill()
    for dx, dy, r in ((-w * .06, h / 2 + 36, 27), (-w * .02, h / 2 + 88, 16)): ctx.arc(dx, dy, r, 0, 6.283); ctx.fill()
    ctx.restore()


def bars(ctx, x, y, s, k):
    for i in range(4):
        h = (70 + i * 62) * s * eout(clamp(k * 4 - i)); rrect(ctx, x + (i - 2) * 92 * s, y - h, 68 * s, max(h, .1), 10 * s); rgba(ctx, [C["tealL"], C["tealL"], C["teal"], C["maroonL"]][i]); ctx.fill()


# ================= scenes =================
def A1(ctx, t, T, d):   # the government officer and his one question
    skyline(ctx, T, T * 14); ground(ctx)
    gov(ctx, 760, GY - 30, 1.35)
    wk = 1 - seg(T, 1.3, 1.5); x = 180 + 190 * eout(seg(T, -.5, 1.5))
    sir(ctx, x, GY + 95, 1.95, T, walk=wk, arm="down" if T < 3.9 else "think")
    if T < 6.0:
        for i in range(3):
            k = pop(T, 4.35 + i * .22); text(ctx, "?", x + 5 + (i - 1) * 150, 610 - (i == 1) * 80, 210, C["gold"], 1, k * (1 + .05 * math.sin(T * 6 + i)), stroke=C["ink"], sw=16)
    if T > 6.1:
        thought(ctx, 580, 480, 800, 380, pop(T, 6.1)); bars(ctx, 420, 635, 1.02, seg(T, 6.7, 8.3))
        u = seg(T, 7.6, 8.1); text(ctx, "INCOME", 780, 560, 108, C["teal"], u, pop(T, 7.3))
        if T > 7.9:
            ax, ay = 780, 455 - 18 * abs(math.sin(T * 5)); kk = pop(T, 7.9); ctx.move_to(ax, ay - 75 * kk); ctx.line_to(ax + 62 * kk, ay); ctx.line_to(ax + 24 * kk, ay); ctx.line_to(ax + 24 * kk, ay + 35 * kk); ctx.line_to(ax - 24 * kk, ay + 35 * kk); ctx.line_to(ax - 24 * kk, ay); ctx.line_to(ax - 62 * kk, ay); ctx.close_path(); rgba(ctx, C["maroonL"]); ctx.fill()


def A2(ctx, t, T, d):   # no new burden on people; a benefit for the whole area
    if T < 12.3:
        street(ctx, T)
        press = 1 - seg(T, 11.2, 11.6)
        wy = 700 + 130 * eout(seg(T, 9.7, 10.5)) - 900 * eio(seg(T, 11.75, 12.25))
        for i, x in enumerate((200, 420, 650, 880)): folk(ctx, [0, 1, 2, 3][i], x, GY + 90, 1.5 - .07 * press, T, arm="up" if T < 11.75 else "down", **({"acc": ("worry",) + CROWD[i].get("acc", ())} if T < 11.4 else {}))
        ctx.save(); ctx.translate(W / 2, wy); ctx.arc(0, -165, 62, 0, 6.283); ctx.set_line_width(34); rgba(ctx, C["grey"]); ctx.stroke()
        ctx.move_to(-300, -120); ctx.line_to(300, -120); ctx.line_to(400, 110); ctx.line_to(-400, 110); ctx.close_path(); rgba(ctx, (.30, .34, .36)); ctx.fill(); coin(ctx, 0, -5, 78, 0); ctx.restore()
        if T < 11.95: xmark(ctx, W / 2, wy - 20, 1.7, seg(T, 11.0, 11.4))
        return
    k = seg(T, 12.4, 15.0)
    street(ctx, T, lit=.15 + .75 * k, grow=.9 + .3 * eout(k))
    glow(ctx, W / 2, 1150, 700 * k + 1, C["gold"], .25)
    head(ctx, "WHOLE AREA", T, 13.3, 480, 170)
    for i in range(6): folk(ctx, i, 130 + i * 164, GY + 90, 1.25 * pop(T, 12.6 + i * .12), T, arm="up" if T > 14.4 else "down", hop=(18 * abs(math.sin(T * 7 + i)) if T > 14.4 else 0))
    ctx.new_sub_path(); ctx.arc(W / 2, 1150, 470 * eout(k), 0, 6.283); ctx.set_line_width(10); rgba(ctx, C["gold"], .8 * (1 - seg(T, 14.6, 15.3))); ctx.stroke()


def A3(ctx, t, T, d):   # he walks through town, looks for where people gather
    off = (T - 15.8) * 330
    street(ctx, T, off)
    for i in range(6):
        x = (i * 430 - off) % 2580 - 260
        if i % 2: tree(ctx, x, GY - 20, 1.25)
        else: shop(ctx, x, GY - 165, .95, ["SHOP", "", "TEA", "", "BOOKS"][i % 5], [C["maroon"], C["teal"], (.75, .45, .12)][i // 2])
    for i in range(5):
        x = (i * 380 + 700 - off * 1.25) % 1900 - 200; folk(ctx, i + 3, x, GY + 40, 1.0, T, walk=1, face=-1)
    sir(ctx, 420, GY + 130, 1.85, T, walk=1, arm="down" if T < 18.2 else "point")
    if T > 18.0:
        k = pop(T, 18.0); mx, my = 640 + 90 * math.sin(T * 2), 720 + 40 * math.cos(T * 2.4)
        limb(ctx, [(mx + 105 * k, my + 105 * k), (mx + 215 * k, my + 215 * k)], 38, C["maroon"]); ctx.arc(mx, my, 150 * k, 0, 6.283); rgba(ctx, (.75, .92, .95), .22); ctx.fill_preserve(); ctx.set_line_width(24); rgba(ctx, C["gold"]); ctx.stroke()
        for i in range(3): fig(ctx, mx - 70 + i * 70, my + 85, .36 * pop(T, 18.7 + i * .25), T, ph=i, **{k2: v for k2, v in CROWD[i].items()})
    head(ctx, "WHERE?", T, 19.0, 430, 150)


def A4(ctx, t, T, d):   # bus stand, crowds from 6 am until night
    q = seg(T, 21.2, 24.0); ang = math.pi * (1 - q); sx, sy = W / 2 + 430 * math.cos(ang), 830 - 250 * math.sin(ang)
    if q < 1: sun(ctx, sx, sy, .85, T)
    else:
        ctx.arc(860, 560, 62 * pop(T, 24.0), 0, 6.283); rgba(ctx, C["cream"]); ctx.fill(); ctx.arc(888, 540, 56 * pop(T, 24.0), 0, 6.283); rgba(ctx, C["bg1"]); ctx.fill()
    skyline(ctx, T, 300, lit=.15 + .6 * q); ground(ctx)
    shelter(ctx, W / 2 - 40, GY - 20, 1.12)
    bus(ctx, 1500 - 1000 * eout(seg(T, 21.4, 23.0)) - 1500 * eio(seg(T, 25.6, 27.3)), GY + 95, 1.12, T, 1)
    n = 7
    for i in range(n): folk(ctx, i, 95 + i * 150, GY + 60 + (i % 2) * 90, 1.12 * pop(T, 21.35 + i * .16), T, walk=.35)
    if T > 24.0:
        veil(ctx, .45 * seg(T, 24.0, 24.2))
        for i, (idx, t0, x) in enumerate(((2, 24.05, 225), (0, 25.05, 540), (1, 26.0, 855))):
            glow(ctx, x, GY - 260, 260, C["gold"], .28 * seg(T, t0, t0 + .2)); folk(ctx, idx, x, GY + 110, (2.15 if idx == 2 else 1.8) * pop(T, t0), T, walk=.5)
    head(ctx, "6 AM", T, 21.5, 380, 150) if T < 24 else None


def A5(ctx, t, T, d):   # the market
    street(ctx, T, 500, lit=.4)
    stall(ctx, 280, GY + 10, 1.2 * pop(T, 27.3), "veg", T, C["maroonL"]); stall(ctx, 800, GY + 10, 1.2 * pop(T, 27.5), "fish", T, C["teal"])
    head(ctx, "MARKET", T, 27.4, 520, 190)
    for i in range(8):
        dr = 1 if i % 2 else -1; x = ((i * 190 + dr * (T - 27) * 210) % 1500) - 200
        folk(ctx, i, x, GY + 70 + (i % 3) * 45, 1.2, T, walk=1, face=dr)


def A6(ctx, t, T, d):   # the idea: a big LED screen, ads, income
    if T < 34.72:
        skyline(ctx, T, 100); ground(ctx)
        k = seg(T, 33.6, 33.8); bulb(ctx, W / 2, 610, 1.3 * pop(T, 33.2), k); sir(ctx, W / 2, GY + 130, 1.7, T, arm="think" if T < 33.6 else "up", hop=40 * math.sin(math.pi * seg(T, 33.6, 34.0)))
        return
    skyline(ctx, T, 300, lit=.35); ground(ctx)
    u = pop(T, 36.6, .55); kind = "ads" if T > 40.9 else "logo"
    led(ctx, W / 2, 860, 860 * u, 480 * u, T, "blank", on=0 if T < 38.0 else (1 if T > 40.9 else .55 + .3 * abs(math.sin(T * 5))), base=GY - 20) if T < 40.9 else led(ctx, W / 2, 860, 860, 480, T, ["ads", "bakery", "salon", "phones"][int((T - 40.9) / .75) % 4], base=GY - 20)
    if T < 40.9 and T > 37.9: text(ctx, "LED SCREEN", W / 2, 860, 160, C["cream"], 1, pop(T, 37.9), stroke=C["ink"], sw=14)
    for i in range(7): folk(ctx, i, 100 + i * 148, GY + 80 + (i % 2) * 60, 1.0 * pop(T, 34.9 + i * .1), T, face=1 if i < 4 else -1)
    head(ctx, "BUSINESS", T, 40.0, 440, 140) if T < 42.3 else head(ctx, "INCOME", T, 42.9, 440, 150)
    if T > 42.3:
        gov(ctx, 860, GY + 130, .95 * pop(T, 42.3)); coins(ctx, 420, 950, 860, 1330, T, 42.4, 44.5, r=40)


def A7(ctx, t, T, d):   # good idea, but three questions
    skyline(ctx, T, 700, lit=.2, a=.6); ground(ctx)
    bad = T > 46.2
    alone = seg(T, 53.2, 53.6)
    sir(ctx, W / 2, GY + 130, 1.75 - .1 * alone, T, arm="up" if not bad else "think", acc=("worry",) if bad else ())
    if not bad:
        bulb(ctx, W / 2, 560, 1.15 * pop(T, 44.5), 1); check(ctx, W / 2 + 270, 640, 1.0, seg(T, 45.1, 45.5)); return
    if T < 47.6: text(ctx, "?", W / 2, 640, 430, C["maroonL"], 1, pop(T, 46.3) * (1 + .04 * math.sin(T * 8)), stroke=C["ink"], sw=26)
    cards = ((47.6, "SCREEN?", 270, 640), (49.75, "INSTALL?", 810, 640), (51.65, "ADS MANAGE?", 540, 400))
    for i, (t0, s_, x, y) in enumerate(cards):
        k = pop(T, t0)
        if k <= 0: continue
        y += 14 * math.sin(T * 3 + i) + 45 * alone; x += 10 * math.sin(T * 14 + i) * alone * .6
        ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ww = 470 if i < 2 else 620; rrect(ctx, -ww / 2, -95, ww, 190, 34); rgba(ctx, C["cream"]); ctx.fill(); ctx.restore(); text(ctx, s_, x, y, 104, [C["maroon"], C["teal"], C["maroon"]][i], 1, k)
    if alone:
        for i in range(3):
            q = (T * .9 + i / 3) % 1; ctx.arc(W / 2 + 118 + 40 * q, 800 + 150 * q, 13, 0, 6.283); rgba(ctx, (.55, .82, .95), 1 - q); ctx.fill()


def A8(ctx, t, T, d):   # calls an advertising agency: us
    if T < 61.4:
        skyline(ctx, T, 400); ground(ctx)
        sir(ctx, 250, GY + 130, 1.85, T, arm="phone")
        u = pop(T, 58.6); ctx.save(); ctx.translate(790, GY - 20); ctx.scale(u, u); rrect(ctx, -215, -640, 430, 640, 18); rgba(ctx, C["teal"]); ctx.fill()
        for r in range(4):
            for c in range(3): rrect(ctx, -170 + c * 120, -470 + r * 98, 92, 68, 8); rgba(ctx, C["gold"] if (r + c + int(T * 2)) % 3 else (.60, .82, .85)); ctx.fill()
        rrect(ctx, -50, -95, 100, 95, 8); rgba(ctx, C["ink"]); ctx.fill(); rrect(ctx, -240, -610, 480, 108, 16); rgba(ctx, C["maroon"]); ctx.fill(); ctx.restore(); text(ctx, "AGENCY", 790, GY - 20 - 556 * u, 84 * u, C["cream"])
        for i in range(4):
            q = (T * .8 + i / 4) % 1; ctx.new_sub_path(); ctx.arc(420, 830, 40 + 230 * q, -.75, .35); ctx.set_line_width(15); rgba(ctx, C["gold"], (1 - q)); ctx.stroke()
        head(ctx, "ADVERTISING AGENCY", T, 59.0, 440, 122)
        return
    k = pop(T, 63.25, .5)
    if T < 63.25:
        r = 130 + 25 * math.sin(T * 9); glow(ctx, W / 2, 940, 520, C["gold"], .16 + .1 * math.sin(T * 9))
        for i in range(3): ctx.arc(W / 2 - 110 + i * 110, 940, 30 * pop(T, 61.7 + i * .35), 0, 6.283); rgba(ctx, C["gold"]); ctx.fill()
    else:
        for i in range(14):
            q = i * 6.283 / 14 + T * .25; ctx.move_to(W / 2, 940); ctx.line_to(W / 2 + 1500 * math.cos(q), 940 + 1500 * math.sin(q)); ctx.line_to(W / 2 + 1500 * math.cos(q + .2), 940 + 1500 * math.sin(q + .2)); ctx.close_path(); rgba(ctx, C["gold"], .10); ctx.fill()
        draw_logo_card(ctx, W / 2, 940, 1.15 * k); veil(ctx, .8 * (1 - seg(T, 63.25, 63.5)), WHITE)


def A9(ctx, t, T, d):   # site survey: crowd, view side, sunlight, height
    skyline(ctx, T, 900, lit=.3); ground(ctx)
    if T < 66.7:
        pin(ctx, 290, 890, 2.9 * pop(T, 65.0), C["maroonL"]); pin(ctx, 790, 890, 2.9 * pop(T, 65.4), C["gold"])
        tag(ctx, "BUS STAND", 290, 980, T, 65.0, 76); tag(ctx, "MARKET", 790, 980, T, 65.4, 76, C["ink"], C["gold"])
        for i in range(3): fig(ctx, -200 + 520 * eout(seg(T, 64.5, 66.0)) + i * 230, GY + 120, 1.2, T, top=C["tealL"], bottom=NAVY, acc=("helmet", "vest"), walk=1 - seg(T, 65.8, 66), ph=i)
        return
    led(ctx, 700, 900, 560, 320, T, on=0, base=GY - 20, a=.9)
    for i in range(6): folk(ctx, i, 70 + i * 92, GY + 80 + (i % 2) * 60, .92 * pop(T, 66.8 + i * .1), T, walk=.3)
    fig(ctx, 940, GY + 140, 1.5, T, top=C["tealL"], bottom=NAVY, acc=("helmet", "vest"), arm="point", face=-1)
    if T > 68.0:   # view cone
        k = eout(seg(T, 68.0, 68.6)); ctx.move_to(200, 1180); ctx.line_to(200 + 220 * k, 1180 - 440 * k); ctx.line_to(200 + 220 * k, 1180 - 120 * k); ctx.close_path(); rgba(ctx, (.55, .85, 1), .30); ctx.fill()
        ctx.save(); ctx.translate(180, 1180); ctx.scale(1.3 * pop(T, 68.0), 1.3 * pop(T, 68.0)); ctx.save(); ctx.scale(1, .55); ctx.arc(0, 0, 62, 0, 6.283); ctx.restore(); rgba(ctx, WHITE); ctx.fill(); ctx.arc(8, 0, 25, 0, 6.283); rgba(ctx, C["teal"]); ctx.fill(); ctx.arc(8, 0, 11, 0, 6.283); rgba(ctx, C["ink"]); ctx.fill(); ctx.restore()
    if T > 69.6: sun(ctx, 190, 640, 1.0 * pop(T, 69.6), T); [limb(ctx, [(310 + i * 10, 690 + i * 34), (310 + 110 * seg(T, 69.8, 70.3) + i * 10, 720 + i * 34)], 9, C["gold"]) for i in range(3)]
    if T > 71.0:
        k = eout(seg(T, 71.0, 71.6)); y1 = GY - 25 - 640 * k; limb(ctx, [(1025, GY - 25), (1025, y1)], 12, C["gold"])
        for yy in (GY - 25, y1): limb(ctx, [(995, yy), (1055, yy)], 12, C["gold"])
        tag(ctx, "HEIGHT", 700, 640, T, 71.2, 74, C["ink"], C["gold"])
    for i, (t0, s_) in enumerate(((66.9, "CROWD"), (68.1, "VIEW"), (69.7, "SUNLIGHT"))):
        if T > t0: tag(ctx, s_, [200, 520, 850][i], 420, T, t0, 74, b=[C["maroon"], C["teal"], C["maroon"]][i])
    check(ctx, 700, 900, 1.5, seg(T, 73.2, 73.6))


def A10(ctx, t, T, d):   # size, quality, structure, weatherproof
    skyline(ctx, T, 200, lit=.3); ground(ctx)
    st = eout(seg(T, 77.6, 79.3))
    if st > 0:   # truss tower behind the screen
        top = GY - 20 - 900 * st
        for px in (250, 830):
            for q in (-38, 38): limb(ctx, [(px + q, GY - 20), (px + q, top)], 15, C["grey"])
            y = GY - 20
            while y > top + 70: limb(ctx, [(px - 38, y), (px + 38, y - 70)], 8, C["grey"]); limb(ctx, [(px + 38, y), (px - 38, y - 70)], 8, C["grey"]); y -= 70
    z = 1 if T > 76.4 else (.62 + .38 * eout(seg(T, 74.9, 75.5)) if T < 75.8 else 1)
    pw = 800 * z * pop(T, 74.5); led(ctx, W / 2, 880, pw, pw * .56, T, "sale" if T < 77.6 else "logo", on=seg(T, 76.3, 76.5), base=GY - 20 if st > 0 else None)
    if T < 77.6:
        if T > 74.9:
            for sx in (-1, 1):
                for sy in (-1, 1):
                    cx, cy = W / 2 + sx * (pw / 2 + 48), 880 + sy * (pw * .28 + 48); limb(ctx, [(cx - sx * 70, cy), (cx, cy), (cx, cy - sy * 70)], 14, C["gold"])
        head(ctx, "SCREEN SIZE", T, 75.2, 460, 150) if T < 76.4 else head(ctx, "QUALITY", T, 76.5, 460, 170)
    elif T < 80.0: head(ctx, "STRUCTURE", T, 78.4, 430, 160)
    for i in range(2): fig(ctx, 130 + i * 820, GY + 120, 1.45, T, top=C["tealL"], bottom=NAVY, acc=("helmet", "vest"), arm="up" if T < 80 else "down", face=1 - 2 * i, ph=i)
    if T > 80.0:
        sun(ctx, 215, 460, .95 * pop(T, 80.05), T); cloud(ctx, 800, 440, 1.25 * pop(T, 80.6), (.62, .70, .74))
        if T > 80.7:
            rgba(ctx, (.60, .84, .96), .8); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for i in range(34):
                x = 610 + (i * 83 % 400); y = 540 + ((i * 131 + T * 1500) % 900); ctx.move_to(x, y); ctx.line_to(x - 12, y + 44)
            ctx.stroke()
        check(ctx, W / 2, 880, 1.6, seg(T, 81.0, 81.4))


def A11(ctx, t, T, d):   # cloud control
    skyline(ctx, T, 1200, lit=.4, a=.7); ground(ctx)
    ks = ["shop", "bakery", "phones", "salon", "tuition"]; tt = max(0, T - 84.3); n = int(tt / 1.15); fr = clamp((tt - n * 1.15) / .35)
    led(ctx, 715, 1080, 620, 350, T, ks[n % 5], base=GY - 20, prev=ks[(n - 1) % 5] if n else None, mix=fr)
    cloud(ctx, W / 2, 690, 1.6 * pop(T, 82.8), C["cream"]); text(ctx, "CLOUD", W / 2, 695, 118, C["teal"], 1, pop(T, 82.9))
    phone(ctx, 215, 1230, 1.15 * pop(T, 84.0), -.06)
    if T > 84.2:
        for i in range(3): rrect(ctx, 125, 1055 + i * 115, 178, 88, 14); rgba(ctx, [C["maroonL"], C["tealL"], C["gold"]][(i + n) % 3]); ctx.fill()
        ctx.arc(215 + 10 * math.sin(T * 5), 1290 - 100 * fr, 34, 0, 6.283); rgba(ctx, C["ink"], .55); ctx.fill()
        for i in range(8):
            q = (T * .9 + i / 8) % 1
            if q < .5: x, y = 215 + (420 - 215) * q * 2, 960 - 210 * q * 2
            else: x, y = 660 + 60 * (q - .5) * 2, 770 + 110 * (q - .5) * 2
            ctx.arc(x, y, 13, 0, 6.283); rgba(ctx, C["gold"]); ctx.fill()
    if T < 86.7: head(ctx, "CONTROL", T, 85.0, 390, 140)
    if T > 87.1:
        x = -200 + 560 * eout(seg(T, 87.1, 88.0)); ctx.save(); ctx.translate(x, GY + 135); ctx.scale(1.1, 1.1)
        rrect(ctx, -170, -165, 240, 135, 14); rgba(ctx, C["cream"]); ctx.fill(); rrect(ctx, 60, -125, 115, 95, 18); rgba(ctx, C["maroonL"]); ctx.fill(); rrect(ctx, 98, -112, 58, 42, 8); rgba(ctx, (.65, .85, .9)); ctx.fill()
        for wx in (-105, 112): ctx.arc(wx, -28, 33, 0, 6.283); rgba(ctx, HAIR); ctx.fill(); ctx.arc(wx, -28, 14, 0, 6.283); rgba(ctx, C["grey"]); ctx.fill()
        ctx.restore(); xmark(ctx, 360, GY + 50, 1.15, seg(T, 88.4, 88.8))


def A12(ctx, t, T, d):   # three months, both projects done
    if T < 93.0:
        for i in range(3):
            k = pop(T, 90.35 + i * .42); x, y = 215 + i * 325, 960
            if k <= 0: continue
            ctx.save(); ctx.translate(x, y); ctx.scale(k, k); rrect(ctx, -145, -175, 290, 350, 28); rgba(ctx, C["cream"]); ctx.fill(); rrect(ctx, -145, -175, 290, 90, 28); rgba(ctx, C["maroon"]); ctx.fill()
            for q in (-70, 70): limb(ctx, [(q, -200), (q, -150)], 16, C["grey"])
            ctx.restore(); text(ctx, str(i + 1), x, y + 48, 200, C["teal"], 1, k); check(ctx, x + 95, y + 165, .6, seg(T, 91.5 + i * .3, 91.8 + i * .3))
        head(ctx, "3 MONTHS", T, 90.5, 560, 200); return
    skyline(ctx, T, 600, lit=.6); ground(ctx)
    for i, x in enumerate((285, 795)):
        k = pop(T, 93.15 + i * .35); led(ctx, x, 850, 440 * k, 270 * k, T, "logo", base=GY - 20); tag(ctx, ["BUS STAND", "MARKET"][i], x, 1050, T, 93.4 + i * .35, 66, b=[C["maroon"], C["teal"]][i]); check(ctx, x, 645, .8, seg(T, 94.2 + i * .15, 94.5 + i * .15))
    head(ctx, "2 PROJECTS", T, 93.3, 470, 170)
    for i in range(4): fig(ctx, 170 + i * 245, GY + 130, 1.12, T, top=C["tealL"], bottom=NAVY, acc=("helmet", "vest"), arm="up" if T > 94.1 else "down", hop=(25 * abs(math.sin(T * 7 + i)) if T > 94.1 else 0), ph=i, face=1 if i < 2 else -1)


def A13(ctx, t, T, d):   # the switch-on moment
    ON = 97.0
    skyline(ctx, T, 300, lit=.25); ground(ctx); veil(ctx, .5 * (1 - seg(T, ON, ON + .3)))
    on = 0 if T < ON else 1
    if T < ON:
        text(ctx, "ON", W / 2, 440, 150, C["gold"], seg(T, 96.2, 96.4), pop(T, 96.2), stroke=C["ink"], sw=14)
    z = 1 + .05 * eout(seg(T, ON, 101))
    if on:
        for i in range(9):
            q = -math.pi / 2 + (i - 4) * .34 + .05 * math.sin(T * 1.5); ctx.move_to(W / 2, 860); ctx.line_to(W / 2 + 1500 * math.cos(q - .06), 860 + 1500 * math.sin(q - .06)); ctx.line_to(W / 2 + 1500 * math.cos(q + .06), 860 + 1500 * math.sin(q + .06)); ctx.close_path(); rgba(ctx, (.5, .85, 1), .13); ctx.fill()
    ks = ["logo", "ads", "bakery", "phones"]; tt = max(0, T - ON - 1.5); n = int(tt / 1.2)
    led(ctx, W / 2, 860, 880 * z, 490 * z, T, ks[n % 4], on=on, base=GY - 20, prev=ks[(n - 1) % 4] if n else None, mix=clamp((tt - n * 1.2) / .3))
    bus(ctx, 930, GY + 20, .8, T, 0)
    for i in range(8):
        x0 = 60 + i * 138; stop = seg(T, 97.9, 98.2); x = x0 - 260 * (1 - eout(seg(T, 95.2, 98.1))) * (1 if i % 2 else -1)
        folk(ctx, i, x, GY + 85 + (i % 2) * 75, 1.22, T, walk=1 - stop, face=(1 if x < W / 2 else -1) if stop else (1 if i % 2 else -1), arm="point" if stop and i % 3 == 0 else ("up" if T > 99.2 and i % 3 == 1 else "down"))
    if on: veil(ctx, .9 * (1 - seg(T, ON, ON + .35)), WHITE)


SMALL = [(105.7, "shop"), (106.45, "salon"), (107.0, "tuition"), (107.9, "bakery"), (108.7, "phones")]


def A14(ctx, t, T, d):   # change; big companies, then small businesses
    skyline(ctx, T, 800, lit=.4 + .3 * seg(T, 101, 103)); ground(ctx)
    if T < 103.45:
        led(ctx, W / 2, 930, 760, 430, T, "ads", base=GY - 20); head(ctx, "CHANGE", T, 101.9, 520, 180)
        for i in range(7): folk(ctx, i, ((i * 175 + (T - 101) * 190) % 1300) - 110, GY + 90 + (i % 2) * 60, 1.15, T, walk=1)
        return
    if T < 105.55:
        for i, (x, h) in enumerate(((250, 720), (540, 860), (830, 660))):
            k = pop(T, 103.6 + i * .15); rrect(ctx, x - 125, GY - 20 - h * k, 250, h * k + .1, 14); rgba(ctx, [C["teal"], NAVY, C["maroon"]][i]); ctx.fill()
            for r in range(int(h * k // 95)):
                for c in range(3): ctx.rectangle(x - 92 + c * 68, GY - h * k + 25 + r * 95, 46, 58); rgba(ctx, C["gold"], .75); ctx.fill()
        head(ctx, "BUSINESS", T, 103.9, 430, 150); return
    cur = "ads"; prev = None; mx = 1; t_ad = 110.0
    if T > t_ad: n = int((T - t_ad) / .62); q = [k for _, k in SMALL]; cur = q[n % 5]; prev = q[(n - 1) % 5] if n else "ads"; mx = clamp((T - t_ad - n * .62) / .25)
    led(ctx, W / 2, 780, 720, 400, T, cur, base=GY - 20, prev=prev, mix=mx)
    for i, (t0, kd) in enumerate(SMALL):
        k = pop(T, t0)
        if k <= 0: continue
        fly = eio(seg(T, 109.7 + i * .12, 110.4 + i * .12)); x = 190 + (i % 3) * 350 if i < 3 else 365 + (i - 3) * 350; y = 1190 if i < 3 else 1440
        x += (W / 2 - x) * fly; y += (780 - y) * fly; q = k * (1 - .8 * fly)
        if fly >= 1: continue
        ctx.save(); ctx.translate(x, y); ctx.scale(q, q); rrect(ctx, -160, -112, 320, 224, 26); rgba(ctx, C["cream"]); ctx.fill(); ctx.translate(-148, -100); rrect(ctx, 0, 0, 296, 200, 18); ctx.clip(); ad(ctx, 296, 200, kd, T); ctx.restore()
    head(ctx, "ADS", T, 110.0, 430, 170)
    if T > 110.6:
        for i in range(5): folk(ctx, i + 2, 140 + i * 200, GY + 110, 1.3 * pop(T, 110.6 + i * .08), T, arm="up", hop=20 * abs(math.sin(T * 7 + i)))


def A15(ctx, t, T, d):   # thousands see it every day, at a fair price
    skyline(ctx, T, 1500, lit=.5); ground(ctx)
    led(ctx, W / 2, 860, 780, 440, T, "shop", base=GY - 20)
    for i in range(27):
        r, c = divmod(i, 9); k = pop(T, 113.0 + i * .035); dr = 1 if r % 2 else -1
        folk(ctx, i, ((c * 145 + dr * (T - 113) * 70 + r * 50) % 1305) - 110, GY - 5 + r * 80, (.72 + r * .13) * k, T, walk=1, face=dr)
    head(ctx, "THOUSANDS", T, 113.5, 450, 180) if T < 115.4 else (head(ctx, "FAIR PRICE", T, 115.5, 450, 170) if T < 118.2 else None)
    if T > 115.4: price_tag(ctx, 870, 1130, 1.25 * pop(T, 115.5), "Rs.", -.18 + .05 * math.sin(T * 4))
    if T > 118.25:
        glow(ctx, W / 2, 860, 720, C["gold"], .35 * seg(T, 118.25, 118.5))
        for i in range(10):
            q = i * .628 + T * .5; rr = 480 * eout(seg(T, 118.25, 118.8)); x, y = W / 2 + rr * math.cos(q), 860 + rr * .75 * math.sin(q); ctx.save(); ctx.translate(x, y); ctx.rotate(T + i)
            for j in range(10): a_ = j * math.pi / 5; rad = 40 if j % 2 == 0 else 17; ctx.line_to(rad * math.sin(a_), -rad * math.cos(a_))
            ctx.close_path(); rgba(ctx, C["gold"]); ctx.fill(); ctx.restore()


def A16(ctx, t, T, d):   # income, customers, a new look
    if T < 123.0:
        skyline(ctx, T, 300, lit=.5); ground(ctx)
        led(ctx, 285, 900, 460, 290, T, ["bakery", "salon", "tuition", "phones"][int(T / .8) % 4], base=GY - 20); gov(ctx, 790, GY + 60, 1.15)
        coins(ctx, 320, 900, 790, 1080, T, 120.0, 122.8, n=9, r=46, arc=330); bars(ctx, 800, 960, .95, seg(T, 120.6, 122.2)); head(ctx, "INCOME", T, 121.0, 440, 180); return
    if T < 126.7:
        skyline(ctx, T, 300, lit=.6); ground(ctx)
        new = T > 124.95
        shop(ctx, W / 2, 1160, 1.85 * (pop(T, 124.95) if new else 1), "NEW SHOP" if new else "SHOP", C["teal"] if new else C["maroon"])
        for i in range(7):
            q = ((T - 123.1) * .55 + i / 7) % 1; sd = 1 if i % 2 else -1; folk(ctx, i, W / 2 - sd * 620 * (1 - q), GY + 100 - 40 * q, 1.35 * (1 - .35 * q) * (1 - seg(q, .92, 1)), T, walk=1, face=sd)
        head(ctx, "CUSTOMERS", T, 123.9, 470, 180) if not new else None
        return
    k = seg(T, 126.8, 128.2); skyline(ctx, T, 300 + 30 * T, lit=.3 + .7 * k, grow=1 + .3 * k); ground(ctx)
    led(ctx, W / 2, 960, 720, 410, T, ["ads", "salon", "phones"][int(T / .7) % 3], base=GY - 20)
    for i in range(12):   # festoon lights
        x = i * 98; y = 600 + 70 * math.sin(math.pi * (i % 6) / 5); kk = pop(T, 126.9 + i * .05); glow(ctx, x, y, 70 * max(kk, .01), [C["gold"], C["maroonL"], C["tealL"]][i % 3], .5); ctx.arc(x, y, 17 * max(kk, 0), 0, 6.283); rgba(ctx, [C["gold"], C["maroonL"], C["tealL"]][i % 3]); ctx.fill()
    for i in range(7): folk(ctx, i, 90 + i * 150, GY + 90 + (i % 2) * 50, 1.15, T, arm="up" if i % 2 else "down", hop=16 * abs(math.sin(T * 6 + i)))
    head(ctx, "NEW LOOK", T, 127.4, 440, 170)


def A17(ctx, t, T, d):   # one idea -> the whole area grows
    k = eout(seg(T, 131.6, 134.4)); skyline(ctx, T, 300, lit=.2 + .8 * k, grow=.75 + 1.0 * k); ground(ctx)
    m = eio(seg(T, 131.4, 132.0)); glow(ctx, W / 2, 900, 900 * k + 1, C["gold"], .22)
    if m < 1: bulb(ctx, W / 2, 960 - 150 * m, 1.8 * pop(T, 129.2) * (1 - m), 1)
    if T > 131.7: led(ctx, W / 2, 960, 600 * pop(T, 131.7), 340 * pop(T, 131.7), T, ["ads", "bakery", "salon"][int(T / .8) % 3], base=GY - 20)
    for i in range(7): folk(ctx, i, 90 + i * 150, GY + 90 + (i % 2) * 50, 1.15 * pop(T, 131.9 + i * .1), T, walk=.3)
    head(ctx, "1 IDEA", T, 130.1, 430, 190) if T < 131.6 else None
    if T > 133.3:
        q = eout(seg(T, 133.3, 134.3)); pts = [(110, 760), (360, 680), (600, 700), (960, 430)]; n = q * 3; P = [pts[0]]
        for i in range(3):
            f = clamp(n - i)
            if f > 0: P.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f))
        limb(ctx, P, 26, C["gold"]); ex, ey = P[-1]; ctx.arc(ex, ey, 32, 0, 6.283); rgba(ctx, C["maroonL"]); ctx.fill()


def A18(ctx, t, T, d):   # who was behind all this? TownLight Media
    if T < 139.6:
        skyline(ctx, T, 700, lit=.3); ground(ctx); m = seg(T, 135.4, 138.6)
        led(ctx, W / 2, 780, 700, 420, T, "ads", on=1, base=GY - 20, mods=m)
        for i, (x, y) in enumerate(((115, 1130), (965, 1130))):   # scaffolds
            for q in (-85, 85): limb(ctx, [(x + q, GY - 10), (x + q, y)], 12, C["gold"])
            limb(ctx, [(x - 110, y), (x + 110, y)], 18, C["gold"]); fig(ctx, x, y - 6, 1.05, T, top=C["tealL"], bottom=NAVY, acc=("helmet", "vest"), arm="up", face=1 - 2 * i, ph=i, hop=4 * abs(math.sin(T * 9 + i)))
        for i in range(3): fig(ctx, 270 + i * 270, GY + 130, 1.15, T, top=C["tealL"], bottom=NAVY, acc=("helmet", "vest"), arm=["point", "phone", "up"][i], face=1 if i < 2 else -1, ph=i * 2)
        if int(T * 9) % 4 == 0:
            for q in range(8): a_ = q * .785; limb(ctx, [(215 + 14 * math.cos(a_), 690 + 14 * math.sin(a_)), (215 + 44 * math.cos(a_), 690 + 44 * math.sin(a_))], 6, C["gold"])
        head(ctx, "PROJECT", T, 136.6, 440, 160); return
    for i in range(14):
        q = i * 6.283 / 14 + T * .25; ctx.move_to(W / 2, 900); ctx.line_to(W / 2 + 1500 * math.cos(q), 900 + 1500 * math.sin(q)); ctx.line_to(W / 2 + 1500 * math.cos(q + .2), 900 + 1500 * math.sin(q + .2)); ctx.close_path(); rgba(ctx, C["gold"], .10 * seg(T, 140.7, 140.9)); ctx.fill()
    for i in range(5): fig(ctx, 140 + i * 200, GY + 130, 1.2 * pop(T, 139.65 + i * .07), T, top=C["tealL"], bottom=NAVY, acc=("helmet", "vest"), arm="up" if T > 140.7 else "down", hop=(26 * abs(math.sin(T * 7 + i)) if T > 140.7 else 0), ph=i, face=1 if i < 3 else -1)
    if T > 140.65: draw_logo_card(ctx, W / 2, 680, 1.0 * pop(T, 140.65, .5)); veil(ctx, .7 * (1 - seg(T, 140.65, 140.9)), WHITE)


def A19(ctx, t, T, d):   # your area, your business -> call -> end card
    if T < 146.1:
        skyline(ctx, T, 300 + T * 25, lit=.6); ground(ctx)
        shop(ctx, 250, GY - 175, 1.05 * pop(T, 143.1), "BUSINESS", C["maroon"]); u = pop(T, 143.9)
        led(ctx, 660, 860, 660 * u, 380 * u, T, ["ads", "bakery", "phones", "salon"][int(T / .75) % 4], base=GY - 20)
        pin(ctx, 250, 960, 2.0 * pop(T, 142.4) * (1 + .04 * math.sin(T * 6)), C["gold"]); head(ctx, "LED SCREEN", T, 144.1, 440, 170)
        for i in range(5): folk(ctx, i, 420 + i * 150, GY + 100 + (i % 2) * 50, 1.15, T, face=1 if i < 2 else -1)
        return
    v = T - 146.1
    draw_logo_card(ctx, W / 2, 800, pop(v, 0, .5) * 1.05)
    b = pop(T, 146.55) * (1 + .04 * math.sin(T * 7)); pill_text(ctx, "CALL US TODAY", W / 2, 1270, 90, C["cream"], C["maroon"], seg(T, 146.55, 146.7), b, padx=60)
    for i, p in enumerate(("070 3333 050", "070 3333 548")): text(ctx, p, W / 2, 1430 + i * 115, 104, C["gold"], seg(T, 146.9 + i * .2, 147.1 + i * .2), pop(T, 146.9 + i * .2), stroke=C["ink"], sw=9)
    # tagline, word by word with the voice
    text(ctx, "BE SEEN,", 258, 360, 88, C["cream"], seg(T, 148.75, 148.9), pop(T, 148.75)); text(ctx, "BE REMEMBERED", 708, 360, 88, C["gold"], seg(T, 149.7, 149.85), pop(T, 149.7))


def THUMB(ctx):
    bg(ctx, 3.0); skyline(ctx, 3, 300, lit=.6); ground(ctx)
    led(ctx, W / 2, 1000, 860, 480, 3.0, "ads", base=GY - 20)
    text(ctx, "1 IDEA", W / 2, 440, 210, C["gold"], stroke=C["ink"], sw=14); text(ctx, "WHOLE TOWN CHANGED", W / 2, 640, 106, C["cream"], stroke=C["ink"], sw=10)
    sir(ctx, 170, GY + 130, 1.65, 1.0, arm="up")
    for i in range(5): folk(ctx, i, 420 + i * 145, GY + 110 + (i % 2) * 40, 1.15, 1.0, arm="up" if i % 2 else "down")


CUTS = [0, 9.5, 15.8, 21.15, 27.2, 32.3, 44.3, 56.65, 64.4, 74.1, 81.9, 90.0, 95.2, 101.0, 112.75, 119.8, 129.0, 134.95, 142.0, 154.5]
FN = [A1, A2, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19]
CUTS = [round(c * 30) / 30 for c in CUTS]
SCENES = [(f"a{i + 1:02d}", f, CUTS[i + 1] - CUTS[i]) for i, f in enumerate(FN)]

# ================= sound: the user's own Mixkit pack + engine pops =================
import os
MX = os.path.join(os.environ.get("MIXKIT", "/mnt/user-data/uploads/Downloads"), "mixkit-")


def _mx(name, a=0.0, dur=None, g=1.0, fade=.25):
    def f(_):
        import subprocess
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-i", MX + name + ".wav"] + (["-t", str(dur)] if dur else []) + ["-ac", "1", "-ar", "44100", "-f", "f32le", "-"], capture_output=True, check=True).stdout
        x = np.frombuffer(raw, np.float32).astype(float); x = x / (np.abs(x).max() + 1e-9) * g; n = min(len(x), int(fade * 44100)); x[-n:] *= np.linspace(1, 0, n); return x
    return f


tlm_audio.KINDS.update(w1=_mx("cinematic-whoosh-fast-transition-1492", g=.55), w2=_mx("arrow-whoosh-1491", g=.45), w3=_mx("fast-small-sweep-transition-166", g=.45), w4=_mx("air-woosh-1489", dur=1.6, g=.5),
                       note=_mx("retro-game-notification-212", g=.35), clap=_mx("small-group-cheer-and-applause-518", a=.2, dur=4.2, g=.5, fade=1.5), heart=_mx("cinematic-transition-swoosh-heartbeat-trailer-488", dur=2.2, g=.6, fade=.3))
SFX = [(max(0, c - .25), ["w1", "w2", "w4", "w3"][i % 4], 1, None) for i, c in enumerate(CUTS[:-1])]
P_ = [4.35, 4.57, 4.79, 6.1, 7.3, 7.9, 18.0, 18.7, 24.05, 25.05, 26.0, 27.3, 27.5, 33.2, 36.6, 40.0, 42.3, 47.6, 49.75, 51.65, 58.6, 61.7, 62.05, 62.4, 65.0, 65.4, 66.9, 68.1, 69.7, 71.2, 75.2, 80.05, 80.6, 82.8, 84.0, 85.0,
      90.35, 90.77, 91.19, 93.15, 93.5, 103.6, 103.75, 103.9] + [a for a, _ in SMALL] + [113.5, 115.5, 121.0, 123.9, 127.4, 130.1, 136.6, 142.4, 143.1, 143.9, 146.55, 146.9, 147.1]
SFX += [(t, "pop", .75, 850 + (i * 97) % 400) for i, t in enumerate(P_)]
SFX += [(t, "ding", .55, f) for t, f in ((13.3, 1320), (19.0, 1320), (33.65, 1760), (45.1, 1568), (73.2, 1568), (76.5, 1320), (81.0, 1568), (91.5, 1320), (91.8, 1480), (92.1, 1760), (118.25, 1760), (124.95, 1568), (133.3, 1760), (148.75, 1320), (149.7, 1760))]
SFX += [(t, "impact", .8, None) for t in (11.0, 37.9, 46.3, 63.25, 78.4, 88.4, 97.0, 110.0, 140.65)]
SFX += [(61.2, "heart", .8, None), (87.1, "w3", .8, None), (94.1, "clap", .55, None), (97.3, "clap", 1, None), (140.8, "clap", .9, None), (58.0, "note", .8, None)]
SFX += [(42.5 + i * .3, "ding", .25, 2100) for i in range(6)] + [(120.2 + i * .3, "ding", .25, 2100) for i in range(9)] + [(135.5 + i * .32, "tick", 1, None) for i in range(10)]
