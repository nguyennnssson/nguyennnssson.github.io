"""The people of the street, posed as skeletons in metres. x is the way they face, y is up, z is away from us"""
import math
from solid import Body

SKIN, HAIR, INK = '#e8b48e', '#37302d', '#3a3431'
V = lambda *a: tuple(a)
add = lambda a, b: tuple(i + j for i, j in zip(a, b))
mix = lambda a, b, t: tuple(i + (j - i) * t for i, j in zip(a, b))


def bend(a, b, l1, l2, pole):
    """where the knee or elbow goes between two ends; pole says which way it points"""
    d = [j - i for i, j in zip(a, b)]; L = math.sqrt(sum(i * i for i in d)); L2 = min(L, (l1 + l2) * .999); u = [i / L for i in d]
    if L > L2: b = tuple(i + j * L2 for i, j in zip(a, u))
    m = (l1 * l1 - l2 * l2 + L2 * L2) / (2 * L2); h = math.sqrt(max(0, l1 * l1 - m * m)); k = sum(i * j for i, j in zip(pole, u)); p = [i - k * j for i, j in zip(pole, u)]; n = math.sqrt(sum(i * i for i in p)) or 1
    return tuple(a[i] + u[i] * m + p[i] / n * h for i in range(3)), b


def head(b, c, yaw=0, nod=0, hair='short', old=0):
    """c is the middle of the skull; yaw turns the face towards us (negative z)"""
    ca, sa = math.cos(yaw), math.sin(yaw); cn, sn = math.cos(nod), math.sin(nod)
    def f(x, y, z=0): x, y = x * cn + y * sn, -x * sn + y * cn; return (c[0] + x * ca - z * sa, c[1] + y, c[2] + x * sa + z * ca)
    b.group(SKIN, 0, 1.75); b.limb(f(-.02, -.07), f(-.045, -.17), .046, .05)
    b.egg(f(0, .015), (.094, .105, .078), yaw, -nod, .03); b.egg(f(.036, -.055), (.058, .062, .056), yaw, -nod, .045)
    b.limb(f(.088, .015), f(.108, -.022), .009, .0145, .018); b.egg(f(.076, .034), (.018, .012, .05), yaw, -nod, .02); b.egg(f(.082, -.058), (.017, .013, .026), yaw, -nod, .014); b.egg(f(.07, -.098), (.024, .02, .026), yaw, -nod, .025)
    for z in (-1, 1): b.egg(f(.058, -.02, z * .042), (.022, .024, .02), yaw, -nod, .025); b.egg(f(-.012, -.008, z * .079), (.02, .032, .011), yaw, -nod, .008)
    for z in (-1, 1):
        b.wire([f(.098, .011, z * .016), f(.09, .015, z * .034), f(.077, .008, z * .052)], 1.35); b.wire([f(.105, .038, z * .014), f(.094, .046, z * .034), f(.078, .04, z * .054)], 1.2)
    b.wire([f(.103, -.06, -.022), f(.108, -.063, 0), f(.103, -.06, .022)], 1.15); b.wire([f(.112, -.032, -.014), f(.117, -.036, 0)], .9)
    if hair:
        b.group(hair_c := '#8d8a86' if old else HAIR, 0, .62); b.egg(f(-.02, .038), (.1, .098, .088), yaw, -nod, .02); b.egg(f(-.05, -.01), (.068, .085, .08), yaw, -nod, .03); b.egg(f(.045, .085), (.055, .032, .072), yaw, -nod, .03)
        if hair == 'tail': b.limb(f(-.1, .05), f(-.16, .0), .03, .034, .02); b.limb(f(-.16, .0), f(-.17, -.17), .034, .012, .03)
        if hair == 'bun': b.egg(f(-.115, -.01), (.045, .045, .045), yaw, 0, .02)
        if hair == 'long':
            b.limb(f(-.06, .0, -.05), f(-.075, -.24, -.045), .045, .03, .04); b.limb(f(-.075, .0, .03), f(-.09, -.25, .03), .05, .03, .04)
    return f


