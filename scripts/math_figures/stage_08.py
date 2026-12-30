"""Figures of Stage 8, Limits and continuity."""

from __future__ import annotations

import math

from . import Axes, Fig, figure, show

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


# -- 8.2 limits from tables and graphs ------------------------------------------


def _payment(rate, loan=12000, months=48):
    """Monthly payment for a monthly rate given in per cent."""
    r = rate / 100
    return loan * r * (1 + r) ** months / ((1 + r) ** months - 1)


def _pitch(t, d):
    """What a microphone d metres beside the rail hears of a 700 Hz horn at 25 m/s."""
    s = 25 * t
    return 700 * 343 / (343 + 25 * s / math.hypot(d, s))


@figure("lim-loan")
def _():
    f = Fig(660, 330, "The monthly payment of a loan against the monthly interest rate, from minus 1 per cent to plus 1 per cent. The curve rises steadily from about 194 on the left to about 316 on the right. At a rate of 0 the curve has an open circle at the height 250: the formula has no value there, and the curve runs towards the circle from both sides.")
    ax = Axes(f, (78, 40, 520, 246), (-1, 1), (180, 335), grid=(0.25, 25), ticks=(0.25, 25), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (-1, -0.5, 0, 0.5, 1), range(200, 326, 25))
    f.text(78, 16, "payment a month", "ink", 13, "start")
    ax.label(1, 180, "interest rate a month, in per cent", "ink", 13, "end", dy=33)
    ax.plot(_payment, "path", 3, domain=(-1, -0.012))
    ax.plot(_payment, "path", 3, domain=(0.012, 1))
    ax.dot(0, 250, "warn", hollow=True)
    ax.label(0.04, 239, "no value at 0%", "warn", 13, "start", bold=True)
    ax.dot(0.5, _payment(0.5), "ink", "0.5%: 281.82", -8, -10, "end")
    return f


def _edge_labels(ax, xs, ys, fmt=show):
    """Tick labels along the lower and the left edge, for a box whose axes cross inside it."""
    for v in xs:
        ax.f.text(ax.X(v), ax.y + ax.h + 14, fmt(v), "muted", 11)
    for v in ys:
        ax.f.text(ax.x - 8, ax.Y(v), fmt(v), "muted", 11, "end")


def _panel(f, x0, y0, w, h, name, colour="ink"):
    f.rect(x0, y0, w, h, "muted", None, 1.2)
    f.text(x0 + w / 2, y0 + h + 20, name, colour, 12.5)


@figure("lim-three")
def _():
    f = Fig(660, 250, "Three small graphs of the same rising curve near a place a. In the first the curve has an open circle at a and nothing else. In the second it has the open circle and, well above it, a single filled dot. In the third the dot sits exactly in the circle. In all three the curve runs towards the same height L from both sides.")
    for i, name in enumerate(("no value at a", "another value at a", "the value is the limit")):
        x0, y0, w, h = 20 + i * 216, 24, 188, 170
        _panel(f, x0, y0, w, h, name)
        pts = [(x0 + 12 + k * (w - 24) / 60, y0 + h - 22 - (h - 60) * ((k / 60) ** 1.4)) for k in range(61)]
        f.poly(pts, "path", None, 3)
        cx, cy = pts[30]
        f.line(cx, y0 + h, cx, cy + 6, "muted", 1, dash=True)
        f.line(x0, cy, cx - 6, cy, "muted", 1, dash=True)
        f.text(cx, y0 + h - 8, "a", "ink", 13, bold=True)
        f.text(x0 + 10, cy - 8, "L", "ink", 13, bold=True)
        if i == 2:
            f.dot(cx, cy, "path")
        else:
            f.hollow(cx, cy, "path")
        if i == 1:
            f.dot(cx, cy - 58, "warn")
    return f


@figure("lim-four")
def _():
    f = Fig(660, 250, "Four small graphs of what a function can do near a place a. In the first the curve runs to one height from both sides. In the second it arrives at a low height from the left and at a high one from the right. In the third it shoots up without bound on both sides of a. In the fourth it swings up and down faster and faster the nearer it comes to a.")
    names = ("one number", "two numbers", "no bound", "no rest")
    for i, name in enumerate(names):
        x0, y0, w, h = 14 + i * 162, 24, 146, 170
        _panel(f, x0, y0, w, h, name, "done" if i == 0 else "warn")
        cx = x0 + w / 2
        f.line(cx, y0 + h, cx, y0, "muted", 1, dash=True)
        f.text(cx, y0 + h + 38, "limit" if i == 0 else "no limit", "done" if i == 0 else "warn", 12.5, bold=True)
        if i == 0:
            pts = [(x0 + 10 + k * (w - 20) / 60, y0 + 130 - 80 * math.sin(k / 60 * 1.5)) for k in range(61)]
            f.poly(pts, "path", None, 3)
            f.hollow(*pts[30], "path")
        elif i == 1:
            f.poly([(x0 + 10, y0 + 140), (cx, y0 + 112)], "path", None, 3)
            f.poly([(cx, y0 + 52), (x0 + w - 10, y0 + 30)], "path", None, 3)
            f.hollow(cx, y0 + 112, "path")
            f.hollow(cx, y0 + 52, "path")
        elif i == 2:
            for side in (-1, 1):
                pts = []
                for k in range(1, 61):
                    u = k / 60 * (w / 2 - 10)
                    y = y0 + 150 - 900 / (u + 6)
                    if y > y0 + 2:
                        pts.append((cx + side * u, y))
                f.poly(pts, "path", None, 3)
        else:
            for side in (-1, 1):
                pts = []
                for k in range(0, 601):
                    u = 3 + k / 600 * (w / 2 - 13)
                    pts.append((cx + side * u, y0 + 85 - 58 * math.sin(150 / u)))
                f.poly(pts, "path", None, 1.6)
    return f


@figure("lim-horn")
def _():
    f = Fig(660, 330, "The pitch that two microphones hear against time, from 1.5 seconds before the train passes to 1.5 seconds after. For the microphone between the rails the pitch is level at 755 hertz until the train arrives and level at 652 hertz from then on, with open circles at both ends of the gap. For the microphone 10 metres beside the track the pitch slides down along a smooth curve that passes 700 hertz at the moment of passing.")
    ax = Axes(f, (78, 40, 520, 246), (-1.5, 1.5), (640, 770), grid=(0.5, 20), ticks=(0.5, 20), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (-1.5, -1, -0.5, 0, 0.5, 1, 1.5), range(660, 761, 20))
    f.text(78, 16, "pitch in hertz", "ink", 13, "start")
    ax.label(1.5, 640, "seconds after the train passes", "ink", 13, "end", dy=33)
    ax.seg(-1.5, 700 * 343 / 318, 0, 700 * 343 / 318, "warn", 3)
    ax.seg(0, 700 * 343 / 368, 1.5, 700 * 343 / 368, "warn", 3)
    ax.plot(lambda t: _pitch(t, 10), "path", 3)
    ax.dot(0, 700 * 343 / 318, "warn", hollow=True)
    ax.dot(0, 700 * 343 / 368, "warn", hollow=True)
    ax.dot(0, 700, "path")
    ax.label(-1.42, 762, "between the rails: 755.0", "warn", 13, "start", bold=True)
    ax.label(1.42, 645.5, "652.4", "warn", 13, "end", bold=True)
    ax.label(0.42, 700, "10 m beside the track", "path", 13, "start", bold=True)
    return f


@figure("lim-exchanger")
def _():
    f = Fig(660, 300, "Two graphs of the temperatures of a hot and a cold stream along a heat exchanger. In the left graph the gap between the two curves is 30 degrees at one end and 20 at the other, and both curves are bent. In the right graph the gap is 30 degrees at both ends, the two lines are straight and parallel, and the gap is 30 degrees everywhere.")
    for i, (b, name) in enumerate(((20, "a = 30, b = 20"), (30, "a = 30, b = 30"))):
        ax = Axes(f, (58 + i * 330, 40, 240, 200), (0, 1), (10, 90), grid=(0, 20), ticks=(0, 20), xname="", yname="")
        q = b / 30
        if b == 20:
            hot = lambda s: 80 - 90 * (1 - q**s)  # noqa: E731
            cold = lambda s: 50 - 60 * (1 - q**s)  # noqa: E731
        else:
            hot = lambda s: 80 - 30 * s  # noqa: E731
            cold = lambda s: 50 - 30 * s  # noqa: E731
        ax.plot(hot, "warn", 3)
        ax.plot(cold, "path", 3)
        ax.seg(0.03, cold(0.03), 0.03, hot(0.03), "ink", 1.5, dash=True)
        ax.seg(0.97, cold(0.97), 0.97, hot(0.97), "ink", 1.5, dash=True)
        ax.label(0.07, 65, "a", "ink", 14, "start", bold=True)
        ax.label(0.93, cold(0.97) + (hot(0.97) - cold(0.97)) / 2, "b", "ink", 14, "end", bold=True)
        ax.label(0.5, 90, name, "ink", 13, bold=True, dy=-14)
        ax.label(0.5, hot(0.5) + 7, "hot stream", "warn", 12.5, "start")
        ax.label(0.5, cold(0.5) - 9, "cold stream", "path", 12.5, "end")
        ax.label(0.5, 10, "way through the exchanger", "ink", 12.5, dy=22)
    f.text(22, 26, "°C", "ink", 12.5, "start")
    return f


@figure("lim-cliff")
def _():
    f = Fig(660, 330, "The duty on a house against its price, both in thousands of pounds, for prices from 100 to 300. Under the old rule the duty is 0 up to a price of 125, where a filled dot sits on the axis. Just above 125 it starts in an open circle at 1.25 and rises along a line to a filled dot at 2.5 for a price of 250. Just above 250 it starts again in an open circle at 7.5 and rises to 9 for a price of 300. A dashed line shows the repaired rule: it leaves the axis at 125 without a jump, reaches 1.25 at 250, bends there and reaches 2.75 at 300.")
    ax = Axes(f, (78, 40, 520, 246), (100, 300), (0, 10), grid=(25, 1), ticks=(25, 1), xname="", yname="")
    f.text(78, 16, "duty, in thousands of pounds", "ink", 13, "start")
    ax.label(300, 0, "price, in thousands of pounds", "ink", 13, "end", dy=33)
    ax.seg(100, 0, 125, 0, "path", 3)
    ax.seg(125, 1.25, 250, 2.5, "path", 3)
    ax.seg(250, 7.5, 300, 9, "path", 3)
    ax.seg(125, 0, 250, 1.25, "done", 2.5, dash=True)
    ax.seg(250, 1.25, 300, 2.75, "done", 2.5, dash=True)
    ax.seg(250, 2.5, 250, 7.5, "warn", 1.2, dash=True)
    ax.dot(125, 0, "path")
    ax.dot(125, 1.25, "path", hollow=True)
    ax.dot(250, 2.5, "path")
    ax.dot(250, 7.5, "path", hollow=True)
    ax.label(190, 2.75, "1% of the whole price", "path", 13, "end", bold=True)
    ax.label(244, 8.3, "3% of the whole price", "path", 13, "end", bold=True)
    ax.label(245, 5.0, "one pound more: 5,000 more duty", "warn", 12.5, "end")
    ax.label(299, 0.85, "band by band", "done", 13, "end", bold=True)
    return f


@figure("lim-horn-near")
def _():
    f = Fig(660, 318, "Two graphs for the microphone one metre beside the track. The left graph shows six readings, a tenth of a second apart: three near 754 hertz, falling a little, then three near 654 hertz. Between the third and the fourth there is a gap of 80 hertz. The right graph shows the pitch every hundredth of a second in that gap: the dots lie on a smooth falling curve that passes 700 hertz at the moment of passing.")
    a1 = Axes(f, (64, 44, 236, 214), (-0.3, 0.3), (640, 770), grid=(0.1, 20), ticks=(0.1, 20), xname="", yname="", tick_labels=False)
    _edge_labels(a1, (-0.2, -0.1, 0, 0.1, 0.2), range(660, 761, 20))
    for t in (-0.25, -0.15, -0.05, 0.05, 0.15, 0.25):
        a1.dot(t, _pitch(t, 1), "path")
    a1.label(-0.05, _pitch(-0.05, 1), "742.2", "path", 12.5, "end", dx=-9, dy=16)
    a1.label(0.05, _pitch(0.05, 1), "662.3", "path", 12.5, "start", dx=9, dy=-8)
    a1.label(0, 770, "every 0.1 s", "ink", 13, bold=True, dy=-14)
    a2 = Axes(f, (398, 44, 236, 214), (-0.06, 0.06), (640, 770), grid=(0.02, 20), ticks=(0.02, 20), xname="", yname="", tick_labels=False)
    _edge_labels(a2, (-0.04, -0.02, 0, 0.02, 0.04), range(660, 761, 20))
    a2.plot(lambda t: _pitch(t, 1), "muted", 1.5)
    for k in range(-5, 6):
        a2.dot(k / 100, _pitch(k / 100, 1), "warn" if k == 0 else "path")
    a2.label(0, 700, "700", "warn", 12.5, "start", dx=10, dy=-4, bold=True)
    a2.label(0, 770, "every 0.01 s", "ink", 13, bold=True, dy=-14)
    f.text(182, 300, "seconds", "ink", 12.5)
    f.text(516, 300, "seconds", "ink", 12.5)
    f.text(30, 30, "Hz", "ink", 12.5, "start")
    return f


def _read(x):
    """The function of problem 1 of lesson 8.2, without its single dots."""
    if 0 <= x < 5:
        return 0.5 + x / 2
    if 5 <= x < 7:
        return 0.5 + 1 / (7 - x)
    if 7 < x <= 8:
        return x - 5
    raise ValueError


@figure("lim-read")
def _():
    f = Fig(660, 330, "The graph of a function from 0 to 8. It rises along a straight line from the height 0.5 to the height 3 at x = 5, with an open circle at x = 1 and height 1, and an open circle at x = 3 and height 2. A single filled dot lies at x = 3 and height 3.5. At x = 5 the line ends in an open circle at height 3, and a new piece starts in a filled dot at height 1. This piece rises faster and faster and leaves the picture at the top as x comes near 7, where a dashed vertical line stands. To the right of 7 a straight piece starts in an open circle at height 2 and ends in a filled dot at x = 8 and height 3.")
    ax = Axes(f, (78, 30, 520, 256), (0, 8.4), (0, 5), grid=(1, 1), ticks=(1, 1), xname="x", yname="")
    ax.seg(7, 0, 7, 5, "muted", 1.3, dash=True)
    ax.plot(_read, "path", 3, domain=(0, 4.999))
    ax.plot(_read, "path", 3, domain=(5, 6.999), samples=800)
    ax.plot(_read, "path", 3, domain=(7.001, 8))
    for x, y in ((1, 1), (3, 2), (5, 3), (7, 2)):
        ax.dot(x, y, "path", hollow=True)
    for x, y in ((3, 3.5), (5, 1), (8, 3)):
        ax.dot(x, y, "path")
    return f


@figure("lim-sketch")
def _():
    f = Fig(660, 330, "One graph with the five wanted properties. A level line at the height 2 ends in a filled dot at x = 1. From an open circle at x = 1 and height minus 1 a straight line rises to an open circle at x = 4 and height 0. A single filled dot lies at x = 4 and height 3. From the open circle a curve goes on, rises ever faster and leaves the picture at the top near x = 6. To the right of a dashed vertical line at 6 a mirror image of that curve comes down again.")
    ax = Axes(f, (78, 30, 520, 256), (0, 8.4), (-2, 5), grid=(1, 1), ticks=(1, 1), xname="x", yname="")
    ax.seg(6, -2, 6, 5, "muted", 1.3, dash=True)
    ax.seg(0, 2, 1, 2, "path", 3)
    ax.seg(1, -1, 4, 0, "path", 3)
    pole = lambda x: 1 / (x - 6) ** 2 - 0.25  # noqa: E731
    ax.plot(pole, "path", 3, domain=(4, 5.999), samples=800)
    ax.plot(pole, "path", 3, domain=(6.001, 8.4), samples=800)
    for x, y in ((1, -1), (4, 0)):
        ax.dot(x, y, "path", hollow=True)
    for x, y in ((1, 2), (4, 3)):
        ax.dot(x, y, "path")
    return f


@figure("lim-lens")
def _():
    f = Fig(660, 330, "The distance of the picture from a lens against the distance of the object, from 30 to 70 millimetres. A dashed vertical line stands at 50 millimetres. To its right the curve comes down from the top of the graph and flattens out, at 300 millimetres for an object at 60. To its left the curve lies below zero and plunges out of the bottom of the graph as the object comes near 50.")
    ax = Axes(f, (86, 40, 510, 246), (30, 70), (-1000, 1000), grid=(5, 250), ticks=(5, 250), xname="", yname="", tick_labels=False)
    _edge_labels(ax, range(30, 71, 5), range(-1000, 1001, 250))
    f.text(86, 16, "picture, mm behind the lens", "ink", 13, "start")
    ax.label(70, -1000, "object, mm in front of the lens", "ink", 13, "end", dy=33)
    ax.seg(50, -1000, 50, 1000, "muted", 1.3, dash=True)
    image = lambda g: 50 * g / (g - 50)  # noqa: E731
    ax.plot(image, "path", 3, domain=(30, 49.999), samples=900)
    ax.plot(image, "path", 3, domain=(50.001, 70), samples=900)
    ax.dot(60, 300, "ink", "60 mm: 300 mm", 8, -12)
    ax.dot(40, -200, "ink", "40 mm: −200 mm", -8, 20, "end")
    ax.label(57, 800, "on a screen", "path", 13, "start", bold=True)
    ax.label(46, -700, "seen through the lens", "path", 13, "end", bold=True)
    return f


@figure("lim-switch")
def _():
    f = Fig(660, 300, "The same function in two windows. In the left window, which reaches from minus 0.1 to 0.1, the graph is a level line at the height 1 with a hair-thin spike down to 0 in the middle. In the right window, which reaches from minus 0.0005 to 0.0005, the graph is a smooth valley whose lowest point lies at 0 and height 0. The valley has reached half height at 0.0001.")
    switch = lambda x: x * x / (x * x + 1e-8)  # noqa: E731
    a1 = Axes(f, (58, 44, 240, 200), (-0.1, 0.1), (0, 1.15), grid=(0.05, 0.25), ticks=(0.05, 0.25), xname="", yname="", tick_labels=False)
    _edge_labels(a1, (-0.1, -0.05, 0, 0.05, 0.1), (0, 0.25, 0.5, 0.75, 1))
    a1.plot(switch, "path", 2.5, samples=2000)
    a1.label(0, 1.15, "from −0.1 to 0.1", "ink", 13, bold=True, dy=-14)
    a2 = Axes(f, (390, 44, 240, 200), (-0.0005, 0.0005), (0, 1.15), grid=(0.00025, 0.25), ticks=(0.00025, 0.25), xname="", yname="", tick_labels=False)
    _edge_labels(a2, (-0.0005, 0, 0.0005), (0, 0.25, 0.5, 0.75, 1), fmt=lambda v: "0" if abs(v) < 1e-12 else (f"{v:.4f}".rstrip("0") if abs(v) < 0.01 else show(v)).replace("-", "−"))
    a2.plot(switch, "path", 3)
    a2.dot(0, 0, "warn")
    a2.dot(0.0001, 0.5, "ink", "0.0001: 0.5", 8, 4)
    a2.label(0, 1.15, "from −0.0005 to 0.0005", "ink", 13, bold=True, dy=-14)
    return f


@figure("lim-wiggle")
def _():
    f = Fig(660, 300, "The graph of the sine of pi over x between 0 and 1. Coming from the right the curve makes one slow swing, then faster and faster swings between minus 1 and 1. Dots of one kind mark the places one half, one third, one quarter and so on, where the height is 0. Dots of another kind mark the places two fifths, two ninths, two thirteenths and so on, where the height is 1. Close to 0 the swings are too tight to draw, and a band covers them.")
    ax = Axes(f, (64, 30, 540, 226), (0, 1.02), (-1.25, 1.25), grid=(0.1, 0.5), ticks=(0.1, 0.5), xname="x", yname="", tick_labels=False)
    _edge_labels(ax, (0, 0.2, 0.4, 0.6, 0.8, 1), (-1, 0, 1))
    f.rect(ax.X(0), ax.Y(1), ax.X(0.04) - ax.X(0), ax.Y(-1) - ax.Y(1), "muted", "muted", 0)
    ax.plot(lambda x: math.sin(math.pi / x), "path", 1.8, domain=(0.04, 1.02), samples=6000)
    for k in range(1, 21):
        ax.dot(1 / k, 0, "ink")
    for k in range(0, 6):
        ax.dot(2 / (4 * k + 1), 1, "warn") if 2 / (4 * k + 1) <= 1.02 else None
    ax.label(1.0, -1.14, "height 0 at 1, 1/2, 1/3, …", "ink", 13, "end", bold=True)
    ax.label(0.46, 1.13, "height 1 at 2/5, 2/9, 2/13, …", "warn", 13, "start", bold=True)
    return f


def _loss(alpha, z=4):
    return abs(alpha - 2) / alpha * ((z / abs(alpha - 2) + 1) ** (alpha / 2) - 1)


@figure("lim-loss")
def _():
    f = Fig(660, 330, "The loss for an error twice as large as the scale, against the dial alpha from minus 4 to 4. The curve rises slowly from about 0.96 on the left, passes an open circle at alpha = 0 and height 1.10, passes a second open circle at alpha = 2 and height 2, and reaches 4 at alpha = 4.")
    ax = Axes(f, (78, 40, 520, 246), (-4, 4), (0, 4.3), grid=(1, 1), ticks=(1, 1), xname="", yname="")
    f.text(338, 16, "loss at x = 2c", "ink", 13)
    ax.label(4, 0, "the dial α", "ink", 13, "end", dy=33)
    for lo, hi in ((-4, -0.01), (0.01, 1.99), (2.01, 4)):
        ax.plot(_loss, "path", 3, domain=(lo, hi))
    ax.dot(0, math.log(3), "warn", hollow=True)
    ax.dot(2, 2, "warn", hollow=True)
    ax.label(0.12, 0.72, "α = 0: no value", "warn", 13, "start", bold=True)
    ax.label(1.9, 2.3, "α = 2: no value", "warn", 13, "end", bold=True)
    return f


# -- 8.3 computing limits ------------------------------------------------------------


def _naive_ratio(v):
    """Einstein's energy of motion divided by Newton's, as 16-digit arithmetic gives it."""
    c = 299792458.0
    u = v * v / (c * c)
    return 2 * (1 / math.sqrt(1 - u) - 1) / u


@figure("cmp-energy")
def _():
    f = Fig(660, 330, "Einstein's energy of motion divided by Newton's, as a computer works it out, against the speed from 3 metres per second to 30,000 kilometres per second on a scale of powers of ten. From the right the dots come down to the height 1 and lie on it from about 3,000 kilometres per second down to a few hundred metres per second. Further to the left they scatter around 1, more and more widely. One dot is marked: for a car at 30 metres per second the computed energy is 2 per cent too large.")
    ax = Axes(f, (78, 40, 540, 240), (0.4, 7.6), (0.97, 1.03), grid=(1, 0.01), ticks=(1, 0.01), xname="", yname="", tick_labels=False)
    names = {1: "10 m/s", 2: "100 m/s", 3: "1 km/s", 4: "10 km/s", 5: "100 km/s", 6: "1,000 km/s", 7: "10,000 km/s"}
    for k, name in names.items():
        f.text(ax.X(k), ax.y + ax.h + 14, name, "muted", 11)
    for v in (0.97, 0.98, 0.99, 1, 1.01, 1.02, 1.03):
        f.text(ax.x - 8, ax.Y(v), show(v), "muted", 11, "end")
    f.text(78, 16, "computed energy divided by ½mv²", "ink", 13, "start")
    ax.label(7.6, 0.97, "speed", "ink", 13, "end", dy=33)
    ax.seg(0.4, 1, 7.6, 1, "done", 1.5, dash=True)
    for i in range(0, 143):
        k = 0.45 + i * 0.05
        r = _naive_ratio(10**k)
        if 0.97 <= r <= 1.03:
            f.dot(ax.X(k), ax.Y(r), "path", 2.6)
    f.dot(ax.X(math.log10(30)), ax.Y(_naive_ratio(30.0)), "warn", 5)
    ax.label(math.log10(30) + 0.12, _naive_ratio(30.0) + 0.0035, "a car at 30 m/s: 2% too much", "warn", 13, "start", bold=True)
    ax.label(7.5, 1.016, "Einstein's small extra shows", "path", 12.5, "end")
    ax.label(4.6, 0.994, "here the two agree", "done", 12.5)
    return f


