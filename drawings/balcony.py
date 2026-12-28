"""Somebody out on the stone balcony upstairs, sitting on a stool and watering the flowers on the rail.
The same body and the same scale as everybody else in the street."""
from folk import *
TIN, STONE = '#a9bcc4', '#d9d2c3'; TALL = 1.6; SEAT = .36


def gardener(x, y, k):
    """(x, y): where the balcony floor is under her stool. k: page units to the metre"""
    r = rig('female_young', TALL); top = wear('female_young', TALL, 'top', sleeve=.97, loose=.7); low = wear('female_young', TALL, 'low', leg=.96, loose=1.); V = r.V[:13380]; ey = [r.V[e].mean(0) for e in r.eyes]; ec = (ey[0] + ey[1]) / 2; hd = ID['head']
    s = Scene(Cam(x, y, k, math.pi / 2)); yaw = .92; Ro = Ry(yaw)
    p = Pose((0, SEAT + .08, 0), pelvis=(.06, 0, 0), chest=(.24, -.05, 0), head=(.24, -.34, .06), foot=((-.11, .09, .36), (.11, .09, .40)), knee=((-.2, 1, .3), (.2, 1, .3)), hand=((-.03, 1.03, .47), (.10, SEAT + .19, .32)), elbow=((-.7, -1, -.35), (.5, -.6, -.8)), grip=(((.15, -.25, .95), (.15, -.95, -.2), 1.25), (None, None, .4)))
    a = s.person(r, p, yaw=yaw, top=top, low=low, hair='long', face={'gaze': (0, -.5)}, seat=(SEAT, .16)); J = a['P']; T_ = a['T']
    # long hair in front of the shoulders, falling straight down whatever the head does
    B_ = a['body'] @ Ro; mid = r.H[hd][2] + .01; Hw = a['H']; Hl = lambda q: Ro.T @ Hw(q)       # in her own directions: x across her, z in front
    def chest(x, y): m = (np.abs(B_[:, 0] - x) < .03) & (np.abs(B_[:, 1] - y) < .03) & (B_[:, 2] < .30); return B_[m][:, 2].max() + .018 if m.any() else .1
    for sg, dx, end in ((-1, -.004, SEAT + .34),):
        q0 = Hl([sg * .066, ec[1] + .0, mid - .004]); q1 = Hl([sg * .070, ec[1] - .075, mid - .010]); x_ = q1[0] + dx; ys = np.linspace(q1[1] - .05, end, 4)
        P_ = np.array(curve3([q0, q1] + [np.array([x_ + dx * e * .5, y_, np.clip(chest(x_ + dx * e * .5, y_), q1[2] - .03, q1[2] + .015)]) for e, y_ in enumerate(ys)])) @ Ro.T; s.tube(P_, lambda t: .020 + .009 * math.sin(math.pi * t) - .012 * max(0, t - .8) / .2, SHOE_, a['who'], side=sg + 6)
        for o in (-.013, -.006, .001, .008, .015): n = int(len(P_) * U(.86, .97)); f = int(len(P_) * U(0, .12)); s.line(*[q + [o * (1 + .5 * math.sin(math.pi * e / len(P_))), 0, .030] for e, q in enumerate(P_)][f:n], curved=True, w=U(.75, 1.))
    # a dark collar up to the chin
    n0, n1 = J[ID['neck01']], J[ID['neck03']]; fw = Ry(yaw) @ np.array([0, 0, .022]); s.tube([n0 + fw, (n0 + n1) / 2 + fw, n1 + fw, n1 + (n1 - n0) * .3 + fw], .063, SHOE_, a['who'], side=4)
    # the hat: a round crown pulled down to the brows, two floppy ears
    Rh = a['R'] @ a['W'][hd]; cz = mid - .004
    A = np.linspace(0, 2 * math.pi, 30, endpoint=False); L = np.linspace(-.42, math.pi / 2, 12); Q = np.array([[math.cos(t) * math.cos(b) * .100, ec[1] + .078 + math.sin(t) * .078 - (.045 * max(0, -math.sin(b)) + .040 * abs(math.cos(b)) ** 2) * max(0, .2 - t) / .62 + .008 * max(0, math.sin(b)) * (t < .1), cz + math.cos(t) * math.sin(b) * .122] for t in L for b in A])
    s.mesh(Hw(Q), tri(np.array([(i * 30 + j, i * 30 + (j + 1) % 30, (i + 1) * 30 + (j + 1) % 30, (i + 1) * 30 + j) for i in range(11) for j in range(30)])), HAT_, a['who'], 0)
    for sg in (-1, 1): s.ball(Hw([sg * .104, ec[1] + .092, cz + .005]), (.030, .048, .034), Rh @ Rz(sg * -.38), HAT_, a['who'], sg)
    # cat-eye glasses, resting on the nose
    gz = ec[2] + .021; es = abs(ey[0][0]) / .0315; cat = [(-.024, .004), (-.012, .0125), (.006, .0145), (.027, .0195), (.0275, .008), (.020, -.008), (.004, -.0165), (-.013, -.0145), (-.022, -.006)]
    for sg in (-1, 1):
        f = [Hw([sg * (.0335 + u) * es, ec[1] + (v - .003) * es, gz - .010 * max(0, u / .027) ** 2]) for u, v in cat]; s.line(*curve3([*f, f[0]], 5), curved=True, w=1.0); s.line(*curve3(f[1:4], 5), curved=True, w=1.25); s.line(f[3], Hw([sg * .075, ec[1] + .012, ec[2] - .05]), w=.9, over=0)
    s.line(*curve3([Hw([u * es, ec[1] + v, gz]) for u, v in ((-.0095, .002), (0, .0055), (.0095, .002))], 4), curved=True, w=1.)
    lip = ec[1] - .070 * es; s.line(*curve3([Hw([u * es, lip + v, ec[2] + .021]) for u, v in ((-.016, .0035), (-.006, -.0005), (.006, -.0005), (.017, .0045))], 4), curved=True, w=.95)      # half a smile
    s.slab((0, SEAT - .015, -.01), (.30, .03, .30), R=Ro, w=1.1, over=0); stool = s.solid
    for u in (-.12, .12):
        for v in (-.12, .12): s.slab(Ro @ np.array([u, SEAT / 2 - .015, v]), (.03, SEAT - .03, .03), R=Ro, w=.9, over=0)
    # the can hangs from her fist and tips forward: body, handle over the top, spout with a rose
    q = (J[ID['finger2-2.R']] + J[ID['finger4-2.R']] + J[ID['finger1-2.R']]) / 3; F = Ro @ Rx(.52); c = .78; at = lambda u, v, d: q + F @ np.array([u, v, d]) * c; ids = {stool: RED}
    s.lathe(np.array([(0, -.215), (.056, -.215), (.052, -.10), (.040, -.085), (0, -.085)]) * c, q, R=F, rims=(1, 2), w=1.1); ids[s.solid] = TIN
    s.tube(np.array(curve3([at(0, -.10, -.050), at(0, -.03, -.050), at(0, .0, 0), at(0, -.03, .040), at(0, -.10, .046)])), .0065); ids[s.solid] = TIN
    s.tube([at(0, -.18, .050), at(0, -.10, .13), at(0, -.05, .20)], lambda t: .013 - .005 * t); ids[s.solid] = TIN
    d = un(F @ np.array([0, .05, .07])); s.lathe([(.008, 0), (.024, .022), (.020, .030), (0, .030)], at(0, -.051, .199), R=frame(un(np.cross(d, [0, 0, 1.])), d), w=1., rims=(1,)); ids[s.solid] = TIN
    return s, a, ids, at(0, -.03, .222)


