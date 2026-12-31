"""Figures of Stage 17, Fourier analysis."""

from __future__ import annotations

import cmath
import math

from . import Fig, figure
from .stage_12 import _Open
from .stage_13 import _curve
from .stage_15 import _tip
from .stage_16 import _mark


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




# -- 17.3 the complex form ----------------------------------------------------


def _arrow(f, x, y, z, s, colour, width=2.4, dash=False):
    """An arrow for the complex number z from the place (x, y), s pixels for 1. Gives back its tip."""
    p, q = x + s * z.real, y - s * z.imag
    if s * abs(z) > 3:
        f.line(x, y, p, q, colour, width, dash=dash, arrow=True)
    return p, q


def _trail(f, fn, cx, cy, s, colour, width=2.4, count=240, stop=2 * math.pi, dash=False, fill=None):
    """The curve of a complex function of the time around (cx, cy)."""
    pts = [(cx + s * z.real, cy - s * z.imag) for z in (fn(stop * k / count) for k in range(count + 1))]
    f.poly(pts, colour, fill, width, dash=dash)
    return pts


def _pull(lag, best=0.3):
    return 2 * best * lag / (lag * lag + best * best)


def _outline(code):
    """The corners of a chain code: times, places, and the length of the walk."""
    t, z, times, places = 0.0, 0j, [0.0], [0j]
    for d in map(int, code):
        long = math.sqrt(2) if d % 2 else 1.0
        t, z = t + long, z + long * cmath.exp(1j * math.pi * d / 4)
        times.append(t)
        places.append(z)
    return times, places, t


def _turner(code, n):
    """The arrow number n of a chain code, n = 0 for the mean place."""
    times, places, total = _outline(code)
    if n == 0:
        return sum((b - a) * (p + q) / 2 for a, b, p, q in zip(times, times[1:], places, places[1:])) / total
    w = 2 * math.pi * n / total
    out = 0j
    for a, b, p, q in zip(times, times[1:], places, places[1:]):
        out += (q - p) / (b - a) * (cmath.exp(-1j * w * b) - cmath.exp(-1j * w * a))
    return out / (w * w * total)


@figure("ta-fan")
def _():
    f = Fig(560, 236, "Left, a motor from the front: a round piece of metal between two coils, one at the left and one at the right. The magnetic field in the middle points to the right or to the left. Right, the strength of the field over 40 milliseconds: a wave with two swings.")
    cx, cy = 148, 112
    f.circle(cx, cy, 96, "muted", None, 2)
    for side in (-1, 1):
        f.rect(cx + side * 84 - 13, cy - 34, 26, 68, "path", "path", 2.2, r=4)
        for k in range(4):
            f.line(cx + side * 84 - 13, cy - 22 + 15 * k, cx + side * 84 + 13, cy - 22 + 15 * k, "path", 1.4)
    f.circle(cx, cy, 54, "ink", "muted", 2.2)
    f.line(cx, cy, cx + 46, cy, "active", 3.4, arrow=True)
    f.line(cx, cy, cx - 46, cy, "active", 3.4, arrow=True)
    f.dot(cx, cy, "ink", 4)
    f.text(cx, 226, "coil, metal, coil", "ink", 14)
    ax = _Open(f, (340, 30, 204, 160), (0, 40), (-1.15, 1.15))
    f.line(ax.X(0), ax.Y(0), ax.X(40), ax.Y(0), "muted", 1.3)
    _curve(ax, lambda t: math.cos(math.pi * t / 10), 0, 40, "active", 2.8, 240)
    f.text(330, ax.Y(1), "right", "active", 14, "end", bold=True)
    f.text(330, ax.Y(-1), "left", "active", 14, "end", bold=True)
    for t in (0, 20, 40):
        f.text(ax.X(t), 208, f"{t} ms" if t else "0", "ink", 13, "end" if t == 40 else "middle")
    return f


@figure("ta-two")
def _():
    f = Fig(560, 176, "Five moments of half a swing. One arrow turns to the left, another one of the same length to the right. Their sum lies on the horizontal line: long to the right, shorter, zero, shorter to the left, long to the left.")
    for k, name in enumerate(("0", "⅛", "¼", "⅜", "½")):
        cx, cy, t = 58 + 111 * k, 76, math.pi * k / 4
        f.line(cx - 52, cy, cx + 52, cy, "muted", 1.2)
        f.circle(cx, cy, 25, "muted", None, 1.2, dash=True)
        a, b = cmath.exp(1j * t), cmath.exp(-1j * t)
        _arrow(f, cx, cy, a + b, 25, "active", 3.4)
        _arrow(f, cx, cy - (0 if k % 4 else 5), a, 25, "path", 2.2)
        _arrow(f, cx, cy + (0 if k % 4 else 5), b, 25, "compare", 2.2)
        if k == 2:
            f.dot(cx, cy, "active", 4)
        f.text(cx, 128, name, "ink", 15, bold=True)
    f.text(280, 160, "share of a period", "ink", 14)
    return f


@figure("ta-pull")
def _():
    f = Fig(560, 300, "The pull over the speed of the fan, from full speed to the right to full speed to the left. The pull of the left-turning arrow is positive everywhere, that of the right-turning one is negative. Their sum is 0 at rest, positive for turning to the left and negative for turning to the right.")
    ax = _Open(f, (70, 14, 470, 232), (-1, 1), (-1.1, 1.1))
    f.line(ax.X(-1), ax.Y(0), ax.X(1), ax.Y(0), "ink", 1.4)
    f.line(ax.X(0), ax.Y(-1.1), ax.X(0), ax.Y(1.1), "muted", 1.2)
    _curve(ax, lambda v: _pull(1 - v), -1, 1, "path", 2, 200)
    _curve(ax, lambda v: -_pull(1 + v), -1, 1, "compare", 2, 200)
    _curve(ax, lambda v: _pull(1 - v) - _pull(1 + v), -1, 1, "active", 3.4, 200)
    f.text(ax.X(-0.42), ax.Y(0.62), "first arrow", "path", 14, bold=True)
    f.text(ax.X(0.44), ax.Y(-0.58), "second arrow", "compare", 14, bold=True)
    f.text(ax.X(0.3), ax.Y(0.12), "sum", "active", 14, "start", bold=True)
    f.dot(ax.X(0), ax.Y(0), "active", 5)
    for v, s in ((-1, "−1"), (-0.5, "−0.5"), (0, "0"), (0.5, "0.5"), (1, "1")):
        f.text(ax.X(v), 262, s, "ink", 13)
    f.text(ax.X(0), 286, "speed of the fan, as a share of the arrow", "ink", 14)
    f.text(60, ax.Y(0), "0", "ink", 13, "end")
    f.text(60, ax.Y(1), "1", "ink", 13, "end")
    f.text(60, ax.Y(-1), "−1", "ink", 13, "end")
    return f


@figure("ta-second")
def _():
    f = Fig(560, 176, "Five moments of half a period. A horizontal field and a vertical field, the vertical one a quarter of a period later. Their sum is an arrow of constant length that turns from the right over the top to the left.")
    for k, name in enumerate(("0", "⅛", "¼", "⅜", "½")):
        cx, cy, t = 58 + 111 * k, 76, math.pi * k / 4
        f.circle(cx, cy, 44, "muted", None, 1.2, dash=True)
        _arrow(f, cx, cy, cmath.exp(1j * t), 44, "active", 3.4)
        off = 6 if k % 2 == 0 else 0
        if abs(math.cos(t)) > 0.1:
            _arrow(f, cx, cy + off, complex(math.cos(t), 0), 44, "path", 2.2)
        if abs(math.sin(t)) > 0.1:
            _arrow(f, cx + off, cy, complex(0, math.sin(t)), 44, "compare", 2.2)
        f.text(cx, 138, name, "ink", 15, bold=True)
    f.text(280, 164, "share of a period", "ink", 14)
    return f


@figure("ta-list")
def _():
    f = Fig(560, 236, "Bars for the numbers from minus 5 to 5. Zero has 5. One and minus one have 15 each. Two and minus two have 1 each. Three and minus three have 20 each. Four and five are nearly nothing. The left half is the mirror image of the right half.")
    sizes = {0: 5, 1: 15.03, 2: 1.09, 3: 20, 4: 0.14, 5: 0.07}
    f.line(20, 176, 540, 176, "ink", 1.5)
    for n in range(-5, 6):
        x, h = 280 + 47 * n, 6.8 * sizes[abs(n)]
        colour = "muted" if n == 0 else "path" if n > 0 else "compare"
        f.rect(x - 15, 176 - max(h, 1.5), 30, max(h, 1.5), colour, colour, 2)
        f.text(x, 194, str(n).replace("-", "−"), "ink", 14)
        if sizes[abs(n)] > 0.5:
            f.text(x, 176 - h - 12, f"{sizes[abs(n)]:.0f}", "ink", 14, bold=True)
    f.text(140, 222, "turn to the right", "compare", 14, bold=True)
    f.text(420, 222, "turn to the left", "path", 14, bold=True)
    return f


@figure("ta-still")
def _():
    f = Fig(560, 290, "Two closed paths around a middle. Left, with three turns of the paper, the path has most of its loops on the lower right, and its mean lies there, at 16 and minus 12. Right, with four turns, the loops lie on all sides, and the mean is in the middle.")
    for i, turns in enumerate((3, 4)):
        cx, cy, s = 140 + 280 * i, 128, 1.75
        f.line(cx - 124, cy, cx + 124, cy, "muted", 1.2)
        f.line(cx, cy - 120, cx, cy + 120, "muted", 1.2)
        _trail(f, lambda t, turns=turns: _shaft(t) * cmath.exp(-1j * turns * t), cx, cy, s, "path", 1.8, 720)
        mean = complex(16, -12) if turns == 3 else 0j
        if turns == 3:
            _arrow(f, cx, cy, mean, s, "active", 3.4)
        f.dot(cx + s * mean.real, cy - s * mean.imag, "active", 6)
        f.text(cx, 272, f"{'three' if turns == 3 else 'four'} turns", "ink", 15, bold=True)
    return f


@figure("ta-machine")
def _():
    f = Fig(560, 214, "Three arrows before and after a store. The first becomes 0.71 times as long and is turned back by 45 degrees. The second becomes 0.45 times as long and is turned back by 63 degrees. The fifth becomes 0.20 times as long and is turned back by 79 degrees.")
    for i, n in enumerate((1, 2, 5)):
        cx, cy, s = 96 + 184 * i, 88, 70
        h = 1 / (1 + 1j * n)
        f.circle(cx, cy, s, "muted", None, 1.2, dash=True)
        _arrow(f, cx, cy, 1, s, "compare", 2.2)
        _arrow(f, cx, cy, h, s, "active", 3.4)
        f.dot(cx, cy, "ink", 3.5)
        f.text(cx, 178, f"n = {n}", "ink", 15, bold=True)
        f.text(cx, 200, f"{abs(h):.2f}, {-math.degrees(cmath.phase(h)):.0f}° back", "active", 14)
    return f


@figure("ta-ellipse")
def _():
    f = Fig(560, 310, "An ellipse that lies aslant. Three points on it, each reached by a long arrow and a short arrow put end to end. At the end of the long axis both point the same way. At the end of the short axis they point in opposite ways. In between they form an angle.")
    p, q = 1.9 * cmath.exp(1j * math.radians(10)), 0.8 * cmath.exp(1j * math.radians(50))
    cx, cy, s = 200, 156, 66
    _trail(f, lambda t: p * cmath.exp(1j * t) + q * cmath.exp(-1j * t), cx, cy, s, "active", 2.8)
    mid = cmath.exp(1j * math.radians(30))
    for z in (2.7 * mid, 1.1j * mid):
        f.line(cx - s * z.real, cy + s * z.imag, cx + s * z.real, cy - s * z.imag, "muted", 1.3, dash=True)
    for t in (20, 110, 245):
        a, b = p * cmath.exp(1j * math.radians(t)), q * cmath.exp(-1j * math.radians(t))
        x, y = _arrow(f, cx, cy, a, s, "path", 2.6)
        x, y = _arrow(f, x, y, b, s, "compare", 2.6)
        f.dot(x, y, "active", 5)
    f.dot(cx, cy, "ink", 4)
    f.text(388, 62, "long axis:", "ink", 14, "start", bold=True)
    f.text(388, 82, "the lengths add", "ink", 14, "start")
    f.text(10, 26, "short axis:", "ink", 14, "start", bold=True)
    f.text(10, 46, "the lengths", "ink", 14, "start")
    f.text(10, 64, "subtract", "ink", 14, "start")
    f.line(382, 66, 366, 60, "muted", 1.3)
    f.line(84, 58, 153, 84, "muted", 1.3)
    return f


@figure("ta-four")
def _():
    f = Fig(560, 176, "Four curves. Lengths 3 and 0: a circle, turning to the left. 2 and 1: an ellipse, turning to the left. 1.5 and 1.5: a line. 1 and 2: the same ellipse, turning to the right.")
    for i, (p, q) in enumerate(((3, 0), (2, 1), (1.5, 1.5), (1, 2))):
        cx, cy, s = 72 + 139 * i, 72, 19
        pts = _trail(f, lambda t, p=p, q=q: p * cmath.exp(1j * t) + q * cmath.exp(-1j * t), cx, cy, s, "active", 2.8)
        if i != 2:
            _mark(f, pts, 0.14, "active", 11, 2.6)
        else:
            f.line(cx - 57, cy, cx + 57, cy, "active", 2.8, arrow=True)
            f.line(cx + 57, cy, cx - 57, cy, "active", 2.8, arrow=True)
        f.dot(cx, cy, "ink", 3.5)
        f.text(cx, 154, f"{p} and {q}", "ink", 15, bold=True)
    return f


@figure("ta-square")
def _():
    f = Fig(560, 208, "A square, and three approximations by turning arrows. With one arrow a circle. With two a square with round corners and slightly bent sides. With four it is nearly the square itself.")
    turn = cmath.exp(1j * math.pi / 4)
    for i, (many, name) in enumerate((((1,), "one"), ((1, -3), "two"), ((1, -3, 5, -7), "four"))):
        cx, cy, s = 96 + 184 * i, 88, 104
        corner = [turn * 1j**k for k in range(4)]
        f.poly([(cx + s * z.real, cy - s * z.imag) for z in corner], "muted", None, 1.8, closed=True)
        _trail(f, lambda t, many=many: turn * sum(8 / (math.pi * n) ** 2 * cmath.exp(1j * n * t) for n in many), cx, cy, s, "active", 2.8)
        f.text(cx, 192, name, "ink", 15, bold=True)
    return f


@figure("ta-heart")
def _():
    f = Fig(560, 372, "Above, the flow out of the heart over three beats: 281 millilitres a second for a third of each beat, then nothing. Below, the pressure. In the elastic aorta it swings between 78 and 111, in the stiff one between 63 and 128, both around 94.")
    top = _Open(f, (84, 26, 460, 90), (0, 2.4), (0, 300))
    f.line(top.X(0), top.Y(0), top.X(2.4), top.Y(0), "ink", 1.4)
    pts = [(0, 0)]
    for k in range(3):
        pts += [(0.8 * k, 0), (0.8 * k, 281), (0.8 * k + 0.8 / 3, 281), (0.8 * k + 0.8 / 3, 0)]
    f.poly([(top.X(t), top.Y(v)) for t, v in pts + [(2.4, 0)]], "path", None, 2.8)
    f.text(76, top.Y(281), "281", "ink", 13, "end")
    f.text(76, top.Y(0), "0", "ink", 13, "end")
    f.text(84, 12, "flow, ml a second", "path", 14, "start", bold=True)
    low = _Open(f, (84, 164, 460, 176), (0, 2.4), (50, 140))
    for v in (60, 80, 100, 120):
        f.line(low.X(0), low.Y(v), low.X(2.4), low.Y(v), "muted", 1, dash=True)
        f.text(76, low.Y(v), str(v), "ink", 13, "end")
    f.text(84, 150, "pressure, mmHg", "ink", 14, "start", bold=True)
    for tau, colour, name, x, y in ((1.5, "active", "elastic", 0.69, 104), (0.75, "warn", "stiff", 0.42, 128)):
        high = 281.25 * (1 - math.exp(-0.8 / 3 / tau)) / (1 - math.exp(-0.8 / tau))
        deep = high * math.exp(-1.6 / 3 / tau)

        def pressure(t, tau=tau, high=high, deep=deep):
            t %= 0.8
            return 281.25 + (deep - 281.25) * math.exp(-t / tau) if t < 0.8 / 3 else high * math.exp(-(t - 0.8 / 3) / tau)

        f.poly([(low.X(2.4 * k / 480), low.Y(pressure(2.4 * k / 480 - 1e-9 if k == 480 else 2.4 * k / 480))) for k in range(481)], colour, None, 2.8)
        f.text(low.X(x), low.Y(y), name, colour, 14, "start", bold=True)
    for t in (0, 0.8, 1.6, 2.4):
        f.text(low.X(t), 360, f"{t:g} s" if t else "0", "ink", 13, "end" if t == 2.4 else "middle")
    return f


@figure("ta-tide")
def _():
    f = Fig(290, 300, "The ellipse of the current. It is high and narrow, tilted slightly to the right. Its long half axis is 1.0, its short one 0.5 metres a second. Thirteen dots for the hours from noon to midnight run round it with the clock.")
    cx, cy, s = 145, 150, 118
    f.line(20, cy, 270, cy, "muted", 1.2)
    f.line(cx, 20, cx, 280, "muted", 1.2)
    p, q = 0.15 + 0.2j, -0.21 + 0.72j
    current = lambda t: p * cmath.exp(1j * t) + q * cmath.exp(-1j * t)  # noqa: E731
    _trail(f, current, cx, cy, s, "path", 2.4)
    spots = {0: (-12, -10, "noon", "end"), 1: (12, -8, "1", "start"), 4: (14, 4, "4 pm", "start"), 7: (9, 14, "7", "start"), 10: (-10, -10, "10", "end")}
    for k in range(13):
        z = current(2 * math.pi * k / 12.42)
        x, y = cx + s * z.real, cy - s * z.imag
        f.dot(x, y, "path", 4)
        if k in spots:
            dx, dy, name, side = spots[k]
            f.text(x + dx, y + dy, name, "ink", 13, side)
    _arrow(f, cx, cy, current(0), s, "active", 3.2)
    f.text(276, cy - 12, "east", "ink", 13, "end")
    f.text(cx - 8, 292, "south", "ink", 13, "end")
    return f


@figure("ta-shaft")
def _():
    f = Fig(420, 348, "A circle with the radius 45, the room of the shaft. In it lies a long thin ellipse from the lower left to the upper right, with the half axes 50 and 10. Its two ends stick out of the circle. Seen from the right and from above, it is only 36 high and 36 wide.")
    cx, cy, s = 168, 186, 2.75
    f.circle(cx, cy, 45 * s, "ink", None, 2.4)
    f.line(cx - 142, cy, cx + 142, cy, "muted", 1.1)
    f.line(cx, cy - 142, cx, cy + 142, "muted", 1.1)
    way = lambda t: 30 * cmath.exp(1j * t) + 20j * cmath.exp(-1j * t)  # noqa: E731
    _trail(f, way, cx, cy, s, "active", 2.8)
    for side in (0, math.pi):
        ends = [way(side + math.radians(45 + k)) for k in range(-26, 27)]
        out = [(cx + s * z.real, cy - s * z.imag) for z in ends if abs(z) > 45]
        f.poly(out, "warn", None, 4.4)
    r = 36.06 * s
    for sign in (-1, 1):
        f.line(cx + sign * r, 40, cx + sign * r, cy - sign * r * 0.67, "muted", 1.2, dash=True)
        f.line(cx + sign * r * 0.67, cy - sign * r, 322, cy - sign * r, "muted", 1.2, dash=True)
    f.line(cx, 34, cx + r, 34, "path", 2.6, arrow=True)
    f.line(cx, 34, cx - r, 34, "path", 2.6, arrow=True)
    f.text(cx, 16, "36 to each side", "path", 14, bold=True)
    f.line(328, cy, 328, cy - r, "path", 2.6, arrow=True)
    f.line(328, cy, 328, cy + r, "path", 2.6, arrow=True)
    f.text(338, cy - 9, "36 up", "path", 14, "start", bold=True)
    f.text(338, cy + 11, "and down", "path", 14, "start", bold=True)
    f.text(cx - 118, 330, "room: 45", "ink", 14, "start")
    return f


@figure("ta-lathe")
def _():
    f = Fig(460, 268, "Left the small round workpiece, right the large head with three blades that stand 120 degrees apart. Both turn to the left. One blade points to the workpiece and touches it. D is the distance of the two middles, r the distance from the middle of the head to the tip of a blade.")
    s = 2.55
    wx, hx, cy = 84, 84 + 53.5 * s, 132
    f.circle(hx, cy, 45 * s, "muted", None, 1.3, dash=True)
    f.circle(hx, cy, 24 * s, "ink", "muted", 2.2)
    for k in range(3):
        z = -cmath.exp(2j * math.pi * k / 3)
        a, b = 24 * s * z, 45 * s * z
        w = 6 * z * 1j
        f.poly([(hx + p.real, cy - p.imag) for p in (a + w, b, a - w)], "path", "path", 2.2, closed=True)
    f.circle(wx, cy, 8.5 * s, "active", "active", 2.4)
    f.dot(wx, cy, "ink", 3.5)
    f.dot(hx, cy, "ink", 3.5)
    f.line(wx, cy + 44, wx, cy + 6, "muted", 1.1, dash=True)
    f.line(wx, cy + 40, hx, cy + 40, "ink", 1.5, arrow=True)
    f.line(hx, cy + 40, wx, cy + 40, "ink", 1.5, arrow=True)
    f.text((wx + hx) / 2 - 16, cy + 54, "D", "ink", 15, bold=True)
    f.text(hx - 34 * s, cy - 12, "r", "ink", 15, bold=True)
    for x, r, name in ((wx, 34, "once"), (hx, 45 * s + 12, "twice as fast")):
        pts = [(x + r * math.cos(math.radians(t)), cy - r * math.sin(math.radians(t))) for t in range(40, 91, 5)] if x == hx else [(x + r * math.cos(math.radians(t)), cy - r * math.sin(math.radians(t))) for t in range(80, 171, 5)]
        f.poly(pts, "done", None, 2.4)
        _mark(f, pts, 0.97, "done", 11, 2.4)
    f.text(46, 82, "once", "done", 14, bold=True)
    f.text(hx + 100, 24, "twice", "done", 14, "start", bold=True)
    f.text(wx, 254, "workpiece", "active", 14, bold=True)
    f.text(hx, 262, "head with three blades", "path", 14, bold=True)
    return f


@figure("ta-mirror")
def _():
    f = Fig(290, 236, "A face with two glasses in front of a mirror. Light from behind the left glass goes out turning to the left, comes back turning to the right and passes the right glass. Light from behind the right glass goes out turning to the right, comes back turning to the left and is stopped at the right glass.")
    f.line(20, 28, 270, 28, "ink", 3.4)
    f.text(145, 13, "mirror", "ink", 14, bold=True)
    left, right = 62, 196
    for x, name, colour in ((left, "left glass", "compare"), (right, "right glass", "path")):
        f.rect(x - 34, 168, 68, 14, colour, colour, 2.2, r=3)
        f.text(x, 200, name, colour, 14, bold=True)
    f.text(left, 222, "closed eye", "ink", 13)
    f.text(right, 222, "open eye", "ink", 13)
    f.line(left, 162, 123, 34, "compare", 2.6, arrow=True)
    f.line(125, 34, right - 12, 160, "done", 2.6, arrow=True)
    f.line(right + 10, 162, right + 10, 36, "path", 2.6, arrow=True)
    f.line(right + 26, 36, right + 26, 158, "warn", 2.6, arrow=True)
    f.text(58, 92, "left-", "compare", 13)
    f.text(58, 107, "turning", "compare", 13)
    f.text(129, 128, "comes", "done", 13)
    f.text(129, 143, "in", "done", 13)
    f.text(right + 58, 92, "is", "warn", 13)
    f.text(right + 58, 107, "stopped", "warn", 13)
    return f


