"""EP02: Dollar Shave Club. A $4,500 launch video (2012) -> 12,000 orders in 48 hours -> bought by Unilever for $1B (2016).
Sources: NBC News (wbna49428347), Fortune (2015-03-10), Entrepreneur (290539), Wikipedia "Dollar Shave Club".
Voice = part 1 (0-48.45 s) + part 2 from P2 (lesson + CTA)."""
import math
from tlm import *

TITLE = "ඩොලර් 4,500ක video එකෙන් බිලියනයක company එකක්"
P2 = 48.75          # where part 2 of the voice starts in the final mix
P2L = [0.0, 2.6, 7.3, 10.0, 11.2, 13.8]   # part-2 sentence starts: lesson1, lesson2, question, comment, next, follow


def camera(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -150, -90, 300, 190, 30); rgba(ctx, C["ink"]); ctx.fill()
    rrect(ctx, -70, -130, 140, 50, 16); ctx.fill()
    ctx.arc(0, 5, 70, 0, 6.283); rgba(ctx, (0.25, 0.28, 0.30)); ctx.fill()
    ctx.arc(0, 5, 45, 0, 6.283); rgba(ctx, (0.10, 0.45, 0.60)); ctx.fill()
    ctx.arc(-15, -10, 12, 0, 6.283); rgba(ctx, (1, 1, 1), 0.7); ctx.fill()
    ctx.arc(110, -55, 12, 0, 6.283); rgba(ctx, C["maroonL"]); ctx.fill()
    ctx.restore()


def razor(ctx, x, y, s, rot=-0.5):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -22, -40, 44, 260, 22); rgba(ctx, (0.75, 0.78, 0.80)); ctx.fill()
    rrect(ctx, -110, -110, 220, 75, 18); rgba(ctx, (0.55, 0.60, 0.65)); ctx.fill()
    rrect(ctx, -100, -98, 200, 14, 7); rgba(ctx, (0.92, 0.94, 0.96)); ctx.fill()
    ctx.restore()


def parcel(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -110, -80, 220, 160, 12); rgba(ctx, (0.80, 0.62, 0.40)); ctx.fill()
    ctx.rectangle(-18, -80, 36, 160); rgba(ctx, (0.92, 0.80, 0.55)); ctx.fill()
    ctx.restore()


def house(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-170, -20); ctx.line_to(0, -170); ctx.line_to(170, -20); ctx.close_path(); rgba(ctx, C["maroon"]); ctx.fill()
    rrect(ctx, -140, -30, 280, 200, 10); rgba(ctx, C["cream"]); ctx.fill()
    rrect(ctx, -35, 50, 70, 120, 8); rgba(ctx, C["teal"]); ctx.fill()
    rrect(ctx, -115, 10, 60, 55, 6); rrect(ctx, 55, 10, 60, 55, 6); rgba(ctx, (0.55, 0.78, 0.80)); ctx.fill()
    ctx.restore()


def browser_window(ctx, x, y, s, broken):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -330, -220, 660, 440, 26); rgba(ctx, C["cream"]); ctx.fill()
    rrect(ctx, -330, -220, 660, 60, 26); rgba(ctx, (0.80, 0.80, 0.78)); ctx.fill()
    for i, col in enumerate([(0.9, 0.3, 0.3), (0.95, 0.75, 0.2), (0.3, 0.75, 0.4)]):
        ctx.arc(-290 + i * 34, -190, 10, 0, 6.283); rgba(ctx, col); ctx.fill()
    if broken > 0:
        ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgba(ctx, C["maroonL"], broken)
        ctx.move_to(-60, -40); ctx.line_to(60, 80); ctx.move_to(60, -40); ctx.line_to(-60, 80); ctx.stroke()
    ctx.restore()


def play_screen(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -320, -190, 640, 380, 30); rgba(ctx, C["ink"]); ctx.fill()
    ctx.arc(0, 0, 80, 0, 6.283); rgba(ctx, C["maroonL"]); ctx.fill()
    ctx.move_to(-25, -40); ctx.line_to(45, 0); ctx.line_to(-25, 40); ctx.close_path(); rgba(ctx, C["cream"]); ctx.fill()
    rrect(ctx, -280, 150, 560, 10, 5); rgba(ctx, (0.4, 0.4, 0.4)); ctx.fill()
    ctx.restore()


