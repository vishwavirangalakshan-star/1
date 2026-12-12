"""EP03: KFC UK chicken shortage (Feb 2018) and the "FCK" apology ad.
Sources: CNN Money (2018-02-23, 2018-03-01), CNBC (2018-02-23), The Star / Reuters (2018-02-24),
HuffPost UK (2018-02-23), Fortune (2018-02-23).
Timing: L[i] = start (s) of sentence i in the voice, VEND = end of speech. Scene code uses the global time T.
"""
import math
from tlm import *

TITLE = "චිකන් නැති චිකන් කඩේ – KFC එකේ FCK ad එක"

# sentence starts (filled from `build.py pauses` once the voice exists)
# 0 hook | 1 2018 England | 2 changed delivery co | 3 DHL | 4 system broke | 5 >half of 900 closed
# 6 called police | 7 not an emergency | 8 what did KFC do / no excuse | 9 full page ad | 10 empty bucket, letters, FCK
# 11 not ideal, apologised | 12 result: world shared | 13 problem -> marketing | 14 don't hide mistakes
# 15 honest + humour | 16 fast replies -> trust | 17 forgive? comment | 18 next story | 19 follow
L = [0.0, 2.34, 6.39, 9.17, 10.64, 13.75, 16.3, 19.30, 23.74, 27.2, 29.52, 35.33, 39.82, 43.07, 46.03, 49.20, 52.18, 55.57, 58.9, 62.76]
VEND = 63.32
FCK_AT = 33.49        # moment "F C K" is said


def s(i): return L[i]


# ---------- props ----------
def drumstick(ctx, x, y, sc, rot=0.0, a=1.0):
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    ctx.push_group()
    ctx.move_to(-20, 60); ctx.line_to(20, 60); ctx.line_to(14, 150); ctx.line_to(-14, 150); ctx.close_path()
    rgba(ctx, C["cream"]); ctx.fill()
    for bx in (-16, 16):
        ctx.arc(bx, 160, 18, 0, 6.283); ctx.fill()
    ctx.save(); ctx.scale(1, 1.15); ctx.arc(0, -20, 100, 0, 6.283); ctx.restore()
    rgba(ctx, (0.80, 0.47, 0.16)); ctx.fill()
    for (px, py, r) in [(-40, -50, 14), (20, -80, 11), (45, -10, 13), (-20, 20, 10), (-55, 5, 9), (10, -30, 8)]:
        ctx.arc(px, py, r, 0, 6.283); rgba(ctx, (0.92, 0.62, 0.25)); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()


def truck(ctx, x, y, sc, label):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -230, -150, 320, 200, 16); rgba(ctx, C["gold"]); ctx.fill()
    rrect(ctx, 90, -90, 130, 140, 20); rgba(ctx, C["maroonL"]); ctx.fill()
    rrect(ctx, 125, -70, 70, 55, 8); rgba(ctx, (0.55, 0.78, 0.80)); ctx.fill()
    for wx in (-150, 150):
        ctx.arc(wx, 60, 42, 0, 6.283); rgba(ctx, C["ink"]); ctx.fill()
        ctx.arc(wx, 60, 16, 0, 6.283); rgba(ctx, C["grey"]); ctx.fill()
    ctx.restore()
    text(ctx, label, x - 70 * sc, y - 50 * sc, 78 * sc, C["ink"])


