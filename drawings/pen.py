"""A fineliner and a loose wash. Everything on the page is drawn with these few strokes.

Lines run past their corners, get restated, and stop short; dark areas are one fast zigzag;
colour is laid beside the drawing rather than inside it."""
import json, math, os, random
os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), '.cache'), exist_ok=True)
from shapely import affinity
from shapely.geometry import LineString, MultiPoint, Point, Polygon, box
from shapely.ops import unary_union

R = random.Random(8)
U = R.uniform
S, C, PAL = [], [], []                     # strokes (line, width), washes (colour, polygons), colours


def start(seed): S.clear(); C.clear(); R.seed(seed)
FINE = [.74]                                # how fine the nib is
PART, FILL, KIND = [0], [0], [0]                       # which thing is being drawn (lower comes first), and is it shading or texture


class Nib(float):
    """a line width that remembers what it was drawn for, so the page can draw things in a sensible order"""
    def __new__(cls, v, part=0, fill=0, kind=0): n = float.__new__(cls, v); n.part = part; n.fill = fill; n.kind = kind; return n
    def __mul__(self, k): return Nib(float(self) * k, self.part, self.fill, self.kind)


def put(p, w): S.append((LineString(p), Nib(w * FINE[0], PART[0], FILL[0], KIND[0]))) if len(p) > 1 else None


def as_(fill, f, *a, **k):
    """run f with its strokes marked as texture (1) or shading (2)"""
    t = FILL[0]; FILL[0] = max(t, fill); r = f(*a, **k); FILL[0] = t; return r


def curve(p, step=5, closed=False):
    """a smooth line through a few points"""
    if closed: p = [p[-1], *p, p[0], p[1]]
    else: p = [(2 * p[0][0] - p[1][0], 2 * p[0][1] - p[1][1]), *p, (2 * p[-1][0] - p[-2][0], 2 * p[-1][1] - p[-2][1])]
    o = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1:i + 3]; n = max(2, int(math.dist(b, c) / step))
        for j in range(n):
            t = j / n; o.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return o + [tuple(p[-2])]


def shake(p, amp):
    a, b, f = U(0, 6), U(0, 6), U(.02, .035); s, o = 0, []
    for i, q in enumerate(p):
        if i: s += math.dist(p[i - 1], q)
        o.append((q[0] + amp * math.sin(s * f + a) + amp * .4 * math.sin(s * f * 3.1 + b), q[1] + amp * math.sin(s * f * 1.13 + b) + amp * .4 * math.sin(s * f * 2.7 + a)))
    return o


def ln(a, b, w=1.7, over=6, again=0):
    """one quick straight line, a touch too long"""
    L = math.dist(a, b) or 1; ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L; e, f = U(-.15, 1) * over, U(-.1, 1) * over; n = max(2, int(L / 16)); bow = U(-1, 1) * min(2.2, L * .006); T = L + e + f
    put(shake([(a[0] - ux * e + ux * T * i / n - uy * bow * math.sin(math.pi * i / n), a[1] - uy * e + uy * T * i / n + ux * bow * math.sin(math.pi * i / n)) for i in range(n + 1)], .35), w)
    if again:
        d = U(-2.4, 2.4); q, r = U(0, .3), U(.7, 1.05); ln((a[0] + ux * L * q - uy * d, a[1] + uy * L * q + ux * d), (a[0] + ux * L * r - uy * d * .3, a[1] + uy * L * r + ux * d * .3), w * .75, over)


def cv(p, w=1.7, amp=.5): put(shake(curve(p), amp), w)
def pl(p, w=1.7, over=5, closed=True, again=0):
    for a, b in zip(p, [*p[1:], p[0]] if closed else p[1:]): ln(a, b, w, over, again and U(0, 1) < again)
