"""EP06: The IKEA effect (Norton, Mochon & Ariely, "The IKEA Effect: When Labor Leads to Love",
Journal of Consumer Psychology 22(3), published online 2011).
Sources: the paper (Harvard DASH copy): storage box builders paid a 63% premium; origami builders bid nearly five
times more than non-builders, about as much as for experts' origami; the effect dissipated when people failed to
complete or destroyed their creations. Wikipedia "IKEA effect". TED Ideas article.
Timing: L[i] = start (s) of sentence i in the voice, VEND = end of speech. Scene code uses the global time T.
"""
import math
from tlm import *

TITLE = "තමන් හදපු දේට අපි වැඩියෙන් ගෙවන්නේ ඇයි? – IKEA effect"

# 0 hook pay more? | 1 research: yes | 2 3 researchers | 3 build IKEA box | 4 ready-made box | 5 result?
# 6 63% more | 7 origami | 8 5x | 9 like expert | 10 one condition | 11 not finished -> love gone | 12 IKEA effect
# 13 lesson | 14 let customers do a part | 15 option, poll vote | 16 easy to finish | 17 something you built? | 18 comment
# 19 next story | 20 follow
L = [0.0, 5.92, 8.00, 11.05, 14.70, 17.13, 18.07, 23.69, 25.20, 30.59, 32.84, 34.95, 38.34, 41.40, 42.48, 45.14,
     49.13, 51.75, 54.61, 55.68, 60.75]
VEND = 61.23
P63 = 19.8          # "හැටතුනයි percent"
FIVEX = 28.25       # "පස් ගුණයක්"
EFFECT = 39.6       # "IKEA effect"
VOTE = 46.51        # "social media එකේ poll එකකට vote"


def s(i): return L[i]


# ---------- props ----------
def box(ctx, x, y, sc, a=1.0, done=1.0, col=None):
    """Plain storage box. done < 1 draws it partly assembled (missing side and top)."""
    if sc <= 0 or a <= 0: return
    col = col or (0.16, 0.17, 0.18)
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.push_group()
    # back + bottom always
    rrect(ctx, -200, -120, 400, 260, 14); rgba(ctx, tuple(c * 0.7 for c in col)); ctx.fill()
    if done > 0.33:   # left + right sides
        rrect(ctx, -230, -150, 60, 300, 12); rgba(ctx, col); ctx.fill()
    if done > 0.66:
        rrect(ctx, 170, -150, 60, 300, 12); rgba(ctx, col); ctx.fill()
    if done >= 1.0:   # front with handle
        rrect(ctx, -230, -150, 460, 300, 16); rgba(ctx, col); ctx.fill()
        rrect(ctx, -60, -100, 120, 36, 18); rgba(ctx, C["ink"]); ctx.fill()
        ctx.set_line_width(4); rgba(ctx, (1, 1, 1), 0.12); rrect(ctx, -210, -130, 420, 260, 10); ctx.stroke()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()


def board(ctx, x, y, sc, rot, a=1.0):
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    rrect(ctx, -150, -28, 300, 56, 10); rgba(ctx, (0.16, 0.17, 0.18), a); ctx.fill()
    for hx in (-110, 110):
        ctx.arc(hx, 0, 8, 0, 6.283); rgba(ctx, C["grey"], a); ctx.fill()
    ctx.restore()


def wrench(ctx, x, y, sc, rot=0.0, a=1.0):
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    rrect(ctx, -16, -10, 32, 200, 14); rgba(ctx, C["grey"], a); ctx.fill()
    ctx.arc(0, -30, 48, 0, 6.283); ctx.fill()
    rrect(ctx, -18, -95, 36, 70, 6); rgba(ctx, C["bg2"], a); ctx.fill()
    ctx.restore()


