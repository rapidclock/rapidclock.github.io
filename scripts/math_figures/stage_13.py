"""Figures of Stage 13, Multivariable calculus."""

from __future__ import annotations

import math
import random

from . import Axes, Fig, figure, show
from .stage_12 import _arrow, _Open, _panel, _plane, _Space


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


def _plate(f, x, y, text, colour="path", size=13.5, bold=True):
    """A word on a small plate of the background's colour, so that lines behind it do not cross it."""
    w = 0.62 * size * len(text) + 4
    f.out.append(f'<rect x="{x - w / 2:.1f}" y="{y - size * 0.62:.1f}" width="{w:.1f}" height="{size * 1.2:.1f}" class="f-surface"/>')
    f.text(x, y, text, colour, size, bold=bold)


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


# -- 13.2 partial derivatives -----------------------------------------------------

_grow = lambda light, gas: 60 * light / (light + 4) * gas / (gas + 4)  # noqa: E731


@figure("pd-slices")
def _():
    f = Fig(700, 330, "Two charts. Left: growth against light, two curves that rise fast and then flatten, the one for more carbon dioxide higher; at light 1 the lower one is steep, at light 12 nearly level. Right: growth against carbon dioxide, a low flat curve for January and a high steep one for July.")
    ax = _panel(f, (52, 46, 266, 246), (0, 15), (0, 50), (5, 10), (0, 5, 10, 15), (0, 10, 20, 30, 40, 50))
    for gas, c in ((4, "path"), (12, "muted")):
        ax.plot(lambda u, g=gas: _grow(u, g), c, 2.6, (0, 15))
        ax.label(15, _grow(15, gas), f"C = {gas}", c, 13, "end", dx=-4, dy=-13, bold=True)
    for u, name, dx, dy in ((1, "January", 14, 14), (12, "July", 0, 20)):
        slope = 60 * 4 / (u + 4) ** 2 * 0.5
        d = 1.0 if u == 1 else 2.6
        ax.seg(u - d, _grow(u, 4) - d * slope, u + d, _grow(u, 4) + d * slope, "active", 4)
        ax.dot(u, _grow(u, 4), "ink")
        ax.label(u, _grow(u, 4), name, "ink", 13, "start" if u == 1 else "middle", dx=dx, dy=dy)
    f.text(52, 20, "growth", "ink", 13, "start")
    f.text(185, 322, "light L", "ink", 13)
    bx = _panel(f, (400, 46, 266, 246), (0, 15), (0, 50), (5, 10), (0, 5, 10, 15), (0, 10, 20, 30, 40, 50))
    for light, name, c in ((1, "January, L = 1", "compare"), (12, "July, L = 12", "warn")):
        bx.plot(lambda v, u=light: _grow(u, v), c, 2.6, (0, 15))
        bx.label(15, _grow(light, 15), name, c, 13, "end", dx=-4, dy=-13, bold=True)
        slope = 60 * light / (light + 4) * 4 / 64
        bx.seg(4 - 2.4, _grow(light, 4) - 2.4 * slope, 4 + 2.4, _grow(light, 4) + 2.4 * slope, "active", 4)
        bx.dot(4, _grow(light, 4), "ink")
    f.text(400, 20, "growth", "ink", 13, "start")
    f.text(533, 322, "carbon dioxide C", "ink", 13)
    return f


@figure("pd-map")
def _():
    f = Fig(560, 360, "A map with light to the right and carbon dioxide upwards. The lines of equal growth stand upright on the left, lie flat at the bottom and bend like bows in between. From the point January at light 1 an arrow to the right soon meets the next line and an arrow upwards is long. From the point July at light 12 the arrow upwards is short and the one to the right is long.")
    ax = _panel(f, (52, 30, 476, 280), (0, 17), (0, 10), (5, 2), (0, 5, 10, 15), (0, 2, 4, 6, 8, 10))
    levels = list(range(2, 36, 2))
    _contour(ax, _grow, levels, "path", 1.6, 120)
    for k, x in ((14, 5.05), (18, 7.25), (28, 13.6)):
        s = k / 60 * (x + 4) / x
        _plate(f, ax.X(x), ax.Y(4 * s / (1 - s)), str(k))
    for a, b, name, c, dx, dy in (((1, 4), (32 / 22, 8), "January", "compare", 44, 17), ((12, 4), (16, 32 / 7), "July", "warn", 0, 19)):
        ax.seg(*a, b[0], a[1], c, 3.4, arrow=b[0] - a[0] > 1)
        ax.seg(*a, a[0], b[1], c, 3.4, arrow=b[1] - a[1] > 1)
        ax.dot(*a, "ink")
        _plate(f, ax.X(a[0]) + dx, ax.Y(a[1]) + dy, name, c, 14)
    f.text(14, 14, "carbon dioxide C", "ink", 13, "start")
    f.text(290, 346, "light L", "ink", 13)
    return f


@figure("pd-plane")
def _():
    f = Fig(520, 350, "A round hill drawn as a net of lines. A flat tilted sheet touches it at one point on its side. In the sheet two thick lines cross at the point, one along x and one along y.")
    s = _Space(f, 236, 262, 62, ex=(-0.66, 0.36), ey=(0.9, 0.24), ez=(0.0, -0.95))
    hill = lambda x, y: 2.9 - 0.3 * x * x - 0.34 * y * y  # noqa: E731
    s.seg((0, 0, 0), (3.1, 0, 0), "muted", 1.4, arrow=True)
    s.seg((0, 0, 0), (0, 3.1, 0), "muted", 1.4, arrow=True)
    s.label((3.25, 0, 0), "x", "muted", 14)
    s.label((0, 3.25, 0), "y", "muted", 14)
    for i in range(-5, 6):
        c = i * 0.4
        s.f.poly([s.P(c, y / 10, hill(c, y / 10)) for y in range(-20, 21)], "path", None, 1.1)
        s.f.poly([s.P(x / 10, c, hill(x / 10, c)) for x in range(-20, 21)], "path", None, 1.1)
    a, b = 0.8, 0.9
    p, q = -0.6 * a, -0.68 * b
    flat = lambda x, y: hill(a, b) + p * (x - a) + q * (y - b)  # noqa: E731
    d = 1.15
    s.area([(a + i * d, b + j * d, flat(a + i * d, b + j * d)) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))], "done")
    s.seg((a - d, b, flat(a - d, b)), (a + d, b, flat(a + d, b)), "active", 4)
    s.seg((a, b - d, flat(a, b - d)), (a, b + d, flat(a, b + d)), "warn", 4)
    s.dot((a, b, hill(a, b)), "ink")
    s.label((a - d, b, flat(a - d, b)), "slope along x", "active", 13.5, "start", dx=9, dy=-6)
    s.label((a, b - d, flat(a, b - d)), "slope along y", "warn", 13.5, "end", dx=-9, dy=-6)
    f.text(300, 30, "the plane that touches", "done", 14, bold=True)
    return f


@figure("pd-tank")
def _():
    f = Fig(520, 340, "The volume of a tank against its radius from 0.4 to 1.6 metres. One curve, for a fixed height of 2 metres, rises ever faster. The other, for a fixed amount of steel, rises to a highest point at radius 1 and falls again. They cross at radius 1 at the volume 6.28.")
    ax = _panel(f, (52, 30, 430, 262), (0, 1.6), (0, 14), (0.4, 2), (0, 0.4, 0.8, 1.2, 1.6), (0, 2, 4, 6, 8, 10, 12, 14))
    ax.plot(lambda r: 2 * math.pi * r * r, "path", 3, (0.0, 1.49))
    ax.plot(lambda r: 3 * math.pi * r - math.pi * r**3, "active", 3, (0.0, 1.6))
    ax.dot(1, 2 * math.pi, "ink")
    ax.label(1, 2 * math.pi, "our tank", "ink", 13.5, "middle", dy=22)
    ax.label(1.32, 11.6, "height held", "path", 14, "end", dx=-8, dy=-4, bold=True)
    ax.label(0.42, 4.6, "steel held", "active", 14, "end", dx=0, dy=-4, bold=True)
    f.text(14, 14, "volume in cubic metres", "ink", 13, "start")
    f.text(266, 328, "radius in metres", "ink", 13)
    return f


@figure("pd-read")
def _():
    f = Fig(420, 330, "A map of a single hill with oval lines marked 10, 20, 30 and 40 from the outside to the inside. A lies on the line 20 at its far left end, C on the line 20 at its lowest point, and B between the lines 10 and 20 to the upper right.")
    ax = _plane(f, (20, 16, 380, 296), (-4, 4), (-3.1, 3.1), 1)
    for h, r in ((10, 3.6), (20, 2.7), (30, 1.8), (40, 0.9)):
        ax.f.poly([(ax.X(r * math.cos(math.radians(t))), ax.Y(0.78 * r * math.sin(math.radians(t)))) for t in range(0, 361, 4)], "path", None, 2.2)
        ax.label(r * math.cos(-0.7), 0.78 * r * math.sin(-0.7), str(h), "path", 13.5, dx=11, dy=8, bold=True)
    for x, y, name, dx, dy in ((-2.7, 0, "A", -13, -12), (2.0, 1.86, "B", -13, -6), (0, -0.78 * 2.7, "C", 0, 17)):
        ax.dot(x, y, "active")
        ax.label(x, y, name, "active", 16, dx=dx, dy=dy, bold=True)
    return f


@figure("pd-cellar")
def _():
    f = Fig(560, 330, "Temperature through a year at three depths. At the surface a large wave between 1 and 19 degrees. At 2.4 metres a wave of a third of the height whose top comes about two months later. At 7.5 metres an almost level line whose top lies where the surface is coldest.")
    ax = _panel(f, (52, 30, 470, 250), (0, 365), (0, 20), (91.25, 5), (), (0, 5, 10, 15, 20))
    w = 2 * math.pi / 365
    heat = lambda t, z: 10 + 9 * math.exp(-z / 2.4) * math.sin(w * t - z / 2.4)  # noqa: E731
    deep = 2.4 * math.pi
    for z, c, width in ((0, "path", 2.4), (2.4, "active", 3), (deep, "warn", 3.4)):
        ax.plot(lambda t, z=z: heat(t, z), c, width, (0, 365))
    ax.label(91, 19, "surface", "path", 14, "start", dx=34, dy=-2, bold=True)
    ax.label(150, heat(150, 2.4), "2.4 metres", "active", 14, "start", dx=36, dy=-6, bold=True)
    ax.label(290, heat(290, deep), "7.5 metres", "warn", 14, "middle", dx=4, dy=-13, bold=True)
    for t, name in ((0, "April"), (91.25, "July"), (182.5, "October"), (273.75, "January"), (365, "April")):
        f.text(ax.X(t), 300, name, "muted", 13)
    f.text(14, 14, "temperature in °C", "ink", 13, "start")
    return f


@figure("pd-option")
def _():
    f = Fig(700, 330, "Two charts against the price of the share from 9 to 21. Left: the value of the option, a curve that bends upwards through 2.875, 5 and 7.875, with a straight line of slope one half touching it at 15. Right: what is left in the bet, highest with 5 at 15 and falling to 4.25 at 10 and at 20.")
    ax = _panel(f, (52, 46, 266, 246), (9, 21), (0, 10), (3, 2), (9, 12, 15, 18, 21), (0, 2, 4, 6, 8, 10))
    w = lambda x: 5 + 0.5 * (x - 15) + 0.015 * (x - 15) ** 2  # noqa: E731
    ax.seg(9, 2, 21, 8, "muted", 2, dash=True)
    ax.plot(w, "path", 3)
    for x, name, dx, dy in ((10, "2.875", 10, 16), (15, "5", -8, -15), (20, "7.875", -26, -10)):
        ax.dot(x, w(x), "ink", name, dx=dx, dy=dy, anchor="start" if x == 10 else "middle")
    f.text(52, 20, "value of the option", "ink", 13, "start")
    f.text(185, 322, "price of the share", "ink", 13)
    bx = _panel(f, (400, 46, 266, 246), (9, 21), (3, 6), (3, 0.5), (9, 12, 15, 18, 21), (3, 4, 5, 6))
    bx.seg(9, 5, 21, 5, "muted", 2, dash=True)
    bx.plot(lambda x: x - 2 * w(x), "active", 3)
    for x, name, dx in ((10, "4.25", 20), (15, "5.00", 0), (20, "4.25", -20)):
        bx.dot(x, x - 2 * w(x), "ink", name, dx=dx, dy=17 if x != 15 else -15, anchor="middle")
    f.text(400, 20, "left in the bet", "ink", 13, "start")
    f.text(533, 322, "price of the share", "ink", 13)
    return f


# -- 13.3 gradient and directional derivatives -------------------------------------


@figure("mg-rose")
def _():
    f = Fig(440, 400, "Rays from one point in all directions. Their ends lie on a circle that passes through the point and has the gradient, slope 0.60, as its diameter to the upper right. Opposite to it a dashed circle of the same size shows the falling directions. The ray to the north has 0.48, the one to the east 0.36. A line at a right angle to the gradient touches both circles.")
    cx, cy, k = 200, 222, 285
    to = lambda deg: (math.cos(math.radians(deg)), math.sin(math.radians(deg)))  # noqa: E731
    gx, gy = 0.36, 0.48
    f.line(cx - 180, cy, cx + 205, cy, "muted", 1.2, arrow=True)
    f.line(cx, cy + 165, cx, cy - 195, "muted", 1.2, arrow=True)
    f.text(cx + 212, cy + 16, "east", "muted", 13, "end")
    f.text(cx - 8, cy - 190, "north", "muted", 13, "end")
    for sign, c in ((1, "path"), (-1, "compare")):
        f.circle(cx + sign * gx * k / 2, cy - sign * gy * k / 2, 0.3 * k, c, None, 2.4, dash=sign < 0)
    for deg in range(0, 360, 15):
        c, s = to(deg)
        v = gx * c + gy * s
        if v > 0.02:
            f.line(cx, cy, cx + v * k * c, cy - v * k * s, "path", 1)
        elif v < -0.02:
            f.line(cx, cy, cx - v * k * c, cy + v * k * s, "compare", 1, dash=True)
    f.line(cx, cy, cx + gx * k, cy - gy * k, "active", 4, arrow=True)
    f.line(cx - 0.8 * 165, cy - 0.6 * 165, cx + 0.8 * 165, cy + 0.6 * 165, "done", 2.4)
    f.dot(cx, cy, "ink")
    f.text(cx + gx * k + 14, cy - gy * k - 8, "0.60", "active", 15, "start", bold=True)
    f.text(cx - 10, cy - 0.48 * k - 8, "0.48", "path", 14, "end", bold=True)
    f.text(cx + 0.36 * k + 8, cy + 15, "0.36", "path", 14, "start", bold=True)
    f.text(cx + 0.8 * 165 - 4, cy + 0.6 * 165 + 20, "level", "done", 14, bold=True)
    return f


@figure("mg-ski")
def _():
    f = Fig(520, 380, "A tilted slope from above with slanted, equally spaced contour lines. From a point an arrow crosses the lines at a right angle. On each side of it a longer line at 60 degrees climbs to the next contour line. An arrow in the opposite direction shows where the snow would slide.")
    ax = _plane(f, (30, 14, 440, 340), (-5.5, 5.5), (-3.9, 4.6), 1)
    g = (0.36, 0.48)
    for h in range(-4, 5):
        pts = []
        for x in (-5.5, 5.5):
            pts.append((x, (h - g[0] * x) / g[1]))
        (x1, y1), (x2, y2) = pts
        ends = []
        for y in (-3.9, 4.6):
            x = (h - g[1] * y) / g[0]
            if -5.5 <= x <= 5.5:
                ends.append((x, y))
        ends += [q for q in pts if -3.9 <= q[1] <= 4.6]
        if len(ends) >= 2:
            ax.seg(*ends[0], *ends[1], "path", 1.7)
    u = (0.6, 0.8)
    ax.seg(0, 0, 3.33 * u[0], 3.33 * u[1], "active", 4, arrow=True)
    ax.seg(0, 0, -2.4 * u[0], -2.4 * u[1], "compare", 3, arrow=True)
    for t in (60, -60):
        c, s = math.cos(math.radians(t)), math.sin(math.radians(t))
        v = (u[0] * c - u[1] * s, u[0] * s + u[1] * c)
        ax.seg(0, 0, 3.333 * v[0], 3.333 * v[1], "warn", 4, arrow=True)
    ax.dot(0, 0, "ink")
    _plate(f, ax.X(2.0) + 40, ax.Y(2.66) - 14, "gradient", "active", 14)
    _plate(f, ax.X(3.31) + 8, ax.Y(-0.4) + 18, "track", "warn", 14)
    _plate(f, ax.X(-1.31) - 26, ax.Y(3.06) - 14, "track", "warn", 14)
    _plate(f, ax.X(-1.44) - 4, ax.Y(-1.92) + 18, "snow", "compare", 14)
    return f


def _twin(x, y):
    """Two long hills that lie slanted, with a pass between them."""
    out = 0.0
    for cx, cy, turn, high in ((-1.45, -0.1, 0.5, 3.2), (1.5, 0.1, -0.45, 3.8)):
        c, s = math.cos(turn), math.sin(turn)
        u, v = (x - cx) * c + (y - cy) * s, (y - cy) * c - (x - cx) * s
        out += high * math.exp(-(u * u / 1.9 + v * v / 0.55))
    return out


def _rise(fn, x, y, h=1e-5):
    return (fn(x + h, y) - fn(x - h, y)) / (2 * h), (fn(x, y + h) - fn(x, y - h)) / (2 * h)


@figure("mg-lines")
def _():
    f = Fig(560, 330, "A map with two long slanted hills side by side, drawn by contour lines. Ten arrows start on contour lines and cross them at a right angle towards the higher side; most of them do not point at a summit. On the pass between the hills there is only a dot.")
    ax = _Open(f, (20, 14, 520, 300), (-3.3, 3.3), (-1.9, 1.9))
    f.rect(20, 14, 520, 300, "muted", None, 1)
    levels = [0.3, 0.7, 1.2, 1.8, 2.4, 3.0, 3.5]
    _contour(ax, _twin, levels, "path", 1.6, 120)
    for x, y, level in ((2.75, 0.1, 0.7), (2.6, -0.9, 0.7), (1.2, -0.7, 0.7), (0.9, 1.1, 0.7), (1.9, 0.5, 1.8), (-2.75, -0.2, 0.7), (-2.3, 0.3, 0.7), (-1.0, 0.95, 0.7), (-0.8, -0.6, 0.7), (-1.9, -0.8, 1.8)):
        for _step in range(40):
            p, q = _rise(_twin, x, y)
            t = (level - _twin(x, y)) / (p * p + q * q)
            x, y = x + max(-0.5, min(0.5, t)) * p, y + max(-0.5, min(0.5, t)) * q
        ax.seg(x, y, x + 0.17 * p, y + 0.17 * q, "active", 3.2, arrow=True)
    x, y = 0.0, 0.3
    for _step in range(60):
        h = 1e-3
        p, q = _rise(_twin, x, y)
        a = (_rise(_twin, x + h, y)[0] - _rise(_twin, x - h, y)[0]) / (2 * h)
        b = (_rise(_twin, x, y + h)[0] - _rise(_twin, x, y - h)[0]) / (2 * h)
        c = (_rise(_twin, x, y + h)[1] - _rise(_twin, x, y - h)[1]) / (2 * h)
        d = a * c - b * b
        x, y = x - (c * p - b * q) / d, y - (a * q - b * p) / d
    ax.dot(x, y, "ink")
    _plate(f, ax.X(x), ax.Y(y) + 17, "pass", "ink", 13.5)
    ax.dot(-1.45, -0.1, "ink")
    ax.dot(1.5, 0.1, "ink")
    return f


@figure("mg-plumb")
def _():
    f = Fig(440, 330, "A quarter of a flattened globe. From the centre a dashed line goes at 45 degrees to a place on the surface. At the place an arrow stands at a right angle to the surface. Its extension downwards meets the plane of the equator to the right of the centre.")
    ox, oy, a, b = 40, 288, 340, 225
    f.poly([(ox + a * math.cos(math.radians(t)), oy - b * math.sin(math.radians(t))) for t in range(0, 91, 3)] + [(ox, oy)], "path", "path", 2.4, closed=True)
    r = math.sqrt(2) / math.sqrt(1 / a**2 + 1 / b**2)
    x = z = r / math.sqrt(2)
    n = (x / a**2, z / b**2)
    m = math.hypot(*n)
    n = (n[0] / m, n[1] / m)
    down = z / n[1]
    f.line(ox, oy, ox + x, oy - z, "compare", 2.2, dash=True)
    f.line(ox + x, oy - z, ox + x - down * n[0], oy - z + down * n[1], "active", 2.4)
    f.line(ox + x, oy - z, ox + x + 74 * n[0], oy - z - 74 * n[1], "active", 3.4, arrow=True)
    t = (-n[1], n[0])
    f.line(ox + x - 62 * t[0], oy - z + 62 * t[1], ox + x + 62 * t[0], oy - z - 62 * t[1], "done", 2.4)
    f.dot(ox, oy, "ink")
    f.dot(ox + x, oy - z, "ink")
    f.text(ox - 4, oy + 20, "centre", "ink", 13.5, "start")
    f.text(ox + x + 74 * n[0] + 10, oy - z - 74 * n[1] + 2, "gradient", "active", 14, "start", bold=True)
    f.text(ox + x + 66, oy - z + 40, "calm water", "done", 14, "start", bold=True)
    return f


