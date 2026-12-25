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
