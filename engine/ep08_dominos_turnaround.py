"""EP08: Domino's "Pizza Turnaround" - the company that said its own pizza was bad.
Sources: Columbia Business School "Domino's wins eating a little humble pie" (about two years of taste tests,
50-year-old recipe changed, campaign launched December 2009 with real criticism such as the crust being like
cardboard; Q1 2010 same-store sales +14.3%); D&AD Pencil 2011 "Pizza Turnaround" (largest quarterly same-store
sales increase in fast-food history); Stansberry Research (Domino's ranked last on taste, tied with Chuck E. Cheese);
Success.com (then-boss Patrick Doyle admitted it on camera).
Timing: L[i] = start (s) of sentence i in the voice, VEND = end of speech. Scene code uses the global time T.
"""
import math
from tlm import *

TITLE = "තමන්ගේම pizza එක නරකයි කියපු company එක – Domino's Pizza Turnaround"

# 0 hook | 1 Domino's | 2 2009 customers said | 3 crust like cardboard | 4 last in taste ranking | 5 normally companies
# 6 new and improved ad | 7 Domino's did the opposite | 8 2 years taste tests | 9 changed 50-year recipe
# 10 showed bad comments in ads | 11 boss on camera | 12 yes, we'll fix it | 13 result? | 14 2010 Q1 sales
# 15 +14.3% | 16 fast food record | 17 lesson | 18 don't hide | 19 admit fix tell | 20 fast reply = trust
# 21 would you? | 22 comment | 23 next story | 24 follow
L = [0.0, 4.78, 6.03, 9.69, 11.28, 13.98, 15.92, 19.11, 20.30, 23.16, 25.20, 28.59, 31.68, 33.54, 34.37, 36.97,
     39.71, 43.03, 44.42, 46.54, 49.73, 53.31, 54.90, 55.96, 59.36]
VEND = 59.93


def s(i): return L[i]


BOX = (0.80, 0.62, 0.40)


# ---------- props ----------
def pizza(ctx, x, y, sc, a=1.0, bad=0.0, bite=False):
    """Pizza. bad 0..1 fades it toward a grey cardboard look."""
    if sc <= 0 or a <= 0: return
    def mix(c1, c2): return tuple(c1[i] * (1 - bad) + c2[i] * bad for i in range(3))
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.push_group()
    ctx.arc(0, 0, 150, 0, 6.283); rgba(ctx, mix((0.86, 0.62, 0.30), BOX)); ctx.fill()
    ctx.arc(0, 0, 122, 0, 6.283); rgba(ctx, mix((0.98, 0.83, 0.40), (0.72, 0.56, 0.38))); ctx.fill()
    for px, py in ((-50, -40), (40, -60), (10, 30), (-60, 50), (70, 40)):
        ctx.arc(px, py, 20, 0, 6.283); rgba(ctx, mix(C["maroonL"], (0.55, 0.42, 0.30))); ctx.fill()
    if bad > 0.3:   # cardboard corrugation lines
        ctx.set_line_width(5); rgba(ctx, (0.55, 0.40, 0.25), (bad - 0.3) / 0.7)
        for i in range(-4, 5):
            ctx.move_to(-120, i * 26); ctx.line_to(120, i * 26)
        ctx.stroke()
    if bite:
        ctx.set_operator(cairo.OPERATOR_CLEAR)
        for bx, by in ((130, -60), (150, -10), (125, 35)):
            ctx.arc(bx, by, 32, 0, 6.283); ctx.fill()
        ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()


def tv(ctx, x, y, sc, a=1.0, screen=None):
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgba(ctx, C["grey"], a)
    ctx.move_to(-60, -230); ctx.line_to(0, -175); ctx.line_to(60, -230); ctx.stroke()
    rrect(ctx, -330, -180, 660, 420, 36); rgba(ctx, C["ink"], a); ctx.fill()
    rrect(ctx, -300, -150, 600, 360, 20); rgba(ctx, screen or (0.18, 0.22, 0.24), a); ctx.fill()
    rrect(ctx, -120, 240, 240, 26, 10); rgba(ctx, C["ink"], a); ctx.fill()
    ctx.restore()


