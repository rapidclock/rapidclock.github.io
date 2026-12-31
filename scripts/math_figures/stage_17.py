"""Figures of Stage 17, Fourier analysis."""

from __future__ import annotations

import cmath
import math

from . import Fig, figure
from .stage_12 import _Open
from .stage_13 import _curve
from .stage_15 import _tip


# -- 17.1 building a function from waves --------------------------------------


def _odd(x, n):
    """sin x + sin 3x / 3 + ... with n waves."""
    return sum(math.sin((2 * k - 1) * x) / (2 * k - 1) for k in range(1, n + 1))


def _box(x):
    """The square wave of height 1."""
    return 1.0 if math.sin(x) > 1e-9 else -1.0 if math.sin(x) < -1e-9 else 0.0


def _square(ax, x0, x1, colour, width=2.2, height=1.0, dash=False):
    """The square wave with its upright walls, from x0 to x1 in radians."""
    turns = [k * math.pi for k in range(math.ceil(x0 / math.pi - 1e-9), math.floor(x1 / math.pi + 1e-9) + 1)]
    places = [x0] + [t for t in turns if x0 + 1e-9 < t < x1 - 1e-9] + [x1]
    points = []
    for a, b in zip(places, places[1:]):
        y = height * _box((a + b) / 2)
        points += [(ax.X(a), ax.Y(y)), (ax.X(b), ax.Y(y))]
    ax.f.poly(points, colour, None, width, dash=dash)


@figure("cw-boxes")
def _():
    f = Fig(560, 262, "Two curves of the voltage over 40 milliseconds. Above, the wall socket: a smooth wave between 325 and minus 325. Below, the cheap box: 230 volts for 10 milliseconds, then minus 230 volts for 10 milliseconds, and so on.")
    for y, name, colour in ((8, "wall socket", "path"), (134, "cheap box", "active")):
        ax = _Open(f, (64, y, 480, 112), (0, 40), (-360, 360))
        f.line(ax.X(0), ax.Y(0), ax.X(40), ax.Y(0), "muted", 1.3)
        top = 325 if colour == "path" else 230
        for v in (top, -top):
            f.line(ax.X(0), ax.Y(v), ax.X(40), ax.Y(v), "muted", 1, dash=True)
            f.text(56, ax.Y(v), f"{v} V".replace("-", "−"), "ink", 13, "end")
        if colour == "path":
            _curve(ax, lambda t: 325 * math.sin(math.pi * t / 10), 0, 40, colour, 2.8, 300)
        else:
            f.poly([(ax.X(10 * k + d), ax.Y(230 * (-1) ** k)) for k in range(4) for d in (0, 10)], colour, None, 2.8)
        f.text(ax.X(10.7), ax.Y(top) + 19, name, colour, 14, "start", bold=True)
    for t in (0, 10, 20, 30, 40):
        f.text(64 + 12 * t, 254, f"{t} ms" if t else "0", "ink", 13, "end" if t == 40 else "middle")
    return f


@figure("cw-fits")
def _():
    f = Fig(560, 286, "Four waves over one period of 20 milliseconds and the beginning of the next. The first makes one swing in a period, the second two, the third three. The last makes one and a half swings, so it does not begin again when the next period begins.")
    rows = ((1, "1 swing", "path"), (2, "2 swings", "path"), (3, "3 swings", "path"), (1.5, "1½ swings", "warn"))
    for i, (n, name, colour) in enumerate(rows):
        ax = _Open(f, (104, 6 + 64 * i, 440, 56), (0, 2), (-1.15, 1.15))
        f.line(ax.X(0), ax.Y(0), ax.X(2), ax.Y(0), "muted", 1.2)
        _curve(ax, lambda t, n=n: math.sin(2 * math.pi * n * t), 0, 1, colour, 2.8, 200)
        if n == 1.5:
            _curve(ax, lambda t: math.sin(2 * math.pi * 1.5 * (t - 1)), 1, 2, colour, 2.8, 200)
        else:
            _curve(ax, lambda t, n=n: math.sin(2 * math.pi * n * t), 1, 2, colour, 2.8, 200)
        f.text(94, ax.Y(0), name, colour, 14, "end", bold=True)
    for t, s in ((0, "0"), (1, "20 ms"), (2, "40 ms")):
        f.line(104 + 220 * t, 6, 104 + 220 * t, 258, "muted", 1.2, dash=True)
        f.text(104 + 220 * t, 274, s, "ink", 13, "middle" if t < 2 else "end")
    return f


