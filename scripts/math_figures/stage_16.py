"""Figures of Stage 16, Vector calculus."""

from __future__ import annotations

import math

from . import Fig, figure
from .stage_12 import _Open
from .stage_13 import _curve
from .stage_15 import _drift, _tip


# -- 16.1 vector fields -------------------------------------------------------


def _arrows(f, ax, field, places, per, colour="path", width=2.2, head=7, dot=True):
    """At each place an arrow of the field. It begins at the place and is `per` data units long for a strength of 1."""
    for x, y in places:
        p, q = field(x, y)
        size = math.hypot(p, q) * per
        long = math.hypot(ax.X(size) - ax.X(0), 0)
        if long < 2.5:
            if dot:
                f.dot(ax.X(x), ax.Y(y), "muted", 1.8)
            continue
        _tip(f, ax.X(x), ax.Y(y), ax.X(x + p * per), ax.Y(y + q * per), colour, width, min(head, 0.55 * long + 1))


def _grid(xs, ys):
    return [(x, y) for x in xs for y in ys]


def _channel(x, y, top=1.2):
    return 0.0, top * (1 - x * x / 100) if abs(x) < 10 else 0.0


def _sands(f, ax, left, right):
    """The beach at y = 0 and the two edges of the channel."""
    f.rect(ax.X(left), ax.Y(0), ax.X(right) - ax.X(left), 26, "warn", "warn", 0)
    f.line(ax.X(left), ax.Y(0), ax.X(right), ax.Y(0), "ink", 1.6)
    for x in (-10, 10):
        f.line(ax.X(x), ax.Y(0), ax.X(x), ax.Y(ax.yr[1]), "muted", 1.3, dash=True)


@figure("vf-beach")
def _():
    f = Fig(560, 326, "A channel of 20 metres seen from above. On a grid of places the arrows point away from the beach. They are longest in the middle and vanish at the two edges. A dot marks the swimmer, 30 metres out in the middle.")
    ax = _Open(f, (40, 14, 480, 256), (-26, 26), (0, 56))
    _sands(f, ax, -26, 26)
    xs = (-22, -18, -14, -10, -7.5, -5, -2.5, 0, 2.5, 5, 7.5, 10, 14, 18, 22)
    _arrows(f, ax, _channel, _grid(xs, (5, 15, 25, 35, 45)), 7.2, "path", 2.4, 7)
    f.dot(ax.X(0), ax.Y(30), "active", 6)
    f.text(ax.X(-18), ax.Y(30) - 4, "still water", "ink", 13.5, "middle")
    f.text(ax.X(18), ax.Y(30) - 4, "still water", "ink", 13.5, "middle")
    f.text(ax.X(13.2), ax.Y(51), "20 metres wide", "ink", 13, "start")
    f.text(ax.X(-13.2), ax.Y(51), "y, out to sea", "ink", 13, "end")
    f.text(280, 290, "beach", "ink", 14, "middle", bold=True)
    f.text(280, 312, "x, along the beach", "ink", 13, "middle")
    return f


def _swim(angle, speed=0.8, top=1.2, end=75.0):
    """The way of a swimmer who keeps the heading until the water is still and then turns to the beach."""
    x, y, t, out, h = 0.0, 30.0, 0.0, [(0.0, 30.0)], 0.05
    p, q = speed * math.cos(angle), -speed * math.sin(angle)
    while t < end and y > 0:
        if abs(x) >= 10:
            out.append((x, 0.0))
            break
        x, y, t = x + h * p, y + h * (q + _channel(x + h * p / 2, y, top)[1]), t + h
        out.append((x, y))
    return out


@figure("vf-swim")
def _():
    f = Fig(560, 338, "The ways of three swimmers from the middle of the channel. The first heads for the beach and drifts straight out to sea. The second heads along the beach, drifts ten metres out, reaches the edge and swims home. The third heads half along and half towards the beach and reaches the edge after a smaller drift.")
    ax = _Open(f, (60, 14, 440, 286), (-20, 28), (0, 62))
    _sands(f, ax, -20, 28)
    for angle, colour, width in ((0.0, "active", 3.4), (math.pi / 4, "done", 3.2), (math.pi / 2, "warn", 3.4)):
        way = _swim(angle)
        f.poly([(ax.X(x), ax.Y(min(y, 60))) for x, y in way], colour, None, width, closed=False)
    _tip(f, ax.X(0), ax.Y(50), ax.X(0), ax.Y(60), "warn", 3.4, 11)
    _tip(f, ax.X(10), ax.Y(14), ax.X(10), ax.Y(1.5), "active", 3.4, 10)
    f.dot(ax.X(0), ax.Y(30), "ink", 6)
    f.text(ax.X(-1.2), ax.Y(55), "to the beach", "ink", 13.5, "end", bold=True)
    f.text(ax.X(11.4), ax.Y(41), "along the beach", "ink", 13.5, "start", bold=True)
    f.text(ax.X(11.4), ax.Y(41) + 18, "free after 12.5 seconds", "ink", 13, "start")
    f.text(ax.X(11.4), ax.Y(30), "half and half", "ink", 13.5, "start", bold=True)
    f.text(ax.X(11.4), ax.Y(30) + 18, "free after 18 seconds", "ink", 13, "start")
    f.text(ax.X(-1.2), ax.Y(30) + 5, "start", "ink", 13.5, "end")
    f.text(ax.X(4), 322, "beach", "ink", 14, "middle", bold=True)
    return f


def _cross(f, ax, colour="muted"):
    (a, b), (c, d) = ax.xr, ax.yr
    f.line(ax.X(a), ax.Y(0), ax.X(b), ax.Y(0), colour, 1.1)
    f.line(ax.X(0), ax.Y(c), ax.X(0), ax.Y(d), colour, 1.1)


@figure("vf-draw")
def _():
    f = Fig(560, 214, "Three fields on small grids. On the left the arrows go round the middle, longer outside. In the middle all arrows are flat, to the right above the axis and to the left below it. On the right they come in from above and below and go out to the sides.")
    fields = ((lambda x, y: (-y, x), "(−y, x)", "active"), (lambda x, y: (y, 0.0), "(y, 0)", "path"), (lambda x, y: (x, -y), "(x, −y)", "done"))
    for k, (rule, name, colour) in enumerate(fields):
        ax = _Open(f, (14 + 184 * k, 10, 164, 164), (-2.75, 2.75), (-2.75, 2.75))
        _cross(f, ax)
        _arrows(f, ax, rule, _grid((-2, -1, 0, 1, 2), (-2, -1, 0, 1, 2)), 0.33, colour, 2.3, 7)
        f.text(96 + 184 * k, 200, name, "ink", 15, "middle", bold=True)
    return f


@figure("vf-lines")
def _():
    f = Fig(420, 330, "Field lines of the saddle. Eight curved lines come in along the upright axis and bend away along the flat axis. In each quarter they have the form of hyperbolas. Arrows on some of them show the direction.")
    ax = _Open(f, (30, 12, 360, 300), (-3.6, 3.6), (-3, 3))
    _cross(f, ax)
    for c in (0.5, 1.6, 3.4):
        for sx in (1, -1):
            for sy in (1, -1):
                pts = []
                for i in range(161):
                    x = 3.6 * i / 160
                    if x > 0 and c / x <= 3:
                        pts.append((ax.X(sx * x), ax.Y(sy * c / x)))
                f.poly(pts, "path", None, 2.6, closed=False)
                m = math.sqrt(c)
                size = 0.26 / (m * math.sqrt(2))
                _tip(f, ax.X(sx * (m - size * m)), ax.Y(sy * (m + size * m)), ax.X(sx * (m + size * m)), ax.Y(sy * (m - size * m)), "active", 3.2, 10)
    f.dot(ax.X(0), ax.Y(0), "ink", 5)
    f.text(ax.X(2.5), ax.Y(2.05), "xy = 3.4", "ink", 13.5, "start")
    f.text(ax.X(0) - 16, ax.Y(2.86) + 4, "y", "ink", 13.5, "middle")
    f.text(ax.X(3.5), ax.Y(0) + 5, "x", "ink", 13.5, "middle")
    return f


@figure("vf-heights")
def _():
    f = Fig(560, 268, "Left: contour lines of a saddle, with arrows that cross them at right angles. Right: a circle with arrows that all lead the same way round, and a dot where one starts and arrives.")
    ax = _Open(f, (12, 12, 240, 220), (-2.4, 2.4), (-2.2, 2.2))
    for c in (0.5, 1.5, 2.6):
        for s in (1, -1):
            right, up = [], []
            for i in range(-60, 61):
                t = i * 0.035
                a, b = math.sqrt(2 * c) * math.cosh(t), math.sqrt(2 * c) * math.sinh(t)
                if a <= 2.4 and abs(b) <= 2.2:
                    right.append((ax.X(s * a), ax.Y(b)))
                if abs(b) <= 2.4 and a <= 2.2:
                    up.append((ax.X(b), ax.Y(s * a)))
            for part in (right, up):
                if len(part) > 1:
                    f.poly(part, "muted", None, 1.7, closed=False)
    f.line(ax.X(-2.2), ax.Y(-2.2), ax.X(2.2), ax.Y(2.2), "muted", 1.7)
    f.line(ax.X(-2.2), ax.Y(2.2), ax.X(2.2), ax.Y(-2.2), "muted", 1.7)
    _arrows(f, ax, lambda x, y: (x, -y), [(1, 0), (-1, 0), (0, 1.75), (0, -1.75), (0.9, 0.9), (-0.9, 0.9), (0.9, -0.9), (-0.9, -0.9), (1.45, 1.6), (-1.45, 1.6), (1.45, -1.6), (-1.45, -1.6)], 0.36, "done", 2.8, 8)
    f.text(132, 256, "saddle: a height fits", "ink", 14, "middle", bold=True)
    bx = _Open(f, (300, 12, 220, 220), (-2.2, 2.2), (-2.2, 2.2))
    f.circle(bx.X(0), bx.Y(0), 80, "muted", None, 1.4)
    r = 1.6
    for k in range(10):
        a = 2 * math.pi * k / 10
        x, y = r * math.cos(a), r * math.sin(a)
        _tip(f, bx.X(x), bx.Y(y), bx.X(x - 0.72 * math.sin(a)), bx.Y(y + 0.72 * math.cos(a)), "active", 2.8, 8)
    f.dot(bx.X(r), bx.Y(0), "ink", 6)
    f.text(bx.X(0), bx.Y(0) - 4, "always along", "ink", 13.5, "middle")
    f.text(bx.X(0), bx.Y(0) + 14, "the arrows", "ink", 13.5, "middle")
    f.text(410, 256, "wheel: no height fits", "ink", 14, "middle", bold=True)
    return f


@figure("vf-rings")
def _():
    f = Fig(420, 312, "A source in the middle with two rings round it, one twice as large as the other. Eight arrows start on the inner ring and eight on the outer ring. The outer ones are half as long.")
    ax = _Open(f, (60, 6, 300, 300), (-3.4, 3.4), (-3.4, 3.4))
    for r, colour in ((1.1, "done"), (2.2, "compare")):
        f.circle(ax.X(0), ax.Y(0), r * 300 / 6.8, colour, None, 2.6)
    ring = lambda r: [(r * math.cos(math.pi * k / 4 + 0.39), r * math.sin(math.pi * k / 4 + 0.39)) for k in range(8)]  # noqa: E731
    out = lambda x, y: (x / (x * x + y * y), y / (x * x + y * y))  # noqa: E731
    _arrows(f, ax, out, ring(1.1), 0.98, "active", 3.2, 10)
    _arrows(f, ax, out, ring(2.2), 0.98, "active", 3.2, 9)
    f.dot(ax.X(0), ax.Y(0), "ink", 7)
    f.text(ax.X(0), ax.Y(0) + 26, "source", "ink", 13.5, "middle")
    f.text(ax.X(0), ax.Y(1.1) - 8, "r", "ink", 14, "middle", bold=True)
    f.text(ax.X(0), ax.Y(2.2) - 8, "2r", "ink", 14, "middle", bold=True)
    return f


@figure("vf-bath")
def _():
    f = Fig(420, 330, "The way of the boat seen from above. It begins at the right, 40 centimetres from the hole, and winds inwards against the clock. The first turn ends at 24 centimetres, the next at 15, then 9, then 5.")
    ax = _Open(f, (40, 5, 320, 320), (-42, 42), (-42, 42))
    for r in (10, 20, 30, 40):
        f.circle(ax.X(0), ax.Y(0), r * 320 / 84, "muted", None, 1.1)
    f.poly([(ax.X(40 * math.exp(-a / (4 * math.pi)) * math.cos(a)), ax.Y(40 * math.exp(-a / (4 * math.pi)) * math.sin(a))) for a in (i * 0.05 for i in range(0, 760))], "active", None, 3.2, closed=False)
    for a in (0.9, 7.4):
        r = 40 * math.exp(-a / (4 * math.pi))
        x, y = r * math.cos(a), r * math.sin(a)
        _tip(f, ax.X(x), ax.Y(y), ax.X(x - 0.22 * r * math.sin(a) - 0.0175 * r * math.cos(a)), ax.Y(y + 0.22 * r * math.cos(a) - 0.0175 * r * math.sin(a)), "active", 3.2, 12)
    f.dot(ax.X(0), ax.Y(0), "ink", 6)
    for r in (40, 24.26, 14.72, 8.93):
        f.dot(ax.X(r), ax.Y(0), "warn", 5)
    f.text(ax.X(40) + 10, ax.Y(0) + 5, "40", "ink", 13.5, "start")
    f.text(ax.X(24.26) + 7, ax.Y(0) + 17, "24.3", "ink", 13, "start")
    f.text(ax.X(14.72) + 7, ax.Y(0) + 17, "14.7", "ink", 13, "start")
    return f


def _pumped(x, y, a=9.549):
    rr = x * x + y * y
    return 1 - a * x / rr, -a * y / rr


@figure("vf-well")
def _():
    f = Fig(292, 262, "Lines of water from the left. Those near the middle bend into the well. The outer ones bend a little and pass. A thick line like a bow is the border between them, and it closes behind the well.")
    ax = _Open(f, (6, 8, 280, 228), (-62, 34), (-39, 39))
    a = 9.549
    side = [(a * p / math.tan(p), a * p) for p in (0.01 + (math.pi - 0.03) * i / 300 for i in range(301))]
    side = [(x, y) for x, y in side if x > -62]
    for s in (1, -1):
        for y0 in (5, 15, 23, 33, 38):
            pts = [(-62.0, s * y0)]
            x, y = pts[0]
            for _i in range(2000):
                p, q = _pumped(x, y)
                size = math.hypot(p, q)
                x, y = x + 0.3 * p / size, y + 0.3 * q / size
                if x > 34 or x * x + y * y < 3 or abs(y) > 39:
                    break
                pts.append((x, y))
            f.poly([(ax.X(u), ax.Y(v)) for u, v in pts[::4]], "path", None, 1.9, closed=False)
            i = 60
            _tip(f, ax.X(pts[i][0]), ax.Y(pts[i][1]), ax.X(pts[i + 14][0]), ax.Y(pts[i + 14][1]), "path", 2, 7)
        f.poly([(ax.X(x), ax.Y(s * y)) for x, y in side], "active", None, 3.6, closed=False)
    f.dot(ax.X(0), ax.Y(0), "ink", 6)
    f.hollow(ax.X(a), ax.Y(0), "active", 5)
    f.text(ax.X(12.5), ax.Y(0) + 5, "still", "ink", 13, "start")
    f.text(ax.X(-14), 255, "metres: well at 0, still water at 9.55", "ink", 12, "middle")
    return f


@figure("vf-plume")
def _():
    f = Fig(560, 330, "A map with a fire at the lower left. The smoke at two o'clock goes from the fire straight up and then to the right. A thin line, the way of the first puff, goes first to the right and then up. A broken flat line in between shows the smoke at half past one. Three villages lie at the same distance to the right, one low, one half way up, one at the top.")
    ax = _Open(f, (110, 40, 300, 240), (0, 12.5), (0, 10))
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(10), "muted", 9)
    f.line(ax.X(0), ax.Y(10), ax.X(10), ax.Y(10), "muted", 9)
    _tip(f, ax.X(0.6), ax.Y(0), ax.X(10), ax.Y(0), "active", 2.8, 11)
    _tip(f, ax.X(10), ax.Y(0), ax.X(10), ax.Y(9.3), "active", 2.8, 11)
    f.line(ax.X(0), ax.Y(5), ax.X(10), ax.Y(5), "warn", 3, dash=True)
    f.dot(ax.X(0), ax.Y(0), "warn", 9)
    f.text(ax.X(0) - 14, ax.Y(0) + 5, "fire", "ink", 14, "end", bold=True)
    for y, name in ((0, "Aldern"), (5, "Birk"), (10, "Corin")):
        f.dot(ax.X(6), ax.Y(y), "ink", 6)
        f.text(ax.X(6), ax.Y(y) + (23 if y else -14), name, "ink", 14, "middle", bold=True)
    f.text(ax.X(5), ax.Y(10) - 16, "smoke at two o'clock", "ink", 13.5, "middle")
    f.text(ax.X(10) + 12, ax.Y(2.6), "way of the", "ink", 13.5, "start")
    f.text(ax.X(10) + 12, ax.Y(2.6) + 17, "first puff", "ink", 13.5, "start")
    f.text(ax.X(10) + 12, ax.Y(5) + 5, "smoke at 13:30", "ink", 13.5, "start")
    f.text(ax.X(5), 322, "10 kilometres", "ink", 13, "middle")
    f.line(ax.X(0), 304, ax.X(10), 304, "ink", 1.5)
    for x in (0, 10):
        f.line(ax.X(x), 299, ax.X(x), 309, "ink", 1.5)
    return f


@figure("vf-four")
def _():
    f = Fig(560, 176, "Four small drawings of fields. The first has upright arrows, upwards on the right and downwards on the left. The second has arrows of one length that all point to the middle. The third has arrows that go round. The fourth has flat arrows that lead away from the middle line.")
    unit = lambda x, y: (-x / math.hypot(x, y), -y / math.hypot(x, y)) if x or y else (0.0, 0.0)  # noqa: E731
    rules = ((lambda x, y: (0.0, x), 0.36), (unit, 0.62), (lambda x, y: (y, -x), 0.36), (lambda x, y: (x, 0.0), 0.36))
    for k, (rule, per) in enumerate(rules):
        ax = _Open(f, (8 + 139 * k, 8, 128, 128), (-2.85, 2.85), (-2.85, 2.85))
        _cross(f, ax)
        _arrows(f, ax, rule, _grid((-2, -1, 0, 1, 2), (-2, -1, 0, 1, 2)), per, "path", 2.1, 6)
        f.text(72 + 139 * k, 162, str(k + 1), "ink", 15, "middle", bold=True)
    return f


@figure("vf-robot")
def _():
    f = Fig(292, 208, "Two maps with a goal on the right. On the left a straight wall, and four ways of a robot that all end at the same place in front of it. On the right a round pillar, and ways that slide round it and reach the goal.")
    eta = 1.125

    def wall(x, y):
        rho = -x
        push = eta * (1 / rho - 1) / rho**2 if rho < 1 else 0.0
        return 4 - x - push, -y

    def pillar(x, y):
        r = math.hypot(x, y)
        rho = r - 1
        push = eta * (1 / rho - 1) / rho**2 if rho < 1 else 0.0
        return 3 - x + push * x / r, -y + push * y / r

    def way(f, ax, rule, start, colour):
        x, y = start
        pts = [(x, y)]
        for _i in range(4000):
            p, q = rule(x, y)
            size = math.hypot(p, q)
            if size < 0.02:
                break
            h = min(0.02 / size, 0.01)
            x, y = x + h * p, y + h * q
            pts.append((x, y))
        f.poly([(ax.X(u), ax.Y(v)) for u, v in pts[::5] + [pts[-1]]], colour, None, 2.2, closed=False)

    ax = _Open(f, (4, 8, 136, 162), (-3.2, 4.9), (-4.2, 4.2))
    f.rect(ax.X(0), ax.Y(4), 7, ax.Y(-4) - ax.Y(4), "ink", "solid-ink", 0)
    for y in (3.4, 1.7, 0, -1.7, -3.4):
        way(f, ax, wall, (-3, y), "active")
    f.hollow(ax.X(-0.5), ax.Y(0), "active", 4.5)
    f.dot(ax.X(4), ax.Y(0), "done", 6)
    f.text(ax.X(4), ax.Y(0) + 22, "goal", "ink", 13, "middle")
    f.text(72, 194, "a wall holds it", "ink", 13, "middle", bold=True)
    bx = _Open(f, (150, 8, 136, 162), (-4.3, 3.9), (-4.2, 4.2))
    f.circle(bx.X(0), bx.Y(0), bx.X(1) - bx.X(0), "ink", "muted", 2)
    for y in (2.6, 1.2, 0.02, -1.2, -2.6):
        way(f, bx, pillar, (-4, y), "active")
    f.hollow(bx.X(-1.5), bx.Y(0), "active", 4.5)
    f.dot(bx.X(3), bx.Y(0), "done", 6)
    f.text(bx.X(3), bx.Y(0) + 22, "goal", "ink", 13, "middle")
    f.text(218, 194, "a pillar lets it by", "ink", 13, "middle", bold=True)
    return f


# -- 16.2 line integrals ------------------------------------------------------


def _way(f, ax, points, colour, width=3.2, head=11, mark=True):
    """A path with an arrow head at its end."""
    pts = [(ax.X(x), ax.Y(y)) for x, y in points]
    f.poly(pts, colour, None, width, closed=False)
    if mark:
        (x1, y1), k = pts[-1], len(pts) - 2
        while k > 0 and math.dist(pts[k], pts[-1]) < 6:
            k -= 1
        x0, y0 = pts[k]
        _tip(f, x1 - 0.05 * (x1 - x0), y1 - 0.05 * (y1 - y0), x1, y1, colour, width, head)


@figure("wd-sledge")
def _():
    f = Fig(560, 270, "Two slopes seen from the side, both from 0 to 150 metres of height. The steep one reaches the hut after 600 metres on the map, the gentle one after 2,400. Below are two bars. Both have the same part of 60 kilojoules for the weight. The part for the snow is 12 for the short way and 48 for the long one.")
    ax = _Open(f, (40, 26, 490, 90), (0, 2500), (0, 165))
    f.line(ax.X(0), ax.Y(0), ax.X(2500), ax.Y(0), "muted", 1.3)
    f.line(ax.X(0), ax.Y(150), ax.X(2480), ax.Y(150), "muted", 1.2, dash=True)
    f.line(ax.X(0), ax.Y(0), ax.X(600), ax.Y(150), "active", 3.4)
    f.line(ax.X(0), ax.Y(0), ax.X(2400), ax.Y(150), "path", 3.4)
    for x, c in ((600, "active"), (2400, "path")):
        f.dot(ax.X(x), ax.Y(150), c, 6)
        f.line(ax.X(x), ax.Y(0) - 4, ax.X(x), ax.Y(0) + 4, "ink", 1.4)
        f.text(ax.X(x), ax.Y(0) + 19, f"{x:,} m", "ink", 13, "middle")
    f.text(ax.X(600), 19, "hut", "ink", 13.5, "middle", bold=True)
    f.text(ax.X(2400), 19, "hut", "ink", 13.5, "middle", bold=True)
    f.text(ax.X(60) - 6, ax.Y(150) + 20, "150 m", "ink", 13, "middle")
    for k, (name, snow, c) in enumerate((("path", 12, "active"), ("road", 48, "path"))):
        y = 168 + 48 * k
        f.text(74, y + 21, name, "ink", 14, "end", bold=True)
        f.rect(84, y, 60 * 3.9, 32, "muted", "muted", 0)
        f.rect(84 + 60 * 3.9, y, snow * 3.9, 32, c, c, 0)
        f.text(84 + 30 * 3.9, y + 21, "weight 60 kJ", "ink", 13.5, "middle")
        if k:
            f.text(84 + 84 * 3.9, y + 21, "snow 48 kJ", "ink", 13.5, "middle")
        else:
            f.text(84 + 72 * 3.9 + 10, y + 21, "snow 12 kJ", "ink", 13.5, "start")
    return f


@figure("wd-part")
def _():
    f = Fig(560, 176, "Three times the same arrow, 100 long, on a flat line. In the first it lies on the line. In the second it goes up at 60 degrees, and its shadow on the line is half as long. In the third it stands upright and has no shadow.")
    for k, (deg, said) in enumerate(((0, "all of it: 500 J"), (60, "half of it: 250 J"), (90, "nothing: 0 J"))):
        x, y = 28 + 186 * k, 122
        f.line(x - 10, y, x + 148, y, "muted", 1.4)
        a = math.radians(deg)
        p, q = x + 96 * math.cos(a), y - 96 * math.sin(a)
        if deg == 60:
            f.line(p, q, p, y, "muted", 1.4, dash=True)
        if deg < 90:
            f.line(x, y + 5, x + 96 * math.cos(a), y + 5, "active", 6)
        _tip(f, x, y, p, q, "path", 3.4, 11)
        f.dot(x, y, "ink", 5)
        f.text(x + 66, 158, said, "ink", 14, "middle", bold=True)
    return f


def _breeze(x, y):
    return 10 + 0.2 * y, 0.0


@figure("wd-lake")
def _():
    f = Fig(560, 372, "A lake, 400 metres wide and 300 metres high on the map. Flat arrows to the right are short at the lower shore and long at the upper one. From A at the lower left three ways lead to B at the upper right: along the lower side and up, straight across, and up and along the upper side. Their totals are 4,000, 16,000 and 28,000 joules.")
    ax = _Open(f, (64, 12, 420, 322), (-20, 420), (-10, 332))
    f.rect(ax.X(-20), ax.Y(332), ax.X(420) - ax.X(-20), ax.Y(-10) - ax.Y(332), "muted", None, 1.2)
    _arrows(f, ax, _breeze, _grid((40, 130, 220, 310), (30, 90, 150, 210, 270)), 0.9, "path", 2.4, 8)
    _way(f, ax, [(0, 0), (400, 0), (400, 292)], "done")
    _way(f, ax, [(0, 0), (0, 300), (392, 300)], "compare")
    _way(f, ax, [(0, 0), (394, 295.5)], "active")
    for x, y, s, dx, dy, anchor in ((0, 0, "A", -12, 16, "end"), (400, 300, "B", 14, -6, "start")):
        f.dot(ax.X(x), ax.Y(y), "ink", 6.5)
        f.text(ax.X(x) + dx, ax.Y(y) + dy, s, "ink", 16, anchor, bold=True)
    f.text(ax.X(200), ax.Y(300) - 10, "28,000 J", "ink", 14.5, "middle", bold=True)
    f.text(ax.X(190), ax.Y(176), "16,000 J", "ink", 14.5, "end", bold=True)
    f.text(ax.X(200), ax.Y(-10) + 20, "4,000 J", "ink", 14.5, "middle", bold=True)
    f.text(ax.X(420) + 8, ax.Y(265), "strong", "ink", 13, "start")
    f.text(ax.X(420) + 8, ax.Y(22), "weak", "ink", 13, "start")
    return f


@figure("wd-pieces")
def _():
    f = Fig(520, 320, "A bent path from A at the lower left to B at the upper right, replaced by six short straight steps. In the middle of each step begins an arrow to the right. The arrows get longer towards B.")
    ax = _Open(f, (30, 14, 440, 280), (-14, 460), (-12, 316))
    at = lambda t: (400 * t, 300 * t * t)  # noqa: E731
    f.poly([(ax.X(at(k / 80)[0]), ax.Y(at(k / 80)[1])) for k in range(81)], "muted", None, 2, closed=False)
    n = 6
    for k in range(n):
        (a, b), (c, d) = at(k / n), at((k + 1) / n)
        _tip(f, ax.X(a), ax.Y(b), ax.X(c), ax.Y(d), "active", 3.2, 9)
    for k in range(n):
        (a, b), (c, d) = at(k / n), at((k + 1) / n)
        x, y = (a + c) / 2, (b + d) / 2
        _tip(f, ax.X(x), ax.Y(y), ax.X(x + 1.5 * _breeze(x, y)[0]), ax.Y(y), "path", 2.8, 8)
        f.dot(ax.X(x), ax.Y(y), "path", 4)
    f.dot(ax.X(0), ax.Y(0), "ink", 6)
    f.dot(ax.X(400), ax.Y(300), "ink", 6)
    f.text(ax.X(0), ax.Y(0) - 14, "A", "ink", 16, "middle", bold=True)
    f.text(ax.X(400) + 14, ax.Y(300) + 5, "B", "ink", 16, "start", bold=True)
    f.text(ax.X(165), ax.Y(132), "small steps", "ink", 14, "end")
    f.text(ax.X(425), ax.Y(195), "push", "ink", 14, "start")
    return f


def _isoline(c, y):
    """Where the contour line c (0 to 50) is at the height y of the map."""
    return c / 10 + 0.3 * math.sin(1.1 * y + 0.03 * c)


def _isolines(f, ax, low, high, y0, y1, gap=10):
    for c in range(low, high + 1, gap):
        f.poly([(ax.X(_isoline(c, y0 + (y1 - y0) * k / 40)), ax.Y(y0 + (y1 - y0) * k / 40)) for k in range(41)], "muted", None, 1.7, closed=False)
        f.text(ax.X(_isoline(c, y1)), ax.Y(y1) - 6, str(c), "ink", 13, "middle")


def _smooth(points, n=14):
    """A smooth line through the points (Catmull and Rom)."""
    p = [points[0], *points, points[-1]]
    out = []
    for k in range(1, len(p) - 2):
        a, b, c, d = p[k - 1], p[k], p[k + 1], p[k + 2]
        for i in range(n):
            t = i / n
            out.append(tuple(0.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t**3) for j in (0, 1)))
    return [*out, points[-1]]


@figure("wd-stairs")
def _():
    f = Fig(480, 288, "Wavy contour lines with the numbers 0 to 50. A lies on the line 10 and B on the line 40. One path goes from A to B nearly straight. The other makes a detour below, crosses the line 30, comes back over it and crosses it again.")
    ax = _Open(f, (24, 26, 432, 246), (-0.5, 5.6), (0, 4))
    _isolines(f, ax, 0, 50, 0, 4)
    a, b = (_isoline(10, 2.6), 2.6), (_isoline(40, 2.4), 2.4)
    _way(f, ax, _smooth([a, (2, 2.95), (3, 2.75), b]), "active")
    _way(f, ax, _smooth([a, (1.35, 1.5), (2.3, 0.8), (3.3, 0.7), (3.45, 1.25), (2.6, 1.6), (2.75, 1.95), (3.5, 1.75), b]), "path")
    for (x, y), s, dx in ((a, "A", -14), (b, "B", 14)):
        f.dot(ax.X(x), ax.Y(y), "ink", 6.5)
        f.text(ax.X(x) + dx, ax.Y(y) + 5, s, "ink", 16, "middle", bold=True)
    return f


@figure("wd-loop")
def _():
    f = Fig(420, 262, "A box with four arrows round it against the clock. The lower side is marked P, the upper side P plus the change of P with y times k, the left side Q, the right side Q plus the change of Q with x times h. The width is h, the height is k.")
    x0, y0, x1, y1 = 128, 52, 288, 192
    f.rect(x0, y0, x1 - x0, y1 - y0, "muted", "muted", 0)
    for a, b, c, d in ((x0, y1, x1, y1), (x1, y1, x1, y0), (x1, y0, x0, y0), (x0, y0, x0, y1)):
        f.line(a, b, c, d, "path", 3.2)
        _tip(f, a + 0.3 * (c - a), b + 0.3 * (d - b), a + 0.6 * (c - a), b + 0.6 * (d - b), "path", 3.2, 11)
    f.dot(x0, y1, "ink", 6)
    f.text(208, y1 + 22, "P", "ink", 16, "middle", bold=True)
    f.text(208, y0 - 13, "P + (∂P/∂y) k, backwards", "ink", 14.5, "middle", bold=True)
    f.text(x0 - 14, 118, "Q,", "ink", 15, "end", bold=True)
    f.text(x0 - 14, 137, "backwards", "ink", 14, "end", bold=True)
    f.text(x1 + 14, 127, "Q + (∂Q/∂x) h", "ink", 14.5, "start", bold=True)
    f.text(x0 - 8, y1 + 20, "(x, y)", "ink", 13.5, "end")
    f.text(208, 122, "h wide", "ink", 14, "middle")
    f.text(208, 142, "k high", "ink", 14, "middle")
    f.text(208, 250, "walk against the clock", "ink", 13.5, "middle")
    return f