@figure("ta-pendulum")
def _():
    f = Fig(290, 252, "The line of the swing seen from above, at the beginning and after one, two, three and four hours. Each hour it has turned by 11.3 degrees with the clock.")
    cx, cy, r = 134, 122, 104
    f.circle(cx, cy, r, "muted", None, 1.2, dash=True)
    for k in range(5):
        z = r * cmath.exp(1j * math.radians(90 - 11.33 * k))
        colour = "active" if k == 0 else "path"
        f.line(cx - z.real, cy + z.imag, cx + z.real, cy - z.imag, colour, 3 if k == 0 else 1.8)
        w = z * 1.11
        f.text(cx + w.real, cy - w.imag + 2, f"{k} h" if k == 4 else str(k), "ink", 13, "middle" if k < 3 else "start")
    f.dot(cx, cy, "ink", 4)
    f.text(cx, 244, "seen from above", "ink", 13)
    return f


@figure("ta-bottle")
def _():
    f = Fig(560, 296, "Two outlines with their first ellipses. Left a bottle: the ellipse stands upright, and the marked point is at the end of its long axis. Right a house with a chimney: the ellipse is wider, and the marked point lies at the end of its short axis.")
    for i, (code, name, s) in enumerate((("0005676644422123", "the bottle", 40), ("11172206667666444444222", "the house", 31))):
        times, places, total = _outline(code)
        mean, p, q = _turner(code, 0), _turner(code, 1), _turner(code, -1)
        cx, cy = 138 + 280 * i, 136
        f.poly([(cx + s * (z - mean).real, cy - s * (z - mean).imag) for z in places[:-1]], "muted", None, 2.2, closed=True)
        _trail(f, lambda t, p=p, q=q: p * cmath.exp(1j * t) + q * cmath.exp(-1j * t), cx, cy, s, "path", 2.8)
        tilt = cmath.exp(0.5j * (cmath.phase(p) + cmath.phase(q)))
        z = s * (abs(p) + abs(q)) * tilt
        f.line(cx - z.real, cy + z.imag, cx + z.real, cy - z.imag, "ink", 1.4, dash=True)
        a, b, c, d = (p + q).real, (1j * (p - q)).real, (p + q).imag, (1j * (p - q)).imag
        there = math.atan(2 * (a * b + c * d) / (a * a + c * c - b * b - d * d)) / 2
        z = p * cmath.exp(1j * there) + q * cmath.exp(-1j * there)
        colour = "done" if i == 0 else "warn"
        x, y = _arrow(f, cx, cy, z, s, colour, 3.4)
        f.dot(x, y, colour, 6)
        f.dot(cx, cy, "ink", 3.5)
        f.text(cx, 282, name, "ink", 15, bold=True)
    return f


# -- 17.4 the Fourier transform ------------------------------------------------


def _sinc(x):
    return 1.0 if abs(x) < 1e-9 else math.sin(math.pi * x) / (math.pi * x)


def _below(ax, fn, a, b, colour, count=200):
    """The tinted area between a curve and the horizontal axis."""
    pts = [(ax.X(a + (b - a) * k / count), ax.Y(fn(a + (b - a) * k / count))) for k in range(count + 1)]
    ax.f.poly([(ax.X(a), ax.Y(0))] + pts + [(ax.X(b), ax.Y(0))], "none", colour, 0, closed=True)


def _foot(f, ax, values, y, size=13):
    """Numbers under an axis: pairs of value and text."""
    for v, s in values:
        f.text(ax.X(v), y, s, "ink", size)


def _chain_of(f, x, y, turns, long, colour, count=12, start=0.0):
    """Equal small arrows, tip to tail, that turn to the right by `turns` in all. Gives back the end."""
    step = long / count
    px, py = x, y
    for k in range(count):
        a = -2 * math.pi * turns * (k + 0.5) / count + start
        qx, qy = px + step * math.cos(a), py - step * math.sin(a)
        f.line(px, py, qx, qy, colour, 2.4)
        f.head(px, py, qx, qy, colour, 7)
        px, py = qx, qy
    return px, py


@figure("fq-dial")
def _():
    f = Fig(560, 216, "A dial from 500 to 1,700 kilohertz. Four stations are narrow tips at 540, 780, 1,000 and 1,350. The click from the hall is a tinted band over the whole dial that gets only a little lower to the right.")
    ax = _Open(f, (24, 16, 512, 150), (500, 1700), (0, 1.15))
    _below(ax, lambda k: 0.62 * _sinc(0.0002 * k), 500, 1700, "compare")
    _curve(ax, lambda k: 0.62 * _sinc(0.0002 * k), 500, 1700, "compare", 2.6, 60)
    for k, h in ((540, 0.95), (780, 0.8), (1000, 1.05), (1350, 0.72)):
        f.poly([(ax.X(k - 9), ax.Y(0)), (ax.X(k), ax.Y(h)), (ax.X(k + 9), ax.Y(0))], "path", "path", 2, closed=True)
    f.line(ax.X(500), ax.Y(0), ax.X(1700), ax.Y(0), "ink", 1.6)
    f.text(ax.X(1190), ax.Y(0.27), "the click", "compare", 14, bold=True)
    f.text(ax.X(1000) + 14, ax.Y(1.0), "a station", "path", 14, "start", bold=True)
    for k in (540, 800, 1000, 1200, 1400, 1600):
        f.line(ax.X(k), 166, ax.X(k), 172, "ink", 1.4)
        f.text(ax.X(k), 184, f"{k:,}", "ink", 13)
    f.text(280, 206, "kilohertz", "ink", 14)
    return f


@figure("fq-lines")
def _():
    f = Fig(560, 372, "Three rows. At the left the push repeated every 4, 8 and 16 seconds. At the right the numbers L times c as upright lines over the frequency. They lie closer and closer, and all stand under the same dashed curve.")
    for r, L in enumerate((4, 8, 16)):
        y = 10 + 112 * r
        a = _Open(f, (16, y, 214, 84), (-10, 10), (-0.1, 1.3))
        f.line(a.X(-10), a.Y(0), a.X(10), a.Y(0), "ink", 1.4)
        for m in range(-3, 4):
            if abs(m * L) + 0.5 <= 10:
                f.rect(a.X(m * L - 0.5), a.Y(1), a.X(1) - a.X(0), a.Y(0) - a.Y(1), "active" if m == 0 else "path", "active" if m == 0 else "path", 1.8)
        f.text(a.X(-9.6), a.Y(1.2), f"every {L} s", "ink", 14, "start", bold=True)
        b = _Open(f, (268, y, 280, 84), (-2.1, 2.1), (-0.3, 1.12))
        f.line(b.X(-2.1), b.Y(0), b.X(2.1), b.Y(0), "ink", 1.4)
        _curve(b, _sinc, -2.1, 2.1, "muted", 1.6, 160, )
        for n in range(-2 * L, 2 * L + 1):
            v = _sinc(n / L)
            if abs(v) > 1e-6:
                f.line(b.X(n / L), b.Y(0), b.X(n / L), b.Y(v), "active", 2.6 if L < 16 else 2)
                f.dot(b.X(n / L), b.Y(v), "active", 3 if L < 16 else 2.2)
        if r == 2:
            for t in (-8, 0, 8):
                f.text(a.X(t), y + 98, str(t).replace("-", "−"), "ink", 13)
            for q in (-2, -1, 0, 1, 2):
                f.text(b.X(q), y + 98, str(q).replace("-", "−"), "ink", 13)
            f.text(a.X(0), y + 122, "time in seconds", "ink", 14)
            f.text(b.X(0), y + 122, "turns a second", "ink", 14)
    return f


@figure("fq-swing")
def _():
    f = Fig(560, 316, "Two rows over the time from 0 to 4 periods. Above, a push of half a period, and a swing that goes on swinging after it. Below, a push of a whole period: the swing moves out once, comes back to 0 and stays at rest.")
    for r, T in enumerate((0.5, 1.0)):
        ax = _Open(f, (24, 10 + 134 * r, 512, 124), (0, 4), (-2.3, 2.3))
        f.rect(ax.X(0), ax.Y(2.3), ax.X(T) - ax.X(0), ax.Y(-2.3) - ax.Y(2.3), "none", "compare", 0)
        f.line(ax.X(0), ax.Y(0), ax.X(4), ax.Y(0), "ink", 1.4)

        def place(t, T=T):
            y = 1 - math.cos(2 * math.pi * t)
            return y if t <= T else y - (1 - math.cos(2 * math.pi * (t - T)))

        _curve(ax, place, 0, 4, "active", 3, 320)
        f.text(ax.X(T / 2), ax.Y(-1.2), "push", "compare", 14, bold=True)
    f.text(ax.X(2.3), ax.Y(0.9), "at rest", "active", 14, bold=True)
    for t in range(5):
        f.text(24 + 128 * t, 286, str(t), "ink", 13)
    f.text(280, 308, "time in periods of the swing", "ink", 14)
    return f


@figure("fq-walk")
def _():
    f = Fig(560, 236, "Four chains of twelve small arrows. For 0.1 turns a second the chain is nearly straight. For 0.35 it is bent. For 0.7 it is most of a circle, and its end is not far from its beginning. For 1 it is a closed circle.")
    for x, y, q, cx in ((12, 70, 0.1, 92), (216, 34, 0.35, 246), (372, 48, 0.7, 384), (504, 48, 1.0, 504)):
        ex, ey = _chain_of(f, x, y, q, 166, "path")
        if q < 1:
            f.line(x, y, ex, ey, "active", 3.4, arrow=True)
        f.dot(x, y, "ink", 4)
        f.text(cx, 184, f"{q:g}", "ink", 15, bold=True)
    f.text(280, 216, "turns a second", "ink", 14)
    return f


_PAIRS = (
    ("block", lambda t: 1.0 if abs(t) <= 0.5 else 0.0, lambda q: abs(_sinc(q))),
    ("decay", lambda t: math.exp(-2 * t) if t >= 0 else 0.0, lambda q: 1 / math.hypot(2, 2 * math.pi * q)),
    ("both sides", lambda t: math.exp(-2 * abs(t)), lambda q: 4 / (4 + (2 * math.pi * q) ** 2)),
    ("bell", lambda t: math.exp(-math.pi * t * t), lambda q: math.exp(-math.pi * q * q)),
)


@figure("fq-pairs")
def _():
    f = Fig(560, 422, "Four rows. The block has a transform with a middle hump and many smaller ones. The decay that is switched on has a hump with very long flanks. The decay to both sides has a hump that falls faster. The bell has a bell, with nothing beyond 1.5.")
    for r, (name, g, hat) in enumerate(_PAIRS):
        y = 8 + 92 * r
        a = _Open(f, (16, y, 230, 76), (-2, 2), (-0.06, 1.12))
        b = _Open(f, (300, y, 244, 76), (-4, 4), (-0.06, 1.12))
        for ax, lo, hi in ((a, -2, 2), (b, -4, 4)):
            f.line(ax.X(lo), ax.Y(0), ax.X(hi), ax.Y(0), "ink", 1.3)
        if r == 0:
            f.poly([(a.X(p), a.Y(q)) for p, q in ((-2, 0), (-0.5, 0), (-0.5, 1), (0.5, 1), (0.5, 0), (2, 0))], "path", None, 2.8)
        elif r == 1:
            f.poly([(a.X(-2), a.Y(0)), (a.X(0), a.Y(0)), (a.X(0), a.Y(1))], "path", None, 2.8)
            _curve(a, g, 0, 2, "path", 2.8, 80)
        else:
            _curve(a, g, -2, 2, "path", 2.8, 200)
        _below(b, hat, -4, 4, "active", 320)
        _curve(b, hat, -4, 4, "active", 2.6, 320)
        f.text(a.X(-1.95), a.Y(0.8), name, "ink", 14, "start", bold=True)
    for t in (-2, -1, 0, 1, 2):
        f.text(a.X(t), 376, str(t).replace("-", "−"), "ink", 13)
    for q in (-4, -2, 0, 2, 4):
        f.text(b.X(q), 376, str(q).replace("-", "−"), "ink", 13)
    f.text(a.X(0), 404, "time", "ink", 14)
    f.text(b.X(0), 404, "frequency", "ink", 14)
    return f


def _sum_to(top, t, count=600):
    """The block of the width 1 from its waves up to `top`."""
    h = top / count
    return 2 * h * sum(_sinc((k + 0.5) * h) * math.cos(2 * math.pi * (k + 0.5) * h * t) for k in range(count))


@figure("fq-back")
def _():
    f = Fig(560, 190, "Three pictures of a block and of a sum of waves. With the frequencies up to 1 the sum is a round hill. Up to 3 it follows the block roughly. Up to 10 it is close to the block, with a small horn at each edge.")
    for k, top in enumerate((1, 3, 10)):
        ax = _Open(f, (10 + 184 * k, 12, 172, 122), (-1.1, 1.1), (-0.25, 1.3))
        f.line(ax.X(-1.1), ax.Y(0), ax.X(1.1), ax.Y(0), "ink", 1.3)
        f.poly([(ax.X(p), ax.Y(q)) for p, q in ((-1.1, 0), (-0.5, 0), (-0.5, 1), (0.5, 1), (0.5, 0), (1.1, 0))], "muted", None, 2)
        _curve(ax, lambda t: _sum_to(top, t), -1.1, 1.1, "active", 2.6, 150)
        f.text(ax.X(0), 154, f"up to {top}", "ink", 15, bold=True)
    f.text(280, 180, "frequencies that are used", "ink", 14)
    return f


@figure("fq-line")
def _():
    f = Fig(560, 346, "Three rows. At the left a wave with two swings a second that lasts 2, 4 and 8 seconds. At the right the size of its transform around the frequency 2: a hump of the height 1 that is wide, one of the height 2 that is half as wide, and one of the height 4 that is narrow.")
    for r, T in enumerate((2, 4, 8)):
        y = 8 + 98 * r
        a = _Open(f, (16, y, 240, 80), (-4.2, 4.2), (-1.25, 1.25))
        f.line(a.X(-4.2), a.Y(0), a.X(4.2), a.Y(0), "muted", 1.2)
        _curve(a, lambda t: math.cos(4 * math.pi * t), -T / 2, T / 2, "path", 2, 60 * T)
        b = _Open(f, (300, y, 244, 80), (0, 4), (0, 4.3))
        hat = lambda q, T=T: abs(T / 2 * (_sinc((q - 2) * T) + _sinc((q + 2) * T)))  # noqa: E731
        _below(b, hat, 0, 4, "active", 400)
        _curve(b, hat, 0, 4, "active", 2.2, 400)
        f.line(b.X(0), b.Y(0), b.X(4), b.Y(0), "ink", 1.3)
        f.text(b.X(0.05), b.Y(3.4), f"{T} seconds", "ink", 14, "start", bold=True)
    for q in range(5):
        f.text(b.X(q), 306, str(q), "ink", 13)
    f.text(b.X(2), 332, "frequency", "ink", 14)
    for t in (-4, -2, 0, 2, 4):
        f.text(a.X(t), 306, str(t).replace("-", "−"), "ink", 13)
    f.text(a.X(0), 332, "time in seconds", "ink", 14)
    return f


@figure("fq-mean")
def _():
    f = Fig(560, 214, "A block, and two rounded versions of it. The wider bell gives a soft hill, the narrow one gives nearly the block with rounded corners. All three pass through the height one half at the edges.")
    ax = _Open(f, (24, 12, 512, 150), (-1.2, 1.2), (-0.05, 1.15))
    f.line(ax.X(-1.2), ax.Y(0), ax.X(1.2), ax.Y(0), "ink", 1.4)
    f.poly([(ax.X(p), ax.Y(q)) for p, q in ((-1.2, 0), (-0.5, 0), (-0.5, 1), (0.5, 1), (0.5, 0), (1.2, 0))], "muted", None, 2.2)
    root = math.sqrt(math.pi)
    for eps, colour in ((0.45, "path"), (0.12, "active")):
        _curve(ax, lambda t: 0.5 * (math.erf(root * (t + 0.5) / eps) - math.erf(root * (t - 0.5) / eps)), -1.2, 1.2, colour, 2.8, 240)
    for t in (-0.5, 0.5):
        f.dot(ax.X(t), ax.Y(0.5), "ink", 5)
    f.text(ax.X(-0.72), ax.Y(0.42), "wide bell", "path", 14, "end", bold=True)
    f.text(ax.X(0), ax.Y(0.82), "narrow bell", "active", 14, bold=True)
    for t, s in ((-1, "−1"), (-0.5, "−½"), (0, "0"), (0.5, "½"), (1, "1")):
        f.text(ax.X(t), 182, s, "ink", 14)
    f.text(280, 206, "time", "ink", 14)
    return f


@figure("fq-tock")
def _():
    f = Fig(560, 292, "Above, the click: a block of 0.2 microseconds. Below, on an axis that is five hundred times as long, what leaves the filter: a hump of about 220 microseconds filled with fast swings, with small ripples at both sides.")
    a = _Open(f, (24, 10, 512, 84), (-0.5, 0.5), (0, 1.2))
    f.poly([(a.X(p), a.Y(q)) for p, q in ((-0.5, 0), (-0.1, 0), (-0.1, 1), (0.1, 1), (0.1, 0), (0.5, 0))], "path", "path", 2.8)
    f.text(a.X(0.13), a.Y(0.8), "before: 1 V/m", "path", 14, "start", bold=True)
    for t, s in ((-0.5, "−0.5 µs"), (0, "0"), (0.5, "0.5 µs")):
        f.text(a.X(t), 110, s, "ink", 13, "start" if t < 0 else "end" if t > 0 else "middle")
    b = _Open(f, (24, 136, 512, 124), (-250, 250), (-1.15, 1.15))
    env = lambda t: abs(_sinc(0.009 * t))  # noqa: E731
    up = [(b.X(-250 + 2 * k), b.Y(env(-250 + 2 * k))) for k in range(251)]
    down = [(b.X(-250 + 2 * k), b.Y(-env(-250 + 2 * k))) for k in range(250, -1, -1)]
    f.poly(up + down, "active", "active", 2.2, closed=True)
    f.text(b.X(75), b.Y(0.82), "after: 0.0034 V/m", "active", 14, "start", bold=True)
    for t, s in ((-250, "−250 µs"), (-111, "−111"), (0, "0"), (111, "111"), (250, "250 µs")):
        f.text(b.X(t), 278, s, "ink", 13, "start" if t == -250 else "end" if t == 250 else "middle")
    return f


@figure("fq-wheel")
def _():
    f = Fig(292, 220, "Two humps around 880 hertz. One is about 16 hertz wide at the height 0.7, the other one is as narrow as a line.")
    ax = _Open(f, (14, 12, 264, 156), (840, 920), (0, 1.12))
    for width, colour in ((15.9, "compare"), (0.21, "active")):
        hump = lambda q, w=width: 1 / math.hypot(1, 2 * (q - 880) / w)  # noqa: E731
        if width > 1:
            _below(ax, hump, 840, 920, colour, 200)
            _curve(ax, hump, 840, 920, colour, 2.6, 200)
        else:
            _curve(ax, hump, 860, 900, colour, 2, 2000)
    f.line(ax.X(840), ax.Y(0), ax.X(920), ax.Y(0), "ink", 1.4)
    f.text(ax.X(891), ax.Y(0.8), "wheel 2", "compare", 14, "start", bold=True)
    f.text(ax.X(877), ax.Y(1.0), "wheel 1", "active", 14, "end", bold=True)
    for q in (840, 860, 880, 900, 920):
        f.text(ax.X(q), 186, str(q), "ink", 13, "start" if q == 840 else "end" if q == 920 else "middle")
    f.text(146, 210, "hertz", "ink", 14)
    return f


@figure("fq-step")
def _():
    f = Fig(560, 262, "The readings over the frequency from 8 to 50 megahertz. The curve falls from 15 to 4, jumps at 30 to 53, and falls to 32. A thin tip stands at 24 megahertz.")
    ax = _Open(f, (48, 12, 496, 196), (8, 50), (0, 58))
    for v in (0, 20, 40):
        f.line(ax.X(8), ax.Y(v), ax.X(50), ax.Y(v), "muted", 1)
        f.text(40, ax.Y(v), str(v), "ink", 13, "end")
    low, high = (lambda q: 120 / q), (lambda q: 1600 / q)
    pts = [(ax.X(8 + 22 * k / 60), ax.Y(low(8 + 22 * k / 60))) for k in range(61)]
    pts += [(ax.X(30 + 20 * k / 60), ax.Y(high(30 + 20 * k / 60))) for k in range(61)]
    f.poly(pts, "active", None, 3)
    for q, top, base in ((24, 30, low(24)),):
        f.line(ax.X(q), ax.Y(base), ax.X(q), ax.Y(top), "path", 3)
    f.text(ax.X(24), ax.Y(34), "clock", "path", 14, bold=True)
    f.text(ax.X(34.6), ax.Y(51), "?", "ink", 18, bold=True)
    for q in (10, 20, 30, 40, 50):
        f.text(ax.X(q), 226, str(q), "ink", 13)
    f.text(ax.X(29), 252, "megahertz", "ink", 14)
    f.text(56, 20, "microvolts", "ink", 14, "start")
    return f


def _slop(t, T, f0=3.62, d=0.10):
    """The tilt of the surface in the cup of problem 6, by the kicks of the acceleration."""
    a = 4 * d / T**2 / 9.81
    turn = 2 * math.pi * f0
    out = 0.0
    for start, jump in ((0, -a), (T / 2, 2 * a), (T, -a)):
        if t > start:
            out += jump * (1 - math.cos(turn * (t - start)))
    return out


@figure("fq-cups")
def _():
    f = Fig(560, 288, "Two rows over two seconds. Above, the step of 0.55 seconds: the surface tilts once to each side and is still afterwards. Below, the step of 0.83 seconds: the surface goes on tilting to and fro after the belt has stopped.")
    for r, T in enumerate((0.5525, 0.829)):
        ax = _Open(f, (60, 10 + 122 * r, 484, 112), (0, 2), (-0.3, 0.44))
        f.rect(ax.X(0), ax.Y(0.44), ax.X(T) - ax.X(0), ax.Y(-0.3) - ax.Y(0.44), "none", "compare", 0)
        f.line(ax.X(0), ax.Y(0), ax.X(2), ax.Y(0), "ink", 1.3)
        _curve(ax, lambda t: _slop(t, T), 0, 2, "active", 2.8, 400)
        f.text(ax.X(1.98), ax.Y(0.36), f"step of {'0.55' if r == 0 else '0.83'} s", "ink", 14, "end", bold=True)
        for v, s in ((0.2, "0.2"), (0, "0"), (-0.2, "−0.2")):
            f.text(52, ax.Y(v), s, "ink", 13, "end")
    for t in (0, 0.5, 1, 1.5, 2):
        f.text(ax.X(t), 254, f"{t:g}", "ink", 13)
    f.text(ax.X(1), 278, "time in seconds", "ink", 14)
    return f


