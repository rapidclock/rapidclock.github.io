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