@figure("mg-bread")
def _():
    f = Fig(700, 330, "Two maps of the same function, temperature to the right and time upwards. Left: the contour lines are circles and the arrow from the loaf at 200 degrees and 30 minutes points at their centre. Right: the time axis is stretched, the lines are tall ellipses, the arrow at a right angle to the line runs almost level and misses the centre; the old arrow is dashed and points at the centre.")
    for bx, ty, ts, name in (((56, 40, 266, 246), (15, 75), (15, 30, 45, 60, 75), "time in minutes"), ((410, 40, 266, 246), (27, 47), (30, 35, 40, 45), "time in minutes, stretched")):
        ax = _panel(f, bx, (190, 255), ty, (10, 10 if ty[0] == 15 else 5), (200, 210, 220, 230, 240, 250), ts)
        for r in (11, 18, 25, 32, 40):
            _contour(ax, lambda x, y: math.hypot(x - 220, y - 45), [r], "warn" if r == 25 else "path", 2.4 if r == 25 else 1.5, 110)
        f.text(bx[0], 16, name, "ink", 13, "start")
        f.text(bx[0] + 133, 320, "temperature in °C", "ink", 13)
        ax.dot(220, 45, "done", "best", dx=0, dy=-13, anchor="middle", size=13.5)
        if ty[0] == 15:
            ax.seg(200, 30, 216, 42, "active", 4, arrow=True)
        else:
            ax.seg(200, 30, 216, 42, "active", 2.6, dash=True, arrow=True)
            ax.seg(200, 30, 224, 32, "active", 4, arrow=True)
        ax.dot(200, 30, "ink")
    return f


@figure("mg-read")
def _():
    f = Fig(500, 390, "A map with three nested circles for the heights 90, 80 and 70, not centred, so that they lie close together on the left and far apart on the right. P is on the left end of the middle circle, Q on its right end, R at its upper end.")
    ax = _Open(f, (20, 14, 450, 360), (-100, 200), (-120, 120))
    for x in range(-100, 201, 50):
        ax.seg(x, -120, x, 120, "muted", 0.6)
    for y in range(-100, 101, 50):
        ax.seg(-100, y, 200, y, "muted", 0.6)
    for k in (1, 2, 3):
        f.poly([(ax.X(15 * k + 35 * k * math.cos(math.radians(t))), ax.Y(35 * k * math.sin(math.radians(t)))) for t in range(0, 361, 4)], "path", None, 2.2)
        t = -0.8
        _plate(f, ax.X(15 * k + 35 * k * math.cos(t)), ax.Y(35 * k * math.sin(t)), str(100 - 10 * k))
    for x, y, name, dx, dy in ((-40, 0, "P", -13, -13), (100, 0, "Q", 14, -13), (30, 70, "R", 0, -16)):
        ax.dot(x, y, "active")
        ax.label(x, y, name, "active", 16, dx=dx, dy=dy, bold=True)
    return f


@figure("mg-farms")
def _():
    f = Fig(340, 370, "A triangle of farms, A and B below and C far above. From a box at P near the lower side three cables run to the farms. Three short arrows at P point away from the farms and make equal angles.")
    ox, oy, k = 48, 326, 30
    to = lambda x, y: (ox + k * x, oy - k * y)  # noqa: E731
    p = (4, 4 / math.sqrt(3))
    for q, name, dx, dy in (((0, 0), "A", -14, 6), ((8, 0), "B", 14, 6), ((4, 10), "C", 16, 0)):
        f.line(*to(*p), *to(*q), "path", 2.6)
        d = math.dist(p, q)
        u = ((p[0] - q[0]) / d, (p[1] - q[1]) / d)
        f.line(*to(*p), *to(p[0] + 1.7 * u[0], p[1] + 1.7 * u[1]), "active", 4, arrow=True)
        f.dot(*to(*q), "ink", 5.5)
        f.text(to(*q)[0] + dx, to(*q)[1] + dy, name, "ink", 16, bold=True)
    f.dot(*to(*p), "ink")
    f.text(to(*p)[0] + 24, to(*p)[1] - 2, "P", "ink", 16, bold=True)
    return f


@figure("mg-ellipse")
def _():
    f = Fig(500, 366, "An ellipse with its two foci. Lines run from the foci to a point P on the upper right of the ellipse. Two arrows of equal length continue these lines beyond P. A third arrow, their sum, lies in the middle between them and stands at a right angle to the ellipse.")
    ox, oy, k = 216, 200, 37
    to = lambda x, y: (ox + k * x, oy - k * y)  # noqa: E731
    f.poly([to(5 * math.cos(math.radians(t)), 4 * math.sin(math.radians(t))) for t in range(0, 361, 3)], "path", None, 2.4)
    p = (3, 3.2)
    total = [0, 0]
    for q in ((-3, 0), (3, 0)):
        d = math.dist(p, q)
        u = ((p[0] - q[0]) / d, (p[1] - q[1]) / d)
        total = [total[0] + u[0], total[1] + u[1]]
        f.line(*to(*q), *to(*p), "muted", 2)
        f.line(*to(*p), *to(p[0] + 1.35 * u[0], p[1] + 1.35 * u[1]), "warn", 3, arrow=True)
        f.dot(*to(*q), "ink")
    f.line(*to(*p), *to(p[0] + 1.35 * total[0], p[1] + 1.35 * total[1]), "active", 4, arrow=True)
    f.dot(*to(*p), "ink")
    f.text(to(-3, 0)[0], to(-3, 0)[1] + 18, "focus", "ink", 13.5)
    f.text(to(3, 0)[0], to(3, 0)[1] + 18, "focus", "ink", 13.5)
    f.text(to(*p)[0] - 11, to(*p)[1] + 25, "P", "ink", 16, bold=True)
    return f


@figure("mg-drops")
def _():
    f = Fig(520, 330, "Oval contour lines around the lowest point, longer to the left and right than up and down. Six paths start on the outer oval, cross every line at a right angle and bend towards the horizontal axis before they reach the middle.")
    ax = _plane(f, (20, 14, 470, 300), (-4.7, 4.7), (-3, 3), 1)
    for c in (1, 3, 6, 10, 15):
        f.poly([(ax.X(math.sqrt(c) * math.cos(math.radians(t))), ax.Y(math.sqrt(c / 2) * math.sin(math.radians(t)))) for t in range(0, 361, 4)], "path", None, 1.6)
    for x, y in ((3.6, 1.0), (2.6, 2.05), (1.1, 2.6), (-3.6, 1.0), (-2.6, -2.05), (3.0, -1.7), (-1.1, 2.6)):
        k = y / x**2
        pts = [(x * (1 - i / 40), k * (x * (1 - i / 40)) ** 2) for i in range(39)]
        f.poly([(ax.X(u), ax.Y(v)) for u, v in pts], "active", None, 2.8)
        a, b = pts[14], pts[16]
        f.head(ax.X(a[0]), ax.Y(a[1]), ax.X(b[0]), ax.Y(b[1]), "active", 11)
    ax.dot(0, 0, "ink")
    return f


# -- 13.4 chain rule in several variables --------------------------------------------


def _stop(f, x, y, name, colour="path", value=None, r=19):
    """A point of a map of dependence, with its name and, below it, its value."""
    f.out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" class="s-{colour} f-surface" stroke-width="2.2"/>')
    f.text(x, y, name, colour, 15, bold=True)
    if value is not None:
        f.text(x, y + r + 12, value, "ink", 13)


def _road(f, a, b, rate="", colour="ink", side=1, r=19, bend=0.0, away=13, size=13.5):
    """An arrow from stop a to stop b with its rate beside it; bend pushes the middle to one side."""
    (x1, y1), (x2, y2) = a, b
    d = math.dist(a, b)
    nx, ny = (y2 - y1) / d, -(x2 - x1) / d
    mx, my = (x1 + x2) / 2 + 2 * bend * nx, (y1 + y2) / 2 + 2 * bend * ny
    at = lambda t: ((1 - t) ** 2 * x1 + 2 * t * (1 - t) * mx + t * t * x2, (1 - t) ** 2 * y1 + 2 * t * (1 - t) * my + t * t * y2)  # noqa: E731
    pts = [at(i / 40) for i in range(41)]
    pts = [p for p in pts if math.dist(p, a) > r + 2 and math.dist(p, b) > r + 5]
    f.poly(pts, colour, None, 2.2)
    f.head(*pts[-3], *(pts[-1][0] + 0.0, pts[-1][1]), colour, 10)
    if rate:
        cx, cy = at(0.5)
        f.text(cx + side * away * nx, cy + side * away * ny, rate, colour, size, bold=True)


@figure("mr-ferry")
def _():
    f = Fig(560, 330, "Time to the right, distance to the north upwards. Slanted parallel lines of equal temperature from 9 to 13 degrees rise to the right, the warm ones below. A level arrow, the buoy, crosses to warmer lines. A steep arrow, the ferry, crosses to colder lines.")
    ax = _panel(f, (56, 28, 420, 250), (0, 3), (0, 70), (1, 20), (0, 1, 2, 3), (0, 20, 40, 60))
    warm = lambda t, x: 12 + 0.4 * t - 0.05 * x  # noqa: E731
    for level in (9, 9.5, 10, 10.5, 11, 11.5, 12, 12.5, 13):
        pts = [(t / 20, (12 + 0.4 * t / 20 - level) / 0.05) for t in range(61)]
        pts = [p for p in pts if 0 <= p[1] <= 70]
        if len(pts) > 1:
            ax.seg(*pts[0], *pts[-1], "path", 1.5)
            if pts[-1][0] > 2.9:
                ax.label(3, pts[-1][1], f"{level:g} °C", "path", 12.5, "start", dx=8)
    ax.seg(0, 20, 3, 20, "done", 3.6, arrow=True)
    ax.seg(0, 5, 3, 65, "active", 3.6, arrow=True)
    _plate(f, ax.X(1.05), ax.Y(20) + 16, "buoy", "done", 14)
    _plate(f, ax.X(1.62), ax.Y(47), "ferry", "active", 14)
    f.text(14, 13, "kilometres to the north", "ink", 13, "start")
    f.text(266, 318, "hours", "ink", 13)
    assert abs(warm(1, 25) - warm(0, 5) + 0.6) < 1e-9
    return f


@figure("mr-roads")
def _():
    f = Fig(620, 230, "Two small diagrams. Left: from t one arrow to x and one to y, with the rates dx over dt and dy over dt, and from both an arrow to z. Right: from t one arrow to x and on to T, and one bent arrow directly from t to T.")
    t, x, y, z = (34, 112), (150, 44), (150, 180), (266, 112)
    _road(f, t, x, "x′", side=1)
    _road(f, t, y, "y′", side=-1)
    _road(f, x, z, "∂z/∂x", side=1, away=24)
    _road(f, y, z, "∂z/∂y", side=-1, away=24)
    for p, name in ((t, "t"), (x, "x"), (y, "y"), (z, "z")):
        _stop(f, *p, name)
    t, x, z = (366, 150), (476, 60), (586, 150)
    _road(f, t, x, "x′ = 20", side=1, away=30)
    _road(f, x, z, "−0.05", "compare", side=1, away=26)
    _road(f, t, z, "+0.4", "done", side=-1, bend=-22, away=14)
    for p, name in ((t, "t"), (x, "x"), (z, "T")):
        _stop(f, *p, name)
    return f


@figure("mr-price")
def _():
    f = Fig(580, 250, "A diagram from the price p to the takings R. A bent arrow goes directly, with the rate 300. Another goes to the number of portions n, with minus 120, and on to R with 2. A third goes to the size q with 20, on to n with 4, and on to R.")
    p, q, n, r = (34, 128), (190, 206), (346, 128), (546, 128)
    _road(f, p, n, "−120", "compare", side=1)
    _road(f, p, q, "20", "done", side=-1)
    _road(f, q, n, "4", "done", side=-1)
    _road(f, n, r, "2", "ink", side=1)
    _road(f, p, r, "300", "path", side=1, bend=92)
    _stop(f, *p, "p", value=None)
    _stop(f, *q, "q")
    _stop(f, *n, "n")
    _stop(f, *r, "R")
    f.text(34, 166, "2 €", "ink", 13)
    f.text(190, 238, "100 g", "ink", 13)
    f.text(346, 166, "300", "ink", 13)
    f.text(546, 166, "600 €", "ink", 13)
    return f


@figure("mr-leaves")
def _():
    f = Fig(520, 320, "The layer of leaves in grams per square metre against months from 0 to 8. The true curve rises to 363 at two months, bending, and then falls slowly. A dashed line rises straight to 400 at two months and then stays level.")
    ax = _panel(f, (56, 28, 420, 236), (0, 8), (0, 450), (1, 100), (0, 2, 4, 6, 8), (0, 100, 200, 300, 400))
    top = 2000 * (1 - math.exp(-0.2))
    ax.seg(0, 0, 2, 400, "compare", 2.6, dash=True)
    ax.seg(2, 400, 8, 400, "compare", 2.6, dash=True)
    ax.plot(lambda t: 2000 * (1 - math.exp(-0.1 * t)) if t < 2 else top * math.exp(-0.1 * (t - 2)), "active", 3.2, (0, 8))
    ax.dot(2, top, "ink", "363", dx=-8, dy=26)
    ax.label(6.5, 400, "wrong rule", "compare", 14, "middle", dy=-13, bold=True)
    ax.label(6.5, top * math.exp(-0.45), "true layer", "active", 14, "middle", dy=-15, bold=True)
    f.text(14, 13, "grams per square metre", "ink", 13, "start")
    f.text(266, 308, "months", "ink", 13)
    return f


@figure("mr-bus")
def _():
    f = Fig(600, 300, "A diagram with the bus 600, the guide 40 and the hours 8 on the left. Guide and hours lead to F with 320, F and the bus lead to S with 920, S and the people 40 lead to Q with 23, Q and the lunch 12 lead to the price P with 35.")
    g, h, b, fee, s, n, q, lunch, p = (34, 128), (34, 238), (150, 40), (150, 182), (286, 112), (286, 234), (420, 170), (420, 48), (560, 110)
    for a, c in ((g, fee), (h, fee), (b, s), (fee, s), (s, q), (n, q), (q, p), (lunch, p)):
        _road(f, a, c)
    for at, name, value, colour in ((g, "G", "40", "path"), (h, "H", "8", "path"), (b, "B", "600", "path"), (fee, "F", "320", "ink"), (s, "S", "920", "ink"), (n, "N", "40", "path"), (q, "Q", "23", "ink"), (lunch, "L", "12", "path"), (p, "P", "35", "active")):
        _stop(f, *at, name, colour, value)
    return f


@figure("mr-pole")
def _():
    f = Fig(640, 330, "Left: a pole with slanted stripes; a level arrow shows how the paint moves, an upright arrow what the eye sees. Right: a plane of velocities with the falling line 3u plus 4v equals 2; the arrows to (2, minus 1), to (minus 2, 2) and to the nearest point of the line, 0.24 and 0.32, all end on it.")
    x0, x1, y0, y1 = 70, 142, 40, 290
    lean = lambda x: 44 * (x - x0) / (x1 - x0)  # noqa: E731
    for k in range(-2, 6):
        a = y0 + 52 * k
        top = [(x0 + i, max(y0, min(y1, a + lean(x0 + i)))) for i in range(x1 - x0 + 1)]
        low = [(x, max(y0, min(y1, a + 26 + lean(x)))) for x, _y in top]
        if max(q[1] - p[1] for p, q in zip(top, low)) > 1:
            f.poly(top + low[::-1], "warn", "warn", 1, closed=True)
    f.rect(x0, y0, x1 - x0, y1 - y0, "ink", None, 2)
    f.rect(x0 - 8, y0 - 14, x1 - x0 + 16, 14, "ink", "muted", 2)
    f.rect(x0 - 8, y1, x1 - x0 + 16, 14, "ink", "muted", 2)
    f.line(x1 + 14, 190, x1 + 78, 190, "path", 3.4, arrow=True)
    f.text(x1 + 14, 210, "the paint", "path", 13.5, "start", bold=True)
    f.line(x1 + 26, 140, x1 + 26, 76, "active", 3.4, arrow=True)
    f.text(x1 + 38, 100, "the eye", "active", 13.5, "start", bold=True)
    ax = _plane(f, (330, 34, 280, 260), (-2.6, 3), (-2.2, 3), 1)
    ax.seg(-2.6, (2 + 7.8) / 4, 3, (2 - 9) / 4, "done", 2.6)
    for u, v, c in ((2, -1, "path"), (-2, 2, "compare"), (0.24, 0.32, "active")):
        ax.seg(0, 0, u, v, c, 3.2, arrow=c != "active")
        ax.dot(u, v, "ink" if c != "active" else "active")
    ax.label(2, -1, "(2, −1)", "path", 13.5, "end", dx=-4, dy=18, bold=True)
    ax.label(0.24, 0.32, "(0.24, 0.32)", "active", 13.5, "start", dx=8, dy=-12, bold=True)
    ax.label(-2, 2, "(−2, 2)", "compare", 13.5, "start", dx=8, dy=-10, bold=True)
    f.text(618, ax.Y(0) + 14, "u", "ink", 14)
    f.text(ax.X(0) + 14, 26, "v", "ink", 14)
    return f


# -- 13.5 jacobians, hessians and second-order approximation -------------------------


def _motor(f, x, y, r=10):
    """A motor with its axle."""
    f.hollow(x, y, "ink", r)
    f.dot(x, y, "ink", 3)


def _ten(p):
    """Ten to the power p, with a raised exponent."""
    return "10" + str(p).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")) if p else "1"


def _pen(a, b, wide=125.0):
    """Where the pen hangs when the strings have the lengths a and b; the depth is counted downwards."""
    x = (a * a - b * b + wide * wide) / (2 * wide)
    return x, math.sqrt(max(a * a - x * x, 0.0))


@figure("mj-wall")
def _():
    f = Fig(620, 390, "Left: a wall with two motors at the upper corners, 125 centimetres apart, and a pen on two strings at 90 to the right and 120 down. Two arrows at the pen point along the strings. Right, enlarged: the asked level line and the drawn line, which hangs 1.3 centimetres lower in the middle.")
    at = lambda x, y: (34 + 2.15 * x, 40 + 2.15 * y)  # noqa: E731
    f.rect(*at(-8, -8), 141 * 2.15, 158 * 2.15, "muted", None, 1.2)
    (x1, y1), (x2, y2), (px, py) = at(0, 0), at(125, 0), at(90, 120)
    f.line(x1, y1, px, py, "path", 2.4)
    f.line(x2, y2, px, py, "path", 2.4)
    f.text(*at(42, 68), "a = 150", "path", 14, "end", bold=True)
    f.text(*at(101, 66), "b = 125", "path", 14, "end", bold=True)
    f.line(*at(50, 120), *at(90, 120), "done", 3)
    f.line(px, py, *at(90 + 0.6 * 21, 120 + 0.8 * 21), "active", 3, arrow=True)
    f.line(px, py, *at(90 - 0.28 * 21, 120 + 0.96 * 21), "active", 3, arrow=True)
    _motor(f, x1, y1)
    _motor(f, x2, y2)
    f.dot(px, py, "ink", 5.5)
    f.text(*at(62.5, -1), "125 cm", "ink", 13)
    ax = _panel(f, (376, 96, 216, 190), (50, 90), (-1.6, 0.4), (10, 0.5), (50, 60, 70, 80, 90), ())
    ax.seg(50, 0, 90, 0, "done", 3)
    ends = (math.hypot(50, 120), math.hypot(75, 120)), (150.0, 125.0)
    pts = []
    for i in range(61):
        t = i / 60
        x, y = _pen(*(p + t * (q - p) for p, q in zip(*ends)))
        pts.append((ax.X(min(max(x, 50), 90)), ax.Y(120 - y)))
    f.poly(pts, "compare", None, 3)
    ax.label(70, 0, "asked", "done", 14, dy=-12, bold=True)
    ax.label(70, -1.317, "drawn", "compare", 14, dy=16, bold=True)
    for v, s in ((0, "0"), (-1, "−1 cm")):
        f.text(368, ax.Y(v), s, "muted", 12, "end")
    f.text(484, 72, "the belly, enlarged", "ink", 14, bold=True)
    f.text(484, 318, "cm from the left motor", "ink", 13)
    return f


