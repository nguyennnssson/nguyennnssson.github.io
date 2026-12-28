"""Heads the way a pen artist puts them down (after Phil May and Charles Dana Gibson, who did it with very few lines):
the upper lid is the darkest line and the iris hangs from it, half hidden; brows are one tapering dab each and never level;
the nose is its underside and one wing; the mouth is a dark line with an opinion; hair is a mass that flows from the parting,
with paper left where the light falls. And everybody looks at something."""
import human
from human import *

CALM = dict(gaze=(0, 0), open=1., brow=0., tilt=0., mouth='calm', turn=0)
MOOD = {
    'calm': dict(mouth='calm', brow=.1),
    'smile': dict(mouth='smile', open=.82, brow=.35),
    'grin': dict(mouth='grin', open=.6, brow=.6),
    'effort': dict(mouth='effort', open=.72, brow=-.5, tilt=1.),
    'down': dict(mouth='calm', open=.42, brow=.2, gaze=(0, -.5)),
    'eat': dict(mouth='open', open=.45, brow=.5, gaze=(0, -.5)),
    'pipe': dict(mouth='pucker', open=.34, brow=-.1, tilt=.4, gaze=(0, -.5)),
    'wonder': dict(mouth='parted', open=1.2, brow=.9),
    'wry': dict(mouth='wry', open=.85, brow=.3, tilt=.3),
    'stern': dict(mouth='firm', open=.85, brow=-.2, tilt=.8),
}


def style(hair, V, ec, u, v, ax, fz, back):
    """where the hair starts and how far it stands off the skull"""
    x = V[:, 0]; top = np.clip((v - .035) / .05, 0, 1); front = np.clip((u - .62) / .3, 0, 1)
    if hair == 'long': hl = np.interp(u, [0, .28, .43, .5, .58, .66, .78, .86, 1.2], [-.09, -.075, -.055, -.02, .0, .02, .035, .045, .05]) + .04 * np.exp(-((x - .014) / .02) ** 2) * front; vol = .010 + .014 * top
    elif hair in ('tail', 'bun'): hl = np.interp(u, [0, .28, .43, .5, .58, .66, .78, .86, 1.2], [-.075, -.05, -.02, .005, .024, .042, .06, .07, .078]); vol = .007 + .009 * top
    elif hair == 'old': hl = np.interp(u, [0, .28, .43, .5, .58, .66, .78, .86, 1.2], [-.07, -.055, -.03, .0, .024, .05, .076, .088, .096]) - .014 * np.exp(-(x / .018) ** 2) * front; vol = .004 + .007 * top
    elif hair == 'crop': hl = np.interp(u, [0, .28, .43, .5, .58, .66, .78, .86, 1.2], [-.06, -.045, -.025, -.012, .016, .04, .062, .07, .076]); vol = .003 + .011 * top + .008 * top * front
    else: hl = np.interp(u, [0, .28, .43, .5, .58, .66, .78, .86, 1.2], [-.068, -.055, -.03, -.014, .012, .034, .054, .062, .068]) + .012 * np.clip(x / .04, -1, 1) * front; vol = .005 + .024 * top + .016 * top * front * (1 + .5 * np.clip(-x / .04, -1, 1))
    return hl, vol