def crane(ctx, x, y, sc, fold=1.0, a=1.0, col=None):
    """Origami bird. fold 0 = flat square sheet, 1 = folded bird."""
    if sc <= 0 or a <= 0: return
    col = col or C["gold"]
    dark = tuple(c * 0.78 for c in col)
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.push_group()
    if fold < 0.5:
        k = 1 - fold * 2
        ctx.save(); ctx.rotate(math.pi / 4 * (1 - k)); ctx.scale(0.5 + 0.5 * k, 0.5 + 0.5 * k)
        ctx.rectangle(-140, -140, 280, 280); rgba(ctx, col); ctx.fill()
        ctx.move_to(-140, -140); ctx.line_to(140, 140); ctx.set_line_width(4); rgba(ctx, dark); ctx.stroke()
        ctx.restore()
    else:
        k = (fold - 0.5) * 2
        def tri(pts, c):
            ctx.move_to(*pts[0])
            for p in pts[1:]: ctx.line_to(*p)
            ctx.close_path(); rgba(ctx, c); ctx.fill()
        tri([(-40, 40), (40, 40), (0, -20)], dark)                                   # body
        tri([(-40, 40), (0, -20), (-60 - 120 * k, -150 * k - 20)], col)                # left wing
        tri([(40, 40), (0, -20), (60 + 120 * k, -150 * k - 20)], dark)                # right wing
        tri([(-40, 40), (-30, 20), (-170 * k - 30, -60 * k + 20)], col)               # neck
        tri([(-170 * k - 30, -60 * k + 20), (-150 * k - 30, -60 * k + 20), (-185 * k - 30, -40 * k + 30)], dark)  # head
        tri([(40, 40), (30, 20), (170 * k + 30, -90 * k + 20)], col)                  # tail
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()


def heart(ctx, x, y, sc, a=1.0, crack=0.0):
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    for side in (-1, 1):
        ctx.save(); ctx.translate(side * 30 * crack, 10 * crack); ctx.rotate(side * 0.25 * crack)
        ctx.move_to(0, 60); ctx.curve_to(-140, -30, -70, -140, 0, -70); ctx.curve_to(70, -140, 140, -30, 0, 60)
        ctx.close_path()
        ctx.save(); ctx.clip()
        if side < 0: ctx.rectangle(-200, -200, 200 + (8 if crack == 0 else 0), 400)
        else: ctx.rectangle(0, -200, 200, 400)
        rgba(ctx, C["maroonL"], a); ctx.fill()
        ctx.restore(); ctx.new_path()
        ctx.restore()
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


def poll_phone(ctx, x, y, sc, T, k):
    if sc <= 0: return
    phone(ctx, x, y, sc)
    vals = [0.35 + 0.4 * k, 0.6 + 0.25 * k, 0.25 + 0.2 * k]
    for i, v in enumerate(vals):
        yy = y + (-110 + i * 110) * sc
        rrect(ctx, x - 80 * sc, yy - 26 * sc, 160 * sc, 52 * sc, 12 * sc); rgba(ctx, (0.85, 0.86, 0.84)); ctx.fill()
        rrect(ctx, x - 80 * sc, yy - 26 * sc, 160 * sc * v, 52 * sc, 12 * sc)
        rgba(ctx, C["maroonL"] if i == 1 else C["tealL"]); ctx.fill()


def puzzle_hand(ctx, x, y, sc, a=1.0):
    """A small puzzle piece (the customer's part)."""
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -70, -70, 140, 140, 16); rgba(ctx, C["gold"], a); ctx.fill()
    ctx.arc(0, -70, 30, 0, 6.283); ctx.fill()
    ctx.arc(70, 0, 30, 0, 6.283); ctx.fill()
    ctx.restore()


def people3(ctx, x, y, sc, T, k):
    cols = [C["maroonL"], C["tealL"], C["gold"]]
    for i in range(3):
        kk = pop(T, k + i * 0.12)
        if kk > 0:
            person(ctx, x + (i - 1) * 170 * sc, y, 1.6 * sc * kk, cols[i], T)


# ---------- scenes (T = global time) ----------
def S1(ctx, t, T, d):   # pay more for something you built yourself? research: yes
    k1, k2 = pop(T, 0.3), pop(T, 2.0)
    box(ctx, 300, 1000, 0.85 * k1, col=(0.20, 0.42, 0.40))
    wrench(ctx, 300, 790, 0.6 * k1, rot=0.5 + 0.2 * math.sin(T * 5))
    box(ctx, 790, 1000, 0.85 * k2)
    text(ctx, "YOU BUILT IT", 300, 1240, 66, C["cream"], seg(T, 0.3, 0.5), pop(T, 0.3))
    text(ctx, "SHOP", 790, 1240, 66, C["cream"], seg(T, 2.0, 2.2), pop(T, 2.0))
    text(ctx, "PAY MORE?", W / 2, 480, 150, C["gold"], seg(T, 3.6, 3.8), pop(T, 3.6), stroke=C["ink"], sw=12)
    if T > s(1):
        pill_text(ctx, "RESEARCH", W / 2, 1450, 66, C["cream"], C["maroon"], seg(T, s(1), s(1) + 0.2), pop(T, s(1)))
        text(ctx, "YES!", W / 2, 1610, 120, C["gold"], seg(T, s(1) + 1.1, s(1) + 1.3), pop(T, s(1) + 1.1), stroke=C["ink"], sw=10)