@figure("mj-net")
def _():
    f = Fig(470, 420, "Arcs around two motors at the upper corners, every 10 centimetres of string. Near the line between the motors their cells are long and thin, further down nearly square, and at the bottom a little flattened.")
    k = 3.0
    at = lambda x, y: (47 + k * x, 34 + k * y)  # noqa: E731
    for colour, turn in (("path", False), ("done", True)):
        for r in range(20, 190, 10):
            pts, runs = [], []
            for i in range(1441):
                t = math.pi * i / 1440
                x, y = r * math.cos(t), r * math.sin(t)
                if turn:
                    x = 125 - x
                if 0 <= x <= 125 and 0 <= y <= 120:
                    pts.append(at(x, y))
                elif pts:
                    runs.append(pts)
                    pts = []
            runs.append(pts)
            for run in runs:
                if len(run) > 1:
                    f.poly(run, colour, None, 1.3)
    f.rect(*at(0, 0), 125 * k, 120 * k, "muted", None, 1)
    for x in (0, 125):
        _motor(f, *at(x, 0), 9)
    f.text(235, 14, "thin cells: danger", "compare", 14, bold=True)
    f.text(235, 408, "wide cells: safe", "ink", 14, bold=True)
    return f


@figure("mj-side")
def _():
    f = Fig(540, 250, "A long string from a motor on the left to a point. A step s at a right angle to it leads to a new end. An arc with the old length around the motor cuts the new string; the small piece beyond the arc is marked s squared over 2r.")
    ox, oy, r, s = 40, 196, 400, 150
    f.line(ox, oy, ox + r, oy, "path", 2.8)
    f.line(ox, oy, ox + r, oy - s, "path", 2.8)
    f.line(ox + r, oy, ox + r, oy - s, "active", 3.2, arrow=True)
    arc = [(ox + r * math.cos(t / 60), oy - r * math.sin(t / 60)) for t in range(0, 23)]
    f.poly(arc, "muted", None, 2.4, dash=True)
    far = math.hypot(r, s)
    cx, cy = ox + r * r / far, oy - r * s / far
    f.line(cx, cy, ox + r, oy - s, "compare", 6)
    _motor(f, ox, oy, 9)
    f.text(ox + 210, oy + 18, "r", "path", 16, bold=True)
    f.text(ox + r + 16, oy - 70, "s", "active", 16, "start", bold=True)
    f.text(ox + r - 44, oy - s + 2, "about s²/(2r)", "compare", 15, "end", bold=True)
    return f


@figure("mj-loader")
def _():
    f = Fig(620, 290, "The upper end of an arm, twice. Left: the arm gets 2 metres longer at the same angle, and the crate goes 1 metre to the right and 1.7 metres up. Right: the arm gets half a metre longer and turns down a little, and the crate goes 1 metre to the right at the same height.")
    k = 40
    for ox, (r, t), colour, head in ((20, (22.0, math.radians(60)), "compare", "angle held"), (330, (20.5, math.radians(60) - 0.0433), "done", "height held")):
        at = lambda x, y, ox=ox: (ox + k * (x - 6.8), 262 - k * (y - 13.6))  # noqa: E731
        end = lambda r, t: (r * math.cos(t), r * math.sin(t))  # noqa: E731
        cut = lambda r, t: (13.6 / math.tan(t), 13.6)  # noqa: E731
        a, old, new = math.radians(60), end(20, math.radians(60)), end(r, t)
        f.line(*at(6.9, old[1]), *at(13.4, old[1]), "muted", 1.4, dash=True)
        f.line(*at(*cut(20, a)), *at(*old), "path", 7)
        f.line(*at(*cut(r, t)), *at(*new), colour, 3)
        f.line(*at(old[0], old[1] - 1.6), *at(new[0], old[1] - 1.6), "ink", 2, arrow=True)
        f.text(at(new[0], 0)[0] + 10, at(0, old[1] - 1.6)[1], "1 m", "ink", 14, "start", bold=True)
        f.line(*at(old[0], old[1] - 0.25), *at(old[0], old[1] - 1.9), "muted", 1.2)
        f.line(*at(new[0], new[1] - 0.25), *at(new[0], old[1] - 1.9), "muted", 1.2)
        for place, c in ((old, "path"), (new, colour)):
            x, y = at(*place)
            f.rect(x - 9, y - 9, 18, 18, c, c, 2)
        f.text(ox + 140, 14, head, colour, 15, bold=True)
        x, y = at(*new)
        f.text(x + 18, y - 14, "r = 22, 60°" if colour == "compare" else "r = 20.5, 57.5°", colour, 14, "start", bold=True)
        x, y = at(*old)
        f.text(x - 18, y - 14, "r = 20, 60°", "path", 14, "end", bold=True)
    return f


@figure("mj-roof")
def _():
    f = Fig(500, 340, "A roof in space over a square floor, drawn with two families of straight lines. Two opposite corners are high, the other two touch the floor.")
    s = _Space(f, 250, 226, 17, ex=(0.92, 0.36), ey=(0.92, -0.36), ez=(0, -1.25))
    roof = lambda x, y: 3 + x * y / 12  # noqa: E731
    corners = ((-6, -6), (6, -6), (6, 6), (-6, 6))
    for (x1, y1), (x2, y2) in zip(corners, corners[1:] + corners[:1]):
        s.seg((x1, y1, 0), (x2, y2, 0), "muted", 1.4, dash=True)
    for x, y in ((6, 6), (-6, -6)):
        s.seg((x, y, 0), (x, y, 6), "muted", 1.6)
    for i in range(-6, 7):
        s.seg((i, -6, roof(i, -6)), (i, 6, roof(i, 6)), "path", 1.9)
        s.seg((-6, i, roof(-6, i)), (6, i, roof(6, i)), "done", 1.9)
    return f


@figure("mj-digits")
def _():
    f = Fig(520, 310, "The error against the step r, both in powers of ten. From the right it falls in a straight line down to about ten to the minus eight, and further to the left it rises again in jumps.")
    ax = _panel(f, (70, 26, 420, 226), (-15, 0), (-9, 1), (1, 1), (), ())
    grad = lambda a, b: ((a * b - 3) * b, (a * b - 3) * a)  # noqa: E731
    pts = []
    for i in range(0, 57):
        p = -14 + i / 4
        r = 10**p
        g = [(u - v) / r for u, v in zip(grad(2 + r, 1 - r), grad(2.0, 1.0))]
        pts.append((p, math.log10(max(math.hypot(g[0], g[1] + 3), 1e-9))))
    for (u, v), (w, z) in zip(pts, pts[1:]):
        ax.seg(u, v, w, z, "active", 2.2)
    for v in (-15, -10, -5, 0):
        f.text(ax.X(v), ax.Y(-9) + 16, _ten(v), "muted", 12.5)
    for v in (-8, -4, 0):
        f.text(62, ax.Y(v), _ten(v), "muted", 12.5, "end")
    f.text(280, 298, "the step r", "ink", 13.5)
    f.text(14, 12, "the error", "ink", 13.5, "start")
    ax.label(-0.3, -6.5, "step too large", "ink", 14, "end", bold=True)
    ax.label(-14.6, -6.5, "digits run out", "ink", 14, "start", bold=True)
    return f


# -- 13.6 implicit and inverse functions ---------------------------------------------


def _levels(ax, fn, levels, colour, width=1.5, dash=False, box=None, cells=80):
    """Contour lines of a function over the whole panel, clipped to it."""
    _contour(ax, fn, levels, colour=colour, width=width, cells=cells, dash=dash, box=box)


@figure("mk-taps")
def _():
    f = Fig(620, 330, "Two planes with the hot flow to the right and the cold flow upwards. Left, the old heater: the solid lines of equal temperature and the dashed lines of equal flow are the same falling lines. Right, the modern heater: the temperature lines fan out from the corner and cross the dashed falling lines everywhere.")
    for x0, name in ((44, "old heater"), (354, "modern heater")):
        ax = _panel(f, (x0, 44, 236, 236), (0, 12), (0, 12), (2, 2), (0, 4, 8, 12), (0, 4, 8, 12))
        f.text(x0 + 118, 18, name, "ink", 15, bold=True)
        old = name == "old heater"
        lines = [(t, max(0, t - 12), min(12, t)) for t in (6, 8, 10, 12, 15)]
        for total, a, b in lines:
            if old:
                ax.seg(a, total - a, b, total - b, "path", 7)
        for total, a, b in lines:
            ax.seg(a, total - a, b, total - b, "active", 2.2, dash=True)
            if old:
                at = max(a, 0) + 1.6
                _plate(f, ax.X(at), ax.Y(total - at), f"{10 + 300 / total:g}°", "path", 12.5)
        if name != "old heater":
            for t in (20, 30, 38, 45, 52):
                k = (60 - t) / (t - 10)
                end = (12, 12 * k) if k <= 1 else (12 / k, 12)
                ax.seg(0, 0, *end, "path", 2.4 if t != 38 else 3.4)
                q = 0.86
                _plate(f, ax.X(end[0] * q), ax.Y(end[1] * q), f"{t}°", "path", 12.5)
            ax.dot(5.6, 4.4, "ink", size=5.5)
        f.text(x0 - 34, 34, "cold", "ink", 13, "start")
    f.text(162, 316, "hot, litres a minute", "ink", 13)
    f.text(472, 316, "hot, litres a minute", "ink", 13)
    return f


@figure("mk-loop")
def _():
    f = Fig(420, 190, "From the printer an arrow with the rate 1 goes to A. From A a bent arrow with 0.4 goes to B, and from B a bent arrow with 0.5 goes back to A.")
    p, a, b = (40, 95), (180, 95), (360, 95)
    _road(f, p, a, "+3", "compare", side=1)
    _road(f, a, b, "0.4", "path", side=1, bend=46)
    _road(f, b, a, "0.5", "path", side=1, bend=46)
    f.hollow(*p, "compare", 19)
    f.text(*p, "P", "compare", 15, bold=True)
    _stop(f, *a, "A")
    _stop(f, *b, "B")
    f.text(40, 128, "printer", "ink", 13)
    return f


@figure("mk-bike")
def _():
    f = Fig(520, 310, "The speed at 240 watts against the slope in per cent, from minus 2 to 8. The curve falls from 13.9 at minus 2 through 10 at zero to 3.4 at 8 per cent, and flattens. A straight line touches it at zero and falls by 1.25 for each per cent.")
    ax = _panel(f, (56, 26, 430, 230), (-2, 8), (0, 15), (1, 2.5), (-2, 0, 2, 4, 6, 8), (0, 5, 10, 15))

    def speed(s):
        low, high = 0.1, 40.0
        for _ in range(60):
            v = (low + high) / 2
            if 0.2 * v**3 + 800 * (s / 100 + 0.005) * v < 240:
                low = v
            else:
                high = v
        return low

    ax.plot(speed, "path", 3.2, (-2, 8))
    ax.seg(-2, 12.5, 6, 2.5, "active", 2.4, dash=True)
    ax.dot(0, 10, "ink")
    ax.label(0.3, 10.6, "10 m/s", "ink", 13.5, "start", dy=-6)
    ax.label(5.6, speed(5.6), "true speed", "path", 14, "middle", dy=-18, bold=True)
    ax.label(3.3, 5.6, "by the rate", "active", 14, "end", dy=14, bold=True)
    f.text(14, 12, "speed, metres per second", "ink", 13, "start")
    f.text(271, 298, "slope of the road, per cent", "ink", 13)
    return f


@figure("mk-crank")
def _():
    f = Fig(600, 330, "Left: a wheel with a crank pointing straight up and a rod in the same line going up from it. Right: the distance x against the angle from minus 90 to 90 degrees, a hill with its top at 30; a level line at 28 cuts it at two angles, one on each side.")
    k, cx, cy = 8.0, 110, 262
    f.hollow(cx, cy, "muted", 46)
    f.hollow(cx, cy, "ink", 5)
    f.line(cx, cy, cx, cy - 5 * k, "active", 5)
    f.line(cx, cy - 5 * k, cx, cy - 30 * k, "path", 4)
    f.dot(cx, cy - 5 * k, "ink", 5)
    f.dot(cx, cy - 30 * k, "ink", 6)
    f.text(cx + 56, cy + 4, "crank 5", "active", 14, "start", bold=True)
    f.text(cx + 16, cy - 17 * k, "rod 25", "path", 14, "start", bold=True)
    f.text(cx - 16, 26, "pedal", "ink", 14, "end", bold=True)
    for s in (-1, 1):
        a = [(cx + s * 58 * math.sin(t / 20), cy - 58 * math.cos(t / 20)) for t in range(8, 21)]
        f.poly(a, "compare", None, 2.4)
        f.head(*a[-3], *a[-1], "compare", 9)
    ax = _panel(f, (300, 40, 270, 230), (-90, 90), (24, 31), (30, 1), (-90, -45, 0, 45, 90), (24, 26, 28, 30))
    x = lambda t: 5 * math.cos(math.radians(t)) + math.sqrt(625 - 25 * math.sin(math.radians(t)) ** 2)  # noqa: E731
    ax.plot(x, "path", 3.2, (-90, 90))
    low, high = 0.0, 90.0
    for _ in range(50):
        m = (low + high) / 2
        low, high = (m, high) if x(m) > 28 else (low, m)
    ax.seg(-90, 28, 90, 28, "compare", 2, dash=True)
    for s in (-1, 1):
        ax.dot(s * low, 28, "compare", size=5.5)
    ax.dot(0, 30, "active", size=5.5)
    f.text(306, 24, "x in centimetres", "ink", 13, "start")
    f.text(435, 314, "angle of the crank, degrees", "ink", 13)
    return f


@figure("mk-field")
def _():
    f = Fig(400, 340, "The plane of the sides a and b. A falling line for 40 metres of fence. Three hyperbolas: 84 and 96 cross the line twice, 100 touches it at the point (10, 10).")
    ax = _panel(f, (48, 26, 300, 260), (4, 16), (4, 16), (2, 2), (4, 8, 12, 16), (4, 8, 12, 16))
    for area, colour, width in ((84, "muted", 2.2), (96, "path", 2.6), (100, "active", 3)):
        ax.plot(lambda a, area=area: area / a, colour, width, (max(4, area / 16), 16))
    ax.seg(4, 16, 16, 4, "done", 3)
    for a in (8, 12):
        ax.dot(a, 20 - a, "path", size=5.5)
    for a in (6, 14):
        ax.dot(a, 20 - a, "ink", size=5)
    ax.dot(10, 10, "active", size=6)
    ax.label(16, 100 / 16, "100", "active", 13.5, "start", dx=8, dy=-6, bold=True)
    ax.label(16, 84 / 16, "84", "ink", 13.5, "start", dx=8, dy=8)
    ax.label(10.4, 10.4, "(10, 10)", "active", 14, "start", dx=4, dy=-12, bold=True)
    ax.label(12.2, 8.4, "(12, 8)", "path", 14, "start", dx=6, dy=-8, bold=True)
    f.text(198, 326, "side a, metres", "ink", 13)
    f.text(14, 12, "side b, metres", "ink", 13, "start")
    return f


@figure("mk-odd")
def _():
    f = Fig(600, 220, "Three small planes. First a loop that crosses itself at the origin. Second a curve that ends in a tip at the origin and opens to the right. Third a single dot at the origin.")
    for i, name in enumerate(("a crossing", "a tip", "one point")):
        ax = _plane(f, (18 + 196 * i, 38, 172, 160), (-1.3, 1.5), (-1.3, 1.3), 1)
        f.text(18 + 196 * i + 86, 16, name, "ink", 14.5, bold=True)
        if i == 0:
            for s in (-1, 1):
                pts = [(x, s * x * math.sqrt(x + 1)) for x in (-1 + j / 100 for j in range(0, 186))]
                f.poly([(ax.X(x), ax.Y(y)) for x, y in pts if abs(y) <= 1.3], "path", None, 3)
        elif i == 1:
            for s in (-1, 1):
                f.poly([(ax.X(x), ax.Y(s * x**1.5)) for x in (j / 100 for j in range(0, 119))], "path", None, 3)
        ax.dot(0, 0, "active", size=6)
    return f


@figure("mk-best")
def _():
    f = Fig(520, 330, "The plane with lambda from 0 to 2 to the right and the weight w from 0 to 5 upwards. A thick falling curve from 4 at lambda 0 to 1.33 at lambda 2, with contour lines of the training loss that are upright where they cross it. A dashed level line at w = 3 meets the curve at one third.")
    ax = _panel(f, (56, 26, 420, 250), (0, 2), (0, 5), (0.25, 1), (0, 0.5, 1, 1.5, 2), (0, 1, 2, 3, 4, 5))
    loss = lambda lam, w: 0.5 * (w - 4) ** 2 + 0.5 * lam * w * w  # noqa: E731
    _contour(ax, loss, [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5, 8, 10], colour="muted", width=1.5, cells=80)
    ax.seg(0, 3, 2, 3, "done", 2.6, dash=True)
    ax.plot(lambda lam: 4 / (1 + lam), "path", 3.6, (0, 2))
    ax.dot(1, 2, "ink", size=5.5)
    ax.dot(1 / 3, 3, "active", size=6.5)
    ax.label(1.0, 2, "λ = 1", "ink", 14, "start", dx=6, dy=-13, bold=True)
    _plate(f, ax.X(0.62), ax.Y(3.33), "best: λ = 1/3", "active", 14)
    _plate(f, ax.X(1.62), ax.Y(3.33), "new examples want 3", "done", 13.5)
    _plate(f, ax.X(1.7), ax.Y(1.15), "w*(λ)", "path", 14.5)
    f.text(14, 12, "weight w", "ink", 13.5, "start")
    f.text(266, 318, "punishment λ", "ink", 13.5)
    return f


# -- 13.7 maxima, minima and saddles -------------------------------------------------


def _mountains(x, y):
    """Two villages, two summits, one pass: the height in hundreds of metres."""
    return 12 + 4 * x * y * (x * x + y * y - 4)


def _shore(fn, level, centre, reach, sign=1, steps=120):
    """The closed line of equal height around a hollow (sign 1) or a summit (sign -1)."""
    pts = []
    for i in range(steps + 1):
        t = 2 * math.pi * i / steps
        low, high = 0.0, reach
        for _ in range(40):
            m = (low + high) / 2
            if sign * (fn(centre[0] + m * math.cos(t), centre[1] + m * math.sin(t)) - level) < 0:
                low = m
            else:
                high = m
        pts.append((centre[0] + low * math.cos(t), centre[1] + low * math.sin(t)))
    return pts


@figure("ms-road")
def _():
    f = Fig(430, 400, "A square map. Closed rings around two villages in the lower left and the upper right, and around two summits in the other corners. Two thick straight lines cross in the middle. A diagonal road joins the villages through the crossing.")
    ax = _panel(f, (48, 24, 340, 340), (-1.4, 1.4), (-1.4, 1.4), (0.7, 0.7), (-1.4, -0.7, 0, 0.7, 1.4), (-1.4, -0.7, 0, 0.7, 1.4))
    _contour(ax, _mountains, [6, 8, 10], colour="path", width=1.6, cells=80)
    _contour(ax, _mountains, [14, 16, 18], colour="compare", width=1.6, cells=80)
    ax.seg(-1.4, 0, 1.4, 0, "ink", 3)
    ax.seg(0, -1.4, 0, 1.4, "ink", 3)
    ax.seg(-1, -1, 1, 1, "active", 4.5)
    for x, y in ((1, 1), (-1, -1)):
        _stop(f, ax.X(x), ax.Y(y), "V", "path", r=13)
    for x, y in ((1, -1), (-1, 1)):
        _stop(f, ax.X(x), ax.Y(y), "S", "compare", r=13)
    f.dot(ax.X(0), ax.Y(0), "ink", 6.5)
    _plate(f, ax.X(0.3), ax.Y(-0.11), "1,200 m", "ink", 14)
    f.text(218, 392, "east, in units of 5 km", "ink", 13)
    f.text(14, 14, "north", "ink", 13, "start")
    return f


