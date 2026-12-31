"""Figures of Stage 2, Reading and reasoning."""

from __future__ import annotations

import itertools
import math

from . import Axes, Fig, figure, n, show  # noqa: F401


def leader(f, x1, y1, x2, y2, colour="muted"):
    """A thin line from a label to the mark that it explains, with a small dot at the mark."""
    f.line(x1, y1, x2, y2, colour, 1)
    f.dot(x2, y2, colour, 2.2)


def two_lines(f, x, y, first, second, colour="ink", size=12.5, anchor="middle"):
    f.text(x, y, first, colour, size, anchor)
    f.text(x, y + 16, second, colour, size, anchor)


@figure("reading-formula-anatomy")
def _():
    f = Fig(660, 300, "The formula for s with every mark explained: s is a name for the result, the root covers everything under its bar, n minus 1 is one less than the number of rods, the sigma is a loop that adds up for i from 1 to n, x with a small i is rod number i, x with a bar is the mean, and the raised 2 is a power.")
    # the formula
    f.text(150, 151, "*s*", "ink", 30)
    f.text(186, 151, "=", "ink", 28)
    f.poly([(208, 158), (216, 152), (228, 190), (244, 98), (502, 98)], "active", None, 2)
    f.text(273, 135, "1", "active", 23)
    f.line(250, 151, 296, 151, "active", 1.8)
    f.text(273, 171, "*n* − 1", "active", 21)
    f.text(336, 153, "Σ", "path", 44)
    f.text(336, 115, "*n*", "path", 14)
    f.text(336, 189, "*i* = 1", "path", 14)
    f.text(372, 151, "(", "ink", 30)
    f.text(390, 151, "*x*", "ink", 30)
    f.text(404, 163, "*i*", "done", 17)
    f.text(425, 151, "−", "ink", 26)
    f.text(451, 151, "*x*", "ink", 30)
    f.line(442, 135, 460, 135, "done", 2)
    f.text(471, 151, ")", "ink", 30)
    f.text(485, 134, "2", "active", 18)
    # the labels, top row
    two_lines(f, 100, 30, "*s*: a name for", "the result", "ink")
    leader(f, 118, 56, 146, 134)
    two_lines(f, 300, 30, "the root of everything", "under its bar", "active")
    leader(f, 300, 56, 300, 96, "active")
    two_lines(f, 560, 44, "a power:", "times itself", "active")
    leader(f, 532, 62, 492, 128, "active")
    # the labels, bottom row
    two_lines(f, 120, 250, "one less than", "the number of rods", "active")
    leader(f, 150, 240, 258, 184, "active")
    two_lines(f, 290, 250, "a loop: add up", "for *i* = 1, 2, …, *n*", "path")
    leader(f, 312, 240, 332, 202, "path")
    two_lines(f, 440, 250, "rod number *i*:", "the *i* is a label", "done")
    leader(f, 432, 240, 406, 176, "done")
    two_lines(f, 585, 250, "*x* bar: the mean", "of all the rods", "done")
    leader(f, 566, 240, 462, 138, "done")
    return f


