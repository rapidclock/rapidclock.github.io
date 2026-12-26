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


def smooth(points):
    """A smooth curve through the points that rises only where they rise and falls only where they
    fall (monotone cubic interpolation, Fritsch and Carlson). Its peaks and valleys are data points."""
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    k = len(xs)
    h = [xs[i + 1] - xs[i] for i in range(k - 1)]
    d = [(ys[i + 1] - ys[i]) / h[i] for i in range(k - 1)]
    m = [0.0] * k
    m[0], m[-1] = d[0], d[-1]
    for i in range(1, k - 1):
        if d[i - 1] * d[i] > 0:
            w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])

    def f(x):
        i = max(0, min(k - 2, next((j for j in range(k - 1) if x <= xs[j + 1]), k - 2)))
        t = (x - xs[i]) / h[i]
        return (
            (2 * t**3 - 3 * t**2 + 1) * ys[i]
            + (t**3 - 2 * t**2 + t) * h[i] * m[i]
            + (-2 * t**3 + 3 * t**2) * ys[i + 1]
            + (t**3 - t**2) * h[i] * m[i + 1]
        )

    return f


# -- reading a graph ----------------------------------------------------------

DAY = [(0, -3), (3, -4), (6, -5), (9, 0), (12, 4), (15, 6), (18, 3), (21, 0), (24, -2)]
TEMP = smooth(DAY)


def day(f, y=30, h=250, curve="path"):
    ax = Axes(f, (64, y, 528, h), (0, 24), (-6.5, 8.5), grid=(1, 1), ticks=(3, 2), xname="", yname="°C")
    f.text(592, y + h + 34, "hours after midnight", "ink", 13, "end")
    if curve:
        ax.plot(TEMP, curve, 2.8)
    return ax


@figure("graphs-day")
def _():
    f = Fig(660, 330, "A graph of the temperature in degrees Celsius against the hours after midnight, from 0 to 24. The curve starts at minus 3, sinks to minus 5 at 6 hours, climbs through 0 at 9 hours to 6 degrees at 15 hours, and falls through 0 at 21 hours to minus 2 at 24 hours.")
    day(f)
    return f


@figure("graphs-day-reading")
def _():
    f = Fig(660, 330, "The temperature curve of the day. From 12 on the time axis a dashed line goes up to the curve and across to 4 on the temperature axis. A horizontal dashed line at 4 degrees meets the curve twice, at 12 hours and at about 17.2 hours. A horizontal dashed line at 8 degrees meets nothing.")
    ax = day(f)
    ax.seg(0, 8, 24, 8, "muted", 1.6, dash=True)
    ax.label(23.8, 8, "8 °C: no meeting point", "muted", 12.5, "end", dy=-6)
    ax.seg(0, 4, 24, 4, "warn", 1.6, dash=True)
    ax.seg(12, -6.5, 12, 4, "done", 2, dash=True)
    ax.seg(17.2, -6.5, 17.2, 4, "warn", 1.6, dash=True)
    ax.dot(12, 4, "done", "*T*(12) = 4", dx=-10, dy=-10, anchor="end")
    ax.dot(17.2, 4, "warn", "*T*(*t*) = 4 again at *t* ≈ 17.2", dx=10, dy=-10)
    return f


@figure("graphs-day-features")
def _():
    f = Fig(660, 372, "The temperature curve with its features marked. Zeros at 9 and 21 hours. The curve is below the axis before 9 and after 21, shaded as frost, and above it in between. It falls from 0 to 6 hours, rises from 6 to 15 hours and falls from 15 to 24 hours. The minimum, minus 5, is at 6 hours. The maximum, 6, is at 15 hours.")
    ax = day(f, y=30, h=250, curve=None)
    ax.area([(0, -6.5), (9, -6.5), (9, 8.5), (0, 8.5)], "active")
    ax.area([(21, -6.5), (24, -6.5), (24, 8.5), (21, 8.5)], "active")
    ax.plot(TEMP, "path", 2.8)
    ax.label(4.5, 7.5, "frost: *T* < 0", "path", 12.5)
    ax.label(22.5, 7.5, "frost", "path", 12.5)
    ax.dot(9, 0, "warn", "zero at 9", dx=-8, dy=-10, anchor="end")
    ax.dot(21, 0, "warn", "zero at 21", dx=-2, dy=-12, anchor="start")
    ax.dot(6, -5, "done", "minimum −5, at *t* = 6", dx=10, dy=16)
    ax.dot(15, 6, "done", "maximum 6, at *t* = 15", dx=0, dy=-12, anchor="middle")
    ax.dot(0, -3, "ink", "*T*(0) = −3", dx=8, dy=-10, size=12)
    y = 336
    for a, b, word, colour in [(0, 6, "decreasing", "compare"), (6, 15, "increasing", "done"), (15, 24, "decreasing", "compare")]:
        f.line(ax.X(a) + 3, y, ax.X(b) - 3, y, colour, 2.2)
        f.line(ax.X(a) + 3, y - 5, ax.X(a) + 3, y + 5, colour, 2.2)
        f.line(ax.X(b) - 3, y - 5, ax.X(b) - 3, y + 5, colour, 2.2)
        f.text((ax.X(a) + ax.X(b)) / 2, y + 20, word + " on [" + str(a) + ", " + str(b) + "]", colour, 12.5)
    return f


@figure("graphs-day-secants")
def _():
    f = Fig(660, 330, "The temperature curve with two secant lines. One goes from the point at 6 hours, minus 5 degrees, to the point at 12 hours, 4 degrees: 6 hours across and 9 degrees up, a slope of 1.5 degrees per hour. The other goes from the point at midnight, minus 3 degrees, to the point at 24 hours, minus 2 degrees, and is almost flat.")
    ax = day(f, curve="muted")
    ax.seg(0, -3, 24, -2, "warn", 2.2)
    ax.label(19, -2.2, "whole day: about 0.04 °C per hour", "warn", 12.5, dy=18)
    ax.seg(6, -5, 12, 4, "done", 2.4)
    ax.seg(6, -5, 12, -5, "done", 1.4, dash=True)
    ax.seg(12, -5, 12, 4, "done", 1.4, dash=True)
    ax.label(9, -5, "6 hours", "done", 12.5, dy=16)
    ax.label(12, 1.4, "9 °C", "done", 12.5, "start", dx=8)
    ax.dot(6, -5, "done")
    ax.dot(12, 4, "done", "morning: 1.5 °C per hour", dx=-10, dy=-10, anchor="end")
    ax.dot(0, -3, "warn")
    ax.dot(24, -2, "warn")
    return f


@figure("graphs-bending")
def _():
    f = Fig(660, 200, "Four small curves, each with three equal steps to the right and the change on each step drawn as a vertical bar. First: rising, and the bars grow. Second: rising, and the bars shrink. Third: falling, and the bars shrink. Fourth: falling, and the bars grow.")
    shapes = [
        (lambda x: x * x / 3, "rising faster and faster", "increasing, convex", "done"),
        (lambda x: 3 - (3 - x) ** 2 / 3, "rising, levelling off", "increasing, concave", "done"),
        (lambda x: (3 - x) ** 2 / 3, "falling, levelling off", "decreasing, convex", "compare"),
        (lambda x: 3 - x * x / 3, "falling faster and faster", "decreasing, concave", "compare"),
    ]
    for i, (fn, words, name, colour) in enumerate(shapes):
        x0 = 22 + i * 160
        X = lambda v, x0=x0: x0 + 10 + v * 40  # noqa: E731
        Y = lambda v: 128 - v * 34  # noqa: E731
        f.rect(x0, 16, 140, 122, "muted", None, 0.8, r=6)
        for k in range(3):
            f.line(X(k), Y(fn(k)), X(k + 1), Y(fn(k)), "muted", 1.2, dash=True)
            f.line(X(k + 1), Y(fn(k)), X(k + 1), Y(fn(k + 1)), colour, 3.2)
        f.poly([(X(v / 20), Y(fn(v / 20))) for v in range(61)], "path", None, 2.6)
        f.text(x0 + 70, 160, words, "ink", 12.5, bold=True)
        f.text(x0 + 70, 180, name, "muted", 12.5)
    return f


def cubic(x):
    return x**3 / 4 - 3 * x


@figure("graphs-cubic")
def _():
    f = Fig(660, 380, "The graph of a function from x equals minus 4 to 4. It starts at the point minus 4, minus 4, climbs through the axis near minus 3.5 to a peak at minus 2 with height 4, falls through the origin to a valley at 2 with height minus 4, and climbs through the axis near 3.5 to the point 4, 4. Two dashed secant lines are drawn: one from the peak to the valley, one from the left end to the right end.")
    ax = Axes(f, (120, 26, 420, 320), (-5.25, 5.25), (-5.5, 5.5), grid=1, ticks=1)
    ax.seg(-4, -4, 4, 4, "warn", 1.5, dash=True)
    ax.seg(-2, 4, 2, -4, "done", 1.5, dash=True)
    ax.plot(cubic, "path", 2.8, domain=(-4, 4))
    ax.dot(-4, -4, "path", "(−4, −4)", dx=-8, dy=16, anchor="end")
    ax.dot(4, 4, "path", "(4, 4)", dx=8, dy=-8)
    ax.dot(-2, 4, "done", "(−2, 4)", dx=0, dy=-12, anchor="middle")
    ax.dot(2, -4, "done", "(2, −4)", dx=0, dy=22, anchor="middle")
    return f


RIDE = [(0, 0), (20, 9), (40, 17), (60, 24), (90, 33), (120, 40), (180, 51)]


@figure("graphs-ride")
def _():
    f = Fig(660, 300, "Seven points of a ride: the distance in kilometres against the time in minutes. They rise from 0 at the start through 24 kilometres after 60 minutes and 40 kilometres after 120 minutes to 51 kilometres after 180 minutes, and the rise gets flatter. A faint line joins them.")
    ax = Axes(f, (70, 30, 500, 220), (0, 190), (0, 56), grid=(10, 4), ticks=(30, 8), xname="", yname="km")
    f.text(570, 284, "minutes after the start", "ink", 13, "end")
    ax.plot(smooth(RIDE), "muted", 1.5, domain=(0, 180), dash=True)
    for t, d in RIDE:
        ax.dot(t, d, "path")
    return f


BURGLARIES = [(2019, 1240), (2020, 1225), (2021, 1210), (2022, 1190), (2023, 1150)]


def newsletter(f, x0, lo, hi, step, title):
    w, h, top = 250, 190, 52
    X = lambda year: x0 + 30 + (year - 2019) * (w - 60) / 4  # noqa: E731
    Y = lambda v: top + h - (v - lo) / (hi - lo) * h  # noqa: E731
    f.text(x0 + w / 2, 30, title, "ink", 13.5, bold=True)
    v = lo
    while v <= hi + 1e-9:
        f.line(x0, Y(v), x0 + w, Y(v), "muted", 0.6)
        f.text(x0 - 8, Y(v) + 4, f"{v:,}", "muted", 11.5, "end")
        v += step
    f.line(x0, top, x0, top + h, "ink", 1.5)
    f.line(x0, top + h, x0 + w, top + h, "ink", 1.5)
    f.poly([(X(year), Y(v)) for year, v in BURGLARIES], "path", None, 2.6)
    for year, v in BURGLARIES:
        f.dot(X(year), Y(v), "path")
        f.text(X(year), top + h + 18, str(year), "muted", 11.5)


@figure("graphs-newsletter")
def _():
    f = Fig(660, 280, "A line graph of burglaries per year from 2019 to 2023. The vertical axis runs from 1,140 to 1,250. The line starts near the top of the frame at 1,240 and ends near the bottom at 1,150.")
    newsletter(f, 205, 1140, 1250, 10, "Burglaries per year")
    return f


@figure("graphs-newsletter-zero")
def _():
    f = Fig(660, 280, "The same five numbers drawn twice. Left: the vertical axis runs from 1,140 to 1,250 and the line falls from the top of the frame to the bottom. Right: the vertical axis runs from 0 to 1,250 and the line is almost flat, near the top.")
    newsletter(f, 60, 1140, 1250, 10, "Axis from 1,140")
    newsletter(f, 390, 0, 1250, 250, "Axis from 0")
    return f


ZIGZAG = [(-5, -1), (-3, 1), (-1, 3), (1, -1), (3, -3), (5, 1), (6, 4)]


@figure("graphs-zigzag")
def _():
    f = Fig(660, 330, "The graph of a function g made of straight pieces, on a grid. It goes through the points minus 5, minus 1; minus 3, 1; minus 1, 3; 1, minus 1; 3, minus 3; 5, 1; and 6, 4, which is its right end.")
    ax = Axes(f, (96, 26, 468, 272), (-6, 7), (-4, 5), grid=1, ticks=1, yname="")
    f.text(ax.X(0) + 18, 20, "*y* = *g*(*x*)", "ink", 13.5, "start")
    curve(ax, ZIGZAG, "path", 2.8)
    ax.dot(-5, -1, "path")
    ax.dot(6, 4, "path")
    return f


@figure("graphs-sketch")
def _():
    f = Fig(660, 300, "Two graphs that both fit the description. Each starts at 0, 2, rises to 3, 6, falls through 6, 0 to 8, minus 2 and rises to 10, 0. One is made of straight pieces and has the value 2 at x equals 5. The other is curved and has a smaller value at 5.")
    ax = Axes(f, (96, 26, 468, 240), (-0.5, 10.9), (-3, 7), grid=1, ticks=1)
    other = smooth([(0, 2), (1.2, 2.6), (3, 6), (5, 3.5), (6, 0), (7, -1.7), (8, -2), (9.2, -1.6), (10, 0)])
    ax.plot(other, "compare", 2.2, domain=(0, 10), dash=True)
    curve(ax, [(0, 2), (3, 6), (6, 0), (8, -2), (10, 0)], "path", 2.8)
    for x, y in [(0, 2), (3, 6), (6, 0), (8, -2), (10, 0)]:
        ax.dot(x, y, "ink")
    ax.seg(5, -3, 5, 7, "muted", 1.3, dash=True)
    ax.dot(5, 2, "path", "2", dx=-8, dy=16, anchor="end")
    ax.dot(5, other(5), "compare", show(round(other(5), 1)), dx=8, dy=-8)
    return f