@figure("ms-flood")
def _():
    f = Fig(600, 250, "Three square maps. Left: two separate lakes around the villages. Middle: the two lakes fill two opposite quarters and touch in the middle. Right: everything is water except two islands around the summits.")
    for i, (level, name) in enumerate(((10, "1,000 m"), (12, "1,200 m"), (14, "1,400 m"))):
        ax = _Open(f, (14 + 196 * i, 34, 180, 180), (-1.4, 1.4), (-1.4, 1.4))
        put = lambda pts, ax=ax: [(ax.X(max(-1.4, min(1.4, x))), ax.Y(max(-1.4, min(1.4, y)))) for x, y in pts]
        f.text(14 + 196 * i + 90, 18, "water at " + name, "ink", 14, bold=True)
        x0, y0, s = 14 + 196 * i, 34, 180
        if level == 10:
            f.rect(x0, y0, s, s, "warn", "warn", 0.1)
            for c in ((1, 1), (-1, -1)):
                f.poly(put(_shore(_mountains, level, c, 0.95)), "path", "solid-path", 1.2)
        elif level == 12:
            f.rect(x0, y0, s, s, "warn", "warn", 0.1)
            for a, b in ((0, 1.4), (-1.4, 0)):
                f.rect(ax.X(a), ax.Y(b), s / 2, s / 2, "path", "solid-path", 1.2)
            f.dot(ax.X(0), ax.Y(0), "ink", 6)
        else:
            f.rect(x0, y0, s, s, "path", "solid-path", 0.1)
            for c in ((1, -1), (-1, 1)):
                f.poly(put(_shore(_mountains, level, c, 1.0, -1)), "warn", "warn", 1.2)
        for x, y in ((1, -1), (-1, 1)):
            f.text(ax.X(x), ax.Y(y) + 5, "S", "ink", 14, bold=True)
        f.rect(x0, y0, s, s, "muted", None, 1.2)
    f.text(300, 238, "dark: water, light: land", "ink", 13)
    return f


@figure("ms-pool")
def _():
    f = Fig(470, 402, "The plane of the two prices from 5 to 14. Slanted oval rings around the point (10, 12). Two straight lines cross at (7.1, 9.4), below and to the left of the centre of the rings. A third point marks today's prices, 8 and 9.")
    ax = _panel(f, (52, 36, 370, 320), (5, 14), (7, 15), (1, 1), (6, 8, 10, 12, 14), (8, 10, 12, 14))
    takings = lambda a, b: 104 * a + 160 * b - 10 * a * a - 10 * b * b + 8 * a * b  # noqa: E731
    _contour(ax, takings, [1300, 1350, 1400, 1440, 1470], colour="muted", width=1.7, cells=80)
    ax.seg((104 + 28) / 20, 7, (104 + 60) / 20, 15, "path", 3)
    ax.seg(5, 9, 14, 10.8, "done", 3)
    ax.dot(10, 12, "active", size=7)
    ax.dot(680 / 96, 904 / 96, "compare", size=6.5)
    ax.dot(8, 9, "ink", size=5.5)
    _plate(f, ax.X(10.1), ax.Y(12.55), "together: 1,480", "active", 14)
    _plate(f, ax.X(8.95), ax.Y(8.2), "each for itself: 1,388", "compare", 14)
    _plate(f, ax.X(8.65), ax.Y(8.95), "today", "ink", 13)
    _plate(f, ax.X(7.85), ax.Y(13.9), "morning's answer", "path", 13)
    _plate(f, ax.X(12.4), ax.Y(10.05), "evening's answer", "done", 13)
    f.text(237, 392, "price in the morning a, euros", "ink", 13)
    f.text(14, 14, "price in the evening b, euros", "ink", 13, "start")
    return f


@figure("ms-plaster")
def _():
    f = Fig(420, 330, "Two parabolas from the middle upwards, one three times as steep as the other. The strip between them is shaded. Three straight lines through the middle start outside of the strip and enter it later. A dashed curve runs inside the strip.")
    ax = _Open(f, (24, 24, 372, 270), (-1, 1), (-0.35, 1.1))
    for s in (-1, 1):
        outer = [(s * x, x * x) for x in (i / 60 for i in range(61))]
        inner = [(s * x, 3 * x * x) for x in (i / 60 for i in range(37))]
        ring = outer + [(s * 1, 1.1), (s * (1.1 / 3) ** 0.5, 1.1)] + inner[::-1]
        f.poly([(ax.X(x), ax.Y(y)) for x, y in ring], "compare", "compare", 0.1)
    ax.plot(lambda x: x * x, "compare", 3, (-1, 1))
    ax.plot(lambda x: 3 * x * x, "compare", 3, (-((1.1 / 3) ** 0.5), (1.1 / 3) ** 0.5))
    ax.plot(lambda x: 2 * x * x, "active", 3, (-(0.55**0.5), 0.55**0.5), dash=True)
    for m in (0.3, 0.8, -0.5):
        end = min(1, 1.1 / abs(m)) * (1 if m > 0 else -1)
        ax.seg(-0.35 / abs(m) * (1 if m > 0 else -1) if 0.35 / abs(m) < 1 else -(1 if m > 0 else -1), m * (-0.35 / abs(m) * (1 if m > 0 else -1) if 0.35 / abs(m) < 1 else -(1 if m > 0 else -1)), end, m * end, "path", 2)
    ax.dot(0, 0, "ink", size=6.5)
    _plate(f, ax.X(0), ax.Y(0.62), "higher", "ink", 14)
    _plate(f, ax.X(0.42), ax.Y(-0.24), "higher", "ink", 14)
    _plate(f, ax.X(-0.78), ax.Y(0.98), "lower", "compare", 14)
    _plate(f, ax.X(0.78), ax.Y(0.98), "lower", "compare", 14)
    f.text(210, 318, "between y = x² and y = 3x²", "ink", 13.5)
    return f


@figure("ms-map")
def _():
    f = Fig(470, 360, "A map with closed rings around A in the west, around B in the east and around C in the south. D lies between A and B, where the lines bend away in four directions. E lies in the northwest and F in the east, each on a slope.")
    ax = _Open(f, (14, 14, 442, 332), (-3.2, 3.2), (-2.6, 2.2))

    def ground(x, y):
        up = 1.0 * math.exp(-((x + 1.4) ** 2 + (y - 0.5) ** 2) / 1.3) + 0.9 * math.exp(-((x - 1.4) ** 2 + (y - 0.5) ** 2) / 1.3)
        return up - 0.75 * math.exp(-(x**2 + (y + 1.5) ** 2) / 0.9)

    for i, level in enumerate((-0.6, -0.45, -0.3, -0.15, 0.03, 0.15, 0.3, 0.45, 0.6, 0.75, 0.9)):
        _contour(ax, ground, [level], colour="path", width=0.8 + 0.3 * i, cells=90)
    for name, x, y in (("A", -1.4, 0.5), ("B", 1.4, 0.5), ("C", 0, -1.5), ("D", 0, 0.62), ("E", -2.35, 1.35), ("F", 2.55, 0.1)):
        f.circle(ax.X(x), ax.Y(y), 12, "ink", "active", 1.6)
        f.text(ax.X(x), ax.Y(y) + 5, name, "ink", 14, bold=True)
    return f


@figure("ms-net")
def _():
    f = Fig(420, 370, "The plane of the two weights from -1.4 to 1.4. Closed rings around (1, 0) and (-1, 0). A summit in the middle, and saddles above and below it at (0, 1) and (0, -1), where a line of equal error crosses itself.")
    ax = _panel(f, (48, 22, 330, 300), (-1.5, 1.5), (-1.4, 1.4), (0.5, 0.5), (-1, 0, 1), (-1, 0, 1))
    loss = lambda x, y: 4 * (1 - x * x) ** 2 + (1 - y * y) ** 2 + 5 * x * x * y * y  # noqa: E731
    _contour(ax, loss, [1.2, 1.7, 2.5, 3.3], colour="path", width=1.5, cells=90)
    _contour(ax, loss, [4.5, 4.9, 6, 9, 13], colour="muted", width=1.5, cells=90)
    _contour(ax, loss, [4.0005], colour="done", width=2.8, cells=90)
    for x in (-1, 1):
        ax.dot(x, 0, "path", size=6.5)
        ax.dot(0, x, "done", size=6.5)
        _plate(f, ax.X(x), ax.Y(-0.17), "1", "path", 15)
        _plate(f, ax.X(0.13), ax.Y(x * 1.0), "4", "done", 15)
    ax.dot(0, 0, "compare", size=6.5)
    _plate(f, ax.X(0.13), ax.Y(0.12), "5", "compare", 15)
    f.text(213, 360, "weight x", "ink", 13)
    f.text(14, 12, "weight y", "ink", 13, "start")
    return f


# -- 13.8 constraints and Lagrange multipliers ---------------------------------------


def _exam(a, b):
    """Points for a hours of mathematics and b hours of history."""
    return 12 * math.sqrt(max(a, 0)) + 16 * math.sqrt(max(b, 0))


@figure("lg-hours")
def _():
    f = Fig(430, 410, "Axes from 0 to 30. A falling straight line from 25 on one axis to 25 on the other. Four curves bend towards the origin. The third one touches the line in one marked point, the two lower ones cut it twice, the highest one stays away from it. Two arrows leave the marked point in the same direction.")
    ax = _panel(f, (48, 30, 340, 340), (0, 30), (0, 30), (5, 5), (0, 5, 10, 15, 20, 25, 30), (0, 5, 10, 15, 20, 25, 30))
    _contour(ax, _exam, [80, 90, 110], colour="path", width=1.8, cells=90)
    _contour(ax, _exam, [100], colour="done", width=3, cells=90)
    ax.seg(0, 25, 25, 0, "ink", 3.4)
    ax.seg(9, 16, 14.2, 21.2, "done", 3, arrow=True)
    ax.seg(9, 16, 12, 19, "ink", 3.4, arrow=True)
    f.dot(ax.X(9), ax.Y(16), "active", 7)
    _plate(f, ax.X(17.2), ax.Y(21.4), "∇P", "done", 15, True)
    _plate(f, ax.X(10), ax.Y(19.8), "∇g", "ink", 15, True)
    for level, a in ((80, 25.2), (90, 26.4), (100, 27.4), (110, 28.4)):
        b = ((level - 12 * math.sqrt(a)) / 16) ** 2
        _plate(f, ax.X(a), ax.Y(b), str(level), "done" if level == 100 else "path", 13, level == 100)
    f.text(218, 404, "a, hours of mathematics", "ink", 13)
    f.text(14, 18, "b, hours of history", "ink", 13, "start")
    return f


@figure("lg-price")
def _():
    f = Fig(520, 300, "A curve that rises ever more slowly from 0 to 126 points over 0 to 40 hours. At 25 hours and 100 points a straight line touches it, with a small slope triangle: 5 hours to the right, 10 points up.")
    ax = _panel(f, (56, 30, 430, 216), (0, 40), (0, 140), (5, 20), (0, 5, 10, 15, 20, 25, 30, 35, 40), (0, 20, 40, 60, 80, 100, 120, 140))
    ax.plot(lambda c: 20 * math.sqrt(max(c, 0)), "path", 3)
    ax.seg(10, 70, 40, 130, "active", 2.2, dash=True)
    ax.seg(25, 100, 30, 100, "ink", 2)
    ax.seg(30, 100, 30, 110, "ink", 2)
    f.dot(ax.X(25), ax.Y(100), "active", 6.5)
    _plate(f, ax.X(27.5), ax.Y(90), "5 hours", "ink", 13)
    _plate(f, ax.X(33.6), ax.Y(103), "10 points", "ink", 13)
    f.text(271, 290, "c, hours in all", "ink", 13)
    f.text(14, 16, "V, points of the best plan", "ink", 13, "start")
    return f


@figure("lg-power")
def _():
    f = Fig(520, 320, "Three rising straight lines over the power from 0 to 350 megawatts: plant A from 20 euros, plant B from 10 euros and steeper, plant C from 50 euros. A level line at 50 euros meets A at 300 megawatts and B at 200, and starts at the beginning of C.")
    ax = _panel(f, (56, 30, 430, 236), (0, 350), (0, 80), (50, 10), (0, 50, 100, 150, 200, 250, 300, 350), (0, 20, 40, 60, 80))
    ax.seg(0, 50, 350, 50, "active", 2.4, dash=True)
    ax.seg(0, 20, 350, 55, "path", 3.2)
    ax.seg(0, 10, 350, 80, "compare", 3.2)
    ax.seg(0, 50, 300, 80, "warn", 3.2)
    for x, colour in ((300, "path"), (200, "compare")):
        ax.seg(x, 0, x, 50, colour, 1.8, dash=True)
        f.dot(ax.X(x), ax.Y(50), colour, 6.5)
    f.dot(ax.X(0), ax.Y(50), "warn", 6.5)
    _plate(f, ax.X(70), ax.Y(34), "A", "path", 16, True)
    _plate(f, ax.X(70), ax.Y(16), "B", "compare", 16, True)
    _plate(f, ax.X(100), ax.Y(67), "C", "warn", 16, True)
    _plate(f, ax.X(325), ax.Y(44.5), "λ = 50", "active", 14, True)
    f.text(271, 310, "power of the plant, megawatts", "ink", 13)
    f.text(14, 16, "euros for the next megawatt", "ink", 13, "start")
    return f


@figure("lg-rest")
def _():
    f = Fig(520, 250, "Two drawings of a curve through a point with an upright arrow for the gradient of g. Left: the gradient of f leans to the right, and its rest along the curve is drawn as an arrow. Right: both gradients point in one direction, and there is no rest.")
    for i, (gx, title) in enumerate(((78, "not yet the best place"), (0, "the best place"))):
        ox, oy = 120 + 262 * i, 176
        f.text(ox + 10, 20, title, "ink", 14, bold=True)
        f.poly([(ox + 10 * t, oy + 0.32 * t * t) for t in [k / 2 for k in range(-21, 25)]], "ink", None, 3)
        f.line(ox, oy, ox + gx, oy - 116, "path", 3.4, arrow=True)
        f.line(ox, oy, ox, oy - 62, "ink", 3.4, arrow=True)
        if gx:
            f.line(ox, oy, ox + gx, oy, "active", 3.4, arrow=True)
            f.line(ox + gx, oy, ox + gx, oy - 116, "muted", 1.6, dash=True)
            f.text(ox + gx + 6, oy - 10, "r", "active", 16, "start", bold=True)
        f.dot(ox, oy, "ink", 6)
        f.text(ox + gx + 10, oy - 116, "∇f", "path", 16, "start", bold=True)
        f.text(ox - 10, oy - 48, "∇g", "ink", 16, "end", bold=True)
        f.text(ox - 60, oy + 50, "g = c", "ink", 14)
    return f


@figure("lg-map")
def _():
    f = Fig(430, 410, "Circles around the crossing of the axes. A curve shaped like a wide cup comes down from the upper left, passes the point B, reaches its lowest point C on the vertical axis, passes D, and goes up to the upper right. A and E are its ends.")
    ax = _panel(f, (48, 24, 340, 340), (-3.4, 3.4), (-3.4, 3.4), (1, 1), (-3, -2, -1, 0, 1, 2, 3), (-3, -2, -1, 0, 1, 2, 3))
    for r2 in (1, 2, 3, 4, 6, 8, 11):
        r = math.sqrt(r2) * 50
        f.circle(ax.X(0), ax.Y(0), r, "path", None, 1.7 if r2 not in (3, 4) else 2.6)
    ax.plot(lambda x: 0.5 * x * x - 2, "ink", 3.6, (-2.9, 2.9))
    f.dot(ax.X(0), ax.Y(0), "path", 5)
    s = math.sqrt(2)
    for x, name, dx, dy in ((-2.9, "A", 16, 4), (-s, "B", -15, 14), (0, "C", 0, 22), (s, "D", 15, 14), (2.9, "E", -16, 4)):
        y = 0.5 * x * x - 2
        f.dot(ax.X(x), ax.Y(y), "active", 6.5)
        _plate(f, ax.X(x) + dx, ax.Y(y) + dy, name, "active", 16, True)
    f.text(218, 404, "x", "ink", 14)
    f.text(18, 194, "y", "ink", 14)
    return f


@figure("lg-water")
def _():
    f = Fig(430, 320, "Three columns side by side. The ground of the first is 1 high, of the second 2, of the third 5. Water fills the first two up to the level 4.5. The third sticks out of the water.")
    ax = _panel(f, (48, 30, 350, 240), (0, 3), (0, 6), (1, 1), (), (0, 1, 2, 3, 4, 5, 6))
    for i, n in enumerate((1, 2, 5)):
        x0, w = ax.X(i), ax.X(1) - ax.X(0)
        if n < 4.5:
            f.rect(x0, ax.Y(4.5), w, ax.Y(n) - ax.Y(4.5), "path", "path", 1.2)
            f.text(x0 + w / 2, (ax.Y(n) + ax.Y(4.5)) / 2 + 5, f"{4.5 - n:g}", "path", 16, bold=True)
        f.rect(x0, ax.Y(n), w, ax.Y(0) - ax.Y(n), "ink", "muted", 1.6)
        f.text(x0 + w / 2, ax.Y(n / 2) + 5, f"noise {n}", "ink", 14)
        f.text(x0 + w / 2, 290, f"channel {i + 1}", "ink", 13)
    ax.seg(0, 4.5, 3, 4.5, "active", 2.4, dash=True)
    _plate(f, ax.X(2.5), ax.Y(4.5) - 0, "level 4.5", "active", 14, True)
    f.text(14, 16, "noise plus power", "ink", 13, "start")
    return f


@figure("lg-spiral")
def _():
    f = Fig(430, 410, "A chain of steps from the origin down to minus 1 and then in a narrowing loop around the point (1, minus 1). A second chain goes from the origin to the upper left and leaves the picture.")
    ax = _panel(f, (48, 24, 340, 340), (-2, 2), (-2, 2), (0.5, 0.5), (-2, -1, 0, 1, 2), (-2, -1, 0, 1, 2))
    for sign, colour, steps in ((1, "done", 16), (-1, "warn", 3)):
        s = lam = 0.0
        for k in range(steps):
            a, b = -lam, lam + sign * 0.5 * (s - 1)
            ax.seg(s, lam, a, b, colour, 2.6, arrow=k < 6)
            s, lam = a, b
            if k < 6:
                f.dot(ax.X(s), ax.Y(lam), colour, 4)
    f.dot(ax.X(0), ax.Y(0), "ink", 6)
    f.hollow(ax.X(1), ax.Y(-1), "active", 9)
    _plate(f, ax.X(-1.0), ax.Y(0.72), "both downhill", "warn", 14, True)
    _plate(f, ax.X(1.05), ax.Y(-1.62), "λ uphill", "done", 14, True)
    _plate(f, ax.X(0.36), ax.Y(0.16), "start", "ink", 13)
    f.text(218, 404, "s = x + y", "ink", 14)
    f.text(18, 194, "λ", "ink", 15)
    return f


# -- 13.9 convexity and gradient descent ---------------------------------------------


def _walk(step, start, n):
    """The places of a search: start, step(start), ..."""
    pts = [start]
    for _ in range(n):
        pts.append(step(*pts[-1]))
    return pts


def _trail(ax, pts, colour, width=2.6, arrows=3, r=3.4):
    """A search drawn as straight pieces with dots."""
    for i, (p, q) in enumerate(zip(pts, pts[1:])):
        ax.seg(*p, *q, colour, width, arrow=i < arrows)
    for p in pts[1:]:
        ax.f.dot(ax.X(p[0]), ax.Y(p[1]), colour, r)


@figure("gd-nights")
def _():
    f = Fig(560, 560, "Three maps with long flat ellipses. In the first, a path drops from the upper right to the long axis and then creeps along it. In the second, a zigzag gets narrower. In the third, a zigzag gets wider.")
    blur = lambda x, y: 0.5 * (x * x + 9 * y * y)
    for i, (k, colour, n, word) in enumerate(((0.1, "done", 12, "k = 0.1"), (0.2, "active", 14, "k = 0.2"), (0.23, "warn", 13, "k = 0.23"))):
        ax = _panel(f, (46, 30 + 178 * i, 490, 132), (-1, 10), (-2.9, 2.9), (1, 1), (0, 2, 4, 6, 8, 10), (-2, 0, 2))
        _contour(ax, blur, [2, 8, 18, 32, 50], colour="path", width=1.3, cells=260)
        pts = _walk(lambda x, y, k=k: (x - k * x, y - 9 * k * y), (9.0, 1.0), n)
        _trail(ax, pts, colour)
        f.dot(ax.X(9), ax.Y(1), "ink", 5.5)
        f.text(536, 20 + 178 * i, word, colour, 14, "end", bold=True)
    f.text(14, 18, "y, second screw", "ink", 13, "start")
    f.text(291, 548, "x, first screw", "ink", 13)
    return f


