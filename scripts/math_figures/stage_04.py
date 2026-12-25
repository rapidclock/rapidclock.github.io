"""Figures of Stage 4, Exponentials, logarithms and power laws."""

from __future__ import annotations

import math

from . import Axes, Fig, figure, n, show  # noqa: F401
from .stage_03 import curve, thousands  # noqa: F401

# -- 4.1 exponential growth and decay -----------------------------------------


@figure("exp-iodine")
def _():
    f = Fig(660, 320, "The share of iodine-131 that is left, in percent, against the time in days from 0 to 60. A curve starts at 100, passes 50 at 8 days, 25 at 16 days, 12.5 at 24 days and comes close to the axis without touching it. A dashed straight line runs from 100 at day 0 through 50 at day 8 down to 0 at day 16.")
    ax = Axes(f, (70, 30, 540, 234), (0, 62), (0, 108), grid=(4, 10), ticks=(8, 20), xname="", yname="")
    f.text(610, 306, "days", "ink", 12.5, "end")
    f.text(82, 18, "percent left", "ink", 12.5, "start")
    ax.seg(0, 100, 16, 0, "warn", 1.8, dash=True)
    ax.label(13.76, 14, "gone by day 16?", "warn", 12.5, anchor="end", dx=-8, dy=4)
    ax.plot(lambda t: 100 * 0.5 ** (t / 8), "path", 2.8, domain=(0, 62))
    for k in range(0, 8):
        ax.dot(8 * k, 100 * 0.5**k, "path")
    ax.label(8, 50, "50", "path", 12.5, anchor="start", dx=9, dy=-6)
    ax.label(16, 25, "25", "path", 12.5, anchor="start", dx=9, dy=-6)
    ax.label(24, 12.5, "12.5", "path", 12.5, anchor="start", dx=7, dy=-8)
    ax.label(56, 0.78, "0.78", "path", 12.5, anchor="middle", dx=0, dy=-12)
    return f


@figure("exp-add-multiply")
def _():
    f = Fig(660, 300, "Two graphs that start together at 1. A straight line rises to 3.5 after 50 steps. A curve stays close to the line for the first ten steps, then bends upwards and reaches 11.5 after 50 steps.")
    ax = Axes(f, (70, 30, 540, 214), (0, 52), (0, 12.5), grid=(5, 1), ticks=(10, 2), xname="", yname="")
    f.text(610, 286, "steps", "ink", 12.5, "end")
    ax.plot(lambda t: 1 + 0.05 * t, "compare", 2.4, domain=(0, 50))
    ax.plot(lambda t: 1.05**t, "path", 2.8, domain=(0, 50))
    ax.label(50, 3.5, "adds 5% of the start: 3.5", "compare", 12.5, anchor="end", dx=-4, dy=20)
    ax.label(50, 11.47, "adds 5% of what is there: 11.5", "path", 12.5, anchor="end", dx=-16, dy=4)
    ax.dot(50, 3.5, "compare")
    ax.dot(50, 1.05**50, "path")
    return f


@figure("exp-half-step")
def _():
    f = Fig(660, 170, "A time line from day 0 to day 8. One long arrow above it goes from day 0 to day 8 and is marked times 0.5. Two shorter arrows below it go from day 0 to day 4 and from day 4 to day 8, each marked times 0.707. Under the line the amounts are 100 at day 0, 70.7 at day 4 and 50 at day 8.")
    x0, x1, xm, y = 110, 550, 330, 86
    f.line(x0 - 30, y, x1 + 40, y, "ink", 1.6, arrow=True)
    for x, lab, amt in ((x0, "day 0", "100"), (xm, "day 4", "70.7"), (x1, "day 8", "50")):
        f.line(x, y - 6, x, y + 6, "ink", 1.6)
        f.text(x, y + 26, lab, "muted", 12.5)
        f.text(x, y + 50, amt, "ink", 15, bold=True)
    f.line(x0 + 6, y - 46, x1 - 6, y - 46, "path", 2.2, arrow=True)
    f.text((x0 + x1) / 2, y - 56, "× 0.5", "path", 14, bold=True)
    f.line(x0 + 6, y - 16, xm - 6, y - 16, "done", 2.2, arrow=True)
    f.line(xm + 6, y - 16, x1 - 6, y - 16, "done", 2.2, arrow=True)
    f.text((x0 + xm) / 2, y - 24, "× 0.707", "done", 13.5, bold=True)
    f.text((xm + x1) / 2, y - 24, "× 0.707", "done", 13.5, bold=True)
    return f


