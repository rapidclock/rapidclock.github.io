"""Figures of Stage 14, Probability and statistics."""

from __future__ import annotations

import math
import random

from . import Axes, Fig, figure, show
from .stage_12 import _Open
from .stage_13 import _bell_at, _curve, _plate, _under


# -- 14.1 outcomes, events and the rules of probability ----------------------------


def _grid(f, x, y, size, colour_of):
    """The 36 throws of two dice as squares, blue die to the right, red die upwards."""
    for i in range(6):
        for j in range(6):
            c = colour_of(i + 1, j + 1)
            f.rect(x + i * size + 2, y + (5 - j) * size + 2, size - 4, size - 4, c or "muted", c, 1.8 if c else 0.9)
            f.text(x + (i + 0.5) * size, y + (5.5 - j) * size, str(i + j + 2), c or "muted", 13.5, bold=bool(c))
    for k in range(6):
        f.text(x + (k + 0.5) * size, y + 6 * size + 14, str(k + 1), "ink", 13)
        f.text(x - 12, y + (5.5 - k) * size, str(k + 1), "ink", 13)


@figure("pb-grid")
def _():
    f = Fig(600, 300, "A square of six by six small squares, one for each throw of two dice, with the sum written in it. The six squares with the sum 7 lie on a line that falls from the upper left to the lower right. The last column and the top row, together eleven squares, hold the throws with at least one six.")
    _grid(f, 66, 16, 40, lambda i, j: "active" if i + j == 7 else ("path" if 6 in (i, j) else None))
    f.text(186, 286, "blue die", "ink", 13.5)
    f.text(24, 136, "red", "ink", 13.5)
    f.text(24, 153, "die", "ink", 13.5)
    f.rect(342, 64, 18, 18, "active", "active", 1.8)
    f.text(370, 73, "the sum is 7: 6 of 36", "active", 14, "start", bold=True)
    f.rect(342, 104, 18, 18, "path", "path", 1.8)
    f.text(370, 113, "at least one six:", "path", 14, "start", bold=True)
    f.text(370, 134, "these 9, and (1, 6), (6, 1)", "path", 14, "start")
    f.text(342, 184, "Number in a square:", "ink", 13.5, "start")
    f.text(342, 204, "the sum of the two dice", "ink", 13.5, "start")
    return f


@figure("pb-overlap")
def _():
    f = Fig(520, 210, "A frame with two overlapping areas, A on the left and B on the right. The part that both share is marked as A and B.")
    f.rect(12, 12, 496, 186, "ink", None, 1.4)
    f.rect(70, 48, 230, 112, "path", "path", 2.4)
    f.rect(220, 68, 210, 112, "active", "active", 2.4)
    f.rect(220, 68, 80, 92, "done", "done", 2.4)
    f.text(140, 104, "A", "path", 18, bold=True)
    f.text(372, 126, "B", "active", 18, bold=True)
    f.text(260, 105, "A and", "done", 13.5, bold=True)
    f.text(260, 123, "B", "done", 13.5, bold=True)
    f.text(470, 34, "neither", "muted", 13.5)
    return f


@figure("pb-tree")
def _():
    f = Fig(620, 268, "A tree with two steps. First bulb: dead with 3 tenths, good with 7 tenths. After a dead one: dead with 2 ninths, good with 7 ninths. After a good one: dead with 3 ninths, good with 6 ninths. At the ends stand 6, 21, 21 and 42 ninetieths.")
    y1 = {"dead": 74, "good": 194}
    ends = [("dead", "dead", 40, "2/9", "3/10 · 2/9 = 6/90"), ("dead", "good", 104, "7/9", "3/10 · 7/9 = 21/90"), ("good", "dead", 164, "3/9", "7/10 · 3/9 = 21/90"), ("good", "good", 228, "6/9", "7/10 · 6/9 = 42/90")]
    f.text(152, 14, "first bulb", "muted", 13)
    f.text(338, 14, "second bulb", "muted", 13)
    for name, share in (("dead", "3/10"), ("good", "7/10")):
        c = "warn" if name == "dead" else "done"
        f.line(24, 134, 122, y1[name], c, 2.6)
        f.text(60, (134 + y1[name]) / 2 + (-14 if name == "dead" else 16), share, c, 14, bold=True)
        f.text(152, y1[name], name, c, 15, bold=True)
    for a, b, y, share, end in ends:
        c = "warn" if b == "dead" else "done"
        f.line(182, y1[a], 306, y, c, 2.6)
        f.text(238, (y1[a] + y) / 2 + (-12 if y < y1[a] else 14), share, c, 14, bold=True)
        f.text(338, y, b, c, 15, bold=True)
        f.text(388, y, end, "active" if a == b == "dead" else "ink", 14, "start", bold=a == b == "dead")
    f.dot(24, 134, "ink", 5)
    return f