@figure("reading-inverse-square")
def _():
    f = Fig(660, 322, "A lamp on the left sends light to three screens at one, two and three times the distance. The first screen is one square, the second two by two squares, the third three by three. One square is shaded on each.")
    lx, cy = 56, 142
    screens = []
    for k in (1, 2, 3):
        cx = lx + 172 * k
        H, w, sh = 62 * k, 19 * k, 6.5 * k
        tl, bl = (cx - w / 2, cy - H / 2 - sh), (cx - w / 2, cy + H / 2 - sh)
        tr, br = (cx + w / 2, cy - H / 2 + sh), (cx + w / 2, cy + H / 2 + sh)
        screens.append((k, cx, tl, tr, br, bl))
    # the rays, to the corners of the last screen
    for corner in screens[-1][2:]:
        f.line(lx, cy, corner[0], corner[1], "muted", 1, dash=True)
    for k, cx, tl, tr, br, bl in screens:
        at = lambda u, v: (tl[0] + (tr[0] - tl[0]) * u, tl[1] + (tr[1] - tl[1]) * u + (bl[1] - tl[1]) * v)  # noqa: E731
        f.poly([at(0, 0), at(1 / k, 0), at(1 / k, 1 / k), at(0, 1 / k)], "active", "active", 0, closed=True)
        for i in range(1, k):
            f.line(*at(i / k, 0), *at(i / k, 1), "ink", 1)
            f.line(*at(0, i / k), *at(1, i / k), "ink", 1)
        f.poly([tl, tr, br, bl], "ink", None, 1.6, closed=True)
        f.text(cx, 276, ("distance *d*", "distance 2*d*", "distance 3*d*")[k - 1], "ink", 13)
        f.text(cx, 294, ("1 square", "4 squares", "9 squares")[k - 1], "muted", 13)
        f.text(cx, 312, ("all of the light", "1/4 of it on each", "1/9 of it on each")[k - 1], "active", 13)
    f.circle(lx, cy, 9, "warn", "warn", 1.5)
    f.text(lx, cy + 26, "lamp", "muted", 13)
    return f


# -- sets ------------------------------------------------------------------


def arc_points(cx, cy, r, a0, a1, steps=40):
    """Points on a circle from angle a0 to a1 (radians, screen coordinates)."""
    return [(cx + r * math.cos(a0 + (a1 - a0) * i / steps), cy + r * math.sin(a0 + (a1 - a0) * i / steps)) for i in range(steps + 1)]


def venn(cx1, cx2, cy, r):
    """The three regions of two equal circles: only the left one, the lens, only the right one."""
    th = math.acos((cx2 - cx1) / (2 * r))
    lens = arc_points(cx1, cy, r, -th, th) + arc_points(cx2, cy, r, math.pi - th, math.pi + th)
    left = arc_points(cx1, cy, r, th, 2 * math.pi - th) + arc_points(cx2, cy, r, math.pi + th, math.pi - th)
    right = arc_points(cx2, cy, r, math.pi + th, 3 * math.pi - th) + arc_points(cx1, cy, r, th, -th)
    return left, lens, right


@figure("sets-operations")
def _():
    f = Fig(660, 190, "Four pictures of two overlapping circles A and B in a frame. In the first both circles are shaded: the union. In the second only the overlap: the intersection. In the third the part of A outside B: A without B. In the fourth everything outside A: the complement of A.")
    names = ("*A* ∪ *B*", "*A* ∩ *B*", "*A* ∖ *B*", "*A*ᶜ")
    words = ("in A or in B", "in A and in B", "in A but not in B", "not in A")
    for k in range(4):
        x0 = 8 + k * 163
        cx1, cx2, cy, r = x0 + 56, x0 + 100, 76, 38
        left, lens, right = venn(cx1, cx2, cy, r)
        if k == 3:
            f.rect(x0 + 4, 22, 148, 108, "ink", "active", 1.2, r=4)
            f.circle(cx1, cy, r, "ink", None, 0)
            f.out.append(f'<circle cx="{n(cx1)}" cy="{n(cy)}" r="{n(r)}" class="f-surface"/>')
        else:
            f.rect(x0 + 4, 22, 148, 108, "ink", None, 1.2, r=4)
            for region, on in ((left, k in (0, 2)), (lens, k in (0, 1)), (right, k == 0)):
                if on:
                    f.poly(region, "active", "active", 0, closed=True)
        f.circle(cx1, cy, r, "ink", None, 1.5)
        f.circle(cx2, cy, r, "ink", None, 1.5)
        f.text(cx1 - 24, cy - 40, "*A*", "ink", 14)
        f.text(cx2 + 24, cy - 40, "*B*", "ink", 14)
        f.text(x0 + 78, 150, names[k], "ink", 16, bold=True)
        f.text(x0 + 78, 172, words[k], "muted", 13)
    return f