def rect(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def el(c, rx, ry, w=1.6, turn=1.08, rot=0, t0=None):
    t0 = U(0, 6.28) if t0 is None else t0; n = max(10, int(max(rx, ry) * .9)); g = U(-.03, .05); o = []
    for i in range(int(n * turn) + 1):
        t = t0 + i / n * 6.283; k = 1 + g * i / n; a, b = math.cos(t) * rx * k, math.sin(t) * ry * k; o.append((c[0] + a * math.cos(rot) - b * math.sin(rot), c[1] + a * math.sin(rot) + b * math.cos(rot)))
    put(shake(o, min(.6, rx * .05)), w)


def white(p, grow=0):
    """paper in front of whatever was drawn before"""
    g = p if hasattr(p, 'area') else Polygon(p).buffer(0); g = g.buffer(grow) if grow else g; x0, y0, x1, y1 = g.bounds; o = []
    for l, w in S:
        b = l.bounds
        if b[0] > x1 or b[2] < x0 or b[1] > y1 or b[3] < y0 or not l.intersects(g): o.append((l, w)); continue
        d = l.difference(g)
        for q in getattr(d, 'geoms', [d]):
            if q.geom_type == 'LineString' and q.length > 1.5: o.append((q, w))
    S[:] = o; k = []
    for c, L in C:
        L = [q for m in L for q in parts(m.difference(g))] if g.intersects(unary_union(L)) else L
        if L: k.append((c, L))
    C[:] = k; return g


def parts(g): return [q for q in getattr(g, 'geoms', [g]) if q.geom_type == 'Polygon' and q.area > 6]


def zig(*a, **k): as_(2, zig_, *a, **k)
def zig_(p, gap=4, ang=90, w=1.5, rag=3, lift=.12, jit=.35, keep=1.):
    """shade an area with one restless back and forth"""
    g = p if hasattr(p, 'area') else Polygon(p).buffer(0)
    if g.is_empty: return
    c = g.centroid; h = affinity.rotate(g, ang, origin=c); x0, y0, x1, y1 = h.bounds; gap *= FINE[0] ** .8; y = y0 + gap * U(.2, .8); run, up = [], 1; lean = U(-.02, .02)
    def flush():
        nonlocal run
        if len(run) > 1: put([affinity.rotate(Point(q), -ang, origin=c).coords[0] for q in run], w * U(.88, 1.1))
        run = []
    while y < y1:
        m = h.intersection(LineString([(x0 - 9, y), (x1 + 9, y + (x1 - x0) * lean)])); q = [k for k in getattr(m, 'geoms', [m]) if k.geom_type == 'LineString' and k.length > 1.5]
        if len(q) != 1: flush()
        for k in q:
            if U(0, 1) > keep: flush(); continue
            a, b = k.coords[0], k.coords[-1]; a, b = (a[0] + U(-1, 1) * rag, a[1]), (b[0] + U(-1, 1) * rag, b[1])
            if up < 0: a, b = b, a
            mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + U(-.5, .5))
            if len(q) == 1: run += [(b[0], b[1] + U(-.6, .6))] if run else [a, b]; up = -up
            else: put([affinity.rotate(Point(t), -ang, origin=c).coords[0] for t in (a, mid, b)], w * U(.85, 1.1))
        if U(0, 1) < lift: flush()
        y += gap * U(1 - jit, 1 + jit)
    flush()


def dark(p, d=1., ang=90): zig(p, 2.7 / d, ang, 1.8, 2.5, .07); zig(p, 4.6 / d, ang + 2, 1.9, 5, .2); zig(p, 12 / d, ang - 3, 2.4, 6, .3)



# by day all of it is the same ink. at night these get a tone of their own, see TONE in site.js
N_LAMP, N_HAIR, N_FACE = 1, 2, 3


def night(kind, f, *a, **k):
    t = KIND[0]; KIND[0] = kind; r = f(*a, **k); KIND[0] = t; return r
def lit(*a, **k): night(N_LAMP, dark, *a, **k)      # a room somebody is in: dark by day, and at night the lamp is on



BARE, NIGHTSKIN = 'bare', '#c39c7f'     # skin: left as white paper by day, but dark paper would leave a hole there, so at night the page paints it


def rim(g, w=1.7, amp=.6, gaps=.25):
    """go round a shape in a few strokes that do not quite meet"""
    for m in parts(g):
        for ring in [m.exterior, *m.interiors]:
            L = ring.length; n = max(1, round(L / 110)); a = U(0, L)
            for i in range(n):
                s, e = a + L * i / n - U(0, 5), a + L * (i + 1) / n + (U(-9, 2) if U(0, 1) < gaps else U(0, 6)); k = max(3, int((e - s) / 3.2))
                q = [ring.interpolate((s + (e - s) * j / k) % L).coords[0] for j in range(k + 1)]; put(shake(q, amp), w * U(.9, 1.1))


def wash(p, c, off=(0, 0), rag=4, dry=.0):
    """a loose patch of watercolour; dry leaves streaks of bare paper"""
    g = p if hasattr(p, 'area') else Polygon(p).buffer(0); g = affinity.translate(g, *off); o = []
    for m in parts(g):
        r = m.exterior; n = max(8, int(r.length / 9)); q = [r.interpolate(i / n, normalized=True).coords[0] for i in range(n)]; a, b = U(0, 6), U(0, 6)
        q = [(x + rag * (.6 * math.sin(i * .37 + a) + .5 * math.sin(i * .91 + b)) + U(-.3, .3) * rag, y + rag * (.6 * math.sin(i * .43 + b) + .5 * math.sin(i * .83 + a))) for i, (x, y) in enumerate(q)]
        k = Polygon(q).buffer(0)
        for h in m.interiors: k = k.difference(Polygon(h))
        x0, y0, x1, y1 = k.bounds
        for _ in range(int(dry * (x1 - x0) * (y1 - y0) / 900)):
            x, y = U(x0, x1), U(y0, y1); l = U(18, 70); k = k.difference(affinity.rotate(Polygon([(x - l, y), (x, y - U(1, 2.6)), (x + l, y + U(-1, 1)), (x, y + U(1, 2.6))]), U(-12, 4)))
        o += parts(k.simplify(.5))
    if o: C.append((c, o))


