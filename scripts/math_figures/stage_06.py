"""Figures of Stage 6, Trigonometry."""

from __future__ import annotations

import math

from . import Axes, Fig, figure, n, show  # noqa: F401


def _at(cx, cy, r, deg):
    """The point at the distance r from (cx, cy) in the direction deg, counter-clockwise from the right."""
    return cx + r * math.cos(math.radians(deg)), cy - r * math.sin(math.radians(deg))


# -- 6.1 angles and radians ---------------------------------------------------


@figure("ang-track")
def _():
    f = Fig(660, 310, "A running track seen from above: two straights joined by two half circles. The path of lane 1 runs close to the inner kerb and the path of lane 8 near the outer edge. Both runners finish at the same line at the end of the lower straight. The runner in lane 1 starts at that line. The runner in lane 8 starts 53.03 metres further on, partway round the bend.")
    k, mid = 2.7, 285
    cy, half = 150, 84.39 / 2 * k
    left, right = mid - half, mid + half

    def ring(r, colour, width, dash=False):
        f.line(left, cy + r * k, right, cy + r * k, colour, width, dash)
        f.line(left, cy - r * k, right, cy - r * k, colour, width, dash)
        f.arc(right, cy, r * k, -90, 90, colour, width)
        f.arc(left, cy, r * k, 90, 270, colour, width)

    ring(36.50, "muted", 1.2)
    ring(36.50 + 8 * 1.22, "muted", 1.2)
    ring(36.80, "path", 2.2)
    ring(45.24, "compare", 2.2)
    # finish line, across all lanes at the end of the lower straight
    f.line(right, cy + 36.50 * k - 4, right, cy + (36.50 + 8 * 1.22) * k + 4, "ink", 2.2)
    f.text(right, cy + (36.50 + 8 * 1.22) * k + 17, "finish, and start of lane 1", "ink", 12.5, bold=True)
    # the start of lane 8, 53.03 m along its path
    turn = math.degrees(53.03 / 45.24)
    f.arc(right, cy, 45.24 * k, -90, -90 + turn, "warn", 4.5)
    sx, sy = _at(right, cy, 45.24 * k, -90 + turn)
    f.dot(sx, sy, "warn", 5)
    f.text(sx + 12, sy + 2, "start of lane 8", "warn", 12.5, "start", bold=True)
    mx, my = _at(right, cy, 45.24 * k + 14, -90 + turn / 2)
    f.text(mx + 4, my + 8, "53.03 m", "warn", 12.5, "start", bold=True)
    f.dot(right, cy + 36.80 * k, "path", 5)
    # direction of running
    f.line(mid - 40, cy + 29 * k, mid + 40, cy + 29 * k, "ink", 1.3, arrow=True)
    f.text(mid, cy + 29 * k - 12, "direction of running", "muted", 11.5)
    # measures
    f.line(left, cy, right, cy, "muted", 1, dash=True)
    f.text(mid, cy - 11, "straight 84.39 m", "muted", 12)
    ex, ey = _at(left, cy, 36.50 * k, 135)
    f.line(left, cy, ex, ey, "muted", 1, dash=True)
    f.text(left - 30, cy - 16, "36.50 m", "muted", 12, "start")
    f.text(mid, cy - 36.80 * k + 13, "lane 1", "path", 12.5, bold=True)
    f.text(mid, cy - 45.24 * k - 12, "lane 8", "compare", 12.5, bold=True)
    return f


@figure("ang-same-angle")
def _():
    f = Fig(660, 250, "An angle of 60 degrees with three arcs around its tip, on circles of radius 1, 2 and 3. The arcs are 1.047, 2.094 and 3.142 long. Beside the drawing, each arc divided by its radius gives 1.047.")
    ox, oy, unit = 110, 222, 72
    f.line(ox, oy, ox + 3.25 * unit, oy, "ink", 1.6)
    ex, ey = _at(ox, oy, 3.25 * unit, 60)
    f.line(ox, oy, ex, ey, "ink", 1.6)
    f.arc(ox, oy, 26, 0, 60, "ink", 1.2)
    f.text(ox + 40, oy - 19, "60°", "ink", 12.5)
    for r, colour, arc in ((1, "path", "1.047"), (2, "compare", "2.094"), (3, "done", "3.142")):
        f.arc(ox, oy, r * unit, 0, 60, colour, 3)
        lx, ly = _at(ox, oy, r * unit + 8, 27)
        f.text(lx + 4, ly, arc, colour, 12.5, "start", bold=True)
        f.line(ox + r * unit, oy - 4, ox + r * unit, oy + 4, "ink", 1.3)
        f.text(ox + r * unit, oy + 16, str(r), "ink", 12.5)
    f.text(ox + 1.5 * unit, oy + 16, "radius", "muted", 11.5)
    tx = 440
    f.text(tx, 62, "arc ÷ radius", "ink", 13, "start", bold=True)
    for i, (colour, s) in enumerate((("path", "1.047 ÷ 1 = 1.047"), ("compare", "2.094 ÷ 2 = 1.047"), ("done", "3.142 ÷ 3 = 1.047"))):
        f.text(tx, 92 + 28 * i, s, colour, 13.5, "start", bold=True)
    f.text(tx, 184, "the same number", "muted", 12, "start")
    f.text(tx, 201, "on every circle", "muted", 12, "start")
    return f


@figure("ang-radian")
def _():
    f = Fig(660, 290, "Two circles. In the left one, two radii and the arc between them are marked as equally long, and the angle between the radii is labelled 1 radian, about 57.3 degrees. In the right one, six arcs, each as long as the radius, are laid end to end around the circle and numbered 1 to 6. A short gap of 0.283 of a radius is left before the circle closes.")
    r = 104
    cx, cy = 140, 150
    f.circle(cx, cy, r, "muted", None, 1.2)
    ax, ay = _at(cx, cy, r, 0)
    bx, by = _at(cx, cy, r, math.degrees(1))
    f.line(cx, cy, ax, ay, "path", 2.6)
    f.line(cx, cy, bx, by, "path", 2.6)
    f.arc(cx, cy, r, 0, math.degrees(1), "warn", 4.5)
    f.arc(cx, cy, 30, 0, math.degrees(1), "ink", 1.2)
    f.text(cx + 47, cy - 22, "1 rad", "ink", 12.5, "start", bold=True)
    f.text(cx + r / 2, cy + 14, "*r*", "path", 14)
    mx, my = _at(cx, cy, r / 2, math.degrees(1))
    f.text(mx - 13, my - 4, "*r*", "path", 14)
    lx, ly = _at(cx, cy, r + 10, math.degrees(0.5))
    f.text(lx + 4, ly, "arc = *r*", "warn", 13, "start", bold=True)
    f.text(cx, cy + r + 24, "1 radian ≈ 57.3°", "ink", 12.5)
    cx = 430
    f.circle(cx, cy, r, "muted", None, 1.2)
    f.arc(cx, cy, r, math.degrees(6), 360, "warn", 4.5)
    for i in range(6):
        a0, a1 = math.degrees(i), math.degrees(i + 1)
        f.arc(cx, cy, r, a0, a1, "path" if i % 2 == 0 else "compare", 4.5)
        ex, ey = _at(cx, cy, r, a1)
        f.line(cx, cy, ex, ey, "muted", 1)
        tx, ty = _at(cx, cy, r + 15, a1)
        f.text(tx, ty, str(i + 1), "ink", 12.5, bold=True)
    f.line(cx, cy, cx + r, cy, "muted", 1)
    tx, ty = _at(cx, cy, r + 15, 0)
    f.text(tx + 2, ty + 3, "0", "ink", 12.5, bold=True)
    gx, gy = _at(cx, cy, r + 30, math.degrees(6) + 8)
    f.text(gx + 6, gy + 3, "gap 0.283", "warn", 12, "start", bold=True)
    f.text(cx, cy + r + 24, "full turn = 2π ≈ 6.283 radians", "ink", 12.5)
    return f


@figure("ang-small")
def _():
    f = Fig(660, 200, "An eye at the left looks at a far-away object at the right. Two lines of sight run to the top and to the bottom of the object and enclose a small angle. An arc around the eye through the ends of the object lies almost on top of the object.")
    ex, ey, d = 56, 100, 500
    half = 8.0
    tx, ty = _at(ex, ey, d, half)
    bx, by = _at(ex, ey, d, -half)
    f.line(ex, ey, tx, ty, "muted", 1.3)
    f.line(ex, ey, bx, by, "muted", 1.3)
    f.line(ex, ey, ex + d, ey, "muted", 1, dash=True)
    f.arc(ex, ey, d, -half, half, "path", 2.6)
    f.line(tx, ty, bx, by, "compare", 3.2)
    f.dot(ex, ey, "ink", 5)
    f.text(ex, ey + 20, "eye", "ink", 12.5)
    f.arc(ex, ey, 86, -half, half, "ink", 1.2)
    f.text(ex + 98, ey - 1, "angle", "ink", 12.5, "start")
    f.text(ex + d / 2 + 30, ey + 15, "distance", "muted", 12.5)
    f.text(tx + 14, ey - 34, "width", "compare", 12.5, "start", bold=True)
    f.text(tx + 14, ey - 4, "arc =", "path", 12.5, "start", bold=True)
    f.text(tx + 14, ey + 13, "distance", "path", 12.5, "start", bold=True)
    f.text(tx + 14, ey + 30, "× angle", "path", 12.5, "start", bold=True)
    return f


