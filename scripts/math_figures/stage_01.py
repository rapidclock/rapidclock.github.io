"""Figures of Stage 1, Algebra refresher."""

from __future__ import annotations

import math

from . import Axes, Fig, figure, n, show  # noqa: F401

L = 130  # where the bars start: room for a label on the left
BW = 360  # width of a bar that stands for one whole


@figure("fractions-quarters")
def _():
    f = Fig(600, 112, "A bar for one whole, and the same bar cut into four equal parts with three of them filled.")
    f.text(L - 14, 31, "one whole", "muted", 14, "end")
    f.bar(L, 16, BW, 30, 1, 1, "muted")
    f.text(L - 14, 79, "in quarters", "muted", 14, "end")
    f.bar(L, 64, BW, 30, 4, 3, "path", "3/4", "path")
    return f


@figure("fractions-equivalent")
def _():
    f = Fig(600, 112, "Three of four parts cover the same length as six of eight parts.")
    f.text(L - 14, 31, "3/4", "path", 15, "end")
    f.bar(L, 16, BW, 30, 4, 3, "path")
    f.text(L - 14, 79, "6/8", "path", 15, "end")
    f.bar(L, 64, BW, 30, 8, 6, "path")
    f.line(L + BW * 0.75, 10, L + BW * 0.75, 102, "active", 1.5, dash=True)
    f.text(L + BW + 14, 55, "same amount", "active", 13, "start")
    return f


@figure("fractions-adding")
def _():
    f = Fig(600, 166, "A half is three sixths, a third is two sixths, and together they are five sixths.")
    rows = [("1/2", 3, "path", "= 3/6"), ("1/3", 2, "done", "= 2/6")]
    for i, (name, filled, colour, right) in enumerate(rows):
        y = 14 + i * 46
        f.text(L - 14, y + 15, name, colour, 15, "end")
        f.bar(L, y, BW, 30, 6, filled, colour, right, colour)
    y = 14 + 2 * 46 + 8
    f.text(L - 14, y + 15, "sum", "ink", 15, "end")
    f.rect(L, y, BW * 3 / 6, 30, "path", "path", 0)
    f.rect(L + BW * 3 / 6, y, BW * 2 / 6, 30, "done", "done", 0)
    f.bar(L, y, BW, 30, 6, 0, "path", "= 5/6")
    return f


@figure("fractions-of")
def _():
    f = Fig(600, 236, "A rectangle cut into four columns and three rows. Three columns are lightly shaded, and two rows of those three columns are strongly shaded: six of twelve cells.")
    x, y, w, h = 150, 46, 300, 150
    cw, ch = w / 4, h / 3
    f.rect(x, y, 3 * cw, h, "path", "path", 0)
    f.rect(x, y, 3 * cw, 2 * ch, "active", "active", 0)
    for i in range(1, 4):
        f.line(x + i * cw, y, x + i * cw, y + h, "ink", 1)
    for j in range(1, 3):
        f.line(x, y + j * ch, x + w, y + j * ch, "ink", 1)
    f.rect(x, y, w, h, "ink", None, 1.5)
    f.brace(x, x + 3 * cw, y - 8, "3/4 of the width", "path", below=False)
    f.poly([(x - 8, y), (x - 14, y), (x - 14, y + 2 * ch), (x - 8, y + 2 * ch)], "active", None, 1.2)
    f.text(x - 22, y + ch, "2/3 of the height", "active", 13, "end")
    f.text(x + w / 2, y + h + 22, "12 cells in the whole, 6 strongly shaded: 6/12 = 1/2", "ink", 14)
    return f


@figure("fractions-how-many-fit")
def _():
    f = Fig(600, 124, "Three quarters of a bar, and below it the same length counted off in six eighths.")
    f.text(L - 14, 31, "3/4", "path", 15, "end")
    f.bar(L, 16, BW, 30, 4, 3, "path")
    f.text(L - 14, 79, "eighths", "done", 14, "end")
    f.bar(L, 64, BW, 30, 8, 6, "done")
    for i in range(6):
        f.text(L + BW * (i + 0.5) / 8, 79, str(i + 1), "ink", 14, bold=True)
    f.text(L + BW * 3 / 8, 112, "six eighths fit into three quarters", "muted", 13)
    return f


@figure("fractions-ratio")
def _():
    f = Fig(600, 130, "A bar of five equal parts: two are syrup and three are water.")
    x, w = 120, 360
    f.rect(x, 40, w * 2 / 5, 34, "path", "path", 0)
    f.rect(x + w * 2 / 5, 40, w * 3 / 5, 34, "done", "done", 0)
    f.bar(x, 40, w, 34, 5, 0)
    f.text(x + w * 1 / 5, 57, "syrup", "path", 14, bold=True)
    f.text(x + w * 3.5 / 5, 57, "water", "done", 14, bold=True)
    f.brace(x, x + w * 2 / 5, 32, "2 parts", "path", below=False)
    f.brace(x + w * 2 / 5, x + w, 32, "3 parts", "done", below=False)
    f.brace(x, x + w, 82, "the mix: 5 parts, so syrup is 2/5 of it", "ink")
    return f


@figure("powers-root-squares")
def _():
    f = Fig(600, 190, "Three squares: one of area 9 with side 3, one of area 4 with side 2, and one of area 2 whose side is the square root of 2, about 1.41.")
    u = 44  # one unit of length
    base = 150
    x = 40
    for side, area, label, colour in ((3, "9", "3", "path"), (2, "4", "2", "done"), (2**0.5, "2", "√2 ≈ 1.41", "active")):
        s = side * u
        f.rect(x, base - s, s, s, colour, colour, 1.5)
        if side == int(side):
            for i in range(1, int(side)):
                f.line(x + i * u, base - s, x + i * u, base, colour, 0.8)
                f.line(x, base - i * u, x + s, base - i * u, colour, 0.8)
        f.text(x + s / 2, base - s / 2, f"area {area}", colour, 14, bold=True)
        f.brace(x, x + s, base + 4, f"side {label}", "ink")
        x += s + 90
    return f