def head(s, r, H, _, who, hair, face, T_, Rh, yaw, look, mouth):
    V = r.V[:13380]; F = tri(r.bf); N = normals(V, F); eye = [r.V[e].mean(0) for e in r.eyes]; ec = (eye[0] + eye[1]) / 2; top = V[:, 1].max(); es = abs(eye[0][0]) / .0315
    face_z = V[(np.abs(V[:, 0]) < .02) & (V[:, 1] > ec[1] - .08)][:, 2].max(); back = V[(np.abs(V[:, 0]) < .02) & (V[:, 1] > ec[1])][:, 2].min(); u = (V[:, 2] - back) / (face_z - back); v = V[:, 1] - ec[1]; ax = np.abs(V[:, 0]); R = Ry(yaw) @ Rh
    ear = (ax > ax[(v > -.02) & (v < .02)].max() - .017) & (np.abs(v + .012) < .045); wide = ax[(v > -.02) & (v < .06)].max()
    if hair:
        hl, vol = style(hair, V, ec, u, v, ax, face_z, back); fe = np.where(ear, -.01, v - hl); X, f, (n, v, hl, u, vol) = clip(V, F, np.where(v < -.12, -1, fe), [N, v, hl, u, vol])
        for _ in range(6): n = nsmooth(n, f)
        X = X + n * (vol * np.clip((v - hl) / .02, .12, 1) ** .7)[:, None]
        if hair == 'short': X[:, 1] += .010 * np.sin(X[:, 0] * 95 + 1.1) * np.clip((v - .07) / .03, 0, 1) * np.clip((u - .4) / .3, 0, 1)
        s.mesh(H(X), f, HAIR_, who); mid = (face_z + back) / 2
        if hair == 'bun': s.ball(H([0, ec[1] + .05, back - .02]), (.036, .034, .032), R, HAIR_, who)
        if hair == 'tail':
            P = [[0, ec[1] + .05, back + .004], [0, ec[1] + .045, back - .03], [0, ec[1] - .02, back - .052], [0, ec[1] - .10, back - .046], [0, ec[1] - .17, back - .022]]; s.tube(H(np.array(curve3(P))), lambda t: .010 + .019 * math.sin(math.pi * min(1, .08 + t * 1.02) ** .8) if t < .97 else .003, HAIR_, who)
        if hair == 'long':
            rows = []; w0, d0 = wide + .010, (face_z - back) / 2 + .012; m = 9
            for j in range(m):
                t = j / (m - 1); yy = ec[1] + .045 - t * .225; rad = .93 + .10 * min(1, t * 3.2) + .04 * math.sin(t * 4.2) + .03 * t; A = np.linspace(-1, 1, 27) * (2.42 - .42 * t); k = 1 - .30 * max(0, t - .35)
                rows.append([[math.sin(a) * w0 * -rad * k, yy + .010 * math.sin(a * 6 + 1) * t, mid - .010 - math.cos(a) * d0 * rad * k] for a in A])
            G = np.array(rows).reshape(-1, 3); k = 27; s.mesh(H(G), tri(np.array([(i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j) for i in range(m - 1) for j in range(k - 1)])), HAIR_, who)
        s.hair.append((who, H, dict(crown=np.array([.014 if hair == 'long' else -.012, top, back + (face_z - back) * (.62 if hair == 'long' else .3)]), ec=ec, back=back, face=face_z, kind=hair, es=es)))
    if face: marks(s, r, H, R, who, V, N, F, ec, eye, face_z, {**CALM, **(MOOD[face] if isinstance(face, str) else face if isinstance(face, dict) else MOOD['calm'])}, es)


def marks(s, r, H, R, who, V, N, F, ec, eye, fz, m, es):
    """Son's rule: only the sign for an eye and the sign for a nose, the way somebody sketches strangers in the street"""
    k = s.cam.k * es; tiny = k < 125
    fr = V[(V[:, 1] > ec[1] - .14 * es) & (V[:, 1] < ec[1] + .10 * es) & (V[:, 2] > fz - .11)]; t = cKDTree(fr[:, :2])
    def on(x, y, up=.003):
        d, i = t.query([x, y], k=5); w = 1 / (d + 1e-4); return [x, y, (fr[i, 2] * w).sum() / w.sum() + up]
    def line(p, w=1.): s.face.append((who, w, H(np.array(curve3([on(*q, .006) for q in p], 6))), 0))
    toward = np.linalg.inv(np.stack([H([1, 0, 0]) - H([0, 0, 0]), H([0, 1, 0]) - H([0, 0, 0]), H([0, 0, 1]) - H([0, 0, 0])], 1)) @ -s.cam.f; far = -1 if toward[0] > 0 else 1; side = abs(math.atan2(toward[0], toward[2]))
    mz = fr[np.abs(fr[:, 0]) < .004]; ns = mz[(mz[:, 1] < ec[1] - .012 * es) & (mz[:, 1] > ec[1] - .065 * es)]; nose = ns[np.argmax(ns[:, 2])]; ny = nose[1]; ink = 1.7 if tiny else 2.1 * min(1, 178 / k)
    DIP = .0042 if side < .95 else .0015      # seen from the side the lid is nearly straight
    for sg in (-1, 1):
        if sg == far and side > .95: continue      # in profile there is one eye
        c = eye[0] if sg < 0 else eye[1]; e = lambda a, b: (c[0] + sg * a * es, c[1] + b * es)
        line([e(-.0135, -.0005), e(-.005, -DIP), e(.006, -DIP), e(.0165, .0002)] if DOWN else [e(-.0135, -.003), e(-.004, .0015), e(.007, .0015), e(.017, -.0035)], ink)      # a lowered lid, one stroke
        if BROW and not tiny: line([e(-.012, .0195), e(.004, .0235), e(.021, .0175)], 1.2)
    # the nose: down the bridge and round under the tip, one line on the far side. in profile the outline has said it already
    if side < 1.1:
        g = far if side > .12 else 1; top = [] if tiny else [(g * .0065 * es, ec[1] + .004 * es), (g * .0060 * es, ec[1] - .012 * es)]; line([*top, (g * .0105 * es, ny + .006 * es), (g * .0135 * es, ny - .003 * es), (g * .0075 * es, ny - .0090 * es), (-g * .004 * es, ny - .0095 * es)], 1.1 if tiny else 1.25)
    # the outline leaves lips and eyelids alone
    my = ny - .0305 * es; s.mouths = getattr(s, 'mouths', []) + [H([[0, my - .006 * es, nose[2] - .012 * es]])]; s.lids = getattr(s, 'lids', []) + [H([eye[i] + [0, 0, .012 * es]]) for i in (0, 1)] + ([H([nose])] if side < 1.1 else [])
    if MOUTH: line([(-.010 * es, my), (0, my - .0012 * es), (.013 * es, my + .001 * es)], 1.1)