@figure("fq-hair")
def _():
    f = Fig(560, 128, "A row of spots on a wall. A bright round spot in the middle, and at both sides weaker spots with dark places between them. The first dark places are 72 millimetres apart.")
    for m in range(-4, 4):
        if m in (-1, 0):
            continue
        lo, hi = 36 * m, 36 * m + 36
        xs = [lo + (hi - lo) * k / 24 for k in range(25)]
        half = [0.0 if k in (0, 24) else 15 * abs(_sinc(x / 36)) ** 0.8 for k, x in enumerate(xs)]
        f.poly([(280 + 1.8 * x, 44 - h) for x, h in zip(xs, half)] + [(280 + 1.8 * x, 44 + h) for x, h in zip(xs[::-1], half[::-1])], "active", "solid-active", 0.6, closed=True)
    xs = [-36 + 72 * k / 40 for k in range(41)]
    half = [12 * _sinc(x / 36) ** 0.8 if 0 < k < 40 else 0.0 for k, x in enumerate(xs)]
    f.poly([(280 + 1.8 * x, 44 - h) for x, h in zip(xs, half)] + [(280 + 1.8 * x, 44 + h) for x, h in zip(xs[::-1], half[::-1])], "active", "solid-active", 0.6, closed=True)
    f.dot(280, 44, "active", 19)
    for x in (-36, 36):
        f.line(280 + 1.8 * x, 54, 280 + 1.8 * x, 94, "ink", 1.6)
    f.line(280 - 60, 84, 280 + 62, 84, "ink", 1.6, arrow=True)
    f.line(280 + 60, 84, 280 - 62, 84, "ink", 1.6, arrow=True)
    f.text(280, 110, "72 mm", "ink", 15, bold=True)
    return f


@figure("fq-tent")
def _():
    f = Fig(560, 236, "Left, the tent: from 0 at 0 up to 1 at 1 and down to 0 at 2. Right, the size of its transform for k from 0 to 20: from 1 down to 0 at 2 pi, then small humps that touch the dashed curve 4 over k squared.")
    a = _Open(f, (24, 22, 190, 150), (-0.6, 2.6), (-0.05, 1.1))
    f.line(a.X(-0.6), a.Y(0), a.X(2.6), a.Y(0), "ink", 1.4)
    f.poly([(a.X(p), a.Y(q)) for p, q in ((-0.6, 0), (0, 0), (1, 1), (2, 0), (2.6, 0))], "path", None, 3)
    for v in (0, 1, 2):
        f.dot(a.X(v), a.Y(1 if v == 1 else 0), "path", 4.5)
        f.text(a.X(v), 190, str(v), "ink", 13)
    f.text(a.X(1), 222, "x", "ink", 14)
    b = _Open(f, (268, 22, 276, 150), (0, 20), (-0.05, 1.1))
    f.line(b.X(0), b.Y(0), b.X(20), b.Y(0), "ink", 1.4)
    hat = lambda k: 1.0 if k < 1e-9 else (math.sin(k / 2) / (k / 2)) ** 2  # noqa: E731
    _below(b, hat, 0, 20, "active", 300)
    _curve(b, hat, 0, 20, "active", 2.6, 300)
    f.poly([(b.X(2 + 18 * k / 90), b.Y(4 / (2 + 18 * k / 90) ** 2)) for k in range(91)], "ink", None, 1.8, dash=True)
    f.text(b.X(4.4), b.Y(0.62), "4/k²", "ink", 14, bold=True)
    for m, s in ((0, "0"), (1, "2π"), (2, "4π"), (3, "6π")):
        f.text(b.X(2 * math.pi * m), 190, s, "ink", 13)
    f.text(b.X(10), 222, "k", "ink", 14)
    return f


_HALF = (
    (250, 700, 1500, 5200, 9750, 14850, 10500, 9450, 14150, 15250),
    (250, 1150, 2800, 2850, 3650, 3500, 4000, 4800, 7500, 10000),
    (350, 1700, 4100, 4350, 4350, 4800, 12050, 13600, 11450, 12250),
    (450, 1000, 4350, 11400, 12750, 15650, 19850, 19700, 26250, 22050),
    (250, 800, 3350, 4050, 3750, 8800, 6150, 8800, 12450, 14800),
)


@figure("fq-net")
def _():
    f = Fig(560, 272, "Dots for five runs: the number of steps until half of a wave is there, over its frequency from 5 to 50. A line through the middle run rises from 250 steps at 5 to 14,800 steps at 50. The dots of a single frequency lie far apart.")
    ax = _Open(f, (74, 12, 470, 196), (0, 52), (0, 27500))
    for v in (0, 10000, 20000):
        f.line(ax.X(0), ax.Y(v), ax.X(52), ax.Y(v), "muted", 1)
        f.text(66, ax.Y(v), f"{v:,}", "ink", 13, "end")
    middle = [sorted(run[k] for run in _HALF)[2] for k in range(10)]
    f.poly([(ax.X(5 * k + 5), ax.Y(v)) for k, v in enumerate(middle)], "active", None, 3)
    for run in _HALF:
        for k, v in enumerate(run):
            f.dot(ax.X(5 * k + 5), ax.Y(v), "path", 3.4)
    for q in (5, 10, 20, 30, 40, 50):
        f.text(ax.X(q), 226, str(q), "ink", 13)
    f.text(ax.X(26), 254, "swings of the wave", "ink", 14)
    f.text(82, 20, "steps", "ink", 14, "start")
    return f



# -- 17.5 rules-of-the-transform --------------------------------------------------------------

def _climb(f, T, r=0.1, steps=600):
    """Size of the transform of a hum that climbs by r hertz a second, in a piece of T seconds, f from its middle."""
    h = T / steps
    z = sum(cmath.exp(1j * math.pi * (r * t * t - 2 * f * t)) for t in ((k + 0.5) * h - T / 2 for k in range(steps)))
    return abs(z) * h


def _woken(x, soft, B=4.258, per=0.8516, steps=400):
    """How strongly a push that ends at its second zeros wakes the place x (millimetres from the middle)."""
    h = 4 / B / steps
    total = 0.0
    for k in range(steps):
        t = (k + 0.5) * h - 2 / B
        w = 0.5 + 0.5 * math.cos(math.pi * B * t / 2) if soft else 1.0
        total += B * _sinc(B * t) * w * math.cos(2 * math.pi * per * x * t)
    return total * h


@figure("rl-tape")
def _():
    f = Fig(560, 236, "The sizes of the waves from 0 to 200 hertz. Tall thin lines stand at 61, 122 and 183 hertz, the first one is the highest. A dashed line marks 50 hertz.")
    ax = _Open(f, (30, 12, 514, 170), (0, 200), (0, 1.15))
    noise = lambda q: 0.05 + 0.02 * math.sin(0.9 * q) * math.sin(2.3 * q + 1) + 0.012 * math.sin(5.1 * q)  # noqa: E731
    f.line(ax.X(50), ax.Y(0), ax.X(50), ax.Y(0.95), "compare", 2.4, dash=True)
    _curve(ax, noise, 0, 200, "muted", 1.6, 500)
    for q, top in ((61, 1.0), (122, 0.42), (183, 0.2)):
        f.poly([(ax.X(q - 1.2), ax.Y(0.05)), (ax.X(q), ax.Y(top)), (ax.X(q + 1.2), ax.Y(0.05))], "path", None, 2.8)
    f.line(ax.X(0), ax.Y(0), ax.X(200), ax.Y(0), "ink", 1.3)
    f.text(ax.X(63), ax.Y(0.98), "today: 61", "path", 14, "start", bold=True)
    f.text(ax.X(48), ax.Y(0.86), "it was: 50", "compare", 14, "end", bold=True)
    for q in (0, 61, 122, 183):
        f.text(ax.X(q), 201, str(q), "ink", 13)
    f.text(ax.X(100), 226, "hertz", "ink", 14)
    return f


@figure("rl-later")
def _():
    f = Fig(560, 226, "Two rows of six arrows for the frequencies 0 to 5. In the upper row all point to the right. In the lower row each one is turned further to the right than the one before, by 36 degrees each time.")
    for n in range(6):
        x = 84 + 88 * n
        for y, turn in ((44, 0.0), (134, -0.1 * n)):
            f.circle(x, y, 32, "muted", None, 1.2)
            z = cmath.exp(2j * math.pi * turn)
            _arrow(f, x, y, z, 30, "path" if y < 90 else "active", 3)
        f.text(x, 188, str(n), "ink", 13)
    f.text(20, 44, "now", "path", 14, bold=True)
    f.text(20, 134, "later", "active", 14, bold=True)
    f.text(304, 214, "frequency in hertz", "ink", 14)
    return f


@figure("rl-fast")
def _():
    f = Fig(560, 268, "Above, a tent that lasts from −1 to 1, and its transform with a middle hump from −1 to 1 of the height 1. Below, a tent from −½ to ½, and its transform with a middle hump from −2 to 2 of the height ½.")
    for r, a in enumerate((1, 2)):
        y = 8 + 112 * r
        p = _Open(f, (16, y, 230, 96), (-2, 2), (-0.06, 1.15))
        q = _Open(f, (300, y, 244, 96), (-4, 4), (-0.06, 1.15))
        for ax, m in ((p, 2), (q, 4)):
            f.line(ax.X(-m), ax.Y(0), ax.X(m), ax.Y(0), "ink", 1.3)
        f.poly([(p.X(t), p.Y(v)) for t, v in ((-2, 0), (-1 / a, 0), (0, 1), (1 / a, 0), (2, 0))], "path", None, 2.8)
        hat = lambda v, a=a: _sinc(v / a) ** 2 / a  # noqa: E731
        _below(q, hat, -4, 4, "active", 240)
        _curve(q, hat, -4, 4, "active", 2.6, 240)
        f.text(p.X(-1.95), p.Y(0.9), "g(t)" if a == 1 else "g(2t)", "ink", 14, "start", bold=True)
    for t in (-2, -1, 0, 1, 2):
        f.text(p.X(t), 232, str(t).replace("-", "−"), "ink", 13)
    for v in (-4, -2, 0, 2, 4):
        f.text(q.X(v), 232, str(v).replace("-", "−"), "ink", 13)
    f.text(p.X(0), 258, "time", "ink", 14)
    f.text(q.X(0), 258, "frequency", "ink", 14)
    return f


@figure("rl-move")
def _():
    f = Fig(560, 268, "Above, a bell in time and its transform, a bell around 0 with the height 1. Below, the bell filled with swings, and its transform: two bells of half the height, around −5 and 5.")
    for r in (0, 1):
        y = 8 + 112 * r
        p = _Open(f, (16, y, 230, 96), (-1.6, 1.6), (-1.1, 1.1) if r else (-0.06, 1.15))
        q = _Open(f, (300, y, 244, 96), (-8, 8), (-0.06, 1.15))
        f.line(p.X(-1.6), p.Y(0), p.X(1.6), p.Y(0), "ink", 1.3)
        f.line(q.X(-8), q.Y(0), q.X(8), q.Y(0), "ink", 1.3)
        bell = lambda t: math.exp(-math.pi * t * t)  # noqa: E731
        if r:
            _curve(p, bell, -1.6, 1.6, "muted", 1.6, 100)
            _curve(p, lambda t: -bell(t), -1.6, 1.6, "muted", 1.6, 100)
            _curve(p, lambda t: bell(t) * math.cos(10 * math.pi * t), -1.6, 1.6, "path", 2.4, 500)
            hat = lambda v: 0.5 * bell(v - 5) + 0.5 * bell(v + 5)  # noqa: E731
        else:
            _curve(p, bell, -1.6, 1.6, "path", 2.8, 120)
            hat = bell
        _below(q, hat, -8, 8, "active", 320)
        _curve(q, hat, -8, 8, "active", 2.6, 320)
    for t in (-1, 0, 1):
        f.text(p.X(t), 232, str(t).replace("-", "−"), "ink", 13)
    for v in (-5, 0, 5):
        f.text(q.X(v), 232, str(v).replace("-", "−"), "ink", 13)
    f.text(p.X(0), 258, "time", "ink", 14)
    f.text(q.X(0), 258, "frequency", "ink", 14)
    return f


@figure("rl-kicks")
def _():
    f = Fig(560, 206, "Three pictures. A tent from −1 to 1. Its slope, 1 on the left half and −1 on the right half. The slope of the slope: a kick up at −1, a kick down of double length at 0, and a kick up at 1.")
    for k, name in enumerate(("tent", "slope", "slope of the slope")):
        ax = _Open(f, (12 + 184 * k, 30, 168, 128), (-1.5, 1.5), (-2.2, 1.5))
        f.line(ax.X(-1.5), ax.Y(0), ax.X(1.5), ax.Y(0), "ink", 1.3)
        if k == 0:
            f.poly([(ax.X(t), ax.Y(v)) for t, v in ((-1.5, 0), (-1, 0), (0, 1), (1, 0), (1.5, 0))], "path", None, 3)
        elif k == 1:
            f.poly([(ax.X(t), ax.Y(v)) for t, v in ((-1.5, 0), (-1, 0), (-1, 1), (0, 1), (0, -1), (1, -1), (1, 0), (1.5, 0))], "path", None, 3)
        else:
            for t, v in ((-1, 1), (0, -2), (1, 1)):
                f.line(ax.X(t), ax.Y(0), ax.X(t), ax.Y(v), "active", 3.4, arrow=True)
                f.text(ax.X(t) + 14, ax.Y(0.62 * v), str(v).replace("-", "−"), "active", 14, bold=True)
        f.text(ax.X(0), 14, name, "ink", 14, bold=True)
        for t in (-1, 0, 1):
            f.text(ax.X(t), 176, str(t).replace("-", "−"), "ink", 13)
    f.text(280, 198, "time", "ink", 14)
    return f


@figure("rl-energy")
def _():
    f = Fig(560, 202, "On the left the square of the block: 1 from −½ to ½. On the right the square of its transform: a hump from −1 to 1 with the height 1, and tiny humps beside it.")
    p = _Open(f, (16, 12, 200, 136), (-1.5, 1.5), (0, 1.12))
    q = _Open(f, (268, 12, 276, 136), (-3, 3), (0, 1.12))
    f.poly([(p.X(-0.5), p.Y(0)), (p.X(-0.5), p.Y(1)), (p.X(0.5), p.Y(1)), (p.X(0.5), p.Y(0))], "none", "path", 0, closed=True)
    f.poly([(p.X(t), p.Y(v)) for t, v in ((-1.5, 0), (-0.5, 0), (-0.5, 1), (0.5, 1), (0.5, 0), (1.5, 0))], "path", None, 3)
    hat = lambda v: _sinc(v) ** 2  # noqa: E731
    _below(q, hat, -3, 3, "active", 240)
    _curve(q, hat, -3, 3, "active", 2.8, 240)
    f.line(q.X(-3), q.Y(0), q.X(3), q.Y(0), "ink", 1.3)
    f.text(p.X(0), p.Y(0.5), "1", "ink", 16, bold=True)
    f.text(q.X(0), q.Y(0.36), "0.90", "ink", 14, bold=True)
    for t, s in ((-0.5, "−½"), (0.5, "½")):
        f.text(p.X(t), 166, s, "ink", 13)
    for v in (-3, -2, -1, 0, 1, 2, 3):
        f.text(q.X(v), 166, str(v).replace("-", "−"), "ink", 13)
    f.text(p.X(0), 192, "time", "ink", 14)
    f.text(q.X(0), 192, "frequency", "ink", 14)
    return f


@figure("rl-tiles")
def _():
    f = Fig(560, 258, "A plane with time to the right and frequency upwards. Three tiles of equal area: a tall narrow one, a square one and a flat long one. A larger slanted patch belongs to a gliding tone.")
    x0, y0 = 44, 214
    f.line(x0, y0, 548, y0, "ink", 1.6, arrow=True)
    f.line(x0, y0, x0, 12, "ink", 1.6, arrow=True)
    f.text(544, 232, "time", "ink", 14, "end")
    f.text(56, 14, "frequency", "ink", 14, "start")
    for x, y, w, h, name in ((74, 40, 20, 160, "click"), (138, 104, 56, 57, "short tone"), (228, 164, 160, 20, "long tone")):
        f.rect(x, y, w, h, "path", "path", 2)
        f.text(x + w / 2, y - 12 if name != "click" else y + h / 2, name if name != "click" else "", "path", 14, bold=True)
    f.text(106, 60, "click", "path", 14, "start", bold=True)
    f.poly([(420, 38), (446, 38), (536, 178), (510, 178)], "active", "active", 2, closed=True)
    f.text(410, 60, "glide", "active", 14, "end", bold=True)
    f.text(296, 246, "the three tiles have the same area", "ink", 13)
    return f


@figure("rl-comb")
def _():
    f = Fig(560, 176, "The square of a transform as a curve. Under it a comb of equally spaced places, and the same comb moved to the right by a third of a gap. An arrow shows one whole gap.")
    ax = _Open(f, (20, 10, 524, 116), (-3, 3), (0, 1.32))
    hat = lambda v: math.exp(-1.1 * v * v) * (1 + 0.35 * math.sin(2.2 * v + 0.5))  # noqa: E731
    _curve(ax, hat, -3, 3, "ink", 2, 200)
    f.line(ax.X(-3), ax.Y(0), ax.X(3), ax.Y(0), "ink", 1.3)
    for k in range(-5, 6):
        v = 0.5 * k
        f.line(ax.X(v), ax.Y(0), ax.X(v), ax.Y(hat(v)), "path", 3)
        w = v + 0.16
        f.line(ax.X(w), ax.Y(0), ax.X(w), ax.Y(hat(w)), "active", 2.2, dash=True)
    f.line(ax.X(0.5), 142, ax.X(1.0), 142, "active", 2.4, arrow=True)
    f.text(ax.X(1.06), 142, "one gap, 1/L", "active", 14, "start", bold=True)
    f.text(ax.X(-1.9), 142, "places n/L", "path", 14, bold=True)
    f.text(280, 168, "frequency", "ink", 14)
    return f


@figure("rl-glide")
def _():
    f = Fig(560, 208, "Three pictures of the size over the frequency, from 1.5 hertz below the middle to 1.5 above. For 1 second a broad hump. For 4 seconds a narrow one. For 20 seconds a broad flat plateau with ripples.")
    for k, T in enumerate((1, 4, 20)):
        ax = _Open(f, (12 + 184 * k, 30, 168, 122), (-1.5, 1.5), (0, 1.12))
        vals = [_climb(-1.5 + 3 * j / 150, T) for j in range(151)]
        top = max(vals)
        fn = lambda v, vals=vals, top=top: vals[min(150, max(0, round((v + 1.5) * 50)))] / top  # noqa: E731
        _below(ax, fn, -1.5, 1.5, "active", 150)
        _curve(ax, fn, -1.5, 1.5, "active", 2.6, 150)
        f.line(ax.X(-1.5), ax.Y(0), ax.X(1.5), ax.Y(0), "ink", 1.3)
        f.text(ax.X(0), 14, f"{T} second" + ("s" if T > 1 else ""), "ink", 14, bold=True)
        for v, s in ((-1, "63"), (0, "64"), (1, "65")):
            f.text(ax.X(v), 171, s, "ink", 13)
    f.text(280, 198, "hertz", "ink", 14)
    return f


@figure("rl-slice")
def _():
    f = Fig(292, 330, "Above, two pushes over the time from −0.5 to 0.5 milliseconds: one ends hard, one fades out. Below, the strength over the place from −6 to 6 millimetres: the hard push gives a block with horns, the gentle one a smooth hump with softer edges.")
    B = 4.258
    ax = _Open(f, (10, 8, 272, 112), (-0.56, 0.56), (-0.3, 1.1))
    f.line(ax.X(-0.56), ax.Y(0), ax.X(0.56), ax.Y(0), "ink", 1.3)
    end = 2 / B
    _curve(ax, lambda t: _sinc(B * t), -end, end, "path", 2.6, 160)
    _curve(ax, lambda t: _sinc(B * t) * (0.5 + 0.5 * math.cos(math.pi * B * t / 2)), -end, end, "active", 2.6, 160)
    for t, s in ((-0.47, "−0.47"), (0, "0"), (0.47, "0.47")):
        f.text(ax.X(t), 136, s, "ink", 13)
    f.text(ax.X(0), 156, "milliseconds", "ink", 13)
    bx = _Open(f, (10, 172, 272, 112), (-6, 6), (-0.15, 1.2))
    f.rect(bx.X(-2.5), bx.Y(1), bx.X(2.5) - bx.X(-2.5), bx.Y(0) - bx.Y(1), "none", "muted", 0)
    f.line(bx.X(-6), bx.Y(0), bx.X(6), bx.Y(0), "ink", 1.3)
    _curve(bx, lambda x: _woken(x, False), -6, 6, "path", 2.6, 120)
    _curve(bx, lambda x: _woken(x, True), -6, 6, "active", 2.6, 120)
    for x in (-5, -2.5, 0, 2.5, 5):
        f.text(bx.X(x), 300, f"{x:g}".replace("-", "−"), "ink", 13)
    f.text(bx.X(0), 320, "millimetres", "ink", 13)
    f.text(ax.X(0.2), ax.Y(0.86), "hard end", "path", 13, "start", bold=True)
    f.text(ax.X(-0.2), ax.Y(0.86), "soft end", "active", 13, "end", bold=True)
    return f


@figure("rl-bat")
def _():
    f = Fig(560, 316, "Above, pitch against time: two slanted parallel lines fall from 90 to 30 kilohertz during 3 milliseconds, very close beside each other. Below, on the same time axis, two thin spikes, 0.23 milliseconds apart.")
    ax = _Open(f, (60, 14, 484, 156), (0, 4), (20, 96))
    for v in (30, 60, 90):
        f.line(ax.X(0), ax.Y(v), ax.X(4), ax.Y(v), "muted", 1)
        f.text(52, ax.Y(v), str(v), "ink", 13, "end")
    for start, colour in ((0.3, "path"), (0.533, "active")):
        f.line(ax.X(start), ax.Y(90), ax.X(start + 3), ax.Y(30), colour, 3)
    f.text(ax.X(1.02), ax.Y(66), "moth", "path", 14, "end", bold=True)
    f.text(ax.X(2.15), ax.Y(66), "wall", "active", 14, "start", bold=True)
    f.text(66, 10, "kilohertz", "ink", 13, "start")
    bx = _Open(f, (60, 196, 484, 66), (0, 4), (0, 1.1))
    f.line(bx.X(0), bx.Y(0), bx.X(4), bx.Y(0), "ink", 1.3)
    for start, colour, top in ((3.3, "path", 1), (3.533, "active", 0.8)):
        f.poly([(bx.X(start - 0.017), bx.Y(0)), (bx.X(start), bx.Y(top)), (bx.X(start + 0.017), bx.Y(0))], colour, None, 2.6)
    f.text(bx.X(3.16), bx.Y(0.6), "each wave has waited", "ink", 14, "end")
    for t in (0, 1, 2, 3, 4):
        f.text(bx.X(t), 280, str(t), "ink", 13)
    f.text(bx.X(2), 306, "milliseconds", "ink", 14)
    return f


