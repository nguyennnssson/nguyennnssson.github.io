"""Real bodies for the sketch. A posed anatomical body wears simulated clothes in a small 3D scene together with the
furniture; what the pen draws are only the lines an artist would: outlines, overlaps, folds, a few marks for the face.
So a leg that is under a table is behind it, and somebody who sits rests on the seat.

Person space is in metres: x to their left, y up, z forward. Page space is the usual sketch page."""
import hashlib, math, os, pickle
import numpy as np
import numba as nb
from scipy import ndimage as nd
from scipy.spatial import ConvexHull, cKDTree
from skimage.measure import find_contours
from skimage.morphology import skeletonize, remove_small_objects
from pen import *

B = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'body', 'body.npz')); BONES = [str(b) for b in B['names']]; ID = {b: i for i, b in enumerate(BONES)}; PARENT = B['parent']; GROUP = B['G']; FACE = B['F']
WI, WW = B['wi'].astype(int), B['ww'].astype(float)
un = lambda a: np.asarray(a, float) / max(np.linalg.norm(a), 1e-9)


def axis(a, t):
    a = un(a); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K
def Rx(t): return axis((1, 0, 0), t)                # positive: nod / lean forward
def Ry(t): return axis((0, 1, 0), t)                # positive: turn to their left
def Rz(t): return axis((0, 0, 1), t)                # positive: tilt towards their right
def rotvec(R):
    c = np.clip((np.trace(R) - 1) / 2, -1, 1); t = math.acos(c)
    if t < 1e-6: return np.array([0, 1., 0]), 0.
    if t > 3.1: w, v = np.linalg.eigh((R + R.T) / 2); return v[:, 2], t
    return np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]]) / (2 * math.sin(t)), t
def slerp(P, Q, k): a, t = rotvec(Q @ P.T); return axis(a, t * k) @ P
def frame(d, n): d = un(d); n = un(np.asarray(n, float) - d * np.dot(n, d)); return np.stack([d, n, np.cross(d, n)], 1)
def twist(R, d): a, t = rotvec(R); q = np.array([math.cos(t / 2), *(a * math.sin(t / 2))]); p = np.dot(q[1:], d); return 2 * math.atan2(p, q[0])


class Rig:
    """one body shape at rest"""
    def __init__(s, kind='male_young', height=1.7, child=0):
        V = B['V'] + B['T_' + kind]; b = V[:13380]; k = height / (b[:, 1].max() - b[:, 1].min()); V = (V - [0, b[:, 1].min(), 0]) * k; s.V = V; s.H = V[B['jh']].mean(1); s.T = V[B['jt']].mean(1); h = lambda n: s.H[ID[n]]; s.h = h
        s.sex = kind.split('_')[0]; s.kind = kind
        t = GROUP == 'helper-tights'; F = FACE[t]; u = np.unique(F); q = cKDTree(V[:13380]).query(V[u])[1]; s.tv = u; s.tq = q; m = np.full(len(V), -1); m[u] = np.arange(len(u)); s.tf = m[F]; s.bf = FACE[GROUP == 'body']
        s.eyes = [np.unique(FACE[GROUP == g]) for g in ('helper-r-eye', 'helper-l-eye')]
        # a little more nose, lip and chin than life, so a profile still reads when the head is thumbnail size
        e = (V[s.eyes[0]].mean(0) + V[s.eyes[1]].mean(0)) / 2; b = V[:13380]; es = abs(V[s.eyes[0]][:, 0].mean()) / .0315; x, y = b[:, 0] / es, (b[:, 1] - e[1]) / es; fr = b[:, 2] > e[2] - .02; g = lambda y0, sx, sy, d: d * es * np.exp(-(x / sx) ** 2 - ((y - y0) / sy) ** 2) * fr
        b[:, 2] += g(-.034, .012, .014, .0045) + g(-.072, .018, .009, .003) - g(-.088, .02, .006, .0025) + g(-.108, .022, .012, .0045) - g(-.004, .010, .010, .0035); b[:, 1] += g(-.040, .012, .010, .0015)


def solve(a, b, l1, l2, pole):
    """where the middle joint goes between a and b"""
    d = b - a; L = np.linalg.norm(d); L2 = min(L, (l1 + l2) * .9985); d = d / L; x = (L2 ** 2 + l1 ** 2 - l2 ** 2) / (2 * L2); y = math.sqrt(max(l1 ** 2 - x * x, 0)); p = np.asarray(pole, float); p = un(p - d * np.dot(p, d)); return a + d * x + p * y, a + d * L2


class Pose:
    """hip: where the pelvis is. lean/turn/tilt for pelvis, chest and head. Hands and feet are given as places, the joints follow."""
    def __init__(s, hip, pelvis=(0, 0, 0), chest=(0, 0, 0), head=(0, 0, 0), foot=None, hand=None, knee=((0, .3, 1), (0, .3, 1)), elbow=((-.5, -1, -.6), (.5, -1, -.6)), toes=((0, 0), (0, 0)), grip=((None, None, .35), (None, None, .35)), shrug=(0, 0), fingers=None, thumb=1.):
        s.__dict__.update(locals()); s.E = lambda a: Ry(a[1]) @ Rx(a[0]) @ Rz(a[2])


def fk(r, W, hip):
    P = np.zeros((len(BONES), 3)); base = (r.h('upperleg01.L') + r.h('upperleg01.R')) / 2
    for i in range(len(BONES)):
        p = PARENT[i]
        P[i] = hip + W[i] @ (r.H[i] - base) if p < 0 else P[p] + W[p] @ (r.H[i] - r.H[p])
    return P


