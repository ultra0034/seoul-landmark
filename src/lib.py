"""Tiny Lottie builder in the style of the reference: flat parts that build up from the ground."""
import json, math

W = H = 400
FPS = 30
OP = 120          # 4 s
EXIT0, EXIT1 = 104, 116
GROUND = 340


def hx(c):
    c = c.lstrip('#')
    return [int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def mix(a, b, t):
    A, B = hx(a), hx(b)
    return '#' + ''.join('%02x' % round((A[i] * (1 - t) + B[i] * t) * 255) for i in range(3))


EASE = {"o": {"x": [0.33], "y": [0]}, "i": {"x": [0.67], "y": [1]}}
LIN = {"o": {"x": [0], "y": [0]}, "i": {"x": [1], "y": [1]}}
OUT = {"o": {"x": [0.2], "y": [0.6]}, "i": {"x": [0.3], "y": [1]}}


def anim(keys):
    """keys: list of (t, value(list), ease or None)"""
    keys = sorted(keys, key=lambda k: k[0])
    # drop duplicate times
    out, seen = [], set()
    for k in keys:
        if k[0] in seen:
            continue
        seen.add(k[0])
        out.append(k)
    if len(out) == 1:
        v = out[0][1]
        return {"a": 0, "k": v[0] if len(v) == 1 else v}
    res = []
    for i, (t, v, e) in enumerate(out):
        d = {"t": t, "s": v}
        if i < len(out) - 1:
            d.update(e or EASE)
        res.append(d)
    return {"a": 1, "k": res}


def static(v):
    return {"a": 0, "k": v}


# ---------------------------------------------------------------- shapes
def _bbox(pts):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)


def fill_item(fill, bbox):
    x0, y0, x1, y1 = bbox
    if isinstance(fill, str):
        return {"ty": "fl", "c": static(hx(fill) + [1]), "o": static(100), "r": 1, "nm": "f"}
    kind, a, b = fill[0], fill[1], fill[2]
    if kind == 'h':
        s, e = [x0, (y0 + y1) / 2], [x1, (y0 + y1) / 2]
    else:
        s, e = [(x0 + x1) / 2, y0], [(x0 + x1) / 2, y1]
    return {"ty": "gf", "o": static(100), "r": 1, "t": 1, "nm": "g",
            "s": static(s), "e": static(e),
            "g": {"p": 2, "k": static([0] + hx(a) + [1] + hx(b))}}


def stroke_item(color, width, cap=2):
    return {"ty": "st", "c": static(hx(color) + [1]), "o": static(100), "w": static(width),
            "lc": cap, "lj": 2, "ml": 4, "nm": "s"}


def tr_item():
    return {"ty": "tr", "p": static([0, 0]), "a": static([0, 0]), "s": static([100, 100]),
            "r": static(0), "o": static(100), "sk": static(0), "sa": static(0)}


def group(items, bbox, fill=None, stroke=None, trim=None):
    it = list(items)
    if trim:
        it.append(trim)
    if fill is not None:
        it.append(fill_item(fill, bbox))
    if stroke is not None:
        it.append(stroke_item(*stroke))
    it.append(tr_item())
    return {"ty": "gr", "it": it, "nm": "grp", "bbox": bbox}


def rect(x, y, w, h, fill, r=0):
    return group([{"ty": "rc", "p": static([x + w / 2, y + h / 2]), "s": static([w, h]), "r": static(r)}],
                 (x, y, x + w, y + h), fill)


def ellipse(cx, cy, rx, ry, fill):
    return group([{"ty": "el", "p": static([cx, cy]), "s": static([rx * 2, ry * 2])}],
                 (cx - rx, cy - ry, cx + rx, cy + ry), fill)


def _sh(verts, ins=None, outs=None, closed=True):
    n = len(verts)
    ins = ins or [[0, 0]] * n
    outs = outs or [[0, 0]] * n
    return {"ty": "sh", "ks": static({"i": [list(p) for p in ins], "o": [list(p) for p in outs],
                                      "v": [list(p) for p in verts], "c": closed})}


def poly(pts, fill):
    return group([_sh(pts)], _bbox(pts), fill)


def bez(verts, ins, outs, fill, closed=True):
    return group([_sh(verts, ins, outs, closed)], _bbox(verts), fill)


def line(pts, color, width, ins=None, outs=None, trim=None):
    return group([_sh(pts, ins, outs, closed=False)], _bbox(pts), None, (color, width), trim)


def half_ellipse(cx, by, rx, ry, fill):
    """dome: flat bottom at by"""
    k = 0.5523
    v = [(cx - rx, by), (cx, by - ry), (cx + rx, by)]
    i = [(0, 0), (-rx * k, 0), (0, -ry * k)]
    o = [(0, -ry * k), (rx * k, 0), (0, 0)]
    return bez(v, i, o, fill)


