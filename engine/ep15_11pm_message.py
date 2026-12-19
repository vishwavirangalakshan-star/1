"""EP15: The 11 pm message - an order lost because the reply came late (Sri Lankan cake shop, clearly framed as an example).
Sources: Harvard Business Review, "The Short Life of Online Sales Leads" (Oldroyd, McElheran, Elkington; HBR vol. 89,
2011; BYU ScholarsArchive record). Figures as quoted from the report by SmartCompany (1 Jul 2011): audited 2,241 US
companies with a web test lead; 23% never responded; firms that contacted a lead within an hour were nearly seven times
as likely to qualify it as those that tried even an hour later.
Timing: L[i] = start (s) of beat i in the voice, VEND = end of speech. Scene code uses the global time T.
"""
import math
from tlm import *
from ep08_dominos_turnaround import xmark, check, bubble
from ep12_shot_on_iphone import star

TITLE = "රෑ 11ට ආපු message එකෙන් නැති වුණ order එක"

# 0 11 pm message | 1 lost a big order | 2 think of it as an example | 3 small cake shop in Colombo
# 4 customer messages the page at 11 pm | 5 "birthday cake tomorrow morning?" | 6 shop closed | 7 owner asleep
# 8 reply goes at 10 am next day | 9 customer already ordered from a shop that replied | 10 not a small thing
# 11 2011 HBR research | 12 USA | 13 2,241 companies | 14 test | 15 23% never replied | 16 within an hour vs an hour later
# 17 real conversation | 18 nearly 7x | 19 lesson | 20 the moment they ask = ready to buy | 21 while you sleep
# 22 AI automation: reply, price, order | 23 how long do you take to reply? | 24 comment | 25 next story | 26 follow
L = [0.0, 2.72, 5.36, 7.40, 9.20, 12.00, 15.04, 16.14, 17.03, 19.70, 24.04, 25.28, 28.57, 30.90, 33.30, 34.86,
     37.55, 40.80, 43.15, 48.06, 49.50, 52.15, 54.41, 58.90, 62.08, 63.19, 65.13]
VEND = 65.86


def s(i): return L[i]


NIGHT = (0.10, 0.13, 0.22)


# ---------- props ----------
def wall_clock(ctx, x, y, sc, hour, minute=0, a=1.0):
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.arc(0, 0, 120, 0, 6.283); rgba(ctx, C["cream"], a); ctx.fill()
    ctx.arc(0, 0, 120, 0, 6.283); ctx.set_line_width(14); rgba(ctx, C["ink"], a); ctx.stroke()
    for i in range(12):
        ang = i * math.pi / 6
        ctx.move_to(98 * math.sin(ang), -98 * math.cos(ang)); ctx.line_to(84 * math.sin(ang), -84 * math.cos(ang))
        ctx.set_line_width(6); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ha = (hour % 12 + minute / 60) * math.pi / 6
    ma = minute * math.pi / 30
    ctx.move_to(0, 0); ctx.line_to(55 * math.sin(ha), -55 * math.cos(ha)); ctx.set_line_width(16); ctx.stroke()
    ctx.move_to(0, 0); ctx.line_to(88 * math.sin(ma), -88 * math.cos(ma)); ctx.set_line_width(10); ctx.stroke()
    ctx.arc(0, 0, 12, 0, 6.283); rgba(ctx, C["maroonL"], a); ctx.fill()
    ctx.restore()


def cake(ctx, x, y, sc, a=1.0):
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.save(); ctx.scale(1, 0.25); ctx.arc(0, 330, 190, 0, 6.283); rgba(ctx, C["grey"], a); ctx.fill(); ctx.restore()
    rrect(ctx, -150, -20, 300, 110, 20); rgba(ctx, (0.86, 0.56, 0.36), a); ctx.fill()
    rrect(ctx, -120, -110, 240, 100, 20); rgba(ctx, (0.96, 0.72, 0.78), a); ctx.fill()
    ctx.move_to(-150, -10)
    for i in range(6):
        xx = -150 + i * 50
        ctx.curve_to(xx + 10, 30, xx + 40, 30, xx + 50, -10)
    ctx.line_to(150, -25); ctx.line_to(-150, -25); ctx.close_path(); rgba(ctx, C["cream"], a); ctx.fill()
    for cx in (-60, 0, 60):
        rrect(ctx, cx - 9, -175, 18, 65, 6); rgba(ctx, C["tealL"], a); ctx.fill()
        ctx.move_to(cx, -205); ctx.curve_to(cx + 14, -188, cx + 8, -176, cx, -176); ctx.curve_to(cx - 8, -176, cx - 14, -188, cx, -205)
        rgba(ctx, C["gold"], a); ctx.fill()
    ctx.restore()


