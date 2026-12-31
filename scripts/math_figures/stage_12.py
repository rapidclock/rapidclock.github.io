"""Figures of Stage 12, Linear algebra."""

from __future__ import annotations

import math

from . import Axes, Fig, figure, show


def _panel(f, box, xr, yr, grid, xs=(), ys=(), fx=show, fy=show):
    """A box with a grid and axes, with chosen numbers along its lower and left edge."""
    ax = Axes(f, box, xr, yr, grid=grid, ticks=grid, xname="", yname="", tick_labels=False)
    for v in xs:
        f.text(ax.X(v), ax.y + ax.h + 14, fx(v), "muted", 11)
    for v in ys:
        f.text(ax.x - 8, ax.Y(v), fy(v), "muted", 11, "end")
    return ax


def _plane(f, box, xr, yr, step=1):
    """A coordinate plane with a light grid, axes through 0, and no numbers."""
    return Axes(f, box, xr, yr, grid=step, ticks=0, xname="", yname="", tick_labels=False)


def _arrow(ax, x, y, colour, name="", x0=0.0, y0=0.0, width=2.6, dx=0, dy=0, dash=False, size=14):
    """A vector as an arrow from (x0, y0), with its name near the tip."""
    ax.seg(x0, y0, x0 + x, y0 + y, colour, width, dash=dash, arrow=True)
    if name:
        ax.label(x0 + x, y0 + y, name, colour, size, dx=dx, dy=dy, bold=True)


def _dot3(u, v):
    """The dot product of two vectors in space."""
    return sum(p * q for p, q in zip(u, v))


def _cross3(u, v):
    """The cross product of two vectors in space."""
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


class _Space:
    """Three axes drawn on paper: x to the lower left, y to the right, z up."""

    def __init__(self, f, ox, oy, unit, ex=(-0.52, 0.40), ey=(0.96, 0.14), ez=(0.0, -1.0)):
        self.f, self.o, self.u, self.e = f, (ox, oy), unit, (ex, ey, ez)

    def P(self, x, y, z):
        """The point (x, y, z) on the paper."""
        return tuple(self.o[k] + self.u * (x * self.e[0][k] + y * self.e[1][k] + z * self.e[2][k]) for k in (0, 1))

    def axes(self, lx, ly, lz, names=("x", "y", "z"), colour="ink"):
        for tip, name in (((lx, 0, 0), names[0]), ((0, ly, 0), names[1]), ((0, 0, lz), names[2])):
            a, b = self.P(0, 0, 0), self.P(*tip)
            self.f.line(*a, *b, colour, 1.3, arrow=True)
            d = math.hypot(b[0] - a[0], b[1] - a[1])
            self.f.text(b[0] + 14 * (b[0] - a[0]) / d, b[1] + 14 * (b[1] - a[1]) / d, name, colour, 13)

    def seg(self, p, q, colour="ink", width=1.5, dash=False, arrow=False):
        self.f.line(*self.P(*p), *self.P(*q), colour, width, dash, arrow)

    def area(self, points, colour="path", edge=0):
        self.f.poly([self.P(*p) for p in points], colour, colour, edge, closed=True)

    def dot(self, p, colour="ink", r=4.5):
        self.f.dot(*self.P(*p), colour, r)

    def label(self, p, s, colour="ink", size=13, anchor="middle", dx=0, dy=0, bold=False):
        x, y = self.P(*p)
        self.f.text(x + dx, y + dy, s, colour, size, anchor, bold)


# -- 12.1 vectors in any number of dimensions -----------------------------------


@figure("vs-feeds")
def _():
    f = Fig(700, 400, "A space with the axes protein, fat and carbohydrates. A flat sheet contains the arrows of pellets, grain and the third sack. The best that the keeper can mix lies in the sheet, at 36 grams of carbohydrates. The ration is a point straight above it, 14 grams higher.")
    s = _Space(f, 220, 300, 5.2, ex=(0.98, 0.10), ey=(-0.55, 0.36), ez=(0.0, -1.0))
    k = 2.4  # the fat axis is stretched, so that the sheet can be seen
    q = lambda p, t, c: (p, k * t, c)
    s.axes(66, 44, 50, ("", "fat", "carbohydrates"))
    f.text(s.P(66, 0, 0)[0], s.P(66, 0, 0)[1] - 14, "protein", "ink", 13)
    s.area([q(0, 0, 0), q(46, 18.4, 9.2), q(46 + 12, 18.4 + 6, 9.2 + 42), q(12, 6, 42)], "path")
    s.area([q(0, 0, 0), q(46, 18.4, 9.2), q(46 + 12, 18.4 + 6, 9.2 + 42), q(12, 6, 42)], "path")
    for vec, name, colour, dx, dy in (((30, 12, 6), "pellets", "path", 40, 6), ((12, 6, 42), "grain", "done", -32, -4), ((36, 15, 27), "“Complete”", "warn", 6, 26)):
        s.seg((0, 0, 0), q(*vec), colour, 2.8, arrow=True)
        s.label(q(*vec), name, colour, 13.5, dx=dx, dy=dy, bold=True)
    s.dot(q(48, 20, 36), "ink", 5.5)
    s.dot(q(48, 20, 50), "active", 6)
    s.seg(q(48, 20, 36), q(48, 20, 50), "active", 2, dash=True)
    s.label(q(48, 20, 50), "the ration", "active", 14, "start", dx=11, dy=-6, bold=True)
    s.label(q(48, 20, 43), "14 g short", "active", 13, "start", dx=10)
    s.label(q(48, 20, 36), "always ends here", "ink", 13, "start", dx=11, dy=4)
    return f


@figure("vs-grid")
def _():
    f = Fig(700, 350, "A slanted net of two families of parallel lines, along the arrow u to the right and slightly up, and along the arrow v upwards and slightly left. A walk of two steps along u and three along v ends at the marked point.")
    ax = _plane(f, (40, 14, 620, 322), (-4.2, 8.2), (-1.24, 5.2), 0)
    u, v = (1.9, 0.5), (-0.5, 1.25)
    for i in range(-6, 8):
        for (p, q) in ((u, v), (v, u)):
            a = (i * p[0] - 9 * q[0], i * p[1] - 9 * q[1])
            b = (i * p[0] + 9 * q[0], i * p[1] + 9 * q[1])
            pts = [(a[0] + (b[0] - a[0]) * t / 400, a[1] + (b[1] - a[1]) * t / 400) for t in range(401)]
            pts = [r for r in pts if -4.2 <= r[0] <= 8.2 and -1.24 <= r[1] <= 5.2]
            if len(pts) > 2:
                ax.seg(*pts[0], *pts[-1], "muted", 1)
    t = (2 * u[0], 2 * u[1])
    e = (t[0] + 3 * v[0], t[1] + 3 * v[1])
    ax.seg(0, 0, *t, "path", 2, dash=True)
    ax.seg(*t, *e, "done", 2.4, dash=True)
    _arrow(ax, *u, "path", "u", dx=-14, dy=20, width=3)
    _arrow(ax, *v, "done", "v", dx=-16, dy=0, width=3)
    ax.dot(*e, "active")
    ax.label(*e, "2 steps along u, 3 along v", "active", 14, "start", dx=12, dy=-10, bold=True)
    ax.dot(0, 0, "ink")
    ax.label(0, 0, "0", "ink", 14, dx=-12, dy=14, bold=True)
    return f


@figure("vs-span")
def _():
    f = Fig(700, 270, "Three pictures of the plane. One arrow: only the points of one line can be reached. Two arrows in different directions: the whole plane is shaded. Two arrows on the same line: again only the line.")
    for k, (head, vecs) in enumerate((("one arrow", [(1.6, 0.9)]), ("a second direction", [(1.6, 0.9), (-0.7, 1.5)]), ("a second arrow, same line", [(1.6, 0.9), (-1.2, -0.675)]))):
        if k == 1:
            f.rect(18 + 228 * k, 44, 208, 208, "done", "done", 0)
        ax = _plane(f, (18 + 228 * k, 44, 208, 208), (-3, 3), (-3, 3), 1)
        if k != 1:
            ax.seg(-3, -3 * 0.9 / 1.6, 3, 3 * 0.9 / 1.6, "done", 5)
        for (x, y), c in zip(vecs, ("path", "warn")):
            _arrow(ax, x, y, c, width=3.2)
        f.text(18 + 228 * k + 104, 18, head, "ink", 13.5, bold=True)
    return f


@figure("vs-mix")
def _():
    f = Fig(700, 290, "Three pictures. Left: the wedge between two arrows is shaded. Middle: a segment joins the tips of two arrows, and a point at three tenths of the way is marked. Right: the triangle between the tips of three arrows is shaded.")
    heads = ("0 or more", "together 1", "together 1, three things")
    for k in range(3):
        x0 = 18 + 228 * k
        ax = _plane(f, (x0, 46, 208, 208), (-0.6, 5.4), (-0.6, 5.4), 0)
        f.text(x0 + 104, 20, heads[k], "ink", 13.5, bold=True)
        a, b, c = (4.4, 1.0), (1.2, 3.8), (4.3, 4.4)
        if k == 0:
            ax.area([(0, 0), (5.4, 5.4 * a[1] / a[0]), (5.4, 5.4), (5.4 * b[0] / b[1], 5.4)], "done")
        if k == 1:
            ax.seg(*a, *b, "done", 4)
            m = (a[0] + 0.3 * (b[0] - a[0]), a[1] + 0.3 * (b[1] - a[1]))
            ax.dot(*m, "active")
            ax.label(*m, "0.7 and 0.3", "active", 13, "start", dx=9, dy=-9, bold=True)
        if k == 2:
            ax.area([a, b, c], "done")
            ax.area([a, b, c], "done")
        _arrow(ax, *a, "path", "a", dx=10, dy=12)
        _arrow(ax, *b, "path", "b", dx=-14, dy=-4)
        if k == 2:
            _arrow(ax, *c, "path", "c", dx=12, dy=-6)
    return f


def _tiles(f, x, y, size, values):
    """A small grey picture: rows of values from 0 (white) to 1 (dark), each with its number."""
    for r, row in enumerate(values):
        for c, v in enumerate(row):
            f.out.append(f'<rect x="{x + c * size}" y="{y + r * size}" width="{size}" height="{size}" class="f-solid-ink" opacity="{0.08 + 0.72 * v:.3f}"/>')
            f.rect(x + c * size, y + r * size, size, size, "muted", None, 0.8)


@figure("vs-picture")
def _():
    f = Fig(700, 250, "Three small pictures of five by five points. The first shows a dark cross, the second a dark ring. The third is their mixture: the cross is seven tenths as dark, the ring three tenths, and where both are dark the point is fully dark.")
    cross = [[1 if r == 2 or c == 2 else 0 for c in range(5)] for r in range(5)]
    ring = [[1 if r in (0, 4) or c in (0, 4) else 0 for c in range(5)] for r in range(5)]
    both = [[0.7 * cross[r][c] + 0.3 * ring[r][c] for c in range(5)] for r in range(5)]
    for x, name, pic, size in ((44, "a", cross, 32), (268, "b", ring, 32), (492, "0.7 a + 0.3 b", both, 32)):
        _tiles(f, x, 20, size, pic)
        f.text(x + 80, 204, name, "ink", 15, bold=True)
    f.text(236, 100, "and", "muted", 14)
    f.text(460, 100, "give", "muted", 14)
    f.text(350, 236, "1 where both are dark, 0.7 or 0.3 where only one is, 0 where none is", "ink", 13)
    return f


@figure("vs-jets")
def _():
    f = Fig(480, 330, "Three arrows from one point: one to the right with the length 4, one up and to the left, one down and to the left. They cut the plane into three wedges. The wanted push (1, 3) lies in the wedge between the first and the second.")
    ax = _plane(f, (30, 10, 420, 310), (-4.2, 5.4), (-3.55, 3.55), 1)
    for w, colour in (([(0, 0), (5.4, 0), (5.4, 3.55), (-2.367, 3.55)], "path"), ([(0, 0), (-2.367, 3.55), (-4.2, 3.55), (-4.2, -3.55), (-2.367, -3.55)], "done"), ([(0, 0), (-2.367, -3.55), (5.4, -3.55), (5.4, 0)], "compare")):
        ax.area(w, colour)
    for (x, y), name, dx, dy in (((4, 0), "(4, 0)", 0, -16), ((-2, 3), "(−2, 3)", -36, 4), ((-2, -3), "(−2, −3)", -40, -4)):
        _arrow(ax, x, y, "ink", name, dx=dx, dy=dy, width=3)
    _arrow(ax, 1, 3, "active", "(1, 3)", dx=30, dy=0, width=2.6)
    return f


@figure("vs-almost")
def _():
    f = Fig(700, 300, "Two arrows with almost the same direction. To reach a point that lies a little beside their common line, a walk goes far along the first arrow and then back along the second. For a point on the other side of the line the walk goes back along the first and far along the second.")
    for k, (t, name) in enumerate((((3.0, 1.89), "a few guests more"), ((3.0, 1.17), "a few guests less"))):
        x0 = 14 + 344 * k
        ax = _plane(f, (x0, 40, 328, 246), (-4.2, 9.2), (-3.5, 6.55), 0)
        u, v = (2.0, 1.06), (2.0, 0.94)
        d = u[0] * v[1] - u[1] * v[0]
        a, b = (t[0] * v[1] - t[1] * v[0]) / d, (u[0] * t[1] - u[1] * t[0]) / d
        ax.seg(0, 0, a * u[0], a * u[1], "path", 2.2, dash=True)
        ax.seg(a * u[0], a * u[1], *t, "done", 2.2, dash=True)
        _arrow(ax, *u, "path", width=3.2)
        _arrow(ax, *v, "done", width=3.2)
        ax.dot(*t, "active")
        ax.label(*t, "target", "active", 13.5, dx=-20 if k == 0 else 16, dy=-20 if k == 0 else -16, bold=True)
        f.text(x0 + 164, 18, name, "ink", 14, bold=True)
        ax.label(4.4, -2.7, f"amounts {show(a)} and {show(b)}", "ink", 13.5, bold=True)
    return f


@figure("vs-lattice")
def _():
    f = Fig(560, 400, "A board of fields. The fields that the token can reach are marked. The two jumps (3, 1) and (1, 2) span a slanted tile that is shaded.")
    ax = _plane(f, (20, 14, 520, 372), (-4.3, 9.7), (-3.3, 6.7), 0)
    for x in range(-4, 10):
        for y in range(-3, 7):
            hit = (2 * x - y) % 5 == 0
            f.dot(ax.X(x), ax.Y(y), "active" if hit else "muted", 6 if hit else 2.4)
    ax.area([(0, 0), (3, 1), (4, 3), (1, 2)], "path")
    ax.area([(0, 0), (3, 1), (4, 3), (1, 2)], "path")
    ax.seg(3, 1, 4, 3, "muted", 1.2)
    ax.seg(1, 2, 4, 3, "muted", 1.2)
    _arrow(ax, 3, 1, "path", "(3, 1)", dx=26, dy=12, width=3)
    _arrow(ax, 1, 2, "done", "(1, 2)", dx=-26, dy=-10, width=3)
    ax.label(2, 1.5, "area 5", "ink", 13.5, bold=True)
    return f


@figure("vs-task")
def _():
    f = Fig(700, 320, "Four points that form a parallelogram: photo of a dog, photo of a lion, sketch of a dog, and the fourth corner, sketch of a lion. The arrow from the dog to the lion among the photos is repeated from the sketch of the dog, and leads to the fourth corner.")
    ax = _plane(f, (30, 10, 640, 300), (-0.6, 9), (-0.7, 3.8), 0)
    pre, dog, lion, sdog = (0, 0), (2.0, 1.1), (5.6, 0.7), (3.0, 2.9)
    slion = (sdog[0] + lion[0] - dog[0], sdog[1] + lion[1] - dog[1])
    ax.seg(*dog, *sdog, "muted", 1.4, dash=True)
    ax.seg(*lion, *slion, "muted", 1.4, dash=True)
    for p in (dog, lion, sdog):
        _arrow(ax, *p, "path", width=1.8)
    _arrow(ax, lion[0] - dog[0], lion[1] - dog[1], "done", "", *dog, width=3)
    _arrow(ax, lion[0] - dog[0], lion[1] - dog[1], "done", "", *sdog, width=3)
    ax.dot(*pre, "ink")
    ax.label(*pre, "pre-trained", "ink", 13.5, "start", dx=-10, dy=20, bold=True)
    for p, name, dx, dy, c in ((dog, "photo, dog", 14, 20, "path"), (lion, "photo, lion", 54, 4, "path"), (sdog, "sketch, dog", -10, -18, "path"), (slion, "sketch, lion", 0, -18, "active")):
        ax.dot(*p, c)
        ax.label(*p, name, c, 14, dx=dx, dy=dy, bold=True)
    return f


# -- 12.2 dot product, length and projection -----------------------------------


@figure("dp-codes")
def _():
    f = Fig(700, 484, "Three rows of eight bars. Above, the numbers that the phone hears: 2, 0, 4, 6, minus 6, minus 4, 0, minus 2. In the middle these numbers times the pattern of A: all bars point upwards, the sum is 24. Below, times the pattern of C: bars up and down cancel, the sum is 0.")
    r = (2, 0, 4, 6, -6, -4, 0, -2)
    pats = (None, (1, 1, 1, 1, -1, -1, -1, -1), (1, -1, 1, -1, 1, -1, 1, -1))
    names = ("what the phone hears", "times pattern A", "times pattern C")
    sums = ("", "sum 24", "sum 0")
    for k, pat in enumerate(pats):
        y0 = (88, 262, 410)[k]
        u = 9.0
        f.text(24, y0 - 62, names[k], "ink", 14, "start", True)
        f.line(24, y0, 560, y0, "muted", 1.2)
        for i, v in enumerate(r):
            w = v * (pat[i] if pat else 1)
            x = 40 + 66 * i
            colour = "path" if k == 0 else ("done" if w > 0 else "warn")
            if w:
                f.rect(x, y0 - max(w, 0) * u, 34, abs(w) * u, colour, colour, 1)
            f.text(x + 17, y0 - w * u + (-9 if w >= 0 else 12), show(w).replace("-", "−"), "ink", 12)
        f.text(596, y0, sums[k], "done" if k == 1 else "ink", 16, "start", True)
    return f


@figure("dp-box")
def _():
    f = Fig(560, 330, "A box that is 3 wide, 4 deep and 12 high, lying on its side for the drawing. The diagonal of the floor is 5. The long diagonal through the box is 13.")
    s = _Space(f, 214, 292, 21, ex=(1.0, 0.16), ey=(0.62, -0.42), ez=(0.0, -1.0))
    a, b, c = 5.0, 6.6, 11.0   # drawn sizes; the numbers in the picture are 3, 4 and 12
    P = lambda i, j, k: (a * i, b * j, c * k)
    s.area([P(0, 0, 0), P(1, 0, 0), P(1, 1, 0), P(0, 1, 0)], "path")
    for p, q in ((P(0, 1, 0), P(1, 1, 0)), (P(0, 0, 0), P(0, 1, 0)), (P(0, 1, 0), P(0, 1, 1))):
        s.seg(p, q, "muted", 1.2, dash=True)
    for p, q in ((P(0, 0, 0), P(1, 0, 0)), (P(1, 0, 0), P(1, 1, 0)), (P(1, 1, 0), P(1, 1, 1)), (P(1, 0, 0), P(1, 0, 1)), (P(0, 0, 0), P(0, 0, 1)), (P(0, 0, 1), P(1, 0, 1)), (P(1, 0, 1), P(1, 1, 1)), (P(1, 1, 1), P(0, 1, 1)), (P(0, 1, 1), P(0, 0, 1))):
        s.seg(p, q, "ink", 1.4)
    s.seg(P(0, 0, 0), P(1, 1, 0), "path", 2.8)
    s.seg(P(1, 1, 0), P(1, 1, 1), "done", 2.8)
    s.seg(P(0, 0, 0), P(1, 1, 1), "active", 3)
    s.label(P(0.5, 0, 0), "3", "ink", 15, dx=-2, dy=16)
    s.label(P(1, 0.5, 0), "4", "ink", 15, dx=12, dy=12)
    s.label(P(1, 1, 0.5), "12", "done", 15, "start", dx=9, bold=True)
    s.label(P(0.62, 0.62, 0), "5", "path", 15, dx=2, dy=15, bold=True)
    s.label(P(0.5, 0.5, 0.5), "13", "active", 16, dx=-17, dy=-8, bold=True)
    return f


@figure("dp-plane")
def _():
    f = Fig(620, 300, "A tilted sheet that stands for a plane in a space of any dimension. Two arrows a and b start at 0 in it and make the angle theta. The third side of the triangle is a minus b.")
    sheet = [(60, 210), (420, 268), (572, 88), (212, 30)]
    f.poly(sheet, "path", "path", 1.2, closed=True)
    o, a, b = (170, 200), (448, 196), (300, 84)
    f.line(*o, *a, "path", 3, arrow=True)
    f.line(*o, *b, "done", 3, arrow=True)
    f.line(*b, *a, "active", 2.4, dash=True, arrow=True)
    f.dot(*o, "ink", 4.5)
    f.arc(o[0], o[1], 52, 0, 42, "ink", 1.6)
    f.text(236, 180, "θ", "ink", 16, bold=True)
    f.text(154, 206, "0", "ink", 14)
    f.text(462, 204, "a", "path", 16, "start", True)
    f.text(296, 68, "b", "done", 16, bold=True)
    f.text(392, 132, "a − b", "active", 15, "start", True)
    return f


@figure("dp-foot")
def _():
    f = Fig(660, 345, "A line through 0 along b. The arrow a ends beside it. From the tip of a the rest falls at right angles onto the line, at the point t times b.")
    ax = _plane(f, (20, 10, 620, 325), (-1.2, 9.0), (-1.0, 4.346), 0)
    import math as m
    d = (m.cos(m.radians(14)), m.sin(m.radians(14)))
    nrm = (-d[1], d[0])
    L = lambda s, h=0.0: (s * d[0] + h * nrm[0], s * d[1] + h * nrm[1])
    ax.seg(*L(-1.0), *L(8.8), "muted", 1.3)
    a = L(6.3, 2.35)
    foot = L(6.3)
    ax.seg(*foot, *a, "warn", 2.4, dash=True)
    q = 0.26
    ax.seg(*L(6.3 - q), *L(6.3 - q, q), "ink", 1.3)
    ax.seg(*L(6.3 - q, q), *L(6.3, q), "ink", 1.3)
    ax.seg(0, 0, *foot, "active", 5)
    _arrow(ax, *a, "path", "a", dx=2, dy=-14, width=3, size=16)
    _arrow(ax, *L(2.6), "done", "b", dx=2, dy=19, width=3, size=16)
    ax.dot(*foot, "active")
    ax.label(*foot, "t · b, the projection", "active", 14, "start", dx=8, dy=20, bold=True)
    ax.label(*L(6.3, 1.2), "the rest", "warn", 14, "start", dx=10, dy=0, bold=True)
    ax.dot(0, 0, "ink")
    ax.label(0, 0, "0", "ink", 14, dx=-8, dy=16)
    return f


@figure("dp-net")
def _():
    f = Fig(700, 330, "Two nets with the same point. Left: right-angled streets, the shadows of the point on the two arrows end exactly where the walk turns. Right: slanted streets, the shadow on each arrow reaches farther than the step of the walk.")
    import math as m
    p = (3.3, 2.5)
    for k, (head, v) in enumerate((("right angles: shadow = step", (0.0, 1.0)), ("slanted: shadow is not the step", (m.cos(m.radians(58)), m.sin(m.radians(58)))))):
        x0 = 20 + 350 * k
        f.text(x0 + 155, 20, head, "ink", 14, bold=True)
        ax = _plane(f, (x0, 36, 310, 284), (-0.6, 5.0), (-0.7, 4.43), 0)
        u = (1.0, 0.0)
        det = u[0] * v[1] - u[1] * v[0]
        A = (p[0] * v[1] - p[1] * v[0]) / det
        B = (u[0] * p[1] - u[1] * p[0]) / det
        for i in range(-6, 9):
            for q, r in ((u, v), (v, u)):
                pts = [(i * q[0] + r[0] * t / 40, i * q[1] + r[1] * t / 40) for t in range(-400, 401)]
                pts = [z for z in pts if -0.6 <= z[0] <= 5.0 and -0.7 <= z[1] <= 4.43]
                if len(pts) > 2:
                    ax.seg(*pts[0], *pts[-1], "muted", 0.8)
        sh = p[0] * v[0] + p[1] * v[1]
        ax.seg(0, 0, 4.7, 0, "muted", 1.6)
        ax.seg(0, 0, 4.6 * v[0], 4.3 * v[1], "muted", 1.6)
        ax.seg(*p, p[0], 0, "warn", 1.8, dash=True)
        ax.seg(*p, sh * v[0], sh * v[1], "warn", 1.8, dash=True)
        ax.seg(A * u[0], 0, *p, "done", 2.6)
        ax.seg(0, 0, A * u[0], 0, "path", 5)
        if k:
            ax.dot(p[0], 0, "warn", hollow=True)
            ax.label(p[0], 0, "shadow", "warn", 13, dx=4, dy=17, bold=True)
            ax.label(A, 0, "step", "path", 13, dx=-24, dy=17, bold=True)
            ax.dot(sh * v[0], sh * v[1], "warn", hollow=True)
            ax.dot(A, 0, "path")
        else:
            ax.dot(p[0], 0, "path")
            ax.label(p[0], 0, "step and shadow", "path", 13, dx=-36, dy=17, bold=True)
            ax.dot(0, p[1], "done")
        ax.dot(*p, "active")
        ax.dot(0, 0, "ink")
    return f


@figure("dp-angles")
def _():
    f = Fig(680, 330, "Three curves over the angles from 0 to 180 degrees. For lists of 3 numbers a wide low hill. For 30 numbers a narrower one around 90 degrees. For 1,000 numbers a thin needle at 90 degrees.")
    ax = _panel(f, (30, 40, 620, 252), (0, 180), (0, 1.06), 0, xs=(0, 30, 60, 90, 120, 150, 180), fx=lambda v: f"{v:g}°")
    import math as m
    for n, colour, dx, dy, at in ((3, "path", 0, -14, 38), (30, "done", 0, 0, 74), (1000, "active", 0, 0, 90)):
        ax.plot(lambda t, n=n: m.sin(m.radians(t)) ** (n - 2) if 0 < t < 180 else 0.0, colour, 2.6, domain=(0.01, 179.99), samples=1600)
    ax.label(34, 0.72, "3 numbers", "path", 14, "end", bold=True)
    ax.label(112, 0.62, "30 numbers", "done", 14, "start", dx=8, bold=True)
    ax.label(92.5, 1.0, "1,000 numbers", "active", 14, "start", dx=8, dy=-6, bold=True)
    f.text(340, 322, "angle between two random lists (each curve drawn to the same height)", "muted", 13)
    return f


@figure("dp-bore")
def _():
    f = Fig(640, 330, "A drill hole runs from the rig down to the right. The end of a gallery lies above it. The shortest way from the hole to the gallery is 53.9 metres and starts at a drilling length of 240 metres.")
    import math as m
    sc = 1.95
    down = m.radians(27)
    d = (m.cos(down), m.sin(down))
    o = (60, 60)
    P = lambda s, h=0.0: (o[0] + sc * (s * d[0] + h * d[1]), o[1] + sc * (s * d[1] - h * d[0]))
    f.line(20, 60, 620, 60, "muted", 1.4)
    f.text(612, 46, "ground", "muted", 13, "end")
    f.poly([(48, 60), (60, 26), (72, 60)], "ink", None, 1.8)
    f.text(82, 34, "rig", "ink", 14, "start")
    f.line(*P(0), *P(290), "path", 3.2, arrow=True)
    foot, g = P(240), P(240, 53.85)
    f.line(*foot, *g, "warn", 2.4, dash=True)
    a, b, c = P(231), P(231, 9), P(240, 9)
    f.line(*a, *b, "ink", 1.3)
    f.line(*b, *c, "ink", 1.3)
    f.rect(g[0], g[1] - 9, 620 - g[0], 18, "new", "new", 1.2)
    f.dot(*g, "new", 5)
    f.dot(*foot, "active", 5)
    f.text(g[0] + 44, g[1] - 22, "flooded gallery", "new", 14, "middle", True)
    mid = P(240, 27)
    f.text(mid[0] + 12, mid[1] + 4, "53.9 m", "warn", 14, "start", True)
    h = P(120, -12)
    f.text(h[0] - 8, h[1] + 8, "240 m of drilling", "path", 14, "end", True)
    return f


@figure("dp-wind")
def _():
    f = Fig(700, 370, "Two pictures of a wind meter with an arm to the east and an arm along (0.6, 0.8). Left: the true wind (5, 7.5) with its shadows 5 and 9 on the arms. Right: the shadows added like steps give (10.4, 7.2), a much longer arrow.")
    v = (0.6, 0.8)
    for k, head in enumerate(("the wind and its two shadows", "the two shadows added")):
        x0 = 10 + 330 * k
        w = 310 if k == 0 else 350
        f.text(x0 + w / 2, 18, head, "ink", 14, bold=True)
        ax = _plane(f, (x0, 34, w, 326), (-1.0, -1.0 + w / 26.5), (-1.4, -1.4 + 326 / 26.5), 0)
        ax.seg(0, 0, 9.8, 0, "muted", 1.3)
        ax.seg(0, 0, 6.6, 8.8, "muted", 1.3)
        if k == 0:
            ax.seg(5, 7.5, 5, 0, "warn", 1.8, dash=True)
            ax.seg(5, 7.5, 5.4, 7.2, "warn", 1.8, dash=True)
            ax.seg(0, 0, 5, 0, "path", 5)
            ax.seg(0, 0, 5.4, 7.2, "done", 5)
            _arrow(ax, 5, 7.5, "active", "", width=3)
            ax.label(5, 7.5, "wind (5, 7.5)", "active", 14, "end", dx=-6, dy=-10, bold=True)
            ax.label(2.5, 0, "5", "path", 15, dy=17, bold=True)
            ax.label(4.0, 4.6, "9", "done", 15, "start", dx=8, dy=4, bold=True)
        else:
            ax.seg(0, 0, 5, 0, "path", 5)
            ax.seg(5, 0, 10.4, 7.2, "done", 3, dash=True)
            ax.seg(0, 0, 5.4, 7.2, "done", 5)
            _arrow(ax, 10.4, 7.2, "warn", "", width=3)
            ax.label(10.4, 7.2, "(10.4, 7.2)", "warn", 14, dx=-14, dy=-14, bold=True)
            ax.label(2.5, 0, "5", "path", 15, dy=17, bold=True)
            ax.label(7.7, 3.6, "9", "done", 15, "start", dx=10, dy=4, bold=True)
        ax.dot(0, 0, "ink")
    return f


