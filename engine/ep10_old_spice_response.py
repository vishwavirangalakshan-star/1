"""EP10: Old Spice "Response" campaign - replying to comments with videos.
Sources: D&AD case study "Old Spice Response Campaign" (Feb 2010 "The Man Your Man Could Smell Like" with Isaiah Mustafa;
186 personal video messages in about two and a half days; replies to fans and influencers such as Ellen DeGeneres;
5.9 million YouTube views on day 1, more than 20 million by day 3; Twitter followers +2,700%; sales up 125% by the end
of July 2010); MediaPost 2011 Effie preview (same figures: unit sales of body wash "more than doubled", Nielsen);
NPR 19 July 2010 "Hello Ladies: Old Spice's Wildly Successful Ad Model" (186 personal replies).
Timing: L[i] = start (s) of sentence i in the voice, VEND = end of speech. Scene code uses the global time T.
"""
import math
from tlm import *
from ep08_dominos_turnaround import tv, check, chart, bubble, chat_phone, comment

TITLE = "Comments වලට video වලින් reply කරපු Old Spice කතාව"

# 0 hook: how long to reply? | 1 186 video replies in 2.5 days | 2 Feb 2010 the ad | 3 Isaiah Mustafa, viral
# 4 July: something even bigger | 5 questions on Twitter/Facebook -> personal video replies | 6 celebrities and fans
# 7 day 1 ~6M views | 8 day 3 20M+ | 9 Twitter followers +2,700% | 10 sales more than doubled | 11 lesson
# 12 reply fast | 13 personal reply > ad | 14 AI automation day & night | 15 how fast do you reply? | 16 comment
# 17 next story | 18 follow
L = [0.0, 3.12, 8.24, 13.30, 16.00, 19.18, 24.60, 28.22, 31.46, 34.35, 36.77, 41.62, 42.97, 44.47, 47.08, 50.62,
     54.01, 54.82, 58.54]
VEND = 59.10


def s(i): return L[i]


# ---------- props ----------
def video_card(ctx, x, y, sc, col, a=1.0, rot=0.0):
    """Rounded video tile with a play triangle."""
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    rrect(ctx, -160, -95, 320, 190, 26); rgba(ctx, col, a); ctx.fill()
    ctx.move_to(-35, -50); ctx.line_to(-35, 50); ctx.line_to(50, 0); ctx.close_path(); rgba(ctx, C["cream"], a); ctx.fill()
    ctx.restore()


def clock(ctx, x, y, sc, T, a=1.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.arc(0, 0, 150, 0, 6.283); rgba(ctx, C["cream"], a); ctx.fill()
    ctx.arc(0, 0, 150, 0, 6.283); ctx.set_line_width(18); rgba(ctx, C["maroon"], a); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgba(ctx, C["ink"], a)
    for ang, ln, lw in ((T * 6, 110, 10), (T * 0.5, 75, 16)):
        ctx.set_line_width(lw); ctx.move_to(0, 0); ctx.line_to(ln * math.sin(ang), -ln * math.cos(ang)); ctx.stroke()
    ctx.arc(0, 0, 14, 0, 6.283); ctx.fill()
    ctx.restore()


def bottle(ctx, x, y, sc, a=1.0):
    """Generic body-wash bottle (no brand)."""
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -40, -230, 80, 60, 12); rgba(ctx, C["cream"], a); ctx.fill()
    rrect(ctx, -110, -180, 220, 380, 60); rgba(ctx, C["maroon"], a); ctx.fill()
    rrect(ctx, -80, -80, 160, 160, 20); rgba(ctx, C["cream"], a); ctx.fill()
    for i in range(3):
        rrect(ctx, -55, -45 + i * 35, 110 - i * 25, 16, 8); rgba(ctx, C["maroonL"], a); ctx.fill()
    ctx.restore()


def bird_tag(ctx, s_, x, y, sc, col, a=1.0):
    pill_text(ctx, s_, x, y, 60 * sc, C["cream"], col, a)