@figure("sets-clinic")
def _():
    f = Fig(660, 250, "A frame for the 200 records with two overlapping circles, cough and fever. Cough only 50, both 40, fever only 30, and 80 outside both circles.")
    f.rect(110, 14, 440, 222, "ink", None, 1.5, r=6)
    cx1, cx2, cy, r = 280, 380, 128, 86
    left, lens, right = venn(cx1, cx2, cy, r)
    f.poly(left, "path", "path", 0, closed=True)
    f.poly(right, "done", "done", 0, closed=True)
    f.poly(lens, "active", "active", 0, closed=True)
    f.circle(cx1, cy, r, "path", None, 2)
    f.circle(cx2, cy, r, "done", None, 2)
    f.text(236, 122, "50", "path", 24, bold=True)
    f.text(236, 146, "cough only", "path", 12.5)
    f.text(330, 122, "40", "active", 24, bold=True)
    f.text(330, 146, "both", "active", 12.5)
    f.text(424, 122, "30", "done", 24, bold=True)
    f.text(424, 146, "fever only", "done", 12.5)
    f.text(214, 36, "cough: 90", "path", 14, bold=True)
    f.text(446, 36, "fever: 70", "done", 14, bold=True)
    f.text(500, 200, "80", "ink", 24, bold=True)
    f.text(500, 222, "neither", "ink", 12.5)
    f.text(160, 222, "200 records", "muted", 13)
    return f


@figure("sets-numbers")
def _():
    f = Fig(660, 236, "Four boxes, one inside the other. The innermost, N, holds 1, 2, 3 and 2500. Around it Z adds 0, minus 1 and minus 5. Around that Q adds one half, minus three quarters and 0.333. The outermost, R, adds the square root of 2, pi and minus the square root of 5.")
    boxes = [
        (20, 10, 620, 216, "ℝ", "warn", ["√2", "π", "−√5"]),
        (150, 34, 474, 176, "ℚ", "done", ["1/2", "−3/4", "0.333…"]),
        (276, 58, 332, 132, "ℤ", "path", ["0", "−1", "−5"]),
        (396, 82, 196, 88, "ℕ", "active", ["1", "2", "3", "2500"]),
    ]
    for x, y, w, h, name, colour, members in boxes:
        f.rect(x, y, w, h, colour, colour, 1.5, r=8)
        f.text(x + 20, y + 20, name, colour, 20, bold=True)
        if name == "ℕ":
            for i, m in enumerate(members):
                f.text(x + 60 + i * 38, y + 50, m, "ink", 15)
        else:
            for i, m in enumerate(members):
                f.text(x + 62, y + 62 + i * 30 - (10 if name == "ℤ" else 0), m, "ink", 15)
    return f


@figure("sets-intervals")
def _():
    from .stage_01 import stretch

    f = Fig(660, 290, "A number line from minus 3 to 9 with six stretches drawn above it: A from minus 2, included, to 5, not included. B from 3, not included, to 8, included. Their intersection from 3 to 5 without both ends. Their union from minus 2 to 8 with both ends. A without B from minus 2 to 3 with both ends. B without A from 5 to 8 with both ends.")
    x0, w = 150, 460
    X = f.number_line(x0, 256, w, -3, 9, 1)
    rows = [
        ("*A* = [−2, 5)", -2, 5, "filled", "hollow", "path"),
        ("*B* = (3, 8]", 3, 8, "hollow", "filled", "done"),
        ("*A* ∩ *B* = (3, 5)", 3, 5, "hollow", "hollow", "active"),
        ("*A* ∪ *B* = [−2, 8]", -2, 8, "filled", "filled", "active"),
        ("*A* ∖ *B* = [−2, 3]", -2, 3, "filled", "filled", "active"),
        ("*B* ∖ *A* = [5, 8]", 5, 8, "filled", "filled", "active"),
    ]
    for v in (-2, 3, 5, 8):
        f.line(X(v), 14, X(v), 250, "muted", 1, dash=True)
    for i, (label, lo, hi, left, right, colour) in enumerate(rows):
        y = 26 + i * 37 + (8 if i >= 2 else 0)
        f.text(x0 - 34, y, label, colour, 14, "end")
        stretch(f, X, y, lo, hi, colour, left, right, line=(-3, 9))
    f.line(20, 26 + 37 + 23, 640, 26 + 37 + 23, "muted", 1)
    return f