@figure("cmp-hole")
def _():
    f = Fig(660, 330, "The graph of x squared minus x minus 6, divided by x squared minus 9, for x from minus 8 to 7. It has two branches on the two sides of a dashed vertical line at x = minus 3, where the values leave the picture upwards on the left and downwards on the right. The right branch rises through an open circle at x = 3 and the height five sixths, and both branches flatten out towards the height 1.")
    ax = Axes(f, (60, 30, 540, 262), (-8, 7), (-4, 6), grid=(1, 1), ticks=(1, 1), xname="x", yname="", tick_labels=False)
    _edge_labels(ax, range(-8, 8, 2), range(-4, 7, 2))
    g = lambda x: (x + 2) / (x + 3)  # noqa: E731
    ax.seg(-3, -4, -3, 6, "muted", 1.2, dash=True)
    ax.plot(g, "path", 2.5, domain=(-8, -3.34))
    ax.plot(g, "path", 2.5, domain=(-2.8, 7))
    ax.dot(3, 5 / 6, "warn", hollow=True)
    ax.label(3, 5 / 6, "a factor cancels: a hole at 5/6", "warn", 13, "middle", dy=-22, bold=True)
    ax.label(-3.2, 4.6, "nothing cancels: no limit", "ink", 13, "end", bold=True)
    return f


@figure("cmp-squeeze")
def _():
    f = Fig(660, 310, "The graph of x times the sine of pi over x, between minus 1 and 1. It swings faster and faster towards 0, and its swings touch two straight walls, the lines y = x and y = minus x together with their mirror images, which form an X through the origin. Between the walls the swings are pressed to the height 0 at x = 0.")
    ax = Axes(f, (60, 26, 540, 250), (-1, 1), (-1.05, 1.05), grid=(0.25, 0.25), ticks=(0.25, 0.25), xname="x", yname="", tick_labels=False)
    _edge_labels(ax, (-1, -0.5, 0, 0.5, 1), (-1, -0.5, 0, 0.5, 1))
    ax.area([(0, 0), (1, 1), (1, -1)], "done")
    ax.area([(0, 0), (-1, 1), (-1, -1)], "done")
    ax.seg(-1, 1, 1, -1, "done", 1.8)
    ax.seg(-1, -1, 1, 1, "done", 1.8)
    g = lambda x: x * math.sin(math.pi / x)  # noqa: E731
    ax.plot(g, "path", 1.8, domain=(0.012, 1), samples=6000)
    ax.plot(g, "path", 1.8, domain=(-1, -0.012), samples=6000)
    ax.dot(0, 0, "warn", hollow=True)
    ax.label(0.62, 0.86, "upper wall", "done", 13, "end", bold=True)
    ax.label(0.62, -0.9, "lower wall", "done", 13, "end", bold=True)
    return f


@figure("cmp-cage")
def _():
    f = Fig(660, 310, "Three graphs for x between minus 1.5 and 1.5. The top one is the level line at the height 1. The lowest one is the cosine, an arch that touches the height 1 at x = 0 and falls to about 0.07 at both ends. The quotient of sine x and x runs between the two. It has an open circle at x = 0 and the height 1, where all three meet, and falls to about 0.66 at both ends.")
    ax = Axes(f, (60, 26, 540, 250), (-1.5, 1.5), (0, 1.15), grid=(0.5, 0.25), ticks=(0.5, 0.25), xname="x", yname="", tick_labels=False)
    _edge_labels(ax, (-1.5, -1, -0.5, 0, 0.5, 1, 1.5), (0, 0.25, 0.5, 0.75, 1))
    ax.seg(-1.5, 1, 1.5, 1, "done", 2)
    ax.plot(math.cos, "done", 2)
    q = lambda x: math.sin(x) / x  # noqa: E731
    ax.plot(q, "path", 3, domain=(-1.5, -0.03))
    ax.plot(q, "path", 3, domain=(0.03, 1.5))
    ax.dot(0, 1, "warn", hollow=True)
    ax.label(1.45, 1.06, "1", "done", 13, "end", bold=True)
    ax.label(1.22, 0.22, "cos x", "done", 13, "end", bold=True)
    ax.label(1.47, 0.87, "sin x / x", "path", 13, "end", bold=True)
    return f


@figure("cmp-strips")
def _():
    f = Fig(660, 280, "A rectangle with the sides L and M, drawn inside a slightly larger rectangle with the sides f and g. The part of the large rectangle outside the small one is cut into two thin strips: one along the right side, with the width f minus L and the full height g, and one along the top, with the width L and the height g minus M.")
    x0, y0 = 150, 232
    L, M, df, dg = 280, 150, 46, 34
    f.rect(x0, y0 - M, L, M, "path", "path", 2)
    f.rect(x0 + L, y0 - M - dg, df, M + dg, "warn", "warn", 2)
    f.rect(x0, y0 - M - dg, L, dg, "done", "done", 2)
    f.text(x0 + L / 2, y0 - M / 2, "L · M", "ink", 16, bold=True)
    f.text(x0 + L / 2, y0 + 20, "L", "ink", 14, bold=True)
    f.text(x0 - 16, y0 - M / 2, "M", "ink", 14, bold=True)
    f.text(x0 + L / 2, y0 - M - dg / 2, "L · (g − M)", "ink", 13)
    f.line(x0 + L + df / 2, y0 - M / 2, x0 + L + df + 40, y0 - M / 2, "warn", 1.2)
    f.text(x0 + L + df + 46, y0 - M / 2, "(f − L) · g", "ink", 13, "start")
    f.text(x0 + L + df / 2, y0 + 20, "f − L", "warn", 13)
    f.text(x0 - 12, y0 - M - dg / 2, "g − M", "done", 13, "end")
    f.line(x0 - 74, y0, x0 - 74, y0 - M - dg, "muted", 1.2)
    f.text(x0 - 88, y0 - (M + dg) / 2, "g", "ink", 14, bold=True)
    f.line(x0, y0 - M - dg - 16, x0 + L + df, y0 - M - dg - 16, "muted", 1.2)
    f.text(x0 + (L + df) / 2, y0 - M - dg - 28, "f", "ink", 14, bold=True)
    return f


@figure("cmp-tank")
def _():
    f = Fig(660, 290, "A steel ball in cross-section: a filled disc with the radius 3 centimetres, and round it a thin ring, the layer of zinc, drawn much thicker than it is. To the right, the ring is shown again unrolled into a flat sheet, as large as the surface of the ball and as thick as the layer.")
    cx, cy, r, t = 190, 146, 100, 14
    f.circle(cx, cy, r + t, "warn", "warn", 2)
    f.circle(cx, cy, r, "path", "path", 2)
    f.line(cx, cy, cx + r * math.cos(0.5), cy - r * math.sin(0.5), "ink", 1.5)
    f.text(cx + 40, cy - 34, "r = 3 cm", "ink", 13, bold=True)
    f.dot(cx, cy, "ink", 3)
    f.text(cx, cy + r + t + 24, "the layer, drawn too thick", "warn", 13)
    f.rect(400, 106, 210, 14, "warn", "warn", 2)
    f.text(505, 92, "area of the ball's surface", "ink", 13)
    f.text(618, 118, "thin", "ink", 13, "start")
    f.text(505, 150, "volume of the layer", "ink", 13)
    f.text(505, 170, "≈ surface × thickness", "ink", 13, bold=True)
    return f


@figure("cmp-tape")
def _():
    f = Fig(660, 250, "A right triangle on sloping ground. The long sloping side is the tape, 30 metres. The short upright side is the rise h. The level side at the bottom is the distance on the map. The tape is also swung down onto the level line, where it reaches a little beyond the triangle's corner, and that small overshoot is marked as the correction c.")
    x0, y0, s, h = 80, 212, 470, 160
    d = math.sqrt(s * s - h * h)
    f.poly([(x0, y0), (x0 + d, y0), (x0 + d, y0 - h)], "ink", None, 1.5, closed=True)
    f.line(x0, y0, x0 + d, y0 - h, "path", 3)
    f.line(x0, y0 + 0.0, x0 + s, y0, "muted", 1.2, dash=True)
    f.line(x0 + d, y0 + 10, x0 + s, y0 + 10, "warn", 3)
    f.text(x0 + d / 2 - 70, y0 - h / 2 - 42, "tape along the slope: s = 30 m", "path", 13, bold=True)
    f.text(x0 + d + 12, y0 - h / 2, "rise h", "ink", 13, "start", bold=True)
    f.text(x0 + d / 2, y0 + 22, "distance on the map", "ink", 13)
    f.text(x0 + d + (s - d) / 2, y0 + 28, "c", "warn", 14, bold=True)
    f.arc(x0, y0, s, 0, math.degrees(math.asin(h / s)), "muted", 1.2)
    return f


@figure("cmp-hammer")
def _():
    f = Fig(660, 290, "Force against time for three blows of a hammer, in three small graphs with the same scales. In the first the force is 20 newtons for 0.1 seconds, in the second 40 newtons for 0.05 seconds, in the third 80 newtons for 0.025 seconds. The three rectangles under the force have the same area, 2 newton seconds.")
    for i, (tau, colour) in enumerate(((0.1, "path"), (0.05, "done"), (0.025, "warn"))):
        ax = Axes(f, (62 + i * 200, 40, 160, 200), (0, 0.12), (0, 90), grid=(0.04, 20), ticks=(0.04, 20), xname="", yname="", tick_labels=False)
        _edge_labels(ax, (0, 0.04, 0.08, 0.12), (0, 20, 40, 60, 80) if i == 0 else ())
        ax.area([(0, 0), (tau, 0), (tau, 2 / tau), (0, 2 / tau)], colour)
        ax.seg(0, 2 / tau, tau, 2 / tau, colour, 2.5)
        ax.seg(tau, 0, tau, 2 / tau, colour, 2.5)
        ax.label(0.06, 0, f"{show(2 / tau)} N for {show(tau, 3)} s", colour, 13, dy=34, bold=True)
    f.text(62, 16, "force in newtons, against the time in seconds", "ink", 13, "start")
    return f


@figure("cmp-arc")
def _():
    f = Fig(660, 330, "A quarter of the unit circle with its centre O at the lower left. A is the point of the circle on the level line through O. P is a point of the circle higher up, and the arc from A to P is drawn heavily and marked x. From P a dashed line drops straight down to the level line and is marked sin x. The upright touching line at A runs up to the point T, where the ray from O through P meets it, and its length is marked tan x. The touching line at P meets the upright line at the point S, between A and T, and the triangle S P T has a small square for a right angle at P.")
    ox, oy, r, x = 200, 292, 230, 0.8
    px, py = ox + r * math.cos(x), oy - r * math.sin(x)
    tx, ty = ox + r, oy - r * math.tan(x)
    sx, sy = ox + r, oy - r * math.tan(x / 2)
    f.arc(ox, oy, r, 0, 90, "muted", 1.2)
    f.line(ox, oy, ox + r + 40, oy, "ink", 1.2)
    f.line(ox, oy, tx, ty, "ink", 1.2)
    f.line(tx, oy, tx, ty, "done", 2.5)
    f.line(px, py, sx, sy, "done", 2.5)
    f.line(px, py, px, oy, "warn", 2, dash=True)
    f.arc(ox, oy, r, 0, math.degrees(x), "path", 3.5)
    ux, uy = math.cos(x), -math.sin(x)
    vx, vy = math.sin(x), math.cos(x)
    q = 11
    f.poly([(px + q * ux, py + q * uy), (px + q * ux + q * vx, py + q * uy + q * vy), (px + q * vx, py + q * vy)], "ink", None, 1.1)
    for (a_, b_, name, dx, dy) in ((ox, oy, "O", -14, 6), (ox + r, oy, "A", 10, 18), (px, py, "P", -12, -10), (tx, ty, "T", 14, 0), (sx, sy, "S", 14, 5)):
        f.dot(a_, b_, "ink", 3.5)
        f.text(a_ + dx, b_ + dy, name, "ink", 14, bold=True)
    f.text(ox + r * math.cos(0.42) - 26, oy - r * math.sin(0.42) - 4, "arc x", "path", 14, bold=True)
    f.text(px - 10, (py + oy) / 2 + 10, "sin x", "warn", 13, "end", bold=True)
    f.text(tx + 16, (oy + ty) / 2 - 40, "A to T: tan x", "done", 13, "start", bold=True)
    f.text(ox + 44, oy - 12, "x", "ink", 13)
    f.arc(ox, oy, 32, 0, math.degrees(x), "ink", 1.1)
    f.text(ox + r / 2, oy + 20, "1", "ink", 13)
    return f


@figure("cmp-array")
def _():
    f = Fig(660, 320, "The loudness factor of a row of 8 loudspeakers against the angle phi from minus pi to pi. The curve has a tall main peak in the middle, with an open circle at phi = 0 and the height 8. On both sides it falls to 0 at phi = pi over 4 and comes back in much lower humps, with zeros at every further multiple of pi over 4.")
    ax = Axes(f, (60, 36, 540, 240), (-math.pi, math.pi), (0, 9), grid=(math.pi / 4, 1), ticks=(math.pi / 4, 1), xname="", yname="", tick_labels=False)
    for k, name in ((-4, "−π"), (-2, "−π/2"), (-1, "−π/4"), (0, "0"), (1, "π/4"), (2, "π/2"), (4, "π")):
        f.text(ax.X(k * math.pi / 4), ax.y + ax.h + 14, name, "muted", 11)
    for v in (0, 2, 4, 6, 8):
        f.text(ax.x - 8, ax.Y(v), show(v), "muted", 11, "end")
    g = lambda p: abs(math.sin(4 * p) / math.sin(p / 2))  # noqa: E731
    ax.plot(g, "path", 2.5, domain=(-math.pi, -0.012), samples=1200)
    ax.plot(g, "path", 2.5, domain=(0.012, math.pi), samples=1200)
    ax.dot(0, 8, "warn", hollow=True)
    ax.label(0.12, 8.2, "straight ahead: the formula reads 0/0", "warn", 13, "start", bold=True)
    ax.label(math.pi, 0, "angle φ", "ink", 13, "end", dy=33)
    f.text(60, 16, "loudness factor", "ink", 13, "start")
    return f


# -- 8.4 limits at infinity and infinite limits -------------------------------

_GR = 9.81 * 6371 / 1000  # megajoules that lift one kilogram out of the Earth's pull


def _lift(h):
    """Megajoules that lift one kilogram from the ground to the height h, in kilometres."""
    return _GR * h / (6371 + h)


def _thousands(v):
    return f"{v:,.0f}"


@figure("inf-work")
def _():
    f = Fig(660, 330, "The energy that lifts one kilogram from the ground, against the height, from 0 to 400,000 kilometres. The curve rises steeply at first, bends over and then runs almost level just below a dashed line at 62.5 megajoules. Two dots mark the height of television satellites, 35,786 kilometres with 53.1 megajoules, and the distance of the Moon, 384,400 kilometres with 61.5 megajoules. A straight line for the rule of 9.81 megajoules for every 1,000 kilometres leaves the picture almost at once, next to the left edge.")
    ax = Axes(f, (70, 40, 530, 240), (0, 400000), (0, 70), grid=(100000, 10), ticks=(100000, 10), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (0, 100000, 200000, 300000, 400000), range(0, 71, 10), fmt=_thousands)
    ax.seg(0, _GR, 400000, _GR, "done", 1.5, dash=True)
    ax.seg(0, 0, 70 / 9.81 * 1000, 70, "warn", 1.8)
    ax.plot(_lift, "path", 3, samples=2400)
    ax.dot(35786, _lift(35786), "path", "television satellites: 53.1", 12, 16)
    ax.dot(384400, _lift(384400), "path", "the Moon's distance: 61.5", -8, 20, "end")
    ax.label(200000, _GR, "the level 62.5", "done", 13, dy=-10, bold=True)
    ax.label(16000, 24, "9.81 for every 1,000 km", "warn", 13, "start", bold=True)
    f.text(70, 18, "megajoules to lift 1 kg", "ink", 13, "start")
    ax.label(400000, 0, "height in km", "ink", 13, "end", dy=33)
    return f


@figure("inf-height")
def _():
    f = Fig(660, 330, "The greatest height that a body reaches, against the speed with which it leaves the ground, from 0 to 12 kilometres per second. The curve stays near the bottom up to about 8 kilometres per second, then bends upwards more and more sharply and leaves the picture at the top just left of a dashed vertical line at 11.18 kilometres per second. Dots mark 10 kilometres per second with 25,500 kilometres and 11 kilometres per second with 193,000 kilometres. To the right of the dashed line there is no curve.")
    ax = Axes(f, (86, 40, 514, 240), (0, 12), (0, 400000), grid=(1, 100000), ticks=(1, 100000), xname="", yname="", tick_labels=False)
    _edge_labels(ax, range(0, 13, 2), (0, 100000, 200000, 300000, 400000), fmt=_thousands)
    c2 = 2 * 9.81 * 6.371
    vesc = math.sqrt(c2)
    ax.seg(vesc, 0, vesc, 400000, "warn", 1.5, dash=True)
    top = lambda v: 6371 * v * v / (c2 - v * v)  # noqa: E731
    ax.plot(top, "path", 3, domain=(0, vesc - 0.002), samples=4000)
    ax.dot(10, top(10), "path", "10 km/s: 25,500 km", -10, -12, "end")
    ax.dot(11, top(11), "path", "11 km/s: 193,000 km", -12, -6, "end")
    ax.label(vesc, 330000, "11.18", "warn", 13, "start", dx=8, bold=True)
    ax.label(vesc, 300000, "no top", "warn", 13, "start", dx=8)
    f.text(86, 18, "greatest height in km", "ink", 13, "start")
    ax.label(12, 0, "speed at the start in km/s", "ink", 13, "end", dy=33)
    return f


