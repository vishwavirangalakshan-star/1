"""EP01: Burger King Whopper Detour. Example episode for the TLM engine (see PLAYBOOK.md)."""
import math
from tlm import *

TITLE = "Burger King එකේ පිස්සු idea එක"

# ---------- scenes (local time t) ----------
def S1(ctx, t, T, d):  # hook
    b = pop(t, 0.05, 0.5)
    by = -300 + (900 + 300) * eout(seg(t, 0.05, 0.45))
    if t >= 0.05:
        glow(ctx, W / 2, 900, 420, C["gold"], 0.25)
        burger(ctx, W / 2, by if t < 0.45 else 900 + math.sin((t - .45) * 14) * 12 * math.exp(-(t - .45) * 4), 1.45)
    text(ctx, "BURGER KING", W / 2, 470, 96, C["cream"], seg(t, 0.2, 0.5), scale=pop(t, 0.2))
    price_tag(ctx, 760, 1130, pop(t, 1.3, 0.35), "1¢")
    # catch
    k = pop(t, 4.1, 0.45)
    if t > 4.0:
        rgba(ctx, C["bg2"], 0.9 * seg(t, 4.0, 4.3)); ctx.paint()
        shop(ctx, W / 2, 1000, 1.25 * k, "McDONALD'S", C["mc"], seg(t, 4.1, 4.3))
        text(ctx, "?!", W / 2 + 330, 680, 220, C["gold"], seg(t, 5.0, 5.2), scale=pop(t, 5.0), stroke=C["ink"], sw=14)
        pill_text(ctx, "BUT... ONLY AT McDONALD'S", W / 2, 470, 64, C["cream"], C["maroon"], seg(t, 4.2, 4.4), pop(t, 4.2))

def S2(ctx, t, T, d):  # crazy plan
    a = seg(t, 0, .3)
    shop(ctx, 250, 1050, 0.95 * pop(t, 0.0), "BURGER KING", C["bk"], a)
    shop(ctx, 830, 1050, 0.95 * pop(t, 0.15), "McDONALD'S", C["mc"], a)
    # people walking from BK to McD
    cols = [C["tealL"], C["maroonL"], C["gold"], (0.5, 0.6, 0.9), C["cream"]]
    for i in range(5):
        st = 0.5 + i * 0.45
        if t > st:
            p = clamp((t - st) / 3.2)
            x = 330 + (880 - i * 75 - 330) * p
            person(ctx, x, 1300, 1.0, cols[i], T + i, walk=1 if p < 1 else 0)
    text(ctx, "CRAZY?", W / 2, 470, 150, C["gold"], seg(t, 0.4, 0.6), pop(t, 0.4), stroke=C["ink"], sw=12)
    if t > 4.6:
        pill_text(ctx, "IT WAS A PLAN", W / 2, 640, 70, C["cream"], C["maroon"], seg(t, 4.6, 4.8), pop(t, 4.6))
        bulb(ctx, W / 2, 1560, 0.55 * pop(t, 4.9), seg(t, 5.3, 5.7))

