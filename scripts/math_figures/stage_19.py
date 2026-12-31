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


# -- 19.2 modular-arithmetic -------------------------------------------------


def _dial(f, cx, cy, r, n, k, d=0.0):
    """The place of number k on a round dial with n places, 0 at the top."""
    t = 2 * math.pi * k / n
    return cx + (r + d) * math.sin(t), cy - (r + d) * math.cos(t)


def _place(f, x, y, r, colour, name, ink="ink", size=12, bold=False):
    f.hollow(x, y, colour, r)
    f.text(x, y + 0.5, name, ink, size, bold=bold)


def _hop(f, p, q, colour, gap=9, width=1.8):
    """An arrow from place p to place q that leaves room for the numbers."""
    (x0, y0), (x1, y1) = p, q
    size = math.hypot(x1 - x0, y1 - y0)
    u, v = (x1 - x0) / size, (y1 - y0) / size
    f.line(x0 + gap * u, y0 + gap * v, x1 - gap * u, y1 - gap * v, colour, width, arrow=True)


@figure("md-app")
def _():
    f = Fig(342, 132, "A box of a bank app with the account number DE89 3704 0044 0582 0130 00. The digit 8 in the fourth group has a ring round it. Below stands: This number is not correct.")
    f.rect(6, 8, 330, 82, "muted", None, 1.6, r=10)
    f.text(20, 30, "Account number (IBAN)", "muted", 13, "start")
    row = ["DE89", "3704", "0044", "0582", "0130", "00"]
    x = 20
    for k, part in enumerate(row):
        for j, c in enumerate(part):
            wrong = k == 3 and j == 2
            f.text(x, 66, c, "warn" if wrong else "ink", 17, bold=wrong)
            if wrong:
                f.circle(x + 5, 65.5, 11.5, "warn", None, 1.8)
            x += 12
        x += 9
    f.text(20, 116, "This number is not correct.", "warn", 15, "start", True)
    return f


@figure("md-wound")
def _():
    f = Fig(342, 330, "A dial with seven places, 0 to 6. The numbers 0 to 24 run round it in a spiral that grows outwards. On the ray of place 3 lie the numbers 3, 10, 17 and 24.")
    cx, cy = 171, 166
    names = ["0", "1", "2", "3", "4", "5", "6"]
    for k in range(7):
        x0, y0 = _dial(f, cx, cy, 26, 7, k)
        x1, y1 = _dial(f, cx, cy, 134, 7, k)
        f.line(x0, y0, x1, y1, "compare" if k == 3 else "muted", 5 if k == 3 else 1)
        x, y = _dial(f, cx, cy, 151, 7, k)
        f.text(x, y, names[k], "compare" if k == 3 else "ink", 16, bold=True)

    def spot(t):
        return _dial(f, cx, cy, 38 + 26 * t / 7, 7, t)

    f.poly([spot(t / 12) for t in range(-6, 12 * 25 + 1)], "path", None, 2)
    for k in range(25):
        x, y = spot(k)
        _place(f, x, y, 10.5, "compare" if k % 7 == 3 else "path", str(k), "compare" if k % 7 == 3 else "ink", 12)
    return f


@figure("md-rect")
def _():
    f = Fig(342, 258, "A rectangle of small squares, 17 wide and 9 high. The width is cut into 3, 7 and 7, the height into 2 and 7. Only the corner of 2 rows with 3 squares is tinted. All other blocks have a side of 7.")
    x0, y0, s = 58, 34, 14.5
    w, h = 17, 9
    f.rect(x0, y0, 3 * s, 2 * s, "active", "active", 2)
    for a, b, c, d in ((3, 0, 7, 2), (10, 0, 7, 2), (0, 2, 3, 7), (3, 2, 7, 7), (10, 2, 7, 7)):
        f.rect(x0 + a * s, y0 + b * s, c * s, d * s, "path", None, 1.6)
    for k in range(1, w):
        f.line(x0 + k * s, y0, x0 + k * s, y0 + h * s, "muted", 0.6)
    for k in range(1, h):
        f.line(x0, y0 + k * s, x0 + w * s, y0 + k * s, "muted", 0.6)
    for a, c, t in ((0, 3, "3"), (3, 7, "7"), (10, 7, "7")):
        f.text(x0 + (a + c / 2) * s, 24, t, "active" if t == "3" else "ink", 15, bold=t == "3")
    f.text(42, y0 + s, "2", "active", 15, bold=True)
    f.text(42, y0 + 5.5 * s, "7", "ink", 15)
    f.text(x0 + w * s / 2, y0 + h * s + 24, "17 in a row = 3 + two sevens", "ink", 14)
    f.text(x0 + w * s / 2, y0 + h * s + 43, "9 rows = 2 + one seven", "ink", 14)
    f.text(x0 + w * s / 2, y0 + h * s + 68, "only the corner of 2 times 3 counts", "active", 14, bold=True)
    return f


@figure("md-ladder")
def _():
    f = Fig(342, 196, "The powers 1, 2, 4, 8 and 16 of ten and their remainders on division by 97: 10, 3, 9, 81 and 62. Each comes from the one before by squaring. The powers 1, 2, 4 and 16 are marked, because they add up to 23.")
    vals = [("1", "10", 1), ("2", "3", 1), ("4", "9", 1), ("8", "81", 0), ("16", "62", 1)]
    f.text(8, 26, "power", "muted", 13, "start")
    f.text(8, 62, "rest", "muted", 13, "start")
    f.text(8, 128, "23 =", "muted", 13, "start")
    for k, (p, v, on) in enumerate(vals):
        x = 74 + 60 * k
        f.text(x, 26, p, "ink", 15)
        f.rect(x - 20, 44, 40, 34, "active" if on else "muted", "active" if on else None, 2 if on else 1.2, r=6)
        f.text(x, 62, v, "ink" if on else "muted", 16, bold=bool(on))
        f.text(x, 128, p if on else "·", "active" if on else "muted", 16, bold=bool(on))
        if k < 4:
            f.line(x + 22, 61, x + 38, 61, "path", 1.8, arrow=True)
            f.text(x + 30, 97, "square", "path", 11)
        if on and k < 4:
            f.text(x + (60 if k == 2 else 30), 128, "+", "ink", 15)
    f.text(171, 164, "10 · 3 · 9 · 62 leaves 56", "active", 15, bold=True)
    f.text(171, 184, "four squarings, three products", "ink", 13)
    return f


@figure("md-rings")
def _():
    f = Fig(560, 226, "Three dials. Times 3 on a dial of 7: one ring through 1, 3, 2, 6, 4, 5 and back to 1. Times 2 on a dial of 7: two rings, 1, 2, 4 and 3, 6, 5. Times 2 on a dial of 12: from 1 to 2 to 4, and then 4 and 8 in turn.")
    for cx, n, a, starts, name, note in (
        (96, 7, 3, (1,), "times 3, dial of 7", "one ring of six"),
        (280, 7, 2, (1, 3), "times 2, dial of 7", "two rings of three"),
        (464, 12, 2, (1,), "times 2, dial of 12", "a tail, then a ring"),
    ):
        cy, r = 112, 66
        f.circle(cx, cy, r, "muted", None, 0.8)
        for j, z in enumerate(starts):
            seen = []
            while z not in seen:
                seen.append(z)
                y = a * z % n
                tail = n == 12 and z in (1, 2)
                _hop(f, _dial(f, cx, cy, r, n, z), _dial(f, cx, cy, r, n, y), "warn" if tail else ("compare" if j else "path"), 11)
                z = y
        for k in range(n):
            x, y = _dial(f, cx, cy, r, n, k)
            used = k and (n == 7 or k in (1, 2, 4, 8))
            _place(f, x, y, 9.5, "ink" if used else "muted", str(k), "ink" if used else "muted", 12)
        f.text(cx, 20, name, "ink", 14, bold=True)
        f.text(cx, 214, note, "ink", 14)
    return f


@figure("md-fold")
def _():
    f = Fig(342, 250, "Two pairs of columns with the numbers 0 to 9. Times 2: the arrows from 0 and 5 meet at 0, those from 1 and 6 at 2, and so on, and the odd numbers on the right are never hit. Times 3: every number on the right is hit exactly once.")
    for x, a, name in ((22, 2, "times 2"), (198, 3, "times 3")):
        f.text(x + 61, 18, name, "ink", 15, bold=True)
        for k in range(10):
            y = 42 + 21 * k
            f.text(x, y, str(k), "ink", 13)
            hit = any(a * j % 10 == k for j in range(10))
            f.text(x + 122, y, str(k), "ink" if hit else "muted", 13, bold=hit)
            f.line(x + 10, y, x + 110, 42 + 21 * (a * k % 10), "compare" if a == 2 and k >= 5 else "path", 1.4, arrow=True)
    return f


@figure("md-ticket")
def _():
    import datetime

    f = Fig(342, 238, "A table of dots: the years 1998 to 2010 across, the days of the week down. The dot for 14 June goes down one row each year and two rows in 2000, 2004 and 2008. It lies on Friday only in 2002.")
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    y0, dy = 26, 26
    f.rect(44, y0 + 4 * dy - 12, 292, 24, "active", "active", 0)
    for k, d in enumerate(days):
        f.text(38, y0 + dy * k, d, "active" if k == 4 else "ink", 13, "end", k == 4)
        f.line(46, y0 + dy * k, 334, y0 + dy * k, "muted", 0.6)
    spots = []
    for j, year in enumerate(range(1998, 2011)):
        x = 58 + 22.4 * j
        k = datetime.date(year, 6, 14).weekday()
        spots.append((x, y0 + dy * k, year, k))
    for (x0, a, _, j), (x1, b, year, k) in zip(spots, spots[1:]):
        if k > j:
            f.line(x0, a, x1, b, "warn" if k - j == 2 else "path", 1.8)
    for x, y, year, k in spots:
        f.dot(x, y, "active" if k == 4 else "path", 6 if k == 4 else 4.5)
        if year % 2 == 0:
            f.text(x, y0 + 6 * dy + 26, str(year), "active" if k == 4 else "ink", 11.5, bold=k == 4)
    f.text(190, y0 + 6 * dy + 48, "two rows down: a 29 February lies between", "warn", 13)
    return f


@figure("md-swap")
def _():
    f = Fig(342, 196, "Two rows with the thirteen digits of a barcode under the weights 1 and 3 in turn. In the second row the neighbours 7 and 2 have changed places. The totals are 100 and 90, and both end in 0.")
    good = [4, 0, 1, 2, 3, 4, 5, 7, 2, 6, 0, 9, 1]
    bad = good[:7] + [2, 7] + good[9:]
    f.text(171, 18, "weights", "muted", 13)
    for k in range(13):
        x = 27 + 24 * k
        w = 1 if k % 2 == 0 else 3
        on = k in (7, 8)
        f.text(x, 38, str(w), "muted", 13)
        for y, row in ((74, good), (132, bad)):
            f.rect(x - 10, y - 17, 20, 25, "warn" if on else "muted", "warn" if on else None, 1.8 if on else 0.8, r=3)
            f.text(x, y - 3.5, str(row[k]), "ink", 15, bold=on)
    f.text(171, 100, "total 100", "done", 14, bold=True)
    f.text(171, 158, "total 90", "done", 14, bold=True)
    f.text(171, 184, "both end in 0, so both are accepted", "warn", 14)
    return f


@figure("md-pairs")
def _():
    f = Fig(280, 252, "Seven players on a ring, numbered 0 to 6. Three parallel lines join 0 with 4, 1 with 3 and 5 with 6. Player 2 has no partner.")
    cx, cy, r = 140, 132, 92
    f.text(cx, 16, "round 4", "ink", 15, bold=True)
    for i in range(7):
        j = (4 - i) % 7
        if i < j:
            x0, y0 = _dial(f, cx, cy, r, 7, i)
            x1, y1 = _dial(f, cx, cy, r, 7, j)
            f.line(x0, y0, x1, y1, "path", 2.4)
    for k in range(7):
        x, y = _dial(f, cx, cy, r, 7, k)
        free = k == 2
        _place(f, x, y, 14, "active" if free else "path", str(k), "active" if free else "ink", 15, bold=free)
    x, y = _dial(f, cx, cy, r, 7, 2)
    f.text(x - 2, y + 34, "rests", "active", 13, bold=True)
    return f


@figure("md-twelve")
def _():
    f = Fig(290, 262, "A dial with the twelve notes of the octave, C at the top. Arrows of seven steps each make a star that visits every note once.")
    cx, cy, r = 145, 130, 94
    names = ["C", "C♯", "D", "D♯", "E", "F", "F♯", "G", "G♯", "A", "A♯", "B"]
    for k in range(12):
        _hop(f, _dial(f, cx, cy, r, 12, k), _dial(f, cx, cy, r, 12, k + 7), "path", 11, 1.3)
    for k in range(12):
        x, y = _dial(f, cx, cy, r, 12, k)
        _place(f, x, y, 10, "ink", str(k), "ink", 12)
        x, y = _dial(f, cx, cy, r + 23, 12, k)
        f.text(x, y, names[k], "muted", 13)
    return f


