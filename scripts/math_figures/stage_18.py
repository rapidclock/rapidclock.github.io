"""Figures of Stage 18, complex analysis."""

from __future__ import annotations

import cmath
import math

from . import Axes, Fig, figure
from .stage_12 import _Open
from .stage_13 import _curve
from .stage_15 import _tip


# -- 18.1 differentiating a complex function ----------------------------------


def _late(c, stop, start=1.0, n=100):
    """x'(t) = -c x(t - 1) with x = start before t = 0, as a list with n values for each delay."""
    x = [start] * (n + 1)
    for i in range(int(stop * n)):
        x.append(x[-1] - c * (x[-1 - n] + x[-n]) / 2 / n)
    return x[n:]


_COIN = [cmath.exp(2j * math.pi * k / 48) for k in range(49)]
_LETTER = ((-0.3 - 0.55j, -0.3 + 0.55j, 0.4 + 0.55j), (-0.3 + 0.05j, 0.2 + 0.05j))


def _coin(f, x, y, size, A, B, colour="path"):
    """A coin with an F on it, turned and stretched by A, with a mirrored part B."""
    put = lambda h: (x + size * (A * h + B * h.conjugate()).real, y - size * (A * h + B * h.conjugate()).imag)  # noqa: E731
    f.poly([put(h) for h in _COIN], colour, colour, 2.2, closed=True)
    for stroke in _LETTER:
        f.poly([put(h) for h in stroke], "ink", None, 3.2)


def _spokes(f, x, y, size, change, colour="path"):
    """Eight short steps and what a map makes of them. The first two are marked."""
    for k in range(8):
        z = change(cmath.exp(1j * math.pi * k / 4)) * size
        tone, width = (("active", 3.2) if k == 0 else ("done", 3.2) if k == 1 else (colour, 1.7))
        _tip(f, x, y, x + z.real, y - z.imag, tone, width, 8 if k < 2 else 6)
        if k:
            w = z * (1 + 13 / abs(z))
            f.text(x + w.real, y - w.imag, str(k + 1), "muted" if k > 1 else tone, 13)
        else:
            w = z * (1 + 13 / abs(z))
            f.text(x + w.real, y - w.imag, "1", tone, 13)


@figure("dc-canal")
def _():
    f = Fig(560, 196, "A canal seen from above with a dotted line in the middle. The track of the boat begins one metre to the left, crosses the middle, swings half a metre to the other side, comes back a quarter, and slowly calms down.")
    x = _late(1.0, 9)
    ax = _Open(f, (30, 24, 510, 130), (0, 27), (-1.9, 1.9))
    f.rect(30, 24, 510, 130, "path", "path", 0)
    f.line(30, 24, 540, 24, "ink", 2.4)
    f.line(30, 154, 540, 154, "ink", 2.4)
    f.line(30, ax.Y(0), 540, ax.Y(0), "ink", 1.2, True)
    f.poly([(ax.X(3 * k / 100), ax.Y(v)) for k, v in enumerate(x)], "active", None, 3)
    for t in (0, 6, 13, 20):
        f.dot(ax.X(t), ax.Y(x[round(t * 100 / 3)]), "active", 4.6)
    f.text(ax.X(0) + 6, ax.Y(1) - 14, "1 m", "ink", 14, "start")
    f.text(ax.X(6), ax.Y(-0.5) + 17, "½ m", "ink", 14)
    f.text(ax.X(13), ax.Y(0.24) - 15, "¼ m", "ink", 14)
    for t in (0, 6, 13, 20):
        f.text(ax.X(t) + (12 if t == 0 else 0), 176, f"{t} s", "muted", 14)
    return f


@figure("dc-noreal")
def _():
    f = Fig(340, 236, "The curve of z plus e to the minus z for real z. It comes down from the left, has its lowest point at the height 1 above z = 0, and rises again.")
    ax = Axes(f, (34, 34, 262, 172), (-2, 3), (-0.4, 4), grid=None, ticks=1.0, xname="z", yname="f")
    ax.plot(lambda t: t + math.exp(-t), "path", 3)
    ax.seg(-2, 1, -0.45, 1, "compare", 1.4, True)
    ax.seg(0.15, 1, 3, 1, "compare", 1.4, True)
    ax.dot(0, 1, "active")
    ax.label(1.9, 0.52, "never below 1", "compare", 14)
    return f


@figure("dc-ring")
def _():
    f = Fig(560, 236, "Three rings of eight arrows. On the left the arrows 1 to 8 stand evenly all round, counted to the left. In the middle, after z squared, they are longer and turned by 27 degrees, in the same order. On the right, after the mirror, the arrow 1 still points to the east, and the others are counted to the right.")
    for x, name, change, colour in ((94, "short steps h", lambda h: h, "ink"), (290, "after z²", lambda h: h * (2 + 1j) / 1.62, "path"), (478, "after the mirror", lambda h: h.conjugate(), "compare")):
        _spokes(f, x, 108, 56, change, colour)
        f.text(x, 222, name, "ink", 15)
    return f


@figure("dc-walk")
def _():
    f = Fig(342, 330, "A map of the size of z plus e to the minus z in the plane, with rings around one place. A path of three arrows leads from i to the left and upwards, then a little back, to the middle of the rings.")
    ax = _Open(f, (44, 20, 280, 266), (-0.6, 0.2), (0.86, 1.62))
    goal = -0.3181315 + 1.3372357j
    size = lambda z: abs(z + cmath.exp(-z))  # noqa: E731
    for level in (0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6):
        ring = []
        for k in range(73):
            way = cmath.exp(2j * math.pi * k / 72)
            lo, hi = 0.0, 1.0
            for _ in range(40):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if size(goal + mid * way) < level else (lo, mid)
            ring.append(goal + lo * way)
        run = []
        for z in ring:
            if ax.xr[0] <= z.real <= ax.xr[1] and ax.yr[0] <= z.imag <= ax.yr[1]:
                run.append((ax.X(z.real), ax.Y(z.imag)))
            else:
                if len(run) > 1:
                    f.poly(run, "muted", None, 1.2)
                run = []
        if len(run) > 1:
            f.poly(run, "muted", None, 1.2)
    f.line(ax.X(0), 286, ax.X(0), 20, "ink", 1.3)
    f.line(44, 286, 324, 286, "ink", 1.3)
    for v in (-0.4, -0.2, 0.0):
        f.line(ax.X(v), 283, ax.X(v), 289, "ink", 1)
        f.text(ax.X(v), 302, f"{v:g}".replace("-", "−"), "muted", 13)
    for v, s in ((1, "*i*"), (1.5, "1.5*i*")):
        f.line(41, ax.Y(v), 47, ax.Y(v), "ink", 1)
        f.text(38, ax.Y(v), s, "muted", 13, "end")
    way = [1j]
    for _ in range(2):
        z = way[-1]
        way.append(z - (z + cmath.exp(-z)) / (1 - cmath.exp(-z)))
    for p, q in zip(way, way[1:]):
        _tip(f, ax.X(p.real), ax.Y(p.imag), ax.X(q.real), ax.Y(q.imag), "active", 3, 10)
    f.dot(ax.X(0), ax.Y(1), "active", 5)
    f.text(ax.X(0) + 9, ax.Y(1) + 4, "start", "active", 14, "start")
    f.text(ax.X(-0.2), ax.Y(1.13), "first step", "active", 14, "end")
    f.text(180, 320, "real part", "ink", 14)
    return f


@figure("dc-cr")
def _():
    f = Fig(560, 262, "Left, a step to the east and a step to the north, equally long. Right, their images: the east step has become an arrow 3 to the right and 1.5 up, the north step an arrow 1.5 to the left and 3 up. The parts are marked: what the one has to the right, the other has upwards, and what the one has upwards, the other has to the left.")
    _tip(f, 60, 180, 126, 180, "active", 3.4, 10)
    _tip(f, 60, 180, 60, 114, "done", 3.4, 10)
    f.text(132, 180, "east", "active", 15, "start")
    f.text(60, 100, "north", "done", 15)
    f.text(94, 246, "before", "ink", 15)
    x, y, k = 356, 200, 44
    f.line(x, y, x + 3 * k, y, "active", 1.6, True)
    f.line(x + 3 * k, y, x + 3 * k, y - 1.5 * k, "active", 1.6, True)
    f.line(x, y, x, y - 3 * k, "done", 1.6, True)
    f.line(x, y - 3 * k, x - 1.5 * k, y - 3 * k, "done", 1.6, True)
    _tip(f, x, y, x + 3 * k, y - 1.5 * k, "active", 3.4, 11)
    _tip(f, x, y, x - 1.5 * k, y - 3 * k, "done", 3.4, 11)
    u = 13 / math.hypot(1, 2)
    f.poly([(x + 2 * u, y - u), (x + 2 * u - u, y - u - 2 * u), (x - u, y - 2 * u)], "ink", None, 1.4)
    f.text(x + 1.6 * k, y + 15, "*u* changes", "active", 14)
    f.text(x + 3 * k + 8, y - 0.72 * k, "*v*", "active", 15, "start")
    f.text(x + 8, y - 2.1 * k, "*v*", "done", 15, "start")
    f.text(x - 0.72 * k, y - 3 * k - 13, "*u*", "done", 15)
    f.text(x + 30, 246, "after the map", "ink", 15)
    return f


@figure("dc-answers")
def _():
    f = Fig(340, 262, "The plane of the answers. The centre A lies at 2 + i. Around it is a circle with the radius one half with the answers for the directions east, north-east, north and north-west.")
    ax = _Open(f, (36, 16, 290, 210), (0, 2.9), (0, 2.1))
    f.line(36, 226, 326, 226, "ink", 1.3)
    f.line(36, 226, 36, 16, "ink", 1.3)
    for v in (1, 2):
        f.line(ax.X(v), 223, ax.X(v), 229, "ink", 1)
        f.text(ax.X(v), 243, str(v), "muted", 13)
        f.line(33, ax.Y(v), 39, ax.Y(v), "ink", 1)
        f.text(29, ax.Y(v), "*i*" if v == 1 else "2*i*", "muted", 13, "end")
    f.circle(ax.X(2), ax.Y(1), 50, "active", None, 2)
    _tip(f, ax.X(0), ax.Y(0), ax.X(2), ax.Y(1), "path", 3, 10)
    f.text(ax.X(1.05), ax.Y(0.52) - 14, "A", "path", 16, bold=True)
    f.line(ax.X(2), ax.Y(1), ax.X(2.5), ax.Y(1), "active", 2)
    f.text(ax.X(2.25), ax.Y(1) - 12, "|B|", "active", 15)
    for z, s, dx, dy, side in ((0.5, "east", 0, 17, "end"), (-0.5j, "north-east", 0, 17, "middle"), (-0.5, "north", -9, 0, "end"), (0.5j, "north-west", 0, -15, "middle")):
        f.dot(ax.X(2 + complex(z).real), ax.Y(1 + complex(z).imag), "active", 5)
        f.text(ax.X(2 + complex(z).real) + dx + (22 if s == "east" else 0), ax.Y(1 + complex(z).imag) + dy, s, "ink", 14, side)
    return f


@figure("dc-sub")
def _():
    f = Fig(342, 262, "The way that the filter adds, in metres, against the frequency from 0 to 100 hertz. The curve begins at 1.93, rises to 2.33 near 51 hertz and falls to 1.44 at 100. At 40 hertz it stands at 2.27.")
    ax = _Open(f, (44, 16, 280, 196), (0, 100), (0, 2.7))

    def metres(v):
        s = 1j * v / 80
        d = 1j / 80 * -2 * (math.sqrt(2) + 2 * s) / (1 + math.sqrt(2) * s + s * s)
        return -d.imag / (2 * math.pi) * 343

    f.line(44, 212, 328, 212, "ink", 1.3)
    f.line(44, 212, 44, 16, "ink", 1.3)
    for v in (1, 2):
        f.line(41, ax.Y(v), 324, ax.Y(v), "muted", 0.8)
        f.text(36, ax.Y(v), str(v), "muted", 13, "end")
    for v in (0, 20, 40, 60, 80, 100):
        f.line(ax.X(v), 209, ax.X(v), 215, "ink", 1)
        f.text(ax.X(v), 228, str(v), "muted", 13)
    _curve(ax, metres, 0, 100, "path", 3, 100)
    f.line(ax.X(40), ax.Y(0), ax.X(40), ax.Y(metres(40)), "active", 1.6, True)
    f.dot(ax.X(40), ax.Y(metres(40)), "active", 5.5)
    f.text(ax.X(43), ax.Y(1.45), "2.27 m at 40 Hz", "active", 14, "start")
    f.text(184, 250, "frequency in hertz", "ink", 14)
    return f


@figure("dc-coins")
def _():
    f = Fig(292, 306, "Four coins with the letter F. After the effect a the coin is round and turned to the left by 63 degrees. After b it is an egg, twice as long as wide, with a mirrored F. After c it is round and the F is mirrored. After d it is round and upright.")
    for x, y, name, A, B in ((76, 66, "(a)", 2 + 4j, 0), (216, 66, "(b)", 2, 6j), (76, 214, "(c)", 0, 0.08 - 0.06j), (216, 214, "(d)", 1.77, 0)):
        most = abs(A) + abs(B)
        _coin(f, x, y, 56 / most, complex(A), complex(B), "path" if name in "(a)(d)" else "compare")
        f.text(x, y + 74, name, "ink", 15)
    return f


@figure("dc-van")
def _():
    f = Fig(342, 280, "The rest of the hum as a number in the plane. With the bar the dots go in a straight line from 1 to 0. Without the bar they go outwards on a spiral.")
    ax = _Open(f, (14, 14, 314, 252), (-1.75, 2.55), (-2.55, 0.9))
    f.line(ax.X(-1.75), ax.Y(0), ax.X(2.55), ax.Y(0), "muted", 1.2)
    f.line(ax.X(0), ax.Y(-2.55), ax.X(0), ax.Y(0.9), "muted", 1.2)
    bad = [complex(1.1, -0.2 * math.sin(2 * math.pi / 3)) ** k for k in range(9)]
    good = [0.8 ** k for k in range(9)]
    f.poly([(ax.X(z.real), ax.Y(z.imag)) for z in bad], "warn", None, 2)
    for z in bad:
        f.dot(ax.X(z.real), ax.Y(z.imag), "warn", 4.6)
    for v in good:
        f.dot(ax.X(v), ax.Y(0), "done", 4.6)
    f.hollow(ax.X(1), ax.Y(0), "ink", 6.5)
    f.text(ax.X(1.12), ax.Y(0.2), "start", "ink", 14, "start")
    f.text(ax.X(0.3), ax.Y(0.28), "with the bar", "done", 14)
    f.text(ax.X(0.55), ax.Y(-1.2), "without", "warn", 14)
    f.text(ax.X(0.55), ax.Y(-1.2) + 18, "the bar", "warn", 14)
    return f


@figure("dc-hasty")
def _():
    f = Fig(292, 266, "Distance from the middle against time in delays, for three values of c. The calm one comes back without crossing the middle. For c = 1 the curve crosses and calms down. For c = 1.7 the swings grow.")
    ax = _Open(f, (22, 16, 262, 206), (0, 11), (-2.0, 2.3))
    f.line(ax.X(0), ax.Y(0), ax.X(11), ax.Y(0), "ink", 1.2)
    f.line(ax.X(0), ax.Y(-2), ax.X(0), ax.Y(2.3), "ink", 1.2)
    f.text(16, ax.Y(1), "1", "muted", 13, "end")
    for c, colour in ((1.7, "warn"), (1.0, "path"), (0.3679, "done")):
        f.poly([(ax.X(k / 100), ax.Y(v)) for k, v in enumerate(_late(c, 11))][::4], colour, None, 2.6)
    f.text(ax.X(7.9), ax.Y(2.02), "1.7", "warn", 15)
    f.text(ax.X(5.3), ax.Y(0.5), "1", "path", 15)
    f.text(ax.X(1.0), ax.Y(0.92), "0.37", "done", 15, "start")
    for v in (0, 2, 4, 6, 8, 10):
        f.text(ax.X(v), 236, str(v), "muted", 13)
    f.text(153, 256, "time in delays", "ink", 14)
    return f


@figure("dc-swirl")
def _():
    f = Fig(292, 188, "Two swirled nets of circles and rays with coins on them. On the left the coins have become long eggs. On the right they are round, small at one side of a seam and large at the other.")
    twirl = lambda z: z * cmath.exp(1j * abs(z))  # noqa: E731
    power = lambda r, a: math.exp(math.log(r) - 0.5 * a) * cmath.exp(1j * (a + 0.5 * math.log(r)))  # noqa: E731
    for x in (72, 220):
        f.rect(x - 68, 6, 136, 136, "muted", None, 1)
    k = 32
    for r in (0.5, 1, 1.5, 2):
        f.circle(72, 74, r * k, "muted", None, 1)
    for a in range(8):
        f.poly([(72 + k * w.real, 74 - k * w.imag) for w in (twirl(j / 10 * cmath.exp(1j * math.pi * a / 4)) for j in range(21))], "muted", None, 1)
    for r in (0.8, 1.6):
        for a in range(5):
            z = r * cmath.exp(2j * math.pi * (a + r / 2) / 5)
            f.poly([(72 + k * w.real, 74 - k * w.imag) for w in (twirl(z + 0.24 * h) for h in _COIN)], "compare", "compare", 1.8, closed=True)
    box = lambda w: abs(w.real) < 2.1 and abs(w.imag) < 2.1  # noqa: E731

    def draw(points, colour, width):
        run = []
        for w in points:
            if box(w):
                run.append((220 + k * w.real, 74 - k * w.imag))
            else:
                if len(run) > 1:
                    f.poly(run, colour, None, width)
                run = []
        if len(run) > 1:
            f.poly(run, colour, None, width)

    for r in (0.25, 0.5, 1, 2, 4, 8, 16):
        draw([power(r, 2 * math.pi * j / 90) for j in range(91)], "muted", 1)
    for a in range(8):
        draw([power(math.exp(-3 + 6.2 * j / 80), math.pi * a / 4) for j in range(81)], "muted", 1)
    draw([power(math.exp(-3 + 6.2 * j / 80), 0) for j in range(81)], "active", 2.6)
    for r in (0.7, 1.4, 2.8, 5.6):
        for a in (0.6, 1.8, 3.0, 4.2, 5.4):
            z = [(r * cmath.exp(1j * a) + 0.2 * r * h) for h in _COIN]
            image = [power(abs(w), a + cmath.phase(w * cmath.exp(-1j * a))) for w in z]
            if all(box(w) for w in image):
                f.poly([(220 + k * w.real, 74 - k * w.imag) for w in image], "path", "path", 1.8, closed=True)
    f.text(72, 162, "twirl", "ink", 14)
    f.text(220, 162, "power 1 + ½*i*", "ink", 14)
    f.text(220, 180, "with a seam", "active", 14)
    return f


@figure("dc-cable")
def _():
    f = Fig(292, 262, "The voltage at the farm against the power. The upper branch falls slowly from 230 volts and then faster and faster, down to 117 volts at 25.5 kilowatts, where it turns back into the lower branch, which goes to 0.")
    ax = _Open(f, (44, 16, 236, 192), (0, 29), (0, 250))
    f.line(44, 208, 284, 208, "ink", 1.3)
    f.line(44, 208, 44, 16, "ink", 1.3)
    for v in (100, 200):
        f.line(41, ax.Y(v), 47, ax.Y(v), "ink", 1)
        f.text(38, ax.Y(v), str(v), "muted", 13, "end")
    for v in (0, 10, 20):
        f.line(ax.X(v), 205, ax.X(v), 211, "ink", 1)
        f.text(ax.X(v), 224, str(v), "muted", 13)
    f.line(44, ax.Y(207), 280, ax.Y(207), "compare", 1.4, True)
    f.text(278, ax.Y(207) - 11, "207 V", "compare", 14, "end")

    def volts(p, sign):
        im = -0.2 * p / 230
        root = max(0.0, 115 ** 2 - 0.5 * p - im * im)
        return abs(complex(115 + sign * math.sqrt(root), im))

    top = 25469.02
    powers = [top * math.sin(math.pi / 2 * k / 60) for k in range(61)]
    f.poly([(ax.X(p / 1000), ax.Y(volts(p, 1))) for p in powers], "path", None, 3)
    f.poly([(ax.X(p / 1000), ax.Y(volts(p, -1))) for p in powers], "muted", None, 2.2)
    for p, s, dy in ((7400, "one car", -10), (14800, "two cars", 16)):
        f.dot(ax.X(p / 1000), ax.Y(volts(p, 1)), "active", 5)
        f.text(ax.X(p / 1000) - (4 if dy > 0 else 0), ax.Y(volts(p, 1)) + (18 if dy > 0 else 17), s, "active", 14)
    f.dot(ax.X(top / 1000), ax.Y(volts(top, 1)), "warn", 5)
    f.text(ax.X(top / 1000) - 10, ax.Y(volts(top, 1)), "fold", "warn", 14, "end")
    f.text(164, 248, "power in kilowatts", "ink", 14)
    return f


@figure("dc-bends")
def _():
    f = Fig(560, 214, "Three squares of the plane with axes. CReLU: the first quarter is dark, the third is white, the second and the fourth are dotted. zReLU: the first quarter is dark, everything else is white, and the two half-axes that border the first quarter are drawn thick. modReLU: a white disc in the middle, everything around it is dotted.")
    d = 78

    def dots(x, y, inside):
        for i in range(-9, 10):
            for j in range(-9, 10):
                p, q = i * 8 + 4 * (j % 2), j * 8
                if abs(p) < d - 3 and abs(q) < d - 3 and inside(p, q):
                    f.dot(x + p, y - q, "warn", 1.7)

    for x, name in ((92, "CReLU"), (280, "zReLU"), (468, "modReLU")):
        y = 92
        f.rect(x - d, y - d, 2 * d, 2 * d, "muted", None, 1.2)
        if name != "modReLU":
            f.rect(x, y - d, d, d, "path", "path", 0)
        if name == "CReLU":
            dots(x, y, lambda p, q: p * q < 0 and min(abs(p), abs(q)) > 3)
        if name == "modReLU":
            dots(x, y, lambda p, q: math.hypot(p, q) > 38)
            f.circle(x, y, 34, "warn", None, 2)
            f.text(x, y - 13, "0", "ink", 15)
        else:
            f.text(x + d / 2, y - d / 2, "1", "ink", 16, bold=True)
            f.text(x - d / 2, y + d / 2, "0", "ink", 15)
        f.line(x - d, y, x + d, y, "ink", 1.1)
        f.line(x, y - d, x, y + d, "ink", 1.1)
        if name == "zReLU":
            f.line(x, y, x + d, y, "warn", 3.4)
            f.line(x, y, x, y - d, "warn", 3.4)
            f.dot(x, y, "warn", 5)
            f.text(x - d / 2, y - d / 2, "0", "ink", 15)
            f.text(x + d / 2, y + d / 2, "0", "ink", 15)
        f.text(x, 194, name, "ink", 15)
    return f


# -- 18.2 analytic functions as maps ------------------------------------------


def _at(x, y, s):
    """Puts a number z of the plane on the paper, with 0 at (x, y) and s pixels for 1."""
    return lambda z: (x + s * z.real, y - s * z.imag)


def _trace(fn, a, b, n=60):
    return [fn(a + (b - a) * k / n) for k in range(n + 1)]


def _strand(f, points, colour, width=1.6, head=8, share=0.5):
    """A line with one arrow head on the way."""
    f.poly(points, colour, None, width)
    k = max(1, min(len(points) - 1, round(share * (len(points) - 1))))
    (x0, y0), (x1, y1) = points[k - 1], points[k]
    a = math.atan2(y1 - y0, x1 - x0)
    f.poly([(x1 - head * math.cos(a + s * 0.45), y1 - head * math.sin(a + s * 0.45)) for s in (-1,)] + [(x1, y1)] + [(x1 - head * math.cos(a + 0.45), y1 - head * math.sin(a + 0.45))], colour, None, width)


def _framed(f, points, box, colour, width):
    """Draws only the parts of a line that lie in the box (x0, y0, x1, y1)."""
    run = []
    for x, y in points + [(1e9, 1e9)]:
        if box[0] <= x <= box[2] and box[1] <= y <= box[3]:
            run.append((x, y))
        else:
            if len(run) > 1:
                f.poly(run, colour, None, width)
            run = []


def _sunk(w, p=2.5, q=10.0):
    """The way back from the ring with the pipe in the middle."""
    return (p - q * w) / (1 - w)


def _disc(z, a):
    return (z - a) / (1 - complex(a).conjugate() * z)