@figure("sets-overlap-range")
def _():
    f = Fig(660, 216, "Two cases, each with a bar for 70 percent phone users and a bar for 60 percent dark mode on a scale from 0 to 100. In the first case the bars overlap as little as possible, from 40 to 70: 30 percent. In the second the dark mode bar lies fully inside the phone bar: 60 percent.")
    x0, w = 150, 340
    X = lambda v: x0 + w * v / 100  # noqa: E731
    for case, (d0, d1, title, overlap) in enumerate(((40, 100, "smallest overlap", "30%"), (0, 60, "largest overlap", "60%"))):
        y = 20 + case * 104
        f.rect(X(0), y - 8, w, 60, "muted", None, 1)
        f.text(x0 - 16, y + 9, "phone 70%", "path", 13, "end")
        f.rect(X(0), y, X(70) - X(0), 18, "path", "path", 1.5)
        f.text(x0 - 16, y + 35, "dark mode 60%", "done", 13, "end")
        f.rect(X(d0), y + 26, X(d1) - X(d0), 18, "done", "done", 1.5)
        lo, hi = max(0, d0), min(70, d1)
        f.rect(X(lo), y - 4, X(hi) - X(lo), 52, "active", None, 2, dash=True)
        f.text((X(lo) + X(hi)) / 2, y + 68, f"both: {overlap}", "active", 13, bold=True)
        f.text(X(100) + 16, y + 22, title, "ink", 13, "start")
    return f


# -- statements --------------------------------------------------------------


def cards(solved: bool):
    f = Fig(660, 236 if solved else 150, "Four cards showing E, K, 4 and 7." + (" Under the E: it could hide an odd number, turn it. Under the K: not a vowel, the claim says nothing. Under the 4: nothing behind it can break the claim. Under the 7: it could hide a vowel, turn it." if solved else ""))
    faces = ("E", "K", "4", "7")
    notes = (("could hide an", "odd number", "turn it"), ("not a vowel: the claim", "says nothing about it", "leave it"), ("a vowel or a consonant", "behind it: both are fine", "leave it"), ("could hide", "a vowel", "turn it"))
    for i, face in enumerate(faces):
        x = 86 + i * 148
        hot = solved and face in "E7"
        colour = "active" if hot else ("muted" if solved else "ink")
        f.rect(x, 16, 84, 118, colour, colour if hot else None, 2.5 if hot else 1.8, r=10)
        f.text(x + 42, 77, face, "ink" if not solved or hot else "muted", 52, bold=True)
        if solved:
            first, second, verdict = notes[i]
            f.text(x + 42, 158, first, "ink" if hot else "muted", 12.5)
            f.text(x + 42, 175, second, "ink" if hot else "muted", 12.5)
            f.text(x + 42, 204, verdict, "active" if hot else "muted", 15, bold=True)
    return f


@figure("statements-cards")
def _():
    return cards(False)


@figure("statements-cards-solved")
def _():
    return cards(True)


@figure("statements-inside")
def _():
    f = Fig(660, 250, "A large region for the cases in which Q holds, and inside it a smaller region for the cases in which P holds. A point in the inner region: P and Q both hold. A point in the ring: Q holds without P, which is allowed. A point outside both: neither holds, which is allowed. There is no point where P holds without Q.")
    f.rect(20, 12, 620, 226, "muted", None, 1.2, r=6)
    f.text(34, 226, "all cases", "muted", 12.5, "start")
    f.rect(60, 36, 330, 172, "done", "done", 2, r=40)
    f.text(330, 58, "*Q* holds", "done", 15, bold=True)
    f.rect(96, 84, 170, 96, "path", "path", 2, r=30)
    f.text(150, 104, "*P* holds", "path", 15, bold=True)
    pts = [(196, 146, "path", "*P* and *Q*: the promise is kept"), (326, 150, "done", "*Q* without *P*: allowed"), (360, 224, "ink", "neither: allowed")]
    ys = (70, 118, 166)
    for (x, y, colour, label), ty in zip(pts, ys):
        f.dot(x, y, colour, 5)
        f.line(x + 7, y, 412, ty, "muted", 1)
        f.text(418, ty, label, "ink", 12.5, "start")
    f.text(418, 208, "*P* without *Q*: there is no such case", "warn", 12.5, "start", bold=True)
    return f


