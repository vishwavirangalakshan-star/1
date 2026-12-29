"""EP14: Dove Real Beauty Sketches - an ad that made people cry.
Sources: Wikipedia "Dove Real Beauty Sketches" (released 14 Apr 2013; Ogilvy & Mather Brazil; FBI-trained sketch artist
Gil Zamora drew women from behind a curtain from their own description, then from a stranger's; ends "You are more
beautiful than you think"; only 4% of women describe themselves as beautiful; 3-minute version viewed 30.6 million times
by 27 Apr 2013); Adweek (Tim Nudd): won the Titanium Grand Prix at Cannes Lions 2013.
Timing: L[i] = start (s) of beat i in the voice, VEND = end of speech. Scene code uses the global time T.
"""
import math
from tlm import *
from ep08_dominos_turnaround import xmark, check, bubble, chat_phone
from ep06_ikea_effect import heart
from ep07_spotify_wrapped import clock
from ep12_shot_on_iphone import trophy, star

TITLE = "මිලියන ගාණක් මිනිස්සුන්ව අඬවපු Dove ad එක"

# 0 FBI-trained | 1 criminal sketch artist | 2 April 2013 Dove "Real Beauty Sketches" | 3 Gil Zamora, curtain, self-describe
# 4 a stranger describes her | 5 second sketch | 6 side by side: stranger's is more beautiful | 7 tears
# 8 "You are more beautiful than you think" | 9 only 4% call themselves beautiful | 10 30M+ views in 2 weeks
# 11 Cannes Lions Titanium Grand Prix | 12 lesson | 13 feeling, not features | 14 social media content
# 15 too strict with yourself? | 16 comment | 17 next story: 11 pm message | 18 follow
L = [0.0, 1.30, 6.57, 10.80, 18.14, 21.98, 23.62, 28.29, 29.78, 33.85, 38.16, 41.83, 44.26, 45.75, 49.60,
     53.30, 54.75, 56.04, 62.97]
VEND = 63.74


def s(i): return L[i]


GREY = (0.38, 0.40, 0.42)


# ---------- props ----------
def sketch(ctx, x, y, sc, kind, k=1.0, a=1.0, rot=0.0):
    """Paper with a pencil face drawn on progressively (k 0..1). kind 0 = harsh self-view, 1 = soft, kinder view."""
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    rrect(ctx, -180, -230, 360, 460, 10); rgba(ctx, C["cream"], a); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    rgba(ctx, GREY, a)
    harsh = kind == 0
    ctx.set_line_width(9 if harsh else 6)
    parts = 6
    def on(i): return seg(k, i / parts, (i + 1) / parts)
    # hair
    p = on(0)
    if p > 0:
        ctx.save(); ctx.scale(1.0, 1.15)
        ctx.arc(0, -40, 130 if harsh else 122, math.pi * 1.05, math.pi * 1.05 + math.pi * 0.9 * p); ctx.stroke(); ctx.restore()
    # face outline
    p = on(1)
    if p > 0:
        ctx.save()
        if harsh: ctx.scale(1.12, 1.1)
        else: ctx.scale(0.92, 1.2)
        ctx.arc(0, -10, 100, math.pi * 0.0, math.pi * 2 * p); ctx.stroke(); ctx.restore()
    # eyes
    p = on(2)
    if p > 0:
        for sx in (-1, 1):
            if harsh:
                ctx.arc(sx * 40, -40, 10 * p, 0, 6.283); ctx.fill()
                ctx.move_to(sx * 18, -62); ctx.line_to(sx * 18 + sx * 46 * p, -70 + 14 * p * (1 if sx < 0 else 1)); ctx.stroke()
                ctx.move_to(sx * 26, -18); ctx.line_to(sx * (26 + 30 * p), -14); ctx.stroke()
            else:
                ctx.arc(sx * 38, -38, 13 * p, 0, 6.283); ctx.fill()
                ctx.arc(sx * 38, -56, 22, math.pi * 1.2, math.pi * (1.2 + 0.6 * p)); ctx.stroke()
    # nose
    p = on(3)
    if p > 0:
        ctx.move_to(0, -20); ctx.line_to(-8 if not harsh else -16, -20 + 46 * p); ctx.stroke()
    # mouth
    p = on(4)
    if p > 0:
        if harsh:
            ctx.arc(0, 75, 34, math.pi * 1.2, math.pi * (1.2 + 0.6 * p)); ctx.stroke()
        else:
            ctx.arc(0, 32, 38, 0.35, 0.35 + (math.pi - 0.7) * p); ctx.stroke()
    # shading
    p = on(5)
    if p > 0 and harsh:
        for j in range(int(5 * p)):
            ctx.move_to(-95 + j * 8, 40 + j * 6); ctx.line_to(-70 + j * 8, 20 + j * 6); ctx.stroke()
            ctx.move_to(95 - j * 8, 40 + j * 6); ctx.line_to(70 - j * 8, 20 + j * 6); ctx.stroke()
    ctx.restore()


