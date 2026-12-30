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