def xmark(ctx, x, y, sc, k, col=None):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc); ctx.set_line_width(40); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    rgba(ctx, col or C["maroonL"])
    k1, k2 = seg(k, 0, 0.5), seg(k, 0.5, 1)
    ctx.move_to(-110, -110); ctx.line_to(-110 + 220 * k1, -110 + 220 * k1); ctx.stroke()
    if k2 > 0:
        ctx.move_to(110, -110); ctx.line_to(110 - 220 * k2, -110 + 220 * k2); ctx.stroke()
    ctx.restore()


def check(ctx, x, y, sc, k):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.arc(0, 0, 90, 0, 6.283); rgba(ctx, C["tealL"]); ctx.fill()
    ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    rgba(ctx, C["cream"])
    p = [(-42, 2), (-10, 34), (46, -30)]
    ctx.move_to(*p[0])
    if k < 0.5:
        f = k / 0.5; ctx.line_to(p[0][0] + (p[1][0] - p[0][0]) * f, p[0][1] + (p[1][1] - p[0][1]) * f)
    else:
        f = (k - 0.5) / 0.5; ctx.line_to(*p[1]); ctx.line_to(p[1][0] + (p[2][0] - p[1][0]) * f, p[1][1] + (p[2][1] - p[1][1]) * f)
    ctx.stroke()
    ctx.restore()


def sticker(ctx, x, y, sc, a=1.0, rot=-0.2):
    """Starburst 'new and improved' sticker."""
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    n = 14
    for i in range(2 * n + 1):
        r = 190 if i % 2 == 0 else 150
        ang = math.pi * i / n
        (ctx.move_to if i == 0 else ctx.line_to)(r * math.cos(ang), r * math.sin(ang))
    ctx.close_path(); rgba(ctx, C["gold"], a); ctx.fill()
    ctx.restore()
    text(ctx, "NEW &", x, y - 40 * sc, 64 * sc, C["ink"], a)
    text(ctx, "IMPROVED", x, y + 40 * sc, 64 * sc, C["ink"], a)


def comment(ctx, x, y, sc, w, a=1.0, col=None):
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -w / 2, -45, w, 90, 30); rgba(ctx, col or C["cream"], a); ctx.fill()
    ctx.move_to(-w / 2 + 30, 40); ctx.line_to(-w / 2 + 10, 80); ctx.line_to(-w / 2 + 70, 40); ctx.close_path(); ctx.fill()
    ctx.arc(-w / 2 + 50, 0, 22, 0, 6.283); rgba(ctx, C["maroonL"], a); ctx.fill()
    for i in range(2):
        rrect(ctx, -w / 2 + 90, -22 + i * 30, (w - 130) * (1 - 0.3 * i), 16, 8); rgba(ctx, C["grey"], a); ctx.fill()
    ctx.restore()


def recipe(ctx, x, y, sc, a=1.0, old=True):
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -150, -200, 300, 400, 14); rgba(ctx, (0.86, 0.80, 0.62) if old else C["cream"], a); ctx.fill()
    for i in range(6):
        rrect(ctx, -110, -140 + i * 50, 220 - (i % 3) * 40, 18, 8); rgba(ctx, (0.55, 0.45, 0.30) if old else C["tealL"], a)
        ctx.fill()
    ctx.restore()


def camera(ctx, x, y, sc, a=1.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -110, -70, 220, 140, 20); rgba(ctx, C["ink"], a); ctx.fill()
    ctx.move_to(110, -30); ctx.line_to(180, -60); ctx.line_to(180, 60); ctx.line_to(110, 30); ctx.close_path(); ctx.fill()
    ctx.arc(-40, -100, 40, 0, 6.283); ctx.arc(50, -100, 40, 0, 6.283); ctx.fill()
    ctx.arc(70, -45, 12, 0, 6.283); rgba(ctx, C["maroonL"], a); ctx.fill()
    ctx.restore()


