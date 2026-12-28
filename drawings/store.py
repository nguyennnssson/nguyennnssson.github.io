"""Trà Đá Phố Cổ on its own in the middle of the paper, with old Hanoi rooftops and cables behind it."""
from figures import *
from folk import *
from balcony import balcony
YEL, GRN, RED, BLU, LEAF, TIN, SHA, ORA, TEA = '#f0b52b', '#2f8064', '#d4432f', '#3b6fb0', '#7da35a', '#a9bcc4', '#8f8ba3', '#ee8a35', '#c97f3c'


SAGE, STRAW, BLUSH, DUSK, LILAC = '#b3cba6', '#ecd08e', '#e9b3a8', '#a6c0d8', '#c7b8d6'      # clothes: pale, and never the same next to each other


def shutter(*a, **k): as_(1, shutter_, *a, **k)
def shutter_(x, y, w, h, c=GRN):
    white(rect(x, y, x + w, y + h)); wash(rect(x, y, x + w, y + h), c, (U(-2, 2), U(-2, 2)), 2); pl(rect(x, y, x + w, y + h), 1.7, 5); ln((x + 3, y + h * .5), (x + w - 3, y + h * .5), 1.4, 1); n = int(h / 5.2)
    for i in range(1, n):
        if U(0, 1) < .93: ln((x + 4, y + h * i / n), (x + w - 4, y + h * i / n + U(-.6, .6)), 1.3, 1.5)


def tin(*a, **k): as_(1, tin_, *a, **k)
def tin_(q0, q1, q2, q3, n, w=1.4, over=7):
    """corrugated roof: top edge q0 q1, bottom edge q3 q2"""
    white([q0, q1, q2, q3])
    for i in range(n + 1):
        t = i / n + U(-.004, .004); a = (q0[0] + (q1[0] - q0[0]) * t, q0[1] + (q1[1] - q0[1]) * t); b = (q3[0] + (q2[0] - q3[0]) * t, q3[1] + (q2[1] - q3[1]) * t); s = 0 if U(0, 1) < .75 else U(.1, .45); ln((a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s), b, w, over)
    m = n * 2; put([(q3[0] + (q2[0] - q3[0]) * i / m, q3[1] + (q2[1] - q3[1]) * i / m + (2.6 if i % 2 else -1.2)) for i in range(m + 1)], 1.7); ln(q0, q1, 1.8, 16, 1); ln(q3, q0, 1.8, 14); ln(q1, q2, 1.8, 12)


def cable(a, b, sag, w=1.5):
    m = ((a[0] + b[0]) / 2 + U(-40, 40), (a[1] + b[1]) / 2 + sag); cv([a, ((a[0] * 3 + m[0]) / 4 + (m[0] - a[0]) * .24, (a[1] + m[1]) / 2 + sag * .2), m, ((b[0] * 3 + m[0]) / 4 + (m[0] - b[0]) * .24, (b[1] + m[1]) / 2 + sag * .2), b], w, .8)


def behind():
    # a thin tube house, seen from its long blank side, and the one behind it
    for x in (1068, 1083, 1104, 1121, 1139, 1161, 1186, 1203): ln((x + U(-3, 3), U(66, 130)), (x + U(-6, 2), U(470, 520)), 1.5, 14)
    pl([(985, 515), (985, 128), (1066, 76), (1066, 500)], 1.8, 20, False, .6); zig([(1036, 108), (1064, 90), (1064, 190), (1036, 200)], 5, 88, 1.5); zig([(996, 150), (1028, 130), (1028, 170), (996, 186)], 5.5, 86, 1.4)
    for y in (206, 290, 374):
        ln((976, y + 14), (1074, y - 18), 1.6, 10, .5); dark([(1002, y + 26), (1022, y + 20), (1022, y + 66), (1002, y + 70)], .8); pl([(998, y + 24), (1024, y + 16), (1024, y + 68), (998, y + 72)], 1.6, 5); zig([(1040, y + 14), (1056, y + 8), (1056, y + 62), (1040, y + 66)], 4.5, 90, 1.5)
        for i in range(9): ln((980 + i * 11, y + 9 - i * 3.6), (980 + i * 11, y - 14 - i * 3.6), 1.2, 2)
        ln((976, y - 13), (1074, y - 46), 1.4, 6)
    ln((1066, 78), (1210, 96), 1.6, 26); ln((1060, 118), (1236, 132), 1.4, 12)
    # stairs and scaffold in the gap
    for a, b in (((830, 300), (884, 96)), ((852, 304), (906, 84)), ((926, 300), (934, 70)), ((952, 300), (948, 110)), ((800, 270), (846, 150))): ln(a, b, 1.5, 22)
    for i in range(7): y = 140 + i * 24; ln((872 - i * 6, y), (948, y + U(-2, 2)), 1.5, 9, .3)
    # a tube house on the left, with its water tank and washing
    pl([(560, 300), (560, 150), (690, 150), (690, 300)], 1.8, 18, False, .5); ln((548, 142), (704, 140), 2, 14, 1); ln((560, 222), (690, 221), 1.6, 12)
    for x in (576, 634): dark(rect(x, 166, x + 36, 210), .75); pl(rect(x - 2, 163, x + 38, 212), 1.6, 5); ln((x + 18, 163), (x + 18, 212), 1.6, 2)
    for i in range(14): ln((562 + i * 9.6, 246), (562 + i * 9.6, 224), 1.2, 3)
    ln((556, 246), (696, 245), 1.5, 8); zig(rect(664, 226, 688, 262), 4.5, 78, 1.4)
    pl([(596, 140), (590, 116)], 1.5, 4, False); pl([(660, 140), (664, 116)], 1.5, 4, False); q = Point(0, 0).buffer(1); t = box(588, 84, 668, 116).buffer(6); white(t); rim(t, 1.8); 
    for x in (604, 622, 640, 656): cv([(x, 79), (x + 5, 100), (x, 121)], 1.3, .2)
    ln((716, 262), (716, 36), 1.6, 12)
    for i, y in enumerate((52, 64, 76, 88)): ln((700 - i * 2, y + 3), (732 + i * 2, y - 3), 1.4, 3)
    ln((498, 270), (498, 176), 1.6, 12); ln((498, 176), (528, 172), 1.4, 6); ln((470, 180), (498, 176), 1.4, 6)


