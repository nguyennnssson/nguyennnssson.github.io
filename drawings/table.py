"""The table at the end: three friends on low stools, legs behind or under the table, every glass standing on it."""
from scenes import *
from folk import *


def stool3(s, x, z, h=.32, yaw=0, c=None):
    """a plastic stool: a square top, four splayed legs"""
    R = Ry(yaw); at = np.array([x, 0, z]); q = lambda a: R @ np.array(a, float) + at; ids = []
    for a in (-1, 1):
        for b in (-1, 1):
            t, f = np.array([a * .105, h - .03, b * .105]), np.array([a * .145, 0, b * .145]); V = np.array([q(t + [i * .026, 0, j * .026]) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))] + [q(f + [i * .02, 0, j * .02]) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]); hullbox(s, V, 1.35); ids.append(s.solid)
    s.slab(q([0, h - .055, 0]), (.25, .05, .25), R=R, over=0, w=1.3); ids.append(s.solid); s.slab(q([0, h - .015, 0]), (.29, .03, .29), R=R, over=1, w=1.6); ids.append(s.solid); return {i: c for i in ids} if c else {}


def hullbox(s, V, w):
    """a leg: a box whose foot is not under its top. V: four corners at the top, then four at the bottom"""
    F = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]; c = V.mean(0); G = []
    for f in F: a = V[list(f)]; n = np.cross(a[1] - a[0], a[2] - a[0]); G.append(f if n @ (a.mean(0) - c) > 0 else f[::-1])
    s.solid += 1; s.mesh(V, tri(np.array(G)), PROP_, 100 + s.solid); E = set()
    for f in G:
        if np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[0]]) @ s.cam.f < 0: E |= {tuple(sorted((f[i], f[(i + 1) % 4]))) for i in range(4)}
    for a, b in E: s.line(V[a], V[b], w=w, over=1)


def glass3(s, x, y, z, R=None, h=.115):
    """a glass of tra da: two solids, so the tea can have its colour"""
    s.lathe([(0, 0), (.026, 0), (.034, h), (.0, h)], (x, y, z), R=R, rims=(2,), w=1.5); a = s.solid; q = np.eye(3) if R is None else R; s.line(*[np.array([x, y, z]) + q @ [.0325 * math.cos(t), h * .76, .0325 * math.sin(t)] for t in np.linspace(0, 6.4, 20)], curved=True, w=1.1); return a