def ranking(ctx, x, y, sc, T, k0):
    vals = [0.95, 0.8, 0.65, 0.3]
    for i, v in enumerate(vals):
        k = eout(seg(T, k0 + i * 0.15, k0 + 0.6 + i * 0.15))
        yy = y + i * 120 * sc
        col = C["maroonL"] if i == 3 else C["tealL"]
        rrect(ctx, x - 300 * sc, yy - 40 * sc, 600 * sc * v * k, 80 * sc, 20 * sc); rgba(ctx, col); ctx.fill()
        if k > 0:
            text(ctx, str(i + 1), x - 360 * sc, yy, 60 * sc, C["cream"], k)


def chart(ctx, x, y, sc, k):
    if k <= 0: return
    pts = [(-300, 120), (-150, 80), (0, 0), (150, -140), (300, -260)]
    n = k * (len(pts) - 1)
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    rgba(ctx, C["gold"]); ctx.move_to(*pts[0])
    for i in range(1, len(pts)):
        if i <= n: ctx.line_to(*pts[i])
        else:
            f = n - (i - 1)
            if f > 0: ctx.line_to(pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * f, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * f)
            break
    ctx.stroke()
    ctx.restore()


def chat_phone(ctx, x, y, sc, T, k0):
    if sc <= 0: return
    phone(ctx, x, y, sc)
    k1, k2 = pop(T, k0 + 0.4), pop(T, k0 + 1.4)
    if k1 > 0:
        rrect(ctx, x - 85 * sc, y - 130 * sc, 130 * sc * k1, 60 * sc, 18 * sc); rgba(ctx, C["grey"]); ctx.fill()
    if k2 > 0:
        rrect(ctx, x - 45 * sc, y - 40 * sc, 130 * sc * k2, 60 * sc, 18 * sc); rgba(ctx, C["tealL"]); ctx.fill()
        rrect(ctx, x - 5 * sc, y + 40 * sc, 90 * sc * k2, 60 * sc, 18 * sc); ctx.fill()


def bubble(ctx, x, y, w, h, k, col=None):
    if k <= 0: return
    col = col or C["cream"]
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    rrect(ctx, -w / 2, -h / 2, w, h, 60); rgba(ctx, col); ctx.fill()
    ctx.move_to(-w * 0.22, h / 2 - 10); ctx.line_to(-w * 0.32, h / 2 + 120); ctx.line_to(-w * 0.05, h / 2 - 10)
    ctx.close_path(); ctx.fill()
    ctx.restore()


def cereal(ctx, x, y, sc, a=1.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -140, -200, 280, 400, 16); rgba(ctx, C["maroonL"], a); ctx.fill()
    rrect(ctx, -110, -160, 220, 90, 14); rgba(ctx, C["gold"], a); ctx.fill()
    ctx.arc(0, 60, 80, 0, 6.283); rgba(ctx, C["cream"], a); ctx.fill()
    for px, py in ((-30, 40), (25, 50), (0, 90), (35, 95), (-35, 85)):
        ctx.arc(px, py, 14, 0, 6.283); rgba(ctx, C["gold"], a); ctx.fill()
    ctx.restore()


# ---------- scenes (T = global time) ----------
def S1(ctx, t, T, d):   # a company that said on TV its own product is bad? Domino's
    k = pop(T, 0.2)
    tv(ctx, W / 2, 1000, 1.25 * k)
    if k > 0.6:
        pizza(ctx, W / 2, 1010, 0.95, bad=seg(T, 1.8, 2.6))
        xmark(ctx, W / 2, 1010, 0.9, seg(T, 2.4, 2.8))
    text(ctx, "OUR PRODUCT", W / 2, 470, 120, C["cream"], seg(T, 0.3, 0.5), pop(T, 0.3), stroke=C["ink"], sw=10)
    text(ctx, "IS BAD?", W / 2, 610, 150, C["gold"], seg(T, 1.8, 2.0), pop(T, 1.8), stroke=C["ink"], sw=12)
    if T > s(1):
        pill_text(ctx, "DOMINO'S", W / 2, 1500, 96, C["cream"], C["maroon"], seg(T, s(1), s(1) + 0.15), pop(T, s(1)), padx=50)


