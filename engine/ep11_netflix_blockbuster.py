"""EP11: Netflix vs Blockbuster - the company that refused to buy Netflix.
Sources: Marketplace 8 Sep 2020, excerpt of Reed Hastings' "No Rules Rules" (early 2000 offer to sell Netflix to
Blockbuster for $50 million, turned down; Netflix then losing money); Fortune 14 Apr 2023 (Marc Randolph: Antioco saw
Netflix as a niche business, "laughed us out of the room", 9,000 stores down to one); Yahoo/AOL (subscription, no late
fees, then streaming); UPI 23 Sep 2010 (Chapter 11 bankruptcy); Scripps News / SCMP (peak 9,000+ stores, bankruptcy
2010, last store in Bend, Oregon).
Timing: L[i] = start (s) of sentence i in the voice, VEND = end of speech. Scene code uses the global time T.
"""
import math
from tlm import *
from ep08_dominos_turnaround import tv, xmark, check, chart, bubble, chat_phone, comment
from ep09_airbnb_cereal import stamp

TITLE = "Netflix ගන්න බැහැ කියපු Blockbuster කතාව"

# 0 hook | 1 2000 DVD startup | 2 losing money | 3 Reed & Marc: buy us for $50M | 4 Blockbuster 9,000 stores
# 5 CEO: niche, rejected | 6 no late fees | 7 monthly subscription | 8 streaming | 9 Blockbuster stuck in stores
# 10 2010 bankrupt | 11 one store left | 12 lesson | 13 however big | 14 customers change, you don't
# 15 disappear | 16 customers on phones | 17 social media | 18 your business must be there | 19 question
# 20 comment | 21 next story | 22 follow
L = [0.0, 6.80, 11.97, 13.05, 19.93, 23.96, 29.54, 32.51, 34.39, 36.35, 38.86, 41.44, 45.52, 46.81, 48.93, 51.92,
     52.94, 55.18, 56.62, 59.08, 61.92, 63.20, 67.90]
VEND = 68.64


def s(i): return L[i]


RED = (0.15, 0.28, 0.62)   # neutral blue for the "big rental chain" (no real brand colours)


# ---------- props ----------
def disc(ctx, x, y, sc, a=1.0, rot=0.0):
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    ctx.arc(0, 0, 120, 0, 6.283); rgba(ctx, (0.85, 0.87, 0.90), a); ctx.fill()
    g = cairo.LinearGradient(-120, -120, 120, 120)
    g.add_color_stop_rgba(0, 0.6, 0.9, 1.0, 0.0); g.add_color_stop_rgba(0.5, 0.9, 0.6, 1.0, 0.45 * a)
    g.add_color_stop_rgba(1, 1.0, 0.9, 0.5, 0.0)
    ctx.set_source(g); ctx.arc(0, 0, 120, 0, 6.283); ctx.fill()
    ctx.arc(0, 0, 34, 0, 6.283); rgba(ctx, C["grey"], a); ctx.fill()
    ctx.arc(0, 0, 14, 0, 6.283); rgba(ctx, C["bg2"], a); ctx.fill()
    ctx.restore()


def envelope(ctx, x, y, sc, a=1.0, rot=0.0):
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    rrect(ctx, -190, -120, 380, 240, 18); rgba(ctx, C["maroonL"], a); ctx.fill()
    ctx.move_to(-190, -110); ctx.line_to(0, 30); ctx.line_to(190, -110)
    ctx.set_line_width(12); ctx.set_line_join(cairo.LINE_JOIN_ROUND); rgba(ctx, C["maroon"], a); ctx.stroke()
    ctx.restore()