def fur(s, w, m):
    """short flicks: all round the edge, and across it, leaning away from the top of the head. m: how big the flicks are"""
    for side in (-1, 1, 0):
        g = polys((s.cls == HAT_) & (s.side == side), s, 8); wash(g, '#2590c4', (0, 0), 1); side and wash(g, '#2590c4', (0, 0), 1)
        for z in parts(g):
            x0, y0, x1, y1 = z.bounds; o = Point((x0 + x1) / 2, y0 + (y1 - y0) * (.5 if side else .3)); r = z.exterior; n = int(r.length / m / 1.15)
            for i in range(n):
                q = r.interpolate((i + U(-.3, .3)) / n, normalized=True); a = math.atan2(q.y - o.y, q.x - o.x) + U(-.5, .5); d = U(1.2, 2.3) * m; b = a + (.5 if q.x > o.x else -.5); put(curve([(q.x - math.cos(a) * d * .7, q.y - math.sin(a) * d * .7), (q.x, q.y), (q.x + math.cos(b) * d * .5, q.y + math.sin(b) * d * .5 + .3 * m)], 2), w * U(.85, 1.2))
            y = y0 + 1.2 * m; inner = z.buffer(-1.1 * m)
            while y < y1:
                x = x0 + U(0, 2.5) * m
                while x < x1:
                    if inner.contains(Point(x, y)): a = math.atan2(y - o.y, x - o.x) + U(-.4, .4); d = U(1.2, 2.3) * m; as_(1, put, curve([(x, y), (x + math.cos(a) * d * .5, y + math.sin(a) * d * .5 - .15 * m), (x + math.cos(a) * d, y + math.sin(a) * d + .4 * m)], 2), w * U(.7, .95))
                    x += U(1.9, 3.3) * m
                y += U(1.4, 2.) * m


