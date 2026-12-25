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
