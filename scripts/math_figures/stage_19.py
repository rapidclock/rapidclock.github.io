"""Figures of Stage 19, discrete mathematics."""

from __future__ import annotations

import math

from . import Axes, Fig, figure
from .stage_12 import _Open
from .stage_15 import _tip


# -- 19.1 divisibility, primes and Euclid's algorithm -------------------------


def _wheel(f, x, y, r, cog, hits, names=None, r_dot=5.5):
    """A tyre with one place for each tooth of the cog. hits: list of places that touch the road, in order."""
    f.circle(x, y, r, "ink", None, 2.4)
    put = lambda place, d: (x + d * math.sin(2 * math.pi * place / cog), y - d * math.cos(2 * math.pi * place / cog))  # noqa: E731
    for k in range(cog):
        f.line(*put(k, r - 5), *put(k, r + 5), "muted", 1.4)
    for i, place in enumerate(hits):
        f.dot(*put(place, r), "warn", r_dot)
        if names:
            px, py = put(place, r + (19 if len(names) > 9 or place == 0 else 34))
            f.text(px, py + 5, names[i], "ink", 14)


@figure("dv-bike")
def _():
    f = Fig(560, 236, "The drive of a bicycle from the side. On the left the rear wheel with a small cog of 18 teeth. The tyre is worn through at three places at equal distances. On the right the large chainring with 48 teeth and the crank. A chain runs round both.")
    x, y, r = 124, 114, 94
    f.circle(x, y, r, "ink", None, 9)
    f.circle(x, y, r - 12, "muted", None, 1.4)
    for k in range(12):
        a = math.pi * k / 6 + 0.13
        f.line(x + 24 * math.cos(a), y + 24 * math.sin(a), x + (r - 12) * math.cos(a), y + (r - 12) * math.sin(a), "muted", 0.9)
    for k in range(3):
        a = math.radians(90 + 120 * k)
        f.arc(x, y, r, -math.degrees(a) - 7, -math.degrees(a) + 7, "warn", 9)
    f.circle(x, y, 22, "path", "path", 2.4)
    cx, cy, cr = 388, 118, 54
    f.circle(cx, cy, cr, "path", "path", 2.4)
    f.line(x - 2, y - 22, cx - 5, cy - cr, "ink", 2.6)
    f.line(x - 2, y + 22, cx - 5, cy + cr, "ink", 2.6)
    f.line(cx, cy, cx + 64, cy - 46, "ink", 6)
    f.line(cx + 52, cy - 50, cx + 82, cy - 50, "ink", 5)
    f.dot(cx, cy, "ink", 6)
    f.dot(x, y, "ink", 5)
    f.text(cx, cy + 32, "48 teeth", "path", 15, bold=True)
    f.text(236, y - 66, "18 teeth", "path", 15, "start", bold=True)
    f.line(231, y - 71, 141, y - 17, "path", 1.4)
    f.text(238, 216, "worn through", "warn", 15, "start", bold=True)
    f.line(232, 211, 136, 211, "warn", 1.4)
    return f


@figure("dv-spots")
def _():
    f = Fig(560, 262, "Two tyres with 18 marks each. On the left, with 48 teeth in front, the wheel stops at mark 0, then 12, then 6, then 0 again: three spots. On the right, with 49 teeth in front, it stops at 0, 13, 8, 3, 16 and so on, and all 18 marks are used once before the first one comes back.")
    _wheel(f, 134, 136, 88, 18, [48 * k % 18 for k in range(3)], ["0, 3, 6", "1, 4, 7", "2, 5, 8"])
    _wheel(f, 420, 136, 88, 18, [49 * k % 18 for k in range(18)], [str(k) for k in range(18)])
    f.text(134, 132, "48 : 18", "path", 17, bold=True)
    f.text(134, 154, "3 spots", "ink", 15)
    f.text(420, 132, "49 : 18", "path", 17, bold=True)
    f.text(420, 154, "18 spots", "ink", 15)
    return f


@figure("dv-cut")
def _():
    f = Fig(560, 250, "A rectangle 48 wide and 18 high. Two squares of side 18 are cut off from the left. A strip 12 wide and 18 high is left. One square of side 12 is cut off from it, then two squares of side 6 fill the rest exactly.")
    s, x0, y0 = 10.4, 30, 18
    sq = [(0, 0, 18, "path"), (18, 0, 18, "path"), (36, 0, 12, "done"), (36, 12, 6, "warn"), (42, 12, 6, "warn")]
    for x, y, a, colour in sq:
        f.rect(x0 + s * x, y0 + s * y, s * a, s * a, colour, colour, 2.4)
        f.text(x0 + s * (x + a / 2), y0 + s * (y + a / 2) + 6, str(a), colour, 22 if a > 6 else 17, bold=True)
    f.text(x0 + s * 24, y0 + s * 18 + 28, "48", "ink", 16)
    f.text(x0 - 14, y0 + s * 9 + 5, "18", "ink", 16)
    return f


