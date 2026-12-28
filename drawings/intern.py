"""The intern at an ordinary table: he sits on the chair, his legs are under the table, the laptop faces him."""
from more import *
from folk import *
WOOD = '#c99a5b'; GY = 560


def intern():
    start(83); FINE[0] = .74; s = Scene(Cam(196, GY - 6, 214, .34, .13)); K = 214
    # chair: four legs, a seat at 45 cm, a back
    seat = .45
    for x in (-.19, .19):
        for z in (-.2, .19): s.slab((x, seat / 2, z), (.034, seat, .034), over=1, w=1.35)
        s.slab((x, .66, -.215), (.034, .46, .03), over=1, w=1.35)
    s.slab((0, seat - .018, -.005), (.43, .036, .44), w=1.5); b = s.slab((0, .8, -.215), (.42, .16, .026), w=1.5); chair = s.solid
    # table: a plain top on four legs
    for x in (-.42, .92):
        for z in (.4, 1.06): s.slab((x, .355, z), (.05, .71, .05), over=1, w=1.45)
    s.slab((.25, .665, .43), (1.3, .07, .02), over=0, w=1.4); s.slab((-.42, .665, .73), (.02, .07, .62), over=0, w=1.4)
    s.slab((.25, .725, .73), (1.48, .035, .78), w=1.8, over=3); top = s.solid; T = .7425
    # him
    r, g = outfit(top=dict(sleeve=.4, loose=.85))
    p = Pose((0, seat + .088, -.03), (-.06, 0, 0), (.13, 0, 0), (.24, .0, 0), foot=((-.12, .09, .4), (.11, .09, .47)), hand=((-.115, T + .055, .51), (.095, T + .055, .515)), grip=(((.12, -.12, 1), (0, -1, .1), .3), ((-.12, -.12, 1), (0, -1, .1), .3)), elbow=((-.7, -1, -.5), (.7, -1, -.5)))
    him = s.person(r, p, hair='short', seat=(seat, .2), **g)
    # laptop: the lit side is his
    s.slab((-.01, T + .009, .625), (.33, .016, .225), over=0, w=1.5); a = .3; R = Rx(a); c = np.array([-.01, T + .018, .742]); s.slab(c + R @ [0, .112, 0], (.33, .225, .01), R=R, over=0, w=1.7); lid = s.solid; m = c + R @ [0, .115, .006]; s.line(*[m + R @ [math.cos(t) * .017, math.sin(t) * .017, 0] for t in np.linspace(0, 6.6, 16)], curved=True, w=1.3)
    # a mug, three books, a lamp at the far end of the table
    s.lathe([(.0, .0), (.034, .0), (.037, .09), (.031, .09), (.029, .02)], (-.33, T, .82), rims=(2,)); mug = s.solid; s.line(*[(-.33 + 0 * t, T + .046 + .025 * math.sin(t), .857 + .022 * math.cos(t)) for t in np.linspace(-1.6, 1.6, 9)], curved=True, w=1.6)
    bk = []
    for i, (dx, dz, tw) in enumerate(((.23, .165, .1), (.21, .15, -.12), (.18, .14, .2))): s.slab((.66, T + .015 + i * .03, .62), (dx, .028, dz), R=Ry(tw), over=0, w=1.4); bk.append(s.solid)
    lx, lz = .74, .93; s.lathe([(0, .02), (.06, .02), (.065, 0)], (lx, T, lz), rims=(1,)); j = [(lx, T + .02, lz), (lx + .02, T + .27, lz + .07), (lx - .03, T + .43, lz - .1)]
    for q0, q1 in zip(j, j[1:]): s.tube([q0, q1], .008, n=8)
    R2 = Rx(-.5) @ Rz(.25); s.lathe([(.022, .06), (.03, .05), (.075, -.05)], np.array(j[2]) + [-.0, -.012, -.02], R=R2, rims=(2,)); shade = s.solid
    s.render(); sketch(s, {(1, TOP_): '#a9c4e4'}, {(1, LOW_): HATCH}, w=1.65, props={top: '#e6c391', lid: '#cfd8e2', mug: RED, shade: YEL, bk[0]: GRN, bk[1]: RED, bk[2]: BLU, chair: '#e6c391'})
    x, y = s.cam(np.array([[-.33, T + .11, .82]]))[0, :2]; cv([(x - 4, y), (x - 1, y - 7), (x - 5, y - 14)], 1.2); cv([(x + 3, y), (x + 6, y - 8), (x + 2, y - 16)], 1.2)
    # plant on the floor, by the window
    q = [(566, 510), (606, 509), (600, GY - 3), (572, GY - 2)]; white(q); wash(q, ORA, (1, 1), 2, .1); pl(q, 1.8, 3)
    for a, l in ((-.95, 58), (-.5, 80), (-.1, 92), (.28, 84), (.7, 52)):
        t = (586 + math.sin(a) * l, 510 - math.cos(a) * l); m = (586 + math.sin(a) * l * .5, 510 - math.cos(a) * l * .55); n = (math.cos(a) * 9, math.sin(a) * 9); q = Polygon(curve([(586, 510), (m[0] + n[0], m[1] + n[1]), t, (m[0] - n[0], m[1] - n[1])], 4, True)).buffer(0); white(q); wash(q, LEAF, (1, 1), 1.5); rim(q, 1.5, .3); ln((586, 508), t, 1.2, 0)

    def city():
        FINE[0] = .74; zig([(170, GY + 6), (400, GY + 5), (430, GY + 14), (200, GY + 15)], 4, 2, 1.4, 12); ln((20, GY - 28), (330, GY - 29), 1.8, 16); ln((320, GY - 29), (616, GY - 30), 1.8, 16); ln((40, GY + 22), (150, GY + 21), 1.6, 20); ln((430, GY + 18), (590, GY + 17), 1.6, 20); FINE[0] = .56
        w = rect(270, 186, 560, 384); wash([(282, 196), (440, 192), (552, 200), (550, 290), (480, 312), (290, 320)], CREAM, (0, 0), 9, .3); tops = []; b = 382
        for x0, x1, y in ((284, 322, 300), (330, 364, 254), (372, 412, 286), (420, 450, 240), (458, 486, 304), (494, 526, 262), (530, 552, 306)):
            q = rect(x0, y, x1, b); white(q); pl([q[3], q[0], q[1], q[2]], 1.8, 4, False); tops.append(((x0 + x1) / 2, y))
            for j in range(int((b - y) / 18)):
                for i in range(int((x1 - x0) / 13)):
                    if U(0, 1) < .72: ln((x0 + 7 + i * 13, y + 11 + j * 18), (x0 + 12 + i * 13, y + 11 + j * 18), 2.6, 0)
            zig(rect(x1 - 7, y + 3, x1, b - 2), 4, 86, 1.6, 1)
        P = [(x, y - 16) for x, y in (tops[0], tops[1], tops[2], tops[3], tops[5])]
        for (x, y), (u, v) in zip(P, P[1:]): n = int(math.dist((x, y), (u, v)) / 9); [ln((x + (u - x) * i / n, y + (v - y) * i / n), (x + (u - x) * (i + .5) / n, y + (v - y) * (i + .5) / n), 1.8, 0) for i in range(n)]
        for x, y in P: ln((x, y + 16), (x, y + 4), 1.8, 0); g = Point(x, y).buffer(5); white(g); wash(g, RED, (0, 0), .6); rim(g, 1.6, .2)
        for x, y in (P[1], P[3]):
            for r in (10, 16): el((x, y), r, r, 1.6, .22, 0, -2.25)
        pl(w, 2.4, 10, True, 1); ln((415, 186), (415, 384), 2.2, 4, 1); ln((262, 390), (568, 389), 2.2, 6)
    put_behind(city); finish('intern', 640, 420, 'art', 172)


if __name__ == '__main__': intern()