@figure("mp-pipe")
def _():
    f = Fig(340, 270, "A tube with the radius 5 in a cut. In it a pipe with the radius 2, whose middle lies 2 below the middle of the tube. One centimetre of wool below, five above.")
    x, y, s = 140, 136, 23
    f.circle(x, y, 5 * s, "path", "path", 2.6)
    f.circle(x, y + 2 * s, 2 * s, "active", "active", 2.4)
    f.text(x, y + 2 * s, "60°", "ink", 17, "middle", True)
    for y0, y1, words in ((y - 5 * s, y, "5 cm"), (y + 4 * s, y + 5 * s, "1 cm")):
        f.line(x, y0, x, y1, "ink", 2.2)
        for z in (y0, y1):
            f.line(x - 6, z, x + 6, z, "ink", 2.2)
        if words == "5 cm":
            f.text(x + 12, (y0 + y1) / 2, words, "ink", 16, "start")
        else:
            f.line(x + 9, (y0 + y1) / 2, x + 118, (y0 + y1) / 2, "muted", 1.2)
            f.text(x + 122, (y0 + y1) / 2, words, "ink", 16, "start")
    f.text(x + 122, y - 60, "wool", "path", 16, "start")
    f.line(x + 118, y - 60, x + 70, y - 46, "muted", 1.2)
    f.text(x + 122, y + 2 * s - 8, "pipe", "active", 16, "start")
    f.line(x + 118, y + 2 * s - 8, x + 2 * s + 2, y + 2 * s - 8, "muted", 1.2)
    return f


def _halls(f, left, right, size, heat=20):
    """Lines of equal temperature and ways of the heat, on both sheets."""
    f.poly(_trace(lambda t: left(5 * cmath.exp(1j * t)), 0, 2 * math.pi, 90), "path", "path", 2.6, closed=True)
    f.poly(_trace(lambda t: right(size * cmath.exp(1j * t)), 0, 2 * math.pi, 90), "path", "path", 2.6, closed=True)
    for k in range(heat):
        turn = cmath.exp(2j * math.pi * (k + 0.5) / heat)
        for put, back in ((left, lambda r: _sunk(r * turn)), (right, lambda r: 2 * size * r * turn)):
            f.poly([put(back(0.25 + 0.25 * j / 12)) for j in range(13)], "warn", None, 1.5)
    for r in (0.25 * 2 ** 0.25, 0.25 * 2 ** 0.5, 0.25 * 2 ** 0.75):
        f.poly(_trace(lambda t: left(_sunk(r * cmath.exp(1j * t))), 0, 2 * math.pi, 90), "ink", None, 1.7, closed=True)
        f.poly(_trace(lambda t: right(2 * size * r * cmath.exp(1j * t)), 0, 2 * math.pi, 90), "ink", None, 1.7, closed=True)
    f.poly(_trace(lambda t: left(2 + 2 * cmath.exp(1j * t)), 0, 2 * math.pi, 60), "active", "active", 2, closed=True)
    f.poly(_trace(lambda t: right(size / 2 * cmath.exp(1j * t)), 0, 2 * math.pi, 60), "active", "active", 2, closed=True)


@figure("mp-net")
def _():
    f = Fig(560, 280, "Left the tube with the pipe shifted to the right, with three lines of equal temperature that are circles with different centres, and curved ways of the heat. Right the same after the map: circles round one centre, and rays.")
    left, right = _at(136, 150, 24), _at(424, 150, 24)
    _halls(f, left, right, 5)
    _tip(f, 266, 150, 292, 150, "ink", 2.4, 9)
    f.text(279, 128, "map", "ink", 15)
    f.text(136, 14, "as it is", "ink", 15)
    f.text(424, 14, "after the map", "ink", 15)
    return f


@figure("mp-pair")
def _():
    f = Fig(340, 316, "Two families of curves in a square. The solid ones open to the sides and upwards, the dashed ones lie in the four corners. They cross at right angles everywhere except in the middle.")
    put, box = _at(170, 158, 70), (20, 8, 320, 308)
    for c in (0.5, 1.5, 3):
        for turn in (1, 1j, -1, -1j):
            _framed(f, _trace(lambda t: put(turn * (math.sqrt(c) * math.cosh(t) + 1j * math.sqrt(c) * math.sinh(t))), -2, 2, 160), box, "path", 2.4)
            pts = _trace(lambda t: put(turn * (math.exp(t) + 1j * c / 2 * math.exp(-t))), -4, 1.2, 200)
            for k in range(0, 200, 4):
                _framed(f, pts[k:k + 3], box, "warn", 2.2)
    for u in (1 + 1j, 1 - 1j):
        f.line(*put(-2.1 * u), *put(2.1 * u), "path", 2.4)
    for u in (1, 1j):
        f.line(*put(-2.1 * u), *put(2.1 * u), "warn", 2.2, dash=True)
    f.dot(*put(0j), "ink", 5)
    return f


@figure("mp-angles")
def _():
    f = Fig(520, 404, "Above, two paths leave the point 1 plus i with 40 degrees between them, and their images leave the point 2i with 40 degrees between them. Below, two paths leave the point 0 with 40 degrees between them, and their images leave it with 80 degrees between them.")
    for y, z, first in ((180, 1 + 1j, 5), (380, 0j, 12)):
        here, there = _at(92, y, 62), _at(388, y, 36 if z else 62)
        for put, r in ((here, 80), (there, 100)):
            x0, y0 = put(0j)
            f.line(x0 - r, y0, x0 + r, y0, "muted", 1.1)
            f.line(x0, y0 + 10, x0, y0 - 158, "muted", 1.1)
        for turn, colour in ((first, "active"), (first + 40, "done")):
            u = cmath.exp(1j * math.radians(turn))
            a, b = here(z), here(z + 1.25 * u)
            _tip(f, *a, *b, colour, 3.4, 11)
            line = _trace(lambda t: there((z + t * u) ** 2), 0, 1.02 if z else 1.25, 30)
            f.poly(line, colour, None, 3.4)
            _tip(f, *line[-2], *line[-1], colour, 3.4, 11)
        f.dot(*here(z), "ink", 5)
        f.dot(*there(z * z), "ink", 5)
        for put, w, a, b in ((here, z, first, first + 40), (there, z * z, (first + 45 if z else 2 * first), (first + 85 if z else 2 * first + 80))):
            cx, cy = put(w)
            f.arc(cx, cy, 34, a, b, "ink", 2)
            m = math.radians((a + b) / 2)
            f.text(cx + 54 * math.cos(m), cy - 54 * math.sin(m), f"{b - a}°", "ink", 15)
        f.text(262, y - 100, "z²", "ink", 17)
        _tip(f, 240, y - 78, 284, y - 78, "ink", 2.2, 9)
    return f


@figure("mp-ratio")
def _():
    f = Fig(560, 292, "The tube with the radius 5 and the pipe with the radius 2 round the place 2. The point p lies at 2.5 inside the pipe, the point q at 10 outside the tube. From a point on the tube two lines run to p and to q, the second twice as long. From a point on the pipe the second is four times as long.")
    put = _at(166, 146, 26)
    f.poly(_trace(lambda t: put(5 * cmath.exp(1j * t)), 0, 2 * math.pi, 90), "path", "path", 2.4, closed=True)
    f.poly(_trace(lambda t: put(2 + 2 * cmath.exp(1j * t)), 0, 2 * math.pi, 60), "active", "active", 2.4, closed=True)
    f.line(*put(-6), *put(14.6), "muted", 1.2)
    for z, colour in ((3 + 4j, "path"), (2 - 2j, "active")):
        f.line(*put(z), *put(2.5), "ink", 2.4)
        f.line(*put(z), *put(10), "ink", 2.4, dash=True)
        f.dot(*put(z), colour, 6)
    for z, name in ((2.5, "p"), (10, "q")):
        f.dot(*put(z), "ink", 5.5)
        x, y = put(z)
        f.text(x + (-14 if name == "p" else 12), y - 13, name, "ink", 18, "middle", True)
    f.text(*put(6.9 + 2.75j), "8.06", "ink", 15)
    f.text(*put(2.05 + 2.75j), "4.03", "ink", 15)
    f.text(*put(6.6 - 1.75j), "8.25", "ink", 15)
    f.text(*put(1.45 - 1.05j), "2.06", "ink", 15)
    return f


def _round(c, x, a=3.0):
    """The height y at which the air that came at the height c passes the place x, for a silo of radius a."""
    lo = math.sqrt(max(0.0, a * a - x * x)) + 1e-9
    hi = lo + abs(c) + a
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if m * (1 - a * a / (x * x + m * m)) < abs(c) else (lo, m)
    return math.copysign(lo, c)


@figure("mp-silo")
def _():
    f = Fig(560, 330, "Lines of air that come from the left, part in front of a round silo, crowd together at its sides and close again behind it. Three places are marked 1.5 metres from the wall: in front with the speed 0.56, at 45 degrees with 1.09, at the side with 1.44.")
    put = _at(280, 165, 24)
    for k in range(-6, 7):
        c = (k + (0.5 if k >= 0 else -0.5)) if k else 0.35
        for c in ((c,) if k else (0.45, -0.45)):
            line = [put(x / 10 + 1j * _round(c, x / 10)) for x in range(-114, 115, 2)]
            _framed(f, line, (6, 6, 554, 324), "warn", 1.7)
    for y in (0.45, -1.5, 2.5, -3.5, 4.5):
        _tip(f, *put(-11.2 + 1j * _round(y, -11.2)), *put(-10.4 + 1j * _round(y, -10.4)), "warn", 1.7, 8)
    f.circle(280, 165, 72, "path", "path", 2.6)
    f.text(280, 165, "silo", "ink", 18, "middle", True)
    for z, words, dx, dy, anchor in ((-4.5, "0.56", -10, -15, "middle"), (4.5 * cmath.exp(1.25j * math.pi), "1.09", -12, 14, "end"), (-4.5j, "1.44", 12, 13, "start")):
        x, y = put(z)
        u = z / abs(z)
        f.line(*put(3 * u), x, y, "ink", 2.6)
        f.dot(x, y, "active", 6.5)
        f.rect(x + dx - (44 if anchor == "end" else 0 if anchor == "start" else 22), y + dy - 9, 44, 18, "muted", None, 0)
        f.out[-1] = f.out[-1].replace("f-none", "f-surface")
        f.text(x + dx + (-22 if anchor == "end" else 22 if anchor == "start" else 0), y + dy, words, "ink", 15, "middle", True)
    return f


@figure("mp-stripe")
def _():
    f = Fig(560, 356, "Below, a pipe in the ground, with curved lines that run from it up to the surface, crowded above the pipe and rare further away. Above, the curve of the outflow: a hump with its peak over the pipe. At half of its height it is as wide as twice the depth.")
    put = _at(280, 160, 2.7)
    f.rect(0, 160, 560, 196, "path", "path", 0)
    f.line(0, 160, 560, 160, "ink", 2.6)
    for k in range(24):
        turn = cmath.exp(2j * math.pi * (k + 0.5) / 24)
        w = [(0.2 + 0.8 * j / 60) * turn for j in range(61)]
        _framed(f, [put(24j * (v + 1) / (v - 1)) for v in w if abs(v - 1) > 1e-6], (2, 160, 558, 352), "warn", 1.7)
    f.circle(*put(-26j), 27, "active", "active", 2)
    top = lambda x: 160 - 118 * 576 / (x * x + 576)  # noqa: E731
    f.poly([(280 + 2.7 * x, top(x)) for x in range(-103, 104, 2)], "active", None, 3)
    f.line(280, 160, 280, top(0), "muted", 1.3, dash=True)
    x0, x1 = 280 - 2.7 * 24, 280 + 2.7 * 24
    f.line(x0, top(24), x1, top(24), "ink", 2.2)
    for x in (x0, x1):
        f.line(x, top(24) - 6, x, top(24) + 6, "ink", 2.2)
    f.text(280, top(24) + 15, "48 cm", "ink", 15, "middle", True)
    f.text(x1 + 16, top(0) + 12, "heat that comes out", "active", 15, "start")
    f.text(8, 176, "surface", "ink", 14, "start")
    return f


@figure("mp-well")
def _():
    f = Fig(340, 356, "A straight river on the left, a well 60 metres to the right of it. Curved lines run from the river to the well. The stretch of the river from 20 metres below to 60 metres above the nearest point is thick, and from the well the two ends of it are seen under 45 and 18.4 degrees from the shortest way.")
    put = _at(66, 196, 1.95)
    f.rect(8, 6, 50, 344, "path", "path", 0)
    f.text(33, 330, "river", "path", 15)
    for k in range(28):
        turn = cmath.exp(2j * math.pi * (k + 0.5) / 28)
        w = [(1 - 0.95 * j / 60) * turn for j in range(61)]
        line = [put(60 * (1 + v) / (1 - v)) for v in w if abs(v - 1) > 1e-6]
        _framed(f, line, (59, 6, 334, 350), "warn", 1.4)
    f.line(62, 6, 62, 350, "path", 3)
    f.line(62, put(60j)[1], 62, put(-20j)[1], "active", 9)
    for z in (60j, 0j, -20j):
        f.line(*put(z), *put(60), "ink", 2, dash=z == 0)
    f.dot(*put(60), "ink", 8)
    x, y = put(60)
    f.arc(x, y, 44, 135, 180, "ink", 2)
    f.arc(x, y, 58, 180, 198.4, "ink", 2)
    for dx, dy, words in ((-62, -23, "45°"), (-84, 13, "18.4°")):
        f.rect(x + dx - 19, y + dy - 9, 38, 18, "muted", None, 0)
        f.out[-1] = f.out[-1].replace("f-none", "f-surface")
        f.text(x + dx, y + dy, words, "ink", 14, "middle", True)
    f.text(x + 14, y - 2, "well", "ink", 16, "start", True)
    for z, words in ((60j, "60 m"), (-20j, "20 m")):
        f.text(33, put(z)[1], words, "active", 14, "middle", True)
    return f


@figure("mp-corners")
def _():
    f = Fig(560, 262, "Left, an inner corner of a wall: the lines of the wind come down, bend round far from the corner and leave to the right. Right, an outer edge of a house: the lines crowd together at the edge as they go round it.")
    put = _at(30, 236, 66)
    f.rect(8, 6, 22, 252, "path", "path", 0)
    f.rect(8, 236, 250, 22, "path", "path", 0)
    f.poly([(30, 6), (30, 236), (258, 236)], "path", None, 3)
    for c in (0.18, 0.7, 1.6, 2.9, 4.6):
        line = [put(math.exp(t) + 1j * c / math.exp(t)) for t in [-4 + 0.05 * k for k in range(110)]]
        _framed(f, line, (32, 8, 256, 234), "warn", 1.8)
        r = math.sqrt(c)
        _tip(f, *put(r * 0.96 + 1j * c / r / 0.96), *put(r * 1.04 + 1j * c / r / 1.04), "warn", 1.8, 9)
    put = _at(420, 130, 66)
    f.rect(420, 130, 134, 128, "path", "path", 0)
    f.poly([(554, 130), (420, 130), (420, 258)], "path", None, 3)
    for c in (0.12, 0.45, 0.85, 1.3):
        line = [put(cmath.exp(1.5 * cmath.log(x / 20 + 1j * c))) for x in range(80, -81, -1)]
        _framed(f, line, (290, 8, 554, 256), "warn", 1.8)
        a, b = put(cmath.exp(1.5 * cmath.log(0.04 + 1j * c))), put(cmath.exp(1.5 * cmath.log(-0.04 + 1j * c)))
        _tip(f, *a, *b, "warn", 1.8, 9)
    return f


@figure("mp-dyke")
def _():
    f = Fig(560, 300, "A dyke on sand in a cut. On the left the water stands 3 metres high, on the right the meadow is dry. Below the dyke lines run in half ellipses from the ground on the left to the meadow on the right. The innermost hugs the foot of the dyke.")
    put = _at(280, 130, 11.5)
    f.rect(0, 130, 560, 170, "path", "path", 0)
    f.rect(0, 130 - 40, 165, 40, "compare", "compare", 0)
    f.line(0, 90, 208, 90, "compare", 2.6)
    f.poly([put(-10), put(-3 + 5.4j), put(3 + 5.4j), put(10)], "ink", "muted", 2.2, closed=True)
    f.line(0, 130, *put(-10), "ink", 2.4)
    f.line(*put(10), 560, 130, "ink", 2.4)
    for v in (0.12, 0.38, 0.66, 0.94, 1.22, 1.46):
        line = [put(10 * cmath.cos(math.pi * (1 - k / 80) + 1j * v)) for k in range(81)]
        _strand(f, line, "warn", 1.9, 9, 0.52)
    f.text(74, 110, "3 metres", "ink", 15)
    f.text(484, 112, "meadow", "ink", 15)
    f.text(280, 100, "dyke", "ink", 18, "middle", True)
    for z in (-10, 10):
        f.dot(*put(z), "active", 5.5)
    f.text(18, 284, "sand", "ink", 15, "start")
    return f


def _family():
    """A tree in the disc: for each person the place, the parent's place, and the size of the picture there."""
    people = [(0j, None)]
    now = [(0j, 1 + 0j, (0, 118, 236), 0.6)]
    for _ in range(4):
        later = []
        for a, u, turns, t in now:
            for turn in turns:
                s = t * cmath.exp(1j * math.radians(turn))
                b = (a + u * s) / (1 + a.conjugate() * u * s)
                v = u / (1 + a.conjugate() * u * s) ** 2 * cmath.exp(1j * math.radians(turn))
                people.append((b, a))
                later.append((b, v / abs(v), (-58, 0, 58) if len(later) % 3 == 0 else (-44, 44), 0.56))
        now = later
    return people


@figure("mp-tree")
def _():
    f = Fig(560, 292, "Two discs with the same tree. On the left its root stands in the middle, and one person is marked half-way to the right rim. On the right this person stands in the middle, with all branches, and the root has moved to the left.")
    people = _family()
    for x, a in ((140, 0), (420, 0.6)):
        put = _at(x, 146, 132)
        f.circle(x, 146, 132, "path", "path", 2)
        for z, parent in people[1:]:
            w0, w1 = _disc(z, a), _disc(parent, a)
            t = _disc(w1, w0)
            line = [put((s * t + w0) / (1 + w0.conjugate() * s * t)) for s in (0, 0.2, 0.4, 0.6, 0.8, 1)]
            size = 1 - max(abs(w0), abs(w1)) ** 2
            if size > 0.012:
                f.poly(line, "ink", None, 0.8 + 1.6 * min(1, size * 1.4))
        for k, (z, _parent) in enumerate(people):
            w = _disc(z, a)
            size = 1 - abs(w) ** 2
            if size > 0.03:
                f.dot(*put(w), "active" if k == 1 else "done", 1.6 + 7.5 * size)
    return f


def _square(r, n=60):
    """The logarithm of a square with the half side r, once round."""
    out = []
    for k in range(4 * n + 1):
        t = 2 * math.pi * k / (4 * n)
        out.append(math.log(r / max(abs(math.cos(t)), abs(math.sin(t)))) + 1j * t)
    return out


def _scene():
    """A frame with a house, a sun and a hill, in logarithms, as (line, colour, width)."""
    def logs(points, closed=True):
        pts = points + points[:1] if closed else points
        out = []
        for a, b in zip(pts, pts[1:]):
            out += [cmath.log(a + (b - a) * k / 12) for k in range(12)]
        out.append(cmath.log(pts[-1]))
        for k in range(1, len(out)):
            while out[k].imag - out[k - 1].imag > math.pi:
                out[k] -= 2j * math.pi
            while out[k].imag - out[k - 1].imag < -math.pi:
                out[k] += 2j * math.pi
        return out

    house = [0.42 - 0.84j, 0.86 - 0.84j, 0.86 - 0.5j, 0.64 - 0.26j, 0.42 - 0.5j]
    door = [0.57 - 0.84j, 0.57 - 0.62j, 0.71 - 0.62j, 0.71 - 0.84j]
    sun = [-0.6 + 0.62j + 0.17 * cmath.exp(2j * math.pi * k / 20) for k in range(20)]
    hill = [-0.98 - 0.4j, -0.7 - 0.12j, -0.52 - 0.34j, -0.36 - 0.2j, -0.2 - 0.62j]
    bird = [0.3 + 0.66j, 0.42 + 0.58j, 0.5 + 0.7j, 0.6 + 0.6j, 0.72 + 0.7j]
    small = [0.17 * cmath.exp(2j * math.pi * (k / 6 + 0.08)) * (1 if k % 2 else 0.8) for k in range(6)]
    return [(_square(1), "active", 3.4), (_square(0.3), "muted", 1.4), (_square(0.12), "muted", 1.4), (logs(house), "ink", 2.2), (logs(door, False), "ink", 1.6),
            (logs(sun), "warn", 2.6), (logs(hill, False), "done", 2.6), (logs(bird, False), "ink", 1.8), (logs(small), "done", 1.6)]


@figure("mp-droste")
def _():
    f = Fig(600, 236, "Three panels. Left a square frame with a house, a sun and a hill, and in the middle the same picture 16 times smaller. In the middle panel a wallpaper that repeats to the side and upwards, with a dashed arrow from one frame line to the next, slanting. On the right the twisted picture, in which the frame line winds inwards.")
    L = math.log(16)
    scene = _scene()
    put = _at(98, 118, 88)
    for line, colour, width in scene:
        for m in (0, -1, -2):
            if m == 0 or colour != "muted":
                f.poly([put(cmath.exp(z + m * L)) for z in line], colour, None, max(0.8, width * (1 if m == 0 else 0.42 if m == -1 else 0.2)))
    s, box = 17.4, (210, 8, 390, 228)
    put = _at(289, 226, s)
    for line, colour, width in scene:
        for m in (-2, -1, 0, 1, 2):
            for n in (-1, 0, 1, 2):
                _framed(f, [put(z + m * L + 2j * math.pi * n) for z in line], box, colour, width * 0.62)
    f.rect(210, 8, 180, 220, "ink", None, 1.4)
    a = -L / 2 - 0.4 + 2.6j
    _tip(f, *put(a), *put(a + L + 2j * math.pi), "ink", 0.1, 12)
    f.line(*put(a), *put(a + L + 2j * math.pi), "ink", 3, dash=True)
    alpha = 2j * math.pi / (2j * math.pi + L)
    put, box = _at(498, 118, 60), (404, 8, 592, 228)
    for line, colour, width in scene:
        for m in range(-6, 5):
            size = abs(cmath.exp(alpha * (line[0] + m * L)))
            if 0.012 < size < 60:
                _framed(f, [put(cmath.exp(alpha * (z + m * L))) for z in line], box, colour, max(0.7, min(width, width * size ** 0.5)))
    f.rect(404, 8, 188, 220, "ink", None, 1.4)
    return f


@figure("mp-tile")
def _():
    f = Fig(480, 268, "Left a square tile with a net and the same mark twice, the second one turned by half a round. Right its image under z squared: a lens with two corners, above and below, with the mark once.")
    one, two = _at(116, 134, 92), _at(364, 134, 58)
    grid = [k / 4 for k in range(-4, 5)]
    for c in grid:
        wide = 2.8 if abs(c) == 1 else 1.1
        colour = "path" if abs(c) == 1 else "muted"
        f.line(*one(c - 1j), *one(c + 1j), colour, wide)
        f.line(*one(-1 + 1j * c), *one(1 + 1j * c), colour, wide)
        if c >= 0:
            f.poly(_trace(lambda t: two((c + 1j * t) ** 2), -1, 1, 40), colour, None, wide)
            f.poly(_trace(lambda t: two((t + 1j * c) ** 2), -1, 1, 40), colour, None, wide)
    mark = ((0.42 + 0.22j, 0.42 + 0.78j, 0.8 + 0.78j), (0.42 + 0.5j, 0.68 + 0.5j))
    for stroke in mark:
        pts = [a + (b - a) * k / 10 for a, b in zip(stroke, stroke[1:]) for k in range(11)]
        for sign in (1, -1):
            f.poly([one(sign * z) for z in pts], "active", None, 4)
        f.poly([two(z * z) for z in pts], "active", None, 4)
    for z in (1 + 1j, -1 - 1j):
        f.dot(*one(z), "warn", 6)
    for z in (1 - 1j, -1 + 1j):
        f.dot(*one(z), "done", 6)
    f.dot(*two(2j), "warn", 6)
    f.dot(*two(-2j), "done", 6)
    f.text(252, 112, "z²", "ink", 17)
    _tip(f, 230, 134, 276, 134, "ink", 2.2, 9)
    return f


@figure("mp-tube")
def _():
    f = Fig(520, 256, "Two round pictures of a chessboard in rings. Left the rings get narrow quickly towards the middle, and the fields become flat. Right all fields keep the shape of a square and only get smaller.")
    s = 2 * math.pi / 14
    for x, ring in ((128, lambda t: 1 / (1 + t)), (392, lambda t: math.exp(-t))):
        put = _at(x, 128, 120)
        for k in range(9):
            for j in range(14):
                if (k + j) % 2 == 0:
                    a, b = ring(k * s), ring((k + 1) * s)
                    side = [b * cmath.exp(1j * s * (j + i / 5)) for i in range(6)] + [a * cmath.exp(1j * s * (j + i / 5)) for i in range(5, -1, -1)]
                    f.poly([put(z) for z in side], "path", "solid-path", 0.6, closed=True)
        f.circle(x, 128, 120, "ink", None, 2)
        f.circle(x, 128, 120 * ring(9 * s), "ink", None, 1.2)
    return f