@figure("inf-blocks")
def _():
    f = Fig(660, 330, "Six small graphs that show how six functions behave far to the right. The exponential e to the x climbs out of the picture. The exponential e to the minus x falls onto the axis. The logarithm keeps rising, more and more slowly. The arc tangent levels off under a dashed line at pi over 2, and on the left above a dashed line at minus pi over 2. The sine swings up and down for ever between minus 1 and 1. The sine of x divided by x swings as well, but its swings shrink onto the axis.")
    half = math.pi / 2
    panels = (
        ("e to the x: beyond every bound", (-4, 4), (-0.6, 8), math.exp, None, ()),
        ("e to the minus x: to 0", (-4, 4), (-0.6, 8), lambda x: math.exp(-x), None, ()),
        ("ln x: beyond every bound, slowly", (0, 30), (-2.5, 4.5), math.log, (0.03, 30), ()),
        ("arctan x: to π/2", (-14, 14), (-2.2, 2.2), math.atan, None, (half, -half)),
        ("sin x: no limit", (0, 44), (-1.8, 1.8), math.sin, None, ()),
        ("sin x / x: to 0", (0, 44), (-0.5, 1.25), lambda x: math.sin(x) / x, (0.01, 44), ()),
    )
    for i, (name, xr, yr, fn, dom, levels) in enumerate(panels):
        x0 = 30 + (i % 3) * 212
        y0 = 22 + (i // 3) * 156
        ax = Axes(f, (x0, y0, 176, 104), xr, yr, grid=0, ticks=0, xname="", yname="")
        for lv in levels:
            ax.seg(xr[0], lv, xr[1], lv, "done", 1.3, dash=True)
        ax.plot(fn, "path", 2.4, domain=dom, samples=900)
        f.text(x0 + 88, y0 + 128, name, "ink", 12.5)
    return f


@figure("inf-two")
def _():
    f = Fig(660, 290, "The graph of x divided by the root of x squared plus 1, for x from minus 8 to 8. It is an S-shaped curve through the origin. On the right it levels off just under a dashed line at the height 1. On the left it levels off just above a dashed line at the height minus 1.")
    ax = Axes(f, (60, 26, 540, 226), (-8, 8), (-1.4, 1.4), grid=(2, 0.5), ticks=(2, 0.5), xname="x", yname="", tick_labels=False)
    _edge_labels(ax, range(-8, 9, 2), (-1, -0.5, 0, 0.5, 1))
    ax.seg(-8, 1, 8, 1, "done", 1.5, dash=True)
    ax.seg(-8, -1, 8, -1, "warn", 1.5, dash=True)
    ax.plot(lambda x: x / math.sqrt(x * x + 1), "path", 3)
    ax.label(-7.8, 1, "far to the right: 1", "done", 13, "start", dy=-10, bold=True)
    ax.label(7.8, -1, "far to the left: −1", "warn", 13, "end", dy=18, bold=True)
    return f


@figure("inf-slant")
def _():
    f = Fig(660, 320, "The graph of the root of x squared plus 6x. It has two branches. The right one starts on the axis at x = 0 and rises, and comes closer and closer from below to a dashed line that climbs with the slope 1 and crosses the upright axis at 3. The left one starts on the axis at x = minus 6 and rises to the left, coming closer and closer from below to a second dashed line, the mirror image of the first, which falls with the slope minus 1. Between minus 6 and 0 there is no graph.")
    ax = Axes(f, (60, 30, 540, 250), (-18, 12), (0, 15), grid=(3, 3), ticks=(3, 3), xname="x", yname="", tick_labels=False)
    _edge_labels(ax, range(-18, 13, 3), range(0, 16, 3))
    ax.seg(-3, 0, 12, 15, "done", 1.5, dash=True)
    ax.seg(-18, 15, -3, 0, "warn", 1.5, dash=True)
    g = lambda x: math.sqrt(x * x + 6 * x)  # noqa: E731
    ax.plot(g, "path", 3, domain=(0, 12), samples=900)
    ax.plot(g, "path", 3, domain=(-18, -6), samples=900)
    ax.label(4.4, 9.2, "y = x + 3", "done", 13, "end", bold=True)
    ax.label(-10.4, 9.2, "y = −x − 3", "warn", 13, "start", bold=True)
    ax.label(9.5, 6.6, "the curve", "path", 13, "start", bold=True)
    return f


@figure("inf-rating")
def _():
    f = Fig(660, 310, "The average of a restaurant's ratings against the number of new ratings, from 0 to 1,500. It starts at 3.2 stars, climbs quickly at first and then more and more slowly towards a dashed line at 5 stars. Dots mark 91 new ratings, where the average passes 4.45, and 1,400 new ratings, where it passes 4.95. The gap between the curve and the dashed line is marked as 72 divided by the number of all ratings.")
    ax = Axes(f, (70, 40, 530, 220), (0, 1500), (3, 5.2), grid=(250, 0.5), ticks=(250, 0.5), xname="", yname="", tick_labels=False)
    _edge_labels(ax, range(0, 1501, 250), (3, 3.5, 4, 4.5, 5), fmt=lambda v: f"{v:,.0f}" if v > 5.5 or v == 0 else show(v))
    a = lambda n: (128 + 5 * n) / (40 + n)  # noqa: E731
    ax.seg(0, 5, 1500, 5, "done", 1.5, dash=True)
    ax.plot(a, "path", 3, samples=1500)
    ax.dot(91, a(91), "warn", "91 ratings: shown as 4.5", 12, 16)
    ax.dot(1400, a(1400), "warn", "1,400 ratings: shown as 5.0", -6, 22, "end")
    ax.seg(250, a(250), 250, 5, "ink", 1.6)
    ax.label(262, 4.62, "the gap: 72 / (40 + n)", "ink", 13, "start")
    f.text(70, 18, "average in stars", "ink", 13, "start")
    ax.label(1500, 3, "new ratings n, all of 5 stars", "ink", 13, "end", dy=33)
    return f


@figure("inf-pump")
def _():
    f = Fig(660, 320, "The best possible heat output of a heat pump for each unit of electricity, against the temperature of the heating water, from 0 to 90 degrees Celsius, on a day with 0 degrees outside. The curve comes down steeply from the top of the picture beside the upright axis, bends, and then falls slowly. It stays above a dashed line at the height 1. Dots mark 35 degrees with 8.8 and 55 degrees with 6.0.")
    ax = Axes(f, (70, 40, 530, 232), (0, 90), (0, 22), grid=(10, 2), ticks=(10, 2), xname="", yname="", tick_labels=False)
    _edge_labels(ax, range(0, 91, 10), range(0, 23, 4))
    cop = lambda c: (273.15 + c) / c  # noqa: E731
    ax.seg(0, 1, 90, 1, "done", 1.5, dash=True)
    ax.plot(cop, "path", 3, domain=(1, 90), samples=1800)
    ax.dot(35, cop(35), "warn", "floor heating, 35°: 8.8", 12, -10)
    ax.dot(55, cop(55), "warn", "radiators, 55°: 6.0", 10, -12)
    ax.label(88, 1, "the level 1", "done", 13, "end", dy=-9, bold=True)
    f.text(70, 18, "units of heat for one unit of electricity, at best", "ink", 13, "start")
    ax.label(90, 0, "temperature of the heating water in °C", "ink", 13, "end", dy=33)
    return f


@figure("inf-horn")
def _():
    f = Fig(660, 310, "The pitch of the train's horn for a microphone 10 metres beside the track, against the time from 8 seconds before the train passes to 8 seconds after. The curve is S-shaped and falls. On the left it runs just under a dashed line at 755.0 hertz, around the time 0 it falls quickly through 700 hertz, and on the right it runs just above a dashed line at 652.4 hertz.")
    ax = Axes(f, (70, 40, 530, 220), (-8, 8), (640, 770), grid=(2, 20), ticks=(2, 20), xname="", yname="", tick_labels=False)
    for v in range(-8, 9, 2):
        f.text(ax.X(v), ax.y + ax.h + 14, show(v), "muted", 11)
    for v in range(640, 771, 20):
        f.text(ax.x - 8, ax.Y(v), show(v), "muted", 11, "end")
    pitch = lambda t: 700 * 343 / (343 + 25 * (25 * t) / math.hypot(10, 25 * t))  # noqa: E731
    ax.seg(-8, 700 * 343 / 318, 8, 700 * 343 / 318, "done", 1.5, dash=True)
    ax.seg(-8, 700 * 343 / 368, 8, 700 * 343 / 368, "warn", 1.5, dash=True)
    ax.plot(pitch, "path", 3, samples=1600)
    ax.label(7.8, 755.03, "long before: 755.0 Hz", "done", 13, "end", dy=-9, bold=True)
    ax.label(-7.8, 652.45, "long after: 652.4 Hz", "warn", 13, "start", dy=-9, bold=True)
    f.text(70, 18, "pitch in hertz", "ink", 13, "start")
    ax.label(8, 640, "seconds after the train has passed", "ink", 13, "end", dy=33)
    return f


@figure("inf-babylon")
def _():
    f = Fig(660, 330, "The step function of the old rule for the root of 4, which sends x to half of x plus 4 over x, for x from 0 to 12. The curve comes down steeply from the top of the picture beside the upright axis, has its lowest point at x = 2 with the height 2, and then rises, coming closer and closer from above to a dashed line through the origin with the slope one half. A second thin line, y = x, crosses the curve at its lowest point.")
    ax = Axes(f, (60, 30, 540, 262), (0, 12), (0, 8), grid=(1, 1), ticks=(1, 1), xname="x", yname="", tick_labels=False)
    _edge_labels(ax, range(0, 13, 2), range(0, 9, 2))
    step = lambda x: (x + 4 / x) / 2  # noqa: E731
    ax.seg(0, 0, 12, 6, "done", 1.5, dash=True)
    ax.seg(0, 0, 8, 8, "muted", 1.2)
    ax.plot(step, "path", 3, domain=(0.2, 12), samples=1800)
    ax.dot(2, 2, "warn")
    ax.label(3.1, 0.62, "the dot: the root, (2, 2)", "warn", 13, "start")
    ax.label(10.6, 4.7, "y = x / 2", "done", 13, "start", bold=True)
    ax.label(6.6, 7.4, "y = x", "muted", 13, "end")
    ax.label(8, 5.1, "the next guess", "path", 13, "end", bold=True)
    return f


def _temper(scores, tau):
    """The softmax of the scores at the temperature tau, worked out without overflow."""
    m = max(scores)
    e = [math.exp((s - m) / tau) for s in scores]
    return [v / sum(e) for v in e]


@figure("inf-softmax")
def _():
    f = Fig(660, 320, "Three curves that show the three outputs for the scores 2, 1 and 0.5, against the temperature on a scale from 0.05 to 100 in which each step is a factor of 10. At the right all three run together towards a dashed line at one third. Towards the left they separate: the output of the largest score climbs to 1, and the two others fall to 0. At the temperature 1 they are 0.63, 0.23 and 0.14.")
    lo = math.log10(0.05)
    ax = Axes(f, (70, 36, 530, 232), (0, 2 - lo), (0, 1.05), grid=(0, 0.25), ticks=(0, 0.25), xname="", yname="", tick_labels=False)
    for v in (0, 0.25, 0.5, 0.75, 1):
        f.text(ax.x - 8, ax.Y(v), show(v), "muted", 11, "end")
    for name in ("0.05", "0.1", "1", "10", "100"):
        x = math.log10(float(name)) - lo
        f.line(ax.X(x), ax.y, ax.X(x), ax.y + ax.h, "muted", 0.6)
        f.text(ax.X(x), ax.y + ax.h + 14, name, "muted", 11)
    ax.seg(0, 1 / 3, 2 - lo, 1 / 3, "muted", 1.3, dash=True)
    for i, colour in enumerate(("path", "done", "warn")):
        ax.plot(lambda x, i=i: _temper((2.0, 1.0, 0.5), 10 ** (x + lo))[i], colour, 2.8, samples=600)
    ax.label(math.log10(0.12) - lo, 0.87, "score 2", "path", 13, "start", bold=True)
    ax.label(-0.15 - lo, 0.2, "score 1", "done", 13, "end", bold=True)
    ax.label(0.12 - lo, 0.05, "score 0.5", "warn", 13, "start", bold=True)
    ax.label(1.95 - lo, 1 / 3, "one third", "muted", 13, "end", dy=-9)
    ax.label(2 - lo, 0, "temperature τ", "ink", 13, "end", dy=33)
    f.text(70, 16, "outputs", "ink", 13, "start")
    return f


@figure("inf-flat")
def _():
    f = Fig(660, 300, "The graph of the sine of x squared, divided by x, for x from 1 to 14. It swings between two walls, one over x above the axis and its mirror image below, which both close in on the axis. The swings get lower and lower and at the same time closer and closer together, so that each fall from a top to the next bottom stays about as steep as the one before.")
    ax = Axes(f, (60, 26, 540, 236), (0, 14), (-1.05, 1.05), grid=(2, 0.5), ticks=(2, 0.5), xname="x", yname="", tick_labels=False)
    _edge_labels(ax, range(0, 15, 2), (-1, -0.5, 0, 0.5, 1))
    ax.plot(lambda x: 1 / x, "done", 1.6, domain=(0.95, 14), samples=600)
    ax.plot(lambda x: -1 / x, "done", 1.6, domain=(0.95, 14), samples=600)
    ax.plot(lambda x: math.sin(x * x) / x, "path", 1.9, domain=(1, 14), samples=9000)
    ax.label(3.2, 0.52, "the wall 1 / x", "done", 13, "start", bold=True)
    return f


# -- 8.5 limits of sequences --


def _pond(r, x0, n):
    """The first n + 1 shares of a lake whose insects follow the rule x -> r x (1 - x)."""
    xs = [x0]
    for _ in range(n):
        xs.append(r * xs[-1] * (1 - xs[-1]))
    return xs


def _dots(ax, pts, colour, r=3.2, line=True):
    """Small dots for the terms of a sequence, joined by a thin line so that the eye can follow them."""
    if line:
        ax.f.poly([(ax.X(px), ax.Y(py)) for px, py in pts], "muted", None, 0.8)
    for px, py in pts:
        ax.f.dot(ax.X(px), ax.Y(py), colour, r)


@figure("seq-pond")
def _():
    f = Fig(660, 300, "Two charts of the share of a lake's capacity that the insects fill, summer by summer for 30 summers, both starting at 0.2. In the left chart, for the rate 2.8, the dots jump above and below a dashed level at 0.643 with smaller and smaller jumps and close in on it. In the right chart, for the rate 3.2, the dots jump for ever between two heights near 0.51 and 0.80, above and below a dashed level at 0.6875 that no dot ever sits on.")
    for i, (r, name, colour) in enumerate(((2.8, "rate 2.8: the share settles", "done"), (3.2, "rate 3.2: boom and bust for ever", "warn"))):
        ax = Axes(f, (56 + i * 318, 40, 262, 196), (0, 31), (0, 1), grid=(5, 0.25), ticks=(5, 0.25), xname="", yname="", tick_labels=False)
        _edge_labels(ax, (0, 10, 20, 30), (0, 0.5, 1))
        level = 1 - 1 / r
        ax.seg(0, level, 31, level, "compare", 1.5, dash=True)
        _dots(ax, list(enumerate(_pond(r, 0.2, 30))), "path")
        ax.label(30.6, 0.33, "dashed: the level " + ("0.643" if i == 0 else "0.6875"), "compare", 12.5, "end", bold=True)
        f.text(ax.x + ax.w / 2, 288, name, colour, 13, bold=True)
        f.text(ax.x + ax.w, 268, "summer", "ink", 12, "end")
    f.text(56, 22, "share of the lake's capacity", "ink", 12.5, "start")
    return f


@figure("seq-def")
def _():
    f = Fig(660, 310, "The first 30 terms of a sequence as dots. A dashed line marks the limit L and a shaded band around it marks the tolerance. The early dots swing far above and below the band. Three early dots happen to fall inside the band, one at a time, and the dots after them leave it again. From the index N on, marked by an upright dashed line, every dot lies inside the band.")
    ax = Axes(f, (60, 30, 560, 236), (0, 31), (0, 4), grid=0, ticks=(5, 1), xname="", yname="", tick_labels=False)
    L, eps = 2.0, 0.3
    term = lambda n: L + 1.9 * math.cos(0.83 * n + 0.4) * 0.9 ** n  # noqa: E731
    pts = [(n, term(n)) for n in range(1, 31)]
    last_out = max(n for n, v in pts if abs(v - L) >= eps)
    big = last_out + 1
    ax.area([(0, L - eps), (31, L - eps), (31, L + eps), (0, L + eps)], "done")
    ax.seg(0, L, 31, L, "done", 1.5, dash=True)
    ax.seg(big - 0.5, 0.1, big - 0.5, 3.9, "ink", 1.2, dash=True)
    f.poly([(ax.X(px), ax.Y(py)) for px, py in pts], "muted", None, 0.8)
    for n, v in pts:
        f.dot(ax.X(n), ax.Y(v), "warn" if n < big else "path", 3.6)
    early = [n for n, v in pts if n < big and abs(v - L) < eps]
    ax.label(early[0] + 1.2, 0.72, "inside once, not for good", "warn", 12.5, "start")
    f.line(ax.X(early[0] + 1.1), ax.Y(0.86), ax.X(early[0]) + 2, ax.Y(term(early[0])) + 7, "warn", 1)
    ax.label(big - 0.2, 3.72, "from N on: every term in the band", "ink", 13, "start", bold=True)
    ax.label(30.8, L + eps, "L + ε", "done", 12.5, "end", dy=-7, bold=True)
    ax.label(30.8, L - eps, "L − ε", "done", 12.5, "end", dy=16, bold=True)
    f.text(52, ax.Y(L) + 4, "L", "done", 14, "end", bold=True)
    f.text(ax.X(big - 0.5), 284, "N", "ink", 14, bold=True)
    f.text(620, 284, "index n", "ink", 12.5, "end")
    return f


@figure("seq-three")
def _():
    f = Fig(660, 250, "Three small charts of sequences that have no limit. In the first the dots climb steadily and leave the chart at the top. In the second the dots alternate between two heights, 1 and minus 1. In the third the dots lie scattered between minus 1 and 1 with no pattern that repeats.")
    kinds = (
        ("runs off: n / 2", lambda n: n / 2, (0, 10)),
        ("flips: (−1) to the n", lambda n: (-1) ** n, (-1.6, 1.6)),
        ("wanders: sin n", math.sin, (-1.6, 1.6)),
    )
    for i, (name, fn, yr) in enumerate(kinds):
        x0, y0, w, h = 20 + i * 216, 22, 188, 170
        ax = Axes(f, (x0 + 10, y0 + 6, w - 22, h - 12), (0, 25), yr, grid=0, ticks=0, xname="", yname="")
        f.rect(x0, y0, w, h, "muted", None, 1.2)
        pts = [(n, fn(n)) for n in range(1, 25) if yr[0] <= fn(n) <= yr[1]]
        _dots(ax, pts, "path", 3.2)
        f.text(x0 + w / 2, y0 + h + 22, name, "ink", 12.5)
    return f


@figure("seq-sample")
def _():
    f = Fig(660, 250, "The wave sin of pi x for x from 0 to 10, swinging between 1 and minus 1. On it, a dot at every whole number from 0 to 10. All eleven dots lie on the horizontal axis, at the height 0.")
    ax = Axes(f, (60, 28, 550, 180), (0, 10.4), (-1.5, 1.5), grid=(1, 0.5), ticks=(1, 0.5), xname="x", yname="", tick_labels=False)
    _edge_labels(ax, range(0, 11, 2), (-1, 1))
    ax.plot(lambda x: math.sin(math.pi * x), "path", 2.2, samples=900)
    for n in range(0, 11):
        ax.dot(n, 0, "warn")
    ax.label(0.5, 1.26, "the function sin(πx): no limit far out", "path", 13, "start", bold=True)
    ax.label(10.3, -1.3, "the terms sin(πn): all 0, limit 0", "warn", 13, "end", bold=True)
    return f


@figure("seq-rising")
def _():
    f = Fig(660, 300, "The sums 1 + 1/4 + 1/9 and so on, up to the term 1 over n squared, as dots for n from 1 to 30. The dots rise, quickly at first and then ever more slowly. A dashed line at the height 2 lies well above all of them. A second dashed line at about 1.645 lies just above the last dots, which close in on it.")
    ax = Axes(f, (60, 36, 550, 220), (0, 31), (0.9, 2.15), grid=(5, 0.25), ticks=(5, 0.25), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (5, 10, 15, 20, 25, 30), (1, 1.25, 1.5, 1.75, 2))
    ax.seg(0, 2, 31, 2, "warn", 1.5, dash=True)
    ax.seg(0, math.pi ** 2 / 6, 31, math.pi ** 2 / 6, "done", 1.5, dash=True)
    s, pts = 0.0, []
    for n in range(1, 31):
        s += 1 / n ** 2
        pts.append((n, s))
    _dots(ax, pts, "path", 3.6)
    ax.label(30.6, 2, "a ceiling: 2", "warn", 13, "end", dy=-8, bold=True)
    ax.label(30.6, math.pi ** 2 / 6, "the limit: 1.6449…", "done", 13, "end", dy=-8, bold=True)
    ax.label(12, 1.36, "the sums: always rising, never above the ceiling", "path", 13, "start")
    f.text(610, 286, "number of terms n", "ink", 12.5, "end")
    return f


@figure("seq-cage")
def _():
    f = Fig(660, 310, "Two sequences as dots for n from 1 to 30. The lower one, 1 plus 1 over n to the power n, starts at 2 and rises. The upper one, the same base to the power n plus 1, starts at 4 and falls. Both close in on a dashed line at the height e, about 2.718, one from below and one from above.")
    ax = Axes(f, (60, 36, 550, 226), (0, 31), (1.8, 4.2), grid=(5, 0.5), ticks=(5, 0.5), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (5, 10, 15, 20, 25, 30), (2, 2.5, 3, 3.5, 4))
    ax.seg(0, math.e, 31, math.e, "done", 1.5, dash=True)
    _dots(ax, [(n, (1 + 1 / n) ** n) for n in range(1, 31)], "path", 3.6)
    _dots(ax, [(n, (1 + 1 / n) ** (n + 1)) for n in range(1, 31)], "active", 3.6)
    ax.label(6.5, 3.45, "to the power n + 1: falls", "active", 13, "start", bold=True)
    ax.label(6.5, 2.2, "to the power n: rises", "path", 13, "start", bold=True)
    f.text(ax.X(31) + 16, ax.Y(math.e) + 5, "e", "done", 16, bold=True)
    f.text(610, 292, "n", "ink", 13, "end")
    return f


def _ten_digit_roots(count):
    """What a calculator with nine decimals shows after each press of the root key, starting from 2."""
    from decimal import Decimal, localcontext

    shown = []
    with localcontext() as ctx:
        ctx.prec = 40
        x = Decimal(2)
        for _ in range(count):
            x = x.sqrt().quantize(Decimal("0.000000001"))
            shown.append(float(x))
    return shown


@figure("seq-briggs")
def _():
    f = Fig(660, 316, "Two charts of the number 2 to the power k, times the k-th repeated square root of 2 minus 1. The left chart, worked out exactly for k from 0 to 12, shows dots that fall from 1 and close in on a dashed line at ln 2, about 0.693. The right chart shows what a calculator with ten digits gives for k from 10 to 33: the dots stay on the dashed line up to k = 24, then drop below it in two steps, and from k = 30 on they lie at 0.")
    ax = Axes(f, (56, 40, 240, 200), (0, 12.6), (0.6, 1.05), grid=(2, 0.1), ticks=(2, 0.1), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (0, 2, 4, 6, 8, 10, 12), (0.6, 0.7, 0.8, 0.9, 1))
    ax.seg(0, math.log(2), 12.6, math.log(2), "done", 1.5, dash=True)
    _dots(ax, [(k, 2 ** k * (2 ** (1 / 2 ** k) - 1)) for k in range(0, 13)], "path", 3.6)
    ax.label(12.4, math.log(2), "ln 2", "done", 13, "end", dy=18, bold=True)
    f.text(176, 298, "worked out exactly", "done", 13, bold=True)
    ax2 = Axes(f, (372, 40, 252, 200), (9, 34), (0, 1.5), grid=(5, 0.5), ticks=(5, 0.5), xname="", yname="", tick_labels=False)
    _edge_labels(ax2, (10, 15, 20, 25, 30), (0, 0.5, 1, 1.5))
    ax2.seg(9, math.log(2), 34, math.log(2), "done", 1.5, dash=True)
    shown = _ten_digit_roots(33)
    _dots(ax2, [(k, 2 ** k * (shown[k - 1] - 1)) for k in range(10, 34)], "warn", 3.6)
    f.text(498, 298, "on a calculator with ten digits", "warn", 13, bold=True)
    for a in (ax, ax2):
        f.text(a.x + a.w, 272, "number of roots k", "ink", 12, "end")
    return f


def _agm(a, b):
    for _ in range(40):
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


@figure("seq-swing")
def _():
    f = Fig(660, 310, "The period of a pendulum, as a multiple of its period for small swings, against the angle of the swing from 0 to 170 degrees. The true curve starts at 1, is 1.073 at 60 degrees, where a dot marks it, 1.18 at 90 degrees, and climbs ever more steeply to about 2.44 at 170 degrees. A dashed curve for the small-swing rule of lesson 6.14 runs with it up to about 60 degrees and then falls more and more behind, reaching only 1.55 at 170 degrees.")
    ax = Axes(f, (60, 36, 550, 226), (0, 182), (0.9, 2.6), grid=(30, 0.25), ticks=(30, 0.25), xname="", yname="", tick_labels=False)
    _edge_labels(ax, range(0, 181, 30), (1, 1.5, 2, 2.5))
    true = lambda d: 1 / _agm(1, math.cos(math.radians(d) / 2))  # noqa: E731
    rule = lambda d: 1 + math.radians(d) ** 2 / 16  # noqa: E731
    ax.plot(rule, "compare", 2, domain=(0, 170), dash=True)
    ax.plot(true, "path", 3, domain=(0, 170))
    ax.dot(60, true(60), "warn")
    ax.label(60, true(60), "60°: 7.3% longer", "warn", 13, "middle", dy=-16, bold=True)
    ax.label(128, 1.9, "true period", "path", 13, "end", bold=True)
    ax.label(176, 1.22, "dashed: the rule 1 + θ²/16", "compare", 13, "end", bold=True)
    f.text(610, 292, "angle of the swing in degrees", "ink", 12.5, "end")
    f.text(70, 20, "period, as a multiple of the small-swing period", "ink", 12.5, "start")
    return f


def _web(f, box, r, start, steps, name, colour):
    """The staircase of the rule x -> r x (1 - x) between its curve and the line y = x."""
    x0, y0, s = box
    X = lambda v: x0 + v * s  # noqa: E731
    Y = lambda v: y0 + s - v * s  # noqa: E731
    f.rect(x0, y0, s, s, "muted", None, 1)
    f.line(X(0), Y(0), X(1), Y(1), "ink", 1.3)
    f.poly([(X(i / 200), Y(r * (i / 200) * (1 - i / 200))) for i in range(201)], "path", None, 2.2)
    v, pts = start, [(X(start), Y(0))]
    for _ in range(steps):
        nxt = r * v * (1 - v)
        pts += [(X(v), Y(nxt)), (X(nxt), Y(nxt))]
        v = nxt
    f.poly(pts, colour, None, 1.2)
    level = 1 - 1 / r
    f.dot(X(level), Y(level), "compare", 5)
    f.dot(X(start), Y(0), colour, 4)
    f.text(x0 + s / 2, y0 + s + 22, name, colour, 13, bold=True)
    f.text(X(0.93), Y(0.93) + 18, "y = x", "ink", 12.5, "start")
    return X, Y


@figure("seq-cobweb")
def _():
    f = Fig(660, 340, "Two square charts. Each shows the arch of the rule, which rises from 0, peaks in the middle and falls back to 0, and the diagonal y = x. They cross at the level, marked by a dot. A staircase runs between arch and diagonal. In the left chart, for the rate 2.8, the staircase winds inwards in a square spiral onto the dot. In the right chart, for the rate 3.2, the staircase starts right beside the dot and winds outwards, until it runs round and round one fixed square.")
    X, Y = _web(f, (50, 24, 250), 2.8, 0.2, 40, "rate 2.8: the steps wind in", "done")
    f.text(X(0.16), Y(0.5), "the rule", "path", 12.5, "end")
    X, Y = _web(f, (360, 24, 250), 3.2, 0.66, 60, "rate 3.2: the steps wind out", "warn")
    f.text(X(0.16), Y(0.56), "the rule", "path", 12.5, "end")
    return f


@figure("seq-chaos")
def _():
    f = Fig(660, 300, "The shares for the rate 4 over 40 summers, for two lakes whose starting shares differ by one ten-millionth. Up to about summer 15 the two sets of dots lie on top of each other, jumping irregularly between 0 and 1. From about summer 20 on they have nothing to do with each other.")
    ax = Axes(f, (60, 36, 550, 210), (0, 41), (0, 1.05), grid=(5, 0.25), ticks=(5, 0.25), xname="", yname="", tick_labels=False)
    _edge_labels(ax, range(0, 41, 5), (0, 0.5, 1))
    a, b = _pond(4, 0.2, 40), _pond(4, 0.2000001, 40)
    f.poly([(ax.X(n), ax.Y(v)) for n, v in enumerate(a)], "path", None, 1)
    f.poly([(ax.X(n), ax.Y(v)) for n, v in enumerate(b)], "warn", None, 1)
    for n in range(41):
        f.dot(ax.X(n), ax.Y(b[n]), "warn", 4.4)
        f.dot(ax.X(n), ax.Y(a[n]), "path", 2.6)
    f.text(70, 20, "share of the lake's capacity", "ink", 12.5, "start")
    f.text(610, 276, "summer", "ink", 12.5, "end")
    f.text(70, 290, "small dots: start 0.2", "path", 12.5, "start", bold=True)
    f.text(250, 290, "large dots: start 0.2000001", "warn", 12.5, "start", bold=True)
    return f


def _kelly_rate(stake, q=0.6):
    return q * math.log2(1 + stake) + (1 - q) * math.log2(1 - stake)


@figure("seq-kelly")
def _():
    f = Fig(660, 300, "The growth rate G in bits per bet against the fraction of the capital that is staked, from 0 to 0.6, for a chance of 0.6 to win. The curve starts at 0, rises to its highest point 0.029 at the fraction 0.2, comes back down to 0 at the fraction 0.389, and falls ever more steeply below 0 after that, to about minus 0.11 at 0.6.")
    ax = Axes(f, (70, 36, 540, 216), (0, 0.62), (-0.12, 0.05), grid=(0.1, 0.02), ticks=(0.1, 0.02), xname="", yname="", tick_labels=False)
    for v in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6):
        f.text(ax.X(v), ax.Y(-0.12) + 14, show(v), "muted", 11)
    for v in (-0.12, -0.08, -0.04, 0, 0.04):
        f.text(ax.x - 8, ax.Y(v), show(v) if v else "0", "muted", 11, "end")
    ax.plot(_kelly_rate, "path", 3, domain=(0, 0.6))
    ax.dot(0.2, _kelly_rate(0.2), "done")
    ax.label(0.2, _kelly_rate(0.2), "stake a fifth: 0.029", "done", 13, "middle", dy=-12, bold=True)
    ax.dot(0.3894, 0, "warn")
    ax.label(0.37, 0.027, "beyond 0.389 the capital shrinks", "warn", 13, "start", bold=True)
    f.text(78, 20, "growth rate G in bits per bet", "ink", 12.5, "start")
    f.text(610, 286, "fraction of the capital staked on each bet", "ink", 12.5, "end")
    return f