@figure("md-rota")
def _():
    f = Fig(290, 206, "Six weeks of seven days, numbered 0 to 41. The free days 4, 5, 10, 11, 16, 17 and so on are tinted. Only in week 6 are Saturday and Sunday, the days 40 and 41, both free.")
    for k, d in enumerate(("M", "T", "W", "T", "F", "S", "S")):
        f.text(74 + 31 * k, 18, d, "active" if k > 4 else "ink", 14, bold=k > 4)
    for t in range(42):
        x, y = 74 + 31 * (t % 7), 40 + 27 * (t // 7)
        free = t % 6 in (4, 5)
        f.rect(x - 14, y - 12, 28, 24, "done" if free else "muted", "done" if free else None, 1.8 if free else 0.8, r=3)
        f.text(x, y, str(t), "ink" if free else "muted", 12, bold=free)
    for w in range(6):
        f.text(8, 40 + 27 * w, f"week {w + 1}", "active" if w == 5 else "ink", 12, "start", w == 5)
    return f


@figure("md-lattice")
def _():
    f = Fig(342, 208, "Two square pictures with twelve dots each. In both, the dots lie on a few slanted lines. The right picture is the left one, turned upside down.")
    for x0, a in ((30, 7), (202, 6)):
        s = 10.4
        f.rect(x0, 30, 13 * s, 13 * s, "muted", None, 1)
        f.text(x0 + 6.5 * s, 18, f"times {a}", "ink", 14, bold=True)
        for c in range(-1 if a == 7 else 0, 3):
            # lines through the points: next = z/2 + c*13/2, mirrored for 6
            pts = []
            for u in range(0, 131):
                z = u / 10
                y = z / 2 + 6.5 * c
                if 0 <= y <= 13:
                    y = y if a == 7 else 13 - y
                    pts.append((x0 + s * z, 30 + s * (13 - y)))
            if len(pts) > 1:
                f.poly(pts, "compare", None, 1, dash=True)
        for z in range(1, 13):
            f.dot(x0 + s * z, 30 + s * (13 - a * z % 13), "path", 3.6)
    f.text(171, 190, "across: one number, up: the next one", "ink", 13)
    return f


@figure("md-randu")
def _():
    f = Fig(290, 236, "About 1,500 dots. They all lie on fifteen steep, equally spaced stripes, and the space between the stripes is empty.")
    z, m = 1, 2**31
    row = []
    for _ in range(1500):
        row.append(z)
        z = 65539 * z % m
    x0, y0, w, h = 26, 14, 252, 180
    f.rect(x0, y0, w, h, "muted", None, 1)
    for a, b, c in zip(row[20:], row[21:], row[22:]):
        u = (9 * a - 6 * b) / m
        f.dot(x0 + w * (u + 6) / 15, y0 + h * (1 - c / m), "path", 1.3)
    for k in (-6, 0, 9):
        f.text(x0 + w * (k + 6) / 15, y0 + h + 16, str(k).replace("-", "−"), "ink", 12)
    f.text(x0 + w / 2, y0 + h + 36, "9 times the first − 6 times the second", "ink", 13)
    f.text(12, y0 + 12, "1", "ink", 12)
    f.text(12, y0 + h, "0", "ink", 12)
    return f


# -- 19.3 inverses, Fermat and Euler ------------------------------------------


def _riffle(row, top_stays=True):
    """One perfect shuffle: cut in the middle and lay the halves into each other."""
    half = len(row) // 2
    first, second = (row[:half], row[half:]) if top_stays else (row[half:], row[:half])
    return [c for pair in zip(first, second) for c in pair]


def _star(f, cx, cy, r, n, step, colour="path"):
    """n places on a ring, joined in steps."""
    k = 0
    for _ in range(n):
        _hop(f, _dial(f, cx, cy, r, n, k), _dial(f, cx, cy, r, n, k + step), colour, 11, 1.4)
        k += step


@figure("iv-cut")
def _():
    f = Fig(342, 264, "A deck of eight cards, numbered 0 to 7 from the top. It is cut into 0 to 3 and 4 to 7. After the shuffle the order from the top is 0, 4, 1, 5, 2, 6, 3, 7. Arrows show where each card goes.")
    f.text(60, 16, "before", "ink", 14, bold=True)
    f.text(282, 16, "after", "ink", 14, bold=True)
    row = _riffle(list(range(8)))
    for k in range(8):
        colour = "path" if k < 4 else "compare"
        y = 42 + 25 * k + (10 if k > 3 else 0)
        f.rect(28, y - 10, 64, 20, colour, colour, 1.6, r=3)
        f.text(60, y, str(k), "ink", 14, bold=True)
        j = row.index(k)
        y1 = 47 + 25 * j
        f.rect(250, y1 - 10, 64, 20, colour, colour, 1.6, r=3)
        f.text(282, y1, str(k), "ink", 14, bold=True)
        f.line(95, y, 246, y1, colour, 1.5, arrow=True)
    f.line(14, 129.5, 104, 129.5, "warn", 1.6, True)
    f.text(14, 252, "The dashed line: cut here", "warn", 13, "start")
    return f


@figure("iv-eight")
def _():
    f = Fig(342, 390, "Nine small pictures of a deck of 52 cards. Across is the place in the deck, upwards the number of the card. Before the first shuffle the dots make one rising line. After one shuffle they make two lines, after two four, and so on. After seven shuffles there are two lines again, and after eight the single line is back.")
    row, s = list(range(52)), 94 / 51
    for k in range(9):
        x0, y0 = 14 + 112 * (k % 3), 26 + 128 * (k // 3)
        f.rect(x0 - 4, y0 - 4, 102, 102, "done" if k in (0, 8) else "muted", None, 1.8 if k in (0, 8) else 0.8)
        for i, c in enumerate(row):
            f.dot(x0 + s * i, y0 + 94 - s * c, "done" if k in (0, 8) else "path", 1.7)
        f.text(x0 + 47, y0 - 14, ("before", "1", "2", "3", "4", "5", "6", "7", "after 8")[k], "ink", 13, bold=k in (0, 8))
        row = _riffle(row)
    return f


@figure("iv-undo")
def _():
    f = Fig(342, 216, "Three columns with the numbers 0 to 6. Arrows from the first to the second column multiply by 3. Arrows from the second to the third multiply by 5. Every number comes back to its own height.")
    for x, name in ((30, "start"), (171, "times 3"), (312, "times 5")):
        f.text(x, 14, name, "ink", 14, bold=True)
        for k in range(7):
            f.text(x, 42 + 26 * k, str(k), "ink", 14)
    for k in range(7):
        on = k == 4
        f.line(42, 42 + 26 * k, 158, 42 + 26 * (3 * k % 7), "active" if on else "path", 2.6 if on else 1.3, arrow=True)
        f.line(184, 42 + 26 * k, 300, 42 + 26 * (5 * k % 7), "active" if k == 5 else "path", 2.6 if k == 5 else 1.3, arrow=True)
    return f


@figure("iv-order")
def _():
    f = Fig(342, 156, "Two rows. Above the numbers 1 to 6, below the numbers 3, 6, 2, 5, 1, 4. Arrows go from each number of the upper row to three times this number on the dial of 7. The lower row holds the same six numbers in another order.")
    for k in range(1, 7):
        x = 82 + 44 * (k - 1)
        _place(f, x, 30, 14, "path", str(k), size=15)
        _place(f, x, 122, 14, "done", str(3 * k % 7), size=15)
        f.line(x, 47, x, 104, "path", 1.8, arrow=True)
        f.text(x + 15, 74, "·3", "muted", 12)
    f.text(28, 30, "row 1", "ink", 13)
    f.text(28, 122, "row 2", "ink", 13)
    return f


@figure("iv-two-dials")
def _():
    f = Fig(342, 214, "A table with three rows for the dial of 3 and five columns for the dial of 5. The numbers 0 to 14 are written into it along slanted lines, each once. Eight fields are tinted: those not in row 0 and not in column 0.")
    x0, y0, w, h = 66, 50, 52, 42
    f.text(x0 + 2.5 * w, 12, "place on the dial of 5", "ink", 13)
    f.text(18, y0 + 1.5 * h, "dial", "ink", 13)
    f.text(18, y0 + 1.5 * h + 17, "of 3", "ink", 13)
    for c in range(5):
        f.text(x0 + (c + 0.5) * w, 36, str(c), "muted", 14, bold=True)
    for r in range(3):
        f.text(x0 - 14, y0 + (r + 0.5) * h, str(r), "muted", 14, bold=True)
    for k in range(15):
        r, c = k % 3, k % 5
        unit = r and c
        f.rect(x0 + c * w, y0 + r * h, w, h, "done" if unit else "muted", "done" if unit else None, 1.6 if unit else 0.8)
        f.text(x0 + (c + 0.5) * w, y0 + (r + 0.5) * h, str(k), "ink" if unit else "muted", 16, bold=bool(unit))
    f.text(x0 + 2.5 * w, y0 + 3 * h + 20, "2 rows with 4 fields each are left: 8", "done", 14, bold=True)
    return f


@figure("iv-rings")
def _():
    f = Fig(342, 152, "The twelve numbers from 1 to 12 in three rings of four. Times 5 on the dial of 13 leads round each ring: 1, 5, 12, 8, then 2, 10, 11, 3, then 4, 7, 9, 6.")
    for i, z in enumerate((1, 2, 4)):
        cx, cy, colour = 58 + 113 * i, 66, ("active", "path", "path")[i]
        spots = [(cx, cy - 38), (cx + 38, cy), (cx, cy + 38), (cx - 38, cy)]
        for p, q in zip(spots, spots[1:] + spots[:1]):
            _hop(f, p, q, colour, 15, 1.7)
        for p in spots:
            _place(f, *p, 13, colour, str(z), size=14)
            z = 5 * z % 13
        f.text(cx, 134, ("begins at 1", "times 2", "times 4")[i], "ink", 13)
    return f


@figure("iv-store")
def _():
    f = Fig(342, 268, "A ring with 96 compartments and a window at the top. One pulse turns it by 35 compartments. After eleven pulses, a good four turns, the compartment next to the first one stands at the window. The stops of the eleven pulses are marked.")
    cx, cy, r = 171, 146, 100
    for k in range(96):
        x0, y0 = _dial(f, cx, cy, r - 8, 96, k)
        x1, y1 = _dial(f, cx, cy, r + 4, 96, k)
        f.line(x0, y0, x1, y1, "muted", 1)
    f.circle(cx, cy, r + 4, "ink", None, 1.6)
    f.circle(cx, cy, r - 8, "ink", None, 1.6)
    for j in range(12):
        k = 35 * j % 96
        x, y = _dial(f, cx, cy, r - 2, 96, k)
        f.dot(x, y, "active" if j in (0, 11) else "path", 4.5)
        x, y = _dial(f, cx, cy, r + (18 if j != 11 else 18), 96, k + (1.4 if j == 11 else -0.9 if j == 0 else 0))
        f.text(x, y, str(j), "active" if j in (0, 11) else "ink", 14, bold=j in (0, 11))
    _hop(f, _dial(f, cx, cy, r - 16, 96, 0), _dial(f, cx, cy, r - 16, 96, 35), "path", 4, 2)
    f.text(cx - 14, cy + 20, "one pulse:", "path", 14)
    f.text(cx - 14, cy + 38, "35 further", "path", 14)
    return f


@figure("iv-frieze")
def _():
    f = Fig(290, 290, "The 42 digits of one divided by 49 written round a ring: 020408163265306122448979591836734693877551.")
    digits = "020408163265306122448979591836734693877551"
    cx, cy = 145, 145
    f.circle(cx, cy, 138, "muted", None, 1)
    f.circle(cx, cy, 112, "muted", None, 1)
    for k, c in enumerate(digits):
        pair = k // 2
        x, y = _dial(f, cx, cy, 125, 42, k + 0.5)
        f.text(x, y, c, "path" if pair % 2 else "compare", 15, bold=True)
        if k % 2 == 0:
            f.line(*_dial(f, cx, cy, 112, 42, k), *_dial(f, cx, cy, 138, 42, k), "muted", 0.8)
    f.text(cx, cy - 12, "1 : 49", "ink", 20, bold=True)
    f.text(cx, cy + 14, "02, 04, 08, 16, 32, …", "ink", 14)
    return f


@figure("iv-lights")
def _():
    f = Fig(342, 222, "A ring of 341 small lights. Every eleventh one is lit, 31 lights in all, at equal distances.")
    cx, cy, r = 171, 108, 96
    for k in range(341):
        x, y = _dial(f, cx, cy, r, 341, k)
        f.dot(x, y, "muted", 1.2)
    for k in range(31):
        x, y = _dial(f, cx, cy, r, 31, k)
        f.dot(x, y, "active", 4)
    f.text(cx, cy - 10, "341 lights", "ink", 16, bold=True)
    f.text(cx, cy + 12, "steps of 11", "ink", 14)
    f.text(cx, cy + 34, "31 are lit", "active", 14, bold=True)
    return f


@figure("iv-bolts")
def _():
    f = Fig(290, 176, "Two flanges. The left one has twelve bolts, tightened in steps of five: the path is a star that visits every bolt. The right one has six bolts. The path jumps to the opposite bolt and then to the one next to it.")
    _star(f, 74, 84, 56, 12, 5)
    for k in range(12):
        _place(f, *_dial(f, 74, 84, 56, 12, k), 8, "ink", str(k), size=11)
    six = [0, 3, 1, 4, 2, 5]
    for a, b in zip(six, six[1:]):
        _hop(f, _dial(f, 218, 84, 56, 6, a), _dial(f, 218, 84, 56, 6, b), "compare", 11, 1.6)
    for k in range(6):
        _place(f, *_dial(f, 218, 84, 56, 6, k), 9, "ink", str(k), size=12)
    f.text(74, 164, "12 bolts, steps of 5", "ink", 13)
    f.text(218, 164, "6 bolts: 0 3 1 4 2 5", "ink", 13)
    return f


@figure("iv-parts")
def _():
    f = Fig(290, 210, "The twelve fractions from one twelfth to twelve twelfths, cancelled and sorted by their denominators: one with 12 at the bottom four times, 6 twice, 4 twice, 3 twice, 2 once and 1 once.")
    rows = {}
    for k in range(1, 13):
        g = math.gcd(k, 12)
        rows.setdefault(12 // g, []).append((k // g, k))
    f.text(38, 12, "bottom", "muted", 12)
    f.text(262, 12, "number", "muted", 12)
    for i, d in enumerate((1, 2, 3, 4, 6, 12)):
        y = 36 + 30 * i
        f.text(38, y, str(d), "ink", 15, bold=True)
        f.line(64, y, 236, y, "muted", 0.8)
        for top, k in rows[d]:
            _place(f, 64 + 14 * k, y, 9.5, "path", str(top), size=11)
        f.text(262, y, str(len(rows[d])), "done", 15, bold=True)
    return f


@figure("iv-meet")
def _():
    f = Fig(286, 290, "A table with seven rows and seven columns for the places r and s of two keys on the dial of 7. The diagonal is empty. Ten of the other 42 fields are tinted, those where r and s are at the same place when divided by 3.")
    x0, y0, w = 54, 40, 32
    f.text(x0 + 3.5 * w, 10, "place s of the second key", "ink", 13)
    f.text(16, y0 + 3.5 * w, "place", "ink", 12)
    f.text(16, y0 + 3.5 * w + 15, "r", "ink", 13)
    for k in range(7):
        f.text(x0 + (k + 0.5) * w, 29, str(k), "muted", 13)
        f.text(x0 - 11, y0 + (k + 0.5) * w, str(k), "muted", 13)
    for r in range(7):
        for s in range(7):
            hit = r != s and r % 3 == s % 3
            f.rect(x0 + s * w, y0 + r * w, w, w, "warn" if hit else "muted", "warn" if hit else None, 1.6 if hit else 0.6)
            f.text(x0 + (s + 0.5) * w, y0 + (r + 0.5) * w, "–" if r == s else str(r % 3) if hit else "·", "ink" if hit else "muted", 14, bold=hit)
    return f


# -- 19.4 public-key cryptography by hand -------------------------------------


def _bubble(f, x, y, w, h, words, colour="ink", tip=None):
    """Spoken words in a box, with a line to the speaker."""
    f.rect(x - w / 2, y - h / 2, w, h, colour, None, 1.4, r=8)
    for i, line in enumerate(words):
        f.text(x, y + 17 * (i - (len(words) - 1) / 2), line, colour, 13)
    if tip:
        f.line(*tip, colour, 1.4)


@figure("pk-radio")
def _():
    f = Fig(342, 252, "On the left a lighthouse on a rock, where Aiko says: 75. On the right a boat, where Bram says: 71. Between them, on the coast, five listeners hear both numbers.")
    f.poly([(46, 100), (74, 100), (82, 176), (38, 176)], "ink", None, 1.8, closed=True)
    f.rect(48, 82, 24, 18, "active", "active", 1.8)
    f.poly([(44, 82), (60, 68), (76, 82)], "ink", None, 1.8, closed=True)
    f.poly([(14, 196), (30, 176), (92, 176), (112, 196)], "muted", "muted", 1.5, closed=True)
    f.text(60, 212, "Aiko", "ink", 14, bold=True)
    f.poly([(236, 178), (322, 178), (308, 196), (250, 196)], "path", "path", 1.8, closed=True)
    f.line(280, 178, 280, 140, "path", 1.8)
    f.poly([(280, 140), (306, 170), (280, 170)], "path", None, 1.6, closed=True)
    f.text(280, 212, "Bram", "ink", 14, bold=True)
    f.line(6, 196, 336, 196, "path", 1.4)
    _bubble(f, 84, 34, 118, 26, ["“I say 75.”"], "ink", (66, 47, 62, 64))
    _bubble(f, 262, 104, 118, 26, ["“I say 71.”"], "ink", (280, 117, 281, 134))
    for i in range(5):
        x = 126 + 24 * i
        f.circle(x, 158, 6, "muted", None, 1.6)
        f.line(x, 164, x, 180, "muted", 1.6)
    f.text(174, 238, "The whole coast hears both numbers.", "ink", 14)
    return f


@figure("pk-powers")
def _():
    f = Fig(342, 292, "The powers of 2 on the dial of 101: across the exponent from 0 to 99, upwards the place. After a short rise the points are scattered over the whole field. The point with exponent 17 at place 75 is marked.")
    p = lambda x, y: (44 + 2.84 * x, 242 - 226 * y / 101)  # noqa: E731
    f.rect(44, 16, 284, 226, "muted", None, 1.2)
    y75 = p(17, 75)
    f.line(44, y75[1], 328, y75[1], "active", 1.4, True)
    z = 1
    for k in range(100):
        x, y = p(k, z)
        if k == 17:
            f.dot(x, y, "active", 5.5)
        else:
            f.dot(x, y, "path", 2.6)
        z = 2 * z % 101
    for t in (0, 50, 100):
        f.text(p(t, 0)[0], 256, str(t), "muted", 13)
        f.text(38, p(0, t)[1], str(t), "muted", 13, "end")
    f.text(38, y75[1], "75", "active", 14, "end", True)
    f.text(186, 278, "exponent", "ink", 14)
    return f


@figure("pk-roads")
def _():
    f = Fig(342, 236, "Four places: 2 at the left, 75 at the top, 71 at the bottom, 25 at the right. From 2 to 75 with the power 17, from 75 to 25 with the power 44. From 2 to 71 with the power 44, from 71 to 25 with the power 17. The places 75 and 71 are public, the two powers are secret.")
    pts = {"2": (40, 112), "75": (171, 44), "71": (171, 180), "25": (302, 112)}
    for p, q, colour, word, spot in (("2", "75", "active", "power 17", (84, 62)), ("75", "25", "compare", "power 44", (262, 62)),
                                     ("2", "71", "compare", "power 44", (84, 164)), ("71", "25", "active", "power 17", (262, 164))):
        (x0, y0), (x1, y1) = pts[p], pts[q]
        n = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / n, (y1 - y0) / n
        f.line(x0 + 24 * ux, y0 + 24 * uy, x1 - 25 * ux, y1 - 25 * uy, colour, 2.2, arrow=True)
        f.text(*spot, word, colour, 13, bold=True)
    for word, (x, y) in pts.items():
        colour = "done" if word == "25" else "ink"
        f.circle(x, y, 20, colour, "done" if word == "25" else None, 2)
        f.text(x, y, word, "ink", 16, bold=True)
    f.text(171, 14, "said aloud", "muted", 13)
    f.text(171, 212, "said aloud", "muted", 13)
    f.text(40, 144, "public", "muted", 13)
    f.text(302, 144, "secret", "done", 13, bold=True)
    return f


@figure("pk-box")
def _():
    f = Fig(342, 206, "Three boxes in a row. The message 8 goes through the public lock, power 3 on the dial of 55, and becomes 17. Then it goes through the secret key, power 27 on the dial of 55, and is 8 again.")
    for x, word, colour in ((36, "8", "done"), (171, "17", "ink"), (306, "8", "done")):
        f.rect(x - 24, 62, 48, 40, colour, colour if colour == "done" else None, 2, r=6)
        f.text(x, 82, word, "ink", 18, bold=True)
    f.line(63, 82, 142, 82, "path", 2.4, arrow=True)
    f.line(198, 82, 277, 82, "compare", 2.4, arrow=True)
    f.text(103, 62, "power 3", "path", 14, bold=True)
    f.text(238, 62, "power 27", "compare", 14, bold=True)
    f.text(36, 122, "message", "ink", 13)
    f.text(171, 122, "on the air", "ink", 13)
    f.text(306, 122, "message", "ink", 13)
    f.line(103, 100, 103, 152, "path", 1.2, True)
    f.line(238, 100, 238, 152, "compare", 1.2, True)
    f.text(103, 166, "public: anyone", "path", 13)
    f.text(103, 184, "can close it", "path", 13)
    f.text(238, 166, "secret: only", "compare", 13)
    f.text(238, 184, "Aiko can open it", "compare", 13)
    f.text(171, 22, "everything on the dial of 55", "muted", 13)
    return f


@figure("pk-cards")
def _():
    f = Fig(292, 236, "The way of Sol's card in four pictures. Ezra's lock hangs on it: 21. Sol adds a second lock: 12. Ezra takes the first lock off: 53. Then Sol takes the second one off and sees the 4.")
    xs = (34, 109, 184, 259)
    steps = ("21", "12", "53", "4")
    for i, (x, word) in enumerate(zip(xs, steps)):
        f.rect(x - 22, 48, 44, 60, "path" if i < 3 else "done", "path" if i < 3 else "done", 1.8, r=5)
        f.text(x, 78, word, "ink", 20, bold=True)
        hang = {0: ["active"], 1: ["active", "compare"], 2: ["compare"], 3: []}[i]
        for j, colour in enumerate(hang):
            cx = x + 22 * (j - (len(hang) - 1) / 2)
            f.arc(cx, 122, 6, 0, 180, colour, 2.2)
            f.rect(cx - 8, 122, 16, 13, colour, f"solid-{colour}", 1.4, r=2)
        first, second = {0: ("Ezra’s", "lock"), 1: ("both", "locks"), 2: ("Sol’s", "lock"), 3: ("no lock:", "a four")}[i]
        f.text(x, 154, first, "ink", 13)
        f.text(x, 171, second, "ink", 13)
        if i < 3:
            f.line(x + 25, 78, x + 50, 78, "muted", 1.8, arrow=True)
    for a, b, word in ((0, 1, "Sol: 11"), (1, 2, "Ezra: 35"), (2, 3, "Sol: 37")):
        f.text((xs[a] + xs[b]) / 2, 30, word, "ink", 13)
    f.text(146, 204, "Above the arrows: who does it,", "muted", 13)
    f.text(146, 222, "and to which power", "muted", 13)
    return f


@figure("pk-ballots")
def _():
    f = Fig(342, 214, "The notice board with twelve locked votes: 2187, 128, 128, 780, 2187, 1, 128, 2187, 128, 780, 2187, 128. Below it the four possible votes and their locked numbers: 1 gives 1, 2 gives 128, 3 gives 2187, 4 gives 780.")
    votes = [2187, 128, 128, 780, 2187, 1, 128, 2187, 128, 780, 2187, 128]
    f.text(171, 14, "on the notice board", "ink", 14, bold=True)
    for i, v in enumerate(votes):
        x, y = 44 + 85 * (i % 4), 44 + 30 * (i // 4)
        f.rect(x - 36, y - 12, 72, 24, "ink", None, 1.3, r=3)
        f.text(x, y, f"{v:,}", "ink", 14)
    f.text(171, 140, "what anyone can calculate", "active", 14, bold=True)
    for v, c in ((1, 1), (2, 128), (3, 2187), (4, 780)):
        x = 44 + 85 * (v - 1)
        f.text(x, 164, str(v), "active", 16, bold=True)
        f.line(x, 173, x, 185, "active", 1.6, arrow=True)
        f.text(x, 198, f"{c:,}", "active", 14)
    return f


@figure("pk-middle")
def _():
    f = Fig(292, 226, "Fenn's telephone at the left, the headphones at the right, a stranger in the middle. The telephone sends 66 and receives 45, the headphones send 20 and receive 45. Left the shared number is 47, right it is 62.")
    for x, colour in ((40, "path"), (146, "warn"), (252, "path")):
        f.circle(x, 76, 24, colour, colour, 2)
    f.text(40, 76, "15", "ink", 16, bold=True)
    f.text(146, 76, "7", "ink", 16, bold=True)
    f.text(252, 76, "29", "ink", 16, bold=True)
    f.text(40, 36, "telephone", "ink", 13)
    f.text(146, 36, "stranger", "warn", 13, bold=True)
    f.text(248, 36, "headphones", "ink", 13)
    for x0, x1, y, word, dy in ((66, 120, 66, "66", -11), (120, 66, 88, "45", 12), (226, 172, 66, "20", -11), (172, 226, 88, "45", 12)):
        f.line(x0, y, x1, y, "ink", 1.6, arrow=True)
        f.text((x0 + x1) / 2, y + dy, word, "ink", 14, bold=True)
    f.rect(14, 130, 118, 40, "compare", "compare", 1.8, r=5)
    f.rect(160, 130, 118, 40, "active", "active", 1.8, r=5)
    f.text(73, 150, "shared: 47", "ink", 15, bold=True)
    f.text(219, 150, "shared: 62", "ink", 15, bold=True)
    f.text(146, 192, "Two secrets, and the stranger", "ink", 13)
    f.text(146, 210, "has both of them.", "ink", 13)
    return f


@figure("pk-near")
def _():
    f = Fig(292, 126, "A line of numbers. The root of n lies at 1,038.4. The middle of the two factors, 1,040, lies just to the right of it. The factors 983 and 1,097 lie 57 to the left and to the right of the middle.")
    p = lambda v: 22 + 248 * (v - 975) / 130  # noqa: E731
    y = 70
    f.line(12, y, 280, y, "ink", 1.6)
    for v, word, colour in ((983, "983", "path"), (1097, "1,097", "path"), (1040, "1,040", "active")):
        x = p(v)
        f.line(x, y - 6, x, y + 6, colour, 2)
        f.dot(x, y, colour, 4.5)
        f.text(x, y + 20, word, colour, 14, bold=True)
    m, a, b = p(1040), p(983), p(1097)
    f.line(m - 5, y - 24, a + 3, y - 24, "path", 1.6, arrow=True)
    f.line(m + 5, y - 24, b - 3, y - 24, "path", 1.6, arrow=True)
    f.text((m + a) / 2, y - 38, "57", "ink", 14)
    f.text((m + b) / 2, y - 38, "57", "ink", 14)
    f.text(m, y + 42, "just above √n = 1,038.4", "muted", 13)
    return f


@figure("pk-grid")
def _():
    f = Fig(292, 308, "A table with ten rows and ten columns for the exponents 0 to 99. The top row holds the ten numbers that were written down. The number 75 lies in the row for 10 and moves up by one row in one step, to 27, in the column of 7.")
    x0, y0, s = 40, 44, 24
    z = 1
    names = []
    for k in range(100):
        names.append(z)
        z = 2 * z % 101
    f.text(x0 + 5 * s, 14, "ones of the exponent", "ink", 13)
    for j in range(10):
        f.text(x0 + s * (j + 0.5), 33, str(j), "muted", 12)
        f.text(x0 - 6, y0 + s * (j + 0.5), str(10 * j), "muted", 12, "end")
        for i in range(10):
            fill = "done" if i == 0 else None
            f.rect(x0 + s * j, y0 + s * i, s, s, "muted", fill, 0.8)
    for j in range(10):
        f.text(x0 + s * (j + 0.5), y0 + s / 2, str(names[j]), "ink", 12, bold=True)
    x, y = x0 + 7.5 * s, y0 + 1.5 * s
    f.rect(x0 + 7 * s, y0 + s, s, s, "active", "active", 1.8)
    f.text(x, y, "75", "ink", 13, bold=True)
    f.rect(x0 + 7 * s, y0, s, s, "active", None, 1.8)
    x, y = x0 + 4.5 * s, y0 + 4.5 * s
    f.rect(x0 + 4 * s, y0 + 4 * s, s, s, "compare", "compare", 1.8)
    f.text(x, y, "71", "ink", 13, bold=True)
    f.line(x, y - 14, x, y0 + s + 4, "compare", 1.8, arrow=True)
    f.rect(x0 + 4 * s, y0, s, s, "compare", None, 1.8)
    f.text(x0 + 5 * s, 298, "one step up: times 65", "ink", 13)
    return f


@figure("pk-nine")
def _():
    f = Fig(292, 270, "Nine points on a ring stand for the nine prime numbers. Each two are joined by a line, 36 lines in all. One line is marked, and so are the 14 others that share an end with it.")
    cx, cy, r = 146, 124, 100
    ends = [(cx + r * math.cos(math.radians(90 - 40 * k)), cy - r * math.sin(math.radians(90 - 40 * k))) for k in range(9)]
    one = {1, 4}
    for level in range(3):
        for i in range(9):
            for j in range(i + 1, 9):
                kind = len(one & {i, j})
                if kind == level:
                    colour, w = (("muted", 0.9), ("compare", 1.5), ("active", 3.4))[kind]
                    f.line(*ends[i], *ends[j], colour, w)
    for k, (x, y) in enumerate(ends):
        f.circle(x, y, 11, "ink", None, 1.8)
        f.hollow(x, y, "active" if k in one else "ink", 11)
    f.text(cx, 252, "a point: a prime, a line: a key", "ink", 13)
    return f


@figure("pk-tree")
def _():
    f = Fig(342, 214, "A tree. At the bottom the four keys 15, 77, 26 and 35. Above them the products 1,155 and 910. At the top the product of all four, 1,051,050.")
    low = [(48, 176, "15"), (130, 176, "77"), (212, 176, "26"), (294, 176, "35")]
    mid = [(89, 104, "1,155"), (253, 104, "910")]
    top = (171, 32, "1,051,050")
    for i, (x, y, _w) in enumerate(low):
        mx, my, _v = mid[i // 2]
        f.line(x, y - 15, mx + (-12 if i % 2 == 0 else 12), my + 16, "muted", 1.6, arrow=True)
    for i, (x, y, _w) in enumerate(mid):
        f.line(x, y - 15, top[0] + (-24 if i == 0 else 24), top[1] + 16, "muted", 1.6, arrow=True)
    for x, y, word in low + mid + [top]:
        w = 18 + 9 * len(word)
        f.rect(x - w / 2, y - 14, w, 28, "path" if y == 176 else "ink", "path" if y == 176 else None, 1.6, r=5)
        f.text(x, y, word, "ink", 15, bold=True)
    f.text(171, 204, "the four keys", "path", 13)
    return f


# -- 19.5 divide-and-conquer recurrences --------------------------------------


def _heap(f, x, y, w, colour="path", name=None):
    """A heap of slips, drawn as a flat box as wide as the heap is large."""
    f.rect(x - w / 2, y - 9, w, 18, colour, colour, 1.5, r=2)
    if name:
        f.text(x, y, name, "ink", 12, bold=True)


def _rows(f, x, y, widths, colour, step=17, thick=12):
    """The work of the rows of a tree, one bar below the other, centred on x."""
    for j, w in enumerate(widths):
        f.rect(x - w / 2, y + step * j, max(w, 1.2), thick, colour, f"solid-{colour}", 0.6, r=1)


@figure("dq-cut")
def _():
    f = Fig(342, 214, "A box with 4,096 slips is cut into two boxes with 2,048 slips, these into four with 1,024 and these into eight with 512. Three dots below. In each row there are 4,096 slips in all.")
    names = ("4,096", "2,048", "1,024", "512")
    for j in range(4):
        k = 2**j
        y = 22 + 46 * j
        for i in range(k):
            x = 171 + (i - (k - 1) / 2) * 320 / k
            _heap(f, x, y, 300 / k if j else 300, "path", names[j])
            if j < 3:
                for side in (-1, 1):
                    f.line(x + side * 36 / k, y + 11, x + side * 80 / k, y + 35, "muted", 1.3, arrow=True)
    for i in range(3):
        f.dot(171, 178 + 6 * i, "muted", 1.6)
    f.text(171, 206, "and so on, twelve times", "ink", 13)
    return f


@figure("dq-three")
def _():
    f = Fig(342, 224, "The work of the rows of three trees, as bars. Sorting: all bars are equally long. The middle: each bar is half as long as the one above. Comparing: each bar is twice as long as the one above.")
    _rows(f, 60, 48, [92] * 7, "path")
    _rows(f, 171, 48, [92 / 2**j for j in range(7)], "active")
    _rows(f, 282, 48, [92 / 2 ** (6 - j) for j in range(7)], "compare")
    for x, first, second, colour in ((60, "sorting", "all rows alike", "path"), (171, "the middle", "the top counts", "active"), (282, "comparing", "the bottom counts", "compare")):
        f.text(x, 20, first, "ink", 14, bold=True)
        f.text(x, 188, second, colour, 12.5, bold=True)
    f.text(171, 212, "from the top row to the lower ones", "muted", 13)
    return f


@figure("dq-tree")
def _():
    f = Fig(342, 236, "A tree of jobs. One job of size n at the top. Below it a jobs of size n over b, below them a squared jobs of size n over b squared. At the bottom many jobs of size 1.")
    rows = [(26, 1, 92, "n"), (86, 3, 58, "n/b"), (146, 9, 26, "")]
    for j, (y, k, w, name) in enumerate(rows):
        for i in range(k):
            x = 122 + (i - (k - 1) / 2) * 230 / k
            _heap(f, x, y, w * 0.8, "path", name)
            if j < 2:
                for s in (-1, 0, 1):
                    f.line(x + s * w * 0.2, y + 11, x + s * 230 / (3 * k), y + 48, "muted", 1.2, arrow=True)
    for i in range(38):
        f.rect(8 + 6 * i, 204, 4, 10, "path", "path", 1)
    for i in range(3):
        f.dot(122, 170 + 9 * i, "muted", 1.7)
    for y, word in ((26, "1 job"), (86, "a jobs"), (146, "a² jobs"), (209, "a to the k")):
        f.text(254, y, word, "active", 14, "start", True)
    return f


@figure("dq-uneven")
def _():
    f = Fig(342, 176, "A bar of full length stands for n. Below it two pieces, one of 0.2 n and one of 0.7 n, together 0.9 n. Below them four pieces, together 0.81 n, then eight, together 0.73 n, and so on. Each row is a tenth shorter than the one above.")
    row = [1.0]
    for j in range(6):
        x = 14.0
        for part in row:
            w = 270 * part
            f.rect(x, 12 + 25 * j, max(w - 1.5, 0.8), 17, "path", "path", 1)
            x += w
        f.text(x + 6, 21 + 25 * j, ("n", "0.9 n", "0.81 n", "0.73 n", "0.66 n", "0.59 n")[j], "ink", 13, "start")
        row = [q for part in row for q in (part * 0.2, part * 0.7)]
    f.text(150, 168, "each row is a tenth shorter", "muted", 13)
    return f


@figure("dq-tiles")
def _():
    f = Fig(342, 262, "A square of eight by eight photographs. One thick cross divides it into quarters, four thinner crosses divide the quarters, and sixteen thin crosses divide the small squares.")
    x0, y0, s = 71, 10, 200
    f.rect(x0, y0, s, s, "ink", None, 2)
    for level, colour, w in ((2, "muted", 1.4), (1, "path", 2.6), (0, "active", 5)):
        k = 2**level
        size = s / k
        for i in range(k):
            for j in range(k):
                cx, cy = x0 + size * (i + 0.5), y0 + size * (j + 0.5)
                f.line(cx, cy - size / 2 + 1, cx, cy + size / 2 - 1, colour, w)
                f.line(cx - size / 2 + 1, cy, cx + size / 2 - 1, cy, colour, w)
    for x, colour, word, w in ((38, "muted", "first", 2), (148, "path", "then", 3), (244, "active", "last", 5)):
        f.line(x, 236, x + 26, 236, colour, w)
        f.text(x + 34, 236, word, "ink", 14, "start")
    return f


@figure("dq-hands")
def _():
    f = Fig(292, 190, "Time runs to the right. Three rows of the tree are shown. Four people work for one unit of time, then two for two units, then one for four units. The last one works for longer than all before together.")
    x0, u = 16, 37
    f.line(x0, 160, x0 + 7 * u + 8, 160, "ink", 1.5, arrow=True)
    f.text(x0 + 3.5 * u, 178, "time", "ink", 13)
    y = 14
    for k, start, length, colour in ((4, 0, 1, "path"), (2, 1, 2, "active"), (1, 3, 4, "compare")):
        for i in range(k):
            f.rect(x0 + u * start + 1, y + 32 * i, u * length - 2, 26, colour, colour, 1.5, r=3)
    f.text(x0 + 0.5 * u, 27, "4", "ink", 14, bold=True)
    f.text(x0 + 2 * u, 27, "2 people", "ink", 13)
    f.text(x0 + 5 * u, 27, "1 person", "ink", 13)
    for t in (1, 3):
        f.line(x0 + u * t, 8, x0 + u * t, 160, "muted", 1, True)
    return f


@figure("dq-lopsided")
def _():
    f = Fig(342, 206, "Two trees for sixteen slips. On the left each heap is cut into halves: five rows. On the right only one slip is split off each time: the rows get shorter by one, and there are sixteen of them.")
    for j in range(5):
        k = 2**j
        for i in range(k):
            w = 128 / k
            f.rect(14 + w * i, 30 + 13 * j, w - 1.5, 9, "done", "solid-done", 0.5, r=1)
    for j in range(16):
        w = 8 * (16 - j)
        f.rect(196, 30 + 9.4 * j, w - 1.5, 7, "compare", "solid-compare", 0.5, r=1)
    f.text(78, 14, "cut in the middle", "ink", 13, bold=True)
    f.text(260, 14, "cut at the edge", "ink", 13, bold=True)
    f.text(78, 112, "few rows", "done", 13)
    f.text(260, 196, "as many rows as slips", "compare", 13)
    return f


@figure("dq-knockout")
def _():
    f = Fig(292, 196, "A knockout tournament with eight players. The winner has beaten three players, one in each round. They are marked: only one of them can be the second best.")
    x = [18 + 36.5 * i for i in range(8)]
    rows = [x]
    while len(rows[-1]) > 1:
        r = rows[-1]
        rows.append([(r[i] + r[i + 1]) / 2 for i in range(0, len(r), 2)])
    ys = (162, 118, 74, 30)
    path = [2, 1, 0, 0]
    for j in range(3):
        for i, xx in enumerate(rows[j]):
            up = rows[j + 1][i // 2]
            hot = i // 2 == path[j + 1]
            f.line(xx, ys[j] - 9, up, ys[j + 1] + 10, "active" if hot and i == path[j] else "muted", 2.4 if hot and i == path[j] else 1.3)
    for j in range(4):
        for i, xx in enumerate(rows[j]):
            if i == path[j]:
                f.circle(xx, ys[j], 10, "active", "active", 2)
            elif j < 3 and i // 2 == path[j + 1]:
                f.circle(xx, ys[j], 10, "compare", "compare", 2)
            else:
                f.circle(xx, ys[j], 9, "muted", None, 1.3)
    f.text(146, 188, "three candidates for the second place", "compare", 13)
    return f


@figure("dq-lung")
def _():
    f = Fig(292, 214, "Bars for the sixteen generations of tubes. On the left the volume: all bars are equally long. On the right the inner surface: the bars grow by a quarter from row to row.")
    for j in range(16):
        y = 34 + 9.6 * j
        f.rect(16, y, 96, 7, "path", "solid-path", 0.4, r=1)
        f.rect(148, y, 128 * 2 ** ((j - 15) / 3), 7, "compare", "solid-compare", 0.4, r=1)
    f.text(64, 16, "volume", "ink", 14, bold=True)
    f.text(212, 16, "inner surface", "ink", 14, bold=True)
    f.text(146, 204, "sixteen generations, from wide to narrow", "muted", 13)
    return f


@figure("dq-small")
def _():
    f = Fig(292, 226, "Two curves over the size of the heap from 0 to 40. Sorting by insertion starts lower and bends upwards. Cutting once first starts higher. They cross at 24.")
    X = lambda n: 40 + 6 * n  # noqa: E731
    Y = lambda t: 184 - 0.4 * t  # noqa: E731
    f.line(40, 184, 286, 184, "ink", 1.5, arrow=True)
    f.line(40, 184, 40, 12, "ink", 1.5, arrow=True)
    f.poly([(X(n / 2), Y((n / 2) ** 2 / 4)) for n in range(0, 81)], "compare", None, 2.4)
    f.poly([(X(n / 2), Y((n / 2) ** 2 / 8 + 3 * n / 2)) for n in range(0, 81)], "path", None, 2.4)
    f.line(X(24), 184, X(24), Y(144), "muted", 1.3, True)
    f.dot(X(24), Y(144), "active", 5)
    for n in (0, 10, 20, 24, 30, 40):
        if n != 20:
            f.text(X(n), 198, str(n), "active" if n == 24 else "muted", 13, bold=n == 24)
    f.text(163, 216, "slips in the heap", "ink", 13)
    f.text(X(19), Y(150), "cut once first", "path", 13, "end")
    f.text(X(26), Y(70), "insert at once", "compare", 13, "start")
    f.text(48, 16, "seconds", "muted", 13, "start")
    return f


@figure("dq-pick")
def _():
    f = Fig(342, 262, "Twenty-five numbers in five columns of five. Each column is sorted with the smallest at the bottom, and the columns are ordered by their middle: 30, 37, 58, 59, 77. A box at the lower left holds nine numbers that are at most 58, a box at the upper right nine that are at least 58.")
    cols = [(13, 16, 30, 41, 69), (11, 23, 37, 79, 86), (24, 57, 58, 70, 92), (33, 45, 59, 62, 90), (42, 55, 77, 89, 93)]
    x0, y0, w, h = 61, 14, 44, 40
    f.rect(x0 + 2, y0 + 2 * h + 2, 3 * w - 4, 3 * h - 4, "path", "path", 1.8, r=6)
    f.rect(x0 + 2 * w + 2, y0 + 2, 3 * w - 4, 3 * h - 4, "active", "active", 1.8, r=6)
    for i, c in enumerate(cols):
        for j, v in enumerate(c):
            x, y = x0 + w * (i + 0.5), y0 + h * (4 - j + 0.5)
            if i == 2 and j == 2:
                f.hollow(x, y, "ink", 14)
            f.text(x, y, str(v), "ink", 15, bold=j == 2)
    f.text(x0 + 1.5 * w, 228, "surely at most 58", "path", 13, bold=True)
    f.text(x0 + 3.5 * w, 246, "surely at least 58", "active", 13, bold=True)
    return f


@figure("dq-columns")
def _():
    f = Fig(292, 222, "The bound k over the length c of the columns, for odd c from 5 to 31. It falls from 24 at c = 5 to 18.5 at c = 11 and rises slowly again, to 19.3 at c = 21.")
    h = [0, 0]
    for j in range(2, 32):
        h.append(h[-1] + math.ceil(math.log2(3 * j / 4)))
    X = lambda c: 40 + 8 * (c - 3)  # noqa: E731
    Y = lambda k: 180 - 24 * (k - 18)  # noqa: E731
    f.line(40, 180, 284, 180, "ink", 1.5)
    f.line(40, 180, 40, 14, "ink", 1.5)
    pts = [(c, (h[c] / c + 1) / ((c + 1) / (4 * c) - 1 / c)) for c in range(5, 32, 2)]
    f.poly([(X(c), Y(k)) for c, k in pts], "muted", None, 1.3)
    for c, k in pts:
        f.dot(X(c), Y(k), {11: "done", 21: "compare"}.get(c, "path"), 6 if c in (11, 21) else 4)
    for k in (18, 20, 22, 24):
        f.text(33, Y(k), str(k), "muted", 13, "end")
    for c in (5, 11, 21, 31):
        f.text(X(c), 194, str(c), "ink", 13)
    f.text(162, 214, "length c of the columns", "ink", 13)
    f.text(X(11), Y(18.5) - 40, "18.5", "done", 14, bold=True)
    f.text(X(20), Y(19.333) + 19, "19.3, the paper", "compare", 13, "start", True)
    return f


# -- 19.6 analysing an algorithm ----------------------------------------------
def _coat(f, x, y, colour="path", h=16, w=8):
    """A coat on a hook: a narrow body with a small hook above it."""
    f.line(x, y - 5, x, y, "muted", 1.2)
    f.rect(x - w / 2, y, w, h, colour, colour, 1.4, r=2.5)


def _grid(f, x0, y0, step, n, runs, colour, name, count):
    """A field of n times n places; a dot for every step that is carried out."""
    f.rect(x0, y0, step * n, step * n, "muted", None, 1.2, r=3)
    for i in range(1, n + 1):
        for j in runs(i):
            f.dot(x0 + step * (j - 0.5), y0 + step * (i - 0.5), colour, 2.9)
    f.text(x0 + step * n / 2, y0 - 13, name, "ink", 13, bold=True)
    f.text(x0 + step * n / 2, y0 + step * n + 14, count, colour, 13, bold=True)


@figure("al-rail")
def _():
    f = Fig(342, 170, "A long rail with coats begins at a counter. Three arrows show the way to a near coat, to one in the middle and to the last one, there and back.")
    f.line(44, 26, 330, 26, "ink", 2)
    f.rect(8, 40, 26, 34, "ink", None, 1.6, r=3)
    f.text(21, 88, "counter", "ink", 12)
    for k in range(23):
        _coat(f, 56 + 12 * k, 31, "active" if k in (3, 11, 22) else "path")
    for k, y in ((3, 70), (11, 100), (22, 130)):
        x = 56 + 12 * k
        f.line(44, y, x, y, "active", 2, arrow=True)
        f.line(x, y + 8, 44, y + 8, "muted", 1.6, arrow=True)
        f.line(x, 50, x, y - 3, "active", 1, dash=True)
    f.text(187, 158, "one walk there and back for each coat", "muted", 13)
    return f


@figure("al-stair")
def _():
    f = Fig(342, 240, "Bars that grow evenly from left to right. A square around all of them is too large. A rectangle under the right half of the bars, half as high as the square, is too small.")
    n, x0, y0, s = 16, 40, 200, 11
    for k in range(1, n + 1):
        f.rect(x0 + s * (k - 1), y0 - s * k, s - 1.5, s * k, "path", "path", 1, r=1)
    f.rect(x0 - 2, y0 - s * n - 2, s * n + 3, s * n + 4, "warn", None, 1.8, dash=True, r=2)
    f.rect(x0 + s * n / 2, y0 - s * n / 2, s * n / 2, s * n / 2, "done", None, 2.4, r=1)
    f.text(228, 46, "too large:", "warn", 13, "start", True)
    f.text(228, 64, "all as long", "warn", 13, "start")
    f.text(228, 81, "as the last", "warn", 13, "start")
    f.text(228, 140, "too small:", "done", 13, "start", True)
    f.text(228, 158, "only the far half", "done", 13, "start")
    f.text(x0 + s * n / 2, 222, "first coat to last coat", "ink", 13)
    return f


@figure("al-looks")
def _():
    f = Fig(342, 150, "Three bars for the number of looks. Best case: a sliver. Average: about half of the worst case. Worst case: the longest bar.")
    for y, name, v, shown, colour in ((26, "best", 400, "400", "done"), (66, "average", 40300, "40,300", "path"), (106, "worst", 80200, "80,200", "compare")):
        w = 176 * v / 80200
        f.text(66, y + 11, name, "ink", 13, "end")
        f.rect(76, y, max(w, 2), 22, colour, colour, 1.4, r=2)
        f.text(82 + max(w, 2), y + 11, shown, colour, 13, "start", True)
    f.text(171, 142, "coats looked at in one evening", "muted", 13)
    return f


@figure("al-grid")
def _():
    f = Fig(342, 374, "Four fields with twelve rows and twelve columns. A dot stands for each step. In the first the field is full. In the second only the lower triangle is filled. In the third the dots get rarer from row to row. In the fourth each row has dots at 1, 2, 4 and 8 as far as the row allows.")
    n, s = 12, 11
    _grid(f, 22, 26, s, n, lambda i: range(1, n + 1), "path", "every j", "144 steps")
    _grid(f, 188, 26, s, n, lambda i: range(1, i + 1), "active", "j up to i", "78 steps")
    _grid(f, 22, 220, s, n, lambda i: range(i, n + 1, i), "compare", "j in strides of i", "35 steps")
    _grid(f, 188, 220, s, n, lambda i: [j for j in (1, 2, 4, 8) if j <= i], "done", "j doubles up to i", "37 steps")
    return f


@figure("al-comb")
def _():
    f = Fig(342, 214, "The same coats on four short rails, one behind the other, one metre apart. From the counter one walks straight ahead to the right rail and then along it.")
    f.rect(12, 166, 58, 24, "ink", None, 1.6, r=3)
    f.text(41, 178, "counter", "ink", 12)
    f.line(41, 160, 41, 18, "muted", 1.4, dash=True)
    for i in range(4):
        y = 140 - 38 * i
        f.line(56, y - 8, 330, y - 8, "ink", 1.8)
        for k in range(22):
            _coat(f, 66 + 12 * k, y - 3, "active" if (i, k) == (2, 13) else "path", 13)
    f.line(41, 160, 41, 80, "active", 2.4)
    f.line(41, 80, 66 + 12 * 13, 80, "active", 2.4, arrow=True)
    f.text(200, 172, "first to the rail, then along it", "active", 13, bold=True)
    f.text(200, 192, "one metre from rail to rail", "muted", 13)
    return f


@figure("al-gate")
def _():
    f = Fig(342, 214, "A wall drawn as a line with the starting point in the middle. Two walks below each other. The first turns back at 10, 20, 30, 40 and so on and becomes a dense zigzag. The second turns back at 10, 20, 40 and 80 and gets further with fewer turns.")
    X = lambda v: 171 + 1.55 * v  # noqa: E731
    f.line(8, 26, 334, 26, "ink", 3)
    f.dot(171, 26, "active", 5)
    f.text(171, 12, "start", "active", 13, bold=True)
    for y0, turns, colour in ((40, [10, -20, 30, -40, 50, -60, 70, -80], "compare"), (128, [10, -20, 40, -80], "done")):
        at, y = 0, y0
        for t in turns:
            f.line(X(at), y, X(t), y + 8, colour, 1.9)
            at, y = t, y + 8
        f.dot(X(at), y, colour, 3.6)
    f.text(330, 110, "10 further each time", "compare", 13, "end", True)
    f.text(330, 178, "twice as far each time", "done", 13, "end", True)
    f.text(171, 204, "(the way runs downwards on the page)", "muted", 13)
    return f


@figure("al-swap")
def _():
    f = Fig(292, 178, "Five children in the order 5, 2, 4, 1, 3 above and in the order 1 to 5 below. A line joins each child above with the same child below. The lines cross seven times.")
    row = [5, 2, 4, 1, 3]
    up, down = (30, 92, 158, 196, 262), (34, 84, 128, 206, 258)
    lines = [(up[k], down[v - 1]) for k, v in enumerate(row)]
    for a, b in lines:
        f.line(a, 38, b, 126, "path", 2)
    for i, (a, b) in enumerate(lines):
        for c, d in lines[i + 1:]:
            if b > d:
                t = (c - a) / ((c - a) + (b - d))
                f.dot(a + t * (b - a), 38 + 88 * t, "compare", 4)
    for k, v in enumerate(row):
        f.text(up[k], 24, str(v), "ink", 16, bold=True)
        f.text(down[k], 142, str(k + 1), "ink", 16, bold=True)
    f.text(146, 167, "seven crossings, seven swaps", "compare", 13)
    return f


@figure("al-fingers")
def _():
    f = Fig(342, 250, "A field of fourteen by fourteen places. A staircase path runs from the upper left to the lower right corner. It touches only few of the places.")
    n, s, x0, y0 = 14, 14, 74, 26
    f.rect(x0, y0, n * s, n * s, "muted", None, 1.4, r=3)
    path = "RRDRDDRRRDRDDDRDRRDDRRDRDD"
    i = j = 0
    for r in range(n):
        for c in range(n):
            f.dot(x0 + s * (c + 0.5), y0 + s * (r + 0.5), "muted", 1.6)
    pts = [(x0 + s / 2, y0 + s / 2)]
    for ch in path:
        i, j = (i + 1, j) if ch == "D" else (i, j + 1)
        pts.append((x0 + s * (j + 0.5), y0 + s * (i + 0.5)))
    f.poly(pts, "active", None, 2.6)
    for p in pts:
        f.dot(p[0], p[1], "active", 3.4)
    f.text(x0 + n * s / 2, 12, "readings", "ink", 13)
    f.text(x0 - 8, y0 + n * s / 2, "calls", "ink", 13, "end")
    f.text(x0 + n * s / 2, 238, "each step goes right or down, never back", "active", 13)
    return f


@figure("al-odometer")
def _():
    f = Fig(292, 116, "An odometer with six wheels. It shows 099999 and one kilometre later 100000. All six wheels have moved.")
    for y, digits, colour in ((10, "099999", "path"), (62, "100000", "active")):
        for k, d in enumerate(digits):
            f.rect(50 + 32 * k, y, 28, 32, colour, colour, 1.8, r=4)
            f.text(64 + 32 * k, y + 16, d, "ink", 17, bold=True)
    f.text(146, 106, "one kilometre, six wheels", "muted", 13)
    return f


@figure("al-phones")
def _():
    f = Fig(292, 236, "A tower with 100 floors. Marks for the drops of the first phone at 14, 27, 39, 50, 60, 69, 77, 84, 90, 95, 99 and 100. The gaps get shorter by one each time.")
    floors = [14, 27, 39, 50, 60, 69, 77, 84, 90, 95, 99, 100]
    Y = lambda v: 222 - 2.08 * v  # noqa: E731
    f.rect(120, Y(100), 44, Y(0) - Y(100), "ink", None, 1.8, r=2)
    last = 0
    for k, v in enumerate(floors):
        f.line(120, Y(v), 164, Y(v), "active", 2.2)
        if k < 7:
            f.text(112, Y(v), str(v), "active", 13, "end", True)
            f.text(174, Y((v + last) / 2), f"{v - last} floors", "muted", 12, "start")
        last = v
    f.text(112, Y(100), "100", "active", 13, "end", True)
    return f


@figure("al-barrels")
def _():
    f = Fig(292, 150, "Eight places in a row with the barrels 3, 5, 1, 8, 2, 7, 4, 6. Arcs join the places whose barrels must change among themselves: 1 and 3, 2 and 5, and the four places 4, 6, 7 and 8.")
    row = [3, 5, 1, 8, 2, 7, 4, 6]
    X = lambda k: 26 + 34.3 * (k - 1)  # noqa: E731
    colour = {1: "path", 3: "path", 2: "done", 5: "done", 4: "compare", 6: "compare", 7: "compare", 8: "compare"}
    for k, v in enumerate(row, 1):
        f.rect(X(k) - 13, 64, 26, 30, colour[k], colour[k], 1.8, r=6)
        f.text(X(k), 79, str(v), "ink", 15, bold=True)
        f.text(X(k), 106, str(k), "muted", 12)
        (x0, x1), up = (X(k), X(v)), v > k
        h = 14 + 7 * abs(v - k)
        y = 62 if up else 116
        pts = [(x0 + (x1 - x0) * t / 20, y + (-1 if up else 1) * h * 4 * (t / 20) * (1 - t / 20) * 0.8) for t in range(21)]
        f.poly(pts, colour[k], None, 1.7)
        f.dot(x1, y, colour[k], 3)
    return f


# -- 19.7 graphs ----------------------------------------------------------------
_VILLAGE = {"A": (34, 44), "B": (166, 30), "C": (308, 52), "D": (28, 148), "E": (168, 132), "F": (312, 158), "G": (92, 252), "H": (238, 256)}
_STREETS = {"AB": 400, "BC": 350, "AD": 300, "BE": 250, "CF": 350, "DE": 350, "EF": 400, "DG": 250, "EH": 300, "FH": 200, "GH": 350}


def _net(f, at, lines, colour="path", width=2.4, r=11, odd=(), size=13, names=True, ink="ink"):
    """Lines between named places, then the places themselves. Odd ones are marked."""
    for s in lines:
        (x0, y0), (x1, y1) = at[s[0]], at[s[1]]
        f.line(x0, y0, x1, y1, colour, width)
    for p, (x, y) in at.items():
        f.hollow(x, y, "warn" if p in odd else "muted", r)
        if names:
            f.text(x, y + 0.5, p, ink, size, bold=True)


def _shift(at, dx, dy, s=1.0):
    return {p: (dx + s * x, dy + s * y) for p, (x, y) in at.items()}


def _twice(f, at, street, colour="warn", gap=4, width=2.4, r=11):
    """A second line beside a street."""
    (x0, y0), (x1, y1) = at[street[0]], at[street[1]]
    d = math.hypot(x1 - x0, y1 - y0)
    u, v = (x1 - x0) / d, (y1 - y0) / d
    f.line(x0 + r * u - gap * v, y0 + r * v + gap * u, x1 - r * u - gap * v, y1 - r * v + gap * u, colour, width)


@figure("gr-village")
def _():
    f = Fig(342, 286, "A map with eight crossings A to H and eleven streets with their lengths. A plough stands at crossing E in the middle.")
    _net(f, _VILLAGE, _STREETS, "path", 3)
    side = {"AB": (0, -13), "BC": (0, -13), "AD": (20, 0), "BE": (20, 0), "CF": (-20, 0), "DE": (0, -12), "EF": (4, -12), "DG": (-20, 8), "EH": (-20, 6), "FH": (20, 8), "GH": (0, 13)}
    for s, metres in _STREETS.items():
        (x0, y0), (x1, y1) = _VILLAGE[s[0]], _VILLAGE[s[1]]
        dx, dy = side[s]
        f.text((x0 + x1) / 2 + dx, (y0 + y1) / 2 + dy, str(metres), "muted", 12)
    x, y = _VILLAGE["E"]
    f.circle(x, y, 15, "active", None, 2)
    f.text(x + 22, y - 17, "shed", "active", 12, "start", True)
    return f


@figure("gr-inout")
def _():
    f = Fig(342, 168, "Crossing B with three streets, drawn twice. On the left the plough comes in by one street and goes out by the second. On the right it comes in by the third street and there is no free street left.")
    for cx, title in ((85, "first visit"), (257, "second visit")):
        f.text(cx, 14, title, "ink", 13, bold=True)
        f.line(cx, 70, cx - 66, 48, "muted", 1.4)
        f.line(cx, 70, cx + 66, 48, "muted", 1.4)
        f.line(cx, 70, cx, 144, "muted", 1.4)
    f.line(22, 42, 72, 58, "path", 3, arrow=True)
    f.line(98, 58, 148, 42, "path", 3, arrow=True)
    f.line(251, 144, 251, 86, "warn", 3, arrow=True)
    f.text(266, 118, "in, but", "warn", 13, "start")
    f.text(266, 134, "not out", "warn", 13, "start")
    f.text(36, 66, "in", "path", 13)
    f.text(134, 66, "out", "path", 13)
    f.text(95, 118, "still free", "muted", 13, "start")
    for cx in (85, 257):
        f.hollow(cx, 70, "ink", 11)
        f.text(cx, 70.5, "B", "ink", 13, bold=True)
    f.text(206, 40, "used", "muted", 12)
    f.text(308, 40, "used", "muted", 12)
    return f


@figure("gr-rings")
def _():
    f = Fig(342, 156, "Two pictures of the same net with even degrees. On the left a first ring of four lines is driven and a second ring of three lines is left. On the right the second ring hangs at one crossing of the first one.")
    at = {"1": (20, 60), "2": (76, 34), "3": (76, 104), "4": (20, 124), "5": (142, 60), "6": (132, 128)}
    first, second = ["12", "23", "34", "41"], ["35", "56", "63"]
    for dx, title in ((0, "stuck at the start"), (180, "ring hooked in")):
        p = _shift(at, dx, 10)
        f.text(76 + dx, 14, title, "ink", 13, bold=True)
        for s in second:
            a, b = p[s[0]], p[s[1]]
            if dx:
                _hop(f, a, b, "done", 9, 2.6)
            else:
                f.line(*a, *b, "muted", 1.8, dash=True)
        for s in first:
            _hop(f, p[s[0]], p[s[1]], "path", 9, 2.6)
        for k, (x, y) in p.items():
            f.hollow(x, y, "active" if k == "1" or (dx and k == "3") else "muted", 7)
    return f


@figure("gr-pairs")
def _():
    f = Fig(342, 134, "Three small copies of the village map. In each the doubled streets are drawn thick: D to E to B and F to H; B to E to F and D to G to H; B to E to H and D to E to F.")
    ways = (("DE", "BE", "FH"), ("BE", "EF", "DG", "GH"), ("BE", "EH", "DE", "EF"))
    for k, (way, metres, colour) in enumerate(zip(ways, ("800", "1,250", "1,300"), ("done", "compare", "compare"))):
        p = _shift(_VILLAGE, 6 + 116 * k, 8, 0.29)
        for s in _STREETS:
            f.line(*p[s[0]], *p[s[1]], "muted", 1.4)
        for s in way:
            f.line(*p[s[0]], *p[s[1]], colour, 4.5)
        for c, (x, y) in p.items():
            if c in "BDFH":
                f.hollow(x, y, "warn", 4.6)
            else:
                f.dot(x, y, "muted", 2.6)
        f.text(54 + 116 * k, 108, metres + " m", colour, 14, bold=True)
    f.text(171, 128, "driven twice", "muted", 12)
    return f


@figure("gr-tree")
def _():
    f = Fig(342, 274, "The village map again. Seven streets are thick and join all eight crossings without a ring. Four streets are thin and dashed: A to B, C to F, E to F and G to H.")
    p = _shift(_VILLAGE, 0, -8)
    tree = ["AD", "DG", "DE", "BE", "BC", "EH", "FH"]
    for s in _STREETS:
        if s in tree:
            f.line(*p[s[0]], *p[s[1]], "done", 5)
        else:
            f.line(*p[s[0]], *p[s[1]], "muted", 1.4, dash=True)
    for c, (x, y) in p.items():
        f.hollow(x, y, "ink", 11)
        f.text(x, y + 0.5, c, "ink", 13, bold=True)
    return f


@figure("gr-twins")
def _():
    f = Fig(342, 176, "Two trees with six points each. On the left a point with three lines has two dead ends and one arm of three lines. On the right a point with three lines has one dead end and two arms of two lines.")
    left = {"a": (62, 60), "b": (22, 26), "c": (22, 94), "d": (102, 60), "e": (142, 60), "f": (142, 104)}
    right = {"a": (250, 60), "b": (208, 60), "c": (286, 28), "d": (326, 28), "e": (286, 96), "f": (326, 96)}
    _net(f, left, ["ab", "ac", "ad", "de", "ef"], "path", 2.4, 9, names=False)
    _net(f, right, ["ab", "ac", "cd", "ae", "ef"], "compare", 2.4, 9, names=False)
    for at, lines in ((left, "ab ac ad de ef"), (right, "ab ac cd ae ef")):
        for p, (x, y) in at.items():
            f.text(x, y + 0.5, str(lines.replace(" ", "").count(p)), "ink", 12, bold=True)
    f.text(82, 140, "neighbours of the 3:", "muted", 12)
    f.text(82, 158, "1, 1, 2", "path", 14, bold=True)
    f.text(266, 140, "neighbours of the 3:", "muted", 12)
    f.text(266, 158, "1, 2, 2", "compare", 14, bold=True)
    return f


@figure("gr-window")
def _():
    f = Fig(342, 214, "A square window with three by three panes. The eight crossings on the sides between the corners are marked, because three lines meet there.")
    x0, y0, s = 82, 18, 59
    for k in range(4):
        f.line(x0, y0 + s * k, x0 + 3 * s, y0 + s * k, "path", 3)
        f.line(x0 + s * k, y0, x0 + s * k, y0 + 3 * s, "path", 3)
    for i in range(4):
        for j in range(4):
            x, y = x0 + s * i, y0 + s * j
            if (i in (0, 3)) != (j in (0, 3)):
                f.hollow(x, y, "warn", 7)
            else:
                f.dot(x, y, "ink", 4)
    return f


_CAMP = {"W": (30, 60), "A": (96, 28), "B": (88, 118), "C": (188, 40), "D": (178, 122), "E": (262, 62), "F": (240, 196), "G": (312, 146), "H": (308, 232)}
_PIPES = {"WA": 30, "WB": 45, "AB": 25, "AC": 60, "BD": 50, "CD": 35, "CE": 40, "DE": 55, "DF": 70, "EG": 65, "FG": 20, "FH": 38, "GH": 48}
_PIPE_SIDE = {"WA": (-6, -12), "WB": (-14, 10), "AB": (15, 2), "AC": (0, -12), "BD": (0, 13), "CD": (-15, 0), "CE": (4, -12), "DE": (6, 12), "DF": (-15, 6), "EG": (17, -4), "FG": (-12, -9), "FH": (-8, 13), "GH": (15, 2)}


@figure("gr-camp")
def _():
    f = Fig(342, 256, "A well W and eight taps A to H, joined by thirteen pipes with their lengths in metres.")
    _net(f, _CAMP, _PIPES, "path", 2.6)
    for s, metres in _PIPES.items():
        (x0, y0), (x1, y1) = _CAMP[s[0]], _CAMP[s[1]]
        dx, dy = _PIPE_SIDE[s]
        f.text((x0 + x1) / 2 + dx, (y0 + y1) / 2 + dy, str(metres), "muted", 12)
    f.circle(30, 60, 15, "active", None, 2)
    f.text(30, 86, "well", "active", 12, bold=True)
    return f


@figure("gr-camp-tree")
def _():
    f = Fig(290, 218, "The same net. Eight pipes are thick: F to G, A to B, W to A, C to D, F to H, C to E, B to D and E to G. The other five are thin.")
    p = _shift(_CAMP, 0, -6, 0.86)
    for s in _PIPES:
        if s in "FG AB WA CD FH CE BD EG".split():
            f.line(*p[s[0]], *p[s[1]], "done", 4.6)
        else:
            f.line(*p[s[0]], *p[s[1]], "muted", 1.3, dash=True)
    for c, (x, y) in p.items():
        f.hollow(x, y, "ink", 10)
        f.text(x, y + 0.5, c, "ink", 12, bold=True)
    return f


@figure("gr-fire")
def _():
    f = Fig(342, 176, "Twelve stations. Five on the left are joined among themselves by seven lines, seven on the right by ten lines. A single thick line leads from the left group to the right one.")
    left = {k: _dial(f, 72, 88, 52, 5, k + 1.25) for k in range(5)}
    right = {k: _dial(f, 254, 88, 64, 7, k - 1.75) for k in range(7)}
    # five: ring and two chords, the point 0 on the right side keeps one free
    for a, b in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (1, 3), (2, 4)):
        f.line(*left[a], *left[b], "path", 1.8)
    # seven: ring and three chords, the point 0 on the left side keeps one free
    for a, b in [(k, (k + 1) % 7) for k in range(7)] + [(1, 4), (2, 6), (3, 5)]:
        f.line(*right[a], *right[b], "path", 1.8)
    f.line(*left[0], *right[0], "warn", 4.5)
    for x, y in [*left.values(), *right.values()]:
        f.hollow(x, y, "ink", 6)
    f.text(157, 66, "only one", "warn", 12)
    f.text(72, 168, "five", "muted", 13)
    f.text(254, 168, "seven", "muted", 13)
    return f


@figure("gr-fire-ring")
def _():
    f = Fig(342, 206, "Twelve stations on a ring. Each is joined to its two neighbours and to the station opposite.")
    at = [_dial(f, 171, 102, 84, 12, k) for k in range(12)]
    for k in range(6):
        f.line(*at[k], *at[k + 6], "done", 1.8)
    for k in range(12):
        f.line(*at[k], *at[(k + 1) % 12], "path", 2.4)
    for x, y in at:
        f.hollow(x, y, "ink", 6.5)
    return f


@figure("gr-bridges")
def _():
    f = Fig(342, 190, "Four pieces of land: the northern bank above, the southern bank below, the island Kneiphof on the left and a second island on the right. Two bridges lead from the Kneiphof to each bank, one to the second island, and one from there to each bank.")
    f.rect(6, 8, 330, 34, "muted", "muted", 1.2, r=6)
    f.rect(6, 148, 330, 34, "muted", "muted", 1.2, r=6)
    f.rect(48, 74, 112, 42, "muted", "muted", 1.2, r=16)
    f.rect(218, 74, 112, 42, "muted", "muted", 1.2, r=16)
    for x in (78, 128, 274):
        f.line(x, 38, x, 78, "path", 6)
        f.line(x, 112, x, 152, "path", 6)
    f.line(156, 95, 222, 95, "path", 6)
    f.text(200, 25, "northern bank", "ink", 13)
    f.text(200, 166, "southern bank", "ink", 13)
    f.text(104, 95, "Kneiphof", "ink", 13)
    f.text(274, 95, "2nd island", "ink", 13)
    return f


@figure("gr-lock")
def _():
    f = Fig(290, 206, "Four points 00, 01, 10 and 11 with eight arrows. 00 and 11 each have an arrow to themselves.")
    at = {"00": (62, 100), "01": (145, 40), "10": (145, 160), "11": (228, 100)}

    def arrow(a, b, shift=0.0):
        (x0, y0), (x1, y1) = at[a], at[b]
        d = math.hypot(x1 - x0, y1 - y0)
        u, v = (x1 - x0) / d, (y1 - y0) / d
        f.line(x0 + 18 * u - shift * v, y0 + 18 * v + shift * u, x1 - 18 * u - shift * v, y1 - 18 * v + shift * u, "path", 2, arrow=True)

    for a, b, shift in (("00", "01", 0), ("01", "11", 0), ("11", "10", 0), ("10", "00", 0), ("01", "10", 7), ("10", "01", 7)):
        arrow(a, b, shift)
    for x, turn in ((62, -1), (228, 1)):
        f.arc(x + turn * 24, 100, 15, 30 if turn < 0 else -150, 330 if turn < 0 else 150, "path", 2)
    for p, (x, y) in at.items():
        f.hollow(x, y, "ink", 16)
        f.text(x, y + 0.5, p, "ink", 13, bold=True)
    for x, y, word in ((92, 60, "001"), (198, 60, "011"), (198, 142, "110"), (92, 142, "100"), (120, 100, "010"), (171, 100, "101"), (20, 72, "000"), (270, 72, "111")):
        f.text(x, y, word, "active", 12)
    return f


@figure("gr-ten")
def _():
    f = Fig(290, 214, "Ten points. Five form an outer ring, five an inner star, and each outer point is joined to one inner point.")
    out = [_dial(f, 145, 110, 94, 5, k) for k in range(5)]
    into = [_dial(f, 145, 110, 48, 5, k) for k in range(5)]
    for k in range(5):
        f.line(*out[k], *out[(k + 1) % 5], "path", 2.2)
        f.line(*out[k], *into[k], "muted", 2)
        f.line(*into[k], *into[(k + 2) % 5], "done", 2.2)
    for x, y in out + into:
        f.hollow(x, y, "ink", 7)
    return f


@figure("gr-six")
def _():
    f = Fig(342, 150, "On the left six points form one ring. On the right six points form two separate triangles.")
    ring = [_dial(f, 86, 72, 54, 6, k) for k in range(6)]
    for k in range(6):
        f.line(*ring[k], *ring[(k + 1) % 6], "path", 2.4)
    dots = ring[:]
    for cx in (208, 302):
        three = [_dial(f, cx, 80, 34, 3, k) for k in range(3)]
        for k in range(3):
            f.line(*three[k], *three[(k + 1) % 3], "compare", 2.4)
        dots += three
    for x, y in dots:
        f.hollow(x, y, "ink", 7)
    f.text(86, 142, "one ring of six", "muted", 13)
    f.text(255, 142, "two rings of three", "muted", 13)
    return f


@figure("gr-molecules")
def _():
    f = Fig(342, 140, "On the left two rings of six points share one side. On the right two rings of five points are joined by one line.")
    s = 32
    dots = []
    for cx in (52, 52 + s * math.sqrt(3)):
        ring = [_dial(f, cx, 58, s, 6, k) for k in range(6)]
        for k in range(6):
            f.line(*ring[k], *ring[(k + 1) % 6], "path", 2.2)
        dots += ring
    for cx, turn in ((222, 1.25), (304, 3.75)):
        ring = [_dial(f, cx, 58, 27, 5, k + turn) for k in range(5)]
        for k in range(5):
            f.line(*ring[k], *ring[(k + 1) % 5], "compare", 2.2)
        dots += ring
    f.line(249, 58, 277, 58, "compare", 2.2)
    for x, y in dots:
        f.hollow(x, y, "ink", 5)
    f.text(80, 122, "two rings of six", "muted", 13)
    f.text(263, 122, "two rings of five", "muted", 13)
    return f


# -- 19.8 counting arguments ----------------------------------------------------
_TAGS = [99, 98, 96, 93, 87, 79, 66, 53, 37, 12]


@figure("ca-stall")
def _():
    f = Fig(342, 148, "Ten price tags on a table, five in each row: 99, 98, 96, 93, 87 and 79, 66, 53, 37, 12.")
    for i, t in enumerate(_TAGS):
        x, y = 12 + 66 * (i % 5), 14 + 60 * (i // 5)
        f.poly([(x, y + 20), (x + 14, y + 4), (x + 56, y + 4), (x + 56, y + 36), (x + 14, y + 36)], "path", "path", 1.6, closed=True)
        f.hollow(x + 11, y + 20, "path", 3)
        f.text(x + 36, y + 20, str(t), "ink", 17, bold=True)
    f.line(6, 132, 336, 132, "ink", 2.2)
    return f


@figure("ca-boxes")
def _():
    f = Fig(342, 176, "A row of boxes with the amounts 10, 11, 12, then a gap, then 98, 99, 100, a gap, and 945. Small baskets lie in them, one in most, none in some, and two in the box 99.")
    names = ["10", "11", "12", "…", "98", "99", "100", "…", "945"]
    held = [0, 0, 1, None, 1, 2, 0, None, 0]
    f.text(171, 18, "1,023 baskets", "path", 15, bold=True)
    for i in range(24):
        f.poly([(20 + 13.2 * i, 34), (30 + 13.2 * i, 34), (28 + 13.2 * i, 42), (22 + 13.2 * i, 42)], "path", "path", 1.2, closed=True)
    for i, (name, many) in enumerate(zip(names, held)):
        x = 6 + 37 * i
        if many is None:
            f.text(x + 17, 118, "…", "muted", 18)
            continue
        hot = many == 2
        f.poly([(x + 2, 76), (x + 2, 134), (x + 32, 134), (x + 32, 76)], "active" if hot else "muted", None, 2.4 if hot else 1.6)
        for k in range(many):
            y = 118 - 21 * k
            f.poly([(x + 7, y), (x + 27, y), (x + 23, y + 13), (x + 11, y + 13)], "active" if hot else "path", "active" if hot else "path", 1.6, closed=True)
        f.text(x + 17, 148, name, "active" if hot else "ink", 13, bold=hot)
    f.line(171, 50, 171, 68, "muted", 1.6, arrow=True)
    f.text(171, 167, "936 boxes, one for each amount", "ink", 14)
    return f


@figure("ca-trays")
def _():
    f = Fig(342, 286, "Above, seven trays with 5, 3, 8, 2, 6, 4 and 9 rolls and the running totals 5, 8, 16, 18, 24, 28, 37. Below, a dial with the places 0 to 6. The total 28 stands at 0, and 16 and 37 both stand at 2.")
    trays, total = [5, 3, 8, 2, 6, 4, 9], 0
    spots = {}
    for i, t in enumerate(trays):
        x = 8 + 47 * i
        total += t
        last = i > 2
        f.rect(x, 8, 42, 30, "compare" if last else "muted", "compare" if last else None, 1.6, r=4)
        f.text(x + 21, 23, str(t), "ink", 16, bold=True)
        f.text(x + 21, 54, str(total), "active" if total % 7 == 2 else "done" if total % 7 == 0 else "path", 14, bold=total % 7 in (0, 2))
        spots.setdefault(total % 7, []).append(total)
    f.text(171, 75, "running totals", "muted", 13)
    cx, cy, r = 171, 184, 62
    f.circle(cx, cy, r, "muted", None, 1.6)
    for k in range(7):
        w = math.radians(-90 + 360 * k / 7)
        x, y = cx + r * math.cos(w), cy + r * math.sin(w)
        colour = "active" if k == 2 else "done" if k == 0 else "muted" if k not in spots else "path"
        f.text(cx + (r - 24) * math.cos(w), cy + (r - 24) * math.sin(w), str(k), "ink", 14, bold=True)
        if k in spots:
            f.dot(x, y, colour, 7)
        side = "middle" if k == 0 else "start" if math.cos(w) > 0 else "end"
        reach = 27 if k == 0 else 19
        f.text(cx + (r + reach) * math.cos(w), cy + (r + reach) * math.sin(w), " and ".join(map(str, spots.get(k, ["empty"]))), colour, 14, side, bold=k in (0, 2))
    return f


@figure("ca-quiet")
def _():
    f = Fig(342, 214, "The minutes 1 to 30 in three rows of ten. Each has a mark for tram, bus and lorry if one comes. The account below is 1 for the minutes 1, 7, 11, 13, 17, 19, 23 and 29, and 0 for all others.")
    for n in range(1, 31):
        x, y = 5 + 33.4 * ((n - 1) % 10), 6 + 60 * ((n - 1) // 10)
        marks = [n % 2 == 0, n % 3 == 0, n % 5 == 0]
        quiet = not any(marks)
        f.rect(x, y, 31, 54, "done" if quiet else "muted", "done" if quiet else None, 1.8 if quiet else 1, r=4)
        f.text(x + 15.5, y + 11, str(n), "ink", 13)
        for k, (on, colour) in enumerate(zip(marks, ("path", "active", "compare"))):
            if on:
                f.dot(x + 6.5 + 9 * k, y + 26, colour, 3.6)
        f.text(x + 15.5, y + 43, "1" if quiet else "0", "done" if quiet else "muted", 14, bold=quiet)
    for k, (word, colour) in enumerate((("tram", "path"), ("bus", "active"), ("lorry", "compare"))):
        f.dot(60 + 84 * k, 200, colour, 4.4)
        f.text(72 + 84 * k, 200, word, "ink", 14, "start")
    return f


@figure("ca-cooks")
def _():
    f = Fig(342, 118, "Four copies of a square with the numbers 1 to 9. The three groups of an evening are shaded differently: first the rows, then the columns, then 1 6 8, 2 4 9 and 3 5 7, and last 1 5 9, 2 6 7 and 3 4 8.")
    group = [lambda x, y: y, lambda x, y: x, lambda x, y: (x + y) % 3, lambda x, y: (x - y) % 3]
    for k, g in enumerate(group):
        x0 = 6 + 85 * k
        for y in range(3):
            for x in range(3):
                kind = g(x, y)
                f.rect(x0 + 25 * x, 26 + 25 * y, 24, 24, ["path", "active", "muted"][kind], ["path", "active", None][kind], 1.4, r=3)
                f.text(x0 + 25 * x + 12, 26 + 25 * y + 12, str(3 * y + x + 1), "ink", 14, bold=kind == 1)
        f.text(x0 + 37, 13, f"evening {k + 1}", "ink", 13)
    return f


@figure("ca-couples")
def _():
    f = Fig(290, 236, "A table with six rows and six columns for A1, A2, B1, B2, C1 and C2. The three blocks of two by two on the diagonal are filled. Six dots, one in each row and column, lie outside the blocks.")
    names = ["A1", "A2", "B1", "B2", "C1", "C2"]
    x0, y0, s = 66, 42, 31
    f.text(x0 + 3 * s, 11, "name on the slip", "ink", 14)
    f.text(30, 31, "draws", "ink", 14)
    picks = [2, 4, 5, 0, 1, 3]
    for i, name in enumerate(names):
        f.text(x0 + s * (i + 0.5), 31, name, "ink", 13)
        f.text(x0 - 6, y0 + s * (i + 0.5), name, "ink", 13, "end")
        for j in range(6):
            bad = i // 2 == j // 2
            f.rect(x0 + s * j + 1, y0 + s * i + 1, s - 2, s - 2, "warn" if bad else "muted", "warn" if bad else None, 1.4, r=3)
        assert picks[i] // 2 != i // 2
        f.dot(x0 + s * (picks[i] + 0.5), y0 + s * (i + 0.5), "path", 6)
    assert sorted(picks) == list(range(6))
    return f


@figure("ca-party")
def _():
    f = Fig(280, 204, "Five points in a circle. Solid lines join neighbours to a ring. Dashed lines join the others to a star.")
    at = [(140 + 84 * math.cos(math.radians(-90 + 72 * k)), 108 + 84 * math.sin(math.radians(-90 + 72 * k))) for k in range(5)]
    for i in range(5):
        for j in range(i):
            near = (i - j) % 5 in (1, 4)
            f.line(*at[i], *at[j], "path" if near else "active", 3 if near else 1.8, dash=not near)
    for x, y in at:
        f.dot(x, y, "ink", 8)
    return f


@figure("ca-books")
def _():
    f = Fig(342, 170, "Ten books on a shelf. From left to right their heights are 24, 17, 30, 21, 19, 27, 15, 22, 32 and 20 centimetres.")
    for i, h in enumerate([24, 17, 30, 21, 19, 27, 15, 22, 32, 20]):
        x = 13 + 32 * i
        f.rect(x, 146 - 4 * h, 27, 4 * h, "path", "path", 1.6, r=2)
        f.line(x + 5, 146 - 4 * h + 8, x + 22, 146 - 4 * h + 8, "path", 1.4)
        f.text(x + 13.5, 159, str(h), "ink", 14)
    f.line(6, 147, 336, 147, "ink", 2.2)
    return f


def _signs(f, at, labels, r=7):
    """Points with their answers: filled for yes, open for no."""
    for (x, y), yes in zip(at, labels):
        if yes:
            f.dot(x, y, "path", r)
        else:
            f.hollow(x, y, "path", r)


@figure("ca-cover")
def _():
    f = Fig(342, 152, "Three pictures of the same four points, the corners of a square. In the first a line has one filled point on one side, in the second two filled ones. In the third the filled points lie on a diagonal, and no line is drawn.")
    for k in range(3):
        x0 = 10 + 114 * k
        at = [(x0 + 20, 34), (x0 + 74, 34), (x0 + 74, 88), (x0 + 20, 88)]
        f.rect(x0 - 5, 6, 104, 110, "muted", None, 1, r=6)
        _signs(f, at, [(True, False, False, False), (True, True, False, False), (True, False, True, False)][k])
        if k == 0:
            f.line(x0 + 2, 82, x0 + 74, 12, "active", 2.4)
        if k == 1:
            f.line(x0 + 2, 66, x0 + 92, 56, "active", 2.4)
        f.text(x0 + 47, 134, ["works", "works", "never"][k], "warn" if k == 2 else "done", 14, bold=k == 2)
    return f


@figure("ca-swing")
def _():
    f = Fig(342, 196, "Three filled and three open points on two sides of a line. A new point lies on the line. Two thin dashed lines beside it pass the new point on one side and on the other.")
    _signs(f, [(60, 52), (118, 34), (186, 66), (108, 158), (206, 164), (276, 118)], [True, True, True, False, False, False])
    a, b = (14, 128), (328, 62)
    f.line(*a, *b, "active", 2.6)
    for d in (-15, 15):
        f.line(a[0], a[1] + d, b[0], b[1] + d, "muted", 1.6, dash=True)
    x = 160
    y = a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0])
    f.dot(x, y, "warn", 8)
    f.text(x + 4, y + 30, "new point", "warn", 14, bold=True)
    f.text(300, 40, "yes", "ink", 15, bold=True)
    f.text(300, 158, "no", "ink", 15, bold=True)
    return f


@figure("ca-edge")
def _():
    f = Fig(342, 224, "Three falling curves over the number of points per weight, from 1 to 3. All pass through one half at 2. The curve for 4 weights falls gently, that for 20 faster, that for 100 almost like a step.")
    X = lambda v: 44 + 140 * (v - 1)  # noqa: E731
    Y = lambda v: 176 - 150 * v  # noqa: E731
    f.line(X(1), Y(0), X(3) + 8, Y(0), "ink", 1.6)
    f.line(X(1), Y(0), X(1), Y(1) - 6, "ink", 1.6)
    for v in (0, 0.5, 1):
        f.text(X(1) - 7, Y(v), {0: "0", 0.5: "½", 1: "1"}[v], "ink", 14, "end")
    f.line(X(1), Y(0.5), X(3), Y(0.5), "muted", 1, dash=True)
    for v in (1, 1.5, 2, 2.5, 3):
        f.line(X(v), Y(0), X(v), Y(0) + 4, "ink", 1.4)
        f.text(X(v), Y(0) + 15, f"{v:g}", "ink", 13)
    f.text(X(2), 213, "points per weight", "ink", 14)
    for d, colour, width in ((4, "compare", 2.2), (20, "path", 2.4), (100, "active", 2.8)):
        pts = []
        for n in range(d, 3 * d + 1):
            chance = sum(math.comb(n - 1, k) for k in range(d)) / 2 ** (n - 1)
            pts.append((X(n / d), Y(chance)))
        f.poly(pts, colour, None, width)
    f.text(X(1.35), Y(0.74), "4", "compare", 14, bold=True)
    f.text(X(1.55), Y(0.865), "20", "path", 14, bold=True)
    f.text(X(1.93), Y(0.93) - 4, "100 weights", "active", 14, "start", bold=True)
    return f


# -- 19.9 mixed practice -------------------------------------------------------
@figure("mp19-dances")
def _():
    f = Fig(342, 244, "Six small dials with twelve places. 1: four single lines between 1 and 5, 2 and 10, 4 and 8, 7 and 11. 2: five parallel lines. 3: a star of twelve long lines. 4: ten lines that end only at even places. 5: three lines through the middle. 6: lines that end at 0, 1, 4 and 9.")
    rules = [lambda x: 5 * x, lambda x: -x, lambda x: x + 5, lambda x: 2 * x, lambda x: 7 * x, lambda x: x * x]
    for k, rule in enumerate(rules):
        cx, cy, r = 57 + 114 * (k % 3), 60 + 122 * (k // 3), 40
        f.circle(cx, cy, r, "muted", None, 1)
        at = [_dial(f, cx, cy, r, 12, v) for v in range(12)]
        for v in range(12):
            w = rule(v) % 12
            if w != v:
                f.line(*at[v], *at[w], "path", 1.8)
        for v in range(12):
            if rule(v) % 12 == v:
                f.circle(*at[v], 6, "active", None, 1.8)
            f.dot(*at[v], "active" if rule(v) % 12 == v else "ink", 2.8)
        f.text(cx - 48, cy - 44, str(k + 1), "ink", 15, bold=True)
        f.text(cx, cy - r - 11, "0", "muted", 12)
    return f


def _bounce(w, h, upto):
    """The corners of the way of a robot that starts at (0, 0) at 45 degrees."""
    fold = lambda t, m: t % (2 * m) if t % (2 * m) <= m else 2 * m - t % (2 * m)  # noqa: E731
    stops = sorted({0, upto} | set(range(0, upto + 1, w)) | set(range(0, upto + 1, h)))
    return [(fold(t, w), fold(t, h)) for t in stops]


@figure("mp19-robot")
def _():
    f = Fig(342, 252, "A room of 8.4 by 6.0 metres. The robot starts in the lower left corner, goes up to the right, is thrown back at the upper wall, then at the right wall, and goes on.")
    X, Y = (lambda v: 40 + 3.4 * v), (lambda v: 216 - 3.4 * v)
    f.rect(X(0), Y(60), 3.4 * 84, 3.4 * 60, "ink", None, 2.4)
    way = [(X(x), Y(y)) for x, y in _bounce(84, 60, 150)]
    f.poly(way, "path", None, 2.4)
    (x0, y0), (x1, y1) = way[-2:]
    f.line(x1 - (x1 - x0) * 0.2, y1 - (y1 - y0) * 0.2, x1, y1, "path", 2.4, arrow=True)
    f.dot(X(0), Y(0), "active", 7)
    f.text(X(0) + 14, Y(0) - 9, "start", "active", 14, "start", bold=True)
    f.text(X(42), 236, "8.4 m", "ink", 14)
    f.text(20, Y(30), "6.0 m", "ink", 13)
    return f


@figure("mp19-stripes")
def _():
    f = Fig(290, 214, "The room from above with a net of slanting strips. Between the strips lie large squares that are never reached. The way ends in the upper right corner.")
    X, Y = (lambda v: 6 + 3.3 * v), (lambda v: 206 - 3.3 * v)
    way = [(X(x), Y(y)) for x, y in _bounce(84, 60, 420)]
    f.poly(way, "compare", None, 8)
    f.poly(way, "path", None, 1.4)
    f.rect(X(0), Y(60), 3.3 * 84, 3.3 * 60, "ink", None, 2.4)
    f.dot(*way[0], "active", 6)
    f.dot(*way[-1], "done", 6)
    return f


@figure("mp19-board")
def _():
    f = Fig(342, 176, "Three squares above and three circles below, each square joined to each circle by a straight line.")
    top, low = [(58, 34), (171, 34), (284, 34)], [(58, 142), (171, 142), (284, 142)]
    for p in top:
        for q in low:
            f.line(*p, *q, "path", 2)
    for i, (x, y) in enumerate(top):
        f.rect(x - 17, y - 15, 34, 30, "ink", "active", 2, r=3)
        f.text(x, y, f"C{i + 1}", "ink", 14, bold=True)
    for i, (x, y) in enumerate(low):
        f.circle(x, y, 17, "ink", "done", 2)
        f.text(x, y, f"S{i + 1}", "ink", 14, bold=True)
    return f


@figure("mp19-onecross")
def _():
    f = Fig(290, 214, "Six parts in a ring, chips and sensors in turn. One further track runs through the middle, one outside round the ring, and the ninth crosses the one in the middle.")
    at = [(145 + 62 * math.cos(math.radians(-90 + 60 * k)), 100 + 62 * math.sin(math.radians(-90 + 60 * k))) for k in range(6)]
    for k in range(6):
        f.line(*at[k], *at[(k + 1) % 6], "path", 2.2)
    f.line(*at[1], *at[4], "path", 2.2)
    f.line(*at[2], *at[5], "warn", 2.6)
    f.poly([at[0], (196, 14), (252, 44), (262, 104), (236, 170), (190, 196), at[3]], "path", None, 2.2)
    names = ["C1", "S1", "C2", "S2", "C3", "S3"]
    for k, (x, y) in enumerate(at):
        if k % 2:
            f.circle(x, y, 15, "ink", "done", 2)
        else:
            f.rect(x - 15, y - 13, 30, 26, "ink", "active", 2, r=3)
        f.text(x, y, names[k], "ink", 13, bold=True)
    f.circle(145, 100, 8, "warn", None, 2)
    return f


_EXAMS = ["AB", "BC", "CD", "DE", "EA", "FA", "FB", "FC", "FD", "FE", "GA", "GF", "GC", "HB", "HG", "HD"]


@figure("mp19-exams")
def _():
    f = Fig(342, 270, "Eight points A to H with sixteen lines: A B, B C, C D, D E, E A, F to A, B, C, D, E, then G A, G F, G C, H B, H G, H D.")
    at = {"A": (58, 52), "B": (244, 34), "C": (288, 150), "D": (184, 244), "E": (40, 196), "F": (142, 150), "G": (216, 118), "H": (322, 240)}
    curves = {"HB": [(244, 34), (322, 86), (322, 240)]}
    for s in _EXAMS:
        way = curves.get(s)
        if way:
            f.poly(way, "path", None, 2)
        else:
            f.line(*at[s[0]], *at[s[1]], "path", 2)
    for p, (x, y) in at.items():
        f.hollow(x, y, "ink", 13)
        f.text(x, y + 0.5, p, "ink", 15, bold=True)
    return f


@figure("mp19-houses")
def _():
    f = Fig(342, 178, "Eleven houses in a row with 9, 4, 7, 3, 5, 6, 2, 8, 5, 11 and 6 storeys. The sun stands on the left.")
    f.text(8, 20, "W", "muted", 14, "start", bold=True)
    f.circle(20, 52, 9, "active", "active", 2)
    for i, h in enumerate([9, 4, 7, 3, 5, 6, 2, 8, 5, 11, 6]):
        x = 38 + 27.4 * i
        f.rect(x, 148 - 12 * h, 23, 12 * h, "path", "path", 1.6)
        for k in range(h):
            f.line(x + 5, 148 - 12 * k - 6, x + 9, 148 - 12 * k - 6, "path", 2)
            f.line(x + 14, 148 - 12 * k - 6, x + 18, 148 - 12 * k - 6, "path", 2)
        f.text(x + 11.5, 161, str(i + 1), "ink", 13)
    f.line(30, 149, 340, 149, "ink", 2)
    return f


@figure("mp19-slide")
def _():
    f = Fig(342, 152, "Three boxes. Left four by four with 1 to 13, then 15, 14 and the gap. Middle three by three: 8 1 3, 4 gap 2, 7 6 5. Right: 2 8 1, gap 4 3, 7 6 5.")
    boxes = [(6, 4, [*range(1, 14), 15, 14, 0]), (142, 3, [8, 1, 3, 4, 0, 2, 7, 6, 5]), (242, 3, [2, 8, 1, 0, 4, 3, 7, 6, 5])]
    for x0, n, blocks in boxes:
        y0 = 12 if n == 4 else 28
        f.rect(x0 - 3, y0 - 3, 30 * n + 5, 30 * n + 5, "ink", None, 2.2, r=3)
        for i, b in enumerate(blocks):
            if not b:
                continue
            x, y = x0 + 30 * (i % n), y0 + 30 * (i // n)
            hot = n == 4 and b > 13
            f.rect(x, y, 28, 28, "active" if hot else "path", "active" if hot else "path", 1.5, r=3)
            f.text(x + 14, y + 14.5, str(b), "ink", 14, bold=hot)
    return f


# -- 19.10 paper lab ----------------------------------------------------------
@figure("lab19-pairs")
def _():
    f = Fig(342, 190, "Left: seven people on a circle, each joined to each other one, 21 lines. Right: seven people around a book, each joined only to the book, 7 lines.")
    for side in (0, 1):
        cx, cy = 86 + 170 * side, 84
        at = [_dial(f, cx, cy, 62, 7, k) for k in range(7)]
        if side:
            for p in at:
                f.line(*p, cx, cy, "done", 1.8)
            f.rect(cx - 20, cy - 14, 40, 28, "done", "done", 1.6, r=3)
            f.line(cx, cy - 14, cx, cy + 14, "done", 1.6)
        else:
            for i in range(7):
                for j in range(i):
                    f.line(*at[i], *at[j], "path", 1.4)
        for p in at:
            f.hollow(*p, "ink", 7)
        f.text(cx, 174, "7 entries" if side else "21 keys", "ink", 14, bold=True)
    return f


@figure("lab19-chain")
def _():
    f = Fig(342, 124, "A chain of seven circles, 0 to 6, with arrows named f to the right. 0 is the secret, 6 is stored. Number 5 is said first, then 4, then 3.")
    X = lambda k: 28 + 47.5 * k  # noqa: E731
    for k in range(7):
        colour = "active" if k == 0 else "done" if k == 6 else "path"
        f.circle(X(k), 52, 15, colour, colour if k in (0, 6) else None, 1.8)
        f.text(X(k), 52.5, str(k), "ink", 14, bold=True)
        if k < 6:
            f.line(X(k) + 17, 52, X(k + 1) - 18, 52, "ink", 1.5, arrow=True)
            f.text(X(k) + 24, 38, "f", "muted", 13)
    f.text(X(0) - 14, 20, "secret", "active", 13, "start")
    f.text(X(6) + 14, 20, "stored", "done", 13, "end")
    for k, word in ((5, "1st"), (4, "2nd"), (3, "3rd")):
        f.text(X(k), 87, word, "path", 13)
        f.line(X(k), 68, X(k), 77, "path", 1.2)
    f.line(X(5) + 12, 108, X(1) + 14, 108, "path", 1.6, arrow=True)
    f.text(X(1) + 6, 108, "said aloud", "path", 13, "end")
    return f


@figure("lab19-nine")
def _():
    f = Fig(292, 262, "A square of 25 cells around the message 0. Across the places minus 2 to 2 on the dial of 59, upward the places minus 2 to 2 on the dial of 47. The nine cells in the middle are marked: 235, 0, 2538 in the middle row, 471, 236, 1 above, 2772, 2537, 2302 below.")
    names = ["−2", "−1", "0", "1", "2"]
    for i in range(-2, 3):
        x = 156 + 46 * i
        f.text(x, 14, names[i + 2], "muted", 13)
        for j in range(-2, 3):
            y = 122 - 38 * j
            if i == -2:
                f.text(34, y, names[j + 2], "muted", 13, "end")
            m = next(m for m in range(2773) if m % 47 == j % 47 and m % 59 == i % 59)
            still = max(abs(i), abs(j)) < 2
            f.rect(x - 22, y - 18, 44, 36, "done" if still else "muted", "done" if still else None, 1.4, r=3)
            f.text(x, y + 0.5, str(m), "ink" if still else "muted", 13, bold=still)
    f.text(156, 232, "across: place on the dial of 59", "muted", 13)
    f.text(156, 250, "upward: place on the dial of 47", "muted", 13)
    return f


@figure("lab19-ring")
def _():
    f = Fig(292, 252, "A ring with 44 places. At the top is 920. One step further clockwise is 948. A short arrow leads back from 948 to 920, marked owner. A long arrow leads the other way round the ring, marked thief, 43 steps.")
    cx, cy, r = 146, 134, 84
    for k in range(44):
        f.dot(*_dial(f, cx, cy, r, 44, k), "muted", 2.4)
    p, q = _dial(f, cx, cy, r, 44, 0), _dial(f, cx, cy, r, 44, 1)
    f.dot(*p, "done", 5.5)
    f.dot(*q, "active", 5.5)
    f.text(p[0] - 10, p[1] - 14, "920", "done", 14, "end", bold=True)
    f.text(q[0] + 8, q[1] - 13, "948", "active", 14, "start", bold=True)
    pts = [_dial(f, cx, cy, r - 14, 44, 1.4 + 42.0 * k / 60) for k in range(61)]
    f.poly(pts[:-1], "warn", None, 2)
    f.line(*pts[-3], *pts[-1], "warn", 2, arrow=True)
    f.text(cx, cy - 10, "thief:", "warn", 14, bold=True)
    f.text(cx, cy + 10, "43 steps with", "warn", 13)
    f.text(cx, cy + 28, "the public key", "warn", 13)
    f.line(q[0] + 4, 24, p[0] - 2, 24, "done", 2, arrow=True)
    f.text(cx + 14, 11, "owner: one step", "done", 13)
    return f


@figure("lab19-table")
def _():
    f = Fig(342, 262, "Steps against digits from 50 to 500. The curve of Schroeppel rises from 10 to the 10 to 10 to the 39 and bends. Trying all divisors is a steep line that leaves the picture at 90 digits. The cube of the digits lies flat near the bottom.")
    X = lambda v: 48 + (v - 50) * 0.62  # noqa: E731
    Y = lambda v: 222 - v * 4.6  # noqa: E731
    for v in (0, 10, 20, 30, 40):
        f.line(48, Y(v), 330, Y(v), "muted", 0.8)
        for text, dx, dy, size in (("10", 0, 0, 12), (str(v), 2, -5, 10)):
            f.text(30 + dx, Y(v) + dy, text, "muted", size, "end" if not dx else "start")
    for v in (100, 200, 300, 400, 500):
        f.text(X(v), 238, str(v), "muted", 12)
    f.text(190, 254, "decimal digits of n", "muted", 12)
    ten = math.log(10)
    work = lambda d: math.sqrt(d * ten * math.log(d * ten)) / ten  # noqa: E731
    f.poly([(X(d), Y(work(d))) for d in range(50, 501, 5)], "path", None, 2.4)
    for d in (50, 75, 100, 200, 300, 500):
        f.dot(X(d), Y(work(d)), "path", 4)
    f.poly([(X(d), Y(d / 2)) for d in range(50, 89, 2)], "warn", None, 2.2)
    f.text(X(88) + 8, Y(42), "all divisors up to √n", "warn", 13, "start")
    f.poly([(X(d), Y(3 * math.log10(d))) for d in range(50, 501, 10)], "done", None, 2.2)
    f.text(X(500), Y(8.1) + 15, "cube of the digits (the owner)", "done", 13, "end")
    f.text(X(330), Y(27), "table of 1978", "path", 13, "start")
    return f


@figure("lab19-square")
def _():
    f = Fig(292, 210, "A large square with the side A plus B, cut into the square of A, the square of B, and two equal rectangles A times B.")
    x, y, a, b = 70, 28, 104, 56
    f.rect(x, y, a, a, "path", "path", 1.8)
    f.rect(x + a, y + a, b, b, "done", "done", 1.8)
    f.rect(x + a, y, b, a, "muted", "muted", 1.8)
    f.rect(x, y + a, a, b, "muted", "muted", 1.8)
    f.text(x + a / 2, y + a / 2, "A²", "path", 17, bold=True)
    f.text(x + a + b / 2, y + a + b / 2, "B²", "done", 17, bold=True)
    f.text(x + a + b / 2, y + a / 2, "AB", "ink", 15)
    f.text(x + a / 2, y + a + b / 2, "AB", "ink", 15)
    f.text(x + a / 2, 15, "A", "ink", 14)
    f.text(x + a + b / 2, 15, "B", "ink", 14)
    f.text(x - 12, y + a / 2, "A", "ink", 14)
    f.text(x - 12, y + a + b / 2, "B", "ink", 14)
    f.text(x + (a + b) / 2, 203, "2AB = (A + B)² − A² − B²", "ink", 13)
    return f


@figure("lab19-mix")
def _():
    f = Fig(292, 250, "Steps divided by the school's steps, against the number of digits from 4 to 4096. The school is the level line at 1. The trick all the way down starts at 4 above it and crosses the line at 1024. The mixture leaves the line at 64 and falls to 0.2.")
    X = lambda m: 34 + (m - 2) * 23.6  # noqa: E731
    Y = lambda v: 204 - v * 43  # noqa: E731
    for v in (0, 1, 2, 3, 4):
        f.line(34, Y(v), 274, Y(v), "muted", 0.8)
        f.text(26, Y(v), str(v), "muted", 12, "end")
    for m in (2, 4, 6, 8, 10, 12):
        f.text(X(m), 219, str(2**m), "muted", 12)
    f.text(152, 238, "binary digits n", "muted", 12)
    best, pure = {0: 8}, {0: 1}
    for m in range(1, 13):
        n = 2**m
        best[m] = min(8 * n * n, 3 * best[m - 1] + 70 * n)
        pure[m] = 3 * pure[m - 1] + 70 * n
    f.line(X(2), Y(1), X(12), Y(1), "ink", 2)
    f.text(X(2) + 4, Y(1) + 13, "school", "ink", 13, "start")
    f.poly([(X(m), Y(pure[m] / (8 * 4**m))) for m in range(2, 13)], "warn", None, 2.2)
    f.poly([(X(m), Y(best[m] / (8 * 4**m))) for m in range(5, 13)], "done", None, 2.6)
    f.text(X(6) + 14, Y(2.78), "trick down to one digit", "warn", 13, "start")
    f.text(X(9.4), Y(0.18), "trick, then school", "done", 13, "end")
    return f


@figure("lab19-train")
def _():
    f = Fig(292, 256, "The telephone on the left sends 42. The railway's computer on the right answers with 26, with the signature 2662 under 2642, and with the sentence that the key 17, 2773 belongs to the railway, signed by somebody whom the telephone knows. Below, both calculate 13.")
    for x, name in ((42, "telephone"), (250, "railway")):
        f.text(x, 14, name, "ink", 14, bold=True)
        f.line(x, 28, x, 218, "muted", 1.4)
    rows = [(54, 1, "42", "path"), (94, -1, "26", "path"), (134, -1, "signature 2662 for 26 42", "active"),
            (174, -1, "“the key (17, 2773)", "done")]
    for y, way, words, colour in rows:
        f.text(146, y - 11, words, colour, 13)
        if y == 174:
            f.text(146, y + 6, "is the railway’s”, signed", colour, 13)
            y += 18
        f.line(48 if way > 0 else 244, y, 244 if way > 0 else 48, y, colour, 1.8, arrow=True)
    f.rect(8, 218, 276, 30, "ink", None, 1.4, r=6)
    f.text(146, 233.5, "both: 13, and from here on in cipher", "ink", 13)
    return f