def mound(cx, by, w, h, fill):
    v = [(cx - w / 2, by), (cx, by - h), (cx + w / 2, by)]
    i = [(0, 0), (-w * 0.28, 0), (-w * 0.18, 0)]
    o = [(w * 0.18, 0), (w * 0.28, 0), (0, 0)]
    return bez(v, i, o, fill)


def hanok_roof(cx, by, w, h, fill, lift=0.42):
    """curved Korean roof with upswept eaves. by = eave line at centre."""
    tipL = (cx - w / 2, by - h * lift); topL = (cx - w * 0.30, by - h)
    topR = (cx + w * 0.30, by - h); tipR = (cx + w / 2, by - h * lift)
    botR = (cx + w * 0.36, by); botL = (cx - w * 0.36, by)
    v = [tipL, topL, topR, tipR, botR, botL]
    o = [(w * 0.10, -h * 0.05), (0, 0), (w * 0.06, h * 0.30), (-w * 0.02, h * 0.18), (0, 0), (-w * 0.08, -h * 0.02)]
    i = [(w * 0.02, h * 0.18), (-w * 0.06, h * 0.30), (0, 0), (-w * 0.10, -h * 0.05), (w * 0.08, -h * 0.02), (0, 0)]
    return bez(v, i, o, fill)


def cloud(cx, cy, s, fill='#E4E6FB'):
    return [ellipse(cx - 10 * s, cy + 2 * s, 9 * s, 7 * s, fill),
            ellipse(cx + 2 * s, cy - 3 * s, 11 * s, 10 * s, fill),
            ellipse(cx + 13 * s, cy + 3 * s, 8 * s, 6 * s, fill),
            rect(cx - 19 * s, cy + 2 * s, 40 * s, 7 * s, fill, r=3.5 * s)]


def star(cx, cy, r, fill, points=4, inner=0.35):
    pts = []
    for k in range(points * 2):
        a = -math.pi / 2 + k * math.pi / points
        rr = r if k % 2 == 0 else r * inner
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return poly(pts, fill)


def sun(cx, cy, r, fill='#FFC93C', ray='#FFB01F'):
    return [star(cx, cy, r * 1.55, ray, points=10, inner=0.72), ellipse(cx, cy, r, r, fill)]


def bird(cx, cy, s, color='#8A8FB0'):
    pts = [(cx - 8 * s, cy - 2 * s), (cx, cy + 1 * s), (cx + 8 * s, cy - 2 * s)]
    return line(pts, color, 1.8 * s, ins=[(0, 0), (-3 * s, -3 * s), (0, 0)], outs=[(0, 0), (3 * s, -3 * s), (0, 0)])


def trim_anim(t0, dur):
    return {"ty": "tm", "s": static(0), "e": anim([(t0, [0], OUT), (t0 + dur, [100], None)]),
            "o": static(0), "m": 1, "nm": "trim"}