@figure("dp-methane")
def _():
    f = Fig(420, 350, "A cube with its centre marked. Four bonds run from the centre to four corners, no two of them joined by an edge of the cube.")
    s = _Space(f, 214, 172, 100, ex=(-0.42, 0.30), ey=(0.92, 0.12), ez=(0.0, -1.0))
    import itertools
    pts = list(itertools.product((-1, 1), repeat=3))
    for p in pts:
        for q in pts:
            if p < q and sum(a != b for a, b in zip(p, q)) == 1:
                s.seg(p, q, "muted", 1.2, dash=(-1, -1, -1) in (p, q))
    for p in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)):
        s.seg((0, 0, 0), p, "path", 4)
        x, y = s.P(*p)
        f.circle(x, y, 13, "done", "done", 1.8)
        f.text(x, y + 1, "H", "ink", 13, bold=True)
    x, y = s.P(0, 0, 0)
    f.circle(x, y, 16, "ink", "active", 1.8)
    f.text(x, y + 1, "C", "ink", 14, bold=True)
    return f


@figure("dp-weight")
def _():
    f = Fig(620, 300, "A spiral of steps. The arrow v starts short. Every step is at right angles to the present arrow and has the same length, so the arrow becomes longer and the turns become smaller.")
    import math as m
    sc, o = 62, (330, 262)
    P = lambda q: (o[0] + sc * q[0], o[1] - sc * q[1])
    v = (2.1, 0.0)
    pts = [v]
    for _ in range(5):
        L = m.hypot(*v)
        v = (v[0] - 1.35 * v[1] / L, v[1] + 1.35 * v[0] / L)
        pts.append(v)
    for k, q in enumerate(pts):
        f.line(*o, *P(q), "path" if k in (0, len(pts) - 1) else "muted", 2.6 if k in (0, len(pts) - 1) else 1.2, arrow=k in (0, len(pts) - 1))
    for a, b in zip(pts, pts[1:]):
        f.line(*P(a), *P(b), "warn", 2.6, arrow=True)
    f.dot(*o, "ink", 4.5)
    f.text(P(pts[0])[0] - 40, o[1] + 17, "v at the start", "path", 14, bold=True)
    f.text(P(pts[-1])[0] + 22, P(pts[-1])[1] + 52, "v after five steps", "path", 14, "end", True)
    return f


# -- 12.3 lines, planes and the cross product -----------------------------------


@figure("cp-sail")
def _():
    f = Fig(640, 440, "A triangular sail between two hooks in the wall of a house and one hook on a post. Under it, on the ground, its shadow. A lamp on a pole ends just under the cloth.")
    s = _Space(f, 250, 306, 57, ex=(0.92, 0.10), ey=(-0.45, 0.42), ez=(0.0, -1.0))
    A, B, C = (0, 0, 4.5), (4, 0, 4), (2, 4, 2.25)
    low = lambda p: (p[0], p[1], 0)
    s.area([(-1.2, 0, 0), (5.4, 0, 0), (5.4, 0, 5.1), (-1.2, 0, 5.1)], "muted")
    s.area([low(A), low(B), low(C)], "path")
    s.seg((-1.2, 0, 0), (5.4, 0, 0), "muted", 1.4)
    s.seg(low(C), C, "ink", 3)
    for p in (A, B):
        s.seg(p, low(p), "muted", 1.1, dash=True)
    lamp = (3, 1, 3.5)
    s.seg(low(lamp), lamp, "ink", 2.4)
    s.area([A, B, C], "active", 1.6)
    s.dot(lamp, "warn", 6)
    s.label(lamp, "lamp", "warn", 14, "end", dx=-11, dy=-4, bold=True)
    for p, n, dx, dy in ((A, "A", -14, -6), (B, "B", 15, -4), (C, "C", -15, -4)):
        s.dot(p, "ink", 4.5)
        s.label(p, n, "ink", 15, dx=dx, dy=dy, bold=True)
    s.label((2.0, 1.4, 0), "shadow", "path", 14, dx=-10, dy=4, bold=True)
    s.label((5.4, 0, 5.1), "house wall", "muted", 13, "end", dx=-10, dy=16)
    return f


@figure("cp-pole")
def _():
    f = Fig(620, 376, "A tilted plane and a pole that stands at right angles to it, starting from 0. Three points of the plane are joined to the pole by lines at right angles. All three lines meet the pole at the same spot.")
    s = _Space(f, 214, 346, 56, ex=(0.96, 0.12), ey=(0.46, -0.32), ez=(0.0, -1.0))
    n = (0.26, -0.16, 0.95)
    k = math.sqrt(_dot3(n, n))
    n = tuple(q / k for q in n)
    p1 = _cross3((0, 1, 0), n)
    p1 = tuple(q / math.sqrt(_dot3(p1, p1)) for q in p1)
    p2 = _cross3(n, p1)
    foot = tuple(2.6 * q for q in n)
    at = lambda a, b: tuple(o + a * x + b * y for o, x, y in zip(foot, p1, p2))
    s.seg((0, 0, 0), foot, "ink", 2.4)
    s.area([at(-2.7, -2.0), at(3.2, -2.0), at(3.2, 2.4), at(-2.7, 2.4)], "path", 1.2)
    for a, b in ((2.0, -1.3), (-2.0, -0.7), (2.4, 1.4)):
        s.seg(at(a, b), foot, "active", 1.8, dash=True)
        s.dot(at(a, b), "active", 5.5)
    s.seg(foot, tuple(5.7 * q for q in n), "ink", 2.4, arrow=True)
    s.dot(foot, "warn", 6)
    s.dot((0, 0, 0), "ink", 4.5)
    s.label((0, 0, 0), "0", "ink", 14, dx=-14, dy=4)
    s.label(tuple(5.7 * q for q in n), "n", "ink", 16, dx=12, dy=-6, bold=True)
    s.label(foot, "the same spot for all", "warn", 14, "start", dx=26, dy=-34, bold=True)
    return f


@figure("cp-shadows")
def _():
    f = Fig(660, 424, "The sail in the corner of a room with its three shadows. On the floor 8 square metres, on the back wall 4 square metres, on the side wall 1 square metre.")
    s = _Space(f, 288, 300, 42, ex=(0.94, 0.10), ey=(-0.50, 0.42), ez=(0.0, -1.0))
    A, B, C = (0, 0, 4.5), (4, 0, 4), (2, 4, 2.25)
    x0, y0 = -2.2, -4.4
    s.area([(x0, y0, 0), (5.4, y0, 0), (5.4, y0, 4.9), (x0, y0, 4.9)], "muted")
    s.area([(x0, y0, 0), (x0, 5, 0), (x0, 5, 4.9), (x0, y0, 4.9)], "muted")
    for p, q in (((x0, y0, 0), (5.4, y0, 0)), ((x0, y0, 0), (x0, 5, 0)), ((x0, y0, 0), (x0, y0, 4.9))):
        s.seg(p, q, "muted", 1.4)
    floor = [(p[0], p[1], 0) for p in (A, B, C)]
    back = [(p[0], y0, p[2]) for p in (A, B, C)]
    side = [(x0, p[1], p[2]) for p in (A, B, C)]
    for pts, colour in ((floor, "path"), (back, "done"), (side, "new")):
        s.area(pts, colour, 1.4)
    s.area([A, B, C], "active", 1.8)
    s.label((2, 1.7, 0), "8", "path", 18, dy=6, bold=True)
    s.label((2.4, y0, 3.35), "4", "done", 18, dx=8, dy=-12, bold=True)
    s.label((x0, 1.4, 3.6), "1", "new", 17, dx=-26, dy=24, bold=True)
    s.label((2.2, 1.5, 3.5), "9", "active", 19, dx=0, dy=8, bold=True)
    f.text(646, 408, "areas in square metres", "muted", 13, "end")
    return f


@figure("cp-box")
def _():
    f = Fig(600, 340, "A slanted box over a floor with the edges u and v. The cross product stands upright on the floor. The third edge w leans, and its height is its shadow on the upright arrow.")
    s = _Space(f, 128, 266, 66, ex=(1.0, 0.10), ey=(0.55, -0.36), ez=(0.0, -1.0))
    u, v, w = (3.6, 0, 0), (0.5, 2.2, 0), (0.9, 0.35, 2.1)
    add = lambda *q: tuple(sum(c) for c in zip(*q))
    o = (0, 0, 0)
    s.area([o, u, add(u, v), v], "path")
    for p, q in ((v, add(u, v)), (v, add(v, w))):
        s.seg(p, q, "muted", 1.2, dash=True)
    for p, q in ((u, add(u, v)), (u, add(u, w)), (add(u, v), add(u, v, w)), (w, add(u, w)), (w, add(v, w)), (add(u, w), add(u, v, w)), (add(v, w), add(u, v, w))):
        s.seg(p, q, "muted", 1.3)
    s.seg(w, (0, 0, w[2]), "warn", 1.8, dash=True)
    s.seg(o, (0, 0, w[2]), "warn", 5)
    s.seg(o, (0, 0, 3.15), "active", 2.6, arrow=True)
    s.seg(o, u, "path", 3, arrow=True)
    s.seg(o, v, "done", 3, arrow=True)
    s.seg(o, w, "new", 3, arrow=True)
    s.label(u, "u", "path", 16, dx=4, dy=18, bold=True)
    s.label(v, "v", "done", 16, dx=16, dy=-2, bold=True)
    s.label(w, "w", "new", 16, dx=12, dy=-12, bold=True)
    s.label((0, 0, 3.15), "u × v", "active", 16, "start", dx=10, dy=4, bold=True)
    s.label((0, 0, 1.1), "height", "warn", 14, "end", dx=-10, bold=True)
    s.label((2.6, 1.1, 0), "area of the floor", "path", 13, dy=8)
    return f


@figure("cp-roof")
def _():
    f = Fig(660, 416, "A house with a roof that rises to the back. On the roof a solar panel and a pole. A ray of light touches the tip of the pole and ends on the panel. The shadow of the pole runs from its foot to this point.")
    s = _Space(f, 60, 352, 50, ex=(0.96, 0.10), ey=(0.40, -0.26), ez=(0.0, -0.86))
    roof = lambda x, y: (x, y, 3 + 0.5 * y)
    s.area([(0, 0, 0), (8, 0, 0), roof(8, 0), roof(0, 0)], "muted", 1.2)
    s.area([(8, 0, 0), (8, 6, 0), roof(8, 6), roof(8, 0)], "muted", 1.2)
    s.area([roof(0, 0), roof(8, 0), roof(8, 6), roof(0, 6)], "path", 1.4)
    s.area([roof(1, 2), roof(3, 2), roof(3, 5), roof(1, 5)], "done", 1.6)
    foot, tip, spot = roof(5, 1), (5, 1, 7), roof(2.2, 2.4)
    s.seg((5 + 1.4, 1 - 0.7, 7 + 1.4), tip, "active", 1.8, dash=True)
    s.seg(tip, spot, "active", 1.8, dash=True, arrow=True)
    s.seg(foot, spot, "ink", 5)
    s.seg(foot, tip, "warn", 3.4)
    s.dot(tip, "warn", 5)
    s.dot(spot, "active", 5)
    s.label(roof(2, 4.1), "panel", "done", 14, dx=6, dy=0, bold=True)
    s.label((5, 1, 5.6), "pole", "warn", 14, "start", dx=9, bold=True)
    s.label((5 + 1.4, 1 - 0.7, 7 + 1.4), "light", "active", 14, "start", dx=8, dy=2, bold=True)
    s.label(roof(3.9, 1.5), "shadow", "ink", 13, "end", dx=-4, dy=16)
    s.label((4, 0, 1.4), "house", "muted", 14)
    return f


@figure("cp-cables")
def _():
    f = Fig(400, 390, "Two straight lines in space, a level power line and a rising cable. A dashed upright line of 27 metres joins them where they cross on the map. A much shorter line of 9 metres joins the two nearest points, some way back.")
    s = _Space(f, 12, 296, 9.0, ex=(0.9, 0.2), ey=(-0.35, 0.35), ez=(0.0, -1.0))
    P = lambda t: (t, t, 30)
    Q = lambda t: (31 + t, 4 + 2 * t, 3 + 2 * t)
    s.seg(P(4), P(68), "path", 3)
    s.seg(Q(-1), Q(30), "done", 3)
    s.seg(P(58), Q(27), "active", 2, dash=True)
    s.seg(P(40), Q(15), "warn", 3.2)
    for p, c in ((P(58), "active"), (Q(27), "active"), (P(40), "warn"), (Q(15), "warn")):
        s.dot(p, c, 5)
    s.label((58, 58, 43), "27 m", "active", 15, "start", dx=9, bold=True)
    s.label((43, 37, 31.5), "9 m", "warn", 15, "middle", dx=-6, dy=-14, bold=True)
    s.label(P(14), "power line", "path", 14, "start", dx=14, dy=-6, bold=True)
    s.label(Q(0), "cable car", "done", 14, "end", dx=-10, dy=2, bold=True)
    return f


@figure("cp-drones")
def _():
    f = Fig(660, 380, "Two straight paths seen from above, with a dot for every second. They cross at a point that the first drone reaches after 8 seconds and the second after 6 seconds.")
    ax = _panel(f, (46, 14, 590, 326), (-4, 72), (-24, 18 + 0.0), 10, xs=(0, 20, 40, 60), ys=(-20, -10, 0, 10))
    one = lambda t: (6 * t, 2 * t)
    two = lambda t: (60 - 2 * t, -20 + 6 * t)
    ax.seg(*one(0), *one(8.9), "path", 2.4, arrow=True)
    ax.seg(*two(0), *two(6.3), "done", 2.4, arrow=True)
    for t in range(0, 9):
        ax.dot(*one(t), "path")
    for t in range(0, 7):
        ax.dot(*two(t), "done")
    ax.dot(48, 16, "warn")
    ax.label(*one(0), "0 s", "path", 13, dx=2, dy=17)
    ax.label(*one(4), "4 s", "path", 13, dx=4, dy=17)
    ax.label(*two(0), "0 s", "done", 13, "start", dx=10)
    ax.label(*two(3), "3 s", "done", 13, "start", dx=10)
    ax.label(48, 16, "second drone after 6 s, first after 8 s", "warn", 14, "end", dx=-14, dy=-6, bold=True)
    ax.label(17, 5.7, "first drone", "path", 14, dx=-6, dy=-18, bold=True)
    ax.label(*two(1.5), "second drone", "done", 14, "start", dx=12, bold=True)
    return f


@figure("cp-seam")
def _():
    f = Fig(680, 330, "Two pictures along the ray, which is a small point. Left: the point is inside a triangle, and lines from it to the corners cut the triangle into three parts U, V and W. Right: two triangles with a common edge, and the point almost on this edge.")
    A, B, C, o = (70, 272), (300, 224), (150, 54), (170, 186)
    f.text(180, 16, "inside", "ink", 14, bold=True)
    for p, q, colour, name, at in ((B, C, "path", "U", (212, 158)), (C, A, "done", "V", (126, 172)), (A, B, "new", "W", (178, 229))):
        f.poly([p, q, o], colour, colour, 1, closed=True)
        f.text(*at, name, colour, 17, bold=True)
    f.poly([A, B, C], "ink", None, 2.2, closed=True)
    f.dot(*o, "warn", 5.5)
    for p, n, dx, dy in ((A, "A′", -14, 10), (B, "B′", 16, 8), (C, "C′", -22, 4)):
        f.text(p[0] + dx, p[1] + dy, n, "ink", 15, bold=True)
    A, B, C, E = (440, 270), (560, 56), (392, 96), (650, 226)
    f.text(500, 16, "on the seam", "ink", 14, bold=True)
    f.poly([A, B, C], "path", "path", 1.6, closed=True)
    f.poly([A, B, E], "done", "done", 1.6, closed=True)
    f.line(*A, *B, "ink", 3)
    r = (504.5, 158)
    f.dot(*r, "warn", 5.5)
    f.text(A[0] - 6, A[1] + 18, "A′", "ink", 15, bold=True)
    f.text(B[0] + 4, B[1] - 14, "B′", "ink", 15, bold=True)
    f.text(446, 138, "p − q", "path", 16, bold=True)
    f.text(580, 180, "q − p", "done", 16, bold=True)
    return f


# -- 12.4 matrices as machines ---------------------------------------------------

_LETTER = ((0, 0), (1, 0), (1, 2), (2, 2), (2, 3), (1, 3), (1, 4), (3, 4), (3, 5), (0, 5))


def _go(m, p):
    """A 2 by 2 matrix, written row by row, times a point."""
    return (m[0][0] * p[0] + m[0][1] * p[1], m[1][0] * p[0] + m[1][1] * p[1])


def _letter(ax, m, colour, size=1.0, width=1.6):
    """The letter F after the machine m."""
    ax.f.poly([(ax.X(x), ax.Y(y)) for x, y in (_go(m, (size * a, size * b)) for a, b in _LETTER)], colour, colour, width, closed=True)


def _net(ax, m, i0, i1, j0, j1, colour="muted", width=0.9):
    """The square net from i0 to i1 and j0 to j1 after the machine m."""
    for i in range(i0, i1 + 1):
        ax.seg(*_go(m, (i, j0)), *_go(m, (i, j1)), colour, width)
    for j in range(j0, j1 + 1):
        ax.seg(*_go(m, (i0, j)), *_go(m, (i1, j)), colour, width)


@figure("mm-window")
def _():
    f = Fig(620, 316, "Two panes of glass. In the left one an F that leans to the right, as seen from the street. In the right one the same letter from inside the shop: the F is mirrored and leans to the left.")
    for x, name, m in ((20, "seen from the street", ((1, 0.2), (0, 1))), (330, "seen from inside the shop", ((-1, -0.2), (0, 1)))):
        f.rect(x, 36, 270, 262, "muted", None, 2, r=4)
        f.text(x + 135, 18, name, "ink", 14, bold=True)
        s = -2 if m[0][0] > 0 else 2
        pts = [(x + 135 + 40 * (a + s), 268 - 40 * b) for a, b in (_go(m, p) for p in _LETTER)]
        f.poly(pts, "path" if m[0][0] > 0 else "new", "path" if m[0][0] > 0 else "new", 1.8, closed=True)
    return f


@figure("mm-grid")
def _():
    f = Fig(660, 372, "Left a square net with the letter F, right the slanted net after the machine. The corner of the letter is three steps along the first arrow and five along the second in both nets.")
    keep, m = ((1, 0), (0, 1)), ((-1, -0.2), (0, 1))
    for x, w, xr, t in ((14, 272, (-1.2, 5.6), keep), (320, 326, (-6.3, 1.85), m)):
        ax = _plane(f, (x, 26, w, 330), xr, (-1.1, 7.15), 0)
        ax.f = f
        _net(ax, t, -1 if t is keep else -1, 5, -1, 6)
        _letter(ax, t, "path", width=1.4)
        a, b = _go(t, (1, 0)), _go(t, (0, 1))
        for k in range(3):
            ax.seg(*_go(t, (k, 0)), *_go(t, (k + 1, 0)), "active", 3, arrow=True)
        for k in range(5):
            ax.seg(*_go(t, (3, k)), *_go(t, (3, k + 1)), "done", 3, arrow=True)
        ax.dot(*_go(t, (3, 5)), "warn")
        ax.dot(0, 0, "ink")
        q = _go(t, (3, 5))
        f.text(ax.X(q[0]), ax.Y(q[1]) - 16, f"({show(q[0])}, {show(q[1])})", "warn", 14, bold=True)
        q = _go(t, (1.5, 0))
        f.text(ax.X(q[0]), ax.Y(0) + 17, "3 steps", "active", 13, bold=True)
        q = _go(t, (3, 2.5))
        f.text(ax.X(q[0]) + (10 if t is keep else -10), ax.Y(q[1]), "5 steps", "done", 13, "start" if t is keep else "end", bold=True)
    f.text(150, 14, "before", "ink", 14, bold=True)
    f.text(483, 14, "after", "ink", 14, bold=True)
    return f


@figure("mm-gallery")
def _():
    f = Fig(680, 540, "Six small pictures of the letter F after six machines: stretch, lean, mirror, turn, turn and stretch, flatten. In each the two columns are drawn as arrows, and the original letter is grey.")
    c, s = math.cos(math.radians(40)), math.sin(math.radians(40))
    cases = (
        ("stretch", ((1.6, 0), (0, 0.6))), ("lean", ((1, 0.5), (0, 1))), ("mirror", ((-1, 0), (0, 1))),
        ("turn by 40°", ((c, -s), (s, c))), ("turn and stretch", ((0.6, -0.9), (0.9, 0.6))), ("flatten", ((1, 0.5), (0.5, 0.25))),
    )
    for k, (name, m) in enumerate(cases):
        x, y = 8 + 226 * (k % 3), 26 + 270 * (k // 3)
        ax = _plane(f, (x + 6, y + 16, 190, 166), (-2.55, 2.75), (-0.93, 3.7), 0)
        f.rect(x, y, 210, 186, "muted", None, 1, r=4)
        ax.f = f
        _letter(ax, ((1, 0), (0, 1)), "muted", 0.5, 0.8)
        if name == "flatten":
            ax.seg(-1.4, -0.7, 2.9, 1.45, "muted", 1, dash=True)
            ax.seg(0, 0, *_go(m, (1.5, 2.5)), "path", 6)
        else:
            _letter(ax, m, "path", 0.5, 1.5)
        second = _go(m, (0, 1))
        first = _go(m, (1, 0))
        ax.seg(0, 0, *first, "active", 3, arrow=True)
        ax.seg(0, 0, *second, "done", 3, arrow=True)
        ax.dot(0, 0, "ink")
        f.text(x + 105, y - 12, name, "ink", 14, bold=True)
        for r in range(2):
            for q in range(2):
                f.text(x + 84 + 52 * q, y + 206 + 20 * r, show(m[r][q]), "active" if q == 0 else "done", 13.5, bold=True)
        for side, d in ((x + 58, 6), (x + 158, -6)):
            f.poly([(side + d, y + 194), (side, y + 194), (side, y + 238), (side + d, y + 238)], "ink", None, 1.4)
    return f


@figure("mm-size")
def _():
    f = Fig(560, 268, "A matrix with two rows and three columns between a list of three inputs on the right and a list of two outputs on the left. The second column and the second input are marked, and the first row and the first output.")
    u = 46
    x0, y0 = 214, 66
    for r in range(2):
        for c in range(3):
            f.rect(x0 + u * c, y0 + u * r, u, u, "muted", None, 1.2)
            f.text(x0 + u * (c + 0.5), y0 + u * (r + 0.5), f"a{'₁₂'[r]}{'₁₂₃'[c]}", "ink", 15)
    f.rect(x0 + u + 3, y0 + 3, u - 6, 2 * u - 6, "active", None, 2.6, r=5)
    f.rect(x0 + 3, y0 + 3, 3 * u - 6, u - 6, "path", None, 2.6, r=5)
    for k in range(3):
        f.rect(404, y0 - u / 2 + u * k, u, u, "active" if k == 1 else "muted", None, 2.6 if k == 1 else 1.2)
        f.text(404 + u / 2, y0 + u * k, f"x{'₁₂₃'[k]}", "active" if k == 1 else "ink", 15, bold=k == 1)
    for k in range(2):
        f.rect(92, y0 + u * k, u, u, "path" if k == 0 else "muted", None, 2.6 if k == 0 else 1.2)
        f.text(92 + u / 2, y0 + u * (k + 0.5), f"y{'₁₂'[k]}", "path" if k == 0 else "ink", 15, bold=k == 0)
    f.text(176, y0 + u, "=", "ink", 20)
    f.text(x0 + 1.5 * u, y0 - 26, "one column for each input", "active", 13.5, bold=True)
    f.text(427, y0 + 2.5 * u + 18, "3 inputs", "ink", 13.5)
    f.text(115, y0 + 2 * u + 18, "2 outputs", "ink", 13.5)
    f.text(x0 + 1.5 * u, y0 + 2 * u + 22, "one row for each output", "path", 13.5, bold=True)
    f.text(x0 + 1.5 * u, y0 + 2 * u + 60, "y₁ takes a₁₂ times the input x₂", "muted", 13)
    return f


@figure("mm-scan")
def _():
    f = Fig(640, 330, "Left the sheet with a square in its lower corner and a mark for the sleeve. Right the scan, turned and a little squeezed, with the same square and mark.")
    for x, name, m, inv in ((16, "the sheet", ((1, 0), (0, 1)), False), (330, "the scan", ((0.95, -0.17), (0.14, 1.0)), True)):
        ax = _plane(f, (x, 30, 294, 286), (-6.5, 35), (-4.5, 35.9), 0)
        f.text(x + 147, 16, name, "ink", 14, bold=True)
        P = lambda a, b: (ax.X(_go(m, (a, b))[0]), ax.Y(_go(m, (a, b))[1]))
        f.poly([P(0, 0), P(30, 0), P(30, 27), P(0, 27)], "muted", "muted", 1.4, closed=True)
        f.poly([P(4, 14), P(11, 21), P(18, 17), P(25, 16), P(27, 5), P(14, 3)], "ink", None, 1.2, closed=True, dash=True)
        f.poly([P(0, 0), P(10, 0), P(10, 10), P(0, 10)], "path", "path", 1.6, closed=True)
        f.line(*P(0, 0), *P(10, 0), "active", 3, arrow=True)
        f.line(*P(0, 0), *P(0, 10), "done", 3, arrow=True)
        f.dot(*P(10, 10), "path", 5)
        f.dot(*P(25, 16), "warn", 6)
        f.text(P(25, 16)[0], P(25, 16)[1] - 16, "sleeve", "warn", 13.5, bold=True)
        f.text(P(5, 0)[0] + 4, P(5, 0)[1] + 18, "10 cm" if not inv else "column 1 × 10", "active", 12.5, "middle" if not inv else "start", bold=True)
    return f


@figure("mm-desk")
def _():
    f = Fig(500, 372, "Four arrows in a plane. To the right the share for the left loudspeaker, upwards the share for the right one. Voice and drum lie on the same line, the guitar points to the right, the piano upwards.")
    ax = Axes(f, (56, 20, 420, 312), (0, 1.09), (0, 0.95), grid=0.1, ticks=0.5, xname="", yname="", tick_labels=True)
    f.text(266, 358, "how much goes to the left loudspeaker", "ink", 13)
    f.text(64, 10, "how much goes to the right one", "ink", 13, "start")
    ax.seg(0, 0, 0.9, 0.9, "muted", 1.1, dash=True)
    ax.seg(0, 0, 0.7, 0.7, "active", 2.6, arrow=True)
    ax.seg(0, 0, 0.5, 0.5, "warn", 6, arrow=False)
    ax.dot(0.5, 0.5, "warn")
    ax.seg(0, 0, 0.9, 0.3, "path", 2.8, arrow=True)
    ax.seg(0, 0, 0.2, 0.8, "done", 2.8, arrow=True)
    ax.label(0.7, 0.7, "voice (0.7, 0.7)", "active", 14, "start", dx=12, dy=4, bold=True)
    ax.label(0.5, 0.5, "drum (0.5, 0.5)", "warn", 14, "start", dx=14, dy=6, bold=True)
    ax.label(0.9, 0.3, "guitar (0.9, 0.3)", "path", 14, dx=-4, dy=22, bold=True)
    ax.label(0.2, 0.8, "piano (0.2, 0.8)", "done", 14, dx=26, dy=-14, bold=True)
    return f


@figure("mm-laser")
def _():
    f = Fig(520, 440, "A plate from above with crosses at regular places. An arrow at each cross shows the mistake of the prediction. On the line between the two test crosses the arrows vanish, beyond it they grow, and at 0 the arrow points the other way.")
    ax = _panel(f, (56, 22, 430, 372), (-22, 266), (-22, 227), 0, (0, 100, 200), (0, 100, 200))
    f.text(271, 430, "millimetres", "muted", 12.5)
    ax.seg(-20, 120, 120, -20, "done", 1.8, dash=True)
    ax.label(120, -20, "no mistake on this line", "done", 13, "start", dx=8, dy=-2, bold=True)
    for x in range(0, 201, 50):
        for y in range(0, 201, 50):
            e = 3 * ((x + y) / 100 - 1)
            ax.seg(x - 2.4, y, x + 2.4, y, "ink", 1.3)
            ax.seg(x, y - 2.4, x, y + 2.4, "ink", 1.3)
            if e:
                ax.seg(x, y, x + 4 * e, y + 4 * e, "warn", 2.4, arrow=True)
    for x, y in ((100, 0), (0, 100)):
        ax.dot(x, y, "active")
    ax.label(100, 0, "test cross", "active", 13, "start", dx=8, dy=-12, bold=True)
    ax.label(0, 100, "test cross", "active", 13, "start", dx=9, dy=-11, bold=True)
    ax.dot(50, 50, "done")
    ax.label(50, 50, "third test", "done", 13, "start", dx=9, dy=-8, bold=True)
    ax.label(200, 200, "9 mm each way", "warn", 13, dx=14, dy=20, bold=True)
    return f


@figure("mm-shelf")
def _():
    f = Fig(400, 464, "A drawing of a shelf 80 wide, 40 deep and 180 high. The depth is drawn to the upper right. A screw in the front edge and a hole at the back lie on one spot of the paper.")
    ax = _plane(f, (60, 38, 280, 412), (-8, 128), (-6, 194), 0)
    P = lambda x, y, z: (ax.X(x + 0.4 * y), ax.Y(0.3 * y + z))
    f.poly([P(0, 40, 0), P(80, 40, 0), P(80, 40, 180), P(0, 40, 180)], "muted", "muted", 1, closed=True)
    for z in (0, 45, 90, 135, 180):
        f.poly([P(0, 0, z), P(80, 0, z), P(80, 40, z), P(0, 40, z)], "path", "path", 1.3, closed=True)
    for x in (0, 80):
        f.poly([P(x, 0, 0), P(x, 40, 0), P(x, 40, 180), P(x, 0, 180)], "ink", None, 1.6, closed=True)
    f.line(*P(0, 0, 0), *P(80, 0, 0), "active", 3.2, arrow=True)
    f.line(*P(80, 0, 0), *P(80, 40, 0), "done", 3.2, arrow=True)
    f.line(*P(80, 40, 0), *P(80, 40, 180), "new", 3.2, arrow=True)
    f.dot(*P(80, 40, 180), "ink", 5)
    f.text(P(80, 40, 180)[0], P(80, 40, 180)[1] - 14, "(96, 192)", "ink", 14, bold=True)
    f.text(P(40, 0, 0)[0], P(40, 0, 0)[1] + 16, "80 wide", "active", 13, bold=True)
    f.text(P(80, 20, 0)[0] + 12, P(80, 20, 0)[1] + 10, "40 deep", "done", 13, "start", bold=True)
    f.text(P(80, 40, 90)[0] + 10, P(80, 40, 90)[1], "180", "new", 13, "start", bold=True)
    f.dot(*P(30, 0, 50), "warn", 6)
    f.text(P(30, 0, 50)[0] + 4, P(30, 0, 50)[1] - 18, "screw and hole", "warn", 13, bold=True)
    return f


@figure("mm-wheels")
def _():
    f = Fig(440, 400, "A round robot from above with three wheels on its rim, one in front and two at the back left and right. An arrow at each wheel shows the direction in which it drives, all against the clock.")
    cx, cy, u = 220, 214, 560
    f.circle(cx, cy, 0.2 * u, "muted", "muted", 1.6)
    f.dot(cx, cy, "ink", 4)
    f.line(cx, cy, cx, cy - 74, "muted", 1.8, arrow=True)
    f.text(cx + 8, cy - 58, "forwards", "muted", 13, "start")
    for k, (a, name, tx, ty) in enumerate(((90, "wheel 1: (−1, 0)", 8, -46), (210, "wheel 2: (0.5, −0.866)", -30, 74), (330, "wheel 3: (0.5, 0.866)", 26, 58))):
        r = math.radians(a)
        x, y = cx + 0.2 * u * math.cos(r), cy - 0.2 * u * math.sin(r)
        d = (-math.sin(r), -math.cos(r))
        e = (math.cos(r), -math.sin(r))
        f.poly([(x + 26 * i * d[0] + 9 * j * e[0], y + 26 * i * d[1] + 9 * j * e[1]) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))], "ink", "path", 1.8, closed=True)
        g = (x + 22 * e[0], y + 22 * e[1])
        f.line(g[0] - 34 * d[0], g[1] - 34 * d[1], g[0] + 40 * d[0], g[1] + 40 * d[1], "active", 2.8, arrow=True)
        f.text(x + tx, y + ty, name, "active", 13.5, bold=True)
    f.line(cx, cy, cx + 0.2 * u * math.cos(math.radians(330)), cy + 0.1 * u, "ink", 1.3, dash=True)
    f.text(cx + 34, cy + 36, "0.2 m", "ink", 13)
    return f


