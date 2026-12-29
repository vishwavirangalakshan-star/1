"""EP13: Starbucks - why the barista writes your name on the cup.
Sources: Starbucks Stories "On a first-name basis" (about.starbucks.com/history/on-a-first-name-basis: Sharpie order
marking by the mid-1990s; 2012 name tags + writing customers' names on cups became the standard; "creative" spellings
are "a small price to pay" for the connection); Mashed 8 Jun 2023 (practice became standard in 2012, aim a connection
between baristas and customers); The Drum 25 Apr 2025 (Brian Niccol's comeback plan: "Sharpies, smiley faces").
Timing: L[i] = start (s) of beat i in the voice, VEND = end of speech. Scene code uses the global time T.
"""
import math
from tlm import *
from ep08_dominos_turnaround import xmark, check, bubble, chat_phone, tv
from ep06_ikea_effect import heart
from ep07_spotify_wrapped import clock

TITLE = "Starbucks cup එකේ ඔයාගේ නම ලියන්නේ ඇයි?"

# 0 why write your name | 1 not just the order | 2 mid-90s, orders, Sharpie | 3 2012 decision | 4 name tags
# 5 every customer's name on cup, standard | 6 purpose? | 7 barista + customer like friends | 8 misspelled
# 9 Starbucks: creative spelling, small price for connection | 10 new CEO Brian Niccol comeback plan
# 11 Sharpies & smiley faces | 12 handwritten note on cup | 13 lesson | 14 more than a big ad
# 15 personal touch stays | 16 message -> use name, reply fast | 17 AI automation, even at midnight
# 18 ever got a misspelled cup? | 19 comment | 20 next story Dove | 21 follow
L = [0.0, 3.90, 6.66, 13.74, 17.31, 19.12, 23.25, 24.08, 27.94, 31.05, 37.09, 43.35, 45.85, 48.48, 49.80,
     51.66, 55.18, 59.70, 62.71, 66.51, 67.68, 71.88]
VEND = 72.47


def s(i): return L[i]


# ---------- props ----------
def cup(ctx, x, y, sc, name="", k=1.0, a=1.0, rot=0.0, smile=0.0, note=0.0, ncol=None):
    """Generic takeaway coffee cup (no logo). name is hand-written on with k (0..1) write-on progress."""
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    # body (tapered)
    ctx.move_to(-150, -230); ctx.line_to(150, -230); ctx.line_to(115, 250); ctx.line_to(-115, 250); ctx.close_path()
    rgba(ctx, C["cream"], a); ctx.fill()
    # sleeve
    ctx.move_to(-141, -40); ctx.line_to(141, -40); ctx.line_to(128, 130); ctx.line_to(-128, 130); ctx.close_path()
    rgba(ctx, C["teal"], a); ctx.fill()
    # lid
    rrect(ctx, -168, -290, 336, 66, 22); rgba(ctx, (0.92, 0.90, 0.86), a); ctx.fill()
    rrect(ctx, -130, -318, 260, 40, 16); ctx.fill()
    ctx.restore()
    if name and k > 0:
        ctx.save(); ctx.translate(x, y); ctx.rotate(rot - 0.06)
        fs = 78 * sc
        tw = text_w(ctx, name, fs, font="Poppins", bold=True)
        if tw > 250 * sc:
            fs *= 250 * sc / tw; tw = 250 * sc
        ctx.rectangle(-tw / 2 - 10, -200 * sc, (tw + 20) * k, 160 * sc); ctx.clip()
        text(ctx, name, 0, -125 * sc, fs, ncol or C["ink"], a, font="Poppins", bold=True)
        ctx.restore()
    if smile > 0:
        smiley(ctx, x + 60 * sc * math.cos(rot), y + 195 * sc, 0.32 * sc, smile, a)
    if note > 0:
        ctx.save(); ctx.translate(x, y); ctx.rotate(rot + 0.05)
        ctx.set_line_width(9 * sc); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgba(ctx, C["ink"], a)
        n = int(30 * note)
        for j in range(min(n, 22)):
            px = -95 + j * 4.2
            py = 190 + 10 * math.sin(j * 0.9)
            (ctx.move_to if j == 0 else ctx.line_to)(px * sc, py * sc)
        if n > 1: ctx.stroke()
        ctx.new_path(); ctx.restore()