def far():
    # rooftops further off, barely there
    FINE[0] = .5
    for x0, x1, y, k in ((300, 372, 226, 2), (742, 806, 176, 3), (1226, 1300, 286, 2), (1316, 1384, 372, 2)):
        pl([(x0, 470), (x0, y), (x1, y - 5), (x1, 470)], 1.7, 18, False, .5); ln((x0 - 8, y + 9), (x1 + 8, y + 4), 1.6, 8)
        for i in range(k):
            for j in range(3):
                if U(0, 1) < .3: continue
                a = x0 + 9 + i * (x1 - x0 - 14) / k; q = rect(a, y + 26 + j * 58, a + 13, y + 54 + j * 58); pl(q, 1.6, 3); zig(q, 4, 88, 1.6, 1)
        if x0 % 4: ln((x0 + 20, y), (x0 + 20, y - 62), 1.6, 8); [ln((x0 + 8, y - 34 - i * 9), (x0 + 32, y - 37 - i * 9), 1.5, 2) for i in range(3)]
        for j in range(3): ln((x0 - 4, y + 72 + j * 58), (x1 + 4, y + 69 + j * 58), 1.5, 5)
    FINE[0] = .74


def tree():
    # leaves without a single leaf: small loops, thick underneath, open on the light side
    B = [(300, 330, 60, 40), (372, 286, 70, 44), (246, 392, 52, 34), (330, 400, 74, 38), (424, 352, 54, 44), (452, 262, 40, 28)]
    wash([(300, 306), (366, 262), (440, 282), (462, 340), (420, 384), (330, 420), (250, 404), (270, 350)], LEAF, (0, 0), 14, .5)
    for a in ([(352, 802), (366, 690), (358, 590), (374, 500), (404, 440), (430, 390)], [(380, 802), (386, 700), (380, 600), (394, 510), (420, 450)], [(364, 560), (340, 490), (296, 430), (268, 410)], [(376, 520), (362, 470), (366, 410)]): cv(a, 1.9, .8)
    zig([(372, 610), (382, 610), (386, 798), (374, 798)], 3.6, 80, 1.5, 2); zig([(376, 500), (392, 500), (384, 600), (372, 600)], 3.6, 80, 1.5, 2); cv([(340, 806), (356, 796), (366, 806)], 1.5); cv([(368, 804), (384, 794), (402, 806)], 1.5)
    for x, y, a, b in B:
        for _ in range(int(a * b / 40)):
            t = U(0, 6.28); q = U(.1, 1) ** .55; u, v = x + a * q * math.cos(t), y + b * q * math.sin(t)
            if v < y - b * .2 and q < .75 or U(0, 1) < .12: continue
            n = int(U(4, 9)); d = U(-.5, .5); e = U(5, 8); cv([(u + i * e * .5 * math.cos(d) + (e * .75 if i % 2 else 0), v + i * e * .5 * math.sin(d) + (-e * .7 if i % 2 else U(0, 3))) for i in range(n)], U(1.3, 1.8), .4)