# -- 18.3 integrals along a path ----------------------------------------------


_ZONE = [-3-2j, 4-2j, 4+3j, 2+3j, 2-1j, -1-1j, -1+3j, -3+3j]


def _border(f, put, corners, colour, width=2.4, fill=None, head=9, shares=(0.5,)):
    """A closed border with straight sides, with an arrow head on each side."""
    f.poly([put(z) for z in corners], colour, fill, width, closed=True)
    for a, b in zip(corners, corners[1:] + corners[:1]):
        for share in shares:
            (x0, y0), (x1, y1) = put(a), put(a + share * (b - a))
            t = math.atan2(y1 - y0, x1 - x0)
            x1, y1 = x1 + head / 2 * math.cos(t), y1 + head / 2 * math.sin(t)
            f.poly([(x1 - head * math.cos(t - 0.45), y1 - head * math.sin(t - 0.45)), (x1, y1), (x1 - head * math.cos(t + 0.45), y1 - head * math.sin(t + 0.45))], colour, None, width)


def _runs(f, points, test, put, colour, width):
    """Draws only the parts of a line for which the test is true."""
    run = []
    for z in points + [None]:
        if z is not None and test(z):
            run.append(put(z))
        else:
            if len(run) > 1:
                f.poly(run, colour, None, width)
            run = []


def _smooth(points, n=14):
    """A soft line through all the points."""
    P = [points[0]] + list(points) + [points[-1]]
    out = []
    for a, b, c, d in zip(P, P[1:], P[2:], P[3:]):
        for k in range(n):
            t = k / n
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t**3))
    return out + [points[-1]]


@figure("ip-zone")
def _():
    f = Fig(340, 262, "A zone in the shape of a U with straight sides. The scooter stands at 0, in the gap between its two arms. A second place is marked at 3, in the right arm.")
    put = _at(158, 142, 38)
    _border(f, put, _ZONE, "path", 2.6, "path")
    for z in _ZONE:
        f.dot(*put(z), "path", 4.5)
    x, y = put(0)
    f.dot(x, y, "active", 7)
    f.text(x, y - 20, "scooter", "active", 16, "middle", True)
    f.text(x + 14, y + 5, "0", "ink", 16, "start")
    x, y = put(3)
    f.dot(x, y, "ink", 5)
    f.text(x + 12, y + 5, "3", "ink", 16, "start")
    f.text(put(-2)[0], put(1.2j)[1], "zone", "ink", 16)
    x, y = put(-3-2j)
    f.text(x, y + 22, "−3 − 2i", "ink", 15, "middle")
    x, y = put(4+3j)
    f.text(x - 2, y - 14, "4 + 3i", "ink", 15, "middle")
    return f


@figure("ip-step")
def _():
    f = Fig(340, 216, "From the place 0 a line of sight runs to z. At z a small step h begins. It is split into a part along the line of sight and a part across it.")
    put = _at(26, 178, 1)
    z = 214 * cmath.exp(0.36j)
    along, across = 58 * cmath.exp(0.36j), 72j * cmath.exp(0.36j)
    f.line(*put(0), *put(z), "ink", 1.8)
    f.line(*put(0), *put(z + along + across), "muted", 1.4, dash=True)
    _tip(f, *put(z), *put(z + along), "compare", 2.6, 10)
    _tip(f, *put(z + along), *put(z + along + across), "active", 2.6, 10)
    _tip(f, *put(z), *put(z + along + across), "path", 3.4, 12)
    f.dot(*put(0), "ink", 5)
    f.dot(*put(z), "ink", 5)
    f.text(*put(-8 - 20j), "0", "ink", 17)
    x, y = put(z)
    f.text(x - 2, y + 24, "z", "ink", 17)
    x, y = put(z + (along + across) * 0.55)
    f.text(x - 16, y - 4, "h", "path", 18, "middle", True)
    x, y = put(z + along * 0.6)
    f.text(x + 6, y + 27, "along", "compare", 16)
    x, y = put(z + along + across * 0.5)
    f.text(x + 10, y + 4, "across", "active", 16, "start")
    far = cmath.phase(z + along + across)
    f.arc(*put(0), 96, math.degrees(0.36), math.degrees(far), "active", 2.4, None)
    f.text(*put(100 * cmath.exp(1j * far) + 16j - 8), "turn", "active", 15, "end")
    return f


@figure("ip-chains")
def _():
    f = Fig(340, 330, "A circle in 16 steps, and three chains of the same steps after they have been multiplied. With one over z the chain is a straight line upwards. With z it is a small ring, run round twice. With one over z squared it is a larger ring, run round once.")
    s, n = 42, 16
    corner = [cmath.exp(2j * math.pi * k / n) for k in range(n + 1)]
    steps = [(corner[k] * cmath.exp(1j * math.pi / n), corner[k + 1] - corner[k]) for k in range(n)]
    put = _at(66, 84, s)
    for k in range(n):
        _tip(f, *put(corner[k]), *put(corner[k + 1]), "ink", 2, 7)
    f.dot(*put(0), "ink", 3.5)
    f.dot(*put(1), "done", 5)
    f.text(66, 158, "the 16 steps", "ink", 15)
    for fn, x, y, start, colour, words, wx, wy in (
        (lambda z: 1 / z, 172, 298, 0, "path", "1/z", 172, 320),
        (lambda z: z, 270, 84, 0.5, "active", "z", 270, 158),
        (lambda z: 1 / z**2, 270, 232, -1, "compare", "1/z²", 270, 306),
    ):
        put = _at(x, y, s)
        place = start
        f.dot(*put(place), "done", 5)
        for z, h in steps:
            after = place + fn(z) * h
            _tip(f, *put(place), *put(after), colour, 2.2, 7)
            place = after
        f.text(wx, wy, words, colour, 17, "middle", True)
    return f


@figure("ip-sweep")
def _():
    f = Fig(340, 226, "A closed border away from 0. The line of sight from 0 sweeps over the whole fan up to the far side, and on the way back over the piece in front of the near side.")
    put = _at(24, 200, 62)
    ring = [3.35 + 1.65j + (1.35 + 0.18 * math.cos(3 * t)) * cmath.exp(1j * t) * (1 if math.cos(t) > 2 else 1) for t in [2 * math.pi * k / 120 for k in range(121)]]
    angles = [cmath.phase(z) for z in ring]
    low, high = angles.index(min(angles)), angles.index(max(angles))
    far = ring[low:high + 1] if low < high else ring[low:-1] + ring[:high + 1]
    near = ring[high:low + 1] if high < low else ring[high:-1] + ring[:low + 1]
    f.poly([put(0)] + [put(z) for z in far], "path", "path", 0.1, closed=True)
    f.poly([put(0)] + [put(z) for z in near], "warn", "warn", 0.1, closed=True)
    k = int(0.55 * len(far))
    f.poly([put(0), put(far[k]), put(far[k + 5])], "path", "solid-path", 1, closed=True)
    f.line(*put(0), *put(far[0]), "muted", 1.4)
    f.line(*put(0), *put(far[-1]), "muted", 1.4)
    _strand(f, [put(z) for z in far], "path", 3, 11, 0.3)
    _strand(f, [put(z) for z in near], "warn", 3, 11, 0.5)
    f.dot(*put(0), "ink", 5)
    f.text(16, 218, "0", "ink", 16)
    f.text(*put(3.55 + 1.35j), "inside", "ink", 16)
    f.text(330, 206, "far side: plus", "path", 15, "end")
    f.text(12, 24, "near side: minus", "warn", 15, "start")
    return f


@figure("ip-rod")
def _():
    f = Fig(340, 246, "A rail, a card of 6 by 12 centimetres above it, and the rod with foot, wheel and needle when the needle is on the upper right and on the upper left corner of the card.")
    put = _at(128, 196, 12)
    card = [10, 16, 16 + 12j, 10 + 12j]
    _border(f, put, card, "path", 2.4, "path", 9)
    f.line(8, 196, 332, 196, "ink", 2.4)
    for z, foot, width in ((16 + 12j, 0, 4), (10 + 12j, -6, 4)):
        u = (z - foot) / 20
        f.line(*put(foot), *put(z), "active", width)
        w = foot + 7 * u
        f.line(*put(w - 0.95j * u), *put(w + 0.95j * u), "ink", 5)
        f.dot(*put(foot), "active", 6.5)
        f.dot(*put(z), "compare", 5.5)
    f.text(*put(13 + 5j), "card", "ink", 16)
    x, y = put(-6)
    f.text(x, y + 24, "−6", "ink", 15)
    x, y = put(0)
    f.text(x, y + 24, "0", "ink", 15)
    f.text(*put(10 - 2j), "10", "ink", 15)
    f.text(*put(16 - 2j), "16", "ink", 15)
    f.text(6, 180, "rail", "ink", 15, "start")
    f.text(100, 90, "wheel", "ink", 15, "end")
    f.line(103, 94, 117, 141, "muted", 1.2)
    f.text(*put(5 + 13.4j), "needle", "compare", 15)
    f.text(56, 236, "foot", "active", 15, "middle")
    return f


@figure("ip-corks")
def _():
    f = Fig(300, 288, "A ring with the radius of 2 metres round a hole. From each of four corks an arrow shows its velocity. All four arrows turn to the left round the hole and point a little inwards.")
    put = _at(150, 140, 40)
    f.circle(150, 140, 80, "muted", None, 1.6)
    f.dot(150, 140, "ink", 9)
    f.text(150, 166, "hole", "ink", 15)
    for z, v, dx, dy, anchor in ((2, -1 + 4j, 8, -2, "start"), (2j, -2 - 3j, -10, 6, "end"), (-2, 5 - 4j, -26, 6, "end"), (-2j, 6 + 3j, 4, -12, "middle")):
        _tip(f, *put(z), *put(z + v * 0.28), "path", 3, 11)
        f.dot(*put(z), "active", 6)
        x, y = put(z + v * 0.28)
        word = f"{int(v.real)} {'+' if v.imag > 0 else '−'} {abs(int(v.imag))}i".replace("-", "−")
        f.text(x + dx, y + dy, word, "path", 15, anchor)
    for z, word, dx, dy, anchor in ((2, "2", 14, 6, "start"), (2j, "2i", 0, -14, "middle"), (-2, "−2", -12, 6, "end"), (-2j, "−2i", 0, 24, "middle")):
        x, y = put(z)
        f.text(x + dx, y + dy, word, "ink", 15, anchor)
    return f


@figure("ip-yard")
def _():
    f = Fig(340, 176, "Two parks with a playground. Left, both borders run to the left, and the sums are 1 in the park and 2 in the playground. Right, the border of the playground runs to the right, and the sums are 1 and 0.")
    park, play = [0, 10, 10 + 8j, 8j], [3 + 2j, 7 + 2j, 7 + 5j, 3 + 5j]
    for x, inner, words, number, tone in ((14, play, "both to the left", "2", "warn"), (188, play[::-1], "hole to the right", "0", "done")):
        put = _at(x, 144, 14)
        _border(f, put, park, "path", 2.4, "path", 9)
        f.poly([put(z) for z in inner], "muted", None, 0.1, closed=True)
        _border(f, put, inner, tone, 2.4, "warn" if number == "2" else None, 9)
        if number == "0":
            f.rect(*put(3 + 5j), 56, 42, "muted", None, 0)
            f.out[-1] = f.out[-1].replace("f-none", "f-surface")
            _border(f, put, inner, tone, 2.4, None, 9)
        f.text(*put(5 + 3.1j), number, "ink", 20, "middle", True)
        f.text(*put(1.5 + 3.6j), "1", "ink", 20, "middle", True)
        f.text(*put(5 - 1.7j), words, "ink", 15)
    return f


@figure("ip-crank")
def _():
    f = Fig(286, 178, "Left, a circle round 0 with the readings of the crank. Right, the same circle, moved by 6. The place 0 now lies outside it.")
    readings = [5, 3 + 4j, -3 + 4j, -5, -3 - 4j, 4 - 3j]
    for x, shift, colour in ((62, 0, "path"), (162, 6, "warn")):
        put = _at(x, 82, 10)
        f.circle(*put(shift), 50, colour, None, 1.8)
        f.line(*put(-5.6 if not shift else -1.4), *put(shift + 5.4), "muted", 1.2)
        for z in readings:
            f.line(*put(0), *put(z + shift), "muted", 1)
            f.dot(*put(z + shift), colour, 4.5)
        f.dot(*put(0), "ink", 5)
        f.text(put(0)[0] - (0 if not shift else 12), 82 + (20 if not shift else 6), "0", "ink", 15)
    f.text(62, 166, "one round", "path", 15)
    f.text(222, 166, "no round", "warn", 15)
    return f


@figure("ip-finger")
def _():
    f = Fig(340, 190, "Two round pieces of a fingertip. Left, the ridges bend round a point like a hairpin. Right, three streams of ridges meet at a point. Eight short marks round each point show the direction of the ridges.")
    s = 74
    for x, words, sign in ((84, "loop", 1), (256, "delta", -1)):
        put = _at(x, 88, s)
        f.circle(x, 88, s, "muted", None, 1.4)
        lines = []
        for j in range(1, 13):
            d = 0.105 * j
            span = [3.2 * (k / 100 - 1) for k in range(201)]
            if sign > 0:
                lines.append([1j * (d + 1j * t) ** 2 for t in span])
            else:
                for turn in (90, 210, 330):
                    lines.append([cmath.exp(1j * math.radians(turn)) * (d + 1j * t) ** (2 / 3) for t in span])
        for line in lines:
            _runs(f, line, lambda z: abs(z) < 0.985, put, "path", 1.5)
        for k in range(8):
            place = 0.66 * cmath.exp(1j * math.pi * (k / 4 - 0.5))
            way = 0.12 * cmath.exp(1j * math.pi * (0.5 + sign * k / 8))
            f.line(*put(place - way), *put(place + way), "active", 5)
        f.text(x, 182, words, "ink", 16)
    return f


@figure("ip-heart")
def _():
    f = Fig(330, 274, "A loop with five corners. To the right the volume from 40 to 130 millilitres, upwards the pressure from 0 to 130. The loop is walked to the left: along the bottom to the right, up, and back along the top.")
    def put(z):
        return 52 + (z.real - 40) * 2.8, 226 - z.imag * 1.55
    for v in (50, 90, 120):
        f.line(*put(v), *put(v + 125j), "muted", 0.8, dash=True)
        f.text(put(v)[0], 246, str(v), "ink", 15)
    for p in (0, 40, 80, 120):
        f.line(*put(40 + p * 1j), *put(134 + p * 1j), "muted", 0.8, dash=p > 0)
        f.text(44, put(p * 1j)[1] + 5, str(p), "ink", 15, "end")
    beat = [50 + 5j, 120 + 10j, 120 + 80j, 90 + 120j, 50 + 95j]
    _border(f, put, beat, "active", 2.8, "active", 11)
    for z in beat:
        f.dot(*put(z), "active", 5)
    f.text(put(85)[0], put(55j)[1], "work", "ink", 16)
    f.text(320, 268, "volume (ml)", "ink", 15, "end")
    f.text(8, 18, "pressure (mmHg)", "ink", 15, "start")
    return f


@figure("ip-maze")
def _():
    f = Fig(340, 196, "Left, a room with the shape of an L and a dashed way along the inner side of its wall, run round to the left. Right, a block with the shape of an L and a dashed way round it, run round to the right.")
    room = [(12, 168), (100, 168), (100, 112), (158, 112), (158, 22), (12, 22)]
    way = [(28, 152), (84, 152), (84, 96), (142, 96), (142, 38), (28, 38)]
    block = [(210, 48), (308, 48), (308, 92), (258, 92), (258, 142), (210, 142)]
    walk = [(194, 32), (324, 32), (324, 108), (274, 108), (274, 158), (194, 158)]
    f.poly(room, "ink", None, 6, closed=True)
    f.poly(block, "ink", "ink", 6, closed=True)
    for path, colour in ((way, "path"), (walk, "warn")):
        _border(f, lambda z: (z.real, z.imag), [complex(*p) for p in path], colour, 2.4, None, 10)
        f.dot(*path[0], colour, 6)
    f.text(84, 190, "the room", "path", 16)
    f.text(258, 190, "a block", "warn", 16)
    return f


_KNOT = [
    -0.85 - 2.3j, -0.5 - 1.1j, -0.45 + 0.05j, -1.0 + 0.5j, -1.5 - 0.05j, -1.05 - 0.62j,
    0.0 - 0.72j, 1.05 - 0.62j, 1.5 - 0.05j, 1.0 + 0.5j, 0.42 - 0.1j,
    -0.1 - 1.25j, -1.2 - 1.05j, -1.9 + 0.05j, -1.0 + 0.95j, -0.2 + 0.45j,
    0.0 + 0.08j,
    0.2 + 0.45j, 1.0 + 0.95j, 1.9 + 0.05j, 1.45 - 1.0j, 0.85 - 2.3j,
]


@figure("ip-nails")
def _():
    f = Fig(340, 214, "Left, a picture whose string runs over two nails. Right, a string that goes to the left round the left nail, to the left round the right nail, to the right round the left nail and to the right round the right nail.")
    y = 74
    f.poly([(12, 176), (38, y - 8), (46, y - 11), (54, y - 10), (84, y - 10), (92, y - 11), (100, y - 8), (126, 176)], "path", None, 2.6)
    f.rect(8, 176, 122, 30, "ink", "ink", 2)
    for x in (47, 91):
        f.dot(x, y, "ink", 7)
    put = _at(236, y + 4, 49)
    soft = _smooth(_KNOT)
    n = 14
    for k0, k1, colour in ((0, 5, "path"), (5, 10, "active"), (10, 15, "path"), (15, 21, "active")):
        part = [put(z) for z in soft[k0 * n:k1 * n + 1]]
        _strand(f, part, colour, 2.8, 11, 0.55)
    for z, word in ((-1, "A"), (1, "B")):
        f.dot(*put(z), "ink", 7)
    f.rect(176, 190, 122, 16, "ink", "ink", 2)
    return f


@figure("ip-open")
def _():
    f = Fig(340, 262, "A circle with a gap on the right. Lines of equal winding number are arcs through the two ends of the gap: 0.8 and 0.7 inside, 0.5 as a straight line, 0.3 and 0.2 outside.")
    put = _at(130, 130, 108)
    ends = cmath.exp(0.25j * math.pi)
    half = math.sqrt(0.5)
    for w in (0.8, 0.7, 0.3, 0.2):
        sees = 2 * math.pi * (1 - w if w > 0.5 else w)
        middle, size = half / math.tan(sees), half / math.sin(sees)
        spread = math.pi - sees
        side = -1 if w > 0.5 else 1
        line = [half + side * (middle + size * cmath.exp(1j * spread * (2 * k / 60 - 1))) for k in range(61)]
        f.poly([put(z) for z in line], "path" if w > 0.5 else "compare", None, 1.8)
        x, y = put(half + side * (middle + size))
        f.text(x + (6 if w > 0.5 else 5), y + 5, f"{w}", "path" if w > 0.5 else "compare", 15, "start")
    f.line(*put(ends), *put(ends.conjugate()), "active", 3.2)
    x, y = put(half)
    f.text(x + 5, y + 5, "0.5", "active", 15, "start", True)
    f.poly([put(cmath.exp(1j * math.radians(45 + 270 * k / 90))) for k in range(91)], "ink", None, 5)
    for z in (ends, ends.conjugate()):
        f.dot(*put(z), "ink", 6)
    return f


@figure("ip-chain-end")
def _():
    f = Fig(340, 200, "A wrinkled chain in a box, and a straight line between its two ends. From a place outside the box two lines of sight run to the two ends.")
    chain = [(150, 150), (166, 104), (184, 138), (196, 86), (216, 132), (232, 76), (250, 120), (262, 58), (284, 104), (296, 44)]
    f.rect(140, 34, 166, 126, "muted", None, 1.6)
    f.poly(chain, "path", None, 2.8)
    f.line(*chain[0], *chain[-1], "active", 2.8)
    for end in (chain[0], chain[-1]):
        f.line(26, 88, *end, "muted", 1.4, dash=True)
        f.dot(*end, "ink", 5)
    f.dot(26, 88, "ink", 6)
    a0, a1 = -math.degrees(math.atan2(62, 124)), -math.degrees(math.atan2(-44, 270))
    f.arc(26, 88, 52, a0, a1, "warn", 2.6, None)
    f.text(24, 72, "p", "ink", 17)
    f.text(224, 186, "box", "muted", 15)
    f.text(330, 24, "chain and line", "ink", 15, "end")
    return f


# -- 18.4 Cauchy's theorem ----------------------------------------------------


_TREE = math.sqrt(math.pi / 8) * (1 + 1j)


def _spin(T, n=60):
    """The places on the way of the integral of exp(i t^2), n to a unit."""
    spots, z = [0j], 0j
    for k in range(round(T * n)):
        z += cmath.exp(1j * ((k + 0.5) / n) ** 2) / n
        spots.append(z)
    return spots


def _nail(f, x, y, words="", dx=0, dy=-14, anchor="middle"):
    """A place without a slope."""
    f.dot(x, y, "warn", 6)
    f.line(x - 3, y - 3, x + 3, y + 3, "ink", 1.6)
    f.line(x - 3, y + 3, x + 3, y - 3, "ink", 1.6)
    if words:
        f.text(x + dx, y + dy, words, "warn", 15, anchor)


def _valley(f, put, x1, y1, turned=1, names=True):
    """A valley of exp(i z^2): tinted where the size is below one half, with lines for 1/2, 1/10 and 1/100."""
    for size, word in ((0.5, "½"), (0.1, "0.1"), (0.01, "0.01")):
        c = -math.log(size) / 2
        x0 = c / y1
        way = [x0 * (x1 / x0) ** (k / 40) for k in range(41)]
        edge = [turned * complex(x, c / x) for x in way]
        if size == 0.5:
            f.poly([put(z) for z in edge + [turned * complex(x1, y1)]], "path", "path", 0, closed=True)
        f.poly([put(z) for z in edge], "muted", None, 1.6)
        if names:
            x, y = put(edge[0])
            f.text(x + 2, y - 7, word, "ink", 14)


@figure("ct-path")
def _():
    f = Fig(340, 334, "A path that begins at the lower left, runs straight to the right, bends upwards and then winds itself up in smaller and smaller rounds. In the middle stands a tree. The marks show 10, 20 and 30 metres.")
    put = _at(26, 300, 32)
    spots = [10 * z for z in _spin(7)]
    f.poly([put(z) for z in spots], "path", None, 3.2)
    for s, dx, dy, anchor in ((10, 3, 34, "middle"), (20, -8, -6, "end")):
        x, y = put(spots[6 * s])
        f.dot(x, y, "ink", 4.5)
        f.text(x + dx, y + dy, f"{s} m", "ink", 15, anchor)
    x, y = put(spots[180])
    f.dot(x, y, "ink", 4.5)
    f.line(x, y, 112, 118, "ink", 1.2)
    f.text(106, 123, "30 m", "ink", 15, "end")
    f.dot(*put(0), "done", 6)
    f.text(26, 326, "start", "done", 15, "middle")
    x, y = put(10 * _TREE)
    f.circle(x, y, 9, "done", "solid-done", 1)
    f.line(x + 6, y + 8, x + 28, y + 88, "done", 1.4)
    f.text(x + 30, y + 106, "tree", "done", 16, "middle", True)
    return f


@figure("ct-chains")
def _():
    f = Fig(340, 214, "Left, a chain of arrows of equal length that goes up in a curve and winds round a ring. Right, a chain of arrows in one direction, each shorter than the one before. Both end at the same height and the same distance.")
    s, h = 118, 0.3
    for x0, way, reach, colour in ((22, 1, 5.1, "path"), (194, cmath.exp(0.25j * math.pi), 2.4, "active")):
        put = _at(x0, 168, s)
        z = 0j
        for k in range(round(reach / h)):
            step = cmath.exp(1j * ((k + 0.5) * h * way) ** 2) * way * h
            if abs(step) > 0.012:
                _tip(f, *put(z), *put(z + step), colour, 2.4, 7 if abs(step) > 0.1 else 4)
            z += step
        f.dot(*put(0), "ink", 4.5)
        x, y = put(_TREE)
        f.circle(x, y, 7, "done", None, 2.4)
    f.text(90, 204, "along the axis", "path", 15)
    f.text(250, 204, "along the diagonal", "active", 15)
    return f