def S1(ctx, t, T, d):  # 0 - 7.3 : $4,500 video -> $1B company -> how?
    a = 1 - seg(t, 3.9, 4.3)
    if t < 4.4:
        camera(ctx, W / 2, 960, 1.6 * pop(t, 0.1))
        pill_text(ctx, "$4,500", 700, 1230, 110, C["ink"], C["gold"], seg(t, 0.6, 0.8), pop(t, 0.6), padx=40)
        text(ctx, "ONE VIDEO", W / 2, 470, 130, C["cream"], seg(t, 0.2, 0.4) * a, pop(t, 0.2))
    if t > 4.2:
        glow(ctx, W / 2, 950, 480, C["gold"], 0.30 * seg(t, 4.3, 4.8))
        medal(ctx, W / 2, 1000, 1.1 * pop(t, 4.35))
        text(ctx, "$1 BILLION", W / 2, 470, 150, C["gold"], seg(t, 4.4, 4.6), pop(t, 4.4), stroke=C["ink"], sw=12)
        text(ctx, "COMPANY", W / 2, 1300, 90, C["cream"], seg(t, 5.0, 5.2))
        text(ctx, "HOW?", W / 2, 1480, 120, C["gold"], seg(t, 6.9, 7.0), pop(t, 6.9), stroke=C["ink"], sw=10)


def S2(ctx, t, T, d):  # 7.3 - 12.0 : Michael Dubin, angry about razor prices
    person(ctx, 330, 1150, 2.2 * pop(t, 0.1), C["tealL"], T)
    pill_text(ctx, "THE FOUNDER", 330, 800, 54, C["cream"], C["maroon"], seg(t, 0.2, 0.4), pop(t, 0.2))
    razor(ctx, 760, 1000, 1.2 * pop(t, 1.3))
    k = seg(t, 1.8, 4.2)
    price_tag(ctx, 760, 1300, pop(t, 1.6, 0.3) * (1 + 0.25 * k), "$$$", rot=-0.1)
    text(ctx, "WHY SO EXPENSIVE?", W / 2, 470, 96, C["cream"], seg(t, 1.4, 1.6), pop(t, 1.4))


def S3(ctx, t, T, d):  # 12.0 - 22.0 : $1/month razors delivered home -> Dollar Shave Club
    text(ctx, "$1 / MONTH", W / 2, 470, 150, C["gold"], seg(t, 1.9, 2.1), pop(t, 1.9), stroke=C["ink"], sw=12)
    house(ctx, 760, 1150, 1.2 * pop(t, 3.9))
    p = eio(seg(t, 4.2, 6.2))
    if t > 4.0:
        parcel(ctx, 250 + 400 * p, 1250 - 120 * math.sin(math.pi * p), 0.9 * pop(t, 4.0))
    razor(ctx, 300, 900, 0.9 * pop(t, 0.3), rot=-0.3)
    if t > 7.1:
        pill_text(ctx, "DOLLAR SHAVE CLUB", W / 2, 680, 70, C["cream"], C["maroon"], seg(t, 7.2, 7.4), pop(t, 7.2), padx=40)


def S4(ctx, t, T, d):  # 22.0 - 35.9 : no ad budget, one idea, shot in 1 day, uploaded
    if t < 3.7:
        moneybag(ctx, W / 2, 1000, 1.5 * pop(t, 0.1))
        k = seg(t, 0.8, 1.2)
        if k > 0:
            ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgba(ctx, C["maroonL"], k)
            ctx.move_to(W / 2 - 200, 800); ctx.line_to(W / 2 - 200 + 400 * k, 800 + 400 * k); ctx.stroke()
        text(ctx, "NO AD BUDGET", W / 2, 470, 120, C["cream"], seg(t, 0.2, 0.4) * (1 - seg(t, 3.4, 3.7)), pop(t, 0.2))
        return
    u = t - 3.7
    if u < 5.6:
        bulb(ctx, W / 2, 900, 1.0 * pop(u, 0.1), seg(u, 0.3, 0.7))
        text(ctx, "ONE IDEA", W / 2, 470, 130, C["gold"], seg(u, 0.1, 0.3), pop(u, 0.1), stroke=C["ink"], sw=10)
        if u > 2.3:
            camera(ctx, 300, 1350, 0.9 * pop(u, 2.4))
            person(ctx, 770, 1400, 1.4 * pop(u, 2.6), C["tealL"], T, walk=0.4)
            pill_text(ctx, "SHOT IN 1 DAY", W / 2, 640, 64, C["cream"], C["maroon"], seg(u, 2.5, 2.7), pop(u, 2.5))
        return
    v = u - 5.6
    play_screen(ctx, W / 2, 1000, 1.25 * pop(v, 0.0))
    text(ctx, "FUNNY VIDEO", W / 2, 470, 120, C["cream"], seg(v, 0.1, 0.3), pop(v, 0.1))
    pill_text(ctx, "UPLOADED", W / 2, 1330, 64, C["cream"], C["teal"], seg(v, 2.6, 2.8), pop(v, 2.6))