BROW, MOUTH, DOWN = 0, 0, 1


def fill(p, w):
    """ink a small shape solid with the pen"""
    g = Polygon(p).buffer(0)
    if g.is_empty: return
    for h in getattr(g, 'geoms', [g]):
        if h.geom_type != 'Polygon' or h.area < .05: continue
        i = h.buffer(-w * .32); hs = [z for z in getattr(i, 'geoms', [i]) if not z.is_empty and z.geom_type == 'Polygon' and z.area > .02]
        if not hs: r = h.minimum_rotated_rectangle.exterior.coords; e = sorted([(math.dist(r[a], r[a + 1]), a) for a in range(4)])[-1][1]; q = h.exterior; n = len(p) // 2; put([((p[a][0] + p[-1 - a][0]) / 2, (p[a][1] + p[-1 - a][1]) / 2) for a in range(n)], w) if n > 2 else None; continue
        for z in hs:
            put(list(z.exterior.coords), w); y0, y1 = z.bounds[1], z.bounds[3]; y = y0 + w * .6
            while y < y1:
                l = z.intersection(LineString([(z.bounds[0] - 1, y), (z.bounds[2] + 1, y)]))
                for a in getattr(l, 'geoms', [l]): a.geom_type == 'LineString' and a.length > .3 and put(list(a.coords), w)
                y += w * .8


def draw_marks(s, w):
    skin = nd.binary_erosion(nd.binary_closing(s.cls == SKIN_, iterations=2), iterations=max(1, int(.55 * s.q)))
    q, k = s.q, s.cam.k; Z, cls = s.Z, s.cls; w0 = min(1.25, max(.72, k / 190)) * w * .62
    for who, wd, P, solid in s.face:
        c, ok = s.sees(P, .012 if solid else .020); ix = np.clip(((c[:, 0] - s.box[0]) * q).astype(int), 0, Z.shape[1] - 1); iy = np.clip(((c[:, 1] - s.box[1]) * q).astype(int), 0, Z.shape[0] - 1); ok = ok & skin[iy, ix] & (s.who[iy, ix] == who); facing = s.N[iy, ix, 2] > .10; ok = ok & facing; pts = [(float(x), float(y)) for x, y, _ in c]
        if solid >= 2 and (solid - 2) * k < 1.0:             # too thin to fill: one stroke, a little heavier in the middle
            n = len(pts) // 2; o = nd.binary_closing(np.pad(ok[:n] | ok[n:][::-1], 2))[2:-2]; run = []; th = max(.72, min(1.25, (solid - 2) * k * 1.25))
            for i in range(n + 1):
                if i < n and o[i]: run.append(((pts[i][0] + pts[-1 - i][0]) / 2, (pts[i][1] + pts[-1 - i][1]) / 2))
                else: len(run) > 2 and put(run, th / .74); run = []
            continue
        if solid:
            if ok.mean() < .45: continue
            n = len(pts) // 2; keep = [i for i in range(n) if ok[i] or ok[len(pts) - 1 - i]]; p = [pts[i] for i in keep] + [pts[len(pts) - 1 - i] for i in keep[::-1]] if len(keep) < n else pts; len(p) > 3 and fill(p, max(.55, min(1.1, k / 260))); continue
        ok = nd.binary_closing(np.pad(ok, 6), iterations=5)[6:-6]; run = []
        for p, v in [*zip(pts, ok), ((0, 0), False)]:
            if v: run.append(p)
            else: len(run) > 2 and put(run, w0 * wd); run = []