def pose(r, p):
    """world rotation of every bone, joints, for a rig in a pose"""
    n = len(BONES); W = [None] * n; hip = np.array(p.hip, float); Rp, Rc, Rh = p.E(p.pelvis), p.E(p.chest), p.E(p.head); own = {'root': Rp, 'head': Rh}
    for i, b in enumerate(('spine05', 'spine04', 'spine03', 'spine02', 'spine01')): own[b] = slerp(Rp, Rc, (.1, .35, .65, .9, 1)[i])
    for i in (1, 2, 3): own[f'neck0{i}'] = slerp(Rc, Rh, (.25, .5, .75)[i - 1])
    for i, s in enumerate('RL'): sg = -1 if s == 'R' else 1; own['clavicle.' + s] = Rz(sg * p.shrug[i]) @ Rc; own['shoulder01.' + s] = Rz(sg * p.shrug[i] * 1.3) @ Rc
    def fill():
        for i in range(n): W[i] = own.get(BONES[i], W[PARENT[i]] if PARENT[i] >= 0 else np.eye(3))
        return fk(r, W, hip)
    P = fill()
    for i, s in enumerate('RL'):
        if p.foot and p.foot[i] is not None:
            a, k, f = (r.h(b + s) for b in ('upperleg01.', 'lowerleg01.', 'foot.')); l1, l2 = np.linalg.norm(k - a), np.linalg.norm(f - k); A = P[ID['upperleg01.' + s]]; K, An = solve(A, np.array(p.foot[i], float), l1, l2, p.knee[i])
            hinge = np.cross(K - A, An - K); pole = np.cross(np.asarray(p.knee[i], float), An - A); hinge = un(hinge) * min(1, np.linalg.norm(hinge) * 60) + un(pole) * -.02; hinge = hinge if np.dot(hinge, np.cross(An - A, p.knee[i])) < 0 else -hinge; x = np.array([1., 0, 0])
            own['upperleg01.' + s] = own['upperleg02.' + s] = frame(K - A, hinge) @ frame(k - a, x).T; own['lowerleg01.' + s] = own['lowerleg02.' + s] = frame(An - K, hinge) @ frame(f - k, x).T; own['foot.' + s] = Ry(p.toes[i][1]) @ Rx(p.toes[i][0])
        if p.hand and p.hand[i] is not None:
            a, k, f = (r.h(b + s) for b in ('upperarm01.', 'lowerarm01.', 'wrist.')); l1, l2 = np.linalg.norm(k - a), np.linalg.norm(f - k); A = P[ID['upperarm01.' + s]]; K, Wr = solve(A, np.array(p.hand[i], float), l1, l2, p.elbow[i]); n0 = np.cross(k - a, f - k)
            hinge = np.cross(K - A, Wr - K); hinge = hinge if np.linalg.norm(hinge) > .004 else -np.cross(Wr - A, p.elbow[i]); Ru = frame(K - A, hinge) @ frame(k - a, n0).T; Rf = frame(Wr - K, hinge) @ frame(f - k, n0).T
            own['upperarm01.' + s] = Ru; own['upperarm02.' + s] = Ru; own['lowerarm01.' + s] = Rf; fd, pn, curl = p.grip[i]
            mid = r.h('finger3-1.' + s); f0 = un(mid - r.h('wrist.' + s)); ac = r.h('finger2-1.' + s) - r.h('finger5-1.' + s); m0 = un(np.cross(ac, f0)); m0 = m0 if m0[0] * (1 if s == 'R' else -1) > 0 else -m0
            Rh_ = Rf if fd is None else frame(fd, pn) @ frame(f0, m0).T; tw = twist(Rh_ @ Rf.T, un(Wr - K)); tw = (tw + math.pi) % (2 * math.pi) - math.pi; own['lowerarm02.' + s] = axis(Wr - K, tw * .5) @ Rf; own['wrist.' + s] = Rh_
            ax = np.cross(f0, m0)
            for j in range(2, 6):
                c = (p.fingers[i][j - 2] if p.fingers and p.fingers[i] else curl) * (1 + .08 * (j - 3)); R = Rh_
                for q in (1, 2, 3): R = R @ axis(ax, c * (1., 1.15, .7)[q - 1]); own[f'finger{j}-{q}.{s}'] = R
            R = Rh_
            for q in (1, 2, 3): R = R @ axis(ax, curl * p.thumb * (.1, .3, .45)[q - 1]) @ axis(f0, (-1 if s == 'R' else 1) * curl * (.35, .1, 0)[q - 1]); own[f'finger1-{q}.{s}'] = R
        P = fill()
    return np.array(W), P


def skin(r, W, P, V, wi, ww): return np.einsum('vk,vkij,vkj->vi', ww, W[wi], V[:, None] - r.H[wi]) + np.einsum('vk,vki->vi', ww, P[wi])


# ------------------------------------------------------------------ cloth
def tri(F): F = np.asarray(F); return F if F.shape[1] == 3 else np.concatenate([F[:, [0, 1, 2]], F[:, [0, 2, 3]]])
def normals(V, F):
    n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); o = np.zeros_like(V)
    for i in range(3): np.add.at(o, F[:, i], n)
    return o / np.maximum(np.linalg.norm(o, axis=1, keepdims=True), 1e-12)
def divide(V, Q, X):
    """split every quad in four; X are per-vertex arrays to average along"""
    E = np.sort(np.concatenate([Q[:, [i, (i + 1) % 4]] for i in range(4)]), 1); U_, iv = np.unique(E, axis=0, return_inverse=True); iv = iv.reshape(4, -1).T; n, m = len(V), len(U_); mid = lambda A: np.concatenate([A, A[U_].mean(1), A[Q].mean(1)]); c = n + m + np.arange(len(Q)); return mid(V), np.concatenate([np.stack([Q[:, i], n + iv[:, i], c, n + iv[:, i - 1]], 1) for i in range(4)]), [mid(x) for x in X]


@nb.njit(cache=True)
def relax(X, E, L, S_, C, N, off, keep, it, g):
    for k in range(it):
        for e in range(len(E)):
            i, j = E[e]; dx = X[i, 0] - X[j, 0]; dy = X[i, 1] - X[j, 1]; dz = X[i, 2] - X[j, 2]; l = math.sqrt(dx * dx + dy * dy + dz * dz) + 1e-12; s = S_[e] * (l - L[e]) / l * .5
            X[i, 0] -= dx * s; X[i, 1] -= dy * s; X[i, 2] -= dz * s; X[j, 0] += dx * s; X[j, 1] += dy * s; X[j, 2] += dz * s
        for i in range(len(X)):
            if keep[i] > 0: continue
            X[i, 1] -= g
            d = (X[i, 0] - C[i, 0]) * N[i, 0] + (X[i, 1] - C[i, 1]) * N[i, 1] + (X[i, 2] - C[i, 2]) * N[i, 2]
            if d < off[i]: d = off[i] - d; X[i, 0] += N[i, 0] * d; X[i, 1] += N[i, 1] * d; X[i, 2] += N[i, 2] * d


def clip(V, F, f, X=()):
    """keep the part of a triangle mesh where f > 0, cut clean along f = 0"""
    V, F = np.asarray(V, float), np.asarray(F); X = [np.asarray(x, float) for x in X]; n = len(V); cut = {}; nV = []; o = []
    def mid(a, b):
        k = (min(a, b), max(a, b))
        if k not in cut: cut[k] = n + len(nV); nV.append((k[0], k[1], f[k[0]] / (f[k[0]] - f[k[1]])))
        return cut[k]
    P = f > 0; c = P[F].sum(1); o += F[c == 3].tolist()
    for t in F[(c == 1) | (c == 2)]:
        i = [j for j in range(3) if P[t[j]] == (P[t].sum() == 1)][0]; a, b, d = t[i], t[(i + 1) % 3], t[(i + 2) % 3]; p, q = mid(a, b), mid(a, d)
        if P[a]: o.append([a, p, q])
        else: o += [[p, b, d], [p, d, q]]
    if nV: i, j, t = np.array([v[0] for v in nV]), np.array([v[1] for v in nV]), np.array([v[2] for v in nV]); g = lambda A: np.concatenate([A, A[i] + (A[j] - A[i]) * (t[:, None] if A.ndim > 1 else t)])
    else: g = lambda A: A
    V, X = g(V), [g(x) for x in X]; o = np.array(o); u = np.unique(o); m = np.full(len(V), -1); m[u] = np.arange(len(u)); return V[u], m[o], [x[u] for x in X]


ARMS = [i for i, b in enumerate(BONES) if b.split('.')[0].startswith(('upperarm', 'lowerarm', 'wrist', 'finger', 'metacarpal'))]


