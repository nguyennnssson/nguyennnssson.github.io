"""The three projects and one glass of iced tea, same pen, same few colours."""
from figures import *
from folk import *
INK_ = '#cfd8e2'
YEL, GRN, RED, BLU, LEAF, ORA, TEA = '#f0b52b', '#2f8064', '#d4432f', '#3b6fb0', '#7da35a', '#ee8a35', '#c97f3c'
GY = 560


def floor(x0, x1, sx0, sx1):
    ln((x0, GY), (x1, GY - 1), 2, 20); ln((x0 + 50, GY + 13), (x1 - 90, GY + 11), 1.7, 26); zig([(sx0, GY - 2), (sx1, GY - 4), (sx1 + 50, GY + 9), (sx0 + 40, GY + 12)], 4, 2, 1.6, 12)


def shrink(k=.62, x=300):
    """same nib, smaller drawing: pull everything towards a point on the ground"""
    S[:] = [(affinity.scale(l, k, k, origin=(x, GY)), w * NIB) for l, w in S]; C[:] = [(c, [affinity.scale(m, k, k, origin=(x, GY)) for m in L]) for c, L in C]; FINE[0] = .74


NIB = .74
def ground(x0, x1):
    ln((x0, GY), (x1, GY - 1), 1.8, 24); ln((x0 + 60, GY + 14), (x1 - 70, GY + 12), 1.6, 26)


def faint(f):
    FINE[0] = .5; f(); FINE[0] = .74


def under(f):
    """draw something behind what is already on the paper"""
    a, b = S[:], C[:]; S.clear(); C.clear(); PART[0] += 1; f(); PART[0] -= 1; return a, b


def front(t):
    """put the first drawing back on top, on its own patch of paper"""
    g = unary_union([l.buffer(5) for l, _ in t[0]]); g = unary_union([Polygon(q.exterior) for q in parts(g.buffer(4).buffer(-6))]); white(g); S.extend(t[0]); C.extend(t[1])


def round_(pts, r): g = Polygon(pts).buffer(-r).buffer(r); return g


