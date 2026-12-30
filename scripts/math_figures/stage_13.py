"""Figures of Stage 13, Multivariable calculus."""

from __future__ import annotations

import math

from . import Axes, Fig, figure, show
from .stage_12 import _arrow, _panel, _plane, _Space


def _thin(points, eps=0.12):
    """The same line with fewer points: nothing moves by more than eps (Douglas and Peucker)."""
    if len(points) < 3:
        return points
    (ax, ay), (bx, by) = points[0], points[-1]
    d = math.hypot(bx - ax, by - ay)
    far = [math.hypot(x - ax, y - ay) if d < 1e-9 else abs((bx - ax) * (y - ay) - (by - ay) * (x - ax)) / d for x, y in points]
    k = max(range(len(points)), key=far.__getitem__)
    return [points[0], points[-1]] if far[k] <= eps else _thin(points[: k + 1], eps)[:-1] + _thin(points[k:], eps)


def _contour(ax, fn, levels, colour="path", width=1.8, cells=90, dash=False, box=None):
    """Lines of equal height of fn(x, y) inside the axes: marching squares, chained to long lines."""
    (x0, x1), (y0, y1) = box or (ax.xr, ax.yr)
    m, k = cells, max(12, round(cells * ax.h / ax.w))
    xs = [x0 + (x1 - x0) * i / m for i in range(m + 1)]
    ys = [y0 + (y1 - y0) * j / k for j in range(k + 1)]
    v = [[fn(x, y) for y in ys] for x in xs]
    colours = colour if isinstance(colour, dict) else {}
    for level in levels:
        c = colours.get(level, colour if not colours else "path")
        links = {}
        spot = {}

        def cut(a, b):
            """The point where the edge between two grid corners passes the level."""
            key = (min(a, b), max(a, b))
            if key not in spot:
                (i, j), (p, q) = key
                s = (level - v[i][j]) / (v[p][q] - v[i][j])
                spot[key] = (xs[i] + s * (xs[p] - xs[i]), ys[j] + s * (ys[q] - ys[j]))
            return key

        for i in range(m):
            for j in range(k):
                ring = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
                hits = [cut(p, q) for p, q in zip(ring, ring[1:] + ring[:1]) if (v[p[0]][p[1]] >= level) != (v[q[0]][q[1]] >= level)]
                if len(hits) == 4:
                    middle = sum(v[p][q] for p, q in ring) / 4 >= level
                    if middle == (v[i][j] >= level):
                        hits = [hits[0], hits[1], hits[2], hits[3]]
                    else:
                        hits = [hits[1], hits[2], hits[3], hits[0]]
                for a, b in zip(hits[::2], hits[1::2]):
                    links.setdefault(a, []).append(b)
                    links.setdefault(b, []).append(a)
        used = set()
        for start in sorted(links, key=lambda key: (len(links[key]), key)):
            if start in used:
                continue
            line = [start]
            used.add(start)
            while True:
                onward = [q for q in links[line[-1]] if q not in used]
                if not onward:
                    break
                line.append(onward[0])
                used.add(onward[0])
            if len(line) > 2 and line[0] in links[line[-1]]:
                line.append(line[0])
            if len(line) > 1:
                points = [(ax.X(spot[key][0]), ax.Y(spot[key][1])) for key in line]
                if sum(math.dist(p, q) for p, q in zip(points, points[1:])) > 4:
                    ax.f.poly(_thin(points), c, None, width, dash=dash)


# -- 13.1 functions of several variables ------------------------------------------

_chill = lambda t, v: 13.12 + 0.6215 * t - 11.37 * v**0.16 + 0.3965 * t * v**0.16  # noqa: E731