def moon(ctx, x, y, sc, a=1.0):
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.push_group()
    ctx.arc(0, 0, 90, 0, 6.283); rgba(ctx, C["cream"]); ctx.fill()
    ctx.set_operator(cairo.OPERATOR_CLEAR); ctx.arc(45, -30, 80, 0, 6.283); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()


def zzz(ctx, x, y, T, t0, a=1.0):
    for i in range(3):
        k = seg(T, t0 + i * 0.3, t0 + i * 0.3 + 0.3)
        if k <= 0: continue
        bob = 10 * math.sin(T * 3 + i)
        text(ctx, "Z", x + i * 60, y - i * 70 + bob, 70 + i * 20, C["cream"], k * a, stroke=C["ink"], sw=6)


def bed_person(ctx, x, y, sc, T, a=1.0):
    """Owner asleep: a person lying under a blanket."""
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    rrect(ctx, -260, 20, 520, 60, 14); rgba(ctx, (0.45, 0.30, 0.22), a); ctx.fill()
    rrect(ctx, -270, -70, 30, 170, 10); ctx.fill()
    rrect(ctx, -230, -40, 120, 60, 26); rgba(ctx, C["cream"], a); ctx.fill()
    ctx.arc(-160, -45, 38, 0, 6.283); rgba(ctx, (0.80, 0.60, 0.45), a); ctx.fill()
    br = 1 + 0.03 * math.sin(T * 2.5)
    ctx.save(); ctx.translate(40, -10); ctx.scale(1, br)
    rrect(ctx, -150, -55, 380, 85, 40); rgba(ctx, C["teal"], a); ctx.fill()
    ctx.restore()
    ctx.restore()


def msg_phone(ctx, x, y, sc, lines, a=1.0):
    """Phone with chat bubbles. lines = [(side, k, label)], side 0 = incoming (left, grey), 1 = reply (right, teal)."""
    if sc <= 0 or a <= 0: return
    phone(ctx, x, y, sc)
    yy = y - 150 * sc
    for side, k, label in lines:
        if k <= 0: yy += 95 * sc; continue
        w = 170 * sc * k
        bx = x - 85 * sc if side == 0 else x + 85 * sc - w
        rrect(ctx, bx, yy, w, 70 * sc, 20 * sc); rgba(ctx, C["grey"] if side == 0 else C["tealL"], a); ctx.fill()
        if label and k > 0.8:
            text(ctx, label, bx + w / 2, yy + 36 * sc, 30 * sc, C["ink"] if side == 0 else C["cream"], a)
        yy += 95 * sc


def dark_veil(ctx, x, y, w, h, k):
    if k <= 0: return
    rrect(ctx, x - w / 2, y - h / 2, w, h, 20); rgba(ctx, NIGHT, 0.65 * k); ctx.fill()


def bars(ctx, x, y, h1, h2, k1, k2):
    for i, (h, k, col) in enumerate(((h1, k1, C["gold"]), (h2, k2, C["grey"]))):
        if k <= 0: continue
        hh = h * eout(k)
        bx = x - 260 + i * 330
        rrect(ctx, bx, y - hh, 190, hh, 18); rgba(ctx, col); ctx.fill()


# ---------- scenes ----------
def S1(ctx, t, T, d):   # an 11 pm message ... lost a big order
    glow(ctx, W / 2, 1000, 520, C["tealL"], 0.18)
    moon(ctx, 200, 700, 0.8 * pop(T, 0.2))
    text(ctx, "11 PM", W / 2, 470, 190, C["gold"], seg(T, 0.15, 0.3), pop(T, 0.15), stroke=C["ink"], sw=14)
    wall_clock(ctx, 260, 1000, 1.1 * pop(T, 0.4), 11)
    msg_phone(ctx, W / 2 + 200, 1050, 1.25 * pop(T, 1.3), [(0, pop(T, 1.7), "")])
    pill_text(ctx, "MESSAGE", W / 2 + 200, 1370, 66, C["cream"], C["maroon"], seg(T, 1.7, 1.9), pop(T, 1.7))
    pill_text(ctx, "ORDER", W / 2, 1580, 100, C["ink"], C["gold"], seg(T, s(1) + 1.4, s(1) + 1.6), pop(T, s(1) + 1.4), padx=50)
    xmark(ctx, W / 2, 1580, 0.75, seg(T, s(1) + 1.9, s(1) + 2.3))


