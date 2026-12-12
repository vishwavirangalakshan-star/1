"""EP03: KFC UK chicken shortage (Feb 2018) and the "FCK" apology ad.
Sources: CNN Money 2018-02-23 (kfc-apology-ad-shortage-chicken), Fortune 2018-02-23 (kfc-chicken-shortage-apology),
Fortune 2018-02-20 (kfc-still-shut-uk), HuffPost UK (kfc-apologises_uk_5a8fefece4b01e9e56ba7335).
Facts: switched delivery to DHL; ~900 UK restaurants; 575 (Fortune) to ~800 (CNN) closed on the Monday -> "more than half";
"thought to cost GBP 1 million a day" (Fortune); full-page newspaper ad, empty bucket reading FCK,
"A chicken restaurant without any chicken. It's not ideal."; called a "masterclass in PR crisis management" on Twitter.

All times are absolute (voice time). L = start of each spoken sentence (see content/scripts/ep03_kfc_fck.txt)."""
import math
from tlm import *

TITLE = "Chicken නැති chicken කඩය: KFC 'FCK' සමාව"

# sentence starts (s): 0 hook, 1 question, 2 2018 UK, 3 DHL, 4 no chicken came, 5 ~900 shops >half closed,
# 6 GBP 1M/day, 7 angry, 8 what did KFC do, 9 sorry not normal, 10 newspaper bucket, 11 FCK, 12 quote,
# 13 people laughed/shared, 14 masterclass, 15 lesson don't hide, 16 honest fast your style, 17 mistake->marketing,
# 18 question, 19 comment, 20 next story, 21 follow
L = [0.2 + 3.0 * i for i in range(22)]
END = 66.5          # voice end


def bucket(ctx, x, y, s, a=1.0):
    if s <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.push_group()
    ctx.move_to(-170, -170); ctx.line_to(170, -170); ctx.line_to(125, 190); ctx.line_to(-125, 190); ctx.close_path()
    rgba(ctx, C["cream"]); ctx.fill()
    for i in range(-2, 3):
        x0, x1 = i * 68 - 17, i * 68 + 17
        ctx.move_to(x0, -170); ctx.line_to(x1, -170); ctx.line_to(x1 * 0.735, 190); ctx.line_to(x0 * 0.735, 190); ctx.close_path()
        rgba(ctx, C["maroonL"]); ctx.fill()
    rrect(ctx, -185, -200, 370, 44, 20); rgba(ctx, C["cream"]); ctx.fill()
    rrect(ctx, -150, -120, 300, 160, 30); rgba(ctx, C["cream"]); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()


def drumstick(ctx, x, y, s, rot=0.4):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 0.82); ctx.arc(0, -40, 110, 0, 6.283); ctx.restore()
    rgba(ctx, (0.78, 0.46, 0.16)); ctx.fill()
    rrect(ctx, -22, 40, 44, 120, 20); rgba(ctx, C["cream"]); ctx.fill()
    for bx in (-22, 22):
        ctx.arc(bx, 165, 26, 0, 6.283); ctx.fill()
    ctx.arc(-40, -70, 26, 0, 6.283); rgba(ctx, (0.92, 0.66, 0.30)); ctx.fill()
    ctx.restore()


def truck(ctx, x, y, s, label="DHL"):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -260, -170, 340, 210, 14); rgba(ctx, C["gold"]); ctx.fill()
    rrect(ctx, 90, -110, 150, 150, 20); rgba(ctx, C["maroonL"]); ctx.fill()
    rrect(ctx, 130, -90, 85, 60, 10); rgba(ctx, (0.55, 0.78, 0.80)); ctx.fill()
    for wx in (-170, 0, 170):
        ctx.arc(wx, 50, 42, 0, 6.283); rgba(ctx, C["ink"]); ctx.fill()
        ctx.arc(wx, 50, 16, 0, 6.283); rgba(ctx, C["grey"]); ctx.fill()
    ctx.restore()
    text(ctx, label, x - 90 * s, y - 65 * s, 110 * s, C["maroon"])