def S3(ctx, t, T, d):  # the mechanic
    # phase A: app download
    if t < 3.6:
        phone(ctx, W / 2, 1000, 1.5 * pop(t, 0), math.sin(T * 2) * 0.03)
        ctx.save(); ctx.translate(W / 2, 1000); ctx.scale(1.5, 1.5)
        rrect(ctx, -60, -120, 120, 120, 28); rgba(ctx, C["bk"]); ctx.fill()
        ctx.restore()
        text(ctx, "BK", W / 2, 1000 - 90, 90, C["cream"], seg(t, 0.2, 0.4))
        text(ctx, "NEW APP", W / 2, 1000 + 60, 60, C["ink"], seg(t, 0.3, 0.5))
        p = eio(seg(t, 0.8, 2.6))
        rrect(ctx, W / 2 - 120, 1000 + 130, 240, 26, 13); rgba(ctx, (0.85, 0.85, 0.85)); ctx.fill()
        rrect(ctx, W / 2 - 120, 1000 + 130, max(26, 240 * p), 26, 13); rgba(ctx, C["tealL"]); ctx.fill()
        text(ctx, "DOWNLOAD THE APP", W / 2, 470, 90, C["cream"], seg(t, 0.2, 0.4), pop(t, 0.2))
        return
    u = t - 3.6
    # map card
    cx, cy, cw, ch = 90, 600, 900, 1000
    ca = seg(u, 0, 0.3)
    ctx.save()
    rrect(ctx, cx, cy, cw, ch, 40); ctx.clip()
    rgba(ctx, C["map"], ca); ctx.paint()
    rgba(ctx, (1, 1, 1), ca); ctx.set_line_width(46)
    for xx in (260, 640, 900): ctx.move_to(xx, cy); ctx.line_to(xx, cy + ch); ctx.stroke()
    for yy in (760, 1150, 1450): ctx.move_to(cx, yy); ctx.line_to(cx + cw, yy); ctx.stroke()
    for (bx, by, bw, bh) in [(120, 820, 110, 300), (300, 820, 300, 120), (300, 990, 140, 130), (680, 1190, 190, 230), (300, 1190, 300, 230), (120, 1190, 110, 230), (680, 640, 190, 90)]:
        rrect(ctx, bx, by, bw, bh, 14); rgba(ctx, (0.84, 0.86, 0.80), ca); ctx.fill()
    ctx.restore()
    mx, my = 640, 1150      # McD
    bkx, bky = 260, 760     # BK
    # 600ft radius
    if u > 0.5:
        rr = 230 * eout(seg(u, 0.5, 1.1))
        pulse = 0.5 + 0.5 * math.sin(T * 5)
        rgba(ctx, C["mc"], 0.16 + 0.06 * pulse); ctx.arc(mx, my, rr, 0, 6.283); ctx.fill()
        ctx.set_dash([18, 14]); ctx.set_line_width(6); rgba(ctx, C["mc"], 0.9); ctx.arc(mx, my, rr, 0, 6.283); ctx.stroke(); ctx.set_dash([])
    pin(ctx, mx, my, 1.0 * pop(u, 0.2), C["mc"])
    if u > 0.3:
        pill_text(ctx, "McDONALD'S", mx, my + 50, 40, C["cream"], C["mc"], seg(u, 0.3, 0.5), padx=20, pady=10)
    text(ctx, "600 FT", W / 2, 470, 150, C["gold"], seg(u, 1.4, 1.6), pop(u, 1.4), stroke=C["ink"], sw=12)
    # user dot path: from bottom-right into circle
    ux0, uy0 = 900, 1550
    ux1, uy1 = 760, 1250
    p1 = eio(seg(u, 0.9, 2.7))
    ux, uy = ux0 + (ux1 - ux0) * p1, uy0 + (uy1 - uy0) * p1
    # unlock
    unl = seg(u, 3.3, 3.8)
    # route to BK
    route = [(ux1, uy1), (900, 1150), (900, 1150)]
    pts = [(ux1, uy1), (640, 1250), (640, 1150), (640, 760), (bkx, 760)]
    rp = eio(seg(u, 5.1, 8.6))
    if u > 5.1:
        # draw partial polyline
        L = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
        tot = sum(L); dist = tot * rp
        ctx.move_to(*pts[0]); acc = 0; ex, ey = pts[0]
        for i in range(len(L)):
            if acc + L[i] <= dist:
                ctx.line_to(*pts[i + 1]); acc += L[i]; ex, ey = pts[i + 1]
            else:
                f = (dist - acc) / L[i]
                ex = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f; ey = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f
                ctx.line_to(ex, ey); break
        ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        rgba(ctx, (0.15, 0.45, 0.95)); ctx.stroke()
        ux, uy = ex, ey
    pin(ctx, bkx, bky, 1.0 * pop(u, 4.8), C["bk"])
    if u > 4.9:
        pill_text(ctx, "BURGER KING", bkx, bky + 50, 40, C["cream"], C["bk"], seg(u, 4.9, 5.1), padx=20, pady=10)
    # user dot
    if u > 0.8:
        s = pop(u, 0.8)
        rgba(ctx, (0.15, 0.45, 0.95), 0.25); ctx.arc(ux, uy, 44 * s, 0, 6.283); ctx.fill()
        rgba(ctx, (1, 1, 1)); ctx.arc(ux, uy, 24 * s, 0, 6.283); ctx.fill()
        rgba(ctx, (0.15, 0.45, 0.95)); ctx.arc(ux, uy, 17 * s, 0, 6.283); ctx.fill()
    # unlock popup
    if 2.9 < u < 4.9:
        k = pop(u, 2.9) * (1 - seg(u, 4.5, 4.9))
        rrect(ctx, W / 2 - 300 * k, 300 + 0, 600 * k, 0, 0)
        ctx.save(); ctx.translate(W / 2, 1000)
        ctx.scale(k, k)
        rrect(ctx, -300, -230, 600, 460, 40); rgba(ctx, C["ink"], 0.92); ctx.fill()
        ctx.restore()
        lock(ctx, W / 2, 950, 1.1 * k, unl)
        text(ctx, "1¢ WHOPPER UNLOCKED", W / 2, 1130, 56 * k if k > 0 else 0, C["gold"], seg(u, 3.2, 3.4))
    if u > 7.6:
        pill_text(ctx, "→ NEAREST BURGER KING", W / 2, 640, 56, C["cream"], (0.15, 0.45, 0.95), seg(u, 7.6, 7.8), pop(u, 7.6))