@figure("ang-sector")
def _():
    f = Fig(660, 260, "Left: a sector of a circle with radius r and arc s, cut by radii into seven thin slices, one of them shaded. Right: the shaded slice drawn larger. It is nearly a triangle with the height r and a base as long as its piece of the arc, s divided by n.")
    ox, oy, r = 70, 226, 196
    a0, step, count = 8, 10, 7
    f.arc(ox, oy, r, a0 + 3 * step, a0 + 4 * step, "active", 1.2, fill="active")
    for i in range(count + 1):
        ex, ey = _at(ox, oy, r, a0 + i * step)
        f.line(ox, oy, ex, ey, "ink" if i in (0, count) else "muted", 1.6 if i in (0, count) else 1)
    f.arc(ox, oy, r, a0, a0 + count * step, "path", 3)
    mx, my = _at(ox, oy, r / 2, a0)
    f.text(mx + 4, my + 14, "*r*", "ink", 14)
    lx, ly = _at(ox, oy, r + 16, a0 + count * step / 2 + 14)
    f.text(lx, ly, "arc *s*", "path", 13, bold=True)
    f.arc(ox, oy, 34, a0, a0 + count * step, "ink", 1.2)
    f.text(ox + 44, oy - 24, "*θ*", "ink", 14, "start")
    # the slice, larger and lying on its side
    px, py, length, spread = 392, 132, 208, 5.0
    f.arc(px, py, length, -spread, spread, "active", 1.2, fill="active")
    ux, uy = _at(px, py, length, spread)
    vx, vy = _at(px, py, length, -spread)
    f.line(px, py, ux, uy, "ink", 1.4)
    f.line(px, py, vx, vy, "ink", 1.4)
    f.arc(px, py, length, -spread, spread, "path", 3)
    f.line(px, py, px + length * math.cos(math.radians(spread)), py, "muted", 1, dash=True)
    f.text(px + length / 2, py - 18, "height *r*", "ink", 13)
    f.text(ux + 14, py, "base", "path", 12.5, "start", bold=True)
    f.text(ux + 14, py + 17, "*s* ÷ *n*", "path", 13, "start", bold=True)
    f.text(px + length / 2, py + 62, "one slice ≈ ½ · (*s* ÷ *n*) · *r*", "ink", 13)
    f.text(px + length / 2, py + 84, "*n* slices ≈ ½ · *s* · *r*", "ink", 13, bold=True)
    return f


@figure("ang-robot")
def _():
    f = Fig(660, 300, "A robot with two wheels turns a quarter circle to the left around a centre point. The left wheel runs on the inner arc, 1.180 metres long, and the right wheel on the outer arc, 1.714 metres long. The two arcs are 0.34 metres apart. The angle of the turn at the centre is marked theta, and the distance from the centre to the middle of the robot is marked R.")
    ox, oy, k = 150, 246, 200
    big_r = 0.9213
    inner, outer = (big_r - 0.17) * k, (big_r + 0.17) * k
    f.line(ox, oy, ox + outer + 26, oy, "muted", 1)
    f.line(ox, oy, ox, oy - outer - 14, "muted", 1)
    f.arc(ox, oy, big_r * k, 0, 90, "muted", 1.2)
    f.arc(ox, oy, inner, 0, 90, "path", 3)
    f.arc(ox, oy, outer, 0, 90, "compare", 3)
    # the robot at the start and at the end: an axle with two wheels
    f.line(ox + inner, oy, ox + outer, oy, "ink", 2.4)
    f.rect(ox + inner - 5, oy - 15, 10, 30, "ink", "path", 1.2, r=3)
    f.rect(ox + outer - 5, oy - 15, 10, 30, "ink", "compare", 1.2, r=3)
    f.line(ox, oy - inner, ox, oy - outer, "ink", 2.4)
    f.rect(ox - 15, oy - inner - 5, 30, 10, "ink", "path", 1.2, r=3)
    f.rect(ox - 15, oy - outer - 5, 30, 10, "ink", "compare", 1.2, r=3)
    f.text(ox + outer + 16, oy + 4, "start", "ink", 12.5, "start", bold=True)
    f.text(ox - 34, oy - big_r * k, "end", "ink", 12.5, "end", bold=True)
    f.brace(ox + inner, ox + outer, oy + 24, "0.34 m", "ink")
    f.dot(ox, oy, "ink", 4.5)
    f.text(ox - 10, oy + 16, "centre of the curve", "ink", 12, "middle")
    f.arc(ox, oy, 30, 0, 90, "ink", 1.2)
    f.text(ox + 30, oy - 30, "*θ*", "ink", 14)
    f.text(ox + big_r * k / 2, oy - 11, "*R*", "muted", 13.5)
    lx, ly = _at(ox, oy, inner - 12, 45)
    f.text(lx, ly, "left wheel", "path", 12.5, "end", bold=True)
    f.text(lx, ly + 17, "1.180 m", "path", 12.5, "end", bold=True)
    rx, ry = _at(ox, oy, outer + 12, 45)
    f.text(rx, ry - 17, "right wheel", "compare", 12.5, "start", bold=True)
    f.text(rx, ry, "1.714 m", "compare", 12.5, "start", bold=True)
    tx = 450
    f.text(tx, 96, "1.180 = (*R* − 0.17) · *θ*", "path", 13.5, "start", bold=True)
    f.text(tx, 124, "1.714 = (*R* + 0.17) · *θ*", "compare", 13.5, "start", bold=True)
    f.text(tx, 160, "difference:", "muted", 12, "start")
    f.text(tx, 180, "0.534 = 0.34 · *θ*", "ink", 13.5, "start", bold=True)
    return f


@figure("ang-chord")
def _():
    f = Fig(660, 300, "A circle of radius 1 with a horizontal chord of length c near the top. A line runs from the centre straight up through the middle of the chord to the circle. Its part below the chord is labelled h and its part above the chord 1 minus h. Two shorter chords, labelled d, join the ends of the long chord to the point where the line meets the circle.")
    cx, cy, r, half = 190, 172, 128, 60
    f.circle(cx, cy, r, "muted", None, 1.2)
    ax, ay = _at(cx, cy, r, 90 + half)
    bx, by = _at(cx, cy, r, 90 - half)
    px, py = cx, cy - r
    f.line(cx, cy, ax, ay, "muted", 1.3)
    f.line(cx, cy, bx, by, "muted", 1.3)
    f.line(ax, ay, bx, by, "path", 3)
    f.line(cx, cy, cx, ay, "compare", 3)
    f.line(cx, ay, px, py, "warn", 3)
    f.line(ax, ay, px, py, "done", 3)
    f.line(px, py, bx, by, "done", 3)
    f.poly([(cx + 9, ay), (cx + 9, ay + 9), (cx, ay + 9)], "ink", None, 1)
    f.dot(cx, cy, "ink", 4)
    f.text((cx + ax) / 2 - 12, (cy + ay) / 2 + 6, "1", "muted", 13)
    f.text((cx + bx) / 2 + 12, (cy + by) / 2 + 6, "1", "muted", 13)
    f.text((cx + bx) / 2 + 6, ay + 14, "*c* ÷ 2", "path", 13, bold=True)
    f.text((cx + ax) / 2 - 6, ay + 14, "*c* ÷ 2", "path", 13, bold=True)
    f.text(cx - 11, (cy + ay) / 2 + 12, "*h*", "compare", 14, bold=True)
    f.text(cx + 27, ay - 17, "1 − *h*", "warn", 13, bold=True)
    f.text((ax + px) / 2 - 15, (ay + py) / 2 - 10, "*d*", "done", 14, bold=True)
    f.text((bx + px) / 2 + 15, (ay + py) / 2 - 10, "*d*", "done", 14, bold=True)
    tx = 400
    f.text(tx, 110, "below the chord:", "muted", 12, "start")
    f.text(tx, 131, "*h*² + (*c* ÷ 2)² = 1", "compare", 13.5, "start", bold=True)
    f.text(tx, 172, "above the chord:", "muted", 12, "start")
    f.text(tx, 193, "*d*² = (*c* ÷ 2)² + (1 − *h*)²", "done", 13.5, "start", bold=True)
    return f