@figure("graphs-same-rate")
def _():
    f = Fig(660, 320, "Two graphs from the point 0, 1 to the point 4, 13. One is a straight line. The other goes down to the point 1, minus 2, crossing the axis, and then straight up to 4, 13, crossing the axis again.")
    ax = Axes(f, (150, 26, 330, 260), (-0.4, 4.6), (-4, 15), grid=(1, 1), ticks=(1, 2))
    ax.seg(0, 1, 4, 13, "done", 2.4)
    curve(ax, [(0, 1), (1, -2), (4, 13)], "warn", 2.4)
    ax.dot(0, 1, "ink", "(0, 1)", dx=22, dy=4)
    ax.dot(4, 13, "ink", "(4, 13)", dx=8, dy=-6)
    ax.dot(1, -2, "warn", "(1, −2)", dx=10, dy=14)
    ax.dot(2, 7, "done", "(2, 7)", dx=-8, dy=-8, anchor="end")
    ax.dot(2, 3, "warn", "(2, 3)", dx=10, dy=10)
    return f


@figure("graphs-across")
def _():
    f = Fig(660, 300, "A sketch with two falling curves, a fast one and a slow one, starting at the same height. A horizontal dashed line at one level meets the fast curve early and the slow curve six times as late: comparing across. A vertical dashed line at one moment meets the two curves at two heights: comparing up and down.")
    ax = Axes(f, (80, 30, 500, 220), (0, 40), (0, 0.9), grid=0, ticks=0, xname="", yname="", tick_labels=False)
    f.text(580, 272, "epochs", "ink", 13, "end")
    f.text(96, 30, "training error", "ink", 13, "start")
    fast = lambda t: 0.8 * math.exp(-t / 4)  # noqa: E731
    slow = lambda t: 0.8 * math.exp(-t / 24)  # noqa: E731
    ta, tb = 4 * math.log(3.2), 24 * math.log(3.2)
    ax.plot(fast, "path", 2.8)
    ax.plot(slow, "compare", 2.8, dash=True)
    ax.seg(0, 0.25, 40, 0.25, "done", 1.6, dash=True)
    ax.seg(ta, 0, ta, 0.25, "done", 1.4, dash=True)
    ax.seg(tb, 0, tb, 0.25, "done", 1.4, dash=True)
    ax.dot(ta, 0.25, "done")
    ax.dot(tb, 0.25, "done")
    ax.label(0, 0.25, "25%", "done", 12.5, "end", dx=-8, dy=4)
    ax.label((ta + tb) / 2, 0.25, "across: which inputs give this output?", "done", 12.5, dy=18)
    ax.seg(12, 0, 12, 0.9, "warn", 1.4, dash=True)
    ax.dot(12, fast(12), "warn")
    ax.dot(12, slow(12), "warn")
    ax.label(12, 0.82, "up and down: which outputs at this input?", "warn", 12.5, "start", dx=8)
    ax.label(39, slow(39), "slow", "compare", 12.5, "end", dy=-10)
    ax.label(1.3, fast(1.3), "fast", "path", 12.5, "start", dx=8, dy=4)
    return f


# -- transformations ----------------------------------------------------------

WAVE_POINTS = [(-30, 0), (0, 0), (2, 0.5), (4, 2), (6, 3), (9, 2), (12, 1), (18, 0), (60, 0)]
WAVE = smooth(WAVE_POINTS)


@figure("moves-wave")
def _():
    f = Fig(660, 290, "A graph of the rise of the water in metres against the hours after midnight at gauge A. The curve starts at 0, climbs through 2 metres at 4 hours to a peak of 3 metres at 6 hours, and sinks through 2 metres at 9 hours and 1 metre at 12 hours back to 0 at 18 hours.")
    ax = Axes(f, (70, 30, 520, 200), (0, 26), (0, 3.6), grid=(1, 0.5), ticks=(2, 1), xname="", yname="m")
    f.text(590, 266, "hours after midnight", "ink", 13, "end")
    ax.plot(WAVE, "path", 2.8)
    for t, v in [(4, 2), (6, 3), (9, 2), (12, 1), (18, 0)]:
        ax.dot(t, v, "path")
    ax.label(6, 3, "the crest: 3 m at 6 o'clock", "path", 12.5, "start", dx=10, dy=-4)
    return f