def upstairs():
    w = [(480, 474), (480, 300), (1100, 300), (1100, 474)]; white(w); wash([(498, 340), (640, 344), (900, 338), (918, 372), (900, 420), (868, 462), (700, 440), (676, 468), (560, 470), (506, 452), (512, 400)], YEL, (0, 0), 8, .3); wash([(942, 312), (1070, 306), (1084, 350), (1062, 420), (1078, 462), (960, 470), (948, 400)], YEL, (0, 0), 8, .3)
    # tiled roof over the main bay
    q = [(506, 254), (906, 252), (940, 332), (462, 336)]; white(q)
    FILL[0] = 1
    for i in range(9): y = 262 + i * 8.6; e = i / 9 * 40; ln((504 - e + U(0, 30), y), (908 + e * .8 - U(0, 60), y + U(-1, 1)), 1.5, 10)
    for i in range(24): x = 520 + i * 16.8; y = 258 + (i * 37 % 66); ln((x, y), (x - 3, y + 8), 1.3, 1)
    FILL[0] = 0; pl(q, 1.9, 16, True, .7)
    ln((484, 336), (484, 476), 1.8, 10, 1); ln((930, 300), (930, 478), 1.8, 14, 1); ln((1096, 296), (1098, 478), 1.8, 12, 1)
    # the flat roof on the right, with a parapet and pots
    pl(rect(934, 288, 1106, 302), 1.8, 10, True, .5); zig(rect(936, 304, 1096, 314), 5, 84, 1.4, 2)
    for x in (956, 1000, 1062): pl([(x, 287), (x - 3, 272), (x + 17, 272), (x + 14, 287)], 1.5, 2, False); cv([(x + 7, 272), (x, 254), (x - 8, 248)], 1.4); cv([(x + 7, 272), (x + 9, 250), (x + 6, 238)], 1.4); cv([(x + 8, 272), (x + 16, 256), (x + 24, 252)], 1.4)
    zig([(488, 337), (926, 335), (926, 344), (488, 348)], 4.6, 84, 1.5, 2)
    zig([(488, 340), (926, 336), (926, 352), (700, 350), (488, 356)], 3.4, 84, 1.5, 3); zig([(1080, 316), (1095, 316), (1096, 470), (1084, 470)], 5, 86, 1.4, 4); zig([(906, 350), (928, 350), (928, 470), (914, 470)], 5, 86, 1.4, 5)
    # windows: one open, one half shut, one shut
    dark(rect(566, 366, 620, 450), .85); white([(596, 368), (619, 368), (616, 448), (604, 420)]); cv([(598, 368), (606, 410), (602, 448)], 1.4); cv([(610, 368), (612, 410), (609, 448)], 1.3); pl(rect(562, 362, 624, 452), 1.8, 7, True, .4); shutter(530, 364, 31, 86); shutter(625, 364, 31, 86)
    dark(rect(752, 368, 806, 450), .85); pl(rect(748, 362, 810, 452), 1.8, 7, True, .4); shutter(716, 364, 31, 86); shutter(780, 364, 30, 86)
    q = affinity.scale(Point(766, 436).buffer(1), 9, 13); white(q); rim(q, 1.5); c = Point(766, 419).buffer(8.5); white(c); rim(c, 1.5); ln((763, 419), (763, 420), 1.6, 0); ln((769, 419), (769, 420), 1.6, 0); pl([(760, 416), (760, 408), (765, 413)], 1.4, 0, False); pl([(767, 413), (772, 408), (772, 416)], 1.4, 0, False); cv([(774, 444), (784, 442), (786, 434)], 1.4)
    dark(rect(1000, 344, 1040, 440), .8); pl(rect(996, 340, 1044, 474), 1.7, 6); shutter(968, 342, 27, 128); shutter(1045, 342, 27, 128)
    for i in range(17): x = 946 + i * 8.8; ln((x, 432), (x, 474), 1.4, 3)
    ln((940, 431), (1092, 430), 1.9, 9, 1); ln((938, 476), (1096, 475), 1.9, 9, 1)
    # the air conditioner nobody can avoid
    b = rect(664, 398, 706, 432); white(b); pl(b, 1.7, 4); el((680, 415), 12, 12, 1.4, 1.5); ln((700, 402), (700, 428), 1.3, 1); cv([(704, 430), (712, 452), (708, 476)], 1.4)


def jar(x, y, w, h, c=None, full=.7):
    b = [(x, y), (x + .5, y - h * .86), (x + w * .2, y - h), (x + w * .8, y - h), (x + w - .5, y - h * .86), (x + w, y)]; white(b)
    if c: wash(rect(x + 1, y - h * full, x + w - 1, y - 1), c, (U(-1, 1), 0), 1)
    pl(b, 1.4, 1); ln((x, y - h * full), (x + w, y - h * full), 1.1, 0); 
    if not c: zig(rect(x + 1, y - h * full * .8, x + w - 1, y - 1), 2.8, U(30, 80), 1.1, .5)


def tea():
    v = rect(508, 566, 908, 800); white(v)
    # the dark of the shop is one scribble; things on the shelves are left white in it
    dark(rect(512, 566, 906, 744), .95)
    for y, xs in ((632, (536, 880)), (682, (556, 868))):
        white(rect(xs[0], y, xs[1], y + 5)); ln((xs[0], y), (xs[1], y), 1.5, 4); ln((xs[0], y + 5), (xs[1], y + 5), 1.4, 4); x = xs[0] + 6; i = 0
        while x < xs[1] - 20:
            w, h = U(13, 20), U(22, 34)
            if U(0, 1) < .88: jar(x, y, w, h, (RED, None, None, None, ORA, None, None, None, None)[int(U(0, 9))])
            x += w + U(2, 6)
    for x in (598, 716, 826): white(affinity.scale(Point(x, 588).buffer(1), 12, 9)); cv([(x - 13, 590), (x - 8, 580), (x, 577), (x + 8, 580), (x + 13, 590)], 1.6, .2); ln((x - 14, 590), (x + 14, 590), 1.6, 2); ln((x, 577), (x, 560), 1.4, 1); cv([(x - 5, 591), (x, 598), (x + 5, 591)], 1.3, .1)
    # who is behind the counter
    for x, kd in ((652, 0), (768, 1)):
        if kd: one(x, 806, 98, Pose((0, .92, 0), chest=(.12, 0, 0), head=(.06, -.35, 0), hand=((-.16, .72, .26), (.15, .72, .26)), elbow=((-1, -.6, -.2), (1, -.6, -.2)), grip=((None, None, .3), (None, None, .3))), (rig('male_old', 1.66), dict(top=wear('male_old', 1.66, 'top', sleeve=.44, loose=.9))), turn=math.pi / 2, hair='old', shirt=SAGE, legs=None, w=1.5, face={**face.MOOD['smile'], 'gaze': (-.4, -.3)})
        else: one(x, 806, 98, Pose((0, .88, 0), chest=(.08, 0, 0), head=(.1, .3, 0), hand=((-.13, .74, .26), (.13, .74, .26)), elbow=((-1, -.6, -.2), (1, -.6, -.2)), grip=((None, None, .3), (None, None, .3))), (rig('female_young', 1.58), dict(top=wear('female_young', 1.58, 'top', sleeve=.4, loose=.75))), turn=math.pi / 2, hair='bun', shirt=STRAW, legs=None, w=1.5, face={**face.MOOD['smile'], 'gaze': (.3, -.3)}, more=lambda s, a: hat(s, a, rig('female_young', 1.58), 'nonla'))
    c = rect(536, 716, 884, 800); white(c); ln((526, 714), (894, 712), 2, 6, 1); ln((528, 724), (892, 723), 1.6, 6); zig(rect(538, 725, 882, 736), 4.2, 82, 1.5, 2)
    for i in range(1, 9): ln((536 + i * 38.6, 728), (536 + i * 38.6, 798), 1.5, 3)
    for x, w, h, k in ((560, 22, 34, None), (588, 16, 26, None), (694, 24, 36, ORA), (722, 18, 28, None), (826, 22, 32, None), (852, 17, 24, None)): jar(x, 713, w, h, k)
    ln((508, 560), (508, 800), 1.9, 8, 1); ln((908, 560), (908, 800), 1.9, 8, 1)


