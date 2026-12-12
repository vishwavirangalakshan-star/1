"""EP04: Coca-Cola "Share a Coke" (Australia, summer 2011/12).
Sources: Coca-Cola Australia "Local idea goes global"; The Coca-Cola Company "How a campaign got its start down under";
Marketing Magazine AU post-analysis; Cannes Lions entry (lovethework.com).
Timing: L[i] = start (s) of sentence i in the voice, VEND = end of speech. Scene code uses the global time T.
"""
import math
from tlm import *

TITLE = "Coke bottle එකේ ඔයාගේ නම – Share a Coke"

# 0 hook: your name on a bottle? | 1 would you walk past? | 2 2011 Australia | 3 removed the logo
# 4 150 popular names | 5 Share a Coke with Matt Sarah Jess | 6 before launch, no ad, into fridges
# 7 people searched names | 8 talked online | 9 no name? custom cans 300,000+ | 10 result: young adults +7%
# 11 Facebook +870% | 12 went worldwide | 13 lesson: favourite word = own name | 14 use customer's name
# 15 message, offer, screen | 16 would you buy? comment | 17 next story | 18 follow
L = [0.0, 2.44, 5.71, 7.49, 11.54, 15.28, 18.18, 22.81, 26.01, 28.06, 33.47, 37.6, 40.97, 43.32, 47.54, 50.51, 53.35, 56.97, 60.80]
VEND = 61.33
NAMES = ["MATT", "SARAH", "JESS"]


def s(i): return L[i]


# ---------- props ----------
def bottle(ctx, x, y, sc, name="", rot=0.0, a=1.0, col=None):
    """Generic soda bottle with a red label (not the real contour bottle or logo)."""
    if sc <= 0 or a <= 0: return
    col = col or C["mc"]
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    ctx.push_group()
    ctx.move_to(-32, -300); ctx.line_to(32, -300); ctx.line_to(32, -230)
    ctx.curve_to(32, -170, 95, -150, 95, -60); ctx.line_to(95, 260)
    ctx.curve_to(95, 300, 70, 310, 0, 310); ctx.curve_to(-70, 310, -95, 300, -95, 260)
    ctx.line_to(-95, -60); ctx.curve_to(-95, -150, -32, -170, -32, -230); ctx.close_path()
    rgba(ctx, (0.22, 0.10, 0.07)); ctx.fill()
    rrect(ctx, -40, -335, 80, 45, 10); rgba(ctx, col); ctx.fill()
    ctx.rectangle(-95, -10, 190, 170); rgba(ctx, col); ctx.fill()
    ctx.rectangle(-95, 10, 190, 10); rgba(ctx, C["cream"]); ctx.fill()
    ctx.move_to(-60, -120); ctx.curve_to(-70, -40, -70, 120, -62, 230)
    ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgba(ctx, (1, 1, 1), 0.25); ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()
    if name:
        ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
        fs = 62 if len(name) <= 5 else 50
        text(ctx, name, 0, 90 * sc, fs * sc, C["cream"], a)
        ctx.restore()


def can(ctx, x, y, sc, name, a=1.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -80, -140, 160, 280, 26); rgba(ctx, C["mc"], a); ctx.fill()
    rrect(ctx, -70, -150, 140, 22, 10); rgba(ctx, C["grey"], a); ctx.fill()
    ctx.restore()
    text(ctx, name, x, y, 50 * sc, C["cream"], a)


def fridge(ctx, x, y, sc, open_k=1.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -330, -470, 660, 940, 40); rgba(ctx, (0.85, 0.87, 0.88)); ctx.fill()
    rrect(ctx, -295, -435, 590, 870, 24); rgba(ctx, (0.62, 0.80, 0.86)); ctx.fill()
    for sy in (-140, 160):
        rrect(ctx, -295, sy, 590, 14, 6); rgba(ctx, (0.85, 0.87, 0.88)); ctx.fill()
    ctx.restore()


def magnifier(ctx, x, y, sc):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.arc(0, 0, 90, 0, 6.283); rgba(ctx, (0.8, 0.95, 1.0), 0.25); ctx.fill_preserve()
    ctx.set_line_width(22); rgba(ctx, C["gold"]); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(34)
    ctx.move_to(65, 65); ctx.line_to(170, 170); ctx.stroke()
    ctx.restore()


