"""Figures of Stage 8, Limits and continuity."""

from __future__ import annotations

import math

from . import Axes, Fig, figure

# -- 8.1 two questions algebra cannot answer ----------------------------------


def _braking(t):
    return 30 * t - 3 * t * t


@figure("two-brake")
def _():
    f = Fig(660, 330, "The position of a braking car against time. The curve starts at 0 metres, rises steeply at first and then more and more slowly, and is level at 75 metres after 5 seconds. A dot marks the sign at 2 seconds and 48 metres, a second dot marks 3 seconds and 63 metres. The straight line through the two dots is steeper than the end of the curve and flatter than its beginning.")
    ax = Axes(f, (78, 40, 520, 246), (0, 5.4), (0, 86), grid=(1, 15), ticks=(1, 15), xname="", yname="metres")
    ax.label(5.4, 0, "seconds", "ink", 13, "end", dy=33)
    ax.plot(_braking, "path", 3, domain=(0, 5))
    ax.seg(0.6, 27, 4.1, 79.5, "warn", 1.8)
    ax.dot(2, 48, "ink", "the sign: 2 s, 48 m", 12, 14)
    ax.dot(3, 63, "warn", "3 s, 63 m", 12, 15)
    ax.label(3.55, 80, "average: 15 m/s", "warn", 13, "end", bold=True)
    ax.dot(5, 75, "path", "stopped", 0, 18, "middle")
    return f


@figure("two-chords")
def _():
    f = Fig(660, 330, "The position curve of the braking car near the sign. From the point of the sign three chords run to points further along the curve, one after 2 seconds, one after 1 second and one after half a second. Each is steeper than the one before. A fourth line, drawn thick, only touches the curve at the sign and is the steepest of the four.")
    ax = Axes(f, (78, 40, 440, 250), (1.2, 4.4), (28, 82), grid=(0.5, 10), ticks=(0.5, 10), xname="", yname="metres")
    ax.label(4.4, 28, "seconds", "ink", 13, "end", dy=33)
    ax.plot(_braking, "path", 3)
    for h, colour in ((2, "muted"), (1, "muted"), (0.5, "muted")):
        m = (_braking(2 + h) - 48) / h
        ax.seg(2, 48, 4.4, 48 + 2.4 * m, colour, 1.6) if 48 + 2.4 * m < 82 else ax.seg(2, 48, 2 + 34 / m, 82, colour, 1.6)
        ax.dot(2 + h, _braking(2 + h), "ink")
    ax.seg(1.2, 48 - 0.8 * 18, 2 + 34 / 18, 82, "warn", 3)
    ax.dot(2, 48, "warn")
    f.text(534, 70, "touching line:", "warn", 13, "start", bold=True)
    f.text(534, 88, "18 m/s", "warn", 13, "start", bold=True)
    for i, (name, speed) in enumerate((("0.5 s", "16.5"), ("1 s", "15"), ("2 s", "12"))):
        f.text(534, 128 + 42 * i, f"chord over {name}:", "ink", 12.5, "start")
        f.text(534, 145 + 42 * i, f"{speed} m/s", "ink", 12.5, "start")
    return f


@figure("two-zoom")
def _():
    f = Fig(660, 262, "The same curve in three windows round the point of the sign. In the first window, 4 seconds wide, the curve is clearly bent. In the second, 1 second wide, it is bent a little. In the third, a tenth of a second wide, it cannot be told from a straight line.")
    for i, (half, name) in enumerate(((2, "4 seconds wide"), (0.5, "1 second wide"), (0.05, "0.1 seconds wide"))):
        x0, y0, side = 20 + i * 216, 24, 188
        f.rect(x0, y0, side, side, "muted", None, 1.2)
        high = 1.15 * half * 24
        pts = []
        for k in range(121):
            t = 2 - half + 2 * half * k / 120
            y = (_braking(t) - 48) / high
            if abs(y) <= 1:
                pts.append((x0 + side * k / 120, y0 + side / 2 - y * side / 2))
        f.poly(pts, "path", None, 3)
        f.dot(x0 + side / 2, y0 + side / 2, "warn", 5)
        f.text(x0 + side / 2, y0 + side + 20, name, "ink", 13)
        if i < 2:
            f.line(x0 + side + 5, y0 + side / 2, x0 + side + 24, y0 + side / 2, "muted", 1.5, arrow=True)
    return f


def _flow(t):
    return 3 * t * t