# ---------- scenes ----------
def S1(ctx, t, T, d):   # how long do you take to reply? one brand: 186 video replies in 2.5 days
    if T < s(1):
        chat_phone(ctx, W / 2 - 170, 1050, 1.2 * pop(T, 0.1), T, 0.1)
        clock(ctx, W / 2 + 230, 820, 0.9 * pop(T, 1.2), T * 3)
        text(ctx, "HOW LONG", W / 2, 440, 140, C["cream"], seg(T, 0.2, 0.4), pop(T, 0.2), stroke=C["ink"], sw=10)
        text(ctx, "TO REPLY?", W / 2, 1520, 130, C["gold"], seg(T, 0.6, 0.8), pop(T, 0.6), stroke=C["ink"], sw=10)
        return
    for i in range(12):
        r, c = divmod(i, 4)
        k = pop(T, s(1) + 0.3 + i * 0.12)
        video_card(ctx, 225 + c * 210, 760 + r * 150, 0.55 * k, [C["maroonL"], C["teal"], C["tealL"]][i % 3])
    n = int(186 * eout(seg(T, s(1) + 1.4, s(1) + 3.2)))
    if T > s(1) + 1.4:
        glow(ctx, W / 2, 470, 380, C["gold"], 0.3 * seg(T, s(1) + 1.4, s(1) + 1.7))
        text(ctx, str(n), W / 2, 470, 220, C["gold"], 1, pop(T, s(1) + 1.4), stroke=C["ink"], sw=14)
        text(ctx, "VIDEO REPLIES", W / 2, 1320, 110, C["cream"], seg(T, s(1) + 2.6, s(1) + 2.8), pop(T, s(1) + 2.6),
             stroke=C["ink"], sw=8)
    pill_text(ctx, "2.5 DAYS", W / 2, 1500, 90, C["ink"], C["gold"], seg(T, s(1) + 1.0, s(1) + 1.2), pop(T, s(1) + 1.0), padx=50)


def S2(ctx, t, T, d):   # Feb 2010 Old Spice ad, Isaiah Mustafa, went viral
    text(ctx, "2010", W / 2, 440, 160, C["gold"], seg(T, s(2), s(2) + 0.2), pop(T, s(2)), stroke=C["ink"], sw=12)
    pill_text(ctx, "OLD SPICE", W / 2, 610, 84, C["cream"], C["maroon"], seg(T, s(2) + 1.4, s(2) + 1.6), pop(T, s(2) + 1.4))
    tv(ctx, W / 2, 1050, 1.25 * pop(T, s(2) + 0.6), screen=(0.30, 0.55, 0.60))
    if T > s(2) + 0.9:
        bottle(ctx, W / 2, 1060, 0.7 * pop(T, s(2) + 0.9))
    if T < s(3):
        pill_text(ctx, "THE AD", W / 2, 1500, 84, C["ink"], C["gold"], seg(T, s(2) + 2.4, s(2) + 2.6), pop(T, s(2) + 2.4))
        return
    for i in range(5):
        ang = -2.4 + i * 0.4
        k = pop(T, s(3) + 1.2 + i * 0.1)
        video_card(ctx, W / 2 + 440 * math.cos(ang + T * 0.1) * 0.9, 1000 + 360 * math.sin(ang + T * 0.1), 0.35 * k,
                   C["maroonL"])
    glow(ctx, W / 2, 1510, 340, C["gold"], 0.3 * seg(T, s(3) + 1.2, s(3) + 1.5))
    text(ctx, "VIRAL", W / 2, 1510, 170, C["gold"], seg(T, s(3) + 1.2, s(3) + 1.35), pop(T, s(3) + 1.2), stroke=C["ink"], sw=12)


