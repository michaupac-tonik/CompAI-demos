"""Human head in profile, drawn like the Blend fingerprints (6d / 7b / 8b).

Same vocabulary as the generator (_playground/web/Design/blend-motif-svg-v01…v14): rounded diamonds
on a 45° lattice (A = 14), ridges are the whole-number level sets of one phase field, line
period ~130 px (the +30% spacing), line weight slowly varying around 0.48, halftone fade at the
outline, white on black, on the shared 1480 × 1891 canvas so it morphs straight into the prints.

The phase field has two families of lines. Inner lines loop around a short curved core where the
ear sits, at the print's period (like the core of a loop print). Outer lines run parallel to the
outline: they echo the forehead, nose, lips and chin, and run down both sides of the neck off the
frame (like the legs of a loop). The two meet through a smooth maximum, so they join in a rounded
crease. The outline itself sits in a gap; past it the phase keeps rising with the period, so the
press can still spill lines outside. Edge fade is uneven (like v09), the neck fades low in the frame.

    python3 head_profile.py   -> head-profile-v01.svg next to this file
"""
import math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1480, 1891
A = 14.0
HMAX = A * 0.86
HMIN = 1.6
ROUND = 1.4
PERIOD = 130.0


def smooth(e0, e1, v):
    t = max(0.0, min(1.0, (v - e0) / (e1 - e0)))
    return t * t * (3 - 2 * t)


class Warp:
    """Smooth, low-frequency displacement (sum of rotated sines), as in the generator."""
    def __init__(self, seed, amp, scale, octaves=3):
        r = random.Random(seed)
        self.t = []
        for o in range(octaves):
            for _ in range(2):
                ang = r.uniform(0, math.pi)
                f = (1.0 / scale) * (1.7 ** o)
                self.t.append((math.cos(ang) * f, math.sin(ang) * f, r.uniform(0, 6.283), amp / (1.9 ** o)))
        self.t2 = [(fx, fy, ph + 2.1, a) for fx, fy, ph, a in self.t[::-1]]

    def __call__(self, x, y):
        dx = sum(a * math.sin(fx * x + fy * y + ph) for fx, fy, ph, a in self.t)
        dy = sum(a * math.sin(fy * x - fx * y + ph) for fx, fy, ph, a in self.t2)
        return x + dx, y + dy


def catmull(points, n=14, closed=True):
    """Smooth curve through the control points."""
    P = points + points[:3] if closed else [points[0]] + points + [points[-1]]
    out = []
    for i in range(len(P) - 3):
        p0, p1, p2, p3 = P[i], P[i + 1], P[i + 2], P[i + 3]
        for k in range(n):
            t = k / n
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[d]) + (-p0[d] + p2[d]) * t + (2 * p0[d] - 5 * p1[d] + 4 * p2[d] - p3[d]) * t2
                                    + (-p0[d] + 3 * p1[d] - 3 * p2[d] + p3[d]) * t3) for d in (0, 1)))
    return out


def seg_dist(px, py, ax, ay, bx, by):
    vx, vy = bx - ax, by - ay
    t = max(0.0, min(1.0, ((px - ax) * vx + (py - ay) * vy) / (vx * vx + vy * vy or 1)))
    return math.hypot(px - ax - t * vx, py - ay - t * vy)


def dist(px, py, poly, closed):
    """Distance to a polyline (the curve itself is already smooth)."""
    n = len(poly) if closed else len(poly) - 1
    return min(seg_dist(px, py, *poly[i], *poly[(i + 1) % len(poly)]) for i in range(n))


def inside(px, py, poly):
    c = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % len(poly)]
        if (y1 > py) != (y2 > py) and px < (x2 - x1) * (py - y1) / (y2 - y1) + x1:
            c = not c
    return c