def _kelly_path(seed, stake, marks, q=0.6):
    """One gambler: the average growth per bet, in bits, read off at the numbers of bets in marks."""
    import random

    rng = random.Random(seed)
    up, down = math.log2(1 + stake), math.log2(1 - stake)
    total, out, n = 0.0, [], 0
    for m in marks:
        while n < m:
            total += up if rng.random() < q else down
            n += 1
        out.append(total / m)
    return out


@figure("seq-rate")
def _():
    f = Fig(660, 310, "The average growth per bet of three simulated gamblers who each stake a fifth of their capital, against the number of bets from 10 to 100,000 on a scale where each step is a factor of 10. For few bets the three lines lie far apart, between about minus 0.05 and plus 0.13. With more bets they wobble less and less and close in on a dashed line at 0.029.")
    marks = sorted({int(round(10 ** (1 + 4 * i / 160))) for i in range(161)})
    ax = Axes(f, (70, 36, 540, 220), (1, 5.05), (-0.1, 0.17), grid=(1, 0.05), ticks=(1, 0.05), xname="", yname="", tick_labels=False)
    for p, name in ((1, "10"), (2, "100"), (3, "1,000"), (4, "10,000"), (5, "100,000")):
        f.text(ax.X(p), ax.Y(-0.1) + 14, name, "muted", 11)
    for v in (-0.1, -0.05, 0, 0.05, 0.1, 0.15):
        f.text(ax.x - 8, ax.Y(v), show(v) if v else "0", "muted", 11, "end")
    g = _kelly_rate(0.2)
    ax.seg(1, g, 5.05, g, "done", 1.5, dash=True)
    for seed, colour in ((11, "path"), (12, "active"), (13, "compare")):
        path = _kelly_path(seed, 0.2, marks)
        f.poly([(ax.X(math.log10(m)), ax.Y(max(-0.1, min(0.17, v)))) for m, v in zip(marks, path)], colour, None, 1.8)
    ax.label(5, g, "G = 0.029", "done", 13, "end", dy=-10, bold=True)
    f.text(78, 20, "average growth per bet so far, in bits", "ink", 12.5, "start")
    f.text(610, 290, "number of bets N", "ink", 12.5, "end")
    return f


# -- 8.6 orders of growth --
_SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def _pow10(k):
    """A label like 10⁻⁶, with 1 and 10 written out."""
    return {0: "1", 1: "10"}.get(k, "10" + str(k).translate(_SUP))


def _lfact(x):
    """The logarithm to base 10 of x!, for any x from 0 up."""
    return math.lgamma(x + 1) / math.log(10)


@figure("ord-race")
def _():
    f = Fig(660, 340, "The computing time of three methods against the number of stops from 5 to 40, on a scale that runs from a thousand-millionth of a second to a million million million seconds. Method A, which tries every trip, rises ever more steeply: it passes one second near 12 stops, one day near 17, one year near 19 and the age of the universe near 26, and leaves the chart. Method B, with n squared times 2 to the n steps, is an almost straight rising line that passes one second near 21 stops and one day near 37. Method C, with n squared steps, stays along the bottom, below a millionth of a second.")
    ax = Axes(f, (86, 36, 500, 250), (4, 41), (0, 28), grid=(5, 3), ticks=(5, 3), xname="", yname="", tick_labels=False)
    for v in range(5, 41, 5):
        f.text(ax.X(v), ax.y + ax.h + 14, str(v), "muted", 11)
    for k in range(-9, 19, 3):
        f.text(ax.x - 8, ax.Y(k + 9), _pow10(k) + " s", "muted", 11, "end")
    for level, name in ((0.0, "one second"), (math.log10(86400), "one day"), (math.log10(365.25 * 86400), "one year"), (math.log10(4.35e17), "the age of the universe")):
        ax.seg(4, level + 9, 41, level + 9, "muted", 1.2, dash=True)
        ax.label(4.9, level + 9, name, "ink", 11.5, "start", dy=-5)
    a = [(n, _lfact(n) - math.log10(2) - 9 + 9) for n in range(5, 28)]
    b = [(n, math.log10(n * n * 2 ** n) - 9 + 9) for n in range(5, 41)]
    c = [(n, math.log10(n * n) - 9 + 9) for n in range(5, 41)]
    for pts, colour in ((c, "done"), (b, "path"), (a, "warn")):
        f.poly([(ax.X(px), ax.Y(py)) for px, py in pts], colour, None, 2.5)
    ax.label(19.4, 22.6, "A: every trip", "warn", 13, "end", bold=True)
    ax.label(31.5, 10.6, "B: n² · 2ⁿ steps", "path", 13, "start", bold=True)
    ax.label(30, 4.6, "C: n² steps", "done", 13, "start", bold=True)
    f.text(94, 20, "time on the firm's computer", "ink", 12.5, "start")
    f.text(586, 318, "stops", "ink", 12.5, "end")
    return f


@figure("ord-ladder")
def _():
    f = Fig(660, 340, "Six functions of n from 2 to 40 on a scale that multiplies by 1,000 at each mark, from 1 to 10 to the 15. The logarithm to base 2, n, n squared and n cubed are curves that bend over and flatten, ending at about 5, 40, 1,600 and 64,000. 2 to the n is a straight rising line that ends at 10 to the 12. The factorial bends upward and leaves the top of the chart, 10 to the 15, before n = 18.")
    ax = Axes(f, (70, 36, 500, 250), (0, 41), (0, 15.5), grid=(10, 3), ticks=(10, 3), xname="", yname="", tick_labels=False)
    for v in (10, 20, 30, 40):
        f.text(ax.X(v), ax.y + ax.h + 14, str(v), "muted", 11)
    for k in range(0, 16, 3):
        f.text(ax.x - 8, ax.Y(k), _pow10(k), "muted", 11, "end")
    curves = (
        (lambda x: math.log10(math.log2(x)), "compare", "log₂ n"),
        (lambda x: math.log10(x), "done", "n"),
        (lambda x: 2 * math.log10(x), "done", "n²"),
        (lambda x: 3 * math.log10(x), "done", "n³"),
        (lambda x: x * math.log10(2), "path", "2ⁿ"),
    )
    for fn, colour, name in curves:
        ax.plot(fn, colour, 2.5, domain=(2, 40))
        ax.label(40, fn(40), name, colour, 13, "start", dx=8, dy={"log₂ n": 6, "n": 1}.get(name, 4), bold=True)
    ax.plot(_lfact, "warn", 2.5, domain=(2, 40))
    ax.label(15.4, 14.2, "n!", "warn", 13, "end", bold=True)
    f.text(78, 20, "value", "ink", 12.5, "start")
    f.text(570, 318, "n", "ink", 12.5, "end")
    return f


@figure("ord-late")
def _():
    f = Fig(660, 300, "The quotient of the cube of the natural logarithm of n by the square root of n, against n from 2 to ten thousand million on a scale that multiplies by 10 at each mark. The curve rises from about 0.2 to its highest value, 10.75, near n = 400, then falls. It crosses a dashed line at the height 1 near n = 24 million and is at 0.12 at the right edge.")
    ax = Axes(f, (60, 36, 540, 216), (0, 10.3), (0, 12), grid=(1, 2), ticks=(1, 2), xname="", yname="", tick_labels=False)
    for k in range(1, 11):
        f.text(ax.X(k), ax.y + ax.h + 14, {1: "10", 2: "100", 3: "1,000"}.get(k, _pow10(k)), "muted", 11)
    for v in (2, 4, 6, 8, 10, 12):
        f.text(ax.x - 8, ax.Y(v), str(v), "muted", 11, "end")
    q = lambda x: (x * math.log(10)) ** 3 / 10 ** (x / 2)  # noqa: E731
    ax.seg(0, 1, 10.3, 1, "compare", 1.5, dash=True)
    ax.plot(q, "path", 3, domain=(0.3, 10.2))
    top = 6 / math.log(10)
    ax.dot(top, q(top), "warn")
    ax.label(top, q(top), "largest near n = 400: 10.75", "warn", 13, "start", dx=10, dy=-4, bold=True)
    cross = math.log10(24127201)
    ax.dot(cross, 1, "done")
    ax.label(6.9, 3.0, "below 1 from 24 million on", "done", 13, "start", bold=True)
    ax.label(0.15, 1, "1", "compare", 12, "start", dy=-6, bold=True)
    f.text(68, 20, "(ln n)³ divided by √n", "ink", 12.5, "start")
    f.text(600, 284, "n", "ink", 12.5, "end")
    return f


def _stirling(n):
    return math.sqrt(2 * math.pi * n) * (n / math.e) ** n


@figure("ord-about")
def _():
    f = Fig(660, 300, "Two charts for n from 1 to 20. In the left chart the quotient of n factorial by Stirling's formula starts at 1.084, falls quickly and comes close to a dashed line at 1: it is 1.017 at n = 5 and 1.004 at n = 20. In the right chart the difference of the two, on a scale that multiplies by a million at each mark, rises along an ever steeper line from 0.08 at n = 1 through 30,000 at n = 10 to 10 to the 16 at n = 20.")
    ax = Axes(f, (56, 40, 250, 196), (0, 21), (0.98, 1.1), grid=(5, 0.02), ticks=(5, 0.02), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (5, 10, 15, 20), (1.0, 1.04, 1.08), fmt=lambda v: f"{v:g}")
    ax.seg(0, 1, 21, 1, "compare", 1.5, dash=True)
    _dots(ax, [(n, math.factorial(n) / _stirling(n)) for n in range(1, 21)], "path")
    f.text(ax.x + ax.w / 2, 288, "the quotient goes to 1", "done", 13, bold=True)
    f.text(ax.x + ax.w, 268, "n", "ink", 12, "end")
    bx = Axes(f, (386, 40, 250, 196), (0, 21), (0, 19), grid=(5, 6), ticks=(5, 6), xname="", yname="", tick_labels=False)
    for v in (5, 10, 15, 20):
        f.text(bx.X(v), bx.y + bx.h + 14, str(v), "muted", 11)
    for k in (0, 6, 12, 18):
        f.text(bx.x - 8, bx.Y(k + 1), _pow10(k), "muted", 11, "end")
    _dots(bx, [(n, math.log10(math.factorial(n) - _stirling(n)) + 1) for n in range(1, 21)], "warn")
    f.text(bx.x + bx.w / 2, 288, "the difference passes every bound", "warn", 13, bold=True)
    f.text(bx.x + bx.w, 268, "n", "ink", 12, "end")
    return f


@figure("ord-band")
def _():
    f = Fig(660, 310, "The quantity 2 plus the sine of n, times n, as dots for n from 1 to 60, joined by a thin line. The dots swing irregularly between two dashed straight lines through the origin, the lower one n and the upper one 3 n, and the band between the two lines is shaded. The dots touch both lines again and again and never leave the band.")
    ax = Axes(f, (60, 30, 540, 236), (0, 62), (0, 190), grid=(10, 30), ticks=(10, 30), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (10, 20, 30, 40, 50, 60), (30, 60, 90, 120, 150, 180), fmt=lambda v: str(int(v)))
    ax.area([(0, 0), (62, 62), (62, 186)], "compare")
    ax.seg(0, 0, 62, 62, "compare", 1.5, dash=True)
    ax.seg(0, 0, 62, 186, "compare", 1.5, dash=True)
    _dots(ax, [(n, (2 + math.sin(n)) * n) for n in range(1, 61)], "path")
    ax.label(61, 186, "3n", "compare", 13, "end", dx=-14, dy=-4, bold=True)
    ax.label(61, 61, "n", "compare", 13, "end", dy=16, bold=True)
    ax.label(22, 150, "(2 + sin n) · n stays between the two lines", "path", 13, "middle", bold=True)
    f.text(600, 296, "n", "ink", 12.5, "end")
    return f


@figure("ord-speeds")
def _():
    f = Fig(660, 320, "The number of correct digits against the number of steps from 1 to 40, for four kinds of sequence. With an error of the order 1 over n the curve creeps up to 1.6 digits. With 1 over n squared it reaches 3.2 digits. With a factor of one half per step the digits rise along a straight line to 12 at 40 steps. With an error that is squared at every step the curve shoots up and passes 16 digits at the seventh step.")
    ax = Axes(f, (60, 36, 520, 236), (0, 41), (0, 16.5), grid=(10, 4), ticks=(10, 4), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (10, 20, 30, 40), (4, 8, 12, 16), fmt=lambda v: str(int(v)))
    ax.plot(lambda x: math.log10(x), "compare", 2.5, domain=(1, 40))
    ax.plot(lambda x: 2 * math.log10(x), "done", 2.5, domain=(1, 40))
    ax.plot(lambda x: x * math.log10(2), "path", 2.5, domain=(1, 40))
    ax.plot(lambda x: 2 ** x * -math.log10(0.6) + math.log10(2), "warn", 2.5, domain=(1, 6.2))
    ax.label(40, math.log10(40), "1/n", "compare", 13, "start", dx=8, dy=6, bold=True)
    ax.label(40, 2 * math.log10(40), "1/n²", "done", 13, "start", dx=8, dy=2, bold=True)
    ax.label(40, 40 * math.log10(2), "½ per step", "path", 13, "end", dx=-8, dy=-12, bold=True)
    ax.label(7.2, 14.6, "the error is squared at each step", "warn", 13, "start", bold=True)
    f.text(68, 20, "correct digits", "ink", 12.5, "start")
    f.text(580, 300, "steps", "ink", 12.5, "end")
    return f


@figure("ord-tangent")
def _():
    f = Fig(660, 300, "The curve of e to the x and the straight line 1 plus x, for x from minus 3 to 2.2. The two touch at the point 0, 1. Everywhere else the curve lies above the line: on the left the line goes down below zero while the curve flattens towards zero, and on the right the curve climbs away from the line.")
    ax = Axes(f, (60, 24, 540, 250), (-3.2, 2.4), (-2.6, 8.4), grid=(1, 2), ticks=(1, 2), xname="", yname="", tick_labels=False)
    for v in (-3, -2, -1, 1, 2):
        f.text(ax.X(v), ax.Y(0) + 15, show(v), "muted", 11)
    for v in (-2, 2, 4, 6, 8):
        f.text(ax.X(0) - 8, ax.Y(v), show(v), "muted", 11, "end")
    ax.plot(lambda x: 1 + x, "compare", 2.2, domain=(-3.2, 2.4))
    ax.plot(math.exp, "path", 3, domain=(-3.2, 2.13))
    ax.dot(0, 1, "warn")
    ax.label(0, 1, "they touch at (0, 1)", "warn", 13, "end", dx=-12, dy=-10, bold=True)
    ax.label(1.55, 6.6, "eˣ", "path", 14, "end", bold=True)
    ax.label(2.0, 2.3, "1 + x", "compare", 13, "start", bold=True)
    return f


def _tie(voters, p):
    """The logarithm to base 10 of the chance of a tie among this many voters, each saying yes with the chance p."""
    n = voters / 2
    return (math.lgamma(2 * n + 1) - 2 * math.lgamma(n + 1) + n * math.log(p * (1 - p))) / math.log(10)


@figure("ord-vote")
def _():
    f = Fig(660, 330, "The chance of a tie against the number of voters from 10 to ten million. Both scales multiply at each mark, the chance from 1 down to 10 to the minus 12. For the fair coin the chance is a straight falling line, from one quarter at 10 voters to 0.0008 at a million. For a coin with 50.1% the line bends away downward beyond a hundred thousand voters, for 50.5% beyond ten thousand, and for 51% beyond a thousand, and each of the three then plunges to the bottom of the chart.")
    ax = Axes(f, (76, 36, 500, 240), (1, 7.2), (0, 12.6), grid=(1, 3), ticks=(1, 3), xname="", yname="", tick_labels=False)
    for k in range(1, 8):
        f.text(ax.X(k), ax.y + ax.h + 14, {1: "10", 2: "100", 3: "1,000"}.get(k, _pow10(k)), "muted", 11)
    for k in (0, -3, -6, -9, -12):
        f.text(ax.x - 8, ax.Y(k + 12), _pow10(k), "muted", 11, "end")
    for p, colour in ((0.51, "warn"), (0.505, "active"), (0.501, "compare"), (0.5, "path")):
        ax.plot(lambda x, p=p: _tie(10 ** x, p) + 12, colour, 2.8 if p == 0.5 else 2.2, domain=(1, 7.2), samples=600)
    ax.label(7.15, 10.5, "the fair coin: a power law", "path", 13, "end", bold=True)
    ax.label(5.14, 0.9, "51%", "warn", 13, "start", bold=True)
    ax.label(5.66, 0.9, "50.5%", "active", 13, "start", bold=True)
    ax.label(6.74, 2.6, "50.1%", "compare", 13, "end", bold=True)
    f.text(84, 20, "chance of a tie", "ink", 12.5, "start")
    f.text(576, 310, "voters", "ink", 12.5, "end")
    return f


@figure("ord-tide")
def _():
    f = Fig(660, 330, "Two drawings of the Earth as a circle, with the Moon far to the right. In the upper drawing three arrows point towards the Moon: a long one from the side of the Earth that faces the Moon, a middle one from the centre and a short one from the far side. In the lower drawing the arrow at the centre is gone, and two short arrows are left that point away from the centre: one towards the Moon on the near side and one away from the Moon on the far side. A dashed oval around the Earth, stretched along the line to the Moon, shows the two bulges of water.")
    for cy, lower in ((88, False), (236, True)):
        cx, r = 200, 46
        f.circle(cx, cy, r, "ink", None, 1.8)
        f.circle(600, cy, 13, "muted", "muted", 1.2)
        f.text(600, cy + 32, "Moon", "ink", 12)
        f.line(cx + r + 150, cy, 580, cy, "muted", 1, dash=True)
        if not lower:
            f.dot(cx, cy, "ink", 3)
            f.line(cx - r, cy, cx - r + 32, cy, "path", 3, arrow=True)
            f.line(cx, cy, cx + 40, cy, "ink", 3, arrow=True)
            f.line(cx + r, cy, cx + r + 52, cy, "path", 3, arrow=True)
            f.text(cx - r - 8, cy - 14, "far side: weakest", "ink", 12, "end")
            f.text(cx + r + 64, cy - 12, "near side: strongest", "ink", 12, "start")
            f.text(cx, cy - r - 12, "the pull at three points", "ink", 13, bold=True)
        else:
            f.poly([(cx + 1.34 * r * math.cos(math.radians(a)), cy + 0.9 * r * math.sin(math.radians(a))) for a in range(0, 361, 6)], "path", None, 1.5, dash=True)
            f.dot(cx, cy, "ink", 3)
            f.line(cx - r, cy, cx - r - 30, cy, "warn", 3, arrow=True)
            f.line(cx + r, cy, cx + r + 32, cy, "warn", 3, arrow=True)
            f.text(cx, cy - r - 12, "what is left when the pull at the centre is taken away", "warn", 13, bold=True)
            f.text(cx, cy + r + 24, "two bulges, one on each side", "path", 12.5, bold=True)
    return f


# -- 8.7 continuity -----------------------------------------------------------


@figure("con-column")
def _():
    f = Fig(660, 340, "The graph of the tangent of x minus x, for x from 0 to 5.2. The curve leaves 0, climbs out of the top of the picture just before 1.57, comes back in from the bottom, rises slowly, crosses the axis at 4.49 and climbs out of the top again just before 4.71. Two dashed vertical lines mark the breaks at 1.57 and 4.71. Five dots mark the values at x = 1, 2, 3, 4 and 5: the first is just above the axis and the other four are below it.")
    ax = Axes(f, (64, 36, 540, 256), (0, 5.2), (-10, 6), grid=(1, 2), ticks=(1, 2), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (1, 2, 3, 4, 5), (-8, -4, 4), fmt=lambda v: str(int(v)).replace("-", "−"))
    f.text(ax.x + 8, 20, "tan x − x", "ink", 12.5, "start")
    f.text(ax.x + ax.w, ax.y + ax.h + 34, "x", "ink", 12.5, "end")
    for b, name in ((math.pi / 2, "break at π/2"), (3 * math.pi / 2, "break at 3π/2")):
        ax.seg(b, -10, b, 6, "warn", 1.5, dash=True)
    ax.label(math.pi / 2, 6, "break at π/2 = 1.5708", "warn", 12.5, "start", dx=8, dy=14, bold=True)
    ax.label(3 * math.pi / 2, -10, "break at 4.7124", "warn", 12.5, "end", dx=-8, dy=-8, bold=True)
    fn = lambda x: math.tan(x) - x  # noqa: E731
    ax.plot(fn, "path", 2.5, domain=(0, math.pi / 2 - 0.004), samples=600)
    ax.plot(fn, "path", 2.5, domain=(math.pi / 2 + 0.004, 3 * math.pi / 2 - 0.004), samples=900)
    ax.plot(fn, "path", 2.5, domain=(3 * math.pi / 2 + 0.004, 5.2), samples=400)
    for k in (1, 2, 3, 4, 5):
        ax.dot(k, fn(k), "ink")
    ax.dot(4.4934, 0, "done")
    ax.label(4.4934, 0, "the zero, 4.4934", "done", 12.5, "end", dx=-10, dy=-12, bold=True)
    ax.label(1, fn(1), "0.557", "ink", 12, "end", dx=-8, dy=-10)
    ax.label(2, fn(2), "−4.185", "ink", 12, "start", dx=9, dy=5)
    ax.label(3, fn(3), "−3.143", "ink", 12, "middle", dy=20)
    ax.label(4, fn(4), "−2.842", "ink", 12, "middle", dy=20)
    ax.label(5, fn(5), "−8.381", "ink", 12, "start", dx=8, dy=14)
    return f