@figure("exp-shapes")
def _():
    f = Fig(660, 320, "Five curves that all pass through the point 0, 1. Three rise to the right, the steepest for the factor 3, then 2, then 1.5. Two fall to the right, for the factors one half and one third; they are the mirror images of the curves for 2 and 3. Every curve comes close to the horizontal axis on one side and never touches it.")
    ax = Axes(f, (70, 24, 540, 250), (-3.2, 3.2), (0, 8.6), grid=(1, 1), ticks=(1, 2), xname="*t*", yname="")
    for b, col in ((3, "compare"), (2, "path"), (1.5, "done")):
        ax.plot(lambda t, b=b: b**t, col, 2.6)
        ax.plot(lambda t, b=b: b ** (-t), col, 1.6, dash=True) if b != 1.5 else None
    ax.label(1.9, 3**1.9, "*b* = 3", "compare", 13, anchor="end", dx=-8, dy=0)
    ax.label(2.9, 2**2.9, "*b* = 2", "path", 13, anchor="end", dx=-8, dy=-4)
    ax.label(3.1, 1.5**3.1, "*b* = 1.5", "done", 13, anchor="end", dx=-2, dy=-12)
    ax.label(-1.9, 3**1.9, "*b* = 1/3", "compare", 13, anchor="start", dx=8, dy=0)
    ax.label(-2.9, 2**2.9, "*b* = 1/2", "path", 13, anchor="start", dx=10, dy=-4)
    ax.dot(0, 1, "ink")
    return f


@figure("exp-doubling")
def _():
    f = Fig(660, 320, "A rising exponential curve through the points 0 and 5, 3 and 10, 6 and 20, 9 and 40. Dashed steps show that each move of 3 units to the right doubles the height: from 5 to 10, from 10 to 20 and from 20 to 40.")
    ax = Axes(f, (70, 24, 540, 250), (0, 10.4), (0, 46), grid=(1, 5), ticks=(3, 10), xname="*t*", yname="")
    fn = lambda t: 5 * 2 ** (t / 3)  # noqa: E731
    ax.plot(fn, "path", 2.8, domain=(0, 9.6))
    for k in range(3):
        t0, t1 = 3 * k, 3 * k + 3
        ax.seg(t0, fn(t0), t1, fn(t0), "done", 1.6, dash=True)
        ax.seg(t1, fn(t0), t1, fn(t1), "done", 1.6, dash=True)
        ax.label((t0 + t1) / 2, fn(t0), "3", "done", 12.5, dy=16)
        ax.label(t1, (fn(t0) + fn(t1)) / 2, "× 2", "done", 12.5, anchor="start", dx=8, dy=4, bold=True)
    for k in range(4):
        ax.dot(3 * k, fn(3 * k), "path")
    return f