@figure("gd-string")
def _():
    f = Fig(560, 260, "Left: a bowl-shaped curve with a string between two of its points, above the curve everywhere. Right: a curve with two hollows of different depth and a string that cuts through the hill between them.")
    left = lambda x: 0.32 * x * x + 0.25 * x + 0.6
    right = lambda x: 0.16 * (x * x - 3.2) ** 2 + 0.32 * x + 1.0
    for i, (fn, a, b, title) in enumerate(((left, -2.2, 1.9, "convex"), (right, -1.95, 2.1, "not convex"))):
        ax = _Open(f, (20 + 275 * i, 34, 245, 210), (-2.7, 2.7), (0, 3.6))
        f.text(20 + 275 * i + 122, 20, title, "ink", 14, bold=True)
        ax.plot(fn, "path", 3.2, (-2.55, 2.55))
        ax.seg(a, fn(a), b, fn(b), "active", 2.8)
        for x in (a, b):
            f.dot(ax.X(x), ax.Y(fn(x)), "active", 5.5)
        lows = [min((k / 100 for k in range(lo, hi)), key=fn) for lo, hi in (((-250, 250),) if i == 0 else ((-250, 0), (0, 250)))]
        for x in lows:
            f.dot(ax.X(x), ax.Y(fn(x)), "done", 6)
    return f


@figure("gd-units")
def _():
    f = Fig(560, 250, "Left: long ellipses. An arrow against the gradient starts at a point and misses the centre. Right: the same landscape with circles. The arrow against the gradient points straight at the centre.")
    for i, (w, title) in enumerate(((9, "the second screw in y"), (1, "the second screw in z = 3y"))):
        ax = _Open(f, (20 + 275 * i, 34, 245, 210), (-3.5, 3.5), (-3, 3))
        f.text(20 + 275 * i + 122, 20, title, "ink", 14, bold=True)
        _contour(ax, lambda x, y, w=w: 0.5 * (x * x + w * y * y), [0.4, 1.6, 3.6], colour="path", width=1.8, cells=100)
        x, y = 2.2, (0.5 if w == 9 else 1.5)
        n = math.hypot(x, w * y)
        size = 1.9 if w == 9 else math.hypot(x, y) - 0.14
        ax.seg(x, y, x - size * x / n, y - size * w * y / n, "active", 3.2, arrow=True)
        f.dot(ax.X(x), ax.Y(y), "active", 5.5)
        f.dot(ax.X(0), ax.Y(0), "done", 5.5)
    return f


@figure("gd-clocks")
def _():
    f = Fig(560, 300, "Left: very narrow slanted ellipses. A path jumps to and fro across them near the start and then creeps along the valley. Right: circles, and one arrow from the start to the centre.")
    t1 = [1, 2, 3, 4, 5]
    t2 = [(t - 3) / math.sqrt(2) for t in t1]
    nests = [4, 7, 8, 11, 15]
    err = lambda u, v, clock: sum((u + v * t - y) ** 2 for t, y in zip(clock, nests)) / 10
    low = err(1.2, 2.6, t1)
    ax = _panel(f, (46, 34, 216, 216), (-3, 6), (-1, 8), (1, 1), (-2, 0, 2, 4, 6), (0, 2, 4, 6, 8))
    _contour(ax, lambda u, v: err(u, v, t1), [low + d for d in (0.25, 2, 8, 24)], colour="path", width=1.4, cells=120)
    pts = _walk(lambda u, v: (u - sum(u + v * t - y for t, y in zip(t1, nests)) / 30, v - sum(t * (u + v * t - y) for t, y in zip(t1, nests)) / 30), (0.0, 0.0), 40)
    _trail(ax, pts, "active", 1.8, 2, 2.4)
    f.dot(ax.X(0), ax.Y(0), "ink", 5)
    f.dot(ax.X(1.2), ax.Y(2.6), "done", 5.5)
    ax = _panel(f, (324, 34, 216, 216), (-3, 15), (-7, 11), (2, 2), (0, 5, 10, 15), (-5, 0, 5, 10))
    v = 2.6 * math.sqrt(2)
    _contour(ax, lambda a, b: 0.5 * ((a - 9) ** 2 + (b - v) ** 2), [2, 10, 24, 47.3], colour="path", width=1.4, cells=100)
    ax.seg(0, 0, 9 - 0.4, v - 0.16, "active", 2.6, arrow=True)
    f.dot(ax.X(0), ax.Y(0), "ink", 5)
    f.dot(ax.X(9), ax.Y(v), "done", 5.5)
    f.text(154, 20, "clock B", "ink", 14, bold=True)
    f.text(432, 20, "clock D", "ink", 14, bold=True)
    f.text(154, 290, "u", "ink", 14)
    f.text(432, 290, "u", "ink", 14)
    f.text(20, 24, "v", "ink", 14)
    f.text(298, 24, "v", "ink", 14)
    return f


@figure("gd-logs")
def _():
    f = Fig(560, 330, "Four curves over 60 steps, on a logarithmic scale. A falls in a straight line to the bottom. B falls quickly and then along a line with a small slope. C falls at first and then rises in a straight line. D falls and then stays level.")
    ax = _panel(f, (58, 26, 480, 250), (0, 60), (0, 7), (10, 1), (0, 10, 20, 30, 40, 50, 60), ())
    for p in range(-4, 4):
        f.text(50, ax.Y(p + 4) + 4, {0: "1", 1: "10", 2: "100", 3: "1,000"}.get(p, f"0.{'0' * (-p - 1)}1"), "muted", 12, "end")
    curves = (
        ("A", "done", lambda n: 100 * 0.78**n, 20, 1),
        ("B", "path", lambda n: 95 * 0.6**n + 5 * 0.965**n, 40, 1),
        ("C", "warn", lambda n: 100 * 0.8**n + 0.0008 * 1.27**n, 48, 1),
        ("D", "compare", lambda n: 90 * 0.72**n + 10, 33, 1),
    )
    for name, colour, fn, at, _side in curves:
        pts = [(n, math.log10(fn(n)) + 4) for n in range(61)]
        for (a, p), (b, q) in zip(pts, pts[1:]):
            if q >= 0 and p >= 0 and q <= 7 and p <= 7:
                ax.seg(a, p, b, q, colour, 3)
        _plate(f, ax.X(at), ax.Y(math.log10(fn(at)) + 4), name, colour, 16, True)
    f.text(298, 318, "steps", "ink", 13)
    f.text(14, 16, "error", "ink", 13, "start")
    return f


@figure("gd-edge")
def _():
    f = Fig(560, 330, "A falling curve, the hyperbola xy = 1, for x from 2.3 to 3.15. A zigzag path begins near x = 3, crosses the curve again and again with growing swings while it moves to the left, and closes on the curve near x = 2.55.")
    ax = _panel(f, (56, 26, 480, 250), (2.3, 3.15), (-0.1, 0.9), (0.1, 0.1), (2.4, 2.6, 2.8, 3), (0, 0.2, 0.4, 0.6, 0.8))
    pts = _walk(lambda x, y: (x - 0.25 * (x * y - 1) * y, y - 0.25 * (x * y - 1) * x), (3.0, 0.3), 64)
    for (a, b), (c, d) in zip(pts, pts[1:]):
        ax.seg(a, b, c, d, "active", 1.5)
    for a, b in pts[1:]:
        f.dot(ax.X(a), ax.Y(b), "active", 2.6)
    ax.plot(lambda x: 1 / x, "path", 3)
    f.dot(ax.X(3), ax.Y(0.3), "ink", 5.5)
    f.dot(ax.X(pts[-1][0]), ax.Y(pts[-1][1]), "done", 6.5)
    _plate(f, ax.X(3.07), ax.Y(0.2), "start", "ink", 13, True)
    _plate(f, ax.X(2.46), ax.Y(0.31), "at rest", "done", 13, True)
    f.text(296, 318, "x", "ink", 14)
    f.text(18, 20, "y", "ink", 14)
    return f


# -- 13.10 derivatives with respect to vectors and matrices --------------------------


def _slab(f, x, y, w, h, name, size, colour, bold=True):
    """A matrix as a rectangle with its name inside and its size below."""
    f.rect(x, y, w, h, colour, colour, 2)
    f.text(x + w / 2, y + h / 2 + 6, name, colour, 16, bold=bold)
    f.text(x + w / 2, y + h + 20, size, "ink", 12)


@figure("dm-shapes")
def _():
    f = Fig(560, 250, "Rectangles in a row. A tall narrow result is equal to a flat wide table times, in brackets, a tall wide table times a narrow column minus a tall narrow column.")
    top = 40
    _slab(f, 20, top, 20, 64, "", "3 by 1", "done")
    f.text(30, top - 12, "∇E/2", "done", 15, bold=True)
    f.text(62, top + 38, "=", "ink", 20)
    _slab(f, 86, top, 150, 64, "Xᵀ", "3 by 8", "path")
    f.text(256, top + 42, "(", "ink", 34)
    _slab(f, 274, top, 64, 150, "X", "8 by 3", "path")
    _slab(f, 352, top, 20, 64, "", "3 by 1", "active")
    f.text(362, top - 12, "w", "active", 15, bold=True)
    f.text(398, top + 38, "−", "ink", 20)
    _slab(f, 424, top, 20, 150, "", "8 by 1", "compare")
    f.text(434, top - 12, "y", "compare", 15, bold=True)
    f.text(466, top + 42, ")", "ink", 34)
    return f


@figure("dm-back")
def _():
    f = Fig(560, 290, "Two suitcases on the left, three weighings on the right, joined by four lines. Above, the arrows point to the right and the weights 15 and 13 become the forecasts 15, 13 and 28. Below, the arrows point to the left and the gap minus 3 goes to both suitcases.")
    for i, title in enumerate(("forwards: Xw", "backwards: Xᵀr")):
        x0 = 20 + 280 * i
        f.text(x0 + 120, 18, title, "ink", 14, bold=True)
        letters = [(x0 + 34, 96), (x0 + 34, 200)]
        cases = [(x0 + 196, 62), (x0 + 196, 148), (x0 + 196, 234)]
        links = ((0, 0), (1, 1), (0, 2), (1, 2))
        for a, b in links:
            (x1, y1), (x2, y2) = letters[a], cases[b]
            n = math.hypot(x2 - x1, y2 - y1)
            ux, uy = (x2 - x1) / n, (y2 - y1) / n
            p, q = (x1 + 25 * ux, y1 + 25 * uy), (x2 - 27 * ux, y2 - 27 * uy)
            live = i == 0 or b == 2
            if i == 0:
                f.line(*p, *q, "path", 2.4, arrow=True)
            else:
                f.line(*q, *p, "warn" if live else "muted", 2.8 if live else 1.4, arrow=True)
        words = (("15", "13"), ("15", "13", "28")) if i == 0 else (("−3", "−3"), ("0", "0", "−3"))
        for (x, y), s in zip(letters, words[0]):
            f.circle(x, y, 22, "active", "active", 2)
            f.text(x, y + 5, s, "active", 15, bold=True)
        for (x, y), s in zip(cases, words[1]):
            f.circle(x, y, 22, "compare", "compare", 2)
            f.text(x, y + 5, s, "compare", 15, bold=True)
    f.text(54, 278, "suitcases", "ink", 13)
    f.text(216, 278, "weighings", "ink", 13)
    f.text(334, 278, "pulls", "ink", 13)
    f.text(496, 278, "gaps", "ink", 13)
    return f


@figure("dm-outer")
def _():
    f = Fig(430, 250, "A column with the gaps minus 4 and minus 2 stands beside a table. A row with the inputs 1, 0 and 3 lies above it. Each cell of the table holds the product of its gap and its input: minus 4, 0, minus 12 and minus 2, 0, minus 6.")
    gaps, inputs = (-4, -2), (1, 0, 3)
    s = lambda v: str(v).replace("-", "−")
    f.text(245, 20, "input", "path", 14, bold=True)
    f.text(56, 98, "gap", "warn", 14, bold=True)
    for j, x in enumerate(inputs):
        f.rect(140 + 74 * j, 32, 64, 40, "path", "path", 2)
        f.text(172 + 74 * j, 58, s(x), "path", 17, bold=True)
    for i, r in enumerate(gaps):
        f.rect(66, 110 + 58 * i, 56, 48, "warn", "warn", 2)
        f.text(94, 140 + 58 * i, s(r), "warn", 17, bold=True)
        for j, x in enumerate(inputs):
            f.rect(140 + 74 * j, 110 + 58 * i, 64, 48, "ink", None, 1.6)
            f.text(172 + 74 * j, 140 + 58 * i, s(r * x), "ink", 17)
    f.text(245, 242, "gradient of the table W", "ink", 14)
    return f


@figure("dm-net")
def _():
    f = Fig(560, 250, "Four boxes in a row: x, s, h and z, joined by arrows to the right named W1, phi and W2. Below them arrows to the left: the gap d at z, then W2 transposed, then phi prime, giving d1 at s. Under each table stands its gradient, gap times input.")
    xs = (40, 200, 360, 510)
    for x, name in zip(xs, ("x", "s", "h", "z")):
        f.rect(x - 24, 40, 48, 44, "path", "path", 2)
        f.text(x, 68, name, "path", 17, bold=True)
    for a, b, name in zip(xs, xs[1:], ("W₁", "φ", "W₂")):
        f.line(a + 28, 62, b - 28, 62, "path", 2.6, arrow=True)
        f.text((a + b) / 2, 50, name, "ink", 15, bold=True)
    f.rect(486, 130, 48, 44, "warn", "warn", 2)
    f.text(510, 158, "d", "warn", 17, bold=True)
    f.rect(176, 130, 48, 44, "warn", "warn", 2)
    f.text(200, 158, "d₁", "warn", 17, bold=True)
    f.line(510, 88, 510, 126, "warn", 2, dash=True)
    f.line(482, 152, 384, 152, "warn", 2.6, arrow=True)
    f.text(434, 142, "W₂ᵀ", "ink", 15, bold=True)
    f.line(364, 152, 228, 152, "warn", 2.6, arrow=True)
    f.text(296, 142, "∘ φ′", "ink", 15, bold=True)
    f.text(434, 214, "∇ = d hᵀ", "done", 16, bold=True)
    f.text(120, 214, "∇ = d₁ xᵀ", "done", 16, bold=True)
    f.text(280, 242, "gap behind the table times input before it", "ink", 13)
    return f


@figure("dm-bells")
def _():
    f = Fig(430, 420, "Ellipses around the point 3.3, 1.3 in the plane of the two loudnesses. One path of dots goes from (1, 1) to the centre. Another path starts on the vertical axis at (0, 1) and goes up to (0, 3), where it stays.")
    ax = _panel(f, (48, 34, 340, 340), (-0.6, 5), (-0.6, 5), (1, 1), (0, 1, 2, 3, 4, 5), (0, 1, 2, 3, 4, 5))
    err = lambda a, b: (a - 3) ** 2 + (a + b - 5) ** 2 + (b - 1) ** 2
    _contour(ax, err, [0.6, 1.5, 4, 8, 13, 17, 25], colour="path", width=1.5, cells=110)

    def step(a, b):
        return a * 8 / (2 * a + b), b * 6 / (a + 2 * b)

    _trail(ax, _walk(step, (1.0, 1.0), 9), "done", 2.8, 1, 4)
    ax.seg(0, 1, 0, 2.86, "warn", 3.4, arrow=True)
    f.dot(ax.X(0), ax.Y(3), "warn", 6.5)
    for p in ((1, 1), (0, 1)):
        f.dot(ax.X(p[0]), ax.Y(p[1]), "ink", 5.5)
    f.dot(ax.X(10 / 3), ax.Y(4 / 3), "active", 6)
    _plate(f, ax.X(0) + 38, ax.Y(3) - 4, "stuck", "warn", 14, True)
    _plate(f, ax.X(10 / 3) + 18, ax.Y(4 / 3) + 26, "best", "active", 14, True)
    f.text(218, 414, "loudness of the first bell", "ink", 13)
    f.text(14, 14, "second bell", "ink", 13, "start")
    return f


# -- 13.11 double and triple integrals -------------------------------------------


@figure("di-roof")
def _():
    f = Fig(580, 372, "A body over a floor of six by four metres. Its top is low along the front and the left edge and rises to the far right corner. One upright slice across the body is filled.")
    s = _Space(f, 54, 252, 58, ex=(0.96, 0.24), ey=(0.62, -0.5), ez=(0.0, -1.0))
    top = lambda x, y: (60 + 5 * x * y) / 60 * 0.82  # noqa: E731
    s.area([(0, 0, 0), (6, 0, 0), (6, 4, 0), (0, 4, 0)], "muted")
    for p, q in (((0, 4, 0), (6, 4, 0)), ((0, 0, 0), (0, 4, 0))):
        s.seg(p, q, "muted", 1.2, dash=True)
    s.seg((0, 4, 0), (0, 4, top(0, 4)), "muted", 1.2, dash=True)
    s.seg((6, 4, 0), (6, 4, top(6, 4)), "path", 2)
    x = 3.6
    s.area([(x, 0, 0), (x, 4, 0), (x, 4, top(x, 4)), (x, 0, top(x, 0))], "active", 2.4)
    for i in range(7):
        s.seg((i, 0, top(i, 0)), (i, 4, top(i, 4)), "path", 1.5)
    for j in range(5):
        s.seg((0, j, top(0, j)), (6, j, top(6, j)), "path", 1.5)
    for p, q in (((0, 0, 0), (6, 0, 0)), ((6, 0, 0), (6, 4, 0)), ((0, 0, 0), (0, 0, top(0, 0))), ((6, 0, 0), (6, 0, top(6, 0)))):
        s.seg(p, q, "path", 2)
    s.seg((x, 0, 0), (x, 0, top(x, 0)), "active", 2.8)
    s.label((3, 0, 0), "x, from west to east", "ink", 13.5, dx=-96, dy=30)
    s.label((6, 2, 0), "y", "ink", 14, dx=20, dy=12)
    s.label((6, 4, top(6, 4)), "180 kg/m²", "path", 13.5, "end", dx=-2, dy=-12)
    s.label((0, 0, top(0, 0)), "60 kg/m²", "path", 13.5, "end", dx=12, dy=-20)
    s.label((x, 0, 0), "the strip at x", "active", 13.5, dx=0, dy=24, bold=True)
    return f


def _tri(f, box, xs, ys):
    ax = _Open(f, box, (-0.5, 6.7), (-0.5, 4.6))
    ax.seg(-0.3, 0, 6.6, 0, "muted", 1.3, arrow=True)
    ax.seg(0, -0.3, 0, 4.5, "muted", 1.3, arrow=True)
    f.poly([(ax.X(0), ax.Y(0)), (ax.X(6), ax.Y(0)), (ax.X(6), ax.Y(4))], "path", "path", 2.2, closed=True)
    return ax


@figure("di-canopy")
def _():
    f = Fig(680, 292, "Two pictures of the same triangle with the corners (0, 0), (6, 0) and (6, 4). On the left an upright strip runs from the lower edge to the slanted edge. On the right a level strip runs from the slanted edge to the right edge.")
    a = _tri(f, (14, 34, 310, 220), (), ())
    b = _tri(f, (358, 34, 310, 220), (), ())
    for k in (1, 2, 3, 5):
        a.seg(k, 0, k, 2 * k / 3, "muted", 1)
    a.seg(4, 0, 4, 8 / 3, "active", 3.4, arrow=True)
    for k in (0.7, 1.4, 2.8, 3.4):
        b.seg(1.5 * k, k, 6, k, "muted", 1)
    b.seg(3.15, 2.1, 6, 2.1, "done", 3.4, arrow=True)
    f.text(a.X(4), a.Y(0) + 18, "enters at y = 0", "active", 13.5)
    f.text(a.X(3.8), a.Y(3.25), "leaves at y = 2x/3", "active", 13.5, "end")
    f.text(b.X(2.85), b.Y(2.55), "enters at x = 3y/2", "done", 13.5, "end")
    f.text(b.X(6) - 2, b.Y(0) + 18, "leaves at x = 6", "done", 13.5, "end")
    f.text(a.X(3), 16, "first dy, then dx", "ink", 14, bold=True)
    f.text(b.X(3), 16, "first dx, then dy", "ink", 14, bold=True)
    f.text(a.X(3), 284, "strips from x = 0 to x = 6", "ink", 13.5)
    f.text(b.X(3), 284, "strips from y = 0 to y = 4", "ink", 13.5)
    return f