def S2(ctx, t, T, d):   # 3 researchers -> some build an IKEA box -> others get a ready box
    if T < s(3):
        people3(ctx, W / 2, 1050, 1.0, T, s(2) + 0.1)
        text(ctx, "3 RESEARCHERS", W / 2, 520, 110, C["cream"], seg(T, s(2) + 0.2, s(2) + 0.4), pop(T, s(2) + 0.2))
        pill_text(ctx, "EXPERIMENT", W / 2, 1400, 70, C["ink"], C["gold"], seg(T, s(2) + 1.4, s(2) + 1.6), pop(T, s(2) + 1.4))
        return
    # left: build it yourself
    b = seg(T, s(3) + 0.6, s(3) + 2.8)
    for i in range(3):
        kk = seg(T, s(3) + 0.6 + i * 0.7, s(3) + 1.2 + i * 0.7)
        if kk < 1:
            board(ctx, 300 + (i - 1) * 40, 1300 - i * 60 - 200 * kk, 0.7 * pop(T, s(3)), 0.3 - 0.3 * kk, a=1 - kk)
    box(ctx, 300, 1000, 0.85 * pop(T, s(3) + 0.3), done=b * 1.0 if b < 1 else 1.0)
    pill_text(ctx, "IKEA BOX", 300, 720, 60, C["ink"], C["gold"], seg(T, s(3) + 0.8, s(3) + 1.0), pop(T, s(3) + 0.8))
    text(ctx, "BUILD IT", 300, 1450, 70, C["cream"], seg(T, s(3) + 2.0, s(3) + 2.2), pop(T, s(3) + 2.0))
    if T > s(4):
        box(ctx, 790, 1000, 0.85 * pop(T, s(4) + 0.4))
        pill_text(ctx, "READY-MADE", 790, 720, 60, C["cream"], C["maroon"], seg(T, s(4) + 0.4, s(4) + 0.6), pop(T, s(4) + 0.4))
    text(ctx, "VS", W / 2, 1000, 90, C["gold"], seg(T, s(4) + 0.2, s(4) + 0.4))


def S3(ctx, t, T, d):   # result? builders paid 63% more
    text(ctx, "RESULT?", W / 2, 460, 130, C["cream"], seg(T, s(5), s(5) + 0.2), pop(T, s(5)), stroke=C["ink"], sw=8)
    box(ctx, 300, 1050, 0.8 * pop(T, s(6)), col=(0.20, 0.42, 0.40))
    box(ctx, 790, 1050, 0.8 * pop(T, s(6) + 0.1))
    text(ctx, "BUILT", 300, 1260, 60, C["cream"], seg(T, s(6) + 0.2, s(6) + 0.4))
    text(ctx, "READY-MADE", 790, 1260, 60, C["cream"], seg(T, s(6) + 0.3, s(6) + 0.5))
    if T > P63:
        price_tag(ctx, 300, 800, 0.9 * pop(T, P63), "")
        glow(ctx, W / 2, 1520, 420, C["gold"], 0.3 * seg(T, P63, P63 + 0.3))
        text(ctx, "+63%", W / 2, 1520, 220, C["gold"], seg(T, P63, P63 + 0.15), pop(T, P63), stroke=C["ink"], sw=14)


def S4(ctx, t, T, d):   # origami: 5x more, as much as an expert's
    text(ctx, "ORIGAMI", W / 2, 440, 140, C["gold"], seg(T, s(7), s(7) + 0.2), pop(T, s(7)), stroke=C["ink"], sw=10)
    fold = eio(seg(T, s(8), s(8) + 1.6))
    crane(ctx, W / 2, 900 + 12 * math.sin(T * 2), 1.5 * pop(T, s(7) + 0.2), fold=fold)
    if T > FIVEX:
        text(ctx, "5X", W / 2, 1320, 240, C["gold"], seg(T, FIVEX, FIVEX + 0.15), pop(T, FIVEX), stroke=C["ink"], sw=14)
    if T > s(9):
        medal(ctx, 860, 1330, 0.45 * pop(T, s(9) + 0.2))
        pill_text(ctx, "= EXPERT", W / 2, 1560, 72, C["ink"], C["gold"], seg(T, s(9) + 0.2, s(9) + 0.4), pop(T, s(9) + 0.2))