@figure("dv-reach")
def _():
    f = Fig(560, 162, "A number line from minus 24 to 60. The multiples of 6 are marked with dots. Labels: 48 minus 2 times 18 is 12, 3 times 18 minus 48 is 6, 48 minus 18 is 30. Between the multiples of 6 there is nothing.")
    ax = _Open(f, (20, 40, 520, 60), (-26, 62), (-1, 1))
    f.line(ax.X(-26), ax.Y(0), ax.X(62), ax.Y(0), "ink", 1.8)
    for v in range(-24, 61):
        if v % 6:
            f.line(ax.X(v), ax.Y(0) - 4, ax.X(v), ax.Y(0) + 4, "muted", 1.1)
        else:
            f.dot(ax.X(v), ax.Y(0), "path" if v in (48, 18) else "done", 6)
            f.text(ax.X(v), ax.Y(0) + 26, str(v).replace("-", "−"), "path" if v in (48, 18) else "ink", 14, bold=v in (48, 18))
    for v, y, words in ((6, 16, "3 · 18 − 48"), (12, 36, "48 − 2 · 18"), (30, 16, "48 − 18")):
        f.line(ax.X(v), y + 6, ax.X(v), ax.Y(0) - 9, "done", 1.2)
        f.text(ax.X(v) + 4, y, words, "done", 14, "start")
    f.text(280, 144, "dots: everything that 48 and 18 can make together", "muted", 14)
    return f


@figure("dv-bricks")
def _():
    f = Fig(342, 176, "Two overlapping groups of bricks. The number 48 owns the bricks 2, 2, 2, 2 and 3. The number 18 owns 2, 3 and 3. One 2 and one 3 lie in the common part, whose product is 6. All bricks together make 144.")
    f.rect(8, 34, 226, 96, "path", None, 2.4, r=16)
    f.rect(150, 46, 184, 72, "warn", None, 2.4, r=16)
    for x, n, colour in ((38, 2, "path"), (78, 2, "path"), (118, 2, "path"), (174, 2, "done"), (212, 3, "done"), (278, 3, "warn")):
        f.rect(x - 16, 66, 32, 32, colour, colour, 2)
        f.text(x, 88, str(n), colour, 18, bold=True)
    f.text(24, 24, "48", "path", 17, "start", bold=True)
    f.text(320, 36, "18", "warn", 17, "end", bold=True)
    f.text(192, 154, "common: 2 · 3 = 6", "done", 15, bold=True)
    return f


@figure("dv-timers")
def _():
    f = Fig(560, 168, "Two rows of a time line from 0 to 30 minutes. In the upper row the 9 minute timer runs out at 9, 18 and 27. In the lower row the 14 minute timer runs out at 14 and 28. A band marks the ten minutes from 18 to 28.")
    ax = _Open(f, (76, 20, 466, 106), (0, 30), (0, 1))
    f.rect(ax.X(18), 24, ax.X(28) - ax.X(18), 100, "new", "new", 0.01)
    f.text(ax.X(23), 18, "10 minutes", "new", 15, bold=True)
    for y, step, colour, name in ((50, 9, "path", "9 min"), (98, 14, "warn", "14 min")):
        f.text(66, y + 5, name, colour, 15, "end", bold=True)
        k = 0
        while (k + 1) * step <= 30:
            f.rect(ax.X(k * step) + 1, y - 13, ax.X((k + 1) * step) - ax.X(k * step) - 2, 26, colour, colour, 2)
            f.text(ax.X((k + 1) * step) - 6, y + 5, str((k + 1) * step), colour, 14, "end")
            k += 1
    f.line(ax.X(0), 128, ax.X(30), 128, "ink", 1.6)
    for v in (0, 5, 10, 15, 20, 25, 30):
        f.line(ax.X(v), 124, ax.X(v), 132, "ink", 1.4)
        f.text(ax.X(v), 150, str(v), "ink", 13)
    return f


@figure("dv-balance")
def _():
    f = Fig(342, 176, "A balance in equilibrium. On the left pan lies the parcel together with one weight of 84. On the right pan lie two weights of 60.")
    f.line(171, 34, 171, 150, "ink", 4)
    f.line(124, 152, 218, 152, "ink", 5)
    f.line(66, 40, 276, 40, "ink", 4)
    f.dot(171, 40, "ink", 6)
    for cx in (66, 276):
        f.line(cx, 40, cx - 44, 112, "muted", 1.4)
        f.line(cx, 40, cx + 44, 112, "muted", 1.4)
        f.line(cx - 52, 113, cx + 52, 113, "ink", 3)
    f.rect(26, 80, 40, 32, "new", "new", 2)
    f.text(46, 101, "?", "new", 18, bold=True)
    for x, w, colour in ((71, 84, "path"), (238, 60, "warn"), (277, 60, "warn")):
        f.rect(x, 84, 35, 28, colour, colour, 2)
        f.text(x + 17.5, 103, str(w), colour, 15, bold=True)
    return f