def bin_():
    start(21); FINE[0] = 1.0; zig([(190, GY - 2), (420, GY - 4), (500, GY + 12), (230, GY + 14)], 4, 2, 1.8, 14)
    b = [(196, 232), (404, 226), (384, 552), (218, 556)]; g = Polygon(b); white(g); wash([(214, 262), (330, 250), (318, 420), (330, 520), (238, 530), (224, 400)], GRN, (0, 0), 9, .3)
    pl([b[0], b[3]], 2.2, 8, False, 1); pl([b[1], b[2]], 2.2, 8, False, 1); cv([(218, 556), (260, 564), (340, 563), (384, 552)], 2.2)
    for x0, x1 in ((236, 250), (276, 282), (322, 318), (364, 350)): ln((x0, 262), (x1, 542), 1.6, 8)
    zig([(364, 252), (402, 248), (383, 546), (346, 552)], 5, 84, 1.7, 5); zig([(384, 252), (402, 248), (383, 546), (368, 548)], 5, 80, 1.7, 5)
    e = affinity.scale(Point(300, 230).buffer(1), 106, 24); white(e); 
    # what it holds
    dark(affinity.scale(Point(300, 232).buffer(1), 98, 17), .8)
    for q, c in (([(232, 228), (258, 176), (300, 196), (284, 238)], None), ([(290, 234), (300, 168), (352, 182), (344, 236)], ORA), ([(340, 236), (356, 192), (384, 214), (376, 238)], None)): white(q); c and wash(q, c, (2, 1), 2); pl(q, 1.8, 4); ln(q[0], q[2], 1.3, 0)
    q = [(262, 236), (268, 186), (276, 176), (276, 160), (288, 160), (288, 176), (297, 187), (294, 238)]; white(q); pl(q, 1.7, 2); ln((267, 200), (296, 200), 1.4, 1)
    f = affinity.scale(Point(300, 232).buffer(1), 106, 25).difference(affinity.translate(affinity.scale(Point(300, 230).buffer(1), 100, 18), 0, -3)).intersection(box(0, 230, 900, 300)); white(f); el((300, 231), 106, 25, 2.1, .56, 0, -.12); el((300, 229), 98, 18, 1.6, .54, 0, -.08); el((300, 231), 106, 25, 1.9, .14, 0, 3.0); el((300, 231), 106, 25, 1.9, .14, 0, 5.5)
    # the lid, thrown open, with the sensor's two eyes
    L = affinity.rotate(affinity.scale(Point(218, 128).buffer(1), 108, 40), -58); white(L); wash(affinity.scale(L, .84, .84), GRN, (3, 2), 5, .3); rim(L, 2.2, .7); L2 = affinity.scale(L, .84, .8); rim(L2, 1.5, .7); zig(affinity.translate(L2, 9, 6).intersection(L2).difference(affinity.translate(L2, -16, -10)), 5, 40, 1.6, 2)
    q = affinity.rotate(box(188, 108, 248, 140), -58); white(q); pl(list(q.exterior.coords)[:4], 1.9, 3)
    for d in (-14, 14): c = affinity.rotate(Point(218 + d, 124), -58, origin=q.centroid).coords[0]; el(c, 9, 9, 1.8, 1.3); el(c, 4, 4, 1.7, 1.6)
    for i in range(3): el((268, 116), 26 + i * 17, 26 + i * 17, 1.9, .2, 0, -.35)
    pl([(212, 236), (194, 216)], 1.8, 3, False)
    q = [(268, 372), (326, 370), (322, 432), (272, 434)]; white(q); pl(q, 1.8, 4); [ln((278, 420 - i * 14), (278 + 34, 420 - i * 14), 3.2, 0) for i in range(3)]
    shrink(.56, 300); ground(40, 590)
    zig([(80, GY - 1), (200, GY - 2), (180, GY + 9), (100, GY + 10)], 3.6, 2, 1.5, 9)
    p = Pose((0, .9, -.02), pelvis=(.03, 0, 0), chest=(.12, .1, 0), head=(.22, -.1, 0), foot=((-.09, .09, .2), (.1, .09, -.2)), toes=((0, -.05), (0, .25)), hand=((-.17, 1.17, .455), (.27, .83, .02)), grip=(((.2, .25, 1), (.25, -1, 0), .6), ((0, -1, .12), (-1, 0, 0), .4)), elbow=((-.6, -1, -.3), (.3, -.3, -1)))
    one(136, GY + 5, 172, p, outfit(top=dict(sleeve=.4, loose=.85)), turn=.22, pitch=.04, tone='#a9c4e4', w=1.65)
    # the lorry that only comes when it is told to
    cv([(372, 250), (430, 214), (480, 232)], 1.3); [ln((480 + i * 0, 232), p, 1.3, 1) for i, p in enumerate(((470, 220), (464, 234)))]
    t = under(lambda: None); FINE[0] = .56
    pl([(440, 270), (536, 268), (540, 356), (442, 360)], 1.8, 7, True, .4); pl([(540, 300), (572, 302), (588, 330), (588, 358), (540, 358)], 1.8, 4); pl([(548, 308), (568, 310), (580, 330), (548, 330)], 1.5, 2); zig([(446, 276), (532, 274), (534, 292), (446, 296)], 4, 84, 1.7, 2); [ln((462 + i * 19, 300), (462 + i * 19, 354), 1.5, 3) for i in range(4)]
    for x in (466, 566): w = Point(x, 360).buffer(13); white(w); el((x, 360), 13, 13, 2, 1.4); el((x, 360), 5, 5, 1.6)
    ln((410, 374), (600, 373), 1.7, 14); front(t); FINE[0] = .74; finish('bin', 640, 420, 'art', 172)


