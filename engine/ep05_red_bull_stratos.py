"""EP05: Red Bull Stratos (Felix Baumgartner, 14 Oct 2012).
Sources: Guinness World Records (2015 article: 38,969.4 m, 1,357.6 km/h, 8 million on YouTube, five year $20 million
project), The Week "by the numbers" (2012: Mach 1.24, 40 TV stations, 5 years of planning).
Timing: L[i] = start (s) of sentence i in the voice, VEND = end of speech. Scene code uses the global time T.
"""
import math
from tlm import *

TITLE = "අහසේ ඉඳන් පැන්නේ drink එකක් විකුණන්නද? – Red Bull Stratos"

# 0 hook jump 39 km | 1 to sell a drink? | 2 2012 Oct 14 | 3 Felix | 4 5 yrs $20M | 5 Red Bull Stratos
# 6 balloon, jumped | 7 1357 km/h | 8 sound barrier | 9 biggest record | 10 YouTube live 8M | 11 40 TV
# 12 not a word about the drink | 13 world talked Red Bull | 14 lesson | 15 product vs story | 16 social media, screen
# 17 your best story? | 18 comment | 19 next story | 20 follow
L = [0.0, 3.51, 7.26, 9.62, 11.96, 17.2, 19.2, 22.82, 26.04, 29.83, 31.57, 35.2, 37.60, 40.49, 43.33, 44.54,
     47.05, 50.76, 54.67, 55.59, 59.62]
VEND = 60.47
EIGHT_M = 33.9      # "මිලියන අටක්"
JUMP_AT = 21.99     # "එයා පැන්නා"


def s(i): return L[i]


# ---------- props ----------
def balloon(ctx, x, y, sc, a=1.0):
    """Tall thin stratosphere balloon with a small capsule hanging below (capsule at x, y)."""
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.push_group()
    ctx.set_line_width(4); rgba(ctx, C["grey"])
    ctx.move_to(0, -90); ctx.line_to(0, -330); ctx.stroke()
    ctx.save(); ctx.translate(0, -560); ctx.scale(0.62, 1.0)
    ctx.arc(0, 0, 240, 0, 6.283); ctx.restore()
    rgba(ctx, (0.92, 0.93, 0.95)); ctx.fill()
    ctx.move_to(-60, -360); ctx.line_to(60, -360); ctx.line_to(10, -320); ctx.line_to(-10, -320); ctx.close_path(); ctx.fill()
    for dx in (-60, 0, 60):
        ctx.move_to(dx * 0.4, -790); ctx.curve_to(dx * 1.6, -650, dx * 1.6, -470, dx * 0.3, -340)
        ctx.set_line_width(3); rgba(ctx, (0.75, 0.78, 0.82)); ctx.stroke()
    # capsule
    ctx.arc(0, 0, 90, math.pi, 0); ctx.line_to(90, 60); ctx.line_to(-90, 60); ctx.close_path()
    rgba(ctx, C["cream"]); ctx.fill()
    rrect(ctx, -40, -40, 80, 90, 12); rgba(ctx, C["ink"]); ctx.fill()
    rrect(ctx, -110, 55, 220, 26, 10); rgba(ctx, C["gold"]); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()


def jumper(ctx, x, y, sc, rot=0.0, a=1.0):
    """Skydiver in a pressure suit, arms and legs spread, head up when rot=0."""
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    ctx.push_group()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(38); rgba(ctx, (0.88, 0.88, 0.86))
    for (ax, ay) in ((-110, -90), (110, -90)):
        ctx.move_to(0, -30); ctx.line_to(ax, ay); ctx.stroke()
    for (lx, ly) in ((-80, 150), (80, 150)):
        ctx.move_to(0, 50); ctx.line_to(lx, ly); ctx.stroke()
    rrect(ctx, -48, -70, 96, 150, 40); rgba(ctx, (0.92, 0.92, 0.90)); ctx.fill()
    rrect(ctx, -40, -40, 80, 70, 14); rgba(ctx, C["gold"]); ctx.fill()        # chest pack
    ctx.arc(0, -115, 52, 0, 6.283); rgba(ctx, (0.95, 0.95, 0.93)); ctx.fill()
    rrect(ctx, -34, -132, 68, 34, 14); rgba(ctx, C["gold"]); ctx.fill()     # visor
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()