@figure("rl-voice")
def _():
    f = Fig(292, 262, "Above, the waves of a voice from 300 to 3,000 hertz: strong at the low end, weak at the high end. Below, the same shape mirrored: weak at the low end, strong at the high end.")
    voice = lambda q: 0.0 if q < 300 or q > 3000 else min(1, (q - 300) / 150) * min(1, (3000 - q) / 150) * (0.95 * math.exp(-(q - 300) / 900) + 0.1)  # noqa: E731
    for r, fn in enumerate((voice, lambda q: voice(3300 - q))):
        ax = _Open(f, (10, 8 + 106 * r, 272, 92), (0, 3600), (0, 1.0))
        colour = "path" if r == 0 else "active"
        _below(ax, fn, 0, 3600, colour, 180)
        _curve(ax, fn, 0, 3600, colour, 2.6, 180)
        f.line(ax.X(0), ax.Y(0), ax.X(3600), ax.Y(0), "ink", 1.3)
        f.text(ax.X(1650), ax.Y(0.82), "the voice" if r == 0 else "behind the box", colour, 14, bold=True)
    for q, s in ((300, "300"), (3000, "3,000")):
        f.text(ax.X(q), 224, s, "ink", 13)
    f.text(ax.X(1650), 250, "hertz", "ink", 14)
    return f


@figure("rl-reeds")
def _():
    f = Fig(560, 236, "Three tiles in a plane with time to the right and distance from the own pitch upwards. The first is short and high, the second twice as long and half as high, the third four times as long and a quarter as high.")
    x0, y0 = 44, 192
    f.line(x0, y0, 548, y0, "ink", 1.6, arrow=True)
    f.line(x0, y0, x0, 12, "ink", 1.6, arrow=True)
    for x, w, h, name in ((62, 58, 156, "1"), (148, 116, 78, "2"), (292, 232, 39, "4")):
        f.rect(x, y0 - h, w, h, "path", "path", 2)
        f.text(x + w / 2, y0 - h / 2, "0.55", "ink", 14, bold=True)
        f.text(x + w / 2, y0 + 16, name, "ink", 13)
    f.text(56, 14, "tuning width", "ink", 14, "start")
    f.text(296, 230, "decay time", "ink", 14)
    return f


@figure("rl-pair")
def _():
    f = Fig(560, 226, "Two curves over the time from −6 to 6. The first is a hump with the height 1 at 0. The second runs through 0, is negative on the left and positive on the right, with its highest point ½ at 1, and falls off slowly.")
    ax = _Open(f, (16, 10, 528, 162), (-6, 6), (-0.62, 1.1))
    f.line(ax.X(-6), ax.Y(0), ax.X(6), ax.Y(0), "ink", 1.3)
    f.line(ax.X(0), ax.Y(-0.62), ax.X(0), ax.Y(1.1), "muted", 1.2)
    _curve(ax, lambda t: 1 / (1 + t * t), -6, 6, "path", 2.8, 240)
    _curve(ax, lambda t: t / (1 + t * t), -6, 6, "active", 2.8, 240)
    f.text(ax.X(-0.95), ax.Y(0.86), "s = 1/(1 + t²)", "path", 14, "end", bold=True)
    f.text(ax.X(2.1), ax.Y(0.58), "σ = t/(1 + t²)", "active", 14, "start", bold=True)
    for t in (-6, -4, -2, 0, 2, 4, 6):
        f.text(ax.X(t), 190, str(t).replace("-", "−"), "ink", 13)
    f.text(ax.X(0), 217, "time", "ink", 14)
    return f


# -- 17.6 convolution --------------------------------------------------------------

def _fold(g, h):
    """The convolution of two lists."""
    out = [0.0] * (len(g) + len(h) - 1)
    for i, a in enumerate(g):
        for j, b in enumerate(h):
            out[i + j] += a * b
    return out


def _stack(f, x, base, parts, wide, unit):
    """One bar made of several pieces, each a pair of value and colour. Gives back the upper end."""
    y = base
    for v, colour in parts:
        if v > 0:
            f.rect(x, y - v * unit, wide, v * unit, colour, colour, 1.6)
            y -= v * unit
    return y


@figure("cn-copies")
def _():
    f = Fig(560, 292, "Above, the song: a bar of 3 in beat 0, nothing in beat 1, a bar of 2 in beat 2. Below, what is heard: 12, 6, 11, 4 and 2. The bar of beat 2 is made of 3 from the first copy and 8 from the second one.")
    x0, step, wide = 118, 88, 56
    f.text(14, 44, "the song", "ink", 14, "start", bold=True)
    f.text(14, 178, "heard", "ink", 14, "start", bold=True)
    for n, (v, colour) in enumerate(((3, "path"), (0, "path"), (2, "active"))):
        x = x0 + step * n
        _stack(f, x, 74, [(v, colour)], wide, 16)
        f.text(x + wide / 2, 74 - 16 * v - 11, str(v), colour if v else "ink", 15, bold=True)
    f.line(x0 - 14, 74, x0 + 5 * step - 18, 74, "ink", 1.4)
    first, second = (12, 6, 3, 0, 0), (0, 0, 8, 4, 2)
    for n in range(5):
        x = x0 + step * n
        top = _stack(f, x, 246, [(first[n], "path"), (second[n], "active")], wide, 10.5)
        f.text(x + wide / 2, top - 11, str(first[n] + second[n]), "ink", 15, bold=True)
        if first[n] and second[n]:
            f.text(x + wide / 2, 246 - 5.25 * first[n], str(first[n]), "path", 14, bold=True)
            f.text(x + wide / 2, 246 - 10.5 * first[n] - 5.25 * second[n], str(second[n]), "active", 14, bold=True)
        f.text(x + wide / 2, 262, str(n), "ink", 13)
    f.line(x0 - 14, 246, x0 + 5 * step - 18, 246, "ink", 1.4)
    f.text(x0 + 2 * step + wide / 2, 282, "beat", "ink", 14)
    return f


@figure("cn-strip")
def _():
    f = Fig(560, 204, "The song 3, 0, 2 in three boxes. Below it a strip with the answer turned round, 1, 2, 4, which lies so that the 4 is below the 2. Below each pair stands the product: 3, 0 and 8. The sum is 11. An arrow says that the strip moves to the right.")
    x0, w = 150, 72
    f.text(136, 34, "song", "path", 14, "end", bold=True)
    f.text(136, 88, "strip", "active", 14, "end", bold=True)
    f.text(136, 142, "products", "ink", 14, "end", bold=True)
    for n in range(5):
        x = x0 + w * n
        s = ("3", "0", "2", "", "")[n]
        f.rect(x, 14, w, 40, "path" if s else "muted", "path" if s else None, 1.8 if s else 1)
        if s:
            f.text(x + w / 2, 34, s, "ink", 17, bold=True)
        f.text(x + w / 2, 186, str(n), "ink", 13)
    for n, s in enumerate(("1", "2", "4")):
        x = x0 + w * n
        f.rect(x, 68, w, 40, "active", "active", 1.8)
        f.text(x + w / 2, 88, s, "ink", 17, bold=True)
        f.text(x + w / 2, 142, ("3", "0", "8")[n], "ink", 17, bold=True)
        if n < 2:
            f.text(x + w, 142, "+", "ink", 16)
    f.text(x0 + 3 * w + 6, 142, "= 11", "ink", 17, "start", bold=True)
    f.line(x0 + 3 * w + 14, 88, x0 + 4 * w + 4, 88, "active", 3, arrow=True)
    f.text(x0 + 4 * w + 12, 88, "push on", "active", 14, "start", bold=True)
    f.text(136, 186, "beat", "ink", 14, "end")
    return f


@figure("cn-slide")
def _():
    f = Fig(560, 274, "Three small pictures of two blocks. In the first the moving block covers three tenths of the other one, in the second all of it, in the third half of it. Below, the tent with the three values 0.3, 1 and 0.5 marked.")
    for k, (t, area) in enumerate(((0.3, 0.3), (1.0, 1.0), (1.5, 0.5))):
        ax = _Open(f, (14 + 184 * k, 12, 164, 84), (-1, 2.4), (0, 1.35))
        lo, hi = max(0, t - 1), min(1, t)
        f.poly([(ax.X(u), ax.Y(v)) for u, v in ((lo, 0), (lo, 1), (hi, 1), (hi, 0))], "none", "done", 0, closed=True)
        f.poly([(ax.X(u), ax.Y(v)) for u, v in ((0, 0), (0, 1), (1, 1), (1, 0))], "path", None, 2.8)
        f.poly([(ax.X(u), ax.Y(v)) for u, v in ((t - 1, 0), (t - 1, 1), (t, 1), (t, 0))], "active", None, 2.8, dash=True)
        f.line(ax.X(-1), ax.Y(0), ax.X(2.4), ax.Y(0), "ink", 1.3)
        f.text(ax.X(0.7), 112, f"overlap {area:g}", "done", 14, bold=True)
    ax = _Open(f, (110, 134, 340, 96), (-0.5, 2.5), (0, 1.2))
    f.poly([(ax.X(u), ax.Y(v)) for u, v in ((-0.5, 0), (0, 0), (1, 1), (2, 0), (2.5, 0))], "ink", None, 2.8)
    f.line(ax.X(-0.5), ax.Y(0), ax.X(2.5), ax.Y(0), "ink", 1.3)
    for t, v in ((0.3, 0.3), (1.0, 1.0), (1.5, 0.5)):
        f.line(ax.X(t), ax.Y(0), ax.X(t), ax.Y(v), "done", 2, dash=True)
        f.dot(ax.X(t), ax.Y(v), "done", 5)
    for t in (0, 1, 2):
        f.text(ax.X(t), 246, str(t), "ink", 13)
    f.text(ax.X(1), 268, "how far the block has been pushed", "ink", 14)
    return f


@figure("cn-roads")
def _():
    f = Fig(560, 236, "Two rows of boxes. Above: song g and hall h, joined by a star, give what is heard, y. Below: the transforms of g and h, joined by a multiplication sign, give the transform of y. Arrows lead down on the left and up on the right.")
    for y, names, sign, colour in ((44, ("song g", "hall h", "heard y"), "∗", "path"), (184, ("waves of g", "waves of h", "waves of y"), "×", "active")):
        for x, s in zip((14, 184, 420), names):
            f.rect(x, y - 24, 126, 48, colour, colour, 2)
            f.text(x + 63, y, s, "ink", 14.5, bold=True)
        f.text(162, y, sign, colour, 22, bold=True)
        f.line(322, y, 408, y, colour, 3, arrow=True)
    f.text(364, 26, "convolution", "path", 13.5, bold=True)
    f.text(364, 208, "product", "active", 13.5, bold=True)
    for x in (77, 247):
        f.line(x, 74, x, 152, "ink", 2.4, arrow=True)
    f.line(483, 154, 483, 76, "ink", 2.4, arrow=True)
    f.text(162, 114, "there", "ink", 14)
    f.text(470, 114, "and back", "ink", 14, "end")
    return f


@figure("cn-mean")
def _():
    f = Fig(560, 262, "A curve that falls from 1 at 0 swings to 0 at 1 swing, is negative between 1 and 2 swings with the lowest value −0.22, is 0 at 2 and slightly positive up to 3. A small picture on the right shows a wave and its mean: where the wave has its top, the mean has a valley.")
    ax = _Open(f, (44, 14, 500, 190), (0, 3), (-0.34, 1.05))
    f.poly([(ax.X(1 + k / 60), ax.Y(_sinc(1 + k / 60))) for k in range(61)], "none", "warn", 0, closed=True)
    f.line(ax.X(0), ax.Y(0), ax.X(3), ax.Y(0), "ink", 1.3)
    _curve(ax, _sinc, 0, 3, "path", 3, 240)
    for v in (0, 1):
        f.text(36, ax.Y(v), str(v), "ink", 13, "end")
    for n in range(4):
        f.line(ax.X(n), ax.Y(0) - 4, ax.X(n), ax.Y(0) + 4, "ink", 1.3)
        f.text(ax.X(n), 222, str(n), "ink", 13)
    f.text(ax.X(1.5), ax.Y(-0.3), "upside down", "warn", 14, bold=True)
    f.text(ax.X(1.5), 250, "swings in the piece over which the mean is taken", "ink", 14)
    q = _Open(f, (258, 18, 286, 84), (0, 3), (-1.1, 1.1))
    f.line(q.X(0), q.Y(0), q.X(3), q.Y(0), "muted", 1.2)
    _curve(q, lambda x: math.cos(2 * math.pi * x), 0, 3, "muted", 2.2, 200)
    _curve(q, lambda x: -0.2122 * math.cos(2 * math.pi * x), 0, 3, "warn", 3, 200)
    return f


@figure("cn-bells")
def _():
    f = Fig(560, 176, "Three pictures. A block of the width 1. A tent of the width 2. A round hill of the width 3, on which a dashed bell lies almost exactly.")
    three = lambda x: 0.75 - x * x if abs(x) < 0.5 else 0.5 * (1.5 - abs(x)) ** 2 if abs(x) < 1.5 else 0.0  # noqa: E731
    for k in range(3):
        ax = _Open(f, (12 + 184 * k, 12, 168, 112), (-1.9, 1.9), (0, 1.1))
        if k == 0:
            f.poly([(ax.X(x), ax.Y(y)) for x, y in ((-1.9, 0), (-0.5, 0), (-0.5, 1), (0.5, 1), (0.5, 0), (1.9, 0))], "path", None, 3)
        elif k == 1:
            f.poly([(ax.X(x), ax.Y(y)) for x, y in ((-1.9, 0), (-1, 0), (0, 1), (1, 0), (1.9, 0))], "path", None, 3)
        else:
            _curve(ax, three, -1.9, 1.9, "path", 3, 160)
            f.poly([(ax.X(-1.9 + 0.038 * j), ax.Y(math.exp(-2 * (-1.9 + 0.038 * j) ** 2) * 0.7979)) for j in range(101)], "warn", None, 2.2, dash=True)
        f.line(ax.X(-1.9), ax.Y(0), ax.X(1.9), ax.Y(0), "ink", 1.3)
        for x in (-1, 0, 1):
            f.text(ax.X(x), 140, str(x).replace("-", "−"), "ink", 13)
        f.text(ax.X(0), 164, ("once", "twice", "three times")[k], "ink", 14, bold=True)
    return f


@figure("cn-divide")
def _():
    f = Fig(560, 262, "Against the swings from 0 to 3: the size of the blur, a low curve with zeros at 1, 2 and 3. One divided by it, which shoots up beside these places. And the careful division, which stays below 6 and falls to 0 at the zeros.")
    ax = _Open(f, (44, 14, 500, 190), (0, 3), (0, 10))
    f.line(ax.X(0), ax.Y(0), ax.X(3), ax.Y(0), "ink", 1.3)
    size = lambda x: abs(_sinc(x))  # noqa: E731
    for a, b in ((0, 1), (1, 2), (2, 3)):
        pts = [(x, 1 / size(x)) for x in (a + (b - a) * k / 400 for k in range(401)) if size(x) > 0.1]
        if pts:
            f.poly([(ax.X(x), ax.Y(v)) for x, v in pts], "warn", None, 2.8)
    f.poly([(ax.X(k / 200), ax.Y(size(k / 200) / (size(k / 200) ** 2 + 0.01))) for k in range(601)], "done", None, 2.8, dash=True)
    _curve(ax, size, 0, 3, "path", 3, 300)
    for v in (0, 5, 10):
        f.text(36, ax.Y(v), str(v), "ink", 13, "end")
    for n in range(4):
        f.text(ax.X(n), 222, str(n), "ink", 13)
    f.text(ax.X(0.08), ax.Y(2.3), "1/blur", "warn", 14, "start", bold=True)
    f.text(ax.X(0.08), ax.Y(0.45), "blur", "path", 14, "start", bold=True)
    f.text(ax.X(1.5), ax.Y(6.2), "careful", "done", 14, bold=True)
    f.text(ax.X(1.5), 250, "swings in the length of the blur", "ink", 14)
    return f


@figure("cn-hall")
def _():
    f = Fig(560, 330, "Two pictures over six seconds. Above, syllables of a quarter of a second: the total energy rises to 1, and each syllable is a thin layer that is soon covered by the next ones. Below, notes of two seconds: each layer grows to more than nine tenths before the next one begins.")
    tau = 11 / math.log(1e6)
    for r, long in enumerate((0.25, 2.0)):
        ax = _Open(f, (44, 14 + 152 * r, 500, 118), (0, 6), (0, 1.05))
        count = round(6 / long)

        def layer(j, t, long=long):
            a = max(0.0, t - j * long)
            b = max(0.0, t - (j + 1) * long)
            return math.exp(-b / tau) - math.exp(-a / tau) if a > 0 else 0.0

        times = [6 * k / 360 for k in range(361)]
        below = [0.0] * len(times)
        for j in range(count - 1, -1, -1):
            top = [b + layer(j, t) for b, t in zip(below, times)]
            colour = ("path", "active", "done", "compare")[j % 4]
            f.poly([(ax.X(t), ax.Y(v)) for t, v in zip(times, top)] + [(ax.X(t), ax.Y(v)) for t, v in reversed(list(zip(times, below)))], colour, colour, 1, closed=True)
            below = top
        f.line(ax.X(0), ax.Y(0), ax.X(6), ax.Y(0), "ink", 1.3)
        for v in (0, 1):
            f.text(36, ax.Y(v), str(v), "ink", 13, "end")
        for t in range(0, 7):
            f.text(ax.X(t), 14 + 152 * r + 132, str(t), "ink", 13, "end" if t == 6 else "middle")
    f.text(294, 320, "seconds", "ink", 14)
    return f


@figure("cn-bridge")
def _():
    f = Fig(560, 236, "Two waves over four weeks. The true numbers go from 5,500 on Wednesdays to about 2,650 at the weekend. The mean of eleven days goes from 3,700 on Wednesdays to 4,280 at the weekend: it stands on its head.")
    ax = _Open(f, (58, 12, 486, 166), (0, 28), (2200, 5800))
    for v in (3000, 4000, 5000):
        f.line(ax.X(0), ax.Y(v), ax.X(28), ax.Y(v), "muted", 1)
        f.text(50, ax.Y(v), f"{v:,}", "ink", 13, "end")
    true = lambda t: 4000 + 1500 * math.cos(2 * math.pi * t / 7)  # noqa: E731
    f.poly([(ax.X(t), ax.Y(true(t))) for t in range(29)], "path", None, 2.2)
    for t in range(29):
        f.dot(ax.X(t), ax.Y(true(t)), "path", 3.4)
    f.poly([(ax.X(t), ax.Y(4000 - 306.4 * math.cos(2 * math.pi * t / 7))) for t in range(29)], "warn", None, 3.4)
    for k in range(4):
        f.text(ax.X(7 * k), 196, "Wed", "ink", 13, "start" if k == 0 else "middle")
        f.text(ax.X(7 * k + 3.5), 214, "weekend", "muted", 13)
    return f


@figure("cn-plate")
def _():
    import random

    f = Fig(560, 348, "Four rows. First, nine thin strokes. Second, a flat hilly line in which no stroke can be seen. Third, a wild zigzag between minus 1 and 2. Fourth, a line with a clear peak at the place of each stroke.")
    N, W = 120, 10
    starts = (30, 37, 46, 50, 61, 67, 72, 83, 88)
    g = [1.0 if any(a <= i < a + 2 for a in starts) else 0.0 for i in range(N)]
    turn = [cmath.exp(-2j * math.pi * k / N) for k in range(N)]
    there = lambda v: [sum(x * turn[k * n % N] for n, x in enumerate(v)) for k in range(N)]  # noqa: E731
    back = lambda c: [sum(x * turn[-k * n % N] for k, x in enumerate(c)).real / N for n in range(N)]  # noqa: E731
    G, H = there(g), there([1 / W] * W + [0] * (N - W))
    dice = random.Random(2)
    photo = [v + dice.gauss(0, 0.03) for v in back([p * q for p, q in zip(G, H)])]
    Y = there(photo)
    rows = [("truth", g, (-0.1, 1.15), "path", 52), ("photo", photo, (-0.1, 1.15), "ink", 52)]
    for name, r, colour in (("plain", 0.0, "warn"), ("careful", 0.1, "done")):
        found = back([y * h.conjugate() / (abs(h) ** 2 + r * r) if abs(h) > 1e-9 else 0 for h, y in zip(H, Y)])
        rows.append((name, found, (-1.15, 2.1), colour, 88))
    y = 10
    for name, v, yr, colour, high in rows:
        ax = _Open(f, (76, y, 468, high), (20, 100), yr)
        f.line(ax.X(20), ax.Y(0), ax.X(100), ax.Y(0), "muted", 1)
        pts = []
        for i in range(20, 100):
            pts += [(ax.X(i), ax.Y(v[i])), (ax.X(i + 1), ax.Y(v[i]))]
        f.poly(pts, colour, None, 2.2)
        f.text(66, ax.Y(0.4), name, colour, 14, "end", bold=True)
        if name in ("plain", "careful"):
            for a in starts:
                f.line(ax.X(a), y + high + 4, ax.X(a + 2), y + high + 4, "path", 5)
        y += high + 14
    return f


@figure("cn-sun")
def _():
    f = Fig(292, 250, "Rays from both edges of the Sun cross in a small hole between two leaves and make a round picture of the Sun on the ground, 8 metres below. It is 7.4 centimetres wide.")
    f.circle(146, 26, 20, "compare", "compare", 2)
    f.text(176, 26, "Sun", "compare", 14, "start", bold=True)
    f.line(30, 96, 142, 96, "done", 6)
    f.line(150, 96, 262, 96, "done", 6)
    f.text(258, 80, "leaves", "done", 14, "end", bold=True)
    for s in (-1, 1):
        f.line(146 + 20 * s, 26, 146 - 34 * s, 210, "compare", 1.8)
    f.line(20, 210, 272, 210, "ink", 2)
    f.line(112, 210, 180, 210, "compare", 7)
    f.line(40, 102, 40, 204, "muted", 1.6, arrow=True)
    f.text(50, 154, "8 m", "ink", 14, "start")
    f.text(146, 232, "7.4 cm", "ink", 14, bold=True)
    return f


@figure("cn-shutter")
def _():
    f = Fig(292, 226, "The size of the factor against the swings per piece, from 0 to a half. For the pattern 1 1 1 1 it falls from 4 to 0 at a quarter and is 0 again at a half. For 1 1 0 1 it begins at 3 and never falls below 0.61.")
    ax = _Open(f, (34, 12, 244, 158), (0, 0.5), (0, 4.2))
    f.line(ax.X(0), ax.Y(0), ax.X(0.5), ax.Y(0), "ink", 1.3)
    for bits, colour in (((0, 1, 2, 3), "warn"), ((0, 1, 3), "done")):
        _curve(ax, lambda q, bits=bits: abs(sum(cmath.exp(-2j * math.pi * q * n) for n in bits)), 0, 0.5, colour, 3, 240)
    for v in (0, 2, 4):
        f.text(26, ax.Y(v), str(v), "ink", 13, "end")
    for q, s in ((0, "0"), (0.25, "¼"), (0.5, "½")):
        f.text(ax.X(q), 188, s, "ink", 13, "end" if q == 0.5 else "middle")
    f.text(ax.X(0.12), ax.Y(3.6), "1 1 1 1", "warn", 14, "start", bold=True)
    f.text(ax.X(0.27), ax.Y(2.2), "1 1 0 1", "done", 14, "start", bold=True)
    f.text(156, 214, "swings per piece", "ink", 14)
    return f