def door():
    white(rect(930, 478, 1100, 800)); wash([(938, 494), (1088, 492), (1090, 560), (1078, 650), (1090, 720), (1080, 784), (1066, 690), (1070, 552), (960, 552), (956, 700), (944, 690)], YEL, (0, 0), 6, .3)
    zig([(936, 482), (1098, 480), (1098, 500), (940, 504)], 3.6, 86, 1.5, 4)
    d = rect(962, 556, 1066, 796); white(d); wash([(966, 560), (1062, 558), (1060, 700), (1040, 742), (1012, 716), (990, 770), (968, 752)], GRN, (3, -2), 5, .25); pl(d, 1.9, 8, True, .5); ln((1014, 556), (1014, 796), 1.8, 3, 1)
    for x in (970, 1022):
        for a, b in ((566, 646), (656, 700), (710, 788)): pl(rect(x, a, x + 36, b), 1.5, 3); zig(rect(x + 25, a + 3, x + 35, b - 3), 4.5, 86, 1.2, 1)
    el((1008, 706), 2.4, 2.4, 1.6, 1.6); el((1021, 706), 2.4, 2.4, 1.6, 1.6)
    pl([(948, 800), (948, 540), (1080, 540), (1080, 800)], 1.8, 10, False, .5); pl(rect(966, 508, 1062, 536), 1.6, 5); zig(rect(968, 510, 1060, 534), 6, 90, 1.4, 2)
    b = rect(1070, 566, 1094, 584); white(b); pl(b, 1.5, 2); letters('8', (1079, 581), 11, 1.5)
    ln((930, 480), (932, 804), 1.9, 8, 1); ln((1098, 478), (1100, 806), 1.9, 10, 1); pl([(942, 806), (1086, 804)], 1.7, 8, False); pl([(936, 816), (1094, 814)], 1.7, 8, False)


def awning():
    q = [(476, 474), (936, 472), (966, 556), (436, 562)]; tin(*q, 46); zig([(446, 566), (956, 560), (952, 574), (452, 580)], 4.2, 86, 1.6, 3)
    zig([(486, 486), (556, 484), (548, 552), (462, 554)], 6, 70, 1.4, 4); zig([(868, 484), (926, 482), (944, 546), (872, 548)], 6, 100, 1.4, 4)
    b = [(560, 492), (862, 484), (864, 544), (562, 551)]; white(b); pl(b, 2, 6, True, .8); a = [(566, 498), (856, 490), (858, 539), (568, 545)]; pl(a, 1.3, 2)
    t = 'TRÀ ĐÁ PHỐ CỔ'; w = letters(t, None, 25, 1, 0, .94, 4.4); letters(t, (712 - w / 2, 538), 25, 3.2, -.026, .94, 4.4)


def signs():
    b = [(468, 580), (504, 578), (506, 742), (470, 744)]; white(b); wash(b, RED, (1, 1), 2, .2); pl(b, 1.9, 5, True, .5)
    for i, t in enumerate(('SỬA', 'XE', 'MÁY')): w = letters(t, None, 13, 1, 0, .8); letters(t, (488 - w / 2, 626 + i * 44), 13, 2.2, 0, .8)
    b = [(888, 612), (922, 610), (926, 764), (890, 766)]; white(b); pl(b, 1.8, 5, True, .5)
    for i, t in enumerate(('TRÀ', 'CHANH', 'MƠ', 'CÀ', 'PHÊ')): h = 11; q = .84 if len(t) < 5 else .56; w = letters(t, None, h, 1, 0, q, 3.4); letters(t, (907 - w / 2, 640 + i * 27), h, 1.9, 0, q, 3.4)