# -- 6.2 right triangles ------------------------------------------------------


def _corner(f, x, y, ux, uy, vx, vy, size=11, colour="ink"):
    """The small square that marks a right angle at (x, y), between the unit directions u and v."""
    f.poly([(x + size * ux, y + size * uy), (x + size * (ux + vx), y + size * (uy + vy)), (x + size * vx, y + size * vy)], colour, None, 1.2)


@figure("rt-tree")
def _():
    f = Fig(660, 300, "A tree seen from the side. An observer stands 25.0 metres from the trunk, with the eye 1.6 metres above the ground. The line of sight to the top of the tree rises at 37 degrees above the level line through the eye. A house stands 19 metres from the trunk on the other side. The height of the tree above eye level is marked as wanted.")
    k, ground, ox = 9.0, 246, 100
    eye = ground - 1.6 * k
    tx = ox + 25.0 * k
    top = eye - 25.0 * math.tan(math.radians(37)) * k
    hx = tx + 19.0 * k
    f.line(30, ground, 630, ground, "ink", 1.6)
    # the tree
    f.poly([(tx - 34, ground - 40), (tx, top), (tx + 34, ground - 40)], "done", "done", 1.2, closed=True)
    f.line(tx, ground, tx, top, "ink", 2.4)
    # the house
    f.rect(hx, ground - 46, 70, 46, "ink", None, 1.6)
    f.poly([(hx - 8, ground - 46), (hx + 35, ground - 76), (hx + 78, ground - 46)], "ink", None, 1.6, closed=True)
    f.text(hx + 35, ground - 18, "house", "muted", 12.5)
    # the observer and the two lines from the eye
    f.line(ox, ground, ox, eye, "ink", 2.2)
    f.dot(ox, eye, "ink", 4)
    f.line(ox, eye, tx, eye, "muted", 1.2, dash=True)
    f.line(ox, eye, tx, top, "path", 2.2)
    f.arc(ox, eye, 52, 0, 37, "ink", 1.2)
    f.text(ox + 66, eye - 14, "37°", "ink", 13.5, "start", bold=True)
    f.text(ox - 10, eye + 4, "eye, 1.6 m", "muted", 12, "end")
    _corner(f, tx, eye, -1, 0, 0, -1)
    f.text(tx + 42, (eye + top) / 2 - 4, "height above", "path", 12.5, "start", bold=True)
    f.text(tx + 42, (eye + top) / 2 + 13, "the eye: wanted", "path", 12.5, "start", bold=True)
    f.text((ox + tx) / 2 - 30, (eye + top) / 2 - 6, "line of sight", "path", 12.5, "end")
    f.brace(ox, tx, ground + 8, "25.0 m", "ink")
    f.brace(tx, hx, ground + 8, "19 m", "ink")
    return f


@figure("rt-similar")
def _():
    f = Fig(660, 240, "Three right triangles of different sizes, each with an angle of 37 degrees. Their bases are 5, 10 and 12.5 centimetres and their heights 3.77, 7.54 and 9.42 centimetres.")
    k, base = 18.0, 200
    x = 24
    for width, high in ((5, "3.77"), (10, "7.54"), (12.5, "9.42")):
        w = width * k
        h = w * math.tan(math.radians(37))
        f.poly([(x, base), (x + w, base), (x + w, base - h)], "ink", "active", 1.8, closed=True)
        _corner(f, x + w, base, -1, 0, 0, -1, 9)
        f.arc(x, base, 30, 0, 37, "ink", 1.2)
        f.text(x + 36, base - 7, "37°", "ink", 12, "start")
        f.text(x + w / 2, base + 19, n(width), "compare", 13.5, bold=True)
        f.text(x + w + 7, base - h / 2 + 5, high, "path", 13.5, "start", bold=True)
        x += w + 46
    return f


@figure("rt-names")
def _():
    f = Fig(660, 262, "The same right triangle drawn twice. On the left the angle theta at the lower left corner is marked: the upright side across from it is the opposite side and the level side next to it is the adjacent side. On the right the angle at the top is marked: now the level side is the opposite side and the upright side is the adjacent side. The slanted side is the hypotenuse both times.")
    w, h, base = 200, 130, 214
    tilt = math.degrees(math.atan2(h, w))
    for x, at_top in ((40, False), (380, True)):
        a, b, c = (x, base), (x + w, base), (x + w, base - h)
        f.poly([a, b, c], "muted", None, 1, closed=True)
        level = "path" if at_top else "compare"
        upright = "compare" if at_top else "path"
        f.line(a[0], a[1], b[0], b[1], level, 3)
        f.line(b[0], b[1], c[0], c[1], upright, 3)
        f.line(a[0], a[1], c[0], c[1], "ink", 2.2)
        _corner(f, b[0], b[1], -1, 0, 0, -1)
        f.text(x + 84, base - 86, "hypotenuse", "ink", 13, "end")
        f.text(x + w / 2, base + 22, "opposite" if at_top else "adjacent", level, 13.5, bold=True)
        f.text(x + w + 9, base - h / 2 + 5, "adjacent" if at_top else "opposite", upright, 13.5, "start", bold=True)
        if at_top:
            f.arc(c[0], c[1], 30, 180 + tilt, 270, "ink", 1.4)
            f.text(c[0] + 10, c[1] + 16, "90° − *θ*", "ink", 12.5, "start")
            f.text(x + w / 2, 40, "seen from the other angle", "muted", 12.5)
        else:
            f.arc(a[0], a[1], 42, 0, tilt, "ink", 1.4)
            f.text(a[0] + 50, a[1] - 9, "*θ*", "ink", 14, "start")
            f.text(x + w / 2, 40, "seen from the angle *θ*", "muted", 12.5)
    return f


@figure("rt-special")
def _():
    f = Fig(660, 250, "Left: a square of side 1 cut along its diagonal. Each half is a right triangle with two angles of 45 degrees, short sides 1 and hypotenuse root 2. Right: a triangle with three sides of length 2, cut from the top to the middle of its base. Each half is a right triangle with the angles 30 and 60 degrees, hypotenuse 2, short side 1 and height root 3.")
    # half a square
    x, y, s = 70, 50, 150
    f.rect(x, y, s, s, "muted", None, 1, dash=True)
    f.poly([(x, y + s), (x + s, y + s), (x + s, y)], "ink", "active", 1.8, closed=True)
    _corner(f, x + s, y + s, -1, 0, 0, -1)
    f.arc(x, y + s, 34, 0, 45, "ink", 1.2)
    f.text(x + 40, y + s - 9, "45°", "ink", 12, "start")
    f.arc(x + s, y, 34, 225, 270, "ink", 1.2)
    f.text(x + s - 13, y + 54, "45°", "ink", 12)
    f.text(x + s / 2, y + s + 20, "1", "ink", 14, bold=True)
    f.text(x + s + 10, y + s / 2 + 5, "1", "ink", 14, "start", bold=True)
    f.text(x + s / 2 - 12, y + s / 2 - 8, "√2", "path", 14.5, "end", bold=True)
    # half a triangle with three equal sides
    k, base = 86, 210
    left, mid, right = 370, 370 + k, 370 + 2 * k
    top = base - k * math.sqrt(3)
    f.poly([(left, base), (mid, top), (mid, base)], "muted", None, 1, closed=True, dash=True)
    f.poly([(mid, base), (right, base), (mid, top)], "ink", "active", 1.8, closed=True)
    _corner(f, mid, base, 1, 0, 0, -1)
    f.arc(right, base, 30, 120, 180, "ink", 1.2)
    f.text(right - 40, base - 9, "60°", "ink", 12, "end")
    f.arc(mid, top, 46, 270, 300, "ink", 1.2)
    f.text(mid + 14, top + 64, "30°", "ink", 12)
    f.text((mid + right) / 2, base + 20, "1", "ink", 14, bold=True)
    f.text((left + mid) / 2, base + 20, "1", "muted", 13)
    f.text((mid + right) / 2 + 16, (top + base) / 2 - 4, "2", "ink", 14, "start", bold=True)
    f.text((left + mid) / 2 - 16, (top + base) / 2 - 4, "2", "muted", 13, "end")
    f.text(mid - 9, (top + base) / 2 + 22, "√3", "path", 14.5, "end", bold=True)
    return f


