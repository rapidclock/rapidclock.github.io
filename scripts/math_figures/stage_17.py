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


# -- 17.2 finding the coefficients --------------------------------------------


def _shape(h, dh, cx, cy, turn=0.0, count=180):
    """The outline of a convex shape from its distances h(angle) of the tangents. The picture's y points down."""
    points = []
    for k in range(count):
        t = 2 * math.pi * k / count
        a, b = h(t - turn), dh(t - turn)
        points.append((cx + a * math.cos(t) - b * math.sin(t), cy - a * math.sin(t) - b * math.cos(t)))
    return points


def _lobed(n, size, height):
    """h and its slope for a round thing with n lobes."""
    return (lambda t: size + height * math.cos(n * t)), (lambda t: -n * height * math.sin(n * t))


_GAUGE = (63, 43, -31, -39, 8, -1, -49, -29, 40, 45, -1, 11)


def _shaft(t):
    """The readings of the gauge as a sum of waves, t in radians."""
    return 5 + 24 * math.cos(t) - 18 * math.sin(t) + 2 * math.cos(2 * t) + math.sin(2 * t) + 32 * math.cos(3 * t) + 24 * math.sin(3 * t)


@figure("cf-shaft")
def _():
    f = Fig(560, 236, "Three pictures of the same shaft seen from the end. It has three soft lobes. In the first two it lies between the jaws of a caliper, turned by different angles, and touches both jaws each time. In the third it sits in a round hole, and its three lobes stick out over the rim.")
    h, dh = _lobed(3, 66, 5.5)
    for i, turn in enumerate((0.0, math.radians(48))):
        cx = 92 + 186 * i
        for side in (-1, 1):
            x = cx + side * 66
            f.line(x, 44, x, 196, "ink", 3.4)
        f.line(cx - 66, 44, cx + 66, 44, "ink", 3.4)
        mid = cx - (h(-turn) - h(math.pi - turn)) / 2
        f.poly(_shape(h, dh, mid, 118, turn), "path", "path", 2.4, closed=True)
        f.dot(mid + 48 * math.cos(turn), 118 - 48 * math.sin(turn), "path", 4)
        f.text(cx, 26, "40.00", "ink", 15, bold=True)
    f.circle(464, 118, 68, "ink", None, 2.6)
    f.poly(_shape(h, dh, 464, 118, math.radians(20)), "warn", None, 2.6, closed=True)
    f.text(464, 26, "a hole of 40.05", "ink", 15, bold=True)
    f.text(185, 222, "every direction says the same", "ink", 14)
    f.text(464, 222, "and it does not go in", "ink", 14)
    return f


@figure("cf-lobes")
def _():
    f = Fig(560, 166, "Five round shapes, each with a dashed circle behind it. For n = 0 the shape is a larger circle. For n = 1 it is the same circle, but moved to the side. For n = 2 it is an oval, for n = 3 it has three lobes, for n = 5 five.")
    rows = ((0, "the size"), (1, "moved"), (2, "oval"), (3, "3 lobes"), (5, "5 lobes"))
    for i, (n, name) in enumerate(rows):
        cx, cy = 58 + 111 * i, 72
        f.circle(cx, cy, 40, "muted", None, 1.4, dash=True)
        a = 6 if n < 3 else 4.5 if n == 3 else 3
        f.poly([(cx + (40 + a * math.cos(n * t)) * math.cos(t), cy - (40 + a * math.cos(n * t)) * math.sin(t)) for t in [math.radians(3 * k) for k in range(120)]], "active", None, 2.6, closed=True)
        f.text(cx, cy, f"n = {n}", "ink", 14, bold=True)
        f.text(cx, 146, name, "ink", 14)
    return f


@figure("cf-readings")
def _():
    f = Fig(560, 236, "Twelve readings of the gauge, one every 30 degrees, between plus 63 and minus 49. A curve runs through them. It has three hills of different height in one full turn.")
    ax = _Open(f, (56, 12, 490, 186), (0, 360), (-60, 72))
    for v in (60, 30, -30, -60):
        f.line(ax.X(0), ax.Y(v), ax.X(360), ax.Y(v), "muted", 1, dash=True)
    for v in (60, 30, 0, -30, -60):
        f.text(48, ax.Y(v), str(v).replace("-", "−"), "ink", 13, "end")
    f.line(ax.X(0), ax.Y(0), ax.X(360), ax.Y(0), "muted", 1.4)
    _curve(ax, lambda d: _shaft(math.radians(d)), 0, 360, "path", 2, 300)
    for k in range(13):
        f.dot(ax.X(30 * k), ax.Y(_GAUGE[k % 12]), "active", 4.6)
    for d in range(0, 361, 60):
        f.text(ax.X(d), 216, f"{d}°", "ink", 13, "end" if d == 360 else "middle")
    return f