@figure("ct-band")
def _():
    f = Fig(340, 220, "Two places a and b on a board with two nails. One road goes above both nails. Two others go below them, and there is no nail between those two.")
    f.rect(8, 8, 324, 204, "muted", "muted", 1.4)
    a, b = (34, 118), (306, 118)
    above = _smooth([complex(*a), 100 + 52j, 176 + 34j, 250 + 54j, complex(*b)])
    low = _smooth([complex(*a), 110 + 136j, 190 + 132j, 256 + 140j, complex(*b)])
    deep = _smooth([complex(*a), 84 + 176j, 160 + 178j, 206 + 196j, 268 + 172j, complex(*b)])
    for way, colour, width in ((above, "compare", 3), (low, "path", 3), (deep, "path", 3)):
        f.poly([(z.real, z.imag) for z in way], colour, None, width)
    for x in (70, 120, 170, 220, 262):
        near = min(low, key=lambda z: abs(z.real - x))
        far = min(deep, key=lambda z: abs(z.real - x))
        if far.imag - near.imag > 24:
            _tip(f, x, near.imag + 6, x, far.imag - 6, "muted", 1.6, 6)
    _nail(f, 130, 88, "nail", 14, 5, "start")
    _nail(f, 226, 96, "nail", 14, 5, "start")
    for (x, y), word, dx in ((a, "a", -12), (b, "b", 12)):
        f.dot(x, y, "ink", 5)
        f.text(x + dx, y + 5, word, "ink", 17)
    return f


@figure("ct-strings")
def _():
    f = Fig(340, 330, "Above, a crooked loop round two nails. Below, the same loop pulled tight: two small rings round the nails, joined by a straight piece that is walked there and back.")
    ring = [170 + 84j, 238 + 42j, 306 + 66j, 300 + 116j, 236 + 118j, 176 + 142j, 100 + 136j, 40 + 116j, 34 + 62j, 86 + 30j]
    loop = _smooth(ring[-1:] + ring + ring[:2])[14:-15]
    f.poly([(z.real, z.imag) for z in loop], "path", None, 3, closed=True)
    for k in (30, 100):
        p, q = loop[k + 3], loop[k]
        _tip(f, p.real, p.imag, q.real, q.imag, "path", 3, 11)
    for y in (82, 254):
        _nail(f, 84, y)
        _nail(f, 262, y)
    _tip(f, 170, 164, 170, 196, "muted", 2.4, 10)
    for x in (84, 262):
        f.circle(x, 254, 30, "path", None, 3)
        side = -1 if x == 84 else 1
        _tip(f, x + side * 30, 254 + side * 4, x + side * 30, 254 - side * 6, "path", 3, 11)
    f.line(114, 250, 232, 250, "active", 2.2)
    f.line(114, 258, 232, 258, "active", 2.2)
    _tip(f, 150, 250, 142, 250, "active", 2.2, 9)
    _tip(f, 196, 258, 204, 258, "active", 2.2, 9)
    f.text(173, 238, "there and back", "active", 15)
    f.text(84, 312, "ring", "path", 15)
    f.text(262, 312, "ring", "path", 15)
    return f


@figure("ct-triangle")
def _():
    f = Fig(340, 284, "A triangle with the corners 0, R and R plus iR. Lines that bend round the corner join places of the same size, one half, one tenth and one hundredth. Arrows lead along the axis to R, straight up, and back along the diagonal.")
    put = _at(34, 238, 76)
    _valley(f, put, 3.55, 2.72)
    R = 2.6
    _border(f, put, [0, R, R + 1j * R], "active", 3, None, 11)
    _tip(f, 34, 238, 326, 238, "ink", 1.4, 8)
    _tip(f, 34, 238, 34, 8, "ink", 1.4, 8)
    f.dot(*put(0), "ink", 5)
    x, y = put(0)
    f.text(x - 14, y + 18, "0", "ink", 16)
    x, y = put(R)
    f.text(x, y + 22, "R", "ink", 16)
    f.text(*put(R / 2 - 0.36j), "real axis", "active", 15)
    x, y = put(R + 1.25j)
    f.text(x + 10, y, "way", "active", 15, "start")
    f.text(x + 10, y + 18, "up", "active", 15, "start")
    f.text(*put(1.02 + 1.75j), "diagonal", "active", 15)
    return f


@figure("ct-valleys")
def _():
    f = Fig(340, 326, "The plane with a tinted valley in the upper right and one in the lower left quarter, each with three lines of equal size. The other two quarters are hills. A road runs along the real axis to the right and another along the diagonal, down the middle of the valley.")
    put = _at(170, 163, 54)
    _valley(f, put, 2.75, 2.75, 1, False)
    _valley(f, put, 2.75, 2.75, -1, False)
    f.line(170, 8, 170, 318, "muted", 1.2)
    f.line(14, 163, 326, 163, "muted", 1.2)
    _tip(f, *put(0), *put(2.7), "path", 3.4, 12)
    _tip(f, *put(0), *put(2.55 * cmath.exp(0.25j * math.pi) * 1.3), "active", 3.4, 12)
    for z, word in ((1.05 + 2.35j, "valley"), (-1.5 - 1.6j, "valley"), (-1.5 + 1.5j, "hill"), (1.5 - 1.5j, "hill")):
        f.text(*put(z), word, "ink", 17, "middle", True)
    f.text(*put(1.75 - 0.36j), "Devon's road", "path", 15)
    f.text(*put(1.5 + 0.72j), "good road", "active", 15, "start")
    f.dot(*put(0), "ink", 5)
    return f


@figure("ct-worst")
def _():
    f = Fig(300, 290, "A square cut into four quarters. One of them is tinted and cut again, one of its quarters again, and so on, down to one marked place.")
    x, y, s = 14, 10, 270
    f.rect(x, y, s, s, "path", None, 2.6)
    for k, (i, j) in enumerate(((1, 0), (0, 1), (1, 1), (0, 0), (1, 0))):
        f.line(x + s / 2, y, x + s / 2, y + s, "path", 1.6)
        f.line(x, y + s / 2, x + s, y + s / 2, "path", 1.6)
        s /= 2
        x, y = x + i * s, y + j * s
        f.rect(x, y, s, s, "active", "active", 2.4)
    f.dot(x + s / 2, y + s / 2, "ink", 3.5)
    f.line(x, y + s, 110, 200, "ink", 1.2)
    f.text(104, 220, "z₀", "ink", 18)
    return f


@figure("ct-dish")
def _():
    f = Fig(340, 262, "Two dishes seen from the side. The left one is smooth, and below it a chain of arrows in a straight line. The right one is dented, and its chain of the same number of arrows is crooked and ends nearer to the start.")
    dents = [0.5, -0.9, 0.3, 1.0, -0.4, -1.1, 0.8, 0.2, -0.7, 0.4]
    for x0, on, colour in ((88, 0, "path"), (252, 1, "active")):
        edge = []
        for k in range(101):
            u = -1 + k / 50
            i = min(9, int(k / 10))
            part = (k % 10) / 10
            bump = on * dents[i] * 9 * math.sin(math.pi * part) if k < 100 else 0
            edge.append((x0 + 62 * u, 108 - 38 * u * u + bump))
        f.poly(edge, colour, None, 3.6)
        f.circle(x0, 34, 5, "ink", "solid-ink", 1)
        for u in (-0.75, -0.3, 0.3, 0.75):
            y = 108 - 38 * u * u
            _tip(f, x0 + 62 * u, y - 6, x0 + 7 * u, 40, "muted", 1.2, 6)
        z = complex(x0 - 62, 188)
        f.dot(z.real, z.imag, "ink", 4)
        for k in range(10):
            t = on * dents[k] * 0.95
            q = z + 12.4 * complex(math.cos(t), -math.sin(t))
            _tip(f, z.real, z.imag, q.real, q.imag, colour, 2.4, 6)
            z = q
        f.line(x0 - 62, 172, x0 - 62, 204, "muted", 1.2)
        f.line(x0 + 62, 172, x0 + 62, 204, "muted", 1.2)
    f.text(88, 240, "all together", "path", 15)
    f.text(252, 240, "a little shorter", "active", 15)
    return f


@figure("ct-hill")
def _():
    f = Fig(560, 200, "Two houses with antennas, and between them a hill whose top touches the straight line. Four ways lead from antenna to antenna: the straight one, and three that pass higher up.")
    a, b, top = (52, 128), (508, 128), 234
    f.poly([(20, 184)] + [(20 + k * 5.2, 184 - 56 * math.exp(-(((20 + k * 5.2) - top) / 46) ** 2)) for k in range(101)] + [(540, 184)], "muted", "muted", 2, closed=True)
    for y, colour, width in ((128, "ink", 2), (100, "path", 2.4), (68, "path", 2), (32, "path", 1.6)):
        f.line(*a, top, y, colour, width)
        f.line(top, y, *b, colour, width)
    for x, y in (a, b):
        f.rect(x - 16, 152, 32, 32, "ink", "ink", 2)
        f.line(x, 152, x, 128, "ink", 2.4)
        f.dot(x, y, "active", 6)
    f.line(top, 128, top, 20, "compare", 1.8, True)
    f.text(top - 10, 26, "y", "compare", 18, "end", True)
    f.text(140, 176, "2 km", "ink", 15)
    f.text(380, 176, "3 km", "ink", 15)
    return f


@figure("ct-lamp")
def _():
    f = Fig(340, 220, "Left, the real axis and a road above it, and between them a nail at i. Right, the upper road and a small ring round the nail.")
    for x0 in (88, 254):
        f.line(x0 - 74, 164, x0 + 74, 164, "muted", 1.2)
        _nail(f, x0, 110)
    _tip(f, 14, 164, 162, 164, "path", 3.2, 11)
    _tip(f, 14, 56, 162, 56, "active", 3.2, 11)
    f.text(102, 115, "i", "warn", 17, "start")
    f.text(88, 186, "old road", "path", 15)
    f.text(88, 42, "new road", "active", 15)
    _tip(f, 180, 56, 328, 56, "active", 3.2, 11)
    f.circle(254, 110, 26, "path", None, 3.2)
    _tip(f, 280, 114, 280, 104, "path", 3.2, 11)
    f.text(254, 42, "brings 0", "active", 15)
    f.text(254, 186, "brings π", "path", 15)
    f.text(88, 212, "wrong", "warn", 15)
    f.text(254, 212, "right", "done", 15)
    return f


@figure("ct-eye")
def _():
    f = Fig(292, 262, "The last turns of the path. At its end a circle fits into the bend. The tree is the centre of this circle, and it lies exactly to the left of the direction of walking.")
    s = 78
    put = _at(146 - s * 6.267, 118 + s * 6.267, s)
    spots = [10 * z for z in _spin(5, 200)]
    box = [z for z in spots if abs(z - 10 * _TREE) < 1.44]
    f.poly([put(z) for z in box], "path", None, 3.4)
    end = spots[-1]
    x, y = put(10 * _TREE)
    f.circle(x, y, s, "muted", None, 1.6)
    f.circle(x, y, 8, "done", "solid-done", 1)
    f.text(x, y - 18, "tree", "done", 16, "middle", True)
    f.line(*put(end), x, y, "compare", 2.2, True)
    way = cmath.exp(25j)
    _tip(f, *put(end), *put(end + 0.62 * way), "active", 3.4, 12)
    f.dot(*put(end), "ink", 5.5)
    p = put(end)
    f.text(p[0] - 24, p[1] - 14, "end", "ink", 15)
    f.text((p[0] + x) / 2 + 12, (p[1] + y) / 2 + 4, "1 m", "compare", 15, "start")
    return f


@figure("ct-board")
def _():
    f = Fig(340, 214, "A board hangs high above a stage. From a singer below, three ways lead up to it and back down, one straight up and two to places further out.")
    f.line(20, 184, 320, 184, "ink", 2)
    f.rect(90, 22, 160, 10, "active", "active", 2)
    for x in (102, 238):
        f.line(x, 22, x, 6, "muted", 1.4)
    for x, width in ((110, 1.6), (140, 2), (170, 2.6), (200, 2), (230, 1.6)):
        f.line(170, 170, x, 33, "path", width)
    f.dot(170, 170, "ink", 7)
    f.text(170, 206, "singer", "ink", 15)
    _tip(f, 292, 108, 292, 34, "muted", 1.4, 7)
    _tip(f, 292, 108, 292, 182, "muted", 1.4, 7)
    f.text(300, 112, "6 m", "ink", 15, "start")
    _tip(f, 170, 46, 230, 46, "compare", 1.6, 7)
    f.text(240, 52, "x", "compare", 17, "start", True)
    return f


@figure("ct-wells")
def _():
    f = Fig(340, 250, "A field with three wells A, B and C at the corners of a triangle. Three closed lines are drawn, each round two of the wells.")
    f.rect(8, 8, 324, 234, "muted", "muted", 1.4)
    A, B, C = 88 + 176j, 252 + 176j, 170 + 74j
    for p, q, colour in ((A, B, "path"), (B, C, "active"), (C, A, "compare")):
        way = (q - p) / abs(q - p)
        side = way * 1j
        r = 30
        ring = [p - side * r * cmath.exp(-1j * math.pi * k / 24) for k in range(25)] + [q + side * r * cmath.exp(-1j * math.pi * k / 24) for k in range(25)]
        f.poly([(z.real, z.imag) for z in ring], colour, None, 2.6, closed=True)
    for z, word in ((A, "A"), (B, "B"), (C, "C")):
        _nail(f, z.real, z.imag)
        f.text(z.real, z.imag - 13, word, "ink", 16, "middle", True)
    f.text(170, 228, "70", "path", 17, "middle", True)
    f.text(250, 100, "50", "active", 17, "middle", True)
    f.text(90, 100, "60", "compare", 17, "middle", True)
    return f


@figure("ct-cup")
def _():
    f = Fig(300, 290, "A round cup from above. Rays come in from the right and are thrown back by the left wall. The rays that are thrown back touch a curve that has a point in the middle of its bright line.")
    cx, cy, R = 150, 144, 132
    f.circle(cx, cy, R, "ink", None, 3)
    for k in range(-13, 14):
        t = math.pi + k * 0.108
        p = cmath.exp(1j * t)
        back = p * p
        half = p + back * (abs(p.real) / 2 + 0.26)
        start = complex(math.sqrt(1 - p.imag**2), p.imag)
        f.line(cx + R * start.real, cy - R * start.imag, cx + R * p.real, cy - R * p.imag, "muted", 0.7)
        f.line(cx + R * p.real, cy - R * p.imag, cx + R * half.real, cy - R * half.imag, "path", 1.1)
    f.poly([(cx - R * (3 * math.cos(u) - math.cos(3 * u)) / 4, cy - R * (3 * math.sin(u) - math.sin(3 * u)) / 4) for u in (k * 0.02 - 1.5 for k in range(151))], "active", None, 3.4)
    return f


@figure("ct-rule")
def _():
    f = Fig(340, 214, "A bell curve with equally spaced places marked on it. Around the height one runs a wave that has its highest point at each of these places.")
    ax = _Open(f, (14, 16, 312, 172), (-3, 3), (-1.25, 1.3))
    h = 0.75
    f.line(14, ax.Y(0), 326, ax.Y(0), "ink", 1.4)
    f.poly([(ax.X(-3 + k / 80), ax.Y(math.exp(-(-3 + k / 80) ** 2))) for k in range(481)], "path", "path", 3)
    f.poly([(ax.X(-3 + k / 80), ax.Y(math.cos(2 * math.pi * (-3 + k / 80) / h))) for k in range(481)], "active", None, 2)
    for k in range(-4, 5):
        x = k * h
        f.line(ax.X(x), ax.Y(0), ax.X(x), ax.Y(1), "muted", 1.2, True)
        f.dot(ax.X(x), ax.Y(math.exp(-x * x)), "path", 4.5)
        f.dot(ax.X(x), ax.Y(1), "active", 4.5)
    _tip(f, ax.X(h) + 16, 198, ax.X(h), 198, "ink", 1.4, 6)
    _tip(f, ax.X(2 * h) - 16, 198, ax.X(2 * h), 198, "ink", 1.4, 6)
    f.text(ax.X(1.5 * h), 204, "h", "ink", 17)
    return f


# -- 18.5 Cauchy's integral formula -------------------------------------------


_RIM = [26, 25, 22, 20, 18, 17, 17, 18, 18, 19, 22, 24]


def _share(turn, a):
    """The weight of the place at the angle turn (radians) on the rim for the place a inside."""
    return (1 - abs(a) ** 2) / abs(cmath.exp(1j * turn) - a) ** 2


def _ringed(f, put, middle, r, colour, width=2.6, head=10, dash=False):
    """A ring that is walked to the left, with one arrow head."""
    x, y = put(middle)
    size = abs(complex(*put(middle + r)) - complex(x, y))
    f.circle(x, y, size, colour, None, width, dash)
    if head:
        _tip(f, x + size, y + 5, x + size, y - 5, colour, width, head)


@figure("cf-wheel")
def _():
    f = Fig(340, 268, "A round wheel of cheese from above with twelve numbers round its rim, from 26 on the right beside the oven to 17 on the left beside the door. In the middle there is a question mark.")
    cx, cy, R = 166, 134, 88
    f.circle(cx, cy, R, "active", "active", 3)
    for k, value in enumerate(_RIM):
        z = cmath.exp(1j * math.pi * k / 6)
        f.dot(cx + R * z.real, cy - R * z.imag, "ink", 5)
        f.text(cx + (R + 20) * z.real, cy - (R + 20) * z.imag + 5, str(value), "ink", 15, "middle", k in (0, 6))
    f.text(cx, cy + 9, "?", "ink", 28, "middle", True)
    f.rect(298, 82, 34, 104, "warn", "warn", 2)
    f.text(315, 206, "oven", "warn", 15)
    f.line(20, 96, 20, 172, "path", 5)
    f.text(22, 194, "door", "path", 15)
    return f


@figure("cf-tight")
def _():
    f = Fig(340, 236, "A large ring round a middle place, a smaller ring and a tiny ring. Four arrows point inwards. In the middle there is a nail.")
    put = _at(170, 118, 104)
    _ringed(f, put, 0, 1, "path", 3.2, 12)
    _ringed(f, put, 0, 0.56, "path", 2.2, 9)
    _ringed(f, put, 0, 0.16, "active", 3.2, 8)
    for k in range(4):
        z = cmath.exp(1j * math.pi * (0.25 + k / 2))
        _tip(f, *put(0.93 * z), *put(0.64 * z), "muted", 2, 8)
        _tip(f, *put(0.49 * z), *put(0.24 * z), "muted", 2, 8)
    _nail(f, *put(0))
    f.text(286, 40, "rim", "path", 16)
    return f


@figure("cf-weights")
def _():
    f = Fig(340, 262, "A disc with a place marked half-way to the right. On the rim stand twelve bars that point outwards. The bar on the right is by far the longest, the ones on the left are short.")
    cx, cy, R, unit = 128, 131, 84, 38
    f.circle(cx, cy, R, "active", "active", 2.4)
    for k in range(12):
        turn = math.pi * k / 6
        z = cmath.exp(1j * turn)
        far = R + 3 + unit * _share(turn, 0.5)
        f.line(cx + (R + 3) * z.real, cy - (R + 3) * z.imag, cx + far * z.real, cy - far * z.imag, "path", 9)
    f.dot(cx, cy, "muted", 3.5)
    f.dot(cx + R / 2, cy, "ink", 6)
    f.text(cx + R / 2, cy - 14, "a", "ink", 18)
    f.text(cx + R + 3 * unit - 26, cy - 14, "3.00", "path", 15)
    f.text(cx - R + 12, cy + 5, "0.33", "path", 15, "start")
    f.text(272, 46, "1.95", "path", 15, "start")
    f.text(204, 18, "1.00", "path", 15, "start")
    return f


@figure("cf-drone")
def _():
    f = Fig(340, 250, "A drone hangs above a meadow. Two lines of sight lead from it to the two edges of a strip of ground above a buried wall. Between them there is a small angle. A line marks the height.")
    ground, x, up = 190, 170, 34
    f.rect(8, ground, 324, 52, "done", "done", 0)
    f.line(8, ground, 332, ground, "done", 3)
    f.rect(x - 31, ground + 14, 62, 26, "warn", "warn", 2)
    f.text(x + 42, ground + 33, "wall", "warn", 15, "start")
    f.line(x - 31, ground, x + 31, ground, "active", 6)
    for side in (-1, 1):
        f.line(x, up, x + side * 31, ground, "active", 2)
    half = math.degrees(math.atan(31 / (ground - up)))
    f.arc(x, up, 58, 270 - half, 270 + half, "active", 3)
    f.line(x - 26, up - 8, x + 26, up - 8, "ink", 3)
    for side in (-1, 1):
        f.line(x + side * 26 - 13, up - 14, x + side * 26 + 13, up - 14, "ink", 2.4)
        f.line(x + side * 26, up - 14, x + side * 26, up - 8, "ink", 2)
    f.dot(x, up, "ink", 6)
    _tip(f, 60, 110, 60, up + 2, "muted", 1.6, 8)
    _tip(f, 60, 110, 60, ground - 4, "muted", 1.6, 8)
    f.text(52, 116, "y", "ink", 18, "end")
    f.text(x + 26, 100, "22.6°", "active", 16, "start")
    return f


@figure("cf-magnet")
def _():
    f = Fig(340, 250, "A cut through a magnet. Outside there are blocks of coils in a circle. Inside there is a ring with four probes at 1, i, minus 1 and minus i, and in the middle a small spot for the beam.")
    cx, cy, s = 170, 125, 46
    for middle in (0, 180):
        for low, high in ((-62, -34), (-28, 28), (34, 62)):
            edge = [(cx + r * math.cos(math.radians(middle + t)), cy - r * math.sin(math.radians(middle + t))) for r, way in ((2.25 * s, 1), (2.62 * s, -1)) for t in range(low, high + 1, 2)[::way]]
            f.poly(edge, "warn", "warn", 1.8, closed=True)
    f.circle(cx, cy, s, "path", None, 2.6)
    f.circle(cx, cy, s / 4, "active", "active", 2)
    for z, word, dx, dy, anchor in ((1, "1", 12, 5, "start"), (1j, "i", 0, -12, "middle"), (-1, "−1", -12, 5, "end"), (-1j, "−i", 0, 24, "middle")):
        f.dot(cx + s * z.real, cy - s * z.imag, "path", 6.5)
        f.text(cx + s * z.real + dx, cy - s * z.imag + dy, word, "ink", 17, anchor)
    f.text(cx, cy - 17, "beam", "active", 13)
    f.text(306, 214, "coil", "warn", 15)
    return f


@figure("cf-peak")
def _():
    f = Fig(340, 226, "The weights along the rim. A narrow peak of the height 19 stands at 0 degrees, and everywhere else the curve is almost 0. Of the dots at every 30 degrees only one lies on the peak.")
    ax = _Open(f, (34, 20, 292, 166), (-180, 180), (0, 20))
    f.line(34, ax.Y(0), 326, ax.Y(0), "ink", 1.4)
    f.poly([(ax.X(t / 2), ax.Y(_share(math.radians(t / 2), 0.9))) for t in range(-360, 361)], "path", "path", 2.4)
    for k in range(-5, 7):
        f.dot(ax.X(30 * k), ax.Y(_share(math.radians(30 * k), 0.9)), "active", 5)
    for t in (-90, 0, 90):
        f.text(ax.X(t), 208, f"{t}°".replace("-", "−"), "ink", 15)
    f.text(ax.X(0) + 12, 28, "19", "active", 16, "start", True)
    f.text(ax.X(30), ax.Y(0.8) - 14, "0.76", "active", 15, "start")
    return f


@figure("cf-water")
def _():
    f = Fig(340, 214, "A curve of loudness against frequency. On the left it dips far below the line for no change. Further right it crosses the line and stays above it. The areas below and above are equal.")
    ax = _Open(f, (46, 14, 284, 166), (0, 1), (-21, 8))
    dip = [(k / 200, 20 * math.log10(abs(1 - 0.9 * cmath.exp(-1j * math.pi * k / 200)))) for k in range(201)]
    zero = next(x for x, v in dip if v > 0)
    f.poly([(ax.X(0), ax.Y(0))] + [(ax.X(x), ax.Y(v)) for x, v in dip if x <= zero], "done", "done", 0, closed=True)
    f.poly([(ax.X(zero), ax.Y(0))] + [(ax.X(x), ax.Y(v)) for x, v in dip if x >= zero] + [(ax.X(1), ax.Y(0))], "warn", "warn", 0, closed=True)
    f.line(46, ax.Y(0), 330, ax.Y(0), "ink", 1.4)
    f.poly([(ax.X(x), ax.Y(v)) for x, v in dip], "path", None, 3.2)
    f.text(40, ax.Y(0) + 5, "0", "ink", 15, "end")
    f.text(40, ax.Y(-20) + 5, "−20", "ink", 15, "end")
    f.text(ax.X(0.13), ax.Y(-13), "quieter", "done", 15, "start")
    f.text(ax.X(0.7), ax.Y(6.6), "louder", "warn", 15)
    f.text(188, 204, "frequency", "ink", 15)
    return f


@figure("cf-coal")
def _():
    f = Fig(292, 262, "Two rings of small holes round a common middle. The fire lies inside the inner ring, to the right of the middle.")
    cx, cy, s = 146, 131, 5.9
    for r, colour in ((10, "active"), (20, "path")):
        f.circle(cx, cy, r * s, colour, None, 1.4, True)
        for k in range(12):
            z = r * s * cmath.exp(1j * math.pi * k / 6)
            f.dot(cx + z.real, cy - z.imag, colour, 5)
    f.circle(cx + 4 * s, cy, 9, "warn", "warn", 2.4)
    f.dot(cx, cy, "ink", 3.5)
    f.text(cx + 4 * s, cy - 18, "fire", "warn", 15)
    f.text(cx, cy + 46, "31°", "active", 16, "middle", True)
    f.text(cx, cy + 102, "24°", "path", 16, "middle", True)
    return f


