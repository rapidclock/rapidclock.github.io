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


# -- 5.3 sums worth knowing ---------------------------------------------------

_KM = [23412, 23530, 23530, 23795, 23871, 24103]


@figure("sums-telescope")
def _():
    f = Fig(660, 230, "A line with six marks, the readings of a car's distance counter on six evenings: 23,412, 23,530, 23,530 again, 23,795, 23,871 and 24,103 kilometres. Small arcs between neighbouring marks show the distance of each day: 118, 0, 265, 76 and 232 kilometres. One long arc from the first mark to the last shows their total, 691 kilometres, which is the last reading minus the first.")
    x0, x1, y = 60, 610, 150
    X = lambda v: x0 + (v - _KM[0]) / (_KM[-1] - _KM[0]) * (x1 - x0)  # noqa: E731
    f.line(x0 - 20, y, x1 + 20, y, "ink", 1.5)
    days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri"]
    seen = set()
    for i, v in enumerate(_KM):
        f.line(X(v), y - 6, X(v), y + 6, "ink", 1.5)
        if v not in seen:
            f.text(X(v), y + 22, f"{v:,}", "ink", 11.5)
        seen.add(v)
    f.text(X(_KM[0]), y + 40, "Sun", "muted", 11.5)
    f.text(X(_KM[1]), y + 40, "Mon, Tue", "muted", 11.5)
    for v, d in zip(_KM[3:], days[3:]):
        f.text(X(v), y + 40, d, "muted", 11.5)
    for a, b in zip(_KM, _KM[1:]):
        if b == a:
            f.text(X(a), y - 36, "+0", "path", 12.5, bold=True)
            continue
        m, r = (X(a) + X(b)) / 2, (X(b) - X(a)) / 2
        pts = [(m - r * math.cos(math.radians(t)), y - 8 - 0.42 * r * math.sin(math.radians(t))) for t in range(0, 181, 6)]
        f.poly(pts, "path", None, 1.6)
        f.text(m, y - 16 - 0.42 * r, f"+{b - a}", "path", 12.5, bold=True)
    m, r = (x0 + x1) / 2, (x1 - x0) / 2
    pts = [(m - r * math.cos(math.radians(t)), y - 8 - 0.36 * r * math.sin(math.radians(t))) for t in range(0, 181, 3)]
    f.poly(pts, "compare", None, 1.8, dash=True)
    f.text(m, y - 22 - 0.36 * r, "last − first = 24,103 − 23,412 = 691", "compare", 13.5, bold=True)
    return f


@figure("sums-border")
def _():
    f = Fig(660, 250, "A square of 6 by 6 small squares. The inner 5 by 5 square is plain. The border along the right side and the bottom is coloured: a strip of 5 squares on the right, a strip of 5 squares at the bottom, and one corner square. Beside it: 6 squared minus 5 squared equals 2 times 5 plus 1.")
    x0, y0, s = 90, 24, 32
    for i in range(6):
        for j in range(6):
            fill = None
            if i == 5 and j == 5:
                fill = "active"
            elif j == 5:
                fill = "path"
            elif i == 5:
                fill = "compare"
            f.rect(x0 + j * s, y0 + i * s, s, s, "muted", fill, 1)
    f.rect(x0, y0, 5 * s, 5 * s, "ink", None, 1.8)
    f.text(x0 + 2.5 * s, y0 + 2.5 * s, "k² squares", "ink", 14)
    f.text(x0 + 5.5 * s, y0 - 12, "k", "path", 13, bold=True)
    f.text(x0 - 14, y0 + 5.5 * s, "k", "compare", 13, bold=True)
    f.text(330, 70, "(k + 1)² − k² = 2k + 1", "ink", 17, "start", bold=True)
    f.text(330, 106, "The border of the larger square is", "ink", 13, "start")
    f.text(330, 124, "two strips of k squares and one corner.", "ink", 13, "start")
    f.text(330, 158, "Drawn here for k = 5:", "ink", 13, "start")
    f.text(330, 176, "36 − 25 = 5 + 5 + 1.", "ink", 13, "start")
    return f


@figure("sums-pyramid")
def _():
    f = Fig(660, 210, "Four layers of a pyramid of oranges, seen from above and drawn side by side. The top layer is a single orange. The second layer is a square of 2 by 2 oranges, the third 3 by 3, the fourth 4 by 4. Below them the numbers 1, 4, 9 and 16, and the running totals 1, 5, 14 and 30.")
    x = 60
    total = 0
    for k in range(1, 5):
        r = 13
        for i in range(k):
            for j in range(k):
                f.circle(x + r + j * 2 * r, 96 - k * r + r + i * 2 * r, r - 1.5, "active", "active", 1.5)
        mid = x + k * r
        total += k * k
        f.text(mid, 170, f"layer {k}: {k * k}", "ink", 13)
        f.text(mid, 190, f"so far: {total}", "compare", 12.5)
        x += k * 2 * r + 60
    return f


@figure("sums-leading")
def _():
    f = Fig(660, 320, "Bars of width 1 for k = 1 to 8. The bar that ends at k has the height k squared, so the heights are 1, 4, 9, up to 64. The curve y = x squared runs through the upper right corner of every bar. The area under the curve is shaded, and the parts of the bars above the curve form a row of small three-cornered pieces.")
    ax = Axes(f, (70, 30, 520, 240), (0, 8.4), (0, 70), grid=(1, 10), ticks=(1, 10), xname="", yname="")
    f.text(590, 302, "k", "ink", 13, "end")
    for k in range(1, 9):
        f.rect(ax.X(k - 1), ax.Y(k * k), ax.X(k) - ax.X(k - 1), ax.Y(0) - ax.Y(k * k), "path", "path", 1.2)
    pts = [(i / 20, (i / 20) ** 2) for i in range(0, 161)]
    ax.area(pts + [(8, 0)], "compare")
    ax.plot(lambda x: x * x, "compare", 2.4, domain=(0, 8))
    ax.label(0.3, 64, "the bars: 1 + 4 + 9 + … + 64 = 204", "path", 13, anchor="start")
    ax.label(0.3, 56, "under the curve y = x²: 8³ / 3 ≈ 171", "compare", 13, anchor="start")
    return f


@figure("sums-harmonic")
def _():
    f = Fig(660, 175, "A row of blocks for the terms 1, one half, one third, and so on up to one sixteenth. Brackets collect them into groups: 1 alone, one half alone, then one third and one quarter, then the four terms from one fifth to one eighth, then the eight terms from one ninth to one sixteenth. Under each group from the third on stands that it is larger than one half, because all of its terms are at least as large as its last one.")
    x, y, h = 30, 60, 46
    widths = [1, 1 / 2] + [1 / k for k in range(3, 17)]
    scale = 177
    groups = [(0, 1, "1"), (1, 2, "1/2"), (2, 4, "1/3 + 1/4"), (4, 8, "1/5 + … + 1/8"), (8, 16, "1/9 + … + 1/16")]
    notes = ["", "", "> 2 · 1/4", "> 4 · 1/8", "> 8 · 1/16"]
    xs = [x]
    for w in widths:
        xs.append(xs[-1] + w * scale)
    for gi, (a, b, label) in enumerate(groups):
        col = ["path", "compare", "active", "done", "new"][gi]
        for i in range(a, b):
            f.rect(xs[i], y, xs[i + 1] - xs[i], h, "ink", col, 1)
        f.brace(xs[a] + 2, xs[b] - 2, y + h + 8, label, "ink", True, 12)
        if notes[gi]:
            f.text((xs[a] + xs[b]) / 2, y + h + 46, notes[gi] + " = 1/2", col if col != "active" else "ink", 12.5, bold=True)
    f.text(xs[0], 36, "the width of a block is the size of its term", "muted", 12.5, "start")
    return f


@figure("sums-blocks")
def _():
    f = Fig(660, 250, "Four equal blocks stacked on the edge of a table, each pushed out further than the one below. Counted from the top, the blocks stick out over the one below by a half, a quarter, a sixth and an eighth of a block length. The top block lies completely beyond the edge of the table: its left end is to the right of the table's edge.")
    L, h = 192, 30
    edge, top = 250, 210
    f.rect(40, top, edge - 40, 26, "ink", "muted", 1.5)
    f.text(120, top + 13, "table", "ink", 13)
    f.line(edge, top + 26, edge, 30, "muted", 1.2, dash=True)
    offs = [1 / 8, 1 / 6, 1 / 4, 1 / 2]
    x = edge - L
    labels = ["1/8", "1/6", "1/4", "1/2"]
    for i, o in enumerate(offs):
        x += o * L
        yb = top - (i + 1) * h
        f.rect(x, yb, L, h, "ink", "active" if i < 3 else "path", 1.5)
        f.text(x + L + 10, yb + h / 2, f"sticks out {labels[i]} of a length", "ink", 12, "start")
    f.text(edge, 20, "edge of the table", "muted", 12)
    f.line(edge, top - 4 * h - 12, x, top - 4 * h - 12, "compare", 1.5)
    f.line(edge, top - 4 * h - 17, edge, top - 4 * h - 7, "compare", 1.5)
    f.line(x, top - 4 * h - 17, x, top - 4 * h - 7, "compare", 1.5)
    f.text(x + 8, top - 4 * h - 28, "the top block starts beyond the edge", "compare", 12.5, "start")
    return f


@figure("sums-board")
def _():
    f = Fig(660, 300, "A board of 8 by 8 small squares. Three larger squares are outlined on it: one of 2 by 2, one of 3 by 3 and one of 5 by 5 small squares, in different places. Beside the board a list: there are 64 squares of side 1, 49 of side 2, 36 of side 3, and so on down to 1 square of side 8.")
    x0, y0, s = 50, 30, 29
    for i in range(8):
        for j in range(8):
            f.rect(x0 + j * s, y0 + i * s, s, s, "muted", "muted" if (i + j) % 2 else None, 1)
    f.rect(x0, y0, 8 * s, 8 * s, "ink", None, 1.5)
    f.rect(x0 + 1 * s, y0 + 1 * s, 2 * s, 2 * s, "path", None, 3)
    f.rect(x0 + 4 * s, y0, 3 * s, 3 * s, "compare", None, 3)
    f.rect(x0 + 2 * s, y0 + 3 * s, 5 * s, 5 * s, "warn", None, 3)
    f.text(340, 44, "side", "ink", 13, "start", bold=True)
    f.text(420, 44, "places", "ink", 13, "start", bold=True)
    for k in range(1, 9):
        col = {2: "path", 3: "compare", 5: "warn"}.get(k, "ink")
        f.text(350, 44 + k * 25, str(k), col, 13, "start", bold=k in (2, 3, 5))
        f.text(420, 44 + k * 25, f"{9 - k} · {9 - k} = {(9 - k) ** 2}", col, 13, "start", bold=k in (2, 3, 5))
    f.text(340, 284, "A square of side k fits in 9 − k places across", "muted", 12, "start")
    return f


@figure("sums-spiral")
def _():
    f = Fig(660, 330, "A circle with a spiral inside it. The spiral starts at the centre and moves outwards at a steady rate while it turns once, so that it reaches the circle exactly after one full turn. The turn is cut into 12 equal slices, and in each slice a sector of a circle is drawn that just fits inside the spiral. The radii of the sectors grow in equal steps, like the numbers 0, 1, 2 up to 11.")
    cx, cy, R, n = 200, 168, 140, 12
    f.circle(cx, cy, R, "ink", None, 1.6)
    for k in range(1, n):
        r = R * k / n
        a0, a1 = 360 * k / n, 360 * (k + 1) / n
        f.arc(cx, cy, r, a0, a1, "path", 1.2, fill="path")
    pts = []
    for i in range(0, 361, 3):
        r = R * i / 360
        pts.append((cx + r * math.cos(math.radians(i)), cy - r * math.sin(math.radians(i))))
    f.poly(pts, "compare", None, 2.6)
    f.line(cx, cy, cx + R, cy, "ink", 1.5)
    f.text(cx + 78, cy - 12, "start and end", "muted", 11.5)
    f.text(400, 70, "The spiral cuts off a part of the circle.", "ink", 13, "start")
    f.text(400, 104, "Inside it: 12 slices, with the radii", "path", 13, "start")
    f.text(400, 122, "0, 1, 2, …, 11 twelfths of the circle's.", "path", 13, "start")
    f.text(400, 156, "The area of a slice goes with the", "ink", 13, "start")
    f.text(400, 174, "square of its radius, so the slices", "ink", 13, "start")
    f.text(400, 192, "add up like 0² + 1² + 2² + … + 11².", "ink", 13, "start")
    f.text(400, 226, "With more and more slices this", "ink", 13, "start")
    f.text(400, 244, "comes to one third of the circle.", "ink", 13, "start", bold=True)
    return f


# ---------------------------------------------------------------- lesson 5.4


@figure("inf-cans")
def _():
    f = Fig(660, 190, "A long bar that stands for 3,333 cans. From the left it is filled by blocks that get shorter: 1,000 cans, then 700, then 490, then 343, and so on. Each block is 0.7 times as long as the one before. The blocks come closer and closer to the right end of the bar and never pass it. A bracket marks what is still missing after three rounds: 1,143 cans.")
    x0, y, h, wide = 40, 62, 44, 580
    total = 1000 / 0.3
    x = x0
    amount = 1000.0
    for k in range(14):
        w = amount / total * wide
        f.rect(x, y, w, h, "ink", "path" if k % 2 == 0 else "active", 1)
        if k < 5:
            f.text(x + w / 2, y + h / 2 + 1, ["1,000", "700", "490", "343", "240"][k], "ink", 12.5 if k < 4 else 11)
        x += w
        amount *= 0.7
    f.rect(x0, y, wide, h, "ink", None, 1.6)
    f.line(x0 + wide, y - 26, x0 + wide, y + h + 8, "compare", 1.6, dash=True)
    f.text(x0 + wide, y - 34, "3,333", "compare", 13, "end", bold=True)
    f.text(x0, y - 34, "cans made, round after round", "muted", 12.5, "start")
    done = (1000 + 700 + 490) / total * wide
    f.brace(x0 + done + 2, x0 + wide - 2, y + h + 12, "", "compare", True, 12.5)
    f.text(x0 + wide, y + h + 46, "still missing after 3 rounds: 1,143 cans, which is 0.7³ of the whole", "compare", 12.5, "end")
    return f


@figure("inf-square")
def _():
    f = Fig(660, 290, "A square cut into pieces. The left half is one piece, marked one half. The upper half of what is left is the next piece, marked one quarter. Half of what is then left is marked one eighth, and so on. Every piece is half of what was still empty, and the pieces close in on one corner of the square.")
    x0, y0, s = 40, 30, 230
    pieces = [(0, 0, 0.5, 1, "1/2"), (0.5, 0, 0.5, 0.5, "1/4"), (0.5, 0.5, 0.25, 0.5, "1/8"), (0.75, 0.5, 0.25, 0.25, "1/16"), (0.75, 0.75, 0.125, 0.25, "1/32"), (0.875, 0.75, 0.125, 0.125, ""), (0.875, 0.875, 0.0625, 0.125, ""), (0.9375, 0.875, 0.0625, 0.0625, "")]
    fills = ["path", "compare", "active", "done", "new", "path", "compare", "active"]
    for (px, py, pw, ph, label), col in zip(pieces, fills):
        f.rect(x0 + px * s, y0 + py * s, pw * s, ph * s, "ink", col, 1)
        if label:
            f.text(x0 + (px + pw / 2) * s, y0 + (py + ph / 2) * s + 1, label, "ink", 15 if pw >= 0.25 else 11)
    f.rect(x0, y0, s, s, "ink", None, 1.8)
    tx = x0 + s + 50
    f.text(tx, 62, "1/2 + 1/4 + 1/8 + 1/16 + … = 1", "ink", 16, "start", bold=True)
    for i, line in enumerate(["Each piece is half of what was still empty.", "After n pieces the empty part is (1/2)ⁿ of the square.", "", "No point of the square stays empty for ever,", "and no piece reaches outside it.", "So the pieces add up to the whole square."]):
        f.text(tx, 98 + 21 * i, line, "ink", 13, "start")
    return f


@figure("inf-cases")
def _():
    f = Fig(660, 225, "Five small charts of running totals of 1 + r + r squared and so on, for five values of r. For r = 0.5 the totals climb towards 2 and level off. For r = minus 0.5 they hop above and below two thirds and close in on it. For r = 1 they climb in a straight line without end. For r = minus 1 they jump between 1 and 0 for ever. For r = 1.5 they climb faster and faster.")
    cases = [(0.5, "r = 0.5", "settles on 2", 2.0, (0, 2.4)), (-0.5, "r = −0.5", "settles on 2/3", 2 / 3, (0, 1.2)), (1.0, "r = 1", "climbs for ever", None, (0, 9)), (-1.0, "r = −1", "jumps for ever", None, (-0.3, 1.3)), (1.5, "r = 1.5", "climbs ever faster", None, (0, 55))]
    w, gap, top, hh = 108, 20, 44, 120
    for i, (r, title, note, limit, (lo, hi)) in enumerate(cases):
        x0 = 22 + i * (w + gap)
        f.rect(x0, top, w, hh, "muted", None, 1)
        f.text(x0 + w / 2, top - 14, title, "ink", 14, bold=True)
        Y = lambda v: top + hh - (v - lo) / (hi - lo) * hh
        if limit is not None:
            f.line(x0, Y(limit), x0 + w, Y(limit), "compare", 1.4, dash=True)
        total, pts = 0.0, []
        for k in range(8):
            total += r**k
            pts.append((x0 + 10 + k * (w - 20) / 7, Y(total)))
        f.poly(pts, "path", None, 1.6)
        for px, py in pts:
            f.dot(px, py, "path", 3.2)
        settles = limit is not None
        f.text(x0 + w / 2, top + hh + 22, note, "compare" if settles else "warn", 12.5, bold=True)
        f.text(x0 + w / 2, top + hh + 42, "a sum" if settles else "no sum", "ink", 12.5)
    return f


@figure("inf-nines")
def _():
    f = Fig(660, 230, "Three number lines, one below the other. The first runs from 0 to 1 and marks 0.9, which leaves a gap of 0.1 up to 1. The second line is that gap made ten times larger. It runs from 0.9 to 1 and marks 0.99, which leaves a gap of 0.01. The third line enlarges that gap again and marks 0.999, with a gap of 0.001. On every line the picture is the same.")
    x0, x1 = 60, 520
    rows = [(46, "0", "0.9", "gap 0.1"), (116, "0.9", "0.99", "gap 0.01"), (186, "0.99", "0.999", "gap 0.001")]
    for i, (y, left, mark, gap) in enumerate(rows):
        xm = x0 + 0.9 * (x1 - x0)
        f.line(x0, y, x1, y, "ink", 1.8)
        for x in (x0, xm, x1):
            f.line(x, y - 6, x, y + 6, "ink", 1.5)
        f.line(x0, y, xm, y, "path", 4)
        f.text(x0, y + 22, left, "ink", 13)
        f.text(xm, y + 22, mark, "path", 13, bold=True)
        f.text(x1, y + 22, "1", "ink", 13)
        f.brace(xm + 2, x1 - 2, y - 12, gap, "compare", False, 12.5)
    f.text(x1 + 22, 120, "ten times", "muted", 12.5, "start")
    f.text(x1 + 22, 138, "larger each", "muted", 12.5, "start")
    f.text(x1 + 22, 156, "time", "muted", 12.5, "start")
    return f


@figure("inf-chase")
def _():
    f = Fig(660, 330, "A chart of place against time. The cyclist's line starts at 0 metres and rises steeply. The jogger's line starts at 100 metres and rises slowly. They cross after 20 seconds at 160 metres. Between the two lines a staircase marks the stages of the argument: the cyclist reaches the 100 metre mark after 12.5 seconds, then the jogger's next place after 4.7 more seconds, and so on. The steps get smaller and close in on the crossing point.")
    ax = Axes(f, (64, 26, 540, 260), (0, 24), (0, 200), grid=(4, 40), ticks=(4, 40), xname="", yname="")
    f.text(604, 318, "seconds", "ink", 12.5, "end")
    f.text(74, 14, "metres from the cyclist's start", "ink", 12.5, "start")
    ax.plot(lambda t: 8 * t, "path", 2.4, domain=(0, 24))
    ax.plot(lambda t: 100 + 3 * t, "compare", 2.4, domain=(0, 24))
    t, x = 0.0, 100.0
    for k in range(6):
        t2 = x / 8
        ax.seg(t, x, t2, x, "ink", 1.2, dash=True)
        x2 = 100 + 3 * t2
        ax.seg(t2, x, t2, x2, "ink", 1.2, dash=True)
        t, x = t2, x2
    ax.dot(20, 160, "ink")
    ax.label(20, 160, "they meet: 20 s, 160 m", "ink", 13, anchor="end", dx=-10, dy=-12, bold=True)
    ax.label(6.2, 100, "stage 1: 12.5 s", "ink", 12, dy=16)
    ax.label(12.8, 137.5, "+ 4.7 s", "ink", 12, anchor="start", dy=16)
    ax.label(5, 40, "cyclist, 8 m/s", "path", 13, anchor="start", dx=10)
    ax.label(2, 106, "jogger, 3 m/s", "compare", 13, anchor="start", dy=-22)
    return f


@figure("inf-ball")
def _():
    f = Fig(660, 310, "A chart of the height of a bouncing ball against time. The ball falls from 2 metres and hits the floor after 0.64 seconds. Each bounce is an arch that is lower and shorter than the one before: 1.5 metres, 1.125 metres, and so on. The arches crowd together and end at 8.9 seconds, where a dashed line marks that the ball is at rest.")
    ax = Axes(f, (64, 26, 540, 240), (0, 10), (0, 2.2), grid=(1, 0.5), ticks=(1, 0.5), xname="", yname="")
    f.text(604, 298, "seconds", "ink", 12.5, "end")
    f.text(74, 14, "height in metres", "ink", 12.5, "start")
    t0 = math.sqrt(2 / 4.9)
    rho = math.sqrt(0.75)
    pts = [(i * t0 / 30, 2 - 4.9 * (i * t0 / 30) ** 2) for i in range(31)]
    start, half, peak = t0, t0 * rho, 1.5
    for k in range(60):
        steps = 24 if k < 12 else 6
        for i in range(1, steps + 1):
            u = 2 * half * i / steps
            pts.append((start + u, max(0.0, peak - 4.9 * (u - half) ** 2)))
        start += 2 * half
        half *= rho
        peak *= 0.75
    f.poly([(ax.X(a), ax.Y(b)) for a, b in pts], "path", None, 2)
    end = t0 * (1 + 2 * rho / (1 - rho))
    ax.seg(end, 0, end, 2.1, "compare", 1.5, dash=True)
    ax.label(end, 1.9, "at rest after 8.9 s", "compare", 13, anchor="end", dx=-8, bold=True)
    ax.label(0, 2, "2 m", "ink", 12.5, anchor="start", dx=8, dy=-4)
    ax.label(t0 + t0 * rho, 1.5, "1.5 m", "ink", 12.5, dy=-10)
    ax.label(t0 + 2 * t0 * rho + t0 * rho**2, 1.125, "1.125 m", "ink", 12.5, dy=-10)
    return f