# -- quantifiers -------------------------------------------------------------


@figure("quantifiers-grids")
def _():
    f = Fig(660, 236, "Two grids of four tests by three machines. In the left grid the crosses are at test 1 machine A, test 2 machine B, test 3 machine C and test 4 machine A: every row has one. In the right grid the whole column of machine B is crossed.")
    cw, ch = 54, 36

    def grid(x0, y0, crosses, title, note, column=None):
        f.text(x0 + 1.5 * cw, y0 - 40, title, "ink", 13.5, bold=True)
        for j, name in enumerate("ABC"):
            f.text(x0 + (j + 0.5) * cw, y0 - 14, name, "muted", 13)
        if column is not None:
            f.rect(x0 + column * cw + 4, y0 + 4, cw - 8, 4 * ch - 8, "active", "active", 2, r=8)
        for i in range(4):
            f.text(x0 - 12, y0 + (i + 0.5) * ch, f"test {i + 1}", "muted", 13, "end")
            for j in range(3):
                f.rect(x0 + j * cw, y0 + i * ch, cw, ch, "muted", None, 1)
                if (i, j) in crosses:
                    cx, cy = x0 + (j + 0.5) * cw, y0 + (i + 0.5) * ch
                    if column is None:
                        f.circle(cx, cy, 14, "active", "active", 1.5)
                    f.line(cx - 7, cy - 7, cx + 7, cy + 7, "warn", 2.6)
                    f.line(cx - 7, cy + 7, cx + 7, cy - 7, "warn", 2.6)
        f.text(x0 + 1.5 * cw, y0 + 4 * ch + 22, note, "active", 13)

    grid(110, 58, {(0, 0), (1, 1), (2, 2), (3, 0)}, "Ana: for every test, some machine", "a cross in every row")
    grid(430, 58, {(i, 1) for i in range(4)}, "Ben: some machine, for every test", "one column full of crosses", column=1)
    return f


# -- definitions, theorems, proofs -------------------------------------------


@figure("proofs-sphere-triangle")
def _():
    f = Fig(660, 300, "A globe, tilted so that the North Pole is visible. A triangle runs from the Pole down one line of longitude to the equator, along the equator for a quarter of the way round, and up another line of longitude back to the Pole. Each of its three corners is marked 90 degrees.")
    cx, cy, R, tilt = 330, 150, 132, math.radians(24)

    def at(lat, lon):
        la, lo = math.radians(lat), math.radians(lon)
        x, y, z = math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo)
        y2, z2 = y * math.cos(tilt) - z * math.sin(tilt), y * math.sin(tilt) + z * math.cos(tilt)
        return (cx + R * x, cy - R * y2), z2

    f.circle(cx, cy, R, "muted", "muted", 1.5)
    # the equator: the part at the back is dashed
    front = [at(0, lo)[0] for lo in range(-90, 91, 3)]
    back = [at(0, lo)[0] for lo in range(90, 271, 3)]
    f.poly(back, "muted", None, 1.2, dash=True)
    f.poly(front, "muted", None, 1.5)
    for lon in (-75, 15, 105):  # a few more lines of longitude, faint
        f.poly([at(la, lon)[0] for la in range(-90, 91, 3) if at(la, lon)[1] > 0], "muted", None, 0.8)
    w, e = -30, 60
    side1 = [at(la, w)[0] for la in range(90, -1, -3)]
    side2 = [at(0, lo)[0] for lo in range(w, e + 1, 3)]
    side3 = [at(la, e)[0] for la in range(0, 91, 3)]
    f.poly(side1 + side2 + side3, "path", "active", 2.6, closed=True)
    d = 8
    for corner in ([(d, w), (d, w + d), (0, w + d)], [(d, e), (d, e - d), (0, e - d)], [(90 - d, w), (90 - 1.4 * d, (w + e) / 2), (90 - d, e)]):
        f.poly([at(*p)[0] for p in corner], "ink", None, 1.3)
    pole, a, b = at(90, 0)[0], at(0, w)[0], at(0, e)[0]
    f.dot(*pole, "path", 4)
    f.dot(*a, "path", 4)
    f.dot(*b, "path", 4)
    f.text(pole[0], pole[1] - 16, "North Pole", "ink", 13)
    f.text(pole[0] + 4, pole[1] + 34, "90°", "ink", 13)
    f.text(a[0] + 26, a[1] - 22, "90°", "ink", 13)
    f.text(b[0] - 24, b[1] - 20, "90°", "ink", 13)
    f.text(cx - R - 12, at(0, -90)[0][1] + 18, "equator", "muted", 13, "end")
    m1, m3 = at(42, w)[0], at(42, e)[0]
    f.text(m1[0] - 12, m1[1] + 4, "south", "path", 12.5, "end")
    f.text((a[0] + b[0]) / 2 + 8, (a[1] + b[1]) / 2 + 30, "a quarter of the way round", "path", 12.5)
    f.text(m3[0] + 12, m3[1] + 4, "north", "path", 12.5, "start")
    return f