# ---------------------------------------------------------------- lettering, one stroke at a time
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'abc.py')).read())
def letters(t, at, h, w=1.7, lean=0, wide=1., track=4.5):
    """capitals h high with their left foot at `at`; returns the width"""
    k = h / 14; x = 0; ink = at is not None
    for ch in t:
        base, marks = split(ch)
        if ch == ' ': x += 8; continue
        G = ABC[base]; xs = [float(v) for s in G for v in s.strip('~').split(',')[::2]]
        if ink:
            for s in G + [m for m in marks]:
                v = [float(q) for q in s.strip('~').split(',')]; p = [(at[0] + (x + v[i]) * k * wide + U(-.3, .3), at[1] - h + v[i + 1] * k + lean * (x + v[i]) * k * wide + U(-.4, .4)) for i in range(0, len(v), 2)]
                put(curve(p, 2) if s[0] == '~' and len(p) > 2 else p, w * U(.92, 1.08))
        x += max(xs) + track
    return (x - track) * k * wide


# ---------------------------------------------------------------- packing
DIG = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'
def pack(v):
    o = []
    for n in v:
        n = int(n); n = -2 * n - 1 if n < 0 else 2 * n
        while n > 31: o.append(DIG[(n & 31) | 32]); n >>= 5
        o.append(DIG[n])
    return ''.join(o)


def flow(l):
    """hands pull a line down and to the right, hardly ever up and to the left"""
    (a, b), (c, d) = l.coords[0], l.coords[-1]; return LineString(l.coords[::-1]) if (c - a) + (d - b) * 1.2 < 0 and math.dist((a, b), (c, d)) > .3 * l.length else l


def nearest(L, at):
    """go from one line to whichever starts closest, the way a hand does"""
    L = L[:]; o = []
    while L: i = min(range(len(L)), key=lambda i: math.dist(L[i][0].coords[0], at) + .25 * abs(L[i][0].coords[0][1] - at[1])); q = L.pop(i); o.append(q); at = q[0].coords[-1]
    return o


def finish(name, w, h, folder='.', top=0, plan=None, guide=()):
    """plan(strokes) -> [(strokes, milliseconds)]; without one: outlines, front to back, then the shading"""
    skin = [(NIGHTSKIN, L) for c, L in C if c == BARE]; C[:] = [q for q in C if q[0] != BARE]
    k = sorted(S, key=lambda q: (q[1].fill > 1, q[1].part)); k = [(flow(l) if n.fill < 2 else l, n) for l, n in k]
    P = plan(k) if plan else [([q for q in k if q[1].fill < 2], 1500), ([q for q in k if q[1].fill > 1], 700)]
    S[:] = [q for L, _ in P for q in L]; C.sort(key=lambda c: -sum(m.area for m in c[1])) if plan else None
    if top: S[:] = [(affinity.translate(l, 0, -top), wd) for l, wd in S]; C[:] = [(c, [affinity.translate(m, 0, -top) for m in L]) for c, L in C]
    s = []
    for l, wd in S:
        c = list(l.simplify(.16).coords); s += [round(wd * 10), len(c)]; x = y = 0
        for a, b in c: i, j = round(a * 5), round(b * 5); s += [i - x, j - y]; x, y = i, j
    if top: skin = [(c, [affinity.translate(m, 0, -top) for m in L]) for c, L in skin]
    cs, day = [], len(C)
    for c, L in C + skin:
        if c not in PAL: PAL.append(c)
        v = []
        for m in L:
            for r in [m.exterior, *m.interiors]:
                q = list(r.coords); v.append(len(q)); x = y = 0
                for a, b in q: i, j = round(a * 2), round(b * 2); v += [i - x, j - y]; x, y = i, j
        cs.append([c, pack(v)])
    # what the strokes are at night: kind, how many, kind, how many
    kinds = []
    for _, n in S:
        if not kinds or kinds[-2] != n.kind: kinds += [n.kind, 0]
        kinds[-1] += 1
    json.dump(dict(w=w, h=h, S=pack(s), C=cs[:day], P=[[len(L), ms] for L, ms in P], **({'N': cs[day:]} if skin else {}), **({'K': kinds} if any(kinds[::2]) else {}), **({'G': [[round(v) for q in g for v in q] for g in guide]} if guide else {})), open(f'{folder}/{name}.json', 'w'), separators=(',', ':')); print(name, len(S), 'strokes', len(pack(s)) // 1024, 'KB')
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="#fdfdfb"/><g style="mix-blend-mode:multiply">']
    for c, L in C: svg.append(f'<path fill-rule="evenodd" fill="{c}" fill-opacity=".72" d="' + ''.join('M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in r.coords) + 'Z' for m in L for r in [m.exterior, *m.interiors]) + '"/>')
    svg.append('</g><g fill="none" stroke="#1d1b20" stroke-linecap="round" stroke-linejoin="round">')
    for l, wd in S: svg.append(f'<path stroke-width="{wd:.1f}" d="M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in l.coords) + '"/>')
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '.cache', f'{name}.svg'), 'w').write('\n'.join(svg) + '</g></svg>')