def S4(ctx, t, T, d):  # results
    if t < 7.4:
        # confused staff
        a = seg(t, 0, .3) * (1 - seg(t, 7.1, 7.4))
        ctx.save(); ctx.translate(W / 2, 1050); ctx.rotate(math.sin(T * 2.5) * 0.08)
        rrect(ctx, -150, -60, 300, 380, 120); rgba(ctx, C["mc"], a); ctx.fill()
        ctx.arc(0, -170, 125, 0, 6.283); rgba(ctx, (0.80, 0.60, 0.45), a); ctx.fill()
        # cap
        ctx.arc(0, -205, 130, math.pi, 2 * math.pi); rgba(ctx, C["ink"], a); ctx.fill()
        rrect(ctx, 0, -215, 190, 30, 14); ctx.fill()
        # eyes + mouth
        for ex in (-45, 45):
            rgba(ctx, (1, 1, 1), a); ctx.arc(ex, -160, 26, 0, 6.283); ctx.fill()
            rgba(ctx, C["ink"], a); ctx.arc(ex + math.sin(T * 3) * 8, -160, 12, 0, 6.283); ctx.fill()
        ctx.set_line_width(10); ctx.move_to(-35, -90); ctx.curve_to(-15, -105, 15, -75, 35, -95); ctx.stroke()
        ctx.restore()
        for i, (qx, qy) in enumerate([(300, 720), (790, 690), (860, 900), (220, 930)]):
            k = pop(t, 0.4 + i * 0.6)
            qmark(ctx, qx, qy + math.sin(T * 4 + i) * 10, 1.1 * k, a)
        text(ctx, "STAFF: ???", W / 2, 470, 120, C["cream"], a * seg(t, 0.2, 0.4), pop(t, 0.2))
        return
    u = t - 7.4
    # 9 days badge
    pill_text(ctx, "IN JUST 9 DAYS", W / 2, 470, 72, C["cream"], C["maroon"], seg(u, 0.2, 0.4), pop(u, 0.2))
    if u < 6.4:
        p = eio(seg(u, 1.0, 3.8))
        n = int(1500000 * p)
        s = "{:,}".format(n)
        sc = 1 + 0.06 * math.sin(T * 10) * (1 if 1.0 < u < 3.8 else 0)
        glow(ctx, W / 2, 900, 450, C["gold"], 0.18 * seg(u, 3.6, 4.0))
        text(ctx, s, W / 2, 880, 190, C["gold"], seg(u, 0.4, 0.6), sc, stroke=C["ink"], sw=10)
        text(ctx, "APP DOWNLOADS", W / 2, 1040, 76, C["cream"], seg(u, 0.5, 0.7))
        if u > 4.4:
            medal(ctx, W / 2, 1380, 0.8 * pop(u, 4.4))
            text(ctx, "APP STORE", W / 2, 1600, 64, C["cream"], seg(u, 4.6, 4.8))
    else:
        v = u - 6.4
        text(ctx, "FOOT TRAFFIC", W / 2, 680, 100, C["cream"], seg(v, 0, .2), pop(v, 0))
        vals = [0.42, 0.50, 0.46, 0.55, 1.0]
        bw, gap, base = 120, 40, 1450
        x0 = W / 2 - (5 * bw + 4 * gap) / 2
        for i, vv in enumerate(vals):
            hh = 560 * vv * eout(seg(v, 0.2 + i * 0.12, 0.8 + i * 0.12))
            rrect(ctx, x0 + i * (bw + gap), base - hh, bw, hh, 18)
            rgba(ctx, C["maroonL"] if i == 4 else C["tealL"], 1 if i == 4 else 0.55); ctx.fill()
        text(ctx, "HIGHEST IN 4+ YEARS", W / 2, 1560, 66, C["gold"], seg(v, 1.0, 1.2), pop(v, 1.0))

