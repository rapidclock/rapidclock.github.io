"""Static figures of the Mathematics track, drawn as SVG.

One file per stage (stage_01.py, ...). A figure is a function that returns a Fig:

    @figure("fractions-quarters")
    def _():
        f = Fig(520, 90, "A bar cut into four equal parts, three of them filled.")
        f.rect(20, 20, 360, 30, fill="path")
        return f

scripts/export_math_figures.py writes each one to _includes/figures/math/<name>.svg,
and a page shows it with

    {% include figure.html name="fractions-quarters" caption="..." %}

Colours are names from the site's colour language (ink, muted, path, active,
compare, done, new, warn). They become CSS classes, so a figure follows the
light and the dark theme. Text may hold *x* for an italic letter.
"""

from __future__ import annotations

import math
import re
from html import escape

FIGURES: dict[str, object] = {}
COLOURS = ("ink", "muted", "path", "active", "compare", "done", "new", "warn")


def figure(name: str):
    def register(fn):
        if name in FIGURES:
            raise ValueError(f"two figures are called {name}")
        FIGURES[name] = fn
        return fn

    return register


def n(v: float) -> str:
    """A coordinate with at most two decimals."""
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def show(v: float, digits: int = 2) -> str:
    """A number as a label: 2.50 is 2.5, and the minus sign is a real one."""
    s = f"{v:.{digits}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return ("0" if s in ("-0", "") else s).replace("-", "−")