def S3(ctx, t, T, d):   # July: questions on Twitter & Facebook answered with personal videos; celebrities and fans
    if T < s(5):
        text(ctx, "JULY", W / 2, 470, 170, C["gold"], seg(T, s(4) + 0.4, s(4) + 0.6), pop(T, s(4) + 0.4), stroke=C["ink"], sw=12)
        sc = 1.0 + 0.6 * eout(seg(T, s(4) + 1.6, s(4) + 2.6))
        glow(ctx, W / 2, 1050, 300 * sc, C["maroonL"], 0.35 * seg(T, s(4) + 1.6, s(4) + 2.0))
        text(ctx, "EVEN BIGGER", W / 2, 1050, 110 * sc, C["cream"], seg(T, s(4) + 1.6, s(4) + 1.8), stroke=C["ink"], sw=10)
        return
    if T < s(6):
        bird_tag(ctx, "TWITTER", W / 2 - 230, 460, 1.0, C["teal"], seg(T, s(5), s(5) + 0.2))
        bird_tag(ctx, "FACEBOOK", W / 2 + 210, 460, 1.0, C["maroon"], seg(T, s(5) + 0.6, s(5) + 0.8))
        for i in range(3):
            comment(ctx, W / 2 - 160 + (i % 2) * 60, 640 + i * 120, 0.85 * pop(T, s(5) + 0.9 + i * 0.3), 460)
        for i in range(3):
            k = pop(T, s(5) + 2.6 + i * 0.35)
            video_card(ctx, W / 2 + 230 - (i % 2) * 60, 1080 + i * 150, 0.6 * k, C["maroonL"])
        text(ctx, "PERSONAL VIDEO", W / 2, 1560, 100, C["gold"], seg(T, s(5) + 3.0, s(5) + 3.2), pop(T, s(5) + 3.0),
             stroke=C["ink"], sw=8)
        return
    for i, (lab, col, x0, a0) in enumerate((("CELEBRITIES", C["maroon"], W / 2 - 220, 0.9), ("FANS", C["teal"], W / 2 + 250, 2.4))):
        k = pop(T, s(6) + a0)
        for j in range(1 if i == 0 else 3):
            person(ctx, x0 + (j - (0 if i == 0 else 1)) * 120, 1050, (2.8 if i == 0 else 1.7) * k,
                   C["gold"] if i == 0 else [C["tealL"], C["cream"], C["maroonL"]][j], T)
        video_card(ctx, x0, 640, 0.55 * pop(T, s(6) + a0 + 0.3), col)
        pill_text(ctx, lab, x0, 1380, 64, C["cream"], col, seg(T, s(6) + a0, s(6) + a0 + 0.2), k)
    text(ctx, "REPLIES TO ALL", W / 2, 470, 110, C["cream"], seg(T, s(6), s(6) + 0.2), pop(T, s(6)), stroke=C["ink"], sw=8)


def S4(ctx, t, T, d):   # day 1 ~6M views, day 3 20M+, Twitter followers +2,700%, sales more than doubled
    if T < s(9):
        day3 = T >= s(8)
        text(ctx, "DAY 3" if day3 else "DAY 1", W / 2, 470, 150, C["cream"], seg(T, s(8) if day3 else s(7), (s(8) if day3 else s(7)) + 0.2),
             pop(T, s(8) if day3 else s(7)), stroke=C["ink"], sw=10)
        pill_text(ctx, "YOUTUBE VIEWS", W / 2, 650, 76, C["cream"], C["maroon"], seg(T, s(7) + 0.6, s(7) + 0.8), pop(T, s(7) + 0.6))
        h1 = eout(seg(T, s(7) + 1.0, s(7) + 2.0)) * 0.3
        h3 = eout(seg(T, s(8) + 0.8, s(8) + 1.8))
        for i, (hh, col) in enumerate(((h1, C["tealL"]), (h3, C["gold"]))):
            bx = W / 2 - 180 + i * 360
            rrect(ctx, bx - 110, 1420 - 560 * hh, 220, 560 * hh, 24); rgba(ctx, col); ctx.fill()
        if T > s(7) + 1.6:
            text(ctx, "~6M", W / 2 - 180, 1500, 90, C["tealL"], seg(T, s(7) + 1.6, s(7) + 1.8), pop(T, s(7) + 1.6))
        if day3 and T > s(8) + 1.4:
            glow(ctx, W / 2 + 180, 1500, 260, C["gold"], 0.35 * seg(T, s(8) + 1.4, s(8) + 1.7))
            text(ctx, "20M+", W / 2 + 180, 1500, 110, C["gold"], seg(T, s(8) + 1.4, s(8) + 1.55), pop(T, s(8) + 1.4),
                 stroke=C["ink"], sw=8)
        return
    if T < s(10):
        pill_text(ctx, "TWITTER FOLLOWERS", W / 2, 470, 80, C["cream"], C["teal"], seg(T, s(9), s(9) + 0.2), pop(T, s(9)))
        for i in range(9):
            r, c = divmod(i, 3)
            person(ctx, 330 + c * 210, 800 + r * 230, 1.05 * pop(T, s(9) + 0.3 + i * 0.08), [C["tealL"], C["cream"], C["gold"]][i % 3], T)
        glow(ctx, W / 2, 1480, 420, C["gold"], 0.32 * seg(T, s(9) + 1.2, s(9) + 1.5))
        text(ctx, "+2,700%", W / 2, 1480, 200, C["gold"], seg(T, s(9) + 1.2, s(9) + 1.35), pop(T, s(9) + 1.2), stroke=C["ink"], sw=14)
        return
    text(ctx, "SALES", W / 2, 440, 150, C["cream"], seg(T, s(10) + 1.4, s(10) + 1.6), pop(T, s(10) + 1.4), stroke=C["ink"], sw=10)
    bottle(ctx, W / 2 - 220, 1000, 1.1 * pop(T, s(10) + 1.0))
    chart(ctx, W / 2 + 180, 1050, 0.7, eout(seg(T, s(10) + 1.8, s(10) + 3.0)))
    if T > s(10) + 2.8:
        glow(ctx, W / 2, 1480, 380, C["gold"], 0.32 * seg(T, s(10) + 2.8, s(10) + 3.1))
        text(ctx, "MORE THAN 2X", W / 2, 1480, 150, C["gold"], seg(T, s(10) + 2.8, s(10) + 2.95), pop(T, s(10) + 2.8),
             stroke=C["ink"], sw=12)