def smiley(ctx, x, y, sc, k=1.0, a=1.0):
    if sc <= 0 or k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc * k, sc * k)
    ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgba(ctx, C["ink"], a)
    ctx.arc(0, 0, 90, 0, 6.283); ctx.stroke()
    ctx.arc(-32, -25, 12, 0, 6.283); ctx.fill()
    ctx.arc(32, -25, 12, 0, 6.283); ctx.fill()
    ctx.arc(0, 5, 50, 0.4, math.pi - 0.4); ctx.stroke()
    ctx.restore()


def marker(ctx, x, y, sc, rot=-0.6, a=1.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    rrect(ctx, -40, -230, 80, 360, 30); rgba(ctx, C["ink"], a); ctx.fill()
    rrect(ctx, -44, -260, 88, 120, 30); rgba(ctx, C["grey"], a); ctx.fill()
    ctx.move_to(-28, 130); ctx.line_to(28, 130); ctx.line_to(8, 200); ctx.line_to(-8, 200); ctx.close_path()
    rgba(ctx, C["ink"], a); ctx.fill()
    rrect(ctx, -40, -40, 80, 40, 6); rgba(ctx, C["cream"], a); ctx.fill()
    ctx.restore()


def tagged(ctx, x, y, s_, col, T, tag="", a=1.0):
    """person() with a small cream name tag on the chest."""
    person(ctx, x, y, s_, col, T)
    if tag and s_ > 0:
        rrect(ctx, x - 24 * s_, y - 40 * s_, 48 * s_, 22 * s_, 5 * s_); rgba(ctx, C["cream"], a); ctx.fill()
        text(ctx, tag, x, y - 29 * s_, 13 * s_, C["ink"], a, font="Poppins", bold=True)


def apron(ctx, x, y, s_, T):
    """Barista: person with a teal apron and name tag."""
    person(ctx, x, y, s_, C["cream"], T)
    rrect(ctx, x - 28 * s_, y - 30 * s_, 56 * s_, 78 * s_, 10 * s_); rgba(ctx, C["teal"]); ctx.fill()
    rrect(ctx, x - 18 * s_, y - 22 * s_, 36 * s_, 14 * s_, 4 * s_); rgba(ctx, C["cream"]); ctx.fill()


# ---------- scenes ----------
def S1(ctx, t, T, d):   # why does the barista write your name? not just the order
    cup(ctx, W / 2, 1150, 1.35 * pop(T, 0.15), "YOUR NAME", seg(T, 1.2, 2.4))
    marker(ctx, W / 2 + 300 - 220 * seg(T, 1.2, 2.4), 930, 0.8 * pop(T, 0.9) * (1 - seg(T, 2.6, 2.9)))
    qmark(ctx, W / 2 + 330, 560, 1.6 * pop(T, 2.3), seg(T, 2.3, 2.5))
    text(ctx, "WHY?", W / 2 - 120, 520, 170, C["gold"], seg(T, 2.3, 2.5), pop(T, 2.3), stroke=C["ink"], sw=12)
    if T > s(1):
        pill_text(ctx, "ORDER", W / 2, 1600, 80, C["ink"], C["gold"], seg(T, s(1) + 0.3, s(1) + 0.5), pop(T, s(1) + 0.3))
        k = seg(T, s(1) + 1.2, s(1) + 1.6)
        if k > 0:
            ctx.set_line_width(14); rgba(ctx, C["maroonL"])
            ctx.move_to(W / 2 - 160, 1600); ctx.line_to(W / 2 - 160 + 320 * k, 1600); ctx.stroke()


def S2(ctx, t, T, d):   # mid-1990s: many orders, baristas marked cups with a Sharpie
    text(ctx, "1990s", W / 2, 440, 170, C["gold"], seg(T, s(2), s(2) + 0.2), pop(T, s(2)), stroke=C["ink"], sw=12)
    for i in range(5):
        cup(ctx, 180 + i * 180, 900, 0.5 * pop(T, s(2) + 1.6 + i * 0.12), rot=(i - 2) * 0.04)
    pill_text(ctx, "ORDERS", W / 2, 640, 72, C["cream"], C["maroon"], seg(T, s(2) + 1.8, s(2) + 2.0), pop(T, s(2) + 1.8))
    if T > s(2) + 3.8:
        cup(ctx, W / 2 - 120, 1290, 0.85 * pop(T, s(2) + 3.8), "LATTE", seg(T, s(2) + 5.0, s(2) + 6.0), ncol=C["maroon"])
        mk = pop(T, s(2) + 4.0)
        marker(ctx, W / 2 + 230 - 150 * seg(T, s(2) + 5.0, s(2) + 6.0), 1200, 0.9 * mk)
        text(ctx, "SHARPIE", W / 2, 1630, 120, C["gold"], seg(T, s(2) + 4.0, s(2) + 4.2), pop(T, s(2) + 4.0), stroke=C["ink"], sw=10)


def S3(ctx, t, T, d):   # 2012: name tags, every customer's name on the cup, standard; purpose: like friends
    if T < s(5):
        glow(ctx, W / 2, 470, 340, C["gold"], 0.3 * seg(T, s(3) + 0.3, s(3) + 0.6))
        text(ctx, "2012", W / 2, 470, 200, C["gold"], seg(T, s(3) + 0.3, s(3) + 0.5), pop(T, s(3) + 0.3), stroke=C["ink"], sw=14)
        if T > s(4) - 0.2:
            apron(ctx, W / 2, 1180, 3.2 * pop(T, s(4) - 0.2), T)
            k = pop(T, s(4) + 0.4)
            if k > 0:
                ctx.save(); ctx.translate(W / 2, 1180 - 15 * 3.2); ctx.scale(k, k)
                rrect(ctx, -110, -40, 220, 80, 14); rgba(ctx, C["cream"]); ctx.fill()
                ctx.set_line_width(6); rgba(ctx, C["gold"]); rrect(ctx, -110, -40, 220, 80, 14); ctx.stroke()
                text(ctx, "HELLO", 0, 0, 44, C["maroon"], font="Poppins", bold=True)
                ctx.restore()
            text(ctx, "NAME TAGS", W / 2, 1640, 130, C["gold"], seg(T, s(4) + 0.4, s(4) + 0.6), pop(T, s(4) + 0.4), stroke=C["ink"], sw=10)
        return
    if T < s(6):
        names = ["NIMAL", "DILINI", "KASUN"]
        for i, n in enumerate(names):
            x = 250 + i * 290
            person(ctx, x, 1450, 1.6 * pop(T, s(5) + i * 0.15), [C["tealL"], C["maroonL"], C["gold"]][i], T)
            cup(ctx, x, 950, 0.62 * pop(T, s(5) + 0.6 + i * 0.2), n, seg(T, s(5) + 0.9 + i * 0.4, s(5) + 1.5 + i * 0.4))
        pill_text(ctx, "CUSTOMER", W / 2, 470, 80, C["cream"], C["maroon"], seg(T, s(5), s(5) + 0.2), pop(T, s(5)))
        check(ctx, W / 2, 1700, 0.7, seg(T, s(5) + 2.6, s(5) + 3.0))
        return
    qmark(ctx, W / 2, 500, 1.4 * pop(T, s(6)), seg(T, s(6), s(6) + 0.2) * (1 - seg(T, s(7) + 0.5, s(7) + 0.8)))
    apron(ctx, W / 2 - 230, 1200, 3.0 * pop(T, s(7)), T)
    person(ctx, W / 2 + 230, 1200, 3.0 * pop(T, s(7) + 0.2), C["maroonL"], T, face=-1)
    pill_text(ctx, "BARISTA", W / 2 - 230, 1560, 58, C["cream"], C["teal"], seg(T, s(7) + 0.2, s(7) + 0.4), pop(T, s(7) + 0.2))
    pill_text(ctx, "CUSTOMER", W / 2 + 230, 1560, 58, C["ink"], C["gold"], seg(T, s(7) + 0.8, s(7) + 1.0), pop(T, s(7) + 0.8))
    hb = 1 + 0.06 * math.sin(T * 6)
    heart(ctx, W / 2, 860, 0.9 * pop(T, s(7) + 2.0) * hb)


def S4(ctx, t, T, d):   # names get misspelled; Starbucks: "creative" spelling, a small price for the connection
    if T < s(9):
        cup(ctx, W / 2, 1120, 1.35 * pop(T, s(8)), "KASOON", seg(T, s(8) + 0.5, s(8) + 1.4))
        text(ctx, "KASUN", W / 2, 470, 140, C["cream"], seg(T, s(8) + 0.2, s(8) + 0.4), pop(T, s(8) + 0.2), stroke=C["ink"], sw=10)
        xmark(ctx, W / 2 + 330, 900, 0.6, seg(T, s(8) + 1.6, s(8) + 2.0))
        return
    cup(ctx, W / 2, 1100, 1.15 * pop(T, s(9)), "KASOON", 1.0)
    for i in range(6):
        ang = T * 0.7 + i * 1.047
        r = 470 * pop(T, s(9) + 2.8)
        if r > 0:
            text(ctx, "*", W / 2 + r * math.cos(ang), 1000 + r * 0.8 * math.sin(ang), 90, C["gold"])
    text(ctx, "CREATIVE", W / 2, 420, 140, C["gold"], seg(T, s(9) + 2.8, s(9) + 3.0), pop(T, s(9) + 2.8), stroke=C["ink"], sw=12)
    text(ctx, "SPELLING", W / 2, 570, 120, C["cream"], seg(T, s(9) + 3.2, s(9) + 3.4), pop(T, s(9) + 3.2), stroke=C["ink"], sw=10)
    heart(ctx, W / 2, 1560, 0.5 * pop(T, s(9) + 4.5))
    pill_text(ctx, "CONNECTION", W / 2, 1720, 70, C["cream"], C["maroon"], seg(T, s(9) + 4.5, s(9) + 4.7), pop(T, s(9) + 4.5))


def S5(ctx, t, T, d):   # new CEO Brian Niccol's comeback plan: Sharpies, smiley faces, a hand-written note
    if T < s(11):
        pill_text(ctx, "NEW CEO", W / 2, 440, 90, C["ink"], C["gold"], seg(T, s(10) + 0.4, s(10) + 0.6), pop(T, s(10) + 0.4))
        text(ctx, "BRIAN NICCOL", W / 2, 600, 120, C["cream"], seg(T, s(10) + 1.1, s(10) + 1.3), pop(T, s(10) + 1.1), stroke=C["ink"], sw=10)
        shop(ctx, W / 2, 1250, 1.5 * pop(T, s(10) + 2.9), "COFFEE", C["teal"])
        k = seg(T, s(10) + 3.4, s(10) + 5.0)
        if k > 0:
            ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgba(ctx, C["gold"])
            ctx.move_to(W / 2 - 330, 1720); ctx.line_to(W / 2 - 330 + 660 * eout(k), 1720 - 160 * eout(k)); ctx.stroke()
        return
    cup(ctx, W / 2, 1140, 1.3 * pop(T, s(11) - 0.1), "PRIYA", 1.0, smile=pop(T, s(11) + 1.0), note=seg(T, s(12), s(12) + 1.4))
    marker(ctx, W / 2 + 340, 900, 0.7 * pop(T, s(11)), rot=-0.4)
    text(ctx, "SHARPIES", W / 2, 420, 130, C["gold"], seg(T, s(11), s(11) + 0.2), pop(T, s(11)), stroke=C["ink"], sw=10)
    pill_text(ctx, "SMILEY FACES", W / 2, 580, 70, C["cream"], C["maroon"], seg(T, s(11) + 1.0, s(11) + 1.2), pop(T, s(11) + 1.0))
    if T > s(12):
        glow(ctx, W / 2, 1650, 360, C["gold"], 0.3 * seg(T, s(12), s(12) + 0.3))
        text(ctx, "NOTE", W / 2, 1650, 140, C["gold"], seg(T, s(12) + 0.2, s(12) + 0.35), pop(T, s(12) + 0.2), stroke=C["ink"], sw=12)


def S6(ctx, t, T, d):   # lesson: small personal touch beats a big ad; reply with the name, fast; AI automation
    text(ctx, "LESSON", W / 2, 400, 110, C["gold"], seg(T, s(13), s(13) + 0.2), pop(T, s(13)), stroke=C["ink"], sw=8)
    if T < s(16):
        a = 1 - 0.7 * seg(T, s(15), s(15) + 0.5)
        tv(ctx, W / 2 - 220, 900, 0.9 * pop(T, s(14)), a)
        text(ctx, "AD", W / 2 - 220, 880, 110, C["cream"], seg(T, s(14) + 0.2, s(14) + 0.4) * a, pop(T, s(14) + 0.2))
        cup(ctx, W / 2 + 250, 950, 0.75 * pop(T, s(15)), "YOU", 1.0)
        heart(ctx, W / 2 + 250, 640, 0.45 * pop(T, s(15) + 0.6))
        glow(ctx, W / 2, 1500, 400, C["gold"], 0.3 * seg(T, s(15) + 1.0, s(15) + 1.3))
        text(ctx, "PERSONAL", W / 2, 1450, 130, C["gold"], seg(T, s(15) + 1.0, s(15) + 1.2), pop(T, s(15) + 1.0), stroke=C["ink"], sw=10)
        text(ctx, "TOUCH", W / 2, 1600, 130, C["cream"], seg(T, s(15) + 1.3, s(15) + 1.5), pop(T, s(15) + 1.3), stroke=C["ink"], sw=10)
        return
    if T < s(17):
        chat_phone(ctx, W / 2, 1000, 1.4 * pop(T, s(16)), T, s(16))
        pill_text(ctx, "HI NIMAL!", W / 2 + 40, 1000 - 40 * 1.4, 46, C["ink"], C["gold"], seg(T, s(16) + 1.6, s(16) + 1.8), pop(T, s(16) + 1.6))
        pill_text(ctx, "MESSAGE", W / 2, 560, 70, C["cream"], C["maroon"], seg(T, s(16) + 0.2, s(16) + 0.4), pop(T, s(16) + 0.2))
        text(ctx, "REPLY", W / 2, 1560, 140, C["gold"], seg(T, s(16) + 2.8, s(16) + 3.0), pop(T, s(16) + 2.8), stroke=C["ink"], sw=12)
        return
    clock(ctx, W / 2 - 230, 960, 1.3 * pop(T, s(17) + 0.3), T)
    chat_phone(ctx, W / 2 + 230, 980, 1.0 * pop(T, s(17) + 0.6), T, s(17) + 0.6)
    glow(ctx, W / 2, 1500, 400, C["gold"], 0.3 * seg(T, s(17), s(17) + 0.3))
    text(ctx, "AI", W / 2, 1420, 160, C["gold"], seg(T, s(17), s(17) + 0.15), pop(T, s(17)), stroke=C["ink"], sw=12)
    text(ctx, "AUTOMATION", W / 2, 1590, 110, C["cream"], seg(T, s(17) + 0.4, s(17) + 0.6), pop(T, s(17) + 0.4), stroke=C["ink"], sw=10)


def S7(ctx, t, T, d):   # ever got a misspelled cup? comment -> next story Dove -> follow
    if T < s(20):
        a = 1 - seg(T, s(20) - 0.3, s(20))
        cup(ctx, W / 2, 1100, 1.2 * pop(T, s(18)) * a, "KASOON", 1.0)
        qmark(ctx, W / 2 + 300, 700, 1.4 * pop(T, s(18) + 0.6), a)
        pill_text(ctx, "COMMENT", W / 2, 470, 80, C["cream"], C["maroon"], seg(T, s(19), s(19) + 0.2) * a, pop(T, s(19)))
        return
    if T < s(21):
        a = 1 - seg(T, s(21) - 0.3, s(21))
        text(ctx, "NEXT STORY", W / 2, 470, 90, C["gold"], seg(T, s(20), s(20) + 0.2) * a, pop(T, s(20)))
        k = pop(T, s(20) + 0.6) * a
        if k > 0.02:
            ctx.save(); ctx.translate(W / 2, 1000); ctx.scale(k, k)
            rrect(ctx, -260, -330, 520, 660, 16); rgba(ctx, C["cream"]); ctx.fill()
            ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgba(ctx, C["grey"])
            ctx.save(); ctx.scale(1, 1.3); ctx.arc(0, -40, 150, 0, 6.283); ctx.restore(); ctx.stroke()
            for sx in (-1, 1):
                ctx.arc(sx * 55, -80, 16, 0, 6.283); ctx.stroke()
            ctx.arc(0, 30, 60, 0.5, math.pi - 0.5); ctx.stroke()
            ctx.restore()
            # tear
            ty = 1000 - 60 + 120 * seg((T - s(20)) % 1.6, 0.2, 1.4)
            ctx.save(); ctx.translate(W / 2 - 55 * k, ty); ctx.scale(k, k)
            ctx.move_to(0, -30); ctx.curve_to(18, -5, 22, 10, 0, 22); ctx.curve_to(-22, 10, -18, -5, 0, -30)
            rgba(ctx, C["tealL"]); ctx.fill(); ctx.restore()
        pill_text(ctx, "DOVE", W / 2, 1460, 90, C["ink"], C["gold"], seg(T, s(20) + 2.0, s(20) + 2.2) * a, pop(T, s(20) + 2.0), padx=50)
        return
    end_card(ctx, T - s(21), T)


def THUMB(ctx):
    bg(ctx, 3.0)
    glow(ctx, W / 2, 1050, 560, C["gold"], 0.2)
    pill_text(ctx, "BUSINESS KATHA  •  EP 13", W / 2, 330, 48, C["cream"], C["maroon"], padx=40)
    text(ctx, "WHY YOUR NAME", W / 2, 500, 130, C["cream"], stroke=C["ink"], sw=10)
    text(ctx, "ON THE CUP?", W / 2, 650, 150, C["gold"], stroke=C["ink"], sw=12)
    cup(ctx, W / 2 - 40, 1190, 1.2, "YOUR NAME", 1.0, smile=1.0)
    marker(ctx, W / 2 + 330, 1000, 0.7, rot=-0.4)
    pill_text(ctx, "STARBUCKS", W / 2, 1610, 64, C["ink"], C["gold"], padx=44)


def _scenes():
    cuts = [0.0, s(2), s(3), s(8), s(10), s(13), s(18)]
    names = [("s1", S1), ("s2", S2), ("s3", S3), ("s4", S4), ("s5", S5), ("s6", S6), ("s7", S7)]
    end = s(21) + 4.0
    out = []
    for i, (n, f) in enumerate(names):
        a = cuts[i] - (0.15 if i else 0)
        b = (cuts[i + 1] - 0.15) if i + 1 < len(cuts) else max(end, VEND + 1.6)
        out.append((n, f, round(b - a, 3)))
    return out


SCENES = _scenes()

SFX = [(0.05, "whoosh", 1, .35), (0.15, "pop", 1, 900), (1.2, "whoosh", .5, .5), (2.3, "impact", .9, None), (2.35, "ding", .8, 1320),
       (s(1) + 0.3, "pop", .9, 1000), (s(1) + 1.2, "thump", .8, None),
       (s(2) - 0.1, "whoosh", 1, .35), (s(2), "pop", 1, 900), (s(2) + 1.6, "pop", .8, 1000), (s(2) + 1.8, "ding", .7, 1320),
       (s(2) + 3.8, "pop", 1, 900), (s(2) + 4.0, "ding", .8, 1568), (s(2) + 5.0, "whoosh", .5, .5),
       (s(3) - 0.1, "whoosh", 1, .35), (s(3) + 0.3, "impact", 1, None), (s(3) + 0.35, "ding", .9, 1568),
       (s(4) - 0.2, "pop", 1, 900), (s(4) + 0.4, "ding", .8, 1320),
       (s(5), "whoosh", .8, .4), (s(5), "pop", .9, 900), (s(5) + 0.6, "pop", .8, 1000), (s(5) + 2.6, "ding", .8, 1760),
       (s(6), "pop", .9, 1100), (s(7), "pop", .9, 900), (s(7) + 0.8, "pop", .9, 1000), (s(7) + 2.0, "ding", .8, 1568),
       (s(8) - 0.1, "whoosh", 1, .35), (s(8) + 0.2, "pop", 1, 900), (s(8) + 1.6, "thump", .9, None),
       (s(9), "whoosh", .7, .4), (s(9) + 2.8, "impact", .9, None), (s(9) + 2.85, "ding", .8, 1568), (s(9) + 4.5, "pop", .9, 1000),
       (s(10) - 0.1, "whoosh", 1, .35), (s(10) + 0.4, "pop", 1, 900), (s(10) + 1.1, "ding", .8, 1320),
       (s(10) + 2.9, "pop", .9, 900), (s(10) + 3.4, "whoosh", .7, .4),
       (s(11) - 0.1, "whoosh", .8, .4), (s(11), "impact", .9, None), (s(11) + 1.0, "pop", 1, 1100), (s(12) + 0.2, "ding", .9, 1760),
       (s(13) - 0.1, "whoosh", 1, .35), (s(13), "pop", 1, 900), (s(14), "pop", .8, 900), (s(15), "pop", .9, 1000),
       (s(15) + 1.0, "ding", .9, 1568),
       (s(16), "whoosh", .7, .4), (s(16) + 0.2, "pop", .9, 900), (s(16) + 1.6, "pop", .9, 1100), (s(16) + 2.8, "ding", .8, 1320),
       (s(17), "whoosh", .8, .4), (s(17), "impact", 1, None), (s(17) + 0.05, "ding", .9, 1760),
       (s(18) - 0.1, "whoosh", 1, .35), (s(18), "pop", 1, 900), (s(19), "pop", 1, 1000),
       (s(20), "whoosh", .8, .4), (s(20) + 0.6, "pop", .9, 900), (s(20) + 2.0, "pop", .9, 1000),
       (s(21), "whoosh", 1, .4), (s(21) + 0.6, "ding", .7, 1760)]