def S2(ctx, t, T, d):   # think of it as an example: a small cake shop in Colombo
    pill_text(ctx, "EXAMPLE", W / 2, 420, 100, C["cream"], C["teal"], seg(T, s(2) + 0.3, s(2) + 0.5), pop(T, s(2) + 0.3), padx=50)
    shop(ctx, W / 2, 1160, 1.7 * pop(T, s(3)), "CAKE SHOP", C["maroonL"])
    cake(ctx, W / 2, 1570, 0.6 * pop(T, s(3) + 0.6))
    pin(ctx, W / 2 + 330, 640, 1.1 * pop(T, s(3) + 0.2), C["gold"])
    pill_text(ctx, "COLOMBO", W / 2, 580, 70, C["ink"], C["gold"], seg(T, s(3) + 0.2, s(3) + 0.4), pop(T, s(3) + 0.2))


def S3(ctx, t, T, d):   # 11 pm message "birthday cake tomorrow morning?" -> shop closed -> owner asleep -> reply 10 am
    if T < s(6):
        moon(ctx, 840, 460, 0.8)
        wall_clock(ctx, 230, 620, 0.85 * pop(T, s(4)), 11)
        text(ctx, "11 PM", 230, 820, 80, C["gold"], seg(T, s(4) + 0.2, s(4) + 0.4), pop(T, s(4) + 0.2), stroke=C["ink"], sw=8)
        msg_phone(ctx, W / 2, 1150, 1.6 * pop(T, s(4) + 0.3), [(0, pop(T, s(4) + 1.0), "HI!"), (0, pop(T, s(5)), "")])
        if T > s(5):
            bubble(ctx, W / 2 + 120, 620, 640, 200, pop(T, s(5)))
            k = seg(T, s(5) + 0.9, s(5) + 1.1)
            text(ctx, "BIRTHDAY CAKE?", W / 2 + 120, 620, 80, C["maroon"], k)
        return
    if T < s(8):
        shop(ctx, W / 2, 900, 1.5, "CAKE SHOP", C["maroonL"])
        dark_veil(ctx, W / 2, 870, 680, 560, seg(T, s(6), s(6) + 0.5))
        pill_text(ctx, "CLOSED", W / 2, 960, 90, C["cream"], C["maroon"], seg(T, s(6) + 0.3, s(6) + 0.5), pop(T, s(6) + 0.3))
        moon(ctx, 840, 420, 0.8)
        bed_person(ctx, W / 2, 1450, 1.2 * pop(T, s(7)), T)
        zzz(ctx, W / 2 - 160, 1300, T, s(7) + 0.4)
        return
    wall_clock(ctx, W / 2, 900, 1.6 * pop(T, s(8)), 10)
    text(ctx, "10 AM", W / 2, 520, 180, C["gold"], seg(T, s(8) + 1.2, s(8) + 1.4), pop(T, s(8) + 1.2), stroke=C["ink"], sw=14)
    pill_text(ctx, "REPLY", W / 2, 1300, 100, C["cream"], C["teal"], seg(T, s(8) + 0.2, s(8) + 0.4), pop(T, s(8) + 0.2), padx=50)
    pill_text(ctx, "NEXT DAY", W / 2, 1480, 70, C["ink"], C["gold"], seg(T, s(8) + 0.8, s(8) + 1.0), pop(T, s(8) + 0.8))


def S4(ctx, t, T, d):   # by then the customer has ordered from another shop that replied
    shop(ctx, 290, 900, 1.0, "CAKE SHOP", C["maroonL"], a=0.55)
    shop(ctx, 790, 900, 1.0 * pop(T, s(9) + 0.3), "REPLIED", C["teal"])
    walk = seg(T, s(9) + 0.6, s(9) + 2.4)
    person(ctx, 300 + 480 * eio(walk), 1380, 2.2, C["gold"], T, walk=1.0 if 0 < walk < 1 else 0.0, face=1)
    cake(ctx, 790, 1460, 0.55 * pop(T, s(9) + 2.6))
    check(ctx, 790, 560, 0.9, seg(T, s(9) + 2.6, s(9) + 3.0))
    xmark(ctx, 290, 560, 0.55, seg(T, s(9) + 3.0, s(9) + 3.4))
    pill_text(ctx, "ORDER", W / 2, 1640, 80, C["ink"], C["gold"], seg(T, s(9) + 2.6, s(9) + 2.8), pop(T, s(9) + 2.6))