@figure("cf-multiply")
def _():
    f = Fig(560, 352, "Three rows of twelve bars, one for each reading. First the readings, up and down. Then the test wave, which is 1, 0, minus 1, 0 and so on. Last their products: 63, 0, 31, 0, 8, 0, 49, 0, 40, 0, 1 and 0. All six bars point up, and a line marks their mean at 16.")
    test = [round(math.cos(math.radians(90 * k))) for k in range(12)]
    rows = (("readings", _GAUGE, "path", 76, 34), ("cos 3θ", [40 * v for v in test], "compare", 180, 34), ("product", [a * b for a, b in zip(_GAUGE, test)], "active", 306, 60))
    for name, values, colour, y0, top in rows:
        f.line(92, y0, 552, y0, "muted", 1.4)
        f.text(84, y0, name, colour, 14, "end", bold=True)
        for k, v in enumerate(values):
            x, hgt = 98 + 38 * k, 0.86 * v if name != "product" else 1.05 * v
            if v:
                f.rect(x, y0 - max(hgt, 0), 24, abs(hgt), colour, colour, 1.6)
            said = str(v if name != "cos 3θ" else test[k]).replace("-", "−")
            f.text(x + 12, y0 + 12 if name == "product" and v < 20 else (y0 - hgt - 11) if v > 0 else (y0 - hgt + 12) if v < 0 else y0 - 11, said, "ink", 13)
    f.line(92, 306 - 1.05 * 16, 552, 306 - 1.05 * 16, "ink", 1.8, dash=True)
    for k in range(12):
        f.text(110 + 38 * k, 342, f"{30 * k}°", "ink", 12.5)
    return f


@figure("cf-cancel")
def _():
    f = Fig(560, 214, "Two products of waves over one period. On the left sin 2x times itself: every hill lies above the line, and the mean is one half. On the right sin 2x times sin 3x: hills and valleys of the same size on both sides of the line, and the mean is 0.")
    for i, (m, name, mean) in enumerate(((2, "sin 2x · sin 2x", 0.5), (3, "sin 2x · sin 3x", 0.0))):
        ax = _Open(f, (8 + 284 * i, 30, 262, 146), (0, 2 * math.pi), (-1.05, 1.05))
        g = lambda x, m=m: math.sin(2 * x) * math.sin(m * x)  # noqa: E731
        roots = sorted({round(math.pi * k / 2, 9) for k in range(5)} | {round(math.pi * k / 3, 9) for k in range(7) if m == 3})
        for a, b in zip(roots, roots[1:]):
            colour = "path" if g((a + b) / 2) > 0 else "warn"
            points = [(ax.X(a + (b - a) * k / 40), ax.Y(g(a + (b - a) * k / 40))) for k in range(41)]
            f.poly(points, colour, colour, 2.4, closed=True)
        f.line(ax.X(0), ax.Y(0), ax.X(2 * math.pi), ax.Y(0), "ink", 1.4)
        if mean:
            f.line(ax.X(0), ax.Y(mean), ax.X(2 * math.pi), ax.Y(mean), "ink", 1.8, dash=True)
        f.text(ax.X(math.pi), 14, name, "ink", 15, bold=True)
        f.text(ax.X(math.pi), 198, ("the mean is ½", "the mean is 0")[i], "ink", 14)
    return f


@figure("cf-result")
def _():
    f = Fig(560, 220, "Bars for the sizes of the waves with one to five swings in a turn. n = 1 has 30, n = 2 has 2, n = 3 has 40, and n = 4 and 5 have nearly nothing. Under the bars stands what each of them means: moved to the side, oval, three lobes, four lobes, five lobes.")
    f.line(20, 168, 540, 168, "ink", 1.4)
    names = ("beside the", "oval", "three", "four", "five")
    below = ("middle", "", "lobes", "lobes", "lobes")
    for k, v in enumerate((30, 2.2, 40, 0.3, 0.1)):
        x, h = 38 + 104 * k, 3.4 * v
        colour = "active" if k == 2 else "path"
        f.rect(x, 168 - h, 64, max(h, 0.8), colour, colour, 1.8)
        f.text(x + 32, 168 - h - 12, ("30", "2", "40", "0", "0")[k], "ink", 15, bold=True)
        f.text(x + 32, 185, names[k], "ink", 13)
        f.text(x + 32, 202, below[k], "ink", 13)
    return f