@figure("con-breaks")
def _():
    f = Fig(660, 236, "Four small graphs, each with a dashed vertical line at a place a. First: a rising curve with a hollow dot on it at a, and a filled dot well above the hollow one. Second: a curve that ends in a hollow dot at a and goes on from a filled dot at a greater height. Third: a curve that climbs out of the top of the picture on the left of a and comes in from the bottom on the right. Fourth: a wave that swings up and down faster and faster as it nears a, between the same two heights.")
    names = ("a point out of place", "a jump", "an infinite break", "no rest")
    for i, name in enumerate(names):
        x0, y0, w, h = 16 + i * 161, 22, 146, 164
        _panel(f, x0, y0, w, h, name)
        cx = x0 + w / 2
        f.line(cx, y0 + 4, cx, y0 + h, "muted", 1, dash=True)
        f.text(cx - 5 if i == 2 else cx + 5, y0 + h - 7, "a", "ink", 12.5, "end" if i == 2 else "start")
        X = lambda t: x0 + 10 + t * (w - 20)  # noqa: E731  t from 0 to 1
        Y = lambda v: y0 + h - 24 - v * (h - 44)  # noqa: E731  v from 0 to 1
        if i == 0:
            pts = [(X(k / 60), Y(0.12 + 0.55 * (k / 60) ** 1.3)) for k in range(61)]
            f.poly(pts, "path", None, 3)
            hx, hy = pts[30]
            f.hollow(hx, hy, "path")
            f.dot(hx, Y(0.86), "path")
        elif i == 1:
            left = [(X(k / 60), Y(0.12 + 0.30 * (k / 30))) for k in range(31)]
            right = [(X(k / 60), Y(0.70 + 0.22 * ((k - 30) / 30))) for k in range(30, 61)]
            f.poly(left, "path", None, 3)
            f.poly(right, "path", None, 3)
            f.hollow(*left[-1], "path")
            f.dot(*right[0], "path")
        elif i == 2:
            left = [(X(0.5 - d), Y(0.45 + 0.03 / d)) for d in [0.5 - 0.005 * k for k in range(0, 90)] if 0.45 + 0.03 / d <= 1.06]
            right = [(X(0.5 + d), Y(0.45 - 0.03 / d)) for d in [0.5 - 0.005 * k for k in range(0, 90)] if 0.45 - 0.03 / d >= -0.1]
            f.poly(left, "path", None, 3)
            f.poly(right, "path", None, 3)
        else:
            for side in (-1, 1):
                pts = []
                for k in range(0, 1500):
                    arg = 2 + 50 * k / 1499
                    pts.append((X(0.5 + side / arg), Y(0.55 + 0.36 * side * math.sin(arg))))
                f.poly(pts, "path", None, 1.6)
    return f


@figure("con-ivt")
def _():
    f = Fig(660, 300, "Two graphs over the same interval from a to b, each with a dashed level line at height k between the value at a and the value at b. On the left an unbroken curve rises, falls and rises again, and three dots mark the places where it meets the level. On the right the curve rises to a hollow dot below the level, and goes on from a filled dot above the level: it never meets the level.")
    for i in range(2):
        x0, y0, w, h = 40 + i * 320, 30, 270, 210
        f.line(x0, y0 + h, x0 + w + 8, y0 + h, "ink", 1.5, arrow=True)
        f.line(x0, y0 + h, x0, y0 - 8, "ink", 1.5, arrow=True)
        X = lambda t: x0 + 30 + t * (w - 60)  # noqa: E731
        Y = lambda v: y0 + h - 20 - v * (h - 40)  # noqa: E731
        k = 0.5
        f.line(x0, Y(k), x0 + w, Y(k), "compare", 1.5, dash=True)
        f.text(x0 - 8, Y(k), "k", "compare", 13, "end", bold=True)
        for t, name in ((0, "a"), (1, "b")):
            f.line(X(t), y0 + h - 4, X(t), y0 + h + 4, "ink", 1.2)
            f.text(X(t), y0 + h + 18, name, "ink", 13)
        if i == 0:
            fn = lambda t: 0.12 + 0.76 * t + 0.33 * math.sin(2 * math.pi * 1.5 * t) * (1 - 0.15 * t)  # noqa: E731
            pts = [(X(j / 200), Y(fn(j / 200))) for j in range(201)]
            f.poly(pts, "path", None, 3)
            f.dot(*pts[0], "path")
            f.dot(*pts[-1], "path")
            prev = fn(0) - k
            for j in range(1, 2001):
                cur = fn(j / 2000) - k
                if prev * cur < 0:
                    f.dot(X(j / 2000), Y(k), "done")
                prev = cur
            f.text(x0 + w / 2, y0 + h + 44, "continuous: every level between is met", "done", 12.5, bold=True)
            f.text(X(0) - 8, Y(fn(0)) + 4, "f(a)", "ink", 12, "end")
            f.text(X(1) + 8, Y(fn(1)) + 4, "f(b)", "ink", 12, "start")
        else:
            left = [(X(j / 200), Y(0.12 + 0.50 * (j / 200) ** 0.8 * 0.55 / 0.574)) for j in range(0, 111)]
            right = [(X(j / 200), Y(0.66 + 0.22 * ((j - 110) / 90))) for j in range(110, 201)]
            f.poly(left, "path", None, 3)
            f.poly(right, "path", None, 3)
            f.dot(*left[0], "path")
            f.dot(*right[-1], "path")
            f.hollow(*left[-1], "warn")
            f.dot(*right[0], "warn")
            f.text(x0 + w / 2, y0 + h + 44, "one jump: the level is skipped", "warn", 12.5, bold=True)
            f.text(X(0) - 8, Y(0.12) + 4, "f(a)", "ink", 12, "end")
            f.text(X(1) + 8, Y(0.88) + 4, "f(b)", "ink", 12, "start")
    return f


def _equator_temp(x):
    r = math.radians(x)
    return 26.5 + 1.5 * math.sin(r - 1.45) + 0.9 * math.sin(2 * r + 1.1) + 0.6 * math.sin(3 * r - 4.35)


@figure("con-equator")
def _():
    f = Fig(660, 400, "Two charts over the position along the equator, from 0 to 360 degrees. The upper chart shows a temperature that wanders between about 24 and 29 degrees and returns at 360 to the value it had at 0. The lower chart shows the difference between the temperature at each place and at the place opposite. It starts below zero, crosses the axis at a marked dot before 180, and its part from 180 to 360 is the part from 0 to 180 turned upside down. Dashed lines join the dot to two dots at equal height on the upper curve, half a turn apart.")
    top = Axes(f, (64, 34, 540, 130), (0, 360), (23, 30), grid=(45, 1), ticks=(45, 1), xname="", yname="", tick_labels=False)
    _edge_labels(top, (), (24, 26, 28), fmt=lambda v: str(int(v)))
    f.text(top.x + 8, 20, "temperature T(x), °C", "ink", 12.5, "start")
    top.plot(_equator_temp, "path", 2.5, samples=360)
    g = lambda x: _equator_temp(x) - _equator_temp(x + 180)  # noqa: E731
    bot = Axes(f, (64, 216, 540, 140), (0, 360), (-4, 4), grid=(45, 1), ticks=(45, 1), xname="", yname="", tick_labels=False)
    for v in (-2, 2):
        f.text(bot.x - 8, bot.Y(v), str(v).replace("-", "−"), "muted", 11, "end")
    for v in (0, 90, 180, 270, 360):
        f.text(bot.X(v), bot.y + bot.h + 14, f"{v}°", "muted", 11)
    f.text(bot.x + 8, 202, "difference g(x) = T(x) − T(x + 180°)", "ink", 12.5, "start")
    bot.plot(g, "compare", 2.5, samples=360)
    zeros = []
    prev = g(0)
    for k in range(1, 1801):
        cur = g(k / 10)
        if prev * cur < 0:
            zeros.append(k / 10 - 0.05)
        prev = cur
    c = zeros[0]
    bot.dot(c, 0, "done")
    bot.label(c, 0, "g(c) = 0", "done", 12.5, "start", dx=10, dy=17, bold=True)
    for xx in (c, c + 180):
        top.dot(xx, _equator_temp(xx), "done")
        f.line(top.X(xx), top.Y(_equator_temp(xx)), top.X(xx), top.y + top.h, "done", 1, dash=True)
    f.line(top.X(c), top.Y(_equator_temp(c)), top.X(c + 180), top.Y(_equator_temp(c)), "done", 1, dash=True)
    f.text(top.x + top.w, 20, "the two dots: equally warm, half a turn apart", "done", 12.5, "end", bold=True)
    f.line(bot.X(c), bot.Y(0), bot.X(c), top.y + top.h, "done", 1, dash=True)
    f.text(bot.x + bot.w, bot.y + bot.h + 34, "place along the equator", "ink", 12.5, "end")
    return f


@figure("con-window")
def _():
    f = Fig(660, 310, "Two graphs with a shaded horizontal band around the height f(a) and a shaded vertical window around the place a. On the left an unbroken curve passes through the point over a, and the piece of the curve over the window lies wholly inside the band. On the right the curve arrives at a filled dot at a and continues from a hollow dot that lies above the band. Three windows of different widths are marked below the axis, and over each of them the right-hand piece of the curve lies outside the band.")
    for i in range(2):
        x0, y0, w, h = 44 + i * 320, 30, 266, 206
        f.line(x0, y0 + h, x0 + w + 8, y0 + h, "ink", 1.5, arrow=True)
        f.line(x0, y0 + h, x0, y0 - 8, "ink", 1.5, arrow=True)
        X = lambda t: x0 + t * w  # noqa: E731
        Y = lambda v: y0 + h - v * h  # noqa: E731
        a = 0.5
        if i == 0:
            fn = lambda t: 0.16 + 0.72 * t ** 1.5  # noqa: E731
            fa = fn(a)
            band = 0.10
            # the window whose image stays inside the band
            lo = ((fa - band - 0.16) / 0.72) ** (1 / 1.5)
            hi = ((fa + band - 0.16) / 0.72) ** (1 / 1.5)
            half = min(a - lo, hi - a) * 0.9
            f.rect(X(0), Y(fa + band), w, Y(fa - band) - Y(fa + band), "compare", "compare", 0)
            f.rect(X(a - half), Y(1), X(a + half) - X(a - half), h, "done", "done", 0)
            f.poly([(X(j / 100), Y(fn(j / 100))) for j in range(4, 101)], "path", None, 3)
            f.dot(X(a), Y(fa), "ink")
            f.text(X(a), y0 + h + 18, "a", "ink", 13)
            f.text(x0 - 8, Y(fa) + 4, "f(a)", "ink", 12, "end")
            f.text(X(0.02), Y(fa + band) - 6, "the band", "compare", 12.5, "start", bold=True)
            f.text(X(a), y0 + h + 40, "a window that answers it", "done", 12.5, bold=True)
            f.line(X(a - half), y0 + h + 26, X(a + half), y0 + h + 26, "done", 3)
        else:
            left = lambda t: 0.20 + 0.36 * t  # noqa: E731
            right = lambda t: 0.66 + 0.30 * (t - 0.5)  # noqa: E731
            fa = left(a)
            band = 0.13
            f.rect(X(0), Y(fa + band), w, Y(fa - band) - Y(fa + band), "compare", "compare", 0)
            f.poly([(X(j / 100), Y(left(j / 100))) for j in range(4, 51)], "path", None, 3)
            f.poly([(X(j / 100), Y(right(j / 100))) for j in range(50, 101)], "path", None, 3)
            f.dot(X(a), Y(fa), "ink")
            f.hollow(X(a), Y(right(a)), "warn")
            f.text(X(a), y0 + h + 18, "a", "ink", 13)
            f.text(x0 - 8, Y(fa) + 4, "f(a)", "ink", 12, "end")
            for n, half in enumerate((0.30, 0.16, 0.06)):
                yy = y0 + h + 28 + n * 7
                f.line(X(a - half), yy, X(a + half), yy, "warn", 3)
            f.text(X(a), y0 + h + 62, "every window reaches points outside the band", "warn", 12.5, bold=True)
            f.text(X(0.98), Y(right(1)) - 12, "outside", "warn", 12.5, "end", bold=True)
            f.text(X(0.02), Y(fa + band) - 6, "the band", "compare", 12.5, "start", bold=True)
    return f


@figure("con-gravity")
def _():
    f = Fig(660, 330, "The pull on one kilogram against the distance from the centre of a planet, from 0 to 3 radii. Beyond one radius a single curve falls from 9.81 at the surface to about 1.1 at three radii. Inside the planet there are three curves. The solid ball gives a straight line from 0 at the centre to 9.81 at the surface, where it meets the outer curve in a kink. The hollow shell gives 0 all the way to the surface, with a hollow dot at 0 and a filled dot at 9.81 there. The single point gives the outer curve continued inwards, which climbs out of the top of the picture near 0.7 radii.")
    g0 = 9.81
    ax = Axes(f, (70, 36, 530, 240), (0, 3.05), (0, 21), grid=(0.5, 3), ticks=(0.5, 3), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (1, 2, 3), (3, 6, 9, 12, 15, 18), fmt=lambda v: str(int(v)))
    f.text(ax.x + 8, 20, "pull on one kilogram, N/kg", "ink", 12.5, "start")
    f.text(ax.x + ax.w, ax.y + ax.h + 34, "distance from the centre, in radii of the planet", "ink", 12.5, "end")
    ax.seg(1, 0, 1, 21, "muted", 1.2, dash=True)
    ax.label(1, 21, "surface", "ink", 12, "start", dx=6, dy=14)
    ax.plot(lambda r: g0 / (r * r), "ink", 2.5, domain=(1, 3.05))
    ax.plot(lambda r: g0 / (r * r), "warn", 2.5, domain=(0.5, 1), dash=True)
    ax.seg(0, 0, 1, g0, "path", 2.8)
    ax.seg(0, 0, 1, 0, "compare", 4)
    f.hollow(ax.X(1), ax.Y(0), "compare")
    ax.dot(1, g0, "ink")
    ax.label(0.42, 6.6, "solid ball: a kink", "path", 12.5, "start", dx=-58, dy=-22, bold=True)
    ax.label(0.5, 0, "hollow shell: a jump", "compare", 12.5, "middle", dy=-9, bold=True)
    ax.label(0.05, 18.6, "single point:", "warn", 12.5, "start", bold=True)
    ax.label(0.05, 18.6, "an infinite break", "warn", 12.5, "start", dy=16, bold=True)
    ax.label(2.0, g0 / 4, "outside, all three agree", "ink", 12.5, "start", dx=6, dy=-10)
    ax.label(1, g0, "9.81", "ink", 12, "start", dx=9, dy=-6)
    return f


@figure("con-wien")
def _():
    f = Fig(660, 310, "The graph of g(x) = x minus 5 plus 5 times e to the minus x, for x from 0 to 6. The curve starts on the axis at x = 0, dips to its lowest point, about minus 2.39 near x = 1.6, and rises again. It crosses the axis between 4 and 5, at a dot marked 4.9651, and is at 1 when x is 6. A hollow ring marks the zero at 0. Five small dots mark the values at x = 1, 2, 3, 4 and 5.")
    ax = Axes(f, (64, 36, 540, 226), (0, 6.2), (-3, 1.5), grid=(1, 0.5), ticks=(1, 0.5), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (1, 2, 3, 4, 5, 6), (-3, -2, -1, 1), fmt=lambda v: str(int(v)).replace("-", "−"))
    f.text(ax.x + 8, 20, "g(x) = x − 5 + 5e⁻ˣ", "ink", 12.5, "start")
    f.text(ax.x + ax.w, ax.y + ax.h + 34, "x", "ink", 12.5, "end")
    g = lambda x: x - 5 + 5 * math.exp(-x)  # noqa: E731
    ax.plot(g, "path", 2.8, domain=(0, 6.2))
    for k in (1, 2, 3, 4, 5):
        f.dot(ax.X(k), ax.Y(g(k)), "ink", 3.2)
    f.hollow(ax.X(0), ax.Y(0), "warn")
    ax.label(0, 0, "x = 0: a zero, and no wavelength", "warn", 12.5, "start", dx=12, dy=-12, bold=True)
    ax.dot(4.9651, 0, "done")
    ax.label(4.9651, 0, "x = 4.9651", "done", 12.5, "end", dx=-8, dy=-12, bold=True)
    ax.label(1.609, g(1.609), "lowest point, near 1.61", "ink", 12, "middle", dy=20)
    ax.label(4, g(4), "−0.908", "ink", 12, "end", dx=-8, dy=-6)
    ax.label(5, g(5), "0.034", "ink", 12, "start", dx=8, dy=16)
    return f


@figure("con-brewery")
def _():
    f = Fig(660, 330, "The monthly profit of a brewery against the litres sold, from 3,000 to 7,000. A straight line rises from minus 4,500 at 3,000 litres to a hollow dot at minus 1,500 at 5,000 litres. From a filled dot at 500 at 5,000 litres a second straight line with the same steepness rises to 3,500 at 7,000 litres. Each line is continued as a thin dashed line to the axis: the first would reach it at 6,000 litres, the second at 4,667 litres. A vertical dashed line at 5,000 litres joins the two dots across the axis.")
    ax = Axes(f, (84, 36, 516, 240), (3000, 7000), (-5000, 4000), grid=(500, 1000), ticks=(500, 1000), xname="", yname="", tick_labels=False)
    for v in (3000, 4000, 5000, 6000, 7000):
        f.text(ax.X(v), ax.y + ax.h + 14, f"{v:,}", "muted", 11)
    for v in (-4000, -2000, 2000, 4000):
        f.text(ax.x - 8, ax.Y(v), f"{v:,}".replace("-", "−"), "muted", 11, "end")
    f.text(ax.x + 8, 20, "profit in a month", "ink", 12.5, "start")
    f.text(ax.x + ax.w, ax.y + ax.h + 34, "litres sold in a month", "ink", 12.5, "end")
    p1 = lambda q: 1.5 * q - 9000  # noqa: E731
    p2 = lambda q: 1.5 * q - 7000  # noqa: E731
    ax.seg(5000, p1(5000), 6000, 0, "muted", 1.3, dash=True)
    ax.seg(4666.7, 0, 5000, p2(5000), "muted", 1.3, dash=True)
    ax.seg(5000, p1(5000), 5000, p2(5000), "warn", 1.5, dash=True)
    ax.seg(3000, p1(3000), 5000, p1(5000), "path", 3)
    ax.seg(5000, p2(5000), 7000, p2(7000), "path", 3)
    f.hollow(ax.X(5000), ax.Y(p1(5000)), "path")
    ax.dot(5000, p2(5000), "path")
    f.hollow(ax.X(6000), ax.Y(0), "muted", 3.5)
    f.hollow(ax.X(4666.7), ax.Y(0), "muted", 3.5)
    ax.label(5000, p1(5000), "−1,500", "path", 12.5, "start", dx=10, dy=12, bold=True)
    ax.label(5000, p2(5000), "500", "path", 12.5, "end", dx=-10, dy=-8, bold=True)
    ax.label(6000, 0, "aimed at 6,000", "ink", 12, "start", dx=4, dy=18)
    ax.label(4666.7, 0, "aimed at 4,667", "ink", 12, "end", dx=-4, dy=-10)
    ax.label(5000, 4000, "the rebate starts", "warn", 12.5, "start", dx=8, dy=14, bold=True)
    ax.seg(5000, p2(5000), 5000, 4000, "warn", 1, dash=True)
    return f


@figure("con-melt")
def _():
    f = Fig(660, 300, "Two charts for one kilogram of ice that is heated. On the left the heat that has gone in, in kilojoules, against the temperature from minus 20 to 40 degrees: a line rises gently from 0 to a hollow dot at 42 at 0 degrees, and a second line starts at a hollow dot at 376 at 0 degrees and rises to 544 at 40 degrees. On the right the temperature against the heat from 0 to 500 kilojoules: a line rises from minus 20 to 0 degrees at 42 kilojoules, runs flat at 0 degrees until 376 kilojoules and then rises to about 30 degrees at 500.")
    # Both charts use "degrees above minus 20", so that the axes run along the edges and not through the graphs.
    a1 = Axes(f, (62, 40, 240, 200), (0, 60), (0, 560), grid=(10, 100), ticks=(10, 100), xname="", yname="", tick_labels=False)
    for v in (-20, 0, 20, 40):
        f.text(a1.X(v + 20), a1.y + a1.h + 14, str(v).replace("-", "−"), "muted", 11)
    for v in (100, 200, 300, 400, 500):
        f.text(a1.x - 6, a1.Y(v), str(v), "muted", 11, "end")
    f.text(a1.x + a1.w / 2, a1.y + a1.h + 36, "temperature, °C", "ink", 12.5)
    f.text(a1.x - 30, 22, "heat that has gone in, kJ", "ink", 12.5, "start")
    a1.seg(0, 0, 20, 42, "path", 3)
    a1.seg(20, 376, 60, 376 + 4.19 * 40, "path", 3)
    a1.seg(20, 42, 20, 376, "warn", 1.5, dash=True)
    f.hollow(a1.X(20), a1.Y(42), "path")
    f.hollow(a1.X(20), a1.Y(376), "path")
    a1.label(20, 42, "42", "path", 12.5, "start", dx=9, dy=5, bold=True)
    a1.label(20, 376, "376", "path", 12.5, "end", dx=-9, dy=-4, bold=True)
    a1.label(20, 209, "a jump of 334", "warn", 12.5, "start", dx=8, bold=True)
    a2 = Axes(f, (386, 40, 240, 200), (0, 500), (0, 60), grid=(100, 10), ticks=(100, 10), xname="", yname="", tick_labels=False)
    for v in (100, 200, 300, 400, 500):
        f.text(a2.X(v), a2.y + a2.h + 14, str(v), "muted", 11)
    for v in (-20, 0, 20, 40):
        f.text(a2.x - 6, a2.Y(v + 20), str(v).replace("-", "−"), "muted", 11, "end")
    f.text(a2.x + a2.w / 2, a2.y + a2.h + 36, "heat that has gone in, kJ", "ink", 12.5)
    f.text(a2.x - 30, 22, "temperature, °C", "ink", 12.5, "start")
    a2.seg(0, 0, 42, 20, "compare", 3)
    a2.seg(42, 20, 376, 20, "compare", 3)
    a2.seg(376, 20, 500, 20 + (500 - 376) / 4.19, "compare", 3)
    a2.dot(42, 20, "compare")
    a2.dot(376, 20, "compare")
    a2.label(209, 20, "flat while the ice melts", "compare", 12.5, "middle", dy=-12, bold=True)
    return f


@figure("con-loss")
def _():
    f = Fig(660, 300, "Two charts of a loss against the setting theta, from minus 1 to 1. On the left the Earth-Mover distance: a V-shaped graph, two straight lines that fall from 1 at both ends to 0 at theta = 0. On the right the Jensen-Shannon divergence: a level line at 0.693 over the whole range, with a hollow dot on it at theta = 0, and a single filled dot at height 0 at theta = 0.")
    for i, (name, colour) in enumerate((("Earth-Mover distance: the absolute value of θ", "done"), ("Jensen-Shannon divergence", "warn"))):
        ax = Axes(f, (52 + i * 322, 40, 254, 190), (-1, 1), (0, 1.1), grid=(0.5, 0.25), ticks=(0.5, 0.25), xname="", yname="", tick_labels=False)
        for v in (-1, -0.5, 0.5, 1):
            f.text(ax.X(v), ax.y + ax.h + 14, str(v).replace("-", "−"), "muted", 11)
        f.text(ax.X(0), ax.y + ax.h + 14, "0", "muted", 11)
        for v in (0.5, 1):
            f.text(ax.x - 6, ax.Y(v), str(v), "muted", 11, "end")
        f.text(ax.x + ax.w / 2, ax.y + ax.h + 36, "setting θ", "ink", 12.5)
        f.text(ax.x + ax.w / 2, 22, name, colour, 12.5, bold=True)
        if i == 0:
            ax.seg(-1, 1, 0, 0, colour, 3)
            ax.seg(0, 0, 1, 1, colour, 3)
            ax.dot(0, 0, colour)
        else:
            ln2 = math.log(2)
            ax.seg(-1, ln2, 1, ln2, colour, 3)
            f.hollow(ax.X(0), ax.Y(ln2), colour)
            ax.dot(0, 0, colour)
            ax.label(-0.95, ln2, "ln 2 = 0.693", colour, 12.5, "start", dy=-10, bold=True)
            ax.label(0, 0, "0 at the goal only", colour, 12.5, "start", dx=10, dy=-10, bold=True)
    return f


# -- 8.8 the exact definition -------------------------------------------------


def _balance(t):
    return 200 + 30 * math.exp(-2 * t) * math.cos(15 * t)