def can(ctx, x, y, sc, label="DRINK", rot=0.0, a=1.0):
    """Generic drink can (no real brand design)."""
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    ctx.push_group()
    rrect(ctx, -110, -230, 220, 460, 40); rgba(ctx, C["maroon"]); ctx.fill()
    rrect(ctx, -95, -255, 190, 40, 16); rgba(ctx, C["grey"]); ctx.fill()
    rrect(ctx, -95, 215, 190, 40, 16); ctx.fill()
    rrect(ctx, -110, -60, 220, 120, 0); rgba(ctx, C["gold"]); ctx.fill()
    rrect(ctx, -80, -210, 26, 380, 13); rgba(ctx, (1, 1, 1), 0.18); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    text(ctx, label, 0, 4 * sc, 64 * sc, C["maroon"], a)
    ctx.restore()


def live_screen(ctx, x, y, sc, T, a=1.0):
    """Video player with a LIVE badge and play button (generic)."""
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -400, -250, 800, 500, 36); rgba(ctx, C["ink"], a); ctx.fill()
    rrect(ctx, -375, -225, 750, 410, 22); rgba(ctx, (0.10, 0.22, 0.26), a); ctx.fill()
    ctx.move_to(-45, -80); ctx.line_to(70, -20); ctx.line_to(-45, 40); ctx.close_path(); rgba(ctx, C["cream"], a); ctx.fill()
    rrect(ctx, -350, 205, 700, 12, 6); rgba(ctx, C["grey"], a * 0.6); ctx.fill()
    rrect(ctx, -350, 205, 520, 12, 6); rgba(ctx, C["maroonL"], a); ctx.fill()
    ctx.restore()
    blink = 0.6 + 0.4 * math.sin(T * 6)
    pill_text(ctx, "LIVE", x - 280 * sc, y - 170 * sc, 44 * sc, C["cream"], C["maroonL"], a * blink)


def tv(ctx, x, y, sc, a=1.0):
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -110, -75, 220, 150, 16); rgba(ctx, C["ink"], a); ctx.fill()
    rrect(ctx, -96, -62, 192, 124, 10); rgba(ctx, C["tealL"], a); ctx.fill()
    ctx.set_line_width(8); rgba(ctx, C["ink"], a)
    ctx.move_to(-40, 75); ctx.line_to(-60, 110); ctx.move_to(40, 75); ctx.line_to(60, 110); ctx.stroke()
    ctx.restore()


def globe(ctx, x, y, sc, T, a=1.0):
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.arc(0, 0, 230, 0, 6.283); rgba(ctx, C["teal"], a); ctx.fill()
    ctx.save(); ctx.arc(0, 0, 230, 0, 6.283); ctx.clip()
    off = (T * 40) % 460
    for (px, py, rx, ry) in [(-120, -80, 90, 60), (60, 40, 110, 80), (-40, 140, 70, 40), (150, -120, 60, 45)]:
        for k in (-460, 0, 460):
            ctx.save(); ctx.translate(px + off + k, py); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore()
            rgba(ctx, C["tealL"], a); ctx.fill()
    ctx.restore()
    ctx.set_line_width(10); ctx.arc(0, 0, 230, 0, 6.283); rgba(ctx, C["cream"], a * 0.5); ctx.stroke()
    ctx.restore()


def bubble(ctx, x, y, w, h, col, k, tail=-1):
    if k <= 0.01: return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    rrect(ctx, -w / 2, -h / 2, w, h, 40); rgba(ctx, col); ctx.fill()
    ctx.move_to(tail * w * 0.2, h / 2 - 2); ctx.line_to(tail * w * 0.32, h / 2 + 60); ctx.line_to(tail * w * 0.05, h / 2 - 2)
    ctx.close_path(); ctx.fill()
    ctx.restore()