@figure("rt-unit")
def _():
    f = Fig(660, 262, "Three right triangles whose hypotenuse is 1, with the angles 20, 45 and 70 degrees. Their upright sides are 0.342, 0.707 and 0.940 long, and their level sides 0.940, 0.707 and 0.342.")
    k, base = 172, 214
    f.text(40, 34, "upright side = sine", "path", 13, "start", bold=True)
    f.text(40, 54, "level side = cosine", "compare", 13, "start", bold=True)
    for x, deg in ((40, 20), (286, 45), (490, 70)):
        w = k * math.cos(math.radians(deg))
        h = k * math.sin(math.radians(deg))
        f.poly([(x, base), (x + w, base), (x + w, base - h)], "muted", "active", 1, closed=True)
        f.line(x, base, x + w, base, "compare", 3)
        f.line(x + w, base, x + w, base - h, "path", 3)
        f.line(x, base, x + w, base - h, "ink", 2.2)
        _corner(f, x + w, base, -1, 0, 0, -1, 9)
        r = 46 if deg < 60 else 30
        f.arc(x, base, r, 0, deg, "ink", 1.2)
        lx, ly = _at(x, base, r + 18, deg / 2)
        f.text(lx, ly + 5, f"{deg}°", "ink", 12.5)
        mx, my = _at(x, base, k / 2, deg)
        px, py = _at(mx, my, 13, deg + 90)
        f.text(px, py + 4, "1", "ink", 13.5, bold=True)
        f.text(x + w / 2, base + 21, f"{math.cos(math.radians(deg)):.3f}", "compare", 13.5, bold=True)
        f.text(x + w + 8, base - h / 2 + 5, f"{math.sin(math.radians(deg)):.3f}", "path", 13.5, "start", bold=True)
    return f


@figure("rt-two-sights")
def _():
    f = Fig(660, 300, "A mast on the far side of a river. From the near bank the line of sight to its top rises at 32 degrees. From a place 50 metres further back it rises at 24 degrees. The level line through both places meets the mast at a right angle. The distance x from the bank to the mast and the height h are not known.")
    k, level, mx = 2.3, 232, 580
    h = 77.43 * k
    near, far = mx - 123.9 * k, mx - 173.9 * k
    top = level - h
    f.rect(near + 26, level + 3, mx - near - 62, 17, "active", "active", 1)
    f.text((near + 26 + mx - 36) / 2, level + 12, "river", "muted", 11.5)
    f.line(40, level, 620, level, "muted", 1.4)
    f.line(mx, level, mx, top, "ink", 3)
    _corner(f, mx, level, -1, 0, 0, -1)
    f.line(near, level, mx, top, "path", 2)
    f.line(far, level, mx, top, "compare", 2)
    f.dot(near, level, "path", 4.5)
    f.dot(far, level, "compare", 4.5)
    f.arc(near, level, 44, 0, 32, "path", 1.3)
    f.text(near + 50, level - 9, "32°", "path", 13, "start", bold=True)
    f.arc(far, level, 62, 0, 24, "compare", 1.3)
    f.text(far + 68, level - 9, "24°", "compare", 13, "start", bold=True)
    f.text(mx + 10, (level + top) / 2 + 5, "*h*", "ink", 15, "start", bold=True)
    f.text(mx, top - 10, "top", "muted", 12)
    f.brace(far, near, level + 24, "50 m", "ink")
    f.brace(near, mx, level + 24, "*x*, not known", "ink")
    return f


@figure("rt-solar")
def _():
    f = Fig(660, 262, "Two rows of solar panels on a flat roof, seen from the side. Each panel is 1.7 metres long and tilted at 30 degrees. A ray of the low Sun, 18 degrees above the horizon, passes the upper edge of the first panel and reaches the roof at the lower edge of the second. The upper edge is 0.85 metres above the roof, the panel covers 1.47 metres of roof and the shadow behind it is 2.62 metres long.")
    k, roof, x0 = 78.0, 190, 84
    foot = 1.7 * math.cos(math.radians(30)) * k
    high = 1.7 * math.sin(math.radians(30)) * k
    shadow = high / math.tan(math.radians(18))
    f.line(30, roof, 630, roof, "ink", 1.6)
    for x in (x0, x0 + foot + shadow):
        f.line(x, roof, x + foot, roof - high, "ink", 4)
        f.line(x + foot, roof, x + foot, roof - high, "muted", 1.2, dash=True)
    # the ray past the upper edge
    ex, ey = x0 + foot, roof - high
    sx, sy = ex - 150, ey - 150 * math.tan(math.radians(18))
    tx = ex + shadow
    f.line(sx, sy, tx, roof, "warn", 1.6, dash=True)
    f.circle(sx - 12, sy - 4, 11, "warn", "warn", 1.2)
    f.text(sx + 8, sy - 14, "midwinter Sun", "warn", 12, "start")
    f.arc(tx, roof, 70, 162, 180, "warn", 1.3)
    f.text(tx - 88, roof - 8, "18°", "warn", 12.5, "end", bold=True)
    f.arc(x0, roof, 34, 0, 30, "ink", 1.2)
    f.text(x0 + 40, roof - 7, "30°", "ink", 12.5, "start")
    f.text(x0 + foot / 2 - 14, roof - high / 2 - 12, "1.7 m", "ink", 13, "end", bold=True)
    f.text(ex + 7, roof - high / 2 + 12, "0.85 m", "path", 12.5, "start", bold=True)
    f.brace(x0, ex, roof + 8, "1.47 m", "ink")
    f.brace(ex, tx, roof + 8, "shadow 2.62 m", "ink")
    f.text((x0 + tx) / 2, roof + 62, "from lower edge to lower edge: 1.47 + 2.62 = 4.09 m", "muted", 12.5)
    return f


@figure("rt-horizon")
def _():
    f = Fig(660, 340, "The Earth as a circle with its centre marked. An eye stands at the height h above the surface. The line of sight from the eye touches the circle at the horizon point and meets the radius drawn to that point at a right angle. The triangle has the corners centre, eye and horizon point. Its sides are R from the centre to the horizon point, d from the eye to the horizon point, and R plus h from the centre to the eye.")
    cx, cy, r, h = 200, 212, 118, 62
    theta = math.degrees(math.acos(r / (r + h)))
    ex, ey = cx, cy - r - h
    tx, ty = _at(cx, cy, r, 90 - theta)
    f.circle(cx, cy, r, "muted", "active", 1.4)
    f.poly([(cx, cy), (ex, ey), (tx, ty)], "ink", None, 1, closed=True)
    f.line(cx, cy, tx, ty, "compare", 2.6)
    f.line(ex, ey, tx, ty, "path", 2.6)
    f.line(cx, cy, ex, ey, "ink", 2.2)
    # the line of sight goes on past the horizon, and the level line through the eye
    gx, gy = tx + 0.45 * (tx - ex), ty + 0.45 * (ty - ey)
    f.line(tx, ty, gx, gy, "path", 1.2, dash=True)
    f.line(ex, ey, ex + 150, ey, "muted", 1.2, dash=True)
    f.text(ex + 156, ey + 4, "level", "muted", 12, "start")
    f.arc(ex, ey, 58, -theta, 0, "ink", 1.2)
    f.text(ex + 70, ey + 22, "*θ*", "ink", 13.5, "start")
    f.arc(cx, cy, 36, 90 - theta, 90, "ink", 1.2)
    f.text(cx + 13, cy - 44, "*θ*", "ink", 13.5, "start")
    ux, uy = (cx - tx) / r, (cy - ty) / r
    d = math.hypot(ex - tx, ey - ty)
    vx, vy = (ex - tx) / d, (ey - ty) / d
    _corner(f, tx, ty, ux, uy, vx, vy, 10)
    f.dot(cx, cy, "ink", 4)
    f.dot(ex, ey, "ink", 4)
    f.dot(tx, ty, "path", 4.5)
    f.text(cx - 10, cy + 5, "centre", "muted", 12, "end")
    f.text(ex - 10, ey + 4, "eye", "ink", 12.5, "end", bold=True)
    f.text(tx + 12, ty + 6, "horizon", "path", 12.5, "start", bold=True)
    f.text(cx - 9, cy - r / 2 + 4, "*R*", "ink", 14, "end")
    f.text(cx - 9, cy - r - h / 2 + 5, "*h*", "ink", 14, "end", bold=True)
    f.text((cx + tx) / 2 + 12, (cy + ty) / 2 + 16, "*R*", "compare", 14, "start", bold=True)
    f.text((ex + tx) / 2 + 12, (ey + ty) / 2 - 4, "*d*", "path", 14, "start", bold=True)
    bx = 420
    f.text(bx, 150, "right angle at the horizon", "ink", 13, "start")
    f.text(bx, 176, "hypotenuse: *R* + *h*", "ink", 13, "start")
    f.text(bx, 198, "short sides: *R* and *d*", "ink", 13, "start")
    f.text(bx, 232, "*d*² = (*R* + *h*)² − *R*²", "path", 14, "start", bold=True)
    f.text(bx, 258, "cos *θ* = *R* ÷ (*R* + *h*)", "compare", 14, "start", bold=True)
    return f