_BAGS = ((664, 1, 0), (423, 0, 1), (241, 1, -1), (182, -1, 2), (59, 2, -3), (5, -7, 11))


@figure("dv-bags")
def _():
    f = Fig(342, 250, "Six bars, the remainders 664, 423, 241, 182, 59 and 5. At the end of each bar a second mark shows how wrong it may be: 1, 1, 2, 3, 5 and 18. At the last bar the possible error is larger than the bar.")
    x0, s = 62, 0.355
    for i, (r, u, v) in enumerate(_BAGS):
        y = 22 + 34 * i
        bad = abs(u) + abs(v)
        colour = "warn" if i == 5 else "done" if i == 4 else "path"
        f.rect(x0, y - 9, max(s * r, 2), 18, colour, colour, 2)
        f.text(x0 - 8, y + 5, str(r), colour, 15, "end", bold=True)
        f.text(x0 + s * r + 10, y + 5, f"± {bad}", "ink", 14, "start")
    f.line(x0, 8, x0, 208, "ink", 1.6)
    f.text(171, 236, "59 is a bolt, 5 is only noise", "ink", 14)
    return f


def _beat(f, x, y, r, pattern, name):
    """A rhythm on a circle. x in the pattern is a stroke, a dot is a rest. The first place is on top."""
    n = len(pattern)
    put = lambda k, d=r: (x + d * math.sin(2 * math.pi * k / n), y - d * math.cos(2 * math.pi * k / n))  # noqa: E731
    f.circle(x, y, r, "muted", None, 1.2)
    on = [k for k in range(n) if pattern[k] == "x"]
    f.poly([put(k) for k in on], "path", "path", 2.4, closed=True)
    for k in range(n):
        if k in on:
            f.dot(*put(k), "path", 6)
        else:
            f.hollow(*put(k), "muted", 4.5)
    f.text(x, y + 6, name, "ink", 15, bold=True)


@figure("dv-rhythm")
def _():
    f = Fig(560, 184, "Three circles with strokes and rests. With 3 strokes on 8 places the gaps are 3, 3, 2. With 5 strokes on 8 places the gaps are 2, 1, 2, 1, 2. With 5 strokes on 13 places the gaps are 3, 2, 3, 2, 3.")
    for x, pattern, name in ((96, "x..x..x.", "3 of 8"), (280, "x.xx.xx.", "5 of 8"), (464, "x..x.x..x.x..", "5 of 13")):
        _beat(f, x, 92, 74, pattern, name)
    return f


@figure("dv-golden")
def _():
    f = Fig(292, 196, "A rectangle 21 wide and 13 high. Each step cuts off only one square: 13, 8, 5, 3, 2, 1 and 1. The squares wind inwards like a snail shell.")
    s, x0, y0 = 12.6, 14, 14
    sq = [(0, 0, 13), (13, 0, 8), (16, 8, 5), (13, 10, 3), (13, 8, 2), (15, 8, 1), (15, 9, 1)]
    for i, (x, y, a) in enumerate(sq):
        colour = ("path", "done", "warn")[i % 3]
        f.rect(x0 + s * x, y0 + s * y, s * a, s * a, colour, colour, 2)
        if a > 1:
            f.text(x0 + s * (x + a / 2), y0 + s * (y + a / 2) + 5, str(a), colour, 18 if a > 3 else 14, bold=True)
    return f


@figure("dv-fuse")
def _():
    f = Fig(292, 150, "Two rows of ticks on a time line of 80 minutes. The cooler starts at 0, 10, 20 and so on. The compressor starts at 3, 17, 31, 45, 59 and 73. The upper ticks are all even numbers, the lower ones all odd, and no pair meets.")
    ax = _Open(f, (14, 30, 264, 70), (0, 80), (0, 1))
    for v in range(0, 81, 10):
        f.line(ax.X(v), 30, ax.X(v), 60, "path", 3)
    for v in range(3, 81, 14):
        f.line(ax.X(v), 66, ax.X(v), 96, "warn", 3)
        f.text(ax.X(v), 114, str(v), "warn", 13)
    f.text(14, 20, "cooler: every 10", "path", 14, "start", bold=True)
    f.text(14, 138, "compressor: every 14, first at 3", "warn", 14, "start", bold=True)
    return f