def garment(r, kind, sleeve=.45, leg=.96, loose=1., hem=0., neckline=0.):
    """cut a shirt or trousers out of the body's own shape and let it out a little. sleeve: 0 shoulder, .5 elbow, 1 wrist. leg: .5 knee, 1 ankle"""
    V, F, q, h = r.V[r.tv], r.tf, r.tq, r.h; w = np.zeros((len(V), len(BONES)))
    for k in range(WI.shape[1]): w[np.arange(len(V)), WI[q, k]] += WW[q, k]
    V, F, (w,) = divide(V, F, [w]); F = tri(F); arm = w[:, ARMS].sum(1); y = V[:, 1]; t = np.zeros(len(V)); waist, neck, knee, ank, top = h('spine05')[1], h('neck01'), h('lowerleg01.L')[1], h('foot.L')[1], h('upperleg01.L')[1]
    for s in 'RL':
        a, k, e = h('upperarm01.' + s), h('lowerarm01.' + s), h('wrist.' + s); m = V[:, 0] * a[0] > 0; u = ((V - a) @ (k - a)) / ((k - a) @ (k - a)); l = ((V - k) @ (e - k)) / ((e - k) @ (e - k)); t = np.where(m, np.where((u < 1) & (l < .15), u * .5, .5 + .5 * np.maximum(l, 0)), t)
    N = normals(V, F)
    for _ in range(4): N = nsmooth(N, F)
    if kind == 'top':
        f = np.minimum(neck[1] + .02 - neckline + (neck[2] - V[:, 2]) * .42 - y, np.where(arm > .3, sleeve - t, np.where((np.abs(V[:, 0]) > abs(h('upperarm01.L')[0]) + .035) & (y < waist + .1), -1, y - (waist - .085 - hem))))
        o = .008 + .008 * np.clip((neck[1] - .12 - y) / .2, 0, 1) + .008 * np.clip((waist + .12 - y) / .2, 0, 1) + .012 * np.clip(t / .3, 0, 1) * (arm > .3); o = np.where((y > neck[1] - .05) & (arm < .3), .005, o)
    else:
        cutY = ank + .012 + (knee - ank) * (1 - leg) * 2 if leg >= .5 else knee + (top - knee) * (.5 - leg) * 2; f = np.where(arm > .3, -1, np.minimum(waist + .03 - y, y - cutY)); o = .006 + .012 * np.clip((top - .06 - y) / .3, 0, 1) + (.012 if leg < .6 else .003) * np.clip((top - .2 - y) / .2, 0, 1)
    V, F, (w, o) = clip(V + N * (o * loose)[:, None], F, f, [w, o * loose]); return dict(kind=kind, V=V, F=F, w=w, o=o)


def nsmooth(N, F):
    o = N.copy()
    for i in range(3): np.add.at(o, F[:, i], N[F[:, (i + 1) % 3]])
    return o / np.maximum(np.linalg.norm(o, axis=1, keepdims=True), 1e-9)


class Cloth:
    def __init__(s, r, G, slack):
        s.G = G; F = s.F = G['F']; X = s.X = G['V'].copy(); s.low = G['kind'] == 'low'; s.wi = np.argsort(-G['w'], 1)[:, :6]; s.ww = np.take_along_axis(G['w'], s.wi, 1); s.ww /= s.ww.sum(1, keepdims=True)
        E = np.unique(np.sort(np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), 1), axis=0); L = np.linalg.norm(X[E[:, 0]] - X[E[:, 1]], axis=1) * slack; e, bn = {}, []
        for f in F.tolist():
            for i in range(3): a, b, c = f[i], f[(i + 1) % 3], f[(i + 2) % 3]; k = (min(a, b), max(a, b)); (bn.append((e[k], c)) if k in e else e.__setitem__(k, c))
        bn = np.array(bn); LB = np.linalg.norm(X[bn[:, 0]] - X[bn[:, 1]], axis=1) * (slack * .5 + .5); s.E = np.concatenate([E, bn]); s.L = np.concatenate([L, LB]); s.S = np.concatenate([np.full(len(E), .9), np.full(len(bn), .16)]); o = np.random.default_rng(3).permutation(len(s.E)); s.E, s.L, s.S = s.E[o], s.L[o], s.S[o]
        y = X[:, 1]; s.pin = (y > np.percentile(y, 97) if s.low else y > r.h('neck01')[1] - .035).astype('i4'); s.prev = None
    def step(s, r, W, P, tree, bv, bn, it, seat, n):
        now = skin(r, W, P, s.G['V'], s.wi, s.ww); s.X += now - (s.prev if s.prev is not None else now); s.prev = now; off = np.full(len(s.X), .005 if s.low else .0045)
        for _ in range(it):
            j = tree.query(s.X)[1]; relax(s.X, s.E, s.L, s.S, bv[j], bn[j], off, s.pin, n, .0002); s.X[s.pin > 0] = now[s.pin > 0]
            if seat: m = (s.X[:, 1] < seat[0] + .004) & (s.X[:, 1] > seat[0] - .16) & (s.X[:, 2] < seat[1]); s.X[m, 1] = seat[0] + .004


def dress(r, Gs, p, **k):
    d = {a: v for a, v in p.__dict__.items() if a not in ('E', 's')}; h = hashlib.md5(repr((d, k, r.V[::97].round(5).tolist(), [(g['kind'], len(g['V']), g['V'][::53].round(5).tolist()) for g in Gs], 4)).encode()).hexdigest(); c = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.cache'); f = f'{c}/{h}'; os.makedirs(c, exist_ok=True)
    if os.path.exists(f): return pickle.load(open(f, 'rb'))
    o = dress_(r, Gs, p, **k); pickle.dump(o, open(f, 'wb')); return o


def dress_(r, Gs, p, steps=12, slack=1.022, seat=None):
    """walk the body from standing to the pose and let the clothes follow, sag and fold; the shirt lies over the trousers"""
    base = (r.h('upperleg01.L') + r.h('upperleg01.R')) / 2; W1, P1 = pose(r, p); n = len(BONES); bt = tri(r.bf); V0 = r.V[:13380]; Cs = [Cloth(r, g, slack) for g in sorted(Gs, key=lambda g: g['kind'])]
    for st in range(0, steps + 7):
        k = min(1, st / steps); k = k * k * (3 - 2 * k); W = np.array([slerp(np.eye(3), W1[i], k) for i in range(n)]); P = fk(r, W, base + (np.array(p.hip) - base) * k); bv = skin(r, W, P, V0, WI[:13380], WW[:13380]); bn = normals(bv, bt)
        for c in Cs: c.step(r, W, P, cKDTree(bv), bv, bn, 3 if st < steps else 5, seat if k >= 1 else None, 8); bv = np.concatenate([bv, c.X]); bn = np.concatenate([bn, nsmooth(normals(c.X, c.F), c.F)])
    return [(c.X, c.F, TOP_ if not c.low else LOW_) for c in Cs]


# ------------------------------------------------------------------ scene and camera
SKIN_, TOP_, LOW_, HAIR_, SHOE_, HAT_, PROP_ = range(1, 8)


@nb.njit(cache=True)
def raster(P, F, ids, Z, I, T, N, Nz):
    h, w = Z.shape
    for f in range(len(F)):
        a, b, c = F[f]; x0, y0, x1, y1, x2, y2 = P[a, 0], P[a, 1], P[b, 0], P[b, 1], P[c, 0], P[c, 1]; D = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if abs(D) < 1e-9: continue
        X0 = max(0, int(min(x0, x1, x2))); X1 = min(w - 1, int(max(x0, x1, x2)) + 1); Y0 = max(0, int(min(y0, y1, y2))); Y1 = min(h - 1, int(max(y0, y1, y2)) + 1)
        for y in range(Y0, Y1 + 1):
            for x in range(X0, X1 + 1):
                u = ((x - x0) * (y2 - y0) - (x2 - x0) * (y - y0)) / D; v = ((x1 - x0) * (y - y0) - (x - x0) * (y1 - y0)) / D; t = 1 - u - v
                if u < -1e-6 or v < -1e-6 or t < -1e-6: continue
                z = t * P[a, 2] + u * P[b, 2] + v * P[c, 2]
                if z < Z[y, x]:
                    Z[y, x] = z; I[y, x] = ids[f]; T[y, x] = f
                    for k in range(3): Nz[y, x, k] = t * N[a, k] + u * N[b, k] + v * N[c, k]