def S5(ctx, t, T, d):  # lesson
    # seesaw
    px, py = W / 2, 1300
    ang = -0.20 * eback(seg(t, 3.2, 4.0)) if t > 3.2 else 0.12 * seg(t, 0.4, 0.9)
    a = seg(t, 0, .3)
    ctx.move_to(px, py); ctx.line_to(px - 70, py + 130); ctx.line_to(px + 70, py + 130); ctx.close_path(); rgba(ctx, C["grey"], a); ctx.fill()
    ctx.save(); ctx.translate(px, py); ctx.rotate(ang)
    rrect(ctx, -420, -22, 840, 44, 22); rgba(ctx, C["cream"], a); ctx.fill()
    ctx.restore()
    # objects on ends
    lx, ly = px - 330 * math.cos(ang), py - 330 * math.sin(ang)
    rx, ry = px + 330 * math.cos(ang), py + 330 * math.sin(ang)
    moneybag(ctx, rx, ry - 120, 1.0 * pop(t, 0.3))
    bulb(ctx, lx, ly - 160, 0.95 * pop(t, 2.6), seg(t, 3.0, 3.4))
    text(ctx, "BUDGET", rx, ry + 90, 52, C["cream"], seg(t, 0.5, 0.7))
    text(ctx, "IDEA", lx, ly + 90, 52, C["gold"], seg(t, 2.8, 3.0))
    if t < 6.5:
        text(ctx, "IDEA > BUDGET", W / 2, 470, 140, C["gold"], seg(t, 3.6, 3.8) * (1 - seg(t, 6.2, 6.5)), pop(t, 3.6), stroke=C["ink"], sw=12)
    else:
        text(ctx, "DON'T FIGHT YOUR COMPETITOR", W / 2, 440, 72, C["cream"], seg(t, 6.5, 6.7), pop(t, 6.5))
        pill_text(ctx, "MAKE THEM YOUR AD", W / 2, 620, 92, C["cream"], C["maroon"], seg(t, 9.5, 9.7), pop(t, 9.5))