def _koch(points, depth):
    """One more level of the snowflake on a closed list of corner points."""
    for _ in range(depth):
        out = []
        for (ax_, ay), (bx, by) in zip(points, points[1:] + points[:1]):
            dx, dy = (bx - ax_) / 3, (by - ay) / 3
            px, py = ax_ + dx, ay + dy
            qx, qy = ax_ + 2 * dx, ay + 2 * dy
            tx = px + dx * 0.5 + dy * math.sqrt(3) / 2
            ty = py + dy * 0.5 - dx * math.sqrt(3) / 2
            out += [(ax_, ay), (px, py), (tx, ty), (qx, qy)]
        points = out
    return points


@figure("inf-koch")
def _():
    f = Fig(660, 250, "Four shapes in a row. The first is a triangle with three equal sides. In the second, the middle third of every side carries a small triangle, which gives a six-pointed star with 12 sides. In the third and fourth the same is done again to every side, which gives 48 and then 192 sides. The outline gets more and more ragged, and the shape hardly grows.")
    side = 112
    notes = [("3 sides", "perimeter 3"), ("12 sides", "perimeter 4"), ("48 sides", "perimeter 5.33"), ("192 sides", "perimeter 7.11")]
    for i, (sides, per) in enumerate(notes):
        cx, cy = 90 + i * 160, 108
        hgt = side * math.sqrt(3) / 2
        tri = [(cx - side / 2, cy + hgt / 3), (cx, cy - 2 * hgt / 3), (cx + side / 2, cy + hgt / 3)]
        f.poly(_koch(tri, i), "path", "path", 1.4, closed=True)
        f.text(cx, 204, sides, "ink", 13, bold=True)
        f.text(cx, 224, per, "ink", 12.5)
    return f


@figure("inf-panes")
def _():
    f = Fig(660, 290, "Two upright panes of glass, side by side with a gap between them. A ray of light comes from the left. At the first pane a small part turns back and the rest goes on. At the second pane most of it passes to the right. A small part turns back, crosses the gap, turns again at the first pane and then passes the second pane as a second, much weaker ray. A third ray, weaker again, follows in the same way.")
    p1, p2, top, bot = 250, 400, 30, 250
    for x in (p1, p2):
        f.rect(x - 5, top, 10, bot - top, "ink", "active", 1.4)
    f.text(p1, top - 10, "pane 1", "ink", 12.5)
    f.text(p2, top - 10, "pane 2", "ink", 12.5)
    slope = 0.22
    y = 66.0
    f.line(60, y - (p1 - 60) * slope, p1, y, "path", 3.4, arrow=True)
    f.line(p1, y, 90, y + (p1 - 90) * slope, "compare", 1.4, arrow=True)
    widths = [3.0, 1.6, 0.9]
    out = ["0.8464", "0.0054", "0.00003"]
    back = ["0.0677", "0.0004"]
    for k in range(3):
        y2 = y + (p2 - p1) * slope
        f.line(p1, y, p2, y2, "path", widths[k])
        f.line(p2, y2, 560, y2 + (560 - p2) * slope, "path", widths[k], arrow=True)
        f.text(570, y2 + (560 - p2) * slope + 4, out[k], "path", 12.5, "start", bold=True)
        if k < 2:
            y3 = y2 + (p2 - p1) * slope
            f.line(p2, y2, p1, y3, "compare", widths[k + 1])
            f.line(p1, y3, 90, y3 + (p1 - 90) * slope, "compare", widths[k + 1] * 0.8, arrow=True)
            f.text(82, y3 + (p1 - 90) * slope + 4, back[k], "compare", 12.5, "end", bold=True)
            y = y3
    f.text(82, 66 + (p1 - 90) * slope + 4, "0.08", "compare", 12.5, "end", bold=True)
    f.text(96, 18, "light: 1", "path", 12.5, "start", bold=True)
    f.text(570, 116, "passes:", "path", 12.5, "start")
    f.text(82, 84, "sent back:", "compare", 12.5, "end")
    return f


@figure("inf-discount")
def _():
    f = Fig(660, 300, "Two falling curves over the number of steps into the future, from 0 to 500. The curve for the factor 0.9 drops steeply and is close to zero after 50 steps. The curve for the factor 0.99 falls slowly: it is at 0.61 after 50 steps, 0.37 after 100 steps and reaches 0.01 after 459 steps.")
    ax = Axes(f, (64, 26, 540, 230), (0, 500), (0, 1.05), grid=(100, 0.25), ticks=(100, 0.25), xname="", yname="")
    f.text(604, 288, "steps into the future", "ink", 12.5, "end")
    f.text(74, 14, "weight of a reward", "ink", 12.5, "start")
    ax.plot(lambda k: 0.99**k, "path", 2.4, domain=(0, 500))
    ax.plot(lambda k: 0.9**k, "compare", 2.4, domain=(0, 500))
    ax.dot(100, 0.99**100, "path")
    ax.label(100, 0.99**100, "0.37 after 100 steps", "path", 12.5, anchor="start", dx=10, dy=-6)
    ax.dot(459, 0.99**459, "path")
    ax.label(459, 0.99**459, "0.01 after 459 steps", "path", 12.5, anchor="end", dx=6, dy=-14)
    ax.label(150, 0.86, "factor 0.99: all the weights add up to 100", "path", 13, anchor="start", bold=True)
    ax.label(150, 0.74, "factor 0.9: they add up to 10", "compare", 13, anchor="start", bold=True)
    return f


# ---------------------------------------------------------------- lesson 5.5


@figure("ind-circle")
def _():
    f = Fig(660, 240, "Three circles. On the first, 4 points are joined in pairs by straight lines, which cut the disc into 8 regions. On the second, 5 points give 16 regions. On the third, 6 points give 31 regions, one less than the 32 that the pattern 1, 2, 4, 8, 16 promises.")
    sets = [([20, 110, 205, 290], "4 points: 8 regions"), ([-90, -18, 54, 126, 198], "5 points: 16 regions"), ([8, 70, 128, 197, 251, 322], "6 points: 31, not 32")]
    for i, (angles, label) in enumerate(sets):
        cx, cy, r = 112 + i * 218, 104, 84
        f.circle(cx, cy, r, "ink", "path", 1.6)
        pts = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in angles]
        for a in range(len(pts)):
            for b in range(a + 1, len(pts)):
                f.line(pts[a][0], pts[a][1], pts[b][0], pts[b][1], "path", 1.3)
        for px, py in pts:
            f.dot(px, py, "ink", 4)
        f.text(cx, 222, label, "warn" if i == 2 else "ink", 13.5, bold=True)
    return f


def _domino(f, x, y, w, h, tilt, fill):
    """An upright block on the ground at (x, y), tipped to the right by tilt degrees."""
    px, py = x + w, y
    c, s = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    pts = []
    for ax_, ay in [(x, y), (x + w, y), (x + w, y - h), (x, y - h)]:
        dx, dy = ax_ - px, ay - py
        pts.append((px + dx * c - dy * s, py + dx * s + dy * c))
    f.poly(pts, "ink", fill, 1.5, closed=True)


@figure("ind-dominoes")
def _():
    f = Fig(660, 250, "A row of upright dominoes. The first one is tipping over and leans on the second, which has begun to tip as well. Below the row stands a chain of boxes: P of 1, P of 2, P of 3, and so on to P of k and P of k plus 1, with an arrow from each box to the next. The first box is marked as the base case, and the arrows are marked as the step.")
    y, w, h, gap = 118, 13, 72, 56
    tilts = [50, 30, 12, 0, 0, 0, 0, 0, 0]
    for i, t in enumerate(tilts):
        _domino(f, 52 + i * gap, y, w, h, t, "compare" if i == 0 else "path")
    f.line(30, y, 600, y, "ink", 1.6)
    f.text(608, y - 30, "…", "ink", 20, "start")
    f.text(52, 26, "the first one falls", "compare", 13, "start", bold=True)
    f.text(250, 26, "each one that falls knocks over the next", "path", 13, "start", bold=True)
    names = ["P(1)", "P(2)", "P(3)", "…", "P(k)", "P(k+1)", "…"]
    xs = [70, 160, 250, 328, 406, 506, 590]
    for i, (name, x) in enumerate(zip(names, xs)):
        if name != "…":
            wide = 70 if name == "P(k+1)" else 56
            f.rect(x - wide / 2, 160, wide, 32, "compare" if i == 0 else "ink", "compare" if i == 0 else None, 1.4, r=6)
        f.text(x, 177, name, "ink", 14)
        if i < len(names) - 1:
            a = x + (35 if name == "P(k+1)" else 28 if name != "…" else 14)
            b = xs[i + 1] - (35 if names[i + 1] == "P(k+1)" else 28 if names[i + 1] != "…" else 14)
            f.line(a + 3, 176, b - 3, 176, "path", 1.8, arrow=True)
    f.text(70, 216, "base case", "compare", 12.5, bold=True)
    f.text(456, 216, "the step: if P(k), then P(k+1)", "path", 12.5, bold=True)
    return f


@figure("ind-powers")
def _():
    f = Fig(660, 300, "Two rows of points over n from 1 to 6. The points of 2 to the power n are 2, 4, 8, 16, 32, 64. The points of n squared are 1, 4, 9, 16, 25, 36. The two agree at n = 2 and at n = 4. At n = 3 the square is ahead, 9 against 8. From n = 5 on the power of 2 is ahead and pulls away.")
    ax = Axes(f, (64, 26, 540, 230), (0, 6.6), (0, 70), grid=(1, 10), ticks=(1, 10), xname="", yname="")
    f.text(604, 288, "n", "ink", 13, "end")
    pw = [(k, 2**k) for k in range(1, 7)]
    sq = [(k, k * k) for k in range(1, 7)]
    f.poly([(ax.X(a), ax.Y(b)) for a, b in sq], "compare", None, 1.4)
    f.poly([(ax.X(a), ax.Y(b)) for a, b in pw], "path", None, 1.4)
    for a, b in sq:
        ax.dot(a, b, "compare")
    for a, b in pw:
        ax.dot(a, b, "path")
    ax.label(6, 64, "2ⁿ", "path", 15, anchor="end", dx=-12, bold=True)
    ax.label(6, 36, "n²", "compare", 15, anchor="end", dx=-12, dy=-6, bold=True)
    ax.label(3, 9, "n = 3: 9 against 8", "ink", 12.5, anchor="end", dx=-8, dy=-16)
    ax.label(4, 16, "equal at 2 and 4", "ink", 12.5, anchor="start", dx=2, dy=22)
    ax.label(5, 32, "from 5 on, 2ⁿ is ahead", "ink", 12.5, anchor="end", dx=-12, dy=-10)
    return f


@figure("ind-lines")
def _():
    f = Fig(660, 290, "A rectangle crossed by three straight lines, no two of them parallel and no three through one point. They cut it into 7 regions. A fourth line, drawn dashed, crosses each of the three old lines once. The three crossing points cut the new line into four pieces, and each piece splits one old region in two.")
    x0, y0, x1, y1 = 40, 30, 400, 250
    f.rect(x0, y0, x1 - x0, y1 - y0, "muted", "path", 1.2)
    f.line(40, 80, 400, 210, "ink", 2)
    f.line(40, 220, 400, 60, "ink", 2)
    f.line(120, 30, 230, 250, "ink", 2)
    new = lambda x: 185 + 0.05 * (x - 40)
    f.line(40, new(40), 400, new(400), "compare", 2.6, dash=True)
    for x in (110.8, 201.5, 377.5):
        f.dot(x, new(x), "compare", 5)
    for x, label in ((72, "1"), (156, "2"), (290, "3"), (390, "4")):
        f.text(x, new(x) - 10, label, "compare", 13, bold=True)
    lines = [("3 lines: 7 regions", True, "ink"), ("", False, "ink"), ("The 4th line crosses the", False, "ink"), ("3 old lines in 3 points.", False, "ink"), ("The points cut it into", False, "ink"), ("4 pieces, and each piece", False, "ink"), ("splits one region in two.", False, "ink"), ("", False, "ink"), ("7 + 4 = 11 regions", True, "compare")]
    for i, (s, bold, col) in enumerate(lines):
        f.text(430, 60 + 22 * i, s, col, 13.5, "start", bold=bold)
    return f


def _pegs(f, x, y, stacks):
    """Three pegs on a base at (x, y). stacks: for each peg a list of disc sizes, bottom first."""
    f.line(x, y, x + 190, y, "ink", 2)
    for p in range(3):
        px = x + 32 + p * 63
        f.line(px, y, px, y - 72, "ink", 2.4)
        for level, size in enumerate(stacks[p]):
            wide = 14 + 11 * size
            f.rect(px - wide / 2, y - 13 * (level + 1), wide, 12, "ink", "compare" if size == 4 else "path", 1.2, r=3)


@figure("ind-hanoi")
def _():
    f = Fig(660, 240, "Three drawings of three pegs. In the first, the largest disc is alone on the left peg, and the three smaller discs are stacked on the middle peg. In the second, the largest disc has moved to the right peg. In the third, the three smaller discs are stacked on top of the largest disc on the right peg.")
    states = [([4], [3, 2, 1], []), ([], [3, 2, 1], [4]), ([], [], [4, 3, 2, 1])]
    notes = [("1. Move the k smaller discs", "to the spare peg: 2ᵏ − 1 moves"), ("2. Move the largest disc:", "1 move"), ("3. Move the k discs", "on top of it: 2ᵏ − 1 moves")]
    for i, (state, (l1, l2)) in enumerate(zip(states, notes)):
        x = 22 + i * 216
        _pegs(f, x, 130, state)
        f.text(x + 95, 164, l1, "ink", 12.5)
        f.text(x + 95, 182, l2, "ink", 12.5, bold=True)
    f.text(330, 224, "together: (2ᵏ − 1) + 1 + (2ᵏ − 1) = 2ᵏ⁺¹ − 1 moves", "compare", 14, bold=True)
    f.text(22, 26, "k + 1 discs, shown for k = 3", "muted", 12.5, "start")
    return f


@figure("ind-horses")
def _():
    f = Fig(660, 270, "Two rows of numbered circles that stand for horses. The upper row has five horses. A bracket above marks horses 1 to 4 as one group, a bracket below marks horses 2 to 5 as another group, and horses 2, 3 and 4 lie in both. The lower row has two horses. The bracket above marks horse 1 alone, the bracket below marks horse 2 alone, and no horse lies in both groups.")
    y = 82
    for i in range(5):
        both = 1 <= i <= 3
        f.circle(70 + i * 62, y, 21, "ink", "compare" if both else "path", 1.5)
        f.text(70 + i * 62, y + 1, str(i + 1), "ink", 14, bold=True)
    f.brace(46, 280, y - 30, "the first 4: one colour", "path", False, 12.5)
    f.brace(108, 342, y + 30, "the last 4: one colour", "path", True, 12.5)
    f.text(376, y - 16, "5 horses: horses 2, 3 and 4", "ink", 13, "start", bold=True)
    f.text(376, y + 4, "are in both groups. They tie", "ink", 13, "start")
    f.text(376, y + 24, "the two colours together.", "ink", 13, "start")
    y = 204
    for i in range(2):
        f.circle(70 + i * 62, y, 21, "ink", "path", 1.5)
        f.text(70 + i * 62, y + 1, str(i + 1), "ink", 14, bold=True)
    f.brace(46, 94, y - 30, "the first 1", "path", False, 12.5)
    f.brace(108, 156, y + 30, "the last 1", "path", True, 12.5)
    f.text(376, y - 16, "2 horses: no horse is in both", "warn", 13, "start", bold=True)
    f.text(376, y + 4, "groups. Nothing ties the two", "ink", 13, "start")
    f.text(376, y + 24, "colours together.", "ink", 13, "start")
    return f


@figure("ind-stamps")
def _():
    f = Fig(660, 200, "A row of boxes for the amounts 8 to 16 cents. Under each stands a way to pay it with stamps of 3 and 5 cents: 8 is 3 plus 5, 9 is three threes, 10 is two fives. These three are marked as base cases. Curved arrows lead from each amount to the amount 3 cents higher: from 8 to 11, from 9 to 12, from 10 to 13, and so on.")
    x0, w, y = 34, 66, 88
    pay = ["3+5", "3+3+3", "5+5", "8 + 3", "9 + 3", "10 + 3", "11 + 3", "12 + 3", "13 + 3"]
    for i in range(9):
        base = i < 3
        _cell(f, x0 + i * w, y, w, 34, str(8 + i), "ink", "compare" if base else "path", 15, True, "ink")
        f.text(x0 + i * w + w / 2, y + 54, pay[i], "compare" if base else "ink", 12.5, bold=base)
    for i in range(6):
        xa, xb = x0 + i * w + w / 2, x0 + (i + 3) * w + w / 2
        lift = 34 + 8 * (i % 3)
        f.poly([(xa + (xb - xa) * t / 20, y - 4 - lift * math.sin(math.pi * t / 20)) for t in range(21)], "path", None, 1.3)
        f.head(xb - 4, y - 14, xb, y - 3, "path")
    f.text(x0 + 1.5 * w, y + 80, "three base cases", "compare", 12.5, bold=True)
    f.text(x0 + 6 * w, y + 80, "every later amount: an amount 3 lower, plus a 3", "ink", 12.5)
    return f


def _ltiles(size, hole):
    """Tile a size-by-size board without the square hole with L-shaped pieces. Returns (level, cells) pairs."""
    out = []

    def go(x, y, s, hx, hy):
        if s == 1:
            return
        half = s // 2
        mids = [(x + half - 1, y + half - 1), (x + half, y + half - 1), (x + half - 1, y + half), (x + half, y + half)]
        corners = [(x, y), (x + half, y), (x, y + half), (x + half, y + half)]
        piece = []
        for (qx, qy), (mx, my) in zip(corners, mids):
            if qx <= hx < qx + half and qy <= hy < qy + half:
                go(qx, qy, half, hx, hy)
            else:
                piece.append((mx, my))
                go(qx, qy, half, mx, my)
        out.append((s, piece))

    go(0, 0, size, hole[0], hole[1])
    return out


def _board(f, x0, y0, c, size, hole, pieces, quads):
    owner = {}
    fills = {8: "compare", 4: "active", 2: "path"}
    for idx, (level, cells) in enumerate(pieces):
        for cell in cells:
            owner[cell] = idx
            f.rect(x0 + cell[0] * c, y0 + cell[1] * c, c, c, "muted", fills[level], 0.6)
    for i in range(size):
        for j in range(size):
            if (i, j) not in owner and (i, j) != hole:
                f.rect(x0 + i * c, y0 + j * c, c, c, "muted", None, 0.6)
    hx, hy = x0 + hole[0] * c, y0 + hole[1] * c
    f.rect(hx, hy, c, c, "ink", "ink", 1.6)
    f.line(hx + 4, hy + 4, hx + c - 4, hy + c - 4, "ink", 1.8)
    f.line(hx + c - 4, hy + 4, hx + 4, hy + c - 4, "ink", 1.8)
    for i in range(size):
        for j in range(size):
            me = owner.get((i, j), -1 if (i, j) != hole else -2)
            if i + 1 < size:
                other = owner.get((i + 1, j), -1 if (i + 1, j) != hole else -2)
                if me != other and (me >= 0 or other >= 0):
                    f.line(x0 + (i + 1) * c, y0 + j * c, x0 + (i + 1) * c, y0 + (j + 1) * c, "ink", 1.8)
            if j + 1 < size:
                other = owner.get((i, j + 1), -1 if (i, j + 1) != hole else -2)
                if me != other and (me >= 0 or other >= 0):
                    f.line(x0 + i * c, y0 + (j + 1) * c, x0 + (i + 1) * c, y0 + (j + 1) * c, "ink", 1.8)
    f.rect(x0, y0, size * c, size * c, "ink", None, 2)
    if quads:
        f.line(x0 + size * c / 2, y0, x0 + size * c / 2, y0 + size * c, "ink", 1.4, dash=True)
        f.line(x0, y0 + size * c / 2, x0 + size * c, y0 + size * c / 2, "ink", 1.4, dash=True)


@figure("ind-ltile")
def _():
    f = Fig(660, 300, "Two boards of 8 by 8 squares, each with the same one square missing. On the left board, dashed lines cut the board into four quarters of 4 by 4, and one L-shaped piece of three squares lies at the centre so that it covers one square of each quarter that has no missing square. On the right board the whole board is covered by 21 L-shaped pieces.")
    hole = (5, 2)
    pieces = _ltiles(8, hole)
    centre = [p for p in pieces if p[0] == 8]
    _board(f, 34, 34, 27, 8, hole, centre, True)
    _board(f, 410, 34, 27, 8, hole, pieces, False)
    f.text(34 + 108, 276, "one piece at the centre", "ink", 13, bold=True)
    f.text(410 + 108, 276, "the same again in every quarter", "ink", 13, bold=True)
    f.line(270, 142, 392, 142, "ink", 1.8, arrow=True)
    f.text(331, 120, "each quarter now", "ink", 12.5)
    f.text(331, 166, "lacks one square", "ink", 12.5)
    return f


@figure("ind-polygon")
def _():
    f = Fig(660, 250, "A polygon with seven corners. A dashed line joins two corners that are next but one to each other and cuts off a triangle, which is shaded. What is left is a polygon with six corners.")
    pts = [(150, 36), (252, 60), (296, 142), (240, 214), (120, 220), (52, 150), (68, 72)]
    f.poly(pts, "ink", "path", 2, closed=True)
    f.poly([pts[1], pts[2], pts[3]], "ink", "compare", 2, closed=False)
    f.line(pts[1][0], pts[1][1], pts[3][0], pts[3][1], "ink", 1.8, dash=True)
    for px, py in pts:
        f.dot(px, py, "ink", 4)
    f.text(150, 138, "k corners", "ink", 14, bold=True)
    lines = [("A polygon with k + 1 corners is a polygon", False), ("with k corners and the triangle that the", False), ("dashed line cuts off.", False), ("", False), ("angles: (k − 2) · 180° + 180°", True), ("= ((k + 1) − 2) · 180°", True)]
    for i, (s, bold) in enumerate(lines):
        f.text(350, 84 + 24 * i, s, "ink", 13.5, "start", bold=bold)
    return f