def S5(ctx, t, T, d):  # 35.9 - 48.6 : site crashed, 48 hours, 12,000 orders, 4 years later, Unilever $1B
    if t < 2.3:
        shake = math.sin(T * 40) * 10 * seg(t, 0.9, 1.1) * (1 - seg(t, 1.8, 2.2))
        browser_window(ctx, W / 2 + shake, 1000, 1.2 * pop(t, 0.0), seg(t, 0.9, 1.2))
        text(ctx, "WEBSITE CRASHED", W / 2, 470, 110, C["maroonL"], seg(t, 0.9, 1.1), pop(t, 0.9), stroke=C["ink"], sw=8)
        return
    u = t - 2.3
    if u < 4.8:
        pill_text(ctx, "IN 48 HOURS", W / 2, 470, 76, C["cream"], C["maroon"], seg(u, 0.1, 0.3), pop(u, 0.1))
        n = int(12000 * eio(seg(u, 1.6, 4.3)))
        glow(ctx, W / 2, 950, 450, C["gold"], 0.2 * seg(u, 4.0, 4.4))
        text(ctx, "{:,}".format(n), W / 2, 930, 220, C["gold"], seg(u, 1.4, 1.6), stroke=C["ink"], sw=10)
        text(ctx, "ORDERS", W / 2, 1110, 90, C["cream"], seg(u, 1.5, 1.7))
        return
    v = u - 4.8
    text(ctx, "4 YEARS LATER", W / 2, 470, 110, C["cream"], seg(v, 0.0, 0.2), pop(v, 0.0))
    pill_text(ctx, "UNILEVER BOUGHT IT", W / 2, 700, 70, C["cream"], C["teal"], seg(v, 2.7, 2.9), pop(v, 2.7), padx=40)
    glow(ctx, W / 2, 1100, 500, C["gold"], 0.3 * seg(v, 4.3, 4.8))
    text(ctx, "$1 BILLION", W / 2, 1100, 190, C["gold"], seg(v, 4.3, 4.5), pop(v, 4.3), stroke=C["ink"], sw=12)


def S6(ctx, t, T, d):  # P2-0.15 ... lesson: not budget; their problem, their language, make them laugh
    o = 0.15
    if t < o + P2L[1]:
        moneybag(ctx, W / 2, 1000, 1.3 * pop(t, 0.1))
        k = seg(t, 0.7, 1.1)
        if k > 0:
            ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgba(ctx, C["maroonL"], k)
            ctx.move_to(W / 2 - 200, 820); ctx.line_to(W / 2 - 200 + 400 * k, 820 + 400 * k); ctx.stroke()
        text(ctx, "NOT THE BUDGET", W / 2, 470, 110, C["cream"], seg(t, 0.2, 0.4), pop(t, 0.2))
        return
    u = t - o - P2L[1]
    text(ctx, "WHAT WORKED", W / 2, 470, 110, C["gold"], seg(u, 0.0, 0.2), pop(u, 0.0), stroke=C["ink"], sw=10)
    items = [("THEIR PROBLEM", 0.2), ("THEIR LANGUAGE", 1.6), ("MAKE THEM LAUGH", 3.0)]
    for i, (s, at) in enumerate(items):
        y = 820 + i * 220
        k = pop(u, at)
        if k > 0:
            rrect(ctx, W / 2 - 400, y - 75, 800, 150, 40); rgba(ctx, C["cream"], min(1, k)); ctx.fill()
            text(ctx, "✓  " + s if False else s, W / 2 + 30, y, 70, C["teal"], min(1, k), k)
            ctx.arc(W / 2 - 330, y, 34, 0, 6.283); rgba(ctx, C["maroon"], min(1, k)); ctx.fill()