RUN = Pose((0, .93, 0), pelvis=(.12, .1, 0), chest=(.2, -.16, 0), head=(.12, 0, 0), foot=((-.09, .47, .3), (.09, .45, -.55)), toes=((.1, 0), (1.25, 0)), knee=((0, .3, 1), (0, -.4, 1)), hand=((-.27, 1.02, -.2), (.13, 1.26, .36)), elbow=((-.35, .1, -1), (.5, -1, -.3)), grip=((None, None, 1.2), (None, None, 1.2)))


def fit():
    start(33); FINE[0] = 1.0; zig([(150, GY - 2), (400, GY - 4), (470, GY + 12), (190, GY + 14)], 4, 2, 1.8, 14)
    p = [(150, 76), (352, 58), (376, 520), (180, 548)]; ln((139, 40), (170, GY + 20), .9, 14); ln((354, 30), (382, GY), .9, 14)
    s = round_([(352, 58), (366, 62), (392, 518), (376, 522)], 1); g = round_(p, 24); u = g.union(affinity.translate(g, 13, -2)); white(u); rim(u, 2.2, .6); rim(g, 2, .6); zig(u.difference(g).intersection(box(300, 0, 900, 900)), 4, 6, 1.6, 1)
    i = round_([(166, 98), (340, 82), (362, 500), (192, 524)], 14); rim(i, 1.6, .5); wash([(180, 116), (322, 100), (336, 250), (300, 330), (200, 350), (190, 230)], YEL, (0, 0), 10, .3); ln((240, 82), (270, 79), 2.6, 0)
    for k, h in enumerate((34, 52, 46, 78, 96)): x = 208 + k * 27; y = 496 - k * 2.6; q = [(x, y), (x - 2, y - h), (x + 15, y - h - 2), (x + 17, y - 2)]; pl(q, 1.8, 3); zig(q, 4.4, 40, 1.6, 1)
    # he runs straight out of the screen
    one(300, 486, 236, RUN, outfit(top=dict(sleeve=.36, loose=.7), low=dict(leg=.36, loose=1.1)), turn=.3, tone=RED, legs=(5.4, 62, .75), w=2.1)
    for y, a, c in ((188, 60, 146), (262, 30, 150), (344, 66, 156)): ln((a, y), (c, y - 5), 1.7, 10)
    shrink(.7, 260); ground(30, 600); t = under(lambda: None); FINE[0] = .56
    # the lake he is heading for: a rail, two trees, water
    for i in range(17): ln((392 + i * 13, 486), (392 + i * 13, 540), 1.5, 3)
    ln((380, 484), (606, 483), 1.9, 14, 1); ln((384, 528), (604, 527), 1.6, 10)
    for x, h in ((468, 330), (566, 366)):
        cv([(x, 484), (x - 5, 440), (x + 4, h + 40)], 2); cv([(x + 9, 484), (x + 4, 440), (x + 12, h + 44)], 2)
        for _ in range(58): t_ = U(0, 6.28); q = U(.15, 1) ** .5; u, v = x + 6 + 46 * q * math.cos(t_), h + 30 * q * math.sin(t_); cv([(u + i * 3.4 + (3 if i % 2 else 0), v + (-4 if i % 2 else U(0, 2))) for i in range(int(U(4, 8)))], 1.7, .3)
    for y in (470, 460, 448): ln((U(388, 440), y), (U(470, 600), y - 1), 1.3, 8)
    front(t); FINE[0] = .74; finish('fit', 640, 420, 'art', 172)


LIFT = Pose((0, .88, -.04), pelvis=(.12, 0, 0), chest=(.02, 0, 0), head=(-.04, 0, 0), foot=((-.24, .09, 0), (.24, .09, 0)), toes=((0, -.35), (0, .35)), knee=((-.35, .2, 1), (.35, .2, 1)), hand=((-.4, 1.86, .0), (.4, 1.86, .0)), elbow=((-1, -.1, .1), (1, -.1, .1)), shrug=(.32, .32), grip=(((0, 1, .1), (0, -.1, 1), 1.25), ((0, 1, .1), (0, -.1, 1), 1.25)))