@figure("proofs-triangle-parallel")
def _():
    f = Fig(660, 262, "A triangle with corners A and B at the bottom and C at the top, with angles alpha, beta and gamma. A line through C is parallel to the side A B. At C, on the left between that line and the side to A, is a second angle alpha. On the right, between the line and the side to B, is a second angle beta. Alpha, gamma and beta at C lie along the straight line.")
    A, B, C = (130, 216), (480, 216), (350, 76)
    al = math.degrees(math.atan2(A[1] - C[1], C[0] - A[0]))  # direction A to C
    be = 180 - math.degrees(math.atan2(B[1] - C[1], B[0] - C[0]))  # direction B to C
    f.arc(A[0], A[1], 40, 0, al, "path", 2, fill="path")
    f.arc(B[0], B[1], 40, be, 180, "done", 2, fill="done")
    f.arc(C[0], C[1], 44, 180, 180 + al, "path", 2, fill="path")
    f.arc(C[0], C[1], 44, 180 + al, 180 + be, "active", 2, fill="active")
    f.arc(C[0], C[1], 44, 180 + be, 360, "done", 2, fill="done")
    f.line(90, C[1], 600, C[1], "ink", 1.5, dash=True)
    f.poly([A, B, C], "ink", None, 2.2, closed=True)
    for (x, y), name, dx, dy in ((A, "A", -16, 8), (B, "B", 16, 8), (C, "C", 0, -16)):
        f.dot(x, y, "ink", 3.5)
        f.text(x + dx, y + dy, name, "ink", 15, bold=True)
    f.text(A[0] + 58, A[1] - 13, "α", "path", 17, bold=True)
    f.text(B[0] - 54, B[1] - 16, "β", "done", 17, bold=True)
    f.text(C[0] - 62, C[1] + 15, "α", "path", 17, bold=True)
    f.text(C[0] - 8, C[1] + 60, "γ", "active", 17, bold=True)
    f.text(C[0] + 62, C[1] + 21, "β", "done", 17, bold=True)
    f.text(596, C[1] - 14, "parallel to AB", "muted", 13, "end")
    f.text((A[0] + B[0]) / 2, A[1] + 26, "α + γ + β fill one side of the straight line at C", "ink", 13)
    return f


# -- direct proof and counterexample -----------------------------------------


def circle_points(cx, cy, r, angles):
    return [(cx + r * math.cos(math.radians(t)), cy - r * math.sin(math.radians(t))) for t in angles]