def stool(x, y, c, k=1.):
    """little plastic stool, y is the ground"""
    w, h = 21 * k, 32 * k; t = [(x - w * .8, y - h), (x + w * .8, y - h), (x + w * .9, y - h + 7 * k), (x - w * .9, y - h + 7 * k)]; g = [(x - w * .82, y - h + 5), (x + w * .82, y - h + 5), (x + w, y), (x + w * .68, y), (x + w * .5, y - h * .55), (x - w * .5, y - h * .55), (x - w * .68, y), (x - w, y)]
    white(Polygon(g).buffer(0).union(Polygon(t))); c and wash(Polygon(g).buffer(0).union(Polygon(t)), c, (U(-2, 2), U(-1, 2)), 1.5); pl(t, 1.6, 2); pl(g[1:], 1.6, 2, False); ln(g[-1], (x - w * .82, y - h + 8 * k), 1.6, 2)


def table(x, y, c):
    t = [(x - 46, y - 52), (x + 44, y - 53), (x + 50, y - 44), (x - 52, y - 43)]; L = [(x - 46, y - 44), (x + 44, y - 44), (x + 49, y), (x + 38, y), (x + 32, y - 30), (x - 34, y - 30), (x - 40, y), (x - 51, y)]; g = Polygon(L).union(Polygon(t)); white(g); pl(t, 1.8, 4); pl(L[1:], 1.7, 3, False); ln(L[-1], L[0], 1.7, 2); zig([(x - 44, y - 42), (x + 42, y - 42), (x + 34, y - 32), (x - 36, y - 32)], 4, 84, 1.3, 1)
    for d, h in ((-20, 15), (4, 14), (22, 16)): u = [(x + d, y - 50), (x + d - 1.5, y - 50 - h), (x + d + 9.5, y - 50 - h), (x + d + 8, y - 50)]; white(u); wash(rect(x + d, y - 60, x + d + 8, y - 51), TEA, (0, 0), .5); pl(u, 1.3, 1); ln((x + d + 4, y - 56), (x + d + 9, y - 50 - h - 9), 1.2, 1)


LK = (-.55, .66)      # where the two friends turn their heads: three quarters, so eyes and nose can be read


def street():
    ln((250, 806), (470, 803), 1.8, 14); ln((470, 803), (1210, 802), 1.6, 18); ln((330, 832), (640, 830), 1.8, 20); ln((700, 836), (1300, 832), 1.8, 26, 1)
    zig([(512, 806), (930, 804), (912, 814), (520, 816)], 3.4, 84, 1.5, 3); zig([(530, 836), (820, 834), (880, 844), (790, 856), (590, 858)], 4.4, 2, 1.4, 14)
    stool(566, 826, None); table(664, 842, None); stool(842, 834, RED)
    TOP = {'#f2efe6': '#f3e7cd', '#7fb0dc': '#7fb0dc', '#4c5a78': '#6e7fa6', '#574f55': '#8d8693', '#d8c39a': '#e3cfa0'}
    def drink(L):
        def f(s, a):
            q = (a['P'][ID['finger2-2.' + L]] + a['P'][ID['finger4-2.' + L]] + a['P'][ID['finger1-2.' + L]] * 1.4) / 3.4; s.lathe([(0, 0), (.026, 0), (.034, .11), (0, .11)], q - [0, .05, 0], rims=(2,), w=1.2); i = s.solid; s.line(q + [0, .0, 0], q + [0, .13, .015], w=1.2, over=0); return {i: '#dba26a'}
        return f
    # the glass is in the hand nearest to us, the other hand rests out of sight behind the leg
    m_ = lambda v, yl: tuple(x * (-1 if yl and n == 0 else 1) for n, x in enumerate(v)); sw = lambda a, b, yl: (b, a) if yl else (a, b)
    G_ = lambda yl, look: Pose((0, .43, 0), chest=(.16, 0, 0), head=(.06, look, 0), foot=((-.14, .09, .3), (.12, .09, .38)), knee=((-.25, 1, .3), (.25, 1, .3)), hand=sw(m_((-.15, .86, .32), yl), m_((.27, .44, .10), yl), yl), elbow=sw(m_((-.6, -1, -.2), yl), m_((.5, -.3, -1), yl), yl), grip=sw((m_((.7, .3, .5), yl), m_((.6, -.1, -.7), yl), 1.), (None, None, .3), yl))
    stool(598, 848, BLU); one(596, 850, 100, G_(0, LK[0]), outfit('female_young', 1.6, top=dict(sleeve=.38, loose=.8)), turn=.28, hair='tail', shirt=BLUSH, seat=(.33, .15), face='grin', more=drink('R'), legs=(3.6, 64, .6), w=1.5)
    stool(742, 852, RED); one(744, 854, 100, G_(1, LK[1]), outfit('male_young', 1.7, top=dict(sleeve=.42, loose=.85)), yaw=math.pi + .34, turn=0, hair='short', shirt=DUSK, seat=(.33, .15), face='smile', more=drink('L'), legs=(3.6, 64, .6), w=1.5)