@figure("eps-balance")
def _():
    f = Fig(660, 340, "The reading of a balance against time, for the first three seconds. The curve starts at 230 grams, swings down to 180 and up to 213 and then swings around 200 with smaller and smaller swings, between two dashed curves that close in on 200 from above and below. A dot at the top of the first upward swing, at 0.42 seconds and 212.95 grams, marks where the balance beeps. A shaded band runs from 199 to 201 grams. A dashed vertical line at 1.70 seconds marks the time from which the curve stays inside the band.")
    ax = Axes(f, (70, 36, 530, 250), (0, 3.05), (176, 234), grid=(0.5, 10), ticks=(0.5, 10), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (0.5, 1, 1.5, 2, 2.5, 3), (180, 190, 200, 210, 220, 230))
    f.text(ax.x + 8, 20, "reading in grams", "ink", 12.5, "start")
    f.text(ax.x + ax.w, ax.y + ax.h + 34, "seconds after the weight comes down", "ink", 12.5, "end")
    ax.area([(0, 199), (3.05, 199), (3.05, 201), (0, 201)], "compare")
    for sign in (1, -1):
        ax.plot(lambda t: 200 + sign * 30 * math.exp(-2 * t), "muted", 1.2, dash=True)
    ax.plot(_balance, "path", 2.5, samples=900)
    ax.seg(1.70, 176, 1.70, 234, "done", 1.5, dash=True)
    ax.label(1.70, 234, "inside the band for good from 1.70 s", "done", 12.5, "start", dx=8, dy=14, bold=True)
    ax.dot(0.42, 212.95, "warn")
    ax.label(0.42, 212.95, "beeps here: 212.95 g", "warn", 12.5, "start", dx=10, dy=-10, bold=True)
    ax.label(3.0, 201, "200 ± 1", "compare", 12.5, "end", dy=-8, bold=True)
    return f


@figure("eps-three")
def _():
    f = Fig(660, 250, "Three small charts of sequences as dots. First: the terms one over n fall from 1 towards a dashed line at 0, and a second dashed line lies lower, at minus 1. Second: the terms jump between 1 and minus 1, and a dashed line lies at 1. Third: the terms 2, 0.5, 0.67, 0.25, 0.4 and so on zigzag down towards a dashed line at 0, every second step going up again.")
    names = ("closer and closer to −1", "as close to 1 as you like", "not closer at every step")
    for i, name in enumerate(names):
        box = (40 + i * 212, 26, 176, 170)
        yr = ((-1.4, 1.3), (-1.5, 1.5), (-0.5, 2.2))[i]
        ax = Axes(f, box, (0, 13), yr, grid=0, ticks=0, xname="", yname="", tick_labels=False)
        f.text(box[0] + box[2] / 2, box[1] + box[3] + 22, name, "ink", 12.5)
        if i == 0:
            pts = [(n, 1 / n) for n in range(1, 13)]
            ax.seg(0, -1, 13, -1, "warn", 1.3, dash=True)
            ax.label(12.8, -1, "−1", "warn", 12, "end", dy=-7)
            ax.label(12.8, 0, "limit 0", "done", 12, "end", dy=16)
        elif i == 1:
            pts = [(n, (-1) ** (n + 1)) for n in range(1, 13)]
            ax.seg(0, 1, 13, 1, "warn", 1.3, dash=True)
            ax.label(12.8, 1, "1", "warn", 12, "end", dy=-8)
            ax.label(12.8, -1, "−1", "ink", 12, "end", dy=17)
        else:
            pts = [(n, (2 if n % 2 else 1) / n) for n in range(1, 13)]
            ax.label(12.8, 0, "limit 0", "done", 12, "end", dy=16)
            ax.label(1, 2, "2", "ink", 12, "start", dx=8, dy=4)
        _dots(ax, pts, "path")
    return f


def _rule_seq(n):
    return (3 * n + 1) / (n + 2)


@figure("eps-rule")
def _():
    f = Fig(660, 320, "The terms of the sequence 3 n plus 1 over n plus 2 as dots, for n from 1 to 20. They rise from 1.33 towards a dashed line at 3. A wide shaded band runs from 2.25 to 3.75 and a narrower, darker one from 2.65 to 3.35. A dashed vertical line at n = 5 marks the first term inside the wide band, and one at n = 13 the first term inside the narrow band. All later terms stay inside.")
    ax = Axes(f, (64, 30, 540, 240), (0, 21), (1, 4), grid=(5, 0.5), ticks=(5, 0.5), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (5, 10, 15, 20), (1.5, 2, 2.5, 3, 3.5), fmt=lambda v: str(v).rstrip("0").rstrip(".") if isinstance(v, float) else str(v))
    f.text(ax.x + ax.w, ax.y + ax.h + 34, "index n", "ink", 12.5, "end")
    ax.area([(0, 2.25), (21, 2.25), (21, 3.75), (0, 3.75)], "compare")
    ax.area([(0, 2.65), (21, 2.65), (21, 3.35), (0, 3.35)], "done")
    ax.seg(0, 3, 21, 3, "ink", 1.2, dash=True)
    ax.label(0.3, 3, "L = 3", "ink", 12.5, "start", dy=-7)
    for n, name, colour in ((5, "ε = 0.75: N = 5", "compare"), (13, "ε = 0.35: N = 13", "done")):
        ax.seg(n, 1, n, 4, colour, 1.6, dash=True)
        ax.label(n, 1.32, name, colour, 12.5, "start", dx=7, bold=True)
    _dots(ax, [(n, _rule_seq(n)) for n in range(1, 21)], "path", line=False)
    ax.label(20.8, 3.75, "band of 0.75", "compare", 12, "end", dy=-6, bold=True)
    ax.label(20.8, 3.35, "band of 0.35", "done", 12, "end", dy=-6, bold=True)
    return f


@figure("eps-window")
def _():
    f = Fig(660, 320, "Two copies of the same rising curve with a hollow dot at the place a and the height L. On the left a shaded horizontal band of half-height epsilon lies around L and a shaded vertical window of half-width delta around a, and the piece of the curve over the window lies inside the band. On the right the band is narrower. The old window is drawn with dashed edges, and the curve leaves the band inside it. A narrower shaded window keeps the curve inside the band.")
    for i in range(2):
        x0, y0, w, h = 56 + i * 316, 28, 256, 212
        f.line(x0, y0 + h, x0 + w + 8, y0 + h, "ink", 1.5, arrow=True)
        f.line(x0, y0 + h, x0, y0 - 8, "ink", 1.5, arrow=True)
        X = lambda t: x0 + t * w  # noqa: E731
        Y = lambda v: y0 + h - v * h  # noqa: E731
        fn = lambda t: 0.14 + 0.74 * t**1.6  # noqa: E731
        inv = lambda v: ((v - 0.14) / 0.74) ** (1 / 1.6)  # noqa: E731
        a = 0.55
        big_l = fn(a)
        eps = 0.16 if i == 0 else 0.07
        delta = min(a - inv(big_l - eps), inv(big_l + eps) - a) * 0.92
        f.rect(X(0), Y(big_l + eps), w, Y(big_l - eps) - Y(big_l + eps), "compare", "compare", 0)
        f.rect(X(a - delta), Y(1), X(a + delta) - X(a - delta), h, "done", "done", 0)
        if i == 1:
            old = min(a - inv(big_l - 0.16), inv(big_l + 0.16) - a) * 0.92
            for xx in (a - old, a + old):
                f.line(X(xx), Y(1), X(xx), Y(0), "muted", 1.3, dash=True)
            f.text(X(a + old) + 4, Y(0.96), "old window", "muted", 12, "start")
        f.poly([(X(j / 100), Y(fn(j / 100))) for j in range(3, 101)], "path", None, 3)
        f.hollow(X(a), Y(big_l), "path")
        f.text(X(a), y0 + h + 18, "a", "ink", 13)
        f.text(x0 - 8, Y(big_l) + 4, "L", "ink", 13, "end")
        # ε on the left edge, δ under the axis
        f.line(x0 + 10, Y(big_l), x0 + 10, Y(big_l + eps), "compare", 2)
        f.text(x0 + 16, (Y(big_l) + Y(big_l + eps)) / 2 + 4, "ε", "compare", 14, "start", bold=True)
        f.line(X(a), y0 + h + 30, X(a + delta), y0 + h + 30, "done", 3)
        f.text(X(a + delta) + 6, y0 + h + 34, "δ", "done", 14, "start", bold=True)
        f.text(x0 + w / 2, y0 + h + 60, ("the window answers the band", "a narrower band needs a narrower window")[i], "ink", 12.5)
    return f


@figure("eps-square")
def _():
    f = Fig(660, 330, "The graph of x squared close to x = 3, for x from 2.85 to 3.15. A shaded horizontal band runs from the height 8.5 to 9.5. The curve enters the band at x = 2.9155 and leaves it at x = 3.0822, and two dashed vertical lines mark these places. A darker window from 2.9178 to 3.0822, which reaches equally far to both sides of 3, lies between them. Labels give the room on the left as 0.0845 and on the right as 0.0822.")
    ax = Axes(f, (70, 34, 530, 240), (2.85, 3.15), (8.0, 10.0), grid=(0.05, 0.5), ticks=(0.05, 0.5), xname="", yname="", tick_labels=False)
    for v in (2.9, 3.0, 3.1):
        f.text(ax.X(v), ax.y + ax.h + 14, f"{v:.1f}", "muted", 11)
    for v in (8.5, 9, 9.5):
        f.text(ax.x - 8, ax.Y(v), show(v), "muted", 11, "end")
    f.text(ax.x + 8, 20, "x²", "ink", 12.5, "start")
    f.text(ax.x + ax.w, ax.y + ax.h + 34, "x", "ink", 12.5, "end")
    lo, hi = math.sqrt(8.5), math.sqrt(9.5)
    d = hi - 3
    ax.area([(2.85, 8.5), (3.15, 8.5), (3.15, 9.5), (2.85, 9.5)], "compare")
    ax.area([(3 - d, 8.0), (3 + d, 8.0), (3 + d, 10.0), (3 - d, 10.0)], "done")
    ax.seg(lo, 8.0, lo, 10.0, "ink", 1.2, dash=True)
    ax.seg(hi, 8.0, hi, 10.0, "ink", 1.2, dash=True)
    ax.plot(lambda x: x * x, "path", 3)
    ax.dot(3, 9, "ink")
    ax.label(lo, 9.86, "2.9155", "ink", 12, "end", dx=-6)
    ax.label(hi, 9.86, "3.0822", "ink", 12, "start", dx=6)
    ax.label((lo + 3) / 2, 8.22, "room 0.0845", "ink", 12.5, "middle", bold=True)
    ax.label((hi + 3) / 2, 8.22, "room 0.0822", "done", 12.5, "middle", bold=True)
    ax.label(2.86, 9.5, "band: 9 ± 0.5", "compare", 12.5, "start", dy=-7, bold=True)
    return f


@figure("eps-fail")
def _():
    f = Fig(660, 250, "Three copies of the graph of a switch: the value 0 to the left of the place 0, with a hollow dot at its end, and the value 1 from 0 on, starting with a filled dot. In each copy a shaded horizontal band of the same height is drawn around another candidate for the limit: around 1 in the first, around one half in the second and around 0 in the third. In the first the left half of the graph lies outside the band, in the third the right half, and in the second both halves.")
    for i, cand in enumerate((1, 0.5, 0)):
        box = (44 + i * 210, 30, 170, 150)
        ax = Axes(f, box, (-1, 1), (-0.6, 1.6), grid=0, ticks=0, xname="", yname="", tick_labels=False)
        ax.area([(-1, cand - 0.4), (1, cand - 0.4), (1, cand + 0.4), (-1, cand + 0.4)], "compare")
        ax.seg(-1, 0, 0, 0, "path", 3)
        ax.seg(0, 1, 1, 1, "path", 3)
        f.hollow(ax.X(0), ax.Y(0), "path")
        ax.dot(0, 1, "path")
        f.text(box[0] + box[2] / 2, box[1] + box[3] + 22, f"candidate {show(cand)}", "ink", 12.5)
        outside = ("the left half is outside", "both halves are outside", "the right half is outside")[i]
        f.text(box[0] + box[2] / 2, box[1] + box[3] + 42, outside, "warn", 12.5, bold=True)
    return f


@figure("eps-uniform")
def _():
    f = Fig(660, 340, "The graph of x squared for x from 0 to 4.5. Two shaded horizontal bands of the same height, 3 units, are drawn: one around the height 1 and one around the height 16. Under the first, a wide shaded window around x = 1 reaches from 0.42 to 1.58. Under the second, a narrow window around x = 4 reaches from 3.82 to 4.18. Labels give the half-widths 0.58 and 0.18.")
    ax = Axes(f, (64, 30, 540, 256), (0, 4.6), (0, 21), grid=(1, 4), ticks=(1, 4), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (1, 2, 3, 4), (4, 8, 12, 16, 20), fmt=lambda v: str(int(v)))
    f.text(ax.x + 8, 18, "x²", "ink", 12.5, "start")
    f.text(ax.x + ax.w, ax.y + ax.h + 34, "x", "ink", 12.5, "end")
    eps = 1.5
    for a in (1, 4):
        d = math.sqrt(a * a + eps) - a
        ax.area([(0, max(0, a * a - eps)), (a + d, max(0, a * a - eps)), (a + d, a * a + eps), (0, a * a + eps)], "compare")
        ax.area([(a - d, 0), (a + d, 0), (a + d, a * a + eps), (a - d, a * a + eps)], "done")
        ax.label(a, 0, f"δ = {d:.2f}", "done", 12.5, "middle", dy=32, bold=True)
    ax.plot(lambda x: x * x, "path", 3)
    ax.dot(1, 1, "ink")
    ax.dot(4, 16, "ink")
    ax.label(0.1, 17.5, "band: 16 ± 1.5", "compare", 12.5, "start", dy=-7, bold=True)
    ax.label(1.75, 2.5, "band: 1 ± 1.5", "compare", 12.5, "start", dy=4, bold=True)
    return f


@figure("eps-camera")
def _():
    f = Fig(660, 330, "The computed speed, 7200 divided by the time, against the measured time from 70.5 to 73.5 seconds. The curve falls from 102.1 to 98.0 and passes through 100 at 72 seconds. A shaded band runs from 99 to 101. The curve is inside the band between 71.287 and 72.727 seconds, marked by dashed vertical lines. A darker window from 71.287 to 72.713, equally far to both sides of 72, is shaded. Labels give the room on the left as 0.713 seconds and on the right as 0.727 seconds.")
    ax = Axes(f, (70, 34, 530, 240), (70.5, 73.5), (97.5, 102.5), grid=(0.5, 1), ticks=(0.5, 1), xname="", yname="", tick_labels=False)
    for v in (71, 72, 73):
        f.text(ax.X(v), ax.y + ax.h + 14, str(v), "muted", 11)
    for v in (98, 99, 100, 101, 102):
        f.text(ax.x - 8, ax.Y(v), str(v), "muted", 11, "end")
    f.text(ax.x + 8, 20, "computed speed, km/h", "ink", 12.5, "start")
    f.text(ax.x + ax.w, ax.y + ax.h + 34, "measured time, seconds", "ink", 12.5, "end")
    lo, hi = 7200 / 101, 7200 / 99
    d = 72 - lo
    ax.area([(70.5, 99), (73.5, 99), (73.5, 101), (70.5, 101)], "compare")
    ax.area([(72 - d, 97.5), (72 + d, 97.5), (72 + d, 102.5), (72 - d, 102.5)], "done")
    ax.seg(lo, 97.5, lo, 102.5, "ink", 1.2, dash=True)
    ax.seg(hi, 97.5, hi, 102.5, "ink", 1.2, dash=True)
    ax.plot(lambda t: 7200 / t, "path", 3)
    ax.dot(72, 100, "ink")
    ax.label((lo + 72) / 2, 97.95, "room 0.713 s", "done", 12.5, "middle", bold=True)
    ax.label((hi + 72) / 2, 97.95, "room 0.727 s", "ink", 12.5, "middle", bold=True)
    ax.label(73.45, 101, "band: 100 ± 1", "compare", 12.5, "end", dy=-7, bold=True)
    return f


def _supply(t):
    return 5 + 1.2 * math.exp(-t / 2) + 0.02 * math.sin(40 * t)


@figure("eps-ripple")
def _():
    f = Fig(660, 320, "Two charts of the output voltage of a power supply. On the left, the first 12 milliseconds: the output falls from above 5.6 volts towards 5, enters a shaded band from 4.95 to 5.05 volts at 7.4 milliseconds, marked by a dashed line, and stays inside as a thick fuzzy line. On the right, one millisecond late in the run, much enlarged: the output is a wave between 4.98 and 5.02 volts, and a narrow shaded band from 4.99 to 5.01 volts lies around 5. The wave crosses the narrow band again and again and never stays inside.")
    a1 = Axes(f, (60, 40, 300, 210), (0, 12.3), (4.9, 5.65), grid=(2, 0.1), ticks=(2, 0.1), xname="", yname="", tick_labels=False)
    for v in (2, 4, 6, 8, 10, 12):
        f.text(a1.X(v), a1.y + a1.h + 14, str(v), "muted", 11)
    for v in (5.0, 5.2, 5.4, 5.6):
        f.text(a1.x - 6, a1.Y(v), f"{v:.1f}", "muted", 11, "end")
    f.text(a1.x - 20, 22, "output in volts", "ink", 12.5, "start")
    f.text(a1.x + a1.w / 2, a1.y + a1.h + 36, "milliseconds", "ink", 12.5)
    a1.area([(0, 4.95), (12.3, 4.95), (12.3, 5.05), (0, 5.05)], "compare")
    a1.plot(_supply, "path", 1.6, samples=2400)
    a1.seg(7.38, 4.9, 7.38, 5.65, "done", 1.4, dash=True)
    a1.label(7.38, 5.6, "inside from 7.4 ms on", "done", 12.5, "start", dx=6, bold=True)
    a1.label(12.2, 5.05, "5 ± 0.05", "compare", 12.5, "end", dy=-8, bold=True)
    a2 = Axes(f, (430, 40, 200, 210), (14, 15), (4.97, 5.03), grid=(0.25, 0.01), ticks=(0.25, 0.01), xname="", yname="", tick_labels=False)
    for v in (14, 14.5, 15):
        f.text(a2.X(v), a2.y + a2.h + 14, show(v), "muted", 11)
    for v in (4.98, 5.0, 5.02):
        f.text(a2.x - 6, a2.Y(v), f"{v:.2f}", "muted", 11, "end")
    f.text(a2.x + a2.w / 2, a2.y + a2.h + 36, "one late millisecond, enlarged", "ink", 12.5)
    a2.area([(14, 4.99), (15, 4.99), (15, 5.01), (14, 5.01)], "compare")
    a2.plot(_supply, "path", 2.5, samples=600)
    a2.label(14.5, 5.03, "5 ± 0.01: never kept", "warn", 12.5, "middle", dy=-8, bold=True)
    return f


@figure("eps-stairs")
def _():
    f = Fig(660, 360, "The graph of x squared for x from 0 to 1, drawn thin, inside a shaded band that reaches 0.1 above and below it. A staircase of ten steps runs along the curve inside the band, each step at the middle of a tenth of the interval, the steps getting higher to the right. A smooth curve, the sum of ten S-shaped units, runs along the square much more closely than the staircase.")
    ax = Axes(f, (64, 30, 540, 280), (0, 1.02), (-0.12, 1.12), grid=(0.1, 0.2), ticks=(0.1, 0.2), xname="", yname="", tick_labels=False)
    for v in (0.2, 0.4, 0.6, 0.8, 1.0):
        f.text(ax.X(v), ax.Y(-0.12) + 14, f"{v:.1f}", "muted", 11)
        f.text(ax.x - 8, ax.Y(v), f"{v:.1f}", "muted", 11, "end")
    f.text(ax.x + ax.w, ax.Y(-0.12) + 34, "x", "ink", 12.5, "end")
    xs = [i / 200 for i in range(201)]
    ax.area([(x, x * x - 0.1) for x in xs] + [(x, x * x + 0.1) for x in reversed(xs)], "compare")
    ax.plot(lambda x: x * x, "ink", 1.2, domain=(0, 1))
    k = 10
    pts = [(0, 0)]
    level = 0.0
    for j in range(1, k + 1):
        m = (j - 0.5) / k
        pts.append((m, level))
        level += (2 * j - 1) / k**2
        pts.append((m, level))
    pts.append((1, level))
    f.poly([(ax.X(px), ax.Y(py)) for px, py in pts], "warn", None, 2)

    def g(x):
        return sum((2 * j - 1) / k**2 / (1 + math.exp(-40 * (x - (j - 0.5) / k))) for j in range(1, k + 1))

    ax.plot(g, "path", 2.6, domain=(0, 1))
    ax.label(0.05, 0.92, "band: x² ± 0.1", "compare", 12.5, "start", bold=True)
    ax.label(0.05, 0.80, "staircase of ten steps", "warn", 12.5, "start", bold=True)
    ax.label(0.05, 0.68, "sum of ten smooth units, w = 40", "path", 12.5, "start", bold=True)
    return f


# -- 8.9 what the real numbers guarantee --


@figure("lub-route")
def _():
    f = Fig(660, 380, "A plan seen from above. Two points A and B lie on a level line, and a round reserve lies halfway between them. A dashed straight line joins A and B through the reserve. One route runs straight from A until it touches the circle, follows the circle over the top, and runs straight to B. A second route has the same shape around a slightly larger circle and never touches the reserve.")
    cx, cy, k = 330, 222, 46
    R = 3 * k
    f.circle(cx, cy, R, "done", "done", 1.5)
    f.text(cx, cy + 34, "reserve, radius 3 km", "done", 13, bold=True)
    ax_, bx_ = cx - 5 * k, cx + 5 * k
    f.line(ax_, cy, bx_, cy, "muted", 1.2, dash=True)
    f.text(cx, cy - 8, "10 km in a straight line", "muted", 12)
    for r, colour, width in ((3.55, "path", 2.2), (3.0, "warn", 2.6)):
        th = math.degrees(math.acos(r / 5))
        rr = r * k
        t1 = (cx + rr * math.cos(math.radians(180 - th)), cy - rr * math.sin(math.radians(180 - th)))
        t2 = (cx + rr * math.cos(math.radians(th)), cy - rr * math.sin(math.radians(th)))
        f.line(ax_, cy, t1[0], t1[1], colour, width)
        f.arc(cx, cy, rr, 180 - th, th, colour, width)
        f.line(t2[0], t2[1], bx_, cy, colour, width)
    f.dot(ax_, cy, "ink", 5)
    f.dot(bx_, cy, "ink", 5)
    f.text(ax_ - 12, cy + 5, "A", "ink", 14, "end", bold=True)
    f.text(bx_ + 12, cy + 5, "B", "ink", 14, "start", bold=True)
    f.text(cx, 20, "with a clearance: permitted, and longer", "path", 12.5, bold=True)
    f.text(cx, cy - R + 54, "tight route: 11.861 km, touches", "warn", 12.5, bold=True)
    return f


@figure("lub-ceiling")
def _():
    f = Fig(660, 210, "Two number lines from 0 to 2, one above the other. On each, the stretch from 0 to 1 is drawn thick. On the upper line both ends of the stretch are filled dots. On the lower line both ends are open circles. On both lines the part from 1 to the right is marked as the upper bounds.")
    rows = (("all x from 0 to 1, ends included: maximum 1", False), ("all x between 0 and 1, ends not included: no maximum", True))
    for i, (name, open_) in enumerate(rows):
        y = 70 + i * 92
        X = f.number_line(110, y, 440, 0, 2, 0.5, labels={0: "0", 0.5: "0.5", 1: "1", 1.5: "1.5", 2: "2"})
        f.line(X(1), y - 14, X(2) + 14, y - 14, "compare", 3, arrow=True)
        f.text(X(1.5), y - 22, "upper bounds", "compare", 12, bold=True)
        f.line(X(0), y, X(1), y, "path", 5)
        for v in (0, 1):
            if open_:
                f.hollow(X(v), y, "path", 5.5)
            else:
                f.dot(X(v), y, "path", 5.5)
        f.text(110, y - 36, name, "ink", 12.5, "start")
    return f