def store(ctx, x, y, sc, a=1.0, lit=1.0, col=None):
    """Small video-rental store (no brand)."""
    if sc <= 0 or a <= 0: return
    col = col or RED
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -110, -70, 220, 150, 10); rgba(ctx, (0.90, 0.88, 0.83), a); ctx.fill()
    rrect(ctx, -125, -125, 250, 62, 12); rgba(ctx, col, a); ctx.fill()
    rrect(ctx, -90, -110, 180, 32, 8); rgba(ctx, C["gold"], a * (0.35 + 0.65 * lit)); ctx.fill()
    rrect(ctx, -30, 0, 60, 80, 6); rgba(ctx, C["teal"], a); ctx.fill()
    for wx in (-95, 45):
        rrect(ctx, wx, -40, 50, 60, 6); rgba(ctx, (0.55, 0.78, 0.80), a); ctx.fill()
    ctx.restore()


def calendar(ctx, x, y, sc, k, a=1.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -170, -150, 340, 320, 26); rgba(ctx, C["cream"], a); ctx.fill()
    rrect(ctx, -170, -150, 340, 80, 26); rgba(ctx, C["maroon"], a); ctx.fill()
    ctx.rectangle(-170, -100, 340, 30); ctx.fill()
    for i in range(12):
        r, c = divmod(i, 4)
        on = k * 12 > i
        ctx.arc(-110 + c * 74, -20 + r * 66, 22, 0, 6.283)
        rgba(ctx, C["tealL"] if on else C["grey"], a * (1 if on else 0.5)); ctx.fill()
    ctx.restore()


def coin_stack(ctx, x, y, sc, n, a=1.0):
    if sc <= 0: return
    for i in range(n):
        ctx.save(); ctx.translate(x, y - i * 26 * sc); ctx.scale(sc, sc * 0.35)
        ctx.arc(0, 0, 110, 0, 6.283); rgba(ctx, (0.93, 0.62, 0.12), a); ctx.fill()
        ctx.arc(0, -18, 110, 0, 6.283); rgba(ctx, C["gold"], a); ctx.fill()
        ctx.restore()


def down_chart(ctx, x, y, sc, k):
    if k <= 0: return
    pts = [(-300, -200), (-150, -120), (0, -150), (150, 20), (300, 160)]
    n = k * (len(pts) - 1)
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    rgba(ctx, C["maroonL"]); ctx.move_to(*pts[0])
    for i in range(1, len(pts)):
        if i <= n: ctx.line_to(*pts[i])
        else:
            f = n - (i - 1)
            if f > 0: ctx.line_to(pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * f, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * f)
            break
    ctx.stroke()
    ctx.restore()


def play_screen(ctx, x, y, sc, a=1.0):
    tv(ctx, x, y, sc, a, screen=(0.30, 0.10, 0.16))
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y + 30 * sc); ctx.scale(sc, sc)
    ctx.move_to(-50, -75); ctx.line_to(-50, 75); ctx.line_to(75, 0); ctx.close_path(); rgba(ctx, C["cream"], a); ctx.fill()
    ctx.restore()


def wifi(ctx, x, y, sc, k):
    if k <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgba(ctx, C["gold"])
    for i, r in enumerate((60, 110, 160)):
        if k * 3 > i:
            ctx.arc(0, 0, r, -2.3, -0.84); ctx.stroke()
    ctx.arc(0, 0, 16, 0, 6.283); ctx.fill()
    ctx.restore()


# ---------- scenes ----------
def S1(ctx, t, T, d):   # $50M to buy Netflix, a company laughed and rejected it
    glow(ctx, W / 2, 620, 420, C["gold"], 0.3 * seg(T, 0.1, 0.5))
    text(ctx, "$50 MILLION", W / 2, 560, 150, C["gold"], seg(T, 0.1, 0.3), pop(T, 0.1), stroke=C["ink"], sw=12)
    pill_text(ctx, "NETFLIX", W / 2, 760, 96, C["cream"], C["maroon"], seg(T, 1.5, 1.7), pop(T, 1.5), padx=50)
    coin_stack(ctx, W / 2, 1200, 1.3 * pop(T, 0.5), 7)
    if T > 4.0:
        for i, (dx, dy, r) in enumerate(((-300, 1000, -0.3), (310, 1050, 0.25), (-260, 1350, 0.2), (300, 1380, -0.2))):
            text(ctx, "HA", W / 2 + dx, dy, 90, C["cream"], seg(T, 4.0 + i * 0.15, 4.2 + i * 0.15),
                 pop(T, 4.0 + i * 0.15) * (1 + 0.06 * math.sin(T * 14 + i)), stroke=C["ink"], sw=8)
    stamp(ctx, W / 2, 1530, 1.0 * pop(T, 4.9), "REJECTED", C["maroonL"], seg(T, 4.9, 5.0))