def nonla(b, f, colour='#e3c47c'):
    """leaf hat with its chin ribbon"""
    c = f(-.005, .055); b.group(colour, 0, 1.0); b.add(4, [*c, .225, .15, .006, 0, 0], 0); p = c
    for r in (.35, .55, .75, .93): b.wires.append(([(p[0] + math.cos(i / 24 * 6.283) * .232 * r, p[1] + .154 * (1 - r) + .004, p[2] + math.sin(i / 24 * 6.283) * .232 * r) for i in range(25)], .75))
    b.group('#c2525e'); b.limb(f(-.005, .03, -.082), f(.055, -.115, -.02), .005, .005, 0)


def cap(b, f, c):
    b.group(c, 0, .95); b.egg(f(-.012, .05), (.13, .122, .114), 0, 0, .01); b.group(c, 0, .8); b.limb(f(.085, .032, -.045), f(.19, .012, -.026), .012, .008, .02); b.limb(f(.09, .034), f(.2, .012), .012, .008, .02); b.limb(f(.085, .032, .045), f(.19, .012, .026), .012, .008, .02)


def hand(b, w, tip, c=SKIN):
    b.group(c, 0, 1.3); b.limb(w, mix(w, tip, .6), .024, .033, .02); b.limb(mix(w, tip, .5), tip, .03, .02, .02)


def sleeve(b, sh, el, wr, c, r=(.062, .05, .038), cut=1.):
    """an arm in its sleeve; cut below 1 leaves the forearm bare"""
    if cut < 1: b.group(SKIN, 0, 1.3); b.limb(mix(sh, el, .5), el, .04, .037); b.limb(el, wr, .037, .025); b.group(c, 1); b.limb(sh, mix(sh, el, .62), r[0], r[1] + .006, .04)
    else: b.group(c, 1); b.limb(sh, el, r[0], r[1], .04); b.limb(el, mix(el, wr, .93), r[1], r[2], .045)


def torso(b, hip, chest, neck, wide, c, belly=.0, hem=0, dark=1.):
    """hips to shoulders in one shirt; wide is half the shoulder width"""
    b.group(c, 1, dark); b.egg(hip, (.12 + belly, .13, .155), 0, 0, .06); b.egg(mix(hip, chest, .5), (.112 + belly, .16, .14), 0, 0, .1); b.egg(chest, (.118, .17, .158), 0, 0, .1)
    b.limb(add(neck, (-.012, -.055, -wide)), add(neck, (-.012, -.055, wide)), .056, .056, .08); b.limb(add(neck, (0, -.06, 0)), add(neck, (0, -.01, 0)), .07, .055, .05)
    if hem: b.limb(add(hip, (0, -.02, -.07)), add(hip, (-.005, -hem, -.085)), .115, .1, .06); b.limb(add(hip, (0, -.02, .07)), add(hip, (-.005, -hem, .085)), .115, .1, .06)


def trouser(b, h, k, a, c, r=(.092, .068, .058), dark=.6):
    b.group(c, 1, dark); b.limb(h, k, r[0], r[1], .05); b.limb(k, mix(k, a, .93), r[1], r[2], .05)


def shoe(b, a, pitch, c='#7a4f38', bare=True, way=0):
    f = lambda x, y: add(a, ((x * math.cos(pitch) - y * math.sin(pitch)) * math.cos(way), x * math.sin(pitch) + y * math.cos(pitch), (x * math.cos(pitch) - y * math.sin(pitch)) * math.sin(way)))
    if bare: b.group(SKIN, 0, 1.3); b.limb(add(a, (0, .07, 0)), f(-.01, .0), .032, .034, .02); b.limb(f(-.01, -.012), f(.13, -.03), .036, .024, .03)
    b.group(c, 0, .7); b.limb(f(-.045, -.047), f(.15, -.052), .024, .022, .02) if bare else (b.limb(f(-.03, -.012), f(.15, -.036), .047, .034, .03), b.limb(f(-.045, -.047), f(.17, -.05), .024, .02, .02))


def step(t, reach=.3, lift=.085, duty=.62):
    """one foot through a stride: on the ground it slides straight back, in the air it swings forward"""
    t %= 1
    if t < duty: u = t / duty; return reach * (1 - 2 * u), 0, .28 * max(0, 1 - u * 7) - .75 * max(0, (u - .72) / .28) ** 1.6
    u = (t - duty) / (1 - duty); e = u * u * (3 - 2 * u); return reach * (2 * e - 1), lift * math.sin(math.pi * u) ** .9 * (1 - .25 * u), -.75 * (1 - u) ** 2 + .28 * u ** 2


