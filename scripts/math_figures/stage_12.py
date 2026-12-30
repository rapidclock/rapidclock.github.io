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
