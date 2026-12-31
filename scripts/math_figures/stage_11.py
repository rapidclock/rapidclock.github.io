"""Figures of Stage 11, Series and approximation."""

from __future__ import annotations

import math
from random import Random

from . import Axes, Fig, figure, show


def _thousands(v):
    """6500 as 6,500."""
    return f"{v:,.0f}".replace("-", "−")


def _panel(f, box, xr, yr, grid, xs=(), ys=(), fx=show, fy=show):
    """A box with a grid and axes, with chosen numbers along its lower and left edge."""
    ax = Axes(f, box, xr, yr, grid=grid, ticks=grid, xname="", yname="", tick_labels=False)
    for v in xs:
        f.text(ax.X(v), ax.y + ax.h + 14, fx(v), "muted", 11)
    for v in ys:
        f.text(ax.x - 8, ax.Y(v), fy(v), "muted", 11, "end")
    return ax


def _column(ax, a, b, height, colour, width=1.2, foot=0.0):
    """One bar of a series: a filled box from its foot to a height."""
    ax.area([(a, foot), (a, height), (b, height), (b, foot)], colour)
    for p, q in (((a, foot), (a, height)), ((a, height), (b, height)), ((b, height), (b, foot))):
        ax.seg(*p, *q, colour, width)


def _sums(terms):
    """The partial sums of a list of terms."""
    out, s = [], 0.0
    for t in terms:
        s += t
        out.append(s)
    return out


# -- 11.1 infinite series -------------------------------------------------------


def _alt1101(p, q, rounds):
    """The partial sums of 1 - 1/2 + 1/3 - ... with p positive and q negative terms per round."""
    s, a, b, out = 0.0, 1, 2, []
    for _ in range(rounds):
        for _ in range(p):
            s, a = s + 1 / a, a + 2
            out.append(s)
        for _ in range(q):
            s, b = s - 1 / b, b + 2
            out.append(s)
    return out


@figure("is-dial")
def _():
    f = Fig(680, 340, "How many decibels three rules have reached after 1 to 24 presses. The dots of the first rule climb to 8 and stay there. Those of the third climb to about 6.5 and stay. Those of the second climb more and more slowly, but go on, and cross a dashed line at 14 at press 19.")
    ax = _panel(f, (54, 26, 520, 262), (0, 25), (0, 16.5), (2, 2), (0, 4, 8, 12, 16, 20, 24), (0, 4, 8, 12, 16))
    ax.seg(0, 14, 25, 14, "ink", 2, dash=True)
    ax.label(1, 14, "what the man needs: 14", "ink", 13, "start", dy=-12)
    for terms, colour, name in (([4 * 0.5 ** k for k in range(24)], "compare", "Ada: 8"), ([4 / k for k in range(1, 25)], "active", "Bo: no end"), ([4 / k**2 for k in range(1, 25)], "warn", "Cleo: 6.6")):
        sums = _sums(terms)
        f.poly([(ax.X(k + 1), ax.Y(s)) for k, s in enumerate(sums)], colour, None, 1.2)
        for k, s in enumerate(sums):
            ax.dot(k + 1, s, colour)
        ax.label(24, sums[-1], name, colour, 13, "start", dx=12, bold=True)
    ax.label(25, 0, "presses", "ink", 13, "end", dy=33)
    ax.label(0, 16.5, "decibels", "ink", 13, "start", dx=8, dy=-10)
    return f


@figure("is-two-lists")
def _():
    f = Fig(700, 300, "Two panels for the series 4 + 2 + 1 + 0.5 and so on. Left: five bars that stand on the axis, with the heights 4, 2, 1, 0.5 and 0.25. Right: the same bars, but each one starts at the height at which the one before ends, so they climb like stairs: 4, 6, 7, 7.5, 7.75. A dashed line at 8 lies above them.")
    terms = [4, 2, 1, 0.5, 0.25]
    for i, title in enumerate(("the terms: how big is each step?", "the partial sums: where are you?")):
        ax = _panel(f, (40 + i * 348, 40, 290, 210), (0.3, 6), (0, 8.8), (99, 2), (), (0, 2, 4, 6, 8))
        foot = 0.0
        if i:
            ax.seg(0.3, 8, 6, 8, "ink", 2, dash=True)
        for k, t in enumerate(terms):
            _column(ax, k + 0.6, k + 1.4, foot + t, "compare" if i else "active", foot=foot)
            if i and k:
                ax.seg(k + 0.6, foot, k + 1.4, foot, "compare", 1.2)
                ax.label(k + 1, foot, show(foot + t), "ink", 12.5, dy=13)
            else:
                ax.label(k + 1, foot + t, show(foot + t), "ink", 12.5, dy=16 if i else -10)
            f.text(ax.X(k + 1), ax.y + ax.h + 14, k + 1, "muted", 11)
            if i:
                foot += t
        ax.label(3.15, 0, title, "ink", 13, dy=36, bold=True)
    return f


@figure("is-stairs")
def _():
    f = Fig(700, 190, "A line from 0 to 1. Marks at 1, 1/2, 1/3, 1/4, 1/5 and 1/6, closer and closer together towards 0. The gap between 1 and 1/2 is marked with one over 1 times 2, the next with one over 2 times 3, then one over 3 times 4. Together the gaps fill the whole line except for a short piece next to 0.")
    X = lambda v: 40 + 620 * v  # noqa: E731
    y = 92
    colours = ("active", "compare", "done", "new", "warn")
    for k in range(1, 6):
        a, b = 1 / (k + 1), 1 / k
        f.rect(X(a), y - 16, X(b) - X(a), 32, colours[k - 1], colours[k - 1], 1.4)
    for k, word in ((1, "1/(1·2) = 1/2"), (2, "1/(2·3) = 1/6"), (3, "1/12")):
        f.text(X((1 / k + 1 / (k + 1)) / 2), y - 32, word, colours[k - 1], 14 if k < 3 else 13, bold=True)
    f.line(X(0), y + 16, X(1), y + 16, "ink", 2)
    for k in range(1, 7):
        f.line(X(1 / k), y + 10, X(1 / k), y + 24, "ink", 1.8)
        f.text(X(1 / k), y + 40, "1" if k == 1 else f"1/{k}", "ink", 13)
    f.line(X(0), y + 10, X(0), y + 24, "ink", 1.8)
    f.text(X(0), y + 40, "0", "ink", 13)
    f.text(X(1 / 12), y - 32, "still missing", "muted", 13)
    f.text(X(0.5), y + 74, "the first n gaps together: from 1/(n + 1) up to 1", "ink", 14)
    return f


@figure("is-halves")
def _():
    f = Fig(700, 280, "Pairs of bars. The first pair has the heights 1 and 1/2, the second 1/3 and 1/4, the third 1/5 and 1/6, then 1/7 and 1/8, 1/9 and 1/10, 1/11 and 1/12. In every pair the left bar is the higher one.")
    ax = Axes(f, (30, 40, 640, 186), (0, 6.2), (0, 1.02), grid=99, ticks=99, xname="", yname="", tick_labels=False)
    for k in range(6):
        for j in range(2):
            m = 2 * k + 1 + j
            x = k + 0.16 + 0.4 * j
            _column(ax, x, x + 0.36, 1 / m, ("done", "warn")[j])
            f.text(ax.X(x + 0.18), ax.y + ax.h + 14, "1" if m == 1 else f"1/{m}", ("done", "warn")[j], 13)
    f.text(ax.X(3.5), ax.Y(0.86), "odd bottoms: more than half of the whole", "done", 14, bold=True)
    f.text(ax.X(3.5), ax.Y(0.7), "even bottoms: exactly half of the whole", "warn", 14, bold=True)
    f.text(ax.X(3.5), ax.Y(0.5), "both cannot be true", "ink", 14)
    return f


@figure("is-tail")
def _():
    f = Fig(700, 320, "Bars for the numbers 4 to 10. Each has three heights: a middle one, 1 over n squared, a slightly lower one, 1 over n minus 1 over n plus 1, and a slightly higher one, 1 over n minus 1 minus 1 over n. From 6 on the bars are coloured as the tail. The walls of the tail are 1/6 = 0.167 and 1/5 = 0.2.")
    ax = _panel(f, (58, 26, 600, 240), (3.4, 10.6), (0, 0.09), (99, 0.02), (), (0, 0.02, 0.04, 0.06, 0.08))
    for k in range(4, 11):
        colour = "active" if k > 5 else "muted"
        _column(ax, k - 0.36, k + 0.36, 1 / k**2, colour)
        lo, hi = 1 / k - 1 / (k + 1), 1 / (k - 1) - 1 / k
        ax.seg(k - 0.44, hi, k + 0.44, hi, "warn", 3)
        ax.seg(k - 0.44, lo, k + 0.44, lo, "done", 3)
        f.text(ax.X(k), ax.y + ax.h + 14, k, "ink", 13)
    ax.label(5.62, 0.078, "tail after 5 terms:", "ink", 14, "start", bold=True)
    ax.label(5.62, 0.0665, "all upper marks from 6 on: 1/5 = 0.200", "warn", 14, "start")
    ax.label(5.62, 0.0565, "all lower marks from 6 on: 1/6 = 0.167", "done", 14, "start")
    ax.label(5.62, 0.0465, "next term alone: 1/36 = 0.028", "active", 14, "start")
    ax.label(10.6, 0, "number of the term", "ink", 13, "end", dy=36)
    return f


@figure("is-heaps")
def _():
    f = Fig(700, 350, "Two panels with the partial sums over the first 45 terms. Left, one positive and one negative term in turn: the zigzag closes in on 0.693. Right, two positive terms and then one negative one: the zigzag closes in on 1.040. A dashed line at 0.693 is drawn in both.")
    for i, (p, title) in enumerate(((1, "one plus, one minus"), (2, "two plus, one minus"))):
        ax = _panel(f, (44 + i * 344, 44, 292, 248), (0, 46), (0, 1.42), (10, 0.2), (0, 10, 20, 30, 40), (0, 0.4, 0.8, 1.2))
        sums = _alt1101(p, 1, 46)[:45]
        goal = math.log(2) + 0.5 * math.log(p)
        ax.seg(0, math.log(2), 46, math.log(2), "muted", 1.8, dash=True)
        if i:
            ax.seg(0, goal, 46, goal, "warn", 2, dash=True)
        f.poly([(ax.X(0), ax.Y(0))] + [(ax.X(k + 1), ax.Y(s)) for k, s in enumerate(sums)], ("compare", "warn")[i], None, 1.8)
        for k, s in enumerate(sums):
            f.dot(ax.X(k + 1), ax.Y(s), ("compare", "warn")[i], 2.8)
        ax.label(46, goal, ("0.693", "1.040")[i], "ink", 14, "end", dx=-4, dy=-32 if i else -40, bold=True)
        ax.label(23, 1.42, title, "ink", 14, dy=-16, bold=True)
        ax.label(46, 0, "terms used", "ink", 13, "end", dy=33)
    return f


@figure("is-trucks")
def _():
    f = Fig(680, 320, "The share of food trucks that are still running after 0 to 20 years. In the city of Bellmar the dots sink from 1 to 0.75, 0.667, 0.625 and come closer and closer to a dashed line at one half. In Ashford they sink from 1 to 0.5, 0.333, 0.25 and go on towards 0.")
    ax = _panel(f, (54, 26, 540, 240), (0, 21), (0, 1.05), (5, 0.25), (0, 5, 10, 15, 20), (0, 0.25, 0.5, 0.75, 1), fy=lambda v: f"{100 * v:.0f} %")
    ax.seg(0, 0.5, 21, 0.5, "ink", 1.8, dash=True)
    for left, colour, name, y in ((lambda k: (k + 2) / (2 * (k + 1)), "done", "Bellmar: half of them stay", 0.68), (lambda k: 1 / (k + 1), "warn", "Ashford: all close, one by one", 0.2)):
        for k in range(21):
            ax.dot(k, left(k), colour)
        ax.label(8.2, y, name, colour, 14, "start", bold=True)
    ax.label(21, 0, "years", "ink", 13, "end", dy=33)
    return f


@figure("is-row")
def _():
    f = Fig(700, 330, "Left: a listener at the end of a row of houses at equal distances. The houses are drawn paler the farther away they are. Right: the same listener in the middle of three rings of houses, with 6, 13 and 19 houses.")
    cy = 160
    f.dot(40, cy, "warn", 8)
    f.text(40, cy + 28, "you", "warn", 14, bold=True)
    for k in range(1, 6):
        x = 40 + 50 * k
        f.poly([(x - 12, cy + 10), (x - 12, cy - 6), (x, cy - 20), (x + 12, cy - 6), (x + 12, cy + 10)], "compare", "compare", 1.6, closed=True)
        f.text(x, cy + 28, "1" if k == 1 else f"1/{k * k}", "ink", 13)
    f.text(316, cy, "…", "ink", 18)
    f.text(180, 262, "row: 1 + 1/4 + 1/9 + …", "ink", 14, bold=True)
    f.text(180, 284, "never more than 1.645", "compare", 14)
    cx = 520
    f.dot(cx, cy - 20, "warn", 8)
    for ring in (1, 2, 3):
        r, m = 36 * ring, round(2 * math.pi * ring)
        f.circle(cx, cy - 20, r, "muted", None, 1, dash=True)
        for j in range(m):
            t = 2 * math.pi * j / m
            x, y = cx + r * math.cos(t), cy - 20 + r * math.sin(t)
            f.rect(x - 5, y - 5, 10, 10, "compare", "compare", 1.4)
    f.text(cx, 284, "rings: 2π(1 + 1/2 + 1/3 + …)", "ink", 14, bold=True)
    f.text(cx, 306, "no end", "warn", 14)
    return f


@figure("is-ions")
def _():
    f = Fig(700, 270, "Two rows of circles around one ion in the middle. Top: on each side plus and minus take turns, eight ions far. Bottom: on each side plus and minus take turns for the first four places. Farther out only every second place is taken, and all of these ions attract.")
    for row, y in enumerate((74, 186)):
        f.text(350, y - 40, ("a real piece: every ion up to a distance", "two attracting ions for each repelling one")[row], "ink", 14, bold=True)
        for k in range(-8, 9):
            x = 350 + 38 * k
            attract = k % 2 != 0
            if k and row and not attract and abs(k) > 4:
                f.circle(x, y, 13, "muted", None, 1, dash=True)
                continue
            colour = "ink" if k == 0 else ("done" if attract else "warn")
            f.circle(x, y, 14, colour, colour, 1.8)
            f.text(x, y + 1, "−" if attract else "+", colour, 17, bold=True)
    f.text(350, 226, "only one kind of charge at both ends", "warn", 14)
    f.line(208, 226, 130, 212, "warn", 1.6, arrow=True)
    f.line(492, 226, 570, 212, "warn", 1.6, arrow=True)
    f.text(350, 256, "minus attracts the ion in the middle, plus repels it", "muted", 13)
    return f