def ganh(t):
    """street vendor with a carrying pole, one full stride as t goes from 0 to 1"""
    b = Body(); w = 6.28318; up = .012 * math.cos(2 * w * t); sway = .012 * math.sin(w * t); hip = (0, .83 + up, sway)
    for s, ph in ((1, .5), (-1, 0)):                      # far leg, near leg
        x, y, p = step(t + ph); a = (x * .95 - .01 - .06 * max(0, -p), .075 + y + max(0, -p) * .09, s * .075); h = (.0, hip[1] - .02, hip[2] + s * .08); k, a = bend(h, a, .4, .39, (1, .12, 0)); trouser(b, h, k, a, '#3f3c48', (.095, .078, .082), .52); shoe(b, a, p)
    lean = .05; chest = (lean, 1.13 + up, sway * .4); neck = (lean + .035, 1.33 + up, 0); tw = .035 * math.sin(w * t)
    torso(b, add(hip, (0, .05, 0)), chest, neck, .125, '#a8475f', .012, .2)
    # pole across the near shoulder, bending a little with each step
    dip = .014 * math.cos(2 * w * t + .9); pz = -.12; pole = lambda x: (lean + x, 1.405 + up - .1 * (abs(x) / .82) ** 2 * (1 + dip * 9), pz)
    b.group('#a97c4c', 0, .95); P = [pole(-.82 + i * .164) for i in range(11)]
    for i in range(10): b.limb(P[i], P[i + 1], .0165, .0165, .008)
    # near hand steadies the pole in front, far arm swings
    sh = (neck[0] - .02 + tw, neck[1] - .06, -.17); wr = add(pole(.27), (0, -.035, -.012)); el, wr = bend(sh, wr, .27, .25, (.25, -1, -.45)); sleeve(b, sh, el, wr, '#a8475f'); hand(b, wr, add(pole(.29), (.012, .012, -.005)))
    sh = (neck[0] - .02 - tw, neck[1] - .06, .165); q = .42 * math.sin(w * t); wr = (sh[0] + .44 * math.sin(q) + .07, sh[1] - .44 * math.cos(q), .24); el, wr = bend(sh, wr, .27, .25, (-1, -.1, .2)); sleeve(b, sh, el, wr, '#a8475f'); hand(b, wr, add(wr, (.025, -.085, 0)))
    f = head(b, (neck[0] + .035, 1.5 + up, .0), -.42, .06, 'bun'); nonla(b, f)
    # baskets swing behind the step
    for s in (1, -1):
        top = pole(s * .79); q = .05 * math.sin(w * t - 1.1) ; c = (top[0] + math.sin(q) * .8, top[1] - .83 + .012 * math.cos(2 * w * t - .6), pz + .012 * math.sin(w * t))
        b.group('#c99d55', 0, .85); b.add(6, [*c, .235, .19, 0, 0, 0, .03], 0); b.ring_flat = 0
        for i in range(5):                                # woven bands
            r = [.235, .232, .215, .18, .125][i]; y = [.025, -.035, -.085, -.13, -.165][i]; b.wire([(c[0] + math.cos(j / 28 * 6.283) * r * 1.03, c[1] + y, c[2] + math.sin(j / 28 * 6.283) * r * 1.03) for j in range(29)], .7 if i else 1.7)
        for i in range(18): a = i / 18 * 6.283; b.wire([(c[0] + math.cos(a + (j - 2) * .06) * r_ * 1.03, c[1] + y_, c[2] + math.sin(a + (j - 2) * .06) * r_ * 1.03) for j, (r_, y_) in enumerate(((.235, .02), (.23, -.05), (.2, -.11), (.13, -.165)))], .6)
        fruit = '#e07a35' if s > 0 else '#7fa53c'
        for ring, k, y in ((.145, 8, .035), (.075, 5, .09), (0, 1, .135)):
            for i in range(k): a = i / k * 6.283 + ring * 9; b.group(fruit); b.egg((c[0] + math.cos(a) * ring, c[1] + y, c[2] + math.sin(a) * ring), (.056, .052, .056), 0, 0, 0)
        for i in range(4): a = .785 + i * 1.571; b.wire([(top[0], top[1] - .01, top[2]), (c[0] + math.cos(a) * .235, c[1] + .03, c[2] + math.sin(a) * .235)], 1.15)
    return b