def bubble(ctx, x, y, sc, col, a=1.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -110, -70, 220, 140, 40); rgba(ctx, col, a); ctx.fill()
    ctx.move_to(-50, 60); ctx.line_to(-80, 115); ctx.line_to(-5, 60); ctx.close_path(); ctx.fill()
    for i in range(3):
        ctx.arc(-50 + i * 50, 0, 13, 0, 6.283); rgba(ctx, C["cream"], a); ctx.fill()
    ctx.restore()


def globe(ctx, x, y, sc, T):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.arc(0, 0, 200, 0, 6.283); rgba(ctx, C["teal"]); ctx.fill()
    ctx.save(); ctx.arc(0, 0, 200, 0, 6.283); ctx.clip()
    off = (T * 60) % 400
    for bx, by, r in [(-120, -60, 70), (40, 40, 90), (150, -100, 50), (-60, 110, 50)]:
        for dx in (-400, 0, 400):
            ctx.arc(bx + off + dx, by, r, 0, 6.283); rgba(ctx, C["tealL"]); ctx.fill()
    ctx.restore()
    ctx.arc(0, 0, 200, 0, 6.283); ctx.set_line_width(10); rgba(ctx, C["cream"], 0.6); ctx.stroke()
    ctx.restore()


def led_screen(ctx, x, y, sc, msg, a=1.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -300, -170, 600, 340, 20); rgba(ctx, C["ink"], a); ctx.fill()
    rrect(ctx, -280, -150, 560, 300, 10); rgba(ctx, (0.08, 0.12, 0.20), a); ctx.fill()
    ctx.restore()
    text(ctx, msg, x, y, 78 * sc, C["gold"], a)


# ---------- scenes ----------
def S1(ctx, t, T, d):   # hook: your name on a bottle in the fridge?
    fridge(ctx, W / 2, 1150, 1.0 * pop(T, 0.05))
    for i, nm in enumerate(["", "YOU", ""]):
        bottle(ctx, W / 2 + (i - 1) * 180, 990, 0.47 * pop(T, 0.3 + i * 0.12), nm)
    for i in range(3):
        bottle(ctx, W / 2 + (i - 1) * 180, 1330, 0.45 * pop(T, 0.5 + i * 0.1))
    k = seg(T, 1.0, 1.4)
    if k > 0:
        glow(ctx, W / 2, 990, 260, C["gold"], 0.45 * k)
        bottle(ctx, W / 2, 990, 0.47 + 0.08 * k, "YOU")
    text(ctx, "YOUR NAME", W / 2, 380, 130, C["gold"], seg(T, 0.2, 0.4), pop(T, 0.2), stroke=C["ink"], sw=12)
    text(ctx, "ON A BOTTLE?", W / 2, 520, 110, C["cream"], seg(T, 0.6, 0.8), pop(T, 0.6))
    pill_text(ctx, "WOULD YOU BUY IT?", W / 2, 1680, 60, C["ink"], C["gold"], seg(T, s(1), s(1) + 0.2), pop(T, s(1)))


def S2(ctx, t, T, d):   # 2011 Australia: logo removed -> 150 names -> share a coke with Matt, Sarah, Jess
    pill_text(ctx, "2011  •  AUSTRALIA", W / 2, 400, 66, C["cream"], C["maroon"], seg(T, s(2), s(2) + 0.2), pop(T, s(2)))
    if T < s(4):
        bottle(ctx, W / 2, 1050, 1.25 * pop(T, s(2) + 0.2), "LOGO" if T < s(3) + 2.3 else "")
        if T > s(3) + 1.8:
            k = seg(T, s(3) + 1.9, s(3) + 2.3)
            ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgba(ctx, C["maroonL"], k * (1 - seg(T, s(3) + 2.4, s(3) + 2.7)))
            ctx.move_to(W / 2 - 160, 1080); ctx.line_to(W / 2 - 160 + 320 * k, 1240 - 160 * k + 0); ctx.stroke()
            text(ctx, "NO LOGO", W / 2, 580, 120, C["gold"], k, pop(T, s(3) + 1.9), stroke=C["ink"], sw=10)
        return
    text(ctx, "150", W / 2, 600, 220, C["gold"], seg(T, s(4), s(4) + 0.2), pop(T, s(4)), stroke=C["ink"], sw=12)
    text(ctx, "POPULAR NAMES", W / 2, 770, 84, C["cream"], seg(T, s(4) + 0.3, s(4) + 0.5))
    if T > s(5):
        text(ctx, "SHARE A COKE WITH", W / 2, 920, 70, C["cream"], seg(T, s(5), s(5) + 0.2), font="Poppins", bold=True)
        nm_t = [s(5) + 0.6, s(5) + 1.3, s(5) + 2.1]
        for i, nm in enumerate(NAMES):
            bottle(ctx, 260 + i * 280, 1340, 0.75 * pop(T, nm_t[i]), nm, rot=(i - 1) * 0.08)


