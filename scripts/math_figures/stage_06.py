"""Figures of Stage 6, Trigonometry."""

from __future__ import annotations

import math

from . import Axes, Fig, figure, n, show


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


# -- 6.5 tangent and the reciprocal functions --


def _tan(x):
    """The tangent of an angle in degrees."""
    return math.tan(math.radians(x))


def _sec(x):
    """The secant of an angle in degrees."""
    return 1 / math.cos(math.radians(x))


def _minus(v):
    """A number as text, with a proper minus sign."""
    return f"{v:g}".replace("-", "−")


def _own_ticks(ax, xs, ys, bottom, left, unit=""):
    """Tick labels below and to the left of the box, clear of asymptotes."""
    for v in xs:
        ax.label(v, bottom, _minus(v) + unit, "muted", 11, dy=14)
    for v in ys:
        ax.label(left, v, _minus(v), "muted", 11, "end", dx=-8)


@figure("tan-lighthouse")
def _():
    f = Fig(660, 262, "A lighthouse seen from above. The lamp stands on a rock 2 kilometres from a straight coast, opposite the point P. Five beams leave the lamp, 15 degrees apart, for the times 1 to 5 seconds. They meet the coast at 0.54, 1.15, 2.00, 3.46 and 7.46 kilometres from P, so the gaps between the spots grow quickly although the angles are equal. A second beam points the opposite way, out to sea.")
    k, px, coast = 68, 96, 70
    lx, ly = px, coast + 2 * k
    f.rect(20, 18, 620, coast - 18, "muted", "active", 1)
    f.line(20, coast, 640, coast, "ink", 2)
    f.line(lx, ly, px, coast, "muted", 1.2, dash=True)
    f.text(lx - 10, (ly + coast) / 2, "2 km", "muted", 12.5, "end")
    f.text(px, coast - 14, "P", "ink", 12.5, bold=True)
    f.text(px, coast - 34, "0 s", "muted", 11.5)
    for t in range(1, 6):
        x = px + k * 2 * _tan(15 * t)
        f.line(lx, ly, x, coast, "path", 1.6)
        f.dot(x, coast, "path", 4)
        f.text(x, coast - 14, f"{2 * _tan(15 * t):.2f}" + (" km" if t == 5 else ""), "ink", 12, bold=True)
        f.text(x, coast - 34, f"{t} s", "muted", 11.5)
        f.arc(lx, ly, 46, 90 - 15 * t, 105 - 15 * t, "muted", 1.1)
    f.arc(lx, ly, 150, 15, 30, "ink", 1.3)
    tx, ty = _at(lx, ly, 168, 22.5)
    f.text(tx, ty, "15°", "ink", 12.5)
    bx, by = _at(lx, ly, 70, 195)
    f.line(lx, ly, bx, by, "path", 1.4, dash=True)
    f.text(bx + 4, by + 14, "second beam", "muted", 11.5, "start")
    f.dot(lx, ly, "ink", 5)
    f.text(lx + 12, ly + 14, "lamp on the rock", "ink", 12.5, "start")
    f.text(630, coast + 16, "sea", "muted", 12, "end")
    return f


@figure("tan-line")
def _():
    f = Fig(660, 400, "A unit circle with a vertical line, the wall, touching it on the right at the point 1, 0. A line from the centre at 35 degrees meets the wall at the height 0.70. A line at 60 degrees meets it at the height 1.73. The line of the angle 120 degrees points up and to the left, away from the wall. Drawn backwards through the centre it meets the wall at the height minus 1.73, below the axis.")
    cx, cy, r = 240, 205, 85
    _unit(f, cx, cy, r, 24)
    wall = cx + r
    f.line(wall, 26, wall, 386, "ink", 2.2)
    f.text(wall + 10, 34, "the wall", "muted", 12.5, "start")
    for deg, colour in ((35, "path"), (60, "compare")):
        y = cy - r * _tan(deg)
        f.line(cx, cy, wall, y, colour, 2)
        f.dot(wall, y, colour, 4.5)
        f.text(wall + 12, y, f"tan {deg}° = {_tan(deg):.2f}", colour, 13, "start", bold=True)
    px, py = _at(cx, cy, r + 34, 120)
    f.line(cx, cy, px, py, "done", 2)
    y = cy - r * _tan(120)
    f.line(cx, cy, wall, y, "done", 1.6, dash=True)
    f.dot(wall, y, "done", 4.5)
    f.text(wall + 12, y, "tan 120° = −1.73", "done", 13, "start", bold=True)
    f.arc(cx, cy, 30, 0, 35, "path", 1.3)
    f.arc(cx, cy, 42, 0, 60, "compare", 1.3)
    f.arc(cx, cy, 20, 0, 120, "done", 1.3)
    for rad_, deg, label, colour in ((54, 18, "35°", "path"), (72, 47, "60°", "compare"), (46, 141, "120°", "done")):
        tx, ty = _at(cx, cy, rad_, deg)
        f.text(tx, ty, label, colour, 12)
    f.text(cx + r / 2 + 8, cy + 14, "1", "ink", 13, bold=True)
    f.dot(wall, cy, "ink", 4)
    return f


@figure("tan-graph")
def _():
    f = Fig(660, 350, "The graph of the tangent from minus 270 to 270 degrees. It has three branches. Each one rises from far below to far above, passes through zero at minus 180, 0 and 180 degrees, and has the values minus 1 and 1 at 45 degrees on either side of its zero. Dashed vertical asymptotes stand at minus 270, minus 90, 90 and 270 degrees. An arrow marks one period of 180 degrees between two asymptotes.")
    ax = Axes(f, (56, 26, 560, 280), (-270, 270), (-5, 5), grid=(45, 1), ticks=(90, 1), xname="", yname="tan θ", tick_labels=False)
    _own_ticks(ax, (-270, -180, -90, 0, 90, 180, 270), (-4, -2, 2, 4), -5, -270, "°")
    for v in (-270, -90, 90, 270):
        ax.seg(v, -5, v, 5, "warn", 1.3, dash=True)
    for c in (-180, 0, 180):
        ax.plot(_tan, "path", 2.6, domain=(c - 78.6, c + 78.6))
    ax.dot(0, 0, "ink")
    ax.seg(0, 1, 45, 1, "ink", 1, dash=True)
    ax.seg(45, 0, 45, 1, "ink", 1, dash=True)
    ax.seg(0, -1, -45, -1, "ink", 1, dash=True)
    ax.seg(-45, 0, -45, -1, "ink", 1, dash=True)
    ax.dot(45, 1, "ink")
    ax.dot(-45, -1, "ink")
    ax.label(45, 0, "45°", "ink", 11.5, dy=14)
    ax.label(0, 1, "1", "ink", 11.5, "end", dx=-7)
    ax.label(-45, 0, "−45°", "ink", 11.5, dy=-11)
    ax.label(0, -1, "−1", "ink", 11.5, "start", dx=7)
    ax.seg(180, -4.4, 268, -4.4, "muted", 1.2, arrow=True)
    ax.seg(180, -4.4, 92, -4.4, "muted", 1.2, arrow=True)
    ax.label(190, -4.4, "one period: 180°", "muted", 12, dy=-11)
    ax.label(90, 5, "asymptote", "warn", 11.5, "start", dx=6, dy=10)
    return f


@figure("tan-sec-graph")
def _():
    f = Fig(660, 340, "The cosine as a dashed wave and the secant as a row of separate curves, from minus 180 to 450 degrees. Where the cosine has a hill with the top 1, the secant has a valley that rests on it with the lowest value 1. Where the cosine has a valley with the bottom minus 1, the secant has a hill that hangs below it with the highest value minus 1. Dashed vertical asymptotes stand at minus 90, 90, 270 and 450 degrees, where the cosine is zero. The secant has no values between minus 1 and 1.")
    ax = Axes(f, (56, 26, 560, 270), (-180, 450), (-4, 4), grid=(90, 1), ticks=(90, 1), xname="", yname="", tick_labels=False)
    _own_ticks(ax, (-180, -90, 0, 90, 180, 270, 360, 450), (-3, -1, 1, 3), -4, -180, "°")
    for v in (-90, 90, 270, 450):
        ax.seg(v, -4, v, 4, "warn", 1.3, dash=True)
    ax.plot(lambda x: math.cos(math.radians(x)), "muted", 1.8, dash=True)
    for a, b in ((-180, -104.6), (-75.4, 75.4), (104.6, 255.4), (284.6, 435.4)):
        ax.plot(_sec, "path", 2.6, domain=(a, b))
    for x, y in ((-180, -1), (0, 1), (180, -1), (360, 1)):
        ax.dot(x, y, "ink")
    ax.label(37, 3.0, "sec θ", "path", 13, bold=True)
    ax.label(360, 0.45, "cos θ", "muted", 12.5)
    ax.label(180, 0.45, "nothing between −1 and 1", "ink", 11.5)
    return f


@figure("tan-cot-line")
def _():
    f = Fig(660, 310, "A unit circle with a horizontal line, a second wall, touching it at the top. A line from the centre at the angle theta, here 35 degrees, meets this wall to the right of the middle. The distance from the middle of the wall to the meeting point is the cotangent of theta, and the length of the line from the centre up to the wall is the cosecant of theta. The height of the wall above the centre is 1. A second line, at 120 degrees, meets the wall to the left of the middle, where the cotangent is minus 0.58.")
    cx, cy, r = 190, 172, 105
    _unit(f, cx, cy, r, 22)
    top = cy - r
    f.line(36, top, 624, top, "ink", 2.2)
    f.text(618, top + 16, "the wall along the top", "muted", 12.5, "end")
    hit = cx + r / _tan(35)
    f.line(cx, cy, hit, top, "path", 2.2)
    f.dot(hit, top, "path", 4.5)
    f.brace(cx, hit, top - 8, "cot θ", "path", below=False)
    f.text((cx + hit) / 2 - 12, (cy + top) / 2 - 12, "csc θ", "path", 13.5, "end", bold=True)
    f.arc(cx, cy, 34, 0, 35, "path", 1.3)
    tx, ty = _at(cx, cy, 48, 17)
    f.text(tx, ty, "θ", "path", 13)
    f.text(cx + 9, (cy + top) / 2 + 24, "1", "ink", 13, "start", bold=True)
    hit2 = cx + r / _tan(120)
    f.line(cx, cy, hit2, top, "compare", 1.6)
    f.dot(hit2, top, "compare", 4.5)
    f.text(hit2 - 4, top - 14, "cot 120° = −0.58", "compare", 12.5, "end", bold=True)
    return f


@figure("tan-cot-csc-graph")
def _():
    f = Fig(660, 320, "Two graphs from 0 to 360 degrees. On the left the cotangent: two branches that each fall from far above to far below, with zeros at 90 and 270 degrees and dashed asymptotes at 0, 180 and 360 degrees. On the right the sine as a dashed wave and the cosecant: a valley with the lowest value 1 resting on the hill of the sine at 90 degrees, and a hill with the highest value minus 1 hanging below the valley of the sine at 270 degrees, with the same three asymptotes.")
    left = Axes(f, (46, 30, 252, 240), (0, 360), (-4, 4), grid=(90, 1), ticks=(90, 1), xname="", yname="cot θ", tick_labels=False)
    right = Axes(f, (372, 30, 252, 240), (0, 360), (-4, 4), grid=(90, 1), ticks=(90, 1), xname="", yname="csc θ", tick_labels=False)
    for ax in (left, right):
        _own_ticks(ax, (0, 90, 180, 270, 360), (-3, -1, 1, 3), -4, 0, "°")
        for v in (0, 180, 360):
            ax.seg(v, -4, v, 4, "warn", 1.3, dash=True)
    for a, b in ((14.1, 165.9), (194.1, 345.9)):
        left.plot(lambda x: 1 / _tan(x), "path", 2.6, domain=(a, b))
    left.dot(90, 0, "ink")
    left.dot(270, 0, "ink")
    right.plot(lambda x: math.sin(math.radians(x)), "muted", 1.8, dash=True)
    for a, b in ((14.5, 165.5), (194.5, 345.5)):
        right.plot(lambda x: 1 / math.sin(math.radians(x)), "path", 2.6, domain=(a, b))
    right.dot(90, 1, "ink")
    right.dot(270, -1, "ink")
    right.label(90, 0.4, "sin θ", "muted", 12)
    return f


@figure("tan-triangles")
def _():
    f = Fig(660, 236, "Three right triangles with the same angle theta of 35 degrees, drawn side by side in growing size. The first has the sides cosine theta and sine theta and the hypotenuse 1. The second has the sides 1 and tangent theta and the hypotenuse secant theta. The third has the sides cotangent theta and 1 and the hypotenuse cosecant theta.")
    u, base, th = 120, 180, math.radians(35)
    specs = (
        (40, math.cos(th), math.sin(th), "cos θ", "sin θ", "1", "ends on the circle"),
        (205, 1, math.tan(th), "1", "tan θ", "sec θ", "ends on the wall at the right"),
        (395, 1 / math.tan(th), 1, "cot θ", "1", "csc θ", "ends on the wall along the top"),
    )
    for ox, w, h, below, side, hyp, note in specs:
        ex, ey = ox + u * w, base - u * h
        f.poly([(ox, base), (ex, base), (ex, ey)], "path", "active", 2, closed=True)
        _corner(f, ex, base, -1, 0, 0, -1)
        f.arc(ox, base, 28, 0, 35, "ink", 1.3)
        f.text(ox + 40, base - 11, "θ", "ink", 12.5)
        f.text((ox + ex) / 2 + 10, base + 14, below, "ink", 13, bold=True)
        f.text(ex + 8, (base + ey) / 2, side, "ink", 13, "start", bold=True)
        f.text((ox + ex) / 2 - 8, (base + ey) / 2 - 11, hyp, "ink", 13, "end", bold=True)
        f.text((ox + ex) / 2, base + 38, note, "muted", 11.5)
    return f


@figure("tan-harbour")
def _():
    f = Fig(660, 350, "The position of the spot of a harbour light along a quay, against the time from 0 to 40 seconds. The graph is a stretched tangent with zeros at 0, 20 and 40 seconds and dashed asymptotes at 10 and 30 seconds. Halfway between it has the values 1.5 and minus 1.5 kilometres. A dashed level line at 4 kilometres, the crane, is crossed at 7.72 seconds and again at 27.72 seconds.")
    ax = Axes(f, (62, 26, 556, 270), (0, 40), (-8, 8), grid=(5, 2), ticks=(5, 2), xname="", yname="km", tick_labels=False)
    _own_ticks(ax, (0, 5, 10, 15, 20, 25, 30, 35, 40), (-6, -4, -2, 2, 4, 6), -8, 0)
    ax.label(20, -8, "time in s", "muted", 12, dy=34)
    for v in (10, 30):
        ax.seg(v, -8, v, 8, "warn", 1.3, dash=True)
    for a, b in ((0, 8.82), (11.18, 28.82), (31.18, 40)):
        ax.plot(lambda t: 1.5 * _tan(9 * t), "path", 2.6, domain=(a, b))
    ax.seg(0, 4, 40, 4, "compare", 1.3, dash=True)
    ax.label(40, 4, "crane, 4 km", "compare", 12, "end", dx=-4, dy=-10, bold=True)
    for t in (7.716, 27.716):
        ax.dot(t, 4, "compare")
        ax.label(t, 4, f"{t:.2f} s", "compare", 12, "end", dx=-8, dy=-10, bold=True)
    for t, y in ((5, 1.5), (15, -1.5), (25, 1.5), (35, -1.5)):
        ax.dot(t, y, "ink", size=11)
    ax.label(10, 8, "no spot", "warn", 11.5, "start", dx=6, dy=10)
    ax.label(30, 8, "no spot", "warn", 11.5, "start", dx=6, dy=10)
    return f


@figure("tan-read")
def _():
    f = Fig(660, 340, "Part of a stretched tangent between t equal to minus 3 and 3. The middle branch rises between dashed asymptotes at t equal to minus 2 and 2. It passes through the marked points 0, 0 and 1, 3. Pieces of the neighbouring branches show at the left and right edges.")
    ax = Axes(f, (62, 26, 556, 270), (-3, 3), (-9, 9), grid=(1, 3), ticks=(1, 3), xname="", yname="y", tick_labels=False)
    _own_ticks(ax, (-3, -2, -1, 0, 1, 2, 3), (-6, -3, 3, 6), -9, -3)
    ax.label(0, -9, "t", "muted", 12.5, dy=32)
    for v in (-2, 2):
        ax.seg(v, -9, v, 9, "warn", 1.3, dash=True)
    for a, b in ((-3, -2.41), (-1.59, 1.59), (2.41, 3)):
        ax.plot(lambda t: 3 * _tan(45 * t), "path", 2.6, domain=(a, b))
    ax.dot(0, 0, "ink", "(0, 0)", dx=10, dy=13)
    ax.dot(1, 3, "ink", "(1, 3)", dx=10, dy=8)
    return f


def _kasten_young(z):
    """The air mass over a round Earth, by the formula of Kasten and Young (1989), z in degrees."""
    return 1 / (math.cos(math.radians(z)) + 0.50572 * (96.07995 - z) ** -1.6364)


@figure("tan-airmass")
def _():
    f = Fig(660, 300, "Left: a level layer of air above flat ground. One ray of sunlight comes straight down through the layer, a way of length 1. A second ray comes in at the angle z from the vertical, and its way through the layer has the length secant z. Right: the air mass against the angle z from 60 to 90 degrees. The secant and the curve for a round Earth run together up to about 80 degrees. Then the secant shoots upward without bound, while the curve for a round Earth ends at about 38 at 90 degrees.")
    f.rect(24, 70, 250, 120, "muted", "active", 1)
    f.line(14, 190, 284, 190, "ink", 2.2)
    f.text(266, 84, "air", "muted", 12.5, "end")
    f.text(266, 206, "ground", "muted", 12.5, "end")
    gx, gy, top = 60, 190, 70
    f.line(gx, gy, gx, top, "done", 2.4)
    f.line(gx, top, gx, top - 34, "done", 1.4, dash=True)
    sx = gx + 120 * _tan(50)
    f.line(gx, gy, sx, top, "path", 2.4)
    ex, ey = sx + 34 * math.sin(math.radians(50)), top - 34 * math.cos(math.radians(50))
    f.line(sx, top, ex, ey, "path", 1.4, dash=True)
    f.text(gx - 9, 130, "1", "done", 13.5, "end", bold=True)
    f.text((gx + sx) / 2 + 14, 142, "sec z", "path", 13.5, "start", bold=True)
    f.arc(gx, gy, 36, 40, 90, "ink", 1.3)
    tx, ty = _at(gx, gy, 50, 67)
    f.text(tx, ty, "z", "ink", 13)
    ax = Axes(f, (352, 28, 272, 220), (60, 90), (0, 40), grid=(5, 10), ticks=(10, 10), xname="", yname="air mass")
    ax.label(75, 0, "z, the angle from the vertical, in degrees", "muted", 11.5, dy=34)
    ax.plot(_sec, "path", 2.4, domain=(60, 88.5))
    ax.plot(_kasten_young, "compare", 2.4, domain=(60, 90))
    ax.dot(90, _kasten_young(90), "compare")
    ax.label(90, 38, "about 38 at the horizon", "compare", 11.5, "end", dx=-30, dy=-9)
    ax.label(87.6, 30, "sec z", "path", 12.5, "end", dx=-8, bold=True)
    ax.label(89.6, 4, "round Earth", "compare", 12.5, "end", bold=True)
    return f


@figure("tan-camera")
def _():
    f = Fig(660, 336, "A pinhole camera seen from the side: a front wall with a small hole and a back wall at the distance f behind it. Rays that come in at 20, 40 and 60 degrees to the axis pass through the hole and land on the back wall at 0.36, 0.84 and 1.73 times f below the axis. A dashed ray at 85 degrees runs almost along the front wall and leaves the picture long before it reaches the back wall.")
    hx, hy, fd = 300, 150, 90
    plate = hx + fd
    f.line(hx, 14, hx, hy - 7, "ink", 2.6)
    f.line(hx, hy + 7, hx, 316, "ink", 2.6)
    f.line(plate, 14, plate, 316, "ink", 2.6)
    f.line(40, hy, 620, hy, "muted", 1.1, dash=True)
    f.text(46, hy + 13, "axis", "muted", 11.5, "start")
    for deg, colour in ((20, "done"), (40, "path"), (60, "compare")):
        t = math.radians(deg)
        length = min(200, (hy - 16) / math.sin(t))
        ey = hy + fd * math.tan(t)
        f.line(hx - length * math.cos(t), hy - length * math.sin(t), plate, ey, colour, 1.8)
        f.dot(plate, ey, colour, 4.5)
        f.text(plate + 12, ey, f"{deg}°: r = {math.tan(t):.2f} f", colour, 12.5, "start", bold=True)
    t = math.radians(85)
    length = (hy - 16) / math.sin(t)
    f.line(hx - length * math.cos(t), hy - length * math.sin(t), hx + (316 - hy) / math.tan(t), 316, "muted", 1.5, dash=True)
    f.text(hx + 22, 326, "85°: r = 11.43 f, far off the picture", "muted", 12, "start")
    f.brace(hx, plate, 46, "f", "ink", below=False)
    f.arc(hx, hy, 52, 140, 180, "path", 1.3)
    tx, ty = _at(hx, hy, 68, 150)
    f.text(tx, ty, "θ", "path", 13)
    f.text(hx - 9, hy + 24, "pinhole", "ink", 12, "end")
    f.text(plate + 12, 24, "back wall", "ink", 12, "start")
    return f


@figure("tan-roof")
def _():
    f = Fig(660, 306, "A house seen from its end, 8.0 metres wide. The left half of the roof is drawn as a right triangle: the base is 4.0 metres, half the width, the angle at the wall is 35 degrees, the height at the ridge is 2.80 metres, and the sloping side, the rafter, is 4.88 metres long. The right half of the roof is dashed.")
    k, lx, eave, ground = 60, 90, 200, 258
    mx, rx, ry = lx + 4 * k, lx + 8 * k, eave - 2.80 * k
    f.poly([(lx, eave), (mx, eave), (mx, ry)], "path", "active", 2.2, closed=True)
    f.line(mx, ry, rx, eave, "ink", 1.6, dash=True)
    f.line(mx, eave, rx, eave, "muted", 1.2, dash=True)
    f.line(lx, eave, lx, ground, "ink", 2.2)
    f.line(rx, eave, rx, ground, "ink", 2.2)
    f.line(lx - 24, ground, rx + 24, ground, "ink", 1.6)
    _corner(f, mx, eave, -1, 0, 0, -1)
    f.arc(lx, eave, 44, 0, 35, "ink", 1.3)
    f.text(lx + 62, eave - 16, "35°", "ink", 12.5)
    f.text((lx + mx) / 2 + 20, eave + 15, "4.0 m", "ink", 13, bold=True)
    f.text(mx + 9, (eave + ry) / 2, "2.80 m", "ink", 13, "start", bold=True)
    f.text((lx + mx) / 2 - 10, (eave + ry) / 2 - 12, "rafter, 4.88 m", "ink", 13, "end", bold=True)
    f.text(mx, ry - 13, "ridge", "muted", 12)
    f.brace(lx, rx, ground + 8, "8.0 m", "muted", below=True)
    return f


@figure("tan-speed")
def _():
    f = Fig(660, 336, "The lighthouse seen from above, with the beam drawn twice: at the angle theta and after a small further turn by the angle h. The first beam has the length 2 secant theta. From its end on the coast a short step s goes sideways, at right angles to the beam, across to the second beam. The two spots on the coast are the distance w apart. The step s, the piece w of the coast and the end of the second beam form a small right triangle, with the angle theta between s and w.")
    lx, ly, coast, d = 110, 290, 70, 220
    t1, t2 = math.radians(48), math.radians(57)
    s1, s2 = lx + d * math.tan(t1), lx + d * math.tan(t2)
    f.line(30, coast, 632, coast, "ink", 2)
    f.text(626, coast - 13, "coast", "muted", 12.5, "end")
    f.line(lx, ly, lx, coast, "muted", 1.2, dash=True)
    f.text(lx - 9, (ly + coast) / 2, "2", "muted", 13, "end")
    f.text(lx, coast - 13, "P", "ink", 12.5, bold=True)
    f.line(lx, ly, s1, coast, "path", 2.2)
    f.line(lx, ly, s2, coast, "path", 1.6, dash=True)
    ux, uy = math.cos(t1), math.sin(t1)
    bx, by = math.sin(t2), -math.cos(t2)
    det = ux * by - bx * uy
    m = (ux * (coast - ly) - uy * (s1 - lx)) / det
    qx, qy = lx + m * bx, ly + m * by
    f.line(s1, coast, s2, coast, "compare", 4.5)
    f.line(s1, coast, qx, qy, "warn", 3.2)
    _corner(f, qx, qy, -ux, -uy, bx, by, 8, "ink")
    f.text((s1 + s2) / 2, coast - 13, "w", "compare", 14, bold=True)
    f.text((s1 + qx) / 2 - 11, (coast + qy) / 2 + 9, "s", "warn", 14, "end", bold=True)
    f.arc(s1, coast, 30, 312, 360, "ink", 1.2)
    tx, ty = _at(s1, coast, 44, -20)
    f.text(tx, ty, "θ", "ink", 12.5)
    f.arc(lx, ly, 46, 42, 90, "ink", 1.3)
    tx, ty = _at(lx, ly, 60, 68)
    f.text(tx, ty, "θ", "ink", 13)
    f.arc(lx, ly, 124, 33, 42, "ink", 1.3)
    tx, ty = _at(lx, ly, 142, 37.5)
    f.text(tx, ty, "h", "ink", 13)
    f.text((lx + s1) / 2 - 10, (ly + coast) / 2 - 12, "2 sec θ", "path", 13, "end", bold=True)
    f.dot(lx, ly, "ink", 5)
    f.text(lx + 12, ly + 14, "lamp", "ink", 12.5, "start")
    return f


# -- 6.6 inverse trigonometric functions --


def _asin(x):
    """The arcsine in degrees."""
    return math.degrees(math.asin(max(-1.0, min(1.0, x))))


def _acos(x):
    """The arccosine in degrees."""
    return math.degrees(math.acos(max(-1.0, min(1.0, x))))


def _atan(x):
    """The arctangent in degrees."""
    return math.degrees(math.atan(x))


def _june_day(lat):
    """Hours of daylight on 21 June by the sunrise formula; 24 where the Sun does not set."""
    x = -_tan(lat) * _tan(23.44)
    return 24.0 if x <= -1 else 2 * _acos(x) / 15


@figure("inv-rescue")
def _():
    f = Fig(660, 330, "A map with north at the top. The base is at the centre. The hiker is 7.2 kilometres west and 9.6 kilometres south of it, 12 kilometres away on the bearing 216.87 degrees. The course that the app gives points the opposite way, to the north-east, on the bearing 36.87 degrees. The two directions lie on one straight line through the base.")
    cx, cy, k = 300, 165, 11
    hx, hy = cx - 7.2 * k, cy + 9.6 * k
    ax_, ay_ = cx + 7.2 * k, cy - 9.6 * k
    f.line(cx - 190, cy, cx + 190, cy, "muted", 1, dash=True)
    f.line(cx, cy + 140, cx, cy - 140, "muted", 1, dash=True)
    f.text(cx, cy - 152, "N", "muted", 13, bold=True)
    f.text(cx + 202, cy, "E", "muted", 13, bold=True)
    f.text(cx, cy + 152, "S", "muted", 13, bold=True)
    f.text(cx - 202, cy, "W", "muted", 13, bold=True)
    f.line(cx, cy, hx, cy, "ink", 1.4)
    f.line(hx, cy, hx, hy, "ink", 1.4)
    _corner(f, hx, cy, 1, 0, 0, 1, 9, "muted")
    f.text((cx + hx) / 2, cy - 11, "7.2 km", "ink", 12.5)
    f.text(hx - 8, (cy + hy) / 2, "9.6 km", "ink", 12.5, "end")
    f.line(cx, cy, hx, hy, "done", 2.4, arrow=True)
    f.line(cx, cy, ax_, ay_, "warn", 2.4, arrow=True)
    f.arc(cx, cy, 46, 53.13, 90, "warn", 1.4)
    f.text(cx + 17, cy - 60, "36.87°", "warn", 12)
    f.dot(cx, cy, "ink", 5)
    f.text(cx + 12, cy + 14, "base", "ink", 12.5, "start")
    f.dot(hx, hy, "done", 5)
    f.text(hx + 12, hy + 6, "hiker: 12 km away, bearing 216.87°", "done", 12.5, "start", bold=True)
    f.text(ax_ + 12, ay_ + 2, "the app's course: bearing 36.87°", "warn", 12.5, "start", bold=True)
    return f


@figure("inv-arcsin")
def _():
    f = Fig(660, 306, "Two graphs. On the left the sine wave from minus 360 to 360 degrees, with the piece from minus 90 to 90 degrees drawn heavily. On that piece the sine climbs from minus 1 to 1 and takes every value once. On the right the arcsine, for x from minus 1 to 1. It climbs from minus 90 degrees to 90 degrees, is flattest in the middle and stands upright at both ends.")
    ax = Axes(f, (50, 30, 300, 220), (-360, 360), (-1.5, 1.5), grid=(90, 0.5), ticks=(90, 0.5), xname="", yname="", tick_labels=False)
    _own_ticks(ax, (-360, -180, -90, 90, 180, 360), (-1, 1), -1.5, -360, "°")
    ax.plot(lambda x: math.sin(math.radians(x)), "muted", 1.8)
    ax.plot(lambda x: math.sin(math.radians(x)), "path", 3.4, domain=(-90, 90))
    ax.dot(-90, -1, "path")
    ax.dot(90, 1, "path")
    ax.label(0, -1.5, "θ", "muted", 12.5, dy=32)
    ax.label(-360, 1.5, "sin θ", "ink", 13, "start", dx=6, dy=-12, bold=True)
    bx = Axes(f, (430, 30, 190, 220), (-1.25, 1.25), (-110, 110), grid=(0.5, 45), ticks=(0.5, 45), xname="", yname="", tick_labels=False)
    for v in (-1, 1):
        bx.label(v, -110, _minus(v), "muted", 11, dy=14)
    for v in (-90, -45, 45, 90):
        bx.label(-1.25, v, _minus(v) + "°", "muted", 11, "end", dx=-8)
    bx.plot(_asin, "path", 3.4, domain=(-1, 1))
    bx.dot(-1, -90, "path")
    bx.dot(1, 90, "path")
    bx.seg(0.5, 0, 0.5, 30, "ink", 1, dash=True)
    bx.seg(0, 30, 0.5, 30, "ink", 1, dash=True)
    bx.dot(0.5, 30, "ink")
    bx.label(0.5, 0, "0.5", "ink", 11.5, dy=13)
    bx.label(0, 30, "30°", "ink", 11.5, "end", dx=-7)
    bx.label(0, -110, "*x*", "muted", 12.5, dy=32)
    bx.label(-1.25, 110, "arcsin *x*", "ink", 13, "start", dx=6, dy=-12, bold=True)
    return f


@figure("inv-arccos-arctan")
def _():
    f = Fig(660, 306, "Two graphs. On the left the arccosine, for x from minus 1 to 1. It falls from 180 degrees at minus 1 through 90 degrees at 0 to 0 degrees at 1. On the right the arctangent, for x from minus 8 to 8. It climbs through 0 at 0 and 45 degrees at 1 and flattens towards two dashed level asymptotes at 90 and at minus 90 degrees, which it never reaches.")
    ax = Axes(f, (64, 30, 210, 220), (-1.25, 1.25), (-20, 200), grid=(0.5, 45), ticks=(0.5, 45), xname="", yname="", tick_labels=False)
    for v in (-1, 1):
        ax.label(v, -20, _minus(v), "muted", 11, dy=14)
    for v in (45, 90, 135, 180):
        ax.label(-1.25, v, f"{v}°", "muted", 11, "end", dx=-8)
    ax.plot(_acos, "path", 3.4, domain=(-1, 1))
    ax.dot(-1, 180, "path")
    ax.dot(1, 0, "path")
    ax.dot(0, 90, "ink")
    ax.label(0, -20, "*x*", "muted", 12.5, dy=32)
    ax.label(-1.25, 200, "arccos *x*", "ink", 13, "start", dx=6, dy=-12, bold=True)
    bx = Axes(f, (372, 30, 250, 220), (-8, 8), (-110, 110), grid=(2, 45), ticks=(2, 45), xname="", yname="", tick_labels=False)
    for v in (-8, -4, 4, 8):
        bx.label(v, -110, _minus(v), "muted", 11, dy=14)
    for v in (-90, -45, 45, 90):
        bx.label(-8, v, _minus(v) + "°", "muted", 11, "end", dx=-8)
    bx.seg(-8, 90, 8, 90, "warn", 1.3, dash=True)
    bx.seg(-8, -90, 8, -90, "warn", 1.3, dash=True)
    bx.plot(_atan, "path", 3.4)
    bx.dot(1, 45, "ink", "arctan 1 = 45°", dx=10, dy=6, size=11.5)
    bx.label(-7.6, 90, "asymptote", "warn", 11.5, "start", dy=-10)
    bx.label(7.6, -90, "asymptote", "warn", 11.5, "end", dy=11)
    bx.label(0, -110, "*x*", "muted", 12.5, dy=32)
    bx.label(-8, 110, "arctan *x*", "ink", 13, "start", dx=6, dy=-12, bold=True)
    return f


@figure("inv-ranges")
def _():
    f = Fig(660, 262, "Three unit circles. On the first the right half is drawn heavily, from minus 90 to 90 degrees: the range of the arcsine. A dashed level line at the height 0.6 cuts the circle twice. The point on the right half is filled, the other one hollow. On the second the upper half is heavy, from 0 to 180 degrees: the range of the arccosine. A dashed upright line at 0.6 cuts the circle twice. The upper point is filled. On the third the right half is heavy with hollow ends: the range of the arctangent. A dashed line of the slope 0.6 through the centre cuts the circle twice. The point on the right is filled.")
    r, cy = 72, 112
    for i, cx in enumerate((118, 330, 542)):
        f.line(cx - r - 16, cy, cx + r + 16, cy, "muted", 1.1)
        f.line(cx, cy + r + 16, cx, cy - r - 16, "muted", 1.1)
        f.circle(cx, cy, r, "muted", None, 1.2)
        if i == 0:
            f.arc(cx, cy, r, -90, 90, "path", 4.5)
            f.line(cx - r - 10, cy - 0.6 * r, cx + r + 10, cy - 0.6 * r, "ink", 1.1, dash=True)
            f.dot(cx + 0.8 * r, cy - 0.6 * r, "path", 5)
            f.hollow(cx - 0.8 * r, cy - 0.6 * r, "ink", 4.5)
            f.dot(cx, cy - r, "path", 4)
            f.dot(cx, cy + r, "path", 4)
            f.text(cx, cy + r + 36, "arcsin: from −90° to 90°", "ink", 12.5, bold=True)
            f.text(cx, cy + r + 54, "the point at the height *x*", "muted", 12)
        elif i == 1:
            f.arc(cx, cy, r, 0, 180, "path", 4.5)
            f.line(cx + 0.6 * r, cy - r - 10, cx + 0.6 * r, cy + r + 10, "ink", 1.1, dash=True)
            f.dot(cx + 0.6 * r, cy - 0.8 * r, "path", 5)
            f.hollow(cx + 0.6 * r, cy + 0.8 * r, "ink", 4.5)
            f.dot(cx + r, cy, "path", 4)
            f.dot(cx - r, cy, "path", 4)
            f.text(cx, cy + r + 36, "arccos: from 0° to 180°", "ink", 12.5, bold=True)
            f.text(cx, cy + r + 54, "the point *x* to the right", "muted", 12)
        else:
            f.arc(cx, cy, r, -90, 90, "path", 4.5)
            px, py = _at(cx, cy, r, 30.96)
            qx, qy = _at(cx, cy, r, 210.96)
            ex, ey = _at(cx, cy, r + 12, 30.96)
            gx, gy = _at(cx, cy, r + 12, 210.96)
            f.line(gx, gy, ex, ey, "ink", 1.1, dash=True)
            f.dot(px, py, "path", 5)
            f.hollow(qx, qy, "ink", 4.5)
            f.hollow(cx, cy - r, "path", 4.5)
            f.hollow(cx, cy + r, "path", 4.5)
            f.text(cx, cy + r + 36, "arctan: between −90° and 90°", "ink", 12.5, bold=True)
            f.text(cx, cy + r + 54, "the point on the line of slope *x*", "muted", 12)
    return f


@figure("inv-sawtooth")
def _():
    f = Fig(660, 300, "A graph of the arcsine of the sine of theta, for theta from minus 360 to 450 degrees. It is a zigzag between minus 90 and 90 degrees. A dashed straight line shows where the output would equal the input. The zigzag lies on that line only from minus 90 to 90 degrees. Four points are marked: 70 degrees comes back as 70, 150 as 30, 200 as minus 20 and 400 as 40.")
    ax = Axes(f, (64, 26, 556, 218), (-360, 450), (-135, 135), grid=(90, 45), ticks=(90, 45), xname="", yname="", tick_labels=False)
    for v in (-360, -180, -90, 90, 180, 270, 360, 450):
        ax.label(v, -135, _minus(v) + "°", "muted", 11, dy=14)
    for v in (-90, -45, 45, 90):
        ax.label(-360, v, _minus(v) + "°", "muted", 11, "end", dx=-8)
    ax.plot(lambda x: x, "muted", 1.5, dash=True)
    ax.plot(lambda x: _asin(math.sin(math.radians(x))), "path", 2.2, samples=1600)
    ax.plot(lambda x: x, "path", 4, domain=(-90, 90))
    ax.dot(70, 70, "ink")
    ax.seg(-8, 106, 62, 74, "muted", 1)
    ax.label(-12, 110, "70° → 70°", "ink", 11.5, "end")
    ax.dot(150, 30, "ink", "150° → 30°", dx=10, dy=-6, size=11.5)
    ax.dot(200, -20, "ink", "200° → −20°", dx=10, dy=-4, size=11.5)
    ax.dot(400, 40, "ink", "400° → 40°", dx=-10, dy=-12, anchor="end", size=11.5)
    ax.label(45, -135, "θ, the angle that goes in", "muted", 12.5, dy=32)
    ax.label(-360, 135, "arcsin(sin θ)", "ink", 13, "start", dx=6, dy=-12, bold=True)
    return f


@figure("inv-triangle")
def _():
    f = Fig(660, 226, "Two right triangles. In the left one the hypotenuse is 1, the side across from the angle theta is x, and the side next to theta is the square root of 1 minus x squared. It belongs to theta equal to the arcsine of x. In the right one the side next to theta is 1, the side across from it is x, and the hypotenuse is the square root of 1 plus x squared. It belongs to theta equal to the arctangent of x.")
    for ox, w, h, kind in ((60, 200, 124, 0), (390, 150, 150, 1)):
        ay = 186
        bx, cy_ = ox + w, ay - h
        f.poly([(ox, ay), (bx, ay), (bx, cy_)], "ink", "active", 1.8, closed=True)
        _corner(f, bx, ay, -1, 0, 0, -1, 11, "ink")
        ang = math.degrees(math.atan2(h, w))
        f.arc(ox, ay, 40, 0, ang, "path", 1.6)
        tx, ty = _at(ox, ay, 54, ang / 2)
        f.text(tx, ty, "θ", "path", 14, bold=True)
        f.text(bx + 12, (ay + cy_) / 2, "*x*", "ink", 14, "start")
        mx, my = (ox + bx) / 2, (ay + cy_) / 2
        if kind == 0:
            f.text(mx - 12, my - 12, "1", "ink", 14, "end")
            f.text(mx, ay + 16, "√(1 − *x*²)", "done", 14, bold=True)
            f.text(mx, 16, "θ = arcsin *x*", "ink", 13.5, bold=True)
        else:
            f.text(mx - 12, my - 12, "√(1 + *x*²)", "done", 14, "end", bold=True)
            f.text(mx, ay + 16, "1", "ink", 14)
            f.text(mx, 16, "θ = arctan *x*", "ink", 13.5, bold=True)
    return f


@figure("inv-atan2")
def _():
    f = Fig(660, 366, "A plane with axes through the origin and four points. The point 3, 4 has the angle 53.13 degrees and the point minus 3, minus 4 has the angle minus 126.87 degrees. They lie on one line through the origin. The point minus 3, 4 has the angle 126.87 degrees and the point 3, minus 4 has the angle minus 53.13 degrees. They lie on a second line through the origin. Each angle is drawn as an arc from the positive x-axis.")
    cx, cy, k = 330, 183, 30
    f.line(cx - 200, cy, cx + 200, cy, "muted", 1.2, arrow=True)
    f.line(cx, cy + 166, cx, cy - 166, "muted", 1.2, arrow=True)
    f.text(cx + 210, cy + 1, "*x*", "muted", 13, "start")
    f.text(cx, cy - 175, "*y*", "muted", 13)
    for v in (-6, -3, 3, 6):
        f.line(cx + v * k, cy - 4, cx + v * k, cy + 4, "muted", 1)
    for v in (-4, 4):
        f.line(cx - 4, cy - v * k, cx + 4, cy - v * k, "muted", 1)
    pts = ((3, 4, "path", 53.13, 40), (-3, -4, "path", -126.87, 62), (-3, 4, "compare", 126.87, 84), (3, -4, "compare", -53.13, 40))
    for x, y, colour, ang, r in pts:
        f.line(cx, cy, cx + x * k, cy - y * k, colour, 2.2)
        a0, a1 = (0, ang) if ang > 0 else (ang, 0)
        f.arc(cx, cy, r, a0, a1, colour, 1.5)
        f.dot(cx + x * k, cy - y * k, colour, 5)
    f.text(cx + 3 * k + 12, cy - 4 * k - 6, "(3, 4): 53.13°", "path", 12.5, "start", bold=True)
    f.text(cx - 3 * k - 12, cy + 4 * k + 8, "(−3, −4): −126.87°", "path", 12.5, "end", bold=True)
    f.text(cx - 3 * k - 12, cy - 4 * k - 6, "(−3, 4): 126.87°", "compare", 12.5, "end", bold=True)
    f.text(cx + 3 * k + 12, cy + 4 * k + 8, "(3, −4): −53.13°", "compare", 12.5, "start", bold=True)
    f.text(cx + 3 * k + 12, cy - 4 * k + 12, "arctan(4/3) = 53.13°", "muted", 11.5, "start")
    f.text(cx - 3 * k - 12, cy + 4 * k + 26, "arctan(4/3) = 53.13° as well", "muted", 11.5, "end")
    f.text(cx - 3 * k - 12, cy - 4 * k + 12, "arctan(−4/3) = −53.13°", "muted", 11.5, "end")
    f.text(cx + 3 * k + 12, cy + 4 * k + 26, "arctan(−4/3) = −53.13°", "muted", 11.5, "start")
    return f


@figure("inv-camera")
def _():
    f = Fig(660, 250, "A camera seen from above. The sensor is an upright bar on the left, 36 millimetres wide. The lens is a point at the distance f to the right of its middle. A dashed axis runs through the middle of the sensor and the lens. Two rays cross in the lens: each comes from one edge of the view on the right and lands on the opposite edge of the sensor. Half of the sensor, 18 millimetres, and the focal length f form a right triangle with the angle alpha at the lens. The whole angle between the two rays on the right is 2 alpha.")
    sx, lx, cy, half = 150, 350, 125, 72
    f.line(60, cy, 640, cy, "muted", 1.1, dash=True)
    f.rect(sx - 7, cy - half, 7, 2 * half, "ink", "active", 1.6)
    for s in (-1, 1):
        ex = 620
        ey = cy - s * half * (ex - lx) / (lx - sx)
        f.line(sx, cy + s * half, ex, ey, "path", 1.8)
    f.poly([(sx, cy), (lx, cy), (sx, cy - half)], "done", None, 2.2, closed=True)
    _corner(f, sx, cy, 1, 0, 0, -1, 10, "done")
    f.arc(lx, cy, 58, 180 - 19.8, 180, "done", 1.6)
    f.text(lx - 74, cy - 12, "α", "done", 14, bold=True)
    f.arc(lx, cy, 78, -19.8, 19.8, "path", 1.6)
    f.text(lx + 96, cy - 12, "2α", "path", 14, bold=True)
    f.dot(lx, cy, "ink", 5)
    f.text(lx, cy + 20, "lens", "ink", 12.5)
    f.text(sx - 16, cy - half / 2, "18 mm", "done", 12.5, "end", bold=True)
    f.text(sx - 16, cy + half + 4, "sensor,", "ink", 12, "end")
    f.text(sx - 16, cy + half + 20, "36 mm wide", "ink", 12, "end")
    f.text((sx + lx) / 2, cy + 14, "*f*", "done", 14, bold=True)
    f.text(628, cy - half * 270 / 200 + 30, "what the", "muted", 12, "end")
    f.text(628, cy - half * 270 / 200 + 46, "camera sees", "muted", 12, "end")
    return f


@figure("inv-daylight")
def _():
    f = Fig(660, 318, "A graph of the length of the day on 21 June against the latitude, from the equator to the North Pole. The curve starts at 12 hours at the equator, rises slowly at first and then ever faster, passes 16.59 hours at Berlin, latitude 52.5 degrees, and reaches 24 hours at 66.56 degrees, the Arctic Circle. From there to the pole the day lasts 24 hours: the arccosine has no value and the Sun does not set. Tromso at 69.65 degrees lies in that part.")
    ax = Axes(f, (64, 26, 552, 232), (0, 90), (10, 26), grid=(10, 2), ticks=(10, 2), xname="", yname="", tick_labels=False)
    for v in range(0, 91, 10):
        ax.label(v, 10, f"{v}°", "muted", 11, dy=14)
    for v in (12, 16, 20, 24):
        ax.label(0, v, str(v), "muted", 11, "end", dx=-8)
    ax.seg(66.56, 10, 66.56, 26, "warn", 1.3, dash=True)
    ax.plot(_june_day, "path", 2.8, domain=(0, 66.55), samples=900)
    ax.seg(66.56, 24, 90, 24, "warn", 2.8)
    ax.dot(52.5, 16.59, "ink", "Berlin: 16.59 h", dx=-10, dy=-10, anchor="end", size=12)
    ax.dot(69.65, 24, "ink", "Tromsø", dx=4, dy=-13, size=12)
    ax.dot(0, 12, "ink", "equator: 12 h", dx=10, dy=14, size=12)
    ax.label(66.56, 12.2, "Arctic Circle, 66.56°", "warn", 12, "end", dx=-8)
    ax.label(78.3, 22.2, "no value:", "warn", 12)
    ax.label(78.3, 20.8, "the Sun does not set", "warn", 12)
    ax.label(45, 10, "latitude", "muted", 12.5, dy=32)
    ax.label(0, 26, "hours of daylight on 21 June", "ink", 13, "start", dx=8, dy=-12, bold=True)
    return f


@figure("inv-lid")
def _():
    f = Fig(660, 268, "A lid seen from the side, hinged at a point on a level frame. It is drawn in two positions: at 70 degrees, leaning forwards over the frame, and at 110 degrees, leaning back past the upright. The two positions are mirror images in the dashed upright line through the hinge, and their free ends are at the same height. The sensor along the lid reads 0.940 in both. The second reading is 0.342 at 70 degrees and minus 0.342 at 110 degrees.")
    hx, hy, length = 330, 218, 170
    f.line(120, hy, 560, hy, "ink", 2)
    f.line(hx, hy, hx + length, hy, "muted", 3, dash=True)
    f.text(hx + length + 8, hy - 12, "flat: 0°", "muted", 12, "start")
    f.line(hx, hy + 6, hx, hy - length - 22, "muted", 1.2, dash=True)
    f.text(hx, hy - length - 32, "upright: 90°", "muted", 12)
    ax_, ay_ = _at(hx, hy, length, 70)
    bx, by = _at(hx, hy, length, 110)
    f.line(bx - 50, by, ax_ + 50, ay_, "muted", 1.1, dash=True)
    f.line(hx, hy, ax_, ay_, "path", 5)
    f.line(hx, hy, bx, by, "warn", 5)
    f.arc(hx, hy, 52, 0, 70, "path", 1.5)
    f.arc(hx, hy, 76, 0, 110, "warn", 1.5)
    f.text(hx + 29, hy - 14, "70°", "path", 12.5, bold=True)
    ux, uy = _at(hx, hy, 92, 126)
    f.text(ux - 6, uy, "110°", "warn", 12.5, bold=True)
    f.dot(hx, hy, "ink", 5)
    f.text(hx, hy + 18, "hinge", "ink", 12.5)
    f.text(ax_ + 58, ay_ - 12, "*s* = 0.940", "path", 12.5, "start", bold=True)
    f.text(ax_ + 58, ay_ + 8, "*c* = 0.342", "path", 12.5, "start", bold=True)
    f.text(bx - 58, by - 12, "*s* = 0.940", "warn", 12.5, "end", bold=True)
    f.text(bx - 58, by + 8, "*c* = −0.342", "warn", 12.5, "end", bold=True)
    return f


@figure("inv-snell")
def _():
    f = Fig(660, 276, "Two pictures of a water surface seen from the side, with air above and water below and a dashed upright line through the point where a ray meets the surface. On the left a ray comes down through the air at 50 degrees to the upright line and goes on in the water at 35.17 degrees, closer to the upright line. On the right a ray comes up through the water at 60 degrees to the upright line. It does not leave the water. It is thrown back down at 60 degrees on the other side.")
    y0, length = 132, 112
    for ox in (30, 350):
        f.rect(ox, y0, 280, 120, "muted", "active", 1)
        f.line(ox, y0, ox + 280, y0, "ink", 2)
        f.line(ox + 140, 22, ox + 140, y0 + 116, "muted", 1.2, dash=True)
        f.text(ox + 12, y0 - 14, "air", "muted", 12.5, "start")
        f.text(ox + 12, y0 + 104, "water", "muted", 12.5, "start")
    px = 170
    sx, sy = _at(px, y0, length, 140)
    ex, ey = _at(px, y0, length, 305.17)
    f.line(sx, sy, px, y0, "path", 2.4, arrow=True)
    f.line(px, y0, ex, ey, "path", 2.4, arrow=True)
    f.arc(px, y0, 40, 90, 140, "path", 1.4)
    f.arc(px, y0, 48, 270, 305.17, "path", 1.4)
    tx, ty = _at(px, y0, 56, 113)
    f.text(tx, ty, "50°", "path", 12.5, bold=True)
    ux, uy = _at(px, y0, 60, 322)
    f.text(ux, uy, "35.17°", "path", 12.5, "start", bold=True)
    px = 490
    sx, sy = _at(px, y0, length, 210)
    ex, ey = _at(px, y0, length, 330)
    f.line(sx, sy, px, y0, "warn", 2.4, arrow=True)
    f.line(px, y0, ex, ey, "warn", 2.4, arrow=True)
    f.arc(px, y0, 40, 210, 270, "warn", 1.4)
    f.arc(px, y0, 40, 270, 330, "warn", 1.4)
    tx, ty = _at(px, y0, 56, 242)
    f.text(tx, ty, "60°", "warn", 12.5, bold=True)
    ux, uy = _at(px, y0, 56, 298)
    f.text(ux, uy, "60°", "warn", 12.5, bold=True)
    f.text(px + 12, y0 - 40, "no ray comes out:", "warn", 12.5, "start", bold=True)
    f.text(px + 12, y0 - 22, "the sine would be 1.152", "warn", 12.5, "start")
    return f


@figure("inv-painting")
def _():
    f = Fig(660, 290, "A painting on a wall, seen from the side. The eye is at the left, at the distance d from the wall. A dashed level line runs from the eye to the wall. The lower edge of the painting is 0.8 metres above that line and the upper edge 2.0 metres above it, so the painting is 1.2 metres high. Two lines of sight run from the eye to the two edges. The angle theta between them is the angle under which the painting is seen.")
    ex, ey, k, wall = 170, 250, 100, 420
    top, low = ey - 2.0 * k, ey - 0.8 * k
    f.line(wall, ey + 18, wall, 24, "ink", 2)
    f.line(ex, ey, wall, ey, "muted", 1.2, dash=True)
    f.rect(wall, top, 10, low - top, "path", "active", 2)
    f.line(ex, ey, wall, top, "path", 1.8)
    f.line(ex, ey, wall, low, "path", 1.8)
    a_low = math.degrees(math.atan2(0.8 * k, wall - ex))
    a_top = math.degrees(math.atan2(2.0 * k, wall - ex))
    f.arc(ex, ey, 96, a_low, a_top, "done", 2)
    tx, ty = _at(ex, ey, 112, (a_low + a_top) / 2)
    f.text(tx, ty, "θ", "done", 15, bold=True)
    f.dot(ex, ey, "ink", 5)
    f.text(ex - 12, ey, "eye", "ink", 12.5, "end")
    f.text((ex + wall) / 2, ey + 16, "*d*", "ink", 14)
    for x, y1, y2, label in ((wall + 34, ey, low, "0.8 m"), (wall + 34, low, top, "1.2 m"), (wall + 118, ey, top, "2.0 m")):
        f.line(x, y1, x, y2, "muted", 1.2)
        f.line(x - 5, y1, x + 5, y1, "muted", 1.2)
        f.line(x - 5, y2, x + 5, y2, "muted", 1.2)
        f.text(x + 10, (y1 + y2) / 2, label, "ink", 12.5, "start")
    f.text(wall + 22, top - 14, "painting", "path", 12.5, "start", bold=True)
    return f


# -- 6.7 identities you can rebuild --


def _sin(x):
    """The sine of an angle in degrees."""
    return math.sin(math.radians(x))


def _cos(x):
    """The cosine of an angle in degrees."""
    return math.cos(math.radians(x))


def _decl(n):
    """The Sun's declination on day n by the sine form of Cooper's formula."""
    return 23.45 * _sin(360 * (n + 284) / 365)


def _cosine_run(t):
    """The learning rate of the paper's schedule with runs of 10, 20 and 40 passes."""
    for start, length in ((0, 10), (10, 20), (30, 40)):
        if t < start + length or start == 30:
            return 0.025 * (1 + math.cos(math.pi * (t - start) / length))
    return 0.0


@figure("idn-decl")
def _():
    f = Fig(660, 306, "A graph of the Sun's declination over one year by the sine form of the formula. It is one period of a sine wave. It starts at minus 23 degrees on 1 January, crosses zero on day 81, the 22nd of March, reaches 23.45 degrees on day 172, the 21st of June, crosses zero again in late September and is back at minus 23.45 degrees on day 355, the 21st of December. Day 100 is marked, where the two sides of the formula give 7.53 and 7.44 degrees.")
    ax = Axes(f, (64, 26, 552, 222), (0, 365), (-30, 30), grid=(365, 10), ticks=(365, 10), xname="", yname="", tick_labels=False)
    for v in (-20, -10, 10, 20):
        ax.label(0, v, _minus(v) + "°", "muted", 11, "end", dx=-8)
    for day, name in ((1, "1 Jan"), (81, "22 Mar"), (172, "21 Jun"), (266, "23 Sep"), (355, "21 Dec")):
        ax.seg(day, -30, day, 30, "muted", 1, dash=True)
        ax.label(day, -30, name, "muted", 11, dy=14)
        ax.label(day, -30, f"day {day}", "muted", 11, dy=29)
    ax.plot(_decl, "path", 2.8, domain=(1, 365))
    ax.dot(100, _decl(100), "ink", "day 100: 7.53° or 7.44°?", dx=12, dy=4, size=12)
    ax.label(0, 30, "declination of the Sun", "ink", 13, "start", dx=8, dy=-12, bold=True)
    return f


@figure("idn-pythagoras")
def _():
    f = Fig(660, 300, "The unit circle with the point of 130 degrees in the second quadrant, at minus 0.6428, 0.7660. A right triangle hangs under the point: its level side runs along the negative x-axis and is 0.6428 long, its upright side is 0.7660 long, and its long side is the radius of length 1 from the centre to the point.")
    cx, cy, r = 330, 168, 112
    _unit(f, cx, cy, r, 22)
    px, py = _at(cx, cy, r, 130)
    f.poly([(cx, cy), (px, cy), (px, py)], "path", "active", 2, closed=True)
    _corner(f, px, cy, 1, 0, 0, -1, 10, "path")
    f.arc(cx, cy, 30, 0, 130, "muted", 1.4)
    f.text(cx + 30, cy - 30, "130°", "muted", 12.5)
    f.dot(px, py, "ink", 5)
    f.text(px - 10, py - 12, "P = (−0.6428, 0.7660)", "ink", 12.5, "end", bold=True)
    f.text((cx + px) / 2, cy + 14, "0.6428", "path", 12.5, bold=True)
    f.line(px - 4, (cy + py) / 2, px - 40, (cy + py) / 2, "muted", 1)
    f.text(px - 44, (cy + py) / 2, "0.7660", "path", 12.5, "end", bold=True)
    f.text((cx + px) / 2 + 12, (cy + py) / 2 - 8, "1", "path", 13.5, "start", bold=True)
    return f


@figure("idn-mirrors")
def _():
    f = Fig(660, 268, "Three unit circles, each with the point of 35 degrees and one mirror image of it. In the first the mirror is the x-axis and the image lies at minus 35 degrees, with the coordinates x and minus y. In the second the mirror is the y-axis and the image lies at 145 degrees, with minus x and y. In the third the mirror is the diagonal line y equals x and the image lies at 55 degrees, with the coordinates y and x swapped.")
    r, cy = 72, 108
    data = ((118, -35, "(*x*, −*y*)", "mirror in the x-axis", "θ becomes −θ"), (330, 145, "(−*x*, *y*)", "mirror in the y-axis", "θ becomes 180° − θ"), (542, 55, "(*y*, *x*)", "mirror in the diagonal", "θ becomes 90° − θ"))
    for i, (cx, ang, name, title, sub) in enumerate(data):
        f.line(cx - r - 16, cy, cx + r + 16, cy, "muted", 1.1)
        f.line(cx, cy + r + 16, cx, cy - r - 16, "muted", 1.1)
        f.circle(cx, cy, r, "muted", None, 1.2)
        if i == 0:
            f.line(cx - r - 16, cy, cx + r + 16, cy, "compare", 2.4, dash=True)
        elif i == 1:
            f.line(cx, cy + r + 16, cx, cy - r - 16, "compare", 2.4, dash=True)
        else:
            f.line(cx - r * 0.86, cy + r * 0.86, cx + r * 0.86, cy - r * 0.86, "compare", 2.4, dash=True)
        px, py = _at(cx, cy, r, 35)
        qx, qy = _at(cx, cy, r, ang)
        f.line(cx, cy, px, py, "ink", 1.6)
        f.line(cx, cy, qx, qy, "path", 1.6)
        f.line(px, py, qx, qy, "muted", 1, dash=True)
        f.dot(px, py, "ink", 4.5)
        f.dot(qx, qy, "path", 4.5)
        if i == 0:
            f.text(px + 8, py - 8, "(*x*, *y*)", "ink", 12, "start")
            f.text(qx + 8, qy + 10, name, "path", 12, "start", bold=True)
        elif i == 1:
            f.text(px + 8, py - 8, "(*x*, *y*)", "ink", 12, "start")
            f.text(qx - 4, qy - 14, name, "path", 12, bold=True)
        else:
            f.text(px + 8, py + 4, "(*x*, *y*)", "ink", 12, "start")
            f.text(qx + 6, qy - 10, name, "path", 12, "start", bold=True)
        f.text(cx, cy + r + 36, title, "ink", 12.5, bold=True)
        f.text(cx, cy + r + 54, sub, "muted", 12)
    return f


@figure("idn-turns")
def _():
    f = Fig(660, 304, "Two unit circles. In the left one the point of 35 degrees and the right triangle under it are turned by a quarter turn to 125 degrees. The turned triangle stands on the y-axis: its upright side has the length of the old level side, and its level side points to the left with the length of the old upright side. The new point is minus y, x. In the right one the point is turned by half a turn to 215 degrees, the opposite point of the circle, minus x, minus y.")
    r, cy = 96, 138
    for cx, turn in ((170, 90), (490, 180)):
        f.line(cx - r - 18, cy, cx + r + 18, cy, "muted", 1.1)
        f.line(cx, cy + r + 18, cx, cy - r - 18, "muted", 1.1)
        f.circle(cx, cy, r, "muted", None, 1.2)
        px, py = _at(cx, cy, r, 35)
        qx, qy = _at(cx, cy, r, 35 + turn)
        f.poly([(cx, cy), (px, cy), (px, py)], "ink", "active", 1.6, closed=True)
        if turn == 90:
            f.poly([(cx, cy), (cx, qy), (qx, qy)], "path", "active", 1.8, closed=True)
            f.arc(cx, cy, 34, 35, 125, "path", 1.5)
            f.text(cx + 14, cy - 46, "90°", "path", 12, "start", bold=True)
            f.text(qx - 8, qy - 10, "(−*y*, *x*)", "path", 12.5, "end", bold=True)
            f.text(cx, cy + r + 40, "a quarter turn: θ becomes θ + 90°", "ink", 12.5, bold=True)
        else:
            f.poly([(cx, cy), (qx, cy), (qx, qy)], "path", "active", 1.8, closed=True)
            f.arc(cx, cy, 34, 35, 215, "path", 1.5)
            f.text(cx - 26, cy - 36, "180°", "path", 12, "end", bold=True)
            f.text(qx - 8, qy + 12, "(−*x*, −*y*)", "path", 12.5, "end", bold=True)
            f.text(cx, cy + r + 40, "half a turn: θ becomes θ + 180°", "ink", 12.5, bold=True)
        f.dot(px, py, "ink", 4.5)
        f.dot(qx, qy, "path", 4.5)
        f.text(px + 8, py - 8, "(*x*, *y*)", "ink", 12.5, "start")
    return f


@figure("idn-shift")
def _():
    f = Fig(660, 300, "The graphs of the sine and of the cosine from minus 180 to 540 degrees. They are the same wave. Every point of the cosine curve lies 90 degrees to the left of the matching point of the sine curve: the top of the cosine is at 0 degrees and the top of the sine at 90 degrees. An arrow from the top of the sine to the top of the cosine is marked 90 degrees to the left.")
    ax = Axes(f, (56, 26, 564, 216), (-180, 540), (-1.5, 1.5), grid=(90, 0.5), ticks=(90, 0.5), xname="", yname="", tick_labels=False)
    _own_ticks(ax, (-180, -90, 90, 180, 270, 360, 450, 540), (-1, 1), -1.5, -180, "°")
    ax.plot(_sin, "path", 2.8)
    ax.plot(_cos, "compare", 2.8)
    ax.seg(90, 1.18, 4, 1.18, "ink", 1.4, arrow=True)
    ax.label(98, 1.18, "90° to the left", "ink", 12, "start")
    ax.dot(90, 1, "path")
    ax.dot(0, 1, "compare")
    ax.label(270, -1.27, "sin θ", "path", 13, bold=True)
    ax.label(360, 1.27, "cos θ", "compare", 13, bold=True)
    ax.label(180, -1.5, "θ", "muted", 12.5, dy=32)
    return f


@figure("idn-rebuild")
def _():
    f = Fig(660, 312, "The unit circle with two points. The point of 20 degrees lies far to the right and a little up, at 0.94, 0.34. The point of 250 degrees, which is 270 degrees minus 20 degrees, lies far down and a little to the left, at minus 0.34, minus 0.94. Dashed lines show the coordinates of both. The height of the second point has the size of the first point's x and a minus sign.")
    cx, cy, r = 330, 152, 112
    _unit(f, cx, cy, r, 22)
    px, py = _at(cx, cy, r, 20)
    qx, qy = _at(cx, cy, r, 250)
    f.line(px, py, px, cy, "ink", 1.2, dash=True)
    f.line(cx, cy, px, py, "ink", 1.8)
    f.line(qx, qy, cx, qy, "path", 1.2, dash=True)
    f.line(qx, qy, qx, cy, "path", 1.2, dash=True)
    f.line(cx, cy, qx, qy, "path", 1.8)
    f.arc(cx, cy, 44, 0, 20, "ink", 1.4)
    f.text(cx + 60, cy - 10, "20°", "ink", 12)
    f.arc(cx, cy, 26, 250, 270, "path", 1.4)
    f.text(cx + 8, cy + 38, "20° before 270°", "path", 11.5, "start")
    f.dot(px, py, "ink", 5)
    f.dot(qx, qy, "path", 5)
    f.text(px + 10, py - 8, "20°: (0.94, 0.34)", "ink", 12.5, "start", bold=True)
    f.text(qx - 10, qy + 12, "250°: (−0.34, −0.94)", "path", 12.5, "end", bold=True)
    f.text((cx + px) / 2, cy + 13, "0.94", "ink", 12)
    f.text(px + 6, (cy + py) / 2, "0.34", "ink", 12, "start")
    f.text(cx + 8, (cy + qy) / 2 + 30, "0.94 down", "path", 12, "start")
    f.text(qx - 6, cy + 12, "0.34", "path", 12, "end")
    return f


@figure("idn-polar")
def _():
    f = Fig(660, 250, "Three round filters in a row with a beam of light passing through them from left to right. The axis of the first filter is upright. The axis of the middle filter is turned by the angle theta against it. The axis of the last filter is level, at 90 degrees to the first. Under the gaps the fraction of the lamp's light is written: one half after the first filter, one half cosine squared theta after the middle one, and one half cosine squared theta sine squared theta after the last.")
    cy, r = 112, 46
    f.line(30, cy, 636, cy, "muted", 1.2, arrow=True)
    names = ("first filter", "middle filter", "last filter")
    for i, cx in enumerate((150, 330, 510)):
        f.circle(cx, cy, r, "ink", "active", 1.6)
        ang = (90, 55, 0)[i]
        ax_, ay_ = _at(cx, cy, r + 10, ang)
        bx, by = _at(cx, cy, r + 10, ang + 180)
        f.line(ax_, ay_, bx, by, "path", 3)
        f.text(cx, cy - r - 40, names[i], "ink", 12.5, bold=True)
    f.line(330, cy, 330, cy - 66, "muted", 1.1, dash=True)
    f.arc(330, cy, 60, 55, 90, "done", 1.6)
    f.text(330 + 22, cy - 70, "θ", "done", 13.5, bold=True)
    f.arc(330, cy, 30, 0, 55, "compare", 1.5)
    f.text(330 + 54, cy - 18, "90° − θ", "compare", 12, "start", bold=True)
    f.text(60, cy + 20, "lamp", "muted", 12)
    f.text(240, cy + r + 34, "½", "ink", 13.5)
    f.text(420, cy + r + 34, "½ cos² θ", "ink", 13.5)
    f.text(590, cy + r + 34, "½ cos² θ sin² θ", "ink", 13.5)
    for x in (240, 420, 590):
        f.line(x, cy + 8, x, cy + r + 20, "muted", 1, dash=True)
    return f


@figure("idn-holes")
def _():
    f = Fig(660, 312, "One curve for both sides of the identity, from minus 360 to 360 degrees. It passes through zero at 0 degrees, rises ever more steeply towards a dashed upright asymptote at 180 degrees and falls towards another at minus 180 degrees. Beyond the asymptotes further branches run to zero at 360 and at minus 360 degrees. Hollow circles at 0, 360 and minus 360 degrees mark where the left side has no value while the right side is 0.")
    ax = Axes(f, (60, 26, 560, 232), (-360, 360), (-4, 4), grid=(90, 1), ticks=(90, 1), xname="", yname="", tick_labels=False)
    _own_ticks(ax, (-360, -270, -90, 90, 270, 360), (-3, -2, -1, 1, 2, 3), -4, -360, "°")
    for v in (-180, 180):
        ax.seg(v, -4, v, 4, "warn", 1.3, dash=True)
        ax.label(v, -4, _minus(v) + "°", "warn", 11, dy=14)

    def half(x):
        return math.tan(math.radians(x / 2))

    for a, b in ((-360, -208.1), (-151.9, 151.9), (208.1, 360)):
        ax.plot(half, "path", 2.8, domain=(a, b))
    for v in (-360, 0, 360):
        ax.dot(v, 0, "path", hollow=True)
    ax.label(0, 0, "at 0° the left side", "ink", 11.5, "start", dx=14, dy=40)
    ax.label(0, 0, "is 0 divided by 0,", "ink", 11.5, "start", dx=14, dy=55)
    ax.label(0, 0, "the right side is 0", "ink", 11.5, "start", dx=14, dy=70)
    ax.label(180, 3.4, "no value", "warn", 11.5, "start", dx=8)
    ax.label(180, 2.9, "on either side", "warn", 11.5, "start", dx=8)
    ax.label(0, -4, "θ", "muted", 12.5, dy=32)
    return f


@figure("idn-tracker")
def _():
    f = Fig(660, 312, "A compass seen from above with north at the top. The Sun is shown at two places: at 9 in the morning on the bearing 120 degrees, in the south-east, and at 3 in the afternoon on the bearing 240 degrees, in the south-west. The two places are mirror images in the dashed north-south line. A solid arrow from the centre points to the afternoon Sun. A dashed arrow shows where the program points at 3 in the afternoon: to the south-east, at the place of the morning Sun.")
    cx, cy, r = 330, 138, 104
    f.circle(cx, cy, r, "muted", None, 1.2)
    f.line(cx, cy + r + 40, cx, cy - r - 12, "compare", 1.6, dash=True)
    f.line(cx - r - 12, cy, cx + r + 12, cy, "muted", 1.1)
    f.text(cx, cy - r - 22, "N", "muted", 13, bold=True)
    f.text(cx + r + 22, cy, "E", "muted", 13, bold=True)
    f.text(cx - r - 22, cy, "W", "muted", 13, bold=True)
    f.text(cx, cy + r + 52, "S", "muted", 13, bold=True)
    mx, my = _at(cx, cy, r + 22, -30)
    ax_, ay_ = _at(cx, cy, r + 22, -150)
    m2x, m2y = _at(cx, cy, r, -30)
    a2x, a2y = _at(cx, cy, r, -150)
    f.line(cx, cy, a2x, a2y, "done", 2.6, arrow=True)
    f.line(cx, cy, m2x, m2y, "warn", 2.4, dash=True, arrow=True)
    for x, y in ((mx, my), (ax_, ay_)):
        f.circle(x, y, 13, "ink", "active", 1.6)
    f.text(mx + 22, my - 8, "9 in the morning,", "ink", 12.5, "start")
    f.text(mx + 22, my + 9, "bearing 120°", "ink", 12.5, "start", bold=True)
    f.text(ax_ - 22, ay_ - 8, "3 in the afternoon,", "ink", 12.5, "end")
    f.text(ax_ - 22, ay_ + 9, "bearing 240°", "ink", 12.5, "end", bold=True)
    f.text(mx + 22, my + 44, "where the program", "warn", 12.5, "start", bold=True)
    f.text(mx + 22, my + 61, "points at 3", "warn", 12.5, "start", bold=True)
    f.dot(cx, cy, "ink", 5)
    f.text(cx + 10, cy - 12, "panel", "ink", 12, "start")
    return f


@figure("idn-crank")
def _():
    f = Fig(660, 280, "A crank of length r turns about a shaft at the origin and stands at the angle theta above the x-axis. A rod of length l runs from the end of the crank down to a piston that slides along the x-axis inside a cylinder. A dashed upright line from the end of the crank to the axis has the length r sine theta. Along the axis, the stretch from the shaft to the foot of that line is r cosine theta, and the stretch from the foot to the piston is the square root of l squared minus r squared sine squared theta. The distance x runs from the shaft to the piston.")
    ox, oy, k, th = 110, 112, 1.9, 50
    rr, ll = 40 * k, 140 * k
    pin = _at(ox, oy, rr, th)
    foot = pin[0]
    px = foot + math.sqrt(ll**2 - (oy - pin[1]) ** 2)
    f.line(60, oy, 630, oy, "muted", 1.1, dash=True)
    f.circle(ox, oy, rr, "muted", None, 1.1, dash=True)
    f.line(350, oy - 24, 630, oy - 24, "ink", 1.6)
    f.line(350, oy + 24, 630, oy + 24, "ink", 1.6)
    f.rect(px - 8, oy - 21, 56, 42, "ink", "active", 1.8, r=3)
    f.line(pin[0], pin[1], foot, oy, "muted", 1.3, dash=True)
    f.line(ox, oy, pin[0], pin[1], "path", 4)
    f.line(pin[0], pin[1], px, oy, "done", 4)
    f.arc(ox, oy, 28, 0, th, "path", 1.4)
    f.text(ox + 38, oy - 15, "θ", "path", 13, bold=True)
    f.dot(ox, oy, "ink", 5)
    f.dot(pin[0], pin[1], "ink", 4.5)
    f.dot(px, oy, "ink", 4.5)
    f.text((ox + pin[0]) / 2 - 12, (oy + pin[1]) / 2 - 10, "*r*", "path", 13.5, "end", bold=True)
    f.text((pin[0] + px) / 2 + 6, (pin[1] + oy) / 2 - 13, "rod, *l*", "done", 13, "start", bold=True)
    f.text(foot + 7, (oy + pin[1]) / 2 + 10, "*r* sin θ", "muted", 12, "start")
    f.text(px + 20, oy - 38, "piston", "ink", 12.5)
    f.brace(ox, foot, oy + rr + 12, "*r* cos θ", "path", True, 12)
    f.brace(foot, px, oy + rr + 12, "√(*l*² − *r*² sin² θ)", "done", True, 12)
    f.line(ox, oy + rr + 62, px, oy + rr + 62, "ink", 1.2, arrow=True)
    f.line(ox, oy + rr + 54, ox, oy + rr + 70, "ink", 1.2)
    f.text((ox + px) / 2, oy + rr + 76, "*x*", "ink", 13.5, bold=True)
    f.text(ox - 12, oy - 12, "shaft", "ink", 12, "end")
    return f


@figure("idn-power")
def _():
    f = Fig(660, 240, "Two right triangles for the power factor 0.8. In each the level side is the working power P, 80 kilowatts, and the long side is the apparent power S, 100 kilovolt-amperes, at the angle phi to it. In the left triangle the third side Q, 60 kilovars, points up: the current is behind the voltage. In the right triangle it points down: the current is ahead. The two triangles are mirror images in the level side.")
    k = 1.55
    for ox, oy, sign, title in ((70, 170, 1, "current behind: *Q* = 60 kvar"), (400, 77, -1, "current ahead: *Q* = −60 kvar")):
        bx, cy_ = ox + 80 * k, oy - sign * 60 * k
        f.poly([(ox, oy), (bx, oy), (bx, cy_)], "ink", "active", 1.8, closed=True)
        _corner(f, bx, oy, -1, 0, 0, -sign, 10, "ink")
        a0, a1 = (0, 36.87) if sign == 1 else (-36.87, 0)
        f.arc(ox, oy, 38, a0, a1, "path", 1.5)
        f.text(ox + 52, oy - sign * 15, "φ", "path", 13.5, bold=True)
        f.text((ox + bx) / 2, oy + sign * 15, "*P* = 80 kW", "ink", 12.5)
        f.text(bx + 10, (oy + cy_) / 2, "*Q*", "done", 13.5, "start", bold=True)
        f.text((ox + bx) / 2 - 14, (oy + cy_) / 2 - sign * 14, "*S* = 100 kVA", "ink", 12.5, "end")
        f.text((ox + bx) / 2 + 20, 216, title, "ink", 12.5, bold=True)
    return f


@figure("idn-scope")
def _():
    f = Fig(660, 214, "Four small screens. On the first the spot draws a straight line that rises to the right: the two signals are in step. On the second it draws a circle: the second signal is 90 degrees late. On the third it draws a straight line that falls to the right: 180 degrees late. On the fourth it draws an ellipse that is wider than high: 90 degrees late, with a lower second signal.")
    names = (("in step", "(e)"), ("90° late", "(a) and (c)"), ("180° late", "(d)"), ("90° late, lower", "(b)"))
    for i, (name, part) in enumerate(names):
        cx, cy, h = 98 + i * 155, 86, 62
        f.rect(cx - h, cy - h, 2 * h, 2 * h, "ink", "active", 1.6, r=10)
        f.line(cx - h + 8, cy, cx + h - 8, cy, "muted", 1)
        f.line(cx, cy - h + 8, cx, cy + h - 8, "muted", 1)
        k = 15
        if i == 0:
            f.line(cx - 3 * k, cy + 3 * k, cx + 3 * k, cy - 3 * k, "path", 2.8)
        elif i == 1:
            f.circle(cx, cy, 3 * k, "path", None, 2.8)
        elif i == 2:
            f.line(cx - 3 * k, cy - 3 * k, cx + 3 * k, cy + 3 * k, "path", 2.8)
        else:
            pts = [(cx + 3 * k * _cos(a), cy - 2 * k * _sin(a)) for a in range(0, 361, 6)]
            f.poly(pts, "path", None, 2.8, closed=True)
        f.text(cx, cy + h + 20, name, "ink", 12.5, bold=True)
        f.text(cx, cy + h + 38, part, "muted", 12)
    return f


@figure("idn-sgdr")
def _():
    f = Fig(660, 306, "A graph of the learning rate against the number of passes through the training data, from 0 to 70. It has three pieces. Each starts at 0.05 and falls along half a cosine wave to 0: the first over 10 passes, the second over 20 passes and the third over 40 passes. At passes 10 and 30 the rate jumps back up to 0.05. The point at pass 25 is marked, with the rate 0.0073.")
    ax = Axes(f, (72, 26, 544, 216), (0, 70), (0, 0.06), grid=(10, 0.01), ticks=(10, 0.01), xname="", yname="", tick_labels=False)
    for v in range(0, 71, 10):
        ax.label(v, 0, str(v), "muted", 11, dy=14)
    for v in (0.01, 0.02, 0.03, 0.04, 0.05):
        ax.label(0, v, f"{v:.2f}", "muted", 11, "end", dx=-8)
    for a, b in ((0, 9.999), (10, 29.999), (30, 70)):
        ax.plot(_cosine_run, "path", 2.8, domain=(a, b))
    for v in (10, 30):
        ax.seg(v, 0, v, 0.05, "warn", 1.4, dash=True)
        ax.label(v, 0.055, "restart", "warn", 11.5)
    ax.dot(25, _cosine_run(25), "ink", "pass 25: 0.0073", dx=-10, dy=7, anchor="end", size=12)
    ax.label(35, 0, "passes through the training data", "muted", 12.5, dy=32)
    ax.label(0, 0.06, "learning rate", "ink", 13, "start", dx=8, dy=-12, bold=True)
    return f


# ----- 6.8 angle sums -----


def _turn(x, y, deg):
    """The point (x, y) turned by deg about the origin, counter-clockwise."""
    c, s = _cos(deg), _sin(deg)
    return x * c - y * s, x * s + y * c


def _jet(theta):
    """The distance in metres of a jet of 12 m/s at the angle theta, in degrees."""
    return 144 / 9.81 * _sin(2 * theta)


def _motor_power(ms):
    """The power in watts of the motor of Example 1 at the time ms, in milliseconds."""
    return 650 - 812.5 * _cos(36 * ms - 36.87)


def _box(f, cx, cy, w, h, lines, colour="ink", fill=None):
    """A rounded box round (cx, cy) with one or two lines of text."""
    f.rect(cx - w / 2, cy - h / 2, w, h, colour, fill, 1.4, r=6)
    if len(lines) == 1:
        f.text(cx, cy, lines[0], colour, 12.5, bold=True)
    else:
        f.text(cx, cy - 9, lines[0], colour, 12.5, bold=True)
        f.text(cx, cy + 9, lines[1], colour, 11.5)


@figure("asum-photo")
def _():
    f = Fig(660, 330, "A sketch, not to scale. A grey rectangle stands for the photo before the turn and a blue rectangle for the photo after a turn by 30 degrees against the clock about its centre. A pixel at 120, 50 moves along an arc of radius 130 to the place 78.92, 103.30. The angle between its old and its new direction is 30 degrees.")
    cx, cy, w, h, k = 290, 168, 128, 96, 0.5
    f.rect(cx - w, cy - h, 2 * w, 2 * h, "muted", None, 1.4)
    corners = [_turn(sx * w, sy * h, 30) for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
    f.poly([(cx + x, cy - y) for x, y in corners], "path", None, 1.8, closed=True)
    px, py = cx + 120 * k, cy - 50 * k
    qx, qy = cx + 78.92 * k, cy - 103.30 * k
    f.line(cx, cy, px, py, "muted", 1.4)
    f.line(cx, cy, qx, qy, "path", 1.6)
    f.arc(cx, cy, 130 * k, 22.62, 52.62, "warn", 1.8)
    f.arc(cx, cy, 34, 22.62, 52.62, "ink", 1.3)
    f.text(cx + 42, cy - 27, "30°", "ink", 12)
    f.dot(cx, cy, "ink", 3.5)
    f.text(cx - 8, cy + 12, "centre", "muted", 11.5, "end")
    f.dot(px, py, "muted", 5)
    f.dot(qx, qy, "path", 5)
    f.text(px + 8, py + 4, "(120, 50)", "muted", 12, "start", bold=True)
    f.text(qx - 16, qy + 12, "(78.92, 103.30)", "path", 12, "end", bold=True)
    f.text((cx + px) / 2 + 10, (cy + py) / 2 + 13, "130", "muted", 11.5)
    f.text(506, 60, "before the turn", "muted", 12.5, "start")
    f.line(478, 60, 500, 60, "muted", 1.6)
    f.text(506, 82, "after the turn", "path", 12.5, "start")
    f.line(478, 82, 500, 82, "path", 1.8)
    f.text(478, 110, "not to scale", "muted", 11.5, "start")
    return f


@figure("asum-grid")
def _():
    f = Fig(660, 318, "Two grids of squares with the same corner. The grey grid lies level. The blue grid is the grey one turned by the angle beta, 30 degrees. The arrow from the corner to 1, 0 has turned to cos beta, sin beta, and the arrow to 0, 1 has turned to minus sin beta, cos beta. The point 3, 2 of the grey grid has moved with the sheet: it is reached by 3 steps along the first blue arrow and 2 steps along the second.")
    ox, oy, u, b = 236, 272, 50, 30
    for i in range(5):
        f.line(ox + i * u, oy, ox + i * u, oy - 3 * u, "muted", 0.8)
    for j in range(4):
        f.line(ox, oy - j * u, ox + 4 * u, oy - j * u, "muted", 0.8)

    def at(x, y):
        tx, ty = _turn(x, y, b)
        return ox + tx * u, oy - ty * u

    for i in range(5):
        f.line(*at(i, 0), *at(i, 3), "path", 1.0)
    for j in range(4):
        f.line(*at(0, j), *at(4, j), "path", 1.0)
    f.line(ox, oy, *at(3, 0), "warn", 2.6)
    f.line(*at(3, 0), *at(3, 2), "warn", 2.6)
    f.line(ox, oy, ox + u, oy, "muted", 2.6, arrow=True)
    f.line(ox, oy, ox, oy - u, "muted", 2.6, arrow=True)
    f.line(ox, oy, *at(1, 0), "ink", 2.8, arrow=True)
    f.line(ox, oy, *at(0, 1), "ink", 2.8, arrow=True)
    f.arc(ox, oy, 40, 0, b, "ink", 1.3)
    bx, by = _at(ox, oy, 54, 14)
    f.text(bx, by, "β", "ink", 13)
    f.hollow(ox + 3 * u, oy - 2 * u, "muted", 5)
    hx, hy = at(3, 2)
    f.dot(hx, hy, "warn", 5)
    sx, sy = at(1.5, 0)
    f.text(sx + 18, sy + 16, "3 steps", "warn", 12, "start")
    tx, ty = at(3, 1)
    f.text(tx + 12, ty + 4, "2 steps", "warn", 12, "start")
    f.text(ox - 36, oy - 28, "(−sin β, cos β)", "ink", 12.5, "end", bold=True)
    f.text(ox + 30, oy + 26, "(cos β, sin β)", "ink", 12.5, "start", bold=True)
    f.line(ox + 52, oy + 17, at(1, 0)[0] + 2, at(1, 0)[1] + 6, "ink", 0.9)
    f.hollow(482, 196, "muted", 5)
    f.text(494, 196, "the point (3, 2) before", "muted", 12, "start")
    f.dot(482, 218, "warn", 5)
    f.text(494, 218, "the point (3, 2) after", "warn", 12, "start", bold=True)
    f.text(476, 250, "grey: the sheet before the turn", "muted", 12, "start")
    f.text(476, 270, "blue: the sheet turned by β", "path", 12, "start")
    return f


@figure("asum-stack")
def _():
    f = Fig(660, 306, "A drawing for alpha 35 degrees and beta 25 degrees. From the point O a line rises at the angle alpha to the point Q, at the distance cos beta. From Q a line of length sin beta goes at a right angle to the point P, which lies at the distance 1 from O and at the angle alpha plus beta. The height of P is in two pieces: the height of Q, sin alpha cos beta, 0.5198, and the rise from Q to P, cos alpha sin beta, 0.3462. Together 0.8660, the sine of 60 degrees.")
    ox, oy, k = 60, 270, 240
    px, py = ox + 0.5 * k, oy - 0.8660 * k
    qx, qy = ox + 0.7424 * k, oy - 0.5198 * k
    f.line(ox, oy, ox + 250, oy, "muted", 1.2)
    ex, ey = _at(ox, oy, 262, 35)
    f.line(qx, qy, ex, ey, "muted", 1.0, dash=True)
    f.line(px, qy, qx, qy, "muted", 1.1, dash=True)
    f.line(qx, qy, qx, oy, "compare", 1.3, dash=True)
    f.line(px, oy, px, qy, "compare", 3.2)
    f.line(px, qy, px, py, "warn", 3.2)
    f.line(ox, oy, px, py, "muted", 1.4)
    f.line(ox, oy, qx, qy, "ink", 2.2)
    f.line(qx, qy, px, py, "path", 2.2)
    ux, uy = -math.cos(math.radians(35)), math.sin(math.radians(35))
    vx, vy = -math.sin(math.radians(35)), -math.cos(math.radians(35))
    _corner(f, qx, qy, ux, uy, vx, vy, 10)
    f.arc(ox, oy, 46, 0, 35, "ink", 1.3)
    f.text(ox + 58, oy - 16, "α", "ink", 13)
    f.arc(ox, oy, 70, 35, 60, "path", 1.3)
    f.text(ox + 62, oy - 62, "β", "path", 13)
    f.arc(px, py, 30, 270, 305, "ink", 1.2)
    f.text(px + 12, py + 44, "α", "ink", 12)
    f.dot(ox, oy, "ink", 3.5)
    f.dot(qx, qy, "ink", 4)
    f.dot(px, py, "path", 4.5)
    f.text(ox - 10, oy + 4, "O", "ink", 13, "end", bold=True)
    f.text(qx + 12, qy + 4, "Q", "ink", 13, "start", bold=True)
    f.text(px - 6, py - 12, "P", "path", 13, bold=True)
    mx, my = (ox + qx) / 2, (oy + qy) / 2
    f.text(mx + 60, my - 10, "cos β", "ink", 12)
    f.text((px + qx) / 2 + 22, (py + qy) / 2 - 6, "sin β", "path", 12)
    f.text((ox + px) / 2 - 14, (oy + py) / 2 - 6, "1", "muted", 12)
    lx = 350
    f.text(lx, 52, "The height of P is sin(α + β).", "ink", 13, "start", bold=True)
    f.line(lx, 84, lx + 22, 84, "compare", 3.2)
    f.text(lx + 30, 84, "the height of Q: sin α cos β = 0.5198", "compare", 12.5, "start")
    f.line(lx, 110, lx + 22, 110, "warn", 3.2)
    f.text(lx + 30, 110, "from Q up to P: cos α sin β = 0.3462", "warn", 12.5, "start")
    f.text(lx, 140, "Together 0.8660, which is sin 60°.", "ink", 12.5, "start")
    f.text(lx, 182, "Sideways: cos α cos β = 0.7424 to the", "muted", 12, "start")
    f.text(lx, 200, "right, then sin α sin β = 0.2424 back.", "muted", 12, "start")
    f.text(lx, 218, "That leaves 0.5, which is cos 60°.", "muted", 12, "start")
    return f


@figure("asum-slopes")
def _():
    f = Fig(660, 262, "Two straight lines from one point. The steeper one, the roof, rises 9 for a run of 12, the slope three quarters, at 36.87 degrees. The flatter one, the dormer, rises 5 for the same run, the slope five twelfths, at 22.62 degrees. The angle between them is 14.25 degrees, and its tangent is 16 over 63.")
    ox, oy, u = 70, 232, 22
    rx = ox + 12 * u
    f.line(ox, oy, rx + 30, oy, "muted", 1.2, dash=True)
    f.line(rx, oy, rx, oy - 9 * u, "muted", 1.2, dash=True)
    f.line(ox, oy, rx, oy - 9 * u, "ink", 2.4)
    f.line(ox, oy, rx, oy - 5 * u, "path", 2.4)
    f.arc(ox, oy, 96, 0, 22.62, "path", 1.3)
    f.text(ox + 122, oy - 20, "22.62°", "path", 12)
    f.arc(ox, oy, 168, 22.62, 36.87, "warn", 2.0)
    wx, wy = _at(ox, oy, 186, 29.7)
    f.text(wx, wy, "φ", "warn", 13.5, bold=True)
    f.text((ox + rx) / 2, oy + 16, "12", "muted", 12.5)
    f.text(rx + 10, oy - 2.5 * u, "5", "path", 12.5, "start")
    f.text(rx + 10, oy - 7 * u, "9 in all", "ink", 12.5, "start")
    f.text(ox + 150, oy - 142, "roof, slope 3/4", "ink", 12.5, "end", bold=True)
    f.text(rx - 8, oy - 42, "dormer, slope 5/12", "path", 12.5, "end", bold=True)
    f.text(430, 70, "tan φ comes from the slopes:", "ink", 12.5, "start")
    f.text(430, 96, "(3/4 − 5/12) over (1 + 3/4 · 5/12)", "ink", 12.5, "start")
    f.text(430, 122, "= 16/63 = 0.2540", "ink", 12.5, "start", bold=True)
    f.text(430, 152, "so φ = 14.25°", "warn", 13, "start", bold=True)
    return f


@figure("asum-double")
def _():
    f = Fig(660, 318, "A graph of the distance of the jet in metres against its angle from 0 to 90 degrees. The curve rises from 0 to a peak of 14.68 metres at 45 degrees and falls back to 0 in the same shape. A level line at 8 metres cuts it at 16.51 and at 73.49 degrees. The points at 30 and 60 degrees are both at 12.71 metres.")
    ax = Axes(f, (72, 28, 540, 226), (0, 90), (0, 16), grid=(15, 4), ticks=(15, 4), xname="", yname="", tick_labels=False)
    for v in range(0, 91, 15):
        ax.label(v, 0, f"{v}°", "muted", 11, dy=14)
    for v in (4, 8, 12, 16):
        ax.label(0, v, str(v), "muted", 11, "end", dx=-8)
    ax.seg(45, 0, 45, _jet(45), "muted", 1.2, dash=True)
    ax.seg(0, 8, 90, 8, "warn", 1.3, dash=True)
    ax.plot(_jet, "path", 2.8, domain=(0, 90))
    ax.dot(45, _jet(45), "ink", "45°: 14.68 m", dx=10, dy=-10, size=12.5)
    ax.dot(16.51, 8, "warn", "16.51°", dx=9, dy=13, size=12)
    ax.dot(73.49, 8, "warn", "73.49°", dx=-9, dy=13, anchor="end", size=12)
    ax.dot(30, _jet(30), "ink", "30°: 12.71 m", dx=-9, dy=-8, anchor="end", size=12)
    ax.dot(60, _jet(60), "ink", "60°: 12.71 m", dx=9, dy=-8, size=12)
    ax.label(45, 0, "angle of the jet", "muted", 12.5, dy=34)
    ax.label(0, 16, "distance in m", "ink", 13, "start", dx=8, dy=-12, bold=True)
    return f


@figure("asum-square")
def _():
    f = Fig(660, 306, "A graph from 0 to 360 degrees with two curves. The sine wave swings once between minus 1 and 1 about 0. Its square swings twice between 0 and 1 about the dashed midline at one half, and never goes below 0. It is 0 where the sine is 0 and 1 where the sine is 1 or minus 1.")
    ax = Axes(f, (72, 26, 540, 222), (0, 360), (-1.2, 1.2), grid=(45, 0.5), ticks=(90, 0.5), xname="", yname="", tick_labels=False)
    for v in range(0, 361, 90):
        ax.label(v, -1.2, f"{v}°", "muted", 11, dy=14)
    for v in (-1, -0.5, 0.5, 1):
        ax.label(0, v, _minus(v), "muted", 11, "end", dx=-8)
    ax.seg(0, 0.5, 360, 0.5, "warn", 1.3, dash=True)
    ax.plot(_sin, "muted", 2.0, domain=(0, 360))
    ax.plot(lambda x: _sin(x) ** 2, "path", 2.9, domain=(0, 360))
    ax.label(180, 0.5, "midline ½", "warn", 12, dy=-10)
    ax.label(228, -0.86, "sin x", "muted", 12.5, "end")
    ax.label(98, 1.0, "sin² x", "path", 13, "start", dx=6, dy=-8, bold=True)
    return f


@figure("asum-product")
def _():
    f = Fig(660, 356, "Two graphs over one second. The upper one shows the product of a wave of 5 hertz and a wave of 3 hertz: a wiggly curve whose size grows and shrinks. The lower one shows the two waves that add up to it: a slow wave of 2 hertz and a fast wave of 8 hertz, each with the amplitude one half.")
    two = 2 * math.pi
    top = Axes(f, (72, 22, 540, 128), (0, 1), (-1.1, 1.1), grid=(0.25, 0.5), ticks=(0.25, 0.5), xname="", yname="", tick_labels=False)
    for v in (-1, 0, 1):
        top.label(0, v, _minus(v), "muted", 11, "end", dx=-8)
    top.plot(lambda t: math.cos(two * 5 * t) * math.cos(two * 3 * t), "ink", 2.4, domain=(0, 1), samples=600)
    top.label(0.25, 1.1, "5 Hz times 3 Hz", "ink", 12.5, dy=13, bold=True)
    low = Axes(f, (72, 182, 540, 128), (0, 1), (-1.1, 1.1), grid=(0.25, 0.5), ticks=(0.25, 0.5), xname="", yname="", tick_labels=False)
    for v in (-1, 0, 1):
        low.label(0, v, _minus(v), "muted", 11, "end", dx=-8)
    for v in (0, 0.25, 0.5, 0.75, 1):
        low.label(v, -1.1, show(v), "muted", 11, dy=14)
    low.plot(lambda t: 0.5 * math.cos(two * 8 * t), "warn", 1.8, domain=(0, 1), samples=600)
    low.plot(lambda t: 0.5 * math.cos(two * 2 * t), "path", 2.8, domain=(0, 1), samples=400)
    low.label(1, 1.1, "half of 8 Hz", "warn", 12.5, "end", dx=-8, dy=13, bold=True)
    low.label(0, 1.1, "half of 2 Hz", "path", 12.5, "start", dx=10, dy=13, bold=True)
    low.label(0.5, -1.1, "time in seconds", "muted", 12.5, dy=34)
    return f


@figure("asum-family")
def _():
    f = Fig(660, 318, "A chart of boxes joined by arrows. At the top the two sum formulas, with their differences. Arrows lead from it to four boxes: the turning rule, by multiplying with r; the tangent of a sum, by dividing; the double angle, by setting beta equal to alpha; and products into sums, by adding and subtracting. From the double angle an arrow leads to lowering a power, by solving for the square, and from there to the half angle, by writing theta over 2 for alpha.")
    _box(f, 330, 40, 290, 50, ["sin(α ± β) and cos(α ± β)", "the sum formulas; −β gives the differences"], "path", "active")
    row = 148
    xs = (86, 246, 412, 574)
    names = (["the turning rule", "x′, y′ from x, y"], ["tangent of a sum", "angle between slopes"], ["double angle", "sin 2α, cos 2α"], ["products into sums", "sin α cos β and others"])
    moves = ("times r", "divide", "β = α", "add, subtract")
    starts = (230, 300, 360, 430)
    for x, lines, move, sx in zip(xs, names, moves, starts):
        _box(f, x, row, 150, 46, lines)
        f.line(sx, 65, x, row - 23, "muted", 1.4, arrow=True)
        mx, my = (sx + x) / 2, (65 + row - 23) / 2
        f.text(mx + (16 if x > 330 else -16), my - 2, move, "muted", 11.5, "start" if x > 330 else "end")
    _box(f, 412, 262, 150, 46, ["lowering a power", "sin² α, cos² α"])
    f.line(412, row + 23, 412, 262 - 23, "muted", 1.4, arrow=True)
    f.text(404, (row + 262) / 2, "solve for the square", "muted", 11.5, "end")
    _box(f, 586, 262, 132, 46, ["half angle", "sign by the quadrant"])
    f.line(487, 262, 520, 262, "muted", 1.4, arrow=True)
    f.text(503, 232, "θ/2 for α", "muted", 11.5)
    return f


@figure("asum-power")
def _():
    f = Fig(660, 372, "Two graphs over 20 milliseconds. The upper one shows the voltage as a sine wave and the current as a sine wave of the same period that runs about 2 milliseconds behind it. The lower one shows their product, the power: a wave with two periods in the same time, between minus 162.5 and 1462.5 watts, about the dashed average of 650 watts. It is below 0 from 0 to 2.05 milliseconds and again from 10 to 12.05 milliseconds.")
    top = Axes(f, (78, 22, 534, 118), (0, 20), (-1.2, 1.5), grid=(2.5, 0.5), ticks=(5, 1), xname="", yname="", tick_labels=False)
    for v in (-1, 0, 1):
        top.label(0, v, _minus(v), "muted", 11, "end", dx=-8)
    top.plot(lambda t: _sin(18 * t), "ink", 2.4, domain=(0, 20))
    top.plot(lambda t: _sin(18 * t - 36.87), "path", 2.4, domain=(0, 20))
    top.label(3.4, 1.26, "voltage", "ink", 12.5, bold=True)
    top.label(9.4, 1.26, "current", "path", 12.5, bold=True)
    top.label(20, 1.26, "each as a share of its peak", "muted", 11.5, "end", dx=-8)
    low = Axes(f, (78, 176, 534, 150), (0, 20), (-400, 2000), grid=(2.5, 400), ticks=(5, 400), xname="", yname="", tick_labels=False)
    for v in (-400, 0, 400, 800, 1200, 1600):
        low.label(0, v, _minus(v), "muted", 11, "end", dx=-8)
    for v in (0, 5, 10, 15, 20):
        low.label(v, -400, str(v), "muted", 11, dy=14)
    low.seg(0, 0, 20, 0, "ink", 1.2)
    low.seg(0, 650, 20, 650, "warn", 1.3, dash=True)
    low.plot(_motor_power, "path", 2.8, domain=(0, 20))
    low.label(11, 650, "average 650 W", "warn", 12, dy=12, bold=True)
    low.label(6.02, 1462.5, "1462.5 W", "ink", 11.5, dy=-10)
    low.label(1.02, -162.5, "−162.5 W", "ink", 11.5, "start", dx=8, dy=13)
    low.label(11.02, -162.5, "below 0", "ink", 11.5, "start", dx=8, dy=13)
    low.label(10, -400, "time in milliseconds", "muted", 12.5, dy=34)
    low.label(0, 2000, "power in W", "ink", 12.5, "start", dx=8, dy=12, bold=True)
    return f


@figure("asum-mixer")
def _():
    f = Fig(660, 300, "Two lines of frequency from 0 to 240 megahertz, one above the other. On the upper line, before the mixer, stand the wanted station at 98.5, the radio's own wave at 109.2 and the image at 119.9. A shaded strip marks the FM band from 87.5 to 108, and the image lies outside it. On the lower line, after the mixer, both the station and the image have landed on 10.7. Their sums lie at 207.7 and 229.1.")
    x0, k, ya, yb = 46, 2.4, 112, 236

    def x(freq):
        return x0 + freq * k

    for y in (ya, yb):
        f.line(x0, y, x(240) + 14, y, "ink", 1.3, arrow=True)
        for v in range(0, 241, 50):
            f.line(x(v), y - 4, x(v), y + 4, "ink", 1.1)
            f.text(x(v), y + 16, str(v), "muted", 11)
    f.rect(x(87.5), ya - 12, x(108) - x(87.5), 12, "muted", "active", 0.8)
    f.text(x(87.5) - 6, ya - 6, "FM band", "muted", 11.5, "end")
    f.line(x(98.5), ya, x(10.7), yb - 52, "ink", 1.0, dash=True)
    f.line(x(119.9), ya, x(10.7) + 3, yb - 52, "warn", 1.0, dash=True)
    f.line(x(98.5), ya, x(207.7), yb - 34, "ink", 1.0, dash=True)
    f.line(x(119.9), ya, x(229.1), yb - 34, "warn", 1.0, dash=True)
    f.line(x(98.5), ya, x(98.5), ya - 46, "ink", 3)
    f.line(x(109.2), ya, x(109.2), ya - 76, "path", 3)
    f.line(x(119.9), ya, x(119.9), ya - 46, "warn", 3)
    f.text(x(98.5) - 7, ya - 50, "station 98.5", "ink", 12, "end", bold=True)
    f.text(x(109.2), ya - 86, "the radio's own wave, 109.2", "path", 12, bold=True)
    f.text(x(119.9) + 7, ya - 50, "image 119.9", "warn", 12, "start", bold=True)
    f.line(x(10.7) - 1.5, yb, x(10.7) - 1.5, yb - 50, "ink", 3)
    f.line(x(10.7) + 1.5, yb, x(10.7) + 1.5, yb - 50, "warn", 3)
    f.line(x(207.7), yb, x(207.7), yb - 32, "ink", 3)
    f.line(x(229.1), yb, x(229.1), yb - 32, "warn", 3)
    f.text(x(10.7) + 12, yb - 30, "10.7: both land here", "ink", 12, "start", bold=True)
    f.text(x(207.7) - 6, yb - 13, "207.7", "ink", 11.5, "end")
    f.text(x(229.1) + 6, yb - 13, "229.1", "warn", 11.5, "start")
    f.text(x(240) + 14, ya - 14, "before the mixer", "muted", 12, "end")
    f.text(x(240) + 14, yb + 34, "after the mixer, in MHz", "muted", 12, "end")
    return f


@figure("asum-gear")
def _():
    f = Fig(660, 300, "Two unit circles. The left one is the motor shaft: one point at 0.28, minus 0.96, which is the angle minus 73.74 degrees and also 286.26 degrees. The right one is the arm: two points at opposite ends of a diameter, 0.8, minus 0.6 at minus 36.87 degrees and minus 0.8, 0.6 at 143.13 degrees.")
    r = 96
    for cx, title in ((168, "the motor shaft: θ"), (476, "the arm: θ/2")):
        _unit(f, cx, 160, r, 18, names=False)
        f.text(cx, 22, title, "ink", 13, bold=True)
    cx, cy = 168, 160
    px, py = _at(cx, cy, r, -73.74)
    f.line(cx, cy, px, py, "path", 2.2)
    f.dot(px, py, "path", 5)
    f.text(px + 10, py + 12, "(0.28, −0.96)", "path", 12.5, "start", bold=True)
    f.arc(cx, cy, 30, -73.74, 0, "ink", 1.3)
    f.text(cx + 46, cy + 30, "−73.74°", "ink", 11.5, "start")
    f.arc(cx, cy, 40, 0, 286.26, "muted", 1.2)
    lx, ly = _at(cx, cy, 66, 140)
    f.text(lx, ly, "286.26°", "muted", 11.5)
    cx = 476
    ax_, ay_ = _at(cx, cy, r, -36.87)
    bx_, by_ = _at(cx, cy, r, 143.13)
    f.line(ax_, ay_, bx_, by_, "muted", 1.2, dash=True)
    f.line(cx, cy, ax_, ay_, "path", 2.2)
    f.line(cx, cy, bx_, by_, "warn", 2.2)
    f.dot(ax_, ay_, "path", 5)
    f.dot(bx_, by_, "warn", 5)
    f.text(ax_ + 12, ay_ + 14, "(0.8, −0.6)", "path", 12.5, "start", bold=True)
    f.text(ax_ + 12, ay_ + 31, "−36.87°", "path", 11.5, "start")
    f.text(bx_ - 12, by_ - 30, "(−0.8, 0.6)", "warn", 12.5, "end", bold=True)
    f.text(bx_ - 12, by_ - 13, "143.13°", "warn", 11.5, "end")
    f.line(290, 160, 350, 160, "muted", 1.4, arrow=True)
    f.text(320, 146, "halved", "muted", 12)
    return f


@figure("asum-arm")
def _():
    f = Fig(660, 290, "A robot arm from the side. The upper arm, 0.50 metres long, rises from the shoulder at the angle alpha, 40 degrees, to the elbow. The forearm, 0.40 metres long, goes on from the elbow in a direction that is beta, 30 degrees, steeper than the upper arm, to the hand. A dashed line r joins the shoulder and the hand.")
    ox, oy, k = 96, 256, 300
    ex, ey = ox + 0.3830 * k, oy - 0.3214 * k
    hx, hy = ox + 0.5198 * k, oy - 0.6973 * k
    f.line(ox, oy, ox + 250, oy, "muted", 1.2, dash=True)
    dx, dy = _at(ex, ey, 84, 40)
    f.line(ex, ey, dx, dy, "muted", 1.2, dash=True)
    f.line(ox, oy, hx, hy, "warn", 1.4, dash=True)
    f.line(ox, oy, ex, ey, "ink", 4)
    f.line(ex, ey, hx, hy, "path", 4)
    f.arc(ox, oy, 54, 0, 40, "ink", 1.3)
    f.text(ox + 68, oy - 22, "α = 40°", "ink", 12, "start")
    f.arc(ex, ey, 46, 40, 70, "path", 1.3)
    f.text(dx + 7, dy - 2, "β = 30°", "path", 12, "start")
    for x, y, c in ((ox, oy, "ink"), (ex, ey, "ink"), (hx, hy, "path")):
        f.dot(x, y, c, 5)
    f.text(ox - 10, oy + 14, "shoulder", "ink", 12, "end")
    f.text(ex + 12, ey + 14, "elbow", "ink", 12, "start")
    f.text(hx + 10, hy - 6, "hand", "path", 12.5, "start", bold=True)
    f.text(ox + 0.7 * (ex - ox) + 10, oy + 0.7 * (ey - oy) + 17, "0.50 m", "ink", 12, "start")
    f.text(ex + 0.75 * (hx - ex) + 12, ey + 0.75 * (hy - ey), "0.40 m", "path", 12, "start")
    f.text((ox + hx) / 2 - 14, (oy + hy) / 2 - 12, "*r*", "warn", 13, "end")
    f.text(410, 96, "The forearm points in the", "muted", 12.5, "start")
    f.text(410, 116, "direction α + β = 70°.", "muted", 12.5, "start")
    return f


@figure("asum-cordic")
def _():
    f = Fig(660, 312, "A drawing of the five steps. The point starts at 1, 0 on the unit circle. It jumps to 1, 1 at 45 degrees, then to 1.5, 0.5 at 18.4 degrees, then to 1.375, 0.875 at 32.5 degrees, and on to two more points that lie ever closer to the dashed line of 30 degrees, on alternating sides. Every point lies further from the centre than the one before. The last one lies near the dashed arc of radius 1.6457.")
    ox, oy, k = 70, 282, 200
    f.line(ox, oy, ox + 370, oy, "muted", 1.2)
    f.line(ox, oy, ox, oy - 250, "muted", 1.2)
    f.arc(ox, oy, k, 0, 62, "muted", 1.2)
    f.arc(ox, oy, 1.6457 * k, 8, 52, "muted", 1.1)
    tx, ty = _at(ox, oy, 1.95 * k, 30)
    f.line(ox, oy, tx, ty, "warn", 1.3, dash=True)
    f.text(tx + 6, ty - 2, "30°", "warn", 13, "start", bold=True)
    pts = [(1, 0), (1, 1), (1.5, 0.5), (1.375, 0.875), (1.484375, 0.703125), (1.440430, 0.795898)]
    pix = [(ox + x * k, oy - y * k) for x, y in pts]
    for i in range(len(pix) - 1):
        f.line(*pix[i], *pix[i + 1], "path", 1.6)
    f.dot(*pix[0], "ink", 4.5)
    for p in pix[1:]:
        f.dot(*p, "path", 4)
    f.text(pix[0][0] + 4, pix[0][1] + 16, "start (1, 0)", "ink", 12, "start")
    f.text(pix[1][0] - 10, pix[1][1] - 6, "step 0: (1, 1)", "path", 12, "end")
    f.text(pix[2][0] + 10, pix[2][1] + 8, "step 1: (1.5, 0.5)", "path", 12, "start")
    f.text(pix[3][0] - 4, pix[3][1] - 14, "step 2", "path", 12)
    f.text(pix[4][0] + 10, pix[4][1] + 11, "step 3", "path", 12, "start")
    f.text(pix[5][0] + 12, pix[5][1] - 1, "step 4", "path", 12, "start")
    f.text(ox + k - 36, oy - 46, "radius 1", "muted", 11.5, "end")
    f.text(ox + 1.6457 * k * 0.99 + 8, oy - 1.6457 * k * 0.139 - 4, "radius 1.6457", "muted", 11.5, "start")
    return f


# ----- 6.9 trigonometric equations -----


def _tide(t):
    """The water height of lesson 6.9 in metres, t hours after midnight."""
    return 3.0 + 2.0 * _cos(28.8 * (t - 1.5))


def _ring(f, x, y, colour="warn"):
    """A ring round a point, to single it out."""
    f.circle(x, y, 9.5, colour, None, 1.7)


def _pair(f, cx, first, second):
    """Two legend entries under a circle: the calculator's angle and the second one."""
    f.dot(cx - 62, 242, "path", 4)
    f.text(cx - 53, 242, first, "path", 12.5, "start", bold=True)
    f.dot(cx - 14, 242, "compare", 4)
    f.text(cx - 5, 242, second, "compare", 12.5, "start", bold=True)


def _degree_ticks(ax, xs, bottom, ys, left):
    """Angle labels below the box and plain numbers to its left."""
    for v in xs:
        ax.label(v, bottom, _minus(v) + "°", "muted", 11, dy=14)
    for v in ys:
        ax.label(left, v, _minus(v), "muted", 11, "end", dx=-8)


@figure("teq-causeway")
def _():
    f = Fig(660, 326, "A graph of the water height over 24 hours: a wave between 1 and 5 metres with its high points at 01:30 and 14:00. A dashed line marks the road at 2.4 metres. The wave passes the line at 05:14, 10:16, 17:44 and 22:46, and the two stretches where the water is below the road are shaded.")
    ax = Axes(f, (72, 26, 540, 226), (0, 24), (0, 6), grid=(3, 1), ticks=(3, 1), xname="", yname="", tick_labels=False)
    for v in range(0, 25, 3):
        ax.label(v, 0, f"{v:02d}:00", "muted", 11, dy=14)
    for v in range(1, 7):
        ax.label(0, v, f"{v} m", "muted", 11, "end", dx=-8)
    for a, b in ((5.231, 10.269), (17.731, 22.769)):
        pts = [(a + (b - a) * i / 40, _tide(a + (b - a) * i / 40)) for i in range(41)]
        ax.area(pts, "done")
        ax.label((a + b) / 2, 1.75, "road open", "done", 12, bold=True)
    ax.seg(0, 2.4, 24, 2.4, "warn", 1.5, dash=True)
    ax.plot(_tide, "path", 2.8, domain=(0, 24))
    ax.label(0, 2.4, "road, 2.4 m", "warn", 12, "start", dx=6, dy=13)
    for t, name, dx, anchor in ((5.231, "05:14", -8, "end"), (10.269, "10:16", 8, "start"), (17.731, "17:44", -8, "end"), (22.769, "22:46", 8, "start")):
        ax.dot(t, 2.4, "ink")
        ax.label(t, 2.4, name, "ink", 12, anchor, dx=dx, dy=14, bold=(name == "05:14"))
    ax.label(1.5, 5.0, "high water 01:30", "path", 12, "start", dx=-16, dy=-13)
    f.text(342, 304, "time of day", "muted", 12)
    return f


@figure("teq-crossings")
def _():
    f = Fig(660, 312, "A cosine wave from minus 360 to 720 degrees with a dashed level line at minus 0.3. The wave meets the line six times. Three of the meeting points, one period apart, are marked in one colour, and the three others in a second colour.")
    ax = Axes(f, (72, 26, 540, 200), (-360, 720), (-1.3, 1.3), grid=(90, 0.5), ticks=(180, 0.5), xname="", yname="", tick_labels=False)
    _degree_ticks(ax, range(-360, 721, 180), -1.3, (-1, 1), -360)
    ax.seg(-360, -0.3, 720, -0.3, "warn", 1.5, dash=True)
    ax.plot(_cos, "ink", 2.4, domain=(-360, 720))
    ax.label(720, -0.3, "−0.3", "warn", 12, "start", dx=6)
    for k in (-1, 0, 1):
        ax.dot(107.46 + 360 * k, -0.3, "path")
        ax.dot(-107.46 + 360 * (k + 1), -0.3, "compare")
    ax.label(107.46, -0.3, "107.46°", "path", 12, "end", dx=-9, dy=-12, bold=True)
    ax.label(252.54, -0.3, "252.54°", "compare", 12, "start", dx=9, dy=-12, bold=True)
    y = ax.Y(-1.06)
    f.line(ax.X(107.46), y, ax.X(467.46), y, "path", 1.3, arrow=True)
    f.line(ax.X(467.46), y, ax.X(107.46), y, "path", 1.3, arrow=True)
    ax.label(287.46, -1.06, "+ 360°", "path", 11.5, dy=-9, bold=True)
    f.dot(150, 278, "path")
    f.text(162, 278, "107.46° + 360° k: on the way down", "path", 12.5, "start")
    f.dot(150, 298, "compare")
    f.text(162, 298, "−107.46° + 360° k: on the way up", "compare", 12.5, "start")
    return f


@figure("teq-circles")
def _():
    f = Fig(660, 300, "Three unit circles. In the first a level line meets the circle in two points at equal heights, at the angles x1 and 180 degrees minus x1. In the second an upright line meets it in two points, one above the other, at x1 and minus x1. In the third a line through the centre meets it in two opposite points, at x1 and x1 plus 180 degrees.")
    r, cy = 80, 132
    # the sine: a level line
    cx = 112
    _unit(f, cx, cy, r, 16, names=False)
    hy = cy - 0.6 * r
    f.line(cx - r - 14, hy, cx + r + 14, hy, "warn", 1.6)
    for deg, colour in ((36.87, "path"), (143.13, "compare")):
        px, py = _at(cx, cy, r, deg)
        f.line(cx, cy, px, py, colour, 1.8)
        f.dot(px, py, colour)
    f.arc(cx, cy, 26, 0, 36.87, "path", 1.4)
    f.text(cx + 7, hy - 10, "c", "warn", 12.5, "start", bold=True)
    _pair(f, cx, "x₁", "180° − x₁")
    f.text(cx, 266, "sin x = c", "ink", 14, bold=True)
    f.text(cx, 285, "mirror images left and right", "muted", 11.5)
    # the cosine: an upright line
    cx = 330
    _unit(f, cx, cy, r, 16, names=False)
    vx = cx + 0.5 * r
    f.line(vx, cy - r - 14, vx, cy + r + 14, "warn", 1.6)
    for deg, colour in ((60, "path"), (-60, "compare")):
        px, py = _at(cx, cy, r, deg)
        f.line(cx, cy, px, py, colour, 1.8)
        f.dot(px, py, colour)
    f.arc(cx, cy, 26, 0, 60, "path", 1.4)
    f.text(vx + 7, cy + 13, "c", "warn", 12.5, "start", bold=True)
    _pair(f, cx, "x₁", "−x₁")
    f.text(cx, 266, "cos x = c", "ink", 14, bold=True)
    f.text(cx, 285, "mirror images above and below", "muted", 11.5)
    # the tangent: a line through the centre
    cx = 548
    _unit(f, cx, cy, r, 16, names=False)
    ax_, ay_ = _at(cx, cy, r + 16, 36.87)
    bx_, by_ = _at(cx, cy, r + 16, 216.87)
    f.line(bx_, by_, ax_, ay_, "warn", 1.6)
    for deg, colour in ((36.87, "path"), (216.87, "compare")):
        px, py = _at(cx, cy, r, deg)
        f.dot(px, py, colour)
    f.arc(cx, cy, 28, 0, 36.87, "path", 1.4)
    f.text(ax_ - 4, ay_ - 24, "slope c", "warn", 12, "end", bold=True)
    _pair(f, cx, "x₁", "x₁ + 180°")
    f.text(cx, 266, "tan x = c", "ink", 14, bold=True)
    f.text(cx, 285, "opposite points", "muted", 11.5)
    return f


@figure("teq-inner")
def _():
    f = Fig(660, 292, "The graph of the sine of 3 x from 0 to 360 degrees: three full waves. A dashed level line at 0.5 meets it at 10, 50, 130, 170, 250 and 290 degrees. The points at 10 and 50 degrees are ringed.")
    ax = Axes(f, (72, 30, 540, 208), (0, 360), (-1.3, 1.3), grid=(30, 0.5), ticks=(90, 0.5), xname="", yname="", tick_labels=False)
    _degree_ticks(ax, range(0, 361, 90), -1.3, (-1, 1), 0)
    ax.seg(0, 0.5, 360, 0.5, "warn", 1.5, dash=True)
    ax.plot(lambda x: _sin(3 * x), "ink", 2.4, domain=(0, 360), samples=600)
    for x, colour in ((10, "path"), (130, "path"), (250, "path"), (50, "compare"), (170, "compare"), (290, "compare")):
        ax.dot(x, 0.5, colour)
        ringed = x in (10, 50)
        side = -1 if (colour == "path") != ringed else 1
        ax.label(x, 0.5, f"{x}°", colour, 11.5, dy=24 if ringed else -14, dx=14 * side, bold=True)
    _ring(f, ax.X(10), ax.Y(0.5))
    _ring(f, ax.X(50), ax.Y(0.5))
    ax.label(360, 0.5, "0.5", "warn", 12, "start", dx=6)
    f.dot(208, 274, "path")
    f.text(219, 274, "10° + 120° k", "path", 12.5, "start")
    f.dot(368, 274, "compare")
    f.text(379, 274, "50° + 120° k", "compare", 12.5, "start")
    return f


@figure("teq-squared")
def _():
    f = Fig(660, 300, "The graph of sine x plus cosine x from 0 to 360 degrees, a wave between about minus 1.41 and 1.41. A dashed line at 1 meets it at 0, 90 and 360 degrees, marked with filled dots. A second dashed line at minus 1 meets it at 180 and 270 degrees, marked with hollow dots.")
    ax = Axes(f, (72, 26, 540, 222), (0, 360), (-1.7, 1.7), grid=(45, 0.5), ticks=(90, 1), xname="", yname="", tick_labels=False)
    _degree_ticks(ax, range(0, 361, 90), -1.7, (-1, 1), 0)
    ax.seg(0, 1, 360, 1, "done", 1.5, dash=True)
    ax.seg(0, -1, 360, -1, "warn", 1.5, dash=True)
    ax.plot(lambda x: _sin(x) + _cos(x), "ink", 2.5, domain=(0, 360))
    for x in (0, 90, 360):
        ax.dot(x, 1, "done")
    for x in (180, 270):
        ax.dot(x, -1, "warn", hollow=True)
    ax.label(250, 1, "level 1: the equation", "done", 12, dy=-11, bold=True)
    ax.label(0, -1, "level −1: let in by the squaring", "warn", 12, "start", dx=8, dy=-11, bold=True)
    ax.label(180, -1, "180°", "warn", 11.5, "start", dx=9, dy=-12)
    ax.label(270, -1, "270°", "warn", 11.5, "end", dx=-9, dy=-12)
    ax.label(90, 1, "90°", "done", 11.5, "start", dx=8, dy=-11)
    ax.label(42, 1.42, "sin x + cos x", "ink", 12.5, "start", dx=8, dy=-8)
    return f


@figure("teq-ineq")
def _():
    f = Fig(660, 300, "On the left, a sine wave from 0 to 360 degrees with a dashed level line at 0.5. The part of the wave above the line, from 30 to 150 degrees, is shaded, and a thick bar on the axis marks that stretch. Test points at 90 and at 270 degrees are marked. On the right, a unit circle with the same level line and the arc above it drawn thick.")
    ax = Axes(f, (58, 28, 372, 208), (0, 360), (-1.3, 1.3), grid=(30, 0.5), ticks=(90, 0.5), xname="", yname="", tick_labels=False)
    _degree_ticks(ax, range(0, 361, 90), -1.3, (-1, 1), 0)
    pts = [(30 + 120 * i / 40, _sin(30 + 120 * i / 40)) for i in range(41)]
    ax.area(pts, "done")
    ax.seg(0, 0.5, 360, 0.5, "warn", 1.5, dash=True)
    ax.plot(_sin, "ink", 2.4, domain=(0, 360))
    ax.seg(30, 0, 150, 0, "done", 5)
    ax.dot(30, 0.5, "ink")
    ax.dot(150, 0.5, "ink")
    ax.label(30, 0.5, "30°", "ink", 11.5, "end", dx=-7, dy=-11)
    ax.label(150, 0.5, "150°", "ink", 11.5, "start", dx=7, dy=-11)
    ax.dot(90, 1, "done")
    ax.label(90, 1, "test 90°: 1, above", "done", 11.5, "start", dx=9, dy=-9)
    ax.dot(270, -1, "warn", hollow=True)
    ax.label(270, -1, "test 270°: −1, below", "warn", 11.5, dy=17)
    f.text(244, 276, "30° < x < 150°", "done", 13, bold=True)
    cx, cy, r = 548, 130, 82
    _unit(f, cx, cy, r, 14, names=False)
    hy = cy - 0.5 * r
    f.line(cx - r - 12, hy, cx + r + 12, hy, "warn", 1.5, dash=True)
    f.arc(cx, cy, r, 30, 150, "done", 5)
    for deg in (30, 150):
        px, py = _at(cx, cy, r, deg)
        f.dot(px, py, "ink")
    f.text(cx + 78, hy + 13, "30°", "ink", 11.5, "start")
    f.text(cx - 78, hy + 13, "150°", "ink", 11.5, "end")
    f.text(cx, 276, "the arc above the line", "done", 12.5, bold=True)
    return f


@figure("teq-fixed")
def _():
    f = Fig(660, 336, "A graph with the falling curve of the cosine and the rising line y equals x, for x from 0 to 1.2 in radians. They cross at 0.7391. A path of upright and level steps starts at x equals 1 and winds inwards round the crossing. Beside the graph the values 1, 0.5403, 0.8576, 0.6543, 0.7935 and 0.7014 are listed.")
    ax = Axes(f, (64, 22, 300, 270), (0, 1.2), (0, 1.2), grid=(0.2, 0.2), ticks=(0.2, 0.2), xname="", yname="", tick_labels=False)
    for v in (0.2, 0.4, 0.6, 0.8, 1.0):
        ax.label(v, 0, show(v), "muted", 11, dy=14)
        ax.label(0, v, show(v), "muted", 11, "end", dx=-8)
    ax.plot(lambda x: x, "muted", 1.8, domain=(0, 1.2))
    ax.plot(math.cos, "path", 2.8, domain=(0, 1.2))
    x = 1.0
    ax.seg(x, 0, x, math.cos(x), "warn", 1.3)
    for _i in range(9):
        y = math.cos(x)
        ax.seg(x, y, y, y, "warn", 1.3)
        ax.seg(y, y, y, math.cos(y), "warn", 1.3)
        x = y
    ax.dot(0.7391, 0.7391, "ink")
    ax.label(0.7391, 0.7391, "0.7391", "ink", 12.5, "start", dx=12, dy=2, bold=True)
    ax.label(0.16, 1.0, "y = cos x", "path", 12.5, "start", dy=-12, bold=True)
    ax.label(1.08, 1.08, "y = x", "muted", 12.5, "end", dx=-10)
    ax.label(1.0, 0, "start", "warn", 11.5, dy=27)
    f.text(214, 322, "x in radians", "muted", 12)
    lx = 410
    f.text(lx, 60, "Press the cosine key again and again:", "ink", 12.5, "start", bold=True)
    values = ("1", "0.5403", "0.8576", "0.6543", "0.7935", "0.7014", "0.7640", "0.7221")
    for i, v in enumerate(values):
        f.text(lx + 10, 88 + 22 * i, v, "warn" if i == 0 else "ink", 12.5, "start", mono=True)
    f.text(lx + 10, 88 + 22 * len(values), "…", "ink", 12.5, "start")
    f.text(lx + 10, 110 + 22 * len(values), "0.7391", "ink", 12.5, "start", bold=True, mono=True)
    f.text(lx + 76, 110 + 22 * len(values), "and it stays there", "muted", 12, "start")
    return f


@figure("teq-wiper")
def _():
    f = Fig(660, 318, "On the left, the sweep of a wiper blade as a sector from 0 to 110 degrees, with the blade drawn part of the way and a small camera at 75 degrees. On the right, a graph of the blade's angle over 4 seconds: a wave between 0 and 110 degrees with a dashed line at 75 degrees. The wave passes the line at 0.464, 1.036, 1.964, 2.536 and 3.464 seconds, with gaps of 0.572 and 0.928 seconds in turn.")
    px, py, r = 100, 250, 150
    f.arc(px, py, r, 0, 110, "muted", 1.3, fill="active")
    f.line(px, py, px + r, py, "muted", 1.3)
    ex, ey = _at(px, py, r, 110)
    f.line(px, py, ex, ey, "muted", 1.3)
    bx, by = _at(px, py, r, 38)
    f.line(px, py, bx, by, "ink", 4)
    cxm, cym = _at(px, py, 112, 75)
    gx, gy = _at(px, py, r + 6, 75)
    f.line(px, py, gx, gy, "warn", 1.4, dash=True)
    f.rect(cxm - 9, cym - 7, 18, 14, "warn", "solid-warn", 1.2, r=3)
    f.dot(px, py, "ink", 4)
    f.text(px + r + 4, py + 14, "0°, parked", "muted", 11.5, "end")
    f.text(ex - 6, ey - 9, "110°", "muted", 11.5)
    f.text(gx + 6, gy - 9, "camera, 75°", "warn", 12, "start", bold=True)
    f.text(bx + 8, by + 2, "blade", "ink", 12, "start")
    ax = Axes(f, (322, 30, 300, 214), (0, 4), (0, 120), grid=(0.5, 30), ticks=(1, 30), xname="", yname="", tick_labels=False)
    for v in range(5):
        ax.label(v, 0, f"{v} s", "muted", 11, dy=14)
    for v in (30, 60, 90, 120):
        ax.label(0, v, f"{v}°", "muted", 11, "end", dx=-7)
    ax.seg(0, 75, 4, 75, "warn", 1.5, dash=True)
    ax.plot(lambda t: 55 - 55 * _cos(240 * t), "ink", 2.4, domain=(0, 4), samples=500)
    for t in (0.4638, 1.9638, 3.4638):
        ax.dot(t, 75, "path")
    for t in (1.0362, 2.5362):
        ax.dot(t, 75, "compare")
    ax.label(0.75, 75, "0.572 s", "path", 11, dy=13)
    ax.label(1.5, 75, "0.928 s", "compare", 11, dy=13)
    ax.label(2.25, 75, "0.572 s", "path", 11, dy=13)
    ax.label(3.0, 75, "0.928 s", "compare", 11, dy=13)
    f.dot(332, 286, "path")
    f.text(343, 286, "on the way out", "path", 12, "start")
    f.dot(476, 286, "compare")
    f.text(487, 286, "on the way back", "compare", 12, "start")
    return f


@figure("teq-octave")
def _():
    f = Fig(660, 300, "The graph of cosine u plus cosine 2 u from 0 to 360 degrees. It starts at 2, passes through zero at 60 degrees, dips to about minus 1.1, rises to touch zero at 180 degrees without passing it, dips again, passes through zero at 300 degrees and returns to 2.")
    ax = Axes(f, (72, 26, 540, 214), (0, 360), (-1.5, 2.3), grid=(30, 0.5), ticks=(60, 1), xname="", yname="", tick_labels=False)
    _degree_ticks(ax, range(0, 361, 60), -1.5, (-1, 1, 2), 0)
    ax.seg(0, 0, 360, 0, "muted", 1.4)
    ax.plot(lambda u: _cos(u) + _cos(2 * u), "path", 2.8, domain=(0, 360))
    ax.dot(60, 0, "ink")
    ax.dot(300, 0, "ink")
    ax.dot(180, 0, "warn", hollow=True)
    ax.label(60, 0, "passes: 0.758 ms", "ink", 12, "start", dx=10, dy=-12, bold=True)
    ax.label(300, 0, "passes: 3.788 ms", "ink", 12, "end", dx=-10, dy=-12, bold=True)
    ax.label(180, 0, "touches: 2.273 ms", "warn", 12, dy=-16, bold=True)
    f.text(342, 284, "the angle u; one period lasts 4.545 ms", "muted", 12)
    return f


@figure("teq-spring")
def _():
    f = Fig(660, 312, "A graph over one swing, the angle u from 0 to 360 degrees. A solid wave between minus 5 and 5 starts at 4, rises to 5, and meets the dashed level 4 again at 73.74 degrees and at 360 degrees: filled dots. A second, dashed wave meets the level 4 at 106.26 and at 180 degrees: hollow dots.")
    ax = Axes(f, (72, 26, 540, 222), (0, 360), (-6, 6), grid=(30, 2), ticks=(90, 2), xname="", yname="", tick_labels=False)
    _degree_ticks(ax, range(0, 361, 90), -6, (-4, -2, 2, 4), 0)
    ax.seg(0, 4, 360, 4, "warn", 1.5, dash=True)
    ax.plot(lambda u: 3 * _sin(u) - 4 * _cos(u), "muted", 1.7, domain=(0, 360), dash=True)
    ax.plot(lambda u: 3 * _sin(u) + 4 * _cos(u), "path", 2.8, domain=(0, 360))
    for u in (0, 73.74, 360):
        ax.dot(u, 4, "done")
    for u in (106.26, 180):
        ax.dot(u, 4, "warn", hollow=True)
    ax.label(73.74, 4, "73.74°", "done", 11.5, "end", dx=-4, dy=14, bold=True)
    ax.label(106.26, 4, "106.26°", "warn", 11.5, "start", dx=4, dy=14)
    ax.label(180, 4, "180°", "warn", 11.5, "start", dx=9, dy=14)
    ax.label(0, -5.1, "the motion: 3 sin u + 4 cos u", "path", 12.5, "start", dx=10, bold=True)
    ax.label(248, 2.3, "the mirror wave", "muted", 12, "start", dx=12)
    ax.label(360, 4, "4 cm", "warn", 12, "start", dx=6)
    f.dot(196, 290, "done")
    f.text(207, 290, "solutions", "done", 12, "start")
    f.hollow(310, 290, "warn")
    f.text(321, 290, "let in by the squaring", "warn", 12, "start")
    return f


@figure("teq-grating")
def _():
    f = Fig(660, 318, "A laser beam comes from the left and meets a grating, drawn as an upright bar. Behind the grating seven beams fan out: one straight on, and three on each side at 18.61, 39.67 and 73.26 degrees.")
    gx, gy = 170, 160
    f.line(30, gy, gx, gy, "done", 3, arrow=True)
    f.text(96, gy - 14, "laser, 532 nm", "done", 12)
    for m, deg in ((0, 0), (1, 18.61), (2, 39.67), (3, 73.26), (-1, -18.61), (-2, -39.67), (-3, -73.26)):
        c, s = _cos(deg), _sin(deg)
        length = {0: 440, 1: 300, 2: 208, 3: 138}[abs(m)]
        ex, ey = gx + length * c, gy - length * s
        f.line(gx, gy, ex, ey, "done", 2.4 if m == 0 else 1.9)
        name = f"m = {_minus(m)}"
        angle = "" if m == 0 else f", {_minus(deg)}°"
        f.text(ex + 8, ey + (0 if m == 0 else 3 if m > 0 else -3), name + angle, "ink", 12, "start")
    f.rect(gx - 4, 22, 8, 276, "ink", "solid-ink", 1)
    f.text(gx - 12, 34, "grating", "ink", 12, "end")
    f.text(gx - 12, 51, "600 lines per mm", "muted", 11.5, "end")
    return f


@figure("teq-range")
def _():
    f = Fig(660, 190, "A number line of distances from 0 to 55 metres. Dots mark the candidates of the fast wave at 5.25, 20.25, 35.25 and 50.25 metres. A narrow band from 19.58 to 21.25 metres marks the window of the slow wave. Only the dot at 20.25 metres lies in the band.")
    x0, y0, k = 60, 104, 10
    f.rect(x0 + 19.58 * k, y0 - 34, (21.25 - 19.58) * k, 44, "warn", "warn", 1.2)
    f.line(x0, y0, x0 + 56 * k, y0, "ink", 1.5, arrow=True)
    for v in range(0, 56, 5):
        f.line(x0 + v * k, y0 - 4, x0 + v * k, y0 + 4, "ink", 1.2)
        if v % 10 == 0:
            f.text(x0 + v * k, y0 + 18, f"{v} m", "muted", 11)
    for d in (5.25, 20.25, 35.25, 50.25):
        chosen = d == 20.25
        f.dot(x0 + d * k, y0, "done" if chosen else "path", 5.5 if chosen else 4.5)
        f.text(x0 + d * k, y0 - 16 if not chosen else y0 - 50, f"{d} m", "done" if chosen else "path", 12.5, bold=chosen)
    f.brace(x0 + 5.25 * k, x0 + 20.25 * k, y0 - 30, "15 m", "path", below=False, size=11.5)
    f.text(x0 + 20.4 * k, y0 + 46, "slow wave: 19.58 m to 21.25 m", "warn", 12, bold=True)
    f.text(x0 + 43 * k, y0 - 44, "fast wave: 5.25 m + 15 m · k", "path", 12, bold=True)
    return f


@figure("teq-count")
def _():
    f = Fig(660, 296, "The sine wave and the straight line y equals x over 10, for x from minus 12 to 12 in radians. The line meets the wave seven times: at 0, at about plus and minus 2.85, 7.07 and 8.42. Dashed upright lines at x equals 10 and minus 10 show where the line leaves the range of the sine.")
    ax = Axes(f, (64, 26, 548, 216), (-12, 12), (-1.5, 1.5), grid=(2, 0.5), ticks=(2, 0.5), xname="", yname="", tick_labels=False)
    for v in range(-12, 13, 4):
        ax.label(v, -1.5, _minus(v), "muted", 11, dy=14)
    for v in (-1, 1):
        ax.label(-12, v, _minus(v), "muted", 11, "end", dx=-8)
    for v in (-10, 10):
        ax.seg(v, -1.5, v, 1.5, "warn", 1.3, dash=True)
    ax.plot(math.sin, "ink", 2.3, domain=(-12, 12), samples=600)
    ax.plot(lambda x: x / 10, "path", 2.3, domain=(-12, 12))
    for x in (-8.42, -7.07, -2.85, 0, 2.85, 7.07, 8.42):
        ax.dot(x, x / 10, "done")
    ax.label(2.85, 0.285, "2.85", "done", 11.5, "start", dx=8, dy=10, bold=True)
    ax.label(7.07, 0.707, "7.07", "done", 11.5, "end", dx=-8, dy=-10, bold=True)
    ax.label(8.42, 0.842, "8.42", "done", 11.5, "start", dy=-18, bold=True)
    ax.label(10, -1.5, "x = 10", "warn", 11.5, "end", dx=-6, dy=-10)
    ax.label(-10, 1.5, "x = −10", "warn", 11.5, "start", dx=6, dy=12)
    ax.label(11.6, 1.16, "x/10", "path", 12, "end", dx=-4, dy=-14, bold=True)
    f.text(338, 280, "x in radians", "muted", 12)
    return f


@figure("teq-grover")
def _():
    theta = math.degrees(math.asin(0.25))
    f = Fig(660, 318, "A graph of the chance of success against the number of steps from 0 to 16. A smooth wave between 0 and 1 carries a dot at every whole number of steps. The dots rise from 0.0625 at no steps to 0.961 at three steps, fall to 0.02 at six steps, rise again to nearly 1 at nine steps and fall again. A dashed line marks the chance of a blind guess, one sixteenth.")

    def chance(j):
        return _sin((2 * j + 1) * theta) ** 2

    ax = Axes(f, (72, 28, 540, 222), (0, 16), (0, 1.15), grid=(1, 0.25), ticks=(2, 0.5), xname="", yname="", tick_labels=False)
    for v in range(0, 17, 2):
        ax.label(v, 0, str(v), "muted", 11, dy=14)
    for v in (0.5, 1):
        ax.label(0, v, show(v), "muted", 11, "end", dx=-8)
    ax.seg(0, 0.0625, 16, 0.0625, "warn", 1.4, dash=True)
    ax.plot(chance, "muted", 1.8, domain=(0, 16), samples=500)
    for j in range(17):
        ax.dot(j, chance(j), "done" if j == 3 else "path")
    ax.label(3, chance(3), "3 steps: 0.961", "done", 12, "start", dx=10, dy=-10, bold=True)
    ax.seg(6, 0.07, 6, 0.3, "path", 1.1)
    ax.label(5.9, 0.45, "6 steps:", "path", 12)
    ax.label(5.9, 0.36, "0.020", "path", 12)
    ax.label(16, 0.0625, "a blind guess, 1/16", "warn", 11.5, "end", dx=-6, dy=-9)
    f.text(342, 296, "number of steps j", "muted", 12)
    return f


# -- 6.10 any triangle ----------------------------------------------------------


def _dir(p, q):
    """The direction from p to q in degrees, counter-clockwise from the right, for screen points."""
    return math.degrees(math.atan2(p[1] - q[1], q[0] - p[0]))


def _mark(f, v, p, q, r, label, colour="ink", size=13, off=15, bold=True):
    """An arc at the corner v between the directions to p and to q, the short way round, with a label."""
    a0, a1 = _dir(v, p), _dir(v, q)
    d = (a1 - a0) % 360
    if d > 180:
        a0, d = a1, 360 - d
    f.arc(v[0], v[1], r, a0, a0 + d, colour, 1.4)
    tx, ty = _at(v[0], v[1], r + off, a0 + d / 2)
    f.text(tx, ty, label, colour, size, bold=bold)


def _side(f, p, q, label, colour="ink", off=14, size=13, bold=True):
    """A label next to the middle of the stretch from p to q, off pixels to its left."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    length = math.hypot(dx, dy)
    f.text((p[0] + q[0]) / 2 + off * dy / length, (p[1] + q[1]) / 2 - off * dx / length, label, colour, size, bold=bold)


def _foot(f, p, a, b, size=10, colour="ink"):
    """The right-angle mark at p, the foot on the line from a to b of a perpendicular that rises to the left of a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    length = math.hypot(dx, dy)
    _corner(f, p[0], p[1], dx / length, dy / length, dy / length, -dx / length, size, colour)


def _cross(p, a, q, b):
    """Where the line through p in the direction a meets the line through q in the direction b (degrees, screen points)."""
    ux, uy = math.cos(math.radians(a)), -math.sin(math.radians(a))
    vx, vy = math.cos(math.radians(b)), -math.sin(math.radians(b))
    t = ((q[0] - p[0]) * vy - (q[1] - p[1]) * vx) / (ux * vy - uy * vx)
    return p[0] + t * ux, p[1] + t * uy


def _tower(f, p, name, dx=0, dy=20):
    f.rect(p[0] - 5, p[1] - 5, 10, 10, "ink", "solid-ink", 1)
    f.text(p[0] + dx, p[1] + dy, name, "ink", 13, bold=True)


@figure("tri-towers")
def _():
    f = Fig(660, 364, "Two towers on a level line, tower A on the left and tower B 12.0 kilometres to its right. At each tower a dashed line points north. From tower A the line of sight to the smoke leans 38 degrees to the right of north. From tower B it leans to the left of north, at the azimuth 337 degrees. The two lines of sight meet at the smoke. Inside the triangle the angle at tower A is 52 degrees, the angle at tower B is 67 degrees, and the angle at the smoke is 61 degrees.")
    a, b = (150, 300), (450, 300)
    c = (150 + 25 * 7.7755, 300 - 25 * 9.9522)
    f.line(60, 300, 600, 300, "muted", 1.2)
    for p in (a, b):
        f.line(p[0], p[1], p[0], p[1] - 96, "muted", 1.2, dash=True, arrow=True)
        f.text(p[0], p[1] - 106, "N", "muted", 12)
    f.line(a[0], a[1], c[0], c[1], "path", 2)
    f.line(b[0], b[1], c[0], c[1], "compare", 2)
    f.line(a[0], a[1], b[0], b[1], "ink", 2.2)
    f.arc(a[0], a[1], 74, 52, 90, "muted", 1.3)
    f.text(a[0] + 24, a[1] - 86, "38°", "muted", 12.5)
    f.arc(b[0], b[1], 22, 90, -247, "muted", 1.3)
    f.text(b[0] + 26, b[1] - 30, "337°", "muted", 12.5, "start")
    _mark(f, a, b, c, 40, "52°", "path")
    _mark(f, b, a, c, 40, "67°", "compare")
    _mark(f, c, a, b, 34, "61°", "ink")
    f.dot(c[0], c[1], "warn", 5)
    f.text(c[0] + 12, c[1] - 6, "smoke", "warn", 13, "start", bold=True)
    _tower(f, a, "tower A", -34, 4)
    _tower(f, b, "tower B", 62, 4)
    f.brace(a[0], b[0], 330, "12.0 km", "ink")
    return f


@figure("tri-names")
def _():
    f = Fig(660, 250, "A triangle with the corners A at the lower left, B at the lower right and C at the top. The side a runs from B to C and faces the corner A. The side b runs from A to C and faces the corner B. The side c runs from A to B and faces the corner C. Each side is drawn in the colour of the angle that faces it.")
    a, b, c = (120, 205), (540, 205), (400, 50)
    f.line(b[0], b[1], c[0], c[1], "path", 3)
    f.line(a[0], a[1], c[0], c[1], "compare", 3)
    f.line(a[0], a[1], b[0], b[1], "active", 3)
    _mark(f, a, b, c, 34, "*A*", "path", 15)
    _mark(f, b, a, c, 30, "*B*", "compare", 15)
    _mark(f, c, a, b, 28, "*C*", "active", 15)
    _side(f, b, c, "*a*", "path", -16, 16)
    _side(f, a, c, "*b*", "compare", 16, 16)
    _side(f, a, b, "*c*", "active", -16, 16)
    for p, name, dx, dy in ((a, "A", -14, 8), (b, "B", 14, 8), (c, "C", 0, -14)):
        f.dot(p[0], p[1], "ink", 3.5)
        f.text(p[0] + dx, p[1] + dy, name, "ink", 14, bold=True)
    return f


@figure("tri-height")
def _():
    f = Fig(660, 250, "A triangle with the corners A, B and C, and the height from C down to the side c. The height meets the side at a right angle and cuts the triangle into two right triangles. The left one has the hypotenuse b and the angle A. The right one has the hypotenuse a and the angle B. The height h belongs to both.")
    a, b, c = (90, 205), (470, 205), (330, 50)
    d = (330, 205)
    f.poly([a, d, c], "path", "path", 1, closed=True)
    f.poly([d, b, c], "compare", "compare", 1, closed=True)
    f.poly([a, b, c], "ink", None, 2.2, closed=True)
    f.line(c[0], c[1], d[0], d[1], "warn", 2, dash=True)
    _foot(f, d, a, b)
    _mark(f, a, b, c, 36, "*A*", "path", 15)
    _mark(f, b, a, c, 32, "*B*", "compare", 15)
    _side(f, a, c, "*b*", "ink", 15, 15)
    _side(f, b, c, "*a*", "ink", -15, 15)
    f.text(d[0] + 11, 138, "*h*", "warn", 15, "start", bold=True)
    for p, name, dx, dy in ((a, "A", -14, 8), (b, "B", 14, 8), (c, "C", 0, -14)):
        f.text(p[0] + dx, p[1] + dy, name, "ink", 14, bold=True)
    f.text(520, 110, "*h* = *b* sin *A*", "path", 14, "start", bold=True)
    f.text(520, 140, "*h* = *a* sin *B*", "compare", 14, "start", bold=True)
    return f


@figure("tri-obtuse")
def _():
    f = Fig(660, 240, "Tower A on the left, tower B 12 kilometres to its right, and a smoke far to the right. The angle of the triangle at tower A is 10 degrees, at tower B 165 degrees, and at the smoke 5 degrees. The height from the smoke meets the line of the towers beyond tower B, outside the triangle. Between that line and the side from B to the smoke lies the outside angle of 15 degrees.")
    k = 14
    a = (60, 195)
    b = (60 + 12 * k, 195)
    c = (60 + 35.635 * k * _cos(10), 195 - 35.635 * k * _sin(10))
    d = (c[0], 195)
    f.line(b[0], b[1], d[0] + 30, 195, "muted", 1.3, dash=True)
    f.poly([a, b, c], "ink", "active", 2, closed=True)
    f.line(c[0], c[1], d[0], d[1], "warn", 2, dash=True)
    _corner(f, d[0], d[1], -1, 0, 0, -1)
    f.arc(a[0], a[1], 64, 0, 10, "ink", 1.4)
    f.text(a[0] + 74, a[1] - 24, "10°", "ink", 12.5, bold=True)
    f.arc(b[0], b[1], 20, 15, 180, "ink", 1.4)
    f.text(b[0] - 6, b[1] - 32, "165°", "ink", 12.5, bold=True)
    f.arc(b[0], b[1], 74, 0, 15, "compare", 1.4)
    f.text(b[0] + 94, b[1] - 11, "15°", "compare", 12.5, bold=True)
    f.text(c[0] - 62, c[1] + 4, "5°", "ink", 12.5, bold=True)
    f.dot(c[0], c[1], "warn", 5)
    f.text(c[0], c[1] - 14, "smoke", "warn", 13, bold=True)
    f.text(d[0] + 10, (c[1] + 195) / 2, "*h*", "warn", 15, "start", bold=True)
    _side(f, b, c, "*a*", "ink", -15, 15)
    _tower(f, a, "A", 0, 22)
    _tower(f, b, "B", 0, 22)
    f.text((a[0] + b[0]) / 2, 217, "12 km", "muted", 12)
    return f


@figure("tri-cosine")
def _():
    f = Fig(660, 260, "A triangle with the corner C at the lower left, B at the lower right and A at the top. The angle C lies between the sides a, along the bottom, and b. The height from A meets the side a at a right angle. To the left of its foot lies the piece b cos C, and to the right the piece a minus b cos C. The height itself is b sin C. The side c runs from A to B and is the hypotenuse of the right triangle on the right.")
    c, b, a = (110, 190), (540, 190), (280, 45)
    d = (280, 190)
    f.poly([d, b, a], "path", "path", 1, closed=True)
    f.poly([c, b, a], "ink", None, 2.2, closed=True)
    f.line(a[0], a[1], b[0], b[1], "path", 3)
    f.line(a[0], a[1], d[0], d[1], "warn", 2, dash=True)
    _foot(f, d, c, b)
    _mark(f, c, b, a, 36, "*C*", "ink", 15)
    _side(f, c, a, "*b*", "ink", 15, 15)
    _side(f, a, b, "*c*", "path", 15, 16)
    f.text(d[0] + 10, 125, "*b* sin *C*", "warn", 13.5, "start", bold=True)
    f.brace(c[0], d[0], 200, "*b* cos *C*", "ink")
    f.brace(d[0], b[0], 200, "*a* − *b* cos *C*", "ink")
    for p, name, dx, dy in ((c, "C", -15, 4), (b, "B", 15, 4), (a, "A", 0, -14)):
        f.text(p[0] + dx, p[1] + dy, name, "ink", 14, bold=True)
    return f


@figure("tri-hinge")
def _():
    f = Fig(660, 270, "A hinge with a long stick of the length 8 lying to the right and a short stick of the length 5 that is shown at five angles: 30, 60, 90, 120 and 150 degrees. From the free end of the short stick a dashed line runs to the free end of the long stick. Its length grows with the angle: 4.44, 7, 9.43, 11.36 and 12.58.")
    h = (250, 225)
    k = 30
    far = (h[0] + 8 * k, h[1])
    f.arc(h[0], h[1], 5 * k, 0, 180, "muted", 1.1)
    f.line(h[0], h[1], far[0], far[1], "ink", 3)
    for ang, dist, colour in ((30, "4.44", "path"), (60, "7", "path"), (90, "9.43", "warn"), (120, "11.36", "path"), (150, "12.58", "path")):
        e = _at(h[0], h[1], 5 * k, ang)
        f.line(h[0], h[1], e[0], e[1], "ink", 2)
        f.line(e[0], e[1], far[0], far[1], colour, 1.5, dash=True)
        f.dot(e[0], e[1], colour, 4)
        lx, ly = _at(h[0], h[1], 5 * k + 14, ang + (7 if ang > 90 else 0))
        f.text(lx, ly - 6, f"{ang}°: {dist}", colour, 12.5, "start" if ang < 90 else ("middle" if ang == 90 else "end"), bold=True)
    f.dot(h[0], h[1], "ink", 5)
    f.dot(far[0], far[1], "ink", 4)
    f.text(h[0], h[1] + 20, "hinge", "muted", 12)
    f.text((h[0] + far[0]) / 2 + 40, h[1] + 20, "the long stick, 8", "muted", 12)
    f.text(h[0] - 96, h[1] + 20, "the short stick, 5", "muted", 12)
    return f


@figure("tri-swing")
def _():
    f = Fig(660, 300, "Four small drawings of the same angle of 30 degrees at A, with C marked on the upper arm at the distance 10. A circle round C stands for the side a. With a equal to 4 the circle stays above the lower arm. With a equal to 5 it touches the arm at one point. With a equal to 6 it cuts the arm at two points. With a equal to 12 it cuts the arm at one point to the right, and the second crossing lies to the left of A, behind the corner.")
    k, base = 8, 150
    for ax, side, word in ((34, 4, "none"), (180, 5, "one"), (326, 6, "two"), (486, 12, "one")):
        c = (ax + 80 * _cos(30), base - 80 * _sin(30))
        reach = 172 if side == 12 else 122
        if side == 12:
            f.line(ax - 34, base, ax, base, "muted", 1.2, dash=True)
        f.line(ax, base, ax + reach, base, "ink", 1.8)
        f.line(ax, base, ax + 96 * _cos(30), base - 96 * _sin(30), "ink", 1.8)
        r = side * k
        f.arc(c[0], c[1], r, 180, 360, "compare", 1.3)
        if side == 4:
            f.line(c[0], c[1], c[0], base, "warn", 1.4, dash=True)
            f.text(c[0], base + 14, "*h* = 5", "warn", 11.5)
            f.line(c[0], c[1], c[0] + r * _cos(-60), c[1] - r * _sin(-60), "path", 1.8)
        else:
            reachx = math.sqrt(max(r * r - 40 * 40, 0))
            for sign in ((0,) if side == 5 else (1, -1)):
                bx = c[0] + sign * reachx
                inside = bx > ax
                f.line(c[0], c[1], bx, base, "path" if inside else "muted", 1.8, dash=not inside)
                (f.dot if inside else f.hollow)(bx, base, "path" if inside else "warn", 4)
        f.dot(c[0], c[1], "ink", 3.5)
        f.text(c[0] - 2, c[1] - 12, "C", "ink", 12.5, bold=True)
        f.text(ax - (2 if side == 12 else 9), base + (17 if side == 12 else 4), "A", "ink", 12.5, bold=True)
        f.arc(ax, base, 26, 0, 30, "ink", 1.2)
        if side == 4:
            f.text(ax + 38, base - 8, "30°", "ink", 10.5)
        f.text(ax + (78 if side == 12 else 62), 262, f"*a* = {side}", "compare", 13.5, bold=True)
        f.text(ax + (78 if side == 12 else 62), 282, word, "ink", 13, bold=True)
    return f


@figure("tri-thin")
def _():
    f = Fig(660, 300, "The two towers and both smokes on one map. Each line of sight is drawn as a narrow wedge, half a degree to either side. For the near smoke the wedges cross at 61 degrees, and the patch that they share is a small dot. For the far smoke the wedges cross at 5 degrees, and the patch that they share is a thin sliver about 12 kilometres long.")
    k = 13.5
    a = (40, 262)
    b = (40 + 12 * k, 262)
    f.line(20, 262, 640, 262, "muted", 1.1)
    for da, db, label, lx, ly in ((52, 113, "crossing at 61°: a small patch", 22, -134), (10, 15, "crossing at 5°: a sliver 12 km long", -190, -56)):
        mid = _cross(a, da, b, db)
        reach = 36 if da == 52 else 108
        for p, ang, colour in ((a, da, "path"), (b, db, "compare")):
            for e in (-0.5, 0.5):
                end = _cross(p, ang + e, (mid[0] + reach * math.cos(math.radians(ang)), mid[1] - reach * math.sin(math.radians(ang))), ang + 90)
                f.line(p[0], p[1], end[0], end[1], colour, 1)
        patch = [_cross(a, da + ea, b, db + eb) for ea, eb in ((-0.5, -0.5), (-0.5, 0.5), (0.5, 0.5), (0.5, -0.5))]
        f.poly(patch, "warn", "solid-warn", 1.2, closed=True)
        if da == 52:
            _ring(f, mid[0], mid[1])
        f.text(mid[0] + lx, mid[1] + ly + 130, label, "warn", 12.5, "start", bold=True)
    _tower(f, a, "A", 0, 22)
    _tower(f, b, "B", 0, 22)
    return f


@figure("tri-coords")
def _():
    f = Fig(660, 290, "A pair of axes with the corner C of a triangle at the origin and the corner B on the positive x-axis at the distance a. The corner A lies up and to the left, at the distance b from the origin, in the direction of the obtuse angle C. A dashed line drops from A to the x-axis. It meets the axis to the left of the origin, at b cos C, which is negative here, and its length is b sin C.")
    o = (320, 225)
    b = (530, 225)
    a = _at(o[0], o[1], 170, 125)
    f.line(110, 225, 610, 225, "muted", 1.2, arrow=True)
    f.line(o[0], 265, o[0], 30, "muted", 1.2, arrow=True)
    f.text(618, 229, "*x*", "muted", 13, "start")
    f.text(o[0] + 10, 32, "*y*", "muted", 13, "start")
    f.poly([o, b, a], "ink", "active", 2.2, closed=True)
    f.line(a[0], a[1], b[0], b[1], "path", 3)
    f.line(a[0], a[1], a[0], 225, "warn", 1.6, dash=True)
    f.arc(o[0], o[1], 30, 0, 125, "ink", 1.4)
    f.text(o[0] + 22, o[1] - 40, "*C*", "ink", 15, bold=True)
    _side(f, o, a, "*b*", "ink", -14, 15)
    _side(f, a, b, "*c*", "path", 15, 16)
    f.text((o[0] + b[0]) / 2, 243, "*a*", "ink", 15, bold=True)
    f.text(a[0] - 8, 160, "*b* sin *C*", "warn", 13, "end", bold=True)
    f.brace(a[0], o[0], 235, "*b* cos *C*", "warn")
    f.dot(a[0], a[1], "ink", 4)
    f.text(a[0], a[1] - 14, "A (*b* cos *C*, *b* sin *C*)", "ink", 13, bold=True)
    f.text(b[0] + 6, 243, "B (*a*, 0)", "ink", 13, bold=True)
    f.text(o[0] + 8, 243, "C", "ink", 13, "start", bold=True)
    return f


@figure("tri-tunnel")
def _():
    f = Fig(660, 300, "A long hill seen from above. One mouth of the planned tunnel is at its left end and the other at its right end, and the tunnel runs through the hill between them as a dashed line. Below the hill, on open ground, is the place P. From P one line of sight runs 480 metres to the first mouth and another 650 metres to the second mouth. The angle between them is 73 degrees.")
    p = (290, 262)
    m1 = _at(p[0], p[1], 0.42 * 480, 127)
    m2 = _at(p[0], p[1], 0.42 * 650, 54)
    mid = ((m1[0] + m2[0]) / 2, (m1[1] + m2[1]) / 2)
    tilt = _dir(m1, m2)
    hill = []
    for i in range(48):
        t = math.radians(i * 7.5)
        u, v = 146 * math.cos(t), 44 * math.sin(t) * (1 + 0.18 * math.sin(3 * t))
        hill.append((mid[0] + u * _cos(tilt) + v * _sin(tilt), mid[1] - u * _sin(tilt) + v * _cos(tilt)))
    f.poly(hill, "muted", "muted", 1.2, closed=True)
    f.text(mid[0] + 20, mid[1] - 22, "hill", "muted", 13, bold=True)
    f.line(m1[0], m1[1], m2[0], m2[1], "path", 2.4, dash=True)
    f.text(mid[0] - 10, mid[1] + 18, "tunnel", "path", 13, bold=True)
    f.line(p[0], p[1], m1[0], m1[1], "ink", 1.8)
    f.line(p[0], p[1], m2[0], m2[1], "ink", 1.8)
    _mark(f, p, m1, m2, 34, "73°", "ink")
    _side(f, p, m1, "480 m", "ink", 26, 13)
    _side(f, p, m2, "650 m", "ink", -28, 13)
    f.dot(p[0], p[1], "ink", 4.5)
    f.text(p[0], p[1] + 18, "P", "ink", 14, bold=True)
    for m, name, anchor, dx in ((m1, "first mouth", "end", -10), (m2, "second mouth", "start", 10)):
        f.dot(m[0], m[1], "path", 5)
        f.text(m[0] + dx, m[1] + 5, name, "path", 13, anchor, bold=True)
    return f


@figure("tri-lightning")
def _():
    f = Fig(660, 310, "You on the left and your friend 4.0 kilometres to the right, on a level line. A dashed half circle of the radius 2.74 kilometres is drawn round you. From your friend a line of sight rises to the upper left, 35 degrees above the line towards you. It cuts the half circle at two points. The near one is 1.78 kilometres from your friend, and the far one is 4.77 kilometres from your friend.")
    k = 62
    y, fr = (190, 268), (190 + 4.0 * k, 268)
    near = _at(fr[0], fr[1], 1.7787 * k, 145)
    far = _at(fr[0], fr[1], 4.7745 * k, 145)
    end = _at(fr[0], fr[1], 5.2 * k, 145)
    f.line(120, 268, 520, 268, "muted", 1.1)
    f.arc(y[0], y[1], 2.74 * k, 0, 180, "compare", 1.5)
    f.line(fr[0], fr[1], end[0], end[1], "path", 2)
    for pt in (near, far):
        f.line(y[0], y[1], pt[0], pt[1], "compare", 1.3, dash=True)
        f.dot(pt[0], pt[1], "warn", 5)
    f.arc(fr[0], fr[1], 46, 145, 180, "path", 1.4)
    f.text(fr[0] - 62, fr[1] - 16, "35°", "path", 13, bold=True)
    f.text(near[0] + 12, near[1] - 12, "1.78 km from your friend", "warn", 12.5, "start", bold=True)
    f.text(far[0] + 16, far[1] - 4, "4.77 km from your friend", "warn", 12.5, "start", bold=True)
    f.text(y[0] + 62, y[1] - 62, "2.74 km", "compare", 12.5, bold=True)
    f.dot(y[0], y[1], "ink", 5)
    f.dot(fr[0], fr[1], "ink", 5)
    f.text(y[0], y[1] + 20, "you", "ink", 13, bold=True)
    f.text(fr[0], fr[1] + 20, "your friend", "ink", 13, bold=True)
    f.text((y[0] + fr[0]) / 2, 286, "4.0 km", "muted", 12.5)
    f.text(fr[0] + 60, fr[1] - 150, "north is up", "muted", 12)
    return f


@figure("tri-arm")
def _():
    f = Fig(660, 330, "A robot arm seen from above, with its shoulder at the centre of a half ring. The inner edge of the ring is 0.10 metres from the shoulder and the outer edge 0.90 metres. A cup stands 0.25 metres from the shoulder. The arm is drawn in two poses that both reach the cup: in one the elbow lies up and to the left, in the other it lies to the right. The two poses are mirror images across the line from the shoulder to the cup.")
    k = 270
    s = (330, 300)
    cup = (s[0] + 0.15 * k, s[1] - 0.20 * k)
    f.arc(s[0], s[1], 0.90 * k, 0, 180, "muted", 1.2)
    f.arc(s[0], s[1], 0.10 * k, 0, 180, "muted", 1.2)
    f.line(s[0] - 0.90 * k - 14, s[1], s[0] + 0.90 * k + 14, s[1], "muted", 1.1)
    f.text(s[0] - 0.90 * k + 6, s[1] - 40, "0.90 m", "muted", 12, "start")
    f.text(s[0] - 36, s[1] - 12, "0.10 m", "muted", 11, "end")
    far = _at(s[0], s[1], 170, 53.13)
    f.line(s[0], s[1], far[0], far[1], "muted", 1.2, dash=True)
    for ang, colour in ((105.54, "path"), (0.72, "compare")):
        e = _at(s[0], s[1], 0.50 * k, ang)
        f.line(s[0], s[1], e[0], e[1], colour, 4)
        f.line(e[0], e[1], cup[0], cup[1], colour, 4)
        f.dot(e[0], e[1], colour, 6)
    e1 = _at(s[0], s[1], 0.50 * k, 105.54)
    e2 = _at(s[0], s[1], 0.50 * k, 0.72)
    f.arc(s[0], s[1], 40, 53.13, 105.54, "path", 1.6)
    f.arc(s[0], s[1], 46, 0.72, 53.13, "compare", 1.6)
    f.text(e1[0] - 12, e1[1] - 6, "elbow", "path", 13, "end", bold=True)
    f.text(e2[0] + 10, e2[1] - 12, "elbow, second pose", "compare", 13, "start", bold=True)
    f.dot(cup[0], cup[1], "warn", 6)
    f.text(cup[0] + 12, cup[1] - 10, "cup", "warn", 13, "start", bold=True)
    f.dot(s[0], s[1], "ink", 6)
    f.text(s[0], s[1] + 20, "shoulder", "ink", 13, bold=True)
    return f


@figure("tri-summit")
def _():
    f = Fig(660, 260, "A level plain with the points P and Q, 500 metres apart, and a hill to the right. From P a line of sight rises at 21 degrees to the top of the hill. From Q, which is nearer, a line of sight rises at 35 degrees to the same top. At the top the two lines meet at an angle of 14 degrees. A dashed height drops from the top to the level of the plain.")
    k, level = 0.32, 215
    p = (60, level)
    q = (60 + 500 * k, level)
    top = (q[0] + 606.7 * k, level - 424.8 * k)
    f.poly([(q[0] + 40, level), (q[0] + 95, level - 46), (top[0] - 46, top[1] + 34), top, (top[0] + 52, top[1] + 50), (top[0] + 130, level - 40), (top[0] + 190, level)], "muted", "muted", 1.2, closed=True)
    f.line(30, level, 640, level, "muted", 1.3)
    f.line(top[0], top[1], top[0], level, "warn", 1.8, dash=True)
    _corner(f, top[0], level, -1, 0, 0, -1)
    f.line(p[0], p[1], top[0], top[1], "compare", 2)
    f.line(q[0], q[1], top[0], top[1], "path", 2)
    f.arc(p[0], p[1], 60, 0, 21, "compare", 1.4)
    f.text(p[0] + 78, level - 13, "21°", "compare", 13, bold=True)
    f.arc(q[0], q[1], 44, 0, 35, "path", 1.4)
    f.text(q[0] + 60, level - 15, "35°", "path", 13, bold=True)
    f.text(top[0] - 58, top[1] + 30, "14°", "ink", 12.5, bold=True)
    f.text(top[0] + 10, (top[1] + level) / 2, "*h*", "warn", 15, "start", bold=True)
    f.text(top[0], top[1] - 12, "top", "ink", 13, bold=True)
    for pt, name in ((p, "P"), (q, "Q")):
        f.dot(pt[0], pt[1], "ink", 4.5)
        f.text(pt[0], pt[1] - 14, name, "ink", 14, bold=True)
    f.brace(p[0], q[0], level + 8, "500 m", "ink")
    return f


@figure("tri-course")
def _():
    f = Fig(660, 210, "A straight planned course of 400 kilometres from A on the left to B on the right. The flown course leaves A at an angle of 10 degrees above the planned one and ends after 150 kilometres at the point P. A dashed line continues the flown course beyond P. From P a new line runs down to B. The turn is the angle between the dashed line and the new line.")
    k = 1.35
    a = (50, 160)
    b = (50 + 400 * k, 160)
    p = _at(a[0], a[1], 150 * k, 10)
    on = _at(p[0], p[1], 150, 10)
    f.line(a[0], a[1], b[0], b[1], "muted", 2)
    f.line(a[0], a[1], p[0], p[1], "ink", 2.4, arrow=True)
    f.line(p[0], p[1], on[0], on[1], "muted", 1.3, dash=True)
    f.line(p[0], p[1], b[0], b[1], "path", 2.4, arrow=True)
    f.arc(a[0], a[1], 90, 0, 10, "ink", 1.4)
    f.text(a[0] + 110, a[1] - 9, "10°", "ink", 12.5, bold=True)
    f.arc(p[0], p[1], 70, _dir(p, b), 10, "warn", 1.5)
    f.text(p[0] + 104, p[1] - 3, "the turn", "warn", 12.5, bold=True)
    _side(f, a, p, "150 km", "ink", 13, 12.5)
    _side(f, p, b, "?", "path", 14, 15)
    f.text((a[0] + b[0]) / 2, 178, "planned: 400 km", "muted", 12.5)
    for pt, name, dy in ((a, "A", 18), (b, "B", 18), (p, "P", -12)):
        f.dot(pt[0], pt[1], "ink", 4.5)
        f.text(pt[0], pt[1] + dy, name, "ink", 14, bold=True)
    return f


@figure("tri-phone")
def _():
    f = Fig(660, 340, "Two masts on a level line, 5.0 kilometres apart. A dashed circle of the radius 3.2 kilometres is drawn round the first mast and a dashed circle of the radius 4.1 kilometres round the second. The circles cross at two points, one above the line of the masts and one below it, mirror images of each other. A third mast stands above the upper point, 1.4 kilometres from it.")
    k = 36
    m1, m2 = (200, 172), (200 + 5 * k, 172)
    up = (m1[0] + 1.843 * k, m1[1] - 2.616 * k)
    low = (m1[0] + 1.843 * k, m1[1] + 2.616 * k)
    m3 = (m1[0] + 2.0 * k, m1[1] - 4.0 * k)
    f.line(60, 172, 600, 172, "muted", 1.1)
    f.circle(m1[0], m1[1], 3.2 * k, "path", None, 1.4, dash=True)
    f.circle(m2[0], m2[1], 4.1 * k, "compare", None, 1.4, dash=True)
    f.line(m1[0], m1[1], up[0], up[1], "path", 1.6)
    f.line(m2[0], m2[1], up[0], up[1], "compare", 1.6)
    f.line(m3[0], m3[1], up[0], up[1], "ink", 1.3, dash=True)
    _side(f, m1, up, "3.2 km", "path", 22, 12.5)
    _side(f, m2, up, "4.1 km", "compare", -24, 12.5)
    f.text(m3[0] - 10, (m3[1] + up[1]) / 2, "1.4 km", "ink", 12, "end")
    f.dot(up[0], up[1], "warn", 5.5)
    f.hollow(low[0], low[1], "warn", 5.5)
    f.text(low[0] + 12, low[1] + 4, "the mirror image", "warn", 12.5, "start", bold=True)
    _tower(f, m1, "first mast", -46, 18)
    _tower(f, m2, "second mast", 54, 18)
    _tower(f, m3, "third mast", -50, 4)
    return f


@figure("tri-wind")
def _():
    f = Fig(660, 310, "A thin triangle that stands upright. From the start O at the bottom a long arrow of 180 kilometres points up and a little to the left: the move through the air. From its tip a short arrow of 40 kilometres points up and to the right, towards the azimuth 60 degrees: the move with the wind. It ends at Q, straight above O. A dashed arrow from O to Q is the track due north. The angle at Q is 60 degrees. The angle at O, between north and the nose, is asked for.")
    k = 1.15
    o = (300, 285)
    q = (300, 285 - 196.64 * k)
    p = _at(o[0], o[1], 180 * k, 101.096)
    f.line(o[0], o[1], q[0], q[1], "ink", 1.6, dash=True, arrow=True)
    f.line(o[0], o[1], p[0], p[1], "path", 2.6, arrow=True)
    f.line(p[0], p[1], q[0], q[1], "compare", 2.6, arrow=True)
    f.arc(o[0], o[1], 96, 90, 101.096, "warn", 1.5)
    f.text(o[0] - 12, o[1] - 110, "?", "warn", 15, bold=True)
    f.arc(q[0], q[1], 22, 210, 270, "ink", 1.4)
    f.text(q[0] - 22, q[1] + 36, "60°", "ink", 12.5, bold=True)
    f.text(p[0] - 14, (o[1] + p[1]) / 2, "180 km through the air,", "path", 12.5, "end", bold=True)
    f.text(p[0] - 14, (o[1] + p[1]) / 2 + 17, "where the nose points", "path", 12.5, "end", bold=True)
    f.text(p[0] - 10, p[1] - 14, "40 km with the wind", "compare", 12.5, "end", bold=True)
    f.text(o[0] + 12, (o[1] + q[1]) / 2, "the track, due north", "ink", 12.5, "start")
    f.dot(o[0], o[1], "ink", 4.5)
    f.text(o[0], o[1] + 18, "O", "ink", 14, bold=True)
    f.text(p[0] - 12, p[1] + 4, "P", "ink", 14, bold=True)
    f.text(q[0] + 12, q[1] - 2, "Q", "ink", 14, bold=True)
    w = (500, 200)
    tip = _at(w[0], w[1], 70, 30)
    f.line(w[0], w[1], tip[0], tip[1], "compare", 2, arrow=True)
    f.line(w[0], w[1], w[0], w[1] - 60, "muted", 1.2, dash=True, arrow=True)
    f.text(w[0], w[1] - 70, "N", "muted", 12)
    f.arc(w[0], w[1], 34, 30, 90, "muted", 1.2)
    f.text(w[0] + 26, w[1] - 42, "60°", "muted", 12)
    f.text(w[0] + 36, w[1] + 18, "the wind, 40 km/h", "compare", 12.5, bold=True)
    return f


@figure("tri-stereo")
def _():
    f = Fig(660, 200, "Two cameras one above the other on the left, 12 centimetres apart, and an object far to the right. A line of sight runs from each camera to the object. The two lines meet at the object under a small angle. At each camera the angle between the line that joins the cameras and the line of sight is a little less than 90 degrees.")
    c1, c2, obj = (110, 60), (110, 140), (570, 100)
    f.line(c1[0], c1[1], c2[0], c2[1], "ink", 2.4)
    f.line(c1[0], c1[1], obj[0], obj[1], "path", 1.8)
    f.line(c2[0], c2[1], obj[0], obj[1], "compare", 1.8)
    _mark(f, c1, c2, obj, 24, "", "path")
    _mark(f, c2, c1, obj, 24, "", "compare")
    f.text(c1[0] + 34, c1[1] + 25, "86.57°", "path", 12, "start", bold=True)
    f.text(c2[0] + 34, c2[1] - 25, "86.57°", "compare", 12, "start", bold=True)
    _mark(f, obj, c1, c2, 90, "6.86°", "warn", 12.5, 26)
    for c in (c1, c2):
        f.rect(c[0] - 16, c[1] - 9, 16, 18, "ink", "solid-ink", 1, r=3)
    f.text(c1[0] - 26, 100, "12 cm", "ink", 12.5, "end", bold=True)
    f.text(c1[0] - 8, c1[1] - 20, "camera", "muted", 12)
    f.text(c2[0] - 8, c2[1] + 22, "camera", "muted", 12)
    f.dot(obj[0], obj[1], "warn", 6)
    f.text(obj[0] + 12, obj[1] + 4, "object", "warn", 13, "start", bold=True)
    return f


@figure("tri-circle")
def _():
    f = Fig(660, 310, "A triangle with the corners A at the top, B at the lower left and C at the lower right, and the circle through all three corners. From the centre O dashed lines run to the three corners. They cut the triangle into three smaller triangles, each with two equal sides. The equal angles are marked x next to the side from A to B, y next to the side from B to C, and z next to the side from C to A. The angle at O between the lines to B and to C is marked as twice the angle A. A further dashed line drops from O at a right angle onto the middle of the side from B to C.")
    o, r = (330, 160), 122
    a, b, c = _at(o[0], o[1], r, 100), _at(o[0], o[1], r, 215), _at(o[0], o[1], r, 325)
    f.circle(o[0], o[1], r, "muted", None, 1.3)
    f.poly([a, b, c], "ink", "active", 2.2, closed=True)
    for p in (a, b, c):
        f.line(o[0], o[1], p[0], p[1], "path", 1.5, dash=True)
    mid = ((b[0] + c[0]) / 2, b[1])
    f.line(o[0], o[1], mid[0], mid[1], "warn", 1.5, dash=True)
    _foot(f, mid, b, c, 9)
    f.arc(o[0], o[1], 22, 215, 325, "warn", 1.5)
    f.text(o[0] + 34, o[1] + 8, "2*A*", "warn", 13.5, "start", bold=True)
    for v, p, q, name in ((a, b, o, "*x*"), (b, a, o, "*x*"), (b, o, c, "*y*"), (c, o, b, "*y*"), (c, a, o, "*z*"), (a, o, c, "*z*")):
        m = (_dir(v, p) + ((_dir(v, q) - _dir(v, p) + 180) % 360 - 180) / 2)
        tx, ty = _at(v[0], v[1], 40, m)
        f.text(tx, ty + 1, name, "path", 13.5, bold=True)
    f.text(mid[0] + 60, mid[1] + 16, "*a*", "ink", 15, bold=True)
    f.dot(o[0], o[1], "ink", 4)
    f.text(o[0] - 12, o[1] - 6, "O", "ink", 13, bold=True)
    for p, name, dx, dy in ((a, "A", -6, -14), (b, "B", -14, 10), (c, "C", 14, 10)):
        f.text(p[0] + dx, p[1] + dy, name, "ink", 14, bold=True)
    _side(f, o, a, "*R*", "path", 12, 13)
    return f


@figure("tri-forward")
def _():
    f = Fig(660, 300, "Four devices. A is on the left, B and C are near each other in the middle, B above C, and the landmark L is far to the right. The triangle of A, B and C has the angles 50 degrees at A, 70 degrees at B and 60 degrees at C. The triangle of B, C and L has the angles 80 degrees at B, 75 degrees at C and 25 degrees at L. A dashed line runs from A to L. The angle at A between the lines to C and to L, 29.82 degrees, is what A wants to know.")
    k = 150
    c = (222, 240)
    b = (222, 240 - k)
    a = (c[0] - 1.0623 * k, c[1] - 0.6134 * k)
    ell = (c[0] + 2.2509 * k, c[1] - 0.6031 * k)
    f.poly([a, b, c], "path", "path", 1.8, closed=True)
    f.poly([b, c, ell], "compare", "compare", 1.8, closed=True)
    f.line(a[0], a[1], ell[0], ell[1], "warn", 1.8, dash=True)
    _mark(f, a, b, c, 46, "", "path")
    f.text(a[0] + 66, a[1] - 11, "50°", "path", 12.5, bold=True)
    _mark(f, b, a, c, 26, "70°", "path", 12.5, 17)
    _mark(f, c, a, b, 26, "60°", "path", 12.5, 17)
    _mark(f, b, c, ell, 30, "80°", "compare", 12.5, 17)
    _mark(f, c, b, ell, 30, "75°", "compare", 12.5, 17)
    _mark(f, ell, b, c, 70, "", "compare")
    f.text(ell[0] - 44, ell[1] - 26, "25°", "compare", 12.5, bold=True)
    _mark(f, a, c, ell, 96, "29.82°", "warn", 12.5, 26)
    for p, name, dx, dy in ((a, "A", -14, 4), (b, "B", 0, -13), (c, "C", 0, 18), (ell, "L", 14, 4)):
        f.dot(p[0], p[1], "ink", 4.5)
        f.text(p[0] + dx, p[1] + dy, name, "ink", 14, bold=True)
    f.text(ell[0] + 4, ell[1] + 22, "landmark", "muted", 12)
    return f


# -- 6.11 adding waves --------------------------------------------------------


def _vec(f, p, q, colour="ink", width=2.4, dash=False):
    """An arrow from the screen point p to the screen point q."""
    f.line(p[0], p[1], q[0], q[1], colour, width, dash=dash, arrow=True)


def _plain(fig, box, xr, yr):
    """Axes without grid, ticks or names."""
    return Axes(fig, box, xr, yr, grid=0, ticks=0, xname="", yname="", tick_labels=False)


@figure("wav-headphone")
def _():
    f = Fig(660, 300, "Two panels, each with three curves over two periods. Left, at 100 hertz: the noise wave, a copy turned upside down that comes 3.6 degrees late and looks like an exact mirror image, and their sum, which is an almost flat line. Right, at 2000 hertz: the upside-down copy comes 72 degrees late, and the sum is a wave a little taller than the noise.")
    for x0, late, title in ((36, 3.6, "100 Hz: the copy is 3.6° late"), (356, 72, "2000 Hz: the copy is 72° late")):
        ax = _plain(f, (x0, 44, 262, 190), (0, 720), (-1.5, 1.5))
        ax.plot(_sin, "path", 1.8, domain=(0, 720))
        ax.plot(lambda x, late=late: -_sin(x - late), "done", 1.8, domain=(0, 720), dash=True)
        ax.plot(lambda x, late=late: _sin(x) - _sin(x - late), "warn", 2.8, domain=(0, 720))
        f.text(x0 + 131, 22, title, "ink", 13, bold=True)
    for x, colour, label in ((150, "path", "the noise"), (290, "done", "the late copy, upside down"), (510, "warn", "their sum")):
        f.line(x - 34, 276, x - 8, 276, colour, 2.4, dash=colour == "done")
        f.text(x, 276, label, colour, 12.5, "start", bold=True)
    return f


@figure("wav-pointwise")
def _():
    f = Fig(660, 310, "The graphs of sine x and cosine x from 0 to 360 degrees, both between minus 1 and 1, and a taller third curve, their sum. The sum is marked with dots every 45 degrees: 1, 1.414, 1, 0, minus 1, minus 1.414, minus 1, 0 and 1. Its highest point is at 45 degrees.")
    ax = Axes(f, (72, 26, 540, 230), (0, 360), (-1.7, 1.7), grid=(45, 0.5), ticks=(45, 1), xname="", yname="", tick_labels=False)
    _degree_ticks(ax, range(0, 361, 45), -1.7, (-1, 1), 0)
    ax.plot(_sin, "path", 1.8, domain=(0, 360))
    ax.plot(_cos, "done", 1.8, domain=(0, 360))
    ax.plot(lambda x: _sin(x) + _cos(x), "warn", 2.8, domain=(0, 360))
    for x in range(0, 361, 45):
        ax.dot(x, _sin(x) + _cos(x), "warn")
    ax.label(45, 1.414, "1.414 at 45°", "warn", 12.5, "start", dx=10, dy=-6, bold=True)
    ax.label(100, 0.985, "sin x", "path", 12.5, "start", dx=12, dy=14, bold=True)
    ax.label(336, 0.914, "cos x", "done", 12.5, "end", dx=-10, dy=-4, bold=True)
    ax.label(222, -1.41, "the sum", "warn", 12.5, "start", dx=14, dy=10, bold=True)
    return f


@figure("wav-arrows")
def _():
    f = Fig(660, 300, "Two drawings of the same bent chain of two arrows of equal length, at the angles x equal to 20 degrees and 70 degrees. The first arrow starts at the centre. The second starts at its tip and stands at a right angle to it. A third arrow runs from the centre straight to the far tip, 45 degrees ahead of the first arrow. A dashed line shows the height of the far tip above the level line. Between the two drawings the whole chain has turned by 50 degrees and kept its shape.")
    u = 100
    for cx, x in ((170, 20), (490, 70)):
        o = (cx, 246)
        f.line(cx - 150, 246, cx + 150, 246, "muted", 1.2)
        t1 = _at(o[0], o[1], u, x)
        t2 = _at(t1[0], t1[1], u, x + 90)
        side = 1 if x < 45 else -1
        mx = cx + side * 128
        f.line(t2[0], t2[1], mx, t2[1], "muted", 1.3, dash=True)
        f.line(mx, 246, mx, t2[1], "ink", 1.4, arrow=True)
        f.line(mx, t2[1], mx, 246, "ink", 1.4, arrow=True)
        _vec(f, o, t1, "path")
        _vec(f, t1, t2, "done")
        _vec(f, o, t2, "warn", 2.8)
        ux, uy = math.cos(math.radians(x)), -math.sin(math.radians(x))
        _corner(f, t1[0], t1[1], -ux, -uy, uy, -ux, 10, "ink")
        f.arc(o[0], o[1], 30, x, x + 45, "warn", 1.4)
        lx, ly = _at(o[0], o[1], 46, x + 22)
        f.text(lx, ly, "45°", "warn", 12, bold=True)
        f.arc(o[0], o[1], 54, 0, x, "path", 1.4)
        lx, ly = _at(o[0], o[1], 68, x / 2)
        f.text(lx, ly, "x", "path", 13, bold=True)
        f.dot(o[0], o[1], "ink", 3.5)
        f.text(cx, 24, f"x = {x}°", "ink", 14, bold=True)
        f.text((t2[0] + mx) / 2, t2[1] - 11, "sin x + cos x", "ink", 12)
    for x, colour, label in ((150, "path", "the arrow of sin x"), (310, "done", "the arrow of cos x"), (470, "warn", "the arrow of the sum")):
        f.line(x - 34, 282, x - 8, 282, colour, 2.6)
        f.text(x, 282, label, colour, 12.5, "start", bold=True)
    return f


@figure("wav-recipe")
def _():
    f = Fig(660, 300, "A right triangle of arrows on a pair of axes. The first arrow runs 3 units to the right from the origin. The second runs 4 units straight up from its tip and ends at the point 3, 4. The closing arrow from the origin to that point has the length 5 and rises at 53.13 degrees. Beside the triangle: R is the root of a squared plus b squared, and phi is the direction of the point a, b.")
    o, u = (150, 250), 44
    f.line(110, 250, 400, 250, "muted", 1.2, arrow=True)
    f.line(150, 280, 150, 40, "muted", 1.2, arrow=True)
    a, b = (o[0] + 3 * u, o[1]), (o[0] + 3 * u, o[1] - 4 * u)
    _vec(f, o, a, "path")
    _vec(f, a, b, "done")
    _vec(f, o, b, "warn", 2.8)
    _corner(f, a[0], a[1], -1, 0, 0, -1, 11, "ink")
    f.arc(o[0], o[1], 40, 0, 53.13, "warn", 1.4)
    f.text(o[0] + 62, o[1] - 22, "φ = 53.13°", "warn", 12.5, "start", bold=True)
    f.text((o[0] + a[0]) / 2, o[1] + 18, "a = 3", "path", 13, bold=True)
    f.text(a[0] + 12, (a[1] + b[1]) / 2, "b = 4", "done", 13, "start", bold=True)
    f.text((o[0] + b[0]) / 2 - 14, (o[1] + b[1]) / 2 - 12, "R = 5", "warn", 13, "end", bold=True)
    f.dot(b[0], b[1], "ink", 4)
    f.text(b[0] + 10, b[1] - 12, "(3, 4)", "ink", 13, "start", bold=True)
    f.text(440, 110, "R = √(a² + b²)", "ink", 14, "start", bold=True)
    f.text(440, 140, "φ = the direction of (a, b)", "ink", 14, "start", bold=True)
    f.text(440, 186, "3 sin x + 4 cos x", "muted", 13, "start")
    f.text(440, 210, "= 5 sin(x + 53.13°)", "muted", 13, "start")
    return f


@figure("wav-quadrants")
def _():
    f = Fig(660, 340, "A pair of axes with four arrows of length 5 from the origin to the points 3, 4 and minus 3, 4 and minus 3, minus 4 and 3, minus 4. Their directions are 53.13 degrees, 126.87 degrees, minus 126.87 degrees and minus 53.13 degrees. A dashed line through the origin joins the points minus 3, 4 and 3, minus 4, which lie opposite each other.")
    o, u = (330, 170), 30
    f.line(120, 170, 540, 170, "muted", 1.2, arrow=True)
    f.line(330, 325, 330, 15, "muted", 1.2, arrow=True)
    f.line(o[0] - 3 * u, o[1] - 4 * u, o[0] + 3 * u, o[1] + 4 * u, "muted", 1.3, dash=True)
    for (a, b), colour, label, anchor in (((3, 4), "path", "(3, 4): 53.13°", "start"), ((-3, 4), "compare", "(−3, 4): 126.87°", "end"), ((-3, -4), "done", "(−3, −4): −126.87°", "end"), ((3, -4), "warn", "(3, −4): −53.13°", "start")):
        p = (o[0] + a * u, o[1] - b * u)
        _vec(f, o, p, colour)
        f.dot(p[0], p[1], colour, 4)
        f.text(p[0] + (10 if a > 0 else -10), p[1] + (-12 if b > 0 else 14), label, colour, 13, anchor, bold=True)
    f.arc(o[0], o[1], 34, 0, 126.87, "compare", 1.3)
    f.arc(o[0], o[1], 48, 0, -53.13, "warn", 1.3)
    f.text(548, 186, "sine part a", "muted", 12, "end")
    f.text(338, 22, "cosine part b", "muted", 12, "start")
    return f


@figure("wav-triangle")
def _():
    f = Fig(660, 310, "A triangle of three arrows. The first has the length 3 and points to the right. The second has the length 5, starts at the tip of the first and rises at 60 degrees to its direction, which is drawn on as a dashed line. The angle inside the triangle at the joint is 120 degrees. The closing arrow from the start to the far tip has the length 7.")
    o, u = (120, 262), 46
    a = (o[0] + 3 * u, o[1])
    b = _at(a[0], a[1], 5 * u, 60)
    f.line(a[0], a[1], a[0] + 120, a[1], "muted", 1.3, dash=True)
    _vec(f, o, a, "path")
    _vec(f, a, b, "done")
    _vec(f, o, b, "warn", 2.8)
    f.arc(a[0], a[1], 44, 0, 60, "done", 1.4)
    f.text(a[0] + 62, a[1] - 26, "δ = 60°", "done", 13, "start", bold=True)
    f.arc(a[0], a[1], 26, 60, 180, "ink", 1.4)
    f.text(a[0] - 22, a[1] - 40, "120°", "ink", 13, bold=True)
    f.text((o[0] + a[0]) / 2, o[1] + 18, "A = 3", "path", 13, bold=True)
    f.text((a[0] + b[0]) / 2 + 14, (a[1] + b[1]) / 2 + 4, "B = 5", "done", 13, "start", bold=True)
    _side(f, o, b, "R = 7", "warn", 16)
    f.text(480, 120, "R² = A² + B² + 2AB cos δ", "ink", 13.5, "start", bold=True)
    f.text(480, 146, "= 9 + 25 + 30 · 0.5 = 49", "muted", 13, "start")
    return f


@figure("wav-leftover")
def _():
    f = Fig(660, 300, "Left: an arrow that points to the right, and from its tip a second arrow of the same length that points back almost to the start but misses it, because it is turned by a small angle epsilon. A short arrow from the start to the end of the chain is what is left. Right: a graph of what is left of a tone against its frequency, from 0 to 5000 hertz. The curve rises from 0 through 0.063 at 100 hertz, 0.618 at 1000 hertz, the level 1 at 1667 hertz and 1.176 at 2000 hertz to 2 at 5000 hertz.")
    o = (40, 190)
    a = (o[0] + 220, o[1])
    b = _at(a[0], a[1], 220, 180 - 18)
    _vec(f, o, a, "path")
    _vec(f, a, b, "done")
    _vec(f, o, b, "warn", 3)
    f.arc(a[0], a[1], 120, 162, 180, "ink", 1.3)
    f.text(a[0] - 136, a[1] - 20, "ε", "ink", 14, bold=True)
    f.text((o[0] + a[0]) / 2 + 30, o[1] + 18, "the noise", "path", 12.5, bold=True)
    f.text((a[0] + b[0]) / 2 + 20, (a[1] + b[1]) / 2 - 16, "the late copy", "done", 12.5, bold=True)
    f.text(o[0] + 4, b[1] - 16, "what is left", "warn", 12.5, "start", bold=True)
    ax = Axes(f, (372, 30, 250, 214), (0, 5000), (0, 2.2), grid=(1000, 0.5), ticks=(1000, 1), xname="", yname="", tick_labels=False)
    _own_ticks(ax, (1000, 2000, 3000, 4000, 5000), (1, 2), 0, 0)
    ax.seg(0, 1, 5000, 1, "muted", 1.5, dash=True)
    ax.plot(lambda v: 2 * _sin(0.018 * v), "warn", 2.8, domain=(0, 5000))
    for v in (100, 500, 1000, 1667, 2000, 5000):
        ax.dot(v, 2 * _sin(0.018 * v), "warn")
    ax.label(100, 0.063, "100 Hz: 0.063", "ink", 11.5, "start", dx=42, dy=-4)
    ax.label(2000, 1.176, "2000 Hz: 1.176", "ink", 11.5, "end", dx=-10, dy=-10)
    ax.label(5000, 1, "1: nothing gained", "muted", 11.5, "end", dx=-4, dy=13)
    f.text(497, 280, "frequency in Hz", "muted", 12)
    return f


@figure("wav-beats")
def _():
    f = Fig(660, 330, "Above: two waves of equal height, one with 10 cycles and one with 12 cycles across the picture. Below: their sum. It is twice as tall at the left edge, in the middle and at the right edge, where the two waves are in step, and it shrinks to nothing a quarter and three quarters of the way across, where they are opposite. A dashed outline follows the swelling.")
    top = _plain(f, (56, 14, 560, 96), (0, 1), (-1.3, 1.3))
    top.plot(lambda t: _sin(3600 * t), "path", 1.6, domain=(0, 1), samples=900)
    top.plot(lambda t: _sin(4320 * t), "done", 1.6, domain=(0, 1), samples=900)
    ax = _plain(f, (56, 138, 560, 160), (0, 1), (-2.4, 2.4))
    ax.plot(lambda t: 2 * _cos(360 * t), "muted", 1.5, domain=(0, 1), dash=True)
    ax.plot(lambda t: -2 * _cos(360 * t), "muted", 1.5, domain=(0, 1), dash=True)
    ax.plot(lambda t: _sin(3600 * t) + _sin(4320 * t), "warn", 2.2, domain=(0, 1), samples=1200)
    for t, label in ((0.25, "opposite"), (0.75, "opposite")):
        ax.label(t, -2.4, label, "muted", 12, dy=14)
    for t, label, anchor in ((0.0, "in step", "start"), (0.5, "in step", "middle"), (1.0, "in step", "end")):
        ax.label(t, -2.4, label, "ink", 12, anchor, dy=14, bold=True)
    f.text(62, 122, "10 cycles and 12 cycles", "muted", 12, "start")
    f.text(610, 122, "their sum", "warn", 12.5, "end", bold=True)
    return f


@figure("wav-circuit")
def _():
    f = Fig(660, 320, "Three waves over one period, from 0 to 360 degrees. The voltage across the resistor is a sine wave with the peak 120 at 90 degrees. The voltage across the coil is a cosine wave with the peak 50 at 0 degrees. Their sum is a taller wave with the peak 130 at 67.38 degrees.")
    ax = Axes(f, (72, 26, 540, 240), (0, 360), (-150, 150), grid=(30, 50), ticks=(90, 50), xname="", yname="", tick_labels=False)
    _degree_ticks(ax, range(0, 361, 90), -150, (-100, -50, 50, 100), 0)
    ax.plot(lambda x: 120 * _sin(x), "path", 1.8, domain=(0, 360))
    ax.plot(lambda x: 50 * _cos(x), "done", 1.8, domain=(0, 360))
    ax.plot(lambda x: 130 * _sin(x + 22.62), "warn", 2.8, domain=(0, 360))
    ax.dot(90, 120, "path")
    ax.dot(67.38, 130, "warn")
    ax.dot(0, 50, "done")
    ax.dot(360, 50, "done")
    ax.label(67.38, 130, "both: 130 V at 67.38°", "warn", 12.5, "start", dx=-30, dy=-14, bold=True)
    ax.label(128, 124, "resistor: 120 V at 90°", "path", 12.5, "start", bold=True)
    ax.label(360, 50, "coil: 50 V at 0° and at 360°", "done", 12.5, "end", dx=-24, dy=-16, bold=True)
    f.text(342, 302, "the angle x of the current; a full turn is 20 ms", "muted", 12)
    return f


def _tide_size(day):
    """Amplitude of the tide in the made-up harbour, in metres."""
    return math.sqrt(2.5 + 1.5 * _cos(360 * day / 14.79))


@figure("wav-tides")
def _():
    f = Fig(660, 310, "A graph of the amplitude of the tide against the day, from day 0 to day 30. The curve starts at 2.0 metres, falls to 1.0 metre after 7.4 days, returns to 2.0 metres at day 14.79 and reaches 2.0 metres again shortly before day 30. Two points are marked: 1.71 metres after 3 days and 1.5 metres after 4.09 days.")
    ax = Axes(f, (72, 26, 540, 226), (0, 30), (0, 2.4), grid=(5, 0.5), ticks=(5, 0.5), xname="", yname="", tick_labels=False)
    _own_ticks(ax, (5, 10, 15, 20, 25, 30), (0.5, 1, 1.5, 2), 0, 0)
    ax.seg(0, 2, 30, 2, "muted", 1.3, dash=True)
    ax.seg(0, 1, 30, 1, "muted", 1.3, dash=True)
    ax.plot(_tide_size, "path", 2.8, domain=(0, 30))
    ax.dot(3, _tide_size(3), "warn")
    ax.dot(4.09, 1.5, "warn")
    ax.label(3, _tide_size(3), "day 3: 1.71 m", "warn", 12, "start", dx=10, dy=-8, bold=True)
    ax.label(4.09, 1.5, "day 4.09: 1.5 m", "warn", 12, "start", dx=12, dy=4, bold=True)
    ax.label(14.79, 2, "spring tide, day 14.79", "ink", 12.5, dy=-12, bold=True)
    ax.label(7.4, 1, "neap tide", "ink", 12.5, dy=14, bold=True)
    ax.label(22.2, 1, "neap tide", "ink", 12.5, dy=14, bold=True)
    f.text(342, 290, "days after the two waves were in phase", "muted", 12)
    f.text(20, 14, "m", "muted", 12, "start")
    return f


@figure("wav-wheel")
def _():
    f = Fig(660, 330, "Two drawings of the same wheel with a mark at its right edge. In both, a heavy spot sits on the rim 126.87 degrees ahead of the mark, up and to the left. In the left drawing the balance weight sits on the opposite side of the centre, 53.13 degrees behind the mark, and a dashed line joins the two through the centre. In the right drawing, the wrong turn, the weight sits on the heavy spot.")
    r = 112
    for cx, good in ((178, True), (482, False)):
        c = (cx, 180)
        f.circle(c[0], c[1], r, "ink", None, 2)
        f.circle(c[0], c[1], r - 22, "muted", None, 1)
        f.dot(c[0], c[1], "ink", 3.5)
        f.line(c[0], c[1], c[0] + r + 14, c[1], "muted", 1.3)
        f.line(c[0] + r - 8, c[1], c[0] + r + 8, c[1], "ink", 4)
        f.text(c[0] + r + 14, c[1] - 14, "mark", "ink", 12, "start", bold=True)
        h = _at(c[0], c[1], r, 126.87)
        w = _at(c[0], c[1], r, 306.87)
        f.line(c[0], c[1], h[0], h[1], "warn", 1.6)
        f.dot(h[0], h[1], "warn", 7)
        f.arc(c[0], c[1], 34, 0, 126.87, "warn", 1.4)
        f.text(c[0] + 26, c[1] - 44, "126.87°", "warn", 12, "start", bold=True)
        if good:
            f.line(c[0], c[1], w[0], w[1], "done", 1.6, dash=True)
            f.rect(w[0] - 7, w[1] - 7, 14, 14, "done", "solid-done", 1)
            f.text(w[0] + 14, w[1] + 18, "weight", "done", 12.5, "start", bold=True)
            f.text(h[0] - 12, h[1] - 14, "heavy spot", "warn", 12.5, "end", bold=True)
            f.text(cx, 24, "right: the weight opposite the heavy spot", "done", 13, bold=True)
        else:
            f.rect(h[0] - 18, h[1] - 18, 14, 14, "ink", "solid-ink", 1)
            f.text(h[0] - 24, h[1] - 22, "weight on the heavy spot", "ink", 12.5, "end", bold=True)
            f.text(cx, 24, "the wrong turn", "warn", 13, bold=True)
    return f


@figure("wav-threephase")
def _():
    f = Fig(660, 290, "Three drawings. Left: three arrows of equal length from one centre, 120 degrees apart, named v1, v2 and v3. Middle: the same three arrows placed tip to tail. They make a triangle with three equal sides and end where they began. Right: the arrow v1 with the arrow of minus v2 on its tip. The closing arrow is 1.732 times as long as each and rises at 30 degrees.")
    u = 74
    c = (110, 150)
    for k, (colour, name) in enumerate((("path", "v1"), ("compare", "v2"), ("done", "v3"))):
        tip = _at(c[0], c[1], u, -120 * k)
        _vec(f, c, tip, colour)
        lx, ly = _at(c[0], c[1], u + 16, -120 * k)
        f.text(lx, ly, name, colour, 13, bold=True)
    f.arc(c[0], c[1], 24, -120, 0, "muted", 1.2)
    f.text(c[0] + 34, c[1] + 26, "120°", "muted", 12)
    p = (252, 150)
    for k, colour in enumerate(("path", "compare", "done")):
        q = _at(p[0], p[1], u, -120 * k)
        _vec(f, p, q, colour)
        p = q
    f.text(289, 132, "v1", "path", 13, bold=True)
    f.text(324, 190, "v2", "compare", 13, bold=True)
    f.text(254, 190, "v3", "done", 13, bold=True)
    f.text(289, 250, "sum: 0", "ink", 13, bold=True)
    o = (430, 214)
    a = (o[0] + u, o[1])
    b = _at(a[0], a[1], u, 60)
    _vec(f, o, a, "path")
    _vec(f, a, b, "compare")
    _vec(f, o, b, "warn", 2.8)
    f.arc(o[0], o[1], 40, 0, 30, "warn", 1.3)
    f.text(o[0] + 58, o[1] - 13, "30°", "warn", 12, bold=True)
    f.text((o[0] + a[0]) / 2, o[1] + 16, "v1", "path", 13, bold=True)
    f.text(b[0] + 6, (a[1] + b[1]) / 2 + 8, "−v2", "compare", 13, "start", bold=True)
    f.text(b[0] - 40, b[1] - 12, "v1 − v2", "warn", 13, "end", bold=True)
    f.text(510, 250, "1.732 times as long", "warn", 13, bold=True)
    for x, label in ((110, "the three voltages"), (289, "tip to tail"), (510, "between two wires")):
        f.text(x, 22, label, "ink", 13, bold=True)
    return f


@figure("wav-antennas")
def _():
    f = Fig(660, 310, "Two antennas, P on the left and Q on the right, on a level line at the distance d. From each a ray leaves towards a laptop far away, up and to the right, at the angle theta from the line straight ahead. The two rays are parallel. A dashed line from Q meets the ray from P at a right angle. The stretch of the ray from P up to that point is marked: it is the extra path, d times sine theta.")
    p, q = (250, 262), (390, 262)
    f.line(190, 262, 450, 262, "muted", 1.2)
    f.line(p[0], p[1], p[0], 40, "muted", 1.3, dash=True)
    ep, eq = _at(p[0], p[1], 250, 60), _at(q[0], q[1], 250, 60)
    _vec(f, p, ep, "path", 2)
    _vec(f, q, eq, "path", 2)
    foot = _at(p[0], p[1], 70, 60)
    f.line(q[0], q[1], foot[0], foot[1], "ink", 1.4, dash=True)
    f.line(p[0], p[1], foot[0], foot[1], "warn", 4.5)
    _foot(f, foot, p, ep, 10)
    f.arc(p[0], p[1], 104, 60, 90, "ink", 1.4)
    f.text(p[0] + 31, p[1] - 118, "θ", "ink", 14, bold=True)
    for pt, name in ((p, "P"), (q, "Q")):
        f.rect(pt[0] - 5, pt[1] - 5, 10, 10, "ink", "solid-ink", 1)
        f.text(pt[0], pt[1] + 20, name, "ink", 13, bold=True)
    f.brace(p[0] + 8, q[0] - 8, 282, "d, half a wavelength", "ink")
    f.text(p[0] - 14, (p[1] + foot[1]) / 2 - 6, "d sin θ", "warn", 13, "end", bold=True)
    f.text(p[0] - 8, 46, "straight ahead", "muted", 12, "end")
    f.text(eq[0] + 10, eq[1] + 6, "to the laptop", "path", 12.5, "start", bold=True)
    return f


@figure("wav-ellipse")
def _():
    f = Fig(660, 240, "Four small pictures of the trace on the screen. For a phase difference of 0 degrees it is a straight line that rises to the right. For 30 degrees it is a narrow ellipse that leans to the right and crosses the vertical axis at half of its greatest height. For 90 degrees it is a circle. For 150 degrees it is a narrow ellipse that leans to the left.")
    u = 58
    for k, delta in enumerate((0, 30, 90, 150)):
        cx, cy = 90 + 160 * k, 126
        f.line(cx - 70, cy, cx + 70, cy, "muted", 1.1)
        f.line(cx, cy + 70, cx, cy - 70, "muted", 1.1)
        pts = [(cx + u * _sin(t), cy - u * _sin(t + delta)) for t in range(0, 361, 4)]
        f.poly(pts, "path", None, 2.4)
        if delta in (30, 150):
            f.dot(cx, cy - u * 0.5, "warn", 4)
            f.dot(cx, cy + u * 0.5, "warn", 4)
            f.line(cx - 66, cy - u, cx + 66, cy - u, "muted", 1, dash=True)
        f.text(cx, 22, f"δ = {delta}°", "ink", 13.5, bold=True)
    f.text(330, 226, "dots: the crossings of the vertical axis, at sin δ times the greatest height", "muted", 12)
    return f


@figure("wav-comb")
def _():
    f = Fig(660, 310, "A graph of the amplitude at the microphone against the frequency, from 0 to 4000 hertz. The curve swings evenly between 1.8 and 0.2. It is 1.8 at 0, 1000, 2000, 3000 and 4000 hertz, and it has sharp notches down to 0.2 at 500, 1500, 2500 and 3500 hertz. A dashed line at 1 marks the direct sound alone.")
    ax = Axes(f, (72, 26, 540, 226), (0, 4000), (0, 2.1), grid=(500, 0.5), ticks=(500, 0.5), xname="", yname="", tick_labels=False)
    _own_ticks(ax, (500, 1000, 1500, 2000, 2500, 3000, 3500, 4000), (0.5, 1, 1.5, 2), 0, 0)
    ax.seg(0, 1, 4000, 1, "muted", 1.4, dash=True)
    ax.plot(lambda v: math.sqrt(1.64 + 1.6 * _cos(0.36 * v)), "path", 2.8, domain=(0, 4000), samples=800)
    ax.dot(250, 1.28, "warn")
    ax.dot(500, 0.2, "warn")
    ax.dot(1000, 1.8, "warn")
    ax.label(250, 1.28, "1.28", "warn", 12, "start", dx=10, dy=-4, bold=True)
    ax.label(500, 0.2, "0.2", "warn", 12, "start", dx=10, dy=2, bold=True)
    ax.label(1000, 1.8, "1.8", "warn", 12, dy=-12, bold=True)
    f.text(612, 13, "dashed: the direct sound alone", "muted", 12, "end")
    f.text(342, 290, "frequency in Hz", "muted", 12)
    return f


@figure("wav-qam")
def _():
    f = Fig(660, 360, "Sixteen points in a square pattern on a pair of axes, with the coordinates minus 3, minus 1, 1 and 3 in each direction. Three dashed circles about the origin pass through them: a small one through the four inner points, a middle one through eight points and a large one through the four corners. Dashed border lines run at plus and minus 2. The point 3, 1 is shown again turned by 20 degrees about the origin. It lands at 2.477, 1.966, just below the border at 2.")
    o, u = (220, 180), 36
    f.line(40, 180, 400, 180, "muted", 1.2, arrow=True)
    f.line(220, 350, 220, 12, "muted", 1.2, arrow=True)
    for v in (-2, 2):
        f.line(o[0] + v * u, 30, o[0] + v * u, 330, "muted", 1, dash=True)
        f.line(70, o[1] - v * u, 370, o[1] - v * u, "muted", 1, dash=True)
    for r, colour in ((math.sqrt(2), "compare"), (math.sqrt(10), "path"), (math.sqrt(18), "done")):
        f.circle(o[0], o[1], r * u, colour, None, 1.2, dash=True)
    for a in (-3, -1, 1, 3):
        for b in (-3, -1, 1, 3):
            size = a * a + b * b
            colour = "compare" if size == 2 else "path" if size == 10 else "done"
            f.dot(o[0] + a * u, o[1] - b * u, colour, 5)
    f.arc(o[0], o[1], math.sqrt(10) * u, 18.43, 38.43, "warn", 2)
    t = (o[0] + 2.477 * u, o[1] - 1.966 * u)
    f.hollow(t[0], t[1], "warn", 5.5)
    f.text(o[0] + 3 * u + 10, o[1] - u + 14, "(3, 1)", "path", 12, "start", bold=True)
    f.text(408, 186, "a", "muted", 13, "start")
    f.text(228, 16, "b", "muted", 13, "start")
    f.text(440, 70, "three amplitudes", "ink", 13.5, "start", bold=True)
    for y, colour, label in ((98, "compare", "1.414: 4 bursts"), (122, "path", "3.162: 8 bursts"), (146, "done", "4.243: 4 bursts")):
        f.dot(448, y, colour, 5)
        f.text(462, y, label, colour, 13, "start", bold=True)
    f.hollow(448, 196, "warn", 5.5)
    f.text(462, 196, "(3, 1) turned by 20°:", "warn", 13, "start", bold=True)
    f.text(462, 218, "(2.477, 1.966)", "warn", 13, "start", bold=True)
    f.text(440, 262, "dashed lines: the borders", "muted", 12.5, "start")
    f.text(440, 282, "between the allowed values", "muted", 12.5, "start")
    return f


@figure("wav-polygon")
def _():
    f = Fig(660, 320, "Left: a chain of eight short arrows of equal length. Each is turned 10 degrees to the left of the one before, so the chain bends evenly upwards along a circle. Two dashed lines run from the centre of that circle to the start and to the end of the chain and enclose 80 degrees. The closing arrow from the start to the end is almost as long as the eight arrows together. Right: eight arrows that turn by 45 degrees each. They make a closed octagon.")
    side = 38
    r = side / (2 * _sin(5))
    start = (56, 286)
    centre = (start[0] + side / 2, start[1] - r * _cos(5))
    p = start
    pts = [p]
    for k in range(8):
        q = _at(p[0], p[1], side, 10 * k)
        _vec(f, p, q, "path", 2.2)
        pts.append(q)
        p = q
    f.line(centre[0], centre[1], start[0], start[1], "muted", 1.2, dash=True)
    f.line(centre[0], centre[1], p[0], p[1], "muted", 1.2, dash=True)
    f.arc(centre[0], centre[1], 46, -95, -15, "muted", 1.3)
    f.text(centre[0] + 34, centre[1] + 56, "80°", "muted", 12.5, bold=True)
    f.dot(centre[0], centre[1], "muted", 3)
    _vec(f, start, p, "warn", 2.8)
    _side(f, start, p, "7.38", "warn", -18)
    f.text(150, 304, "N = 8, δ = 10°", "ink", 13, bold=True)
    side = 54
    p = (455, 262)
    for k in range(8):
        q = _at(p[0], p[1], side, 45 * k)
        _vec(f, p, q, "path", 2.2)
        p = q
    f.text(482, 304, "N = 8, δ = 45°: the chain closes", "ink", 13, bold=True)
    return f


@figure("wav-sidebands")
def _():
    f = Fig(660, 340, "Above: a fast wave whose height swells and shrinks slowly between 0.5 and 1.5, with a dashed outline. Below: a frequency axis with three vertical lines. The tall middle line stands at 1000 kilohertz and has the height 1. Two short lines at 995 and at 1005 kilohertz have the height 0.25 each.")
    ax = _plain(f, (56, 14, 560, 150), (0, 2), (-1.7, 1.7))
    ax.plot(lambda t: 1 + 0.5 * _cos(360 * t), "muted", 1.5, domain=(0, 2), dash=True)
    ax.plot(lambda t: -1 - 0.5 * _cos(360 * t), "muted", 1.5, domain=(0, 2), dash=True)
    ax.plot(lambda t: (1 + 0.5 * _cos(360 * t)) * _sin(360 * 14 * t), "path", 1.8, domain=(0, 2), samples=1400)
    ax.label(0, 1.5, "1.5", "muted", 11.5, "end", dx=-6)
    ax.label(0.5, 0.5, "0.5", "muted", 11.5, dy=-11)
    base = 300
    f.line(120, base, 560, base, "ink", 1.5, arrow=True)
    for x, height, label, colour in ((230, 0.25, "995 kHz", "compare"), (330, 1, "1000 kHz", "path"), (430, 0.25, "1005 kHz", "compare")):
        f.line(x, base, x, base - 96 * height, colour, 5)
        f.text(x, base + 16, label, "ink", 12, bold=True)
        if height == 1:
            f.text(x + 10, base - 90, "1", colour, 12.5, "start", bold=True)
        else:
            f.text(x, base - 96 * height - 12, "0.25", colour, 12.5, bold=True)
    f.text(560, base + 16, "frequency", "muted", 12, "end")
    f.text(120, 190, "the same signal as three steady waves", "ink", 13, "start", bold=True)
    return f


@figure("wav-ligo")
def _():
    f = Fig(660, 320, "A sketch of the detector. A laser on the left sends a beam to the right to a beam splitter in the middle. From there one arm of 4 kilometres continues to the right to a mirror, and a second arm of 4 kilometres goes straight up to another mirror. Below the splitter sits the light sensor. Beside the sketch, two long arrows point in almost opposite directions, and a very short arrow shows what is left of their sum.")
    s = (250, 190)
    f.rect(30, 172, 70, 36, "ink", None, 1.5, r=4)
    f.text(65, 190, "laser", "ink", 12.5, bold=True)
    f.line(100, 190, 430, 190, "path", 2.4)
    f.line(250, 190, 250, 42, "path", 2.4)
    f.line(250, 190, 250, 262, "warn", 1.6, dash=True)
    f.line(232, 208, 268, 172, "ink", 3)
    f.line(430, 170, 430, 210, "ink", 5)
    f.line(230, 42, 270, 42, "ink", 5)
    f.rect(226, 262, 48, 30, "ink", None, 1.5, r=4)
    f.text(250, 277, "sensor", "ink", 12, bold=True)
    f.text(s[0] - 14, s[1] + 26, "splitter", "ink", 12, "end")
    f.text(440, 190, "mirror", "ink", 12, "start")
    f.text(250, 26, "mirror", "ink", 12)
    f.text(340, 176, "arm, 4 km", "path", 12.5, bold=True)
    f.text(262, 110, "arm, 4 km", "path", 12.5, "start", bold=True)
    o = (490, 110)
    a = (o[0] + 130, o[1])
    b = _at(a[0], a[1], 130, 180 - 7)
    _vec(f, o, a, "path", 2.2)
    _vec(f, a, b, "done", 2.2)
    f.line(o[0], o[1], b[0], b[1], "warn", 4)
    f.text(555, 70, "the two returning waves", "ink", 12.5, bold=True)
    f.text(o[0] - 8, o[1] - 8, "what is left", "warn", 12.5, "end", bold=True)
    f.text(555, 150, "in the real detector the gap", "muted", 12)
    f.text(555, 168, "is 14 parts in a billion", "muted", 12)
    return f


def _map(ox, oy, u):
    """A function from plane coordinates to screen points, with the plane's origin at (ox, oy)."""
    return lambda x, y: (ox + u * x, oy - u * y)


def _arr(f, m, a, b, colour="ink", width=2.4, dash=False):
    """An arrow between two plane points under the map m."""
    _vec(f, m(*a), m(*b), colour, width, dash)


def _wind_power(angle):
    """Watts against the air for a rider at 8 m/s in a wind of 6 m/s from `angle` degrees off the nose."""
    c = _cos(angle)
    return 0.2 * 8 * (8 + 6 * c) * math.sqrt(100 + 96 * c)


@figure("vec-cyclist")
def _():
    f = Fig(660, 300, "Two drawings. Left: a road that runs north, seen from above, with a rider on it and an arrow pointing north along the road. Four arrows cross the picture from the west to the east: the wind. Right: three arrows that meet at the rider. One points north, the rider's velocity of 8 metres per second. One points east, the wind of 6 metres per second. The third is the longest. It comes from ahead and from the left and ends at the rider: the felt wind of 10 metres per second, 36.87 degrees off the nose.")
    f.rect(118, 30, 64, 246, "muted", "muted", 1)
    f.line(150, 30, 150, 276, "muted", 1, dash=True)
    for y in (70, 130, 190, 250):
        _vec(f, (26, y), (98, y), "done", 2)
    f.dot(150, 214, "path", 6)
    _vec(f, (150, 206), (150, 120), "path", 2.8)
    f.text(194, 168, "rider, 8 m/s", "path", 12.5, "start", bold=True)
    f.text(62, 52, "wind, 6 m/s", "done", 12.5, bold=True)
    _vec(f, (286, 84), (286, 44), "muted", 1.4)
    f.text(286, 100, "north", "muted", 12)
    r, u = (480, 250), 22
    _vec(f, r, (r[0], r[1] - 8 * u), "path", 2.6)
    _vec(f, r, (r[0] + 6 * u, r[1]), "done", 2.6)
    _vec(f, (r[0] - 6 * u, r[1] - 8 * u), r, "warn", 3.6)
    f.dot(r[0], r[1], "ink", 5)
    f.arc(r[0], r[1], 46, 90, 126.87, "warn", 1.4)
    f.text(r[0] - 34, r[1] - 22, "36.87°", "warn", 12, "end", bold=True)
    f.text(r[0] + 10, 140, "rider, 8 m/s", "path", 12.5, "start", bold=True)
    f.text(r[0] + 66, r[1] + 20, "wind, 6 m/s", "done", 12.5, bold=True)
    f.text(r[0] - 84, 150, "felt wind,", "warn", 12.5, "end", bold=True)
    f.text(r[0] - 84, 167, "10 m/s", "warn", 12.5, "end", bold=True)
    f.text(480, 22, "seen from the saddle", "ink", 13, bold=True)
    f.text(150, 22, "seen from above", "ink", 13, bold=True)
    return f


@figure("vec-same")
def _():
    f = Fig(660, 220, "Two drawings. Left: three arrows at different places, all with the same length and all pointing up and to the right at the same angle. Right: two arrows of equal length from one point. One points north and one points east, and each is labelled 50 kilometres per hour.")
    for x, y in ((36, 176), (176, 112), (214, 196)):
        _vec(f, (x, y), (x + 110, y - 60), "path", 2.6)
    f.text(178, 26, "one vector, drawn three times", "ink", 13, bold=True)
    o = (470, 186)
    _vec(f, o, (470, 66), "path", 2.6)
    _vec(f, o, (590, 186), "compare", 2.6)
    f.dot(o[0], o[1], "ink", 4)
    f.text(460, 126, "50 km/h", "path", 12.5, "end", bold=True)
    f.text(532, 206, "50 km/h", "compare", 12.5, bold=True)
    f.text(506, 26, "same length, two vectors", "ink", 13, bold=True)
    return f


@figure("vec-components")
def _():
    f = Fig(660, 290, "Two drawings. Left: an arrow of length 10 from the origin at 30 degrees above the x-axis. Its part along the x-axis is 8.660 and its part along the y-axis is 5.000, and the three form a right triangle. Right: a compass picture with north up. An arrow of 20 kilometres points to the lower left, at the azimuth 240 degrees, counted clockwise from north. Its part towards east is minus 17.321 kilometres and its part towards north is minus 10.000 kilometres.")
    o, u = (56, 246), 22
    _vec(f, (36, o[1]), (306, o[1]), "muted", 1.3)
    _vec(f, (o[0], 266), (o[0], 96), "muted", 1.3)
    f.text(312, o[1] + 4, "x", "muted", 12, "start")
    f.text(o[0], 86, "y", "muted", 12)
    tip = (o[0] + 8.66 * u, o[1] - 5 * u)
    f.line(o[0], o[1], tip[0], o[1], "done", 3)
    f.line(tip[0], o[1], tip[0], tip[1], "done", 3)
    _corner(f, tip[0], o[1], -1, 0, 0, -1, 10, "muted")
    _vec(f, o, tip, "path", 3)
    f.arc(o[0], o[1], 44, 0, 30, "ink", 1.3)
    f.text(o[0] + 62, o[1] - 10, "30°", "ink", 12)
    f.text(o[0] + 86, o[1] - 70, "10", "path", 13, bold=True)
    f.text(o[0] + 96, o[1] + 20, "10 cos 30° = 8.660", "done", 12.5, bold=True)
    f.text(tip[0] + 10, o[1] - 50, "10 sin 30°", "done", 12.5, "start", bold=True)
    f.text(tip[0] + 10, o[1] - 34, "= 5.000", "done", 12.5, "start", bold=True)
    f.text(170, 24, "from the x-axis, counter-clockwise", "ink", 13, bold=True)
    q, k = (540, 112), 6.5
    _vec(f, q, (q[0], 44), "muted", 1.3)
    _vec(f, q, (q[0] + 84, q[1]), "muted", 1.3)
    f.text(q[0] + 10, 52, "north", "muted", 12, "start")
    f.text(q[0] + 88, q[1] + 16, "east", "muted", 12, "end")
    end = (q[0] - 17.321 * k, q[1] + 10 * k)
    f.line(q[0], q[1], end[0], q[1], "done", 2.4, dash=True)
    f.line(end[0], q[1], end[0], end[1], "done", 2.4, dash=True)
    _vec(f, q, end, "path", 3)
    f.arc(q[0], q[1], 30, -150, 90, "ink", 1.3)
    f.text(q[0] + 30, q[1] + 34, "240°", "ink", 12, "start")
    f.text(q[0] - 42, q[1] + 56, "20 km", "path", 13, "start", bold=True)
    f.text(q[0] - 12, q[1] - 10, "20 sin 240° = −17.321", "done", 12.5, "end", bold=True)
    f.text(end[0] - 8, q[1] + 30, "20 cos 240°", "done", 12.5, "end", bold=True)
    f.text(end[0] - 8, q[1] + 46, "= −10.000", "done", 12.5, "end", bold=True)
    f.text(480, 24, "an azimuth: from north, clockwise", "ink", 13, bold=True)
    return f


@figure("vec-add")
def _():
    f = Fig(660, 290, "Two drawings. Left: from one point, the arrow (4, 1) followed by the arrow (1, 3), and in dashes the arrow (1, 3) followed by the arrow (4, 1). The two chains form a parallelogram and both end at the point (5, 4). A thick arrow from the start to that point is the sum. Right: the same sum taken apart. Along the bottom lie the east parts 4 and 1, together 5. Up the right side lie the north parts 1 and 3, together 4.")
    m = _map(46, 252, 36)
    _arr(f, m, (0, 0), (1, 3), "done", 1.8, dash=True)
    _arr(f, m, (1, 3), (5, 4), "path", 1.8, dash=True)
    _arr(f, m, (0, 0), (4, 1), "path", 2.6)
    _arr(f, m, (4, 1), (5, 4), "done", 2.6)
    _arr(f, m, (0, 0), (5, 4), "warn", 3.4)
    x, y = m(2.2, 0.5)
    f.text(x, y + 20, "(4, 1)", "path", 13, bold=True)
    x, y = m(4.5, 2.4)
    f.text(x + 12, y + 4, "(1, 3)", "done", 13, "start", bold=True)
    x, y = m(5, 4)
    f.text(x + 8, y - 10, "sum (5, 4)", "warn", 13, "start", bold=True)
    m = _map(392, 252, 36)
    _arr(f, m, (0, 0), (4, 1), "path", 1.4, dash=True)
    _arr(f, m, (4, 1), (5, 4), "done", 1.4, dash=True)
    for a, b, colour in (((0, 0), (4, 0), "path"), ((4, 0), (5, 0), "done"), ((5, 0), (5, 1), "path"), ((5, 1), (5, 4), "done")):
        p, q = m(*a), m(*b)
        f.line(p[0], p[1], q[0], q[1], colour, 4)
    _arr(f, m, (0, 0), (5, 4), "warn", 3.4)
    for (x, y), s, colour, dx, dy in (((2, 0), "4", "path", 0, 20), ((4.5, 0), "1", "done", 0, 20), ((5, 0.5), "1", "path", 14, 5), ((5, 2.5), "3", "done", 14, 5)):
        px, py = m(x, y)
        f.text(px + dx, py + dy, s, colour, 13, bold=True)
    f.text(398, 44, "east: 4 + 1 = 5", "ink", 13, "start", bold=True)
    f.text(398, 64, "north: 1 + 3 = 4", "ink", 13, "start", bold=True)
    return f


@figure("vec-felt")
def _():
    f = Fig(660, 300, "Three drawings. Left: two arrows a and b from one point, and a third arrow from the tip of b to the tip of a, labelled a minus b. Middle: the rider's velocity, 8 up, and the wind from the west, 6 to the right, drawn from one point. The felt wind runs from the tip of the rider's arrow to the tip of the wind's arrow, down and to the right. Right: the same with the wind from the south-west, an arrow up and to the right. The felt wind again runs from the tip of the rider's arrow to the tip of the wind's arrow, and again it points down and to the right.")
    o = (34, 250)
    _vec(f, o, (190, 196), "path", 2.6)
    _vec(f, o, (84, 96), "done", 2.6)
    _vec(f, (84, 96), (190, 196), "warn", 3.2)
    f.text(124, 244, "a", "path", 14, bold=True)
    f.text(46, 166, "b", "done", 14, bold=True)
    f.text(150, 136, "a − b", "warn", 14, "start", bold=True)
    f.text(112, 26, "the difference", "ink", 13, bold=True)
    u = 22
    for ox, wind, title, lx in ((292, (6, 0), "wind from the west", 356), (500, (4.243, 4.243), "wind from the south-west", 560)):
        o = (ox, 256)
        top = (ox, 256 - 8 * u)
        tip = (ox + wind[0] * u, 256 - wind[1] * u)
        _vec(f, o, top, "path", 2.6)
        _vec(f, o, tip, "done", 2.6)
        _vec(f, top, tip, "warn", 3.2)
        f.dot(o[0], o[1], "ink", 4)
        f.text(ox - 8, 170, "rider", "path", 12.5, "end", bold=True)
        f.text(lx, 26, title, "ink", 13, bold=True)
    f.text(360, 276, "wind", "done", 12.5, bold=True)
    f.text(372, 150, "felt wind", "warn", 12.5, "start", bold=True)
    f.text(566, 226, "wind", "done", 12.5, "start", bold=True)
    f.text(560, 112, "felt wind", "warn", 12.5, "start", bold=True)
    return f


@figure("vec-shadow")
def _():
    f = Fig(660, 330, "A straight road that rises to the upper right, and an arrow for the wind that starts on the road and points a little less steeply. The wind is also drawn as a chain: a step to the east, then a step to the north. Dashed lines drop from the end of each step at right angles onto the road. The shadow of the east step on the road is 2.546 long, the shadow of the north step is 3.394 long, and the two lie end to end. Together they are 5.940, the shadow of the wind.")
    m = _map(190, 300, 46)
    p, q = m(-0.5, -0.667), m(4.5, 6.0)
    f.line(p[0], p[1], q[0], q[1], "muted", 7)
    foot1, foot2 = (1.527, 2.037), (3.564, 4.752)
    a, b = m(4.243, 0), m(*foot1)
    f.line(a[0], a[1], b[0], b[1], "path", 1.3, dash=True)
    a, b = m(4.243, 4.243), m(*foot2)
    f.line(a[0], a[1], b[0], b[1], "done", 1.3, dash=True)
    a, b, c = m(0, 0), m(*foot1), m(*foot2)
    f.line(a[0], a[1], b[0], b[1], "path", 5)
    f.line(b[0], b[1], c[0], c[1], "done", 5)
    _corner(f, b[0], b[1], -0.6, 0.8, 0.8, 0.6, 9, "muted")
    _corner(f, c[0], c[1], -0.6, 0.8, 0.8, 0.6, 9, "muted")
    _arr(f, m, (0, 0), (4.243, 0), "path", 2.4)
    _arr(f, m, (4.243, 0), (4.243, 4.243), "done", 2.4)
    _arr(f, m, (0, 0), (4.243, 4.243), "warn", 3.2)
    x, y = m(2.1, 0)
    f.text(x, y + 20, "east step", "path", 12.5, bold=True)
    x, y = m(4.243, 2.0)
    f.text(x + 12, y + 4, "north step", "done", 12.5, "start", bold=True)
    x, y = m(2.5, 2.5)
    f.text(x + 12, y + 18, "wind", "warn", 13, "start", bold=True)
    x, y = m(0.76, 1.02)
    f.text(x - 14, y - 2, "shadow 2.546", "path", 12.5, "end", bold=True)
    x, y = m(2.55, 3.39)
    f.text(x - 14, y - 2, "shadow 3.394", "done", 12.5, "end", bold=True)
    x, y = m(3.9, 5.2)
    f.text(x - 14, y - 2, "together 5.940", "ink", 12.5, "end", bold=True)
    f.text(q[0] + 10, q[1] + 8, "road", "muted", 12.5, "start", bold=True)
    return f


@figure("vec-sign")
def _():
    f = Fig(660, 220, "Three drawings of two arrows from one point. One arrow lies level and points right. In the first drawing the other arrow rises at 50 degrees, and its shadow on the level line falls to the right, forwards: positive. In the second it rises at 90 degrees, and its shadow is a single point: zero. In the third it rises at 130 degrees, and its shadow falls to the left, backwards: negative.")
    for x0, angle, title, colour in ((20, 50, "below 90°: positive", "path"), (235, 90, "90°: zero", "ink"), (450, 130, "above 90°: negative", "warn")):
        o = (x0 + 100, 168)
        f.line(o[0] - 92, o[1], o[0] + 98, o[1], "muted", 1.2)
        _vec(f, o, (o[0] + 88, o[1]), "ink", 2.4)
        tip = _at(o[0], o[1], 104, angle)
        _vec(f, o, tip, "done", 2.6)
        f.line(tip[0], tip[1], tip[0], o[1] + 10, "muted", 1.2, dash=True)
        if angle == 90:
            f.dot(o[0], o[1] + 10, colour, 4.5)
        else:
            f.line(o[0], o[1] + 10, tip[0], o[1] + 10, colour, 5)
        f.arc(o[0], o[1], 24, 0, angle, "muted", 1.2)
        lx, ly = _at(o[0], o[1], 40, angle / 2)
        f.text(lx + 4, ly + 4, f"{angle}°", "muted", 12)
        f.text(o[0], 28, title, colour, 13, bold=True)
        f.text(o[0] + (tip[0] - o[0]) / 2, o[1] + 34, "shadow", colour, 12.5, bold=True)
    return f


@figure("vec-hill")
def _():
    f = Fig(660, 300, "A car parked on a road that rises to the right. From the middle of the car an arrow points straight down: the weight of 11,772 newtons. It is the diagonal of a rectangle whose sides are two more arrows from the same point. A short one points down the road: 1,403 newtons along the road. A long one points into the road at a right angle: 11,688 newtons across the road.")
    c20, s20 = _cos(20), _sin(20)
    f.line(40, 252, 600, 252, "muted", 1.3)
    f.poly([(60, 252), (60 + 520 * c20, 252 - 520 * s20), (60 + 520 * c20, 252)], "ink", "muted", 2, closed=True)
    b = (60 + 270 * c20, 252 - 270 * s20)
    d, nrm = (c20, -s20), (-s20, -c20)
    body = [(b[0] + i * d[0] + j * nrm[0], b[1] + i * d[1] + j * nrm[1]) for i, j in ((-44, 8), (44, 8), (44, 26), (22, 40), (-26, 40), (-44, 26))]
    f.poly(body, "ink", "active", 1.6, closed=True)
    for i in (-26, 26):
        f.circle(b[0] + i * d[0] + 8 * nrm[0], b[1] + i * d[1] + 8 * nrm[1], 8, "ink", "solid-ink", 1)
    c = (b[0] + 22 * nrm[0], b[1] + 22 * nrm[1])
    w = 104
    tip = (c[0], c[1] + w)
    along = (c[0] - w * s20 * c20, c[1] + w * s20 * s20)
    across = (c[0] + w * c20 * s20, c[1] + w * c20 * c20)
    f.line(along[0], along[1], tip[0], tip[1], "muted", 1.2, dash=True)
    f.line(across[0], across[1], tip[0], tip[1], "muted", 1.2, dash=True)
    _vec(f, c, across, "path", 2.8)
    _vec(f, c, along, "warn", 2.8)
    _vec(f, c, tip, "ink", 3.2)
    f.text(tip[0] - 10, tip[1] + 20, "weight: 11,772 N", "ink", 12.5, bold=True)
    f.text(along[0] - 12, along[1] - 12, "along the road: 1,403 N", "warn", 12.5, "end", bold=True)
    f.text(across[0] + 12, across[1] - 4, "across the road:", "path", 12.5, "start", bold=True)
    f.text(across[0] + 12, across[1] + 12, "11,688 N", "path", 12.5, "start", bold=True)
    f.text(60, 44, "road sign: 12%", "ink", 13, "start", bold=True)
    f.text(60, 64, "a rise of 12 m for every 100 m level", "muted", 12, "start")
    return f


@figure("vec-legs")
def _():
    f = Fig(660, 370, "A map with north up. From the harbour three arrows follow one another: 12 kilometres to the north-north-east, then 8 kilometres to the south-east, then 10 kilometres to the south-south-west. A fourth, shorter arrow continues from there almost due south: the drift of 4 kilometres. A thick arrow leads from the end of the drift back to the harbour, 12.38 kilometres to the north-west. A dashed line leads from the end of the third leg to the harbour: the way home by the log alone.")
    m = _map(230, 196, 16)
    pts = [(0, 0), (6.0, 10.392), (11.142, 4.264), (7.722, -5.133), (8.417, -9.072)]
    a, b = m(*pts[3]), m(0, 0)
    f.line(a[0], a[1], b[0], b[1], "muted", 1.4, dash=True)
    for i in range(3):
        _arr(f, m, pts[i], pts[i + 1], "path", 2.6)
    _arr(f, m, pts[3], pts[4], "done", 2.6)
    _arr(f, m, pts[4], pts[0], "warn", 3.4)
    f.dot(b[0], b[1], "ink", 5.5)
    f.text(b[0] - 10, b[1] + 4, "harbour", "ink", 13, "end", bold=True)
    x, y = m(3, 5.2)
    f.text(x - 12, y - 2, "leg 1: 12 km", "path", 12.5, "end", bold=True)
    x, y = m(8.6, 7.3)
    f.text(x + 12, y - 2, "leg 2: 8 km", "path", 12.5, "start", bold=True)
    x, y = m(9.4, -0.4)
    f.text(x + 12, y + 4, "leg 3: 10 km", "path", 12.5, "start", bold=True)
    x, y = m(8.1, -7.1)
    f.text(x + 12, y + 4, "drift: 4 km", "done", 12.5, "start", bold=True)
    x, y = m(4.2, -4.5)
    f.text(x - 14, y + 16, "way home: 12.38 km", "warn", 12.5, "end", bold=True)
    x, y = m(3.9, -2.6)
    f.text(x, y - 16, "by the log", "muted", 12)
    _vec(f, (600, 80), (600, 36), "muted", 1.4)
    f.text(600, 96, "north", "muted", 12)
    return f


@figure("vec-lamp")
def _():
    f = Fig(660, 290, "Two drawings. Left: a lamp hangs on a wire between two walls. From the lamp the wire rises to the left at 10 degrees and to the right at 25 degrees. Three arrows start at the lamp: 237 newtons along the wire to the left, 258 newtons along the wire to the right, and 150 newtons straight down. Right: the same three arrows placed tip to tail. They form a closed triangle.")
    f.line(40, 40, 40, 262, "ink", 3)
    f.line(320, 40, 320, 262, "ink", 3)
    lamp = (200, 186)
    left = (40, lamp[1] - 160 * math.tan(math.radians(10)))
    right = (320, lamp[1] - 120 * math.tan(math.radians(25)))
    f.line(110, lamp[1], 296, lamp[1], "muted", 1.1, dash=True)
    f.line(left[0], left[1], lamp[0], lamp[1], "ink", 1.6)
    f.line(lamp[0], lamp[1], right[0], right[1], "ink", 1.6)
    f.circle(lamp[0], lamp[1] + 16, 12, "ink", "active", 1.6)
    t1 = (lamp[0] - 100 * _cos(10), lamp[1] - 100 * _sin(10))
    t2 = (lamp[0] + 108.6 * _cos(25), lamp[1] - 108.6 * _sin(25))
    _vec(f, lamp, t1, "path", 3.2)
    _vec(f, lamp, t2, "done", 3.2)
    _vec(f, lamp, (lamp[0], lamp[1] + 63), "ink", 3.2)
    f.arc(lamp[0], lamp[1], 62, 170, 180, "muted", 1.2)
    f.arc(lamp[0], lamp[1], 50, 0, 25, "muted", 1.2)
    f.text(lamp[0] - 70, lamp[1] + 16, "10°", "muted", 12)
    f.text(lamp[0] + 66, lamp[1] - 6, "25°", "muted", 12)
    f.text(144, 158, "237 N", "path", 13, bold=True)
    f.text(238, 146, "258 N", "done", 13, bold=True)
    f.text(lamp[0] + 12, lamp[1] + 62, "150 N", "ink", 13, "start", bold=True)
    s, k = (440, 66), 0.75
    a = (s[0], s[1] + 150 * k)
    b = (a[0] + 257.54 * k * _cos(25), a[1] - 257.54 * k * _sin(25))
    _vec(f, s, a, "ink", 3.2)
    _vec(f, a, b, "done", 3.2)
    _vec(f, b, s, "path", 3.2)
    f.text(s[0] - 10, s[1] + 62, "150 N", "ink", 13, "end", bold=True)
    f.text((a[0] + b[0]) / 2 + 14, (a[1] + b[1]) / 2 + 24, "258 N", "done", 13, "start", bold=True)
    f.text((b[0] + s[0]) / 2, (b[1] + s[1]) / 2 - 14, "237 N", "path", 13, bold=True)
    f.text(530, 28, "the three forces, tip to tail", "ink", 13, bold=True)
    f.text(180, 28, "the forces on the lamp", "ink", 13, bold=True)
    return f


@figure("vec-bounce")
def _():
    f = Fig(660, 340, "A straight wall that rises to the right, and a ball that comes down onto it from above. The arrow of the ball's velocity before the bounce is split into a long dashed part that meets the wall at a right angle and a short part along the wall. After the bounce the arrow leaves the wall to the upper left. Its part along the wall is the same as before, and its part across the wall points away from the wall.")
    m = _map(340, 212, 24)
    p, q = m(-6.4, -4.8), m(5.6, 4.2)
    f.line(p[0], p[1], q[0], q[1], "ink", 4.5)
    a, b = m(-2, 6), m(1.6, 1.2)
    f.line(a[0], a[1], b[0], b[1], "compare", 1.8, dash=True)
    _corner(f, b[0], b[1], -0.8, 0.6, -0.6, -0.8, 9, "muted")
    a, b = m(-1.6, -1.2), m(-5.2, 3.6)
    f.line(a[0], a[1], b[0], b[1], "compare", 1.8, dash=True)
    a, b, c = m(1.6, 1.2), m(0, 0), m(-1.6, -1.2)
    f.line(a[0], a[1], b[0], b[1], "done", 4.5)
    f.line(b[0], b[1], c[0], c[1], "done", 4.5)
    _arr(f, m, (-2, 6), (0, 0), "path", 3.2)
    _arr(f, m, (0, 0), (-5.2, 3.6), "warn", 3.2)
    x, y = m(-2, 6)
    f.text(x - 10, y + 4, "before: (2, −6)", "path", 13, "end", bold=True)
    x, y = m(-5.2, 3.6)
    f.text(x - 10, y + 4, "after: (−5.2, 3.6)", "warn", 13, "end", bold=True)
    x, y = m(-0.9, 5.3)
    f.text(x + 12, y, "across the wall: 6.0", "compare", 12.5, "start", bold=True)
    x, y = m(0.9, 0.3)
    f.text(x + 12, y + 22, "along the wall: 2.0", "done", 12.5, "start", bold=True)
    x, y = m(5.6, 4.2)
    f.text(x + 10, y + 16, "wall", "ink", 13, "start", bold=True)
    return f


@figure("vec-runway")
def _():
    f = Fig(660, 330, "Two drawings with north up. Left: runway 24, a strip that runs from the upper right to the lower left, with an arrow for the landing direction towards the lower left. From the middle of the strip an arrow for the wind of 25 knots points to the right and slightly down. It is split into a part of 19.15 knots along the strip, against the landing direction, and a part of 16.07 knots across it. Right: runway 30, a strip from the lower right to the upper left, landing towards the upper left. The same wind is split into 23.49 knots along the strip, against the landing direction, and 8.55 knots across it.")
    k = 4
    wind = (24.620 * k, 4.341 * k)
    for c, d, along, name, head, cross in (((170, 186), (-0.86603, 0.5), 19.151, "runway 24", "headwind 19.15", "crosswind 16.07"), ((450, 186), (-0.86603, -0.5), 23.492, "runway 30", "headwind 23.49", "crosswind 8.55")):
        f.line(c[0] - 132 * d[0], c[1] - 132 * d[1], c[0] + 132 * d[0], c[1] + 132 * d[1], "muted", 20)
        _vec(f, (c[0] + 44 * d[0], c[1] + 44 * d[1]), (c[0] + 118 * d[0], c[1] + 118 * d[1]), "path", 2.8)
        mid = (c[0] - along * k * d[0], c[1] - along * k * d[1])
        tip = (c[0] + wind[0], c[1] + wind[1])
        _vec(f, c, mid, "warn", 2.6)
        _vec(f, mid, tip, "compare", 2.6)
        _vec(f, c, tip, "done", 3.2)
        f.dot(c[0], c[1], "ink", 4)
        if name == "runway 24":
            f.text(64, 274, name, "ink", 13, "start", bold=True)
            f.text(110, 196, "landing", "path", 12.5, "end", bold=True)
            f.text(200, 112, head, "warn", 12.5, bold=True)
            f.text(tip[0] - 4, tip[1] - 30, cross, "compare", 12.5, "start", bold=True)
            f.text(tip[0] - 40, tip[1] + 22, "wind 25", "done", 12.5, bold=True)
        else:
            f.text(586, 274, name, "ink", 13, "end", bold=True)
            f.text(404, 118, "landing", "path", 12.5, "start", bold=True)
            f.text(mid[0] - 30, mid[1] + 24, head, "warn", 12.5, "end", bold=True)
            f.text(tip[0] + 8, tip[1] + 22, cross, "compare", 12.5, "start", bold=True)
            f.text(tip[0] - 30, tip[1] - 16, "wind 25", "done", 12.5, bold=True)
    _vec(f, (318, 70), (318, 30), "muted", 1.4)
    f.text(318, 86, "north", "muted", 12)
    return f


@figure("vec-rope")
def _():
    f = Fig(660, 230, "A car on the left and a tree on the right, joined by a rope. The middle of the rope is pushed to the side, so that the rope has a shallow bend there. Each half is 10 metres long and the middle is 0.5 metres off the straight line. At the bend three arrows start: a push of 400 newtons to the side, and a pull along each half of the rope, one towards the car and one towards the tree.")
    car, tree, mid = (104, 156), (588, 156), (346, 100)
    f.rect(30, 136, 74, 40, "ink", "active", 1.6, r=7)
    f.circle(606, 156, 18, "done", "done", 1.6)
    f.line(car[0], car[1], tree[0], tree[1], "muted", 1.2, dash=True)
    f.line(mid[0], car[1], mid[0], mid[1], "muted", 1.2, dash=True)
    f.line(car[0], car[1], mid[0], mid[1], "ink", 2)
    f.line(mid[0], mid[1], tree[0], tree[1], "ink", 2)
    length = math.hypot(mid[0] - car[0], mid[1] - car[1])
    for end in (car, tree):
        ux, uy = (end[0] - mid[0]) / length, (end[1] - mid[1]) / length
        _vec(f, mid, (mid[0] + 112 * ux, mid[1] + 112 * uy), "path", 3.2)
    _vec(f, mid, (mid[0], mid[1] - 56), "warn", 3.2)
    f.dot(mid[0], mid[1], "ink", 4)
    f.text(mid[0] + 10, mid[1] - 36, "push 400 N", "warn", 13, "start", bold=True)
    f.text(250, 100, "pull T", "path", 13, bold=True)
    f.text(450, 100, "pull T", "path", 13, bold=True)
    f.text(67, 124, "car", "ink", 12.5, bold=True)
    f.text(606, 124, "tree", "ink", 12.5, bold=True)
    f.text(224, 176, "10 m", "muted", 12)
    f.text(468, 176, "10 m", "muted", 12)
    f.text(mid[0] + 8, 140, "0.5 m", "muted", 12, "start")
    return f


@figure("vec-river")
def _():
    f = Fig(660, 300, "Three drawings of a river that flows to the right, each with a swimmer who starts at the near bank. Left: the swimmer's arrow points straight across, the current's arrow is added at its tip, and the sum points across and downstream. The swimmer lands 45 metres downstream. Middle: the swimmer's arrow points across and upstream at 48.59 degrees. With the current added, the sum points straight across and is shorter, 0.661. Right: the current's arrow is longer than the swimmer's. A half circle around the tip of the current shows every velocity the swimmer can reach. The arrow from the start that touches the half circle is the velocity with the least drift, and it meets the swimmer's arrow at a right angle.")
    near, far, u = 250, 90, 80
    for x0, w in ((20, 196), (236, 196), (452, 196)):
        f.rect(x0, far, w, near - far, "muted", "path", 1)
    s = (48, near)
    f.line(s[0], s[1], s[0] + 120, far, "muted", 1.3, dash=True)
    _vec(f, s, (s[0], s[1] - u), "path", 2.8)
    _vec(f, (s[0], s[1] - u), (s[0] + 0.75 * u, s[1] - u), "done", 2.8)
    _vec(f, s, (s[0] + 0.75 * u, s[1] - u), "warn", 3.2)
    f.dot(s[0] + 120, far, "warn", 4.5)
    f.text(s[0] - 8, s[1] - 36, "1.0", "path", 12.5, "end", bold=True)
    f.text(s[0] + 30, s[1] - u - 8, "0.75", "done", 12.5, bold=True)
    f.text(s[0] + 44, s[1] - 30, "1.25", "warn", 12.5, "start", bold=True)
    f.text(s[0] + 60, far - 10, "45 m downstream", "muted", 12)
    f.text(118, 30, "heading straight across", "ink", 13, bold=True)
    f.text(150, 240, "flow", "muted", 12, "end")
    _vec(f, (156, 236), (204, 236), "muted", 1.4)
    s = (340, near)
    f.line(s[0], s[1], s[0], far, "muted", 1.3, dash=True)
    top = (s[0] - 0.75 * u, s[1] - 0.66144 * u)
    _vec(f, s, top, "path", 2.8)
    _vec(f, top, (s[0], top[1]), "done", 2.8)
    _vec(f, s, (s[0], top[1]), "warn", 3.2)
    f.dot(s[0], far, "warn", 4.5)
    f.arc(s[0], s[1], 26, 90, 138.59, "muted", 1.2)
    f.text(s[0] - 42, s[1] - 10, "1.0", "path", 12.5, "end", bold=True)
    f.text(s[0] - 30, top[1] - 8, "0.75", "done", 12.5, bold=True)
    f.text(s[0] + 8, s[1] - 22, "0.661", "warn", 12.5, "start", bold=True)
    f.text(s[0] - 6, s[1] + 18, "48.59° from straight across", "muted", 11.5)
    f.text(334, 30, "heading upstream", "ink", 13, bold=True)
    s = (464, near)
    c = (s[0] + 1.25 * u, near)
    pts = [(c[0] + u * _cos(a), c[1] - u * _sin(a)) for a in range(0, 181, 4)]
    f.poly(pts, "muted", None, 1.3, dash=True)
    t = (s[0] + 0.45 * u, s[1] - 0.6 * u)
    f.line(s[0], s[1], s[0] + 120, far, "muted", 1.3, dash=True)
    _vec(f, s, c, "done", 2.8)
    _vec(f, c, t, "path", 2.8)
    _vec(f, s, t, "warn", 3.2)
    _corner(f, t[0], t[1], 0.8, 0.6, -0.6, 0.8, 8, "muted")
    f.dot(s[0] + 120, far, "warn", 4.5)
    f.text(s[0] + 50, near + 18, "1.25", "done", 12.5, bold=True)
    f.text(s[0] + 76, s[1] - 30, "1.0", "path", 12.5, "start", bold=True)
    f.text(s[0] + 60, far - 10, "45 m downstream", "muted", 12)
    f.text(550, 30, "a current of 1.25 m/s", "ink", 13, bold=True)
    return f


@figure("vec-guard")
def _():
    f = Fig(660, 380, "A map. A guard stands at the point (2, 1) and looks up and to the right. The region the guard sees is a slice of a circle of radius 10 metres, 60 degrees to either side of the direction of view. The intruders A and B lie inside the slice. D lies in the direction of view but beyond the circle. E lies exactly to the guard's left, C lies behind and to the right, and F lies straight behind.")
    m = _map(140, 284, 22)
    g = m(2, 1)
    f.arc(g[0], g[1], 220, -6.87, 113.13, "path", 1.2, fill="path")
    f.arc(g[0], g[1], 38, -6.87, 53.13, "muted", 1.2)
    f.arc(g[0], g[1], 46, 53.13, 113.13, "muted", 1.2)
    _vec(f, g, (g[0] + 84 * 0.6, g[1] - 84 * 0.8), "path", 3.2)
    f.dot(g[0], g[1], "ink", 6)
    f.text(g[0] - 10, g[1] + 20, "guard", "ink", 13, "end", bold=True)
    f.text(g[0] + 58, g[1] - 22, "60°", "muted", 12)
    f.text(g[0] + 6, g[1] - 60, "60°", "muted", 12)
    for name, p, colour in (("A", (6, 9), "done"), ("B", (10, 2), "done"), ("C", (5, -3), "warn"), ("D", (9, 9), "warn"), ("E", (-2, 4), "warn"), ("F", (-1, -3), "warn")):
        x, y = m(*p)
        f.dot(x, y, colour, 5.5)
        f.text(x + 10, y - 8, name, colour, 14, "start", bold=True)
    x, y = _at(g[0], g[1], 150, -6.87)
    f.text(x, y + 18, "10 m", "muted", 12)
    f.text(450, 150, "seen: A and B", "done", 13, "start", bold=True)
    f.text(450, 174, "outside the angle: C, E and F", "warn", 13, "start", bold=True)
    f.text(450, 198, "too far away: D", "warn", 13, "start", bold=True)
    return f


@figure("vec-cpa")
def _():
    f = Fig(660, 300, "A map. A rock lies at the upper right, with a dashed circle of 0.5 kilometres around it. A ship lies far to the lower left and sails towards the upper right along a dashed line that passes just above the rock, inside the circle. An arrow leads from the rock to the ship. It is split into a short part of 0.4615 kilometres from the rock to the nearest point of the course, at a right angle to the course, and a long part of 6.308 kilometres along the course from that point back to the ship.")
    m = _map(560, 118, 70)
    rock, ship, near = m(0, 0), m(-6, -2), m(-0.1775, 0.426)
    end = m(0.9, 0.875)
    f.circle(rock[0], rock[1], 35, "muted", None, 1.2, dash=True)
    f.line(ship[0], ship[1], end[0], end[1], "muted", 1.3, dash=True)
    _vec(f, rock, ship, "ink", 1.8)
    _vec(f, near, ship, "path", 2.6)
    _vec(f, rock, near, "warn", 3.2)
    _corner(f, near[0], near[1], -0.92308, 0.38462, 0.38462, 0.92308, 8, "muted")
    _arr(f, m, (-6, -2), (-4.523, -1.385), "done", 3.4)
    f.dot(rock[0], rock[1], "ink", 5.5)
    f.dot(ship[0], ship[1], "done", 5.5)
    f.text(rock[0] + 10, rock[1] + 20, "rock", "ink", 13, "start", bold=True)
    f.text(ship[0], ship[1] + 24, "ship at noon", "done", 13, bold=True)
    f.text(250, 190, "(12, 5) km/h", "done", 12.5, "end", bold=True)
    f.text(340, 152, "along the course: 6.308 km", "path", 12.5, "end", bold=True)
    f.text(near[0] - 12, near[1] - 12, "across: 0.4615 km", "warn", 12.5, "end", bold=True)
    f.text(rock[0] + 40, rock[1] + 46, "0.5 km", "muted", 12, "start")
    f.text(372, 214, "the arrow from the rock to the ship", "ink", 12.5, "start", bold=True)
    return f


@figure("vec-area")
def _():
    f = Fig(660, 300, "Two drawings. Left: a triangle spanned by the arrows (4, 1) and (2, 5) from one corner. A dashed line drops from the tip of the second arrow at a right angle onto the first: the height. The area is 9. Right: a plot of land with the four corners (0, 0), (40, 5), (48, 32) and (10, 38). A dashed line from the first corner to the third cuts it into two triangles of 520 and 752 square metres. Well 1 lies inside the plot near the lower border, and well 2 lies just outside that border.")
    m = _map(46, 256, 38)
    f.poly([m(0, 0), m(4, 1), m(2, 5)], "muted", "active", 1.2, closed=True)
    foot = (52 / 17, 13 / 17)
    a, b = m(2, 5), m(*foot)
    f.line(a[0], a[1], b[0], b[1], "warn", 1.6, dash=True)
    _corner(f, b[0], b[1], -0.9701, 0.2425, -0.2425, -0.9701, 9, "muted")
    _arr(f, m, (0, 0), (4, 1), "path", 3)
    _arr(f, m, (0, 0), (2, 5), "done", 3)
    x, y = m(2.2, 0.55)
    f.text(x + 6, y + 22, "(4, 1)", "path", 13, bold=True)
    x, y = m(1, 2.5)
    f.text(x - 12, y, "(2, 5)", "done", 13, "end", bold=True)
    x, y = m(2.6, 2.6)
    f.text(x + 12, y, "height", "warn", 12.5, "start", bold=True)
    x, y = m(1.65, 1.75)
    f.text(x, y, "area 9", "ink", 13, bold=True)
    m = _map(376, 262, 4.7)
    pts = [(0, 0), (40, 5), (48, 32), (10, 38)]
    f.poly([m(*p) for p in pts], "ink", "active", 2, closed=True)
    a, b = m(0, 0), m(48, 32)
    f.line(a[0], a[1], b[0], b[1], "muted", 1.3, dash=True)
    x, y = m(33, 13)
    f.text(x, y, "520 m²", "ink", 13, bold=True)
    x, y = m(19, 25)
    f.text(x, y, "752 m²", "ink", 13, bold=True)
    x, y = m(20, 10)
    f.dot(x, y, "done", 5)
    f.text(x - 8, y - 8, "well 1", "done", 12.5, "end", bold=True)
    x, y = m(30, 2)
    f.dot(x, y, "warn", 5)
    f.text(x, y + 20, "well 2", "warn", 12.5, bold=True)
    for p, dx, dy, anchor in (((0, 0), -6, 18, "middle"), ((40, 5), 10, 16, "start"), ((48, 32), 54, 26, "end"), ((10, 38), 0, -10, "middle")):
        x, y = m(*p)
        f.text(x + dx, y + dy, f"({p[0]}, {p[1]})", "muted", 12, anchor)
    return f


@figure("vec-thales")
def _():
    f = Fig(660, 270, "Three drawings. Left: a rhombus with its two diagonals, which cross at a right angle. Middle: a circle with a level diameter. Two triangles stand on the diameter, each with its third corner on the circle, and each has a right angle at that corner. Right: a triangle with a line from each corner to the middle of the opposite side. The three lines cross in one point, (3, 3).")
    m = _map(28, 206, 17)
    f.poly([m(0, 0), m(5, 0), m(8, 4), m(3, 4)], "ink", "path", 2, closed=True)
    a, b = m(0, 0), m(8, 4)
    f.line(a[0], a[1], b[0], b[1], "warn", 2)
    a, b = m(5, 0), m(3, 4)
    f.line(a[0], a[1], b[0], b[1], "done", 2)
    c = m(4, 2)
    _corner(f, c[0], c[1], 0.8944, -0.4472, -0.4472, -0.8944, 9, "ink")
    f.text(98, 244, "a rhombus", "ink", 13, bold=True)
    o, r = (330, 150), 85
    f.circle(o[0], o[1], r, "ink", None, 1.6)
    left, right = (o[0] - r, o[1]), (o[0] + r, o[1])
    f.line(left[0], left[1], right[0], right[1], "ink", 2)
    f.dot(o[0], o[1], "ink", 3)
    for p, colour in (((3, 4), "path"), ((-4, 3), "done")):
        x, y = o[0] + 17 * p[0], o[1] - 17 * p[1]
        f.line(left[0], left[1], x, y, colour, 2)
        f.line(x, y, right[0], right[1], colour, 2)
        la = math.hypot(left[0] - x, left[1] - y)
        lb = math.hypot(right[0] - x, right[1] - y)
        _corner(f, x, y, (left[0] - x) / la, (left[1] - y) / la, (right[0] - x) / lb, (right[1] - y) / lb, 9, colour)
        f.dot(x, y, colour, 4)
    f.text(330, 256, "over a diameter", "ink", 13, bold=True)
    m = _map(470, 238, 30)
    f.poly([m(1, 1), m(5, 2), m(3, 6)], "ink", "path", 2, closed=True)
    for corner, middle in (((1, 1), (4, 4)), ((5, 2), (2, 3.5)), ((3, 6), (3, 1.5))):
        a, b = m(*corner), m(*middle)
        f.line(a[0], a[1], b[0], b[1], "muted", 1.5)
    c = m(3, 3)
    f.dot(c[0], c[1], "warn", 5)
    f.text(c[0] + 10, c[1] - 8, "(3, 3)", "warn", 13, "start", bold=True)
    f.text(560, 256, "the three medians", "ink", 13, bold=True)
    return f


@figure("vec-words")
def _():
    f = Fig(660, 350, "Nine points in a plane, each with a word. Man and boy lie low on the right. King and prince lie above them. Woman and girl lie on the left, and queen and princess lie high above them. Apple lies alone at the far left. An arrow leads from man up to king, and an arrow of nearly the same length and direction leads from woman up to queen. A marked point X lies right next to queen.")
    m = _map(150, 312, 44)
    a, b = m(-2.2, 0), m(5.2, 0)
    _vec(f, a, b, "muted", 1.2)
    a, b = m(-2.2, 0), m(-2.2, 6.5)
    _vec(f, a, b, "muted", 1.2)
    for v in range(-2, 6):
        x, y = m(v, 0)
        f.line(x, y - 3, x, y + 3, "muted", 1.2)
        f.text(x, y + 18, _minus(v), "muted", 11)
    for v in range(1, 7):
        x, y = m(-2.2, v)
        f.line(x - 3, y, x + 3, y, "muted", 1.2)
        f.text(x - 8, y + 4, str(v), "muted", 11, "end")
    _arr(f, m, (3.0, 1.0), (4.2, 3.6), "path", 2.6)
    _arr(f, m, (1.2, 3.0), (2.2, 5.8), "path", 2.6)
    words = (("man", (3.0, 1.0), 10, 5, "start"), ("woman", (1.2, 3.0), -10, 5, "end"), ("king", (4.2, 3.6), 10, 5, "start"), ("queen", (2.2, 5.8), -10, -2, "end"), ("boy", (2.2, 0.6), 10, 5, "start"), ("girl", (0.4, 2.2), -10, 5, "end"), ("prince", (3.2, 3.4), -10, 5, "end"), ("princess", (1.4, 5.0), -10, 5, "end"), ("apple", (-1.5, 0.5), 10, 5, "start"))
    for word, p, dx, dy, anchor in words:
        x, y = m(*p)
        f.dot(x, y, "ink", 4.5)
        f.text(x + dx, y + dy, word, "ink", 13, anchor, bold=True)
    x, y = m(2.4, 5.6)
    f.hollow(x, y, "warn", 5)
    f.text(x + 10, y + 8, "X", "warn", 14, "start", bold=True)
    f.text(430, 120, "king − man = (1.2, 2.6)", "path", 13, "start", bold=True)
    f.text(430, 144, "queen − woman = (1.0, 2.8)", "path", 13, "start", bold=True)
    f.text(430, 184, "X = king − man + woman", "warn", 13, "start", bold=True)
    f.text(448, 206, "= (2.4, 5.6)", "warn", 13, "start", bold=True)
    return f


@figure("vec-power")
def _():
    f = Fig(660, 310, "A graph of the power against the air, in watts, by the direction the wind comes from, from 0 degrees, straight ahead, to 180 degrees, straight behind. The curve starts at 313.6 watts, falls through 128.0 watts at 90 degrees and ends at 6.4 watts. A dashed level line marks the power in still air, 102.4 watts. The curve crosses it at 99.7 degrees.")
    ax = Axes(f, (72, 26, 540, 226), (0, 180), (0, 340), grid=(30, 50), ticks=(30, 50), xname="", yname="", tick_labels=False)
    _own_ticks(ax, (0, 30, 60, 90, 120, 150, 180), (50, 100, 150, 200, 250, 300), 0, 0, unit="°")
    ax.seg(0, 102.4, 180, 102.4, "muted", 1.4, dash=True)
    ax.plot(_wind_power, "path", 2.8, domain=(0, 180))
    ax.dot(0, 313.6, "path")
    ax.dot(90, 128.0, "path")
    ax.dot(180, 6.4, "path")
    ax.dot(99.7, 102.4, "warn")
    ax.label(0, 313.6, "313.6 W", "path", 12, "start", dx=10, dy=24, bold=True)
    ax.label(90, 128.0, "128.0 W", "path", 12, "end", dx=-8, dy=16, bold=True)
    ax.label(180, 6.4, "6.4 W", "path", 12, "end", dx=-8, dy=-8, bold=True)
    ax.label(99.7, 102.4, "99.7°", "warn", 12, "start", dx=8, dy=-10, bold=True)
    ax.label(150, 102.4, "still air: 102.4 W", "muted", 12, dy=-8, bold=True)
    f.text(342, 292, "direction the wind comes from, counted from the nose", "muted", 12)
    f.text(20, 14, "W", "muted", 12, "start")
    return f


# ---- Lesson 6.13: polar coordinates and parametric curves ----


def _chain(f, m, pts, colour="path", width=2.6, dash=False, closed=False):
    """A chain of plane points under the map m."""
    f.poly([m(x, y) for x, y in pts], colour, None, width, closed, dash)


def _polar(r, deg):
    """The plane point at the distance r in the direction deg."""
    return r * _cos(deg), r * _sin(deg)


@figure("pol-scan")
def _():
    f = Fig(660, 310, "A view from above. A small round robot stands at the lower left. A straight wall runs up the picture, 2 metres to the right of the robot. Four rays leave the robot at 0, 20, 40 and 60 degrees and end on the wall. They are labelled with their lengths: 2.00, 2.13, 2.61 and 4.00 metres. A brace under the lowest ray shows that the wall is 2.00 metres ahead of the robot.")
    m = _map(230, 256, 62)
    f.line(*m(2, -0.25), *m(2, 3.85), "ink", 4)
    f.text(m(2, 3.85)[0] - 10, m(2, 3.85)[1] + 14, "wall", "ink", 12.5, "end", bold=True)
    f.line(*m(0, 0), *m(2.9, 0), "muted", 1, dash=True)
    spots = [(0, "0°: 2.00 m"), (20, "20°: 2.13 m"), (40, "40°: 2.61 m"), (60, "60°: 4.00 m")]
    for deg, reading in spots:
        end = (2, 2 * math.tan(math.radians(deg)))
        f.line(*m(0, 0), *m(*end), "path", 2.2)
        f.dot(*m(*end), "warn", 5)
        f.text(m(*end)[0] + 14, m(*end)[1] - (6 if deg == 0 else -4), reading, "path", 12.5, "start", bold=True)
    f.brace(m(0, 0)[0], m(2, 0)[0], m(0, 0)[1] + 18, "2.00 m ahead", "warn")
    f.circle(*m(0, 0), 13, "ink", "solid-muted", 1.5)
    f.text(m(0, 0)[0] - 20, m(0, 0)[1] + 4, "robot", "muted", 12, "end")
    return f


@figure("pol-grid")
def _():
    f = Fig(660, 300, "Two drawings of the same point. Left: a grid of squares with the point 3 units along and 4 units up, labelled (3, 4), with dashed lines down to the first axis and across to the second. Right: a grid of quarter circles around the pole and rays out of it. The same point lies on the circle of radius 5, on a ray at 53.13 degrees. It is labelled (5, 53.13 degrees).")
    u = 36
    m = _map(62, 258, u)
    for k in range(6):
        f.line(*m(k, 0), *m(k, 5.4), "muted", 0.8)
        f.line(*m(0, k), *m(5.4, k), "muted", 0.8)
        if k:
            f.text(m(k, 0)[0], m(k, 0)[1] + 16, str(k), "muted", 11)
            f.text(m(0, k)[0] - 10, m(0, k)[1] + 4, str(k), "muted", 11, "end")
    f.line(*m(0, 0), *m(5.6, 0), "ink", 1.4, arrow=True)
    f.line(*m(0, 0), *m(0, 5.6), "ink", 1.4, arrow=True)
    f.line(*m(3, 0), *m(3, 4), "path", 1.6, dash=True)
    f.line(*m(0, 4), *m(3, 4), "path", 1.6, dash=True)
    f.dot(*m(3, 4), "warn", 5.5)
    f.text(m(3, 4)[0] + 10, m(3, 4)[1] - 8, "(3, 4)", "warn", 13, "start", bold=True)
    f.text(m(1.5, 0)[0], m(0, 0)[1] + 34, "3 along", "path", 12, bold=True)
    f.text(m(3, 2)[0] + 8, m(3, 2)[1] + 4, "4 up", "path", 12, "start", bold=True)
    p = _map(392, 258, u)
    o = p(0, 0)
    for k in range(1, 6):
        f.arc(o[0], o[1], k * u, 0, 90, "muted", 0.8)
        f.text(p(k, 0)[0], o[1] + 16, str(k), "muted", 11)
    for deg in range(0, 91, 15):
        f.line(o[0], o[1], *p(*_polar(5.4, deg)), "muted", 0.8)
    f.line(o[0], o[1], *p(5.6, 0), "ink", 1.4, arrow=True)
    f.line(o[0], o[1], *p(3, 4), "path", 2.6)
    f.arc(o[0], o[1], 40, 0, 53.13, "done", 2)
    f.text(o[0] + 58, o[1] - 20, "53.13°", "done", 12, "start", bold=True)
    f.dot(*p(3, 4), "warn", 5.5)
    f.text(p(3, 4)[0] + 10, p(3, 4)[1] - 8, "(5, 53.13°)", "warn", 13, "start", bold=True)
    f.text(p(1.5, 2)[0] - 10, p(1.5, 2)[1] - 6, "5", "path", 13, "end", bold=True)
    f.dot(o[0], o[1], "ink", 3.5)
    f.text(o[0] - 8, o[1] + 16, "pole", "muted", 11, "end")
    return f


@figure("pol-names")
def _():
    f = Fig(660, 250, "Three small drawings of the same point, which lies up and to the right of the pole. First: a ray from the pole at 30 degrees, of length 2, labelled (2, 30 degrees). Second: the angle is drawn as more than one full turn before the same ray, labelled (2, 390 degrees). Third: a dashed arrow from the pole points down and to the left, the direction 210 degrees, and a solid arrow goes the opposite way to the same point. It is labelled (minus 2, 210 degrees): go 2 backwards.")
    u = 46
    names = ["(2, 30°)", "(2, 390°)", "(−2, 210°)"]
    for k, cx in enumerate((112, 330, 548)):
        o = (cx - 38, 168)
        m = _map(o[0], o[1], u)
        f.line(o[0], o[1], o[0] + 118, o[1], "muted", 1.2, arrow=True)
        tip = m(*_polar(2, 30))
        if k == 0:
            f.arc(o[0], o[1], 30, 0, 30, "done", 2)
            f.text(o[0] + 44, o[1] - 8, "30°", "done", 12, "start", bold=True)
        elif k == 1:
            pts = [_at(o[0], o[1], 16 + 16 * a / 390, a) for a in range(0, 391, 6)]
            f.poly(pts, "done", None, 2)
            f.text(o[0] - 26, o[1] + 34, "390°", "done", 12, bold=True)
        else:
            back = m(*_polar(1.25, 210))
            f.line(o[0], o[1], back[0], back[1], "compare", 1.8, dash=True, arrow=True)
            f.arc(o[0], o[1], 22, 0, 210, "done", 2)
            f.text(back[0] - 4, back[1] + 16, "facing 210°", "compare", 12, bold=True)
            f.text(tip[0] - 52, tip[1] - 8, "2 backwards", "path", 12, "end", bold=True)
        if k < 2:
            f.line(o[0], o[1], tip[0], tip[1], "path", 2.6)
            f.text((o[0] + tip[0]) / 2 - 8, (o[1] + tip[1]) / 2 - 8, "2", "path", 13, "end", bold=True)
        else:
            _vec(f, o, tip, "path", 2.6)
        f.dot(tip[0], tip[1], "warn", 5.5)
        f.dot(o[0], o[1], "ink", 3.5)
        f.text(cx, 34, names[k], "ink", 14, bold=True)
    return f


@figure("pol-fan")
def _():
    f = Fig(660, 310, "A view from above. Rays leave the robot at the lower left every 10 degrees, from 0 to 60 degrees, and end on a straight wall 2 metres away. The spots on the wall are close together near the bottom and spread further and further apart towards the top. The gaps between neighbouring spots are labelled 0.35, 0.38, 0.43, 0.52, 0.71 and 1.08 metres.")
    m = _map(230, 262, 62)
    f.line(*m(2, -0.25), *m(2, 3.85), "ink", 4)
    ys = [2 * math.tan(math.radians(d)) for d in range(0, 61, 10)]
    for y in ys:
        f.line(*m(0, 0), *m(2, y), "muted", 1.3)
        f.dot(*m(2, y), "warn", 4)
    for k in range(len(ys) - 1):
        lo, hi = ys[k], ys[k + 1]
        f.text(m(2, 0)[0] + 20, m(2, (lo + hi) / 2)[1] + 4, f"{hi - lo:.2f} m", "warn", 12, "start", bold=True)
    f.circle(*m(0, 0), 13, "ink", "solid-muted", 1.5)
    f.text(m(0, 0)[0], m(0, 0)[1] + 32, "a ray every 10°", "muted", 12)
    f.text(m(2, 3.85)[0] - 10, m(2, 3.85)[1] + 14, "wall", "ink", 12.5, "end", bold=True)
    return f


@figure("pol-curves")
def _():
    f = Fig(660, 300, "Two drawings. Left: a circle that passes through the pole, with its centre 2 units to the right of the pole. Six points of the table are marked on it. A triangle joins the pole, the point of the circle at 30 degrees, and the far end of the diameter at (4, 0). It has a right angle at the point of the circle. The diameter is labelled 4 and the side from the pole to the point is labelled 4 cos theta. Right: a spiral that starts at the pole and winds outwards for two turns. Where it crosses the axis to the right of the pole, the two crossings are equally far apart, 3.14 each.")
    m = _map(66, 150, 52)
    o = m(0, 0)
    f.line(o[0] - 20, o[1], o[0] + 250, o[1], "muted", 1.2, arrow=True)
    f.circle(*m(2, 0), 104, "path", None, 2.6)
    pt = (3, 1.7321)
    f.poly([m(0, 0), m(*pt), m(4, 0)], "done", "done", 1.8, closed=True)
    ux, uy = -math.cos(math.radians(30)), math.sin(math.radians(30))
    vx, vy = math.sin(math.radians(30)), math.cos(math.radians(30))
    _corner(f, *m(*pt), ux, uy, vx, vy, 11, "done")
    for x, y in ((4, 0), (3, 1.7321), (1, 1.7321), (0, 0), (1, -1.7321), (3, -1.7321)):
        f.dot(*m(x, y), "warn", 4.5)
    f.arc(o[0], o[1], 46, 0, 30, "ink", 1.4)
    f.text(o[0] + 60, o[1] - 10, "θ", "ink", 13, bold=True)
    f.text(m(2, 0)[0] + 10, o[1] + 18, "4", "done", 13, bold=True)
    f.text(*m(1.4, 1.3), "4 cos θ", "done", 12.5, bold=True)
    f.text(o[0] - 6, o[1] + 18, "pole", "muted", 11, "end")
    f.text(m(2, 0)[0], 284, "r = 4 cos θ", "path", 13, bold=True)
    s = _map(486, 150, 15.5)
    c = s(0, 0)
    f.line(c[0] - 118, c[1], c[0] + 128, c[1], "muted", 1.2, arrow=True)
    pts = [_polar(0.5 * math.radians(a), a) for a in range(0, 721, 4)]
    _chain(f, s, pts, "path", 2.6)
    for r in (math.pi, 2 * math.pi):
        f.dot(*s(r, 0), "warn", 4.5)
    f.dot(c[0], c[1], "ink", 3.5)
    f.text(s(math.pi / 2, 0)[0], c[1] + 18, "3.14", "warn", 12, bold=True)
    f.text(s(1.5 * math.pi, 0)[0], c[1] + 18, "3.14", "warn", 12, bold=True)
    f.text(c[0], 284, "r = 0.5 θ", "path", 13, bold=True)
    return f


@figure("pol-line")
def _():
    f = Fig(660, 310, "A straight wall runs from the lower right to the upper left. The pole is below and to the left of it. A line from the pole meets the wall at a right angle at the point N. It is labelled d, and its direction is marked as the angle alpha from the axis. A second, longer line runs from the pole to another point P of the wall. It is labelled r, and its direction is marked as the angle theta. The angle between the two lines at the pole is theta minus alpha. The pole, N and P make a triangle with its right angle at N.")
    m = _map(250, 252, 72)
    o = m(0, 0)
    n = _polar(2, 30)
    r = 2 / _cos(35)
    p = _polar(r, 65)
    along = (-_sin(30), _cos(30))
    a = (n[0] - 1.75 * along[0], n[1] - 1.75 * along[1])
    b = (n[0] + 2.15 * along[0], n[1] + 2.15 * along[1])
    f.line(o[0], o[1], o[0] + 250, o[1], "muted", 1.2, arrow=True)
    f.poly([o, m(*n), m(*p)], "done", "done", 1, closed=True)
    f.line(*m(*a), *m(*b), "ink", 4)
    f.line(o[0], o[1], *m(*n), "done", 2.6)
    f.line(o[0], o[1], *m(*p), "path", 2.6)
    _foot(f, m(*n), m(*a), m(*b), 11, "done")
    f.arc(o[0], o[1], 52, 0, 30, "done", 1.6)
    f.text(*_at(o[0], o[1], 66, 11), "α", "done", 14, bold=True)
    f.arc(o[0], o[1], 34, 0, 65, "path", 1.6)
    f.text(*_at(o[0], o[1], 50, 84), "θ", "path", 14, bold=True)
    f.text(*_at(o[0], o[1], 96, 47.5), "θ − α", "ink", 12.5, bold=True)
    f.text(*m(1.33, 0.5), "d", "done", 14, bold=True)
    _side(f, o, m(*p), "r", "path", off=14)
    f.dot(*m(*n), "done", 5)
    f.dot(*m(*p), "warn", 5)
    f.dot(o[0], o[1], "ink", 4)
    f.text(m(*n)[0] + 14, m(*n)[1] + 6, "N", "done", 14, "start", bold=True)
    f.text(m(*p)[0] + 14, m(*p)[1] + 2, "P", "warn", 14, "start", bold=True)
    f.text(o[0] - 10, o[1] + 16, "pole", "muted", 12, "end")
    f.text(m(*a)[0] + 12, m(*a)[1] - 2, "wall", "ink", 12.5, "start", bold=True)
    return f


@figure("pol-path")
def _():
    f = Fig(660, 300, "Two drawings. Left: a straight path that rises to the right, with a dot for the robot's place after every second from 0 to 6 seconds. The dots are equally far apart. The path ends on an upright wall at x = 2, which it reaches after 6.25 seconds. Right: a line through two points A and B. Dots mark the points for s = 0, which is A, s = 0.25, s = 0.5, which is the middle, s = 1, which is B, and s = 1.5, which lies beyond B. The part beyond the two points is dashed.")
    m = _map(40, 262, 112)
    f.line(*m(0, 0), *m(2.3, 0), "muted", 1.2, arrow=True)
    f.line(*m(0, 0), *m(0, 1.75), "muted", 1.2, arrow=True)
    for v in (1, 2):
        f.text(m(v, 0)[0], m(v, 0)[1] + 16, str(v), "muted", 11)
    f.text(m(0, 1)[0] - 8, m(0, 1)[1] + 4, "1", "muted", 11, "end")
    f.line(*m(2, 0), *m(2, 1.75), "ink", 4)
    f.line(*m(0.5, 0.2), *m(2, 1.325), "path", 2.2)
    for t in range(7):
        pt = m(0.5 + 0.24 * t, 0.2 + 0.18 * t)
        f.dot(pt[0], pt[1], "path", 4.5)
        if t in (0, 2, 4):
            f.text(pt[0] + 8, pt[1] + 16, f"{t} s", "path", 12, "start", bold=True)
    f.dot(*m(2, 1.325), "warn", 5)
    f.text(m(2, 1.325)[0] - 12, m(2, 1.325)[1] - 10, "6.25 s", "warn", 12, "end", bold=True)
    s = _map(352, 262, 20)
    f.line(*s(-1.6, 0.7), *s(1, 2), "muted", 1.6, dash=True)
    f.line(*s(9, 6), *s(14.2, 8.6), "muted", 1.6, dash=True)
    f.line(*s(1, 2), *s(9, 6), "done", 2.8)
    for v, name in ((0, "s = 0"), (0.25, "0.25"), (0.5, "0.5"), (1, "s = 1"), (1.5, "1.5")):
        pt = s(1 + 8 * v, 2 + 4 * v)
        f.dot(pt[0], pt[1], "done" if v <= 1 else "muted", 4.5)
        f.text(pt[0] + 6, pt[1] + 18, name, "done" if v <= 1 else "muted", 12, "start", bold=True)
    f.text(s(1, 2)[0] - 6, s(1, 2)[1] - 10, "A", "ink", 14, "end", bold=True)
    f.text(s(9, 6)[0] - 6, s(9, 6)[1] - 10, "B", "ink", 14, "end", bold=True)
    return f


@figure("pol-ellipse")
def _():
    f = Fig(660, 320, "A circle of radius 4 and, inside it, an ellipse that is as wide as the circle and half as high. A point of the circle is marked at 45 degrees. Straight below it, at half the height, lies the matching point of the ellipse. A line from the centre to the circle point is labelled t = 45 degrees. A flatter line from the centre to the ellipse point is labelled 26.57 degrees.")
    m = _map(330, 162, 34)
    o = m(0, 0)
    f.line(o[0] - 160, o[1], o[0] + 164, o[1], "muted", 1.2, arrow=True)
    f.line(o[0], o[1] + 150, o[0], o[1] - 152, "muted", 1.2, arrow=True)
    f.circle(o[0], o[1], 136, "muted", None, 1.6, dash=True)
    _chain(f, m, [(4 * _cos(a), 2 * _sin(a)) for a in range(0, 361, 3)], "path", 2.8)
    c = (4 * _cos(45), 4 * _sin(45))
    e = (4 * _cos(45), 2 * _sin(45))
    f.line(o[0], o[1], *m(*c), "muted", 1.8)
    f.line(o[0], o[1], *m(*e), "path", 2.2)
    f.line(*m(*c), *m(*e), "warn", 1.6, dash=True)
    f.arc(o[0], o[1], 62, 0, 45, "muted", 1.4)
    f.arc(o[0], o[1], 40, 0, 26.57, "path", 1.6)
    f.text(o[0] + 47, o[1] - 84, "t = 45°", "muted", 12.5, bold=True)
    f.text(o[0] + 48, o[1] - 6, "26.57°", "path", 12, "start", bold=True)
    f.hollow(*m(*c), "muted", 5)
    f.dot(*m(*e), "warn", 5.5)
    f.text(m(*e)[0] + 12, m(*e)[1] - 16, "(2.828, 1.414)", "warn", 12, "start", bold=True)
    f.text(m(*c)[0] + 10, m(*c)[1] - 4, "(2.828, 2.828)", "muted", 12, "start")
    f.text(m(4, 0)[0] + 6, o[1] + 16, "4", "muted", 11, "start")
    f.text(o[0] - 8, m(0, 2)[1] - 6, "2", "muted", 11, "end")
    return f


@figure("pol-ball")
def _():
    f = Fig(660, 250, "The path of a thrown ball, an arch that starts 1.5 metres above the ground, rises to 5.63 metres after 11 metres and comes down 23.86 metres from the thrower. Dots mark the ball after every quarter of a second. Sideways the dots are 3 metres apart everywhere. Their heights change quickly at the start and at the end and slowly near the top. The dots for 0, 0.5, 1, 1.5 and 1.99 seconds are labelled.")
    ax = Axes(f, (58, 26, 560, 157), (0, 25), (0, 7), grid=(5, 1), ticks=(5, 1), xname="", yname="", tick_labels=False)
    _own_ticks(ax, (0, 5, 10, 15, 20, 25), (2, 4, 6), 0, 0)
    ax.plot(lambda x: 1.5 + 0.75 * x - 0.0340625 * x * x, "path", 2.6, domain=(0, 23.864))
    for k in range(8):
        t = 0.25 * k
        ax.dot(12 * t, 1.5 + 9 * t - 4.905 * t * t, "path")
        ax.seg(12 * t, 0, 12 * t, 0.25, "path", 1.6)
    ax.dot(23.864, 0, "warn")
    ax.label(0, 1.5, "0 s", "path", 12, "start", dx=8, dy=16, bold=True)
    ax.label(6, 4.774, "0.5 s", "path", 12, "end", dx=-8, dy=-6, bold=True)
    ax.label(12, 5.595, "1 s", "path", 12, dy=-12, bold=True)
    ax.label(18, 3.964, "1.5 s", "path", 12, "start", dx=8, dy=-6, bold=True)
    ax.label(23.864, 0, "1.99 s", "warn", 12, "start", dx=2, dy=-12, bold=True)
    f.text(338, 222, "distance from the thrower, m", "muted", 12)
    f.text(20, 16, "height, m", "muted", 12, "start")
    return f


@figure("pol-cross")
def _():
    f = Fig(660, 300, "A view from above of two straight paths that cross. Robot A starts at the lower left and drives up and to the right. Robot B starts at the right and drives up and to the left. The crossing point is marked at (1.7, 1.1). Two circles show the robots at 5.4 seconds: A is just past the crossing and B has not reached it yet, and the two circles overlap.")
    m = _map(70, 268, 162)
    f.line(*m(0.35, 0), *m(3.2, 0), "muted", 1.2, arrow=True)
    for v in (1, 2, 3):
        f.text(m(v, 0)[0], m(v, 0)[1] + 16, str(v), "muted", 11)
    f.line(*m(0.35, 0), *m(0.35, 1.6), "muted", 1.2, arrow=True)
    f.text(m(0.35, 1)[0] - 8, m(0.35, 1)[1] + 4, "1", "muted", 11, "end")
    _arr(f, m, (0.5, 0.2), (2.3, 1.55), "path", 2.2)
    _arr(f, m, (2.9, 0.5), (1.0, 1.45), "done", 2.2)
    a = (0.5 + 0.24 * 5.4, 0.2 + 0.18 * 5.4)
    b = (2.9 - 0.2 * 5.4, 0.5 + 0.1 * 5.4)
    f.circle(*m(*a), 0.175 * 162, "path", "path", 1.6)
    f.circle(*m(*b), 0.175 * 162, "done", "done", 1.6)
    f.dot(*m(*a), "path", 4)
    f.dot(*m(*b), "done", 4)
    f.dot(*m(1.7, 1.1), "warn", 5)
    f.text(m(1.46, 1.07)[0], m(1.46, 1.07)[1], "(1.7, 1.1)", "warn", 12, "end", bold=True)
    f.dot(*m(0.5, 0.2), "path", 5)
    f.dot(*m(2.9, 0.5), "done", 5)
    f.text(m(0.5, 0.2)[0] + 12, m(0.5, 0.2)[1] + 16, "A starts", "path", 12, "start", bold=True)
    f.text(m(2.9, 0.5)[0] - 2, m(2.9, 0.5)[1] + 20, "B starts", "done", 12, bold=True)
    f.text(m(*a)[0] - 2, m(*a)[1] - 38, "A at 5.4 s", "path", 12, "end", bold=True)
    f.text(m(*b)[0] + 36, m(*b)[1] + 8, "B at 5.4 s", "done", 12, "start", bold=True)
    return f


def _mic(f, cx, cy, u, a, b, title):
    """A pickup pattern r = a + b cos(theta), drawn by its size as a data sheet does."""
    for r in (0.5, 1):
        f.circle(cx, cy, r * u, "muted", None, 0.9)
    for deg in range(0, 360, 45):
        f.line(cx, cy, *_at(cx, cy, u * 1.06, deg), "muted", 0.8)
    front = [_at(cx, cy, u * (a + b * _cos(d)), d) for d in range(-180, 181, 2) if a + b * _cos(d) >= 0]
    f.poly(front, "path", "path", 2.6, closed=True)
    back = [_at(cx, cy, u * -(a + b * _cos(d)), d) for d in range(90, 271, 2) if a + b * _cos(d) < 0]
    if back:
        f.poly(back, "warn", "warn", 2.2, closed=True)
    f.dot(cx, cy, "ink", 3.5)
    f.text(cx, cy - u * 1.06 - 22, title, "ink", 14, bold=True)
    f.text(cx + u + 10, cy + 4, "front", "muted", 12, "start")
    f.text(cx + u * 0.5 + 3, cy + 15, "0.5", "muted", 10.5, "start")


@figure("pol-mic")
def _():
    f = Fig(660, 330, "Two pickup patterns on round grids, with the front of the microphone to the right. Left, the cardioid: a heart-shaped curve that reaches 1 at the front, 0.5 at the sides and shrinks to nothing straight behind. Right, the supercardioid: a narrower curve that reaches 1 at the front and 0.37 at the sides and shrinks to nothing in two directions, about 126 degrees to either side of the front. Behind those directions it has a small extra lobe that reaches 0.26 straight behind.")
    _mic(f, 172, 182, 104, 0.5, 0.5, "cardioid")
    f.text(172 - 14, 182 - 14, "deaf at 180°", "compare", 12, "end", bold=True)
    _mic(f, 478, 182, 104, 0.37, 0.63, "supercardioid")
    for deg in (125.97, -125.97):
        f.line(478, 182, *_at(478, 182, 118, deg), "compare", 1.6, dash=True)
    f.text(*_at(478, 182, 132, 125.97), "deaf at 126°", "compare", 12, "end", bold=True)
    f.text(*_at(478, 182, 136, -125.97), "and at −126°", "compare", 12, "end", bold=True)
    f.text(478 - 0.26 * 104 - 8, 182 - 12, "0.26", "warn", 12, "end", bold=True)
    return f


@figure("pol-kick")
def _():
    f = Fig(660, 210, "A side view of a free kick. The ball starts on the ground at the left and flies in a low arch to the right. A wall of players stands 9.15 metres from the ball and reaches 2.30 metres. The ball passes over it at 2.87 metres. The arch is highest at 3.04 metres, a little behind the wall, and comes down to 1.64 metres at the goal line, 20 metres from the ball, under the bar at 2.44 metres.")
    ax = Axes(f, (52, 30, 567, 108), (0, 21), (0, 4), grid=(5, 1), ticks=(5, 1), xname="", yname="", tick_labels=False)
    _own_ticks(ax, (0, 5, 10, 15, 20), (1, 2, 3), 0, 0)
    ax.plot(lambda x: 0.50953 * x - 0.021379 * x * x, "path", 2.6, domain=(0, 20.6))
    ax.seg(9.15, 0, 9.15, 2.30, "ink", 7)
    ax.seg(20, 0, 20, 2.44, "ink", 3)
    ax.seg(20, 2.44, 20.9, 2.44, "ink", 3)
    for x, y in ((9.15, 2.872), (11.92, 3.036), (20, 1.639)):
        ax.dot(x, y, "warn")
    ax.dot(0, 0, "path")
    ax.label(9.15, 2.872, "2.87 m", "warn", 12, "end", dx=-8, dy=-8, bold=True)
    ax.label(11.92, 3.036, "3.04 m", "warn", 12, "start", dx=6, dy=-10, bold=True)
    ax.label(20, 1.639, "1.64 m", "warn", 12, "end", dx=-10, dy=14, bold=True)
    ax.label(9.15, 1.0, "wall, 2.30 m", "ink", 12, "start", dx=10, bold=True)
    ax.label(20, 2.44, "bar, 2.44 m", "ink", 12, "end", dx=-8, dy=-8, bold=True)
    f.text(336, 184, "distance from the ball, m", "muted", 12)
    f.text(20, 18, "height, m", "muted", 12, "start")
    return f


@figure("pol-pillar")
def _():
    f = Fig(660, 300, "A view from above. The robot is at the lower left and a round pillar stands up and to the right. A ray at 20 degrees enters the pillar at the distance 2.669 and, drawn on as a dashed line, would leave it at 3.654. A ray at 30 degrees passes above the pillar and misses it. Two dashed rays at 9.3 and 27.5 degrees just touch the pillar on either side.")
    m = _map(66, 262, 132)
    o = m(0, 0)
    f.line(o[0], o[1], *m(4.3, 0), "muted", 1.2, arrow=True)
    f.circle(*m(3, 1), 0.5 * 132, "ink", "solid-muted", 1.8)
    for deg in (9.34, 27.53):
        f.line(o[0], o[1], *m(*_polar(3.75, deg)), "muted", 1.4, dash=True)
    f.line(o[0], o[1], *m(*_polar(2.669, 20)), "path", 2.8)
    f.line(*m(*_polar(2.669, 20)), *m(*_polar(4.25, 20)), "path", 1.6, dash=True)
    f.line(o[0], o[1], *m(*_polar(3.7, 30)), "compare", 2.2)
    f.dot(*m(*_polar(2.669, 20)), "warn", 5.5)
    f.hollow(*m(*_polar(3.654, 20)), "path", 5)
    f.dot(*m(3, 1), "ink", 3.5)
    f.text(m(3, 1)[0] + 8, m(3, 1)[1] + 16, "C", "ink", 13, "start", bold=True)
    f.text(*m(*_polar(1.5, 15.5)), "2.669", "path", 12.5, bold=True)
    f.text(m(*_polar(3.654, 20))[0] + 12, m(*_polar(3.654, 20))[1] + 16, "3.654", "path", 12, "start")
    f.text(m(*_polar(2.2, 30))[0] - 10, m(*_polar(2.2, 30))[1] - 8, "30°: misses", "compare", 12, "end", bold=True)
    f.text(m(*_polar(3.75, 9.34))[0] + 6, m(*_polar(3.75, 9.34))[1] + 4, "9.3°", "muted", 12, "start")
    f.text(m(*_polar(3.75, 27.53))[0] + 6, m(*_polar(3.75, 27.53))[1] + 2, "27.5°", "muted", 12, "start")
    f.circle(o[0], o[1], 13, "ink", "solid-muted", 1.5)
    f.text(o[0], o[1] + 30, "robot", "muted", 12)
    return f


@figure("pol-wind")
def _():
    f = Fig(660, 330, "North is up. Four arrows of equal length are put tip to tail. They point a little to the left of north, then nearly north, then a little to the right, then further to the right: the readings 350, 5, 15 and 30 degrees. A long arrow from the start to the end of the chain is the sum. It points to 10 degrees. A dashed line from the start points to 100 degrees, a little below east: the plain mean of the four numbers, which fits none of the arrows.")
    u = 64
    p = (300, 272)
    start = p
    for az, dx in ((350, -12), (5, -12), (15, -14), (30, -18)):
        q = (p[0] + u * _sin(az), p[1] - u * _cos(az))
        _vec(f, p, q, "path", 2.6)
        f.text((p[0] + q[0]) / 2 + dx, (p[1] + q[1]) / 2 + 4, f"{az}°", "path", 12, "start" if dx > 0 else "end", bold=True)
        p = q
    _vec(f, (start[0] + 1, start[1]), (p[0] + 1, p[1]), "warn", 2.2, dash=True)
    f.text(p[0] + 12, p[1] + 6, "sum: 10°", "warn", 12.5, "start", bold=True)
    bad = (start[0] + 190 * _sin(100), start[1] - 190 * _cos(100))
    f.line(start[0], start[1], bad[0], bad[1], "compare", 2, dash=True, arrow=True)
    f.text(start[0] + 44, start[1] - 8, "plain mean: 100°", "compare", 12.5, "start", bold=True)
    f.dot(start[0], start[1], "ink", 4)
    _vec(f, (150, 110), (150, 60), "muted", 1.4)
    f.text(150, 126, "north", "muted", 12)
    return f


@figure("pol-radar")
def _():
    f = Fig(660, 330, "Part of a radar screen. The radar is at the bottom, and north is up. Arcs mark the distances 10, 20, 30, 40 and 50 nautical miles. Aircraft A is on the arc of 40 miles, 30 degrees to the right of north. Aircraft B is a little further out, at 43 miles, and a little further to the right, at 36 degrees. The two marks are close together. A thin wedge that starts at the radar and widens with the distance shows the beam, 1.5 degrees wide.")
    c = (250, 304)
    u = 5.3
    for r in (10, 20, 30, 40, 50):
        f.arc(c[0], c[1], r * u, 18, 104, "muted", 1)
        f.text(*_at(c[0], c[1], r * u, 107.5), str(r), "muted", 11)
    f.text(_at(c[0], c[1], 50 * u, 107.5)[0] - 12, _at(c[0], c[1], 50 * u, 107.5)[1] - 14, "NM", "muted", 11)
    f.line(c[0], c[1], c[0], c[1] - 51 * u, "muted", 1.2, arrow=True)
    f.text(c[0] + 8, c[1] - 51 * u + 4, "north", "muted", 12, "start")
    f.arc(c[0], c[1], 52 * u, 29.25, 30.75, "done", 1, fill="done")
    f.text(*_at(c[0], c[1], 52 * u + 8, 26), "beam, 1.5°", "done", 12, "start", bold=True)
    a = _at(c[0], c[1], 40 * u, 60)
    b = _at(c[0], c[1], 43 * u, 54)
    f.line(c[0], c[1], a[0], a[1], "path", 1.4, dash=True)
    f.line(c[0], c[1], b[0], b[1], "path", 1.4, dash=True)
    f.dot(a[0], a[1], "path", 5)
    f.dot(b[0], b[1], "warn", 5)
    f.text(a[0] - 8, a[1] - 10, "A", "path", 13, "end", bold=True)
    f.text(b[0] + 10, b[1] - 6, "B", "warn", 13, "start", bold=True)
    f.arc(c[0], c[1], 70, 60, 90, "path", 1.4)
    f.text(*_at(c[0], c[1], 84, 76), "30°", "path", 12, bold=True)
    f.dot(c[0], c[1], "ink", 4.5)
    f.text(c[0] - 10, c[1] + 4, "radar", "muted", 12, "end")
    return f


@figure("pol-cd")
def _():
    f = Fig(660, 330, "A disc with a hole in the middle. A spiral track starts 25 millimetres from the centre and winds outwards in eight turns to 58 millimetres. The turns are equally far apart. The drawing is far too coarse: the real track has 20,625 turns in the same ring.")
    c = (330, 166)
    u = 2.42
    f.circle(c[0], c[1], 60 * u, "muted", None, 1.4)
    f.circle(c[0], c[1], 7.5 * u, "muted", None, 1.4)
    pts = [_at(c[0], c[1], u * (25 + 33 * a / 2880), a) for a in range(0, 2881, 4)]
    f.poly(pts, "path", None, 2)
    f.line(c[0], c[1], c[0] + 25 * u, c[1], "warn", 1.8)
    f.text(c[0] + 12.5 * u + 8, c[1] - 7, "25 mm", "warn", 12, bold=True)
    end = _at(c[0], c[1], 58 * u, 215)
    f.line(c[0], c[1], end[0], end[1], "done", 1.8)
    f.text(end[0] - 12, end[1] + 14, "58 mm", "done", 12, "end", bold=True)
    f.dot(c[0], c[1], "ink", 3)
    return f


@figure("pol-orbit")
def _():
    f = Fig(660, 330, "The orbit of Mars, a closed curve that looks like a circle. Its centre is marked with a small cross. The Sun is marked a short way to the right of the centre. The point of the orbit closest to the Sun is at the right, 206.65 million kilometres away. The farthest point is at the left, 249.26 million kilometres away. A line from the Sun straight up to the orbit is labelled 225.96.")
    u = 0.56
    cx, cy = 330, 168
    a, b, c = 227.95, 226.95, 21.30
    m = _map(cx + c * u, cy, u)
    sun = m(0, 0)
    pts = [(-c + a * _cos(d), b * _sin(d)) for d in range(0, 361, 3)]
    _chain(f, m, pts, "path", 2.6, closed=True)
    f.line(sun[0], sun[1], *m(206.65, 0), "warn", 1.8)
    f.line(sun[0], sun[1], *m(-249.26, 0), "done", 1.8)
    f.line(sun[0], sun[1], *m(0, 225.96), "muted", 1.6, dash=True)
    f.line(cx - 6, cy - 6, cx + 6, cy + 6, "ink", 1.6)
    f.line(cx - 6, cy + 6, cx + 6, cy - 6, "ink", 1.6)
    f.text(cx - 4, cy + 26, "centre", "ink", 12, "end")
    f.dot(sun[0], sun[1], "active", 6.5)
    f.text(sun[0] + 6, sun[1] + 26, "Sun", "active", 12.5, "start", bold=True)
    f.text((sun[0] + m(206.65, 0)[0]) / 2 + 6, cy - 10, "206.65", "warn", 12, bold=True)
    f.text((sun[0] + m(-249.26, 0)[0]) / 2, cy - 10, "249.26", "done", 12, bold=True)
    f.text(sun[0] + 8, m(0, 120)[1], "225.96", "muted", 12, "start", bold=True)
    f.dot(*m(206.65, 0), "warn", 4.5)
    f.dot(*m(-249.26, 0), "done", 4.5)
    f.text(m(206.65, 0)[0] + 10, cy + 4, "closest", "warn", 12, "start", bold=True)
    f.text(m(-249.26, 0)[0] - 10, cy + 4, "farthest", "done", 12, "end", bold=True)
    return f


@figure("pol-bezier")
def _():
    f = Fig(660, 310, "Three points: P0 at the lower left, P1 high up, and P2 at the lower right. Dashed straight lines join P0 to P1 and P1 to P2. A smooth curve runs from P0 to P2 below the dashed lines. It reaches only half the height of P1. The point A lies a quarter of the way from P0 to P1, and the point B a quarter of the way from P1 to P2. A straight line joins A and B, and the point of the curve for t = 0.25 lies a quarter of the way along it. Three more points of the curve are marked.")
    m = _map(150, 276, 30)
    f.poly([m(0, 0), m(4, 8), m(12, 0)], "muted", None, 1.6, dash=True)
    _chain(f, m, [(8 * t + 4 * t * t, 16 * t - 16 * t * t) for t in [k / 60 for k in range(61)]], "path", 2.8)
    f.line(*m(1, 2), *m(6, 6), "done", 2)
    for x, y in ((5, 4), (8.25, 3)):
        f.dot(*m(x, y), "path", 4.5)
    f.dot(*m(1, 2), "done", 5)
    f.dot(*m(6, 6), "done", 5)
    f.dot(*m(2.25, 3), "warn", 5.5)
    for (x, y), name, dx, anchor in (((0, 0), "P0", -10, "end"), ((4, 8), "P1", -10, "end"), ((12, 0), "P2", 10, "start")):
        f.dot(*m(x, y), "ink", 5)
        f.text(m(x, y)[0] + dx, m(x, y)[1] + 4, name, "ink", 13.5, anchor, bold=True)
    f.text(m(1, 2)[0] - 10, m(1, 2)[1] + 2, "A", "done", 13.5, "end", bold=True)
    f.text(m(6, 6)[0] + 10, m(6, 6)[1] - 4, "B", "done", 13.5, "start", bold=True)
    f.text(m(2.25, 3)[0] + 12, m(2.25, 3)[1] + 18, "t = 0.25", "warn", 12.5, "start", bold=True)
    f.text(m(5, 4)[0], m(5, 4)[1] + 20, "t = 0.5", "path", 12, bold=True)
    f.text(m(8.25, 3)[0] - 34, m(8.25, 3)[1] + 30, "t = 0.75", "path", 12, bold=True)
    return f


@figure("pol-cycloid")
def _():
    f = Fig(660, 280, "A wheel rolls to the right along a road and is drawn at five moments: at the start, after a quarter turn, a half turn, three quarters of a turn and a full turn. A pebble on the rim is marked each time. It starts on the road, rises, is at the top of the wheel after half a turn, and comes down to the road again after a full turn. A curve through the five places of the pebble makes one arch. The distance along the road between the two places where the pebble touches it is 2.199 metres.")
    m = _map(118, 222, 160)
    f.line(40, 222, 632, 222, "ink", 2)
    arch = [(0.35 * (a - math.sin(a)), 0.35 * (1 - math.cos(a))) for a in [k * math.pi / 60 for k in range(121)]]
    _chain(f, m, arch, "path", 2.8)
    names = ["start", "¼ turn", "½ turn", "¾ turn", "full turn"]
    for k in range(5):
        a = k * math.pi / 2
        hub = (0.35 * a, 0.35)
        peb = (0.35 * (a - math.sin(a)), 0.35 * (1 - math.cos(a)))
        f.circle(*m(*hub), 0.35 * 160, "muted", None, 1.3)
        f.line(*m(*hub), *m(*peb), "muted", 1.3)
        f.dot(*m(*hub), "muted", 3)
        f.dot(*m(*peb), "warn", 5.5)
        f.text(m(*hub)[0], 96, names[k], "muted", 12)
    f.brace(m(0, 0)[0], m(2.199, 0)[0], 232, "2.199 m", "warn")
    return f


@figure("pol-hough")
def _():
    f = Fig(660, 310, "Two drawings. Left: six dots in the plane. Four of them lie on one straight line that falls from the upper left to the lower right. A short line from the origin meets that line at a right angle. It points to 45 degrees and has the length 4.243. Right: a graph with the angle from 0 to 180 degrees along the bottom and rho up the side. Six waves are drawn, one for each dot. Four of the waves pass through one common point, at 45 degrees and 4.243, which is marked. The other two waves pass that angle at other heights.")
    m = _map(46, 262, 34)
    f.line(*m(0, 0), *m(6.9, 0), "muted", 1.2, arrow=True)
    f.line(*m(0, 0), *m(0, 6.9), "muted", 1.2, arrow=True)
    for v in (2, 4, 6):
        f.text(m(v, 0)[0], m(v, 0)[1] + 16, str(v), "muted", 11)
        f.text(m(0, v)[0] - 8, m(0, v)[1] + 4, str(v), "muted", 11, "end")
    f.line(*m(-0.3, 6.3), *m(6.3, -0.3), "path", 2)
    f.line(*m(0, 0), *m(3, 3), "done", 2.2)
    _foot(f, m(3, 3), m(6, 0), m(0, 6), 9, "done")
    f.arc(*m(0, 0), 30, 0, 45, "done", 1.4)
    f.text(m(0, 0)[0] + 48, m(0, 0)[1] - 12, "45°", "done", 12, bold=True)
    f.text(m(1.5, 1.5)[0] - 10, m(1.5, 1.5)[1] - 8, "4.243", "done", 12, "end", bold=True)
    for x, y in ((1, 5), (2, 4), (4, 2), (5, 1)):
        f.dot(*m(x, y), "path", 5)
    for x, y in ((0, 1), (4, 5)):
        f.dot(*m(x, y), "compare", 5)
    ax = Axes(f, (346, 30, 280, 218), (0, 180), (-8, 8), grid=(45, 2), ticks=(45, 2), xname="", yname="", tick_labels=False)
    _own_ticks(ax, (0, 45, 90, 135, 180), (-6, -4, -2, 2, 4, 6), -8, 0, unit="°")
    for x, y in ((0, 1), (4, 5)):
        ax.plot(lambda t, x=x, y=y: x * _cos(t) + y * _sin(t), "compare", 1.8, domain=(0, 180))
    for x, y in ((1, 5), (2, 4), (4, 2), (5, 1)):
        ax.plot(lambda t, x=x, y=y: x * _cos(t) + y * _sin(t), "path", 2, domain=(0, 180))
    ax.dot(45, 4.2426, "warn")
    ax.label(60, 7.25, "(45°, 4.243)", "warn", 12, "start", bold=True)
    f.text(486, 290, "direction θ of the normal", "muted", 12)
    f.text(358, 24, "ρ", "muted", 13, "start")
    return f


# -- 6.14 small angles ---------------------------------------------------------


def _arc_pts(m, r, a0, a1, steps=48):
    """Screen points on the circle of radius r round the plane's origin, from a0 to a1 degrees."""
    return [m(r * _cos(a0 + (a1 - a0) * k / steps), r * _sin(a0 + (a1 - a0) * k / steps)) for k in range(steps + 1)]


def _sub(f, x, y, base, sub, colour="ink", size=14):
    """A letter with a small letter set low behind it."""
    f.text(x, y, base, colour, size, bold=True)
    f.text(x + size * 0.52, y + size * 0.3, sub, colour, size * 0.72, "start", bold=True)


@figure("sma-tools")
def _():
    f = Fig(660, 236, "Two drawings of the same thin right triangle, with its angle of half a degree drawn much larger. Left, the laser level: a level line runs 4 metres to a wall, the tilted beam leaves it at half a degree, and the short upright side at the wall is marked as 34.9 millimetres too high. Right, the tape measure: the level side from wall to wall is 4000 millimetres, and the tilted tape along the long sloping side reads 4000.15 millimetres.")
    # the level
    f.text(145, 26, "laser level", "ink", 13.5, bold=True)
    f.line(260, 78, 260, 196, "ink", 3)
    f.line(30, 180, 260, 180, "muted", 1.6, dash=True)
    f.line(30, 180, 260, 125, "path", 2.6)
    f.line(260, 180, 260, 125, "warn", 5)
    f.arc(30, 180, 120, 0, 13.45, "ink", 1.3)
    f.text(168, 169, "0.5°", "ink", 12.5, bold=True)
    f.text(270, 146, "34.9 mm", "warn", 13, "start", bold=True)
    f.text(270, 162, "too high", "warn", 12, "start")
    f.brace(30, 260, 190, "4 m", "muted")
    f.dot(30, 180, "path", 4)
    # the tape
    f.text(485, 26, "tape measure", "ink", 13.5, bold=True)
    f.line(370, 78, 370, 196, "ink", 3)
    f.line(600, 78, 600, 196, "ink", 3)
    f.line(370, 180, 600, 180, "muted", 1.6, dash=True)
    f.line(370, 180, 600, 125, "warn", 5)
    f.arc(370, 180, 120, 0, 13.45, "ink", 1.3)
    f.text(508, 169, "0.5°", "ink", 12.5, bold=True)
    f.text(470, 128, "tape: 4000.15 mm", "warn", 13, bold=True)
    f.brace(370, 600, 190, "wall to wall: 4000 mm", "muted")
    return f


@figure("sma-circle")
def _():
    f = Fig(660, 330, "A part of the unit circle with centre O. The point A lies at (1, 0). The point P lies on the circle at the angle x. An upright line touches the circle at A, and the ray from O through P meets it at T. Four lengths are marked: the height of P above the axis, called sine x; the arc from A to P, called x; the piece of the touching line from A to T, called tangent x; and the short piece of the axis between the foot of the height and A, called 1 minus cosine x.")
    m = _map(150, 292, 290)
    x = 32
    c, s, t = _cos(x), _sin(x), _tan(x)
    f.line(*m(0, 0), *m(1.3, 0), "muted", 1.2)
    f.poly(_arc_pts(m, 1, -4, 60), "ink", None, 1.6)
    f.line(*m(1, -0.04), *m(1, 0.84), "muted", 1.2)
    f.line(*m(0, 0), *m(1.14, 1.14 * t), "muted", 1.2)
    f.line(*m(c, 0), *m(1, 0), "done", 5)
    f.line(*m(c, 0), *m(c, s), "path", 3.4)
    f.poly(_arc_pts(m, 1, 0, x), "warn", None, 4)
    f.line(*m(1, 0), *m(1, t), "compare", 3.4)
    f.arc(*m(0, 0), 62, 0, x, "ink", 1.3)
    f.text(*_at(*m(0, 0), 80, x / 2), "*x*", "ink", 14, bold=True)
    for p, name, dx, dy in (((0, 0), "O", -12, 14), ((1, 0), "A", 12, 14), ((c, s), "P", -15, -1), ((1, t), "T", 13, -6)):
        f.dot(*m(*p), "ink", 3.6)
        f.text(m(*p)[0] + dx, m(*p)[1] + dy, name, "ink", 13)
    f.text(m(c, s / 2)[0] - 10, m(c, s / 2)[1], "sin *x*", "path", 13.5, "end", bold=True)
    f.text(m(0.912, 0.25)[0], m(0.912, 0.25)[1], "*x*", "warn", 14.5, bold=True)
    f.text(m(1, t / 2)[0] + 12, m(1, t / 2)[1], "tan *x*", "compare", 13.5, "start", bold=True)
    f.text(m(c, 0)[0] + 2, m(c, 0)[1] + 20, "1 − cos *x*", "done", 13, "end", bold=True)
    return f


@figure("sma-squeeze")
def _():
    f = Fig(660, 250, "The same drawing three times: a slice of the unit circle with centre O, the point A at (1, 0), the point P on the circle and the point T above A on the touching line. In the first drawing the triangle O A P is shaded, with the area one half of sine x. In the second the slice of the disc between O A and O P is shaded, with the area one half of x. In the third the larger triangle O A T is shaded, with the area one half of tangent x. Each shaded shape contains the one before it.")
    x = 40
    c, s, t = _cos(x), _sin(x), _tan(x)
    names = (("triangle O A P", "area ½ sin *x*", "path"), ("slice O A P", "area ½ *x*", "warn"), ("triangle O A T", "area ½ tan *x*", "done"))
    for k, (name, area, colour) in enumerate(names):
        m = _map(34 + 214 * k, 188, 150)
        if k == 0:
            f.poly([m(0, 0), m(1, 0), m(c, s)], colour, colour, 1.2, closed=True)
        elif k == 1:
            f.poly([m(0, 0)] + _arc_pts(m, 1, 0, x), colour, colour, 1.2, closed=True)
        else:
            f.poly([m(0, 0), m(1, 0), m(1, t)], colour, colour, 1.2, closed=True)
        f.poly(_arc_pts(m, 1, 0, 52), "ink", None, 1.5)
        f.line(*m(0, 0), *m(1.08, 0), "ink", 1.4)
        f.line(*m(1, 0), *m(1, t + 0.07), "ink", 1.2)
        f.line(*m(0, 0), *m(1, t), "ink", 1.2)
        f.line(*m(1, 0), *m(c, s), "ink", 1.2)
        for p, letter, dx, dy in (((0, 0), "O", -10, 10), ((1, 0), "A", 10, 10), ((c, s), "P", -13, -2), ((1, t), "T", 11, -4)):
            f.text(m(*p)[0] + dx, m(*p)[1] + dy, letter, "ink", 12)
        f.text(m(0.5, 0)[0], 214, name, colour, 12.5, bold=True)
        f.text(m(0.5, 0)[0], 232, area, "ink", 12.5)
        if k < 2:
            f.text(m(1.28, 0)[0], 223, "inside", "muted", 12)
    return f


@figure("sma-cos")
def _():
    f = Fig(660, 300, "The graph of cosine x from minus 1.6 to 1.6 radians, an arch with its top at 1 above zero. A level dashed line at the height 1 touches the arch only at its top. A second arch, the graph of 1 minus x squared over 2, lies on the cosine near zero, can hardly be told from it up to about half a radian on each side, and then falls below it, reaching zero at 1.41 where the cosine is still 0.16.")
    ax = Axes(f, (60, 34, 540, 208), (-1.6, 1.6), (0, 1.2), grid=(0.4, 0.2), ticks=(0.4, 0.2), xname="", yname="", tick_labels=False)
    _own_ticks(ax, (-1.6, -1.2, -0.8, -0.4, 0.4, 0.8, 1.2, 1.6), (), 0, 0)
    for v in (0.2, 0.4, 0.6, 0.8, 1):
        ax.label(0, v, _minus(v), "muted", 11, "end", dx=-7, dy=-7 if v == 1 else 0)
    ax.seg(-1.6, 1, 1.6, 1, "done", 2.2, dash=True)
    ax.plot(lambda v: 1 - v * v / 2, "warn", 2.4, domain=(-1.4142, 1.4142))
    ax.plot(math.cos, "path", 2.8)
    ax.label(1.2, 0.44, "cos *x*", "path", 13, "start", dx=8, bold=True)
    ax.label(-0.62, 0.3, "1 − *x*² ⁄ 2", "warn", 13, "start", bold=True)
    ax.label(-1.1, 1, "the rule cos *x* ≈ 1", "done", 12.5, dy=-11, bold=True)
    f.text(330, 280, "angle *x*, in radians", "muted", 12)
    return f


@figure("sma-shelf")
def _():
    f = Fig(660, 236, "An alcove between two upright walls that are 1000 millimetres apart. A board of 1001 millimetres lies in it at a slant: its left end rests in the lower corner, and its right end touches the right wall 44.7 millimetres higher. The slant is drawn far larger than it is.")
    f.line(140, 40, 140, 204, "ink", 3.5)
    f.line(520, 40, 520, 204, "ink", 3.5)
    f.line(140, 190, 520, 190, "muted", 1.6, dash=True)
    f.line(140, 190, 520, 104, "path", 7)
    f.text(322, 122, "board: 1001 mm", "path", 13, bold=True)
    f.line(538, 190, 538, 104, "warn", 2.4)
    f.line(532, 190, 544, 190, "warn", 2)
    f.line(532, 104, 544, 104, "warn", 2)
    f.text(552, 147, "44.7 mm", "warn", 13, "start", bold=True)
    f.brace(140, 520, 200, "alcove: 1000 mm", "muted")
    return f


@figure("sma-chord")
def _():
    f = Fig(660, 300, "A slice of a circle with its centre at the bottom, the radius r and the angle x between its two straight sides. The arc at the top joins the ends of the two sides. A straight chord joins the same two ends below the arc. In the middle, a short upright stroke marks the height of the arc above the chord.")
    cx, cy, r = 330, 282, 222
    a0, a1 = 55, 125
    p0, p1 = _at(cx, cy, r, a0), _at(cx, cy, r, a1)
    f.line(cx, cy, *p0, "muted", 1.4)
    f.line(cx, cy, *p1, "muted", 1.4)
    f.line(*p0, *p1, "path", 3)
    f.poly([_at(cx, cy, r, a0 + (a1 - a0) * k / 40) for k in range(41)], "warn", None, 3.6)
    f.line(cx, p0[1], cx, cy - r, "done", 4.5)
    f.arc(cx, cy, 46, a0, a1, "ink", 1.3)
    f.text(cx, cy - 62, "*x*", "ink", 14, bold=True)
    f.text(*_at(cx, cy, r / 2 + 6, a0 - 6), "*r*", "muted", 14, bold=True)
    f.text(*_at(cx, cy, r + 16, 108), "arc", "warn", 13.5, bold=True)
    f.text(cx - 70, p0[1] + 15, "chord", "path", 13.5, bold=True)
    f.text(cx + 10, (p0[1] + cy - r) / 2 + 4, "height", "done", 13, "start", bold=True)
    f.dot(cx, cy, "ink", 3.6)
    return f


@figure("sma-budget")
def _():
    f = Fig(660, 226, "A bar chart of the largest angle at which each rule is good to 1 per cent. Sine x is about x: 14 degrees. Tangent x is about x: 9.9 degrees. Cosine x is about 1: 8.1 degrees. Cosine x is about 1 minus x squared over 2: 38 degrees.")
    rows = (("sin *x* ≈ *x*", 14, "14°"), ("tan *x* ≈ *x*", 9.9, "9.9°"), ("cos *x* ≈ 1", 8.1, "8.1°"), ("cos *x* ≈ 1 − *x*² ⁄ 2", 38, "38°"))
    x0, k = 200, 10
    for v in (0, 10, 20, 30, 40):
        f.line(x0 + k * v, 28, x0 + k * v, 184, "muted", 0.6)
        f.text(x0 + k * v, 197, f"{v}°", "muted", 11)
    for i, (name, value, shown) in enumerate(rows):
        y = 40 + 37 * i
        colour = "warn" if i == 3 else "path"
        f.rect(x0, y, k * value, 22, colour, "solid-" + colour, 0)
        f.text(x0 - 12, y + 11, name, "ink", 13, "end")
        f.text(x0 + k * value + 8, y + 11, shown, colour, 13, "start", bold=True)
    f.line(x0, 24, x0, 184, "ink", 1.5)
    f.text(x0 + 200, 215, "largest angle for an accuracy of 1%", "muted", 12)
    return f


@figure("sma-change")
def _():
    f = Fig(660, 350, "A part of the unit circle with centre O. A radius runs to the point P at the angle a, and a second radius to the point Q a little further round, at the angle a plus epsilon. The short arc from P to Q has the length epsilon and is nearly a straight stroke at right angles to the radius. A small right triangle hangs on that stroke: its upright side from P has the length epsilon times cosine a, and its level side to Q has the length epsilon times sine a. The angle between the upright side and the stroke is a.")
    m = _map(110, 330, 380)
    a, e = 28, 16
    p = (_cos(a), _sin(a))
    q = (_cos(a + e), _sin(a + e))
    f.line(*m(0, 0), *m(1.12, 0), "muted", 1.2)
    f.poly(_arc_pts(m, 1, 0, 54), "ink", None, 1.6)
    f.line(*m(0, 0), *m(*p), "ink", 1.8)
    f.line(*m(0, 0), *m(*q), "muted", 1.3)
    f.arc(*m(0, 0), 76, 0, a, "ink", 1.3)
    f.text(*_at(*m(0, 0), 94, a / 2), "*a*", "ink", 14, bold=True)
    f.arc(*m(0, 0), 150, a, a + e, "warn", 1.4)
    f.text(*_at(*m(0, 0), 168, a + e / 2), "*ε*", "warn", 14, bold=True)
    f.line(*m(*p), *m(p[0], q[1]), "path", 3.2)
    f.line(*m(p[0], q[1]), *m(*q), "done", 3.2)
    f.poly(_arc_pts(m, 1, a, a + e, 12), "warn", None, 4.2)
    _corner(f, *m(p[0], q[1]), -1, 0, 0, 1, 9)
    f.arc(*m(*p), 30, 90, 90 + a, "ink", 1.2)
    f.text(*_at(*m(*p), 43, 90 + a / 2), "*a*", "ink", 12.5, bold=True)
    f.dot(*m(*p), "ink", 3.8)
    f.dot(*m(*q), "ink", 3.8)
    f.text(m(*p)[0] + 14, m(*p)[1] + 8, "P", "ink", 13)
    f.text(m(*q)[0] - 15, m(*q)[1] + 3, "Q", "ink", 13)
    f.text(m(0, 0)[0] - 12, m(0, 0)[1] + 12, "O", "ink", 13)
    f.text(m(p[0], 0)[0] + 12, (m(*p)[1] + m(*q)[1]) / 2 - 6, "*ε* cos *a*", "path", 13.5, "start", bold=True)
    f.text((m(*p)[0] + m(*q)[0]) / 2 + 6, m(*q)[1] - 13, "*ε* sin *a*", "done", 13.5, bold=True)
    mid = m(_cos(a + e / 2), _sin(a + e / 2))
    f.text(mid[0] - 15, mid[1] + 9, "*ε*", "warn", 14.5, bold=True)
    return f


@figure("sma-price")
def _():
    f = Fig(660, 300, "A graph of the cost of one degree as a share of the tangent, in per cent, against the angle from 0 to 90 degrees. The curve of the first-order rule is a wide bowl: it comes down steeply from the left, is lowest at 45 degrees with 3.5 per cent, and rises steeply again towards 90 degrees. Five dots mark the true values of lesson 6.2: 20.1 per cent at 5 degrees, 5.5 at 20, 3.6 at 45, 5.7 at 70 and 25.1 at 85 degrees. The first four lie on the curve or just above it. The last one lies clearly above the curve, which passes 20.1 per cent there.")
    ax = Axes(f, (60, 30, 540, 208), (0, 90), (0, 30), grid=(10, 5), ticks=(10, 5), xname="", yname="", tick_labels=False)
    _degree_ticks(ax, (0, 10, 20, 30, 40, 50, 60, 70, 80, 90), 0, (5, 10, 15, 20, 25, 30), 0)
    ax.plot(lambda v: 3.4907 / _sin(2 * v), "path", 2.6, domain=(3.35, 86.65))
    for v, share, dx, anchor in ((5, 20.1, 9, "start"), (20, 5.5, 4, "start"), (45, 3.6, 0, "middle"), (70, 5.7, -4, "end"), (85, 25.1, -9, "end")):
        ax.dot(v, share, "warn")
        ax.label(v, share, f"{share}%", "warn", 12, anchor, dx=dx, dy=-13 if 10 < v < 80 else 0, bold=True)
    ax.label(45, 12, "the rule 2*ε* ⁄ sin 2*a*", "path", 13, bold=True)
    f.text(330, 280, "angle *a*", "muted", 12)
    f.text(84, 13, "cost of one degree, in %", "muted", 12, "start")
    return f


@figure("sma-horizon")
def _():
    f = Fig(660, 330, "A large circle for the Earth with its centre C. The eye stands a short way above the circle. A straight line of sight runs from the eye to the point where it just touches the circle, the horizon. The radius from C to the horizon makes a right angle with the line of sight. A second line runs from C through the surface up to the eye: its part inside the circle is a radius R, and the short part above the circle is the height h of the eye. The angle at C between the two lines from C is marked x, and the piece of the circle between the two lines is marked d.")
    cx, cy, r = 330, 312, 212
    th = 30
    eye = _at(cx, cy, r / _cos(th), 90 + th / 2)
    hor = _at(cx, cy, r, 90 - th / 2)
    foot = _at(cx, cy, r, 90 + th / 2)
    f.arc(cx, cy, r, 8, 172, "ink", 2)
    f.line(cx, cy, *hor, "muted", 1.5)
    f.line(cx, cy, *foot, "muted", 1.5)
    f.line(*foot, *eye, "warn", 4)
    f.line(*eye, *hor, "path", 2.8)
    ux, uy = (hor[0] - eye[0]) / math.hypot(hor[0] - eye[0], hor[1] - eye[1]), (hor[1] - eye[1]) / math.hypot(hor[0] - eye[0], hor[1] - eye[1])
    f.line(*hor, hor[0] + 70 * ux, hor[1] + 70 * uy, "path", 1.4, dash=True)
    _corner(f, *hor, -ux, -uy, (cx - hor[0]) / r, (cy - hor[1]) / r, 10)
    f.arc(cx, cy, 54, 90 - th / 2, 90 + th / 2, "ink", 1.3)
    f.text(cx, cy - 70, "*x*", "ink", 14, bold=True)
    f.dot(cx, cy, "ink", 3.8)
    f.dot(*eye, "path", 4.2)
    f.dot(*hor, "path", 4.2)
    f.text(cx + 14, cy + 2, "C", "ink", 13)
    f.text(eye[0] - 12, eye[1] - 8, "eye", "path", 13, "end", bold=True)
    f.text(hor[0] + 14, hor[1] - 12, "horizon", "path", 13, "start", bold=True)
    f.text(foot[0] - 12, (foot[1] + eye[1]) / 2 + 2, "*h*", "warn", 14, "end", bold=True)
    f.text(*_at(cx, cy, r / 2, 90 + th / 2 + 6), "*R*", "muted", 14, bold=True)
    f.text(*_at(cx, cy, r / 2, 90 - th / 2 - 6), "*R*", "muted", 14, bold=True)
    f.arc(cx, cy, r, 90 - th / 2, 90 + th / 2, "done", 4)
    f.text(cx + 8, cy - r + 22, "*d*", "done", 14, bold=True)
    f.text(*_at(cx, cy, r + 20, 34), "sea", "muted", 12.5)
    return f


@figure("sma-pool")
def _():
    f = Fig(660, 330, "A pool seen from the side, 2.00 metres deep. A coin lies on the bottom, and a dashed upright line runs through it. A ray leaves the coin at an angle to the upright line and reaches the surface some way to the right. There it bends further away from the upright and goes on through the air to an eye. A dashed line continues the ray in the air straight back down into the water. It meets the upright line through the coin clearly above the coin, at a hollow dot that marks where the coin seems to lie.")
    top, bottom, cxn = 116, 286, 210
    tw, ta = 28.90, 40
    sx = cxn + (bottom - top) * _tan(tw)
    f.rect(40, top, 580, bottom - top, "path", "path", 0)
    f.line(40, top, 620, top, "path", 2.2)
    f.line(40, bottom, 620, bottom, "ink", 3)
    f.line(cxn, bottom, cxn, 40, "muted", 1.3, dash=True)
    f.line(sx, top + 62, sx, 40, "muted", 1.3, dash=True)
    f.line(cxn, bottom, sx, top, "warn", 2.8)
    ex, ey = sx + 112 * _sin(ta), top - 112 * _cos(ta)
    f.line(sx, top, ex, ey, "warn", 2.8, arrow=True)
    ay = top + (sx - cxn) / _tan(ta)
    f.line(sx, top, cxn, ay, "warn", 1.6, dash=True)
    f.arc(cxn, bottom, 38, 90 - tw, 90, "ink", 1.3)
    _sub(f, *_at(cxn, bottom, 58, 90 - tw - 17), "*θ*", "w")
    f.arc(sx, top, 46, 90 - ta, 90, "ink", 1.3)
    _sub(f, *_at(sx, top, 62, 90 - ta / 2), "*θ*", "a")
    f.dot(cxn, bottom, "ink", 5.5)
    f.hollow(cxn, ay, "warn", 5.5)
    f.text(cxn, bottom + 18, "coin", "ink", 13, bold=True)
    f.text(cxn - 12, ay, "seems to lie here", "warn", 13, "end", bold=True)
    f.text(ex + 10, ey - 4, "to the eye", "warn", 13, "start", bold=True)
    f.line(70, top, 70, bottom, "ink", 1.4)
    f.line(64, top, 76, top, "ink", 1.4)
    f.line(64, bottom, 76, bottom, "ink", 1.4)
    f.text(80, top + 38, "2.00 m", "ink", 12.5, "start")
    f.text(590, top - 16, "air", "muted", 12.5)
    f.text(586, top + 18, "water", "path", 12.5)
    return f


@figure("sma-rail")
def _():
    f = Fig(660, 216, "A straight level line, the chord, 1000 metres long. Above it an arc joins the same two end points and is 1000.012 metres long. An upright stroke in the middle marks the height of the arc above the chord. The arc is drawn far higher than it is.")
    half, sag = 270, 70
    rad = (half * half + sag * sag) / (2 * sag)
    cy = 170 - sag + rad
    phi = math.degrees(math.asin(half / rad))
    f.poly([_at(330, cy, rad, 90 - phi + 2 * phi * k / 60) for k in range(61)], "warn", None, 3.4)
    f.line(60, 170, 600, 170, "path", 3)
    f.line(330, 170, 330, 170 - sag, "done", 4.5)
    f.dot(60, 170, "ink", 4)
    f.dot(600, 170, "ink", 4)
    f.text(330, 82, "the rail, as an arc: 1000.012 m", "warn", 13, bold=True)
    f.text(342, 140, "height", "done", 13, "start", bold=True)
    f.brace(60, 600, 180, "the same rail when it was straight: 1000 m", "path")
    return f


@figure("sma-pendulum")
def _():
    f = Fig(660, 346, "A pendulum: a rod of length L hangs from a fixed point and carries a weight at its lower end. The rod stands at the angle theta to a dashed upright line through the fixed point. A dashed arc shows the path of the weight. An arrow straight down from the weight is its weight. It is split into two dashed parts at a right angle: one along the rod, and one along the path, back towards the lowest point. The part along the path is drawn as a solid arrow.")
    px, py, rod, th = 330, 36, 200, 28
    bx, by = px + rod * _sin(th), py + rod * _cos(th)
    f.line(px - 46, py, px + 46, py, "ink", 3)
    f.line(px, py, px, py + rod + 44, "muted", 1.3, dash=True)
    f.poly([(px + rod * _sin(v), py + rod * _cos(v)) for v in range(-40, 41, 2)], "muted", None, 1.3, dash=True)
    f.line(px, py, bx, by, "ink", 2.4)
    w = 108
    f.line(bx, by, bx, by + w, "ink", 2.4, arrow=True)
    tx, ty = bx - w * _sin(th) * _cos(th), by + w * _sin(th) * _sin(th)
    rx, ry = bx + w * _cos(th) * _sin(th), by + w * _cos(th) * _cos(th)
    f.line(bx, by, rx, ry, "muted", 1.4, dash=True)
    f.line(tx, ty, bx, by + w, "muted", 1.2, dash=True)
    f.line(rx, ry, bx, by + w, "muted", 1.2, dash=True)
    f.line(bx, by, tx, ty, "warn", 3.2, arrow=True)
    f.arc(px, py, 64, 270, 270 + th, "ink", 1.3)
    f.text(*_at(px, py, 82, 270 + th / 2), "*θ*", "ink", 14, bold=True)
    f.arc(bx, by, 40, 270, 270 + th, "ink", 1.2)
    f.text(*_at(bx, by, 54, 270 + th / 2), "*θ*", "ink", 12.5, bold=True)
    f.circle(bx, by, 10, "ink", "solid-muted", 1.5)
    f.text((px + bx) / 2 + 14, (py + by) / 2 - 6, "*L*", "ink", 14, bold=True)
    f.text(bx - 10, by + w + 12, "weight", "ink", 13, "end", bold=True)
    f.text(tx - 12, ty + 8, "pull along the path", "warn", 13, "end", bold=True)
    return f


@figure("sma-sixty")
def _():
    f = Fig(660, 216, "A level arrow shows the planned track. From its starting point a second line, the path that was flown, leaves at the angle theta and is 60 nautical miles long. From the end of that path an upright stroke runs down to the planned track. It is the distance off track.")
    ax0, ay0, th, run = 60, 176, 14, 520
    cx, cy = ax0 + run * _cos(th), ay0 - run * _sin(th)
    f.line(ax0, ay0, 624, ay0, "ink", 2, arrow=True)
    f.line(ax0, ay0, cx, cy, "path", 2.8)
    f.line(cx, cy, cx, ay0, "warn", 4)
    _corner(f, cx, ay0, -1, 0, 0, -1, 10)
    f.arc(ax0, ay0, 110, 0, th, "ink", 1.3)
    f.text(*_at(ax0, ay0, 128, th / 2), "*θ*", "ink", 14, bold=True)
    f.dot(ax0, ay0, "ink", 4)
    f.dot(cx, cy, "path", 5)
    f.text(300, 92, "flown: 60 nautical miles", "path", 13, bold=True)
    f.text(330, ay0 + 18, "planned track", "ink", 13)
    f.text(cx + 12, (cy + ay0) / 2, "off track", "warn", 13, "start", bold=True)
    return f


@figure("sma-mirror")
def _():
    f = Fig(660, 310, "A hollow mirror drawn as an arc at the right, a part of a circle with the centre C on a level axis. A ray comes in from the left, parallel to the axis at the height h above it, and hits the mirror at P. A dashed radius joins C and P. The ray is thrown back down to the left and crosses the axis at F, a little nearer to the mirror than the point halfway between C and the mirror, which is marked by a hollow dot. Three equal angles are marked theta: at C between the axis and the radius, and at P on both sides of the radius.")
    cx, cy, rad, th = 196, 166, 360, 22
    px, py = cx + rad * _cos(th), cy - rad * _sin(th)
    fx = cx + rad / (2 * _cos(th))
    f.line(40, cy, 630, cy, "muted", 1.3)
    f.arc(cx, cy, rad, -22, 24.5, "ink", 4)
    f.line(cx, cy, px, py, "muted", 1.5, dash=True)
    f.line(56, py, 300, py, "path", 2.6, arrow=True)
    f.line(300, py, px, py, "path", 2.6)
    ux, uy = (fx - px) / math.hypot(fx - px, cy - py), (cy - py) / math.hypot(fx - px, cy - py)
    f.line(px, py, px + 120 * ux, py + 120 * uy, "path", 2.6, arrow=True)
    f.line(px + 120 * ux, py + 120 * uy, fx + 66 * ux, cy + 66 * uy, "path", 2.6)
    f.arc(cx, cy, 70, 0, th, "ink", 1.3)
    f.text(*_at(cx, cy, 88, th / 2), "*θ*", "ink", 14, bold=True)
    f.arc(px, py, 64, 180, 180 + th, "ink", 1.3)
    f.text(*_at(px, py, 82, 180 + th / 2), "*θ*", "ink", 13, bold=True)
    f.arc(px, py, 52, 180 + th, 180 + 2 * th, "ink", 1.3)
    f.text(*_at(px, py, 70, 180 + 1.5 * th), "*θ*", "ink", 13, bold=True)
    f.line(110, cy, 110, py, "warn", 2.2)
    f.line(104, cy, 116, cy, "warn", 1.8)
    f.line(104, py, 116, py, "warn", 1.8)
    f.text(98, (cy + py) / 2, "*h*", "warn", 14, "end", bold=True)
    f.dot(cx, cy, "ink", 4)
    f.dot(px, py, "ink", 4)
    f.dot(fx, cy, "path", 4.5)
    f.hollow(cx + rad / 2, cy, "ink", 4)
    f.text(cx, cy + 16, "C", "ink", 13)
    f.text(px + 14, py - 6, "P", "ink", 13)
    f.text(fx + 10, cy + 16, "F", "path", 13, bold=True)
    f.text(cx + rad / 2 - 8, cy - 14, "halfway", "muted", 12, "end")
    f.text(*_at(cx, cy, rad * 0.55, th + 5), "*R*", "muted", 14, bold=True)
    f.text(cx + rad + 14, cy + 62, "mirror", "ink", 12.5, "start")
    return f


@figure("sma-radar")
def _():
    f = Fig(660, 240, "A road seen from above, with a car that drives to the right. A radar gun stands ahead of the car and 4 metres to the side of its lane. A dashed line joins the car and the gun and makes the angle theta with the road. An arrow along the road shows the speed v of the car. A shorter arrow along the dashed line shows the part of the speed that points at the gun, v times cosine theta. A dashed stroke joins the tips of the two arrows at a right angle to the dashed line.")
    y0, gx, gy = 176, 548, 46
    f.line(30, y0 - 22, 630, y0 - 22, "muted", 1.4)
    f.line(30, y0 + 22, 630, y0 + 22, "muted", 1.4)
    f.rect(96, y0 - 11, 50, 22, "ink", "solid-muted", 1.5, r=5)
    sx = 146
    th = math.degrees(math.atan2(y0 - gy, gx - sx))
    f.line(sx, y0, gx, gy, "muted", 1.4, dash=True)
    f.line(gx, gy, gx, y0, "muted", 1.2, dash=True)
    v = 150
    f.line(sx, y0, sx + v, y0, "ink", 2.8, arrow=True)
    cxp, cyp = sx + v * _cos(th) * _cos(th), y0 - v * _cos(th) * _sin(th)
    f.line(sx + v, y0, cxp, cyp, "muted", 1.2, dash=True)
    f.line(sx, y0, cxp, cyp, "warn", 3.2, arrow=True)
    f.arc(sx, y0, 84, 0, th, "ink", 1.3)
    f.text(*_at(sx, y0, 104, th / 2), "*θ*", "ink", 14, bold=True)
    f.circle(gx, gy, 8, "ink", "solid-warn", 1.5)
    f.text(gx + 14, gy - 2, "radar gun", "ink", 13, "start", bold=True)
    f.text(gx + 10, (gy + y0) / 2, "4 m", "muted", 12.5, "start")
    f.text(sx + v / 2 + 30, y0 + 12, "*v*", "ink", 14, bold=True)
    f.text(sx + 62, y0 - 62, "*v* cos *θ*", "warn", 13.5, bold=True)
    f.text(121, y0 + 34, "car", "ink", 12.5)
    return f


@figure("sma-spiral")
def _():
    f = Fig(660, 330, "A dashed circle round a centre, and on it a starting point at the right. From there a chain of 32 short straight strokes runs once round the centre, counter-clockwise. Each stroke stands at a right angle to the line from the centre to its starting point. The chain leaves the circle at once and winds outwards: after one full turn it ends almost twice as far from the centre as it started.")
    m = _map(318, 172, 68)
    f.circle(*m(0, 0), 68, "muted", None, 1.4, dash=True)
    pts = [(1.0, 0.0)]
    for _k in range(32):
        x, y = pts[-1]
        pts.append((x - 0.2 * y, y + 0.2 * x))
    for p in pts[:3]:
        f.line(*m(0, 0), *m(*p), "muted", 1.1)
    _chain(f, m, pts, "path", 2.4)
    for p in pts:
        f.dot(*m(*p), "path", 2.6)
    _corner(f, *m(1, 0), -1, 0, 0, -1, 8)
    f.dot(*m(0, 0), "ink", 3.6)
    f.dot(*m(*pts[0]), "warn", 4.5)
    f.dot(*m(*pts[-1]), "warn", 4.5)
    f.text(m(1, 0)[0] - 8, m(1, 0)[1] + 15, "start", "warn", 13, "end", bold=True)
    f.text(m(*pts[-1])[0] + 12, m(*pts[-1])[1] + 4, "after one turn", "warn", 13, "start", bold=True)
    f.text(m(-0.05, -0.5)[0], m(-0.05, -0.5)[1], "the circle", "muted", 12)
    return f


@figure("sma-polygons")
def _():
    f = Fig(660, 300, "A circle with a regular hexagon inside it, whose six corners lie on the circle, and a larger regular hexagon outside it, whose six sides touch the circle. From the centre, two lines run to neighbouring corners of the outer hexagon and one line between them runs to the point where the outer side touches the circle. The angle between that middle line and either neighbour is 30 degrees. A list at the right gives the three lengths for a circle of diameter 1: inner hexagon 3, circle 3.1416, outer hexagon 3.4641.")
    cx, cy, r = 250, 150, 108
    big = r / _cos(30)
    f.poly([_at(cx, cy, big, 60 * k) for k in range(6)], "warn", None, 2.4, closed=True)
    f.circle(cx, cy, r, "path", None, 2.6)
    f.poly([_at(cx, cy, r, 60 * k) for k in range(6)], "done", None, 2.4, closed=True)
    f.line(cx, cy, *_at(cx, cy, big, 0), "muted", 1.2)
    f.line(cx, cy, *_at(cx, cy, big, 60), "muted", 1.2)
    f.line(cx, cy, *_at(cx, cy, r, 30), "muted", 1.2, dash=True)
    f.arc(cx, cy, 44, 0, 30, "ink", 1.3)
    f.text(*_at(cx, cy, 62, 14), "30°", "ink", 12, bold=True)
    f.dot(cx, cy, "ink", 3.6)
    f.text(430, 104, "inner hexagon: 6 sin 30° = 3", "done", 13, "start", bold=True)
    f.text(430, 150, "circle: π = 3.1416", "path", 13, "start", bold=True)
    f.text(430, 196, "outer hexagon: 6 tan 30° = 3.4641", "warn", 13, "start", bold=True)
    return f


@figure("sma-square")
def _():
    f = Fig(660, 336, "A dashed square, the path that the robot was told to drive, counter-clockwise from its lower left corner. A solid path of four straight sides starts at the same corner. Its first side lies on the lower side of the square. At each corner the solid path turns a little less than a quarter turn, by 90 degrees minus alpha, so each of its later sides leans further away from the square. The solid path ends to the left of the starting corner and above it. Its corners are labelled x1 y1 to x4 y4, and the small angle alpha is marked between the second side of the square and the second side of the path.")
    sx, sy, side, al = 214, 286, 190, 8
    f.poly([(sx, sy), (sx + side, sy), (sx + side, sy - side), (sx, sy - side)], "muted", None, 1.5, closed=True, dash=True)
    pts = [(sx, sy)]
    for k in range(4):
        x, y = pts[-1]
        pts.append((x + side * _cos(k * (90 - al)), y - side * _sin(k * (90 - al))))
    for k in range(4):
        f.line(*pts[k], *pts[k + 1], "path", 2.8, arrow=True)
    f.line(pts[1][0], pts[1][1], pts[1][0] + 56, pts[1][1], "muted", 1.2, dash=True)
    f.arc(*pts[1], 30, 0, 90 - al, "ink", 1.3)
    f.text(pts[1][0] + 62, pts[1][1] - 26, "turn: 90° − *α*", "ink", 13, "start", bold=True)
    f.arc(*pts[1], 96, 90 - al, 90, "warn", 1.6)
    f.text(pts[1][0] + 30, pts[1][1] - 100, "*α*", "warn", 14, bold=True)
    for p in pts:
        f.dot(*p, "path", 4.2)
    f.text(sx - 10, sy + 16, "start", "ink", 13, "end", bold=True)
    f.text(pts[1][0] + 10, pts[1][1] + 16, "(*x*₁, *y*₁)", "path", 13, "start")
    f.text(pts[2][0] + 12, pts[2][1] - 2, "(*x*₂, *y*₂)", "path", 13, "start")
    f.text(pts[3][0] - 4, pts[3][1] - 16, "(*x*₃, *y*₃)", "path", 13)
    f.text(pts[4][0] - 12, pts[4][1] - 2, "end: (*x*₄, *y*₄)", "path", 13, "end", bold=True)
    f.text(sx + side / 2, sy - side / 2, "the square", "muted", 12.5)
    f.text(sx + side / 2, sy - side / 2 + 17, "that was planned", "muted", 12.5)
    return f


# ---------------------------------------------------------------- mixed practice


@figure("mix6-truss")
def _():
    f = Fig(660, 262, "A roof truss drawn as a triangle. A long rafter of 5.2 metres rises from the left end of a level tie beam to the ridge, and a short rafter of 3.9 metres comes down from the ridge to the right end of the tie beam. The angle between the rafters at the ridge is 105 degrees. The length of the tie beam carries a question mark.")
    m = _map(78, 222, 70)
    a, b = m(0, 0), m(7.263, 0)
    c = m(5.2 * _cos(31.24), 5.2 * _sin(31.24))
    f.poly([a, c, b], "path", None, 5)
    f.line(a[0], a[1], b[0], b[1], "ink", 5)
    _mark(f, c, a, b, 26, "105°", "warn", 13.5, 20)
    f.text((a[0] + c[0]) / 2 - 14, (a[1] + c[1]) / 2 - 10, "5.2 m", "path", 13.5, "end", bold=True)
    f.text((c[0] + b[0]) / 2 + 16, (c[1] + b[1]) / 2 - 8, "3.9 m", "path", 13.5, "start", bold=True)
    f.text((a[0] + b[0]) / 2, a[1] + 24, "tie beam: ?", "ink", 13.5, bold=True)
    f.text(c[0], c[1] - 14, "ridge", "muted", 12.5)
    return f


@figure("mix6-hiker")
def _():
    f = Fig(660, 330, "The hiker stands at the left end of a level line of sight to the hut. The summit lies 7.0 kilometres away, up and to the right, 35 degrees above that line. A thin arc of radius 5.0 kilometres round the summit crosses the line of sight twice, 2.75 kilometres and 8.71 kilometres from the hiker. Each crossing is a possible place of the hut, and each makes a triangle with the hiker and the summit.")
    m = _map(66, 246, 56)
    p, s = m(0, 0), m(7 * _cos(35), 7 * _sin(35))
    h1, h2 = m(8.714, 0), m(2.754, 0)
    f.line(p[0], p[1], h1[0] + 52, p[1], "muted", 1.4, dash=True)
    f.arc(s[0], s[1], 5 * 56, 214, 326, "muted", 1.4)
    f.poly([p, s, h1], "path", "path", 2.4, True)
    f.poly([p, s, h2], "done", "done", 2.4, True)
    f.line(p[0], p[1], s[0], s[1], "ink", 2.8)
    _mark(f, p, h1, s, 44, "35°", "warn", 13, 19)
    f.text((p[0] + s[0]) / 2 - 12, (p[1] + s[1]) / 2 - 10, "7.0 km", "ink", 13, "end", bold=True)
    f.text((s[0] + h1[0]) / 2 + 14, (s[1] + h1[1]) / 2 - 6, "5.0 km", "path", 13, "start", bold=True)
    f.text(s[0] + 0.62 * (h2[0] - s[0]) + 12, s[1] + 0.62 * (h2[1] - s[1]) + 4, "5.0 km", "done", 13, "start", bold=True)
    for q, colour in ((p, "ink"), (s, "ink"), (h1, "path"), (h2, "done")):
        f.dot(q[0], q[1], colour, 5)
    f.text(p[0] - 8, p[1] - 12, "hiker", "ink", 13, "end", bold=True)
    f.text(s[0], s[1] - 13, "summit", "ink", 13, bold=True)
    f.text(h1[0] + 12, h1[1] - 10, "hut?", "path", 13, "start", bold=True)
    f.text(h2[0] - 4, h2[1] - 12, "hut?", "done", 13, "end", bold=True)
    f.brace(p[0], h2[0], p[1] + 12, "2.75 km", "done", True, 12.5)
    f.brace(p[0], h1[0], p[1] + 46, "8.71 km", "path", True, 12.5)
    return f


@figure("mix6-eight")
def _():
    f = Fig(660, 330, "A figure of eight lying on its side, drawn in a grid from minus 1 to 1 in both directions. It has a loop on the right and a loop on the left, and the two loops meet at the origin. Eight dots mark the point at t = 0, a quarter of pi, half of pi and so on. The point starts at the origin, climbs to its highest place at x = 0.707, turns at x = 1, passes its lowest place and returns to the origin at t = pi. Then it draws the left loop in the same way.")
    ax = Axes(f, (150, 36, 380, 262), (-1.35, 1.35), (-1.3, 1.3), grid=0.5, ticks=0.5)
    pts = [(ax.X(math.sin(math.radians(a))), ax.Y(math.sin(math.radians(2 * a)))) for a in range(0, 361, 2)]
    f.poly(pts, "path", None, 2.8)
    marks = [
        (45, "π ⁄ 4", 10, -12, "start"),
        (90, "π ⁄ 2", 10, -10, "start"),
        (135, "3π ⁄ 4", 10, 18, "start"),
        (225, "5π ⁄ 4", -10, -12, "end"),
        (270, "3π ⁄ 2", -10, -10, "end"),
        (315, "7π ⁄ 4", -10, 20, "end"),
    ]
    for a, s, dx, dy, anchor in marks:
        x, y = math.sin(math.radians(a)), math.sin(math.radians(2 * a))
        ax.dot(x, y, "warn", s, dx, dy, anchor, 12.5)
    ax.dot(0, 0, "warn", "t = 0 and π", -20, -9, "end", 12.5)
    for a in (20, 110, 200, 290):
        x0, y0 = math.sin(math.radians(a)), math.sin(math.radians(2 * a))
        x1, y1 = math.sin(math.radians(a + 4)), math.sin(math.radians(2 * a + 8))
        f.line(ax.X(x0), ax.Y(y0), ax.X(x1), ax.Y(y1), "path", 2.8, arrow=True)
    return f


@figure("mix6-tugs")
def _():
    f = Fig(660, 330, "A ship seen from above, pointing up the page. A dashed line runs straight ahead from its bow. An arrow labelled 30 kilonewtons leaves the bow 20 degrees to the left of the dashed line. A shorter arrow labelled 24 kilonewtons leaves the bow to the right of the line, and its angle to the line carries a question mark.")
    bx, by = 330, 236
    hull = [(bx, by), (bx + 24, by + 34), (bx + 24, by + 78), (bx - 24, by + 78), (bx - 24, by + 34)]
    f.poly(hull, "ink", "muted", 2, True)
    f.line(bx, by, bx, 18, "muted", 1.4, dash=True)
    f.text(bx + 8, 26, "the line", "muted", 12.5, "start")
    a = _at(bx, by, 180, 110)
    b = _at(bx, by, 144, 90 - 25.31)
    _vec(f, (bx, by), a, "path", 3)
    _vec(f, (bx, by), b, "done", 3)
    f.arc(bx, by, 78, 90, 110, "path", 1.6)
    f.arc(bx, by, 62, 90 - 25.31, 90, "done", 1.6)
    f.text(*_at(bx, by, 96, 100), "20°", "path", 13, bold=True)
    f.text(*_at(bx, by, 80, 77), "?", "done", 14, bold=True)
    f.text(a[0] - 10, a[1] - 6, "first tug, 30 kN", "path", 13, "end", bold=True)
    f.text(b[0] + 10, b[1] - 6, "second tug, 24 kN", "done", 13, "start", bold=True)
    f.text(bx + 34, by + 62, "ship", "ink", 13, "start", bold=True)
    return f


@figure("mix6-pipe")
def _():
    f = Fig(660, 290, "A circle, the inside of a pipe in cross-section. The lowest part of the circle is filled with water up to a level surface. The radius of the pipe is marked 0.30 metres. The depth of the water at the middle is marked 0.15 metres, half of the radius.")
    cx, cy, r = 300, 142, 116
    water = [_at(cx, cy, r, a) for a in range(210, 331, 3)]
    f.poly(water, "path", "path", 0, True)
    f.circle(cx, cy, r, "ink", None, 3)
    w0, w1 = _at(cx, cy, r, 210), _at(cx, cy, r, 330)
    f.line(w0[0], w0[1], w1[0], w1[1], "path", 2.4)
    f.dot(cx, cy, "ink", 4)
    e = _at(cx, cy, r, 38)
    f.line(cx, cy, e[0], e[1], "ink", 1.6)
    _side(f, (cx, cy), e, "0.30 m", "ink", 14, 13)
    f.text(cx - 10, cy - 8, "centre", "muted", 12, "end")
    x = cx + 170
    f.line(x, w0[1], x, cy + r, "warn", 1.6)
    f.line(x - 7, w0[1], x + 7, w0[1], "warn", 1.6)
    f.line(x - 7, cy + r, x + 7, cy + r, "warn", 1.6)
    f.line(w1[0] + 6, w1[1], x - 12, w1[1], "muted", 1, dash=True)
    f.line(cx + 6, cy + r, x - 12, cy + r, "muted", 1, dash=True)
    f.text(x + 14, (w0[1] + cy + r) / 2 + 5, "0.15 m deep", "warn", 13, "start", bold=True)
    f.text(cx, w0[1] + 34, "water", "path", 13, bold=True)
    return f


def _belt(f, triangle):
    """Two pulleys and an open belt; with the right triangle through the centre of the small pulley if asked."""
    u = 300
    c1, c2 = (200, 150), (200 + 0.80 * u, 150)
    big, small = 0.30 * u, 0.10 * u
    al = math.degrees(math.asin(0.25))
    t1, t2 = _at(c1[0], c1[1], big, 90 - al), _at(c2[0], c2[1], small, 90 - al)
    b1, b2 = _at(c1[0], c1[1], big, al - 90), _at(c2[0], c2[1], small, al - 90)
    f.circle(c1[0], c1[1], big - 5, "muted", "muted", 1.2)
    f.circle(c2[0], c2[1], small - 5, "muted", "muted", 1.2)
    arc1 = [_at(c1[0], c1[1], big, 90 - al + (180 + 2 * al) * k / 60) for k in range(61)]
    arc2 = [_at(c2[0], c2[1], small, al - 90 + (180 - 2 * al) * k / 30) for k in range(31)]
    f.poly(arc1 + arc2, "path", None, 4, True)
    f.dot(c1[0], c1[1], "ink", 4)
    f.dot(c2[0], c2[1], "ink", 4)
    f.line(c1[0], c1[1], c2[0], c2[1], "ink", 1.4, dash=True)
    if not triangle:
        e1 = _at(c1[0], c1[1], big, 205)
        f.line(c1[0], c1[1], e1[0], e1[1], "ink", 1.6)
        _side(f, e1, c1, "0.30 m", "ink", 13, 12.5)
        e2 = _at(c2[0], c2[1], small, -40)
        f.line(c2[0], c2[1], e2[0], e2[1], "ink", 1.6)
        f.text(e2[0] + 10, e2[1] + 16, "0.10 m", "ink", 12.5, "start", bold=True)
        f.text((c1[0] + c2[0]) / 2 + 20, c1[1] + 18, "0.80 m", "ink", 12.5, bold=True)
        f.text((t1[0] + t2[0]) / 2 + 6, (t1[1] + t2[1]) / 2 - 18, "straight part", "path", 12.5, bold=True)
        f.text((b1[0] + b2[0]) / 2 + 6, (b1[1] + b2[1]) / 2 + 28, "straight part", "path", 12.5, bold=True)
        return
    q = _at(c1[0], c1[1], big - small, 90 - al)
    f.line(c1[0], c1[1], t1[0], t1[1], "ink", 1.6)
    f.line(c2[0], c2[1], t2[0], t2[1], "ink", 1.6)
    f.line(c2[0], c2[1], q[0], q[1], "warn", 2, dash=True)
    f.line(c1[0], c1[1], q[0], q[1], "warn", 3)
    d = math.hypot(c2[0] - q[0], c2[1] - q[1])
    e = math.hypot(c1[0] - q[0], c1[1] - q[1])
    _corner(f, q[0], q[1], (c2[0] - q[0]) / d, (c2[1] - q[1]) / d, (c1[0] - q[0]) / e, (c1[1] - q[1]) / e, 9, "warn")
    f.arc(c2[0], c2[1], 58, 180 - al, 180, "warn", 1.6)
    f.text(c2[0] - 74, c2[1] - 6, "α", "warn", 14, bold=True)
    f.text(q[0] - 22, (q[1] + c1[1]) / 2 + 8, "0.20 m", "warn", 12.5, "end", bold=True)
    f.text((c1[0] + c2[0]) / 2 + 10, c1[1] + 18, "0.80 m", "ink", 12.5, bold=True)
    f.text(t2[0] + 12, t2[1] - 6, "0.10 m", "ink", 12.5, "start", bold=True)
    f.text(t1[0] - 4, t1[1] - 10, "0.30 m in all", "ink", 12.5, bold=True)
    f.dot(t1[0], t1[1], "path", 4)
    f.dot(t2[0], t2[1], "path", 4)


@figure("mix6-belt")
def _():
    f = Fig(660, 300, "Two pulleys side by side, a large one with a radius of 0.30 metres on the left and a small one with a radius of 0.10 metres on the right. Their centres are 0.80 metres apart. A belt runs round both: an arc on the far side of each pulley, and two straight parts that join the arcs above and below.")
    _belt(f, False)
    return f


@figure("mix6-belt-triangle")
def _():
    f = Fig(660, 300, "The same two pulleys and belt. Radii are drawn from both centres to the ends of the upper straight part, and they are parallel. A dashed line through the centre of the small pulley runs parallel to the straight part and meets the radius of the large pulley at a right angle, 0.20 metres from the large centre. This dashed line, the piece of 0.20 metres and the line of centres of 0.80 metres make a right triangle. Its angle at the small centre is marked alpha.")
    _belt(f, True)
    return f


# --- Paper lab 6: Bessel 1838 and Vaswani 2017 ---

# Bessel's 85 nights of star a, in thousandths: distance less 461", time t, coefficient f.
_BESSEL_A = """
1050 -369  635   619 -367  624   693 -364  611   726 -342  513   940 -337  487
 912 -323  414   841 -312  363   597 -309  349   633 -304  321   779 -296  270
 502 -279  184   814 -271  138   591 -268  123   614 -249   12   760 -246   -3
 708 -208 -222   512 -175 -398   395 -107 -699   321  -83 -779   233   -3 -897
 306   -1 -897   168   23 -886   226   28 -881   175   44 -855   485   47 -852
 112   56 -837   491   88 -751   620   99 -715    48  113 -665   675  337  514
 880  340  529   811  345  553   686  361  623   915  372  661  1015  375  680
 813  380  701   902  386  721   840  389  730   978  392  740   879  416  817
1100  419  825   867  446  885   951  449  889   658  474  919   886  485  926
 940  488  928  1111  490  928  1132  493  928  1168  496  929   790  499  928
 778  518  921   927  524  917   631  534  910   851  543  892   973  575  825
 817  592  778   803  611  713   579  636  615   833  638  604   707  649  556
 770  652  543   812  660  500   822  674  432   691  679  405   911  685  377
 774  687  363   832  698  304   599  701  289   579  704  273   620  707  259
 748  709  244   552  712  229   443  715  214   519  720  183   695  723  168
 744  726  153   638  728  138   505  731  122   778  734  106   631  737   90
 540  739   75   515  742   59   675  745   43   684  748   27   436  750   16
"""


def _bessel_rows():
    """The 85 nights as (distance less 461, t, f)."""
    v = [int(w) / 1000 for w in _BESSEL_A.split()]
    return [tuple(v[i:i + 3]) for i in range(0, len(v), 3)]


def _bessel_f(t):
    """The one-wave model of the coefficient, t in years from the start of 1838."""
    days = -59170 + 365.25 * t
    g = math.radians((357.528 + 0.9856003 * days) % 360)
    lon = 280.460 + 0.9856474 * days + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g)
    r = 1.00014 - 0.01671 * math.cos(g) - 0.00014 * math.cos(2 * g)
    return 0.9126 * r * math.sin(math.radians(lon - 334.3 - 34.78))


def _months(f, ax, y):
    """Month marks along the bottom of a plot whose x is years from the start of 1838."""
    marks = [(-0.331, "Sept. 1837"), (-0.164, "Nov."), (0.003, "Jan. 1838"), (0.164, "March"), (0.331, "May"), (0.498, "July"), (0.668, "Sept.")]
    for t, s in marks:
        f.line(ax.X(t), y - 4, ax.X(t), y + 4, "ink", 1)
        f.text(ax.X(t), y + 17, s, "muted", 11.5)


@figure("lab6-triangle")
def _():
    f = Fig(660, 300, "A long thin triangle. On the left the Sun, with the Earth straight above it at a distance labelled 1 AU, and a second place of the Earth straight below it, half a year later. Far to the right a star. The line from the Sun to the star is labelled d and meets the line from the Sun to the Earth at a right angle. The small angle at the star between the lines to the Sun and to the Earth is labelled p. The two lines from the two places of the Earth cross at the star and run on to a dashed line of far stars, where they end at two different marks.")
    sun, e1, e2, star = (110, 150), (110, 62), (110, 238), (520, 150)
    orbit = [(sun[0] + 26 * math.cos(math.radians(a)), sun[1] + 88 * math.sin(math.radians(a))) for a in range(0, 361, 4)]
    f.poly(orbit, "muted", None, 1.2, dash=True)
    f.line(630, 30, 630, 270, "muted", 1.4, dash=True)
    f.text(630, 20, "far stars", "muted", 12)
    for e, colour in ((e1, "path"), (e2, "muted")):
        k = (630 - e[0]) / (star[0] - e[0])
        end = (630, e[1] + k * (star[1] - e[1]))
        f.line(e[0], e[1], end[0], end[1], colour, 2 if colour == "path" else 1.3, dash=colour == "muted")
        f.dot(end[0], end[1], colour, 3.5)
    f.line(sun[0], sun[1], star[0], star[1], "ink", 1.6)
    f.line(sun[0], sun[1], e1[0], e1[1], "ink", 2.2)
    _corner(f, sun[0], sun[1], 1, 0, 0, -1, 11)
    f.circle(sun[0], sun[1], 11, "warn", "solid-warn", 1)
    f.dot(e1[0], e1[1], "path", 6)
    f.hollow(e2[0], e2[1], "muted")
    f.dot(star[0], star[1], "done", 5.5)
    f.text(sun[0] - 20, sun[1] + 5, "Sun", "ink", 13, "end", bold=True)
    f.text(e1[0] - 14, e1[1] + 2, "Earth", "path", 13, "end", bold=True)
    f.text(e2[0] + 14, e2[1] + 18, "Earth, half a year later", "muted", 12, "start")
    f.text(sun[0] - 10, (sun[1] + e1[1]) / 2 + 4, "1 AU", "ink", 13, "end", bold=True)
    f.text(330, sun[1] + 20, "*d*", "ink", 14, bold=True)
    f.text(star[0] + 4, star[1] + 24, "star", "done", 13, bold=True)
    f.arc(star[0], star[1], 96, 180 - 12.1, 180, "ink", 1.4)
    f.text(star[0] - 112, star[1] - 8, "*p*", "ink", 14, bold=True)
    return f


@figure("lab6-field")
def _():
    f = Fig(660, 380, "A map of a small patch of sky with north up and east to the left. A mark in the upper right part is 61 Cygni. A dashed line runs from it down and a little to the right to star a, 461.6 arc seconds away. A second dashed line runs to the left and a little down to star b, 706.3 arc seconds away. The two dashed lines meet at nearly a right angle. An arrow from 61 Cygni points up and to the left: its motion in a hundred years.")
    s = 0.42
    c = (405, 152)

    def at(pa, rho):
        return (c[0] - s * rho * math.sin(math.radians(pa)), c[1] - s * rho * math.cos(math.radians(pa)))

    a, b = at(201.49, 461.6), at(109.37, 706.3)
    tip = (c[0] - s * 408.8, c[1] - s * 311.0)
    f.line(c[0], c[1], a[0], a[1], "muted", 1.4, dash=True)
    f.line(c[0], c[1], b[0], b[1], "muted", 1.4, dash=True)
    _vec(f, c, tip, "warn", 2.6)
    f.dot(c[0], c[1], "path", 6)
    f.dot(a[0], a[1], "ink", 4)
    f.dot(b[0], b[1], "ink", 4)
    f.text(c[0] + 12, c[1] - 8, "61 Cygni", "path", 13, "start", bold=True)
    f.text(a[0] + 12, a[1] + 5, "star a", "ink", 13, "start", bold=True)
    f.text(b[0] - 10, b[1] + 20, "star b", "ink", 13, "middle", bold=True)
    f.text((c[0] + a[0]) / 2 + 12, (c[1] + a[1]) / 2 + 4, "461.6″", "muted", 12.5, "start")
    f.text((c[0] + b[0]) / 2, (c[1] + b[1]) / 2 + 22, "706.3″", "muted", 12.5)
    f.text(tip[0] + 14, tip[1] + 2, "motion in 100 years", "warn", 12.5, "start", bold=True)
    # compass
    ox, oy = 596, 300
    f.line(ox, oy, ox, oy - 50, "ink", 1.5, arrow=True)
    f.line(ox, oy, ox - 50, oy, "ink", 1.5, arrow=True)
    f.text(ox, oy - 58, "north", "ink", 12)
    f.text(ox - 54, oy + 4, "east", "ink", 12, "end")
    # scale
    f.line(40, 40, 40 + 100 * s, 40, "ink", 2)
    f.line(40, 35, 40, 45, "ink", 1.5)
    f.line(40 + 100 * s, 35, 40 + 100 * s, 45, "ink", 1.5)
    f.text(40 + 50 * s, 28, "100″", "ink", 12)
    return f


@figure("lab6-ellipse")
def _():
    f = Fig(660, 360, "An ellipse, wider than high, around a centre mark. An axis labelled e points to the left and an axis labelled n points up. Four points on the ellipse carry dates: 22 February at the bottom, 25 May at the left end, 27 August at the top and 26 November at the right end, and small arrows show that the star runs through them in this order. A dashed line through the centre runs from the upper left to the lower right, where it is labelled to star a. A point on the upper left part of the ellipse is marked 30 June. A thin line drops from it at a right angle onto the dashed line, and the stretch from the centre to its foot is labelled 0.9126 p.")
    cx, cy, sc = 330, 182, 480.0
    p, sb = 0.3136, 0.7865

    def pt(u):
        e, north = p * math.sin(math.radians(u)), -p * sb * math.cos(math.radians(u))
        return (cx - sc * e, cy - sc * north)

    f.line(cx + 200, cy, cx - 215, cy, "muted", 1.2, arrow=True)
    f.line(cx, cy + 150, cx, cy - 160, "muted", 1.2, arrow=True)
    f.text(cx - 226, cy + 5, "*e*", "muted", 14)
    f.text(cx, cy - 166, "*n*", "muted", 14)
    gx, gy = 0.7496, 0.6619
    f.line(cx - 190 * gx, cy - 190 * gy, cx + 196 * gx, cy + 196 * gy, "ink", 1.3, dash=True)
    f.line(cx + 196 * gx, cy + 196 * gy, cx + 214 * gx, cy + 214 * gy, "ink", 1.3, arrow=True)
    f.text(cx + 214 * gx + 8, cy + 214 * gy + 4, "to star a", "ink", 12.5, "start", bold=True)
    f.poly([pt(u) for u in range(0, 361, 3)], "path", None, 2.6, closed=True)
    for u in (35, 150, 215, 325):
        q0, q1 = pt(u), pt(u + 5)
        f.line(q0[0], q0[1], q1[0], q1[1], "path", 2.6, arrow=True)
    labels = [(0, "22 Feb.", 0, 20, "middle"), (90, "25 May", -10, -10, "end"), (180, "27 Aug.", 0, -12, "middle"), (270, "26 Nov.", 10, -10, "start")]
    for u, s, dx, dy, anchor in labels:
        q = pt(u)
        f.dot(q[0], q[1], "path", 4.5)
        f.text(q[0] + dx, q[1] + dy, s, "path", 12.5, anchor, bold=True)
    far = pt(124.78)
    foot = (cx - 0.9126 * p * sc * gx, cy - 0.9126 * p * sc * gy)
    f.line(far[0], far[1], foot[0], foot[1], "warn", 1.4)
    _corner(f, foot[0], foot[1], gx, gy, -gy, gx, 9, "warn")
    f.line(cx, cy, foot[0], foot[1], "warn", 3)
    f.dot(far[0], far[1], "warn", 5)
    f.text(far[0] - 12, far[1] - 4, "30 June", "warn", 12.5, "end", bold=True)
    f.text((cx + foot[0]) / 2 + 12, (cy + foot[1]) / 2 - 12, "0.9126 *p*", "warn", 12.5, "start", bold=True)
    f.dot(cx, cy, "ink", 3)
    f.line(40, 330, 40 + 0.1 * sc, 330, "ink", 2)
    f.line(40, 325, 40, 335, "ink", 1.5)
    f.line(40 + 0.1 * sc, 325, 40 + 0.1 * sc, 335, "ink", 1.5)
    f.text(40 + 0.05 * sc, 318, "0.1″", "ink", 12)
    return f


@figure("lab6-wave")
def _():
    f = Fig(660, 320, "A plot of the coefficient f against the date, from August 1837 to October 1838. Eighty-five dots lie on one smooth wave. The wave starts near 0.64 in August 1837, falls through zero at the start of October, reaches its lowest value of about minus 0.9 at the end of December, rises through zero in April, reaches its highest value of about 0.93 at the end of June and falls back to zero at the start of October 1838. There are no dots between the middle of February and the start of May.")
    ax = Axes(f, (64, 40, 560, 234), (-0.42, 0.80), (-1.15, 1.15), grid=(0, 0.5), ticks=(0, 0.5), xname="", yname="*f*")
    ax.plot(_bessel_f, "path", 2.2)
    for _, t, coef in _bessel_rows():
        f.dot(ax.X(t), ax.Y(coef), "warn", 2.8)
    _months(f, ax, 278)
    return f


@figure("lab6-measures")
def _():
    f = Fig(660, 340, "A plot of 85 measured distances, each less 461 arc seconds, against the date from August 1837 to October 1838. The dots scatter by a tenth or two about a smooth curve. The curve falls from about 0.86 in August 1837 to about 0.28 at the end of December, rises to about 0.92 at the end of June 1838 and falls again. Eight dots around the turn of the year are drawn as rings and lie between 0.11 and 0.49. Eight dots around the end of June are drawn as rings and lie between 0.66 and 1.17.")
    ax = Axes(f, (64, 24, 560, 270), (-0.42, 0.80), (0.0, 1.3), grid=(0, 0.2), ticks=(0, 0.2), xname="", yname="")
    f.text(ax.X(0) + 10, 20, "*D* − 461″", "ink", 13, "start")
    ax.plot(lambda t: 0.6094 - 0.0543 * t + 0.3690 * _bessel_f(t), "path", 2.2)
    for i, (dist, t, _) in enumerate(_bessel_rows(), start=1):
        if 19 <= i <= 26 or 44 <= i <= 51:
            f.circle(ax.X(t), ax.Y(dist), 4.2, "warn", None, 2)
        else:
            f.dot(ax.X(t), ax.Y(dist), "ink", 2.6)
    _months(f, ax, 294)
    ax.label(-0.07, 0.07, "nights 19 to 26", "warn", 12.5, "end", bold=True)
    ax.label(0.49, 1.25, "nights 44 to 51", "warn", 12.5, "middle", bold=True)
    return f


@figure("lab6-hands")
def _():
    f = Fig(660, 230, "Four clock faces in a row, labelled clock 0 to clock 3. Each has a thin hand pointing straight up and a thick hand. On clock 0 the thick hand points down and to the left, labelled 10 rad. On clock 1 it points up and to the right, 1 rad from the thin hand. On clock 2 it is only a little to the right of the thin hand, labelled 0.1 rad. On clock 3 it lies almost on the thin hand, labelled 0.01 rad.")
    r = 60
    for i, cx in enumerate((96, 252, 408, 564)):
        cy = 112
        angle = 10 * 10 ** -i
        f.circle(cx, cy, r, "muted", None, 1.4)
        for q in range(4):
            a0 = _at(cx, cy, r - 5, 90 * q)
            a1 = _at(cx, cy, r, 90 * q)
            f.line(a0[0], a0[1], a1[0], a1[1], "muted", 1.2)
        f.line(cx, cy, cx, cy - r + 6, "ink", 1.3)
        tip = (cx + (r - 6) * math.sin(angle), cy - (r - 6) * math.cos(angle))
        _vec(f, (cx, cy), tip, "path", 3)
        f.dot(cx, cy, "ink", 3)
        f.text(cx, 30, f"clock {i}", "ink", 13, bold=True)
        f.text(cx, 200, ("10 rad", "1 rad", "0.1 rad", "0.01 rad")[i], "path", 13, bold=True)
        f.text(cx, 218, ("−0.5440, −0.8391", "0.8415, 0.5403", "0.0998, 0.9950", "0.0100, 1.0000")[i], "muted", 11.5)
    return f


@figure("lab6-turn")
def _():
    f = Fig(660, 334, "A unit circle with a horizontal axis labelled sine and a vertical axis labelled cosine. A thin hand points straight up: position 0. A thick hand points up and to the right and ends at the point 0.841, 0.540: position 1. A second thick hand points almost straight down and ends at the point 0.141, minus 0.990: position 3. An arc inside the circle runs clockwise from the first thick hand to the second and is labelled 2 rad.")
    cx, cy, r = 300, 172, 118
    f.line(cx - 150, cy, cx + 160, cy, "muted", 1.2, arrow=True)
    f.line(cx, cy + 145, cx, cy - 150, "muted", 1.2, arrow=True)
    f.text(cx + 166, cy + 5, "sine", "muted", 12.5, "start")
    f.text(cx, cy - 156, "cosine", "muted", 12.5)
    f.circle(cx, cy, r, "ink", None, 1.5)
    f.line(cx, cy, cx, cy - r, "ink", 1.3)
    f.text(cx - 8, cy - r - 8, "position 0", "ink", 12.5, "end")
    tips = {}
    for pos, colour in ((1, "path"), (3, "done")):
        tips[pos] = (cx + r * math.sin(pos), cy - r * math.cos(pos))
        _vec(f, (cx, cy), tips[pos], colour, 3)
        f.dot(tips[pos][0], tips[pos][1], colour, 4.5)
    f.arc(cx, cy, 52, 90 - math.degrees(3), 90 - math.degrees(1), "warn", 2)
    f.text(*_at(cx, cy, 74, 90 - math.degrees(2)), "2 rad", "warn", 13, "start", bold=True)
    f.text(tips[1][0] + 12, tips[1][1] - 6, "position 1: (0.841, 0.540)", "path", 12.5, "start", bold=True)
    f.text(tips[3][0] + 14, tips[3][1] + 16, "position 3: (0.141, −0.990)", "done", 12.5, "start", bold=True)
    f.dot(cx, cy, "ink", 3)
    return f


@figure("lab6-dot")
def _():
    f = Fig(660, 320, "A plot of the dot product of two position encodings, divided by its largest value, against the offset from 0 to 40. Both graphs start at 1 for the offset 0. The graph for four clocks is a row of dots joined by a thin line. It falls to about 0.5 at the offset 3, climbs back to about 0.95 at the offset 6, and goes on swinging with a period of a little more than six offsets, with a lower peak each time. The graph for 256 clocks is a smooth curve that falls quickly to about 0.74 at the offset 5 and then slowly to about 0.53 at the offset 40, without a peak.")
    ax = Axes(f, (64, 24, 540, 240), (0, 41), (0, 1.1), grid=(5, 0.25), ticks=(5, 0.25), xname="", yname="")
    f.text(ax.X(20), 300, "offset between the two positions", "muted", 12.5)
    toy = [(k, sum(math.cos(k * 10 ** -i) for i in range(4)) / 4) for k in range(41)]
    big = [(k / 4, sum(math.cos(k / 4 / 10000 ** (i / 256)) for i in range(256)) / 256) for k in range(161)]
    f.poly([(ax.X(x), ax.Y(y)) for x, y in toy], "warn", None, 1.2)
    for x, y in toy:
        f.dot(ax.X(x), ax.Y(y), "warn", 2.8)
    f.poly([(ax.X(x), ax.Y(y)) for x, y in big], "path", None, 2.8)
    ax.label(30.5, 0.66, "256 clocks", "path", 13, "start", bold=True)
    ax.label(8.2, 0.99, "4 clocks", "warn", 13, "start", bold=True)
    return f
