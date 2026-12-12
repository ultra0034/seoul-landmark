from lib import *

ROOF = ('h', '#767C9C', '#40455F')
ROOF2 = ('h', '#8A90AE', '#4C5170')
STONE = ('h', '#ECEAF4', '#B9B6CE')
STONE_D = ('h', '#D3D0E2', '#A19DBB')
RED = '#C9503E'
GREEN = ('h', '#53B79C', '#2F8C78')
WALL = ('h', '#FBF1DF', '#E6D3B4')
SHADOW = '#E2E2F2'
WATER = ('h', '#9CD3F5', '#5AA7E0')
GRASS = ('h', '#8FD18A', '#4FA56A')


def shadow(cx, w):
    return Part('shadow', [ellipse(cx, GROUND + 2, w / 2, 6, SHADOW)], 'growx', 0, dur=8)


def pillars(cx, y, w, h, n, pr=RED, beam=GREEN):
    s = [rect(cx - w / 2, y, w, h, WALL)]
    pw = max(4, w * 0.045)
    for k in range(n):
        x = cx - w / 2 + 2 + (w - 4 - pw) * k / (n - 1)
        s.append(rect(x, y, pw, h, pr))
    s.append(rect(cx - w / 2 - 2, y, w + 4, max(4, h * 0.16), beam))
    return s


def ridge(cx, y, w):
    return rect(cx - w / 2, y - 3, w, 4, '#363A52', r=2)


def gate_pavilion(cx, by, scale=1.0, t=10, step=5):
    """two-storey gate pavilion sitting on y=by. returns parts."""
    s = scale
    p = []
    p.append(Part('pillars1', pillars(cx, by - 28 * s, 150 * s, 28 * s, 6), 'grow', t))
    p.append(Part('roof1', [hanok_roof(cx, by - 24 * s, 210 * s, 34 * s, ROOF)], 'grow', t + step))
    p.append(Part('pillars2', pillars(cx, by - 72 * s, 104 * s, 20 * s, 5), 'grow', t + step * 2))
    p.append(Part('roof2', [hanok_roof(cx, by - 66 * s, 168 * s, 38 * s, ROOF2), ridge(cx, by - 104 * s, 104 * s)],
                  'grow', t + step * 3))
    return p


# ------------------------------------------------------------------ 1
def namsan_tower():
    cx = 200
    return [
        Part('cloudL', cloud(95, 150, 1.0), 'pop', 34, ('drift', 22)),
        Part('cloudR', cloud(305, 205, 0.8), 'pop', 38, ('drift', -18)),
        Part('hill', [mound(cx, GROUND, 290, 80, GRASS), mound(cx + 60, GROUND, 150, 42, ('h', '#A6DC9C', '#62B47A'))], 'grow', 0, dur=12),
        Part('shaft', [poly([(cx - 9, 274), (cx + 9, 274), (cx + 6, 160), (cx - 6, 160)], ('h', '#F3F2FA', '#B3B0D0')),
                       poly([(cx - 22, 280), (cx + 22, 280), (cx + 12, 262), (cx - 12, 262)], STONE_D)], 'grow', 8),
        Part('deck', [rect(cx - 26, 140, 52, 26, ('h', '#7E8BE6', '#4B58B5'), r=6),
                      rect(cx - 26, 149, 52, 6, '#D6DBFF'),
                      rect(cx - 18, 130, 36, 12, ('h', '#E9E8F6', '#AFACCB'), r=3),
                      rect(cx - 12, 166, 24, 6, STONE_D, r=2)], 'pop', 16),
        Part('antenna', [poly([(cx - 4, 132), (cx + 4, 132), (cx + 1.5, 70), (cx - 1.5, 70)], ('h', '#F1F0F9', '#A9A6C6')),
                         rect(cx - 7, 104, 14, 4, '#C9C6DE', r=2)], 'grow', 22),
        Part('light', [ellipse(cx, 68, 4.5, 4.5, '#FF5C6C')], 'pop', 28, ('blink', 14)),
    ]


# ------------------------------------------------------------------ 2
def gyeongbokgung():
    cx = 200
    p = [
        Part('mountain', [mound(cx + 20, GROUND - 40, 330, 110, ('h', '#C4E4BC', '#8CC59A'))], 'rise', 0, dur=12),
        Part('cloud', cloud(310, 140, 0.9), 'pop', 40, ('drift', -20)),
        shadow(cx, 260),
        Part('base1', [rect(cx - 125, GROUND - 16, 250, 16, STONE)], 'grow', 4),
        Part('base2', [rect(cx - 105, GROUND - 30, 210, 14, STONE_D), rect(cx - 14, GROUND - 30, 28, 30, '#CFCBE0')], 'grow', 8),
    ]
    by = GROUND - 30
    p.append(Part('pillars1', pillars(cx, by - 40, 176, 40, 8), 'grow', 12))
    p.append(Part('roof1', [hanok_roof(cx, by - 34, 250, 34, ROOF)], 'grow', 17))
    p.append(Part('pillars2', pillars(cx, by - 82, 132, 22, 6), 'grow', 22))
    p.append(Part('roof2', [hanok_roof(cx, by - 76, 214, 44, ROOF2), ridge(cx, by - 120, 132)], 'grow', 27))
    p.append(Part('bird1', [bird(110, 130, 1.1)], 'pop', 38, ('float', 6, 24)))
    p.append(Part('bird2', [bird(135, 115, 0.8)], 'pop', 42, ('float', 5, 28)))
    return p


# ------------------------------------------------------------------ 3
def sungnyemun():
    cx = 200
    base = [rect(cx - 95, GROUND - 74, 190, 74, STONE),
            rect(cx - 95, GROUND - 74, 190, 8, '#D9D6E8')]
    arch = [rect(cx - 20, GROUND - 40, 40, 40, '#4A4E69'), ellipse(cx, GROUND - 40, 20, 20, '#4A4E69')]
    # stone courses
    for k in range(3):
        base.append(rect(cx - 95, GROUND - 52 + k * 17, 190, 1.6, '#C9C6DC'))
    p = [Part('sun', sun(305, 110, 13), 'pop', 36, ('sway', 12, 40)),
         shadow(cx, 230),
         Part('base', base, 'grow', 0, dur=12),
         Part('arch', arch, 'grow', 6)]
    p += gate_pavilion(cx, GROUND - 74, 1.0, t=11)
    return p


# ------------------------------------------------------------------ 4
def lotte_tower():
    cx = 200
    L = [(cx - 32, GROUND), (cx, GROUND), (cx, 58), (cx - 6, 92)]
    R = [(cx, GROUND), (cx + 32, GROUND), (cx + 6, 92), (cx, 58)]
    left = bez(L, [(0, 0), (0, 0), (0, 0), (2, -14)], [(0, 0), (0, 0), (-2, 12), (-10, 120)], ('v', '#E3ECFF', '#B4C4F2'))
    left = bez([(cx - 32, GROUND), (cx, GROUND), (cx, 58), (cx - 6, 92)],
               [(0, 0), (0, 0), (0, 0), (2, -12)],
               [(0, 0), (0, 0), (-2, 12), (-14, 120)], ('v', '#EAF1FF', '#B7C7F4'))
    right = bez([(cx, GROUND), (cx + 32, GROUND), (cx + 6, 92), (cx, 58)],
                [(0, 0), (0, 0), (14, 120), (2, 12)],
                [(0, 0), (0, 0), (0, 0), (0, 0)], ('v', '#9DB0E8', '#6E83CF'))
    seams = [rect(cx - 22 + k * 0, GROUND - 60 - k * 55, 44 - k * 9, 2.2, '#D8E2FF') for k in range(4)]
    return [
        Part('cloudL', cloud(110, 200, 1.0), 'pop', 30, ('drift', 25)),
        Part('cloudR', cloud(285, 150, 0.85), 'pop', 34, ('drift', -20)),
        shadow(cx, 120),
        Part('podiumL', [rect(cx - 80, GROUND - 26, 54, 26, STONE, r=4)], 'grow', 4),
        Part('podiumR', [rect(cx + 26, GROUND - 18, 50, 18, STONE_D, r=4)], 'grow', 6),
        Part('tower', [left, right] + seams, 'grow', 2, dur=16),
        Part('crown', [poly([(cx - 5, 92), (cx + 5, 92), (cx, 46)], '#DDE6FF')], 'grow', 18),
        Part('star', [star(cx, 40, 9, '#FFD35A')], 'pop', 24, ('twinkle', 18)),
    ]