def S5(ctx, t, T, d):   # 2011 HBR research: 2,241 US companies tested; 23% never replied
    if T < s(15):
        text(ctx, "2011", W / 2, 440, 170, C["gold"], seg(T, s(11), s(11) + 0.2), pop(T, s(11)), stroke=C["ink"], sw=12)
        for i, w_ in enumerate(["HARVARD", "BUSINESS REVIEW"]):
            t0 = s(11) + 0.6 + i * 0.4
            text(ctx, w_, W / 2, 640 + i * 130, 110, C["cream"], seg(T, t0, t0 + 0.2), pop(T, t0), stroke=C["ink"], sw=10)
        pill_text(ctx, "RESEARCH", W / 2, 920, 70, C["cream"], C["maroon"], seg(T, s(11) + 2.2, s(11) + 2.4), pop(T, s(11) + 2.2))
        pill_text(ctx, "USA", W / 2, 1100, 80, C["ink"], C["gold"], seg(T, s(12), s(12) + 0.2), pop(T, s(12)))
        n = int(2241 * eout(seg(T, s(13) - 0.6, s(13) + 1.6)))
        if T > s(13) - 0.6:
            glow(ctx, W / 2, 1320, 420, C["gold"], 0.25 * seg(T, s(13) - 0.6, s(13)))
            text(ctx, f"{n:,}", W / 2, 1320, 200, C["gold"], 1, pop(T, s(13) - 0.6), stroke=C["ink"], sw=14)
        text(ctx, "COMPANIES", W / 2, 1500, 100, C["cream"], seg(T, s(12) + 0.9, s(12) + 1.1), pop(T, s(12) + 0.9), stroke=C["ink"], sw=8)
        pill_text(ctx, "TEST", W / 2, 1650, 64, C["cream"], C["teal"], seg(T, s(14), s(14) + 0.2), pop(T, s(14)))
        return
    for i in range(100):
        r, c = divmod(i, 10)
        k = pop(T, s(15) + 0.1 + i * 0.008)
        red = i < 23 and T > s(15) + 1.2
        ctx.arc(150 + c * 87, 640 + r * 87, 30 * k, 0, 6.283)
        rgba(ctx, C["maroonL"] if red else C["grey"], 1.0 if red else 0.35); ctx.fill()
    if T > s(15) + 1.2:
        glow(ctx, W / 2, 1560, 360, C["maroonL"], 0.3 * seg(T, s(15) + 1.2, s(15) + 1.5))
        text(ctx, "23%", W / 2, 1560, 200, C["gold"], 1, pop(T, s(15) + 1.2), stroke=C["ink"], sw=14)
    pill_text(ctx, "NO REPLY", W / 2, 440, 84, C["cream"], C["maroon"], seg(T, s(15) + 1.6, s(15) + 1.8), pop(T, s(15) + 1.6))


def S6(ctx, t, T, d):   # replied within an hour vs an hour later: nearly 7x the chance of a real conversation
    wall_clock(ctx, 330, 650, 0.8 * pop(T, s(16)), 12, 0)
    text(ctx, "1 HOUR", 330, 870, 80, C["gold"], seg(T, s(16) + 0.3, s(16) + 0.5), pop(T, s(16) + 0.3), stroke=C["ink"], sw=8)
    wall_clock(ctx, 750, 650, 0.8 * pop(T, s(16) + 1.4), 1, 0)
    text(ctx, "LATER", 750, 870, 80, C["cream"], seg(T, s(16) + 1.6, s(16) + 1.8), pop(T, s(16) + 1.6), stroke=C["ink"], sw=8)
    if T < s(18):
        bubble(ctx, W / 2, 1250, 520, 200, pop(T, s(17)))
        bubble(ctx, W / 2 + 60, 1250, 520, 200, 0)
        if T > s(17) + 0.4:
            text(ctx, "CUSTOMER", W / 2, 1250, 90, C["maroon"], seg(T, s(17) + 0.4, s(17) + 0.6))
        return
    bars(ctx, W / 2 - 10, 1620, 560, 80, seg(T, s(18), s(18) + 1.0), seg(T, s(18) + 0.2, s(18) + 0.8))
    if T > s(18) + 0.6:
        glow(ctx, 720, 1180, 320, C["gold"], 0.35 * seg(T, s(18) + 0.6, s(18) + 0.9))
        text(ctx, "7X", 720, 1190, 230, C["gold"], 1, pop(T, s(18) + 0.6), stroke=C["ink"], sw=16)
        for i in range(5):
            ang = T * 0.9 + i * 1.257
            star(ctx, 720 + 230 * math.cos(ang), 1190 + 190 * math.sin(ang), 26 * pop(T, s(18) + 1.0 + i * 0.08))
    pill_text(ctx, "CHANCE", 720, 1420, 70, C["cream"], C["maroon"], seg(T, s(18) + 3.1, s(18) + 3.3), pop(T, s(18) + 3.1))