@figure("two-gate")
def _():
    f = Fig(660, 330, "The flow through a sluice gate against time. The curve starts at 0, rises slowly and then faster, and reaches 300 cubic metres per minute after 10 minutes. The region between the curve and the time axis is shaded.")
    ax = Axes(f, (92, 40, 480, 246), (0, 10.4), (0, 320), grid=(2, 50), ticks=(2, 50), xname="", yname="")
    f.text(92, 16, "cubic metres per minute", "ink", 13, "middle")
    ax.label(10.4, 0, "minutes", "ink", 13, "end", dy=33)
    ax.area([(t / 10, _flow(t / 10)) for t in range(101)] + [(10, 0)], "path")
    ax.plot(_flow, "path", 3, domain=(0, 10))
    ax.label(7.5, 62, "How much water?", "ink", 14, bold=True)
    ax.dot(10, 300, "path", "300", -12, -4, "end")
    return f


@figure("two-stairs")
def _():
    f = Fig(660, 318, "The flow curve twice, each time with ten columns one minute wide. On the left the columns stay below the curve and their tops touch it at their left corners. Together they hold 855 cubic metres. On the right the columns reach above the curve and touch it at their right corners. Together they hold 1155 cubic metres.")
    for i, (shift, colour, title) in enumerate(((0, "done", "too little: 855"), (1, "warn", "too much: 1155"))):
        ax = Axes(f, (44 + i * 326, 42, 262, 224), (0, 10.3), (0, 310), grid=(0, 100), ticks=(2, 100), xname="", yname="")
        for k in range(10):
            top = _flow(k + shift)
            if top:
                f.rect(ax.X(k), ax.Y(top), ax.X(k + 1) - ax.X(k), ax.Y(0) - ax.Y(top), colour, colour, 1)
        ax.plot(_flow, "path", 2.8, domain=(0, 10))
        ax.label(5, 310, title, colour, 14, bold=True, dy=-14)
        ax.label(10.3, 0, "minutes", "ink", 12.5, "end", dy=32)
    return f


@figure("two-undo")
def _():
    f = Fig(660, 322, "Two graphs side by side. The left one shows the volume T cubed, which reaches 125 after 5 minutes, with a line that touches the curve there and has the steepness 75. The right one shows the flow 3 t squared, which has the height 75 after 5 minutes, and the shaded region up to 5 minutes holds 125. An arrow from left to right is labelled rate, an arrow from right to left is labelled total.")
    a1 = Axes(f, (52, 42, 226, 210), (0, 7), (0, 260), grid=(0, 50), ticks=(1, 50), xname="", yname="")
    a1.plot(lambda t: t**3, "done", 3)
    a1.seg(3.34, 0.5, 6.8, 260, "warn", 2)
    a1.dot(5, 125, "ink", "125", -10, -8, "end")
    a1.label(6.95, 175, "75", "warn", 13, "end", bold=True)
    a1.label(3.5, 260, "volume, in cubic metres", "done", 13, bold=True, dy=-16)
    a2 = Axes(f, (412, 42, 226, 210), (0, 7), (0, 156), grid=(0, 25), ticks=(1, 25), xname="", yname="")
    a2.area([(t / 20, _flow(t / 20)) for t in range(101)] + [(5, 0)], "done")
    a2.plot(_flow, "path", 3)
    a2.dot(5, 75, "warn", "75", -10, -8, "end")
    a2.label(4, 14, "125", "done", 14, bold=True)
    a2.label(3.5, 156, "flow, per minute", "path", 13, bold=True, dy=-16)
    f.line(296, 120, 370, 120, "warn", 2, arrow=True)
    f.text(333, 104, "rate", "warn", 13, bold=True)
    f.line(370, 172, 296, 172, "done", 2, arrow=True)
    f.text(333, 190, "total", "done", 13, bold=True)
    f.text(165, 292, "minutes", "ink", 12.5)
    f.text(525, 292, "minutes", "ink", 12.5)
    return f


@figure("two-arch")
def _():
    f = Fig(660, 312, "An arch over a doorway, 4 metres wide at the ground and 3 metres high in the middle, drawn inside its box of 4 by 3 metres. Three columns half a metre wide stand under the arch on each side of the middle line. Each reaches the arch at its outer upper corner and stays below it.")
    ax = Axes(f, (120, 36, 420, 230), (-2.2, 2.2), (0, 3.3), grid=0, ticks=(1, 0), xname="x", yname="y")
    arch = lambda x: 3 - 0.75 * x * x
    for k in range(3):
        for left in (k * 0.5, -(k + 1) * 0.5):
            h = arch((k + 1) * 0.5)
            f.rect(ax.X(left), ax.Y(h), ax.X(0.5) - ax.X(0), ax.Y(0) - ax.Y(h), "done", "done", 1)
    ax.plot(arch, "path", 3, domain=(-2, 2))
    for x in (-2, 2):
        ax.seg(x, 0, x, 3, "muted", 1.3, dash=True)
    ax.seg(-2, 3, 2, 3, "muted", 1.3, dash=True)
    ax.label(2.06, 1.5, "3 m", "muted", 13, "start")
    ax.label(0, 0, "4 m", "muted", 13, dx=30, dy=30)
    ax.label(1.96, 2.74, "y = 3 − 0.75 x²", "path", 12.5, "end", bold=True)
    return f