class Cam:
    """yaw 0 looks at a person from their right side, so they face the right of the page; yaw>0 swings round to their front"""
    def __init__(s, x, y, k, yaw=0, pitch=0, at=(0, 0, 0), dist=None):
        s.x, s.y, s.k, s.at, s.d = x, y, k, np.array(at, float), dist; f = np.array([math.cos(pitch) * math.cos(yaw), -math.sin(pitch), -math.cos(pitch) * math.sin(yaw)]); right = np.array([math.sin(yaw), 0, math.cos(yaw)]); s.f = f; s.r = right; s.u = np.cross(right, f) if np.cross(right, f)[1] > 0 else -np.cross(right, f)
    def __call__(s, V):
        q = np.asarray(V, float) - s.at; a, b, c = q @ s.r, q @ s.u, q @ s.f
        if s.d: m = s.d / (s.d + c); a, b = a * m, b * m
        return np.stack([s.x + a * s.k, s.y - b * s.k, c * s.k], -1)


class Scene:
    def __init__(s, cam, drop=None): s.cam = cam; s.drop = drop; s.parts = []; s.lines = []; s.face = []; s.people = 0; s.hair = []
    def mesh(s, V, F, cls, who=0, side=0):
        if s.drop and cls != PROP_: F = np.asarray(F); F = F[~s.drop(np.asarray(V)[F].mean(1))]
        s.parts.append((np.asarray(V, float), np.asarray(F), cls, who, side))

    # -- furniture: solids that hide things, plus the pen lines that describe them
    def line(s, *p, w=1.7, over=3, again=0, curved=False, who=99): s.lines.append((np.array(p, float), w, over, again, curved))
    def slab(s, c, size, w=1.7, R=None, over=3, again=0, tag=None, lines=True, taper=1.):
        """a box, centred at c"""
        q = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]) * np.array(size) / 2; q[:, [0, 2]] *= np.where(q[:, 1:2] > 0, taper, 1); q = (q if R is None else q @ np.asarray(R).T) + c
        fs = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]; s.solid += 1; F = []
        cen = q.mean(0)
        for f in fs: a = q[list(f)]; n = np.cross(a[1] - a[0], a[2] - a[0]); F.append(f if n @ (a.mean(0) - cen) > 0 else f[::-1])
        s.mesh(q, tri(F), PROP_, 100 + s.solid, tag or 0)
        if lines:
            view = lambda f: np.cross(q[f[1]] - q[f[0]], q[f[2]] - q[f[0]]) @ s.cam.f < 0; E = {}
            for f in F:
                if view(f): [E.setdefault(tuple(sorted((f[i], f[(i + 1) % 4]))), 0) for i in range(4)]
            for a, b in E: s.line(q[a], q[b], w=w, over=over, again=again)
        return q
    solid = 0
    def lathe(s, prof, at=(0, 0, 0), R=None, w=1.6, cls=PROP_, who=None, n=36, rims=(), side=0, tag=0, outline=True):
        """turn a profile [(radius, height)] round an axis: cups, bowls, hats, pipes"""
        prof = np.array(prof, float); a = np.linspace(0, 2 * math.pi, n, endpoint=False); V = np.stack([np.outer(prof[:, 0], np.cos(a)), np.repeat(prof[:, 1:2], n, 1), np.outer(prof[:, 0], np.sin(a))], -1).reshape(-1, 3); V = (V if R is None else V @ np.asarray(R).T) + at; m = len(prof); F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(m - 1) for j in range(n)]; s.solid += 1; w_ = 100 + s.solid if who is None else who; s.mesh(V, tri(np.array(F)), cls, w_, tag or side); V = V.reshape(m, n, 3)
        for i in rims: s.line(*[V[i, j % n] for j in range(n + 1)], w=w * .85, over=0, curved=True)
        if outline and cls == PROP_: s.outline = getattr(s, 'outline', set()) | {w_}
        return V

    # -- people
    def person(s, r, p, at=(0, 0, 0), yaw=0, top=None, low=None, hair='short', shoe='shoe', skip=(), face=True, look=0, seat=None, mouth=0):
        s.people += 1; who = s.people; T_ = lambda V: V @ Ry(yaw).T + np.array(at, float); W, P = pose(r, p); b = skin(r, W, P, r.V[:13380], WI[:13380], WW[:13380]); hd = ID['head']; F = tri(r.bf); f0 = r.V[:13380][F].mean(1); Rh, Ph = W[hd], P[hd]; H = lambda V: T_((np.asarray(V, float) - r.H[hd]) @ Rh.T + Ph)
        side = np.where(f0[:, 0] < 0, 1, 2); foot = f0[:, 1] < r.h('foot.L')[1] + .012; f1 = F[~foot] if shoe == 'shoe' else F; s.mesh(T_(b), f1, SKIN_, who)
        for X, Fc, c in dress(r, [g for g in (top, low) if g is not None], p, seat=seat): s.mesh(T_(X), Fc, c, who)
        # shoes: the foot rounded off, on a flat sole
        for sd in 'RL':
            m = (r.V[:13380, 1] < r.h('foot.L')[1] + .02) & ((r.V[:13380, 0] < 0) == (sd == 'R')); q = r.V[:13380][m]; fz = r.h('foot.' + sd); 
            f_ = lambda V: T_((np.asarray(V) - fz) @ W[ID['foot.' + sd]].T + P[ID['foot.' + sd]])
            if shoe == 'shoe':
                n0 = normals(r.V[:13380], F); ft = F[m[F].all(1)]; s.mesh(f_(r.V[:13380] + n0 * .008), ft, SHOE_, who, 1 if sd == 'R' else 2); lo = q[q[:, 1] < .05]; lo = lo + un_rows((lo - lo.mean(0)) * [1, 0, 1]) * .008; tz = lo[:, 2].max(); up = lo.copy(); up[:, 1] = np.minimum(up[:, 1], .05) * np.clip((tz - up[:, 2]) / .05, .5, 1) + .008; lo = np.concatenate([up, lo * [1, 0, 1] + [0, -.006, 0]]); hu = ConvexHull(lo); Fh = hu.simplices; nn = np.cross(lo[Fh[:, 1]] - lo[Fh[:, 0]], lo[Fh[:, 2]] - lo[Fh[:, 0]]); fl = np.einsum('ij,ij->i', nn, lo[Fh[:, 0]] - lo.mean(0)) < 0; Fh[fl] = Fh[fl][:, ::-1]; s.mesh(f_(lo), Fh, SHOE_, who, 1 if sd == 'R' else 2)
                h2 = ConvexHull(lo[:, [0, 2]]); rg = lo[h2.vertices] * [1, 0, 1] + [0, .01, 0]; rg = np.concatenate([rg, rg[:1]]); s.lines.append((f_(rg), 1.05, 0, 0, True))
            elif shoe == 'slipper':
                f_ = lambda V: T_((np.asarray(V) - fz) @ W[ID['foot.' + sd]].T + P[ID['foot.' + sd]]); lo = q[q[:, 1] < .05]; h2 = ConvexHull(lo[:, [0, 2]]); rg = lo[h2.vertices]; rg = np.stack([rg[:, 0], rg[:, 1] * 0, rg[:, 2]], 1); c = rg.mean(0); rg = c + (rg - c) * 1.07; k = len(rg); Vs = np.concatenate([rg + [0, .006, 0], rg - [0, .016, 0]]); Fs = [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)]; s.mesh(f_(Vs), np.concatenate([tri(np.array(Fs)), [(0, i, i + 1) for i in range(1, k - 1)]]), SHOE_, who, 1 if sd == 'R' else 2)
                tz = q[:, 2].max(); cx = q[:, 0].mean()
                s.lines.append((f_(np.array([[cx - .042, .012, tz - .11], [cx - .02, .05, tz - .085], [cx + (.012 if sd == 'R' else -.012), .036, tz - .055], [cx + .02, .05, tz - .085], [cx + .042, .012, tz - .11]])), 2.6, 0, 0, True))
        s.palms = getattr(s, 'palms', []) + [T_(P[ID['finger3-1.' + i]][None])[0] for i in 'RL']
        s.head(r, H, Rh @ np.eye(3), who, hair, face, T_, Rh, yaw, look, mouth); return dict(H=H, W=W, P=T_(P), T=T_, R=Ry(yaw), who=who, body=T_(b))

    def head(s, r, H, _, who, hair, face, T_, Rh, yaw, look, mouth):
        V = r.V[:13380]; F = tri(r.bf); N = normals(V, F); eye = [r.V[e].mean(0) for e in r.eyes]; ec = (eye[0] + eye[1]) / 2; hc = r.H[ID['head']]; top = V[:, 1].max(); face_z = V[(np.abs(V[:, 0]) < .02) & (V[:, 1] > ec[1] - .08)][:, 2].max(); back = V[(np.abs(V[:, 0]) < .02) & (V[:, 1] > ec[1])][:, 2].min(); u = (V[:, 2] - back) / (face_z - back); v = V[:, 1] - ec[1]; ax = np.abs(V[:, 0]); R = T_(Rh.T * 0 + 0) if 0 else Ry(yaw) @ Rh
        # where hair grows: forehead line, in front of the ears, nape
        hl = np.interp(u, [0, .28, .43, .5, .58, .66, .78, .86, 1.2], [-.075, -.06, -.03, .0, .02, .038, .058, .07, .078] if hair != 'long' else [-.09, -.075, -.055, -.01, .02, .04, .06, .068, .08]); ear = (ax > ax[(v > -.02) & (v < .02)].max() - .017) & (np.abs(v + .012) < .045)
        wide = ax[(v > -.02) & (v < .06)].max()
        if hair:
            fe = np.where(ear, -.01, v - hl) + .004 * np.sin(V[:, 0] * 260 + V[:, 2] * 190) * (hair in ('short', 'old')); X, f, (n, v, hl, u) = clip(V, F, np.where(v < -.12, -1, fe), [N, v, hl, u]); q = slice(None)
            for _ in range(6): n = nsmooth(n, f)
            d = np.clip((v[q] - hl[q]) / .035, 0, 1); th = {'short': .019, 'crop': .008, 'long': .02, 'bun': .013, 'tail': .013, 'old': .012}[hair]; a = np.arctan2(X[:, 0], X[:, 2] - (face_z + back) / 2); tuft = 1 + .22 * np.sin(a * 9 + 1) * (hair == 'short') + .15 * np.sin(a * 17); vol = th * (.35 + .65 * d) * tuft * (1 + .6 * np.clip((v[q] - .05) / .05, 0, 1)); X += n * vol[:, None]
            if hair == 'short': X[:, 2] += .012 * np.clip((v[q] - .04) / .03, 0, 1) * np.clip((u[q] - .7) / .2, 0, 1)
            s.mesh(H(X), f, HAIR_, who); c = np.array([0, ec[1] + .02, (face_z * .45 + back * .55)])
            if hair == 'bun': s.ball(H([0, ec[1] + .045, back - .022]), (.042, .038, .036), R, HAIR_, who)
            if hair in ('tail', 'long'): 
                pts = [[0, ec[1] + .055, back + .0], [0, ec[1] + .03, back - .035], [0, ec[1] - .05, back - .045], [0, ec[1] - .15, back - .028], [0, ec[1] - .22, back - .012]] if hair == 'tail' else None
                if pts: s.tube(H(np.array(curve3(pts))), lambda t: .012 + .02 * math.sin(math.pi * min(1, t * 1.15) ** .7) if t < .97 else .006, HAIR_, who)
                else:
                    A = np.linspace(-2.25, 2.25, 25); rows = []; w0 = wide + .008
                    for j in range(7): yy = ec[1] + .03 - j * .032; rad = 1.02 + .07 * math.sin(j * .55); rows.append([[math.sin(t) * w0 * -rad, yy + .006 * math.sin(t * 5 + j), (face_z + back) / 2 - .008 - math.cos(t) * ((face_z - back) / 2 + .016) * rad] for t in A])
                    G = np.array(rows).reshape(-1, 3); k = len(A); f = [(i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j) for i in range(6) for j in range(k - 1)]; s.mesh(H(G), tri(np.array(f)), HAIR_, who)
            s.hair.append((who, H, dict(crown=np.array([0, top - .012, back + (face_z - back) * .3]), ec=ec, back=back, face=face_z, kind=hair)))
        if face: s.marks(r, H, R, who, V, N, F, ec, eye, face_z, look, mouth)

    def marks(s, r, H, R, who, V, N, F, ec, eye, fz, look, mouth):
        """eyes, brow, nose, mouth, ear: read off the face itself, as few lines as possible"""
        fr = V[(V[:, 1] > ec[1] - .14) & (V[:, 1] < ec[1] + .09) & (V[:, 2] > fz - .11)]; t = cKDTree(fr[:, :2])
        def on(x, y, up=.0025):
            d, i = t.query([x, y], k=4); w = 1 / (d + 1e-4); z = (fr[i, 2] * w).sum() / w.sum(); return [x, y, z + up]
        ex = abs(eye[0][0]); L = []
        mz = fr[np.abs(fr[:, 0]) < .004]; o = mz[np.argsort(mz[:, 1])]; nose = o[np.argmax(o[:, 2])]
        for sg in (-1, 1):
            c = eye[0] if sg < 0 else eye[1]; e = lambda a, b: [c[0] + sg * a, c[1] + b]
            L.append((1.1, [on(*e(a, b), .004) for a, b in ((-.0165, -.003), (-.008, .004), (0, .0062), (.009, .0045), (.0175, -.0005))]))
            L.append((.7, [on(*e(a, b), .003) for a, b in ((.012, -.0045), (.002, -.0062), (-.007, -.0055))])) if s.cam.k > 230 else None
            L.append((1.0, [on(*e(a, b), .003) for a, b in ((-.018, .0195), (-.004, .0235), (.011, .0235), (.023, .0175))]))
            L.append((2.0, [on(*e(look * sg, b), .0045) for b in (.004, .001, -.002)]))
            L.append((1.1, [on(sg * a, nose[1] + b, .002) for a, b in ((.0165, .004), (.0175, -.003), (.012, -.0065), (.006, -.0065))]))
        ny = nose[1]; my = ny - .031
        L.append((1.35, [on(x, my + abs(x) * .11 * (1 if mouth >= 0 else -1) * 1 + (0.0012 if abs(x) < .003 else 0) - .001, .002) for x in (-.023, -.014, -.006, 0, .006, .014, .023)])); L.append((.8, [on(x, my - .0125 + abs(x) * .06, .002) for x in (-.009, 0, .009)]))
        for w, p in L: s.face.append((who, w, H(np.array(curve3(p, 4)))))

    def ball(s, c, rad, R, cls, who, side=0):
        a = np.linspace(0, 2 * math.pi, 24, endpoint=False); q = np.linspace(-math.pi / 2, math.pi / 2, 13); V = np.array([[math.cos(t) * math.cos(b) * rad[0], math.sin(t) * rad[1], math.cos(t) * math.sin(b) * rad[2]] for t in q for b in a]) @ np.asarray(R).T + c; F = [(i * 24 + j, i * 24 + (j + 1) % 24, (i + 1) * 24 + (j + 1) % 24, (i + 1) * 24 + j) for i in range(12) for j in range(24)]; s.mesh(V, tri(np.array(F)), cls, who, side)
    def tube(s, P, rad, cls=PROP_, who=None, n=16, side=0, outline=True):
        P = np.asarray(P, float); V = []; m = len(P); up = np.array([.31, .2, .93])
        for i in range(m): d = un(P[min(i + 1, m - 1)] - P[max(i - 1, 0)]); a = un(np.cross(d, up)); b = np.cross(d, a); q = rad(i / (m - 1)) if callable(rad) else rad; V += [P[i] + q * (math.cos(t) * a + math.sin(t) * b) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
        F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(m - 1) for j in range(n)]; T3 = np.concatenate([tri(np.array(F)), [(0, i, i + 1) for i in range(1, n - 1)], [((m - 1) * n, (m - 1) * n + i, (m - 1) * n + i + 1) for i in range(1, n - 1)]]); s.solid += 1; w = 100 + s.solid if who is None else who; s.mesh(np.array(V), T3, cls, w, side)
        if cls == PROP_ and outline: s.outline = getattr(s, 'outline', set()) | {w}
        return np.array(V).reshape(m, n, 3)

    # -- looking
    def render(s, box_=None, q=4):
        if box_ is None: a = np.concatenate([s.cam(V)[:, :2] for V, *_ in s.parts]); box_ = (*np.floor(a.min(0) - 5), *np.ceil(a.max(0) + 5))
        x0, y0, x1, y1 = box_; s.box = box_; s.q = q; w, h = int((x1 - x0) * q), int((y1 - y0) * q); s.Z = np.full((h, w), 1e9); s.I = np.zeros((h, w), 'i4'); T = np.zeros((h, w), 'i4'); s.N = np.zeros((h, w, 3)); s.key = {}
        for i, (V, F, cls, who, side) in enumerate(s.parts):
            P = s.cam(V); P = (P - [x0, y0, 0]) * [q, q, 1]; N = normals(V, F); vn = np.stack([N @ s.cam.r, N @ s.cam.u, -(N @ s.cam.f)], 1); s.key[i + 1] = (cls, who, side); raster(P, F.astype('i8'), np.full(len(F), i + 1), s.Z, s.I, T, vn, s.N)
        s.N /= np.maximum(np.linalg.norm(s.N, axis=2, keepdims=True), 1e-9); lut = np.zeros((len(s.parts) + 1, 3), 'i4')
        for i, k in s.key.items(): lut[i] = k
        s.cls, s.who, s.side = (lut[s.I][..., i] for i in range(3))
        # specks where one cloth pokes through another belong to whatever is round them
        lab, n = nd.label(np.isin(s.cls, (TOP_, LOW_)) * 1); bad = np.zeros(s.Z.shape, bool)
        for c in (TOP_, LOW_, SKIN_):
            lab, n = nd.label(s.cls == c); z = np.bincount(lab.ravel()); z[0] = 1 << 30; bad |= (z < (.034 * s.cam.k * q) ** 2)[lab] if c != SKIN_ else (z < (.012 * s.cam.k * q) ** 2)[lab]
        if bad.any():
            i = nd.distance_transform_edt(bad, return_distances=False, return_indices=True); far = np.abs(s.Z - s.Z[tuple(i)]) < .12 * s.cam.k; m = bad & far
            for A in (s.Z, s.cls, s.who, s.side, s.N): A[m] = A[i[0][m], i[1][m]]
        return s

    def sees(s, P, eps=.022):
        """which points of a 3D line are not hidden"""
        c = s.cam(P); x = np.round((c[:, 0] - s.box[0]) * s.q).astype(int); y = np.round((c[:, 1] - s.box[1]) * s.q).astype(int); ok = (x >= 0) & (y >= 0) & (x < s.Z.shape[1]) & (y < s.Z.shape[0]); z = np.full(len(c), 1e9)
        k = 1; zz = nd.maximum_filter(s.Z, 3) if not hasattr(s, 'Zm') else s.Zm; s.Zm = zz; z[ok] = zz[y[ok], x[ok]]; return c, c[:, 2] <= z + eps * s.cam.k