@figure("wd-ramp")
def _():
    f = Fig(560, 286, "Left: a ring round a hole. Twelve lines run outwards, marked with their angle from 0 to 330 degrees. A thick arrow goes once round, begins at 0 and ends at 360 on the same line. Right: a ramp that winds upwards round a column. After one turn it is one floor higher.")
    cx, cy = 140, 142
    f.circle(cx, cy, 104, "muted", None, 1.2)
    f.circle(cx, cy, 26, "warn", "warn", 1.4)
    for k in range(12):
        a = math.radians(30 * k)
        f.line(cx + 26 * math.cos(a), cy - 26 * math.sin(a), cx + 104 * math.cos(a), cy - 104 * math.sin(a), "muted", 1.4)
        if k:
            f.text(cx + 121 * math.cos(a), cy - 121 * math.sin(a) + 5, f"{30 * k}°", "ink", 13, "middle")
    f.text(cx + 109, cy - 6, "0°", "ink", 13, "start", bold=True)
    f.text(cx + 109, cy + 17, "360°", "ink", 13, "start", bold=True)
    pts = [(cx + 66 * math.cos(math.radians(d)), cy - 66 * math.sin(math.radians(d))) for d in range(4, 354, 3)]
    f.poly(pts, "active", None, 3.4, closed=False)
    _tip(f, *pts[-3], *pts[-1], "active", 3.4, 12)
    f.dot(*pts[0], "active", 5.5)
    f.text(cx, cy + 5, "hole", "ink", 13, "middle")
    ox, oy, big, small, up = 424, 206, 104, 46, 76
    n = 24
    spot = lambda t, r: (ox + r * math.cos(t), oy - 0.36 * r * math.sin(t) - up * (t + 0.4) / (2 * math.pi))  # noqa: E731
    for k in range(int(1.6 * n)):
        a, b = 2 * math.pi * k / n - 0.4, 2 * math.pi * (k + 1) / n - 0.4
        f.poly([spot(a, small), spot(a, big), spot(b, big), spot(b, small)], "path", "path", 0.8, closed=True)
        for r in (small, big):
            f.line(*spot(a, r), *spot(b, r), "path", 2.6)
    f.text(ox, 274, "a ramp round a column", "ink", 13.5, "middle")
    return f


@figure("wd-engine")
def _():
    f = Fig(440, 300, "A closed path in the plane of volume and pressure. From 100 to 110 on the volume axis an upper curve falls from 120 to 110, then the path drops to 91, a lower curve goes back to 100 at a pressure of 100, and then it rises again. Arrows run with the clock. The area inside is filled.")
    ax = _Open(f, (62, 14, 350, 240), (98, 112.5), (84, 126))
    hot = [(100 + k / 4, 12046.7 / (100 + k / 4)) for k in range(41)]
    cold = [(110 - k / 4, 10000 / (110 - k / 4)) for k in range(41)]
    f.poly([(ax.X(x), ax.Y(y)) for x, y in hot + cold], None, "path", 0)
    _way(f, ax, hot, "warn", 3.4, 11, mark=False)
    _way(f, ax, cold, "path", 3.4, 11, mark=False)
    for a, b in ((hot[-1], cold[0]), (cold[-1], hot[0])):
        f.line(ax.X(a[0]), ax.Y(a[1]), ax.X(b[0]), ax.Y(b[1]), "ink", 2.6)
    for a, b, c in ((hot[18], hot[23], "warn"), (cold[18], cold[23], "path"), ((110, 101), (110, 98.5), "ink"), ((100, 109), (100, 112), "ink")):
        _tip(f, ax.X(a[0]), ax.Y(a[1]), ax.X(b[0]), ax.Y(b[1]), c, 3.4, 12)
    f.line(ax.X(98), ax.Y(84), ax.X(112.5), ax.Y(84), "ink", 1.4)
    f.line(ax.X(98), ax.Y(84), ax.X(98), ax.Y(126), "ink", 1.4)
    for v in (100, 105, 110):
        f.text(ax.X(v), ax.Y(84) + 18, str(v), "ink", 13, "middle")
    for p in (90, 100, 110, 120):
        f.text(ax.X(98) - 7, ax.Y(p) + 5, str(p), "ink", 13, "end")
    f.text(ax.X(105), ax.Y(84) + 38, "volume V in cubic centimetres", "ink", 13.5, "middle")
    f.text(ax.X(98.3), ax.Y(124.6) + 3, "pressure p in thousand N/m²", "ink", 13, "start")
    f.text(ax.X(106.3), ax.Y(117) + 2, "1, hot", "ink", 14, "start", bold=True)
    f.text(ax.X(103.4), ax.Y(94) + 3, "3, cold", "ink", 14, "end", bold=True)
    f.text(ax.X(110.4), ax.Y(100) + 5, "2", "ink", 14, "start", bold=True)
    f.text(ax.X(99.5), ax.Y(110) + 5, "4", "ink", 14, "end", bold=True)
    f.text(ax.X(105), ax.Y(105) + 5, "0.195 J", "ink", 14, "middle", bold=True)
    return f


@figure("wd-clamp")
def _():
    f = Fig(560, 196, "Three rings. In the first there is one wire, and beside the ring a second one. In the second the wire is inside but far from the middle. In the third there are two wires close together with opposite signs. The readings are 4.35, 4.35 and 0.0 amperes.")
    for k, (wires, said, name) in enumerate((
        (((0, 0, "active", "+"), (76, 10, "compare", "+")), "4.35 A", "another wire outside"),
        (((-36, -18, "active", "+"),), "4.35 A", "not in the middle"),
        (((-11, 0, "active", "+"), (11, 0, "path", "−")), "0.0 A", "there and back"),
    )):
        cx, cy = 90 + 186 * k, 72
        f.circle(cx, cy, 56, "ink", None, 9)
        f.line(cx - 7, cy + 50, cx - 7, cy + 62, "warn", 2.4)
        for x, y, c, s in wires:
            f.circle(cx + x, cy + y, 10, c, c, 1.6)
            f.text(cx + x, cy + y + 5, s, "ink", 15, "middle", bold=True)
        f.text(cx, 158, said, "ink", 15.5, "middle", bold=True)
        f.text(cx, 180, name, "ink", 13.5, "middle")
    return f


@figure("wd-map")
def _():
    f = Fig(620, 330, "Left: wavy contour lines from 0 to 50 with A on the line 10 and B on the line 40. An upper path from A first goes to the left over the line 0 and then to B. A middle path goes straight. A lower path goes on to the line 50 and comes back to B. Right: flat arrows, longer further up, and three loops: 1 is a small square that runs with the clock, 2 a large one against the clock, 3 is an 8 of two equal squares.")
    ax = _Open(f, (12, 28, 336, 280), (-1.0, 5.9), (-0.2, 4.6))
    _isolines(f, ax, 0, 50, -0.1, 4.4)
    a, b = (_isoline(10, 2.2), 2.2), (_isoline(40, 2.2), 2.2)
    _way(f, ax, _smooth([a, (0.55, 2.7), (_isoline(0, 3.3) - 0.02, 3.3), (0.5, 3.95), (1.6, 3.95), (2.7, 3.35), (3.4, 2.7), b]), "path")
    _way(f, ax, _smooth([a, (2, 2.0), (3.1, 2.35), b]), "active")
    _way(f, ax, _smooth([a, (1.9, 1.2), (3.0, 0.5), (4.2, 0.35), (_isoline(50, 0.95) + 0.02, 0.95), (4.85, 1.75), b]), "done")
    for (x, y), s, dx, dy in ((a, "A", -13, 10), (b, "B", 14, -4)):
        f.dot(ax.X(x), ax.Y(y), "ink", 6.5)
        f.text(ax.X(x) + dx, ax.Y(y) + dy, s, "ink", 16, "middle", bold=True)
    bx = _Open(f, (376, 28, 232, 280), (-0.3, 5.6), (-0.4, 6.7))
    for y in range(7):
        for x in (0, 2.0, 4.0):
            if y == 0:
                f.dot(bx.X(x), bx.Y(y), "muted", 2)
            else:
                _tip(f, bx.X(x), bx.Y(y), bx.X(x + 0.27 * y), bx.Y(y), "muted", 2, 6)
    def lap(points, colour):
        pts = [(bx.X(x), bx.Y(y)) for x, y in points]
        f.poly(pts, colour, None, 3.2, closed=True)
        for (p, q), (r, s) in zip(pts, pts[1:] + pts[:1], strict=True):
            _tip(f, p + 0.35 * (r - p), q + 0.35 * (s - q), p + 0.62 * (r - p), q + 0.62 * (s - q), colour, 3.2, 9)
    lap([(0.4, 4.5), (0.4, 5.6), (1.5, 5.6), (1.5, 4.5)], "active")
    lap([(2.9, 3.6), (5.1, 3.6), (5.1, 5.8), (2.9, 5.8)], "path")
    lap([(1.9, 1.5), (1.9, 2.6), (3.0, 2.6), (3.0, 1.5), (1.9, 1.5), (0.8, 1.5), (0.8, 0.4), (1.9, 0.4)], "done")
    for x, y, s in ((0.95, 5.05, "1"), (4.0, 4.7, "2"), (3.45, 2.05, "3")):
        f.text(bx.X(x), bx.Y(y) + 6, s, "ink", 17, "middle", bold=True)
    return f


@figure("wd-marks")
def _():
    f = Fig(290, 214, "Five marks A to E on a ring. A line from A to C cuts it into two loops, the upper one with A, B, C and the lower one with A, C, D, E.")
    spots = {"A": (40, 96), "B": (120, 34), "C": (228, 66), "D": (240, 160), "E": (112, 184)}
    names = "ABCDE"
    for k in range(5):
        p, q = spots[names[k]], spots[names[(k + 1) % 5]]
        good = k < 2
        f.line(*p, *q, "done" if good else "warn", 3.2)
    f.line(*spots["A"], *spots["C"], "path", 3.2, dash=True)
    for s, (x, y) in spots.items():
        f.dot(x, y, "ink", 6)
        f.text(x + {"A": -15, "B": 0, "C": 16, "D": 16, "E": 0}[s], y + {"A": 5, "B": -12, "C": 0, "D": 8, "E": 20}[s], s, "ink", 15, "middle", bold=True)
    f.text(128, 66, "+1 mm", "ink", 14, "middle", bold=True)
    f.text(156, 134, "+104 mm", "ink", 14, "middle", bold=True)
    return f


@figure("wd-heart")
def _():
    f = Fig(440, 316, "A closed path in the plane of volume and pressure. It runs low from 50 to 120 on the volume axis, rises to a pressure of 80, goes back to the left over 120 at a volume of 90 down to 100 at a volume of 50, and falls. Arrows run against the clock.")
    ax = _Open(f, (60, 14, 350, 250), (38, 132), (0, 134))
    pts = [(50, 5), (120, 10), (120, 80), (90, 120), (50, 100)]
    f.poly([(ax.X(x), ax.Y(y)) for x, y in pts], "active", "active", 3.2, closed=True)
    for k, (a, b) in enumerate(zip(pts, pts[1:] + pts[:1], strict=True)):
        mid = lambda t, a=a, b=b: (ax.X(a[0] + t * (b[0] - a[0])), ax.Y(a[1] + t * (b[1] - a[1])))  # noqa: E731
        _tip(f, *mid(0.4), *mid(0.58), "active", 3.2, 12)
        f.dot(*mid(0), "ink", 4.5)
        name, dx, dy, anchor = (("fills", 0, -12, "middle"), ("presses", -10, 5, "end"), ("drives out", 14, -4, "start"), ("", 0, 0, "middle"), ("relaxes", 11, 5, "start"))[k]
        x, y = mid(0.5)
        if name:
            f.text(x + dx, y + dy, name, "ink", 14, anchor, bold=True)
    f.line(ax.X(38), ax.Y(0), ax.X(132), ax.Y(0), "ink", 1.4)
    f.line(ax.X(38), ax.Y(0), ax.X(38), ax.Y(134), "ink", 1.4)
    for v in (50, 90, 120):
        f.text(ax.X(v), ax.Y(0) + 18, str(v), "ink", 13, "middle")
    for p in (40, 80, 120):
        f.text(ax.X(38) - 7, ax.Y(p) + 5, str(p), "ink", 13, "end")
    f.text(ax.X(85), ax.Y(0) + 38, "volume V in ml", "ink", 13.5, "middle")
    f.text(ax.X(38.8), ax.Y(130) + 2, "pressure p in mmHg", "ink", 13, "start")
    return f


@figure("wd-snow")
def _():
    f = Fig(420, 272, "A round hollow with three inner rings. From W on the left rim to O on the right rim run three ways: straight through the middle, half round on the rim, and straight in, half round on an inner ring and straight out.")
    cx, cy, s = 210, 134, 2.2
    f.circle(cx, cy, 50 * s, "muted", "muted", 1.6)
    for r, cost in ((37.5, 2), (25, 3), (12.5, 4)):
        f.circle(cx, cy, r * s, "muted", None, 1.4)
        f.text(cx, cy + r * s - 5, str(cost), "ink", 13, "middle")
    f.line(cx - 50 * s, cy, cx + 50 * s, cy, "warn", 3.2)
    f.poly([(cx - 50 * s * math.cos(math.pi * k / 60), cy - 50 * s * math.sin(math.pi * k / 60)) for k in range(61)], "done", None, 3.4, closed=False)
    f.poly([(cx - 30 * s * math.cos(math.pi * k / 60), cy - 30 * s * math.sin(math.pi * k / 60)) for k in range(61)], "path", None, 3.4, closed=False)
    for x in (-50, 30):
        f.line(cx + x * s, cy - 3.4, cx + (x + 20) * s, cy - 3.4, "path", 3.2)
    for x, t, dx in ((-50, "west", -12), (50, "east", 12)):
        f.dot(cx + x * s, cy, "ink", 6.5)
        f.text(cx + x * s + dx, cy + 5, t, "ink", 14.5, "end" if x < 0 else "start", bold=True)
    f.text(cx, cy + 50 * s + 17, "1", "ink", 13, "middle")
    return f


@figure("wd-cases")
def _():
    f = Fig(520, 226, "Two holes side by side, marked 3 and minus 2. A large oval goes round both, against the clock. A line in the form of an 8 goes against the clock round the left hole and with the clock round the right one. A small loop lies on the far right and goes round neither.")
    a, b, y = (170, 108), (310, 108), 108
    for (x, q), s in ((a, "3"), (b, "−2")):
        f.circle(x, q, 15, "warn", "warn", 1.8)
        f.text(x, q + 6, s, "ink", 15, "middle", bold=True)
    oval = [(240 + 172 * math.cos(2 * math.pi * k / 90), y - 92 * math.sin(2 * math.pi * k / 90)) for k in range(91)]
    f.poly(oval, "path", None, 3.2)
    _tip(f, *oval[21], *oval[24], "path", 3.2, 12)
    eight = []
    for k in range(121):
        t = 2 * math.pi * k / 120
        eight.append((240 - 122 * math.sin(t), y - 92 * math.sin(t) * math.cos(t) * 1.0))
    f.poly(eight, "active", None, 3.2)
    _tip(f, *eight[14], *eight[16], "active", 3.2, 12)
    _tip(f, *eight[74], *eight[76], "active", 3.2, 12)
    ring = [(468 + 34 * math.cos(2 * math.pi * k / 60), y + 40 * math.sin(-2 * math.pi * k / 60)) for k in range(61)]
    f.poly(ring, "done", None, 3.2)
    _tip(f, *ring[14], *ring[17], "done", 3.2, 11)
    f.text(240, 218, "round both", "ink", 13.5, "middle", bold=True)
    f.text(240, 82, "8", "ink", 15, "middle", bold=True)
    f.text(468, 172, "round neither", "ink", 13.5, "middle", bold=True)
    return f


@figure("wd-rank")
def _():
    f = Fig(620, 214, "Three copies of a network with six dots A to F. Arrows run round the ring from A to F and back to A, and two more from A to C and from E to A. The numbers on the left are 1 on the ring and 2 on the two others. In the middle they are 0.4 and 0.8, with minus 0.8 from C to D and from D to E. On the right they are 0.6 and 1.2, with 1.8 from C to D and from D to E.")
    spots = {"A": (18, 86), "B": (54, 24), "C": (128, 20), "D": (176, 80), "E": (132, 148), "F": (56, 150)}
    ways = ("AB", "BC", "AC", "CD", "DE", "EF", "FA", "EA")
    parts = ((1, 1, 2, 1, 1, 1, 1, 2), (0.4, 0.4, 0.8, -0.8, -0.8, 0.4, 0.4, 0.8), (0.6, 0.6, 1.2, 1.8, 1.8, 0.6, 0.6, 1.2))
    shift = {"AB": (-13, -3), "BC": (0, -8), "AC": (10, 16), "CD": (15, -4), "DE": (17, 10), "EF": (0, 18), "FA": (-14, 11), "EA": (6, 16)}
    for k, (row, colour, name) in enumerate(zip(parts, ("path", "done", "active"), ("the numbers", "from scores", "in circles"), strict=True)):
        ox = 10 + 206 * k
        for w, v in zip(ways, row, strict=True):
            (a, b), (c, d) = spots[w[0]], spots[w[1]]
            if v < 0:
                a, b, c, d = c, d, a, b
            n = math.hypot(c - a, d - b)
            _tip(f, ox + a, b, ox + c - 7 * (c - a) / n, d - 7 * (d - b) / n, colour, 1.4 + 1.1 * abs(v), 10)
            dx, dy = shift[w]
            f.text(ox + (a + c) / 2 + dx, (b + d) / 2 + dy, f"{abs(v):g}", "ink", 13.5, "middle", bold=True)
        for s, (x, y) in spots.items():
            f.dot(ox + x, y, "ink", 5)
            f.text(ox + x + {"A": -4, "B": -10, "C": 11, "D": 13, "E": 12, "F": -12}[s], y + {"A": 20, "B": -6, "C": -4, "D": 5, "E": 14, "F": 14}[s], s, "ink", 14, "middle", bold=True)
        f.text(ox + 96, 202, name, "ink", 14, "middle", bold=True)
    return f


# -- 16.3 divergence, curl and the laplacian -----------------------------------


def _patch(f, cx, cy, half, m=((1, 0), (0, 1)), colour="active", fill="active", width=2.6, dash=False, dots=True):
    """A square of floats round a pixel, moved by the matrix m (up is up)."""
    pts = []
    for a, b in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        x, y = half * a, half * b
        pts.append((cx + m[0][0] * x + m[0][1] * y, cy - m[1][0] * x - m[1][1] * y))
    f.poly(pts, colour, fill, width, closed=True, dash=dash)
    if dots:
        for x, y in pts:
            f.dot(x, y, colour, 4)
    return pts


def _rods(f, x, y, turn, r=17, colour="ink"):
    """A cork with a cross of rods; the marked rod carries a dot."""
    a = math.radians(turn)
    c, s = r * math.cos(a), r * math.sin(a)
    f.line(x + s, y + c, x - s, y - c, "muted", 2.4)
    f.line(x - c, y + s, x + c, y - s, colour, 3)
    f.circle(x, y, 6, colour, "solid-" + colour if colour != "ink" else "ink", 1.6)
    f.dot(x + c, y - s, "active", 5)


@figure("wr-floats")
def _():
    f = Fig(560, 304, "Two equal square maps, 20 kilometres wide. On the left about two hundred dots stand in even rows. On the right most of the map is empty. More than half of the dots are in one tiny spot, marked by a ring, and the others lie scattered along bent lines.")
    s = 234
    for x0, name in ((22, "at the start"), (304, "a week later")):
        f.rect(x0, 14, s, s, "muted", None, 1.4)
        f.text(x0 + s / 2, 270, name, "ink", 14.5, "middle", bold=True)
    for i in range(14):
        for k in range(14):
            f.dot(22 + 9 + 16.6 * i, 14 + 9 + 16.6 * k, "active", 2.6)
    cx, cy = 304 + 104, 14 + 100
    f.circle(cx, cy, 13, "done", None, 2.2)
    f.dot(cx, cy, "active", 3.4)
    f.text(cx + 21, cy - 12, "more than half", "ink", 14, "start", bold=True)
    for k in range(80):
        t = (k * 0.618034) % 1
        a = 0.7 + 4.6 * t
        r = 24 + 82 * t + 7 * math.sin(7.3 * k)
        x, y = cx + r * math.cos(a) * 1.02, cy + 14 + r * math.sin(a)
        if k % 5 == 0:
            x, y = 304 + 14 + (k * 47) % 205, 14 + 150 + (k * 31) % 76
        if abs(y - (cy - 16)) < 12 and x > cx + 14:
            continue
        f.dot(min(max(x, 312), 530), min(max(y, 22), 240), "active", 2.6)
    f.text(280, 294, "each map: 20 km by 20 km", "ink", 13, "middle")
    return f


@figure("wr-patch")
def _():
    f = Fig(560, 290, "Left: a square of four dots with a fifth in the middle. Arrows on the east and the west side point inwards and along the side, and so do arrows on the north and the south side. Right: the same square dashed, and over it a smaller one that leans to the left at the top and rises to the right.")
    cx, cy, h = 142, 142, 74
    _patch(f, cx, cy, h)
    f.dot(cx, cy, "active", 5)
    for dx, dy, vx, vy in ((h, 0, -0.2, 0.6), (-h, 0, 0.2, -0.6), (0, h, -0.4, -0.1), (0, -h, 0.4, 0.1)):
        for q in (-0.45, 0.45):
            x = cx + dx + (0 if dx else q * h * 1.0)
            y = cy - dy + (0 if dy else q * h * 1.0)
            _tip(f, x, y, x + 78 * vx, y - 78 * vy, "path", 2.8, 9)
    f.text(cx, 272, "now", "ink", 14.5, "middle", bold=True)
    cx = 412
    _patch(f, cx, cy, h, colour="muted", fill=None, width=1.8, dash=True, dots=False)
    _patch(f, cx, cy, h, ((0.88, -0.24), (0.36, 0.94)))
    f.dot(cx, cy, "active", 5)
    f.text(cx, 272, "a while later", "ink", 14.5, "middle", bold=True)
    return f


@figure("wr-five")
def _():
    f = Fig(560, 408, "Five small maps of arrows. In each a dashed square of floats and a solid shape a moment later. Straight out: the shape is larger. Saddle: longer and lower. Side wind: it leans to the right. Wheel: turned. Spring: wider across the way and shorter along it.")
    fields = [
        ("straight out", lambda x, y: (x, y), 0.55, "2", 0.62, 0.55),
        ("saddle", lambda x, y: (x, -y), 0.55, "0", 0.72, 0.95),
        ("side wind", lambda x, y: (y, 0.0), 0.9, "0", 0.2, 1.05),
        ("wheel", lambda x, y: (-y, x), 0.75, "0", 1.05, 0.5),
        ("spring, 1/r", lambda x, y: (x / (x * x + y * y), y / (x * x + y * y)), 1.15, "0", 0.95, 0.5),
    ]
    boxes = [(16, 12), (196, 12), (376, 12), (106, 212), (286, 212)]
    for (name, field, time, d, mx, my), (bx, by) in zip(fields, boxes):
        ax = _Open(f, (bx, by, 168, 150), (-2.24, 2.24), (-2, 2))
        f.rect(bx, by, 168, 150, "muted", None, 1.1)
        places = [(x, y) for x in (-1.8, -0.9, 0, 0.9, 1.8) for y in (-1.5, -0.75, 0, 0.75, 1.5) if x * x + y * y > 0.3]
        big = 0.22 if name != "spring, 1/r" else 0.36
        _arrows(f, ax, field, places, big, "muted", 1.7, 5, False)
        s = 0.3
        old = [(mx + s * a, my + s * b) for a, b in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
        ring = []
        for k in range(4):
            (a, b), (c, e) = old[k], old[(k + 1) % 4]
            for j in range(8):
                ring.append(_drift(field, (a + (c - a) * j / 8, b + (e - b) * j / 8), time)[-1])
        f.poly([(ax.X(x), ax.Y(y)) for x, y in old], "ink", None, 1.8, closed=True, dash=True)
        f.poly([(ax.X(x), ax.Y(y)) for x, y in ring], "active", "active", 2.6, closed=True)
        f.text(bx + 84, by + 170, name, "ink", 14, "middle", bold=True)
        f.text(bx + 84, by + 187, "divergence " + d, "ink", 13, "middle")
    return f


@figure("wr-box")
def _():
    f = Fig(440, 266, "A square box with an arrow through each side. The arrow that enters on the left is shorter than the one that leaves on the right, and the arrow that enters below is a little shorter than the one that leaves above.")
    x0, y0, w, h = 150, 74, 140, 116
    f.rect(x0, y0, w, h, "ink", None, 2.4)
    for q in (0.3, 0.7):
        y = y0 + h * q
        _tip(f, x0 - 28, y, x0 + 28, y, "path", 3.2, 10)
        _tip(f, x0 + w - 28, y, x0 + w + 56, y, "active", 3.2, 10)
        x = x0 + w * q
        _tip(f, x, y0 + h + 22, x, y0 + h - 22, "path", 3.2, 10)
        _tip(f, x, y0 + 22, x, y0 - 34, "active", 3.2, 10)
    f.text(x0 - 40, y0 + h / 2 + 5, "in: P", "ink", 14.5, "end", bold=True)
    f.text(x0 + w + 64, y0 + h / 2 + 5, "out: P + Pₓh", "ink", 14.5, "start", bold=True)
    f.text(x0 + w / 2, y0 + h + 44, "in: Q", "ink", 14.5, "middle", bold=True)
    f.text(x0 + w / 2, 26, "out: a little more than Q", "ink", 14.5, "middle", bold=True)
    f.text(x0 + w / 2, y0 + h / 2 + 5, "h · k", "ink", 15, "middle")
    return f


@figure("wr-sink")
def _():
    f = Fig(560, 224, "The sea from the side. At the surface arrows run together from the left and from the right. In the middle they bend and go down. Above them several floats lie close together.")
    f.rect(20, 48, 520, 156, "path", "path", 0)
    f.line(20, 48, 540, 48, "ink", 2.4)
    f.line(20, 134, 540, 134, "muted", 1.4, dash=True)
    f.text(30, 152, "20 m deep", "ink", 13, "start")
    for side in (-1, 1):
        for y, e in ((66, 14), (90, 34), (114, 54)):
            pts = _smooth([(280 + side * 226, y), (280 + side * 150, y), (280 + side * (e + 20), y + 3), (280 + side * e, y + 30), (280 + side * e, 180)])
            f.poly(pts, "path", None, 2.8, closed=False)
            _tip(f, 280 + side * e, 178, 280 + side * e, 192, "path", 2.8, 10)
            _tip(f, 280 + side * 180, y, 280 + side * 164, y, "path", 2.8, 10)
    for x in (-60, -36, -15, 6, 26, 47, 68):
        f.circle(280 + x, 44, 7, "active", "solid-active", 1.5)
    for x in (-226, -140, 150, 238):
        f.circle(280 + x, 44, 7, "active", "solid-active", 1.5)
    f.text(280, 24, "floats", "ink", 14.5, "middle", bold=True)
    return f


@figure("wr-cork")
def _():
    f = Fig(520, 244, "Left: a flat rod through a cork, with an arrow upwards at its right end and one downwards at its left end, and a bent arrow against the clock. Right: an upright rod with an arrow to the right at the top and one to the left at the bottom, and a bent arrow with the clock.")
    for k, cx in enumerate((136, 384)):
        cy = 106
        if k == 0:
            f.line(cx - 78, cy, cx + 78, cy, "ink", 4)
            for d in (78, 42):
                _tip(f, cx + d, cy, cx + d, cy - 0.66 * d, "path", 3, 10)
                _tip(f, cx - d, cy, cx - d, cy + 0.66 * d, "path", 3, 10)
        else:
            f.line(cx, cy - 78, cx, cy + 78, "ink", 4)
            for d in (78, 42):
                _tip(f, cx, cy - d, cx + 0.66 * d, cy - d, "path", 3, 10)
                _tip(f, cx, cy + d, cx - 0.66 * d, cy + d, "path", 3, 10)
        f.circle(cx, cy, 13, "active", "solid-active", 2)
        f.text(cx, 212, ("turns with ∂Q/∂x", "turns with −∂P/∂y")[k], "ink", 14.5, "middle", bold=True)
        r = 28
        a0, a1 = ((-60, 60), (150, 30))[k]
        pts = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * j / 20)), cy - r * math.sin(math.radians(a0 + (a1 - a0) * j / 20))) for j in range(21)]
        f.poly(pts, "done", None, 2.6, closed=False)
        (x0, y0), (x1, y1) = pts[-3], pts[-1]
        _tip(f, x0, y0, x1, y1, "done", 2.6, 9)
    f.text(136, 230, "against the clock", "ink", 13, "middle")
    f.text(384, 230, "with the clock", "ink", 13, "middle")
    return f


@figure("wr-turns")
def _():
    f = Fig(560, 252, "Three corks with a cross, one end marked by a dot. On the wheel the marked end points away from the middle all the way round. In the whirl it points to the right at every place. In the side wind the cork moves to the right on a straight line, and the marked end turns downwards.")
    for cx, own in ((98, True), (292, False)):
        cy, r = 106, 66
        f.circle(cx, cy, r, "path", None, 1.8, dash=True)
        for a in (0, 60, 120, 180, 240, 300):
            _rods(f, cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)), a if own else 0, 16)
        a = 30
        x, y = cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))
        _tip(f, x + 3, y + 5, x - 3, y - 5, "path", 2.6, 9)
    for y, long in ((48, 146), (126, 100), (158, 74)):
        _tip(f, 398, y, 398 + long, y, "path", 2.4, 8)
    for k in range(3):
        _rods(f, 420 + 48 * k, 88, -40 * k, 16)
    for cx, name, curl in ((98, "wheel", "curl 2"), (292, "whirl, 1/r", "curl 0"), (464, "side wind", "curl −1")):
        f.text(cx, 220, name, "ink", 14.5, "middle", bold=True)
        f.text(cx, 239, curl, "ink", 13.5, "middle")
    return f


@figure("wr-split")
def _():
    f = Fig(560, 178, "Five shapes in a row. A round patch becomes a leaning ellipse. This is the same as three changes together: the circle gets smaller, a mark on the circle turns against the clock, and the circle becomes long in one direction and thin in the other.")

    def blob(cx, m, colour, mark=True):
        pts = []
        for j in range(49):
            a = 2 * math.pi * j / 48
            x, y = 40 * math.cos(a), 40 * math.sin(a)
            pts.append((cx + m[0][0] * x + m[0][1] * y, 74 - m[1][0] * x - m[1][1] * y))
        f.circle(cx, 74, 40, "muted", None, 1.5, dash=True)
        f.poly(pts, colour, colour, 2.6, closed=True)
        if mark:
            f.line(cx, 74, pts[0][0], pts[0][1], colour, 2.6)
            f.dot(pts[0][0], pts[0][1], colour, 4.5)

    g, t = 0.8, math.radians(28)
    s, c = 0.10, 0.28
    R = ((math.cos(t), -math.sin(t)), (math.sin(t), math.cos(t)))
    S = ((1 - s, c), (c, 1 + s))
    mul = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))  # noqa: E731
    whole = mul(S, R)
    whole = tuple(tuple(g * v for v in row) for row in whole)
    for cx, m, name, colour in ((60, whole, "all together", "active"), (210, ((g, 0), (0, g)), "growing", "path"), (352, R, "turning", "done"), (494, S, "stretching", "compare")):
        blob(cx, m, colour)
        f.text(cx, 148, name, "ink", 14.5, "middle", bold=True)
    for x, sgn in ((136, "="), (281, "+"), (423, "+")):
        f.text(x, 76, sgn, "ink", 24, "middle", bold=True)
    return f


@figure("wr-star")
def _():
    f = Fig(560, 222, "Three small crosses of five numbers. Left: 10 in the middle, 12, 8, 11 and 13 round it, mean 11. Middle: 10 in the middle, 14, 6, 9 and 11 round it, mean 10. Right: 10 in the middle, 9, 7, 8 and 8 round it, mean 8.")
    for cx, (l, r, u, d), mean, said in ((96, (12, 8, 11, 13), "11", "positive"), (280, (14, 6, 9, 11), "10", "zero"), (464, (9, 7, 8, 8), "8", "negative")):
        cy = 88
        for dx, dy, v in ((-60, 0, l), (60, 0, r), (0, -60, u), (0, 60, d)):
            f.line(cx, cy, cx + dx, cy + dy, "muted", 2)
            f.circle(cx + dx, cy + dy, 19, "path", "path", 2)
            f.text(cx + dx, cy + dy + 1, str(v), "ink", 16, "middle", bold=True)
        f.circle(cx, cy, 21, "active", "active", 2.4)
        f.text(cx, cy + 1, "10", "ink", 16.5, "middle", bold=True)
        f.text(cx, 190, "neighbours: " + mean, "ink", 14, "middle")
        f.text(cx, 211, said, "ink", 14.5, "middle", bold=True)
    return f