@figure("mm-holes")
def _():
    f = Fig(660, 252, "Three pictures made of points: the letter F, the turned letter with many holes in it, and the turned letter without holes.")
    rows = ("#######", "#######", "##.....", "##.....", "#####..", "#####..", "##.....", "##.....", "##.....", "##.....")
    letter = {(i - 3, 5 - j) for j, line in enumerate(rows) for i, sign in enumerate(line) if sign == "#"}
    half = 7

    def machine(degrees, k):
        a = math.radians(degrees)
        return ((k * math.cos(a), -k * math.sin(a)), (k * math.sin(a), k * math.cos(a)))

    there, back = machine(30, 1.25), machine(-30, 0.8)
    snap = lambda p: (round(p[0]), round(p[1]))
    pushed = {snap(_go(there, p)) for p in letter}
    fetched = {(x, y) for x in range(-half, half + 1) for y in range(-half, half + 1) if snap(_go(back, (x, y))) in letter}
    u = 13.6
    for k, (name, points, colour) in enumerate((("the photo", letter, "path"), ("pushed forward", pushed, "warn"), ("fetched", fetched, "done"))):
        x0 = 8 + 222 * k
        f.text(x0 + 7.5 * u, 14, name, "ink", 14, bold=True)
        f.rect(x0, 28, 15 * u, 15 * u, "muted", None, 1)
        for x in range(-half, half + 1):
            for y in range(-half, half + 1):
                cx, cy = x0 + (x + half) * u, 28 + (half - y) * u
                if (x, y) in points:
                    f.rect(cx + 0.7, cy + 0.7, u - 1.4, u - 1.4, colour, colour, 1)
    return f


# -- 12.5 matrix multiplication ---------------------------------------------------


@figure("mp-routes")
def _():
    f = Fig(620, 300, "Three routes from the box at the left to the cocoa at the right, through nougat, marzipan and truffle. On each piece of the way stands a number: 4 times 4, 2 times 3, 3 times 6.")
    a, b = (86, 150), (534, 150)
    for y, name, n, g, colour in ((52, "nougat", 4, 4, "path"), (150, "marzipan", 2, 3, "done"), (248, "truffle", 3, 6, "active")):
        f.line(a[0] + 44, a[1] + (y - 150) * 0.18, 252, y, colour, 2.4, arrow=True)
        f.line(368, y, b[0] - 44, b[1] + (y - 150) * 0.18, colour, 2.4, arrow=True)
        f.rect(254, y - 20, 112, 40, colour, "muted", 1.8, r=8)
        f.text(310, y, name, colour, 14.5, bold=True)
        f.text(182, 150 + (y - 150) * 0.56 + (16 if y > 150 else -14) + (y - 150) * 0.14, f"{n} pieces", "ink", 13.5)
        f.text(440, 150 + (y - 150) * 0.56 + (16 if y > 150 else -14) + (y - 150) * 0.14, f"{g} g each", "ink", 13.5)
    for (x, y), one, two in ((a, "one small", "box"), (b, "cocoa", "40 g")):
        f.rect(x - 44, y - 30, 88, 60, "ink", "muted", 2, r=8)
        f.text(x, y - 9, one, "ink", 14, bold=True)
        f.text(x, y + 12, two, "ink", 14, bold=True)
    return f