def S6(ctx, t, T, d):  # CTA
    if t < 4.0:
        k = pop(t, 0.0) * (1 - seg(t, 3.7, 4.0))
        ctx.save(); ctx.translate(W / 2, 950); ctx.scale(k, k); ctx.rotate(math.sin(T * 3) * 0.03)
        rrect(ctx, -380, -230, 760, 400, 60); rgba(ctx, C["cream"]); ctx.fill()
        ctx.move_to(-180, 160); ctx.line_to(-260, 290); ctx.line_to(-60, 160); ctx.close_path(); ctx.fill()
        ctx.restore()
        text(ctx, "SRI LANKA?", W / 2, 880, 110 * k if k else 0, C["maroon"])
        for i in range(3):
            yy = 1010 - abs(math.sin(T * 6 + i * 0.8)) * 22
            rgba(ctx, C["teal"], k); ctx.arc(W / 2 - 70 + i * 70, yy, 22 * k, 0, 6.283); ctx.fill()
        pill_text(ctx, "COMMENT YOUR IDEA", W / 2, 470, 76, C["cream"], C["maroon"], seg(t, 2.3, 2.5) * (1 - seg(t, 3.7, 4.0)), pop(t, 2.3))
        return
    u = t - 4.0
    if u < 5.6:
        a = 1 - seg(u, 5.3, 5.6)
        text(ctx, "NEXT STORY", W / 2, 470, 90, C["gold"], seg(u, 0, .2) * a, pop(u, 0))
        ctx.save(); ctx.translate(W / 2, 950); k = pop(u, 0.2); ctx.scale(k * a, k * a)
        rrect(ctx, -420, -260, 840, 520, 50); rgba(ctx, C["ink"], 0.85); ctx.fill()
        ctx.restore()
        text(ctx, "$4,000 VIDEO", W / 2, 820, 110, C["cream"], seg(u, 1.4, 1.6) * a)
        text(ctx, "↓", W / 2, 950, 100, C["gold"], seg(u, 2.2, 2.4) * a)
        text(ctx, "$1 BILLION COMPANY", W / 2, 1080, 92, C["gold"], seg(u, 2.8, 3.0) * a, pop(u, 2.8))
        return
    end_card(ctx, u - 5.6, T)

# scene durations (seconds), timed to the voice file's pauses
SCENES = [("s1", S1, 7.0), ("s2", S2, 7.6), ("s3", S3, 13.8), ("s4", S4, 16.9), ("s5", S5, 12.4), ("s6", S6, 12.8)]

S2_, S3_, S4_, S5_, S6_ = 7.0, 14.6, 28.4, 45.3, 57.7
# (time_seconds, kind, gain, extra) ; kinds: whoosh, pop, thump, impact, ding, tick, boing
SFX = [(0.02, "whoosh", 1, 0.4), (0.45, "thump", 1, None), (0.25, "pop", 1, 700), (1.3, "pop", 1, 1100),
       (3.85, "whoosh", 1, 0.35), (4.12, "impact", .8, None), (5.0, "impact", .9, None),
       (S2_ - .15, "whoosh", 1, .35), (S2_ + .4, "pop", 1, 650), (S2_ + 4.6, "pop", 1, 900), (S2_ + 5.3, "ding", 1, 1568),
       (S3_ - .15, "whoosh", 1, .35), (S3_ + 3.45, "whoosh", 1, .35), (S3_ + 6.95, "ding", 1, 1320), (S3_ + 8.7, "whoosh", .7, .6),
       (S4_ - .15, "whoosh", 1, .35), (S4_ + 11.8, "impact", .7, None), (S4_ + 11.85, "ding", 1, 1320),
       (S5_ - .15, "whoosh", 1, .35), (S5_ + 3.0, "ding", 1, 1568), (S5_ + 9.5, "impact", .8, None),
       (S6_ + 3.85, "whoosh", 1, .35), (S6_ + 6.8, "impact", .8, None), (S6_ + 9.45, "whoosh", 1, .4), (S6_ + 10.3, "ding", .7, 1760)]


def THUMB(ctx):
    """Post cover (added 2026-12-13)."""
    bg(ctx, 3.0)
    glow(ctx, W / 2, 1080, 560, C["gold"], 0.28)
    pill_text(ctx, "BUSINESS KATHA  •  EP 01", W / 2, 330, 48, C["cream"], C["maroon"], padx=40)
    text(ctx, "A 1¢ BURGER", W / 2, 500, 140, C["cream"], stroke=C["ink"], sw=10)
    text(ctx, "AT McDONALD'S?!", W / 2, 650, 120, C["gold"], stroke=C["ink"], sw=12)
    shop(ctx, 790, 1260, 0.9, "McDONALD'S", C["mc"])
    burger(ctx, 400, 1080, 1.25)
    price_tag(ctx, 640, 960, 1.0, "1¢")
    pill_text(ctx, "BURGER KING'S CRAZY IDEA", W / 2, 1600, 56, C["ink"], C["gold"], padx=40)