@figure("di-swap")
def _():
    f = Fig(660, 306, "The triangle with the corners (0, 0), (0, 1) and (1, 1), twice. On the left it is cut into upright strips from the diagonal to the top. On the right it is cut into level strips from the left edge to the diagonal, with the value of the function written beside each.")
    for k, x0 in enumerate((40, 350)):
        ax = _Open(f, (x0, 36, 220, 220), (0, 1), (0, 1))
        f.poly([(ax.X(0), ax.Y(0)), (ax.X(0), ax.Y(1)), (ax.X(1), ax.Y(1))], "path", "path", 2.2, closed=True)
        for i in range(8):
            u = (i + 0.5) / 8
            here = i == 4
            c, w = (("active" if k == 0 else "done"), 3.2) if here else ("muted", 1.4)
            if k == 0:
                ax.seg(u, u, u, 1, c, w, arrow=here)
            else:
                ax.seg(0, u, u, u, c, w, arrow=here)
        f.text(ax.X(0) - 10, ax.Y(1), "1", "muted", 13, "end")
        f.text(ax.X(0), ax.Y(0) + 17, "0", "muted", 13)
        f.text(ax.X(1), ax.Y(0) + 17, "1", "muted", 13)
        ax.seg(0, 0, 1, 0, "muted", 1.2)
        if k == 0:
            f.text(ax.X(0.5625), ax.Y(0.47), "from x to 1", "active", 13.5, "start")
            f.text(ax.X(0.5), 18, "dy inside: along the strip", "ink", 13.5)
            f.text(ax.X(0.5), 296, "the function changes", "ink", 13.5)
        else:
            for u, t in ((0.9375, "2.41"), (0.5625, "1.37"), (0.1875, "1.04")):
                f.text(ax.X(u) + 12, ax.Y(u), t, "done", 13.5, "start")
            f.text(ax.X(0.5), 18, "dx inside: along the strip", "ink", 13.5)
            f.text(ax.X(0.5), 296, "the function stays the same", "ink", 13.5)
    return f


@figure("di-corner")
def _():
    f = Fig(500, 372, "A corner of space cut off by a slanted plate that meets the three edges at 6, 3 and 2. Inside stands an upright sheet, a triangle, and in the sheet one upright stick from the floor to the plate.")
    s = _Space(f, 176, 208, 58, ex=(0.88, 0.4), ey=(-0.62, 0.62), ez=(0.0, -1.0))
    A, B, C, O = (6, 0, 0), (0, 3 * 0.8, 0), (0, 0, 2 * 1.35), (0, 0, 0)
    q = lambda x, y, z: (x * 0.88, y * 0.8, z * 1.35)  # noqa: E731
    A, B, C = q(6, 0, 0), q(0, 3, 0), q(0, 0, 2)
    for p in (A, B, C):
        s.seg(O, p, "muted", 1.4, dash=True)
    x, y = 2.0, 0.8
    r = 1 - x / 6
    s.area([q(x, 0, 0), q(x, 3 * r, 0), q(x, 0, 2 * r)], "done", 2)
    for i in range(1, 7):
        v = 3 * r * i / 7
        s.seg(q(x, v, 0), q(x, v, 2 * (r - v / 3)), "done", 1)
    s.seg(q(x, y, 0), q(x, y, 2 * (r - y / 3)), "active", 4.6)
    for p, w in ((A, B), (B, C), (C, A)):
        s.seg(p, w, "path", 2.4)
    s.label(A, "6", "ink", 14, dx=14, dy=6)
    s.label(B, "3", "ink", 14, dx=-12, dy=10)
    s.label(C, "2", "ink", 14, dx=-12, dy=-4)
    s.label(q(3.4, 0, 0), "x", "ink", 14, dx=6, dy=-10)
    s.label(q(0, 1.7, 0), "y", "ink", 14, dx=-14, dy=-6)
    s.label(q(0, 0, 1), "z", "ink", 14, dx=-12)
    f.text(292, 60, "the plate", "path", 13.5, "start", bold=True)
    s.label(q(x, 0, 2 * r), "one sheet: dy", "done", 13.5, "start", dx=26, dy=20, bold=True)
    s.label(q(x, y, 0), "one stick: dz", "active", 13.5, "start", dx=26, dy=56, bold=True)
    f.line(*[v + d for v, d in zip(s.P(*q(x, y, 0)), (24, 50))], *[v + d for v, d in zip(s.P(*q(x, y, 0)), (3, 6))], "active", 1.2)
    return f


@figure("di-four")
def _():
    f = Fig(640, 190, "Four small pictures of a rectangle divided into four parts, joined by minus, minus and plus. The first is filled completely, the second only on the left, the third only at the bottom, the fourth only in the lower left part.")
    marks = ("−", "−", "+")
    for k, (w, h, c) in enumerate(((1, 1, "path"), (0.5, 1, "active"), (1, 0.333, "active"), (0.5, 0.333, "done"))):
        x, y, a, b = 12 + 162 * k, 34, 128, 104
        f.rect(x, y + b * (1 - h), a * w, b * h, c, c, 0)
        f.rect(x, y, a, b, "ink", None, 1.6)
        f.line(x + a / 2, y, x + a / 2, y + b, "muted", 1.2)
        f.line(x, y + b * 2 / 3, x + a, y + b * 2 / 3, "muted", 1.2)
        f.rect(x + a / 2, y, a / 2, b * 2 / 3, "ink", None, 2.6)
        f.text(x + a / 2, y + b + 24, ("F(4, 3) = 900", "F(2, 3) = 405", "F(4, 1) = 260", "F(2, 1) = 125")[k], "ink", 13.5)
        if k < 3:
            f.text(x + a + 17, y + b / 2, marks[k], "ink", 20, bold=True)
    f.text(12 + 96, 18, "wanted", "ink", 13.5)
    return f


@figure("di-river")
def _():
    f = Fig(560, 330, "A field between the road y = 0, the curve y = square root of x and the fence x = 4. The part above the height five sixths is shaded. An upright strip runs from the road to the river, a level strip from the river to the fence.")
    ax = _Open(f, (40, 14, 470, 270), (-0.25, 4.6), (-0.25, 2.35))
    k = 60
    edge = [(ax.X(v * v), ax.Y(v)) for v in (2 * i / k for i in range(k + 1))]
    f.poly(edge + [(ax.X(4), ax.Y(0))], "path", "path", 0, closed=True)
    low = 5 / 6
    f.poly([(ax.X(v * v), ax.Y(v)) for v in (low + (2 - low) * i / k for i in range(k + 1))] + [(ax.X(4), ax.Y(low))], "warn", "warn", 0, closed=True)
    ax.plot(math.sqrt, "done", 3.4, (0, 4.5))
    ax.seg(0, 0, 4.5, 0, "ink", 3)
    ax.seg(4, 0, 4, 2, "ink", 2.4)
    ax.seg(2.2, 0, 2.2, math.sqrt(2.2), "path", 3.4, arrow=True)
    ax.seg(1.21, 1.1, 4, 1.1, "active", 3.4, arrow=True)
    f.text(ax.X(1.6), ax.Y(1.72), "the river, y = √x", "done", 14, "end", bold=True)
    f.text(ax.X(1.2), ax.Y(0) + 20, "the road", "ink", 14)
    f.text(ax.X(4) + 10, ax.Y(0.5), "fence", "ink", 14, "start")
    f.text(ax.X(4), ax.Y(0) + 20, "4", "muted", 13)
    f.text(ax.X(3.3), ax.Y(1.42), "above 5 kg", "warn", 13.5, bold=True)
    ax.seg(low * low, low, 4, low, "warn", 1.4, dash=True)
    f.text(ax.X(4) + 10, ax.Y(low) + 1, "y = 5/6", "warn", 13, "start")
    return f


@figure("di-face")
def _():
    f = Fig(282, 236, "The table of the picture with four rows and six columns. In the second row four middle cells are framed, in the third row the four cells below them. Six corner points are marked.")
    rows = ((7, 8, 7, 9, 8, 7), (2, 1, 3, 2, 1, 2), (8, 9, 8, 7, 9, 8), (9, 7, 8, 9, 8, 9))
    x, y, a = 9, 8, 44
    f.rect(x + a, y + a, 4 * a, a, "active", "active", 0)
    f.rect(x + a, y + 2 * a, 4 * a, a, "path", "path", 0)
    for r, row in enumerate(rows):
        for c, v in enumerate(row):
            f.rect(x + a * c, y + a * r, a, a, "muted", None, 1)
            f.text(x + a * (c + 0.5), y + a * (r + 0.5), str(v), "ink", 15)
    f.rect(x + a, y + a, 4 * a, a, "active", None, 2.8)
    f.rect(x + a, y + 2 * a, 4 * a, a, "path", None, 2.8)
    for r in (1, 2, 3):
        for c in (1, 5):
            f.dot(x + a * c, y + a * r, "ink", 6)
    f.text(141, 210, "eyes 7, cheeks 33, feature 26", "ink", 14)
    return f


# -- 13.12 changing variables ----------------------------------------------------


@figure("cv-ash")
def _():
    f = Fig(334, 340, "Closed curves around a crater, seen from above, on a net of squares five kilometres wide. The curves reach much farther to the east than to the west. The outermost is one centimetre, the next three, the innermost ten.")
    ax = _Open(f, (8, 8, 318, 318), (-12.4, 20.4), (-16.4, 16.4))
    for k in range(-15, 21, 5):
        if k >= -10:
            ax.seg(k, -16.4, k, 16.4, "muted", 1)
        if k <= 15:
            ax.seg(-12.4, k, 20.4, k, "muted", 1)
    for h, c in ((1, "path"), (3, "active"), (10, "warn")):
        pts = []
        for i in range(241):
            t = 2 * math.pi * i / 240
            r = max(0.0, 5 * math.log(20 * (1 + 0.8 * math.cos(t)) / h))
            pts.append((ax.X(r * math.cos(t)), ax.Y(r * math.sin(t))))
        f.poly(pts, c, c, 2, closed=True)
    f.line(ax.X(-0.2), ax.Y(-0.6), ax.X(-0.9), ax.Y(-5.6), "ink", 1.2)
    f.dot(ax.X(0), ax.Y(0), "ink", 4.5)
    for x, y, s, c in ((9.6, 10.2, "1 cm", "path"), (6.8, 6.9, "3 cm", "active"), (4.2, 1.2, "10 cm", "warn")):
        f.text(ax.X(x), ax.Y(y), s, c, 13.5, bold=True)
    f.text(ax.X(-0.6), ax.Y(-6.6), "crater", "ink", 13.5)
    ax.seg(-10.5, -13.4, -5.2, -13.4, "ink", 2.4, arrow=True)
    f.text(ax.X(-7.6), ax.Y(-11.9), "wind", "ink", 13.5)
    return f


def _ring(cx, cy, r, a, b, n=40):
    """Points of an arc around (cx, cy) on the paper, angles in degrees, counted upwards."""
    return [(cx + r * math.cos(math.radians(a + (b - a) * i / n)), cy - r * math.sin(math.radians(a + (b - a) * i / n))) for i in range(n + 1)]


@figure("cv-cells")
def _():
    f = Fig(336, 262, "Circles and rays from one point. Two cells between the same two rays are filled, one near the centre and one three times as far away. They are equally long outwards, but the outer one is three times as wide.")
    cx, cy, u = 22, 236, 84
    for r in (0.75, 1.25, 1.75, 2.25, 2.75, 3.25):
        f.poly(_ring(cx, cy, r * u, 0, 62), "muted", None, 1.1)
    for a in (0, 20, 40, 60):
        p = _ring(cx, cy, 3.5 * u, a, a, 1)[0]
        f.line(cx, cy, *p, "muted", 1.1)
    for r, c in ((1, "done"), (3, "active")):
        f.poly(_ring(cx, cy, (r - 0.25) * u, 20, 40) + _ring(cx, cy, (r + 0.25) * u, 40, 20), c, c, 2.6, closed=True)
    f.dot(cx, cy, "ink", 4.5)
    p = _ring(cx, cy, 3.46 * u, 31, 31, 1)[0]
    f.text(p[0] + 4, p[1], "r dθ", "active", 14, "start", bold=True)
    p = _ring(cx, cy, 3 * u, 46, 46, 1)[0]
    f.text(p[0] + 2, p[1] + 2, "dr", "active", 14, bold=True)
    p = _ring(cx, cy, 0.52 * u, 30, 30, 1)[0]
    f.text(p[0], p[1], "dθ", "ink", 13)
    p = _ring(cx, cy, 1 * u, 30, 30, 1)[0]
    f.text(p[0], p[1], "1", "done", 14, bold=True)
    p = _ring(cx, cy, 3 * u, 30, 30, 1)[0]
    f.text(p[0], p[1], "3", "active", 15, bold=True)
    return f


@figure("cv-map")
def _():
    f = Fig(600, 292, "On the left a net of squares with the axes u and v, one small square filled. On the right the bent image of the net. The filled image of the square is nearly a parallelogram, and two arrows along its sides are the columns of the Jacobian matrix times du and dv.")
    go = lambda u, v: (u + 0.16 * v * v, 0.85 * v + 0.22 * u * u - 0.1 * u)  # noqa: E731
    a = _Open(f, (30, 36, 210, 210), (0, 2), (0, 2))
    b = _Open(f, (330, 16, 256, 240), (-0.05, 2.7), (-0.1, 2.48))
    n = 8
    for i in range(n + 1):
        k = 2 * i / n
        a.seg(k, 0, k, 2, "muted", 1.1)
        a.seg(0, k, 2, k, "muted", 1.1)
        for pts in ([go(k, 2 * j / 40) for j in range(41)], [go(2 * j / 40, k) for j in range(41)]):
            f.poly([(b.X(x), b.Y(y)) for x, y in pts], "muted", None, 1.1)
    u, v, d = 1.25, 0.75, 0.5
    f.poly([(a.X(x), a.Y(y)) for x, y in ((u, v), (u + d, v), (u + d, v + d), (u, v + d))], "path", "path", 1, closed=True)
    edge = [go(u + d * j / 10, v) for j in range(11)] + [go(u + d, v + d * j / 10) for j in range(11)] + [go(u + d - d * j / 10, v + d) for j in range(11)] + [go(u, v + d - d * j / 10) for j in range(11)]
    f.poly([(b.X(x), b.Y(y)) for x, y in edge], "path", "path", 1, closed=True)
    a.seg(u, v, u + d, v, "active", 3.2, arrow=True)
    a.seg(u, v, u, v + d, "done", 3.2, arrow=True)
    x, y = go(u, v)
    j1, j2 = (1, 0.44 * u - 0.1), (0.32 * v, 0.85)
    b.seg(x, y, x + d * j1[0], y + d * j1[1], "active", 3.2, arrow=True)
    b.seg(x, y, x + d * j2[0], y + d * j2[1], "done", 3.2, arrow=True)
    p = (x + d * (j1[0] + j2[0]), y + d * (j1[1] + j2[1]))
    b.seg(x + d * j1[0], y + d * j1[1], *p, "ink", 1.6, dash=True)
    b.seg(x + d * j2[0], y + d * j2[1], *p, "ink", 1.6, dash=True)
    f.text(a.X(u + d / 2), a.Y(v) + 15, "du", "active", 14, bold=True)
    f.text(a.X(u) - 15, a.Y(v + d / 2), "dv", "done", 14, bold=True)
    f.text(a.X(1), a.Y(0) + 18, "u", "ink", 14)
    f.text(a.X(0) - 13, a.Y(1), "v", "ink", 14)
    f.text(b.X(x + d * 0.62), b.Y(y + d * 0.1) + 6, "column 1 · du", "active", 13.5, "start", bold=True)
    f.text(b.X(x) - 6, b.Y(y + d * 0.55), "column 2 · dv", "done", 13.5, "end", bold=True)
    f.line(262, 140, 306, 140, "ink", 2.2, arrow=True)
    f.text(a.X(1), 282, "new letters: a net of squares", "ink", 13.5)
    f.text(b.X(1.3), 282, "x and y: the same net, bent", "ink", 13.5)
    return f


@figure("cv-sphere")
def _():
    f = Fig(334, 312, "A ball with a small box at its surface. Two sides of the box lie on lines of longitude and on circles around the axis, the third points outwards. From the axis a dashed line, the radius of the circle, goes to the box.")
    az, el = math.radians(18), math.radians(24)
    s = _Space(f, 150, 162, 134, ex=(-math.sin(az), math.cos(az) * math.sin(el)), ey=(math.cos(az), math.sin(az) * math.sin(el)), ez=(0.0, -math.cos(el)))
    at = lambda r, p, t: (r * math.sin(math.radians(p)) * math.cos(math.radians(t)), r * math.sin(math.radians(p)) * math.sin(math.radians(t)), r * math.cos(math.radians(p)))  # noqa: E731
    front = lambda q: q[0] * math.cos(az) * math.cos(el) + q[1] * math.sin(az) * math.cos(el) + q[2] * math.sin(el) > -0.01  # noqa: E731

    def curve(points, colour, width):
        run = []
        for q in points + [None]:
            if q is not None and front(q):
                run.append(s.P(*q))
            elif len(run) > 1:
                f.poly(run, colour, None, width)
                run = []
            else:
                run = []

    f.circle(150, 162, 134, "path", None, 2)
    for p in (30, 60, 90, 120, 150):
        curve([at(1, p, t) for t in range(0, 364, 4)], "muted", 1)
    for t in range(0, 360, 30):
        curve([at(1, p, t) for p in range(0, 181, 4)], "muted", 1)
    s.seg((0, 0, 0), (0, 0, 1.17), "ink", 1.6, arrow=True)
    p0, p1, t0, t1, r0, r1 = 46, 66, 50, 76, 1.0, 1.22
    s.seg((0, 0, math.cos(math.radians(p0))), at(1, p0, t0), "warn", 1.8, dash=True)
    s.seg((0, 0, 0), at(1, p0, t0), "ink", 1.8)
    arc = lambda r, p: [at(r, p, t0 + (t1 - t0) * i / 12) for i in range(13)]  # noqa: E731
    mer = lambda r, t: [at(r, p0 + (p1 - p0) * i / 12, t) for i in range(13)]  # noqa: E731
    faces = ((arc(r0, p1) + arc(r1, p1)[::-1]), (mer(r0, t1) + mer(r1, t1)[::-1]), (arc(r0, p0) + arc(r1, p0)[::-1]), (mer(r0, t0) + mer(r1, t0)[::-1]), (arc(r1, p0) + mer(r1, t1) + arc(r1, p1)[::-1] + mer(r1, t0)[::-1]))
    for q in faces:
        f.poly([s.P(*v) for v in q], "path", "path", 1.6, closed=True)
    f.poly([s.P(*v) for v in arc(r1, p0)], "warn", None, 3.4)
    f.poly([s.P(*v) for v in mer(r1, t0)], "active", None, 3.4)
    s.seg(at(r0, p0, t0), at(r1, p0, t0), "done", 3.4)
    s.dot((0, 0, 0), "ink", 4)
    f.text(250, 66, "ρ sin φ dθ", "warn", 13.5, "start", bold=True)
    s.label(at(r1, 56, t0), "ρ dφ", "active", 13.5, "start", dx=9, dy=2, bold=True)
    s.label(at(1.11, p0, t0), "dρ", "done", 13.5, "end", dx=-3, dy=-9, bold=True)
    s.label(at(0.34, 21, t0), "φ", "ink", 14, dx=3, dy=0)
    s.label(at(0.5, p0, t0), "ρ", "ink", 14, dx=9, dy=8)
    s.label((0, 0, 1.17), "axis", "ink", 13, "end", dx=-8, dy=4)
    return f


@figure("cv-lake")
def _():
    f = Fig(334, 206, "Two round lakes with 400 points each. On the left the points crowd in the middle. On the right they are evenly spread. A dashed circle with half the radius is drawn in both.")
    rnd = random.Random(12)
    seeds = [(rnd.random(), 2 * math.pi * rnd.random()) for _ in range(400)]
    for k, (name, rule, c) in enumerate((("r = R · U", lambda u: u, "warn"), ("r = R · √U", math.sqrt, "done"))):
        x, y, R = 84 + 166 * k, 88, 78
        inside = 0
        for u, t in seeds:
            r = rule(u)
            inside += r < 0.5
            f.dot(x + R * r * math.cos(t), y - R * r * math.sin(t), c, 1.7)
        f.circle(x, y, R, "path", None, 2)
        f.circle(x, y, R / 2, "ink", None, 1.6, dash=True)
        f.text(x, 180, name, "ink", 14, bold=True)
        f.text(x, 198, f"{inside} of 400 inside", "ink", 13)
    return f


@figure("cv-globe")
def _():
    f = Fig(284, 204, "A globe seen from the side, cut into six bands. The two bands at the equator are the tallest and hold 25 per cent each, the next two 18.3 per cent, the caps at the poles 6.7 per cent.")
    x, y, R = 82, 116, 78
    cuts = [-90, -60, -30, 0, 30, 60, 90]
    colours = ["compare", "path", "active", "active", "path", "compare"]
    f.text(208, 12, "mean", "ink", 13, "end")
    f.text(276, 12, "area", "ink", 13, "end")
    for i in range(6):
        a, b = cuts[i], cuts[i + 1]
        right = _ring(x, y, R, a, b)
        left = [(2 * x - p, q) for p, q in right]
        f.poly(right + left[::-1], colours[i], colours[i], 1.6, closed=True)
        share = (math.sin(math.radians(b)) - math.sin(math.radians(a))) / 2
        m = y - R * (math.sin(math.radians(a)) + math.sin(math.radians(b))) / 2 + (i - 2.5) * -3
        f.text(208, m, f"{('−25', '8', '25', '26', '9', '−12')[i]} °C", "ink", 13.5, "end")
        f.text(276, m, f"{100 * share:.1f} %".replace("25.0", "25"), "ink", 13.5, "end")
    return f