def cross(ctx, x, y, r, k, col=None):
    if k <= 0: return
    ctx.set_line_width(30); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgba(ctx, col or C["maroonL"])
    ctx.move_to(x - r, y - r); ctx.line_to(x - r + 2 * r * min(1, k * 2), y - r + 2 * r * min(1, k * 2)); ctx.stroke()
    if k > 0.5:
        q = (k - 0.5) * 2
        ctx.move_to(x + r, y - r); ctx.line_to(x + r - 2 * r * q, y - r + 2 * r * q); ctx.stroke()


def mini_shop(ctx, x, y, s, closed):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -50, -40, 100, 80, 8); rgba(ctx, C["cream"] if closed < 0.5 else (0.30, 0.32, 0.33)); ctx.fill()
    rrect(ctx, -58, -62, 116, 30, 8); rgba(ctx, C["maroonL"] if closed < 0.5 else (0.22, 0.24, 0.25)); ctx.fill()
    rrect(ctx, -14, -5, 28, 45, 4); rgba(ctx, C["teal"] if closed < 0.5 else C["ink"]); ctx.fill()
    ctx.restore()


def newspaper(ctx, x, y, s, rot=-0.04):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -380, -470, 760, 940, 14); rgba(ctx, (0.93, 0.92, 0.88)); ctx.fill()
    rgba(ctx, (0.70, 0.70, 0.68))
    ctx.rectangle(-340, -440, 680, 10); ctx.fill()
    ctx.restore()


def angry_bubble(ctx, x, y, s):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -110, -70, 220, 140, 40); rgba(ctx, C["maroonL"]); ctx.fill()
    ctx.move_to(-40, 60); ctx.line_to(-80, 120); ctx.line_to(0, 66); ctx.close_path(); ctx.fill()
    ctx.restore()
    text(ctx, "#!@?", x, y, 70 * s, C["cream"])


def heart(ctx, x, y, s, col):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 60); ctx.curve_to(-120, -20, -60, -110, 0, -50); ctx.curve_to(60, -110, 120, -20, 0, 60)
    rgba(ctx, col); ctx.fill(); ctx.restore()


def S1(ctx, t, T, d):  # hook: a chicken shop with no chicken. imagine?
    shop(ctx, W / 2, 1050, 1.6 * pop(T, L[0]), "CHICKEN", C["maroonL"])
    text(ctx, "NO CHICKEN", W / 2, 470, 140, C["gold"], seg(T, L[0] + 0.9, L[0] + 1.1), pop(T, L[0] + 0.9), stroke=C["ink"], sw=12)
    cross(ctx, W / 2, 1040, 140, seg(T, L[0] + 1.0, L[0] + 1.5))
    if T > L[1]:
        qmark(ctx, 880, 760, 1.4 * pop(T, L[1]), 1)


def S2(ctx, t, T, d):  # 2018 UK, new delivery partner DHL, first week no chicken
    text(ctx, "UK  2018", W / 2, 470, 130, C["cream"], seg(T, L[2], L[2] + 0.2), pop(T, L[2]))
    pill_text(ctx, "KFC", W / 2, 650, 80, C["cream"], C["maroon"], seg(T, L[2] + 0.5, L[2] + 0.7), pop(T, L[2] + 0.5), padx=50)
    if T > L[3] - 0.2:
        drive = eout(seg(T, L[3] - 0.2, L[3] + 0.9))
        stall = math.sin(T * 30) * 6 * seg(T, L[4], L[4] + 0.2)
        truck(ctx, -300 + 830 * drive + stall, 1060, 1.3)
        pill_text(ctx, "NEW DELIVERY PARTNER", W / 2, 1340, 58, C["ink"], C["gold"], seg(T, L[3], L[3] + 0.2), pop(T, L[3]), padx=36)
    if T > L[4]:
        a = seg(T, L[4], L[4] + 0.2)
        rgba(ctx, C["bg2"], 0.75 * a); ctx.rectangle(0, 0, W, H); ctx.fill()
        drumstick(ctx, W / 2, 1000, 1.3 * pop(T, L[4]))
        cross(ctx, W / 2, 990, 190, seg(T, L[4] + 0.5, L[4] + 1.0))
        text(ctx, "NO CHICKEN", W / 2, 1400, 120, C["gold"], seg(T, L[4] + 0.5, L[4] + 0.7), pop(T, L[4] + 0.5), stroke=C["ink"], sw=10)


