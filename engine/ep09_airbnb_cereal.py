"""EP09: Airbnb cereal boxes - how selling breakfast cereal saved the company.
Sources: CNBC 2023 "Airbnb CEO says his $75 billion company was rejected by investors - until a $40 box of cereal"
(founded 2008, investors said no, $40 boxes, about $30,000, Paul Graham / Y Combinator); CNN Money 2012
"Airbnb: The DNC's billion dollar startup" (Obama O's and Cap'n McCain's, $40 a box, $30,000); Inc. 2016 "How Novelty
Cereal Helped Dig Airbnb Out of the 'Trough of Sorrow'" (maxed-out credit cards, cereal paid off the debt, Graham:
"you funded your company based on selling breakfast cereal?", taken in for hustle and grit).
Timing: L[i] = start (s) of sentence i in the voice, VEND = end of speech. Scene code uses the global time T.
"""
import math
from tlm import *
from ep08_dominos_turnaround import xmark, check, chart, bubble, cereal

TITLE = "Cereal විකුණලා company එක බේරගත්ත Airbnb කතාව"

# 0 hook | 1 Airbnb did it | 2 2008 no money | 3 credit cards maxed | 4 investors reject | 5 election
# 6 crazy idea | 7 cereal boxes with candidates' names | 8 Obama O's & Cap'n McCain's | 9 $40 a box | 10 result?
# 11 about $30,000 | 12 paid the debt | 13 showed Paul Graham (Y Combinator) | 14 he was surprised | 15 sold cereal?
# 16 hustle -> accepted | 17 today billions | 18 lesson | 19 don't stop, be creative | 20 tell it on social media
# 21 your creative idea? | 22 comment | 23 next story | 24 follow
L = [0.0, 3.41, 5.29, 8.62, 10.53, 13.42, 15.46, 17.62, 20.42, 23.29, 25.75, 26.66, 28.64, 29.70, 33.21, 34.32,
     36.84, 39.92, 43.00, 44.63, 47.26, 50.04, 53.34, 54.57, 58.82]
VEND = 59.46


def s(i): return L[i]


# ---------- props ----------
def named_box(ctx, x, y, sc, label1, label2, col, a=1.0, rot=0.0):
    """Cereal box with a two-line plain-text name on the front."""
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    rrect(ctx, -150, -210, 300, 420, 18); rgba(ctx, col, a); ctx.fill()
    rrect(ctx, -125, -180, 250, 130, 14); rgba(ctx, C["cream"], a); ctx.fill()
    ctx.arc(0, 85, 85, 0, 6.283); rgba(ctx, C["cream"], a); ctx.fill()
    for px, py in ((-35, 60), (28, 70), (0, 110), (40, 115), (-40, 108), (5, 45)):
        ctx.arc(px, py, 17, 0, 6.283); ctx.arc(px, py, 7, 0, 6.283); ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        rgba(ctx, C["gold"], a); ctx.fill(); ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    text(ctx, label1, 0, -140, 46, C["ink"], a)
    text(ctx, label2, 0, -85, 46, C["maroon"], a)
    ctx.restore()


def credit_card(ctx, x, y, sc, col, a=1.0, rot=0.0):
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    rrect(ctx, -170, -105, 340, 210, 22); rgba(ctx, col, a); ctx.fill()
    rrect(ctx, -170, -60, 340, 40, 0); rgba(ctx, C["ink"], a); ctx.fill()
    rrect(ctx, -130, 10, 60, 45, 8); rgba(ctx, C["gold"], a); ctx.fill()
    for i in range(4):
        rrect(ctx, -40 + i * 50, 65, 38, 14, 6); rgba(ctx, C["cream"], 0.7 * a); ctx.fill()
    ctx.restore()