@figure("rt-aristarchus")
def _():
    f = Fig(660, 236, "A right triangle with the Earth, the half-lit Moon and the Sun at its corners. The right angle is at the Moon. The angle at the Earth, between the directions to the Moon and to the Sun, is labelled 87 degrees. The side from the Earth to the Sun is the hypotenuse.")
    ex, ey, em, deg = 76, 186, 124, 72
    mx, my = _at(ex, ey, em, deg)
    es = em / math.cos(math.radians(deg))
    sx, sy = ex + es, ey
    f.poly([(ex, ey), (mx, my), (sx, sy)], "muted", "active", 1, closed=True)
    f.line(ex, ey, mx, my, "compare", 2.6)
    f.line(ex, ey, sx, sy, "ink", 2.2)
    f.line(mx, my, sx, sy, "muted", 1.6)
    ux, uy = (ex - mx) / em, (ey - my) / em
    ms = math.hypot(sx - mx, sy - my)
    vx, vy = (sx - mx) / ms, (sy - my) / ms
    _corner(f, mx, my, ux, uy, vx, vy, 11)
    f.arc(ex, ey, 34, 0, deg, "ink", 1.3)
    f.text(ex + 40, ey - 22, "87°", "ink", 13.5, "start", bold=True)
    f.circle(ex, ey, 9, "ink", "done", 1.4)
    f.circle(mx, my, 9, "ink", "muted", 1.4)
    f.circle(sx, sy, 17, "warn", "warn", 1.4)
    f.text(ex, ey + 30, "Earth", "ink", 13, bold=True)
    f.text(mx, my - 18, "Moon, half lit", "ink", 13, bold=True)
    f.text(sx + 26, sy + 5, "Sun", "ink", 13, "start", bold=True)
    f.text((ex + mx) / 2 - 12, (ey + my) / 2 + 2, "adjacent", "compare", 12.5, "end", bold=True)
    f.text((ex + sx) / 2 + 20, ey + 22, "hypotenuse: from the Earth to the Sun", "ink", 12.5)
    f.text(sx + 26, 60, "cos 87° =", "ink", 13, "start")
    f.text(sx + 26, 82, "Earth to Moon", "compare", 12.5, "start", bold=True)
    f.text(sx + 26, 100, "÷ Earth to Sun", "ink", 12.5, "start")
    return f


# -- 6.3 the unit circle ------------------------------------------------------


def _unit(f, cx, cy, r, ext=20, names=True):
    """A circle round (cx, cy) with the two axes through its centre."""
    f.line(cx - r - ext, cy, cx + r + ext, cy, "muted", 1.2, arrow=True)
    f.line(cx, cy + r + ext, cx, cy - r - ext, "muted", 1.2, arrow=True)
    f.circle(cx, cy, r, "ink", None, 1.6)
    if names:
        f.text(cx + r + ext + 8, cy + 1, "*x*", "muted", 13, "start")
        f.text(cx, cy - r - ext - 10, "*y*", "muted", 13)


@figure("uc-wheel")
def _():
    f = Fig(660, 330, "A big wheel seen from the side, with its axle 55 metres above the ground and a radius of 50 metres. A cabin is shown at three moments: after 4 minutes at 48 degrees, up and to the right of the axle; after 11 minutes at 132 degrees, up and to the left; after 20 minutes at 240 degrees, down and to the left. At each position a right triangle is drawn between the spoke and the level line through the axle.")
    k, cx, cy = 2.2, 210, 150
    r, ground = 50 * k, cy + 55 * k
    f.line(40, ground, 620, ground, "ink", 1.6)
    f.line(cx, cy, cx - 34, ground, "muted", 2)
    f.line(cx, cy, cx + 34, ground, "muted", 2)
    f.circle(cx, cy, r, "ink", None, 1.8)
    f.line(cx - r - 22, cy, cx + r + 22, cy, "muted", 1.2, dash=True)
    for deg, minutes, colour in ((48, 4, "path"), (132, 11, "compare"), (240, 20, "done")):
        px, py = _at(cx, cy, r, deg)
        f.poly([(cx, cy), (px, cy), (px, py)], colour, "active", 1.2, closed=True)
        f.line(cx, cy, px, py, colour, 2.4)
        f.rect(px - 8, py - 7, 16, 14, colour, colour, 1.2, r=3)
        lx, ly = _at(cx, cy, r + 30, deg)
        if deg > 180:
            f.text(px - 15, py - 2, f"{minutes} min", colour, 12.5, "end", bold=True)
        else:
            f.text(lx, ly, f"{minutes} min", colour, 12.5, bold=True)
    f.arc(cx, cy, 24, 0, 48, "path", 1.3)
    f.arc(cx, cy, 34, 0, 132, "compare", 1.3)
    f.arc(cx, cy, 44, 0, 240, "done", 1.3)
    f.dot(cx + r, cy, "ink", 4.5)
    f.text(cx + r + 10, cy + 14, "start", "muted", 12, "start")
    f.dot(cx, cy, "ink", 4)
    tx = 410
    f.text(tx, 78, "4 min, 48°", "path", 13, "start", bold=True)
    f.text(tx, 97, "37.2 m up, 33.5 m right", "ink", 12.5, "start")
    f.text(tx, 134, "11 min, 132°", "compare", 13, "start", bold=True)
    f.text(tx, 153, "37.2 m up, 33.5 m left", "ink", 12.5, "start")
    f.text(tx, 190, "20 min, 240°", "done", 13, "start", bold=True)
    f.text(tx, 209, "43.3 m down, 25.0 m left", "ink", 12.5, "start")
    f.text(tx, 246, "axle 55 m up, radius 50 m", "muted", 12, "start")
    return f


@figure("uc-define")
def _():
    f = Fig(660, 310, "Two unit circles with axes. On the left a point at an angle theta of about 40 degrees: a level segment from the origin, labelled cos theta, and an upright segment up to the point, labelled sin theta, with the radius 1 as the third side. On the right a point at about 140 degrees: its level segment runs to the left of the origin, so the cosine is negative, and its upright segment is above the axis, so the sine is positive.")
    r, cy = 105, 162
    for cx, deg in ((150, 40), (480, 140)):
        _unit(f, cx, cy, r)
        px, py = _at(cx, cy, r, deg)
        f.line(cx, cy, px, cy, "compare", 3.4)
        f.line(px, cy, px, py, "path", 3.4)
        f.line(cx, cy, px, py, "ink", 2)
        f.arc(cx, cy, 30 if deg < 90 else 24, 0, deg, "ink", 1.3)
        f.dot(px, py, "ink", 5)
        mx, my = _at(cx, cy, r / 2, deg)
        if deg < 90:
            f.text(cx + 40, cy - 12, "*θ*", "ink", 13.5, "start")
            f.text(mx - 10, my - 10, "1", "ink", 13.5, bold=True)
            f.text(px + 8, py - 12, "*P*(*θ*)", "ink", 13.5, "start", bold=True)
            f.text((cx + px) / 2, cy + 17, "cos *θ*", "compare", 13.5, bold=True)
            f.text(cx + r + 6, (cy + py) / 2 + 4, "sin *θ*", "path", 13.5, "start", bold=True)
        else:
            f.text(cx + 14, cy - 30, "*θ*", "ink", 13.5, "start")
            f.text(mx + 12, my - 8, "1", "ink", 13.5, bold=True)
            f.text(px - 8, py - 12, "*P*(*θ*)", "ink", 13.5, "end", bold=True)
            f.text((cx + px) / 2, cy + 17, "cos *θ* < 0", "compare", 13, bold=True)
            f.text(cx - r - 6, (cy + py) / 2 + 4, "sin *θ* > 0", "path", 13, "end", bold=True)
    return f


@figure("uc-signs")
def _():
    f = Fig(660, 300, "Three unit circles. In the first the radius at 150 degrees makes a reference angle of 30 degrees with the negative x-axis; the cosine is negative and the sine positive. In the second the radius at 240 degrees makes a reference angle of 60 degrees with the negative x-axis; both are negative. In the third the radius at 315 degrees makes a reference angle of 45 degrees with the positive x-axis; the cosine is positive and the sine negative.")
    r, cy = 78, 142
    for cx, deg, a0, a1, ref, signs in ((112, 150, 150, 180, "30°", "cos −, sin +"), (330, 240, 180, 240, "60°", "cos −, sin −"), (548, 315, 315, 360, "45°", "cos +, sin −")):
        _unit(f, cx, cy, r, 14, names=False)
        px, py = _at(cx, cy, r, deg)
        f.arc(cx, cy, 46, a0, a1, "warn", 1.2, fill="warn")
        f.arc(cx, cy, 20, 0, deg, "muted", 1.3)
        f.line(cx, cy, px, py, "ink", 2.2)
        f.dot(px, py, "ink", 4.5)
        f.text(cx, 26, f"{deg}°", "ink", 14, bold=True)
        f.text(cx, cy + r + 40, "reference angle " + ref, "warn", 12.5, bold=True)
        f.text(cx, cy + r + 59, signs, "ink", 12.5)
    return f