@figure("cf-half")
def _():
    f = Fig(560, 316, "A slanted line is given on half a period only. Three ways to go on. Simply repeated, it jumps at each border. Continued upside down, it jumps as well, but only every second time. Continued as in a mirror, it has corners and no jump.")
    rows = (
        ("repeated", "all waves", ((-1, 1), (0, -1), (0, 1), (1, -1), (1, 1), (2, -1), (2, 1), (3, -1))),
        ("upside down", "only sines", ((-1, 1), (0, -1), (0, 1), (1, -1), (1, 1), (2, -1), (2, 1), (3, -1))),
        ("mirrored", "only cosines", ((-1, -1), (0, 1), (1, -1), (2, 1), (3, -1))),
    )
    for i, (name, waves, points) in enumerate(rows):
        ax = _Open(f, (122, 10 + 102 * i, 424, 78), (-1, 3), (-1.1, 1.1))
        if i == 1:
            points = ((-1, 0), (0, -1), (0, 1), (1, 0), (2, -1), (2, 1), (3, 0))
        if i == 0:
            points = ((-1, 1), (0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (2, 1), (3, 0))
        if i == 2:
            points = ((-1, 0), (0, 1), (1, 0), (2, 1), (3, 0))
        f.line(ax.X(-1), ax.Y(0), ax.X(3), ax.Y(0), "muted", 1.3)
        f.line(ax.X(0), ax.Y(-1.1), ax.X(0), ax.Y(1.1), "muted", 1.2, dash=True)
        f.line(ax.X(1), ax.Y(-1.1), ax.X(1), ax.Y(1.1), "muted", 1.2, dash=True)
        f.poly([(ax.X(a), ax.Y(b)) for a, b in points], "path", None, 2.2)
        f.line(ax.X(0), ax.Y(1), ax.X(1), ax.Y(0), "active", 4.2)
        f.text(112, ax.Y(0) - 9, name, "ink", 14, "end", bold=True)
        f.text(112, ax.Y(0) + 10, waves, "ink", 13, "end")
    f.text(122 + 106 * 1.5, 306, "given", "active", 14, bold=True)
    return f


@figure("cf-best")
def _():
    f = Fig(560, 252, "Three parabolas one above the other, all with their lowest point at the same place. Along the axis runs the number that one tries for one wave, upwards the mean square of the error. The three belong to different choices for another wave.")
    ax = _Open(f, (52, 14, 494, 192), (0, 80), (0, 1500))
    f.line(ax.X(0), ax.Y(0), ax.X(80), ax.Y(0), "ink", 1.5)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(1500), "ink", 1.5)
    for rest, colour, name, y in ((450, "compare", "other wave left out", 1290), (120, "path", "other wave half right", 700), (0, "active", "other wave right", 210)):
        _curve(ax, lambda v, rest=rest: rest + 0.5 * (v - 40) ** 2, 2 if rest else 0, 78 if rest else 80, colour, 2.8, 200)
        f.dot(ax.X(40), ax.Y(rest), colour, 5)
    f.line(ax.X(40), ax.Y(0), ax.X(40), ax.Y(1330), "muted", 1.4, dash=True)
    f.text(ax.X(40), 16, "the best number is always 40", "ink", 14, bold=True)
    f.text(ax.X(40), ax.Y(450) - 15, "the other wave left out", "compare", 13, bold=True)
    f.text(ax.X(40), ax.Y(120) - 13, "half right", "path", 13, bold=True)
    for v in (0, 20, 40, 60, 80):
        f.text(ax.X(v), 222, str(v), "ink", 13, "end" if v == 80 else "middle")
    f.text(300, 241, "the number that you try for n = 3", "ink", 13)
    f.text(20, 110, "error", "ink", 13)
    return f