@figure("cf-memory")
def _():
    f = Fig(340, 214, "Left, a ring with eight places and a nail outside it, twice as far from the middle. Right, eight bars that halve from one to the next.")
    put = _at(70, 100, 52)
    f.circle(*put(0), 52, "path", None, 2.4)
    for k in range(8):
        f.dot(*put(cmath.exp(1j * math.pi * k / 4)), "active", 5.5)
    f.dot(*put(0), "ink", 3)
    _nail(f, *put(2))
    x, y = put(2)
    f.text(x + 2, y + 26, "1/a", "warn", 16)
    base = 160
    f.line(212, base, 332, base, "ink", 1.4)
    for k in range(8):
        high = 128 * 0.5**k
        f.rect(214 + 15 * k, base - high, 10, high, "path", "solid-path", 0)
    f.text(272, 184, "steps ago", "ink", 15)
    f.text(70, 184, "the ring", "ink", 15)
    _tip(f, 214, 200, 330, 200, "muted", 1.4, 7)
    return f


# -- 18.6 Taylor and Laurent series --------------------------------------------


_KEPLER = 0.6627434193


def _lead(e, terms):
    """The values of the list for y = e cos y after 1, 2, 3 ... terms."""
    n = 2 * terms
    y, c, s = [0.0] * n, [1.0] + [0.0] * (n - 1), [0.0] * n
    for m in range(1, n):
        y[m] = c[m - 1]
        c[m] = -sum(s[m - 1 - k] * (k + 1) * y[k + 1] for k in range(m)) / m
        s[m] = sum(c[m - 1 - k] * (k + 1) * y[k + 1] for k in range(m)) / m
    out, total = [], 0.0
    for m in range(1, n, 2):
        total += y[m] * e**m
        out.append(total)
    return out


def _settled(e):
    y = 0.5
    for _ in range(400):
        y = e * math.cos(y)
    return y


@figure("ls-orbits")
def _():
    f = Fig(342, 158, "Three ellipses of the same length, each flatter than the one before. In each the Sun sits to the right of the middle, and a planet has passed the top.")
    for k, e in enumerate((0.2, 0.5, 0.7)):
        cx, cy, a = 58 + 113 * k, 66, 50
        b = a * math.sqrt(1 - e * e)
        f.poly([(cx + a * math.cos(t * math.pi / 40), cy + b * math.sin(t * math.pi / 40)) for t in range(80)], "path", None, 2.2, closed=True)
        f.line(cx, cy - 4, cx, cy + 4, "muted", 1.4)
        f.line(cx - 4, cy, cx + 4, cy, "muted", 1.4)
        f.dot(cx + a * e, cy, "active", 7)
        E = math.pi / 2 + _settled(e)
        f.dot(cx + a * math.cos(E), cy - b * math.sin(E), "ink", 4.5)
        f.text(cx, 146, f"e = {e}", "ink", 15)
    return f


@figure("ls-runaway")
def _():
    f = Fig(340, 254, "Two rows of dots over the number of terms, from 1 to 40. The lower row, for 0.5, settles at 0.45 after a few steps. The upper row, for 0.7, swings about 0.584, less at first and then more and more.")
    def put(n, y):
        return 40 + 7.2 * n, 214 - (y - 0.4) * 590
    f.line(*put(0, 0.4), *put(41, 0.4), "muted", 1.4)
    f.line(*put(0, 0.4), *put(0, 0.74), "muted", 1.4)
    for v in (0.4, 0.5, 0.6, 0.7):
        f.line(put(0, v)[0] - 4, put(0, v)[1], put(0, v)[0], put(0, v)[1], "muted", 1.4)
        f.text(put(0, v)[0] - 8, put(0, v)[1] + 5, f"{v}", "muted", 13, "end")
    for n in (10, 20, 30, 40):
        f.text(put(n, 0)[0], 231, str(n), "muted", 13)
    f.text(put(20, 0)[0], 249, "terms", "muted", 13)
    f.line(*put(0, 0.584), *put(41, 0.584), "active", 1.6, dash=True)
    for e, colour in ((0.5, "done"), (0.7, "path")):
        row = [put(n + 1, v) for n, v in enumerate(_lead(e, 40))]
        f.poly(row, colour, None, 1.2)
        for x, y in row:
            f.dot(x, y, colour, 2.8)
    f.text(put(33, 0.7)[0], put(0, 0.665)[1], "e = 0.7", "path", 15)
    f.text(put(33, 0.7)[0], put(0, 0.475)[1], "e = 0.5", "done", 15)
    return f


@figure("ls-nails")
def _():
    f = Fig(340, 270, "A plane with a disc round 0. Two nails sit on its rim, straight above and below. On the line to the right there are dots for Mars, Mercury, Eris and a comet inside the disc, and for two comets outside.")
    x, y, s = 118, 134, 158
    put = _at(x, y, s)
    f.circle(x, y, _KEPLER * s, "done", "done", 2.2)
    f.line(8, y, 332, y, "muted", 1.4)
    f.line(x, 8, x, 262, "muted", 1.4)
    f.text(x - 9, y + 18, "0", "muted", 14)
    f.line(put(1)[0], y - 5, put(1)[0], y + 5, "muted", 1.4)
    f.text(put(1)[0], y + 24, "1", "muted", 14)
    for e in (0.093, 0.206, 0.44, 0.65):
        f.dot(put(e)[0], y, "path", 4.6)
    for e, word, dy in ((0.7, "0.7", -13), (0.967, "Halley", -13)):
        f.dot(put(e)[0], y, "compare", 5.5)
        f.text(put(e)[0] + 6, y + dy, word, "compare", 14)
    _nail(f, *put(1j * _KEPLER), "0.6627i", 12, -6, "start")
    _nail(f, *put(-1j * _KEPLER), "−0.6627i", 12, 18, "start")
    return f


@figure("ls-rings")
def _():
    f = Fig(340, 250, "A nail in the middle, a small ring round it, a large ring farther out, and a place a between them. Outside the large ring there is a second nail.")
    x, y = 146, 125
    f.circle(x, y, 108, "active", "active", 0)
    f.circle(x, y, 38, "active", None, 0)
    f.out[-1] = f.out[-1].replace("f-none", "f-surface")
    f.circle(x, y, 108, "path", None, 2.6)
    f.circle(x, y, 38, "path", None, 2.6)
    _tip(f, x + 108, y + 5, x + 108, y - 5, "path", 2.6, 10)
    _tip(f, x - 38, y - 5, x - 38, y + 5, "path", 2.6, 9)
    _nail(f, x, y)
    ax, ay = x + 44, y - 58
    f.dot(ax, ay, "ink", 5)
    f.text(ax + 13, ay + 5, "a", "ink", 17)
    f.text(x, y + 60, "small", "path", 14)
    f.text(x - 84, y - 92, "large", "path", 14, "end")
    _nail(f, 306, 62, "next nail", 0, -14)
    return f


@figure("ls-kinds")
def _():
    f = Fig(342, 198, "Three small graphs of a size over the distance from the nail. In the first all three lines end at 1. In the second all three shoot up. In the third one shoots up, one falls to 0 and one stays at 1.")
    cases = (
        ("sin z / z", lambda t: math.sin(t) / t, lambda t: math.sin(t) / t, lambda t: math.sinh(t) / t),
        ("eᶻ / z²", lambda t: math.exp(t) / t**2, lambda t: math.exp(-t) / t**2, lambda t: 1 / t**2),
        ("e to 1/z", lambda t: math.exp(1 / t), lambda t: math.exp(-1 / t), lambda t: 1.0),
    )
    for k, (word, right, left, above) in enumerate(cases):
        x, y, w, h = 14 + 114 * k, 138, 92, 114
        f.line(x, y, x + w, y, "muted", 1.4)
        f.line(x, y, x, y - h, "muted", 1.4)
        for fn, colour, width in ((above, "active", 3.4), (left, "done", 2.2), (right, "path", 2.2)):
            pts = [(x + w * t / 1.6, y - h * min(fn(t), 50) / 6) for t in [0.03 + 1.57 * j / 90 for j in range(91)]]
            _framed(f, pts, (x, y - h, x + w, y + 1), colour, width)
        f.text(x + w / 2, 156, word, "ink", 14)
    for k, (word, colour) in enumerate((("right", "path"), ("left", "done"), ("above", "active"))):
        x = 50 + 86 * k
        f.line(x, 183, x + 22, 183, colour, 3)
        f.text(x + 28, 188, word, colour, 14, "start")
    return f


@figure("ls-discs")
def _():
    f = Fig(340, 236, "A chain of overlapping discs that goes round a nail. The rim of each disc touches the nail. The first disc has its middle at 0, the last one lies on the other side of the nail.")
    put = _at(118, 146, 86)
    middles = [0, 0.42 + 0.5j, 0.98 + 0.7j, 1.52 + 0.46j, 1.72 - 0.12j]
    for k, m in enumerate(middles):
        r = abs(m - 1)
        f.circle(*put(m), r * 86, "path" if k == 0 else "done", None, 2.6 if k == 0 else 1.8)
    f.poly([put(m) for m in middles], "ink", None, 1.6, dash=True)
    for k, m in enumerate(middles):
        f.dot(*put(m), "path" if k == 0 else "done", 4.6)
    f.text(put(0)[0] - 15, put(0)[1] + 6, "0", "path", 15)
    _nail(f, *put(1), "", 0, 0)
    f.text(put(1)[0] - 14, put(1)[1] + 6, "nail", "warn", 15, "end")
    return f


@figure("ls-podium")
def _():
    f = Fig(342, 252, "Thirteen columns with the letters A, B and C. Six columns have three single boxes, three have two letters in the top box, three have two letters in the lower box, and one has all three letters in one box.")
    singles = [["A", "B", "C"], ["A", "C", "B"], ["B", "A", "C"], ["B", "C", "A"], ["C", "A", "B"], ["C", "B", "A"]]
    rest = [["AB", "C"], ["AC", "B"], ["BC", "A"], ["A", "BC"], ["B", "AC"], ["C", "AB"], ["ABC"]]
    for row, columns in enumerate((singles, rest)):
        gap = 48
        x0 = 171 - gap * (len(columns) - 1) / 2
        for k, column in enumerate(columns):
            for j, box in enumerate(column):
                x, y = x0 + gap * k, 14 + 124 * row + 34 * j
                tone = ("path", "active", "done")[len(box) - 1]
                f.rect(x - 20, y, 40, 28, tone, tone, 1.8)
                f.text(x, y + 20, box, "ink", 15, "middle", True)
    return f


@figure("ls-houses")
def _():
    f = Fig(290, 178, "Seven houses in a row. The one in the middle has 13.3, its neighbours 6.7, then 3.3 and 1.7.")
    for k in range(-3, 4):
        x, y, w, h = 145 + 40 * k, 148, 40, 62
        value = 40 / 3 / 2 ** abs(k)
        f.rect(x - w / 2, y - h * value / 13.4, w, h * value / 13.4, "active", "solid-active", 0)
        f.rect(x - w / 2, y - h, w, h, "ink", None, 1.8)
        f.poly([(x - w / 2, y - h), (x, y - h - 26), (x + w / 2, y - h)], "ink", None, 1.8)
        f.text(x, 42 if k else 34, f"{value:.1f}", "warn" if k == 0 else "ink", 15 if k else 16, "middle", k == 0)
        f.text(x, 168, str(k).replace("-", "−"), "muted", 14)
    return f


@figure("ls-cut")
def _():
    f = Fig(342, 232, "Left a disc with circles and rays, and a nail at the top and at the bottom of its rim. Right the plane of e with the pictures of these lines. From the two nails cuts run straight up and down. A dot for the comet lies inside in both.")
    lx, ly, R = 78, 104, 66
    rx, ry, s = 252, 104, 52
    left, right = _at(lx, ly, R), _at(rx, ry, s)
    box = (170, 8, 338, 200)
    def go(z):
        return 2 * _KEPLER * z / (1 - z * z)
    for r in (0.25, 0.5, 0.75):
        ring = [r * cmath.exp(2j * math.pi * k / 120) for k in range(121)]
        f.poly([left(z) for z in ring], "done", None, 1.5)
        _framed(f, [right(go(z)) for z in ring], box, "done", 1.5)
    for k in range(12):
        ray = [j / 60 * cmath.exp(1j * math.pi * k / 6) for j in range(1, 59)]
        f.poly([left(z) for z in ray], "path", None, 1.1)
        _framed(f, [right(go(z)) for z in ray], box, "path", 1.1)
    f.circle(lx, ly, R, "ink", None, 2.6)
    for sign in (1, -1):
        _nail(f, *left(1j * sign))
        x, y = right(1j * sign * _KEPLER)
        f.line(x, y, x, 8 if sign > 0 else 200, "warn", 4)
        _nail(f, x, y)
    t = (math.hypot(_KEPLER, 0.7) - _KEPLER) / 0.7
    f.dot(*left(t), "compare", 6)
    f.dot(*right(0.7), "compare", 6)
    f.text(lx, 224, "s", "ink", 17)
    f.text(rx, 224, "e", "ink", 17)
    return f


@figure("ls-mirror")
def _():
    f = Fig(330, 214, "A plate hangs on a spring from a beam. A dashed line above it shows its place without voltage. Below there is a metal pad that pulls.")
    f.rect(70, 10, 190, 12, "muted", "solid-muted", 0)
    zig = [(165, 22)] + [(165 + (12 if k % 2 else -12), 30 + 9 * k) for k in range(7)] + [(165, 94), (165, 102)]
    f.poly(zig, "ink", None, 2)
    f.line(80, 76, 250, 76, "muted", 2, dash=True)
    f.rect(80, 102, 170, 9, "path", "solid-path", 0)
    f.rect(80, 176, 170, 14, "warn", "solid-warn", 0)
    f.text(165, 207, "pad", "warn", 15)
    for x in (110, 220):
        _tip(f, x, 118, x, 146, "warn", 2, 8)
    _tip(f, 272, 76, 272, 106, "path", 2, 8)
    f.text(288, 97, "x", "path", 17)
    _tip(f, 48, 126, 48, 78, "ink", 1.6, 7)
    _tip(f, 48, 126, 48, 174, "ink", 1.6, 7)
    f.text(38, 131, "1", "ink", 16, "end")
    f.text(246, 95, "mirror", "path", 15, "end")
    return f


@figure("ls-ratio")
def _():
    f = Fig(290, 226, "Seven dots for the ratios over 1/n, in pairs. A straight line through them falls to the left and meets the edge at 4.59.")
    chi = [1, 6, 30, 150, 726, 3510, 16710, 79494, 375174, 1769686]
    def put(u, r):
        return 46 + 660 * u, 188 - (r - 4.5) * 300
    f.line(*put(0, 4.5), *put(0.35, 4.5), "muted", 1.4)
    f.line(*put(0, 4.5), *put(0, 5.07), "muted", 1.4)
    for v in (4.6, 4.8, 5.0):
        f.line(put(0, v)[0] - 4, put(0, v)[1], put(0, v)[0], put(0, v)[1], "muted", 1.4)
        f.text(put(0, v)[0] - 8, put(0, v)[1] + 5, f"{v}", "muted", 13, "end")
    f.line(*put(0, 4.586), *put(0.345, 4.586 * (1 + 0.257 * 0.345)), "active", 2.2)
    for n in range(3, 10):
        f.dot(*put(1 / n, chi[n] / chi[n - 1]), "path", 5)
        if n in (3, 4, 5, 6, 9):
            f.text(put(1 / n, 0)[0], 206, f"1/{n}", "muted", 13)
    f.hollow(*put(0, 4.586), "warn", 6)
    f.text(put(0, 0)[0] + 14, put(0, 4.586)[1] + 17, "1/R", "warn", 15, "start")
    return f


@figure("ls-fold")
def _():
    f = Fig(342, 150, "Eleven letters in a row. Bows join the first with the last, the second with the sixth, the third with the fifth, and the seventh with the tenth. No two bows cross.")
    letters = "GACAGUGUACC"
    def place(k):
        return 21 + 30 * (k - 1)
    for a, b, colour in ((1, 11, "path"), (2, 6, "done"), (3, 5, "done"), (7, 10, "active")):
        x0, x1 = place(a), place(b)
        r, high = (x1 - x0) / 2, 0.66 * (x1 - x0) / 2 + 8
        f.poly([((x0 + x1) / 2 + r * math.cos(math.pi * j / 40), 116 - high * math.sin(math.pi * j / 40)) for j in range(41)], colour, None, 2.4)
    for k, letter in enumerate(letters, 1):
        f.text(place(k), 136, letter, "ink", 17, "middle", True)
    return f


@figure("ls-notch")
def _():
    f = Fig(330, 262, "A large ring round 0 that is a little larger than the ring through 1. At the nail at 1 the road comes in along two slanted straight lines and passes the nail on its left side on a small bow.")
    x, y, s = 134, 131, 84
    put = _at(x, y, s)
    f.circle(x, y, s, "muted", None, 1.4, True)
    R, small, tilt = 1.44, 0.15, math.radians(42)
    far = 0.0
    while abs(1 + far * cmath.exp(1j * tilt)) < R:
        far += 0.001
    end = 1 + far * cmath.exp(1j * tilt)
    a0 = math.degrees(cmath.phase(end))
    ring = [R * cmath.exp(1j * math.radians(a0 + (360 - 2 * a0) * k / 120)) for k in range(121)]
    bow = [1 + small * cmath.exp(1j * (-tilt - (2 * math.pi - 2 * tilt) * k / 40)) for k in range(41)]
    road = ring + bow
    f.poly([put(z) for z in road], "path", None, 2.8, closed=True)
    _tip(f, put(R * 1j)[0] + 5, put(R * 1j)[1], put(R * 1j)[0] - 5, put(R * 1j)[1], "path", 2.8, 11)
    f.dot(x, y, "ink", 4)
    f.text(x - 11, y + 6, "0", "ink", 16)
    _nail(f, *put(1))
    f.text(put(1)[0] + 20, y + 6, "1", "warn", 16)
    f.text(x, y + 56, "ring through 1", "muted", 14)
    return f


# -- 18.7 Residues --------------------------------------------------------------


def _bridge(z):
    """Zero where a tight deck on one soft pole can swing by itself (hertz)."""
    pi = math.pi
    return cmath.sin(121 * pi * z / 120) + 192 / (pi * z) * cmath.sin(pi * z / 2) * cmath.sin(61 * pi * z / 120)


def _tag(f, x, y, words, dx=16, dy=-22, colour="ink"):
    """A price tag that hangs on a nail."""
    w = 12 + 9 * len(words)
    f.line(x, y, x + dx, y + dy + 10, "muted", 1.2)
    f.rect(x + dx, y + dy, w, 22, "muted", "active", 1.2)
    f.text(x + dx + w / 2, y + dy + 16, words, colour, 14)


def _nought(f, x, y, r=6):
    """A zero: an open ring."""
    f.hollow(x, y, "done", r)


@figure("rs-bridge")
def _():
    f = Fig(342, 196, "A gorge between two cliffs. A tight deck runs from cliff to cliff, and a pole stands on the floor of the gorge near the middle and carries it. The left part is 24.0 metres long, the right part 24.4.")
    f.poly([(0, 60), (40, 60), (62, 170), (280, 170), (302, 60), (342, 60), (342, 196), (0, 196)], "muted", "muted", 1.6, closed=True)
    f.line(40, 58, 302, 58, "path", 4)
    f.rect(165, 60, 9, 108, "ink", "ink", 1.4)
    f.poly([(150 + 4 * k, 176 + (4 if k % 2 else -2)) for k in range(11)], "ink", None, 1.8)
    for x0, x1, word in ((40, 169, "24.0 m"), (169, 302, "24.4 m")):
        f.line(x0 + 3, 30, x1 - 3, 30, "muted", 1.3)
        _tip(f, x0 + 20, 30, x0 + 3, 30, "muted", 1.3, 7)
        _tip(f, x1 - 20, 30, x1 - 3, 30, "muted", 1.3, 7)
        f.text((x0 + x1) / 2, 22, word, "ink", 15)
    for x in (78, 122, 212, 258):
        f.dot(x, 42, "compare", 3.6)
        f.line(x, 45, x, 55, "compare", 2.4)
    f.text(182, 122, "pole", "ink", 15, "start")
    return f


def _heights(f, put, xs, ys, digits=1):
    f.line(*put(xs[0], 0), *put(xs[1], 0), "muted", 1.4)
    for y in ys:
        f.line(put(xs[0], y)[0] - 4, put(xs[0], y)[1], put(xs[0], y)[0], put(xs[0], y)[1], "muted", 1.4)
        f.text(put(xs[0], y)[0] - 8, put(xs[0], y)[1] + 5, f"{y:.{digits}f}".replace("-", "−"), "muted", 13, "end")


@figure("rs-scan")
def _():
    f = Fig(340, 214, "Nine dots over the frequencies 1.6 to 2.4. They fall from 11.5 to nearly 0 at 1.9 and 2.0 and rise again to 10.5. All lie above the line.")
    def put(x, y):
        return 40 + (x - 1.55) * 332, 172 - y * 12.4
    _heights(f, put, (1.55, 2.45), (0, 5, 10), 0)
    f.line(*put(1.55, 0), *put(1.55, 12.4), "muted", 1.4)
    for k in range(9):
        x = 1.6 + k / 10
        y = _bridge(x).real
        f.line(*put(x, 0), *put(x, y), "muted", 1.2, dash=True)
        f.dot(*put(x, y), "path", 4.6)
        if k % 2 == 0:
            f.text(put(x, 0)[0], 190, f"{x:.1f}", "muted", 13)
    f.text(put(1.9, 0)[0] - 2, put(0, 0.28)[1] - 13, "0.28", "path", 14)
    f.text(put(2.0, 0)[0] + 4, put(0, 0.05)[1] - 13, "0.05", "path", 14)
    f.text(put(2.0, 0)[0], 208, "frequency in hertz", "muted", 13)
    return f


@figure("rs-tags")
def _():
    f = Fig(340, 236, "Four nails on a board with the tags 2, −1, 3i and 5. A loop against the clock goes round the first three. The nail with the 5 lies outside.")
    way = [complex(x, y) for x, y in ((68, 58), (150, 34), (232, 58), (250, 130), (214, 196), (130, 208), (56, 176), (36, 114))]
    loop = [(z.real, z.imag) for z in _smooth(way[-2:] + way + way[:2])[28:28 + 14 * 8 + 1]]
    f.poly(loop, "path", "active", 0, closed=True)
    f.poly(loop, "path", None, 3, closed=True)
    _tip(f, 154, 34, 140, 36, "path", 3, 11)
    for x, y, words, dx, dy in ((92, 104, "2", 14, -26), (178, 86, "−1", 14, -26), (134, 164, "3i", 14, -26), (284, 120, "5", 12, -28)):
        _tag(f, x, y, words, dx, dy)
        _nail(f, x, y)
    f.text(284, 146, "outside", "muted", 14)
    return f


@figure("rs-ring")
def _():
    f = Fig(340, 262, "A ring with twelve places. It crosses the real line at 1.6 and at 2.4. Near its middle two crosses sit close together on the real line.")
    put = _at(170, 124, 260)
    f.circle(170, 124, 104, "path", None, 2.6)
    f.line(16, 124, 324, 124, "muted", 1.4)
    for k in range(12):
        z = 0.4 * cmath.exp(1j * math.pi * k / 6)
        f.dot(*put(z), "path", 5)
    _tip(f, *put(0.4 * cmath.exp(0.22j)), *put(0.4 * cmath.exp(0.28j)), "path", 2.6, 11)
    for v in (1.937869, 1.989237):
        x, y = put(v - 2)
        f.line(x - 5, y - 5, x + 5, y + 5, "warn", 2.4)
        f.line(x - 5, y + 5, x + 5, y - 5, "warn", 2.4)
    for v, dx, anchor in ((1.6, -10, "end"), (2.4, 10, "start")):
        f.text(put(v - 2)[0] + dx, 142, f"{v}", "ink", 15, anchor)
    f.text(170, 142, "2", "muted", 14)
    f.text(170, 250, "frequencies", "muted", 14)
    f.text(put(0.4j)[0], put(0.4j)[1] + 22, "2 + 0.4i", "ink", 14)
    return f