@figure("uc-mirror")
def _():
    f = Fig(660, 330, "A unit circle with a point at the angle theta in the first quadrant and its three mirror images: at 180 degrees minus theta in the second quadrant, at theta plus 180 degrees in the third and at minus theta in the fourth. The four points are the corners of a rectangle. Their coordinates are x and y with all four combinations of signs.")
    cx, cy, r, deg = 330, 165, 122, 35
    _unit(f, cx, cy, r)
    corners = [_at(cx, cy, r, a) for a in (deg, 180 - deg, 180 + deg, -deg)]
    f.poly(corners, "muted", "active", 1.2, closed=True, dash=True)
    rows = ((deg, "path", "*θ*", "(*x*, *y*)"), (180 - deg, "compare", "180° − *θ*", "(−*x*, *y*)"), (180 + deg, "done", "*θ* + 180°", "(−*x*, −*y*)"), (-deg, "warn", "−*θ*", "(*x*, −*y*)"))
    for a, colour, name, coords in rows:
        px, py = _at(cx, cy, r, a)
        f.line(cx, cy, px, py, colour, 2)
        f.dot(px, py, colour, 5)
        right = px > cx
        tx = px + (14 if right else -14)
        up = -1 if py < cy else 1
        f.text(tx, py + up * 12, name, colour, 13.5, "start" if right else "end", bold=True)
        f.text(tx, py + up * 12 + 18, coords, "ink", 13, "start" if right else "end")
    f.arc(cx, cy, 34, 0, deg, "path", 1.3)
    return f


@figure("uc-special")
def _():
    f = Fig(660, 480, "The unit circle with the sixteen special angles marked: 0, 30, 45, 60, 90 degrees and so on round to 330 degrees, each with its measure in radians. The coordinates are written out for the first quadrant: root 3 over 2 and one half at 30 degrees, root 2 over 2 twice at 45 degrees, one half and root 3 over 2 at 60 degrees. The four points on the axes are (1, 0), (0, 1), (−1, 0) and (0, −1).")
    cx, cy, r = 330, 240, 150
    _unit(f, cx, cy, r, 62, names=False)
    rad = {0: "0", 30: "π/6", 45: "π/4", 60: "π/3", 90: "π/2", 120: "2π/3", 135: "3π/4", 150: "5π/6", 180: "π", 210: "7π/6", 225: "5π/4", 240: "4π/3", 270: "3π/2", 300: "5π/3", 315: "7π/4", 330: "11π/6"}
    for deg, name in rad.items():
        px, py = _at(cx, cy, r, deg)
        on_axis = deg % 90 == 0
        f.line(cx, cy, px, py, "muted", 0.8, dash=not on_axis)
        f.dot(px, py, "ink" if on_axis else ("path" if deg % 45 else "compare"), 4.5)
        ox, oy = _at(cx, cy, r + 21, deg + (9 if on_axis else 0))
        f.text(ox, oy + 1, f"{deg}°", "ink", 12.5, bold=True)
        ix, iy = _at(cx, cy, r - 27, deg + (9 if on_axis else 0))
        f.text(ix, iy + 1, name, "muted", 11)
    for deg, coords in ((30, "(√3/2, 1/2)"), (45, "(√2/2, √2/2)"), (60, "(1/2, √3/2)")):
        ox, oy = _at(cx, cy, r + 46, deg)
        f.text(ox - 6, oy, coords, "path" if deg % 45 else "compare", 13, "start", bold=True)
    f.text(cx + r + 12, cy + 18, "(1, 0)", "ink", 12.5, "start")
    f.text(cx - r - 12, cy - 18, "(−1, 0)", "ink", 12.5, "end")
    f.text(cx - 12, cy - r - 44, "(0, 1)", "ink", 12.5, "end")
    f.text(cx - 12, cy + r + 44, "(0, −1)", "ink", 12.5, "end")
    return f


@figure("uc-wrap")
def _():
    f = Fig(660, 310, "The unit circle with the points reached by walking the arc lengths 1, 2, 3, 4, 5 and 6 from the point (1, 0), counter-clockwise. The point for the arc length 2 is in the second quadrant, with the coordinates minus 0.416 and 0.909. Half a turn is pi, about 3.14, and the full turn is 2 pi, about 6.28.")
    cx, cy, r = 170, 158, 108
    _unit(f, cx, cy, r, 16)
    f.arc(cx, cy, r, 0, math.degrees(2), "path", 4)
    for t in range(1, 7):
        deg = math.degrees(t)
        px, py = _at(cx, cy, r, deg)
        f.dot(px, py, "path", 4.5)
        ox, oy = _at(cx, cy, r + 17, deg)
        f.text(ox, oy + 1, str(t), "path", 14, bold=True)
    f.dot(cx + r, cy, "ink", 5)
    f.text(cx + r + 9, cy - 15, "0", "ink", 13, "start", bold=True)
    px, py = _at(cx, cy, r, math.degrees(2))
    f.line(cx, cy, px, py, "ink", 1.8)
    f.line(px, py, px, cy, "muted", 1.2, dash=True)
    tx = 370
    f.text(tx, 70, "walk the arc length *t* from (1, 0)", "ink", 13, "start")
    f.text(tx, 100, "*t* = 2:", "path", 13.5, "start", bold=True)
    f.text(tx, 121, "cos 2 = −0.416,  sin 2 = 0.909", "ink", 13, "start")
    f.text(tx, 160, "half a turn: π ≈ 3.14", "muted", 13, "start")
    f.text(tx, 182, "full turn: 2π ≈ 6.28", "muted", 13, "start")
    f.text(tx, 221, "an arc of length 1 is the angle", "muted", 13, "start")
    f.text(tx, 241, "of 1 radian, about 57.3°", "muted", 13, "start")
    return f


@figure("uc-bearing")
def _():
    f = Fig(660, 320, "A compass rose with north at the top and east on the right. A course runs from the port at the centre towards the south-west. Its bearing, 220 degrees, is the arc measured clockwise from north. Its angle in the usual sense, minus 130 degrees, is the arc measured clockwise from east. The ship ends 77.1 kilometres west and 91.9 kilometres south of the port.")
    cx, cy, r = 220, 150, 118
    f.line(cx - r - 14, cy, cx + r + 14, cy, "muted", 1.2, arrow=True)
    f.line(cx, cy + r + 14, cx, cy - r - 14, "muted", 1.2, arrow=True)
    f.text(cx, cy - r - 26, "N", "ink", 13.5, bold=True)
    f.text(cx + r + 26, cy + 1, "E", "ink", 13.5, bold=True)
    f.text(cx, cy + r + 27, "S", "ink", 13.5, bold=True)
    f.text(cx - r - 26, cy + 1, "W", "ink", 13.5, bold=True)
    px, py = _at(cx, cy, r, -130)
    f.arc(cx, cy, 62, -130, 90, "path", 2)
    hx, hy = _at(cx, cy, 62, -130)
    f.head(hx + 9, hy - 6, hx, hy, "path")
    f.arc(cx, cy, 34, -130, 0, "compare", 2)
    f.line(cx, cy, px, py, "ink", 2.4, arrow=True)
    f.line(px, py, px, cy, "muted", 1.2, dash=True)
    f.line(px, py, cx, py, "muted", 1.2, dash=True)
    f.dot(cx, cy, "ink", 4.5)
    f.text(cx + 9, cy - 11, "port", "muted", 12, "start")
    f.text(cx + 58, cy - 52, "bearing 220°", "path", 13, "start", bold=True)
    f.text(cx + 54, cy + 64, "−130°", "compare", 13, "start", bold=True)
    f.text((cx + px) / 2, py + 15, "77.1 km west", "ink", 12.5)
    f.text(px - 8, (cy + py) / 2, "91.9 km south", "ink", 12.5, "end")
    tx = 420
    f.text(tx, 96, "bearing: from north,", "path", 13, "start", bold=True)
    f.text(tx, 115, "clockwise", "path", 13, "start", bold=True)
    f.text(tx, 152, "usual angle: from east,", "compare", 13, "start", bold=True)
    f.text(tx, 171, "counter-clockwise", "compare", 13, "start", bold=True)
    f.text(tx, 208, "*θ* = 90° − bearing", "ink", 13.5, "start")
    return f