@figure("cf-saws")
def _():
    f = Fig(560, 292, "Three curves over two periods. A slanted line that falls and jumps up again at a. The same line, jumping at b. Their difference: a block that stands from a to b, and is level everywhere else.")
    a, b = 0.9, 2.7

    def pieces(s):
        out = []
        x = 0.0
        y = lambda t: (math.pi - ((t - s) % (2 * math.pi))) / 2  # noqa: E731
        marks = [0.0] + [s + 2 * math.pi * k for k in range(2)] + [4 * math.pi]
        for u, v in zip(marks, marks[1:]):
            out += [(u, y(u + 1e-9)), (v, y(v - 1e-9))]
        return out

    for i, (s, name, colour) in enumerate(((a, "saw at a", "path"), (b, "saw at b", "compare"))):
        ax = _Open(f, (92, 8 + 88 * i, 456, 72), (0, 4 * math.pi), (-1.7, 1.7))
        f.line(ax.X(0), ax.Y(0), ax.X(4 * math.pi), ax.Y(0), "muted", 1.2)
        f.poly([(ax.X(u), ax.Y(v)) for u, v in pieces(s)], colour, None, 2.6)
        f.text(82, ax.Y(0), name, colour, 14, "end", bold=True)
    ax = _Open(f, (92, 184, 456, 82), (0, 4 * math.pi), (-1.3, 2.6))
    f.line(ax.X(0), ax.Y(0), ax.X(4 * math.pi), ax.Y(0), "muted", 1.2)
    low, high = -(b - a) / 2, math.pi - (b - a) / 2
    pts = [(0, low)]
    for k in range(2):
        for u, v in ((a, low), (a, high), (b, high), (b, low)):
            pts.append((u + 2 * math.pi * k, v))
    pts.append((4 * math.pi, low))
    f.poly([(ax.X(u), ax.Y(v)) for u, v in pts], "active", None, 3)
    f.text(82, ax.Y(0.5), "difference", "active", 14, "end", bold=True)
    for k in range(2):
        for s, name in ((a, "a"), (b, "b")):
            x = ax.X(s + 2 * math.pi * k)
            f.line(x, 8, x, 266, "muted", 1, dash=True)
            f.text(x, 280, name, "ink", 14)
    return f


@figure("cf-stairs")
def _():
    f = Fig(560, 178, "A smooth curve with one jump over a period, and a staircase of 24 narrow steps that follows it closely.")
    ax = _Open(f, (10, 8, 540, 160), (0, 2 * math.pi), (-2.0, 1.4))
    g = lambda x: (0.9 * math.sin(x) + 0.4 * math.cos(2 * x) + (0.35 if x < 3.927 else -0.5))  # noqa: E731
    f.line(ax.X(0), ax.Y(0), ax.X(2 * math.pi), ax.Y(0), "muted", 1.2)
    pts, step = [], 2 * math.pi / 24
    for k in range(24):
        y = g((k + 0.5) * step)
        pts += [(ax.X(k * step), ax.Y(y)), (ax.X((k + 1) * step), ax.Y(y))]
    f.poly(pts, "active", None, 2)
    _curve(ax, g, 0, 3.9269, "path", 2.6, 200)
    _curve(ax, g, 3.9271, 2 * math.pi, "path", 2.6, 200)
    return f