@figure("cw-adding")
def _():
    f = Fig(560, 330, "Four pictures. One wave alone is a single hill. Two waves together have a flat top with a dent. Three have a flatter top with two dents. Ten waves together look nearly like a box, with a small horn at each edge.")
    for i, n in enumerate((1, 2, 3, 10)):
        ax = _Open(f, (10 + 280 * (i % 2), 6 + 164 * (i // 2), 258, 128), (0, 2 * math.pi), (-1.05, 1.05))
        f.line(ax.X(0), ax.Y(0), ax.X(2 * math.pi), ax.Y(0), "muted", 1.2)
        _square(ax, 0, 2 * math.pi, "muted", 1.6, math.pi / 4)
        if n < 10:
            _curve(ax, lambda x, n=n: math.sin((2 * n - 1) * x) / (2 * n - 1), 0, 2 * math.pi, "compare", 1.6, 300)
        _curve(ax, lambda x, n=n: _odd(x, n), 0, 2 * math.pi, "active", 2.8, 500)
        f.text(ax.X(math.pi), ax.Y(-1.05) + 16, ("1 wave", "2 waves", "3 waves", "", "", "", "", "", "", "10 waves")[n - 1], "ink", 14, bold=True)
    return f


@figure("cw-bars")
def _():
    f = Fig(560, 246, "Two rows of bars for the waves at 50, 150, 250, 350 and 450 hertz. On the left their sizes: 293, 98, 59, 42 and 33 volts. On the right their shares of the heat: 81, 9, 3, 1.7 and 1 per cent.")
    for x0, title, values, top, fmt in ((14, "size in volts", [230 * 4 / math.pi / n for n in (1, 3, 5, 7, 9)], 293, "{:.0f}"), (300, "share of the heat, %", [800 / math.pi**2 / n / n for n in (1, 3, 5, 7, 9)], 81.1, "{:.0f}")):
        f.text(x0 + 122, 14, title, "ink", 14, bold=True)
        f.line(x0, 208, x0 + 246, 208, "ink", 1.4)
        for k, v in enumerate(values):
            h = 156 * v / top
            x = x0 + 8 + 48 * k
            f.rect(x, 208 - h, 34, h, "active" if k == 0 else "path", "active" if k == 0 else "path", 1.6)
            said = fmt.format(v) if v > 1.9 or top > 100 else ("1.7" if k == 3 else "1.0")
            f.text(x + 17, 208 - h - 11, said, "ink", 13)
            f.text(x + 17, 222, str(50 + 100 * k), "ink", 13)
        f.text(x0 + 122, 239, "hertz", "muted", 13)
    return f


@figure("cw-mirror")
def _():
    f = Fig(560, 178, "Three curves over one period on each side of the middle. The first turns upside down when it is mirrored at the middle. The second looks the same in the mirror. In the third, the second half of each period is the first half upside down.")
    shapes = (
        ("only sines", lambda x: math.sin(x) + 0.5 * math.sin(2 * x), "f(−x) = −f(x)"),
        ("only cosines", lambda x: 0.75 * math.cos(x) + 0.45 * math.cos(2 * x), "f(−x) = f(x)"),
        ("only odd ones", lambda x: math.sin(x + 0.5) + 0.35 * math.sin(3 * x - 0.6), "f(x + π) = −f(x)"),
    )
    for i, (name, fn, rule) in enumerate(shapes):
        ax = _Open(f, (8 + 186 * i, 26, 172, 112), (-math.pi, math.pi), (-1.4, 1.4))
        f.line(ax.X(-math.pi), ax.Y(0), ax.X(math.pi), ax.Y(0), "muted", 1.2)
        f.line(ax.X(0), ax.Y(-1.4), ax.X(0), ax.Y(1.4), "muted", 1.2)
        _curve(ax, fn, -math.pi, 0, "path", 2.8, 120)
        _curve(ax, fn, 0, math.pi, "active", 2.8, 120)
        f.text(ax.X(0), 13, name, "ink", 14, bold=True)
        f.text(ax.X(0), 156, rule, "ink", 14)
    return f


@figure("cw-corners")
def _():
    f = Fig(560, 316, "Three shapes, one above the other, each the running total of the one above it. The first jumps, the second has corners, the third is made of arcs and looks like a wave. Beside each stand the sizes of its waves: they fall slowly for the first, quickly for the second and very quickly for the third.")

    def saw(x):
        x = (x + math.pi / 2) % (2 * math.pi)
        return 1 - 2 * x / math.pi if x < math.pi else -3 + 2 * x / math.pi

    arc = lambda x: (lambda u: 4 * u * (math.pi - u) / math.pi**2 if u >= 0 else 4 * u * (math.pi + u) / math.pi**2)((x + math.pi) % (2 * math.pi) - math.pi)  # noqa: E731
    for i, (name, power) in enumerate((("a jump", 1), ("a corner", 2), ("only a change in the bend", 3))):
        ax = _Open(f, (10, 26 + 102 * i, 290, 66), (0, 4 * math.pi), (-1.1, 1.1))
        f.line(ax.X(0), ax.Y(0), ax.X(4 * math.pi), ax.Y(0), "muted", 1.2)
        if power == 1:
            _square(ax, 0, 4 * math.pi, "active", 2.8)
        elif power == 2:
            f.poly([(ax.X(t * math.pi), ax.Y(v)) for t, v in ((0, -1), (1, 1), (2, -1), (3, 1), (4, -1))], "active", None, 2.8)
        else:
            _curve(ax, lambda x: arc(x + math.pi), 0, 4 * math.pi, "active", 2.8, 400)
        f.text(10, 14 + 102 * i, name, "ink", 14, "start", bold=True)
        f.line(330, 92 + 102 * i, 550, 92 + 102 * i, "ink", 1.2)
        for k, n in enumerate((1, 3, 5, 7, 9)):
            h = 60 / n**power
            f.rect(338 + 42 * k, 92 + 102 * i - h, 22, max(h, 0.8), "path", "path", 1.4)
        f.text(500, 38 + 102 * i, ("1/n", "1/n²", "1/n³")[i], "path", 16, bold=True)
    return f


@figure("cw-horns")
def _():
    f = Fig(560, 250, "The place directly after a jump, magnified. The sums of 5, 20 and 80 waves all shoot up to the same height, 1.18, and swing down to 1. With more waves the horn is narrower and nearer to the jump, but not lower.")
    ax = _Open(f, (52, 14, 494, 200), (0, 0.8), (0, 1.3))
    f.line(ax.X(0), ax.Y(0), ax.X(0.8), ax.Y(0), "ink", 1.4)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(1.3), "ink", 1.4)
    f.line(ax.X(0), ax.Y(1), ax.X(0.8), ax.Y(1), "muted", 1.6)
    f.line(ax.X(0), ax.Y(1.179), ax.X(0.8), ax.Y(1.179), "warn", 1.6, dash=True)
    for n, colour in ((5, "compare"), (20, "path"), (80, "active")):
        _curve(ax, lambda x, n=n: 4 / math.pi * _odd(x, n), 0, 0.8, colour, 2.4, 900)
    for v in (0, 1):
        f.text(44, ax.Y(v), str(v), "ink", 13, "end")
    f.text(44, ax.Y(1.179), "1.18", "warn", 13, "end")
    for x, n, colour, y in ((0.36, 5, "compare", 0.72), (0.145, 20, "path", 0.42), (0.045, 80, "active", 0.16)):
        f.text(ax.X(x), ax.Y(y), f"{n} waves", colour, 14, "start", bold=True)
    f.text(ax.X(0), 230, "the jump", "ink", 13, "start")
    return f


@figure("cw-pause")
def _():
    f = Fig(560, 330, "Three curves one above the other over one period. Two square waves, one moved to the left by 30 degrees and one to the right by 30 degrees. Half of their sum: it is 1 where both are 1, minus 1 where both are minus 1, and 0 in between.")
    d = math.pi / 6
    rows = ((-d, "earlier", "compare"), (d, "later", "path"))
    for i, (s, name, colour) in enumerate(rows):
        ax = _Open(f, (92, 8 + 88 * i, 456, 70), (-d, 2 * math.pi + d), (-1.15, 1.15))
        f.line(ax.X(-d), ax.Y(0), ax.X(2 * math.pi + d), ax.Y(0), "muted", 1.2)
        places = [-d] + [x for x in (s, s + math.pi, s + 2 * math.pi) if -d + 1e-9 < x < 2 * math.pi + d - 1e-9] + [2 * math.pi + d]
        points = []
        for a, b in zip(places, places[1:]):
            y = _box((a + b) / 2 - s)
            points += [(ax.X(a), ax.Y(y)), (ax.X(b), ax.Y(y))]
        f.poly(points, colour, None, 2.8)
        f.text(82, ax.Y(0), name, colour, 14, "end", bold=True)
    ax = _Open(f, (92, 192, 456, 96), (-d, 2 * math.pi + d), (-1.15, 1.15))
    f.line(ax.X(-d), ax.Y(0), ax.X(2 * math.pi + d), ax.Y(0), "muted", 1.2)
    marks = [(-d, 0), (d, 1), (math.pi - d, 0), (math.pi + d, -1), (2 * math.pi - d, 0), (2 * math.pi + d, 0)]
    points = []
    for (a, y), (b, _y) in zip(marks, marks[1:]):
        points += [(ax.X(a), ax.Y(y)), (ax.X(b), ax.Y(y))]
    f.poly(points, "active", None, 3.2)
    f.text(82, ax.Y(0) - 9, "half of", "active", 14, "end", bold=True)
    f.text(82, ax.Y(0) + 9, "the sum", "active", 14, "end", bold=True)
    for deg in (0, 30, 150, 180, 210, 330, 360):
        x = ax.X(math.radians(deg))
        f.line(x, 8, x, 288, "muted", 1, dash=True)
        if deg not in (180, 360):
            f.text(x, 304, f"{deg}°", "ink", 13)
    return f


@figure("cw-rect")
def _():
    f = Fig(560, 250, "Above, the wave of the wall socket, and dashed the square wave that has the same sign. Below, their product: a row of equal hills, all above the line, twice as many as before. A level line shows their mean.")
    ax = _Open(f, (14, 6, 532, 104), (0, 4 * math.pi), (-1.15, 1.15))
    f.line(ax.X(0), ax.Y(0), ax.X(4 * math.pi), ax.Y(0), "muted", 1.2)
    _square(ax, 0, 4 * math.pi, "compare", 1.8, dash=True)
    _curve(ax, math.sin, 0, 4 * math.pi, "path", 2.8, 300)
    ax = _Open(f, (14, 130, 532, 90), (0, 4 * math.pi), (0, 1.1))
    f.line(ax.X(0), ax.Y(0), ax.X(4 * math.pi), ax.Y(0), "muted", 1.2)
    f.line(ax.X(0), ax.Y(2 / math.pi), ax.X(4 * math.pi), ax.Y(2 / math.pi), "ink", 1.6, dash=True)
    _curve(ax, lambda x: abs(math.sin(x)), 0, 4 * math.pi, "active", 2.8, 400)
    for t in (0, 10, 20, 30, 40):
        f.text(ax.X(t * math.pi / 10), 236, f"{t} ms" if t else "0", "ink", 13, "start" if t == 0 else "end" if t == 40 else "middle")
    return f


@figure("cw-clip")
def _():
    f = Fig(560, 238, "Two curves. The first is a square wave that just touches the upper and the lower limit. The second is what is left when only the waves of 3, 9 and 15 kilohertz are kept: it swings beyond both limits.")
    for i, name in enumerate(("before: exactly full", "after: waves taken away")):
        ax = _Open(f, (10 + 280 * i, 28, 260, 176), (0, 2 * math.pi), (-1.4, 1.4))
        for v in (1, -1):
            f.line(ax.X(0), ax.Y(v), ax.X(2 * math.pi), ax.Y(v), "warn", 1.8, dash=True)
        f.line(ax.X(0), ax.Y(0), ax.X(2 * math.pi), ax.Y(0), "muted", 1.2)
        if i == 0:
            _square(ax, 0, 2 * math.pi, "path", 2.8)
        else:
            _curve(ax, lambda x: 4 / math.pi * _odd(x, 3), 0, 2 * math.pi, "active", 2.8, 300)
        f.text(ax.X(math.pi), 14, name, "ink", 14, bold=True)
    f.text(280, 224, "dashed: the largest number that the file can hold", "warn", 13)
    return f


@figure("cw-match")
def _():
    f = Fig(560, 330, "Four curves over two periods, called A to D. A is a row of narrow equal hills above a level line. B is a slanted line that falls and jumps up again. C is a staircase that goes up and comes down, and then does the same below the line. D is a triangle wave that begins at its highest point.")

    def saw(x):
        return 1 - (x % (2 * math.pi)) / math.pi

    stairs = [0.5, 1, 0.5, -0.5, -1, -0.5]
    for i, name in enumerate("ABCD"):
        ax = _Open(f, (20 + 284 * (i % 2), 22 + 164 * (i // 2), 246, 116), (0, 4 * math.pi), (-1.15, 1.15))
        f.line(ax.X(0), ax.Y(0), ax.X(4 * math.pi), ax.Y(0), "muted", 1.2)
        for k in range(3):
            f.line(ax.X(2 * math.pi * k), ax.Y(-1.15), ax.X(2 * math.pi * k), ax.Y(1.15), "muted", 1, dash=True)
        if name == "A":
            _curve(ax, lambda x: math.exp(-3 * (1 - math.cos(x))), 0, 4 * math.pi, "path", 2.8, 300)
        elif name == "B":
            f.poly([(ax.X(x), ax.Y(y)) for x, y in ((0, 1), (2 * math.pi, -1), (2 * math.pi, 1), (4 * math.pi, -1))], "path", None, 2.8)
        elif name == "C":
            points = []
            for k in range(12):
                y = stairs[k % 6]
                points += [(ax.X(k * math.pi / 3), ax.Y(y)), (ax.X((k + 1) * math.pi / 3), ax.Y(y))]
            f.poly(points, "path", None, 2.8)
        else:
            f.poly([(ax.X(k * math.pi), ax.Y((-1) ** k)) for k in range(5)], "path", None, 2.8)
        f.text(ax.X(0) - 10, ax.Y(1.0), name, "ink", 16, bold=True)
    return f


@figure("cw-train")
def _():
    f = Fig(560, 214, "Lines at frequencies along an axis from 0 to 100 hertz. Eleven short lines of nearly equal height stand at equal distances of 8.65 hertz. Two taller lines stand at 41.7 and 83.3 hertz, and one at 48 hertz.")
    ax = _Open(f, (24, 14, 512, 160), (0, 102), (0, 1))
    f.line(ax.X(0), ax.Y(0), ax.X(102), ax.Y(0), "ink", 1.6)
    for k in range(1, 12):
        x = ax.X(8.65 * k)
        f.line(x, ax.Y(0), x, ax.Y(0.42), "path", 4)
    for v, h in ((41.67, 0.86), (83.33, 0.6)):
        f.line(ax.X(v), ax.Y(0), ax.X(v), ax.Y(h), "active", 4)
        f.text(ax.X(v) - 7, ax.Y(h) + 4, f"{v:.1f}", "active", 13, "end", bold=True)
    f.line(ax.X(48), ax.Y(0), ax.X(48), ax.Y(0.7), "compare", 4)
    f.text(ax.X(48) + 7, ax.Y(0.7) + 4, "48.0", "compare", 13, "start", bold=True)
    for v in range(0, 101, 20):
        f.text(ax.X(v), 190, str(v), "ink", 13)
    f.text(ax.X(8.65), ax.Y(0.42) - 11, "8.65", "path", 13, bold=True)
    f.text(ax.X(17.3) - 2, ax.Y(0.42) - 11, "17.3", "path", 13, "start", bold=True)
    f.text(280, 206, "hertz", "muted", 13)
    return f


@figure("cw-phases")
def _():
    f = Fig(560, 236, "Two pictures with three waves each. On the left the three waves of 50 hertz are a third of a turn apart, and at each moment they add up to zero. On the right the three waves of 150 hertz lie exactly on top of each other, so they add up to three times one of them.")
    for i, name in enumerate(("50 hertz: the sum is 0", "150 hertz: the sum is three times as big")):
        ax = _Open(f, (8 + 284 * i, 30, 262, 196), (0, 2 * math.pi), (-3.1, 3.1))
        f.line(ax.X(0), ax.Y(0), ax.X(2 * math.pi), ax.Y(0), "muted", 1.2)
        n = 1 if i == 0 else 3
        for k, (colour, width) in enumerate((("path", 6.5), ("compare", 4.2), ("new", 1.8)) if i else (("path", 2.4), ("compare", 2.4), ("new", 2.4))):
            _curve(ax, lambda x, k=k, n=n: math.sin(n * (x - 2 * math.pi * k / 3)), 0, 2 * math.pi, colour, width, 200)
        if i:
            _curve(ax, lambda x: 3 * math.sin(3 * x), 0, 2 * math.pi, "active", 3, 300)
        else:
            f.line(ax.X(0), ax.Y(0), ax.X(2 * math.pi), ax.Y(0), "active", 3)
        f.text(ax.X(math.pi), 14, name, "ink", 13.5, bold=True)
    return f


@figure("cw-stairs")
def _():
    f = Fig(292, 170, "A staircase that climbs to 1 at 12 degrees, to 2 at 48 degrees, stays there until 132 degrees, and goes down again in the same way. A sine wave runs through the middle of its steps.")
    ax = _Open(f, (26, 10, 258, 130), (0, 360), (-2.3, 2.3))
    f.line(ax.X(0), ax.Y(0), ax.X(360), ax.Y(0), "muted", 1.2)
    marks = [(0, 0), (12, 1), (48, 2), (132, 1), (168, 0), (192, -1), (228, -2), (312, -1), (348, 0), (360, 0)]
    points = []
    for (a, y), (b, _y) in zip(marks, marks[1:]):
        points += [(ax.X(a), ax.Y(y)), (ax.X(b), ax.Y(y))]
    f.poly(points, "active", None, 2.8)
    _curve(ax, lambda x: 2.097 * math.sin(math.radians(x)), 0, 360, "path", 1.8, 200)
    for deg in (0, 90, 180, 270, 360):
        f.text(ax.X(deg), 156, f"{deg}°", "ink", 12.5, "start" if deg == 0 else "end" if deg == 360 else "middle")
    for v in (2, 1, -1, -2):
        f.text(20, ax.Y(v), str(v).replace("-", "−"), "ink", 12.5, "end")
    return f


@figure("cw-gibbs")
def _():
    f = Fig(560, 292, "Two zigzags. On the left the one that Gibbs drew first: slanted lines joined by upright walls that reach from minus pi to pi. On the right the one that Gibbs drew in the second letter: the walls reach beyond the slanted lines at both ends, and a sum of 30 waves lies on them.")
    for i, name in enumerate(("December 1898", "April 1899")):
        ax = _Open(f, (10 + 284 * i, 28, 256, 240), (0, 2 * math.pi), (-4.2, 4.2))
        f.line(ax.X(0), ax.Y(0), ax.X(2 * math.pi), ax.Y(0), "muted", 1.2)
        long = math.pi if i == 0 else 3.704
        if i:
            _curve(ax, lambda x: 2 * sum((-1) ** (k + 1) * math.sin(k * x) / k for k in range(1, 31)), 0, 2 * math.pi, "path", 1.6, 900)
        ax.seg(0, 0, math.pi, math.pi, "active", 2.8)
        ax.seg(math.pi, long, math.pi, -long, "active", 2.8)
        ax.seg(math.pi, -math.pi, 2 * math.pi, 0, "active", 2.8)
        for v in (math.pi, -math.pi):
            f.line(ax.X(0), ax.Y(v), ax.X(2 * math.pi), ax.Y(v), "muted", 1, dash=True)
        f.text(ax.X(math.pi), 14, name, "ink", 14, bold=True)
        f.text(ax.X(0.15), ax.Y(math.pi) - 9, "π", "ink", 14, "start")
        f.text(ax.X(0.15), ax.Y(-math.pi) + 11, "−π", "ink", 14, "start")
        f.text(ax.X(math.pi) + 6, ax.Y(0) - 9, "π", "ink", 14, "start")
    return f


@figure("cw-soft")
def _():
    f = Fig(292, 176, "The first half of the square wave with a sum of ten waves, which has a horn at each edge, and with the same ten waves faded out, which has round shoulders and never goes above 1.")
    ax = _Open(f, (26, 8, 258, 136), (0, math.pi), (0, 1.25))
    f.line(ax.X(0), ax.Y(0), ax.X(math.pi), ax.Y(0), "ink", 1.3)
    f.line(ax.X(0), ax.Y(1), ax.X(math.pi), ax.Y(1), "muted", 1.6, dash=True)
    _curve(ax, lambda x: 4 / math.pi * _odd(x, 10), 0, math.pi, "path", 1.8, 500)
    _curve(ax, lambda x: 4 / math.pi * sum((1 - (2 * k - 1) / 20) * math.sin((2 * k - 1) * x) / (2 * k - 1) for k in range(1, 11)), 0, math.pi, "active", 3, 300)
    f.text(20, ax.Y(1), "1", "ink", 13, "end")
    f.text(20, ax.Y(0), "0", "ink", 13, "end")
    f.text(ax.X(math.pi / 2), ax.Y(0.5), "ten waves", "path", 13.5, bold=True)
    f.text(ax.X(math.pi / 2), ax.Y(0.5) + 20, "ten waves, faded out", "active", 13.5, bold=True)
    f.text(ax.X(0), 160, "0°", "ink", 12.5, "start")
    f.text(ax.X(math.pi), 160, "180°", "ink", 12.5, "end")
    return f


@figure("cw-spike")
def _():
    f = Fig(292, 186, "The square wave, and the sum of the same waves as cosines. The second has a high thin spike at 0 and a deep thin one at 180 degrees, and it is near zero in between.")
    ax = _Open(f, (10, 8, 272, 150), (-90, 270), (-2.9, 2.9))
    f.line(ax.X(-90), ax.Y(0), ax.X(270), ax.Y(0), "muted", 1.2)
    f.poly([(ax.X(x), ax.Y(y)) for x, y in ((-90, -1), (0, -1), (0, 1), (180, 1), (180, -1), (270, -1))], "path", None, 2.2)
    fn = lambda d: 4 / math.pi * sum(math.cos((2 * k - 1) * math.radians(d)) / (2 * k - 1) for k in range(1, 16))  # noqa: E731
    _curve(ax, fn, -90, 270, "active", 2.4, 900)
    f.text(ax.X(90), ax.Y(1) - 11, "as sines", "path", 13.5, bold=True)
    f.text(ax.X(16), ax.Y(2.55), "as cosines", "active", 13.5, "start", bold=True)
    for d in (0, 180):
        f.text(ax.X(d), 174, f"{d}°", "ink", 12.5)
    return f