@figure("powers-of-ten")
def _():
    f = Fig(640, 150, "A line of lengths from ten to the minus ten metres to ten to the twelve metres, with an atom, a red blood cell, a grain of sand, a person, Mount Everest, the Earth, the distance to the Moon and the distance to the Sun marked on it.")
    lo, hi = -10, 12
    x0, w, y = 30, 580, 78
    X = lambda e: x0 + (e - lo) / (hi - lo) * w  # noqa: E731
    f.line(x0 - 12, y, x0 + w + 12, y, "ink", 1.5, arrow=True)
    sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
    for e in range(lo, hi + 1):
        big = e % 2 == 0
        f.line(X(e), y - (6 if big else 3), X(e), y + (6 if big else 3), "ink", 1.2 if big else 0.8)
        if big:
            f.text(X(e), y + 20, "1" if e == 0 else "10" + str(e).translate(sup), "muted", 12)
    import math

    things = [("atom", 1e-10, -1), ("red blood cell", 7.5e-6, 1), ("grain of sand", 1e-3, -1), ("person", 1.7, 1), ("Everest", 8.8e3, -1), ("Earth", 1.27e7, 1), ("to the Moon", 3.84e8, -1), ("to the Sun", 1.5e11, 1)]
    for name, metres, side in things:
        px = X(math.log10(metres))
        f.dot(px, y, "path", 4)
        if side > 0:
            f.line(px, y - 8, px, y - 30, "path", 1)
            f.text(px, y - 40, name, "path", 12.5)
        else:
            f.line(px, y + 30, px, y + 44, "path", 1)
            f.text(px, y + 54, name, "path", 12.5)
    return f


@figure("expressions-distribute")
def _():
    f = Fig(600, 170, "A rectangle of height a, split into a part of width b and a part of width c. The areas of the parts are a times b and a times c.")
    x, y, h, wb, wc = 150, 40, 80, 190, 110
    f.rect(x, y, wb, h, "path", "path")
    f.rect(x + wb, y, wc, h, "done", "done")
    f.text(x + wb / 2, y + h / 2, "*a* · *b*", "path", 17, bold=True)
    f.text(x + wb + wc / 2, y + h / 2, "*a* · *c*", "done", 17, bold=True)
    f.brace(x, x + wb, y - 8, "*b*", "path", below=False, size=15)
    f.brace(x + wb, x + wb + wc, y - 8, "*c*", "done", below=False, size=15)
    f.text(x - 18, y + h / 2, "*a*", "ink", 15)
    f.brace(x, x + wb + wc, y + h + 8, "*b* + *c*", "ink", size=15)
    return f


@figure("expressions-garden")
def _():
    f = Fig(600, 300, "A square of side 30 plus 5, cut into the old square of 30 by 30, two strips of 30 by 5 and a small corner of 5 by 5.")
    x, y, a, b = 170, 36, 180, 52  # the strip is drawn wider than to scale, so that its label fits
    f.rect(x, y, a, a, "path", "path")
    f.rect(x + a, y, b, a, "active", "active")
    f.rect(x, y + a, a, b, "active", "active")
    f.rect(x + a, y + a, b, b, "compare", "compare")
    f.text(x + a / 2, y + a / 2 - 10, "old garden", "path", 14)
    f.text(x + a / 2, y + a / 2 + 12, "30 × 30 = 900", "path", 16, bold=True)
    f.text(x + a + b / 2, y + a / 2 - 9, "30 × 5", "active", 13)
    f.text(x + a + b / 2, y + a / 2 + 9, "150", "active", 15, bold=True)
    f.text(x + a / 2, y + a + b / 2, "5 × 30 = 150", "active", 15, bold=True)
    f.text(x + a + b / 2, y + a + b / 2, "25", "compare", 15, bold=True)
    f.brace(x, x + a, y - 8, "30", "ink", below=False, size=14)
    f.brace(x + a, x + a + b, y - 8, "5", "ink", below=False, size=14)
    f.text(x - 16, y + a / 2, "30", "ink", 14, "end")
    f.text(x - 16, y + a + b / 2, "5", "ink", 14, "end")
    f.text(x + a + b + 20, y + a + b / 2, "the guess", "compare", 13, "start")
    return f


@figure("expressions-frame")
def _():
    f = Fig(600, 300, "A photo of 20 by 30 centimetres inside a frame of width w. The frame consists of four strips along the sides of the photo and four square corners.")
    x, y, pw, ph, w = 190, 46, 140, 190, 34
    X, Y = x - w, y - w
    # corners and strips
    for cx, cy in ((X, Y), (x + pw, Y), (X, y + ph), (x + pw, y + ph)):
        f.rect(cx, cy, w, w, "compare", "compare", 1)
    f.rect(x, Y, pw, w, "active", "active", 1)
    f.rect(x, y + ph, pw, w, "active", "active", 1)
    f.rect(X, y, w, ph, "active", "active", 1)
    f.rect(x + pw, y, w, ph, "active", "active", 1)
    f.rect(x, y, pw, ph, "path", "path", 1.5)
    f.text(x + pw / 2, y + ph / 2 - 10, "photo", "path", 14)
    f.text(x + pw / 2, y + ph / 2 + 10, "20 × 30", "path", 16, bold=True)
    f.text(x + pw / 2, Y + w / 2, "20 · *w*", "active", 13)
    f.text(x + pw + w / 2, y + ph / 2, "30·*w*", "active", 11)
    f.text(X + w / 2, Y + w / 2, "*w*²", "compare", 12)
    f.brace(X, x + pw + w, y + ph + w + 6, "20 + 2*w*", "ink", size=14)
    f.text(x + pw + w + 16, y + ph / 2 + 60, "four strips: 100*w*", "active", 13, "start")
    f.text(x + pw + w + 16, Y + w / 2, "four corners: 4*w*²", "compare", 13, "start")
    f.poly([(X - 8, Y), (X - 14, Y), (X - 14, y + ph + w), (X - 8, y + ph + w)], "ink", None, 1.2)
    f.text(X - 22, y + ph / 2, "30 + 2*w*", "ink", 14, "end")
    return f


@figure("equations-balance")
def _():
    f = Fig(640, 250, "Three balances. First: three boxes marked x and two unit weights balance eleven unit weights. Second: three boxes balance nine weights. Third: one box balances three weights.")
    mid = 345

    def row(y, boxes, left_units, right_units, label):
        f.line(150, y, 610, y, "ink", 2)
        f.poly([(mid, y), (mid - 9, y + 14), (mid + 9, y + 14)], "ink", "ink", 1.5, closed=True)
        x = mid - 16
        for _ in range(left_units):
            f.circle(x - 8, y - 10, 8, "active", "active")
            x -= 19
        x -= 4
        for _ in range(boxes):
            f.rect(x - 26, y - 28, 26, 26, "path", "path", 1.5, r=3)
            f.text(x - 13, y - 15, "*x*", "path", 15, bold=True)
            x -= 31
        x = mid + 16
        for _ in range(right_units):
            f.circle(x + 8, y - 10, 8, "active", "active")
            x += 19
        f.text(20, y - 12, label, "ink", 16, "start", bold=True)

    row(50, 3, 2, 11, "3*x* + 2 = 11")
    f.text(mid, 88, "take 2 unit weights off both pans", "muted", 13)
    row(138, 3, 0, 9, "3*x* = 9")
    f.text(mid, 176, "share each pan into 3 equal parts, keep one", "muted", 13)
    row(226, 1, 0, 3, "*x* = 3")
    return f