@figure("moves-four")
def _():
    f = Fig(660, 430, "Four small graphs. Each shows the wave A as a dashed curve and a changed curve. First: A of t plus 1, the same curve one unit higher. Second: A of t minus 5, the same curve 5 units to the right. Third: 0.6 times A of t, the curve squeezed to six tenths of its height. Fourth: A of 2 t, the curve squeezed to half its width. In each graph an arrow shows where the crest has moved.")
    panels = [
        ("*A*(*t*) + 1: every height plus 1", lambda t: WAVE(t) + 1, (6, 4)),
        ("*A*(*t* − 5): everything 5 later", lambda t: WAVE(t - 5), (11, 3)),
        ("0.6 · *A*(*t*): every height times 0.6", lambda t: 0.6 * WAVE(t), (6, 1.8)),
        ("*A*(2*t*): everything in half the time", lambda t: WAVE(2 * t), (3, 3)),
    ]
    for i, (title, fn, crest) in enumerate(panels):
        x0, y0 = 50 + (i % 2) * 320, 36 + (i // 2) * 210
        ax = Axes(f, (x0, y0, 260, 150), (0, 24), (0, 4.4), grid=(2, 1), ticks=(6, 1), xname="", yname="")
        f.text(x0 + 130, y0 - 14, title, "ink", 13, bold=True)
        ax.plot(WAVE, "muted", 1.8, dash=True)
        ax.plot(fn, "path", 2.6)
        ax.dot(6, 3, "muted")
        ax.seg(6, 3, crest[0] + (0.5 if crest[0] < 6 else -0.5 if crest[0] > 6 else 0), crest[1] + (0.15 if crest[1] < 3 else -0.15 if crest[1] > 3 else 0), "warn", 1.8, arrow=True)
        left = crest[0] < 6
        ax.dot(crest[0], crest[1], "warn", "(" + show(crest[0]) + ", " + show(crest[1]) + ")", dx=0 if left else 10, dy=-12 if left else -6, anchor="middle" if left else "start")
    return f


@figure("moves-town")
def _():
    f = Fig(660, 300, "Two curves. The dashed one is the wave at gauge A with its crest of 3 metres at 6 hours. The solid one is the wave at town B: the same shape, 5 hours later and six tenths as high, with its crest of 1.8 metres at 11 hours. A horizontal line at 1.2 metres, the height of the quay, is crossed by the solid curve at 9 hours and at 14 hours.")
    ax = Axes(f, (70, 30, 520, 210), (0, 26), (0, 3.6), grid=(1, 0.5), ticks=(2, 1), xname="", yname="m")
    f.text(590, 276, "hours after midnight", "ink", 13, "end")
    ax.plot(WAVE, "muted", 2, dash=True)
    ax.plot(lambda t: 0.6 * WAVE(t - 5), "path", 2.8)
    ax.seg(0, 1.2, 26, 1.2, "warn", 1.6, dash=True)
    ax.label(25.8, 1.2, "quay: 1.2 m", "warn", 12.5, "end", dy=-6)
    ax.dot(6, 3, "muted", "*A*: crest (6, 3)", dx=10, dy=-4)
    ax.dot(11, 1.8, "path", "*B*: crest (11, 1.8)", dx=10, dy=-8)
    ax.dot(9, 1.2, "warn")
    ax.dot(14, 1.2, "warn")
    ax.seg(9, 0, 9, 1.2, "warn", 1.4, dash=True)
    ax.seg(14, 0, 14, 1.2, "warn", 1.4, dash=True)
    f.line(ax.X(9), ax.Y(0), ax.X(14), ax.Y(0), "warn", 4)
    return f


@figure("moves-gallery")
def _():
    f = Fig(660, 400, "Six small graphs of basic functions. y equals x: a straight line through the origin. y equals x squared: a bowl through the origin. y equals x cubed: an S-shaped curve through the origin, rising throughout. y equals the square root of x: starts at the origin and rises ever more slowly to the right. y equals 1 over x: two branches, one in the upper right and one in the lower left, that hug the axes. y equals the absolute value of x: a V with its corner at the origin.")
    shapes = [
        ("*y* = *x*", lambda x: x, [(0, 0), (1, 1)]),
        ("*y* = *x*²", lambda x: x * x, [(0, 0), (1, 1), (-1, 1)]),
        ("*y* = *x*³", lambda x: x**3, [(0, 0), (1, 1), (-1, -1)]),
        ("*y* = √*x*", lambda x: math.sqrt(x), [(0, 0), (1, 1)]),
        ("*y* = 1/*x*", lambda x: 1 / x, [(1, 1), (-1, -1)]),
        ("*y* = |*x*|", abs, [(0, 0), (1, 1), (-1, 1)]),
    ]
    for i, (name, fn, dots) in enumerate(shapes):
        x0, y0 = 46 + (i % 3) * 205, 34 + (i // 3) * 190
        ax = Axes(f, (x0, y0, 160, 140), (-3.2, 3.2), (-2.8, 2.8), grid=1, ticks=0, xname="", yname="", tick_labels=False)
        f.text(x0 + 4, y0 - 12, name, "ink", 14, "start", bold=True)
        if name.endswith("√*x*"):
            ax.plot(fn, "path", 2.6, domain=(0, 3.2))
        elif "1/" in name:
            ax.plot(fn, "path", 2.6, domain=(0.05, 3.2))
            ax.plot(fn, "path", 2.6, domain=(-3.2, -0.05))
        else:
            ax.plot(fn, "path", 2.6)
        for x, y in dots:
            ax.dot(x, y, "done")
    return f


@figure("moves-root")
def _():
    f = Fig(660, 330, "Two curves. The dashed one is the square root of x, starting at the origin and going through 1, 1 and 4, 2. The solid one starts at minus 3, 1 and falls to the right through minus 2, minus 1 and 1, minus 3. Arrows lead from each of the three marked points of the dashed curve to the matching point of the solid curve.")
    ax = Axes(f, (110, 26, 440, 272), (-5, 6), (-4.2, 3.2), grid=1, ticks=1)
    ax.plot(math.sqrt, "muted", 2, domain=(0, 6), dash=True)
    ax.plot(lambda x: -2 * math.sqrt(x + 3) + 1, "path", 2.8, domain=(-3, 6))
    for (p, q), (u, v) in zip([(0, 0), (1, 1), (4, 2)], [(-3, 1), (-2, -1), (1, -3)]):
        ax.seg(p, q, u + (p - u) * 0.08, v + (q - v) * 0.08, "warn", 1.3, dash=True, arrow=True)
        ax.dot(p, q, "muted")
        low = v < -2
        ax.dot(u, v, "path", "(" + show(u) + ", " + show(v) + ")", dx=10 if low else -8, dy=-8 if low else 18 if v < 0 else -10, anchor="start" if low else "end")
    ax.label(5.2, 2.3, "*y* = √*x*", "muted", 12.5, dy=-12)
    ax.label(2.6, -2.5, "*y* = −2√(*x* + 3) + 1", "path", 12.5, anchor="start")
    return f


@figure("moves-even-odd")
def _():
    f = Fig(660, 300, "Two graphs. Left, an even function: a W-shaped curve that is its own mirror image in the y-axis. The points minus 2, minus 2 and 2, minus 2 are joined by a level dashed line. Right, an odd function: an S-shaped curve through the origin. The points minus 2, 2 and 2, minus 2 are joined by a dashed line through the origin.")
    a = Axes(f, (40, 46, 260, 220), (-3.6, 3.6), (-3.2, 3.2), grid=1, ticks=1, yname="")
    even = lambda x: x**4 / 8 - x * x  # noqa: E731
    a.plot(even, "path", 2.6)
    a.seg(-2, -2, 2, -2, "warn", 1.5, dash=True)
    a.dot(-2, -2, "warn", "(−2, −2)", dx=-6, dy=18, anchor="end")
    a.dot(2, -2, "warn", "(2, −2)", dx=6, dy=18)
    f.text(170, 20, "even: *f*(−*x*) = *f*(*x*)", "ink", 13.5, bold=True)
    b = Axes(f, (360, 46, 260, 220), (-3.6, 3.6), (-3.2, 3.2), grid=1, ticks=1, yname="")
    odd = lambda x: x**3 / 8 - 1.5 * x  # noqa: E731
    b.plot(odd, "path", 2.6)
    b.seg(-2, 2, 2, -2, "warn", 1.5, dash=True)
    b.dot(-2, 2, "warn", "(−2, 2)", dx=-6, dy=-10, anchor="end")
    b.dot(2, -2, "warn", "(2, −2)", dx=6, dy=18)
    f.text(490, 20, "odd: *f*(−*x*) = −*f*(*x*)", "ink", 13.5, bold=True)
    return f


@figure("moves-example")
def _():
    f = Fig(660, 350, "Two graphs made of straight pieces. The dashed one, f, goes through minus 2, 0; 0, 2; 2, 1 and 4, minus 1. The solid one, g, goes through minus 3, 3; minus 1, minus 1; 1, 1 and 3, 5.")
    ax = Axes(f, (110, 26, 440, 296), (-4.5, 5.5), (-2.6, 5.8), grid=1, ticks=1)
    old = [(-2, 0), (0, 2), (2, 1), (4, -1)]
    new = [(-3, 3), (-1, -1), (1, 1), (3, 5)]
    curve(ax, old, "muted", 2.2, dash=True)
    curve(ax, new, "path", 2.8)
    for x, y in old:
        ax.dot(x, y, "muted")
    for x, y in new:
        ax.dot(x, y, "path")
    ax.label(4, -1, "*f*", "muted", 14, "start", dx=10, dy=4, bold=True)
    ax.label(3, 5, "*g*", "path", 14, "start", dx=10, dy=4, bold=True)
    return f


@figure("moves-practice")
def _():
    f = Fig(660, 300, "The graph of a function f made of straight pieces through the points minus 4, 0; minus 2, 3; 0, 1; 2, 2 and 4, minus 2.")
    ax = Axes(f, (130, 26, 400, 240), (-5, 5), (-3, 4), grid=1, ticks=1, yname="")
    f.text(ax.X(0) + 16, 22, "*y* = *f*(*x*)", "ink", 13.5, "start")
    pts = [(-4, 0), (-2, 3), (0, 1), (2, 2), (4, -2)]
    curve(ax, pts, "path", 2.8)
    for x, y in pts:
        ax.dot(x, y, "path")
    return f


@figure("moves-clip")
def _():
    f = Fig(660, 224, "Three bars over a time axis from 0 to 64 seconds. The clip as recorded: from 0 to 60. What the plan asks for: from 6 to 36. What the first formula gives: from 3 to 33.")
    X = lambda t: 150 + t * 7.6  # noqa: E731
    rows = [("the clip as recorded", 0, 60, "muted", "*s*(*t*)"), ("what was planned", 6, 36, "done", "*s*(2(*t* − 6))"), ("the first formula", 3, 33, "warn", "*s*(2*t* − 6)")]
    for i, (name, lo, hi, colour, formula) in enumerate(rows):
        y = 26 + i * 46
        f.text(140, y + 15, name, "ink", 12.5, "end")
        f.rect(X(lo), y, X(hi) - X(lo), 24, colour, colour, 1.6, r=4)
        f.text((X(lo) + X(hi)) / 2, y + 16, formula, "ink", 12.5)
        f.text(X(lo), y - 5, show(lo), colour if colour != "muted" else "ink", 11.5)
        f.text(X(hi), y - 5, show(hi), colour if colour != "muted" else "ink", 11.5)
    f.number_line(X(0), 176, X(64) - X(0), 0, 64, step=8, minor=2)
    f.text(X(32), 216, "seconds after the start of the broadcast", "muted", 12)
    return f


# -- composing functions ------------------------------------------------------


def chain(f, x, y, items, colour="path", box_w=92, gap=70, size=13.5):
    """A row of machines. items alternates values (strings) and boxes (strings in brackets): 'v', '[box]', 'v', ..."""
    cx = x
    for i, item in enumerate(items):
        if item.startswith("["):
            f.rect(cx, y - 20, box_w, 40, colour, "active", 2, r=8)
            f.text(cx + box_w / 2, y + 1, item[1:-1], colour, size, bold=True)
            cx += box_w
        else:
            if i == 0:
                f.text(cx + gap / 2 - 6, y - 13, item, "ink", size)
                f.line(cx, y, cx + gap - 8, y, "ink", 1.8, arrow=True)
            elif i == len(items) - 1:
                f.line(cx + 6, y, cx + gap - 4, y, "ink", 1.8, arrow=True)
                f.text(cx + gap + 6, y + 1, item, "ink", size, "start", bold=True)
            else:
                f.text(cx + gap / 2, y - 13, item, "ink", size)
                f.line(cx + 6, y, cx + gap - 8, y, "ink", 1.8, arrow=True)
            cx += gap


@figure("chain-till")
def _():
    f = Fig(660, 190, "Two chains of two machines for a price of 80. Top: first the machine minus 20 gives 60, then the machine times 0.75 gives 45. Bottom: first times 0.75 gives 60, then minus 20 gives 40.")
    f.text(20, 50, "voucher first", "ink", 13, "start")
    chain(f, 130, 50, ["80", "[− 20]", "60", "[× 0.75]", "45"])
    f.text(20, 130, "percentage first", "ink", 13, "start")
    chain(f, 130, 130, ["80", "[× 0.75]", "60", "[− 20]", "40"], colour="done")
    return f


@figure("chain-machines")
def _():
    f = Fig(660, 150, "A chain of two machines. The input x goes into the machine g. Its output, g of x, goes into the machine f, and f of g of x comes out. A note under the middle arrow says: this value must be an allowed input of f.")
    chain(f, 60, 56, ["*x*", "[*g*]", "*g*(*x*)", "[*f*]", "*f*(*g*(*x*))"], box_w=100, gap=96, size=15)
    f.line(304, 108, 304, 72, "warn", 1.4, arrow=True)
    f.text(304, 122, "must be an allowed input of *f*", "warn", 12.5)
    f.text(110, 122, "must be an allowed input of *g*", "warn", 12.5)
    f.line(110, 108, 110, 72, "warn", 1.4, arrow=True)
    return f


@figure("chain-balloon")
def _():
    f = Fig(660, 170, "A chain of three machines. The time t in seconds goes into the first, which gives the height h in metres. The height goes into the second, which gives the temperature T in degrees Celsius. The temperature goes into the third, which gives the speed of sound v in metres per second. Under the machines stand their rates: 5 metres per second, minus 0.0065 degrees per metre, 0.6 metres per second per degree.")
    xs = [30, 190, 350, 510]
    names = ["*h*(*t*) = 5*t*", "*T*(*h*) = 15 − 0.0065*h*", "*v*(*T*) = 331 + 0.6*T*"]
    rates = ["5 m per s", "−0.0065 °C per m", "0.6 m/s per °C"]
    carry = ["*t* in s", "*h* in m", "*T* in °C", "*v* in m/s"]
    for i in range(3):
        x = 74 + i * 196
        f.rect(x, 50, 150, 44, "path", "active", 2, r=8)
        f.text(x + 75, 73, names[i], "path", 12.5, bold=True)
        f.text(x + 75, 116, "rate: " + rates[i], "done", 12)
    for i in range(4):
        x = 28 + i * 196
        f.line(x, 72, x + 40, 72, "ink", 1.8, arrow=True)
        f.text(x + 20, 38, carry[i], "ink", 12.5)
    f.text(330, 150, "rate of the whole chain: 5 × (−0.0065) × 0.6 = −0.0195 m/s per second", "done", 12.5, bold=True)
    del xs
    return f


@figure("chain-fever")
def _():
    f = Fig(660, 200, "Two chains for the reading 37.6 degrees Celsius. Top: convert to Fahrenheit gives 99.68, and the comparison with 100.4 says no fever. Bottom: rounding first gives 38, converting gives 100.4, and the comparison says fever.")
    f.text(16, 52, "version 1", "ink", 13, "start")
    chain(f, 92, 52, ["37.6", "[convert]", "99.68", "[≥ 100.4 ?]", "no"], colour="done", box_w=104, gap=64)
    f.text(16, 138, "version 2", "ink", 13, "start")
    chain(f, 92, 138, ["37.6", "[round]", "38", "[convert]", "100.4", "[≥ 100.4 ?]", "yes"], colour="warn", box_w=96, gap=56)
    return f


@figure("chain-graphs")
def _():
    f = Fig(660, 300, "Two graphs made of straight pieces. Left, f: through minus 4, 2; minus 2, minus 2; 0, 0; 2, 2 and 4, 0. Right, g: through minus 4, minus 3; minus 2, 1; 0, 2; 2, 0 and 4, minus 4.")
    for x0, pts, name in [(40, [(-4, 2), (-2, -2), (0, 0), (2, 2), (4, 0)], "*f*"), (360, [(-4, -3), (-2, 1), (0, 2), (2, 0), (4, -4)], "*g*")]:
        ax = Axes(f, (x0, 34, 260, 234), (-5, 5), (-4.5, 4.5), grid=1, ticks=1, yname="")
        curve(ax, pts, "path", 2.8)
        for x, y in pts:
            ax.dot(x, y, "path")
        f.text(x0 + 16, 24, "the graph of " + name, "ink", 13.5, "start", bold=True)
    return f


@figure("chain-doses")
def _():
    f = Fig(660, 132, "A number line from 0 to 6. Arrows jump from 0 to 3, from 3 to 4.5, from 4.5 to 5.25 and from 5.25 to 5.625. Each jump is half as long as the one before, and the point 6 is never reached.")
    X = f.number_line(60, 84, 540, 0, 6, step=1, minor=0.5)
    seq = [0, 3, 4.5, 5.25, 5.625]
    for a, b in zip(seq, seq[1:]):
        height = min(34, (X(b) - X(a)) / 2)
        pts = [(X(a) + (X(b) - X(a)) * s / 30, 84 - 4 * height * (s / 30) * (1 - s / 30)) for s in range(31)]
        f.poly(pts, "path", None, 1.8)
        f.head(pts[-3][0], pts[-3][1], X(b), 84, "path", 7)
        f.dot(X(b), 84, "path", 4)
        f.text((X(a) + X(b)) / 2, 84 - height - 10, "+" + str(b - a).rstrip("0").rstrip("."), "path", 12)
    f.dot(X(0), 84, "path", 4)
    f.dot(X(6), 84, "warn", 5)
    f.text(X(6) + 14, 120, "6: the level that stays", "warn", 12.5, "end")
    return f


# -- inverse functions --------------------------------------------------------

WATER = [(0, 999.84), (1, 999.90), (2, 999.94), (3, 999.96), (4, 999.97), (5, 999.96), (6, 999.94), (7, 999.90), (8, 999.85), (9, 999.78), (10, 999.70)]


@figure("undo-sensor")
def _():
    f = Fig(660, 290, "The same straight line twice, with the temperature from minus 10 to 50 degrees on the horizontal axis and the voltage from 0.3 to 1.1 volts on the vertical axis. Left, read forwards: from 23 degrees up to the line and across to 0.73 volts. Right, read backwards: from 0.73 volts across to the line and down to 23 degrees.")
    for x0, forwards in [(56, True), (384, False)]:
        ax = Axes(f, (x0, 40, 250, 200), (-10, 50), (0.3, 1.1), grid=(10, 0.1), ticks=(10, 0.2), xname="", yname="")
        ax.plot(lambda t: 0.5 + 0.01 * t, "path", 2.6)
        colour = "done" if forwards else "warn"
        if forwards:
            ax.seg(23, 0.3, 23, 0.715, colour, 2, dash=True, arrow=True)
            ax.seg(23, 0.73, -8.2, 0.73, colour, 2, dash=True, arrow=True)
        else:
            ax.seg(-10, 0.73, 21.2, 0.73, colour, 2, dash=True, arrow=True)
            ax.seg(23, 0.73, 23, 0.318, colour, 2, dash=True, arrow=True)
        ax.dot(23, 0.73, colour)
        f.text(x0 + 125, 24, "forwards: the temperature is known" if forwards else "backwards: the voltage is known", colour, 13.5, bold=True)
        f.text(x0 + 250, 278, "temperature in °C", "ink", 12.5, "end")
        f.text(x0 + 50, 50, "volts", "ink", 12.5, "start")
        ax.label(23, 0.3, "23", colour, 12.5, dx=14, dy=-8, bold=True)
        ax.label(-10, 0.73, "0.73", colour, 12.5, anchor="end", dx=-5, dy=4, bold=True)
    return f


@figure("undo-water")
def _():
    f = Fig(660, 300, "The density of water from 0 to 10 degrees. The curve rises from 999.84 at 0 degrees to its highest point, 999.97 at 4 degrees, and falls to 999.70 at 10 degrees. A horizontal dashed line at 999.94 meets the curve twice: at 2 degrees and at 6 degrees.")
    ax = Axes(f, (96, 30, 480, 220), (0, 10.4), (999.66, 1000.0), grid=(1, 0.05), ticks=(1, 0.1), xname="", yname="", fmt=lambda v: f"{v:.1f}" if v > 100 else show(v))
    f.text(576, 286, "temperature of the water in °C", "ink", 12.5, "end")
    f.text(108, 18, "density in kg/m³", "ink", 12.5, "start")
    ax.plot(smooth(WATER), "path", 2.6, domain=(0, 10))
    ax.seg(0, 999.94, 10.4, 999.94, "warn", 1.8, dash=True)
    for t, rho in WATER:
        ax.dot(t, rho, "path")
    ax.dot(2, 999.94, "warn", "2 °C", dx=-10, dy=-12, anchor="end")
    ax.dot(6, 999.94, "warn", "or 6 °C", dx=10, dy=-12)
    ax.dot(4, 999.97, "done", "densest at 4 °C", dx=0, dy=-14, anchor="middle")
    ax.label(9.2, 999.94, "999.94", "warn", 12.5, dy=-9, bold=True)
    return f


@figure("undo-lines")
def _():
    f = Fig(660, 240, "Three small graphs, each with a horizontal dashed line. First, a rising curve: every horizontal line meets it once, so it can be undone. Second, a parabola: a horizontal line meets it twice, so it cannot be undone. Third, a falling curve: every horizontal line meets it once, so it can be undone.")
    panels = [
        (lambda x: x**3 / 9 + x / 3, "done", "meets once: can be undone", 1.2),
        (lambda x: x * x / 1.6 - 2.2, "warn", "meets twice: cannot be undone", 0.6),
        (lambda x: 2.4 - 0.9 * (x + 3) ** 0.75 * 1.0 if x > -3 else 2.4, "done", "meets once: can be undone", -0.4),
    ]
    for i, (fn, colour, words, level) in enumerate(panels):
        x0 = 32 + i * 212
        ax = small_axes(f, x0, 34, 172)
        ax.plot(fn, "path", 2.6, domain=(-3, 3))
        ax.seg(-3, level, 3, level, colour, 1.8, dash=True)
        lo, hits = -3.0, []
        for k in range(1, 601):
            hi = -3 + k / 100
            if (fn(lo) - level) * (fn(hi) - level) < 0:
                hits.append((lo + hi) / 2)
            lo = hi
        for h in hits:
            ax.dot(h, level, colour)
        f.text(x0 + 86, 226, words, colour, 12.5, bold=True)
    return f


@figure("undo-steps")
def _():
    f = Fig(660, 200, "Top row, from left to right: 4 goes into the machine times 3 and comes out as 12, which goes into the machine minus 5 and comes out as 7. Bottom row, from right to left: 7 goes into the machine plus 5 and comes out as 12, which goes into the machine divided by 3 and comes out as 4. Each machine of the bottom row stands under the machine that it undoes.")
    xs = [200, 390]
    for (top, bottom), x in zip([("× 3", "÷ 3"), ("− 5", "+ 5")], xs):
        f.rect(x, 36, 96, 40, "path", "active", 2, r=8)
        f.text(x + 48, 57, top, "path", 14, bold=True)
        f.rect(x, 124, 96, 40, "warn", "warn", 2, r=8)
        f.text(x + 48, 145, bottom, "warn", 14, bold=True)
        f.line(x + 48, 82, x + 48, 118, "muted", 1.2, dash=True)
    for a, b in [(112, 192), (304, 382), (494, 572)]:
        f.line(a, 56, b, 56, "ink", 1.8, arrow=True)
        f.line(b, 144, a, 144, "ink", 1.8, arrow=True)
    for x, v in [(96, "4"), (343, "12"), (590, "7")]:
        f.text(x, 44 if v == "12" else 57, v, "ink", 15, bold=v != "12")
        f.text(x, 132 if v == "12" else 145, v, "ink", 15, bold=v != "12")
    f.text(20, 57, "*f*", "path", 16, "start", bold=True)
    f.text(20, 145, "*f* ⁻¹", "warn", 16, "start", bold=True)
    f.text(330, 190, "the last step of *f* is undone first", "muted", 12.5)
    return f


@figure("undo-mirror")
def _():
    f = Fig(660, 380, "The right half of the parabola y equals x squared and the curve y equals the square root of x, which are mirror images in the dashed line y equals x. The point 2, 4 on the parabola and the point 4, 2 on the root curve are joined by a line that crosses the mirror at a right angle. The left half of the parabola is drawn dashed: it was cut away.")
    ax = Axes(f, (150, 20, 360, 324), (-2.5, 5.5), (-1.6, 5.6), grid=1, ticks=1)
    ax.seg(-1.6, -1.6, 5.5, 5.5, "muted", 1.4, dash=True)
    ax.plot(lambda x: x * x, "warn", 1.8, domain=(-2.36, 0), dash=True)
    ax.plot(lambda x: x * x, "path", 2.8, domain=(0, 2.36))
    ax.plot(math.sqrt, "done", 2.8, domain=(0, 5.5))
    ax.seg(2, 4, 4, 2, "ink", 1.2, dash=True)
    ax.dot(2, 4, "path", "(2, 4)", dx=-10, dy=-6, anchor="end")
    ax.dot(4, 2, "done", "(4, 2)", dx=8, dy=20)
    ax.dot(1, 1, "ink")
    ax.label(1.35, 2.9, "*y* = *x*²", "path", 13, anchor="end", dx=-8)
    ax.label(5.0, 2.24, "*y* = √*x*", "done", 13, dy=-14)
    ax.label(4.9, 4.9, "*y* = *x*", "muted", 12.5, dx=-26, dy=-4)
    ax.label(-1.9, 2.6, "cut away", "warn", 12.5, dx=-6, anchor="end")
    return f


@figure("undo-bridge")
def _():
    f = Fig(660, 300, "A bridge seen from the side. The road is 200 metres long between two towers 105 metres high. The cable hangs from the tops of the towers in a parabola whose lowest point is 5 metres above the middle of the road. Two hangers 30 metres long are marked, 50 metres and 150 metres from the left tower.")
    ax = Axes(f, (70, 24, 520, 226), (-12, 212), (0, 118), grid=(50, 25), ticks=(50, 25), xname="", yname="")
    f.text(590, 284, "metres from the left tower", "ink", 12.5, "end")
    f.text(102, 16, "metres above the road", "ink", 12.5, "start")
    ax.seg(-12, 0, 212, 0, "ink", 4)
    for x in (0, 200):
        ax.seg(x, 0, x, 105, "ink", 5)
    for x in range(10, 200, 10):
        if x not in (50, 60, 70, 130, 140, 150):
            ax.seg(x, 0, x, 0.01 * (x - 100) ** 2 + 5, "muted", 0.9)
    ax.plot(lambda x: 0.01 * (x - 100) ** 2 + 5, "path", 2.8, domain=(0, 200))
    for x in (50, 150):
        ax.seg(x, 0, x, 30, "warn", 2.6)
        ax.dot(x, 30, "warn")
        ax.label(x, 14, "30 m", "warn", 13, anchor="start" if x == 50 else "end", dx=8 if x == 50 else -8, bold=True)
    ax.dot(100, 5, "done", "lowest point: 5 m", dx=0, dy=-14, anchor="middle")
    return f


@figure("undo-assay")
def _():
    f = Fig(660, 330, "A curve that rises steeply from 0 and flattens towards the dashed line at the reading 10. A reading of 5, give or take 0.1, leads back to a narrow band of concentrations around 2. A reading of 9.5, give or take 0.1, leads back to a wide band of concentrations from about 31 to 48.")
    r = lambda c: 10 * c / (c + 2)  # noqa: E731
    back = lambda y: 2 * y / (10 - y)  # noqa: E731
    ax = Axes(f, (80, 26, 510, 256), (0, 52), (0, 10.8), grid=(5, 1), ticks=(10, 2), xname="", yname="")
    f.text(590, 316, "concentration in mg/L", "ink", 12.5, "end")
    f.text(92, 16, "reading", "ink", 12.5, "start")
    ax.seg(0, 10, 52, 10, "muted", 1.4, dash=True)
    ax.label(44, 10, "the reading never reaches 10", "muted", 12, dy=-8)
    for mid, colour in [(5.0, "done"), (9.5, "warn")]:
        lo, hi = mid - 0.1, mid + 0.1
        ax.area([(0, lo), (back(lo), lo), (back(lo), 0), (back(hi), 0), (back(hi), hi), (0, hi)], colour)
        ax.seg(0, mid, back(mid), mid, colour, 1.6, dash=True)
        ax.seg(back(mid), mid, back(mid), 0, colour, 1.6, dash=True, arrow=True)
    ax.plot(r, "path", 2.8, domain=(0, 52))
    ax.dot(2, 5, "done", "5.0 ± 0.1 gives 1.92 to 2.08", dx=14, dy=18)
    ax.dot(38, 9.5, "warn")
    ax.label(30, 7.4, "9.5 ± 0.1 gives 31 to 48", "warn", 13, anchor="end")
    return f


@figure("undo-graph")
def _():
    f = Fig(660, 330, "A graph made of straight pieces that rises from left to right, through the points minus 4, minus 3; minus 1, minus 1; 1, 0; 2, 2 and 4, 3.")
    pts = [(-4, -3), (-1, -1), (1, 0), (2, 2), (4, 3)]
    ax = Axes(f, (170, 20, 320, 284), (-5, 5), (-4.4, 4.4), grid=1, ticks=1)
    curve(ax, pts, "path", 2.8)
    for x, y in pts:
        ax.dot(x, y, "path")
    ax.label(3.0, 2.5, "*f*", "path", 16, dx=-4, dy=-14, bold=True)
    return f


# -- polynomial functions -----------------------------------------------------


def thousands(v: float) -> str:
    return f"{v:,.0f}".replace("-", "−")


@figure("poly-parcel")
def _():
    f = Fig(660, 310, "Left: a box with a square end of side s and the length 300 minus 4 s. Right: the volume of the box in litres against the side s in centimetres. The curve starts flat at 0, rises to its highest point of 250 litres at s equal to 50, and falls steeply back to 0 at s equal to 75.")
    # the box
    x, y, s, dx, dy = 28, 150, 62, 118, -52
    front = [(x, y), (x + s, y), (x + s, y + s), (x, y + s)]
    f.poly(front, "path", "active", 2, closed=True)
    f.poly([(x, y), (x + dx, y + dy), (x + s + dx, y + dy), (x + s, y)], "path", "active", 2, closed=True)
    f.poly([(x + s, y), (x + s + dx, y + dy), (x + s + dx, y + s + dy), (x + s, y + s)], "path", "active", 2, closed=True)
    f.text(x + s / 2, y + s + 18, "*s*", "ink", 15)
    f.text(x - 12, y + s / 2 + 2, "*s*", "ink", 15)
    f.text(x + s + dx / 2 + 26, y + s + dy / 2 + 16, "300 − 4*s*", "ink", 14, "start")
    f.text(x + 96, 60, "length + girth = 300 cm", "muted", 12.5)
    ax = Axes(f, (330, 34, 290, 226), (0, 82), (0, 285), grid=(10, 50), ticks=(25, 50), xname="", yname="")
    f.text(620, 296, "side *s* in cm", "ink", 12.5, "end")
    f.text(342, 22, "volume in litres", "ink", 12.5, "start")
    V = lambda t: t * t * (300 - 4 * t) / 1000  # noqa: E731
    ax.plot(V, "path", 2.8, domain=(0, 75))
    for t in (10, 25, 40, 60, 70):
        ax.dot(t, V(t), "path")
    ax.dot(50, 250, "done", "250 litres at *s* = 50", dx=0, dy=-12, anchor="middle")
    ax.dot(75, 0, "warn", "75", dx=6, dy=-10)
    ax.dot(0, 0, "warn")
    return f


@figure("poly-powers")
def _():
    f = Fig(660, 290, "Two panels. Left, the even powers x squared, x to the fourth and x to the sixth: three U shapes through the points minus 1, 1 and 0, 0 and 1, 1. The higher the power, the flatter the curve between minus 1 and 1 and the steeper outside. Right, the odd powers x, x cubed and x to the fifth: they run from bottom left to top right through minus 1, minus 1 and 0, 0 and 1, 1, with the same flattening.")
    for x0, powers, title in [(40, (2, 4, 6), "even powers"), (366, (1, 3, 5), "odd powers")]:
        ax = Axes(f, (x0, 34, 250, 226), (-1.7, 1.7), (-2.6, 2.6), grid=0.5, ticks=1, xname="", yname="")
        for p, colour in zip(powers, ("path", "done", "warn")):
            ax.plot(lambda x, p=p: x**p, colour, 2.4)
        ax.dot(1, 1, "ink")
        ax.dot(-1, 1 if powers[0] == 2 else -1, "ink")
        f.text(x0 + 52, 22, title, "ink", 13.5, bold=True)
        names = ["*x*" + s for s in (("²", "⁴", "⁶") if powers[0] == 2 else ("", "³", "⁵"))]
        for i, (name, colour) in enumerate(zip(names, ("path", "done", "warn"))):
            f.text(x0 + 30 + i * 34, 278, name, colour, 14, bold=True)
    return f


@figure("poly-ends")
def _():
    f = Fig(660, 218, "Four small graphs. Even degree with a positive leading coefficient: both ends go up. Even degree with a negative leading coefficient: both ends go down. Odd degree with a positive leading coefficient: the left end goes down and the right end goes up. Odd degree with a negative leading coefficient: the left end goes up and the right end goes down.")
    even = lambda x: 0.5 * x**4 - 2 * x * x + 0.4  # noqa: E731
    odd = lambda x: 0.45 * x**3 - 1.6 * x  # noqa: E731
    panels = [(even, "even degree, *a* > 0", "both ends up"), (lambda x: -even(x), "even degree, *a* < 0", "both ends down"), (odd, "odd degree, *a* > 0", "left end down, right end up"), (lambda x: -odd(x), "odd degree, *a* < 0", "left end up, right end down")]
    for i, (fn, title, words) in enumerate(panels):
        x0 = 22 + i * 160
        ax = small_axes(f, x0, 40, 136)
        ax.plot(fn, "path", 2.6, domain=(-3, 3))
        f.text(x0 + 68, 18, title, "ink", 12.5, bold=True)
        f.text(x0 + 68, 196, words, "muted", 11.5)
    return f


@figure("poly-leading")
def _():
    f = Fig(660, 300, "The polynomial x cubed minus 6 x squared minus 40 x, drawn solid, and its leading term x cubed, drawn dashed, in two windows. Left, for x between minus 8 and 12, the two curves look nothing alike: the polynomial has a hill and a valley. Right, for x between minus 100 and 100, the two curves can hardly be told apart.")
    p = lambda x: x**3 - 6 * x * x - 40 * x  # noqa: E731
    for x0, xr, yr, grid, ticks, title in [(64, (-8, 12), (-420, 420), (2, 100), (4, 200), "close up"), (392, (-100, 100), (-1.05e6, 1.05e6), (25, 250000), (50, 500000), "from far away")]:
        ax = Axes(f, (x0, 36, 240, 220), xr, yr, grid=grid, ticks=ticks, xname="", yname="", fmt=thousands)
        ax.plot(lambda x: x**3, "muted", 2, dash=True)
        ax.plot(p, "path", 2.6)
        f.text(x0 + 46, 22, title, "ink", 13.5, bold=True)
    f.text(64, 290, "solid: *x*³ − 6*x*² − 40*x*", "path", 13, "start", bold=True)
    f.text(330, 290, "dashed: *x*³ alone", "muted", 13, "start", bold=True)
    return f


@figure("poly-multiplicity")
def _():
    f = Fig(660, 226, "Three small graphs near a zero r. For the factor x minus r to the first power the graph crosses the axis at an angle. For the square it touches the axis and turns back, staying on one side. For the cube it flattens out on the axis and then crosses.")
    panels = [(1, "(*x* − *r*)", "crosses"), (2, "(*x* − *r*)²", "touches and turns back"), (3, "(*x* − *r*)³", "flattens, then crosses")]
    for i, (k, title, words) in enumerate(panels):
        x0 = 44 + i * 204
        ax = small_axes(f, x0, 40, 160)
        ax.plot(lambda x, k=k: 0.9 * (x - 0.6) ** k if k == 1 else 0.55 * (x - 0.6) ** k, "path", 2.8, domain=(-3, 3))
        ax.dot(0.6, 0, "warn", "*r*", dx=4, dy=18)
        f.text(x0 + 80, 16, title, "ink", 14, bold=True)
        f.text(x0 + 80, 218, words, "muted", 12.5)
    return f


def quartic(x):
    return -0.25 * (x + 3) * (x - 1) ** 2 * (x - 4)


@figure("poly-sketch")
def _():
    f = Fig(660, 360, "The graph of minus one quarter times x plus 3 times x minus 1 squared times x minus 4. It comes up from below on the left, crosses the axis at minus 3, rises to a hill about 13.5 high near minus 2, passes through 0, 3, comes down to touch the axis at 1, rises to a second, lower hill between 1 and 4, crosses the axis at 4 and falls away. Signs under the axis: minus, plus, plus, minus.")
    ax = Axes(f, (90, 22, 480, 300), (-5, 6), (-11, 16), grid=(1, 2), ticks=(1, 4))
    ax.plot(quartic, "path", 2.8)
    ax.dot(-3, 0, "warn", "crosses", dx=-10, dy=-10, anchor="end")
    ax.dot(1, 0, "warn", "touches", dx=0, dy=34, anchor="middle")
    ax.dot(4, 0, "warn", "crosses", dx=10, dy=-10)
    ax.dot(0, 3, "done", "(0, 3)", dx=8, dy=-8)
    for x, s in [(-4.2, "−"), (-1.2, "+"), (2.6, "+"), (5.2, "−")]:
        ax.label(x, -9.6, s, "done" if s == "+" else "warn", 20, bold=True)
    ax.label(-4.8, -9.4, "sign:", "muted", 12.5, anchor="start", dx=-20, dy=-22)
    return f


@figure("poly-beam")
def _():
    f = Fig(660, 250, "A beam 4 metres long, fixed in a wall on the left and resting on a post on the right. Under its load it sags below the dashed straight line. It leaves the wall flat, sags deepest about 2.3 metres from the wall, and meets the line again at the post at an angle.")
    x0, x1, base = 90, 570, 80
    d = lambda x: 0.2 * x * x * (4 - x) * (6 - x)  # noqa: E731
    X = lambda x: x0 + (x1 - x0) * x / 4  # noqa: E731
    f.rect(52, 30, 38, 150, "ink", "active", 1.5)
    for k in range(8):
        f.line(52, 48 + k * 19, 90, 30 + k * 19, "muted", 0.9)
    f.poly([(x1, base), (x1 - 16, base + 74), (x1 + 16, base + 74)], "ink", "active", 1.5, closed=True)
    f.line(x0, base, x1, base, "muted", 1.4, dash=True)
    pts = [(X(k / 50), base + 10 * d(k / 50)) for k in range(201)]
    f.poly(pts, "path", None, 5)
    f.dot(X(0), base, "warn")
    f.dot(X(4), base, "warn")
    f.dot(X(2.3), base + 10 * d(2.3), "done")
    f.line(X(2.3), base + 3, X(2.3), base + 10 * d(2.3) - 5, "done", 1.4, dash=True)
    f.text(X(2.3), base + 10 * d(2.3) + 22, "deepest: about 6.7 mm, 2.3 m from the wall", "done", 12.5)
    f.text(X(0) + 12, base - 14, "leaves the wall flat", "warn", 12.5, "start")
    f.text(X(4) - 12, base - 14, "meets the post at an angle", "warn", 12.5, "end")
    for k in range(5):
        f.line(X(k), 196, X(k), 204, "ink", 1)
        f.text(X(k), 220, str(k), "muted", 11.5)
    f.line(x0, 200, x1, 200, "ink", 1.2)
    f.text(x1, 240, "metres from the wall (the sag is drawn about 80 times too deep)", "ink", 12, "end")
    return f


@figure("poly-forecast")
def _():
    f = Fig(660, 340, "Members of a library in hundreds against the year. Four data points at years 0 to 3: 10, 14, 16 and 17. A cubic curve goes exactly through all four, then bends upwards and reaches 80 at year 10. A dashed horizontal line at 30 marks the number of inhabitants; the cubic crosses it just before year 7. A second dashed line at 18 shows where the data seem to level off.")
    p = lambda t: t**3 / 6 - 1.5 * t * t + 16 * t / 3 + 10  # noqa: E731
    ax = Axes(f, (80, 24, 500, 270), (0, 10.6), (0, 88), grid=(1, 10), ticks=(1, 10), xname="", yname="")
    f.text(580, 328, "years since the library opened", "ink", 12.5, "end")
    f.text(92, 16, "members in hundreds", "ink", 12.5, "start")
    ax.seg(0, 30, 10.6, 30, "warn", 1.6, dash=True)
    ax.label(0.3, 30, "everybody in the town: 30", "warn", 12.5, anchor="start", dy=-8)
    ax.seg(3, 18, 10.6, 18, "done", 1.6, dash=True)
    ax.label(10.4, 18, "where the data are heading: about 18", "done", 12.5, anchor="end", dy=16)
    ax.plot(p, "path", 2.6, domain=(0, 10))
    for t, m in [(0, 10), (1, 14), (2, 16), (3, 17)]:
        ax.dot(t, m, "ink")
    ax.dot(10, 80, "path", "the cubic says 80", dx=-10, dy=-4, anchor="end")
    ax.label(1.5, 4.5, "the four counts", "ink", 12.5)
    return f


@figure("poly-match")
def _():
    f = Fig(660, 200, "Four small graphs, A to D, that all meet the axis at minus 2, 0 and 2. A: both ends down, touching the axis at 0 from above. B: from bottom left to top right, crossing at all three. C: both ends up, touching the axis at 0 from below. D: from top left to bottom right, crossing at all three.")
    c = lambda x: x * (x - 2) * (x + 2) / 2  # noqa: E731
    q = lambda x: x * x * (x - 2) * (x + 2) / 2  # noqa: E731
    for i, (fn, name) in enumerate([(lambda x: -q(x), "A"), (c, "B"), (q, "C"), (lambda x: -c(x), "D")]):
        x0 = 22 + i * 160
        ax = small_axes(f, x0, 40, 140)
        f.text(x0 + 6, 26, name, "ink", 16, "start", bold=True)
        ax.plot(fn, "path", 2.6, domain=(-3, 3))
        for r in (-2, 0, 2):
            ax.dot(r, 0, "warn")
    return f


@figure("poly-find")
def _():
    f = Fig(660, 320, "The graph of a polynomial. It comes from below on the left, crosses the axis at minus 1, passes through the point 0, 2, rises a little further, comes down to touch the axis at 2, and rises again to the right.")
    ax = Axes(f, (150, 20, 360, 276), (-3, 5), (-7, 7), grid=1, ticks=(1, 2))
    ax.plot(lambda x: 0.5 * (x + 1) * (x - 2) ** 2, "path", 2.8)
    ax.dot(-1, 0, "warn")
    ax.dot(2, 0, "warn")
    ax.dot(0, 2, "done", "(0, 2)", dx=10, dy=-8)
    return f


@figure("poly-sketch-4")
def _():
    f = Fig(660, 320, "The graph of one half times x plus 2 squared times x minus 3. It comes from below on the left, touches the axis at minus 2, falls through 0, minus 6 to a lowest point of about minus 9.3 near x equal to 1.3, and rises to cross the axis at 3.")
    ax = Axes(f, (130, 20, 400, 276), (-5, 5), (-12, 8), grid=(1, 2), ticks=(1, 4))
    ax.plot(lambda x: 0.5 * (x + 2) ** 2 * (x - 3), "path", 2.8)
    ax.dot(-2, 0, "warn", "touches", dx=0, dy=-12, anchor="middle")
    ax.dot(3, 0, "warn", "crosses", dx=-10, dy=-10, anchor="end")
    ax.dot(0, -6, "done", "(0, −6)", dx=-8, dy=4, anchor="end")
    ax.dot(4 / 3, -250 / 27, "ink", "lowest point between the zeros", dx=0, dy=20, anchor="middle")
    return f


# -- rational functions -------------------------------------------------------


def branches(ax, fn, breaks, colour="path", width=2.6, gap=0.012, dash=False):
    """Plot a function that breaks at the given x values, piece by piece."""
    edges = [ax.xr[0]] + sorted(breaks) + [ax.xr[1]]
    for lo, hi in zip(edges, edges[1:]):
        a = lo + (gap if lo in breaks else 0)
        b = hi - (gap if hi in breaks else 0)
        ax.plot(fn, colour, width, domain=(a, b), dash=dash, samples=600)


@figure("ratio-desk")
def _():
    f = Fig(660, 330, "The average time per caller in minutes against the number of calls per hour. The curve is nearly flat at first: 12 minutes at 5 calls, 30 minutes at 8 calls. Then it turns upwards: 60 minutes at 9 calls and 120 minutes at 9.5 calls, climbing without bound towards the dashed vertical line at 10 calls per hour. A dashed straight line through the first two points reaches only 39 minutes at 9.5 calls.")
    ax = Axes(f, (80, 26, 500, 256), (0, 10.6), (0, 138), grid=(1, 20), ticks=(1, 20), xname="", yname="")
    f.text(580, 316, "calls per hour", "ink", 12.5, "end")
    f.text(92, 16, "average time per caller in minutes", "ink", 12.5, "start")
    ax.seg(10, 0, 10, 138, "warn", 1.8, dash=True)
    ax.label(10, 132, "the limit: 10", "warn", 12.5, anchor="end", dx=-6)
    ax.seg(2, -6, 9.5, 39, "muted", 1.6, dash=True)
    ax.plot(lambda x: 60 / (10 - x), "path", 2.8, domain=(0, 9.57))
    for x, y, dx, dy, anchor in [(5, 12, 0, -12, "middle"), (8, 30, -8, -10, "end"), (9, 60, -10, -4, "end"), (9.5, 120, -10, 0, "end")]:
        ax.dot(x, y, "path", f"{y} min", dx=dx, dy=dy, anchor=anchor)
    ax.dot(9.5, 39, "muted", hollow=True)
    ax.label(4.3, 50, "a straight line through 12 and 30 would give 39 min", "muted", 12.5)
    return f


@figure("ratio-one-over-x")
def _():
    f = Fig(660, 340, "The graph of 1 over x. It has two branches. For positive x it falls from very high near the y-axis and flattens towards the x-axis, passing through one half, 2 and 1, 1 and 2, one half. For negative x it is the same shape turned upside down through the origin. The curve never meets either axis.")
    ax = Axes(f, (150, 20, 360, 290), (-4.5, 4.5), (-3.6, 3.6), grid=1, ticks=1)
    branches(ax, lambda x: 1 / x, [0], gap=0.05)
    for x, y in [(0.5, 2), (1, 1), (2, 0.5), (-1, -1)]:
        ax.dot(x, y, "path")
    ax.label(1, 1, "(1, 1)", "path", 12.5, anchor="start", dx=8, dy=-8)
    ax.label(0.5, 2, "(½, 2)", "path", 12.5, anchor="start", dx=8, dy=-6)
    ax.label(2, 0.5, "(2, ½)", "path", 12.5, anchor="start", dx=4, dy=-10)
    ax.label(3.2, 0.3, "levels off towards 0", "done", 12.5, dy=48)
    ax.label(0.25, 3.1, "blows up near 0", "warn", 12.5, anchor="start", dx=10)
    return f


@figure("ratio-vertical")
def _():
    f = Fig(660, 262, "Two small graphs with a dashed vertical line at x equals r. Left, 1 over x minus r: the curve goes down without bound on the left of the line and up without bound on the right. Right, 1 over x minus r squared: the curve goes up without bound on both sides.")
    for i, (fn, title, words) in enumerate([(lambda x: 0.8 / (x - 0.5), "1 / (*x* − *r*)", "the two sides go opposite ways"), (lambda x: 0.6 / (x - 0.5) ** 2, "1 / (*x* − *r*)²", "the two sides go the same way")]):
        x0 = 110 + i * 270
        ax = small_axes(f, x0, 40, 170)
        ax.seg(0.5, -3, 0.5, 3, "warn", 1.6, dash=True)
        branches(ax, fn, [0.5], gap=0.03)
        ax.label(0.5, -3, "*r*", "warn", 13, dy=16)
        f.text(x0 + 85, 20, title, "ink", 14, bold=True)
        f.text(x0 + 85, 250, words, "muted", 12.5)
    return f


@figure("ratio-far")
def _():
    f = Fig(660, 240, "Three small graphs. First, 5 x over x squared plus 1: the bottom has the higher degree, and the curve settles towards 0 at both ends. Second, 2 x squared minus 1 over x squared plus 1: equal degrees, and the curve settles towards the dashed line y equals 2. Third, x cubed over x squared plus 1: the top has the higher degree, and the curve keeps growing, close to the dashed line y equals x.")
    panels = [
        (lambda x: 5 * x / (x * x + 1), lambda x: 0, "bottom has the higher degree", "settles towards 0"),
        (lambda x: (2 * x * x - 1) / (x * x + 1), lambda x: 2, "equal degrees", "settles towards 2 ÷ 1"),
        (lambda x: x**3 / (x * x + 1), lambda x: x, "top has the higher degree", "keeps growing"),
    ]
    for i, (fn, far, title, words) in enumerate(panels):
        x0 = 30 + i * 210
        ax = Axes(f, (x0, 44, 180, 150), (-8, 8), (-5, 5), grid=2, ticks=0, xname="", yname="", tick_labels=False)
        ax.plot(far, "warn", 1.6, dash=True)
        ax.plot(fn, "path", 2.6, samples=600)
        f.text(x0 + 90, 24, title, "ink", 12.5, bold=True)
        f.text(x0 + 90, 222, words, "muted", 12.5)
    return f


@figure("ratio-hole")
def _():
    f = Fig(660, 300, "Two graphs whose formulas both divide by x minus 2. Left: x squared minus 4, over x minus 2. The graph is the straight line y equals x plus 2 with one point missing, an open circle at 2, 4. Right: x squared minus 3, over x minus 2. The graph breaks at the dashed vertical line x equals 2, going down without bound on its left and up without bound on its right.")
    for x0, fn, title, hole in [(50, lambda x: x + 2, "a hole", True), (370, lambda x: (x * x - 3) / (x - 2), "a vertical asymptote", False)]:
        ax = Axes(f, (x0, 40, 240, 230), (-2, 6), (-4, 12), grid=(1, 2), ticks=(2, 4), xname="", yname="")
        if hole:
            ax.plot(fn, "path", 2.6)
            ax.dot(2, 4, "warn", "nothing at (2, 4)", dx=12, dy=6, hollow=True)
        else:
            ax.seg(2, -4, 2, 12, "warn", 1.6, dash=True)
            branches(ax, fn, [2], gap=0.02)
        f.text(x0 + 150, 24, title, "ink", 13.5, bold=True)
    f.text(50, 292, "(*x*² − 4) / (*x* − 2)", "path", 13, "start", bold=True)
    f.text(370, 292, "(*x*² − 3) / (*x* − 2)", "path", 13, "start", bold=True)
    return f


@figure("ratio-saturation")
def _():
    f = Fig(660, 330, "A saturation curve y equals a times x over x plus b. It leaves the origin along a dashed straight line of slope a over b, bends over, reaches half of a at x equals b and nine tenths of a at x equals 9 b, and levels off below the dashed line at the height a.")
    a, b = 20, 10
    ax = Axes(f, (80, 26, 500, 256), (0, 112), (0, 23), grid=(10, 5), ticks=0, xname="", yname="", tick_labels=False)
    ax.seg(0, a, 112, a, "warn", 1.8, dash=True)
    ax.label(108, a, "the ceiling *a*", "warn", 13, anchor="end", dy=-8, bold=True)
    ax.seg(0, 0, 10.5, 21, "muted", 1.6, dash=True)
    ax.label(11, 21.4, "start: slope *a* / *b*", "muted", 12.5, anchor="start", dx=4)
    ax.plot(lambda x: a * x / (x + b), "path", 2.8, domain=(0, 112))
    ax.seg(b, 0, b, a / 2, "done", 1.4, dash=True)
    ax.seg(0, a / 2, b, a / 2, "done", 1.4, dash=True)
    ax.dot(b, a / 2, "done", "half of *a*, reached at *x* = *b*", dx=10, dy=14)
    ax.seg(9 * b, 0, 9 * b, 0.9 * a, "ink", 1.2, dash=True)
    ax.dot(9 * b, 0.9 * a, "ink", "90% of *a* at *x* = 9*b*", dx=-10, dy=22, anchor="end")
    ax.label(b, 0, "*b*", "done", 13, dy=16, bold=True)
    ax.label(9 * b, 0, "9*b*", "ink", 13, dy=16)
    ax.label(0, a / 2, "*a* / 2", "done", 13, anchor="end", dx=-6, dy=4)
    ax.label(0, a, "*a*", "warn", 13, anchor="end", dx=-6, dy=4, bold=True)
    return f


def two_poles(x):
    return (x * x - 4) / (x * x - 2 * x - 3)


@figure("ratio-sketch")
def _():
    f = Fig(660, 380, "The graph of x squared minus 4, over x squared minus 2 x minus 3. Dashed vertical lines at x equals minus 1 and x equals 3, and a dashed horizontal line at y equals 1. Left branch: just below the horizontal line far left, through the zero at minus 2, then down without bound at minus 1. Middle branch: comes down from above at minus 1, passes through 0, four thirds, crosses the horizontal line at one half, passes through the zero at 2, and goes down without bound at 3. Right branch: comes down from above at 3 and settles towards the horizontal line from above.")
    ax = Axes(f, (80, 22, 500, 320), (-7, 9), (-5, 6), grid=1, ticks=(1, 1))
    for r in (-1, 3):
        ax.seg(r, -5, r, 6, "warn", 1.6, dash=True)
    ax.seg(-7, 1, 9, 1, "done", 1.6, dash=True)
    branches(ax, two_poles, [-1, 3], gap=0.02)
    ax.dot(-2, 0, "ink")
    ax.dot(2, 0, "ink")
    ax.dot(0, 4 / 3, "ink", "(0, 4/3)", dx=10, dy=-22)
    ax.dot(0.5, 1, "done", "(0.5, 1)", dx=14, dy=-7)
    ax.label(-5.6, 1, "*y* = 1", "done", 12.5, dy=-8)
    ax.label(-1, -4.4, "*x* = −1", "warn", 12.5, anchor="end", dx=-6)
    ax.label(3, -4.4, "*x* = 3", "warn", 12.5, anchor="start", dx=6)
    return f


@figure("ratio-mix")
def _():
    f = Fig(660, 310, "The share of juice in the drink in per cent against the litres of concentrate added. The curve starts at 20 per cent, rises quickly at first, passes 50 per cent at 10 litres and 70 per cent at 50 litres, and flattens out below the dashed line at 80 per cent, which it never reaches.")
    ax = Axes(f, (80, 26, 500, 240), (0, 105), (0, 92), grid=(10, 10), ticks=(10, 20), xname="", yname="")
    f.text(580, 300, "litres of concentrate added", "ink", 12.5, "end")
    f.text(92, 16, "juice in per cent", "ink", 12.5, "start")
    ax.seg(0, 80, 105, 80, "warn", 1.8, dash=True)
    ax.label(100, 80, "the concentrate itself: 80%", "warn", 12.5, anchor="end", dy=-8)
    ax.plot(lambda x: 100 * (2 + 0.8 * x) / (10 + x), "path", 2.8, domain=(0, 105))
    ax.dot(0, 20, "path", "20%", dx=10, dy=6)
    ax.dot(10, 50, "done", "50% at 10 litres", dx=10, dy=8)
    ax.dot(50, 70, "done", "70% at 50 litres", dx=0, dy=22, anchor="middle")
    return f


@figure("ratio-speed")
def _():
    f = Fig(660, 320, "The average speed of a falling stone between second 2 and second t, against t. The points lie on a straight line that rises from 9.8 at t equals 0 to 29.4 at t equals 4. At t equals 2 the line has an open circle at the height 19.6: the formula gives no value there.")
    ax = Axes(f, (90, 26, 480, 250), (0, 4.3), (0, 33), grid=(0.5, 5), ticks=(1, 10), xname="", yname="")
    f.text(570, 308, "*t* in seconds", "ink", 12.5, "end")
    f.text(102, 16, "average speed between 2 and *t*, in m/s", "ink", 12.5, "start")
    ax.plot(lambda t: 4.9 * (t + 2), "path", 2.6, domain=(0, 4.2))
    for t in (1, 1.5, 1.9, 2.1, 2.5, 3):
        ax.dot(t, 4.9 * (t + 2), "path")
    ax.seg(2, 0, 2, 19.6, "warn", 1.3, dash=True)
    ax.seg(0, 19.6, 2, 19.6, "warn", 1.3, dash=True)
    ax.dot(2, 19.6, "warn", "no value at *t* = 2", dx=12, dy=14, hollow=True)
    ax.label(0, 19.6, "19.6", "warn", 12.5, anchor="start", dx=6, dy=-6, bold=True)
    return f


@figure("ratio-find")
def _():
    f = Fig(660, 340, "A graph with two branches. A dashed vertical line at x equals minus 1 and a dashed horizontal line at y equals 2. The right branch comes up from below next to the vertical line, passes through 0, minus 2 and the zero at 1, 0, and settles towards the horizontal line from below. The left branch lies above the horizontal line and goes up without bound next to the vertical line.")
    ax = Axes(f, (130, 20, 400, 296), (-7, 7), (-5, 9), grid=1, ticks=(1, 1))
    ax.seg(-1, -5, -1, 9, "warn", 1.6, dash=True)
    ax.seg(-7, 2, 7, 2, "done", 1.6, dash=True)
    branches(ax, lambda x: 2 - 4 / (x + 1), [-1], gap=0.02)
    ax.dot(1, 0, "ink")
    ax.dot(0, -2, "ink")
    return f


@figure("ratio-sketch-4")
def _():
    f = Fig(660, 340, "The graph of 2 x over x squared minus 1, in three branches, with dashed vertical lines at x equals minus 1 and x equals 1. Far left the curve lies just below the x-axis and goes down without bound at minus 1. The middle branch comes down from above at minus 1, passes through the origin, and goes down without bound at 1. The right branch comes down from above at 1 and settles towards the x-axis from above.")
    ax = Axes(f, (130, 20, 400, 296), (-5, 5), (-5, 5), grid=1, ticks=1)
    for r in (-1, 1):
        ax.seg(r, -5, r, 5, "warn", 1.6, dash=True)
    branches(ax, lambda x: 2 * x / (x * x - 1), [-1, 1], gap=0.02)
    ax.dot(0, 0, "ink")
    ax.dot(2, 4 / 3, "path", "(2, 4/3)", dx=8, dy=-8)
    ax.dot(-2, -4 / 3, "path", "(−2, −4/3)", dx=-8, dy=16, anchor="end")
    return f


# ---------------------------------------------------------------- 3.8 functions in pieces


def step(ax, x1, x2, y, colour="path", left="hollow", right="dot", width=2.8):
    """One horizontal piece of a staircase, with the kind of dot at each end (hollow, dot or None)."""
    ax.seg(x1, y, x2, y, colour, width)
    for x, kind in ((x1, left), (x2, right)):
        if kind:
            ax.dot(x, y, colour, hollow=(kind == "hollow"))


TAX = [(0, 0), (12000, 0), (50000, 7600), (70000, 15600)]


@figure("piece-tax")
def _():
    f = Fig(660, 330, "The tax against the income in a year. The graph is in three straight pieces that join up: flat at zero up to 12,000, rising gently to 7,600 at 50,000, and rising twice as steeply after that. At 49,000 the tax is 7,400 and at 52,000 it is 8,400. A separate open circle far above the graph, at 52,000 and 20,800, marks the tax that the worker feared.")
    ax = Axes(f, (84, 34, 520, 240), (0, 70000), (0, 24000), grid=(10000, 2000), ticks=(10000, 4000), xname="", yname="", fmt=thousands)
    f.text(604, 318, "income in a year", "ink", 12.5, "end")
    f.text(96, 20, "tax", "ink", 12.5, "start")
    for x in (12000, 50000):
        ax.seg(x, 0, x, 24000, "muted", 1.2, dash=True)
    ax.label(6000, 22700, "0%", "muted", 12.5)
    ax.label(31000, 22700, "20% of this part", "muted", 12.5)
    ax.label(60000, 22700, "40% of this part", "muted", 12.5)
    curve(ax, TAX, "path", 2.8)
    ax.dot(12000, 0, "path")
    ax.dot(50000, 7600, "path")
    ax.dot(49000, 7400, "done", "49,000: tax 7,400", dx=-10, dy=-12, anchor="end")
    ax.dot(52000, 8400, "done", "52,000: tax 8,400", dx=12, dy=8)
    ax.dot(52000, 20800, "warn", hollow=True)
    ax.label(52000, 20800, "the fear: 40% of all 52,000 is 20,800", "warn", 12.5, anchor="end", dx=-12, dy=4)
    return f


@figure("piece-steps")
def _():
    f = Fig(660, 290, "The fee of a car park against the hours parked. Four flat pieces at rising heights, like stairs: 2 up to one hour, 4 up to two hours, 6 up to four hours, and 10 for longer. Each piece has an open circle at its left end and a filled dot at its right end.")
    ax = Axes(f, (70, 34, 520, 200), (0, 6.5), (0, 12), grid=(1, 2), ticks=(1, 2), xname="", yname="")
    f.text(590, 278, "hours parked", "ink", 12.5, "end")
    f.text(82, 20, "fee", "ink", 12.5, "start")
    step(ax, 0, 1, 2)
    step(ax, 1, 2, 4)
    step(ax, 2, 4, 6)
    step(ax, 4, 6.5, 10, right=None)
    ax.label(1.0, 4, "at exactly 1 hour the fee is still 2", "ink", 12.5, anchor="start", dx=44, dy=-44)
    f.line(ax.X(1.0) + 40, ax.Y(4) - 36, ax.X(1.0) + 6, ax.Y(2) - 8, "ink", 1.2, arrow=True)
    ax.label(5.2, 10, "more than 4 hours: day ticket", "path", 12.5, dy=-12)
    return f


@figure("piece-abs")
def _():
    f = Fig(660, 250, "Three small graphs made of straight pieces. First, the absolute value of x: a V with its corner at the origin. Second, the larger of 0 and x: flat at zero on the left of the origin and the line y equals x on the right. Third, x kept between minus 1 and 1: flat at minus 1 on the left, the line y equals x in the middle, and flat at 1 on the right.")
    panels = [
        (30, lambda x: abs(x), "the absolute value of *x*"),
        (240, lambda x: max(0.0, x), "max(0, *x*)"),
        (450, lambda x: min(max(x, -1.0), 1.0), "*x* kept between −1 and 1"),
    ]
    for x0, fn, title in panels:
        ax = small_axes(f, x0, 14, 180)
        ax.plot(fn, "path", 2.8)
        f.text(x0 + 90, 218, title, "ink", 13, bold=True)
    f.text(120, 238, "corner at 0", "muted", 12)
    f.text(330, 238, "corner at 0", "muted", 12)
    f.text(540, 238, "corners at −1 and 1", "muted", 12)
    return f


@figure("piece-floor")
def _():
    f = Fig(660, 310, "Two staircase graphs. Left, the floor of x: on each stretch from a whole number n up to, but not including, n plus 1 the value is n. Each stair has a filled dot at its left end and an open circle at its right end. Right, the ceiling of x: on each stretch from above n minus 1 up to and including n the value is n. Each stair has an open circle at its left end and a filled dot at its right end. A dashed line y equals x runs through both: the floor never lies above it and the ceiling never lies below it.")
    for x0, kind in ((50, "floor"), (370, "ceiling")):
        ax = Axes(f, (x0, 40, 240, 240), (-3.5, 3.5), (-3.5, 3.5), grid=1, ticks=1, xname="", yname="")
        ax.seg(-3.5, -3.5, 3.5, 3.5, "muted", 1.2, dash=True)
        for k in range(-3, 4):
            if kind == "floor":
                step(ax, k, min(k + 1, 3.5), k, left="dot", right="hollow" if k < 3 else None)
            else:
                step(ax, max(k - 1, -3.5), k, k, left="hollow" if k > -3 else None, right="dot")
        f.text(x0 + 120, 24, "the floor of *x*" if kind == "floor" else "the ceiling of *x*", "ink", 13.5, bold=True)
    return f


@figure("piece-mod")
def _():
    f = Fig(660, 200, "A table with three rows for the whole numbers a from minus 7 to 7. First row: a itself. Second row: the remainder of a on division by 3 with the floor. It runs 2, 0, 1, 2, 0, 1 and so on without a break through zero. Third row: the remainder after cutting off the decimals, as the per cent sign of C, Java and JavaScript gives it. For a of zero or more it agrees with the second row. For negative a it gives minus 1, 0, minus 2, minus 1, 0, minus 2, minus 1: the pattern is mirrored and the values are negative.")
    xs = [176 + 31 * i for i in range(15)]
    f.text(160, 40, "*a*", "ink", 13.5, "end", bold=True)
    f.text(160, 88, "with the floor", "path", 13, "end", bold=True)
    f.text(160, 136, "by cutting off", "warn", 13, "end", bold=True)
    f.line(170, 56, 632, 56, "muted", 1)
    for i, a in enumerate(range(-7, 8)):
        f.text(xs[i], 40, n(a), "ink", 13.5)
        f.text(xs[i], 88, n(a % 3), "path", 14, bold=True)
        cut = a - 3 * int(a / 3)
        f.text(xs[i], 136, n(cut), "warn" if cut < 0 else "ink", 14, bold=cut < 0)
    f.line(xs[7] - 15.5, 24, xs[7] - 15.5, 150, "muted", 1, dash=True)
    f.text(xs[3], 178, "negative *a*: the two disagree", "warn", 12.5)
    f.text(xs[11], 178, "*a* ≥ 0: the two agree", "ink", 12.5)
    return f


@figure("piece-net")
def _():
    f = Fig(660, 340, "The income after tax against the gross income. Three straight pieces that join up, each flatter than the one before: the line y equals x up to 12,000, then on to the point 50,000 and 42,400, then on to 70,000 and 54,400. A dashed horizontal line at 40,000 meets the middle piece above 47,000. A dashed line y equals x shows what the income would be without tax.")
    ax = Axes(f, (84, 30, 500, 256), (0, 70000), (0, 64000), grid=(10000, 8000), ticks=(10000, 8000), xname="", yname="", fmt=thousands)
    f.text(584, 330, "gross income", "ink", 12.5, "end")
    f.text(96, 18, "income after tax", "ink", 12.5, "start")
    ax.seg(0, 0, 64000, 64000, "muted", 1.2, dash=True)
    ax.label(56000, 56000, "no tax", "muted", 12.5, anchor="end", dx=-10, dy=-2)
    curve(ax, [(0, 0), (12000, 12000), (50000, 42400), (70000, 54400)], "path", 2.8)
    ax.dot(12000, 12000, "path", "(12,000, 12,000)", dx=12, dy=8)
    ax.dot(50000, 42400, "path", "(50,000, 42,400)", dx=10, dy=12)
    ax.seg(0, 40000, 47000, 40000, "done", 1.8, dash=True)
    ax.seg(47000, 40000, 47000, 0, "done", 1.8, dash=True, arrow=True)
    ax.dot(47000, 40000, "done")
    ax.label(0, 40000, "40,000 after tax", "done", 12.5, anchor="start", dx=8, dy=-8)
    ax.label(47000, 4000, "47,000", "done", 13, anchor="start", dx=8, bold=True)
    return f


@figure("piece-plan")
def _():
    f = Fig(660, 320, "The monthly cost of two phone plans against the data used in gigabytes. Plan A is flat at 10 up to 5 gigabytes and then climbs in stairs of 3 for each started gigabyte: 13, 16, 19, 22, 25 and so on. Plan B is a flat line at 22. The stairs of plan A lie below the line up to 8 gigabytes, lie on it between 8 and 9, and lie above it after 9.")
    ax = Axes(f, (70, 30, 520, 236), (0, 12), (0, 36), grid=(1, 4), ticks=(1, 4), xname="", yname="")
    f.text(590, 310, "gigabytes used in the month", "ink", 12.5, "end")
    f.text(82, 18, "cost in the month", "ink", 12.5, "start")
    ax.seg(0, 22, 12, 22, "compare", 2.6)
    ax.label(1.2, 22, "plan B: 22", "compare", 13, dy=-10, bold=True)
    step(ax, 0, 5, 10, left="dot")
    for k in range(1, 8):
        step(ax, 4 + k, 5 + k, 10 + 3 * k)
    ax.label(2.5, 10, "plan A", "path", 13, dy=-10, bold=True)
    ax.label(8, 19, "8 GB: A costs 19", "done", 12.5, anchor="start", dx=10, dy=14)
    ax.label(9.2, 25, "over 9 GB: 25 and more", "warn", 12.5, anchor="end", dx=-34, dy=-8)
    return f


@figure("piece-find")
def _():
    f = Fig(660, 300, "A graph in three straight pieces. The first rises from a filled dot at minus 3, 1 to an open circle at 0, 4. The second is flat at the height 2, from a filled dot at 0, 2 to 2, 2. The third falls from 2, 2 to a filled dot at 5, minus 1.")
    ax = Axes(f, (90, 20, 480, 250), (-4, 6), (-2, 5.2), grid=1, ticks=1, xname="", yname="")
    ax.seg(-3, 1, 0, 4, "path", 2.8)
    ax.dot(-3, 1, "path")
    ax.dot(0, 4, "path", hollow=True)
    ax.seg(0, 2, 2, 2, "path", 2.8)
    ax.dot(0, 2, "path")
    ax.seg(2, 2, 5, -1, "path", 2.8)
    ax.dot(2, 2, "path")
    ax.dot(5, -1, "path")
    return f


@figure("piece-cliff")
def _():
    f = Fig(660, 330, "What a family has in a year against what it earns, for earnings from 24,000 to 40,000. Up to 30,000 the solid line lies 2,400 above the dashed line y equals x and ends in a filled dot at 30,000 and 32,400. Just above 30,000 it drops to an open circle at 30,000 and 30,000 and then follows y equals x. It is back at the height 32,400 only at earnings of 32,400. A second, dashed green line starts at the filled dot and rises more gently, meeting y equals x at 36,000.")
    ax = Axes(f, (84, 30, 500, 250), (24000, 40000), (24000, 42000), grid=(2000, 2000), ticks=(4000, 4000), xname="", yname="", fmt=thousands)
    f.text(584, 322, "earned in a year", "ink", 12.5, "end")
    f.text(96, 18, "earned plus benefit", "ink", 12.5, "start")
    ax.seg(24000, 24000, 40000, 40000, "muted", 1.2, dash=True)
    ax.seg(30000, 32400, 36000, 36000, "done", 2.2, dash=True)
    ax.label(33000, 34200, "benefit taken away step by step", "done", 12.5, anchor="end", dx=-10, dy=-10)
    ax.seg(24000, 26400, 30000, 32400, "path", 2.8)
    ax.seg(30000, 30000, 40000, 40000, "path", 2.8)
    ax.dot(30000, 32400, "path")
    ax.dot(30000, 30000, "path", hollow=True)
    ax.seg(30000, 32400, 32400, 32400, "warn", 1.8, dash=True)
    ax.dot(32400, 32400, "warn", "level again at 32,400", dx=12, dy=14)
    ax.label(30000, 30000, "the drop: 2,400", "warn", 12.5, anchor="start", dx=12, dy=12)
    return f


@figure("piece-saw")
def _():
    f = Fig(660, 220, "The graph of x minus the floor of x. It is a row of equal teeth: on each stretch from a whole number n to n plus 1 it rises in a straight line from a filled dot at the height 0 to an open circle at the height 1, and then starts again at 0.")
    ax = Axes(f, (60, 20, 540, 170), (-3, 3.6), (-0.4, 1.4), grid=(1, 0.5), ticks=(1, 0.5), xname="", yname="")
    for k in range(-3, 4):
        end = min(k + 1, 3.6)
        ax.seg(k, 0, end, end - k, "path", 2.8)
        ax.dot(k, 0, "path")
        if k < 3:
            ax.dot(k + 1, 1, "path", hollow=True)
    return f


# ---------------------------------------------------------------- 3.9 choosing a function

BOYLE = [
    (48, 29.125), (46, 30.5625), (44, 31.9375), (42, 33.5), (40, 35.3125), (38, 37.0), (36, 39.3125), (34, 41.625), (32, 44.1875),
    (30, 47.0625), (28, 50.3125), (26, 54.3125), (24, 58.8125), (23, 61.3125), (22, 64.0625), (21, 67.0625), (20, 70.6875),
    (19, 74.125), (18, 77.875), (17, 82.75), (16, 87.875), (15, 93.0625), (14, 100.4375), (13, 107.8125), (12, 117.5625),
]


@figure("choose-pizza")
def _():
    f = Fig(660, 320, "Left: three round pizzas drawn to scale, 20, 30 and 40 centimetres across, priced 6.00, 13.50 and 24.00. Right: the price against the diameter. The three prices lie on a curve that bends upwards. A dashed straight line through the first two prices reaches only 21 at 40 centimetres, 3 below the real price.")
    x = 18
    for d, price in ((20, "6.00"), (30, "13.50"), (40, "24.00")):
        r = d * 1.3
        f.circle(x + r, 262 - r, r, "path", "active", 2)
        f.text(x + r, 262 - r + 5, price, "ink", 14, bold=True)
        f.text(x + r, 284, f"{d} cm", "ink", 12.5)
        x += 2 * r + 14
    ax = Axes(f, (350, 34, 270, 230), (0, 45), (0, 28), grid=(10, 4), ticks=(10, 8), xname="", yname="")
    f.text(620, 306, "diameter in cm", "ink", 12.5, "end")
    f.text(362, 20, "price", "ink", 12.5, "start")
    ax.plot(lambda d: 0.015 * d * d, "path", 2.8, domain=(0, 43))
    ax.seg(14, 1.5, 44, 24, "warn", 1.8, dash=True)
    for d in (20, 30, 40):
        ax.dot(d, 0.015 * d * d, "done")
    ax.dot(40, 21, "warn", hollow=True)
    ax.label(40, 21, "a straight line says 21", "warn", 12.5, anchor="end", dx=-44, dy=-40)
    return f


@figure("choose-families")
def _():
    f = Fig(660, 350, "Six small graphs, one for each family. A line that rises evenly. A quadratic that bends upwards more and more. A power function, here a square root, that rises fast and then more slowly without levelling off. An exponential that starts flat and then shoots up. An inverse proportion that falls steeply and then flattens towards zero. A saturation curve that rises and levels off below a dashed ceiling.")
    panels = [
        (lambda x: 0.7 * x + 0.6, "line", "equal steps add the same"),
        (lambda x: 0.24 * x * x + 0.1, "quadratic", "the additions grow evenly"),
        (lambda x: 1.9 * x**0.5, "power", "double *x*: *y* times a fixed number"),
        (lambda x: 0.24 * 2**x, "exponential (Stage 4)", "equal steps multiply by the same"),
        (lambda x: 1.3 / x, "inverse proportion", "*x* times *y* stays the same"),
        (lambda x: 4.2 * x / (x + 0.7), "saturation", "levels off below a ceiling"),
    ]
    for i, (fn, title, sign) in enumerate(panels):
        x0 = 15 + 215 * (i % 3)
        y0 = 30 + 172 * (i // 3)
        ax = Axes(f, (x0, y0, 200, 106), (0, 4), (0, 4.2), grid=1, ticks=0, xname="", yname="", tick_labels=False)
        if title == "saturation":
            ax.seg(0, 3.9, 4, 3.9, "warn", 1.4, dash=True)
        ax.plot(fn, "path", 2.8, domain=(0.32 if title == "inverse proportion" else 0.0, 4))
        f.text(x0 + 100, y0 - 10, title, "ink", 13, bold=True)
        f.text(x0 + 100, y0 + 126, sign, "muted", 11.5)
    return f


@figure("choose-turbine")
def _():
    f = Fig(660, 340, "The power of a wind turbine in kilowatts against the wind speed. Below 3 metres per second the power is zero. From 3 to 12 it rises along a steep curve through five measured points: 32 at 4, 108 at 6, 256 at 8, 500 at 10 and 864 at 12. From 12 to 25 it is flat at 864. Above 25 it is zero again. A dashed straight line through the first two points reaches only 336 at 12.")
    ax = Axes(f, (80, 34, 520, 240), (0, 28), (0, 1000), grid=(2, 100), ticks=(4, 200), xname="", yname="", fmt=thousands)
    f.text(600, 326, "wind speed in metres per second", "ink", 12.5, "end")
    f.text(92, 20, "power in kilowatts", "ink", 12.5, "start")
    ax.plot(lambda v: 0.5 * v**3, "muted", 1.4, domain=(12, 12.59), dash=True)
    ax.seg(4, 32, 12, 336, "warn", 1.8, dash=True)
    ax.dot(12, 336, "warn", hollow=True)
    ax.label(12, 336, "a straight line through the first two: 336", "warn", 12.5, anchor="start", dx=12, dy=5)
    ax.seg(0, 0, 3, 0, "path", 2.8)
    ax.plot(lambda v: 0.5 * v**3, "path", 2.8, domain=(3, 12))
    ax.seg(12, 864, 25, 864, "path", 2.8)
    ax.seg(25, 0, 28, 0, "path", 2.8)
    ax.dot(25, 864, "path")
    ax.dot(25, 0, "path", hollow=True)
    for v in (4, 6, 8, 10, 12):
        ax.dot(v, 0.5 * v**3, "done")
    ax.label(18.5, 864, "held at the rated power, 864", "path", 12.5, dy=-10)
    ax.label(26.5, 0, "shut down", "path", 12, dy=-10)
    ax.label(8, 256, "measured", "done", 12.5, anchor="end", dx=-10, dy=-2)
    return f


@figure("choose-cables")
def _():
    f = Fig(660, 190, "Five small networks with 2, 3, 4, 5 and 6 computers drawn as dots on a circle. In each one every pair of dots is joined by a line. The numbers of lines are 1, 3, 6, 10 and 15.")
    for i, k in enumerate(range(2, 7)):
        cx, cy, r = 72 + 129 * i, 78, 44
        pts = [(cx + r * math.sin(2 * math.pi * j / k), cy - r * math.cos(2 * math.pi * j / k)) for j in range(k)]
        for a in range(k):
            for b in range(a + 1, k):
                f.line(pts[a][0], pts[a][1], pts[b][0], pts[b][1], "path", 1.6)
        for px, py in pts:
            f.dot(px, py, "ink", 5)
        f.text(cx, 150, f"*n* = {k}", "ink", 13)
        f.text(cx, 172, f"{k * (k - 1) // 2} cable" + ("" if k == 2 else "s"), "path", 13, bold=True)
    return f


@figure("choose-fork")
def _():
    f = Fig(660, 330, "The number of users against the month. Three counts are marked: 100, 200 and 400 in months 1, 2 and 3. Two curves pass through all three. One doubles every month and reaches 800 in month 4 and 3,200 in month 6. The other is a quadratic and reaches 700 in month 4 and 1,600 in month 6.")
    ax = Axes(f, (84, 30, 500, 244), (0, 6.6), (0, 3400), grid=(1, 400), ticks=(1, 800), xname="", yname="", fmt=thousands)
    f.text(584, 318, "month", "ink", 12.5, "end")
    f.text(96, 18, "users", "ink", 12.5, "start")
    ax.plot(lambda t: 50 * 2**t, "path", 2.6, domain=(0.3, 6.08))
    ax.plot(lambda t: 50 * t * t - 50 * t + 100, "compare", 2.6, domain=(0.3, 6.4))
    for t, y in ((1, 100), (2, 200), (3, 400)):
        ax.dot(t, y, "ink")
    ax.dot(4, 800, "path", "800", dx=-10, dy=-10, anchor="end", hollow=True)
    ax.dot(4, 700, "compare", "700", dx=10, dy=14, hollow=True)
    ax.label(5.55, 2500, "doubling every month", "path", 12.5, anchor="end", dx=-12)
    ax.label(6.3, 1300, "a quadratic", "compare", 12.5, anchor="end", dx=0, dy=30)
    ax.label(2, 200, "the three counts", "ink", 12.5, anchor="start", dx=-40, dy=-60)
    return f


@figure("choose-residuals")
def _():
    f = Fig(660, 300, "Two small graphs of measured points with a fitted straight line, and a short stick from each point to the line. Left: the points lie now above and now below the line, in no order. Right: the points at the two ends lie on the line and all the points between them lie above it, in one arch.")
    left = [(1, 1.8), (2, 1.75), (3, 2.65), (4, 2.7), (5, 3.7), (6, 3.9), (7, 4.75)]
    right = [(1, 1.5), (2, 2.55), (3, 3.3), (4, 3.9), (5, 4.35), (6, 4.7), (7, 5.0)]
    for x0, pts, title in ((40, left, "errors with no order: the family fits"), (360, right, "errors in a run: the wrong family")):
        ax = Axes(f, (x0, 40, 260, 220), (0, 8), (0, 6), grid=1, ticks=0, xname="", yname="", tick_labels=False)
        (xa, ya), (xb, yb) = (pts[0], pts[-1]) if x0 > 100 else ((1, 1.5), (7, 4.5))
        line = lambda x: ya + (yb - ya) * (x - xa) / (xb - xa)  # noqa: E731
        ax.seg(0.3, line(0.3), 7.7, line(7.7), "path", 2.2)
        for x, y in pts:
            ax.seg(x, line(x), x, y, "warn", 2.4)
            ax.dot(x, y, "ink")
        f.text(x0 + 130, 24, title, "ink", 13, bold=True)
    return f


@figure("choose-boyle")
def _():
    f = Fig(660, 350, "Boyle's 25 measurements of 1662: the pressure on a trapped parcel of air, in inches of mercury, against the space it takes up. The points fall from about 118 inches at 12 spaces to about 29 inches at 48 spaces along a curve of the form constant over x. Three points are marked: 48 spaces at 29 and 2 sixteenths inches, 24 spaces at 58 and 13 sixteenths, and 12 spaces at 117 and 9 sixteenths.")
    ax = Axes(f, (80, 34, 500, 250), (8, 52), (0, 130), grid=(4, 10), ticks=(8, 20), xname="", yname="")
    f.text(580, 336, "space taken up by the air (Boyle's column A)", "ink", 12.5, "end")
    f.text(92, 20, "pressure in inches of mercury (column D)", "ink", 12.5, "start")
    ax.plot(lambda x: 1398 / x, "path", 2.2, domain=(10.9, 52))
    for x, y in BOYLE:
        ax.dot(x, y, "ink")
    for x, y, label in ((48, 29.125, "48 spaces: 29 2/16"), (24, 58.8125, "half the space: 58 13/16"), (12, 117.5625, "a quarter: 117 9/16")):
        ax.dot(x, y, "done")
        ax.label(x, y, label, "done", 12.5, anchor="end" if x == 48 else "start", dx=10 if x == 48 else 12, dy=24 if x == 48 else -4, bold=True)
    return f


# -- mixed practice -----------------------------------------------------------


@figure("mix3-bikes")
def _():
    f = Fig(660, 330, "The number of bikes at a station against the time of day, from 6 to 19 hours. The graph falls in a straight line from 20 bikes at 6 to 2 bikes at 9, stays at 2 until 11, jumps to 16 at 11, stays at 16 until 13, falls in a straight line to 10 at 16 and rises in a straight line to 22 at 19. At 11 there is a hollow dot at 2 and a filled dot at 16.")
    ax = Axes(f, (70, 34, 540, 236), (6, 19.6), (0, 25), grid=(1, 2), ticks=(1, 4), xname="", yname="")
    f.text(610, 318, "time of day, in hours", "ink", 12.5, "end")
    f.text(82, 20, "bikes at the station", "ink", 12.5, "start")
    pts = [(6, 20), (9, 2), (11, 2)]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        ax.seg(x1, y1, x2, y2, "path", 2.8)
    pts = [(11, 16), (13, 16), (16, 10), (19, 22)]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        ax.seg(x1, y1, x2, y2, "path", 2.8)
    ax.seg(11, 2, 11, 16, "muted", 1.2, dash=True)
    ax.dot(11, 2, "path", hollow=True)
    ax.dot(11, 16, "path")
    ax.dot(6, 20, "path")
    ax.dot(19, 22, "path")
    return f


@figure("mix3-match")
def _():
    f = Fig(660, 210, "Four small graphs on grids of unit squares. Graph A is a smooth curve through the origin that rises to a hill at minus 1 with the height 2, falls to a valley at 1 with the height minus 2 and rises again. Graph B has two branches on either side of a dashed vertical line at 1 and approaches a dashed horizontal line at the height 1; the left branch passes through minus 1 on the horizontal axis. Graph C is a V with its corner at the point 1, minus 2. Graph D is a single smooth hump with its top at the height 3 above the origin; it stays above the horizontal axis and flattens towards it on both sides.")
    names = ["A", "B", "C", "D"]
    for i, name in enumerate(names):
        ax = Axes(f, (12 + 162 * i, 20, 150, 150), (-4, 4), (-4, 4), grid=1, ticks=0, xname="", yname="", tick_labels=False)
        f.text(16 + 162 * i, 194, name, "ink", 15, "start", bold=True)
        if name == "A":
            ax.plot(lambda x: x**3 - 3 * x, "path", 2.6, domain=(-2.19, 2.19), samples=300)
        elif name == "B":
            ax.seg(1, -4, 1, 4, "muted", 1.3, dash=True)
            ax.seg(-4, 1, 4, 1, "muted", 1.3, dash=True)
            ax.plot(lambda x: (x + 1) / (x - 1), "path", 2.6, domain=(-4, 0.6), samples=300)
            ax.plot(lambda x: (x + 1) / (x - 1), "path", 2.6, domain=(1.667, 4), samples=300)
        elif name == "C":
            ax.seg(-4, 3, 1, -2, "path", 2.6)
            ax.seg(1, -2, 4, 1, "path", 2.6)
        else:
            ax.plot(lambda x: 3 / (x * x + 1), "path", 2.6, samples=300)
    return f


# -- paper lab: Hubble 1929 ---------------------------------------------------

HUBBLE = [(0.032, 170), (0.034, 290), (0.214, -130), (0.263, -70), (0.275, -185), (0.275, -220), (0.45, 200), (0.5, 290), (0.5, 270), (0.63, 200), (0.8, 300), (0.9, -30), (0.9, 650), (0.9, 150), (0.9, 500), (1.0, 920), (1.1, 450), (1.1, 500), (1.4, 500), (1.7, 960), (2.0, 500), (2.0, 850), (2.0, 800), (2.0, 1090)]


def hubble_fmt(v: float) -> str:
    return thousands(v) if abs(v) >= 10 or v == 0 else f"{v:g}"


def hubble_axes(f):
    ax = Axes(f, (80, 34, 520, 250), (0, 2.25), (-320, 1250), grid=(0.25, 100), ticks=(0.5, 200), xname="", yname="", fmt=hubble_fmt)
    f.text(600, 322, "distance in millions of parsecs", "ink", 12.5, "end")
    f.text(92, 20, "velocity in km/s", "ink", 12.5, "start")
    return ax


@figure("lab-hubble-points")
def _():
    f = Fig(660, 334, "Hubble's 24 nebulae as points, with the distance from 0 to 2 million parsecs on the horizontal axis and the velocity from minus 300 to 1,200 kilometres a second on the vertical axis. Five points lie below the horizontal axis, all at distances under 1. The points rise from lower left to upper right as a wide, loose band. Four points stand above one another at the distance 2, between 500 and 1,090.")
    ax = hubble_axes(f)
    for r, v in HUBBLE:
        ax.dot(r, v, "path")
    ax.label(2.0, 1090, "four in the Virgo cluster", "muted", 12, anchor="end", dx=-12, dy=-4)
    ax.label(0.275, -220, "approaching", "muted", 12, anchor="start", dx=12, dy=14)
    return f


@figure("lab-hubble-fit")
def _():
    f = Fig(660, 334, "The same 24 points, drawn pale. Three large dots mark the averages of the near, the middle and the far group, at about 0.22 and 8, 0.78 and 361, and 1.66 and 706. A solid line from the origin with the slope 424 passes close to the middle and the far dot and above the near one. A dashed line from the origin with the slope 500 lies above it.")
    ax = hubble_axes(f)
    for r, v in HUBBLE:
        ax.dot(r, v, "muted", size=3.2)
    ax.seg(0, 0, 2.2, 500 * 2.2, "compare", 1.8, dash=True)
    ax.seg(0, 0, 2.2, 424 * 2.2, "path", 2.6)
    for r, v in ((0.22, 8), (0.78, 361), (1.66, 706)):
        ax.dot(r, v, "done", size=6.5)
    ax.label(0.22, 8, "near", "done", 12.5, anchor="start", dx=10, dy=18, bold=True)
    ax.label(0.78, 361, "middle", "done", 12.5, anchor="start", dx=10, dy=18, bold=True)
    ax.label(1.66, 706, "far", "done", 12.5, anchor="start", dx=10, dy=18, bold=True)
    ax.label(1.35, 500 * 1.35, "*K* = 500", "compare", 12.5, anchor="end", dx=-6, dy=-12)
    ax.label(1.95, 424 * 1.95, "*K* = 424", "path", 12.5, anchor="start", dx=4, dy=30)
    return f


@figure("lab-hubble-parabola")
def _():
    f = Fig(660, 300, "The sum of the squared misses for the three group points, plotted against the slope K from 200 to 650. The curve is a parabola that opens upwards. Its lowest point is at K about 426, at a height of about 8,000. At K equal to 300 it is at about 63,000 and at K equal to 600 at about 111,000.")
    ax = Axes(f, (86, 34, 500, 216), (200, 660), (0, 200000), grid=(50, 25000), ticks=(100, 50000), xname="", yname="", fmt=thousands)
    f.text(586, 290, "slope *K* tried", "ink", 12.5, "end")
    f.text(98, 20, "sum of the squared misses", "ink", 12.5, "start")
    ax.plot(lambda k: 3.4124 * k * k - 2910.6 * k + 628821, "path", 2.8, domain=(205, 648))
    ax.seg(426.5, 0, 426.5, 8173, "done", 1.6, dash=True)
    ax.dot(426.5, 8173, "done")
    ax.label(426.5, 8173, "lowest at *K* ≈ 426", "done", 12.5, anchor="middle", dx=0, dy=-14, bold=True)
    for k in (300, 500, 600):
        ax.dot(k, 3.4124 * k * k - 2910.6 * k + 628821, "path", hollow=True)
    return f