@figure("lub-gap")
def _():
    f = Fig(660, 330, "Three number lines, each an enlargement of a short stretch of the one above. The first runs from 1 to 2, the second from 1.4 to 1.5, the third from 1.41 to 1.42. On each line some dots on the left mark fractions whose square is below 2, and some dots on the right mark fractions whose square is above 2. A small mark between the two groups shows the place they close in on.")
    root = math.sqrt(2)
    rows = (
        (1.0, 2.0, 0.1, (1.0, 1.4), (1.5, 2.0), 1),
        (1.4, 1.5, 0.01, (1.4, 1.41), (1.42, 1.5), 2),
        (1.41, 1.42, 0.001, (1.41, 1.414), (1.415, 1.42), 3),
    )
    x0, w = 90, 480
    ys = (60, 165, 270)
    prev = None
    for (lo, hi, step, members, ceilings, dg), y in zip(rows, ys):
        labels = {round(lo + i * step, 6): (f"{lo + i * step:.{dg}f}" if i % 2 == 0 else "") for i in range(11)}
        X = f.number_line(x0, y, w, lo, hi, step, labels=labels)
        if prev is not None:
            pX, py = prev
            f.line(pX(lo), py + 26, x0, y - 30, "muted", 0.9, dash=True)
            f.line(pX(hi), py + 26, x0 + w, y - 30, "muted", 0.9, dash=True)
        for v in members:
            f.dot(X(v), y, "path", 5)
        for v in ceilings:
            f.dot(X(v), y, "compare", 5)
        f.line(X(root), y - 11, X(root), y + 11, "warn", 2)
        prev = (X, y)
    f.text(x0, 32, "square below 2", "path", 12.5, "start", bold=True)
    f.text(x0 + w, 32, "square above 2", "compare", 12.5, "end", bold=True)
    f.text(prev[0](root), ys[2] - 20, "no fraction here", "warn", 12, bold=True)
    return f


def _rise_seq(n):
    return 3 - 2.4 * 0.8**n


@figure("lub-rise")
def _():
    f = Fig(660, 320, "The terms of a rising sequence as dots, for n from 1 to 20. They climb from about 1.1 towards a dashed level line at the height s and stay below it. A second dashed line runs a little lower, at s minus epsilon. The ninth term is the first above the lower line, and all later terms lie in the shaded strip between the two lines.")
    ax = Axes(f, (64, 30, 540, 240), (0, 21), (0.8, 3.3), grid=(5, 0.5), ticks=(5, 0.5), xname="", yname="", tick_labels=False)
    f.text(ax.x + ax.w, ax.y + ax.h + 34, "index n", "ink", 12.5, "end")
    for v in (5, 10, 15, 20):
        f.text(ax.X(v), ax.y + ax.h + 14, str(v), "muted", 11)
    s, eps, N = 3.0, 0.4, 9
    ax.area([(N, s - eps), (21, s - eps), (21, s), (N, s)], "done")
    ax.seg(0, s, 21, s, "ink", 1.4, dash=True)
    ax.seg(0, s - eps, 21, s - eps, "compare", 1.4, dash=True)
    ax.label(0.3, s, "s, the least upper bound", "ink", 12.5, "start", dy=-7)
    ax.label(20.8, s - eps, "s − ε", "compare", 12.5, "end", dy=17, bold=True)
    ax.seg(N, 0.8, N, s, "done", 1.4, dash=True)
    _dots(ax, [(n, _rise_seq(n)) for n in range(1, 21)], "path", line=False)
    ax.label(N, _rise_seq(N), "this term is above s − ε", "done", 12.5, "start", dx=10, dy=30, bold=True)
    ax.label(N, 1.0, "N", "done", 12.5, "start", dx=6, bold=True)
    return f


@figure("lub-halving")
def _():
    f = Fig(660, 300, "A number line from minus 1 to 1 with three hundred thin marks on it, the first terms of the sequence sine of n. The marks are spread over the whole line. Below it are four bars. Each bar shows an interval cut into two halves, with the left half shaded: first from minus 1 to 0, then from minus 1 to minus 0.5, then to minus 0.75, then to minus 0.875.")
    x0, w, y = 60, 340, 62
    X = f.number_line(x0, y, w, -1, 1, 0.5, labels={-1: "−1", -0.5: "−0.5", 0: "0", 0.5: "0.5", 1: "1"})
    for n in range(1, 301):
        v = math.sin(n)
        f.line(X(v), y - 22, X(v), y - 8, "path", 0.8)
    f.text(x0 + w / 2, 24, "sin 1, sin 2, …, sin 300", "path", 12.5, bold=True)
    lo, hi = -1.0, 1.0
    for k in range(4):
        yy = 122 + k * 42
        mid = (lo + hi) / 2
        f.rect(X(lo), yy, X(hi) - X(lo), 16, "muted", None, 1.2)
        f.rect(X(lo), yy, X(mid) - X(lo), 16, "done", "done", 1.2)
        f.text(X(hi) + 12, yy + 12, f"round {k + 1}: keep {show(lo)} to {show(mid, 3)}".replace("-", "−"), "ink", 12, "start")
        hi = mid
    f.line(X(-1), 100, X(-1), 286, "warn", 1.3, dash=True)
    f.text(X(-1) - 8, 280, "c", "warn", 13, "end", bold=True)
    return f


@figure("lub-cauchy")
def _():
    f = Fig(660, 300, "Two charts of sequences as dots. On the left the square roots of 1 to 40: the dots climb more and more slowly and keep climbing. On the right a sequence that jumps up and down around the height 2 with jumps that shrink. Three boxes are drawn, each starting at a later index and each holding all later dots, and each is flatter than the one before.")
    a1 = Axes(f, (56, 40, 250, 200), (0, 42), (0, 7), grid=(10, 1), ticks=(10, 1), xname="", yname="", tick_labels=False)
    _edge_labels(a1, (10, 20, 30, 40), (2, 4, 6), fmt=lambda v: str(v))
    _dots(a1, [(n, math.sqrt(n)) for n in range(1, 41)], "warn", r=2.6, line=False)
    f.text(a1.x + a1.w / 2, a1.y + a1.h + 38, "steps shrink, terms climb for ever", "warn", 12.5, bold=True)
    a2 = Axes(f, (372, 40, 250, 200), (0, 26), (0.5, 3.5), grid=(5, 0.5), ticks=(5, 0.5), xname="", yname="", tick_labels=False)
    for v in (5, 10, 15, 20, 25):
        f.text(a2.X(v), a2.y + a2.h + 14, str(v), "muted", 11)
    for v in (1, 2, 3):
        f.text(a2.x - 8, a2.Y(v) + 4, str(v), "muted", 11, "end")
    seq = lambda n: 2 + 1.4 * (-0.8) ** n  # noqa: E731
    for N in (2, 8, 15):
        later = [seq(n) for n in range(N, 200)]
        lo, hi = min(later), max(later)
        a2.area([(N, lo), (26, lo), (26, hi), (N, hi)], "done")
        f.rect(a2.X(N), a2.Y(hi), a2.X(26) - a2.X(N), a2.Y(lo) - a2.Y(hi), "done", None, 1.2)
    _dots(a2, [(n, seq(n)) for n in range(1, 26)], "path", r=2.6)
    f.text(a2.x + a2.w / 2, a2.y + a2.h + 38, "all later terms fit into each tube", "done", 12.5, bold=True)
    return f


@figure("lub-fail")
def _():
    f = Fig(660, 250, "Three small graphs, each with a dashed level line at the height 1. First: a straight rising line with an open circle at each end, the upper one on the dashed line. Second: a curve that rises ever more slowly towards the dashed line and runs on to the right with an arrow. Third: a straight rising line that ends in an open circle on the dashed line, with a filled dot far below it at the same place.")
    names = ("an end is missing", "the interval never ends", "a break at the top")
    for i, name in enumerate(names):
        box = (40 + i * 212, 26, 176, 170)
        xr = (0, 1.25) if i != 1 else (0, 12)
        ax = Axes(f, box, xr, (0, 1.3), grid=0, ticks=0, xname="", yname="", tick_labels=False)
        f.text(box[0] + box[2] / 2, box[1] + box[3] + 22, name, "ink", 12.5)
        ax.seg(0, 1, xr[1], 1, "warn", 1.3, dash=True)
        ax.label(0, 1, "1", "warn", 12, "end", dx=-6, dy=4)
        if i == 0:
            ax.seg(0, 0, 1, 1, "path", 2.6)
            ax.dot(0, 0, "path", hollow=True)
            ax.dot(1, 1, "path", hollow=True)
        elif i == 1:
            ax.plot(lambda x: x / (1 + x), "path", 2.6, domain=(0, 11.2))
            ax.seg(10.6, 10.6 / 11.6, 11.6, 11.6 / 12.6, "path", 2.6, arrow=True)
            ax.dot(0, 0, "path")
        else:
            ax.seg(0, 0, 1, 1, "path", 2.6)
            ax.dot(0, 0, "path")
            ax.dot(1, 1, "path", hollow=True)
            ax.dot(1, 0, "path")
    return f


def _cable_cost(a):
    return 40 * a + 250000 / a


@figure("lub-cable")
def _():
    f = Fig(660, 330, "A curve of yearly cost against the cross-section of a cable, from 25 to 200 square millimetres. It falls steeply, reaches a lowest point near 79 at about 6,325, and rises again more gently. A shaded box covers the cross-sections from 38 to 163. A dashed level line at 6,500 passes through a marked point at 100 and leaves the curve at the two edges of the box. Six small dots on the curve mark the sizes 35, 50, 70, 95, 120 and 150.")
    ax = Axes(f, (76, 36, 540, 236), (25, 200), (6000, 9000), grid=(25, 500), ticks=(25, 500), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (50, 100, 150, 200), (6000, 6500, 7000, 7500, 8000, 8500), fmt=lambda v: f"{v:,}")
    f.text(ax.x + 8, 20, "cost a year", "ink", 12.5, "start")
    f.text(ax.x + ax.w, ax.y + ax.h + 36, "cross-section in mm²", "ink", 12.5, "end")
    ax.area([(38, 6000), (163, 6000), (163, 9000), (38, 9000)], "done")
    ax.seg(25, 6500, 200, 6500, "compare", 1.4, dash=True)
    ax.plot(_cable_cost, "path", 2.6, domain=(28.2, 200))
    for s in (35, 50, 70, 95, 120, 150):
        if _cable_cost(s) <= 9000:
            f.dot(ax.X(s), ax.Y(_cable_cost(s)), "new", 4)
    ax.dot(100, 6500, "compare")
    ax.label(198, 6500, "C(100) = 6,500", "compare", 12.5, "end", dy=17, bold=True)
    ax.dot(79.06, 6324.56, "ink")
    ax.label(79.06, 6324.56, "lowest: 79.06", "ink", 12.5, "middle", dy=20, bold=True)
    ax.label(100, 8700, "the box: 38 to 163", "done", 12.5, bold=True)
    return f


def _chamber(t):
    return 80 - 60 * math.exp(-t / 5)


@figure("lub-chamber")
def _():
    f = Fig(660, 320, "The temperature of a chamber against time in minutes, from 0 to 40. The curve starts at 20 degrees, rises quickly at first and levels off under a dashed line at 80 degrees. One marked point lies at 7 minutes and 65 degrees, well below the dashed line. A second marked point lies at 28 minutes, almost on the dashed line.")
    ax = Axes(f, (64, 36, 540, 232), (0, 41), (0, 90), grid=(5, 10), ticks=(5, 10), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (10, 20, 30, 40), (20, 40, 60, 80), fmt=lambda v: str(v))
    f.text(ax.x + 8, 20, "temperature in °C", "ink", 12.5, "start")
    f.text(ax.x + ax.w, ax.y + ax.h + 36, "minutes after the start", "ink", 12.5, "end")
    ax.seg(0, 80, 41, 80, "ink", 1.2, dash=True)
    ax.plot(_chamber, "path", 2.6, domain=(0, 41))
    ax.dot(6.95, _chamber(6.95), "warn")
    ax.label(6.95, _chamber(6.95), "a reading a second: stable at 65.1 °C", "warn", 12.5, "start", dx=12, dy=14, bold=True)
    ax.dot(28, _chamber(28), "done")
    ax.label(28, _chamber(28), "a reading a minute: 79.8 °C", "done", 12.5, "middle", dy=24, bold=True)
    return f


def _plain_loss(w):
    return math.log1p(math.exp(-w))


@figure("lub-train")
def _():
    f = Fig(660, 320, "Two curves of loss against the weight w, for w from minus 2 to 14. Both come down from the upper left together. The first comes closer and closer to the horizontal axis without reaching it. The second has a lowest point near w equal to 3.4 at the height 0.09, and rises again to 0.72 at w equal to 12. A dashed level line marks 0.69, the value at w equal to 0, and a dashed upright line marks w equal to 12.")
    ax = Axes(f, (64, 36, 540, 232), (-2, 14), (0, 1), grid=(2, 0.2), ticks=(2, 0.2), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (2, 4, 6, 8, 10, 12), (0.2, 0.4, 0.6, 0.8), fmt=lambda v: str(v))
    f.text(ax.x + ax.w * 0.125 + 10, 20, "loss", "ink", 12.5, "start")
    f.text(ax.x + ax.w, ax.y + ax.h + 36, "weight w", "ink", 12.5, "end")
    ax.seg(-2, math.log(2), 14, math.log(2), "muted", 1.2, dash=True)
    ax.label(6.5, math.log(2), "the value at w = 0", "muted", 12, "middle", dy=-7)
    ax.seg(12, 0, 12, 1, "done", 1.4, dash=True)
    ax.label(12, 0.93, "edge of the box", "done", 12, "end", dx=-8, bold=True)
    ax.plot(_plain_loss, "warn", 2.4, domain=(-0.45, 14))
    ax.plot(lambda w: _plain_loss(w) + 0.005 * w * w, "path", 2.6, domain=(-0.45, 14))
    ax.dot(3.36, 0.0906, "ink")
    ax.seg(3.36, 0.0906, 3.9, 0.37, "ink", 1)
    ax.label(3.7, 0.40, "lowest point: w = 3.36", "path", 12.5, "start", bold=True)
    ax.label(11.7, 0.03, "without the penalty: falls for ever", "warn", 12.5, "end", dy=-8, bold=True)
    ax.label(9.3, 0.53, "with the penalty", "path", 12.5, "end", bold=True)
    return f


# -- stage 8 mixed practice --


@figure("mix8-puck")
def _():
    f = Fig(660, 300, "A graph of force against velocity. For negative velocities the force is level at 0.6, ending in an open circle above 0. For positive velocities it is level at minus 0.6, starting from an open circle below 0. A single filled dot sits at the origin. A dashed straight line runs down from the left level piece at the velocity minus 0.05 through the origin to the right level piece at 0.05.")
    ax = Axes(f, (70, 36, 520, 220), (-0.13, 0.13), (-0.9, 0.9), grid=(0.05, 0.3), ticks=(0.05, 0.3), xname="", yname="", tick_labels=False)
    for v in (-0.1, -0.05, 0.05, 0.1):
        ax.label(v, 0, show(v), "muted", 11.5, "middle", dy=18)
    ax.label(0, 0.6, "0.6", "muted", 11.5, "start", dx=11, dy=4)
    ax.label(0, -0.6, show(-0.6, 1), "muted", 11.5, "end", dx=-11, dy=4)
    f.text(ax.x + ax.w / 2 + 10, 22, "force in N", "ink", 12.5, "start")
    f.text(ax.x + ax.w, ax.Y(0) + 34, "velocity in m/s", "ink", 12.5, "end")
    ax.seg(-0.05, 0.6, 0.05, -0.6, "compare", 2, dash=True)
    ax.seg(-0.13, 0.6, 0, 0.6, "path", 2.8)
    ax.seg(0, -0.6, 0.13, -0.6, "path", 2.8)
    ax.dot(0, 0.6, "path", hollow=True)
    ax.dot(0, -0.6, "path", hollow=True)
    ax.dot(0, 0, "path")
    ax.label(0.058, 0.2, "the ramp, w = 0.05", "compare", 12.5, "start", bold=True)
    ax.label(-0.125, 0.6, "pushes forwards", "path", 12.5, "start", dy=-10, bold=True)
    ax.label(0.125, -0.6, "pushes back", "path", 12.5, "end", dy=20, bold=True)
    return f


_LIFT = [0, 0.8, 1.6, 2.4, 2.5, 2.5, 2.5, 2.02, 1.22, 0.42, 0]


@figure("mix8-lift")
def _():
    f = Fig(660, 310, "Eleven speed readings of a lift, one a second from 0 to 10 seconds. The speed climbs to 2.5 metres a second in four seconds, stays there for three seconds and falls back to 0. For every second a filled column reaches up to the smaller of the two readings at its ends, and an outlined column reaches up to the larger. The filled columns add up to 13.46 metres and the outlined ones to 18.46 metres.")
    ax = Axes(f, (70, 36, 540, 210), (0, 10.4), (0, 3), grid=(1, 0.5), ticks=(1, 0.5), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (0, 2, 4, 6, 8, 10), (1, 2, 3))
    f.text(ax.x + 8, 20, "speed in m/s", "ink", 12.5, "start")
    f.text(ax.x + ax.w, ax.y + ax.h + 36, "seconds", "ink", 12.5, "end")
    for k in range(10):
        lo, hi = min(_LIFT[k], _LIFT[k + 1]), max(_LIFT[k], _LIFT[k + 1])
        if lo > 0:
            ax.area([(k, 0), (k + 1, 0), (k + 1, lo), (k, lo)], "done")
        f.rect(ax.X(k), ax.Y(hi), ax.X(k + 1) - ax.X(k), ax.Y(0) - ax.Y(hi), "compare", None, 1.3, dash=True)
    _dots(ax, [(k, v) for k, v in enumerate(_LIFT)], "path", r=3.6, line=False)
    ax.label(10.3, 2.82, "high columns: 18.46 m", "compare", 12.5, "end", bold=True)
    ax.label(10.3, 2.52, "low columns: 13.46 m", "done", 12.5, "end", bold=True)
    return f


@figure("mix8-table")
def _():
    f = Fig(660, 280, "Two views from above of a square table on four legs. In the first the legs are named A, B, C, D in order round the square. In the second the table has been turned by a quarter turn about its centre: the leg A stands where B stood, B where C stood, C where D stood and D where A stood. A dashed circle through the four places shows the path of the legs.")
    for i, name in enumerate(("before", "after a quarter turn")):
        cx, cy, r = 180 + i * 300, 128, 86
        f.circle(cx, cy, r, "muted", None, 1.2, dash=True)
        places = [(cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))) for a in (130, 40, 310, 220)]
        f.poly(places, "ink", "muted", 1.6, closed=True)
        legs = "ABCD" if i == 0 else "DABC"
        for (x, y), leg in zip(places, legs):
            colour = "path" if leg in "AC" else "warn"
            f.dot(x, y, colour, 6)
            dx = 18 if x > cx else -18
            dy = -10 if y < cy else 20
            f.text(x + dx, y + dy, leg, colour, 15, bold=True)
        f.text(cx, cy + r + 44, name, "ink", 12.5)
    f.arc(330, 128, 34, 30, 160, "muted", 1.4)
    f.line(359.4, 111, 362.6, 120, "muted", 1.4, arrow=True)
    return f


@figure("mix8-gate")
def _():
    f = Fig(660, 300, "Two graphs of the level that goes out against the level that comes in. Left, from 0 to 1: the compressor follows the diagonal up to 0.5 and then rises a quarter as steeply, without a step. A dashed curve, the cheap copy, drops at 0.5 from the height 0.5 to 0.125 and rises from there. Right, enlarged from 0 to 0.1: the noise gate is 0 up to 0.05, where it jumps to 0.05 and follows the diagonal. A dashed curve is 0 up to 0.04, climbs in a straight ramp to the diagonal at 0.06 and follows it.")
    ax = Axes(f, (56, 36, 250, 210), (0, 1.04), (0, 1.04), grid=(0.25, 0.25), ticks=(0.25, 0.25), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (0.5, 1), (0.5, 1), fmt=lambda v: show(v, 1))
    f.text(ax.x + 8, 20, "out", "ink", 12.5, "start")
    f.text(ax.x + ax.w, ax.y + ax.h + 36, "in", "ink", 12.5, "end")
    ax.seg(0.5, 0.125, 1, 0.25, "warn", 2.2, dash=True)
    ax.dot(0.5, 0.125, "warn", hollow=True)
    ax.seg(0, 0, 0.5, 0.5, "path", 2.8)
    ax.seg(0.5, 0.5, 1, 0.625, "path", 2.8)
    ax.label(0.98, 0.625, "compressor", "path", 12.5, "end", dy=-10, bold=True)
    ax.label(0.98, 0.36, "cheap copy", "warn", 12.5, "end", bold=True)
    bx = Axes(f, (386, 36, 250, 210), (0, 0.104), (0, 0.104), grid=(0.02, 0.02), ticks=(0.02, 0.02), xname="", yname="", tick_labels=False)
    _edge_labels(bx, (0.04, 0.06, 0.1), (0.05, 0.1), fmt=lambda v: show(v, 2))
    f.text(bx.x + 8, 20, "out", "ink", 12.5, "start")
    f.text(bx.x + bx.w, bx.y + bx.h + 36, "in", "ink", 12.5, "end")
    bx.seg(0.04, 0, 0.06, 0.06, "compare", 2.2, dash=True)
    bx.seg(0, 0, 0.05, 0, "path", 2.8)
    bx.seg(0.05, 0.05, 0.1, 0.1, "path", 2.8)
    bx.dot(0.05, 0, "path", hollow=True)
    bx.dot(0.05, 0.05, "path")
    bx.label(0.1, 0.1, "gate", "path", 12.5, "end", dx=-14, dy=4, bold=True)
    bx.label(0.039, 0.03, "ramp", "compare", 12.5, "end", bold=True)
    return f


@figure("mix8-count")
def _():
    f = Fig(660, 300, "Two graphs. Left, from minus 7 to 7: the straight line y = x and the wave y = 5 sin x cross three times, at 0 and near plus and minus 2.6. Right, enlarged from 7.2 to 8.2: the line y = x and the top of the wave y = 7.8 sin x. The wave rises just above the line between 7.67 and 7.78 and is below it at 7 and at 8.")
    ax = Axes(f, (46, 30, 270, 220), (-7, 7), (-7, 7), grid=(1, 1), ticks=(1, 1), xname="", yname="", tick_labels=False)
    for v in (-5, 5):
        ax.label(v, 0, show(v), "muted", 11.5, "middle", dy=18)
        ax.label(0, v, show(v), "muted", 11.5, "end", dx=-8, dy=4)
    ax.seg(-7, -7, 7, 7, "ink", 1.8)
    ax.plot(lambda x: 5 * math.sin(x), "path", 2.6, domain=(-7, 7))
    for x in (-2.5957, 0, 2.5957):
        ax.dot(x, x, "warn")
    ax.label(-6.8, 6.0, "5 sin x", "path", 12.5, "start", bold=True)
    ax.label(5.2, 6.2, "y = x", "ink", 12.5, "end", bold=True)
    bx = Axes(f, (386, 30, 250, 220), (7.2, 8.2), (7.2, 8.2), grid=(0.2, 0.2), ticks=(0.2, 0.2), xname="", yname="", tick_labels=False)
    for v in (7.4, 7.6, 7.8, 8.0):
        f.text(bx.X(v), bx.y + bx.h + 18, show(v, 1), "muted", 11.5)
        f.text(bx.x - 8, bx.Y(v) + 4, show(v, 1), "muted", 11.5, "end")
    bx.seg(7.2, 7.2, 8.2, 8.2, "ink", 1.8)
    bx.plot(lambda x: 7.8 * math.sin(x), "path", 2.6, domain=(7.462, 8.2))
    for x in (7.674, 7.7767):
        bx.dot(x, x, "warn")
    bx.label(8.08, 7.34, "7.8 sin x", "path", 12.5, "end", bold=True)
    bx.label(7.26, 7.52, "y = x", "ink", 12.5, "start", bold=True)
    return f