def S7(ctx, t, T, d):  # question -> comment -> next story -> end card
    q0, q1 = 0.0, P2L[4] - P2L[2]
    if t < q1:
        k = pop(t, 0.0) * (1 - seg(t, q1 - 0.3, q1))
        ctx.save(); ctx.translate(W / 2, 950); ctx.scale(max(k, 1e-3), max(k, 1e-3))
        rrect(ctx, -380, -230, 760, 400, 60); rgba(ctx, C["cream"]); ctx.fill()
        ctx.move_to(-180, 160); ctx.line_to(-260, 290); ctx.line_to(-60, 160); ctx.close_path(); ctx.fill()
        ctx.restore()
        text(ctx, "YOUR VIDEO IDEA?", W / 2, 880, 84 * k if k > 0.02 else 0, C["maroon"])
        for i in range(3):
            yy = 1010 - abs(math.sin(T * 6 + i * 0.8)) * 22
            rgba(ctx, C["teal"], k); ctx.arc(W / 2 - 70 + i * 70, yy, 22 * max(k, 0.01), 0, 6.283); ctx.fill()
        pill_text(ctx, "COMMENT", W / 2, 470, 80, C["cream"], C["maroon"], seg(t, P2L[3] - P2L[2], P2L[3] - P2L[2] + 0.2) * (1 - seg(t, q1 - 0.3, q1)), pop(t, P2L[3] - P2L[2]))
        return
    u = t - q1
    q2 = P2L[5] - P2L[4]
    if u < q2:
        a = 1 - seg(u, q2 - 0.3, q2)
        text(ctx, "NEXT STORY", W / 2, 470, 90, C["gold"], seg(u, 0, .2) * a, pop(u, 0))
        ctx.save(); ctx.translate(W / 2, 950); k = pop(u, 0.2); ctx.scale(max(k * a, 1e-3), max(k * a, 1e-3))
        rrect(ctx, -420, -230, 840, 460, 50); rgba(ctx, C["ink"], 0.85); ctx.fill()
        ctx.restore()
        text(ctx, "A CHICKEN SHOP", W / 2, 880, 100, C["cream"], seg(u, 0.4, 0.6) * a)
        text(ctx, "WITH NO CHICKEN", W / 2, 1020, 100, C["gold"], seg(u, 0.9, 1.1) * a, pop(u, 0.9))
        return
    end_card(ctx, u - q2, T)


_S6 = P2 - 0.15
_S7 = P2 + P2L[2] - 0.15
SCENES = [("s1", S1, 7.3), ("s2", S2, 4.7), ("s3", S3, 10.0), ("s4", S4, 13.9),
          ("s5", S5, _S6 - 35.9), ("s6", S6, _S7 - _S6), ("s7", S7, P2 + 15.2 + 2.0 - _S7)]

SFX = [(0.05, "whoosh", 1, .35), (0.6, "pop", 1, 1100), (4.3, "impact", .9, None), (4.4, "ding", .8, 1568), (6.9, "pop", 1, 800),
       (7.15, "whoosh", 1, .35), (7.5, "pop", 1, 700), (9.0, "boing", .8, None),
       (11.85, "whoosh", 1, .35), (13.9, "pop", 1, 1000), (16.2, "whoosh", .7, .5), (19.2, "ding", 1, 1320),
       (21.85, "whoosh", 1, .35), (22.9, "thump", .8, None), (25.8, "ding", 1, 1568), (28.1, "pop", 1, 900),
       (31.15, "whoosh", 1, .35), (34.2, "pop", 1, 1000),
       (35.75, "whoosh", 1, .35), (36.9, "impact", .8, None), (38.3, "pop", 1, 800), (42.7, "ding", 1, 1760),
       (43.0, "whoosh", 1, .35), (45.7, "pop", 1, 900), (47.3, "impact", .9, None), (47.35, "ding", 1, 1320),
       (_S6, "whoosh", 1, .35), (_S6 + 0.9, "thump", .8, None),
       (P2 + P2L[1] + 0.2, "pop", 1, 700), (P2 + P2L[1] + 1.6, "pop", 1, 850), (P2 + P2L[1] + 3.0, "pop", 1, 1000),
       (_S7, "pop", 1, 700), (P2 + P2L[4] - .15, "whoosh", 1, .35), (P2 + P2L[5] - .15, "whoosh", 1, .4),
       (P2 + P2L[5] + 0.5, "ding", .7, 1760)]

