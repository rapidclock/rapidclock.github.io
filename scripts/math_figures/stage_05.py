"""Figures of Stage 5, Advanced algebra."""

from __future__ import annotations

import math  # noqa: F401

from . import Axes, Fig, figure, n, show  # noqa: F401

# -- 5.1 sum and product notation ---------------------------------------------


def _cell(f, x, y, w, h, s, colour="ink", fill=None, size=14, bold=False, edge="muted"):
    """One box of a table, with its text in the middle."""
    f.rect(x, y, w, h, edge, fill, 1)
    if s != "":
        f.text(x + w / 2, y + h / 2 + 1, s, colour, size, bold=bold)


@figure("sum-anatomy")
def _():
    f = Fig(660, 250, "A large sum sign with the number 5 above it, k = 1 below it and the term 3k minus 2 to its right. Three notes point at the parts: the 5 is the last value of the index, k = 1 names the index and its first value, and 3k minus 2 is the term, a rule with k in it. Below, the sum written out: 1 plus 4 plus 7 plus 10 plus 13, which is 35, with the values k = 1 to 5 under the five terms.")
    f.text(250, 78, "Σ", "ink", 76)
    f.text(250, 28, "5", "compare", 17, bold=True)
    f.text(250, 128, "k = 1", "path", 17, bold=True)
    f.text(292, 78, "(3k − 2)", "active", 24, "start")
    f.line(120, 28, 232, 28, "compare", 1.3, arrow=True)
    f.text(112, 28, "the last value of k", "compare", 13, "end")
    f.line(120, 128, 214, 128, "path", 1.3, arrow=True)
    f.text(112, 120, "the index k", "path", 13, "end")
    f.text(112, 137, "and its first value", "path", 13, "end")
    f.line(480, 78, 398, 78, "active", 1.3, arrow=True)
    f.text(488, 70, "the term: a rule", "active", 13, "start")
    f.text(488, 87, "with k in it", "active", 13, "start")
    xs = [228, 288, 348, 408, 468]
    vals = [1, 4, 7, 10, 13]
    f.text(176, 190, "=", "ink", 20)
    for i, (x, v) in enumerate(zip(xs, vals)):
        f.text(x, 190, str(v), "active", 20, bold=True)
        f.text(x, 218, f"k = {i + 1}", "path", 12.5)
        if i < 4:
            f.text(x + 30, 190, "+", "ink", 18)
    f.text(516, 190, "=  35", "ink", 20, "start")
    return f


@figure("sum-shift")
def _():
    f = Fig(660, 190, "Five boxes in a row hold the terms 1, 4, 9, 16 and 25. Above them runs the old index k with the values 3, 4, 5, 6, 7 and the rule k minus 2, squared. Below them runs the new index j with the values 1, 2, 3, 4, 5 and the rule j squared. The boxes are the same; only their numbering differs.")
    x0, w = 210, 74
    vals = [1, 4, 9, 16, 25]
    f.text(x0 - 16, 34, "old index:  k =", "path", 13.5, "end")
    f.text(x0 - 16, 156, "new index:  j = k − 2 =", "compare", 13.5, "end")
    f.text(x0 - 16, 95, "the terms", "ink", 13.5, "end")
    for i, v in enumerate(vals):
        x = x0 + i * w
        _cell(f, x + 6, 70, w - 12, 50, str(v), "ink", "active", 19, True, edge="active")
        f.text(x + w / 2, 34, str(i + 3), "path", 17, bold=True)
        f.line(x + w / 2, 46, x + w / 2, 66, "path", 1.2)
        f.text(x + w / 2, 156, str(i + 1), "compare", 17, bold=True)
        f.line(x + w / 2, 124, x + w / 2, 144, "compare", 1.2)
    f.text(x0 + 5 * w + 10, 34, "(k − 2)²", "path", 14, "start")
    f.text(x0 + 5 * w + 10, 156, "j²", "compare", 14, "start")
    return f


_TABLE = [[4, 1, 3, 2], [0, 5, 2, 2], [3, 3, 1, 6]]