# ------------------------------------------------------------------ 5
def catmull(pts, k=0.18):
    """open smooth curve through pts -> (verts, ins, outs)"""
    n = len(pts); ins, outs = [], []
    for i in range(n):
        p0 = pts[max(i - 1, 0)]; p2 = pts[min(i + 1, n - 1)]
        tx, ty = (p2[0] - p0[0]) * k, (p2[1] - p0[1]) * k
        ins.append((-tx, -ty)); outs.append((tx, ty))
    return list(pts), ins, outs


def interp_y(pts, x):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            t = (x - x0) / (x1 - x0); t = t * t * (3 - 2 * t)
            return y0 + (y1 - y0) * t
    return pts[-1][1]


def ddp():
    top = [(54, 330), (66, 300), (104, 278), (156, 266), (206, 276), (246, 284), (290, 270), (326, 262), (348, 278), (356, 306), (352, 330)]
    v, i, o = catmull(top)
    v = v + [(340, GROUND), (66, GROUND)]
    i = i + [(0, 0), (0, 0)]; o = o + [(0, 0), (0, 0)]
    i[0] = (0, 6); o[-1] = (0, 0)
    body = bez(v, i, o, ('h', '#F4F5FA', '#A3A8C4'))
    # lighter top skin
    top2 = [(70, 304), (104, 284), (156, 272), (206, 282), (246, 290), (290, 276), (326, 268), (346, 282)]
    lo = [(x, y + 14) for x, y in reversed(top2)]
    v2, i2, o2 = catmull(top2)
    v3, i3, o3 = catmull(lo)
    skin = bez(v2 + v3, i2 + i3, o2 + o3, ('h', '#FFFFFF', '#CBCFE2'))
    # panel seams
    seams = []
    for x in range(84, 344, 14):
        y0 = interp_y(top, x) + 16
        if y0 < 312:
            seams.append(line([(x, y0), (x + 2, 312)], '#C3C7DB', 1))
    # glass band (curved)
    gt = [(78, 318), (140, 314), (210, 318), (280, 313), (338, 316)]
    gb = [(338, 330), (280, 328), (210, 332), (140, 329), (78, 332)]
    a1, b1, c1 = catmull(gt); a2, b2, c2 = catmull(gb)
    glass = bez(a1 + a2, b1 + b2, c1 + c2, ('h', '#56608F', '#2E3457'))
    glints = [rect(110 + k * 52, 320, 20, 2, '#8D97C9', r=1) for k in range(5)]
    # flowing highlight lines
    hl = []
    for k, off in enumerate([22, 31]):
        pts = [(x, interp_y(top, x) + off) for x in range(92, 336, 20)]
        pv, pi, po = catmull(pts)
        hl.append(line(pv, '#FFFFFF', 1.8, ins=pi, outs=po, trim=trim_anim(20 + k * 4, 16)))
    parts = [Part('cloud', cloud(290, 160, 0.9), 'pop', 36, ('drift', -18)),
             Part('plaza', [ellipse(203, GROUND + 2, 165, 7, SHADOW)], 'growx', 0, dur=8),
             Part('body', [body, skin] + seams, 'grow', 2, dur=16),
             Part('glass', [glass] + glints, 'growx', 12, dur=10),
             Part('lines', hl, 'none', 20)]
    for k, (x, y) in enumerate([(60, 326), (78, 330), (330, 329), (350, 324), (96, 333), (312, 333)]):
        parts.append(Part('rose%d' % k, [line([(x, GROUND), (x, y)], '#5FA77A', 2), ellipse(x, y - 3, 4, 4, '#FFFFFF'),
                                         ellipse(x, y - 3, 2.2, 2.2, '#FF9DB8')], 'grow', 30 + k * 3,
                          ('blink', 18 + k * 2)))
    return parts


# ------------------------------------------------------------------ 6
def b63():
    cx = 200
    L = poly([(cx - 34, GROUND - 14), (cx, GROUND - 14), (cx, 96), (cx - 22, 120)], ('v', '#FFE07A', '#F2B13A'))
    R = poly([(cx, GROUND - 14), (cx + 34, GROUND - 14), (cx + 30, 116), (cx, 96)], ('v', '#F3B64A', '#D9892A'))
    lines = []
    for k in range(9):
        y = 130 + k * 22
        lines.append(rect(cx - 30 + k * 0.2, y, 60, 1.6, '#FFF1B8'))
    return [
        Part('sun', sun(108, 118, 12), 'pop', 34, ('sway', 12, 40)),
        Part('water', [rect(60, GROUND - 14, 280, 14, WATER, r=7)], 'growx', 0, dur=10),
        Part('tower', [L, R] + lines, 'grow', 4, dur=16),
        Part('glint', [star(cx - 14, 112, 8, '#FFFFFF')], 'pop', 24, ('twinkle', 16)),
        Part('glint2', [star(cx + 18, 220, 6, '#FFFFFF')], 'pop', 30, ('twinkle', 22)),
        Part('wave', [line([(84, GROUND - 7), (110, GROUND - 7)], '#FFFFFF', 2), line([(270, GROUND - 7), (300, GROUND - 7)], '#FFFFFF', 2)],
             'fade', 20, ('drift', 10)),
    ]


# ------------------------------------------------------------------ 7
def gwanghwamun():
    cx = 200
    base = [rect(cx - 112, GROUND - 66, 224, 66, STONE), rect(cx - 112, GROUND - 66, 224, 7, '#D9D6E8')]
    arches = []
    for k, (dx, r) in enumerate([(-58, 13), (0, 17), (58, 13)]):
        h = 22 if r == 13 else 28
        arches += [rect(cx + dx - r, GROUND - h, 2 * r, h, '#4A4E69'), ellipse(cx + dx, GROUND - h, r, r, '#4A4E69')]
    p = [Part('mountain', [mound(cx - 30, GROUND - 40, 300, 100, ('h', '#C4E4BC', '#8CC59A'))], 'rise', 0, dur=12),
         shadow(cx, 260),
         Part('base', base, 'grow', 2, dur=12),
         Part('arches', arches, 'grow', 8)]
    p += gate_pavilion(cx, GROUND - 66, 1.05, t=12)
    p.append(Part('cloud', cloud(305, 130, 0.85), 'pop', 38, ('drift', -18)))
    return p


# ------------------------------------------------------------------ 8
def heunginjimun():
    cx = 200
    base = [rect(cx - 80, GROUND - 70, 160, 70, STONE), rect(cx - 80, GROUND - 70, 160, 7, '#D9D6E8'),
            rect(cx - 17, GROUND - 36, 34, 36, '#4A4E69'), ellipse(cx, GROUND - 36, 17, 17, '#4A4E69')]
    # ongseong: crescent wall in front
    v = [(cx - 125, GROUND), (cx - 118, GROUND - 34), (cx + 118, GROUND - 34), (cx + 125, GROUND)]
    wall = bez(v, [(0, 0), (0, 0), (0, 0), (0, 0)], [(0, 0), (0, 0), (0, 0), (0, 0)], STONE_D)
    crenels = [rect(cx - 116 + k * 20, GROUND - 42, 12, 9, ('h', '#D3D0E2', '#A19DBB'), r=1.5) for k in range(12)]
    p = [Part('sun', sun(300, 105, 12), 'pop', 34, ('sway', 12, 40)), shadow(cx, 260), Part('base', base, 'grow', 0, dur=12)]
    p += gate_pavilion(cx, GROUND - 70, 0.92, t=8)
    p.append(Part('ongseong', [wall], 'grow', 26))
    p.append(Part('crenels', crenels, 'grow', 30))
    p.append(Part('gatehole', [rect(cx - 14, GROUND - 24, 28, 24, '#4A4E69'), ellipse(cx, GROUND - 24, 14, 12, '#4A4E69')], 'pop', 34))
    return p