# subtitles are off (user prefers no burnt-in Sinhala subtitles); kept for reference only
_SUBS_UNUSED = [
    (0.17, 2.63, "ඩොලර් හාරදාහයි පන්සීයක video එකක්."),
    (3.02, 4.30, "ඒකෙන් හැදුනේ..."),
    (4.37, 6.85, "ඩොලර් බිලියනයක company එකක්."),
    (6.95, 7.45, "කොහොමද?"),
    (7.46, 8.60, "මේ මයිකල් ඩුබින්."),
    (8.63, 10.10, "එයාට තරහ ගියේ razor blades වලට"),
    (10.10, 11.70, "ගෙවන්න වෙන ගාණ ගැන."),
    (12.10, 13.85, "ඉතින් එයා,"),
    (13.95, 16.06, "මාසෙකට ඩොලර් එකකට"),
    (16.06, 17.30, "razors ගෙදරටම එවන"),
    (17.30, 19.20, "business එකක් පටන් ගත්තා."),
    (19.21, 21.90, "Dollar Shave Club."),
    (22.13, 25.37, "ඒත් ලොකු ad budget එකක් නැහැ."),
    (25.76, 27.80, "එයා කළේ එක දෙයයි."),
    (28.08, 29.20, "තමන්ම රඟපාලා,"),
    (29.20, 30.90, "එක දවසින් shoot කරපු"),
    (31.29, 35.50, "funny video එකක් YouTube එකට දැම්මා."),
    (35.95, 36.80, "පැයක් යද්දී"),
    (36.85, 37.85, "website එක crash වුණා."),
    (38.30, 39.60, "පැය හතළිස් අටෙන්,"),
    (39.66, 42.75, "orders දොළොස් දාහක්."),
    (43.04, 45.60, "අවුරුදු හතරකට පස්සේ,"),
    (45.70, 47.10, "Unilever එක මේ company එක"),
    (47.20, 48.40, "ඩොලර් බිලියනයකට මිලදී ගත්තා."),
    (P2 + 0.0, P2 + 2.5, "මෙතන වැඩ කළේ ලොකු budget එකක් නෙවෙයි."),
    (P2 + 2.6, P2 + 4.6, "Customer ගේ ප්‍රශ්නේ,"),
    (P2 + 4.6, P2 + 7.1, "එයාට තේරෙන භාෂාවෙන්, හිනාවෙන විදියට කියපු එක."),
    (P2 + 7.3, P2 + 9.9, "ඔයාගේ business එකට මේ වගේ video එකක් හදනවා නම්?"),
    (P2 + 10.0, P2 + 11.1, "Comment කරන්න."),
    (P2 + 11.2, P2 + 13.7, "ලබන කතාව, chicken ඉවර වෙච්ච chicken කඩේ."),
    (P2 + 13.8, P2 + 15.0, "Follow කරන්න."),
]


def THUMB(ctx):
    """Post cover (added 2026-12-13)."""
    bg(ctx, 3.0)
    glow(ctx, W / 2, 1080, 560, C["gold"], 0.28)
    pill_text(ctx, "BUSINESS KATHA  •  EP 02", W / 2, 330, 48, C["cream"], C["maroon"], padx=40)
    text(ctx, "$4,500 VIDEO", W / 2, 500, 140, C["cream"], stroke=C["ink"], sw=10)
    text(ctx, "$1 BILLION COMPANY", W / 2, 650, 104, C["gold"], stroke=C["ink"], sw=12)
    play_screen(ctx, W / 2, 1020, 1.05)
    razor(ctx, 250, 1330, 1.0, rot=-0.5)
    camera(ctx, 820, 1340, 0.85)
    pill_text(ctx, "DOLLAR SHAVE CLUB", W / 2, 1600, 60, C["ink"], C["gold"], padx=40)
