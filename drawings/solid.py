"""Solid figures. Bodies are built from rounded parts in metres, lit by one sun, and turned back into
pen strokes: contours where one form passes in front of another, hatching where the light falls away."""
import math
import numpy as np
from numba import njit, prange
from skimage import measure
from scipy import ndimage as nd
from shapely.geometry import Polygon, LineString
from shapely.ops import unary_union

SUN = np.array([-.52, .74, -.62]); SUN /= np.linalg.norm(SUN)
EYE = 1.65
# kinds: 0 tapered limb, 1 ellipsoid, 2 ring, 3 rounded box, 4 leaf hat, 5 hood, 6 bowl


@njit(cache=True, fastmath=True)
def part(k, p, x, y, z):
    if k == 0:
        ax, ay, az, bx, by, bz, ra, rb = p[0], p[1], p[2], p[3], p[4], p[5], p[6], p[7]
        dx, dy, dz = bx - ax, by - ay, bz - az; px, py, pz = x - ax, y - ay, z - az
        l = dx * dx + dy * dy + dz * dz + 1e-9; t = min(1., max(0., (px * dx + py * dy + pz * dz) / l))
        t = min(1., max(0., t)); ex, ey, ez = px - dx * t, py - dy * t, pz - dz * t
        return math.sqrt(ex * ex + ey * ey + ez * ez) - (ra + (rb - ra) * t)
    # everything else has a centre p0..2, sizes p3..5 and a turn (yaw p6, pitch p7)
    x -= p[0]; y -= p[1]; z -= p[2]; c, s = math.cos(p[6]), math.sin(p[6]); x, z = x * c + z * s, -x * s + z * c
    c, s = math.cos(p[7]), math.sin(p[7]); x, y = x * c + y * s, -x * s + y * c
    if k == 1:
        a, b, c = x / p[3], y / p[4], z / p[5]; r = math.sqrt(a * a + b * b + c * c); g = math.sqrt((a / p[3]) ** 2 + (b / p[4]) ** 2 + (c / p[5]) ** 2) + 1e-9
        return r * (r - 1) / g if r > 1e-6 else -min(p[3], p[4], p[5])
    if k == 2:                                            # ring standing up, axis along z
        q = math.sqrt(x * x + y * y) - p[3]; return math.sqrt(q * q + z * z) - p[4]
    if k == 3:
        r = p[8]; a, b, c = abs(x) - p[3] + r, abs(y) - p[4] + r, abs(z) - p[5] + r
        return math.sqrt(max(a, 0.) ** 2 + max(b, 0.) ** 2 + max(c, 0.) ** 2) + min(max(a, max(b, c)), 0.) - r
    if k == 4:                                            # thin cone, point up, open below
        R, h = p[3], p[4]; q = math.sqrt(x * x + z * z); n = math.sqrt(R * R + h * h); t = min(1., max(0., (q * R + (h - y) * h) / (n * n)))
        a, b = q - R * t, y - h * (1 - t); return math.sqrt(a * a + b * b) - p[5]
    if k == 5:                                            # folding hood: part of a drum, axis along z
        r = math.sqrt(x * x + (y * p[8]) ** 2); a = math.atan2(y * p[8], x); d = max(abs(r - p[3]) - .012, abs(z) - p[4])
        return max(d, r * max(p[9] - a, a - p[10]))
    if k == 6:                                            # bowl: lower part of a hollow egg
        a, b, c = x / p[3], y / p[4], z / p[3]; r = math.sqrt(a * a + b * b + c * c); d = abs(r - 1) * min(p[3], p[4]) - .014; return max(d, y - p[8])
    return 9.


@njit(cache=True, fastmath=True)
def field(x, y, z, K, G, M, B, F, best, far=9.):
    """distance to the figure. Parts of one group melt together, groups stay separate."""
    n = len(K); d = 9e9; i = 0; pid = -1
    while i < n:
        g = G[i]; e = 9e9; o = F[i]
        q = math.sqrt((x - o[11]) ** 2 + (y - o[12]) ** 2 + (z - o[13]) ** 2) - o[14]
        if q > min(d, far) + .02:                         # this whole part is too far away to matter
            i = int(o[15]); continue
        if q > .25:
            if q < d: d = q; pid = g
            i = int(o[15]); continue
        while i < n and G[i] == g:
            q = part(K[i], F[i], x, y, z); k = B[i]
            if k > 0 and e < 9e8: h = max(k - abs(e - q), 0.) / k; e = min(e, q) - h * h * k * .25
            else: e = min(e, q)
            i += 1
        m = M[i - 1]
        if m >= 10 and e < .05:                           # cloth: shallow folds
            e += .0045 * math.sin(x * 31 + y * 23 + math.sin(y * 17 + z * 19) * 1.7) + .0025 * math.sin(y * 61 - x * 37 + z * 29)
        if e < d: d = e; pid = g
    best[0] = pid
    return min(d, far)