def pencil(ctx, x, y, sc, rot=0.6, a=1.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    rrect(ctx, -22, -200, 44, 300, 6); rgba(ctx, C["gold"], a); ctx.fill()
    rrect(ctx, -22, -230, 44, 40, 10); rgba(ctx, C["maroonL"], a); ctx.fill()
    ctx.move_to(-22, 100); ctx.line_to(22, 100); ctx.line_to(0, 160); ctx.close_path(); rgba(ctx, (0.93, 0.80, 0.62), a); ctx.fill()
    ctx.move_to(-7, 140); ctx.line_to(7, 140); ctx.line_to(0, 160); ctx.close_path(); rgba(ctx, C["ink"], a); ctx.fill()
    ctx.restore()


def curtain(ctx, x, y, sc, a=1.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -90, -420, 180, 20, 8); rgba(ctx, C["grey"], a); ctx.fill()
    rrect(ctx, -80, -400, 160, 760, 10); rgba(ctx, C["maroon"], a); ctx.fill()
    ctx.set_line_width(8); rgba(ctx, C["maroonL"], a)
    for fx in (-45, 0, 45):
        ctx.move_to(fx, -390); ctx.curve_to(fx + 10, -100, fx - 10, 100, fx, 350); ctx.stroke()
    ctx.restore()


def woman(ctx, x, y, s_, col, T, face=1):
    """person() with long hair."""
    if s_ <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s_ * face, s_)
    rrect(ctx, -38, -128, 76, 90, 34); rgba(ctx, (0.25, 0.16, 0.12)); ctx.fill()
    ctx.restore()
    person(ctx, x, y, s_, col, T, face=face)


def tear(ctx, x, y, sc, a=1.0):
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.move_to(0, -40); ctx.curve_to(24, -8, 30, 14, 0, 30); ctx.curve_to(-30, 14, -24, -8, 0, -40)
    rgba(ctx, C["tealL"], a); ctx.fill()
    ctx.restore()


# ---------- scenes ----------
def S1(ctx, t, T, d):   # an FBI-trained criminal sketch artist in an ad made millions cry
    text(ctx, "FBI", W / 2, 470, 200, C["gold"], seg(T, 0.15, 0.3), pop(T, 0.15), stroke=C["ink"], sw=14)
    pill_text(ctx, "SKETCH ARTIST", W / 2, 650, 72, C["cream"], C["maroon"], seg(T, s(1) + 0.6, s(1) + 0.8), pop(T, s(1) + 0.6))
    sketch(ctx, W / 2, 1120, 1.2 * pop(T, 0.5), 1, seg(T, 0.8, 3.6))
    pencil(ctx, W / 2 + 230 - 60 * math.sin(T * 5) * (1 - seg(T, 3.4, 3.6)), 1050, 0.9 * pop(T, 0.6))
    for i in range(6):
        t0 = 3.8 + i * 0.25
        if T > t0:
            yy = 830 + ((T - t0) * 380) % 900
            tear(ctx, 160 + i * 150, yy, 0.9, 0.8)