# ---- the head: profile facing right, neck running out of the bottom of the frame ------------
PROFILE = [
    (740, 205), (590, 228), (455, 300), (360, 420), (308, 580), (300, 760), (330, 930), (395, 1075),
    (468, 1180), (500, 1300), (498, 1470), (480, 1650), (470, 1840), (500, 2000),            # back of head, nape, neck
    (930, 2000), (940, 1840), (935, 1640), (945, 1460), (965, 1375),                         # front of neck, throat
    (1030, 1318), (1098, 1290), (1136, 1250), (1144, 1196), (1128, 1158),                    # under the jaw, chin
    (1146, 1124), (1134, 1092), (1162, 1062), (1150, 1028),                                  # lips
    (1170, 1004), (1232, 972), (1214, 930), (1168, 852), (1146, 796),                         # nose
    (1166, 752), (1160, 672), (1128, 552), (1064, 425), (968, 300), (858, 232),               # brow, forehead
]
CORE = [(585, 640), (600, 760), (650, 860), (735, 905)]     # curved core around where the ear sits

OUTLINE = catmull(PROFILE, n=10, closed=True)
SPINE = catmull(CORE, n=8, closed=False)
WARP = Warp(17, 12, 820)
EDGE = Warp(41, 1.0, 380, octaves=2)        # uneven halftone fade along the outline, like v09


DUTY = Warp(507, 1.0, 420, octaves=2)


def duty(x, y):
    nx, ny = DUTY(x, y)
    return max(0.40, min(0.58, 0.48 + 0.07 * math.sin((nx - x) * 1.3 + (ny - y))))


def fields():
    pts = []
    for j in range(-1, int(H / A) + 2):
        for i in range(-1, int(W / A) + 2):
            if (i + j) % 2:
                continue
            pts.append((i * A, j * A))
    samples = []
    for x, y in pts:
        wx, wy = WARP(x, y)
        samples.append((x, y, inside(wx, wy, OUTLINE), dist(wx, wy, OUTLINE, True), dist(wx, wy, SPINE, False)))
    return samples


def smax(a, b, k):
    """Smooth maximum: the two line families meet in a rounded crease, not a sharp corner."""
    return (a + b + math.sqrt((a - b) ** 2 + k * k)) / 2


def phase(x, y, ins, dout, dcore):
    """Inner lines loop around the core at the print's period; outer lines run parallel to the
    outline (face, skull, both sides of the neck), the outline itself sits in a gap at c = K."""
    c_core = dcore / PERIOD - NECK * smooth(1120, 1420, y)    # in the neck the outline lines take over
    c_out = K - (dout if ins else -dout) / PERIOD
    return smax(c_core, c_out, SOFT) if ins else c_out


K, SOFT, NECK = 5.5, 0.7, 4.0


def build():
    samples = fields()
    rnd = random.Random(5)
    parts = []
    for x, y, ins, dout, dcore in samples:
        c = phase(x, y, ins, dout, dcore)
        # halftone fade at the outline (uneven width), and the neck fades out low in the frame
        ex, ey = EDGE(x, y)
        edge = 70 + 45 * math.sin((ex - x) * 1.7 + (ey - y))
        sd = dout if ins else -dout
        m = smooth(-edge * 0.35, edge, sd) * (1 - smooth(1640, 1900, y))
        if m <= 0.01:
            continue
        v = 0.5 + 0.5 * math.cos(2 * math.pi * c)
        dt = duty(x, y)
        s = smooth(1 - dt - 0.34, 1 - dt + 0.30, v) * m
        s *= 1 + rnd.uniform(-0.12, 0.12) * (1 - s)
        h = HMAX * s
        if h < HMIN:
            continue
        hh = max(h - ROUND, 0.4)
        parts.append(f"M{x:.1f} {y - hh:.1f}l{hh:.1f} {hh:.1f}l{-hh:.1f} {hh:.1f}l{-hh:.1f} {-hh:.1f}z")
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">\n'
        f'<title>Comp AI Blend motif — head-profile-v01</title>\n'
        f'<desc>Human head in profile in the fingerprint style: lines loop around a core at the ear and run parallel to the outline.</desc>\n'
        f'<rect id="background" width="{W}" height="{H}" fill="#000000"/>\n'
        f'<path id="motif" fill="#FFFFFF" stroke="#FFFFFF" stroke-width="{2 * ROUND:.1f}" stroke-linejoin="round" d="{"".join(parts)}"/>\n'
        f'</svg>\n'
    )
    out = os.path.join(HERE, "head-profile-v01.svg")
    open(out, "w").write(svg)
    print(f"head-profile-v01.svg: {len(parts)} diamonds, {len(svg) // 1024} KB")


if __name__ == "__main__":
    build()
