"""EP07: Spotify Wrapped - customers share your ad for free.
Sources: Spotify newsroom "A decade of Wrapped" (Year in Music renamed Wrapped in 2016);
Wikipedia "Spotify Wrapped" (yearly since 2016, built to be shared on social media);
TechCrunch / Music Week / Fast Company, 4 Dec 2025: Wrapped 2025 had 200M+ engaged users and
500M+ shares in its first 24 hours.
Timing: L[i] = start (s) of sentence i in the voice, VEND = end of speech. Scene code uses the global time T.
"""
import math
from tlm import *

TITLE = "Customers ලා ඔයාගේ ad එක නොමිලේ share කරන්නේ කොහොමද? – Spotify Wrapped"

# 0 hook | 1 spotify every year | 2 2016 december | 3 songs, top artists | 4 colorful stories | 5 called...
# 6 easy to share | 7 instagram whatsapp | 8 one click | 9 result? | 10 2025, 24h | 11 200M | 12 500M shares
# 13 spotify name on every post | 14 nobody thinks ad | 15 customer's own story | 16 lesson | 17 give something to share
# 18 salon before-after | 19 gym results | 20 your name small | 21 shared yours? | 22 comment | 23 next story | 24 follow
L = [0.0, 5.20, 7.73, 10.43, 13.53, 15.75, 19.72, 23.09, 25.45, 26.35, 27.78, 31.24, 33.13, 35.10, 37.53, 39.85,
     43.30, 44.91, 50.41, 52.36, 54.03, 56.78, 58.24, 59.21, 63.26]
VEND = 63.89
WRAPPED = 17.63     # "Spotify Wrapped" spoken after a pause


def s(i): return L[i]


SP = (0.12, 0.78, 0.38)        # generic music-app green (no logo)
CARDS = [(0.82, 0.20, 0.34), (0.99, 0.75, 0.22), (0.20, 0.66, 0.59), (0.45, 0.30, 0.80)]


# ---------- props ----------
def ad_card(ctx, x, y, sc, a=1.0):
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -230, -150, 460, 300, 28); rgba(ctx, C["cream"], a); ctx.fill()
    rrect(ctx, -190, -110, 170, 220, 16); rgba(ctx, C["maroonL"], a); ctx.fill()
    for i in range(3):
        rrect(ctx, 10, -100 + i * 70, 170 - i * 40, 36, 12); rgba(ctx, C["grey"], a); ctx.fill()
    ctx.restore()
    text(ctx, "AD", x - 105 * sc, y + 10 * sc, 90 * sc, C["cream"], a)


def share_icon(ctx, x, y, sc, a=1.0, col=None):
    if sc <= 0 or a <= 0: return
    col = col or C["gold"]
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    pts = [(-40, 0), (40, -45), (40, 45)]
    ctx.set_line_width(14); rgba(ctx, col, a)
    ctx.move_to(*pts[1]); ctx.line_to(*pts[0]); ctx.line_to(*pts[2]); ctx.stroke()
    for p in pts:
        ctx.arc(p[0], p[1], 26, 0, 6.283); ctx.fill()
    ctx.restore()


def story(ctx, x, y, sc, col, kind=0, a=1.0):
    """A colourful year-in-review story card (inside a phone)."""
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.push_group()
    rrect(ctx, -100, -200, 200, 400, 22); rgba(ctx, col); ctx.fill()
    ctx.arc(60, -120, 70, 0, 6.283); rgba(ctx, (1, 1, 1), 0.18); ctx.fill()
    ctx.arc(-70, 140, 90, 0, 6.283); rgba(ctx, C["ink"], 0.12); ctx.fill()
    if kind == 0:     # top songs list
        for i in range(4):
            ctx.arc(-55, -90 + i * 70, 22, 0, 6.283); rgba(ctx, C["cream"]); ctx.fill()
            rrect(ctx, -20, -102 + i * 70, 100 - i * 12, 24, 10); ctx.fill()
    elif kind == 1:   # artist circle
        ctx.arc(0, -40, 70, 0, 6.283); rgba(ctx, C["cream"]); ctx.fill()
        ctx.arc(0, -55, 26, 0, 6.283); rgba(ctx, col); ctx.fill()
        rrect(ctx, -60, 60, 120, 26, 10); rgba(ctx, C["cream"]); ctx.fill()
    else:             # big number
        rrect(ctx, -70, -60, 140, 90, 16); rgba(ctx, C["cream"]); ctx.fill()
        rrect(ctx, -60, 60, 120, 22, 10); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()