@figure("is-four")
def _():
    f = Fig(700, 430, "Four small panels with twelve dots each. A: the dots climb quickly from 1 to 2 and stay there. B: they jump between above and below 1.4, first from 2 to 1, and the jumps get smaller. C: they climb from 1 to 3.1, more and more slowly. D: they jump between about 1.7 and 0.7, and the jumps stay about 1 high.")
    lists = (
        [2 * 0.5**k for k in range(1, 13)],
        [(-1) ** (k + 1) * 2 / k for k in range(1, 13)],
        [1 / k for k in range(1, 13)],
        [(-1) ** (k + 1) * (k + 1) / k for k in range(1, 13)],
    )
    for i, terms in enumerate(lists):
        ax = _panel(f, (44 + 346 * (i % 2), 34 + 206 * (i // 2), 290, 150), (0, 13), (0, 3.4), (99, 1), (1, 6, 12), (0, 1, 2, 3))
        sums = _sums(terms)
        f.poly([(ax.X(k + 1), ax.Y(s)) for k, s in enumerate(sums)], "muted", None, 1.4)
        for k, s in enumerate(sums):
            ax.dot(k + 1, s, ("active", "compare", "warn", "new")[i])
        ax.label(0.4, 3.0, "ABCD"[i], "ink", 17, "start", bold=True)
    return f


@figure("is-depots")
def _():
    f = Fig(700, 210, "A line of 809 kilometres from the base to the last point that can be reached. Seven depots stand on it. The stretches between them get longer: 27, 31, 36, 44, 57, 80, 133 and 400 kilometres. Above each stretch stands the number of times it is driven: 15, 13, 11, 9, 7, 5, 3 and 1.")
    X = lambda v: 36 + 628 * v / 808.7  # noqa: E731
    y, pos = 100, 0.0
    for k in range(8, 0, -1):
        long = 400 / (2 * k - 1)
        colour = ("active", "compare")[k % 2]
        f.rect(X(pos), y - 13, X(pos + long) - X(pos), 26, colour, colour, 1.4)
        mid = X(pos + long / 2)
        f.text(mid, y - 30, 2 * k - 1, colour, 13, bold=True)
        if k < 5:
            f.text(mid, y + 32, f"{long:.0f} km", "ink", 13)
        pos += long
    f.text(X(0), y + 58, "base", "ink", 13, "start")
    f.text(X(808.7), y + 58, "809 km", "ink", 13, "end")
    f.line(X(0), y + 16, X(0), y + 48, "ink", 1.4)
    f.line(X(808.7), y + 16, X(808.7), y + 48, "ink", 1.4)
    f.text(350, 26, "how often each stretch is driven, out and back counted singly", "muted", 13)
    f.text(350, 190, "on each stretch one full load is used up", "ink", 14, bold=True)
    return f


@figure("is-tiles")
def _():
    f = Fig(460, 440, "A square with rows of smaller squares. The first row holds a square of side one half and one of side one third. The second, half as high, holds the sides 1/4 to 1/7. The third holds 1/8 to 1/15, the fourth 1/16 to 1/31. Every row fits into the width, and a strip at the bottom is still free.")
    s, x0, y0 = 390, 35, 24
    f.rect(x0, y0, s, s, "ink", None, 2)
    y = y0
    for row in range(1, 5):
        x = x0
        for m in range(2**row, 2 ** (row + 1)):
            w = s / m
            f.rect(x, y, w, w, "compare", "compare", 1.2)
            if row < 4:
                f.text(x + w / 2, y + w / 2, f"1/{m}", "ink", (20, 14, 10)[row - 1])
            x += w
        y += s / 2**row
    return f


@figure("is-steps")
def _():
    f = Fig(700, 330, "Three hearing tests over 80 tones, all from the level 60. A dashed line marks the threshold 30. With steps that halve, the level stops at 50 to 55 and stays there. With steps that stay the same it comes down to 30 and then jumps up and down around it. With steps that shrink like 1 over n it comes down and settles close to 30.")
    ax = _panel(f, (50, 24, 520, 254), (0, 82), (14, 64), (20, 10), (0, 20, 40, 60, 80), (20, 30, 40, 50, 60))
    ax.seg(0, 30, 82, 30, "ink", 2, dash=True)
    for step, colour, name, dy in ((lambda k: 20 * 0.5**k, "compare", "halved", 0), (lambda k: 10, "warn", "always 10", 22), (lambda k: 40 / k, "done", "40/n", -4)):
        dice, x, pts = Random(5), 60.0, [(0, 60.0)]
        for k in range(1, 81):
            heard = dice.random() < 1 / (1 + math.exp((30 - x) / 3))
            x += step(k) * (0.5 - heard)
            pts.append((k, x))
        f.poly([(ax.X(k), ax.Y(v)) for k, v in pts], colour, None, 2.2)
        f.text(ax.X(82) + 10, ax.Y(pts[-1][1]) + dy, name, colour, 14, "start", bold=True)
    ax.label(82, 14, "tones", "ink", 13, "end", dy=33)
    ax.label(0, 64, "level", "ink", 13, "start", dx=8, dy=-10)
    return f


# -- 11.2 tests for convergence -------------------------------------------------

_BACK1102 = {  # how many of 100 have been back after so many steps
    "steps": (2, 4, 6, 10, 20, 40, 100, 200, 400, 1000, 2000, 4000, 10000, 20000, 40000, 100000, 200000, 400000, 1000000),
    "corridor": (50.0, 62.5, 68.8, 75.4, 82.4, 87.5, 92.0, 94.4, 96.0, 97.5, 98.2, 98.7, 99.2, 99.4, 99.6, 99.7, 99.8, 99.9, 99.9),
    "hall": (25.0, 32.8, 37.1, 42.1, 48.0, 52.9, 58.3, 61.7, 64.6, 67.8, 69.9, 71.8, 73.9, 75.3, 76.5, 78.0, 79.0, 80.0, 81.1),
    "air": (16.7, 20.8, 23.0, 25.3, 27.7, 29.6, 31.2, 32.0, 32.6, 33.1, 33.4, 33.6, 33.8, 33.9, 33.9, 34.0, 34.0, 34.0, 34.0),
}


@figure("tc-robots")
def _():
    f = Fig(720, 330, "Left: a tangled path on square paper, 1,000 random steps long, that starts at a charger, comes back to it a few times and then wanders off. Right: three curves over the number of steps from 2 to a million. The one for the corridor comes close to 100, the one for the air levels off at 34, and the one for the hall is at 81 and still rising.")
    dice, x, y = Random(114), 0, 0
    path = [(0, 0)]
    for _ in range(1000):
        dx, dy = dice.choice(((1, 0), (0, 1), (-1, 0), (0, -1)))
        x, y = x + dx, y + dy
        if len(path) > 1 and (path[-1][0] - path[-2][0]) * dy == (path[-1][1] - path[-2][1]) * dx and (path[-1][0] - path[-2][0]) * dx + (path[-1][1] - path[-2][1]) * dy > 0:
            path[-1] = (x, y)
        else:
            path.append((x, y))
    x0, x1, y0, y1 = (g(p[i] for p in path) for i in (0, 1) for g in (min, max))
    k = min(270 / (x1 - x0), 262 / (y1 - y0))
    X, Y = (lambda v: 22 + k * (v - x0)), (lambda v: 22 + k * (y1 - v))
    f.poly([(X(a), Y(b)) for a, b in path], "path", None, 1.3)
    f.dot(X(0), Y(0), "warn", 7)
    f.dot(X(x), Y(y), "active", 6)
    f.text(X(0) + 12, Y(0) + 15, "charger", "warn", 13.5, "start", bold=True)
    f.text(X(x) - 4, Y(y) - 18, "robot", "active", 13.5, "start", bold=True)
    ax = _panel(f, (372, 26, 290, 250), (0, 6.2), (0, 104), (1, 20), (1, 2, 3, 4, 5, 6), (0, 20, 40, 60, 80, 100), fx=lambda v: {1: "10", 2: "100", 3: "1,000", 4: "10⁴", 5: "10⁵", 6: "10⁶"}[v])
    for name, colour in (("corridor", "compare"), ("hall", "active"), ("air", "warn")):
        pts = [(math.log10(s), v) for s, v in zip(_BACK1102["steps"], _BACK1102[name])]
        f.poly([(ax.X(a), ax.Y(b)) for a, b in pts], colour, None, 2)
        for a, b in pts:
            f.dot(ax.X(a), ax.Y(b), colour, 3.2)
        ax.label(6, pts[-1][1], name, colour, 13.5, "end", dy=-14 if name == "air" else 17, bold=True)
    ax.label(6.2, 81, "?", "active", 20, "start", dx=8, bold=True)
    ax.label(3.1, 0, "steps", "ink", 13, dy=34)
    ax.label(0, 104, "back, out of 100", "ink", 13, "start", dx=10, dy=-10)
    return f


@figure("tc-compare")
def _():
    f = Fig(700, 290, "Two panels with partial sums. Left: a known series climbs towards a dashed ceiling, and the dots of your series lie below it. Right: a known series climbs without end, and the dots of your series lie above it.")
    known, yours = _sums([0.5**k for k in range(1, 13)]), _sums([1 / (2**k + k) for k in range(1, 13)])
    ax = _panel(f, (30, 44, 300, 190), (0, 13), (0, 1.25), (99, 99))
    ax.seg(0, 1, 13, 1, "ink", 2, dash=True)
    ax.label(0.4, 1, "a ceiling", "ink", 13, "start", dy=-11)
    for vals, colour, word, dy in ((known, "compare", "1/2ⁿ, converges", 0), (yours, "active", "yours: 1/(2ⁿ + n)", 20)):
        for k, v in enumerate(vals):
            ax.dot(k + 1, v, colour)
    ax.label(12.6, 0.9, "known: 1/2ⁿ", "compare", 13.5, "end", dy=6, bold=True)
    ax.label(12.6, 0.55, "yours: 1/(2ⁿ + n)", "active", 13.5, "end", dy=8, bold=True)
    f.text(180, 26, "smaller than something finite", "ink", 14, bold=True)
    known, yours = _sums([1 / k for k in range(1, 13)]), _sums([(2 + math.sin(k)) / k for k in range(1, 13)])
    ax = _panel(f, (376, 44, 300, 190), (0, 13), (0, 8), (99, 99))
    for vals, colour in ((known, "compare"), (yours, "active")):
        for k, v in enumerate(vals):
            ax.dot(k + 1, v, colour)
    ax.label(12.6, 2, "known: 1/n, no ceiling", "compare", 13.5, "end", dy=8, bold=True)
    ax.label(0.5, 6.6, "yours: (2 + sin n)/n", "active", 13.5, "start", bold=True)
    f.text(526, 26, "larger than something endless", "ink", 14, bold=True)
    for cx in (180, 526):
        f.text(cx, 258, "number of terms added", "ink", 12.5)
    return f


@figure("tc-blocks")
def _():
    f = Fig(720, 290, "Three panels with seven bars each, one for each block of a series. For 1 over root n the bars grow by the factor 1.41. For 1 over n they all have nearly the same height, 0.69. For 1 over n to the power 1.5 they shrink by the factor 0.71.")
    for i, (p, name, colour, factor, top) in enumerate(((0.5, "corridor, p = ½", "compare", "each about 1.41 times as large", 8.2), (1, "hall, p = 1", "active", "all about the same", 1.3), (1.5, "air, p = 1.5", "warn", "each about 0.71 times as large", 1.3))):
        ax = _panel(f, (38 + i * 236, 44, 196, 170), (-0.6, 6.6), (0, top), (99, 2 if i == 0 else 0.5), (0, 1, 2, 3, 4, 5, 6), (0, 2, 4, 6, 8) if i == 0 else (0, 0.5, 1))
        for k in range(7):
            _column(ax, k - 0.38, k + 0.38, sum(m**-p for m in range(2**k, 2 ** (k + 1))), colour)
        f.text(ax.x + 98, 26, name, colour, 14, bold=True)
        f.text(ax.x + 98, 244, "number of the block", "ink", 12)
        f.text(ax.x + 98, 270, factor, colour, 12.5)
    return f


@figure("tc-ratio")
def _():
    f = Fig(660, 300, "Bars for the terms n squared over 2 to the n, from n = 1 to 16. They rise to 1.125 at n = 3 and then fall. From the fifth bar on they lie below a dotted curve of dots that falls by the factor 0.72 from one to the next.")
    ax = _panel(f, (46, 24, 580, 220), (0.3, 16.7), (0, 1.25), (99, 0.25), range(1, 17), (0, 0.5, 1))
    term = lambda n: n * n / 2**n  # noqa: E731
    for n in range(1, 17):
        _column(ax, n - 0.36, n + 0.36, term(n), "muted" if n < 5 else "active")
    pts = [(n, term(5) * 0.72 ** (n - 5)) for n in range(5, 17)]
    f.poly([(ax.X(a), ax.Y(b)) for a, b in pts], "compare", None, 1.6, dash=True)
    for a, b in pts:
        f.dot(ax.X(a), ax.Y(b), "compare", 4)
    ax.label(8, term(5) * 0.72**3, "always 0.72 times the last: a geometric series", "compare", 13.5, "start", dx=4, dy=-24, bold=True)
    ax.label(2.5, 1.18, "the beginning may do as it likes", "muted", 13, "start", dx=76, dy=0)
    ax.label(8.5, 0, "n", "ink", 13, dy=36)
    return f


@figure("tc-ladder")
def _():
    f = Fig(660, 390, "A ladder of eight terms. From top to bottom: 1 over n factorial, 1 over 2 to the n, 1 over n squared, 1 over n to the power 1.1, 1 over n times the square of ln n. Then a thick line. Below it: 1 over n times ln n, 1 over n, 1 over the root of n.")
    rows = [("1/n!", "ratio goes to 0"), ("1/2ⁿ", "ratio ½"), ("1/n²", "p = 2"), ("1/n¹·¹", "p = 1.1"), ("1/(n (ln n)²)", "p = 1, blocks 1/k²"), None, ("1/(n ln n)", "p = 1, blocks 1/k"), ("1/n", "p = 1, blocks all equal"), ("1/√n", "p = ½")]
    y = 30
    for row in rows:
        if row is None:
            f.line(40, y - 8, 620, y - 8, "ink", 3)
            f.text(620, y - 24, "above: a sum", "done", 13.5, "end", bold=True)
            f.text(620, y + 10, "below: no sum", "warn", 13.5, "end", bold=True)
            y += 28
            continue
        colour = "done" if y < 215 else "warn"
        f.rect(60, y - 16, 170, 32, colour, colour, 1.2)
        f.text(145, y, row[0], "ink", 15, bold=True)
        f.text(250, y, row[1], "ink", 13.5, "start")
        y += 40
    f.line(26, 30, 26, 340, "ink", 1.8, arrow=True)
    f.text(60, 374, "from top to bottom the terms fall more and more slowly", "ink", 13, "start")
    return f


@figure("tc-swing")
def _():
    f = Fig(680, 300, "The first fourteen partial sums of 1 minus 1 over root 2 plus 1 over root 3 and so on. They jump from above a dashed line at 0.605 to below it and back, and the jumps get shorter. Between the ninth and tenth a cross marks the middle, very close to the dashed line.")
    ax = _panel(f, (46, 24, 520, 226), (0, 14.8), (0, 1.12), (99, 0.2), range(1, 15), (0, 0.2, 0.4, 0.6, 0.8, 1))
    sums = _sums([(-1) ** (k + 1) / math.sqrt(k) for k in range(1, 15)])
    ax.seg(0, 0.6049, 14.8, 0.6049, "done", 2, dash=True)
    f.poly([(ax.X(k + 1), ax.Y(s)) for k, s in enumerate(sums)], "muted", None, 1.6)
    for k, s in enumerate(sums):
        ax.dot(k + 1, s, "compare" if k % 2 == 0 else "active")
    ax.label(14.8, 0.6049, "the sum", "done", 13.5, "start", dx=8, bold=True)
    ax.label(3, sums[2], "after a plus: too high", "compare", 13.5, "start", dx=10, dy=-10, bold=True)
    ax.label(4, sums[3], "after a minus: too low", "active", 13.5, "start", dx=6, dy=20, bold=True)
    mx, my = 9.5, (sums[8] + sums[9]) / 2
    ax.seg(mx - 0.16, my - 0.035, mx + 0.16, my + 0.035, "warn", 3)
    ax.seg(mx - 0.16, my + 0.035, mx + 0.16, my - 0.035, "warn", 3)
    ax.label(11, 1.06, "the middle of two neighbours", "warn", 13.5, bold=True)
    ax.seg(10.1, 1.01, 9.56, 0.67, "warn", 1.6, arrow=True)
    ax.label(7.4, 0, "number of terms", "ink", 13, dy=34)
    return f


@figure("tc-order")
def _():
    f = Fig(700, 452, "Five questions in boxes, one below the other, each with an exit to the right. Terms go to 0? If no: no sum. Signs mixed? If yes: sizes first, then alternating or bounded signs. Factorial or n in an exponent? If yes: ratio. Powers, roots, logarithms? If yes: compare with 1 over n to the p. On the border p = 1? Then blocks that double, or an area.")
    rows = [("Do the terms go to 0?", "no", "no sum, done", "warn"), ("Are the signs mixed?", "yes", "sizes first, then Step 6 or 7", "compare"), ("A factorial, or n in an exponent?", "yes", "take the ratio", "active"), ("Powers, roots, logs, small angles?", "yes", "compare with 1/nᵖ", "active"), ("On the border p = 1?", "yes", "blocks that double, or an area", "active")]
    for k, (ask, word, to, colour) in enumerate(rows):
        y = 40 + k * 90
        f.rect(24, y - 24, 280, 48, "ink", None, 1.8, r=8)
        f.text(164, y, ask, "ink", 14, bold=True)
        f.line(304, y, 404, y, colour, 2, arrow=True)
        f.text(350, y - 13, word, colour, 13.5, bold=True)
        f.rect(408, y - 24, 268, 48, colour, colour, 1.6, r=8)
        f.text(542, y, to, "ink", 14, bold=True)
        if k < 4:
            f.line(164, y + 24, 164, y + 63, "ink", 2, arrow=True)
            f.text(176, y + 42, "yes" if k == 0 else "no", "ink", 13, "start")
    return f


@figure("tc-fund")
def _():
    f = Fig(680, 310, "Bars for the years 1 to 200: today's money for each year of the bridge. They rise to about 3,750 euros in the years 25 and 26, then fall. The part after year 100 is small and marked in another colour.")
    ax = _panel(f, (62, 24, 590, 226), (0, 201), (0, 4300), (50, 1000), (1, 25, 50, 100, 150, 200), (0, 1000, 2000, 3000, 4000), fy=_thousands)
    need = lambda n: 400 * n / 1.04**n  # noqa: E731
    for a, b, colour in ((1, 100, "active"), (100, 200, "warn")):
        pts = [(a, 0)] + [(n, need(n)) for n in range(a, b + 1)] + [(b, 0)]
        ax.area(pts, colour)
        f.poly([(ax.X(x), ax.Y(y)) for x, y in pts[1:-1]], colour, None, 2.2)
    ax.seg(25, 0, 25, need(25), "ink", 1.4, dash=True)
    ax.label(28, 3900, "the dearest years: 25 and 26", "ink", 13.5, "start", dy=-4)
    ax.label(62, 1100, "years 1 to 100: 235,052", "ink", 13.5, bold=True)
    ax.label(128, 1100, "all years after 100: 24,948", "warn", 13.5, "start", dx=-20, bold=True)
    ax.label(100, 0, "year", "ink", 13, dy=36)
    ax.label(0, 4300, "euros of today", "ink", 13, "start", dx=10, dy=-10)
    return f


@figure("tc-zones")
def _():
    f = Fig(720, 310, "Left: a disc divided into eight rings of equal area, every second one shaded. Right: bars for the strengths of the rings, the first up, the second down, the third up and so on, each a little shorter. A dashed line at half the height of the first bar.")
    cx, cy, unit = 150, 156, 47
    for n in range(1, 9):
        rim = [[(cx + unit * math.sqrt(m) * math.cos(math.radians(t)), cy + unit * math.sqrt(m) * math.sin(math.radians(t))) for t in range(0, 361, 4)] for m in (n, n - 1)]
        f.poly(rim[0] + rim[1][::-1], "muted" if n % 2 == 0 else "active", "muted" if n % 2 == 0 else "active", 0, closed=True)
    for n in range(1, 9):
        f.circle(cx, cy, unit * math.sqrt(n), "ink", None, 1.2)
    f.text(cx, cy, "1", "ink", 14, bold=True)
    for n in (3, 5):
        f.text(cx, cy - unit * (math.sqrt(n) + math.sqrt(n - 1)) / 2, n, "ink", 11 if n == 5 else 12.5)
    ax = _panel(f, (356, 26, 336, 236), (0.2, 14.8), (-1.15, 1.15), (99, 0.5), (), (-1, -0.5, 0, 0.5, 1))
    for n in range(1, 15):
        z = 200 / (200 + n)
        _column(ax, n - 0.36, n + 0.36, z if n % 2 else -z, "active" if n % 2 else "muted")
        ax.label(n, 0, n, "ink", 11, dy=12 if n % 2 else -10)
    ax.seg(0.2, 0.49875, 14.8, 0.49875, "warn", 2.4, dash=True)
    ax.label(7.5, 1.15, "worth of all rings together: dashed line", "warn", 13, dy=-12, bold=True)
    ax.label(7.5, -1.15, "number of the ring", "ink", 13, dy=22)
    return f


@figure("tc-tunnel")
def _():
    f = Fig(720, 320, "Left: dots for the ratios of the first eleven days climb from 0.857 towards 1. A dashed level line at 0.886 is the mean the engineer used. Right: two curves of the total water over 60 days. They run together for about eight days. Then the expected one levels off below 4,400, while the true one goes on, crosses the basin line at 4,500 on day 20 and is at about 7,400 on day 60.")
    ax = _panel(f, (56, 40, 250, 220), (0, 11.6), (0.8, 1.02), (99, 0.05), (1, 3, 5, 7, 9, 11), (0.8, 0.85, 0.9, 0.95, 1))
    ax.seg(0, 1, 11.6, 1, "ink", 1.6)
    ax.seg(0, 0.886, 11.6, 0.886, "warn", 2, dash=True)
    for n in range(1, 12):
        ax.dot(n, (n + 5) / (n + 6), "active", hollow=n > 5)
    ax.label(11.4, 0.886, "the engineer's 0.886", "warn", 13, "end", dy=15, bold=True)
    ax.label(1.2, 0.95, "the true ratios", "active", 13, "start", dy=-4, bold=True)
    ax.label(5.8, 0.8, "from day n to the next", "ink", 13, dy=34)
    f.text(181, 22, "the factor from day to day", "ink", 14, bold=True)
    ax = _panel(f, (394, 40, 296, 220), (0, 60), (0, 8000), (10, 2000), (0, 20, 40, 60), (0, 2000, 4000, 6000, 8000), fy=_thousands)
    ax.seg(0, 4500, 60, 4500, "ink", 1.8, dash=True)
    real, hoped = _sums([3000 / (n + 5) for n in range(1, 61)]), _sums([500 * 0.886 ** (n - 1) for n in range(1, 61)])
    for vals, colour in ((hoped, "warn"), (real, "active")):
        f.poly([(ax.X(0), ax.Y(0))] + [(ax.X(k + 1), ax.Y(v)) for k, v in enumerate(vals)], colour, None, 2.6)
    ax.dot(20, real[19], "active")
    ax.label(1.5, 4500, "the basin", "ink", 13, "start", dy=-10)
    ax.label(59, 4386, "expected", "warn", 13.5, "end", dy=22, bold=True)
    ax.label(34, 6900, "what came", "active", 13.5, "end", bold=True)
    ax.label(30, 0, "day", "ink", 13, dy=34)
    f.text(542, 22, "cubic metres in all", "ink", 14, bold=True)
    return f


@figure("tc-read")
def _():
    f = Fig(720, 320, "Left: ratios of four series for n from 1 to 40. A falls from 1 to about a half. B rises from 0.71 to nearly 1. C rises from 0.33 to 0.95. D rises from 0.53, crosses 1 at n = 20 and reaches 1.02. Right: n times one minus the ratio for two of them. B goes level at one half, C climbs towards 2.")
    ax = _panel(f, (52, 40, 330, 226), (0, 41.5), (0.3, 1.08), (10, 0.1), (1, 10, 20, 30, 40), (0.4, 0.6, 0.8, 1))
    ax.seg(0, 1, 41.5, 1, "ink", 1.6)
    ratios = {"A": (lambda n: (n + 1) / (2 * n), "done"), "B": (lambda n: math.sqrt(n / (n + 1)), "compare"), "C": (lambda n: n / (n + 2), "active"), "D": (lambda n: 1.05 * n / (n + 1), "warn")}
    for name, (fn, colour) in ratios.items():
        for n in range(1, 41):
            f.dot(ax.X(n), ax.Y(fn(n)), colour, 2.6)
    for name, x, y in (("A", 14, 0.49), ("B", 5, 0.965), ("C", 9.5, 0.75), ("D", 37, 1.055)):
        ax.label(x, y, name, ratios[name][1], 16, bold=True)
    ax.label(20.5, 0.3, "n", "ink", 13, dy=34)
    f.text(217, 22, "ratio of neighbours", "ink", 14, bold=True)
    ax = _panel(f, (456, 40, 236, 226), (0, 41.5), (0, 2.3), (10, 0.5), (1, 10, 20, 30, 40), (0, 0.5, 1, 1.5, 2))
    for name in "BC":
        fn, colour = ratios[name]
        for n in range(1, 41):
            f.dot(ax.X(n), ax.Y(n * (1 - fn(n))), colour, 2.6)
    ax.seg(0, 1, 41.5, 1, "ink", 1.6, dash=True)
    ax.label(20, 0.5, "B", "compare", 16, dy=-16, bold=True)
    ax.label(20, 1.82, "C", "active", 16, dy=-18, bold=True)
    ax.label(20.5, 0, "n", "ink", 13, dy=34)
    f.text(574, 22, "n(1 − ratio)", "ink", 14, bold=True)
    return f


@figure("tc-fours")
def _():
    f = Fig(620, 330, "A square of ten by ten cells with the numbers 0 to 99. The row of the forties and the column of the numbers that end in 4 are shaded. 81 cells are left. Beside it: after 2 digits 81 of 100 are left, after 3 digits 729 of 1,000, after 10 digits 35 of 100, after 100 digits 1 of 38,000.")
    s = 30
    for v in range(100):
        a, b = divmod(v, 10)
        x, y = 14 + b * s, 14 + a * s
        gone = 4 in (a, b)
        f.rect(x, y, s, s, "muted", "warn" if gone else None, 0.8)
        f.text(x + s / 2, y + s / 2, v, "muted" if gone else "ink", 11.5)
    f.text(346, 42, "What is left", "ink", 15, "start", bold=True)
    for k, (digits, left) in enumerate((("2 digits", "81 %"), ("3 digits", "73 %"), ("10 digits", "35 %"), ("20 digits", "12 %"), ("100 digits", "0.003 %"))):
        y = 82 + k * 34
        f.text(346, y, digits, "ink", 14, "start")
        f.text(560, y, left, "active", 14.5, "end", bold=True)
    f.text(346, 270, "each further digit", "ink", 13.5, "start")
    f.text(346, 292, "takes a tenth of the rest", "ink", 13.5, "start")
    return f


@figure("tc-octaves")
def _():
    f = Fig(720, 300, "Three panels with ten bars each. For r = 1 the bars grow, and the last one holds half of all. For r = 2 the bars all lie between 9 and 13 per cent. For r = 3 the first bar holds 61 per cent, the second 22, and the rest is tiny.")
    for i, (r, colour, word) in enumerate(((1, "compare", "nearly all live far away"), (2, "active", "every distance is served"), (3, "warn", "nearly all live next door"))):
        ax = _panel(f, (44 + i * 232, 44, 196, 180), (-0.6, 9.6), (0, 68), (99, 20), (0, 3, 6, 9), (0, 20, 40, 60), fx=lambda k: _thousands(2**k))
        w = [sum(j ** (1 - r) for j in range(2**k, 2 ** (k + 1))) for k in range(10)]
        for k in range(10):
            _column(ax, k - 0.38, k + 0.38, 100 * w[k] / sum(w), colour)
        f.text(ax.x + 98, 26, f"r = {r}", colour, 15, bold=True)
        f.text(ax.x + 98, 254, "distance, from …", "ink", 12)
        f.text(ax.x + 98, 280, word, colour, 13, bold=True)
    f.text(20, 26, "%", "muted", 12)
    return f


# -- 11.3 power series ----------------------------------------------------------


def _ps(coeffs, x):
    """The value of a polynomial, given by its list of coefficients."""
    v = 0.0
    for c in reversed(coeffs):
        v = v * x + c
    return v


def _root1103(n):
    """The first n coefficients of the root of 1 + x."""
    c = [1.0]
    for k in range(n - 1):
        c.append(c[-1] * (0.5 - k) / (k + 1))
    return c


@figure("ps-line")
def _():
    f = Fig(660, 170, "A number line with a thick stretch from minus R to R around 0. Inside it says converges, outside on both sides it says diverges. At the two ends stand question marks.")
    y, x0, r = 92, 330, 170
    f.line(24, y, 636, y, "ink", 1.6)
    f.line(24, y, x0 - r, y, "warn", 5)
    f.line(x0 + r, y, 636, y, "warn", 5)
    f.line(x0 - r, y, x0 + r, y, "active", 9)
    f.dot(x0, y, "ink", 5)
    for s, word in ((-1, "−R"), (1, "R")):
        f.hollow(x0 + s * r, y, "ink", 8)
        f.text(x0 + s * r, y + 34, word, "ink", 16, bold=True)
        f.text(x0 + s * r, y - 30, "test this end", "ink", 13)
        f.text(x0 + s * (r + 76), y - 26 if False else y + 34, "diverges", "warn", 14.5, bold=True)
    f.text(x0, y + 34, "0", "ink", 16)
    f.text(x0, y - 24, "converges", "active", 14.5, bold=True)
    f.line(x0 + 6, y + 56, x0 + r - 4, y + 56, "muted", 1.3, arrow=True)
    f.line(x0 - 6, y + 56, x0 - r + 4, y + 56, "muted", 1.3, arrow=True)
    f.text(x0, y + 70, "the same length on both sides", "muted", 12.5)
    return f


@figure("ps-disc")
def _():
    f = Fig(720, 330, "Left: the gentle hill of 1 over 1 plus x squared from minus 2 to 2. Partial sums with 6 and 7 terms lie on it between minus 1 and 1, and shoot up and down outside. Right: the plane of complex numbers with a shaded disc of radius 1 around 0. The points i and minus i sit on its rim.")
    ax = _panel(f, (34, 40, 330, 230), (-2.1, 2.1), (-0.55, 1.75), (0.5, 0.5), (-2, -1, 1, 2), (0.5, 1, 1.5))
    for x in (-1, 1):
        ax.seg(x, -0.55, x, 1.75, "muted", 1.5, dash=True)
    ax.plot(lambda x: 1 / (1 + x * x), "path", 3)
    for k, colour in ((6, "warn"), (7, "active")):
        ax.plot(lambda x, k=k: sum((-x * x) ** j for j in range(k)), colour, 1.8, samples=900)
    ax.label(1.18, 1.52, "7 terms", "active", 13, "start", bold=True)
    ax.label(1.18, -0.36, "6 terms", "warn", 13, "start", bold=True)
    ax.label(1.45, 0.32, "the function", "path", 13, "start", dx=-8, dy=-20, bold=True)
    cx, cy, u = 560, 155, 78
    f.circle(cx, cy, u, "active", "active", 2)
    f.line(cx - 140, cy, cx + 146, cy, "ink", 1.5, arrow=True)
    f.line(cx, cy + 136, cx, cy - 138, "ink", 1.5, arrow=True)
    for s, word in ((-1, "i"), (1, "−i")):
        f.dot(cx, cy + s * u, "warn", 7)
        f.text(cx + 16, cy + s * (u + 14), word, "warn", 17, "start", bold=True)
    for s, word in ((-1, "−1"), (1, "1")):
        f.dot(cx + s * u, cy, "ink", 4)
        f.text(cx + s * (u + 14), cy + 16, word, "ink", 14)
    f.text(cx, cy + 22, "converges here", "ink", 13, bold=True)
    f.text(cx - 80, cy - u - 26, "bad place", "warn", 13, bold=True)
    f.text(cx - 80, cy + u + 26, "bad place", "warn", 13, bold=True)
    f.text(199, 312, "on the line", "ink", 14)
    f.text(cx, 312, "in the plane", "ink", 14)
    return f


@figure("ps-family")
def _():
    f = Fig(720, 340, "A family tree. In the middle stands 1 over 1 minus x with the list 1, 1, 1, 1. Arrows lead to 1 over 1 plus x by putting in minus x, to 1 over 1 plus x squared by putting in minus x squared, and to 1 over 1 minus x, squared, by differentiating. From these, integrating leads to the logarithm and to the arctangent, and multiplying by x and differentiating again leads to the squares.")

    def box(x, y, head, row, colour, w=196):
        f.rect(x - w / 2, y - 29, w, 58, colour, None, 2, r=8)
        f.text(x, y - 11, head, colour, 15, bold=True)
        f.text(x, y + 13, row, "ink", 13)

    top, mid, low = 50, 170, 290
    box(120, mid, "1/(1 − x)", "1 + x + x² + x³ + …", "active", 188)
    box(400, top, "1/(1 + x)", "1 − x + x² − x³ + …", "path")
    box(400, mid, "1/(1 + x²)", "1 − x² + x⁴ − x⁶ + …", "path")
    box(400, low, "1/(1 − x)²", "1 + 2x + 3x² + 4x³ + …", "path")
    box(622, top, "ln(1 + x)", "x − x²/2 + x³/3 − …", "compare", 172)
    box(622, mid, "arctan x", "x − x³/3 + x⁵/5 − …", "compare", 172)
    box(622, low, "x(1 + x)/(1 − x)³", "x + 4x² + 9x³ + …", "compare", 172)
    f.line(216, mid - 24, 298, top + 10, "ink", 1.6, arrow=True)
    f.line(216, mid, 298, mid, "ink", 1.6, arrow=True)
    f.line(216, mid + 24, 298, low - 10, "ink", 1.6, arrow=True)
    f.text(236, 88, "put in −x", "ink", 13)
    f.text(257, mid - 14, "put in −x²", "ink", 13)
    f.text(222, 254, "differentiate", "ink", 13)
    for y in (top, mid, low):
        f.line(500, y, 533, y, "ink", 1.6, arrow=True)
    f.text(517, top - 42 + 6, "integrate", "ink", 12.5)
    f.text(517, mid - 42 + 6, "integrate", "ink", 12.5)
    f.text(517, low - 42 + 6, "· x, differentiate, · x", "ink", 12.5)
    return f


@figure("ps-jump")
def _():
    f = Fig(660, 310, "Five curves over the stretch from 0 to 1. All start at 1 and end at 0 on the right. The more terms, the longer they stay near 1 and the more suddenly they fall. A dot marks 0 at x = 1, a hollow dot marks 1 at x = 1.")
    ax = _panel(f, (54, 26, 430, 230), (0, 1.0), (0, 1.12), (0.1, 0.25), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 0.5, 1))
    for k, colour in ((1, "muted"), (2, "muted"), (5, "compare"), (20, "path"), (100, "active")):
        ax.plot(lambda x, k=k: 1 - x**k, colour, 2.2, samples=1500)
    ax.label(0.42, 0.5, "n = 1", "ink", 13, "end", dx=-4, dy=6)
    ax.label(0.6, 0.6, "n = 2", "ink", 13, "end", dx=-2, dy=6)
    ax.label(0.73, 0.77, "n = 5", "compare", 13, "end", dx=-2, dy=6, bold=True)
    ax.dot(1, 1, "active", hollow=True)
    ax.dot(1, 0, "active")
    ax.label(1, 1, "all other x go to 1", "active", 13, "start", dx=12)
    ax.label(1, 0, "x = 1 stays at 0", "active", 13, "start", dx=16, dy=-14)
    ax.label(1, 0.5, "n = 20 and 100", "path", 13, "start", dx=10)
    ax.label(0.5, 0, "x", "ink", 14, dy=34)
    return f


@figure("ps-wire")
def _():
    f = Fig(700, 340, "Left: a vice holds a wire that rises, bends over to the right, and its tip points sideways. Right: curves for the angle over the distance from the top. The true curve starts at 1, sinks and crosses 0 at 1.986. The partial sums with 2, 3 and 4 terms leave it one after the other.")
    f.rect(52, 280, 60, 34, "ink", "muted", 1.6, r=3)
    f.line(30, 316, 250, 316, "ink", 1.6)
    # the shape of a wire of the scaled length 2.2: with this lean at the tip it stands straight in the clamp
    th, w, h, line = 1.587, 0.0, 2.2 / 1200, []
    for i in range(1200):
        w -= h * (i + 0.5) * h * math.sin(th)
        th += h * w
        line.append(th)
    x, y, pts = 82.0, 280.0, [(82.0, 280.0)]
    for i in range(1199, -1, -1):
        x, y = x + 118 * h * math.sin(line[i]), y - 118 * h * math.cos(line[i])
        if i % 20 == 0:
            pts.append((x, y))
    f.poly(pts, "active", None, 4)
    f.dot(*pts[-1], "active", 4)
    f.text(pts[-1][0], pts[-1][1] - 20, "x = 0, the top", "active", 13, bold=True)
    f.text(122, 298, "clamp: θ = 0", "ink", 13, "start")
    ax = _panel(f, (356, 30, 300, 240), (0, 2.6), (-0.6, 1.15), (0.5, 0.5), (0.5, 1, 1.5, 2, 2.5), (-0.5, 0.5, 1))
    c = [1, 0, 0, -1 / 6, 0, 0, 1 / 180, 0, 0, -1 / 12960, 0, 0, 1 / 1710720]
    for k, colour in ((3, "muted"), (6, "compare"), (9, "warn")):
        ax.plot(lambda t, k=k: _ps(c[: k + 1], t), colour, 1.8)
    ax.plot(lambda t: _ps(c, t), "active", 3)
    ax.dot(1.986, 0, "ink")
    ax.label(1.986, 0, "1.986", "ink", 14, "start", dx=6, dy=-14, bold=True)
    ax.label(2.05, -0.5, "2 terms", "muted", 13, "end", dx=-10)
    ax.label(2.6, 0.13, "3 terms", "compare", 13, "end", dy=-40, bold=True)
    ax.label(0.1, 0.34, "4 and 5 terms:", "active", 13, "start", bold=True)
    ax.label(0.1, 0.34, "one line up to here", "active", 13, "start", dy=17, bold=True)
    ax.label(1.3, -0.6, "t, distance from the top", "ink", 13, dy=34)
    ax.label(0, 1.15, "θ", "ink", 15, "start", dx=12, dy=-6)
    return f


@figure("ps-chance")
def _():
    f = Fig(600, 330, "The curve G(x) = 0.7x over 1 minus 0.3x from 0 to 1.2. A dot at x = 0.9 has the height 0.863. A dot at x = 1 has the height 1. A straight line touches the curve there with the slope 1.43.")
    ax = _panel(f, (54, 24, 430, 250), (0, 1.25), (0, 1.4), (0.25, 0.25), (0, 0.5, 1), (0, 0.5, 1))
    g = lambda x: 0.7 * x / (1 - 0.3 * x)  # noqa: E731
    ax.seg(0.9, 0, 0.9, g(0.9), "compare", 1.5, dash=True)
    ax.seg(0, g(0.9), 0.9, g(0.9), "compare", 1.5, dash=True)
    ax.seg(1, 0, 1, 1, "ink", 1.5, dash=True)
    ax.seg(0, 1, 1, 1, "ink", 1.5, dash=True)
    ax.plot(g, "active", 3)
    ax.seg(0.62, 1 - 0.38 * 1.4286, 1.24, 1 + 0.24 * 1.4286, "warn", 2)
    ax.dot(0.9, g(0.9), "compare")
    ax.dot(1, 1, "ink")
    ax.label(0.9, 0, "0.9", "compare", 13, dy=14, dx=-4, bold=True)
    ax.label(0.03, 1, "1: all chances together", "ink", 13, "start", dy=-11)
    ax.label(0.03, g(0.9), "0.863: whole berries", "compare", 13, "start", dy=14, bold=True)
    ax.label(1.24, 1.343, "slope 1.43:", "warn", 13, "start", dx=8, dy=-6, bold=True)
    ax.label(1.24, 1.343, "the mean", "warn", 13, "start", dx=8, dy=12, bold=True)
    ax.label(0.42, g(0.42), "G(x)", "active", 14, "end", dx=-6, dy=-12, bold=True)
    ax.label(0.625, 0, "x", "ink", 14, dy=34)
    return f


@figure("ps-altimeter")
def _():
    f = Fig(680, 350, "Shown height against true height, from 0 to 8,000 metres. The true line is straight. The curves for 4, 6 and 8 terms leave it at about 4,000 to 5,000 metres, turn at the dashed line and fall. The one for 8 terms falls fastest. A dashed line stands at 5,545 metres.")
    ax = _panel(f, (64, 24, 520, 268), (0, 9), (-4, 9.5), (1, 2), (0, 2, 4, 6, 8), (-4, -2, 2, 4, 6, 8), fx=lambda v: _thousands(1000 * v), fy=lambda v: _thousands(1000 * v))
    ax.seg(5.545, -4, 5.545, 9.5, "ink", 1.8, dash=True)
    ax.label(5.545, 9.5, "p₀/p = 2: the border", "ink", 13, "end", dx=-8, dy=8)
    for k, colour in ((4, "compare"), (6, "warn"), (8, "active")):
        ax.plot(lambda h, k=k: 8 * sum((-1) ** (j + 1) * (math.exp(h / 8) - 1) ** j / j for j in range(1, k + 1)), colour, 2.3, samples=900)
    ax.plot(lambda h: h, "path", 3)
    ax.label(8.5, 8.5, "true", "path", 13.5, "end", dx=-14, dy=-4, bold=True)
    ax.seg(9, 3.2, 7.12, 2.64, "compare", 1)
    ax.seg(9, 1.4, 7.12, 0.74, "warn", 1)
    ax.label(9, 3.2, "4 terms", "compare", 13.5, "start", dx=6, dy=0, bold=True)
    ax.label(9, 1.4, "6 terms", "warn", 13.5, "start", dx=6, bold=True)
    ax.label(7.05, -1.9, "8 terms", "active", 13.5, "end", dx=-8, bold=True)
    ax.label(4.5, -4, "true height in metres", "ink", 13, dy=36)
    ax.label(0, 9.5, "the watch shows", "ink", 13, "start", dx=10, dy=-8)
    return f


@figure("ps-read")
def _():
    f = Fig(720, 542, "Four pictures. A: a hill, the dashed curves leave it at minus 1 and 1. B: a curve that rises to the right, the dashed curves leave it at about minus 2 and 2. C: a falling curve, the longer dashed curve lies on it in the whole picture. D: a curve that falls steeply near minus 1 and rises slowly to the right, the dashed curves leave it at 1.")
    log = [0.0] + [(-1) ** (k + 1) / k for k in range(1, 40)]
    exp = [(-1) ** k / math.factorial(k) for k in range(30)]
    hill = [0.0 if k % 2 else (-1) ** (k // 2) for k in range(60)]
    for i, (name, fn, c, short, long, yr) in enumerate((("A", lambda x: 1 / (1 + x * x), hill, 5, 31, (-0.6, 1.9)), ("B", lambda x: 1 / (2 - x) if x < 1.96 else None, [0.5 ** (k + 1) for k in range(40)], 3, 16, (-0.6, 2.6)), ("C", lambda x: math.exp(-x), exp, 3, 14, (-2.4, 8)), ("D", lambda x: math.log(1 + x) if x > -0.99 else None, log, 4, 16, (-3, 2.2)))):
        ax = _panel(f, (34 + 362 * (i % 2), 38 + 260 * (i // 2), 306, 190), (-2.6, 2.6), yr, (1, 1 if i < 2 else 2), (-2, -1, 1, 2), ())
        ax.plot(fn, "path", 3.4, samples=900)
        ax.plot(lambda x, c=c, k=short: _ps(c[:k], x), "compare", 1.9, dash=True, samples=900)
        ax.plot(lambda x, c=c, k=long: _ps(c[:k], x), "active", 1.9, dash=True, samples=1500)
        f.text(ax.x + 10, ax.y - 14, name, "ink", 17, bold=True)
    f.line(170, 532, 214, 532, "path", 3.4)
    f.text(222, 532, "function", "ink", 13, "start")
    f.line(300, 532, 344, 532, "compare", 1.9, True)
    f.text(352, 532, "few terms", "ink", 13, "start")
    f.line(440, 532, 484, 532, "active", 1.9, True)
    f.text(492, 532, "many terms", "ink", 13, "start")
    return f


@figure("ps-well")
def _():
    f = Fig(720, 310, "Two pictures of the same sinking water level. Left, with an ordinary time axis up to 100 days, the curve drops fast at first and then seems to level off. Right, with a logarithmic time axis from 0.1 to 1,000 days, it is a straight line that falls by 0.366 metres per factor of 10.")

    def sunk(days):
        u = 1e4 * 0.0002 / (4 * 0.005 * 86400 * days)
        return -(0.01 / (4 * math.pi * 0.005)) * (-0.5772157 - math.log(u) + sum((-1) ** (k + 1) * u**k / (k * math.factorial(k)) for k in range(1, 15)))

    ax = _panel(f, (56, 34, 270, 212), (0, 105), (-2.3, 0), (25, 0.5), (0, 25, 50, 75, 100), (0, -0.5, -1, -1.5, -2))
    ax.plot(lambda d: sunk(d) if d > 0.05 else None, "path", 3, samples=1500)
    ax.label(52, -2.3, "days", "ink", 13, dy=34)
    ax.label(100, -1.2, "at rest?", "path", 14, "end", bold=True)
    ax = _panel(f, (408, 34, 280, 212), (-1, 3.05), (-2.3, 0), (1, 0.5), (-1, 0, 1, 2, 3), (0, -0.5, -1, -1.5, -2), fx=lambda v: {-1: "0.1", 0: "1", 1: "10", 2: "100", 3: "1,000"}[v])
    ax.plot(lambda t: sunk(10**t), "active", 3)
    for k in (0, 1, 2):
        ax.dot(k, sunk(10**k), "ink")
        if k < 2:
            ax.seg(k, sunk(10**k), k + 1, sunk(10**k), "muted", 1.5)
            ax.seg(k + 1, sunk(10**k), k + 1, sunk(10 ** (k + 1)), "warn", 2.4)
            ax.label(k + 1, (sunk(10**k) + sunk(10 ** (k + 1))) / 2, "0.366", "warn", 13, "start", dx=8, bold=True)
    ax.label(1, -2.3, "days, each step 10 times", "ink", 13, dy=34)
    for x in (56, 408):
        f.text(x, 14, "sunk, in metres", "ink", 13, "start")
    return f


@figure("ps-hands")
def _():
    f = Fig(720, 170, "Five circles with six dots each. In every circle three lines join the dots in pairs, and no two lines cross. In two circles all pairs are neighbours. In three circles two parallel short lines lie beside one line through the middle.")
    pairs = (((0, 1), (2, 3), (4, 5)), ((1, 2), (3, 4), (5, 0)), ((0, 3), (1, 2), (4, 5)), ((1, 4), (2, 3), (5, 0)), ((2, 5), (3, 4), (0, 1)))
    for i, ways in enumerate(pairs):
        cx, cy, r = 76 + 142 * i, 84, 48
        at = [(cx + r * math.cos(math.radians(90 + 60 * k)), cy - r * math.sin(math.radians(90 + 60 * k))) for k in range(6)]
        f.circle(cx, cy, r, "muted", None, 1.4)
        for a, b in ways:
            f.line(*at[a], *at[b], "active", 3.2)
        for k, (x, y) in enumerate(at):
            f.dot(x, y, "warn" if k == 0 else "ink", 6)
    f.text(360, 160, "the fixed person is the topmost dot in each circle", "muted", 12.5)
    return f


_NEWMAN1103 = (0.150 / 2.296, 0.726 / 2.296, 0.714 / 2.296, 0.436 / 2.296, 0.270 / 2.296)


@figure("ps-cut")
def _():
    f = Fig(720, 340, "Two squares with a diagonal. Left: a curve that starts at 0.07 lies below the diagonal from 0.10 on and meets it again at 1. A staircase from 0 climbs between the curve and the diagonal and ends at 0.10. Right: a curve that starts at 0.42 stays above the diagonal and meets it only at 1. The staircase climbs to 1.")
    for x0, t, word in ((44, 1.0, "every contact passes it on"), (404, 0.4, "4 of 10 contacts pass it on")):
        ax = _panel(f, (x0, 36, 262, 236), (0, 1.0), (0, 1.0), (0.2, 0.2), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 0.2, 0.4, 0.6, 0.8, 1))
        fn = lambda x, t=t: _ps(_NEWMAN1103, 1 - t + t * x)  # noqa: E731
        ax.seg(0, 0, 1, 1, "ink", 1.6)
        ax.plot(fn, "active", 3)
        u = 0.0
        for _ in range(60):
            v = fn(u)
            ax.seg(u, u, u, v, "warn", 1.8)
            ax.seg(u, v, v, v, "warn", 1.8)
            u = v
        ax.dot(u if t == 1 else 1, u if t == 1 else 1, "warn")
        if t == 1:
            ax.label(0.1, 0.1, "u = 0.10", "warn", 14, "start", dx=12, dy=12, bold=True)
            ax.label(0.62, 0.33, "G₁(u)", "active", 14, "start", dx=6, dy=2, bold=True)
        else:
            ax.label(1, 1, "u = 1", "warn", 14, "end", dx=-10, dy=-10, bold=True)
            ax.label(0.1, 0.62, "with t = 0.4", "active", 14, "start", dy=-30, bold=True)
        f.text(x0 + 131, 312, word, "ink", 13.5)
    return f


@figure("ps-share")
def _():
    f = Fig(620, 310, "The share of people that a rumour can reach, over the chance t. It is 0 up to t = 0.506, then it climbs steeply, to 0.40 at 0.6, 0.77 at 0.8 and 0.895 at 1.")
    ax = _panel(f, (56, 24, 500, 226), (0, 1.0), (0, 1.0), (0.1, 0.2), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 0.2, 0.4, 0.6, 0.8, 1))
    people = (0.086, 0.150, 0.363, 0.238, 0.109, 0.054)

    def share(t):
        if t <= 0.5055:
            return 0.0
        u = 0.0
        for _ in range(4000):
            u = _ps(_NEWMAN1103, 1 - t + t * u)
        return 1 - _ps(people, 1 - t + t * u)

    pts = [(0.0, 0.0), (0.5055, 0.0)] + [(0.5055 + k * 0.4945 / 60, share(0.5055 + k * 0.4945 / 60)) for k in range(1, 61)]
    f.poly([(ax.X(a), ax.Y(b)) for a, b in pts], "active", None, 3)
    for t, word in ((0.6, "0.40"), (0.8, "0.77"), (1.0, "0.895")):
        ax.dot(t, share(t), "active")
        ax.label(t, share(t), word, "active", 13.5, "start" if t < 0.9 else "end", dx=10 if t < 0.9 else -4, dy=10 if t < 0.9 else -16, bold=True)
    ax.dot(0.5055, 0, "warn")
    ax.label(0.5055, 0, "border 0.506", "warn", 13.5, "end", dx=-8, dy=-16, bold=True)
    ax.label(0.5, 0, "t, the chance that a contact passes it on", "ink", 13, dy=36)
    return f


# -- 11.4 taylor polynomials ----------------------------------------------------


@figure("ty-car")
def _():
    f = Fig(660, 372, "Seen from above. The true car goes round a circle to the left, with dots one second apart. Ann's car stands at the start. Ben's goes straight ahead. Cem's bends up on a parabola and gets too far to the right. Dee's stays close to the true way for two seconds and then turns away above it.")
    ax = Axes(f, (30, 22, 390, 330), (-8, 109), (-9, 90), grid=(10, 10), ticks=(10, 10), xname="", yname="", tick_labels=False)
    ways = (
        (lambda t: (30 * t, 0), "compare", 2.4),
        (lambda t: (30 * t, 9 * t * t), "new", 2.4),
        (lambda t: (30 * t - 1.8 * t**3, 9 * t * t), "warn", 2.4),
        (lambda t: (50 * math.sin(0.6 * t), 50 - 50 * math.cos(0.6 * t)), "path", 4),
    )
    for way, colour, width in ways:
        pts = [way(k / 40) for k in range(121)]
        f.poly([(ax.X(x), ax.Y(y)) for x, y in pts], colour, None, width)
        for t in (1, 2, 3):
            ax.dot(*way(t), colour)
    ax.dot(0, 0, "ink")
    ax.label(0, 0, "last message", "ink", 13, "start", dx=8, dy=20)
    ax.label(50, 0, "Ben: place and speed", "compare", 13.5, "start", dx=6, dy=-12, bold=True)
    ax.label(90, 81, "Cem: + acceleration", "new", 13.5, "start", dx=12, bold=True)
    ax.label(41.4, 81, "Dee: + its change", "warn", 13.5, "end", dx=-10, dy=-4, bold=True)
    ax.label(48.7, 61.4, "the true car", "path", 13.5, "end", dx=-12, dy=2, bold=True)
    f.text(444, 296, "Ann's car stays", "ink", 13.5, "start", bold=True)
    f.text(444, 314, "at the first dot.", "ink", 13.5, "start", bold=True)
    f.text(444, 336, "One square is 10 m.", "muted", 12.5, "start")
    return f


@figure("ty-touch")
def _():
    f = Fig(680, 340, "A wavy rising curve with a marked point. A flat line, a tangent, a parabola that opens downwards and a cubic curve all touch it there. The cubic follows it farthest on both sides.")
    ax = _panel(f, (40, 22, 500, 284), (-2.6, 5.4), (-2.6, 3.1), (1, 1), (-2, -1, 0, 1, 2, 3, 4, 5), (-2, -1, 1, 2, 3))
    a = 0.8
    c = [math.sin(a) + a / 4, math.cos(a) + 0.25, -math.sin(a) / 2, -math.cos(a) / 6]
    for k, colour in ((0, "muted"), (1, "compare"), (2, "new"), (3, "warn")):
        ax.plot(lambda x, k=k: _ps(c[: k + 1], x - a), colour, 2.2, samples=900)
    ax.plot(lambda x: math.sin(x) + x / 4, "path", 4)
    ax.dot(a, c[0], "ink")
    ax.label(5.4, c[0], "P₀", "ink", 15, "start", dx=8, dy=-10, bold=True)
    ax.label(3.0, 3.1, "P₁", "compare", 15, "end", dx=-20, dy=12, bold=True)
    ax.label(4.4, -2.6, "P₂", "new", 15, "start", dx=2, dy=-22, bold=True)
    ax.label(3.62, -2.6, "P₃", "warn", 15, "end", dx=-10, dy=-22, bold=True)
    ax.label(5.4, math.sin(5.4) + 1.35, "the curve", "path", 14, "start", dx=8, bold=True)
    return f


@figure("ty-order")
def _():
    f = Fig(680, 380, "Four nearly straight lines on two logarithmic scales. At h = 0.01 the misses are about one hundredth, five hundred-thousandths, two ten-millionths and four ten-billionths. At h = 1 they lie between 1.7 and 0.05.")
    ax = _panel(f, (84, 20, 440, 308), (-2, 0.2), (-10, 1), (1, 2), (-2, -1, 0), (-10, -8, -6, -4, -2, 0), fx=lambda v: {-2: "0.01", -1: "0.1", 0: "1"}[v], fy=lambda v: {0: "1", -2: "0.01", -4: "0.0001", -6: "10⁻⁶", -8: "10⁻⁸", -10: "10⁻¹⁰"}[v])

    def rest(h, n):
        return sum(h**k / math.factorial(k) for k in range(n + 1, n + 24))

    for n, colour in ((0, "muted"), (1, "compare"), (2, "new"), (3, "warn")):
        ax.plot(lambda u, n=n: math.log10(rest(10**u, n)), colour, 2.8)
        ax.dot(-2, math.log10(rest(0.01, n)), colour)
        ax.dot(-1, math.log10(rest(0.1, n)), colour)
        ax.dot(0, math.log10(rest(1, n)), colour)
    ax.seg(0, -10, 0, 1, "ink", 1.3, dash=True)
    for n, colour in ((0, "ink"), (1, "compare"), (2, "new"), (3, "warn")):
        ax.label(-1.86, math.log10(rest(10**-1.86, n)), f"order {n}", colour, 14, "start", dx=6, dy=17, bold=True)
    ax.label(-0.9, -10, "step h", "ink", 13.5, dy=36)
    ax.label(-2, 1, "miss", "ink", 13.5, "end", dx=-10, dy=2)
    return f


@figure("ty-flat")
def _():
    f = Fig(690, 246, "Three small pictures. In the first the curve has a hill at the middle, the first power is h squared with a minus. In the second it is flat for a moment and goes on rising, the first power is h cubed. In the third it has a broad valley, the first power is h to the fourth.")
    boxes = (
        (lambda h: -h * h + 0.35 * h**3, "path", "−h² first", "even, minus: a hill"),
        (lambda h: 1.1 * h**3 + 0.3 * h**4, "active", "h³ first", "odd: it goes on"),
        (lambda h: h**4 - 0.35 * h**5, "new", "h⁴ first", "even, plus: a valley"),
    )
    for i, (g, colour, top, foot) in enumerate(boxes):
        ax = Axes(f, (22 + 224 * i, 48, 196, 150), (-1.15, 1.15), (-1.2, 1.2), grid=(0.5, 0.5), ticks=(0.5, 0.5), xname="", yname="", tick_labels=False)
        ax.plot(g, colour, 3.4)
        ax.seg(-0.42, 0, 0.42, 0, "ink", 2)
        ax.dot(0, 0, "ink")
        f.text(120 + 224 * i, 18, top, colour, 15, bold=True)
        f.text(120 + 224 * i, 222, foot, "ink", 13.5)
    return f


@figure("ty-mirror")
def _():
    f = Fig(680, 330, "Difference in thousandths of a millimetre from the middle to the rim at 75 millimetres. The upper curve rises slowly and then steeply to 1.17. The lower curve sinks to minus 0.29 at 53 millimetres and comes back to 0 at the rim. A dashed line lies at minus 0.07.")
    ax = _panel(f, (56, 20, 440, 262), (0, 80), (-0.4, 1.3), (10, 0.2), (0, 20, 40, 60, 75), (-0.4, -0.2, 0.2, 0.4, 0.6, 0.8, 1, 1.2))
    ax.seg(0, -0.069, 80, -0.069, "ink", 1.8, dash=True)
    ax.plot(lambda r: 1.172 * (r / 75) ** 4, "compare", 3, domain=(0, 75))
    ax.plot(lambda r: 1.172 * ((r / 75) ** 4 - (r / 75) ** 2), "active", 3, domain=(0, 75))
    ax.dot(75, 1.172, "compare")
    ax.dot(53.03, -0.293, "active")
    ax.label(75, 1.172, "1.17", "compare", 14, "end", dx=-10, dy=-4, bold=True)
    ax.label(53, -0.293, "−0.29", "active", 14, dx=2, dy=-14, bold=True)
    ax.label(54, 0.45, "same focus", "compare", 13.5, "end", bold=True)
    ax.label(80, -0.28, "moved a little:", "active", 13.5, "start", dx=8, bold=True)
    ax.label(80, -0.28, "a quarter of it", "active", 13.5, "start", dx=8, dy=17, bold=True)
    ax.label(80, -0.069, "allowed: 0.07", "ink", 13.5, "start", dx=8)
    ax.label(40, -0.4, "distance from the middle in mm", "ink", 13, dy=34)
    return f


@figure("ty-siren")
def _():
    f = Fig(640, 318, "Three curves over b from 0 to 0.5, each with 1 + b taken away. The moving siren gives the highest curve, up to 0.5. Light gives half as much at small b. The moving listener gives 0.")
    ax = _panel(f, (56, 20, 400, 246), (0, 0.5), (-0.04, 0.5), (0.1, 0.1), (0, 0.1, 0.2, 0.3, 0.4, 0.5), (0, 0.1, 0.2, 0.3, 0.4, 0.5), fx=lambda v: show(v, 1), fy=lambda v: show(v, 1))
    ax.plot(lambda b: b * b / (1 - b), "warn", 3)
    ax.plot(lambda b: math.sqrt((1 + b) / (1 - b)) - 1 - b, "active", 3)
    ax.seg(0, 0, 0.5, 0, "compare", 3.4)
    ax.seg(0.0882, 0, 0.0882, 0.14, "ink", 1.5, dash=True)
    ax.label(0.0882, 0.14, "the ambulance", "ink", 13, dy=-10)
    ax.label(0.5, 0.49, "moving siren: b² + …", "warn", 13.5, "start", dx=8, bold=True)
    ax.label(0.5, 0.232, "light: b²/2 + …", "active", 13.5, "start", dx=8, bold=True)
    ax.label(0.5, 0, "moving listener: 0", "compare", 13.5, "start", dx=16, bold=True)
    ax.label(0.25, -0.04, "b, speed over speed of the waves", "ink", 13, dy=34)
    return f


@figure("ty-wind")
def _():
    f = Fig(660, 330, "Hours for the tour against the wind from minus 22 to 22 kilometres an hour. The true curve is a valley with its lowest point 3.2 at 0, and it rises steeply at the edges. The parabola of order 2 follows it up to about 10. The first order is a flat line at 3.2.")
    ax = _panel(f, (54, 22, 430, 256), (-22, 22), (0, 10.5), (5, 2), (-20, -10, 0, 10, 20), (0, 2, 4, 6, 8, 10))
    ax.plot(lambda w: 3.2, "compare", 2.6)
    ax.plot(lambda w: 3.2 * (1 + (w / 25) ** 2), "new", 2.6)
    ax.plot(lambda w: 3.2 / (1 - (w / 25) ** 2), "path", 3.6, samples=900)
    ax.dot(10, 3.8095, "ink")
    ax.label(10, 3.8095, "today: 3.81", "ink", 13.5, "end", dx=2, dy=-20, bold=True)
    ax.label(22, 9.6, "true", "path", 13.5, "start", dx=8, bold=True)
    ax.label(22, 5.68, "to second order", "new", 13.5, "start", dx=8, bold=True)
    ax.label(22, 3.2, "to first order", "compare", 13.5, "start", dx=8, bold=True)
    ax.label(0, 0, "wind on the way out, km/h", "ink", 13, dy=34)
    ax.label(0, 10.5, "hours", "ink", 13, "start", dx=12, dy=2)
    return f


@figure("ty-read")
def _():
    f = Fig(700, 316, "Two pictures with the same thick wavy curve. Left: a flat line B, a rising line D, a parabola A that opens downwards and a curve C that has a valley and a hill all touch it at one point. Right: P is a parabola in the valley, Q a rising line in the middle, R a parabola on the hill.")
    wave = lambda x: 1 + math.sin(x)  # noqa: E731
    left = _panel(f, (30, 20, 306, 250), (-3.3, 3.9), (-1.2, 3.4), (1, 1), (-3, -2, -1, 0, 1, 2, 3), (-1, 1, 2, 3))
    a = 0.9
    c = [1 + math.sin(a), math.cos(a), -math.sin(a) / 2, -math.cos(a) / 6]
    for k, colour in ((0, "muted"), (1, "compare"), (2, "new"), (3, "warn")):
        left.plot(lambda x, k=k: _ps(c[: k + 1], x - a), colour, 2.3, samples=900)
    left.plot(wave, "path", 4)
    left.dot(a, wave(a), "ink")
    left.label(-2.6, c[0], "B", "ink", 16, dy=-12, bold=True)
    left.label(2.7, _ps(c[:2], 1.8), "D", "compare", 16, dx=-10, dy=-10, bold=True)
    left.label(3.2, _ps(c[:3], 2.3), "A", "new", 16, "start", dx=8, dy=-8, bold=True)
    left.label(3.0, _ps(c, 2.1), "C", "warn", 16, "end", dx=-10, dy=8, bold=True)
    right = _panel(f, (376, 20, 306, 250), (-3.9, 3.9), (-1.2, 3.4), (1, 1), (-3, -2, -1, 0, 1, 2, 3), (-1, 1, 2, 3))
    h = math.pi / 2
    right.plot(lambda x: (x + h) ** 2 / 2, "new", 2.3, samples=900)
    right.plot(lambda x: 1 + x, "compare", 2.3)
    right.plot(lambda x: 2 - (x - h) ** 2 / 2, "warn", 2.3, samples=900)
    right.plot(wave, "path", 4)
    right.label(-3.4, 1.675, "P", "new", 16, "start", dx=8, dy=-8, bold=True)
    right.label(1.9, 2.9, "Q", "compare", 16, "end", dx=-8, dy=-4, bold=True)
    right.label(3.7, -0.27, "R", "warn", 16, "end", dx=-12, dy=6, bold=True)
    return f


@figure("ty-board")
def _():
    f = Fig(700, 316, "Left: a board lies on a round log and is tilted. Right: the change of the height of its centre of mass against the angle from minus 50 to 50 degrees. The curve for the thin board is a valley, the one at the border a very flat hill, the one for the thick board a hill.")
    cx, cy, r, t = 146, 196, 62, math.radians(17)
    f.circle(cx, cy, r, "ink", "muted", 2)
    f.dot(cx, cy, "ink", 3)
    ux, uy = math.cos(t), math.sin(t)
    px, py = cx + r * math.sin(t), cy - r * math.cos(t)
    mx, my = px - r * t * ux, py - r * t * uy
    nx, ny = uy, -ux
    b = 34

    def at(s, d):
        return mx + s * ux + d * nx, my + s * uy + d * ny

    f.poly([at(-122, 0), at(-122, b), at(122, b), at(122, 0)], "path", "path", 2, closed=True)
    f.dot(*at(0, b / 2), "warn", 5)
    f.text(at(0, b)[0] + 24, 52, "centre of mass", "warn", 13, bold=True)
    f.line(at(0, b)[0] + 12, 60, at(0, b / 2)[0] + 2, at(0, b / 2)[1] - 8, "warn", 1.3)
    f.line(cx, cy, px, py, "ink", 1.5)
    f.line(cx, cy, cx, cy - r, "ink", 1.5, dash=True)
    f.text(cx + 23, cy - 30, "θ", "ink", 15)
    f.text(cx - 14, cy + 20, "R", "ink", 15)
    ax = _panel(f, (352, 22, 250, 240), (-0.9, 0.9), (-0.45, 0.3), (0.3, 0.15), (math.radians(-40), math.radians(-20), 0, math.radians(20), math.radians(40)), (), fx=lambda v: f"{show(round(math.degrees(v)))}°")
    for k, colour in ((0.3, "path"), (1, "ink"), (2, "warn")):
        ax.plot(lambda u, k=k: (1 + k) * (math.cos(u) - 1) + u * math.sin(u), colour, 3)
    ax.dot(0, 0, "ink")
    ax.label(0.9, 0.21, "thin: b = 0.3R", "path", 13, "start", dx=6, bold=True)
    ax.label(0.9, -0.05, "border: b = R", "ink", 13, "start", dx=6, bold=True)
    ax.label(0.9, -0.42, "thick: b = 2R", "warn", 13, "start", dx=6, bold=True)
    ax.label(0, -0.45, "angle", "ink", 13, dy=34)
    ax.label(-0.9, 0.3, "height", "ink", 13, "start", dx=6, dy=12)
    return f


@figure("ty-ghost")
def _():
    f = Fig(640, 268, "A curve from minus 3 to 3. It is high on both sides, near 0.9, and has a broad flat bottom at 0 between about minus 0.4 and 0.4.")
    ax = _panel(f, (48, 20, 480, 196), (-3, 3), (-0.08, 1.05), (0.5, 0.25), (-3, -2, -1, 0, 1, 2, 3), (0.5, 1))
    ax.plot(lambda x: x * x, "muted", 1.8, samples=900)
    ax.plot(lambda x: x**6, "muted", 1.8, samples=900)
    ax.plot(lambda x: math.exp(-1 / (x * x)) if abs(x) > 0.03 else 0.0, "active", 3.4, samples=900)
    ax.dot(0, 0, "ink")
    ax.label(-0.78, 0.6084, "x²", "ink", 14, "end", dx=-6, dy=2)
    ax.label(-0.86, 0.4046, "x⁶", "ink", 14, "start", dx=12, dy=-2)
    ax.label(3, 0.895, "the function", "active", 13.5, "start", dx=8, bold=True)
    ax.label(0, -0.08, "all derivatives are 0 at x = 0", "ink", 13, dy=36)
    return f


@figure("ty-prune")
def _():
    f = Fig(700, 330, "Two pictures. In each a thick curve for the true error and a thin parabola touch at the trained weight, where the error is lowest. Left, for the weight 0.494, the two cannot be told apart down to 0, where the height is 0.15. Right, for the weight 1.169, the true curve climbs much faster towards 0, to 1.68, and the parabola only to 0.26.")
    w = (1.7732, -1.2517, -1.8276, -1.8229, 1.2469, -1.8314, 0.2164, -0.4293, -1.4083, 1.6861, 1.1694, -0.1201, 0.4936, 1.2678, 0.4344, 0.1436)

    def error(k, u):
        v = list(w)
        v[k] = u
        total = 0.0
        for i in range(-20, 21):
            x = i / 10
            y = v[15] + sum(v[3 * j] * math.tanh(v[3 * j + 1] * x + v[3 * j + 2]) for j in range(5))
            total += (y - math.sin(2 * x)) ** 2
        return total / 41

    panels = (
        ((52, 34, 270, 240), 12, 0.4936, 1.2422, (-0.15, 1.15), 0.26, (0, 0.5, 1), (0.1, 0.2), (0.25, 0.05), "a weight after the bend: a5"),
        ((400, 34, 270, 240), 10, 1.1694, 0.3858, (-0.25, 2.6), 2.0, (0, 1, 2), (0.5, 1, 1.5), (0.5, 0.25), "a weight inside the bend: b4"),
    )
    for box, k, u, bend, xr, top, xs, ys, grid, title in panels:
        ax = _panel(f, box, xr, (0, top), grid, xs, ys)
        ax.plot(lambda x, k=k: error(k, x), "path", 4, samples=160)
        ax.plot(lambda x, u=u, bend=bend: bend * (x - u) ** 2 / 2, "warn", 2, samples=300)
        ax.dot(u, 0, "ink")
        ax.dot(0, error(k, 0), "path")
        ax.dot(0, bend * u * u / 2, "warn")
        ax.label(u, 0, "trained", "ink", 13, dy=-14)
        f.text(box[0] + 135, 18, title, "ink", 13.5, bold=True)
        f.text(box[0] + 135, 312, "value of the weight", "muted", 13)
    f.text(400 + 270 * 0.25 / 2.85 + 12, 34 + 240 * (1 - 1.684 / 2) - 4, "true: 1.68", "path", 13.5, "start", bold=True)
    f.text(400 + 270 * 2.45 / 2.85, 34 + 240 * (1 - 0.52 / 2), "parabola: 0.26 at 0", "warn", 13.5, bold=True)
    f.text(52 + 270 * 0.15 / 1.3 + 14, 34 + 240 * (1 - 0.151 / 0.26) - 8, "both: 0.15", "ink", 13.5, "start", bold=True)
    return f


# -- 11.5 the series everyone uses -----------------------------------------------


@figure("se-bell")
def _():
    f = Fig(700, 316, "A wave that starts at full height and fades. A dashed curve touches its tops and sinks from 1 towards 0. Boxes point to the parts: the fading needs e to the power x, the wave needs a sine, the next key needs a twelfth root of 2, the volume wheel needs a logarithm.")
    ax = Axes(f, (40, 30, 440, 240), (0, 1.5), (-1.1, 1.1), grid=(0.25, 0.5), ticks=(0.25, 0.5), xname="", yname="", tick_labels=False)
    ax.plot(lambda t: math.exp(-3 * t) * math.sin(2 * math.pi * 4.4 * t), "active", 2.6, samples=1500)
    ax.plot(lambda t: math.exp(-3 * t), "warn", 2, dash=True)
    ax.plot(lambda t: -math.exp(-3 * t), "warn", 1.4, dash=True)
    for v in (0, 0.5, 1, 1.5):
        f.text(ax.X(v), 290, show(v, 1), "muted", 11)
    f.text(260, 308, "time in seconds", "ink", 13)
    ax.label(0.36, math.exp(-1.08), "the fading: e to a power", "warn", 13.5, "start", dx=8, dy=-10, bold=True)
    ax.label(0.62, -0.5, "the wave: a sine", "active", 13.5, "start", bold=True)
    for k, (top, foot) in enumerate((("the next key:", "times 2 to the 1/12"), ("the volume wheel:", "a logarithm"))):
        f.rect(504, 74 + 92 * k, 178, 62, "path", None, 1.6, r=6)
        f.text(593, 98 + 92 * k, top, "ink", 13.5)
        f.text(593, 119 + 92 * k, foot, "path", 13.5, bold=True)
    return f


@figure("se-layers")
def _():
    f = Fig(700, 330, "The sine curve from 0 to 14. The polynomials with one to eight terms leave it one after the other, alternately upwards and downwards, the first at about 1, the last at about 7.")
    ax = _panel(f, (40, 20, 560, 276), (0, 14), (-2.6, 2.6), (1, 1), (0, 2, 4, 6, 8, 10, 12, 14), (-2, -1, 1, 2))
    c = [0.0] * 16
    for k in range(1, 16, 2):
        c[k] = (-1) ** (k // 2) / math.factorial(k)
    for m in range(1, 9):
        cut = c[: 2 * m]
        ax.plot(lambda x, cut=cut: _ps(cut, x), "warn" if m % 2 else "compare", 1.9, samples=1500)
    ax.plot(math.sin, "path", 4)

    def leaves(m, v):
        return next(k / 100 for k in range(1400) if abs(_ps(c[: 2 * m], k / 100)) >= v)

    for m in range(1, 9):
        up = m % 2
        ax.label(leaves(m, 2.6), 2.6 if up else -2.6, str(m), "warn" if up else "compare", 14, dx=0 if up else 12, dy=-9 if up else -9, bold=True)
    ax.label(14, math.sin(14), "sin x", "path", 14, "start", dx=8, bold=True)
    f.text(618, 262, "1 to 8:", "ink", 13, "start", bold=True)
    f.text(618, 279, "how many", "ink", 13, "start")
    f.text(618, 295, "terms", "ink", 13, "start")
    return f


@figure("se-falls")
def _():
    f = Fig(680, 340, "Size of the coefficients on a logarithmic scale against the power from 0 to 12. The geometric series stays at 1. The logarithm sinks to one twelfth, the root to about one hundredth, and the exponential function to two billionths.")
    ax = _panel(f, (64, 20, 440, 278), (0, 12), (-9, 0.6), (1, 1), (0, 2, 4, 6, 8, 10, 12), (0, -3, -6, -9), fy=lambda v: {0: "1", -3: "0.001", -6: "10⁻⁶", -9: "10⁻⁹"}[v])
    root = [abs(v) for v in _root1103(13)]
    rows = (
        ([1.0] * 13, "muted"),
        ([None] + [1 / k for k in range(1, 13)], "compare"),
        (root, "new"),
        ([1 / math.factorial(k) for k in range(13)], "warn"),
    )
    for row, colour in rows:
        pts = [(k, math.log10(v)) for k, v in enumerate(row) if v]
        f.poly([(ax.X(k), ax.Y(v)) for k, v in pts], colour, None, 2)
        for k, v in pts:
            ax.dot(k, v, colour)
    ax.label(12, 0, "1/(1 − x): all 1", "ink", 13.5, "start", dx=12, dy=-6, bold=True)
    ax.label(12, math.log10(1 / 12), "ln(1 + x): 1/k", "compare", 13.5, "start", dx=12, dy=-6, bold=True)
    ax.label(12, math.log10(root[12]), "√(1 + x)", "new", 13.5, "start", dx=12, dy=2, bold=True)
    ax.label(12, -8.68, "eˣ, sin x, cos x:", "warn", 13.5, "start", dx=12, dy=-12, bold=True)
    ax.label(12, -8.68, "1/k!", "warn", 13.5, "start", dx=12, dy=6, bold=True)
    ax.label(6, -9, "power k", "ink", 13.5, dy=36)
    return f


@figure("se-fold")
def _():
    f = Fig(700, 262, "One full wave of the sine and of the cosine from 0 to 2 pi, cut into eight strips. In the first strip, up to pi over 4, both curves are drawn thick. In the other strips they are thin.")
    ax = Axes(f, (44, 22, 600, 184), (0, 2 * math.pi), (-1.15, 1.15), grid=(math.pi / 4, 0.5), ticks=(math.pi / 4, 0.5), xname="", yname="", tick_labels=False)
    q = math.pi / 4
    ax.area([(0, -1.15), (0, 1.15), (q, 1.15), (q, -1.15)], "active")
    ax.seg(0, 0, q, 0, "ink", 1.5)
    ax.plot(math.sin, "path", 1.8)
    ax.plot(math.cos, "compare", 1.8)
    ax.plot(math.sin, "path", 6, domain=(0, q))
    ax.plot(math.cos, "compare", 6, domain=(0, q))
    for k, s in ((1, "π/4"), (2, "π/2"), (4, "π"), (6, "3π/2"), (8, "2π")):
        f.text(ax.X(k * q), 222, s, "muted", 12)
    ax.label(2.0, math.sin(2.0), "sine", "path", 13.5, "start", dx=8, dy=-6, bold=True)
    ax.label(5.35, math.cos(5.35), "cosine", "compare", 13.5, "end", dx=-10, dy=-4, bold=True)
    f.text(ax.X(q / 2), 246, "calculated", "active", 13.5, bold=True)
    f.text(ax.X(4.5 * q), 246, "copied: shifted, mirrored or turned over", "ink", 13.5)
    return f


@figure("se-bits")
def _():
    f = Fig(660, 330, "The miss on a logarithmic scale against x from 0.2 to a quarter turn. At pi over 4 the curves for 3, 4 and 5 terms stand at 0.00004, 0.0000003 and 0.000000002. At pi over 2 only the one with 5 terms is below the dashed line at 0.000015.")
    ax = _panel(f, (76, 20, 420, 268), (0, 1.7), (-10, -2), (math.pi / 8, 1), (), (-2, -4, -6, -8, -10), fy=lambda v: {-2: "0.01", -4: "0.0001", -6: "10⁻⁶", -8: "10⁻⁸", -10: "10⁻¹⁰"}[v])

    def miss(x, m):
        return sum((-1) ** (j - m) * x ** (2 * j + 1) / math.factorial(2 * j + 1) for j in range(m, m + 8))

    bar = math.log10(1 / 65536)
    ax.seg(0, bar, 1.7, bar, "ink", 1.8, dash=True)
    for m, colour in ((3, "warn"), (4, "compare"), (5, "active")):
        ax.plot(lambda x, m=m: math.log10(miss(max(x, 0.02), m)), colour, 3, domain=(0.05, math.pi / 2))
        ax.dot(math.pi / 2, math.log10(miss(math.pi / 2, m)), colour)
        ax.dot(math.pi / 4, math.log10(miss(math.pi / 4, m)), colour)
        ax.label(math.pi / 2, math.log10(miss(math.pi / 2, m)), f"{m} terms", colour, 13.5, "start", dx=44, dy=0, bold=True)
    ax.label(1.7, bar, "16 binary digits", "ink", 13.5, "start", dx=8, dy=0)
    for v, s in ((math.pi / 4, "π/4"), (math.pi / 2, "π/2"), (0, "0")):
        f.text(ax.X(v), 304, s, "muted", 12)
    ax.label(0.85, -10, "x", "ink", 14, dy=32)
    ax.label(0, -2, "miss", "ink", 13.5, "start", dx=10, dy=12)
    return f


@figure("se-cancel")
def _():
    f = Fig(700, 336, "Thirty bars at x = minus 12. They point up and down in turn and grow to plus and minus 18,614 at the terms 11 and 12, then they shrink to nothing at about 28.")
    ax = _panel(f, (70, 20, 560, 276), (-0.7, 29.7), (-21, 21), (5, 5), (0, 5, 10, 15, 20, 25), (-20, -10, 10, 20), fy=lambda v: _thousands(1000 * v))
    for k in range(30):
        v = (-12) ** k / math.factorial(k) / 1000
        _column(ax, k - 0.36, k + 0.36, v, "warn" if k % 2 else "compare")
    ax.label(12, 18.614, "18,614", "compare", 13.5, "start", dx=14, dy=2, bold=True)
    ax.label(11, -18.614, "−18,614", "warn", 13.5, "end", dx=-14, dy=0, bold=True)
    ax.label(24, 0, "sum of all bars: 0.000006", "ink", 13.5, dx=4, dy=-24, bold=True)
    ax.label(15, -21, "term number", "ink", 13, dy=36)
    return f


@figure("se-terms")
def _():
    f = Fig(700, 272, "Three pictures with bars. A: 1, 3, 4.5, 4.5, 3.4, 2, 1, 0.4, 0.2, all upwards. B: 0.8, minus 0.32, 0.17, minus 0.10, 0.07 and so on, in turn up and down, slowly falling. C: 3, minus 4.5, 2.0, minus 0.4, 0.05.")
    sets = (
        ("A", [3**k / math.factorial(k) for k in range(9)], (0, 5), 1, (0, 2, 4)),
        ("B", [(-1) ** (k + 1) * 0.8**k / k for k in range(1, 10)], (-0.5, 1), 0.25, (-0.5, 0.5, 1)),
        ("C", [(-1) ** k * 3 ** (2 * k + 1) / math.factorial(2 * k + 1) for k in range(6)], (-5, 4), 1, (-4, -2, 2)),
    )
    for i, (name, row, yr, step, ys) in enumerate(sets):
        ax = _panel(f, (46 + 226 * i, 36, 184, 200), (0, 9.4), yr, (1, step), (), ys)
        for k, v in enumerate(row):
            _column(ax, k + 0.3, k + 0.9, v, "warn" if v < 0 else "compare")
        f.text(138 + 226 * i, 20, name, "ink", 17, bold=True)
    return f


@figure("se-seventy")
def _():
    f = Fig(660, 330, "Rate from 0 to 20 per cent. The number for growth rises from 69.3 through 72 at 7.8 per cent to 76. The number for loss sinks from 69.3 to 62. Dashed lines lie at 70 and 72.")
    ax = _panel(f, (56, 20, 420, 262), (0, 20.5), (60, 78), (2, 2), (0, 5, 10, 15, 20), (60, 65, 70, 75))
    ln2 = math.log(2)
    for v in (70, 72):
        ax.seg(0, v, 20.5, v, "ink", 1.6, dash=True)
        ax.label(20.5, v, str(v), "ink", 14, "start", dx=10, bold=True)
    ax.plot(lambda p: p * ln2 / math.log1p(p / 100) if p > 0.01 else 100 * ln2, "active", 3.2)
    ax.plot(lambda p: -p * ln2 / math.log1p(-p / 100) if p > 0.01 else 100 * ln2, "warn", 3.2)
    ax.dot(7.85, 72, "active")
    ax.dot(1.98, 70, "active")
    ax.label(20.5, 76.1, "growth", "active", 13.5, "start", dx=10, bold=True)
    ax.label(20.5, 61.95, "loss", "warn", 13.5, "start", dx=10, bold=True)
    ax.label(10, 60, "rate in per cent a year", "ink", 13.5, dy=36)
    ax.label(0, 78, "years times rate", "ink", 13.5, "start", dx=10, dy=12)
    return f


@figure("se-loss")
def _():
    f = Fig(660, 326, "The sum of the first N terms against N from 0 to 4,000. It starts at 0, is 451 at 600 terms and comes close to the dashed line at 1,000 only after about 4,000.")
    ax = _panel(f, (64, 20, 440, 256), (0, 4), (0, 1100), (0.5, 250), (0, 1, 2, 3, 4), (0, 250, 500, 750, 1000), fx=lambda v: _thousands(1000 * v), fy=_thousands)
    ax.seg(0, 1000, 4, 1000, "ink", 1.7, dash=True)
    ax.plot(lambda k: 1000 * (1 - 0.999 ** (1000 * k)), "active", 3.4)
    ax.dot(0.6, 1000 * (1 - 0.999**600), "active")
    ax.dot(0.008, 7.97, "warn")
    ax.label(0.6, 451, "600 terms: 451", "active", 13.5, "start", dx=12, dy=10, bold=True)
    ax.label(0.008, 7.97, "8 terms: 8", "warn", 13.5, "start", dx=16, dy=-12, bold=True)
    ax.label(4, 1000, "true: 1/P = 1,000", "ink", 13.5, "start", dx=8)
    ax.label(2, 0, "number of terms N", "ink", 13.5, dy=36)
    return f


# -- 11.6 euler's formula, proved ------------------------------------------------


def _layers1106(z, n):
    """The places after 0, 1, 2 … n strokes of the walk of e to the power z."""
    here, stroke, out = 0j, 1 + 0j, [0j]
    for k in range(n):
        here += stroke
        out.append(here)
        stroke = stroke * z / (k + 1)
    return out


def _powers1106(z, n):
    """The places after 0, 1, 2 … n strokes of the walk 1 + z + z² + …"""
    out = [0j]
    for k in range(n):
        out.append(out[-1] + z**k)
    return out


def _walk1106(ax, places, colour, width=2.6, heads=0.12):
    """Draw a walk stroke by stroke, with a head on every stroke that is long enough."""
    for a, b in zip(places, places[1:]):
        ax.seg(a.real, a.imag, b.real, b.imag, colour, width, arrow=abs(b - a) > heads)


@figure("ep-throw")
def _():
    f = Fig(700, 336, "A ball leaves the hand at a height of 2.1 metres and lands 18.77 metres away. A second flight, one degree steeper, lands 12 centimetres further on. A round window shows the two landing places enlarged.")
    ax = _panel(f, (40, 96, 640, 200), (0, 20.5), (0, 6.4), (1, 1), (0, 5, 10, 15, 20), (0, 2, 4, 6))

    def flight(deg):
        a = math.radians(deg)
        return lambda x: 2.1 + x * math.tan(a) - 9.81 * x * x / (2 * (13 * math.cos(a)) ** 2)

    ax.plot(flight(35), "path", 3, domain=(0, 18.7744))
    ax.plot(flight(36), "active", 2, domain=(0, 18.8911))
    ax.seg(0, 2.1, 3.4, 2.1, "muted", 1.5, dash=True)
    f.arc(ax.X(0), ax.Y(2.1), 74, 0, 35, "path", 2)
    ax.label(2.75, 2.75, "35°", "path", 14, bold=True)
    ax.dot(0, 2.1, "ink")
    ax.label(9.4, 4.05, "18.77 m", "path", 15, dy=2, bold=True)
    ax.label(10, 0, "metres from the foot of the shot-putter", "ink", 13, dy=30)
    cx, cy, r = 610, 74, 62
    f.circle(cx, cy, r, "muted", None, 1.5)
    f.line(ax.X(18.83), ax.Y(0.25), cx - 4, cy + r, "muted", 1.2, dash=True)
    f.line(cx - 58, cy + 22, cx + 58, cy + 22, "ink", 1.6)
    f.line(cx - 52, cy - 32, cx - 20, cy + 22, "path", 3)
    f.line(cx - 12, cy - 32, cx + 20, cy + 22, "active", 2.4)
    f.line(cx - 20, cy + 32, cx + 20, cy + 32, "warn", 2)
    f.text(cx, cy + 47, "12 cm", "warn", 13, bold=True)
    f.text(cx + 14, cy - 40, "36°", "active", 13, bold=True)
    f.text(cx - 34, cy - 40, "35°", "path", 13, bold=True)
    return f


@figure("ep-geo")
def _():
    f = Fig(660, 330, "A walk from 0: 1 to the east, a half to the north, a quarter to the west, an eighth to the south, and so on. It winds into the point 0.8 to the east and 0.4 to the north.")
    ax = _panel(f, (52, 26, 540, 270), (-0.1, 1.3), (-0.1, 0.6), (0.1, 0.1), (0, 0.2, 0.4, 0.6, 0.8, 1, 1.2), (0, 0.2, 0.4, 0.6), fx=lambda v: show(v, 1), fy=lambda v: show(v, 1))
    ax.seg(0.8, 0.4, 0.8, 0, "new", 1.6, dash=True)
    ax.seg(0.8, 0.4, 0, 0.4, "new", 1.6, dash=True)
    _walk1106(ax, _powers1106(0.5j, 9), "path", 3, 0.05)
    ax.dot(0, 0, "ink")
    ax.dot(0.8, 0.4, "new")
    ax.label(0.5, 0, "1", "path", 15, dy=-12, bold=True)
    ax.label(1, 0.25, "½", "path", 15, "start", dx=10, bold=True)
    ax.label(0.88, 0.5, "¼", "path", 15, dy=-13, bold=True)
    ax.label(0.75, 0.45, "⅛", "path", 15, "end", dx=-7, dy=-2, bold=True)
    ax.label(0.8, 0, "0.8", "new", 14, "start", dx=6, dy=-14, bold=True)
    ax.label(0, 0.4, "0.4", "new", 14, "start", dx=8, dy=-12, bold=True)
    ax.label(1.3, 0, "east", "ink", 13, "end", dx=-4, dy=-10)
    ax.label(0, 0.6, "north", "ink", 13, "start", dx=8, dy=8)
    return f


@figure("ep-leash")
def _():
    f = Fig(680, 384, "The same walk. Around the places after 2, 3, 4 and 5 strokes circles are drawn with radii of a half, a quarter, an eighth and a sixteenth. Each circle lies inside the one before and touches it, and the end lies in all of them.")
    s = 310
    ax = _panel(f, (20, 14, 1.62 * s, 1.14 * s), (-0.06, 1.56), (-0.07, 1.07), (0.1, 0.1))
    places = _powers1106(0.5j, 9)
    _walk1106(ax, places, "path", 2.6, 0.05)
    rows = ((2, "muted", "2", "½"), (3, "compare", "3", "¼"), (4, "active", "4", "⅛"), (5, "warn", "5", "1/16"))
    for m, (k, colour, word, left) in enumerate(rows):
        p = places[k]
        f.circle(ax.X(p.real), ax.Y(p.imag), s * 0.5 ** (k - 1), colour, None, 2.4)
        ax.dot(p.real, p.imag, colour)
        f.text(536, 60 + 62 * m, f"after {word} strokes", "ink" if colour == "muted" else colour, 14, "start", bold=True)
        f.text(536, 79 + 62 * m, f"{left} is left", "ink" if colour == "muted" else colour, 14, "start")
    ax.dot(0, 0, "ink")
    return f


@figure("ep-walk")
def _():
    f = Fig(680, 380, "The walk for z = 2i: 1 east, 2 north, 2 west, 1.33 south, 0.67 east and so on. It winds into a point on the unit circle, at the angle of 2 radians.")
    ax = _panel(f, (150, 16, 380, 336), (-1.9, 1.9), (-1.12, 2.24), (0.5, 0.5))
    s = 100
    f.circle(ax.X(0), ax.Y(0), s, "muted", None, 1.6, dash=True)
    end = complex(math.cos(2), math.sin(2))
    ax.seg(0, 0, end.real, end.imag, "new", 2.6)
    f.arc(ax.X(0), ax.Y(0), 36, 0, math.degrees(2), "new", 2)
    _walk1106(ax, _layers1106(2j, 12), "path", 2.8, 0.2)
    ax.dot(0, 0, "ink")
    ax.dot(end.real, end.imag, "new")
    ax.label(0.62, 0, "1", "path", 15, dy=14, bold=True)
    ax.label(1, 1.4, "2", "path", 15, "start", dx=10, bold=True)
    ax.label(0.1, 2, "2", "path", 15, dy=-12, bold=True)
    ax.label(-1, 1.4, "1.33", "path", 15, "end", dx=-8, bold=True)
    ax.label(-0.72, 0.6667, "0.67", "path", 14, dy=15, bold=True)
    ax.label(0.3, 0.44, "2 rad", "new", 14, "start", bold=True)
    ax.label(end.real, end.imag, "end", "new", 14, "end", dx=-9, dy=0, bold=True)
    ax.label(0.71, -0.71, "distance 1 from the start", "muted", 13, "start", dx=10, dy=8)
    return f


@figure("ep-roads")
def _():
    f = Fig(680, 372, "Two walks that share the strokes 1 east and 2 north. The exponential function goes on with 2 west, 1.33 south, 0.67 east. The product with four small steps goes on with 1.5 west, 0.5 south and a very short stroke, and ends at a place outside the unit circle.")
    ax = _panel(f, (60, 16, 380, 336), (-1.9, 1.9), (-1.12, 2.24), (0.5, 0.5))
    f.circle(ax.X(0), ax.Y(0), 100, "muted", None, 1.6, dash=True)
    _walk1106(ax, _layers1106(2j, 12), "path", 2.8, 0.2)
    short = [1, 2j, -1.5, -0.5j, 0.0625]
    here, places = 0j, [0j]
    for v in short:
        here += v
        places.append(here)
    shift = 0.06
    ax.seg(1 - shift, 0.05, 1 - shift, 2 - shift, "warn", 2.8, arrow=True)
    ax.seg(1 - shift, 2 - shift, -0.5, 2 - shift, "warn", 2.8, arrow=True)
    ax.seg(-0.5, 2 - shift, -0.5, 1.5, "warn", 2.8, arrow=True)
    ax.dot(-0.4375, 1.5, "warn")
    ax.dot(math.cos(2), math.sin(2), "new")
    ax.dot(0, 0, "ink")
    f.text(462, 60, "e to the power 2i:", "path", 14, "start", bold=True)
    f.text(462, 80, "2 west, 1.33 south, …", "path", 14, "start")
    f.text(462, 100, "ends on the circle", "path", 14, "start")
    f.text(462, 142, "(1 + 2i/4)⁴:", "warn", 14, "start", bold=True)
    f.text(462, 162, "1.5 west, 0.5 south, …", "warn", 14, "start")
    f.text(462, 182, "ends at the distance 1.56", "warn", 14, "start")
    ax.label(0.71, -0.71, "distance 1", "muted", 13, "start", dx=10, dy=8)
    return f


@figure("ep-table")
def _():
    f = Fig(680, 350, "A table with the layers of e to the z in the rows and those of e to the w in the columns. Each cell holds the product of two layers. Slanted bands join the cells with the same total number of factors: 1, then w and z, then half w squared, zw and half z squared.")
    rows = ("1", "z", "z²/2", "z³/6")
    cols = ("1", "w", "w²/2", "w³/6")
    cells = (("1", "w", "w²/2", "w³/6"), ("z", "zw", "zw²/2", "zw³/6"), ("z²/2", "z²w/2", "z²w²/4", "…"), ("z³/6", "z³w/6", "…", "…"))
    x0, y0, w, h = 110, 62, 98, 62
    X = lambda k: x0 + (k + 0.5) * w
    Y = lambda j: y0 + (j + 0.5) * h
    for n, colour in ((1, "compare"), (2, "active"), (3, "new")):
        ax, ay, bx, by = X(n), Y(0), X(0), Y(n)
        d = math.hypot(bx - ax, by - ay)
        ux, uy = (bx - ax) / d, (by - ay) / d
        g = 21
        ax, ay, bx, by = ax - 22 * ux, ay - 22 * uy, bx + 22 * ux, by + 22 * uy
        f.poly([(ax - g * uy, ay + g * ux), (bx - g * uy, by + g * ux), (bx + g * uy, by - g * ux), (ax + g * uy, ay - g * ux)], colour, colour, 1.6, closed=True)
    for k in range(5):
        f.line(x0 + k * w, y0, x0 + k * w, y0 + 4 * h, "muted", 1)
        f.line(x0, y0 + k * h, x0 + 4 * w, y0 + k * h, "muted", 1)
    for j, row in enumerate(cells):
        f.text(x0 - 34, Y(j), rows[j], "path", 16, bold=True)
        f.text(X(j), y0 - 20, cols[j], "path", 16, bold=True)
        for k, s in enumerate(row):
            f.text(X(k), Y(j), s, "ink", 15)
    f.text(x0 - 34, y0 - 20, "times", "muted", 13)
    f.text(520, 92, "diagonal 1:", "compare", 14, "start", bold=True)
    f.text(520, 111, "z + w", "compare", 14, "start")
    f.text(520, 154, "diagonal 2:", "active", 14, "start", bold=True)
    f.text(520, 173, "(z + w)²/2", "active", 14, "start")
    f.text(520, 216, "diagonal 3:", "new", 14, "start", bold=True)
    f.text(520, 235, "(z + w)³/6", "new", 14, "start")
    f.text(306, 330, "row by row: the product; diagonal by diagonal: the sum in the exponent", "ink", 13)
    return f


@figure("ep-side")
def _():
    f = Fig(690, 316, "The cube of 2 + 0.5i as a walk: 8 to the east is the value, 6 to the north is the slope 12 times the step 0.5, then 1.5 to the west and a short stroke to the south.")
    ax = _panel(f, (46, 20, 400, 260), (0, 10), (0, 6.5), (1, 1), (0, 2, 4, 6, 8, 10), (0, 2, 4, 6))
    ax.seg(0, 0, 8, 0, "new", 4, arrow=True)
    ax.seg(8, 0, 8, 6, "active", 4, arrow=True)
    ax.seg(8, 6, 6.5, 6, "warn", 3, arrow=True)
    ax.seg(6.5, 6, 6.5, 5.875, "warn", 3)
    ax.dot(6.5, 5.875, "ink")
    ax.label(4, 0, "the value: 8", "new", 15, dy=-15, bold=True)
    ax.label(7.86, 3, "slope times step:", "active", 14, "end", dy=-9, bold=True)
    ax.label(7.86, 3, "12 · 0.5 = 6", "active", 14, "end", dy=10, bold=True)
    ax.label(6.5, 5.875, "(2 + 0.5i)³", "ink", 14, "end", dx=-10, dy=0, bold=True)
    f.text(466, 44, "the bends: 1.5 and 0.125", "warn", 14, "start", bold=True)
    f.text(466, 78, "With half the step:", "ink", 14, "start", bold=True)
    f.text(466, 98, "north 3, half as long,", "active", 14, "start")
    f.text(466, 118, "west 0.375, a quarter,", "warn", 14, "start")
    f.text(466, 138, "south 0.016, an eighth.", "warn", 14, "start")
    return f


@figure("ep-shower")
def _():
    f = Fig(700, 372, "Four walks in one scale. At 142.9 swings a second all strokes go east and reach 5. At 150 swings the walk bends into a curl and ends at the distance 2.92. At 178.6 swings it winds tightly around a point at the distance 0.78. At 214.4 swings it goes to and fro and ends at 0.56.")
    s = 74
    T = 2.4 / 343

    def walk(fr, x0, y0, n, colour, lift=0.0):
        z = 0.8 * complex(math.cos(2 * math.pi * fr * T), -math.sin(2 * math.pi * fr * T))
        here, k = 0j, 0
        for k in range(n):
            nxt = here + z**k
            a = (x0 + s * here.real, y0 - s * here.imag + lift * k)
            b = (x0 + s * nxt.real, y0 - s * nxt.imag + lift * k)
            f.line(*a, *b, colour, 2.4, arrow=abs(z**k) > 0.14)
            here = nxt
        end = 1 / (1 - z)
        f.dot(x0, y0, "ink", 4.5)
        return x0 + s * end.real, y0 - s * end.imag

    ex, ey = walk(1 / T, 40, 62, 24, "active")
    f.dot(ex, ey, "new", 5.5)
    f.text(40, 30, "142.9 swings a second: in step", "active", 14, "start", bold=True)
    f.text(ex + 14, ey, "5", "new", 16, "start", bold=True)
    ex, ey = walk(150, 40, 146, 40, "path")
    f.line(40, 146, ex, ey, "new", 1.8, dash=True)
    f.dot(ex, ey, "new", 5.5)
    f.text(40, 116, "150 swings: 18° in each round", "path", 14, "start", bold=True)
    f.text(ex - 16, ey + 18, "2.92", "new", 15, "end", bold=True)
    ex, ey = walk(1.25 / T, 370, 160, 22, "compare")
    f.line(370, 160, ex, ey, "new", 1.8, dash=True)
    f.dot(ex, ey, "new", 5.5)
    f.text(360, 116, "178.6 swings: a quarter turn", "compare", 14, "start", bold=True)
    f.text(458, ey, "0.78", "new", 15, "start", bold=True)
    ex, ey = walk(1.5 / T, 370, 282, 12, "warn", 5)
    f.dot(ex, ey + 60, "new", 5.5)
    f.text(360, 256, "214.4 swings: half a turn", "warn", 14, "start", bold=True)
    f.text(ex + 14, ey + 62, "0.56", "new", 15, "start", bold=True)
    f.text(480, 300, "(drawn step by", "muted", 13, "start")
    f.text(480, 318, "step downwards)", "muted", 13, "start")
    return f


@figure("ep-four")
def _():
    f = Fig(700, 402, "Four small pictures. A: right angles, the second stroke three times as long as the first, the walk swings out widely. B: a gentle turn by about 63 degrees. C: a sharp turn by about 117 degrees. D: to and fro on one line.")
    boxes = (("A", 3j, 12, 0, 0), ("B", 1 + 2j, 12, 1, 0), ("C", -1 + 2j, 12, 0, 1), ("D", -2 + 0j, 11, 1, 1))
    for name, z, n, col, row in boxes:
        x, y, w, h = 14 + 342 * col, 10 + 194 * row, 330, 184
        f.rect(x, y, w, h, "muted", None, 1.2, r=6)
        f.text(x + 22, y + 22, name, "ink", 18, bold=True)
        pts = _layers1106(z, n)
        drop = 0.16 if name == "D" else 0.0
        pts = [(p.real, p.imag, k) for k, p in enumerate(pts)]
        ys = [v - drop * k for _u, v, k in pts]
        xs = [u for u, _v, _k in pts]
        s = min((w - 90) / (max(xs) - min(xs)), (h - 34) / max(max(ys) - min(ys), 0.5))
        mx, my = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
        X = lambda u: x + w / 2 + 12 + s * (u - mx)
        Y = lambda v: y + h / 2 - s * (v - my)
        for (u, v, k), (p, q, _m) in zip(pts, pts[1:]):
            f.line(X(u), Y(v - drop * k), X(p), Y(q - drop * k), "path" if k else "active", 2.6, arrow=s * math.hypot(p - u, q - v) > 12)
        f.dot(X(0), Y(0), "ink", 4.5)
        end = 2.718281828 ** z.real * complex(math.cos(z.imag), math.sin(z.imag))
        f.dot(X(end.real), Y(end.imag - drop * (n - 1)), "new", 5)
    return f


@figure("ep-saw")
def _():
    f = Fig(700, 310, "A straight line falls from half of pi at 0 to minus half of pi at two pi, and jumps up again. The sum of three waves swings around it. The sum of twenty waves follows it closely and only at the jumps goes from one end to the other in a steep climb.")
    ax = _panel(f, (46, 20, 630, 246), (-1.2, 7.6), (-2.1, 2.1), (1, 1), (0, 1, 2, 3, 4, 5, 6, 7), (-2, -1, 0, 1, 2))
    tau = 2 * math.pi
    for a, b in ((-1.2, 0), (0, tau), (tau, 7.6)):
        k = 0 if a == 0 else (-1 if a < 0 else 1)
        line = lambda x, k=k: (math.pi - (x - k * tau)) / 2
        ax.seg(a, line(a), b, line(b), "new", 6)
    ax.plot(lambda x: sum(math.sin(k * x) / k for k in range(1, 4)), "compare", 2.4, samples=700)
    ax.plot(lambda x: sum(math.sin(k * x) / k for k in range(1, 21)), "path", 2, samples=2400)
    ax.label(3.35, 0.55, "3 terms", "compare", 14, "start", bold=True)
    ax.seg(3.3, 0.5, 2.42, 0.17 + 0.05, "compare", 1.2)
    ax.label(1.1, -0.9, "20 terms", "path", 14, "start", bold=True)
    ax.seg(1.6, -0.72, 1.86, 0.52, "path", 1.2)
    ax.label(4.6, -1.3, "the line (π − θ)/2", "new", 14, "end", dx=-6, bold=True)
    ax.label(3.2, -2.1, "θ in radians", "ink", 13, dy=32)
    return f


@figure("ep-paper")
def _():
    f = Fig(700, 350, "Size of the miss against the step h, both on log scales, with h shrinking to the right. Both columns fall together from one thousandth at a hundredth to about a trillionth at a millionth. Then equation 1 climbs again up to 18.6, and the step to the side falls to the last digit and stays there.")
    up = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
    ax = _panel(f, (70, 18, 450, 286), (0, 20.8), (-16.4, 2.2), (2, 2), (2, 6, 10, 14, 18), (-16, -12, -8, -4, 0), fx=lambda v: "10" + f"-{v}".translate(up), fy=lambda v: "1" if v == 0 else "10" + str(v).translate(up))
    first = "18.602018344501897 18.600824790342307 18.600812854818738 18.600812735480865 18.600812734248517 18.600812735081185 18.600812723423843 18.600812723423843 18.600814222224926 18.600815332447951 18.600898599174798 18.601231666082185 18.585133432225120 18.596235662471372 20.539125955565396 0 0 0 0".split()
    side = "18.599607128036329 18.600800678177631 18.600812613698936 18.600812733054151 18.600812734247702 18.600812734259637 18.600812734259757 18.600812734259759".split()
    digits = lambda t: int((t.split(".")[0] + "." + (t.split(".") + [""])[1].ljust(15, "0")).replace(".", ""))
    true = digits("18.600812734259759")
    one = [(k + 2, math.log10(max(abs(digits(t) - true), 1) / 1e15)) for k, t in enumerate(first)]
    two = [(k + 2, math.log10(max(abs(digits(t) - true), 1) / 1e15)) for k, t in enumerate(side)]
    two += [(k, -15.0) for k in range(10, 21)]
    for pts, colour in ((one, "warn"), (two, "path")):
        f.poly([(ax.X(u), ax.Y(v)) for u, v in pts], colour, None, 2.4)
        for u, v in pts:
            ax.dot(u, v, colour)
    ax.label(20, 1.27, "equation (1)", "warn", 14, "start", dx=14, bold=True)
    ax.label(20, -15, "to the side", "path", 14, "start", dx=14, bold=True)
    ax.label(10.4, -16.4, "the step h, smaller and smaller", "ink", 13, dy=34)
    ax.label(0, 2.2, "size of the miss", "ink", 13, "start", dx=12, dy=8)
    return f


# -- 11.7 how good is the approximation? ----------------------------------------


@figure("gd-crane")
def _():
    f = Fig(700, 404, "A crane arm of 40 metres raised to 70 degrees. The hook hangs 13.68 metres in front of its foot. Beside it, three bars: the true reach 13.68 metres, the old chip 10.15 metres, the new chip 13.86 metres.")
    s, x0, y0 = 8.4, 70, 366
    hx, hy = x0 + s * 40 * math.cos(math.radians(70)), y0 - s * 40 * math.sin(math.radians(70))
    f.line(24, y0, 300, y0, "ink", 2)
    f.rect(x0 - 30, y0 - 26, 60, 26, "ink", "muted", 1.5, r=3)
    f.line(x0, y0 - 2, hx, hy, "path", 6)
    f.arc(x0, y0 - 2, 50, 0, 70, "ink", 1.6)
    f.text(x0 + 50, y0 - 38, "70°", "ink", 14, "start", bold=True)
    f.text(x0 + 34, hy + 150, "40 m", "path", 14, "end", bold=True)
    f.line(hx, hy, hx, y0 - 44, "ink", 1.5)
    f.rect(hx - 13, y0 - 44, 26, 22, "ink", "active", 1.5)
    f.line(x0, y0 + 18, hx, y0 + 18, "ink", 1.5, arrow=True)
    f.text((x0 + hx) / 2 - 6, y0 + 34, "reach", "ink", 13)
    left, k = 338, 20
    for y, v, colour, name in ((110, 40 * math.cos(math.radians(70)), "ink", "true reach"), (190, 10.147, "warn", "chip with θ²"), (270, 13.861, "path", "chip with θ⁴")):
        f.text(left, y - 12, f"{name}: {v:.2f} m", colour, 14, "start", bold=True)
        f.rect(left, y, k * v, 22, colour, colour, 1.5)
    edge = left + k * 13.681
    f.line(edge, 96, edge, 306, "ink", 1.4, dash=True)
    return f


@figure("gd-about")
def _():
    f = Fig(660, 336, "Three curves over the step from 0 to 2. The next term reaches 1.33, the true miss 2.39 and the guarantee 9.85. Up to about 0.5 they cannot be told apart.")
    ax = _panel(f, (48, 24, 440, 264), (0, 2.08), (0, 10.4), (0.5, 2), (0, 0.5, 1, 1.5, 2), (0, 2, 4, 6, 8, 10))
    curves = (
        (lambda h: math.exp(h) * h**3 / 6, "active", "the guarantee: 9.85"),
        (lambda h: math.exp(h) - 1 - h - h * h / 2, "ink", "the true miss: 2.39"),
        (lambda h: h**3 / 6, "warn", "the next term: 1.33"),
    )
    for fn, colour, name in curves:
        ax.plot(fn, colour, 2.8, domain=(0, 2))
        ax.dot(2, fn(2), colour)
        ax.label(2, fn(2), name, colour, 13, "start", dx=12, dy=-4 if colour == "ink" else 6 if colour == "warn" else 0, bold=True)
    ax.label(1.04, 0, "the step h", "ink", 13, dy=34)
    return f


@figure("gd-ladder")
def _():
    f = Fig(700, 420, "Four small pictures. The third derivative stays between minus M and M. The difference of the accelerations then stays in a wedge, that of the speeds between two parabolas, and that of the places between two cubic curves.")
    n = 400
    dt = 2 / n
    jerk = [0.95 * math.sin(3.1 * i * dt + 0.5) for i in range(n + 1)]
    acc, speed, place = [0.0], [0.0], [0.0]
    for i in range(n):
        acc.append(acc[-1] + jerk[i] * dt)
        speed.append(speed[-1] + acc[i] * dt)
        place.append(place[-1] + speed[i] * dt)
    parts = (
        ("change of the acceleration", "at most M", jerk, lambda t: 1.0, 1.35),
        ("difference of the accelerations", "at most M · t", acc, lambda t: t, 2.2),
        ("difference of the speeds", "at most M · t²/2", speed, lambda t: t * t / 2, 2.2),
        ("difference of the places", "at most M · t³/6", place, lambda t: t**3 / 6, 1.5),
    )
    for k, (name, limit, true, wall, top) in enumerate(parts):
        ax = _panel(f, (28 + 346 * (k % 2), 34 + 204 * (k // 2), 298, 140), (0, 2.05), (-top, top), (0.5, top / 2))
        up = [(2 * i / 80, wall(2 * i / 80)) for i in range(81)]
        ax.area(up + [(u, -v) for u, v in reversed(up)], "active")
        for sign in (1, -1):
            f.poly([(ax.X(u), ax.Y(sign * v)) for u, v in up], "active", None, 1.8)
        f.poly([(ax.X(i * dt), ax.Y(v)) for i, v in enumerate(true)], "path", None, 2.8)
        ax.label(0, top, name, "ink", 13, "start", dx=12, dy=-12, bold=True)
        ax.label(2.05, -top, limit, "active", 13, "end", dy=16, bold=True)
        ax.label(0, -top, "time", "muted", 11, "start", dy=15)
    return f


@figure("gd-walls")
def _():
    f = Fig(700, 340, "Left: the true reach against the angle runs above the curve of the old chip and inside its band, which is almost four metres wide at 70 degrees. Right: truth minus display for the new chip, in centimetres. It runs from 0 down to minus 18 and stays inside the band.")
    ax = _panel(f, (42, 40, 290, 246), (0, 73), (0, 43), (10, 10), (0, 20, 40, 60), (0, 10, 20, 30, 40), fx=lambda v: f"{v}°")
    old = lambda d: 40 * (1 - math.radians(d) ** 2 / 2)
    top = lambda d: old(d) + 40 * math.radians(d) ** 4 / 24
    pts = [(70 * i / 60) for i in range(61)]
    ax.area([(d, old(d)) for d in pts] + [(d, top(d)) for d in reversed(pts)], "warn")
    ax.plot(old, "warn", 2.6, domain=(0, 70))
    ax.plot(top, "warn", 1.4, domain=(0, 70), dash=True)
    ax.plot(lambda d: 40 * math.cos(math.radians(d)), "ink", 2.4, domain=(0, 70))
    ax.label(0, 43, "old chip: the reach in metres", "ink", 13, "start", dx=12, dy=-14, bold=True)
    ax.label(61, 25, "truth", "ink", 13, "start", bold=True)
    ax.label(47, 20, "display", "warn", 13, "end", bold=True)
    bx = _panel(f, (398, 40, 290, 246), (0, 73), (-20, 1.6), (10, 5), (0, 20, 40, 60), (0, -5, -10, -15, -20), fx=lambda v: f"{v}°")
    low = lambda d: -4000 * math.radians(d) ** 6 / 720
    bx.area([(0, 0), (70, 0)] + [(d, low(d)) for d in reversed(pts)], "path")
    bx.plot(low, "path", 1.8, domain=(0, 70), dash=True)
    bx.plot(lambda d: 4000 * (math.cos(math.radians(d)) - 1 + math.radians(d) ** 2 / 2 - math.radians(d) ** 4 / 24), "ink", 2.4, domain=(0, 70))
    bx.label(0, 1.6, "new chip: truth minus display in cm", "ink", 13, "start", dx=12, dy=-14, bold=True)
    bx.label(50, -9.4, "guarantee", "path", 13, "end", bold=True)
    f.text(187, 322, "angle of the arm", "ink", 13)
    f.text(543, 322, "angle of the arm", "ink", 13)
    return f


@figure("gd-weight")
def _():
    f = Fig(640, 326, "Three falling curves over the way from the start to the end. For order 1 it is a straight line, for order 2 a parabola, for order 5 it is almost down to zero after half the way. Dots mark the average places: a third, a quarter and a seventh of the way.")
    ax = _panel(f, (48, 24, 420, 250), (0, 1.02), (0, 1.06), (0.25, 0.25), (0, 0.25, 0.5, 0.75, 1), (0, 0.5, 1), fx=lambda v: {0: "start", 0.25: "¼", 0.5: "½", 0.75: "¾", 1: "end"}[v])
    for order, colour, at in ((1, "path", 0.5), (2, "active", 0.45), (5, "warn", 0.3)):
        ax.plot(lambda t, k=order: (1 - t) ** k, colour, 2.8, domain=(0, 1))
        m = 1 / (order + 2)
        ax.seg(m, 0, m, (1 - m) ** order, colour, 1.3, dash=True)
        ax.dot(m, 0, colour)
    for y, order, colour, part in ((92, 1, "path", "a third"), (142, 2, "active", "a quarter"), (192, 5, "warn", "a seventh")):
        f.text(478, y, f"order {order}", colour, 14, "start", bold=True)
        f.text(478, y + 17, f"on average at {part}", colour, 12, "start")
    ax.label(0.5, 0, "moment of the push", "ink", 13, dy=36)
    ax.label(0, 1.06, "how much it counts", "ink", 13, "start", dx=26, dy=8)
    return f


@figure("gd-layers")
def _():
    f = Fig(680, 350, "Missing part of the exponential against the number of layers, on a log scale, for x = 1, 2, 10 and 20. The curves cross one ten-billionth after 12, 16, 36 and 54 layers. The last two stay at the top first and then drop more and more steeply.")
    sup = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
    ax = _panel(f, (58, 24, 590, 270), (0, 62), (-12.4, 0.6), (10, 2), (0, 10, 20, 30, 40, 50, 60), (0, -2, -4, -6, -8, -10, -12), fy=lambda v: "all" if v == 0 else "10" + str(v).translate(sup))
    ax.seg(0, -10, 62, -10, "ink", 1.6, dash=True)
    for x, colour, last, at in ((1, "path", 12, -5.2), (2, "new", 16, -5.2), (10, "active", 36, -5.2), (20, "warn", 54, -5.2)):
        term, terms = 1.0, []
        for k in range(1, 140):
            terms.append(term)
            term *= x / k
        pts = []
        for k in range(0, 63):
            miss = math.log10(math.fsum(terms[k + 1:]) / math.exp(x))
            if miss > -12.4:
                pts.append((k, miss))
        f.poly([(ax.X(u), ax.Y(v)) for u, v in pts], colour, None, 2.6)
        near = min(pts, key=lambda q: abs(q[1] - at))
        ax.label(near[0], near[1], f"x = {x}", colour, 14, "end" if x == 1 else "start", dx=-9 if x == 1 else 9, dy=-5, bold=True)
        ax.dot(last, next(v for u, v in pts if u == last), colour)
    ax.label(31, -12.4, "power of x up to which you go", "ink", 13, dy=36)
    return f


@figure("gd-spiral")
def _():
    f = Fig(700, 330, "A straight track runs from the left. From one point on it bends more and more and joins a circle. The circle, continued backwards, has its lowest point a little above the straight line. This distance is p.")
    r, length = 50.0, 80.0
    n = 400
    pts, x, y = [(0.0, 0.0)], 0.0, 0.0
    for i in range(n):
        s = (i + 0.5) * length / n
        u = s * s / (2 * r * length)
        x, y = x + math.cos(u) * length / n, y + math.sin(u) * length / n
        pts.append((x, y))
    th = length / (2 * r)
    cx, cy = x - r * math.sin(th), y + r * math.cos(th)
    k, ox, oy = 4.1, 190, 290
    P = lambda u, v: (ox + k * u, oy - k * v)
    f.line(*P(-42, 0), *P(118, 0), "muted", 1.4, dash=True)
    f.poly([P(cx + r * math.sin(a), cy - r * math.cos(a)) for a in [-0.75 + (th + 0.75) * i / 60 for i in range(61)]], "muted", None, 2, dash=True)
    f.poly([P(-42, 0), P(0, 0)], "path", None, 5)
    f.poly([P(*q) for q in pts], "active", None, 5)
    f.poly([P(cx + r * math.sin(a), cy - r * math.cos(a)) for a in [th + 0.62 * i / 40 for i in range(41)]], "new", None, 5)
    f.line(*P(cx, cy), *P(cx, cy - r), "muted", 1.2, dash=True)
    f.line(*P(cx, cy), *P(x, y), "muted", 1.2, dash=True)
    f.dot(*P(cx, cy), "muted")
    f.dot(*P(0, 0), "ink")
    f.dot(*P(x, y), "ink")
    f.line(P(cx, 0)[0], P(cx, 0)[1], P(cx, cy - r)[0], P(cx, cy - r)[1], "warn", 4)
    f.text(P(cx, 0)[0] - 4, oy + 20, "p", "warn", 17, bold=True)
    f.text(P(-24, 0)[0], oy - 14, "straight", "path", 14, bold=True)
    f.text(P(40, 0)[0] + 106, oy - 26, "transition, length L", "active", 14, "start", bold=True)
    f.text(P(x, y)[0] + 60, P(x, y)[1] - 4, "circle", "new", 14, "start", bold=True)
    f.text((P(cx, cy)[0] + P(x, y)[0]) / 2 + 12, (P(cx, cy)[1] + P(x, y)[1]) / 2 - 6, "R", "ink", 15, "start", bold=True)
    return f


@figure("gd-reach")
def _():
    f = Fig(660, 372, "Nine bars, from the shortest reach to the longest: ln(1 + x) about x 0.020; 1/(1 + x) 0.100; cosine about 1 0.141; e to the x 0.149; one over the root 0.168; tangent 0.173; sine 0.244; root 0.327; cosine with the square 0.662.")
    rows = (("ln(1 + x) ≈ x", 0.0201), ("1/(1 + x) ≈ 1 − x", 0.1), ("cos x ≈ 1", 0.1408), ("eˣ ≈ 1 + x", 0.1486), ("1/√(1 + x) ≈ 1 − x/2", 0.1676), ("tan x ≈ x", 0.173), ("sin x ≈ x", 0.2441), ("√(1 + x) ≈ 1 + x/2", 0.3266), ("cos x ≈ 1 − x²/2", 0.662))
    ax = _panel(f, (180, 20, 440, 306), (0, 0.75), (0, 9), (0.1, 9), (0, 0.2, 0.4, 0.6))
    for i, (name, v) in enumerate(rows):
        y = 8.5 - i
        f.text(170, ax.Y(y) + 4, name, "ink", 13, "end")
        colour = "warn" if i == 0 else "new" if i == 8 else "path"
        ax.area([(0, y - 0.28), (0, y + 0.28), (v, y + 0.28), (v, y - 0.28)], colour)
        ax.seg(v, y - 0.28, v, y + 0.28, colour, 3)
        ax.label(v, y, f"{v:.3f}", colour, 13, "start", dx=8, dy=4, bold=True)
    ax.label(0.375, 0, "x", "ink", 14, dy=32, bold=True)
    return f


@figure("gd-motor")
def _():
    f = Fig(680, 360, "The true gap falls from 1,000 to nearly 0 within 100 milliseconds. The simulator goes along straight lines: from 1,000 to minus 1,500 at 50 milliseconds, to 2,250 at 100, to minus 3,375 at 150.")
    ax = _panel(f, (64, 22, 500, 290), (0, 158), (-3700, 2700), (10, 1000), (0, 50, 100, 150), (-3000, -2000, -1000, 0, 1000, 2000), fy=_thousands)
    sim = [1000 * (-1.5) ** k for k in range(4)]
    f.poly([(ax.X(50 * k), ax.Y(v)) for k, v in enumerate(sim)], "warn", None, 2.6)
    ax.plot(lambda t: 1000 * math.exp(-t / 20), "path", 3, domain=(0, 155))
    for k, v in enumerate(sim):
        ax.dot(50 * k, v, "warn")
    ax.dot(20, 0, "ink")
    ax.label(20, 0, "20 ms", "ink", 13, "end", dx=-8, dy=19, bold=True)
    ax.label(50, -1500, "−1,500", "warn", 13, dy=22, bold=True)
    ax.label(100, 2250, "2,250", "warn", 13, dy=-12, bold=True)
    ax.label(150, -3375, "−3,375", "warn", 13, "start", dx=10, bold=True)
    ax.label(143, 330, "the real motor", "path", 13, bold=True)
    ax.label(79, -3700, "milliseconds", "ink", 13, dy=34)
    ax.label(0, 2700, "gap, turns a minute", "ink", 13, "start", dx=12, dy=16)
    return f


@figure("gd-lines")
def _():
    f = Fig(640, 410, "Four lines on two log scales, with the step from a thousandth to 1. Lines 1 and 2 fall by two decades for each decade of the step, line 2 lying a little lower. Line 3 falls by three decades. Line 4 follows line 3 and then stays near one millionth.")
    sup = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
    ax = _panel(f, (66, 20, 510, 330), (-3.05, 0.1), (-10.2, 0.2), (1, 1), (-3, -2, -1, 0), (0, -2, -4, -6, -8, -10), fx=lambda v: {-3: "0.001", -2: "0.01", -1: "0.1", 0: "1"}[v], fy=lambda v: "1" if v == 0 else "10" + str(v).translate(sup))
    rest = lambda h, k: math.fsum(h**j / math.factorial(j) for j in range(k, 25))
    size = lambda v: math.log10(max(abs(v), 1e-12))
    grid = [-3 + 3 * i / 60 for i in range(61)]
    lines = (
        ("1", "path", lambda h: rest(h, 2)),
        ("2", "active", lambda h: rest(h, 2) - h * h / 3),
        ("3", "new", lambda h: rest(h, 3)),
    )
    for name, colour, miss in lines:
        f.poly([(ax.X(g), ax.Y(size(miss(10**g)))) for g in grid], colour, None, 2.8)
    dee = []
    for g in [-3 + 3 * i / 46 for i in range(47)]:
        h = 10**g
        dee.append((g, size(math.exp(h) - round(1 + h + h * h / 2, 6))))
    f.poly([(ax.X(u), ax.Y(v)) for u, v in dee], "warn", None, 2, dash=True)
    ax.label(-1.62, -3.05, "1", "path", 18, bold=True)
    ax.label(-1.3, -4.15, "2", "active", 18, bold=True)
    ax.label(-2.2, -8.1, "3", "new", 18, bold=True)
    ax.label(-2.5, -7.75, "4", "warn", 18, bold=True)
    ax.label(-1.5, -10.2, "the step h", "ink", 13, dy=36)
    ax.label(-3.05, 0.2, "the miss", "ink", 13, "start", dx=12, dy=16)
    return f


@figure("gd-cheb")
def _():
    f = Fig(620, 390, "The exponential from minus 1 to 1. The tangent at 0 lies below it and is 0.72 too low at the right end. The other line is 0.28 too low at both ends and 0.28 too high in the middle.")
    ax = _panel(f, (46, 20, 450, 320), (-1.08, 1.08), (-0.1, 2.95), (0.5, 0.5), (-1, -0.5, 0, 0.5, 1), (0, 1, 2))
    even = lambda x: 1.264279 + 1.175201 * x
    ax.plot(lambda x: 1 + x, "warn", 2.4, domain=(-1, 1))
    ax.plot(even, "path", 2.8, domain=(-1, 1))
    ax.plot(math.exp, "ink", 3, domain=(-1, 1))
    for x, y in ((-1, even(-1)), (0.16144, even(0.16144)), (1, even(1))):
        ax.seg(x, y, x, math.exp(x), "active", 4)
    ax.label(-1, 0.37, "0.28", "active", 13, "start", dx=-6, dy=-14, bold=True)
    ax.label(0.16144, 1.454, "0.28", "active", 13, "end", dx=0, dy=-12, bold=True)
    ax.label(1, 2.62, "0.28", "active", 13, "end", dx=-10, dy=-6, bold=True)
    ax.label(1, math.e, "the curve", "ink", 13, "start", dx=14, dy=-4, bold=True)
    ax.label(1, even(1), "the even line", "path", 13, "start", dx=14, dy=5, bold=True)
    ax.label(1, 2, "the tangent", "warn", 13, "start", dx=14, dy=4, bold=True)
    return f


@figure("gd-paper")
def _():
    f = Fig(700, 350, "Two pictures on log scales. For z = 1 the promise falls from 1 to about three millionths at r = 8, and the true miss runs just below it. For z = 8 the promise climbs from 8 to 416 and falls below 0.01 only at r = 23, while the true miss starts at 1 and falls below 0.01 at r = 15.")
    sup = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
    fy = lambda v: "1" if v == 0 else "10" + str(v).translate(sup)
    for left, z, top, xs, name in ((56, 1.0, 8, (0, 2, 4, 6, 8), "z = 1"), (404, 8.0, 25, (0, 5, 10, 15, 20, 25), "z = 8")):
        ax = _panel(f, (left, 40, 280, 250), (-top * 0.03, top * 1.04), (-6.4, 3.2), (xs[1], 1), xs, (2, 0, -2, -4, -6), fy=fy)
        ax.seg(-top * 0.03, 0, top * 1.04, 0, "muted", 1.6, dash=True)
        ax.seg(-top * 0.03, -2, top * 1.04, -2, "ink", 1.2, dash=True)
        term, terms = 1.0, []
        for k in range(1, 90):
            terms.append(term)
            term *= z / k
        bound = [(r, math.log10(terms[r + 1])) for r in range(top + 1)]
        true = [(r, math.log10(math.fsum(terms[r + 1:]) * math.exp(-z))) for r in range(top + 1)]
        for pts, colour in ((bound, "active"), (true, "path")):
            pts = [q for q in pts if q[1] > -6.4]
            f.poly([(ax.X(u), ax.Y(v)) for u, v in pts], colour, None, 2)
            for u, v in pts:
                f.dot(ax.X(u), ax.Y(v), colour, 3.4)
        f.text(left, 26, name, "ink", 15, "start", bold=True)
        f.text(left + 140, 326, "order r", "ink", 13)
        if z == 8:
            ax.label(12, 2.05, "the promise", "active", 13, "start", dx=8, dy=-6, bold=True)
            ax.label(14.5, -3.6, "the true miss", "path", 13, "end", dx=22, bold=True)
        else:
            ax.label(2.6, -0.8, "the promise", "active", 13, "start", dx=10, bold=True)
            ax.label(3.2, -3.5, "the true miss", "path", 13, "end", dx=6, bold=True)
    return f


# -- 11.8 stirling and asymptotic formulas ---------------------------------------


@figure("st-train")
def _():
    f = Fig(700, 330, "The sums for x = 10 with 1 to 30 terms. Up to about 22 terms they lie on the line of the true value 0.916. Then they swing: 1.4 with 25 terms, −7 with 28, 23 with 29, and −65 with 30 terms.")
    ax = _panel(f, (62, 30, 596, 236), (0, 31), (-72, 36), (5, 20), (1, 5, 10, 15, 20, 25, 30), (-60, -40, -20, 0, 20))
    ax.seg(0, 0.9156, 31, 0.9156, "done", 2)
    sums = _sums([(-1) ** k * math.factorial(k) / 10**k for k in range(30)])
    f.poly([(ax.X(k + 1), ax.Y(v)) for k, v in enumerate(sums)], "path", None, 1.8)
    for k, v in enumerate(sums):
        f.dot(ax.X(k + 1), ax.Y(v), "warn" if k == 29 else "path", 5.5 if k == 29 else 3.6)
    ax.label(1, 0.9156, "true value 0.9156", "done", 13, "start", dx=6, dy=-16, bold=True)
    ax.label(30, -65, "−65", "warn", 14, "end", dx=-12, bold=True)
    ax.label(10, 0.9156, "never more than ten", "ink", 13, "middle", dy=48, bold=True)
    ax.seg(10, -17, 10, -4, "ink", 1.6, arrow=True)
    f.text(360, 304, "number of terms", "ink", 13)
    return f


@figure("st-hill")
def _():
    f = Fig(700, 330, "Three hills with their tops at the height 1: for n = 4 with the top at 4, for n = 16 with the top at 16, for n = 49 with the top at 49. The dashed bells have the widths 2, 4 and 7. The bell fits badly for 4, better for 16, and well for 49.")
    ax = _panel(f, (50, 30, 610, 240), (0, 76), (0, 1.24), (10, 0.5), (0, 10, 20, 30, 40, 50, 60, 70), (0, 0.5, 1))
    for n, colour in ((4, "path"), (16, "done"), (49, "active")):
        hill = lambda t, n=n: math.exp(n * math.log(t / n) - (t - n)) if t > 0 else 0.0
        bell = lambda t, n=n: math.exp(-((t - n) ** 2) / (2 * n))
        w = math.sqrt(n)
        ax.plot(bell, "ink", 1.7, domain=(max(0, n - 3.6 * w), min(76, n + 3.6 * w)), dash=True)
        ax.plot(hill, colour, 2.6, domain=(0.001, min(76, n + 5.5 * w)))
        ax.seg(n, 0.607, n + w, 0.607, colour, 2.2)
        ax.label(n, 1, f"n = {n}", colour, 13.5, "middle", dx=14 if n == 4 else 0, dy=-28, bold=True)
        ax.label(n, 1, f"width {w:.0f}", colour, 12.5, "middle", dx=14 if n == 4 else 0, dy=-12)
    f.text(355, 306, "t", "ink", 13)
    return f


@figure("st-coins")
def _():
    f = Fig(700, 340, "The cosine to the powers 2, 10 and 100 over one full turn. All have the height 1 at 0, 180 and 360 degrees. The average heights are 0.5, 0.246 and 0.080, drawn as level lines. The hills get narrower as the power grows.")
    for k, (n, colour) in enumerate(((1, "path"), (5, "done"), (50, "active"))):
        ax = _panel(f, (44 + 222 * k, 54, 196, 210), (0, 360), (0, 1.1), (90, 0.5), (0, 180, 360), (0, 0.5, 1) if k == 0 else (), fx=lambda v: f"{v}°" if v else "0")
        g = lambda d, n=n: math.cos(math.radians(d)) ** (2 * n)
        pts = [(d / 2, g(d / 2)) for d in range(721)]
        ax.area([(0, 0), *pts, (360, 0)], colour)
        f.poly([(ax.X(u), ax.Y(v)) for u, v in pts], colour, None, 2.2)
        mean = math.comb(2 * n, n) / 4**n
        ax.seg(0, mean, 360, mean, "ink", 2, dash=True)
        f.text(44 + 222 * k + 98, 20, f"{2 * n} coins", colour, 14, bold=True)
        f.text(44 + 222 * k + 98, 39, f"average {mean:.3f}" if n > 1 else "average 0.5", "ink", 12.5)
    f.text(350, 304, "angle θ", "ink", 13)
    return f


@figure("st-sliver")
def _():
    f = Fig(700, 330, "A curve that bends downward, with straight lines from one whole number to the next below it. Between each line and the curve lies a thin sliver. The slivers get thinner from left to right.")
    ax = Axes(f, (50, 30, 610, 250), (0.6, 5.4), (0, 3.5), grid=(9, 9), ticks=(9, 9), xname="", yname="", tick_labels=False)
    g = lambda x: 0.7 + 3.2 * (1 - x**-0.9)
    for p in (1, 2, 3, 4):
        curve = [(p + i / 40, g(p + i / 40)) for i in range(41)]
        ax.area(curve, "warn")
        ax.area(curve, "warn")
        ax.seg(p, g(p), p + 1, g(p + 1), "ink", 1.8)
    ax.plot(g, "path", 2.6, domain=(0.84, 5.35))
    for p in (1, 2, 3, 4, 5):
        ax.seg(p, 0, p, g(p), "muted", 1.2, dash=True)
        ax.dot(p, g(p), "ink")
        f.text(ax.X(p), ax.Y(0) + 17, "p" if p == 1 else f"p + {p - 1}", "muted", 12.5)
    ax.label(1.25, 2.75, "sliver", "warn", 13.5, "middle", bold=True)
    ax.seg(1.25, 2.6, 1.45, 1.55, "warn", 1.4)
    ax.label(4.6, g(4.6), "ln x", "path", 14, "middle", dy=-18, bold=True)
    ax.label(3.05, 2.1, "the straight lines", "ink", 13, "start", bold=True)
    return f


@figure("st-stop")
def _():
    f = Fig(700, 340, "The sums of the series for x = 5, from one term to twelve. They swing around the true value 0.852, come nearest with five terms, swing wider again, and with eleven terms reach 1.10. The next one falls to 0.29.")
    ax = _panel(f, (60, 34, 600, 240), (0.4, 12.6), (0.55, 1.15), (1, 0.1), range(1, 13), (0.6, 0.7, 0.8, 0.9, 1.0, 1.1), fy=lambda v: f"{v:.1f}")
    s, pts = 0.0, []
    for k in range(12):
        s += (-1) ** k * math.factorial(k) / 5**k
        pts.append((k + 1, s))
    ax.seg(0.4, 0.852111, 12.6, 0.852111, "done", 2.2)
    cut = pts[:11]
    a, b = pts[10], pts[11]
    share = (a[1] - 0.56) / (a[1] - b[1])
    f.poly([(ax.X(u), ax.Y(v)) for u, v in cut + [(a[0] + share, 0.56)]], "path", None, 1.8)
    for u, v in cut:
        f.dot(ax.X(u), ax.Y(v), "active" if u == 5 else "path", 6 if u == 5 else 4.2)
    ax.label(5, 0.8704, "stop here", "active", 14, "middle", dy=-20, bold=True)
    ax.label(1.3, 0.852111, "true value 0.852", "done", 13, "start", dx=24, dy=-26, bold=True)
    ax.label(11.8, 0.62, "0.29", "path", 12.5, "start", dx=4, dy=8)
    f.text(360, 312, "number of terms", "ink", 13)
    return f


@figure("st-alarm")
def _():
    f = Fig(700, 340, "The right end of the bell, much enlarged. A dashed simple curve starts at the mark a = 2.5 at the same height and runs a little above the bell. The area under the bell beyond the mark is filled.")
    ax = _panel(f, (70, 34, 580, 240), (2.2, 3.9), (0, 0.036), (0.5, 0.01), (2.5, 3, 3.5), (0, 0.01, 0.02, 0.03), fy=lambda v: f"{v:.2f}" if v else "0")
    bell = lambda x: math.exp(-x * x / 2) / math.sqrt(2 * math.pi)
    a = 2.5
    ax.area([(a, 0), *[(a + i * 1.4 / 100, bell(a + i * 1.4 / 100)) for i in range(101)], (3.9, 0)], "warn")
    ax.plot(bell, "path", 2.6)
    ax.plot(lambda x: bell(a) * math.exp(-a * (x - a)), "ink", 1.8, domain=(a, 3.9), dash=True)
    ax.seg(a, 0, a, 0.031, "warn", 2.4)
    ax.label(a, 0.031, "the mark a", "warn", 13.5, "start", dx=9, bold=True)
    ax.label(2.3, bell(2.3), "the bell", "path", 13.5, "start", dx=12, dy=-6, bold=True)
    ax.seg(a, 0.0016, a + 1 / a, 0.0016, "ink", 2.2, arrow=True)
    ax.label(a + 0.17, 0.0037, "one step 1/a", "ink", 12.5, "middle", bold=True)
    ax.label(2.86, 0.0095, "falls like e to the −t", "ink", 13, "start", bold=True)
    f.text(360, 312, "distance from the middle, in widths of the bell", "ink", 13)
    return f


@figure("st-gates")
def _():
    f = Fig(700, 330, "Bars for the chance of each number of fans at gate A, from 440 to 560. They form a bell with the middle bar at 500 and the height 0.0252. A box of the width 40 and the same height has the same area.")
    ax = _panel(f, (66, 34, 590, 236), (440, 560), (0, 0.029), (20, 0.005), (440, 460, 480, 500, 520, 540, 560), (0, 0.005, 0.01, 0.015, 0.02, 0.025), fy=lambda v: f"{v:.3f}" if v else "0")
    p = [math.exp(math.lgamma(1001) - math.lgamma(k + 1) - math.lgamma(1001 - k) - 1000 * math.log(2)) for k in range(1001)]
    for k in range(441, 560):
        _column(ax, k - 0.42, k + 0.42, p[k], "active" if k == 500 else "path", 0.7)
    h, w = p[500], math.sqrt(500 * math.pi) / 2
    ax.seg(500 - w, 0, 500 - w, h, "ink", 1.8, dash=True)
    ax.seg(500 + w, 0, 500 + w, h, "ink", 1.8, dash=True)
    ax.seg(500 - w, h, 500 + w, h, "ink", 1.8, dash=True)
    ax.label(500, h, "0.0252", "active", 13.5, "middle", dy=-12, bold=True)
    ax.label(500 + w, 0.021, "a box about 40 wide", "ink", 13, "start", dx=10, bold=True)
    ax.label(500 + w, 0.0188, "with the same area", "ink", 13, "start", dx=10, bold=True)
    f.text(360, 308, "fans at gate A", "ink", 13)
    return f


@figure("st-lamp")
def _():
    f = Fig(700, 320, "Two pictures of the strength over the angle. On the left, for m = 45.3, a narrow hill and its bell lie on top of each other. On the right, for m = 1, the hill is the cosine. It ends at 90 degrees, while its bell lies above it and still has the height 0.29 there.")
    for left, m, name in ((50, 45.2776, "m = 45.3"), (394, 1.0, "m = 1")):
        ax = _panel(f, (left, 44, 270, 210), (-95, 95), (0, 1.1), (30, 0.5), (-90, -60, -30, 0, 30, 60, 90), (0, 0.5, 1), fx=lambda v: f"{v}°".replace("-", "−"))
        pts = [(d / 2, math.cos(math.radians(d / 2)) ** m) for d in range(-180, 181)]
        ax.area([*pts, (90, 0), (-90, 0)], "path")
        ax.plot(lambda d: math.exp(-m * math.radians(d) ** 2 / 2), "active", 2.4, dash=True, samples=300)
        f.poly([(ax.X(u), ax.Y(v)) for u, v in pts], "path", None, 2.4)
        f.text(left + 135, 19, name, "ink", 14, bold=True)
        if m == 1:
            ax.label(66, 0.66, "bell", "active", 13.5, "start", bold=True)
            ax.label(0, 0.45, "lamp", "path", 13.5, bold=True)
        else:
            ax.label(24, 0.62, "lamp and bell", "path", 13.5, "start", dx=-4, bold=True)
    f.text(350, 296, "angle from the axis", "ink", 13)
    return f


@figure("st-paper")
def _():
    f = Fig(700, 350, "One bar over the piece from p to p + 1. The curve rises from the left edge to the top right corner. The straight line between its ends runs below it. Under the curve lies the curved area. Above the straight line lies the triangle. Both overlap in the sliver between the line and the curve.")
    ax = Axes(f, (120, 30, 330, 270), (-0.12, 1.12), (0, 3.3), grid=(9, 9), ticks=(9, 9), xname="", yname="", tick_labels=False)
    lo, hi = 1.5, 2.9
    curve = [(i / 60, lo + (hi - lo) * (i / 60) + 1.15 * (i / 60) * (1 - i / 60)) for i in range(61)]
    ax.area([(0, 0), *curve, (1, 0)], "path")
    ax.area([(0, lo), (0, hi), (1, hi)], "done")
    ax.area(curve, "warn")
    ax.area(curve, "warn")
    f.poly([(ax.X(u), ax.Y(v)) for u, v in curve], "path", None, 2.8)
    ax.seg(0, lo, 1, hi, "ink", 1.8)
    for p, q in (((0, 0), (0, hi)), ((0, hi), (1, hi)), ((1, hi), (1, 0)), ((0, 0), (1, 0))):
        ax.seg(*p, *q, "ink", 2.2)
    f.text(ax.X(0), ax.Y(0) + 18, "p", "ink", 13.5)
    f.text(ax.X(1), ax.Y(0) + 18, "p + 1", "ink", 13.5)
    ax.label(0.5, 0.9, "area under the curve", "path", 14, bold=True)
    ax.label(0.27, 2.68, "triangle", "done", 14, bold=True)
    ax.label(1, hi, "log(p + 1)", "ink", 13.5, "start", dx=12, bold=True)
    ax.label(0, lo, "log p", "ink", 13.5, "end", dx=-10, bold=True)
    x, y = ax.X(0.62), ax.Y(lo + (hi - lo) * 0.62 + 0.13)
    f.line(x, y, 492, 180, "warn", 1.6)
    f.text(498, 180, "the sliver, in both", "warn", 14, "start", bold=True)
    f.text(498, 236, "bar = area + triangle − sliver", "ink", 13.5, "start", bold=True)
    return f


# -- 11.9 mixed practice ----------------------------------------------------------


@figure("mix11-tower")
def _():
    f = Fig(480, 380, "A tower of twelve cubes, seen from the front. The lowest has the side 1, the next ones get slowly smaller. The twelfth has the side 0.29, and the tower is 5.6 metres high.")
    unit, x, y = 58, 200, 354
    f.line(128, y, 460, y, "ink", 2)
    for n in range(1, 13):
        side = unit / math.sqrt(n)
        y -= side
        f.rect(x - side / 2, y, side, side, "path", "path", 1.6)
        if n < 5:
            f.text(x + unit / 2 + 16, y + side / 2, ("1 m", "0.71 m", "0.58 m", "0.50 m")[n - 1], "ink", 12.5, "start")
    f.text(x + 26, y + 6, "and so on, without end", "active", 13.5, "start", bold=True)
    for k in range(7):
        v = 354 - k * unit
        f.line(106, v, 114, v, "muted", 1.4)
        f.text(98, v, f"{k}", "muted", 12, "end")
    f.line(110, 354, 110, 354 - 6 * unit, "muted", 1.4)
    f.text(74, 180, "metres", "muted", 12.5, "end")
    return f


@figure("mix11-portrait")
def _():
    f = Fig(700, 360, "A thick wavy curve and three thinner lines A, B and C. All four meet at x = 1, y = 0.96. C is a straight line. A is a parabola that opens downwards. B turns twice and stays with the curve longest.")
    ax = _panel(f, (50, 24, 610, 296), (-2.6, 4.6), (-3.2, 3.2), (1, 1), range(-2, 5), range(-3, 4))
    ax.seg(-2.6, 0, 4.6, 0, "muted", 1.4)
    p, q = 2 * math.sin(0.5), 2 * math.cos(0.5)
    line = lambda x: p + q * (x - 1)
    para = lambda x: line(x) - p / 2 * (x - 1) ** 2
    cube = lambda x: para(x) - q / 6 * (x - 1) ** 3
    ax.plot(lambda x: 2 * math.sin(x - 0.5), "compare", 5, domain=(-2.6, 4.6))
    for g, colour, a, b in ((line, "ink", -1.34, 2.27), (para, "active", -1.0, 4.6), (cube, "path", -2.6, 3.42)):
        ax.plot(g, colour, 2.2, domain=(a, b))
    ax.label(2.27, line(2.27), "C", "ink", 16, "start", dx=8, bold=True)
    ax.label(3.7, para(3.7), "A", "active", 16, "start", dx=8, dy=-10, bold=True)
    ax.label(3.35, cube(3.35), "B", "path", 16, "end", dx=-10, bold=True)
    return f


@figure("mix11-robot")
def _():
    f = Fig(480, 340, "A path of forty straight pieces that starts at the origin. The first goes one metre towards 60 degrees, the next ones turn left and get shorter. They wind around a point on the vertical axis at the height 1.047.")
    ax = Axes(f, (30, 20, 380, 290), (-0.95, 1.15), (-0.12, 1.4827), grid=(0.5, 0.5), ticks=(0.5, 0.5), xname="", yname="", tick_labels=False)
    x = y = 0.0
    for n in range(1, 41):
        u, v = x + math.cos(n * math.pi / 3) / n, y + math.sin(n * math.pi / 3) / n
        ax.seg(x, y, u, v, "path", 2.4 if n < 7 else 1.6)
        if n < 8:
            ax.dot(u, v, "path")
        x, y = u, v
    ax.dot(0, 0, "ink")
    ax.dot(0, math.pi / 3, "active")
    ax.label(0, 0, "start", "ink", 13.5, "end", dx=-10, dy=-10, bold=True)
    ax.seg(0.62, 1.2472, 0.04, 1.06, "active", 1.5)
    ax.label(0.64, 1.2472, "the end, 1.047 m north", "active", 13.5, "start", bold=True)
    ax.label(0.25, 0.4330, "1 m", "path", 13, "start", dx=10, dy=6)
    ax.label(0.43, 1.0, "½ m", "path", 13, "start", dx=6)
    f.text(ax.X(1.02), ax.Y(0) + 16, "east", "muted", 12.5)
    f.text(ax.X(0) + 10, ax.Y(1.44), "north", "muted", 12.5, "start")
    return f


@figure("mix11-geiger")
def _():
    f = Fig(700, 330, "The reading of the counter over the true number of particles. It rises to 3,679 at 10,000 particles, then it falls. A level line at 1,000 meets the curve twice, at 1,118 and at 35,772.")
    ax = _panel(f, (70, 26, 586, 240), (0, 42000), (0, 4200), (10000, 1000), (0, 10000, 20000, 30000, 40000), (0, 1000, 2000, 3000, 4000), fx=_thousands, fy=_thousands)
    ax.plot(lambda n: n * math.exp(-n / 10000), "path", 2.8)
    ax.seg(0, 1000, 42000, 1000, "warn", 1.8, dash=True)
    for n in (1118.3, 35771.5):
        ax.dot(n, 1000, "warn")
        ax.seg(n, 1000, n, 0, "warn", 1.3, dash=True)
    ax.dot(10000, 10000 / math.e, "active")
    ax.label(10000, 10000 / math.e, "never more than 3,679", "active", 13.5, "start", dx=10, dy=-14, bold=True)
    ax.label(1118, 1000, "1,118", "warn", 13, "start", dx=8, dy=14, bold=True)
    ax.label(35771, 1000, "35,772", "warn", 13, "end", dx=-8, dy=14, bold=True)
    f.text(363, 304, "particles a second", "ink", 13)
    f.text(84, 14, "clicks a second", "ink", 13, "start")
    return f


# -- 11.10 paper lab ----------------------------------------------------------


@figure("lab11-flashes")
def _():
    f = Fig(660, 230, "Left: a body at rest sends out two equal arrows, one to each side. Right: the same body flies to the left. Its arrow to the right is half as long as before, its arrow to the left is twice as long.")
    for x, title in ((160, "seen from the body"), (485, "seen from the gliding system")):
        f.text(x, 26, title, "ink", 14.5, bold=True)
    y = 112
    for x, left, right in ((160, 60, 60), (500, 120, 30)):
        f.line(x - 14, y, x - 8 - left, y, "active", 4)
        f.head(x - 14, y, x - 16 - left, y, "active", 14)
        f.line(x + 14, y, x + 8 + right, y, "active", 4)
        f.head(x + 14, y, x + 16 + right, y, "active", 14)
        f.circle(x, y, 13, "path", "path", 2)
    f.text(116, 92, "½ L", "active", 13.5)
    f.text(204, 92, "½ L", "active", 13.5)
    f.line(520, 160, 440, 160, "muted", 1.8, arrow=True)
    f.text(480, 182, "the body moves", "muted", 13)
    f.text(160, 182, "the body rests", "muted", 13)
    f.line(330, 44, 330, 206, "muted", 1.2, dash=True)
    return f


@figure("lab11-books")
def _():
    f = Fig(640, 320, "Two pairs of columns. Before: the first book has 100, the second 137, which is 37 more. After: 98 and 134.5, which is 36.5 more.")
    base = 262
    for x, name, e, h, le, lh, gap in ((90, "before", 110, 220, "100", "137", "37"), (360, "after", 80, 176, "98", "134.5", "36.5")):
        f.rect(x, base - e, 62, e, "path", "path", 1.8)
        f.rect(x + 84, base - h, 62, e, "path", None, 0)
        f.rect(x + 84, base - e, 62, e, "path", "path", 1.8)
        f.rect(x + 84, base - h, 62, h - e, "active", "active", 1.8)
        f.text(x + 31, base - e - 9, le, "ink", 14, bold=True)
        f.text(x + 115, base - h - 9, lh, "ink", 14, bold=True)
        f.text(x + 31, base + 19, "E", "ink", 14)
        f.text(x + 115, base + 19, "H", "ink", 14)
        f.text(x + 73, base + 44, name, "muted", 14)
        f.text(x + 156, base - (e + h) / 2 + 5, gap + " more", "active", 14, "start", bold=True)
    f.line(60, base, 600, base, "ink", 1.8)
    return f


@figure("lab11-bracket")
def _():
    f = Fig(680, 340, "The curly bracket over the speed as a share of the speed of light. It starts flat, passes 0.25 at 0.6 and climbs steeply near 1. The curve one half b squared lies below it and reaches only 0.4 at 0.9. With the next term the curve reaches 0.65 at 0.9.")
    ax = _panel(f, (60, 26, 580, 256), (0, 1), (0, 1.4), (0.2, 0.2), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 0.2, 0.4, 0.6, 0.8, 1, 1.2, 1.4))
    ax.plot(lambda b: b * b / 2, "compare", 2.6)
    ax.plot(lambda b: b * b / 2 + 3 * b**4 / 8, "active", 2.6)
    ax.plot(lambda b: 1 / math.sqrt(1 - b * b) - 1, "path", 3.2, domain=(0, 0.9115))
    ax.label(0.885, 1.14, "the curly bracket", "path", 14, "end", dx=-12, bold=True)
    ax.label(0.9, 0.95, "two terms", "active", 14, "start", dx=2, bold=True)
    ax.label(0.86, 0.86**2 / 2, "one term", "compare", 14, "start", dx=-8, dy=24, bold=True)
    f.text(350, 318, "speed as a share of the speed of light", "ink", 13)
    return f


@figure("lab11-scale")
def _():
    f = Fig(700, 270, "A scale of masses from ten to the minus 15 to ten to the 12 kilograms. A phone battery, a litre of hot water and a gram of radium in a year lie between ten to the minus 13 and ten to the minus 10. The finest scales begin at ten to the minus 10. A large power station loses about one kilogram in a year, the Sun four billion kilograms a second.")
    X = lambda e: 40 + (e + 15) * 23
    f.line(30, 150, 676, 150, "ink", 2, arrow=True)
    for e in range(-15, 13, 3):
        f.line(X(e), 144, X(e), 156, "ink", 1.6)
        f.text(X(e), 176, "1 kg" if e == 0 else "10" + str(e).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")), "muted", 12.5)
    for e, up, name, colour, anchor, dx in ((-12.22, 86, "a phone battery, full to empty", "path", "start", -6), (-11.43, 60, "a litre of water, 20 to 100 °C", "path", "start", -6), (-10.39, 34, "a gram of radium in a year", "path", "start", -6), (0.02, 60, "a power station in a year", "active", "middle", 0), (9.63, 34, "the Sun in a second", "active", "end", 46)):
        f.dot(X(e), 150, colour, 5)
        f.line(X(e), 144, X(e), 150 - up + 4, colour, 1.3)
        f.text(X(e) + dx, 150 - up - 4, name, colour, 13, anchor)
    f.rect(X(-10), 196, 676 - X(-10), 12, "muted", "muted", 1, r=3)
    f.text(X(-10), 230, "the finest scales begin to feel something here", "muted", 13, "start")
    return f


@figure("lab11-arcs")
def _():
    f = Fig(700, 270, "A sine wave from minus 3.9 p to 3.9 p with a level line at 0.71. On the right it meets the wave at A, p minus A, 2p plus A and 3p minus A, on the left at minus p minus A, minus 2p plus A, minus 3p minus A and minus 4p plus A. A dashed line at 1 touches the tops.")
    p = math.pi
    ax = Axes(f, (30, 40, 640, 170), (-4.1 * p, 4.1 * p), (-1.35, 1.45), grid=(p, 1), ticks=(p, 5), xname="s", yname="", tick_labels=False)
    ax.plot(math.sin, "path", 2.6)
    ax.seg(-4.1 * p, 1, 4.1 * p, 1, "muted", 1.4, dash=True)
    h = math.sin(p / 4)
    ax.seg(-4.1 * p, h, 4.1 * p, h, "active", 2)
    for k, name, side in ((0.25, "A", "end"), (0.75, "p − A", "start"), (2.25, "2p + A", "end"), (2.75, "3p − A", "start"), (-1.25, "−p − A", "start"), (-1.75, "−2p + A", "end"), (-3.25, "−3p − A", "start"), (-3.75, "−4p + A", "end")):
        ax.seg(k * p, h, k * p, 0, "warn", 1.2, dash=True)
        ax.dot(k * p, h, "warn")
        ax.label(k * p, -1.35, name, "warn", 12, side, dy=26, dx=10 if side == "end" else -10)
    for k in (-3, -2, -1, 1, 2, 3):
        ax.label(k * p, 0, {1: "p", -1: "−p"}.get(k, f"{k}p".replace("-", "−")), "muted", 12, "start", dx=5, dy=14 if k % 2 == 0 else -10)
    ax.label(-4.1 * p, 1, "y = 1", "muted", 12.5, "start", dx=2, dy=-10)
    return f


def _euler(s, n):
    v = 1.0
    for k in range(1, n + 1):
        v *= 1 - (s / (k * math.pi)) ** 2
    return v


@figure("lab11-product")
def _():
    f = Fig(700, 350, "The sine divided by its angle from 0 to 12, falling from 1 through zeros at 3.14, 6.28 and 9.42. The product with one factor leaves the picture after its first zero. With three factors it follows through three zeros and then drops. With ten factors it swings a little too far but keeps all zeros.")
    ax = _panel(f, (56, 24, 610, 280), (0, 12), (-0.8, 1.1), (1, 0.2), range(0, 13), (-0.8, -0.4, 0, 0.4, 0.8), fy=lambda v: show(v, 1))
    ax.seg(0, 0, 12, 0, "ink", 1.4)
    ax.plot(lambda s: math.sin(s) / s if s else 1.0, "muted", 6)
    ax.plot(lambda s: _euler(s, 1), "warn", 2, domain=(0, 4.21))
    ax.plot(lambda s: _euler(s, 3), "active", 2, domain=(0, 9.76))
    ax.plot(lambda s: _euler(s, 10), "path", 2)
    ax.label(4.2, -0.72, "1 factor", "warn", 13.5, "end", dx=-10, bold=True)
    ax.label(9.72, -0.7, "3 factors", "active", 13.5, "end", dx=-10, bold=True)
    ax.label(10.9, 0.0, "10 factors", "path", 13.5, "middle", dy=26 if _euler(10.9, 10) > 0 else -26, bold=True)
    ax.label(1.9, math.sin(1.9) / 1.9, "sin s / s", "ink", 13.5, "start", dx=16, dy=-14, bold=True)
    return f


@figure("lab11-impostor")
def _():
    f = Fig(680, 330, "Two curves from minus 6.5 to 6.5 with the value 1 at 0 and the zeros at plus and minus 3.14 and 6.28. The sine divided by its angle dips to minus 0.22 between the zeros, the other curve dips to minus 1.6.")
    ax = _panel(f, (50, 24, 600, 280), (-6.6, 6.6), (-1.8, 1.3), (1, 0.5), range(-6, 7), (-1.5, -1, -0.5, 0, 0.5, 1), fy=lambda v: show(v, 1))
    ax.seg(-6.6, 0, 6.6, 0, "ink", 1.4)
    g = lambda s: math.sin(s) / s if s else 1.0
    ax.plot(g, "path", 3)
    ax.plot(lambda s: math.exp(s * s / 12) * g(s), "warn", 3)
    for k in (-2, -1, 1, 2):
        ax.dot(k * math.pi, 0, "ink")
    ax.dot(0, 1, "ink")
    ax.label(4.6, g(4.6), "sin s / s", "path", 14, "middle", dy=26, bold=True)
    ax.label(3.72, -1.0, "the impostor", "warn", 14, "end", dx=-14, bold=True)
    return f


@figure("lab11-orchard")
def _():
    f = Fig(420, 400, "A square grid of 20 by 20 places. 255 of the 400 are filled dots, scattered in a pattern with rows and lanes. The others are small and hollow. No filled dot has another dot on the straight line between itself and the lower left corner.")
    a, x0, y0 = 17.5, 40, 366
    f.line(x0, y0, x0 + 21 * a, y0, "ink", 1.6)
    f.line(x0, y0, x0, y0 - 20.8 * a, "ink", 1.6)
    for i in range(1, 21):
        for j in range(1, 21):
            x, y = x0 + i * a, y0 - j * a
            if math.gcd(i, j) == 1:
                f.dot(x, y, "path", 5)
            else:
                f.hollow(x, y, "muted", 2.4)
    f.dot(x0, y0, "active", 6)
    f.text(x0 - 4, y0 + 22, "you", "active", 13.5, bold=True)
    for k in (5, 10, 15, 20):
        f.text(x0 + k * a, y0 + 20, str(k), "muted", 12)
        f.text(x0 - 10, y0 - k * a + 4, str(k), "muted", 12, "end")
    return f