class Fig:
    def __init__(self, w: float, h: float, alt: str) -> None:
        self.w, self.h, self.alt = w, h, alt
        self.out: list[str] = []

    # -- shapes ---------------------------------------------------------
    def _stroke(self, colour: str, width: float, dash: bool) -> str:
        assert colour in COLOURS, colour
        return f'class="s-{colour}" stroke-width="{n(width)}"' + (' stroke-dasharray="5 4"' if dash else "")

    def _fill(self, fill: str | None) -> str:
        """fill: None, a colour (its soft tone), or "solid-<colour>"."""
        if fill is None:
            return "f-none"
        assert fill.removeprefix("solid-") in COLOURS, fill
        return f"f-{fill}"

    def line(self, x1, y1, x2, y2, colour="ink", width=1.5, dash=False, arrow=False) -> None:
        self.out.append(f'<line x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}" {self._stroke(colour, width, dash)}/>')
        if arrow:
            self.head(x1, y1, x2, y2, colour)

    def head(self, x1, y1, x2, y2, colour="ink", size=8) -> None:
        """An arrow head at (x2, y2), pointing away from (x1, y1)."""
        ang = math.atan2(y2 - y1, x2 - x1)
        pts = [(x2, y2)] + [(x2 - size * math.cos(ang + s), y2 - size * math.sin(ang + s)) for s in (0.42, -0.42)]
        self.out.append(f'<polygon points="{" ".join(f"{n(x)},{n(y)}" for x, y in pts)}" class="f-solid-{colour}"/>')

    def rect(self, x, y, w, h, colour="ink", fill=None, width=1.5, dash=False, r=0) -> None:
        self.out.append(f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"' + (f' rx="{n(r)}"' if r else "") + f' class="s-{colour} {self._fill(fill)}" stroke-width="{n(width)}"' + (' stroke-dasharray="5 4"' if dash else "") + "/>")

    def circle(self, x, y, r, colour="ink", fill=None, width=1.5, dash=False) -> None:
        self.out.append(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" class="s-{colour} {self._fill(fill)}" stroke-width="{n(width)}"' + (' stroke-dasharray="5 4"' if dash else "") + "/>")

    def dot(self, x, y, colour="ink", r=4.5) -> None:
        self.out.append(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" class="f-solid-{colour}"/>')

    def hollow(self, x, y, colour="ink", r=4.5) -> None:
        """An open point: the curve does not reach it."""
        self.out.append(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" class="s-{colour} f-surface" stroke-width="2"/>')

    def poly(self, points, colour="ink", fill=None, width=1.5, closed=False, dash=False) -> None:
        tag = "polygon" if closed else "polyline"
        pts = " ".join(f"{n(x)},{n(y)}" for x, y in points)
        self.out.append(f'<{tag} points="{pts}" class="s-{colour} {self._fill(fill)}" stroke-width="{n(width)}" stroke-linejoin="round" stroke-linecap="round"' + (' stroke-dasharray="5 4"' if dash else "") + "/>")

    def arc(self, cx, cy, r, a0, a1, colour="ink", width=1.5, fill=None) -> None:
        """Part of a circle from angle a0 to a1, in degrees, counter-clockwise as in mathematics."""
        steps = max(2, int(abs(a1 - a0) / 3))
        pts = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / steps)), cy - r * math.sin(math.radians(a0 + (a1 - a0) * i / steps))) for i in range(steps + 1)]
        if fill:
            self.poly([(cx, cy)] + pts, colour, fill, width, closed=True)
        else:
            self.poly(pts, colour, None, width)

    def text(self, x, y, s, colour="ink", size=14, anchor="middle", bold=False, mono=False) -> None:
        assert colour in COLOURS, colour
        body = re.sub(r"\*([^*]+)\*", r'<tspan font-style="italic">\1</tspan>', escape(str(s), quote=False))
        cls = f"t-{colour}" + (" t-bold" if bold else "") + (" t-mono" if mono else "")
        self.out.append(f'<text x="{n(x)}" y="{n(y)}" class="{cls}" font-size="{n(size)}" text-anchor="{anchor}" dominant-baseline="middle">{body}</text>')

    # -- things made of shapes -------------------------------------------
    def bar(self, x, y, w, h, parts: int, filled: float, colour="path", label: str | None = None, label_colour="ink") -> None:
        """A whole cut into equal parts, of which `filled` (a count of parts, may be a fraction) are shaded."""
        self.rect(x, y, w * filled / parts, h, colour, fill=colour, width=0)
        for i in range(1, parts):
            self.line(x + w * i / parts, y, x + w * i / parts, y + h, "ink", 1)
        self.rect(x, y, w, h, "ink", None, 1.5)
        if label:
            self.text(x + w + 14, y + h / 2, label, label_colour, 15, "start")

    def brace(self, x1, x2, y, label, colour="ink", below=True, size=13) -> None:
        """A bracket under (or over) a stretch, with a label."""
        d = 6 if below else -6
        self.poly([(x1, y), (x1, y + d), (x2, y + d), (x2, y)], colour, None, 1.2)
        self.text((x1 + x2) / 2, y + d + (12 if below else -11), label, colour, size)

    def number_line(self, x, y, w, lo, hi, step=1, labels=None, colour="ink", arrows=True, minor=None):
        """A number line. Returns the function that turns a number into an x coordinate."""
        X = lambda v: x + (v - lo) / (hi - lo) * w  # noqa: E731
        self.line(x - 16, y, x + w + 16, y, colour, 1.5)
        if arrows:
            self.head(x, y, x + w + 16, y, colour)
            self.head(x + w, y, x - 16, y, colour)
        if minor:
            v = lo
            while v <= hi + 1e-9:
                self.line(X(v), y - 3, X(v), y + 3, colour, 1)
                v += minor
        v = lo
        while v <= hi + 1e-9:
            self.line(X(v), y - 6, X(v), y + 6, colour, 1.5)
            text = (labels or {}).get(round(v, 6), show(v)) if labels is not False else None
            if text:
                self.text(X(v), y + 20, text, colour, 13)
            v += step
        return X

    def svg(self) -> str:
        return (
            f'<svg class="fig-svg" viewBox="0 0 {n(self.w)} {n(self.h)}" width="{n(self.w)}" height="{n(self.h)}" role="img" aria-label="{escape(self.alt)}">'
            + "".join(self.out)
            + "</svg>\n"
        )