@njit(parallel=True, cache=True, fastmath=True)
def cast(W, H, s, ox, oy, f, cx, hy, K, G, M, B, F, z0, z1, L, ground):
    """per pixel: group, depth, light"""
    I = np.full((H, W), -1, np.int32); D = np.full((H, W), 1e3); T = np.ones((H, W)); N = np.zeros((H, W, 3))
    for j in prange(H):
        b = np.zeros(1, np.int64)
        for i in range(W):
            dx, dy = (ox + (i + .5) / s - cx) / f, -(oy + (j + .5) / s - hy) / f; l = math.sqrt(dx * dx + dy * dy + 1); t = z0; hit = False
            for _ in range(110):
                d = field(dx * t, EYE + dy * t, t, K, G, M, B, F, b)
                if d < .0007: hit = True; break
                t += d * .8 / l
                if t > z1: break
            if not hit: continue
            x, y, z = dx * t, EYE + dy * t, t; I[j, i] = b[0]; D[j, i] = t; e = .0022
            nx = field(x + e, y, z, K, G, M, B, F, b) - field(x - e, y, z, K, G, M, B, F, b); ny = field(x, y + e, z, K, G, M, B, F, b) - field(x, y - e, z, K, G, M, B, F, b); nz = field(x, y, z + e, K, G, M, B, F, b) - field(x, y, z - e, K, G, M, B, F, b)
            q = math.sqrt(nx * nx + ny * ny + nz * nz) + 1e-9; nx /= q; ny /= q; nz /= q; N[j, i, 0] = nx; N[j, i, 1] = ny; N[j, i, 2] = nz
            dif = max(0., nx * L[0] + ny * L[1] + nz * L[2]); sh = 1.
            if dif > 0:                                   # does something stand in the sun
                u = .02
                for _ in range(40):
                    d = field(x + nx * .006 + L[0] * u, y + ny * .006 + L[1] * u, z + nz * .006 + L[2] * u, K, G, M, B, F, b)
                    if d < .0012: sh = 0.; break
                    sh = min(sh, 9 * d / u); u += max(.008, d * .9)
                    if u > 1.6: break
            ao = 0.; w = 1.
            for k in range(1, 6): u = .03 * k * k * .5 + .01; ao += w * max(0., u - field(x + nx * u, y + ny * u, z + nz * u, K, G, M, B, F, b, u)); w *= .62
            T[j, i] = max(0., 1 - 3.2 * ao) * (.34 + .1 * ny + .72 * dif * sh)
    return I, D, T, N


class Body:
    """a list of parts, each with a paint colour and a cloth or skin feel"""
    def __init__(s): s.p = []; s.g = []; s.wires = []; s.n = 0
    def group(s, colour, cloth=0, dark=1., line=1.):
        s.g.append((colour, cloth, dark, line)); s.n = len(s.g) - 1; return s
    def add(s, k, v, blend=.03): v = list(v) + [0.] * (11 - len(v)); s.p.append((k, s.n, 10 if s.g[s.n][1] else 0, blend, v)); return s
    def limb(s, a, b, ra, rb, blend=.03): return s.add(0, [*a, *b, ra, rb], blend)
    def egg(s, c, r, yaw=0, pitch=0, blend=.03): return s.add(1, [*c, *r, yaw, pitch], blend)
    def ring(s, c, R, r, yaw=0): return s.add(2, [*c, R, r, 0, yaw, 0], 0)
    def box(s, c, h, yaw=0, pitch=0, r=.01, blend=0): return s.add(3, [*c, *h, yaw, pitch, r], blend)
    def wire(s, pts, w=1.1): s.wires.append((pts, w)); return s
    def turn(s, yaw, x, y, z):
        """place the finished figure in the street"""
        c, q = math.cos(yaw), math.sin(yaw); f = lambda a: [x + a[0] * c - a[2] * q, y + a[1], z + a[0] * q + a[2] * c]
        for i, (k, g, m, b, v) in enumerate(s.p):
            v = v[:]; v[:3] = f(v[:3])
            if k == 0: v[3:6] = f(v[3:6])
            else: v[6] += yaw
            s.p[i] = (k, g, m, b, v)
        s.wires = [([f(a) for a in p], w) for p, w in s.wires]; return s
    def arrays(s):
        p = sorted(s.p, key=lambda a: a[1]); F = []; i = 0
        while i < len(p):                                  # a ball round each group, to skip it quickly
            j = i; L = []
            while j < len(p) and p[j][1] == p[i][1]:
                k, _, _, _, v = p[j]
                if k == 0: L += [(v[0:3], v[6]), (v[3:6], v[7])]
                else: L.append((v[:3], max(v[3:6]) * 1.75 if k == 3 else math.hypot(v[3], v[4]) + .03 if k == 5 else v[3] + v[4] if k == 2 else max(v[3], v[4], v[5] if k == 1 else 0)))
                j += 1
            c = [sum(a[0][n] for a in L) / len(L) for n in range(3)]; q = max(math.dist(c, a[0]) + a[1] for a in L) + .01
            F += [p[n][4] + [*c, q, j] for n in range(i, j)]; i = j
        return (np.array([a[0] for a in p]), np.array([a[1] for a in p]), np.array([a[2] for a in p]), np.array([float(a[3]) for a in p]), np.array(F, dtype=float))