def S2(ctx, t, T, d):   # 2000: DVD-by-mail startup, losing money; Reed & Marc: buy us for $50M
    if T < s(2):
        text(ctx, "2000", W / 2, 440, 170, C["gold"], seg(T, s(1), s(1) + 0.2), pop(T, s(1)), stroke=C["ink"], sw=12)
        k = eout(seg(T, s(1) + 1.6, s(1) + 2.6))
        envelope(ctx, W / 2, 1020, 1.3 * pop(T, s(1) + 1.2))
        disc(ctx, W / 2, 1020 - 260 * (1 - k) - 10, 0.9 * pop(T, s(1) + 1.6), rot=T)
        pill_text(ctx, "DVD BY POST", W / 2, 1330, 80, C["ink"], C["gold"], seg(T, s(1) + 1.8, s(1) + 2.0), pop(T, s(1) + 1.8))
        pill_text(ctx, "STARTUP", W / 2, 1520, 80, C["cream"], C["teal"], seg(T, s(1) + 3.6, s(1) + 3.8), pop(T, s(1) + 3.6))
        return
    if T < s(3):
        down_chart(ctx, W / 2, 1000, 0.9, eout(seg(T, s(2), s(2) + 0.9)))
        text(ctx, "LOSING MONEY", W / 2, 1450, 120, C["maroonL"], seg(T, s(2) + 0.2, s(2) + 0.4), pop(T, s(2) + 0.2),
             stroke=C["ink"], sw=10)
        return
    walk = seg(T, s(3), s(3) + 3.0)
    for i, col in enumerate((C["tealL"], C["gold"])):
        person(ctx, 200 + i * 130 + 300 * eout(walk), 1160, 1.6 * pop(T, s(3) + i * 0.3), col, T, walk=1 - walk)
    store(ctx, 820, 1060, 1.5 * pop(T, s(3) + 1.0))
    text(ctx, "BLOCKBUSTER", 820, 840, 70, C["cream"], seg(T, s(3) + 1.6, s(3) + 1.8), pop(T, s(3) + 1.6), stroke=C["ink"], sw=6)
    text(ctx, "REED + MARC", W / 2, 470, 110, C["cream"], seg(T, s(3), s(3) + 0.2), pop(T, s(3)), stroke=C["ink"], sw=8)
    if T > s(3) + 4.1:
        glow(ctx, W / 2, 1480, 360, C["gold"], 0.3 * seg(T, s(3) + 4.1, s(3) + 4.4))
        text(ctx, "BUY US: $50M", W / 2, 1480, 120, C["gold"], seg(T, s(3) + 4.1, s(3) + 4.25), pop(T, s(3) + 4.1),
             stroke=C["ink"], sw=10)