def un_rows(a): return a / np.maximum(np.linalg.norm(a, axis=1, keepdims=True), 1e-9)
def curve3(p, step=6):
    p = [np.asarray(a, float) for a in p]; p = [2 * p[0] - p[1], *p, 2 * p[-1] - p[-2]]; o = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1:i + 3]
        for j in range(step): t = j / step; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return o + [p[-2]]


def hat(s, a, r, kind):
    """a palm-leaf hat, a cap or a helmet, sitting on the skull"""
    V = r.V[:13380]; e = (r.V[r.eyes[0]].mean(0) + r.V[r.eyes[1]].mean(0)) / 2; top = V[:, 1].max(); hd = V[V[:, 1] > e[1]]; zc = (hd[:, 2].max() + hd[:, 2].min()) / 2; at = lambda x, y, z: np.array([x, y, z]); H = a['H']; R = a['R'] @ a['W'][ID['head']]; w = a['who']
    if kind == 'nonla':
        o = np.array([0, top - .055, zc - .005]); M = Rx(.06); V_ = s.lathe([(.225, 0), (.15, .062), (.075, .122), (0, .175)], H(o), R=R @ M, cls=HAT_, who=w, rims=(1, 2), w=1.1); s.lathe([(.225, 0), (.215, .001), (.0, .15)], H(o), R=R @ M, cls=HAT_, who=w)
        c = [H([sg * .073, e[1] - .02, zc + .0]) for sg in (-1, 1)] + [H([0, e[1] - .118, zc + .05])]; s.line(H([-.09, top - .05, zc]), H([-.074, e[1] - .05, zc + .02]), c[2], H([.074, e[1] - .05, zc + .02]), H([.09, top - .05, zc]), curved=True, w=1.0)
    else:
        g = .022 if kind == 'cap' else .034; rx, rz = np.abs(hd[:, 0]).max() + g - .012, (hd[:, 2].max() - hd[:, 2].min()) / 2 + g; y0 = e[1] + (.035 if kind == 'cap' else .012); h = top - y0 + g; n = 28; A = np.linspace(0, 2 * math.pi, n, endpoint=False); T = np.linspace(0, math.pi / 2, 9); Q = np.array([[math.cos(t) ** .8 * math.cos(b) * rx, y0 + math.sin(t) * h - .02 * (math.sin(b) < 0) * (1 - t), zc + math.cos(t) ** .8 * math.sin(b) * rz] for t in T for b in A]); s.mesh(H(Q), tri(np.array([(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(8) for j in range(n)])), HAT_, w)
        b_ = np.linspace(.35, math.pi - .35, 11); L = .07 if kind == 'cap' else .05; P = [[math.cos(b) * rx * 1.0, y0 + .006, zc + math.sin(b) * rz] for b in b_] + [[math.cos(b) * rx * 1.02, y0 - .008 - .012 * math.sin(b), zc + math.sin(b) * (rz + L)] for b in b_]; m = len(b_); s.mesh(H(np.array(P)), tri(np.array([(i, i + 1, m + i + 1, m + i) for i in range(m - 1)])), HAT_, w); s.line(*H(np.array(P[:m])), curved=True, w=1.3)
        if kind == 'helmet': s.line(H([-.078, e[1] + .0, zc + .015]), H([-.066, e[1] - .06, zc + .035]), H([0, e[1] - .116, zc + .07]), curved=True, w=1.5)


# ------------------------------------------------------------------ from pictures of depth to pen strokes
def chains(m):
    """follow a one pixel wide skeleton into lines"""
    ys, xs = np.nonzero(m); S_ = set(zip(ys.tolist(), xs.tolist())); N8 = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]
    def nb_(p):
        o = []
        for a, b in N8:
            q = (p[0] + a, p[1] + b)
            if q in S_ and not (a and b and ((p[0] + a, p[1]) in S_ or (p[0], p[1] + b) in S_)): o.append(q)
        return o
    deg = {p: nb_(p) for p in S_}; used = set(); out = []
    def walk(a, b):
        L = [a, b]; used.add((a, b)); used.add((b, a))
        while len(deg[b]) == 2:
            c = deg[b][0] if deg[b][0] != a else deg[b][1]
            if (b, c) in used: break
            used.add((b, c)); used.add((c, b)); L.append(c); a, b = b, c
        return L
    for p, n in deg.items():
        if len(n) != 2:
            for q in n:
                if (p, q) not in used: out.append(walk(p, q))
    for p, n in deg.items():
        if len(n) == 2:
            for q in n:
                if (p, q) not in used: out.append(walk(p, q))
    return out


