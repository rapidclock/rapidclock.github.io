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