@figure("sum-table")
def _():
    f = Fig(660, 284, "A table with three rows, i = 1 to 3, and four columns, j = 1 to 4. The rows hold 4, 1, 3, 2, then 0, 5, 2, 2, then 3, 3, 1, 6. To the right of each row stands its total: 10, 9 and 13. Below each column stands its total: 7, 9, 6 and 10. The row totals add up to 32, and the column totals add up to 32 as well.")
    x0, y0, w, h = 170, 58, 72, 44
    f.text(x0 + 2 * w, 16, "column j", "compare", 13)
    f.text(60, y0 + 1.5 * h, "row i", "path", 13)
    for j in range(4):
        f.text(x0 + j * w + w / 2, 40, f"j = {j + 1}", "compare", 12.5)
    for i in range(3):
        f.text(x0 - 34, y0 + i * h + h / 2, f"i = {i + 1}", "path", 12.5)
        for j in range(4):
            _cell(f, x0 + j * w, y0 + i * h, w, h, str(_TABLE[i][j]), "ink", None, 17)
        f.line(x0 + 4 * w + 8, y0 + i * h + h / 2, x0 + 4 * w + 34, y0 + i * h + h / 2, "path", 1.3, arrow=True)
        f.text(x0 + 4 * w + 62, y0 + i * h + h / 2 + 1, str(sum(_TABLE[i])), "path", 17, bold=True)
    for j in range(4):
        x = x0 + j * w + w / 2
        f.line(x, y0 + 3 * h + 6, x, y0 + 3 * h + 26, "compare", 1.3, arrow=True)
        f.text(x, y0 + 3 * h + 44, str(sum(_TABLE[i][j] for i in range(3))), "compare", 17, bold=True)
    f.text(x0 + 4 * w + 62, y0 - 18, "row totals", "path", 12.5)
    f.text(x0 - 12, y0 + 3 * h + 44, "column totals", "compare", 12.5, "end")
    f.rect(x0 + 4 * w + 34, y0 + 3 * h + 26, 56, 36, "ink", "done", 1.5, r=6)
    f.text(x0 + 4 * w + 62, y0 + 3 * h + 45, "32", "ink", 18, bold=True)
    f.text(x0 + 4 * w + 62, y0 + 3 * h + 76, "either way", "muted", 12)
    return f


def _triangle(f, x0, y0, s, nn, by_rows, colour):
    """Dots at (i, j) with 1 <= j <= i <= nn; bands along rows or along columns."""
    for k in range(1, nn + 1):
        if by_rows:
            f.rect(x0 + s * 0.5 - 13, y0 + s * (k - 0.5) - 13, s * (k - 1) + 26, 26, colour, colour, 1.3, r=13)
        else:
            f.rect(x0 + s * (k - 0.5) - 13, y0 + s * (k - 0.5) - 13, 26, s * (nn - k) + 26, colour, colour, 1.3, r=13)
    for i in range(1, nn + 1):
        for j in range(1, nn + 1):
            x, y = x0 + s * (j - 0.5), y0 + s * (i - 0.5)
            if j <= i:
                f.dot(x, y, "ink", 5)
            else:
                f.circle(x, y, 3, "muted", None, 1)
    for k in range(1, nn + 1):
        f.text(x0 + s * (k - 0.5), y0 - 14, str(k), "muted", 12.5)
        f.text(x0 - 14, y0 + s * (k - 0.5), str(k), "muted", 12.5)
    f.text(x0 + s * nn / 2, y0 - 34, "j", "ink", 14, bold=True)
    f.text(x0 - 34, y0 + s * nn / 2, "i", "ink", 14, bold=True)


@figure("sum-triangle")
def _():
    f = Fig(660, 318, "Two copies of the same picture: a grid of points with the row number i from 1 to 6 going down and the column number j from 1 to 6 going across. Only the points with j not larger than i are filled, which makes a triangle below the diagonal, 21 points. In the left copy each row of the triangle is circled: row i holds the points j = 1 to i. In the right copy each column is circled: column j holds the points i = j to 6.")
    _triangle(f, 70, 62, 36, 6, True, "path")
    _triangle(f, 400, 62, 36, 6, False, "compare")
    f.text(178, 298, "by rows: in row i, j runs from 1 to i", "path", 13)
    f.text(508, 298, "by columns: in column j, i runs from j to 6", "compare", 13)
    return f


_EARN = [2, 2, 2.5, 2.5, 3, 3]


def _money(v):
    return str(int(v)) if v == int(v) else f"{v:.1f}"


@figure("sum-deposits")
def _():
    f = Fig(660, 356, "A table with six rows, one for each deposit, and six columns, one for each month. Above the columns stands what one deposit earns in that month: 2, 2, 2.5, 2.5, 3 and 3. A box is filled where the deposit is in the account in that month: deposit i fills the months i to 6, so the filled boxes form a triangle above the diagonal. The row totals on the right are 15, 13, 11, 8.5, 6 and 3. The column totals below are 2, 4, 7.5, 10, 15 and 18. Both sets of totals add up to 56.5.")
    x0, y0, w, h = 150, 78, 62, 34
    f.text(x0 + 3 * w, 16, "month j", "compare", 13)
    f.text(x0 - 14, 56, "one deposit earns", "compare", 12.5, "end")
    for j in range(6):
        f.text(x0 + j * w + w / 2, 36, str(j + 1), "muted", 12.5)
        f.text(x0 + j * w + w / 2, 57, _money(_EARN[j]), "compare", 15, bold=True)
    for i in range(6):
        f.text(x0 - 14, y0 + i * h + h / 2, f"deposit {i + 1}", "path", 12.5, "end")
        for j in range(6):
            if j >= i:
                _cell(f, x0 + j * w, y0 + i * h, w, h, _money(_EARN[j]), "ink", "active", 13.5)
            else:
                _cell(f, x0 + j * w, y0 + i * h, w, h, "", "ink", None, 13)
        f.text(x0 + 6 * w + 44, y0 + i * h + h / 2 + 1, _money(sum(_EARN[i:])), "path", 15, bold=True)
    for j in range(6):
        f.text(x0 + j * w + w / 2, y0 + 6 * h + 24, _money((j + 1) * _EARN[j]), "compare", 15, bold=True)
    f.text(x0 + 6 * w + 44, y0 - 20, "per deposit", "path", 12.5)
    f.text(x0 - 14, y0 + 6 * h + 24, "per month", "compare", 12.5, "end")
    f.rect(x0 + 6 * w + 14, y0 + 6 * h + 7, 60, 34, "ink", "done", 1.5, r=6)
    f.text(x0 + 6 * w + 44, y0 + 6 * h + 25, "56.5", "ink", 16, bold=True)
    f.text(x0 + 3 * w, y0 + 6 * h + 54, "an empty box: the deposit has not been made yet", "muted", 12.5)
    return f