def S2(ctx, t, T, d):   # April 2013: Dove's "Real Beauty Sketches"
    text(ctx, "2013", W / 2, 470, 190, C["gold"], seg(T, s(2) + 0.3, s(2) + 0.5), pop(T, s(2) + 0.3), stroke=C["ink"], sw=14)
    pill_text(ctx, "APRIL", W / 2, 660, 70, C["cream"], C["teal"], seg(T, s(2) + 0.9, s(2) + 1.1), pop(T, s(2) + 0.9))
    pill_text(ctx, "DOVE", W / 2, 860, 100, C["ink"], C["gold"], seg(T, s(2) + 1.4, s(2) + 1.6), pop(T, s(2) + 1.4), padx=50)
    for i, w_ in enumerate(["REAL BEAUTY", "SKETCHES"]):
        t0 = s(2) + 2.2 + i * 0.4
        text(ctx, w_, W / 2, 1180 + i * 170, 140, C["cream"] if i == 0 else C["gold"], seg(T, t0, t0 + 0.2), pop(T, t0), stroke=C["ink"], sw=10)


def S3(ctx, t, T, d):   # Gil Zamora draws her from behind a curtain, from her own description
    text(ctx, "GIL ZAMORA", W / 2, 420, 130, C["gold"], seg(T, s(3) + 0.3, s(3) + 0.5), pop(T, s(3) + 0.3), stroke=C["ink"], sw=10)
    person(ctx, 210, 1380, 2.4 * pop(T, s(3) + 0.5), C["tealL"], T)
    sketch(ctx, 330, 1000, 0.75 * pop(T, s(3) + 1.0), 0, seg(T, s(3) + 4.0, s(3) + 7.2))
    curtain(ctx, W / 2 + 60, 1150, 1.0 * pop(T, s(3) + 2.4))
    woman(ctx, W / 2 + 330, 1380, 2.4 * pop(T, s(3) + 2.0), C["maroonL"], T, face=-1)
    if T > s(3) + 3.6:
        bubble(ctx, W / 2 + 330, 850, 300, 150, pop(T, s(3) + 3.6) * (1 - seg(T, s(4) - 0.3, s(4))))
    pill_text(ctx, "CURTAIN", W / 2 + 60, 1600, 56, C["cream"], C["maroon"], seg(T, s(3) + 2.6, s(3) + 2.8), pop(T, s(3) + 2.6))
    pill_text(ctx, "DESCRIBE", W / 2, 600, 70, C["ink"], C["gold"], seg(T, s(3) + 4.6, s(3) + 4.8), pop(T, s(3) + 4.6))


def S4(ctx, t, T, d):   # then a stranger who had met her describes her: a second sketch
    person(ctx, W / 2 + 300, 1380, 2.4 * pop(T, s(4)), C["gold"], T, face=-1)
    sketch(ctx, 330, 1000, 0.75, 0, 1.0, a=1 - 0.5 * seg(T, s(5), s(5) + 0.4))
    if T > s(4) + 0.8:
        bubble(ctx, W / 2 + 300, 850, 300, 150, pop(T, s(4) + 0.8))
    pill_text(ctx, "DESCRIBE", W / 2, 470, 70, C["ink"], C["gold"], seg(T, s(4) + 2.4, s(4) + 2.6), pop(T, s(4) + 2.4))
    if T > s(5):
        sketch(ctx, W / 2 - 60, 1120, 0.9 * pop(T, s(5)), 1, seg(T, s(5) + 0.3, s(5) + 1.6), rot=0.04)
        text(ctx, "SKETCH 2", W / 2, 640, 110, C["gold"], seg(T, s(5) + 0.6, s(5) + 0.8), pop(T, s(5) + 0.6), stroke=C["ink"], sw=10)