class Axes:
    """A coordinate system inside a Fig: grid, axes, graphs of functions, points."""

    def __init__(self, fig: Fig, box, xr, yr, grid=1.0, ticks=1.0, xname="x", yname="y", tick_labels=True, fmt=show) -> None:
        self.f = fig
        self.x, self.y, self.w, self.h = box
        self.xr, self.yr = xr, yr
        f = fig
        steps = lambda lo, hi, s: [round(lo + i * s, 9) for i in range(int(math.floor((hi - lo) / s + 1e-9)) + 1)]  # noqa: E731
        # grid and ticks: one step for both axes, or a pair (step along x, step along y)
        gx, gy = grid if isinstance(grid, tuple) else (grid, grid)
        tx, ty = ticks if isinstance(ticks, tuple) else (ticks, ticks)
        if gx:
            for v in steps(math.ceil(xr[0] / gx) * gx, xr[1], gx):
                f.line(self.X(v), self.y, self.X(v), self.y + self.h, "muted", 0.6)
        if gy:
            for v in steps(math.ceil(yr[0] / gy) * gy, yr[1], gy):
                f.line(self.x, self.Y(v), self.x + self.w, self.Y(v), "muted", 0.6)
        # The axes go through 0 where 0 is in view, and along the edge otherwise.
        self.ax_y = self.Y(min(max(0, yr[0]), yr[1]))
        self.ax_x = self.X(min(max(0, xr[0]), xr[1]))
        f.line(self.x, self.ax_y, self.x + self.w + 10, self.ax_y, "ink", 1.5, arrow=True)
        f.line(self.ax_x, self.y + self.h, self.ax_x, self.y - 10, "ink", 1.5, arrow=True)
        if xname:
            f.text(self.x + self.w + 20, self.ax_y, xname, "ink", 14)
        if yname:
            f.text(self.ax_x, self.y - 20, yname, "ink", 14)
        if tx:
            for v in steps(math.ceil(xr[0] / tx) * tx, xr[1], tx):
                if abs(v) < 1e-9 and yr[0] < 0 < yr[1]:
                    continue
                f.line(self.X(v), self.ax_y - 3, self.X(v), self.ax_y + 3, "ink", 1)
                if tick_labels:
                    f.text(self.X(v), self.ax_y + 14, fmt(v), "muted", 11)
        if ty:
            for v in steps(math.ceil(yr[0] / ty) * ty, yr[1], ty):
                if abs(v) < 1e-9 and xr[0] < 0 < xr[1]:
                    continue
                f.line(self.ax_x - 3, self.Y(v), self.ax_x + 3, self.Y(v), "ink", 1)
                if tick_labels:
                    f.text(self.ax_x - 8, self.Y(v), fmt(v), "muted", 11, "end")

    def X(self, v: float) -> float:
        return self.x + (v - self.xr[0]) / (self.xr[1] - self.xr[0]) * self.w

    def Y(self, v: float) -> float:
        return self.y + self.h - (v - self.yr[0]) / (self.yr[1] - self.yr[0]) * self.h

    def plot(self, fn, colour="path", width=2.5, domain=None, dash=False, samples=400) -> None:
        """The graph of y = fn(x), cut at the edges of the box. Breaks where fn has no value or jumps."""
        lo, hi = self.yr
        a, b = domain or self.xr
        piece: list[tuple[float, float]] = []
        prev = None

        def edge(p, q):
            bound = hi if q[1] > hi else lo
            t = (bound - p[1]) / (q[1] - p[1])
            return (p[0] + t * (q[0] - p[0]), bound)

        def flush():
            if len(piece) > 1:
                self.f.poly([(self.X(px), self.Y(py)) for px, py in piece], colour, None, width, dash=dash)
            piece.clear()

        for i in range(samples + 1):
            xv = a + (b - a) * i / samples
            try:
                yv = fn(xv)
            except (ValueError, ZeroDivisionError, OverflowError):
                yv = None
            here = (xv, yv) if yv is not None and isinstance(yv, (int, float)) and math.isfinite(yv) else None
            inside = here is not None and lo <= here[1] <= hi
            prev_inside = prev is not None and lo <= prev[1] <= hi
            jump = here is not None and prev is not None and abs(here[1] - prev[1]) > (hi - lo) * 1.5
            if inside:
                if prev is not None and not prev_inside and not jump:
                    piece.append(edge(here, prev))
                piece.append(here)
            else:
                if here is not None and prev_inside and not jump:
                    piece.append(edge(prev, here))
                flush()
            prev = here
        flush()

    def seg(self, x1, y1, x2, y2, colour="ink", width=1.5, dash=False, arrow=False) -> None:
        self.f.line(self.X(x1), self.Y(y1), self.X(x2), self.Y(y2), colour, width, dash, arrow)

    def dot(self, x, y, colour="ink", label=None, dx=8, dy=-12, anchor="start", size=13, hollow=False) -> None:
        (self.f.hollow if hollow else self.f.dot)(self.X(x), self.Y(y), colour)
        if label:
            self.f.text(self.X(x) + dx, self.Y(y) + dy, label, colour, size, anchor)

    def label(self, x, y, s, colour="ink", size=13, anchor="middle", dx=0, dy=0, bold=False) -> None:
        self.f.text(self.X(x) + dx, self.Y(y) + dy, s, colour, size, anchor, bold)

    def area(self, points, colour="path") -> None:
        """A shaded region with corners at these data points."""
        self.f.poly([(self.X(px), self.Y(py)) for px, py in points], colour, colour, 0, closed=True)
