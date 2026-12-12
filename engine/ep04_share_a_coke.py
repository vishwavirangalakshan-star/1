"""EP04: Coca-Cola "Share a Coke" (Australia, 2011).
Sources: The Coca-Cola Company, "How a campaign got its start down under" (2014-09-25);
Adweek, "Share a Coke campaign grows sales for first time in 10 years"; Wikipedia "Share a Coke".
Facts used: began in Australia in 2011; started with the 150 most popular names; that summer more than 250 million
named bottles and cans sold in a nation of just under 23 million; later reached more than 70 countries (Coca-Cola, Adweek).
No logos/contour bottle: a generic soda bottle with a name label.

All times are absolute (voice time). L = start of each spoken sentence (see content/scripts/ep04_share_a_coke.txt)."""
import math
from tlm import *

TITLE = "Bottle එකේ ඔයාගේ නම: Share a Coke"

# 0 hook, 1 2011 Australia, 2 tried an idea, 3 names on the label, 4 150 names, 5 "Share a Coke with",
# 6 searched own name, 7 friends' names, 8 photos on social media, 9 that summer <23M people,
# 10 250M+ sold, 11 70+ countries, 12 lesson: name, 13 call by name / reply fast, 14 question, 15 comment,
# 16 next story, 17 follow
L = [0.2 + 3.4 * i for i in range(18)]
END = 61.5

NAMES = ["KASUN", "NIMALI", "SAMAN", "DILINI", "RUWAN", "AMALI"]


def bottle(ctx, x, y, s, name="", a=1.0, rot=0.0, lab=C["maroonL"]):
    if s <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.push_group()
    # straight-sided generic soda bottle
    ctx.move_to(-28, -300); ctx.line_to(28, -300); ctx.line_to(30, -230)
    ctx.curve_to(95, -170, 100, -120, 100, -60); ctx.line_to(100, 260)
    ctx.curve_to(100, 290, 80, 300, 60, 300); ctx.line_to(-60, 300); ctx.curve_to(-80, 300, -100, 290, -100, 260)
    ctx.line_to(-100, -60); ctx.curve_to(-100, -120, -95, -170, -30, -230); ctx.close_path()
    rgba(ctx, (0.22, 0.10, 0.07)); ctx.fill()
    rrect(ctx, -34, -330, 68, 40, 8); rgba(ctx, C["maroonL"]); ctx.fill()
    ctx.rectangle(-100, -10, 200, 150); rgba(ctx, lab); ctx.fill()
    rrect(ctx, 50, -40, 16, 260, 8); rgba(ctx, (1, 1, 1), 0.18); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()
    if name:
        ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
        fs = 56 if len(name) <= 6 else 44
        text(ctx, name, 0, 65 * s, fs * s, C["cream"], a)
        ctx.restore()


def magnifier(ctx, x, y, s):
    if s <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    rgba(ctx, C["cream"]); ctx.arc(0, 0, 80, 0, 6.283); ctx.stroke()
    rgba(ctx, (0.55, 0.78, 0.80), 0.35); ctx.arc(0, 0, 68, 0, 6.283); ctx.fill()
    rgba(ctx, C["gold"]); ctx.move_to(60, 60); ctx.line_to(150, 150); ctx.stroke()
    ctx.restore()


def globe(ctx, x, y, r, T):
    ctx.arc(x, y, r, 0, 6.283); rgba(ctx, C["teal"]); ctx.fill()
    ctx.save(); ctx.arc(x, y, r, 0, 6.283); ctx.clip()
    rgba(ctx, C["tealL"])
    for i, (ox, oy, w, h) in enumerate([(-0.5, -0.3, 0.5, 0.35), (0.1, -0.5, 0.45, 0.3), (0.2, 0.1, 0.35, 0.5), (-0.6, 0.25, 0.4, 0.3)]):
        xx = x + ((ox + T * 0.05 + 1.5) % 2.0 - 1.0) * r * 1.3
        ctx.save(); ctx.translate(xx, y + oy * r); ctx.scale(w * r, h * r); ctx.arc(0, 0, 1, 0, 6.283); ctx.restore(); ctx.fill()
    ctx.restore()
    ctx.set_line_width(6); rgba(ctx, C["cream"], 0.5); ctx.arc(x, y, r, 0, 6.283); ctx.stroke()


def S1(ctx, t, T, d):  # would you walk past a bottle with your name?
    glow(ctx, W / 2, 1000, 420, C["gold"], 0.25 * seg(T, L[0] + 0.5, L[0] + 1.0))
    bottle(ctx, W / 2, 1050, 1.5 * pop(T, L[0] + 0.1), "YOUR NAME", lab=C["maroonL"])
    text(ctx, "YOUR NAME?", W / 2, 470, 140, C["gold"], seg(T, L[0] + 0.9, L[0] + 1.1), pop(T, L[0] + 0.9), stroke=C["ink"], sw=12)
    if T > L[0] + 2.0:
        qmark(ctx, 850, 700, 1.3 * pop(T, L[0] + 2.0), 1)