def S3(ctx, t, T, d):   # Blockbuster: 9,000 stores giant; CEO John Antioco: niche business, rejected
    if T < s(5):
        for i in range(20):
            r, c = divmod(i, 4)
            store(ctx, 205 + c * 223, 700 + r * 170, 0.62 * pop(T, s(4) + 0.4 + i * 0.05))
        n = int(9000 * eout(seg(T, s(4) + 1.2, s(4) + 2.6)))
        if T > s(4) + 1.2:
            glow(ctx, W / 2, 430, 380, C["gold"], 0.3 * seg(T, s(4) + 1.2, s(4) + 1.5))
            text(ctx, f"{n:,}", W / 2, 430, 190, C["gold"], 1, pop(T, s(4) + 1.2), stroke=C["ink"], sw=14)
        pill_text(ctx, "STORES", W / 2, 1600, 84, C["cream"], RED, seg(T, s(4) + 2.0, s(4) + 2.2), pop(T, s(4) + 2.0))
        return
    person(ctx, W / 2 - 190, 1050, 3.0 * pop(T, s(5)), RED, T)
    ctx.save()
    rrect(ctx, W / 2 - 230, 840, 80, 30, 10); rgba(ctx, C["ink"], seg(T, s(5) + 0.2, s(5) + 0.4)); ctx.fill()  # tie-ish
    ctx.restore()
    text(ctx, "CEO", W / 2, 440, 140, C["cream"], seg(T, s(5), s(5) + 0.2), pop(T, s(5)), stroke=C["ink"], sw=10)
    pill_text(ctx, "JOHN ANTIOCO", W / 2, 600, 70, C["ink"], C["gold"], seg(T, s(5) + 0.6, s(5) + 0.8), pop(T, s(5) + 0.6))
    if T > s(5) + 1.8:
        bubble(ctx, W / 2 + 200, 920, 380, 200, pop(T, s(5) + 1.8))
        text(ctx, "NICHE", W / 2 + 200, 920, 100 * pop(T, s(5) + 1.8), C["maroon"])
    xmark(ctx, W / 2 + 200, 1300, 1.0, seg(T, s(5) + 4.6, s(5) + 5.0))
    stamp(ctx, W / 2, 1560, 0.9 * pop(T, s(5) + 5.0), "REJECTED", C["maroonL"], seg(T, s(5) + 5.0, s(5) + 5.1))


def S4(ctx, t, T, d):   # Netflix: no late fees, monthly subscription, streaming. Blockbuster stuck in stores
    pill_text(ctx, "NETFLIX", W / 2, 430, 90, C["cream"], C["maroon"], seg(T, s(6), s(6) + 0.2), pop(T, s(6)), padx=50)
    if T < s(7):
        price_tag(ctx, W / 2, 1000, 1.4 * pop(T, s(6) + 0.6), "FEE")
        xmark(ctx, W / 2, 1000, 1.4, seg(T, s(6) + 1.6, s(6) + 2.0))
        text(ctx, "NO LATE FEES", W / 2, 1450, 120, C["gold"], seg(T, s(6) + 1.0, s(6) + 1.2), pop(T, s(6) + 1.0),
             stroke=C["ink"], sw=10)
        return
    if T < s(8):
        calendar(ctx, W / 2, 1000, 1.5 * pop(T, s(7)), seg(T, s(7) + 0.3, s(7) + 1.6))
        text(ctx, "MONTHLY", W / 2, 1450, 140, C["gold"], seg(T, s(7) + 0.1, s(7) + 0.3), pop(T, s(7) + 0.1),
             stroke=C["ink"], sw=10)
        return
    if T < s(9):
        play_screen(ctx, W / 2, 1020, 1.2 * pop(T, s(8)))
        wifi(ctx, W / 2, 680, 1.0, seg(T, s(8) + 0.4, s(8) + 1.0))
        glow(ctx, W / 2, 1480, 360, C["gold"], 0.3 * seg(T, s(8) + 0.8, s(8) + 1.1))
        text(ctx, "STREAMING", W / 2, 1480, 150, C["gold"], seg(T, s(8) + 0.8, s(8) + 0.95), pop(T, s(8) + 0.8),
             stroke=C["ink"], sw=12)
        return
    store(ctx, W / 2, 1050, 2.6 * pop(T, s(9)))
    text(ctx, "BLOCKBUSTER", W / 2, 720, 90, C["cream"], seg(T, s(9), s(9) + 0.2), pop(T, s(9)), stroke=C["ink"], sw=8)
    lock(ctx, W / 2 + 240, 1220, 1.1 * pop(T, s(9) + 1.2), 0)
    text(ctx, "STUCK", W / 2, 1500, 160, C["maroonL"], seg(T, s(9) + 1.6, s(9) + 1.8), pop(T, s(9) + 1.6),
         stroke=C["ink"], sw=12)