@figure("wr-storm")
def _():
    f = Fig(420, 366, "A town in the middle and four weather stations round it, 20 kilometres away. The wind at the west station blows to the east, at the east station to the north and a little west, at the south station to the north, and at the north station to the south-west.")
    cx, cy, s = 206, 184, 120
    f.circle(cx, cy, s, "muted", None, 1.4, dash=True)
    f.rect(cx - 10, cy - 10, 20, 20, "ink", "ink", 1.6)
    f.text(cx, cy + 30, "town", "ink", 14, "middle", bold=True)
    for dx, dy, (p, q), name, tx, ty, anchor in (
        (-s, 0, (6, 1), "(6, 1)", -14, 6, "end"),
        (s, 0, (-2, 5), "(−2, 5)", 14, 14, "start"),
        (0, s, (1, 4), "(1, 4)", 14, 20, "start"),
        (0, -s, (-3, -2), "(−3, −2)", 14, -8, "start"),
    ):
        x, y = cx + dx, cy + dy
        _tip(f, x, y, x + 11 * p, y - 11 * q, "path", 3.4, 11)
        f.dot(x, y, "active", 6)
        f.text(x + tx, y + ty, name, "ink", 14.5, anchor, bold=True)
    f.line(cx - s, 346, cx, 346, "ink", 1.6)
    f.line(cx - s, 341, cx - s, 351, "ink", 1.6)
    f.line(cx, 341, cx, 351, "ink", 1.6)
    f.text(cx + 12, 351, "20 km", "ink", 13.5, "start")
    return f


@figure("wr-chip")
def _():
    f = Fig(360, 262, "Five sensors in a cross. The middle one says 74, the left one 68, the right one 72, the upper one 71 and the lower one 69.")
    cx, cy, s = 170, 124, 84
    for k in range(-1, 2):
        f.line(cx - 1.35 * s, cy + k * s, cx + 1.35 * s, cy + k * s, "muted", 1.2)
        f.line(cx + k * s, cy - 1.3 * s, cx + k * s, cy + 1.3 * s, "muted", 1.2)
    for dx, dy, v, c in ((-1, 0, 68, "path"), (1, 0, 72, "path"), (0, -1, 71, "path"), (0, 1, 69, "path"), (0, 0, 74, "active")):
        f.rect(cx + dx * s - 21, cy + dy * s - 17, 42, 34, c, c, 2.2)
        f.text(cx + dx * s, cy + dy * s + 1, str(v), "ink", 17, "middle", bold=True)
    f.line(cx, 248, cx + s, 248, "ink", 1.6)
    f.line(cx, 243, cx, 253, "ink", 1.6)
    f.line(cx + s, 243, cx + s, 253, "ink", 1.6)
    f.text(cx + s + 10, 253, "5 mm", "ink", 13.5, "start")
    return f


@figure("wr-two")
def _():
    f = Fig(560, 262, "Two wind maps. On map A seven lines run together from left to right, and the arrows on them get longer. On map B the lines are parallel, and the arrows get shorter from left to right.")
    for k, bx in enumerate((14, 294)):
        ax = _Open(f, (bx, 14, 252, 206), (0, 10), (-5, 5))
        f.rect(bx, 14, 252, 206, "muted", None, 1.2)
        for c in (-4.2, -2.8, -1.4, 0, 1.4, 2.8, 4.2):
            at = (lambda x, c=c: c / (1 + 0.16 * x)) if k == 0 else (lambda x, c=c: c)
            f.poly([(ax.X(j / 4), ax.Y(at(j / 4))) for j in range(41)], "muted", None, 1.6, closed=False)
        for x in (0.7, 3.3, 6.2):
            for c in (-4.2, -1.4, 1.4, 4.2):
                if k == 0:
                    y, long = c / (1 + 0.16 * x), 1.35 * (1 + 0.16 * x)
                    slope = -0.16 * c / (1 + 0.16 * x) ** 2
                else:
                    y, long, slope = c, 2.4 * (1 - 0.075 * x), 0
                _tip(f, ax.X(x), ax.Y(y), ax.X(x + long), ax.Y(y + slope * long), "path", 3.2, 10)
        f.text(bx + 126, 246, "map " + "AB"[k], "ink", 15, "middle", bold=True)
    return f


@figure("wr-patches")
def _():
    f = Fig(560, 178, "Four dashed squares, each with a solid shape over it. A: the same square turned against the clock. B: a smaller rectangle, a little higher than wide. C: the upper side has slipped to the right. D: a wide and low rectangle.")
    t = math.radians(17)
    shapes = (
        ("A", ((math.cos(t), -math.sin(t)), (math.sin(t), math.cos(t)))),
        ("B", ((0.8, 0), (0, 0.9))),
        ("C", ((1, 0.3), (0, 1))),
        ("D", ((1.25, 0), (0, 0.8))),
    )
    for k, (name, m) in enumerate(shapes):
        cx = 76 + 136 * k
        _patch(f, cx, 72, 40, colour="muted", fill=None, width=1.8, dash=True, dots=False)
        _patch(f, cx, 72, 40, m)
        f.text(cx, 160, name, "ink", 16, "middle", bold=True)
    return f


@figure("wr-log")
def _():
    f = Fig(292, 206, "A curve of the angle over the time. It starts at 90 degrees, falls steeply, passes 45 degrees at 8 seconds and 10 degrees at 47 seconds, and then comes slowly nearer to 0.")
    ax = _Open(f, (40, 12, 238, 156), (0, 100), (0, 95))
    f.line(ax.X(0), ax.Y(0), ax.X(100), ax.Y(0), "ink", 1.6)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(95), "ink", 1.6)
    f.poly([(ax.X(t), ax.Y(math.degrees(math.atan2(1, 0.12 * t)))) for t in range(101)], "active", None, 3, closed=False)
    f.dot(ax.X(47.3), ax.Y(10), "active", 5)
    for t in (0, 50, 100):
        f.text(ax.X(t), ax.Y(0) + 17, str(t), "ink", 12.5, "middle")
    f.text(ax.X(50), ax.Y(0) + 34, "seconds", "ink", 13, "middle")
    for a in (0, 45, 90):
        f.text(ax.X(0) - 7, ax.Y(a) + 4.5, f"{a}°", "ink", 12.5, "end")
    f.text(ax.X(50), ax.Y(24), "10° at 47 s", "ink", 13, "middle")
    return f


@figure("wr-grid")
def _():
    f = Fig(400, 236, "Two empty boxes A and B side by side. A has the neighbours 20 on the left, 24 above and 22 below. B has 30 on the right, 28 above and 26 below.")
    s, x0, y0 = 84, 116, 116
    for i, j, v in ((-1, 0, "20"), (0, -1, "24"), (0, 1, "22"), (2, 0, "30"), (1, -1, "28"), (1, 1, "26"), (0, 0, "A"), (1, 0, "B")):
        x, y = x0 + s * i, y0 + s * j
        for a, b in (((0, 0), (1, 0)), ((0, 0), (0, 1)), ((0, 0), (0, -1)), ((1, 0), (1, 1)), ((1, 0), (1, -1)), ((0, 0), (-1, 0)), ((1, 0), (2, 0))):
            if a == (i, j):
                f.line(x, y, x0 + s * b[0], y0 + s * b[1], "muted", 1.8)
    for i, j, v in ((-1, 0, "20"), (0, -1, "24"), (0, 1, "22"), (2, 0, "30"), (1, -1, "28"), (1, 1, "26"), (0, 0, "A"), (1, 0, "B")):
        x, y = x0 + s * i, y0 + s * j
        c = "active" if v in "AB" else "path"
        f.rect(x - 22, y - 18, 44, 36, c, c, 2.2)
        f.text(x, y + 1, v, "ink", 17, "middle", bold=True)
    return f


@figure("wr-tea")
def _():
    f = Fig(292, 214, "A cup from the side. Along the bottom arrows run inwards from both walls, in the middle they rise, at the surface they run outwards, and at the walls they go down. A small heap of leaves lies on the bottom in the middle.")
    f.rect(26, 34, 240, 140, "warn", "warn", 0)
    f.poly([(26, 18), (26, 176), (266, 176), (266, 18)], "ink", None, 3, closed=False)
    f.line(26, 34, 266, 34, "ink", 1.6)
    for side in (-1, 1):
        ring = _smooth([(146 + side * 14, 150), (146 + side * 14, 100), (146 + side * 22, 58), (146 + side * 60, 50), (146 + side * 96, 62), (146 + side * 104, 104), (146 + side * 96, 148), (146 + side * 60, 160), (146 + side * 30, 160)])
        f.poly(ring, "path", None, 2.6, closed=False)
        _tip(f, 146 + side * 14, 108, 146 + side * 14, 94, "path", 2.6, 9)
        _tip(f, 146 + side * 52, 51, 146 + side * 68, 51, "path", 2.6, 9)
        _tip(f, 146 + side * 104, 96, 146 + side * 104, 112, "path", 2.6, 9)
        _tip(f, 146 + side * 70, 158, 146 + side * 52, 161, "path", 2.6, 9)
    for x, y in ((-14, 171), (-5, 171), (4, 171), (13, 171), (-9, 165), (0, 165), (9, 165)):
        f.dot(146 + x, y, "active", 4.5)
    f.text(146, 202, "leaves", "ink", 14, "middle", bold=True)
    return f


@figure("wr-ring")
def _():
    f = Fig(292, 356, "Four rings of four cells. The numbers in the cells are 4, 0, 0, 0 at first, then 3, 0, 1, 0, then 2.5, 0, 1.5, 0, and in the end 2, 0, 2, 0.")
    for k, (row, name) in enumerate((((4, 0, 0, 0), "before"), ((3, 0, 1, 0), "one repair"), ((2.5, 0, 1.5, 0), "two repairs"), ((2, 0, 2, 0), "in the end"))):
        cx, cy, r = 76 + 142 * (k % 2), 68 + 172 * (k // 2), 42
        f.circle(cx, cy, r, "muted", None, 1.8)
        for j, v in enumerate(row):
            a = math.radians(90 - 90 * j)
            x, y = cx + r * math.cos(a), cy - r * math.sin(a)
            c = "active" if v else "path"
            f.circle(x, y, 20, c, c, 2.2)
            f.text(x, y + 1, f"{v:g}", "ink", 15.5, "middle", bold=True)
        f.text(cx, cy + 82, name, "ink", 14, "middle", bold=True)
    return f


# -- 16.4 surface integrals and flux -------------------------------------------


def _see(cx, cy, s, a=0.52, b=0.42, lift=0.86):
    """A view from the front and above: x to the right, y to the back, z up. Gives a function place to pixel."""
    return lambda x, y, z=0.0: (cx + s * (x + b * y), cy + s * (-a * y - lift * z))


def _loop(f, points, colour, fill=None, width=2.4, dash=False):
    f.poly(list(points), colour, fill, width, closed=True, dash=dash)


@figure("bk-net")
def _():
    f = Fig(560, 300, "A small boat on the water moves to the right. A rope goes down to the left to a ring that leans over. Behind the ring a long bag of cloth gets narrower and ends in a jar. Arrows of water come from the right, through the ring.")
    f.line(0, 62, 560, 62, "path", 2)
    f.poly([(452, 48), (538, 48), (522, 74), (464, 74)], "ink", "solid-muted", 2.2, closed=True)
    f.rect(474, 28, 28, 20, "ink", None, 2)
    cx, cy, h, t = 336, 176, 50, math.radians(40)
    up, side = (-math.sin(t), -math.cos(t)), (math.cos(t), -math.sin(t))
    ring = [(cx + h * math.cos(k * math.pi / 24) * up[0] + 11 * math.sin(k * math.pi / 24) * side[0], cy + h * math.cos(k * math.pi / 24) * up[1] + 11 * math.sin(k * math.pi / 24) * side[1]) for k in range(48)]
    top, low = (cx + h * up[0], cy + h * up[1]), (cx - h * up[0], cy - h * up[1])
    jar = (92, 214)
    f.poly([top, (jar[0], jar[1] - 7), (jar[0], jar[1] + 7), low], "active", "active", 2.2, closed=True)
    for k in range(1, 9):
        q = k / 9
        a = (top[0] + q * (jar[0] - top[0]), top[1] + q * (jar[1] - 7 - top[1]))
        b = (low[0] + q * (jar[0] - low[0]), low[1] + q * (jar[1] + 7 - low[1]))
        f.line(*a, *b, "active", 1.1)
    f.rect(66, 204, 26, 20, "ink", "solid-compare", 2)
    f.poly(ring, "ink", None, 3.4, closed=True)
    knot = (cx + 52 * side[0], cy + 52 * side[1])
    f.line(466, 66, *knot, "muted", 2.4)
    f.line(*knot, *top, "muted", 1.6)
    f.line(*knot, *low, "muted", 1.6)
    for y in (150, 186, 222):
        _tip(f, 530, y, 440, y, "path", 3, 11)
    _tip(f, 516, 18, 552, 18, "ink", 2.6, 9)
    f.text(464, 246, "water, seen from the net", "path", 13, "middle")
    f.text(366, 270, "the ring", "ink", 13.5, "middle")
    f.text(206, 270, "the bag of cloth", "active", 13.5, "middle")
    f.text(79, 270, "the jar", "ink", 13.5, "middle")
    return f


@figure("bk-slant")
def _():
    f = Fig(560, 250, "Three rings seen from the side, as thick lines. The first stands upright, and the water behind it is a rectangle. The second leans over by forty degrees, and the water is a slanted column of the same length but lower. The third lies along the stream, and there is no water behind it.")
    long, r = 96, 44
    for cx, deg, name in ((52, 0, "θ = 0°"), (238, 40, "θ = 40°"), (430, 90, "θ = 90°")):
        t = math.radians(deg)
        a, b = (cx - r * math.sin(t), 112 - r * math.cos(t)), (cx + r * math.sin(t), 112 + r * math.cos(t))
        if deg < 90:
            f.poly([a, (a[0] + long, a[1]), (b[0] + long, b[1]), b], "path", "path", 1.8, closed=True)
            for q in (0.2, 0.5, 0.8):
                x, y = a[0] + q * (b[0] - a[0]), a[1] + q * (b[1] - a[1])
                _tip(f, x + 4, y, x + long - 6, y, "path", 2.4, 8)
        else:
            for y in (84, 112 - 9, 112 + 9, 140):
                _tip(f, cx - 48, y, cx + 48, y, "path", 2.4, 8)
        f.line(*a, *b, "ink", 6)
        if deg == 40:
            n = (math.cos(t), -math.sin(t))
            _tip(f, 238, 112, 238 + 62 * n[0], 112 + 62 * n[1], "active", 3, 10)
            f.text(238 + 74 * n[0], 112 + 74 * n[1], "n", "active", 15, "middle", bold=True)
            f.arc(238, 112, 34, 0, 40, "active", 2)
            f.text(238 + 47, 112 - 16, "θ", "active", 14, "middle")
        f.text(cx + (long / 2 if deg < 90 else 0), 206, name, "ink", 14.5, "middle", bold=True)
    f.text(100, 230, "all of it", "ink", 13, "middle")
    f.text(286, 230, "77 per cent", "ink", 13, "middle")
    f.text(430, 230, "nothing", "ink", 13, "middle")
    return f


@figure("bk-sail")
def _():
    f = Fig(560, 330, "A triangular sail floats above a flat floor. A long arrow stands on it at a right angle and points up and forwards. On the floor below lies the shadow of the sail, a triangle with a right angle. Dashed lines join the corners of the sail with those of the shadow.")
    s = _see(120, 292, 52, a=0.42, b=0.5)
    floor = [s(-0.7, -0.6), s(5, -0.6), s(5, 4), s(-0.7, 4)]
    f.poly(floor, "muted", None, 1.6, closed=True)
    low = [(0, 0), (4, 0), (0, 3)]
    high = [(0, 0, 2.0), (4, 0, 3.0), (0, 3, 4.0)]
    _loop(f, [s(x, y) for x, y in low], "muted", "solid-muted", 1.4)
    for (x, y), p in zip(low, high):
        f.line(*s(x, y), *s(*p), "muted", 1.4, dash=True)
    _loop(f, [s(*p) for p in high], "active", "active", 2.8)
    for p in high:
        f.dot(*s(*p), "ink", 4.5)
    m = [sum(p[k] for p in high) / 3 for k in range(3)]
    e = [m[k] + 0.32 * v for k, v in enumerate((-1.5, -4, 6))]
    _tip(f, *s(*m), *s(*e), "done", 3.4, 12)
    f.text(s(*e)[0] - 12, s(*e)[1] - 4, "A = (−1.5, −4, 6)", "done", 14.5, "end", bold=True)
    x, y = s(1.25, 0.8)
    f.text(x, y, "shadow: 6", "ink", 13.5, "middle", bold=True)
    x, y = s(2, 0, 2.5)
    f.text(x + 4, y + 17, "a", "active", 15, "middle", bold=True)
    x, y = s(0, 1.5, 3.0)
    f.text(x - 13, y - 5, "b", "active", 15, "middle", bold=True)
    return f


@figure("bk-wall")
def _():
    f = Fig(480, 300, "A spring on the left sends out rays evenly in all directions. A straight upright wall stands to its right. Six of the twenty-four rays hit it. The angle between the lines to its two ends is ninety degrees.")
    cx, cy, u = 172, 150, 110
    for k in range(24):
        a = math.radians(7.5 + 15 * k)
        hit = abs(math.cos(a)) > math.cos(math.radians(45)) and math.cos(a) > 0
        r = u / math.cos(a) - 3 if hit else 128
        _tip(f, cx + 13 * math.cos(a), cy - 13 * math.sin(a), cx + r * math.cos(a), cy - r * math.sin(a), "active" if hit else "path", 2.8 if hit else 2, 9)
    for q in (1, -1):
        f.line(cx, cy, cx + u, cy - q * u, "muted", 1.5, dash=True)
    f.dot(cx, cy, "ink", 7)
    f.line(cx + u, cy - u, cx + u, cy + u, "ink", 7)
    f.text(cx + u + 16, cy - u + 6, "y = 1", "ink", 14, "start")
    f.text(cx + u + 16, cy + u - 6, "y = −1", "ink", 14, "start")
    f.text(cx + u + 16, cy - 10, "the wall:", "ink", 14, "start", bold=True)
    f.text(cx + u + 16, cy + 10, "6 of 24 rays", "active", 14, "start", bold=True)
    f.arc(cx, cy, 44, -45, 45, "active", 2.6)
    return f


def _hill(u, v):
    return (4 * u, 4 * v, 1.35 * math.sin(0.35 + 2.3 * u) * (0.55 + 0.75 * v) + 0.6 * v)


@figure("bk-patch")
def _():
    f = Fig(560, 310, "Left: a flat square map with a net of lines and one small marked rectangle. Right: a bent surface with the same net of lines. The marked piece is a slanted parallelogram on it, with two arrows along its sides and a third that stands at a right angle to it.")
    x0, y0, w = 30, 62, 176
    f.rect(x0, y0, w, w, "ink", None, 2)
    for k in range(1, 6):
        f.line(x0 + k * w / 6, y0, x0 + k * w / 6, y0 + w, "muted", 1.2)
        f.line(x0, y0 + k * w / 6, x0 + w, y0 + k * w / 6, "muted", 1.2)
    f.rect(x0 + 3 * w / 6, y0 + 3 * w / 6, w / 6, w / 6, "active", "solid-active", 2)
    f.text(x0 + w / 2, y0 + w + 20, "u", "ink", 15, "middle", bold=True)
    f.text(x0 - 13, y0 + w / 2, "v", "ink", 15, "middle", bold=True)
    f.text(x0 + w / 2, y0 - 22, "the map", "ink", 14, "middle")
    s = _see(262, 262, 52, a=0.40, b=0.42)
    at = lambda u, v: s(*_hill(u, v))  # noqa: E731
    for k in range(7):
        f.poly([at(k / 6, j / 24) for j in range(25)], "ink" if k in (0, 6) else "muted", None, 2 if k in (0, 6) else 1.2, closed=False)
        f.poly([at(j / 24, k / 6) for j in range(25)], "ink" if k in (0, 6) else "muted", None, 2 if k in (0, 6) else 1.2, closed=False)
    a, b = 3 / 6, 2 / 6
    d = 1 / 6
    _loop(f, [at(a, b), at(a + d, b), at(a + d, b + d), at(a, b + d)], "active", "solid-active", 1.6)
    p, pu, pv = _hill(a, b), _hill(a + d, b), _hill(a, b + d)
    su, sv = [q - r for q, r in zip(pu, p)], [q - r for q, r in zip(pv, p)]
    n = (su[1] * sv[2] - su[2] * sv[1], su[2] * sv[0] - su[0] * sv[2], su[0] * sv[1] - su[1] * sv[0])
    _tip(f, *s(*p), *s(*[q + 1.75 * r for q, r in zip(p, su)]), "compare", 3.2, 10)
    _tip(f, *s(*p), *s(*[q + 1.75 * r for q, r in zip(p, sv)]), "compare", 3.2, 10)
    k = 1.7 / math.sqrt(sum(q * q for q in n))
    e = s(*[q + k * r for q, r in zip(p, n)])
    _tip(f, *s(*p), *e, "done", 3.4, 11)
    f.text(366, 96, "area arrow", "done", 14, "end", bold=True)
    f.text(s(2, 4, 0)[0] + 30, y0 - 22, "the surface", "ink", 14, "middle")
    return f


@figure("bk-dome")
def _():
    f = Fig(560, 262, "Three pictures side by side. In each, six upright arrows of the same length go through a net between the same two points. The first net is a straight line, the second a half circle, the third a deep bag.")
    shapes = [
        ("flat", lambda t: (math.cos(t), 0.0)),
        ("dome", lambda t: (math.cos(t), math.sin(t))),
        ("bag", lambda t: (math.cos(t), 1.55 * math.sin(t) ** 0.8 + 0.22 * math.sin(3 * t))),
    ]
    r = 66
    for k, (name, at) in enumerate(shapes):
        cx, cy = 96 + 184 * k, 182
        pts = [at(math.pi * j / 60) for j in range(61)]
        f.poly([(cx + r * x, cy - r * y) for x, y in pts], "active", "active" if k else None, 3.4, closed=False)
        for i in range(6):
            x = -0.833 + i / 3
            _tip(f, cx + r * x, 226, cx + r * x, 14, "path", 2, 8)
        f.dot(cx - r, cy, "ink", 5.5)
        f.dot(cx + r, cy, "ink", 5.5)
        f.text(cx, 248, name, "ink", 14.5, "middle", bold=True)
    return f


@figure("bk-sky")
def _():
    f = Fig(560, 306, "An eye point in the middle of a transparent ball. To the right stands a small tilted window, and further away a larger one. Lines from the point to the corners of the small window go on to the larger one. Where they pass through the ball, they mark out a four-cornered piece on it.")
    ox, oy = 116, 158
    f.circle(ox, oy, 92, "ink", "path", 2.2)
    f.poly([(ox + 92 * math.cos(k * math.pi / 30), oy + 24 * math.sin(k * math.pi / 30)) for k in range(60)], "muted", None, 1.3, closed=True)
    far = [(414, 74), (524, 14), (532, 192), (422, 258)]
    near = [0.70, 0.66, 0.64, 0.75]
    skin = [58, 88, 88, 58]
    at = lambda k, q: (ox + q * (far[k][0] - ox), oy + q * (far[k][1] - oy))  # noqa: E731
    for x, y in far:
        f.line(ox, oy, x, y, "muted", 1.3, dash=True)
    _loop(f, far, "compare", "compare", 2)
    _loop(f, [at(k, q) for k, q in enumerate(near)], "active", "active", 2.8)
    ball = [at(k, r / math.hypot(far[k][0] - ox, far[k][1] - oy)) for k, r in enumerate(skin)]
    _loop(f, ball, "done", "solid-done", 2.4)
    f.dot(ox, oy, "ink", 6)
    f.text(ox - 12, oy + 2, "you", "ink", 13.5, "end")
    f.text(330, 262, "the window", "active", 14, "middle", bold=True)
    f.text(ox, 274, "the ball with the radius 1", "ink", 13.5, "middle")
    f.text(464, 288, "a larger one, further away", "compare", 13.5, "middle")
    return f


@figure("bk-outside")
def _():
    f = Fig(560, 270, "Two closed bent lines. In the first a spring sits inside, and each of its eight rays leaves through the skin once. In the second the spring sits outside on the left, and each of its rays enters at one place, marked with a minus, and leaves at another, marked with a plus.")
    blob = lambda t: 72 + 15 * math.cos(2 * t + 0.5) + 14 * math.cos(3 * t - 0.4)  # noqa: E731
    skin = [(128 + 1.12 * blob(k * math.pi / 60) * math.cos(k * math.pi / 60), 122 - blob(k * math.pi / 60) * math.sin(k * math.pi / 60)) for k in range(120)]
    f.poly(skin, "active", "active", 3, closed=True)
    sx, sy = 138, 128
    for k in range(8):
        a = 0.3 + k * math.pi / 4
        _tip(f, sx + 9 * math.cos(a), sy - 9 * math.sin(a), sx + 116 * math.cos(a), sy - 116 * math.sin(a), "path", 2.2, 8)
        for (x1, y1), (x2, y2) in zip(skin, skin[1:] + skin[:1]):
            c1 = (x1 - sx) * -math.sin(a) - (y1 - sy) * math.cos(a)
            c2 = (x2 - sx) * -math.sin(a) - (y2 - sy) * math.cos(a)
            if c1 * c2 < 0 and (x1 - sx) * math.cos(a) - (y1 - sy) * math.sin(a) > 0:
                f.dot((x1 + x2) / 2, (y1 + y2) / 2, "done", 5)
    f.dot(sx, sy, "ink", 7)
    f.text(128, 256, "inside: 4π", "ink", 14.5, "middle", bold=True)
    skin = [(x + 306, y) for x, y in skin]
    f.poly(skin, "active", "active", 3, closed=True)
    sx, sy = 284, 122
    for k, a in enumerate((-0.36, -0.12, 0.12, 0.36)):
        _tip(f, sx + 11 * math.cos(a), sy - 11 * math.sin(a), sx + 264 * math.cos(a), sy - 264 * math.sin(a), "path", 2.2, 8)
        cuts = []
        for (x1, y1), (x2, y2) in zip(skin, skin[1:] + skin[:1]):
            c1 = (x1 - sx) * -math.sin(a) - (y1 - sy) * math.cos(a)
            c2 = (x2 - sx) * -math.sin(a) - (y2 - sy) * math.cos(a)
            if c1 * c2 < 0:
                cuts.append(((x1 + x2) / 2, (y1 + y2) / 2))
        for i, (x, y) in enumerate(sorted(cuts)):
            f.circle(x, y, 7.5, "done" if i % 2 else "warn", "solid-done" if i % 2 else "solid-warn", 1.6)
            f.text(x, y + 0.5, "+" if i % 2 else "−", "ink", 13, "middle", bold=True)
    f.dot(sx, sy, "ink", 7)
    f.text(436, 256, "outside: 0", "ink", 14.5, "middle", bold=True)
    return f


@figure("bk-tube")
def _():
    f = Fig(560, 236, "A tube of field lines, wide on the left and narrow on the right. An upright ring closes each end. The arrow through the wide end is short, the arrow through the narrow end is four times as long.")
    half = lambda x: 74 - 37 / (1 + math.exp(-(x - 270) / 46))  # noqa: E731
    cy = 104
    top = [(x, cy - half(x)) for x in range(84, 421, 6)]
    low = [(x, cy + half(x)) for x in range(84, 421, 6)]
    f.poly(top + low[::-1], "path", "path", 1, closed=True)
    for q in (-1, -0.5, 0, 0.5, 1):
        pts = [(x, cy + q * half(x)) for x in range(84, 421, 6)]
        f.poly(pts, "path", None, 2.6 if abs(q) == 1 else 1.5, closed=False)
    for x, name in ((84, "A₁"), (420, "A₂")):
        h = half(x)
        f.poly([(x + 0.2 * h * math.cos(k * math.pi / 24), cy + h * math.sin(k * math.pi / 24)) for k in range(48)], "active", "active", 3, closed=True)
        f.text(x, cy + h + 20, name, "active", 15, "middle", bold=True)
    _tip(f, 84, cy, 84 + 27, cy, "done", 3.4, 10)
    _tip(f, 420, cy, 420 + 108, cy, "done", 3.4, 12)
    f.text(84 - 24, cy, "F₁", "done", 15, "end", bold=True)
    f.text(520, cy - 18, "F₂", "done", 15, "middle", bold=True)
    f.text(252, 220, "half as wide and half as high, so four times as strong", "ink", 13.5, "middle")
    return f


@figure("bk-tunnel")
def _():
    f = Fig(560, 292, "A half circle over a flat line, the tunnel seen from its end. Parallel arrows come from the upper right at thirty degrees to the ground. An angle u is marked from the right side of the ground line up to a point on the film.")
    cx, cy, r = 250, 240, 132
    f.line(20, cy, 540, cy, "ink", 2)
    f.poly([(cx + r * math.cos(k * math.pi / 40), cy - r * math.sin(k * math.pi / 40)) for k in range(41)], "active", "active", 4, closed=False)
    c, s = math.cos(math.radians(30)), math.sin(math.radians(30))
    for u in (-14, 6, 26, 46, 66, 86, 106):
        a = math.radians(u)
        x, y = cx + r * math.cos(a), cy - r * math.sin(a)
        if u < 0:
            continue
        _tip(f, x + 96 * c, y - 96 * s, x + 7 * c, y - 7 * s, "new", 2.6, 10)
    f.line(cx, cy, cx + r * math.cos(math.radians(56)), cy - r * math.sin(math.radians(56)), "ink", 2)
    f.arc(cx, cy, 44, 0, 56, "ink", 2)
    f.text(cx + 60, cy - 28, "u", "ink", 16, "middle", bold=True)
    f.text(cx + 14, cy - 74, "4 m", "ink", 14, "middle")
    f.dot(cx, cy, "ink", 5)
    f.text(cx + r, cy + 20, "u = 0", "ink", 14, "middle")
    f.text(cx - r, cy + 20, "u = π", "ink", 14, "middle")
    f.text(cx, cy + 40, "the ground", "ink", 13.5, "middle")
    a = math.radians(26)
    x, y = cx + r * math.cos(a) + 7 * c, cy - r * math.sin(a) - 7 * s
    f.line(x, y, x + 78, y, "muted", 1.6, dash=True)
    f.arc(x, y, 58, 0, 30, "ink", 2)
    f.text(x + 78, y - 17, "30°", "ink", 14, "middle")
    f.text(474, 54, "light of the Sun", "ink", 14, "middle")
    return f


@figure("bk-door")
def _():
    f = Fig(480, 306, "An open door from the side, two metres high. Above the middle, arrows point to the right, out of the shop, and get longer towards the top. Below the middle, arrows point to the left, into the shop, and get longer towards the ground.")
    x, top, low = 236, 34, 254
    mid, u = (top + low) / 2, (low - top) / 2
    f.rect(8, 8, x - 8, low - 8, "warn", "warn", 0)
    f.rect(x, 8, 236, low - 8, "path", "path", 0)
    f.line(8, low, 472, low, "ink", 2.4)
    f.line(x, 8, x, top, "ink", 9)
    f.line(120, mid, 356, mid, "ink", 1.6, dash=True)
    for k in range(1, 6):
        s = k / 5
        long = 96 * math.sqrt(s)
        _tip(f, x, mid - 0.95 * u * s, x + long, mid - 0.95 * u * s, "warn", 3, 10)
        _tip(f, x, mid + 0.95 * u * s, x - long, mid + 0.95 * u * s, "path", 3, 10)
    f.text(64, 34, "20 °C", "ink", 15, "middle", bold=True)
    f.text(416, 34, "0 °C", "ink", 15, "middle", bold=True)
    f.text(416, mid - 4, "no wind here", "ink", 13.5, "middle")
    f.text(110, 278, "the shop", "ink", 14, "middle")
    f.text(360, 278, "the street", "ink", 14, "middle")
    return f


@figure("bk-rain")
def _():
    f = Fig(560, 282, "Two cans with the same opening. Over the first the rain falls straight down. Over the second it comes at a slant from the left, and one of its arrows is taken apart into a part of eight to the side and a part of six downwards.")
    for cx, wind in ((118, 0), (356, 1)):
        for i in range(-3, 4):
            for j in range(3):
                x, y = cx + 28 * i + (0 if j % 2 else 12), 26 + 54 * j
                dx, dy = (34 if wind else 0), 26
                if y + dy < 186 and x + dx < 446:
                    _tip(f, x, y, x + dx, y + dy, "path", 2, 7)
        f.poly([(cx - 46, 190), (cx - 46, 246), (cx + 46, 246), (cx + 46, 190)], "ink", None, 4, closed=False)
        f.line(cx - 46, 190, cx + 46, 190, "active", 3)
        f.rect(cx - 44, 232, 88, 13, "path", "solid-path", 0)
    f.text(118, 268, "without wind", "ink", 14.5, "middle", bold=True)
    f.text(356, 268, "with wind", "ink", 14.5, "middle", bold=True)
    x, y = 458, 126
    _tip(f, x, y, x + 72, y, "compare", 2.6, 9)
    _tip(f, x + 72, y, x + 72, y + 54, "done", 2.6, 9)
    _tip(f, x, y, x + 71, y + 53, "path", 3.4, 11)
    f.text(x + 36, y - 13, "8", "compare", 15, "middle", bold=True)
    f.text(x + 85, y + 28, "6", "done", 15, "middle", bold=True)
    f.text(x + 26, y + 40, "10", "path", 15, "middle", bold=True)
    return f


@figure("bk-run")
def _():
    f = Fig(480, 268, "Left: a simple figure walks to the right. Above the head and in front of the body a dashed frame marks the two surfaces. Right: an arrow straight down for the fall, an arrow to the left for the walker's own speed, and the slanted arrow that the two make together.")
    f.line(16, 238, 464, 238, "ink", 2)
    f.circle(108, 66, 17, "ink", None, 3)
    f.line(108, 83, 102, 158, "ink", 4)
    f.line(102, 158, 132, 238, "ink", 4)
    f.line(102, 158, 74, 236, "ink", 4)
    f.line(106, 100, 134, 136, "ink", 3.4)
    f.line(106, 100, 80, 134, "ink", 3.4)
    f.line(76, 40, 142, 40, "compare", 5)
    f.line(152, 48, 152, 236, "active", 5)
    f.text(109, 22, "0.15 m²", "compare", 14, "middle", bold=True)
    f.text(162, 142, "0.7 m²", "active", 14, "start", bold=True)
    _tip(f, 60, 254, 160, 254, "ink", 2.4, 9)
    x, y = 392, 60
    _tip(f, x, y, x, y + 114, "path", 3, 10)
    _tip(f, x, y + 114, x - 58, y + 114, "compare", 3, 10)
    _tip(f, x, y, x - 57, y + 112, "active", 3.4, 11)
    f.text(x + 12, y + 56, "fall", "path", 14, "start", bold=True)
    f.text(x - 30, y + 134, "own speed", "compare", 14, "middle", bold=True)
    f.text(x - 44, y + 44, "what the", "active", 14, "end", bold=True)
    f.text(x - 44, y + 62, "walker sees", "active", 14, "end", bold=True)
    return f


@figure("bk-valve")
def _():
    f = Fig(480, 280, "An upright wall with a small hole. On its left side three half circles lie round the hole, and arrows point to the hole from all directions, longer the nearer they are. On the right a thin fast stream leaves the hole.")
    x, cy = 286, 132
    f.line(x, 10, x, cy - 9, "ink", 8)
    f.line(x, cy + 9, x, 254, "ink", 8)
    for r in (46, 76, 112):
        f.poly([(x - 4 + r * math.cos(math.radians(90 + 5 * k)), cy - r * math.sin(math.radians(90 + 5 * k))) for k in range(37)], "active" if r == 76 else "muted", None, 3.4 if r == 76 else 1.6, closed=False, dash=r != 76)
    for k in range(9):
        a = math.radians(100 + 20 * k)
        for r, long in ((112, 13), (76, 26)):
            if r == 112 and k % 2:
                continue
            _tip(f, x - 4 + (r + long) * math.cos(a), cy - (r + long) * math.sin(a), x - 4 + r * math.cos(a), cy - r * math.sin(a), "path", 2.6, 8)
    _tip(f, x + 6, cy, x + 160, cy, "warn", 7, 20)
    f.text(376, cy + 28, "500 cm/s", "warn", 14.5, "middle", bold=True)
    f.text(86, 34, "40 cm/s on", "active", 14.5, "middle", bold=True)
    f.text(86, 52, "this shell", "active", 14.5, "middle", bold=True)
    f.text(x, 270, "the closed valve", "ink", 14, "middle")
    return f


@figure("bk-lantern")
def _():
    f = Fig(480, 268, "Two cylinders made of flat triangles, seen a little from above. The left one looks like a cut stone. The right one has many low rings, and its triangles lie nearly flat, like the folds of a paper lantern.")
    look = (0.0, -math.cos(0.38), math.sin(0.38))
    for cx, m in ((124, 3), (356, 12)):
        put = lambda p: (cx + 92 * p[0], 212 - 152 * p[2] * math.cos(0.38) - 92 * p[1] * math.sin(0.38))  # noqa: E731, B023
        tri = []
        at = lambda i, k: (math.cos((k + i / 2) * math.pi / 3 + 0.2), math.sin((k + i / 2) * math.pi / 3 + 0.2), i / m)  # noqa: E731, B023
        for i in range(m):
            for k in range(6):
                tri.append((at(i, k), at(i, k + 1), at(i + 1, k)))
                tri.append((at(i + 1, k), at(i, k + 1), at(i + 1, k + 1)))
        back = []
        for a, b, c in tri:
            p, q = [v - w for v, w in zip(b, a)], [v - w for v, w in zip(c, a)]
            n = (p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0])
            face = sum(v * w for v, w in zip(n, look))
            depth = sum((a[j] + b[j] + c[j]) / 3 * look[j] for j in range(3))
            if face > 0:
                back.append((depth, (a, b, c), n[2]))
        for _, corners, up in sorted(back):
            f.poly([put(p) for p in corners], "active", "solid-active" if up > 0 else "active", 1.5, closed=True)
        _loop(f, [put(at(m, k)) for k in range(6)], "ink", "solid-muted", 2)
        f.text(cx, 256, f"{m} rings", "ink", 14.5, "middle", bold=True)
    return f


