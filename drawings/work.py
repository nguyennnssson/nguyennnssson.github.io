"""The four drawings that came with the resume: AES, the document search at FPT, the image study, and Bip the bee."""
import sys
from table import *
PALE, WOODY = '#efe6cf', '#e6c391'


def quad(s, *p, w=1.5, over=1):
    for a, b in zip(p, [*p[1:], p[0]]): s.line(a, b, w=w, over=over)


def aes():
    """a camera goes up on a pole; its cable runs down to a laptop that keeps watch"""
    start(131); FINE[0] = .74; K = 136; s = Scene(Cam(214, GY - 6, K, .24, .1)); pr = {}
    # the pole, with two bands and a bracket
    PZ = .5; s.tube([(0, 0, PZ), (0, 2.72, PZ)], .05, n=22); pole = s.solid
    for y in (2.24, 2.36): s.line(*[(.052 * math.cos(t), y, PZ + .052 * math.sin(t)) for t in np.linspace(0, 6.4, 24)], curved=True, w=1.3)
    s.slab((0, 2.3, PZ + .11), (.04, .045, .14), w=1.3, over=0)
    A = Rx(.24); c = np.array([0, 2.32, PZ + .31]); s.slab(c, (.15, .16, .27), R=A, w=1.7, over=1); pr[s.solid] = '#cfd8e2'; s.slab(c + A @ [0, .095, .03], (.19, .02, .36), R=A, w=1.5, over=0); pr[s.solid] = '#cfd8e2'
    s.lathe([(0, 0), (.055, 0), (.06, .05), (.045, .05), (0, .04)], c + A @ [0, -.01, .135], R=A @ Rx(math.pi / 2), rims=(2, 3), w=1.5); lens = s.solid; pr[lens] = '#55555c'
    ant = c + A @ [-.05, .105, -.1]; s.tube([ant, ant + [0, .17, 0]], .008, n=8)
    # cable, down the pole and across to the laptop
    TX, TZ, TH = .05, 1.5, .62
    s.line(*curve3([c + A @ [-.03, -.07, -.13], (-.05, 2.12, PZ + .05), (-.055, 1.9, PZ + .01), (-.055, 1.0, PZ + .012), (-.055, .42, PZ + .03), (-.05, .16, .74), (-.05, .1, .98), (-.05, .3, 1.13), (-.04, TH + .02, 1.16), (0, TH + .02, 1.3)]), curved=True, w=2.1, over=0)
    # a small table with the laptop, its screen turned to us
    for x in (-.2, .3):
        for z in (TZ - .32, TZ + .32): s.slab((x, TH / 2 - .02, z), (.035, TH - .04, .035), w=1.35, over=1)
    s.slab((TX, TH - .015, TZ), (.62, .03, .82), w=1.7, over=2); pr[s.solid] = WOODY
    a = .22; s.slab((0, TH + .01, TZ), (.3, .02, .44), w=1.5, over=0); pr[s.solid] = '#cfd8e2'; R = Rz(-a); b = np.array([.15, TH + .02, TZ]); s.slab(b + R @ [.006, .16, 0], (.012, .32, .44), R=R, w=1.8, over=1); lid = s.solid
    P = lambda y, z: b + R @ np.array([-.003, y, z]); quad(s, P(.025, -.2), P(.295, -.2), P(.295, .2), P(.025, .2), w=1.2, over=0)
    sh = [(.25, 0), (.235, .05), (.22, .085), (.15, .08), (.095, .045), (.06, 0), (.095, -.045), (.15, -.08), (.22, -.085), (.235, -.05), (.25, 0)]; s.line(*[P(y, z) for y, z in sh], curved=True, w=1.9, over=0); s.line(P(.15, -.035), P(.115, -.008), P(.195, .045), curved=True, w=2.6, over=0)
    for i in range(3): s.line(P(.25 - i * .035, .115), P(.25 - i * .035, .175), w=1.2, over=0); s.line(P(.25 - i * .035, -.175), P(.25 - i * .035, -.115), w=1.2, over=0)
    s.lathe([(0, 0), (.036, 0), (.04, .09), (.032, .09), (0, .03)], (-.13, TH, TZ + .33), rims=(2,)); pr[s.solid] = RED
    # step ladder: he stands on the third tread
    LZ, n = .06, 5; h = 1.3; run = .42; fz = lambda y: LZ - run + (run - .06) * y / h
    for x in (-.24, .24):
        V = [(x - .02, h, fz(h) - .03), (x + .02, h, fz(h) - .03), (x + .02, h, fz(h) + .03), (x - .02, h, fz(h) + .03)]; hullbox(s, np.array(V + [(q[0], 0, q[2] - fz(h) + fz(0)) for q in V]), 1.5); pr[s.solid] = YEL
        V = [(x - .015, h - .05, LZ), (x + .015, h - .05, LZ), (x + .015, h - .05, LZ + .035), (x - .015, h - .05, LZ + .035)]; hullbox(s, np.array(V + [(q[0], 0, q[2] + .34) for q in V]), 1.35)
    for i in range(1, n): y = h * i / n; s.slab((0, y, fz(y) + .01), (.44, .025, .1), w=1.4, over=0); pr[s.solid] = YEL
    s.slab((0, h + .015, LZ - .03), (.54, .035, .2), w=1.6, over=1); pr[s.solid] = YEL
    # him
    st = h * 3 / n + .012; z0 = fz(st) - .02; r, g = outfit(top=dict(sleeve=.4, loose=.85))
    p = Pose((0, st + .895, z0 + .02), pelvis=(.12, 0, 0), chest=(.2, .06, 0), head=(-.3, .0, 0), foot=((-.09, st + .09, z0 - .05), (.09, st + .09, z0 - .05)), knee=((-.1, .3, 1), (.1, .3, 1)), hand=((-.09, 2.1, PZ - .09), (.09, 2.2, PZ - .07)), elbow=((-.7, -1, .1), (.7, -1, .1)), grip=(((.3, .5, .8), (.8, .3, -.4), .55), ((-.3, .5, .8), (-.8, .2, -.4), .5)), shrug=(.2, .2))
    s.person(r, p, hair='short', **g)
    s.render(); sketch(s, {(1, TOP_): '#a9c4e4'}, {(1, LOW_): HATCH}, w=1.65, props=pr)
    # what it sees: two broken lines and a small intruder
    m = s.cam((c + A @ [0, -.01, .2])[None])[0, :2]
    for e in ((620, 250), (606, 396)):
        n = 13
        for i in range(1, n): a_, b_ = i / n, (i + .5) / n; ln((m[0] + (e[0] - m[0]) * a_, m[1] + (e[1] - m[1]) * a_), (m[0] + (e[0] - m[0]) * b_, m[1] + (e[1] - m[1]) * b_), 1.6, 0)
    x, y = 566, 312; g = affinity.scale(Point(x, y).buffer(1), 13, 17); 
    for i, dy in enumerate((-9, 1, 10)):
        for sd in (-1, 1): cv([(x + sd * 11, y + dy), (x + sd * 21, y + dy - 5 + i * 3), (x + sd * 27, y + dy + (i - 1) * 8 + 2)], 1.7, .2)
    white(g); wash(g, RED, (0, 0), 1); rim(g, 1.8, .3, .1); el((x, y - 19), 7, 5.5, 1.7, 1.1); ln((x, y - 14), (x, y + 16), 1.4, 0); cv([(x - 3, y - 24), (x - 8, y - 31), (x - 13, y - 32)], 1.4, .2); cv([(x + 3, y - 24), (x + 8, y - 31), (x + 13, y - 32)], 1.4, .2)
    q = rect(x - 38, y - 42, x + 38, y + 32)
    for (ax, ay), (dx, dy) in zip(q, ((1, 1), (-1, 1), (-1, -1), (1, -1))): pl([(ax + dx * 15, ay), (ax, ay), (ax, ay + dy * 15)], 2.4, 0, False)

    def back():
        FINE[0] = .74; ln((24, GY - 26), (330, GY - 27), 1.7, 14); ln((320, GY - 27), (616, GY - 28), 1.7, 14); ln((60, GY + 12), (230, GY + 11), 1.5, 18); ln((380, GY + 13), (560, GY + 12), 1.5, 18); zig([(110, GY - 1), (300, GY - 3), (330, GY + 5), (140, GY + 7)], 4, 2, 1.3, 9)
    put_behind(back); finish('aes', 640, 420, 'art', 168)