def gym():
    start(45); FINE[0] = 1.0; zig([(150, GY - 2), (380, GY - 4), (450, GY + 12), (190, GY + 14)], 4, 2, 1.8, 14); K, X = 226, 272
    by = GY - 6 - 1.945 * K; bar = [(52, by - 4), (494, by - 7), (494, by + 1), (52, by + 4)]
    pl([bar[0], bar[1]], 1.9, 3, False); pl([bar[3], bar[2]], 1.9, 3, False)
    for s in (-1, 1):
        for d, h, w_ in ((176, 78, 20), (199, 60, 15), (215, 40, 10)):
            c = X + s * d; q = box(c - w_ / 2, by - h, c + w_ / 2, by + h).buffer(3); white(q); d == 176 and wash(q, RED, (2, 1), 2, .2); rim(q, 2.1, .6); zig(box(c, by - h, c + w_ / 2, by + h), 4, 86, 1.6, 1)
    s_, a_ = one(X, GY - 6, K, LIFT, outfit('male_young_strong', 1.7, top=dict(sleeve=.1, loose=.5), low=dict(leg=.36, loose=.9)), turn=math.pi / 2, tone=INK_, legs=(5, 64, .95), w=2, face='effort')
    # what the camera sees: a dotted skeleton
    q = [tuple(s_.cam(a_['P'][ID[n + e]][None])[0, :2]) for n in ('wrist.', 'lowerarm01.', 'upperarm01.', 'upperleg01.', 'lowerleg01.', 'foot.') for e in 'RL']
    C.append((RED, [Point(p).buffer(6) for p in q]))
    c = box(470, 330, 548, 384).buffer(4); white(c); rim(c, 2.1, .6); el((490, 357), 17, 17, 1.9, 1.2); el((490, 357), 9, 9, 1.7, 1.5); zig(box(520, 332, 546, 382), 4.4, 86, 1.6, 1); white(box(498, 316, 526, 328)); pl(rect(498, 316, 526, 328), 1.7, 2)
    for x in (468, 512, 560): ln((510, 390), (x, GY + 4), 2, 5, x == 512)
    ln((488, 470), (536, 470), 1.6, 4)
    for y in (322, 372): 
        a, d = (468, 352), (392, y - 70 if y == 322 else y + 40)
        for i in range(6): t = i / 6; ln((a[0] + (d[0] - a[0]) * t, a[1] + (d[1] - a[1]) * t), (a[0] + (d[0] - a[0]) * (t + .09), a[1] + (d[1] - a[1]) * (t + .09)), 1.5, 0)
    shrink(.64, 300); ground(30, 610); t = under(lambda: None); FINE[0] = .56
    # the room behind: a window, a rack, a clock
    pl(rect(196, 226, 368, 372), 1.8, 9, True, .4); [ln((x, 226), (x, 372), 1.5, 4) for x in (253, 311)]; ln((196, 300), (368, 299), 1.5, 4)
    pl(rect(506, 300, 604, 306), 1.5, 4); el((556, 262), 20, 20, 1.9, 1.2); ln((556, 262), (556, 249), 1.6, 0); ln((556, 262), (565, 267), 1.6, 0)
    for y in (430, 478, 526):
        ln((14, y), (128, y - 1), 1.9, 7, 1)
        for x in (30, 66, 102): dark(rect(x - 13, y - 17, x - 6, y - 2), .8); dark(rect(x + 6, y - 17, x + 13, y - 2), .8); pl(rect(x - 14, y - 18, x - 6, y - 2), 1.6, 1); pl(rect(x + 6, y - 18, x + 14, y - 2), 1.6, 1); ln((x - 6, y - 10), (x + 6, y - 10), 2, 0)
    ln((18, 404), (18, GY), 1.9, 6, 1); ln((126, 404), (126, GY), 1.9, 6, 1); front(t); FINE[0] = .74; finish('gym', 640, 420, 'art', 172)