@figure("mv-slices")
def _():
    f = Fig(700, 330, "Two charts. Left: how cold it feels against the wind, for 0, minus 10 and minus 20 degrees; each curve falls fast at first and then slowly. Right: how cold it feels against the temperature, for wind 10 and wind 60; two straight lines, the second one steeper.")
    ax = _panel(f, (52, 46, 266, 246), (0, 60), (-40, 10), (10, 10), (0, 20, 40, 60), (-40, -30, -20, -10, 0, 10))
    for t, c in ((0, "path"), (-10, "active"), (-20, "compare")):
        ax.plot(lambda v, t=t: _chill(t, v), c, 2.6, (5, 60))
        ax.label(60, _chill(t, 60), f"{show(t)} °C", c, 13, "end", dx=-4, dy=-14, bold=True)
    f.text(52, 20, "feels like", "ink", 13, "start")
    f.text(185, 322, "wind in km/h", "ink", 13)
    bx = _panel(f, (400, 46, 266, 246), (-20, 10), (-40, 10), (5, 10), (-20, -10, 0, 10), (-40, -30, -20, -10, 0, 10))
    for v, c, x, dy in ((10, "done", -9, -20), (60, "warn", -13, 20)):
        bx.plot(lambda t, v=v: _chill(t, v), c, 2.6)
        bx.label(x, _chill(x, v), f"wind {v}", c, 13, "end" if v == 10 else "start", dx=0, dy=dy, bold=True)
    f.text(400, 20, "feels like", "ink", 13, "start")
    f.text(533, 322, "temperature in °C", "ink", 13)
    return f


@figure("mv-surface")
def _():
    f = Fig(700, 330, "Left: a round hill drawn as a net of lines above a floor, with four rings at the heights 1, 2, 3 and 4. Right: the map of the hill, four ovals inside each other with the numbers 1 to 4.")
    s = _Space(f, 180, 232, 40, ex=(-0.62, 0.34), ey=(0.92, 0.22), ez=(0.0, -0.95))
    hill = lambda x, y: 4.6 * math.exp(-(x * x + 1.8 * y * y) / 3.2)  # noqa: E731
    s.area([(-2.6, -2.2, 0), (2.6, -2.2, 0), (2.6, 2.2, 0), (-2.6, 2.2, 0)], "muted")
    for i in range(-5, 6):
        c = i * 0.5
        s.f.poly([s.P(c, y / 10, hill(c, y / 10)) for y in range(-22, 23)], "muted", None, 1)
        if abs(c) <= 2.2:
            s.f.poly([s.P(x / 10, c, hill(x / 10, c)) for x in range(-26, 27)], "muted", None, 1)
    ax = _plane(f, (420, 34, 260, 220), (-2.6, 2.6), (-2.2, 2.2), 1)
    for h, c in ((1, "path"), (2, "done"), (3, "active"), (4, "warn")):
        r = math.sqrt(3.2 * math.log(4.6 / h))
        ring = [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a)) / math.sqrt(1.8)) for a in range(0, 361, 4)]
        s.f.poly([s.P(x, y, h) for x, y in ring], c, None, 2.8)
        f.poly([(ax.X(x), ax.Y(y)) for x, y in ring], c, None, 2.6)
        ax.label(r * math.cos(0.95), r * math.sin(0.95) / math.sqrt(1.8), str(h), c, 14, dx=9, dy=-8, bold=True)
    f.text(190, 316, "the landscape", "ink", 13.5, bold=True)
    f.text(550, 316, "its map", "ink", 13.5, bold=True)
    return f


@figure("mv-chill")
def _():
    f = Fig(520, 350, "A chart with the wind from 5 to 60 kilometres per hour to the right and the temperature from 5 down to minus 25 degrees upwards. Three curves for the feelings minus 10, minus 20 and minus 28 rise to the right. The region below the middle curve is shaded. A dot at wind 25 and minus 12 degrees lies in it.")
    ax = _panel(f, (56, 30, 420, 270), (0, 60), (-25, 5), (10, 5), (0, 10, 20, 30, 40, 50, 60), (-25, -20, -15, -10, -5, 0, 5))
    need = lambda w, v: (w - 13.12 + 11.37 * v**0.16) / (0.6215 + 0.3965 * v**0.16)  # noqa: E731
    ax.area([(5, -25)] + [(v, need(-20, v)) for v in range(5, 61)] + [(60, -25)], "warn")
    for w, c in ((-10, "path"), (-20, "warn"), (-28, "compare")):
        ax.plot(lambda v, w=w: need(w, v), c, 2.8, (5, 60))
        ax.label(50, need(w, 50), f"feels like {show(w)}", c, 13.5, dy=16, bold=True)
    ax.dot(25, -12, "ink", "this morning", dx=9, dy=9)
    ax.label(9, -22.7, "stay inside", "warn", 14, "start", dx=8, dy=0, bold=True)
    ax.label(9, 2, "go out", "done", 14, "start", bold=True)
    f.text(14, 14, "temperature in °C", "ink", 13, "start")
    f.text(266, 334, "wind in km/h", "ink", 13)
    return f