def S5(ctx, t, T, d):   # lesson: reply fast; a personal reply beats an ad; AI automation replies day and night
    text(ctx, "LESSON", W / 2, 400, 110, C["gold"], seg(T, s(11), s(11) + 0.2), pop(T, s(11)), stroke=C["ink"], sw=8)
    if T < s(13):
        chat_phone(ctx, W / 2, 1020, 1.2 * pop(T, s(12)), T, s(12))
        pill_text(ctx, "REPLY FAST", W / 2, 1500, 100, C["cream"], C["maroon"], seg(T, s(12) + 0.8, s(12) + 1.0),
                  pop(T, s(12) + 0.8), padx=60)
        return
    if T < s(14):
        video_card(ctx, W / 2 - 230, 1000, 1.0 * pop(T, s(13)), C["tealL"])
        tv(ctx, W / 2 + 250, 1020, 0.62 * pop(T, s(13) + 1.0))
        text(ctx, ">", W / 2, 1000, 160, C["gold"], seg(T, s(13) + 1.6, s(13) + 1.8), pop(T, s(13) + 1.6), stroke=C["ink"], sw=10)
        text(ctx, "PERSONAL REPLY", W / 2 - 230, 1220, 70, C["cream"], seg(T, s(13) + 0.2, s(13) + 0.4), stroke=C["ink"], sw=6)
        text(ctx, "AD", W / 2 + 250, 1220, 90, C["cream"], seg(T, s(13) + 1.0, s(13) + 1.2), stroke=C["ink"], sw=6)
        return
    pill_text(ctx, "AI AUTOMATION", W / 2, 620, 90, C["cream"], C["teal"], seg(T, s(14), s(14) + 0.2), pop(T, s(14)))
    chat_phone(ctx, W / 2, 1060, 1.1 * pop(T, s(14) + 0.3), T, s(14) + 0.3)
    night = seg(T, s(14) + 1.2, s(14) + 2.2)
    ctx.arc(W / 2 + 330, 800, 70 * pop(T, s(14) + 1.0), 0, 6.283); rgba(ctx, C["gold"]); ctx.fill()
    if night > 0:
        ctx.arc(W / 2 + 360, 780, 62 * night, 0, 6.283); rgba(ctx, C["bg1"]); ctx.fill()
    text(ctx, "DAY & NIGHT", W / 2, 1520, 120, C["gold"], seg(T, s(14) + 1.6, s(14) + 1.8), pop(T, s(14) + 1.6),
         stroke=C["ink"], sw=10)


def S6(ctx, t, T, d):   # how fast do you reply? comment -> next story -> follow
    if T < s(17):
        a = 1 - seg(T, s(17) - 0.3, s(17))
        k = pop(T, s(15)) * a
        bubble(ctx, W / 2, 950, 820, 400, k)
        if k > 0.05:
            text(ctx, "HOW FAST", W / 2, 880, 100 * k, C["maroon"])
            text(ctx, "DO YOU REPLY?", W / 2, 1000, 90 * k, C["maroon"])
        pill_text(ctx, "COMMENT", W / 2, 470, 80, C["cream"], C["maroon"], seg(T, s(16), s(16) + 0.2) * a, pop(T, s(16)))
        return
    if T < s(18):
        a = 1 - seg(T, s(18) - 0.3, s(18))
        text(ctx, "NEXT STORY", W / 2, 470, 90, C["gold"], seg(T, s(17), s(17) + 0.2) * a, pop(T, s(17)))
        pill_text(ctx, "NETFLIX", W / 2, 900, 110, C["cream"], C["maroonL"], seg(T, s(17) + 1.0, s(17) + 1.2) * a,
                  pop(T, s(17) + 1.0), padx=60)
        glow(ctx, W / 2, 1250, 300, C["maroonL"], 0.3 * seg(T, s(17) + 2.0, s(17) + 2.3) * a)
        text(ctx, "SAID NO", W / 2, 1250, 130, C["gold"], seg(T, s(17) + 2.0, s(17) + 2.2) * a, pop(T, s(17) + 2.0),
             stroke=C["ink"], sw=10)
        return
    end_card(ctx, T - s(18), T)