def glass():
    start(57); FINE[0] = 1.0; zig([(150, 556), (420, 554), (500, 570), (210, 576)], 4, 2, 1.6, 12)
    # one stool, one glass, one seat kept for whoever is reading
    t = [(150, 344), (440, 338), (462, 372), (128, 380)]; L = [(140, 380), (450, 374), (478, 560), (430, 562), (404, 432), (190, 436), (166, 566), (114, 566)]; g = Polygon(L).union(Polygon(t)).buffer(0); white(g); wash([(150, 350), (430, 346), (456, 380), (466, 520), (436, 540), (408, 424), (188, 430), (160, 540), (126, 550), (140, 440)], BLU, (3, 1), 6, .3)
    pl(t, 2.2, 8, True, .7); pl(L[1:], 2.1, 6, False, .4); ln(L[-1], L[0], 2.1, 6); zig([(156, 384), (446, 378), (408, 426), (186, 430)], 5.5, 84, 1.7, 3); zig([(440, 400), (456, 398), (474, 552), (456, 552)], 5, 84, 1.7, 2); zig([(116, 556), (146, 420), (156, 420), (134, 560)], 5, 84, 1.7, 2)
    q = [(222, 124), (366, 120), (344, 350), (246, 352)]; white(q); wash([(238, 196), (354, 192), (342, 334), (254, 340)], TEA, (0, 0), 5, .3)
    pl([q[0], q[3]], 2.2, 3, False, 1); pl([q[1], q[2]], 2.2, 3, False, 1); el((294, 122), 72, 15, 2.1); el((294, 122), 66, 11, 1.5); el((295, 192), 62, 12, 1.7); el((295, 350), 49, 10, 2.1, .56, 0, -.1); el((295, 342), 45, 8, 1.5, .56, 0, -.1)
    for x, y, a in ((262, 214, 14), (312, 224, -20), (284, 262, 32), (322, 280, 8), (270, 300, -12)): c = affinity.rotate(box(x - 17, y - 16, x + 17, y + 16), a); white(c); pl(list(c.exterior.coords)[:4], 1.7, 2); ln(affinity.rotate(Point(x - 8, y + 9), a, origin=(x, y)).coords[0], affinity.rotate(Point(x + 9, y + 9), a, origin=(x, y)).coords[0], 1.4, 0)
    zig([(338, 210), (352, 208), (341, 336), (330, 336)], 5, 84, 1.6, 2)
    ln((300, 262), (378, 22), 2.1, 2); ln((308, 264), (387, 26), 2.1, 2); el((382, 23), 5, 3, 1.7)
    q = [(112, 300), (190, 292), (206, 340), (120, 350)]
    for x, y in ((176, 332), (190, 338), (402, 336), (416, 341)): white(Point(x, y).buffer(8)); el((x, y), 8, 6, 1.7, 1.1, .4)
    for y in (170, 232, 290): 
        x = 226 + (y - 124) * .1 ; el((x - 3, y), 2.5, 4, 1.4, 1.1)
    shrink(.72, 300); ground(60, 560); finish('glass', 600, 450, 'art', 140)


def wires():
    """the cables of the first drawing, further along the street. they come in high on the left, pass over the title and
    sink a little towards the menu, so they need no room of their own; the birds are added by the page"""
    start(71); FINE[0] = .8
    for y, d in WIRES: cv([(u, y + d * (1 - ((u - 1250) / 1250) ** 2)) for u in range(-100, 1701, 100)], 1.9, .4)
    FINE[0] = .74; finish('wires', 1600, 52, 'art')


WIRES = [(2, 36), (9, 33), (6, 40)]   # height at the left edge, and how far it sinks. the first one is the perch, assets/js/site.js knows it too


if __name__ == '__main__': bin_(); fit(); gym(); glass(); wires()