def S5(ctx, t, T, d):   # 2010 bankrupt -> today one single store left
    if T < s(11):
        text(ctx, "2010", W / 2, 440, 170, C["gold"], seg(T, s(10), s(10) + 0.2), pop(T, s(10)), stroke=C["ink"], sw=12)
        for i in range(12):
            r, c = divmod(i, 4)
            fade = 1 - seg(T, s(10) + 0.8 + i * 0.08, s(10) + 1.2 + i * 0.08)
            store(ctx, 205 + c * 223, 760 + r * 180, 0.62 * pop(T, s(10) + 0.2), fade, lit=0)
        stamp(ctx, W / 2, 1480, 1.0 * pop(T, s(10) + 1.4), "BANKRUPT", C["maroonL"], seg(T, s(10) + 1.4, s(10) + 1.5))
        return
    glow(ctx, W / 2, 1000, 480, C["gold"], 0.25 * seg(T, s(11) + 0.8, s(11) + 1.4))
    store(ctx, W / 2, 1020, 2.4 * pop(T, s(11) + 0.6))
    text(ctx, "TODAY", W / 2, 440, 130, C["cream"], seg(T, s(11), s(11) + 0.2), pop(T, s(11)), stroke=C["ink"], sw=10)
    glow(ctx, W / 2, 1500, 380, C["gold"], 0.3 * seg(T, s(11) + 2.2, s(11) + 2.5))
    text(ctx, "ONLY 1 STORE", W / 2, 1500, 140, C["gold"], seg(T, s(11) + 2.2, s(11) + 2.35), pop(T, s(11) + 2.2),
         stroke=C["ink"], sw=12)


def S6(ctx, t, T, d):   # lesson: however big, if customers change and you don't, you disappear; be on phone + social
    text(ctx, "LESSON", W / 2, 400, 110, C["gold"], seg(T, s(12), s(12) + 0.2), pop(T, s(12)), stroke=C["ink"], sw=8)
    if T < s(16):
        big = 2.4 * pop(T, s(13) + 0.3)
        fade = 1 - seg(T, s(15) + 0.1, s(15) + 0.9)
        store(ctx, W / 2 - 200, 1060, big, fade)
        if T > s(13):
            text(ctx, "BIG", W / 2 - 200, 760, 110, C["cream"], seg(T, s(13) + 0.3, s(13) + 0.5) * fade, stroke=C["ink"], sw=8)
        for i in range(3):
            person(ctx, W / 2 + 170 + (i - 1) * 110 + 40 * eout(seg(T, s(14), s(14) + 1.5)), 1060, 1.3 * pop(T, s(14) + i * 0.15),
                   [C["tealL"], C["cream"], C["gold"]][i], T, walk=seg(T, s(14), s(14) + 1.5) * (T < s(14) + 1.5))
        if T > s(14):
            pill_text(ctx, "CUSTOMERS CHANGE", W / 2, 1380, 70, C["cream"], C["teal"], seg(T, s(14), s(14) + 0.2), pop(T, s(14)))
        if T > s(15):
            text(ctx, "DISAPPEAR", W / 2, 1560, 140, C["maroonL"], seg(T, s(15), s(15) + 0.2), pop(T, s(15)), stroke=C["ink"], sw=10)
        return
    chat_phone(ctx, W / 2, 1020, 1.3 * pop(T, s(16)), T, s(16))
    if T > s(17):
        for i, (lab, col, dx, dy) in enumerate((("TIKTOK", C["maroonL"], -300, 700), ("FACEBOOK", C["teal"], 310, 820),
                                                  ("INSTAGRAM", C["maroon"], -290, 1290))):
            pill_text(ctx, lab, W / 2 + dx, dy, 52, C["cream"], col, seg(T, s(17) + i * 0.2, s(17) + 0.2 + i * 0.2),
                      pop(T, s(17) + i * 0.2))
    pill_text(ctx, "PHONE", W / 2, 580, 80, C["ink"], C["gold"], seg(T, s(16) + 1.0, s(16) + 1.2), pop(T, s(16) + 1.0))
    if T > s(18):
        glow(ctx, W / 2, 1500, 380, C["gold"], 0.3 * seg(T, s(18) + 1.0, s(18) + 1.3))
        text(ctx, "BE THERE", W / 2, 1500, 150, C["gold"], seg(T, s(18) + 1.0, s(18) + 1.15), pop(T, s(18) + 1.0),
             stroke=C["ink"], sw=12)