@figure("exp-level")
def _():
    f = Fig(660, 250, "Two small graphs. In the left one a curve starts high and falls, quickly at first and then ever more slowly, towards a dashed horizontal line that it does not reach. In the right one a curve starts low and rises, quickly at first and then ever more slowly, towards a dashed horizontal line from below.")
    for i, (fn, title, sub) in enumerate(((lambda t: 1.2 + 3.2 * 0.62**t, "falls towards a level", "the gap to the level shrinks by a constant factor"), (lambda t: 4.2 - 3.4 * 0.62**t, "rises towards a level", "the gap to the level shrinks by a constant factor"))):
        x0 = 30 + 320 * i
        ax = Axes(f, (x0, 36, 280, 160), (0, 8), (0, 5), grid=1, ticks=0, xname="", yname="", tick_labels=False)
        lvl = 1.2 if i == 0 else 4.2
        ax.seg(0, lvl, 8, lvl, "warn", 1.5, dash=True)
        ax.label(7.9, lvl, "the level *L*", "warn", 12.5, anchor="end", dy=17 if i == 0 else -8)
        ax.plot(fn, "path", 2.8, domain=(0, 8))
        f.text(x0 + 140, 22, title, "ink", 13.5, bold=True)
        f.text(x0 + 140, 226, sub, "muted", 13)
    return f


@figure("exp-reservoir")
def _():
    f = Fig(660, 320, "The water use of a city in millions of cubic metres against the years from now. A curve starts at 40, passes about 80 after 20 years and crosses a horizontal line at 100 after about 27 years. A dashed straight line also starts at 40 and reaches 100 only after about 43 years.")
    ax = Axes(f, (70, 30, 540, 234), (0, 48), (0, 165), grid=(5, 20), ticks=(10, 40), xname="", yname="")
    f.text(610, 306, "years from now", "ink", 12.5, "end")
    f.text(82, 18, "millions of cubic metres a year", "ink", 12.5, "start")
    ax.seg(0, 100, 48, 100, "warn", 1.8)
    ax.label(1, 100, "the supply: 100", "warn", 12.5, anchor="start", dy=-8)
    ax.seg(0, 40, 46, 40 + 1.4 * 46, "compare", 1.8, dash=True)
    ax.plot(lambda t: 40 * 1.035**t, "path", 2.8, domain=(0, 41))
    ax.dot(26.64, 100, "path")
    ax.dot(42.86, 100, "compare", hollow=True)
    ax.label(26.64, 100, "after 27 years", "path", 12.5, anchor="end", dx=-8, dy=-9)
    ax.label(42.86, 100, "the line: 43 years", "compare", 12.5, anchor="end", dx=-10, dy=36)
    return f


@figure("exp-coffee")
def _():
    f = Fig(660, 320, "The temperature of a cup of coffee against the minutes, from 0 to 60. Four measured points at 0, 5, 10 and 15 minutes fall from 90 to about 56 degrees. A solid curve through them flattens out just above a dashed horizontal line at 20 degrees, the room. A dashed curve through the first two points keeps falling, crosses the room line after about 45 minutes and reaches about 12 degrees after an hour.")
    ax = Axes(f, (70, 30, 540, 234), (0, 63), (0, 100), grid=(5, 10), ticks=(10, 20), xname="", yname="")
    f.text(610, 306, "minutes", "ink", 12.5, "end")
    f.text(82, 18, "temperature in °C", "ink", 12.5, "start")
    ax.seg(0, 20, 63, 20, "muted", 1.6, dash=True)
    ax.label(1, 20, "the room: 20", "muted", 12.5, anchor="start", dy=16)
    ax.plot(lambda t: 90 * (76 / 90) ** (t / 5), "warn", 1.8, domain=(0, 62), dash=True)
    ax.plot(lambda t: 20 + 70 * 0.8 ** (t / 5), "path", 2.8, domain=(0, 62))
    for t, v in ((0, 90), (5, 76), (10, 64.8), (15, 55.84)):
        ax.dot(t, v, "done")
    ax.label(60, 90 * (76 / 90) ** 12, "the readings shrink: 12", "warn", 12.5, anchor="end", dx=-6, dy=16)
    ax.label(60, 20 + 70 * 0.8**12, "the gap to the room shrinks: 25", "path", 12.5, anchor="end", dx=-6, dy=-22)
    return f