def S3(ctx, t, T, d):  # ~900 shops, more than half closed; GBP 1M a day; angry customers
    if T < L[7] - 0.1:
        k = pop(T, L[5])
        text(ctx, "~900 SHOPS", W / 2, 470, 130, C["cream"], seg(T, L[5], L[5] + 0.2), k)
        for i in range(30):
            r, c = divmod(i, 6)
            closed = 1 if (i * 7) % 30 < 17 and T > L[5] + 1.2 + (i % 6) * 0.08 else 0
            mini_shop(ctx, 160 + c * 152, 720 + r * 140, 0.95 * pop(T, L[5] + 0.1 + i * 0.015), closed)
        pill_text(ctx, "MORE THAN HALF CLOSED", W / 2, 1480, 60, C["cream"], C["maroonL"], seg(T, L[5] + 1.6, L[5] + 1.8), pop(T, L[5] + 1.6), padx=36)
        if T > L[6]:
            a = seg(T, L[6], L[6] + 0.2)
            rgba(ctx, C["bg2"], 0.85 * a); ctx.rectangle(0, 0, W, H); ctx.fill()
            glow(ctx, W / 2, 1000, 450, C["maroonL"], 0.25 * a)
            text(ctx, "£1 MILLION", W / 2, 960, 170, C["gold"], a, pop(T, L[6] + 0.1), stroke=C["ink"], sw=12)
            text(ctx, "LOSS A DAY", W / 2, 1130, 90, C["cream"], seg(T, L[6] + 0.6, L[6] + 0.8))
        return
    text(ctx, "ANGRY CUSTOMERS", W / 2, 470, 110, C["maroonL"], seg(T, L[7], L[7] + 0.2), pop(T, L[7]), stroke=C["ink"], sw=8)
    for i, (px, py) in enumerate([(300, 1250), (540, 1300), (780, 1250)]):
        person(ctx, px, py, 1.5 * pop(T, L[7] + 0.1 + i * 0.1), [C["tealL"], C["gold"], C["maroonL"]][i], T)
    for i, (bx, by) in enumerate([(250, 860), (560, 760), (830, 900)]):
        angry_bubble(ctx, bx, by + math.sin(T * 5 + i) * 8, 1.0 * pop(T, L[7] + 1.0 + i * 0.25))


def S4(ctx, t, T, d):  # what did KFC do? sorry, not the normal way. newspaper ad, bucket, FCK, quote
    if T < L[10] - 0.1:
        text(ctx, "WHAT DID", W / 2, 700, 130, C["cream"], seg(T, L[8], L[8] + 0.2), pop(T, L[8]))
        text(ctx, "KFC DO?", W / 2, 860, 150, C["gold"], seg(T, L[8] + 0.4, L[8] + 0.6), pop(T, L[8] + 0.4), stroke=C["ink"], sw=10)
        if T > L[9]:
            pill_text(ctx, "SORRY", W / 2, 1150, 100, C["cream"], C["maroon"], seg(T, L[9], L[9] + 0.2), pop(T, L[9]), padx=60)
            text(ctx, "NOT THE NORMAL WAY", W / 2, 1360, 74, C["gold"], seg(T, L[9] + 1.2, L[9] + 1.4), pop(T, L[9] + 1.2))
        return
    newspaper(ctx, W / 2, 1000, 1.0 * pop(T, L[10], 0.5))
    pill_text(ctx, "FULL PAGE AD", W / 2, 400, 70, C["cream"], C["teal"], seg(T, L[10], L[10] + 0.2), pop(T, L[10]))
    bucket(ctx, W / 2, 900, 1.25 * pop(T, L[10] + 1.0))
    # letters: K F C -> F C K
    k = eio(seg(T, L[11] + 0.3, L[11] + 1.3))
    if T > L[10] + 1.2:
        la = seg(T, L[10] + 1.2, L[10] + 1.4)
        xs = {"K": (-120, 120), "F": (0, -120), "C": (120, 0)}
        for ch, (x0, x1) in xs.items():
            x = W / 2 + x0 + (x1 - x0) * k
            yy = 850 - math.sin(math.pi * k) * (90 if ch == "K" else 0)
            text(ctx, ch, x, yy, 150, C["ink"], la)
    if T > L[11] + 1.3:
        glow(ctx, W / 2, 850, 380, C["gold"], 0.25 * (1 - seg(T, L[11] + 1.3, L[11] + 2.5)))
    if T > L[12]:
        a = seg(T, L[12], L[12] + 0.3)
        text(ctx, "A CHICKEN RESTAURANT", W / 2, 1220, 64, C["ink"], a)
        text(ctx, "WITHOUT ANY CHICKEN.", W / 2, 1300, 64, C["ink"], seg(T, L[12] + 1.0, L[12] + 1.3))
        text(ctx, "IT'S NOT IDEAL.", W / 2, 1400, 70, C["maroonL"], seg(T, L[12] + 2.2, L[12] + 2.4), pop(T, L[12] + 2.2))