def search():
    """one wall of drawers, and the single page that answers the question"""
    start(141); FINE[0] = .74; K = 178; s = Scene(Cam(214, GY - 14, K, .13, .13)); pr = {}; W, H, n, m = .46, .345, 5, 5; z0 = -.98; X = .42
    s.slab((X + .22, H * m / 2 + .05, z0 + W * n / 2), (.44, H * m + .1, W * n + .06), w=1.8, over=3)
    s.slab((X + .2, H * m + .115, z0 + W * n / 2), (.52, .035, W * n + .14), w=1.7, over=2)
    tint = {(0, 3): GRN, (2, 0): YEL, (4, 4): BLU, (1, 1): RED, (4, 0): RED, (3, 4): YEL, (0, 2): BLU, (4, 2): GRN}
    OP = (3, 2)
    for i in range(n):
        for j in range(m):
            z, y = z0 + W * (i + .5), .05 + H * (j + .5); q = lambda dy, dz: (X - .001, y + dy, z + dz)
            if (i, j) == OP: continue
            quad(s, q(-H * .43, -W * .45), q(H * .43, -W * .45), q(H * .43, W * .45), q(-H * .43, W * .45), w=1.25, over=1)
            quad(s, q(.03, -.075), q(.085, -.075), q(.085, .075), q(.03, .075), w=1.1, over=0); s.line(*[q(-.055 - .022 * math.sin(t), .05 * math.cos(t)) for t in np.linspace(0, math.pi, 9)], curved=True, w=1.7, over=0)
            if (i, j) in tint: s.slab((X - .004, y + .057, z), (.004, .05, .145), lines=False); pr[s.solid] = tint[i, j]
    # one is locked
    z, y = z0 + W * 4.5, .05 + H * 3.5; s.slab((X - .02, y - .075, z), (.03, .075, .09), w=1.6, over=0); pr[s.solid] = YEL; s.line(*[(X - .02, y - .038 + .05 * math.sin(t), z + .03 * math.cos(t)) for t in np.linspace(0, math.pi, 10)], curved=True, w=1.9, over=0)
    # the open drawer, full of paper
    i, j = OP; z, y = z0 + W * (i + .5), .05 + H * (j + .5); D = .5; h = H * .84; wd = W * .88
    s.slab((X, y, z), (.006, H * .86, W * .9), w=1.2, over=0); hole = s.solid
    for sd in (-1, 1): s.slab((X - D / 2, y - .03, z + sd * wd / 2), (D, h * .76, .012), w=1.35, over=0)
    s.slab((X - D / 2, y - h / 2 + .01, z), (D, .012, wd), w=1.2, over=0)
    for t in range(9): s.slab((X - .05 - t * .048, y - .015 + .016 * math.sin(t * 2.1), z + .006 * math.sin(t * 3)), (.006, h * .8, wd * .86), R=Rz(.09), w=1.05, over=0)
    s.slab((X - D, y, z), (.024, h, W * .92), w=1.7, over=1); pr[s.solid] = WOODY; q = lambda dy, dz: (X - D - .013, y + dy, z + dz); quad(s, q(.03, -.075), q(.085, -.075), q(.085, .075), q(.03, .075), w=1.1, over=0); s.line(*[q(-.045 - .024 * math.sin(t), .055 * math.cos(t)) for t in np.linspace(0, math.pi, 9)], curved=True, w=1.8, over=0)
    # she holds up the page she was looking for
    px, pz, yw = X - .36, z - .60, -.12; r, g = outfit('female_young', 1.66, top=dict(sleeve=.75, loose=.85))
    p = Pose((0, .9, 0), pelvis=(.02, 0, 0), chest=(.1, -.06, 0), head=(.16, -.16, 0), foot=((-.09, .09, .03), (.1, .09, -.12)), toes=((0, -.15), (0, .3)), hand=((-.12, 1.2, .37), (.2, y + h / 2 + .06, .36)), elbow=((-.8, -1, -.3), (.8, -1, -.4)), grip=(((.25, .55, .8), (.9, .1, -.3), .5), ((.05, -.35, 1), (0, -1, -.2), .35)))
    a = s.person(r, p, at=(px, 0, pz), yaw=yw, hair='tail', **g); hd = (a['P'][ID['finger2-2.R']] + a['P'][ID['finger1-2.R']]) / 2; R = Ry(.35) @ Rz(-.16); c = hd + R @ np.array([.0, .115, .075]); s.slab(c, (.004, .30, .215), R=R, w=1.6, over=0); page = s.solid; pr[page] = '#f7d57a'
    for k in range(5): e = .07 if k != 3 else .0; s.line(c + R @ np.array([-.0035, .105 - k * .038, -.08]), c + R @ np.array([-.0035, .105 - k * .038, e]), w=1.2, over=0)
    s.render(); sketch(s, {(1, TOP_): RED}, {(1, LOW_): HATCH}, w=1.65, props=pr)

    def back():
        FINE[0] = .74; ln((8, GY - 62), (640, GY - 64), 1.7, 6); ln((70, GY + 10), (250, GY + 9), 1.5, 18); ln((400, GY + 11), (580, GY + 10), 1.5, 18)
    put_behind(back); finish('search', 640, 420, 'art', 168)