def story_phone(ctx, x, y, sc, T, k0, rot=0.0):
    if sc <= 0: return
    phone(ctx, x, y, sc, rot)
    i = int(max(0, T - k0) / 1.1) % 3
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    story(ctx, 0, 0, sc * 0.98, CARDS[i], kind=i)
    # progress bars
    for b in range(3):
        rrect(ctx, (-90 + b * 62) * sc, -188 * sc, 56 * sc, 6 * sc, 3 * sc)
        rgba(ctx, C["cream"], 0.9 if b <= i else 0.35); ctx.fill()
    ctx.restore()


def note(ctx, x, y, sc, a=1.0, col=None):
    if sc <= 0 or a <= 0: return
    col = col or C["cream"]
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.arc(-30, 40, 24, 0, 6.283); ctx.arc(40, 25, 24, 0, 6.283); rgba(ctx, col, a); ctx.fill()
    ctx.rectangle(-12, -60, 12, 100); ctx.rectangle(58, -75, 12, 100); ctx.fill()
    ctx.move_to(-12, -60); ctx.line_to(70, -75); ctx.line_to(70, -50); ctx.line_to(-12, -35); ctx.close_path(); ctx.fill()
    ctx.restore()


def app_dot(ctx, x, y, sc, col, label, a=1.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -90, -90, 180, 180, 46); rgba(ctx, col, a); ctx.fill()
    ctx.arc(0, 0, 44, 0, 6.283); ctx.set_line_width(14); rgba(ctx, C["cream"], a); ctx.stroke()
    ctx.restore()
    text(ctx, label, x, y + 150 * sc, 52 * sc, C["cream"], a)


def clock(ctx, x, y, sc, T, a=1.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.arc(0, 0, 120, 0, 6.283); rgba(ctx, C["cream"], a); ctx.fill()
    ctx.arc(0, 0, 120, 0, 6.283); ctx.set_line_width(14); rgba(ctx, C["ink"], a); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for ang, ln, w in ((T * 3.0, 90, 10), (T * 0.25, 60, 14)):
        ctx.move_to(0, 0); ctx.line_to(ln * math.sin(ang), -ln * math.cos(ang)); ctx.set_line_width(w); ctx.stroke()
    ctx.restore()


def mini_phone(ctx, x, y, sc, col, a=1.0):
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -60, -110, 120, 220, 18); rgba(ctx, C["ink"], a); ctx.fill()
    rrect(ctx, -52, -100, 104, 200, 12); rgba(ctx, col, a); ctx.fill()
    ctx.arc(0, -20, 30, 0, 6.283); rgba(ctx, C["cream"], a); ctx.fill()
    rrect(ctx, -36, 40, 72, 16, 6); ctx.fill()
    ctx.restore()


def bubble(ctx, x, y, w, h, k, col=None):
    if k <= 0: return
    col = col or C["cream"]
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    rrect(ctx, -w / 2, -h / 2, w, h, 60); rgba(ctx, col); ctx.fill()
    ctx.move_to(-w * 0.22, h / 2 - 10); ctx.line_to(-w * 0.32, h / 2 + 120); ctx.line_to(-w * 0.05, h / 2 - 10)
    ctx.close_path(); ctx.fill()
    ctx.restore()