# ------------------------------------------------------------------ 9
def banpo_bridge():
    deck = [rect(40, 232, 320, 12, ('h', '#8D93B4', '#5C6285')), rect(40, 228, 320, 5, '#C6C9DE')]
    piers = [rect(x - 6, 244, 12, 70, STONE_D) for x in (100, 200, 300)]
    cols = ['#FF7A8A', '#FFB65C', '#FFE066', '#7EE0A1', '#6EC6FF', '#A48BFF']
    jets = []
    for k, x in enumerate(range(56, 356, 18)):
        c = cols[k % len(cols)]
        jets.append(line([(x, 240), (x + 12, 300)], c, 3, ins=[(0, 0), (-2, -36)], outs=[(10, 4), (0, 0)],
                         trim=trim_anim(18 + k, 10)))
    return [
        Part('moon', [ellipse(310, 110, 16, 16, '#FFE9A8'), ellipse(318, 104, 14, 14, '#F4F2FF')], 'pop', 32, ('float', 4, 40)),
        Part('water', [rect(30, 300, 340, 40, WATER, r=10)], 'growx', 0, dur=10),
        Part('piers', piers, 'grow', 4),
        Part('deck', deck, 'growx', 9, dur=10),
        Part('jets', jets, 'none', 16, ('pulse', 6, 14), pivot=(200, 240)),
        Part('ripple', [line([(80, 318), (120, 318)], '#FFFFFF', 2), line([(230, 326), (280, 326)], '#FFFFFF', 2)], 'fade', 26, ('drift', 12)),
    ]


# ------------------------------------------------------------------ 10
def bukchon():
    def house(cx, by, w):
        return [rect(cx - w * 0.36, by - w * 0.22, w * 0.72, w * 0.22, WALL),
                rect(cx - w * 0.1, by - w * 0.17, w * 0.2, w * 0.17, ('h', '#C9814E', '#9D5A33')),
                rect(cx - w * 0.33, by - w * 0.17, w * 0.12, w * 0.08, '#E8D2A8'),
                rect(cx + w * 0.21, by - w * 0.17, w * 0.12, w * 0.08, '#E8D2A8'),
                hanok_roof(cx, by - w * 0.2, w, w * 0.22, ROOF), ridge(cx, by - w * 0.42, w * 0.6)]
    return [
        Part('tower_far', [poly([(318, 170), (322, 170), (321, 120), (319, 120)], '#C7C6DE'), rect(314, 132, 12, 7, '#9FA9E6', r=2)], 'grow', 30),
        Part('hill', [mound(200, GROUND, 340, 120, ('h', '#DDEFD6', '#A9D3AA'))], 'rise', 0, dur=12),
        Part('alley', [poly([(185, GROUND), (215, GROUND), (205, 250), (197, 250)], ('v', '#EEE6D6', '#D8CBB3'))], 'grow', 4),
        Part('house_back', house(140, 266, 110), 'grow', 8),
        Part('house_back2', house(262, 258, 100), 'grow', 12),
        Part('house_mid', house(112, 312, 130), 'grow', 17),
        Part('house_front', house(290, 322, 140), 'grow', 22),
        Part('cloud', cloud(110, 130, 0.9), 'pop', 36, ('drift', 20)),
    ]


# ------------------------------------------------------------------ 11
def cheonggyecheon():
    bankL = poly([(40, GROUND), (40, 250), (150, 250), (172, GROUND)], STONE)
    bankR = poly([(228, GROUND), (250, 250), (360, 250), (360, GROUND)], STONE_D)
    stream = poly([(150, 250), (250, 250), (228, GROUND), (172, GROUND)], ('v', '#B6E2FA', '#5FAEE3'))
    stones = [rect(180 + k * 0, 270 + k * 22, 40 - k * 0, 7, '#F4F3FA', r=3.5) for k in range(3)]
    willow_trunk = rect(76, 190, 7, 60, ('h', '#B07B52', '#7C5234'))
    leaves = [ellipse(80, 182, 34, 22, ('h', '#A6DC9C', '#55A86F'))]
    drapes = [line([(56 + k * 9, 186), (54 + k * 9, 222 + (k % 2) * 8)], '#6DBB7E', 3) for k in range(6)]
    buildings = [rect(250, 150, 36, 100, ('h', '#DDE3F7', '#A9B3D9')), rect(292, 120, 44, 130, ('h', '#E7EBFA', '#B4BCE0')),
                 rect(60 + 150, 190, 0.1, 0.1, '#FFFFFF')]
    return [
        Part('buildings', buildings, 'grow', 0, dur=12),
        Part('bankL', [bankL], 'grow', 3), Part('bankR', [bankR], 'grow', 5),
        Part('stream', [stream], 'grow', 8),
        Part('ripples', [line([(186, 260), (214, 260)], '#FFFFFF', 2), line([(178, 318), (206, 318)], '#FFFFFF', 2)], 'fade', 22, ('drift', 8)),
        Part('stones', stones, 'pop', 14),
        Part('willow_trunk', [willow_trunk], 'grow', 16),
        Part('willow', leaves + drapes, 'pop', 20, ('sway', 3, 40), pivot=(80, 200)),
        Part('bird', [bird(320, 95, 1.1)], 'pop', 34, ('float', 6, 26)),
    ]


# ------------------------------------------------------------------ 12
def gyeonghoeru():
    cx = 200
    pond = [rect(40, 300, 320, 40, WATER, r=10)]
    base = [rect(cx - 120, 282, 240, 18, STONE)]
    cols = [rect(cx - 112 + k * 28.6, 236, 9, 46, STONE_D) for k in range(9)]
    p = [Part('cloud', cloud(110, 120, 0.95), 'pop', 38, ('drift', 18)),
         Part('pond', pond, 'growx', 0, dur=10),
         Part('base', base, 'grow', 4),
         Part('columns', cols, 'grow', 8),
         Part('floor', [rect(cx - 124, 228, 248, 9, ('h', '#B27A54', '#7E5236'))], 'growx', 12, dur=8),
         Part('pillars', pillars(cx, 196, 200, 32, 9), 'grow', 16),
         Part('roof', [hanok_roof(cx, 202, 280, 48, ROOF), ridge(cx, 154, 170)], 'grow', 21),
         Part('ripple', [line([(70, 318), (110, 318)], '#FFFFFF', 2), line([(270, 326), (320, 326)], '#FFFFFF', 2)], 'fade', 26, ('drift', 12))]
    return p


# ------------------------------------------------------------------ 13
def sebitseom():
    def blob(cx, by, w, h, g):
        return half_ellipse(cx, by, w / 2, h, g)
    return [
        Part('moon', [ellipse(305, 105, 15, 15, '#FFE9A8'), ellipse(313, 99, 13, 13, '#F4F2FF')], 'pop', 32, ('float', 4, 40)),
        Part('water', [rect(30, 296, 340, 44, WATER, r=10)], 'growx', 0, dur=10),
        Part('isle1', [blob(118, 300, 110, 66, ('h', '#FFE58A', '#F5B940')), rect(66, 298, 104, 6, '#F0F0F8', r=3)], 'grow', 6, ('float', 3, 36)),
        Part('isle2', [blob(220, 300, 120, 92, ('h', '#9FD8FF', '#5B9DEB')), rect(162, 298, 116, 6, '#F0F0F8', r=3)], 'grow', 11, ('float', 3, 44)),
        Part('isle3', [blob(310, 300, 80, 52, ('h', '#B6F0C9', '#5CC28B')), rect(272, 298, 76, 6, '#F0F0F8', r=3)], 'grow', 16, ('float', 3, 32)),
        Part('glow', [star(150, 250, 6, '#FFFFFF'), star(240, 225, 7, '#FFFFFF')], 'pop', 28, ('twinkle', 18)),
        Part('ripple', [line([(70, 322), (110, 322)], '#FFFFFF', 2), line([(250, 330), (300, 330)], '#FFFFFF', 2)], 'fade', 24, ('drift', 12)),
    ]