@figure("cn-ward")
def _():
    f = Fig(292, 236, "Occupied beds from Monday to Sunday. The old plan climbs from 24 to 32.8 on Friday, above the dashed line of 30 beds. The new plan stays at 30 or just below from Monday to Friday. Both fall at the weekend, to 20 and 18.")
    ax = _Open(f, (34, 12, 244, 164), (-0.3, 6.3), (14, 35))
    share = (1, 0.7, 0.5, 0.3, 0.2, 0.1)
    f.line(ax.X(-0.3), ax.Y(30), ax.X(6.3), ax.Y(30), "ink", 1.6, dash=True)
    for plan, colour, name, at in (((12, 12, 12, 12, 12, 4, 4), "warn", "old", (0, 21.4)), ((19, 10, 10, 11, 10, 4, 4), "done", "new", (0, 32.2))):
        beds = [sum(plan[(d - a) % 7] * share[a] for a in range(6)) for d in range(7)]
        f.poly([(ax.X(d), ax.Y(v)) for d, v in enumerate(beds)], colour, None, 2.8)
        for d, v in enumerate(beds):
            f.dot(ax.X(d), ax.Y(v), colour, 4)
        f.text(ax.X(at[0]), ax.Y(at[1]), name, colour, 14, bold=True)
    for v in (20, 30):
        f.text(26, ax.Y(v), str(v), "ink", 13, "end")
    f.line(ax.X(-0.3), ax.Y(14), ax.X(6.3), ax.Y(14), "ink", 1.3)
    for d, s in enumerate("MTWTFSS"):
        f.text(ax.X(d), 194, s, "ink", 13)
    f.text(156, 222, "occupied beds", "ink", 14)
    return f


@figure("cn-whisper")
def _():
    f = Fig(292, 268, "Two rows of bars. Above, the twelve received numbers 1, 1, 1, 0, 1, 2, 1, −2, 0, 1, −1, −1. Below, the six sums 3, 2, −3, 3, 8, 0, of which the fifth one towers above the others.")
    got = (1, 1, 1, 0, 1, 2, 1, -2, 0, 1, -1, -1)
    p = (1, 1, 1, -1, -1, 1, -1)
    sums = [sum(a * b for a, b in zip(p, got[k:])) for k in range(6)]
    for i, v in enumerate(got):
        if v:
            f.rect(12 + 22.6 * i, 58 - max(v, 0) * 20, 17, abs(v) * 20, "path", "path", 1.6)
    f.line(8, 58, 284, 58, "ink", 1.4)
    f.text(284, 14, "received", "path", 14, "end", bold=True)
    for i, v in enumerate(sums):
        if v:
            f.rect(14 + 45 * i, 212 - max(v, 0) * 11, 32, abs(v) * 11, "active", "active", 1.6)
        f.text(30 + 45 * i, 212 - 11 * v - 11 if v >= 0 else 212 - 11 * v + 11, str(v).replace("-", "−"), "ink", 14, bold=v == 8)
    f.line(8, 212, 284, 212, "ink", 1.4)
    f.text(12, 130, "the six sums", "active", 14, "start", bold=True)
    return f


@figure("cn-layer")
def _():
    f = Fig(560, 222, "A flow chart. The input v goes along two paths. The upper path: into waves, times R for the slow ones, back. The lower path: times W at each place. Both meet at a plus sign, then comes the bend, and then the next layer.")
    f.rect(10, 88, 58, 44, "ink", None, 2)
    f.text(39, 110, "v", "ink", 17, bold=True)
    for x, w, s in ((106, 92, "to waves"), (222, 92, "times R"), (338, 66, "back")):
        f.rect(x, 26, w, 44, "path", "path", 2)
        f.text(x + w / 2, 48, s, "ink", 14, bold=True)
    f.line(198, 48, 218, 48, "path", 2.8, arrow=True)
    f.line(314, 48, 334, 48, "path", 2.8, arrow=True)
    f.text(268, 14, "slow waves only", "path", 13.5)
    f.rect(190, 150, 126, 44, "active", "active", 2)
    f.text(253, 172, "times W", "ink", 14, bold=True)
    f.text(253, 208, "each place alone", "active", 13.5)
    f.line(68, 100, 102, 60, "path", 2.8, arrow=True)
    f.line(68, 120, 186, 168, "active", 2.8, arrow=True)
    f.circle(438, 110, 17, "ink", None, 2)
    f.text(438, 110, "+", "ink", 19, bold=True)
    f.line(404, 58, 426, 94, "path", 2.8, arrow=True)
    f.line(316, 168, 418, 120, "active", 2.8, arrow=True)
    f.line(455, 110, 474, 110, "ink", 2.6, arrow=True)
    f.rect(478, 88, 72, 44, "done", "done", 2)
    f.text(514, 110, "bend", "ink", 14, bold=True)
    return f


@figure("cn-reach")
def _():
    f = Fig(560, 244, "On the left three neighbouring points on a circle of 16 points and on one of 128 points. On the right the number for each wave up to 8 swings: for 16 points it falls from 1 to minus one third, for 128 points it stays close to 1.")
    for r, (s, colour) in enumerate(((16, "path"), (128, "active"))):
        x0, y = 16, 52 + 88 * r
        f.line(x0, y, x0 + 216, y, "muted", 1.4)
        for k in range(s + 1):
            f.line(x0 + 216 * k / s, y - 4, x0 + 216 * k / s, y + 4, "muted", 1)
        for k in (-1, 0, 1):
            x = x0 + 108 + 216 * k / s
            f.line(x, y, x, y - 26, colour, 3 if s == 16 else 1.6)
        f.text(x0, y - 30, f"{s} points", colour, 14, "start", bold=True)
    ax = _Open(f, (290, 14, 254, 176), (0, 8), (-0.42, 1.08))
    f.line(ax.X(0), ax.Y(0), ax.X(8), ax.Y(0), "ink", 1.3)
    for s, colour in ((16, "path"), (128, "active")):
        _curve(ax, lambda n, s=s: (1 + 2 * math.cos(2 * math.pi * n / s)) / 3, 0, 8, colour, 3, 120)
    for v in (0, 1):
        f.text(282, ax.Y(v), str(v), "ink", 13, "end")
    for n in (0, 4, 8):
        f.text(ax.X(n), 208, str(n), "ink", 13, "end" if n == 8 else "middle")
    f.text(ax.X(4), 234, "swings on the circle", "ink", 14)
    f.text(124, 208, "three points of h", "ink", 14)
    return f




# -- 17.7 sampling and aliasing ----------------------------------------------------

def _rest(f, rate):
    """The slowest frequency that gives the same list."""
    r = f % rate
    return r - rate if r > rate / 2 + 1e-9 else r


def _comb(ax, fn, places, colour="ink", r=4.5):
    """The looks: a dot on the curve at each place."""
    for t in places:
        ax.f.dot(ax.X(t), ax.Y(fn(t)), colour, r)


def _zigzag(f, x, y, sx, sy, rate, upto, colour="compare", width=2.6):
    """The folded strip: true frequency to the right, seen frequency upwards."""
    pts, k = [(x, y)], 1
    while k * rate / 2 < upto:
        pts.append((x + sx * k * rate / 2, y - sy * (rate / 2 if k % 2 else 0)))
        k += 1
    pts.append((x + sx * upto, y - sy * abs(_rest(upto, rate))))
    f.poly(pts, colour, None, width)


@figure("sa-log")
def _():
    f = Fig(560, 214, "The temperature over 24 hours, one dot for each hour. The dots lie on a smooth wave between 3 and 5 degrees which has a top every five hours.")
    ax = _Open(f, (52, 14, 490, 140), (0, 24), (2.8, 5.2))
    for v in (3, 4, 5):
        f.line(ax.X(0), ax.Y(v), ax.X(24), ax.Y(v), "muted", 1)
        f.text(42, ax.Y(v), f"{v} °C", "ink", 13, "end")
    slow = lambda t: 4 + math.cos(2 * math.pi * t / 5)  # noqa: E731
    _curve(ax, slow, 0, 24, "active", 2.6, 400)
    _comb(ax, slow, range(25))
    for t in range(0, 25, 5):
        f.line(ax.X(t), ax.Y(2.8), ax.X(t), ax.Y(2.8) + 6, "ink", 1.3)
        f.text(ax.X(t), ax.Y(2.8) + 20, str(t), "ink", 13)
    f.text(297, 204, "hours", "ink", 14)
    return f


@figure("sa-turns")
def _():
    f = Fig(560, 152, "Six round dials, for the times 0, 60, 120, 180, 240 and 300 minutes. In each an arrow stands a fifth of a turn further on than in the one before, and in the last one it points upwards again, as in the first.")
    for k in range(6):
        x, y = 50 + 92 * k, 58
        f.circle(x, y, 36, "muted", None, 1.6)
        a = math.pi / 2 - 2 * math.pi * 1.2 * k
        _tip(f, x, y, x + 32 * math.cos(a), y - 32 * math.sin(a), "path", 3.2, 10)
        f.dot(x, y, "path", 3.5)
        f.text(x, 112, f"{60 * k} min", "ink", 14, bold=True)
        f.text(x, 134, f"{1.2 * k:.1f} turns" if k else "0 turns", "ink", 13)
    return f


@figure("sa-fast")
def _():
    f = Fig(560, 214, "Ten hours of the chart. A fast wave with twelve tops and a slow wave with two tops cross each other. At every full hour both have the same value, and there the dots lie.")
    ax = _Open(f, (52, 14, 490, 140), (0, 10), (2.8, 5.2))
    for v in (3, 4, 5):
        f.line(ax.X(0), ax.Y(v), ax.X(10), ax.Y(v), "muted", 1)
        f.text(42, ax.Y(v), f"{v} °C", "ink", 13, "end")
    fast = lambda t: 4 + math.cos(2 * math.pi * 1.2 * t)  # noqa: E731
    _curve(ax, fast, 0, 10, "path", 1.8, 900)
    _curve(ax, lambda t: 4 + math.cos(2 * math.pi * 0.2 * t), 0, 10, "active", 3, 300)
    _comb(ax, fast, range(11), r=5)
    for t in range(11):
        f.line(ax.X(t), ax.Y(2.8), ax.X(t), ax.Y(2.8) + 6, "ink", 1.3)
        f.text(ax.X(t), ax.Y(2.8) + 20, str(t), "ink", 13)
    f.text(297, 204, "hours", "ink", 14)
    return f


@figure("sa-fold")
def _():
    f = Fig(560, 250, "A zigzag line. To the right the true frequency from 0 to 2 F, upwards the frequency that is seen. It rises to F over 2 at F over 2, falls to 0 at F, rises again and falls to 0 at 2 F. The point for 1.2 F lies at the height 0.2 F.")
    x, y, s = 70, 196, 230
    f.line(x, y, x + 2 * s + 12, y, "ink", 1.4, arrow=True)
    f.line(x, y, x, 40, "ink", 1.4, arrow=True)
    f.line(x, y - s / 2, x + 2 * s, y - s / 2, "muted", 1.1, dash=True)
    _zigzag(f, x, y, s, s, 1, 2, "compare", 3.2)
    for k in (1, 2, 3):
        f.line(x + s * k / 2, y, x + s * k / 2, y - 6, "ink", 1.4)
    for v, name in ((0, "0"), (0.5, "F/2"), (1, "F"), (1.5, "3F/2"), (2, "2F")):
        f.text(x + s * v, y + 17, name, "ink", 14)
    f.text(x - 10, y - s / 2, "F/2", "ink", 14, "end")
    f.text(x + 8, 30, "seen", "active", 14, "start", bold=True)
    f.text(x + 2 * s, y + 40, "true frequency", "path", 14, "end", bold=True)
    q = x + 1.2 * s
    f.line(q, y, q, y - 0.2 * s, "path", 2.4, dash=True)
    f.line(q, y - 0.2 * s, x, y - 0.2 * s, "active", 2.4, dash=True)
    f.dot(q, y - 0.2 * s, "done", 6)
    f.text(q + 14, y - 0.2 * s, "1.2 F looks", "ink", 14, "start")
    f.text(q + 14, y - 0.2 * s + 18, "like 0.2 F", "ink", 14, "start")
    f.text(x + 0.17 * s, y - 0.41 * s, "the truth", "compare", 14, "middle", bold=True)
    return f


@figure("sa-copies")
def _():
    f = Fig(560, 306, "Two pictures of waves. Above, humps at distances that are larger than their width, with gaps between them. Below, the same humps closer together: neighbours overlap, and in the overlaps the sum, drawn as a thick line, lies above both.")
    hump = lambda v: max(0.0, 1 - (v / 1.5) ** 2) ** 2 * (1 + 0.35 * math.cos(2.4 * v)) / 1.35  # noqa: E731
    for r, rate in enumerate((4.0, 2.2)):
        ax = _Open(f, (20, 26 + 146 * r, 520, 88), (-6.4, 6.4), (0, 1.12))
        copies = range(-4, 5)
        total = lambda v: sum(hump(v - k * rate) for k in copies)  # noqa: B023, E731
        f.rect(ax.X(-rate / 2), 26 + 146 * r, ax.X(rate / 2) - ax.X(-rate / 2), 88, "none", "active", 0)
        for k in copies:
            a, b = max(-6.4, k * rate - 1.5), min(6.4, k * rate + 1.5)
            if a < b:
                _curve(ax, lambda v, k=k: hump(v - k * rate), a, b, "path" if k == 0 else "muted", 2.8 if k == 0 else 1.8)  # noqa: B023
        if r:
            _curve(ax, total, -6.4, 6.4, "warn", 2.4, 500)
        f.line(ax.X(-6.4), ax.Y(0), ax.X(6.4), ax.Y(0), "ink", 1.4)
        for k in range(-2, 3):
            if abs(k * rate) < 6.3 and (r == 0 and abs(k) < 2 or r):
                name = {-2: "−2F", -1: "−F", 0: "0", 1: "F", 2: "2F"}[k]
                f.line(ax.X(k * rate), ax.Y(0), ax.X(k * rate), ax.Y(0) + 5, "ink", 1.4)
                f.text(ax.X(k * rate), ax.Y(0) + 18, name, "ink", 14)
        f.text(20, 14 + 146 * r, ("many looks", "too few looks")[r], "ink", 14, "start", bold=True)
    return f


@figure("sa-rebuild")
def _():
    f = Fig(560, 236, "Five dots at the places 1 to 5. Under them five thin curves, each with its hump at one dot and with zeros at all the others. The thick curve, their sum, goes through all five dots.")
    ax = _Open(f, (24, 14, 512, 186), (-0.6, 6.6), (-0.62, 1.55))
    values = {1: 0.6, 2: 1.3, 3: 1.0, 4: -0.3, 5: 0.5}
    f.line(ax.X(-0.6), ax.Y(0), ax.X(6.6), ax.Y(0), "ink", 1.3)
    for (n, v), colour in zip(values.items(), ("active", "done", "compare", "warn", "muted")):
        _curve(ax, lambda t, n=n, v=v: v * _sinc(t - n), -0.6, 6.6, colour, 1.8, 300)
    _curve(ax, lambda t: sum(v * _sinc(t - n) for n, v in values.items()), -0.6, 6.6, "path", 3.4, 300)
    for n in range(7):
        f.line(ax.X(n), ax.Y(0) - 4, ax.X(n), ax.Y(0) + 4, "ink", 1.3)
        f.text(ax.X(n), 216, str(n), "ink", 13)
        f.dot(ax.X(n), ax.Y(values.get(n, 0)), "ink", 5)
    return f


@figure("sa-edge")
def _():
    f = Fig(560, 236, "Two pictures of the same 40 looks. Above, the dots are joined by straight lines, and the zigzag swells and fades four times. Below, the true wave through the same dots has the same height everywhere.")
    wave = lambda t: math.sin(2 * math.pi * 0.45 * t)  # noqa: E731
    for r in range(2):
        ax = _Open(f, (16, 28 + 112 * r, 528, 76), (0, 40), (-1.08, 1.08))
        f.line(ax.X(0), ax.Y(0), ax.X(40), ax.Y(0), "muted", 1)
        if r:
            _curve(ax, wave, 0, 40, "path", 1.8, 1200)
        else:
            f.poly([(ax.X(n), ax.Y(wave(n))) for n in range(41)], "warn", None, 1.8)
        _comb(ax, wave, range(41), r=3.4)
        f.text(16, 14 + 112 * r, ("joined by straight lines", "brought back with the sincs")[r], "warn" if r == 0 else "path", 14, "start", bold=True)
    return f


@figure("sa-before")
def _():
    f = Fig(560, 176, "Three small charts of the five-hour wave with the same scale. With nothing done it goes one degree up and down. With hourly means it is about a sixth as high and upside down. With the bottle it is a fifth as high.")
    for k, (name, size) in enumerate((("nothing", 1.0), ("hourly means", _sinc(1.2)), ("bottle", 1 / math.sqrt(1 + (2 * math.pi * 0.8) ** 2)))):
        ax = _Open(f, (24 + 182 * k, 34, 152, 108), (0, 15), (-1.1, 1.1))
        f.rect(24 + 182 * k, 34, 152, 108, "muted", None, 1)
        f.line(ax.X(0), ax.Y(0), ax.X(15), ax.Y(0), "muted", 1)
        slow = lambda t, size=size: size * math.cos(2 * math.pi * t / 5)  # noqa: E731
        _curve(ax, slow, 0, 15, "active", 2.2, 200)
        _comb(ax, slow, range(16), r=3.4)
        f.text(100 + 182 * k, 18, name, "ink", 14, bold=True)
        f.text(100 + 182 * k, 160, "15 hours", "ink", 13)
    return f


@figure("sa-rotor")
def _():
    f = Fig(560, 176, "Four pictures of a rotor with four blades, seen from below. The marked blade turns by nearly a quarter from picture to picture. The cross of all four blades as a whole turns back a little each time.")
    for k in range(4):
        x, y = 76 + 136 * k, 74
        f.circle(x, y, 58, "muted", None, 1, dash=True)
        a0 = math.radians(66 - 84.8 * k)
        for b in range(4):
            a = a0 + b * math.pi / 2
            f.line(x, y, x + 56 * math.cos(a), y - 56 * math.sin(a), "active" if b == 0 else "path", 7)
        f.dot(x, y, "ink", 7)
        f.text(x, 152, f"picture {k + 1}", "ink", 14, bold=True)
    return f


@figure("sa-banana")
def _():
    f = Fig(560, 172, "A line of frequencies from 0 to 140 hertz. Five short stretches around 0, 33, 66, 99 and 132 are marked as traps. The lamp of Hamburg at 100 lies inside the fourth, the lamp of Chicago at 120 between the fourth and the fifth.")
    X = lambda v: 24 + 3.7 * v  # noqa: E731
    y = 92
    for k in range(5):
        a, b = max(0, 33 * k - 3.5), 33 * k + 3.5
        f.rect(X(a), y - 26, X(b) - X(a), 26, "active", "active", 1.6)
        f.text(X(33 * k) + (8 if k == 0 else 0), y - 38, "pulse" if k == 0 else "trap", "active", 13, bold=True)
    f.line(X(0), y, X(142), y, "ink", 1.5, arrow=True)
    for v in (0, 33, 66, 99, 132):
        f.line(X(v), y, X(v), y + 5, "ink", 1.3)
        f.text(X(v) - (14 if v == 99 else 0), y + 18, str(v), "ink", 13)
    for v, name, colour, dx in ((100, "Hamburg", "warn", 0), (120, "Chicago", "done", 0)):
        f.line(X(v), y - 24, X(v), y + 34, colour, 3)
        f.text(X(v) + dx, y + 48, name, colour, 14, bold=True)
        f.text(X(v) + dx, y + 66, str(v), colour, 13)
    f.text(24, y + 66, "flicker or beats in a second", "ink", 13, "start")
    return f


@figure("sa-tents")
def _():
    f = Fig(292, 168, "Three tents of the height 1 and the width 6, their middles at −5, 0 and 5. Where two of them overlap, the sum is a flat line at the height of one third.")
    ax = _Open(f, (10, 16, 272, 112), (-6, 6), (0, 1.08))
    tent = lambda v: max(0.0, 1 - abs(v) / 3)  # noqa: E731
    for k in (-1, 1):
        _curve(ax, lambda v, k=k: tent(v - 5 * k), max(-6, 5 * k - 3), min(6, 5 * k + 3), "muted", 1.8)
    _curve(ax, tent, -3, 3, "path", 2.2)
    f.poly([(ax.X(v), ax.Y(sum(tent(v - 5 * k) for k in (-2, -1, 0, 1, 2)))) for v in (-6, -5, -3, -2, 0, 2, 3, 5, 6)], "warn", None, 3)
    f.line(ax.X(-6), ax.Y(0), ax.X(6), ax.Y(0), "ink", 1.4)
    for v in (-5, -2.5, 0, 2.5, 5):
        f.line(ax.X(v), ax.Y(0), ax.X(v), ax.Y(0) + 5, "ink", 1.3)
        f.text(ax.X(v), 146, f"{v:g}".replace("-", "−"), "ink", 13)
    f.text(ax.X(2.5), ax.Y(1 / 3) - 14, "⅓", "warn", 15, bold=True)
    return f


@figure("sa-noon")
def _():
    f = Fig(292, 170, "The tide over 30 days as a dense band of fast waves. The heights at noon, one dot a day, make a slow wave with two tops in the month.")
    ax = _Open(f, (10, 12, 272, 112), (0, 30), (-1.1, 1.1))
    tide = lambda d: math.cos(2 * math.pi * 24 / 12.4206 * d)  # noqa: E731
    _curve(ax, tide, 0, 30, "muted", 0.8, 1500)
    _curve(ax, lambda d: math.cos(2 * math.pi * _rest(24 / 12.4206, 1) * d), 0, 30, "active", 2.4, 300)
    _comb(ax, tide, range(31), r=3.4)
    for d in (0, 10, 20, 30):
        f.text(ax.X(d), 142, str(d), "ink", 13, "end" if d == 30 else "start" if d == 0 else "middle")
    f.text(146, 160, "days", "ink", 13)
    return f


@figure("sa-shirt")
def _():
    f = Fig(292, 176, "Two square pieces of the picture. Left, narrow slanted stripes with a grid of dots over them. Right, broader stripes that slant the other way.")
    n, s = 8, 15.5
    for side, (u, v) in enumerate(((0.7, 0.2), (-0.3, 0.2))):
        x0, y0 = 10 + 148 * side, 142
        w = n * s
        # stripes: bands where the wave is positive, drawn as short upright pieces
        for i in range(int(w / 2)):
            px = i * 2 + 1
            j, run = 0, None
            while j <= w:
                up = math.cos(2 * math.pi * (u * px / s + v * j / s)) > 0 and j < w
                if up and run is None:
                    run = j
                if not up and run is not None:
                    f.line(x0 + px, y0 - run, x0 + px, y0 - j, "path" if side == 0 else "active", 2)
                    run = None
                j += 1
        if side == 0:
            for a in range(n + 1):
                for b in range(n + 1):
                    f.dot(x0 + a * s, y0 - b * s, "ink", 2.1)
        f.rect(x0, y0 - w, w, w, "ink", None, 1.3)
        f.text(x0 + w / 2, 162, ("the jacket", "the screen")[side], "ink", 14, bold=True)
    return f