@figure("mv-gallery")
def _():
    f = Fig(700, 520, "Six small maps. x plus 2 y: parallel straight lines. x squared plus y squared: circles that crowd together outwards. The root of it: equally spaced circles. x y: hyperbolas in four corners and a cross. The square of x plus y: parallel lines that crowd together away from the middle. Two hills: rings around two tops, one line that crosses itself, and lines around both.")
    two = lambda x, y: 4 * math.exp(-((x - 1.25) ** 2 + y * y) / 0.9) + 4 * math.exp(-((x + 1.25) ** 2 + y * y) / 0.9)  # noqa: E731
    sets = (
        ("x + 2y", lambda x, y: x + 2 * y, range(-8, 9, 1), "path"),
        ("x² + y²", lambda x, y: x * x + y * y, range(1, 14), "done"),
        ("√(x² + y²)", lambda x, y: math.hypot(x, y), [0.5 * k for k in range(1, 8)], "active"),
        ("xy", lambda x, y: x * y + 1e-7, range(-5, 6), "compare"),
        ("(x + y)²", lambda x, y: (x + y) ** 2, [2 * k for k in range(1, 13)], "new"),
        ("two hills", two, [0.35, 0.8, two(0, 0), 2, 2.8, 3.6], "warn"),
    )
    for k, (name, fn, levels, c) in enumerate(sets):
        x, y = 16 + 230 * (k % 3), 40 + 256 * (k // 3)
        ax = _plane(f, (x, y, 208, 208), (-2.6, 2.6), (-2.6, 2.6), 0)
        f.rect(x, y, 208, 208, "muted", None, 1)
        _contour(ax, fn, levels, c, 1.9, 70)
        f.text(x + 104, y - 18, name, c, 14.5, bold=True)
    return f


@figure("mv-lake")
def _():
    f = Fig(620, 350, "An oval lake with rings for the depths 0, 5, 10 and 15 metres. A dashed oval at depth 8 lies inside. A straight arrow runs from west to east a little above the middle and ends on the dashed oval at both sides.")
    ax = _panel(f, (40, 26, 540, 270), (-5.4, 5.4), (-2.7, 2.7), 1, (-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5), (-2, -1, 0, 1, 2))
    oval = lambda d, n=90: [(math.sqrt((20 - d) / 0.8) * math.cos(2 * math.pi * k / n), math.sqrt((20 - d) / 3.2) * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]  # noqa: E731
    ax.area(oval(0), "path")
    for d in (0, 5, 10, 15):
        f.poly([(ax.X(x), ax.Y(y)) for x, y in oval(d)], "path", None, 2.6 if d == 0 else 1.8)
        r = math.sqrt((20 - d) / 0.8)
        ax.label(-r, 0, str(d), "path", 13.5, dx=11, dy=-10, bold=True)
    f.poly([(ax.X(x), ax.Y(y)) for x, y in oval(8)], "warn", None, 2.6, dash=True)
    e = math.sqrt(11)
    ax.seg(-e, 1, e, 1, "active", 3, arrow=True)
    ax.dot(-e, 1, "active")
    ax.label(-1.1, 1, "the trip", "active", 14, dy=14, bold=True)
    ax.dot(0, 0, "ink")
    ax.label(0, 0, "20", "path", 13.5, dx=14, dy=-10, bold=True)
    f.text(310, 336, "hundreds of metres, east to the right", "ink", 13)
    return f


@figure("mv-light")
def _():
    f = Fig(600, 390, "A chart with the f-number 2 to 16 to the right and the time from 1/2048 to 1/32 of a second upwards, each step a doubling of light or of time. Parallel straight lines of slope 2. The line through the test shot at 4 and 1/256 passes left of a shaded corner at the lower right.")
    ax = _panel(f, (84, 30, 480, 300), (1, 4), (-11.5, -5), (0.5, 1), (), ())
    ax.area([(2.5, -9), (4, -9), (4, -11.5), (2.5, -11.5)], "done")
    for k, name in enumerate(("2", "2.8", "4", "5.6", "8", "11", "16")):
        f.text(ax.X(1 + k / 2), 346, name, "muted", 12)
    for k in range(5, 12):
        f.text(76, ax.Y(-k), f"1/{2 ** k}", "muted", 12, "end")
    for c, colour, width in ((-10, "muted", 1.6), (-11, "muted", 1.6), (-12, "active", 3), (-13, "muted", 1.6), (-14, "warn", 2.6), (-15, "muted", 1.6), (-16, "muted", 1.6)):
        a = max(1.0, (-11.5 - c) / 2)
        b = min(4.0, (-5 - c) / 2)
        if a < b:
            ax.seg(a, 2 * a + c, b, 2 * b + c, colour, width)
    ax.dot(2, -8, "active", "test shot", dx=-12, dy=-8, anchor="end")
    ax.dot(2.5, -9, "warn", "1/4 of the light", dx=12, dy=14)
    ax.label(3.35, -10.7, "allowed", "done", 14, bold=True)
    f.text(14, 14, "time in seconds", "ink", 13, "start")
    f.text(324, 374, "f-number N (large number, small hole)", "ink", 13)
    return f


@figure("mv-pipe")
def _():
    f = Fig(660, 320, "A profile over 400 metres. The ground starts at 748, dips to 740.5 in the middle, rises to 745 near the end and stands at 742 at the hut. A dashed straight line from 747 to 741 runs high above the dip and deep below the rise. Dotted lines mark the heights 740 and 750.")
    ax = _panel(f, (52, 26, 570, 230), (0, 400), (739, 751), (50, 1), (0, 100, 200, 300, 400), (740, 745, 750))
    ground = [748, 745.5, 743, 741, 740.5, 741.5, 744.5, 745, 742]
    pts = [(50 * k, h) for k, h in enumerate(ground)]
    ax.area(pts + [(400, 739), (0, 739)], "compare")
    f.poly([(ax.X(x), ax.Y(y)) for x, y in pts], "compare", None, 3)
    for h in (740, 750):
        ax.seg(0, h, 400, h, "muted", 2.2, dash=True)
    ax.seg(0, 747, 400, 741, "active", 2.8, dash=True)
    ax.label(182, 744.3, "planned pipe", "active", 13.5, "start", dx=6, dy=-14, bold=True)
    ax.dot(0, 748, "ink", "spring", dx=8, dy=-14)
    ax.dot(400, 742, "ink", "hut", dx=-4, dy=16, anchor="end")
    ax.label(300, 750, "next line on the map", "muted", 12.5, dy=14)
    f.text(337, 300, "metres from the spring", "ink", 13)
    return f


@figure("mv-match")
def _():
    f = Fig(520, 540, "Four maps named A to D without numbers. A: circles around the middle, close together at a middle distance. B: parallel straight lines rising steeply to the right. C: hyperbolas in four directions and two diagonal lines. D: parabolas of the same shape above each other.")
    sets = (
        ("A", lambda x, y: 1 / (1 + x * x + y * y), [k / 10 for k in range(1, 10)]),
        ("B", lambda x, y: 2 * x - y, range(-8, 9, 1)),
        ("C", lambda x, y: x * x - y * y + 1e-7, range(-8, 9, 1)),
        ("D", lambda x, y: y - x * x, range(-11, 4, 1)),
    )
    for k, (name, fn, levels) in enumerate(sets):
        x, y = 20 + 260 * (k % 2), 40 + 266 * (k // 2)
        ax = _plane(f, (x, y, 220, 220), (-3, 3), (-3, 3), 0)
        f.rect(x, y, 220, 220, "muted", None, 1)
        _contour(ax, fn, levels, "path", 1.8, 80)
        f.text(x + 110, y - 18, name, "ink", 16, bold=True)
    return f


@figure("mv-fires")
def _():
    f = Fig(640, 330, "The map of the warmth around two fires. Rings lie around each fire. One line forms a figure eight and crosses itself in the middle between the fires. Further out the lines run around both fires.")
    ax = _panel(f, (36, 20, 570, 270), (-7.6, 7.6), (-3.6, 3.6), 1, (-6, -3, 0, 3, 6), (-3, 0, 3))
    w = lambda x, y: 1 / ((x + 3) ** 2 + y * y + 1e-9) + 1 / ((x - 3) ** 2 + y * y + 1e-9)  # noqa: E731
    _contour(ax, w, [0.09, 0.13, 0.17], "path", 1.8, 120)
    _contour(ax, w, [2 / 9 + 1e-6], "active", 3, 160)
    _contour(ax, w, [0.35, 0.7, 2], "warn", 1.8, 160)
    for s in (-1, 1):
        ax.dot(3 * s, 0, "warn")
    ax.dot(0, 0, "ink")
    ax.label(0, 0, "0.222", "active", 13.5, dy=46, bold=True)
    ax.label(0, 3.2, "cooler", "path", 13.5, bold=True)
    
    return f


@figure("mv-square")
def _():
    f = Fig(520, 290, "Two squares with the corner heights 0, 10, 0 and 10 in turn. In the left one two curves cut off the high corners. In the right one two curves cut off the low corners.")
    for k, (level, head, c) in enumerate(((6.2, "two islands", "active"), (3.8, "one ridge", "compare"))):
        ax = Axes(f, (52 + 250 * k, 46, 176, 176), (0, 1), (0, 1), grid=0, ticks=0, xname="", yname="", tick_labels=False)
        fn = lambda x, y: 10 * (x + y - 2 * x * y)  # noqa: E731
        f.rect(52 + 250 * k, 46, 176, 176, "ink", None, 1.6)
        _contour(ax, fn, [level], c, 3, 40)
        for x, y, h, dx, dy in ((0, 0, 0, -13, 14), (1, 0, 10, 14, 14), (0, 1, 10, -15, -10), (1, 1, 0, 13, -10)):
            ax.dot(x, y, "ink")
            ax.label(x, y, str(h), "ink", 14, dx=dx, dy=dy, bold=True)
        f.text(140 + 250 * k, 266, head, c, 14, bold=True)
    return f


@figure("mv-loss")
def _():
    f = Fig(700, 350, "Left: a map with the weight a to the right and b upwards. A dashed hyperbola marks the perfect networks. The points P at 2 and 1 and Q at 20 and 0.1 lie on it. Right: two parabolas for a step in b, a flat one for P and a very narrow one for Q.")
    ax = _panel(f, (44, 34, 366, 250), (0, 22), (0, 2), (2, 0.5), (0, 4, 8, 12, 16, 20), (0, 0.5, 1, 1.5, 2))
    loss = lambda a, b: (a * b - 2) ** 2  # noqa: E731
    _contour(ax, loss, [1, 9, 36, 100, 200, 400, 700], "muted", 1.3, 110)
    ax.plot(lambda a: 2 / a, "done", 3, (1, 22), dash=True)
    for a, b, name, c, dx, dy in ((2, 1, "P", "path", 14, -8), (20, 0.1, "Q", "warn", 14, -26)):
        ax.seg(a, max(0, b - 0.25), a, b + 0.25, c, 4)
        ax.dot(a, b, c)
        ax.label(a, b, name, c, 16, dx=dx, dy=dy, bold=True)
    f.text(44, 14, "weight b", "ink", 13, "start")
    f.text(227, 330, "weight a", "ink", 13)
    bx = _panel(f, (480, 34, 190, 250), (-0.25, 0.25), (0, 4), (0.125, 1), (-0.25, 0, 0.25), (0, 1, 2, 3, 4))
    bx.plot(lambda t: 4 * t * t, "path", 3)
    bx.plot(lambda t: 400 * t * t, "warn", 3, (-0.1, 0.1))
    bx.label(0.17, 4 * 0.17**2, "P", "path", 16, dy=-14, bold=True)
    bx.label(0.1, 3.4, "Q", "warn", 16, dx=16, bold=True)
    f.text(480, 14, "loss", "ink", 13, "start")
    f.text(575, 330, "step in b", "ink", 13)
    return f