@figure("equations-undo")
def _():
    f = Fig(640, 150, "A chain from x through times 3 and plus 12 to 45, and below it the way back from 45 through minus 12 and divide by 3 to 11.")
    xs = [90, 290, 490]
    top, bottom = 40, 110

    def box(x, y, label, colour):
        f.rect(x - 42, y - 17, 84, 34, colour, colour, 1.5, r=6)
        f.text(x, y, label, colour, 16, bold=True)

    for (y, labels, colour) in ((top, ("*x*", "3*x*", "3*x* + 12"), "path"), (bottom, ("11", "33", "45"), "done")):
        for x, label in zip(xs, labels):
            box(x, y, label, colour)
    for i, op in enumerate(("× 3", "+ 12")):
        f.line(xs[i] + 46, top, xs[i + 1] - 48, top, "path", 1.5, arrow=True)
        f.text((xs[i] + xs[i + 1]) / 2, top - 14, op, "path", 14)
    for i, op in enumerate(("÷ 3", "− 12")):
        f.line(xs[i + 1] - 46, bottom, xs[i] + 48, bottom, "done", 1.5, arrow=True)
        f.text((xs[i] + xs[i + 1]) / 2, bottom + 16, op, "done", 14)
    f.text(600, top, "build", "path", 13)
    f.text(600, bottom, "undo", "done", 13)
    f.line(xs[2], top + 19, xs[2], bottom - 19, "muted", 1.2, dash=True)
    f.text(xs[2] + 8, (top + bottom) / 2, "= 45", "muted", 13, "start")
    return f


def stretch(f, X, y, a, b, colour, left="filled", right="filled", line=None):
    """Mark the numbers from a to b on a number line. An end of None runs off that side of the line."""
    lo, hi = line
    x1 = X(lo) - 16 if a is None else X(a)
    x2 = X(hi) + 16 if b is None else X(b)
    f.line(x1, y, x2, y, colour, 5)
    if a is None:
        f.head(x2, y, x1 - 2, y, colour, 11)
    else:
        (f.dot if left == "filled" else f.hollow)(X(a), y, colour, 6)
    if b is None:
        f.head(x1, y, x2 + 2, y, colour, 11)
    else:
        (f.dot if right == "filled" else f.hollow)(X(b), y, colour, 6)


@figure("inequalities-rays")
def _():
    f = Fig(640, 150, "Two number lines. On the first, everything to the left of 10 is marked, with a hollow circle at 10. On the second, 3 and everything to its right is marked, with a filled circle at 3.")
    for y, label, colour, a, b, kind in ((40, "*x* < 10", "path", None, 10, "hollow"), (110, "*x* ≥ 3", "done", 3, None, "filled")):
        f.text(20, y, label, colour, 17, "start", bold=True)
        X = f.number_line(150, y, 440, 0, 12, 1)
        stretch(f, X, y, a, b, colour, kind, kind, (0, 12))
    f.text(150 + 440 * 10 / 12, 18, "10 is not a solution", "path", 12)
    f.text(150 + 440 * 3 / 12, 88, "3 is a solution", "done", 12)
    return f


@figure("inequalities-mirror")
def _():
    f = Fig(640, 190, "A number line from minus 6 to 6. The points 2 and 5 are reflected in zero to minus 2 and minus 5. On the right, 2 lies left of 5. On the left, minus 2 lies right of minus 5.")
    y = 120
    X = f.number_line(60, y, 520, -6, 6, 1)
    f.line(X(0), 22, X(0), y + 34, "muted", 1.2, dash=True)
    f.text(X(0), 12, "mirror at 0", "muted", 12)
    for v, r, colour in ((2, 2, "path"), (5, 5, "done")):
        cx = X(0)
        rad = X(v) - cx
        f.poly([(cx + rad * math.cos(math.radians(t)), y - 0.38 * rad * math.sin(math.radians(t))) for t in range(0, 181, 4)], colour, None, 1.3)
        f.dot(X(v), y, colour, 6)
        f.dot(X(-v), y, colour, 6)
        f.head(X(-v) + 1.5, y - 16, X(-v), y - 7, colour, 7)
    f.text(X(3.5), y + 44, "2 < 5", "ink", 16, bold=True)
    f.text(X(3.5), y + 62, "2 is on the left", "muted", 12)
    f.text(X(-3.5), y + 44, "−2 > −5", "ink", 16, bold=True)
    f.text(X(-3.5), y + 62, "−2 is on the right", "muted", 12)
    return f


@figure("inequalities-and-or")
def _():
    f = Fig(640, 170, "Two number lines. The first marks the numbers between 18 and 24, with a hollow circle at 18 and a filled circle at 24. The second marks everything left of 99 and everything right of 101, with hollow circles at both.")
    y = 44
    f.text(20, y - 10, "and", "path", 15, "start", bold=True)
    f.text(20, y + 10, "18 < *T* ≤ 24", "path", 14, "start")
    X = f.number_line(190, y, 400, 14, 28, 2)
    stretch(f, X, y, 18, 24, "path", "hollow", "filled", (14, 28))
    f.text(X(21), y - 18, "both hold here", "path", 12)
    y = 126
    f.text(20, y - 10, "or", "active", 15, "start", bold=True)
    f.text(20, y + 10, "*L* < 99 or *L* > 101", "active", 14, "start")
    X = f.number_line(190, y, 400, 97, 103, 1)
    stretch(f, X, y, None, 99, "active", "hollow", "hollow", (97, 103))
    stretch(f, X, y, 101, None, "active", "hollow", "hollow", (97, 103))
    f.text(X(100), y - 18, "neither holds here", "muted", 12)
    return f


