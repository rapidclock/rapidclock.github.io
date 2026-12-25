"""Figures of Stage 3, Functions."""

from __future__ import annotations

import math

from . import Axes, Fig, figure, n, show  # noqa: F401

LEAFLET = [(0, 0), (1, 5.6), (2, 8.0), (3, 8.4), (4, 7.7), (6, 5.5), (8, 3.6), (12, 1.4)]


def curve(ax, points, colour="path", width=2.5, dash=False, closed=False):
    """A line through data points given in the coordinates of the axes."""
    ax.f.poly([(ax.X(x), ax.Y(y)) for x, y in points], colour, None, width, closed=closed, dash=dash)


def small_axes(f, x, y, size, r=3.0, name=None):
    ax = Axes(f, (x, y, size, size), (-r, r), (-r, r), grid=1, ticks=0, xname="", yname="", tick_labels=False)
    if name:
        f.text(x + 4, y + 14, name, "ink", 15, "start", bold=True)
    return ax


# -- what a function is -------------------------------------------------------


@figure("functions-leaflet")
def _():
    f = Fig(660, 300, "A graph with the time in hours from 0 to 12 on the horizontal axis and the concentration from 0 to 9 on the vertical axis. Eight points rise steeply to 8.4 at 3 hours and fall slowly to 1.4 at 12 hours. A vertical dashed line at 3 hours meets one point. A horizontal dashed line at 5.5 meets the point at 6 hours and crosses the rising part just before 1 hour.")
    ax = Axes(f, (70, 30, 500, 220), (0, 12.6), (0, 9.5), grid=(1, 1), ticks=(2, 2), xname="", yname="mg/L")
    f.text(570, 284, "hours after the tablet", "ink", 13, "end")
    curve(ax, LEAFLET, "muted", 1.5, dash=True)
    ax.seg(3, 0, 3, 8.4, "done", 1.8, dash=True)
    ax.seg(0, 5.5, 12.6, 5.5, "warn", 1.8, dash=True)
    for t, c in LEAFLET:
        ax.dot(t, c, "path")
    ax.dot(3, 8.4, "done", "one answer: 8.4", dx=10, dy=-10)
    ax.dot(6, 5.5, "warn", "5.5 at 6 hours", dx=10, dy=-10)
    ax.dot(5.5 / 5.6, 5.5, "warn", "and here", dx=12, dy=20, hollow=True)
    return f


@figure("functions-machine")
def _():
    f = Fig(660, 170, "Left: a box named f. An arrow labelled x, the input, goes in, and an arrow labelled f of x, the output, comes out. Right: a box from which two arrows leave for one input, to the outputs 0.98 and 6. It is crossed out: not a function.")
    f.rect(120, 50, 110, 70, "path", "active", 2.2, r=10)
    f.text(175, 93, "*f*", "path", 26, bold=True)
    f.line(30, 85, 112, 85, "ink", 2, arrow=True)
    f.line(238, 85, 322, 85, "ink", 2, arrow=True)
    f.text(66, 72, "*x*", "ink", 17)
    f.text(66, 108, "input", "muted", 12.5)
    f.text(280, 72, "*f*(*x*)", "ink", 17)
    f.text(280, 108, "output", "muted", 12.5)
    f.text(175, 142, "one input, exactly one output", "path", 13, bold=True)
    f.rect(470, 50, 90, 70, "warn", "warn", 2, r=10)
    f.line(398, 85, 462, 85, "ink", 2, arrow=True)
    f.text(426, 72, "5.5", "ink", 15)
    f.line(568, 76, 624, 56, "ink", 2, arrow=True)
    f.line(568, 94, 624, 114, "ink", 2, arrow=True)
    f.text(640, 56, "0.98", "ink", 14)
    f.text(634, 120, "6", "ink", 14)
    f.line(478, 58, 552, 112, "warn", 2.4)
    f.line(552, 58, 478, 112, "warn", 2.4)
    f.text(515, 142, "two outputs: not a function", "warn", 13, bold=True)
    return f


@figure("functions-vertical-line")
def _():
    f = Fig(660, 290, "Two graphs. Left: a curve that rises, falls and rises again. A vertical dashed line meets it in one point. Right: a parabola lying on its side, opening to the right. A vertical dashed line at x equals 4 meets it in two points, at heights 2 and minus 2.")
    a = Axes(f, (40, 30, 250, 220), (-4, 6), (-4, 4.8), grid=1, ticks=2)
    g = lambda x: 0.12 * (x + 2.5) * (x - 1) * (x - 4.5) + 1  # noqa: E731
    a.plot(g, "path")
    a.seg(-1, -4, -1, 4.8, "done", 1.8, dash=True)
    a.dot(-1, g(-1), "done", "one point", dx=12, dy=-12)
    b = Axes(f, (370, 30, 250, 220), (-2, 8), (-4, 4.8), grid=1, ticks=2)
    b.plot(lambda x: math.sqrt(x), "path", domain=(0, 8))
    b.plot(lambda x: -math.sqrt(x), "path", domain=(0, 8))
    b.seg(4, -4, 4, 4.8, "warn", 1.8, dash=True)
    b.dot(4, 2, "warn", "(4, 2)", dx=-10, dy=-10, anchor="end")
    b.dot(4, -2, "warn", "(4, −2)", dx=-10, dy=20, anchor="end")
    f.text(165, 278, "a function of *x*", "done", 13.5, bold=True)
    f.text(495, 278, "*x* = *y*²: not a function of *x*", "warn", 13.5, bold=True)
    return f


@figure("functions-which-graphs")
def _():
    f = Fig(660, 176, "Four small graphs. A: a wave that goes up and down from left to right. B: a circle. C: a V shape with its corner at the bottom. D: a parabola lying on its side, opening to the right.")
    size, gap, x0 = 140, 22, 18
    axes = [small_axes(f, x0 + i * (size + gap), 18, size, 3.0, name) for i, name in enumerate("ABCD")]
    axes[0].plot(lambda x: 1.6 * math.sin(1.9 * x), "path")
    curve(axes[1], [(2 * math.cos(math.radians(t)), 2 * math.sin(math.radians(t))) for t in range(0, 361, 5)], "path")
    axes[2].plot(lambda x: abs(x) * 1.3 - 1.5, "path")
    curve(axes[3], [(y * y - 2, y) for y in [k / 20 for k in range(-44, 45)]], "path")
    return f