# ------------------------------------------------------------------ 14
def seokjojeon():
    cx = 200
    ST = ('h', '#FFF8EC', '#D9CBB2')
    cols = [rect(cx - 96 + k * 24.5, 214, 10, 86, ('h', '#FFFDF6', '#DCCFB8')) for k in range(9)]
    return [
        Part('tree_l', [rect(60, 270, 6, 50, '#8E6142'), ellipse(63, 262, 22, 28, GRASS)], 'pop', 28, ('sway', 2, 40), pivot=(63, 320)),
        Part('tree_r', [rect(334, 270, 6, 50, '#8E6142'), ellipse(337, 262, 22, 28, GRASS)], 'pop', 32, ('sway', 2, 44), pivot=(337, 320)),
        shadow(cx, 260),
        Part('steps', [rect(cx - 120, 324, 240, 16, ST), rect(cx - 108, 310, 216, 14, ('h', '#F4EAD6', '#CDBD9F'))], 'grow', 0),
        Part('wall', [rect(cx - 104, 214, 208, 96, ('h', '#F1E4CC', '#C9B694'))], 'grow', 5),
        Part('columns', cols, 'grow', 10),
        Part('entab', [rect(cx - 110, 204, 220, 12, ST)], 'growx', 15, dur=8),
        Part('pediment', [poly([(cx - 76, 204), (cx + 76, 204), (cx, 166)], ST), poly([(cx - 56, 200), (cx + 56, 200), (cx, 175)], '#E6D8BE')], 'grow', 19),
        Part('flag', [rect(cx - 1, 140, 2, 28, '#9C8E77')], 'grow', 26),
        Part('flagcloth', [rect(cx + 1, 141, 16, 10, '#F06A6A')], 'growx', 30, ('sway', 6, 20), pivot=(cx + 1, 146)),
    ]


# ------------------------------------------------------------------ 15
def national_assembly():
    cx = 200
    ST = ('h', '#F6F5FC', '#C5C2D9')
    cols = [rect(cx - 112 + k * 9.6, 236, 5, 70, ('h', '#FFFFFF', '#D2D0E2')) for k in range(24)]
    return [
        Part('cloud', cloud(300, 120, 0.9), 'pop', 36, ('drift', -18)),
        shadow(cx, 280),
        Part('steps', [rect(cx - 134, 322, 268, 18, ST), rect(cx - 124, 306, 248, 16, ('h', '#ECEAF4', '#BDB9D2'))], 'grow', 0),
        Part('body', [rect(cx - 118, 236, 236, 70, ('h', '#E3E1EE', '#AEAAC6'))], 'grow', 5),
        Part('columns', cols, 'grow', 10),
        Part('roofslab', [rect(cx - 126, 222, 252, 15, ST)], 'growx', 15, dur=8),
        Part('drum', [rect(cx - 52, 196, 104, 26, ('h', '#ECEAF4', '#B8B4CE'))], 'grow', 19),
        Part('dome', [half_ellipse(cx, 198, 62, 48, ('h', '#7FD3BE', '#3A9E8C'))], 'grow', 24),
        Part('top', [rect(cx - 2, 138, 4, 14, '#9C98B6'), ellipse(cx, 136, 4, 4, '#FFD35A')], 'pop', 30, ('twinkle', 20)),
    ]


# ------------------------------------------------------------------ 16
def peace_gate():
    cx = 200
    # wing roof: two upswept wings
    wing = bez([(40, 170), (cx, 214), (360, 170), (cx, 196)],
               [(0, 0), (-80, -4), (0, 0), (80, 6)],
               [(80, 30), (80, -4), (-80, 6), (0, 0)], ('h', '#4C5374', '#2F3450'))
    under = bez([(52, 176), (cx, 216), (348, 176), (cx, 224)],
                [(0, 0), (-80, -4), (0, 0), (80, 6)],
                [(80, 30), (80, -4), (-80, 6), (0, 0)], ('h', '#5FC1A6', '#E05A4E'))
    pillars_ = [rect(x - 7, 220, 14, 120, ('h', '#F4F2FA', '#B9B5CF')) for x in (112, 160, 240, 288)]
    flame_base = [rect(cx - 10, 318, 20, 22, STONE_D, r=3)]
    flame = [poly([(cx - 9, 318), (cx + 9, 318), (cx + 5, 304), (cx, 290), (cx - 5, 304)], ('v', '#FFD54F', '#FF7A3C'))]
    return [
        shadow(cx, 260),
        Part('pillars', pillars_, 'grow', 0, dur=12),
        Part('under', [under], 'growx', 10, dur=10),
        Part('wing', [wing], 'growx', 14, dur=12),
        Part('flame_base', flame_base, 'grow', 22),
        Part('flame', flame, 'pop', 26, ('pulse', 10, 10), pivot=(cx, 318)),
        Part('bird', [bird(320, 110, 1.1), bird(296, 126, 0.8)], 'pop', 34, ('float', 6, 26)),
    ]


# ------------------------------------------------------------------ 17
def cable_car():
    return [
        Part('hill', [mound(250, GROUND, 360, 190, GRASS)], 'rise', 0, dur=12),
        Part('station_top', [rect(300, 150, 40, 24, ('h', '#F4F2FA', '#B9B5CF'), r=3), rect(296, 146, 48, 6, '#7E8BE6', r=2)], 'grow', 8),
        Part('station_bot', [rect(54, 300, 46, 40, ('h', '#F4F2FA', '#B9B5CF'), r=3), rect(50, 296, 54, 6, '#7E8BE6', r=2)], 'grow', 10),
        Part('cable', [line([(98, 300), (300, 154)], '#5B6080', 2, ins=[(0, 0), (-80, 40)], outs=[(80, -30), (0, 0)], trim=trim_anim(14, 12))], 'none', 14),
        Part('car', [line([(150, 262), (150, 276)], '#5B6080', 2),
                     rect(134, 276, 32, 26, ('h', '#FF8A7A', '#E0524A'), r=6), rect(139, 282, 22, 9, '#FFF2EE', r=2)],
             'pop', 24, ('path', ((96, -70)), 40), pivot=(150, 262)),
        Part('cloud', cloud(120, 130, 0.9), 'pop', 32, ('drift', 20)),
    ]


# ------------------------------------------------------------------ 18
def bosingak():
    cx = 200
    bell = bez([(cx - 26, 290), (cx - 18, 240), (cx, 232), (cx + 18, 240), (cx + 26, 290)],
               [(0, 0), (-4, 16), (-10, 0), (0, 0), (2, -20)],
               [(-2, -20), (0, 0), (10, 0), (4, 16), (0, 0)], ('h', '#7BC9B4', '#3E8E7E'))
    bellband = rect(cx - 25, 280, 50, 7, '#2F7366', r=2)
    return [
        Part('bird', [bird(310, 110, 1.1)], 'pop', 36, ('float', 6, 26)),
        shadow(cx, 260),
        Part('base', [rect(cx - 120, 318, 240, 22, STONE), rect(cx - 104, 304, 208, 14, STONE_D)], 'grow', 0),
        Part('pillars', [rect(x - 5, 222, 10, 82, RED) for x in (108, 154, 246, 292)] + [rect(96, 220, 208, 8, '#3E9C86')], 'grow', 5),
        Part('bell', [line([(cx, 228), (cx, 234)], '#5B6080', 2), bell, bellband], 'pop', 14, ('sway', 6, 30), pivot=(cx, 228)),
        Part('roof1', [hanok_roof(cx, 226, 280, 40, ROOF)], 'grow', 18),
        Part('upper', pillars(cx, 168, 140, 22, 6), 'grow', 22),
        Part('roof2', [hanok_roof(cx, 172, 220, 44, ROOF2), ridge(cx, 128, 128)], 'grow', 26),
    ]