def S7(ctx, t, T, d):   # afraid to change something? comment -> next story -> follow
    if T < s(21):
        a = 1 - seg(T, s(21) - 0.3, s(21))
        k = pop(T, s(19)) * a
        bubble(ctx, W / 2, 950, 820, 400, k)
        if k > 0.05:
            text(ctx, "AFRAID", W / 2, 880, 110 * k, C["maroon"])
            text(ctx, "TO CHANGE?", W / 2, 1000, 100 * k, C["maroon"])
        pill_text(ctx, "COMMENT", W / 2, 470, 80, C["cream"], C["maroon"], seg(T, s(20), s(20) + 0.2) * a, pop(T, s(20)))
        return
    if T < s(22):
        a = 1 - seg(T, s(22) - 0.3, s(22))
        text(ctx, "NEXT STORY", W / 2, 470, 90, C["gold"], seg(T, s(21), s(21) + 0.2) * a, pop(T, s(21)))
        rrect(ctx, W / 2 - 360, 760, 720, 400, 24)
        rgba(ctx, C["ink"], seg(T, s(21) + 1.2, s(21) + 1.4) * a); ctx.fill()
        rrect(ctx, W / 2 - 330, 790, 660, 340, 14)
        rgba(ctx, C["tealL"], seg(T, s(21) + 1.2, s(21) + 1.4) * a); ctx.fill()
        text(ctx, "BILLBOARDS", W / 2, 960, 110, C["cream"], seg(T, s(21) + 2.0, s(21) + 2.2) * a, pop(T, s(21) + 2.0),
             stroke=C["ink"], sw=8)
        pill_text(ctx, "APPLE", W / 2, 1330, 100, C["ink"], C["gold"], seg(T, s(21) + 3.0, s(21) + 3.2) * a,
                  pop(T, s(21) + 3.0), padx=60)
        return
    end_card(ctx, T - s(22), T)


def THUMB(ctx):
    bg(ctx, 3.0)
    glow(ctx, W / 2, 1080, 560, C["gold"], 0.2)
    pill_text(ctx, "BUSINESS KATHA  •  EP 11", W / 2, 330, 48, C["cream"], C["maroon"], padx=40)
    text(ctx, "THEY SAID NO", W / 2, 500, 140, C["cream"], stroke=C["ink"], sw=10)
    text(ctx, "TO NETFLIX", W / 2, 650, 150, C["gold"], stroke=C["ink"], sw=12)
    coin_stack(ctx, W / 2 + 230, 1250, 1.0, 7)
    store(ctx, W / 2 - 170, 1100, 2.0)
    xmark(ctx, W / 2 - 170, 1100, 1.3, 1.0)
    text(ctx, "$50 MILLION", W / 2, 1460, 110, C["gold"], stroke=C["ink"], sw=10)
    pill_text(ctx, "NOW: ONLY 1 STORE LEFT", W / 2, 1600, 56, C["ink"], C["gold"], padx=40)