@figure("inequalities-distance")
def _():
    f = Fig(640, 200, "Two number lines with centre 4 and radius 3. On the first, the numbers from 1 to 7 are marked. On the second, the numbers up to 1 and the numbers from 7 onwards are marked.")
    y = 62
    f.text(20, y - 10, "|*x* − 4| ≤ 3", "path", 16, "start", bold=True)
    f.text(20, y + 10, "within 3 of 4", "path", 12, "start")
    X = f.number_line(180, y, 420, -2, 10, 1)
    stretch(f, X, y, 1, 7, "path", line=(-2, 10))
    f.line(X(4), y - 9, X(4), y + 9, "ink", 2)
    f.brace(X(1) + 2, X(4) - 2, y - 14, "3", "path", below=False)
    f.brace(X(4) + 2, X(7) - 2, y - 14, "3", "path", below=False)
    y = 152
    f.text(20, y - 10, "|*x* − 4| ≥ 3", "active", 16, "start", bold=True)
    f.text(20, y + 10, "at least 3 away from 4", "active", 12, "start")
    X = f.number_line(180, y, 420, -2, 10, 1)
    stretch(f, X, y, None, 1, "active", line=(-2, 10))
    stretch(f, X, y, 7, None, "active", line=(-2, 10))
    f.line(X(4), y - 9, X(4), y + 9, "ink", 2)
    f.text(X(4), y - 20, "centre 4", "muted", 12)
    return f


@figure("lines-plane")
def _():
    f = Fig(600, 340, "A coordinate plane with the points (3, 2), (minus 2, 3), (minus 4, minus 2) and (2, minus 3). Dashed lines show that (3, 2) lies 3 to the right and 2 up.")
    ax = Axes(f, (140, 34, 320, 272), (-5, 5), (-4.25, 4.25), tick_labels=True)
    ax.seg(3, 0, 3, 2, "path", 1.5, dash=True)
    ax.seg(0, 2, 3, 2, "path", 1.5, dash=True)
    ax.dot(3, 2, "path", "(3, 2)", size=14)
    ax.dot(-2, 3, "done", "(−2, 3)", dx=-8, anchor="end", size=14)
    ax.dot(-4, -2, "active", "(−4, −2)", dx=0, dy=16, anchor="middle", size=14)
    ax.dot(2, -3, "compare", "(2, −3)", dy=16, size=14)
    ax.label(1.5, 0, "3 to the right", "path", 12, dy=-9)
    ax.label(3, 1, "2 up", "path", 12, "start", dx=7)
    f.text(ax.X(0) + 7, ax.Y(0) + 28, "origin", "muted", 11, "start")
    return f


@figure("lines-print-shop")
def _():
    f = Fig(640, 370, "Cost against number of copies. A line starts at 1,100 on the cost axis and passes through the two quotes, 200 copies for 1,900 and 500 copies for 3,100. A dashed line from the origin passes through the second quote only.")
    ax = Axes(f, (80, 36, 480, 280), (0, 900), (0, 5000), grid=(100, 500), ticks=(100, 1000), xname="", yname="", fmt=lambda v: f"{int(v):,}")
    f.text(80 + 480 + 10, 36 + 280 + 30, "copies", "ink", 13, "end")
    f.text(80, 16, "cost", "ink", 13)
    ax.plot(lambda x: 6.2 * x, "warn", 1.6, domain=(0, 806), dash=True)
    ax.label(770, 4960, "6.20 per copy", "warn", 12, "end", dx=-14, dy=-2)
    ax.plot(lambda x: 4 * x + 1100, "path", 2.5)
    ax.seg(200, 1900, 500, 1900, "active", 1.5, dash=True)
    ax.seg(500, 1900, 500, 3100, "active", 1.5, dash=True)
    ax.label(350, 1900, "run 300", "active", 12, dy=13)
    ax.label(500, 2500, "rise 1,200", "active", 12, "start", dx=8)
    ax.dot(200, 1900, "path", "(200, 1,900)", dx=-8, dy=-14, anchor="end")
    ax.dot(500, 3100, "path", "(500, 3,100)", dx=-8, dy=-14, anchor="end")
    ax.dot(800, 4300, "done", "800 copies: 4,300", dx=10, dy=15)
    ax.seg(150, 520, 8, 1040, "muted", 1)
    ax.label(158, 450, "starts at 1,100, before the first copy", "compare", 12, "start")
    ax.dot(0, 1100, "compare")
    ax.dot(200, 1240, "warn", hollow=True)
    return f


@figure("lines-slope-signs")
def _():
    f = Fig(640, 186, "Four small pictures of lines: a rising line with slope 2, a falling line with slope minus one half, a flat line with slope 0 and a vertical line with no slope.")
    panels = (("*m* = 2", "rises", "done", (-1, -2, 1, 2)), ("*m* = −½", "falls", "active", (-2, 1, 2, -1)), ("*m* = 0", "flat", "path", (-2, 0.8, 2, 0.8)), ("no slope", "vertical", "compare", (0.8, -2, 0.8, 2)))
    for i, (top, bottom, colour, (x1, y1, x2, y2)) in enumerate(panels):
        cx, cy, u = 88 + i * 155, 76, 26
        f.rect(cx - 62, cy - 58, 124, 116, "muted", None, 1, r=4)
        f.line(cx - 56, cy, cx + 56, cy, "muted", 1)
        f.line(cx, cy + 52, cx, cy - 52, "muted", 1)
        f.line(cx + x1 * u, cy - y1 * u, cx + x2 * u, cy - y2 * u, colour, 3)
        f.text(cx, cy + 76, top, colour, 15, bold=True)
        f.text(cx, cy + 95, bottom, colour, 12)
    return f


@figure("lines-perpendicular")
def _():
    f = Fig(600, 300, "Two lines through the origin at a right angle. The first has a slope triangle with run 3 and rise 2. Turned by a quarter turn, the triangle has a run of minus 2 and a rise of 3.")
    ax = Axes(f, (120, 30, 360, 240), (-4, 5), (-1, 5), tick_labels=False)
    ax.area([(0, 0), (3, 0), (3, 2)], "path")
    ax.area([(0, 0), (0, 3), (-2, 3)], "active")
    ax.plot(lambda x: 2 * x / 3, "path", 2.5, domain=(-1.5, 5))
    ax.plot(lambda x: -1.5 * x, "active", 2.5, domain=(-3.3, 0.66))
    ax.seg(0, 0, 3, 0, "path", 2)
    ax.seg(3, 0, 3, 2, "path", 2)
    ax.seg(0, 0, 0, 3, "active", 2)
    ax.seg(0, 3, -2, 3, "active", 2)
    ax.dot(3, 2, "path", "(3, 2)", dx=12, dy=10)
    ax.dot(-2, 3, "active", "(−2, 3)", dx=-16, dy=4, anchor="end")
    ax.label(1.5, 0, "run 3", "path", 12, dy=14)
    ax.label(3, 1, "rise 2", "path", 12, "start", dx=8)
    ax.label(0, 1.6, "rise 3", "active", 12, "start", dx=7)
    ax.label(-1, 3, "run −2", "active", 12, dy=-11)
    ax.label(4.3, 2.2, "slope 2/3", "path", 13, bold=True)
    ax.label(-3.2, 4.1, "slope −3/2", "active", 13, "end", bold=True)
    # the mark of a right angle at the origin
    k = 0.28
    c, s = 3 / 13**0.5 * k, 2 / 13**0.5 * k
    f.poly([(ax.X(c), ax.Y(s)), (ax.X(c - s), ax.Y(s + c)), (ax.X(-s), ax.Y(c))], "ink", None, 1.2)
    return f


