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


# -- 5.2 arithmetic and geometric sequences -----------------------------------


@figure("seq-two-kinds")
def _():
    f = Fig(660, 310, "Two plots of the first six terms of a sequence against the position n. On the left, the arithmetic sequence 7, 11, 15, 19, 23, 27: the points lie on a straight line, and each step up is 4. On the right, the geometric sequence 3, 6, 12, 24, 48, 96: the points lie on a curve that bends upwards, and each term is twice the one before.")
    ax = Axes(f, (52, 44, 240, 216), (0, 6.6), (0, 32), grid=(1, 4), ticks=(1, 8), xname="", yname="")
    ax.plot(lambda x: 3 + 4 * x, "muted", 1.5, domain=(0.4, 6.4), dash=True)
    for k in range(1, 7):
        ax.dot(k, 3 + 4 * k, "path")
        if k < 6:
            ax.seg(k, 3 + 4 * k, k + 1, 3 + 4 * k, "path", 1.2)
            ax.seg(k + 1, 3 + 4 * k, k + 1, 7 + 4 * k, "path", 1.2)
    ax.label(3, 15, "+4", "path", 12.5, anchor="start", dx=4, dy=-8)
    ax.label(4, 19, "+4", "path", 12.5, anchor="start", dx=4, dy=-8)
    ax.label(5, 23, "+4", "path", 12.5, anchor="start", dx=4, dy=-8)
    f.text(172, 20, "arithmetic: add the same step", "path", 13.5, bold=True)
    f.text(292, 290, "n", "ink", 13)
    bx = Axes(f, (384, 44, 240, 216), (0, 6.6), (0, 104), grid=(1, 12), ticks=(1, 24), xname="", yname="")
    bx.plot(lambda x: 1.5 * 2**x, "muted", 1.5, domain=(0.4, 6.08), dash=True)
    for k in range(1, 7):
        bx.dot(k, 1.5 * 2**k, "compare")
    bx.label(4, 24, "×2", "compare", 12.5, anchor="start", dx=9, dy=2)
    bx.label(5, 48, "×2", "compare", 12.5, anchor="start", dx=9, dy=2)
    bx.label(6, 96, "×2", "compare", 12.5, anchor="end", dx=-10, dy=0)
    f.text(504, 20, "geometric: multiply by the same factor", "compare", 13.5, bold=True)
    f.text(624, 290, "n", "ink", 13)
    return f


@figure("seq-staircase")
def _():
    f = Fig(660, 300, "Five columns of blocks. In each column, a lower part shows a term of the sequence 3, 5, 7, 9, 11 from left to right, and an upper part shows the same sequence backwards, 11, 9, 7, 5, 3. Every column is 14 blocks high, so the two copies together fill a rectangle of 5 columns by 14 blocks.")
    x0, y0, w, u = 190, 262, 46, 15
    seq = [3, 5, 7, 9, 11]
    for i, v in enumerate(seq):
        x = x0 + i * (w + 8)
        back = seq[4 - i]
        f.rect(x, y0 - v * u, w, v * u, "path", "path", 1.5)
        f.rect(x, y0 - (v + back) * u, w, back * u, "compare", "compare", 1.5)
        f.text(x + w / 2, y0 - v * u / 2, str(v), "path", 15, bold=True)
        f.text(x + w / 2, y0 - (v + back / 2) * u, str(back), "compare", 15, bold=True)
        f.text(x + w / 2, y0 - 14 * u - 14, "14", "ink", 14, bold=True)
        f.text(x + w / 2, y0 + 16, f"k = {i + 1}", "muted", 12)
    f.text(x0 - 18, y0 - 2.5 * u, "the sequence", "path", 13, "end")
    f.text(x0 - 18, y0 - 10.5 * u, "the same,", "compare", 13, "end")
    f.text(x0 - 18, y0 - 10.5 * u + 17, "backwards", "compare", 13, "end")
    xr = x0 + 5 * (w + 8) + 10
    f.poly([(xr, y0), (xr + 8, y0), (xr + 8, y0 - 14 * u), (xr, y0 - 14 * u)], "ink", None, 1.2)
    f.text(xr + 18, y0 - 7 * u - 9, "first + last", "ink", 13, "start")
    f.text(xr + 18, y0 - 7 * u + 9, "= 3 + 11 = 14", "ink", 13, "start")
    return f