def S2(ctx, t, T, d):   # 2009: customers said the crust was like cardboard; last in taste ranking
    if T < s(4):
        text(ctx, "2009", W / 2, 470, 170, C["gold"], seg(T, s(2), s(2) + 0.2), pop(T, s(2)), stroke=C["ink"], sw=12)
        pizza(ctx, W / 2, 1000, 1.6 * pop(T, s(2) + 0.6), bad=eio(seg(T, s(3), s(3) + 1.0)))
        for i, (dx, dy) in enumerate(((-260, 1380), (230, 1450))):
            comment(ctx, W / 2 + dx, dy, 1.0 * pop(T, s(2) + 1.8 + i * 0.5), 380)
        if T > s(3):
            pill_text(ctx, "LIKE CARDBOARD", W / 2, 680, 84, C["cream"], C["maroon"], seg(T, s(3) + 0.6, s(3) + 0.8),
                      pop(T, s(3) + 0.6))
        return
    text(ctx, "TASTE RANKING", W / 2, 470, 110, C["cream"], seg(T, s(4), s(4) + 0.2), pop(T, s(4)), stroke=C["ink"], sw=8)
    ranking(ctx, W / 2 + 40, 760, 1.0, T, s(4) + 0.2)
    if T > s(4) + 1.6:
        glow(ctx, W / 2, 1350, 380, C["maroonL"], 0.3 * seg(T, s(4) + 1.6, s(4) + 1.9))
        text(ctx, "LAST", W / 2, 1350, 220, C["maroonL"], seg(T, s(4) + 1.6, s(4) + 1.75), pop(T, s(4) + 1.6),
             stroke=C["ink"], sw=14)


def S3(ctx, t, T, d):   # normally: a pretty "new and improved" ad. Domino's did the opposite
    text(ctx, "NORMALLY", W / 2, 440, 120, C["cream"], seg(T, s(5) + 0.3, s(5) + 0.5), pop(T, s(5) + 0.3), stroke=C["ink"], sw=8)
    tv(ctx, W / 2, 1000, 1.15 * pop(T, s(5) + 0.8), screen=(0.30, 0.55, 0.60))
    if T > s(6):
        sticker(ctx, W / 2, 990, 1.05 * pop(T, s(6) + 0.6), rot=-0.15 + 0.03 * math.sin(T * 3))
        for i in range(4):
            ang = T * 1.5 + i * 1.57
            glow(ctx, W / 2 + 240 * math.cos(ang), 990 + 140 * math.sin(ang), 60, C["cream"], 0.5 * seg(T, s(6) + 0.8, s(6) + 1.2))
    if T > s(7):
        xmark(ctx, W / 2, 990, 1.3, seg(T, s(7) + 0.2, s(7) + 0.6))
        text(ctx, "THE OPPOSITE", W / 2, 1500, 120, C["gold"], seg(T, s(7) + 0.5, s(7) + 0.7), pop(T, s(7) + 0.5),
             stroke=C["ink"], sw=10)