@figure("two-sensor")
def _():
    f = Fig(660, 320, "The largest possible error of the speed against the length h of the time step. One line rises steadily with h: the error because the speed changes. One curve falls steeply as h grows: the error because the positions are rounded. Their sum is large for very short and for long steps and lowest near h = 0.016 seconds, where it is 0.126 metres per second.")
    ax = Axes(f, (72, 40, 500, 226), (0, 0.1), (0, 0.6), grid=(0.02, 0.1), ticks=(0.02, 0.1), xname="", yname="")
    f.text(72, 16, "error in m/s, at most", "ink", 13)
    ax.label(0.1, 0, "step h in seconds", "ink", 13, "end", dy=33)
    ax.plot(lambda h: 4 * h, "done", 2, dash=True)
    ax.plot(lambda h: 0.001 / h, "compare", 2, domain=(0.0015, 0.1), dash=True)
    ax.plot(lambda h: 4 * h + 0.001 / h, "path", 3, domain=(0.0015, 0.1))
    best = math.sqrt(0.00025)
    ax.dot(best, 4 * best + 0.001 / best, "warn", "best: 0.016 s", 0, -26)
    ax.label(0.099, 0.25, "changing speed", "done", 13, "end")
    ax.label(0.098, 0.045, "rounded positions", "compare", 13, "end")
    ax.label(0.072, 0.36, "both together", "path", 13, "end", bold=True)
    return f


@figure("two-polygons")
def _():
    f = Fig(660, 270, "Two circles. The first has a regular hexagon inside it and one outside it, with clear gaps between hexagons and circle. The second has polygons with 12 sides inside and outside, and the gaps are hardly visible.")
    for i, k in enumerate((6, 12)):
        cx, cy, r = 176 + i * 308, 122, 92
        ring = lambda size, turn=0.0: [(cx + size * math.cos(2 * math.pi * (j + turn) / k), cy - size * math.sin(2 * math.pi * (j + turn) / k)) for j in range(k)]
        f.poly(ring(r / math.cos(math.pi / k)), "warn", None, 2, closed=True)
        f.circle(cx, cy, r, "ink", None, 1.8)
        f.poly(ring(r), "done", "done", 2, closed=True)
        lo, hi = k / 2 * math.sin(2 * math.pi / k), k * math.tan(math.pi / k)
        f.text(cx, cy, f"inside {lo:.4f}", "done", 13, bold=True)
        f.text(cx, 252, f"{k} sides, outside {hi:.4f}", "warn", 13, bold=True)
    return f


@figure("two-bounce")
def _():
    f = Fig(660, 300, "The height of a ball against time. It falls along a curve, meets the floor at 0.6 seconds and rises again along another curve. At the floor the two curves form a sharp corner. A line that touches the falling curve there runs steeply down, and a line that touches the rising curve runs less steeply up.")
    ax = Axes(f, (72, 38, 500, 212), (0, 1.5), (0, 2), grid=(0.3, 0.5), ticks=(0.3, 0.5), xname="", yname="")
    f.text(72, 15, "height in metres", "ink", 13)
    ax.label(1.5, 0, "seconds", "ink", 13, "end", dy=33)
    ax.plot(lambda t: 1.764 - 4.9 * t * t, "path", 3, domain=(0, 0.6))
    ax.plot(lambda t: 4.41 * (t - 0.6) - 4.9 * (t - 0.6) ** 2, "path", 3, domain=(0.6, 1.5))
    ax.seg(0.6 - 0.32, 0.32 * 5.88, 0.6, 0, "warn", 1.8, dash=True)
    ax.seg(0.6, 0, 0.6 + 0.4, 0.4 * 4.41, "done", 1.8, dash=True)
    ax.dot(0.6, 0, "ink")
    ax.label(0.36, 1.66, "−5.88 m/s", "warn", 13, "start", bold=True)
    ax.label(1.02, 1.72, "+4.41 m/s", "done", 13, "start", bold=True)
    return f