# ---------------------------------------------------------------- parts / layers
class Part:
    def __init__(self, name, shapes, intro='grow', t0=0, loop=None, pivot=None, dur=10):
        self.name, self.shapes, self.intro, self.t0, self.loop, self.dur = name, shapes, intro, t0, loop, dur
        bb = [s['bbox'] for s in shapes]
        self.bbox = (min(b[0] for b in bb), min(b[1] for b in bb), max(b[2] for b in bb), max(b[3] for b in bb))
        x0, y0, x1, y1 = self.bbox
        if pivot is None:
            pivot = ((x0 + x1) / 2, y1) if intro in ('grow', 'growx', 'tilt') else ((x0 + x1) / 2, (y0 + y1) / 2)
        self.pivot = pivot

    def layer(self, ind):
        t0, d = self.t0, self.dur
        px, py = self.pivot
        sc = [(0, [100, 100], None)]
        pos = [(0, [px, py], None)]
        rot = [(0, [0], None)]
        op = [(0, [0], None), (t0, [0], LIN), (t0 + 3, [100], None), (EXIT0, [100], None), (EXIT1, [0], None)]

        if self.intro == 'grow':
            sc = [(0, [100, 0], None), (t0, [100, 0], OUT), (t0 + d * 0.65, [100, 108], EASE), (t0 + d, [100, 100], None)]
            op = [(0, [0], None), (t0, [0], LIN), (t0 + 1, [100], None), (EXIT0, [100], None), (EXIT1, [0], None)]
        elif self.intro == 'growx':
            sc = [(0, [0, 100], None), (t0, [0, 100], OUT), (t0 + d * 0.65, [106, 100], EASE), (t0 + d, [100, 100], None)]
            op = [(0, [0], None), (t0, [0], LIN), (t0 + 1, [100], None), (EXIT0, [100], None), (EXIT1, [0], None)]
        elif self.intro == 'pop':
            sc = [(0, [0, 0], None), (t0, [0, 0], OUT), (t0 + d * 0.6, [118, 118], EASE), (t0 + d, [100, 100], None)]
        elif self.intro == 'drop':
            pos = [(0, [px, py - 50], None), (t0, [px, py - 50], OUT), (t0 + d * 0.7, [px, py + 4], EASE), (t0 + d, [px, py], None)]
        elif self.intro == 'rise':
            pos = [(0, [px, py + 30], None), (t0, [px, py + 30], OUT), (t0 + d, [px, py], None)]
        elif self.intro == 'slide':
            pos = [(0, [px - 40, py], None), (t0, [px - 40, py], OUT), (t0 + d, [px, py], None)]
        elif self.intro == 'tilt':
            rot = [(0, [-25], None), (t0, [-25], OUT), (t0 + d * 0.6, [6], EASE), (t0 + d, [0], None)]
            sc = [(0, [0, 0], None), (t0, [0, 0], OUT), (t0 + d * 0.6, [100, 100], None)]
        elif self.intro == 'fade':
            op = [(0, [0], None), (t0, [0], EASE), (t0 + d, [100], None), (EXIT0, [100], None), (EXIT1, [0], None)]
        # 'none' -> just opacity

        L = self.loop
        start = self.t0 + self.dur
        if L:
            kind = L[0]
            if kind == 'spin':
                spd = L[1]  # degrees per frame
                rot = [(0, [0], None), (t0, [0], LIN), (OP, [spd * (OP - t0)], None)]
            elif kind == 'float':
                amp, per = L[1], L[2] if len(L) > 2 else 30
                keys = [k for k in pos if k[0] <= start]
                t, s = start, 1
                while t + per / 2 <= OP:
                    t += per / 2
                    keys.append((round(t), [px, py - amp * s], EASE)); s = -s
                pos = keys
            elif kind == 'drift':
                dx = L[1]
                keys = [k for k in pos if k[0] < start]
                keys += [(start, [px, py], LIN), (OP, [px + dx, py], None)]
                pos = keys
            elif kind == 'twinkle':
                per = L[1] if len(L) > 1 else 20
                keys = [k for k in sc if k[0] <= start]
                t, big = start, True
                while t + per / 2 <= OP:
                    t += per / 2
                    keys.append((round(t), [125, 125] if big else [100, 100], EASE)); big = not big
                sc = keys
            elif kind == 'sway':
                amp, per = L[1], L[2] if len(L) > 2 else 30
                keys = [k for k in rot if k[0] <= start]
                t, s = start, 1
                keys.append((start, [0], EASE))
                while t + per / 2 <= OP:
                    t += per / 2
                    keys.append((round(t), [amp * s], EASE)); s = -s
                rot = keys
            elif kind == 'pulse':  # vertical pulse (water jets)
                amp, per = L[1], L[2] if len(L) > 2 else 16
                keys = [k for k in sc if k[0] <= start]
                t, s = start, 1
                while t + per / 2 <= OP:
                    t += per / 2
                    keys.append((round(t), [100, 100 + amp * s], EASE)); s = -s
                sc = keys
            elif kind == 'blink':
                per = L[1] if len(L) > 1 else 16
                keys = [k for k in op if k[0] <= start]
                t, on = start, False
                while t + per / 2 <= EXIT0:
                    t += per / 2
                    keys.append((round(t), [100 if on else 25], EASE)); on = not on
                keys += [(EXIT0, [100], None), (EXIT1, [0], None)]
                op = keys
            elif kind == 'path':  # move along straight path then back
                (x1, y1), per = L[1], L[2]
                keys = [k for k in pos if k[0] <= start]
                t, s = start, 1
                while t + per <= OP + per:
                    t += per
                    keys.append((min(round(t), OP), [px + x1, py + y1] if s > 0 else [px, py], EASE)); s = -s
                    if t >= OP:
                        break
                pos = keys

        shapes = []
        for s in reversed(self.shapes):
            s = dict(s); s.pop('bbox', None)
            shapes.append(s)
        return {"ddd": 0, "ind": ind, "ty": 4, "nm": self.name, "sr": 1,
                "ks": {"o": anim(op), "r": anim(rot), "p": anim(pos), "a": static([px, py, 0]) if False else static([px, py]),
                       "s": anim(sc)},
                "ao": 0, "shapes": shapes, "ip": 0, "op": OP, "st": 0, "bm": 0}


def build(name, parts):
    """parts listed back-to-front"""
    layers = [p.layer(i + 1) for i, p in enumerate(reversed(parts))]
    return {"v": "5.7.4", "fr": FPS, "ip": 0, "op": OP, "w": W, "h": H, "nm": name, "ddd": 0,
            "assets": [], "layers": layers}


def save(path, data):
    with open(path, 'w') as f:
        json.dump(data, f, separators=(',', ':'))
