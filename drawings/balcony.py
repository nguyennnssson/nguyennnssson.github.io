"""Somebody out on the balcony upstairs, standing and watering the flowers on the rail.
The body is posed like everybody else in the street, with the weight on one leg. The head is drawn by hand on top of it, at its true size: seven and a half to the body."""
from folk import *
TIN = '#a9bcc4'; TALL = 1.62; WOOL, HAIRC, BLUE = '#e3cd9c', '#6b4631', '#2590c4'
POSES = {
    # weight on the near leg, the other knee loose, head bent to the flowers
    'a': (1.02, dict(hip=(-.035, .865, 0), pelvis=(-.02, .0, .07), chest=(.03, .04, -.10), head=(.12, 0, 0), foot=((-.055, .09, -.02), (.10, .09, .13)), toes=((-.25, 0), (.35, 0)), knee=((-.1, .3, 1), (.25, .3, 1)), hand=((-.10, 1.17, .27), (.15, .912, .15)), elbow=((-.45, -1, -.7), (.6, -.7, -.7)), grip=(((.12, -.25, .95), (.15, -.95, -.2), 1.25), ((.0, -.4, .9), (0, -.9, -.4), .5)), shrug=(-.03, -.05))),
    # leaning a little further over the rail, the back leg trailing
    'b': (1.18, dict(hip=(-.02, .86, -.03), pelvis=(.08, .0, .06), chest=(-.05, .02, -.08), head=(.12, 0, 0), foot=((-.06, .09, .05), (.08, .12, -.20)), toes=((-.1, 0), (.2, .45)), knee=((-.1, .3, 1), (.15, .3, 1)), hand=((-.10, 1.21, .40), (.15, .87, .33)), elbow=((-.5, -1, -.4), (.6, -.8, -.5)), grip=(((.12, -.25, .95), (.15, -.95, -.2), 1.25), ((.0, -.4, .9), (0, -.9, -.4), .5)), shrug=(-.03, -.05))),
}


def gardener(k, pose_):
    r = rig('female_young', TALL); top = wear('female_young', TALL, 'top', sleeve=.95, loose=.3, hem=-.045); low = wear('female_young', TALL, 'low', leg=.95, loose=.35); hd = ID['head']
    yaw, q_ = POSES[pose_]; s = Scene(Cam(0, 0, k, math.pi / 2)); Ro = Ry(yaw); q_ = dict(q_); p = Pose(q_.pop('hip'), **q_); a = s.person(r, p, yaw=yaw, top=top, low=low, hair=None, face=None); J = a['P']
    ey = [r.V[e].mean(0) for e in r.eyes]; ec = (ey[0] + ey[1]) / 2; s.skull = a['H']([[0, ec[1] - .004, r.H[hd][2] + .012]])[0]; s.nape = J[ID['neck01']]
    q = (J[ID['finger2-2.R']] + J[ID['finger4-2.R']] + J[ID['finger1-2.R']]) / 3; F = Ro @ Rx(.52); c = .72; at = lambda u, v, d: q + F @ np.array([u, v, d]) * c; ids = {}
    s.lathe(np.array([(0, -.215), (.056, -.215), (.052, -.10), (.040, -.085), (0, -.085)]) * c, q, R=F, rims=(1, 2), w=1.); ids[s.solid] = TIN
    s.tube(np.array(curve3([at(0, -.10, -.050), at(0, -.03, -.050), at(0, .0, 0), at(0, -.03, .040), at(0, -.10, .046)])), .0065); ids[s.solid] = TIN
    s.tube([at(0, -.18, .050), at(0, -.10, .13), at(0, -.05, .20)], lambda t: .013 - .005 * t); ids[s.solid] = TIN
    d = un(F @ np.array([0, .05, .07])); s.lathe([(.008, 0), (.024, .022), (.020, .030), (0, .030)], at(0, -.051, .199), R=frame(un(np.cross(d, [0, 0, 1.])), d), w=1., rims=(1,)); ids[s.solid] = TIN
    return s, a, ids, at(0, -.03, .222)