@figure("cf-lake")
def _():
    f = Fig(560, 330, "Above, the lake from Buffalo to Toledo. The surface slopes evenly from 2 metres above the rest level to 2 metres below it. A thin half wave lies close to it. Below, the level at Buffalo over 24 hours: it falls evenly from plus 2 to minus 2 metres in 7.9 hours, rises evenly again, and so on, in a zigzag.")
    ax = _Open(f, (62, 26, 484, 110), (0, 388), (-2.3, 2.3))
    f.poly([(ax.X(0), ax.Y(2)), (ax.X(388), ax.Y(-2)), (ax.X(388), ax.Y(-2.3) + 14), (ax.X(0), ax.Y(-2.3) + 14)], "path", "path", 1.4, closed=True)
    f.line(ax.X(0), ax.Y(0), ax.X(388), ax.Y(0), "muted", 1.3, dash=True)
    f.line(ax.X(0), ax.Y(2), ax.X(388), ax.Y(-2), "path", 3)
    _curve(ax, lambda x: 1.62 * math.cos(math.pi * x / 388), 0, 388, "active", 2.6, 200)
    f.line(ax.X(0), 26, ax.X(0), 150, "ink", 3)
    f.line(ax.X(388), 26, ax.X(388), 150, "ink", 3)
    f.text(ax.X(0), 12, "Buffalo", "ink", 14, "start", bold=True)
    f.text(ax.X(388), 12, "Toledo", "ink", 14, "end", bold=True)
    f.text(ax.X(230), ax.Y(1.45), "the first wave alone", "active", 14, "start", bold=True)
    for v in (2, 0, -2):
        f.text(54, ax.Y(v), f"{v} m".replace("-", "−"), "ink", 13, "end")
    ax = _Open(f, (62, 186, 484, 112), (0, 24), (-2.3, 2.3))
    for v in (2, 0, -2):
        f.line(ax.X(0), ax.Y(v), ax.X(24), ax.Y(v), "muted", 1.1, dash=v != 0)
        f.text(54, ax.Y(v), f"{v} m".replace("-", "−"), "ink", 13, "end")
    half = 7.9
    f.poly([(ax.X(t), ax.Y(v)) for t, v in ((0, 2), (half, -2), (2 * half, 2), (3 * half, -2), (24, -2 + 4 * (24 - 3 * half) / half))], "path", None, 2.8)
    f.text(ax.X(0) + 8, 174, "the level at Buffalo", "path", 14, "start", bold=True)
    for t in range(0, 25, 4):
        f.text(ax.X(t), 316, f"{t} h" if t else "0", "ink", 13, "end" if t == 24 else "middle")
    return f


@figure("cf-vblock")
def _():
    f = Fig(560, 292, "The same three-lobed shaft in a block with a groove in the form of a V, in two positions. A gauge touches it from above. In the first position a lobe is on top and the gauge stands high. In the second position two lobes lie on the walls of the groove, and the gauge stands lower.")
    h, dh = _lobed(3, 56, 5)
    beta = math.radians(45)
    floor = 238
    for i, turn in enumerate((math.radians(90), math.radians(30))):
        cx = 142 + 276 * i
        side = [h(t - turn) for t in (math.radians(270) - beta, math.radians(270) + beta)]
        lift = sum(side) / (2 * math.cos(beta))
        cy = floor - lift
        top = cy - h(math.radians(90) - turn)
        f.poly([(cx - 112, floor - 74), (cx - 74, floor - 74), (cx, floor), (cx + 74, floor - 74), (cx + 112, floor - 74), (cx + 112, floor + 22), (cx - 112, floor + 22)], "ink", "muted", 2.4, closed=True)
        f.poly(_shape(h, dh, cx, cy, turn), "path", "path", 2.6, closed=True)
        f.dot(cx + 38 * math.cos(turn), cy - 38 * math.sin(turn), "path", 4)
        f.line(cx, top, cx, top - 34, "active", 3.4)
        f.poly([(cx - 5, top - 9), (cx + 5, top - 9), (cx, top)], "active", "active", 1.6, closed=True)
        f.line(cx - 120, top, cx + 120, top, "active", 1.4, dash=True)
        f.text(cx - 118, top - 11, ("high", "low")[i], "active", 14, "start", bold=True)
        if i == 0:
            first = top
        else:
            f.line(cx - 120, first, cx + 120, first, "muted", 1.4, dash=True)
    f.text(280, 280, "the mark shows how the shaft was turned", "ink", 13)
    return f


@figure("cf-bridge")
def _():
    f = Fig(560, 196, "Thirty-one bars for the days of a month that begins on a Friday. On weekdays 900 cyclists, on Saturdays and Sundays 550. The first 28 bars are four full weeks. The last three, a Friday, a Saturday and a Sunday, are marked.")
    f.line(10, 154, 552, 154, "ink", 1.4)
    for t in range(31):
        v = 900 if (4 + t) % 7 < 5 else 550
        x, h = 14 + 17.4 * t, v / 7.2
        colour = "warn" if t >= 28 else "path"
        f.rect(x, 154 - h, 13, h, colour, colour, 1.4)
    for k in range(4):
        x = 14 + 17.4 * 7 * k
        f.brace(x, x + 17.4 * 7 - 5, 158, f"week {k + 1}", "ink", True, 13)
    f.text(14 + 17.4 * 29 + 6, 176, "3 more", "warn", 13, bold=True)
    f.text(10, 12, "cyclists a day: 900 or 550", "ink", 13, "start")
    return f


