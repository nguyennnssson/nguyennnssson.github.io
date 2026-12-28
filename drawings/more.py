"""The two jobs, three awards and three link logos."""
from things import *
CREAM, INKBLUE = '#f6dc98', '#5c86bd'


def put_behind(f):
    t = under(lambda: None); FINE[0] = .56; PART[0] += 1; f(); PART[0] -= 1; front(t); FINE[0] = .74


def stage_():
    start(97); FINE[0] = .74
    # the stage, and somebody with a microphone
    ln((40, 470), (604, 468), 1.9, 16, 1); ln((44, 488), (600, 486), 1.7, 10); zig([(48, 472), (598, 470), (598, 485), (48, 487)], 4.4, 84, 1.4, 1)
    p = Pose((0, .92, 0), pelvis=(0, 0, .04), chest=(-.03, .12, -.03), head=(-.02, .1, 0), foot=((-.1, .09, .0), (.13, .09, .05)), toes=((0, -.25), (0, .35)), hand=((-.05, 1.33, .2), (.58, 1.5, .22)), elbow=((-.9, -1, 0), (.2, -1, -.4)), grip=(((.45, .75, .25), (.6, -.2, .4), 1.1), ((.95, .3, .1), (0, -.35, 1), .12)))
    def mic(s, a): c = a['P'][ID['finger3-2.R']] * .5 + a['P'][ID['finger1-2.R']] * .5; m = a['H']([0, 0, 0]) * 0 + c; u_ = un(np.array([.12, .95, -.1])); s.tube([m - u_ * .06, m + u_ * .075], .013); s.ball(m + u_ * .095, (.026, .028, .026), np.eye(3), PROP_, 100 + s.solid + 1); s.solid += 1; s.outline |= {100 + s.solid}; return {s.solid: '#55555c'}
    one(172, 470, 122, p, outfit(top=dict(sleeve=.42, loose=.85)), yaw=.05, turn=1.0, tone=RED, w=1.55, more=mic)
    q = [(492, 398), (546, 396), (540, 468), (500, 468)]; white(q); pl(q, 1.7, 4, True, .4); ln((486, 396), (552, 393), 2, 4, 1); zig([(526, 400), (544, 400), (538, 466), (526, 466)], 4, 84, 1.4, 1)
    # the room, from the last row: heads and two hands up
    W_ = [(outfit(top=dict(sleeve=.4, loose=.9)), 'short'), (outfit('female_young', 1.6, top=dict(sleeve=.36, loose=.8)), 'long'), (outfit('male_young', 1.66, top=dict(sleeve=.45, loose=1.)), 'short'), (outfit('female_young', 1.62, top=dict(sleeve=.4, loose=.8)), 'tail')]
    for row, (y, k, n) in enumerate(((524, 112, 9), (560, 138, 8))):
        for i in range(n):
            x = 44 + (i + .5 * (row % 2) + U(-.08, .08)) * 548 / (n - .5); up = (row, i) in ((0, 6), (1, 2)); (r, g), hr = W_[(i * 3 + row) % 4 if not up else 0]; hy = r.V[:13380, 1].max() - .11
            p = Pose((0, .93, 0), head=(.03, (0, .2, -.15)[(i + row) % 3], 0), hand=((-.3, 1.9, .06), (.24, .9, .1)) if up else ((-.24, .9, .1), (.24, .9, .1)), shrug=(.3, 0) if up else (0, 0), elbow=((-1, 0, .2), (.5, -.5, -1)), grip=(((0, 1, 0), (0, 0, 1), .15), (None, None, .3)))
            c = (None, INKBLUE, None, None, YEL, None, None, None, GRN)[(i * 2 + row * 3) % 9]; one(x, y + hy * k, k, p, (r, dict(top=g['top'])), turn=-math.pi / 2, hair=hr, tone=c, legs=None, w=1.5, face=False)
    cut_ = box(-50, 592, 900, 900); white(cut_)

    def screen():
        q = [(262, 204), (470, 198), (474, 338), (266, 344)]; pl(q, 2.3, 8, True, .8); pl([(270, 212), (463, 206), (466, 331), (273, 336)], 1.6, 2)
        wash([(276, 218), (458, 212), (460, 324), (280, 330)], INKBLUE, (0, 0), 6, .25); w = letters('CIGNS', None, 34); g = [(368 - w / 2 - 10, 238), (368 + w / 2 + 12, 236), (368 + w / 2 + 13, 290), (368 - w / 2 - 10, 293)]; white(g); letters('CIGNS', (369 - w / 2, 283), 34, 4.4, -.02)
        for x in (290, 446): ln((x, 200), (x, 176), 1.7, 3)
        for s, x0 in ((1, 40), (-1, 604)):                                          # curtains, only suggested
            for i in range(7): x = x0 + s * i * 11; cv([(x, 184), (x + s * 5, 270), (x - s * i * 3, 360), (x - s * i * 5.5, 466)], 1.8, .8)
        ln((30, 184), (614, 180), 2.2, 10, 1); cv([(40 + i * 17.6, 186 + (12 if i % 2 else 1)) for i in range(33)], 1.7)
    put_behind(screen); finish('stage', 640, 420, 'art', 172)