def led_screen(ctx, x, y, sc, T, a=1.0):
    """Big outdoor LED screen on a pole."""
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -22, 100, 44, 260, 10); rgba(ctx, C["grey"], a); ctx.fill()
    rrect(ctx, -230, -150, 460, 270, 20); rgba(ctx, C["ink"], a); ctx.fill()
    ctx.save(); rrect(ctx, -212, -132, 424, 234, 10); ctx.clip()
    g = cairo.LinearGradient(-212, 0, 212, 0)
    ph = (math.sin(T * 1.5) + 1) / 2
    g.add_color_stop_rgb(0, *C["maroonL"]); g.add_color_stop_rgb(ph * 0.6 + 0.2, *C["gold"]); g.add_color_stop_rgb(1, *C["tealL"])
    ctx.set_source(g); ctx.paint_with_alpha(a)
    ctx.restore()
    ctx.restore()


def cross(ctx, x, y, w, k, col=None):
    if k <= 0: return
    ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgba(ctx, col or C["maroonL"])
    ctx.move_to(x - w / 2, y - 30); ctx.line_to(x - w / 2 + w * k, y - 30 + 60 * k); ctx.stroke()


# ---------- scenes (T = global time) ----------
def S1(ctx, t, T, d):   # a man jumps from 39 km ... to sell a drink?
    fall = seg(T, 0.2, 3.4)
    jumper(ctx, W / 2 + 60 * math.sin(T * 2), 700 + 600 * eio(fall), 1.1 * pop(T, 0.1), rot=0.3 * math.sin(T * 3), a=1 - seg(T, s(1), s(1) + 0.4))
    text(ctx, "39 KM", W / 2, 470, 200, C["gold"], seg(T, 0.9, 1.1), pop(T, 0.9), stroke=C["ink"], sw=14)
    if T > s(1):
        k = pop(T, s(1) + 0.4)
        can(ctx, W / 2, 1150, 1.15 * k, rot=-0.08)
        text(ctx, "TO SELL A DRINK?", W / 2, 1560, 96, C["cream"], seg(T, s(1) + 0.6, s(1) + 0.8), pop(T, s(1) + 0.6),
             stroke=C["ink"], sw=8)


def S2(ctx, t, T, d):   # 2012 Oct 14 -> Felix -> 5 years, $20M -> Red Bull Stratos
    pill_text(ctx, "14 OCT 2012", W / 2, 400, 70, C["cream"], C["maroon"], seg(T, s(2), s(2) + 0.2), pop(T, s(2)))
    if T > s(3):
        jumper(ctx, W / 2, 820, 1.25 * pop(T, s(3)), rot=0.0)
        text(ctx, "FELIX BAUMGARTNER", W / 2, 1110, 84, C["gold"], seg(T, s(3) + 0.1, s(3) + 0.3), pop(T, s(3) + 0.1),
             stroke=C["ink"], sw=8)
    if T > s(4):
        pill_text(ctx, "5 YEARS", 300, 1320, 64, C["ink"], C["gold"], seg(T, s(4) + 1.6, s(4) + 1.8), pop(T, s(4) + 1.6))
        pill_text(ctx, "$20 MILLION", 760, 1320, 64, C["ink"], C["gold"], seg(T, s(4) + 2.6, s(4) + 2.8), pop(T, s(4) + 2.6))
    if T > s(5):
        text(ctx, "RED BULL STRATOS", W / 2, 1540, 100, C["cream"], seg(T, s(5) + 0.4, s(5) + 0.6), pop(T, s(5) + 0.4),
             stroke=C["ink"], sw=10)