@figure("lines-distance")
def _():
    f = Fig(600, 300, "The points (1, 2) and (5, 5) joined by a line of length 5. Below it, a run of 4 and a rise of 3 complete a right-angled triangle.")
    ax = Axes(f, (160, 30, 280, 240), (0, 7), (0, 6))
    ax.area([(1, 2), (5, 2), (5, 5)], "path")
    ax.seg(1, 2, 5, 2, "active", 2)
    ax.seg(5, 2, 5, 5, "active", 2)
    ax.seg(1, 2, 5, 5, "path", 3)
    ax.dot(1, 2, "path", "(1, 2)", dx=0, dy=17, anchor="middle")
    ax.dot(5, 5, "path", "(5, 5)", dx=8, dy=-10)
    ax.dot(3, 3.5, "done", "midpoint (3, 3.5)", dx=-10, dy=-12, anchor="end")
    ax.label(3, 2, "run 5 − 1 = 4", "active", 12, dy=14)
    ax.label(5, 3.5, "rise 5 − 2 = 3", "active", 12, "start", dx=8)
    ax.label(3.6, 3.5, "5", "path", 15, dx=8, dy=14, bold=True)
    f.rect(ax.X(5) - 10, ax.Y(2) - 10, 10, 10, "ink", None, 1.2)
    return f


@figure("lines-pythagoras")
def _():
    f = Fig(420, 330, "A large square. Each side is split into a long piece a and a short piece b. In every corner sits the same right-angled triangle with the short sides a and b. Their long sides, each c, enclose a tilted square.")
    x, y, a, b = 70, 24, 160, 112
    s = a + b
    corners = [(x, y), (x + s, y), (x + s, y + s), (x, y + s)]
    tips = [(x + a, y), (x + s, y + a), (x + b, y + s), (x, y + b)]
    for i, (cx, cy) in enumerate(corners):
        f.poly([(cx, cy), tips[i], tips[i - 1], (cx, cy)], "path", "path", 1.6)
    f.poly([*tips, tips[0]], "done", "done", 2.6)
    for text, px, py in (("a", x + a / 2, y - 11), ("b", x + a + b / 2, y - 11), ("a", x + s + 14, y + a / 2), ("b", x + s + 14, y + a + b / 2), ("a", x + b + a / 2, y + s + 14), ("b", x + b / 2, y + s + 14), ("b", x - 14, y + b / 2), ("a", x - 14, y + b + a / 2)):
        f.text(px, py, text, "path", 16, "middle", bold=True)
    mid = (x + s / 2, y + s / 2)
    f.text(*mid, "c²", "done", 20, "middle", bold=True)
    f.text(x + a / 2 + 12, y + b / 2 + 16, "c", "done", 16, "middle", bold=True)
    return f


@figure("lines-stopping")
def _():
    f = Fig(640, 370, "Stopping distance against speed. The six values of the table bend upwards. A straight line through the first two falls below the others and is 29 metres short at 70 miles per hour.")
    ax = Axes(f, (80, 36, 480, 280), (0, 80), (0, 110), grid=(10, 10), ticks=(10, 20), xname="", yname="")
    f.text(80 + 480 + 10, 36 + 280 + 30, "speed (mph)", "ink", 13, "end")
    f.text(80, 16, "metres", "ink", 13)
    table = [(20, 12), (30, 23), (40, 36), (50, 53), (60, 73), (70, 96)]
    ax.plot(lambda v: 1.1 * v - 10, "path", 2.5, domain=(12, 78))
    ax.seg(70, 67, 70, 96, "warn", 2, dash=True)
    ax.label(70, 81.5, "29 m short", "warn", 13, "start", dx=8, bold=True)
    f.poly([(ax.X(v), ax.Y(d)) for v, d in table], "compare", None, 1.2, dash=True)
    for v, d in table:
        ax.dot(v, d, "compare")
    ax.dot(70, 67, "path", "line: 67", dx=8, dy=12, hollow=True)
    ax.label(70, 96, "table: 96", "compare", 13, "end", dx=-10, dy=-8)
    ax.label(25, 17.5, "the line is fitted to these two", "path", 12, "start", dx=14, dy=14)
    return f


@figure("systems-blend")
def _():
    f = Fig(640, 370, "Two lines in a plane with kilograms of A along x and kilograms of B along y. The line a plus b equals 50 and the line 12a plus 20b equals 750 cross at 31.25 and 18.75.")
    ax = Axes(f, (90, 36, 470, 282), (0, 70), (0, 60), grid=(10, 10), ticks=(10, 10), xname="", yname="")
    f.text(90 + 470 + 10, 36 + 282 + 30, "kg of A", "ink", 13, "end")
    f.text(90, 16, "kg of B", "ink", 13)
    ax.plot(lambda a: 50 - a, "path", 2.5, domain=(0, 50))
    ax.plot(lambda a: (750 - 12 * a) / 20, "done", 2.5, domain=(0, 62.5))
    ax.seg(31.25, 0, 31.25, 18.75, "muted", 1.2, dash=True)
    ax.seg(0, 18.75, 31.25, 18.75, "muted", 1.2, dash=True)
    ax.dot(31.25, 18.75, "compare", "(31.25, 18.75)", dx=-10, dy=17, anchor="end", size=14)
    ax.label(9, 44, "*a* + *b* = 50", "path", 14, "start", dx=12, dy=-4, bold=True)
    ax.label(50, 7.5, "12*a* + 20*b* = 750", "done", 14, "start", dx=6, dy=-14, bold=True)
    ax.dot(30, 20, "path", hollow=True)
    ax.label(30, 20, "(30, 20): the right weight, but it costs 760", "path", 12, "start", dx=10, dy=-13)
    return f