@figure("sa-ring")
def _():
    f = Fig(292, 172, "Two circles, each with a coloured fifth. On the left one stand nine dots, two of them on the coloured part. On the right one 99 dots form a closed ring, twenty of them on the coloured part.")
    for side, count in enumerate((9, 99)):
        x, y, r = 76 + 140 * side, 74, 54
        f.arc(x, y, r, 90 - 72, 90, "active", 1.4, "active")
        f.circle(x, y, r, "muted", None, 1.4)
        for k in range(count):
            a = math.pi / 2 - 2 * math.pi * (k + 0.3) / count
            hit = (k + 0.3) / count < 0.2
            f.dot(x + r * math.cos(a), y - r * math.sin(a), "warn" if hit else "ink", 5 if count == 9 else 2)
        f.text(x, 152, f"{(90, 99)[side]} looks", "ink", 14, bold=True)
    return f


@figure("sa-band")
def _():
    f = Fig(292, 216, "A zigzag line that is folded at multiples of 21.75. The band between 87.5 and 108 lies on one rising piece, between the folds at 87 and at 108.75. It is seen between 0.5 and 21.")
    x, y, sx, sy = 34, 152, 2.22, 4.6
    f.line(x, y, x + 252, y, "ink", 1.4, arrow=True)
    f.line(x, y, x, 22, "ink", 1.4, arrow=True)
    f.text(x + 8, 16, "seen", "active", 13, "start", bold=True)
    _zigzag(f, x, y, sx, sy, 43.5, 108.75, "muted", 2)
    a, b = (87.5, 0.5), (108, 21)
    f.rect(x + sx * a[0], y - sy * 21, sx * (b[0] - a[0]), sy * 21, "none", "path", 0)
    f.line(x + sx * a[0], y - sy * a[1], x + sx * b[0], y - sy * b[1], "path", 4)
    f.line(x + sx * 98.1, y, x + sx * 98.1, y - sy * 11.1, "active", 1.8, dash=True)
    f.line(x + sx * 98.1, y - sy * 11.1, x, y - sy * 11.1, "active", 1.8, dash=True)
    f.dot(x + sx * 98.1, y - sy * 11.1, "active", 4.5)
    f.text(x - 5, y - sy * 11.1, "11", "active", 13, "end")
    f.text(x - 5, y, "0", "ink", 13, "end")
    f.text(x - 5, y - sy * 21.75, "22", "ink", 13, "end")
    for v in (0, 43.5, 87):
        f.text(x + sx * v, y + 16, f"{v:g}", "ink", 13)
    f.text(x + sx * 98.1, y + 34, "87.5 to 108", "path", 13, bold=True)
    f.text(x + 100, y + 54, "megahertz in the air", "ink", 13)
    return f


@figure("sa-lost")
def _():
    f = Fig(292, 250, "Two rows of bars for the places −9 to 9. For a half: 0.64 beside the gap, zero at every second place, and small values outside. For nine tenths: bars of nearly 1 with changing signs beside the gap, which get smaller only slowly.")
    for r, (share, top) in enumerate(((0.5, 1.05), (0.9, 1.05))):
        ax = _Open(f, (10, 26 + 118 * r, 272, 84), (-9.6, 9.6), (-top, top))
        f.line(ax.X(-9.6), ax.Y(0), ax.X(9.6), ax.Y(0), "ink", 1.3)
        for n in range(-9, 10):
            if n:
                v = share / (1 - share) * _sinc(share * n)
                f.line(ax.X(n), ax.Y(0), ax.X(n), ax.Y(v), "path" if v > 0 else "warn", 6)
        f.hollow(ax.X(0), ax.Y(0), "active", 5)
        f.text(10, 14 + 118 * r, ("a half: at most 0.64", "nine tenths: at most 0.98")[r], "ink", 13, "start", bold=True)
    f.text(146, 240, "places before and after the gap", "ink", 13)
    return f


@figure("sa-pool")
def _():
    f = Fig(560, 238, "Two rows of eight values. Above, 0, 1, 1, 1, 0, 1, 1, 1: the squares give 0, 1, 0, 1 and the circles 1, 1, 1, 1. Below, the blurred row: the squares give a half and one in turn, and the circles three quarters each time.")
    rows = ([0, 1, 1, 1, 0, 1, 1, 1], [0.5, 0.75, 1, 0.75, 0.5, 0.75, 1, 0.75])
    for r, row in enumerate(rows):
        ax = _Open(f, (150, 16 + 112 * r, 390, 78), (-0.4, 7.4), (0, 1.1))
        f.line(ax.X(-0.4), ax.Y(0), ax.X(7.4), ax.Y(0), "ink", 1.3)
        f.poly([(ax.X(n), ax.Y(v)) for n, v in enumerate(row)], "muted", None, 1.6)
        for n, v in enumerate(row):
            x, y = ax.X(n), ax.Y(v)
            if n % 2:
                f.dot(x, y, "active", 6)
            else:
                f.rect(x - 5.5, y - 5.5, 11, 11, "path", "solid-path", 1)
        f.text(14, 40 + 112 * r, ("maximum", "with the blur")[r], "ink", 14, "start", bold=True)
        for v, name in ((0, "0"), (1, "1")):
            f.text(140, ax.Y(v), name, "ink", 13, "end")
    ax = _Open(f, (150, 128, 390, 78), (-0.4, 7.4), (0, 1.1))
    for n in range(8):
        f.text(ax.X(n), 222, str(n), "ink", 13)
    return f


# -- 17.8 the discrete and the fast Fourier transform ------------------------------

def _dft(x):
    """The drawers of a list."""
    n = len(x)
    return [sum(v * cmath.exp(-2j * math.pi * (k * m % n) / n) for m, v in enumerate(x)) for k in range(n)]


def _stems(ax, values, colour="active", width=5, start=0):
    """Upright bars from the axis, one for each drawer."""
    for k, v in enumerate(values):
        ax.f.line(ax.X(start + k), ax.Y(0), ax.X(start + k), ax.Y(v), colour, width)


def _hand(f, x, y, r, hour, hours, colour, width=2.6, head=8):
    """A hand of the clock that has gone on clockwise by some hours, from the right."""
    a = 2 * math.pi * hour / hours
    _tip(f, x, y, x + r * math.cos(a), y + r * math.sin(a), colour, width, head)


@figure("df-air")
def _():
    f = Fig(560, 330, "Above, four waves one under the other, with 2, 3, 5 and 9 swings, of different heights and with different beginnings. Below, their sum, a jagged curve, with 64 dots at equal distances.")
    voices = ((2, 0.9, 0.4, "path"), (3, 0.55, 2.2, "active"), (5, 1.0, 4.0, "compare"), (9, 0.7, 1.1, "done"))
    for i, (k, size, start, colour) in enumerate(voices):
        ax = _Open(f, (24, 6 + 40 * i, 512, 36), (0, 1), (-1.05, 1.05))
        _curve(ax, lambda t, k=k, s=size, a=start: s * math.cos(2 * math.pi * k * t + a), 0, 1, colour, 2.4, 300)
    ax = _Open(f, (24, 180, 512, 112), (0, 1), (-3.0, 3.0))
    f.line(ax.X(0), ax.Y(0), ax.X(1), ax.Y(0), "muted", 1.1)
    total = lambda t: sum(s * math.cos(2 * math.pi * k * t + a) for k, s, a, _c in voices)  # noqa: E731
    _curve(ax, total, 0, 1, "muted", 1.8, 500)
    for n in range(64):
        f.dot(ax.X(n / 64), ax.Y(total(n / 64)), "ink", 3.4)
    f.line(ax.X(0), 304, ax.X(1), 304, "ink", 1.3)
    f.line(ax.X(0), 299, ax.X(0), 309, "ink", 1.3)
    f.line(ax.X(1), 299, ax.X(1), 309, "ink", 1.3)
    f.text(280, 320, "3.2 millionths of a second, 64 looks", "ink", 14)
    return f


@figure("df-clock")
def _():
    f = Fig(340, 268, "A round clock with eight places. The hour 0 lies to the right, and the hours go on clockwise. Outside stand the looks for the wave 3: look 0 at the hour 0, look 1 at the hour 3, look 2 at the hour 6, look 3 at the hour 1, and so on.")
    x, y, r = 170, 134, 82
    f.circle(x, y, r, "ink", None, 2)
    for h in range(8):
        a = 2 * math.pi * h / 8
        c, s = math.cos(a), math.sin(a)
        f.line(x + (r - 7) * c, y + (r - 7) * s, x + r * c, y + r * s, "ink", 2)
        f.text(x + (r - 20) * c, y + (r - 20) * s, str(h), "ink", 15, bold=True)
        look = next(n for n in range(8) if 3 * n % 8 == h)
        f.text(x + (r + (34 if abs(c) > 0.5 else 18)) * c, y + (r + 18) * s, f"look {look}", "active", 14)
    for n in range(3):
        _hand(f, x, y, 44, 3 * n, 8, "active", 3, 10)
    f.dot(x, y, "active", 4)
    return f


@figure("df-grid")
def _():
    f = Fig(344, 344, "A table with eight rows for the waves 0 to 7 and eight columns for the looks 0 to 7. In each field stands a small arrow. In the row 0 all arrows point to the right. In the row k the arrow turns on by k eighths of a turn from field to field.")
    d, x0, y0 = 36, 74, 54
    for k in range(8):
        f.text(x0 - 34, y0 + d * k, str(k), "path", 15, bold=True)
        f.text(x0 + d * k, y0 - 26, str(k), "active", 15, bold=True)
        for n in range(8):
            x, y = x0 + d * n, y0 + d * k
            f.circle(x, y, 15, "muted", None, 0.9)
            _hand(f, x - 13 * math.cos(math.pi * k * n / 4) * 0.5, y - 13 * math.sin(math.pi * k * n / 4) * 0.5, 14, k * n % 8, 8, "ink", 2.2, 7)
    f.text(x0 + 3.5 * d, 10, "look n", "active", 14, bold=True)
    f.text(0, y0 - 26, "wave k", "path", 14, "start", bold=True)
    return f


@figure("df-island")
def _():
    f = Fig(560, 262, "On the left the four values 20, 50, 90 and 40 as dots, with a smooth curve through them. On the right three rows: a straight line at 50, one large swing that is lowest in winter and highest just before summer, and a small wave that goes up and down twice.")
    ax = _Open(f, (46, 16, 228, 196), (-0.3, 3.4), (0, 100))
    for v in (0, 50, 100):
        f.line(ax.X(-0.3), ax.Y(v), ax.X(3.4), ax.Y(v), "muted", 1)
        f.text(38, ax.Y(v), str(v), "ink", 13, "end")
    year = lambda t: 2 * abs(-17.5 - 2.5j) * math.cos(math.pi * t / 2 + cmath.phase(-17.5 - 2.5j))  # noqa: E731
    half = lambda t: 5 * math.cos(math.pi * t)  # noqa: E731
    _curve(ax, lambda t: 50 + year(t) + half(t), -0.3, 3.4, "active", 2.4, 200)
    for n, (v, name) in enumerate(((20, "winter"), (50, "spring"), (90, "summer"), (40, "autumn"))):
        f.dot(ax.X(n), ax.Y(v), "ink", 5.5)
        f.text(ax.X(n), 230, name, "ink", 13)
    f.text(160, 252, "thousand visitors", "ink", 13)
    rows = ((lambda t: 50.0, "mean 50", "done", (0, 60)), (year, "once a year, 35.4", "path", (-42, 42)), (half, "twice a year, 5", "compare", (-42, 42)))
    for i, (fn, name, colour, span) in enumerate(rows):
        bx = _Open(f, (320, 26 + 78 * i, 224, 52), (-0.3, 3.4), span)
        f.line(bx.X(-0.3), bx.Y(0), bx.X(3.4), bx.Y(0), "muted", 1)
        _curve(bx, fn, -0.3, 3.4, colour, 2.6, 200)
        for n in range(4):
            f.dot(bx.X(n), bx.Y(fn(n)), "ink", 3.6)
        f.text(320, 14 + 78 * i, name, colour, 14, "start", bold=True)
    return f


def _listed(f, x, y, w, turns, soft=False):
    """A list of 32 looks and the beginning of the next round."""
    ax = _Open(f, (x, y, w, 92), (-0.5, 42), (-1.15, 1.15))
    gate = lambda t: (1 - math.cos(2 * math.pi * t / 32)) / 2 if soft else 1.0  # noqa: E731
    g = lambda t: gate(t) * math.cos(2 * math.pi * turns * t / 32)  # noqa: E731
    f.line(ax.X(-0.5), ax.Y(0), ax.X(42), ax.Y(0), "muted", 1)
    f.line(ax.X(32), y, ax.X(32), y + 92, "ink", 1.2, dash=True)
    _curve(ax, g, 0, 32, "path", 1.6, 300)
    _curve(ax, lambda t: g(t - 32), 32, 42, "muted", 1.6, 100)
    for n in range(42):
        f.dot(ax.X(n), ax.Y(g(n % 32)), "path" if n < 32 else "muted", 2.8)
    return [g(n) for n in range(32)]


def _drawers(f, x, y, w, values, colour="active", scale=1.0):
    ax = _Open(f, (x, y, w, 92), (-0.7, 16.7), (0, 1.08))
    sizes = [2 * abs(z) / 32 * scale for z in _dft(values)][:17]
    f.line(ax.X(-0.7), ax.Y(0), ax.X(16.7), ax.Y(0), "ink", 1.4)
    f.line(ax.X(-0.7), ax.Y(1), ax.X(16.7), ax.Y(1), "muted", 1, dash=True)
    _stems(ax, sizes, colour, 6)
    for k in range(0, 17, 4):
        f.text(ax.X(k), y + 106, str(k), "ink", 12)
    return sizes


@figure("df-leak")
def _():
    f = Fig(560, 292, "Two rows. Above, a wave with 3 turns: where the list ends it goes on smoothly, and on the right only the drawer 3 is full. Below, a wave with 3.5 turns: at the end of the list there is a jump, and on the right the drawers 3 and 4 are the largest, but all 17 drawers have something in them.")
    for r, turns in enumerate((3, 3.5)):
        y = 24 + 146 * r
        values = _listed(f, 14, y, 296, turns)
        _drawers(f, 344, y, 204, values, ("done", "warn")[r])
        f.text(14, y - 12, ("3 turns", "3.5 turns")[r], "path", 14, "start", bold=True)
        f.text(344, y - 12, "drawers", "ink", 14, "start", bold=True)
    f.text(254, 278, "next round", "muted", 13, "middle")
    return f


@figure("df-window")
def _():
    f = Fig(560, 142, "The wave with 3.5 turns under a hump that begins and ends at zero. The next round goes on without a jump. On the right the drawers 3 and 4 are full, 2 and 5 have a little, and all others are nearly empty.")
    values = _listed(f, 14, 24, 296, 3.5, True)
    ax = _Open(f, (14, 24, 296, 92), (-0.5, 42), (-1.15, 1.15))
    _curve(ax, lambda t: (1 - math.cos(2 * math.pi * t / 32)) / 2, 0, 32, "compare", 1.8, 100)
    _drawers(f, 344, 24, 204, values, "done", 2)
    f.text(14, 12, "3.5 turns with a window", "path", 14, "start", bold=True)
    f.text(344, 12, "drawers", "ink", 14, "start", bold=True)
    return f


@figure("df-turns")
def _():
    f = Fig(560, 236, "Two rows of eight dials for the looks 0 to 7. In the upper row the arrow of the wave 1 turns on by an eighth each time. In the lower row the arrow of the wave 5 turns on by five eighths. At the looks 0, 2, 4 and 6 both arrows point the same way, at 1, 3, 5 and 7 they are opposite.")
    for n in range(8):
        x = 92 + 62 * n
        odd = n % 2
        f.rect(x - 28, 26, 56, 160, "none", "warn" if odd else "done", 0)
        f.text(x, 12, str(n), "ink", 14, bold=True)
        for y, k in ((62, 1), (146, 5)):
            f.circle(x, y, 23, "muted", None, 1.3)
            _hand(f, x, y, 20, k * n % 8, 8, "path" if k == 1 else "active", 3, 9)
            f.dot(x, y, "path" if k == 1 else "active", 3)
        f.text(x, 204, "opposite" if odd else "equal", "warn" if odd else "done", 12)
    f.text(6, 62, "wave 1", "path", 14, "start", bold=True)
    f.text(6, 146, "wave 5", "active", 14, "start", bold=True)
    f.text(6, 12, "look", "ink", 14, "start", bold=True)
    f.text(310, 226, "Even has the looks 0, 2, 4, 6 and Odd has 1, 3, 5, 7", "ink", 13)
    return f


@figure("df-butterfly")
def _():
    f = Fig(342, 168, "Two numbers on the left, E above and O below. O is multiplied by w to the k. Four lines cross in the middle. On the right stand the sum, X k, above, and the difference, X k plus N over 2, below.")
    xa, xb, xc, y1, y2 = 16, 112, 226, 44, 124
    f.line(xa + 22, y1, xb, y1, "path", 2.4)
    f.line(xa + 22, y2, xb - 34, y2, "active", 2.4)
    f.circle(xb - 14, y2, 20, "active", None, 1.8)
    f.text(xb - 17, y2 + 1, "· w", "active", 14, bold=True)
    f.text(xb - 1, y2 - 6, "k", "active", 11, bold=True)
    f.line(xb, y1, xc, y1, "path", 2.4, arrow=True)
    f.line(xb, y1, xc, y2, "path", 2.4, arrow=True)
    f.line(xb + 6, y2, xc, y1, "active", 2.4, arrow=True)
    f.line(xb + 6, y2, xc, y2, "active", 2.4, arrow=True)
    f.text(xa, y1, "E", "path", 18, bold=True)
    f.text(xa + 9, y1 + 7, "k", "path", 12, bold=True)
    f.text(xa, y2, "O", "active", 18, bold=True)
    f.text(xa + 11, y2 + 7, "k", "active", 12, bold=True)
    f.text(xc + 8, y1, "drawer k", "ink", 14, "start")
    f.text(xc + 8, y2, "drawer k + N/2", "ink", 14, "start")
    f.text(xc - 22, y1 - 14, "+", "ink", 17, bold=True)
    f.text(xc - 22, y2 + 15, "−", "ink", 19, bold=True)
    return f


@figure("df-flow")
def _():
    f = Fig(560, 330, "Eight lines from left to right. On the left the values 0, 4, 2, 6, 1, 5, 3, 7. In the first round neighbours are joined by crossing lines, in the second round lines at the distance two, in the third round lines at the distance four. On the right the drawers 0 to 7.")
    order = (0, 4, 2, 6, 1, 5, 3, 7)
    xs, y0, d = (86, 218, 350, 482), 44, 36
    for i in range(8):
        y = y0 + d * i
        f.text(xs[0] - 16, y, f"value {order[i]}", "path" if order[i] % 2 == 0 else "active", 14, "end")
        f.text(xs[3] + 14, y, f"drawer {i}", "ink", 14, "start")
    for r in range(3):
        h = 2 ** r
        for i in range(8):
            y = y0 + d * i
            a, b = xs[r] + 5, xs[r + 1] - 5
            colour = "path" if not i & h else "active"
            f.line(a, y, b, y, colour, 1.9)
            f.line(a, y, b, y + (d * h if not i & h else -d * h), colour, 1.9)
        f.text((xs[r] + xs[r + 1]) / 2, 16, f"round {r + 1}", "ink", 14, bold=True)
    for x in xs:
        for i in range(8):
            f.dot(x, y0 + d * i, "ink", 4)
    f.text((xs[0] + xs[1]) / 2, 318, "pairs", "ink", 13)
    f.text((xs[1] + xs[2]) / 2, 318, "fours", "ink", 13)
    f.text((xs[2] + xs[3]) / 2, 318, "all eight", "ink", 13)
    return f


@figure("df-work")
def _():
    f = Fig(520, 296, "Two rising lines over the length of the list, from 8 to about a million. The line for the plain way climbs to a million million. The line for the fast way climbs to ten million. The gap grows from a factor 5 at 8 values to a factor 105,000 on the right.")
    ax = _Open(f, (74, 16, 366, 232), (3, 20.4), (0, 12.6))
    for v in range(0, 13, 3):
        f.line(ax.X(3), ax.Y(v), ax.X(20.4), ax.Y(v), "muted", 1)
        f.text(66, ax.Y(v), {0: "1", 3: "thousand", 6: "million", 9: "10⁹", 12: "10¹²"}[v], "ink", 13, "end")
    for e, name in ((6, "64"), (10, "1,024"), (15, "32,768"), (20, "1,048,576")):
        f.line(ax.X(e), ax.Y(0), ax.X(e), ax.Y(0) + 6, "ink", 1.3)
        f.text(ax.X(e), ax.Y(0) + 20, name, "ink", 13)
    f.text(ax.X(11.7), 288, "values in the list", "ink", 14)
    fast = lambda e: math.log10(2 ** (e - 1) * e)  # noqa: E731
    _curve(ax, lambda e: 2 * e * math.log10(2), 3, 20, "warn", 3, 60)
    _curve(ax, fast, 3, 20, "done", 3, 60)
    for e in (6, 10, 20):
        f.dot(ax.X(e), ax.Y(2 * e * math.log10(2)), "warn", 4.5)
        f.dot(ax.X(e), ax.Y(fast(e)), "done", 4.5)
    f.text(ax.X(20) + 12, ax.Y(12.04), "plain", "warn", 14, "start", bold=True)
    f.text(ax.X(20) + 12, ax.Y(7.02), "fast", "done", 14, "start", bold=True)
    f.line(ax.X(20), ax.Y(11.6), ax.X(20), ax.Y(7.5), "ink", 1.4, dash=True)
    f.text(ax.X(20) - 8, ax.Y(8.3), "105,000 times", "ink", 14, "end")
    return f


@figure("df-detour")
def _():
    f = Fig(520, 210, "A square of four boxes. From the box song and hall above on the left an arrow, marked slow, goes to the box song in the hall on the right. The other way goes down to the drawers of both, to the right to the product of the drawers, and up again. Its three arrows are marked fast, easy and fast.")
    for x, y, a, b, colour in ((20, 20, "song x", "and hall h", "path"), (350, 20, "the song", "in the hall", "done"), (20, 140, "drawers", "X and H", "path"), (350, 140, "products", "of the drawers", "done")):
        f.rect(x, y, 150, 54, colour, None, 2)
        f.text(x + 75, y + 18, a, "ink", 15, bold=True)
        f.text(x + 75, y + 38, b, "ink", 14)
    f.line(176, 47, 342, 47, "warn", 3, arrow=True)
    f.text(259, 32, "convolution: slow", "warn", 14, bold=True)
    f.line(95, 80, 95, 132, "active", 3, arrow=True)
    f.text(107, 107, "FFT", "active", 14, "start", bold=True)
    f.line(176, 167, 342, 167, "active", 3, arrow=True)
    f.text(259, 152, "drawer by drawer", "active", 14, bold=True)
    f.line(425, 134, 425, 82, "active", 3, arrow=True)
    f.text(413, 107, "FFT back", "active", 14, "end", bold=True)
    return f