def S3(ctx, t, T, d):   # balloon to the edge of space -> jump -> 1,357 km/h -> sound barrier
    rise = eio(seg(T, s(6), JUMP_AT))
    cy = 1500 - 650 * rise
    if T < JUMP_AT + 0.6:
        balloon(ctx, W / 2, cy, 1.0 * pop(T, s(6) - 0.1), a=1 - seg(T, JUMP_AT + 0.2, JUMP_AT + 0.6))
        if T < JUMP_AT:
            jumper(ctx, W / 2, cy - 10, 0.28)
    if T >= JUMP_AT:
        f = T - JUMP_AT
        jy = cy + min(f, 2.0) * 220
        shake = 6 * math.sin(T * 40) * seg(T, s(7) + 0.6, s(7) + 1.0)
        # speed lines
        for i in range(7):
            ly = (jy - 600 + ((T * 1400 + i * 170) % 900))
            rgba(ctx, C["cream"], 0.25 * seg(f, 0.3, 1.0)); rrect(ctx, 240 + i * 95, ly - 90, 8, 180, 4); ctx.fill()
        jumper(ctx, W / 2 + shake, min(jy, 1000), 0.9, rot=math.pi + 0.15 * math.sin(T * 4))
    text(ctx, "EDGE OF SPACE", W / 2, 1560, 90, C["cream"], seg(T, s(6) + 0.8, s(6) + 1.0) * (1 - seg(T, s(7), s(7) + 0.2)))
    if T > s(7):
        text(ctx, "1,357 KM/H", W / 2, 420, 150, C["gold"], seg(T, s(7) + 0.6, s(7) + 0.8), pop(T, s(7) + 0.6),
             stroke=C["ink"], sw=12)
    if T > s(8):
        k = seg(T, s(8) + 1.4, s(8) + 2.4)
        for r in range(3):
            ctx.set_line_width(14); rgba(ctx, C["gold"], (1 - k) * 0.8 if k < 1 else 0)
            ctx.arc(W / 2, 1000, 120 + 380 * k + r * 60, 0, 6.283); ctx.stroke()
        pill_text(ctx, "SOUND BARRIER", W / 2, 1480, 78, C["ink"], C["gold"], seg(T, s(8) + 1.4, s(8) + 1.6), pop(T, s(8) + 1.4))


def S4(ctx, t, T, d):   # biggest record: YouTube live 8 million, 40 TV channels
    text(ctx, "BIGGEST RECORD", W / 2, 430, 110, C["cream"], seg(T, s(9) + 0.3, s(9) + 0.5), pop(T, s(9) + 0.3),
         stroke=C["ink"], sw=8)
    if T > s(10):
        live_screen(ctx, W / 2, 860, 1.0 * pop(T, s(10)), T)
        pill_text(ctx, "YOUTUBE LIVE", W / 2, 1170, 60, C["cream"], C["maroon"], seg(T, s(10) + 0.1, s(10) + 0.3), pop(T, s(10) + 0.1))
    if T > EIGHT_M:
        glow(ctx, W / 2, 1360, 380, C["gold"], 0.3 * seg(T, EIGHT_M, EIGHT_M + 0.3))
        text(ctx, "8 MILLION", W / 2, 1360, 170, C["gold"], seg(T, EIGHT_M, EIGHT_M + 0.15), pop(T, EIGHT_M),
             stroke=C["ink"], sw=12)
    if T > s(11):
        for i in range(5):
            tv(ctx, 190 + i * 175, 1580, 0.62 * pop(T, s(11) + 0.1 + i * 0.07))
        pill_text(ctx, "40 TV CHANNELS", W / 2, 1490, 56, C["ink"], C["gold"], seg(T, s(11) + 0.6, s(11) + 0.8), pop(T, s(11) + 0.6))