# ------------------------------------------------------------------ 19
def hangang_cruise():
    skyline = [rect(60, 250, 26, 50, '#DCE0F4'), rect(90, 230, 22, 70, '#D3D8F1'), rect(116, 256, 30, 44, '#E1E4F6'),
               rect(260, 236, 24, 64, '#D3D8F1'), rect(288, 210, 16, 90, '#C9CFEE'), rect(308, 248, 30, 52, '#DCE0F4'),
               poly([(176, 300), (188, 300), (183, 200), (181, 200)], '#CFD3EE'), rect(173, 206, 18, 8, '#BFC6EC', r=2)]
    hull = poly([(118, 300), (282, 300), (262, 330), (138, 330)], ('h', '#FFFFFF', '#C9CCE0'))
    stripe = rect(130, 312, 140, 5, '#5AA7E0')
    cabin = [rect(150, 272, 100, 28, ('h', '#F7F7FC', '#C9CCE0'), r=5),
             rect(160, 280, 80, 9, '#7E8BE6', r=2), rect(176, 254, 50, 18, ('h', '#FFFFFF', '#CFD1E4'), r=4)]
    return [
        Part('sun', sun(300, 120, 13), 'pop', 34, ('sway', 12, 40)),
        Part('skyline', skyline, 'grow', 0, dur=12),
        Part('water', [rect(30, 296, 340, 44, WATER, r=10)], 'growx', 4, dur=10),
        Part('boat', [hull, stripe] + cabin + [rect(232, 240, 3, 16, '#9C98B6'), rect(235, 241, 12, 8, '#FF6B6B')], 'drop', 12, ('float', 3, 30), dur=12),
        Part('wake', [line([(84, 322), (116, 322)], '#FFFFFF', 2.2), line([(66, 314), (100, 314)], '#FFFFFF', 2)], 'fade', 26, ('drift', -14)),
        Part('gull', [bird(110, 150, 1.0)], 'pop', 34, ('float', 6, 24)),
    ]


# ------------------------------------------------------------------ 20
def seoul_wall():
    # wall following a hill (bezier band)
    top = [(40, 300), (200, 220), (360, 260)]
    wall = bez([(40, GROUND), (40, 300), (200, 222), (360, 262), (360, GROUND)],
               [(0, 0), (0, 0), (-70, 0), (-70, -14), (0, 0)],
               [(0, 0), (60, -30), (70, 0), (0, 0), (0, 0)], ('h', '#ECEAF4', '#ABA7C4'))
    cren = []
    for k in range(13):
        t = k / 12
        # approx along curve
        x = 44 + t * 304
        if x < 200:
            y = 300 - 78 * math.sin((x - 40) / 160 * math.pi / 2)
        else:
            y = 222 + 40 * (1 - math.cos((x - 200) / 160 * math.pi / 2))
        cren.append(rect(x - 6, y - 12, 12, 13, ('h', '#E3E1EE', '#B5B1CC'), r=1.5))
    pine = [rect(300, 200, 6, 40, '#8E6142'), poly([(276, 212), (330, 212), (303, 168)], ('h', '#6FC08A', '#3D8F62')),
            poly([(282, 190), (324, 190), (303, 150)], ('h', '#7FCB96', '#47996B'))]
    return [
        Part('sun', sun(110, 120, 14), 'pop', 32, ('sway', 12, 40)),
        Part('hill', [mound(200, GROUND, 400, 140, ('h', '#CFEBC7', '#93C99D'))], 'rise', 0, dur=12),
        Part('pine', pine, 'grow', 26, ('sway', 2, 40)),
        Part('wall', [wall], 'grow', 6, dur=14),
        Part('crenels', cren, 'grow', 16),
        Part('bird', [bird(220, 120, 1.0), bird(245, 134, 0.75)], 'pop', 34, ('float', 6, 26)),
    ]


# ------------------------------------------------------------------ 21
def hongdae():
    def note(x, y, c, s=1.0):
        return [ellipse(x, y, 5.5 * s, 4.2 * s, c), rect(x + 3.5 * s, y - 20 * s, 2.2 * s, 20 * s, c),
                poly([(x + 5.7 * s, y - 20 * s), (x + 13 * s, y - 14 * s), (x + 13 * s, y - 10 * s), (x + 5.7 * s, y - 15 * s)], c)]
    shops = [rect(40, 236, 72, 104, ('h', '#FFC7D4', '#F28BA6')), rect(48, 252, 56, 14, '#FFF3C4', r=3),
             rect(52, 282, 22, 30, '#FFF6F0', r=2), rect(80, 282, 22, 30, '#FFF6F0', r=2),
             rect(116, 210, 64, 130, ('h', '#B8E3FF', '#6FAEE8')), rect(124, 226, 48, 14, '#FFFFFF', r=3),
             rect(126, 256, 18, 22, '#EAF6FF', r=2), rect(152, 256, 18, 22, '#EAF6FF', r=2),
             rect(126, 290, 18, 22, '#EAF6FF', r=2), rect(152, 290, 18, 22, '#EAF6FF', r=2),
             rect(250, 222, 68, 118, ('h', '#FFE49A', '#F3B941')), rect(258, 238, 52, 14, '#5B4BB5', r=3),
             rect(258, 266, 22, 26, '#FFF8E2', r=2), rect(288, 266, 22, 26, '#FFF8E2', r=2),
             rect(322, 250, 42, 90, ('h', '#C9B8FF', '#8D74E6')), rect(330, 264, 26, 30, '#F1ECFF', r=2)]
    graffiti = [line([(52, 326), (66, 318), (80, 330), (96, 316)], '#7EE0A1', 3,
                     ins=[(0, 0), (-5, 0), (-5, 0), (-5, 0)], outs=[(5, 0), (5, 0), (5, 0), (0, 0)], trim=trim_anim(26, 12))]
    wire = line([(40, 196), (200, 214), (364, 196)], '#6B6F8E', 1.5, ins=[(0, 0), (-60, 0), (0, 0)], outs=[(0, 0), (60, 0), (0, 0)],
                trim=trim_anim(18, 12))
    bulbs = []
    for k in range(9):
        x = 58 + k * 36
        y = 196 + 18 * (1 - ((x - 200) / 162) ** 2) - 0
        bulbs.append(ellipse(x, y + 3, 4, 4, ['#FFD35A', '#FF8FA3', '#7FD7FF'][k % 3]))
    stage = [rect(150, 318, 100, 22, ('h', '#6B7194', '#3E4361'), r=3), rect(150, 316, 100, 4, '#9AA0C2', r=2)]
    speaker = [rect(232, 286, 22, 32, ('h', '#4C5172', '#2C3049'), r=3), ellipse(243, 296, 6, 6, '#8E94B8'),
               ellipse(243, 310, 4, 4, '#8E94B8')]
    mic = [rect(172, 268, 2.5, 50, '#5B6080'), rect(165, 316, 16, 3, '#5B6080', r=1.5), ellipse(173, 266, 4.5, 5.5, '#3E4361')]
    guitar = [ellipse(204, 300, 13, 13, ('h', '#FFB070', '#E07A35')), ellipse(204, 286, 9.5, 9.5, ('h', '#FFB070', '#E07A35')),
              ellipse(204, 298, 3.5, 3.5, '#6B3A1C'), rect(202, 246, 4, 42, '#6B3A1C'), rect(200, 240, 8, 9, '#3E2412', r=2)]
    return [
        Part('moon', [ellipse(320, 104, 15, 15, '#FFE9A8'), ellipse(328, 98, 13, 13, '#F4F2FF')], 'pop', 34, ('float', 4, 40)),
        Part('shops', shops, 'grow', 0, dur=14),
        Part('graffiti', graffiti, 'none', 26),
        Part('wire', [wire], 'none', 18),
        Part('bulbs', bulbs, 'pop', 26, ('blink', 12), pivot=(200, 205)),
        Part('stage', stage, 'grow', 6),
        Part('speaker', speaker, 'grow', 10, ('pulse', 4, 8)),
        Part('mic', mic, 'grow', 12),
        Part('guitar', guitar, 'tilt', 15, ('sway', 4, 24), pivot=(204, 313)),
        Part('note1', note(180, 232, '#FF6F91'), 'pop', 28, ('float', 10, 30)),
        Part('note2', note(228, 214, '#6E7BFF', 0.8), 'pop', 33, ('float', 8, 26)),
        Part('note3', note(150, 196, '#33C28B', 0.7), 'pop', 38, ('float', 7, 34)),
    ]


