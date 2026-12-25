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