def S5(ctx, t, T, d):   # not one word about the drink -> world talked about Red Bull -> lesson
    if T < s(13):
        can(ctx, W / 2 + 160, 1050, 1.0 * pop(T, s(12)), rot=0.1)
        bubble(ctx, W / 2 - 170, 700, 420, 200, C["cream"], pop(T, s(12) + 0.2), tail=1)
        if T > s(12) + 0.3:
            text(ctx, "DRINK", W / 2 - 170, 700, 90, C["maroon"])
            cross(ctx, W / 2 - 170, 730, 300, seg(T, s(12) + 1.4, s(12) + 1.8))
        text(ctx, "NOT ONE WORD", W / 2, 1500, 100, C["cream"], seg(T, s(12) + 1.4, s(12) + 1.6), pop(T, s(12) + 1.4),
             stroke=C["ink"], sw=8)
        return
    globe(ctx, W / 2, 1000, 1.0 * pop(T, s(13)), T)
    for i, (bx, by) in enumerate([(260, 760), (820, 720), (230, 1260), (850, 1290)]):
        bubble(ctx, bx, by, 220, 120, C["cream"] if i % 2 else C["gold"], pop(T, s(13) + 0.3 + i * 0.15), tail=1 if bx < W / 2 else -1)
    text(ctx, "RED BULL", W / 2, 470, 150, C["gold"], seg(T, s(13) + 1.6, s(13) + 1.8), pop(T, s(13) + 1.6),
         stroke=C["ink"], sw=12)


def S6(ctx, t, T, d):   # lesson: product vs story -> social media, screen
    text(ctx, "LESSON", W / 2, 400, 110, C["gold"], seg(T, s(14), s(14) + 0.2), pop(T, s(14)), stroke=C["ink"], sw=8)
    if T > s(15):
        pill_text(ctx, "PRODUCT", 300, 650, 70, C["cream"], C["maroon"], seg(T, s(15) + 1.0, s(15) + 1.2), pop(T, s(15) + 1.0))
        cross(ctx, 300, 680, 340, seg(T, s(15) + 1.5, s(15) + 1.8), C["gold"])
        pill_text(ctx, "STORY", 790, 650, 90, C["ink"], C["gold"], seg(T, s(15) + 1.8, s(15) + 2.0), pop(T, s(15) + 1.8))
    if T > s(16):
        k1, k2 = pop(T, s(16) + 1.4), pop(T, s(16) + 2.6)
        phone(ctx, 300, 1120, 0.75 * k1, rot=-0.08)
        if k1 > 0.05:
            for i in range(3):
                rrect(ctx, 300 - 60, 1000 + i * 90, 120, 60, 10); rgba(ctx, C["tealL"], min(1, k1)); ctx.fill()
        led_screen(ctx, 780, 1080, 0.85 * k2, T)
        pill_text(ctx, "SOCIAL MEDIA", 300, 1500, 54, C["cream"], C["maroon"], seg(T, s(16) + 1.4, s(16) + 1.6), pop(T, s(16) + 1.4))
        pill_text(ctx, "SCREEN", 780, 1500, 54, C["ink"], C["gold"], seg(T, s(16) + 2.6, s(16) + 2.8), pop(T, s(16) + 2.6))


def S7(ctx, t, T, d):   # your best story? comment -> next story -> follow
    if T < s(19):
        a = 1 - seg(T, s(19) - 0.3, s(19))
        k = pop(T, s(17)) * a
        ctx.save(); ctx.translate(W / 2, 950); ctx.scale(max(k, 1e-3), max(k, 1e-3))
        rrect(ctx, -380, -230, 760, 400, 60); rgba(ctx, C["cream"]); ctx.fill()
        ctx.move_to(-180, 160); ctx.line_to(-260, 290); ctx.line_to(-60, 160); ctx.close_path(); ctx.fill()
        ctx.restore()
        if k > 0.05:
            text(ctx, "YOUR BEST", W / 2, 860, 90 * k, C["maroon"])
            text(ctx, "STORY?", W / 2, 980, 90 * k, C["maroon"])
        pill_text(ctx, "COMMENT", W / 2, 470, 80, C["cream"], C["maroon"], seg(T, s(18), s(18) + 0.2) * a, pop(T, s(18)))
        return
    if T < s(20):
        a = 1 - seg(T, s(20) - 0.3, s(20))
        text(ctx, "NEXT STORY", W / 2, 470, 90, C["gold"], seg(T, s(19), s(19) + 0.2) * a, pop(T, s(19)))
        ctx.save(); ctx.translate(W / 2, 950); k = pop(T, s(19) + 0.2) * a; ctx.scale(max(k, 1e-3), max(k, 1e-3))
        rrect(ctx, -420, -230, 840, 460, 50); rgba(ctx, C["ink"], 0.85); ctx.fill()
        ctx.restore()
        text(ctx, "YOU BUILT IT.", W / 2, 880, 100, C["cream"], seg(T, s(19) + 0.6, s(19) + 0.8) * a)
        text(ctx, "YOU LOVE IT?", W / 2, 1020, 100, C["gold"], seg(T, s(19) + 1.4, s(19) + 1.6) * a, pop(T, s(19) + 1.4))
        return
    end_card(ctx, T - s(20), T)