@figure("sum-square")
def _():
    f = Fig(660, 330, "A square table with eight rows, the home team i, and eight columns, the away team j. The eight boxes on the diagonal, where i equals j, are crossed out: a team does not play itself. The 28 boxes above the diagonal, where j is larger than i, have one colour, and the 28 boxes below it have another. 8 plus 28 plus 28 is 64.")
    x0, y0, s = 200, 50, 30
    for i in range(8):
        f.text(x0 - 14, y0 + i * s + s / 2, str(i + 1), "muted", 12.5)
        f.text(x0 + i * s + s / 2, y0 - 12, str(i + 1), "muted", 12.5)
        for j in range(8):
            x, y = x0 + j * s, y0 + i * s
            if i == j:
                f.rect(x, y, s, s, "muted", None, 1)
                f.line(x + 7, y + 7, x + s - 7, y + s - 7, "muted", 1.3)
                f.line(x + 7, y + s - 7, x + s - 7, y + 7, "muted", 1.3)
            else:
                f.rect(x, y, s, s, "muted", "path" if j > i else "compare", 1)
    f.text(x0 + 4 * s, y0 - 32, "away team j", "ink", 13)
    f.text(x0 - 62, y0 + 4 * s, "home team i", "ink", 13)
    f.text(x0 + 8 * s + 20, y0 + 2 * s, "above the diagonal, j > i:", "path", 13, "start")
    f.text(x0 + 8 * s + 20, y0 + 2 * s + 19, "28 boxes", "path", 13, "start", bold=True)
    f.text(x0 + 8 * s + 20, y0 + 5.4 * s, "below it, j < i:", "compare", 13, "start")
    f.text(x0 + 8 * s + 20, y0 + 5.4 * s + 19, "28 boxes", "compare", 13, "start", bold=True)
    f.text(x0 + 4 * s, y0 + 8 * s + 22, "on the diagonal, i = j: 8 boxes that are no game", "muted", 13)
    return f


def _arrow(f, x1, y1, x2, y2, r=24, colour="ink"):
    """An arrow between two circles of radius r, from centre to centre."""
    d = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    f.line(x1 + ux * (r + 3), y1 + uy * (r + 3), x2 - ux * (r + 5), y2 - uy * (r + 5), colour, 1.8, arrow=True)


@figure("sum-pagerank")
def _():
    f = Fig(660, 250, "Three pages drawn as circles: A at the top, B at the lower left and C at the lower right. Arrows show the links: from A to B, from A to C, from B to C, and from C to A. Beside them, the number of links that leave each page: 2 from A, 1 from B and 1 from C.")
    A, B, C = (230, 56), (120, 196), (340, 196)
    _arrow(f, *A, *B)
    _arrow(f, *B, *C)
    # A to C and C to A side by side
    _arrow(f, A[0] + 12, A[1] + 4, C[0] + 12, C[1] + 4, colour="path")
    _arrow(f, C[0] - 12, C[1] - 4, A[0] - 12, A[1] - 4, colour="compare")
    for (x, y), name in ((A, "A"), (B, "B"), (C, "C")):
        f.circle(x, y, 24, "ink", "active", 1.8)
        f.text(x, y + 1, name, "ink", 18, bold=True)
    f.text(455, 62, "links that leave a page", "ink", 13.5, "start", bold=True)
    f.text(455, 92, "C(A) = 2   (to B and to C)", "ink", 13.5, "start")
    f.text(455, 118, "C(B) = 1   (to C)", "ink", 13.5, "start")
    f.text(455, 144, "C(C) = 1   (to A)", "ink", 13.5, "start")
    f.text(455, 184, "links that arrive", "ink", 13.5, "start", bold=True)
    f.text(455, 214, "at A: from C.   At B: from A.", "ink", 13.5, "start")
    f.text(455, 236, "At C: from A and from B.", "ink", 13.5, "start")
    return f