@figure("bk-shell")
def _():
    f = Fig(400, 316, "A ring, the hollow ball in section. A point lies inside, near the upper left. Two lines cross in this point and form a narrow double cone. They cut a short piece out of the near part of the ring and a longer one out of the far part.")
    cx, cy, r = 200, 150, 132
    f.circle(cx, cy, r, "muted", None, 9)
    px, py = 146, 96
    dirs = [math.radians(-24 - 9), math.radians(-24 + 9)]
    ends = []
    for a in dirs:
        c, s = math.cos(a), -math.sin(a)
        b = (px - cx) * c + (py - cy) * s
        q = math.sqrt(b * b - ((px - cx) ** 2 + (py - cy) ** 2 - r * r))
        ends.append(((px + (-b + q) * c, py + (-b + q) * s), (px + (-b - q) * c, py + (-b - q) * s)))
        f.line(*ends[-1][0], *ends[-1][1], "active", 2)
    for i, colour in ((0, "done"), (1, "compare")):
        a, b = (math.atan2(-(ends[j][i][1] - cy), ends[j][i][0] - cx) for j in (0, 1))
        if a - b > math.pi:
            a -= 2 * math.pi
        if b - a > math.pi:
            b -= 2 * math.pi
        f.poly([(cx + r * math.cos(a + (b - a) * k / 10), cy - r * math.sin(a + (b - a) * k / 10)) for k in range(11)], colour, None, 12, closed=False)
    f.dot(px, py, "ink", 7)
    f.text(px - 4, py - 22, "you", "ink", 14.5, "middle", bold=True)
    f.text(240, 108, "r₂", "ink", 16, "middle", bold=True)
    f.text(106, 96, "r₁", "ink", 16, "middle", bold=True)
    f.dot(cx, cy, "muted", 4)
    f.text(cx - 8, cy + 18, "middle", "muted", 13, "middle")
    f.text(cx, 304, "both pieces fill the same angle", "ink", 13.5, "middle")
    return f


@figure("bk-room")
def _():
    f = Fig(560, 280, "Left: a lamp panel at the top, two metres above a floor. A line goes straight down to one place, and another at a slant to a place one and a half metres to the side. Right: a room with a lamp on the ceiling. One path goes from the lamp to a point on the floor, a second by way of a wall, a third by way of two walls.")
    x, top, low = 74, 36, 228
    f.line(16, low, 262, low, "ink", 3)
    f.line(x - 20, top, x + 20, top, "new", 9)
    f.line(x, top + 6, x, low - 6, "path", 2.6)
    f.dot(x, low, "active", 6)
    f.line(x, top + 6, x + 144, low - 4, "path", 2.6)
    f.dot(x + 144, low, "active", 6)
    f.arc(x, top, 46, -90, -53, "done", 2.4)
    f.text(x + 23, top + 60, "θ′", "done", 15, "middle", bold=True)
    f.line(x + 144, low, x + 144, low - 74, "muted", 1.5, dash=True)
    f.arc(x + 144, low, 46, 90, 127, "done", 2.4)
    f.text(x + 144 - 21, low - 60, "θ", "done", 15, "middle", bold=True)
    f.text(x - 12, 136, "2 m", "ink", 14, "end")
    f.text(x + 72, low + 20, "1.5 m", "ink", 14, "middle")
    x0, y0, w, h = 312, 26, 232, 202
    f.rect(x0, y0, w, h, "ink", None, 3)
    f.line(x0 + 92, y0 + 3, x0 + 132, y0 + 3, "new", 9)
    lamp, goal = (x0 + 112, y0 + 8), (x0 + 146, y0 + h)
    f.poly([lamp, goal], "path", None, 2.8, closed=False)
    f.poly([lamp, (x0 + w, y0 + 92), goal], "compare", None, 2.6, closed=False)
    f.poly([lamp, (x0, y0 + 74), (x0 + w, y0 + 148), goal], "done", None, 2.4, closed=False)
    f.dot(*goal, "active", 7)
    for p in ((x0 + w, y0 + 92), (x0, y0 + 74), (x0 + w, y0 + 148)):
        f.dot(*p, "ink", 4)
    f.text(x0 + w / 2, y0 + h + 22, "straight, once, twice", "ink", 13.5, "middle")
    return f


# -- 16.5 the integral theorems ------------------------------------------------


_SHORE = [(0, 0), (4, -1), (7, 1), (8, 5), (5, 7), (3, 5), (1, 6), (-1, 3)]


def _plane(ox, oy, s):
    """A flat map: x to the right, y up. Gives a function place to pixel."""
    return lambda x, y: (ox + s * x, oy - s * y)


def _between(a, b, p, q):
    """The piece of the line from a to b between the shares p and q."""
    return a[0] + p * (b[0] - a[0]), a[1] + p * (b[1] - a[1]), a[0] + q * (b[0] - a[0]), a[1] + q * (b[1] - a[1])


@figure("fw-lake")
def _():
    f = Fig(500, 400, "A lake with eight marked places on its shore, on a grid of squares. The jetty is at the lower left. A footbridge crosses the lake from north to south, near the middle. An arrow shows a walk against the clock.")
    s = _plane(98, 334, 38)
    for k in range(-2, 11):
        f.line(*s(k, -1.5), *s(k, 7.8), "muted", 0.7)
    for k in range(-1, 8):
        f.line(*s(-2, k), *s(10, k), "muted", 0.7)
    _loop(f, [s(*p) for p in _SHORE], "path", "path", 3)
    f.line(*s(3, 5), *s(4, -1), "ink", 5)
    for p in _SHORE:
        f.dot(*s(*p), "ink", 5)
    f.text(s(0, 0)[0] - 14, s(0, 0)[1] + 12, "J", "ink", 16, "middle", bold=True)
    f.text(s(1.3, 2.9)[0], s(1.3, 2.9)[1], "west", "ink", 14, "middle")
    f.text(s(5.8, 3.2)[0], s(5.8, 3.2)[1], "east", "ink", 14, "middle")
    f.text(s(3.35, 1.4)[0], s(3.35, 1.4)[1], "bridge", "ink", 13, "end")
    for a, b in (((7.5, 0.6), (8.6, 4.8)), ((4.4, -1.35), (6.9, 0.35))):
        _tip(f, *s(*a), *s(*b), "active", 3, 10)
    f.text(s(8.35, 2.2)[0] + 6, s(8.35, 2.2)[1] + 4, "Noor", "active", 14.5, "start", bold=True)
    return f


@figure("fw-cells")
def _():
    f = Fig(560, 280, "Left: a sheet of four by three patches, each with a small round arrow. Two neighbours are marked, with an arrow up and an arrow down on their common side. Right: the same sheet, and only the arrows along the rim are left.")
    w = 58
    for ox in (18, 310):
        f.rect(ox, 30, 4 * w, 3 * w, "ink" if ox < 100 else "active", "path", 2 if ox < 100 else 3.4)
        for k in range(1, 4):
            f.line(ox + k * w, 30, ox + k * w, 30 + 3 * w, "muted", 1.2, dash=ox > 100)
        for k in range(1, 3):
            f.line(ox, 30 + k * w, ox + 4 * w, 30 + k * w, "muted", 1.2, dash=ox > 100)
    for i in range(4):
        for j in range(3):
            x, y = 18 + (i + 0.5) * w, 30 + (j + 0.5) * w
            mark = j == 1 and i in (1, 2)
            colour = ("active" if i == 1 else "compare") if mark else "muted"
            q = 19
            f.line(x - q, y + q, x + q, y + q, colour, 2.6 if mark else 1.6)
            f.line(x + q, y + q, x + q, y - q, colour, 2.6 if mark else 1.6)
            f.line(x + q, y - q, x - q, y - q, colour, 2.6 if mark else 1.6)
            _tip(f, x - q, y - q, x - q, y + q - 1, colour, 2.6 if mark else 1.6, 8)
            if mark and i == 1:
                _tip(f, x + q, y + q, x + q, y - q + 1, colour, 2.6, 8)
    x = 310
    for k in range(4):
        _tip(f, x + k * w + 14, 30 + 3 * w, x + k * w + 48, 30 + 3 * w, "active", 3.4, 11)
        _tip(f, x + 4 * w - k * w - 14, 30, x + 4 * w - k * w - 48, 30, "active", 3.4, 11)
    for k in range(3):
        _tip(f, x + 4 * w, 30 + 3 * w - k * w - 14, x + 4 * w, 30 + 3 * w - k * w - 48, "active", 3.4, 11)
        _tip(f, x, 30 + k * w + 14, x, 30 + k * w + 48, "active", 3.4, 11)
    f.text(18 + 2 * w, 230, "twelve small walks", "ink", 14, "middle")
    f.text(310 + 2 * w, 230, "their sum", "ink", 14, "middle", bold=True)
    f.text(276, 116, "=", "ink", 22, "middle", bold=True)
    f.text(18 + 2 * w, 254, "common side: once up, once down", "muted", 13, "middle")
    return f


@figure("fw-fan")
def _():
    f = Fig(500, 390, "The lake with lines from the jetty to every marked place of the shore. They cut the lake into six triangles with the numbers eleven, twenty-seven, thirty-one, four, thirteen and nine.")
    s = _plane(74, 322, 42)
    n = [11, 27, 31, 4, 13, 9]
    where = [(3.9, 0.12), (5.3, 2.05), (4.55, 4.1), (3.28, 4.95), (1.35, 3.9), (-0.05, 3.15)]
    for k in range(6):
        a, b = _SHORE[k + 1], _SHORE[k + 2] if k < 6 else _SHORE[0]
        _loop(f, [s(0, 0), s(*a), s(*b)], "active" if k % 2 else "path", "active" if k % 2 else "path", 1.6)
    _loop(f, [s(*p) for p in _SHORE], "ink", None, 2.6)
    for k, p in enumerate(_SHORE):
        f.dot(*s(*p), "ink", 4.6)
    for v, p in zip(n, where):
        if v == 4:
            f.line(*s(3.7, 5.3), *s(3.05, 7.0), "muted", 1.4)
            f.text(*s(2.95, 7.25), "4", "ink", 16, "middle", bold=True)
        else:
            f.text(*s(*p), str(v), "ink", 16, "middle", bold=True)
    f.text(s(0, 0)[0] - 14, s(0, 0)[1] + 12, "J", "ink", 16, "middle", bold=True)
    f.text(s(7, 1)[0] + 10, s(7, 1)[1] + 6, "(7, 1)", "muted", 13, "start")
    f.text(s(8, 5)[0] + 10, s(8, 5)[1], "(8, 5)", "muted", 13, "start")
    f.text(s(5, 7)[0] + 10, s(5, 7)[1] - 6, "(5, 7)", "muted", 13, "start")
    f.text(s(4, -1)[0] + 4, s(4, -1)[1] + 16, "(4, −1)", "muted", 13, "middle")
    return f


@figure("fw-island")
def _():
    f = Fig(560, 270, "Left: a region with a hole. The arrows go against the clock on the outer rim and with the clock round the hole. Right: the same region with a narrow cut from the outer rim to the hole, and one arrow in each direction along the cut.")
    for ox in (20, 300):
        blob = [(ox + 120 + (108 + 10 * math.cos(3 * t)) * math.cos(t), 122 + (88 + 8 * math.sin(2 * t)) * math.sin(t)) for t in [2 * math.pi * k / 90 for k in range(90)]]
        hole = [(ox + 116 + (36 + 4 * math.cos(2 * t)) * math.cos(t), 126 + (30 + 3 * math.sin(3 * t)) * math.sin(t)) for t in [2 * math.pi * k / 60 for k in range(60)]]
        _loop(f, blob, "active", "path", 3)
        _loop(f, hole, "active", "solid-muted" if ox > 100 else "solid-muted", 3)
        for k in (8, 31, 52, 74):
            _tip(f, *blob[k], *blob[k - 3], "active", 3, 12)
        for k in (8, 28, 47):
            _tip(f, *hole[k], *hole[(k + 3) % 60], "active", 3, 11)
        if ox > 100:
            y = 126
            a, b = hole[0][0], blob[0][0]
            f.rect(a, y - 6, b - a, 12, None, "solid-muted", 0)
            f.line(a, y - 6, b, y - 6, "compare", 2.2)
            f.line(a, y + 6, b, y + 6, "compare", 2.2)
            _tip(f, b - 14, y - 15, a + 14, y - 15, "compare", 2.6, 9)
            _tip(f, a + 14, y + 15, b - 14, y + 15, "compare", 2.6, 9)
    f.text(136, 126, "hole", "ink", 14, "middle")
    f.text(66, 118, "region", "ink", 14, "middle")
    f.text(416, 126, "hole", "ink", 14, "middle")
    f.text(140, 246, "two rims, region on the left", "ink", 13.5, "middle")
    f.text(420, 246, "one walk, the cut twice", "ink", 13.5, "middle")
    return f