def S3(ctx, t, T, d):   # before launch, no ads, bottles appear in fridges -> people search names -> talk online
    if T < s(7):
        fridge(ctx, W / 2, 1060, 1.1 * pop(T, s(6)))
        for r in range(2):
            for i in range(3):
                bottle(ctx, W / 2 + (i - 1) * 190, 880 + r * 380, 0.5 * pop(T, s(6) + 2.2 + (r * 3 + i) * 0.12),
                       ["SAM", "AMY", "TOM", "MIA", "BEN", "ZOE"][r * 3 + i])
        text(ctx, "NO ADS", W / 2, 400, 130, C["gold"], seg(T, s(6) + 1.2, s(6) + 1.4), pop(T, s(6) + 1.2), stroke=C["ink"], sw=12)
        return
    bottle(ctx, W / 2 - 150, 1100, 0.9 * pop(T, s(7)), "SARAH", rot=-0.08)
    mk = eio(seg(T, s(7) + 0.4, s(7) + 2.0))
    magnifier(ctx, W / 2 - 350 + 300 * mk, 1300 - 250 * mk + math.sin(T * 4) * 10, 1.1 * pop(T, s(7) + 0.3))
    text(ctx, "FIND YOUR NAME", W / 2, 420, 110, C["cream"], seg(T, s(7) + 0.1, s(7) + 0.3), pop(T, s(7) + 0.1))
    if T > s(8):
        for i in range(3):
            bubble(ctx, 780, 780 + i * 220, 0.9 * pop(T, s(8) + i * 0.35), [C["tealL"], C["maroonL"], C["teal"]][i])
        pill_text(ctx, "EVERYONE TALKING", W / 2, 1650, 62, C["ink"], C["gold"], seg(T, s(8) + 0.4, s(8) + 0.6), pop(T, s(8) + 0.4))