def S5(ctx, t, T, d):   # side by side: the stranger's is more beautiful; tears; "You are more beautiful than you think"
    if T < s(8):
        sketch(ctx, W / 2 - 230, 1020, 0.95 * pop(T, s(6)), 0, 1.0, rot=-0.04)
        sketch(ctx, W / 2 + 230, 1020, 0.95 * pop(T, s(6) + 0.3), 1, 1.0, rot=0.04)
        text(ctx, "SKETCHES", W / 2, 470, 130, C["cream"], seg(T, s(6) + 0.2, s(6) + 0.4), pop(T, s(6) + 0.2), stroke=C["ink"], sw=10)
        glow(ctx, W / 2 + 230, 1020, 360, C["gold"], 0.35 * seg(T, s(6) + 2.6, s(6) + 3.0))
        heart(ctx, W / 2 + 230, 1520, 0.6 * pop(T, s(6) + 2.8))
        for i in range(4):
            t0 = s(7) + i * 0.3
            if T > t0:
                tear(ctx, 220 + i * 210, 650 + ((T - t0) * 300) % 1000, 0.8, 0.8)
        return
    lines = [("YOU ARE MORE", C["cream"], 0.4), ("BEAUTIFUL", C["gold"], 1.0), ("THAN YOU THINK", C["cream"], 1.8)]
    for i, (w_, col, dt) in enumerate(lines):
        t0 = s(8) + dt
        text(ctx, w_, W / 2, 760 + i * 200, 150 if i == 1 else 120, col, seg(T, t0, t0 + 0.25), pop(T, t0), stroke=C["ink"], sw=12)
    glow(ctx, W / 2, 960, 500, C["gold"], 0.25 * seg(T, s(8) + 1.0, s(8) + 1.5))
    heart(ctx, W / 2, 1480, 0.7 * pop(T, s(8) + 2.6) * (1 + 0.06 * math.sin(T * 6)))


def S6(ctx, t, T, d):   # only 4% call themselves beautiful; 30M+ views within two weeks; Cannes Titanium Grand Prix
    if T < s(10):
        for i in range(100):
            r, c = divmod(i, 10)
            k = pop(T, s(9) + 0.2 + i * 0.012)
            gold = i in (44, 45, 54, 55) and T > s(9) + 2.6
            ctx.arc(150 + c * 87, 640 + r * 87, 30 * k, 0, 6.283)
            rgba(ctx, C["gold"] if gold else C["grey"], 1.0 if gold else 0.35); ctx.fill()
        if T > s(9) + 2.6:
            glow(ctx, W / 2, 1600, 360, C["gold"], 0.3 * seg(T, s(9) + 2.6, s(9) + 2.9))
            text(ctx, "4%", W / 2, 1600, 220, C["gold"], 1, pop(T, s(9) + 2.6), stroke=C["ink"], sw=14)
        pill_text(ctx, "RESEARCH", W / 2, 440, 70, C["cream"], C["maroon"], seg(T, s(9) + 0.3, s(9) + 0.5), pop(T, s(9) + 0.3))
        return
    if T < s(11):
        n = int(30 * eout(seg(T, s(10) + 1.0, s(10) + 2.4)))
        ctx.save()
        k = pop(T, s(10))
        rrect(ctx, W / 2 - 360 * k, 900 - 220 * k, 720 * k, 440 * k, 30 * k); rgba(ctx, C["ink"]); ctx.fill()
        ctx.restore()
        if k > 0.3:
            ctx.move_to(W / 2 - 50, 820); ctx.line_to(W / 2 + 70, 900); ctx.line_to(W / 2 - 50, 980); ctx.close_path()
            rgba(ctx, C["cream"]); ctx.fill()
        if T > s(10) + 1.0:
            glow(ctx, W / 2, 1400, 420, C["gold"], 0.3 * seg(T, s(10) + 1.0, s(10) + 1.3))
            text(ctx, f"{n}M+", W / 2, 1400, 220, C["gold"], 1, pop(T, s(10) + 1.0), stroke=C["ink"], sw=14)
        pill_text(ctx, "VIEWS", W / 2, 1620, 80, C["cream"], C["maroon"], seg(T, s(10) + 2.0, s(10) + 2.2), pop(T, s(10) + 2.0))
        return
    trophy(ctx, W / 2, 1060, 1.5 * pop(T, s(11) + 0.2))
    for i in range(6):
        ang = T * 0.8 + i * 1.047
        star(ctx, W / 2 + 380 * math.cos(ang), 1010 + 300 * math.sin(ang), 30 * pop(T, s(11) + 1.0 + i * 0.08))
    text(ctx, "CANNES LIONS", W / 2, 430, 120, C["cream"], seg(T, s(11), s(11) + 0.2), pop(T, s(11)), stroke=C["ink"], sw=10)
    text(ctx, "TITANIUM", W / 2, 1480, 120, C["cream"], seg(T, s(11) + 0.8, s(11) + 1.0), pop(T, s(11) + 0.8), stroke=C["ink"], sw=10)
    text(ctx, "GRAND PRIX", W / 2, 1630, 140, C["gold"], seg(T, s(11) + 1.2, s(11) + 1.35), pop(T, s(11) + 1.2), stroke=C["ink"], sw=12)