# ------------------------------------------------------------------ 22
def seongsu():
    BRICK = ('h', '#E0795A', '#B24C35')
    BRICK2 = ('h', '#D06A4E', '#9E3F2C')
    # sawtooth factory
    saw = poly([(70, 250), (70, 222), (112, 250), (112, 222), (154, 250), (154, 222), (196, 250)], BRICK2)
    body = [rect(66, 250, 134, 90, BRICK)]
    for k in range(5):
        body.append(rect(66, 266 + k * 16, 134, 1.4, '#C55E44'))
    wins = [rect(78 + k * 40, 262, 26, 30, '#FFE7B8', r=2) for k in range(3)]
    for k in range(3):
        wins.append(rect(78 + k * 40, 276, 26, 1.6, '#C9A472'))
        wins.append(rect(90 + k * 40, 262, 1.6, 30, '#C9A472'))
    door = [rect(116, 304, 30, 36, '#4A3A35', r=2)]
    chimney = [poly([(222, 340), (244, 340), (239, 150), (227, 150)], BRICK), rect(224, 146, 18, 8, '#9E3F2C', r=2)]
    for k in range(8):
        y = 170 + k * 20; t = (y - 150) / 190
        xl, xr = 227 - 5 * t, 239 + 5 * t
        chimney.append(rect(xl, y, xr - xl, 1.4, '#C55E44'))
    cafe = [rect(252, 262, 96, 78, ('h', '#F6EFE4', '#D9CCB6')), rect(262, 284, 34, 40, '#BFE3F2', r=2),
            rect(304, 290, 30, 50, '#6B4F3E', r=2)]
    awning = [rect(248, 262, 104, 14, '#2F8C78', r=3)] + [rect(256 + k * 18, 262, 9, 14, '#F6EFE4') for k in range(5)]
    sign = [ellipse(300, 248, 11, 11, '#FFFFFF'), rect(294, 244, 12, 10, '#6B4F3E', r=2), rect(305, 246, 3, 5, '#6B4F3E', r=1)]
    plant = [rect(352, 322, 14, 18, '#C9814E', r=2), ellipse(359, 314, 10, 12, GRASS)]
    return [
        Part('cloud', cloud(110, 150, 0.9), 'pop', 36, ('drift', 18)),
        shadow(200, 300),
        Part('chimney', chimney, 'grow', 0, dur=14),
        Part('saw', [saw], 'grow', 8),
        Part('factory', body, 'grow', 3, dur=12),
        Part('windows', wins + door, 'pop', 14),
        Part('cafe', cafe, 'grow', 10),
        Part('awning', awning, 'growx', 18, dur=8),
        Part('sign', sign, 'pop', 24, ('sway', 6, 30), pivot=(300, 237)),
        Part('steam', [line([(297, 236), (300, 228), (297, 220)], '#FFFFFF', 2, ins=[(0, 0), (2, 3), (3, 3)], outs=[(-3, -3), (-2, -3), (0, 0)]),
                       line([(303, 236), (306, 228), (303, 220)], '#FFFFFF', 2, ins=[(0, 0), (2, 3), (3, 3)], outs=[(-3, -3), (-2, -3), (0, 0)])],
             'fade', 30, ('blink', 20)),
        Part('plant', plant, 'pop', 28, ('sway', 4, 30), pivot=(359, 340)),
        Part('smoke1', [ellipse(233, 132, 9, 8, '#E9E8F4')], 'pop', 24, ('float', 10, 30)),
        Part('smoke2', [ellipse(246, 112, 12, 10, '#EEEDF8')], 'pop', 30, ('float', 8, 36)),
    ]


# ------------------------------------------------------------------ 23
def gangnam():
    def tower(x, y, w, g1, g2, rows):
        s = [rect(x, y, w / 2, GROUND - 22 - y, ('v', g1, mix(g1, g2, 0.4))),
             rect(x + w / 2, y, w / 2, GROUND - 22 - y, ('v', mix(g1, g2, 0.5), g2))]
        for k in range(rows):
            s.append(rect(x + 3, y + 10 + k * ((GROUND - 34 - y) / rows), w - 6, 1.4, '#FFFFFF'))
        return s
    t1 = tower(70, 150, 46, '#DDEBFF', '#7F9EE0', 10)
    t2 = tower(124, 100, 52, '#E6F0FF', '#8DA8E6', 12) + [rect(124, 96, 52, 6, '#6F87CC', r=2)]
    t3 = tower(250, 130, 50, '#E3E6FF', '#8C8FE0', 11)
    t4 = tower(306, 186, 40, '#E9F3FF', '#9AB3E6', 7)
    board = [rect(186, 196, 54, 40, '#2E3457', r=4), rect(191, 201, 44, 30, ('h', '#FF7AA8', '#7B6CFF'), r=2)]
    road = [rect(30, GROUND - 22, 340, 22, ('h', '#8E93AE', '#5E6382'))]
    zebra = [rect(150 + k * 14, GROUND - 19, 8, 16, '#FFFFFF', r=1) for k in range(7)]
    exit_ = [rect(52, 270, 4, 48, '#5B6080'), rect(116, 270, 4, 48, '#5B6080'),
             poly([(44, 272), (128, 272), (122, 260), (50, 260)], ('h', '#CFE9DA', '#8CC4A6')),
             ellipse(86, 250, 11, 11, '#2FB15E'), rect(82.5, 244, 7, 12, '#FFFFFF', r=1.5)]
    exit_[-1] = rect(84.8, 244, 2.4, 12, '#FFFFFF')
    exit_.append(rect(80.5, 244, 5, 2.4, '#FFFFFF')); exit_.append(rect(80.5, 249, 11, 2.4, '#FFFFFF'))
    # simple "2"-ish mark replaced by plain roundel stripe to keep it generic
    exit_ = exit_[:4] + [ellipse(86, 250, 11, 11, '#2FB15E'), ellipse(86, 250, 6, 6, '#FFFFFF')]
    bus = [rect(0, 0, 0.1, 0.1, '#FFFFFF')]
    bus = [rect(262, 298, 74, 24, ('h', '#5EC2F0', '#2F8FD1'), r=6), rect(268, 303, 54, 8, '#E9F7FF', r=2),
           ellipse(278, 323, 5, 5, '#2E3457'), ellipse(322, 323, 5, 5, '#2E3457')]
    light = [rect(236, 270, 3, 48, '#5B6080'), rect(231, 262, 13, 22, '#2E3457', r=3)]
    return [
        Part('cloud', cloud(320, 90, 0.85), 'pop', 36, ('drift', -18)),
        Part('t2', t2, 'grow', 0, dur=16),
        Part('t3', t3, 'grow', 4, dur=14),
        Part('t1', t1, 'grow', 7, dur=12),
        Part('t4', t4, 'grow', 10, dur=12),
        Part('board', board, 'pop', 18),
        Part('board_fx', [star(213, 216, 8, '#FFFFFF')], 'pop', 26, ('twinkle', 16)),
        Part('road', road, 'growx', 12, dur=10),
        Part('zebra', zebra, 'growx', 18, dur=8),
        Part('exit', exit_, 'grow', 20),
        Part('signal', light, 'grow', 22),
        Part('lamp', [ellipse(237.5, 268, 3.6, 3.6, '#44D17A')], 'pop', 28, ('blink', 16)),
        Part('bus', bus, 'slide', 24, ('path', ((-150, 0)), 44), dur=12),
    ]


