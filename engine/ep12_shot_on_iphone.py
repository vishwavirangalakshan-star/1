"""EP12: Apple "Shot on iPhone 6" / World Gallery - customers' photos on giant billboards.
Sources: MacRumors 2 Mar 2015 (campaign launched early March 2015 on billboards, print, transit); Cannes Lions archive
(lovethework.com: non-commissioned, user-created images found by scouring tens of thousands of photos on photo-sharing
platforms); The Next Web 24 Jun 2015 (photos from Flickr and Instagram users with permission, 162 users, 10,000+
installations in 75 cities in 25 countries; Outdoor Grand Prix + five Gold Lions); MacRumors 23 Jun 2015 (Outdoor Lions
Grand Prix); Business Insider (people's own photo displayed in exciting places, shared on social media with #ShotoniPhone6).
Timing: L[i] = start (s) of the beat i in the voice, VEND = end of speech. Scene code uses the global time T.
"""
import math
from tlm import *
from ep08_dominos_turnaround import tv, xmark, check, bubble, chat_phone
from ep07_spotify_wrapped import share_icon

TITLE = "Customers ලාගේ photos billboards වලට දාපු Apple කතාව"

# 0 hook: photos on the biggest billboards | 1 not pros | 2 ordinary customers | 3 2015 March: show the iPhone 6 camera
# 4 no studio photo: Instagram, Flickr, thousands | 5 162 users chosen | 6 with permission | 7 "Shot on iPhone 6"
# 8 25 countries | 9 75 cities | 10 10,000+ billboards | 11 people saw own photo, shared | 12 Cannes Lions Grand Prix
# 13 lesson | 14 your customers = your best ad | 15 photos, reviews on a big screen -> they talk
# 16 LED screen at your shop | 17 would you share? | 18 comment | 19 next story | 20 follow
L = [0.0, 3.23, 5.10, 7.26, 13.36, 21.33, 24.69, 25.71, 28.56, 29.26, 32.42, 35.27, 40.14, 45.85, 46.90, 49.82,
     54.74, 58.12, 61.10, 61.88, 65.41]
VEND = 65.99


def s(i): return L[i]


PHOTOS = [  # (sky top, sky bottom, ground, sun) for little flat "landscape photos"
    ((0.98, 0.55, 0.35), (0.99, 0.80, 0.45), (0.20, 0.30, 0.35), (1.0, 0.95, 0.75)),
    ((0.25, 0.55, 0.85), (0.65, 0.85, 0.95), (0.18, 0.50, 0.38), (1.0, 0.97, 0.80)),
    ((0.35, 0.20, 0.50), (0.90, 0.45, 0.50), (0.12, 0.15, 0.25), (1.0, 0.85, 0.60)),
    ((0.10, 0.45, 0.55), (0.55, 0.85, 0.85), (0.85, 0.75, 0.50), (1.0, 1.0, 0.9)),
]


# ---------- props ----------
def photo(ctx, x, y, w, h, k, a=1.0, rot=0.0, frame=True):
    """A flat landscape photo (sky gradient, sun, hills) centred at x, y."""
    if a <= 0 or w <= 0: return
    top, bot, gnd, sun = PHOTOS[k % len(PHOTOS)]
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    if frame:
        rrect(ctx, -w / 2 - 14, -h / 2 - 14, w + 28, h + 28, 10); rgba(ctx, C["cream"], a); ctx.fill()
    ctx.rectangle(-w / 2, -h / 2, w, h); ctx.clip()
    g = cairo.LinearGradient(0, -h / 2, 0, h / 2)
    g.add_color_stop_rgba(0, *top, a); g.add_color_stop_rgba(1, *bot, a)
    ctx.set_source(g); ctx.paint()
    ctx.arc(w * 0.18, -h * 0.05, h * 0.16, 0, 6.283); rgba(ctx, sun, a); ctx.fill()
    ctx.move_to(-w / 2, h / 2); ctx.line_to(-w / 2, h * 0.15)
    ctx.curve_to(-w * 0.2, -h * 0.05, -w * 0.05, h * 0.05, w * 0.1, h * 0.2)
    ctx.curve_to(w * 0.25, h * 0.05, w * 0.4, -h * 0.02, w / 2, h * 0.1); ctx.line_to(w / 2, h / 2); ctx.close_path()
    rgba(ctx, gnd, a); ctx.fill()
    ctx.restore()