def head(s, w, k, m, face_, tilt):
    """a head on a sheet a hundred high: the crown at 0, the chin at 100, looking to the right. tilt: how far it is bent down.
    hair is measured on the same sheet but hangs straight, whatever the head does"""
    c = s.cam(s.skull[None])[0]; u = .215 * k / 100; ax, ay = (43, 50); ct, st = math.cos(tilt), math.sin(tilt)
    H = lambda p: [(c[0] + u * ((x - ax) * ct - (y - ay) * st), c[1] + u * ((x - ax) * st + (y - ay) * ct)) for x, y in p]; B = lambda p: [(c[0] + u * (x - ax), c[1] + u * (y - ay)) for x, y in p]
    line = lambda p, z=1.: put(curve(p, 1.5), w * z); shape = lambda p: Polygon(curve(p + p[:1], 1.5)).buffer(0); clean = lambda g, tone=None: (white(g), tone and wash(g, tone, (0, 0), .25))
    n = s.cam(s.nape[None])[0]; side = face_ == 'side'
    hat = [(-4, 50), (-7, 32), (-1, 12), (13, -4), (36, -12), (58, -8), (74, 6), (82, 22), (82, 33), (66, 32), (44, 37), (20, 46)] if side else [(-2, 46), (-6, 30), (0, 11), (14, -4), (37, -12), (59, -8), (74, 5), (81, 22), (80, 34), (62, 36), (40, 37), (18, 42)]
    hat = shape(H(hat)); flap = [Polygon(curve(H([(x + a * ca - b * sa, y + a * sa + b * ca) for a, b in ((0, -9), (8, -5), (10, 5), (4, 13), (-5, 12), (-9, 3), (-7, -6), (0, -9))]), 1.5)).buffer(0) for x, y, ca, sa in ((5, -1, math.cos(.75), math.sin(.75)), (67, -7, math.cos(-.75), math.sin(-.75)))]
    if side:
        out = [(79, 28), (81.5, 40), (79, 48), (81, 54), (86.5, 62), (86.8, 65.5), (82.3, 68), (83.6, 72.5), (82, 75.5), (82.8, 79), (80, 83), (80.6, 90), (76, 97), (68, 99), (55, 93), (45, 82)]; back = [(40, 60), (44, 30)]; far = None
        near = [(50, 36), (48, 56), (41, 76), (39, 94), (45, 114), (44, 134), (35, 152), (33, 140), (26, 160), (13, 172), (17, 154), (4, 162), (-6, 158), (2, 142), (-3, 122), (-7, 102), (-1, 82), (-3, 60), (0, 44), (20, 34)]
        strands = [[(40, 44), (35, 72), (30, 94), (36, 118), (33, 140)], [(26, 48), (21, 78), (17, 100), (25, 126), (17, 154)], [(12, 52), (9, 78), (4, 102), (12, 128)]]
        nk = [(58, 88), (60, 104)]
    else:
        out = [(78, 28), (79.5, 42), (76.5, 50), (79, 60), (76, 73), (71, 86), (63, 97.5), (55, 99), (46, 94), (36, 84), (30, 72)]; back = [(26, 60), (30, 30)]; far = [(70, 34), (80, 42), (82, 62), (77, 84), (79, 104), (74, 124), (68, 136), (67, 122), (60, 128), (56, 106)]
        near = [(40, 36), (34, 50), (30, 68), (26, 86), (29, 106), (34, 124), (31, 142), (23, 156), (22, 143), (14, 160), (2, 172), (6, 154), (-6, 162), (-14, 156), (-6, 142), (-10, 122), (-13, 102), (-6, 82), (-7, 60), (-3, 44), (14, 34)]
        strands = [[(29, 46), (23, 70), (18, 92), (25, 118), (22, 143)], [(16, 48), (11, 78), (6, 100), (15, 126), (7, 152)], [(3, 52), (1, 80), (-5, 104), (2, 130)]]
        nk = [(56, 90), (56, 106)]
    hair = lambda g, L: (clean(g.difference(hat), HAIRC), [night(N_HAIR, put, list(q.coords), w * .8) for q in lines(g.exterior.difference(hat))], [night(N_HAIR, line, p, .6) for p in L])
    J = B(nk); pit = (n[0] + (.046 if side else .062) * k, n[1] + (.016 if side else .002) * k); neck = Polygon([*B([(20, 80)]), *H([(56, 84)]), J[1], pit, (n[0] - .05 * k, n[1] + .02 * k)]).buffer(0); G = [neck]
    if far: g = shape(B(far)); hair(g, [B([(79, 56), (74, 84), (73, 110)])]); G.append(g)
    clean(neck)
    col = [(n[0] - .062 * k, n[1] + .005 * k), (n[0] - .01 * k, n[1] + .034 * k), *([(n[0] + .030 * k, n[1] + .030 * k), (n[0] + .050 * k, n[1] + .014 * k)] if side else [(n[0] + .038 * k, n[1] + .026 * k), (n[0] + .071 * k, n[1] - .002 * k)])]; white(Point(n[0] + (.045 if side else .058) * k, n[1] + (.004 if side else -.008) * k).buffer((.030 if side else .020) * k)); low_ = [(x + (.004 if i > 2 else 0) * k, y + .021 * k) for i, (x, y) in enumerate(col)]; g = Polygon(curve(col, 1.5) + curve(low_, 1.5)[::-1]).buffer(0); clean(g); line(col, .75); line(low_, .75); line([*H([(60, 95)]), *(J[1:] if side else []), pit], .8); G.append(g)
    skin = Polygon(curve(H(out), 1.5) + H(back)).buffer(0); clean(skin); C.append((BARE, parts(unary_union([skin, neck])))); G.append(skin); put(curve(H(out), 1.), w * .82)
    # the few marks a face this size can carry
    KIND[0] = N_FACE
    if side:
        line(H([(66, 50.5), (71, 49.5), (76, 52)]), .75); line(H([(72.5, 51), (72.8, 53.5)]), .95)                       # lid and the dark of the eye under it
        lens = [(67.5, 46.5), (75, 45.5), (80, 47), (79.5, 54), (76, 59.5), (70.5, 58), (67.5, 52)]; line(H(lens + lens[:1]), .5); line(H([(67.5, 47.5), (46, 48)]), .5)
        line(H([(82, 75.5), (77.5, 76.6), (73, 74)]), .6); line(H([(83, 66), (81.5, 64)]), .5)
    else:
        L1 = [(40, 45.5), (48, 45), (57.5, 47.5), (57, 54), (52.5, 59.5), (45.5, 58.5), (41, 52)]; L2 = [(65, 47.5), (72, 45), (78, 45.5), (77.5, 53), (74, 59), (68.5, 58.5), (65.5, 53)]
        for g in (L1, L2): line(H(g + g[:1]), .5)
        line(H([(57.5, 48.5), (61, 47), (65, 48.5)]), .5); line(H([(40, 46.5), (30, 47)]), .5)
        if face_ == 'three':
            line(H([(45.2, 52), (50, 50.3), (55, 52.4)]), .6); line(H([(50.6, 53.8), (50.9, 55.9)]), 1.); line(H([(68.3, 52), (72, 50.5), (75.8, 52)]), .6); line(H([(72.2, 53.6), (72.4, 55.6)]), 1.)      # looking down at what she is doing
        line(H([(66, 60), (69.6, 67), (66.5, 69.5)]), .6); line(H([(57, 78.5), (64, 81.5), (70, 78)]), .65)
    KIND[0] = 0; g = shape(B(near)); hair(g, [B(p) for p in strands]); G.append(g)
    # the hat sits close to the skull. short fur, all lying away from the crown
    for g in (hat, *flap): clean(g, BLUE); g is hat or wash(g, BLUE, (0, 0), .2); fur(g, w * .62, m); G.append(g)
    return unary_union(G), skin