def S4(ctx, t, T, d):   # 2 years of taste tests, 50-year-old recipe changed, bad comments in ads, boss on camera: we'll fix it
    if T < s(10):
        if T < s(9):
            text(ctx, "2 YEARS", W / 2, 470, 160, C["gold"], seg(T, s(8), s(8) + 0.2), pop(T, s(8)), stroke=C["ink"], sw=12)
            for i in range(3):
                person(ctx, 300 + i * 240, 1150, 2.0 * pop(T, s(8) + 0.6 + i * 0.2), [C["maroonL"], C["tealL"], C["gold"]][i], T)
                pizza(ctx, 300 + i * 240, 880 - 10 * math.sin(T * 4 + i), 0.45 * pop(T, s(8) + 1.0 + i * 0.2))
            pill_text(ctx, "TASTE TESTS", W / 2, 1450, 84, C["cream"], C["maroon"], seg(T, s(8) + 1.2, s(8) + 1.4),
                      pop(T, s(8) + 1.2))
            return
        text(ctx, "50-YEAR RECIPE", W / 2, 470, 120, C["cream"], seg(T, s(9), s(9) + 0.2), pop(T, s(9)), stroke=C["ink"], sw=10)
        sw_ = seg(T, s(9) + 1.0, s(9) + 1.5)
        recipe(ctx, W / 2 - 600 * eio(sw_), 1000, 1.4 * pop(T, s(9) + 0.2), a=1 - sw_)
        recipe(ctx, W / 2 + 600 * (1 - eio(sw_)), 1000, 1.4, a=sw_, old=False)
        if sw_ > 0.9:
            pill_text(ctx, "CHANGED", W / 2, 1420, 90, C["ink"], C["gold"], seg(T, s(9) + 1.5, s(9) + 1.7), pop(T, s(9) + 1.5))
        return
    if T < s(11):
        tv(ctx, W / 2, 1000, 1.25 * pop(T, s(10)))
        for i in range(3):
            comment(ctx, W / 2 - 20 + (i % 2) * 40, 900 + i * 110, 0.95 * pop(T, s(10) + 0.8 + i * 0.4), 480)
        text(ctx, "BAD COMMENTS", W / 2, 470, 120, C["gold"], seg(T, s(10) + 1.6, s(10) + 1.8), pop(T, s(10) + 1.6),
             stroke=C["ink"], sw=10)
        text(ctx, "IN THE ADS", W / 2, 1450, 90, C["cream"], seg(T, s(10) + 0.2, s(10) + 0.4))
        return
    camera(ctx, 300, 1000, 1.3 * pop(T, s(11)))
    person(ctx, 760, 1150, 3.0 * pop(T, s(11) + 0.3), C["teal"], T)
    text(ctx, "THE BOSS", W / 2, 470, 120, C["cream"], seg(T, s(11), s(11) + 0.2), pop(T, s(11)), stroke=C["ink"], sw=8)
    if T > s(12):
        bubble(ctx, 720, 640, 520, 190, pop(T, s(12)))
        text(ctx, "WE'LL FIX IT", 720, 640, 78 * pop(T, s(12)), C["maroon"])
        check(ctx, W / 2, 1480, 1.0 * pop(T, s(12) + 0.6), seg(T, s(12) + 0.8, s(12) + 1.3))


def S5(ctx, t, T, d):   # result: 2010 Q1 sales +14.3%, biggest quarterly rise in fast-food history
    text(ctx, "RESULT?", W / 2, 440, 130, C["cream"], seg(T, s(13), s(13) + 0.2), pop(T, s(13)), stroke=C["ink"], sw=8)
    pill_text(ctx, "2010 • Q1 SALES", W / 2, 620, 76, C["cream"], C["maroon"], seg(T, s(14), s(14) + 0.2), pop(T, s(14)))
    chart(ctx, W / 2, 1050, 1.0, eout(seg(T, s(14) + 0.5, s(15) + 0.2)))
    if T > s(15):
        glow(ctx, W / 2, 1350, 440, C["gold"], 0.32 * seg(T, s(15), s(15) + 0.3))
        text(ctx, "+14.3%", W / 2, 1340, 230, C["gold"], seg(T, s(15), s(15) + 0.15), pop(T, s(15)), stroke=C["ink"], sw=14)
    if T > s(16):
        medal(ctx, W / 2, 900, 0.7 * pop(T, s(16) + 0.4))
        pill_text(ctx, "FAST FOOD RECORD", W / 2, 1580, 76, C["ink"], C["gold"], seg(T, s(16) + 1.0, s(16) + 1.2),
                  pop(T, s(16) + 1.0))


