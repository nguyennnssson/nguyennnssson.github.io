"""Calmer versions with nobody in them: the watched house, the drawers, the workshop and the picture machine."""
import sys
from work import *


def watch():
    """a camera on a pole looks at the door of a house; the laptop beside it keeps watch"""
    start(231); FINE[0] = .74; K = 140; s = Scene(Cam(214, GY - 4, K, .24, .1)); pr = {}; PZ = -.05
    s.tube([(0, 0, PZ), (0, 2.66, PZ)], .05, n=22)
    for y in (2.2, 2.32): s.line(*[(.052 * math.cos(t), y, PZ + .052 * math.sin(t)) for t in np.linspace(0, 6.4, 24)], curved=True, w=1.3)
    s.slab((0, 2.26, PZ + .11), (.04, .045, .14), w=1.3, over=0)
    A = Rx(.3); c = np.array([0, 2.28, PZ + .33]); s.slab(c, (.16, .17, .3), R=A, w=1.7, over=1); pr[s.solid] = '#cfd8e2'; s.slab(c + A @ [0, .1, .03], (.2, .02, .4), R=A, w=1.5, over=0); pr[s.solid] = '#cfd8e2'
    s.lathe([(0, 0), (.058, 0), (.064, .05), (.048, .05), (0, .04)], c + A @ [0, -.01, .15], R=A @ Rx(math.pi / 2), rims=(2, 3), w=1.5); pr[s.solid] = '#55555c'
    ant = c + A @ [-.05, .11, -.1]; s.tube([ant, ant + [0, .17, 0]], .008, n=8)
    TX, TZ, TH = .05, -.95, .62; X = -.055
    s.line(*curve3([c + A @ [-.03, -.08, -.14], (-.05, 2.08, PZ + .05), (X, 1.88, PZ + .01), (X, 1.0, PZ), (X, .42, PZ - .02), (-.05, .14, PZ - .17), (-.05, .1, PZ - .32), (-.05, .32, PZ - .45), (-.04, TH + .02, TZ + .37), (0, TH + .02, TZ + .24)]), curved=True, w=2.1, over=0)
    for x in (-.2, .3):
        for z in (TZ - .34, TZ + .34): s.slab((x, TH / 2 - .02, z), (.035, TH - .04, .035), w=1.35, over=1)
    s.slab((TX, TH - .015, TZ), (.62, .03, .86), w=1.7, over=2); pr[s.solid] = WOODY
    s.slab((0, TH + .01, TZ), (.3, .02, .46), w=1.5, over=0); pr[s.solid] = '#cfd8e2'; R = Rz(-.22); b = np.array([.15, TH + .02, TZ]); s.slab(b + R @ [.006, .17, 0], (.012, .34, .46), R=R, w=1.8, over=1)
    P = lambda y, z: b + R @ np.array([-.003, y, z]); quad(s, P(.025, -.21), P(.315, -.21), P(.315, .21), P(.025, .21), w=1.2, over=0)
    sh = [(.27, 0), (.255, .05), (.24, .085), (.17, .08), (.115, .045), (.08, 0), (.115, -.045), (.17, -.08), (.24, -.085), (.255, -.05), (.27, 0)]; s.line(*[P(y, z) for y, z in sh], curved=True, w=1.9, over=0); s.line(P(.17, -.035), P(.135, -.008), P(.215, .045), curved=True, w=2.6, over=0)
    s.render(); sketch(s, w=1.65, props=pr); m = s.cam((c + A @ [0, -.01, .22])[None])[0, :2]

    def house():
        """a narrow Hanoi house: door and window below, shutters above, a tiled roof"""
        FINE[0] = .66; x0, x1, b, y1, y2 = 398, 566, GY - 24, 372, 268
        f = rect(x0, y2, x1, b); white(f); wash([(x0 + 6, y2 + 4), (x1 - 8, y2 + 2), (x1 - 4, 330), (x1 - 30, y1 - 4), (x0 + 60, y1 - 6), (x0 + 4, 350)], YEL, (0, 0), 6, .2); wash([(x0 + 4, y1 + 26), (x0 + 30, y1 + 22), (x0 + 26, b - 40), (x0 + 5, b - 20)], YEL, (0, 0), 4, .2)
        pl([f[3], f[0]], 2, 6, False); pl([f[1], f[2]], 2, 6, False); ln((x0 - 8, y1), (x1 + 8, y1 - 1), 1.7, 4)
        r_ = [(x0 - 14, y2), (x0 + 16, y2 - 44), (x1 - 16, y2 - 45), (x1 + 14, y2)]; white(r_); pl(r_, 2, 5)
        for i in range(1, 15): t = i / 15; ln((r_[0][0] + 156 / 156 * (x1 - x0 + 28) * t, y2 - 2), (r_[1][0] + (x1 - x0 - 32) * t, y2 - 42), 1.2, 0)
        for wx in (x0 + 22, x0 + 98):                                           # upstairs
            q = rect(wx + 13, y2 + 24, wx + 37, y2 + 80); white(q); pl(q, 1.6, 1); dark(q, .7)
            for sx in (wx, wx + 37): q = rect(sx, y2 + 22, sx + 13, y2 + 82); white(q); wash(q, GRN, (0, 0), 1); pl(q, 1.6, 2); [ln((sx + 2, y2 + 28 + j * 7), (sx + 11, y2 + 28 + j * 7), 1.1, 0) for j in range(8)]
        aw = [(x0 - 10, y1 + 24), (x0 + 2, y1 + 2), (x1 - 2, y1 + 1), (x1 + 10, y1 + 23)]; white(aw); pl(aw, 1.9, 4)
        for i in range(12):
            a, c_ = i / 12, (i + 1) / 12; q = [(aw[1][0] + (aw[2][0] - aw[1][0]) * t, y1 + 2) for t in (a, c_)] + [(aw[0][0] + (aw[3][0] - aw[0][0]) * t, y1 + 23) for t in (c_, a)]; ln(q[1], q[2], 1.2, 0)
            if i % 2 == 0: wash(q, RED, (0, 0), .8)
        d = rect(x0 + 34, y1 + 42, x0 + 84, b); white(d); wash([(d[0][0] + 3, d[0][1] + 4), (d[1][0] - 4, d[1][1] + 3), (d[2][0] - 5, b - 8), (d[3][0] + 4, b - 16)], GRN, (0, 0), 3, .2); pl(d, 1.9, 3); ln((x0 + 59, y1 + 42), (x0 + 59, b), 1.4, 0)
        for x in (x0 + 39, x0 + 64): pl(rect(x, y1 + 50, x + 15, y1 + 84), 1.2, 0); pl(rect(x, y1 + 92, x + 15, b - 8), 1.2, 0)
        w_ = rect(x0 + 106, y1 + 46, x0 + 150, y1 + 92); white(w_); pl(w_, 1.7, 2); ln((x0 + 128, y1 + 46), (x0 + 128, y1 + 92), 1.3, 0); ln((x0 + 106, y1 + 69), (x0 + 150, y1 + 69), 1.3, 0)
        # a bicycle's worth of life: one pot plant
        q = [(x0 + 116, b - 22), (x0 + 142, b - 22), (x0 + 138, b), (x0 + 120, b)]; white(q); wash(q, ORA, (0, 0), 1); pl(q, 1.6, 1)
        for a in (-.8, -.4, 0, .4, .8): X_, Y_ = x0 + 129, b - 22; t = (X_ + math.sin(a) * 26, Y_ - math.cos(a) * 28); n = (math.cos(a) * 5, math.sin(a) * 5); g = Polygon(curve([(X_, Y_), ((X_ + t[0]) / 2 + n[0], (Y_ + t[1]) / 2 + n[1]), t, ((X_ + t[0]) / 2 - n[0], (Y_ + t[1]) / 2 - n[1])], 4, True)).buffer(0); white(g); wash(g, LEAF, (0, 0), 1); rim(g, 1.4, .2)
        FINE[0] = .74; ln((20, GY - 24), (x0 - 2, GY - 24), 1.7, 6); ln((x1 + 2, GY - 24), (622, GY - 25), 1.7, 6); ln((60, GY + 12), (230, GY + 11), 1.5, 18); ln((370, GY + 13), (560, GY + 12), 1.5, 18)
    put_behind(house)
    # what it sees, and the small visitor at the door
    for e in ((392, 356), (392, GY - 30)):
        n = 11
        for i in range(1, n): a_, b_ = i / n, (i + .5) / n; ln((m[0] + (e[0] - m[0]) * a_, m[1] + (e[1] - m[1]) * a_), (m[0] + (e[0] - m[0]) * b_, m[1] + (e[1] - m[1]) * b_), 1.6, 0)
    x, y = 457, 468; g = affinity.scale(Point(x, y).buffer(1), 8.5, 11)
    for i, dy in enumerate((-6, 1, 7)):
        for sd in (-1, 1): cv([(x + sd * 7, y + dy), (x + sd * 13, y + dy - 3 + i * 2), (x + sd * 17, y + dy + (i - 1) * 5 + 1)], 1.6, .1)
    white(g); wash(g, RED, (0, 0), .5); rim(g, 1.7, .2, .1); el((x, y - 13), 4.6, 3.8, 1.6, 1.1); ln((x, y - 9), (x, y + 10), 1.3, 0)
    q = rect(x - 25, y - 28, x + 25, y + 22)
    for (ax, ay), (dx, dy) in zip(q, ((1, 1), (-1, 1), (-1, -1), (1, -1))): pl([(ax + dx * 11, ay), (ax, ay), (ax, ay + dy * 11)], 2.6, 0, False)
    finish('watch', 640, 420, 'art', 170)