def S2(ctx, t, T, d):  # 2011 Australia; an idea; names on label; 150 names; "Share a Coke with"
    if T < L[3] - 0.1:
        text(ctx, "AUSTRALIA", W / 2, 470, 130, C["cream"], seg(T, L[1], L[1] + 0.2), pop(T, L[1]))
        pill_text(ctx, "2011", W / 2, 650, 80, C["ink"], C["gold"], seg(T, L[1] + 0.3, L[1] + 0.5), pop(T, L[1] + 0.3), padx=50)
        pin(ctx, W / 2, 1100, 2.2 * pop(T, L[1] + 0.2), C["maroonL"])
        if T > L[2]:
            a = seg(T, L[2], L[2] + 0.2)
            rgba(ctx, C["bg2"], 0.85 * a); ctx.rectangle(0, 0, W, H); ctx.fill()
            pill_text(ctx, "COCA-COLA", W / 2, 840, 70, C["cream"], C["maroon"], a, pop(T, L[2]), padx=40)
            bulb(ctx, W / 2, 1220, 0.9 * pop(T, L[2] + 0.4), seg(T, L[2] + 1.0, L[2] + 1.4))
        return
    if T < L[5] - 0.1:
        text(ctx, "NAMES ON BOTTLES", W / 2, 470, 100, C["cream"], seg(T, L[3], L[3] + 0.2), pop(T, L[3]))
        for i in range(5):
            bx = 160 + i * 190
            bottle(ctx, bx, 1050 + (i % 2) * 30, 0.75 * pop(T, L[3] + 0.3 + i * 0.15), NAMES[i])
        if T > L[4]:
            n = int(150 * eout(seg(T, L[4] + 0.1, L[4] + 1.6)))
            glow(ctx, W / 2, 1440, 300, C["gold"], 0.25 * seg(T, L[4], L[4] + 0.4))
            text(ctx, f"{n} NAMES", W / 2, 1450, 130, C["gold"], seg(T, L[4], L[4] + 0.2), pop(T, L[4]), stroke=C["ink"], sw=10)
        return
    text(ctx, "SHARE A COKE WITH", W / 2, 470, 96, C["cream"], seg(T, L[5], L[5] + 0.2), pop(T, L[5]))
    bottle(ctx, W / 2, 1050, 1.5 * pop(T, L[5] + 0.1), "")
    nm = "NIMALI"; k = int(len(nm) * seg(T, L[5] + 1.4, L[5] + 2.2))
    if k > 0:
        text(ctx, nm[:k], W / 2, 1050 + 65 * 1.5, 80, C["cream"])
    pill_text(ctx, "A FRIEND'S NAME", W / 2, 1560, 60, C["ink"], C["gold"], seg(T, L[5] + 1.6, L[5] + 1.8), pop(T, L[5] + 1.6))


def S3(ctx, t, T, d):  # people looked for their name, friends' names, photos on social media
    if T < L[8] - 0.1:
        text(ctx, "FIND YOUR NAME", W / 2, 470, 110, C["gold"], seg(T, L[6] + 0.4, L[6] + 0.6), pop(T, L[6] + 0.4), stroke=C["ink"], sw=10)
        rrect(ctx, 90, 1210, 900, 26, 10); rgba(ctx, C["cream"], 0.8 * seg(T, L[6], L[6] + 0.3)); ctx.fill()
        for i in range(6):
            bottle(ctx, 165 + i * 150, 1080, 0.42 * pop(T, L[6] + 0.1 + i * 0.06), NAMES[i])
        sx = 250 + 580 * (0.5 + 0.5 * math.sin((T - L[6]) * 1.6))
        magnifier(ctx, sx, 1000, 1.0 * pop(T, L[6] + 0.5))
        person(ctx, 540, 1520, 1.6 * pop(T, L[6] + 0.2), C["tealL"], T, walk=0.3)
        if T > L[7]:
            pill_text(ctx, "+ FRIENDS' NAMES", W / 2, 650, 64, C["cream"], C["maroon"], seg(T, L[7], L[7] + 0.2), pop(T, L[7]))
        return
    text(ctx, "SOCIAL MEDIA", W / 2, 470, 120, C["cream"], seg(T, L[8] + 0.8, L[8] + 1.0), pop(T, L[8] + 0.8))
    phone(ctx, W / 2, 1050, 1.6 * pop(T, L[8]))
    bottle(ctx, W / 2, 1050, 0.6 * pop(T, L[8] + 0.2), "KASUN")
    fl = max(0.0, 1 - abs(T - (L[8] + 0.5)) * 4)
    if fl > 0:
        rgba(ctx, (1, 1, 1), 0.7 * fl); ctx.rectangle(0, 0, W, H); ctx.fill()
    for i in range(6):
        p = ((T - L[8]) * 0.5 + i / 6) % 1
        if T > L[8] + 0.9:
            ctx.save(); ctx.translate(W / 2 + 260 + math.sin(i * 2.1) * 60, 1300 - p * 600); ctx.scale(0.4 + 0.3 * (1 - p), 0.4 + 0.3 * (1 - p))
            ctx.move_to(0, 60); ctx.curve_to(-120, -20, -60, -110, 0, -50); ctx.curve_to(60, -110, 120, -20, 0, 60)
            rgba(ctx, [C["maroonL"], C["gold"], C["tealL"]][i % 3], 1 - p); ctx.fill(); ctx.restore()