def S5(ctx, t, T, d):  # people laughed & shared; PR masterclass; lesson
    if T < L[15] - 0.1:
        text(ctx, "SHARED", W / 2, 470, 140, C["gold"], seg(T, L[13] + 0.8, L[13] + 1.0), pop(T, L[13] + 0.8), stroke=C["ink"], sw=10)
        phone(ctx, W / 2, 1000, 1.5 * pop(T, L[13]))
        for i in range(7):
            p = ((T - L[13]) * 0.6 + i / 7) % 1
            if T > L[13] + 0.3:
                heart(ctx, W / 2 + math.sin(i * 2.3) * 130 + 60, 1250 - p * 520, 0.5 * (1 - p) + 0.1, [C["maroonL"], C["gold"], C["tealL"]][i % 3])
        if T > L[14]:
            a = seg(T, L[14], L[14] + 0.2)
            rgba(ctx, C["bg2"], 0.85 * a); ctx.rectangle(0, 0, W, H); ctx.fill()
            medal(ctx, W / 2, 1000, 1.0 * pop(T, L[14] + 0.1))
            text(ctx, "PR MASTERCLASS", W / 2, 1400, 100, C["gold"], seg(T, L[14] + 1.2, L[14] + 1.4), pop(T, L[14] + 1.2), stroke=C["ink"], sw=10)
        return
    if T < L[17] - 0.1:
        text(ctx, "DON'T HIDE IT", W / 2, 470, 130, C["cream"], seg(T, L[15] + 0.6, L[15] + 0.8), pop(T, L[15] + 0.6))
        items = [("HONEST", L[16]), ("FAST", L[16] + 1.0), ("YOUR STYLE", L[16] + 2.0)]
        for i, (s, at) in enumerate(items):
            y = 820 + i * 220; kk = pop(T, at)
            if kk > 0:
                rrect(ctx, W / 2 - 380, y - 75, 760, 150, 40); rgba(ctx, C["cream"], min(1, kk)); ctx.fill()
                text(ctx, s, W / 2 + 30, y, 74, C["teal"], min(1, kk), kk)
                ctx.arc(W / 2 - 310, y, 34, 0, 6.283); rgba(ctx, C["maroon"], min(1, kk)); ctx.fill()
        return
    text(ctx, "MISTAKE", W / 2, 760, 140, C["cream"], seg(T, L[17], L[17] + 0.2), pop(T, L[17]))
    text(ctx, "↓", W / 2, 930, 120, C["gold"], seg(T, L[17] + 0.5, L[17] + 0.7), font="Poppins", bold=True)
    glow(ctx, W / 2, 1110, 420, C["gold"], 0.25 * seg(T, L[17] + 1.0, L[17] + 1.4))
    text(ctx, "MARKETING", W / 2, 1110, 160, C["gold"], seg(T, L[17] + 1.0, L[17] + 1.2), pop(T, L[17] + 1.0), stroke=C["ink"], sw=12)