@figure("rs-twice")
def _():
    f = Fig(340, 306, "The direction of the values along the ring, drawn as a line round 0 whose distance grows slowly. It goes round twice. Twelve places are marked, seven of them on the first round.")
    put = _at(170, 152, 100)
    f.line(14, 152, 326, 152, "muted", 1.4)
    f.line(170, 6, 170, 298, "muted", 1.4)
    n = 480
    run = [_bridge(2 + 0.4 * cmath.exp(2j * math.pi * k / n)) for k in range(n + 1)]
    run = [w / abs(w) * (0.72 + 0.68 * k / n) for k, w in enumerate(run)]
    f.poly([put(w) for w in run[:n // 2 + 1]], "path", None, 2.8)
    f.poly([put(w) for w in run[n // 2:]], "active", None, 2.8)
    for k in range(12):
        f.dot(*put(run[k * n // 12]), "path" if k < 7 else "active", 5.2)
    for k, colour in ((n // 8, "path"), (5 * n // 8, "active")):
        _tip(f, *put(run[k - 3]), *put(run[k]), colour, 2.8, 11)
    f.dot(170, 152, "warn", 6)
    f.text(160, 172, "0", "warn", 16, "end")
    f.text(put(run[0])[0] - 8, 143, "start", "path", 14, "end")
    f.text(8, 20, "upper half", "path", 14, "start")
    f.text(8, 38, "lower half", "active", 14, "start")
    return f


@figure("rs-dip")
def _():
    f = Fig(340, 200, "The curve between 1.9 and 2.0. It comes down from 0.28, crosses the line at 1.938, dips to −0.05 and crosses again at 1.989.")
    def put(x, y):
        return 48 + (x - 1.895) * 2500, 140 - y * 400
    _heights(f, put, (1.895, 2.008), (0, 0.1, 0.2, 0.3), 1)
    f.line(*put(1.895, -0.06), *put(1.895, 0.32), "muted", 1.4)
    f.poly([put(1.9 + k / 1000, _bridge(1.9 + k / 1000).real) for k in range(101)], "path", None, 2.8)
    for x in (1.9, 2.0):
        f.dot(*put(x, _bridge(x).real), "path", 5)
        f.text(put(x, 0)[0], 186, f"{x:.1f}", "muted", 13)
    for x in (1.937869, 1.989237):
        _nought(f, *put(x, 0))
    f.text(put(1.937869, 0)[0] - 6, 160, "1.938", "done", 14, "end")
    f.text(put(1.989237, 0)[0] + 7, 160, "1.989", "done", 14, "start")
    return f


@figure("rs-step")
def _():
    f = Fig(340, 232, "The swing in centimetres over 12 seconds. One line rises straight to 1.1. The other bends and reaches 0.72. A broken line at 1.16 shows where the second one would end.")
    def put(t, y):
        return 44 + 23.4 * t, 184 - 136 * y
    f.line(*put(0, 0), *put(12.3, 0), "muted", 1.4)
    f.line(*put(0, 0), *put(0, 1.25), "muted", 1.4)
    for v in (0, 0.5, 1):
        f.line(put(0, v)[0] - 4, put(0, v)[1], put(0, v)[0], put(0, v)[1], "muted", 1.4)
        f.text(put(0, v)[0] - 8, put(0, v)[1] + 5, f"{v:.1f}", "muted", 13, "end")
    for t in (0, 4, 8, 12):
        f.text(put(t, 0)[0], 202, str(t), "muted", 13)
    f.text(put(6, 0)[0], 222, "seconds", "muted", 13)
    q, w, d = 2.3333, 4 * math.pi, 0.08
    f.line(*put(0, q / (2 * d * w)), *put(12.2, q / (2 * d * w)), "muted", 1.4, dash=True)
    f.poly([put(t / 10, q * t / 10 / (2 * w)) for t in range(121)], "warn", None, 3)
    f.poly([put(t / 10, q / (2 * d * w) * (1 - math.exp(-d * t / 10))) for t in range(121)], "done", None, 3)
    f.text(put(6.6, 0)[0], put(0, 0.86)[1], "no friction", "warn", 15, "end")
    f.text(put(8.2, 0)[0], put(0, 0.38)[1], "with friction", "done", 15, "start")
    return f


@figure("rs-half")
def _():
    f = Fig(292, 292, "A half disc to the right of the vertical line. A loop runs along its edge. One zero lies inside above and one below, each a little to the right of the line. Arrows show that they have come from the left.")
    put = _at(92, 146, 48)
    f.line(12, 146, 284, 146, "muted", 1.4)
    f.line(92, 6, 92, 286, "muted", 1.4)
    R = 2.7
    arc = [put(R * cmath.exp(1j * math.pi * (k / 60 - 0.5))) for k in range(61)]
    f.poly(arc, "path", None, 3, closed=True)
    _tip(f, *arc[42], *arc[44], "path", 3, 11)
    _tip(f, 92, 100, 92, 116, "path", 3, 11)
    for side in (1, -1):
        way = []
        z = complex(-0.318, 1.337 * side)
        for k in range(29):
            c = 1 + 0.7 * k / 28
            for _ in range(20):
                z -= (z + c * cmath.exp(-z)) / (1 - c * cmath.exp(-z))
            way.append(put(z))
        f.poly(way, "done", None, 2)
        f.dot(*way[0], "muted", 4.5)
        _nought(f, *way[-1], 6)
    f.text(put(-0.318 + 1.337j)[0] - 10, put(1.337j)[1] + 6, "c = 1", "muted", 14, "end")
    f.text(put(0.2 + 1.75j)[0] + 6, put(1.75j)[1] - 2, "c = 1.7", "done", 14, "start")
    f.text(put(2.7)[0] - 8, 164, "2.7", "muted", 14, "end")
    return f


@figure("rs-cot")
def _():
    f = Fig(340, 156, "The real line between 1.92 and 2.01. From left to right: a zero at 1.938, a pole at 1.967, a zero at 1.989, a pole at 2.")
    def x(v):
        return 24 + (v - 1.92) * 3300
    f.line(8, 78, 334, 78, "muted", 1.4)
    for v in (1.937869, 1.989237):
        _nought(f, x(v), 78, 8)
        f.text(x(v), 56, "+1", "done", 17)
        f.text(x(v), 112, f"{v:.3f}", "done", 14)
    for v, word in ((120 / 61, "1.967"), (2.0, "2")):
        f.line(x(v) - 7, 71, x(v) + 7, 85, "warn", 3)
        f.line(x(v) - 7, 85, x(v) + 7, 71, "warn", 3)
        f.text(x(v), 56, "−1", "warn", 17)
        f.text(x(v), 112, word, "warn", 14)
    f.text(170, 24, "together 0", "ink", 15)
    f.text(170, 144, "frequency in hertz", "muted", 13)
    return f


@figure("rs-loops")
def _():
    f = Fig(342, 330, "Four small boards with the same four nails P, Q, R and S. First a loop round P and Q against the clock, then one round R with the clock, then a figure of eight that has P on its left and Q on its right, then a loop round all four against the clock.")
    spots = {"P": (44, 52), "Q": (112, 52), "R": (44, 112), "S": (112, 112)}
    def ellipse(cx, cy, a, b, turn=1):
        return [(cx + a * math.cos(t * math.pi / 30), cy - turn * b * math.sin(t * math.pi / 30)) for t in range(61)]
    eight = [(78 + 62 * math.cos(t) / (1 + math.sin(t) ** 2), 52 - 78 * math.sin(t) * math.cos(t) / (1 + math.sin(t) ** 2)) for t in (math.pi * k / 60 for k in range(121))]
    loops = (ellipse(78, 52, 62, 27), ellipse(44, 112, 27, 25, -1), eight[::-1], ellipse(78, 82, 74, 64))
    for k, loop in enumerate(loops):
        ox, oy = 7 + 170 * (k % 2), 6 + 164 * (k // 2)
        f.rect(ox, oy, 158, 154, "muted", None, 1)
        run = [(ox + x, oy + y) for x, y in loop]
        f.poly(run, "path", None, 2.8)
        for at in ((15,) if k != 2 else (12, 72)):
            _tip(f, *run[at - 1], *run[at + 1], "path", 2.8, 10)
        for name, (x, y) in spots.items():
            _nail(f, ox + x, oy + y)
            f.text(ox + x + 10, oy + y + 5, name, "ink", 14, "start")
        f.text(ox + 9, oy + 146, f"({'abcd'[k]})", "muted", 14, "start")
    return f


@figure("rs-stone")
def _():
    f = Fig(288, 214, "The temperature of the upper side over the time in units of T. It stays at 0 for a moment, then rises to 0.63 at a half and 0.89 at 1. A broken curve starts at −0.27 and soon joins it.")
    def put(t, y):
        return 44 + 116 * t, 146 - 124 * y
    f.line(*put(0, 0), *put(2.05, 0), "muted", 1.4)
    f.line(*put(0, -0.3), *put(0, 1.08), "muted", 1.4)
    f.line(*put(0, 1), *put(2.05, 1), "muted", 1.2, dash=True)
    for v in (0, 0.5, 1):
        f.text(put(0, v)[0] - 8, put(0, v)[1] + 5, f"{v:g}", "muted", 13, "end")
    for t in (0.5, 1, 1.5, 2):
        f.line(put(t, 0)[0], put(0, 0)[1] - 4, put(t, 0)[0], put(0, 0)[1] + 4, "muted", 1.4)
        f.text(put(t, 0)[0], put(0, 0)[1] + 20, f"{t:g}", "muted", 13)
    b = [(n + 0.5) * math.pi for n in range(60)]
    def heat(t):
        return 1 - sum(2 / (v * math.sin(v)) * math.exp(-v * v * t) for v in b)
    f.poly([put(t / 100, 1 - 4 / math.pi * math.exp(-b[0] ** 2 * t / 100)) for t in range(0, 60)], "active", None, 2.4, dash=True)
    f.poly([put(t / 100, heat(t / 100) if t else 0) for t in range(0, 206)], "path", None, 3)
    f.text(put(1, 0)[0], 204, "time, in units of T", "muted", 13)
    return f


@figure("rs-queue")
def _():
    f = Fig(290, 262, "A ring round 0 with a radius a little above 1. Inside lie four zeros: one at 1, one at −0.36, and a mirror pair at −0.13 plus and minus 0.41i.")
    put = _at(145, 131, 104)
    f.line(8, 131, 282, 131, "muted", 1.4)
    f.line(145, 6, 145, 256, "muted", 1.4)
    f.circle(145, 131, 104, "muted", None, 1.4, True)
    f.circle(145, 131, 1.05 * 104, "path", None, 2.8)
    for z, word, dx, dy, anchor in ((1, "1", -12, 22, "end"), (-0.36, "−0.36", -4, 24, "middle"), (complex(-0.129, 0.409), "−0.13 + 0.41i", -8, -13, "middle"), (complex(-0.129, -0.409), "", 0, 0, "end")):
        x, y = put(z)
        _nought(f, x, y, 6)
        if word:
            f.text(x + dx, y + dy, word, "done", 14, anchor)
    return f


@figure("rs-cables")
def _():
    f = Fig(290, 208, "A triangle of three cables at 0, at 6 and at 2 + 4i. Two quiet places lie inside it, one near the upper cable and one near the right one.")
    put = _at(34, 172, 38)
    cables = (0j, 6 + 0j, 2 + 4j)
    f.poly([put(z) for z in cables], "muted", "muted", 1.4, closed=True)
    for z, word, dx, dy, anchor in ((0j, "0", -2, 26, "middle"), (6 + 0j, "6", 0, 26, "middle"), (2 + 4j, "2 + 4i", 14, 4, "start")):
        f.dot(*put(z), "warn", 7)
        f.text(put(z)[0] + dx, put(z)[1] + dy, word, "warn", 15, anchor)
    for z in (complex(3.878, 0.966), complex(1.455, 1.700)):
        _nought(f, *put(z), 6)
    f.text(put(3.878)[0], put(0.966j)[1] - 13, "quiet", "done", 14)
    f.text(put(1.455)[0] + 12, put(1.7j)[1] - 8, "quiet", "done", 14, "start")
    return f


@figure("rs-gate")
def _():
    f = Fig(340, 214, "The curve stays at 1 up to 0.9, falls steeply through one half at t = 1, dips just below 0 and stays at 0 from 1.2 on.")
    half = ((0.183434642495649, 0.362683783378361), (0.525532409916328, 0.313706645877887), (0.796666477413626, 0.222381034453374), (0.960289856497536, 0.101228536290376))
    def gate(t):
        total = 0.0
        for x, w in half + tuple((-x, w) for x, w in half):
            u = cmath.exp(-0.5j * math.pi * (x - 1))
            total += w / 2 * (u / (u - t)).real
        return total
    def put(t, y):
        return 40 + 140 * t, 160 - 124 * y
    f.rect(put(0, 0)[0], put(0, 1)[1], 140, 124, "muted", "muted", 0)
    f.line(*put(0, 0), *put(2.08, 0), "muted", 1.4)
    f.line(*put(0, -0.1), *put(0, 1.15), "muted", 1.4)
    for v in (0, 0.5, 1):
        f.line(put(0, v)[0] - 4, put(0, v)[1], put(0, v)[0], put(0, v)[1], "muted", 1.4)
        f.text(put(0, v)[0] - 8, put(0, v)[1] + 5, f"{v:g}", "muted", 13, "end")
    for t in (0, 0.5, 1, 1.5, 2):
        f.text(put(t, 0)[0], 188, f"{t:g}", "muted", 13)
    f.text(put(1, 0)[0], 207, "distance from the middle, in radii", "muted", 13)
    f.poly([put(t / 200, gate(t / 200)) for t in range(0, 415)], "path", None, 3)
    f.dot(*put(1, 0.5), "active", 5)
    f.text(put(0.5, 0)[0], put(0, 0.45)[1], "wanted", "ink", 15)
    return f


# -- 18.8 Real integrals by residues ---------------------------------------------


def _bow(cx, cy, r, a0, a1, n=48):
    """Points on a circle from the angle a0 to a1, in degrees, against the clock."""
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy - r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


def _march(f, points, colour, width, at, head=10):
    """An arrow head on a chain of points, at the share `at` of the chain."""
    k = max(1, round(at * (len(points) - 1)))
    _tip(f, *points[k - 1], *points[k], colour, width, head)


def _peg(f, x, y, words="", dx=10, dy=-8, anchor="start", colour="warn"):
    """A nail with a small label beside it."""
    f.dot(x, y, colour, 5.5)
    if words:
        f.text(x + dx, y + dy, words, colour, 14, anchor)


@figure("ri-gauge")
def _():
    f = Fig(342, 232, "Left, a tank from the side with a thin tube inside a wider one; petrol fills the gap between them up to the level in the tank. Right, the two tubes from above. The inner one has moved to the right, so the gap is narrow on the right and wide on the left.")
    f.rect(8, 92, 128, 122, "muted", "path", 0.8)
    f.poly([(8, 24), (8, 214), (136, 214), (136, 24)], "ink", None, 2)
    f.line(8, 92, 136, 92, "path", 2.2)
    for x0, x1, colour in ((52, 60, "ink"), (84, 92, "ink")):
        f.rect(x0, 14, x1 - x0, 184, colour, "ink", 1.2)
    f.rect(68, 14, 9, 184, "compare", "compare", 1.4)
    f.text(144, 97, "level", "path", 14, "start")
    cx, cy = 262, 116
    f.circle(cx, cy, 70, "ink", "path", 3)
    f.circle(cx + 15, cy, 45, "compare", "compare", 3)
    f.line(cx, cy - 6, cx, cy + 6, "ink", 1.6)
    f.line(cx - 6, cy, cx + 6, cy, "ink", 1.6)
    f.dot(cx + 15, cy, "compare", 4)
    f.text(cx - 50, cy + 5, "wide", "ink", 14)
    f.line(cx + 62, cy + 4, cx + 56, cy + 84, "muted", 1.2)
    f.text(cx + 50, cy + 102, "narrow", "ink", 14)
    return f


@figure("ri-mean")
def _():
    f = Fig(342, 218, "The curve 1/(1 + 0.6 cos θ) over one round. It starts at 0.625, rises to 2.5 at half a round and falls back. A broken line marks its mean, 1.25, a thin one the height 1.")
    def put(t, y):
        return 40 + t * 280, 184 - y * 64
    _heights(f, put, (0, 1), (0, 1, 2), 0)
    f.line(*put(0, 0), *put(0, 2.6), "muted", 1.4)
    f.line(*put(0, 1), *put(1, 1), "muted", 1.2)
    f.poly([put(k / 200, 1 / (1 + 0.6 * math.cos(math.pi * k / 100))) for k in range(201)], "path", None, 2.8)
    f.line(*put(0, 1.25), *put(1, 1.25), "active", 2.2, dash=True)
    f.text(put(0.13, 0)[0], put(0, 1.25)[1] - 8, "mean 1.25", "active", 14)
    f.text(put(0.5, 0)[0], put(0, 2.5)[1] - 8, "2.5", "path", 14)
    for t, word in ((0, "0°"), (0.5, "180°"), (1, "360°")):
        f.text(put(t, 0)[0], 204, word, "muted", 13)
    return f


@figure("ri-ring")
def _():
    f = Fig(342, 214, "The ring with the radius 1 round 0. A nail at minus one third lies inside, a nail at minus 3 far outside on the left.")
    put = _at(262, 104, 68)
    f.line(8, 104, 338, 104, "muted", 1.4)
    f.line(262, 14, 262, 194, "muted", 1.4)
    ring = _bow(262, 104, 68, 0, 360, 96)
    f.poly(ring, "path", None, 3, closed=True)
    _march(f, ring, "path", 3, 0.125, 12)
    _peg(f, *put(-3), "−3", 0, 24, "middle")
    _peg(f, *put(-1 / 3), "−⅓", -2, 24, "middle")
    f.text(put(1)[0] - 10, 124, "1", "ink", 14, "end")
    f.text(put(0.72 + 0.72j)[0] + 12, put(0.72 + 0.72j)[1] - 4, "z", "path", 15, "start")
    return f


@figure("ri-lid")
def _():
    f = Fig(342, 230, "A road along the real line from minus R to R and a half circle above it that leads back. Two nails lie inside, at 45 and 135 degrees. Two more lie below the road.")
    put = _at(171, 150, 58)
    f.poly(_bow(171, 150, 132, 0, 180), "path", "active", 0, closed=True)
    f.line(8, 150, 334, 150, "muted", 1.4)
    lid = _bow(171, 150, 132, 0, 180)
    f.poly(lid, "active", None, 3)
    _march(f, lid, "active", 3, 0.36, 12)
    f.line(39, 150, 303, 150, "path", 3.4)
    _tip(f, 200, 150, 226, 150, "path", 3.4, 12)
    for k in (1, 3, 5, 7):
        _peg(f, *put(cmath.exp(1j * math.pi * k / 4)))
    f.text(39, 170, "−R", "ink", 15)
    f.text(303, 170, "R", "ink", 15)
    f.text(171, 40, "lid", "active", 15)
    f.text(171, 142, "road", "path", 15)
    return f


@figure("ri-sides")
def _():
    f = Fig(342, 236, "The plane with the real line across its middle. Above the line the sizes of e to the iz are 0.37 at height 1 and 0.14 at height 2, below it 2.7 and 7.4. The upper half is marked as the valley, the lower as the hill.")
    f.rect(20, 14, 302, 104, "muted", "done", 0.8)
    f.rect(20, 118, 302, 104, "muted", "warn", 0.8)
    f.line(8, 118, 334, 118, "path", 3.2)
    for h, word, colour in ((2, "0.14", "done"), (1, "0.37", "done"), (0, "1", "path"), (-1, "2.7", "warn"), (-2, "7.4", "warn")):
        y = 118 - 44 * h
        if h:
            f.line(20, y, 322, y, "muted", 1, dash=True)
        f.text(300, y - 6, word, colour, 15, "end")
        f.text(30, y - 6, {1: "i", -1: "−i", 0: "0"}.get(h, f"{h}i".replace("-", "−")), "muted", 13, "start")
    f.text(170, 60, "valley", "done", 17)
    f.text(170, 192, "hill", "warn", 17)
    return f


@figure("ri-dent")
def _():
    f = Fig(342, 214, "The road along the real line steps round the nail at 0 on a small half circle above it. A large half circle closes the loop. No nail lies inside.")
    f.poly(_bow(171, 176, 146, 0, 180) + _bow(171, 176, 30, 180, 0), "path", "active", 0, closed=True)
    f.line(8, 176, 334, 176, "muted", 1.4)
    lid = _bow(171, 176, 146, 0, 180)
    f.poly(lid, "active", None, 3)
    _march(f, lid, "active", 3, 0.36, 12)
    dent = _bow(171, 176, 30, 180, 0)
    f.poly([(25, 176)] + dent + [(317, 176)], "path", None, 3.4)
    _tip(f, 80, 176, 100, 176, "path", 3.4, 12)
    _tip(f, 245, 176, 265, 176, "path", 3.4, 12)
    _march(f, dent, "path", 3.4, 0.5, 11)
    _peg(f, 171, 176, "0", 0, 24, "middle")
    f.text(171, 134, "half a ring", "path", 15)
    f.text(171, 50, "lid", "active", 15)
    f.text(25, 196, "−R", "ink", 15)
    f.text(317, 196, "R", "ink", 15)
    return f


@figure("ri-seam")
def _():
    f = Fig(342, 292, "A seam runs from 0 to the right. The road goes out just above it, once round on a large ring, and back just below it, round 0 on a tiny ring. The nail at minus 1 lies inside.")
    cx, cy, big, small, gap = 171, 144, 126, 20, 9
    a, b = math.degrees(math.asin(gap / big)), math.degrees(math.asin(gap / small))
    out = _bow(cx, cy, big, a, 360 - a, 120)
    tiny = _bow(cx, cy, small, 360 - b, b, 40)
    f.line(8, cy, cx, cy, "muted", 1.4)
    f.line(cx, 10, cx, 280, "muted", 1.4)
    f.poly(out, "active", None, 3)
    _march(f, out, "active", 3, 0.2, 12)
    _march(f, out, "active", 3, 0.7, 12)
    f.poly([out[-1]] + tiny + [out[0]], "path", None, 3)
    _tip(f, 215, cy - gap, 240, cy - gap, "path", 3, 11)
    _tip(f, 240, cy + gap, 215, cy + gap, "path", 3, 11)
    f.poly([(cx + 7 * k, cy + (3 if k % 2 else -3)) for k in range(24)], "warn", None, 1.8)
    _peg(f, cx - 62, cy, "−1", 0, 24, "middle")
    f.dot(cx, cy, "warn", 4.5)
    f.text(232, cy - 24, "out", "path", 15)
    f.text(232, cy + 34, "back", "path", 15)
    return f


@figure("ri-jordan")
def _():
    f = Fig(342, 200, "The sine from 0 to 180 degrees and a tent of two straight lines below it with the same top. The sine lies above the tent everywhere.")
    def put(t, y):
        return 34 + t * 280, 166 - y * 124
    f.poly([put(0, 0), put(0.5, 1), put(1, 0)], "active", "active", 2.4, closed=True)
    f.line(*put(0, 0), *put(1.04, 0), "muted", 1.4)
    f.line(*put(0, 0), *put(0, 1.12), "muted", 1.4)
    f.poly([put(k / 100, math.sin(math.pi * k / 100)) for k in range(101)], "path", None, 2.8)
    f.text(put(0.12, 0)[0] - 4, put(0, 0.62)[1], "sin t", "path", 15)
    f.text(put(0.5, 0)[0], put(0, 0.42)[1], "2t/π", "active", 15)
    f.text(26, put(0, 1)[1] + 5, "1", "muted", 13, "end")
    for t, word in ((0, "0"), (0.5, "π/2"), (1, "π")):
        f.text(put(t, 0)[0], 186, word, "muted", 13)
    return f


@figure("ri-crate")
def _():
    f = Fig(342, 210, "A crate with a cello inside stands on a spring and a damper. Both stand on the floor of a van, which shakes.")
    f.rect(98, 14, 146, 92, "ink", "muted", 2.2)
    f.poly(_bow(152, 60, 15, 40, 320), "compare", None, 2.6)
    f.poly(_bow(182, 60, 21, 140, -140), "compare", None, 2.6)
    f.line(134, 60, 116, 60, "compare", 4)
    f.line(140, 60, 204, 60, "compare", 1.4)
    spring = [(132, 106), (132, 114)] + [(132 + (12 if k % 2 else -12), 119 + 7 * k) for k in range(6)] + [(132, 160), (132, 172)]
    f.poly(spring, "path", None, 2.6)
    f.line(208, 106, 208, 132, "active", 2.6)
    f.line(195, 132, 221, 132, "active", 4)
    f.poly([(192, 120), (192, 152), (224, 152), (224, 120)], "active", None, 2.6)
    f.line(208, 152, 208, 172, "active", 2.6)
    f.line(40, 172, 302, 172, "ink", 5)
    f.poly([(40 + 262 * k / 120, 192 + 5 * math.sin(k * 0.9) * math.cos(0.23 * k)) for k in range(121)], "warn", None, 1.8)
    f.text(112, 146, "k", "path", 16, "end")
    f.text(236, 146, "c", "active", 16, "start")
    f.text(256, 60, "m", "ink", 16, "start")
    f.text(310, 178, "van", "ink", 14, "start")
    return f


@figure("ri-damper")
def _():
    f = Fig(342, 236, "The shaking of the crate against the damper. One falling curve and one rising curve add up to a valley with its bottom at c = 251.")
    def put(c, y):
        return 40 + c * 0.29, 190 - y * 2.35
    k, m = 3158.27, 20
    _heights(f, put, (0, 1000), (0, 20, 40, 60), 0)
    f.line(*put(0, 0), *put(0, 72), "muted", 1.4)
    cs = [44 + 956 * j / 200 for j in range(201)]
    f.poly([put(c, k / c) for c in cs], "compare", None, 2, dash=True)
    f.poly([put(c, c / m) for c in [0] + cs], "active", None, 2, dash=True)
    f.poly([put(c, k / c + c / m) for c in cs if k / c + c / m < 72], "path", None, 3)
    best = math.sqrt(k * m)
    f.line(*put(best, 0), *put(best, 2 * k / best), "muted", 1.2, dash=True)
    f.dot(*put(best, 2 * k / best), "path", 5)
    f.text(put(best, 0)[0], 208, "251", "ink", 14)
    f.text(put(1000, 0)[0], 208, "1,000", "muted", 13, "end")
    f.text(put(920, 0)[0], put(0, 7)[1], "k/c", "compare", 15)
    f.text(put(870, 0)[0], put(0, 34)[1], "c/m", "active", 15)
    f.text(put(620, 0)[0], put(0, 48)[1], "sum", "path", 15)
    f.text(180, 229, "damper c, in newtons for 1 m/s", "muted", 13)
    return f


@figure("ri-rail")
def _():
    f = Fig(292, 238, "The rail near a wheel, from 5 metres before it to 5 metres behind it. It is pressed down by 1.40 millimetres below the wheel. Beyond 2.1 metres it stands a little above its place.")
    b = math.sqrt(1.25)
    def put(x, y):
        return 146 + x * 27, 78 + y * 84
    f.line(6, 78, 286, 78, "muted", 1.2, dash=True)
    f.poly([put(k / 20, 1.3975 * math.exp(-b * abs(k) / 20) * (math.cos(b * k / 20) + math.sin(b * abs(k) / 20))) for k in range(-104, 105)], "path", None, 4)
    f.circle(146, 78 + 1.3975 * 84 - 19, 16, "ink", None, 2.4)
    f.dot(146, 78 + 1.3975 * 84 - 19, "ink", 3.5)
    f.line(146, 14, 146, 150, "warn", 2.4)
    _tip(f, 146, 136, 146, 154, "warn", 2.4, 11)
    f.text(157, 30, "100 kN", "warn", 14, "start")
    f.text(192, 190, "1.40 mm", "path", 14, "start")
    f.line(8, 212, 284, 212, "muted", 1.4)
    for x in (-4, -2, 0, 2, 4):
        f.line(put(x, 0)[0], 207, put(x, 0)[0], 212, "muted", 1.4)
        f.text(put(x, 0)[0], 230, f"{x} m".replace("-", "−"), "muted", 13)
    f.text(put(-3.1, 0)[0], 56, "lifted", "done", 14)
    f.text(put(3.1, 0)[0], 56, "lifted", "done", 14)
    return f


@figure("ri-slit")
def _():
    f = Fig(342, 206, "The light on a wall behind a narrow slit: a high bright stripe in the middle, from minus π to π, and much weaker stripes on both sides.")
    def put(x, y):
        return 171 + x * 15.4, 164 - y * 134
    light = lambda x: (math.sin(x) / x) ** 2 if x else 1.0  # noqa: E731
    mid = [put(k / 40 * math.pi, light(k / 40 * math.pi)) for k in range(-40, 41)]
    f.poly([put(-math.pi, 0)] + mid + [put(math.pi, 0)], "path", "active", 0, closed=True)
    f.line(8, 164, 334, 164, "muted", 1.4)
    f.poly([put(k / 20, light(k / 20)) for k in range(-206, 207)], "path", None, 2.8)
    for k in (-3, -2, -1, 1, 2, 3):
        f.line(put(k * math.pi, 0)[0], 160, put(k * math.pi, 0)[0], 168, "muted", 1.4)
        word = {1: "π", -1: "−π"}.get(k, f"{k}π".replace("-", "−"))
        f.text(put(k * math.pi, 0)[0], 184, word, "muted", 13)
    f.text(171, 134, "?", "ink", 24)
    return f


@figure("ri-lines")
def _():
    f = Fig(342, 226, "The upper half plane. Left, half circles round 0, one inside the other. Right, the same half plane covered by straight rays from 0.")
    for cx, kind in ((84, 0), (258, 1)):
        f.line(cx - 76, 166, cx + 76, 166, "muted", 1.4)
        if kind == 0:
            for r in (16, 31, 46, 61, 76):
                arc = _bow(cx, 166, r, 0, 180)
                f.poly(arc, "path", None, 2.2)
                _march(f, arc, "path", 2.2, 0.56, 8)
        else:
            for a in range(12, 180, 26):
                x, y = cx + 76 * math.cos(math.radians(a)), 166 - 76 * math.sin(math.radians(a))
                f.line(cx, 166, x, y, "active", 2.2)
                _tip(f, cx, 166, x, y, "active", 2.2, 9)
        f.dot(cx, 166, "ink", 4)
    f.text(84, 56, "along t first", "path", 15)
    f.text(258, 56, "along x first", "active", 15)
    f.text(84, 192, "each one brings", "ink", 14)
    f.text(84, 211, "a value of sin x/x", "ink", 14)
    f.text(258, 192, "each one brings", "ink", 14)
    f.text(258, 211, "the same: i", "ink", 14)
    return f


@figure("ri-slice")
def _():
    f = Fig(292, 214, "A slice of a round cake with an angle of 120 degrees. The road runs out along the real line, along the rim and back along the other edge. One nail lies inside, at 60 degrees.")
    cx, cy, r = 118, 186, 156
    rim = _bow(cx, cy, r, 0, 120)
    f.poly([(cx, cy)] + rim, "path", "active", 0, closed=True)
    f.line(8, cy, 286, cy, "muted", 1.4)
    f.poly(rim, "active", None, 3)
    _march(f, rim, "active", 3, 0.3, 12)
    f.line(cx, cy, cx + r, cy, "path", 3.2)
    _tip(f, cx + 80, cy, cx + 104, cy, "path", 3.2, 12)
    end = rim[-1]
    f.line(*end, cx, cy, "path", 3.2)
    _tip(f, *end, (end[0] + cx) / 2, (end[1] + cy) / 2, "path", 3.2, 12)
    for a in (60, 180):
        _peg(f, cx + 70 * math.cos(math.radians(a)), cy - 70 * math.sin(math.radians(a)))
    f.text(cx + 48, cy - 16, "120°", "ink", 14)
    f.text(cx + 100, 206, "out", "path", 14)
    f.text(46, 98, "back", "path", 14)
    return f


@figure("ri-wing")
def _():
    f = Fig(292, 214, "The lift along a wing in the shape of half an ellipse, and below the wing arrows of equal length that point down.")
    cx, half = 146, 118
    hump = [(cx - half * math.cos(math.pi * k / 60), 110 - 84 * math.sin(math.pi * k / 60)) for k in range(61)]
    f.poly(hump, "path", "active", 0, closed=True)
    f.poly(hump, "path", None, 2.8)
    f.rect(cx - half, 110, 2 * half, 7, "ink", "ink", 1.2, r=3)
    for k in range(-4, 5):
        x = cx + k * 27
        f.line(x, 126, x, 164, "compare", 2.4)
        _tip(f, x, 126, x, 166, "compare", 2.4, 10)
    f.text(cx, 74, "lift", "path", 15)
    f.text(cx, 190, "air behind the wing", "compare", 14)
    f.text(cx - half, 206, "−b/2", "muted", 13, "start")
    f.text(cx + half, 206, "b/2", "muted", 13, "end")
    return f


@figure("ri-tubes")
def _():
    f = Fig(292, 226, "The brightness along the table for tubes at the heights a quarter, a half and a whole distance. The lowest gives strong peaks below each tube, the highest an almost level line.")
    def put(x, y):
        return 38 + x * 98, 188 - y * 98
    f.line(*put(0, 0), *put(2.5, 0), "muted", 1.4)
    f.line(*put(0, 0), *put(0, 1.7), "muted", 1.4)
    for y in (0.5, 1, 1.5):
        f.line(34, put(0, y)[1], 38, put(0, y)[1], "muted", 1.4)
        f.text(30, put(0, y)[1] + 5, f"{y:g}", "muted", 13, "end")
    for h, colour in ((0.25, "warn"), (0.5, "active"), (1, "path")):
        a = 2 * math.pi * h
        f.poly([put(k / 80, math.sinh(a) / (math.cosh(a) - math.cos(2 * math.pi * (k / 80 - 0.25)))) for k in range(201)], colour, None, 2.6)
    for k in range(3):
        x = put(0.25 + k, 0)[0]
        f.dot(x, 14, "ink", 5)
    f.text(put(0.25, 0)[0], 206, "below", "muted", 13)
    f.text(put(0.75, 0)[0] + 6, 206, "between", "muted", 13)
    f.text(put(0.72, 0)[0], put(0, 0.52)[1], "¼", "warn", 16)
    f.text(put(0.75, 0)[0], put(0, 0.8)[1], "½", "active", 16)
    f.text(put(0.75, 0)[0], put(0, 1.06)[1], "1", "path", 16)
    return f


@figure("ri-box")
def _():
    f = Fig(292, 178, "A long flat rectangle. Its lower side is the real line, its upper side lies at the height π. A nail lies in the middle, at half the height.")
    x0, x1, y0, y1 = 24, 268, 142, 44
    f.rect(x0, y1, x1 - x0, y0 - y1, "muted", "active", 0.8)
    f.line(8, y0, 286, y0, "muted", 1.4)
    f.line(x0, y0, x1, y0, "path", 3.2)
    _tip(f, 190, y0, 216, y0, "path", 3.2, 12)
    f.line(x1, y1, x0, y1, "active", 3.2)
    _tip(f, 110, y1, 84, y1, "active", 3.2, 12)
    for x, a, b in ((x1, y0, y1), (x0, y1, y0)):
        f.line(x, a, x, b, "muted", 2.4)
    _peg(f, 146, (y0 + y1) / 2, "iπ/2", 12, 5)
    f.text(146, 164, "road", "path", 15)
    f.text(146, 32, "road back, at the height π", "active", 15)
    f.dot(146, y0, "ink", 3.5)
    return f


@figure("ri-steps")
def _():
    f = Fig(292, 226, "A staircase of the sums 1/3, 1/3 + 1/5 and so on. It stays below 1 up to 1/13 and passes 1 with 1/15.")
    def put(k, y):
        return 40 + k * 34, 180 - y * 148
    f.line(*put(0, 0), *put(7.2, 0), "muted", 1.4)
    f.line(*put(0, 0), *put(0, 1.1), "muted", 1.4)
    total = 0
    for k, d in enumerate((3, 5, 7, 9, 11, 13, 15)):
        x, y = put(k, total + 1 / d)
        f.rect(x + 3, y, 28, 148 / d, "ink", "warn" if d == 15 else "path", 1.2)
        f.text(x + 17, 198, f"1/{d}", "muted", 12)
        total += 1 / d
    f.line(*put(0, 1), *put(7.2, 1), "active", 2.2, dash=True)
    f.text(32, put(0, 1)[1] + 5, "1", "active", 14, "end")
    f.text(32, put(0, 0)[1] + 5, "0", "muted", 13, "end")
    f.text(160, 218, "one step for each factor", "muted", 13)
    return f


# -- 18.9 mixed practice ----------------------------------------------------


_ROUNDS = (
    ("1", lambda z: z + 0.5),
    ("2", lambda z: 1 / z**2),
    ("3", lambda z: z + 2),
    ("4", lambda z: z**2),
    ("5", lambda z: 1 / z),
    ("6", lambda z: (z - 0.3) / (z + 0.3)),
)


@figure("cx-rings")
def _():
    f = Fig(340, 402, "Six rings with twelve arrows each. In picture 1 the arrow turns once to the left on a round, in picture 2 twice to the right. In picture 3 all arrows point roughly to the right and are longest in the east. In picture 4 the arrow turns twice to the left, in picture 5 once to the right. In picture 6 all arrows point roughly to the right and are longest in the west.")
    for k, (name, fn) in enumerate(_ROUNDS):
        cx, cy = 88 + 164 * (k % 2), 70 + 132 * (k // 2)
        f.circle(cx, cy, 34, "muted", None, 1.4)
        at = [cmath.exp(2j * math.pi * j / 12) for j in range(12)]
        top = max(abs(fn(z)) for z in at)
        for z in at:
            v = 25 * fn(z) / top
            x, y = cx + 34 * z.real, cy - 34 * z.imag
            _tip(f, x, y, x + v.real, y - v.imag, "path", 2, 6)
            f.dot(x, y, "ink", 2.2)
        f.text(cx - 74, cy - 48, name, "ink", 16, "start", bold=True)
    return f


@figure("cx-rags")
def _():
    f = Fig(292, 240, "The temperature of the rags over three hours. It rises slowly from 20 degrees to 60 degrees after 2.1 hours, passes 100 degrees after 2.7 hours, and then shoots up along a dashed upright line at 3.02 hours.")
    ax = _Open(f, (44, 24, 222, 176), (0, 3.3), (20, 220))
    for v in (20, 60, 100, 140, 180):
        f.line(ax.X(0), ax.Y(v), ax.X(3.3), ax.Y(v), "muted", 0.8)
        f.text(ax.X(0) - 6, ax.Y(v) + 4, str(v), "muted", 13, "end")
    for h in (0, 1, 2, 3):
        f.text(ax.X(h), ax.Y(20) + 18, str(h), "muted", 13)
    f.text(ax.X(1.55), ax.Y(20) + 34, "hours", "muted", 13)
    f.text(44, 14, "degrees", "muted", 13, "start")

    def clock(u):
        return 2.5 * (math.log((u + 1) ** 2 / (u * u - u + 1)) / 6 + (math.atan((2 * u - 1) / math.sqrt(3)) + math.pi / 6) / math.sqrt(3))

    f.line(ax.X(3.023), ax.Y(20), ax.X(3.023), ax.Y(218), "warn", 1.8, dash=True)
    f.poly([(ax.X(clock(u)), ax.Y(20 + 40 * u)) for u in [k / 40 for k in range(196)]], "path", None, 3)
    f.dot(ax.X(clock(1)), ax.Y(60), "warn", 4.5)
    return f


def _track(fn, n=240):
    return [fn(2 * math.pi * k / n) for k in range(n + 1)]


@figure("cx-mower")
def _():
    f = Fig(340, 316, "Four closed ways. A is an oval. B is an eight lying on its side. C is a round lap with a small loop inside it. D is a clover leaf with three large leaves that cross in the middle. Small arrows show the direction.")
    ways = (
        ("A", lambda t: complex(1.25 * math.cos(t), 0.85 * math.sin(t)), 46, 0, (0.05, 0.55)),
        ("B", lambda t: complex(1.3 * math.sin(t), 0.95 * math.sin(2 * t)), 46, 0, (0.09, 0.59)),
        ("C", lambda t: cmath.exp(1j * t) + 0.8 * cmath.exp(2j * t), 36, -0.35, (0.1, 0.5, 0.9)),
        ("D", lambda t: 1.0 * cmath.exp(2j * t) + 1.2 * cmath.exp(-1j * t), 31, 0, (0.05, 0.383, 0.717)),
    )
    for k, (name, fn, size, shift, marks) in enumerate(ways):
        cx, cy = 88 + 166 * (k % 2), 82 + 154 * (k // 2)
        pts = [(cx + size * (z.real + shift), cy - size * z.imag) for z in _track(fn)]
        f.poly(pts, "path", None, 2.8)
        for m in marks:
            _march(f, pts, "path", 2.8, m, 10)
        f.text(cx - 76, cy - 58, name, "ink", 16, "start", bold=True)
    return f


@figure("cx-bracket")
def _():
    f = Fig(292, 262, "The cross-section of an L-shaped bar of steel. Along its outer sides the coat gets thicker and thicker towards the outer corner. Along its inner sides it gets thinner and thinner towards the inner corner and is gone there.")
    s, ox, oy = 7.4, 62, 196

    def put(x, y):
        return ox + s * x, oy - s * y

    near = [0.15 + 26.85 * (k / 60) ** 2 for k in range(61)]
    thick = lambda r: 0.9 * (r / 8) ** (-1 / 3)  # noqa: E731
    corner = thick(near[0])
    left = [put(-thick(r), r) for r in reversed(near)]
    below = [put(r, -thick(r)) for r in near]
    bend = [put(corner * math.cos(a) * -1, -corner * math.sin(a)) for a in [math.pi / 2 * k / 12 for k in range(1, 12)]]
    f.poly(left + bend + below + [put(27, 0), put(0, 0), put(0, 27)], "active", "solid-active", 1, closed=True)
    inner = [put(8 + 0.9 * (r / 8), 8 + r) for r in (19, 0)] + [put(8 + r, 8 + 0.9 * (r / 8)) for r in (0, 19)]
    f.poly(inner + [put(27, 8), put(8, 8), put(8, 27)], "active", "solid-active", 1, closed=True)
    f.poly([put(0, 0), put(27, 0), put(27, 8), put(8, 8), put(8, 27), put(0, 27)], "ink", "muted", 1.6, closed=True)
    f.text(*put(17, 3.2), "steel", "ink", 14)
    f.text(*put(17.6, 16), "liquid", "muted", 14)
    f.text(62, 246, "270° of liquid round this corner", "ink", 13, "start")
    f.text(*put(12.4, 21), "90° in this one", "ink", 13, "start")
    return f


@figure("cx-table")
def _():
    f = Fig(340, 300, "A square of four by four values. Lowest row, y = 0: 0, -9, -12, -3. Row y = 1: -11i, -12 - 8i, -13 + i, -12 + 16i. Row y = 2: -28i, -21 - 22i, -36 - 4i, -39 + 26i. Highest row, y = 3: -57i, -36 - 48i, -66 - 21i, -84 + 24i.")
    rows = (("0", "−9", "−12", "−3"), ("−11i", "−12 − 8i", "−13 + i", "−12 + 16i"), ("−28i", "−21 − 22i", "−36 − 4i", "−39 + 26i"), ("−57i", "−36 − 48i", "−66 − 21i", "−84 + 24i"))
    for y, row in enumerate(rows):
        for x, word in enumerate(row):
            px, py = 62 + 80 * x, 236 - 66 * y
            if x < 3:
                f.line(px + 5, py, px + 75, py, "muted", 1)
            if y < 3:
                f.line(px, py - 5, px, py - 42, "muted", 1)
            f.dot(px, py, "path", 3.6)
            f.text(px, py + 18, word, "ink", 13)
    for x in range(4):
        f.text(62 + 80 * x, 284, f"x = {x}", "muted", 13)
    for y in range(4):
        f.text(8, 240 - 66 * y, f"y = {y}", "muted", 13, "start")
    return f


@figure("cx-sail")
def _():
    f = Fig(292, 292, "The round cloth from above with lines of equal height. On the right the lines are close together. On the left, 2.25 metres from the middle, they bend away from each other round a point, and a disc with a radius of 1.1 metres is drawn round it. Its left edge lies outside of the frame.")
    cx, cy, s = 152, 146, 42
    f.circle(cx - 2.25 * s, cy, 1.125 * s, "warn", "warn", 2)
    for k in range(-6, 11):
        level = 45 * 0.05 * k + 5.0625
        for side in (1, -1):
            for half in (1, -1):
                tip = math.sqrt(max(level, 0))
                pts = []
                for j in range(601):
                    u = tip + (5.3 - tip) * (j / 600) ** 2
                    x, y = half * u - 2.25, math.sqrt(max(u * u - level, 0))
                    if x * x + y * y <= 9:
                        pts.append((cx + s * x, cy - side * s * y))
                if len(pts) > 1:
                    f.poly(pts, "path", None, 1.5)
    f.circle(cx, cy, 3 * s, "ink", None, 3)
    f.dot(cx - 2.25 * s, cy, "warn", 4.5)
    f.dot(cx, cy, "ink", 3.5)
    for x, y, word in ((cx, cy + 20, "2.60"), (cx + 2.55 * s, cy + 20, "3.00")):
        f.rect(x - 17, y - 12, 34, 16, "ink", "muted", 0.01)
        f.out[-1] = f.out[-1].replace("f-muted", "f-surface")
        f.text(x, y, word, "ink", 13)
    f.dot(cx + 2.55 * s, cy, "ink", 3.5)
    return f


@figure("cx-track")
def _():
    f = Fig(292, 214, "A track that makes a half turn. Eight lines of the current run through it. In the straight parts they are evenly spaced. In the turn they crowd at the inner edge.")
    cx, cy, s = 146, 180, 46
    outer = [(cx + 3 * s, cy + 22)] + _bow(cx, cy, 3 * s, 0, 180, 60) + [(cx - 3 * s, cy + 22)]
    inner = [(cx - s, cy + 22)] + _bow(cx, cy, s, 180, 0, 40) + [(cx + s, cy + 22)]
    f.poly(outer + inner, "ink", "active", 2, closed=True)
    for k in range(1, 9):
        r = 3 ** ((k - 0.5) / 8)
        pts = _bow(cx, cy, r * s, 0, 180, 60)
        f.poly(pts, "path", None, 1.9)
        if k in (1, 4, 8):
            _march(f, pts, "path", 1.9, 0.5, 8)
    f.text(cx, cy + 4, "1 mm", "muted", 13)
    f.text(cx, cy - 3 * s - 12, "3 mm", "muted", 13)
    return f


@figure("cx-pillar")
def _():
    f = Fig(320, 300, "A round pillar seen from above. At its east, north, west and south side stands an arrow for the magnetic field. All four point downwards. The one in the south is the longest and leans far to the right.")
    cx, cy, r = 142, 128, 84
    f.circle(cx, cy, r, "ink", "muted", 2)
    for (dx, dy), (p, q), word, tx, ty, anchor in (
        ((1, 0), (11.3, -29.2), "east", 12, -8, "start"),
        ((0, 1), (10.1, -41.0), "north", 0, -12, "middle"),
        ((-1, 0), (14.4, -48.5), "west", -10, -8, "end"),
        ((0, -1), (38.7, -48.3), "south", -10, 22, "end"),
    ):
        x, y = cx + r * dx, cy - r * dy
        _tip(f, x, y, x + 1.45 * p, y - 1.45 * q, "path", 3, 10)
        f.dot(x, y, "ink", 4)
        f.text(x + tx, y + ty, word, "ink", 14, anchor)
    f.text(cx, cy + 5, "?", "warn", 22, bold=True)
    return f


@figure("cx-rods")
def _():
    f = Fig(292, 214, "The temperature above and below the mean along a round 24 centimetres from the middle. With twelve rods it goes up and down twelve times by little more than one degree. With six rods it goes up and down six times, between plus 12 and minus 9 degrees.")
    ax = _Open(f, (40, 26, 240, 152), (0, 360), (-12, 13))
    for v in (-10, 0, 10):
        f.line(ax.X(0), ax.Y(v), ax.X(360), ax.Y(v), "muted", 0.9)
        f.text(ax.X(0) - 6, ax.Y(v) + 4, str(v).replace("-", "−"), "muted", 13, "end")
    for v in (0, 90, 180, 270, 360):
        f.text(ax.X(v) - (8 if v == 360 else 0), ax.Y(-12) + 20, f"{v}°", "muted", 13)
    for rods, amp, colour in ((6, 40, "compare"), (12, 20, "path")):
        fn = lambda a, n=rods, b=amp: -b * math.log(abs(1 - (0.8 * cmath.exp(1j * math.radians(a))) ** n))  # noqa: E731
        _curve(ax, fn, 0, 360, colour, 2.6, 480)
    f.text(40, 14, "6 rods", "compare", 14, "start", bold=True)
    f.text(280, 14, "12 rods", "path", 14, "end", bold=True)
    return f


@figure("cx-camera")
def _():
    f = Fig(292, 262, "Two curves in the plane. Both begin on the right half of the real line. The one for K = 4 goes up, crosses the line far left of 0, comes back below it and leaves to the right. The one for K = 12 goes up a little, crosses the line on the right of 0 and leaves to the lower right.")
    put = _at(116, 92, 11.5)
    f.line(8, 92, 284, 92, "muted", 1.4)
    f.line(116, 8, 116, 254, "muted", 1.4)
    for K, colour, last, at in ((4, "path", 2.33, 0.45), (12, "warn", 2.33, 0.45)):
        pts = [put(complex(y**4 - 6 * y * y + K, 5 * y - 2 * y**3)) for y in [last * k / 200 for k in range(201)]]
        f.poly(pts, colour, None, 2.8)
        _march(f, pts, colour, 2.8, at, 10)
        _march(f, pts, colour, 2.8, 0.97, 10)
        f.dot(*pts[0], colour, 4.5)
    f.dot(116, 92, "ink", 4.5)
    f.text(108, 108, "0", "ink", 14, "end")
    f.text(put(4)[0] + 6, 110, "K = 4", "path", 14, "start")
    f.text(put(12)[0] - 4, 110, "K = 12", "warn", 14)
    return f


@figure("cx-ditch")
def _():
    f = Fig(292, 262, "A low round hill, 20 metres high in the middle. A dashed curve through six of its points is flatter and dips below the ground near 400 metres. A second curve through eleven points follows the hill in the middle and shoots up to nearly 40 metres on both sides, near 470 metres.")
    ax = _Open(f, (36, 12, 246, 204), (-5.1, 5.1), (-7, 41))
    for v in (0, 20, 40):
        f.line(ax.X(-5.1), ax.Y(v), ax.X(5.1), ax.Y(v), "muted", 0.9)
        f.text(ax.X(-5.1) - 5, ax.Y(v) + 4, str(v), "muted", 13, "end")
    for v in (-4, -2, 0, 2, 4):
        f.text(ax.X(v), ax.Y(-7) + 18, str(100 * v).replace("-", "−"), "muted", 13)
    f.text(ax.X(0), ax.Y(-7) + 36, "metres", "muted", 13)

    def hill(x):
        return 20 / (1 + x * x)

    def six(x):
        return hill(x) * (1 + (x * x - 1) * (x * x - 9) * (x * x - 25) / 520)

    def eleven(x):
        w = x * x
        for k in range(1, 6):
            w *= x * x - k * k
        return hill(x) * (1 - w / 44200)

    _curve(ax, hill, -5.1, 5.1, "ink", 2.2, 300)
    f.poly([(ax.X(x), ax.Y(six(x))) for x in [-5.1 + 10.2 * k / 200 for k in range(201)]], "compare", None, 2.4, dash=True)
    _curve(ax, eleven, -5, 5, "warn", 2.6, 400)
    for k in range(-5, 6):
        f.dot(ax.X(k), ax.Y(hill(k)), "ink", 3.4)
    return f


@figure("cx-whirls")
def _():
    f = Fig(292, 220, "Two lines come down side by side towards a wall at the bottom. Before they reach it they bend away from each other and run along the wall, one to the left and one to the right, at the same small distance from it.")
    cx, wall, b = 146, 196, 27
    f.rect(6, wall, 280, 12, "ink", "muted", 1.6)
    for side in (1, -1):
        ys = [186 / (1 + 0.004 * k) for k in range(0, 1400)]
        pts = [(cx + side * b / math.sqrt(1 - (b / y) ** 2), wall - y) for y in ys if y > b * 1.0001]
        pts = [p for p in pts if abs(p[0] - cx) < 134]
        f.poly(pts, "path", None, 3)
        _march(f, pts, "path", 3, 0.12, 10)
        _march(f, pts, "path", 3, 0.99, 10)
        f.dot(*pts[0], "warn", 5)
    f.text(cx, 24, "20 cm", "muted", 13)
    f.text(cx + 112, wall - b - 10, "10 cm", "muted", 13)
    f.line(cx + 112, wall - b + 3, cx + 112, wall - 1, "muted", 1.4, dash=True)
    return f


def _tosses(n, seed=11):
    """A row of n signs from a simple rule that looks like chance."""
    out = []
    for _ in range(n):
        seed = (1103515245 * seed + 12345) % 2**31
        out.append(1 if seed >> 16 & 1 else -1)
    return out


def _all_zeros(numbers, rounds=60):
    """All zeros of a polynomial, highest power first, by Newton steps that push each other away."""
    n = len(numbers) - 1
    at = [cmath.exp(2j * math.pi * (k + 0.3) / n) * (0.9 + 0.2 * (k % 3) / 2) for k in range(n)]
    for _ in range(rounds):
        for k, z in enumerate(at):
            p = q = 0
            for c in numbers:
                p, q = p * z + c, q * z + p
            step = p / q
            at[k] = z - step / (1 - step * sum(1 / (z - w) for j, w in enumerate(at) if j != k))
    return at


@figure("cx-coins")
def _():
    f = Fig(292, 292, "99 dots in the plane. They form a ring close to the circle of radius 1, evenly spread. Only a handful lie visibly off it. All of them lie between the dashed circles with the radii 2/3 and 3/2.")
    c, s = 146, 88
    for r in (2 / 3, 3 / 2):
        f.circle(c, c, r * s, "muted", None, 1.6, True)
    f.line(c - 1.6 * s, c, c + 1.6 * s, c, "muted", 0.9)
    f.line(c, c - 1.6 * s, c, c + 1.6 * s, "muted", 0.9)
    for z in _all_zeros(_tosses(100)):
        f.dot(c + s * z.real, c - s * z.imag, "path", 3.2)
    return f


# -- 18.10 paper lab --------------------------------------------------------


@figure("lab18-loop")
def _():
    f = Fig(340, 196, "A loop. The disturbance comes in from the left and is added to what comes back. The sum goes through the amplifier A and leaves on the right. From there a line runs back below, through a box with the letter J, to the place where it is added.")
    f.circle(66, 62, 15, "ink", "compare", 2)
    f.text(66, 67, "+", "ink", 18, bold=True)
    _tip(f, 8, 62, 50, 62, "path", 3, 10)
    f.rect(132, 36, 96, 52, "ink", "compare", 2)
    f.text(180, 67, "amplifier A", "ink", 14.5, bold=True)
    _tip(f, 82, 62, 131, 62, "path", 3, 10)
    _tip(f, 229, 62, 332, 62, "path", 3, 10)
    f.rect(132, 124, 96, 52, "ink", "done", 2)
    f.text(180, 155, "network J", "ink", 14.5, bold=True)
    f.poly([(280, 62), (280, 150)], "warn", None, 3)
    _tip(f, 281.5, 150, 229, 150, "warn", 3, 10)
    f.poly([(131, 150), (66, 150)], "warn", None, 3)
    _tip(f, 66, 151.5, 66, 78, "warn", 3, 10)
    f.dot(280, 62, "ink", 4.5)
    f.text(8, 42, "blow", "ink", 14, "start")
    f.text(332, 42, "heard", "ink", 14, "end")
    f.text(12, 186, "one round trip: times AJ", "warn", 13.5, "start")
    return f


@figure("lab18-trips")
def _():
    f = Fig(292, 218, "The first six trips over the time. The first falls from 1 at once. Each further one is a hill, the first at time 1 with the height 0.37, the second at time 2 with 0.27, and so on, each flatter and wider. Their sum over all trips is a level line at 1.")
    ax = _Open(f, (34, 26, 242, 146), (0, 9), (0, 1.08))
    for v in (0, 0.5, 1):
        f.line(ax.X(0), ax.Y(v), ax.X(9), ax.Y(v), "muted", 0.8)
        f.text(ax.X(0) - 6, ax.Y(v) + 4, str(v), "muted", 13, "end")
    for h in range(0, 10, 2):
        f.text(ax.X(h), ax.Y(0) + 18, str(h), "muted", 13)
    f.text(ax.X(4.5), ax.Y(0) + 36, "time, in units of 1/α", "muted", 13)
    for n in range(6):
        colour = "path" if n % 2 == 0 else "active"
        fn = lambda t, n=n: math.exp(-t) * t**n / math.factorial(n)  # noqa: E731
        f.poly([(ax.X(k / 20), ax.Y(fn(k / 20))) for k in range(181)], colour, None, 2.4)
        if n:
            f.text(ax.X(n), ax.Y(fn(n)) - 7, str(n), "ink", 13)
    f.text(ax.X(0.42), ax.Y(0.76), "0", "ink", 13, "start")
    f.line(ax.X(0), ax.Y(1), ax.X(9), ax.Y(1), "warn", 3.2)
    f.text(ax.X(9), ax.Y(1) - 8, "all trips together", "warn", 13.5, "end", bold=True)
    return f


@figure("lab18-roads")
def _():
    f = Fig(340, 336, "The plane of z. A shaded circle with the middle at minus alpha and the radius 2 alpha. Inside it w is larger than 1 in size. The imaginary axis runs through it. A large half circle on the right runs from far down on the axis to far up. A cross at alpha, where the shaded circle meets the real axis, marks the nail.")
    cx, cy, s = 122, 168, 37
    f.circle(cx - s, cy, 2 * s, "warn", "warn", 1.6)
    f.line(6, cy, 334, cy, "muted", 1.2)
    f.line(cx, 6, cx, 330, "active", 3)
    far = 4.05
    pts = [(cx + far * s * math.cos(a), cy - far * s * math.sin(a)) for a in [math.pi * (k / 60 - 0.5) for k in range(61)]]
    f.poly(pts, "path", None, 3.2)
    for m in (0.22, 0.5, 0.8):
        _march(f, pts, "path", 3.2, m, 12)
    _march(f, [(cx, 330), (cx, 6)], "active", 3, 0.13, 11)
    for x, word in ((-1, "−α"), (0, "0")):
        f.line(cx + s * x, cy - 4, cx + s * x, cy + 4, "ink", 1.6)
        f.text(cx + s * x + (0 if x else 9), cy + 20, word, "ink", 13)
    for a, b in ((-6, -6), (-6, 6)):
        f.line(cx + s + a, cy + b, cx + s - a, cy - b, "ink", 3)
    f.text(cx + s + 12, cy - 12, "nail at α", "ink", 14, "start", bold=True)
    f.text(cx - 1.35 * s, cy - 34, "|w| > 1", "ink", 14)
    f.text(cx + 1.9 * s, cy - 78, "|w| < 1", "ink", 14)
    f.text(cx + 3.05 * s, 44, "s+", "path", 17, "start", bold=True)
    f.text(cx - 10, 26, "the axis", "active", 14, "end", bold=True)
    return f


@figure("lab18-circles")
def _():
    f = Fig(292, 262, "Two circles in the plane of w that both begin at 0. The small one reaches to 0.5, the large one to 2. The point 1 on the axis lies outside the small circle and inside the large one, exactly in its middle.")
    cx, cy, s = 40, 128, 108
    f.line(8, cy, 286, cy, "muted", 1.2)
    f.line(cx, 10, cx, 246, "muted", 1.2)
    for b, colour in ((0.5, "path"), (2, "warn")):
        w = lambda y, b=b: b / complex(1, y)  # noqa: E731
        run = [w(math.tan(math.pi / 2 * k / 80)) for k in range(80)] + [0j]
        f.poly([(cx + s * z.real, cy - s * z.imag) for z in run], colour, None, 3.2)
        f.poly([(cx + s * z.real, cy + s * z.imag) for z in run], colour, None, 2, dash=True)
        _march(f, [(cx + s * z.real, cy - s * z.imag) for z in run], colour, 3.2, 0.4, 11)
    f.dot(cx + s, cy, "ink", 5.5)
    f.text(cx + s, cy - 12, "1", "ink", 17, bold=True)
    f.text(cx + 17, cy + 47, "B = ½α", "path", 13.5, "start")
    f.text(cx + 1.02 * s, cy + 82, "B = 2α", "warn", 14, bold=True)
    f.text(cx - 9, cy + 17, "0", "muted", 13)
    f.text(cx + 2 * s + 7, cy - 8, "2", "muted", 13, "start")
    return f


@figure("lab18-stages")
def _():
    f = Fig(292, 236, "Three curves that all begin at minus 5 and run over the top to 0. With two stages the curve comes to 0 along the positive axis without crossing it. With three stages it crosses the axis at 0.6, before the point 1. With four stages it crosses at 1.25, beyond the point 1.")
    ax = _Open(f, (10, 14, 272, 208), (-5.3, 2.5), (-1.3, 4.66))
    f.line(ax.X(-5.3), ax.Y(0), ax.X(2.5), ax.Y(0), "muted", 1.2)
    f.line(ax.X(0), ax.Y(-1.3), ax.X(0), ax.Y(4.66), "muted", 1.2)
    for m, colour in ((2, "done"), (3, "path"), (4, "warn")):
        run = [-5 / (1 + 1j * math.tan(math.pi / 2 * k / 240)) ** m for k in range(240)] + [0j]
        pts = [(ax.X(z.real), ax.Y(z.imag)) for z in run]
        f.poly(pts, colour, None, 3)
        _march(f, pts, colour, 3, 0.45, 10)
    f.dot(ax.X(1), ax.Y(0), "ink", 5)
    f.text(ax.X(1) + 3, ax.Y(0) + 20, "1", "ink", 16, bold=True)
    f.text(ax.X(-5.2), ax.Y(0) + 18, "−5", "muted", 13, "start")
    f.text(ax.X(0.3), ax.Y(1.05), "2", "done", 16, bold=True)
    f.text(ax.X(0.93), ax.Y(1.05), "3", "path", 16, bold=True)
    f.text(ax.X(2.0), ax.Y(1.05), "4", "warn", 16, bold=True)
    return f


@figure("lab18-pocket")
def _():
    f = Fig(292, 244, "The same curve three times, for the strengths 10, 100 and 200. To the right goes the size on a squeezed scale from 0.03 to 100, upwards the angle from minus 8 to 30 degrees. Each curve comes down from the right, dips below the line of angle 0 and rises again to the left. The point of size 1 and angle 0 lies to the right of both crossings for strength 10, between the two for 100, and to the left of both for 200.")
    lo, hi = math.log10(0.03), math.log10(100)
    ax = _Open(f, (40, 14, 230, 168), (lo, hi), (-8, 30))
    for v in (0, 10, 20, 30):
        f.line(ax.X(lo), ax.Y(v), ax.X(hi), ax.Y(v), "ink" if v == 0 else "muted", 1.6 if v == 0 else 0.8)
        f.text(ax.X(lo) - 6, ax.Y(v) + 4, f"{v}°", "muted", 13, "end")
    for v in (0.1, 1, 10, 100):
        f.line(ax.X(math.log10(v)), ax.Y(-8), ax.X(math.log10(v)), ax.Y(30), "muted", 0.8)
        f.text(ax.X(math.log10(v)), ax.Y(-8) + 18, str(v), "muted", 13)
    f.text(ax.X((lo + hi) / 2), ax.Y(-8) + 38, "how much stronger it comes back", "muted", 13)
    for strength, colour in ((10, "done"), (100, "warn"), (200, "path")):
        pts = []
        for k in range(1201):
            z = 1j * 1.4 * (25 / 1.4) ** (k / 1200)
            w = -strength * (1 + z / 10) ** 2 / (1 + z) ** 3
            x, y = math.log10(abs(w)), math.degrees(cmath.phase(w))
            if lo <= x <= hi and -8 <= y <= 29.5:
                pts.append((ax.X(x), ax.Y(y)))
        f.poly(pts, colour, None, 3)
        _march(f, pts, colour, 3, 0.2, 10)
    f.dot(ax.X(0), ax.Y(0), "ink", 6)
    f.text(ax.X(math.log10(1.95)), ax.Y(25), "10", "done", 15, "start", bold=True)
    f.text(ax.X(math.log10(11.5)), ax.Y(25), "100", "warn", 15, "end", bold=True)
    f.text(ax.X(math.log10(35)), ax.Y(25), "200", "path", 15, "start", bold=True)
    return f


@figure("lab18-corridor")
def _():
    f = Fig(292, 236, "A curve in the plane of w that begins at 3. Without the small sluggishness it is a circle from 3 to 1.5 and the point 1 is outside. With it, a second circle of nearly the same size follows from 1.5 to 0, and the point 1 lies inside.")
    cx, cy, s = 22, 116, 82
    f.line(6, cy, 286, cy, "muted", 1.2)
    f.line(cx, 20, cx, 212, "muted", 1.2)
    w = lambda y, e: 3 * (1 + 1j * y) / ((1 + 2j * y) * (1 + 1j * e * y))  # noqa: E731
    ys = [10 ** (-3 + 8 * k / 400) for k in range(401)]
    slow = [w(y, 0.0004) for y in ys]
    f.poly([(cx + s * z.real, cy - s * z.imag) for z in slow], "warn", None, 5.5)
    f.poly([(cx + s * z.real, cy + s * z.imag) for z in slow], "warn", None, 2.2, dash=True)
    f.poly([(cx + s * z.real, cy - s * z.imag) for z in (w(y, 0) for y in ys)], "path", None, 2.4)
    f.dot(cx + s, cy, "ink", 5.5)
    f.text(cx + s, cy - 12, "1", "ink", 17, bold=True)
    f.text(cx + 3 * s + 7, cy - 8, "3", "muted", 13, "start")
    f.text(cx + 1.5 * s + 12, cy - 8, "1.5", "muted", 13, "start")
    f.text(cx + 2.25 * s, cy + 82, "without", "path", 14, bold=True)
    f.text(cx + 0.75 * s, cy + 82, "with it, further on", "warn", 14, bold=True)
    return f


@figure("lab18-mirror")
def _():
    f = Fig(340, 196, "Two pictures of a half-silvered mirror, drawn as a level line. One particle comes from the upper left, one from the lower left. On the left both go straight through. On the right both are thrown back. In both cases one leaves to the upper right and one to the lower right.")
    for k in range(2):
        cx, cy = 86 + 170 * k, 92
        f.line(cx - 56, cy, cx + 56, cy, "muted", 6)
        for side, colour in ((-1, "path"), (1, "warn")):
            f.line(cx - 66, cy + side * 62, cx - 4, cy + side * 5, colour, 3)
            out = -side if k == 0 else side
            _tip(f, cx + 4, cy + out * 5, cx + 66, cy + out * 62, colour, 3, 11)
            f.dot(cx - 66, cy + side * 62, colour, 5.5)
        f.text(cx, 184, ("both through: i/2", "both back: −i/2")[k], "ink", 14, bold=True)
    return f


@figure("lab18-rooks")
def _():
    f = Fig(340, 158, "Three boards of three by three cells with the deviations from 1. On the first a frame marks the cell with minus 0.2 in the upper right. On the second there is a further frame in the lower left. On the third there are three frames along the diagonal from the upper right to the lower left.")
    values = ((-0.1, 0, -0.2), (0, -0.1, -0.1), (-0.2, 0, 0))
    sets = (((0, 2),), ((0, 2), (2, 0)), ((0, 2), (1, 1), (2, 0)))
    words = ("−0.2", "+0.04", "−0.004")
    for b, rooks in enumerate(sets):
        x0 = 8 + 114 * b
        for r in range(3):
            for c in range(3):
                x, y = x0 + 32 * c, 12 + 32 * r
                f.rect(x, y, 32, 32, "muted", None, 1.2)
                if (r, c) in rooks:
                    f.rect(x + 1.5, y + 1.5, 29, 29, "warn", "warn", 2.8)
                v = values[r][c]
                f.text(x + 16, y + 21, "0" if v == 0 else f"−{-v}", "ink", 12.5)
        f.text(x0 + 48, 134, words[b], "warn", 15, bold=True)
        f.text(x0 + 48, 152, f"k = {b + 1}", "muted", 13)
    return f


@figure("lab18-zeros")
def _():
    f = Fig(292, 236, "The plane of z with the circle of radius 1 round 0. The road runs from 0 to 1 on the real axis. The zeros of the tables: for n = 2 at 1 plus and minus i, for n = 3 at 0.91 plus and minus 0.54i just outside the circle, for n = 4 at 0.89 plus and minus 0.37i just inside, and a further pair to the right.")
    cx, cy, s = 98, 118, 86
    f.line(6, cy, 286, cy, "muted", 1.2)
    f.circle(cx, cy, s, "ink", None, 2)
    f.line(cx, cy, cx + s, cy, "path", 4.5)
    f.dot(cx, cy, "path", 5)
    f.dot(cx + s, cy, "path", 5)
    f.text(cx, cy + 20, "0", "ink", 14)
    f.text(cx - 40, cy - 12, "|z| = 1", "muted", 13)
    for n, colour in ((2, "done"), (3, "active"), (4, "warn")):
        # an order with j things in place gives u^(n - j), u = 1 - z
        away = [1, 0]
        for k in range(2, n + 1):
            away.append((k - 1) * (away[-1] + away[-2]))
        whole = [math.comb(n, k) * away[k] for k in range(n + 1)]
        for u in _all_zeros(whole[::-1], 300):
            z = 1 - u
            if z.real < 2.15:
                f.dot(cx + s * z.real, cy - s * z.imag, colour, 5)
                if z.imag > 0 and abs(z - 1) < 1.05:
                    f.text(cx + s * z.real + 9, cy - s * z.imag + 5, str(n), colour, 14, "start", bold=True)
    return f


@figure("lab18-threshold")
def _():
    f = Fig(292, 262, "To the right the angle that goes in, upwards the angle that comes out, both from 0 to 1.2. A straight line shows where they are equal. The curve for 0.15 begins at 0.36, cuts the line at 0.40 and stays below it for a while. The curve for 0.195 touches the line at 0.76. The curve for 0.25 stays above the line.")
    ax = _Open(f, (36, 14, 212, 200), (0, 1.2), (0, 1.3))
    for v in (0, 0.4, 0.8, 1.2):
        f.line(ax.X(0), ax.Y(v), ax.X(1.2), ax.Y(v), "muted", 0.8)
        f.text(ax.X(0) - 6, ax.Y(v) + 4, str(v), "muted", 13, "end")
        f.text(ax.X(v), ax.Y(0) + 18, str(v), "muted", 13)
    f.text(ax.X(0.6), ax.Y(0) + 38, "angle that goes in", "muted", 13)
    f.line(ax.X(0), ax.Y(0), ax.X(1.2), ax.Y(1.2), "ink", 2)
    for d, colour, x, y in ((0.15, "done", 1.0, 0.5), (0.195, "path", 0.32, 0.65), (0.25, "warn", 0.2, 0.92)):
        pts = []
        for k in range(301):
            t = 1.2 * k / 300
            c = math.cos(t + 2 * math.asin(d))
            out = 2 * d / ((1 - d) * math.sqrt(c)) if c > 0 else 9
            if out <= 1.3:
                pts.append((ax.X(t), ax.Y(out)))
        f.poly(pts, colour, None, 3)
        f.text(ax.X(x), ax.Y(y), str(d), colour, 14, bold=True)
    f.dot(ax.X(0.7611), ax.Y(0.7611), "path", 5)
    f.text(ax.X(1.2) + 4, ax.Y(1.2) + 5, "equal", "ink", 13, "start")
    return f


@figure("lab18-fan")
def _():
    f = Fig(340, 214, "Four arrows that start at one point and lie in a fan of 70 degrees, with a level line through its middle. From each tip a dashed line goes straight to the middle line. The feet of these lines mark the shadows, and all shadows point to the right.")
    x0, y0 = 26, 108
    f.line(8, y0, 334, y0, "ink", 2)
    edge = math.radians(35)
    for side in (1, -1):
        f.line(x0, y0, x0 + 186 * math.cos(edge), y0 - side * 186 * math.sin(edge), "muted", 1.4, dash=True)
    for size, angle in ((158, 35), (228, 22), (258, -10), (142, -35)):
        a = math.radians(angle)
        x, y = x0 + size * math.cos(a), y0 - size * math.sin(a)
        f.line(x, y, x, y0, "warn", 1.8, dash=True)
        _tip(f, x0, y0, x, y, "path", 3.2, 11)
        f.dot(x, y0, "warn", 4.5)
    f.arc(x0, y0, 52, -35, 35, "active", 2.6)
    f.text(x0 + 66, y0 - 9, "α", "active", 17, bold=True)
    f.text(334, y0 - 10, "middle line", "ink", 14, "end")
    f.text(204, 206, "feet of the shadows", "warn", 14, "start")
    return f


@figure("lab18-walk")
def _():
    f = Fig(292, 262, "The way of g, with distances from 0 true up to 1 and squeezed beyond. It starts at 1 on the right, passes just above 0, runs left and down in a growing bow and comes to 233 on the right. The second half of the way is the mirror image. Together the way goes round 0 twice.")
    cx, cy, s = 140, 131, 36

    def put(v):
        r = abs(v)
        q = r if r <= 1 else 1 + math.log10(r)
        return cx + s * q * v.real / r, cy - s * q * v.imag / r

    g = lambda z: 24 - 72 * z + 84 * z**2 - 44 * z**3 + 9 * z**4  # noqa: E731
    run = [g(cmath.exp(1j * math.pi * k / 720)) for k in range(721)]
    f.line(6, cy, 286, cy, "muted", 1.2)
    f.line(cx, 6, cx, 256, "muted", 1.2)
    f.circle(cx, cy, s, "muted", None, 1.2, True)
    first = [put(v) for v in run]
    f.poly(first, "path", None, 3.2)
    f.poly([put(v.conjugate()) for v in run], "active", None, 2.2, dash=True)
    for m in (0.3, 0.55, 0.8):
        _march(f, first, "path", 3.2, m, 11)
    f.dot(cx, cy, "warn", 5.5)
    f.dot(cx + s, cy, "ink", 4.5)
    f.text(cx + s + 6, cy + 17, "1", "ink", 14, "start")
    f.text(put(233)[0] - 7, cy - 9, "233", "ink", 14, "end")
    f.text(cx - 8, cy + 17, "0", "warn", 15, "end", bold=True)
    return f