def S5(ctx, t, T, d):   # one condition: not finished -> love gone -> IKEA effect
    if T < s(12):
        text(ctx, "ONE CONDITION", W / 2, 460, 120, C["cream"], seg(T, s(10), s(10) + 0.2), pop(T, s(10)), stroke=C["ink"], sw=8)
        if T > s(11):
            box(ctx, W / 2, 1150, 0.95 * pop(T, s(11)), done=0.5, col=(0.20, 0.42, 0.40))
            pill_text(ctx, "NOT FINISHED", W / 2, 1450, 72, C["cream"], C["maroon"], seg(T, s(11) + 0.2, s(11) + 0.4), pop(T, s(11) + 0.2))
            cr = eio(seg(T, s(11) + 1.9, s(11) + 2.4))
            heart(ctx, W / 2, 800, 1.1 * pop(T, s(10) + 1.0) if T < s(11) + 2.4 else 1.1, a=1 - 0.5 * cr, crack=cr)
        elif T > s(10) + 1.0:
            heart(ctx, W / 2, 800, 1.1 * pop(T, s(10) + 1.0))
        return
    glow(ctx, W / 2, 960, 520, C["gold"], 0.3 * seg(T, EFFECT, EFFECT + 0.4))
    box(ctx, W / 2, 1150, 0.9 * pop(T, s(12)), col=(0.20, 0.42, 0.40))
    heart(ctx, W / 2, 870, 0.9 * pop(T, s(12) + 0.3) * (1 + 0.05 * math.sin(T * 6)))
    text(ctx, "THE IKEA EFFECT", W / 2, 520, 130, C["gold"], seg(T, EFFECT, EFFECT + 0.15), pop(T, EFFECT), stroke=C["ink"], sw=12)


def S6(ctx, t, T, d):   # lesson: let the customer do a small part: option, poll vote; easy to finish
    text(ctx, "LESSON", W / 2, 400, 110, C["gold"], seg(T, s(13), s(13) + 0.2), pop(T, s(13)), stroke=C["ink"], sw=8)
    if T < s(15):
        person(ctx, W / 2 - 120, 1050, 2.4 * pop(T, s(14)), C["tealL"], T)
        puzzle_hand(ctx, W / 2 + 160, 930 - 20 * math.sin(T * 3), 1.0 * pop(T, s(14) + 0.8))
        pill_text(ctx, "CUSTOMER", W / 2, 1330, 70, C["cream"], C["maroon"], seg(T, s(14), s(14) + 0.2), pop(T, s(14)))
        return
    pill_text(ctx, "OPTION", 300, 640, 66, C["ink"], C["gold"], seg(T, s(15), s(15) + 0.2), pop(T, s(15)))
    k = seg(T, VOTE + 0.6, VOTE + 1.8)
    poll_phone(ctx, 300, 1050, 0.95 * pop(T, VOTE), T, k)
    pill_text(ctx, "POLL • VOTE", 790, 640, 66, C["cream"], C["maroon"], seg(T, VOTE + 0.5, VOTE + 0.7), pop(T, VOTE + 0.5))
    if T > s(16):
        check(ctx, 790, 1050, 1.6 * pop(T, s(16) + 0.4), seg(T, s(16) + 0.6, s(16) + 1.2))
        text(ctx, "EASY TO FINISH", W / 2, 1520, 100, C["gold"], seg(T, s(16) + 1.0, s(16) + 1.2), pop(T, s(16) + 1.0),
             stroke=C["ink"], sw=10)


def S7(ctx, t, T, d):   # something you built? comment -> next story -> follow
    if T < s(19):
        a = 1 - seg(T, s(19) - 0.3, s(19))
        k = pop(T, s(17)) * a
        ctx.save(); ctx.translate(W / 2, 950); ctx.scale(max(k, 1e-3), max(k, 1e-3))
        rrect(ctx, -400, -230, 800, 400, 60); rgba(ctx, C["cream"]); ctx.fill()
        ctx.move_to(-180, 160); ctx.line_to(-260, 290); ctx.line_to(-60, 160); ctx.close_path(); ctx.fill()
        ctx.restore()
        if k > 0.05:
            text(ctx, "SOMETHING", W / 2, 860, 90 * k, C["maroon"])
            text(ctx, "YOU BUILT?", W / 2, 980, 90 * k, C["maroon"])
        pill_text(ctx, "COMMENT", W / 2, 470, 80, C["cream"], C["maroon"], seg(T, s(18), s(18) + 0.2) * a, pop(T, s(18)))
        return
    if T < s(20):
        a = 1 - seg(T, s(20) - 0.3, s(20))
        text(ctx, "NEXT STORY", W / 2, 470, 90, C["gold"], seg(T, s(19), s(19) + 0.2) * a, pop(T, s(19)))
        ctx.save(); ctx.translate(W / 2, 950); k = pop(T, s(19) + 0.2) * a; ctx.scale(max(k, 1e-3), max(k, 1e-3))
        rrect(ctx, -440, -230, 880, 460, 50); rgba(ctx, C["ink"], 0.85); ctx.fill()
        ctx.restore()
        text(ctx, "CUSTOMERS SHARE", W / 2, 880, 92, C["cream"], seg(T, s(19) + 0.8, s(19) + 1.0) * a)
        text(ctx, "YOUR AD. FREE.", W / 2, 1020, 100, C["gold"], seg(T, s(19) + 2.2, s(19) + 2.4) * a, pop(T, s(19) + 2.2))
        return
    end_card(ctx, T - s(20), T)