def _scenes():
    cuts = [0.0, s(1), s(4), s(6), s(10), s(12), s(19)]
    names = [("s1", S1), ("s2", S2), ("s3", S3), ("s4", S4), ("s5", S5), ("s6", S6), ("s7", S7)]
    end = s(22) + 4.0
    out = []
    for i, (n, f) in enumerate(names):
        a = cuts[i] - (0.15 if i else 0)
        b = (cuts[i + 1] - 0.15) if i + 1 < len(cuts) else max(end, VEND + 1.6)
        out.append((n, f, round(b - a, 3)))
    return out


SCENES = _scenes()

SFX = [(0.05, "whoosh", 1, .35), (0.1, "impact", 1, None), (0.15, "ding", .8, 1320), (0.5, "pop", .8, 900),
       (1.5, "pop", 1, 1000), (4.0, "boing", .8, None), (4.9, "thump", 1, None),
       (s(1) - 0.1, "whoosh", 1, .35), (s(1), "pop", 1, 900), (s(1) + 1.2, "pop", .8, 1000), (s(1) + 1.8, "pop", .9, 1100),
       (s(1) + 3.6, "pop", .9, 1200), (s(2), "whoosh", .8, .4), (s(2) + 0.2, "thump", .9, None),
       (s(3), "whoosh", .8, .4), (s(3) + 1.0, "pop", 1, 900), (s(3) + 4.1, "impact", 1, None), (s(3) + 4.15, "ding", .9, 1568),
       (s(4) - 0.1, "whoosh", 1, .35), (s(4) + 0.4, "pop", .6, 900), (s(4) + 0.8, "pop", .6, 1000),
       (s(4) + 1.2, "impact", 1, None), (s(4) + 2.0, "ding", .8, 1320),
       (s(5), "whoosh", .8, .4), (s(5) + 0.6, "pop", 1, 1000), (s(5) + 1.8, "boing", .8, None),
       (s(5) + 4.6, "whoosh", .7, .4), (s(5) + 5.0, "thump", 1, None),
       (s(6) - 0.1, "whoosh", 1, .35), (s(6) + 0.6, "pop", 1, 900), (s(6) + 1.6, "ding", .8, 1320),
       (s(7), "whoosh", .7, .4), (s(7) + 0.1, "pop", 1, 1000), (s(8), "whoosh", .7, .4), (s(8) + 0.8, "impact", 1, None),
       (s(8) + 0.85, "ding", .9, 1568), (s(9), "whoosh", .7, .4), (s(9) + 1.2, "thump", .9, None),
       (s(10) - 0.1, "whoosh", 1, .35), (s(10), "pop", 1, 900), (s(10) + 1.4, "thump", 1, None),
       (s(11), "whoosh", .8, .4), (s(11) + 2.2, "impact", 1, None), (s(11) + 2.25, "ding", .9, 1760),
       (s(12) - 0.1, "whoosh", 1, .35), (s(12), "pop", 1, 900), (s(14), "pop", .8, 1000), (s(15), "boing", .8, None),
       (s(16), "whoosh", .8, .4), (s(17), "pop", .8, 900), (s(17) + 0.2, "pop", .8, 1000), (s(17) + 0.4, "pop", .8, 1100),
       (s(18) + 1.0, "impact", 1, None), (s(18) + 1.05, "ding", .9, 1568),
       (s(19) - 0.1, "whoosh", 1, .35), (s(19), "pop", 1, 900), (s(20), "pop", 1, 1000),
       (s(21), "whoosh", .8, .4), (s(21) + 2.0, "pop", .9, 1000), (s(21) + 3.0, "ding", .8, 1320),
       (s(22), "whoosh", 1, .4), (s(22) + 0.6, "ding", .7, 1760)]