@figure("systems-elimination")
def _():
    f = Fig(600, 320, "The lines 2x plus 3y equals 12 and 5x minus 4y equals 7 cross at the point 3, 2. A dashed vertical line x equals 3 and a dashed horizontal line y equals 2 pass through the same point.")
    ax = Axes(f, (130, 30, 340, 255), (-1, 7), (-1, 5))
    ax.plot(lambda x: (12 - 2 * x) / 3, "path", 2.5)
    ax.plot(lambda x: (5 * x - 7) / 4, "done", 2.5)
    ax.seg(3, -1, 3, 5, "active", 1.8, dash=True)
    ax.seg(-1, 2, 7, 2, "active", 1.8, dash=True)
    ax.dot(3, 2, "compare", "(3, 2)", dx=26, dy=-12, size=14)
    ax.label(0.2, 3.9, "2*x* + 3*y* = 12", "path", 13, "start", dx=4, dy=-12, bold=True)
    ax.label(4.6, 3.4, "5*x* − 4*y* = 7", "done", 13, "start", dx=4, bold=True)
    ax.label(3, 4.6, "*x* = 3", "active", 13, "end", dx=-7)
    ax.label(6.3, 2, "*y* = 2", "active", 13, dy=-11)
    return f


@figure("systems-three-endings")
def _():
    f = Fig(640, 190, "Three small pictures: two lines that cross in one point, two parallel lines, and two lines that lie on top of each other.")
    panels = (("one solution", "the lines cross", ((-2, -1.4, 2, 1.4), (-2, 1.2, 2, -1.0)), True), ("no solution", "parallel lines", ((-2, -1.6, 2, 0.6), (-2, -0.4, 2, 1.8)), False), ("infinitely many", "the same line twice", ((-2, -1.2, 2, 1.2), (-2, -1.2, 2, 1.2)), False))
    for i, (top, bottom, lines, cross) in enumerate(panels):
        cx, cy, u = 120 + i * 200, 80, 30
        f.rect(cx - 80, cy - 62, 160, 124, "muted", None, 1, r=4)
        (x1, y1, x2, y2), (p1, q1, p2, q2) = lines
        if i == 2:
            f.line(cx + x1 * u, cy - y1 * u, cx + x2 * u, cy - y2 * u, "path", 6)
            f.line(cx + p1 * u, cy - q1 * u, cx + p2 * u, cy - q2 * u, "done", 2, dash=True)
        else:
            f.line(cx + x1 * u, cy - y1 * u, cx + x2 * u, cy - y2 * u, "path", 2.5)
            f.line(cx + p1 * u, cy - q1 * u, cx + p2 * u, cy - q2 * u, "done", 2.5)
        if cross:
            # crossing of y = 0.7x and y = -0.55x + 0.1
            x0 = 0.1 / 1.25
            f.dot(cx + x0 * u, cy - 0.7 * x0 * u, "compare", 5.5)
        f.text(cx, cy + 82, top, "ink", 15, bold=True)
        f.text(cx, cy + 100, bottom, "muted", 12)
    return f


@figure("quadratics-complete-square")
def _():
    f = Fig(640, 300, "On the left, a square of side x with two strips of 5 by x along two of its sides, and a missing corner of 5 by 5. On the right, the same shape with the corner filled in: a square of side x plus 5 with area 64.")
    s, h = 120, 70  # x and 5, not to scale with each other

    def shape(x, y, filled):
        f.rect(x, y, s, s, "path", "path")
        f.rect(x + s, y, h, s, "active", "active")
        f.rect(x, y + s, s, h, "active", "active")
        f.rect(x + s, y + s, h, h, "compare", "compare" if filled else None, 1.5, dash=not filled)
        f.text(x + s / 2, y + s / 2, "*x*²", "path", 18, bold=True)
        f.text(x + s + h / 2, y + s / 2, "5*x*", "active", 16, bold=True)
        f.text(x + s / 2, y + s + h / 2, "5*x*", "active", 16, bold=True)
        f.text(x + s + h / 2, y + s + h / 2, "25" if filled else "?", "compare", 16, bold=True)
        f.brace(x, x + s, y - 8, "*x*", "ink", below=False, size=14)
        f.brace(x + s, x + s + h, y - 8, "5", "ink", below=False, size=14)

    shape(50, 50, False)
    f.text(50 + (s + h) / 2, 272, "*x*² + 10*x* = 39", "ink", 16, bold=True)
    f.line(270, 145, 350, 145, "muted", 1.5, arrow=True)
    f.text(310, 128, "add 25", "compare", 14, bold=True)
    shape(390, 50, True)
    f.text(390 + (s + h) / 2, 272, "(*x* + 5)² = 39 + 25 = 64", "ink", 16, bold=True)
    return f


@figure("quadratics-parabola")
def _():
    f = Fig(600, 360, "The parabola y equals x squared minus 2x minus 3. It crosses the x-axis at minus 1 and 3, crosses the y-axis at minus 3 and has its lowest point at 1, minus 4. A dashed vertical line through x equals 1 is its axis.")
    ax = Axes(f, (150, 30, 300, 300), (-3, 5), (-5, 5))
    ax.seg(1, -5, 1, 5, "muted", 1.3, dash=True)
    ax.plot(lambda x: x * x - 2 * x - 3, "path", 2.8)
    ax.dot(-1, 0, "compare", "root −1", dx=-12, dy=-14, anchor="end")
    ax.dot(3, 0, "compare", "root 3", dx=12, dy=-14)
    ax.dot(1, -4, "done", "vertex (1, −4)", dx=10, dy=14)
    ax.dot(0, -3, "active", "*c* = −3", dx=-9, dy=10, anchor="end")
    ax.label(1, 4.4, "axis: *x* = 1", "muted", 12, "start", dx=7)
    return f