@figure("uc-two-angles")
def _():
    f = Fig(660, 300, "A unit circle and a level line at the height 0.6. The line cuts the circle at two points, at 36.87 degrees on the right and at 143.13 degrees on the left, mirror images in the y-axis. The arc of the circle between the two points, over the top, lies above the line.")
    cx, cy, r = 200, 160, 112
    _unit(f, cx, cy, r, 16)
    a = math.degrees(math.asin(0.6))
    y = cy - 0.6 * r
    f.line(cx - r - 30, y, cx + r + 30, y, "warn", 1.6, dash=True)
    f.arc(cx, cy, r, a, 180 - a, "path", 4.5)
    for deg, colour in ((a, "path"), (180 - a, "compare")):
        px, py = _at(cx, cy, r, deg)
        f.line(cx, cy, px, py, colour, 2)
        f.dot(px, py, colour, 5)
    f.arc(cx, cy, 30, 0, a, "path", 1.3)
    f.arc(cx, cy, 44, 0, 180 - a, "compare", 1.3)
    f.text(cx + r + 36, y, "height 0.6", "warn", 12.5, "start", bold=True)
    f.text(cx + r * 0.8 + 12, y - 16, "36.87°", "path", 13, "start", bold=True)
    f.text(cx - r * 0.8 - 12, y - 16, "143.13°", "compare", 13, "end", bold=True)
    tx = 430
    f.text(tx, 132, "sin *θ* = 0.6 at two angles", "ink", 13, "start")
    f.text(tx, 156, "sin *θ* > 0.6 on the arc", "path", 13, "start", bold=True)
    f.text(tx, 175, "between them", "path", 13, "start", bold=True)
    f.text(tx, 212, "143.13° = 180° − 36.87°", "compare", 13, "start", bold=True)
    return f


@figure("uc-chord")
def _():
    f = Fig(660, 300, "Left: a unit circle with the point A at 75 degrees and the point B at 15 degrees, the two radii and the chord from A to B. The angle between the radii is alpha minus beta. Right: the same picture turned clockwise until B lies at the point (1, 0). A is now at the angle alpha minus beta, and the chord has the same length.")
    r, cy = 100, 158
    for cx, turn in ((140, 0), (490, 15)):
        _unit(f, cx, cy, r, 14, names=False)
        ax, ay = _at(cx, cy, r, 75 - turn)
        bx, by = _at(cx, cy, r, 15 - turn)
        f.poly([(cx, cy), (ax, ay), (bx, by)], "muted", "active", 1, closed=True)
        f.line(cx, cy, ax, ay, "ink", 1.8)
        f.line(cx, cy, bx, by, "ink", 1.8)
        f.line(ax, ay, bx, by, "path", 3.4)
        f.arc(cx, cy, 34, 15 - turn, 75 - turn, "compare", 1.6)
        f.dot(ax, ay, "ink", 5)
        f.dot(bx, by, "ink", 5)
        f.text(ax + 4, ay - 14, "*A*", "ink", 14, bold=True)
        mx, my = _at(cx, cy, 52, 45 - turn)
        f.text(mx + 4, my, "*α* − *β*", "compare", 12.5, "start", bold=True)
        if turn:
            f.text(bx + 10, by + 16, "*B* = (1, 0)", "ink", 13, "start", bold=True)
        else:
            f.text(bx + 12, by - 2, "*B*", "ink", 14, "start", bold=True)
        dx, dy = _at(cx, cy, r + 4, 45 - turn)
        f.text(dx + 12, dy - 8, "*d*", "path", 14, "start", bold=True)
    f.line(278, cy - 30, 342, cy - 30, "ink", 1.4, arrow=True)
    f.text(310, cy - 46, "turn by −*β*", "muted", 12.5)
    f.text(310, cy - 8, "*d* stays", "muted", 12.5)
    return f


# -- 6.4 sine waves -----------------------------------------------------------

_BERLIN = {21: 8.489, 52: 10.348, 80: 12.255, 111: 14.343, 141: 16.066, 172: 16.833, 202: 16.084, 233: 14.326, 264: 12.267, 294: 10.256, 325: 8.439, 355: 7.651}


def _berlin(d):
    """The sine model of lesson 6.4 for the length of the day in Berlin, in hours."""
    return 12.24 + 4.59 * math.sin(2 * math.pi * (d - 80) / 365)


def _zigzag(d):
    """The first guess of lesson 6.4: straight lines between the shortest and the longest day."""
    if d <= 172:
        return 7.65 + 9.18 * (d + 10) / 182
    if d <= 355:
        return 16.83 - 9.18 * (d - 172) / 183
    return 7.65 + 9.18 * (d - 355) / 182


def _curve(f, fn, x0, x1, sx, sy, ox, oy, colour, width, dash=False, steps=240):
    """The graph of fn between x0 and x1, drawn with the scales sx and sy from the origin (ox, oy)."""
    pts = [(ox + sx * (x0 + (x1 - x0) * i / steps), oy - sy * fn(x0 + (x1 - x0) * i / steps)) for i in range(steps + 1)]
    f.poly(pts, colour, None, width, dash=dash)


@figure("sw-daylight")
def _():
    f = Fig(660, 330, "The length of the day in Berlin against the day of the year. Twelve dots from the almanac lie on a smooth wave between 7.65 hours in late December and 16.83 hours in late June. A dashed zigzag of straight lines joins the shortest and the longest day and lies well above the dots in January and February. A smooth sine curve runs close to all the dots.")
    ax = Axes(f, (62, 26, 560, 256), (0, 365), (6, 18), grid=(50, 2), ticks=(50, 2), xname="", yname="hours")
    ax.label(182, 6, "day of the year", "muted", 12, dy=36)
    ax.plot(_zigzag, "muted", 1.6, dash=True)
    ax.plot(_berlin, "path", 2.6)
    for day, hours in _BERLIN.items():
        ax.dot(day, hours, "ink")
    ax.dot(21, _zigzag(21), "warn")
    ax.label(21, _zigzag(21), "first guess, 9:13", "warn", 12.5, "start", dx=10, dy=-4, bold=True)
    ax.label(21, 8.489, "almanac, 8:29", "ink", 12.5, "start", dx=12, dy=17)
    ax.label(172, 16.83, "21 June, 16:50", "ink", 12.5, dy=-14)
    ax.label(355, 7.65, "21 Dec, 7:39", "ink", 12.5, "end", dx=-6, dy=16)
    return f


@figure("sw-unroll")
def _():
    f = Fig(660, 300, "Left: a unit circle with a point at an angle of 50 degrees and its height marked. Right: a graph of the height against the angle from 0 to 360 degrees. The height of the point is carried across by a dashed level line to the graph at 50 degrees. The curve starts at 0, rises to 1 at 90 degrees, falls through 0 at 180 degrees to minus 1 at 270 degrees and returns to 0 at 360 degrees.")
    cx, cy, r, deg = 110, 150, 82, 50
    _unit(f, cx, cy, r, 12, names=False)
    px, py = _at(cx, cy, r, deg)
    f.line(cx, cy, px, py, "ink", 1.8)
    f.line(px, cy, px, py, "path", 3.2)
    f.arc(cx, cy, 26, 0, deg, "ink", 1.2)
    f.text(cx + 34, cy - 12, "*θ*", "ink", 13, "start")
    f.dot(px, py, "ink", 4.5)
    ox, sx = 258, 1.0
    f.line(ox - 6, cy, ox + 384, cy, "muted", 1.2, arrow=True)
    f.line(ox, cy + r + 16, ox, cy - r - 16, "muted", 1.2, arrow=True)
    _curve(f, lambda x: math.sin(math.radians(x)), 0, 360, sx, r, ox, cy, "path", 2.6)
    f.line(px, py, ox + deg * sx, py, "muted", 1.2, dash=True)
    f.line(ox + deg * sx, cy, ox + deg * sx, py, "path", 3.2)
    f.dot(ox + deg * sx, py, "ink", 4.5)
    f.text(ox + deg * sx, cy + 15, "*θ*", "ink", 13)
    for a, name in ((90, "90°"), (180, "180°"), (270, "270°"), (360, "360°")):
        f.line(ox + a * sx, cy - 4, ox + a * sx, cy + 4, "muted", 1.2)
        f.text(ox + a * sx + (20 if a == 180 else -18 if a == 360 else 0), cy + (16 if a in (90, 360) else -14), name, "muted", 12)
        f.dot(ox + a * sx, cy - r * math.sin(math.radians(a)), "compare", 4.5)
    f.dot(ox, cy, "compare", 4.5)
    f.text(ox - 10, cy - r, "1", "muted", 12, "end")
    f.text(ox - 10, cy + r, "−1", "muted", 12, "end")
    f.line(ox - 4, cy - r, ox + 4, cy - r, "muted", 1.2)
    f.line(ox - 4, cy + r, ox + 4, cy + r, "muted", 1.2)
    f.text(ox + 384, cy - 14, "angle", "muted", 12, "end")
    f.text(ox + 90 * sx, cy - r - 14, "top", "compare", 12.5, bold=True)
    f.text(ox + 270 * sx, cy + r + 16, "bottom", "compare", 12.5, bold=True)
    return f