def join(L, r=3., ang=.75):
    """link pieces that carry on in the same direction, so an outline is one stroke and not ten"""
    L = [np.array(l, float) for l in L]; go = True
    while go:
        go = False; E = [(i, e) for i in range(len(L)) if L[i] is not None for e in (0, 1)]; pt = np.array([L[i][0 if e == 0 else -1] for i, e in E])
        if len(E) < 3: break
        def dir_(i, e): l = L[i]; k = min(len(l) - 1, 9); return un(l[0] - l[k]) if e == 0 else un(l[-1] - l[-1 - k])
        t = cKDTree(pt); c = []
        for a, b in t.query_pairs(r):
            (i, e), (j, f) = E[a], E[b]
            if i == j: continue
            d = -float(dir_(i, e) @ dir_(j, f))
            if d > ang: c.append((d, i, e, j, f))
        done = set()
        for d, i, e, j, f in sorted(c, reverse=True, key=lambda q: q[0]):
            if i in done or j in done: continue
            a = L[i] if e == 1 else L[i][::-1]; b = L[j] if f == 0 else L[j][::-1]; L[i] = np.concatenate([a, b]); L[j] = None; done |= {i, j}; go = True
        L = [l for l in L if l is not None]
    return L


def smooth(l, s):
    if len(l) < 5: return l
    cl = np.hypot(*(l[0] - l[-1])) < 2.5 and len(l) > 20; k = nd.gaussian_filter1d(l, s, axis=0, mode='wrap' if cl else 'nearest')
    if not cl: k[0], k[-1] = l[0], l[-1]; n = min(6, len(l) // 3); a = np.linspace(0, 1, n)[:, None]; k[:n] = l[:n] * (1 - a) + k[:n] * a; k[-n:] = l[-n:] * a[::-1] * 0 + l[-n:] * a + k[-n:] * (1 - a)
    else: k = np.concatenate([k, k[:1]])
    return k


def polys(m, s, least=30):
    """a mask as page shapes"""
    m = nd.gaussian_filter(np.pad(m.astype('f4'), 2), s.q * .22); o = []
    for c in find_contours(m, .5):
        if len(c) > 8: o.append(Polygon([(s.box[0] + (b - 2) / s.q, s.box[1] + (a - 2) / s.q) for a, b in c]).buffer(0))
    o = [g for g in o if g.area > .5]; o.sort(key=lambda g: -g.area); u = Polygon()
    for g in o: u = u.symmetric_difference(g)
    return unary_union([g.simplify(.12) for g in getattr(u, 'geoms', [u]) if g.area > least])


def sketch(s, tone=None, shade=None, w=1.6, props=None, fold=1., paper=True, amp=.22, hairline=None, jump=.03):
    """draw everybody in the scene, and the furniture round them. tone: (who, part) -> colour; shade: (who, part) -> (gap, angle, how much)"""
    q = s.q; k = s.cam.k; Z = s.Z; cls = s.cls; key = cls * 1000 + s.who * 4 + np.where(cls == SHOE_, s.side, 0) + (s.who > 99) * 0; body = (cls > 0) & (cls != PROP_); outl = np.isin(s.who, list(getattr(s, 'outline', []))) & (cls == PROP_); mine = body | outl
    if paper: g = polys(cls > 0, s, 8); white(g)
    g = polys(cls == SKIN_, s, 4); g.is_empty or C.append((BARE, parts(g)))
    # 1. where one thing ends in front of another
    edge = np.zeros(Z.shape, bool); hard = np.zeros(Z.shape, bool); Zf = np.where(Z > 1e8, 1e6, Z)
    for dy, dx in ((0, 1), (1, 0)):
        a, b = (slice(0, Z.shape[0] - dy), slice(0, Z.shape[1] - dx)), (slice(dy, None), slice(dx, None)); d = Zf[b] - Zf[a]; e = (key[a] != key[b]) & ~(((cls[a] == HAIR_) & (cls[b] == SKIN_)) | ((cls[b] == HAIR_) & (cls[a] == SKIN_))); hs = ((cls[a] == HAIR_) & (cls[b] == SKIN_)) | ((cls[b] == HAIR_) & (cls[a] == SKIN_)) | ((cls[a] == HAIR_) & (cls[b] == HAIR_)); n = lambda t: np.abs(t) > jump * k * .5
        # depth step against what the slope on either side predicts
        p = np.zeros_like(d); r_ = np.zeros_like(d)
        if dx: p[:, 1:] = Zf[:, 1:-1] - Zf[:, :-2]; r_[:, :-1] = Zf[:, 2:] - Zf[:, 1:-1]
        else: p[1:] = Zf[1:-1] - Zf[:-2]; r_[:-1] = Zf[2:] - Zf[1:-1]
        step = np.minimum(np.abs(d - p), np.abs(d - r_)); e2 = (step > .010 * k) & (np.abs(d) > .012 * k); near = d > 0
        for M, c in ((edge, (e | e2) & ~hs), (hard, (key[a] != key[b]) | (np.abs(d) > .12 * k))):
            pr = np.where(cls[a] == 0, False, np.where(cls[b] == 0, True, near)); M[a] |= c & pr & mine[a]; M[b] |= c & ~pr & mine[b]
    sk = skeletonize(nd.binary_closing(np.pad(edge, 3), iterations=1))[3:-3, 3:-3]; L = [l for l in chains(sk)]; L = join(L, 3.2); un_ = lambda l: [(s.box[0] + x / q, s.box[1] + y / q) for y, x in l]; whole = []
    for l in L:
        n = len(l)
        if n < 1.6 * q: continue
        i = l.round().astype(int); i[:, 0] = np.clip(i[:, 0], 0, Z.shape[0] - 1); i[:, 1] = np.clip(i[:, 1], 0, Z.shape[1] - 1); c = np.bincount(cls[i[:, 0], i[:, 1]], minlength=8); c[0] = 0; kind = c.argmax(); hd = hard[i[:, 0], i[:, 1]].mean(); m = smooth(l, (min(1.6, .0055 * k) if kind == SKIN_ else 2.2) * q / 2)
        if kind != SKIN_ and n < 3.2 * q: continue
        if kind == SKIN_ and n < .04 * k * q and any(max(math.hypot(x - c_[0], y - c_[1]) for x, y in un_(l)) < .03 * k for c_ in (s.cam(m_)[0] for m_ in getattr(s, 'mouths', []))): continue      # the crease under a lip, the mouth is drawn by hand
        if kind == SKIN_ and hd < .5 and n < .075 * k * q and any(max(math.hypot(x - c_[0], y - c_[1]) for x, y in un_(l)) < .034 * k for c_ in (s.cam(m_)[0] for m_ in getattr(s, 'lids', []))): continue      # eyelids of the model, one stroke stands for the eye
        if kind == SKIN_ and hd < .5 and k < 125 and any(max(math.hypot(x - c_[0], y - c_[1]) for x, y in un_(l)) < .085 * k for c_ in (s.cam(m_[None])[0] for m_ in getattr(s, 'palms', []))): continue
        wd = w * (1.06 if hd > .5 else .8) * (.86 if kind == SKIN_ else 1); pts = un_(m); whole.append((pts, wd, kind))
    for pts, wd, kind in whole: night(N_HAIR if kind == HAIR_ else 0, pen_line, pts, wd, amp if kind != SKIN_ else amp * .5)
    # 2. folds: dark valleys on the cloth
    if fold:
        cl = np.isin(cls, (TOP_, LOW_)); lit = np.where(cl, s.N[..., 2], 0); sg = .0085 * k * q; far_ = nd.distance_transform_edt(cl & ~nd.binary_dilation(edge, iterations=1)); wt = cl.astype('f4'); lit = nd.gaussian_filter(lit, sg) / np.maximum(nd.gaussian_filter(wt, sg), .05); gy, gx = np.gradient(lit); gyy, gyx = np.gradient(gy); _, gxx = np.gradient(gx); t = (gxx + gyy) / 2; dd = np.sqrt(((gxx - gyy) / 2) ** 2 + gyx ** 2); hi = (t + dd) * sg * sg
        m = (hi > .05 / fold) & cl & (far_ > .012 * k * q); m = remove_small_objects(m, max_size=int(3 * q * q)); th = skeletonize(m); o = []
        for l in join(chains(th), 3.5, .6):
            if len(l) < .045 * k * q: continue
            m_ = smooth(l, 2.4 * q / 2); i = l.astype(int); st = hi[i[:, 0], i[:, 1]].mean(); o.append((st * len(l), un_(m_)))
        for _, pts in sorted(o, reverse=True, key=lambda a: a[0])[:int(26 * fold * max(1, s.people))]: pen_line(pts, w * .68, amp)
    # 3. faces
    import face; night(N_FACE, face.draw_marks, s, w); night(N_FACE, face.neck, s, w)
    # 4. colour, hair, shade
    for who in range(1, s.people + 1):
        m = (cls == HAIR_) & (s.who == who)
        if m.any(): night(N_HAIR, face.hair_, s, m, who, w, k)
        for part in (SKIN_, TOP_, LOW_, SHOE_, HAT_):
            c = tone and tone.get((who, part)); h = shade and shade.get((who, part))
            if not (c or h): continue
            m = (cls == part) & (s.who == who); g = polys(m, s)
            if g.is_empty: continue
            c and wash(g, c, (U(-1.2, 1.2), U(-.6, 1.2)), 1.6, .04)
            if h:
                gap, ang, much = h; lx, ly = -.45, .62; dark_ = (s.N[..., 0] * lx + s.N[..., 1] * ly + s.N[..., 2] * .64); dark_ = nd.gaussian_filter(np.where(m, dark_, 1), .02 * k * q); z = polys(m & (dark_ < much), s, 40)
                for g_ in parts(z.buffer(-.8)): zig(g_, gap, ang, w * .72, 1, .1)
    for i, c in (props or {}).items(): g = polys((s.who == 100 + i) & (cls == PROP_), s, 5); g.is_empty or wash(g, c, (U(-1, 1), U(-.5, 1)), 1.2, .05)
    # 5. furniture, wherever it is not hidden
    for P, wd, over, again, cu in s.lines:
        n = max(8, int(np.linalg.norm(np.diff(s.cam(P)[:, :2], axis=0), axis=1).sum() * .9)); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; t = np.linspace(0, d[-1], n); Q = np.stack([np.interp(t, d, P[:, i]) for i in range(3)], 1); c, ok = s.sees(Q); ok = nd.binary_closing(np.pad(ok, 3), iterations=2)[3:-3]; j = 0
        while j < n:
            if not ok[j]: j += 1; continue
            e = j
            while e + 1 < n and ok[e + 1]: e += 1
            if e - j > 2:
                run = [tuple(a) for a in c[j:e + 1, :2]]
                if cu or len(P) > 2: put(shake(run, .3), wd)
                else: free = j == 0 and e == n - 1; ln(run[0], run[-1], wd, over if free else 0, again)
            j = e + 1


def pen_line(pts, wd, amp):
    """one contour in one to three confident strokes: they lift at corners and do not quite meet"""
    l = LineString(pts); T = l.length; n = max(1, round(T / 95)); p = [l.interpolate(T * i / max(3, int(T / 1.6))).coords[0] for i in range(max(3, int(T / 1.6)) + 1)]; p = shake(p, amp); m = len(p)
    for i in range(n):
        a, b = int(m * i / n), min(m, int(m * (i + 1) / n) + 2); a = max(0, a - int(U(0, 3))) if i else a
        if U(0, 1) < .3 and b - a > 24 and i < n - 1: b -= int(U(1, 3))
        put(p[a:b], wd * U(.9, 1.12))


def hair_(s, m, who, w, k):
    """one quick scribble that follows the head, left open where the light falls"""
    q = s.q; lit = s.N[..., 0] * -.45 + s.N[..., 1] * .72 + s.N[..., 2] * .52; g = polys(m, s, 4).buffer(-.5)
    if g.is_empty: return
    lit = nd.gaussian_filter(np.where(m, lit, 0), .008 * k * q); dark_ = polys(m & (lit < .93), s, 6).buffer(-.5); gap = max(1.9, .0125 * k)
    zig(dark_, gap, 68, w * .86, .8, .08); zig(g.difference(dark_), gap * 1.9, 60, w * .6, .6, .5)