def S4(ctx, t, T, d):  # that summer, < 23M people, 250M+ named bottles and cans, 70+ countries
    if T < L[11] - 0.1:
        text(ctx, "ONE SUMMER", W / 2, 470, 120, C["cream"], seg(T, L[9], L[9] + 0.2), pop(T, L[9]))
        if T < L[10] - 0.1:
            for i in range(12):
                r, c = divmod(i, 4)
                person(ctx, 240 + c * 200, 900 + r * 220, 0.9 * pop(T, L[9] + 0.3 + i * 0.04), [C["tealL"], C["gold"], C["maroonL"]][i % 3], T + i)
            pill_text(ctx, "UNDER 23 MILLION PEOPLE", W / 2, 1560, 58, C["ink"], C["gold"], seg(T, L[9] + 1.6, L[9] + 1.8), pop(T, L[9] + 1.6), padx=36)
            return
        n = int(250 * eio(seg(T, L[10] + 0.2, L[10] + 2.6)))
        glow(ctx, W / 2, 950, 480, C["gold"], 0.3 * seg(T, L[10] + 2.4, L[10] + 2.8))
        text(ctx, f"{n} MILLION+", W / 2, 930, 150, C["gold"], seg(T, L[10], L[10] + 0.2), stroke=C["ink"], sw=10)
        text(ctx, "BOTTLES & CANS", W / 2, 1110, 90, C["cream"], seg(T, L[10] + 0.4, L[10] + 0.6))
        for i in range(5):
            bottle(ctx, 200 + i * 170, 1420, 0.4 * pop(T, L[10] + 0.6 + i * 0.1), NAMES[i])
        return
    globe(ctx, W / 2, 1050, 330 * pop(T, L[11], 0.5), T)
    import random as _r
    rr = _r.Random(4)
    for i in range(14):
        ang = rr.uniform(0, 6.283); rad = rr.uniform(0, 280)
        pin(ctx, W / 2 + math.cos(ang) * rad, 1050 + math.sin(ang) * rad * 0.8, 0.5 * pop(T, L[11] + 0.6 + i * 0.08), C["gold"])
    text(ctx, "70+ COUNTRIES", W / 2, 470, 130, C["gold"], seg(T, L[11] + 1.0, L[11] + 1.2), pop(T, L[11] + 1.0), stroke=C["ink"], sw=10)


def S5(ctx, t, T, d):  # lesson: a person's favourite word is their name; call them by name, reply fast
    if T < L[13] - 0.1:
        text(ctx, "THEIR NAME", W / 2, 800, 150, C["gold"], seg(T, L[12] + 1.2, L[12] + 1.4), pop(T, L[12] + 1.2), stroke=C["ink"], sw=12)
        for i in range(3):
            hk = pop(T, L[12] + 1.8 + i * 0.2)
            if hk > 0:
                ctx.save(); ctx.translate(300 + i * 240, 1150); ctx.scale(hk, hk)
                ctx.move_to(0, 60); ctx.curve_to(-120, -20, -60, -110, 0, -50); ctx.curve_to(60, -110, 120, -20, 0, 60)
                rgba(ctx, [C["maroonL"], C["gold"], C["tealL"]][i]); ctx.fill(); ctx.restore()
        return
    phone(ctx, W / 2, 1050, 1.7 * pop(T, L[13]))
    k = pop(T, L[13] + 0.6)
    if k > 0:
        ctx.save(); ctx.translate(W / 2 + 20, 900); ctx.scale(k, k)
        rrect(ctx, -140, -60, 300, 120, 34); rgba(ctx, C["teal"]); ctx.fill(); ctx.restore()
        text(ctx, "HI KASUN!", W / 2 + 20, 900, 56 * k, C["cream"])
    pill_text(ctx, "BY NAME", W / 2, 470, 90, C["cream"], C["maroon"], seg(T, L[13] + 0.6, L[13] + 0.8), pop(T, L[13] + 0.6), padx=50)
    pill_text(ctx, "REPLY FAST", W / 2, 1560, 80, C["ink"], C["gold"], seg(T, L[13] + 2.2, L[13] + 2.4), pop(T, L[13] + 2.2), padx=50)