@figure("cv-layer")
def _():
    f = Fig(560, 292, "On the left a square net. On the right its image: the upright lines are still upright and at the same places, but each is stretched and shifted by its own amount, so that the level lines have become waves.")
    s, t = (lambda a: 0.32 * a), (lambda a: 0.55 * math.sin(1.7 * a))
    for k, x0 in enumerate((14, 306)):
        ax = _Open(f, (x0, 14, 240, 240), (-2.1, 2.1), (-3.1, 3.1))
        go = (lambda a, b: (a, b)) if k == 0 else (lambda a, b: (a, b * math.exp(s(a)) + t(a)))
        for i in range(9):
            a = -2 + i / 2
            hot = i in (2, 7)
            c = {2: "active", 7: "done"}.get(i, "muted")
            ax.seg(*go(a, -1.5), *go(a, 1.5), c, 3 if hot else 1.2)
        for j in range(7):
            b = -1.5 + j / 2
            f.poly([(ax.X(p), ax.Y(q)) for p, q in (go(-2 + i / 20, b) for i in range(81))], "path", None, 1.5)
        f.text(ax.X(0), 280, ("before: x₁ to the right, x₂ upwards", "after: y₁ to the right, y₂ upwards")[k], "ink", 13.5)
    f.line(262, 134, 298, 134, "ink", 2.2, arrow=True)
    return f


# -- 13.13 the gaussian integral ----------------------------------------------------


def _bell_at(x, mean=0.0, sigma=1.0):
    return math.exp(-(((x - mean) / sigma) ** 2) / 2) / (sigma * math.sqrt(2 * math.pi))


def _under(ax, fn, a, b, n=60):
    """Points of the area between a curve and the level line at 0."""
    xs = [a + (b - a) * i / n for i in range(n + 1)]
    return [(a, 0)] + [(x, fn(x)) for x in xs] + [(b, 0)]


def _curve(ax, fn, a, b, colour, width=2.4, n=160):
    ax.f.poly([(ax.X(a + (b - a) * i / n), ax.Y(fn(a + (b - a) * i / n))) for i in range(n + 1)], colour, None, width)


@figure("gi-heap")
def _():
    f = Fig(640, 306, "The same round hill twice. On the left it is made of upright slices, one behind the other, all of the same shape and lower towards the front and the back. On the right it is made of rings, and one ring is drawn as an upright wall.")
    hill = lambda x, y: math.exp(-x * x - y * y)  # noqa: E731
    s = _Space(f, 156, 196, 60, ex=(1.0, 0.0), ey=(0.34, -0.36), ez=(0.0, -2.4))
    for i in range(8, -9, -1):
        y = i / 4
        hot = i == -3
        c = "active" if hot else "path"
        f.poly([s.P(x / 20, y, hill(x / 20, y)) for x in range(-38, 39)], c, c, 2.8 if hot else 1.3, closed=True)
    f.text(212, 88, "one slice:", "active", 14, "start", bold=True)
    f.text(212, 108, "e^(−y²) times A", "active", 14, "start", bold=True)
    f.text(156, 272, "slices: all of one shape", "ink", 14, bold=True)
    f.text(156, 294, "together A · A", "ink", 14)
    s = _Space(f, 470, 196, 60, ex=(1.0, 0.0), ey=(0.0, -0.36), ez=(0.0, -2.4))
    for r in (2.0, 1.75, 1.5, 1.25, 1.0, 0.75, 0.5, 0.25):
        ring = [(r * math.cos(t / 30 * math.pi), r * math.sin(t / 30 * math.pi)) for t in range(60)]
        if r == 1.0:
            low = [(r * math.cos(math.pi + t / 30 * math.pi), r * math.sin(math.pi + t / 30 * math.pi)) for t in range(31)]
            f.poly([s.P(*p, 0) for p in low] + [s.P(*p, hill(r, 0)) for p in low[::-1]], "done", "done", 2.4, closed=True)
        f.poly([s.P(*p, hill(r, 0)) for p in ring], "done" if r == 1.0 else "path", "path", 2.8 if r == 1.0 else 1.3, closed=True)
    f.text(530, 84, "one ring:", "done", 14, "start", bold=True)
    f.text(530, 104, "2πr dr · e^(−r²)", "done", 14, "start", bold=True)
    f.text(470, 272, "rings: easy to add", "ink", 14, bold=True)
    f.text(470, 294, "together π", "ink", 14)
    return f


@figure("gi-bells")
def _():
    f = Fig(560, 286, "Three bell curves about the same middle. The narrow one with sigma one half is 0.80 high, the one with sigma 1 is 0.40 high, the wide one with sigma 2 is 0.20 high. On each curve two dots mark the places one sigma from the middle.")
    ax = _Open(f, (20, 14, 520, 236), (-5.2, 5.2), (0, 0.84))
    for sg, c in ((2, "done"), (1, "path"), (0.5, "active")):
        fn = lambda x, sg=sg: _bell_at(x, 0, sg)  # noqa: E731
        f.poly([(ax.X(x), ax.Y(y)) for x, y in _under(ax, fn, -5.2, 5.2, 160)], c, c, 0, closed=True)
        _curve(ax, fn, -5.2, 5.2, c, 2.6, 260)
        for x in (-sg, sg):
            f.dot(ax.X(x), ax.Y(fn(x)), c, 5)
    ax.seg(-5.2, 0, 5.2, 0, "ink", 1.4)
    f.text(ax.X(0.62), ax.Y(0.7), "σ = ½, height 0.80", "active", 14, "start", bold=True)
    f.text(ax.X(1.2), ax.Y(0.33), "σ = 1, height 0.40", "path", 14, "start", bold=True)
    f.text(ax.X(2.5), ax.Y(0.155), "σ = 2, height 0.20", "done", 14, "start", bold=True)
    for k in range(-5, 6):
        ax.seg(k, 0, k, -0.012, "ink", 1.2)
        f.text(ax.X(k), 268, f"{k}".replace("-", "−"), "muted", 13)
    return f


@figure("gi-squeeze")
def _():
    f = Fig(300, 286, "A square with a disc inside that touches its four sides, and a larger disc around it that goes through its four corners.")
    cx, cy, r = 150, 140, 90
    f.circle(cx, cy, r * math.sqrt(2), "done", "done", 2.2)
    f.rect(cx - r, cy - r, 2 * r, 2 * r, "path", "path", 2.6)
    f.circle(cx, cy, r, "active", "active", 2.2)
    f.line(cx, cy, cx + r, cy, "active", 2.2)
    f.text(cx + r / 2, cy - 11, "R", "active", 14, bold=True)
    f.line(cx, cy, cx - r, cy + r, "done", 2.2)
    f.text(cx - r / 2 + 14, cy + r / 2 + 12, "R√2", "done", 14, "start", bold=True)
    f.dot(cx, cy, "ink", 4)
    return f


@figure("gi-train")
def _():
    f = Fig(334, 214, "A bell curve with its top at 1 minute. The part to the right of 5 minutes is filled. It holds 9 per cent of the area.")
    ax = _Open(f, (12, 14, 310, 156), (-9, 13), (0, 0.142))
    fn = lambda x: _bell_at(x, 1, 3)  # noqa: E731
    _curve(ax, fn, -9, 13, "path", 2.6)
    f.poly([(ax.X(x), ax.Y(y)) for x, y in _under(ax, fn, 5, 13)], "warn", "solid-warn", 1, closed=True)
    ax.seg(-9, 0, 13, 0, "ink", 1.4)
    ax.seg(1, 0, 1, fn(1), "muted", 1.4, dash=True)
    ax.seg(5, 0, 5, 0.075, "warn", 2)
    f.text(ax.X(5) + 6, ax.Y(0.078), "9 of 100", "warn", 14, "start", bold=True)
    for k in (-8, -5, -2, 1, 4, 7, 10):
        f.text(ax.X(k), 188, f"{k}".replace("-", "−"), "muted", 13)
    f.text(ax.X(2), 206, "minutes late", "ink", 13)
    return f


@figure("gi-quarter")
def _():
    f = Fig(334, 256, "A square with the side 1 in the corner of the axes. A quarter disc with the radius 1 lies inside it. A second quarter disc with the radius 1.13 has the same area as the square. It leaves out the corner and sticks out at the two axes.")
    ax = _Open(f, (46, 12, 247, 218), (0, 1.36), (0, 1.2))
    big = 2 / math.sqrt(math.pi)
    q = lambda r: [(0, 0)] + [(r * math.cos(i / 40 * math.pi / 2), r * math.sin(i / 40 * math.pi / 2)) for i in range(41)]  # noqa: E731
    pts = lambda v: [(ax.X(x), ax.Y(y)) for x, y in v]  # noqa: E731
    f.poly(pts(q(1)), "warn", "warn", 2.2, closed=True)
    f.poly(pts([(0, 0), (1, 0), (1, 1), (0, 1)]), "path", None, 2.8, closed=True)
    f.poly(pts(q(big)), "done", None, 2.4, closed=True)
    f.text(ax.X(1.02), ax.Y(1.03), "square", "path", 13.5, "start", bold=True)
    f.text(ax.X(0.42), ax.Y(0.42), "0.4965", "warn", 14, bold=True)
    f.text(ax.X(1.14), ax.Y(0.3), "0.5655", "done", 14, "start", bold=True)
    f.text(ax.X(0.5), ax.Y(0) + 17, "x", "ink", 14)
    f.text(ax.X(0) - 14, ax.Y(0.5), "y", "ink", 14)
    return f


@figure("gi-salt")
def _():
    f = Fig(284, 196, "The concentration at the intake is nearly zero for the first hours, rises to 4.8 grams at 28 hours and then falls slowly. A dashed line marks the limit of 5 grams.")
    ax = _Open(f, (34, 12, 240, 140), (0, 96), (0, 5.6))
    fn = lambda t: 0 if t <= 0 else 2000 / math.sqrt(2 * math.pi * 0.1 * 3600 * t) * math.exp(-10000 / (0.2 * 3600 * t))  # noqa: E731
    ax.seg(0, 0, 96, 0, "ink", 1.4)
    ax.seg(0, 0, 0, 5.6, "ink", 1.4)
    ax.seg(0, 5, 96, 5, "warn", 1.8, dash=True)
    _curve(ax, fn, 0, 96, "path", 2.6)
    t = 100000 / 3600
    ax.seg(t, 0, t, fn(t), "active", 1.6, dash=True)
    f.dot(ax.X(t), ax.Y(fn(t)), "active", 5)
    for k in (0, 24, 48, 72, 96):
        f.text(ax.X(k), 169, f"{k}", "muted", 13)
    for k in (0, 5):
        f.text(27, ax.Y(k), f"{k}", "muted", 13, "end")
    f.text(ax.X(48), 187, "hours", "ink", 13)
    f.text(ax.X(58), ax.Y(2.3), "g per m³", "path", 13.5, bold=True)
    return f


@figure("gi-maxwell")
def _():
    f = Fig(284, 204, "A curve that starts at 0, rises to its top at 417 metres per second, falls and runs out near 1,300. A second mark stands at 471. The small part above 1,000 is filled.")
    ax = _Open(f, (8, 12, 268, 146), (0, 1400), (0, 2.15))
    a = 417
    fn = lambda v: 4 / (a**3 * math.sqrt(math.pi)) * v * v * math.exp(-v * v / a / a) * 1000  # noqa: E731
    f.poly([(ax.X(x), ax.Y(y)) for x, y in _under(ax, fn, 1000, 1400)], "warn", "solid-warn", 1, closed=True)
    _curve(ax, fn, 0, 1400, "path", 2.6)
    ax.seg(0, 0, 1400, 0, "ink", 1.4)
    ax.seg(417, 0, 417, fn(417), "active", 1.8, dash=True)
    ax.seg(471, 0, 471, fn(471), "done", 1.8, dash=True)
    f.text(ax.X(400), ax.Y(0.55), "417", "active", 13.5, "end", bold=True)
    f.text(ax.X(490), ax.Y(0.55), "471", "done", 13.5, "start", bold=True)
    f.text(ax.X(1000), ax.Y(0.3), "0.9 %", "warn", 13.5, "start", bold=True)
    for k in (0, 500, 1000):
        f.text(ax.X(k) + (6 if k == 0 else 0), 176, f"{k:,}", "muted", 13)
    f.text(ax.X(700), 194, "metres per second", "ink", 13)
    return f


# -- 13.14 mixed practice ---------------------------------------------------------------------


@figure("mx-glass")
def _():
    f = Fig(344, 210, "Left: a glass seen from the side, tilted until the level surface of the water runs from the rim on the lower side to the middle of the bottom. Right: the round bottom seen from above. A line through its centre cuts it in half. The half towards the lower side is under water, and the water is deepest at the rim.")
    h, r = 150, 32.1
    lean = math.atan2(h, r)
    ux, uy = math.cos(math.pi / 2 - lean), math.sin(math.pi / 2 - lean)
    base = (34, 106)

    def spot(along, side):
        return (base[0] + along * ux + side * uy, base[1] - along * uy + side * ux)

    left, low, rim, top = spot(0, -r), spot(0, r), spot(h, r), spot(h, -r)
    middle = spot(0, 0)
    f.poly([middle, low, rim], "path", "path", 0, closed=True)
    f.line(*middle, *rim, "path", 2.6)
    f.line(*top, *left, "ink", 2.4)
    f.line(*left, *low, "ink", 2.4)
    f.line(*low, *rim, "ink", 2.4)
    f.dot(*middle, "active", 4.5)
    f.text((low[0] + rim[0]) / 2 + 6, (low[1] + rim[1]) / 2 + 18, "h", "ink", 15, bold=True)
    f.text((middle[0] + rim[0]) / 2, middle[1] - 14, "surface", "path", 13)
    f.text(104, 196, "from the side", "muted", 13)
    cx, cy, big = 268, 98, 68
    f.circle(cx, cy, big, "ink", None, 2.2)
    half = [(cx + big * math.cos(math.radians(a)), cy + big * math.sin(math.radians(a))) for a in range(-90, 91, 5)]
    f.poly(half, "path", "path", 0, closed=True)
    f.poly(half, "ink", None, 2.2)
    f.line(cx, cy - big, cx, cy + big, "active", 2.6)
    f.line(cx, cy, cx + 44, cy, "compare", 2.6, arrow=True)
    f.text(cx + 24, cy - 13, "x", "compare", 15, bold=True)
    f.text(cx - 36, cy, "dry", "muted", 13)
    f.text(cx + 32, cy + 26, "water", "path", 13)
    f.text(cx, 196, "from above", "muted", 13)
    return f


@figure("mx-school")
def _():
    f = Fig(292, 246, "A map. Village A with 60 children at the origin, B with 30 children 8 kilometres to the east, C with 40 children 6 kilometres to the north. At A one arrow of length 30 points towards B, one of length 40 towards C. Their sum has the length 50. The centre of gravity lies at 1.85, 1.85, the point 4, 3 in the middle between B and C.")
    ax = _Open(f, (12, 10, 270, 214), (-0.75, 8.75), (-0.9, 6.65))
    ax.seg(0, 0, 8, 0, "muted", 1.2, dash=True)
    ax.seg(0, 0, 0, 6, "muted", 1.2, dash=True)
    ax.seg(8, 0, 0, 6, "muted", 1.2, dash=True)
    k = 0.06
    _arrow(ax, 30 * k, 0, "path", "30", width=3, dy=16, dx=-6)
    _arrow(ax, 0, 40 * k, "path", "40", width=3, dx=-16, dy=6)
    _arrow(ax, 30 * k, 40 * k, "active", "50", width=3, dx=17, dy=-4)
    for x, y, name, dx, dy, anchor in ((0, 0, "A: 60", -4, 22, "middle"), (8, 0, "B: 30", 0, 22, "middle"), (0, 6, "C: 40", 14, -4, "start")):
        f.dot(ax.X(x), ax.Y(y), "ink", 6)
        f.text(ax.X(x) + dx, ax.Y(y) + dy, name, "ink", 14.5, anchor, bold=True)
    f.dot(ax.X(240 / 130), ax.Y(240 / 130), "compare", 5)
    f.text(ax.X(240 / 130) + 11, ax.Y(240 / 130) + 3, "centre of gravity", "compare", 12.5, "start")
    f.dot(ax.X(4), ax.Y(3), "done", 5)
    f.text(ax.X(4) + 11, ax.Y(3) - 7, "(4, 3)", "done", 13, "start")
    return f


@figure("mx-valley")
def _():
    f = Fig(340, 330, "The inner corner of a house seen from above. To the right of the valley line the lines of equal height run to the north, because that roof rises to the east. Above the valley line they run to the east, because that roof rises to the north. The valley goes from the corner in the direction 3 to the east and 4 to the north.")
    ax = _Open(f, (26, 14, 290, 290), (0, 5), (0, 5))
    f.poly([(ax.X(0), ax.Y(0)), (ax.X(5), ax.Y(0)), (ax.X(5), ax.Y(5)), (ax.X(3.75), ax.Y(5))], "path", "path", 0, closed=True)
    f.poly([(ax.X(0), ax.Y(0)), (ax.X(0), ax.Y(5)), (ax.X(3.75), ax.Y(5))], "compare", "compare", 0, closed=True)
    for k in range(1, 8):
        z = 0.5 * k
        x, y = z / 0.8, z / 0.6
        if y <= 5:
            ax.seg(x, y, x, 0, "path", 1.3)
            ax.seg(x, y, 0, y, "compare", 1.3)
        elif x <= 5:
            ax.seg(x, 5, x, 0, "path", 1.3)
    ax.seg(0, 0, 3.75, 5, "active", 4)
    f.rect(ax.X(0), ax.Y(5), 290, 290, "ink", None, 1.6)
    _plate(f, ax.X(3.75), ax.Y(1.45), "0.8 to the east", "path", 14)
    _plate(f, ax.X(1.35), ax.Y(4.15), "0.6 to the north", "compare", 14)
    _plate(f, ax.X(1.98), ax.Y(2.45), "valley", "active", 14)
    f.text(ax.X(2.5), 322, "east", "muted", 13)
    f.text(12, ax.Y(2.5), "N", "muted", 13)
    return f


@figure("mx-ribbon")
def _():
    f = Fig(330, 230, "A parcel with the edges x and y and the height z. One ribbon runs round it lengthwise over the top, down the front and the back and under the bottom. The other runs across.")
    s = _Space(f, 128, 140, 26, ex=(-0.62, 0.42), ey=(0.98, 0.10), ez=(0.0, -1.0))
    x, y, z = 4.4, 6.2, 2.9
    s.area([(x, 0, 0), (x, y, 0), (x, y, z), (x, 0, z)], "path")
    s.area([(0, y, 0), (x, y, 0), (x, y, z), (0, y, z)], "path")
    s.area([(0, 0, z), (x, 0, z), (x, y, z), (0, y, z)], "path")
    for p, q in (((x, 0, 0), (x, y, 0)), ((x, y, 0), (0, y, 0)), ((x, 0, z), (x, y, z)), ((x, y, z), (0, y, z)), ((0, y, z), (0, 0, z)), ((0, 0, z), (x, 0, z)), ((x, 0, 0), (x, 0, z)), ((x, y, 0), (x, y, z)), ((0, y, 0), (0, y, z))):
        s.seg(p, q, "ink", 1.6)
    s.seg((0, y / 2, z), (x, y / 2, z), "active", 4)
    s.seg((x, y / 2, z), (x, y / 2, 0), "active", 4)
    s.seg((x / 2, 0, z), (x / 2, y, z), "active", 4)
    s.seg((x / 2, y, z), (x / 2, y, 0), "active", 4)
    s.label((x, y / 2, 0), "y", "ink", 16, dx=-26, dy=13, bold=True)
    s.label((x / 2, y, 0), "x", "ink", 16, dx=26, dy=20, bold=True)
    s.label((x, 0, z / 2), "z", "ink", 16, dx=-14, bold=True)
    return f


def _biscuit(s, t):
    """The mark of the biscuits of the mixed practice."""
    return 70 + 10 * s + 11 * t - 2 * s * s - 3 * s * t - 2 * t * t