def medal():
    start(5); FINE[0] = .9
    for q, c in (([(92, 14), (126, 10), (168, 104), (138, 116)], RED), ([(208, 10), (174, 12), (132, 104), (160, 118)], None)): white(q); c and wash(q, c, (1, 1), 2, .2); pl(q, 1.9, 5, True, .4); zig([q[1], q[2], ((q[2][0] + q[3][0]) / 2, 110), ((q[0][0] + q[1][0]) / 2, 14)], 5, 70, 1.4, 1)
    g = Point(150, 158).buffer(52); white(g); wash(affinity.scale(g, .94, .94), YEL, (3, 2), 4, .2); el((150, 158), 52, 52, 2.1, 1.7); el((150, 158), 42, 42, 1.6, 1.1)
    st = [(150 + math.cos(-1.571 + i * .6283) * (27 if i % 2 == 0 else 12), 159 + math.sin(-1.571 + i * .6283) * (27 if i % 2 == 0 else 12)) for i in range(10)]; white(st); pl(st, 1.9, 3); zig([(170, 124), (194, 146), (190, 184), (166, 204), (176, 160)], 4.4, 60, 1.5, 2)
    FINE[0] = .74; finish('medal', 300, 224, 'art')


def bars():
    start(6); FINE[0] = .9; ln((24, 206), (280, 204), 2, 10, 1)
    for i in range(9):
        x = 36 + i * 26; h = 18 + i * i * 1.75 + i * 5; q = rect(x, 204 - h, x + 17, 204); white(q); i == 7 and wash(q, YEL, (1, 1), 2, .1); pl(q, 1.8, 4); i != 7 and zig(q, 4.6, 62, 1.4, 1)
        if i == 7: ln((x + 8, 204 - h), (x + 8, 204 - h - 46), 1.9, 2); f = [(x + 8, 204 - h - 46), (x - 24, 204 - h - 37), (x + 8, 204 - h - 26)]; wash(f, RED, (0, 0), 1.5); pl(f, 1.7, 2)
    FINE[0] = .74; finish('bars', 300, 224, 'art')


def cert():
    start(7); FINE[0] = .9; q = [(46, 34), (250, 26), (258, 186), (54, 196)]; pl(q, 2.1, 9, True, .7); pl([(58, 45), (240, 38), (246, 176), (64, 184)], 1.4, 3)
    for i, (t, c) in enumerate((('X', GRN), ('W', INKBLUE), ('P', RED))):
        x = 80 + i * 52; b = [(x, 66 - i * 2), (x + 36, 64 - i * 2), (x + 38, 102 - i * 2), (x + 1, 104 - i * 2)]; wash(b, c, (1, 1), 2, .1); pl(b, 1.8, 4); 
        if t == 'W': pl([(x + 9, 74), (x + 14, 92), (x + 19, 78), (x + 24, 92), (x + 29, 73)], 2.4, 0, False)
        else: w = letters(t, None, 18); letters(t, (x + 19 - w / 2, 94 - i * 2), 18, 2.6)
    for y, a in ((128, 200), (142, 184), (156, 150)): ln((82, y), (a, y - 3), 1.6, 3)
    for s in (-1, 1): r = [(222 + s * 3, 168), (222 + s * 14, 206), (222 + s * 6, 200), (222 - s * 2, 206)]; white(r); pl(r, 1.6, 2)
    g = Point(222, 156).buffer(17); white(g); wash(g, YEL, (1, 1), 2); el((222, 156), 17, 17, 1.9, 1.5); el((222, 156), 10, 10, 1.4)
    FINE[0] = .74; finish('cert', 300, 224, 'art')


# ------------------------------------------------------------------ link logos on a 100 x 100 sheet
def github():
    start(11); FINE[0] = 1.25; g = Point(50, 50).buffer(43)
    c = Polygon(curve([(30, 24), (39, 28), (50, 26.5), (61, 28), (70, 24), (72, 36), (76, 46), (72, 58), (61, 64), (63, 72), (62, 92), (38, 92), (38, 80), (26, 79), (19, 69), (28, 72), (38, 74), (39, 64), (28, 58), (24, 46), (28, 36)], 2, True)).buffer(0).intersection(g)
    d = g.difference(c); dark(d, .8, 62); white(c.buffer(.6)); el((50, 50), 43, 43, 2.2, 1.6); rim(c, 1.6, .2, .1); FINE[0] = .74; finish('github', 100, 100, 'art')


def linkedin():
    start(12); FINE[0] = 1.25; q = box(10, 10, 90, 90).buffer(3); wash(q, '#3f78b8', (1, 1), 2, .1); rim(q, 2, .4, .1); rim(q.buffer(-1.5), 1.2, .5)
    for g in (box(24, 41, 35, 76), Point(29.5, 28).buffer(6.5), Polygon([(43, 41), (53.5, 41), (53.5, 46), (62, 40), (71, 41), (77, 49), (77, 76), (66, 76), (66, 55), (61, 50), (54.5, 54), (54, 76), (43, 76)])): white(g); rim(g, 1.5, .25, .1)
    FINE[0] = .74; finish('linkedin', 100, 100, 'art')


def gmail():
    start(13); FINE[0] = 1.25; o = [(7, 22), (17, 16), (50, 43), (83, 16), (93, 22), (93, 82), (75, 82), (75, 45), (50, 65), (25, 45), (25, 82), (7, 82)]
    for q, c in (([(7, 30), (25, 45), (25, 82), (7, 82)], '#4b83d0'), ([(93, 30), (75, 45), (75, 82), (93, 82)], '#3f9a62'), ([(17, 16), (50, 43), (83, 16), (90, 20), (90, 33), (50, 65), (10, 33), (10, 20)], '#d9483a')): wash(q, c, (.5, .5), 1.2)
    pl(o, 2, 2, True, .4); ln((25, 82), (75, 81.5), 1.5, 2); ln((25, 45), (24, 28), 1.4, 1); ln((75, 45), (76, 28), 1.4, 1); FINE[0] = .74; finish('gmail', 100, 100, 'art')


if __name__ == '__main__': stage_(); medal(); bars(); cert(); github(); linkedin(); gmail()