def billboard(ctx, x, y, sc, k, a=1.0, label=True):
    """Billboard on two posts showing photo k, with a small 'SHOT ON IPHONE' line."""
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    for px in (-200, 200):
        rrect(ctx, px - 18, 150, 36, 330, 8); rgba(ctx, C["grey"], a); ctx.fill()
    rrect(ctx, -440, -270, 880, 440, 18); rgba(ctx, C["ink"], a); ctx.fill()
    ctx.restore()
    photo(ctx, x, y - 50 * sc, 840 * sc, 400 * sc, k, a, frame=False)
    if label:
        text(ctx, "SHOT ON IPHONE 6", x - 410 * sc, y + 110 * sc, 40 * sc, C["cream"], a, anchor="l")


def cam_phone(ctx, x, y, sc, k, a=1.0, rot=0.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    rrect(ctx, -115, -220, 230, 440, 34); rgba(ctx, C["ink"], a); ctx.fill()
    ctx.restore()
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    photo(ctx, 0, 0, 200 * sc, 400 * sc, k, a, frame=False)
    ctx.restore()


def studio_cam(ctx, x, y, sc, a=1.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -160, -90, 320, 200, 26); rgba(ctx, C["ink"], a); ctx.fill()
    rrect(ctx, -70, -130, 110, 50, 12); ctx.fill()
    ctx.arc(10, 10, 72, 0, 6.283); rgba(ctx, C["grey"], a); ctx.fill()
    ctx.arc(10, 10, 46, 0, 6.283); rgba(ctx, (0.15, 0.25, 0.35), a); ctx.fill()
    ctx.restore()


def trophy(ctx, x, y, sc, a=1.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    glow(ctx, 0, -40, 300, C["gold"], 0.35 * a)
    ctx.set_line_width(26); rgba(ctx, C["gold"], a)
    for sx in (-1, 1):
        ctx.arc(sx * 120, -90, 60, 0, 6.283); ctx.stroke()
    ctx.move_to(-130, -190); ctx.line_to(130, -190); ctx.curve_to(130, 20, 60, 60, 0, 60)
    ctx.curve_to(-60, 60, -130, 20, -130, -190); ctx.close_path(); ctx.fill()
    rrect(ctx, -25, 50, 50, 90, 6); ctx.fill()
    rrect(ctx, -110, 130, 220, 60, 14); rgba(ctx, (0.93, 0.62, 0.12), a); ctx.fill()
    ctx.restore()


def star(ctx, x, y, r, a=1.0):
    if r <= 0: return
    ctx.save(); ctx.translate(x, y)
    for i in range(11):
        rr = r if i % 2 == 0 else r * 0.45
        ang = -math.pi / 2 + i * math.pi / 5
        (ctx.move_to if i == 0 else ctx.line_to)(rr * math.cos(ang), rr * math.sin(ang))
    ctx.close_path(); rgba(ctx, C["gold"], a); ctx.fill()
    ctx.restore()


# ---------- scenes ----------
def S1(ctx, t, T, d):   # photos on the biggest billboards: not pros, ordinary customers
    billboard(ctx, W / 2, 900, 1.0 * pop(T, 0.2), 0, label=False)
    text(ctx, "BILLBOARDS", W / 2, 440, 130, C["gold"], seg(T, 0.9, 1.1), pop(T, 0.9), stroke=C["ink"], sw=10)
    if T < s(2):
        studio_cam(ctx, W / 2, 1450, 0.9 * pop(T, s(1)))
        xmark(ctx, W / 2, 1450, 0.9, seg(T, s(1) + 1.0, s(1) + 1.4))
        return
    for i in range(3):
        person(ctx, W / 2 + (i - 1) * 190, 1480, 1.6 * pop(T, s(2) + i * 0.15), [C["tealL"], C["cream"], C["maroonL"]][i], T)
    pill_text(ctx, "CUSTOMERS", W / 2, 1640, 76, C["ink"], C["gold"], seg(T, s(2) + 0.6, s(2) + 0.8), pop(T, s(2) + 0.6))


def S2(ctx, t, T, d):   # 2015 March: Apple wanted to show the iPhone 6 camera
    text(ctx, "2015", W / 2, 440, 170, C["gold"], seg(T, s(3), s(3) + 0.2), pop(T, s(3)), stroke=C["ink"], sw=12)
    pill_text(ctx, "APPLE", W / 2, 620, 84, C["cream"], C["maroon"], seg(T, s(3) + 1.2, s(3) + 1.4), pop(T, s(3) + 1.2))
    cam_phone(ctx, W / 2, 1060, 1.2 * pop(T, s(3) + 1.6), 1)
    fl = seg(T, s(3) + 3.6, s(3) + 3.8) * (1 - seg(T, s(3) + 3.8, s(3) + 4.4))
    if fl > 0:
        glow(ctx, W / 2, 1060, 500, C["cream"], 0.6 * fl)
    text(ctx, "IPHONE 6 CAMERA", W / 2, 1500, 100, C["gold"], seg(T, s(3) + 2.4, s(3) + 2.6), pop(T, s(3) + 2.4),
         stroke=C["ink"], sw=8)


def S3(ctx, t, T, d):   # no studio photo; Instagram & Flickr; thousands of photos looked at
    if T < s(4) + 3.7:
        studio_cam(ctx, W / 2, 1000, 1.4 * pop(T, s(4)))
        xmark(ctx, W / 2, 1000, 1.4, seg(T, s(4) + 1.8, s(4) + 2.3))
        text(ctx, "NO STUDIO", W / 2, 1450, 130, C["maroonL"], seg(T, s(4) + 0.6, s(4) + 0.8), pop(T, s(4) + 0.6),
             stroke=C["ink"], sw=10)
        return
    pill_text(ctx, "INSTAGRAM", W / 2 - 200, 450, 64, C["cream"], C["maroon"], seg(T, s(4) + 3.8, s(4) + 4.0), pop(T, s(4) + 3.8))
    pill_text(ctx, "FLICKR", W / 2 + 250, 450, 64, C["cream"], C["teal"], seg(T, s(4) + 4.4, s(4) + 4.6), pop(T, s(4) + 4.4))
    for i in range(16):
        r, c = divmod(i, 4)
        k = pop(T, s(4) + 4.6 + i * 0.07)
        photo(ctx, 210 + c * 220, 700 + r * 190, 170 * k, 130 * k, i, rot=((i * 37) % 7 - 3) * 0.03)
    glow(ctx, W / 2, 1520, 380, C["gold"], 0.3 * seg(T, s(4) + 6.0, s(4) + 6.3))
    text(ctx, "THOUSANDS", W / 2, 1520, 140, C["gold"], seg(T, s(4) + 6.0, s(4) + 6.15), pop(T, s(4) + 6.0), stroke=C["ink"], sw=12)


def S4(ctx, t, T, d):   # 162 users chosen, with permission, "Shot on iPhone 6"
    if T < s(7):
        for i in range(12):
            r, c = divmod(i, 4)
            person(ctx, 240 + c * 200, 760 + r * 240, 1.05 * pop(T, s(5) + 0.1 + i * 0.05),
                   [C["tealL"], C["cream"], C["gold"], C["maroonL"]][i % 4], T)
        n = int(162 * eout(seg(T, s(5) + 0.3, s(5) + 1.8)))
        glow(ctx, W / 2, 440, 340, C["gold"], 0.3 * seg(T, s(5) + 0.3, s(5) + 0.6))
        text(ctx, str(n), W / 2, 440, 200, C["gold"], seg(T, s(5) + 0.3, s(5) + 0.4), pop(T, s(5) + 0.3), stroke=C["ink"], sw=14)
        if T > s(6):
            check(ctx, W / 2, 1520, 1.0, seg(T, s(6), s(6) + 0.5))
            pill_text(ctx, "PERMISSION", W / 2, 1680, 60, C["cream"], C["teal"], seg(T, s(6) + 0.2, s(6) + 0.4), pop(T, s(6) + 0.2))
        return
    billboard(ctx, W / 2, 1000, 1.0 * pop(T, s(7)), 2)
    text(ctx, "SHOT ON", W / 2, 440, 130, C["cream"], seg(T, s(7) + 0.2, s(7) + 0.4), pop(T, s(7) + 0.2), stroke=C["ink"], sw=10)
    text(ctx, "IPHONE 6", W / 2, 590, 150, C["gold"], seg(T, s(7) + 0.8, s(7) + 1.0), pop(T, s(7) + 0.8), stroke=C["ink"], sw=12)


def S5(ctx, t, T, d):   # 25 countries, 75 cities, 10,000+ billboards
    rows = [("25", "COUNTRIES", s(8)), ("75", "CITIES", s(9))]
    for i, (num, lab, t0) in enumerate(rows):
        y = 470 + i * 220
        text(ctx, num, W / 2 - 150, y, 170, C["gold"], seg(T, t0, t0 + 0.2), pop(T, t0), stroke=C["ink"], sw=12)
        text(ctx, lab, W / 2 + 120, y, 90, C["cream"], seg(T, t0 + 0.2, t0 + 0.4), pop(T, t0 + 0.2), stroke=C["ink"], sw=8)
    for i in range(9):
        r, c = divmod(i, 3)
        billboard(ctx, 230 + c * 310, 1010 + r * 190, 0.3 * pop(T, s(10) + 0.2 + i * 0.07), i, label=False)
    n = int(10000 * eout(seg(T, s(10) + 0.4, s(10) + 1.8)))
    if T > s(10) + 0.4:
        glow(ctx, W / 2, 1540, 420, C["gold"], 0.32 * seg(T, s(10) + 0.4, s(10) + 0.7))
        text(ctx, f"{n:,}+", W / 2, 1540, 170, C["gold"], 1, pop(T, s(10) + 0.4), stroke=C["ink"], sw=14)


def S6(ctx, t, T, d):   # people saw their own photo and shared it; Cannes Lions Grand Prix
    if T < s(12):
        billboard(ctx, W / 2, 820, 0.85 * pop(T, s(11)), 3, label=False)
        person(ctx, W / 2 - 220, 1380, 1.8 * pop(T, s(11) + 0.6), C["tealL"], T)
        chat_phone(ctx, W / 2 + 200, 1340, 0.8 * pop(T, s(11) + 1.8), T, s(11) + 1.8)
        for i in range(5):
            k = seg(T, s(11) + 2.6 + i * 0.15, s(11) + 3.4 + i * 0.15)
            if k > 0:
                share_icon(ctx, W / 2 + 200 + 260 * math.cos(-1.2 + i * 0.6) * k, 1340 + 260 * math.sin(-1.2 + i * 0.6) * k - 100 * k,
                           0.5, 1 - seg(k, 0.7, 1.0))
        text(ctx, "SHARED", W / 2, 1640, 120, C["gold"], seg(T, s(11) + 2.6, s(11) + 2.8), pop(T, s(11) + 2.6), stroke=C["ink"], sw=10)
        return
    trophy(ctx, W / 2, 1050, 1.6 * pop(T, s(12) + 0.4))
    for i in range(6):
        ang = T * 0.8 + i * 1.047
        star(ctx, W / 2 + 380 * math.cos(ang), 1000 + 300 * math.sin(ang), 30 * pop(T, s(12) + 2.2 + i * 0.08))
    text(ctx, "CANNES LIONS", W / 2, 440, 120, C["cream"], seg(T, s(12) + 1.6, s(12) + 1.8), pop(T, s(12) + 1.6), stroke=C["ink"], sw=10)
    glow(ctx, W / 2, 1520, 380, C["gold"], 0.3 * seg(T, s(12) + 2.2, s(12) + 2.5))
    text(ctx, "GRAND PRIX", W / 2, 1520, 150, C["gold"], seg(T, s(12) + 2.2, s(12) + 2.35), pop(T, s(12) + 2.2), stroke=C["ink"], sw=12)


def S7(ctx, t, T, d):   # lesson: customers are your best ad; their photos/reviews on a big screen; LED screen at your shop
    text(ctx, "LESSON", W / 2, 400, 110, C["gold"], seg(T, s(13), s(13) + 0.2), pop(T, s(13)), stroke=C["ink"], sw=8)
    if T < s(15):
        for i in range(3):
            person(ctx, W / 2 + (i - 1) * 220, 1050, 2.0 * pop(T, s(14) + i * 0.15), [C["tealL"], C["cream"], C["gold"]][i], T)
        medal(ctx, W / 2, 750, 0.55 * pop(T, s(14) + 1.6))
        text(ctx, "BEST AD", W / 2, 1450, 150, C["gold"], seg(T, s(14) + 1.6, s(14) + 1.8), pop(T, s(14) + 1.6), stroke=C["ink"], sw=12)
        return
    if T < s(16):
        k = pop(T, s(15) + 0.3)
        ctx.save()
        rrect(ctx, W / 2 - 420 * k, 760 - 240 * k, 840 * k, 480 * k, 20 * k); rgba(ctx, C["ink"]); ctx.fill()
        ctx.restore()
        photo(ctx, W / 2 - 200, 760, 360 * k, 380 * k, 0, frame=False)
        if k > 0.05:
            rrect(ctx, W / 2 + 10, 600, 380 * k, 320 * k, 16 * k); rgba(ctx, C["cream"]); ctx.fill()
            for j in range(5):
                star(ctx, W / 2 + 60 + j * 70, 680, 28 * pop(T, s(15) + 1.0 + j * 0.1))
            for j in range(3):
                rrect(ctx, W / 2 + 50, 760 + j * 45, (300 - j * 60) * seg(T, s(15) + 1.4, s(15) + 1.8), 22, 11); rgba(ctx, C["grey"]); ctx.fill()
        pill_text(ctx, "PHOTOS", W / 2 - 210, 1150, 64, C["cream"], C["teal"], seg(T, s(15) + 0.4, s(15) + 0.6), pop(T, s(15) + 0.4))
        pill_text(ctx, "REVIEWS", W / 2 + 210, 1150, 64, C["cream"], C["maroon"], seg(T, s(15) + 1.0, s(15) + 1.2), pop(T, s(15) + 1.0))
        text(ctx, "BIG SCREEN", W / 2, 1450, 140, C["gold"], seg(T, s(15) + 2.0, s(15) + 2.2), pop(T, s(15) + 2.0), stroke=C["ink"], sw=10)
        return
    shop(ctx, W / 2, 1180, 1.5 * pop(T, s(16)), "YOUR SHOP", C["teal"])
    k = pop(T, s(16) + 0.8)
    if k > 0:
        rrect(ctx, W / 2 - 300 * k, 760 - 170 * k, 600 * k, 340 * k, 16 * k); rgba(ctx, C["ink"]); ctx.fill()
        photo(ctx, W / 2, 760, 560 * k, 300 * k, int(T * 0.8) % 4, frame=False)
    glow(ctx, W / 2, 1560, 360, C["gold"], 0.3 * seg(T, s(16) + 1.2, s(16) + 1.5))
    text(ctx, "LED SCREEN", W / 2, 1560, 140, C["gold"], seg(T, s(16) + 1.2, s(16) + 1.35), pop(T, s(16) + 1.2), stroke=C["ink"], sw=12)


def S8(ctx, t, T, d):   # would you share it? comment -> next story -> follow
    if T < s(19):
        a = 1 - seg(T, s(19) - 0.3, s(19))
        k = pop(T, s(17)) * a
        bubble(ctx, W / 2, 950, 820, 400, k)
        if k > 0.05:
            text(ctx, "WOULD YOU", W / 2, 880, 100 * k, C["maroon"])
            text(ctx, "SHARE IT?", W / 2, 1000, 110 * k, C["maroon"])
        pill_text(ctx, "COMMENT", W / 2, 470, 80, C["cream"], C["maroon"], seg(T, s(18), s(18) + 0.2) * a, pop(T, s(18)))
        return
    if T < s(20):
        a = 1 - seg(T, s(20) - 0.3, s(20))
        text(ctx, "NEXT STORY", W / 2, 470, 90, C["gold"], seg(T, s(19), s(19) + 0.2) * a, pop(T, s(19)))
        k = pop(T, s(19) + 0.6) * a
        if k > 0.02:
            ctx.save(); ctx.translate(W / 2, 1000); ctx.scale(k, k)
            ctx.move_to(-150, -170); ctx.line_to(150, -170); ctx.line_to(120, 200); ctx.line_to(-120, 200); ctx.close_path()
            rgba(ctx, C["cream"]); ctx.fill()
            rrect(ctx, -170, -220, 340, 60, 16); rgba(ctx, C["teal"]); ctx.fill()
            ctx.restore()
            text(ctx, "YOUR NAME?", W / 2, 1020, 62 * k, C["maroon"], seg(T, s(19) + 1.4, s(19) + 1.6) * a)
        pill_text(ctx, "STARBUCKS", W / 2, 1400, 90, C["ink"], C["gold"], seg(T, s(19) + 0.4, s(19) + 0.6) * a, pop(T, s(19) + 0.4), padx=50)
        return
    end_card(ctx, T - s(20), T)


def THUMB(ctx):
    bg(ctx, 3.0)
    glow(ctx, W / 2, 1000, 560, C["gold"], 0.2)
    pill_text(ctx, "BUSINESS KATHA  •  EP 12", W / 2, 330, 48, C["cream"], C["maroon"], padx=40)
    text(ctx, "YOUR PHOTO", W / 2, 500, 150, C["cream"], stroke=C["ink"], sw=10)
    text(ctx, "ON A BILLBOARD", W / 2, 650, 130, C["gold"], stroke=C["ink"], sw=12)
    billboard(ctx, W / 2, 1000, 1.05, 0)
    cam_phone(ctx, W / 2 + 330, 1300, 0.6, 0, rot=0.15)
    text(ctx, "10,000+ BILLBOARDS", W / 2, 1480, 90, C["gold"], stroke=C["ink"], sw=8)
    pill_text(ctx, "SHOT ON IPHONE", W / 2, 1610, 60, C["ink"], C["gold"], padx=40)


def _scenes():
    cuts = [0.0, s(3), s(4), s(5), s(8), s(11), s(13), s(17)]
    names = [("s1", S1), ("s2", S2), ("s3", S3), ("s4", S4), ("s5", S5), ("s6", S6), ("s7", S7), ("s8", S8)]
    end = s(20) + 4.0
    out = []
    for i, (n, f) in enumerate(names):
        a = cuts[i] - (0.15 if i else 0)
        b = (cuts[i + 1] - 0.15) if i + 1 < len(cuts) else max(end, VEND + 1.6)
        out.append((n, f, round(b - a, 3)))
    return out


SCENES = _scenes()

SFX = [(0.05, "whoosh", 1, .35), (0.2, "pop", 1, 900), (0.9, "impact", .9, None), (0.95, "ding", .8, 1320),
       (s(1), "pop", .9, 1000), (s(1) + 1.0, "thump", .9, None), (s(2), "pop", .8, 900), (s(2) + 0.6, "ding", .8, 1568),
       (s(3) - 0.1, "whoosh", 1, .35), (s(3), "pop", 1, 900), (s(3) + 1.2, "pop", .9, 1000), (s(3) + 2.4, "ding", .8, 1320),
       (s(3) + 3.6, "impact", .6, None),
       (s(4) - 0.1, "whoosh", 1, .35), (s(4), "pop", 1, 900), (s(4) + 1.8, "thump", .9, None),
       (s(4) + 3.8, "pop", 1, 1000), (s(4) + 4.4, "pop", 1, 1100), (s(4) + 4.6, "whoosh", .7, .4),
       (s(4) + 6.0, "impact", 1, None), (s(4) + 6.05, "ding", .9, 1568),
       (s(5) - 0.1, "whoosh", 1, .35), (s(5) + 0.3, "impact", 1, None), (s(6), "ding", .8, 1320),
       (s(7), "whoosh", .8, .4), (s(7) + 0.2, "pop", 1, 900), (s(7) + 0.8, "pop", 1, 1100),
       (s(8) - 0.1, "whoosh", 1, .35), (s(8), "pop", 1, 900), (s(9), "pop", 1, 1000),
       (s(10) + 0.2, "whoosh", .7, .4), (s(10) + 0.4, "impact", 1, None), (s(10) + 0.45, "ding", .9, 1760),
       (s(11) - 0.1, "whoosh", 1, .35), (s(11) + 0.6, "pop", .9, 900), (s(11) + 2.6, "ding", .8, 1320),
       (s(12), "whoosh", .8, .4), (s(12) + 0.4, "pop", 1, 900), (s(12) + 2.2, "impact", 1, None), (s(12) + 2.25, "ding", .9, 1568),
       (s(13) - 0.1, "whoosh", 1, .35), (s(13), "pop", 1, 900), (s(14) + 1.6, "ding", .9, 1320),
       (s(15), "whoosh", .7, .4), (s(15) + 0.4, "pop", .9, 900), (s(15) + 1.0, "pop", .9, 1000), (s(15) + 2.0, "ding", .8, 1568),
       (s(16), "whoosh", .8, .4), (s(16) + 0.8, "pop", 1, 1000), (s(16) + 1.2, "impact", 1, None), (s(16) + 1.25, "ding", .9, 1760),
       (s(17) - 0.1, "whoosh", 1, .35), (s(17), "pop", 1, 900), (s(18), "pop", 1, 1000),
       (s(19), "whoosh", .8, .4), (s(19) + 0.4, "pop", .9, 1000), (s(20), "whoosh", 1, .4), (s(20) + 0.6, "ding", .7, 1760)]