def chord_regions(points, cx, cy, r, grid=260):
    """The middle of every region that the chords between the points cut a disc into."""
    chords = list(itertools.combinations(points, 2))
    groups = {}
    for i in range(grid):
        for j in range(grid):
            x = cx - r + 2 * r * (i + 0.5) / grid
            y = cy - r + 2 * r * (j + 0.5) / grid
            if (x - cx) ** 2 + (y - cy) ** 2 >= r * r:
                continue
            key = tuple((q[0] - p[0]) * (y - p[1]) - (q[1] - p[1]) * (x - p[0]) > 0 for p, q in chords)
            g = groups.setdefault(key, [0, 0.0, 0.0])
            g[0] += 1
            g[1] += x
            g[2] += y
    middles = [(sx / n, sy / n) for n, sx, sy in groups.values()]
    return sorted(middles, key=lambda m: (round(m[1] / 26), m[0]))


@figure("proofs-circle-pattern")
def _():
    f = Fig(660, 176, "Five circles. On the first there is 1 point and the disc is 1 region. With 2 points joined by a line there are 2 regions, with 3 points 4 regions, with 4 points 8 regions and with 5 points 16 regions.")
    counts = [1, 2, 4, 8, 16]
    for i, count in enumerate(counts):
        n, cx, cy, r = i + 1, 70 + i * 130, 66, 50
        f.circle(cx, cy, r, "ink", "active", 1.8)
        pts = circle_points(cx, cy, r, [90 + 360 * k / n for k in range(n)])
        for p, q in itertools.combinations(pts, 2):
            f.line(p[0], p[1], q[0], q[1], "ink", 1.3)
        for p in pts:
            f.dot(p[0], p[1], "path", 4)
        f.text(cx, 144, str(count), "ink", 19, bold=True)
        f.text(cx, 164, "1 point" if n == 1 else f"{n} points", "muted", 12.5)
    return f


@figure("proofs-circle-six")
def _():
    f = Fig(660, 310, "A circle with 6 points, each joined to every other by a straight line: 15 lines. The regions are numbered from 1 to 31.")
    cx, cy, r = 200, 155, 138
    f.circle(cx, cy, r, "ink", "active", 1.8)
    pts = circle_points(cx, cy, r, [87, 6, -39, -108, -155, 141])
    for p, q in itertools.combinations(pts, 2):
        f.line(p[0], p[1], q[0], q[1], "ink", 1.2)
    for p in pts:
        f.dot(p[0], p[1], "path", 4.5)
    for number, (x, y) in enumerate(chord_regions(pts, cx, cy, r), start=1):
        f.text(x, y + 3.5, str(number), "path", 10.5, bold=True)
    f.text(400, 112, "6 points", "ink", 15, "start", bold=True)
    f.text(400, 138, "15 lines", "ink", 15, "start")
    f.text(400, 172, "31 regions,", "warn", 19, "start", bold=True)
    f.text(400, 196, "and not 32", "warn", 15, "start")
    return f


# -- contradiction and contrapositive ----------------------------------------


@figure("proofs-contradiction-shape")
def _():
    f = Fig(660, 196, "Four boxes in a row, joined by arrows. First: suppose the claim is false. Second and third: correct steps. Fourth: something impossible. An arrow leads back from the fourth box to the first, labelled: so the supposition is false, and the claim is true.")
    y, h = 34, 62
    boxes = [(14, 150, "warn", ["Suppose that", "the claim is false"]), (198, 116, "muted", ["a correct", "step"]), (348, 116, "muted", ["a correct", "step"]), (498, 148, "warn", ["something", "impossible"])]
    for x, w, colour, lines in boxes:
        f.rect(x, y, w, h, colour, colour, 1.8, r=8)
        two_lines(f, x + w / 2, y + 27, lines[0], lines[1], "ink", 13.5)
    for (x, w, _, _), (x2, _, _, _) in zip(boxes, boxes[1:]):
        f.line(x + w + 4, y + h / 2, x2 - 6, y + h / 2, "ink", 1.8, arrow=True)
    xa, xb, yb = 498 + 74, 14 + 75, 150
    f.poly([(xa, y + h + 4), (xa, yb), (xb, yb)], "done", None, 2)
    f.line(xb, yb, xb, y + h + 7, "done", 2, arrow=True)
    f.text((xa + xb) / 2, yb + 22, "So the supposition is false: the claim is true.", "done", 14, bold=True)
    return f