def S7(ctx, t, T, d):   # lesson: the moment they ask is the moment they are ready; AI automation replies while you sleep
    text(ctx, "LESSON", W / 2, 400, 110, C["gold"], seg(T, s(19), s(19) + 0.2), pop(T, s(19)), stroke=C["ink"], sw=8)
    if T < s(21):
        person(ctx, W / 2, 1150, 3.0 * pop(T, s(20)), C["tealL"], T)
        qmark(ctx, W / 2 + 200, 820, 1.0, pop(T, s(20) + 0.3))
        pill_text(ctx, "CUSTOMER", W / 2, 1420, 80, C["cream"], C["maroon"], seg(T, s(20), s(20) + 0.2), pop(T, s(20)))
        text(ctx, "READY", W / 2, 1620, 150, C["gold"], seg(T, s(20) + 1.9, s(20) + 2.1), pop(T, s(20) + 1.9), stroke=C["ink"], sw=12)
        return
    if T < s(22):
        moon(ctx, 820, 640, 1.0 * pop(T, s(21)))
        bed_person(ctx, W / 2, 1150, 1.4 * pop(T, s(21) + 0.2), T)
        zzz(ctx, W / 2 - 200, 980, T, s(21) + 0.6)
        return
    pill_text(ctx, "AI AUTOMATION", W / 2, 590, 80, C["ink"], C["gold"], seg(T, s(22), s(22) + 0.2), pop(T, s(22)))
    moon(ctx, 860, 430, 0.6)
    lines = [(0, 1.0, "CAKE?"), (1, pop(T, s(22) + 1.4), "REPLY"), (1, pop(T, s(22) + 2.2), "PRICE"), (1, pop(T, s(22) + 3.0), "ORDER")]
    msg_phone(ctx, W / 2, 1150, 1.6 * pop(T, s(22) + 0.3), lines)
    check(ctx, W / 2 + 270, 1500, 0.6, seg(T, s(22) + 3.4, s(22) + 3.8))


def S8(ctx, t, T, d):   # how long do you take to reply? comment -> next story -> follow
    if T < s(25):
        a = 1 - seg(T, s(25) - 0.3, s(25))
        wall_clock(ctx, W / 2, 1300, 1.0 * pop(T, s(23) + 0.6) * a, int(T * 2) % 12, int(T * 25) % 60)
        k = pop(T, s(23)) * a
        bubble(ctx, W / 2, 780, 760, 280, k)
        if k > 0.05:
            text(ctx, "REPLY TIME?", W / 2, 780, 120 * k, C["maroon"])
        pill_text(ctx, "COMMENT", W / 2, 470, 80, C["cream"], C["maroon"], seg(T, s(24), s(24) + 0.2) * a, pop(T, s(24)))
        return
    if T < s(26):
        a = 1 - seg(T, s(26) - 0.3, s(26))
        text(ctx, "NEXT STORY", W / 2, 900, 140, C["gold"], seg(T, s(25), s(25) + 0.2) * a, pop(T, s(25)), stroke=C["ink"], sw=12)
        return
    end_card(ctx, T - s(26), T)


def THUMB(ctx):
    bg(ctx, 3.0)
    glow(ctx, W / 2, 1050, 560, C["tealL"], 0.2)
    pill_text(ctx, "BUSINESS KATHA  •  EP 15", W / 2, 330, 48, C["cream"], C["maroon"], padx=40)
    text(ctx, "THE 11 PM", W / 2, 500, 150, C["gold"], stroke=C["ink"], sw=12)
    text(ctx, "MESSAGE", W / 2, 650, 140, C["cream"], stroke=C["ink"], sw=10)
    moon(ctx, 860, 860, 0.8)
    wall_clock(ctx, 270, 950, 0.9, 11)
    msg_phone(ctx, W / 2 + 120, 1150, 1.3, [(0, 1.0, "CAKE?"), (0, 1.0, ""), (1, 0.0, "")])
    xmark(ctx, W / 2 + 120, 1250, 0.55, 1.0)
    pill_text(ctx, "LATE REPLY = LOST ORDER", W / 2, 1600, 58, C["ink"], C["gold"], padx=44)