def lines(g): return [q for q in getattr(g, 'geoms', [g]) if q.length > 0]


def fur(g, w, m):
    x0, y0, x1, y1 = g.bounds; o = Point((x0 + x1) / 2, y0 + (y1 - y0) * .25); r = g.exterior; n = int(r.length / m / 1.05); big = x1 - x0 > 9 * m
    for i in range(n):
        q = r.interpolate((i + U(-.3, .3)) / n, normalized=True); a = math.atan2(q.y - o.y, q.x - o.x) + U(-.45, .45); d = U(.9, 1.6) * m; b = a + (.6 if q.x > o.x else -.6); put(curve([(q.x - math.cos(a) * d * .6, q.y - math.sin(a) * d * .6), (q.x, q.y), (q.x + math.cos(b) * d * .45, q.y + math.sin(b) * d * .45 + .25 * m)], 2), w * U(.85, 1.15))
    for _ in range(16 if big else 3):
        x, y = U(x0, x1), U(y0, y1)
        if g.buffer(-1.3 * m).contains(Point(x, y)): a = math.atan2(y - o.y, x - o.x) + U(-.4, .4); d = U(1.1, 1.9) * m; as_(1, put, curve([(x, y), (x + math.cos(a) * d * .5, y + math.sin(a) * d * .5 - .15 * m), (x + math.cos(a) * d, y + math.sin(a) * d + .4 * m)], 2), w * U(.7, .95))