@figure("quadratics-discriminant")
def _():
    f = Fig(640, 200, "Three parabolas. The first crosses the x-axis twice, the second touches it once, the third stays above it.")
    panels = (("two solutions", "*b*² − 4*ac* > 0", -1.0), ("one solution", "*b*² − 4*ac* = 0", 0.0), ("no solution", "*b*² − 4*ac* < 0", 0.9))
    for i, (top, bottom, k) in enumerate(panels):
        cx, cy, u = 120 + i * 200, 96, 34
        f.rect(cx - 80, cy - 76, 160, 124, "muted", None, 1, r=4)
        f.line(cx - 72, cy, cx + 72, cy, "ink", 1.2)
        pts = []
        for j in range(-40, 41):
            x = j / 20
            y = 0.9 * x * x + k
            if y <= 2.1:
                pts.append((cx + x * u, cy - y * u))
        f.poly(pts, "path", None, 2.6)
        if k < 0:
            r = (-k / 0.9) ** 0.5
            f.dot(cx - r * u, cy, "compare", 5)
            f.dot(cx + r * u, cy, "compare", 5)
        elif k == 0:
            f.dot(cx, cy, "compare", 5)
        f.text(cx, cy + 68, top, "ink", 15, bold=True)
        f.text(cx, cy + 87, bottom, "muted", 13)
    return f


@figure("quadratics-fence")
def _():
    f = Fig(640, 370, "The area of the paddock against the length of one side: a parabola from 0 at side 0 up to 625 at side 25 and back to 0 at side 50. A horizontal line at 600 crosses it at 20 and 30. A line at 700 lies above it.")
    ax = Axes(f, (90, 36, 470, 282), (0, 50), (0, 750), grid=(5, 100), ticks=(5, 100), xname="", yname="")
    f.text(90 + 470 + 10, 36 + 282 + 30, "one side *x* (m)", "ink", 13, "end")
    f.text(90, 16, "area (m²)", "ink", 13)
    ax.seg(0, 700, 50, 700, "warn", 1.6, dash=True)
    ax.label(50, 700, "700: never reached", "warn", 12, "end", dy=-10)
    ax.seg(0, 600, 50, 600, "active", 1.6, dash=True)
    ax.label(0, 600, "600", "active", 12, "start", dx=6, dy=-9)
    ax.plot(lambda x: x * (50 - x), "path", 2.8)
    ax.seg(20, 0, 20, 600, "muted", 1.1, dash=True)
    ax.seg(30, 0, 30, 600, "muted", 1.1, dash=True)
    ax.dot(20, 600, "active", "*x* = 20", dx=-9, dy=-12, anchor="end")
    ax.dot(30, 600, "active", "*x* = 30", dx=9, dy=-12)
    ax.dot(25, 625, "done", "largest: 625 at *x* = 25", dx=0, dy=28, anchor="middle")
    return f


@figure("fractions-average-speed")
def _():
    f = Fig(640, 190, "Two bars. The distance bar has two equal halves of 120 kilometres. The time bar has a long part of 3 hours at 40 kilometres per hour and a shorter part of 2 hours at 60.")
    x, w = 150, 400
    f.text(x - 14, 52, "distance", "ink", 14, "end", bold=True)
    f.rect(x, 32, w / 2, 40, "active", "active")
    f.rect(x + w / 2, 32, w / 2, 40, "done", "done")
    f.text(x + w / 4, 52, "120 km out", "active", 14, bold=True)
    f.text(x + 3 * w / 4, 52, "120 km back", "done", 14, bold=True)
    f.text(x - 14, 122, "time", "ink", 14, "end", bold=True)
    f.rect(x, 102, w * 3 / 5, 40, "active", "active")
    f.rect(x + w * 3 / 5, 102, w * 2 / 5, 40, "done", "done")
    for i in range(1, 5):
        f.line(x + w * i / 5, 134, x + w * i / 5, 142, "ink", 1)
    f.text(x + w * 3 / 10, 122, "3 h at 40 km/h", "active", 14, bold=True)
    f.text(x + w * 4 / 5, 122, "2 h at 60 km/h", "done", 14, bold=True)
    f.brace(x, x + w, 150, "5 hours for 240 km: 48 km/h", "ink", size=14)
    return f


@figure("fractions-extraneous")
def _():
    f = Fig(600, 340, "The upper half of a parabola lying on its side, y equals the root of x plus 3, drawn solid, and its mirror image below the x-axis, drawn dashed. The line y equals x minus 3 meets the solid curve at 6, 3 and the dashed curve at 1, minus 2.")
    ax = Axes(f, (120, 30, 380, 266), (-4, 8), (-4, 4.4))
    ax.plot(lambda x: math.sqrt(x + 3), "path", 2.8, domain=(-3, 8))
    ax.plot(lambda x: -math.sqrt(x + 3), "path", 1.6, domain=(-3, 8), dash=True)
    ax.plot(lambda x: x - 3, "done", 2.5, domain=(-1, 7.4))
    ax.dot(6, 3, "compare", "(6, 3): a solution", dx=-10, dy=-13, anchor="end")
    ax.seg(2.1, -3.4, 1.12, -2.22, "muted", 1)
    ax.label(2.2, -3.6, "(1, −2): not a solution", "warn", 13, "start")
    ax.dot(1, -2, "warn", hollow=True)
    ax.label(1.6, 2.14, "*y* = √(*x* + 3)", "path", 13, dy=-24, bold=True)
    ax.label(-2.9, -1.75, "*y* = −√(*x* + 3)", "path", 12, "start", dx=0, dy=16)
    ax.label(4.4, 1.4, "*y* = *x* − 3", "done", 13, "start", dx=10, dy=6, bold=True)
    return f


@figure("fractions-lorentz")
def _():
    f = Fig(640, 360, "The Lorentz factor against speed as a fraction of the speed of light. It starts at 1, is 1.25 at 0.6 and about 7.1 at 0.99, and rises steeply towards a dashed vertical line at 1.")
    ax = Axes(f, (90, 36, 460, 270), (0, 1.1), (0, 8), grid=(0.1, 1), ticks=(0.2, 1), xname="", yname="")
    f.text(90 + 460 + 10, 36 + 270 + 30, "speed as a fraction of the speed of light", "ink", 13, "end")
    f.text(90, 16, "factor", "ink", 13)
    ax.seg(1, 0, 1, 8, "warn", 1.6, dash=True)
    ax.label(1, 4.2, "no value here", "warn", 12, "start", dx=6)
    ax.seg(0, 1, 1, 1, "muted", 1.2, dash=True)
    ax.plot(lambda r: 1 / math.sqrt(1 - r * r), "path", 2.8, domain=(0, 0.9925), samples=600)
    ax.dot(0, 1, "path")
    ax.dot(0.6, 1.25, "done", "0.6: factor 1.25", dx=-4, dy=-15, anchor="middle")
    ax.dot(0.866, 2, "done", "0.866: factor 2", dx=-10, dy=-10, anchor="end")
    ax.dot(0.99, 7.09, "done", "0.99: factor 7.09", dx=-11, dy=0, anchor="end")
    return f


