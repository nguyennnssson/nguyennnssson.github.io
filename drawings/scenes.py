"""Draft 11: the intern facing his laptop, the road from Hanoi, the table at the end, and four shelves."""
from more import *
WOOD, SMOKE = '#c99a5b', '#9aa3ad'
STEEL = '#8d99a5'


def ell(x, y, a, b=None): return affinity.scale(Point(x, y).buffer(1), a, b or a)
def patch(q, c=None, w=1.7, over=3, again=0, rag=2, dry=.1):
    """a flat thing: paper, maybe colour, outline"""
    white(q); c and wash(q, c, (1, 1), rag, dry); rim(q, w, .4, .15) if hasattr(q, 'area') else pl(q, w, over, True, again)


# --------------------------------------------------------------- the road
def tree_(x, h):
    ln((x - 3, GY), (x - 2, GY - h * .55), 1.7, 3); ln((x + 4, GY), (x + 3, GY - h * .5), 1.7, 3); g = [(x + math.cos(i * .785) * h * U(.24, .32), GY - h * .72 + math.sin(i * .785) * h * U(.2, .28)) for i in range(8)]; wash(g, LEAF, (4, 2), 4, .2)
    for i in range(7): a = i * .9; cv([(x + math.cos(a) * h * .16 + j * 4.5 - 9, GY - h * .72 + math.sin(a) * h * .18 + (4 if j % 2 else -3)) for j in range(5)], 1.5, .4)


def stone(x, t, k=1.):
    """a kilometre stone, red on top, like the ones along every road at home"""
    w = 48 * k; h = 78 * k; q = Polygon([(x - w, GY), (x - w, GY - h * .62), *[(x + math.cos(a) * w, GY - h * .62 - math.sin(a) * h * .38) for a in [3.1416 - i * .2618 for i in range(13)]], (x + w, GY)]); white(q); top_ = q.intersection(box(x - 99, 0, x + 99, GY - h * .6)); wash(top_, RED, (1, 1), 2, .15); rim(q, 1.9, .4, .1); ln((x - w, GY - h * .6), (x + w, GY - h * .6), 1.5, 1)
    w2 = letters(t, None, 12 * k, 1, 0, wd := .62 if len(t) > 6 else .8); letters(t, (x - w2 / 2 - 2, GY - h * .2), 12 * k, 2.1, 0, wd); zig([(x + w - 7, GY - h * .56), (x + w - 1, GY - h * .56), (x + w - 1, GY - 2), (x + w - 7, GY - 2)], 4, 84, 1.3, 1)


def road():
    start(41); FINE[0] = .8; W = 1900
    for i in range(6): ln((i * 330 - 30, GY + U(-1, 1)), (i * 330 + 310, GY + U(-1, 1)), 1.8, 26)
    for i in range(16): x = i * 124 + U(0, 40); ln((x, GY + 24), (x + U(30, 60), GY + 23), 1.6, 3)
    ln((60, GY + 46), (900, GY + 44), 1.6, 40); ln((1000, GY + 45), (1780, GY + 44), 1.6, 40)
    stone(676, 'HÀ NỘI'); stone(1624, 'ROCHESTER', 1.0)
    for x, h in ((880, 74), (930, 58), (1240, 80), (1440, 60)): tree_(x, h)
    for x in (610, 742, 1010, 1130, 1330, 1540, 1700, 1760):
        for i in range(4): ln((x + i * 5, GY), (x + i * 7 - 6, GY - U(8, 17)), 1.4, 1)
    finish('road', W, 150, 'art', GY - 100)