def THUMB(ctx):
    bg(ctx, 3.0)
    glow(ctx, W / 2, 1080, 560, C["gold"], 0.28)
    pill_text(ctx, "BUSINESS KATHA  •  EP 05", W / 2, 330, 48, C["cream"], C["maroon"], padx=40)
    text(ctx, "HE JUMPED FROM", W / 2, 500, 120, C["cream"], stroke=C["ink"], sw=10)
    text(ctx, "39 KM", W / 2, 660, 150, C["gold"], stroke=C["ink"], sw=12)
    for i in range(6):
        rgba(ctx, C["cream"], 0.25); rrect(ctx, 300 + i * 95, 830 + (i % 3) * 60, 8, 200, 4); ctx.fill()
    jumper(ctx, W / 2 - 40, 1080, 1.35, rot=math.pi + 0.2)
    can(ctx, 820, 1330, 0.7, rot=0.15)
    pill_text(ctx, "TO SELL A DRINK?", W / 2, 1600, 60, C["ink"], C["gold"], padx=40)


def _scenes():
    cuts = [0.0, s(2), s(6), s(9), s(12), s(14), s(17)]
    names = [("s1", S1), ("s2", S2), ("s3", S3), ("s4", S4), ("s5", S5), ("s6", S6), ("s7", S7)]
    end = s(20) + 4.0
    out = []
    for i, (n, f) in enumerate(names):
        a = cuts[i] - (0.15 if i else 0)
        b = (cuts[i + 1] - 0.15) if i + 1 < len(cuts) else max(end, VEND + 1.6)
        out.append((n, f, round(b - a, 3)))
    return out


SCENES = _scenes()

SFX = [(0.05, "whoosh", 1, .5), (0.9, "impact", .9, None), (s(1) + 0.4, "pop", 1, 900), (s(1) + 0.6, "boing", .7, None),
       (s(2) - 0.1, "whoosh", 1, .35), (s(2), "pop", 1, 1000), (s(3), "pop", 1, 800),
       (s(4) + 1.6, "pop", 1, 1000), (s(4) + 2.6, "ding", .8, 1320), (s(5) + 0.4, "pop", 1, 1100),
       (s(6) - 0.1, "whoosh", 1, .35), (JUMP_AT, "whoosh", 1, .6), (s(7) + 0.6, "impact", .9, None),
       (s(8) + 1.4, "impact", 1, None),
       (s(9) - 0.1, "whoosh", 1, .35), (s(10), "pop", 1, 900), (EIGHT_M, "impact", 1, None), (EIGHT_M + 0.05, "ding", .9, 1568),
       (s(11) + 0.1, "pop", .8, 800), (s(11) + 0.6, "pop", 1, 1000),
       (s(12) - 0.1, "whoosh", 1, .35), (s(12) + 0.2, "pop", 1, 900), (s(12) + 1.4, "thump", .9, None),
       (s(13), "whoosh", .8, .4), (s(13) + 1.6, "ding", .8, 1320),
       (s(14) - 0.1, "whoosh", 1, .35), (s(15) + 1.0, "pop", 1, 900), (s(15) + 1.8, "ding", .8, 1568),
       (s(16) + 1.4, "pop", 1, 1000), (s(16) + 2.6, "pop", 1, 1100),
       (s(17) - 0.1, "whoosh", 1, .35), (s(18), "pop", 1, 900),
       (s(19), "whoosh", .8, .4), (s(20), "whoosh", 1, .4), (s(20) + 0.6, "ding", .7, 1760)]