@figure("units-square-metre")
def _():
    f = Fig(640, 300, "A square of 1 metre by 1 metre, cut into ten rows of ten small squares of 10 centimetres. One small square is enlarged and cut into ten rows of ten squares of 1 centimetre.")
    x, y, s = 90, 34, 230
    f.rect(x, y, s, s, "path", "path", 1.5)
    for i in range(1, 10):
        f.line(x + s * i / 10, y, x + s * i / 10, y + s, "path", 0.7)
        f.line(x, y + s * i / 10, x + s, y + s * i / 10, "path", 0.7)
    f.rect(x + s * 9 / 10, y, s / 10, s / 10, "compare", "compare", 1.5)
    f.brace(x, x + s, y - 8, "1 m = 100 cm", "ink", below=False, size=13)
    f.text(x - 12, y + s / 2, "1 m", "ink", 13, "end")
    f.text(x + s / 2, y + s + 20, "100 squares of 10 cm × 10 cm", "path", 13)
    X, Y, S = 420, 70, 150
    f.line(x + s, y, X, Y, "compare", 1, dash=True)
    f.line(x + s, y + s / 10, X, Y + S, "compare", 1, dash=True)
    f.rect(X, Y, S, S, "compare", "compare", 1.5)
    for i in range(1, 10):
        f.line(X + S * i / 10, Y, X + S * i / 10, Y + S, "compare", 0.6)
        f.line(X, Y + S * i / 10, X + S, Y + S * i / 10, "compare", 0.6)
    f.brace(X, X + S, Y - 8, "10 cm", "ink", below=False, size=13)
    f.text(X + S / 2, Y + S + 20, "each holds 100 cm²", "compare", 13)
    f.text(X + S / 2, Y + S + 46, "100 × 100 = 10,000 cm²", "ink", 15, bold=True)
    return f


@figure("lab-amdahl-bars")
def _():
    f = Fig(640, 300, "Five bars show the time of one job. Each has a part of 40 that must run in order. The part that can be shared is 60 on one processor, 30 on two, 20 on three and 10 on six. With any number of processors the bar stays longer than 40.")
    x, u, h = 150, 3.6, 30
    f.rect(x, 12, 14, 14, "compare", "compare")
    f.text(x + 22, 24, "must run in order", "compare", 13, "start")
    f.rect(x + 190, 12, 14, 14, "path", "path")
    f.text(x + 212, 24, "can be shared", "path", 13, "start")
    rows = [("1 processor", 60, "40 + 60 = 100"), ("2 processors", 30, "40 + 30 = 70"), ("3 processors", 20, "40 + 20 = 60"), ("6 processors", 10, "40 + 10 = 50"), ("any number", 1.5, "more than 40")]
    for i, (name, shared, total) in enumerate(rows):
        y = 44 + i * 48
        f.text(x - 12, y + 20, name, "ink", 14, "end")
        f.rect(x, y, 40 * u, h, "compare", "compare")
        f.text(x + 20 * u, y + 20, "40", "compare", 14, bold=True)
        f.rect(x + 40 * u, y, shared * u, h, "path", "path")
        if shared >= 20:
            f.text(x + (40 + shared / 2) * u, y + 20, n(shared), "path", 14, bold=True)
        f.text(x + (40 + shared) * u + 10, y + 20, total, "ink", 13, "start")
    f.line(x + 40 * u, 38, x + 40 * u, 44 + 4 * 48 + h + 8, "warn", 1.5, dash=True)
    f.text(x + 40 * u, 44 + 4 * 48 + h + 24, "no number of processors gets past this line", "warn", 13)
    return f


@figure("lab-amdahl-curve")
def _():
    f = Fig(640, 370, "Speedup against the number of processors, from 1 to 64, for three programs. With 40 percent in order the curve flattens under 2.5. With 20 percent it flattens under 5. With 13.3 percent it flattens under 7.5.")
    ax = Axes(f, (80, 36, 440, 280), (0, 64), (0, 8), grid=(8, 1), ticks=(8, 1), xname="", yname="")
    f.text(80 + 440 + 10, 36 + 280 + 30, "processors", "ink", 13, "end")
    f.text(80, 16, "times faster", "ink", 13)
    for s, colour, limit, name in ((0.4, "compare", 2.5, "40% in order"), (0.2, "path", 5, "20% in order"), (2 / 15, "done", 7.5, "13.3% in order")):
        ax.seg(0, limit, 64, limit, colour, 1.2, dash=True)
        ax.plot(lambda N, s=s: 1 / (s + (1 - s) / N), colour, 2.6, domain=(1, 64))
        ax.label(64, limit, f"limit {n(limit)}", colour, 13, "start", dx=8, dy=4, bold=True)
        ax.label(40, limit, name, colour, 13, "middle", dy=-9)
    ax.dot(1, 1, "ink", "1 processor: 1", dx=10, dy=16)
    return f


@figure("lab-gustafson-bars")
def _():
    f = Fig(640, 250, "Above, a run on 4 processors that takes the time 1: a short part in order, then four processors working side by side. Below, the same job on one processor: the part in order, then the four shares one after another. It takes 3.25 times as long.")
    x, u = 150, 120
    s, p, N = 0.25, 0.75, 4
    f.text(x - 12, 62, "on 4 processors", "ink", 14, "end")
    f.rect(x, 30, s * u, 56, "compare", "compare")
    f.text(x + s * u / 2, 63, "s′", "compare", 14, bold=True)
    for i in range(N):
        f.rect(x + s * u, 30 + i * 14, p * u, 14, "path", "path", 1)
    f.text(x + (s + p) * u + 10, 63, "time s′ + p′ = 1", "ink", 13, "start")
    f.brace(x + s * u, x + (s + p) * u, 92, "p′, four at once", "path", size=13)
    y = 150
    f.text(x - 12, y + 20, "on 1 processor", "ink", 14, "end")
    f.rect(x, y, s * u, 30, "compare", "compare")
    f.text(x + s * u / 2, y + 20, "s′", "compare", 14, bold=True)
    for i in range(N):
        f.rect(x + (s + i * p) * u, y, p * u, 30, "path", "path", 1)
        f.text(x + (s + (i + 0.5) * p) * u, y + 20, "p′", "path", 14, bold=True)
    f.brace(x, x + (s + N * p) * u, y + 38, "time s′ + 4p′ = 0.25 + 4 × 0.75 = 3.25", "ink", size=14)
    return f