def pole():
    ln((1168, 190), (1164, 836), 2, 10, 1); ln((1186, 186), (1187, 836), 2, 10, 1); zig([(1178, 200), (1185, 200), (1186, 830), (1178, 830)], 3, 84, 1.5, 2)
    for y in (226, 262): white(rect(1140, y, 1216, y + 7)); pl(rect(1140, y, 1216, y + 7), 1.7, 5); [pl([(x, y), (x, y - 8), (x + 6, y - 8), (x + 6, y)], 1.4, 1, False) for x in (1146, 1160, 1194, 1207)]
    b = rect(1154, 430, 1200, 500); white(b); pl(b, 1.8, 5, True, .6); zig(rect(1186, 434, 1198, 496), 4, 86, 1.4, 1); el((1170, 456), 6, 6, 1.4)
    for i in range(7): el((1180 + U(-8, 8), 306 + U(-10, 10)), U(26, 40), U(20, 34), 1.4, U(1.1, 1.6), U(-.4, .4))
    # the cables: long, slack, and off the edge of the paper. they stay high enough that the name fits under them
    for a, b, s in (((-900, 110), (1178, 222), 70), ((-900, 70), (1160, 256), 105), ((-900, 20), (1160, 262), 75), ((1190, 224), (2500, 90), 190), ((1196, 262), (2500, 190), 220), ((1190, 300), (1540, 170), 60), ((430, 500), (1176, 310), 40), ((1190, 320), (1420, 420), 70)): cable(a, b, s, U(1.5, 1.9))
    cv([(1196, 330), (1230, 420), (1212, 470), (1250, 500), (1296, 452)], 1.5); cv([(1160, 320), (1120, 380), (1104, 372)], 1.5)


def vendor():
    b = ganh(.30); K = {'#e07a35': ORA, '#7fa53c': LEAF}; load = {i for i, g in enumerate(b.g) if g[0] in ('#a97c4c', '#c99d55', '#e07a35', '#7fa53c')}; b.p = [q for q in b.p if q[1] in load]; b.wires = [(p, w) for p, w in b.wires if abs(sum(q[0] for q in p) / len(p)) > .5]
    b.p = [(k, g, m, bl, [-v[0], *v[1:3], -v[3], *v[4:]] if k == 0 else [-v[0], *v[1:6], -v[6], *v[7:]]) for k, g, m, bl, v in b.p]; b.wires = [([(-a, y, z) for a, y, z in p], w) for p, w in b.wires]
    zig([(1040, 864), (1214, 862), (1246, 872), (1130, 880), (1062, 876)], 3.6, 3, 1.5, 9)
    p = Pose((0, .86, 0), pelvis=(.03, .08, 0), chest=(.1, -.08, 0), head=(.05, .5, 0), foot=((-.09, .14, -.3), (.08, .09, .24)), toes=((.5, 0), (-.12, 0)), hand=((-.15, 1.36, .27), (.27, .84, .14)), elbow=((-.7, -1, .1), (.4, -.2, -1)), grip=(((.3, .5, .3), (0, -.4, 1), 1.1), (None, None, 1.3)))
    flat(b, 1118, 872, 114, tone=K, w=1.75); one(1121, 870, 112, p, outfit('female_young', 1.56, top=dict(sleeve=.7, loose=.75), low=dict(leg=.93, loose=1.1)), yaw=math.pi, turn=-.25, hair='bun', shirt=LILAC, legs=(3.4, 66, .75), w=1.6, face='smile', more=lambda s, a: hat(s, a, rig('female_young', 1.56), 'nonla'))


PINK, ROSE, IVY = '#e08bb0', '#d4567f', '#6f9a55'


def terrace():
    """the side of the house again, with somebody watering a balcony full of flowers. upstairs is lower than the street, so she is drawn a little smaller:
    she reaches three quarters of the door. it has its own dice, so the rest of the street stays as it was"""
    was = R.getstate(); R.seed(6); floor, rail, sill = 478, 412, 467; no_cable(); bay = box(934, 317, 1092, 481)
    keep = [(c, L) for c, L in C if not (c == YEL and bay.contains(unary_union(L).centroid) and unary_union(L).bounds[0] > 925 and unary_union(L).bounds[1] < 400)]; keep = [(c, [q for m in L for q in parts(m.difference(bay))] if c == GRN else L) for c, L in keep]
    white(bay); C[:] = [c for c in keep if c[1]]; S[:] = [q for q in S if not box(924, 420, 1104, 481).contains(q[0])]
    wash([(940, 312), (1010, 308), (1088, 309), (1090, 350), (1088, 420), (1089, 466), (1010, 467), (941, 466), (940, 400)], YEL, (0, 0), 7, .3)
    # the door: the same shutters as the other windows upstairs, only down to the floor. the balcony comes out in front of it, so a strip of floor can be seen
    white(rect(974, 318, 1036, sill)); dark(rect(977, 321, 1033, sill - 5), .85); pl(rect(973, 317, 1037, sill), 1.8, 7, True, .4); shutter(942, 319, 31, sill - 320); shutter(1037, 319, 31, sill - 320)
    ln((938, sill), (1093, sill - .5), 1.3, 2)
    # two plants on the floor, behind the railing: one with big leaves, and a kumquat, the way they stand at every door before Tet
    leafy(949, floor - 13, 33); pot(949, floor, 19, 15)
    ln((1072, 464), (1071.5, 450), 1.8, 0); ln((1074.5, 464), (1073.5, 450), 1.4, 0); crown = unary_union([Point(1073 + a, 441 + b).buffer(q) for a, b, q in ((0, 0, 11), (-8, 4, 7.5), (8, 3, 8), (-4, -6, 7.5), (5, -7, 7))]); foliage(crown, 24); fruit(crown, 8); pot(1073, floor, 20, 15)
    # she stands out here, close to the rail and right beside the pot she waters
    rx, ry = balcony(1020, floor - 2, (938, 322, 1092, floor + 4), 80); iron(floor, rail)
    # pots all along the rail
    for x, w, c in ((944, 14, '#f0b52b'), (961, 13, ROSE), (978, 13, '#b48ad0'), (995, 13, '#f0b52b'), (rx + 6, 14, RED), (rx + 22.5, 13, PINK), (rx + 38, 12, '#f0b52b')): flowers(x, rail + 9.5, w, 9, c, .86); [cv([(x + u, rail + 2), (x + u, rail - 2), (x + 1.4 + u, rail - 2.6)], 1.1, .1) for u in (-4, 4)]
    water(rx + .4, ry + .2, rx + 6, rail - 5)
    lantern(1053, 322, 9); garden_window(); R.setstate(was)