@figure("mx-biscuit")
def _():
    f = Fig(292, 296, "Sugar in steps to the right from −3 to 5, time in minutes upwards from −2 to 6. Long narrow ellipses around the point (1, 2), lying along the falling diagonal. The mark falls to 85, 82 and 77 on them. Along the falling diagonal the ellipses are more than twice as long as across.")
    ax = _panel(f, (30, 12, 252, 242), (-3.4, 5.4), (-1.9, 6), 1, xs=(-2, 0, 2, 4), ys=(0, 2, 4, 6))
    _contour(ax, _biscuit, (85, 82, 77), {85: "active", 82: "path", 77: "path"}, 2.2, cells=110)
    d = 0.09
    ax.seg(1 - d, 2 - d, 1 + d, 2 + d, "done", 2.6)
    ax.seg(1 - d, 2 + d, 1 + d, 2 - d, "done", 2.6)
    for level, along in ((85, 1), (82, 2), (77, 3)):
        _plate(f, ax.X(1 + along), ax.Y(2 - along), str(level), "active" if level == 85 else "path", 13)
    f.text(ax.X(5.4), 286, "sugar, steps of 10 g", "muted", 12.5, "end")
    f.text(36, 22, "minutes", "muted", 12.5, "start")
    return f


@figure("mx-masts")
def _():
    f = Fig(292, 262, "Mast A at 0 and mast B at 3 on a line. A disc with the radius 2 around −1 and a larger disc with the radius 4.24 around −3. Both contain A and not B. The farm at −4 lies outside the small disc and inside the large one.")
    ax = _Open(f, (4, 8, 284, 244), (-7.6, 3.9), (-4.75, 4.8))
    u = ax.X(1) - ax.X(0)
    f.circle(ax.X(-3), ax.Y(0), math.sqrt(18) * u, "compare", "compare", 2.2, dash=True)
    f.circle(ax.X(-1), ax.Y(0), 2 * u, "active", "active", 2.4)
    ax.seg(-7.5, 0, 3.9, 0, "muted", 1.2)
    for x in range(-7, 4):
        ax.seg(x, -0.08, x, 0.08, "muted", 1.2)
    for x, name, colour, dy in ((0, "A", "ink", -17), (3, "B", "ink", -17), (-4, "farm", "ink", -14)):
        f.dot(ax.X(x), ax.Y(0), colour, 4.8)
        f.text(ax.X(x), ax.Y(0) + dy, name, colour, 14, bold=True)
    f.text(ax.X(-1), ax.Y(-0.85), "open", "active", 12.5)
    f.text(ax.X(-3), ax.Y(3.0), "in the town", "compare", 13.5)
    return f


@figure("mx-park")
def _():
    f = Fig(330, 300, "A round park with the gate G at its left edge and the centre M. From G, ways go in seven directions to the opposite edge. The longest goes through M. One of them makes the angle θ with it and has the length 2R times the cosine of θ.")
    cx, cy, r = 172, 142, 122
    f.circle(cx, cy, r, "done", "done", 2)
    g = (cx - r, cy)
    for deg in (-66, -44, -22, 0, 44, 66):
        long = 2 * r * math.cos(math.radians(deg))
        f.line(*g, g[0] + long * math.cos(math.radians(deg)), g[1] - long * math.sin(math.radians(deg)), "path", 1.4)
    a = math.radians(26)
    long = 2 * r * math.cos(a)
    f.line(*g, g[0] + long * math.cos(a), g[1] - long * math.sin(a), "active", 3)
    f.poly([(g[0] + 58 * math.cos(math.radians(k)), g[1] - 58 * math.sin(math.radians(k))) for k in range(0, 27, 2)], "ink", None, 1.6)
    f.text(g[0] + 74 * math.cos(a / 2), g[1] - 74 * math.sin(a / 2) + 1, "θ", "ink", 15, bold=True)
    f.dot(cx, cy, "ink", 5)
    f.text(cx + 4, cy + 18, "M", "ink", 15, bold=True)
    f.dot(*g, "warn", 6)
    f.text(g[0] - 18, g[1], "G", "warn", 16, bold=True)
    f.text(g[0] + long * math.cos(a) + 8, g[1] - long * math.sin(a) - 13, "2R cos θ", "active", 14, bold=True)
    f.text(cx, 288, "R = 300 m", "muted", 13)
    return f


@figure("mx-caravan")
def _():
    f = Fig(292, 312, "The error of the left jack to the right, of the right jack upwards. Lines of equal f are long ellipses along the rising diagonal. A path starts at (0, 10), goes to (8, 10), then down to (8, 6.4), left to (5.12, 6.4) and so on, in smaller and smaller steps towards (0, 0).")
    ax = _panel(f, (26, 12, 256, 256), (-3, 11.4), (-3, 11.4), 2, xs=(0, 4, 8), ys=(0, 4, 8))
    fn = lambda x, y: 10 * x * x - 16 * x * y + 10 * y * y
    _contour(ax, fn, (12, 60, 150, 360), "path", 1.6, cells=110)
    pts = [(0, 10)]
    for k in range(12):
        x, y = pts[-1]
        pts.append((0.8 * y, y) if k % 2 == 0 else (x, 0.8 * x))
    f.poly([(ax.X(x), ax.Y(y)) for x, y in pts], "active", None, 2.6)
    for x, y in pts[:7]:
        f.dot(ax.X(x), ax.Y(y), "active", 3.6)
    f.dot(ax.X(0), ax.Y(0), "done", 5.5)
    f.text(ax.X(-1.5), ax.Y(10), "start", "active", 13.5, "middle", bold=True)
    f.text(ax.X(0) - 24, ax.Y(0) - 10, "level", "done", 13.5, bold=True)
    f.text(282, 302, "left jack, cm", "muted", 12.5, "end")
    f.text(98, 24, "right jack, cm", "muted", 12.5, "start")
    return f


@figure("mx-price")
def _():
    f = Fig(292, 250, "The price of the floor from 0 to 40 euros to the right, the cost of the bin from 0 to 330 euros upwards. The straight line of the old bin goes from 160 to 320. The curve of the lowest cost begins at 0, touches the line at 20 and 240 and lies below it on both sides.")
    ax = _panel(f, (32, 12, 250, 196), (0, 42), (0, 345), 0, xs=(0, 10, 20, 30, 40), ys=(0, 100, 200, 300))
    for y in (100, 200, 300):
        ax.seg(0, y, 42, y, "muted", 0.7)
    ax.seg(0, 0, 42, 0, "ink", 1.4)
    ax.seg(0, 0, 0, 345, "ink", 1.4)
    ax.seg(0, 160, 42, 328, "compare", 2.4)
    _curve(ax, lambda p: 3 * p ** (1 / 3) * 160 ** (2 / 3), 0, 42, "active", 2.8, 260)
    f.dot(ax.X(20), ax.Y(240), "ink", 5)
    f.text(ax.X(3), ax.Y(222), "old bin", "compare", 14, "start", bold=True)
    f.text(ax.X(18), ax.Y(172), "lowest cost C*", "active", 14, "start", bold=True)
    f.text(282, 240, "p, euros per square metre", "muted", 12.5, "end")
    f.text(40, 22, "euros", "muted", 12.5, "start")
    return f


# -- 13.15 paper lab -------------------------------------------------------------------------


def _two(x, y):
    """Cauchy's sum of squares for x² + y = 3 and x + y² = 5."""
    return (x * x + y - 3) ** 2 + (x + y * y - 5) ** 2


def _sixth(fn, x, y, steps, h=1e-6):
    """The places of a walk with Cauchy's rule (6)."""
    places = [(x, y)]
    for _ in range(steps):
        p, q = (fn(x + h, y) - fn(x - h, y)) / (2 * h), (fn(x, y + h) - fn(x, y - h)) / (2 * h)
        t = fn(x, y) / (p * p + q * q)
        x, y = x - t * p, y - t * q
        places.append((x, y))
    return places


@figure("lab13-landscape")
def _():
    f = Fig(292, 302, "Contour lines of a landscape with four hollows, near (1, 2), (-0.77, 2.40), (-2.39, -2.72) and (2.16, -1.68). A walk from (1, 1) goes in short straight pieces to the hollow at (1, 2).")
    ax = _panel(f, (26, 8, 258, 269), (-3.6, 3.2), (-3.7, 3.4), 1, xs=(-3, -2, -1, 0, 1, 2, 3), ys=(-3, -2, -1, 0, 1, 2, 3))
    _contour(ax, _two, (2, 8, 16, 26, 45, 80), "compare", 1.3, cells=130)
    way = _sixth(_two, 1, 1, 7)
    f.poly([(ax.X(x), ax.Y(y)) for x, y in way], "active", None, 2.6)
    for x, y in way[1:-1]:
        f.dot(ax.X(x), ax.Y(y), "active", 2.6)
    f.dot(ax.X(1), ax.Y(1), "active", 5)
    for x, y in ((1, 2), (-0.773, 2.403), (-2.391, -2.719), (2.164, -1.684)):
        f.dot(ax.X(x), ax.Y(y), "done", 5)
    _plate(f, ax.X(1) + 2, ax.Y(1) + 17, "start", "active", 13)
    _plate(f, ax.X(1.72), ax.Y(2.33), "(1, 2)", "done", 13)
    return f


@figure("lab13-dough")
def _():
    f = Fig(292, 340, "Oval contour lines around the point (1, 2). The solid path goes from (0, 0) to (1.2, 1.2), turns at a right angle to (0.8, 1.6), turns again to (1.04, 1.84), and so on, in smaller and smaller stairs. The dashed path stops earlier each time and goes through (0.75, 0.75) and (0.75, 1.375).")
    ax = _panel(f, (26, 8, 258, 293), (-0.25, 1.75), (-0.17, 2.1), 0.5, xs=(0, 0.5, 1, 1.5), ys=(0, 0.5, 1, 1.5, 2))
    fn = lambda x, y: (2 * x - y) ** 2 + (x + y - 3) ** 2
    _contour(ax, fn, (9, 1.8, 0.36, 0.072), "compare", 1.3, cells=110)
    f.poly([(ax.X(x), ax.Y(y)) for x, y in _sixth(fn, 0, 0, 7)], "path", None, 2, dash=True)
    way, x, y = [(0, 0)], 0.0, 0.0
    for k in range(7):
        a, b = 2 * x - y, x + y - 3
        t = 0.2 if k % 2 == 0 else 1 / 9
        x, y = x - t * 2 * (2 * a + b), y - t * 2 * (b - a)
        way.append((x, y))
    f.poly([(ax.X(x), ax.Y(y)) for x, y in way], "active", None, 2.6)
    for p in way[:4]:
        f.dot(ax.X(p[0]), ax.Y(p[1]), "active", 4)
    f.dot(ax.X(1), ax.Y(2), "done", 5)
    _plate(f, ax.X(1.2) + 30, ax.Y(1.2) + 14, "1.2, 1.2", "active", 12.5)
    _plate(f, ax.X(0.8) - 32, ax.Y(1.6) - 4, "0.8, 1.6", "active", 12.5)
    _plate(f, ax.X(1), ax.Y(2) - 13, "1, 2", "done", 12.5)
    f.text(ax.X(1.75), ax.y + ax.h + 28, "flour in kilograms", "muted", 12, "end")
    _plate(f, ax.X(-0.25) + 46, ax.Y(2.1) + 12, "water, kg", "muted", 12, bold=False)
    return f


@figure("lab13-trap")
def _():
    f = Fig(292, 226, "The curve u = (x³ - 3x + 3)² for x from -2.5 to 2. It touches the ground at x = -2.10, rises to a hill of height 25 at x = -1, falls to a hollow of height 1 at x = 1 and rises again to 25 at x = 2.")
    ax = _panel(f, (26, 10, 258, 178), (-2.7, 2.2), (0, 31), 10, xs=(-2, -1, 0, 1, 2), ys=(0, 10, 20, 30))
    fn = lambda x: (x ** 3 - 3 * x + 3) ** 2
    _curve(ax, fn, -2.4875, 2.09, "path", 2.8)
    f.dot(ax.X(-2.1038), ax.Y(0), "done", 5.5)
    f.dot(ax.X(1), ax.Y(1), "warn", 5.5)
    f.dot(ax.X(2), ax.Y(25), "active", 5.5)
    f.line(ax.X(1.78), ax.Y(19.5), ax.X(1.43), ax.Y(8.2), "active", 2.4, arrow=True)
    f.text(ax.X(-1.72), ax.Y(3.4), "solution", "done", 13.5, "start", bold=True)
    f.text(ax.X(1), ax.Y(1) - 17, "trap", "warn", 13.5, bold=True)
    f.text(ax.X(1.86), ax.Y(26.4), "start", "active", 13.5, "end", bold=True)
    f.text(ax.X(-1), ax.Y(27.4), "the hill", "muted", 13)
    f.text(ax.X(2.2), ax.y + ax.h + 28, "x", "muted", 12, "end")
    return f


@figure("lab13-street")
def _():
    f = Fig(344, 330, "Six points in a plane. Three circles for the ones at (1, 3), (3, 1) and (1, 1), three squares for the sevens at (4, 4), (6, 3) and (5, 6). A broad diagonal strip between them touches P and Q on one edge and R on the other. A narrow upright strip lies between x = 3 and x = 4.")
    ax = _panel(f, (28, 8, 306, 288), (0, 7), (0, 6.6), 1, xs=range(8), ys=range(7))
    top = 6.6
    f.poly([(ax.X(x), ax.Y(y)) for x, y in ((0, 4), (4, 0), (7, 0), (7, 1), (8 - top, top), (0, top))], "path", "path", 0, closed=True)
    for c, w, d in ((4, 2.2, False), (6, 1.4, True), (8, 2.2, False)):
        a = (0, c) if c <= top else (c - top, top)
        b = (c, 0) if c <= 7 else (7, c - 7)
        ax.seg(*a, *b, "path", w, dash=d)
    for x in (3, 4):
        ax.seg(x, 0, x, top, "warn", 1.8, dash=True)
    for name, x, y, dx, dy in (("P", 1, 3, -14, 2), ("Q", 3, 1, -13, 12), ("S", 1, 1, -14, 2)):
        f.circle(ax.X(x), ax.Y(y), 6, "compare", "solid-compare", 1.5)
        f.text(ax.X(x) + dx, ax.Y(y) + dy, name, "compare", 15, bold=True)
    for name, x, y, dx, dy in (("R", 4, 4, 16, -4), ("T", 6, 3, 16, -4), ("U", 5, 6, 16, 0)):
        f.rect(ax.X(x) - 5.5, ax.Y(y) - 5.5, 11, 11, "active", "solid-active", 1.5)
        f.text(ax.X(x) + dx, ax.Y(y) + dy, name, "active", 15, bold=True)
    f.text(ax.X(1.05), ax.Y(5.4), "A", "path", 19, bold=True)
    _plate(f, ax.X(3.5), ax.Y(5.62), "B", "warn", 15)
    f.text(ax.X(7), ax.y + ax.h + 28, "ink in the top row", "muted", 12, "end")
    _plate(f, ax.X(0) + 26, ax.Y(6.6) + 12, "width", "muted", 12, bold=False)
    return f


@figure("lab13-trespass")
def _():
    f = Fig(292, 222, "Three rows with the same six digits on a line: circles at 0, 1 and 4, squares at 5, 5 and 6. For C = 3 the street is the narrow piece from 4 to 5. For C = 1 it goes from 3 to 5 with its middle line at 4. For C = 0.4 it goes from 1 to 5 with its middle line at 3.")
    ax = _Open(f, (16, 6, 262, 200), (-0.5, 6.6), (0, 3))
    for row, (c, left) in enumerate(((3, 4), (1, 3), (0.4, 1))):
        y = 2.42 - row
        f.rect(ax.X(left), ax.Y(y) - 17, ax.X(5) - ax.X(left), 34, "path", "path", 1.6)
        ax.seg((left + 5) / 2, y - 0.26, (left + 5) / 2, y + 0.26, "path", 1.8, dash=True)
        ax.seg(-0.5, y, 6.6, y, "muted", 1.2)
        for x in (0, 1, 4):
            f.circle(ax.X(x), ax.Y(y), 5.5, "compare", "solid-compare", 1.4)
        for x, up in ((5, 6), (5, -6), (6, 0)):
            f.rect(ax.X(x) - 5, ax.Y(y) - up - 5, 10, 10, "active", "solid-active", 1.4)
        f.text(ax.X(-0.5), ax.Y(y) - 25, f"C = {c}, width {5 - left}", "ink", 13.5, "start", bold=True)
    for x in range(7):
        f.text(ax.X(x), 214, str(x), "muted", 12)
    return f


@figure("lab13-switches")
def _():
    f = Fig(286, 286, "The plane of two switches. Circles for the lamp off at (1, -1) and (-1, 1), filled squares for the lamp on at (1, 1) and (-1, -1). Four curved branches, xy = 1 and xy = -1, pass through the four points. Between them lies a street in the form of a cross, along both axes.")
    ax = _panel(f, (10, 10, 264, 264), (-2.2, 2.2), (-2.2, 2.2), 1)
    big = 2.2
    arc = [big ** (k / 20 - 1) for k in range(41)]
    for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        f.poly([(ax.X(sx * t), ax.Y(sy / t)) for t in arc], "path", None, 2.4)
    ax.seg(-big, 0, big, 0, "path", 1.8, dash=True)
    ax.seg(0, -big, 0, big, "path", 1.8, dash=True)
    for x, y in ((1, 1), (-1, -1)):
        f.rect(ax.X(x) - 6, ax.Y(y) - 6, 12, 12, "active", "solid-active", 1.5)
        f.text(ax.X(x * 1.5), ax.Y(y * 1.45), "on", "active", 15, bold=True)
    for x, y in ((1, -1), (-1, 1)):
        f.circle(ax.X(x), ax.Y(y), 6.5, "compare", "solid-compare", 1.5)
        f.text(ax.X(x * 1.5), ax.Y(y * 1.45), "off", "compare", 15, bold=True)
    _plate(f, ax.X(0), ax.Y(1.62), "xy = 0", "path", 13)
    return f


@figure("lab13-cars")
def _():
    f = Fig(292, 216, "A curve over the share of cars with three people, from 0 to 20 per cent. It begins at 0.673, rises to 0.807 at 8.2 per cent and falls to 0.500 at 20 per cent.")
    ax = _panel(f, (32, 10, 244, 166), (0, 0.2), (0.45, 0.85), 0.05, xs=(0, 0.05, 0.1, 0.15, 0.2), ys=(0.5, 0.6, 0.7, 0.8), fx=lambda v: f"{100 * v:.0f}%", fy=lambda v: f"{v:.1f}")

    def spread(t):
        return -sum(p * math.log(p) for p in (0.6 + t, 0.4 - 2 * t, t) if p > 1e-12)

    marks = [0.2 * (k / 120) ** 2 for k in range(85)] + [0.2 - 0.2 * (1 - k / 60) ** 2 * 0.5 for k in range(1, 61)]
    f.poly([(ax.X(t), ax.Y(spread(t))) for t in sorted(marks)], "path", None, 2.8)
    best = 0.0818665
    ax.seg(best, 0.45, best, spread(best), "active", 1.6, dash=True)
    f.dot(ax.X(best), ax.Y(spread(best)), "active", 5.5)
    f.text(ax.X(best) + 8, ax.Y(0.6), "68.2, 23.6, 8.2", "active", 13.5, "start", bold=True)
    f.text(ax.X(0.2), ax.y + ax.h + 29, "cars with three people", "muted", 12, "end")
    f.text(ax.X(0) + 7, ax.Y(0.832), "entropy", "path", 13.5, "start", bold=True)
    return f


@figure("lab13-die")
def _():
    f = Fig(292, 226, "Six bars for the faces of a die, rising more and more steeply: 5.4, 7.9, 11.4, 16.5, 24.0 and 34.7 per cent. Six dots on a straight line: 2.4, 8.1, 13.8, 19.5, 25.2 and 31.0 per cent.")
    ax = _Open(f, (22, 14, 254, 172), (0.4, 6.6), (0, 0.375))
    share = [math.exp(0.371049 * n) for n in range(1, 7)]
    total = sum(share)
    ax.seg(0.4, 0, 6.6, 0, "ink", 1.6)
    line = [(12 * n - 7) / 210 for n in range(1, 7)]
    for n in range(1, 7):
        p = share[n - 1] / total
        f.rect(ax.X(n) - 15, ax.Y(p), 30, ax.Y(0) - ax.Y(p), "path", "path", 1.6)
        f.text(ax.X(n), ax.Y(0) + 32, f"{100 * p:.1f}", "path", 12, bold=True)
        f.text(ax.X(n), ax.Y(0) + 15, str(n), "ink", 13.5)
    ax.seg(1, line[0], 6, line[5], "active", 1.6, dash=True)
    for n in range(1, 7):
        f.dot(ax.X(n), ax.Y(line[n - 1]), "active", 4.5)
    return f