@figure("df-pedal")
def _():
    f = Fig(560, 300, "Above, the eight looks at the crank with a smooth curve: a hump of 60 for the right leg and a hump of 44 for the left leg. Below on the left the two equal humps, on the right one gentle swing, up during the push of the right leg and down during that of the left.")
    legs = (10, 38, 60, 38, 10, 30, 44, 30)
    z = [v / 8 for v in _dft(legs)]
    wave = lambda k, t: 2 * (z[k] * cmath.exp(2j * math.pi * k * t / 8)).real if k % 4 else (z[k] * cmath.exp(2j * math.pi * k * t / 8)).real  # noqa: E731
    ax = _Open(f, (48, 24, 494, 122), (0, 8), (0, 66))
    f.rect(ax.X(0), 24, ax.X(4) - ax.X(0), 122, "none", "path", 0)
    f.rect(ax.X(4), 24, ax.X(8) - ax.X(4), 122, "none", "active", 0)
    for v in (0, 20, 40, 60):
        f.line(ax.X(0), ax.Y(v), ax.X(8), ax.Y(v), "muted", 1)
        f.text(40, ax.Y(v), str(v), "ink", 13, "end")
    _curve(ax, lambda t: sum(wave(k, t) for k in range(5)), 0, 8, "ink", 2, 300)
    for n in range(9):
        f.dot(ax.X(n), ax.Y(legs[n % 8]), "ink", 5)
    f.text(ax.X(2), 12, "right leg pushes", "path", 14, bold=True)
    f.text(ax.X(6), 12, "left leg pushes", "active", 14, bold=True)
    f.text(ax.X(4), 162, "one turn of the crank, newton metres", "ink", 13)
    for x, k, name, colour in ((48, 2, "two humps: 21, both legs", "done"), (308, 1, "one swing: 6.8, the difference", "warn")):
        bx = _Open(f, (x, 206, 234, 74), (0, 8), (-23, 23))
        f.line(bx.X(0), bx.Y(0), bx.X(8), bx.Y(0), "muted", 1.2)
        _curve(bx, lambda t, k=k: wave(k, t), 0, 8, colour, 2.8, 200)
        f.text(x, 192, name, colour, 14, "start", bold=True)
    return f


@figure("df-bell")
def _():
    f = Fig(560, 340, "Two pictures of the bell between 212 and 228 hertz. Above, after half a second, a smooth curve with two summits at 218.5 and 221, outside of the two marks for the true tones. Below, after two seconds, two bars exactly at the marks, 219 and 220.5.")
    both = lambda v, long: abs(sum(cmath.exp(1j * math.pi * (g - v) * long) * _sinc((g - v) * long) for g in (219, 220.5)))  # noqa: E731
    for r, long in enumerate((0.5, 2.0)):
        ax = _Open(f, (24, 30 + 162 * r, 512, 104), (212, 228), (0, 1.15))
        for g in (219, 220.5):
            f.line(ax.X(g), 30 + 162 * r, ax.X(g), ax.Y(0), "done", 1.8, dash=True)
        f.line(ax.X(212), ax.Y(0), ax.X(228), ax.Y(0), "ink", 1.4)
        if r == 0:
            _curve(ax, lambda v: both(v, 0.5), 212, 228, "warn", 3, 400)
            for v in range(212, 229, 2):
                f.dot(ax.X(v), ax.Y(both(v, 0.5)), "ink", 5)
            f.text(ax.X(218.5) - 12, ax.Y(1.0), "218.5", "warn", 14, "end", bold=True)
            f.text(ax.X(221.0) + 12, ax.Y(1.0), "221.0", "warn", 14, "start", bold=True)
        else:
            for k in range(424, 457):
                v = both(k / 2, 2.0)
                if v > 0.01:
                    f.line(ax.X(k / 2), ax.Y(0), ax.X(k / 2), ax.Y(v), "path", 6)
                else:
                    f.dot(ax.X(k / 2), ax.Y(0), "path", 3)
            f.text(ax.X(219) - 12, ax.Y(0.9), "219.0", "path", 14, "end", bold=True)
            f.text(ax.X(220.5) + 12, ax.Y(0.9), "220.5", "path", 14, "start", bold=True)
        for v in range(212, 229, 4):
            f.text(ax.X(v), ax.Y(0) + 17, str(v), "ink", 13)
        f.text(24, 16 + 162 * r, ("half a second, zeros appended (dots: without zeros)", "two seconds, nothing appended")[r], "ink", 14, "start", bold=True)
    f.text(280, 332, "hertz", "ink", 13)
    return f


@figure("df-keys")
def _():
    f = Fig(342, 262, "Twelve keys in four rows and three columns, 1 to 9, star, 0 and hash. Beside the rows stand 697, 770, 852 and 941 hertz, above the columns 1,209, 1,336 and 1,477 hertz.")
    names = ("1", "2", "3", "4", "5", "6", "7", "8", "9", "∗", "0", "#")
    for i, name in enumerate(names):
        r, c = divmod(i, 3)
        x, y = 84 + 86 * c, 46 + 52 * r
        f.rect(x, y, 72, 40, "ink", None, 1.8)
        f.text(x + 36, y + 20, name, "ink", 18, bold=True)
    for r, v in enumerate((697, 770, 852, 941)):
        f.line(48, 66 + 52 * r, 78, 66 + 52 * r, "path", 2)
        f.text(42, 66 + 52 * r, str(v), "path", 15, "end", bold=True)
    for c, v in enumerate(("1,209", "1,336", "1,477")):
        f.line(120 + 86 * c, 26, 120 + 86 * c, 42, "active", 2)
        f.text(120 + 86 * c, 14, v, "active", 15, bold=True)
    return f


def _knee(f, x, y, low, high, colour, width):
    """An outline of a leg with the knee cap, only the part between two heights."""
    def draw(points, closed=False):
        run = []
        for px, py in points:
            if low <= py <= high:
                run.append((x + px, y + py - low))
            elif len(run) > 1:
                f.poly(run, colour, None, width)
                run = []
            else:
                run = []
        if len(run) > 1:
            f.poly(run, colour, None, width)
    ts = [i / 60 * 120 for i in range(61)]
    draw([(38 - 9 * math.exp(-((t - 62) / 20) ** 2) + 0.05 * t, t) for t in ts])
    draw([(88 + 5 * math.exp(-((t - 40) / 26) ** 2) - 0.10 * t, t) for t in ts])
    draw([(47 + 0.04 * t, t) for t in ts if t < 50] + [(49 + 26 * u, 50 + 7 * math.sin(math.pi * u)) for u in [i / 12 for i in range(13)]] + [(76 - 0.08 * (50 - t), t) for t in reversed(ts) if t < 50])
    draw([(49, t) for t in ts if t > 66] + [(76, t) for t in ()])
    draw([(49 + 26 * u, 66 - 3 * math.sin(math.pi * u)) for u in [i / 12 for i in range(13)]])
    draw([(75, t) for t in ts if t > 66])
    draw([(33 + 5 * math.cos(a), 56 + 11 * math.sin(a)) for a in [2 * math.pi * i / 24 for i in range(25)]])


@figure("df-knee")
def _():
    f = Fig(288, 154, "Two square pictures. On the left the outline of a knee with its bones. On the right the same square with the upper half of the knee and the lower half lying over each other, and the same again below.")
    for x in (6, 162):
        f.rect(x, 26, 120, 120, "ink", None, 1.8)
    _knee(f, 6, 26, 0, 120, "path", 2.2)
    for y in (26, 86):
        _knee(f, 162, y, 0, 60, "path", 1.7)
        _knee(f, 162, y, 60, 120, "active", 1.7)
    f.text(66, 12, "all lines", "ink", 13, bold=True)
    f.text(222, 12, "every second line", "ink", 13, bold=True)
    return f


@figure("df-share")
def _():
    f = Fig(560, 208, "Four horizontal bars in milliseconds. BERT 305, of which 162 are the rest of the model. Linear 199. FNet 169, only a little longer than the rest. No mixing 162.")
    ax = _Open(f, (112, 12, 420, 160), (0, 352), (0, 4))
    for i, (name, v) in enumerate((("BERT", 305), ("Linear", 199), ("FNet", 169), ("no mixing", 162))):
        y = 14 + 40 * i
        f.rect(ax.X(0), y, ax.X(162) - ax.X(0), 26, "none", "solid-path", 0)
        if v > 162:
            f.rect(ax.X(162), y, ax.X(v) - ax.X(162), 26, "none", "solid-active", 0)
        f.text(104, y + 13, name, "ink", 14, "end", bold=True)
        f.text(ax.X(v) + 8, y + 13, f"{v} ms", "ink", 14, "start")
    f.line(ax.X(162), 8, ax.X(162), 170, "ink", 1.6, dash=True)
    f.text(ax.X(81), 190, "rest of the model", "path", 14, bold=True)
    f.text(ax.X(240), 190, "mixing", "active", 14, bold=True)
    return f


# -- 17.9 mixed practice ----------------------------------------------------


def _bell(t, s=1.0):
    return math.exp(-math.pi * (t / s) ** 2)


_CURVES = {
    "A": lambda t: _bell(t, 0.8),
    "B": lambda t: _bell(t, 2.6),
    "C": lambda t: 1.0 if abs(t) < 0.9 else 0.0,
    "D": lambda t: _bell(t, 2.6) * math.cos(2 * math.pi * 1.4 * t),
    "E": lambda t: _bell(t - 1.5, 0.8) + _bell(t + 1.5, 0.8),
    "F": lambda t: sum(_bell(t - k, 0.3) for k in range(-3, 4)),
}
_WAVES = {
    "1": lambda f: _sinc(1.8 * f),
    "2": lambda f: _bell(f, 1 / 0.8) * math.cos(2 * math.pi * 1.5 * f),
    "3": lambda f: _bell(f, 1 / 2.6),
    "4": lambda f: _bell(f, 1 / 0.3) * (math.sin(7 * math.pi * f) / math.sin(math.pi * f) / 7 if abs(math.sin(math.pi * f)) > 1e-9 else 1.0),
    "5": lambda f: _bell(f, 1 / 0.8),
    "6": lambda f: _bell(f - 1.4, 1 / 2.6) + _bell(f + 1.4, 1 / 2.6),
}


def _sixfold(f, table, span, low, colour, size=False):
    for k, (name, fn) in enumerate(table.items()):
        ox, oy = 8 + 168 * (k % 2), 8 + 122 * (k // 2)
        ax = _Open(f, (ox, oy + 20, 156, 88), (-span, span), (low, 1.08))
        f.line(ax.X(-span), ax.Y(0), ax.X(span), ax.Y(0), "muted", 1.2)
        for x in range(-math.floor(span), math.floor(span) + 1):
            f.line(ax.X(x), ax.Y(0) - 2.5, ax.X(x), ax.Y(0) + 2.5, "muted", 1.2)
        _curve(ax, (lambda x, fn=fn: abs(fn(x))) if size else fn, -span, span, colour, 2.4, 520)
        f.text(ox + 8, oy + 10, name, "ink", 15, bold=True)


@figure("fm-six-curves")
def _():
    f = Fig(340, 372, "Six curves over time from -3.6 to 3.6 seconds. A: one narrow hump. B: one wide hump. C: a block. D: a wide hump filled with quick swings. E: two narrow humps, 3 seconds apart. F: seven very narrow humps, one second apart.")
    _sixfold(f, _CURVES, 3.6, -1.05, "path")
    return f


@figure("fm-six-waves")
def _():
    f = Fig(340, 372, "Six pictures of waves, the size over the frequency from -3.6 to 3.6 hertz. 1: a hump with small side humps that touch zero every 0.56 hertz. 2: a wide hump cut into narrow teeth. 3: one narrow hump. 4: narrow peaks at each whole number, lower outwards. 5: one wide hump. 6: two narrow humps at -1.4 and 1.4.")
    _sixfold(f, _WAVES, 3.6, -0.12, "active", True)
    return f


@figure("fm-cylinders")
def _():
    f = Fig(290, 236, "Two rows of lines over the frequency from 0 to 200 hertz. Above, the healthy engine has lines only at 100 and 200 hertz. Below, with one dead cylinder, there are lines at 25, 50, 75, 100, 125, 150, 175 and 200 hertz. Those at 100 and 200 are three times as high as the others.")
    for k, (title, small, big) in enumerate((("four cylinders", 0, 4), ("one is dead", 1, 3))):
        ax = _Open(f, (22, 22 + 108 * k, 252, 66), (0, 215), (0, 4))
        f.line(ax.X(0), ax.Y(0), ax.X(215), ax.Y(0), "ink", 1.4)
        for n in range(1, 9):
            high = big if n % 4 == 0 else small
            if high:
                f.line(ax.X(25 * n), ax.Y(0), ax.X(25 * n), ax.Y(high), "path" if n % 4 == 0 else "warn", 3.4)
            f.text(ax.X(25 * n), ax.Y(0) + 13, str(25 * n), "ink", 12)
        f.text(ax.X(6), 14 + 108 * k, title, "ink", 13.5, "start", bold=True)
    f.text(148, 224, "hertz", "ink", 13)
    return f


@figure("fm-star")
def _():
    f = Fig(290, 190, "The speed of the star over three days. A quick wave with a period of 0.7365 days and a slow one of 2.817 days cross at every star day. The dots, one each night, lie on both.")
    ax = _Open(f, (14, 14, 262, 132), (-0.12, 3.12), (-1.15, 1.15))
    f.line(ax.X(-0.12), ax.Y(0), ax.X(3.12), ax.Y(0), "muted", 1.2)
    _curve(ax, lambda t: math.cos(2 * math.pi * t / 0.7365), -0.12, 3.12, "path", 2.2, 400)
    _curve(ax, lambda t: math.cos(2 * math.pi * t / 2.817), -0.12, 3.12, "warn", 2.2, 200)
    for k in range(4):
        t = k / 1.0027379
        f.dot(ax.X(t), ax.Y(math.cos(2 * math.pi * t / 0.7365)), "ink", 5)
        f.text(ax.X(t), 160, str(k), "ink", 13)
    f.text(145, 178, "days", "ink", 13)
    return f


@figure("fm-table")
def _():
    f = Fig(330, 214, "A mouth 40 centimetres above a table and a microphone 30 centimetres above it, 50 centimetres apart. One way goes straight from the mouth to the microphone. The other goes down to the table, is thrown back there, and rises to the microphone.")
    ax = _Open(f, (40, 16, 250, 170), (0, 0.5), (0, 0.44))
    f.line(14, ax.Y(0), 318, ax.Y(0), "ink", 3)
    hit = 0.5 * 0.4 / 0.7
    _tip(f, ax.X(0), ax.Y(0.4), ax.X(0.485), ax.Y(0.303), "path", 2.8)
    f.line(ax.X(0), ax.Y(0.4), ax.X(hit), ax.Y(0), "warn", 2.6)
    _tip(f, ax.X(hit), ax.Y(0), ax.X(0.49), ax.Y(0.285), "warn", 2.6)
    f.dot(ax.X(0), ax.Y(0.4), "ink", 6)
    f.rect(ax.X(0.5) - 5, ax.Y(0.3) - 8, 10, 16, "ink", "solid-ink", 1)
    f.line(ax.X(0.5), ax.Y(0.3), ax.X(0.5), ax.Y(0), "ink", 2)
    f.line(ax.X(0), ax.Y(0.37), ax.X(0), ax.Y(0.01), "muted", 1.3, dash=True)
    f.text(ax.X(0) - 6, ax.Y(0.2), "40", "ink", 13.5, "end")
    f.text(ax.X(0.5) + 7, ax.Y(0.15), "30", "ink", 13.5, "start")
    f.text(165, 204, "50 cm", "ink", 13.5)
    f.text(ax.X(0.25), ax.Y(0.38), "straight", "path", 13.5, bold=True)
    f.text(ax.X(0.285), ax.Y(0.22), "over the table", "warn", 13.5, bold=True)
    return f


@figure("fm-well")
def _():
    f = Fig(290, 212, "The height of the water over one year. Three dots at 1 January, 1 May and 1 September with 4.2, 5.4 and 3.9 metres, and the one wave through them, highest in the middle of April with 5.4 and lowest in the middle of October with 3.6. A level line at 3.7 metres marks the end of the hose. The wave is below it for nearly two months.")
    ax = _Open(f, (34, 12, 246, 160), (0, 12), (3.3, 5.7))
    peak = 109.1066 / 30
    f.line(ax.X(0), ax.Y(3.3), ax.X(12), ax.Y(3.3), "ink", 1.4)
    f.line(ax.X(0), ax.Y(3.3), ax.X(0), ax.Y(5.7), "ink", 1.4)
    f.line(ax.X(0), ax.Y(3.7), ax.X(12), ax.Y(3.7), "warn", 1.8, dash=True)
    _curve(ax, lambda t: 4.5 + 0.9165 * math.cos(math.radians(30 * (t - peak))), 0, 12, "path", 2.8, 160)
    for t, h in ((0, 4.2), (4, 5.4), (8, 3.9)):
        f.dot(ax.X(t), ax.Y(h), "ink", 5)
    for h in (4, 4.5, 5, 5.5):
        f.text(ax.X(0) - 6, ax.Y(h), f"{h:g}", "ink", 12.5, "end")
    for t, s in ((0, "Jan"), (4, "May"), (8, "Sep"), (12, "Jan")):
        f.line(ax.X(t), ax.Y(3.3), ax.X(t), ax.Y(3.3) + 5, "ink", 1.3)
        f.text(ax.X(t) if t < 12 else ax.X(t) - 8, ax.Y(3.3) + 17, s, "ink", 12.5)
    f.text(ax.X(0.4), ax.Y(3.7) + 12, "end of the hose", "warn", 12.5, "start")
    f.text(157, 203, "month", "ink", 13)
    return f


@figure("fm-ferry")
def _():
    f = Fig(290, 220, "Two ships on the same wave, which is 100 metres long. Above, a ship of 25 metres sits on a crest and is lifted by nearly its whole height. Below, a ship of 125 metres lies over a crest and two valleys at once.")
    for k, long in enumerate((25, 125)):
        ax = _Open(f, (8, 18 + 106 * k, 274, 72), (-80, 80), (-2.6, 3.4))
        _curve(ax, lambda x: math.cos(2 * math.pi * x / 100), -80, 80, "path", 2.6, 200)
        f.line(ax.X(-80), ax.Y(0), ax.X(80), ax.Y(0), "muted", 1.2, dash=True)
        up = _sinc(long / 100)
        a, b, y = ax.X(-long / 2), ax.X(long / 2), ax.Y(up)
        f.poly([(a - 5, y - 9), (b + 5, y - 9), (b, y + 6), (a, y + 6)], "ink", "compare", 2, closed=True)
        f.rect(a + (b - a) * 0.3, y - 22, (b - a) * 0.4, 13, "ink", "compare", 2)
        f.text(282, 18 + 106 * k, f"{long} m", "ink", 14, "end", bold=True)
    return f


@figure("fm-melt")
def _():
    f = Fig(290, 246, "The lag as an angle over the number of waves a day, from 0 to 1.05. Dots: 99 degrees at one fifth, 165 degrees at one third, 135 degrees at one. A straight line for 33 hours goes through the first two and reaches 495 at one, which is 135 plus a whole turn. The line for 9 hours goes through 135 at one but misses the first two.")
    ax = _Open(f, (40, 12, 236, 188), (0, 1.08), (0, 540))
    f.line(ax.X(0), ax.Y(0), ax.X(1.08), ax.Y(0), "ink", 1.4)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(540), "ink", 1.4)
    f.line(ax.X(0), ax.Y(0), ax.X(1.05), ax.Y(495 * 1.05), "path", 2.6)
    f.line(ax.X(0), ax.Y(0), ax.X(1.05), ax.Y(135 * 1.05), "warn", 2, dash=True)
    f.line(ax.X(1), ax.Y(135), ax.X(1), ax.Y(495), "muted", 1.5, dash=True)
    for x, y in ((0.2, 99), (1 / 3, 165), (1, 135)):
        f.dot(ax.X(x), ax.Y(y), "ink", 5)
    f.hollow(ax.X(1), ax.Y(495), "ink", 5)
    for y in (90, 180, 270, 360, 450):
        f.text(ax.X(0) - 6, ax.Y(y), str(y), "ink", 12.5, "end")
    for x, s in ((0.2, "0.2"), (1 / 3, "0.33"), (1, "1")):
        f.text(ax.X(x), ax.Y(0) + 14, s, "ink", 12.5)
    f.text(ax.X(0.52), ax.Y(330), "33 hours", "path", 13.5, "end", bold=True)
    f.text(ax.X(0.62), ax.Y(46), "9 hours", "warn", 13.5, "start", bold=True)
    f.text(ax.X(1) - 6, ax.Y(300), "a turn", "ink", 13, "end")
    f.text(158, 234, "waves in a day", "ink", 13)
    return f


@figure("fm-voice")
def _():
    f = Fig(290, 286, "Three pictures of waves from 0 to 3,000 hertz. In air: lines every 120 hertz under humps at 500, 1,500 and 2,500. With helium: lines still every 120 hertz, but the humps stand at 850 and 2,550. Tape too fast: humps at 850 and 2,550, and the lines are 204 hertz apart.")
    hump = lambda x, r: sum(h / (1 + ((x / r - c) / 90) ** 2) for c, h in ((500, 1.0), (1500, 0.7), (2500, 0.45)))  # noqa: E731
    for k, (title, r, step, colour) in enumerate((("in air", 1.0, 120, "path"), ("with helium", 1.7, 120, "active"), ("tape too fast", 1.7, 204, "warn"))):
        ax = _Open(f, (12, 18 + 86 * k, 266, 58), (0, 3000), (0, 1.1))
        f.line(ax.X(0), ax.Y(0), ax.X(3000), ax.Y(0), "ink", 1.3)
        _curve(ax, lambda x, r=r: hump(x, r), 0, 3000, "muted", 1.5, 200)
        n = 1
        while n * step <= 3000:
            f.line(ax.X(n * step), ax.Y(0), ax.X(n * step), ax.Y(hump(n * step, r)), colour, 2.6)
            n += 1
        f.text(276, 22 + 86 * k, title, "ink", 13.5, "end", bold=True)
    for x in (0, 1000, 2000, 3000):
        f.text(12 + 266 * x / 3000 + (12 if x == 0 else -12 if x == 3000 else 0), 264, f"{x:,}", "ink", 12.5)
    f.text(145, 279, "hertz", "ink", 13)
    return f


@figure("fm-museum")
def _():
    f = Fig(290, 176, "Two lists of drawers from 47 to 57. With 364 days the weekly wave stands in drawer 52 alone. With 365 days drawer 52 is a little lower, and its neighbours hold a part, 0.12 at 51 and 0.16 at 53, and less further out.")
    for k, days in enumerate((364, 365)):
        ax = _Open(f, (10 + 144 * k, 26, 128, 100), (46.4, 57.6), (0, 1.05))
        f.line(ax.X(46.4), ax.Y(0), ax.X(57.6), ax.Y(0), "ink", 1.4)
        for n in range(47, 58):
            high = abs(_sinc(days / 7 - n))
            if high > 1e-6:
                f.line(ax.X(n), ax.Y(0), ax.X(n), ax.Y(high), "path" if n == 52 else "warn", 5)
        for n in (47, 52, 57):
            f.text(ax.X(n), ax.Y(0) + 14, str(n), "ink", 12.5)
        f.text(74 + 144 * k, 14, f"{days} days", "ink", 14, bold=True)
    f.text(145, 164, "drawer", "ink", 13)
    return f