def table_():
    start(58); FINE[0] = .74; K = 226; GR = GY; s = Scene(Cam(404, GR - 4, K, 0, .17)); pr = {}; TH = .5
    # low blue plastic table
    for z in (-.36, .36):
        for x in (-.21, .21): V = np.array([[x + i * .024, TH - .04, z + j * .024] for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))] + [[x * 1.12 + i * .019, 0, z * 1.08 + j * .019] for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]); hullbox(s, V, 1.5); pr[s.solid] = BLU
    s.slab((0, TH - .055, 0), (.47, .06, .77), over=0, w=1.4); pr[s.solid] = BLU; s.slab((0, TH - .012, 0), (.54, .024, .86), over=2, w=1.9, again=.4); pr[s.solid] = BLU
    # stools, three taken and one free
    pr.update(stool3(s, .06, -.9, yaw=.35, c=RED)); pr.update(stool3(s, .6, .0)); pr.update(stool3(s, -.1, .97, yaw=-.5)); pr.update(stool3(s, -.66, .1, h=.32, yaw=.2, c=RED)); st = .32
    sit = lambda **k: Pose((0, st + .088, 0), **k)
    # left: noodles, the bowl held under the chin, chopsticks on the way up
    r, g = outfit('male_young', 1.7, top=dict(sleeve=.42, loose=.85)); y1 = -.38
    p = sit(pelvis=(-.02, 0, 0), chest=(.28, 0, 0), head=(.38, 0, 0), foot=((-.15, .09, .27), (.14, .09, .36)), hand=((-.17, .90, .455), (.07, .69, .33)), grip=(((.62, .35, .3), (.45, -.55, -.6), .7), ((-.55, .12, .8), (0, 1, .15), .32)), elbow=((-.9, -1, -.2), (.8, -1, -.3)), knee=((-.25, 1, .3), (.35, 1, .3)))
    a = s.person(r, p, at=(.06, 0, -.9), yaw=y1, hair='short', seat=(st, .15), face='eat', **g); m = a['H']([0, a_mouth(r)[0], a_mouth(r)[1]]); wl = a['P'][ID['finger3-1.L']]; bc = wl + [-.0, .02, .0] + Ry(y1) @ [-.045, .0, .015]
    s.lathe([(0, 0), (.03, 0), (.055, .03), (.078, .062), (.072, .062), (.0, .05)], bc, rims=(3,), w=1.6); pr[s.solid] = RED; bowl = s.solid; top = bc + [0, .06, 0]
    f1 = (a['P'][ID['finger2-2.R']] + a['P'][ID['finger1-2.R']]) / 2; tip = m + Ry(y1) @ [-.004, -.034, .03]; v = un(f1 - tip)
    for d in (0, .012): s.line(tip + [0, d * .3, 0], f1 + v * .075 + [0, d * 1.2, 0], w=1.7, over=0)
    for i in range(4): s.line(*curve3([tip + v * .02 + [0, 0, i * .004], mix_(tip, top, .4) + Ry(y1) @ [i * .007 - .01, 0, .008 * (i % 2)], top + Ry(y1) @ [i * .012 - .02, -.004, .01]]), curved=True, w=1.2)
    # behind: she lifts a glass
    r, g = outfit('female_young', 1.6, top=dict(sleeve=.36, loose=.8)); p = sit(pelvis=(0, 0, 0), chest=(.06, .0, 0), head=(.04, .18, .03), foot=((-.13, .09, .33), (.13, .09, .36)), hand=((-.12, .86, .25), (.16, TH + .045, .30)), grip=(((.75, .25, .6), (.5, -.1, -.85), .5), ((-.35, -.12, 1), (0, -1, .1), .3)), elbow=((-.7, -1, -.1), (.8, -1, -.2)))
    c_ = s.person(r, p, at=(.6, 0, .0), yaw=-math.pi / 2 - .3, hair='long', seat=(st, .15), face={**face.MOOD['grin'], 'gaze': (.8, 0)}, **g); h_ = c_['P']; q = (h_[ID['finger2-2.R']] + h_[ID['finger4-2.R']] + h_[ID['finger1-2.R']] * 1.2) / 3.2; ga = glass3(s, q[0], q[1] - .06, q[2]); pr[ga] = '#dba26a'
    # right: the water pipe. Its foot stands on the ground in front of him, his mouth is at the top
    r, g = outfit('male_old', 1.68, top=dict(sleeve=.45, loose=.9)); y3 = math.pi + .62
    p = sit(pelvis=(.02, 0, 0), chest=(.42, 0, 0), head=(.5, 0, 0), foot=((-.17, .09, .33), (.17, .09, .35)), hand=((-.09, .56, .41), (.08, .74, .34)), grip=(((.62, .1, .7), (.72, -.1, -.66), .75), ((-.62, .1, .7), (-.72, -.1, -.66), .75)), elbow=((-.8, -1, 0), (.8, -1, 0)), knee=((-.5, 1, .3), (.5, 1, .3)))
    a = s.person(r, p, at=(-.1, 0, .97), yaw=y3, hair='old', seat=(st, .15), face='pipe', **g); mo = a['H']([0, a_mouth(r)[0], a_mouth(r)[1] + .012]); F_ = Ry(y3) @ np.array([0, 0, 1.]); ft = np.array([mo[0], .0, mo[2]]) + F_ * .2; s.tube([ft, mo], .024, n=20); pr[s.solid] = '#d9ab6a'; pipe = s.solid
    v = un(mo - ft); L = np.linalg.norm(mo - ft); e1 = un(np.cross(v, [0, 1, .2])); e2 = np.cross(v, e1)
    for t in (.16, .42, .68, .93): s.line(*[ft + v * L * t + .0245 * (math.cos(b) * e1 + math.sin(b) * e2) for b in np.linspace(0, 6.4, 24)], curved=True, w=1.4)
    j = ft + v * L * .3; o = un(F_ + [0, .9, 0]); s.tube([j + o * .02, j + o * .075], .0075, n=10); s.lathe([(.006, 0), (.017, .022), (.014, .022), (0, .012)], j + o * .07, rims=(1,)); pr[s.solid] = RED; smoke = j + o * .1
    # on the table
    for x, z in ((-.1, -.12), (.06, .2)): pr[glass3(s, x, TH, z)] = '#dba26a'
    s.lathe([(0, 0), (.05, 0), (.075, .03), (.074, .07), (.05, .098), (.03, .104), (0, .106)], (.08, TH, -.02), w=1.7, rims=(5,)); pot = s.solid; pr[pot] = '#efe6cf'; s.lathe([(0, 0), (.009, 0), (.011, .014), (0, .02)], (.08, TH + .105, -.02)); s.tube(curve3([(.07, TH + .035, .045), (.06, TH + .055, .085), (.055, TH + .09, .1)]), lambda t: .013 - .006 * t); pr[s.solid] = '#efe6cf'; s.line(*curve3([(.08, TH + .085, -.08), (.08, TH + .085, -.125), (.08, TH + .04, -.12), (.08, TH + .03, -.09)]), curved=True, w=2)
    s.lathe([(0, .0), (.05, .0), (.075, .012), (.05, .006), (0, .006)], (-.13, TH, .1), rims=(2,))
    s.render(); 
    sketch(s, {(1, TOP_): '#f2cf7a', (2, TOP_): '#8fb7a0', (3, TOP_): '#b9c3d6'}, {(1, LOW_): HATCH, (3, LOW_): (3.6, 64, .7), (2, LOW_): (6, 70, .35)}, w=1.65, props=pr)
    for i in range(7): x, y = s.cam(np.array([[-.13 + U(-.04, .04), TH + .012, .1 + U(-.045, .045)]]))[0, :2]; el((x, y), 2.4, 1.4, 1.1)
    x, y = s.cam(smoke[None])[0, :2]
    sm = [(x, y - 2), (x - 9, y - 26), (x + 7, y - 52), (x - 10, y - 84), (x + 6, y - 118), (x - 6, y - 146)]

    def umbrella():
        for i in (0, 1): cv([(x_ + i * 7 + (3 if n % 2 else -2) * i, y_ + 5 * i) for n, (x_, y_) in enumerate(sm)], 1.4, .8)
        FINE[0] = .74; zig([(200, GR + 14), (560, GR + 12), (640, GR + 24), (250, GR + 26)], 4.4, 2, 1.4, 14); ln((20, GR - 40), (400, GR - 41), 1.8, 24); ln((420, GR - 41), (820, GR - 42), 1.8, 24); ln((60, GR + 34), (300, GR + 33), 1.6, 20); ln((560, GR + 38), (800, GR + 37), 1.6, 20); FINE[0] = .56
        px = s.cam(np.array([[1.15, 0, .0]]))[0]; q = [(px[0] + 34, 190), (px[0] + 42, 190), (px[0] + 42, GR - 44), (px[0] + 34, GR - 44)]; pl(q, 1.8, 2); X = px[0] + 38
        c = [(X - 258, 214), (X - 212, 172), (X - 132, 134), (X, 114), (X + 132, 132), (X + 214, 170), (X + 260, 212)]; R_ = [(X - 258, 214), (X - 196, 206), (X - 132, 217), (X - 66, 207), (X, 217), (X + 64, 206), (X + 130, 216), (X + 196, 206), (X + 260, 212)]; white(Polygon(curve(c, 6) + R_[::-1]).buffer(0))
        rib = lambda x, y: curve([(X, 114), (X + (x - X) * .5, 114 + (y - 114) * (.2 + .16 * abs(x - X) / 260)), (x, y)], 6)
        for i in range(8):
            g_ = Polygon(rib(*R_[i]) + rib(*R_[i + 1])[::-1]).buffer(0)
            if i % 2 == 0 and not g_.is_empty: wash(g_, RED, (0, 1), 2, .15)
        cv(c, 2.4, .6)
        for i, (x, y) in enumerate(R_):
            if i < 8: u, v = R_[i + 1]; cv([(x, y), ((x + u) / 2, max(y, v) + 5), (u, v)], 2, .3); pl([(x, y), (x, y + 13)], 1.5, 0, False); cv([(x, y + 13), ((x + u) / 2, max(y, v) + 18), (u, v + 13)], 1.6, .3)
            if 0 < i < 8: put(shake(rib(x, y), .4), 1.6)
        ln((X, 114), (X, 102), 2.6, 0)
        for x in (X - 108, X + 108): ln((X, 262), (x, 212), 1.4, 0)
        a, b = X + 210, X + 292; ln((a + 22, 222), (a + 22, 262), 1.4, 1); pl(rect(a, 262, b, 302), 1.8, 4, True, .4); w = letters('TRÀ ĐÁ', None, 15, 1, 0, .9); letters('TRÀ ĐÁ', ((a + b) / 2 - w / 2, 291), 15, 2.6, 0, .9); ln((b - 20, 262), (b - 36, 216), 1.4, 1)
    put_behind(umbrella)
    finish('table', 840, 520, 'art', 96)


def mix_(a, b, t): return np.asarray(a) * (1 - t) + np.asarray(b) * t
def a_mouth(r):
    """height and depth of the lips at rest"""
    V = r.V[:13380]; e = r.V[r.eyes[0]].mean(0); m = V[(np.abs(V[:, 0]) < .004) & (V[:, 1] < e[1] + .02) & (V[:, 1] > e[1] - .09)]; m = m[m[:, 2] > m[:, 2].max() - .06]; n = m[np.argmax(m[:, 2])]; y = n[1] - .031; k = m[np.argmin(np.abs(m[:, 1] - y))]; return y, max(k[2], n[2] - .025)


if __name__ == '__main__': table_()