def trace(b, view, box, s=3.):
    """light the figure over a window of the page (x0, y0, x1, y1)"""
    x0, y0, x1, y1 = box; W, H = int((x1 - x0) * s), int((y1 - y0) * s); a = b.arrays(); z = [v[4][2] for v in b.p] + [v[4][5] for v in b.p if v[0] == 0]
    return cast(W, H, s, x0, y0, view.f, view.cx, view.hy, *a, max(1.5, min(z) - 1.), max(z) + 1.2, SUN, 0.)


def polys(m, s, x0, y0, least=5, soft=.8, simp=.22):
    """outlines of a mask, in page units, as one even-odd shape"""
    m = np.pad(m.astype(float), 2); m = nd.gaussian_filter(m, soft); g = None; P = []
    for c in measure.find_contours(m, .5):
        if len(c) < 6: continue
        q = Polygon([(x0 + (p[1] - 1.5) / s, y0 + (p[0] - 1.5) / s) for p in c]).buffer(0)
        if q.area > least: P.append(q)
    P.sort(key=lambda q: -q.area); g = Polygon()
    for q in P: g = g.symmetric_difference(q)
    return g.simplify(simp).buffer(0)


def draw(b, view, box, S, tint, s=3., calm=False, weight=1., gap=1.):
    """the figure as strokes: S is the pen module, tint(shape, colour) records paint. Returns the solid shape and its light"""
    I, D, T, N = trace(b, view, box, s); x0, y0 = box[:2]; col = [g[0] for g in b.g]; H, W = I.shape
    T = nd.gaussian_filter(np.where(I >= 0, T, 1), .6); solid = polys(I >= 0, s, x0, y0)
    dk = np.array([g[2] for g in b.g] + [1.]); tone = np.where(I >= 0, T * dk[I], 1.)
    S.mask(solid, .3)
    for c in dict.fromkeys(col):
        m = np.isin(I, [i for i, g in enumerate(col) if g == c])
        if m.sum() > 12: tint(polys(m, s, x0, y0, 2.5), c)
    # contours: only where a form really ends, heavier where the drop behind it is deep
    r = 2; pad = lambda A, v: np.pad(A, r + 2, constant_values=v); Ip, Dp = pad(I, -1), pad(D, 1e3); Np = np.pad(N, ((r + 2,) * 2, (r + 2,) * 2, (0, 0)))
    for g in range(len(col)):
        m = Ip == g
        if m.sum() < 14: continue
        F = nd.gaussian_filter(m.astype(float), .9)
        for c in measure.find_contours(F, .5):
            if len(c) < 9: continue
            c = c.copy(); k = max(1, int(1.2 * s)); cl = np.vstack([c[-k - 1:-1], c, c[1:k + 1]]) if np.allclose(c[0], c[-1]) else c
            t = np.gradient(nd.gaussian_filter1d(c, 2, axis=0, mode='wrap'), axis=0); t /= np.linalg.norm(t, axis=1)[:, None] + 1e-9; n = np.stack([-t[:, 1], t[:, 0]], 1)
            q = lambda A, d: A[np.clip((c[:, 0] + n[:, 0] * d).round().astype(int), 0, A.shape[0] - 1), np.clip((c[:, 1] + n[:, 1] * d).round().astype(int), 0, A.shape[1] - 1)]
            a, e = q(F, r), q(F, -r); sg = np.where(a > e, 1, -1); pick = lambda A: (np.where(sg > 0, q(A, r), q(A, -r)), np.where(sg > 0, q(A, -r), q(A, r))) if A.ndim == 2 else (np.where((sg > 0)[:, None], q(A, r), q(A, -r)), np.where((sg > 0)[:, None], q(A, -r), q(A, r)))
            di, do = pick(Dp); ii, io = pick(Ip); ni, no = pick(Np); other = np.array([col[v] if v >= 0 else '' for v in io])
            jump = do - di; front = (jump > .012) | ((np.abs(jump) <= .012) & (io < g)); strong = (jump > .03) | (other != col[g]) | ((ni * no).sum(1) < .35); on = front & strong
            on = nd.binary_closing(on, iterations=3) if len(on) > 12 else on
            if on.all(): runs = [np.arange(len(c))]
            else:
                st = int(np.argmin(on)); idx = np.roll(np.arange(len(c)), -st); runs = []; cur = []
                for i in idx:
                    if on[i]: cur.append(i)
                    elif cur: runs.append(cur); cur = []
                if cur: runs.append(cur)
            for R in runs:
                if len(R) < 2.2 * s: continue
                p = c[R]; p = np.stack([nd.gaussian_filter1d(p[:, 0], .8, mode='nearest'), nd.gaussian_filter1d(p[:, 1], .8, mode='nearest')], 1); j = np.median(jump[R]); w = (1.05 + min(.95, j * 2.2)) * b.g[g][3] * weight
                pts = [(x0 + (v[1] - r - 1.5) / s, y0 + (v[0] - r - 1.5) / s) for v in p[::2]] + [(x0 + (p[-1][1] - r - 1.5) / s, y0 + (p[-1][0] - r - 1.5) / s)]
                S.add(planes(pts, .4 if calm else .75), w, 0)
    # hatching: the darker the form, the closer and the more crossed
    lines = steady if calm else lambda g, a, q, w: S.hatch(g, a, q, w, 2, 1.5, .3)
    # pencil shading in flat planes: a light pass, a closer one, then crossed; skin keeps to the first two so faces stay readable
    skin = np.isin(I, [i for i, g in enumerate(col) if g == '#e8b48e']); tone = np.where(skin, np.maximum(tone, .36), tone)
    for lim, ang, q, w in ((.68, 52, 4.6, .7), (.5, 52, 3., .9), (.34, 64, 2.4, 1.05), (.2, 118, 2.7, 1.1)):
        m = nd.binary_opening((tone < lim) & (I >= 0), iterations=1)
        if m.sum() > 20: lines(polys(m, s, x0, y0, 4, 1.1, .8), ang, q * gap, w * weight)
    # thin things: ropes, spokes, chains, hidden where the body is nearer
    for pts, w in b.wires:
        run = []
        for a, e in zip(pts, pts[1:]):
            n = max(2, int(math.dist(a, e) * 60))
            for i in range(n + 1):
                x, y, z = [a[k] + (e[k] - a[k]) * i / n for k in range(3)]; X, Y = view.cx + x * view.f / z, view.hy - (y - EYE) * view.f / z; u, v = int((X - x0) * s), int((Y - y0) * s)
                if 0 <= u < W and 0 <= v < H and D[v, u] < z - .02:
                    if len(run) > 1: S.add(run, w, 1)
                    run = []
                else: run.append((X, Y))
        if len(run) > 1: S.add(run, w, 1)
    return solid, (I, tone)


def planes(p, k):
    """turn a smooth edge into the few straight-ish strokes a hand would put down"""
    if len(p) < 4: return p
    if math.dist(p[0], p[-1]) < 1: h = len(p) // 2; return planes(p[:h + 1], k)[:-1] + planes(p[h:], k)
    return list(LineString(p).simplify(k).coords)


def steady(g, ang, gap, w):
    """hatching that stays put from one drawing to the next, for things that move"""
    import street as S
    t = math.radians(ang); c, s = math.cos(t), -math.sin(t)
    if g.is_empty: return
    X0, Y0, X1, Y1 = g.bounds; lo = min(-s * x + c * y for x in (X0, X1) for y in (Y0, Y1)); hi = max(-s * x + c * y for x in (X0, X1) for y in (Y0, Y1))
    for i in range(int(lo // gap), int(hi // gap) + 1):
        y = (i + .32 * math.sin(i * 12.9)) * gap; l = LineString([(-s * y - c * 2000, c * y - s * 2000), (-s * y + c * 2000, c * y + s * 2000)]).intersection(g)
        for q in getattr(l, 'geoms', [l]):
            if q.geom_type == 'LineString' and q.length > 2: S.add(list(q.coords), w, 2)