@figure("cf-barrier")
def _():
    f = Fig(560, 226, "What the eye of the light barrier gives in 10 milliseconds. Above, everything together: a high level from the sun with one slow wave of the lamps on it. Below, its own blinking, drawn 400 times larger: ten equal small swings.")
    ax = _Open(f, (62, 10, 484, 100), (0, 10), (0, 2.7))
    f.line(ax.X(0), ax.Y(0), ax.X(10), ax.Y(0), "ink", 1.4)
    f.line(ax.X(0), ax.Y(2), ax.X(10), ax.Y(2), "muted", 1.2, dash=True)
    _curve(ax, lambda t: 2 + 0.5 * math.sin(0.2 * math.pi * t), 0, 10, "path", 2.8, 200)
    f.text(54, ax.Y(2), "2 V", "ink", 13, "end")
    f.text(54, ax.Y(0), "0", "ink", 13, "end")
    f.text(ax.X(5), ax.Y(0.8), "sun, lamps, and its own light", "path", 14, bold=True)
    ax = _Open(f, (62, 128, 484, 66), (0, 10), (-1.1, 1.1))
    f.line(ax.X(0), ax.Y(0), ax.X(10), ax.Y(0), "muted", 1.2)
    _curve(ax, lambda t: math.sin(2 * math.pi * t), 0, 10, "active", 2.4, 500)
    f.text(54, ax.Y(0) - 8, "its own", "active", 13, "end", bold=True)
    f.text(54, ax.Y(0) + 9, "light", "active", 13, "end", bold=True)
    for t in (0, 5, 10):
        f.text(ax.X(t), 212, f"{t} ms" if t else "0", "ink", 13, "end" if t == 10 else "middle")
    return f


_EOT = (-3.5, -13.4, -12.5, -3.9, 3.0, 2.0, -4.0, -6.1, 0.5, 11.4, 16.5, 10.0)


@figure("cf-sundial")
def _():
    f = Fig(292, 212, "The error of a sundial over a year in minutes, with the twelve values as dots, between minus 14 and plus 16. Behind it two thin waves: one with one swing a year, one with two swings a year. Their sum is the curve.")
    ax = _Open(f, (34, 8, 250, 168), (0, 12), (-17, 18))
    f.line(ax.X(0), ax.Y(0), ax.X(12), ax.Y(0), "muted", 1.3)
    one = lambda m: -7.65 * math.sin(math.pi * m / 6)  # noqa: E731
    two = lambda m: -3.75 * math.cos(math.pi * m / 3) - 9.09 * math.sin(math.pi * m / 3)  # noqa: E731
    _curve(ax, one, 0, 12, "compare", 1.8, 200)
    _curve(ax, two, 0, 12, "path", 1.8, 200)
    _curve(ax, lambda m: one(m) + two(m), 0, 12, "active", 2.8, 200)
    for m, v in enumerate(_EOT):
        f.dot(ax.X(m), ax.Y(v), "active", 3.6)
    for v in (10, 0, -10):
        f.text(28, ax.Y(v), str(v).replace("-", "−"), "ink", 12.5, "end")
    for m, s in ((0, "Jan"), (3, "Apr"), (6, "Jul"), (9, "Oct")):
        f.text(ax.X(m), 194, s, "ink", 12.5, "start" if m == 0 else "middle")
    return f


@figure("cf-charger")
def _():
    f = Fig(560, 196, "The voltage of the socket as a wave over one period, and the current of a charger. The current is 0 most of the time. Around each top of the voltage it makes a short hill 60 degrees wide, and around each bottom the same downwards.")
    ax = _Open(f, (10, 8, 540, 150), (0, 360), (-1.1, 1.1))
    f.line(ax.X(0), ax.Y(0), ax.X(360), ax.Y(0), "muted", 1.3)
    _curve(ax, lambda d: math.sin(math.radians(d)), 0, 360, "path", 2.2, 200)
    pulse = lambda d: math.cos(math.radians(3 * (d - 90))) if abs(d - 90) < 30 else -math.cos(math.radians(3 * (d - 270))) if abs(d - 270) < 30 else 0.0  # noqa: E731
    _curve(ax, lambda d: 0.8 * pulse(d), 0, 360, "active", 3, 720)
    f.text(ax.X(24), ax.Y(0.75), "voltage", "path", 14, bold=True)
    f.text(ax.X(128), ax.Y(0.2), "current", "active", 14, "start", bold=True)
    for d in (0, 60, 120, 180, 240, 300, 360):
        f.text(ax.X(d), 178, f"{d}°", "ink", 13, "start" if d == 0 else "end" if d == 360 else "middle")
    return f