@figure("fw-boxes")
def _():
    f = Fig(520, 250, "Two boxes in space that stand side by side and share a wall. A thick arrow goes through the common wall from the left box into the right one. Arrows go out through the outer walls.")
    s = _see(92, 200, 112, a=0.42, b=0.42, lift=0.95)

    def box(x):
        c = [(x + i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]
        p = {(i, j, k): s(*c[4 * i + 2 * j + k]) for i in (0, 1) for j in (0, 1) for k in (0, 1)}
        _loop(f, [p[0, 0, 0], p[1, 0, 0], p[1, 0, 1], p[0, 0, 1]], "ink", None, 2.2)
        _loop(f, [p[0, 0, 1], p[1, 0, 1], p[1, 1, 1], p[0, 1, 1]], "ink", None, 2.2)
        for a, b in (((0, 1, 0), (1, 1, 0)), ((0, 1, 0), (0, 1, 1)), ((0, 0, 0), (0, 1, 0))):
            f.line(*p[a], *p[b], "muted", 1.4, dash=True)
    _loop(f, [s(1, 0, 0), s(1, 1, 0), s(1, 1, 1), s(1, 0, 1)], "active", "active", 2.2)
    box(0)
    box(1)
    _loop(f, [s(2, 0, 0), s(2, 1, 0), s(2, 1, 1), s(2, 0, 1)], "ink", None, 2.2)
    _tip(f, *s(0.66, 0.5, 0.5), *s(1.42, 0.5, 0.5), "active", 5, 14)
    for a, b in (((2.0, 0.5, 0.5), (2.62, 0.5, 0.5)), ((-0.05, 0.5, 0.5), (-0.62, 0.5, 0.5)), ((0.5, 0.5, 1.0), (0.5, 0.5, 1.44)), ((1.5, 0.5, 1.0), (1.5, 0.5, 1.44))):
        _tip(f, *s(*a), *s(*b), "path", 3.2, 11)
    f.text(*s(0.42, 0.0, 0.2), "box 1", "ink", 14, "middle", bold=True)
    f.text(*s(1.5, 0.0, 0.2), "box 2", "ink", 14, "middle", bold=True)
    f.text(260, 232, "out of box 1 = into box 2", "active", 14, "middle", bold=True)
    return f


@figure("fw-bag")
def _():
    f = Fig(520, 320, "A dome over a round rim, with a net of lines that cuts it into patches. Small round arrows sit on some patches. A larger arrow runs along the rim, and an arrow points up out of the top. Below, dashed, is the flat disc.")
    s = _see(236, 250, 150, a=0.36, b=0.0, lift=1.05)
    at = lambda u, v: s(math.sin(u) * math.cos(v), math.sin(u) * math.sin(v), 1.05 * math.cos(u))  # noqa: E731
    ring = [at(math.pi / 2, 2 * math.pi * k / 72) for k in range(72)]
    _loop(f, ring, "active", "path", 3.4)
    for j in range(1, 5):
        u = math.pi / 2 * j / 5
        f.poly([at(u, math.pi + math.pi * k / 40) for k in range(41)], "muted", None, 1.4)
    for k in range(13):
        v = math.pi + math.pi * k / 12
        f.poly([at(math.pi / 2 * i / 24, v) for i in range(25)], "ink" if k in (0, 12) else "muted", None, 2.4 if k in (0, 12) else 1.4)
    for j in (2, 3, 4):
        for k in (3, 5, 6, 8):
            u, v = math.pi / 2 * (j + 0.5) / 5, math.pi + math.pi * (k + 0.5) / 12
            pts = [at(u + 0.1 * math.cos(-t), v + 0.082 * math.sin(-t) / math.sin(u)) for t in [math.radians(20 + 14 * i) for i in range(22)]]
            pts.reverse()
            f.poly(pts[:-1], "compare", None, 2)
            _tip(f, *pts[-3], *pts[-1], "compare", 2, 7)
    for k in (45, 54, 63):
        _tip(f, *ring[k - 1], *ring[k + 2], "active", 3.4, 13)
    _tip(f, *s(0, 0, 1.1), *s(0, 0, 1.42), "done", 3.4, 12)
    f.text(s(0, 0, 1.4)[0] + 14, s(0, 0, 1.4)[1] + 8, "area arrows point up", "done", 13.5, "start")
    f.text(420, 212, "one walk", "active", 14, "start", bold=True)
    f.text(420, 230, "along the rim", "active", 14, "start", bold=True)
    f.text(388, 104, "many small walks", "compare", 14, "start", bold=True)
    return f


@figure("fw-ladder")
def _():
    f = Fig(560, 230, "Three pictures. First a line that is cut into five pieces, with its two ends marked. Then a square sheet cut into nine patches, with its edge marked. Then a cube cut into twenty-seven small cubes, with its skin marked.")
    y = 104
    f.line(18, y, 148, y, "path", 4)
    for k in range(1, 5):
        f.line(18 + 26 * k, y - 8, 18 + 26 * k, y + 8, "muted", 1.8)
    for x in (18, 148):
        f.dot(x, y, "active", 8)
    f.text(18, y + 26, "−", "active", 18, "middle", bold=True)
    f.text(148, y + 26, "+", "active", 18, "middle", bold=True)
    x0, w = 212, 114
    f.rect(x0, y - w / 2, w, w, "active", "path", 4)
    for k in (1, 2):
        f.line(x0 + k * w / 3, y - w / 2, x0 + k * w / 3, y + w / 2, "muted", 1.4)
        f.line(x0, y - w / 2 + k * w / 3, x0 + w, y - w / 2 + k * w / 3, "muted", 1.4)
    _tip(f, x0 + 34, y + w / 2, x0 + 84, y + w / 2, "active", 4, 13)
    _tip(f, x0 + 84, y - w / 2, x0 + 34, y - w / 2, "active", 4, 13)
    _tip(f, x0 + w, y + 24, x0 + w, y - 26, "active", 4, 13)
    _tip(f, x0, y - 26, x0, y + 24, "active", 4, 13)
    s = _see(396, 158, 96, a=0.38, b=0.42, lift=1.0)
    for face in ((lambda p, q: (p, 0, q)), (lambda p, q: (p, q, 1)), (lambda p, q: (1, p, q))):
        _loop(f, [s(*face(0, 0)), s(*face(1, 0)), s(*face(1, 1)), s(*face(0, 1))], "active", "active", 3)
        for k in (1, 2):
            f.line(*s(*face(k / 3, 0)), *s(*face(k / 3, 1)), "muted", 1.2)
            f.line(*s(*face(0, k / 3)), *s(*face(1, k / 3)), "muted", 1.2)
    f.text(83, 196, "two ends", "ink", 14, "middle", bold=True)
    f.text(x0 + w / 2, 196, "a closed walk", "ink", 14, "middle", bold=True)
    f.text(464, 196, "a closed skin", "ink", 14, "middle", bold=True)
    f.text(83, 216, "of a line", "muted", 13, "middle")
    f.text(x0 + w / 2, 216, "round a sheet", "muted", 13, "middle")
    f.text(464, 216, "round a body", "muted", 13, "middle")
    return f


@figure("fw-mean")
def _():
    f = Fig(460, 290, "Lines of equal height that bend like those of a saddle. In the middle a dot and two circles round it, one inside the other. Arrows cross the larger circle, some outwards and some inwards.")
    cx, cy, u = 230, 138, 46
    high = lambda x, y: x * x - y * y + 0.55 * x  # noqa: E731
    f.rect(20, 10, 420, 256, "muted", None, 1.2)
    for c in (-6, -4, -2.4, -1.2, -0.4, 0.4, 1.2, 2.4, 4, 6, 9):
        # (x + 0.275)² − y² = c + 0.0756: walk along y where the left side is large, along x where it is not
        d = c + 0.275 ** 2
        for sign in (1, -1):
            if d > 0:
                run = [(sign * math.sqrt(d + y * y) - 0.275, y) for y in [2.7 * k / 60 for k in range(-60, 61)]]
            else:
                run = [(x, sign * math.sqrt((x + 0.275) ** 2 - d)) for x in [4.5 * k / 90 for k in range(-90, 91)]]
            run = [(cx + u * x, cy - u * y) for x, y in run if abs(x) < 4.5 and abs(y) < 2.7]
            if len(run) > 1:
                f.poly(run, "path", None, 1.5)
    f.circle(cx, cy, 0.8 * u, "muted", None, 2, dash=True)
    f.circle(cx, cy, 2 * u, "active", None, 3)
    for k in range(16):
        t = 2 * math.pi * (k + 0.5) / 16
        x, y = 2 * math.cos(t), 2 * math.sin(t)
        g = ((2 * x + 0.55) * math.cos(t) - 2 * y * math.sin(t)) * 9
        a, b = (cx + u * x, cy - u * y), (cx + u * x + g * math.cos(t), cy - u * y - g * math.sin(t))
        if abs(g) > 7:
            _tip(f, *a, *b, "done" if g > 0 else "warn", 2.8, 8)
    f.dot(cx, cy, "ink", 6)
    f.text(cx + 12, cy + 14, "middle", "ink", 13, "start")
    f.text(230, 280, "slope outwards: as much plus as minus", "ink", 13.5, "middle")
    assert abs(sum(high(2 * math.cos(2 * math.pi * k / 90), 2 * math.sin(2 * math.pi * k / 90)) for k in range(90))) < 1e-9
    return f


@figure("fw-stair")
def _():
    f = Fig(560, 270, "Two copies of the same round region. On the left it is filled with a few large squares, and the outline of the squares is a coarse staircase. On the right with many small ones, and the staircase follows the rim closely.")
    shape = lambda t: (1 + 0.12 * math.cos(2 * t + 0.6) + 0.05 * math.sin(3 * t))  # noqa: E731
    for cx, n in ((142, 7), (420, 20)):
        cy, r = 118, 98
        blob = [(cx + r * shape(t) * math.cos(t), cy - r * shape(t) * math.sin(t)) for t in [2 * math.pi * k / 120 for k in range(120)]]
        _loop(f, blob, "path", "path", 2.6)
        h = 2.4 / n
        full = set()
        for i in range(n):
            for j in range(n):
                x, y = -1.2 + i * h, -1.2 + j * h
                if all(math.hypot(a, b) <= shape(math.atan2(b, a)) for a in (x, x + h) for b in (y, y + h)):
                    full.add((i, j))
        at = lambda i, j: (cx + r * (-1.2 + i * h), cy - r * (-1.2 + j * h))  # noqa: E731, B023
        for i, j in full:
            _loop(f, [at(i, j), at(i + 1, j), at(i + 1, j + 1), at(i, j + 1)], "muted", None, 0.9)
        for i, j in full:
            for di, dj, a, b in ((1, 0, (1, 0), (1, 1)), (-1, 0, (0, 0), (0, 1)), (0, 1, (0, 1), (1, 1)), (0, -1, (0, 0), (1, 0))):
                if (i + di, j + dj) not in full:
                    f.line(*at(i + a[0], j + a[1]), *at(i + b[0], j + b[1]), "active", 3)
    f.text(142, 246, "large squares", "ink", 14, "middle")
    f.text(420, 246, "small squares", "ink", 14, "middle")
    return f


@figure("fw-statue")
def _():
    f = Fig(400, 344, "A figure of a standing person in water, hanging on a rope. Arrows press on it from all sides, at a right angle to its outline. They are short at the top and long at the bottom.")
    half = [(0, 0), (13, 2), (19, 14), (17, 27), (9, 37), (11, 44), (32, 50), (43, 68), (46, 100), (41, 128), (36, 150), (41, 184), (46, 214), (0, 214)]
    fine = []
    for k in range(len(half) - 1):
        for q in range(6):
            fine.append((half[k][0] + q / 6 * (half[k + 1][0] - half[k][0]), half[k][1] + q / 6 * (half[k + 1][1] - half[k][1])))
    fine.append(half[-1])
    cx, top = 200, 56
    body = [(cx + x, top + y) for x, y in half] + [(cx - x, top + y) for x, y in reversed(half[1:-1])]
    f.rect(8, 14, 384, 322, None, "path", 0)
    f.line(8, 14, 392, 14, "path", 3)
    f.line(cx, 0, cx, top, "ink", 3)
    _loop(f, body, "ink", "solid-muted", 2.4)
    for side in (1, -1):
        for k in (3, 9, 33, 39, 45, 51, 57, 63, 69):
            a, b = fine[k - 1], fine[k + 1]
            d = math.hypot(b[0] - a[0], b[1] - a[1])
            nx, ny = (b[1] - a[1]) / d, -(b[0] - a[0]) / d
            x, y = fine[k]
            long = 13 + 0.17 * (y + 20)
            px, py = cx + side * x, top + y
            _tip(f, px + side * nx * (long + 3), py + ny * (long + 3), px + side * nx * 3, py + ny * 3, "active", 2.8, 8)
    for x in (-30, -10, 10, 30):
        _tip(f, cx + x, top + 214 + 3 + 40 + 12, cx + x, top + 214 + 3, "active", 2.8, 8)
    f.text(318, 60, "short pushes", "ink", 13.5, "middle")
    f.text(318, 76, "near the top", "ink", 13.5, "middle")
    f.text(318, 288, "long ones below", "ink", 13.5, "middle")
    return f


@figure("fw-panel")
def _():
    f = Fig(470, 360, "The outline of a house wall with five corners, the highest one left of the middle, and a square window on the right side. A dot marks the centre of mass, and a dashed line goes from it straight up to the slanted upper edge.")
    s = _plane(76, 314, 52)
    P = [(0, 0), (6, 0), (6, 3), (2, 5), (0, 3)]
    W = [(3.5, 1), (5, 1), (5, 2.5), (3.5, 2.5)]
    _loop(f, [s(*p) for p in P], "ink", "path", 3)
    _loop(f, [s(*p) for p in W], "ink", "solid-muted", 2.6)
    for p in P:
        f.dot(*s(*p), "ink", 5)
    g, h = (2.779, 2.072), (2.779, 4.61)
    f.line(*s(*g), *s(*h), "active", 2.2, dash=True)
    f.dot(*s(*g), "active", 8)
    f.dot(*s(*h), "done", 7)
    _tip(f, s(*h)[0], s(*h)[1] - 6, s(*h)[0], s(*h)[1] - 46, "done", 3.2, 11)
    f.text(s(*h)[0] + 14, s(*h)[1] - 30, "hook", "done", 14.5, "start", bold=True)
    f.text(s(*g)[0] - 12, s(*g)[1] + 4, "centre", "active", 14.5, "end", bold=True)
    for p, dx, dy, how in ((P[0], 0, 20, "middle"), (P[1], 0, 20, "middle"), (P[2], 12, 0, "start"), (P[3], -10, -12, "end"), (P[4], -12, 0, "end")):
        f.text(s(*p)[0] + dx, s(*p)[1] + dy, "({}, {})".format(*p), "ink", 13.5, how)
    f.text(*s(4.25, 1.75), "window", "ink", 13.5, "middle")
    return f


@figure("fw-valve")
def _():
    f = Fig(540, 290, "Two water tanks. In the left one a flat cap covers the outlet in the floor, and arrows press on it from above and from the sides, but not from below. In the right one the cap has risen a little, and longer arrows press on it from below.")
    for ox, up in ((16, 0), (290, 52)):
        f.rect(ox, 44, 234, 166, None, "path", 0)
        f.line(ox, 44, ox + 234, 44, "path", 3)
        f.line(ox, 26, ox, 212, "ink", 3)
        f.line(ox + 234, 26, ox + 234, 212, "ink", 3)
        m = ox + 117
        f.line(ox, 212, m - 40, 212, "ink", 5)
        f.line(m + 40, 212, ox + 234, 212, "ink", 5)
        for x in (m - 40, m + 40):
            f.line(x, 212, x, 252, "ink", 3)
        if up:
            f.rect(m - 38, 210, 76, 42, None, "path", 0)
            for x in (m - 24, m, m + 24):
                _tip(f, x, 216, x, 248, "path", 2.4, 8)
        y = 210 - 36 - up
        f.rect(m - 46, y, 92, 36, "ink", "solid-compare", 2.4)
        for x in (m - 30, m - 10, m + 10, m + 30):
            _tip(f, x, y - 32, x, y - 3, "active", 2.8, 8)
            if up:
                _tip(f, x, y + 36 + 42, x, y + 39, "active", 2.8, 8)
        for q in (1, -1):
            _tip(f, m + q * 86, y + 18, m + q * 49, y + 18, "active", 2.8, 8)
        f.line(m, y, m, 20, "muted", 2, dash=True)
    f.text(133, 234, "air", "ink", 14, "middle")
    f.text(133, 274, "closed: held down", "ink", 14.5, "middle", bold=True)
    f.text(407, 274, "open: it floats", "ink", 14.5, "middle", bold=True)
    return f


@figure("fw-zones")
def _():
    f = Fig(520, 330, "Four square zones, A and B above, C and D below. A pipe brings five hundred into A from the left, and another one two hundred into D from the right. A sends one hundred and eighty to B and one hundred and forty to C. B sends sixty to D, and C sends twenty to D. The houses use one hundred and seventy-seven in A, one hundred and eighteen in B, ninety-five in C and two hundred and seventy-eight in D.")
    spots = {"A": (110, 26, 177), "B": (290, 26, 118), "C": (110, 182, 95), "D": (290, 182, 278)}
    for name, (x, y, used) in spots.items():
        f.rect(x, y, 120, 96, "ink", "path", 2.4)
        f.text(x + 60, y + 32, name, "ink", 20, "middle", bold=True)
        f.text(x + 60, y + 60, "houses", "ink", 13, "middle")
        f.text(x + 60, y + 78, str(used), "ink", 15, "middle", bold=True)
    for (a, b, c, d), n, (tx, ty), tone in (
            ((22, 74, 106, 74), 500, (62, 58), "active"), ((498, 230, 414, 230), 200, (458, 214), "active"),
            ((234, 74, 286, 74), 180, (260, 58), "compare"), ((170, 126, 170, 178), 140, (192, 153), "compare"),
            ((350, 126, 350, 178), 60, (370, 153), "compare"), ((234, 230, 286, 230), 20, (260, 214), "compare")):
        _tip(f, a, b, c, d, tone, 4, 13)
        f.text(tx, ty, str(n), tone, 15, "middle", bold=True)
    f.text(260, 312, "cubic metres per hour", "muted", 13, "middle")
    return f


@figure("fw-wake")
def _():
    f = Fig(540, 330, "A plane from behind and above, flying away from the viewer. From each wing tip a spiral line trails towards the viewer. The left one turns with the clock and the right one against it. Two loops are drawn: one round the right wing and one round the right thread.")
    cx, cy = 270, 78
    f.poly([(cx - 118, cy + 16), (cx - 8, cy - 12), (cx + 8, cy - 12), (cx + 118, cy + 16), (cx + 112, cy + 24), (cx + 8, cy + 14), (cx - 8, cy + 14), (cx - 112, cy + 24)], "ink", "solid-muted", 2.2, closed=True)
    f.poly([(cx - 8, cy - 44), (cx, cy - 56), (cx + 8, cy - 44), (cx + 9, cy + 44), (cx, cy + 56), (cx - 9, cy + 44)], "ink", "solid-muted", 2.2, closed=True)
    f.poly([(cx - 30, cy + 46), (cx, cy + 36), (cx + 30, cy + 46), (cx, cy + 50)], "ink", "solid-muted", 2, closed=True)
    for q in (1, -1):
        way = lambda t: (cx + q * (114 + 26 * t), cy + 22 + 196 * t)  # noqa: E731, B023
        f.line(*way(0), *way(1), "path", 5)
        spiral = []
        for k in range(261):
            t = k / 260
            r = 6 + 20 * t
            a = 2 * math.pi * 5.5 * t
            x, y = way(t)
            spiral.append((x + q * r * math.cos(a), y - 0.55 * r * math.sin(a)))
        f.poly(spiral, "compare", None, 2)
        _tip(f, *spiral[-6], *spiral[-1], "compare", 2.4, 11)
    ring = [(cx + 74 + 15 * math.cos(t), cy + 11 - 25 * math.sin(t)) for t in [2 * math.pi * k / 40 for k in range(40)]]
    _loop(f, ring, "active", None, 3)
    f.text(cx + 74, cy - 28, "L", "active", 16, "middle", bold=True)
    x, y = cx + 114 + 26 * 0.62, cy + 22 + 196 * 0.62
    loop = [(x + 40 * math.cos(t), y - 24 * math.sin(t)) for t in [2 * math.pi * k / 48 for k in range(48)]]
    _loop(f, loop, "active", None, 3)
    f.text(x + 50, y, "same total", "active", 14, "start", bold=True)
    _tip(f, cx, cy + 118, cx, cy + 190, "done", 4, 13)
    f.text(cx, cy + 210, "air goes down", "done", 14, "middle", bold=True)
    f.text(cx, 322, "two threads, 50 metres apart", "ink", 13.5, "middle")
    return f


@figure("fw-wheel")
def _():
    f = Fig(520, 320, "A straight groove along the bottom. An arm goes from a point E in the groove up to a pen S on the edge of a round figure. A small wheel sits on the arm. A short arrow at the pen stands at a right angle to the arm.")
    s = _plane(40, 270, 22)
    f.line(*s(-1, 0), *s(21, 0), "muted", 5)
    f.text(*s(19.5, -1.1), "x axis, the groove", "muted", 13, "end")
    blob = [(14.6 + 4.6 * (1 + 0.1 * math.cos(3 * t)) * math.cos(t), 6.4 + 4.2 * (1 + 0.08 * math.sin(2 * t)) * math.sin(t)) for t in [2 * math.pi * k / 100 for k in range(100)]]
    _loop(f, [s(*p) for p in blob], "path", "path", 3)
    S = blob[36]
    E = (S[0] - math.sqrt(12 ** 2 - S[1] ** 2), 0)
    f.line(*s(*E), *s(*S), "ink", 5)
    f.dot(*s(*E), "ink", 8)
    f.dot(*s(*S), "active", 8)
    f.text(s(*E)[0], s(*E)[1] + 22, "E", "ink", 16, "middle", bold=True)
    f.text(s(*S)[0] + 8, s(*S)[1] + 20, "S", "active", 16, "start", bold=True)
    d = ((S[0] - E[0]) / 12, S[1] / 12)
    m = (E[0] + 5 * d[0], E[1] + 5 * d[1])
    a, b = (m[0] - 0.85 * d[1], m[1] + 0.85 * d[0]), (m[0] + 0.85 * d[1], m[1] - 0.85 * d[0])
    f.line(*s(*a), *s(*b), "compare", 9)
    f.text(s(*b)[0] + 10, s(*b)[1] + 10, "wheel", "compare", 14, "start", bold=True)
    _tip(f, *s(*S), *s(S[0] - 2.7 * d[1], S[1] + 2.7 * d[0]), "active", 3.4, 11)
    f.text(s(S[0] - 2.9 * d[1], 0)[0] - 8, s(0, S[1] + 2.9 * d[0])[1] - 2, "counts", "active", 13.5, "end")
    q = (E[0] + 8.2 * d[0], E[1] + 8.2 * d[1])
    f.text(s(*q)[0] - 12, s(*q)[1] - 10, "20 cm", "ink", 14, "end")
    k = 20
    _tip(f, *s(*blob[k]), *s(*blob[k + 4]), "path", 3, 12)
    f.text(*s(14.6, 6.4), "area?", "ink", 15, "middle")
    return f


@figure("fw-star")
def _():
    f = Fig(320, 300, "A star with five points, drawn with one line. The five points carry the number one, and the five-cornered piece in the middle carries the number two.")
    cx, cy, r = 160, 156, 130
    P = [(cx + r * math.cos(math.radians(90 + 144 * k)), cy - r * math.sin(math.radians(90 + 144 * k))) for k in range(5)]
    q = 0.382 * r
    inner = [(cx + q * math.cos(math.radians(54 + 72 * k)), cy - q * math.sin(math.radians(54 + 72 * k))) for k in range(5)]
    tips = [(cx + r * math.cos(math.radians(90 + 72 * k)), cy - r * math.sin(math.radians(90 + 72 * k))) for k in range(5)]
    for k in range(5):
        _loop(f, [tips[k], inner[k], inner[(k + 1) % 5]], "path", "path", 0.8)
    _loop(f, inner, "compare", "compare", 0.8)
    _loop(f, P, "ink", None, 3)
    for k in range(5):
        a, b = P[k], P[(k + 1) % 5]
        _tip(f, *_between(a, b, 0.42, 0.56), "ink", 3, 11)
        t = math.radians(90 + 72 * k)
        f.text(cx + 0.62 * r * math.cos(t), cy - 0.62 * r * math.sin(t), "1", "ink", 16, "middle", bold=True)
    f.text(cx, cy, "2", "ink", 20, "middle", bold=True)
    return f


@figure("fw-best")
def _():
    f = Fig(440, 410, "Above a closed walk of irregular shape between two upright dashed lines. Below a circle between the same two lines. A point on the walk and a point on the circle lie exactly above each other, and an arrow of the radius goes from the middle of the circle to its point.")
    cx, r = 200, 112
    raw = [(math.cos(t) * (1 + 0.16 * math.cos(2 * t + 0.4)), 0.62 * math.sin(t) * (1 + 0.22 * math.cos(3 * t))) for t in [2 * math.pi * k / 200 for k in range(200)]]
    lo, hi = min(p[0] for p in raw), max(p[0] for p in raw)
    walk = [(-1 + 2 * (x - lo) / (hi - lo), y) for x, y in raw]
    top, low = 92, 288
    for q in (-1, 1):
        f.line(cx + q * r, 10, cx + q * r, 402, "muted", 1.4, dash=True)
    _loop(f, [(cx + r * x, top - r * y) for x, y in walk], "active", "active", 3)
    f.circle(cx, low, r, "path", "path", 3)
    k = 166
    x, y = walk[k]
    big = -math.sqrt(1 - x * x)
    f.line(cx + r * x, top - r * y, cx + r * x, low - r * big, "compare", 2, dash=True)
    f.dot(cx + r * x, top - r * y, "active", 8)
    f.dot(cx + r * x, low - r * big, "ink", 8)
    a, b = walk[k], walk[k + 9]
    _tip(f, cx + r * a[0], top - r * a[1], cx + r * b[0], top - r * b[1], "active", 3.2, 12)
    _tip(f, cx, low, cx + r * x - 5 * x, low - r * big + 7 * big, "ink", 2.6, 9)
    f.dot(cx, low, "ink", 4)
    f.text(cx + r * x + 14, top - r * y + 14, "(x, y)", "active", 14, "start", bold=True)
    f.text(cx + r * x + 14, low - r * big + 14, "(x, Y)", "ink", 14, "start", bold=True)
    f.text(cx - r - 10, 200, "x = −r", "muted", 13, "end")
    f.text(cx + r + 10, 200, "x = r", "muted", 13, "start")
    f.text(cx - 14, top + 2, "area A", "ink", 14, "middle")
    f.text(cx - 40, low - 30, "area πr²", "ink", 14, "middle")
    f.text(cx + r * x / 2 + 9, low - r * big / 2 - 10, "r", "ink", 15, "start", bold=True)
    return f


@figure("fw-reduce")
def _():
    f = Fig(560, 230, "Four pictures in a row, with arrows between them. A pyramid with three edges on the axes. Its slanted face alone. The shadow of this face, a flat triangle. The edges of the shadow alone, with arrows against the clock.")
    f3 = [(5, 0, 0), (0, 4, 0), (0, 0, 3)]
    for n in (0, 1):
        s = _see(18 + 144 * n, 146, 15.5, a=0.36, b=0.44, lift=1.55)
        o = s(0, 0, 0)
        if n == 0:
            _loop(f, [o, s(*f3[0]), s(*f3[2])], "ink", "path", 2.4)
            _loop(f, [s(*f3[0]), s(*f3[1]), s(*f3[2])], "ink", "path", 2.4)
            f.line(*o, *s(*f3[1]), "muted", 1.4, dash=True)
        else:
            _loop(f, [s(*p) for p in f3], "active", "active", 2.8)
            _loop(f, [o, s(5, 0, 0), s(0, 4, 0)], "muted", None, 1.4, dash=True)
    s = _plane(326, 146, 17)
    _loop(f, [s(0, 0), s(5, 0), s(0, 4)], "compare", "compare", 2.6)
    s = _plane(460, 146, 17)
    T = [s(0, 0), s(5, 0), s(0, 4)]
    _loop(f, T, "done", None, 3)
    for k in range(3):
        _tip(f, *_between(T[k], T[(k + 1) % 3], 0.35, 0.66), "done", 3, 11)
        f.dot(*T[k], "ink", 5)
    for x in (128, 284, 436):
        _tip(f, x - 13, 112, x + 13, 112, "ink", 2.8, 10)
    for x, a, b in ((58, "body", "∇ · F"), (204, "face", "F · n"), (368, "shadow", "∇ · H"), (502, "edges", "H · m")):
        f.text(x, 184, a, "ink", 14.5, "middle", bold=True)
        f.text(x, 206, b, "muted", 13.5, "middle")
    return f


# -- 16.6 conservation laws ---------------------------------------------------


def _drive(x0, end):
    """The way of one car past the jam: (kilometre, minute), with 90 km/h outside of the jam."""
    if x0 >= 62:
        return [(x0, 0), (x0 + 1.5 * end, end)]
    if x0 > 59.9:
        t1, x1 = 0.0, x0
    else:
        t1 = (59.9 - x0) / 100.8 * 60
        x1 = x0 + 1.5 * t1
    t2 = (62 - x1) / 15 * 60
    if t2 <= t1:
        return [(x0, 0), (x0 + 1.5 * end, end)]
    return [(x0, 0), (x1, t1), (x1, t2), (x1 + 1.5 * (end - t2), end)]


def _inside(points, lo, hi, top):
    """Cut a way (x, t) that never goes back to lo <= x <= hi and t <= top."""
    out = []
    for (xa, ta), (xb, tb) in zip(points, points[1:]):
        if ta >= top:
            break
        if tb > top:
            xb, tb = xa + (xb - xa) * (top - ta) / (tb - ta), top
        if xb < lo or xa > hi:
            continue
        if xa < lo:
            ta, xa = ta + (tb - ta) * (lo - xa) / (xb - xa), lo
        if xb > hi:
            tb, xb = ta + (tb - ta) * (hi - xa) / (xb - xa), hi
        out += [(xa, ta), (xb, tb)]
    return out


@figure("bb-jam")
def _():
    f = Fig(560, 372, "Kilometres to the right, time upwards from 18:00 to 18:36. Many thin slanted lines, the cars. Each one becomes upright inside a shaded strip and goes on slanted afterwards. The strip begins between kilometre 59.9 and 62 and leans to the left, getting narrower, up to kilometre 54.5 at 18:30.")
    ax = _Open(f, (66, 16, 470, 306), (53, 65), (0, 36))
    f.poly([(ax.X(59.9), ax.Y(0)), (ax.X(62), ax.Y(0)), (ax.X(54.5), ax.Y(30))], "warn", "warn", 1, closed=True)
    starts = [59.9 - 2 * k for k in range(0, 32)] + [59.9 + 0.214 * k for k in range(1, 10)] + [62 + 1.5 * k for k in range(1, 3)]
    for x0 in starts:
        way = _inside(_drive(x0, 36), 53, 65, 36)
        if len(way) > 1:
            f.poly([(ax.X(x), ax.Y(t)) for x, t in way], "path", None, 1.1)
    f.line(ax.X(53), ax.Y(0), ax.X(65), ax.Y(0), "ink", 1.8)
    f.line(ax.X(53), ax.Y(0), ax.X(53), ax.Y(36), "ink", 1.8)
    for k in (54, 56, 58, 60, 62, 64):
        f.line(ax.X(k), ax.Y(0), ax.X(k), ax.Y(0) + 5, "ink", 1.5)
        f.text(ax.X(k), ax.Y(0) + 17, str(k), "ink", 13)
    f.text(ax.X(59), ax.Y(0) + 38, "kilometre", "ink", 14)
    for k in (0, 10, 20, 30):
        f.line(ax.X(53) - 5, ax.Y(k), ax.X(53), ax.Y(k), "ink", 1.5)
        f.text(ax.X(53) - 9, ax.Y(k) + 1, f"18:{k:02d}", "ink", 13, "end")
    return f


@figure("bb-border")
def _():
    f = Fig(560, 236, "Two rows, each a road that is crowded on the left and nearly empty on the right. In the lower row the border between the two has moved to the right by a strip of the width c. On the strip the few cars of before have been replaced by many.")
    for y, edge, name in ((40, 230, "now"), (150, 330, "an hour later")):
        f.line(20, y + 34, 540, y + 34, "ink", 1.8)
        for x in range(28, edge, 14):
            f.rect(x - 4.5, y + 18, 9, 9, "path", "path", 1.4, r=2)
        for x in range(edge + 26, 540, 56):
            f.rect(x - 4.5, y + 18, 9, 9, "path", "path", 1.4, r=2)
        f.line(edge, y - 6, edge, y + 40, "active", 2.8)
        f.text(24, y - 16, name, "ink", 13.5, "start", bold=True)
    f.line(330, 34, 330, 80, "muted", 1.4, dash=True)
    f.line(230, 144, 230, 190, "muted", 1.4, dash=True)
    _tip(f, 232, 108, 326, 108, "active", 3, 10)
    f.text(279, 96, "c", "active", 15, "middle", bold=True)
    f.text(120, 97, "stock u₁, flow q₁", "ink", 13.5)
    f.text(446, 97, "stock u₂, flow q₂", "ink", 13.5)
    f.text(280, 208, "gained here: c (u₁ − u₂)", "active", 13.5)
    return f


@figure("bb-cells")
def _():
    f = Fig(560, 196, "Five boxes in a row with 40, 30, 20, 35 and 25. Above the six borders arrows to the right with 12, 9, 14, 10, 8 and 5. Below the boxes the new contents 43, 25, 24, 37 and 28.")
    stock, flow = (40, 30, 20, 35, 25), (12, 9, 14, 10, 8, 5)
    for k, n in enumerate(stock):
        x = 55 + 90 * k
        f.rect(x, 72, 90, 50, "ink", "path", 1.8)
        f.text(x + 45, 98, str(n), "ink", 18, bold=True)
        f.text(x + 45, 150, str(n + flow[k] - flow[k + 1]), "done", 18, bold=True)
    for k, q in enumerate(flow):
        x = 55 + 90 * k
        _tip(f, x - 20, 52, x + 20, 52, "active", 3, 9)
        f.text(x, 32, str(q), "active", 15.5, bold=True)
    f.text(280, 180, "a minute later", "done", 13.5)
    return f


@figure("bb-hop")
def _():
    f = Fig(560, 262, "Two rows with a bridge in the middle. Above, a dashed heap on the left and a full heap on the right, and nothing under the bridge. Below, the same heap in four places one after the other, one of them under the bridge.")
    heap = lambda x0, h: [(x0 + 40 * math.sin(math.pi * k / 40 - math.pi / 2), 0.5 * h * (1 + math.cos(2 * math.pi * k / 40 - math.pi))) for k in range(41)]  # noqa: E731
    for base, places in ((108, (90, 470)), (232, (90, 216, 343, 470))):
        f.line(20, base, 540, base, "ink", 1.8)
        for k, x0 in enumerate(places):
            last = k == len(places) - 1
            f.poly([(x, base - y) for x, y in heap(x0, 52)], "path" if last else "muted", "path" if last else None, 2.4 if last else 1.8, closed=True, dash=not last)
        f.line(280, base - 76, 280, base + 4, "active", 2.6)
        f.line(258, base - 76, 302, base - 76, "active", 2.6)
    f.text(280, 18, "the bridge counts 0", "warn", 14, bold=True)
    f.text(280, 142, "the bridge counts all", "done", 14, bold=True)
    _tip(f, 134, 212, 170, 212, "ink", 2.2, 8)
    _tip(f, 388, 212, 424, 212, "ink", 2.2, 8)
    return f


@figure("bb-downhill")
def _():
    f = Fig(560, 344, "Above a round hill. On both sides, where it is steepest, arrows point outwards. Below the flow: negative on the left, zero in the middle, positive on the right. Between the two extremes it rises, and this part is marked.")
    hill = lambda x: math.exp(-x * x / 2)  # noqa: E731
    top = _Open(f, (40, 26, 480, 120), (-4, 4), (0, 1.05))
    low = _Open(f, (40, 196, 480, 110), (-4, 4), (-0.68, 0.68))
    f.rect(top.X(-1), 20, top.X(1) - top.X(-1), 290, "warn", "warn", 0.8)
    f.line(top.X(-4), top.Y(0), top.X(4), top.Y(0), "muted", 1.5)
    f.line(low.X(-4), low.Y(0), low.X(4), low.Y(0), "muted", 1.5)
    _curve(top, hill, -4, 4, "path", 3.2)
    _curve(low, lambda x: x * hill(x), -4, 4, "active", 3.2)
    for x in (-1.6, 1.6):
        s = 1 if x > 0 else -1
        _tip(f, top.X(x), top.Y(hill(x)) - 16, top.X(x) + 58 * s, top.Y(hill(x)) - 16, "active", 3, 9)
    f.text(top.X(-3.95), top.Y(0.86), "stock u", "path", 14.5, "start", bold=True)
    f.text(low.X(-3.95), low.Y(0.5), "flow q", "active", 14.5, "start", bold=True)
    f.text(low.X(3.0), low.Y(0.52), "to the right", "ink", 13)
    f.text(low.X(-3.0), low.Y(-0.52), "to the left", "ink", 13)
    f.text(280, 328, "here the flow grows: the hill sinks", "ink", 13.5)
    return f


@figure("bb-rule")
def _():
    f = Fig(560, 330, "Flow against stock. A line rises from the origin to a top at 20 cars per kilometre and 1,800 cars an hour, then falls in a straight line to 0 at 140. A point on the rising side at 15 and 1,350 is joined with the jam at 140 by a dashed line.")
    ax = _Open(f, (74, 20, 450, 250), (0, 146), (0, 2250))
    f.line(ax.X(0), ax.Y(0), ax.X(146), ax.Y(0), "ink", 1.8)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(2250), "ink", 1.8)
    f.poly([(ax.X(x), ax.Y(y)) for x, y in ((0, 0), (20, 1800), (140, 0))], "path", None, 3.4)
    f.line(ax.X(15), ax.Y(1350), ax.X(140), ax.Y(0), "warn", 2.6, dash=True)
    for x, y in ((15, 1350), (20, 1800), (140, 0)):
        f.dot(ax.X(x), ax.Y(y), "ink", 5.5)
    f.text(ax.X(23), ax.Y(1870), "ahead of the jam", "ink", 13.5, "start", bold=True)
    f.text(ax.X(22), ax.Y(1430), "behind it", "ink", 13.5, "start", bold=True)
    f.text(ax.X(140) + 4, ax.Y(0) - 18, "jam", "ink", 13.5, "start", bold=True)
    f.text(ax.X(84), ax.Y(1010), "head: −15 km/h", "path", 14, "start", bold=True)
    f.text(ax.X(30), ax.Y(520), "tail: −10.8 km/h", "warn", 14, "start", bold=True)
    for x in (20, 60, 100, 140):
        f.line(ax.X(x), ax.Y(0), ax.X(x), ax.Y(0) + 5, "ink", 1.5)
        f.text(ax.X(x), ax.Y(0) + 17, str(x), "ink", 13)
    f.text(ax.X(73), ax.Y(0) + 40, "stock, cars per kilometre", "ink", 13.5)
    for y in (600, 1200, 1800):
        f.line(ax.X(0) - 5, ax.Y(y), ax.X(0), ax.Y(y), "ink", 1.5)
        f.text(ax.X(0) - 9, ax.Y(y) + 1, f"{y:,}", "ink", 13, "end")
    f.text(ax.X(0) + 8, ax.Y(2190), "flow, cars per hour", "ink", 13.5, "start")
    return f


def _humps(times, n=520):
    """A soft hump of traffic with v = 1 - s, cell by cell; the shares at the given times."""
    s = [0.12 + 0.5 * math.exp(-(((k + 0.5) / n * 10 - 6.2) ** 2) / 0.9) for k in range(n)]
    dx, t, out = 10 / n, 0.0, []
    flow = lambda u: u * (1 - u)  # noqa: E731
    for stop in times:
        while t < stop - 1e-9:
            dt = min(0.45 * dx, stop - t)
            a, b = [s[0]] + s, s + [s[-1]]
            q = [min(flow(min(x, 0.5)), flow(max(y, 0.5))) for x, y in zip(a, b)]
            s = [u + dt / dx * (q[k] - q[k + 1]) for k, u in enumerate(s)]
            t += dt
        out.append(s)
    return out


@figure("bb-steep")
def _():
    f = Fig(560, 330, "Three panels, one below the other. First a soft hump. Then the hump leans to the left. Then its left side is an upright wall and its right side a long flat slope.")
    for row, s in enumerate(_humps((0.0, 1.2, 3.6))):
        ax = _Open(f, (24, 16 + 104 * row, 512, 84), (2.2, 10), (0, 0.66))
        f.line(ax.X(2.2), ax.Y(0), ax.X(10), ax.Y(0), "muted", 1.5)
        pts = [((k + 0.5) / len(s) * 10, u) for k, u in enumerate(s)]
        f.poly([(ax.X(x), ax.Y(u)) for x, u in pts if 2.2 <= x <= 10], "path", None, 3.2)
        f.text(ax.X(2.25), ax.Y(0.56), ("at first", "a little later", "later still")[row], "ink", 13.5, "start", bold=True)
    _tip(f, 400, 56, 456, 56, "active", 2.8, 9)
    f.text(400, 36, "the cars drive this way", "active", 13, "start")
    return f


@figure("bb-worm")
def _():
    f = Fig(560, 290, "On the left a flat body in a cut, full of cells. Arrows go in from above and from below. They are long at the skin and get shorter towards the middle. On the right a curve of the oxygen: 0.21 at both skins and 0 in the middle.")
    x0, x1, y0, y1 = 30, 322, 46, 244
    f.rect(x0, y0, x1 - x0, y1 - y0, "ink", "done", 2.2)
    mid = (y0 + y1) / 2
    f.line(x0, mid, x1, mid, "muted", 1.6, dash=True)
    for col in range(5):
        x = x0 + 34 + 56 * col
        for s in (-1, 1):
            for k in range(3):
                far = 88 - 32 * k
                size = 23 * far / 88
                _tip(f, x, mid + s * far, x, mid + s * (far - size), "active", 1.2 + 2.2 * far / 88, 3 + 5 * far / 88)
    f.text(x0, 28, "skin, x = 0", "ink", 13.5, "start", bold=True)
    f.text(x1, 28, "water", "ink", 13.5, "end")
    f.text(x1 + 8, mid + 1, "x = a", "ink", 13.5, "start", bold=True)
    ax = _Open(f, (390, y0, 140, y1 - y0), (0, 0.23), (-1, 1))
    f.line(ax.X(0), ax.Y(-1), ax.X(0), ax.Y(1), "ink", 1.8)
    f.line(ax.X(0), ax.Y(-1), ax.X(0.23), ax.Y(-1), "muted", 1.4)
    f.line(ax.X(0), ax.Y(1), ax.X(0.23), ax.Y(1), "muted", 1.4)
    f.poly([(ax.X(0.21 * (y / 40) ** 2), ax.Y(y / 40)) for y in range(-40, 41)], "path", None, 3.2)
    f.text(ax.X(0.21), 28, "0.21", "path", 14, bold=True)
    f.text(ax.X(0), 28, "0", "path", 14, bold=True)
    f.text(ax.X(0.115), 270, "oxygen p", "path", 14, bold=True)
    return f


@figure("bb-wall")
def _():
    f = Fig(288, 404, "Two walls from the side. Above: brick on the room side, insulation outside. The temperature falls slowly from 20 to 17.3 in the brick and then steeply to minus 10. Below: insulation on the room side. The temperature falls steeply from 20 to minus 7.3 and then slowly to minus 10 in the brick.")
    for top, layers, cut, name in ((30, (("brick", 24, "compare"), ("insulation", 12, "new")), 17.3, "insulation outside"), (228, (("insulation", 12, "new"), ("brick", 24, "compare")), -7.3, "insulation inside")):
        f.text(144, top - 14, name, "ink", 14, bold=True)
        ax = _Open(f, (60, top, 180, 132), (0, 36), (-13, 23))
        x = 0
        for part, d, colour in layers:
            f.rect(ax.X(x), top, ax.X(x + d) - ax.X(x), 132, "muted", colour, 1.2)
            f.text((ax.X(x) + ax.X(x + d)) / 2, top + 148, part, "ink", 13)
            x += d
        f.line(ax.X(0) - 12, ax.Y(9.3), ax.X(36) + 12, ax.Y(9.3), "ink", 1.6, dash=True)
        border = layers[0][1]
        f.poly([(ax.X(0), ax.Y(20)), (ax.X(border), ax.Y(cut)), (ax.X(36), ax.Y(-10))], "warn", None, 3.4)
        f.dot(ax.X(border), ax.Y(cut), "ink", 5)
        f.text(ax.X(0) - 8, ax.Y(20) + 1, "20°", "warn", 14, "end", bold=True)
        f.text(ax.X(36) + 7, ax.Y(-10) + 1, "−10°", "warn", 14, "start", bold=True)
        if cut > 0:
            f.text(ax.X(border) + 7, ax.Y(cut) - 6, "17.3°", "ink", 13.5, "start", bold=True)
        else:
            f.text(ax.X(border) + 8, ax.Y(cut) - 14, "−7.3°", "ink", 13.5, "start", bold=True)
    return f


@figure("bb-flood")
def _():
    f = Fig(560, 330, "Flow against area. A curve that bends upwards through the four points of the table, up to 500 square metres and 1,105 cubic metres a second. From there it goes on much flatter to 1,100 and 1,400. A dashed line joins the origin with the point at 500.")
    ax = _Open(f, (74, 20, 450, 250), (0, 1180), (0, 1550))
    f.line(ax.X(0), ax.Y(0), ax.X(1180), ax.Y(0), "ink", 1.8)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(1550), "ink", 1.8)
    curve = [(a, 240 * (a / 200) ** (5 / 3)) for a in range(0, 501, 10)] + [(1100, 1400)]
    f.poly([(ax.X(a), ax.Y(q)) for a, q in curve], "path", None, 3.4)
    f.line(ax.X(0), ax.Y(0), ax.X(500), ax.Y(1105), "active", 2.4, dash=True)
    for a, q in ((200, 240), (300, 470), (400, 760), (500, 1105), (1100, 1400)):
        f.dot(ax.X(a), ax.Y(q), "ink", 5.5)
    f.text(ax.X(500) - 10, ax.Y(1105) - 12, "5 m", "ink", 14, "end", bold=True)
    f.text(ax.X(1100), ax.Y(1400) - 16, "6 m", "ink", 14, bold=True)
    f.text(ax.X(400) + 12, ax.Y(700), "flood: 3.45 m/s", "path", 14, "start", bold=True)
    f.text(ax.X(24), ax.Y(860), "water: 2.21 m/s", "active", 14, "start", bold=True)
    f.text(ax.X(830), ax.Y(1010), "over the meadows: 0.49 m/s", "path", 14, bold=True)
    for a in (200, 400, 600, 800, 1000):
        f.line(ax.X(a), ax.Y(0), ax.X(a), ax.Y(0) + 5, "ink", 1.5)
        f.text(ax.X(a), ax.Y(0) + 17, f"{a:,}", "ink", 13)
    f.text(ax.X(590), ax.Y(0) + 40, "area A in m²", "ink", 13.5)
    for q in (500, 1000, 1500):
        f.line(ax.X(0) - 5, ax.Y(q), ax.X(0), ax.Y(q), "ink", 1.5)
        f.text(ax.X(0) - 9, ax.Y(q) + 1, f"{q:,}", "ink", 13, "end")
    f.text(ax.X(0) + 10, ax.Y(1500), "flow Q in m³/s", "ink", 13.5, "start")
    return f


