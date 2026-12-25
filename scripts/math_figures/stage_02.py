"""Figures of Stage 2, Reading and reasoning."""

from __future__ import annotations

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
