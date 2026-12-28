"""People in a few contours. Poses are skeletons in metres (x forward, y up, z away from us), flattened
to the page and outlined the way you would catch somebody walking past: no modelling, a little shade."""
import math, os, sys
from people import *
from pen import *


def flat(b, x, y, k, skip=(), w=1.6, shade=None, tone=None, amp=.45):
    """draw body b standing at page point (x, y), k units to the metre. shade: colour -> (gap, angle); tone: colour -> wash"""
    P = lambda a: (x + a[0] * k, y - a[1] * k); G = {}
    for kind, g, _, _, v in b.p: G.setdefault(g, []).append((kind, v))
    items = []
    for g, L in G.items():
        q, z = [], []
        for kind, v in L:
            if kind == 0:
                a, c = Point(P(v)).buffer(v[6] * k), Point(P(v[3:6])).buffer(v[7] * k); q.append(unary_union([a, c]).convex_hull); z += [v[2], v[5]]
            else:
                z.append(v[2]); c = P(v)
                if kind == 1: rx = math.hypot(v[3] * math.cos(v[6]), v[5] * math.sin(v[6])); q.append(affinity.translate(affinity.rotate(affinity.scale(Point(0, 0).buffer(1), rx * k, v[4] * k), -math.degrees(v[7]) * math.cos(v[6]), origin=(0, 0)), *c))
                elif kind == 2: q.append(Point(c).buffer((v[3] + v[4]) * k).difference(Point(c).buffer((v[3] - v[4]) * k)))
                elif kind == 3: q.append(affinity.translate(box(-v[3] * k, -v[4] * k, v[3] * k, v[4] * k), *c))
                elif kind == 4: r, h = v[3] * k, v[4] * k; q.append(Polygon([(c[0] - r, c[1]), (c[0], c[1] - h), (c[0] + r, c[1])]).buffer(.6).union(affinity.scale(Point(c).buffer(r), 1, .17)))
                elif kind == 6: q.append(affinity.scale(Point(c).buffer(v[3] * k), 1, v[4] / v[3]).intersection(box(c[0] - 999, c[1] - v[8] * k, c[0] + 999, c[1] + 999)))
        s = .022 * k; u = unary_union(q); u = u.buffer(s).buffer(-1.7 * s).buffer(.7 * s) if L[0][0] < 2 and u.area > 30 * s * s else u; items.append((max(z) * .5 + sum(z) / len(z) * .5 - (.07 if b.g[g][0] == HAIR else 0), g, u))
    W = [(max(a[2] for a in p), p, wd) for p, wd in b.wires]; items.sort(key=lambda a: -a[0]); whole = []
    for z, g, u in items:
        for q in [q for q in W if q[0] > z + .001]: put([P(a) for a in q[1]], w * .72); W.remove(q)
        c = b.g[g][0]
        if g in skip or c in skip or u.is_empty: continue
        white(u); whole.append(u)
        if tone and c in tone: wash(u, tone[c], (U(-2, 2), U(-1, 2)), 2)
        rim(u, w, amp, .4)
        if shade and c in shade: gap, ang = shade[c]; zig(u.buffer(-1), gap, ang, w * .85, 1.5, .1)
    for q in W: put([P(a) for a in q[1]], w * .72)
    return unary_union(whole)