def hair_(s, m, who, w, k):
    """strands that follow the head from the parting down, close together in the shade and gone where the light falls"""
    q = s.q; H, d = next((H, d) for h, H, d in s.hair if h == who); O = H([0, 0, 0]); A = np.stack([H([1, 0, 0]) - O, H([0, 1, 0]) - O, H([0, 0, 1]) - O], 1); Ai = np.linalg.inv(A); cam = s.cam; es, kind = d['es'], d['kind']
    ys, xs = np.nonzero(m); wd = cam.at + np.outer((s.box[0] + xs / q - cam.x) / k, cam.r) + np.outer((cam.y - s.box[1] - ys / q) / k, cam.u) + np.outer(s.Z[ys, xs] / k, cam.f); L = (wd - O) @ Ai.T; nrm = (s.N[ys, xs, 0:1] * cam.r + s.N[ys, xs, 1:2] * cam.u - s.N[ys, xs, 2:3] * cam.f) @ Ai.T
    crown, ec = d['crown'], d['ec']; rel = L - crown; vy = L[:, 1] - ec[1]
    if kind in ('tail', 'bun'):
        tie = np.array([0, ec[1] + .05, d['back'] - .0]); D = tie - L; tailp = L[:, 2] < d['back'] - .004; D[tailp] = [0, -1, -.1] if kind == 'tail' else np.stack([L[tailp][:, 1] - tie[1], -L[tailp][:, 0], L[tailp][:, 0] * 0], 1) if tailp.any() else 0
    elif kind == 'long': D = np.stack([np.sign(rel[:, 0]) * .8 * np.clip(vy / .05, 0, 1), -.35 - np.clip(1 - vy / .06, 0, 1), -.12 * np.clip(vy / .06, 0, 1)], 1)
    elif kind == 'short': f_ = np.tanh((L[:, 2] - d['back'] - .045) / .035); hi = np.clip(vy / .07, 0, 1); D = np.stack([(rel[:, 0] - .02) * 9 * hi + .25 * hi, -.10 - 1.2 * (1 - hi), f_ * (.25 + .5 * hi)], 1)
    else: D = rel * [5, 1, 5] + [0, -.25, 0]
    D = D - nrm * np.einsum('ij,ij->i', D, nrm)[:, None]; Dw = D @ A.T; fx, fy = Dw @ cam.r, -(Dw @ cam.u); n = np.maximum(np.hypot(fx, fy), 1e-9); FX, FY = np.zeros(m.shape), np.zeros(m.shape); FX[ys, xs], FY[ys, xs] = fx / n, fy / n
    lit = s.N[..., 0] * -.42 + s.N[..., 1] * .62 + s.N[..., 2] * .62; lit = nd.gaussian_filter(np.where(m, lit, 0), .010 * k * q) / np.maximum(nd.gaussian_filter(m * 1., .010 * k * q), .05); grey = kind == 'old'
    gap = max(1.2, .0074 * k * es) * (1.7 if grey else 1) * max(1, FINE[0] * w / 1.18); taken = np.zeros(m.shape, bool); yy, xx = np.mgrid[-14:15, -14:15]; seeds = list(zip(ys, xs)); R.shuffle(seeds); seeds = seeds[:4000]; out = []; ov = (.011 if kind == 'crop' else .007) * k * es
    def near_(y, x, g):
        a = int(max(1, g * q)); return taken[max(0, y - a):y + a + 1, max(0, x - a):x + a + 1].any()
    for y, x in seeds:
        L_ = lit[y, x]; g = gap * (1 if L_ < .72 else 1.5 if L_ < .86 else 3.2)
        if near_(y, x, g * .5): continue
        half = []
        for sg in (1, -1):
            a, b = float(y), float(x); p = []; out_ = 0
            for _ in range(int(.16 * k * q)):
                i, j = int(round(a)), int(round(b))
                if not (0 <= i < m.shape[0] and 0 <= j < m.shape[1]): break
                if not m[i, j]:
                    out_ += 1
                    if sg < 0 or out_ > ov * q * U(.2, 1) or len(p) < 3 or s.cls[i, j] not in (SKIN_, 0): break
                    dx, dy = last
                else: dx, dy = FX[i, j], FY[i, j]; last = (dx, dy)
                if len(p) > 6 and near_(i, j, g * .28): break
                p.append((a, b)); a += dy * sg * 1.; b += dx * sg * 1.
                if m[i, j] and lit[i, j] > .93 and U(0, 1) < .06: break
            half.append(p)
        p = half[1][::-1] + half[0][1:]
        if len(p) < max(6, .012 * k * q): continue
        for a, b in p: taken[min(m.shape[0] - 1, max(0, int(a))), min(m.shape[1] - 1, max(0, int(b)))] = True
        pts = [(s.box[0] + b / q, s.box[1] + a / q) for a, b in p[::3] + [p[-1]]]; put(pts, w * (.62 if grey else .8) * U(.8, 1.15) * min(1.1, max(.75, k / 190)))