@figure("bb-beach")
def _():
    f = Fig(560, 236, "A coast from above with the sea at the top. A wall stands out into the sea in the middle. On the left of it the land reaches far out along the wall, on the right it has gone back behind the dashed old line. Arrows along the coast on the left, and one arrow on the far right.")
    left = [(20 + k * 13, 142 - 62 * math.exp(-(20 - k) / 5)) for k in range(21)]
    right = [(280 + k * 13, 142 + 50 * math.exp(-k / 5)) for k in range(21)]
    f.poly(left + [(280, 142)] + [(280, 226), (20, 226)], "new", "new", 1, closed=True)
    f.poly(right + [(540, 226), (280, 226)], "new", "new", 1, closed=True)
    f.poly(left, "ink", None, 2.8)
    f.poly(right, "ink", None, 2.8)
    f.line(20, 142, 540, 142, "ink", 1.6, dash=True)
    f.line(280, 40, 280, 206, "active", 6)
    for x in (50, 130):
        _tip(f, x, 104, x + 54, 104, "path", 3.2, 10)
    _tip(f, 440, 104, 494, 104, "path", 3.2, 10)
    f.text(296, 50, "harbour wall", "active", 14, "start", bold=True)
    f.text(130, 32, "sea", "ink", 14.5, bold=True)
    f.text(60, 206, "west", "ink", 14, bold=True)
    f.text(500, 206, "east", "ink", 14, bold=True)
    f.text(117, 84, "sand", "path", 13.5, bold=True)
    f.text(467, 84, "sand", "path", 13.5, bold=True)
    return f


@figure("bb-dune")
def _():
    f = Fig(560, 200, "A dune in profile: a long gentle slope on the left, a top, and a short steep slope on the right. Arrows along the gentle slope get longer towards the top. There is none behind the top.")
    height = lambda x: 0 if x < 0.4 or x > 9.4 else (0.5 - 0.5 * math.cos(math.pi * (x - 0.4) / 7)) if x < 7.4 else (9.4 - x) / 2  # noqa: E731
    ax = _Open(f, (24, 44, 512, 116), (-0.5, 11), (0, 1))
    f.line(ax.X(-0.5), ax.Y(0), ax.X(11), ax.Y(0), "ink", 1.8)
    f.poly([(ax.X(0.4 + 9 * k / 120), ax.Y(height(0.4 + 9 * k / 120))) for k in range(121)], "ink", "new", 2.6, closed=True)
    for x, on in ((2.2, 0.5), (3.6, 0.8), (5.0, 1.1)):
        _tip(f, ax.X(x), ax.Y(height(x)) - 12, ax.X(x + on), ax.Y(height(x + on)) - 12, "active", 3, 9)
    _tip(f, ax.X(6.6), ax.Y(1) - 11, ax.X(8.1), ax.Y(1) - 11, "active", 3, 9)
    _tip(f, 34, 34, 110, 34, "path", 3.2, 10)
    f.text(120, 34, "wind", "path", 14.5, "start", bold=True)
    f.text(ax.X(8.3), ax.Y(1) - 11, "90 m³ a year", "active", 14, "start", bold=True)
    f.line(ax.X(7.4), ax.Y(0) - 2, ax.X(7.4), ax.Y(1) + 6, "ink", 1.4, dash=True)
    f.text(ax.X(7.4) - 9, ax.Y(0.42), "h", "ink", 15, "end", bold=True)
    f.text(280, 184, "the dune walks to the right", "ink", 13.5)
    return f


@figure("bb-queue")
def _():
    f = Fig(288, 222, "Length of the queue against the time. It rises in a straight line from 0 at 6:30 to 9.9 kilometres at 8:00 and falls in a straight line to 0 at 10:30.")
    ax = _Open(f, (40, 18, 230, 156), (6.3, 10.8), (0, 11))
    f.line(ax.X(6.3), ax.Y(0), ax.X(10.8), ax.Y(0), "ink", 1.8)
    f.line(ax.X(6.3), ax.Y(0), ax.X(6.3), ax.Y(11), "ink", 1.8)
    f.poly([(ax.X(6.5), ax.Y(0)), (ax.X(8), ax.Y(9.93)), (ax.X(10.5), ax.Y(0))], "warn", "warn", 3.2, closed=True)
    for h, s in ((6.5, "6:30"), (8, "8:00"), (10.5, "10:30")):
        f.line(ax.X(h), ax.Y(0), ax.X(h), ax.Y(0) + 5, "ink", 1.5)
        f.text(ax.X(h), ax.Y(0) + 17, s, "ink", 13)
    for k in (5, 10):
        f.line(ax.X(6.3) - 5, ax.Y(k), ax.X(6.3), ax.Y(k), "ink", 1.5)
        f.text(ax.X(6.3) - 8, ax.Y(k) + 1, str(k), "ink", 13, "end")
    f.text(ax.X(8) + 12, ax.Y(9.93), "9.9 km", "ink", 14, "start", bold=True)
    f.text(155, 212, "length in km, against the time", "ink", 12.5)
    return f


@figure("bb-plates")
def _():
    f = Fig(560, 190, "Two upright plates close together, each with a wire. An arrow on the left wire points to the left plate, which carries plus signs on its inner side. An arrow on the right wire points away from the right plate, which carries minus signs on its inner side.")
    f.line(30, 96, 246, 96, "ink", 3)
    f.line(314, 96, 530, 96, "ink", 3)
    f.rect(240, 30, 12, 132, "ink", "path", 2)
    f.rect(308, 30, 12, 132, "ink", "compare", 2)
    for y in (44, 70, 122, 148):
        f.text(263, y, "+", "path", 17, bold=True)
        f.text(297, y, "−", "compare", 17, bold=True)
    _tip(f, 90, 74, 160, 74, "active", 3.4, 11)
    _tip(f, 400, 74, 470, 74, "active", 3.4, 11)
    f.text(125, 54, "3 mA", "active", 15, bold=True)
    f.text(435, 54, "3 mA", "active", 15, bold=True)
    f.text(280, 14, "gap", "ink", 13.5)
    return f


@figure("bb-grains")
def _():
    f = Fig(288, 250, "Number against height. Four points, 100 at 5, 47 at 35, 22.6 at 65 and 12 at 95 micrometres, and a falling curve that passes through the first and the last and very near the other two.")
    ax = _Open(f, (46, 18, 224, 176), (0, 105), (0, 118))
    f.line(ax.X(0), ax.Y(0), ax.X(105), ax.Y(0), "ink", 1.8)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(118), "ink", 1.8)
    _curve(ax, lambda z: 100 * math.exp(-(z - 5) / 42.45), 0, 105, "path", 3)
    for z, n in ((5, 100), (35, 47), (65, 22.6), (95, 12)):
        f.dot(ax.X(z), ax.Y(n), "active", 6)
    for z in (5, 35, 65, 95):
        f.line(ax.X(z), ax.Y(0), ax.X(z), ax.Y(0) + 5, "ink", 1.5)
        f.text(ax.X(z), ax.Y(0) + 17, str(z), "ink", 13)
    for n in (50, 100):
        f.line(ax.X(0) - 5, ax.Y(n), ax.X(0), ax.Y(n), "ink", 1.5)
        f.text(ax.X(0) - 8, ax.Y(n) + 1, str(n), "ink", 13, "end")
    f.text(158, 236, "height in µm", "ink", 13)
    return f


@figure("bb-fan")
def _():
    f = Fig(288, 380, "Two panels with the time upwards. Above: lines that start at different places along a stretch of three kilometres and all meet in one point after one and a half minutes. Below: lines that start at one point and spread out to both sides like a fan.")
    ax = _Open(f, (24, 34, 240, 120), (-0.3, 3.3), (0, 1.8))
    f.text(144, 16, "(b): they meet", "ink", 14, bold=True)
    f.line(ax.X(-0.3), ax.Y(0), ax.X(3.3), ax.Y(0), "ink", 1.8)
    for k in range(9):
        f.line(ax.X(k * 3 / 8), ax.Y(0), ax.X(1.5), ax.Y(1.5), "path", 1.8)
    f.dot(ax.X(1.5), ax.Y(1.5), "warn", 6)
    f.text(ax.X(1.5) + 12, ax.Y(1.55), "1.5 minutes", "warn", 13.5, "start", bold=True)
    for k in (0, 1, 2, 3):
        f.text(ax.X(k), ax.Y(0) + 15, str(k), "ink", 13)
    f.text(144, 188, "kilometre", "ink", 13)
    ax = _Open(f, (24, 238, 240, 110), (-1.7, 1.7), (0, 1))
    f.text(144, 218, "(d): they spread", "ink", 14, bold=True)
    f.line(ax.X(-1.7), ax.Y(0), ax.X(1.7), ax.Y(0), "ink", 1.8)
    for k in range(-4, 5):
        f.line(ax.X(0), ax.Y(0), ax.X(k * 5 / 12), ax.Y(1), "path", 1.8)
    f.dot(ax.X(0), ax.Y(0), "warn", 6)
    f.text(ax.X(-1.05), ax.Y(0) + 16, "full", "ink", 13)
    f.text(ax.X(1.05), ax.Y(0) + 16, "empty", "ink", 13)
    f.text(ax.X(0), ax.Y(0) + 18, "light", "warn", 13.5, bold=True)
    return f


@figure("bb-streams")
def _():
    f = Fig(560, 300, "Two bells over a line of numbers. A tall one round minus a half and a low one round 1.5. At the place one half a dashed upright line crosses both. From it a long arrow goes to the right with 5, a shorter one to the left with minus 3, and a short one to the left with minus 1.")
    ax = _Open(f, (30, 22, 500, 176), (-2.4, 3.4), (0, 0.63))
    f.line(ax.X(-2.4), ax.Y(0), ax.X(3.4), ax.Y(0), "ink", 1.8)
    bell = lambda x, m, share: share * math.exp(-2 * (x - m) ** 2) * 0.7979  # noqa: E731
    for m, share, colour in ((-0.5, 0.75, "path"), (1.5, 0.25, "active")):
        _curve(ax, lambda x, m=m, share=share: bell(x, m, share), -2.4, 3.4, colour, 3.2, 200)
    f.line(ax.X(0.5), ax.Y(0) + 6, ax.X(0.5), ax.Y(0.5), "ink", 1.6, dash=True)
    f.text(ax.X(-1.2), ax.Y(0.5), "to −1", "path", 14.5, "end", bold=True)
    f.text(ax.X(1.75), ax.Y(0.225), "to 3", "active", 14.5, "start", bold=True)
    for k in (-2, -1, 0, 1, 2, 3):
        f.line(ax.X(k), ax.Y(0), ax.X(k), ax.Y(0) + 5, "ink", 1.5)
        f.text(ax.X(k), ax.Y(0) + 17, str(k).replace("-", "−"), "ink", 13)
    f.dot(ax.X(0.5), ax.Y(0), "ink", 5)
    f.text(ax.X(0.5), ax.Y(0) + 17, "½", "ink", 15, bold=True)
    x = ax.X(0.5)
    _tip(f, x, 240, x + 170, 240, "active", 3.4, 11)
    f.text(x + 180, 241, "5", "active", 15.5, "start", bold=True)
    _tip(f, x, 240, x - 102, 240, "path", 3.4, 11)
    f.text(x - 112, 241, "−3", "path", 15.5, "end", bold=True)
    _tip(f, x, 268, x - 34, 268, "done", 3.8, 11)
    f.text(x - 44, 269, "together −1", "done", 15.5, "end", bold=True)
    f.line(x, 230, x, 280, "ink", 1.6)
    return f


# -- 16.7 Maxwell's equations -------------------------------------------------


def _trace(rule, start, step, n, stop=None):
    """Follow the arrows of a field in equal steps of length, until `stop` says so."""
    x, y = start
    out = [(x, y)]
    for _ in range(n):
        def unit(p, q):
            u, v = rule(p, q)
            size = math.hypot(u, v) or 1.0
            return u / size, v / size
        a = unit(x, y)
        b = unit(x + step * a[0] / 2, y + step * a[1] / 2)
        x, y = x + step * b[0], y + step * b[1]
        out.append((x, y))
        if stop and stop(x, y):
            break
    return out


def _mark(f, points, share, colour, head=9, width=2.0):
    """An arrow head on a polyline of pixels, at a share of its points."""
    k = max(1, min(len(points) - 1, int(share * (len(points) - 1))))
    j = k - 1
    while j > 0 and math.dist(points[j], points[k]) < 4:
        j -= 1
    (x0, y0), (x1, y1) = points[j], points[k]
    a = math.atan2(y1 - y0, x1 - x0)
    wings = [(x1 - head * math.cos(a + s * 0.45), y1 - head * math.sin(a + s * 0.45)) for s in (-1, 1)]
    f.poly([wings[0], (x1, y1), wings[1]], colour, None, width, closed=False)


def _oval(cx, cy, a, b, n=60):
    return [(cx + a * math.cos(2 * math.pi * k / n), cy - b * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]


def _away(f, x, y, colour, r=6):
    """An arrow that points away from the reader: a small ring with a cross."""
    f.circle(x, y, r, colour, None, 1.6)
    d = r * 0.7
    f.line(x - d, y - d, x + d, y + d, colour, 1.6)
    f.line(x - d, y + d, x + d, y - d, colour, 1.6)


def _towards(f, x, y, colour, r=6):
    """An arrow that points towards the reader: a small ring with a dot."""
    f.circle(x, y, r, colour, None, 1.6)
    f.dot(x, y, colour, r * 0.38)


@figure("ww-brush")
def _():
    f = Fig(560, 316, "On the left a round charger with a peg, and above it the lower end of a toothbrush with a hole that fits over the peg. Inside both a coil is drawn. On the right the same charger with a ring of wire round the peg, joined to a meter that shows 0.3 volts.")
    for cx in (140, 390):
        f.poly([(cx - 70, 268), (cx - 58, 226), (cx + 58, 226), (cx + 70, 268)], "ink", "muted", 2.2, closed=True)
        f.rect(cx - 13, 150, 26, 76, "ink", "muted", 2.2, r=8)
        f.line(cx, 158, cx, 250, "muted", 5)
        for k in range(4):
            f.poly(_oval(cx, 236 + 7 * k, 24, 4), "active", None, 1.8)
    f.poly([(102, 26), (102, 124), (124, 124), (124, 66), (156, 66), (156, 124), (178, 124), (178, 26)], "ink", None, 2.2)
    for k in range(5):
        f.line(105, 76 + 9 * k, 121, 72 + 9 * k, "path", 2.4)
        f.line(159, 76 + 9 * k, 175, 72 + 9 * k, "path", 2.4)
    f.text(140, 44, "brush", "ink", 14)
    f.text(140, 290, "charger", "ink", 14)
    f.text(192, 96, "coil", "path", 14, "start")
    f.text(216, 246, "coil", "active", 14, "start")
    _tip(f, 78, 92, 78, 134, "muted", 2.4, 9)
    f.poly(_oval(390, 186, 40, 11), "path", None, 3.2)
    f.rect(378, 172, 24, 15, "ink", "muted", 0)
    f.line(377, 170, 377, 190, "ink", 2.2)
    f.line(403, 170, 403, 190, "ink", 2.2)
    f.poly([(429, 183), (466, 160), (466, 116)], "path", None, 2.4)
    f.poly([(429, 189), (490, 176), (490, 116)], "path", None, 2.4)
    f.rect(438, 58, 80, 58, "ink", None, 2.2, r=6)
    f.text(478, 88, "0.3 V", "path", 18, bold=True)
    f.text(390, 290, "a ring of wire round the peg", "ink", 14)
    return f


@figure("ww-push")
def _():
    f = Fig(560, 322, "Above, a row of parallel arrows to the right, and a charge that is pushed to the right along them. Below, a field of small rings with crosses, and a charge that runs to the right and is pushed upwards, so that its way is a circle.")
    for y in (38, 74, 110):
        for x in (60, 190, 320, 450):
            _tip(f, x, y, x + 74, y, "muted", 2, 8)
    f.dot(150, 56, "path", 10)
    f.text(150, 57, "+", "ink", 15, bold=True)
    _tip(f, 164, 56, 262, 56, "active", 3.4, 11)
    f.text(276, 57, "push", "active", 14.5, "start", bold=True)
    f.text(26, 74, "E", "muted", 18, bold=True)
    f.line(10, 140, 550, 140, "muted", 1, dash=True)
    for y in (166, 206, 246, 286):
        for x in range(70, 540, 52):
            if not (y == 286 and 270 < x < 400) and not (y == 246 and 270 < x < 340):
                _away(f, x, y, "muted", 5)
    f.text(26, 226, "B", "muted", 18, bold=True)
    cx, cy, r = 278, 226, 66
    ring = [(cx + r * math.cos(a), cy - r * math.sin(a)) for a in [-math.pi / 2 + 2 * math.pi * 0.93 * k / 80 for k in range(81)]]
    f.poly(ring, "path", None, 2.4)
    _mark(f, ring, 0.45, "path", 11, 2.4)
    f.dot(cx, cy + r, "path", 10)
    f.text(cx, cy + r + 1, "+", "ink", 15, bold=True)
    _tip(f, cx + 14, cy + r, cx + 84, cy + r, "done", 3.2, 11)
    _tip(f, cx, cy + r - 14, cx, cy + r - 62, "active", 3.4, 11)
    f.text(cx + 92, cy + r + 1, "way", "done", 14.5, "start", bold=True)
    f.text(cx + 8, cy + r - 44, "push", "active", 14.5, "start", bold=True)
    return f


@figure("ww-skins")
def _():
    f = Fig(560, 330, "Twelve lines begin at a charge plus 3. Four of them end at a charge minus 1 beside it, the others go out to all sides. Three closed dashed curves: one round the plus charge alone, a large one round both charges, and one that holds no charge.")
    a, b = (-1.3, 0.0), (1.5, 0.0)

    def field(x, y):
        p, q = (x - a[0]) ** 2 + (y - a[1]) ** 2 + 1e-9, (x - b[0]) ** 2 + (y - b[1]) ** 2 + 1e-9
        return 3 * (x - a[0]) / p - (x - b[0]) / q, 3 * (y - a[1]) / p - (y - b[1]) / q

    s = _plane(280, 165, 50)
    out = lambda x, y: abs(x) > 5.5 or abs(y) > 3.2 or math.hypot(x - b[0], y - b[1]) < 0.2  # noqa: E731
    for k in range(12):
        t = 2 * math.pi * (k + 0.5) / 12
        way = _trace(field, (a[0] + 0.2 * math.cos(t), a[1] + 0.2 * math.sin(t)), 0.03, 420, out)
        pts = [s(x, y) for x, y in way]
        f.poly(pts, "path", None, 1.8)
        _mark(f, pts, 0.36 if len(pts) > 60 else 0.6, "path", 8, 1.8)
    f.poly(_oval(*s(-1.3, 0), 42, 38), "active", None, 2.4, closed=True, dash=True)
    f.poly(_oval(*s(0.1, 0), 158, 116), "done", None, 2.4, closed=True, dash=True)
    f.poly(_oval(*s(-4.1, 0.3), 40, 48), "new", None, 2.4, closed=True, dash=True)
    for (x, y), t in ((a, "+3"), (b, "−1")):
        f.circle(*s(x, y), 13, "ink", "active", 2)
        f.text(s(x, y)[0], s(x, y)[1] + 1, t, "ink", 14, bold=True)
    f.text(s(-1.3, 0)[0] + 31, s(-1.3, 0)[1] - 50, "+3", "active", 15, bold=True)
    f.text(s(2.5, 0)[0] + 60, s(0, 1.6)[1] - 24, "+3 − 1 = +2", "done", 15, bold=True)
    f.text(s(-4.1, 0)[0], s(0, 1.62)[1] - 6, "0", "new", 16, bold=True)
    return f


@figure("ww-plates")
def _():
    f = Fig(480, 236, "Two flat plates, one above the other. The lower face of the upper plate carries plus signs, and the upper face of the lower plate minus signs. Straight arrows go down from one to the other. A dashed box has its upper lid inside the upper plate and its lower lid in the gap.")
    f.rect(40, 26, 400, 30, "ink", "muted", 2)
    f.rect(40, 176, 400, 30, "ink", "muted", 2)
    for k in range(13):
        x = 58 + 30.4 * k
        f.text(x, 47, "+", "active", 16, bold=True)
        f.text(x, 186, "−", "path", 16, bold=True)
        _tip(f, x, 62, x, 168, "path", 1.8, 7)
    f.rect(164, 38, 152, 82, "done", None, 2.8, dash=True)
    f.rect(320, 88, 40, 19, "ink", None, 0)
    f.out[-1] = f.out[-1].replace("f-none", "f-surface")
    f.text(340, 98, "skin", "done", 15, bold=True)
    f.text(16, 118, "E", "path", 18, bold=True)
    f.text(240, 222, "outside of the plates there is no field", "ink", 13.5)
    f.text(240, 12, "in the metal there is no field", "ink", 13.5)
    return f


@figure("ww-magnet")
def _():
    f = Fig(560, 330, "A bar magnet seen from the side, the north pole on the right. Eight closed lines run through it to the right, come out at the right end and go back round to the left end. A dashed closed curve goes round the right half and cuts the magnet in its middle.")
    wide, high, m = 1.5, 0.5, 24
    wires = [(-wide + 2 * wide * (k + 0.5) / m, side * high, side) for k in range(m) for side in (1, -1)]

    def field(x, y):
        p = q = 0.0
        for wx, wy, side in wires:
            d = (x - wx) ** 2 + (y - wy) ** 2 + 1e-4
            p += side * -(y - wy) / d
            q += side * (x - wx) / d
        return p, q

    s = _plane(280, 165, 62)
    f.rect(*s(-wide, high), 2 * wide * 62, 2 * high * 62, "ink", "muted", 2.2)
    for k in range(8):
        y0 = -0.43 + 0.86 * k / 7
        for step in (0.03, -0.03):
            way = _trace(field, (0.0, y0), step, 900, lambda x, y: abs(x) > 4.7 or abs(y) > 2.75 or (abs(x) < 0.02 and abs(y) > high))
            pts = [s(x, y) for x, y in way]
            f.poly(pts, "path", None, 1.7)
            if step > 0:
                _mark(f, pts, min(0.9, (22 + 9 * (k % 3)) / len(pts)) if len(pts) > 40 else 0.5, "path", 8, 1.7)
                _mark(f, pts, min(0.9, 84 / len(pts)), "path", 8, 1.7)
    f.poly([s(0.45, 0.95), s(2.15, 0.95), s(2.15, -0.95), s(0.45, -0.95)], "done", None, 2.8, closed=True, dash=True)
    for x, name in ((-0.95, "S"), (0.98, "N")):
        f.circle(s(x, 0)[0], 165, 13, "muted", None, 1)
        f.out[-1] = f.out[-1].replace("f-none", "f-surface")
        f.text(s(x, 0)[0], 166, name, "ink", 18, bold=True)
    return f


@figure("ww-ring")
def _():
    f = Fig(288, 276, "A filled circle in the middle with dots, the rod seen from its end. Three larger circles round it carry arrow heads that run with the clock.")
    f.circle(144, 134, 34, "ink", "active", 2.2)
    for x, y in ((0, 0), (-17, 0), (17, 0), (0, -17), (0, 17)):
        _towards(f, 144 + x, 134 + y, "active", 5)
    for r, width in ((58, 3.0), (86, 2.2), (114, 1.7)):
        f.circle(144, 134, r, "path", None, width)
        for a in (90, 210, 330):
            t = math.radians(a)
            x, y = 144 + r * math.cos(t), 134 - r * math.sin(t)
            dx, dy = math.sin(t), math.cos(t)
            _tip(f, x - 5 * dx, y - 5 * dy, x + 5 * dx, y + 5 * dy, "path", width, 11)
    f.text(144, 264, "B grows towards you", "active", 14, bold=True)
    f.text(258, 30, "E", "path", 18, bold=True)
    return f


@figure("ww-bag")
def _():
    f = Fig(560, 270, "Two upright plates in a cut, with a wire to each. Round the left wire lies a ring. A straight line closes the ring like a lid, and the wire crosses it. A curved line begins at the same ring, passes round the left plate and goes down between the two plates, where arrows run from left to right.")
    f.line(20, 128, 292, 128, "ink", 4)
    f.line(380, 128, 540, 128, "ink", 4)
    f.rect(286, 60, 12, 136, "ink", "active", 2)
    f.rect(374, 60, 12, 136, "ink", "path", 2)
    for y in (72, 100, 156, 184):
        f.text(279, y, "+", "active", 15, bold=True)
        f.text(396, y, "−", "path", 15, bold=True)
        _tip(f, 302, y, 368, y, "path", 2.2, 8)
    _tip(f, 304, 128, 368, 128, "path", 2.2, 8)
    top, low = (150, 44), (150, 212)
    bag = _smooth([top, (230, 26), (310, 34), (337, 80), (340, 128), (337, 176), (310, 222), (230, 230), low])
    f.poly(bag, "new", None, 3)
    f.line(*top, *low, "done", 3)
    f.poly(_oval(150, 128, 15, 84), "ink", None, 2)
    for p in (top, low):
        f.dot(*p, "ink", 5)
    _tip(f, 50, 106, 112, 106, "active", 3.4, 11)
    f.text(80, 88, "3 mA", "active", 15, bold=True)
    f.text(138, 244, "flat surface", "done", 14.5, "end", bold=True)
    f.line(108, 236, 146, 190, "done", 1.3)
    f.text(250, 252, "bag", "new", 14.5, bold=True)
    f.text(450, 40, "E grows", "path", 15, bold=True)
    f.line(420, 48, 352, 92, "path", 1.3)
    f.text(120, 26, "rim", "ink", 14.5, "end")
    f.line(124, 28, 146, 42, "ink", 1.3)
    return f


@figure("ww-four")
def _():
    f = Fig(560, 440, "Four pictures. One: arrows go out of a closed skin with a plus in it. Two: closed lines go into a closed skin and out again. Three: a flat rim with arrows round it, and a growing arrow B up through it, the arrows run with the clock. Four: a flat rim with arrows round it, and an arrow of current and a growing arrow E up through it, the arrows run against the clock.")
    for x, y, t in ((14, 18, "1"), (294, 18, "2"), (14, 238, "3"), (294, 238, "4")):
        f.text(x, y, t, "muted", 20, "start", bold=True)
    f.line(280, 8, 280, 432, "muted", 1)
    f.line(8, 220, 552, 220, "muted", 1)
    for k in range(10):
        a = 2 * math.pi * k / 10 + 0.3
        _tip(f, 140 + 16 * math.cos(a), 112 - 16 * math.sin(a), 140 + 92 * math.cos(a), 112 - 92 * math.sin(a), "path", 2.2, 9)
    f.circle(140, 112, 58, "done", None, 2.6, dash=True)
    f.circle(140, 112, 13, "ink", "active", 2)
    f.text(140, 113, "+", "ink", 16, bold=True)
    f.text(252, 40, "E", "path", 18, bold=True)
    for k, y in enumerate((70, 98, 126, 154)):
        pts = [(300 + 240 * i / 60, y + (y - 112) * 0.55 * (1 - math.cos(2 * math.pi * i / 60)) / 2) for i in range(61)]
        f.poly(pts, "active", None, 2.2)
        _mark(f, pts, 0.55, "active", 10, 2.2)
        _mark(f, pts, 0.97, "active", 10, 2.2)
    f.circle(420, 112, 58, "done", None, 2.6, dash=True)
    f.text(538, 36, "B", "active", 18, bold=True)
    for cx, turn in ((140, -1), (420, 1)):
        ring = _oval(cx, 336, 84, 30)
        f.poly(ring, "done", None, 2.6)
        for share in (0.62, 0.88):
            k = int(share * 60)
            p, q = (ring[k - 1], ring[k + 1]) if turn > 0 else (ring[k + 1], ring[k - 1])
            _mark(f, [p, q], 1.0, "done", 13, 3.2)
    _tip(f, 140, 352, 140, 262, "active", 4, 13)
    f.text(152, 266, "B grows", "active", 15, "start", bold=True)
    f.text(140, 392, "E goes round", "path", 15, bold=True)
    _tip(f, 398, 352, 398, 262, "ink", 4, 13)
    _tip(f, 442, 352, 442, 262, "path", 4, 13)
    f.text(388, 266, "current", "ink", 15, "end", bold=True)
    f.text(454, 266, "E grows", "path", 15, "start", bold=True)
    f.text(420, 392, "B goes round", "active", 15, bold=True)
    f.text(140, 418, "with the clock, from above", "ink", 13)
    f.text(420, 418, "against the clock, from above", "ink", 13)
    return f


@figure("ww-front")
def _():
    f = Fig(560, 286, "On the left of an upright line a field of arrows that point up, with small rings with dots between them. On the right of the line nothing. An arrow at the line points to the right. A frame stands across the line, its left side in the field. A dashed second line stands a little further on.")
    f.rect(10, 24, 290, 218, "muted", "path", 0)
    for x in (36, 92, 148, 204, 260):
        for y in (92, 160, 228):
            _tip(f, x, y, x, y - 50, "path", 2.6, 9)
    for x in (64, 120, 176, 232, 284):
        for y in (66, 134, 202):
            _towards(f, x, y, "active", 6)
    f.line(300, 14, 300, 252, "ink", 2.6)
    f.line(376, 14, 376, 252, "ink", 1.6, dash=True)
    f.rect(218, 78, 216, 104, "done", None, 3)
    _tip(f, 302, 36, 370, 36, "ink", 3, 10)
    f.text(388, 37, "v, in one second", "ink", 14.5, "start")
    f.text(446, 131, "h", "done", 17, "start", bold=True)
    f.text(480, 200, "nothing yet", "ink", 14.5)
    f.text(36, 262, "E", "path", 18, bold=True)
    f.text(64, 262, "B", "active", 18, bold=True)
    return f


@figure("ww-ball")
def _():
    f = Fig(560, 408, "Two curves over the same line through the ball, from 60 centimetres left to 60 right. The field is 0 inside, jumps to 3 million at the surface and falls quickly outside. The height is 450,000 volts everywhere inside and falls more slowly outside.")
    for y, top, name, colour in ((30, 3.2, "field, in millions of volts per metre", "path"), (214, 480, "height, in thousands of volts", "active")):
        ax = _Open(f, (56, y, 480, 136), (-60, 60), (0, top))
        f.rect(ax.X(-15), y, ax.X(15) - ax.X(-15), 136, "muted", "muted", 0)
        f.line(ax.X(-60), ax.Y(0), ax.X(60), ax.Y(0), "ink", 1.8)
        for x in (-45, -30, -15, 0, 15, 30, 45):
            f.line(ax.X(x), ax.Y(0), ax.X(x), ax.Y(0) + 5, "ink", 1.4)
        for v in ((1, 2, 3) if top < 10 else (150, 300, 450)):
            f.line(ax.X(-60) - 5, ax.Y(v), ax.X(-60), ax.Y(v), "ink", 1.4)
            f.text(ax.X(-60) - 9, ax.Y(v) + 1, str(v), "ink", 13, "end")
        f.line(ax.X(-60), ax.Y(0), ax.X(-60), ax.Y(top), "ink", 1.6)
        f.text(ax.X(-60), y - 16, name, colour, 14.5, "start", bold=True)
        if top < 10:
            f.line(ax.X(-15), ax.Y(0), ax.X(15), ax.Y(0), colour, 4)
            for s in (-1, 1):
                f.line(ax.X(15 * s), ax.Y(0), ax.X(15 * s), ax.Y(3), colour, 1.6, dash=True)
                _curve(ax, lambda x: 3 * 225 / (x * x), 15 * s, 60 * s, colour, 3)
        else:
            f.line(ax.X(-15), ax.Y(450), ax.X(15), ax.Y(450), colour, 3)
            for s in (-1, 1):
                _curve(ax, lambda x: 450 * 15 / abs(x), 15 * s, 60 * s, colour, 3)
            for x in (-45, -30, -15, 0, 15, 30, 45):
                f.text(ax.X(x), ax.Y(0) + 16, str(abs(x)), "ink", 13)
            f.text(ax.X(0), ax.Y(0) + 33, "centimetres from the middle", "ink", 13.5)
        f.text(ax.X(0), ax.Y(top * 0.42), "ball", "ink", 14)
    return f


@figure("ww-coax")
def _():
    f = Fig(560, 290, "On the left a cut through the cable: a small disc in the middle, a wide ring round it, arrows from the disc to the ring, and a dashed circle between them. On the right the field against the distance from the middle: 0 in the wire, a jump to 1,810 at 0.3 millimetres, a fall to 285 at 1.9 millimetres, and 0 outside.")
    cx, cy, s = 134, 142, 56
    f.circle(cx, cy, 2.1 * s, "ink", "muted", 2)
    f.circle(cx, cy, 1.9 * s, "ink", None, 2)
    f.out[-1] = f.out[-1].replace("f-none", "f-surface")
    for k in range(12):
        a = 2 * math.pi * k / 12 + 0.26
        _tip(f, cx + 0.36 * s * math.cos(a), cy - 0.36 * s * math.sin(a), cx + 1.84 * s * math.cos(a), cy - 1.84 * s * math.sin(a), "path", 1.8, 8)
    f.circle(cx, cy, 0.3 * s, "ink", "active", 2)
    f.circle(cx, cy, 1.15 * s, "done", None, 2.6, dash=True)
    f.text(cx, cy + 2.1 * s + 18, "wire, plastic, braid", "ink", 14)
    ax = _Open(f, (330, 22, 214, 214), (0, 2.6), (0, 2000))
    f.line(ax.X(0), ax.Y(0), ax.X(2.6), ax.Y(0), "ink", 1.8)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(2000), "ink", 1.8)
    f.rect(ax.X(0), ax.Y(2000), ax.X(0.3) - ax.X(0), 214, "muted", "active", 0)
    f.rect(ax.X(1.9), ax.Y(2000), ax.X(2.1) - ax.X(1.9), 214, "muted", "muted", 0)
    f.line(ax.X(0), ax.Y(0), ax.X(0.3), ax.Y(0), "path", 4)
    f.line(ax.X(0.3), ax.Y(0), ax.X(0.3), ax.Y(1806), "path", 1.6, dash=True)
    _curve(ax, lambda r: 1806 * 0.3 / r, 0.3, 1.9, "path", 3)
    f.line(ax.X(1.9), ax.Y(285), ax.X(1.9), ax.Y(0), "path", 1.6, dash=True)
    f.line(ax.X(1.9), ax.Y(0), ax.X(2.6), ax.Y(0), "path", 4)
    for v in (500, 1000, 1500):
        f.line(ax.X(0) - 5, ax.Y(v), ax.X(0), ax.Y(v), "ink", 1.4)
        f.text(ax.X(0) - 9, ax.Y(v) + 1, f"{v:,}", "ink", 13, "end")
    for v in (0.3, 1, 1.9):
        f.line(ax.X(v), ax.Y(0), ax.X(v), ax.Y(0) + 5, "ink", 1.4)
        f.text(ax.X(v), ax.Y(0) + 17, str(v), "ink", 13)
    f.text(ax.X(1.3), ax.Y(0) + 37, "distance in millimetres", "ink", 13.5)
    f.text(ax.X(0.75), ax.Y(1480), "E for 1 volt", "path", 14.5, "start", bold=True)
    return f


