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