# ------------------------------------------------------------------ 24
def myeongdong():
    BR = ('h', '#D9826A', '#A9503C')
    cx = 200
    nave = [rect(cx - 56, 220, 112, 100, BR), poly([(cx - 60, 222), (cx + 60, 222), (cx, 196)], ('h', '#C46A52', '#8F3F2E'))]
    for k in range(3):
        x = cx - 40 + k * 32
        nave += [rect(x - 6, 250, 12, 30, '#F4E3C3', r=1), ellipse(x, 250, 6, 6, '#F4E3C3')]
    tower = [rect(cx - 16, 160, 32, 160, ('h', '#E08C72', '#A9503C')),
             rect(cx - 9, 290, 18, 30, '#5A3A31'), ellipse(cx, 290, 9, 9, '#5A3A31'),
             ellipse(cx, 196, 7, 7, '#F4E3C3'), rect(cx - 16, 174, 32, 3, '#B65A43')]
    spire = [poly([(cx - 18, 162), (cx + 18, 162), (cx, 92)], ('h', '#8FA6B8', '#55707F'))]
    cross = [rect(cx - 1.5, 74, 3, 20, '#6D7A8A'), rect(cx - 6, 80, 12, 3, '#6D7A8A')]
    shopL = [rect(36, 250, 70, 90, ('h', '#FFD9E2', '#F2A3B5')), rect(44, 290, 54, 36, '#FFF5F7', r=2),
             rect(36, 280, 70, 8, ('h', '#FF6F91', '#E04B73'))]
    shopR = [rect(304, 240, 62, 100, ('h', '#D6F1FF', '#8FCBEB')), rect(311, 288, 48, 38, '#F2FAFF', r=2),
             rect(304, 278, 62, 8, ('h', '#4FA3E0', '#2F7FC0'))]
    signL = [rect(98, 252, 4, 16, '#5B6080'), rect(104, 256, 22, 34, ('v', '#FFE066', '#FFB93C'), r=3),
             rect(109, 262, 12, 3, '#FFFFFF'), rect(109, 270, 12, 3, '#FFFFFF'), rect(109, 278, 12, 3, '#FFFFFF')]
    signR = [rect(298, 246, 4, 14, '#5B6080'), rect(272, 248, 24, 36, ('v', '#B9A6FF', '#7B6CFF'), r=3),
             ellipse(284, 266, 6, 6, '#FFFFFF')]
    cart = [rect(222, 308, 76, 24, ('h', '#FF9A6B', '#E0663E'), r=4),
            rect(222, 302, 76, 8, '#5B6080', r=2),
            ellipse(238, 302, 7, 3.5, '#FFD35A'), ellipse(260, 302, 7, 3.5, '#FF8A5C'), ellipse(282, 302, 7, 3.5, '#FFD35A'),
            ellipse(234, 334, 6, 6, '#3E4361'), ellipse(286, 334, 6, 6, '#3E4361')]
    roof = [rect(222, 270, 3, 34, '#5B6080'), rect(295, 270, 3, 34, '#5B6080')] + \
           [rect(218 + k * 21, 264, 21, 11, '#FF5A6E' if k % 2 == 0 else '#FFFFFF', r=2) for k in range(4)]
    steam = [line([(x, 294), (x + 3, 285), (x, 276)], '#FFFFFF', 2.2, ins=[(0, 0), (2, 3), (3, 3)], outs=[(-3, -3), (-2, -3), (0, 0)])
             for x in (240, 260, 280)]
    return [
        Part('cloud', cloud(310, 120, 0.9), 'pop', 36, ('drift', -18)),
        Part('nave', nave, 'grow', 0, dur=12),
        Part('tower', tower, 'grow', 4, dur=14),
        Part('spire', spire, 'grow', 12),
        Part('cross', cross, 'pop', 20),
        shadow(cx, 320),
        Part('shopL', shopL, 'grow', 8),
        Part('shopR', shopR, 'grow', 10),
        Part('signL', signL, 'tilt', 18, ('sway', 4, 30), pivot=(102, 256)),
        Part('cart', cart, 'grow', 16),
        Part('awning', roof, 'grow', 20),
        Part('steam', steam, 'fade', 28, ('blink', 18)),
        Part('star', [star(258, 178, 7, '#FFD35A')], 'pop', 32, ('twinkle', 18)),
    ]


# ------------------------------------------------------------------ 25
def samseong_screen():
    # wide street view: screen building in the middle, towers around, road in front
    back = [rect(34, 150, 44, 156, ('h', '#E3E8FA', '#AEB9DE')), rect(82, 112, 40, 194, ('h', '#DDE6FF', '#9DB0E6')),
            rect(286, 128, 46, 178, ('h', '#E3E6FF', '#A6A9E6')), rect(336, 170, 34, 136, ('h', '#E9F1FF', '#B0C3EA'))]
    for x, y, w in [(34, 150, 44), (82, 112, 40), (286, 128, 46), (336, 170, 34)]:
        for k in range(int((306 - y) / 16)):
            back.append(rect(x + 3, y + 8 + k * 16, w - 6, 1.2, '#FFFFFF'))
    bld = [rect(126, 196, 156, 110, ('h', '#EEF0F8', '#B3B8D2')), rect(126, 196, 156, 4, '#C9CDE2'),
           rect(126, 290, 156, 16, ('h', '#DCE0EE', '#A9AECB'))]
    frame_ = [poly([(134, 206), (230, 206), (230, 284), (134, 284)], '#1F2440'),
              poly([(230, 206), (272, 214), (272, 278), (230, 284)], '#161A30')]
    wv = [(139, 280), (150, 258), (168, 243), (190, 240), (207, 249), (220, 265), (226, 280)]
    v, i, o = catmull(wv)
    wave = bez(v, i, o, ('h', '#7FD7FF', '#2F6FE0'))
    crest = line([(168, 245), (190, 239), (206, 248)], '#FFFFFF', 2.2, ins=[(0, 0), (-7, -1), (-5, -4)], outs=[(7, -2), (6, 1), (0, 0)])
    wv2 = [(233, 278), (243, 262), (256, 254), (269, 258)]
    v2, i2, o2 = catmull(wv2)
    side = bez(v2 + [(269, 274), (233, 282)], i2 + [(0, 0), (0, 0)], o2 + [(0, 0), (0, 0)], ('h', '#3F8BEA', '#2450B8'))
    foam = [ellipse(156 + k * 14, 280, 4.5, 2.5, '#E6F7FF') for k in range(5)]
    road = [rect(24, 306, 352, 34, ('h', '#8E93AE', '#5E6382'), r=4)]
    zebra = [rect(110 + k * 12, 314, 7, 18, '#FFFFFF', r=1) for k in range(16)]
    trees = []
    for x in (40, 104, 300, 362):
        trees += [rect(x - 1.5, 290, 3, 16, '#8E6142'), ellipse(x, 284, 9, 11, GRASS)]
    people = [ellipse(140 + k * 16, 302, 3.5, 4.5, c) for k, c in enumerate(['#6E7BFF', '#FF8FA3', '#8A8FB0', '#FFD35A', '#7FD7A8',
                                                                              '#8A8FB0', '#FF9A6B', '#6E7BFF', '#8A8FB0'])]
    return [
        Part('cloud', cloud(320, 92, 0.85), 'pop', 36, ('drift', -18)),
        Part('back', back, 'grow', 0, dur=14),
        Part('building', bld, 'grow', 5, dur=12),
        Part('screen', frame_, 'pop', 12),
        Part('wave', [wave], 'grow', 18, ('pulse', 8, 22)),
        Part('crest', [crest], 'pop', 24, ('float', 3, 22)),
        Part('side', [side], 'grow', 22, ('pulse', 10, 26)),
        Part('foam', foam, 'pop', 28, ('twinkle', 14), pivot=(184, 280)),
        Part('road', road, 'growx', 8, dur=10),
        Part('zebra', zebra, 'growx', 16, dur=8),
        Part('trees', trees, 'grow', 18, ('sway', 2, 40)),
        Part('people', people, 'rise', 26, ('float', 1.5, 16)),
        Part('spark', [star(146, 220, 4, '#FFFFFF'), star(262, 226, 3.5, '#FFFFFF')], 'pop', 30, ('twinkle', 18)),
    ]