@figure("two-corners")
def _():
    f = Fig(660, 262, "A square with its diagonal, three times. A staircase runs from the lower left corner to the upper right corner. In the first square it has 2 steps, in the second 6, in the third 24, and there it can hardly be told from the diagonal.")
    for i, k in enumerate((2, 6, 24)):
        x0, y0, side = 26 + i * 214, 24, 180
        f.rect(x0, y0, side, side, "muted", None, 1.2)
        f.line(x0, y0 + side, x0 + side, y0, "path", 2)
        pts, d = [(x0, y0 + side)], side / k
        for j in range(k):
            pts += [(x0 + (j + 1) * d, y0 + side - j * d), (x0 + (j + 1) * d, y0 + side - (j + 1) * d)]
        f.poly(pts, "warn", None, 2.2)
        f.text(x0 + side / 2, y0 + side + 20, f"{k} steps: length 2", "warn", 13, bold=True)
    return f


@figure("two-strip")
def _():
    f = Fig(660, 306, "A rising curve f with the region below it shaded up to T. A thin strip follows from T to T plus h. A low rectangle of the height f of T fits inside the strip, and a high rectangle of the height f of T plus h contains it.")
    ax = Axes(f, (72, 34, 500, 226), (0, 6), (0, 5), grid=0, ticks=0, xname="t", yname="")
    g = lambda t: 0.6 + 0.12 * t * t
    a, b = 3.6, 4.7
    ax.area([(a * k / 60, g(a * k / 60)) for k in range(61)] + [(a, 0), (0, 0)], "path")
    ax.area([(a, 0), (a, g(b)), (b, g(b)), (b, 0)], "warn")
    ax.area([(a, 0), (a, g(a)), (b, g(a)), (b, 0)], "done")
    ax.seg(a, g(a), b, g(a), "done", 2)
    ax.seg(a, g(b), b, g(b), "warn", 2)
    ax.seg(a, 0, a, g(b), "ink", 1.2)
    ax.seg(b, 0, b, g(b), "ink", 1.2)
    ax.plot(g, "path", 3)
    ax.label(2.1, 0.45, "volume so far, V(T)", "ink", 13, bold=True)
    ax.label(a, 0, "T", "ink", 14, dy=17)
    ax.label(b, 0, "T + h", "ink", 14, dy=17)
    ax.label(b + 0.1, g(a), "f(T)", "done", 13, "start", bold=True)
    ax.label(b + 0.1, g(b) - 0.1, "f(T + h)", "warn", 13, "start", bold=True, dy=8)
    return f


@figure("two-berkeley")
def _():
    f = Fig(660, 300, "Berkeley's figure redrawn. A line rises from the corner A. B lies on the base at the distance x from A, and D lies a little further at the distance o from B. The upright at B reaches the line at C and has the length y. The upright at D reaches the line at H. A level line from C meets the upright at D in F. Between C, F and H lies a small triangle.")
    ax0, base = 90, 262
    s = 0.62
    B, D = 340, 470
    top = lambda x: base - (x - ax0) * s
    f.poly([(ax0, base), (B, base), (B, top(B))], "path", "path", 0, closed=True)
    f.poly([(B, base), (D, base), (D, top(B)), (B, top(B))], "done", "done", 0, closed=True)
    f.poly([(B, top(B)), (D, top(B)), (D, top(D))], "warn", "warn", 0, closed=True)
    f.line(ax0 - 14, base, 560, base, "ink", 1.6)
    f.line(ax0, base, 492, top(492), "ink", 2.4)
    f.line(B, base, B, top(B), "ink", 1.8)
    f.line(D, base, D, top(D), "ink", 1.8)
    f.line(B, top(B), D, top(B), "ink", 1.2, dash=True)
    for x, y, s_ in ((ax0 - 10, base - 12, "A"), (B - 12, top(B) - 10, "C"), (D + 14, top(B) + 2, "F"), (D + 14, top(D) + 4, "H"), (B - 12, base - 12, "B"), (D + 14, base - 12, "D")):
        f.text(x, y, s_, "ink", 14, bold=True)
    f.text((ax0 + B) / 2, base + 18, "*x*", "ink", 14)
    f.text((B + D) / 2, base + 18, "*o*", "ink", 14)
    f.text(B + 14, (base + top(B)) / 2, "*y*", "ink", 14)
    f.text(262, base - 38, "area *x* · *x*", "path", 13, bold=True)
    f.text((B + D) / 2 + 8, base - 62, "*y* · *o*", "done", 14, bold=True)
    f.text(D - 30, top(B) - 16, "*q* · *o* · *o*", "warn", 13, bold=True)
    return f