def _scenes():
    cuts = [0.0, s(2), s(4), s(9), s(10), s(16), s(19), s(23)]
    names = [("s1", S1), ("s2", S2), ("s3", S3), ("s4", S4), ("s5", S5), ("s6", S6), ("s7", S7), ("s8", S8)]
    end = s(26) + 4.0
    out = []
    for i, (n, f) in enumerate(names):
        a = cuts[i] - (0.15 if i else 0)
        b = (cuts[i + 1] - 0.15) if i + 1 < len(cuts) else max(end, VEND + 1.6)
        out.append((n, f, round(b - a, 3)))
    return out


SCENES = _scenes()

SFX = [(0.05, "whoosh", 1, .35), (0.15, "impact", .9, None), (0.2, "ding", .8, 1320), (0.4, "pop", .9, 900),
       (1.3, "pop", .8, 1000), (1.7, "ding", .7, 1760), (s(1) + 1.4, "pop", 1, 1000), (s(1) + 1.9, "thump", .9, None),
       (s(2) - 0.1, "whoosh", 1, .35), (s(2) + 0.3, "pop", 1, 900), (s(3), "pop", 1, 1000), (s(3) + 0.2, "ding", .7, 1320),
       (s(3) + 0.6, "pop", .8, 1100),
       (s(4) - 0.1, "whoosh", 1, .35), (s(4), "pop", .9, 900), (s(4) + 1.0, "ding", .8, 1760), (s(5), "pop", 1, 1100),
       (s(6), "thump", .9, None), (s(6) + 0.3, "pop", .9, 900), (s(7), "pop", .8, 800), (s(8), "whoosh", .8, .4),
       (s(8) + 0.2, "pop", 1, 1000), (s(8) + 1.2, "impact", .9, None),
       (s(9) - 0.1, "whoosh", 1, .35), (s(9) + 0.3, "pop", .9, 900), (s(9) + 2.6, "ding", .9, 1568), (s(9) + 3.0, "thump", .9, None),
       (s(10) - 0.1, "whoosh", 1, .35), (s(11), "impact", .9, None), (s(11) + 0.6, "pop", .9, 900), (s(11) + 1.0, "pop", .9, 1000),
       (s(11) + 2.2, "pop", .8, 1100), (s(12), "pop", .9, 1000), (s(13) - 0.6, "whoosh", .6, .5), (s(13) + 1.6, "ding", .9, 1760),
       (s(14), "pop", .8, 1100),
       (s(15), "whoosh", .8, .4), (s(15) + 1.2, "impact", 1, None), (s(15) + 1.25, "ding", .8, 1320),
       (s(16) - 0.1, "whoosh", 1, .35), (s(16), "pop", .9, 900), (s(16) + 1.4, "pop", .9, 1000), (s(17), "pop", .9, 1100),
       (s(18), "whoosh", .7, .5), (s(18) + 0.6, "impact", 1, None), (s(18) + 0.65, "ding", .9, 1760), (s(18) + 3.1, "pop", .8, 1000),
       (s(19) - 0.1, "whoosh", 1, .35), (s(19), "pop", .9, 900), (s(20), "pop", .9, 1000), (s(20) + 1.9, "ding", .9, 1568),
       (s(21), "whoosh", .7, .45), (s(21) + 0.2, "pop", .8, 800),
       (s(22), "whoosh", .8, .4), (s(22) + 0.3, "pop", 1, 900), (s(22) + 1.4, "ding", .7, 1320), (s(22) + 2.2, "ding", .7, 1568),
       (s(22) + 3.0, "ding", .8, 1760), (s(22) + 3.4, "impact", .8, None),
       (s(23) - 0.1, "whoosh", 1, .35), (s(23), "pop", 1, 900), (s(24), "pop", 1, 1000),
       (s(25), "whoosh", .8, .4), (s(25) + 0.1, "pop", .9, 1100),
       (s(26), "whoosh", 1, .4), (s(26) + 0.6, "ding", .7, 1760)]