@figure("cf-row")
def _():
    f = Fig(292, 196, "Two pictures of the same slanted line. Above, one cosine lies almost exactly on it. Below, the sum of three sines swings around it and drops to 0 at the end where the line is highest.")
    for i in range(2):
        ax = _Open(f, (10, 8 + 94 * i, 272, 74), (0, 1), (-0.05, 1.15))
        f.line(ax.X(0), ax.Y(0), ax.X(1), ax.Y(0), "muted", 1.2)
        ax.seg(0, 0, 1, 1, "path", 2.2)
        if i == 0:
            _curve(ax, lambda x: 0.5 - 4 / math.pi**2 * math.cos(math.pi * x), 0, 1, "active", 2.6, 200)
            f.text(ax.X(0.02), ax.Y(0.85), "mean and one cosine", "active", 13, "start", bold=True)
        else:
            _curve(ax, lambda x: sum(2 * (-1) ** (k + 1) * math.sin(k * math.pi * x) / (k * math.pi) for k in (1, 2, 3)), 0, 1, "warn", 2.6, 200)
            f.text(ax.X(0.02), ax.Y(0.85), "three sines", "warn", 13, "start", bold=True)
    return f


@figure("cf-fifteen")
def _():
    f = Fig(292, 170, "A fast wave with 15 swings in a full turn and a slow wave with 3 swings. At the twelve places where the gauge reads, every 30 degrees, both have exactly the same height.")
    ax = _Open(f, (10, 8, 272, 126), (0, 360), (-1.15, 1.15))
    f.line(ax.X(0), ax.Y(0), ax.X(360), ax.Y(0), "muted", 1.2)
    _curve(ax, lambda d: math.cos(math.radians(15 * d)), 0, 360, "path", 1.6, 900)
    _curve(ax, lambda d: math.cos(math.radians(3 * d)), 0, 360, "active", 2.6, 300)
    for k in range(13):
        f.dot(ax.X(30 * k), ax.Y(round(math.cos(math.radians(90 * k)))), "ink", 4)
    for d in (0, 90, 180, 270, 360):
        f.text(ax.X(d), 152, f"{d}°", "ink", 12.5, "start" if d == 0 else "end" if d == 360 else "middle")
    return f


@figure("cf-power")
def _():
    f = Fig(560, 260, "The error of the small model against the number p, on a scale where each line is ten times less than the one above. The error at the training points grows with p. The error between them is large for p = 0, smallest for p = 1, and grows again, and for p of 1.5 and more both are nearly the same.")
    ax = _Open(f, (74, 12, 470, 196), (0, 2), (-4.6, 0.1))
    for e in (0, -1, -2, -3, -4):
        f.line(ax.X(0), ax.Y(e), ax.X(2), ax.Y(e), "muted", 1, dash=True)
        f.text(66, ax.Y(e), ("100 %", "10 %", "1 %", "0.1 %", "0.01 %")[-e], "ink", 13, "end")
    test = {0: 0.7500, 0.5: 0.0374, 1: 0.0066, 1.5: 0.0220, 2: 0.0634}
    train = {1: 0.0000514, 1.5: 0.0191, 2: 0.0631}
    f.poly([(ax.X(p), ax.Y(math.log10(v))) for p, v in test.items()], "active", None, 2.8)
    for p, v in test.items():
        f.dot(ax.X(p), ax.Y(math.log10(v)), "active", 5)
    f.poly([(ax.X(p), ax.Y(math.log10(v))) for p, v in train.items()], "path", None, 2.8)
    for p, v in train.items():
        f.dot(ax.X(p), ax.Y(math.log10(v)), "path", 5)
    f.text(ax.X(0.28), ax.Y(-0.62), "between the points", "active", 14, "start", bold=True)
    f.text(ax.X(1.2), ax.Y(-3.3), "at the points", "path", 14, "start", bold=True)
    for p in (0, 0.5, 1, 1.5, 2):
        f.text(ax.X(p), 226, f"{p:g}", "ink", 13, "end" if p == 2 else "middle")
    f.text(309, 247, "p", "ink", 14, bold=True)
    return f