def THUMB(ctx):
    bg(ctx, 3.0)
    glow(ctx, W / 2, 1080, 560, C["gold"], 0.28)
    pill_text(ctx, "BUSINESS KATHA  •  EP 06", W / 2, 330, 48, C["cream"], C["maroon"], padx=40)
    text(ctx, "YOU BUILT IT.", W / 2, 500, 130, C["cream"], stroke=C["ink"], sw=10)
    text(ctx, "YOU'D PAY 63% MORE", W / 2, 650, 104, C["gold"], stroke=C["ink"], sw=12)
    box(ctx, W / 2, 1150, 1.25, col=(0.20, 0.42, 0.40))
    heart(ctx, W / 2, 900, 0.95)
    wrench(ctx, 220, 1330, 0.7, rot=-0.5)
    crane(ctx, 850, 1330, 0.75, fold=1.0)
    pill_text(ctx, "THE IKEA EFFECT", W / 2, 1600, 60, C["ink"], C["gold"], padx=40)


def _scenes():
    cuts = [0.0, s(2), s(5), s(7), s(10), s(13), s(17)]
    names = [("s1", S1), ("s2", S2), ("s3", S3), ("s4", S4), ("s5", S5), ("s6", S6), ("s7", S7)]
    end = s(20) + 4.0
    out = []
    for i, (n, f) in enumerate(names):
        a = cuts[i] - (0.15 if i else 0)
        b = (cuts[i + 1] - 0.15) if i + 1 < len(cuts) else max(end, VEND + 1.6)
        out.append((n, f, round(b - a, 3)))
    return out


SCENES = _scenes()

SFX = [(0.05, "whoosh", 1, .35), (0.3, "pop", 1, 900), (2.0, "pop", 1, 1000), (3.6, "boing", .8, None),
       (s(1), "pop", 1, 1100), (s(1) + 1.1, "ding", .8, 1320),
       (s(2) - 0.1, "whoosh", 1, .35), (s(2) + 0.1, "pop", .8, 800), (s(2) + 1.4, "pop", 1, 1000),
       (s(3) - 0.1, "whoosh", .8, .35), (s(3) + 0.8, "pop", 1, 900), (s(3) + 1.3, "tick", .8, None), (s(3) + 2.0, "tick", .8, None),
       (s(4) + 0.4, "pop", 1, 1000),
       (s(5) - 0.1, "whoosh", 1, .35), (s(6), "pop", .8, 900), (P63, "impact", 1, None), (P63 + 0.05, "ding", .9, 1568),
       (s(7) - 0.1, "whoosh", 1, .35), (s(8), "whoosh", .6, .5), (FIVEX, "impact", 1, None), (s(9) + 0.2, "ding", .8, 1320),
       (s(10) - 0.1, "whoosh", 1, .35), (s(11) + 0.2, "pop", 1, 900), (s(11) + 1.9, "thump", .9, None),
       (s(12), "whoosh", .8, .4), (EFFECT, "impact", .9, None), (EFFECT + 0.05, "ding", .9, 1568),
       (s(13) - 0.1, "whoosh", 1, .35), (s(14), "pop", 1, 900), (s(15), "pop", 1, 1000), (VOTE + 0.5, "pop", 1, 1100),
       (s(16) + 0.6, "ding", .8, 1320),
       (s(17) - 0.1, "whoosh", 1, .35), (s(18), "pop", 1, 900),
       (s(19), "whoosh", .8, .4), (s(20), "whoosh", 1, .4), (s(20) + 0.6, "ding", .7, 1760)]