def S7(ctx, t, T, d):   # lesson: people remember the feeling, not the features; tell true stories in your content
    text(ctx, "LESSON", W / 2, 400, 110, C["gold"], seg(T, s(12), s(12) + 0.2), pop(T, s(12)), stroke=C["ink"], sw=8)
    if T < s(14):
        pill_text(ctx, "FEATURES", W / 2, 760, 90, C["ink"], C["grey"], seg(T, s(13) + 0.9, s(13) + 1.1), pop(T, s(13) + 0.9))
        xmark(ctx, W / 2, 760, 0.7, seg(T, s(13) + 1.6, s(13) + 2.0))
        hb = 1 + 0.07 * math.sin(T * 6)
        glow(ctx, W / 2, 1250, 420, C["maroonL"], 0.3 * seg(T, s(13) + 2.4, s(13) + 2.8))
        heart(ctx, W / 2, 1250, 1.5 * pop(T, s(13) + 2.4) * hb)
        return
    phone(ctx, W / 2, 1000, 1.4 * pop(T, s(14)))
    k = pop(T, s(14) + 0.3)
    if k > 0:
        heart(ctx, W / 2, 960, 0.6 * k)
    pill_text(ctx, "SOCIAL MEDIA", W / 2, 620, 74, C["cream"], C["maroon"], seg(T, s(14) + 0.2, s(14) + 0.4), pop(T, s(14) + 0.2))
    text(ctx, "CONTENT", W / 2, 1500, 140, C["gold"], seg(T, s(14) + 1.0, s(14) + 1.2), pop(T, s(14) + 1.0), stroke=C["ink"], sw=12)


def S8(ctx, t, T, d):   # too strict with yourself? comment -> next: the 11 pm message -> follow
    if T < s(17):
        a = 1 - seg(T, s(17) - 0.3, s(17))
        k = pop(T, s(15)) * a
        bubble(ctx, W / 2, 950, 760, 340, k)
        if k > 0.05:
            text(ctx, "STRICT?", W / 2, 950, 150 * k, C["maroon"])
        pill_text(ctx, "COMMENT", W / 2, 470, 80, C["cream"], C["maroon"], seg(T, s(16), s(16) + 0.2) * a, pop(T, s(16)))
        return
    if T < s(18):
        a = 1 - seg(T, s(18) - 0.3, s(18))
        text(ctx, "NEXT STORY", W / 2, 470, 90, C["gold"], seg(T, s(17), s(17) + 0.2) * a, pop(T, s(17)))
        clock(ctx, W / 2 - 230, 950, 1.1 * pop(T, s(17) + 0.8) * a, T)
        chat_phone(ctx, W / 2 + 220, 980, 0.95 * pop(T, s(17) + 1.2) * a, T, s(17) + 1.2)
        pill_text(ctx, "11 PM", W / 2 - 230, 1180, 64, C["ink"], C["gold"], seg(T, s(17) + 1.6, s(17) + 1.8) * a, pop(T, s(17) + 1.6))
        pill_text(ctx, "ORDER", W / 2, 1460, 84, C["cream"], C["maroon"], seg(T, s(17) + 4.5, s(17) + 4.7) * a, pop(T, s(17) + 4.5))
        xmark(ctx, W / 2 + 260, 1460, 0.4, seg(T, s(17) + 5.0, s(17) + 5.4) * a)
        return
    end_card(ctx, T - s(18), T)


def THUMB(ctx):
    bg(ctx, 3.0)
    glow(ctx, W / 2, 1050, 560, C["gold"], 0.2)
    pill_text(ctx, "BUSINESS KATHA  •  EP 14", W / 2, 330, 48, C["cream"], C["maroon"], padx=40)
    text(ctx, "THE AD THAT", W / 2, 500, 140, C["cream"], stroke=C["ink"], sw=10)
    text(ctx, "MADE PEOPLE CRY", W / 2, 650, 120, C["gold"], stroke=C["ink"], sw=12)
    sketch(ctx, W / 2 - 220, 1100, 0.95, 0, 1.0, rot=-0.05)
    sketch(ctx, W / 2 + 220, 1100, 0.95, 1, 1.0, rot=0.05)
    tear(ctx, W / 2, 1420, 1.3)
    pill_text(ctx, "DOVE SKETCHES", W / 2, 1610, 60, C["ink"], C["gold"], padx=44)