def cyclo(t):
    """man pedalling a cyclo; wheels and pedals turn once as t goes from 0 to 1"""
    b = Body(); w = 6.28318; q = -w * t; R = .33
    def wheel(x, z, spin):
        b.group('#2e2c2c', 0, .5); b.ring((x, R, z), R - .018, .018); b.group('#c9ccca'); b.ring((x, R, z), R - .045, .008); b.limb((x, R, z - .035), (x, R, z + .035), .028, .028, 0)
        for i in range(10): a = i / 10 * w + spin; b.wire([(x + math.cos(a) * .03, R + math.sin(a) * .03, z + (.03 if i % 2 else -.03)), (x + math.cos(a + .12) * (R - .05), R + math.sin(a + .12) * (R - .05), z)], .65)
    wheel(-1.02, 0, q * 1.0); wheel(.62, .43, q); wheel(.62, -.43, q + .1)
    # frame
    b.group('#5b6f78', 0, .8); bar = lambda a, c, r=.017: b.limb(a, c, r, r, .01); bb = (-.5, .35, 0); seat = (-.72, 1.02, 0)
    for z in (-.05, .05): bar((-1.02, R, z), (bb[0], bb[1], z * .5), .011); bar((-1.02, R, z), (-.7, .9, z * .4), .011)
    bar(bb, seat, .019); bar(bb, (-.12, .5, 0), .02); bar((-.68, .86, 0), (-.2, .8, 0), .02); bar((.62, R, -.43), (.62, R, .43), .018); bar((-.12, .5, -.28), (.62, .37, -.3), .016); bar((-.12, .5, .28), (.62, .37, .3), .016); bar((-.12, .5, -.28), (-.12, .5, .28), .016); bar((-.2, .95, -.27), (-.12, .5, -.28), .014)
    b.group('#4a3a30', 0, .5); b.egg((-.76, 1.045, 0), (.13, .035, .085), 0, 0, .02); b.limb((-.7, 1.045, 0), (-.58, 1.04, 0), .035, .022, .03)
    b.group('#5b6f78', 0, .8); b.wire([(-1.02 + math.cos(a) * .385, R + math.sin(a) * .385, 0) for a in [i / 14 * 2.5 + .55 for i in range(15)]], 2.2)
    b.ring((bb[0], bb[1], -.03), .085, .009); b.wire([(-1.02, R + .04, -.03), (bb[0], bb[1] + .085, -.03)], 1); b.wire([(-1.02, R - .04, -.03), (bb[0], bb[1] - .085, -.03)], 1)
    # driver
    hip = (-.76, 1.12, 0); foot = {}
    for s in (1, -1):
        a = q + (0 if s < 0 else math.pi) ; ped = (bb[0] + .165 * math.cos(a), bb[1] + .165 * math.sin(a), s * .1); b.group('#5b6f78', 0, .8); b.limb((bb[0], bb[1], s * .05), (ped[0], ped[1], s * .06), .013, .013, 0); b.box((ped[0], ped[1] - .012, s * .11), (.045, .011, .04)); an = (ped[0] - .055, ped[1] + .085, s * .1); h = (hip[0] + .02, hip[1] - .02, s * .085); k, an = bend(h, an, .45, .44, (1, .5, s * .12)); trouser(b, h, k, an, '#51688c', (.093, .07, .055), .72); shoe(b, an, -.1 - .22 * math.sin(a), '#5a4032', False)
    rock = .008 * math.sin(q); chest = (-.68, 1.41, rock); neck = (-.6, 1.62, rock)
    torso(b, add(hip, (.0, .05, 0)), chest, neck, .155, '#dcd6bd', .015, .05)
    for s in (1, -1): sh = (neck[0] - .02, neck[1] - .06, s * .195 + rock); wr = (-.2, 1.12, s * .2); el, wr = bend(sh, wr, .29, .27, (-.4, -1, s * .4)); sleeve(b, sh, el, wr, '#dcd6bd', (.066, .056, .05), .5); hand(b, wr, (-.145, 1.1, s * .2))
    f = head(b, (neck[0] + .065, 1.785, rock), -.42, .08, 'short'); cap(b, f, '#66734a')
    # passenger seat, padded, with a deep inside
    b.group('#5b6f78', 0, .8); b.limb((-.17, 1.09, -.3), (-.17, 1.09, .3), .017, .017, 0)
    red = '#b8402f'; b.group(red, 0, .92); b.box((-.08, .84, 0), (.055, .25, .3), 0, .22, .045); b.box((.17, .62, 0), (.27, .075, .3), 0, 0, .05, .02)
    for z in (-.32, .32): b.group(red, 0, .92); b.box((.12, .76, z), (.3, .055, .035), 0, -.06, .03); b.box((.15, .6, z), (.29, .17, .018), 0, 0, .015, .03)
    b.group('#a9814f', 0, .9); b.box((.62, .4, 0), (.24, .014, .27), 0, -.12, .01); b.group('#5b6f78', 0, .8); b.limb((.86, .37, -.27), (.86, .37, .27), .017, .017, 0)
    for z in (-.43, .43): b.group('#5b6f78', 0, .85); b.add(5, [.62, R, z, .385, .045, 0, 0, 0, 1., .5, 2.75], 0)
    # folding hood
    b.group('#2f68a8', 1, .9); b.add(5, [-.03, 1.13, 0, .62, .35, 0, 0, 0, 1.18, .42, 2.42], 0)
    for a in (.44, .83, 1.22, 1.62, 2.01, 2.4):
        x, y = -.03 + math.cos(a) * .625, 1.13 + math.sin(a) * .625 / 1.18; b.wire([(x, y, -.355), (x, y, .355)], 1.1)
        for z in (-.35, .35): b.wire([(-.12, 1.1, z), (x, y, z)], 1.3)
    return b