def faces():
    """left: people as they are. right: what the model makes of them"""
    start(151); FINE[0] = .74; T = {}
    kinds = [('male_old', 'old', '#b9c3d6'), ('female_young', 'long', RED), ('male_young_strong', 'crop', GRN), ('female_old', 'bun', YEL), ('male_young_thin', 'short', '#a9c4e4'), ('female_old_strong', 'long', ORA)]
    stand = Pose((0, .93, 0), hand=((-.25, .85, .08), (.25, .85, .08)))
    def bust(kind, hair, tone, x, y, turn=0):
        """somebody in a frame, head and shoulders"""
        a, b = S[:], C[:]; S.clear(); C.clear(); r, g = outfit(kind, 1.7, top=dict(sleeve=.45, loose=.8)); k = 172; hy = r.V[:13380, 1].max() - .13; w, h = 62, 74; f = box(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
        one(x, y - 6 + hy * k, k, stand, (r, dict(top=g['top'])), turn=math.pi / 2 + turn, hair=hair, tone=tone, legs=None, w=1.45)
        s_ = [(q, wd) for l, wd in S for q in getattr(l.intersection(f.buffer(-2)), 'geoms', [l.intersection(f.buffer(-2))]) if q.geom_type == 'LineString' and q.length > 1]; c_ = [(c, [q for m in L for q in parts(m.intersection(f.buffer(-2)))]) for c, L in C]
        S[:] = a; C[:] = b; o = f.buffer(6, join_style=2); white(o); pl(list(o.exterior.coords)[:4], 1.9, 3); pl(rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2), 1.2, 0); S.extend(s_); C.extend([c for c in c_ if c[1]])
    for i, (k, h, t) in enumerate(kinds): bust(k, h, t, 218 + (i % 2) * 92, 222 + (i // 2) * 103, (-.25, .2, .3, -.2, .15, -.3)[i])
    for i in range(6): bust('male_old', 'old', '#8fa0b8', 474 + (i % 2) * 92, 222 + (i // 2) * 103)
    cv([(366, 332), (388, 322), (416, 326)], 2, .3); pl([(405, 316), (418, 326), (406, 337)], 2, 0, False)
    a, b = S[:], C[:]; S.clear(); C.clear()
    # he compares: the hand on a frame, a notebook under the other arm
    p = Pose((0, .92, 0), pelvis=(0, 0, .03), chest=(.0, .05, 0), head=(-.02, -.12, 0), foot=((-.09, .09, -.06), (.1, .09, .1)), toes=((0, -.2), (0, .1)), hand=((-.02, 1.0, .27), (.12, 1.33, .37)), elbow=((-.9, -.8, -.2), (.6, -1, 0)), grip=(((.75, .2, .5), (.3, .1, -1), .5), ((-.1, .3, 1), (-1, -.3, -.1), .25)), fingers=(None, (.05, 1.2, 1.3, 1.35)))
    def book(s, a): c = a['P'][ID['finger3-1.R']]; R = a['R'] @ Rx(-.5); s.slab(c + R @ np.array([.02, .045, .05]), (.018, .22, .16), R=R, w=1.5, over=0); return {s.solid: YEL}
    one(98, GY - 4, 196, p, outfit(top=dict(sleeve=.4, loose=.85)), turn=.18, pitch=.05, tone='#e9e4d6', more=book, w=1.65); front((a, b)) if 0 else None
    c, d = S[:], C[:]; S[:] = a; C[:] = b; front((c, d))

    def back():
        FINE[0] = .74; ln((20, GY - 24), (300, GY - 25), 1.7, 14); ln((290, GY - 25), (620, GY - 26), 1.7, 14); zig([(56, GY - 2), (170, GY - 3), (190, GY + 5), (74, GY + 7)], 4, 2, 1.3, 8); ln((230, GY + 11), (420, GY + 10), 1.5, 18)
    put_behind(back); finish('faces', 640, 420, 'art', 166)


def bee():
    """inside the game: a child in a bubble where everything looks alike, and the bee that comes to show what is outside"""
    start(161); FINE[0] = .74; K = 150; s = Scene(Cam(214, GY - 120, K, .5, .36)); pr = {}; U_ = .5; GRASS = '#8fbb63'; SOIL = '#c69663'
    def block(x, z, y=0, top=GRASS, side=SOIL, w=1.4):
        s.slab((x * U_, y * U_ - U_ / 2 - .05, z * U_), (U_, U_ - .1, U_), w=w, over=0); side and pr.__setitem__(s.solid, side); s.slab((x * U_, y * U_ - .05, z * U_), (U_, .1, U_), w=w, over=0); top and pr.__setitem__(s.solid, top)
    for x in range(1, -2, -1):
        for z in range(-1, 5):
            if (x, z) in ((-1, 4), (1, -1)): continue
            block(x, z)
    block(0, 0, 1); block(1, 4, 1); block(1, 3, 1)
    def flower(x, z, c, y=0, h=.2):
        p = np.array([x * U_, y * U_, z * U_]); s.slab(p + [0, h / 2, 0], (.03, h, .03), w=1.1, over=0); pr[s.solid] = LEAF; s.slab(p + [0, h + .05, 0], (.12, .1, .12), w=1.4, over=0); pr[s.solid] = c
    for x, z in ((-1.1, -.8), (-1.15, .15), (-1.05, 1.05), (.95, .1)): flower(x, z, RED)
    for x, z, c in ((-1, 2.2, BLU), (-.9, 3.1, YEL), (0.1, 3.9, '#b48ac9'), (.2, 2.9, ORA)): flower(x, z, c)
    flower(1, 3.1, BLU, 1); flower(1, 4.1, YEL, 1)
    # the child sits on a block, feet on the grass
    r, g = outfit('female_young_thin', 1.18, top=dict(sleeve=.45, loose=1.3), low=dict(leg=.96, loose=1.2)); st = U_
    r_ = r; p = Pose((0, .5 + .062, .06), pelvis=(-.02, 0, 0), chest=(.02, 0, 0), head=(-.08, -.42, 0), foot=((-.09, .065, .37), (.09, .065, .43)), hand=((-.1, .62, .33), (.2, 1.02, .36)), elbow=((-.7, -1, -.2), (.7, -1, 0)), grip=(((.2, -.1, 1), (0, -1, 0), .3), ((0, .75, .6), (-.2, -.5, .8), .15)))
    a = s.person(r, p, at=(0, 0, .12), hair='tail', seat=(st, .16), face={**face.MOOD['wonder'], 'mouth': 'grin', 'gaze': (.7, .2)}, **g)
    # the bee, made of blocks
    B0 = np.array([-.05, 1.05, 1.78]); R = Ry(.95) @ Rx(-.05); L = .74; sg = L / 5; q = lambda v: B0 + R @ np.array(v, float)
    for i in range(5): s.slab(q([0, 0, -L / 2 + sg * (i + .5)]), (.44, .42, sg), R=R, w=1.6, over=0); pr[s.solid] = YEL if i % 2 == 0 else '#4a4a52'
    f = -L / 2 - .002
    for sd in (-1, 1): s.slab(q([sd * .13, .02, f]), (.09, .13, .006), R=R, w=1.5, over=0); pr[s.solid] = '#4a4a52'; s.slab(q([sd * .12, .2, f - .06]), (.02, .02, .14), R=R, w=1.3, over=0); s.slab(q([sd * .12, .24, f - .12]), (.05, .05, .05), R=R, w=1.3, over=0)
    for z in (-.18, .0, .18): s.slab(q([-.13, -.245, z]), (.03, .07, .03), R=R, w=1.2, over=0)
    s.slab(q([0, 0, L / 2 + .04]), (.04, .05, .08), R=R, w=1.3, over=0)
    for sd in (-1, 1): s.slab(q([sd * .27, .255, .04]), (.42, .025, .3), R=R @ Rz(sd * .1), w=1.6, over=0); pr[s.solid] = '#d5e3f2'
    s.render(); sketch(s, {(1, TOP_): RED}, {(1, LOW_): HATCH}, w=1.6, props=pr)
    # the bubble round the child, about to be touched
    o = s.cam(np.array([[0, .72, .26]]))[0, :2]; rad = 118; el(o, rad, rad, 1.9, .985, 0, -.02); 
    for t0, t1, d in ((3.5, 4.25, 13), (4.4, 4.55, 13), (.7, 1.05, 12)): cv([(o[0] + math.cos(t) * (rad - d), o[1] + math.sin(t) * (rad - d)) for t in np.linspace(t0, t1, 7)], 1.7, .2)
    finish('bee', 640, 420, 'art', 170)


if __name__ == '__main__':
    for n in sys.argv[1:] or ('aes', 'search', 'faces', 'bee'): globals()[n]()