# ---------------------------------------------------------------- lesson 5.6


@figure("rec-loan")
def _():
    f = Fig(660, 300, "The balance of a loan over 360 months. It starts at 200,000 dollars and falls slowly at first, then faster and faster, and reaches zero after 360 months. A dashed level line at 240,000 lies above it: the gap between the balance and that line is 40,000 at the start and 240,000 at the end. A dashed straight line from 200,000 down to zero at 167 months shows the guess that leaves the interest out.")
    ax = Axes(f, (72, 26, 540, 230), (0, 380), (0, 260), grid=(60, 50), ticks=(60, 50), xname="", yname="")
    f.text(612, 288, "months", "ink", 12.5, "end")
    f.text(80, 14, "balance in thousand dollars", "ink", 12.5, "start")
    ax.seg(0, 240, 380, 240, "compare", 1.5, dash=True)
    ax.label(372, 240, "240,000: the balance that would never fall", "compare", 12.5, anchor="end", dy=-9, bold=True)
    ax.seg(0, 200, 167, 0, "warn", 1.4, dash=True)
    ax.label(96, 60, "no interest:", "warn", 12.5, anchor="end", dx=-6)
    ax.label(96, 60, "167 months", "warn", 12.5, anchor="end", dx=-6, dy=17)
    ax.plot(lambda t: 240 - 40 * 1.005**t, "path", 2.6, domain=(0, 359.25))
    ax.dot(0, 200, "path")
    ax.dot(359.25, 0, "path")
    ax.label(322, 0, "paid off:", "path", 12.5, anchor="end", dx=-12, dy=-30, bold=True)
    ax.label(322, 0, "360 months", "path", 12.5, anchor="end", dx=-12, dy=-13, bold=True)
    ax.seg(240, 240, 240, 240 - 40 * 1.005**240, "ink", 1.2, arrow=True)
    ax.label(240, 180, "the gap grows by", "ink", 12.5, anchor="start", dx=8)
    ax.label(240, 180, "0.5% every month", "ink", 12.5, anchor="start", dx=8, dy=17)
    return f


@figure("rec-gap")
def _():
    f = Fig(660, 250, "A number line with a fixed point marked at the right. Four terms of a sequence lie to its left. Their distances to the fixed point are a gap, half of it, a quarter of it and an eighth of it. Arcs lead from each term to the next.")
    y, xs, star = 96, [60, 330, 465, 532.5], 600
    f.line(30, y, 630, y, "ink", 1.4)
    f.line(star, y - 46, star, y + 16, "compare", 1.6, dash=True)
    f.text(star, y - 56, "fixed point a*", "compare", 13, bold=True)
    names = ["a₀", "a₁", "a₂", "a₃"]
    for i, x in enumerate(xs):
        f.dot(x, y, "path", 5)
        f.text(x, y + 24, names[i], "path", 14, bold=True)
    for i in range(3):
        xa, xb = xs[i], xs[i + 1]
        lift = 30 - 7 * i
        f.poly([(xa + (xb - xa) * t / 20, y - 6 - lift * math.sin(math.pi * t / 20)) for t in range(21)], "path", None, 1.3)
        f.head(xb - 5, y - 15, xb, y - 6, "path")
    labels = ["gap", "r × gap", "r² × gap"]
    for i in range(3):
        f.brace(xs[i], star, y + 44 + 30 * i, labels[i], "ink", True, 12.5)
    return f


@figure("rec-cases")
def _():
    f = Fig(660, 235, "Five small charts of the first eight terms of a sequence with the rule: multiply by r and add d. For r = 0.75 the terms close in on the fixed point from one side. For r = minus 0.75 they hop across it and close in. For r = 1.25 they run away from it faster and faster. For r = minus 1 they flip between two values for ever. For r = 1 there is no fixed point and the terms climb in a straight line.")
    cases = [(0.75, "r = 0.75", "closes in", "from one side", True), (-0.75, "r = −0.75", "closes in,", "hopping across", True), (1.25, "r = 1.25", "runs away", "", False), (-1.0, "r = −1", "flips for ever", "", False), (1.0, "r = 1", "no fixed point:", "a steady climb", False)]
    w, gap, top, hh = 108, 20, 44, 120
    for i, (r, title, note1, note2, settles) in enumerate(cases):
        x0 = 22 + i * (w + gap)
        f.rect(x0, top, w, hh, "muted", None, 1)
        f.text(x0 + w / 2, top - 14, title, "ink", 14, bold=True)
        if r == 1.0:
            vals, lo, hi, star = [k * 1.0 for k in range(8)], -0.6, 7.6, None
        else:
            vals, star = [r**k for k in range(8)], 0.0
            lo, hi = (-0.4, 5.2) if r > 1 else (-1.25, 1.25)
        Y = lambda v: top + hh - (v - lo) / (hi - lo) * hh
        if star is not None:
            f.line(x0, Y(star), x0 + w, Y(star), "compare", 1.4, dash=True)
        pts = [(x0 + 10 + k * (w - 20) / 7, Y(v)) for k, v in enumerate(vals)]
        f.poly(pts, "path", None, 1.6)
        for px, py in pts:
            f.dot(px, py, "path", 3.2)
        f.text(x0 + w / 2, top + hh + 22, note1, "compare" if settles else "warn", 12.5, bold=True)
        if note2:
            f.text(x0 + w / 2, top + hh + 40, note2, "compare" if settles else "warn", 12.5, bold=True)
    f.text(330, top + hh + 64, "dashed line: the fixed point", "ink", 12.5)
    return f


def _cobweb(f, box, slope, cut, start, steps, title, note, colour):
    """The staircase of the rule y = slope x + cut between the rule and y = x."""
    x0, y0, s = box
    lo, hi = 0.0, 8.0
    X = lambda v: x0 + (v - lo) / (hi - lo) * s
    Y = lambda v: y0 + s - (v - lo) / (hi - lo) * s
    f.rect(x0, y0, s, s, "muted", None, 1)
    f.line(X(lo), Y(lo), X(hi), Y(hi), "ink", 1.3)
    f.text(X(7.1), Y(7.1) + 16, "y = x", "ink", 12.5, "start")
    xa, xb = lo, hi
    if slope * hi + cut > hi:
        xb = (hi - cut) / slope
    if cut < lo:
        xa = (lo - cut) / slope
    f.line(X(xa), Y(slope * xa + cut), X(xb), Y(slope * xb + cut), "path", 2.2)
    star = cut / (1 - slope)
    v, pts = start, [(X(start), Y(lo))]
    for _ in range(steps):
        nxt = slope * v + cut
        if not lo <= nxt <= hi:
            break
        pts += [(X(v), Y(nxt)), (X(nxt), Y(nxt))]
        v = nxt
    f.poly(pts, colour, None, 1.5)
    f.head(pts[-2][0], pts[-2][1], pts[-1][0], pts[-1][1], colour)
    f.dot(X(star), Y(star), "compare", 5)
    f.dot(X(start), Y(lo), colour, 4)
    f.text(X(start), Y(lo) + 17, "start", colour, 12.5)
    f.text(x0 + s / 2, y0 - 12, title, "ink", 13.5, bold=True)
    f.text(x0 + s / 2, y0 + s + 40, note, colour, 12.5, bold=True)
    return X, Y, star


@figure("rec-cobweb")
def _():
    f = Fig(660, 330, "Two square charts. In each, the diagonal y = x and the straight line of the rule cross at the fixed point. A staircase starts on the horizontal axis, goes up to the line of the rule, across to the diagonal, up to the rule again, and so on. In the left chart the rule has the slope 0.5, flatter than the diagonal, and the staircase closes in on the fixed point. In the right chart the rule has the slope 1.5, steeper than the diagonal, and the staircase runs away from the fixed point.")
    X, Y, star = _cobweb(f, (60, 34, 240), 0.5, 2.0, 0.6, 7, "the rule: y = 0.5x + 2", "flatter than y = x: the steps close in", "compare")
    f.text(X(star) + 10, Y(star) + 16, "fixed point 4", "compare", 12.5, "start")
    f.text(X(6.3), Y(5.15) + 20, "the rule", "path", 12.5, "start")
    X, Y, star = _cobweb(f, (370, 34, 240), 1.5, -2.0, 4.3, 7, "the rule: y = 1.5x − 2", "steeper than y = x: the steps run away", "warn")
    f.text(X(star) - 10, Y(star) - 10, "fixed point 4", "compare", 12.5, "end")
    f.text(X(2.2), Y(1.3) + 4, "the rule", "path", 12.5, "start")
    return f


@figure("rec-subs")
def _():
    f = Fig(660, 290, "The number of subscribers over 60 months for two starting values. Starting at 10,000 the number climbs, quickly at first and then ever more slowly. Starting at 70,000 it falls in the same manner. Both curves close in on a dashed level line at 40,000.")
    ax = Axes(f, (72, 26, 540, 220), (0, 62), (0, 80), grid=(12, 20), ticks=(12, 20), xname="", yname="")
    f.text(612, 278, "months", "ink", 12.5, "end")
    f.text(80, 14, "subscribers in thousands", "ink", 12.5, "start")
    ax.seg(0, 40, 62, 40, "compare", 1.5, dash=True)
    up = lambda t: 40 - 30 * 0.95**t
    down = lambda t: 40 + 30 * 0.95**t
    ax.plot(up, "path", 2.4, domain=(0, 60))
    ax.plot(down, "active", 2.4, domain=(0, 60))
    for t in range(0, 61, 6):
        ax.dot(t, up(t), "path", size=11)
        ax.dot(t, down(t), "active", size=11)
    ax.label(13, up(12), "start: 10,000", "path", 12.5, anchor="start", dx=6, dy=16, bold=True)
    ax.label(13, down(12), "start: 70,000", "active", 12.5, anchor="start", dx=6, dy=-10, bold=True)
    ax.label(60, 40, "fixed point: 40,000", "compare", 12.5, anchor="end", dy=30, bold=True)
    return f


@figure("rec-lake")
def _():
    f = Fig(660, 290, "The amount of a pollutant in a lake over 22 years. For ten years it rises, quickly at first and then more slowly, towards a dashed level line at 30 tonnes, and reaches 26.8 tonnes. In year 10 the factory closes. From then on the amount falls by a fifth every year and passes below a second dashed line at 3 tonnes in year 20.")
    ax = Axes(f, (64, 26, 548, 220), (0, 22.6), (0, 34), grid=(2, 5), ticks=(2, 5), xname="", yname="")
    f.text(612, 278, "years", "ink", 12.5, "end")
    f.text(72, 14, "pollutant in the lake, in tonnes", "ink", 12.5, "start")
    ax.seg(0, 30, 22.6, 30, "compare", 1.4, dash=True)
    ax.label(22.4, 30, "30 t: where it was heading", "compare", 12.5, anchor="end", dy=-8)
    ax.seg(0, 3, 22.6, 3, "done", 1.4, dash=True)
    ax.label(9.6, 3, "3 t", "done", 12.5, anchor="end", dy=-7, bold=True)
    ax.seg(10, 0, 10, 34, "ink", 1.1, dash=True)
    ax.label(10, 9, "the factory closes", "ink", 12.5, anchor="end", dx=-8)
    top = 30 * (1 - 0.8**10)
    rise = [(k, 30 * (1 - 0.8**k)) for k in range(11)]
    fall = [(10 + k, top * 0.8**k) for k in range(13)]
    f.poly([(ax.X(a), ax.Y(b)) for a, b in rise], "warn", None, 1.6)
    f.poly([(ax.X(a), ax.Y(b)) for a, b in fall], "path", None, 1.6)
    for a, b in rise:
        ax.dot(a, b, "warn", size=11)
    for a, b in fall[1:]:
        ax.dot(a, b, "path", size=11)
    ax.label(10, top, "26.8 t", "ink", 12.5, anchor="end", dx=-10, dy=-12, bold=True)
    ax.label(20.4, top * 0.8**10, "2.9 t in year 20", "path", 12.5, anchor="middle", dy=-34, bold=True)
    return f


@figure("rec-fish")
def _():
    f = Fig(660, 300, "The stock of fish over 18 years for three starting values. Starting at 500 tonnes the stock stays level. Starting at 520 tonnes it grows, slowly at first and then faster, to more than 1,000 tonnes. Starting at 480 tonnes it shrinks, slowly at first and then faster, and reaches zero in year 18.")
    ax = Axes(f, (72, 26, 540, 230), (0, 19), (0, 1100), grid=(2, 200), ticks=(2, 200), xname="", yname="")
    f.text(612, 288, "years", "ink", 12.5, "end")
    f.text(80, 14, "stock in tonnes", "ink", 12.5, "start")
    ax.seg(0, 500, 19, 500, "compare", 1.5, dash=True)
    for start, colour in ((520, "path"), (480, "warn")):
        pts = [(k, 500 + (start - 500) * 1.2**k) for k in range(19)]
        pts = [(a, b) for a, b in pts if b >= 0]
        if start == 480:
            pts.append((math.log(25) / math.log(1.2), 0))
        f.poly([(ax.X(a), ax.Y(b)) for a, b in pts], colour, None, 1.7)
        for a, b in pts[:18]:
            ax.dot(a, b, colour, size=11)
    ax.label(18.8, 500, "start 500: stays at 500", "compare", 12.5, anchor="end", dy=18, bold=True)
    ax.label(13, 500 + 20 * 1.2**13, "start 520", "path", 12.5, anchor="end", dx=-10, dy=-8, bold=True)
    ax.label(13, 500 - 20 * 1.2**13, "start 480", "warn", 12.5, anchor="end", dx=-10, dy=16, bold=True)
    ax.label(15.3, 0, "gone in year 18", "warn", 12.5, anchor="end", dy=-10)
    return f


@figure("rec-tree")
def _():
    f = Fig(660, 312, "A tree of boxes. The top row is one list of n names. The next row is two lists of n over 2 names, the next four lists of n over 4, and so on down to n lists of one name each. Beside every row but the last stands the work of merging on that row, which is n each time. A brace at the left says that there are log base 2 of n rows with work.")
    rows = [(1, "n"), (2, "n/2"), (4, "n/4"), (8, "n/8")]
    left, width, top, dy, h = 118, 300, 30, 46, 26
    for i, (count, name) in enumerate(rows):
        gap = 8
        w = (width - gap * (count - 1)) / count
        for j in range(count):
            x = left + j * (w + gap)
            _cell(f, x, top + i * dy, w, h, name if w > 34 else "", "ink", "path", 12.5, False, "ink")
        f.text(left + width + 18, top + i * dy + h / 2 + 1, "merging on this row: n", "ink", 12.5, "start")
    yd = top + 4 * dy
    f.text(left + width / 2, yd + 4, "⋮", "ink", 18)
    yb = yd + 26
    for j in range(32):
        f.rect(left + j * (width / 32) + 1, yb, width / 32 - 2, 16, "ink", "compare", 1)
    f.text(left + width + 18, yb + 9, "n lists of one name: no work", "ink", 12.5, "start")
    f.line(left - 22, top, left - 22, top + 3 * dy + h + 22, "ink", 1.2)
    f.line(left - 22, top, left - 14, top, "ink", 1.2)
    f.line(left - 22, top + 3 * dy + h + 22, left - 14, top + 3 * dy + h + 22, "ink", 1.2)
    f.text(left - 32, top + 1.5 * dy + 6, "log₂ n rows", "ink", 12.5, "end")
    f.text(left - 32, top + 1.5 * dy + 24, "with work", "ink", 12.5, "end")
    f.text(left + width / 2, yb + 46, "together: n · log₂ n", "compare", 14, bold=True)
    return f


@figure("rec-stairs")
def _():
    f = Fig(660, 215, "The five ways to climb four stairs with strides of one stair or two stairs, each drawn as a row of blocks of width one or two. Three ways end with a stride of one: 1 1 1 1, 2 1 1 and 1 2 1. Without the last stride they are the three ways to climb three stairs. Two ways end with a stride of two: 1 1 2 and 2 2. Without the last stride they are the two ways to climb two stairs.")
    u, hh = 44, 26

    def way(x, y, strides, last):
        for i, s in enumerate(strides):
            end = i == len(strides) - 1
            f.rect(x + 2, y, s * u - 4, hh, "ink", last if end else "path", 1.2, r=5)
            f.text(x + s * u / 2, y + hh / 2 + 1, str(s), "ink", 13, bold=end)
            x += s * u

    f.text(60 + 2 * u, 24, "the last stride is 1", "compare", 13, bold=True)
    for i, st in enumerate([(1, 1, 1, 1), (2, 1, 1), (1, 2, 1)]):
        way(60, 42 + i * 38, st, "compare")
    f.text(60 + 2 * u, 42 + 3 * 38 + 14, "3 ways: the ways to climb 3 stairs,", "ink", 12.5)
    f.text(60 + 2 * u, 42 + 3 * 38 + 32, "each with one more stride of 1", "ink", 12.5)
    f.text(400 + 2 * u, 24, "the last stride is 2", "active", 13, bold=True)
    for i, st in enumerate([(1, 1, 2), (2, 2)]):
        way(400, 42 + i * 38, st, "active")
    f.text(400 + 2 * u, 42 + 3 * 38 + 14, "2 ways: the ways to climb 2 stairs,", "ink", 12.5)
    f.text(400 + 2 * u, 42 + 3 * 38 + 32, "each with one more stride of 2", "ink", 12.5)
    return f