def S6(ctx, t, T, d):   # lesson: don't hide mistakes; admit, fix, tell; fast replies build trust
    text(ctx, "LESSON", W / 2, 400, 110, C["gold"], seg(T, s(17), s(17) + 0.2), pop(T, s(17)), stroke=C["ink"], sw=8)
    if T < s(19):
        lock(ctx, W / 2, 1000, 2.0 * pop(T, s(18)), seg(T, s(18) + 0.5, s(18) + 1.0))
        text(ctx, "DON'T HIDE", W / 2, 1400, 130, C["cream"], seg(T, s(18) + 0.4, s(18) + 0.6), pop(T, s(18) + 0.4),
             stroke=C["ink"], sw=10)
        return
    if T < s(20):
        for i, (w, a0) in enumerate((("ADMIT", 0.0), ("FIX", 1.0), ("TELL", 1.9))):
            pill_text(ctx, w, W / 2, 800 + i * 230, 100, C["ink"] if i == 1 else C["cream"],
                      C["gold"] if i == 1 else (C["maroon"] if i == 0 else C["teal"]),
                      seg(T, s(19) + a0, s(19) + a0 + 0.15), pop(T, s(19) + a0), padx=60)
        return
    chat_phone(ctx, W / 2, 1000, 1.2 * pop(T, s(20)), T, s(20))
    pill_text(ctx, "FAST REPLY", W / 2, 640, 84, C["cream"], C["maroon"], seg(T, s(20) + 1.0, s(20) + 1.2), pop(T, s(20) + 1.0))
    if T > s(20) + 2.6:
        glow(ctx, W / 2, 1460, 360, C["gold"], 0.3 * seg(T, s(20) + 2.6, s(20) + 2.9))
        text(ctx, "= TRUST", W / 2, 1460, 150, C["gold"], seg(T, s(20) + 2.6, s(20) + 2.75), pop(T, s(20) + 2.6),
             stroke=C["ink"], sw=12)


def S7(ctx, t, T, d):   # would you run an ad like this? comment -> next story -> follow
    if T < s(23):
        a = 1 - seg(T, s(23) - 0.3, s(23))
        k = pop(T, s(21)) * a
        bubble(ctx, W / 2, 950, 820, 400, k)
        if k > 0.05:
            text(ctx, "WOULD YOU RUN", W / 2, 880, 84 * k, C["maroon"])
            text(ctx, "THIS AD?", W / 2, 1000, 100 * k, C["maroon"])
        pill_text(ctx, "COMMENT", W / 2, 470, 80, C["cream"], C["maroon"], seg(T, s(22), s(22) + 0.2) * a, pop(T, s(22)))
        return
    if T < s(24):
        a = 1 - seg(T, s(24) - 0.3, s(24))
        text(ctx, "NEXT STORY", W / 2, 470, 90, C["gold"], seg(T, s(23), s(23) + 0.2) * a, pop(T, s(23)))
        cereal(ctx, W / 2, 980, 1.2 * pop(T, s(23) + 0.4) * a)
        text(ctx, "CEREAL BOXES", W / 2, 1330, 96, C["cream"], seg(T, s(23) + 1.0, s(23) + 1.2) * a, pop(T, s(23) + 1.0),
             stroke=C["ink"], sw=8)
        text(ctx, "SAVED A COMPANY", W / 2, 1460, 84, C["gold"], seg(T, s(23) + 2.2, s(23) + 2.4) * a, pop(T, s(23) + 2.2),
             stroke=C["ink"], sw=8)
        return
    end_card(ctx, T - s(24), T)