@figure("seq-odd-square")
def _():
    f = Fig(660, 250, "A square of five by five small squares, built in layers. The corner square is layer 1. Around it lies an L-shaped layer of 3 squares, then one of 5, one of 7 and one of 9. Beside it: 1 plus 3 plus 5 plus 7 plus 9 equals 25, which is 5 squared.")
    x0, y0, s = 120, 30, 38
    cols = ["path", "compare", "active", "done", "new"]
    for i in range(5):
        for j in range(5):
            layer = max(i, j)
            f.rect(x0 + j * s, y0 + i * s, s, s, "ink", cols[layer], 1)
    for k in range(5):
        f.text(x0 + k * s + s / 2, y0 + k * s + s / 2 + 1, str(2 * k + 1), "ink", 14, bold=True)
    f.text(360, 80, "1 + 3 + 5 + 7 + 9 = 25 = 5²", "ink", 17, "start", bold=True)
    f.text(360, 116, "Each new layer is an L with two more", "ink", 13, "start")
    f.text(360, 134, "squares than the layer before.", "ink", 13, "start")
    f.text(360, 168, "After n layers the square has", "ink", 13, "start")
    f.text(360, 186, "n rows and n columns.", "ink", 13, "start")
    return f


@figure("seq-geo-shift")
def _():
    f = Fig(660, 200, "Two rows of boxes. The upper row is the sum S: a, ar, ar squared, ar cubed, ar to the fourth. The lower row is r times S, and it is drawn one place to the right: ar, ar squared, ar cubed, ar to the fourth, ar to the fifth. Four boxes of the upper row stand exactly above four equal boxes of the lower row. Only the first box of the upper row, a, and the last box of the lower row, ar to the fifth, have no partner.")
    x0, w, h = 150, 74, 40
    top = ["a", "ar", "ar²", "ar³", "ar⁴"]
    bot = ["ar", "ar²", "ar³", "ar⁴", "ar⁵"]
    f.text(x0 - 20, 60, "S  =", "ink", 16, "end", bold=True)
    f.text(x0 - 20, 124, "r S  =", "ink", 16, "end", bold=True)
    for i, s in enumerate(top):
        _cell(f, x0 + i * w + 4, 40, w - 8, h, s, "ink", "path" if i == 0 else None, 16, i == 0, edge="path" if i == 0 else "muted")
    for i, s in enumerate(bot):
        _cell(f, x0 + (i + 1) * w + 4, 104, w - 8, h, s, "ink", "compare" if i == 4 else None, 16, i == 4, edge="compare" if i == 4 else "muted")
    for i in range(1, 5):
        f.line(x0 + i * w + w / 2, 82, x0 + i * w + w / 2, 102, "muted", 1.2)
        f.text(x0 + i * w + w / 2 + 14, 92, "equal", "muted", 11, "start")
    f.text(x0 + w / 2, 22, "stays", "path", 12.5)
    f.text(x0 + 5 * w + w / 2, 162, "stays", "compare", 12.5)
    f.text(x0 + 2.5 * w, 184, "S − r S = a − ar⁵: everything between cancels", "ink", 14, bold=True)
    return f


@figure("seq-dose")
def _():
    f = Fig(660, 330, "The amount of a drug in the body, in milligrams, against the time in hours from 0 to 80. A tablet of 200 milligrams is taken every 8 hours. At each tablet the curve jumps up by 200, and between tablets it falls by 40 percent. The peaks are 200, 320, 392, 435, 461 and so on, and they come closer and closer to a dashed line at 500 without reaching it. The lowest points come closer to a dashed line at 300. A line at 600 marks the harmful level, which is never reached.")
    ax = Axes(f, (64, 30, 560, 250), (0, 82), (0, 660), grid=(8, 100), ticks=(8, 100), xname="", yname="")
    f.text(624, 312, "hours", "ink", 12.5, "end")
    f.text(74, 16, "mg in the body", "ink", 12.5, "start")
    ax.seg(0, 600, 82, 600, "warn", 1.5, dash=True)
    ax.label(81, 600, "harmful above 600", "warn", 12.5, anchor="end", dy=-10)
    ax.seg(0, 500, 82, 500, "compare", 1.3, dash=True)
    ax.label(81, 500, "500", "compare", 12.5, anchor="end", dy=-9)
    ax.seg(0, 300, 82, 300, "compare", 1.3, dash=True)
    ax.label(81, 300, "300", "compare", 12.5, anchor="end", dy=11)
    pts = [(0, 0)]
    level = 0.0
    for k in range(10):
        level += 200
        pts.append((8 * k, level))
        for i in range(1, 17):
            pts.append((8 * k + i / 2, level * 0.6 ** (i / 16)))
        level *= 0.6
    f.poly([(ax.X(x), ax.Y(y)) for x, y in pts], "path", None, 2.4)
    for k, v in enumerate([200, 320, 392, 435.2, 461.12]):
        ax.dot(8 * k, v, "path")
    ax.label(0, 200, "200", "path", 12, anchor="start", dx=7, dy=-9)
    ax.label(8, 320, "320", "path", 12, anchor="start", dx=7, dy=-9)
    ax.label(16, 392, "392", "path", 12, anchor="start", dx=7, dy=-9)
    ax.label(24, 435.2, "435", "path", 12, anchor="start", dx=7, dy=-9)
    ax.label(32, 461.12, "461", "path", 12, anchor="start", dx=7, dy=-9)
    return f