def neck(s, w):
    """the shade under the chin"""
    k, q, cam = s.cam.k, s.q, s.cam
    for who, H, d in s.hair:
        if k * d['es'] < 110: continue
        m = (s.cls == SKIN_) & (s.who == who); ys, xs = np.nonzero(m); O = H([0, 0, 0]); Ai = np.linalg.inv(np.stack([H([1, 0, 0]) - O, H([0, 1, 0]) - O, H([0, 0, 1]) - O], 1)); wd = cam.at + np.outer((s.box[0] + xs / q - cam.x) / k, cam.r) + np.outer((cam.y - s.box[1] - ys / q) / k, cam.u) + np.outer(s.Z[ys, xs] / k, cam.f); L = (wd - O) @ Ai.T; y = L[:, 1] - d['ec'][1]; es = d['es']; low = (y < -.075 * es) & (y > -.148 * es); un_ = s.N[ys, xs, 1] < -.55; g = low & (un_ & (L[:, 2] > d['back'] + .03) | (y < -.10 * es) & (L[:, 2] < d['face'] - .045 * es)) & (np.abs(L[:, 0]) < .07); a = np.zeros(m.shape, bool); a[ys[g], xs[g]] = True; a = nd.binary_opening(nd.binary_closing(a, iterations=3), iterations=2); lab, n = nd.label(a)
        if not n: continue
        a = lab == 1 + np.argmax(np.bincount(lab.ravel())[1:]); U_ = np.zeros(m.shape, bool); U_[ys[un_ & low], xs[un_ & low]] = True
        for z in parts(polys(a, s, 6).buffer(-.7)) if k * es > 300 else (): zig(z, max(2.1, .014 * k), 58, w * .5, .2, .15)
        # the jaw itself, one line
        X = np.nonzero(a.any(0))[0]; top = np.array([np.argmax(a[:, x]) for x in X]); ok = np.array([U_[max(0, t):t + 5, x].any() and m[max(0, t - 4), x] for x, t in zip(X, top)]); ok = nd.binary_opening(nd.binary_closing(np.pad(ok, 6), iterations=5), iterations=3)[6:-6]; ok &= np.r_[True, np.abs(np.diff(top)) < 5]; lb, n = nd.label(ok)
        t_ = Ai @ -cam.f
        for i in [1 + np.argmax(np.bincount(lb)[1:])] if n and abs(math.atan2(t_[0], t_[2])) < 1.0 else ():      # not in profile, there the outline says it
            e = lb == i
            if e.sum() > .025 * k * q: t = nd.gaussian_filter1d(top[e].astype(float), 2.5, mode='nearest'); put([(s.box[0] + x / q, s.box[1] + y_ / q) for x, y_ in zip(X[e][::3], t[::3])], w * .8)



Scene.head = head; human.hair_ = hair_