BIG = 3.2      # she is drawn this much larger and then reduced, the way an engraver would, so that a small head keeps its glasses and its fingers


def balcony(x, y, frame_, k=78):
    """put her on the page: (x, y) the floor under her stool, frame_ what can be seen of her. returns where the water leaves the can"""
    was, pots = S[:], C[:]; S.clear(); C.clear(); m = BIG; x0, y0, x1, y1 = frame_
    s, a, ids, rose = gardener(0, 0, k * m); s.render(((x0 - x) * m, (y0 - y) * m, (x1 - x) * m, (y1 - y) * m), q=3); w = .84 * m; s.lines = [(P, v * m, o * m, *z) for P, v, o, *z in s.lines]; shape = polys(s.cls > 0, s, 8)
    sketch(s, {(1, TOP_): '#e3cd9c'}, {(1, LOW_): (4.2 * m, 64, .6)}, w=w, props=ids, fold=.8); hair = polys(s.cls == HAIR_, s, 20).buffer(.4 * m); inside = [q for q in S if hair.contains(q[0]) and q[0].length > 2 * m]; drop = {id(q[0]) for q in inside[::2]}; S[:] = [q for q in S if id(q[0]) not in drop]; lock = (s.cls == SHOE_) & (s.side > 4); wash(polys((s.cls == HAIR_) | lock, s, 20), '#7a5138', (0, 0), 1); z = polys((s.cls == SHOE_) & (s.side == 4), s, 20); wash(z, '#4a4046', (0, 0), 1); zig(z, 1.5 * m, 84, w * .7, 1, .1); fur(s, w * .72, m)
    small = lambda g: affinity.translate(affinity.scale(g, 1 / m, 1 / m, origin=(0, 0)), x, y)
    new = [(small(l), n * (1 / m)) for l, n in S]; tint = [(c, [small(g) for g in L]) for c, L in C]; o = s.cam(rose[None])[0]
    S[:] = was; C[:] = pots; white(small(shape), .5); S.extend(new); C.extend(tint); return x + o[0] / m, y + o[1] / m


if __name__ == '__main__':
    start(5); print(balcony(70, 150, (10, 0, 150, 160))); finish('test', 200, 170, '/tmp/w')