def THUMB(ctx):
    bg(ctx, 3.0)
    glow(ctx, W / 2, 1080, 560, C["maroonL"], 0.25)
    pill_text(ctx, "BUSINESS KATHA  •  EP 08", W / 2, 330, 48, C["cream"], C["maroon"], padx=40)
    text(ctx, "\"OUR PIZZA", W / 2, 500, 140, C["cream"], stroke=C["ink"], sw=10)
    text(ctx, "WAS BAD\"", W / 2, 650, 150, C["gold"], stroke=C["ink"], sw=12)
    tv(ctx, W / 2, 1110, 1.2)
    pizza(ctx, W / 2, 1120, 0.95, bad=0.7)
    xmark(ctx, W / 2, 1120, 0.85, 1.0)
    text(ctx, "SALES +14.3%", W / 2, 1480, 84, C["gold"], stroke=C["ink"], sw=8)
    pill_text(ctx, "DOMINO'S TURNAROUND", W / 2, 1600, 60, C["ink"], C["gold"], padx=40)


def _scenes():
    cuts = [0.0, s(2), s(5), s(8), s(13), s(17), s(21)]
    names = [("s1", S1), ("s2", S2), ("s3", S3), ("s4", S4), ("s5", S5), ("s6", S6), ("s7", S7)]
    end = s(24) + 4.0
    out = []
    for i, (n, f) in enumerate(names):
        a = cuts[i] - (0.15 if i else 0)
        b = (cuts[i + 1] - 0.15) if i + 1 < len(cuts) else max(end, VEND + 1.6)
        out.append((n, f, round(b - a, 3)))
    return out


SCENES = _scenes()

SFX = [(0.05, "whoosh", 1, .35), (0.2, "pop", 1, 900), (1.8, "boing", .8, None), (2.4, "thump", .9, None),
       (s(1), "impact", .9, None), (s(1) + 0.05, "ding", .8, 1320),
       (s(2) - 0.1, "whoosh", 1, .35), (s(2), "pop", 1, 900), (s(2) + 1.8, "pop", .8, 1000), (s(2) + 2.3, "pop", .8, 1100),
       (s(3) + 0.6, "thump", .9, None), (s(4), "whoosh", .8, .4), (s(4) + 1.6, "impact", 1, None),
       (s(5) - 0.1, "whoosh", 1, .35), (s(6) + 0.6, "pop", 1, 1100), (s(6) + 0.8, "ding", .6, 1760),
       (s(7) + 0.2, "thump", 1, None), (s(7) + 0.5, "boing", .7, None),
       (s(8) - 0.1, "whoosh", 1, .35), (s(8), "pop", 1, 900), (s(8) + 1.2, "pop", 1, 1000),
       (s(9), "whoosh", .8, .4), (s(9) + 1.0, "whoosh", .7, .5), (s(9) + 1.5, "ding", .8, 1320),
       (s(10), "whoosh", .8, .4), (s(10) + 0.8, "pop", .8, 900), (s(10) + 1.2, "pop", .8, 1000), (s(10) + 1.6, "pop", .8, 1100),
       (s(11), "whoosh", .8, .4), (s(11) + 0.3, "pop", 1, 900), (s(12), "pop", 1, 1100), (s(12) + 0.8, "ding", .8, 1320),
       (s(13) - 0.1, "whoosh", 1, .35), (s(13), "boing", .7, None), (s(14), "pop", 1, 1000), (s(14) + 0.5, "whoosh", .6, .6),
       (s(15), "impact", 1, None), (s(15) + 0.05, "ding", .9, 1568), (s(16) + 0.4, "ding", .8, 1320),
       (s(17) - 0.1, "whoosh", 1, .35), (s(18), "pop", 1, 900), (s(19), "pop", 1, 900), (s(19) + 1.0, "pop", 1, 1000),
       (s(19) + 1.9, "pop", 1, 1100), (s(20), "whoosh", .7, .4), (s(20) + 1.4, "pop", .8, 1200),
       (s(20) + 2.6, "impact", .8, None),
       (s(21) - 0.1, "whoosh", 1, .35), (s(22), "pop", 1, 900),
       (s(23), "whoosh", .8, .4), (s(23) + 2.2, "ding", .7, 1320), (s(24), "whoosh", 1, .4), (s(24) + 0.6, "ding", .7, 1760)]