@figure("pb-alarm")
def _():
    f = Fig(620, 290, "The chance of an alarm against the number of nights, from 0 to 60. A straight line rises through 1 at 25 nights. The exact curve starts along it, bends and reaches 0.70 at 30 nights and 0.91 at 60. A third line stays close to 0.")
    ax = _Open(f, (52, 16, 430, 218), (0, 60), (0, 1.18))
    for v in (0, 0.5, 1):
        ax.seg(0, v, 60, v, "ink" if v in (0, 1) else "muted", 1.4 if v == 0 else 1, dash=v > 0)
        f.text(42, ax.Y(v), show(v), "muted", 13, "end")
    for k in range(0, 61, 10):
        f.text(ax.X(k), 251, str(k), "muted", 13)
    f.text(ax.X(30), 274, "nights", "ink", 13.5)
    ax.seg(0, 0, 29.5, 1.18, "warn", 2.4, dash=True)
    _curve(ax, lambda n: 1 - 0.999 ** (40 * n), 0, 60, "path", 3)
    _curve(ax, lambda n: 1 - 0.999**n, 0, 60, "done", 2.4)
    f.dot(ax.X(30), ax.Y(1 - 0.999**1200), "path", 5)
    f.text(ax.X(31), ax.Y(0.6), "0.70 after a month", "path", 14, "start", bold=True)
    f.text(ax.X(31), ax.Y(1.11), "the sum: 40 · n/1000", "warn", 14, "start", bold=True)
    f.text(ax.X(26), ax.Y(0.13), "all go off together", "done", 14, "start", bold=True)
    f.text(ax.X(60) + 8, ax.Y(0.91), "exact", "path", 14, "start", bold=True)
    return f


@figure("pb-pump")
def _():
    f = Fig(560, 180, "A chain from left to right: the box electricity with 0.98, then two boxes one above the other, pump 1 and pump 2 with 0.90 each, then the village.")
    f.line(20, 90, 60, 90, "ink", 2.4)
    f.rect(60, 62, 130, 56, "warn", "warn", 2.4)
    f.text(125, 81, "electricity", "warn", 14, bold=True)
    f.text(125, 101, "0.98", "warn", 14)
    f.line(190, 90, 230, 90, "ink", 2.4)
    f.poly([(230, 90), (230, 42), (270, 42)], "ink", None, 2.4)
    f.poly([(230, 90), (230, 138), (270, 138)], "ink", None, 2.4)
    for y, name in ((42, "pump 1"), (138, "pump 2")):
        f.rect(270, y - 28, 110, 56, "path", "path", 2.4)
        f.text(325, y - 9, name, "path", 14, bold=True)
        f.text(325, y + 11, "0.90", "path", 14)
        f.poly([(380, y), (420, y), (420, 90)], "ink", None, 2.4)
    f.line(420, 90, 466, 90, "ink", 2.4, arrow=True)
    f.text(472, 90, "the village", "done", 14.5, "start", bold=True)
    return f


@figure("pb-galileo")
def _():
    f = Fig(600, 250, "Sixteen columns for the sums 3 to 18 of three dice. Their heights are 1, 3, 6, 10, 15, 21, 25, 27, 27, 25, 21, 15, 10, 6, 3, 1. The columns for 9 and 10 are marked.")
    ways = [1, 3, 6, 10, 15, 21, 25, 27, 27, 25, 21, 15, 10, 6, 3, 1]
    for k, n in enumerate(ways):
        s, x, h = k + 3, 18 + 35.5 * k, 6.6 * n
        c = "active" if s == 10 else ("warn" if s == 9 else "path")
        f.rect(x, 206 - h, 28, h, c, c, 1.8)
        f.text(x + 14, 206 - h - 12, str(n), c, 13.5, bold=s in (9, 10))
        f.text(x + 14, 221, str(s), "ink", 13)
    f.line(12, 206, 588, 206, "ink", 1.4)
    f.text(300, 241, "sum of three dice", "ink", 13.5)
    return f


@figure("pb-round")
def _():
    f = Fig(280, 236, "Four dice at the corners of a square, A, B, C and D. Arrows run from A to B, from B to C, from C to D and from D back to A, each with the number two thirds.")
    at = {"A": (52, 46), "B": (228, 46), "C": (228, 190), "D": (52, 190)}
    sides = {"A": ("4 4 4", "4 0 0"), "B": ("3 3 3", "3 3 3"), "C": ("6 6 2", "2 2 2"), "D": ("5 5 5", "1 1 1")}
    for n, (x, y) in at.items():
        f.rect(x - 36, y - 32, 72, 64, "path", "path", 2.2)
        f.text(x, y - 18, n, "path", 15, bold=True)
        f.text(x, y + 3, sides[n][0], "ink", 13)
        f.text(x, y + 19, sides[n][1], "ink", 13)
    for a, b, (dx, dy) in (("A", "B", (0, -13)), ("B", "C", (-15, 0)), ("C", "D", (0, -13)), ("D", "A", (15, 0))):
        (x1, y1), (x2, y2) = at[a], at[b]
        w, h = (40 if x2 != x1 else 0) * (1 if x2 > x1 else -1), (36 if y2 != y1 else 0) * (1 if y2 > y1 else -1)
        f.line(x1 + w, y1 + h, x2 - w, y2 - h, "active", 3, arrow=True)
        f.text((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, "⅔", "active", 15, bold=True)
    return f


@figure("pb-hash")
def _():
    f = Fig(284, 238, "Seven shingles in a random order, one below the other. Three of them belong to both texts and four only to B. In this order the first one belongs to both texts.")
    rows = [("rose is a", 1), ("flower which is", 0), ("a rose is", 1), ("is a flower", 0), ("which is a", 0), ("is a rose", 1), ("a flower which", 0)]
    for k, (name, both) in enumerate(rows):
        y = 34 + 28 * k
        c = "active" if both else "path"
        f.rect(34, y - 11, 140, 23, c, c if k == 0 else None, 2.4 if k == 0 else 1.3)
        f.text(104, y + 1, name, c, 13.5, bold=k == 0)
        f.text(22, y + 1, str(k + 1), "muted", 13)
        f.text(186, y + 1, "in A and B" if both else "only in B", c, 13.5, "start")
    f.text(104, 12, "a random order", "ink", 13.5)
    return f