@figure("fm-stereo")
def _():
    f = Fig(290, 150, "The bands of a stereo station over the frequency from 0 to 57 kilohertz. The sum fills 0 to 15. A single line stands at 19. The difference fills 23 to 53 with its middle, an empty place, at 38.")
    ax = _Open(f, (12, 26, 266, 76), (0, 57), (0, 1.1))
    f.rect(ax.X(0), ax.Y(0.9), ax.X(15) - ax.X(0), ax.Y(0) - ax.Y(0.9), "path", "path", 2)
    f.rect(ax.X(23), ax.Y(0.45), ax.X(53) - ax.X(23), ax.Y(0) - ax.Y(0.45), "active", "active", 2)
    f.line(ax.X(19), ax.Y(0), ax.X(19), ax.Y(0.7), "warn", 3.4)
    f.line(ax.X(38), ax.Y(0), ax.X(38), ax.Y(0.45), "active", 1.4, dash=True)
    f.line(ax.X(0), ax.Y(0), ax.X(57), ax.Y(0), "ink", 1.5)
    for x in (15, 19, 23, 38, 53):
        f.line(ax.X(x), ax.Y(0), ax.X(x), ax.Y(0) + 4, "ink", 1.3)
        f.text(ax.X(x), ax.Y(0) + 15, str(x), "ink", 12.5)
    f.text(ax.X(7.5), 20, "L + R", "ink", 14, bold=True)
    f.text(ax.X(38), 54, "L − R", "ink", 14, bold=True)
    f.text(ax.X(19), 40, "help", "warn", 13, bold=True)
    f.text(145, 138, "kilohertz", "ink", 13)
    return f


@figure("fm-disc")
def _():
    f = Fig(290, 256, "Red light falls straight down on a disc. From a compact disc it comes back straight up, at 24 degrees and at 54 degrees. From a film disc it comes back straight up and at 61 degrees only.")
    for k, (name, pitch) in enumerate((("CD", 1.6), ("DVD", 0.74))):
        x0, y0 = 40, 112 + 122 * k
        f.line(12, y0, 278, y0, "ink", 3)
        f.line(x0, y0, x0, y0 - 96, "muted", 1.5, dash=True)
        for m in (1, 2):
            s = m * 0.65 / pitch
            if s < 1:
                a = math.asin(s)
                _tip(f, x0, y0, x0 + 100 * math.sin(a) / max(math.cos(a), 0.55), y0 - 100 * math.cos(a) / max(math.cos(a), 0.55), "warn", 2.8)
                tip = 100 / max(math.cos(a), 0.55)
                left = a < 0.6
                f.text(x0 + tip * math.sin(a) - (9 if left else 12), y0 - tip * math.cos(a) + (4 if left else 28), f"{math.degrees(a):.0f}°", "ink", 14, "end" if left else "start", bold=True)
        f.text(276, y0 - 12, name, "ink", 14, "end", bold=True)
    return f


@figure("fm-speaker")
def _():
    f = Fig(290, 232, "Sizes over the frequency from a quarter of the border to four times it. The low half falls, the high half rises, and they cross at one half. Their sum falls to zero at the border. With the high half reversed, the sum is level at one.")
    ax = _Open(f, (34, 14, 244, 160), (-2, 2), (0, 1.14))
    f.line(ax.X(-2), ax.Y(0), ax.X(2), ax.Y(0), "ink", 1.4)
    f.line(ax.X(-2), ax.Y(0), ax.X(-2), ax.Y(1.14), "ink", 1.4)
    _curve(ax, lambda v: 1 / (1 + 4 ** v), -2, 2, "path", 2.2, 160)
    _curve(ax, lambda v: 4 ** v / (1 + 4 ** v), -2, 2, "active", 2.2, 160)
    _curve(ax, lambda v: abs(1 - 4 ** v) / (1 + 4 ** v), -2, 2, "warn", 3, 401)
    f.line(ax.X(-2), ax.Y(1), ax.X(2), ax.Y(1), "ink", 2.4, dash=True)
    for v, s in ((-2, "¼"), (-1, "½"), (0, "1"), (1, "2"), (2, "4")):
        f.text(ax.X(v), ax.Y(0) + 15, s, "ink", 13)
    for y, s in ((0.5, "½"), (1, "1")):
        f.text(ax.X(-2) - 7, ax.Y(y), s, "ink", 13, "end")
    f.text(ax.X(0), ax.Y(1.07), "reversed", "ink", 13)
    f.text(ax.X(-0.62), ax.Y(0.87), "low", "path", 13, "end", bold=True)
    f.text(ax.X(0.62), ax.Y(0.87), "high", "active", 13, "start", bold=True)
    f.text(ax.X(0.16), ax.Y(0.07), "sum", "warn", 13, "start", bold=True)
    f.text(156, 206, "frequency over 2,500 hertz", "ink", 13)
    return f


@figure("fm-gears")
def _():
    f = Fig(290, 262, "The curve of the two arrows 5 and 2, which turn once forwards and four times backwards. It is a five-sided star with small loops at its five tips. The tips are 7 from the middle, the nearest places 3.")
    ax = _Open(f, (19, 8, 252, 246), (-7.4, 7.4), (-7.2, 7.2))
    pts = [5 * cmath.exp(1j * t) + 2 * cmath.exp(-4j * t) for t in (2 * math.pi * k / 480 for k in range(481))]
    f.circle(ax.X(0), ax.Y(0), 3 * 252 / 14.8, "muted", None, 1.2)
    f.circle(ax.X(0), ax.Y(0), 7 * 252 / 14.8, "muted", None, 1.2)
    f.poly([(ax.X(p.real), ax.Y(p.imag)) for p in pts], "path", None, 2.8)
    t = math.radians(96)
    a = 5 * cmath.exp(1j * t)
    b = a + 2 * cmath.exp(-4j * t)
    _tip(f, ax.X(0), ax.Y(0), ax.X(a.real), ax.Y(a.imag), "ink", 2.4)
    _tip(f, ax.X(a.real), ax.Y(a.imag), ax.X(b.real), ax.Y(b.imag), "warn", 2.8)
    f.dot(ax.X(b.real), ax.Y(b.imag), "warn", 4)
    return f


@figure("fm-parcel")
def _():
    f = Fig(290, 232, "The chance to hold the parcel for each of the eight seats, after 2, 10 and 25 rounds. After 2 rounds five seats have a chance, the first most. After 10 rounds all have some, from 0.10 to 0.15. After 25 rounds all have nearly one eighth.")
    p, seen = [1.0] + [0.0] * 7, {}
    for s in range(1, 26):
        p = [(p[i] + p[i - 1] + p[(i + 1) % 8]) / 3 for i in range(8)]
        seen[s] = p
    for k, s in enumerate((2, 10, 25)):
        ax = _Open(f, (76, 10 + 66 * k, 204, 52), (-4.6, 4.6), (0, 0.36))
        f.line(ax.X(-4.6), ax.Y(0), ax.X(4.6), ax.Y(0), "ink", 1.3)
        f.line(ax.X(-4.6), ax.Y(0.125), ax.X(4.6), ax.Y(0.125), "warn", 1.4, dash=True)
        for i in range(-4, 4):
            if seen[s][i % 8] > 0:
                f.rect(ax.X(i + 0.5) - 8, ax.Y(seen[s][i % 8]), 16, ax.Y(0) - ax.Y(seen[s][i % 8]), "path", "path", 1.4)
        f.text(70, 42 + 66 * k, f"{s} rounds", "ink", 13, "end")
    for i in range(-4, 4):
        f.text(76 + 204 * (i + 0.5 + 4.6) / 9.2, 208, str(i % 8), "ink", 12.5)
    f.text(178, 224, "seat", "ink", 13)
    return f


@figure("fm-hiss")
def _():
    f = Fig(290, 236, "Above, a hiss that swells and fades five and a half times in half a second: the curve jumps about zero, and its mean is zero everywhere. Below, the same values squared: now the swelling itself is a slow wave above zero.")
    seed, values = 7, []
    for k in range(440):
        seed = (seed * 1103515245 + 12345) % 2147483648
        values.append((2 * seed / 2147483648 - 1) * math.sqrt((1 + 0.9 * math.cos(2 * math.pi * 11 * k / 880)) / 1.9))
    for k, (title, power) in enumerate((("the hiss", 1), ("squared", 2))):
        ax = _Open(f, (12, 24 + 104 * k, 266, 70), (0, 440), (-1, 1) if power == 1 else (0, 1))
        f.poly([(ax.X(i), ax.Y(v ** power)) for i, v in enumerate(values)], "path" if power == 1 else "active", None, 1.3)
        f.line(ax.X(0), ax.Y(0), ax.X(440), ax.Y(0), "ink", 1.3)
        if power == 2:
            _curve(ax, lambda t: (1 + 0.9 * math.cos(2 * math.pi * 11 * t / 880)) / 1.9 / 3, 0, 440, "warn", 3, 200)
        f.text(14, 14 + 104 * k, title, "ink", 13.5, "start", bold=True)
    for t, s in ((0, "0"), (220, "0.25"), (440, "0.5")):
        f.text(12 + 266 * t / 440 + (5 if t == 0 else -10 if t == 440 else 0), 212, s, "ink", 12.5)
    f.text(145, 227, "seconds", "ink", 13)
    return f


@figure("fm-tower")
def _():
    f = Fig(290, 214, "What the logger shows over the true frequency. The line rises to 0.167 hertz and then falls to zero at 0.333. The true 0.200 is shown as 0.133. The true 0.188 is shown as 0.145, which is higher.")
    ax = _Open(f, (46, 12, 232, 152), (0, 0.35), (0, 0.19))
    f.line(ax.X(0), ax.Y(0), ax.X(0.35), ax.Y(0), "ink", 1.4)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(0.19), "ink", 1.4)
    f.poly([(ax.X(0), ax.Y(0)), (ax.X(1 / 6), ax.Y(1 / 6)), (ax.X(1 / 3), ax.Y(0))], "path", None, 2.6)
    for x, y, c in ((0.2, 1 / 3 - 0.2, "active"), (0.188, 1 / 3 - 0.188, "warn")):
        f.line(ax.X(x), ax.Y(0), ax.X(x), ax.Y(y), c, 1.7, dash=True)
        f.line(ax.X(0), ax.Y(y), ax.X(x), ax.Y(y), c, 1.7, dash=True)
        f.dot(ax.X(x), ax.Y(y), c, 4.5)
    f.text(ax.X(0) - 5, ax.Y(0.1335) + 3, "0.133", "active", 12.5, "end")
    f.text(ax.X(0) - 5, ax.Y(0.1453) - 3, "0.145", "warn", 12.5, "end")
    f.text(ax.X(0.2) + 2, ax.Y(0) + 14, "0.200", "active", 12.5, "start")
    f.text(ax.X(0.188), ax.Y(0) + 14, "0.188", "warn", 12.5, "end")
    f.text(ax.X(0.333), ax.Y(0) + 14, "0.333", "ink", 12.5)
    f.text(162, 200, "true frequency in hertz", "ink", 13)
    f.text(ax.X(0) + 6, 18, "shown", "ink", 13, "start")
    return f


# -- 17.10 paper lab --------------------------------------------------------


@figure("lab17-digits")
def _():
    f = Fig(290, 206, "Six boxes in two rows and three columns. The upper row holds the numbers 0, 1, 2, the lower row 3, 4, 5. First the two boxes of each column are combined, then the three boxes of each row.")
    for k in range(6):
        x, y = 66 + 72 * (k % 3), 34 + 78 * (k // 3)
        f.rect(x, y, 52, 40, "ink", "compare", 1.6)
        f.text(x + 26, y + 21, str(k), "ink", 17, bold=True)
    for c in range(3):
        x = 66 + 72 * c + 26
        f.line(x, 76, x, 110, "warn", 3.2)
        f.text(x, 16, str(c), "ink", 14)
    for r in range(2):
        y = 34 + 78 * r + 21
        for c in range(2):
            f.line(66 + 72 * c + 54, y, 66 + 72 * c + 70, y, "path", 3.2)
        f.text(50, y, str(r), "ink", 14)
    f.text(26, 16, "k₁", "ink", 14)
    f.text(274, 16, "k₀", "ink", 14)
    f.text(92, 180, "first: columns", "warn", 13.5, bold=True)
    f.text(216, 180, "then: rows", "path", 13.5, bold=True)
    return f


@figure("lab17-steps")
def _():
    f = Fig(290, 262, "Eight places, 0 to 7, and three steps. In step 1 the places 0 and 4, 1 and 5, 2 and 6, 3 and 7 are joined. In step 2 it is 0 and 2, 1 and 3, 4 and 6, 5 and 7. In step 3 it is the neighbours 0 and 1, 2 and 3, 4 and 5, 6 and 7.")
    at = lambda k: 42 + 33 * k  # noqa: E731
    for s, (apart, high) in enumerate(((4, 44), (2, 30), (1, 18))):
        y = 62 + 80 * s
        for k in range(8):
            f.rect(at(k) - 13, y, 26, 22, "ink", "compare", 1.4)
            f.text(at(k), y + 12, str(k), "ink", 13)
        for k in range(8):
            if not k & apart:
                a, b = at(k), at(k + apart)
                f.poly([(a + (b - a) * t / 20, y - 2 - high * 4 * (t / 20) * (1 - t / 20) * 0.9) for t in range(21)], "warn" if s == 0 else "path" if s == 1 else "active", None, 2.6)
        f.text(8, y + 12, str(s + 1), "ink", 15, "start", bold=True)
    return f


@figure("lab17-clock")
def _():
    f = Fig(290, 244, "Both axes grow by factors. To the right the number of points, 2,048, 4,096 and 8,192. Upwards the time in seconds from 1 to 10,000. The seven times of the paper lie between 1 and 8 seconds. A line for N squared operations at the same speed runs from about 110 seconds to 2,500.")
    ax = _Open(f, (58, 12, 214, 186), (10.6, 13.4), (0, 4))
    f.line(ax.X(10.6), ax.Y(0), ax.X(13.4), ax.Y(0), "ink", 1.4)
    f.line(ax.X(10.6), ax.Y(0), ax.X(10.6), ax.Y(4), "ink", 1.4)
    for e, s in ((0, "1"), (1, "10"), (2, "100"), (3, "1,000"), (4, "10,000")):
        f.line(ax.X(10.6), ax.Y(e), ax.X(13.4), ax.Y(e), "muted", 1, dash=True)
        f.text(ax.X(10.6) - 6, ax.Y(e), s, "ink", 12.5, "end")
    for m, s in ((11, "2,048"), (12, "4,096"), (13, "8,192")):
        f.text(ax.X(m), ax.Y(0) + 15, s, "ink", 12.5)
    unit = 0.13 * 60 / (2 * 13 * 2**13)
    f.line(ax.X(11), ax.Y(math.log10(unit * 4**11)), ax.X(13), ax.Y(math.log10(unit * 4**13)), "warn", 2.6)
    f.line(ax.X(11), ax.Y(math.log10(unit * 22 * 2**11)), ax.X(13), ax.Y(math.log10(unit * 26 * 2**13)), "path", 2.6)
    for m, t in ((11, 0.02), (12, 0.04), (12, 0.07), (13, 0.10), (13, 0.12), (13, 0.13)):
        f.dot(ax.X(m), ax.Y(math.log10(60 * t)), "ink", 4.2)
    f.text(ax.X(11.9), ax.Y(3.1), "one by one", "warn", 13, "end", bold=True)
    f.text(ax.X(12.1), ax.Y(1.35), "in steps", "path", 13, bold=True)
    f.text(165, 232, "points", "ink", 13)
    f.text(ax.X(10.6) + 6, 24, "seconds", "ink", 12.5, "start")
    return f


@figure("lab17-line")
def _():
    f = Fig(290, 246, "A line goes back and forth through a square, in nine strands. A small circle of noise round a point on it touches only its own strand. A larger circle touches the neighbour strands as well.")
    x0, y0, side = 34, 14, 212
    f.rect(x0, y0, side, side, "ink", None, 1.6)
    pts, step = [], side / 9
    for k in range(9):
        y = y0 + step * (k + 0.5)
        row = [(x0 + 12, y), (x0 + side - 12, y)]
        pts += row if k % 2 == 0 else row[::-1]
    f.poly(pts, "path", None, 2.4)
    f.dot(x0 + 58, y0 + step * 2.5, "ink", 4)
    f.circle(x0 + 58, y0 + step * 2.5, 9, "active", None, 2.6)
    f.dot(x0 + 146, y0 + step * 5.5, "ink", 4)
    f.circle(x0 + 146, y0 + step * 5.5, 32, "warn", None, 2.6)
    f.text(256, y0 + step * 2.5, "small", "active", 13, "start")
    f.text(256, y0 + step * 5.5, "large", "warn", 13, "start")
    return f


@figure("lab17-peel")
def _():
    f = Fig(290, 224, "The share of a ball that lies in its outermost hundredth, over the number of dimensions from 1 to 10,000, which grows by factors of ten. It is 1 to 3 per cent up to three dimensions, 63 per cent at 100 and nearly 100 per cent from 500 on.")
    ax = _Open(f, (44, 12, 232, 160), (0, 4), (0, 1.06))
    f.line(ax.X(0), ax.Y(0), ax.X(4), ax.Y(0), "ink", 1.4)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(1.06), "ink", 1.4)
    _curve(ax, lambda e: 1 - 0.99 ** (10**e), 0, 4, "path", 2.8, 200)
    for n in (3, 100, 1000):
        f.dot(ax.X(math.log10(n)), ax.Y(1 - 0.99**n), "warn", 4.5)
    for e, s in ((0, "1"), (1, "10"), (2, "100"), (3, "1,000"), (4, "10,000")):
        f.text(ax.X(e) - (12 if e == 4 else 0), ax.Y(0) + 15, s, "ink", 12.5)
    for y, s in ((0, "0"), (0.5, "50 %"), (1, "100 %")):
        f.text(ax.X(0) - 6, ax.Y(y), s, "ink", 12.5, "end")
    f.text(160, 210, "dimensions", "ink", 13)
    return f


@figure("lab17-balls")
def _():
    f = Fig(300, 262, "A large circle, the space of everything that can be received. In it lie small circles of equal size, one round each signal that may be sent. They touch but do not overlap. Some space between them is left.")
    cx, cy, big, r = 150, 131, 118, 23
    f.circle(cx, cy, big, "ink", None, 2)
    for row in range(-4, 5):
        for col in range(-5, 6):
            x = cx + (2 * col + (row % 2)) * r * 1.03
            y = cy + row * r * 1.03 * math.sqrt(3)
            if math.hypot(x - cx, y - cy) + r <= big + 1:
                f.circle(x, y, r, "active", "active", 1.6)
                f.dot(x, y, "path", 3.4)
    return f


@figure("lab17-triangle")
def _():
    f = Fig(290, 300, "The inner circle has the radius root of P, the outer one root of P plus N. The signal B lies on the inner one, straight above the middle O. The noise leads at a right angle to A on the outer one. The height from B to the side OA is h. Round it lies the lens of all signals that could have caused A.")
    cx, cy, u = 128, 158, 60
    rp, rn = math.sqrt(3) * u, u
    ro = 2 * u
    f.circle(cx, cy, rp, "ink", None, 1.6)
    f.circle(cx, cy, ro, "ink", None, 1.6)
    b, a = (cx, cy - rp), (cx + rn, cy - rp)
    alpha = math.atan2(rn, rp)
    lens = [(a[0] + rn * math.cos(t), a[1] + rn * math.sin(t)) for t in (math.pi - k * (math.pi - 2 * alpha) / 30 for k in range(31))]
    back = [(cx + rp * math.sin(t), cy - rp * math.cos(t)) for t in (2 * alpha - k * 2 * alpha / 30 for k in range(31))]
    f.poly(lens + back, "active", "active", 1.6, closed=True)
    foot = (cx + rp * math.cos(alpha) * math.sin(alpha), cy - rp * math.cos(alpha) ** 2)
    f.line(cx, cy, *b, "path", 3)
    f.line(*b, *a, "warn", 3)
    f.line(cx, cy, *a, "ink", 2)
    f.line(*b, *foot, "ink", 2.6, dash=True)
    for p, s, dx, dy in (((cx, cy), "O", -13, 6), (b, "B", -13, 15), (a, "A", 12, -10)):
        f.dot(*p, "ink", 4)
        f.text(p[0] + dx, p[1] + dy, s, "ink", 15, bold=True)
    f.text(cx - 9, cy - rp / 2, "√P", "path", 15, "end")
    f.text(cx + rn / 2 - 2, 27, "√N", "warn", 15)
    f.text(cx + 34, cy - 22, "√(P+N)", "ink", 14, "start")
    f.text(foot[0] - 30, foot[1] + 2, "h", "ink", 15, bold=True)
    return f


@figure("lab17-gap")
def _():
    f = Fig(290, 246, "Bits per second and hertz, from 0 to 8, over the strength of the signal in decibels, from -10 to 30. A curve shows what is possible. Six circles for pulses with 2, 3, 4, 5, 7 and 10 steps lie to the right of it, all at the same distance of 8 decibels.")
    ax = _Open(f, (34, 12, 242, 184), (-10, 30), (0, 8))
    f.line(ax.X(-10), ax.Y(0), ax.X(30), ax.Y(0), "ink", 1.4)
    f.line(ax.X(-10), ax.Y(0), ax.X(-10), ax.Y(8), "ink", 1.4)
    _curve(ax, lambda d: math.log2(1 + 10 ** (d / 10)), -10, 24, "path", 2.8, 160)
    for b in (2, 3, 4, 5, 7, 10):
        d, y = 10 * math.log10(b * b - 1), 2 * math.log2(b)
        gap = 10 * math.log10(4.265**2 / 3)
        f.line(ax.X(d), ax.Y(y), ax.X(d + gap), ax.Y(y), "warn", 1.8)
        f.hollow(ax.X(d + gap), ax.Y(y), "warn", 4.5)
        f.text(ax.X(d + gap) + 8, ax.Y(y), str(b), "ink", 12.5, "start")
    for d in (-10, 0, 10, 20, 30):
        f.text(ax.X(d) - (6 if d == 30 else 0), ax.Y(0) + 15, str(d).replace("-", "−"), "ink", 12.5)
    for y in (0, 2, 4, 6, 8):
        f.text(ax.X(-10) - 7, ax.Y(y), str(y), "ink", 12.5, "end")
    f.text(ax.X(1), ax.Y(4.1), "possible", "path", 13, bold=True)
    f.text(155, 234, "decibels", "ink", 13)
    return f


@figure("lab17-bands")
def _():
    f = Fig(290, 214, "Four bands with the noise 1, 2, 4 and 9 as columns. Water stands above the first three up to the level 5. The fourth column rises out of the water.")
    ax = _Open(f, (34, 12, 242, 160), (0, 4), (0, 9.8))
    for k, n in enumerate((1, 2, 4, 9)):
        x = ax.X(k)
        w = ax.X(1) - ax.X(0)
        if n < 5:
            f.rect(x, ax.Y(5), w, ax.Y(n) - ax.Y(5), "active", "active", 1.4)
            f.text(x + w / 2, (ax.Y(5) + ax.Y(n)) / 2 + 1, str(5 - n), "ink", 14, bold=True)
        f.rect(x, ax.Y(n), w, ax.Y(0) - ax.Y(n), "ink", "muted", 1.4)
        f.text(x + w / 2, ax.Y(0) + 15, str(k + 1), "ink", 13)
    for y in (1, 2, 4, 5, 9):
        f.text(ax.X(0) - 7, ax.Y(y), str(y), "ink", 12.5, "end")
    f.text(155, 200, "band", "ink", 13)
    return f