@figure("mix8-logs")
def _():
    f = Fig(660, 300, "Two logs over ten days. Left, the reported water level: a straight line rising from 11.60 metres at day 0 to an open circle at 11.90 at day 6, then, from a filled dot at 12.20 at day 6, a straight line rising to 12.40 at day 10. At day 8 the line has an open circle at 12.30 and a single filled dot above it at 12.60. Right, the balance of an account: level at 400 up to an open circle at day 3, level at 1,900 from a filled dot at day 3 to an open circle at day 7, and level at 1,100 from a filled dot at day 7 on.")
    ax = Axes(f, (64, 36, 250, 210), (0, 10.4), (11.5, 12.7), grid=(1, 0.1), ticks=(1, 0.1), xname="", yname="", tick_labels=False)
    for d in (2, 4, 6, 8, 10):
        f.text(ax.X(d), ax.y + ax.h + 18, show(d), "muted", 11.5)
    for v in (11.6, 11.8, 12.0, 12.2, 12.4, 12.6):
        f.text(ax.x - 8, ax.Y(v) + 4, f"{v:.1f}", "muted", 11.5, "end")
    f.text(ax.x + 8, 20, "level in m", "ink", 12.5, "start")
    f.text(ax.x + ax.w, ax.y + ax.h + 38, "days", "ink", 12.5, "end")
    ax.seg(0, 11.6, 6, 11.9, "path", 2.8)
    ax.seg(6, 12.2, 10, 12.4, "path", 2.8)
    ax.dot(6, 11.9, "path", hollow=True)
    ax.dot(6, 12.2, "path")
    ax.dot(8, 12.3, "path", hollow=True)
    ax.dot(8, 12.6, "path")
    bx = Axes(f, (396, 36, 240, 210), (0, 10.4), (0, 2400), grid=(1, 500), ticks=(1, 500), xname="", yname="", tick_labels=False)
    _edge_labels(bx, (2, 4, 6, 8, 10), (500, 1000, 1500, 2000), fmt=lambda v: f"{v:,}")
    f.text(bx.x + 8, 20, "balance", "ink", 12.5, "start")
    f.text(bx.x + bx.w, bx.y + bx.h + 38, "days", "ink", 12.5, "end")
    bx.seg(0, 400, 3, 400, "path", 2.8)
    bx.seg(3, 1900, 7, 1900, "path", 2.8)
    bx.seg(7, 1100, 10, 1100, "path", 2.8)
    bx.dot(3, 400, "path", hollow=True)
    bx.dot(3, 1900, "path")
    bx.dot(7, 1900, "path", hollow=True)
    bx.dot(7, 1100, "path")
    return f


def _scar_cells(s=0.25, a=1.5, b=0.8, cx=0.07, cy=0.03):
    """Cells of a grid of the side s, as (i, j, kind), kind 'in' or 'edge', for an ellipse with these half-axes and this centre."""
    cells = []
    n = int(2 / s) + 2
    for i in range(-n, n):
        for j in range(-n, n):
            u0, u1, v0, v1 = (i * s - cx) / a, ((i + 1) * s - cx) / a, (j * s - cy) / b, ((j + 1) * s - cy) / b
            far = max(u0 * u0, u1 * u1) + max(v0 * v0, v1 * v1)
            du = 0 if u0 <= 0 <= u1 else min(abs(u0), abs(u1))
            dv = 0 if v0 <= 0 <= v1 else min(abs(v0), abs(v1))
            if far <= 1:
                cells.append((i, j, "in"))
            elif du * du + dv * dv < 1:
                cells.append((i, j, "edge"))
    return cells


@figure("mix8-scar")
def _():
    f = Fig(660, 370, "An oval shape on a grid of square pixels, 250 metres wide. The 44 pixels that lie entirely inside the oval are filled in one tone. The 38 pixels that the edge of the oval passes through are filled in another tone. Together they are the 82 pixels that hold a part of the shape.")
    k, ox, oy, s = 150, 330, 175, 0.25
    X = lambda x: ox + k * x
    Y = lambda y: oy - k * y
    cells = _scar_cells()
    assert sum(1 for c in cells if c[2] == "in") == 44 and len(cells) == 82
    for i, j, kind in cells:
        f.rect(X(i * s), Y((j + 1) * s), k * s, k * s, "muted", "done" if kind == "in" else "warn", 0.8)
    pts = [(X(0.07 + 1.5 * math.cos(t * math.pi / 90)), Y(0.03 + 0.8 * math.sin(t * math.pi / 90))) for t in range(180)]
    f.poly(pts, "ink", None, 2.2, closed=True)
    f.text(105, 352, "44 pixels entirely inside, and 38 more that the edge passes through", "ink", 12.5, "start")
    f.line(X(1.5), 338, X(1.75), 338, "ink", 1.6)
    f.text(X(1.625), 356, "250 m", "ink", 11.5)
    return f


# -- stage 8 paper lab -------------------------------------------------------


@figure("lab8-readings")
def _():
    f = Fig(660, 300, "The curve sine of 1 over x for x from 0.03 to 0.75. It swings between minus 1 and 1, faster and faster towards the left edge, and falls slowly on the right. A shaded band marks the heights from minus 0.5 to 0.5. A dot at the origin is the value at 0. Filled dots sit on the axis at 0.318, 0.159, 0.106 and further places closer to 0, where the curve crosses the height 0. Hollow dots sit at the height 1 at 0.637, 0.127, 0.071 and 0.049, on crests of the curve.")
    ax = Axes(f, (70, 30, 540, 226), (-0.03, 0.75), (-1.25, 1.25), grid=(0.1, 0.5), ticks=(0.1, 0.5), xname="", yname="", tick_labels=False)
    ax.area([(-0.03, -0.5), (0.75, -0.5), (0.75, 0.5), (-0.03, 0.5)], "done")
    for v in (0.2, 0.4, 0.6):
        f.text(ax.X(v), ax.y + ax.h + 16, show(v, 1), "muted", 11.5)
    for v in (-1, -0.5, 0.5, 1):
        f.text(ax.x - 8, ax.Y(v), show(v, 1), "muted", 11.5, "end")
    f.text(ax.x + ax.w, ax.y + ax.h + 34, "x", "ink", 13, "end")
    pts = []
    k = 0
    while True:
        u = 1 / 0.75 + k * 0.02
        if u > 1 / 0.03:
            break
        pts.append((ax.X(1 / u), ax.Y(math.sin(u))))
        k += 1
    f.poly(pts, "path", None, 1.6)
    for k in range(1, 11):
        f.dot(ax.X(1 / (k * math.pi)), ax.Y(0), "ink", 3.6)
    for k in range(0, 4):
        f.hollow(ax.X(1 / (math.pi / 2 + 2 * k * math.pi)), ax.Y(1), "warn", 4.2)
    f.dot(ax.X(0), ax.Y(0), "warn", 4.6)
    f.text(ax.X(0.45), ax.Y(-0.78), "s is 0 here: reading B is content", "ink", 12.5, "start", bold=True)
    f.line(ax.X(0.44), ax.Y(-0.74), ax.X(0.325), ax.Y(-0.08), "ink", 1.1)
    f.text(ax.X(0.2), ax.Y(1.13), "s is 1 here: reading A objects", "warn", 12.5, "start", bold=True)
    return f


@figure("lab8-property")
def _():
    f = Fig(660, 330, "Five number lines from minus 1 to 5, one under the other. First: a thick stretch from the left edge to a filled end at 3, with the mark U at 3. Second: the same with a hollow end at 3. Third: a thick stretch from the left edge to a hollow end at 1.41, with U there. Fourth: a thick stretch from the left edge to a hollow end at 1, with U at 1, and a second thick stretch between hollow ends at 2 and 3. Fifth: a thick stretch from the left edge to a hollow end at 4, with U at 4.")
    x0, w = 228, 390
    X = lambda v: x0 + (v + 1) / 6 * w  # noqa: E731
    rows = (
        ("(a)  x ≤ 3", [(-1, 3, True)], 3),
        ("(b)  x < 3", [(-1, 3, False)], 3),
        ("(c)  x ≤ 0 or x² < 2", [(-1, math.sqrt(2), False)], math.sqrt(2)),
        ("(d)  x < 1, or 2 < x < 3", [(-1, 1, False), (2, 3, False)], 1),
        ("(e)  1/(4 − x) is positive", [(-1, 4, False)], 4),
    )
    for v in range(-1, 6):
        f.line(X(v), 34, X(v), 290, "muted", 0.8, dash=True)
        f.text(X(v), 306, show(v), "muted", 12)
    for i, (name, parts, big_u) in enumerate(rows):
        y = 58 + i * 54
        f.text(18, y, name, "ink", 13, "start")
        f.line(X(-1) - 14, y, X(5) + 14, y, "muted", 1.2)
        for lo, hi, closed in parts:
            f.line(X(lo) - (14 if lo == -1 else 0), y, X(hi), y, "path", 5)
            if lo != -1:
                f.hollow(X(lo), y, "path", 5)
            if closed:
                f.dot(X(hi), y, "path", 5.5)
            else:
                f.hollow(X(hi), y, "path", 5)
        f.line(X(big_u), y - 20, X(big_u), y - 9, "warn", 2)
        f.text(X(big_u), y - 28, "U", "warn", 13, bold=True)
    return f


_HALVING = ((2, False), (1.5, False), (1.25, True), (1.375, True), (1.4375, False), (1.40625, True), (1.421875, False), (1.4140625, True))


@figure("lab8-halving")
def _():
    f = Fig(660, 336, "A number line from 1 to 2 and under it eight rows, one for each question. Each row shows a bar from the last yes to the last no and a dot at the number asked about: hollow at 2 and 1.5, filled at 1.25 and 1.375, hollow at 1.4375, filled at 1.40625, hollow at 1.421875, filled at 1.4140625. The bars get shorter from row to row. A dashed vertical line near 1.414 passes through all of them.")
    x0, w = 44, 380
    X = f.number_line(x0, 40, w, 1, 2, 0.25, labels={1: "1", 1.25: "1.25", 1.5: "1.5", 1.75: "1.75", 2: "2"})
    lo, hi = 1.0, 2.0
    root = math.sqrt(2)
    f.line(X(root), 76, X(root), 322, "warn", 1.3, dash=True)
    for i, (c, yes) in enumerate(_HALVING):
        y = 92 + i * 30
        if yes:
            lo = c
        else:
            hi = c
        f.rect(X(lo), y - 6, max(X(hi) - X(lo), 1.5), 12, "done", "done", 1.2)
        if yes:
            f.dot(X(c), y, "ink", 4.6)
        else:
            f.hollow(X(c), y, "ink", 4.6)
        f.text(x0 + w + 44, y, f"{c:.7f}".rstrip("0").rstrip("."), "ink", 12.5, "start", mono=True)
        f.text(x0 + w + 148, y, "yes" if yes else "no", "ink" if yes else "muted", 12.5, "start", bold=yes)
    f.text(X(root) + 8, 326, "the number with the square 2", "warn", 12, "start")
    return f


@figure("lab8-series")
def _():
    f = Fig(660, 310, "The values of two sums after 1 to 30 terms, as two rows of dots. The lower row rises quickly to just under the height 1 and stays there, below a dashed line at 1. The upper row passes the height 1 after 3 terms, the height 2 after 10 terms and the height 3 after 30 terms, and is still rising at the right edge.")
    ax = Axes(f, (64, 30, 540, 232), (0, 31.5), (0, 3.4), grid=(5, 0.5), ticks=(5, 0.5), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (5, 10, 15, 20, 25, 30), (1, 2, 3), fmt=lambda v: str(v))
    f.text(ax.x + ax.w, ax.y + ax.h + 36, "number of terms", "ink", 12.5, "end")
    f.text(ax.x + 8, 18, "value", "ink", 12.5, "start")
    ax.seg(0, 1, 31.5, 1, "done", 1.3, dash=True)
    geo, har, s = [], [], 0.0
    for k in range(1, 31):
        s += 1 / (k + 1)
        geo.append((k, 1 - 0.5 ** k))
        har.append((k, s))
    _dots(ax, har, "warn", r=3, line=False)
    _dots(ax, geo, "done", r=3, line=False)
    ax.label(17, 2.86, "1/2 + 1/3 + 1/4 + …", "warn", 13, "end", bold=True)
    ax.label(30.6, 0.7, "1/2 + 1/4 + 1/8 + …", "done", 13, "end", bold=True)
    return f


@figure("lab8-cross")
def _():
    f = Fig(660, 310, "Two graphs for ω from 0 to 1. A straight line rises from 0 to 4. A curve starts at the height 1, stays almost level at first and rises to 2. The line is below the curve up to a dot at about 0.25, where they cross at the height 1.02, and above it after that. The stretch of the horizontal axis from 0 to the crossing is drawn thick and ends at the mark U.")
    ax = Axes(f, (70, 28, 520, 236), (0, 1.04), (0, 4.2), grid=(0.25, 1), ticks=(0.25, 1), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (0.25, 0.5, 0.75, 1), (1, 2, 3, 4), fmt=lambda v: show(v, 2))
    f.text(ax.x + ax.w, ax.y + ax.h + 36, "ω", "ink", 13, "end")
    u = 0.2541017
    ax.seg(u, 0, u, 4 * u, "warn", 1.3, dash=True)
    ax.seg(0, 0, 1, 4, "path", 2.8)
    ax.plot(lambda x: x ** 3 + 1, "compare", 2.8, domain=(0, 1))
    f.line(ax.X(0), ax.Y(0), ax.X(u), ax.Y(0), "done", 6)
    ax.dot(u, 4 * u, "warn")
    f.text(ax.X(u) + 8, ax.Y(0) - 16, "U", "warn", 13, "start", bold=True)
    ax.label(0.84, 3.64, "f = 4ω", "path", 13, "end", bold=True)
    ax.label(0.98, 1.05, "φ = ω³ + 1", "compare", 13, "end", bold=True)
    ax.label(0.04, 1.36, "f < φ", "done", 13, "start", bold=True)
    return f


@figure("lab8-touch")
def _():
    f = Fig(660, 310, "The graph of a function for x from 0 to 4. It starts at the height 3, falls to the axis and touches it at x = 1 without crossing, rises again to a low hump of the height 1.2 near x = 2.3, falls through the axis at x = 3 and goes on down to minus 9 at x = 4. Dots mark the two places on the axis.")
    ax = Axes(f, (70, 28, 520, 240), (0, 4.15), (-9.6, 3.6), grid=(1, 1), ticks=(1, 3), xname="", yname="", tick_labels=False)
    for v in (1, 2, 3, 4):
        f.text(ax.X(v), ax.Y(0) + 16, str(v), "muted", 11.5)
    for v in (-9, -6, -3, 3):
        f.text(ax.x - 8, ax.Y(v), show(v), "muted", 11.5, "end")
    ax.plot(lambda x: (x - 1) ** 2 * (3 - x), "path", 2.8, domain=(0, 4))
    ax.dot(1, 0, "warn")
    ax.dot(3, 0, "warn")
    ax.label(1, 0, "touches at 1", "warn", 13, "middle", dy=-44, bold=True)
    f.line(ax.X(1), ax.Y(0) - 34, ax.X(1), ax.Y(0) - 8, "warn", 1.1)
    ax.label(3.1, 0, "crosses at 3", "warn", 13, "start", dy=-18, bold=True)
    ax.label(2.2, -6.2, "φ − f = (x − 1)² (3 − x)", "path", 13, "middle", bold=True)
    return f


@figure("lab8-chain")
def _():
    f = Fig(660, 270, "A chart of boxes joined by arrows. In the top row, from left to right: paragraph 5, geometric sums. Paragraph 7, such a sum has a limit, in a box with a dashed edge. Paragraph 12, the greatest U. Paragraph 15, f equals φ somewhere. Paragraph 18, a root between. Arrows lead from each box to the next. In the bottom row a box with the definition of continuity sends an arrow up to paragraph 15, and a box with the binomial theorem sends an arrow to a box for paragraph 17, polynomials are continuous, which sends an arrow up to paragraph 18.")
    bw, bh, gap, x0, y0 = 108, 58, 22, 16, 34
    top = (("§5", "geometric sums", False), ("§7", "the sum has a limit", True), ("§12", "the greatest U", False), ("§15", "f = φ somewhere", False), ("§18", "a root between", False))
    xs = [x0 + i * (bw + gap) for i in range(5)]
    for x, (head, body, dashed) in zip(xs, top):
        f.rect(x, y0, bw, bh, "warn" if dashed else "ink", "warn" if dashed else None, 1.6, dash=dashed, r=6)
        f.text(x + bw / 2, y0 + 20, head, "ink", 14, bold=True)
        f.text(x + bw / 2, y0 + 40, body, "ink", 11.5)
    for a, b in zip(xs, xs[1:]):
        f.line(a + bw + 2, y0 + bh / 2, b - 3, y0 + bh / 2, "ink", 1.6, arrow=True)
    y1 = 176
    f.rect(xs[2] - 14, y1, 122, bh, "muted", None, 1.4, r=6)
    f.text(xs[2] + 47, y1 + 20, "continuity", "ink", 12.5, bold=True)
    f.text(xs[2] + 47, y1 + 40, "as he defines it", "muted", 11.5)
    f.rect(xs[3] - 8, y1, 122, bh, "muted", None, 1.4, r=6)
    f.text(xs[3] + 53, y1 + 20, "binomial theorem", "ink", 12.5, bold=True)
    f.text(xs[3] + 53, y1 + 40, "lesson 5.8", "muted", 11.5)
    f.rect(xs[4], y1, bw, bh, "ink", None, 1.6, r=6)
    f.text(xs[4] + bw / 2, y1 + 20, "§17", "ink", 14, bold=True)
    f.text(xs[4] + bw / 2, y1 + 40, "p is continuous", "ink", 11.5)
    f.line(xs[2] + 76, y1 - 3, xs[3] + 34, y0 + bh + 4, "ink", 1.6, arrow=True)
    f.line(xs[4] + bw / 2, y1 - 2, xs[4] + bw / 2, y0 + bh + 4, "ink", 1.6, arrow=True)
    f.line(xs[3] + 116, y1 + bh / 2, xs[4] - 3, y1 + bh / 2, "ink", 1.6, arrow=True)
    f.text(xs[1] + bw / 2, y0 + bh + 18, "stated, not proved", "warn", 12, bold=True)
    return f


@figure("lab8-witness")
def _():
    f = Fig(660, 310, "Three curves for n from 0 to 130. The two outer ones are the parabolas 2 n squared and 3 n squared. The third starts just below zero, turns upward, crosses the axis at n = 34, runs below the lower parabola and meets it at a dot at n = 100. From there on it lies between the two parabolas. It never reaches the upper one.")
    ax = Axes(f, (84, 28, 510, 236), (0, 132), (-3000, 52000), grid=(20, 10000), ticks=(20, 10000), xname="", yname="", tick_labels=False)
    for v in (20, 40, 60, 80, 100, 120):
        f.text(ax.X(v), ax.Y(0) + 16, str(v), "muted", 11.5)
    for v in (10000, 20000, 30000, 40000, 50000):
        f.text(ax.x - 8, ax.Y(v), f"{v:,}", "muted", 11.5, "end")
    f.text(ax.x + ax.w, ax.y + ax.h + 20, "n", "ink", 13, "end")
    ax.plot(lambda x: 2 * x * x, "compare", 1.8, domain=(0, 132), dash=True)
    ax.plot(lambda x: 3 * x * x, "compare", 1.8, domain=(0, 131.6), dash=True)
    ax.plot(lambda x: 3 * x * x - 100 * x + 7, "path", 2.8, domain=(0, 132))
    ax.dot(100, 20007, "warn")
    ax.dot(33.26, 0, "warn")
    ax.label(100, 20007, "n = 100", "warn", 13, "start", dx=10, dy=12, bold=True)
    ax.label(33.26, 0, "n = 34", "warn", 13, "end", dx=-2, dy=-34, bold=True)
    f.line(ax.X(33.26), ax.Y(0) - 6, ax.X(31), ax.Y(0) - 26, "warn", 1.1)
    ax.label(117, 46800, "3n²", "compare", 13, "end", bold=True)
    ax.label(130, 24500, "2n²", "compare", 13, "end", bold=True)
    ax.label(119, 35200, "g", "path", 14, "end", bold=True)
    return f


def _append_cost(k):
    m = k - 1
    return k if m >= 1 and m & (m - 1) == 0 else 1


@figure("lab8-append")
def _():
    f = Fig(660, 320, "A chart for the appends number 1 to 40. Thin bars show the cost of each one: most have the height 1, and the bars at 2, 3, 5, 9, 17 and 33 are as tall as their number. A row of dots shows the running total. It climbs in steps, with a jump at each tall bar, and stays between two dashed straight lines, the lower one through 40 and the upper one through 120 at the right edge. At 40 the total is 103.")
    ax = Axes(f, (64, 28, 540, 246), (0, 41.5), (0, 126), grid=(5, 20), ticks=(5, 20), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (5, 10, 15, 20, 25, 30, 35, 40), (20, 40, 60, 80, 100, 120), fmt=lambda v: str(v))
    f.text(ax.x + ax.w, ax.y + ax.h + 36, "number of the append", "ink", 12.5, "end")
    f.text(ax.x + 8, 16, "steps", "ink", 12.5, "start")
    ax.seg(0, 0, 41.5, 41.5, "muted", 1.4, dash=True)
    ax.seg(0, 0, 41.5, 124.5, "muted", 1.4, dash=True)
    total, pts = 0, []
    for k in range(1, 41):
        c = _append_cost(k)
        total += c
        pts.append((k, total))
        f.rect(ax.X(k) - 3, ax.Y(c), 6, ax.Y(0) - ax.Y(c), "path", "solid-path", 0.5)
    assert total == 103
    _dots(ax, pts, "warn", r=2.8, line=False)
    ax.label(36.5, 116, "3n", "muted", 13, "end", bold=True)
    ax.label(40.5, 33, "n", "muted", 13, "end", bold=True)
    ax.label(29.5, 76, "total", "warn", 13, "end", bold=True)
    ax.label(18.2, 20, "cost of one append", "path", 13, "start", bold=True)
    return f


_KNUTH_C = ((10, -0.6064), (20, -0.6285), (50, -0.6381), (100, -0.6358), (200, -0.6294), (500, -0.6186), (1000, -0.6103), (2000, -0.6025), (5000, -0.5933), (10 ** 4, -0.5871), (2 * 10 ** 4, -0.5816), (5 * 10 ** 4, -0.5753), (10 ** 5, -0.5711), (2 * 10 ** 5, -0.5673), (5 * 10 ** 5, -0.5629), (10 ** 6, -0.5599))


@figure("lab8-constant")
def _():
    f = Fig(660, 290, "Sixteen dots joined by a line, for n from 10 to one million on a logarithmic axis. The heights are negative. The line starts at minus 0.61, dips to minus 0.64 near n = 50 and then rises slowly to minus 0.56 at one million. A dashed horizontal line at minus 0.5 lies above all the dots.")
    base = -0.7
    ax = Axes(f, (84, 28, 510, 212), (0.8, 6.2), (0, 0.24), grid=(1, 0.05), ticks=(1, 0.05), xname="", yname="", tick_labels=False)
    for v, name in ((1, "10"), (2, "100"), (3, "1,000"), (4, "10,000"), (5, "100,000"), (6, "1,000,000")):
        f.text(ax.X(v), ax.y + ax.h + 16, name, "muted", 11.5)
    for v in (-0.65, -0.6, -0.55, -0.5):
        f.text(ax.x - 8, ax.Y(v - base), f"{v:.2f}".replace("-", "−"), "muted", 11.5, "end")
    f.text(ax.x + ax.w, ax.y + ax.h + 36, "n", "ink", 13, "end")
    ax.seg(0.8, -0.5 - base, 6.2, -0.5 - base, "done", 1.5, dash=True)
    _dots(ax, [(math.log10(n), c - base) for n, c in _KNUTH_C], "path", r=3.2)
    ax.label(1.0, -0.5 - base, "−1/2", "done", 13, "start", dy=-12, bold=True)
    ax.label(6.1, -0.612 - base, "the constant that the O hides", "path", 13, "end", bold=True)
    return f