def pizza(ctx, x, y, sc, a=1.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.arc(0, 0, 150, 0, 6.283); rgba(ctx, (0.86, 0.62, 0.30), a); ctx.fill()
    ctx.arc(0, 0, 122, 0, 6.283); rgba(ctx, (0.98, 0.83, 0.40), a); ctx.fill()
    for px, py in ((-50, -40), (40, -60), (10, 30), (-60, 50), (70, 40)):
        ctx.arc(px, py, 20, 0, 6.283); rgba(ctx, C["maroonL"], a); ctx.fill()
    ctx.restore()


# ---------- scenes (T = global time) ----------
def S1(ctx, t, T, d):   # your ad, shared free by customers? Spotify does it every year
    k = pop(T, 0.2)
    ad_card(ctx, W / 2, 900, 1.1 * k)
    text(ctx, "YOUR AD", W / 2, 560, 140, C["cream"], seg(T, 0.2, 0.4), pop(T, 0.2), stroke=C["ink"], sw=10)
    for i, (dx, dy) in enumerate(((-330, 1250), (0, 1330), (330, 1250))):
        kk = pop(T, 2.0 + i * 0.25)
        if kk > 0:
            person(ctx, W / 2 + dx, dy, 1.5 * kk, [C["maroonL"], C["tealL"], C["gold"]][i], T)
            share_icon(ctx, W / 2 + dx, dy - 230, 0.7 * pop(T, 2.6 + i * 0.25) * (1 + 0.06 * math.sin(T * 6 + i)))
    if T < s(1):
        pill_text(ctx, "SHARED FREE", W / 2, 1560, 80, C["ink"], C["gold"], seg(T, 3.3, 3.5), pop(T, 3.3))
    else:
        pill_text(ctx, "SPOTIFY", W / 2, 1500, 80, C["cream"], C["teal"], seg(T, s(1), s(1) + 0.2), pop(T, s(1)))
        text(ctx, "EVERY YEAR", W / 2, 1630, 74, C["gold"], seg(T, s(1) + 1.0, s(1) + 1.2), pop(T, s(1) + 1.0))


def S2(ctx, t, T, d):   # since 2016, every December: your songs, top artists as colourful stories -> Spotify Wrapped
    if T < s(3):
        text(ctx, "2016", W / 2, 760, 300, C["gold"], seg(T, s(2), s(2) + 0.2), pop(T, s(2)), stroke=C["ink"], sw=14)
        pill_text(ctx, "EVERY DECEMBER", W / 2, 1100, 80, C["cream"], C["maroon"], seg(T, s(2) + 0.9, s(2) + 1.1),
                  pop(T, s(2) + 0.9))
        return
    if T < WRAPPED:
        story_phone(ctx, W / 2, 1000, 1.45 * pop(T, s(3)), T, s(3))
        for i in range(5):
            kk = pop(T, s(3) + 0.3 + i * 0.3)
            ang = T * 0.8 + i * 1.256
            note(ctx, W / 2 + 400 * math.cos(ang), 1000 + 330 * math.sin(ang), 0.7 * kk, col=CARDS[i % 4])
        lbl = "YOUR SONGS" if T < s(3) + 1.6 else "TOP ARTISTS"
        if T < s(4):
            text(ctx, lbl, W / 2, 470, 110, C["cream"], seg(T, s(3), s(3) + 0.2), pop(T, s(3) if T < s(3) + 1.6 else s(3) + 1.6),
                 stroke=C["ink"], sw=8)
        else:
            text(ctx, "COLORFUL STORIES", W / 2, 470, 104, C["gold"], seg(T, s(4) + 0.6, s(4) + 0.8), pop(T, s(4) + 0.6),
                 stroke=C["ink"], sw=8)
        return
    glow(ctx, W / 2, 1000, 560, SP, 0.35 * seg(T, WRAPPED, WRAPPED + 0.4))
    story_phone(ctx, W / 2, 1050, 1.35, T, s(3))
    text(ctx, "SPOTIFY", W / 2, 420, 110, C["cream"], seg(T, WRAPPED, WRAPPED + 0.15), pop(T, WRAPPED), stroke=C["ink"], sw=8)
    text(ctx, "WRAPPED", W / 2, 570, 170, C["gold"], seg(T, WRAPPED + 0.3, WRAPPED + 0.45), pop(T, WRAPPED + 0.3),
         stroke=C["ink"], sw=12)


def S3(ctx, t, T, d):   # built to be shared: Instagram, WhatsApp status, one click
    story_phone(ctx, W / 2, 1000 if T < s(7) else 820, 1.25 if T < s(7) else 0.95, T, s(3))
    if T < s(7):
        share_icon(ctx, W / 2 + 230, 1180, 1.0 * pop(T, s(6) + 1.2) * (1 + 0.08 * math.sin(T * 7)))
        text(ctx, "EASY TO SHARE", W / 2, 460, 120, C["gold"], seg(T, s(6) + 1.6, s(6) + 1.8), pop(T, s(6) + 1.6),
             stroke=C["ink"], sw=10)
        return
    text(ctx, "SHARE", W / 2, 420, 110, C["gold"], 1.0, stroke=C["ink"], sw=8)
    app_dot(ctx, 300, 1360, 0.85 * pop(T, s(7)), C["maroonL"], "INSTAGRAM")
    app_dot(ctx, 780, 1360, 0.85 * pop(T, s(7) + 1.0), (0.15, 0.68, 0.38), "WHATSAPP")
    if T > s(8):
        glow(ctx, W / 2, 1620, 300, C["gold"], 0.3 * seg(T, s(8), s(8) + 0.3))
        pill_text(ctx, "1 CLICK", W / 2, 1640, 90, C["ink"], C["gold"], seg(T, s(8), s(8) + 0.15), pop(T, s(8)))


def S4(ctx, t, T, d):   # result: 2025, first 24 hours: 200M+ people, 500M+ shares
    text(ctx, "RESULT?", W / 2, 440, 130, C["cream"], seg(T, s(9), s(9) + 0.2), pop(T, s(9)), stroke=C["ink"], sw=8)
    if T < s(11):
        text(ctx, "2025", W / 2, 700, 200, C["gold"], seg(T, s(10), s(10) + 0.2), pop(T, s(10)), stroke=C["ink"], sw=12)
        clock(ctx, W / 2, 1100, 1.4 * pop(T, s(10) + 1.2), T)
        pill_text(ctx, "FIRST 24 HOURS", W / 2, 1430, 80, C["cream"], C["maroon"], seg(T, s(10) + 1.4, s(10) + 1.6),
                  pop(T, s(10) + 1.4))
        return
    for i in range(12):
        kk = pop(T, s(11) + 0.05 * i)
        mini_phone(ctx, 170 + (i % 6) * 148, 760 + (i // 6) * 250, 0.75 * kk, CARDS[i % 4])
    text(ctx, "200M+ PEOPLE", W / 2, 1230, 130, C["cream"], seg(T, s(11), s(11) + 0.15), pop(T, s(11)), stroke=C["ink"], sw=10)
    if T > s(12):
        glow(ctx, W / 2, 1480, 460, C["gold"], 0.32 * seg(T, s(12), s(12) + 0.3))
        text(ctx, "500M+", W / 2, 1460, 220, C["gold"], seg(T, s(12), s(12) + 0.15), pop(T, s(12)), stroke=C["ink"], sw=14)
        pill_text(ctx, "SHARES", W / 2, 1640, 76, C["cream"], C["maroon"], seg(T, s(12) + 0.4, s(12) + 0.6), pop(T, s(12) + 0.4))


def S5(ctx, t, T, d):   # Spotify on every post, nobody sees an ad: it's the customer's own story
    for i in range(6):
        kk = pop(T, s(13) + 0.1 * i)
        x = 230 + (i % 3) * 310; y = 820 + (i // 3) * 380
        mini_phone(ctx, x, y + 10 * math.sin(T * 2 + i), 1.2 * kk, CARDS[i % 4])
        if kk > 0.5:
            rrect(ctx, x - 62, y + 150, 124, 30, 12); rgba(ctx, SP); ctx.fill()
    if T < s(14):
        text(ctx, "SPOTIFY ON EVERY POST", W / 2, 440, 92, C["cream"], seg(T, s(13) + 0.4, s(13) + 0.6), pop(T, s(13) + 0.4),
             stroke=C["ink"], sw=8)
    elif T < s(15):
        text(ctx, "AN AD?", W / 2, 440, 150, C["gold"], seg(T, s(14) + 0.3, s(14) + 0.5), pop(T, s(14) + 0.3), stroke=C["ink"], sw=10)
        pill_text(ctx, "NOBODY THINKS SO", W / 2, 1640, 76, C["cream"], C["maroon"], seg(T, s(14) + 1.4, s(14) + 1.6),
                  pop(T, s(14) + 1.4))
    else:
        glow(ctx, W / 2, 1000, 520, C["gold"], 0.25 * seg(T, s(15), s(15) + 0.4))
        text(ctx, "THEIR OWN STORY", W / 2, 440, 120, C["gold"], seg(T, s(15) + 1.2, s(15) + 1.35), pop(T, s(15) + 1.2),
             stroke=C["ink"], sw=10)


def S6(ctx, t, T, d):   # lesson: give customers something to share proudly; salon before-after, gym results, your name small
    text(ctx, "LESSON", W / 2, 400, 110, C["gold"], seg(T, s(16), s(16) + 0.2), pop(T, s(16)), stroke=C["ink"], sw=8)
    if T < s(18):
        person(ctx, W / 2 - 150, 1100, 2.6 * pop(T, s(17)), C["tealL"], T)
        story_phone(ctx, W / 2 + 190, 1000, 0.75 * pop(T, s(17) + 0.6), T, s(17), rot=0.12)
        share_icon(ctx, W / 2 + 330, 760, 0.6 * pop(T, s(17) + 2.2) * (1 + 0.08 * math.sin(T * 7)))
        pill_text(ctx, "SOMETHING TO SHARE", W / 2, 1500, 76, C["ink"], C["gold"], seg(T, s(17) + 2.2, s(17) + 2.4),
                  pop(T, s(17) + 2.2))
        return
    # salon before / after
    k = pop(T, s(18))
    for i, (lbl, col) in enumerate((("BEFORE", C["grey"]), ("AFTER", C["gold"]))):
        x = 300 + i * 220
        rrect(ctx, x - 100, 640, 200 * k, 260 * k, 18); rgba(ctx, col); ctx.fill()
        if k > 0.6:
            ctx.arc(x, 740, 50, 0, 6.283); rgba(ctx, (0.80, 0.60, 0.45)); ctx.fill()
            ctx.arc(x, 715, 58 if i else 40, math.pi, 0); rgba(ctx, C["maroon"] if i else C["ink"]); ctx.fill()
            text(ctx, lbl, x, 950, 46, C["cream"], seg(T, s(18) + 0.3 + i * 0.6, s(18) + 0.5 + i * 0.6))
    text(ctx, "SALON", 410, 580, 64, C["cream"], seg(T, s(18), s(18) + 0.2))
    if T > s(19):
        kk = pop(T, s(19))
        for i, hgt in enumerate((90, 150, 210, 290)):
            h = hgt * seg(T, s(19) + 0.2 + i * 0.12, s(19) + 0.6 + i * 0.12)
            rrect(ctx, 690 + i * 70, 900 - h, 50, h, 10); rgba(ctx, C["tealL"] if i < 3 else C["gold"]); ctx.fill()
        text(ctx, "GYM", 795, 580, 64, C["cream"], seg(T, s(19), s(19) + 0.2), kk)
        text(ctx, "RESULTS", 795, 950, 46, C["cream"], seg(T, s(19) + 0.6, s(19) + 0.8))
    if T > s(20):
        k2 = pop(T, s(20))
        pill_text(ctx, "YOUR NAME", W / 2, 1180, 64, C["cream"], C["maroon"], seg(T, s(20), s(20) + 0.2), k2)
        text(ctx, "small", W / 2, 1320, 70, C["gold"], seg(T, s(20) + 1.2, s(20) + 1.4), font="Poppins", bold=True)


def S7(ctx, t, T, d):   # shared your Wrapped? comment -> next story -> follow
    if T < s(23):
        a = 1 - seg(T, s(23) - 0.3, s(23))
        k = pop(T, s(21)) * a
        bubble(ctx, W / 2, 950, 820, 400, k)
        if k > 0.05:
            text(ctx, "SHARED YOUR", W / 2, 880, 86 * k, C["maroon"])
            text(ctx, "WRAPPED?", W / 2, 1000, 100 * k, C["maroon"])
        pill_text(ctx, "COMMENT", W / 2, 470, 80, C["cream"], C["maroon"], seg(T, s(22), s(22) + 0.2) * a, pop(T, s(22)))
        return
    if T < s(24):
        a = 1 - seg(T, s(24) - 0.3, s(24))
        text(ctx, "NEXT STORY", W / 2, 470, 90, C["gold"], seg(T, s(23), s(23) + 0.2) * a, pop(T, s(23)))
        pizza(ctx, W / 2, 980, 1.2 * pop(T, s(23) + 0.3) * a)
        if T > s(23) + 1.6:
            ctx.save(); ctx.translate(W / 2, 980); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            k = seg(T, s(23) + 1.6, s(23) + 1.9) * a
            rgba(ctx, C["maroonL"], a)
            ctx.move_to(-130, -130); ctx.line_to(-130 + 260 * k, -130 + 260 * k); ctx.stroke(); ctx.restore()
        text(ctx, "OUR PIZZA IS BAD?", W / 2, 1330, 96, C["cream"], seg(T, s(23) + 1.8, s(23) + 2.0) * a,
             pop(T, s(23) + 1.8), stroke=C["ink"], sw=8)
        return
    end_card(ctx, T - s(24), T)


def THUMB(ctx):
    bg(ctx, 3.0)
    glow(ctx, W / 2, 1080, 560, SP, 0.30)
    pill_text(ctx, "BUSINESS KATHA  •  EP 07", W / 2, 330, 48, C["cream"], C["maroon"], padx=40)
    text(ctx, "500M SHARES", W / 2, 500, 140, C["gold"], stroke=C["ink"], sw=12)
    text(ctx, "IN 24 HOURS", W / 2, 650, 120, C["cream"], stroke=C["ink"], sw=10)
    story_phone(ctx, W / 2, 1110, 1.25, 1.2, 0.0)
    share_icon(ctx, 230, 1250, 0.9)
    for i in range(3):
        note(ctx, 850, 900 + i * 220, 0.7, col=CARDS[i])
    pill_text(ctx, "SPOTIFY WRAPPED", W / 2, 1600, 60, C["ink"], C["gold"], padx=40)


def _scenes():
    cuts = [0.0, s(2), s(6), s(9), s(13), s(16), s(21)]
    names = [("s1", S1), ("s2", S2), ("s3", S3), ("s4", S4), ("s5", S5), ("s6", S6), ("s7", S7)]
    end = s(24) + 4.0
    out = []
    for i, (n, f) in enumerate(names):
        a = cuts[i] - (0.15 if i else 0)
        b = (cuts[i + 1] - 0.15) if i + 1 < len(cuts) else max(end, VEND + 1.6)
        out.append((n, f, round(b - a, 3)))
    return out


SCENES = _scenes()

SFX = [(0.05, "whoosh", 1, .35), (0.2, "pop", 1, 900), (2.0, "pop", .8, 900), (2.25, "pop", .8, 1000), (2.5, "pop", .8, 1100),
       (3.3, "ding", .8, 1320), (s(1), "pop", 1, 1000), (s(1) + 1.0, "tick", .8, None),
       (s(2) - 0.1, "whoosh", 1, .35), (s(2), "impact", .8, None), (s(2) + 0.9, "pop", 1, 1000),
       (s(3), "whoosh", .7, .4), (s(3) + 1.6, "pop", .8, 1100), (s(4) + 0.6, "pop", .8, 1200),
       (WRAPPED, "impact", 1, None), (WRAPPED + 0.05, "ding", .9, 1568),
       (s(6) - 0.1, "whoosh", 1, .35), (s(6) + 1.2, "pop", 1, 1000), (s(7), "pop", 1, 900), (s(7) + 1.0, "pop", 1, 1100),
       (s(8), "ding", .8, 1320),
       (s(9) - 0.1, "whoosh", 1, .35), (s(9), "boing", .7, None), (s(10), "pop", 1, 900), (s(10) + 1.2, "tick", .8, None),
       (s(11), "impact", .8, None), (s(12), "impact", 1, None), (s(12) + 0.05, "ding", .9, 1568),
       (s(13) - 0.1, "whoosh", 1, .35), (s(14) + 0.3, "boing", .7, None), (s(15) + 1.2, "ding", .8, 1320),
       (s(16) - 0.1, "whoosh", 1, .35), (s(17), "pop", 1, 900), (s(17) + 2.2, "pop", 1, 1100),
       (s(18), "whoosh", .7, .4), (s(19), "pop", 1, 1000), (s(20), "ding", .8, 1320),
       (s(21) - 0.1, "whoosh", 1, .35), (s(22), "pop", 1, 900),
       (s(23), "whoosh", .8, .4), (s(23) + 1.6, "thump", .8, None), (s(24), "whoosh", 1, .4), (s(24) + 0.6, "ding", .7, 1760)]