@figure("mp-order")
def _():
    f = Fig(660, 460, "Two rows of three pictures each. Above, an F becomes wide and is then turned by a quarter. Below, the same F is turned first and then becomes wide. The two final letters differ.")
    s, q, one = ((2, 0), (0, 1)), ((0, -1), (1, 0)), ((1, 0), (0, 1))
    mul = lambda a, b: tuple(tuple(sum(a[i][k] * b[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
    rows = (((one, "the letter"), (s, "S: wide"), (mul(q, s), "QS: then turned")), ((one, "the letter"), (q, "Q: turned"), (mul(s, q), "SQ: then wide")))
    for r, row in enumerate(rows):
        for c, (m, name) in enumerate(row):
            x, y = 10 + 224 * c, 26 + 228 * r
            f.rect(x, y, 194, 186, "muted", None, 1, r=4)
            ax = _plane(f, (x + 6, y + 16, 174, 164), (-10.6, 1.5) if m[0][1] == -2 else (-7.8, 4.3) if m[0][1] else (-1.8, 10.3), (-1.6, 9.8), 0)
            ax.f = f
            _letter(ax, m, "path" if c == 0 else "new" if c == 1 else "active", width=1.7)
            f.text(x + 97, y - 12, name, "ink", 14, bold=True)
            if c:
                f.line(x - 27, y + 93, x - 5, y + 93, "ink", 2, arrow=True)
    return f


@figure("mp-back")
def _():
    f = Fig(640, 232, "Three stations in a row: boxes, pieces, grams. Arrows to the right carry amounts through A and B. Arrows to the left carry prices through the transposed tables.")
    for x, name in ((90, "boxes"), (320, "pieces"), (550, "grams")):
        f.rect(x - 58, 92, 116, 46, "ink", "muted", 2, r=8)
        f.text(x, 115, name, "ink", 15, bold=True)
    for x, up, down in ((205, "A", "A transposed"), (435, "B", "B transposed")):
        f.line(x - 50, 102, x + 50, 102, "path", 2.8, arrow=True)
        f.line(x + 50, 128, x - 50, 128, "active", 2.8, arrow=True)
        f.text(x, 82, up, "path", 15, bold=True)
        f.text(x, 150, down, "active", 13.5, bold=True)
    for x, a, b in ((90, "1 small box", "169.2 cents"), (320, "4, 2, 3 pieces", "18.6, 19.8, 18.4 cents"), (550, "40, 26, 22 grams", "3, 0.2, 2 cents")):
        f.text(x, 58, a, "path", 13)
        f.text(x, 178, b, "active", 13)
    f.text(320, 22, "amounts run forwards", "path", 14.5, bold=True)
    f.text(320, 212, "prices run backwards", "active", 14.5, bold=True)
    return f


@figure("mp-table")
def _():
    f = Fig(660, 236, "Three pictures. First the table with its middle at the corner of the room, then turned there, then back at its old place in the room, now upright.")
    turned = [(40, -60), (40, 60), (-40, 60), (-40, -60)]
    flat = [(-60, -40), (60, -40), (60, 40), (-60, 40)]
    for k, (name, pts, mid, ghost) in enumerate((("1. middle to 0", flat, (0, 0), (flat, (200, 150))), ("2. turn", turned, (0, 0), (flat, (0, 0))), ("3. back again", turned, (200, 150), (flat, (200, 150))))):
        x = 8 + 220 * k
        ax = _plane(f, (x, 28, 206, 200), (-84, 300), (-84, 289), 0)
        f.text(x + 103, 13, name, "ink", 14, bold=True)
        f.rect(ax.X(0), ax.Y(270), ax.X(290) - ax.X(0), ax.Y(0) - ax.Y(270), "muted", None, 1.4)
        P = lambda p, c: (ax.X(p[0] + c[0]), ax.Y(p[1] + c[1]))
        f.poly([P(p, ghost[1]) for p in ghost[0]], "muted", None, 1.4, closed=True, dash=True)
        f.poly([P(p, mid) for p in pts], "path", "path", 1.8, closed=True)
        f.dot(*P((0, 0), mid), "warn", 4.5)
        corner = pts[0]
        f.dot(*P(corner, mid), "active", 5)
    return f


@figure("mp-huts")
def _():
    f = Fig(520, 270, "Four huts joined by paths. A, B and C form a triangle, and D hangs on C.")
    at = {"A": (80, 60), "B": (80, 210), "C": (250, 135), "D": (430, 135)}
    for p, q in ("AB", "AC", "BC", "CD"):
        hot = (p, q) in (("A", "C"), ("B", "C"))
        f.line(*at[p], *at[q], "active" if hot else "muted", 4 if hot else 3)
    for name, (x, y) in at.items():
        f.poly([(x - 24, y + 20), (x - 24, y - 6), (x, y - 26), (x + 24, y - 6), (x + 24, y + 20)], "path", "path", 2, closed=True)
        f.rect(x - 24, y - 6, 48, 26, "path", "muted", 2)
        f.text(x, y + 7, name, "ink", 16, bold=True)
    f.text(214, 62, "from A to B in two days: by way of C", "active", 13.5, "start", bold=True)
    return f


@figure("mp-brick")
def _():
    f = Fig(640, 340, "Bars for red, green and blue. For the grey card the bars are equal in both orders. For the brick they differ: 160, 72, 26 in the right order and 148, 65, 13 in the wrong one.")
    data = ((("grey card", (100, 100, 100)), ("first C, then P", (100, 100, 100)), ("first P, then C", (100, 100, 100))), (("brick", (120, 40, 30)), ("first C, then P", (160, 71.8, 26)), ("first P, then C", (148, 64.8, 12.8))))
    for r, row in enumerate(data):
        base = 112 + 194 * r
        for c, (name, values) in enumerate(row):
            x = 26 + 208 * c
            f.line(x, base, x + 172, base, "ink", 1.4)
            for k, v in enumerate(values):
                h = 0.58 * v
                f.rect(x + 14 + 52 * k, base - h, 40, h, "path" if c == 0 else "done" if c == 1 else "warn", "path" if c == 0 else "done" if c == 1 else "warn", 1.4)
                f.text(x + 34 + 52 * k, base - h - 10, show(v, 1), "ink", 12.5)
                f.text(x + 34 + 52 * k, base + 13, ("red", "green", "blue")[k], "muted", 12)
            f.text(x + 86, base - (122 if r else 86) - 6, name, "path" if c == 0 else "done" if c == 1 else "warn", 14, bold=True)
    return f


@figure("mp-arm")
def _():
    f = Fig(520, 360, "An excavator arm. The first part rises at 60 degrees from the ground, 5 metres long. The second part goes from its end 3 metres to the right and down, at 30 degrees below the level.")
    ax = _plane(f, (30, 16, 460, 326), (-1.0, 7.35), (-0.92, 5.0), 0)
    a = math.radians(60)
    e = (5 * math.cos(a), 5 * math.sin(a))
    s = (e[0] + 3 * math.cos(math.radians(-30)), e[1] + 3 * math.sin(math.radians(-30)))
    on = (e[0] + 1.25 * math.cos(a), e[1] + 1.25 * math.sin(a))
    ax.seg(0, 0, *s, "muted", 1.4, dash=True)
    ax.seg(0, 0, *e, "path", 7)
    ax.seg(*e, *s, "active", 7)
    ax.dot(0, 0, "ink")
    ax.dot(*e, "ink")
    ax.dot(*s, "warn")
    u = ax.X(1) - ax.X(0)
    f.arc(ax.X(0), ax.Y(0), 0.85 * u, 0, 60, "path", 1.8)
    ax.label(1.02, 0.42, "α = 60°", "path", 14, "start", dx=4, dy=-3, bold=True)
    ax.label(0.95, 2.35, "5 m", "path", 14, "end", bold=True)
    ax.label((e[0] + s[0]) / 2, (e[1] + s[1]) / 2, "3 m", "active", 14, dx=24, dy=-8, bold=True)
    ax.label(*e, "β = −90°, measured", "active", 13.5, "start", dx=26, dy=-26, bold=True)
    ax.label(*e, "against the first part", "active", 13.5, "start", dx=26, dy=-8, bold=True)
    ax.label(*s, "shovel (5.10, 2.83)", "warn", 14, dx=8, dy=20, bold=True)
    ax.label(3.0, 1.45, "5.83 m", "muted", 13.5, dx=8, dy=14)
    return f


@figure("mp-corner")
def _():
    f = Fig(600, 292, "Two pictures of a pair of mirrors at right angles, the second pair tilted. In both a ray hits one mirror, then the other, and leaves parallel to the way it came.")
    for x0, tilt, name in ((10, 45, "the pair stands straight"), (310, 62, "the pair is tilted")):
        cx, cy, u = x0 + 62, 158, 176
        r1, r2 = math.radians(tilt), math.radians(tilt - 90)
        m1, m2 = (math.cos(r1), math.sin(r1)), (math.cos(r2), math.sin(r2))
        P = lambda p: (cx + u * p[0], cy - u * p[1])
        for m in (m1, m2):
            f.line(*P((0, 0)), *P((0.86 * m[0], 0.86 * m[1])), "ink", 5)
        d = (-1.0, 0.10)
        h = 0.52 if tilt == 45 else 0.3
        hit = (h * m1[0], h * m1[1])
        mirror = lambda v, m: tuple(2 * (v[0] * m[0] + v[1] * m[1]) * k - w for k, w in zip(m, v))
        v = mirror(d, m1)
        det = v[0] * m2[1] - v[1] * m2[0]
        t = (-hit[0] * m2[1] + hit[1] * m2[0]) / det
        two = (hit[0] + t * v[0], hit[1] + t * v[1])
        w = mirror(v, m2)
        go = lambda p, k, q: (p[0] + k * q[0], p[1] + k * q[1])
        reach = lambda p: 1.22 - p[0]
        f.line(*P(go(hit, -reach(hit), d)), *P(hit), "active", 2.6, arrow=True)
        f.line(*P(hit), *P(two), "active", 2.6, arrow=True)
        f.line(*P(two), *P(go(two, reach(two), w)), "active", 2.6, arrow=True)
        f.text(x0 + 140, 14, name, "ink", 14, bold=True)
    return f


@figure("mp-attention")
def _():
    f = Fig(660, 356, "Above, a tall and a wide table multiply to a large square with N rows and N columns, and this is multiplied by V. Below, the wide table and V multiply first to a small square, and the tall table is multiplied by it.")
    n, c = 92, 26

    def box(x, y, w, h, colour, name, sub, bold=False):
        f.rect(x, y, w, h, colour, colour, 2.4 if bold else 1.6)
        f.text(x + w / 2, y - 11, name, colour, 13.5, bold=True)
        f.text(x + w / 2, y + h + 13, sub, "muted", 12)

    for y, title in ((60, "the large table first"), (236, "the small table first")):
        f.text(8, y - 44, title, "ink", 14, "start", bold=True)
        box(20, y, c, n, "path", "φ(Q)", "N × C")
        box(70, y + 33, n, c, "path", "φ(K) turned", "C × N")
        box(188, y, c, n, "done", "V", "N × M")
        f.line(236, y + n / 2, 290, y + n / 2, "ink", 2, arrow=True)
        f.line(496, y + n / 2, 550, y + n / 2, "ink", 2, arrow=True)
        box(586, y, c, n, "active", "result", "N × M")
    box(320, 60, n, n, "warn", "N × N", "very large", True)
    box(442, 60, c, n, "done", "V", "N × M")
    box(348, 236, c, n, "path", "φ(Q)", "N × C")
    box(420, 269, c, c, "done", "S", "C × M", True)
    return f


# -- 12.6 solving Ax = b -------------------------------------------------------------


@figure("ls-planes")
def _():
    f = Fig(660, 270, "Three pictures of three planes. First, three planes cross in one point. Then three planes share a line, like the pages of a book. Then three planes stand like the sides of a tent, and each two meet, but no point lies on all three.")
    near = lambda p: p[0] + 0.542 * p[1] + 0.476 * p[2]
    for k, name in enumerate(("one point", "a whole line", "no common point")):
        s = _Space(f, 110 + 220 * k, 118, 64)
        parts = []
        if k == 0:
            for c, colour in enumerate(("path", "done", "active")):
                for i in (-1, 1):
                    for j in (-1, 1):
                        flat = [(0, 0), (i, 0), (i, j), (0, j)]
                        parts.append(([tuple(q[:c]) + (0,) + tuple(q[c:]) for q in flat], colour))
        elif k == 1:
            for deg, colour in ((8, "path"), (68, "done"), (128, "active")):
                for i in (-1.1, 1.1):
                    x, y = i * math.cos(math.radians(deg)), i * math.sin(math.radians(deg))
                    parts.append(([(0, 0, -1), (x, y, -1), (x, y, 1), (0, 0, 1)], colour))
        else:
            tri = [(0.75 * math.cos(math.radians(d)), 0.75 * math.sin(math.radians(d))) for d in (15, 135, 255)]
            for i, colour in enumerate(("path", "done", "active")):
                (ax, ay), (bx, by) = tri[i], tri[(i + 1) % 3]
                at = lambda t: (ax + t * (bx - ax), ay + t * (by - ay))
                for u, v in ((-0.35, 0), (0, 0.5), (0.5, 1), (1, 1.35)):
                    p, q = at(u), at(v)
                    parts.append(([(*p, -1), (*q, -1), (*q, 1), (*p, 1)], colour))
        for quad, colour in sorted(parts, key=lambda it: sum(map(near, it[0]))):
            s.area(quad, colour, 0 if k == 2 else 1.2)
        if k == 0:
            s.dot((0, 0, 0), "warn", 5.5)
        elif k == 1:
            s.seg((0, 0, -1.12), (0, 0, 1.12), "warn", 3.4)
        else:
            for x, y in tri:
                s.seg((x, y, -1), (x, y, 1), "warn", 2.6)
        f.text(110 + 220 * k, 252, name, "ink", 14, bold=True)
    return f


@figure("ls-stairs")
def _():
    f = Fig(560, 270, "The staircase form of the three slips. The pivots 1, 1 and 1 sit on the edges of a staircase, and below it are zeros. An arrow on the left leads down, an arrow on the right leads up: bucket 14, box 18, sack 25.")
    rows = ((1, 2, 1, 75), (0, 1, 1, 32), (0, 0, 1, 14))
    x0, y0, w, h = 120, 44, 62, 58
    for r in range(3):
        f.rect(x0 + r * w, y0 + r * h, (3 - r) * w, h, "path", "path", 0)
    for r, row in enumerate(rows):
        for c, v in enumerate(row):
            x, y = x0 + w * (c + 0.5) + (22 if c == 3 else 0), y0 + h * (r + 0.5)
            if c == r:
                f.circle(x, y, 18, "active", None, 2.4)
            f.text(x, y, str(v), "active" if c == r else "muted" if c < r else "ink", 17, bold=c == r)
    p = [(x0, y0 - 6)]
    for r in range(3):
        p += [(x0 + r * w, y0 + (r + 1) * h), (x0 + (r + 1) * w, y0 + (r + 1) * h)]
    f.poly(p, "path", None, 2.4)
    f.line(x0 + 3 * w + 10, y0 - 6, x0 + 3 * w + 10, y0 + 3 * h + 6, "muted", 1.6, dash=True)
    f.line(76, y0 + 6, 76, y0 + 3 * h - 6, "path", 3, arrow=True)
    f.text(66, y0 + 1.5 * h - 10, "make", "path", 14, "end", bold=True)
    f.text(66, y0 + 1.5 * h + 10, "zeros", "path", 14, "end", bold=True)
    f.line(400, y0 + 3 * h - 6, 400, y0 + 6, "done", 3, arrow=True)
    for r, s in enumerate(("sack 25", "box 18", "bucket 14")):
        f.text(416, y0 + h * (r + 0.5), s, "done", 15, "start", bold=True)
    f.text(x0 + 1.5 * w, 22, "the unknowns", "muted", 13)
    f.text(x0 + 3.5 * w + 22, 22, "kilograms", "muted", 13)
    f.text(416, y0 + 3 * h + 20, "start here", "done", 13, "start")
    return f


@figure("ls-circuit")
def _():
    f = Fig(600, 262, "Three branches between an upper and a lower wire: the new battery with 12.5 volts and 0.1 ohm, the old one with 11.6 volts and 0.2 ohm, the fridge with 4 ohms. Arrows show the currents: 5 amperes, minus 2 and 3.")
    top, low = 40, 200
    f.line(90, top, 490, top, "ink", 2.4)
    f.line(90, low, 490, low, "ink", 2.4)
    for x, name, one, two, cur, colour, up in ((90, "new battery", "12.5 V", "0.1 Ω", "I₁ = 5 A", "path", True), (290, "old battery", "11.6 V", "0.2 Ω", "I₂ = −2 A", "warn", True), (490, "fridge", "", "4 Ω", "I₃ = 3 A", "done", False)):
        f.line(x, top, x, low, "ink", 2.4)
        f.rect(x - 34, 92, 68, 58, colour, "muted", 2, r=6)
        f.text(x, 111 if one else 121, one or two, colour, 14, bold=True)
        if one:
            f.text(x, 133, two, colour, 14, bold=True)
        f.text(x, low + 22, name, "ink", 14, bold=True)
        if up:
            f.line(x, 88, x, 52, colour, 4, arrow=True)
        else:
            f.line(x, 52, x, 88, colour, 4, arrow=True)
        f.text(x + 14, 70, cur, colour, 14.5, "start", bold=True)
    for x in (290,):
        f.dot(x, top, "ink", 5)
        f.dot(x, low, "ink", 5)
    f.text(300, 250, "The minus says: in truth this current flows downwards, into the old battery.", "warn", 13)
    return f


@figure("ls-streets")
def _():
    f = Fig(560, 380, "A square of four one-way streets. At A 200 cars come in from outside, at B 120 leave, at C 150 come in, at D 230 leave. The streets carry x1 from A to B, x2 from B to C, x3 from C to D and x4 from D to A.")
    at = {"A": (170, 90), "B": (390, 90), "C": (390, 290), "D": (170, 290)}
    f.rect(212, 132, 136, 116, "muted", "muted", 1, r=6)
    f.text(280, 190, "market", "muted", 15, bold=True)
    for p, q, name, dx, dy in (("A", "B", "x₁", 0, -17), ("B", "C", "x₂", 20, 0), ("C", "D", "x₃", 0, 19), ("D", "A", "x₄", -20, 0)):
        (a, b), (c, d) = at[p], at[q]
        L = math.hypot(c - a, d - b)
        u, v = (c - a) / L, (d - b) / L
        f.line(a + 20 * u, b + 20 * v, c - 22 * u, d - 22 * v, "path", 5, arrow=True)
        f.text((a + c) / 2 + dx, (b + d) / 2 + dy, name, "path", 17, bold=True)
    for name, n, sx_, sy_, inside in (("A", 200, -1, -1, True), ("B", 120, 1, -1, False), ("C", 150, 1, 1, True), ("D", 230, -1, 1, False)):
        x, y = at[name]
        far, close_ = (x + 76 * sx_, y + 58 * sy_), (x + 17 * sx_, y + 13 * sy_)
        a, b = (far, close_) if inside else (close_, far)
        f.line(*a, *b, "done" if inside else "active", 4, arrow=True)
        f.text(far[0] + 8 * sx_, far[1], f"{n} {'in' if inside else 'out'}", "done" if inside else "active", 15, "end" if sx_ < 0 else "start", bold=True)
        f.circle(x, y, 17, "ink", None, 2.2)
        f.text(x, y, name, "ink", 15, bold=True)
    return f


@figure("ls-glaze")
def _():
    f = Fig(560, 330, "Silica to the right, flux upwards. Powder 1 at 70 and 10, powder 2 at 40 and 30, powder 3 at 60 and 17, almost on the line between them. The jug at 56 and 20 lies a little above the line.")
    ax = Axes(f, (60, 26, 470, 256), (35, 75), (5, 35), grid=5, ticks=10, xname="", yname="", tick_labels=True)
    f.text(ax.X(74), ax.Y(5) + 34, "silica, per cent", "ink", 13, "end")
    f.text(ax.X(35) + 10, ax.Y(34) - 4, "flux, per cent", "ink", 13, "start")
    ax.seg(40, 30, 70, 10, "muted", 1.8, dash=True)
    for x, y, name, colour, dx, dy, anchor in ((70, 10, "powder 1", "path", 0, 22, "middle"), (40, 30, "powder 2", "path", 14, -6, "start"), (60, 17, "powder 3 (its label)", "done", 14, -4, "start"), (56, 20, "the jug", "warn", 12, -14, "start")):
        ax.dot(x, y, colour)
        ax.label(x, y, name, colour, 14, anchor, dx=dx, dy=dy, bold=True)
    return f


@figure("ls-scan")
def _():
    f = Fig(600, 268, "On the left a body of two by two pieces with the values 1, 6, 5 and 4, and the sums of the rays: 7 and 9 along the rows, 6 and 10 along the columns, 5 along the diagonal. On the right the pattern plus, minus, minus, plus, whose rows and columns all add up to 0.")
    s = 74
    for x0, cells, rows, cols, diag in ((40, ((1, 6), (5, 4)), (7, 9), (6, 10), 5), (340, (("+1", "−1"), ("−1", "+1")), (0, 0), (0, 0), "+2")):
        y0 = 26
        for r in (0, 1):
            for c in (0, 1):
                v = cells[r][c]
                f.rect(x0 + c * s, y0 + r * s, s, s, "ink", "path" if str(v)[0] in "15+4" else "active", 1.8)
                f.text(x0 + (c + 0.5) * s, y0 + (r + 0.5) * s + (0 if r != c else -14), str(v), "ink", 18, bold=True)
        for r in (0, 1):
            f.line(x0 - 16, y0 + (r + 0.72) * s, x0 + 2 * s + 16, y0 + (r + 0.72) * s, "done", 2, arrow=True)
            f.text(x0 + 2 * s + 28, y0 + (r + 0.72) * s, str(rows[r]), "done", 16, bold=True)
            f.line(x0 + (r + 0.22) * s, y0 - 14, x0 + (r + 0.22) * s, y0 + 2 * s + 16, "done", 2, arrow=True)
            f.text(x0 + (r + 0.22) * s, y0 + 2 * s + 30, str(cols[r]), "done", 16, bold=True)
        f.line(x0 - 12, y0 - 12, x0 + 2 * s + 18, y0 + 2 * s + 18, "warn", 2, arrow=True)
        f.text(x0 + 2 * s + 30, y0 + 2 * s + 28, str(diag), "warn", 16, bold=True)
    f.text(114, 246, "the body", "ink", 14, bold=True)
    f.text(414, 246, "the invisible pattern", "ink", 14, bold=True)
    return f


@figure("ls-slab")
def _():
    f = Fig(420, 330, "A square block. The upper side is at 80 degrees, the left at 20, the right at 40, the lower at 0. Four points inside: T1 upper left 42.5, T2 upper right 47.5, T3 lower left 22.5, T4 lower right 27.5.")
    x0, y0, w = 100, 46, 220
    f.rect(x0, y0, w, w, "ink", "muted", 2.4)
    at = [(x0 + w * a / 3, y0 + w * b / 3) for b in (1, 2) for a in (1, 2)]
    for x, y in at:
        for p in ((x, y0), (x, y0 + w), (x0, y), (x0 + w, y)):
            f.line(x, y, *p, "muted", 1.3)
    for (x, y), name, t in zip(at, ("T₁", "T₂", "T₃", "T₄"), ("42.5", "47.5", "22.5", "27.5")):
        f.dot(x, y, "active", 6)
        f.text(x + 10, y - 12, name, "active", 14, "start", bold=True)
        f.text(x + 10, y + 14, t, "active", 14, "start")
    f.text(x0 + w / 2, y0 - 18, "80 °C", "warn", 15, bold=True)
    f.text(x0 + w / 2, y0 + w + 20, "0 °C", "path", 15, bold=True)
    f.text(x0 - 12, y0 + w / 2, "20 °C", "done", 15, "end", bold=True)
    f.text(x0 + w + 12, y0 + w / 2, "40 °C", "done", 15, "start", bold=True)
    return f


@figure("ls-fountain")
def _():
    f = Fig(480, 232, "Three circles s1, s2, s3 above and four drops below. Drop 1 contains s1. Drop 2 contains all three. Drop 3 contains s2 and s3. Drop 4 contains s1 and s2. The drops hold the values 1, 0, 1 and 1.")
    top = {1: 130, 2: 240, 3: 350}
    low = {1: 75, 2: 185, 3: 295, 4: 405}
    for n, parts in ((1, (1,)), (2, (1, 2, 3)), (3, (2, 3)), (4, (1, 2))):
        for k in parts:
            f.line(top[k], 40, low[n], 160, "path" if n != 2 else "muted", 2)
    for k, x in top.items():
        f.circle(x, 38, 21, "ink", "muted", 2.2)
        f.text(x, 38, f"s{'₁₂₃'[k - 1]}", "ink", 16, bold=True)
    for n, x in low.items():
        f.poly([(x, 136), (x + 15, 160), (x + 17, 172), (x + 12, 184), (x, 190), (x - 12, 184), (x - 17, 172), (x - 15, 160)], "active", "active", 2, closed=True)
        f.text(x, 170, str((1, 0, 1, 1)[n - 1]), "ink", 16, bold=True)
        f.text(x, 210, f"t{'₁₂₃₄'[n - 1]}", "active", 15, bold=True)
    return f


# -- 12.7 the inverse ----------------------------------------------------------------


@figure("iv-mics")
def _():
    f = Fig(680, 262, "Voice and guitar on the left, two microphones in the middle, voice and guitar again on the right. Lines from left to the middle carry 1, 0.5, 0.4 and 1. Lines from the middle to the right carry 1.25, minus 0.625, minus 0.5 and 1.25.")
    xs, ys = (70, 340, 610), (92, 206)
    f.text(205, 22, "M mixes", "path", 15, bold=True)
    f.text(475, 22, "the inverse separates", "active", 15, bold=True)
    for k, (colour, m) in enumerate((("path", (("1", "0.5"), ("0.4", "1"))), ("active", (("1.25", "−0.625"), ("−0.5", "1.25"))))):
        for i in (0, 1):
            for j in (0, 1):
                x1, y1, x2, y2 = xs[k] + 50, ys[j], xs[k + 1] - 50, ys[i]
                f.line(x1, y1 + (0 if i == j else 8 * (i - j)), x2, y2 + (0 if i == j else 8 * (j - i)), colour, 2, arrow=True)
                t = 0.5 if i == j else 0.24
                x, y = x1 + t * (x2 - x1), y1 + 8 * (i - j) + t * (y2 - y1 - 16 * (i - j))
                f.text(x + (0 if i == j else 20), y + (-13 if i == 0 else 15) if i == j else y + (-7 if i > j else 9), m[i][j], colour, 14, "middle" if i == j else "start", bold=True)
    for k, names in enumerate((("voice", "guitar"), ("track 1", "track 2"), ("voice", "guitar"))):
        for y, name, value in zip(ys, names, (("6", "4"), ("8", "6.4"), ("6", "4"))[k]):
            f.rect(xs[k] - 44, y - 22, 88, 44, "ink", "muted", 1.6, r=8)
            f.text(xs[k], y - 8, name, "ink", 13.5, bold=True)
            f.text(xs[k], y + 11, value, "ink", 13.5)
    return f


@figure("iv-lost")
def _():
    f = Fig(680, 306, "Two planes. On the left, voice to the right and guitar upwards, four parallel lines that run down to the right. On one of them lie the points 6, 4 and 7, 2. On the right, what the two microphones show: all points lie on one diagonal, and each line of the left picture has become a single point.")
    left = _panel(f, (56, 36, 250, 230), (0, 10), (0, 9.2), 2, (0, 2, 4, 6, 8, 10), (2, 4, 6, 8))
    right = _panel(f, (410, 36, 250, 230), (0, 13), (0, 11.96), 2, (0, 4, 8, 12), (4, 8))
    f.text(181, 16, "what was sung and played", "ink", 14, bold=True)
    f.text(535, 16, "what the microphones show", "ink", 14, bold=True)
    f.text(181, 296, "voice", "ink", 13)
    f.text(535, 296, "microphone 1", "ink", 13)
    right.seg(0, 0, 11.96, 11.96, "muted", 1.4, dash=True)
    for c, colour in ((3, "muted"), (5.5, "done"), (8, "active"), (10.5, "path")):
        pts = [(c, 0) if c <= 10 else (10, 2 * (c - 10)), (0, 2 * c) if 2 * c <= 9.2 else (c - 4.6, 9.2)]
        left.seg(*pts[0], *pts[1], colour, 3.6 if c == 8 else 2.4)
        f.dot(right.X(c), right.Y(c), colour, 6.5 if c == 8 else 5)
    for v, g in ((6, 4), (7, 2)):
        f.dot(left.X(v), left.Y(g), "warn", 5.5)
        left.label(v, g, f"({v}, {g})", "warn", 13, "start", dx=9, dy=-9, bold=True)
    right.label(8, 8, "8 and 8", "active", 14, "end", dx=-11, dy=-9, bold=True)
    f.line(322, 150, 372, 150, "ink", 2.4, arrow=True)
    return f


@figure("iv-ramp")
def _():
    f = Fig(640, 268, "On the left a hill with a ramp in the direction 2, 1 and an arrow at right angles to it. On the right the same hill three times as long. A dashed arrow in the direction minus 3, 2 leans far to the left and is not at right angles to the ramp. A second arrow in the direction minus 1, 6 is.")
    u = 43
    for x0, k, head in ((30, 1, "before"), (238, 3, "stretched to three times the length")):
        base = 232
        P = lambda x, y: (x0 + u * x, base - u * y)
        lift = 1.2
        top = (2 * k, 1)
        foot = 0.6 * k
        f.poly([P(0.3, 0), P(0.3 + top[0], 1), P(0.3 + top[0] + foot * 1.5, 1), P(0.3 + top[0] + foot * 1.5, 0)], "muted", "muted", 0, closed=True)
        f.line(*P(0.3, 0), *P(0.3 + top[0], 1), "path", 4, arrow=True)
        f.line(*P(0.3 + top[0], 1), *P(0.3 + top[0] + foot * 1.5, 1), "muted", 2)
        mid = (0.3 + top[0] / 2, 0.5)
        f.text(P(0.3 + top[0] * 0.78, 0)[0], P(0, 0.4 if k == 1 else 0.38)[1], f"({2 * k}, 1)", "path", 14, bold=True)
        if k == 1:
            f.line(*P(*mid), *P(mid[0] - 1, mid[1] + 2), "done", 3.4, arrow=True)
            f.text(*P(mid[0] - 0.95, mid[1] + 2.35), "(−1, 2)", "done", 14, bold=True)
        else:
            f.line(*P(*mid), *P(mid[0] - 2.4, mid[1] + 1.6), "warn", 3, dash=True, arrow=True)
            f.text(*P(mid[0] - 2.3, mid[1] + 1.98), "(−3, 2), wrong", "warn", 14, bold=True)
            f.line(*P(*mid), *P(mid[0] - 0.37, mid[1] + 2.2), "done", 3.4, arrow=True)
            f.text(P(mid[0], 0)[0] + 2, P(0, mid[1] + 2.2)[1] + 4, "(−1, 6), right", "done", 14, "start", bold=True)
        f.text(P(0.3 + (top[0] + foot * 1.5) / 2, 0)[0], base + 20, head, "ink", 14, bold=True)
    return f


@figure("iv-dyes")
def _():
    f = Fig(660, 322, "Two planes with the readings at two kinds of light. On the left, 510 and 500: the arrows of the two dyes lie almost on top of each other, and the parallelogram between them is a thin strip. On the right, 480 and 540: the arrows point in very different directions and span a wide parallelogram.")
    for x0, a, b, names in ((56, (0.80, 0.70), (0.70, 0.69), ("reading at 510", "reading at 500")), (396, (0.20, 0.60), (0.60, 0.10), ("reading at 480", "reading at 540"))):
        ax = _panel(f, (x0, 40, 246, 236), (0, 1.66), (0, 1.593), 0.5, (0, 0.5, 1, 1.5), (0.5, 1, 1.5))
        ax.area([(0, 0), a, (a[0] + b[0], a[1] + b[1]), b], "active")
        _arrow(ax, *a, "warn", width=3)
        _arrow(ax, *b, "compare", width=3)
        near = a[0] > 0.5
        ax.label(*a, "red", "warn", 14, "start" if near else "middle", dx=8 if near else 0, dy=8 if near else -13, bold=True)
        ax.label(*b, "orange", "compare", 14, "end" if near else "start", dx=-10 if near else 9, dy=-6 if near else -5, bold=True)
        ax.dot(a[0] + b[0], a[1] + b[1], "ink")
        ax.label(a[0] + b[0], a[1] + b[1], "one of each", "ink", 13, "end" if near else "start", dx=-10 if near else 10, dy=-8)
        f.text(x0 + 123, 306, names[0], "ink", 13)
        f.text(x0, 22, names[1], "ink", 13, "start")
    return f


@figure("iv-lens")
def _():
    f = Fig(600, 256, "A flower on the left, a lens in the middle, the sensor on the right. Three rays leave the top of the flower with different slopes, are bent in the lens and meet again in one point on the sensor, below the axis. The distances a and b are marked.")
    x0, xl, xs, ay = 70, 340, 475, 108
    h = 58
    f.line(30, ay, 570, ay, "muted", 1.4)
    m = (xs - xl) / (xl - x0)
    for y in (h, 6, -46):
        f.line(x0, ay - h, xl, ay - y, "active", 2)
        f.line(xl, ay - y, xs, ay + m * h, "active", 2)
    f.line(x0, ay, x0, ay - h, "done", 5, arrow=True)
    f.line(xs, ay, xs, ay + m * h, "done", 5, arrow=True)
    lens = [(xl + 13 * (1 - (t / 82) ** 2), ay + t) for t in range(-82, 83, 4)]
    f.poly(lens + [(2 * xl - x, y) for x, y in reversed(lens)], "path", "path", 2, closed=True)
    f.line(xs + 5, ay - 60, xs + 5, ay + 66, "ink", 3)
    f.text(x0 - 4, ay - h - 16, "flower", "done", 14, bold=True)
    f.text(xl, 14, "lens", "path", 14, bold=True)
    f.text(xs + 5, ay - 72, "sensor", "ink", 14, bold=True)
    for a, b, s in ((x0, xl, "a"), (xl, xs, "b")):
        f.line(a + 4, 212, b - 4, 212, "ink", 1.4, arrow=True)
        f.line(b - 4, 212, a + 4, 212, "ink", 1.4, arrow=True)
        f.text((a + b) / 2, 230, s, "ink", 15, bold=True)
    return f


@figure("iv-cipher")
def _():
    f = Fig(620, 268, "Two rows with the same equation, cipher C equals key K times message P. For the receiver C and K are known and P is looked for: K inverse times C. For the opponent C and P are known and K is looked for: C times P inverse.")
    for r, (who, known, how) in enumerate((("the receiver", (True, True, False), "P = K⁻¹C"), ("the opponent", (True, False, True), "K = CP⁻¹"))):
        y = 78 + 124 * r
        f.text(20, y - 50, who, "ink", 15, "start", bold=True)
        for k, (name, sub, x) in enumerate((("C", "cipher", 76), ("K", "key", 214), ("P", "message", 344))):
            colour = "done" if known[k] else "active"
            f.rect(x - 50, y - 30, 100, 60, colour, colour if not known[k] else "muted", 2.6, dash=not known[k], r=8)
            f.text(x, y - 9, name, colour, 18, bold=True)
            f.text(x, y + 13, sub if known[k] else f"{sub} ?", colour, 13)
        f.text(145, y, "=", "ink", 20, bold=True)
        f.text(279, y, "·", "ink", 22, bold=True)
        f.line(406, y, 448, y, "ink", 2.4, arrow=True)
        f.text(464, y, how, "active", 18, "start", bold=True)
    return f


# -- 12.8 determinants ----------------------------------------------------------------


@figure("dt-slide")
def _():
    f = Fig(700, 246, "Three tiles with the same area. The first has the edges 1.3, 0.2 and 0.3, 1.1. The second has the edges 1.3, 0.2 and 0, 1.05. The third is an upright rectangle, 1.3 wide and 1.05 high.")
    u = 120
    v1 = 1.1 - 0.3 / 1.3 * 0.2
    for k, (a, b, name) in enumerate((((1.3, 0.2), (0.3, 1.1), "the pressed tile"), ((1.3, 0.2), (0, v1), "left edge slid"), ((1.3, 0), (0, v1), "lower edge slid"))):
        x0, y0 = 44 + 238 * k, 206
        P = lambda p: (x0 + u * p[0], y0 - u * p[1])
        c = (a[0] + b[0], a[1] + b[1])
        if k:
            old = (((1.3, 0.2), (0.3, 1.1)), ((1.3, 0.2), (0, v1)))[k - 1]
            f.poly([P((0, 0)), P(old[0]), P((old[0][0] + old[1][0], old[0][1] + old[1][1])), P(old[1])], "muted", None, 1.4, closed=True, dash=True)
        f.poly([P((0, 0)), P(a), P(c), P(b)], "active", "active", 1.4, closed=True)
        f.line(*P((0, 0)), *P(a), "path", 3.4, arrow=True)
        f.line(*P((0, 0)), *P(b), "done", 3.4, arrow=True)
        f.text(x0 + u * 0.68, y0 + 26, name, "ink", 14, bold=True)
        mid = P((c[0] / 2, c[1] / 2))
        f.text(*mid, "1.37", "ink", 16, bold=True)
        s, t = (("(1.3, 0.2)", "(0.3, 1.1)"), ("(1.3, 0.2)", "(0, 1.054)"), ("(1.3, 0)", "(0, 1.054)"))[k]
        f.text(P(a)[0] - 6, P(a)[1] + 20 if k < 2 else y0 - 14, s, "path", 13, "end" if k == 2 else "middle", bold=True)
        f.text(P(b)[0] + (4 if k == 0 else 34), P(b)[1] - (14 if k == 0 else 30), t, "done", 13, bold=True)
    return f


@figure("dt-add")
def _():
    f = Fig(560, 270, "Two slanted tiles, one on top of the other, both with the same horizontal base u. The lower one has the second edge v, the upper one w. A dashed tile from the bottom to the top has the edge v plus w. On the right the two heights add up to the whole height.")
    x0, y0, k = 60, 236, 92
    P = lambda x, y: (x0 + k * x, y0 - k * y)
    v, w, b = (0.95, 1.05), (-0.45, 1.2), 3.2
    s = (v[0] + w[0], v[1] + w[1])
    f.poly([P(0, 0), P(b, 0), P(b + v[0], v[1]), P(*v)], "path", "path", 1.2, closed=True)
    f.poly([P(*v), P(b + v[0], v[1]), P(b + s[0], s[1]), P(*s)], "done", "done", 1.2, closed=True)
    f.poly([P(0, 0), P(b, 0), P(b + s[0], s[1]), P(*s)], "active", None, 2.2, closed=True, dash=True)
    f.line(*P(0, 0), *P(b, 0), "ink", 3.2, arrow=True)
    f.line(*P(0, 0), *P(*v), "path", 3.2, arrow=True)
    f.line(*P(*v), *P(*s), "done", 3.2, arrow=True)
    f.line(*P(0, 0), *P(*s), "active", 3.2, arrow=True)
    f.text(P(b / 2, 0)[0], y0 + 18, "u", "ink", 15, bold=True)
    f.text(P(v[0] * 0.5, 0)[0] + 20, P(0, v[1] * 0.5)[1] + 2, "v", "path", 15, bold=True)
    f.text(P(v[0] + w[0] * 0.5, 0)[0] + 16, P(0, v[1] + w[1] * 0.5)[1], "w", "done", 15, bold=True)
    f.text(P(s[0] * 0.5, 0)[0] - 26, P(0, s[1] * 0.62)[1], "v + w", "active", 15, bold=True)
    for lo, hi, c, t in ((0, v[1], "path", "height of v"), (v[1], s[1], "done", "height of w")):
        f.line(P(4.32, 0)[0], P(0, lo)[1] - 2, P(4.32, 0)[0], P(0, hi)[1] + 2, c, 2.4, arrow=True)
        f.text(P(4.32, 0)[0] + 8, P(0, (lo + hi) / 2)[1], t, c, 13, "start", bold=True)
    return f


@figure("dt-colours")
def _():
    f = Fig(520, 396, "A chart with two axes from 0 to 0.8. A triangle with the corners red at 0.64, 0.33, green at 0.30, 0.60 and blue at 0.15, 0.06. A larger triangle with the same blue corner, with red at 0.68, 0.32 and green at 0.265, 0.69. Daylight is a point inside both.")
    ax = _panel(f, (52, 26, 420, 330), (0, 0.95), (0, 0.746), 0.1, (0, 0.2, 0.4, 0.6, 0.8), (0.2, 0.4, 0.6))
    R, G, B, W, P, Q = (0.64, 0.33), (0.30, 0.60), (0.15, 0.06), (0.3127, 0.3290), (0.68, 0.32), (0.265, 0.69)
    ax.area([P, Q, B], "compare")
    ax.area([R, G, B], "path")
    for tri, c, dash in (((P, Q, B), "compare", True), ((R, G, B), "path", False)):
        for p, q in zip(tri, tri[1:] + tri[:1]):
            ax.seg(*p, *q, c, 2.4, dash=dash)
    ax.dot(*W, "ink")
    ax.label(*W, "daylight", "ink", 13, "start", dx=9, dy=-6, bold=True)
    ax.label(*R, "red", "path", 13.5, "end", dx=-24, dy=1, bold=True)
    ax.label(*G, "green", "path", 13.5, dx=14, dy=52, bold=True)
    ax.label(*B, "blue", "path", 13.5, "end", dx=-9, dy=2, bold=True)
    ax.label(*P, "the expensive screen", "compare", 13, "start", dx=9, dy=0, bold=True)
    f.text(262, 388, "first number", "ink", 13)
    f.text(52, 10, "second number", "ink", 13, "start")
    return f


@figure("dt-two")
def _():
    f = Fig(560, 232, "On the left a small square tile. On the right a long tile whose two edges point in almost the same direction. The right tile has the larger area.")
    P = lambda x0, p: (x0 + 40 * p[0], 180 - 40 * p[1])
    f.poly([P(90, q) for q in ((0, 0), (0.8, 0), (0.8, 0.8), (0, 0.8))], "active", "active", 1.2, closed=True)
    a, b = (3.0, 1.75), (2.75, 2.05)
    f.poly([P(290, (0, 0)), P(290, a), P(290, (a[0] + b[0], a[1] + b[1])), P(290, b)], "active", "active", 1.2, closed=True)
    for x0, p, q in ((90, (0.8, 0), (0, 0.8)), (290, a, b)):
        f.line(*P(x0, (0, 0)), *P(x0, p), "path", 3.2, arrow=True)
        f.line(*P(x0, (0, 0)), *P(x0, q), "done", 3.2, arrow=True)
    f.text(106, 206, "small and safe", "ink", 14, bold=True)
    f.text(400, 206, "larger and dangerous", "ink", 14, bold=True)
    return f


@figure("dt-puzzle")
def _():
    f = Fig(680, 262, "On the left a square of 8 by 8, cut into two triangles with the sides 8 and 3 and two pieces with the parallel sides 3 and 5. On the right the same four pieces fill a rectangle of 13 by 5, except for a very thin gap along its diagonal.")
    k = 26
    def put(x0, y0, w, h, pieces):
        P = lambda p: (x0 + k * p[0], y0 - k * p[1])
        for pts, c in pieces:
            f.poly([P(p) for p in pts], c, c, 0, closed=True)
        for i in range(w + 1):
            f.line(x0 + k * i, y0, x0 + k * i, y0 - k * h, "muted", 0.8)
        for j in range(h + 1):
            f.line(x0, y0 - k * j, x0 + k * w, y0 - k * j, "muted", 0.8)
        for pts, c in pieces:
            f.poly([P(p) for p in pts], c, None, 2, closed=True)
    put(16, 226, 8, 8, (([(0, 5), (8, 5), (8, 8)], "path"), ([(0, 5), (8, 8), (0, 8)], "done"), ([(0, 0), (3, 0), (5, 5), (0, 5)], "compare"), ([(3, 0), (8, 0), (8, 5), (5, 5)], "active")))
    put(320, 190, 13, 5, (([(0, 0), (8, 0), (8, 3)], "path"), ([(13, 5), (5, 5), (5, 2)], "done"), ([(0, 0), (0, 5), (5, 5), (5, 2)], "compare"), ([(8, 0), (13, 0), (13, 5), (8, 3)], "active")))
    f.text(120, 246, "8 · 8 = 64", "ink", 15, bold=True)
    f.text(489, 246, "5 · 13 = 65", "ink", 15, bold=True)
    return f


@figure("dt-villages")
def _():
    f = Fig(330, 232, "Four villages at the corners of a square, A at the upper left, B at the upper right, C at the lower right, D at the lower left. Paths run along the four sides and along the diagonal from A to C.")
    at = {"A": (55, 46), "B": (275, 46), "C": (275, 186), "D": (55, 186)}
    for p, q in ("AB", "BC", "CD", "DA", "AC"):
        f.line(*at[p], *at[q], "path", 4)
    for name, (x, y) in at.items():
        f.circle(x, y, 21, "ink", "muted", 2)
        f.text(x, y, name, "ink", 16, bold=True)
    return f


@figure("dt-three")
def _():
    f = Fig(600, 300, "A curve over the similarity of results 1 and 2. It begins with 0 at 0.28, rises to 0.13 at 0.64 and falls back to 0 at 1. The points at 0.5 and 0.6 are marked, and the second lies higher.")
    ax = _panel(f, (70, 30, 500, 220), (0, 1.06), (0, 0.155), 0.1, (0, 0.2, 0.4, 0.6, 0.8, 1), ())
    for v in (0.05, 0.1, 0.15):
        f.text(62, ax.Y(v), f"{v:.2f}", "muted", 11, "end")
    D = lambda s: 1 + 2 * 0.64 * s - s * s - 1.28
    ax.area([(0, 0), (0.28, 0), (0.28, 0.155), (0, 0.155)], "muted")
    f.text(ax.X(0.14), ax.Y(0.085), "not", "muted", 13)
    f.text(ax.X(0.14), ax.Y(0.085) + 17, "possible", "muted", 13)
    ax.plot(D, "active", 3, domain=(0.28, 1))
    for s, t, dx, dy in ((0.5, "0.11", -10, -12), (0.6, "0.128", 0, -15)):
        ax.seg(s, 0, s, D(s), "path", 1.4, dash=True)
        ax.dot(s, D(s), "path")
        ax.label(s, D(s), t, "path", 13.5, "end" if s < 0.55 else "middle", dx=dx, dy=dy if s < 0.55 else -16, bold=True)
    f.text(320, 290, "similarity of results 1 and 2", "ink", 13)
    f.text(70, 14, "determinant of the group of three", "ink", 13, "start")
    return f


# -- 12.9 subspaces, basis, dimension and rank ----------------------------------------------------------------


@figure("rk-cooker")
def _():
    f = Fig(560, 306, "A flat four-cornered base with a foot at each corner, seen from the front and above. Under each foot stands a post for the height of the floor: 0 front left, 2 front right, 9 back right, 4 back left. Three feet stand on their posts. The foot at the back left hangs 3 above its post.")
    k = 11
    P = lambda u, d, h=0: (62 + 316 * u + 150 * d, 272 - 96 * d - k * h)
    floor, feet = (0, 2, 9, 4), (0, 2, 9, 7)
    at = ((0, 0), (1, 0), (1, 1), (0, 1))
    f.poly([P(*p) for p in at], "muted", None, 1.4, closed=True, dash=True)
    leg = 30
    top = [(P(*p, h)[0], P(*p, h)[1] - leg) for p, h in zip(at, feet)]
    f.poly(top, "active", "active", 2.4, closed=True)
    f.line(*top[0], *top[2], "path", 2.6)
    f.line(*top[1], *top[3], "done", 2.6, dash=True)
    for i, (p, h, g) in enumerate(zip(at, floor, feet)):
        x, y = P(*p)
        f.line(x, y, x, P(*p, h)[1], "compare", 9)
        f.line(x - 13, P(*p, h)[1], x + 13, P(*p, h)[1], "compare", 3)
        fx, fy = P(*p, g)
        f.line(fx, fy - leg, fx, fy - 1, "ink", 5)
        f.text(x + (24 if p[0] else -24), y + 2, f"{h}", "compare", 14, bold=True)
        f.text(fx + (24 if p[0] else -24), fy - leg + 2, f"{i + 1}", "ink", 15, bold=True)
    x, y = P(0, 1, 5.5)
    f.text(x + 22, y + 15, "3 mm", "warn", 13.5, "start", bold=True)
    f.line(x + 14, P(0, 1, 4)[1], x + 14, P(0, 1, 7)[1], "warn", 2.6)
    f.text(16, 14, "foot number at the top, height of the floor below", "muted", 12.5, "start")
    return f


@figure("rk-sets")
def _():
    f = Fig(696, 214, "Four small planes. A line through 0, marked yes. A line that misses 0, with two members and their sum outside. The upper right quarter, with a member and its opposite outside. Two lines that cross in 0, with one member on each and their sum outside.")
    names = (("line through 0", "yes"), ("line beside 0", "no"), ("one quarter", "no"), ("two lines", "no"))
    for i, (name, ok) in enumerate(names):
        ax = _plane(f, (14 + 172 * i, 14, 152, 152), (-3, 3), (-3, 3))
        if i == 0:
            ax.seg(-3, -1.5, 3, 1.5, "active", 3)
            for x in (-2, 1.2, 2.4):
                ax.dot(x, x / 2, "active")
        if i == 1:
            ax.seg(-3, 2.5, 3, -0.5, "active", 3)
            p, q = (-0.6, 1.3), (1.4, 0.3)
            ax.dot(*p, "active"), ax.dot(*q, "active")
            s = (p[0] + q[0], p[1] + q[1])
            ax.seg(*p, *s, "warn", 1.8, dash=True), ax.seg(*q, *s, "warn", 1.8, dash=True)
            ax.dot(*s, "warn")
        if i == 2:
            ax.area([(0, 0), (3, 0), (3, 3), (0, 3)], "active")
            ax.dot(1.6, 1.2, "active"), ax.seg(1.6, 1.2, -1.6, -1.2, "warn", 1.8, dash=True), ax.dot(-1.6, -1.2, "warn")
        if i == 3:
            ax.seg(-3, 0, 3, 0, "active", 3), ax.seg(0, -3, 0, 3, "active", 3)
            ax.seg(1.8, 0, 1.8, 1.5, "warn", 1.8, dash=True), ax.seg(0, 1.5, 1.8, 1.5, "warn", 1.8, dash=True)
            ax.dot(1.8, 0, "active"), ax.dot(0, 1.5, "active"), ax.dot(1.8, 1.5, "warn")
        f.text(90 + 172 * i, 184, name, "ink", 13.5, bold=True)
        f.text(90 + 172 * i, 203, ok, "done" if i == 0 else "warn", 13.5, bold=True)
    return f


@figure("rk-counts")
def _():
    f = Fig(470, 176, "Two rows of boxes. The five inputs are three boxes that get through and two that get lost. The four outputs are three boxes that are free and one that is a condition.")
    w, h, x0 = 56, 44, 104
    for y, n, name, rest, colour in ((14, 5, "5 inputs", "gets lost", "warn"), (104, 4, "4 outputs", "condition", "compare")):
        f.text(x0 - 12, y + h / 2, name, "ink", 14, "end", bold=True)
        for i in range(n):
            f.rect(x0 + i * (w + 4), y, w, h, "active" if i < 3 else colour, "active" if i < 3 else colour, 1.8, r=5)
        f.text(x0 + (3 * w + 8) / 2, y + h + 15, "rank 3", "active", 13.5, bold=True)
        f.text(x0 + 3 * (w + 4) + ((n - 3) * (w + 4) - 4) / 2, y + h + 15, rest, colour, 13.5, bold=True)
    for i in range(3):
        x = x0 + i * (w + 4) + w / 2
        f.line(x, 82, x, 100, "muted", 2, arrow=True)
    return f


@figure("rk-arm")
def _():
    f = Fig(336, 356, "An arm seen from above: shoulder at 0, 0, elbow at 3, 0, wrist at 1, 2, fingertip at 0, 4. A dashed arm has the same shoulder and fingertip, but the elbow is further forward and the wrist further to the left.")
    k = 72
    P = lambda x, y: (62 + k * x, 316 - k * y)
    one = ((0, 0), (3, 0), (1, 2), (0, 4))
    two = ((0, 0), (2.9344, 0.6237), (0.3590, 1.7929), (0, 4))
    for p, q in zip(two, two[1:]):
        f.line(*P(*p), *P(*q), "compare", 5, dash=True)
    for x, y in two[1:3]:
        f.circle(*P(x, y), 6, "compare", "compare", 2)
    for i, (p, q) in enumerate(zip(one, one[1:])):
        f.line(*P(*p), *P(*q), "active", (15, 12, 9)[i])
    for x, y in one[:3]:
        f.circle(*P(x, y), 7, "ink", "ink", 2)
    f.circle(*P(0, 4), 6, "warn", "warn", 2)
    for (x, y), s, dx, dy, a in ((one[0], "shoulder", 6, 24, "middle"), (one[1], "elbow", -4, 24, "middle"), (one[2], "wrist", 16, -8, "start"), (one[3], "fingertip", 16, 0, "start")):
        f.text(P(x, y)[0] + dx, P(x, y)[1] + dy, s, "ink", 14, a, bold=True)
    return f


@figure("rk-heights")
def _():
    f = Fig(520, 306, "Five points A to E with seven arrows between them. They form three triangles: A, B, C with the sum 0, A, C, D with the sum minus 0.10, and C, D, E with the sum 0.")
    at = {"A": (44, 150), "B": (180, 34), "C": (306, 142), "D": (190, 268), "E": (470, 238)}
    rows = (("A", "B", "+3.20", -14, -12), ("B", "C", "+1.45", 26, -8), ("A", "C", "+4.65", 6, -12), ("C", "D", "−2.10", -33, 9), ("D", "E", "+5.05", 8, 18), ("C", "E", "+2.95", 26, -12), ("A", "D", "+2.65", -28, 10))
    for p, q, name, dx, dy in rows:
        (x1, y1), (x2, y2) = at[p], at[q]
        d = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / d, (y2 - y1) / d
        colour = "warn" if name == "+2.65" else "path"
        f.line(x1 + 15 * ux, y1 + 15 * uy, x2 - 17 * ux, y2 - 17 * uy, colour, 2.4, arrow=True)
        f.text((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, name, colour, 13.5, bold=True)
    for p, (x, y) in at.items():
        f.circle(x, y, 13, "ink", None, 2)
        f.text(x, y, p, "ink", 14, bold=True)
    for x, y, s, c in ((178, 106, "sum 0", "done"), (156, 180, "sum −0.10", "warn"), (330, 212, "sum 0", "done")):
        f.text(x, y, s, c, 14, bold=True)
    return f


@figure("rk-wells")
def _():
    f = Fig(400, 372, "A chart with calcium from 0 to 120 to the right and sodium from 0 to 120 upwards. The wells 4, 1, 2 and 3 lie on one falling line, from 92, 18 to 40, 70. The line goes on dashed to 110, 0 and to 0, 110. Well 5 at 70, 52 lies above it.")
    ax = _panel(f, (52, 30, 320, 300), (0, 120), (0, 120), 20, (0, 40, 80, 120), (40, 80, 120))
    ax.seg(92, 18, 40, 70, "active", 3)
    ax.seg(110, 0, 92, 18, "compare", 3, dash=True)
    ax.seg(40, 70, 0, 110, "compare", 3, dash=True)
    for x, y, s, c, dx, dy in ((80, 30, "1", "active", -11, 12), (60, 50, "2", "active", -11, 12), (40, 70, "3", "active", -11, 12), (92, 18, "4", "active", -11, 12), (70, 52, "5", "warn", 13, -9)):
        ax.dot(x, y, c)
        ax.label(x, y, s, c, 15, dx=dx, dy=dy, bold=True)
    ax.label(103, 9, "a spring", "compare", 13, "start", dx=8, dy=-6, bold=True)
    ax.label(20, 90, "a spring", "compare", 13, "start", dx=10, dy=-6, bold=True)
    f.text(212, 364, "calcium, mg per litre", "ink", 13)
    f.text(52, 14, "sodium, mg per litre", "ink", 13, "start")
    return f


@figure("rk-vision")
def _():
    f = Fig(420, 236, "Three pairs of bars. For the L cones 28.7 and 28.6, for the M cones 17.5 and 11.9, for the S cones 0.405 and 0.402.")
    base, top = 186, 150
    for i, (name, a, b) in enumerate((("L cones", 28.71, 28.63), ("M cones", 17.451, 11.89), ("S cones", 0.405, 0.402))):
        x = 40 + 130 * i
        for j, (v, c) in enumerate(((a, "done"), (b, "compare"))):
            h = top * v / a
            f.rect(x + 42 * j, base - h, 36, h, c, c, 1.6, r=2)
            f.text(x + 42 * j + 18, base - h - 11, f"{v:.3f}" if i == 2 else f"{v:.1f}", c, 12.5, bold=True)
        f.text(x + 39, base + 18, name, "ink", 14, bold=True)
    f.line(24, base, 400, base, "muted", 1.6)
    f.rect(92, 215, 13, 13, "done", "done", 1.4, r=2)
    f.text(112, 222, "the green point", "ink", 13, "start")
    f.rect(238, 215, 13, 13, "compare", "compare", 1.4, r=2)
    f.text(258, 222, "the orange one", "ink", 13, "start")
    return f


@figure("rk-lora")
def _():
    f = Fig(560, 236, "A large square W0, plus the product of a tall thin table B and a wide thin table A.")
    s, t, y = 160, 14, 34
    f.rect(16, y, s, s, "muted", "muted", 1.8, r=2)
    f.text(16 + s / 2, y + s / 2 - 10, "the old matrix", "ink", 14, bold=True)
    f.text(16 + s / 2, y + s / 2 + 12, "stays as it is", "ink", 13)
    f.text(198, y + s / 2, "+", "ink", 24, bold=True)
    f.rect(232, y, t, s, "active", "active", 1.8, r=2)
    f.text(232 + t / 2, y - 14, "B", "active", 16, bold=True)
    f.text(268, y + s / 2, "·", "ink", 26, bold=True)
    f.rect(290, y + s / 2 - t / 2, s, t, "path", "path", 1.8, r=2)
    f.text(290 + s / 2, y + s / 2 - 22, "A", "path", 16, bold=True)
    f.text(16 + s / 2, y + s + 18, "d · k numbers", "muted", 13)
    f.text(340, y + s + 18, "r (d + k) numbers", "muted", 13)
    f.text(464, y + s / 2, "trained", "ink", 13.5, "start", bold=True)
    return f


# -- 12.10 change of basis ------------------------------------------------------------------------------------


class _Open(Axes):
    """The same units and helpers as Axes, but nothing is drawn: no grid and no axes."""

    def __init__(self, f, box, xr, yr):
        self.f, self.xr, self.yr = f, xr, yr
        self.x, self.y, self.w, self.h = box


def _streaks(ax, box, slope, gap, colour, width=1.0):
    """Parallel lines of one slope, clipped to a box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    ends = [y - slope * x for x in (x0, x1) for y in (y0, y1)]
    c = min(ends) + gap / 2
    while c < max(ends):
        hits = [(x, slope * x + c) for x in (x0, x1) if y0 <= slope * x + c <= y1]
        hits += [((y - c) / slope, y) for y in (y0, y1) if x0 < (y - c) / slope < x1]
        if len(hits) >= 2:
            ax.seg(*hits[0], *hits[1], colour, width)
        c += gap


@figure("cb-board")
def _():
    f = Fig(560, 330, "A square board with the grain running up to the right. From the lower left corner two ways lead to the lower right corner: straight along the edge, or 80 along the grain and then 60 back across the grain. A dashed outline shows the board after drying, with leaning edges.")
    ax = _Open(f, (20, 14, 520, 286), (-32, 168), (-8, 102))
    ax.area([(0, 0), (100, 0), (100, 100), (0, 100)], "compare")
    _streaks(ax, (0, 0, 100, 100), 0.75, 11, "compare", 1.2)
    for p, q in (((0, 0), (100, 0)), ((100, 0), (100, 100)), ((100, 100), (0, 100)), ((0, 100), (0, 0))):
        ax.seg(*p, *q, "ink", 2)
    A = ((0.946, 0.072), (0.072, 0.904))
    corner = [(0, 0), (94.6, 7.2), (101.8, 97.6), (7.2, 90.4)]
    for p, q in zip(corner, corner[1:] + corner[:1]):
        ax.seg(*p, *q, "warn", 2, dash=True)
    _arrow(ax, 64, 48, "active", "", width=3.4)
    ax.label(29, 34, "80", "active", 17, bold=True)
    _arrow(ax, 36, -48, "done", "", 64, 48, width=3.4)
    ax.label(75, 19, "60 back", "done", 15, "end", bold=True)
    ax.label(50, 0, "100", "ink", 14, dy=17, bold=True)
    ax.dot(100, 0, "ink")
    ax.label(104, 0, "(100, 0)", "ink", 13.5, "start", bold=True)
    ax.label(104, 0, "or (80, −60)", "active", 13.5, "start", dy=17, bold=True)
    _arrow(ax, 20, 15, "active", "", 124, 62)
    ax.label(146, 80, "u, along", "active", 13.5, "middle", bold=True)
    _arrow(ax, -15, 20, "done", "", 124, 62)
    ax.label(106, 89, "v, across", "done", 13.5, "start", bold=True)
    return f


@figure("cb-route")
def _():
    f = Fig(560, 236, "Four boxes at the corners of a rectangle. At the top an arrow A leads from the fresh board to the dry board, in the language of the edges. Below are the same two in the language of the grain, joined by an arrow D. An arrow P inverse leads down on the left, an arrow P leads up on the right.")
    boxes = ((20, 24, "fresh, edges", "(100, 0)"), (380, 24, "dry, edges", "(98.2, 2.4)"), (20, 158, "fresh, grain", "(80, −60)"), (380, 158, "dry, grain", "(80, −57)"))
    for i, (x, y, name, value) in enumerate(boxes):
        f.rect(x, y, 160, 56, "ink" if i < 2 else "active", None, 1.8, r=8)
        f.text(x + 80, y + 21, name, "ink" if i < 2 else "active", 13.5)
        f.text(x + 80, y + 43, value, "ink" if i < 2 else "active", 15, bold=True)
    f.line(188, 52, 370, 52, "warn", 2.6, arrow=True)
    f.text(279, 40, "A, hard to see", "warn", 14, bold=True)
    f.line(188, 186, 370, 186, "done", 2.6, arrow=True)
    f.text(279, 174, "D = diag(1, 0.95)", "done", 14, bold=True)
    f.line(100, 86, 100, 150, "active", 2.6, arrow=True)
    f.text(112, 122, "P⁻¹ (1st step)", "active", 14, "start", bold=True)
    f.line(460, 152, 460, 88, "active", 2.6, arrow=True)
    f.text(448, 122, "P (3rd step)", "active", 14, "end", bold=True)
    f.text(279, 206, "2nd step", "done", 13)
    return f


@figure("cb-honey")
def _():
    f = Fig(560, 372, "A map of hexagons. The castle is in the middle. An arrow u leads to the right neighbour, an arrow v to the upper right neighbour, and v minus u to the upper left one. A ship at (3, 2) turns by 60 degrees to (−2, 5).")
    h = math.sqrt(3) / 2
    place = lambda a, b: (a + b / 2, b * h)
    ax = _Open(f, (12, 12, 536, 348), (-3.6, 5.2), (-0.95, 4.763))
    r = 1 / math.sqrt(3)
    for b in range(-1, 6):
        for a in range(-7, 7):
            x, y = place(a, b)
            if not (-3.2 < x < 4.8 and -0.6 < y < 4.5):
                continue
            pts = [(ax.X(x + r * math.sin(math.pi * k / 3)), ax.Y(y + r * math.cos(math.pi * k / 3))) for k in range(6)]
            f.poly(pts, "muted", None, 1, closed=True)
    arc = [(math.hypot(*place(3, 2)) * math.cos(t), math.hypot(*place(3, 2)) * math.sin(t)) for t in [math.atan2(place(3, 2)[1], place(3, 2)[0]) + math.pi / 3 * k / 40 for k in range(41)]]
    for p, q in zip(arc[::2], arc[1::2]):
        ax.seg(*p, *q, "warn", 2)
    _arrow(ax, *place(1, 0), "active", "", width=3.2)
    _arrow(ax, *place(0, 1), "done", "", width=3.2)
    _arrow(ax, *place(-1, 1), "compare", "", width=3.2)
    ax.label(*place(1, 0), "u", "active", 15, dx=14, dy=5, bold=True)
    ax.label(*place(0, 1), "v", "done", 15, dx=12, dy=-6, bold=True)
    ax.label(*place(-1, 1), "v − u", "compare", 14, dx=-8, dy=-12, bold=True)
    ax.dot(0, 0, "ink")
    ax.label(0, 0, "castle", "ink", 13, dy=22, bold=True)
    for a, b, name in ((3, 2, "ship (3, 2)"), (-2, 5, "(−2, 5)")):
        ax.dot(*place(a, b), "warn")
        ax.label(*place(a, b), name, "warn", 14, dy=22, bold=True)
    return f


@figure("cb-robot")
def _():
    f = Fig(452, 396, "The hand starts at 0. The hole is at (3, 4). With the wrong table the hand goes to (3, −4) and then to (10.7, −6.2), away from the hole. The right step leads straight to the hole.")
    ax = _panel(f, (40, 16, 394, 348), (-2, 11.6), (-7, 5), 2, xs=(-2, 0, 2, 4, 6, 8, 10), ys=(-6, -4, -2, 0, 2, 4))
    _arrow(ax, 3, 4, "done", "", width=3.4)
    ax.label(1.75, 3.35, "right", "done", 14, "end", bold=True)
    _arrow(ax, 3, -4, "warn", "", width=3)
    _arrow(ax, 7.68, -2.24, "warn", "", 3, -4, width=3)
    ax.label(1.0, -2.9, "1st", "warn", 14, "end", bold=True)
    ax.label(6.6, -4.3, "2nd", "warn", 14, bold=True)
    ax.seg(3, 4, 3, -4, "muted", 1.4, dash=True)
    ax.label(3.2, -1.5, "now 8 away", "muted", 13, "start")
    ax.seg(3, 4, 10.68, -6.24, "muted", 1.4, dash=True)
    ax.label(7.5, -1.1, "now 12.8 away", "muted", 13, "start")
    ax.dot(3, 4, "ink")
    ax.label(3, 4, "hole", "ink", 14, "start", dx=9, dy=-3, bold=True)
    ax.dot(0, 0, "ink", hollow=True)
    ax.label(0, 0, "hand", "ink", 14, "end", dx=-9, dy=-6, bold=True)
    return f


@figure("cb-water")
def _():
    f = Fig(560, 300, "A cut through the ground. Thin layers fall to the right. A leaking tank at the left. An arrow for the push goes straight to the right, to a test well that ends at the depth of the tank. An arrow for the water goes down to the right, under the well.")
    ax = _Open(f, (14, 12, 532, 276), (-14, 119), (-60, 9))
    _streaks(ax, (-14, -60, 119, 0), -0.75, 9, "muted", 1.1)
    ax.seg(-14, 0, 119, 0, "ink", 2)
    f.rect(ax.X(-9), ax.Y(-3), ax.X(9) - ax.X(-9), ax.Y(-10) - ax.Y(-3), "ink", "compare", 2, r=5)
    ax.label(0, 3, "tank", "ink", 14, bold=True)
    for x in (70, 92):
        ax.seg(x, 1.5, x, -13, "ink", 5)
    ax.label(81, 3.5, "test wells", "ink", 14, bold=True)
    _arrow(ax, 50, 0, "active", "", 10, -8, width=3)
    ax.label(42, -5, "push", "active", 14.5, bold=True)
    _arrow(ax, 67.6, -43.2, "warn", "", 4, -11, width=4)
    ax.label(56, -34, "water", "warn", 15, "start", bold=True)
    ax.label(-10, -50, "layers", "muted", 13.5, "start", bold=True)
    return f


@figure("cb-swings")
def _():
    f = Fig(640, 300, "Two curves over 45 seconds. The first swing starts with 40 centimetres, dies down to nothing at 21.7 seconds and grows again. The second starts at rest, is at its largest at 21.7 seconds and dies down again.")
    w = math.sqrt(4.6)
    for y, name, g, colour in ((14, "first", lambda t: 20 * math.cos(2 * t) + 20 * math.cos(w * t), "active"), (152, "second", lambda t: 20 * math.cos(2 * t) - 20 * math.cos(w * t), "done")):
        ax = _panel(f, (46, y, 580, 116), (0, 45), (-46, 46), 0, xs=(0, 10, 30, 40) if y > 100 else (), ys=(-40, 0, 40))
        points = [(45 * k / 700, g(45 * k / 700)) for k in range(701)]
        f.poly([(ax.X(a), ax.Y(b)) for a, b in points], colour, None, 1.8)
        t = math.pi / (w - 2)
        ax.seg(t, -46, t, 46, "warn", 1.6, dash=True)
        if y > 100:
            f.text(ax.X(t), y + 130, "21.7", "warn", 11.5, bold=True)
    f.text(610, 296, "seconds", "muted", 12, "end")
    return f


@figure("cb-quarot")
def _():
    f = Fig(600, 268, "Two bar charts with thin lines for the steps. On the left the entries 21, 1, −1, 1 with steps of 3: only the first bar reaches a step. On the right the entries 11, 9, 11, 11 with steps of 1.57: every bar ends close to a step.")
    for x, title, bars, note in ((44, "as it is: 21, 1, −1, 1", (21, 1, -1, 1), "one step is 3, error 1.73"), (344, "turned: 11, 9, 11, 11", (11, 9, 11, 11), "one step is 1.57, error 0.43")):
        ax = _Open(f, (x, 34, 240, 196), (0, 4), (-3.4, 22))
        step = max(bars) / 7
        for k in range(-2, 8):
            if k * step > -3.4:
                ax.seg(0, k * step, 4, k * step, "muted", 1.6 if k == 0 else 0.8)
        for i, b in enumerate(bars):
            lo, hi = sorted((0, b))
            f.rect(ax.X(i + 0.28), ax.Y(hi), ax.X(i + 0.72) - ax.X(i + 0.28), max(ax.Y(lo) - ax.Y(hi), 1), "warn" if b == 21 else "active", "warn" if b == 21 else "active", 1.4)
            kept = round(b / step) * step
            ax.seg(i + 0.14, kept, i + 0.86, kept, "done", 3.4)
        f.text(x + 120, 20, title, "ink", 14, bold=True)
        f.text(x + 120, 250, note, "muted", 13)
    return f


# -- 12.11 eigenvalues and eigenvectors -------------------------------------------------------------------------


@figure("ev-ring")
def _():
    f = Fig(460, 420, "Sixteen thin arrows of equal length in all directions, and sixteen thick arrows showing where the wash sends them. Along (4, 3) thin and thick arrow lie on each other. Along (2, −1) the thick arrow is shorter but on the same line. All others have turned a little.")
    ax = _Open(f, (20, 10, 400, 400), (-1.25, 1.25), (-1.25, 1.25))
    for x, y, colour in ((0.8, 0.6, "done"), (2 / math.sqrt(5), -1 / math.sqrt(5), "warn")):
        ax.seg(-1.22 * x, -1.22 * y, 1.22 * x, 1.22 * y, colour, 1.2, dash=True)
    own = (math.degrees(math.atan2(3, 4)), math.degrees(math.atan2(-1, 2)))
    for d in (0, 18, 60, 90, 112, 132, 180, 198, 240, 270, 292, 312, own[0], own[0] + 180, own[1], own[1] + 180):
        c, s = math.cos(math.radians(d)), math.sin(math.radians(d))
        ax.seg(0, 0, c, s, "muted", 1.3, arrow=True)
        colour = "done" if d in (own[0], own[0] + 180) else "warn" if d in (own[1], own[1] + 180) else "active"
        ax.seg(0, 0, 0.88 * c + 0.16 * s, 0.06 * c + 0.92 * s, colour, 3 if colour == "active" else 4, arrow=True)
    ax.label(1.06, 0.93, "(4, 3)", "done", 15, bold=True)
    ax.label(1.13, 0.80, "stays", "done", 13)
    ax.label(1.10, -0.20, "(2, −1)", "warn", 15, bold=True)
    ax.label(1.10, -0.33, "times 0.8", "warn", 13)
    return f


@figure("ev-chalk")
def _():
    f = Fig(620, 250, "On the left an axle lying across the picture. Two outward arrows along a line that rises by 18 degrees, marked 90, two inward arrows across it, marked 10, and a crack at right angles to the pull. On the right a piece of chalk with a spiral crack at 45 degrees.")
    ax = _Open(f, (16, 24, 290, 200), (-14.5, 14.5), (-10, 10))
    for y in (-7, 7):
        ax.seg(-14.5, y, 14.5, y, "ink", 2)
    ax.seg(-14.5, 0, 14.5, 0, "muted", 1.1, dash=True)
    u, v = (3 / math.sqrt(10), 1 / math.sqrt(10)), (1 / math.sqrt(10), -3 / math.sqrt(10))
    for s in (1, -1):
        ax.seg(2.4 * s * u[0], 2.4 * s * u[1], 10 * s * u[0], 10 * s * u[1], "active", 4, arrow=True)
        ax.seg(5.4 * s * v[0], 5.4 * s * v[1], 3.2 * s * v[0], 3.2 * s * v[1], "done", 3, arrow=True)
    ax.seg(-6.9 * v[0] * 0.98, -6.9 * v[1] * 0.98, 6.9 * v[0] * 0.98, 6.9 * v[1] * 0.98, "warn", 1.6, dash=True)
    ax.label(10.6, 5.3, "90", "active", 16, bold=True)
    ax.label(4.2, -4.7, "10", "done", 15, bold=True)
    ax.label(-3.6, 5.4, "crack", "warn", 14, "end", bold=True)
    f.text(161, 240, "the axle: bent and twisted", "ink", 13.5, bold=True)
    x0, x1, y0, r = 346, 600, 124, 42
    f.rect(x0, y0 - r, x1 - x0, 2 * r, "ink", None, 2, r=4)
    pts, back = [], []
    for i in range(61):
        t = -math.pi / 2 + math.pi * i / 60
        pts.append((474 + r * t, y0 - r * math.sin(t)))
    f.poly(pts, "warn", None, 3)
    for i in range(41):
        t = math.pi / 2 + math.pi * i / 40 * 0.999
        back.append((474 + r * t, y0 - r * math.sin(t)))
    f.poly([p for p in back if p[0] < x1], "warn", None, 1.4, dash=True)
    for s in (1, -1):
        f.line(474 + s * 12 * 0.707 - (0 if s > 0 else 0), y0 + s * 12 * 0.707, 474 + s * 46 * 0.707, y0 + s * 46 * 0.707, "active", 3.4, arrow=True)
    f.text(474, 240, "chalk: only twisted", "ink", 13.5, bold=True)
    f.text(474, 66, "torn at right angles to the pull", "muted", 12.5)
    return f


@figure("ev-wheel")
def _():
    f = Fig(400, 372, "A flat wheel from above. Four weights on a cross at distance 1 and a slanted bar with weights at (1, 2) and (−1, −2). A line along the bar and a line at right angles to it are marked as quiet axes with 1 and 6. The x-axis is marked as shaking.")
    ax = _Open(f, (28, 14, 344, 344), (-2.9, 2.9), (-2.9, 2.9))
    f.circle(ax.X(0), ax.Y(0), 2.45 * 344 / 5.8, "muted", None, 1.6)
    ax.seg(-2.9, 0, 2.9, 0, "warn", 1.8, dash=True)
    ax.label(1.74, -0.22, "shakes", "warn", 13.5, bold=True)
    for x, y, colour, name, at in ((1, 2, "done", "1", (1.38, 2.42)), (2, -1, "active", "6", (2.62, -1.02))):
        n = 2.85 / math.sqrt(5)
        ax.seg(-n * x, -n * y, n * x, n * y, colour, 2.2)
        ax.label(*at, name, colour, 17, bold=True)
    ax.seg(-1, 0, 1, 0, "ink", 3), ax.seg(0, -1, 0, 1, "ink", 3)
    ax.seg(-1, -2, 1, 2, "ink", 5)
    for x, y in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 2), (-1, -2)):
        f.dot(ax.X(x), ax.Y(y), "ink", 8)
    return f


@figure("ev-branch")
def _():
    f = Fig(600, 296, "Two falling curves from 166.7, one with the factor 0.8 per week, one with 0.5. Points show their difference: 0, 50, 65, 64.5, 57.85 and then slowly down.")
    ax = _panel(f, (52, 16, 520, 240), (0, 14), (0, 180), 0, xs=(0, 2, 4, 6, 8, 10, 12, 14), ys=(0, 50, 100, 150))
    ax.plot(lambda t: 166.667 * 0.8 ** t, "active", 2.4)
    ax.plot(lambda t: 166.667 * 0.5 ** t, "done", 2.4)
    for n in range(15):
        a, b = 166.667 * 0.8 ** n, 166.667 * 0.5 ** n
        if 0 < n < 7:
            ax.seg(n, a, n, b, "muted", 1.2, dash=True)
        ax.dot(n, a - b, "warn")
    ax.label(3.6, 95, "part 1", "active", 14, "start", bold=True)
    ax.label(4.15, 21, "part 2", "done", 14, "start", bold=True)
    ax.label(6.4, 57, "cases in the hall = difference", "warn", 14, "start", bold=True)
    f.text(572, 288, "weeks", "muted", 12.5, "end")
    return f


@figure("ev-house")
def _():
    f = Fig(520, 270, "Two drawings of a house with two floors. On the left both floors have moved to the right, the upper one further. On the right the lower floor has moved to the right and the upper one to the left. Thin lines show the house at rest.")
    for x0, moves, name in ((140, (1, 1.618), "slow: swaying"), (390, (1, -0.618), "fast: snaking")):
        ys, half, unit = (222, 132, 42), 56, 34
        for i in range(3):
            f.line(x0 - half, ys[i], x0 + half, ys[i], "muted", 1.2, dash=True)
        at = [x0] + [x0 + unit * m for m in moves]
        for s in (-half, half):
            f.line(x0 + s, ys[0], x0 + s, ys[2], "muted", 1.2, dash=True)
            for i in range(2):
                a, b, ya, yb = at[i] + s, at[i + 1] + s, ys[i], ys[i + 1]
                f.poly([(a + (b - a) * (3 * t * t - 2 * t ** 3), ya + (yb - ya) * t) for t in [k / 20 for k in range(21)]], "ink", None, 2.6)
        f.line(x0 - half - 18, ys[0], x0 + half + 18, ys[0], "ink", 3)
        for i, m in enumerate(moves):
            f.line(at[i + 1] - half, ys[i + 1], at[i + 1] + half, ys[i + 1], "active", 9)
            y = ys[i + 1] - 16
            f.line(x0, y, x0 + unit * m, y, "warn", 2.8, arrow=True)
        f.text(x0, 254, name, "ink", 14, bold=True)
    return f


@figure("ev-nets")
def _():
    f = Fig(520, 236, "On the left a star: one computer in the middle, connected to four others. On the right a ring of five computers. Under both stands: largest eigenvalue 2. Under the star: 1.6 connections on average, under the ring: 2.")
    for x0, name, mean in ((130, "star", "1.6"), (390, "ring", "2")):
        y0, r = 92, 70
        spots = [(x0, y0)] + [(x0 + r * math.cos(math.radians(45 + 90 * k)), y0 - r * math.sin(math.radians(45 + 90 * k))) for k in range(4)] if name == "star" else [(x0 + r * math.cos(math.radians(90 + 72 * k)), y0 - r * math.sin(math.radians(90 + 72 * k))) for k in range(5)]
        pairs = [(0, k) for k in range(1, 5)] if name == "star" else [(k, (k + 1) % 5) for k in range(5)]
        for i, j in pairs:
            f.line(*spots[i], *spots[j], "ink", 2.2)
        for k, (x, y) in enumerate(spots):
            f.dot(x, y, "warn" if name == "star" and k == 0 else "active", 11)
        f.text(x0, 192, f"average {mean} connections", "muted", 13.5)
        f.text(x0, 216, "largest eigenvalue 2", "ink", 14.5, bold=True)
    return f


# -- 12.12 diagonalisation and matrix powers --------------------------------------------------------------------


def _chain(rows, x, k):
    for _i in range(k):
        x = [sum(p * q for p, q in zip(row, x)) for row in rows]
    return x


@figure("dp-days")
def _():
    f = Fig(600, 296, "Scooters in the upper town over ten days. Three rows of points start at 800, 400 and 0 and all run towards a dashed line at 200.")
    ax = _panel(f, (52, 16, 520, 240), (0, 10), (0, 800), 0, xs=(0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10), ys=(0, 200, 400, 600, 800))
    ax.seg(0, 200, 10, 200, "done", 1.8, dash=True)
    for start, colour in ((800, "active"), (400, "compare"), (0, "warn")):
        ax.plot(lambda t, s=start: 200 + (s - 200) * 0.6 ** t, colour, 2)
        for k in range(11):
            ax.dot(k, 200 + (start - 200) * 0.6 ** k, colour)
    ax.label(1.25, 575, "all start up", "active", 14, "start", bold=True)
    ax.label(1.3, 62, "all start down", "warn", 14, "start", bold=True)
    ax.label(9.95, 235, "steady: 200", "done", 14, "end", bold=True)
    f.text(572, 288, "days", "muted", 12.5, "end")
    return f


@figure("dp-split")
def _():
    f = Fig(430, 400, "The plane with the upper town to the right and the lower town upwards. All states lie on the line from (800, 0) to (0, 800). An arrow runs from the origin to (200, 600). From its tip an arrow runs along the line to (800, 0), and marks show how far it still reaches after one, two and three days.")
    ax = _Open(f, (44, 14, 364, 352), (-40, 880), (-20, 870))
    ax.seg(0, 0, 870, 0, "muted", 1.3, arrow=True)
    ax.seg(0, 0, 0, 860, "muted", 1.3, arrow=True)
    ax.seg(0, 800, 800, 0, "muted", 1.2, dash=True)
    ax.seg(0, 0, 200, 600, "done", 4, arrow=True)
    ax.seg(200, 600, 800, 0, "active", 3, arrow=True)
    for k in range(5):
        x = 200 + 600 * 0.6 ** k
        ax.dot(x, 800 - x, "active")
        if k < 4:
            ax.label(x, 800 - x, f"day {k}", "active", 13.5, "start", dx=9, dy=-14 if k == 0 else -5, bold=k == 0)
    ax.label(42, 105, "200 · (1, 3)", "done", 14.5, "start", dx=12, bold=True)
    ax.label(200, 600, "(200, 600)", "done", 13.5, "start", dx=8, dy=-14)
    ax.label(385, 330, "600 · (1, −1)", "active", 14.5, "end", dx=-8, dy=26, bold=True)
    f.text(408, 392, "upper town", "muted", 13, "end")
    ax.label(18, 848, "lower town", "muted", 13, "start")
    return f


@figure("dp-three")
def _():
    f = Fig(600, 236, "Above, a row of boxes with the letter A leads from x to A to the power k times x. Below, one arrow goes down through P inverse, one box holds D to the power k, and one arrow goes up through P to the same end.")
    y0, y1, w, h = 48, 178, 62, 44
    def box(x, y, s, colour):
        f.rect(x - w / 2, y - h / 2, w, h, colour, None, 2.2, r=8)
        f.text(x, y + 6, s, colour, 17, bold=True)
    f.text(40, y0 + 6, "x", "ink", 19, bold=True)
    f.text(556, y0 + 6, "Aᵏx", "ink", 19, bold=True)
    at = (126, 216, 390, 480)
    ends = [54] + [v for x in at for v in (x - w / 2, x + w / 2)] + [534]
    for i in range(0, len(ends), 2):
        if i == 4:
            f.line(ends[i] + 2, y0, 282, y0, "muted", 2, arrow=True)
            f.text(303, y0 + 5, ". . .", "muted", 18, bold=True)
            f.line(324, y0, ends[i + 1] - 4, y0, "muted", 2, arrow=True)
        else:
            f.line(ends[i] + 2, y0, ends[i + 1] - 4, y0, "muted", 2, arrow=True)
    for x in at:
        box(x, y0, "A", "warn")
    f.text(303, 16, "k times", "warn", 13.5)
    f.line(40, y0 + 18, 40, y1, "active", 2.4)
    f.line(40, y1, 268, y1, "active", 2.4, arrow=True)
    box(303, y1, "Dᵏ", "done")
    f.line(336, y1, 556, y1, "active", 2.4)
    f.line(556, y1, 556, y0 + 20, "active", 2.4, arrow=True)
    f.text(52, 120, "P⁻¹: into the net", "active", 14.5, "start", bold=True)
    f.text(544, 120, "P: back again", "active", 14.5, "end", bold=True)
    f.text(303, 226, "stretch, k steps at once", "done", 14, bold=True)
    return f


@figure("dp-forget")
def _():
    f = Fig(520, 330, "Two bars of height 1. In both, the lowest part is 0.1 to the upper town and 0.3 to the lower town. The remaining 0.6 of the left bar stays in the upper town, that of the right bar in the lower town.")
    base, unit = 286, 250
    for x, own, name in ((150, "up", "from the upper town"), (330, "down", "from the lower town")):
        y = base
        for size, where in ((0.1, "up"), (0.3, "down"), (0.6, own)):
            colour = "active" if where == "up" else "done"
            f.rect(x - 50, y - size * unit, 100, size * unit, colour, colour, 1.4)
            f.text(x, y - size * unit / 2 + 5, f"{size} {where}", "ink", 15 if size > 0.1 else 13.5, bold=size == 0.6)
            y -= size * unit
        f.text(x, base + 22, name, "ink", 13.5)
    cut = base - 0.4 * unit
    f.line(60, cut, 420, cut, "warn", 2, dash=True)
    f.text(430, cut + 54, "placed anew,", "warn", 13.5, "start", bold=True)
    f.text(430, cut + 72, "the same", "warn", 13.5, "start", bold=True)
    f.text(430, cut + 90, "for both", "warn", 13.5, "start", bold=True)
    f.text(430, cut - 76, "stays", "ink", 13.5, "start", bold=True)
    f.text(430, cut - 58, "where it is", "ink", 13.5, "start", bold=True)
    return f


@figure("dp-toads")
def _():
    f = Fig(600, 296, "Grown toads in years 0 to 10 as points: 17, then down to 11.9, then up to 74. A dashed curve starts at 12 and grows by a fifth each year.")
    ax = _panel(f, (52, 16, 520, 240), (0, 10), (0, 80), 0, xs=(0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10), ys=(0, 20, 40, 60, 80))
    ax.plot(lambda t: 12 * 1.2 ** t, "done", 2.2, dash=True)
    dots = [(k, 12 * 1.2 ** k + 5 * (-0.5) ** k) for k in range(11)]
    for (a, b), (c, d) in zip(dots, dots[1:]):
        ax.seg(a, b, c, d, "active", 1.6)
    for k, v in dots:
        ax.dot(k, v, "warn" if k == 1 else "active")
    ax.label(1, 11.9, "the ranger counts", "warn", 14, "start", dx=10, dy=14, bold=True)
    ax.label(6.5, 52, "12 · 1.2ᵏ", "done", 15, "end", dx=-4, bold=True)
    f.text(572, 288, "years", "muted", 12.5, "end")
    return f


@figure("dp-drug")
def _():
    f = Fig(580, 300, "The amount in the blood on a logarithmic scale from 10 to 1,000 milligrams. Points fall from 700 to 350 in one hour, then bend and follow a straight line that starts at 300. A dashed line shows halving every hour and is at 11 after six hours.")
    x0, y0, w, h = 60, 16, 490, 236
    ax = _Open(f, (x0, y0, w, h), (0, 12), (1, 3))
    for v in (10, 20, 50, 100, 200, 500, 1000):
        y = ax.Y(math.log10(v))
        f.line(x0, y, x0 + w, y, "muted", 0.6)
        f.text(x0 - 8, y + 4, f"{v:,}", "muted", 12, "end")
    for k in range(0, 13, 2):
        f.text(ax.X(k), y0 + h + 17, str(k), "muted", 12)
    f.line(x0, y0, x0, y0 + h, "muted", 1.3)
    f.line(x0, y0 + h, x0 + w, y0 + h, "muted", 1.3)
    ax.plot(lambda t: math.log10(300 * 0.9 ** t), "done", 2.2, dash=True)
    ax.plot(lambda t: math.log10(700 * 0.5 ** t), "warn", 2, domain=(0, 6), dash=True)
    ax.plot(lambda t: math.log10(300 * 0.9 ** t + 400 * 0.2 ** t), "active", 2.6)
    for k in range(13):
        ax.dot(k, math.log10(300 * 0.9 ** k + 400 * 0.2 ** k), "active")
    ax.label(6.3, 2.33, "the true amount", "active", 14.5, "start", bold=True)
    ax.label(4.75, 1.62, "what the nurse expects", "warn", 14.5, "start", bold=True)
    f.text(x0 + w, 294, "hours", "muted", 12.5, "end")
    return f


@figure("dp-tanks")
def _():
    f = Fig(600, 316, "The amounts in four tanks over 40 hours. Tanks 1 and 2 come close to each other after three hours, tanks 3 and 4 as well. The two pairs approach 250 only slowly. A vertical line stands at hour 10, where tank 1 holds 382 and tank 4 holds 118.")
    ax = _panel(f, (52, 16, 520, 260), (0, 40), (0, 700), 0, xs=(0, 10, 20, 30, 40), ys=(0, 100, 250, 400, 500, 600, 700))
    rows = ((0.6, 0.4, 0, 0), (0.4, 0.51, 0.09, 0), (0, 0.09, 0.51, 0.4), (0, 0, 0.4, 0.6))
    ax.seg(0, 250, 40, 250, "ink", 1.4, dash=True)
    ax.seg(10, 0, 10, 700, "warn", 1.8, dash=True)
    states = [_chain(rows, [1000, 0, 0, 0], k) for k in range(41)]
    for i, colour in enumerate(("active", "compare", "path", "done")):
        first = 1 if i == 0 else 0
        for k in range(first, 40):
            ax.seg(k, states[k][i], k + 1, states[k + 1][i], colour, 2.2)
        for k in (1, 2, 3, 10):
            ax.dot(k, states[k][i], colour)
    ax.label(10, 382, "tank 1", "active", 14, "start", dx=10, dy=-6, bold=True)
    ax.label(10, 118, "tank 4", "done", 14, "start", dx=10, dy=20, bold=True)
    ax.label(10, 640, "“It has settled.”", "warn", 14, "start", dx=8, bold=True)
    ax.label(39.6, 268, "250", "ink", 13, "end", dy=-14)
    f.text(572, 309, "hours", "muted", 12.5, "end")
    return f


@figure("dp-laser")
def _():
    f = Fig(600, 250, "Two pairs of curved mirrors. In the left pair, close together, a ray runs to and fro near the middle line. In the right pair, far apart, the ray moves further from the middle at each pass and finally misses the mirror.")
    mid, unit = 116, 74
    def mirrors(x0, x1):
        for x, s in ((x0, 1), (x1, -1)):
            pts = [(x + s * 13 * (v / 92) ** 2, mid + v) for v in range(-92, 93, 4)]
            f.poly(pts, "ink", None, 4, closed=False)
        f.line(x0, mid, x1, mid, "muted", 1.1, dash=True)
    def ray(x0, x1, L, h, s, passes, scale, colour):
        for k in range(passes):
            g = h + L * s
            a, b = (x0, x1) if k % 2 == 0 else (x1, x0)
            sag = lambda v: 13 * (scale * v / 92) ** 2 if abs(scale * v) <= 92 else 0
            sa, sb = sag(h), sag(g)
            p, q = (a + (sa if a == x0 else -sa), mid - scale * h), (b + (sb if b == x0 else -sb), mid - scale * g)
            cut = min(1, (214 - p[1]) / (q[1] - p[1])) if q[1] > 214 else 1
            f.line(*p, p[0] + cut * (q[0] - p[0]), p[1] + cut * (q[1] - p[1]), colour, 2.2, arrow=True)
            h, s = g, s - 2 * g
    mirrors(40, 150)
    ray(40, 150, 0.5, 0.1, 0, 6, 520, "done")
    f.text(95, 236, "half a radius apart", "done", 14, bold=True)
    mirrors(246, 560)
    ray(246, 560, 2.5, 0.1, 0, 4, 66, "warn")
    f.text(403, 236, "two and a half radii apart", "warn", 14, bold=True)
    return f


@figure("dp-ring")
def _():
    f = Fig(600, 296, "Left: twelve points on a circle of radius 1 and their shadows on the horizontal axis at 1, 0.87, 0.5, 0, −0.5, −0.87 and −1. Right: twelve points on a circle half as large around ½, with shadows from 0 to 1.")
    y, unit = 132, 104
    for x0, mid, r, colour, name in ((150, 0, 1, "warn", "the frog"), (452, 0.5, 0.5, "done", "the lazy frog")):
        o = x0 if r == 1 else x0 - unit / 2
        f.line(o - unit * (1.18 if r == 1 else 0.3), y, o + unit * 1.24, y, "muted", 1.3)
        f.circle(o + mid * unit, y, r * unit, "muted", None, 1.5)
        for j in range(12):
            c, s = mid + r * math.cos(math.pi * j / 6), r * math.sin(math.pi * j / 6)
            f.line(o + unit * c, y - unit * s, o + unit * c, y, "muted", 1.1, dash=True)
            f.dot(o + unit * c, y - unit * s, "active", 4)
        for j in range(7):
            f.dot(o + unit * (mid + r * math.cos(math.pi * j / 6)), y, colour, 5)
        for v in ((-1, 0, 1) if r == 1 else (0, 1)):
            f.text(o + unit * v + (13 if v == 1 else -13 if v in (-1,) or r != 1 else 0), y + 20, show(v), "ink", 14, bold=v == -1)
        f.text(o + mid * unit, 280, name, colour, 15, bold=True)
    return f


@figure("dp-graphs")
def _():
    f = Fig(600, 292, "The same small network twice: place 1 above, connected with 2; below it a triangle of 2, 3 and 4. Left with 1/3 on every connection and staying chances 2/3, 0, 1/3, 1/3. Right with 5/11, 3/11, 3/11, 4/11 and staying chances 6/11, 0, 4/11, 4/11.")
    for x0, edge, stay, name, colour in ((150, ("1/3", "1/3", "1/3"), ("2/3", "0", "1/3", "1/3"), "simple: μ = 2/3", "warn"), (450, ("5/11", "3/11", "4/11"), ("6/11", "0", "4/11", "4/11"), "best: μ = 7/11", "done")):
        at = {1: (x0, 34), 2: (x0, 122), 3: (x0 - 84, 222), 4: (x0 + 84, 222)}
        wide = {"1/3": 3, "5/11": 5, "3/11": 2.4, "4/11": 3.4}
        for i, j, w in ((1, 2, edge[0]), (2, 3, edge[1]), (2, 4, edge[1]), (3, 4, edge[2])):
            f.line(*at[i], *at[j], "muted", wide[w])
        f.text(x0 + 11, 84, edge[0], colour, 15, "start", bold=True)
        f.text(x0 - 52, 170, edge[1], colour, 15, "end", bold=True)
        f.text(x0 + 52, 170, edge[1], colour, 15, "start", bold=True)
        f.text(x0, 207, edge[2], colour, 15, bold=True)
        for k, (x, y) in at.items():
            f.circle(x, y, 14, "active", "active", 2)
            f.text(x, y + 5, str(k), "ink", 14.5, bold=True)
        for k, dx, dy in ((1, 24, 5), (2, 24, 0), (3, -22, 5), (4, 22, 5)):
            f.text(at[k][0] + dx, at[k][1] + dy, stay[k - 1], "ink", 13.5, "end" if k == 3 else "start")
        f.text(x0, 278, name, colour, 15, bold=True)
    return f


# -- 12.13 orthogonality and least squares ----------------------------------------------------------------------


def _best(columns, b):
    """The least squares fit for one or two or more columns, by the staircase."""
    n = len(columns)
    m = [[sum(p * q for p, q in zip(u, v)) for v in columns] + [sum(p * q for p, q in zip(u, b))] for u in columns]
    for i in range(n):
        for r in range(n):
            if r != i:
                k = m[r][i] / m[i][i]
                m[r] = [x - k * y for x, y in zip(m[r], m[i])]
    return [m[i][n] / m[i][i] for i in range(n)]


@figure("ls-plane")
def _():
    f = Fig(560, 340, "A flat sheet with two arrows, the columns of A, which form an angle of 60 degrees. A point hangs above the sheet. A dashed line runs straight down from it to the nearest point of the sheet, where two right angles are marked.")
    s = _Space(f, 70, 262, 100, ex=(0.98, 0.07), ey=(0.42, -0.50), ez=(0.0, -1.0))
    a1, a2 = (1.35, 0.0, 0.0), (0.675, 1.169, 0.0)
    mix = lambda p, q, h=0.0: tuple(p * u + q * v for u, v in zip(a1, a2))[:2] + (h,)
    s.area([mix(-0.15, -0.12), mix(2.3, -0.12), mix(2.3, 1.55), mix(-0.15, 1.55)], "path")
    s.seg((0, 0, 0), mix(1, 0), "path", 3, arrow=True)
    s.seg((0, 0, 0), mix(0, 1), "done", 3, arrow=True)
    s.label(mix(1, 0), "(1, 0, 1)", "path", 14, dx=-20, dy=22, bold=True)
    s.label(mix(0, 1), "(0, 1, 1)", "done", 14, "end", dx=-8, dy=-8, bold=True)
    foot, top = mix(1.15, 0.92), mix(1.15, 0.92, 1.2)
    s.seg((0, 0, 0), foot, "active", 2.2, arrow=True)
    s.seg(top, foot, "warn", 2.4, dash=True)
    for u in (a1, a2):
        size = math.hypot(*u[:2])
        d = tuple(-0.2 * v / size for v in u)
        p = tuple(x + y for x, y in zip(foot, d))
        s.seg(p, p[:2] + (0.2,), "ink", 1.2)
        s.seg(p[:2] + (0.2,), foot[:2] + (0.2,), "ink", 1.2)
    s.dot(foot, "active", 6)
    s.dot(top, "warn", 6)
    s.label(top, "measured: (520, 810, 1390)", "warn", 14.5, dy=-16, bold=True)
    s.label(foot, "nearest: (540, 830, 1370)", "active", 14.5, "start", dx=12, dy=12, bold=True)
    x, y = s.P(*foot[:2], 0.62)
    f.text(x + 12, y, "error", "warn", 14, "start")
    s.label(mix(1.2, 0.2), "all possible results", "muted", 13.5, "start", dy=4)
    return f


@figure("ls-bike")
def _():
    f = Fig(600, 320, "Battery against distance. Five points at 100, 86, 75, 61 and 48 per cent and the best line, which reaches 0 at 77 kilometres. At each point a bar shows the error, ten times enlarged: small up, down, up, hardly any, small down.")
    ax = _panel(f, (52, 16, 530, 262), (0, 85), (0, 118), 0, xs=(0, 10, 20, 30, 40, 50, 60, 70, 80), ys=(0, 25, 50, 75, 100))
    ax.seg(0, 99.8, 40, 99.8 - 51.6, "active", 2.6)
    ax.seg(40, 99.8 - 51.6, 99.8 / 1.29, 0, "active", 2, dash=True)
    for t, b in zip((0, 10, 20, 30, 40), (100, 86, 75, 61, 48)):
        line = 99.8 - 1.29 * t
        ax.seg(t, line, t, line + 10 * (b - line), "warn", 5)
        ax.dot(t, b, "ink")
    ax.dot(99.8 / 1.29, 0, "active")
    ax.label(70, 21, "empty at 77 km", "active", 14, "start", dx=-4, dy=-8, bold=True)
    ax.label(43, 52, "last reading: 48 %", "ink", 13.5, "start", dy=-4)
    ax.label(24, 86, "bars: ten times the error", "warn", 13.5, "start")
    f.text(582, 312, "kilometres", "muted", 12.5, "end")
    return f


@figure("ls-gram")
def _():
    f = Fig(600, 250, "Left: two arrows with an angle of about 50 degrees. The shadow of the second on the first is marked, and a dashed line runs from its end up to the tip. Right: the first arrow and what is left of the second. They stand at a right angle.")
    a1, a2 = (3.4, 0.0), (2.1, 2.5)
    for k, x0 in enumerate((10, 320)):
        ax = _Open(f, (x0, 10, 270, 216), (-0.6, 4.4), (-0.7, 3.3))
        ax.area([(-0.5, -0.6), (4.3, -0.6), (4.3, 3.2), (-0.5, 3.2)], "path")
        _arrow(ax, *a1, "path", "a₁" if k == 0 else "q₁ = a₁", dx=4 if k == 0 else -18, dy=22, width=3)
        if k == 0:
            _arrow(ax, *a2, "done", "a₂", dx=14, dy=-6, width=3)
            ax.seg(2.1, 2.5, 2.1, 0, "warn", 1.8, dash=True)
            ax.seg(0, 0, 2.1, 0, "warn", 5)
            ax.label(1.05, 0, "shadow", "warn", 14, dy=20)
        else:
            _arrow(ax, 0, 2.5, "done", "q₂ = a₂ − shadow", dx=74, dy=2, width=3)
            ax.seg(0, 0.28, 0.28, 0.28, "ink", 1.2)
            ax.seg(0.28, 0.28, 0.28, 0, "ink", 1.2)
    return f


@figure("ls-slip")
def _():
    f = Fig(600, 310, "The same five readings, but at 30 kilometres 16 in place of 61 per cent. The solid line of least squares falls more steeply and passes far from all points on the right. The dashed line runs through the good points.")
    ax = _panel(f, (52, 16, 530, 252), (0, 85), (0, 108), 0, xs=(0, 10, 20, 30, 40, 50, 60, 70, 80), ys=(0, 25, 50, 75, 100))
    ax.seg(0, 99.8, 99.8 / 1.74, 0, "warn", 2.4)
    ax.seg(0, 100, 100 / 1.3, 0, "done", 2.4, dash=True)
    for t, b in zip((0, 10, 20, 30, 40), (100, 86, 75, 16, 48)):
        ax.dot(t, b, "ink")
    ax.seg(30, 16, 30, 99.8 - 52.2, "warn", 1.6, dash=True)
    ax.label(30, 16, "16 in place of 61", "ink", 13.5, "end", dx=-10, dy=4)
    ax.label(26, 42, "least squares", "warn", 14, "end", bold=True)
    ax.label(56, 32, "least sum of sizes", "done", 14, "start", dy=-4, bold=True)
    f.text(582, 302, "kilometres", "muted", 12.5, "end")
    return f


@figure("ls-clock")
def _():
    f = Fig(600, 300, "Temperature over 24 hours: six readings and a wave between 36.2 and 37.4 degrees. The top is marked at 17.3 hours, the lowest point at 5.3 hours.")
    ax = _panel(f, (52, 16, 530, 240), (0, 24), (36, 37.7), 0, xs=(0, 4, 8, 12, 16, 20, 24), ys=(36, 36.4, 36.8, 37.2, 37.6))
    wave = lambda t: 36.8 - 0.35 / 3 * math.cos(math.pi * t / 12) - 2.1 / 3 * math.sqrt(0.75) * math.sin(math.pi * t / 12)
    ax.seg(0, 36.8, 24, 36.8, "muted", 1.2, dash=True)
    ax.plot(wave, "active", 2.6)
    for t, v in zip((0, 4, 8, 12, 16, 20), (36.6, 36.2, 36.4, 36.9, 37.3, 37.4)):
        ax.dot(t, v, "ink")
    ax.seg(17.27, 36, 17.27, wave(17.27), "done", 1.6, dash=True)
    ax.seg(5.27, 36, 5.27, wave(5.27), "done", 1.6, dash=True)
    ax.label(17.27, 37.42, "highest at 17.3 h", "done", 14, dy=-12, bold=True)
    ax.label(5.5, 36.05, "lowest at 5.3 h", "done", 14, "start", dy=-4, bold=True)
    f.text(582, 292, "hours", "muted", 12.5, "end")
    return f


@figure("ls-fan")
def _():
    f = Fig(600, 350, "Power against speed. Five points between 4 and 8 hundred turns lie close to a line and close to a curve. At 12 the line says 388 watts and the curve 710. A level line marks the 600 watts of the panels.")
    ax = _panel(f, (52, 14, 530, 294), (0, 13), (-160, 860), 0, xs=(0, 2, 4, 6, 8, 10, 12), ys=(0, 200, 400, 600, 800))
    ax.seg(0, 0, 13, 0, "muted", 1.2)
    ax.seg(0, 600, 13, 600, "muted", 1.6, dash=True)
    ax.label(0.2, 600, "the panels: 600 W", "muted", 14, "start", dy=-12)
    ax.seg(0, -146.2, 13, 13 * 44.5 - 146.2, "warn", 2.4)
    ax.plot(lambda n: 20.26 + 0.39895 * n ** 3, "done", 2.6, domain=(0, 12.75))
    for n, p in zip((4, 5, 6, 7, 8), (45, 71, 106, 158, 224)):
        ax.dot(n, p, "ink")
    ax.dot(12, 387.8, "warn")
    ax.dot(12, 709.7, "done")
    ax.label(12, 387.8, "388 W", "warn", 14.5, "start", dx=2, dy=22, bold=True)
    ax.label(12, 709.7, "710 W", "done", 14.5, "end", dx=-10, dy=-6, bold=True)
    ax.label(1.25, -92, "line: −146 W at standstill", "warn", 13.5, "start", dx=8, dy=16)
    f.text(582, 342, "hundreds of turns a minute", "muted", 12.5, "end")
    return f


@figure("ls-heart")
def _():
    f = Fig(560, 330, "Three rows of bars over eight moments. Belly: large bars at 2, 3, 6 and 7, small ones at 1 and 4. Chest: bars up at 2 and 6, down at 3 and 7. Without the shadow: clear bars at 1, 4 and 7, tiny ones elsewhere.")
    m = (0, 6, -6, 0, 0, 6, -6, 0)
    b = (1, 3, -3, 1, 0, 3, -2, 0)
    c = 66 / 144
    rows = (("belly", b, 10, "path"), ("chest", m, 6, "warn"), ("without the shadow", [p - c * q for p, q in zip(b, m)], 34, "done"))
    for k, (name, row, unit, colour) in enumerate(rows):
        y = 62 + 104 * k
        f.line(100, y, 540, y, "muted", 1.2)
        for i, v in enumerate(row):
            x = 130 + 54 * i
            if abs(v) > 1e-9:
                f.rect(x - 9, y - max(v, 0) * unit, 18, abs(v) * unit, colour, colour, 1)
        for j, part in enumerate(name.split(" the ") if " the " in name else [name]):
            f.text(8, y + 4 + 17 * j - (9 if " the " in name else 0), ("the " if j else "") + part, colour, 13.5, "start", bold=True)
    for i in range(8):
        f.text(130 + 54 * i, 316, str(i + 1), "done" if i in (0, 3, 6) else "muted", 13.5, bold=i in (0, 3, 6))
    return f


@figure("ls-bat")
def _():
    f = Fig(420, 350, "Three lines, one upright, one level and one falling, enclose a small triangle. The best point lies inside it, nearest to the upright line.")
    ax = _Open(f, (10, 10, 400, 330), (3.32, 4.92), (2.42, 3.74))
    ax.seg(4, 2.45, 4, 3.7, "path", 2.2)
    ax.seg(3.36, 3, 4.9, 3, "done", 2.2)
    ax.seg(3.95, (5.3 - 0.6 * 3.95) / 0.8, 4.9, (5.3 - 0.6 * 4.9) / 0.8, "compare", 2.2)
    ax.seg(3.95, (5.3 - 0.6 * 3.95) / 0.8, 3.94, (5.3 - 0.6 * 3.94) / 0.8, "compare", 2.2)
    ax.area([(4, 3), (4, 3.625), (5.3 / 0.6 - 4, 3)], "path")
    p = (4.15, 3.2)
    for q in ((4, 3.2), (4.15, 3), (4.15 + 0.25 * 0.6, 3.2 + 0.25 * 0.8)):
        ax.seg(*p, *q, "warn", 1.8, dash=True)
    ax.dot(*p, "warn")
    ax.label(3.98, 2.52, "x = 4", "path", 14, "end", dx=-6, bold=True)
    ax.label(3.4, 3, "y = 3", "done", 14, "start", dy=-12, bold=True)
    ax.label(4.42, 3.32, "0.6x + 0.8y = 5.3", "compare", 14, "start", dx=8, dy=-4, bold=True)
    ax.label(4.72, 2.72, "best point (4.15, 3.2)", "warn", 14, dx=-14, bold=True)
    ax.seg(4.42, 2.78, 4.18, 3.16, "warn", 1.1)
    return f


@figure("ls-corner")
def _():
    f = Fig(400, 372, "Accidents in the first year to the right, in the second year upwards. Five points and two lines that cross at (6, 6). One has the slope 0.6, the other the slope 1.67.")
    ax = _panel(f, (46, 12, 336, 322), (3, 9), (3, 9), 1, xs=(3, 4, 5, 6, 7, 8, 9), ys=(3, 4, 5, 6, 7, 8, 9))
    ax.seg(3, 4.2, 9, 7.8, "active", 2.4)
    ax.seg(4.2, 3, 7.8, 9, "warn", 2.4)
    for x, y, name in ((4, 4, "A"), (5, 7, "B"), (6, 6, "C"), (7, 5, "D"), (8, 8, "E")):
        ax.dot(x, y, "ink")
        ax.label(x, y, name, "ink", 13.5, dx=13 if name != "C" else 15, dy=12)
    ax.label(3.1, 6.05, "second year", "active", 13.5, "start", dy=-6, bold=True)
    ax.label(3.1, 6.05, "from the first", "active", 13.5, "start", dy=11, bold=True)
    ax.label(7.35, 8.6, "first year", "warn", 13.5, "end", dx=-10, dy=-4, bold=True)
    ax.label(7.35, 8.6, "from the second", "warn", 13.5, "end", dx=-10, dy=13, bold=True)
    f.text(382, 366, "first year", "muted", 12.5, "end")
    return f


@figure("ls-app")
def _():
    f = Fig(600, 310, "Battery against distance up to 60 kilometres. The line falls evenly. The curve runs through all five points, turns round after 45 kilometres and climbs to 91 per cent at 60 kilometres.")
    ax = _panel(f, (52, 16, 530, 252), (0, 64), (0, 112), 0, xs=(0, 10, 20, 30, 40, 50, 60), ys=(0, 25, 50, 75, 100))
    ax.seg(0, 99.8, 64, 99.8 - 1.29 * 64, "active", 2.4)
    app = lambda t: 100 - 20 * t + 109 / 12 * t ** 2 - 3.5 * t ** 3 + 5 / 12 * t ** 4
    ax.plot(lambda x: app(x / 10), "warn", 2.4, domain=(0, 61.5))
    for t, b in zip((0, 10, 20, 30, 40), (100, 86, 75, 61, 48)):
        ax.dot(t, b, "ink")
    ax.dot(60, 91, "warn")
    ax.label(58, 91, "the app: 91 %", "warn", 14, "end", dx=-6, dy=-4, bold=True)
    ax.label(56, 27, "the line", "active", 14, "end", dx=-14, dy=14, bold=True)
    f.text(582, 302, "kilometres", "muted", 12.5, "end")
    return f


@figure("ls-abs")
def _():
    f = Fig(400, 260, "The function with a corner at 0, falling to 0 and rising again, and a smooth parabola that starts at 0.19 in the middle and ends a little above the corner function.")
    ax = _panel(f, (42, 12, 340, 212), (-1.05, 1.05), (0, 1.25), 0, xs=(-1, -0.5, 0, 0.5, 1), ys=(0, 0.5, 1))
    ax.seg(-1, 1, 0, 0, "path", 2.6)
    ax.seg(0, 0, 1, 1, "path", 2.6)
    ax.plot(lambda x: 3 / 16 + 15 / 16 * x * x, "active", 2.6, domain=(-1, 1))
    ax.seg(0, 0, 0, 3 / 16, "warn", 3)
    ax.label(0.03, 0.09, "3/16", "warn", 14, "start", dx=14, dy=2, bold=True)
    ax.label(-0.47, 0.64, "the corner", "path", 14, "start", bold=True)
    ax.label(0.36, 0.2, "the parabola", "active", 14, "start", bold=True)
    return f


@figure("ls-ridge")
def _():
    f = Fig(600, 310, "Two curves against k from 0 to 0.5. The first starts at 1.97 and falls quickly, then slowly to 0.44. The second starts at −1.03, rises quickly above 0 and stays near 0.3.")
    ax = _panel(f, (52, 14, 530, 258), (0, 0.5), (-1.2, 2.1), 0, xs=(0, 0.1, 0.2, 0.3, 0.4, 0.5), ys=(-1, 0, 1, 2))
    ax.seg(0, 0, 0.5, 0, "muted", 1.3)
    one, two = lambda k: 0.94 / (1.98 + k) + 0.03 / (0.02 + k), lambda k: 0.94 / (1.98 + k) - 0.03 / (0.02 + k)
    ax.plot(one, "active", 2.6)
    ax.plot(two, "done", 2.6)
    for k in (0, 0.1):
        ax.dot(k, one(k), "active")
        ax.dot(k, two(k), "done")
    ax.seg(0.1, -1.2, 0.1, 2.1, "muted", 1.2, dash=True)
    ax.label(0.012, 1.8, "first number: 1.97 at k = 0", "active", 14, "start", dx=12, bold=True)
    ax.label(0.02, -0.75, "second number: −1.03 at k = 0", "done", 14, "start", dx=10, dy=10, bold=True)
    ax.label(0.1, one(0.1), "0.70", "active", 14, "start", dx=8, dy=-10, bold=True)
    ax.label(0.1, two(0.1), "0.20", "done", 14, "start", dx=8, dy=-12, bold=True)
    f.text(582, 302, "k", "muted", 13, "end")
    return f


# -- 12.14 symmetric matrices and quadratic forms ---------------------------------------------------------------


def _levels(ax, a, b, c, levels, box, colours=("done", "warn"), width=1.8, low=None):
    """Lines of equal height of a x^2 + 2 b x y + c y^2, clipped to |x| <= box[0], |y| <= box[1]. Dashed below zero."""
    low = -box[1] if low is None else low
    for level in levels:
        run = []
        for i in range(721):
            t = math.radians(i / 2)
            v = a * math.cos(t) ** 2 + 2 * b * math.cos(t) * math.sin(t) + c * math.sin(t) ** 2
            r = math.sqrt(level / v) if v * level > 1e-9 else 1e9
            x, y = r * math.cos(t), r * math.sin(t)
            if abs(x) <= box[0] and low <= y <= box[1]:
                run.append((ax.X(x), ax.Y(y)))
            if (abs(x) > box[0] or not low <= y <= box[1] or i == 720) and run:
                if len(run) > 1:
                    ax.f.poly(run, colours[0] if level > 0 else colours[1], None, width, dash=level < 0)
                run = []


@figure("qf-round")
def _():
    f = Fig(600, 300, "The energy against the direction from 0 to 180 degrees. It starts at 7, falls to −1 at 63 degrees, passes 1 at 90 degrees and rises to 9 at 153 degrees. The two tests at 0 and at 90 degrees are marked, both above zero.")
    ax = _panel(f, (48, 14, 534, 244), (0, 180), (-2, 10), 0, xs=(0, 45, 90, 135, 180), ys=(0, 2, 4, 6, 8), fx=lambda v: f"{v}°")
    ax.seg(0, 0, 180, 0, "muted", 1.4)
    e = lambda t: 4 + 5 * math.cos(math.radians(2 * t) - math.atan2(-4, 3))
    ax.plot(e, "active", 2.6)
    ax.plot(e, "warn", 4.4, domain=(45, 81.87))
    for t in (0, 90):
        ax.dot(t, e(t), "done")
    ax.label(0, 7, "test 1: lower rod", "done", 14, "start", dx=12, dy=-6, bold=True)
    ax.label(90, 1, "test 2: upper rod", "done", 14, "start", dx=14, dy=8, bold=True)
    ax.label(63.4, -1, "−1: here it falls", "warn", 14, dy=20, bold=True)
    ax.label(150, 9, "9", "active", 14, dy=-12, bold=True)
    f.text(582, 292, "direction of the lean", "muted", 12.5, "end")
    return f


@figure("qf-turn")
def _():
    f = Fig(460, 430, "Lines of equal energy of the lamp in the plane of x and y. Solid hyperbolas open towards the lower right and upper left, dashed ones towards (1, 2). The axes u along (2, −1) and v along (1, 2) are drawn as arrows at right angles.")
    ax = _Open(f, (10, 8, 440, 414), (-2.44, 2.44), (-2.3, 2.3))
    ax.seg(-2.3, 0, 2.38, 0, "muted", 1.2, arrow=True)
    ax.seg(0, -2.2, 0, 2.25, "muted", 1.2, arrow=True)
    ax.label(2.36, 0, "x", "muted", 14, dy=16)
    ax.label(0, 2.2, "y", "muted", 14, dx=-14)
    _levels(ax, 7, -4, 1, (1, 4, 9, -1), (2.2, 2.1))
    k = 1 / math.sqrt(5)
    ax.seg(-1.9 * k * 2, 1.9 * k, 2.15 * k * 2, -2.15 * k, "active", 2.6, arrow=True)
    ax.seg(-2.2 * k, -2.2 * k * 2, 2.3 * k, 2.3 * k * 2, "compare", 2.6, arrow=True)
    ax.label(2.15 * k * 2, -2.15 * k, "u: 9", "active", 15, dy=20, bold=True)
    ax.label(2.3 * k, 2.3 * k * 2, "v: −1", "compare", 15, "start", dx=10, dy=6, bold=True)
    ax.dot(0, 0, "ink")
    return f


@figure("qf-shapes")
def _():
    f = Fig(620, 352, "Four small maps. Bowl: solid ellipses. Hill: dashed ellipses. Saddle: solid hyperbolas to the sides and dashed ones above and below. Gutter: solid straight lines, parallel to a level line in the middle.")
    maps = (("bowl", (1, 0.35, 0.6), "+ +"), ("hill", (-1, -0.35, -0.6), "− −"), ("saddle", (1, 0, -0.7), "+ −"), ("gutter", None, "+ 0"))
    for i, (name, abc, signs) in enumerate(maps):
        x0, y0 = 14 + 306 * (i % 2), 10 + 172 * (i // 2)
        ax = _Open(f, (x0, y0, 280, 134), (-3.6, 3.6), (-1.72, 1.72))
        ax.area([(-3.55, -1.68), (3.55, -1.68), (3.55, 1.68), (-3.55, 1.68)], "path")
        if abc:
            _levels(ax, *abc, (0.15, 0.6, 1.35, 2.4, 5, 9, -0.15, -0.6, -1.35, -2.4, -5, -9), (3.5, 1.62))
            ax.dot(0, 0, "ink")
        else:
            for k in (-1.5, -1.0, -0.5, 0.5, 1.0, 1.5):
                x = [p for p in (-3.5, 3.5)]
                ax.seg(x[0], k + (-0.0), x[1], k, "done", 1.8)
            ax.seg(-3.5, 0, 3.5, 0, "ink", 2)
        f.text(x0 + 140, y0 + 150, f"{name}  ({signs})", "ink", 14.5, bold=True)
    return f


@figure("qf-kayak")
def _():
    f = Fig(560, 390, "A slanted ellipse with the centre 0. The long half-axis of 3 kilometres runs to the lower right, the short one of 2 kilometres to the upper right. The easternmost point lies below the horizontal axis at x = 2.83. The cut with the horizontal axis lies at 2.68.")
    ax = _Open(f, (10, 8, 540, 372), (-3.92, 3.92), (-2.7, 2.7))
    ax.seg(-3.8, 0, 3.85, 0, "muted", 1.2, arrow=True)
    ax.seg(0, -2.6, 0, 2.62, "muted", 1.2, arrow=True)
    ax.label(3.8, 0, "east", "muted", 13, "end", dy=-12)
    ax.label(0, 2.55, "north", "muted", 13, "end", dx=-10)
    k = 1 / math.sqrt(5)
    ring = [(3 * math.cos(t) * 2 * k + 2 * math.sin(t) * k, -3 * math.cos(t) * k + 2 * math.sin(t) * 2 * k) for t in [math.radians(3 * j) for j in range(120)]]
    ax.area(ring, "path")
    f.poly([(ax.X(x), ax.Y(y)) for x, y in ring], "path", None, 2.4, closed=True)
    ax.seg(0, 0, 6 * k, -3 * k, "active", 2.8, arrow=True)
    ax.seg(0, 0, 2 * k, 4 * k, "done", 2.8, arrow=True)
    ax.label(3 * k, -1.5 * k, "3 km", "active", 15, "end", dx=-6, dy=16, bold=True)
    ax.label(k, 2 * k, "2 km", "done", 15, "start", dx=12, dy=2, bold=True)
    e = math.sqrt(8)
    ax.dot(e, -e / 4, "warn")
    ax.seg(e, -2.3, e, 1.2, "warn", 1.4, dash=True)
    ax.label(e, -2.3, "farthest east: 2.83", "warn", 14, dy=14, bold=True)
    ax.dot(math.sqrt(7.2), 0, "ink")
    ax.label(math.sqrt(7.2), 0, "2.68", "ink", 13.5, "end", dx=-8, dy=-13)
    return f


@figure("qf-angle")
def _():
    f = Fig(340, 330, "An L-shaped piece of steel. From its centre of gravity one arrow points along the diagonal between the legs, labelled 73, one across it, labelled 281, and dashed arrows along the legs, labelled 177.")
    ax = _Open(f, (10, 8, 320, 312), (-4.4, 8.4), (-4.3, 8.2))
    c = (10 * 1 * 5 + 9 * 1 * 0.5) / 19
    shape = [(0, 0), (10, 0), (10, 1), (1, 1), (1, 10), (0, 10)]
    pts = [(x - c, y - c) for x, y in shape]
    ax.area(pts, "path")
    f.poly([(ax.X(x), ax.Y(y)) for x, y in pts], "path", None, 2.2, closed=True)
    ax.seg(0, 0, 4.4, 0, "muted", 2, dash=True, arrow=True)
    ax.seg(0, 0, 0, 4.4, "muted", 2, dash=True, arrow=True)
    ax.label(4.4, 0, "177", "muted", 14, "start", dx=6, dy=4)
    ax.label(0, 4.4, "177", "muted", 14, dy=-12)
    ax.seg(0, 0, 3.6, 3.6, "warn", 3, arrow=True)
    ax.seg(0, 0, 2.5, -2.5, "done", 3, arrow=True)
    ax.label(3.6, 3.6, "73: weakest", "warn", 15, "start", dx=6, dy=-6, bold=True)
    ax.label(1.3, -1.3, "281", "done", 15, "start", dx=12, dy=-2, bold=True)
    ax.dot(0, 0, "ink")
    return f


@figure("qf-gauge")
def _():
    f = Fig(600, 300, "The stretch against the direction from 0 to 180 degrees, a wave between 380 at 26.6 degrees and −20 at 116.6 degrees. A dashed line marks the limit 350. The gauges at 0, 45 and 90 degrees read 300, 340 and 60.")
    ax = _panel(f, (52, 14, 530, 244), (0, 180), (-60, 430), 0, xs=(0, 45, 90, 135, 180), ys=(0, 100, 200, 300, 400), fx=lambda v: f"{v}°")
    ax.seg(0, 0, 180, 0, "muted", 1.3)
    e = lambda t: 180 + 200 * math.cos(math.radians(2 * t) - math.atan2(160, 120))
    ax.seg(0, 350, 180, 350, "warn", 1.8, dash=True)
    ax.label(178, 350, "limit 350", "warn", 14, "end", dy=-12, bold=True)
    ax.plot(e, "active", 2.6)
    for t, s, dx, dy, side in ((0, "300", 12, 10, "start"), (45, "340", 12, 6, "start"), (90, "60", 12, -4, "start")):
        ax.dot(t, e(t), "done")
        ax.label(t, e(t), s, "done", 14.5, side, dx=dx, dy=dy, bold=True)
    ax.dot(26.57, 380, "warn")
    ax.label(26.57, 380, "380", "warn", 15, dy=-14, bold=True)
    f.text(582, 292, "direction", "muted", 12.5, "end")
    return f


@figure("qf-steps")
def _():
    f = Fig(600, 372, "A map of a saddle in the axes of its eigenvectors. From a start on the right one arrow runs straight into the middle and ends there. A chain of short steps first jumps to the left near the middle and then creeps upwards. A third chain climbs away with steps that double.")
    ax = _Open(f, (10, 8, 580, 356), (-2.3, 2.3), (-0.42, 2.4))
    ax.area([(-2.25, -0.4), (2.25, -0.4), (2.25, 2.36), (-2.25, 2.36)], "path")
    _levels(ax, 9, 0, -1, (1.5, 6, 14, 26, -0.3, -1.5, -3.6), (2.2, 2.32), ("muted", "muted"), 1.2, low=-0.38)
    start = (1.5, 0.14)
    down = [(start[0] * 0.1 ** k, start[1] * 1.1 ** k) for k in range(10)]
    free = [start] + [(0, start[1] * 2 ** k) for k in range(1, 5)]
    ax.seg(*start, 0.04, 0.0, "warn", 2.4, arrow=True)
    for p, q in zip(free, free[1:]):
        ax.seg(*p, *q, "done", 2.6, arrow=True)
    for p in free[1:]:
        ax.dot(*p, "done")
    for p in down[1:]:
        ax.f.circle(ax.X(p[0]) - 0, ax.Y(p[1]), 3.2, "active", "active", 1)
    ax.dot(*start, "ink")
    ax.dot(0, 0, "warn")
    ax.label(*start, "start", "ink", 14, "start", dx=8, dy=-10, bold=True)
    ax.label(0.62, 0, "Newton: into the middle", "warn", 14, "start", dy=22, bold=True)
    ax.label(0.06, 1.12, "new method: 2, 4, 8, 16 times", "done", 14, "start", dx=8, bold=True)
    ax.label(-0.05, 0.24, "downhill: 1.1 times a step", "active", 14, "end", dx=-10, dy=-2, bold=True)
    return f


# -- 12.15 the singular value decomposition ---------------------------------------------------------------------

_SLAB = ((1.2, 0.4), (1.1, 1.2))


def _trilobite(f, at, unit, table, turned, colour="path"):
    """An outline with a head line, a middle line and ribs, turned by some degrees and then sent through the table."""
    c, s = math.cos(math.radians(turned)), math.sin(math.radians(turned))

    def put(x, y):
        # x runs along the body, y across it
        px, py = c * x - s * y, s * x + c * y
        qx, qy = table[0][0] * px + table[0][1] * py, table[1][0] * px + table[1][1] * py
        return at[0] + unit * qx, at[1] - unit * qy

    ring = [put(math.cos(t), 0.72 * math.sin(t)) for t in [math.radians(5 * j) for j in range(72)]]
    f.poly(ring, colour, colour, 2.2, closed=True)
    for x in (-0.7, -0.48, -0.26, -0.04, 0.18):
        w = 0.72 * math.sqrt(1 - x * x)
        f.poly([put(x, -w), put(x, w)], "muted", None, 1.2)
    w = 0.72 * math.sqrt(1 - 0.42 ** 2)
    f.poly([put(0.42, -w), put(0.42, w)], "warn", None, 3)
    f.poly([put(-1, 0), put(1, 0)], "active", None, 3)
    for y in (-0.3, 0.3):
        f.circle(*put(0.66, y), 2.6, "ink", "ink", 1)


@figure("sv-shells")
def _():
    f = Fig(620, 372, "Upper row: the same animal three times, turned differently, each time with its middle line at a right angle to the edge of its head. Lower row, today: the first is long and narrow, the second short and broad, both still with a right angle. The third is slanted.")
    plain = ((1, 0), (0, 1))
    for i, (turned, name) in enumerate(((36.87, "long, narrow"), (126.87, "short, broad"), (0, "slanted"))):
        x = 118 + 192 * i
        _trilobite(f, (x, 72), 46, plain, turned)
        _trilobite(f, (x, 236), 46, _SLAB, turned)
        f.text(x, 354, name, "ink", 14.5, bold=True)
    f.text(6, 22, "in the mud", "muted", 13, "start")
    f.text(6, 158, "today", "muted", 13, "start")
    f.line(6, 140, 614, 140, "muted", 1, dash=True)
    return f


@figure("sv-slate")
def _():
    f = Fig(620, 330, "Left, a circle with two arrows at a right angle, v1 along (0.8, 0.6) and v2 along (−0.6, 0.8). Right, a long slanted ellipse. The picture of v1 is its long half-axis of length 2, the picture of v2 its short half-axis of length 0.5, again at a right angle.")
    for box, table, names, tone in (((8, 40, 220, 220), ((1, 0), (0, 1)), ("v₁", "v₂"), "in the mud"), ((232, 6, 380, 288), _SLAB, ("2", "0.5"), "today")):
        half = (box[2] / 2 / 72, box[3] / 2 / 72)
        ax = _Open(f, box, (-half[0], half[0]), (-half[1], half[1]))
        ax.seg(-half[0] + 0.05, 0, half[0] - 0.05, 0, "muted", 1.1, arrow=True)
        ax.seg(0, -half[1] + 0.05, 0, half[1] - 0.05, "muted", 1.1, arrow=True)
        go = lambda x, y: (table[0][0] * x + table[0][1] * y, table[1][0] * x + table[1][1] * y)
        ring = [go(math.cos(math.radians(3 * j)), math.sin(math.radians(3 * j))) for j in range(120)]
        ax.area(ring, "path")
        f.poly([(ax.X(x), ax.Y(y)) for x, y in ring], "path", None, 2.2, closed=True)
        p, q = go(0.8, 0.6), go(-0.6, 0.8)
        ax.seg(0, 0, *p, "active", 3, arrow=True)
        ax.seg(0, 0, *q, "compare", 3, arrow=True)
        ax.label(*p, names[0], "active", 16, "start", dx=8, dy=-6, bold=True)
        ax.label(*q, names[1], "compare", 16, "end", dx=-8, dy=-6, bold=True)
        f.text(box[0] + box[2] / 2, 316, tone, "muted", 13.5)
    return f


@figure("sv-angle")
def _():
    f = Fig(600, 300, "The angle between the two pictures against the direction of the first stick, from 0 to 90 degrees. The curve rises from 29 to 151 degrees and crosses the level of 90 degrees at 36.9 degrees.")
    ax = _panel(f, (56, 14, 526, 244), (0, 90), (0, 180), 0, xs=(0, 15, 30, 45, 60, 75, 90), ys=(0, 45, 90, 135, 180), fx=lambda v: f"{v}°", fy=lambda v: f"{v}°")

    def angle(t):
        c, s = math.cos(math.radians(t)), math.sin(math.radians(t))
        p, q = (1.2 * c + 0.4 * s, 1.1 * c + 1.2 * s), (-1.2 * s + 0.4 * c, -1.1 * s + 1.2 * c)
        return math.degrees(math.acos((p[0] * q[0] + p[1] * q[1]) / math.hypot(*p) / math.hypot(*q)))
    ax.seg(0, 90, 90, 90, "done", 1.8, dash=True)
    ax.seg(36.87, 0, 36.87, 90, "muted", 1.4, dash=True)
    ax.plot(angle, "active", 2.8)
    ax.dot(36.87, 90, "done")
    ax.dot(0, angle(0), "active")
    ax.dot(90, angle(90), "active")
    ax.label(0, angle(0), "29°", "active", 14, "start", dx=10, dy=10, bold=True)
    ax.label(90, angle(90), "151°", "active", 14, "end", dx=-10, dy=-14, bold=True)
    ax.label(36.87, 90, "a right angle at 36.9°", "done", 14, "end", dx=-10, dy=-14, bold=True)
    f.text(582, 292, "direction of the first stick", "muted", 12.5, "end")
    return f


@figure("sv-steps")
def _():
    f = Fig(620, 372, "Four pictures of the letter F with a cross of two arrows. First the original. Then turned clockwise, so that the arrows lie along the axes. Then stretched to double width and half height. Then turned counterclockwise, which gives the slanted letter.")
    t = lambda d: ((math.cos(math.radians(d)), -math.sin(math.radians(d))), (math.sin(math.radians(d)), math.cos(math.radians(d))))
    mul = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    one = ((1, 0), (0, 1))
    first = t(-36.87)
    second = mul(((2, 0), (0, 0.5)), first)
    third = mul(t(53.13), second)
    letter = [(-0.45, -0.75), (-0.15, -0.75), (-0.15, -0.1), (0.35, -0.1), (0.35, 0.2), (-0.15, 0.2), (-0.15, 0.45), (0.55, 0.45), (0.55, 0.75), (-0.45, 0.75)]
    for i, (table, name) in enumerate(((one, "in the mud"), (first, "1. turn"), (second, "2. stretch"), (third, "3. turn"))):
        x0, y0 = 8 + 306 * (i % 2), 6 + 186 * (i // 2)
        ax = _Open(f, (x0, y0, 298, 152), (-2.7, 2.7), (-1.377, 1.377))
        go = lambda p: (table[0][0] * p[0] + table[0][1] * p[1], table[1][0] * p[0] + table[1][1] * p[1])
        ax.seg(-2.6, 0, 2.6, 0, "muted", 1)
        ax.seg(0, -1.34, 0, 1.34, "muted", 1)
        shape = [go(p) for p in letter]
        ax.area(shape, "path")
        f.poly([(ax.X(x), ax.Y(y)) for x, y in shape], "path", None, 2, closed=True)
        ax.seg(0, 0, *go((0.8, 0.6)), "active", 2.8, arrow=True)
        ax.seg(0, 0, *go((-0.6, 0.8)), "compare", 2.8, arrow=True)
        f.text(x0 + 149, y0 + 164, name, "ink", 14, bold=True)
    return f


@figure("sv-cards")
def _():
    f = Fig(620, 300, "Left, the side of a pack of cards with a circle and a steep line at 58 degrees in it. Right, the pack pushed to the right by its own height. The circle has become a slanted ellipse whose long axis lies at 31.7 degrees.")
    for x0, k in ((130, 0), (404, 1)):
        put = lambda x, y: (x0 + 74 * (x + k * y), 142 - 74 * y)
        f.poly([put(-1.2, -1.2), put(1.2, -1.2), put(1.2, 1.2), put(-1.2, 1.2)], "muted", None, 1.8, closed=True)
        for j in range(1, 16):
            y = -1.2 + 2.4 * j / 16
            f.poly([put(-1.2, y), put(1.2, y)], "muted", None, 0.7)
        ring = [put(math.cos(math.radians(3 * j)), math.sin(math.radians(3 * j))) for j in range(120)]
        f.poly(ring, "path", None, 2.6, closed=True)
        p = (1.0, 1.618)
        n = math.hypot(*p)
        c, s = p[0] / n, p[1] / n
        f.poly([put(-c, -s), put(c, s)], "active", None, 3)
        f.poly([put(s, -c), put(-s, c)], "compare", None, 3)
        tip = put(c, s)
        f.text(tip[0] + (12 if k else 10), tip[1] - 12, "1.618" if k else "58.3°", "active", 14.5, "start", bold=True)
        if k:
            low = put(-s, c)
            f.text(low[0] - 10, low[1] - 10, "0.618", "compare", 14.5, "end", bold=True)
    f.text(130, 256, "before", "muted", 13.5)
    f.text(404, 256, "after the push", "muted", 13.5)
    return f


@figure("sv-trout")
def _():
    f = Fig(620, 330, "Two scatter pictures of the fish A, B, C and D. On the left, with weight in grams on a common scale, all points lie nearly on the vertical axis and the line of the first layer is vertical. On the right the points are spread out, the line runs at 45 degrees, and D lies far to the side of it.")
    fish = (("A", 3, 4), ("B", -2, -1), ("C", -3, 0), ("D", 2, -3))
    left = _Open(f, (8, 8, 290, 288), (-46, 46), (-46, 46))
    right = _Open(f, (322, 8, 290, 288), (-5.2, 5.2), (-5.2, 5.2))
    for ax, far, k, names in ((left, 44, 10, ("cm", "g")), (right, 5, 1, ("cm", "10 g"))):
        ax.seg(-far, 0, far, 0, "muted", 1.2, arrow=True)
        ax.seg(0, -far, 0, far, "muted", 1.2, arrow=True)
        ax.label(far, 0, names[0], "muted", 13, "end", dy=16)
        ax.label(0, far, names[1], "muted", 13, "end", dx=-10, dy=4)
        d = (0.03105, 0.99952) if k == 10 else (math.sqrt(0.5), math.sqrt(0.5))
        reach = far * 0.95 if k == 10 else far * 1.25
        ax.seg(-d[0] * reach, -d[1] * reach, d[0] * reach, d[1] * reach, "active", 2.6)
        for name, x, y in fish:
            ax.dot(x, y * k, "warn" if name == "D" else "done")
            ax.label(x, y * k, name, "warn" if name == "D" else "done", 15, "start" if x > 0 and (k == 10 or name != "A") else "end", dx=11 if x > 0 and (k == 10 or name != "A") else -11, dy=5, bold=True)
    f.text(153, 316, "weight in grams", "ink", 14, bold=True)
    f.text(467, 316, "equal spread", "ink", 14, bold=True)
    return f


@figure("sv-leg")
def _():
    f = Fig(560, 352, "Two legs seen from the side. In the deep squat the knee points far forward and the ellipse at the foot is nearly round. In the nearly straight leg the ellipse is long and level and hardly has any height.")
    for x0, deg, name in ((120, 60, "deep squat, 60°"), (392, 10, "nearly straight, 10°")):
        c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
        unit = 118
        foot = (x0, 262)
        hip = (x0, 262 - unit * 2 * c)
        knee = (x0 + unit * s, 262 - unit * c)
        f.line(*hip, *knee, "path", 11)
        f.line(*knee, *foot, "path", 11)
        for p in (hip, knee):
            f.circle(*p, 8, "ink", "ink", 1)
        ring = []
        for j in range(120):
            w = (math.cos(math.radians(3 * j)), math.sin(math.radians(3 * j)))
            ring.append((foot[0] + 50 * (2 * c * w[0] + c * w[1]), foot[1] + 50 * s * w[1]))
        f.poly(ring, "active", None, 2.6, closed=True)
        f.circle(*foot, 5, "active", "active", 1)
        f.text(x0, 338, name, "ink", 14, bold=True)
    f.text(134, 262 - 118 * 1.0 - 4, "hip", "muted", 13, "start")
    f.text(240, 262 - 118 * 0.5, "knee", "muted", 13, "start")
    return f


# -- 12.16 reading matrix formulas ---------------------------------------------------------------------

_LEFT, _RIGHT = ((1, 2, 0), (3, 1, 2), (0, 1, 4)), ((2, 0, 1), (1, 3, 0), (4, 1, 2))


def _cells(f, x, y, size, rows, marked, colour):
    """A small table of numbers. The marked cells are filled and bold."""
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            on = (i, j) in marked
            if on:
                f.rect(x + j * size, y + i * size, size, size, colour, colour, 1)
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            on = (i, j) in marked
            f.rect(x + j * size, y + i * size, size, size, "muted", None, 0.9)
            f.text(x + (j + 0.5) * size, y + (i + 0.5) * size, v, "ink" if on else "muted", 15, bold=on)


@figure("mf-routes")
def _():
    f = Fig(620, 214, "Three times the same two tables of three by three numbers. First row 1 of A is marked and column 2 of B, the sum is 6. Then column 1 of A and column 2 of B, the sum is 9. Then row 1 of A and row 2 of B, the sum is 7.")
    row = lambda i: {(i, k) for k in range(3)}
    column = lambda j: {(k, j) for k in range(3)}
    for n, (left, right, first, second, sign, result) in enumerate((
            (row(0), column(1), "row 1", "column 2", "AB", "1·0 + 2·3 + 0·1 = 6"),
            (column(0), column(1), "column 1", "column 2", "AᵀB", "1·0 + 3·3 + 0·1 = 9"),
            (row(0), row(1), "row 1", "row 2", "ABᵀ", "1·1 + 2·3 + 0·0 = 7"))):
        x = 10 + 209 * n
        f.text(x + 41, 16, "A", "ink", 15, bold=True)
        f.text(x + 141, 16, "B", "ink", 15, bold=True)
        _cells(f, x, 30, 27, _LEFT, left, "active")
        _cells(f, x + 100, 30, 27, _RIGHT, right, "compare")
        f.text(x + 40.5, 128, first, "active", 13, bold=True)
        f.text(x + 140.5, 128, second, "compare", 13, bold=True)
        f.text(x + 90, 160, sign, "ink", 17, bold=True)
        f.text(x + 90, 188, result, "ink", 13.5)
    return f


@figure("mf-tours")
def _():
    f = Fig(560, 330, "Two lakes above, three villages below. Solid arrows lead up from the villages, dashed arrows lead down. Three tours begin at the first village, one at the second and two at the third. Four begin at the first lake and two at the second.")
    lakes, villages = ((170, 74), (390, 74)), ((90, 250), (280, 250), (470, 250))
    up, down = ((2, 1), (0, 1), (1, 0)), ((1, 0, 2), (1, 1, 0))
    for i, v in enumerate(villages):
        for k, lake in enumerate(lakes):
            kinds = ["up"] * up[i][k] + ["down"] * down[k][i]
            for n, kind in enumerate(kinds):
                dx, dy = lake[0] - v[0], lake[1] - v[1]
                r = math.hypot(dx, dy)
                ux, uy = dx / r, dy / r
                off = 13 * (n - (len(kinds) - 1) / 2)
                p = (v[0] + 28 * ux - off * uy, v[1] + 28 * uy + off * ux)
                q = (lake[0] - 34 * ux - off * uy, lake[1] - 34 * uy + off * ux)
                if kind == "up":
                    f.line(*p, *q, "active", 2.2, arrow=True)
                else:
                    f.line(*q, *p, "compare", 2.2, dash=True, arrow=True)
    for k, (x, y) in enumerate(lakes):
        f.rect(x - 38, y - 22, 76, 44, "path", "path", 1.6, r=20)
        f.text(x, y, f"lake {k + 1}", "ink", 14, bold=True)
        f.text(x, y - 40, ("4 tours", "2 tours")[k], "done", 14.5, bold=True)
    for i, (x, y) in enumerate(villages):
        f.circle(x, y, 23, "ink", "path", 1.6)
        f.text(x, y, i + 1, "ink", 16, bold=True)
        f.text(x, y + 42, ("3 tours", "1 tour", "2 tours")[i], "done", 14.5, bold=True)
    f.text(6, 250, "village", "muted", 12.5, "start")
    return f


@figure("mf-homes")
def _():
    f = Fig(560, 330, "A picture with the price from 50 to 130 euros to the right and the walk from 0 to 35 minutes upwards. Three points form a thin triangle: home 1 at 60 and 30, home 2 at 90 and 10, home 3 at 120 and 2. Guest 1 lies inside at 107 and 6.5, guest 2 at 82 and 17.")
    ax = _panel(f, (52, 14, 494, 270), (50, 130), (0, 35), 0, xs=(60, 80, 100, 120), ys=(0, 10, 20, 30), fx=lambda v: f"{v} €")
    homes = ((60, 30), (90, 10), (120, 2))
    ax.area(homes, "path")
    f.poly([(ax.X(x), ax.Y(y)) for x, y in homes], "path", None, 2, closed=True)
    for (x, y), name, (dx, dy, anchor) in zip(homes, ("home 1", "home 2", "home 3"), ((10, -8, "start"), (-10, 14, "end"), (10, -8, "start"))):
        ax.dot(x, y, "ink")
        ax.label(x, y, name, "ink", 14, anchor, dx=dx, dy=dy, bold=True)
    e = math.e
    for scores, name, colour, (dx, dy, anchor) in (((1, e, e * e), "guest 1", "active", (6, -20, "start")), ((e, e, 1), "guest 2", "compare", (-22, 8, "end"))):
        s = sum(scores)
        x, y = (sum(w * h[c] for w, h in zip(scores, homes)) / s for c in (0, 1))
        ax.dot(x, y, colour)
        ax.label(x, y, name, colour, 14.5, anchor, dx=dx, dy=dy, bold=True)
    f.text(546, 322, "price per night", "muted", 12.5, "end")
    f.text(62, 24, "minutes on foot", "muted", 12.5, "start")
    return f


@figure("mf-buses")
def _():
    f = Fig(600, 296, "Bars whose width is the number of trips. The night line is very narrow, 10 trips, and 40 per cent high. The main line has 200 trips and the ring 90, both 10 per cent high. A dashed line at 20 per cent runs far above nearly all of it, a solid line at 11 per cent just above the wide bars.")
    ax = _panel(f, (52, 14, 534, 236), (0, 300), (0, 45), 0, xs=(10, 210, 300), ys=(0, 10, 20, 30, 40), fy=lambda v: f"{v} %")
    for x0, w, h, colour in ((0, 10, 40, "warn"), (10, 200, 10, "active"), (210, 90, 10, "compare")):
        ax.area([(x0, 0), (x0 + w, 0), (x0 + w, h), (x0, h)], colour)
        f.poly([(ax.X(x), ax.Y(y)) for x, y in ((x0, 0), (x0 + w, 0), (x0 + w, h), (x0, h))], colour, None, 1.8, closed=True)
    ax.seg(0, 20, 300, 20, "warn", 2.2, dash=True)
    ax.seg(0, 11, 300, 11, "done", 2.6)
    ax.label(300, 20, "average of the three heights: 20 %", "warn", 14, "end", dx=-6, dy=-14, bold=True)
    ax.label(300, 11, "late trips out of all trips: 11 %", "done", 14, "end", dx=-6, dy=-14, bold=True)
    ax.label(10, 40, "night: 10 trips", "ink", 13.5, "start", dx=8, dy=8)
    ax.label(110, 5, "main: 200 trips", "ink", 13.5, "middle")
    ax.label(255, 5, "ring: 90 trips", "ink", 13.5, "middle")
    f.text(586, 288, "trips, line after line", "muted", 12.5, "end")
    return f


@figure("mf-hens")
def _():
    f = Fig(330, 300, "Five hens A to E on a circle, joined by ten arrows. A points to B, C and D. B points to C, D and E. C points to D and E. D points to E. A thick arrow points from E back to A.")
    at = {n: (165 + 112 * math.sin(math.radians(72 * i)), 152 - 112 * math.cos(math.radians(72 * i))) for i, n in enumerate("ABCDE")}
    for pair in ("AB", "AC", "AD", "BC", "BD", "BE", "CD", "CE", "DE", "EA"):
        (x1, y1), (x2, y2) = at[pair[0]], at[pair[1]]
        r = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / r, (y2 - y1) / r
        back = pair == "EA"
        f.line(x1 + 24 * ux, y1 + 24 * uy, x2 - 25 * ux, y2 - 25 * uy, "warn" if back else "active", 3.4 if back else 1.9, arrow=True)
    for name, (x, y) in at.items():
        f.circle(x, y, 20, "ink", "path", 1.6)
        f.text(x, y, name, "ink", 16, bold=True)
    return f


@figure("mf-map")
def _():
    f = Fig(600, 270, "Left, three nests at (1, 2), (4, 6) and (−2, 6), a triangle that stands on its tip. Right, the map from the distances: the points (0, 8/3), (3, −4/3) and (−3, −4/3), the same triangle standing on its base.")
    for (x0, xr, yr, pts, name) in ((8, (-3.2, 5.2), (0.4, 7), ((1, 2), (4, 6), (-2, 6)), "on the wall"), (308, (-4.2, 4.2), (-3.1, 3.5), ((0, 8 / 3), (3, -4 / 3), (-3, -4 / 3)), "from the distances")):
        ax = _plane(f, (x0, 8, 284, 223), xr, yr)
        ax.area(pts, "path")
        f.poly([(ax.X(x), ax.Y(y)) for x, y in pts], "path", None, 2.2, closed=True)
        up = pts[1][1] > pts[0][1]
        for n, (x, y) in enumerate(pts):
            ax.dot(x, y, "active")
            ax.label(x, y, n + 1, "active", 15.5, "middle", dx=0 if n or up else 14, dy=(18 if (n == 0) == up else -16), bold=True)
        mid = ((pts[1][0] + pts[2][0]) / 2, pts[1][1])
        ax.label(*mid, "6 m", "ink", 14, "middle", dy=16 if up else -14)
        for a, side in ((pts[1], 1), (pts[2], -1)):
            ax.label((a[0] + pts[0][0]) / 2, (a[1] + pts[0][1]) / 2, "5 m", "ink", 14, "start" if side > 0 else "end", dx=10 * side, dy=6 if up else -6)
        f.text(x0 + 142, 254, name, "muted", 13.5)
    return f


@figure("mf-scarf")
def _():
    f = Fig(620, 236, "Two planks under a pull to both sides. In the upper one the cut runs straight across, and the arrow n points along the plank. In the lower one the cut is a long slant of 1 to 8, and the arrow n points nearly straight up.")
    for y in (28, 148):
        f.rect(70, y, 480, 44, "muted", "path", 1.8)
        f.line(62, y + 22, 14, y + 22, "ink", 3, arrow=True)
        f.line(558, y + 22, 606, y + 22, "ink", 3, arrow=True)
    f.line(310, 28, 310, 72, "warn", 3.6)
    f.line(310, 50, 372, 50, "active", 3, arrow=True)
    f.text(382, 50, "n", "active", 17, "start", bold=True)
    f.line(134, 148, 486, 192, "warn", 3.6)
    c, s = 1 / math.sqrt(65), 8 / math.sqrt(65)
    f.line(310, 170, 310 + 62 * c, 170 - 62 * s, "active", 3, arrow=True)
    f.text(328, 112, "n", "active", 17, "start", bold=True)
    f.text(70, 88, "butt joint", "ink", 13.5, "start")
    f.text(70, 212, "scarf joint, 1 to 8", "ink", 13.5, "start")
    return f


@figure("mf-ice")
def _():
    f = Fig(620, 156, "A ruler from −3 to 3. Gas stands at −2.47, fashion at −0.04, water at 0.31 and solid at 2.19.")
    x = lambda v: 310 + 92 * v
    f.line(x(-3.15), 92, x(3.2), 92, "muted", 1.6, arrow=True)
    for v in range(-3, 4):
        f.line(x(v), 86, x(v), 98, "muted", 1.4)
        f.text(x(v), 114, show(v), "muted", 12.5)
    for v, name, colour, dx, anchor in ((-2.47, "gas", "compare", 0, "middle"), (-0.04, "fashion", "muted", -4, "end"), (0.31, "water", "muted", 4, "start"), (2.19, "solid", "active", 0, "middle")):
        f.dot(x(v), 92, colour if colour != "muted" else "ink", 6)
        f.text(x(v) + dx, 66, name, "ink" if colour == "muted" else colour, 15, anchor, bold=True)
        f.text(x(v) + dx, 46, show(v, 2), "muted", 13, anchor)
    f.text(x(-3.15), 144, "like steam", "compare", 13.5, "start", bold=True)
    f.text(x(3.15), 144, "like ice", "active", 13.5, "end", bold=True)
    f.text(x(0), 144, "says nothing about it", "muted", 13.5)
    return f


# -- 12.17 mixed practice ---------------------------------------------------------------------


@figure("lm-piano")
def _():
    f = Fig(330, 330, "A grand piano seen from above. Leg A is at the lower left, leg B 12 decimetres to the right of it, leg C at the narrow end, 15 decimetres further back. The point G lies between A and B, a little inside. P is on the right side, outside the triangle but still above the case.")
    ax = _Open(f, (20, 16, 290, 290), (-3, 15), (-1.5, 16.5))
    body = [(-1.6, -0.9), (13.6, -0.9), (13.6, 5.5)] + [(13.6 - 6.4 * math.sin(math.radians(4.5 * k)) ** 2, 5.5 + 9 * k / 20) for k in range(1, 21)] + [(2.8 + 4.4 * math.cos(math.radians(9 * k)), 14.5 + 1.7 * math.sin(math.radians(9 * k))) for k in range(1, 21)]
    ax.area(body, "path")
    f.poly([(ax.X(x), ax.Y(y)) for x, y in body], "muted", None, 1.6, closed=True)
    legs = (("A", 0, 0, "end", -12, -2), ("B", 12, 0, "start", 11, -12), ("C", 3, 15, "end", -12, 4))
    f.poly([(ax.X(x), ax.Y(y)) for _n, x, y, *_r in legs], "active", None, 2.2, closed=True)
    for name, x, y, anchor, dx, dy in legs:
        ax.dot(x, y, "active")
        ax.label(x, y, name, "active", 16, anchor, dx=dx, dy=dy, bold=True)
    ax.dot(6, 3, "done")
    ax.label(6, 3, "G", "done", 16, "start", dx=10, dy=0, bold=True)
    ax.dot(12, 6, "compare")
    ax.label(12, 6, "P", "compare", 16, "middle", dx=0, dy=-16, bold=True)
    return f


@figure("lm-debts")
def _():
    f = Fig(330, 300, "Four people A, B, C, D at the corners of a square. Arrows: A to B with 30, B to C with 50, C to A with 20, C to D with 15, D to A with 40.")
    at = {"A": (62, 60), "B": (268, 60), "C": (268, 240), "D": (62, 240)}
    for one, two, text, dx, dy in (("A", "B", 30, 0, -14), ("B", "C", 50, 18, 0), ("C", "A", 20, 14, -12), ("C", "D", 15, 0, 18), ("D", "A", 40, -18, 0)):
        (x1, y1), (x2, y2) = at[one], at[two]
        r = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / r, (y2 - y1) / r
        f.line(x1 + 25 * ux, y1 + 25 * uy, x2 - 27 * ux, y2 - 27 * uy, "active", 2.4, arrow=True)
        f.text((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, text, "ink", 15, bold=True)
    for name, (x, y) in at.items():
        f.circle(x, y, 21, "ink", "path", 1.6)
        f.text(x, y, name, "ink", 16, bold=True)
    return f


@figure("lm-notes")
def _():
    f = Fig(420, 402, "Deviation of the length to the right, of the width upwards, from −5 to 5. A slanted ellipse along the rising diagonal and a square from −2 to 2. The point (1.2, −1.2) lies in the square but outside the ellipse. The point (2.2, 2) lies in the ellipse but outside the square.")
    ax = _panel(f, (44, 12, 348, 348), (-4.6, 4.6), (-4.6, 4.6), 0, xs=(-4, -2, 0, 2, 4), ys=(-4, -2, 0, 2, 4))
    p, q = 3 * math.sqrt(1.8), 3 * math.sqrt(0.2)
    ring = []
    for k in range(120):
        t = math.radians(3 * k)
        u, v = p * math.cos(t), q * math.sin(t)
        ring.append(((u + v) / math.sqrt(2), (u - v) / math.sqrt(2)))
    ax.area(ring, "active")
    f.poly([(ax.X(x), ax.Y(y)) for x, y in ring], "active", None, 2.4, closed=True)
    f.poly([(ax.X(x), ax.Y(y)) for x, y in ((-2, -2), (2, -2), (2, 2), (-2, 2))], "compare", None, 2.2, closed=True, dash=True)
    for x, y, text, colour, dx, dy, anchor in ((1.5, 1.5, "q = 2.5", "done", -10, 6, "end"), (1.2, -1.2, "q = 14.4", "warn", 8, 18, "end"), (2.2, 2.0, "q = 5.0", "done", 38, 4, "start")):
        ax.dot(x, y, colour)
        ax.label(x, y, text, "ink", 14, anchor, dx=dx, dy=dy, bold=True)
    f.text(392, 394, "length", "muted", 12.5, "end")
    f.text(54, 22, "width", "muted", 12.5, "start")
    return f


@figure("lm-robot")
def _():
    f = Fig(330, 320, "A path of nine straight stretches that bends to the left each time and closes nearly to a circle. The start is at the origin, the middle of the circle at (1, 3).")
    ax = _plane(f, (12, 10, 306, 296), (-3.1, 5.2), (-1.0, 7.03))
    ring = [(1 + math.sqrt(10) * math.cos(math.radians(3 * k)), 3 + math.sqrt(10) * math.sin(math.radians(3 * k))) for k in range(121)]
    f.poly([(ax.X(x), ax.Y(y)) for x, y in ring], "done", None, 1.6, dash=True)
    p, d = (0.0, 0.0), (2.0, 0.0)
    for k in range(9):
        n = (p[0] + d[0], p[1] + d[1])
        ax.seg(*p, *n, "active", 2.8, arrow=True)
        p, d = n, (0.8 * d[0] - 0.6 * d[1], 0.6 * d[0] + 0.8 * d[1])
    ax.dot(1, 3, "done")
    ax.label(1, 3, "c = (1, 3)", "done", 14.5, "start", dx=10, dy=-10, bold=True)
    ax.dot(0, 0, "ink")
    ax.label(0, 0, "start", "ink", 14, "end", dx=-8, dy=12, bold=True)
    return f


@figure("lm-shears")
def _():
    f = Fig(620, 372, "Four pictures of the letter F. First upright. Then pushed sideways, so that it leans to the left. Then its columns pushed upwards to the right. After the third push it is the upright letter again, but turned to the left by 37 degrees.")
    S, T = ((1, -1 / 3), (0, 1)), ((1, 0), (0.6, 1))
    mul = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    letter = [(-0.6, -1), (-0.2, -1), (-0.2, -0.15), (0.45, -0.15), (0.45, 0.25), (-0.2, 0.25), (-0.2, 0.6), (0.75, 0.6), (0.75, 1), (-0.6, 1)]
    one = ((1, 0), (0, 1))
    for i, (m, name) in enumerate(((one, "the picture"), (S, "1. rows sideways"), (mul(T, S), "2. columns up and down"), (mul(S, mul(T, S)), "3. rows sideways again"))):
        x0, y0 = 8 + 306 * (i % 2), 6 + 186 * (i // 2)
        ax = _Open(f, (x0, y0, 298, 152), (-2.7, 2.7), (-1.377, 1.377))
        go = lambda p: (m[0][0] * p[0] + m[0][1] * p[1], m[1][0] * p[0] + m[1][1] * p[1])
        ax.seg(-2.6, 0, 2.6, 0, "muted", 1)
        ax.seg(0, -1.34, 0, 1.34, "muted", 1)
        shape = [go(p) for p in letter]
        ax.area(shape, "path")
        f.poly([(ax.X(x), ax.Y(y)) for x, y in shape], "path", None, 2.2, closed=True)
        f.text(x0 + 149, y0 + 164, name, "ink", 14, bold=True)
    return f


@figure("lm-stork")
def _():
    f = Fig(620, 230, "Two long strips cross at an angle of 10 degrees. The region where they overlap is a diamond, 1,148 metres long and 100 metres wide. The true place is in its middle.")
    k = 0.44
    X, Y = lambda x: 310 + k * x, lambda y: 108 - k * y
    c, s = math.cos(math.radians(5)), math.sin(math.radians(5))
    for sign, colour in ((1, "active"), (-1, "compare")):
        ends = []
        for e, side in ((50, -1), (50, 1), (-50, 1), (-50, -1)):
            x = 690 * side
            ends.append((X(x), Y((e + sign * x * s) / c)))
        f.poly(ends, colour, colour, 1.6, closed=True)
    far, wide = 50 / s, 50 / c
    f.poly([(X(-far), Y(0)), (X(0), Y(wide)), (X(far), Y(0)), (X(0), Y(-wide))], "ink", None, 2.6, closed=True)
    f.dot(X(0), Y(0), "done", 5)
    f.text(X(0) + 12, Y(0), "stork", "done", 14.5, "start", bold=True)
    f.line(X(0), 200, X(far), 200, "ink", 1.6, arrow=True)
    f.line(X(0), 200, X(-far), 200, "ink", 1.6, arrow=True)
    f.text(X(0), 218, "574 m to each side", "ink", 14)
    return f


@figure("lm-line")
def _():
    f = Fig(600, 236, "A line between two posts that are four metres apart. It is bent at three pegs. The second peg is deepest, the first is a little less deep, the third least. From the pegs hang things with 10, 20 and 5 newtons.")
    X, Y = lambda x: 40 + 130 * x, lambda y: 40 + 390 * y
    pegs = ((0, 0), (1, 0.1875), (2, 0.275), (3, 0.1625), (4, 0))
    f.line(X(0), 40, X(4), 40, "muted", 1.4, dash=True)
    for x in (0, 4):
        f.line(X(x), 22, X(x), 226, "ink", 5)
    f.poly([(X(x), Y(y)) for x, y in pegs], "active", None, 3)
    for (x, y), w, text in zip(pegs[1:4], (26, 34, 20), ("10 N", "20 N", "5 N")):
        f.line(X(x), 46, X(x), Y(y) - 7, "compare", 1.4, dash=True)
        f.rect(X(x) - w, Y(y) + 4, 2 * w, 1.35 * w, "path", "path", 1.6, r=3)
        f.dot(X(x), Y(y), "active", 5)
        f.text(X(x), Y(y) + 4 + 0.68 * w, text, "ink", 14, bold=True)
    for (x, y), name in zip(pegs[1:4], ("y₁", "y₂", "y₃")):
        f.text(X(x) + 9, (46 + Y(y)) / 2, name, "compare", 15, "start", bold=True)
    for x in range(5):
        f.text(X(x), 14, f"{x} m", "muted", 12.5)
    return f


# -- 12.18 paper lab ----------------------------------------------------------


@figure("lab12-earth")
def _():
    f = Fig(520, 330, "A quarter of a very flat ellipse, half as wide again as it is high. Dashed plumb lines stand at right angles on the ground at every ten degrees of latitude. The marks on the ground lie close together near the equator and far apart near the pole.")
    a, b, ox, oy = 420.0, 260.0, 50.0, 296.0

    def at(deg):
        c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
        r = math.sqrt(a * a * c * c + b * b * s * s)
        return a * a * c / r, b * b * s / r, c, s

    f.poly([(ox, oy)] + [(ox + at(d)[0], oy - at(d)[1]) for d in range(0, 91, 2)], "path", "path", 0, closed=True)
    f.line(ox, oy, ox + a + 26, oy, "muted", 1.2)
    f.line(ox, oy, ox, oy - b - 22, "muted", 1.2)
    f.poly([(ox + at(d)[0], oy - at(d)[1]) for d in range(0, 91, 1)], "path", None, 3)
    for d in range(0, 91, 10):
        x, y, c, s = at(d)
        f.line(ox + x - 60 * c, oy - y + 60 * s, ox + x + 20 * c, oy - y - 20 * s, "muted", 1.3, dash=True)
        f.dot(ox + x, oy - y, "ink", 4)
    for d0, d1, colour in ((0, 10, "compare"), (80, 90, "active")):
        f.poly([(ox + at(d)[0], oy - at(d)[1]) for d in range(d0, d1 + 1)], colour, None, 6)
    f.text(ox + 12, oy - b - 26, "pole", "ink", 13.5, "start")
    f.text(ox + a - 4, oy + 18, "equator", "ink", 13.5)
    f.text(ox + 14, oy - b + 84, "ten degrees", "active", 13.5, "start", bold=True)
    f.text(ox + a - 14, oy - 34, "ten degrees", "compare", 13.5, "end", bold=True)
    return f


@figure("lab12-degrees")
def _():
    f = Fig(540, 330, "Four points over the cosine from minus 0.2 to 0.12. The length of a degree falls from 28,538 at point 1 on the left to 28,472 at point 4 on the right. The best line runs through the middle of them. A dashed line with half of the slope is much flatter.")
    ax = _panel(f, (78, 20, 440, 256), (-0.2, 0.12), (28460, 28560), (0.04, 20), (-0.2, -0.12, -0.04, 0.04, 0.12), range(28460, 28561, 20), fy=lambda v: f"{v:,}")
    ax.plot(lambda x: 28497.72 - 271.1 * x, "path", 3)
    ax.plot(lambda x: 28508.23 - 1.5 / 320 * 28500 * (x + 0.03875), "compare", 2, dash=True)
    for x, y, name, dx, dy in ((-0.172, 28538.1, "1", -12, 10), (-0.088, 28533.1, "2", 14, -8), (0.011, 28489.5, "3", 0, 20), (0.094, 28472.2, "4", -12, 14)):
        ax.dot(x, y, "active")
        ax.label(x, y, name, "active", 15, dx=dx, dy=dy, bold=True)
    ax.label(0.03, 28486, "1/158", "path", 13.5, "start", dx=26, dy=-4, bold=True)
    ax.label(0.075, 28493, "1/320", "compare", 13.5, "start", dx=4, dy=-14, bold=True)
    f.text(298, 314, "cosine of L + L′", "ink", 13)
    return f


@figure("lab12-stations")
def _():
    f = Fig(540, 310, "Two bars for each of the five places. In the best fit the errors are minus 0.73, 1.83, minus 1.55, 0.42 and 0.03 seconds. With the known flattening they are 3.06, 0.00, minus 5.83, minus 0.88 and 3.62 seconds.")
    zero, unit = 134.0, 22.0
    for k, (name, best, known) in enumerate((("Dunkirk", -0.73, 3.06), ("Panthéon", 1.83, 0.0), ("Evaux", -1.55, -5.83), ("Carcassonne", 0.42, -0.88), ("Montjuïc", 0.03, 3.62))):
        x = 56 + 102 * k
        for dx, v, colour in ((-19, best, "path"), (19, known, "warn")):
            f.rect(x + dx - 14, zero - max(v, 0) * unit, 28, max(abs(v) * unit, 1), colour, colour, 1.6)
            f.text(x + dx, zero - v * unit + (-12 if v >= 0 else 13), f"{v:.2f}".replace("-", "−"), colour, 12, bold=True)
        f.text(x, 294, name, "ink", 13)
    f.line(8, zero, 532, zero, "ink", 1.6)
    f.rect(20, 14, 14, 14, "path", "path", 1.6)
    f.text(42, 21, "best fit, 1/148", "path", 13, "start", bold=True)
    f.rect(176, 14, 14, 14, "warn", "warn", 1.6)
    f.text(198, 21, "known flattening, 1/320", "warn", 13, "start", bold=True)
    return f


_FACE = ((6, 6, 6), (5, 1, 5), (1, 2, 1), (1, 4, 1))


@figure("lab12-faces")
def _():
    f = Fig(338, 146, "Three small pictures of three by four pixels and their average. Person 1 has the darkest hair and eyes as dark as the average. Person 2 has very dark eyes. Person 3 has light hair and light eyes. The nose, the cheeks and the mouth are the same.")
    for k, (name, hair, eyes) in enumerate((("person 1", 1, 0), ("person 2", 0, 2), ("person 3", -1, -2), ("average", 0, 0))):
        rows = [list(r) for r in _FACE]
        rows[0] = [v + hair for v in rows[0]]
        rows[1][0] += eyes
        rows[1][2] += eyes
        x = 4 + 83 * k + (3 if k == 3 else 0)
        _tiles(f, x, 8, 26, [[v / 8 for v in r] for r in rows])
        f.text(x + 39, 130, name, "muted" if k == 3 else "ink", 13, bold=k < 3)
    return f


@figure("lab12-eigenfaces")
def _():
    f = Fig(420, 238, "Two small pictures of three by four pixels with numbers. In the first the three hair pixels have plus 0.22 and the two eyes plus 0.65. In the second the hair has plus 0.53 and the eyes have minus 0.27. All other pixels are 0.")
    for k, (name, hair, eyes) in enumerate((("first eigenface", 1 / math.sqrt(21), 3 / math.sqrt(21)), ("second eigenface", 2 / math.sqrt(14), -1 / math.sqrt(14)))):
        rows = [[hair] * 3, [eyes, 0, eyes], [0, 0, 0], [0, 0, 0]]
        x = 24 + 216 * k
        for i, row in enumerate(rows):
            for j, v in enumerate(row):
                if v:
                    colour = "active" if v > 0 else "warn"
                    f.rect(x + 52 * j, 12 + 48 * i, 52, 48, colour, colour, 0)
                f.rect(x + 52 * j, 12 + 48 * i, 52, 48, "muted", None, 0.9)
                f.text(x + 52 * j + 26, 12 + 48 * i + 24, f"{v:+.2f}".replace("-", "−") if v else "0", "ink" if v else "muted", 13, bold=bool(v))
        f.text(x + 78, 224, name, "ink", 13.5, bold=True)
    return f


@figure("lab12-space")
def _():
    f = Fig(500, 350, "A plane with the first weight to the right and the second upwards. Person 1 stands at 0.65 and 1.60, person 2 at 2.62 and minus 1.07, person 3 at minus 3.27 and minus 0.53. Arrows of equal length and direction start at all three. The arrow of person 3 ends exactly at person 1.")
    ax = _panel(f, (40, 16, 440, 286), (-4.2, 7.2), (-2.4, 4.6), (1, 1), (-4, -2, 0, 2, 4, 6), (-2, 0, 2, 4))
    ax.seg(-4.2, 0, 7.2, 0, "ink", 1.2)
    ax.seg(0, -2.4, 0, 4.6, "ink", 1.2)
    r21, r14 = math.sqrt(21), math.sqrt(14)
    step = (18 / r21, 8 / r14)
    for x, y, name, dx, dy, side in ((3 / r21, 6 / r14, "person 1", 12, 16, "start"), (12 / r21, -4 / r14, "person 2", 12, 14, "start"), (-15 / r21, -2 / r14, "person 3", 0, 22, "middle")):
        ax.seg(x, y, x + 0.96 * step[0], y + 0.96 * step[1], "warn", 2.2, arrow=True)
        ax.dot(x, y, "path")
        ax.label(x, y, name, "path", 13.5, side, dx=dx, dy=dy, bold=True)
    ax.label(-1.6, 0.55, "two steps darker", "warn", 12.5, "end", dx=-6, dy=-10)
    f.text(260, 334, "first weight", "ink", 13)
    f.text(ax.X(0) + 8, 28, "second weight", "ink", 13, "start")
    return f


def _page_box(f, x, y, name, colour, w=92, h=38):
    f.rect(x - w / 2, y - h / 2, w, h, colour, colour, 1.8, r=6)
    f.text(x, y, name, "ink", 14, bold=True)


@figure("lab12-web")
def _():
    f = Fig(336, 236, "Weather at the upper left, Camping at the upper right, Fishing at the lower left, Boats at the lower right. Arrows go from Weather to Camping, from Boats to Weather and Fishing, from Fishing to Weather, and from Camping to all three.")
    w, c, b, g = (54, 34), (282, 34), (282, 200), (54, 200)
    f.line(102, 27, 233, 27, "active", 2.2, arrow=True)
    f.line(234, 42, 103, 42, "active", 2.2, arrow=True)
    f.line(g[0], 180, w[0], 56, "active", 2.2, arrow=True)
    f.line(c[0], 54, b[0], 178, "active", 2.2, arrow=True)
    f.line(235, 200, 103, 200, "active", 2.2, arrow=True)
    f.line(238, 180, 90, 57, "active", 2.2, arrow=True)
    f.line(238, 54, 90, 178, "active", 2.2, arrow=True)
    for at, name in ((w, "Weather"), (c, "Camping"), (b, "Boats"), (g, "Fishing")):
        _page_box(f, *at, name, "path")
    return f


@figure("lab12-sink")
def _():
    f = Fig(336, 206, "Four pages. On the left A above B with arrows in both directions between them. On the right C above D, also with arrows in both directions. One arrow goes from A to C.")
    for x, colour in ((58, "path"), (274, "warn")):
        f.line(x - 9, 58, x - 9, 144, colour, 2.2, arrow=True)
        f.line(x + 9, 146, x + 9, 60, colour, 2.2, arrow=True)
    f.line(90, 36, 240, 36, "active", 2.4, arrow=True)
    for x, y, name, colour in ((58, 36, "A", "path"), (58, 168, "B", "path"), (274, 36, "C", "warn"), (274, 168, "D", "warn")):
        _page_box(f, x, y, name, colour, 60, 40)
    f.text(166, 176, "no way back", "muted", 13)
    return f


_ROUNDS = (1.57e7, 1.92e7, 9.89e6, 6.30e6, 4.19e6, 2.73e6, 1.83e6, 1.27e6, 8.86e5, 6.30e5, 4.52e5, 3.32e5, 2.47e5, 1.85e5, 1.41e5, 1.07e5, 8.20e4, 6.30e4, 4.89e4, 3.75e4, 2.94e4, 2.28e4, 1.79e4, 1.41e4, 1.10e4, 8.76e3, 6.88e3, 5.52e3, 4.38e3, 3.51e3, 2.82e3, 2.28e3, 1.83e3, 1.47e3, 1.21e3, 989, 802, 658, 541, 443, 367, 301, 252, 207, 173, 144, 119, 100, 83.8, 70.3)


@figure("lab12-rounds")
def _():
    f = Fig(540, 340, "Fifty points from round 3 to round 52. The second lies above the first. After that they fall from twenty million to seventy, steeply at first and then more and more gently. A dashed straight line from round 4 falls more slowly and reaches twenty-four thousand in round 52.")
    ax = _panel(f, (74, 18, 448, 272), (0, 54), (1, 8), (10, 1), range(0, 51, 10), range(1, 9), fy=lambda v: ("10" + "".join("⁰¹²³⁴⁵⁶⁷⁸⁹"[int(d)] for d in str(v))))
    ax.plot(lambda n: math.log10(1.92e7) - (n - 4) * math.log10(1.15), "compare", 2.4, domain=(4, 54), dash=True)
    for n, v in enumerate(_ROUNDS, 3):
        ax.dot(n, math.log10(v), "path")
    ax.label(36, 6.45, "13 per cent less in each round", "compare", 13)
    ax.label(19, 2.9, "read from the paper", "path", 13)
    f.text(298, 326, "round", "ink", 13)
    return f