def ballot(ctx, x, y, sc, T, k0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    f = seg(T, k0 + 0.3, k0 + 1.0)   # paper slides in
    rrect(ctx, -70, -150 + 90 * eio(f), 140, 110, 8); rgba(ctx, C["cream"]); ctx.fill()
    ctx.set_line_width(12); rgba(ctx, C["tealL"]); ctx.move_to(-25, -100 + 90 * eio(f)); ctx.line_to(-5, -80 + 90 * eio(f))
    ctx.line_to(30, -120 + 90 * eio(f)); ctx.stroke()
    rrect(ctx, -170, -60, 340, 240, 20); rgba(ctx, C["maroon"]); ctx.fill()
    rrect(ctx, -90, -70, 180, 22, 10); rgba(ctx, C["ink"]); ctx.fill()
    rrect(ctx, -110, 30, 220, 70, 14); rgba(ctx, C["cream"]); ctx.fill()
    ctx.restore()
    text(ctx, "VOTE", x, y + 65 * sc, 56 * sc, C["maroon"])


def stamp(ctx, x, y, sc, s_, col, a=1.0, rot=-0.18):
    if sc <= 0 or a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    w = text_w(ctx, s_, 110 * sc) + 70 * sc
    rrect(ctx, -w / 2, -80 * sc, w, 160 * sc, 20 * sc); ctx.set_line_width(14 * sc); rgba(ctx, col, a); ctx.stroke()
    text(ctx, s_, 0, 0, 110 * sc, col, a)
    ctx.restore()


# ---------- scenes ----------
def S1(ctx, t, T, d):   # can cereal boxes save a company? Airbnb did it
    cereal(ctx, W / 2, 1000, 1.5 * pop(T, 0.2), )
    text(ctx, "CEREAL BOX", W / 2, 470, 140, C["cream"], seg(T, 0.2, 0.4), pop(T, 0.2), stroke=C["ink"], sw=10)
    text(ctx, "SAVED A COMPANY?", W / 2, 1400, 100, C["gold"], seg(T, 1.6, 1.8), pop(T, 1.6), stroke=C["ink"], sw=10)
    if T > s(1):
        glow(ctx, W / 2, 1570, 300, C["maroonL"], 0.3 * seg(T, s(1), s(1) + 0.3))
        pill_text(ctx, "AIRBNB", W / 2, 1570, 96, C["cream"], C["maroon"], seg(T, s(1), s(1) + 0.15), pop(T, s(1)), padx=50)


def S2(ctx, t, T, d):   # 2008: no money, maxed cards, investors said no, election, crazy idea, cereal boxes
    if T < s(3):
        text(ctx, "2008", W / 2, 470, 170, C["gold"], seg(T, s(2), s(2) + 0.2), pop(T, s(2)), stroke=C["ink"], sw=12)
        for i in range(3):
            person(ctx, 330 + i * 210, 1120, 2.0 * pop(T, s(2) + 0.8 + i * 0.15), [C["maroonL"], C["tealL"], C["gold"]][i], T)
        if T > s(2) + 1.8:
            pill_text(ctx, "NO MONEY", W / 2, 1450, 96, C["cream"], C["maroon"], seg(T, s(2) + 1.8, s(2) + 2.0),
                      pop(T, s(2) + 1.8), padx=50)
        return
    if T < s(5):
        if T < s(4):
            for i in range(3):
                credit_card(ctx, W / 2 - 60 + i * 60, 900 + i * 70, 1.4 * pop(T, s(3) + i * 0.2),
                            [C["teal"], C["maroon"], C["tealL"]][i], rot=-0.2 + i * 0.12)
            text(ctx, "CREDIT CARDS", W / 2, 470, 120, C["cream"], seg(T, s(3), s(3) + 0.2), pop(T, s(3)), stroke=C["ink"], sw=10)
            stamp(ctx, W / 2, 1420, 1.0 * pop(T, s(3) + 1.0), "MAXED OUT", C["maroonL"])
            return
        text(ctx, "INVESTORS", W / 2, 470, 140, C["cream"], seg(T, s(4), s(4) + 0.2), pop(T, s(4)), stroke=C["ink"], sw=10)
        bulb(ctx, W / 2, 1020, 1.4 * pop(T, s(4) + 0.3), 0.3)
        xmark(ctx, W / 2, 980, 1.3, seg(T, s(4) + 1.3, s(4) + 1.7))
        stamp(ctx, W / 2, 1450, 1.0 * pop(T, s(4) + 1.4), "REJECTED", C["maroonL"])
        return
    if T < s(6):
        text(ctx, "USA ELECTION", W / 2, 470, 130, C["gold"], seg(T, s(5) + 0.6, s(5) + 0.8), pop(T, s(5) + 0.6),
             stroke=C["ink"], sw=10)
        ballot(ctx, W / 2, 1050, 1.6 * pop(T, s(5)), T, s(5))
        return
    if T < s(7):
        lit = seg(T, s(6) + 0.6, s(6) + 0.9)
        bulb(ctx, W / 2, 1050, 1.6 * pop(T, s(6)), lit)
        text(ctx, "CRAZY IDEA", W / 2, 470, 140, C["gold"], seg(T, s(6) + 0.5, s(6) + 0.7), pop(T, s(6) + 0.5),
             stroke=C["ink"], sw=10)
        return
    for i, (dx, col) in enumerate(((-230, C["teal"]), (230, C["maroonL"]))):
        named_box(ctx, W / 2 + dx, 1020, 1.0 * pop(T, s(7) + 0.8 + i * 0.3), "?", "?", col, rot=(-0.08, 0.08)[i])
    text(ctx, "CANDIDATES", W / 2, 470, 130, C["cream"], seg(T, s(7), s(7) + 0.2), pop(T, s(7)), stroke=C["ink"], sw=10)
    text(ctx, "CEREAL BOXES", W / 2, 1450, 110, C["gold"], seg(T, s(7) + 1.4, s(7) + 1.6), pop(T, s(7) + 1.4),
         stroke=C["ink"], sw=10)


def S3(ctx, t, T, d):   # Obama O's and Cap'n McCain's, $40 a box
    named_box(ctx, W / 2 - 230, 1000, 1.25 * pop(T, s(8)), "OBAMA", "O'S", C["teal"], rot=-0.08 + 0.02 * math.sin(T * 2))
    named_box(ctx, W / 2 + 230, 1000, 1.25 * pop(T, s(8) + 1.2), "CAP'N", "McCAIN'S", C["maroonL"],
              rot=0.08 - 0.02 * math.sin(T * 2))
    text(ctx, "2 CANDIDATES", W / 2, 470, 120, C["cream"], seg(T, s(8), s(8) + 0.2), pop(T, s(8)), stroke=C["ink"], sw=10)
    if T > s(9):
        glow(ctx, W / 2, 1480, 360, C["gold"], 0.3 * seg(T, s(9) + 0.8, s(9) + 1.1))
        price_tag(ctx, W / 2, 1480, 1.0 * pop(T, s(9) + 0.8), "$40", rot=-0.1)
        pill_text(ctx, "PER BOX", W / 2, 670, 70, C["ink"], C["gold"], seg(T, s(9) + 0.3, s(9) + 0.5), pop(T, s(9) + 0.3))


def S4(ctx, t, T, d):   # result: about $30,000, paid the debt; Paul Graham, Y Combinator; accepted for hustle
    if T < s(13):
        text(ctx, "RESULT?", W / 2, 440, 140, C["cream"], seg(T, s(10), s(10) + 0.2), pop(T, s(10)), stroke=C["ink"], sw=10)
        if T > s(11):
            moneybag(ctx, W / 2, 900, 1.8 * pop(T, s(11)))
            glow(ctx, W / 2, 1250, 420, C["gold"], 0.3 * seg(T, s(11) + 0.4, s(11) + 0.7))
            text(ctx, "$30,000", W / 2, 1250, 200, C["gold"], seg(T, s(11) + 0.4, s(11) + 0.55), pop(T, s(11) + 0.4),
                 stroke=C["ink"], sw=14)
        if T > s(12):
            check(ctx, W / 2 - 200, 1490, 0.8 * pop(T, s(12) + 0.3), seg(T, s(12) + 0.4, s(12) + 0.8))
            text(ctx, "DEBT PAID", W / 2 + 70, 1490, 100, C["cream"], seg(T, s(12) + 0.3, s(12) + 0.5), pop(T, s(12) + 0.3),
                 stroke=C["ink"], sw=8)
        return
    pill_text(ctx, "Y COMBINATOR", W / 2, 440, 84, C["cream"], C["maroon"], seg(T, s(13) + 0.6, s(13) + 0.8), pop(T, s(13) + 0.6))
    text(ctx, "PAUL GRAHAM", W / 2, 600, 110, C["gold"], seg(T, s(13) + 1.4, s(13) + 1.6), pop(T, s(13) + 1.4),
         stroke=C["ink"], sw=10)
    person(ctx, 330, 1150, 3.0 * pop(T, s(13) + 0.2), C["teal"], T)
    named_box(ctx, 720, 1020, 0.9 * pop(T, s(13) + 2.0), "OBAMA", "O'S", C["teal"], rot=0.1)
    if T < s(16):
        if T > s(14):
            for i in range(2):
                qmark(ctx, 300 + i * 70, 820 - i * 40, 1.0 * pop(T, s(14) + i * 0.15), seg(T, s(14), s(14) + 0.2))
        if T > s(15):
            bubble(ctx, W / 2, 1480, 760, 180, pop(T, s(15)))
            text(ctx, "SOLD CEREAL?!", W / 2, 1480, 96 * pop(T, s(15)), C["maroon"])
        return
    text(ctx, "HUSTLE", W / 2, 1380, 150, C["gold"], seg(T, s(16) + 0.2, s(16) + 0.4), pop(T, s(16) + 0.2), stroke=C["ink"], sw=12)
    stamp(ctx, W / 2, 1560, 0.85 * pop(T, s(16) + 1.6), "ACCEPTED", C["tealL"], rot=-0.06)


def S5(ctx, t, T, d):   # today Airbnb is worth billions
    text(ctx, "TODAY", W / 2, 440, 120, C["cream"], seg(T, s(17), s(17) + 0.2), pop(T, s(17)), stroke=C["ink"], sw=8)
    pill_text(ctx, "AIRBNB", W / 2, 620, 90, C["cream"], C["maroon"], seg(T, s(17) + 0.3, s(17) + 0.5), pop(T, s(17) + 0.3))
    chart(ctx, W / 2, 1050, 1.0, eout(seg(T, s(17) + 0.6, s(17) + 2.0)))
    if T > s(17) + 1.2:
        glow(ctx, W / 2, 1380, 420, C["gold"], 0.32 * seg(T, s(17) + 1.2, s(17) + 1.5))
        text(ctx, "BILLIONS", W / 2, 1380, 200, C["gold"], seg(T, s(17) + 1.2, s(17) + 1.35), pop(T, s(17) + 1.2),
             stroke=C["ink"], sw=14)


def S6(ctx, t, T, d):   # lesson: don't stop in hard times, be creative, tell the story on social media
    text(ctx, "LESSON", W / 2, 400, 110, C["gold"], seg(T, s(18), s(18) + 0.2), pop(T, s(18)), stroke=C["ink"], sw=8)
    if T < s(20):
        pill_text(ctx, "DON'T STOP", W / 2, 700, 100, C["cream"], C["maroon"], seg(T, s(19) + 0.8, s(19) + 1.0),
                  pop(T, s(19) + 0.8), padx=60)
        bulb(ctx, W / 2, 1150, 1.3 * pop(T, s(19) + 1.6), seg(T, s(19) + 1.8, s(19) + 2.1))
        text(ctx, "BE CREATIVE", W / 2, 1520, 120, C["gold"], seg(T, s(19) + 1.8, s(19) + 2.0), pop(T, s(19) + 1.8),
             stroke=C["ink"], sw=10)
        return
    phone(ctx, W / 2, 1020, 1.4 * pop(T, s(20)))
    if T > s(20) + 0.3:
        cereal(ctx, W / 2, 990, 0.7 * pop(T, s(20) + 0.3))
    pill_text(ctx, "SOCIAL MEDIA", W / 2, 1540, 90, C["cream"], C["teal"], seg(T, s(20) + 1.5, s(20) + 1.7), pop(T, s(20) + 1.5))


def S7(ctx, t, T, d):   # your creative idea? comment -> next story -> follow
    if T < s(23):
        a = 1 - seg(T, s(23) - 0.3, s(23))
        k = pop(T, s(21)) * a
        bubble(ctx, W / 2, 950, 820, 400, k)
        if k > 0.05:
            text(ctx, "YOUR CREATIVE", W / 2, 880, 84 * k, C["maroon"])
            text(ctx, "IDEA?", W / 2, 1000, 110 * k, C["maroon"])
        pill_text(ctx, "COMMENT", W / 2, 470, 80, C["cream"], C["maroon"], seg(T, s(22), s(22) + 0.2) * a, pop(T, s(22)))
        return
    if T < s(24):
        a = 1 - seg(T, s(24) - 0.3, s(24))
        text(ctx, "NEXT STORY", W / 2, 470, 90, C["gold"], seg(T, s(23), s(23) + 0.2) * a, pop(T, s(23)))
        k = pop(T, s(23) + 0.8) * a
        bubble(ctx, W / 2 - 120, 900, 420, 150, k)
        if k > 0.05: text(ctx, "COMMENT", W / 2 - 120, 900, 64 * k, C["maroon"])
        if T > s(23) + 2.0:
            k2 = pop(T, s(23) + 2.0) * a
            rrect(ctx, W / 2 - 60 - 190 * k2, 1150 - 110 * k2, 380 * k2, 220 * k2, 30 * k2); rgba(ctx, C["maroon"]); ctx.fill()
            ctx.move_to(W / 2 - 100 * k2, 1080); ctx.line_to(W / 2 - 100 * k2, 1220); ctx.line_to(W / 2 + 10 * k2, 1150)
            ctx.close_path(); rgba(ctx, C["cream"]); ctx.fill()
        text(ctx, "VIDEO REPLIES", W / 2, 1420, 110, C["cream"], seg(T, s(23) + 2.4, s(23) + 2.6) * a, pop(T, s(23) + 2.4),
             stroke=C["ink"], sw=8)
        return
    end_card(ctx, T - s(24), T)


def THUMB(ctx):
    bg(ctx, 3.0)
    glow(ctx, W / 2, 1080, 560, C["gold"], 0.2)
    pill_text(ctx, "BUSINESS KATHA  •  EP 09", W / 2, 330, 48, C["cream"], C["maroon"], padx=40)
    text(ctx, "CEREAL BOXES", W / 2, 500, 130, C["cream"], stroke=C["ink"], sw=10)
    text(ctx, "SAVED AIRBNB", W / 2, 650, 140, C["gold"], stroke=C["ink"], sw=12)
    named_box(ctx, W / 2 - 200, 1110, 1.2, "OBAMA", "O'S", C["teal"], rot=-0.1)
    named_box(ctx, W / 2 + 200, 1110, 1.2, "CAP'N", "McCAIN'S", C["maroonL"], rot=0.1)
    text(ctx, "$30,000", W / 2, 1460, 110, C["gold"], stroke=C["ink"], sw=10)
    pill_text(ctx, "$40 A BOX", W / 2, 1600, 60, C["ink"], C["gold"], padx=40)


def _scenes():
    cuts = [0.0, s(2), s(8), s(10), s(17), s(18), s(21)]
    names = [("s1", S1), ("s2", S2), ("s3", S3), ("s4", S4), ("s5", S5), ("s6", S6), ("s7", S7)]
    end = s(24) + 4.0
    out = []
    for i, (n, f) in enumerate(names):
        a = cuts[i] - (0.15 if i else 0)
        b = (cuts[i + 1] - 0.15) if i + 1 < len(cuts) else max(end, VEND + 1.6)
        out.append((n, f, round(b - a, 3)))
    return out


SCENES = _scenes()

SFX = [(0.05, "whoosh", 1, .35), (0.2, "pop", 1, 900), (1.6, "boing", .8, None), (s(1), "impact", .9, None),
       (s(1) + 0.05, "ding", .8, 1320),
       (s(2) - 0.1, "whoosh", 1, .35), (s(2), "pop", 1, 900), (s(2) + 1.8, "thump", .9, None),
       (s(3), "whoosh", .8, .4), (s(3) + 0.2, "pop", .8, 1000), (s(3) + 1.0, "thump", 1, None),
       (s(4), "whoosh", .8, .4), (s(4) + 1.4, "impact", 1, None),
       (s(5), "whoosh", .8, .4), (s(5) + 0.6, "pop", 1, 1000), (s(6), "pop", 1, 900), (s(6) + 0.6, "ding", .9, 1568),
       (s(7), "whoosh", .8, .4), (s(7) + 0.8, "pop", 1, 900), (s(7) + 1.1, "pop", 1, 1000),
       (s(8) - 0.1, "whoosh", 1, .35), (s(8), "pop", 1, 900), (s(8) + 1.2, "pop", 1, 1100),
       (s(9) + 0.8, "impact", 1, None), (s(9) + 0.85, "ding", .8, 1320),
       (s(10) - 0.1, "whoosh", 1, .35), (s(10), "boing", .7, None), (s(11) + 0.4, "impact", 1, None),
       (s(11) + 0.45, "ding", .9, 1568), (s(12) + 0.4, "ding", .8, 1320),
       (s(13), "whoosh", .8, .4), (s(13) + 0.6, "pop", 1, 900), (s(13) + 2.0, "pop", 1, 1100), (s(14), "boing", .8, None),
       (s(15), "pop", 1, 1000), (s(16) + 0.2, "impact", .9, None), (s(16) + 1.6, "ding", .9, 1568),
       (s(17) - 0.1, "whoosh", 1, .35), (s(17) + 1.2, "impact", 1, None), (s(17) + 1.25, "ding", .9, 1760),
       (s(18) - 0.1, "whoosh", 1, .35), (s(19) + 0.8, "pop", 1, 900), (s(19) + 1.8, "ding", .8, 1320),
       (s(20), "whoosh", .7, .4), (s(20) + 1.5, "pop", 1, 1000), (s(20) + 1.8, "pop", .7, 1100), (s(20) + 2.0, "pop", .7, 1200),
       (s(21) - 0.1, "whoosh", 1, .35), (s(22), "pop", 1, 900),
       (s(23), "whoosh", .8, .4), (s(23) + 2.0, "pop", .9, 1000), (s(24), "whoosh", 1, .4), (s(24) + 0.6, "ding", .7, 1760)]