def S4(ctx, t, T, d):   # no name? 300,000+ custom cans printed
    text(ctx, "NO NAME?", W / 2, 420, 140, C["gold"], seg(T, s(9), s(9) + 0.2), pop(T, s(9)), stroke=C["ink"], sw=12)
    names = ["NIMAL", "DILINI", "KASUN", "AMAYA", "RUWAN", "SAJITH"]
    for i, nm in enumerate(names):
        can(ctx, 250 + (i % 3) * 290, 830 + (i // 3) * 360, 1.15 * pop(T, s(9) + 1.4 + i * 0.12), nm)
    n = int(378000 * eio(seg(T, s(9) + 2.4, s(9) + 3.9)))
    if T > s(9) + 1.9:
        text(ctx, "{:,}+".format(300000 if n >= 300000 else n), W / 2, 1450, 150, C["cream"], seg(T, s(9) + 1.9, s(9) + 2.1), stroke=C["ink"], sw=10)
        text(ctx, "CUSTOM CANS", W / 2, 1600, 80, C["gold"], seg(T, s(9) + 2.2, s(9) + 2.4))


def bar_up(ctx, x, y, h, k, col):
    rrect(ctx, x - 70, y - h * k, 140, h * k, 14); rgba(ctx, col); ctx.fill()


def S5(ctx, t, T, d):   # results: young adults +7%, Facebook +870%, worldwide
    if T < s(12):
        text(ctx, "RESULT", W / 2, 400, 120, C["cream"], seg(T, s(10), s(10) + 0.2), pop(T, s(10)))
        k1 = eout(seg(T, s(10) + 2.0, s(10) + 3.2))
        bar_up(ctx, 320, 1350, 260, 1, (0.30, 0.36, 0.36))
        bar_up(ctx, 320, 1350, 260 * 0.07 * k1 + 0.01, 1, C["gold"])
        ctx.save(); ctx.rectangle(0, 0, W, 1350); ctx.clip()
        rrect(ctx, 250, 1350 - 260 - 60 * k1, 140, 60 * k1, 14); rgba(ctx, C["gold"]); ctx.fill(); ctx.restore()
        text(ctx, "+7%", 320, 980 - 60 * k1, 110, C["gold"], seg(T, s(10) + 2.0, s(10) + 2.2), stroke=C["ink"], sw=10)
        text(ctx, "YOUNG ADULTS", 320, 1430, 50, C["cream"], seg(T, s(10) + 0.8, s(10) + 1.0))
        if T > s(11):
            k2 = eout(seg(T, s(11) + 0.3, s(11) + 2.2))
            bar_up(ctx, 760, 1350, 60 + 560 * k2, 1, C["maroonL"])
            text(ctx, "+870%", 760, 1350 - 60 - 560 * k2 - 90, 110, C["gold"], seg(T, s(11) + 0.3, s(11) + 0.5), stroke=C["ink"], sw=10)
            text(ctx, "FACEBOOK", 760, 1430, 50, C["cream"], seg(T, s(11) + 0.1, s(11) + 0.3))
        return
    globe(ctx, W / 2, 1050, 1.5 * pop(T, s(12)), T)
    for i in range(6):
        ang = i * math.pi / 3 + T * 0.5
        bottle(ctx, W / 2 + math.cos(ang) * 400, 1050 + math.sin(ang) * 400, 0.32 * pop(T, s(12) + 0.3 + i * 0.1))
    text(ctx, "WORLDWIDE", W / 2, 420, 140, C["gold"], seg(T, s(12) + 0.6, s(12) + 0.8), pop(T, s(12) + 0.6), stroke=C["ink"], sw=12)


def S6(ctx, t, T, d):   # lesson: favourite word = own name -> use it: message, offer, screen
    if T < s(14):
        text(ctx, "FAVOURITE WORD?", W / 2, 520, 110, C["cream"], seg(T, s(13) + 1.8, s(13) + 2.0), pop(T, s(13) + 1.8))
        k = pop(T, s(13) + 3.2)
        glow(ctx, W / 2, 1000, 420, C["gold"], 0.35 * min(1, k))
        pill_text(ctx, "THEIR NAME", W / 2, 1000, 130, C["ink"], C["gold"], min(1, k * 2), k, padx=60)
        return
    text(ctx, "USE THEIR NAME", W / 2, 420, 110, C["gold"], seg(T, s(14), s(14) + 0.2), pop(T, s(14)), stroke=C["ink"], sw=10)
    pk = pop(T, s(15))
    phone(ctx, 270, 800, 0.75 * pk)
    text(ctx, "HI NIMAL!", 270, 760, 40 * min(1, pk), C["teal"])
    pill_text(ctx, "MESSAGE", 270, 1060, 50, C["cream"], C["teal"], seg(T, s(15), s(15) + 0.2), pk)
    price_tag(ctx, 790, 790, 0.7 * pop(T, s(15) + 0.8), "10%")
    pill_text(ctx, "OFFER", 790, 1060, 50, C["cream"], C["teal"], seg(T, s(15) + 0.8, s(15) + 1.0), pop(T, s(15) + 0.8))
    led_screen(ctx, W / 2, 1400, 0.85 * pop(T, s(15) + 1.6), "WELCOME, DILINI!")
    pill_text(ctx, "SCREEN", W / 2, 1640, 50, C["cream"], C["teal"], seg(T, s(15) + 1.6, s(15) + 1.8), pop(T, s(15) + 1.6))


def S7(ctx, t, T, d):   # would you buy it? comment -> next story -> follow
    if T < s(17):
        a = 1 - seg(T, s(17) - 0.3, s(17))
        k = pop(T, s(16)) * a
        ctx.save(); ctx.translate(W / 2, 950); ctx.scale(max(k, 1e-3), max(k, 1e-3))
        rrect(ctx, -380, -230, 760, 400, 60); rgba(ctx, C["cream"]); ctx.fill()
        ctx.move_to(-180, 160); ctx.line_to(-260, 290); ctx.line_to(-60, 160); ctx.close_path(); ctx.fill()
        ctx.restore()
        if k > 0.05:
            text(ctx, "WOULD YOU", W / 2, 860, 84 * k, C["maroon"])
            text(ctx, "BUY IT?", W / 2, 970, 84 * k, C["maroon"])
        pill_text(ctx, "COMMENT", W / 2, 470, 80, C["cream"], C["maroon"], seg(T, s(16) + 2.6, s(16) + 2.8) * a, pop(T, s(16) + 2.6))
        return
    if T < s(18):
        a = 1 - seg(T, s(18) - 0.3, s(18))
        text(ctx, "NEXT STORY", W / 2, 470, 90, C["gold"], seg(T, s(17), s(17) + 0.2) * a, pop(T, s(17)))
        ctx.save(); ctx.translate(W / 2, 950); k = pop(T, s(17) + 0.2) * a; ctx.scale(max(k, 1e-3), max(k, 1e-3))
        rrect(ctx, -420, -230, 840, 460, 50); rgba(ctx, C["ink"], 0.85); ctx.fill()
        ctx.restore()
        text(ctx, "A JUMP FROM SPACE", W / 2, 880, 90, C["cream"], seg(T, s(17) + 0.4, s(17) + 0.6) * a)
        text(ctx, "TO SELL A DRINK?", W / 2, 1020, 90, C["gold"], seg(T, s(17) + 0.9, s(17) + 1.1) * a, pop(T, s(17) + 0.9))
        return
    end_card(ctx, T - s(18), T)


def THUMB(ctx):
    bg(ctx, 3.0)
    glow(ctx, W / 2, 1100, 560, C["gold"], 0.30)
    pill_text(ctx, "BUSINESS KATHA  •  EP 04", W / 2, 330, 48, C["cream"], C["maroon"], padx=40)
    text(ctx, "YOUR NAME", W / 2, 480, 150, C["gold"], stroke=C["ink"], sw=12)
    text(ctx, "ON A BOTTLE?", W / 2, 635, 120, C["cream"], stroke=C["ink"], sw=10)
    bottle(ctx, 300, 1200, 0.8, "SARAH", rot=-0.14, a=0.9)
    bottle(ctx, 780, 1200, 0.8, "KASUN", rot=0.14, a=0.9)
    bottle(ctx, W / 2, 1160, 1.05, "YOU")
    pill_text(ctx, "SALES WENT UP", W / 2, 1600, 64, C["ink"], C["gold"], padx=44)


def _scenes():
    cuts = [0.0, s(2), s(6), s(9), s(10), s(13), s(16)]
    names = [("s1", S1), ("s2", S2), ("s3", S3), ("s4", S4), ("s5", S5), ("s6", S6), ("s7", S7)]
    end = s(18) + 4.4
    out = []
    for i, (n, f) in enumerate(names):
        a = cuts[i] - (0.15 if i else 0)
        b = (cuts[i + 1] - 0.15) if i + 1 < len(cuts) else max(end, VEND + 1.6)
        out.append((n, f, round(b - a, 3)))
    return out


SCENES = _scenes()

SFX = [(0.05, "whoosh", 1, .35), (0.25, "pop", 1, 900), (1.0, "ding", .8, 1568), (s(1), "pop", 1, 1100),
       (s(2) - 0.1, "whoosh", 1, .35), (s(3) + 1.9, "impact", .8, None), (s(4), "pop", 1, 800),
       (s(5) + 0.6, "pop", 1, 900), (s(5) + 1.3, "pop", 1, 1000), (s(5) + 2.1, "pop", 1, 1100),
       (s(6) - 0.1, "whoosh", 1, .35), (s(6) + 1.2, "pop", 1, 900), (s(7), "whoosh", .7, .45), (s(8), "pop", 1, 1000),
       (s(9) - 0.1, "whoosh", 1, .35), (s(9), "boing", .8, None), (s(9) + 2.4, "tick", .6, None), (s(9) + 3.9, "ding", .8, 1320),
       (s(10) - 0.1, "whoosh", 1, .35), (s(10) + 2.0, "pop", 1, 1000), (s(11) + 0.3, "pop", 1, 1100), (s(11) + 2.2, "impact", .9, None),
       (s(12), "whoosh", .8, .45), (s(12) + 0.6, "ding", .8, 1568),
       (s(13) - 0.1, "whoosh", 1, .35), (s(13) + 3.2, "impact", .8, None), (s(13) + 3.25, "ding", .8, 1320),
       (s(14), "whoosh", .7, .4), (s(15), "pop", 1, 900), (s(15) + 0.8, "pop", 1, 1000), (s(15) + 1.6, "pop", 1, 1100),
       (s(16) - 0.1, "whoosh", 1, .35), (s(16) + 2.6, "pop", 1, 900),
       (s(17), "whoosh", .8, .4), (s(18), "whoosh", 1, .4), (s(18) + 0.6, "ding", .7, 1760)]