def THUMB(ctx):
    bg(ctx, 3.0)
    glow(ctx, W / 2, 1080, 560, C["maroonL"], 0.22)
    pill_text(ctx, "BUSINESS KATHA  •  EP 10", W / 2, 330, 48, C["cream"], C["maroon"], padx=40)
    text(ctx, "186 VIDEO", W / 2, 500, 150, C["cream"], stroke=C["ink"], sw=10)
    text(ctx, "REPLIES", W / 2, 650, 150, C["gold"], stroke=C["ink"], sw=12)
    for i in range(9):
        r, c = divmod(i, 3)
        video_card(ctx, 290 + c * 250, 900 + r * 170, 0.62, [C["maroonL"], C["teal"], C["tealL"]][i % 3], rot=(c - 1) * 0.05)
    text(ctx, "IN 2.5 DAYS", W / 2, 1460, 100, C["gold"], stroke=C["ink"], sw=8)
    pill_text(ctx, "OLD SPICE RESPONSE", W / 2, 1600, 60, C["ink"], C["gold"], padx=40)


def _scenes():
    cuts = [0.0, s(2), s(4), s(7), s(11), s(15)]
    names = [("s1", S1), ("s2", S2), ("s3", S3), ("s4", S4), ("s5", S5), ("s6", S6)]
    end = s(18) + 4.0
    out = []
    for i, (n, f) in enumerate(names):
        a = cuts[i] - (0.15 if i else 0)
        b = (cuts[i + 1] - 0.15) if i + 1 < len(cuts) else max(end, VEND + 1.6)
        out.append((n, f, round(b - a, 3)))
    return out


SCENES = _scenes()

SFX = [(0.05, "whoosh", 1, .35), (0.2, "pop", 1, 900), (0.6, "pop", .8, 1000), (1.2, "boing", .7, None),
       (s(1) + 0.3, "pop", .6, 900), (s(1) + 0.8, "pop", .6, 1000), (s(1) + 1.0, "pop", .8, 1100),
       (s(1) + 1.4, "impact", 1, None), (s(1) + 2.6, "ding", .8, 1320),
       (s(2) - 0.1, "whoosh", 1, .35), (s(2), "pop", 1, 900), (s(2) + 0.6, "pop", .8, 1000), (s(2) + 1.4, "pop", .9, 1100),
       (s(3) + 1.2, "impact", 1, None), (s(3) + 1.25, "ding", .9, 1568),
       (s(4) - 0.1, "whoosh", 1, .35), (s(4) + 0.4, "pop", 1, 900), (s(4) + 1.6, "boing", .8, None),
       (s(5), "whoosh", .8, .4), (s(5) + 0.9, "pop", .8, 900), (s(5) + 1.2, "pop", .8, 1000), (s(5) + 2.6, "pop", .8, 1100),
       (s(5) + 3.0, "ding", .8, 1320), (s(6), "whoosh", .8, .4), (s(6) + 0.9, "pop", 1, 900), (s(6) + 2.4, "pop", 1, 1100),
       (s(7) - 0.1, "whoosh", 1, .35), (s(7), "pop", 1, 900), (s(7) + 1.6, "ding", .7, 1320),
       (s(8), "whoosh", .7, .4), (s(8) + 1.4, "impact", 1, None), (s(8) + 1.45, "ding", .9, 1568),
       (s(9), "whoosh", .8, .4), (s(9) + 1.2, "impact", 1, None), (s(9) + 1.25, "ding", .9, 1760),
       (s(10), "whoosh", .8, .4), (s(10) + 1.0, "pop", 1, 900), (s(10) + 2.8, "impact", 1, None), (s(10) + 2.85, "ding", .9, 1568),
       (s(11) - 0.1, "whoosh", 1, .35), (s(12), "pop", 1, 900), (s(12) + 0.8, "pop", 1, 1000),
       (s(13), "whoosh", .7, .4), (s(13) + 1.6, "ding", .8, 1320), (s(14), "pop", 1, 900), (s(14) + 1.6, "ding", .8, 1568),
       (s(15) - 0.1, "whoosh", 1, .35), (s(16), "pop", 1, 900),
       (s(17), "whoosh", .8, .4), (s(17) + 2.0, "impact", .8, None), (s(18), "whoosh", 1, .4), (s(18) + 0.6, "ding", .7, 1760)]