BIG = 3.2      # she is drawn this much larger and then reduced, the way an engraver would, so that a small head keeps its glasses and its fingers


def balcony(x, y, frame_, k=78, pose_='a', face_='three', tilt=.25):
    """put her on the page: (x, y) where she stands, frame_ what can be seen of her. returns where the water leaves the can"""
    was, pots = S[:], C[:]; S.clear(); C.clear(); m = BIG; x0, y0, x1, y1 = frame_; s, a, ids, rose = gardener(k * m, pose_); s.render(((x0 - x) * m, (y0 - y) * m, (x1 - x) * m, (y1 - y) * m), q=3); w = .8 * m; s.lines = [(P, v * m, o * m, *z) for P, v, o, *z in s.lines]
    # the model's own head and neck are taken off, the drawn one goes there
    h, w_ = s.cls.shape; yy, xx = np.mgrid[:h, :w_]; X, Y = s.box[0] + xx / s.q, s.box[1] + yy / s.q; c, n = s.cam(s.skull[None])[0], s.cam(s.nape[None])[0]; off = (s.cls == SKIN_) & (Y < n[1] + .06 * k * m) & (np.hypot(X - c[0], Y - c[1]) < .26 * k * m) & (X < c[0] + .17 * k * m); s.cls[off] = 0; s.Z[off] = 1e9; s.who[off] = 0; s.palms = []
    shape = polys(s.cls > 0, s, 8); sketch(s, {(1, TOP_): WOOL}, None, w=w, props=ids, fold=.9); C[:] = [q for q in C if q[0] != WOOL]; dye(polys(s.cls == TOP_, s, 30), WOOL, m); drawn, skin = head(s, w, k * m, m, face_, tilt); shape = unary_union([shape, drawn, skin.buffer((3.2 if face_ == 'side' else 1.4) * m), *([affinity.translate(skin, 3 * m, 9 * m)] if face_ == 'side' else [])])      # light behind the face, so its edge can be read against the dark room
    small = lambda g: affinity.translate(affinity.scale(g, 1 / m, 1 / m, origin=(0, 0)), x, y)
    new = [(small(l), n * (1 / m)) for l, n in S]; tint = [(c, [small(g) for g in L]) for c, L in C]; o = s.cam(rose[None])[0]
    S[:] = was; C[:] = pots; white(small(shape), .4); S.extend(new); C.extend(tint); return x + o[0] / m, y + o[1] / m