# ------------------------------------------------------------------ 26
def jamsil_baseball():
    cx = 200
    stands = [half_ellipse(cx, 300, 170, 110, ('h', '#E3E1EE', '#A9A6C6'))]
    tiers = [half_ellipse(cx, 300, 150, 92, ('h', '#9FA9E6', '#6573C4')),
             half_ellipse(cx, 300, 132, 74, ('h', '#FF9DB0', '#E46783'))]
    field = [half_ellipse(cx, 300, 114, 58, ('h', '#8FD18A', '#4FA56A')),
             rect(30, 300, 340, 40, ('h', '#7FC47A', '#4B9A62'))]
    diamond = [poly([(cx, 276), (cx + 28, 300), (cx, 324), (cx - 28, 300)], '#E8C49A'),
               poly([(cx, 284), (cx + 18, 300), (cx, 316), (cx - 18, 300)], '#7FC47A'),
               rect(cx - 3, 321, 6, 6, '#FFFFFF')]
    board = [rect(cx - 34, 166, 68, 30, '#2E3457', r=3), rect(cx - 28, 171, 56, 20, ('h', '#3B4270', '#2A3058'), r=2),
             rect(cx - 2, 196, 4, 10, '#5B6080')]
    def tower(x):
        return [rect(x - 2, 150, 4, 80, '#8A8FB0'), rect(x - 12, 140, 24, 14, '#4C5172', r=2)]
    lights = []
    for x in (64, 336):
        for k in range(3):
            lights.append(ellipse(x - 7 + k * 7, 147, 2.6, 2.6, '#FFF4B8'))
    ball = [ellipse(cx, 318, 4, 4, '#FFFFFF')]
    return [
        Part('towerL', tower(64), 'grow', 0),
        Part('towerR', tower(336), 'grow', 3),
        Part('stands', stands, 'grow', 4, dur=12),
        Part('tiers', tiers, 'grow', 9),
        Part('field', field, 'grow', 14),
        Part('diamond', diamond, 'pop', 20),
        Part('board', board, 'grow', 18),
        Part('score', [rect(cx - 22, 177, 18, 8, '#FFD35A', r=1), rect(cx + 4, 177, 18, 8, '#7FD7FF', r=1)], 'pop', 26, ('blink', 20)),
        Part('lights', lights, 'pop', 24, ('blink', 14), pivot=(200, 147)),
        Part('ball', ball, 'pop', 30, ('path', ((80, -150)), 30), pivot=(cx, 318)),
        Part('star', [star(96, 100, 6, '#FFD35A'), star(300, 92, 5, '#FFD35A')], 'pop', 34, ('twinkle', 18)),
    ]


# ------------------------------------------------------------------ 27
def starfield_library():
    import random
    rnd = random.Random(7)
    BOOK = ['#FF8FA3', '#FFD35A', '#7FD7FF', '#7EE0A1', '#B9A6FF', '#FF9A6B', '#F4F2FA', '#6E7BFF']
    def shelf(x, w, top):
        s = [rect(x, top, w, GROUND - top, ('h', '#C9A27E', '#8E6142'), r=4)]
        rows = int((GROUND - 16 - top) / 30)
        for r_ in range(rows):
            y = top + 8 + r_ * 30
            s.append(rect(x + 5, y, w - 10, 26, '#5A3E30'))
            bx = x + 7
            while bx < x + w - 12:
                bw = rnd.choice([4, 5, 6, 7])
                bh = rnd.choice([18, 20, 22, 24])
                s.append(rect(bx, y + 26 - bh, bw, bh, rnd.choice(BOOK), r=1))
                bx += bw + 1
        return s
    sky = [rect(70, 64, 260, 16, ('h', '#E7F4FF', '#B7D8F5'), r=3)] + [rect(82 + k * 34, 64, 2, 16, '#FFFFFF') for k in range(8)]
    beams = [poly([(120, 80), (150, 80), (182, 300), (132, 300)], ('v', '#FFF3C8', '#F8F8FD')),
             poly([(238, 80), (268, 80), (276, 300), (226, 300)], ('v', '#FFF3C8', '#F8F8FD'))]
    floor_ = [rect(40, GROUND - 10, 320, 10, ('h', '#F1E6D6', '#CDB99D'), r=3)]
    stairs = [rect(176 + k * 0, GROUND - 10 - (k + 1) * 8, 48 - k * 8, 8, ('h', '#F1E6D6', '#CDB99D')) for k in range(4)]
    desk = [rect(156, 306, 88, 8, ('h', '#B07B52', '#7C5234'), r=2), rect(162, 314, 5, 16, '#7C5234'), rect(233, 314, 5, 16, '#7C5234'),
            rect(176, 298, 14, 8, '#FFD35A', r=1), rect(208, 296, 16, 10, '#7FD7FF', r=1)]
    people = [ellipse(150, 296, 7, 7, '#5B4B45'), rect(143, 303, 14, 22, '#6E7BFF', r=5),
              ellipse(252, 296, 7, 7, '#3E3330'), rect(245, 303, 14, 22, '#FF8FA3', r=5)]
    lamps = [line([(200, 80), (200, 120)], '#8A8FB0', 1.4), ellipse(200, 126, 8, 7, '#FFE9A8')]
    return [
        Part('skylight', sky, 'growx', 0, dur=10),
        Part('beams', beams, 'fade', 24, dur=14),
        Part('floor', floor_, 'growx', 2, dur=8),
        Part('shelfL', shelf(40, 96, 84), 'grow', 4, dur=16),
        Part('shelfR', shelf(264, 96, 84), 'grow', 8, dur=16),
        Part('lamp', lamps, 'drop', 18, ('sway', 6, 40), pivot=(200, 80)),
        Part('desk', desk, 'grow', 20),
        Part('people', people, 'pop', 24),
        Part('stars', [star(178, 150, 7, '#FFD35A'), star(226, 176, 5, '#FFD35A'), star(196, 206, 4, '#FFFFFF')], 'pop', 30, ('twinkle', 18)),
        Part('book', [rect(214, 232, 16, 20, ('h', '#FF8FA3', '#E46783'), r=2), rect(216, 234, 2, 16, '#FFFFFF')], 'pop', 34, ('float', 8, 34)),
    ]


LANDMARKS = [
    ('01_namsan_tower', 'N서울타워', namsan_tower),
    ('02_gyeongbokgung', '경복궁 근정전', gyeongbokgung),
    ('03_sungnyemun', '숭례문', sungnyemun),
    ('04_lotte_world_tower', '롯데월드타워', lotte_tower),
    ('05_ddp', '동대문디자인플라자', ddp),
    ('06_63building', '63빌딩', b63),
    ('07_gwanghwamun', '광화문', gwanghwamun),
    ('08_heunginjimun', '흥인지문', heunginjimun),
    ('09_banpo_bridge', '반포대교 달빛무지개분수', banpo_bridge),
    ('10_bukchon', '북촌 한옥마을', bukchon),
    ('11_cheonggyecheon', '청계천', cheonggyecheon),
    ('12_gyeonghoeru', '경복궁 경회루', gyeonghoeru),
    ('13_sebitseom', '세빛섬', sebitseom),
    ('14_seokjojeon', '덕수궁 석조전', seokjojeon),
    ('15_national_assembly', '국회의사당', national_assembly),
    ('16_peace_gate', '올림픽공원 평화의 문', peace_gate),
    ('17_namsan_cable_car', '남산 케이블카', cable_car),
    ('18_bosingak', '보신각', bosingak),
    ('19_hangang_cruise', '한강 유람선', hangang_cruise),
    ('20_hanyangdoseong', '한양도성 성곽길', seoul_wall),
    ('21_hongdae', '홍대 거리', hongdae),
    ('22_seongsu', '성수동', seongsu),
    ('23_gangnam_station', '강남역', gangnam),
    ('24_myeongdong', '명동', myeongdong),
    ('25_samseong_screen', '삼성역 대형 스크린', samseong_screen),
    ('26_jamsil_baseball', '잠실 야구장', jamsil_baseball),
    ('27_starfield_library', '별마당 도서관', starfield_library),
]

if __name__ == '__main__':
    import os
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lottie')
    os.makedirs(out, exist_ok=True)
    for slug, kr, fn in LANDMARKS:
        save(os.path.join(out, '%s.json' % slug), build(kr, fn()))
    print('ok', len(LANDMARKS))