def _scenes():
    cuts = [0.0, s(2), s(3), s(4), s(6), s(9), s(12), s(15)]
    names = [("s1", S1), ("s2", S2), ("s3", S3), ("s4", S4), ("s5", S5), ("s6", S6), ("s7", S7), ("s8", S8)]
    end = s(18) + 4.0
    out = []
    for i, (n, f) in enumerate(names):
        a = cuts[i] - (0.15 if i else 0)
        b = (cuts[i + 1] - 0.15) if i + 1 < len(cuts) else max(end, VEND + 1.6)
        out.append((n, f, round(b - a, 3)))
    return out


SCENES = _scenes()

SFX = [(0.05, "whoosh", 1, .35), (0.15, "impact", .9, None), (0.2, "ding", .8, 1320), (0.5, "pop", .9, 900),
       (s(1) + 0.6, "pop", 1, 1000), (3.8, "ding", .6, 1760),
       (s(2) - 0.1, "whoosh", 1, .35), (s(2) + 0.3, "impact", 1, None), (s(2) + 0.9, "pop", .9, 900), (s(2) + 1.4, "pop", 1, 1100),
       (s(2) + 2.2, "ding", .8, 1320), (s(2) + 2.6, "ding", .8, 1568),
       (s(3) - 0.1, "whoosh", 1, .35), (s(3) + 0.3, "pop", 1, 900), (s(3) + 1.0, "pop", .8, 1000), (s(3) + 2.4, "whoosh", .6, .5),
       (s(3) + 3.6, "pop", .8, 1100), (s(3) + 4.6, "ding", .8, 1320),
       (s(4) - 0.1, "whoosh", .8, .4), (s(4), "pop", 1, 900), (s(4) + 0.8, "pop", .8, 1100), (s(4) + 2.4, "ding", .7, 1320),
       (s(5), "pop", 1, 1000), (s(5) + 0.6, "ding", .8, 1568),
       (s(6) - 0.1, "whoosh", 1, .35), (s(6), "pop", 1, 900), (s(6) + 0.3, "pop", 1, 1000), (s(6) + 2.6, "impact", .8, None),
       (s(6) + 2.8, "ding", .8, 1568), (s(7), "whoosh", .5, .5),
       (s(8) - 0.1, "whoosh", .8, .4), (s(8) + 0.4, "pop", .9, 900), (s(8) + 1.0, "impact", 1, None), (s(8) + 1.05, "ding", .9, 1760),
       (s(8) + 2.6, "pop", .8, 1000),
       (s(9) - 0.1, "whoosh", 1, .35), (s(9) + 0.3, "pop", .9, 900), (s(9) + 2.6, "impact", 1, None), (s(9) + 2.65, "ding", .9, 1568),
       (s(10) - 0.1, "whoosh", 1, .35), (s(10), "pop", 1, 900), (s(10) + 1.0, "impact", 1, None), (s(10) + 2.4, "ding", .9, 1760),
       (s(11) - 0.1, "whoosh", .8, .4), (s(11), "pop", 1, 900), (s(11) + 1.2, "impact", 1, None), (s(11) + 1.25, "ding", .9, 1568),
       (s(12) - 0.1, "whoosh", 1, .35), (s(12), "pop", 1, 900), (s(13) + 0.9, "pop", .9, 1000), (s(13) + 1.6, "thump", .9, None),
       (s(13) + 2.4, "ding", .9, 1320),
       (s(14), "whoosh", .8, .4), (s(14) + 0.2, "pop", .9, 900), (s(14) + 1.0, "ding", .9, 1760),
       (s(15) - 0.1, "whoosh", 1, .35), (s(15), "pop", 1, 900), (s(16), "pop", 1, 1000),
       (s(17), "whoosh", .8, .4), (s(17) + 0.8, "pop", .9, 900), (s(17) + 1.6, "pop", .9, 1100), (s(17) + 4.5, "thump", .8, None),
       (s(18), "whoosh", 1, .4), (s(18) + 0.6, "ding", .7, 1760)]