@figure("sw-parts")
def _():
    f = Fig(660, 302, "A sine wave over nearly two periods with its parts labelled. A dashed level line through the middle is the midline c. An arrow from the midline up to a top is the amplitude A. A brace from one top to the next is the period T. The tops are at c plus A and the bottoms at c minus A.")
    ox, mid, amp, per = 60, 160, 78, 300
    f.line(ox - 10, 272, ox + 560, 272, "muted", 1.2, arrow=True)
    f.text(ox + 560, 287, "time", "muted", 12, "end")
    f.line(ox - 10, mid, ox + 550, mid, "muted", 1.3, dash=True)
    _curve(f, lambda x: math.sin(2 * math.pi * x / per), 0, 540, 1.0, amp, ox, mid, "path", 2.8)
    t1, t2 = ox + per / 4, ox + 5 * per / 4
    f.line(t1, mid, t1, mid - amp, "compare", 2, arrow=True)
    f.text(t1 + 8, mid - amp / 2, "*A*", "compare", 14, "start", bold=True)
    f.text(ox - 4, mid + 34, "amplitude *A*:", "compare", 12.5, "start", bold=True)
    f.text(ox - 4, mid + 52, "from the midline to a top", "compare", 12.5, "start")
    f.text(ox + 554, mid - 12, "midline *c*", "muted", 12.5, "end")
    f.line(t1, mid - amp - 12, t1, mid - amp - 30, "ink", 1)
    f.line(t2, mid - amp - 12, t2, mid - amp - 30, "ink", 1)
    f.line(t1, mid - amp - 24, t2, mid - amp - 24, "ink", 1.3, arrow=True)
    f.line(t2, mid - amp - 24, t1, mid - amp - 24, "ink", 1.3, arrow=True)
    f.text((t1 + t2) / 2, mid - amp - 38, "period *T*", "ink", 13, bold=True)
    f.dot(t1, mid - amp, "ink", 4.5)
    f.dot(t2, mid - amp, "ink", 4.5)
    bx = ox + 3 * per / 4
    f.dot(bx, mid + amp, "ink", 4.5)
    f.text(t2 + 12, mid - amp - 8, "top: *c* + *A*", "ink", 12.5, "start")
    f.text(bx, mid + amp + 19, "bottom: *c* − *A*", "ink", 12.5)
    return f


@figure("sw-phase")
def _():
    f = Fig(660, 290, "Two sine waves with the same amplitude and period on one pair of axes. One crosses the middle line going up at the angle 0. The other has its top there: it is a quarter of a period, 90 degrees, ahead. An arrow between the two tops marks the head start.")
    ox, mid, amp, sx = 150, 150, 84, 1.05
    f.line(ox - 110, mid, ox + 490, mid, "muted", 1.2, arrow=True)
    f.line(ox, mid + amp + 22, ox, mid - amp - 30, "muted", 1.2, arrow=True)
    _curve(f, lambda x: math.sin(math.radians(x)), -100, 450, sx, amp, ox, mid, "path", 2.6)
    _curve(f, lambda x: math.sin(math.radians(x + 90)), -100, 450, sx, amp, ox, mid, "compare", 2.6)
    for a, name in ((90, "90°"), (180, "180°"), (270, "270°"), (360, "360°")):
        f.line(ox + a * sx, mid - 4, ox + a * sx, mid + 4, "muted", 1.2)
        f.text(ox + a * sx, mid + amp + 24, name, "muted", 12)
    f.dot(ox, mid - amp, "compare", 4.5)
    f.dot(ox + 90 * sx, mid - amp, "path", 4.5)
    f.line(ox + 90 * sx - 4, mid - amp - 16, ox + 4, mid - amp - 16, "ink", 1.3, arrow=True)
    f.text(ox + 45 * sx, mid - amp - 30, "ahead by 90°", "ink", 12.5, bold=True)
    f.text(ox + 208 * sx, mid - amp - 24, "sin *θ*", "path", 13.5, bold=True)
    f.text(ox + 330 * sx, mid - amp - 24, "sin(*θ* + 90°) = cos *θ*", "compare", 13.5, bold=True)
    return f


@figure("sw-mains")
def _():
    f = Fig(660, 320, "One period of the voltage in a socket, from 0 to 20 milliseconds: a sine wave with the tops plus and minus 325 volts. A dashed level line at 200 volts crosses the rising curve at 2.11 milliseconds and the falling curve at 7.89 milliseconds. The top is at 5 milliseconds.")
    ax = Axes(f, (70, 26, 540, 260), (0, 20), (-400, 400), grid=(2.5, 100), ticks=(5, 200), xname="", yname="volts")
    ax.label(10, -400, "time in ms", "muted", 12, dy=20)
    ax.plot(lambda t: 325 * math.sin(2 * math.pi * t / 20), "path", 2.6)
    ax.seg(0, 200, 20, 200, "warn", 1.4, dash=True)
    for t in (2.11, 7.89):
        ax.seg(t, 0, t, 200, "warn", 1.2, dash=True)
        ax.dot(t, 200, "warn")
    ax.label(2.11, 0, "2.11", "warn", 12.5, dy=15, bold=True)
    ax.label(7.89, 0, "7.89", "warn", 12.5, dy=15, bold=True)
    ax.dot(5, 325, "ink")
    ax.label(5, 325, "top: 325 V at 5 ms", "ink", 12.5, "start", dx=10, dy=-6)
    ax.label(20, 200, "200 V", "warn", 12.5, "end", dx=-4, dy=-10, bold=True)
    return f


@figure("sw-breath")
def _():
    f = Fig(660, 312, "The volume of air in the lungs over 10 seconds, two breaths. The wave starts at its lowest value, 2.4 litres, crosses the midline of 2.65 litres going up after 1.25 seconds, reaches its top of 2.9 litres after 2.5 seconds and is at the bottom again after 5 seconds.")
    ax = Axes(f, (70, 26, 540, 236), (0, 10), (2.2, 3.0), grid=(1.25, 0.1), ticks=(2.5, 0.2), xname="", yname="litres")
    ax.label(5, 2.2, "time in s", "muted", 12, dy=36)
    ax.seg(0, 2.65, 10, 2.65, "muted", 1.3, dash=True)
    ax.plot(lambda t: 2.65 + 0.25 * math.sin(2 * math.pi * (t - 1.25) / 5), "path", 2.6)
    ax.dot(0, 2.4, "ink")
    ax.dot(1.25, 2.65, "compare")
    ax.dot(2.5, 2.9, "ink")
    ax.label(1.25, 2.65, "crossing at 1.25 s", "compare", 12.5, "start", dx=10, dy=13, bold=True)
    ax.label(2.5, 2.9, "top: 2.9 L", "ink", 12.5, dy=-13)
    ax.label(0, 2.4, "start: 2.4 L", "ink", 12.5, "start", dx=10, dy=12)
    ax.label(5, 2.65, "midline 2.65 L", "muted", 12.5, dy=-11)
    return f


@figure("sw-graph")
def _():
    f = Fig(660, 310, "A sine wave on a grid, for times from minus 2 to 16. A top is marked at the time 2 with the value 7, and the next bottom at the time 8 with the value minus 1.")
    ax = Axes(f, (60, 24, 560, 256), (-2, 16), (-2, 8), grid=(1, 1), ticks=(2, 2), xname="*t*", yname="*y*")
    ax.plot(lambda t: 3 + 4 * math.cos(2 * math.pi * (t - 2) / 12), "path", 2.6)
    ax.dot(2, 7, "ink")
    ax.label(2, 7, "(2, 7)", "ink", 13, "start", dx=9, dy=-6, bold=True)
    ax.dot(8, -1, "ink")
    ax.label(8, -1, "(8, −1)", "ink", 13, "start", dx=9, dy=12, bold=True)
    return f


@figure("sw-alias")
def _():
    f = Fig(660, 300, "One second of a fast sine wave of 7 hertz, drawn thin, with eight measured points an eighth of a second apart. A slow wave of 1 hertz, turned upside down and drawn thick, passes through all eight points.")
    ax = Axes(f, (60, 24, 560, 240), (0, 1), (-1.3, 1.3), grid=(0.125, 0.5), ticks=(0.25, 1), xname="", yname="")
    ax.label(0.5, -1.3, "time in s", "muted", 12, dy=20)
    ax.plot(lambda t: math.sin(2 * math.pi * 7 * t), "muted", 1.3, samples=900)
    ax.plot(lambda t: -math.sin(2 * math.pi * t), "path", 2.8)
    for k in range(9):
        ax.dot(k / 8, -math.sin(2 * math.pi * k / 8), "warn")
    ax.label(0.80, 1.0, "what the points suggest: 1 Hz", "path", 12.5, "end", dx=-14, dy=-12, bold=True)
    ax.label(0.36, -1.0, "the wave that was measured: 7 Hz", "muted", 12.5, "start", dx=6, dy=20)
    return f