def closed_sign(ctx, x, y, sc, swing=0.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(swing); ctx.scale(sc, sc)
    ctx.set_line_width(8); rgba(ctx, C["grey"])
    ctx.move_to(-110, -60); ctx.line_to(0, -150); ctx.line_to(110, -60); ctx.stroke()
    ctx.arc(0, -150, 12, 0, 6.283); ctx.fill()
    rrect(ctx, -230, -60, 460, 150, 24); rgba(ctx, C["maroon"]); ctx.fill()
    ctx.restore()
    ctx.save(); ctx.translate(x, y); ctx.rotate(swing)
    text(ctx, "CLOSED", 0, 15 * sc, 100 * sc, C["cream"])
    ctx.restore()


def bucket(ctx, x, y, sc, letters="KFC", a=1.0, rot=0.0):
    """Generic striped chicken bucket with three letters (not the real logo)."""
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    ctx.push_group()
    def body():
        ctx.move_to(-190, -200); ctx.line_to(190, -200); ctx.line_to(145, 220); ctx.line_to(-145, 220); ctx.close_path()
    body(); rgba(ctx, C["cream"]); ctx.fill()
    ctx.save(); body(); ctx.clip()
    for i in range(-4, 5):
        if i % 2 == 0: continue
        ctx.rectangle(i * 48 - 24, -210, 48, 440); rgba(ctx, C["mc"]); ctx.fill()
    ctx.restore()
    rrect(ctx, -205, -235, 410, 50, 20); rgba(ctx, C["cream"]); ctx.fill()
    ctx.save(); ctx.scale(1, 0.25); ctx.arc(0, -860, 185, 0, 6.283); ctx.restore()
    rgba(ctx, (0.25, 0.10, 0.08)); ctx.fill()          # empty inside
    rrect(ctx, -150, -60, 300, 150, 30); rgba(ctx, C["cream"]); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    text(ctx, letters, 0, 15 * sc, 120 * sc, C["mc"], a)
    ctx.restore()


def newspaper(ctx, x, y, sc, a=1.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -330, -430, 660, 860, 14); rgba(ctx, (0.93, 0.92, 0.88), a); ctx.fill()
    rgba(ctx, (0.75, 0.74, 0.70), a)
    for i in range(3):
        rrect(ctx, -290, 290 + i * 36, 580, 16, 8); ctx.fill()
    rrect(ctx, -300, -400, 600, 600, 10); rgba(ctx, C["mc"], a); ctx.fill()
    ctx.restore()


def police_phone(ctx, x, y, sc, T, ring):
    if sc <= 0: return
    sh = math.sin(T * 45) * 0.06 * ring
    phone(ctx, x, y, sc, rot=sh)
    ctx.save(); ctx.translate(x, y); ctx.rotate(sh)
    text(ctx, "POLICE", 0, -60 * sc, 70 * sc, C["ink"])
    ctx.arc(0, 70 * sc, 55 * sc, 0, 6.283); rgba(ctx, (0.25, 0.70, 0.35)); ctx.fill()
    ctx.restore()
    if ring > 0:
        ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(3):
            ph = (T * 1.6 + k / 3) % 1
            rgba(ctx, C["gold"], (1 - ph) * ring)
            for sd in (-1, 1):
                ctx.arc(x, y - 40 * sc, (150 + 120 * ph) * sc, -math.pi / 2 + sd * 0.9 - 0.35, -math.pi / 2 + sd * 0.9 + 0.35)
                ctx.stroke()


def share_burst(ctx, x, y, T, k):
    for i in range(8):
        ang = i * math.pi / 4 + T * 0.4
        r = 330 * eout(k)
        px, py = x + math.cos(ang) * r, y + math.sin(ang) * r
        ctx.arc(px, py, 46 * k, 0, 6.283); rgba(ctx, C["tealL"] if i % 2 else C["maroonL"], k); ctx.fill()
        # little share arrow
        ctx.save(); ctx.translate(px, py); ctx.rotate(ang)
        ctx.move_to(-14, 0); ctx.line_to(14, 0); ctx.move_to(4, -10); ctx.line_to(14, 0); ctx.line_to(4, 10)
        ctx.set_line_width(6); rgba(ctx, C["cream"], k); ctx.stroke(); ctx.restore()


def heart(ctx, x, y, sc, a=1.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.move_to(0, 60); ctx.curve_to(-140, -30, -70, -140, 0, -70); ctx.curve_to(70, -140, 140, -30, 0, 60)
    ctx.close_path(); rgba(ctx, C["maroonL"], a); ctx.fill()
    ctx.restore()


# ---------- scenes (T = global time) ----------
def S1(ctx, t, T, d):   # hook: a chicken shop with no chicken?  -> 2018, England
    shop(ctx, W / 2, 1080, 1.55 * pop(T, 0.05), "KFC", C["mc"])
    if T > 0.6:
        drumstick(ctx, W / 2 + 260 * eio(seg(T, 0.9, 1.8)) + 120, 1250 - 500 * eio(seg(T, 0.9, 1.8)),
                  0.8, rot=T * 3, a=1 - seg(T, 1.5, 1.9))
    text(ctx, "NO CHICKEN?", W / 2, 470, 140, C["gold"], seg(T, 0.2, 0.4), pop(T, 0.2), stroke=C["ink"], sw=12)
    pill_text(ctx, "2018  •  ENGLAND", W / 2, 660, 66, C["cream"], C["maroon"], seg(T, s(1), s(1) + 0.2), pop(T, s(1)))


def S2(ctx, t, T, d):   # changed delivery company -> DHL -> system broke -> more than half of 900 closed
    if T < s(5):
        k = eio(seg(T, s(2) + 0.2, s(3) + 0.6))
        truck(ctx, -300 + (W / 2 + 300) * k, 1050, 1.2, "")
        text(ctx, "NEW DELIVERY", W / 2, 470, 110, C["cream"], seg(T, s(2) + 0.1, s(2) + 0.3), pop(T, s(2) + 0.1))
        pill_text(ctx, "DHL", W / 2, 680, 96, C["ink"], C["gold"], seg(T, s(3), s(3) + 0.2), pop(T, s(3)), padx=50)
        if T > s(4):
            kk = seg(T, s(4) + 0.3, s(4) + 0.6)
            ctx.set_line_width(28); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgba(ctx, C["maroonL"], kk)
            ctx.move_to(W / 2 - 220, 870); ctx.line_to(W / 2 - 220 + 440 * kk, 870 + 360 * kk); ctx.stroke()
            ctx.move_to(W / 2 + 220, 870); ctx.line_to(W / 2 + 220 - 440 * kk, 870 + 360 * kk); ctx.stroke()
            text(ctx, "SYSTEM CRASHED", W / 2, 1380, 90, C["maroonL"], kk, pop(T, s(4) + 0.3), stroke=C["ink"], sw=8)
        return
    u = T - s(5)
    text(ctx, "900", W / 2, 520, 200, C["gold"], seg(u, 0.0, 0.2), pop(u, 0.0), stroke=C["ink"], sw=12)
    text(ctx, "RESTAURANTS", W / 2, 680, 80, C["cream"], seg(u, 0.1, 0.3))
    for i in range(6):
        cx, cy = 260 + (i % 3) * 280, 960 + (i // 3) * 330
        shop(ctx, cx, cy, 0.55 * pop(u, 0.1 + i * 0.08), "", C["mc"])
        if i < 4:
            closed_sign(ctx, cx, cy + 40, 0.42 * pop(u, 1.2 + i * 0.25), swing=math.sin(T * 3 + i) * 0.08)
    pill_text(ctx, "MORE THAN HALF CLOSED", W / 2, 1580, 58, C["cream"], C["maroon"], seg(u, 1.4, 1.6), pop(u, 1.4))


def S3(ctx, t, T, d):   # angry customers called the police -> "not an emergency"
    ring = seg(T, s(6) + 0.3, s(6) + 0.5) * (1 - seg(T, s(7), s(7) + 0.3))
    police_phone(ctx, W / 2, 1050, 1.3 * pop(T, s(6) + 0.1), T, ring)
    text(ctx, "THEY CALLED", W / 2, 440, 110, C["cream"], seg(T, s(6) + 0.1, s(6) + 0.3), pop(T, s(6) + 0.1))
    text(ctx, "THE POLICE!", W / 2, 580, 130, C["maroonL"], seg(T, s(6) + 0.6, s(6) + 0.8), pop(T, s(6) + 0.6), stroke=C["ink"], sw=10)
    pill_text(ctx, "NOT AN EMERGENCY", W / 2, 1460, 70, C["ink"], C["gold"], seg(T, s(7) + 0.6, s(7) + 0.8), pop(T, s(7) + 0.6))


def S4(ctx, t, T, d):   # no excuses -> full page ad -> empty bucket, KFC -> FCK -> "not ideal", sorry
    if T < s(9):
        text(ctx, "WHAT DID", W / 2, 700, 130, C["cream"], seg(T, s(8), s(8) + 0.2), pop(T, s(8)))
        text(ctx, "THEY DO?", W / 2, 860, 130, C["gold"], seg(T, s(8) + 0.3, s(8) + 0.5), pop(T, s(8) + 0.3), stroke=C["ink"], sw=10)
        pill_text(ctx, "NO EXCUSES", W / 2, 1150, 80, C["cream"], C["maroon"], seg(T, s(8) + 1.9, s(8) + 2.1), pop(T, s(8) + 1.9))
        return
    text(ctx, "FULL PAGE AD", W / 2, 390, 100, C["cream"], seg(T, s(9), s(9) + 0.2), pop(T, s(9)))
    newspaper(ctx, W / 2, 1060, 1.05 * pop(T, s(9) + 0.1))
    if T > s(10):
        swap = eio(seg(T, FCK_AT - 0.5, FCK_AT))
        letters = "KFC" if swap < 0.5 else "FCK"
        sq = abs(math.cos(swap * math.pi))
        ctx.save(); ctx.translate(W / 2, 1000); ctx.scale(max(sq, 0.02), 1); ctx.translate(-W / 2, -1000)
        bucket(ctx, W / 2, 1000, 1.05 * pop(T, s(10)), letters)
        ctx.restore()
        if T > FCK_AT:
            glow(ctx, W / 2, 1000, 500, C["gold"], 0.25 * seg(T, FCK_AT, FCK_AT + 0.4))
    pill_text(ctx, "NOT IDEAL. SORRY.", W / 2, 1600, 66, C["ink"], C["gold"], seg(T, s(11) + 1.6, s(11) + 1.8), pop(T, s(11) + 1.6))


def S5(ctx, t, T, d):   # the world shared it -> problem became marketing
    k = seg(T, s(12) + 1.2, s(12) + 2.0)
    share_burst(ctx, W / 2, 1000, T, k * (1 - 0.0))
    bucket(ctx, W / 2, 1000, 0.75 * pop(T, s(12)), "FCK")
    text(ctx, "THE WORLD", W / 2, 420, 120, C["cream"], seg(T, s(12) + 1.1, s(12) + 1.3), pop(T, s(12) + 1.1))
    text(ctx, "SHARED IT", W / 2, 560, 120, C["gold"], seg(T, s(12) + 1.8, s(12) + 2.0), pop(T, s(12) + 1.8), stroke=C["ink"], sw=10)
    if T > s(13):
        pill_text(ctx, "PROBLEM", 300, 1500, 64, C["cream"], C["maroon"], seg(T, s(13), s(13) + 0.2), pop(T, s(13)))
        text(ctx, "→", W / 2, 1500, 90, C["cream"], seg(T, s(13) + 0.6, s(13) + 0.8), font="Poppins", bold=True)
        pill_text(ctx, "MARKETING", 790, 1500, 64, C["ink"], C["gold"], seg(T, s(13) + 1.0, s(13) + 1.2), pop(T, s(13) + 1.0))


def S6(ctx, t, T, d):   # lesson: don't hide -> honest + humour -> fast replies = trust
    text(ctx, "MADE A MISTAKE?", W / 2, 440, 100, C["cream"], seg(T, s(14), s(14) + 0.2), pop(T, s(14)))
    text(ctx, "DON'T HIDE IT", W / 2, 590, 120, C["gold"], seg(T, s(14) + 1.0, s(14) + 1.2), pop(T, s(14) + 1.0), stroke=C["ink"], sw=10)
    items = [("HONEST", s(15) + 0.1), ("HUMOUR", s(15) + 1.2), ("FAST REPLIES", s(16) + 0.2)]
    for i, (lab, at) in enumerate(items):
        y = 850 + i * 210
        k = pop(T, at)
        if k > 0:
            rrect(ctx, W / 2 - 380, y - 70, 760, 140, 40); rgba(ctx, C["cream"], min(1, k)); ctx.fill()
            ctx.arc(W / 2 - 310, y, 32, 0, 6.283); rgba(ctx, C["maroon"], min(1, k)); ctx.fill()
            text(ctx, lab, W / 2 + 30, y, 70, C["teal"], min(1, k), k)
    if T > s(16) + 2.0:
        heart(ctx, W / 2 - 120, 1530, 0.8 * pop(T, s(16) + 2.0) * (1 + 0.06 * math.sin(T * 6)))
        text(ctx, "TRUST", W / 2 + 110, 1520, 100, C["gold"], seg(T, s(16) + 2.1, s(16) + 2.3), stroke=C["ink"], sw=8)


def S7(ctx, t, T, d):   # forgive them? comment -> next story -> follow / end card
    if T < s(18):
        a = 1 - seg(T, s(18) - 0.3, s(18))
        k = pop(T, s(17)) * a
        ctx.save(); ctx.translate(W / 2, 950); ctx.scale(max(k, 1e-3), max(k, 1e-3))
        rrect(ctx, -380, -230, 760, 400, 60); rgba(ctx, C["cream"]); ctx.fill()
        ctx.move_to(-180, 160); ctx.line_to(-260, 290); ctx.line_to(-60, 160); ctx.close_path(); ctx.fill()
        ctx.restore()
        if k > 0.05:
            text(ctx, "WOULD YOU", W / 2, 860, 84 * k, C["maroon"])
            text(ctx, "FORGIVE THEM?", W / 2, 970, 84 * k, C["maroon"])
        pill_text(ctx, "COMMENT", W / 2, 470, 80, C["cream"], C["maroon"], seg(T, s(17) + 2.4, s(17) + 2.6) * a, pop(T, s(17) + 2.4))
        return
    if T < s(19):
        a = 1 - seg(T, s(19) - 0.3, s(19))
        text(ctx, "NEXT STORY", W / 2, 470, 90, C["gold"], seg(T, s(18), s(18) + 0.2) * a, pop(T, s(18)))
        ctx.save(); ctx.translate(W / 2, 950); k = pop(T, s(18) + 0.2) * a; ctx.scale(max(k, 1e-3), max(k, 1e-3))
        rrect(ctx, -420, -230, 840, 460, 50); rgba(ctx, C["ink"], 0.85); ctx.fill()
        ctx.restore()
        text(ctx, "YOUR NAME", W / 2, 880, 100, C["cream"], seg(T, s(18) + 0.4, s(18) + 0.6) * a)
        text(ctx, "ON A BOTTLE?", W / 2, 1020, 100, C["gold"], seg(T, s(18) + 0.9, s(18) + 1.1) * a, pop(T, s(18) + 0.9))
        return
    end_card(ctx, T - s(19), T)


def THUMB(ctx):
    """Post cover / thumbnail (1080x1920)."""
    bg(ctx, 3.0)
    glow(ctx, W / 2, 1060, 560, C["gold"], 0.28)
    pill_text(ctx, "BUSINESS KATHA  •  EP 03", W / 2, 330, 48, C["cream"], C["maroon"], padx=40)
    text(ctx, "A CHICKEN SHOP", W / 2, 500, 120, C["cream"], stroke=C["ink"], sw=10)
    text(ctx, "WITH NO CHICKEN", W / 2, 650, 120, C["gold"], stroke=C["ink"], sw=12)
    bucket(ctx, W / 2, 1110, 1.15, "FCK", rot=-0.06)
    drumstick(ctx, 220, 1380, 0.75, rot=-0.6, a=0.9)
    closed_sign(ctx, 820, 1400, 0.6, swing=0.12)
    pill_text(ctx, "THE BEST APOLOGY EVER", W / 2, 1600, 56, C["ink"], C["gold"], padx=40)


def _scenes():
    cuts = [0.0, s(2), s(6), s(8), s(12), s(14), s(17)]
    names = [("s1", S1), ("s2", S2), ("s3", S3), ("s4", S4), ("s5", S5), ("s6", S6), ("s7", S7)]
    end = s(19) + 4.4
    out = []
    for i, (n, f) in enumerate(names):
        a = cuts[i] - (0.15 if i else 0)
        b = (cuts[i + 1] - 0.15) if i + 1 < len(cuts) else max(end, VEND + 1.6)
        out.append((n, f, round(b - a, 3)))
    return out


SCENES = _scenes()

SFX = [(0.05, "whoosh", 1, .35), (0.25, "pop", 1, 900), (1.0, "boing", .8, None),
       (s(1), "pop", 1, 1100),
       (s(2) - 0.1, "whoosh", 1, .35), (s(3), "pop", 1, 1000), (s(4) + 0.3, "impact", .9, None),
       (s(5) - 0.1, "whoosh", .8, .4), (s(5), "pop", 1, 800), (s(5) + 1.2, "pop", .8, 600), (s(5) + 1.4, "ding", .7, 1320),
       (s(6) - 0.1, "whoosh", 1, .35), (s(6) + 0.6, "impact", .8, None), (s(7) + 0.6, "pop", 1, 900),
       (s(8) - 0.1, "whoosh", 1, .35), (s(8) + 1.9, "pop", 1, 1000),
       (s(9), "whoosh", .8, .45), (s(10), "pop", 1, 800), (FCK_AT, "impact", 1, None), (FCK_AT + 0.05, "ding", .9, 1568),
       (s(11) + 1.6, "pop", 1, 1100),
       (s(12) - 0.1, "whoosh", 1, .35), (s(12) + 1.8, "ding", .8, 1320), (s(13) + 1.0, "pop", 1, 1000),
       (s(14) - 0.1, "whoosh", 1, .35), (s(15) + 0.1, "pop", 1, 900), (s(15) + 1.2, "pop", 1, 1000), (s(16) + 0.2, "pop", 1, 1100),
       (s(16) + 2.1, "ding", .8, 1568),
       (s(17) - 0.1, "whoosh", 1, .35), (s(17) + 2.4, "pop", 1, 900),
       (s(18), "whoosh", .8, .4), (s(19), "whoosh", 1, .4), (s(19) + 0.6, "ding", .7, 1760)]