@figure("ww-meters")
def _():
    f = Fig(560, 300, "A ring with a hatched disc in its middle. In the left half of the ring sits a resistor of 100 ohms, in the right half one of 900 ohms. Point B is at the top and point A at the bottom. A loop of wire leads from A round the left to B through a meter that shows 0.1 volts. Another loop leads round the right through a meter that shows 0.9 volts.")
    cx, cy, r = 280, 152, 78
    f.circle(cx, cy, r, "ink", None, 3.4)
    f.circle(cx, cy, 30, "active", "active", 2.2)
    for x, y in ((0, 0), (-15, 0), (15, 0), (0, -15), (0, 15)):
        _towards(f, cx + x, cy + y, "active", 4.6)
    for s, name in ((-1, "100 Ω"), (1, "900 Ω")):
        f.rect(cx + s * r - 9, cy - 24, 18, 48, "ink", "muted", 2.2)
    f.text(cx - r + 14, cy + 38, "100 Ω", "ink", 13.5, "start")
    f.text(cx + r - 14, cy - 38, "900 Ω", "ink", 13.5, "end")
    for s, x, name, colour in ((-1, 74, "0.1 V", "path"), (1, 486, "0.9 V", "compare")):
        f.poly([(cx, cy - r), (cx + 0.2 * (x - cx), cy - r - 34), (x, cy - r - 34), (x, cy - 28)], colour, None, 2.6)
        f.poly([(cx, cy + r), (cx + 0.2 * (x - cx), cy + r + 34), (x, cy + r + 34), (x, cy + 28)], colour, None, 2.6)
        f.circle(x, cy, 29, colour, None, 2.8)
        f.text(x, cy + 1, name, colour, 16, bold=True)
    for y, t, dy in ((cy - r, "B", 20), (cy + r, "A", -18)):
        f.dot(cx, y, "ink", 6)
        f.text(cx, y + dy, t, "ink", 17, bold=True)
    for a0, a1 in ((222, 196), (42, 16)):
        pts = [(cx + (r + 15) * math.cos(math.radians(a0 + (a1 - a0) * k / 10)), cy - (r + 15) * math.sin(math.radians(a0 + (a1 - a0) * k / 10))) for k in range(11)]
        f.poly(pts, "active", None, 2.8)
        _mark(f, pts, 1.0, "active", 10, 2.8)
    f.text(cx - r - 24, cy + 52, "1 mA", "active", 14, "end", bold=True)
    return f


@figure("ww-earth")
def _():
    f = Fig(290, 300, "The ground at the bottom with a row of minus signs. Many arrows point down to it, and only a few of them come from the top. The others begin at plus signs in the air. A dashed box reaches from the ground to one kilometre.")
    f.rect(4, 252, 236, 24, "ink", "muted", 2)
    xs = [22 + 18.5 * k for k in range(12)]
    tops = [30, 196, 118, 160, 90, 226, 30, 142, 208, 100, 30, 176]
    for x, y in zip(xs, tops):
        f.text(x, 265, "−", "path", 15, bold=True)
        _tip(f, x, y if y < 40 else y + 8, x, 248, "path", 1.9, 7)
        if y > 40:
            f.text(x, y, "+", "active", 16, bold=True)
    f.rect(8, 54, 228, 192, "done", None, 2.6, dash=True)
    f.text(248, 56, "35", "path", 15, "start", bold=True)
    f.text(248, 238, "130", "path", 15, "start", bold=True)
    f.text(248, 148, "1 km", "ink", 13.5, "start")
    f.text(123, 14, "volts per metre: 35 above, 130 below", "ink", 13)
    f.text(123, 290, "ground", "ink", 13.5)
    return f


@figure("ww-switch")
def _():
    f = Fig(290, 190, "Two iron rings seen from the front, each with two wires through it. In the left one 8 amperes go away and 8 come back. In the right one 8 go away, 7.97 come back inside, and 0.03 pass outside through a person.")
    for cx, back in ((62, "8"), (184, "7.97")):
        f.circle(cx, 84, 54, "ink", "muted", 2)
        f.circle(cx, 84, 40, "ink", None, 2)
        f.out[-1] = f.out[-1].replace("f-none", "f-surface")
        _away(f, cx - 17, 74, "active", 8)
        _towards(f, cx + 17, 74, "path", 8)
        f.text(cx - 17, 96, "8", "active", 14.5, bold=True)
        f.text(cx + 16, 96, back, "path", 14.5, bold=True)
    _towards(f, 264, 74, "warn", 7)
    f.text(264, 95, "0.03", "warn", 14, bold=True)
    f.text(62, 158, "sum 0", "ink", 15, bold=True)
    f.text(184, 158, "sum 0.03", "warn", 15, bold=True)
    f.text(62, 178, "all is well", "ink", 13.5)
    f.text(184, 178, "the switch opens", "ink", 13.5)
    return f


@figure("ww-rod")
def _():
    f = Fig(288, 276, "A ring with thick wall, filled with small crossed rings. A larger circle round it has arrow heads that run with the clock. Eight arrows point from outside at the wall, inwards.")
    cx, cy = 144, 138
    f.circle(cx, cy, 62, "ink", "muted", 2)
    f.circle(cx, cy, 44, "ink", None, 2)
    f.out[-1] = f.out[-1].replace("f-none", "f-surface")
    for k in range(16):
        a = 2 * math.pi * k / 16
        _away(f, cx + 53 * math.cos(a), cy - 53 * math.sin(a), "path", 5.5)
    for k in range(8):
        a = 2 * math.pi * (k + 0.5) / 8
        _tip(f, cx + 104 * math.cos(a), cy - 104 * math.sin(a), cx + 68 * math.cos(a), cy - 68 * math.sin(a), "warn", 3.2, 11)
    f.circle(cx, cy, 116, "active", None, 2.4)
    for a in (90, 210, 330):
        t = math.radians(a)
        x, y = cx + 116 * math.cos(t), cy - 116 * math.sin(t)
        _tip(f, x - 5 * math.sin(t), y - 5 * math.cos(t), x + 5 * math.sin(t), y + 5 * math.cos(t), "active", 2.4, 12)
    f.text(cx, cy, "B = 0", "ink", 15, bold=True)
    f.text(262, 30, "B", "active", 18, bold=True)
    f.text(24, 262, "push", "warn", 14.5, "start", bold=True)
    return f


@figure("ww-sea")
def _():
    f = Fig(290, 270, "The share of the signal that is left, on an upright axis on which each mark is ten times smaller, against the depth from 0 to 350 metres. One line falls almost straight down. The other falls slowly and reaches one hundred-thousandth at 332 metres. A dashed upright line stands at 200 metres.")
    ax = _Open(f, (58, 16, 220, 196), (0, 350), (-6, 0))
    f.line(ax.X(0), ax.Y(0), ax.X(350), ax.Y(0), "ink", 1.8)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(-6), "ink", 1.8)
    for k, t in ((0, "1"), (-1, "1/10"), (-2, "1/100"), (-3, "1/10³"), (-4, "1/10⁴"), (-5, "1/10⁵"), (-6, "1/10⁶")):
        f.line(ax.X(0) - 5, ax.Y(k), ax.X(0), ax.Y(k), "ink", 1.4)
        f.text(ax.X(0) - 8, ax.Y(k) + 1, t, "ink", 12.5, "end")
    for x in (0, 100, 200, 300):
        f.line(ax.X(x), ax.Y(-6), ax.X(x), ax.Y(-6) + 5, "ink", 1.4)
        f.text(ax.X(x), ax.Y(-6) + 17, str(x), "ink", 13)
    f.line(ax.X(0), ax.Y(-6), ax.X(350), ax.Y(-6), "ink", 1.8)
    f.text(ax.X(175), ax.Y(-6) + 38, "depth in metres", "ink", 13.5)
    f.line(ax.X(0), ax.Y(-5), ax.X(350), ax.Y(-5), "muted", 1.6, dash=True)
    f.line(ax.X(200), ax.Y(0), ax.X(200), ax.Y(-6), "done", 1.8, dash=True)
    f.line(ax.X(0), ax.Y(0), ax.X(6 * math.log(10) * 1.78), ax.Y(-6), "active", 3)
    f.line(ax.X(0), ax.Y(0), ax.X(350), ax.Y(-350 / 28.9 / math.log(10)), "path", 3)
    f.text(ax.X(34), ax.Y(-4.3), "20,000", "active", 14, "start", bold=True)
    f.text(ax.X(118), ax.Y(-1.0), "76", "path", 15, "start", bold=True)
    f.text(ax.X(206), ax.Y(-0.35), "submarine", "done", 13, "start")
    return f


@figure("ww-cell")
def _():
    f = Fig(480, 350, "A cube seen from the front and above. On the middle of each visible edge sits an arrow along the edge. On the middle of each of the three visible faces sits an arrow at a right angle to the face. The four edges of the front face are thick and marked as a rim that is walked round once.")
    s = _see(96, 312, 176, 0.48, 0.44, 0.98)
    v = {(x, y, z): s(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)}
    f.poly([v[0, 0, 0], v[1, 0, 0], v[1, 0, 1], v[0, 0, 1]], "muted", "path", 0, closed=True)
    for p, q in (((0, 1, 0), (1, 1, 0)), ((0, 1, 0), (0, 1, 1)), ((0, 0, 0), (0, 1, 0))):
        f.line(*v[p], *v[q], "muted", 1.4, dash=True)
    for p, q in (((1, 0, 0), (1, 1, 0)), ((1, 0, 1), (1, 1, 1)), ((0, 0, 1), (0, 1, 1)), ((0, 1, 1), (1, 1, 1)), ((1, 1, 0), (1, 1, 1))):
        f.line(*v[p], *v[q], "ink", 1.8)
    rim = [(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1), (0, 0, 0)]
    f.poly([v[p] for p in rim], "path", None, 3.4)

    def along(p, q, colour, width=4, head=12):
        a, b = v[p], v[q]
        x0, y0, x1, y1 = _between(a, b, 0.32, 0.68)
        _tip(f, x0, y0, x1, y1, colour, width, head)

    for p, q in (((0, 0, 0), (1, 0, 0)), ((1, 0, 0), (1, 0, 1)), ((1, 0, 1), (0, 0, 1)), ((0, 0, 1), (0, 0, 0))):
        along(p, q, "path")
    for p, q in (((0, 0, 1), (0, 1, 1)), ((1, 0, 1), (1, 1, 1)), ((1, 0, 0), (1, 1, 0)), ((0, 1, 1), (1, 1, 1)), ((1, 1, 0), (1, 1, 1))):
        along(p, q, "ink", 2.6, 10)
    for a, b in (((0.5, 0, 0.5), (0.5, -0.42, 0.5)), ((1, 0.5, 0.5), (1.3, 0.5, 0.5)), ((0.5, 0.5, 1), (0.5, 0.5, 1.24))):
        f.dot(*s(*a), "active", 5)
        _tip(f, *s(*a), *s(*b), "active", 3.4, 11)
    f.text(s(0.5, -0.42, 0.5)[0] - 6, s(0.5, -0.42, 0.5)[1] + 14, "B", "active", 18, bold=True)
    f.text(s(1.3, 0.5, 0.5)[0] + 12, s(1.3, 0.5, 0.5)[1], "B", "active", 18, bold=True)
    f.text(s(0.5, 0.5, 1.24)[0] + 16, s(0.5, 0.5, 1.24)[1] + 6, "B", "active", 18, bold=True)
    f.text(s(0.5, 0, 0)[0], s(0.5, 0, 0)[1] + 20, "E", "path", 18, bold=True)
    f.text(s(0, 0, 0.5)[0] - 18, s(0, 0, 0.5)[1], "E", "path", 18, bold=True)
    return f


@figure("ww-pulse")
def _():
    f = Fig(560, 318, "Above, three hills on a line of cells. The right one is half a sine wave from cell 50 to 58. The middle one stands near cell 37 with small waves behind it, and the left one near cell 7 with a longer tail. Below, two clean hills of the same form, at 54 and at 19.")

    def hill(s):
        return math.sin(math.pi * s / 8) if 0 <= s <= 8 else 0.0

    def run(r, steps, cells=110):
        e = [hill(i - 50) for i in range(cells + 1)]
        h = [hill(i + 0.5 - 50 + r / 2) for i in range(cells)]
        for _ in range(steps):
            for i in range(1, cells):
                e[i] += r * (h[i] - h[i - 1])
            for i in range(cells):
                h[i] += r * (e[i + 1] - e[i])
        return e

    for y, tall, r, times, name in ((22, 130, 0.5, (0, 35, 95), "half a cell a step"), (188, 88, 1.0, (0, 35), "one cell a step")):
        ax = _Open(f, (46, y, 494, tall), (0, 62), (-0.24, 1.12) if r < 1 else (-0.1, 1.12))
        f.line(ax.X(0), ax.Y(0), ax.X(62), ax.Y(0), "ink", 1.4)
        for v in (0, 1):
            f.line(ax.X(0) - 5, ax.Y(v), ax.X(0), ax.Y(v), "ink", 1.4)
            f.text(ax.X(0) - 9, ax.Y(v) + 1, str(v), "ink", 13, "end")
        f.line(ax.X(0), ax.Y(-0.1), ax.X(0), ax.Y(1.12), "ink", 1.4)
        for t in times:
            e = run(r, t)
            colour = "muted" if t == 0 else "path" if r < 1 else "done"
            f.poly([(ax.X(i), ax.Y(e[i])) for i in range(63)], colour, None, 2.6)
            place = 54 - r * t
            f.text(ax.X(place) + (26 if t else 28), ax.Y(0.86), f"n = {t}", "ink", 13.5, "start")
        f.text(ax.X(27) if r < 1 else ax.X(36), ax.Y(1.06), name, "path" if r < 1 else "done", 14.5, bold=True)
        if r == 1.0:
            for x in (0, 10, 20, 30, 40, 50, 60):
                f.line(ax.X(x), ax.Y(0), ax.X(x), ax.Y(0) + 5, "ink", 1.4)
                f.text(ax.X(x), ax.Y(0) + 17, str(x), "ink", 13)
            f.text(ax.X(31), ax.Y(0) + 36, "cell", "ink", 13.5)
    return f


# -- 16.8 mixed practice ----------------------------------------------------


@figure("vm-start")
def _():
    f = Fig(290, 262, "Time runs upwards in minutes, the place behind the start to the right from 0 to 400 metres. A straight line, the border, rises from 0 at the start to 640 seconds at 400 metres. Kim stands at 300 metres until 8 minutes and then goes to the line, which is reached after 10 minutes.")
    ax = _Open(f, (40, 14, 236, 196), (0, 420), (0, 860))
    f.poly([(ax.X(x), ax.Y(t)) for x, t in ((0, 0), (400, 640), (400, 0))], "muted", "muted", 0, closed=True)
    f.line(ax.X(0), ax.Y(0), ax.X(420), ax.Y(0), "ink", 1.5)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(860), "ink", 1.5)
    f.line(ax.X(0), ax.Y(0), ax.X(400), ax.Y(640), "warn", 3)
    f.line(ax.X(400), ax.Y(640), ax.X(0), ax.Y(800), "muted", 1.6, dash=True)
    _tip(f, ax.X(300), ax.Y(0), ax.X(300), ax.Y(470), "path", 3)
    _tip(f, ax.X(300), ax.Y(480), ax.X(4), ax.Y(598), "path", 3)
    f.dot(ax.X(300), ax.Y(480), "path", 4.5)
    for t in (0, 240, 480, 600, 800):
        f.text(ax.X(0) - 7, ax.Y(t) + 1, str(t // 60) if t < 800 else "13", "ink", 12.5, "end")
    for x in (0, 100, 200, 300, 400):
        f.line(ax.X(x), ax.Y(0), ax.X(x), ax.Y(0) + 5, "ink", 1.4)
        f.text(ax.X(x), ax.Y(0) + 17, str(x), "ink", 12.5)
    f.text(158, 248, "metres behind the start", "ink", 13)
    f.text(ax.X(0) + 5, ax.Y(840), "minutes", "ink", 12.5, "start")
    f.text(ax.X(309), ax.Y(300), "Kim", "path", 13.5, "start", bold=True)
    f.text(ax.X(140), ax.Y(330), "border", "warn", 13.5, "end", bold=True)
    f.text(ax.X(235), ax.Y(615), "running", "ink", 13)
    f.text(ax.X(225), ax.Y(90), "standing", "ink", 13)
    return f


@figure("vm-six")
def _():
    f = Fig(560, 420, "Six fields of arrows. 1: straight out of the middle, longer outwards. 2: round the middle, longer outwards. 3: a saddle, out to the left and right and in from above and below. 4: level arrows, to the right above and to the left below, longer away from the middle line. 5: all to the right, longer towards the right. 6: straight out of the middle, shorter outwards.")
    fields = [lambda x, y: (x, y), lambda x, y: (-y, x), lambda x, y: (x, -y), lambda x, y: (y, 0.0), lambda x, y: (0.62 * (x + 2), 0.0), lambda x, y: (1.3 * x / (x * x + y * y), 1.3 * y / (x * x + y * y))]
    for k, field in enumerate(fields):
        ox, oy = 12 + 184 * (k % 3), 14 + 206 * (k // 3)
        f.rect(ox, oy, 168, 168, "muted", None, 1.2)
        ax = _Open(f, (ox + 4, oy + 4, 160, 160), (-2, 2), (-2, 2))
        places = [(x, y) for x in (-1.3, -0.45, 0.45, 1.3) for y in (-1.3, -0.45, 0.45, 1.3)]
        if k in (3, 4):
            places = [(x, y) for x in ((-1.2, 0.0, 1.2) if k == 3 else (-1.75, -0.9, 0.35)) for y in (-1.5, -1.0, -0.5, 0.5, 1.0, 1.5)]
        for x, y in places:
            u, v = field(x, y)
            s = 0.62 if k in (3, 4) else 0.46
            x0, y0, x1, y1 = ax.X(x), ax.Y(y), ax.X(x + s * u), ax.Y(y + s * v)
            if k == 3:
                x0, x1 = x0 - (x1 - x0) / 2, x1 - (x1 - x0) / 2
            f.dot(x0, y0, "path", 2)
            _tip(f, x0, y0, x1, y1, "path", 2.0, 6)
        f.text(ox + 84, oy + 184, str(k + 1), "ink", 15, bold=True)
    return f


@figure("vm-hose")
def _():
    f = Fig(290, 176, "Two hoses. On the left, arrows come from all sides towards the opening and stay equally long on a circle round it. On the right, a narrow jet of long arrows leaves the opening in one direction and widens slowly.")
    for cx, name in ((72, "in"), (218, "out")):
        f.poly([(cx - 9, 160), (cx - 9, 104), (cx + 9, 104), (cx + 9, 160)], "ink", "muted", 2, closed=False)
        f.text(cx, 18, name, "path" if name == "in" else "active", 15, bold=True)
    for k in range(11):
        a = math.radians(-48 + 27.6 * k)
        c, s = math.cos(a), math.sin(a)
        if s < -0.72:
            continue
        _tip(f, 72 + 58 * c, 100 - 58 * s, 72 + 30 * c, 100 - 30 * s, "path", 2.4, 7)
    f.poly([(209, 104), (194, 34), (242, 34), (227, 104)], "active", "active", 0, closed=True)
    for a, tall in ((-9, 58), (0, 66), (9, 58)):
        _tip(f, 218 + 0.6 * a, 98, 218 + 1.7 * a, 98 - tall, "active", 2.8, 8)
    f.circle(72, 100, 44, "done", None, 1.6, dash=True)
    f.circle(218, 100, 44, "done", None, 1.6, dash=True)
    f.poly([(64, 150), (64, 104), (80, 104), (80, 150)], "muted", "muted", 0, closed=True)
    f.poly([(210, 150), (210, 104), (226, 104), (226, 150)], "muted", "muted", 0, closed=True)
    return f


@figure("vm-cow")
def _():
    f = Fig(290, 236, "A tree in the middle with circles round it, on each of which the height in volts is the same, close together near the tree. On the left a cow stands with its head towards the tree, across three circles. On the right a cow stands along a circle.")
    cx, cy = 146, 112
    for r in (22, 28, 36, 50, 72, 104):
        f.circle(cx, cy, r, "warn", None, 1.6)
    f.circle(cx, cy, 9, "done", "done", 2)
    f.poly([(cx - 88, cy - 9), (cx - 48, cy - 9), (cx - 48, cy + 9), (cx - 88, cy + 9)], "ink", "muted", 2.2, closed=True)
    f.circle(cx - 41, cy, 6, "ink", "muted", 2.2)
    for x in (cx - 84, cx - 52):
        for y in (cy - 9, cy + 9):
            f.dot(x, y, "path", 4)
    f.poly([(cx + 63, cy - 20), (cx + 81, cy - 20), (cx + 81, cy + 20), (cx + 63, cy + 20)], "ink", "muted", 2.2, closed=True)
    f.circle(cx + 72, cy - 27, 6, "ink", "muted", 2.2)
    for x in (cx + 64, cx + 80):
        for y in (cy - 16, cy + 16):
            f.dot(x, y, "path", 4)
    f.text(cx - 74, 229, "7,280 volts", "warn", 13.5, bold=True)
    f.text(cx + 76, 229, "nearly nothing", "done", 13.5, bold=True)
    return f


def _ice(x):
    """Surface and bed of the glacier: x in km from the top."""
    top = 1.62 - 0.155 * x - 0.0028 * x * x
    return top, top - 0.4 * min(1.0, (x + 0.35) / 1.2) ** 0.5 * min(1.0, (9.02 - x) / 0.9) ** 0.5


def _icebody(f, ax):
    xs = [0.05 * k for k in range(181)]
    f.poly([(ax.X(x), ax.Y(_ice(x)[0])) for x in xs] + [(ax.X(x), ax.Y(_ice(x)[1])) for x in reversed(xs)], "path", "path", 1.6, closed=True)
    f.poly([(ax.X(-0.4), ax.Y(_ice(0)[1] + 0.32))] + [(ax.X(x), ax.Y(_ice(x)[1])) for x in xs] + [(ax.X(9.7), ax.Y(_ice(9)[1] - 0.1))], "ink", None, 2.2, closed=False)


@figure("vm-glacier")
def _():
    f = Fig(560, 270, "A glacier seen from the side, flowing down to the right. Over the first 6 kilometres arrows come down onto it, over the last 3 kilometres longer arrows go up from it. A dashed line marks the snow line between them.")
    ax = _Open(f, (24, 16, 512, 210), (-0.4, 9.8), (-0.45, 2.1))
    _icebody(f, ax)
    for x in (0.5, 1.3, 2.1, 2.9, 3.7, 4.5, 5.3):
        y = _ice(x)[0]
        _tip(f, ax.X(x), ax.Y(y) - 38, ax.X(x), ax.Y(y) - 8, "done", 2.6, 8)
    for x in (6.5, 7.2, 7.9, 8.6):
        y = _ice(x)[0]
        _tip(f, ax.X(x), ax.Y(y) - 6, ax.X(x), ax.Y(y) - 56, "warn", 2.6, 8)
    f.line(ax.X(6), ax.Y(_ice(6)[1]) + 10, ax.X(6), ax.Y(_ice(6)[0]) - 74, "ink", 1.6, dash=True)
    f.text(ax.X(6), ax.Y(_ice(6)[0]) - 84, "snow line", "ink", 14.5, bold=True)
    f.text(ax.X(3.5), ax.Y(_ice(3.5)[0]) - 60, "1.2 m a year", "done", 14.5, bold=True)
    f.text(ax.X(7.85), ax.Y(_ice(7.8)[0]) - 78, "melts", "warn", 14.5, bold=True)
    _tip(f, ax.X(2.6), ax.Y(_ice(2.6)[0] - 0.2), ax.X(3.6), ax.Y(_ice(3.6)[0] - 0.2), "ink", 3, 10)
    y = 246
    f.line(ax.X(0), y, ax.X(9), y, "ink", 1.4)
    for x in (0, 6, 9):
        f.line(ax.X(x), y - 5, ax.X(x), y + 5, "ink", 1.4)
    f.text(ax.X(3), y + 15, "6 km", "ink", 14)
    f.text(ax.X(7.5), y + 15, "3 km", "ink", 14)
    return f


@figure("vm-rucksack")
def _():
    f = Fig(290, 186, "The glacier from the side with three lines through the ice. The one that begins near the top runs deep and comes out near the end. The one that begins 3 kilometres above the snow line comes out 1.5 kilometres below it. The one that begins just above the snow line comes out just below it.")
    ax = _Open(f, (8, 10, 274, 150), (-0.4, 9.8), (-0.45, 1.95))
    _icebody(f, ax)
    f.line(ax.X(6), ax.Y(_ice(6)[1]) + 8, ax.X(6), ax.Y(_ice(6)[0]) - 34, "ink", 1.6, dash=True)

    def flow(x):
        return 1.2 * x if x <= 6 else 7.2 - 2.4 * (x - 6)

    for x0, colour in ((1.0, "muted"), (3.0, "warn"), (5.0, "muted")):
        q = flow(x0)
        end = 6 + (7.2 - q) / 2.4
        pts = []
        for k in range(121):
            x = x0 + (end - x0) * k / 120
            top, low = _ice(x)
            pts.append((ax.X(x), ax.Y(low + (top - low) * min(1.0, q / flow(x)))))
        f.poly(pts, colour if colour == "warn" else "ink", None, 3 if colour == "warn" else 1.8, closed=False)
        _mark(f, pts, 0.55, colour if colour == "warn" else "ink", 8, 2.4)
        for p in (pts[0], pts[-1]):
            f.dot(*p, colour if colour == "warn" else "ink", 4)
    f.text(ax.X(3.0) + 4, ax.Y(_ice(3.0)[0]) - 16, "lost", "warn", 13.5, "start", bold=True)
    f.text(ax.X(7.5) + 6, ax.Y(_ice(7.5)[0]) - 14, "found", "warn", 13.5, "start", bold=True)
    f.text(ax.X(6), ax.Y(_ice(6)[0]) - 43, "snow line", "ink", 13)
    f.text(ax.X(4.5), 176, "3 km above, 1.5 km below", "ink", 13.5)
    return f


_RIM = {(i, j): 5 * (1 - i / 4) * (1 - j / 4) + 2 * (i / 4) * (1 - j / 4) + 5 * (i / 4) * (j / 4) + 2 * (1 - i / 4) * (j / 4) for i in range(5) for j in range(5)}


def _netting(f, x0, y0, step, inner):
    for k in range(5):
        for seg in ((x0 + k * step, y0, x0 + k * step, y0 + 4 * step), (x0, y0 + k * step, x0 + 4 * step, y0 + k * step)):
            f.line(*seg, "ink" if k in (0, 4) else "muted", 3 if k in (0, 4) else 1.6)
    for (i, j), z in _RIM.items():
        x, y = x0 + i * step, y0 + j * step
        inside = 0 < i < 4 and 0 < j < 4
        name = f"{z:.3f}".rstrip("0").rstrip(".")
        colour = "path" if inside else "ink"
        w = 14 if inside and not inner else 5 + 4.3 * len(name)
        f.rect(x - w, y - 11, 2 * w, 22, colour, None, 1.4, r=5)
        f.out[-1] = f.out[-1].replace("f-none", "f-surface")
        f.text(x, y + 1, name if inner or not inside else "?", colour, 13.5, bold=inside)


@figure("vm-net")
def _():
    f = Fig(400, 330, "A square net of five by five knots from above. The corners are at 5, 2, 5 and 2 metres, and along each side the heights change by steps of three quarters of a metre: 5, 4.25, 3.5, 2.75, 2. The nine inner knots carry question marks.")
    _netting(f, 48, 25, 70, False)
    return f


@figure("vm-netted")
def _():
    f = Fig(290, 276, "The same net with the heights of the nine inner knots: 3.875, 3.5, 3.125 in the first row, 3.5 three times in the second, and 3.125, 3.5, 3.875 in the third.")
    _netting(f, 29, 20, 58, True)
    return f


@figure("vm-bust")
def _():
    f = Fig(290, 250, "A pyramid with a right angle at one corner, seen from the front. Short arrows point down, to the left and to the back from its three faces with right angles, and one long arrow points out of the slanted face.")
    see = _see(92, 172, 29, 0.62, 0.42, 0.86)
    corners = [(0, 0, 0), (6, 0, 0), (0, 6, 0), (0, 0, 3)]
    o, a, b, c = (see(*p) for p in corners)
    f.poly([a, b, c], "path", "path", 2.4, closed=True)
    for p in (a, b, c):
        f.line(*o, *p, "ink", 1.6, dash=True)
    for start, arrow, colour in (((2, 2, 0), (0, 0, -1.8 * 1.6), "done"), ((2, 0, 1), (0, -0.9 * 1.6, 0), "done"), ((0, 2, 1), (-0.9 * 1.6, 0, 0), "done"), ((2, 2, 1), (0.9 * 1.6, 0.9 * 1.6, 1.8 * 1.6), "warn")):
        p, q = see(*start), see(*(s + d for s, d in zip(start, arrow)))
        f.dot(*p, colour, 3)
        _tip(f, *p, *q, colour, 3, 9)
    return f


@figure("vm-flight")
def _():
    f = Fig(560, 300, "A box of dashed lines over a landfill, seen at an angle. Wind arrows go in through the left wall and out through the right one. From the ground a widening plume runs to the right wall, where it makes a shaded patch. A spiral line shows the way of the plane round the box.")

    def at(x, y, z):
        px, py = 60 + 40 * x + 17 * y, 262 - 14 * y - 40 * z
        return px, py

    ground = [at(0, 0, 0), at(9, 0, 0), at(9, 6, 0), at(0, 6, 0)]
    f.poly(ground, "muted", "muted", 1.4, closed=True)
    for z in (0.9, 1.8, 2.7, 3.6):
        f.poly([at(0, 0, z), at(9, 0, z), at(9, 6, z), at(0, 6, z)], "ink", None, 1.3, closed=True, dash=True)
    for x, y in ((0, 0), (9, 0), (9, 6), (0, 6)):
        f.line(*at(x, y, 0), *at(x, y, 3.6), "ink", 1.3, dash=True)
    f.poly([at(9, 1.4, 0), at(9, 4.6, 0), at(9, 4.6, 2.3), at(9, 1.4, 2.3)], "warn", "warn", 1.6, closed=True)
    f.poly([at(3.4, 3, 0.05), at(9, 1.4, 0.0), at(9, 1.4, 2.3)], "warn", "warn", 0, closed=True)
    f.poly([at(3.4, 3, 0.05), at(9, 4.6, 2.3), at(9, 1.4, 2.3)], "warn", "warn", 0, closed=True)
    f.dot(*at(3.4, 3, 0.05), "warn", 5)
    f.text(at(3.4, 3, 0)[0] - 13, at(3.4, 3, 0)[1] + 2, "leak", "warn", 14.5, "end", bold=True)
    for y, z in ((1.0, 0.6), (3.0, 1.7), (5.0, 2.8)):
        x0, y0 = at(-1.45, y, z)
        _tip(f, x0, y0, x0 + 46, y0, "path", 3, 9)
        x0, y0 = at(9.15, y, z)
        _tip(f, x0, y0, x0 + 46, y0, "path", 3, 9)
    f.text(at(-1.5, 5, 3.5)[0] + 14, at(0, 5, 3.4)[1] - 6, "wind", "path", 14.5, bold=True)
    x, y = at(4.4, 0, 3.6)
    f.poly([(x - 15, y), (x + 13, y - 1), (x + 17, y - 4), (x - 11, y - 5), (x - 16, y - 11)], "ink", "solid-ink", 2.2, closed=True)
    f.line(x - 1, y - 2, x - 9, y + 10, "ink", 3)
    f.line(x + 1, y - 4, x + 5, y - 14, "ink", 2.4)
    return f


@figure("vm-ring")
def _():
    f = Fig(290, 236, "A large dashed ring with short arrows along it, and in its middle a small ring with long arrows along it, all against the clock. Four arrows point inwards from the large ring to the small one.")
    cx, cy = 145, 118
    f.circle(cx, cy, 104, "path", None, 2.2, dash=True)
    f.circle(cx, cy, 30, "warn", None, 2.6)
    for k in range(6):
        a = math.radians(60 * k + 12)
        x, y = cx + 104 * math.cos(a), cy - 104 * math.sin(a)
        _tip(f, x, y, x - 11 * math.sin(a), y - 11 * math.cos(a), "path", 3, 7)
    for k in range(3):
        a = math.radians(120 * k + 30)
        x, y = cx + 30 * math.cos(a), cy - 30 * math.sin(a)
        _tip(f, x, y, x - 46 * math.sin(a), y - 46 * math.cos(a), "warn", 3.2, 9)
    for k in range(4):
        a = math.radians(90 * k + 74)
        _tip(f, cx + 94 * math.cos(a), cy - 94 * math.sin(a), cx + 70 * math.cos(a), cy - 70 * math.sin(a), "muted", 2.4, 7)
    f.text(cx, cy + 1, "50 km", "ink", 13)
    f.text(cx - 100, 228, "400 km", "ink", 13, "start")
    return f


@figure("vm-river")
def _():
    f = Fig(290, 226, "How deep the bed has sunk, against the distance from the dam up to 60 kilometres. After 10, 20 and 30 years it is 1, 2 and 3 metres at the dam, and less and less further down.")
    ax = _Open(f, (40, 26, 238, 148), (0, 60), (-3.3, 0.25))
    f.line(ax.X(0), ax.Y(0), ax.X(60), ax.Y(0), "ink", 1.6, dash=True)
    f.poly([(ax.X(x / 2), ax.Y(-3 * math.exp(-x / 40))) for x in range(121)] + [(ax.X(60), ax.Y(-3.3)), (ax.X(0), ax.Y(-3.3))], "warn", "warn", 0, closed=True)
    for years, width in ((10, 1.8), (20, 2.2), (30, 3)):
        f.poly([(ax.X(x / 2), ax.Y(-0.1 * years * math.exp(-x / 40))) for x in range(121)], "warn", None, width, closed=False)
    f.rect(ax.X(0) - 9, ax.Y(0.25) - 8, 9, ax.Y(-3.3) - ax.Y(0.25) + 8, "ink", "muted", 1.6)
    for d in (1, 2, 3):
        f.text(ax.X(0) - 13, ax.Y(-d) + 1, f"{d} m", "ink", 12.5, "end")
    for x in (0, 10, 20, 40, 60):
        f.line(ax.X(x), ax.Y(-3.3), ax.X(x), ax.Y(-3.3) + 5, "ink", 1.4)
        f.text(ax.X(x), ax.Y(-3.3) + 17, str(x), "ink", 12.5)
    f.line(ax.X(10), ax.Y(0.2), ax.X(10), ax.Y(-3 * math.exp(-0.5)), "path", 3)
    f.line(ax.X(10) - 12, ax.Y(0.2), ax.X(10) + 12, ax.Y(0.2), "path", 3.4)
    f.text(ax.X(10) + 6, ax.Y(0.2) - 11, "bridge", "path", 13.5, "start", bold=True)
    f.text(ax.X(26), ax.Y(-1.5), "30 years", "warn", 13.5, "start", bold=True)
    f.text(160, 218, "kilometres below the dam", "ink", 13)
    return f


@figure("vm-line")
def _():
    f = Fig(290, 236, "The field at the ground against the distance to the side, from 0 to 30 metres. The curve of the cable begins at 27 and falls below that of the wires at 3.6 metres. The curve of the wires begins at 4 and falls slowly.")
    ax = _Open(f, (40, 14, 238, 170), (0, 30), (0, 28))
    f.line(ax.X(0), ax.Y(0), ax.X(30), ax.Y(0), "ink", 1.5)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(28), "ink", 1.5)
    f.poly([(ax.X(x / 10), ax.Y(60 / (2.25 + x * x / 100))) for x in range(301)], "warn", None, 3, closed=False)
    f.poly([(ax.X(x / 10), ax.Y(1600 / (400 + x * x / 100))) for x in range(301)], "path", None, 3, closed=False)
    f.line(ax.X(3.64), ax.Y(0), ax.X(3.64), ax.Y(11), "ink", 1.5, dash=True)
    f.text(ax.X(3.64) + 4, ax.Y(12.2), "3.6 m", "ink", 13, "start")
    for v in (0, 10, 20):
        f.text(ax.X(0) - 7, ax.Y(v) + 1, str(v), "ink", 12.5, "end")
    for x in (0, 10, 20, 30):
        f.line(ax.X(x), ax.Y(0), ax.X(x), ax.Y(0) + 5, "ink", 1.4)
        f.text(ax.X(x), ax.Y(0) + 17, str(x), "ink", 12.5)
    f.text(ax.X(2.4), ax.Y(23), "cable in the ground", "warn", 13.5, "start", bold=True)
    f.text(ax.X(17), ax.Y(5.6), "wires in the air", "path", 13.5, "middle", bold=True)
    f.text(158, 229, "metres to the side", "ink", 13)
    return f


@figure("vm-cube")
def _():
    f = Fig(290, 134, "Three shadows of the same cube, equally large in scale: a square of 100, a rectangle of 141 and a regular hexagon of 173 square centimetres.")
    s = 62
    f.rect(44 - s / 2, 56 - s / 2, s, s, "path", "path", 2.4)
    w = s * math.sqrt(2)
    f.rect(140 - w / 2, 56 - s / 2, w, s, "path", "path", 2.4)
    f.line(140, 56 - s / 2, 140, 56 + s / 2, "path", 1.8)
    r = s * math.sqrt(2 / 3)
    hexagon = [(240 + r * math.cos(math.radians(60 * k + 30)), 56 - r * math.sin(math.radians(60 * k + 30))) for k in range(6)]
    f.poly(hexagon, "path", "path", 2.4, closed=True)
    for k in (0, 2, 4):
        f.line(240, 56, *hexagon[k], "path", 1.8)
    for x, name in ((44, "100"), (140, "141"), (240, "173")):
        f.text(x, 124, name, "ink", 14.5, bold=True)
    return f


@figure("vm-gravity")
def _():
    f = Fig(290, 258, "Five measured points along the middle row: 16, 53, 116, 53, 16 at 20 and 10 metres to the left, 0, and 10 and 20 metres to the right, on a bell-shaped curve. Below the ground a round cave with its middle at a depth of 12 metres.")
    ax = _Open(f, (34, 12, 246, 118), (-26, 26), (0, 122))
    f.line(ax.X(-26), ax.Y(0), ax.X(26), ax.Y(0), "ink", 2)
    m = 116 * 145.8
    f.poly([(ax.X(x / 4), ax.Y(m * 12.07 / ((x / 4) ** 2 + 145.8) ** 1.5)) for x in range(-104, 105)], "path", None, 2.8, closed=False)
    for x, v in ((-20, 16), (-10, 53), (0, 116), (10, 53), (20, 16)):
        f.dot(ax.X(x), ax.Y(v), "warn", 4.8)
        f.text(ax.X(x) + (9 if x >= 0 else -9), ax.Y(v) - 7, str(v), "warn", 13, "start" if x >= 0 else "end", bold=True)
        f.line(ax.X(x), ax.Y(0), ax.X(x), ax.Y(0) + 5, "ink", 1.4)
        f.text(ax.X(x), ax.Y(0) + 16, str(x).replace("-", "−"), "ink", 12.5)
    scale = 246 / 52
    y = ax.Y(0) + 12.07 * scale
    f.rect(ax.X(-26), ax.Y(0) + 26, 246, 96, "muted", "muted", 0)
    y += 26
    f.circle(ax.X(0), y, 6.2 * scale, "ink", None, 2)
    f.out[-1] = f.out[-1].replace("f-none", "f-surface")
    f.text(ax.X(0), y + 1, "cave", "ink", 13.5)
    f.text(ax.X(16), y + 1, "limestone", "ink", 13.5)
    f.line(ax.X(-10), ax.Y(0) + 27, ax.X(-10), y, "ink", 1.6)
    for v in (ax.Y(0) + 27, y):
        f.line(ax.X(-10) - 5, v, ax.X(-10) + 5, v, "ink", 1.6)
    f.text(ax.X(-10) - 8, y - 28, "12 m", "ink", 13.5, "end")
    return f


@figure("vm-drone")
def _():
    f = Fig(290, 250, "A tube of air through a rotor. It is wide above, where the air is at rest, and narrows downwards. Arrows inside it get longer: 0 far above, v at the rotor, 2v far below.")

    def half(y):
        v = 1 + math.tanh((y - 112) / 42)
        return 44 / math.sqrt(0.16 + 0.84 * v)

    ys = list(range(24, 238, 3))
    left = [(140 - half(y), y) for y in ys]
    right = [(140 + half(y), y) for y in ys]
    f.poly(left + right[::-1], "path", "path", 0, closed=True)
    f.poly(left, "path", None, 2.2, closed=False)
    f.poly(right, "path", None, 2.2, closed=False)
    f.line(96, 112, 184, 112, "ink", 4)
    f.rect(133, 100, 14, 12, "ink", "muted", 1.8)
    for y0, size in ((60, 9), (118, 32), (182, 52)):
        for x in (122, 158):
            _tip(f, x, y0, x, y0 + size, "active", 3, 8)
    for y, name in ((34, "at rest"), (112, "v"), (206, "2v")):
        f.text(246 if y > 40 else 140, y + 1, name, "ink", 15, bold=y > 40)
    return f


@figure("vm-scan")
def _():
    f = Fig(560, 264, "A cut through a long coil. Above and below, a row of wires. Between them level parallel lines run to the right. At both mouths the lines spread apart and bend away from the axis.")

    def field(x, y):
        out = [0.0, 0.0]
        for k in range(24):
            xk = -2.3 + 4.6 * k / 23
            for yk, s in ((0.62, -1), (-0.62, 1)):
                dx, dy = x - xk, y - yk
                r2 = dx * dx + dy * dy + 1e-3
                out[0] += -s * -dy / r2
                out[1] += -s * dx / r2
        return out[0], out[1]

    ax = _Open(f, (10, 10, 540, 244), (-4.5, 4.5), (-2.03, 2.03))
    for y0 in (-0.4, -0.2, 0.0, 0.2, 0.4):
        ahead = _trace(field, (0.0, y0), 0.03, 260, lambda x, y: abs(x) > 4.4 or abs(y) > 1.95)
        back = [(-x, y) for x, y in ahead]
        pts = [(ax.X(x), ax.Y(y)) for x, y in back[::-1] + ahead[1:]]
        f.poly(pts, "path", None, 2.1, closed=False)
        _mark(f, pts, 0.5 + 0.02 * (1 if y0 in (0.2, -0.2) else 0), "path", 8, 2.1)
        _mark(f, pts, 0.93, "path", 8, 2.1)
    for k in range(24):
        x = -2.3 + 4.6 * k / 23
        _towards(f, ax.X(x), ax.Y(0.68), "warn", 5)
        _away(f, ax.X(x), ax.Y(-0.68), "warn", 5)
    f.text(ax.X(0), ax.Y(0.98), "coil", "warn", 14.5, bold=True)
    f.text(ax.X(3.15), ax.Y(0.3), "mouth", "ink", 14.5, bold=True)
    return f


@figure("vm-even")
def _():
    f = Fig(290, 214, "Four curves of the temperature along a bar with a hot left end: a steep one first, then flatter ones, and at last a level line. All have the same area below them.")
    ax = _Open(f, (24, 14, 252, 160), (0, 1), (0, 1.06))
    f.line(ax.X(0), ax.Y(0), ax.X(1), ax.Y(0), "ink", 1.5)
    f.line(ax.X(0), ax.Y(0), ax.X(0), ax.Y(1.06), "ink", 1.5)

    def u(x, t):
        # a block of height 1 on [0, 0.3], in pure shapes of a wrapped bar
        total = 0.3
        for n in range(1, 60):
            total += 2 * math.sin(0.3 * n * math.pi) / (n * math.pi) * math.cos(n * math.pi * x) * math.exp(-n * n * math.pi ** 2 * t)
        return total

    for t, colour, width in ((0.002, "warn", 3), (0.02, "active", 2.8), (0.09, "path", 2.8), (0.8, "ink", 2.4)):
        f.poly([(ax.X(k / 120), ax.Y(u(k / 120, t))) for k in range(121)], colour, None, width, closed=False)
    f.text(ax.X(0.42), ax.Y(0.88), "first", "warn", 13.5, bold=True)
    f.text(ax.X(0.9), ax.Y(0.38), "last", "ink", 13.5, bold=True)
    f.text(150, 200, "along the bar", "ink", 13)
    return f


@figure("vm-lake")
def _():
    f = Fig(560, 236, "A long lake from the side at three moments. In the first the water is high at the left end and low at the right. In the second it is level. In the third it is low at the left and high at the right. All three lines cross in the middle.")
    left, right, base = 40, 520, 84
    mid = (left + right) / 2
    f.poly([(left, base), (left, 196), (right, 196), (right, base)], "path", "path", 0, closed=True)
    f.poly([(left - 22, base - 56), (left, base - 56), (left, 198), (right, 198), (right, base - 56), (right + 22, base - 56)], "ink", None, 3, closed=False)
    for size, colour, dash in ((40, "path", False), (0, "ink", True), (-40, "warn", False)):
        f.poly([(left + (right - left) * k / 80, base - size * math.cos(math.pi * k / 80)) for k in range(81)], colour, None, 3 if size else 1.8, closed=False, dash=dash)
    f.dot(mid, base, "ink", 5)
    f.text(left + 12, base - 54, "now", "path", 14.5, "start", bold=True)
    f.text(right - 12, base - 54, "half a breath later", "warn", 14.5, "end", bold=True)
    y = 140
    f.line(mid - 58, y, mid + 58, y, "active", 3.2)
    _tip(f, mid, y, mid + 60, y, "active", 3.2, 10)
    _tip(f, mid, y, mid - 60, y, "active", 3.2, 10)
    for x in (left + 60, right - 60):
        _tip(f, x, y, x + 15, y, "active", 2.8, 7)
        _tip(f, x, y, x - 15, y, "active", 2.8, 7)
    f.text(mid, 172, "the water goes to and fro", "ink", 14)
    f.text(left, 218, "x = 0", "ink", 14)
    f.text(right, 218, "x = L", "ink", 14)
    return f


# -- 16.9 paper lab ---------------------------------------------------------


def _mended(rows, cols, rim, bump):
    """Each inner pixel times 4 minus its neighbours is `bump`. Rim values from `rim(i, j)`. Over-relaxed rounds."""
    v = {(i, j): 0.0 for i in range(1, rows + 1) for j in range(1, cols + 1)}
    for _ in range(260):
        for i, j in v:
            near = ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1))
            v[i, j] += 1.7 * ((sum(v[q] if q in v else rim(*q) for q in near) + bump(i, j)) / 4 - v[i, j])
    return v