def drawers():
    """the wall of drawers on its own: one is open and one page stands up out of it"""
    start(241); FINE[0] = .74; K = 178; s = Scene(Cam(214, GY - 14, K, .13, .13)); pr = {}; W, H, n, m = .46, .345, 5, 5; z0 = -.98; X = .42
    s.slab((X + .22, H * m / 2 + .05, z0 + W * n / 2), (.44, H * m + .1, W * n + .06), w=1.8, over=3); s.slab((X + .2, H * m + .115, z0 + W * n / 2), (.52, .035, W * n + .14), w=1.7, over=2)
    tint = {(2, 0): YEL, (4, 4): BLU, (1, 1): RED, (3, 4): YEL, (4, 2): GRN}; OP = (3, 2)
    for i in range(n):
        for j in range(m):
            z, y = z0 + W * (i + .5), .05 + H * (j + .5); q = lambda dy, dz: (X - .001, y + dy, z + dz)
            if (i, j) == OP: continue
            quad(s, q(-H * .43, -W * .45), q(H * .43, -W * .45), q(H * .43, W * .45), q(-H * .43, W * .45), w=1.25, over=1)
            quad(s, q(.03, -.075), q(.085, -.075), q(.085, .075), q(.03, .075), w=1.1, over=0); s.line(*[q(-.055 - .022 * math.sin(t), .05 * math.cos(t)) for t in np.linspace(0, math.pi, 9)], curved=True, w=1.7, over=0)
            if (i, j) in tint: s.slab((X - .004, y + .057, z), (.004, .05, .145), lines=False); pr[s.solid] = tint[i, j]
    z, y = z0 + W * 4.5, .05 + H * 3.5; s.slab((X - .02, y - .075, z), (.03, .075, .09), w=1.6, over=0); pr[s.solid] = YEL; s.line(*[(X - .02, y - .038 + .05 * math.sin(t), z + .03 * math.cos(t)) for t in np.linspace(0, math.pi, 10)], curved=True, w=1.9, over=0)
    i, j = OP; z, y = z0 + W * (i + .5), .05 + H * (j + .5); D = .5; h = H * .84; wd = W * .88
    s.slab((X, y, z), (.006, H * .86, W * .9), w=1.2, over=0)
    for sd in (-1, 1): s.slab((X - D / 2, y - .03, z + sd * wd / 2), (D, h * .76, .012), w=1.35, over=0)
    s.slab((X - D / 2, y - h / 2 + .01, z), (D, .012, wd), w=1.2, over=0)
    for t in range(9): s.slab((X - .05 - t * .048, y - .015 + .016 * math.sin(t * 2.1), z + .006 * math.sin(t * 3)), (.006, h * .8, wd * .86), R=Rz(.09), w=1.05, over=0)
    R = Rx(-.07) @ Rz(.05); c = np.array([X - .3, y + .235, z - .005]); s.slab(c, (.004, .36, .27), R=R, w=1.7, over=0); pr[s.solid] = '#f7d57a'
    for k in range(4): s.line(c + R @ np.array([-.0035, .125 - k * .05, -.095]), c + R @ np.array([-.0035, .125 - k * .05, .095 if k != 3 else .0]), w=1.3, over=0)
    s.slab((X - D, y, z), (.024, h, W * .92), w=1.7, over=1); pr[s.solid] = WOODY; q = lambda dy, dz: (X - D - .013, y + dy, z + dz); quad(s, q(.03, -.075), q(.085, -.075), q(.085, .075), q(.03, .075), w=1.1, over=0); s.line(*[q(-.045 - .024 * math.sin(t), .055 * math.cos(t)) for t in np.linspace(0, math.pi, 9)], curved=True, w=1.8, over=0)
    # a ladder leaning on the drawers
    LZ = z0 + W * .95; T, F = np.array([X - .03, 1.72, 0]), np.array([X - .52, 0, 0])
    for sd in (-1, 1): e = np.array([0, 0, LZ + sd * .19]); V = [T + e + [i_ * .016, 0, k_ * .018] for i_, k_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; hullbox(s, np.array(V + [v - T + F for v in V]), 1.5); pr[s.solid] = WOODY
    for k in range(1, 6): p = F + (T - F) * k / 6; s.slab(p + [0, 0, LZ], (.05, .022, .35), w=1.35, over=0); pr[s.solid] = WOODY
    # on top: books and a plant
    TY = H * m + .1325
    for k, (l, c_) in enumerate(((.34, BLU), (.3, RED), (.26, GRN))): s.slab((X + .15, TY + .02 + k * .042, z0 + W * 4.1), (.22, .04, l), R=Ry((.05, -.08, .1)[k]), w=1.4, over=0); pr[s.solid] = c_
    s.render(); sketch(s, w=1.65, props=pr)
    def back(): FINE[0] = .74; ln((8, GY - 62), (640, GY - 64), 1.7, 6); ln((70, GY + 10), (250, GY + 9), 1.5, 18); ln((400, GY + 11), (580, GY + 10), 1.5, 18)
    put_behind(back); finish('drawers', 640, 420, 'art', 168)


def bench():
    """the club's workshop: a wheelchair half finished beside the bench"""
    start(251); FINE[0] = .74; K = 190; s = Scene(Cam(180, GY - 10, K, .42, .16)); pr = {}
    # bench at the back
    BX, BZ, BH = .75, -.05, .86
    for x in (-.24, .24):
        for z in (-.72, .72): s.slab((BX + x, BH / 2 - .03, BZ + z), (.07, BH - .06, .07), w=1.45, over=1)
    s.slab((BX, .22, BZ), (.5, .03, 1.44), w=1.4, over=0); s.slab((BX, BH - .025, BZ), (.66, .05, 1.72), w=1.8, over=3); pr[s.solid] = WOODY
    s.slab((BX, .34, BZ - .4), (.34, .2, .4), w=1.5, over=0); pr[s.solid] = BLU
    s.slab((BX - .05, BH + .09, BZ - .5), (.22, .18, .42), w=1.6, over=0); pr[s.solid] = RED; s.line(*[(BX - .05, BH + .18 + .07 * math.sin(t), BZ - .5 + .1 * math.cos(t)) for t in np.linspace(0, math.pi, 10)], curved=True, w=2, over=0)
    s.lathe([(0, 0), (.045, 0), (.05, .12), (.044, .12), (0, .1)], (BX, BH, BZ + .02), rims=(2,)); pr[s.solid] = GRN
    for a, b in ((-.02, .01), (.012, -.02), (.02, .02)): s.line((BX + a, BH + .1, BZ + .02 + b), (BX + a * 2, BH + .27, BZ + .02 + b * 2.4), w=2.2, over=0)
    # the chair: two big wheels, two small ones, seat, back, armrests, footplates; it faces right
    C_ = np.array([-.2, 0, 1.36]); RR = .3; at = lambda x, y, z: C_ + [x, y, z]
    def wheel(c, r, th, sp, w):
        a = np.linspace(0, 2 * math.pi, 49); ring = np.array([c + [0, r * math.sin(t), r * math.cos(t)] for t in a]); s.tube(ring, th, n=8, outline=False)
        for q in (r + th, r - th): s.line(*[c + [-th * .4, q * math.sin(t), q * math.cos(t)] for t in a], curved=True, w=w, over=0)
        s.lathe([(0, -.02), (.03, -.02), (.03, .02), (0, .02)], c, R=Rz(math.pi / 2), rims=(1,), w=1.3)
        for i in range(sp): t = i * 2 * math.pi / sp + .2; s.line(c + [0, .03 * math.sin(t), .03 * math.cos(t)], c + [0, (r - th) * math.sin(t), (r - th) * math.cos(t)], w=1.05, over=0)
    for x in (.27, -.27): wheel(at(x, RR, 0), RR - .015, .015, 14, 1.7); wheel(at(x * .82, .085, .36), .07, .015, 0, 1.4)
    for x in (.21, -.21):
        s.tube([at(x, .49, -.2), at(x, .49, .27), at(x, .17, .5)], .013, n=8); s.tube([at(x, .49, -.17), at(x, .95, -.24), at(x, .97, -.33)], .013, n=8); s.tube([at(x, .3, -.17), at(x, .49, -.17)], .013, n=8); s.tube([at(x, .3, -.17), at(x, .28, .36)], .012, n=8); s.tube([at(x * .85, .1, .36), at(x, .3, .33)], .012, n=8)
        s.tube([at(x, .49, .16), at(x, .69, .16), at(x, .7, -.19)], .012, n=8); s.slab(at(x, .715, 0), (.05, .03, .27), w=1.4, over=0); pr[s.solid] = '#55555c'
        s.slab(at(x * .55, .16, .58), (.16, .014, .15), R=Rx(-.25), w=1.4, over=0); pr[s.solid] = '#cfd8e2'
    s.slab(at(0, .515, .03), (.4, .05, .42), w=1.6, over=0); pr[s.solid] = YEL; s.slab(at(0, .755, -.215), (.4, .36, .035), R=Rx(-.14), w=1.6, over=0); pr[s.solid] = YEL
    s.render(); sketch(s, w=1.6, props=pr)

    def wall():
        FINE[0] = .66; ln((16, GY - 62), (628, GY - 64), 1.8, 8)
        q = rect(66, 214, 330, 352); wash([(74, 222), (322, 218), (324, 330), (250, 346), (76, 344)], CREAM, (0, 0), 6, .25); pl(q, 2, 6, True, .3)
        # tools on hooks
        def hang(g, c=None): white(g); c and wash(g, c, (0, 0), .8); rim(g, 1.7, .2)
        x = 96; hang(box(x - 3, 262, x + 3, 326), ORA); hang(box(x - 15, 244, x + 13, 262), '#cfd8e2')                                   # hammer
        g = Point(142, 252).buffer(12).difference(box(136, 236, 148, 252)).union(box(138, 258, 146, 326)); hang(g, '#cfd8e2')              # spanner
        hang(box(178, 240, 190, 282).buffer(2), RED); ln((184, 284), (184, 328), 2.6, 0)                                                 # screwdriver
        hang(Polygon([(214, 244), (300, 262), (300, 272), (214, 284)]), '#cfd8e2'); hang(Polygon([(212, 240), (236, 240), (232, 290), (208, 290)]).difference(box(217, 254, 226, 276)), ORA)   # saw
        for i in range(12): ln((238 + i * 5, 281 - i * .75), (240 + i * 5, 285 - i * .75), 1.2, 0)
        # the sign
        w = letters('CIGNS', None, 34); x0 = 478 - w / 2; g = rect(x0 - 26, 214, x0 + w + 26, 278); white(g); wash(g, INKBLUE, (0, 0), 3, .2); pl(g, 2.1, 5, True, .4); g2 = rect(x0 - 12, 226, x0 + w + 12, 267); white(g2); letters('CIGNS', (x0, 263), 34, 4.2, -.01)
        for x in (x0 - 6, x0 + w + 6): ln((x, 214), (x, 194), 1.5, 2)
        FINE[0] = .74; ln((40, GY + 12), (220, GY + 11), 1.5, 18); ln((420, GY + 14), (590, GY + 13), 1.5, 18)
    put_behind(wall); finish('bench', 640, 420, 'art', 170)


def machine():
    """different portraits go in on the belt; the same one comes out three times"""
    start(261); FINE[0] = .74; K = 150; s = Scene(Cam(320, GY - 16, K, 0, .16)); pr = {}; BY = .72
    for z in (-1.8, -.95, .95, 1.8):
        for x in (-.2, .2): s.slab((x, BY / 2 - .06, z), (.05, BY - .12, .05), w=1.4, over=1)
    s.slab((0, BY - .06, 0), (.56, .12, 4.02), w=1.8, over=2)
    for z in [q for q in np.linspace(-1.9, 1.9, 19) if abs(q) > .53]: s.line(*[(-.282, BY - .06 + .036 * math.sin(t), z + .036 * math.cos(t)) for t in np.linspace(0, 6.5, 14)], curved=True, w=1.2, over=0)
    s.slab((0, BY + .46, 0), (.7, 1.0, .92), w=1.9, over=2); pr[s.solid] = '#8fb7c9'; f = lambda y, z: (-.352, BY + y, z)
    s.slab((0, BY + .985, 0), (.78, .05, 1.0), w=1.7, over=1); pr[s.solid] = '#8fb7c9'
    quad(s, f(.56, -.34), f(.86, -.34), f(.86, .34), f(.56, .34), w=1.5, over=1)
    for z, a in ((-.18, 2.2), (.18, .8)): s.line(*[f(.71 + .1 * math.sin(t), z + .1 * math.cos(t)) for t in np.linspace(0, 6.5, 26)], curved=True, w=1.6, over=0); s.line(f(.71, z), f(.71 + .08 * math.sin(a), z + .08 * math.cos(a)), w=2, over=0)
    for z, c in ((-.24, RED), (0, YEL), (.24, GRN)): s.lathe([(0, 0), (.05, 0), (.045, .03), (0, .035)], f(.36, z), R=Rz(math.pi / 2), rims=(1,)); pr[s.solid] = c
    for i in range(4): s.line(f(.2 - i * .045, -.28), f(.2 - i * .045, .28), w=1.3, over=0)
    s.lathe([(.05, 0), (.05, .2), (.17, .36), (.15, .36), (.04, .22)], (0, BY + 1.01, -.22), rims=(2, 3)); pr[s.solid] = ORA
    s.tube([(0, BY + 1.0, .26), (0, BY + 1.2, .26), (0, BY + 1.27, .34), (0, BY + 1.27, .44)], .045, n=14); s.lathe([(.045, 0), (.06, 0), (.06, .03), (.045, .03)], (0, BY + 1.27, .44), R=Rx(math.pi / 2), rims=(1, 2))
    s.render(); sketch(s, w=1.65, props=pr); y0 = float(s.cam(np.array([[0, BY, 0]]))[0, 1]); xs = [float(s.cam(np.array([[0, BY, z]]))[0, 0]) for z in (-1.72, -1.2, -.72)]
    stand = Pose((0, .93, 0), hand=((-.25, .85, .08), (.25, .85, .08)))
    def bust(kind, hair, tone, x, turn=0, mood='smile', gaze=(0, 0)):
        R.seed(len(kind) + len(hair) + 3); a, b = S[:], C[:]; S.clear(); C.clear(); r, g = outfit(kind, 1.7, top=dict(sleeve=.45, loose=.8)); k = 178; hy = r.V[:13380, 1].max() - .137; w, h = 54, 68; y = y0 - h / 2 - 6; f = box(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
        one(x, y + 1 + hy * k, k, stand, (r, dict(top=g['top'])), turn=math.pi / 2 + turn, hair=hair, tone=tone, legs=None, w=1.4, face={**face.MOOD[mood], 'gaze': gaze}); i_ = f.buffer(-2)
        s_ = [(q, wd) for l, wd in S for q in getattr(l.intersection(i_), 'geoms', [l.intersection(i_)]) if q.geom_type == 'LineString' and q.length > 1]; c_ = [(c, [q for m in L for q in parts(m.intersection(i_))]) for c, L in C]
        S[:] = a; C[:] = b; o = f.buffer(6, join_style=2); white(o); pl(list(o.exterior.coords)[:4], 1.9, 2); pl(rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2), 1.2, 0); S.extend(s_); C.extend([c for c in c_ if c[1]])
    for x, (k, h, t, md), u, g_ in zip(xs, (('male_young', 'short', GRN, 'smile'), ('female_young', 'long', RED, 'grin'), ('female_old', 'bun', YEL, 'wry')), (-.42, .3, -.3), ((.5, 0), (-.5, 0), (.4, 0))): bust(k, h, t, x, u, md, g_)
    for x in xs: bust('male_old_strong', 'old', '#8fa0b8', 640 - x, -.24, 'smile', (.3, 0))
    def back():
        FINE[0] = .74; ln((14, GY - 34), (626, GY - 35), 1.7, 8); ln((60, GY + 12), (230, GY + 11), 1.5, 18); ln((400, GY + 13), (580, GY + 12), 1.5, 18)
        for i, (r, x, y) in enumerate(((7, 392, 236), (10, 408, 218), (14, 432, 200))): el((x, y), r, r * .8, 1.4, .92)
    put_behind(back); finish('machine', 640, 420, 'art', 170)


if __name__ == '__main__':
    for n in sys.argv[1:] or ('watch', 'drawers', 'bench', 'machine'): globals()[n]()