def garden_window():
    """two pots of flowers on the sill of the window upstairs that has no cat"""
    flowers(579, 452, 15, 11, ROSE, .95); flowers(605, 452, 14, 10, '#f0b52b', .9)


def leafy(x, y, h):
    """long leaves that grow out of one pot, the ones at the back first"""
    for a, k in ((-.62, .72), (.6, .74), (-.3, .95), (.32, .92), (-.88, .5), (.86, .52), (0, 1)):
        l = h * k; e = (x + math.sin(a) * l, y - math.cos(a) * l); u = (math.cos(a) * l * .15, math.sin(a) * l * .15); m = (x + (e[0] - x) * .58, y + (e[1] - y) * .58); q = curve([(x, y), (m[0] + u[0], m[1] + u[1]), e, (m[0] - u[0], m[1] - u[1]), (x, y)], 1.4)
        g = Polygon(q).buffer(0); white(g, .2); wash(g, IVY, (0, 0), .2); put(q, 1.05); ln((x, y), (x + (e[0] - x) * .8, y + (e[1] - y) * .8), .8, 0)


def foliage(g, n, tone=IVY):
    """a mass of small leaves: colour first, then only some of them drawn"""
    white(g); wash(g, tone, (0, 0), 1.2); x0, y0, x1, y1 = g.bounds; k = 0
    for _ in range(n * 12):
        x, y = U(x0, x1), U(y0, y1)
        if k >= n or not g.contains(Point(x, y)): continue
        k += 1; a = math.atan2(y - (y0 + y1) / 2, x - (x0 + x1) / 2) + U(-1.1, 1.1); l = U(3.6, 5.8); e = (x + math.cos(a) * l, y + math.sin(a) * l); u = (-math.sin(a) * l * .26, math.cos(a) * l * .26); m = ((x + e[0]) / 2, (y + e[1]) / 2); q = curve([(x, y), (m[0] + u[0], m[1] + u[1]), e, (m[0] - u[0], m[1] - u[1]), (x, y)], 1.4)
        z = Polygon(q).buffer(0); out = z.difference(g); out.area > .6 and [wash(o, tone, (0, 0), .1) for o in parts(z.buffer(.2).difference(g)) if o.area > 1]; put(q, U(.7, .9))


def fruit(g, n):
    x0, y0, x1, y1 = g.buffer(-3).bounds; at = []
    while len(at) < n:
        q = (U(x0, x1), U(y0, y1))
        if g.buffer(-2).contains(Point(q)) and all(math.dist(q, a) > 5.4 for a in at): at.append(q); o = Point(q).buffer(2.3); white(o); wash(o, ORA, (0, 0), .1); put(list(o.exterior.coords), .85)


def pot(x, y, w, h):
    g = Polygon([(x - w * .42, y - h + 3), (x + w * .42, y - h + 3), (x + w * .32, y), (x - w * .32, y)]); b = rect(x - w / 2, y - h, x + w / 2, y - h + 3.8); white(g); wash(g, ORA, (0, 0), .3); rim(g, 1.3, .15, 0); white(b); wash(b, ORA, (0, 0), .3); pl(b, 1.3, .4)


def lantern(x, y, q):
    """a silk lantern on a string"""
    ln((x, y - 3), (x, y + 6), 1., 0); c = y + 8 + q * .78; g = affinity.scale(Point(x, c).buffer(1), q, q * .8); white(g, .3); wash(g, RED, (0, 0), .4); put(list(g.exterior.coords), 1.2); [cv([(x + s * q * .1, c - q * .78), (x + s * q * .55, c), (x + s * q * .1, c + q * .78)], .85, .1) for s in (-1, 1)]
    for v in (-1, 1): b = rect(x - q * .34, c + v * q * .8 - 1.1, x + q * .34, c + v * q * .8 + 1.1); white(b); wash(b, YEL, (0, 0), .1); pl(b, 1., .2)
    for u in (-1.4, 0, 1.4): ln((x + u, c + q * .8 + 1.2), (x + u * 1.2, c + q * .8 + 7), .8, 0)


def iron(floor, rail):
    """the plain old iron balcony"""
    for i in range(17): x = 946 + i * 8.8; ln((x, rail + 1), (x, floor - 2), 1.4, 2)
    ln((938, rail), (1094, rail - .6), 1.9, 6, 1); ln((938, floor), (1096, floor - .6), 1.9, 8, 1)


def no_cable():
    """the cable from the pole stops at the pole instead of running across the balcony"""
    S[:] = [q for q in S if not (q[1].part == POLE and q[0].bounds[0] < 520 and q[0].bounds[2] > 1120 and q[0].bounds[3] > 440)]