@figure("seq-roll")
def _():
    f = Fig(660, 280, "On the left, a roll of paper seen from the side: rings around an empty core. The core has a radius of 2 centimetres and the whole roll a radius of 6 centimetres. On the right, the turns of the paper laid out flat as bars below each other. The innermost turn is 12.6 centimetres long, the outermost 37.7 centimetres, and the bars grow by the same small amount from one to the next, so their ends form a straight slope.")
    cx, cy = 150, 140
    for i in range(11):
        r = 36 + i * 7.2
        f.circle(cx, cy, r, "path" if i in (0, 10) else "muted", None, 1.6 if i in (0, 10) else 1)
    f.line(cx, cy, cx + 36, cy, "ink", 1.3)
    f.text(cx + 18, cy - 9, "2 cm", "ink", 12)
    f.line(cx, cy, cx - 108 * 0.7071, cy + 108 * 0.7071, "ink", 1.3)
    f.text(cx - 30, cy + 52, "6 cm", "ink", 12, "start")
    f.text(cx, 264, "400 turns of paper, each 0.1 mm thick", "muted", 12.5)
    x0, y0 = 330, 44
    for i in range(12):
        length = 90 + i * (270 - 90) / 11
        f.rect(x0, y0 + i * 16, length, 10, "path", "path", 1)
    f.text(x0 + 192, y0 + 5, "turn 1: 12.6 cm", "path", 12.5, "start")
    f.text(x0 + 270 - 4, y0 + 11 * 16 + 26, "turn 400: 37.7 cm", "path", 12.5, "end")
    f.line(x0 + 180, y0 - 6, x0 + 180, y0 + 11 * 16 + 14, "compare", 1.3, dash=True)
    f.text(x0 + 184, y0 + 11 * 16 + 48, "the mean of the first and the last: 25.1 cm", "compare", 12.5, "middle")
    return f


@figure("seq-storage")
def _():
    f = Fig(660, 320, "Bars for seven years. For each year a tall bar shows the storage used in that year: 1, 2, 4, 8, 16, 32 and 64 petabytes. Beside it a grey bar shows the total of all earlier years: 0, 1, 3, 7, 15, 31 and 63. In every year the bar of the year is taller than the bar of all earlier years together, by 1.")
    x0, y0, u = 78, 270, 3.4
    use = [1, 2, 4, 8, 16, 32, 64]
    for i, v in enumerate(use):
        x = x0 + i * 80
        before = sum(use[:i])
        f.rect(x, y0 - before * u, 26, max(before * u, 0.5), "muted", "muted", 1)
        f.rect(x + 30, y0 - v * u, 26, v * u, "path", "path", 1.5)
        f.text(x + 13, y0 - before * u - 10, str(before), "muted", 12.5)
        f.text(x + 43, y0 - v * u - 10, str(v), "path", 13.5, bold=True)
        f.text(x + 28, y0 + 16, f"year {i + 1}", "ink", 12.5)
    f.line(x0 - 12, y0, x0 + 7 * 80 - 10, y0, "ink", 1.5)
    f.rect(96, 26, 14, 14, "path", "path", 1.5)
    f.text(118, 34, "used in that year, in petabytes", "path", 13, "start")
    f.rect(96, 50, 14, 14, "muted", "muted", 1)
    f.text(118, 58, "used in all earlier years together", "muted", 13, "start")
    f.text(x0 + 4 * 80 - 20, y0 + 38, "now: the end of year 4", "ink", 12.5)
    f.line(x0 + 4 * 80 - 20, y0 - 2, x0 + 4 * 80 - 20, y0 - 150, "ink", 1.2, dash=True)
    return f