def rider():
    """a Honda, a helmet and everything he owns on his back"""
    start(43); FINE[0] = .86; K = 150; X, Y = 190, GY; p = lambda x, y: (X + x * K, Y - y * K); P_ = lambda L: [p(*a) for a in L]
    bod = outfit(top=dict(sleeve=.42, loose=.85)); r = bod[0]; ps = Pose((0, .87, -.24), pelvis=(-.02, 0, 0), chest=(.16, 0, 0), head=(.12, 0, 0), foot=((-.13, .43, .12), (.13, .43, .1)), hand=((-.27, 1.07, .33), (.27, 1.07, .33)), elbow=((-.6, -1, -.2), (.6, -1, -.2)), grip=(((.12, -.25, 1), (0, -1, -.2), 1.0), ((-.12, -.25, 1), (0, -1, -.2), 1.0)))
    def body(part):
        s = Scene(Cam(X, Y, K, .0), drop=(lambda c: (c[:, 0] > 0) & (c[:, 1] < .86)) if part else (lambda c: ~((c[:, 0] > 0) & (c[:, 1] < .95)))); a = s.person(r, ps, hair='crop', seat=(.79, .02), **bod[1])
        if part:
            hat(s, a, r, 'helmet'); e = np.array([[0., 1.28, -.0]]); th = np.linspace(0, 6.283, 24, endpoint=False); B_ = lambda y, z, ry, rz, t: s.ball(np.array([0, y, z]), (t, ry, rz), Rx(.16), PROP_, 100 + s.solid)
            s.solid += 1; B_(1.17, -.335, .235, .115, .15); s.outline = {100 + s.solid}; bp = s.solid; s.solid += 1; B_(1.08, -.42, .12, .06, .12); s.outline |= {100 + s.solid}
            s.line(*curve3([(-.17, 1.37, -.27), (-.19, 1.4, -.17), (-.185, 1.3, -.05), (-.17, 1.14, -.1), (-.15, 1.02, -.24)]), curved=True, w=2.2)
            s.render(); sketch(s, {(1, TOP_): '#7fa3d1', (1, HAT_): RED}, {(1, LOW_): HATCH}, w=1.7, props={bp: YEL, bp + 1: YEL})
        else: s.render(); sketch(s, None, {(1, LOW_): (3.4, 66, 2)}, w=1.6)
    body(0)
    for x in (-.6, .64):
        c = p(x, .29); white(ell(*c, .3 * K)); el(c, .29 * K, .29 * K, 2.6, 1.6); el(c, .235 * K, .235 * K, 1.5, 1.05); patch(ell(*c, .055 * K), None, 1.6)
        for i in range(12): a = i * .5236 + .2; ln((c[0] + math.cos(a) * 9, c[1] + math.sin(a) * 9), (c[0] + math.cos(a + .1) * .23 * K, c[1] + math.sin(a + .1) * .23 * K), 1.1, 0)
    patch(P_([(.44, .84), (.51, .84), (.68, .3), (.62, .27)]), None, 1.7, 2)                       # fork
    q = Polygon([p(.64 + math.cos(a) * r, .29 + math.sin(a) * r) for r, A in ((.35, range(4, 27)), (.3, range(26, 3, -1))) for a in [i * .1 for i in A]]).buffer(1); patch(q, RED, 1.6)
    q = P_([(.0, .42), (.24, .42), (.3, .2), (.06, .18)]); white(q); dark(q, .7, 60); pl(q, 1.7, 2)                                                                              # engine
    q = Polygon(curve(P_([(-.95, .47), (-.88, .6), (-.62, .7), (-.2, .69), (.08, .62), (.05, .46), (-.2, .42), (-.33, .33), (-.45, .52), (-.62, .6), (-.8, .56)]), 5, True)).buffer(0); patch(q, RED, 1.9)
    q = Polygon(curve(P_([(.02, .6), (.16, .46), (.3, .5), (.4, .72), (.44, .93), (.53, .92), (.53, .74), (.44, .46), (.33, .32), (.16, .32), (.0, .44)]), 5, True)).buffer(0); patch(q, '#f3e7cd', 1.9); ln(p(.46, .84), p(.37, .46), 1.3, 1)
    q = LineString(P_([(.1, .22), (-.1, .19), (-.4, .2), (-.92, .27)])).buffer(6.5); patch(q, None, 1.7); zig(q, 5, 80, 1.2, 1)
    q = Polygon(curve(P_([(-.72, .72), (-.7, .79), (-.35, .81), (.0, .75), (.03, .69), (-.3, .7)]), 5, True)).buffer(0); white(q); dark(q, .7, 60); rim(q, 1.7, .4)
    ln(p(-.95, .74), p(-.66, .75), 2, 2); ln(p(-.92, .73), p(-.88, .6), 1.6, 1); patch(P_([(-.99, .56), (-.93, .6), (-.92, .52), (-.98, .5)]), RED, 1.6, 1)
    patch(ell(*p(.53, .98), .085 * K, .09 * K), '#f3e7cd', 1.9); el(p(.58, .98), .035 * K, .07 * K, 1.6); ln(p(.5, 1.05), p(.35, 1.07), 2.6, 2)
    body(1)
    ln(p(.4, 1.07), p(.33, 1.26), 1.6, 1); patch(ell(*p(.32, 1.31), 11, 7.5), None, 1.6); 
    finish('rider', 340, 290, 'art', GY - 282)


# --------------------------------------------------------------- four shelves, one thing each that is not a logo
def shelf(name, seed, thing):
    start(seed); FINE[0] = .86; x0, x1, y = 14, 706, 150; q = [(x0, y), (x1, y - 1), (x1 + 3, y + 13), (x0 - 2, y + 14)]; pl(q, 1.9, 5, True, .6); wash(q, WOOD, (1, 1), 2, .4); ln((x0 + 60, y + 6), (x0 + 230, y + 7), 1.2, 9); ln((x0 + 330, y + 7), (x0 + 560, y + 6), 1.2, 9)
    for x in (22, 648): patch([(x - 5, y + 15), (x + 5, y + 15), (x + 5, y + 44), (x - 5, y + 44)], None, 1.6, 2); cv([(x + 5, y + 40), (x + 14, y + 30), (x + 18, y + 16)], 1.6)
    thing(y); finish(name, 720, 214, 'art')