def water(x, y, x1, y1):
    """what comes out of the can, in a few broken arcs"""
    arc = lambda a, b: curve([(x + a + t * (x1 + b - x - a), y + 1.5 + (y1 - y) * t * t) for t in (0, .3, .55, .8, 1)], 1.2); g = Polygon(arc(-1.3, -3.6) + arc(1.3, 3.6)[::-1]).buffer(.3); white(g); wash(g, '#8fcbe6', (0, 0), .1)
    for d in (-1, 0, 1):
        L = LineString(arc(d * 1.1, d * 2.8)); u = U(0, 1.5)
        while u < L.length: put([L.interpolate(u).coords[0], L.interpolate(min(L.length, u + 2.8)).coords[0]], .9); u += U(4.2, 5.6)


def flowers(x, y, w, h, c, z=1.):
    """a clay pot with its foot at (x, y), leaves and a handful of blossoms"""
    for i in range(9):
        a = -1.2 + i * .3 + U(-.1, .1); l = U(7, 12) * z; o = (x + math.sin(a) * w * .25, y - h); e = (o[0] + math.sin(a) * l, o[1] - math.cos(a) * l * .9); n = (math.cos(a) * 2 * z, math.sin(a) * 2 * z); m = ((o[0] + e[0]) / 2, (o[1] + e[1]) / 2); g = Polygon(curve([o, (m[0] + n[0], m[1] + n[1]), e, (m[0] - n[0], m[1] - n[1])], 1.5, True)).buffer(0); white(g); wash(g, LEAF, (0, 0), .3); rim(g, .95, .15, 0)
    for a, l in ((-.95, 11), (-.35, 14), (.25, 11.5), (.8, 13.5), (.05, 7)):
        q = (x + math.sin(a) * l * z * .95, y - h - math.cos(a) * l * z); r = U(2.7, 3.4) * (z + .1); g = Polygon([(q[0] + math.cos(t) * r * (1 + .2 * math.cos(5 * t)), q[1] + math.sin(t) * r * (1 + .2 * math.cos(5 * t))) for t in [i * .21 for i in range(30)]]).buffer(0); white(g, .2); wash(g, c, (0, 0), .2); put(list(g.exterior.coords), .95); put([(q[0] - .4, q[1]), (q[0] + .5, q[1] + .3)], 1.3)
    g = Polygon([(x - w * .42, y - h + 3), (x + w * .42, y - h + 3), (x + w * .32, y), (x - w * .32, y)]); b = rect(x - w / 2, y - h, x + w / 2, y - h + 3.4)
    white(g); wash(g, ORA, (0, 0), .3); rim(g, 1.3, .15, 0); white(b); wash(b, ORA, (0, 0), .3); pl(b, 1.3, .4)


# Which thing is which, so the page can draw it the way somebody would on the spot: the shop first, in big
# lines; then what makes it a shop; then the people; then tree and cables; then the street behind it; darks last.
start(8); ORDER = [far, behind, tree, upstairs, door, tea, awning, signs, street, pole, vendor]
for i, f in enumerate(ORDER): PART[0] = i; f()
FAR, BEHIND, TREE, UP, DOOR, TEA_, AWN, SIGN, STREET, POLE, VENDOR = range(11); SHOP = (STREET, AWN, UP, DOOR, TEA_)


PART[0] = UP; terrace()


def plan(k):
    of = lambda *p, f=lambda q: True: [q for a in p for q in k if q[1].part == a and f(q)]; line = lambda q: q[1].fill < 2; big = lambda q: q[1].fill == 0 and 84 < q[0].length < 1.12 * math.dist(q[0].coords[0], q[0].coords[-1])
    frame = nearest(of(*SHOP, f=big), (250, 806)); done = {id(q[0]) for q in frame}; rest = lambda q: line(q) and id(q[0]) not in done; dim = lambda q: not line(q)
    return [(frame, 1600), (of(SIGN, AWN, UP, DOOR, TEA_, f=rest), 1700), (of(STREET, VENDOR, f=rest), 850), (of(TREE, POLE, f=rest), 750), (of(BEHIND, FAR, f=rest), 800), (of(TEA_, AWN, UP, DOOR, SIGN, STREET, VENDOR, TREE, POLE, BEHIND, FAR, f=dim), 1300)]


# the faint pencil lines somebody puts down before the ink
GUIDE = [[(330, 806), (1330, 800)], [(484, 236), (484, 826)], [(930, 236), (930, 826)], [(1098, 276), (1100, 826)], [(430, 336), (1130, 330)], [(430, 474), (1130, 470)], [(420, 562), (1130, 556)], [(500, 254), (1000, 250)], [(484, 474), (930, 800)], [(930, 474), (484, 800)], [(1176, 120), (1176, 850)], [(368, 830), (368, 400)],
         [(368 + 104 * math.cos(i * .33), 344 + 84 * math.sin(i * .33)) for i in range(21)], [(600 + 24 * math.cos(i * .4), 742 + 26 * math.sin(i * .4)) for i in range(17)], [(738 + 24 * math.cos(i * .4), 744 + 26 * math.sin(i * .4)) for i in range(17)], [(1118 + 22 * math.cos(i * .4), 700 + 24 * math.sin(i * .4)) for i in range(17)], [(1118, 724), (1112, 870)]]
finish('store', 1600, 900, 'art', 0, plan, GUIDE)