@figure("proofs-chessboard")
def _():
    f = Fig(660, 300, "A chessboard of 8 by 8 squares in two colours. The top left and the bottom right corner squares, both light, are cut off. One domino lies on two neighbouring squares, one dark and one light. Beside the board: 32 dark squares, 30 light squares, 31 dominoes.")
    x0, y0, s = 40, 22, 32
    for row in range(8):
        for col in range(8):
            if (row, col) in ((0, 0), (7, 7)):
                f.rect(x0 + col * s, y0 + row * s, s, s, "muted", None, 1, dash=True)
                continue
            dark = (row + col) % 2 == 1
            f.rect(x0 + col * s, y0 + row * s, s, s, "ink", "solid-muted" if dark else None, 1)
    f.rect(x0 + 3 * s + 4, y0 + 4 * s + 4, 2 * s - 8, s - 8, "path", "active", 2.4, r=7)
    f.text(x0 + 4 * s, y0 + 4 * s + s / 2 + 5, "domino", "path", 12, bold=True)
    f.text(x0 + s / 2, y0 + s / 2 + 4, "cut", "muted", 11)
    f.text(x0 + 7.5 * s, y0 + 7.5 * s + 4, "cut", "muted", 11)
    tx = 350
    f.text(tx, 96, "32 dark squares", "ink", 16, "start", bold=True)
    f.text(tx, 124, "30 light squares", "ink", 16, "start", bold=True)
    f.text(tx, 164, "31 dominoes would cover", "muted", 14, "start")
    f.text(tx, 186, "31 dark and 31 light squares.", "muted", 14, "start")
    return f


# -- paper lab: the diagonal argument ----------------------------------------

LAB_ROWS = ["mmmmmm", "wwwwww", "mwmwmw", "wmmwmm", "mmwwmw", "wmwwwm"]


@figure("lab-diagonal")
def _():
    f = Fig(660, 322, "A table of letters. Six rows, named E 1 to E 6, each with six letters m or w and then dots. The letters on the diagonal, m, w, m, w, m, m, are marked. Below the table is the new sequence E 0, made by changing each marked letter: w, m, w, m, w, w.")
    x0, y0, s = 150, 30, 36
    for col in range(6):
        f.text(x0 + col * s + s / 2, y0 - 8, str(col + 1), "muted", 11.5)
    for row, letters in enumerate(LAB_ROWS):
        y = y0 + row * s
        f.text(x0 - 16, y + s / 2 + 5, f"*E*{'₁₂₃₄₅₆'[row]}", "ink", 15, "end")
        for col, letter in enumerate(letters):
            x = x0 + col * s
            if row == col:
                f.rect(x + 3, y + 3, s - 6, s - 6, "path", "active", 2, r=6)
            f.text(x + s / 2, y + s / 2 + 5, letter, "path" if row == col else "ink", 16, bold=row == col, mono=True)
        f.text(x0 + 6 * s + 14, y + s / 2 + 5, "...", "muted", 15)
    f.text(x0 + 3 * s, y0 + 6 * s + 14, "...", "muted", 15)
    yb = y0 + 6 * s + 40
    f.text(x0 - 16, yb + s / 2 + 5, "*E*₀", "done", 15, "end", bold=True)
    for col in range(6):
        x = x0 + col * s
        new = "w" if LAB_ROWS[col][col] == "m" else "m"
        f.rect(x + 3, yb + 3, s - 6, s - 6, "done", "done", 2, r=6)
        f.text(x + s / 2, yb + s / 2 + 5, new, "done", 16, bold=True, mono=True)
    f.text(x0 + 6 * s + 14, yb + s / 2 + 5, "...", "muted", 15)
    tx = 420
    f.text(tx, 96, "Walk down the diagonal.", "path", 14, "start", bold=True)
    f.text(tx, 118, "Row *n*, letter *n*.", "path", 13.5, "start")
    f.text(tx, yb + 8, "Change every letter:", "done", 14, "start", bold=True)
    f.text(tx, yb + 30, "m becomes w, w becomes m.", "done", 13.5, "start")
    return f