def _pixel(f, x, y, s, text, colour="ink", fill="muted", bold=False, size=14):
    f.rect(x, y, s, s, "ink", fill, 1.3)
    if text:
        f.text(x + s / 2, y + s / 2 + 1, text, colour, size, bold=bold)


@figure("lab16-hole")
def _():
    f = Fig(290, 236, "A square hole of four unknown pixels: a and b above, c and d below. Around it the known ones: above 60 and 90, on the right 110 and 130, below 100 and 150, on the left 40 and 80.")
    s, ox, oy = 52, 41, 14
    known = {(0, 1): "60", (0, 2): "90", (1, 3): "110", (2, 3): "130", (3, 1): "100", (3, 2): "150", (1, 0): "40", (2, 0): "80"}
    for (i, j), text in known.items():
        _pixel(f, ox + s * j, oy + s * i, s, text)
    for (i, j), text in {(1, 1): "a", (1, 2): "b", (2, 1): "c", (2, 2): "d"}.items():
        _pixel(f, ox + s * j, oy + s * i, s, text, "active", "active", True, 18)
    f.rect(ox + s, oy + s, 2 * s, 2 * s, "active", None, 3)
    return f


@figure("lab16-seam")
def _():
    f = Fig(290, 144, "Two pictures of dots. Left: a dark bird with spread wings and a light rectangle of its own sky around it, lying in a sky that gets darker downwards. Right: the same bird in the darkening sky without any rectangle.")
    rows, cols, step = 16, 19, 7.4
    bird = {}
    for j in range(3, 16):
        wing = 6 - round(2.6 * math.sin(abs(j - 9) / 6 * math.pi) - 0.6 * (abs(j - 9) == 6))
        for i in (wing, wing + 1):
            bird[i, j] = 1
    for i, j in ((7, 8), (7, 9), (7, 10), (8, 8), (8, 9), (8, 10), (9, 9), (10, 9), (11, 8), (11, 9), (11, 10)):
        bird[i, j] = 1
    morning = lambda i, j: 0.62 if (i, j) in bird else 0.10  # noqa: E731
    evening = lambda i, j: 0.16 + 0.014 * i  # noqa: E731
    inside = lambda i, j: 2 <= i <= 13 and 1 <= j <= 17  # noqa: E731
    top, left = 2, 1
    bump = lambda i, j: 4 * morning(i + top - 1, j + left - 1) - sum(morning(i + top - 1 + a, j + left - 1 + b) for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0)))  # noqa: E731
    new = _mended(12, 17, lambda i, j: evening(i + top - 1, j + left - 1), bump)
    panels = [lambda i, j: morning(i, j) if inside(i, j) else evening(i, j), lambda i, j: new[i - top + 1, j - left + 1] if inside(i, j) else evening(i, j)]
    for k, shade in enumerate(panels):
        ox = 3 + 144 * k
        f.rect(ox, 3, cols * step, rows * step, "muted", None, 1)
        for i in range(rows):
            for j in range(cols):
                f.dot(ox + (j + 0.5) * step, 3 + (i + 0.5) * step, "ink", max(0.6, 4.2 * math.sqrt(min(1, max(0, shade(i, j))) / 1.05)))
        f.text(ox + cols * step / 2, 133, ("copied", "cloned")[k], "ink", 13.5)
    return f


@figure("lab16-strip")
def _():
    f = Fig(290, 270, "Five pixels in a row. The source runs from 200 over 210, 230 and 215 to 220. Below it lies a straight line of misses from minus 150 to minus 140. The sum of the two runs from 50 over 62.5, 85 and 72.5 to 80.")
    ax = _Open(f, (38, 14, 240, 214), (0, 4), (0, 250))
    for y in (0, 50, 100, 150, 200, 250):
        f.line(ax.X(0), ax.Y(y), ax.X(4), ax.Y(y), "muted", 0.8)
        f.text(ax.X(0) - 8, ax.Y(y) + 1, str(y), "ink", 12.5, "end")
    old, new = (200, 210, 230, 215, 220), (50, 62.5, 85, 72.5, 80)
    for row, colour in ((old, "compare"), (new, "path")):
        f.poly([(ax.X(k), ax.Y(v)) for k, v in enumerate(row)], colour, None, 2.6, closed=False)
        for k, v in enumerate(row):
            f.dot(ax.X(k), ax.Y(v), colour, 5)
    for k in (0, 1, 2, 3, 4):
        _tip(f, ax.X(k), ax.Y(old[k]) + 8, ax.X(k), ax.Y(new[k]) - 8, "muted", 1.6, 7)
        f.text(ax.X(k), 244, str(k + 1), "ink", 12.5)
    for k in (0, 4):
        f.dot(ax.X(k), ax.Y(new[k]), "warn", 6.5)
    f.text(ax.X(2) + 8, ax.Y(150), "−145", "ink", 13, "start")
    f.text(ax.X(1), ax.Y(236), "source", "compare", 13.5, bold=True)
    f.text(ax.X(1), ax.Y(38), "new row", "path", 13.5, bold=True)
    f.text(158, 261, "pixel", "ink", 13)
    return f


@figure("lab16-bleed")
def _():
    f = Fig(290, 300, "A square of twelve by twelve pixels, each with a dot. Next to the four dark rim pixels on the left the dots are large. Away from them they shrink in all directions and are tiny near the other three sides.")
    n, s, ox, oy = 12, 19.4, 36, 16
    v = _mended(n, n, lambda i, j: 1.0 if j == 0 and 5 <= i <= 8 else 0.0, lambda i, j: 0.0)
    f.rect(ox, oy, n * s, n * s, "muted", None, 1.4)
    for (i, j), share in v.items():
        f.dot(ox + (j - 0.5) * s, oy + (i - 0.5) * s, "warn", max(0.8, 9.4 * math.sqrt(share)))
    for i in range(5, 9):
        f.rect(ox - s, oy + (i - 1) * s, s, s, "ink", "solid-ink", 1)
    for j, text in ((1, "68 %"), (3, "34"), (6, "14"), (9, "6"), (12, "1")):
        f.text(ox + (j - 0.5) * s, 265, text, "ink", 12.5)
    f.text(ox + n * s / 2, 285, "share in the sixth row", "ink", 13)
    return f


@figure("lab16-mixed")
def _():
    f = Fig(290, 300, "Two rows of seven pixels each. Above, the mean: 100, 110, 100, 70, 100, 110, 100, a flat curve. Below, the mix: 100, 120, 100, 20, 100, 120, 100, with a grain twice as high and a deep notch. The old wall is drawn behind both as a dashed line.")
    wall = (100, 120, 100, 120, 100, 120, 100)
    for k, (row, name, colour) in enumerate((((100, 110, 100, 70, 100, 110, 100), "mean of the two", "compare"), ((100, 120, 100, 20, 100, 120, 100), "stronger step wins", "path"))):
        ax = _Open(f, (40, 26 + 142 * k, 236, 104), (0, 6), (10, 130))
        for y in (20, 70, 120):
            f.line(ax.X(0), ax.Y(y), ax.X(6), ax.Y(y), "muted", 0.8)
            f.text(ax.X(0) - 8, ax.Y(y) + 1, str(y), "ink", 12.5, "end")
        f.poly([(ax.X(i), ax.Y(v)) for i, v in enumerate(wall)], "muted", None, 1.8, closed=False, dash=True)
        f.poly([(ax.X(i), ax.Y(v)) for i, v in enumerate(row)], colour, None, 2.8, closed=False)
        for i, v in enumerate(row):
            f.dot(ax.X(i), ax.Y(v), colour, 4.6)
        f.text(158, 13 + 142 * k, name, colour, 13.5, bold=True)
    f.text(158, 288, "dashed: the wall", "ink", 13)
    return f


@figure("lab16-loop")
def _():
    f = Fig(250, 216, "A square of four pixels with an arrow on each side. Above, to the right, plus 30. On the right, downwards, plus 40. Below, to the left, minus 40. On the left, upwards, 0. In the middle stands plus 30.")
    p = {"tl": (58, 46), "tr": (192, 46), "br": (192, 170), "bl": (58, 170)}
    for a, b, colour in (("tl", "tr", "compare"), ("tr", "br", "path"), ("br", "bl", "path"), ("bl", "tl", "muted")):
        (x0, y0), (x1, y1) = p[a], p[b]
        q = 24 / math.hypot(x1 - x0, y1 - y0)
        _tip(f, x0 + q * (x1 - x0), y0 + q * (y1 - y0), x1 - q * (x1 - x0), y1 - q * (y1 - y0), colour, 3, 10)
    for x, y in p.values():
        f.rect(x - 15, y - 15, 30, 30, "ink", "muted", 1.4)
    f.text(125, 28, "+30 (wall)", "compare", 13.5, bold=True)
    f.text(212, 108, "+40", "path", 13.5, "start", bold=True)
    f.text(125, 194, "−40 (sheet)", "path", 13.5, bold=True)
    f.text(38, 108, "0", "ink", 13.5, "end")
    f.text(125, 100, "once round:", "ink", 13)
    f.text(125, 119, "+30", "warn", 16, bold=True)
    return f


@figure("lab16-rounds")
def _():
    f = Fig(290, 262, "Both axes logarithmic. The side of the hole runs from 5 to 500 pixels, the rounds from 5 to 200,000. The upper straight line is twice as steep as the lower one. At 244 pixels they stand at 42,000 and 270.")
    ax = _Open(f, (62, 14, 216, 196), (math.log10(5), math.log10(500)), (math.log10(5), math.log10(200000)))
    for v, text in ((10, "10"), (100, "100"), (1000, "1,000"), (10000, "10,000"), (100000, "100,000")):
        y = ax.Y(math.log10(v))
        f.line(ax.X(math.log10(5)), y, ax.X(math.log10(500)), y, "muted", 0.8)
        f.text(56, y + 1, text, "ink", 12.5, "end")
    for v in (5, 20, 100, 500):
        x = ax.X(math.log10(v))
        f.line(x, 210, x, 215, "ink", 1.3)
        f.text(x, 227, str(v), "ink", 12.5)
    f.line(62, 210, 278, 210, "ink", 1.4)
    f.line(62, 14, 62, 210, "ink", 1.4)
    plain = lambda n: math.log(1000) / -math.log(math.cos(math.pi / (n + 1)) ** 2)  # noqa: E731
    beyond = lambda n: math.log(1000) / -math.log(2 / (1 + math.sin(math.pi / (n + 1))) - 1)  # noqa: E731
    for rule, colour, text, dy in ((plain, "warn", "42,000", -12), (beyond, "path", "270", 15)):
        f.poly([(ax.X(math.log10(n)), ax.Y(math.log10(rule(n)))) for n in range(5, 501, 5)], colour, None, 3, closed=False)
        x, y = ax.X(math.log10(244)), ax.Y(math.log10(rule(244)))
        f.dot(x, y, colour, 5)
        f.text(x - 8, y + dy, text, colour, 13.5, "end" if dy < 0 else "start", bold=True)
    f.text(168, 247, "side of the hole in pixels", "ink", 13)
    f.text(70, 26, "rounds", "ink", 13, "start")
    return f


@figure("lab16-ring")
def _():
    f = Fig(290, 268, "Five boxes in a ring: A at the top, then B equals mu H, then the total current C, then D, then E, and back to A. The arrows are labelled curl, curl, time, k, time.")
    names = ("A", "B", "C", "D", "E")
    places = [(145 + 96 * math.sin(2 * math.pi * k / 5), 132 - 100 * math.cos(2 * math.pi * k / 5)) for k in range(5)]
    labels = (("curl (B)", 16, -10, "start"), ("curl (C)", 12, 8, "start"), ("time (A)", 0, 17, "middle"), ("k (E)", -12, 8, "end"), ("time (D)", -16, -10, "end"))
    for k in range(5):
        (x0, y0), (x1, y1) = places[k], places[(k + 1) % 5]
        q = 25 / math.hypot(x1 - x0, y1 - y0)
        _tip(f, x0 + q * (x1 - x0), y0 + q * (y1 - y0), x1 - q * (x1 - x0), y1 - q * (y1 - y0), "path" if "curl" in labels[k][0] else "active", 3, 10)
        text, dx, dy, side = labels[k]
        f.text((x0 + x1) / 2 + dx, (y0 + y1) / 2 + dy, text, "ink", 13, side)
    for name, (x, y) in zip(names, places):
        f.circle(x, y, 19, "ink", "muted", 1.6)
        f.text(x, y + 1, name, "ink", 17, bold=True)
    f.text(145, 126, "k∇²A = 4πμ Aₜₜ", "ink", 13.5)
    f.text(145, 145, "+ gradients", "ink", 12.5)
    return f


@figure("lab16-planes")
def _():
    f = Fig(290, 236, "Parallel slanting lines, alternately strong and weak. An arrow at right angles to them points up to the right and is labelled direction (l, m). Between two strong lines the wavelength is marked.")
    ax = _Open(f, (10, 10, 270, 216), (0, 270), (0, 216))
    l, m = 0.8, 0.6
    for k in range(-1, 9):
        c = 20 + 38 * k
        pts = []
        for x in (0, 270):
            y = (c - l * x) / m
            pts.append((x, y))
        for y in (0, 216):
            x = (c - m * y) / l
            pts.append((x, y))
        pts = sorted({(round(x, 3), round(y, 3)) for x, y in pts if -0.01 <= x <= 270.01 and -0.01 <= y <= 216.01})
        if len(pts) >= 2:
            f.line(ax.X(pts[0][0]), ax.Y(pts[0][1]), ax.X(pts[-1][0]), ax.Y(pts[-1][1]), "path" if k % 2 == 0 else "muted", 3 if k % 2 == 0 else 1.6)
    f.rect(ax.X(118), ax.Y(206), 148, 24, "muted", None, 0)
    f.out[-1] = f.out[-1].replace("f-none", "f-surface")
    f.text(ax.X(192), ax.Y(194), "direction (l, m)", "active", 13.5, bold=True)
    _tip(f, ax.X(88), ax.Y(58), ax.X(88 + 122 * l), ax.Y(58 + 122 * m), "active", 3.4, 12)
    f.rect(ax.X(12), ax.Y(36), 118, 24, "muted", None, 0)
    f.out[-1] = f.out[-1].replace("f-none", "f-surface")
    f.text(ax.X(71), ax.Y(24), "w = lx + my − Vt", "ink", 13)
    return f


@figure("lab16-speeds")
def _():
    f = Fig(290, 240, "A scale from 295 to 317 thousand kilometres per second. Above it: Foucault 298, stars 308, Fizeau 314.9. Below it: Rosa and Dorsey 299.7, Weber and Kohlrausch 310.7. An upright dashed line stands at 299.8.")
    ax = _Open(f, (16, 0, 258, 200), (295, 317), (0, 1))
    y = 122
    f.line(ax.X(295), y, ax.X(317), y, "ink", 2)
    for v in range(295, 318, 5):
        f.line(ax.X(v), y - 5, ax.X(v), y + 5, "ink", 1.4)
    f.line(ax.X(299.792), y - 24, ax.X(299.792), 205, "done", 2, dash=True)
    for v, name, up, side in ((298.0, "Foucault 298.0", 66, "start"), (308.0, "stars 308.0", 34, "middle"), (314.858, "Fizeau 314.9", 66, "end")):
        f.line(ax.X(v), y, ax.X(v), y - up, "active", 1.8)
        f.dot(ax.X(v), y, "active", 5.5)
        f.text(ax.X(v) + (6 if side == "start" else -6 if side == "end" else 0), y - up - 8, name, "active", 13, side, bold=True)
    for v, name, down, side in ((299.71, "Rosa, Dorsey 299.7", 50, "start"), (310.74, "Weber 310.7", 30, "middle")):
        f.line(ax.X(v), y, ax.X(v), y + down, "path", 1.8)
        f.dot(ax.X(v), y, "path", 5.5)
        f.text(ax.X(v) + (7 if side == "start" else 0), y + down + 9, name, "path", 13, side, bold=True)
    f.text(ax.X(299.792) + 7, 207, "today 299.8", "done", 13, "start", bold=True)
    for v in (305, 315):
        f.text(ax.X(v), y + 17, str(v), "ink", 12.5)
    f.text(158, 230, "thousand kilometres per second", "ink", 12.5)
    return f


@figure("lab16-swell")
def _():
    f = Fig(290, 270, "Two waves. Above: high on the left and low on the right, with an arrow to the left. Below: the same envelope, high on the left and low on the right, with an arrow to the right.")
    for k, (name, colour, left) in enumerate((("as printed", "warn", True), ("as it must be", "done", False))):
        ax = _Open(f, (12, 26 + 130 * k, 266, 88), (0, 10), (-1.05, 1.05))
        f.line(ax.X(0), ax.Y(0), ax.X(10), ax.Y(0), "muted", 1)
        for sign in (1, -1):
            f.poly([(ax.X(x / 10), ax.Y(sign * math.exp(-0.024 * x))) for x in range(101)], "muted", None, 1.4, closed=False, dash=True)
        f.poly([(ax.X(x / 20), ax.Y(math.exp(-0.012 * x) * math.cos(3.4 * x / 20))) for x in range(201)], colour, None, 2.8, closed=False)
        f.text(16, 14 + 130 * k, name, colour, 13.5, "start", bold=True)
        if left:
            _tip(f, 262, 34 + 130 * k, 178, 34 + 130 * k, colour, 3.2, 11)
        else:
            _tip(f, 178, 34 + 130 * k, 262, 34 + 130 * k, colour, 3.2, 11)
        f.text(220, 20 + 130 * k, "runs this way", "ink", 12.5)
    f.text(145, 262, "x", "ink", 13)
    return f