def S6(ctx, t, T, d):  # would you share? comment. next story. follow
    if T < L[16] - 0.1:
        k = pop(T, L[14]) * (1 - seg(T, L[16] - 0.4, L[16] - 0.1))
        ctx.save(); ctx.translate(W / 2, 950); ctx.scale(max(k, 1e-3), max(k, 1e-3))
        rrect(ctx, -400, -230, 800, 400, 60); rgba(ctx, C["cream"]); ctx.fill()
        ctx.move_to(-180, 160); ctx.line_to(-260, 290); ctx.line_to(-60, 160); ctx.close_path(); ctx.fill()
        ctx.restore()
        if k > 0.02:
            text(ctx, "WOULD YOU SHARE?", W / 2, 880, 80 * k, C["maroon"])
            for i in range(3):
                yy = 1010 - abs(math.sin(T * 6 + i * 0.8)) * 22
                rgba(ctx, C["teal"], min(1, k)); ctx.arc(W / 2 - 70 + i * 70, yy, 22 * k, 0, 6.283); ctx.fill()
        pill_text(ctx, "COMMENT", W / 2, 470, 80, C["cream"], C["maroon"], seg(T, L[15], L[15] + 0.2) * (1 - seg(T, L[16] - 0.4, L[16] - 0.1)), pop(T, L[15]))
        return
    if T < L[17] - 0.1:
        a = 1 - seg(T, L[17] - 0.4, L[17] - 0.1)
        text(ctx, "NEXT STORY", W / 2, 470, 90, C["gold"], seg(T, L[16], L[16] + 0.2) * a, pop(T, L[16]))
        ctx.save(); ctx.translate(W / 2, 950); k = pop(T, L[16] + 0.2) * a; ctx.scale(max(k, 1e-3), max(k, 1e-3))
        rrect(ctx, -420, -230, 840, 460, 50); rgba(ctx, C["ink"], 0.85); ctx.fill()
        ctx.restore()
        text(ctx, "A JUMP", W / 2, 880, 110, C["cream"], seg(T, L[16] + 0.8, L[16] + 1.0) * a)
        text(ctx, "FROM SPACE", W / 2, 1020, 110, C["gold"], seg(T, L[16] + 1.4, L[16] + 1.6) * a, pop(T, L[16] + 1.4))
        return
    end_card(ctx, T - L[17] + 0.1, T)


def build():
    cuts = [0, L[1] - 0.15, L[6] - 0.15, L[9] - 0.15, L[12] - 0.15, L[14] - 0.15, END + 2.0]
    fns = [S1, S2, S3, S4, S5, S6]
    return [(f"s{i + 1}", fns[i], cuts[i + 1] - cuts[i]) for i in range(6)], cuts


SCENES, CUTS = build()

SFX = ([(c, "whoosh", 1, .35) for c in CUTS[:-1]] +
       [(L[0] + 0.1, "pop", 1, 900), (L[0] + 0.9, "ding", .8, 1320), (L[0] + 2.0, "boing", .8, None),
        (L[1] + 0.2, "pop", 1, 800), (L[2], "pop", 1, 900), (L[2] + 1.0, "ding", .8, 1568),
        (L[3] + 0.3, "pop", 1, 700), (L[3] + 0.6, "pop", 1, 800), (L[3] + 0.9, "pop", 1, 900),
        (L[4], "impact", .7, None), (L[5] + 1.6, "pop", 1, 1000),
        (L[6] + 0.4, "pop", 1, 900), (L[7], "pop", 1, 800), (L[8] + 0.5, "ding", .7, 2093),
        (L[9] + 1.6, "pop", 1, 800), (L[10], "thump", .8, None), (L[10] + 2.5, "impact", .9, None), (L[10] + 2.55, "ding", 1, 1568),
        (L[11] + 1.0, "ding", .9, 1320),
        (L[12] + 1.2, "pop", 1, 1000), (L[13] + 0.6, "pop", 1, 800), (L[13] + 2.2, "ding", .9, 1760),
        (L[14], "pop", 1, 700), (L[16] + 1.4, "pop", 1, 900), (L[17] - 0.1, "whoosh", 1, .4), (L[17] + 0.4, "ding", .7, 1760)])