def guest(kind):
    """student on a low plastic stool, facing +x, drink in hand"""
    b = Body(); hip = (0, .42, 0); a = kind == 0
    top, legs = ('#f2efe6', '#4c5a78') if a else ('#7fb0dc', '#574f55')
    for s in (1, -1): h = (.02, .4, s * .09); an = (.4 + (.05 if s > 0 else -.03), .075, s * (.12 if a else .1)); k, an = bend(h, an, .4, .39, (.2, 1, s * .25)); trouser(b, h, k, an, legs, (.088, .066, .05), .68); shoe(b, an, 0, '#d9d4c8' if a else '#8a4b3c', False)
    lean = .1 if a else .06; chest = (lean * .7, .71, 0); neck = (lean + .02, .92, 0); torso(b, add(hip, (0, .04, 0)), chest, neck, .13, top, .0, .03)
    sh = (neck[0] - .02, neck[1] - .06, .165); wr = (.38, .66, .1); el, wr = bend(sh, wr, .26, .24, (-.3, -1, .4)); sleeve(b, sh, el, wr, top, (.058, .05, .035), .5); hand(b, wr, (.45, .645, .08))
    c = (.37, .86, -.09); sh = (neck[0] - .02, neck[1] - .06, -.165); wr = (c[0] - .05, c[1] - .03, -.12); el, wr = bend(sh, wr, .26, .24, (.1, -1, -.35)); sleeve(b, sh, el, wr, top, (.058, .05, .035), .5); hand(b, wr, (c[0] + .02, c[1] + .0, -.12))
    b.group('#d98a35'); b.limb((c[0], c[1] - .05, c[2]), (c[0], c[1] + .05, c[2]), .026, .033, 0); b.group('#f7f4ea'); b.limb((c[0], c[1] + .05, c[2]), (c[0] + .035, c[1] + .15, c[2]), .005, .005, 0)
    f = head(b, (neck[0] + .035, 1.085, 0), -.5 if a else -.35, .04, 'tail' if a else 'long')
    if a: cap(b, f, '#d8c39a')
    return b


def keeper(kind):
    """someone behind the counter, seen from the front"""
    b = Body(); top = ('#8b6f9c', '#6f7f63', '#97704f', '#4f7486')[kind % 4]; neck = (.02, 1.33, 0); torso(b, (0, .9, 0), (0, 1.12, 0), neck, .15, top, .02)
    for s in (1, -1): sh = (0, 1.27, s * .185); wr = (.27, 1.0, s * .1); el, wr = bend(sh, wr, .27, .25, (-.2, -1, s * .6)); sleeve(b, sh, el, wr, top, (.062, .052, .04), .55); hand(b, wr, (.33, .99, s * .05))
    f = head(b, (.045, 1.5, 0), .18 * (-1) ** kind, .1, 'short' if kind % 2 else 'bun', kind == 2)
    if kind % 2 == 0: nonla(b, f)
    return b