def pencils(y):
    for x, h, c, a in ((622, 74, YEL, -.16), (640, 88, RED, .02), (656, 70, BLU, .2)):
        g = affinity.rotate(Polygon([(x - 6, y - 40), (x - 6, y - 40 - h + 16), (x, y - 40 - h), (x + 6, y - 40 - h + 16), (x + 6, y - 40)]), math.degrees(a), origin=(x, y - 40)); patch(g, c, 1.7); 
    q = [(606, y - 58), (674, y - 58), (668, y - 2), (612, y - 2)]; patch(q, '#cfe0f2', 1.9, 3, .4); zig([(652, y - 56), (672, y - 56), (666, y - 4), (650, y - 4)], 4.4, 80, 1.4, 1)


def cat(y):
    """asleep where the machine is warm"""
    b = Polygon(curve([(560, y - 2), (556, y - 30), (580, y - 56), (624, y - 62), (662, y - 48), (676, y - 20), (670, y - 2)], 5, True)).buffer(0); patch(b, ORA, 2); h = Polygon(curve([(548, y - 4), (540, y - 24), (550, y - 42), (574, y - 46), (594, y - 34), (596, y - 12), (584, y - 2)], 4, True)).buffer(0)
    for a in ([(546, y - 34), (545, y - 56), (562, y - 44)], [(576, y - 44), (592, y - 56), (594, y - 32)]): patch(a, ORA, 1.8, 1)
    patch(h, None, 2); cv([(553, y - 22), (558, y - 18), (564, y - 22)], 1.7, .1); cv([(574, y - 23), (580, y - 19), (586, y - 24)], 1.7, .1); cv([(566, y - 13), (569, y - 10), (572, y - 13)], 1.6, .1)
    for s in (-1, 1): ln((569 + s * 12, y - 12), (569 + s * 34, y - 15), 1, 0); ln((569 + s * 12, y - 9), (569 + s * 33, y - 7), 1, 0)
    t = LineString(curve([(674, y - 14), (690, y - 8), (686, y + 14), (672, y + 34), (682, y + 46)], 4)).buffer(5.5); patch(t, ORA, 1.8)
    for x in (612, 630, 648): cv([(x, y - 60), (x + 6, y - 48), (x + 4, y - 38)], 1.7)
    w = 0
    for x, yy, k in ((566, y - 74, 9), (580, y - 96, 12)): pl([(x, yy), (x + k, yy), (x, yy + k), (x + k, yy + k)], 1.7, 0, False)


def radio(y):
    q = box(560, y - 62, 682, y - 2).buffer(-6).buffer(6); patch(q, '#8fb7a0', 2); g = ell(594, y - 32, 21); patch(g, None, 1.8); [el((594, y - 32), r, r, 1.3) for r in (15, 9, 3)]; q = rect(628, y - 52, 672, y - 36); patch(q, None, 1.6, 1); ln((648, y - 52), (648, y - 36), 1.8, 0); [patch(ell(x, y - 20, 6), RED if x == 637 else None, 1.6) for x in (637, 662)]; ln((672, y - 62), (700, y - 128), 1.8, 0); cv([(576, y - 62), (580, y - 78), (650, y - 78), (656, y - 62)], 2)
    for x, yy in ((600, y - 92), (626, y - 100)): ln((x, yy), (x, yy - 20), 1.8, 0); cv([(x, yy - 20), (x + 8, yy - 15), (x + 9, yy - 8)], 1.7, .1); el((x - 4, yy), 3, 2, 4, 1.3)


def plant(y):
    q = [(604, y - 46), (672, y - 46), (664, y - 2), (612, y - 2)]; L = []
    for a, l in ((-1.15, 56), (-.65, 74), (-.2, 84), (.25, 80), (.7, 66), (1.15, 48)):
        s, c = math.sin(a), math.cos(a); t = (638 + s * l, y - 46 - c * l); m = (638 + s * l * .55, y - 46 - c * l * .6); n = (c * 11, s * 11); g = Polygon(curve([(638, y - 46), (m[0] + n[0], m[1] + n[1]), t, (m[0] - n[0], m[1] - n[1])], 4, True)).buffer(0); patch(g, LEAF, 1.6); ln((638, y - 46), t, 1.2, 0)
    patch(q, RED, 1.9, 3, .4); patch(rect(600, y - 54, 676, y - 44), RED, 1.8, 3)
    v = [(604, y - 50), (586, y - 34), (590, y - 2), (582, y + 26), (590, y + 46)]; cv(v, 1.7)
    for x, yy, s in ((587, y - 26, -1), (589, y - 4, 1), (584, y + 18, -1), (589, y + 40, 1)): g = Polygon(curve([(x, yy), (x + s * 8, yy - 8), (x + s * 18, yy - 2), (x + s * 9, yy + 5)], 3, True)).buffer(0); patch(g, LEAF, 1.5)


if __name__ == '__main__': road(); rider(); shelf('shelfa', 21, pencils); shelf('shelfb', 22, cat); shelf('shelfc', 23, radio); shelf('shelfd', 24, plant)