@figure("rec-strassen")
def _():
    f = Fig(660, 250, "At the left a square table of order 2s cut into four square blocks of order s. At the right two rows. The usual way needs 8 products of blocks, drawn as 8 large squares, and 4 additions of blocks, drawn as 4 small squares. Strassen's way needs 7 products of blocks, drawn as 7 large squares, and 18 additions or subtractions of blocks, drawn as 18 small squares.")
    x0, y0, s = 30, 56, 62
    for i in range(2):
        for j in range(2):
            _cell(f, x0 + j * s, y0 + i * s, s, s, "order s", "ink", "path", 12, False, "ink")
    f.text(x0 + s, y0 - 14, "a table of order 2s", "ink", 12.5, bold=True)
    f.text(x0 + s, y0 + 2 * s + 20, "four blocks", "ink", 12.5)

    def row(y, name, products, sums, colour):
        f.text(210, y - 12, name, colour, 13, "start", bold=True)
        for i in range(products):
            f.rect(210 + i * 30, y, 24, 24, "ink", "path", 1.1)
        xs = 210 + 8 * 30 + 16
        for i in range(sums):
            f.rect(xs + (i % 9) * 15, y + (i // 9) * 14, 10, 10, "ink", "compare", 1)
        return xs

    xs = row(64, "the usual way: 8 products of blocks, 4 additions of blocks", 8, 4, "ink")
    row(148, "Strassen: 7 products of blocks, 18 additions of blocks", 7, 18, "compare")
    f.rect(210, 208, 16, 16, "ink", "path", 1.1)
    f.text(234, 217, "a product of two blocks: about 2s³ operations", "ink", 12.5, "start")
    f.rect(213, 230, 10, 10, "ink", "compare", 1)
    f.text(234, 236, "an addition of two blocks: s² operations", "ink", 12.5, "start")
    return f


# ---------------------------------------------------------------- lesson 5.7


def _keypad(f, x0, y0, worn, title, note):
    keys = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "*", "0", "#"]
    w, h, gap = 46, 36, 8
    f.rect(x0 - 14, y0 - 14, 3 * w + 2 * gap + 28, 4 * h + 3 * gap + 28, "muted", None, 1.2, r=10)
    for i, key in enumerate(keys):
        x, y = x0 + (i % 3) * (w + gap), y0 + (i // 3) * (h + gap)
        hit = key in worn
        f.rect(x, y, w, h, "active" if hit else "muted", "active" if hit else None, 1.6 if hit else 1, r=6)
        f.text(x + w / 2, y + h / 2 + 1, key, "ink" if hit else "muted", 16, bold=hit)
    mid = x0 + (3 * w + 2 * gap) / 2
    f.text(mid, y0 - 30, title, "ink", 13.5, bold=True)
    f.text(mid, y0 + 4 * h + 3 * gap + 34, note, "active", 13)


@figure("cnt-keypad")
def _():
    f = Fig(660, 290, "Two door keypads with the keys 1 to 9, star, 0 and hash. On the left keypad four keys are worn from use: 2, 5, 7 and 9. On the right keypad only three keys are worn: 2, 5 and 7. Under each stands the question how many codes of four presses fit the worn keys.")
    _keypad(f, 96, 62, {"2", "5", "7", "9"}, "four worn keys", "how many codes fit?")
    _keypad(f, 410, 62, {"2", "5", "7"}, "three worn keys", "how many codes fit?")
    return f


def _tree(f, x0, y0, first, second, title, total):
    """A tree of two choices: `second[a]` lists what may follow `a`."""
    leaves = sum(len(second[a]) for a in first)
    step = 22
    height = (leaves - 1) * step
    f.text(x0 + 100, y0 - 26, title, "ink", 13.5, bold=True)
    f.dot(x0, y0 + height / 2, "ink", 4)
    row = 0
    for a in first:
        kids = second[a]
        ya = y0 + (row + (len(kids) - 1) / 2) * step
        f.line(x0, y0 + height / 2, x0 + 84, ya, "path", 1.3)
        f.circle(x0 + 96, ya, 11, "path", "path", 1.2)
        f.text(x0 + 96, ya + 1, a, "ink", 13, bold=True)
        for b in kids:
            yb = y0 + row * step
            f.line(x0 + 108, ya, x0 + 176, yb, "compare", 1.2)
            f.circle(x0 + 187, yb, 10, "compare", "compare", 1.2)
            f.text(x0 + 187, yb + 1, b, "ink", 12.5, bold=True)
            f.text(x0 + 226, yb + 1, a + " " + b, "ink", 13, mono=True)
            row += 1
    f.text(x0 + 96, y0 + height + 34, "first press", "path", 12)
    f.text(x0 + 187, y0 + height + 34, "second", "compare", 12)
    f.text(x0 + 100, y0 + height + 60, total, "ink", 14, bold=True)


@figure("cnt-tree")
def _():
    f = Fig(660, 300, "Two trees for a code of two presses on the keys 1, 2 and 3. Left, a key may be pressed twice: each of the three first presses has three second presses, which gives the nine codes 11, 12, 13, 21, 22, 23, 31, 32, 33. Right, the two presses must differ: after 1 come 2 or 3, after 2 come 1 or 3, after 3 come 1 or 2. The keys on offer change from branch to branch, but there are always two of them, which gives six codes.")
    every = {a: ["1", "2", "3"] for a in "123"}
    other = {a: [b for b in "123" if b != a] for a in "123"}
    _tree(f, 50, 52, "123", every, "a key may be used twice", "3 × 3 = 9 codes")
    _tree(f, 380, 85, "123", other, "two different keys", "3 × 2 = 6 codes")
    return f


@figure("cnt-divide")
def _():
    import itertools

    f = Fig(660, 318, "Sixty ordered choices of three flavours out of A, B, C, D, E, written as words of three letters and sorted into ten rows. Each row holds the six orders of the same three flavours: the first row is ABC, ACB, BAC, BCA, CAB, CBA. At the end of each row stands the one group that all six belong to, such as A, B, C. Six orders for each group: 60 divided by 6 is 10 groups.")
    x0, y0, dx, dy = 40, 58, 58, 23
    f.text(x0 + 3 * dx - 10, 24, "60 choices with an order (cone)", "path", 13.5, bold=True)
    f.text(548, 24, "10 groups (cup)", "compare", 13.5, bold=True)
    for r, group in enumerate(itertools.combinations("ABCDE", 3)):
        y = y0 + r * dy
        if r % 2 == 0:
            f.rect(x0 - 16, y - 11, 6 * dx + 12, dy, None, "path", 0)
        for c, word in enumerate(itertools.permutations(group)):
            f.text(x0 + c * dx + 18, y + 1, "".join(word), "ink", 13, mono=True)
        f.line(x0 + 6 * dx + 6, y, 478, y, "muted", 1.1, arrow=True)
        f.text(548, y + 1, "{" + ", ".join(group) + "}", "compare", 13, bold=True)
    f.text(330, y0 + 10 * dy + 14, "every group stands 3 · 2 · 1 = 6 times on the left:   60 ÷ 6 = 10", "ink", 13.5)
    return f


@figure("cnt-stars")
def _():
    f = Fig(660, 262, "Three cups of three scoops, each written as a row of seven places that hold three stars and four bars. The four bars cut the row into five sections for the flavours A to E, and the stars in a section are the scoops of that flavour. Star, bar, bar, star, star, bar, bar is one scoop of A and two of C. Bar, star, star, star, bar, bar, bar is three scoops of B. Star, bar, bar, bar, star, bar, star is one scoop each of A, D and E. Choosing the three places for the stars out of seven gives 35 cups.")
    rows = [("*||**||", "A, C, C"), ("|***|||", "B, B, B"), ("*|||*|*", "A, D, E")]
    x0, y0, w, dy = 150, 50, 44, 56
    f.text(x0 + 3.5 * w, 22, "7 places: 3 stars (scoops) and 4 bars (walls between the flavours)", "ink", 13)
    for r, (word, cup) in enumerate(rows):
        y = y0 + r * dy
        flavour = 0
        start = x0
        for i, ch in enumerate(word + "|"):
            x = x0 + i * w
            if ch == "|" or i == 7:
                f.text((start + x) / 2, y + 40, "ABCDE"[flavour], "muted", 11.5)
                flavour += 1
                start = x + w
            if i == 7:
                break
            f.rect(x + 3, y, w - 6, 28, "compare" if ch == "*" else "muted", "compare" if ch == "*" else None, 1.2, r=5)
            f.text(x + w / 2, y + 15, "★" if ch == "*" else "|", "ink", 15, bold=ch == "|")
        f.text(x0 - 16, y + 15, "cup " + str(r + 1), "muted", 12.5, "end")
        f.line(x0 + 7 * w + 6, y + 14, x0 + 7 * w + 40, y + 14, "muted", 1.1, arrow=True)
        f.text(x0 + 7 * w + 50, y + 15, cup, "compare", 14, "start", bold=True)
    f.text(330, y0 + 3 * dy + 26, "choose 3 of the 7 places for the stars: 35 cups", "ink", 13.5, bold=True)
    return f


def _code(f, x, y, digits, marks=None, size=17):
    for i, d in enumerate(digits):
        colour = "ink" if not marks else marks[i]
        f.text(x + i * 20, y, d, colour, size, bold=bool(marks) and marks[i] != "ink", mono=True)


@figure("cnt-same")
def _():
    import itertools

    f = Fig(660, 268, "Left: the two fives of the code 2 5 5 7 are painted in two colours. Painted, 2 5 5 7 can be written in two ways that differ only in which five comes first, and both are the same code. So the 24 orders of four painted digits fall into pairs, which leaves 12 codes. Right: the twelve codes with one 2, two 5s and one 7, from 2557 to 7552.")
    f.text(150, 26, "paint the two 5s: 4! = 24 orders", "ink", 13.5, bold=True)
    _code(f, 60, 74, "2557", ["ink", "path", "compare", "ink"], 20)
    _code(f, 60, 118, "2557", ["ink", "compare", "path", "ink"], 20)
    f.line(150, 74, 196, 92, "muted", 1.2, arrow=True)
    f.line(150, 118, 196, 100, "muted", 1.2, arrow=True)
    _code(f, 210, 96, "2557", None, 20)
    f.text(150, 164, "each code appears twice:", "ink", 13)
    f.text(150, 186, "24 ÷ 2 = 12 codes", "active", 15, bold=True)
    f.text(150, 226, "the doubled key can be 2, 5 or 7:", "ink", 13)
    f.text(150, 248, "3 · 12 = 36 codes", "active", 15, bold=True)
    codes = sorted(set("".join(p) for p in itertools.permutations("2557")))
    f.text(486, 26, "the 12 codes with two 5s", "ink", 13.5, bold=True)
    f.rect(346, 44, 280, 4 * 46 + 12, "muted", None, 1, r=8)
    for i, code in enumerate(codes):
        _code(f, 372 + (i % 3) * 92, 76 + (i // 3) * 46, code, None, 17)
    return f


@figure("cnt-subsets")
def _():
    import itertools

    f = Fig(660, 256, "The sixteen words of four bits, sorted into five columns by their number of ones. No ones: 0000. One 1: 1000, 0100, 0010, 0001. Two ones: six words from 1100 to 0011. Three ones: 1110, 1101, 1011, 0111. Four ones: 1111. The columns hold 1, 4, 6, 4 and 1 words, which add up to 16.")
    words = ["".join(w) for w in itertools.product("10", repeat=4)]
    x0, dx, y0, dy = 76, 112, 62, 24
    counts = []
    for k in range(5):
        col = [w for w in words if w.count("1") == k]
        counts.append(len(col))
        x = x0 + k * dx
        f.text(x, 24, f"{k} ones" if k != 1 else "1 one", "path", 13, bold=True)
        f.rect(x - 44, 40, 88, 6 * dy + 10, "muted", None, 1, r=8)
        for i, w in enumerate(col):
            f.text(x, y0 + i * dy, w, "ink", 14.5, mono=True)
        f.text(x, y0 + 6 * dy + 22, str(len(col)), "active", 18, bold=True)
        if k < 4:
            f.text(x + dx / 2, y0 + 6 * dy + 22, "+", "ink", 16)
    f.text(x0 + 4 * dx + 58, y0 + 6 * dy + 22, "= 16", "ink", 16, "start", bold=True)
    return f


@figure("cnt-grid")
def _():
    f = Fig(660, 306, "A street grid, six blocks wide and four blocks high. The start S is the bottom left corner and the goal G the top right corner. One shortest route is drawn: east, east, north, east, north, north, east, east, north, east. Every shortest route is a word of six letters E and four letters N. The crossing C, three blocks east and two blocks north of the start, is marked.")
    x0, y0, u = 150, 232, 48
    for i in range(7):
        f.line(x0 + i * u, y0, x0 + i * u, y0 - 4 * u, "muted", 1)
    for j in range(5):
        f.line(x0, y0 - j * u, x0 + 6 * u, y0 - j * u, "muted", 1)
    route = "EENENNEENE"
    x, y = 0, 0
    pts = [(x0, y0)]
    for step in route:
        x, y = (x + 1, y) if step == "E" else (x, y + 1)
        pts.append((x0 + x * u, y0 - y * u))
    f.poly(pts, "active", None, 3.2, closed=False)
    f.dot(x0, y0, "ink", 5)
    f.text(x0 - 14, y0 + 4, "S", "ink", 15, "end", bold=True)
    f.dot(x0 + 6 * u, y0 - 4 * u, "ink", 5)
    f.text(x0 + 6 * u + 14, y0 - 4 * u - 2, "G", "ink", 15, "start", bold=True)
    f.hollow(x0 + 3 * u, y0 - 2 * u, "compare", 6)
    f.text(x0 + 3 * u + 12, y0 - 2 * u + 16, "C", "compare", 15, "start", bold=True)
    f.text(x0 + 3 * u, y0 + 26, "6 blocks east", "muted", 12.5)
    f.text(x0 + 6 * u + 20, y0 - 2 * u, "4 blocks", "muted", 12.5, "start")
    f.text(x0 + 6 * u + 20, y0 - 2 * u + 17, "north", "muted", 12.5, "start")
    f.text(x0 + 3 * u, y0 + 52, "this route:  E E N E N N E E N E", "active", 14, bold=True, mono=True)
    return f


@figure("cnt-overcount")
def _():
    f = Fig(660, 250, "One panel reached by two routes. Route one: pick the designer Dana first, then add Dev, Eli and Eve from the other eleven people. Route two: pick the designer Dev first, then add Dana, Eli and Eve. Both routes end at the same panel of Dana, Dev, Eli and Eve. The method counts this panel twice, once for each designer on it.")

    def chip(x, y, name, colour):
        f.rect(x, y, 58, 28, colour, colour, 1.3, r=14)
        f.text(x + 29, y + 15, name, "ink", 13, bold=True)

    for r, (lead, rest) in enumerate([("Dana", ["Dev", "Eli", "Eve"]), ("Dev", ["Dana", "Eli", "Eve"])]):
        y = 60 + r * 96
        f.text(22, y + 15, "route " + str(r + 1), "muted", 12.5, "start")
        chip(84, y, lead, "compare")
        f.text(113, y - 14, "the designer", "compare", 11.5)
        f.text(162, y + 15, "+", "ink", 15)
        for i, name in enumerate(rest):
            chip(182 + i * 64, y, name, "compare" if name in ("Dana", "Dev") else "path")
        f.text(182 + 93, y - 14, "three of the other eleven", "muted", 11.5)
        f.line(378, y + 14, 446, 122 + (10 if r == 0 else 18), "muted", 1.3, arrow=True)
    f.rect(452, 96, 190, 82, "active", None, 1.8, r=10)
    f.text(547, 114, "the same panel", "active", 12.5, bold=True)
    for i, name in enumerate(["Dana", "Dev", "Eli", "Eve"]):
        f.text(476 + i * 47, 146, name, "ink", 13, bold=True)
    f.text(547, 204, "counted twice:", "ink", 12.5)
    f.text(547, 222, "once for each designer on it", "ink", 12.5)
    return f


@figure("cnt-chess")
def _():
    f = Fig(660, 236, "The 64 squares of a chessboard written as one row of 64 places, shown in two lines of 32. The places are sorted by what stands on them: 32 empty squares, 8 white pawns, 8 black pawns, then six pairs of like pieces (two rooks, two knights and two bishops of each colour), and last the four single pieces, the two kings and the two queens. Swapping two like things changes nothing, which gives the divisors 32 factorial, 8 factorial twice, and 2 factorial six times.")
    x0, w = 42, 18
    y1, y2 = 62, 150
    f.text(330, 22, "a position is a word of 64 letters", "ink", 13.5, bold=True)
    for i in range(32):
        f.rect(x0 + i * w, y1, w - 2, w - 2, "muted", None, 1)
    f.brace(x0, x0 + 32 * w - 2, y1 + w + 4, "32 empty squares:  divide by 32!", "muted", True, 12.5)
    groups = [(8, "path", "8 white pawns: 8!"), (8, "compare", "8 black pawns: 8!")]
    x = x0
    for n, colour, label in groups:
        for i in range(n):
            f.rect(x + i * w, y2, w - 2, w - 2, colour, colour, 1)
        f.brace(x, x + n * w - 2, y2 + w + 4, label, colour, True, 12.5)
        x += n * w
    start = x
    for pair in range(6):
        for i in range(2):
            f.rect(x + i * w, y2, w - 2, w - 2, "active", "active" if pair % 2 == 0 else None, 1.3)
        x += 2 * w
    f.brace(start, x - 2, y2 - 6, "six pairs: 2! each", "active", False, 12.5)
    single = x
    for i in range(4):
        f.rect(x + i * w, y2, w - 2, w - 2, "done", "done", 1)
    f.brace(single, single + 4 * w - 2, y2 + w + 4, "4 single", "done", True, 12.5)
    return f


# ---------------------------------------------------------------- lesson 5.8


@figure("bin-square")
def _():
    f = Fig(660, 262, "A square with side a plus b, cut by one vertical and one horizontal line into four parts: a large square a times a, two rectangles a times b, and a small square b times b. Beside it stands the equation: a plus b, squared, equals a squared plus 2ab plus b squared. The two rectangles are the part that a squared plus b squared leaves out.")
    x0, y0, a, b = 60, 28, 150, 50
    f.rect(x0, y0, a, a, "path", "path", 1.4)
    f.rect(x0 + a, y0, b, a, "compare", "compare", 1.4)
    f.rect(x0, y0 + a, a, b, "compare", "compare", 1.4)
    f.rect(x0 + a, y0 + a, b, b, "active", "active", 1.4)
    f.text(x0 + a / 2, y0 + a / 2, "a²", "ink", 20, bold=True)
    f.text(x0 + a + b / 2, y0 + a / 2, "ab", "ink", 16, bold=True)
    f.text(x0 + a / 2, y0 + a + b / 2, "ab", "ink", 16, bold=True)
    f.text(x0 + a + b / 2, y0 + a + b / 2, "b²", "ink", 15, bold=True)
    f.text(x0 + a / 2, y0 + a + b + 18, "a", "ink", 15)
    f.text(x0 + a + b / 2, y0 + a + b + 18, "b", "ink", 15)
    f.text(x0 - 16, y0 + a / 2, "a", "ink", 15)
    f.text(x0 - 16, y0 + a + b / 2, "b", "ink", 15)
    f.text(470, 86, "(a + b)² = a² + 2ab + b²", "ink", 19, bold=True)
    f.text(470, 132, "the two rectangles are what", "compare", 13.5)
    f.text(470, 151, "a² + b² leaves out", "compare", 13.5)
    return f


def _box(f, x, y, w, h, d, colour):
    """A block seen from the front, a little from above and from the right."""
    dx, dy = d * 0.62, -d * 0.42
    f.poly([(x, y), (x + dx, y + dy), (x + w + dx, y + dy), (x + w, y)], colour, colour, 1.3, closed=True)
    f.poly([(x + w, y), (x + w + dx, y + dy), (x + w + dx, y + h + dy), (x + w, y + h)], colour, colour, 1.3, closed=True)
    f.rect(x, y, w, h, colour, colour, 1.3)


@figure("bin-cube")
def _():
    f = Fig(660, 262, "The parts of a cube with side a plus b, laid out in a row. One large cube with sides a, a, a. Three flat slabs with sides a, a, b, which lie on three faces of the large cube. Three thin rods with sides a, b, b, which lie along three of its edges. One small cube with sides b, b, b, which fills the corner. For the tank with a = 2 and b = 0.2 the parts hold 8, then 3 times 0.8, then 3 times 0.08, then 0.008 cubic metres, which is 10.648 in all.")
    a, b = 84, 14
    y = 78
    _box(f, 36, y, a, a, a, "path")
    f.text(36 + a / 2, y + a / 2, "a³", "ink", 19, bold=True)
    f.text(182, y + a / 2, "+", "ink", 20)
    for i in range(3):
        _box(f, 206 + i * 22, y, b, a, a, "compare")
    f.text(350, y + a / 2, "+", "ink", 20)
    for i in range(3):
        _box(f, 374 + i * 26, y + a - b, b, b, a, "active")
    f.text(512, y + a / 2, "+", "ink", 20)
    _box(f, 548, y + a - b, b, b, b, "done")
    labels = [(92, "1 cube", "a · a · a", "8"), (262, "3 slabs", "a · a · b", "3 · 0.8 = 2.4"), (432, "3 rods", "a · b · b", "3 · 0.08 = 0.24"), (560, "1 corner", "b · b · b", "0.008")]
    for x, name, sides, tank in labels:
        f.text(x, y + a + 26, name, "ink", 13.5, bold=True)
        f.text(x, y + a + 46, sides, "muted", 13)
        f.text(x, y + a + 70, tank, "ink", 13)
    f.text(22, y + a + 70, "tank:", "muted", 12.5, "start")
    f.text(330, 22, "(a + b)³ = a³ + 3a²b + 3ab² + b³", "ink", 17, bold=True)
    return f


@figure("bin-pick")
def _():
    import itertools

    f = Fig(660, 290, "Three brackets, each holding a plus b, are multiplied out by taking one letter from each bracket. The eight ways are sorted by their number of b. No b: aaa. One b: aab, aba, baa. Two b: abb, bab, bba. Three b: bbb. Under the four groups stand the terms they give: a cubed once, a squared b three times, a b squared three times, and b cubed once.")
    f.text(330, 26, "(a + b) · (a + b) · (a + b)", "ink", 19, bold=True)
    f.text(330, 52, "take one letter from each bracket: 2 · 2 · 2 = 8 products", "muted", 13)
    words = ["".join(w) for w in itertools.product("ab", repeat=3)]
    x0, dx, y0, dy = 96, 156, 100, 26
    terms = ["a³", "3 a²b", "3 ab²", "b³"]
    heads = ["no b", "one b", "two b", "three b"]
    for k in range(4):
        col = [w for w in words if w.count("b") == k]
        x = x0 + k * dx
        f.text(x, 80, heads[k], "path", 13, bold=True)
        f.rect(x - 50, 92, 100, 3 * dy + 12, "muted", None, 1, r=8)
        for i, w in enumerate(col):
            for j, ch in enumerate(w):
                f.text(x - 16 + j * 16, y0 + 12 + i * dy, ch, "compare" if ch == "b" else "ink", 16, bold=ch == "b", mono=True)
        f.line(x, 92 + 3 * dy + 18, x, 92 + 3 * dy + 40, "muted", 1.2, arrow=True)
        f.text(x, 92 + 3 * dy + 62, terms[k], "active", 19, bold=True)
        if k < 3:
            f.text(x + dx / 2, 92 + 3 * dy + 62, "+", "ink", 17)
    f.text(330, 272, "the number in front counts the ways to choose the brackets that give b", "ink", 13)
    return f


@figure("bin-pascal")
def _():
    f = Fig(660, 368, "Pascal's triangle, rows 0 to 8. Row 0 is 1. Row 1 is 1, 1. Row 2 is 1, 2, 1. Row 3 is 1, 3, 3, 1. Row 4 is 1, 4, 6, 4, 1. Row 5 is 1, 5, 10, 10, 5, 1. Row 6 is 1, 6, 15, 20, 15, 6, 1. Row 7 is 1, 7, 21, 35, 35, 21, 7, 1. Row 8 is 1, 8, 28, 56, 70, 56, 28, 8, 1. Every number inside is the sum of the two numbers above it: the 15 in row 6 is marked as 5 plus 10 from row 5. To the right of each row stands its sum: 1, 2, 4, 8, 16, 32, 64, 128, 256.")
    cx, y0, dx, dy = 300, 34, 52, 36
    pos = lambda n, k: (cx + (k - n / 2) * dx, y0 + n * dy)
    f.text(48, 12, "row", "muted", 12)
    f.text(606, 12, "sum", "muted", 12)
    for r in range(9):
        f.text(48, y0 + r * dy + 1, "n = " + str(r), "muted", 12.5)
        f.text(606, y0 + r * dy + 1, str(2**r), "path", 13.5, bold=True)
        for k in range(r + 1):
            x, y = pos(r, k)
            mark = (r, k) in [(5, 1), (5, 2), (6, 2)]
            if mark:
                f.circle(x, y, 13, "active", "active", 1.4)
            f.text(x, y + 1, str(math.comb(r, k)), "ink", 15, bold=mark or k in (0, r))
    for k in (1, 2):
        x1, y1 = pos(5, k)
        x2, y2 = pos(6, 2)
        ux, uy = (x2 - x1) / math.hypot(x2 - x1, y2 - y1), (y2 - y1) / math.hypot(x2 - x1, y2 - y1)
        f.line(x1 + 14 * ux, y1 + 14 * uy, x2 - 15 * ux, y2 - 15 * uy, "active", 1.6, arrow=True)
    f.text(330, y0 + 8 * dy + 34, "each number is the sum of the two above it:  5 + 10 = 15", "active", 13.5, bold=True)
    return f


@figure("bin-terms")
def _():
    f = Fig(660, 232, "A bar that shows 1.05 to the power 12, which is about 1.796, as a sum of parts. The first part, of length 1, is the money paid in. The second, of length 0.6, is twelve times 5 percent: one year's interest, twelve times. The third, of length 0.165, is interest on interest, one share for each of the 66 pairs of years. The fourth, of length 0.0275, belongs to the 220 triples of years. The rest is a sliver of 0.0034. Below the bar stand the running totals 1, 1.6, 1.765, 1.7925 and 1.796.")
    x0, y0, u, h = 40, 104, 318, 44
    parts = [(1, "path", "1"), (0.6, "compare", "12 · 0.05"), (0.165, "active", ""), (0.0275, "done", ""), (0.0034, "warn", "")]
    x = x0
    edges = [x0]
    for size, colour, label in parts:
        w = size * u
        f.rect(x, y0, w, h, colour, colour, 1.3)
        if label:
            f.text(x + w / 2, y0 + h / 2 + 1, label, "ink", 13.5, bold=True)
        x += w
        edges.append(x)
    f.text(x0 + u / 2, y0 - 34, "the money paid in", "path", 13)
    f.text(edges[1] + 0.3 * u, y0 - 52, "interest, year by year:", "compare", 13)
    f.text(edges[1] + 0.3 * u, y0 - 34, "12 years, 0.05 each", "compare", 13)
    f.line(edges[1] + 0.3 * u, y0 - 24, edges[1] + 0.3 * u, y0 - 4, "compare", 1.2, arrow=True)
    f.line(x0 + u / 2, y0 - 24, x0 + u / 2, y0 - 4, "path", 1.2, arrow=True)
    mid = (edges[2] + edges[3]) / 2
    f.text(646, y0 - 88, "interest on interest:", "active", 13, "end")
    f.text(646, y0 - 70, "66 pairs of years, 0.05² each", "active", 13, "end")
    f.line(mid, y0 - 60, mid, y0 - 4, "active", 1.2, arrow=True)
    f.text(646, y0 + h + 44, "220 triples of years, 0.05³ each,", "done", 12.5, "end")
    f.text(646, y0 + h + 61, "and a sliver for the rest", "done", 12.5, "end")
    f.line(edges[4] - 4, y0 + h + 30, edges[4] - 4, y0 + h + 4, "done", 1.2, arrow=True)
    for e, total in zip(edges[:3], ["0", "1", "1.6"]):
        f.line(e, y0 + h, e, y0 + h + 8, "muted", 1)
        f.text(e, y0 + h + 22, total, "muted", 12.5)
    f.text(edges[5] + 4, y0 + h / 2 + 1, "1.796", "ink", 13.5, "start", bold=True)
    return f


@figure("bin-shortcut")
def _():
    f = Fig(660, 330, "Three curves for the twelfth power of 1 plus x, with x from 0 to 0.1. The exact curve bends upward and reaches 3.14 at x = 0.1. The straight line 1 plus 12x stays below it and reaches only 2.2. The curve with one more term, 1 plus 12x plus 66 x squared, lies between the two and reaches 2.86. Near x = 0 the three cannot be told apart. At x = 0.05 they read 1.6, 1.765 and 1.796.")
    ax = Axes(f, (70, 24, 420, 262), (0, 0.1), (1, 3.2), grid=(0.02, 0.5), ticks=(0.02, 0.5), xname="x", yname="")
    ax.plot(lambda x: (1 + x) ** 12, "ink", 2.8)
    ax.plot(lambda x: 1 + 12 * x, "path", 2.2, dash=True)
    ax.plot(lambda x: 1 + 12 * x + 66 * x * x, "compare", 2.2, dash=True)
    ax.seg(0.05, 1, 0.05, 1.796, "muted", 1, dash=True)
    ax.dot(0.05, 1.6, "path")
    ax.dot(0.05, 1.765, "compare")
    ax.dot(0.05, 1.796, "ink")
    f.text(506, ax.Y(3.14) + 4, "(1 + x)¹²", "ink", 14, "start", bold=True)
    f.text(506, ax.Y(2.86) + 6, "1 + 12x + 66x²", "compare", 13.5, "start", bold=True)
    f.text(506, ax.Y(2.2) + 4, "1 + 12x", "path", 13.5, "start", bold=True)
    f.text(506, ax.Y(1.45), "at x = 0.05:", "muted", 12.5, "start")
    f.text(506, ax.Y(1.45) + 18, "1.6,  1.765,  1.796", "muted", 12.5, "start")
    return f


def _bars(f, x0, y0, values, top, height, width, colour, title, note):
    f.text(x0 + len(values) * width / 2, y0 - height - 54, title, "ink", 13.5, bold=True)
    f.text(x0 + len(values) * width / 2, y0 - height - 35, note, colour, 12.5)
    f.line(x0 - 6, y0, x0 + len(values) * width + 2, y0, "muted", 1.2)
    for k, v in enumerate(values):
        h = max(v / top * height, 1.5)
        f.rect(x0 + k * width + 5, y0 - h, width - 10, h, colour, colour, 1.3)
        f.text(x0 + k * width + width / 2, y0 - h - 9, f"{v:.3g}" if v >= 0.01 else "", "ink", 11.5)
        f.text(x0 + k * width + width / 2, y0 + 15, str(k), "muted", 12)
    f.text(x0 + len(values) * width / 2, y0 + 34, "term number k", "muted", 12)


@figure("bin-traffic")
def _():
    f = Fig(660, 306, "Two bar charts of the first eight terms of a binomial expansion. Left, 1.05 to the power 12, where n times x is 0.6: the terms are 1, 0.6, 0.165, 0.0275 and then too small to see. They shrink from the start. Right, 1.03 to the power 60, where n times x is 1.8: the terms are 1, 1.8, 1.59, 0.924, 0.395, 0.133, 0.0365 and 0.0085. The second and third terms are larger than the first, and the terms shrink only later.")
    left = [math.comb(12, k) * 0.05**k for k in range(8)]
    right = [math.comb(60, k) * 0.03**k for k in range(8)]
    _bars(f, 40, 252, left, 1.8, 150, 34, "path", "1.05¹²:  n · x = 0.6", "the terms shrink from the start")
    _bars(f, 356, 252, right, 1.8, 150, 34, "warn", "1.03⁶⁰:  n · x = 1.8", "the terms grow before they shrink")
    return f


@figure("bin-heads")
def _():
    f = Fig(660, 290, "A bar chart of row 10 of Pascal's triangle: the number of sequences of ten coin flips with k heads, for k from 0 to 10. The bars have the heights 1, 10, 45, 120, 210, 252, 210, 120, 45, 10 and 1. The chart is symmetric, highest in the middle at 5 heads, and very low at both ends. All bars together are the 1,024 sequences.")
    row = [math.comb(10, k) for k in range(11)]
    x0, y0, w, top = 68, 236, 48, 170
    f.line(x0 - 8, y0, x0 + 11 * w + 4, y0, "muted", 1.2)
    for k, v in enumerate(row):
        h = max(v / 252 * top, 1.5)
        mid = 4 <= k <= 6
        f.rect(x0 + k * w + 6, y0 - h, w - 12, h, "active" if mid else "path", "active" if mid else "path", 1.3)
        f.text(x0 + k * w + w / 2, y0 - h - 9, str(v), "ink", 12.5, bold=mid)
        f.text(x0 + k * w + w / 2, y0 + 16, str(k), "muted", 12.5)
    f.text(x0 + 5.5 * w, y0 + 38, "number of heads k in 10 flips", "muted", 12.5)
    f.text(x0 + 5.5 * w, 22, "sequences of 10 flips with k heads: 1,024 in all", "ink", 13.5, bold=True)
    return f


# ---------------------------------------------------------------- lesson 5.9


@figure("div-volume")
def _():
    f = Fig(660, 330, "The volume of the parcel box in litres against the side s of its square end, from 0 to 75 centimetres. The curve rises from 0 to a peak of 250 litres at s = 50 and falls back to 0 at s = 75. A level line at 216 litres crosses the curve twice: at s = 38.4, on the way up, and at s = 60, on the way down. The second crossing is the cube. The first is a slimmer box that holds the same.")
    ax = Axes(f, (72, 26, 540, 252), (0, 80), (0, 260), grid=(10, 50), ticks=(10, 50), xname="s", yname="")
    ax.plot(lambda s: s * s * (300 - 4 * s) / 1000, "path", 2.8, domain=(0, 75))
    ax.seg(0, 216, 75, 216, "compare", 1.6, dash=True)
    s1 = (15 + 3825**0.5) / 2
    ax.seg(s1, 0, s1, 216, "muted", 1, dash=True)
    ax.seg(60, 0, 60, 216, "muted", 1, dash=True)
    ax.dot(s1, 216, "active", "s = 38.4", dx=-10, dy=-12, anchor="end")
    ax.dot(60, 216, "active", "s = 60, the cube", dx=10, dy=-10)
    ax.dot(50, 250, "path", "the largest box: 250 litres", dx=0, dy=-12, anchor="middle")
    f.text(ax.X(3), ax.Y(216) - 8, "216 litres", "compare", 13, "start", bold=True)
    f.text(34, 20, "litres", "muted", 12.5)
    f.text(ax.X(80), ax.Y(0) + 34, "side of the square end, in cm", "muted", 12.5, "end")
    return f


def _tab(f, x, y, items, colour="ink", bold=False, size=14.5):
    """One row of a division: (column, text) pairs, each right-aligned at its column."""
    for col, s in items:
        f.text(x + col, y, s, colour, size, "end", bold=bold, mono=True)


@figure("div-long")
def _():
    f = Fig(660, 360, "The long division of s cubed minus 75 s squared plus 0 s plus 54,000 by s minus 60, in three rounds. Round one: s cubed divided by s is s squared; s squared times the divisor is s cubed minus 60 s squared; subtracting leaves minus 15 s squared plus 0 s. Round two: minus 15 s squared divided by s is minus 15 s; times the divisor it is minus 15 s squared plus 900 s; subtracting leaves minus 900 s plus 54,000. Round three: minus 900 s divided by s is minus 900; times the divisor it is minus 900 s plus 54,000; subtracting leaves 0. The quotient is s squared minus 15 s minus 900 and the remainder is 0.")
    x0, dy = 96, 27
    c1, c2, c3, c4 = 60, 150, 240, 350
    y = 40
    _tab(f, x0, y, [(c2, "s²"), (c3, "− 15s"), (c4, "− 900")], "active", True)
    f.text(x0 + c4 + 24, y, "the quotient", "active", 12.5, "start")
    f.line(x0 - 6, y + 12, x0 + c4 + 8, y + 12, "ink", 1.4)
    f.line(x0 - 6, y + 12, x0 - 6, y + 40, "ink", 1.4)
    y += dy + 6
    f.text(x0 - 18, y, "s − 60", "ink", 14.5, "end", mono=True)
    _tab(f, x0, y, [(c1, "s³"), (c2, "− 75s²"), (c3, "+ 0s"), (c4, "+ 54,000")])
    rounds = [
        ("path", [(c1, "s³"), (c2, "− 60s²")], "s² · (s − 60)", [(c2, "− 15s²"), (c3, "+ 0s")], c1 - 34, c2),
        ("compare", [(c2, "− 15s²"), (c3, "+ 900s")], "− 15s · (s − 60)", [(c3, "− 900s"), (c4, "+ 54,000")], c2 - 60, c3),
        ("done", [(c3, "− 900s"), (c4, "+ 54,000")], "− 900 · (s − 60)", [(c4, "0")], c3 - 60, c4),
    ]
    for colour, sub, note, left, la, lb in rounds:
        y += dy
        _tab(f, x0, y, sub, colour)
        f.text(x0 + c4 + 24, y, "subtract " + note, colour, 12.5, "start")
        f.line(x0 + la, y + 9, x0 + lb + 6, y + 9, colour, 1.3)
        y += dy
        _tab(f, x0, y, left, "ink", bold=left == [(c4, "0")])
    f.text(x0 + c4 + 24, y, "the remainder", "ink", 12.5, "start", bold=True)
    f.text(x0 + 200, y + 44, "each round: divide the leading terms, multiply back, subtract", "muted", 13)
    return f


@figure("div-scheme")
def _():
    f = Fig(660, 276, "The short scheme for dividing s cubed minus 75 s squared plus 0 s plus 54,000 by s minus 60. Top row: the number 60, then the coefficients 1, minus 75, 0 and 54,000. Bottom row: bring down the 1. Multiply it by 60 and write 60 under minus 75; add to get minus 15. Multiply by 60 and write minus 900 under 0; add to get minus 900. Multiply by 60 and write minus 54,000 under 54,000; add to get 0. The bottom row 1, minus 15, minus 900 holds the coefficients of the quotient, and its last entry, 0, is the remainder, which is the value of the polynomial at 60.")
    xs = [210, 320, 430, 550]
    top = ["1", "− 75", "0", "54,000"]
    mid = ["", "60", "− 900", "− 54,000"]
    bot = ["1", "− 15", "− 900", "0"]
    y1, y2, y3 = 62, 112, 176
    f.text(120, y1 + 5, "60", "compare", 17, "end", bold=True, mono=True)
    f.line(140, y1 - 22, 140, y2 + 22, "ink", 1.4)
    f.line(140, y2 + 22, 600, y2 + 22, "ink", 1.4)
    for i, x in enumerate(xs):
        f.text(x, y1 + 5, top[i], "ink", 16, "end", mono=True)
        if mid[i]:
            f.text(x, y2 + 5, mid[i], "compare", 16, "end", mono=True)
        last = i == len(xs) - 1
        if last:
            f.rect(x - 44, y3 - 17, 56, 32, "active", "active", 1.3, r=6)
        f.text(x, y3 + 5, bot[i], "ink", 16, "end", bold=True, mono=True)
        if i < len(xs) - 1:
            f.line(x + 8, y3 - 8, xs[i + 1] - 62, y2 + 12, "compare", 1.3, arrow=True)
            f.text((x + xs[i + 1]) / 2 - 10, (y3 + y2) / 2 + 12, "· 60", "compare", 12, "start")
    f.line(xs[0] - 6, y1 + 16, xs[0] - 6, y3 - 18, "muted", 1.2, arrow=True)
    f.text(42, y1 + 5, "c =", "muted", 13, "start")
    f.text(612, y1 + 5, "f", "muted", 13, "start")
    f.text(612, y2 + 5, "add", "muted", 13, "start")
    f.brace(xs[0] - 24, xs[2] + 8, y3 + 22, "the quotient: s² − 15s − 900", "path")
    f.brace(xs[3] - 46, xs[3] + 14, y3 + 22, "the remainder: f(60)", "active")
    return f


@figure("div-candidates")
def _():
    f = Fig(660, 330, "The graph of 2 x cubed minus 3 x squared minus 11 x plus 6 for x from minus 3.5 to 4. On the x-axis the candidates for a rational zero are marked: minus 3, minus 2, minus 3 halves, minus 1, minus 1 half, 1 half, 1, 3 halves, 2 and 3. The curve crosses the axis at three of them, minus 2, one half and 3, which are drawn as filled dots. At the other candidates the curve is above or below the axis, and they are drawn hollow. The candidates 6 and minus 6 lie outside the picture.")
    ax = Axes(f, (60, 24, 560, 262), (-3.5, 4), (-30, 30), grid=(1, 10), ticks=(1, 10), xname="x", yname="")
    fn = lambda x: 2 * x**3 - 3 * x**2 - 11 * x + 6
    ax.plot(fn, "path", 2.6)
    for c in (-3, -1.5, -1, -0.5, 1, 1.5, 2):
        ax.dot(c, 0, "muted", hollow=True)
    ax.dot(-2, 0, "active", "− 2", dx=-8, dy=-12, anchor="end")
    ax.dot(0.5, 0, "active", "½", dx=8, dy=-12)
    ax.dot(3, 0, "active", "3", dx=-10, dy=-12, anchor="end")
    f.text(ax.X(-3.3), ax.Y(26), "hollow: a candidate that is not a zero", "muted", 12.5, "start")
    f.text(ax.X(-3.3), ax.Y(21), "filled: a candidate that is a zero", "active", 12.5, "start", bold=True)
    return f


def _flow(f, x, y, w, h, lines, colour="ink", fill=None):
    f.rect(x, y, w, h, colour, fill, 1.4, r=9)
    y0 = y + h / 2 - (len(lines) - 1) * 8.5 + 4.5
    for i, s in enumerate(lines):
        f.text(x + w / 2, y0 + i * 17, s, "ink", 13, bold=i == 0)


@figure("div-method")
def _():
    f = Fig(660, 356, "A flow chart of the method for the zeros of a polynomial with whole-number coefficients. Box one: list the candidates p over q, where p divides the constant term and q divides the leading coefficient. Box two: test a candidate c with the short scheme. If the remainder is not 0, try the next candidate. If the remainder is 0, c is a zero: go on with the quotient, whose degree is one lower, and test the same c again. When the quotient has degree 2, finish with the quadratic formula. If no candidate works, there is no rational zero: look for a change of sign and close in on the zero.")
    _flow(f, 30, 20, 260, 62, ["1  List the candidates", "p ∕ q: p divides the constant term,", "q divides the leading coefficient"], "path", "path")
    _flow(f, 30, 126, 260, 50, ["2  Test a candidate c", "with the short scheme"], "path", "path")
    _flow(f, 30, 222, 260, 62, ["3  Remainder 0: c is a zero", "go on with the quotient,", "and test the same c again"], "active", "active")
    _flow(f, 380, 222, 250, 62, ["4  Quotient of degree 2", "finish with the", "quadratic formula"], "done", "done")
    _flow(f, 380, 120, 250, 62, ["No candidate works", "no rational zero: find a change", "of sign and close in"], "warn", "warn")
    f.line(160, 82, 160, 124, "ink", 1.4, arrow=True)
    f.line(160, 176, 160, 220, "ink", 1.4, arrow=True)
    f.text(168, 203, "remainder 0", "active", 12.5, "start", bold=True)
    f.line(290, 151, 378, 151, "ink", 1.4, arrow=True)
    f.text(334, 142, "all fail", "warn", 12.5, bold=True)
    f.line(290, 253, 378, 253, "ink", 1.4, arrow=True)
    f.poly([(30, 253), (12, 253), (12, 151), (28, 151)], "ink", None, 1.4)
    f.head(12, 151, 28, 151, "ink")
    f.text(334, 244, "degree 2", "done", 12.5, bold=True)
    f.text(30, 308, "while the degree is above 2: back to step 2", "muted", 12.5, "start")
    f.text(330, 340, "every zero that is found lowers the degree by one", "ink", 13)
    return f


@figure("div-bisect")
def _():
    f = Fig(660, 342, "Closing in on a zero of s cubed minus 75 s squared plus 50,000 between 35 and 36 by halving. Six rows show the stretch that still holds the zero. At the start: 35 to 36, where the polynomial is plus 1000 on the left and minus 544 on the right. The middle 35.5 gives plus 220, so the zero is in the right half. After step 1: 35.5 to 36; the middle 35.75 gives minus 164, so the zero is in the left half. After step 2: 35.5 to 35.75; the middle 35.625 gives plus 28. After step 3: 35.625 to 35.75; the middle 35.6875 gives minus 68. After step 4: 35.625 to 35.6875; the middle 35.65625 gives minus 20. After step 5: 35.625 to 35.65625. The stretch halves with every step, and the zero is near 35.64.")
    x0, x1, y0, dy = 150, 600, 62, 42
    X = lambda v: x0 + (v - 35) * (x1 - x0)
    rows = [(35, 36, "+ 1000", "− 544"), (35.5, 36, "+ 220", "− 544"), (35.5, 35.75, "+ 220", "− 164"), (35.625, 35.75, "+ 28", "− 164"), (35.625, 35.6875, "+ 28", "− 68"), (35.625, 35.65625, "+ 28", "− 20")]
    last = len(rows) - 1
    for v in (35, 35.25, 35.5, 35.75, 36):
        f.line(X(v), y0 - 26, X(v), y0 + last * dy + 20, "muted", 0.8, dash=True)
        f.text(X(v), y0 - 34, show(v), "muted", 12.5)
    for i, (a, b, fa, fb) in enumerate(rows):
        y = y0 + i * dy
        f.text(28, y + 5, "start" if i == 0 else "after step " + str(i), "muted", 12.5, "start")
        f.rect(X(a), y - 9, X(b) - X(a), 18, "path", "path", 1.4, r=4)
        f.text(X(a) - 6, y + 5, fa, "done", 12, "end", bold=True)
        f.text(X(b) + 6, y + 5, fb, "warn", 12, "start", bold=True)
        if i < last:
            m = (a + b) / 2
            f.line(X(m), y - 9, X(m), y + 9, "ink", 1.6)
    zero = 35.64296
    f.line(X(zero), y0 - 14, X(zero), y0 + last * dy + 14, "active", 1.6)
    f.text(X(zero), y0 + last * dy + 38, "the zero, 35.64…", "active", 13, bold=True)
    f.text(28, y0 - 34, "s in cm", "muted", 12.5, "start")
    return f


def _mod2(bits, div):
    """The rows of a long division with bits: [(offset, row bits)], and the remainder."""
    b, rows = list(bits), []
    for i in range(len(b) - len(div) + 1):
        if b[i]:
            rows.append((i, list(div)))
            for j, d in enumerate(div):
                b[i + j] ^= d
            last = len(b) - len(div)
            nxt = next((p for p in range(i + 1, last + 1) if b[p]), None)
            rows.append((i + 1, b[i + 1 : nxt + len(div)] if nxt is not None else b[last + 1 :]))
    return rows, b[-(len(div) - 1) :]


@figure("div-crc")
def _():
    f = Fig(660, 520, "A long division with bits. The dividend is 100010010100000, the message 1000100101 with five zeros appended, and the divisor is 110101. In each step the divisor is written under the leading 1 of what is left, and the two rows are added bit by bit without carry: equal bits give 0, different bits give 1. There are seven such steps. What is left at the end is 00011, the remainder: these five bits are the check bits. The quotient is not written down, because it is not needed.")
    dividend = [1, 0, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0]
    divisor = [1, 1, 0, 1, 0, 1]
    rows, _rem = _mod2(dividend, divisor)
    x0, dx, y, dy = 188, 26, 66, 26
    f.text(x0 - 32, y, "110101", "compare", 15, "end", bold=True, mono=True)
    f.line(x0 - 20, y - 20, x0 - 20, y + 8, "ink", 1.4)
    f.line(x0 - 20, y - 20, x0 + 15 * dx - 8, y - 20, "ink", 1.4)
    for i, v in enumerate(dividend):
        f.text(x0 + i * dx, y, str(v), "muted" if i >= 10 else "ink", 15, bold=True, mono=True)
    f.brace(x0 - 8, x0 + 9 * dx + 8, y - 30, "the message", "ink", below=False)
    f.brace(x0 + 10 * dx - 8, x0 + 14 * dx + 8, y - 30, "five zeros", "muted", below=False)
    f.text(x0 - 32, y + 22, "the divisor", "compare", 12, "end")
    step = 0
    for k, (off, bits) in enumerate(rows):
        y += dy if k % 2 == 0 else dy - 4
        is_div = k % 2 == 0
        if is_div:
            step += 1
        for j, v in enumerate(bits):
            f.text(x0 + (off + j) * dx, y, str(v), "compare" if is_div else "ink", 15, mono=True, bold=not is_div and k == len(rows) - 1)
        if is_div:
            f.line(x0 + off * dx - 10, y + 7, x0 + (off + len(bits) - 1) * dx + 10, y + 7, "compare", 1.1)
            f.text(x0 + 15 * dx + 14, y, "step " + str(step), "muted", 12, "start")
    f.rect(x0 + 10 * dx - 12, y - 17, 5 * dx - 2, 25, "active", None, 1.6, r=6)
    f.text(x0 + 12 * dx, y + 30, "the remainder: the five check bits", "active", 12.5, bold=True)
    f.text(24, 150, "add without carry:", "muted", 12.5, "start")
    f.text(24, 168, "1 + 1 = 0", "muted", 12.5, "start")
    return f


@figure("div-double")
def _():
    f = Fig(660, 300, "Two parabolas close to x = 1, for x from 0.97 to 1.03. The first, x squared minus 2 x plus 1, touches the x-axis at x = 1, a double zero. The second, x squared minus 2 x plus 0.9999, is the same curve moved down by 0.0001. It crosses the axis at 0.99 and at 1.01. A shift of one ten-thousandth in the constant term has moved the zeros by one hundredth, a hundred times as far.")
    fmt = lambda v: "0" if abs(v) < 1e-12 else f"{v:.4f}".rstrip("0").rstrip(".")
    ax = Axes(f, (86, 24, 520, 232), (0.97, 1.03), (-0.0002, 0.0009), grid=(0.01, 0.0002), ticks=(0.01, 0.0002), xname="x", yname="", fmt=fmt)
    ax.plot(lambda x: (x - 1) ** 2, "path", 2.6)
    ax.plot(lambda x: (x - 1) ** 2 - 0.0001, "compare", 2.6)
    ax.dot(1, 0, "path")
    ax.dot(0.99, 0, "compare")
    ax.dot(1.01, 0, "compare")
    f.text(ax.X(1), ax.Y(0.00078), "x² − 2x + 1: one double zero at 1", "path", 13, bold=True)
    f.text(ax.X(1), ax.Y(0.00064), "x² − 2x + 0.9999: zeros at 0.99 and 1.01", "compare", 13, bold=True)
    return f


# ---------------------------------------------------------------- lesson 5.10


@figure("ineq-label")
def _():
    f = Fig(660, 330, "A rectangle whose sides stand for the voltage and the current, not drawn to scale. The main part is 230 volts wide and 6.5 amperes high: its area is the power, 1495 watts. A narrow strip on the right is 2 volts wide: the error of the voltage adds 6.5 times 2, which is 13 watts. A narrow strip on top is 0.1 amperes high: the error of the current adds 230 times 0.1, which is 23 watts. The small corner where the strips meet is 2 times 0.1, which is 0.2 watts. Together the three extra pieces are 36.2 watts.")
    x0, y0, w, h, dw, dh = 110, 250, 330, 150, 70, 46
    f.rect(x0, y0 - h, w, h, "path", "path", 1.6)
    f.rect(x0 + w, y0 - h, dw, h, "compare", "compare", 1.6)
    f.rect(x0, y0 - h - dh, w, dh, "active", "active", 1.6)
    f.rect(x0 + w, y0 - h - dh, dw, dh, "done", "done", 1.6)
    f.text(x0 + w / 2, y0 - h / 2 - 6, "U · I", "path", 15, bold=True)
    f.text(x0 + w / 2, y0 - h / 2 + 16, "230 · 6.5 = 1495 W", "path", 14)
    f.text(x0 + w / 2, y0 - h - dh / 2 + 5, "U · ΔI = 230 · 0.1 = 23 W", "active", 13.5, bold=True)
    f.text(x0 + w + dw / 2, y0 - h / 2 - 6, "I · ΔU", "compare", 13.5, bold=True)
    f.text(x0 + w + dw / 2, y0 - h / 2 + 14, "13 W", "compare", 13.5, bold=True)
    f.text(x0 + w + dw + 10, y0 - h - dh / 2 + 5, "ΔU · ΔI = 0.2 W", "done", 13, "start", bold=True)
    f.brace(x0, x0 + w, y0 + 8, "U = 230 V", "ink")
    f.brace(x0 + w, x0 + w + dw, y0 + 8, "ΔU = 2 V", "compare")
    f.text(x0 - 12, y0 - h / 2 + 5, "I = 6.5 A", "ink", 13, "end")
    f.text(x0 - 12, y0 - h - dh / 2 + 5, "ΔI = 0.1 A", "active", 13, "end")
    f.text(330, 318, "the three extra pieces: 23 + 13 + 0.2 = 36.2 W (not drawn to scale)", "muted", 12.5)
    return f


@figure("ineq-step")
def _():
    f = Fig(660, 250, "A number line from 0 to 10. You stand at a = 5 and take a step of length 3, the size of b, without knowing its direction. A step to the right ends at 8, which is 5 plus 3. A step to the left ends at 2, which is 5 minus 3. So the sum a + b is at most the sum of the two sizes, 8, and at least their difference, 2.")
    X = f.number_line(70, 150, 520, 0, 10, 1)
    f.dot(X(5), 150, "path", 6)
    f.text(X(5), 196, "you stand at a = 5", "path", 13, bold=True)
    f.line(X(5) + 6, 122, X(8) - 4, 122, "done", 2.4, arrow=True)
    f.text(X(6.5), 110, "b = +3", "done", 13, bold=True)
    f.line(X(5) - 6, 96, X(2) + 4, 96, "compare", 2.4, arrow=True)
    f.text(X(3.5), 84, "b = −3", "compare", 13, bold=True)
    f.hollow(X(8), 150, "done", 6)
    f.hollow(X(2), 150, "compare", 6)
    f.text(X(8), 60, "a + b = 8", "done", 13, bold=True)
    f.text(X(8), 44, "the sizes add", "done", 12.5)
    f.text(X(2), 60, "a + b = 2", "compare", 13, bold=True)
    f.text(X(2), 44, "the sizes cancel in part", "compare", 12.5)
    f.brace(X(2), X(8), 212, "every other step of size 3 or less ends in here", "muted")
    return f


@figure("ineq-semicircle")
def _():
    f = Fig(660, 330, "A half circle over a line of length 13, which is split into a part a = 9 and a part b = 4. The radius of the half circle is 6.5, half of 13: the arithmetic mean of 9 and 4. From the point where the two parts meet, a vertical line goes up to the half circle. Its length is 6, the square root of 9 times 4: the geometric mean. The vertical line can never be longer than the radius, and it is as long as the radius only when the two parts are equal.")
    u, x0, y0 = 38, 83, 280
    cx, r = x0 + 6.5 * u, 6.5 * u
    f.arc(cx, y0, r, 0, 180, "ink", 1.8)
    f.line(x0, y0, x0 + 13 * u, y0, "ink", 1.8)
    xj = x0 + 9 * u
    f.line(xj, y0, xj, y0 - 6 * u, "compare", 2.6)
    f.line(cx, y0, cx, y0 - r, "path", 2.6)
    f.line(cx, y0, xj, y0 - 6 * u, "muted", 1.2, dash=True)
    f.dot(cx, y0, "ink", 3.5)
    f.text(cx - 10, y0 - r / 2, "radius", "path", 13, "end", bold=True)
    f.text(cx - 10, y0 - r / 2 + 18, "(a + b)/2 = 6.5", "path", 13, "end", bold=True)
    f.text(xj + 10, y0 - 3 * u - 8, "height", "compare", 13, "start", bold=True)
    f.text(xj + 10, y0 - 3 * u + 10, "√(a·b) = 6", "compare", 13, "start", bold=True)
    f.brace(x0, xj, y0 + 8, "a = 9", "ink")
    f.brace(xj, x0 + 13 * u, y0 + 8, "b = 4", "ink")
    f.text(xj - 44, y0 - 3.4 * u, "also a radius", "muted", 12)
    return f


@figure("ineq-tank")
def _():
    f = Fig(660, 320, "The area of steel plate for an open tank of 32 cubic metres with a square base, against the side x of the base from 2 to 8 metres. The curve falls to its lowest point, 48 square metres at x = 4, and rises again. A level line at 48 touches the curve at that one point. At x = 3 the area is 51.7 and at x = 6 it is 57.3 square metres.")
    ax = Axes(f, (76, 26, 530, 240), (2, 8), (40, 70), grid=(1, 5), ticks=(1, 5), xname="x", yname="")
    area = lambda x: x * x + 128 / x
    ax.plot(area, "path", 2.8, domain=(2.02, 7.6))
    ax.seg(2, 48, 8, 48, "compare", 1.6, dash=True)
    ax.dot(4, 48, "active", "x = 4: 48 m², the three parts are equal", dx=0, dy=22, anchor="middle")
    ax.dot(3, area(3), "path", "51.7", dx=8, dy=-8)
    ax.dot(6, area(6), "path", "57.3", dx=-10, dy=-8, anchor="end")
    f.text(ax.X(7.9), ax.Y(48) - 8, "the bound: 48", "compare", 13, "end", bold=True)
    f.text(ax.X(2) + 12, 22, "steel plate, in m²", "muted", 12.5, "start")
    f.text(ax.X(8), ax.Y(40) + 34, "side of the base, in m", "muted", 12.5, "end")
    return f


@figure("ineq-order")
def _():
    f = Fig(660, 350, "The yearly cost of ordering against the order size q, from 50 to 500 units. A falling curve is the cost of placing the orders, 120,000 divided by q. A rising straight line is the cost of storage, 3 q. Their sum is a curve with its lowest point at q = 200, where the two parts are equal, 600 dollars each, and the total is 1200 dollars. Order sizes below 300 are shaded: the supplier does not accept them. The lowest allowed point is at q = 300 with 1300 dollars.")
    ax = Axes(f, (80, 26, 520, 262), (0, 500), (0, 2000), grid=(100, 500), ticks=(100, 500), xname="q", yname="")
    ax.area([(0, 0), (300, 0), (300, 2000), (0, 2000)], "warn")
    ax.plot(lambda q: 120000 / q, "compare", 1.8, domain=(60, 500), dash=True)
    ax.plot(lambda q: 3 * q, "done", 1.8, domain=(0, 500), dash=True)
    ax.plot(lambda q: 120000 / q + 3 * q, "path", 2.8, domain=(66, 500))
    ax.seg(200, 0, 200, 1200, "muted", 1, dash=True)
    ax.dot(200, 600, "muted")
    ax.dot(200, 1200, "active", "q = 200: 1200", dx=0, dy=24, anchor="middle")
    ax.dot(300, 1300, "path", "q = 300: 1300", dx=4, dy=-16, anchor="middle")
    f.text(ax.X(200), ax.Y(1860), "minimum order 300: not allowed", "warn", 13, bold=True)
    f.text(ax.X(495), ax.Y(120000 / 495) + 22, "placing orders: 120,000/q", "compare", 12.5, "end")
    f.text(ax.X(470), ax.Y(1410) + 36, "storage: 3q", "done", 12.5, "end")
    f.text(ax.X(495), ax.Y(1727) - 12, "total", "path", 13, "end", bold=True)
    f.text(ax.X(0) + 12, 20, "dollars a year", "muted", 12.5, "start")
    f.text(ax.X(500), ax.Y(0) + 34, "units in one order", "muted", 12.5, "end")
    return f


@figure("ineq-circle")
def _():
    f = Fig(660, 400, "A circle of radius 5 round the origin, and three parallel lines 3x + 4y = c. The line for c = 15 cuts the circle in two points. The line for c = 25 touches the circle in the single point (3, 4). The line for c = 35 misses the circle. So on the circle the largest value of 3x + 4y is 25, and it is taken where the point (x, y) is proportional to (3, 4).")
    ax = Axes(f, (150, 20, 360, 340), (-9, 9), (-8, 9), grid=3, ticks=3, xname="x", yname="y")
    u = ax.X(1) - ax.X(0)
    f.circle(ax.X(0), ax.Y(0), 5 * u, "path", None, 2.6)
    for c, colour, width in ((15, "muted", 1.6), (25, "active", 2.6), (35, "compare", 1.6)):
        xa, xb = (c - 4 * 7.9) / 3, min(8.6, (c + 4 * 7.2) / 3)
        ax.seg(xa, 7.9, xb, (c - 3 * xb) / 4, colour, width, dash=(c == 35))
        right = c == 35
        f.text(ax.X(xa) + (16 if right else -8), ax.Y(7.9) - (8 if right else -4), "c = " + str(c), colour, 13, "middle" if right else "end", bold=(c == 25))
    ax.seg(0, 0, 3, 4, "done", 2, arrow=True)
    ax.dot(3, 4, "active", "(3, 4)", dx=10, dy=-10)
    f.text(ax.X(-5.6), ax.Y(-6.6), "x² + y² = 25", "path", 13, bold=True)
    f.text(ax.X(8.8), ax.Y(-7.2), "the lines 3x + 4y = c", "muted", 12.5, "end")
    return f


@figure("ineq-plane")
def _():
    f = Fig(660, 300, "Three points in the plane: P at (1, 2), Q at (9, 8) and R at (12, 4). The way from P to Q is 10 long and the way from Q to R is 5 long. The direct way from P to R is 11.2 long. The direct way is shorter than the way through Q: 11.2 is less than 10 plus 5.")
    ax = Axes(f, (70, 20, 520, 240), (0, 13), (0, 10), grid=1, ticks=(1, 2), xname="x", yname="y")
    P, Q, R = (1, 2), (9, 8), (12, 4)
    ax.seg(*P, *Q, "path", 2.6)
    ax.seg(*Q, *R, "path", 2.6)
    ax.seg(*P, *R, "compare", 2.6)
    ax.dot(*P, "ink", "P", dx=-10, dy=16, anchor="end")
    ax.dot(*Q, "ink", "Q", dx=0, dy=-12, anchor="middle")
    ax.dot(*R, "ink", "R", dx=10, dy=14)
    f.text(ax.X(4.4), ax.Y(5.6), "10", "path", 14, bold=True)
    f.text(ax.X(11.1), ax.Y(6.4), "5", "path", 14, bold=True)
    f.text(ax.X(7), ax.Y(2.3), "11.2, the direct way", "compare", 14, bold=True)
    return f


@figure("ineq-kmeans")
def _():
    f = Fig(660, 360, "Lemma 1 as a picture. A point x is assigned to the centre c and is 5 away from it. A second centre, c prime, is 12 away from c. Half of 12 is 6, and a circle of radius 6 round c is drawn. The point x lies inside it, so c prime is at least 12 minus 5, which is 7, away from x: farther than c, and its distance need not be worked out. A third centre, c double prime, is 9 away from c. The circle of half that distance, 4.5, does not contain x, so nothing can be said and the distance must be worked out.")
    u, cx, cy = 24, 250, 190
    c2, c3, x = (cx + 12 * u, cy), (cx - 5.4 * u, cy - 7.2 * u), (cx + 3 * u, cy + 4 * u)
    f.circle(cx, cy, 6 * u, "done", "done", 1.4, dash=True)
    f.circle(cx, cy, 4.5 * u, "compare", None, 1.4, dash=True)
    f.line(cx, cy, c2[0], c2[1], "muted", 1.2)
    f.line(cx, cy, c3[0], c3[1], "muted", 1.2)
    f.line(cx, cy, x[0], x[1], "path", 2.4)
    f.line(x[0], x[1], c2[0], c2[1], "done", 1.6, dash=True)
    f.dot(cx, cy, "ink", 5)
    f.dot(c2[0], c2[1], "ink", 5)
    f.dot(c3[0], c3[1], "ink", 5)
    f.dot(x[0], x[1], "path", 5.5)
    f.text(cx - 10, cy - 10, "c", "ink", 15, "end", bold=True)
    f.text(c2[0] + 10, c2[1] - 10, "c′", "ink", 15, "start", bold=True)
    f.text(c3[0] - 10, c3[1] - 8, "c″", "ink", 15, "end", bold=True)
    f.text(x[0] - 14, x[1] + 6, "x", "path", 15, bold=True)
    f.text(cx + 1.0 * u, cy + 2.6 * u, "5", "path", 14, bold=True)
    f.text(cx + 7.6 * u, cy - 8, "12", "muted", 13)
    f.text(cx - 3.0 * u, cy - 2.6 * u, "9", "muted", 13)
    f.text(cx + 8.6 * u, cy + 3.5 * u, "at least 12 − 5 = 7", "done", 13, bold=True)
    f.text(cx + 3.6 * u, cy - 6.4 * u, "radius 6: half of 12", "done", 12.5, "start")
    f.text(cx - 4.6 * u, cy + 4.6 * u, "radius 4.5: half of 9", "compare", 12.5, "end")
    return f


# ----- lesson 5.11: partial fractions -----


def _runs(ax, fn, lo, hi, ymin, ymax, colour, width, dash=False, samples=1600):
    """Plot fn on the stretches of lo..hi where its value stays inside ymin..ymax."""
    start, last = None, None
    for k in range(samples + 1):
        x = lo + (hi - lo) * k / samples
        try:
            y = fn(x)
            ok = ymin <= y <= ymax
        except ZeroDivisionError:
            ok = False
        if ok and start is None:
            start = x
        if not ok and start is not None:
            if last > start:
                ax.plot(fn, colour, width, domain=(start, last), dash=dash, samples=200)
            start = None
        if ok:
            last = x
    if start is not None and last > start:
        ax.plot(fn, colour, width, domain=(start, last), dash=dash, samples=200)


@figure("pf-lift")
def _():
    f = Fig(660, 330, "The weight of one kilogram against the height above the ground, from 0 to 400 kilometres. The curve falls from 9.81 newtons at the ground to 8.69 newtons at 400 kilometres. The climb is cut into four steps of 100 kilometres. On each step an upper level line stands at the weight at the start of the step and a lower level line at the weight at the end of the step. The true curve runs between the two staircases. The weights at 0, 100, 200, 300 and 400 kilometres are 9.81, 9.51, 9.22, 8.95 and 8.69 newtons.")
    ax = Axes(f, (76, 30, 530, 236), (0, 400), (8.4, 10), grid=(100, 0.2), ticks=(100, 0.2), xname="", yname="")
    weight = lambda h: 9.81 * (6371 / (6371 + h)) ** 2
    for k in range(4):
        a, b = 100 * k, 100 * (k + 1)
        ax.area([(a, weight(b)), (b, weight(b)), (b, weight(a)), (a, weight(a))], "compare")
        ax.seg(a, weight(a), b, weight(a), "compare", 2.2)
        ax.seg(a, weight(b), b, weight(b), "done", 2.2)
    ax.plot(weight, "path", 2.8, domain=(0, 400))
    for k in range(5):
        ax.dot(100 * k, weight(100 * k), "path", show(round(weight(100 * k), 2)), dx=6, dy=-10 if k < 4 else 18)
    f.text(ax.X(395), ax.Y(9.86), "upper bound: the weight at the start of each step", "compare", 12.5, "end", bold=True)
    f.text(ax.X(8), ax.Y(8.52), "lower bound: the weight at the end of each step", "done", 12.5, "start", bold=True)
    f.text(ax.X(0) + 10, 22, "weight of 1 kg, in newtons (the axis starts at 8.4)", "muted", 12.5, "start")
    f.text(ax.X(400), ax.Y(8.4) + 34, "height above the ground, in km", "muted", 12.5, "end")
    return f


@figure("pf-pieces")
def _():
    f = Fig(660, 400, "The graph of f(x) = (5x − 4) divided by (x − 2)(x + 1), with its two pieces drawn as dashed curves: 2 over (x − 2), which blows up at x = 2, and 3 over (x + 1), which blows up at x = −1. Near x = 2 the graph of f runs alongside the first piece, shifted by about 1. Near x = −1 it runs alongside the second piece. Far out on both sides all three curves come close to the x-axis.")
    ax = Axes(f, (60, 24, 560, 330), (-5, 7), (-8, 8), grid=(1, 2), ticks=(1, 2), xname="x", yname="")
    whole = lambda x: (5 * x - 4) / ((x - 2) * (x + 1))
    ax.seg(-1, -8, -1, 8, "muted", 1.2, dash=True)
    ax.seg(2, -8, 2, 8, "muted", 1.2, dash=True)
    _runs(ax, lambda x: 2 / (x - 2), -5, 7, -8, 8, "compare", 1.8, dash=True)
    _runs(ax, lambda x: 3 / (x + 1), -5, 7, -8, 8, "done", 1.8, dash=True)
    _runs(ax, whole, -5, 7, -8, 8, "path", 2.8)
    f.text(ax.X(2) + 34, ax.Y(7.2), "pole at 2", "muted", 12.5, "start")
    f.text(ax.X(-1) - 8, ax.Y(7.2), "pole at −1", "muted", 12.5, "end")
    f.text(ax.X(4.2), ax.Y(3.4), "f", "path", 16, bold=True)
    f.text(ax.X(6.9), ax.Y(-2.6), "piece 2 ∕ (x − 2)", "compare", 13, "end", bold=True)
    f.text(ax.X(-4.9), ax.Y(2.6), "piece 3 ∕ (x + 1)", "done", 13, "start", bold=True)
    return f


@figure("pf-improper")
def _():
    f = Fig(660, 400, "The graph of f(x) = (x cubed + 2) divided by (x squared − 1). It has poles at x = −1 and x = 1. Far out on both sides the curve runs along the dashed straight line y = x, which is the polynomial part found by division. The two simple pieces only matter near the poles.")
    ax = Axes(f, (60, 24, 560, 330), (-6, 6), (-8, 10), grid=(1, 2), ticks=(1, 2), xname="x", yname="")
    whole = lambda x: (x**3 + 2) / (x * x - 1)
    ax.seg(-1, -8, -1, 10, "muted", 1.2, dash=True)
    ax.seg(1, -8, 1, 10, "muted", 1.2, dash=True)
    ax.seg(-6, -6, 6, 6, "compare", 1.8, dash=True)
    _runs(ax, whole, -6, 6, -8, 10, "path", 2.8)
    f.text(ax.X(5.9), ax.Y(1.0), "the polynomial part: y = x", "compare", 13, "end", bold=True)
    f.text(ax.X(-5.9), ax.Y(3.0), "far out, f follows the line", "muted", 12.5, "start")
    f.text(ax.X(2.4), ax.Y(8.6), "f", "path", 16, bold=True)
    return f


@figure("pf-double")
def _():
    f = Fig(660, 340, "Two curves near the point x = 1. The curve 1 over (x − 1) goes down without bound on the left of 1 and up without bound on the right: it changes sign. The curve 1 over (x − 1) squared goes up without bound on both sides, and close to 1 it is far steeper than the first curve.")
    ax = Axes(f, (60, 24, 560, 270), (-2, 4), (-8, 12), grid=(1, 2), ticks=(1, 2), xname="x", yname="")
    ax.seg(1, -8, 1, 12, "muted", 1.2, dash=True)
    _runs(ax, lambda x: 1 / (x - 1), -2, 4, -8, 12, "path", 2.6)
    _runs(ax, lambda x: 1 / (x - 1) ** 2, -2, 4, -8, 12, "compare", 2.6)
    f.text(ax.X(1.75), ax.Y(10.4), "1 ∕ (x − 1)²: up on both sides", "compare", 13, "start", bold=True)
    f.text(ax.X(-1.9), ax.Y(-3.4), "1 ∕ (x − 1): changes sign", "path", 13, "start", bold=True)
    return f


@figure("pf-method")
def _():
    f = Fig(660, 392, "A flow chart of the method of partial fractions in five boxes from top to bottom. One: if the top has a degree that is not lower than the degree of the bottom, divide first; the quotient is the polynomial part. Two: factor the bottom completely. Three: write the form, with one piece for each power of each factor and a top of degree one for a quadratic factor. Four: find the numbers, first by putting in the zeros, then by other values of x or by comparing coefficients. Five: check with one value of x that was not used. Beside the boxes stand short notes: the pieces die away far out, the zeros of the bottom are the poles, count as many unknowns as the degree of the bottom.")
    rows = [
        (["1  Top-heavy? Divide first", "quotient + remainder ∕ bottom"], "path", "the pieces die away far out,", "so they cannot give a polynomial part"),
        (["2  Factor the bottom", "degree 1, or degree 2 without zeros"], "path", "each zero of the bottom is a pole", ""),
        (["3  Write the form", "one piece for each power of each factor"], "active", "as many unknown numbers", "as the degree of the bottom"),
        (["4  Find the numbers", "put in the zeros, then other values"], "active", "a zero gives one number at once", ""),
        (["5  Check", "one value of x that was not used"], "done", "both sides must agree", ""),
    ]
    for k, (lines, colour, note1, note2) in enumerate(rows):
        y = 16 + 74 * k
        _flow(f, 40, y, 300, 52, lines, colour, colour)
        if k < 4:
            f.line(190, y + 52, 190, y + 72, "ink", 1.4, arrow=True)
        f.text(372, y + (22 if note2 else 31), note1, "muted", 12.5, "start")
        if note2:
            f.text(372, y + 40, note2, "muted", 12.5, "start")
    return f


@figure("pf-collapse")
def _():
    f = Fig(660, 330, "A table that adds the first five terms of the sum, each split into three pieces: 3 over k, minus 6 over (k + 1), plus 3 over (k + 2). The columns stand for the fractions 1, one half, one third and so on up to one seventh. The row for k = 1 holds 3, −6 and 3 in the first three columns, and each following row is shifted one column to the right. In every inner column the entries 3, −6 and 3 add up to 0. What is left over: 3 in the first column, −3 in the second, −3 in the sixth and 3 in the seventh.")
    x0, y0, cw, rh = 150, 58, 66, 34
    heads = ["1", "1∕2", "1∕3", "1∕4", "1∕5", "1∕6", "1∕7"]
    f.text(x0 - 16, y0 - 22, "number of", "muted", 12.5, "end")
    for c, head in enumerate(heads):
        f.text(x0 + cw * c + cw / 2, y0 - 22, head, "ink", 14, bold=True)
    f.line(x0 - 100, y0 - 8, x0 + cw * 7, y0 - 8, "muted", 1.2)
    for r in range(5):
        y = y0 + rh * r + 14
        f.text(x0 - 16, y + 5, "k = " + str(r + 1), "muted", 13, "end")
        for c, (val, colour) in enumerate((("3", "path"), ("−6", "compare"), ("3", "path"))):
            f.text(x0 + cw * (r + c) + cw / 2, y + 5, val, colour, 14)
    ys = y0 + rh * 5 + 10
    f.line(x0 - 100, ys - 4, x0 + cw * 7, ys - 4, "ink", 1.4)
    f.text(x0 - 16, ys + 22, "left over", "ink", 13, "end", bold=True)
    for c, val in enumerate(["3", "−3", "0", "0", "0", "−3", "3"]):
        if val == "0":
            f.text(x0 + cw * c + cw / 2, ys + 22, val, "muted", 14)
        else:
            f.rect(x0 + cw * c + 10, ys + 4, cw - 20, 26, "active", fill="active", r=5)
            f.text(x0 + cw * c + cw / 2, ys + 22, val, "ink", 14, bold=True)
    f.text(330, ys + 66, "3 − 3∕2 − 3∕6 + 3∕7 = 10∕7, and the inner columns give 3 − 6 + 3 = 0", "ink", 13.5)
    return f


@figure("pf-squeeze")
def _():
    f = Fig(660, 250, "A number line from 1.56 to 1.76 with three bars above it. Each bar is a stretch that must contain the sum of the inverse squares. Adding the first 2 terms exactly gives the stretch from 1.583 to 1.650. The first 5 terms give 1.6303 to 1.6454. The first 10 terms give 1.6407 to 1.6450. A mark at 1.6449 shows the true value, which lies inside all three bars.")
    X = f.number_line(50, 196, 560, 1.56, 1.76, step=0.02)
    bars = [(1.58333, 1.65, "first 2 terms exact: 1.583 to 1.650", "compare"), (1.63028, 1.64543, "first 5 terms: 1.6303 to 1.6454", "active"), (1.64068, 1.64501, "first 10 terms: 1.6407 to 1.6450", "done")]
    for k, (lo, hi, label, colour) in enumerate(bars):
        y = 46 + 44 * k
        f.rect(X(lo), y, X(hi) - X(lo), 14, colour, fill=colour, r=3)
        f.text(X(1.66), y + 12, label, colour, 13, "start", bold=True)
    f.line(X(1.64493), 34, X(1.64493), 196, "ink", 1.2, dash=True)
    f.text(X(1.64493) - 8, 30, "true value 1.6449…", "ink", 12.5, "end")
    return f


# ----- lesson 5.12: conic sections -----


def _oval(cx, cy, a, b, steps=160, t0=0.0, t1=2 * math.pi):
    """Points of an ellipse with centre (cx, cy) and half axes a and b."""
    return [(cx + a * math.cos(t0 + (t1 - t0) * k / steps), cy + b * math.sin(t0 + (t1 - t0) * k / steps)) for k in range(steps + 1)]


def _trace(ax, points, colour="path", width=2.5, dash=False, fill=None, closed=False):
    """Draw a list of points given in the units of the axes."""
    ax.f.poly([(ax.X(x), ax.Y(y)) for x, y in points], colour, fill, width, closed, dash)


@figure("conic-boats")
def _():
    f = Fig(660, 300, "A map of a straight coast with the sea above it. Lifeboat station A lies at 0 kilometres and station B at 30 kilometres. A half circle with its centre on the coast at 40 kilometres and a radius of 20 kilometres is shaded: inside it the slow boat from B arrives first. On its edge lie the points 20 and 60 on the coast and the points (24, 12), (28, 16), (40, 20), (52, 16) and (56, 12). A yacht at (24, 10) lies inside the half circle. A yacht at (20, 15) lies outside it, although it is nearer to B than to A.")
    ax = Axes(f, (50, 50, 560, 192), (-4, 66), (0, 24), grid=(10, 10), ticks=(10, 10), xname="", yname="")
    half = _oval(40, 0, 20, 20, 90, 0, math.pi)
    _trace(ax, half, "active", 1, fill="active", closed=True)
    _trace(ax, half, "active", 2.8)
    for x, y in ((24, 12), (28, 16), (40, 20), (52, 16), (56, 12), (20, 0), (60, 0)):
        ax.dot(x, y, "active")
    ax.seg(40, 0, 40, 20, "muted", 1.2, dash=True)
    f.text(ax.X(40) - 6, ax.Y(13), "20 km", "muted", 12, "end")
    ax.dot(40, 0, "ink", hollow=True)
    f.text(ax.X(40), ax.Y(0) + 32, "centre (40, 0)", "ink", 12.5, bold=True)
    ax.dot(0, 0, "path")
    f.text(ax.X(0) + 2, ax.Y(0) + 32, "A: 50 km/h", "path", 12.5, bold=True)
    ax.dot(30, 0, "compare")
    f.text(ax.X(28), ax.Y(0) + 32, "B: 25 km/h", "compare", 12.5, bold=True)
    ax.dot(24, 10, "ink", "B is first", dx=8, dy=14, size=12)
    ax.dot(20, 15, "ink")
    f.text(ax.X(20) - 9, ax.Y(15) - 5, "A is first,", "ink", 12, "end")
    f.text(ax.X(20) - 9, ax.Y(15) + 11, "though B is nearer", "ink", 12, "end")
    f.text(ax.X(49.5), ax.Y(7), "the slow boat from B", "ink", 12.5)
    f.text(ax.X(49.5), ax.Y(7) + 17, "arrives first", "ink", 12.5)
    f.text(ax.X(-4), 30, "km out to sea", "muted", 12.5, "start")
    f.text(ax.X(66), ax.Y(0) + 52, "km along the coast", "muted", 12.5, "end")
    return f


@figure("conic-stretch")
def _():
    f = Fig(660, 420, "The circle of radius 1 around the origin, dashed, and the ellipse that it becomes when every point is moved 3 times as far from the y-axis and 2 times as far from the x-axis. Arrows carry four points of the circle to the ellipse, for example (0.6, 0.8) to (1.8, 1.6). The ellipse crosses the x-axis at 3 and −3 and the y-axis at 2 and −2.")
    ax = Axes(f, (90, 40, 480, 360), (-4, 4), (-3, 3), grid=1, ticks=1)
    _trace(ax, _oval(0, 0, 1, 1), "muted", 1.8, dash=True)
    _trace(ax, _oval(0, 0, 3, 2), "path", 3)
    for x, y in ((0.6, 0.8), (-0.8, 0.6), (-0.6, -0.8), (0.8, -0.6)):
        ax.seg(x, y, 3 * x, 2 * y, "compare", 1.6, arrow=True)
        ax.dot(x, y, "muted")
        ax.dot(3 * x, 2 * y, "path")
    f.text(ax.X(1.8) + 10, ax.Y(1.6) - 10, "(1.8, 1.6)", "path", 12.5, "start", bold=True)
    f.text(ax.X(-0.15), ax.Y(1.25), "(0.6, 0.8)", "muted", 12, "end")
    f.brace(ax.X(0), ax.X(3), ax.Y(-2.2), "a = 3", "path")
    ax.seg(-3.5, 0, -3.5, 2, "path", 1.4)
    ax.seg(-3.6, 0, -3.4, 0, "path", 1.4)
    ax.seg(-3.6, 2, -3.4, 2, "path", 1.4)
    f.text(ax.X(-3.5) - 8, ax.Y(1), "b = 2", "path", 13, "end")
    return f


@figure("conic-string")
def _():
    c = math.sqrt(5)
    f = Fig(660, 370, "The ellipse with half axes 3 and 2. Two pins sit on the long axis at the foci, 2.24 to the left and to the right of the centre. A string runs from one pin to the point P = (2.4, 1.2) on the ellipse and on to the other pin. Its two parts are 4.79 and 1.21 long, together 6. A second, dashed string runs to the top point (0, 2). Its two parts are both 3 long, and with the half axis 2 and the distance 2.24 each part closes a right triangle.")
    ax = Axes(f, (90, 40, 480, 300), (-4, 4), (-2.5, 2.5), grid=1, ticks=1)
    _trace(ax, _oval(0, 0, 3, 2), "path", 3)
    ax.seg(-c, 0, 0, 2, "muted", 1.6, dash=True)
    ax.seg(c, 0, 0, 2, "muted", 1.6, dash=True)
    ax.seg(-c, 0, 2.4, 1.2, "compare", 2.4)
    ax.seg(c, 0, 2.4, 1.2, "compare", 2.4)
    ax.dot(-c, 0, "ink")
    ax.dot(c, 0, "ink")
    f.text(ax.X(-2.62), ax.Y(0) + 32, "pin (−2.24, 0)", "ink", 12.5, "start", bold=True)
    f.text(ax.X(2.62), ax.Y(0) + 32, "pin (2.24, 0)", "ink", 12.5, "end", bold=True)
    ax.dot(2.4, 1.2, "compare", "P = (2.4, 1.2)", dx=8, dy=-10)
    ax.dot(0, 2, "muted")
    f.text(ax.X(0.9), ax.Y(0.45), "4.79", "compare", 13, bold=True)
    f.text(ax.X(2.22), ax.Y(0.6), "1.21", "compare", 13, "end", bold=True)
    f.text(ax.X(-1.3), ax.Y(1.25), "a = 3", "muted", 12.5, "end")
    f.text(ax.X(1.0), ax.Y(1.45), "a = 3", "muted", 12.5, "start")
    f.text(ax.X(0) + 8, ax.Y(1.25), "b = 2", "muted", 12.5, "start")
    f.brace(ax.X(0), ax.X(c), ax.Y(-0.95), "c = 2.24", "muted")
    return f


@figure("conic-parabola")
def _():
    f = Fig(660, 420, "The parabola y = x squared over 4 with its focus F at (0, 1) and the dashed line y = −1 below it, the directrix. From three points of the parabola one line runs to the focus and one straight down to the directrix. The two lines from a point have the same length: 5 and 5 at (−4, 4), 2 and 2 at (2, 1), 3.56 and 3.56 at (3.2, 2.56).")
    ax = Axes(f, (80, 40, 500, 350), (-5, 5), (-2, 5), grid=1, ticks=1)
    ax.plot(lambda x: x * x / 4, "path", 3, domain=(-4.47, 4.47))
    ax.seg(-5, -1, 5, -1, "ink", 1.8, dash=True)
    f.text(ax.X(-4.9), ax.Y(-1) + 18, "directrix y = −1", "ink", 12.5, "start", bold=True)
    for x, lab, side in ((-4, "5", -1), (2, "2", 1), (3.2, "3.56", 1)):
        y = x * x / 4
        ax.seg(x, y, 0, 1, "compare", 2)
        ax.seg(x, y, x, -1, "done", 2)
        ax.dot(x, y, "path")
        ax.dot(x, -1, "done")
        f.text(ax.X(x) + side * 8, ax.Y(-0.62) if x == 2 else ax.Y((y - 1) / 2), lab, "done", 13, "start" if side > 0 else "end", bold=True)
    f.text(ax.X(-2.2), ax.Y(2.9), "5", "compare", 13, bold=True)
    f.text(ax.X(1.0), ax.Y(1.25), "2", "compare", 13, bold=True)
    f.text(ax.X(1.45), ax.Y(2.15), "3.56", "compare", 13, bold=True)
    ax.dot(0, 1, "ink")
    f.text(ax.X(0) - 9, ax.Y(1) + 19, "F", "ink", 14, "end", bold=True)
    return f


@figure("conic-hyperbola")
def _():
    a, b = 255.0, math.sqrt(500.0**2 - 255.0**2)
    f = Fig(660, 500, "A map with two microphones on the x-axis, A at −500 metres and B at 500 metres. The right branch of a hyperbola is drawn solid: every point on it is 510 metres nearer to B than to A. It crosses the x-axis at 255 metres and bends away to the upper right and the lower right, where it comes close to two dashed straight lines through the origin with the slopes 1.69 and −1.69. The left branch, dashed, holds the points that are 510 metres nearer to A. A dotted box reaches 255 metres to each side and 430 metres up and down, and the dashed lines run through its corners. From the point P = (400, 520) on the right branch the distance to A is 1,039 metres and the distance to B is 529 metres.")
    ax = Axes(f, (60, 40, 540, 420), (-900, 900), (-700, 700), grid=250, ticks=250, xname="", yname="")
    ax.seg(-415, -700, 415, 700, "muted", 1.4, dash=True)
    ax.seg(-415, 700, 415, -700, "muted", 1.4, dash=True)
    f.poly([(ax.X(-a), ax.Y(b)), (ax.X(a), ax.Y(b)), (ax.X(a), ax.Y(-b)), (ax.X(-a), ax.Y(-b))], "muted", None, 1, True, True)
    branch = [(a * math.sqrt(1 + (y / b) ** 2), y) for y in [-700 + 10 * k for k in range(141)]]
    _trace(ax, branch, "path", 3)
    _trace(ax, [(-x, y) for x, y in branch], "muted", 1.8, dash=True)
    py = b * math.sqrt(400.0**2 / a**2 - 1)
    ax.seg(-500, 0, 400, py, "compare", 2)
    ax.seg(500, 0, 400, py, "done", 2)
    ax.dot(400, py, "path", "P", dx=-10, dy=-8, anchor="end")
    ax.dot(-500, 0, "ink")
    ax.dot(500, 0, "ink")
    f.text(ax.X(-500), ax.Y(0) + 32, "microphone A", "ink", 12.5, bold=True)
    f.text(ax.X(560), ax.Y(0) + 32, "microphone B", "ink", 12.5, bold=True)
    f.text(ax.X(-340), ax.Y(175), "1,039 m", "compare", 12.5, "end", bold=True)
    f.text(ax.X(470), ax.Y(250), "529 m", "done", 12.5, "start", bold=True)
    ax.dot(255, 0, "path")
    f.text(ax.X(255) - 6, ax.Y(0) - 10, "255", "path", 12.5, "end", bold=True)
    f.text(ax.X(365), ax.Y(-655), "slope −1.69", "muted", 12, "end")
    f.text(ax.X(365), ax.Y(645), "slope 1.69", "muted", 12, "end")
    f.text(ax.X(900), ax.Y(0) + 52, "metres", "muted", 12.5, "end")
    return f


@figure("conic-centre")
def _():
    c = math.sqrt(5)
    f = Fig(660, 440, "The ellipse 4 x squared + 9 y squared − 16 x + 54 y + 61 = 0 drawn on a grid. Its centre is the point (2, −3). It reaches 3 to the left and to the right of the centre, to (−1, −3) and (5, −3), and 2 up and down, to (2, −1) and (2, −5). The two foci lie on the long axis at (−0.24, −3) and (4.24, −3).")
    ax = Axes(f, (110, 40, 440, 385), (-2, 6), (-6, 1), grid=1, ticks=1)
    ax.seg(-1, -3, 5, -3, "muted", 1.4, dash=True)
    ax.seg(2, -1, 2, -5, "muted", 1.4, dash=True)
    _trace(ax, _oval(2, -3, 3, 2), "path", 3)
    for x, y, lab, dx, dy, anc in ((-1, -3, "(−1, −3)", -8, -10, "end"), (5, -3, "(5, −3)", 8, -10, "start"), (2, -1, "(2, −1)", 8, -10, "start"), (2, -5, "(2, −5)", 8, 18, "start")):
        ax.dot(x, y, "path", lab, dx=dx, dy=dy, anchor=anc)
    ax.dot(2, -3, "ink", "centre (2, −3)", dx=8, dy=-10)
    ax.dot(2 - c, -3, "compare", hollow=True)
    ax.dot(2 + c, -3, "compare", hollow=True)
    f.text(ax.X(2 + c), ax.Y(-3) + 20, "focus", "compare", 12)
    f.text(ax.X(-0.12), ax.Y(-3) + 20, "focus", "compare", 12, "end")
    f.text(ax.X(0.9), ax.Y(-3) - 7, "3", "muted", 13, bold=True)
    f.text(ax.X(2) - 9, ax.Y(-2), "2", "muted", 13, bold=True)
    return f


@figure("conic-cone")
def _():
    f = Fig(660, 356, "Four side views of a double cone, which looks like a large X with a ring at the top and at the bottom. In each view a straight cut runs through the cone, and the outline of the cut face is drawn below. A level cut through one half gives a circle. A tilted cut that still crosses both sides of one half gives an ellipse. A cut parallel to one side of the cone gives a parabola. A cut steeper than the side goes through both halves and gives a hyperbola with two branches.")
    names = ("circle", "ellipse", "parabola", "hyperbola")
    notes = ("level cut", "tilted cut", "parallel to the side", "steeper than the side")
    for i in range(4):
        cx = 90 + 160 * i
        for sign in (-1, 1):
            f.line(cx, 120, cx + sign * 55, 30, "ink", 1.5)
            f.line(cx, 120, cx + sign * 55, 210, "ink", 1.5)
        f.poly(_oval(cx, 30, 55, 8), "muted", None, 1.1)
        f.poly(_oval(cx, 210, 55, 8), "muted", None, 1.1)
        if i == 0:
            f.line(cx - 46, 170, cx + 46, 170, "path", 3)
            f.poly(_oval(cx, 270, 22, 22), "path", None, 2.5)
        elif i == 1:
            f.line(cx - 30, 144.4, cx + 60, 205.6, "path", 3)
            f.poly(_oval(cx, 270, 34, 18), "path", None, 2.5)
        elif i == 2:
            f.line(cx + 27.5, 135, cx - 18.4, 210, "path", 3)
            f.poly([(cx + t, 250 + t * t / 22) for t in range(-30, 31, 2)], "path", None, 2.5)
        else:
            f.line(cx + 22, 22, cx + 22, 218, "path", 3)
            f.poly([(cx + t, 268 - 14 * (math.sqrt(1 + (t / 12.0) ** 2) - 1)) for t in range(-24, 25, 2)], "path", None, 2.5)
            f.poly([(cx + t, 278 + 14 * (math.sqrt(1 + (t / 12.0) ** 2) - 1)) for t in range(-24, 25, 2)], "path", None, 2.5)
        f.text(cx, 322, names[i], "ink", 14, bold=True)
        f.text(cx, 341, notes[i], "muted", 12)
    return f


@figure("conic-tangent")
def _():
    f = Fig(660, 500, "The parabola y = x squared over 4 with its focus F at (0, 1) and its directrix, the line y = −1. P is the point (3, 2.25) on the parabola and D is the point (3, −1) straight below it on the directrix. The lines from P to F and from P to D are both 3.25 long. A straight line through P and through the middle M of F and D touches the parabola at P. A ray that comes straight down to P is turned by the parabola towards F. A second point Q on the touching line is as far from F as from D, but nearer to the directrix: the point E straight below it is closer than D.")
    ax = Axes(f, (80, 40, 495, 440), (-3, 6), (-2, 6), grid=1, ticks=1)
    ax.plot(lambda x: x * x / 4, "path", 3, domain=(-3, 4.9))
    ax.seg(-3, -1, 6, -1, "ink", 1.8, dash=True)
    f.text(ax.X(-2.9), ax.Y(-1) + 18, "directrix", "ink", 12.5, "start", bold=True)
    line = lambda x: 1.5 * (x - 3) + 2.25
    ax.seg(0.9, line(0.9), 5.4, line(5.4), "compare", 2.2)
    ax.seg(3, 5.9, 3, 2.25, "active", 2.2, arrow=True)
    ax.seg(3, 2.25, 0, 1, "active", 2.2, arrow=True)
    ax.seg(3, 2.25, 3, -1, "done", 2)
    ax.seg(0, 1, 3, -1, "muted", 1.3, dash=True)
    ax.seg(4, 3.75, 0, 1, "muted", 1.2, dash=True)
    ax.seg(4, 3.75, 3, -1, "muted", 1.2, dash=True)
    ax.seg(4, 3.75, 4, -1, "muted", 1.2, dash=True)
    ax.dot(0, 1, "ink", "F", dx=-10, dy=-8, anchor="end")
    ax.dot(3, 2.25, "path", "P", dx=-9, dy=-10, anchor="end")
    ax.dot(3, -1, "done", "D", dx=-4, dy=20, anchor="end")
    ax.dot(1.5, 0, "compare", "M", dx=-9, dy=-7, anchor="end")
    ax.dot(4, 3.75, "muted", "Q", dx=9, dy=4)
    ax.dot(4, -1, "muted", "E", dx=4, dy=20)
    f.text(ax.X(1.4), ax.Y(1.95), "3.25", "active", 12.5, bold=True)
    f.text(ax.X(3) + 7, ax.Y(0.5), "3.25", "done", 12.5, "start", bold=True)
    f.text(ax.X(5.45), ax.Y(5.75), "touching line", "compare", 12.5, "start", bold=True)
    f.text(ax.X(3) + 8, ax.Y(5.4), "ray", "active", 12.5, "start", bold=True)
    return f


@figure("conic-arch")
def _():
    f = Fig(660, 240, "Two drawings of a road arch in the shape of half an ellipse, 10 metres wide at the road and 4 metres high in the middle. Left: a truck 2.6 metres wide and 3.4 metres high drives in the middle of the road. The arch is 3.86 metres high above its edges, so it passes. Right: the same truck drives in its lane, with its inner side 0.4 metres from the middle and its outer side 3 metres from the middle. There the arch is only 3.2 metres high, so the upper outer corner of the truck hits the arch.")
    for i, (x0, lo, hi, colour, note, height) in enumerate(((165, -1.3, 1.3, "done", "in the middle: it passes", "3.86 m"), (495, 0.4, 3.0, "warn", "in its lane: it hits the arch", "3.2 m"))):
        X = lambda v, x0=x0: x0 + 28 * v
        Y = lambda v: 180 - 28 * v
        f.line(X(-5.6), Y(0), X(5.6), Y(0), "ink", 1.6)
        f.poly([(X(x), Y(y)) for x, y in _oval(0, 0, 5, 4, 90, 0, math.pi)], "path", None, 3)
        f.line(X(0), Y(0), X(0), Y(4), "muted", 1, dash=True)
        f.rect(X(lo), Y(3.4), 28 * (hi - lo), 28 * 3.4, colour, colour, 1.6)
        edge = hi
        top = 4 * math.sqrt(1 - edge * edge / 25)
        f.line(X(edge), Y(0), X(edge), Y(top), "ink", 1.2, dash=True)
        f.dot(X(edge), Y(top), "ink", 3.5)
        f.text(X(edge) + 8, Y(top) - 8, height, "ink", 12.5, "start", bold=True)
        f.text(X((lo + hi) / 2), Y(1.6), "3.4 m", "ink", 12.5)
        f.text(X(0), Y(0) + 22, note, colour, 13, bold=True)
        f.text(X(0), Y(0) + 42, "10 m wide, 4 m high in the middle" if i == 0 else "outer side 3 m from the middle", "muted", 12)
    return f


@figure("conic-turned")
def _():
    f = Fig(660, 420, "The ellipse x squared + x y + y squared = 3 on a grid. It is turned: its long axis lies along the dashed line y = −x and its short axis along the dashed line y = x. The ends of the short axis are (1, 1) and (−1, −1), at the distance 1.41 from the centre. The ends of the long axis are (1.73, −1.73) and (−1.73, 1.73), at the distance 2.45 from the centre.")
    ax = Axes(f, (150, 40, 360, 360), (-3, 3), (-3, 3), grid=1, ticks=1)
    ax.seg(-2.6, -2.6, 2.6, 2.6, "muted", 1.3, dash=True)
    ax.seg(-2.6, 2.6, 2.6, -2.6, "muted", 1.3, dash=True)
    r = math.sqrt(12)
    pts = []
    for k in range(161):
        t = 2 * math.pi * k / 160
        u, v = 2 * math.cos(t), r * math.sin(t)
        pts.append(((u + v) / 2, (u - v) / 2))
    _trace(ax, pts, "path", 3)
    q = math.sqrt(3)
    ax.dot(1, 1, "compare", "(1, 1)", dx=9, dy=-8)
    ax.dot(-1, -1, "compare")
    ax.dot(q, -q, "done", "(1.73, −1.73)", dx=9, dy=14)
    ax.dot(-q, q, "done")
    f.text(ax.X(2.65), ax.Y(2.65) - 4, "u = x + y", "muted", 12.5, "start")
    f.text(ax.X(2.65), ax.Y(-2.65) + 12, "v = x − y", "muted", 12.5, "start")
    f.text(ax.X(0.45), ax.Y(0.5) - 12, "1.41", "compare", 12.5, "end", bold=True)
    f.text(ax.X(-0.95), ax.Y(0.85) - 8, "2.45", "done", 12.5, "start", bold=True)
    return f


# ----- paper lab 5: Hamming 1950 and May 1976 -----


def _may(a, x):
    return a * x * (1 - x)


def _settled(a, count, wait=3000):
    """The values that May's rule takes in turn after a long wait, sorted."""
    x = 0.5
    for _ in range(wait):
        x = _may(a, x)
    values = []
    for _ in range(count):
        x = _may(a, x)
        values.append(x)
    return sorted(values)


@figure("lab5-checks")
def _():
    f = Fig(660, 262, "A grid with seven columns for the positions 1 to 7 and three rows for the three checks. Above each column stands the position in binary: 001, 010, 011, 100, 101, 110, 111. The first check covers positions 1, 3, 5 and 7. The second covers 2, 3, 6 and 7. The third covers 4, 5, 6 and 7. Positions 1, 2 and 4 each lie in one check only and hold the check digits. Positions 3, 5, 6 and 7 hold the information.")
    x0, y0, cw, ch = 176, 76, 62, 40
    rows = (("first check", 1), ("second check", 2), ("third check", 4))
    for col in range(1, 8):
        cx = x0 + (col - 1) * cw + cw / 2
        f.text(cx, 38, str(col), "ink", 15, bold=True)
        f.text(cx, 58, format(col, "03b"), "muted", 12.5, mono=True)
    for r, (name, bit) in enumerate(rows):
        y = y0 + r * (ch + 6)
        f.text(x0 - 14, y + ch / 2 + 5, name, "ink", 13, "end")
        for col in range(1, 8):
            x = x0 + (col - 1) * cw
            if col & bit:
                colour = "compare" if col in (1, 2, 4) else "path"
                f.rect(x + 4, y, cw - 8, ch, colour, colour, 1.5, r=4)
            else:
                f.rect(x + 4, y, cw - 8, ch, "muted", None, 0.8, dash=True, r=4)
    f.text(x0 - 14, 38, "position", "ink", 13, "end")
    f.text(x0 - 14, 58, "in binary", "muted", 12.5, "end")
    yl = y0 + 3 * (ch + 6) + 10
    f.rect(x0 + 40, yl, 16, 16, "compare", "compare", 1.5, r=3)
    f.text(x0 + 64, yl + 13, "holds a check digit", "compare", 12.5, "start")
    f.rect(x0 + 232, yl, 16, 16, "path", "path", 1.5, r=3)
    f.text(x0 + 256, yl + 13, "holds information", "path", 12.5, "start")
    return f


@figure("lab5-spheres")
def _():
    f = Fig(660, 300, "A grid of 16 columns and 8 rows, 128 cells in all. The columns carry the values 0 to 15. The top cell of each column is marked as the code symbol. The seven cells under it are the rows of digits that differ from that code symbol in one position. No cell is left over.")
    x0, y0, cw, ch = 138, 58, 31, 24
    for v in range(16):
        x = x0 + v * cw
        f.text(x + cw / 2 - 1.5, y0 - 10, str(v), "ink", 12)
        f.rect(x, y0, cw - 3, ch - 3, "compare", "compare", 1.5, r=3)
        for r in range(1, 8):
            f.rect(x, y0 + r * ch + 4, cw - 3, ch - 3, "path", "path", 1, r=3)
    f.text(x0 - 12, y0 + 15, "code symbol", "compare", 12.5, "end", bold=True)
    f.text(x0 - 12, y0 + 4 * ch + 12, "one digit", "path", 12.5, "end", bold=True)
    f.text(x0 - 12, y0 + 4 * ch + 28, "flipped", "path", 12.5, "end", bold=True)
    f.text(x0 - 12, y0 - 10, "value", "ink", 12, "end")
    f.text(x0 + 8 * cw, y0 + 8 * ch + 30, "16 code symbols and 16 · 7 = 112 neighbours: all 128 rows", "ink", 13)
    return f


@figure("lab5-cube")
def _():
    f = Fig(660, 300, "A cube drawn with its eight corners labelled 000, 100, 010, 110, 001, 101, 011 and 111. Two corners are joined by an edge when their labels differ in one digit. The corners 001, 010, 100 and 111 are marked. A path of two edges leads from 001 over 101 to 100.")
    base, ex, ey, ez = (170, 250), (190, 0), (100, -60), (0, -140)

    def at(b1, b2, b3):
        return (base[0] + b1 * ex[0] + b2 * ey[0] + b3 * ez[0], base[1] + b1 * ex[1] + b2 * ey[1] + b3 * ez[1])

    corners = [(b1, b2, b3) for b1 in (0, 1) for b2 in (0, 1) for b3 in (0, 1)]
    for p in corners:
        for q in corners:
            if p < q and sum(u != v for u, v in zip(p, q)) == 1:
                hidden = (0, 1, 0) in (p, q)
                f.line(*at(*p), *at(*q), "muted" if hidden else "ink", 1.2 if hidden else 1.6, dash=hidden)
    f.line(*at(0, 0, 1), *at(1, 0, 1), "path", 4.5)
    f.line(*at(1, 0, 1), *at(1, 0, 0), "path", 4.5)
    marked = ((0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 1))
    place = {
        (0, 0, 0): (-12, 18, "end"), (1, 0, 0): (12, 18, "start"), (0, 1, 0): (-10, -9, "end"), (1, 1, 0): (13, 5, "start"),
        (0, 0, 1): (-13, 5, "end"), (1, 0, 1): (12, 20, "start"), (0, 1, 1): (-10, -9, "end"), (1, 1, 1): (13, 5, "start"),
    }
    for p in corners:
        x, y = at(*p)
        dx, dy, anchor = place[p]
        if p in marked:
            f.dot(x, y, "compare", 6.5)
        else:
            f.hollow(x, y, "ink", 5)
        f.text(x + dx, y + dy, "".join(map(str, p)), "compare" if p in marked else "ink", 14, anchor, bold=p in marked, mono=True)
    f.text(560, 120, "from 001 to 100:", "path", 12.5)
    f.text(560, 138, "two edges", "path", 12.5)
    f.text(560, 240, "marked corners:", "compare", 12.5)
    f.text(560, 258, "all 2 apart", "compare", 12.5)
    return f


@figure("lab5-orbits")
def _():
    f = Fig(660, 400, "Four small charts of the population against the step, from step 0 to step 30, each starting at 0.5. For a = 2.707 the values swing around 0.63 and close in on it. For a = 3.2 they alternate between 0.513 and 0.7995. For a = 3.5 they repeat four values: 0.875, 0.383, 0.827 and 0.501. For a = 3.9 they jump between 0.1 and 0.98 without a pattern.")
    panels = ((2.707, "a = 2.707: closes in on one value", "done", 56, 40), (3.2, "a = 3.2: two values in turn", "path", 380, 40),
              (3.5, "a = 3.5: four values in turn", "compare", 56, 228), (3.9, "a = 3.9: no pattern", "warn", 380, 228))
    for a, title, colour, left, top in panels:
        ax = Axes(f, (left, top, 250, 124), (0, 30), (0, 1), grid=(10, 0.5), ticks=(10, 0.5), xname="", yname="")
        x, pts = 0.5, [(0, 0.5)]
        for step in range(1, 31):
            x = _may(a, x)
            pts.append((step, x))
        f.poly([(ax.X(u), ax.Y(v)) for u, v in pts], colour, None, 1.3)
        for u, v in pts:
            f.dot(ax.X(u), ax.Y(v), colour, 2.6)
        f.text(left + 125, top - 10, title, "ink", 12.5, bold=True)
        f.text(left + 125, top + 124 + 34, "step", "muted", 11.5)
    return f


@figure("lab5-map")
def _():
    f = Fig(660, 336, "Two square charts with the next value against this value, both from 0 to 1, and the diagonal. In the left chart the curve for a = 2.707 is a hump of height 0.68 that crosses the diagonal at 0.63. A dashed line through the crossing shows the steepness there, −0.707, flatter than the diagonal. In the right chart the curve for a = 3.414 is a hump of height 0.85 that crosses the diagonal at 0.71. The dashed line there has the steepness −1.414, steeper than the diagonal.")
    for a, left, title, colour in ((2.707, 62, "a = 2.707: the factor is −0.707", "done"), (3.414, 372, "a = 3.414: the factor is −1.414", "warn")):
        ax = Axes(f, (left, 44, 236, 236), (0, 1), (0, 1), grid=(0.5, 0.5), ticks=(0.5, 0.5), xname="", yname="")
        ax.seg(0, 0, 1, 1, "muted", 1.3)
        ax.plot(lambda x, a=a: _may(a, x), "path", 2.6)
        star = 1 - 1 / a
        half = 0.17 if a < 3 else 0.12
        ax.seg(star - half, star + (a - 2) * half, star + half, star - (a - 2) * half, colour, 2, dash=True)
        ax.dot(star, star, colour)
        f.text(ax.X(star) + 12, ax.Y(star) - 12, f"fixed point {star:.2f}", colour, 12.5, "start", bold=True)
        f.text(left + 118, 30, title, "ink", 12.5, bold=True)
        f.text(left + 118, 44 + 236 + 36, "this value", "muted", 11.5)
        f.text(ax.X(0.2), ax.Y(0.2) + 22, "diagonal", "muted", 11.5, "start")
    f.text(26, 104, "next", "muted", 11.5)
    f.text(26, 118, "value", "muted", 11.5)
    return f


@figure("lab5-f2")
def _():
    f = Fig(660, 336, "Two square charts with the value after two steps against this value, both from 0 to 1, and the diagonal. In the left chart, for a = 2.707, the curve has a flat top with a shallow dip and crosses the diagonal once, at the fixed point 0.63. In the right chart, for a = 3.414, the curve has two humps with a deep valley between them and crosses the diagonal three times: at 0.45, at the fixed point 0.71 and at 0.84. The outer two crossings are the two values that take turns.")
    for a, left, title in ((2.707, 62, "a = 2.707: one crossing"), (3.414, 372, "a = 3.414: three crossings")):
        ax = Axes(f, (left, 44, 236, 236), (0, 1), (0, 1), grid=(0.5, 0.5), ticks=(0.5, 0.5), xname="", yname="")
        ax.seg(0, 0, 1, 1, "muted", 1.3)
        ax.plot(lambda x, a=a: _may(a, _may(a, x)), "path", 2.6)
        star = 1 - 1 / a
        if a < 3:
            ax.dot(star, star, "done")
            f.text(ax.X(0.72), ax.Y(0.45), "fixed point", "done", 12.5, bold=True)
            f.text(ax.X(0.72), ax.Y(0.45) + 16, f"{star:.2f}", "done", 12.5, bold=True)
        else:
            root = math.sqrt((a + 1) * (a - 3))
            low, high = (a + 1 - root) / (2 * a), (a + 1 + root) / (2 * a)
            ax.dot(star, star, "warn", hollow=True)
            ax.dot(low, low, "compare")
            ax.dot(high, high, "compare")
            f.text(ax.X(low) + 10, ax.Y(low) + 16, f"{low:.2f}", "compare", 12.5, "start", bold=True)
            f.text(ax.X(high) - 10, ax.Y(high) - 9, f"{high:.2f}", "compare", 12.5, "end", bold=True)
            f.text(ax.X(star) + 11, ax.Y(star) + 15, f"{star:.2f}", "warn", 12.5, "start", bold=True)
        f.text(left + 118, 30, title, "ink", 12.5, bold=True)
        f.text(left + 118, 44 + 236 + 36, "this value", "muted", 11.5)
    f.text(26, 92, "value", "muted", 11.5)
    f.text(26, 106, "after", "muted", 11.5)
    f.text(26, 120, "2 steps", "muted", 11.5)
    return f


@figure("lab5-fork")
def _():
    f = Fig(660, 350, "A chart of the values that the population settles into, from 0.3 to 0.9, against a from 2.7 to 3.6. Up to a = 3 there is one curve, the fixed point, rising from 0.63 to 0.67. At a = 3 it splits into two branches, which reach 0.44 and 0.85 at a = 3.449. There each branch splits again into two, and at a = 3.544 each of the four splits once more. Dashed curves continue the fixed point and the two branches after they have stopped attracting. A vertical line at a = 3.57 marks where the doublings pile up.")
    ax = Axes(f, (62, 40, 560, 250), (2.7, 3.6), (0.3, 0.9), grid=(0.1, 0.1), ticks=(0.1, 0.1), xname="", yname="", fmt=lambda v: f"{v:.1f}")

    def draw(points, colour, width, dash=False):
        f.poly([(ax.X(u), ax.Y(v)) for u, v in points], colour, None, width, False, dash)

    def pair(a):
        root = math.sqrt(max((a + 1) * (a - 3), 0.0))
        return (a + 1 - root) / (2 * a), (a + 1 + root) / (2 * a)

    t2, t4, t8 = 1 + math.sqrt(6), 3.54409, 3.564407
    steps = 60
    draw([(a, 1 - 1 / a) for a in (2.7 + 0.3 * i / steps for i in range(steps + 1))], "done", 2.8)
    draw([(a, 1 - 1 / a) for a in (3 + 0.6 * i / steps for i in range(steps + 1))], "muted", 1.3, True)
    for side in (0, 1):
        draw([(a, pair(a)[side]) for a in (3 + (t2 - 3) * (i / steps) ** 2 for i in range(steps + 1))], "path", 2.8)
        draw([(a, pair(a)[side]) for a in (t2 + (3.6 - t2) * i / steps for i in range(steps + 1))], "muted", 1.3, True)
    for count, lo, hi, colour in ((4, t2, t4, "compare"), (8, t4, t8, "warn")):
        grid = [lo + (hi - lo) * (0.004 + 0.996 * (i / 40) ** 2) for i in range(41)]
        sets = [_settled(a, count, 6000) for a in grid]
        starts = pair(lo) if count == 4 else None
        for branch in range(count):
            pts = [(a, values[branch]) for a, values in zip(grid, sets)]
            if starts:
                pts.insert(0, (lo, starts[branch // 2]))
            draw(pts, colour, 2.4)
    for a, label in ((3, "3"), (t2, "3.449"), (t4, "3.544")):
        ax.seg(a, 0.3, a, 0.9, "ink", 0.9, dash=True)
        f.text(ax.X(a), 32, label, "ink", 12)
    ax.seg(3.57, 0.3, 3.57, 0.9, "ink", 1.6)
    f.text(ax.X(3.57) + 6, ax.Y(0.57), "3.57", "ink", 12, "start", bold=True)
    f.text(ax.X(2.85), ax.Y(0.68), "one value", "done", 12.5, bold=True)
    f.text(ax.X(3.22), ax.Y(0.86), "two values", "path", 12.5, bold=True)
    f.text(ax.X(3.495), ax.Y(0.60), "four", "compare", 12.5, bold=True)
    f.text(ax.X(3.3), ax.Y(0.655), "fixed point, repelling", "muted", 11.5)
    f.text(342, 290 + 38, "a", "muted", 12.5)
    return f


@figure("lab5-windows")
def _():
    f = Fig(660, 164, "A horizontal axis for a from 3.55 to 4. A short stretch at the left end, up to 3.57, belongs to the doublings of the fixed point. Beyond it nine windows are marked with their periods. Three have a visible width: period 6 at 3.63, period 5 at 3.74 and period 3 at 3.83 to 3.85, which is the widest. Period 5 at 3.906 and period 4 at 3.960 are hairlines. Four more, of periods 6, 6, 5 and 6 between 3.94 and 4, are too narrow to draw and are shown as marks.")
    x0, x1, y = 40, 620, 96

    def px(a):
        return x0 + (a - 3.55) / 0.45 * (x1 - x0)

    f.line(x0, y, x1, y, "ink", 1.5)
    for tick in (3.6, 3.7, 3.8, 3.9, 4.0):
        f.line(px(tick), y, px(tick), y + 7, "ink", 1.2)
        f.text(px(tick), y + 24, f"{tick:.1f}", "ink", 12.5)
    f.rect(x0, y - 26, px(3.57) - x0, 26, "done", "done", 1)
    f.text(x0, y - 52, "up to 3.57: the doublings", "done", 11.5, "start")
    wide = (("6", 3.6265, 3.6327), ("5", 3.7382, 3.7430), ("3", 3.8284, 3.8495), ("5", 3.9056, 3.9065), ("4", 3.9601, 3.9612))
    for label, lo, hi in wide:
        f.rect(px(lo), y - 26, max(px(hi) - px(lo), 1.2), 26, "path", "path", 0.6)
        f.text((px(lo) + px(hi)) / 2, y - 34, label, "path", 13, bold=True)
    thin = (("6", 3.937516, 34), ("6", 3.977760, 34), ("5", 3.99026, 50), ("6", 3.997583, 34))
    for label, a, up in thin:
        f.line(px(a), y - 26, px(a), y, "warn", 0.8)
        f.text(px(a), y - up, label, "warn", 12)
    f.text(330, y + 52, "a", "muted", 12.5)
    return f