def S6(ctx, t, T, d):  # question, comment, next story, follow
    if T < L[20] - 0.1:
        k = pop(T, L[18]) * (1 - seg(T, L[20] - 0.4, L[20] - 0.1))
        ctx.save(); ctx.translate(W / 2, 950); ctx.scale(max(k, 1e-3), max(k, 1e-3))
        rrect(ctx, -400, -230, 800, 400, 60); rgba(ctx, C["cream"]); ctx.fill()
        ctx.move_to(-180, 160); ctx.line_to(-260, 290); ctx.line_to(-60, 160); ctx.close_path(); ctx.fill()
        ctx.restore()
        if k > 0.02:
            text(ctx, "YOUR MISTAKE?", W / 2, 880, 90 * k, C["maroon"])
            for i in range(3):
                yy = 1010 - abs(math.sin(T * 6 + i * 0.8)) * 22
                rgba(ctx, C["teal"], min(1, k)); ctx.arc(W / 2 - 70 + i * 70, yy, 22 * k, 0, 6.283); ctx.fill()
        pill_text(ctx, "COMMENT", W / 2, 470, 80, C["cream"], C["maroon"], seg(T, L[19], L[19] + 0.2) * (1 - seg(T, L[20] - 0.4, L[20] - 0.1)), pop(T, L[19]))
        return
    if T < L[21] - 0.1:
        a = 1 - seg(T, L[21] - 0.4, L[21] - 0.1)
        text(ctx, "NEXT STORY", W / 2, 470, 90, C["gold"], seg(T, L[20], L[20] + 0.2) * a, pop(T, L[20]))
        ctx.save(); ctx.translate(W / 2, 950); k = pop(T, L[20] + 0.2) * a; ctx.scale(max(k, 1e-3), max(k, 1e-3))
        rrect(ctx, -420, -230, 840, 460, 50); rgba(ctx, C["ink"], 0.85); ctx.fill()
        ctx.restore()
        text(ctx, "YOUR NAME", W / 2, 880, 110, C["cream"], seg(T, L[20] + 0.8, L[20] + 1.0) * a)
        text(ctx, "ON A BOTTLE?", W / 2, 1020, 110, C["gold"], seg(T, L[20] + 1.3, L[20] + 1.5) * a, pop(T, L[20] + 1.3))
        return
    end_card(ctx, T - L[21] + 0.1, T)


def build():
    cuts = [0, L[2] - 0.15, L[5] - 0.15, L[8] - 0.15, L[13] - 0.15, L[18] - 0.15, END + 2.0]
    fns = [S1, S2, S3, S4, S5, S6]
    return [(f"s{i + 1}", fns[i], cuts[i + 1] - cuts[i]) for i in range(6)], cuts


SCENES, CUTS = build()

SFX = ([(c, "whoosh", 1, .35) for c in CUTS[:-1]] +
       [(L[0] + 0.1, "pop", 1, 900), (L[0] + 1.0, "thump", .8, None), (L[1], "boing", .8, None),
        (L[2], "pop", 1, 800), (L[3], "whoosh", .7, .5), (L[4], "impact", .8, None),
        (L[5], "pop", 1, 900), (L[5] + 1.3, "thump", .7, None), (L[6] + 0.1, "impact", .9, None), (L[6] + 0.15, "ding", .8, 1568),
        (L[7] + 1.0, "pop", 1, 700), (L[7] + 1.25, "pop", 1, 800), (L[7] + 1.5, "pop", 1, 900),
        (L[8] + 0.4, "pop", 1, 800), (L[9], "pop", 1, 1000),
        (L[10], "whoosh", .8, .4), (L[10] + 1.0, "pop", 1, 700), (L[11] + 1.3, "impact", .9, None), (L[11] + 1.35, "ding", 1, 1320),
        (L[12] + 2.2, "pop", 1, 1100), (L[13] + 0.8, "ding", .8, 1568), (L[14] + 0.1, "impact", .7, None),
        (L[15] + 0.6, "thump", .8, None), (L[16], "pop", 1, 700), (L[16] + 1.0, "pop", 1, 850), (L[16] + 2.0, "pop", 1, 1000),
        (L[17] + 1.0, "ding", 1, 1760), (L[18], "pop", 1, 700), (L[20] + 1.3, "pop", 1, 900),
        (L[21] - 0.1, "whoosh", 1, .4), (L[21] + 0.4, "ding", .7, 1760)])
