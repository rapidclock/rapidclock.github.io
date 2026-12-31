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
