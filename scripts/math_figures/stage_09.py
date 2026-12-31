"""Figures of Stage 9, Differential calculus."""

from __future__ import annotations

import math
import struct

from . import Axes, Fig, figure, show


def _thousands(v):
    """6500 as 6,500."""
    return f"{v:,.0f}".replace("-", "−")


def _edge_labels(ax, xs, ys, fmt=show):
    """Tick labels along the lower and the left edge of a box."""
    for v in xs:
        ax.f.text(ax.X(v), ax.y + ax.h + 14, fmt(v), "muted", 11)
    for v in ys:
        ax.f.text(ax.x - 8, ax.Y(v), fmt(v), "muted", 11, "end")


# -- 9.1 the derivative at a point ---------------------------------------------


def _bill(p):
    """The fuel bill of station A in dollars an hour at p megawatts."""
    return 900 + 16 * p + 0.06 * p * p


@figure("der-cost")
def _():
    f = Fig(660, 350, "The fuel bill of a power station against its output, from 0 to 300 megawatts. The curve starts at 900 dollars an hour and bends upwards. A dot marks 200 megawatts and 6,500 dollars. A straight line runs from the origin to the dot and beyond, and it cuts through the curve there. A second, steeper straight line runs along the curve at the dot, touching it without cutting.")
    ax = Axes(f, (86, 40, 500, 262), (0, 320), (0, 12000), grid=(50, 2000), ticks=(50, 2000), xname="", yname="", fmt=_thousands)
    ax.label(0, 12000, "dollars an hour", "ink", 13, "start", dx=10, dy=-12)
    ax.label(320, 0, "megawatts", "ink", 13, "end", dy=33)
    ax.plot(_bill, "path", 3, domain=(0, 300))
    ax.seg(0, 0, 310, 32.5 * 310, "compare", 1.8)
    ax.seg(90, 40 * 90 - 1500, 300, 40 * 300 - 1500, "done", 1.8)
    ax.dot(200, 6500, "ink")
    ax.label(200, 6500, "200 MW, 6,500 dollars", "ink", 12.5, "end", dx=-12, dy=-14)
    ax.label(318, 5400, "average so far: slope 32.5", "compare", 12.5, "end", bold=True)
    ax.label(288, 11400, "next megawatt: slope 40", "done", 12.5, "end", bold=True)
    return f


@figure("der-chords")
def _():
    f = Fig(660, 360, "The bill of the power station between 80 and 320 megawatts, with a dot at 200 megawatts. Three thin straight lines pass through that dot and through a second point of the curve: at 300 megawatts with the slope 46, at 250 with the slope 43, and at 100 with the slope 34. A thick straight line through the dot touches the curve there, with the slope 40. The thin lines fan out around the thick one, and the nearer their second point is to the dot, the closer they lie to it.")
    ax = Axes(f, (86, 34, 500, 276), (80, 320), (1500, 12500), grid=(40, 2000), ticks=(40, 2000), xname="", yname="", fmt=_thousands)
    ax.label(80, 12500, "dollars an hour", "ink", 13, "start", dx=10, dy=-10)
    ax.label(320, 1500, "megawatts", "ink", 13, "end", dy=33)
    ax.plot(_bill, "path", 3)
    for other, colour in ((300, "warn"), (250, "compare"), (100, "new")):
        m = (_bill(other) - 6500) / (other - 200)
        ax.plot(lambda p, m=m: 6500 + m * (p - 200), colour, 1.3, domain=(90, 316))
        ax.dot(other, _bill(other), colour)
    ax.plot(lambda p: 6500 + 40 * (p - 200), "done", 2.6, domain=(90, 316))
    ax.dot(200, 6500, "ink")
    ax.label(300, _bill(300), "to 300: slope 46", "warn", 12.5, "end", dx=-12, dy=-8)
    ax.label(250, _bill(250), "to 250: slope 43", "compare", 12.5, "end", dx=-12, dy=-10)
    ax.label(92, 5900, "to 100: slope 34", "new", 12.5, "start")
    ax.label(200, 6500, "limit: slope 40", "done", 13, "start", dx=14, dy=16, bold=True)
    return f


@figure("der-zoom")
def _():
    f = Fig(660, 290, "Three square windows side by side, each showing the bill of the power station around 200 megawatts together with its tangent line. The first window runs from 100 to 300 megawatts, and the curve visibly bends away from the line at both ends. The second runs from 190 to 210 megawatts, and the curve leaves the line by a hair. The third runs from 199 to 201 megawatts, and curve and line are one stroke.")
    for i, hw in enumerate((100, 10, 1)):
        x0, y0, w, h = 38 + i * 208, 30, 184, 184
        lo, hi = 6500 - 52 * hw, 6500 + 52 * hw
        X = lambda p, x0=x0, w=w, hw=hw: x0 + (p - 200 + hw) / (2 * hw) * w  # noqa: E731
        Y = lambda c, y0=y0, h=h, lo=lo, hi=hi: y0 + h - (c - lo) / (hi - lo) * h  # noqa: E731
        f.rect(x0, y0, w, h, "muted", None, 1.2)
        f.line(X(200 - hw), Y(6500 - 40 * hw), X(200 + hw), Y(6500 + 40 * hw), "done", 1.6)
        f.poly([(X(200 - hw + 2 * hw * k / 80), Y(_bill(200 - hw + 2 * hw * k / 80))) for k in range(81)], "path", None, 2.6)
        f.dot(X(200), Y(6500), "ink", 4)
        f.text(x0, y0 + h + 14, show(200 - hw), "muted", 11)
        f.text(x0 + w / 2, y0 + h + 14, "200", "muted", 11)
        f.text(x0 + w, y0 + h + 14, show(200 + hw), "muted", 11)
        f.text(x0 + w / 2, y0 + h + 38, ("200 megawatts wide", "20 megawatts wide", "2 megawatts wide")[i], "ink", 12.5)
        if i < 2:
            f.line(x0 + w + 5, y0 + h / 2, x0 + w + 19, y0 + h / 2, "muted", 1.2, arrow=True)
    return f


@figure("der-square")
def _():
    f = Fig(520, 300, "A large square with the side a. Along its right edge stands a narrow strip, a high and h wide, and along its top edge lies a second narrow strip, a long and h high. In the top right corner, where the two strips meet, sits a small square with the side h. Together the four pieces form a square with the side a plus h.")
    x0, y0, a, h = 150, 78, 180, 34
    f.rect(x0, y0, a, a, "path", "path", 1.8)
    f.rect(x0 + a, y0, h, a, "compare", "compare", 1.8)
    f.rect(x0, y0 - h, a, h, "compare", "compare", 1.8)
    f.rect(x0 + a, y0 - h, h, h, "warn", "warn", 1.8)
    f.text(x0 + a / 2, y0 + a / 2, "*a*²", "path", 18)
    f.text(x0 + a / 2, y0 - h / 2, "*a* · *h*", "compare", 14)
    f.text(x0 + a + h + 12, y0 + a / 2, "*a* · *h*", "compare", 14, "start")
    f.text(x0 + a + h + 12, y0 - h / 2, "*h*²", "warn", 14, "start")
    f.brace(x0, x0 + a, y0 + a + 8, "*a*")
    f.brace(x0 + a, x0 + a + h, y0 + a + 8, "*h*")
    f.text(x0 - 16, y0 + a / 2, "*a*", "ink", 13, "end")
    f.text(x0 - 16, y0 - h / 2, "*h*", "ink", 13, "end")
    return f


def _bill_burner(p):
    """Station A with the extra burner above 250 megawatts."""
    return _bill(p) + (12 * (p - 250) if p > 250 else 0)


@figure("der-corner")
def _():
    f = Fig(660, 340, "The bill of the power station between 230 and 270 megawatts. The curve rises without a gap. At 250 megawatts, marked by a dot, it turns sharply upwards and goes on more steeply. A dashed straight line continues the direction that the curve had on the left, with the slope 46, and runs below the curve on the right. A second dashed line continues the direction on the right backwards, with the slope 58, and runs below the curve on the left.")
    ax = Axes(f, (86, 34, 500, 256), (230, 270), (7600, 9900), grid=(5, 500), ticks=(5, 500), xname="", yname="", fmt=_thousands)
    ax.label(230, 9900, "dollars an hour", "ink", 13, "start", dx=10, dy=-10)
    ax.label(270, 7600, "megawatts", "ink", 13, "end", dy=33)
    ax.seg(250, 8650, 269, 8650 + 46 * 19, "compare", 1.5, dash=True)
    ax.seg(250, 8650, 233, 8650 - 58 * 17, "warn", 1.5, dash=True)
    ax.plot(_bill_burner, "path", 3, domain=(231, 269))
    ax.dot(250, 8650, "ink")
    ax.label(250, 8650, "250 MW: the extra burner starts", "ink", 12.5, "start", dx=12, dy=14)
    ax.label(231.5, 8700, "from the left: slope 46", "compare", 12.5, "start", bold=True)
    ax.label(262, _bill_burner(262), "to the right: slope 58", "warn", 12.5, "end", dx=-14, dy=-14, bold=True)
    return f


def _charge(t):
    return 100 - 2000 / (t + 25)


@figure("der-table")
def _():
    f = Fig(660, 350, "The charge of a car battery in per cent against the minutes of charging, as five dots at 0, 5, 10, 15 and 20 minutes, with a thin curve through them that rises and flattens. Four straight lines are drawn at the dot for 10 minutes. The tangent line there is thick. The line through the dots at 5 and 15 minutes runs almost parallel to it, a little above. The line from the dot at 5 to the dot at 10 is clearly steeper, and the line from 10 to 15 is clearly flatter.")
    ax = Axes(f, (72, 34, 500, 266), (0, 21), (15, 62), grid=(5, 10), ticks=(5, 10), xname="", yname="")
    ax.label(0, 62, "charge in per cent", "ink", 13, "start", dx=10, dy=-10)
    ax.label(21, 15, "minutes", "ink", 13, "end", dy=33)
    ax.plot(_charge, "muted", 1.4, domain=(0, 20))
    slope = 2000 / 35**2
    ax.plot(lambda t: _charge(10) + slope * (t - 10), "done", 2.6, domain=(2.5, 18.5))
    back = (_charge(10) - _charge(5)) / 5
    fwd = (_charge(15) - _charge(10)) / 5
    ax.plot(lambda t: _charge(10) + back * (t - 10), "warn", 1.5, domain=(2.5, 10))
    ax.plot(lambda t: _charge(10) + fwd * (t - 10), "compare", 1.5, domain=(10, 18.5))
    ax.seg(5, _charge(5), 15, _charge(15), "new", 1.8, dash=True)
    for t in (0, 5, 10, 15, 20):
        ax.dot(t, _charge(t), "ink")
    ax.label(3.2, 27.5, "backward: 1.91", "warn", 12.5, "start", dx=6, dy=10, bold=True)
    ax.label(15.6, 46.5, "forward: 1.43", "compare", 12.5, "start", bold=True)
    ax.label(5, 46, "symmetric, 5 to 15: 1.67", "new", 12.5, "start", dx=-6, dy=-10, bold=True)
    ax.label(18.5, _charge(10) + slope * 8.5, "tangent: 1.63", "done", 12.5, "end", dx=0, dy=-12, bold=True)
    return f


def _trip(v):
    """Minutes for 90 kilometres at v kilometres an hour."""
    return 5400 / v


@figure("der-time")
def _():
    f = Fig(660, 350, "The time for 90 kilometres in minutes against the speed, from 60 to 150 kilometres an hour. The curve falls from 90 minutes at 60 kilometres an hour to 36 minutes at 150, steeply at first and then more and more gently. Two dots mark 90 kilometres an hour with 60 minutes and 130 kilometres an hour with 41.5 minutes. A tangent line is drawn at each dot. The one at 90 is about twice as steep as the one at 130, and both lines stay below the curve.")
    ax = Axes(f, (72, 34, 500, 266), (60, 152), (25, 95), grid=(10, 10), ticks=(10, 10), xname="", yname="")
    ax.label(60, 95, "minutes for 90 km", "ink", 13, "start", dx=10, dy=-10)
    ax.label(152, 25, "kilometres an hour", "ink", 13, "end", dy=33)
    ax.plot(_trip, "path", 3, domain=(60, 150))
    for v, colour in ((90, "done"), (130, "compare")):
        m = -5400 / v**2
        ax.plot(lambda s, v=v, m=m: _trip(v) + m * (s - v), colour, 1.8, domain=(v - 26, v + 20))
        ax.dot(v, _trip(v), colour)
    ax.label(90, 60, "at 90: 40 seconds for each km/h", "done", 12.5, "start", dx=12, dy=-12, bold=True)
    ax.label(132, 34.5, "at 130: 19 seconds for each km/h", "compare", 12.5, "end", bold=True)
    return f


@figure("der-glucose")
def _():
    f = Fig(660, 350, "Six readings of a glucose level, five minutes apart, from 25 minutes ago to now: 160, 158, 152, 143, 132 and 119. Each is a dot with a vertical bar that reaches 4 up and 4 down. The dots fall, slowly at first and then faster. Three straight lines end at the newest dot: one from the reading 5 minutes ago, one from 15 minutes ago and one from 25 minutes ago. The shortest is the steepest and the longest the flattest. A dashed level line marks the alarm at 70.")
    # The time is shifted by 30 minutes, so that the vertical axis stands at the left edge.
    ax = Axes(f, (72, 34, 500, 266), (0, 32.5), (60, 172), grid=(5, 20), ticks=(5, 20), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (), (60, 80, 100, 120, 140, 160))
    for s in range(5, 31, 5):
        f.text(ax.X(s), ax.y + ax.h + 14, show(s - 30), "muted", 11)
    ax.label(0, 172, "milligrams per decilitre", "ink", 13, "start", dx=10, dy=-10)
    ax.label(32.5, 60, "minutes (0 is now)", "ink", 13, "end", dy=33)
    data = ((5, 160), (10, 158), (15, 152), (20, 143), (25, 132), (30, 119))
    ax.seg(0, 70, 32.5, 70, "warn", 1.4, dash=True)
    ax.label(1, 70, "alarm at 70", "warn", 12.5, "start", dy=-11)
    for (t, g), colour, width in (((5, 160), "compare", 1.6), ((15, 152), "done", 2.4), ((25, 132), "new", 1.6)):
        ax.seg(t, g, 30, 119, colour, width)
    for t, g in data:
        ax.seg(t, g - 4, t, g + 4, "ink", 1.2)
        ax.seg(t - 0.35, g - 4, t + 0.35, g - 4, "ink", 1.2)
        ax.seg(t - 0.35, g + 4, t + 0.35, g + 4, "ink", 1.2)
        ax.dot(t, g, "ink")
    ax.label(4, 128, "25 minutes: −1.64, doubt 0.32", "compare", 12.5, "start", bold=True)
    ax.label(9, 114, "15 minutes: −2.20, doubt 0.53", "done", 12.5, "start", bold=True)
    ax.label(14, 100, "5 minutes: −2.60, doubt 1.60", "new", 12.5, "start", bold=True)
    return f


@figure("der-curling")
def _():
    f = Fig(660, 340, "The distance of a curling stone from its resting place in metres, against the time in seconds. The curve starts near 29 metres at time 0 and falls, steeply at first and then more and more gently, until it reaches 0 at 24 seconds. A dot marks the point at 4 seconds and 20 metres. A straight line touches the curve at that dot. It passes through the point 0 seconds, 28 metres and through the point 14 seconds, 0 metres, both marked with open circles.")
    ax = Axes(f, (72, 34, 500, 256), (0, 26), (0, 32), grid=(2, 4), ticks=(2, 4), xname="", yname="")
    ax.label(0, 32, "*D* in metres", "ink", 13, "start", dx=10, dy=-10)
    ax.label(26, 0, "*t* in seconds", "ink", 13, "end", dy=33)
    ax.plot(lambda t: 0.05 * (24 - t) ** 2, "path", 3, domain=(0, 24))
    ax.seg(0, 28, 14, 0, "done", 1.8)
    ax.dot(0, 28, "done", "(0, 28)", 10, 2, hollow=True)
    ax.dot(14, 0, "done", "(14, 0)", 8, -14, hollow=True)
    ax.dot(4, 20, "ink", "*t* = 4", 10, -8)
    return f


@figure("der-tree")
def _():
    f = Fig(560, 400, "A road drawn as the parabola y equals x squared, opening upwards. A tree stands at the point 2, 3, to the right of the curve and below it, outside the bend. Two straight lines pass through that tree and touch the road: one at the point 1, 1 and one at the point 3, 9. A second tree stands at the point 1, 2, above the curve, inside the bend. No line is drawn to it.")
    ax = Axes(f, (60, 30, 420, 320), (-2.5, 4.5), (-1.5, 10.5), grid=1, ticks=1, xname="*x*", yname="*y*")
    ax.plot(lambda x: x * x, "path", 3)
    ax.plot(lambda x: 2 * x - 1, "done", 1.6, domain=(-0.2, 4.3))
    ax.plot(lambda x: 6 * x - 9, "compare", 1.6, domain=(1.75, 3.2))
    ax.dot(1, 1, "done", "grip lost at (1, 1)", 14, 14, "start", 12.5)
    ax.dot(3, 9, "compare", "grip lost at (3, 9)", -12, -4, "end", 12.5)
    ax.dot(2, 3, "warn", "tree at (2, 3)", 12, 6, "start", 12.5)
    ax.dot(1, 2, "ink", "tree at (1, 2)", -14, -24, "middle", 12.5)
    return f


@figure("der-ray")
def _():
    f = Fig(660, 350, "The bill of the power station from 0 to 300 megawatts, with two straight lines from the origin. The steeper one, with the slope 34.6, cuts the curve twice: at 60 and at 250 megawatts. The flatter one, with the slope 30.7, touches the curve at one point, at 122.5 megawatts, and lies below the curve everywhere else.")
    ax = Axes(f, (86, 40, 500, 262), (0, 320), (0, 12000), grid=(50, 2000), ticks=(50, 2000), xname="", yname="", fmt=_thousands)
    ax.label(0, 12000, "dollars an hour", "ink", 13, "start", dx=10, dy=-12)
    ax.label(320, 0, "megawatts", "ink", 13, "end", dy=33)
    ax.plot(_bill, "path", 3, domain=(0, 300))
    best = math.sqrt(15000)
    ax.seg(0, 0, 312, 34.6 * 312, "compare", 1.6)
    ax.seg(0, 0, 312, _bill(best) / best * 312, "done", 2.2)
    ax.dot(60, _bill(60), "compare")
    ax.dot(250, _bill(250), "compare")
    ax.dot(best, _bill(best), "done")
    ax.label(250, _bill(250), "average 34.6 at 60 and at 250", "compare", 12.5, "end", dx=-12, dy=-12, bold=True)
    ax.label(best, _bill(best), "lowest average, 30.7: the line touches", "done", 12.5, "start", dx=14, dy=16, bold=True)
    return f


def _thrice(x):
    for _ in range(3):
        x = 4 * x * (1 - x)
    return x


@figure("der-vee")
def _():
    f = Fig(660, 370, "The error of two estimates of a derivative against the step, on logarithmic scales. The steps run from ten to the power minus 17 on the left to one tenth on the right, and the errors from ten to the power minus 11 up to 10. Read from the right, the line for the forward quotient falls straight until the step is about ten to the power minus 8, where the error is about ten to the power minus 7. Then it turns and climbs in a ragged line up to an error of 9. The line for the symmetric quotient falls twice as steeply, reaches a lower floor near ten to the power minus 10 at a step of about ten to the power minus 6, and then climbs in the same ragged way.")
    # Both logarithms are shifted (by 17 and by 11), so that the axes stand at the left and the lower edge.
    ax = Axes(f, (80, 34, 500, 280), (0, 16.6), (0, 12.6), grid=(2, 2), ticks=(2, 2), xname="", yname="", tick_labels=False)
    sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
    power = lambda k: "1" if k == 0 else "10" + str(k).translate(sup)  # noqa: E731
    for k in range(-17, 0, 2):
        f.text(ax.X(k + 17), ax.y + ax.h + 14, power(k), "muted", 11)
    for k in range(-11, 2, 2):
        f.text(ax.x - 8, ax.Y(k + 11), power(k), "muted", 11, "end")
    ax.label(0, 12.6, "error", "ink", 13, "start", dx=10, dy=-10)
    ax.label(16.6, 0, "step *h*", "ink", 13, "end", dy=33)
    true = 9.0660864
    a = 0.2
    for kind, colour in (("forward", "warn"), ("symmetric", "done")):
        pts = []
        # Steps are read from decimal text, so that every machine uses the same numbers.
        steps = [float(f"{m}e-{k + (m != '1')}") for k in range(1, 18) for m in ("1", "5.6", "3.2", "1.8")][:-3]
        for h in steps:
            est = (_thrice(a + h) - _thrice(a)) / h if kind == "forward" else (_thrice(a + h) - _thrice(a - h)) / (2 * h)
            err = abs(est - true)
            if err > 0:
                pts.append((math.log10(h) + 17, max(math.log10(err) + 11, 0)))
        f.poly([(ax.X(px), ax.Y(py)) for px, py in pts], colour, None, 1.8)
        for px, py in pts[::4]:
            f.dot(ax.X(px), ax.Y(py), colour, 2.8)
    ax.label(13.6, 9.0, "forward quotient", "warn", 12.5, "end", dx=-10, dy=-12, bold=True)
    ax.label(12.2, 3.2, "symmetric quotient", "done", 12.5, "start", dx=14, dy=10, bold=True)
    ax.label(3.5, 1.2, "round-off wins", "muted", 12.5)
    ax.label(13.3, 1.2, "the step is too large", "muted", 12.5)
    return f


# -- 9.2 the derivative as a function ------------------------------------------


def _panel(f, box, xr, yr, grid, xs=(), ys=(), fmt=show):
    """A box with a grid and axes, labelled along its lower and left edge. fmt is for the left edge."""
    ax = Axes(f, box, xr, yr, grid=grid, ticks=grid, xname="", yname="", tick_labels=False)
    _edge_labels(ax, xs, (), show)
    _edge_labels(ax, (), ys, fmt)
    return ax


def _steps(ax, pieces, colour, width=2.5):
    """Level pieces (from, to, value) of a function that jumps, with an open circle at every jump."""
    for a, b, v in pieces:
        ax.seg(a, v, b, v, colour, width)
    for (_, b, v), (a, _, w) in zip(pieces, pieces[1:]):
        if v != w:
            ax.dot(b, v, colour, hollow=True)
            ax.dot(a, w, colour, hollow=True)


_TOWER = ((0, 4.00), (5, 3.80), (7, 3.00), (8, 3.20), (11, 4.40), (16, 3.40), (17, 3.00), (19, 3.40), (21, 3.40), (24, 4.30))


def _tower_slopes():
    return [(a[0], b[0], round((b[1] - a[1]) / (b[0] - a[0]), 2)) for a, b in zip(_TOWER, _TOWER[1:])]


def _one(v):
    return f"{v:.1f}".replace("-", "−")


@figure("fun-tower")
def _():
    f = Fig(660, 480, "Two panels over the hours 0 to 24. Upper panel: the water level in a tank in metres, a line of nine straight stretches. It starts at 4.00, sinks slowly to 3.80 at hour 5, drops to 3.00 at hour 7, rises to 3.20 at hour 8 and to 4.40 at hour 11, falls to 3.40 at hour 16 and to 3.00 at hour 17, rises to 3.40 at hour 19, stays level until hour 21 and rises to 4.30 at hour 24. Dashed lines mark 3.00, where the pump switches on, and 4.40, where it switches off. Lower panel: the slope of that line in metres an hour, a level piece for each stretch: −0.04, −0.40, 0.20, 0.40, −0.20, −0.40, 0.20, 0 and 0.30, with open circles at the ends of the pieces where the value jumps.")
    hours = tuple(range(0, 25, 2))
    up = _panel(f, (72, 40, 520, 180), (0, 24.6), (2.8, 4.6), (1, 0.2), hours, (3.0, 3.4, 3.8, 4.2, 4.6), _one)
    up.label(0, 4.6, "level in metres", "ink", 13, "start", dx=10, dy=-14)
    for v, s in ((3.0, "pump switches on at 3.00"), (4.4, "pump switches off at 4.40")):
        up.seg(0, v, 24.6, v, "warn", 1.3, dash=True)
    up.label(11.6, 4.4, "pump switches off at 4.40", "warn", 12, "start", dy=-9)
    up.label(8.6, 3.0, "pump switches on at 3.00", "warn", 12, "start", dy=-9)
    f.poly([(up.X(t), up.Y(h)) for t, h in _TOWER], "path", None, 3)
    for t, h in _TOWER:
        up.dot(t, h, "path")
    lo = _panel(f, (72, 280, 520, 160), (0, 24.6), (-0.5, 0.5), (1, 0.1), hours, (-0.4, -0.2, 0.2, 0.4), _one)
    lo.label(0, 0.5, "slope in metres an hour", "ink", 13, "start", dx=10, dy=-14)
    lo.label(24.6, -0.5, "hours", "ink", 13, "end", dy=33)
    _steps(lo, _tower_slopes(), "done", 3)
    return f


@figure("fun-pair")
def _():
    f = Fig(660, 480, "Two panels with the same horizontal axis, from −2.4 to 2.4. Upper panel: the graph of x cubed minus 3x. It rises to a hilltop at x = −1 with the height 2, falls through the origin to a valley at x = 1 with the height −2, and rises again. Lower panel: the graph of 3x squared minus 3, a parabola that opens upwards. It is above the axis left of −1, crosses the axis at −1, has its lowest point −3 at x = 0, crosses the axis again at 1 and is above it to the right. Dashed vertical lines join the hilltop and the valley above to the two crossings below.")
    xs = (-2, -1, 1, 2)
    up = _panel(f, (72, 34, 520, 190), (-2.4, 2.4), (-4.4, 4.4), (1, 1), (), (-4, -2, 2, 4))
    lo = _panel(f, (72, 262, 520, 180), (-2.4, 2.4), (-4, 12), (1, 2), xs, (-4, 4, 8, 12))
    for x in (-1, 1):
        f.line(up.X(x), up.y, up.X(x), lo.y + lo.h, "muted", 1.3, True)
    up.plot(lambda x: x**3 - 3 * x, "path", 3, domain=(-2.25, 2.25))
    lo.plot(lambda x: 3 * x * x - 3, "done", 3, domain=(-2.23, 2.23))
    up.dot(-1, 2, "path")
    up.dot(1, -2, "path")
    up.dot(0, 0, "path")
    up.label(-1, 2, "hilltop", "ink", 12.5, "middle", dy=-13)
    up.label(1, -2, "valley", "ink", 12.5, "middle", dy=19)
    up.label(0, 0, "steepest fall", "ink", 12.5, "start", dx=12, dy=-4)
    up.label(-2.4, 4.4, "*f*(*x*) = *x*³ − 3*x*", "path", 13, "start", dx=10, dy=-10, bold=True)
    lo.dot(-1, 0, "done")
    lo.dot(1, 0, "done")
    lo.dot(0, -3, "done")
    lo.label(0, -3, "lowest: −3", "ink", 12.5, "start", dx=10, dy=-12)
    lo.label(-1, 0, "zero", "ink", 12.5, "end", dx=-10, dy=17)
    lo.label(1, 0, "zero", "ink", 12.5, "start", dx=10, dy=17)
    lo.label(-2.4, 12, "*f*′(*x*) = 3*x*² − 3", "done", 13, "start", dx=10, dy=-10, bold=True)
    return f


def _ease(u):
    return 3 * u * u - 2 * u**3


def _metro(t):
    """The speed of the train in metres a second, t seconds after the start."""
    if t <= 25:
        return 20 * _ease(t / 25)
    return 20.0 if t <= 55 else 20 * _ease((80 - t) / 25)


def _metro_acc(t):
    if t <= 25:
        return 4.8 * (t / 25) * (1 - t / 25)
    return 0.0 if t <= 55 else -4.8 * ((80 - t) / 25) * (1 - (80 - t) / 25)


@figure("fun-metro")
def _():
    f = Fig(660, 480, "Two panels over 0 to 80 seconds. Upper panel: the speed of a train in metres a second. It starts at 0, rises in an S-shaped curve to 20 at 25 seconds, stays at 20 until 55 seconds, and comes down in a mirrored S-shaped curve to 0 at 80 seconds. A short tangent line at 12.5 seconds carries a triangle 10 seconds across and 12 metres a second up. A second tangent line at 67.5 seconds carries a triangle 10 seconds across and 12 metres a second down. Lower panel: the slope of the speed curve. It rises from 0 to a top of 1.2 at 12.5 seconds, returns to 0 at 25 seconds, stays at 0 until 55 seconds, sinks to −1.2 at 67.5 seconds and returns to 0 at 80 seconds. Dots mark 0.77 at 5 seconds, 1.2 at 12.5 seconds and −1.2 at 67.5 seconds.")
    secs = tuple(range(0, 81, 10))
    up = _panel(f, (72, 40, 520, 180), (0, 84), (0, 24), (10, 4), secs, (4, 8, 12, 16, 20, 24))
    up.label(0, 24, "speed in metres a second", "ink", 13, "start", dx=10, dy=-14)
    up.plot(_metro, "path", 3, domain=(0, 80))
    for t, m, colour in ((12.5, 1.2, "done"), (67.5, -1.2, "compare")):
        up.seg(t - 6.5, 10 - 6.5 * m, t + 6.5, 10 + 6.5 * m, colour, 2)
        up.seg(t - 5, 10 - 5 * m, t + 5, 10 - 5 * m, colour, 1.3)
        up.seg(t + 5, 10 - 5 * m, t + 5, 10 + 5 * m, colour, 1.3)
        up.dot(t, 10, colour)
    up.label(12.5, 4, "10 s", "done", 12, "middle", dy=15)
    up.label(17.5, 10, "12 m/s up", "done", 12, "start", dx=7, dy=4)
    up.label(67.5, 16, "10 s", "compare", 12, "middle", dy=-9)
    up.label(72.5, 10, "12 m/s down", "compare", 12, "start", dx=7, dy=4)
    lo = _panel(f, (72, 280, 520, 160), (0, 84), (-1.6, 1.6), (10, 0.4), secs, (-1.6, -0.8, 0.8, 1.6))
    lo.label(0, 1.6, "slope: metres a second, per second", "ink", 13, "start", dx=10, dy=-14)
    lo.label(84, -1.6, "seconds", "ink", 13, "end", dy=33)
    lo.plot(_metro_acc, "done", 3, domain=(0, 80))
    lo.dot(5, _metro_acc(5), "done")
    lo.dot(12.5, 1.2, "done")
    lo.dot(67.5, -1.2, "done")
    lo.label(12.5, 1.2, "1.2", "ink", 12, "start", dx=9, dy=-6)
    lo.label(5, 0.77, "0.77", "ink", 12, "start", dx=9, dy=13)
    lo.label(67.5, -1.2, "−1.2", "ink", 12, "start", dx=9, dy=12)
    return f


def _bend_curve(x):
    return 3.2 * _ease(x / 4)


@figure("fun-stretch")
def _():
    f = Fig(660, 330, "Two panels, each from 0 to 4 across and 0 to 4.4 up. Left: an S-shaped curve that rises from 0 at x = 0 to 3.2 at x = 4, and a copy of it moved up by 1. Short tangent lines at x = 2 on both curves are parallel, each with the slope 1.2. Right: the same S-shaped curve, and a copy pressed to half its width, which rises from 0 to 3.2 between x = 0 and x = 2. Each curve has a dot at the height 1.6, the wide one at x = 2 and the narrow one at x = 1. The tangent line at the dot of the wide curve has the slope 1.2, and the one at the dot of the narrow curve has the slope 2.4.")
    ticks = (0, 1, 2, 3, 4)
    left = _panel(f, (56, 40, 250, 250), (0, 4.4), (0, 4.4), (1, 1), ticks, (1, 2, 3, 4))
    right = _panel(f, (366, 40, 250, 250), (0, 4.4), (0, 4.4), (1, 1), ticks, (1, 2, 3, 4))
    left.plot(_bend_curve, "path", 3, domain=(0, 4))
    left.plot(lambda x: _bend_curve(x) + 1, "compare", 2.4, domain=(0, 4))
    for y, colour in ((1.6, "path"), (2.6, "compare")):
        left.seg(1.2, y - 0.96, 2.8, y + 0.96, "ink", 1.5)
        left.dot(2, y, colour)
    left.label(4, 3.2, "*f*(*x*)", "path", 13, "end", dx=-4, dy=18, bold=True)
    left.label(3.5, 4.2, "*f*(*x*) + 1", "compare", 13, "end", dx=-22, dy=6, bold=True)
    left.label(2.9, 1.55, "both slopes 1.2", "ink", 12.5, "start", dy=14)
    right.plot(_bend_curve, "path", 3, domain=(0, 4))
    right.plot(lambda x: _bend_curve(2 * x), "compare", 2.4, domain=(0, 2))
    right.seg(1.2, 1.6 - 0.96, 2.8, 1.6 + 0.96, "ink", 1.5)
    right.seg(0.55, 1.6 - 1.08, 1.45, 1.6 + 1.08, "ink", 1.5)
    right.dot(2, 1.6, "path")
    right.dot(1, 1.6, "compare")
    right.label(4, 3.2, "*f*(*x*)", "path", 13, "end", dx=-4, dy=18, bold=True)
    right.label(2, 3.2, "*f*(2*x*)", "compare", 13, "middle", dy=-12, bold=True)
    right.label(2.9, 1.55, "slope 1.2", "ink", 12.5, "start", dy=14)
    right.label(0.5, 2.75, "slope 2.4", "ink", 12.5, "start", dx=-22, dy=0)
    return f


@figure("fun-gaps")
def _():
    f = Fig(660, 410, "Three columns, each with a function above and its derivative below. First column, a corner: the function falls in a straight line to the point at x = 1 and rises from there in a less steep straight line. Its derivative is −0.8 left of 1 and 0.4 right of 1, with open circles at both ends of the jump. Second column, a vertical start: the square root of x begins at the origin, vertically, and flattens. Its derivative comes down from beyond the top of the panel near 0 and sinks towards the axis. Third column, a jump: the function is a rising straight line that ends in an open circle at x = 1 and continues from a filled dot higher up with the same slope. Its derivative is the same level line on both sides, with an open circle at x = 1.")
    xs = (-1, 1, 2, 3)

    def corner(x):
        return 0.6 + (0.8 * (1 - x) if x < 1 else 0.4 * (x - 1))

    def step(x):
        return 0.5 + 0.3 * (x + 1) + (0.6 if x >= 1 else 0)

    for k, title in enumerate(("a corner", "a vertical start", "a jump")):
        x0 = 52 + 204 * k
        up = _panel(f, (x0, 52, 170, 130), (-1, 3), (0, 2.6), (1, 1), (), (1, 2))
        lo = _panel(f, (x0, 232, 170, 130), (-1, 3), (-1.2, 1.2) if k != 1 else (0, 2.4), (1, 1) if k != 1 else (1, 1), xs, (-1, 1) if k != 1 else (1, 2))
        f.text(x0 + 85, 26, title, "ink", 13.5, "middle", True)
        if k == 0:
            up.plot(corner, "path", 3)
            up.dot(1, 0.6, "path")
            _steps(lo, ((-1, 1, -0.8), (1, 3, 0.4)), "done", 3)
        elif k == 1:
            up.plot(lambda x: math.sqrt(x), "path", 3, domain=(0, 3))
            lo.plot(lambda x: 0.5 / math.sqrt(x), "done", 3, domain=(0.02, 3))
        else:
            up.plot(step, "path", 3, domain=(-1, 0.999))
            up.plot(step, "path", 3, domain=(1, 3))
            up.dot(1, 1.1, "path", hollow=True)
            up.dot(1, 1.7, "path")
            lo.seg(-1, 0.3, 3, 0.3, "done", 3)
            lo.dot(1, 0.3, "done", hollow=True)
    f.text(20, 117, "*f*", "path", 15, "middle", True)
    f.text(20, 297, "*f*′", "done", 15, "middle", True)
    return f


@figure("fun-forget")
def _():
    f = Fig(660, 340, "Three copies of the water level record over 24 hours, one above the other. The middle one, drawn thick, starts at 4.00 metres. The upper one starts at 4.50 and the lower one at 3.50. All three have the same corners at the same hours and the same slopes on every stretch. Two short vertical bars, at hour 14 and at hour 20, measure the distance between neighbouring curves: 0.5 metres each. A dot marks the one known value, 4.00 at hour 0.")
    ax = _panel(f, (72, 34, 520, 260), (0, 24.6), (2.2, 5.0), (2, 0.4), tuple(range(0, 25, 2)), (2.2, 2.6, 3.0, 3.4, 3.8, 4.2, 4.6, 5.0), _one)
    ax.label(0, 5.0, "level in metres", "ink", 13, "start", dx=10, dy=-12)
    ax.label(24.6, 2.2, "hours", "ink", 13, "end", dy=33)
    for shift, colour, width in ((0.5, "compare", 1.8), (-0.5, "new", 1.8), (0, "path", 3)):
        f.poly([(ax.X(t), ax.Y(h + shift)) for t, h in _TOWER], colour, None, width)
    ax.seg(14, 3.8, 14, 4.3, "ink", 1.4)
    ax.label(14, 4.05, "0.5", "ink", 12.5, "start", dx=6, dy=4)
    ax.seg(20, 2.9, 20, 3.4, "ink", 1.4)
    ax.label(20, 3.15, "0.5", "ink", 12.5, "start", dx=6, dy=4)
    ax.dot(0, 4.0, "ink")
    ax.label(0, 4.0, "known: 4.00 at midnight", "ink", 12.5, "start", dx=10, dy=-10)
    ax.label(2.2, 4.42, "start 4.50", "compare", 12.5, "start", dy=-9, bold=True)
    ax.label(2.2, 3.42, "start 3.50", "new", 12.5, "start", dy=18, bold=True)
    return f


def _drug(t):
    return 20 * t / (t * t + 4)


def _drug_rate(t):
    return 20 * (4 - t * t) / (t * t + 4) ** 2


@figure("fun-drug")
def _():
    f = Fig(660, 480, "Two panels over 0 to 8 hours. Upper panel: the level of a drug in milligrams per litre. It rises from 0 to a peak of 5 at 2 hours and falls slowly, to 2.35 at 8 hours. A dashed level line at 3 crosses the curve at 40 minutes and at 6 hours. Lower panel: the derivative of the level. It starts at 5, falls through 2.4 at 1 hour, crosses the axis at 2 hours, reaches its lowest value, −0.625, near 3.5 hours, and climbs back towards the axis from below. A dashed vertical line joins the peak above to the crossing below.")
    hrs = tuple(range(0, 9))
    up = _panel(f, (72, 40, 520, 180), (0, 8.4), (0, 6), (1, 1), hrs, (1, 2, 3, 4, 5, 6))
    lo = _panel(f, (72, 280, 520, 160), (0, 8.4), (-2, 5.5), (1, 1), hrs, (-2, -1, 1, 2, 3, 4, 5))
    f.line(up.X(2), up.y, up.X(2), lo.y + lo.h, "muted", 1.3, True)
    up.label(0, 6, "level in milligrams per litre", "ink", 13, "start", dx=10, dy=-14)
    up.seg(0, 3, 8.4, 3, "warn", 1.4, dash=True)
    up.label(8.3, 3, "works above 3", "warn", 12.5, "end", dy=-9)
    up.plot(_drug, "path", 3, domain=(0, 8.2))
    up.dot(2 / 3, 3, "warn")
    up.dot(6, 3, "warn")
    up.dot(2, 5, "path")
    up.label(2, 5, "peak: 5 at 2 hours", "ink", 12.5, "start", dx=10, dy=-8)
    lo.label(0, 5.5, "derivative: milligrams per litre, for each hour", "ink", 13, "start", dx=10, dy=-14)
    lo.label(8.4, -2, "hours", "ink", 13, "end", dy=33)
    lo.plot(_drug_rate, "done", 3, domain=(0, 8.2))
    lo.dot(0, 5, "done")
    lo.dot(2, 0, "done")
    lo.dot(2 * math.sqrt(3), -0.625, "done")
    lo.label(2, 0, "zero at the peak", "ink", 12.5, "start", dx=9, dy=-10)
    lo.label(2 * math.sqrt(3), -0.625, "lowest: −0.625", "ink", 12.5, "middle", dy=18)
    return f


def _climb(x):
    return 400 + 9 * x * x - 0.3 * x**3


@figure("fun-stage")
def _():
    f = Fig(660, 370, "The height of a road in metres against the distance in kilometres, from 0 to 24. The road starts level at 400 metres, climbs more and more steeply, is steepest near kilometre 10 at 1,000 metres, flattens, reaches the pass at kilometre 20 at 1,600 metres, and descends to about 1,440 metres at kilometre 24. A dot marks kilometre 5 at about 590 metres. A straight line touches the curve there. Under it is a triangle that runs 4 kilometres across, from kilometre 3 to kilometre 7, and 270 metres up.")
    ax = _panel(f, (72, 34, 500, 280), (0, 25), (300, 1700), (5, 100), (0, 5, 10, 15, 20, 25), (400, 600, 800, 1000, 1200, 1400, 1600), _thousands)
    ax.label(0, 1700, "height in metres", "ink", 13, "start", dx=10, dy=-12)
    ax.label(25, 300, "kilometres", "ink", 13, "end", dy=33)
    ax.plot(_climb, "path", 3, domain=(0, 24))
    ax.seg(1.5, 587.5 - 3.5 * 67.5, 9.5, 587.5 + 4.5 * 67.5, "done", 2)
    ax.seg(3, 452.5, 7, 452.5, "done", 1.3)
    ax.seg(7, 452.5, 7, 722.5, "done", 1.3)
    ax.dot(5, 587.5, "done")
    ax.label(5, 452.5, "4 km", "done", 12.5, "middle", dy=16)
    ax.label(7, 587.5, "270 m", "done", 12.5, "start", dx=7, dy=4)
    ax.dot(0, 400, "path")
    ax.dot(20, 1600, "path")
    ax.label(20, 1600, "pass: 1,600 m", "ink", 12.5, "middle", dy=-12)
    return f


@figure("fun-stage-grad")
def _():
    f = Fig(660, 340, "The gradient of the road in per cent against the distance in kilometres. It is a parabola that opens downwards: 0 at kilometre 0, 6.75 at kilometre 5, a top of 9 at kilometre 10, 0 again at kilometre 20, and −8.64 at kilometre 24. A dashed level line at 6 per cent runs from kilometre 0 to kilometre 20 and crosses the parabola at kilometres 4.23 and 15.77.")
    ax = _panel(f, (72, 34, 500, 260), (0, 25), (-10, 10), (5, 2), (0, 5, 10, 15, 20, 25), (-10, -8, -6, -4, -2, 2, 4, 6, 8, 10))
    ax.label(0, 10, "gradient in per cent", "ink", 13, "start", dx=10, dy=-12)
    ax.label(25, -10, "kilometres", "ink", 13, "end", dy=33)
    ax.seg(0, 6, 20, 6, "compare", 1.5, dash=True)
    ax.plot(lambda x: 0.09 * x * (20 - x), "done", 3, domain=(0, 24))
    for x in (4.2265, 15.7735):
        ax.dot(x, 6, "compare")
    ax.dot(10, 9, "done")
    ax.dot(5, 6.75, "done")
    ax.dot(20, 0, "done")
    ax.label(10, 9, "steepest: 9 per cent", "ink", 12.5, "middle", dy=-11)
    ax.label(10, 6, "average of the climb: 6", "compare", 12.5, "middle", dy=16)
    ax.label(20, 0, "pass", "ink", 12.5, "start", dx=8, dy=-10)
    ax.label(5, 6.75, "km 5: 6.75", "ink", 12.5, "end", dx=-9, dy=-7)
    return f


@figure("fun-runway")
def _():
    f = Fig(660, 310, "Three small panels over the months 0 to 6, in thousand euros. Left, the cash: 520 at the start, then 400, 290, 190, 100, 20 and −50 at the ends of months 1 to 6. The line falls and crosses zero during the sixth month. Middle, the result of each month: −120, −110, −100, −90, −80 and −70, all below zero, rising. Right, the change of the result from one month to the next: plus 10 every time, a level row of dots above zero.")
    months = (0, 1, 2, 3, 4, 5, 6)
    cash = (520, 400, 290, 190, 100, 20, -50)
    a = _panel(f, (56, 56, 160, 196), (0, 6.6), (-100, 560), (1, 100), months, (-100, 100, 200, 300, 400, 500))
    f.text(136, 30, "cash", "path", 13.5, "middle", True)
    f.poly([(a.X(n), a.Y(k)) for n, k in zip(months, cash)], "path", None, 2.6)
    for n, k in zip(months, cash):
        a.dot(n, k, "path")
    b = _panel(f, (272, 56, 160, 196), (0, 6.6), (-140, 40), (1, 20), months, (-120, -80, -40, 40))
    f.text(352, 30, "result of the month", "done", 13.5, "middle", True)
    f.poly([(b.X(n), b.Y(-130 + 10 * n)) for n in months[1:]], "done", None, 2.6)
    for n in months[1:]:
        b.dot(n, -130 + 10 * n, "done")
    c = _panel(f, (488, 56, 160, 196), (0, 6.6), (-20, 20), (1, 5), months, (-20, -10, 10, 20))
    f.text(568, 30, "change of the result", "compare", 13.5, "middle", True)
    f.poly([(c.X(n), c.Y(10)) for n in months[2:]], "compare", None, 2.6)
    for n in months[2:]:
        c.dot(n, 10, "compare")
    f.text(352, 296, "month (all values in thousand euros)", "ink", 12.5, "middle")
    return f


@figure("fun-match")
def _():
    f = Fig(660, 420, "Eight small panels in two rows of four, each from −2.5 to 2.5 in both directions. Upper row, the functions. A: a parabola that opens upwards with its lowest point at x = 0, two units below the axis. B: a curve that rises to a hilltop at x = −1, falls through the origin to a valley at x = 1 and rises again. C: two straight pieces that meet in a corner at x = 0, one unit below the axis, falling on the left and rising on the right. D: a curve that rises all the way, steepest at the origin, and flattens towards the height −2 on the far left and 2 on the far right. Lower row, the derivatives. 1: a bump that is positive everywhere, highest at x = 0 with the value 2, and close to 0 at both ends. 2: a level piece at −1 left of 0 and a level piece at 1 right of 0, with open circles at 0. 3: a parabola that opens upwards, crossing the axis at −1 and at 1, with its lowest point −1 at x = 0. 4: a straight line through the origin with the slope 1.")
    ticks = (-2, -1, 1, 2)
    top = (
        lambda x: 0.5 * x * x - 2,
        lambda x: x**3 / 3 - x,
        lambda x: abs(x) - 1,
        lambda x: 2 * x / math.sqrt(1 + x * x),
    )
    bottom = (
        lambda x: 2 / (1 + x * x) ** 1.5,
        None,
        lambda x: x * x - 1,
        lambda x: x,
    )
    for k in range(4):
        x0 = 40 + 156 * k
        up = _panel(f, (x0, 46, 134, 134), (-2.5, 2.5), (-2.5, 2.5), (1, 1), (), ticks)
        lo = _panel(f, (x0, 238, 134, 134), (-2.5, 2.5), (-2.5, 2.5), (1, 1), ticks, ticks)
        f.text(x0 + 67, 26, "ABCD"[k], "path", 15, "middle", True)
        f.text(x0 + 67, 220, "1234"[k], "done", 15, "middle", True)
        up.plot(top[k], "path", 2.8)
        if bottom[k]:
            lo.plot(bottom[k], "done", 2.8)
        else:
            _steps(lo, ((-2.5, 0, -1), (0, 2.5, 1)), "done", 2.8)
    return f


@figure("fun-crest")
def _():
    f = Fig(660, 480, "Two panels over the distance from −50 to 350 metres. Upper panel: the height of a road in metres. Two thin straight lines, one rising at 4 per cent from the left and one falling at 2 per cent to the right, meet in a kink at 150 metres at the height 106. A thick curve leaves the rising line at 0 metres at the height 100, bends over, passes its top at 200 metres at the height 104, and joins the falling line at 300 metres at the height 103. Under the kink the curve is at 103.75. Lower panel: the gradient in per cent. For the kink it is a thin level line at 4 that drops at 150 metres to a level line at −2, with open circles at the drop. For the curve it is a thick line: level at 4 up to 0 metres, a straight ramp down to −2 at 300 metres, crossing zero at 200 metres, and level at −2 after that.")
    xs = tuple(range(-50, 351, 50))
    up = _panel(f, (72, 40, 520, 190), (-50, 350), (98, 108), (50, 1), xs, (98, 100, 102, 104, 106, 108))
    up.label(-50, 108, "height in metres", "ink", 13, "start", dx=10, dy=-14)

    def road(x):
        if x < 0:
            return 100 + 0.04 * x
        return 100 + 0.04 * x - 0.0001 * x * x if x <= 300 else 109 - 0.02 * x

    up.seg(0, 100, 150, 106, "compare", 1.6)
    up.seg(150, 106, 300, 103, "compare", 1.6)
    up.plot(road, "path", 3)
    up.dot(150, 106, "compare")
    up.dot(0, 100, "path")
    up.dot(300, 103, "path")
    up.dot(200, 104, "path")
    up.label(150, 106, "kink: 106", "compare", 12.5, "middle", dy=-11, bold=True)
    up.label(200, 104, "top of the road: 104", "ink", 12.5, "start", dx=4, dy=20)
    up.label(0, 100, "curve begins", "ink", 12.5, "start", dx=10, dy=10)
    up.label(300, 103, "curve ends", "ink", 12.5, "start", dx=2, dy=-12)
    lo = _panel(f, (72, 290, 520, 150), (-50, 350), (-3, 5), (50, 1), xs, (-3, -2, -1, 1, 2, 3, 4, 5))
    lo.label(-50, 5, "gradient in per cent", "ink", 13, "start", dx=10, dy=-14)
    lo.label(350, -3, "metres", "ink", 13, "end", dy=33)
    _steps(lo, ((0, 150, 4), (150, 300, -2)), "compare", 1.6)
    lo.plot(lambda x: 4 if x < 0 else (4 - 0.02 * x if x <= 300 else -2), "path", 3)
    lo.dot(200, 0, "path")
    lo.label(200, 0, "level at 200", "ink", 12.5, "start", dx=8, dy=-10)
    lo.label(75, 4, "kink: a step", "compare", 12.5, "middle", dy=-9, bold=True)
    lo.label(10, 1.0, "curve: a ramp", "path", 12.5, "start", dy=4, bold=True)
    return f


def _cam_b(t):
    if t <= 0:
        return 0.0
    if t <= 30:
        return t * t / 225
    return 8 - (60 - t) ** 2 / 225 if t <= 60 else 8.0


@figure("fun-cam")
def _():
    f = Fig(660, 480, "Two panels over the cam angle from −15 to 75 degrees. Upper panel: the lift of a valve in millimetres. Both designs rest at 0 before 0 degrees and at 8 after 60 degrees. Design A joins the two by a straight line, with a corner at each end. Design B joins them by an S-shaped curve made of two parabolas that meet at 30 degrees at the height 4, leaving 0 and arriving at 8 without a corner. Lower panel: the derivative of the lift in millimetres for each degree. Design A is 0 up to 0 degrees, jumps to 0.133, stays there until 60 degrees and jumps back to 0, with open circles at the jumps. Design B rises in a straight line from 0 at 0 degrees to 0.267 at 30 degrees and falls in a straight line to 0 at 60 degrees.")
    xs = tuple(range(-15, 76, 15))
    up = _panel(f, (72, 40, 520, 190), (-15, 75), (0, 9), (15, 1), xs, (2, 4, 6, 8))
    up.label(-15, 9, "lift in millimetres", "ink", 13, "start", dx=10, dy=-14)
    up.plot(lambda t: min(8.0, max(0.0, 2 * t / 15)), "compare", 2.2)
    up.plot(_cam_b, "path", 3)
    up.label(22, 2.93, "design A", "compare", 12.5, "end", dx=-8, dy=-12, bold=True)
    up.label(22, 2.15, "design B", "path", 12.5, "start", dx=12, dy=12, bold=True)
    lo = _panel(f, (72, 290, 520, 150), (-15, 75), (0, 0.32), (15, 0.04), xs, (0.08, 0.16, 0.24, 0.32))
    lo.label(-15, 0.32, "derivative: millimetres for each degree", "ink", 13, "start", dx=10, dy=-14)
    lo.label(75, 0, "degrees", "ink", 13, "end", dy=33)
    lo.plot(lambda t: 0 if t <= 0 or t >= 60 else (2 * t / 225 if t <= 30 else 2 * (60 - t) / 225), "path", 3)
    _steps(lo, ((-15, 0, 0), (0, 60, 2 / 15), (60, 75, 0)), "compare", 2.2)
    lo.dot(30, 4 / 15, "path")
    lo.label(30, 4 / 15, "0.267", "ink", 12.5, "start", dx=10, dy=2)
    lo.label(52, 2 / 15, "0.133", "compare", 12.5, "start", dx=0, dy=-9, bold=True)
    return f


@figure("fun-act")
def _():
    f = Fig(660, 420, "Eight small panels in two rows of four, each over the inputs −4 to 8. Upper row, four functions made of straight pieces. R is 0 for negative inputs and rises with the slope 1 from the origin. L rises with the slope 0.1 for negative inputs and with the slope 1 from the origin on. H is level at −1 up to the input −1, rises with the slope 1 to the height 1 at the input 1, and is level from there. S is 0 for negative inputs, rises with the slope 1 to the height 6 at the input 6, and is level from there. Lower row, their derivatives, all between 0 and 1. For R: 0 left of 0 and 1 right of 0. For L: 0.1 left of 0 and 1 right of 0. For H: 1 between −1 and 1, and 0 outside. For S: 1 between 0 and 6, and 0 outside. Open circles stand at every jump.")
    xs = (-2, 2, 4, 6)
    funcs = (
        lambda x: max(0.0, x),
        lambda x: max(0.1 * x, x),
        lambda x: max(-1.0, min(1.0, x)),
        lambda x: max(0.0, min(6.0, x)),
    )
    slopes = (
        ((-4, 0, 0), (0, 8, 1)),
        ((-4, 0, 0.1), (0, 8, 1)),
        ((-4, -1, 0), (-1, 1, 1), (1, 8, 0)),
        ((-4, 0, 0), (0, 6, 1), (6, 8, 0)),
    )
    for k in range(4):
        x0 = 40 + 156 * k
        up = _panel(f, (x0, 46, 134, 150), (-4, 8), (-2, 7), (2, 1), (), (-2, 2, 4, 6))
        lo = _panel(f, (x0, 262, 134, 110), (-4, 8), (-0.25, 1.25), (2, 0.25), xs, (0.5, 1))
        f.text(x0 + 67, 26, "*" + "RLHS"[k] + "*", "path", 15, "middle", True)
        f.text(x0 + 67, 244, "*" + "RLHS"[k] + "*′", "done", 15, "middle", True)
        up.plot(funcs[k], "path", 2.8)
        _steps(lo, slopes[k], "done", 2.8)
    return f


def _kiln(t):
    """Three equal lags of 1.5 minutes, final rise 3 inches."""
    u = t / 1.5
    return 3 * (1 - math.exp(-u) * (1 + u + u * u / 2))


@figure("fun-reaction")
def _():
    f = Fig(660, 380, "The pen position of a kiln recorder in inches against the minutes after the gas valve was moved, from 0 to 10. The curve stays near 0 for the first minute, turns upwards, is steepest at 3 minutes where it stands at 0.97, and then flattens, reaching 2.89 at 10 minutes. Dots mark the readings every half minute up to 6 minutes, and the reading at 10 minutes. A straight line touches the curve at 3 minutes. Followed down, it crosses the starting height 0 at 1.2 minutes, and at the time 0 it is 0.65 inches below the start. The stretch from 0 to 1.2 minutes on the time axis is marked L, and the stretch from 0 down to −0.65 on the vertical axis is marked R times L.")
    ax = _panel(f, (72, 34, 520, 290), (0, 10.5), (-1, 3.25), (1, 0.5), tuple(range(0, 11)), (-1, -0.5, 0.5, 1, 1.5, 2, 2.5, 3))
    ax.label(0, 3.25, "pen in inches above the start", "ink", 13, "start", dx=10, dy=-12)
    ax.label(10.5, -1, "minutes", "ink", 13, "end", dy=33)
    ax.plot(_kiln, "path", 2.6, domain=(0, 10.3))
    ax.seg(0, 0.97 - 3 * 0.54, 6.9, 0.97 + 3.9 * 0.54, "done", 2)
    for k in range(13):
        ax.dot(k / 2, round(_kiln(k / 2), 2), "path")
    ax.dot(10, 2.89, "path")
    ax.seg(0, 0, 1.2, 0, "warn", 4)
    ax.seg(0, 0, 0, -0.65, "warn", 4)
    ax.label(1.3, 0, "*L* = 1.2 min", "warn", 12.5, "start", dy=16, bold=True)
    ax.label(0, -0.33, "*R* · *L* = 0.65 in.", "warn", 12.5, "start", dx=40, dy=24, bold=True)
    ax.label(3, 0.97, "steepest here: 0.54 inches a minute", "done", 12.5, "start", dx=14, dy=8, bold=True)
    return f


# -- 9.3 powers, multiples and sums --------------------------------------------


def _bird_power(v):
    """Mechanical power of the model godwit in watts at v metres a second."""
    return 81 / v + 0.0016 * v**3


def _bird_energy(v):
    """Energy for each metre in joules."""
    return 81 / v**2 + 0.0016 * v * v


@figure("pow-godwit")
def _():
    f = Fig(660, 350, "Two panels side by side over speeds from 6 to 20 metres a second. Left panel: the power in watts. The curve falls from 13.8 at 6 metres a second to a lowest point of 9.48 at 11.4 metres a second and rises to 16.9 at 20. Right panel: the energy for each metre in joules. The curve falls from 2.31 at 6 metres a second to a lowest point of 0.72 at 15 metres a second and rises to 0.84 at 20. In each panel a dot marks the lowest point, and a second dot marks the speed that is best in the other panel: 10.8 watts at 15 metres a second on the left, and 0.83 joules at 11.4 metres a second on the right.")
    speeds = (6, 8, 10, 12, 14, 16, 18, 20)
    le = _panel(f, (56, 44, 250, 250), (6, 20), (8, 18), (2, 2), speeds, (8, 10, 12, 14, 16, 18))
    ri = _panel(f, (384, 44, 250, 250), (6, 20), (0.4, 2.4), (2, 0.4), speeds, (0.4, 0.8, 1.2, 1.6, 2.0, 2.4), _one)
    le.label(6, 18, "power in watts", "ink", 13, "start", dx=4, dy=-12)
    ri.label(6, 2.4, "joules for each metre", "ink", 13, "start", dx=4, dy=-12)
    for ax in (le, ri):
        ax.label(20, ax.yr[0], "m/s", "ink", 12, "end", dy=33)
    le.plot(_bird_power, "path", 3, domain=(6, 20))
    ri.plot(_bird_energy, "done", 3, domain=(6, 20))
    le.seg(11.4, 8, 11.4, 9.48, "path", 1.3, dash=True)
    le.seg(15, 8, 15, 10.8, "muted", 1.3, dash=True)
    ri.seg(15, 0.4, 15, 0.72, "done", 1.3, dash=True)
    ri.seg(11.4, 0.4, 11.4, 0.831, "muted", 1.3, dash=True)
    le.dot(11.4, 9.48, "path")
    le.dot(15, 10.8, "muted")
    ri.dot(15, 0.72, "done")
    ri.dot(11.4, 0.831, "muted")
    le.label(11.4, 9.48, "lowest: 9.48 at 11.4", "path", 12.5, "middle", dx=4, dy=-44, bold=True)
    le.label(15, 10.8, "10.8 at 15", "ink", 12, "start", dx=8, dy=14)
    ri.label(15, 0.72, "lowest: 0.72 at 15", "done", 12.5, "middle", dx=-6, dy=-58, bold=True)
    ri.label(11.4, 0.831, "0.83 at 11.4", "ink", 12, "end", dx=-4, dy=-32)
    return f


@figure("pow-terms")
def _():
    f = Fig(660, 380, "The power in watts against the speed from 4 to 20 metres a second, as three curves. The power for staying up, 81 over v, falls from 20.3 at 4 metres a second to 4.05 at 20. The power for pushing through the air, 0.0016 times v cubed, rises from 0.1 to 12.8. Their sum falls to a lowest point of 9.48 at 11.4 metres a second and rises again. At 11.4 metres a second a short tangent line is drawn on each of the two parts: the one on the falling curve slopes down by 0.62 watts for each metre a second, and the one on the rising curve slopes up by the same amount. A dashed vertical line joins the three curves at that speed.")
    ax = _panel(f, (72, 34, 520, 290), (4, 20), (0, 22), (2, 2), tuple(range(4, 21, 2)), tuple(range(0, 23, 4)))
    ax.label(4, 22, "power in watts", "ink", 13, "start", dx=10, dy=-12)
    ax.label(20, 0, "speed in metres a second", "ink", 13, "end", dy=33)
    ax.seg(11.4, 0, 11.4, 9.48, "muted", 1.3, dash=True)
    ax.plot(lambda v: 81 / v, "compare", 2.4, domain=(4, 20))
    ax.plot(lambda v: 0.0016 * v**3, "new", 2.4, domain=(4, 20))
    ax.plot(_bird_power, "path", 3.2, domain=(4, 20))
    m = 81 / 11.4**2
    ax.seg(8.6, 7.105 + 2.8 * m, 14.2, 7.105 - 2.8 * m, "compare", 1.6)
    ax.seg(8.6, 2.370 - 2.8 * m, 14.2, 2.370 + 2.8 * m, "new", 1.6)
    ax.dot(11.4, 7.105, "compare")
    ax.dot(11.4, 2.370, "new")
    ax.dot(11.4, 9.476, "path")
    ax.label(5.2, 81 / 5.2, "staying up: 81 / *v*", "compare", 13, "start", dx=10, dy=-4, bold=True)
    ax.label(20, 1.6, "pushing through: 0.0016 *v*³", "new", 13, "end", dx=-6, bold=True)
    ax.label(17.5, _bird_power(17.5), "sum", "path", 13, "end", dx=-10, dy=-8, bold=True)
    ax.label(11.4, 9.476, "lowest: 9.48 at 11.4", "path", 12.5, "middle", dy=-14)
    ax.label(8.6, 7.105 + 2.8 * m, "slope −0.62", "compare", 12, "end", dx=-6, dy=5)
    ax.label(14.2, 2.370 + 2.8 * m, "slope +0.62", "new", 12, "start", dx=8, dy=16)
    return f


@figure("pow-fan")
def _():
    f = Fig(560, 420, "The graphs of x, x squared, x cubed and x to the fourth between 0.5 and 1.5. All four pass through the point (1, 1). At that point each carries a straight tangent line: with the slope 1 for x, where the line is the graph itself, with the slope 2 for x squared, 3 for x cubed and 4 for x to the fourth. To the right of 1 the higher powers lie above the lower ones, and to the left they lie below.")
    ax = _panel(f, (72, 34, 420, 330), (0.5, 1.5), (0, 3), (0.1, 0.5), (0.5, 0.75, 1, 1.25, 1.5), (0, 0.5, 1, 1.5, 2, 2.5, 3))
    colours = ("muted", "compare", "new", "path")
    for k, colour in zip((1, 2, 3, 4), colours):
        hi = min(1.5, 3 ** (1 / k)) if k > 1 else 1.5
        ax.plot(lambda x, k=k: x**k, colour, 2.8, domain=(0.5, hi - 0.005 if k > 2 else hi))
        d = 0.24 if k < 4 else 0.2
        ax.seg(1 - d, 1 - k * d, 1 + d, 1 + k * d, colour, 1.3, dash=True)
    ax.dot(1, 1, "ink")
    ax.label(1, 1, "(1, 1)", "ink", 12.5, "start", dx=10, dy=14)
    ax.label(1.5, 1.5, "*x*: slope 1", "muted", 13, "end", dx=-6, dy=18, bold=True)
    ax.label(1.5, 2.25, "*x*²: slope 2", "compare", 13, "end", dx=-6, dy=20, bold=True)
    ax.label(1.38, 1.38**3, "*x*³: slope 3", "new", 13, "start", dx=8, dy=10, bold=True)
    ax.label(1.25, 1.25**4, "*x*⁴: slope 4", "path", 13, "end", dx=-12, dy=-8, bold=True)
    return f


def _sag(x):
    """Sag of the shelf in millimetres at x metres from the left support."""
    return 13.14 * (x**4 - 1.6 * x**3 + 0.512 * x)


def _sag_slope(x):
    return 13.14 * (4 * x**3 - 4.8 * x * x + 0.512)


@figure("pow-shelf")
def _():
    f = Fig(660, 430, "Two panels over the length of a shelf, from 0 to 0.8 metres. Upper panel: the shelf on two supports at its ends, bent downwards, with the sag drawn 60 times too large. The sag is 0 at the supports, 1.20 millimetres at 0.2 and at 0.6 metres, and largest in the middle, 1.68 millimetres at 0.4 metres. A dashed straight line shows the board without load. Lower panel: the slope of the board in millimetres for each metre. It falls from 6.73 at the left support through 4.63 at 0.2 metres to 0 in the middle, and on to −4.63 at 0.6 metres and −6.73 at the right support. A dashed vertical line joins the largest sag above to the zero of the slope below.")
    xs = (0, 0.2, 0.4, 0.6, 0.8)
    lo = _panel(f, (72, 214, 520, 170), (-0.05, 0.85), (-8, 8), (0.1, 2), xs, (-8, -4, 4, 8))
    X = lo.X
    Y = lambda mm: 64 + mm * 104 / 3.0  # noqa: E731  the same 520 pixels for 0.9 metres across, 60 times as many for each millimetre down
    f.line(X(0.4), Y(1.68), X(0.4), lo.Y(0), "muted", 1.3, True)
    f.line(X(0), Y(0), X(0.8), Y(0), "muted", 1.3, True)
    f.poly([(X(0.8 * k / 80), Y(_sag(0.8 * k / 80))) for k in range(81)], "path", None, 5)
    for x in (0, 0.8):
        px, py = X(x), Y(0) + 4
        f.poly([(px, py), (px - 13, py + 24), (px + 13, py + 24)], "ink", "ink", 1.5, closed=True)
    f.line(X(0.4), Y(0), X(0.4), Y(1.68), "warn", 2)
    f.dot(X(0.4), Y(1.68), "warn")
    f.text(X(0.4) + 10, Y(1.68) + 20, "1.68 mm", "warn", 13, "start", True)
    f.text(X(0) - 14, Y(0) - 14, "the shelf, sag drawn 60 times too large", "ink", 13, "start")
    lo.label(-0.05, 8, "slope in millimetres for each metre", "ink", 13, "start", dx=46, dy=-12)
    lo.label(0.85, -8, "metres from the left support", "ink", 13, "end", dy=33)
    lo.plot(_sag_slope, "done", 3, domain=(0, 0.8))
    for x in xs:
        lo.dot(x, round(_sag_slope(x), 2) + 0.0, "done")
    lo.label(0, 6.73, "6.73", "ink", 12, "start", dx=9, dy=-6)
    lo.label(0.2, 4.63, "4.63", "ink", 12, "start", dx=9, dy=-6)
    lo.label(0.4, 0, "0", "ink", 12, "start", dx=9, dy=-8)
    lo.label(0.6, -4.63, "−4.63", "ink", 12, "start", dx=9, dy=-6)
    lo.label(0.8, -6.73, "−6.73", "ink", 12, "end", dx=-9, dy=16)
    return f


@figure("pow-fare")
def _():
    f = Fig(660, 330, "A wide rectangle, 16 thousand rides across and 2 euros high, with the area 32. A second rectangle is laid over it, 15.2 across and 2.2 high. The part that both share is 15.2 by 2. On top of it lies a thin strip 15.2 long and 0.2 high, which the second rectangle has gained: its area is 3.04. At the right side stands a narrow strip 0.8 wide and 2 high, which it has lost: its area is 1.6. In the upper right corner, above the lost strip, is a small rectangle 0.8 by 0.2 with the area 0.16, which belongs to neither.")
    x0, y0, sx, sy = 62, 270, 27, 100
    f.rect(x0, y0 - 2 * sy, 15.2 * sx, 2 * sy, "path", "path", 1.8)
    f.rect(x0, y0 - 2.2 * sy, 15.2 * sx, 0.2 * sy, "done", "done", 1.8)
    f.rect(x0 + 15.2 * sx, y0 - 2 * sy, 0.8 * sx, 2 * sy, "compare", "compare", 1.8)
    f.rect(x0 + 15.2 * sx, y0 - 2.2 * sy, 0.8 * sx, 0.2 * sy, "warn", None, 1.8, True)
    f.text(x0 + 7.6 * sx, y0 - sy + 5, "kept: 15.2 × 2 = 30.4", "path", 15, "middle", True)
    f.text(x0 + 7.6 * sx, y0 - 2.2 * sy - 10, "gained: 15.2 × 0.2 = 3.04", "done", 13.5, "middle", True)
    f.text(x0 + 16 * sx + 10, y0 - sy + 5, "lost:", "compare", 13.5, "start", True)
    f.text(x0 + 16 * sx + 10, y0 - sy + 23, "0.8 × 2 = 1.6", "compare", 13.5, "start", True)
    f.text(x0 + 16 * sx + 10, y0 - 2.1 * sy + 4, "corner: 0.8 × 0.2", "warn", 13, "start", True)
    f.brace(x0, x0 + 16 * sx, y0 + 8, "16 thousand rides a day at first, 15.2 a year later")
    f.text(x0 - 10, y0 - sy + 5, "2 €", "ink", 13, "end")
    f.text(x0 - 10, y0 - 2.1 * sy + 4, "+0.2", "ink", 13, "end")
    return f


def _cubic3(x):
    return x**3 - 3 * x * x - 9 * x + 7


@figure("pow-cubic")
def _():
    f = Fig(660, 480, "Two panels with the same horizontal axis, from −3 to 5. Upper panel: the cubic x cubed minus 3 x squared minus 9x plus 7. It rises to a hilltop at (−1, 12), falls through the point (1, −4) to a valley at (3, −20), and rises again. A straight tangent line touches it at (1, −4) and falls with the slope −12. Lower panel: its derivative, the parabola 3 x squared minus 6x minus 9. It crosses the axis at −1 and at 3 and has its lowest point, −12, at x = 1. Dashed vertical lines join the hilltop, the point of steepest fall and the valley above to the two zeros and the lowest point below.")
    xs = (-3, -2, -1, 1, 2, 3, 4, 5)
    up = _panel(f, (72, 34, 520, 200), (-3, 5), (-28, 20), (1, 4), (), (-24, -16, -8, 8, 16))
    lo = _panel(f, (72, 272, 520, 170), (-3, 5), (-16, 32), (1, 4), xs, (-16, -8, 8, 16, 24, 32))
    for x in (-1, 1, 3):
        f.line(up.X(x), up.y, up.X(x), lo.y + lo.h, "muted", 1.3, True)
    up.plot(_cubic3, "path", 3, domain=(-2.75, 4.75))
    up.seg(-0.6, -4 + 12 * 1.6, 2.6, -4 - 12 * 1.6, "warn", 1.8)
    lo.plot(lambda x: 3 * x * x - 6 * x - 9, "done", 3, domain=(-2.75, 4.75))
    up.dot(-1, 12, "path")
    up.dot(3, -20, "path")
    up.dot(1, -4, "warn")
    up.label(-1, 12, "hilltop (−1, 12)", "ink", 12.5, "end", dx=-10, dy=-6)
    up.label(3, -20, "valley (3, −20)", "ink", 12.5, "start", dx=10, dy=12)
    up.label(1, -4, "steepest fall: slope −12", "warn", 12.5, "start", dx=12, dy=-6, bold=True)
    lo.dot(-1, 0, "done")
    lo.dot(3, 0, "done")
    lo.dot(1, -12, "warn")
    lo.label(1, -12, "lowest: −12", "warn", 12.5, "start", dx=10, dy=12, bold=True)
    lo.label(-1, 0, "zero", "ink", 12.5, "end", dx=-10, dy=18)
    lo.label(3, 0, "zero", "ink", 12.5, "start", dx=10, dy=18)
    lo.label(-3, 32, "*f*′(*x*) = 3*x*² − 6*x* − 9", "done", 13, "start", dx=10, dy=-10, bold=True)
    up.label(-3, 20, "*f*(*x*) = *x*³ − 3*x*² − 9*x* + 7", "path", 13, "start", dx=10, dy=-10, bold=True)
    return f


@figure("pow-skip")
def _():
    f = Fig(660, 360, "The worst-case number of steps of a search against the distance b between skip pointers, for b from 200 to 4,000. The curve falls steeply from 5,200 steps at b = 200 to a lowest point of 2,000 steps at b = 1,000 and then rises slowly, to 2,500 at b = 2,000 and 4,250 at b = 4,000. Dots mark 2,500 steps at b = 500, 2,000 steps at b = 1,000 and 2,500 steps at b = 2,000. A dashed level line at 2,500 steps joins the two outer dots.")
    ax = _panel(f, (72, 34, 520, 270), (0, 4000), (1500, 5500), (500, 500), (), (2000, 3000, 4000, 5000), _thousands)
    _edge_labels(ax, (0, 500, 1000, 2000, 3000, 4000), (), _thousands)
    ax.label(0, 5500, "steps in the worst case", "ink", 13, "start", dx=10, dy=-12)
    ax.label(4000, 1500, "distance *b* between skip pointers", "ink", 13, "end", dy=33)
    ax.seg(500, 2500, 2000, 2500, "compare", 1.5, dash=True)
    ax.plot(lambda b: 1_000_000 / b + b, "path", 3, domain=(200, 4000))
    ax.dot(500, 2500, "compare")
    ax.dot(2000, 2500, "compare")
    ax.dot(1000, 2000, "path")
    ax.label(1000, 2000, "best: 2,000 at *b* = 1,000", "path", 12.5, "middle", dx=30, dy=20, bold=True)
    ax.label(500, 2500, "2,500", "ink", 12.5, "start", dx=10, dy=-8)
    ax.label(2000, 2500, "2,500", "ink", 12.5, "start", dx=8, dy=18)
    return f


def _argon(r):
    s = (0.340 / r) ** 6
    return 4 * 0.0104 * (s * s - s)


def _argon_force(r):
    s = (0.340 / r) ** 6
    return 24 * 0.0104 / r * (2 * s * s - s)


@figure("pow-argon")
def _():
    f = Fig(660, 480, "Two panels over the distance between two argon atoms, from 0.32 to 0.70 nanometres. Upper panel: the energy in electronvolts. It falls steeply from above 0.02, crosses zero at 0.340 nanometres, reaches its lowest value, −0.0104, at 0.382 nanometres, and rises slowly back towards zero. Lower panel: the force in electronvolts for each nanometre. It falls steeply from large positive values, is 0.73 at 0.340 nanometres, crosses zero at 0.382 nanometres, reaches its lowest value, −0.073, at 0.423 nanometres, and returns slowly towards zero. Dashed vertical lines join the zero crossing of the energy to the force 0.73 below, the lowest energy to the zero of the force, and mark the strongest pull.")
    xs = (0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70)
    two = lambda v: f"{v:.2f}".replace("-", "−")  # noqa: E731
    up = _panel(f, (72, 34, 520, 180), (0.32, 0.70), (-0.015, 0.025), (0.05, 0.005), (), (-0.01, 0.01, 0.02), two)
    lo = _panel(f, (72, 262, 520, 180), (0.32, 0.70), (-0.2, 1.0), (0.05, 0.2), xs, (-0.2, 0.2, 0.4, 0.6, 0.8, 1.0), _one)
    f.line(up.X(0.3816), up.Y(-0.0104), lo.X(0.3816), lo.Y(0), "muted", 1.3, True)
    f.line(up.X(0.340), up.Y(0), lo.X(0.340), lo.Y(0.734), "muted", 1.3, True)
    lo.seg(0.4231, 0, 0.4231, -0.0733, "warn", 1.3, dash=True)
    up.plot(_argon, "path", 3, domain=(0.3285, 0.70))
    lo.plot(_argon_force, "done", 3, domain=(0.3345, 0.70))
    up.dot(0.340, 0, "path")
    up.dot(0.3816, -0.0104, "path")
    lo.dot(0.340, 0.734, "done")
    lo.dot(0.3816, 0, "done")
    lo.dot(0.4231, -0.0733, "warn")
    up.label(0.32, 0.025, "energy in electronvolts", "ink", 13, "start", dx=10, dy=-12)
    lo.label(0.32, 1.0, "force in electronvolts for each nanometre", "ink", 13, "start", dx=10, dy=-12)
    lo.label(0.70, -0.2, "distance in nanometres", "ink", 13, "end", dy=33)
    up.label(0.340, 0, "energy 0 at 0.340", "ink", 12.5, "start", dx=10, dy=-8)
    up.label(0.3816, -0.0104, "lowest: −0.0104 at 0.382", "path", 12.5, "start", dx=12, dy=14, bold=True)
    lo.label(0.340, 0.734, "force 0.73: pushing apart", "ink", 12.5, "start", dx=10, dy=4)
    lo.label(0.3816, 0, "force 0", "done", 12.5, "start", dx=8, dy=-10, bold=True)
    lo.label(0.4231, -0.0733, "strongest pull: −0.073 at 0.423", "warn", 12.5, "start", dx=12, dy=14, bold=True)
    return f


def _cam_pos(t):
    return 0.5 * t**3 - 4.5 * t * t + 12 * t


@figure("pow-cam")
def _():
    f = Fig(660, 360, "The position of a camera in metres beyond the halfway line against the time from 0 to 5 seconds. The curve rises from 0 to a highest point of 10 metres at 2 seconds, falls to 8 metres at 4 seconds, and rises again to 10 metres at 5 seconds. Short level tangent lines mark the two turning points at 2 and at 4 seconds. Dots mark the positions 0, 8, 10, 9, 8 and 10 metres at the whole seconds.")
    ax = _panel(f, (72, 34, 520, 270), (0, 5.4), (0, 12), (1, 2), (0, 1, 2, 3, 4, 5), (2, 4, 6, 8, 10, 12))
    ax.label(0, 12, "metres beyond the halfway line", "ink", 13, "start", dx=10, dy=-12)
    ax.label(5.4, 0, "seconds", "ink", 13, "end", dy=33)
    ax.plot(_cam_pos, "path", 3, domain=(0, 5))
    for t, y in ((2, 10), (4, 8)):
        ax.seg(t - 0.55, y, t + 0.55, y, "warn", 2)
    for t in range(6):
        ax.dot(t, _cam_pos(t), "path")
    ax.label(2, 10, "turns back: 10 m at 2 s", "warn", 12.5, "middle", dy=-12, bold=True)
    ax.label(4, 8, "turns forwards: 8 m at 4 s", "warn", 12.5, "middle", dy=20, bold=True)
    ax.label(5, 10, "10 m", "ink", 12.5, "start", dx=9, dy=4)
    ax.label(3, 9, "back at 1.5 m/s", "ink", 12.5, "start", dx=10, dy=-6)
    return f


@figure("pow-descent")
def _():
    f = Fig(660, 330, "Three panels side by side. Each shows the same parabola, the mean square error 4 h squared minus 6h plus 4 for h from −1 to 3, with its lowest point 1.75 at h = 0.75, and the first steps of a search that starts at h = 0 with the error 4. First panel, k = −0.05: the points move to h = 0.3, 0.48, 0.588 and 0.653, each a shorter step towards the lowest point, all from the left. Second panel, k = −0.2: the points jump to h = 1.2, back to 0.48, to 0.912 and to 0.653, from side to side and closer each time. Third panel, k = −0.3: the points jump to h = 1.8, back to −0.72 and on to 2.808, from side to side and farther away each time.")
    err = lambda h: 4 * h * h - 6 * h + 4  # noqa: E731
    for i, (k, n, colour, title) in enumerate(((-0.05, 4, "done", "*k* = −0.05: creeps"), (-0.2, 4, "compare", "*k* = −0.2: closes in"), (-0.3, 3, "warn", "*k* = −0.3: runs away"))):
        ax = _panel(f, (48 + i * 208, 50, 176, 220), (-1, 3), (0, 22), (1, 2), (-1, 0, 1, 2, 3), (4, 8, 12, 16, 20) if i == 0 else ())
        f.text(48 + i * 208 + 88, 34, title, colour, 13, "middle", True)
        ax.plot(err, "path", 2.4, domain=(-1, 2.9) if i < 2 else (-1, 2.86))
        h, pts = 0.0, [0.0]
        for _ in range(n):
            h = h + k * (8 * h - 6)
            pts.append(h)
        for p, q in zip(pts, pts[1:]):
            ax.seg(p, err(p), q, err(q), colour, 1.6)
        for j, p in enumerate(pts):
            ax.dot(p, err(p), colour, hollow=(j == 0))
        if i < 2:
            ax.label(0.1, 14, "lowest at 0.75", "ink", 11.5, "start")
        if i == 0:
            ax.label(3, 22, "error", "ink", 12.5, "end", dx=-6, dy=16)
        if i == 2:
            ax.label(3, 0, "*h*", "ink", 13, "end", dy=33)
    return f


# -- 9.4 products and quotients ------------------------------------------------


def _two(v):
    return f"{v:.2f}".replace("-", "−")


def _wire_power(x):
    return 96 * x / (2 * x + 1) ** 2


def _two_branches(x):
    return (x * x + 3) / (x - 1)


def _countdown(a):
    def fn(t):
        return (1500 - 60 * t + 0.5 * a * t * t) / (60 - a * t)

    return fn


@figure("pq-landing")
def _():
    f = Fig(660, 270, "A runway drawn as a long bar, 1,500 metres from the touchdown point on the left to its end on the right, with marks every 500 metres. Three arrows start at the touchdown point, one for each landing. With the braking 1.5 the arrow ends in a dot at 1,200 metres, 300 metres before the end. With the braking 1.2 it ends in a dot exactly at the end of the runway. With the braking 1.0 it runs past the end, where the aircraft still moves at 24.5 metres a second. Beside each arrow stands what the countdown shows one second after touchdown: 24.63, 24.50 and 24.42 seconds.")
    x0, sc = 96, 0.3
    end = x0 + 1500 * sc
    f.rect(x0, 52, 1500 * sc, 150, "muted", "muted", 1.2)
    f.line(end, 40, end, 214, "ink", 2)
    f.text(end, 30, "end of the runway", "ink", 12.5, "middle", True)
    f.text(x0, 30, "touchdown: 60 m/s", "ink", 12.5, "middle")
    rows = ((1.5, 1200, 84, "24.63", "stops with 300 m left"), (1.2, 1500, 127, "24.50", "stops at the end"), (1.0, 1740, 170, "24.42", "leaves at 24.5 m/s"))
    for a, stop, y, shown, what in rows:
        colour = "warn" if a == 1.0 else ("done" if a == 1.5 else "path")
        f.line(x0, y, x0 + stop * sc, y, colour, 2.6, False, a == 1.0)
        if a != 1.0:
            f.dot(x0 + stop * sc, y, colour, 5)
        f.text(x0 - 10, y + 4, f"{a:.1f}", colour, 13, "end", True)
        f.text(x0 + 14, y - 9, f"after 1 s: T = {shown} s", colour, 12.5, "start", True)
        f.text(x0 + 14, y + 17, what, "ink", 12, "start")
    f.text(x0 - 10, 60, "m/s²", "muted", 11, "end")
    for m in (0, 500, 1000, 1500):
        f.line(x0 + m * sc, 202, x0 + m * sc, 210, "muted", 1.2)
        f.text(x0 + m * sc, 226, _thousands(m), "muted", 11)
    f.text(x0 + 750 * sc, 248, "metres of runway", "ink", 12.5)
    return f


@figure("pq-rect")
def _():
    f = Fig(660, 340, "A large rectangle with the width u and the height v, labelled u times v. At its right side stands a strip of the same height v and the small width delta u, labelled delta u times v. On top of the large rectangle lies a strip of the same width u and the small height delta v, labelled u times delta v. In the upper right corner, where the two strips would overlap if they were made longer, is a small rectangle delta u by delta v, labelled as the corner.")
    x0, y0, w, h, du, dv = 110, 282, 340, 170, 70, 46
    f.rect(x0, y0 - h, w, h, "path", "path", 1.8)
    f.rect(x0 + w, y0 - h, du, h, "done", "done", 1.8)
    f.rect(x0, y0 - h - dv, w, dv, "compare", "compare", 1.8)
    f.rect(x0 + w, y0 - h - dv, du, dv, "warn", None, 1.8, True)
    f.text(x0 + w / 2, y0 - h / 2 + 6, "*u* · *v*", "path", 19, "middle", True)
    f.text(x0 + w + du / 2, y0 - h / 2 + 5, "Δ*u* · *v*", "done", 14, "middle", True)
    f.text(x0 + w / 2, y0 - h - dv / 2 + 5, "*u* · Δ*v*", "compare", 14, "middle", True)
    f.text(x0 + w + du + 12, y0 - h - dv / 2 - 3, "corner:", "warn", 13, "start", True)
    f.text(x0 + w + du + 12, y0 - h - dv / 2 + 15, "Δ*u* · Δ*v*", "warn", 13, "start", True)
    f.brace(x0, x0 + w, y0 + 8, "*u*")
    f.brace(x0 + w, x0 + w + du, y0 + 8, "Δ*u*")
    f.text(x0 - 14, y0 - h / 2 + 5, "*v*", "ink", 15, "end")
    f.text(x0 - 14, y0 - h - dv / 2 + 5, "Δ*v*", "ink", 14, "end")
    return f


@figure("pq-shrink")
def _():
    f = Fig(660, 300, "Three copies of a rectangle 5 wide and 4 high, side by side. Each has gained a strip at its right side, a strip on top, and a small corner piece. In the first copy the step is 0.5: the strips have the areas 9 and 7.5 and the corner 3.38, which is 17 per cent of the gain. In the second the step is 0.25: strips 4.25 and 3.75, corner 0.8, 9 per cent. In the third the step is 0.125: strips 2.06 and 1.88, corner 0.19, 5 per cent. From copy to copy the strips become about half as wide and the corner about a quarter as large.")
    sc, y0 = 25, 196
    data = (("0.5", 2.25, 1.5, "17"), ("0.25", 1.0625, 0.75, "9"), ("0.125", 0.515625, 0.375, "5"))
    for i, (h, du, dv, share) in enumerate(data):
        x0 = 22 + i * 218
        f.rect(x0, y0 - 4 * sc, 5 * sc, 4 * sc, "path", "path", 1.6)
        f.rect(x0 + 5 * sc, y0 - 4 * sc, du * sc, 4 * sc, "done", "done", 1.6)
        f.rect(x0, y0 - (4 + dv) * sc, 5 * sc, dv * sc, "compare", "compare", 1.6)
        f.rect(x0 + 5 * sc, y0 - (4 + dv) * sc, du * sc, dv * sc, "warn", "warn", 1.6)
        f.text(x0 + 2.5 * sc, y0 - 2 * sc + 5, "5 × 4", "path", 14, "middle", True)
        f.text(x0, y0 + 22, f"step *h* = {h}", "ink", 13, "start", True)
        f.text(x0, y0 + 42, f"strips {show(round(du * 4, 2))} and {show(round(5 * dv, 2))}", "ink", 12.5, "start")
        f.text(x0, y0 + 60, f"corner {show(round(du * dv, 2))}", "warn", 12.5, "start", True)
        f.text(x0, y0 + 78, f"{share} per cent of the gain", "ink", 12.5, "start")
    return f


@figure("pq-constant")
def _():
    f = Fig(660, 320, "Two rectangles of the same area. The left one is long and low. Its length grows by a short piece at the right end, and to keep the area it loses a very thin strip along its whole top. The right one is short and tall. Its length grows by a piece of the same size, and to keep the area it loses a wide strip along its top, about a quarter of its height. In each rectangle the piece gained at the end and the strip lost at the top have equal areas.")
    y0 = 250

    def draw(x0, w, h, d, name):
        lost = d * h / (w + d)
        f.rect(x0, y0 - h + lost, w + d, h - lost, "path", "path", 1.6)
        f.rect(x0, y0 - h, w, lost, "compare", "compare", 1.6)
        f.rect(x0 + w, y0 - h + lost, d, h - lost, "done", None, 2.2)
        f.rect(x0, y0 - h, w, h, "ink", None, 1.4, True)
        f.text(x0 + w + d / 2, y0 + 20, "gained", "done", 12.5, "middle", True)
        f.text(x0 + w / 2, y0 - h - 10, "lost", "compare", 12.5, "middle", True)
        f.text(x0 + (w + d) / 2, y0 + 44, name, "ink", 13, "middle")

    draw(40, 330, 60, 30, "long and low: a thin strip pays for the gain")
    draw(470, 90, 200, 30, "short and tall: a wide strip")
    return f


@figure("pq-origin")
def _():
    f = Fig(660, 400, "The power of the bird in watts against her speed from 0 to 22 metres a second. The curve comes down steeply from the upper left, has its lowest point, 9.48 watts, at 11.4 metres a second, and rises again. Three straight lines start at the origin. A steep one meets the curve at 8 metres a second and has the slope 1.37. A flatter one meets it at 20 metres a second and has the slope 0.84. The flattest one only touches the curve, at 15 metres a second and 10.8 watts, and has the slope 0.72. No line from the origin to the curve is flatter than that one.")
    ax = _panel(f, (72, 34, 520, 310), (0, 22), (0, 20), (2, 2), tuple(range(0, 23, 2)), tuple(range(0, 21, 4)))
    ax.label(0, 20, "power in watts", "ink", 13, "start", dx=6, dy=-12)
    ax.label(22, 0, "m/s", "ink", 12, "end", dy=33)
    ax.seg(0, 0, 8, _bird_power(8), "muted", 1.5, dash=True)
    ax.seg(0, 0, 20, _bird_power(20), "muted", 1.5, dash=True)
    ax.seg(0, 0, 22, 0.72 * 22, "warn", 2.2)
    ax.plot(_bird_power, "path", 3, domain=(4.15, 22))
    ax.dot(8, _bird_power(8), "muted")
    ax.dot(20, _bird_power(20), "muted")
    ax.dot(15, 10.8, "warn")
    ax.dot(11.4, 9.48, "path")
    ax.label(8, _bird_power(8), "slope 1.37", "ink", 12, "end", dx=-10, dy=4)
    ax.label(20, _bird_power(20), "slope 0.84", "ink", 12, "end", dx=-10, dy=-8)
    ax.label(15, 10.8, "touches at 15: slope 0.72", "warn", 12.5, "start", dx=4, dy=26, bold=True)
    ax.label(11.4, 9.48, "lowest power: at 11.4 m/s", "path", 12.5, "middle", dy=-52, bold=True)
    return f


@figure("pq-wire")
def _():
    f = Fig(660, 300, "Three panels side by side, each over wire lengths from 0 to 2 metres, with a dashed vertical line at half a metre. Left panel: the power in the wire in watts. It rises steeply from 0 to a top of 12 at half a metre and then falls slowly, to 7.7 at 2 metres. Middle panel: the share of the energy that reaches the wire. It rises all the way, from 0 through one half at half a metre to 0.8 at 2 metres. Right panel: the watts on each metre of wire. They fall all the way, from 96 for a very short wire through 24 at half a metre to 3.8 at 2 metres.")
    xs = (0, 0.5, 1, 1.5, 2)
    boxes = ((52, 46, 160, 190), (272, 46, 160, 190), (492, 46, 150, 190))
    a1 = _panel(f, boxes[0], (0, 2), (0, 14), (0.5, 2), xs, (0, 4, 8, 12))
    a2 = _panel(f, boxes[1], (0, 2), (0, 1), (0.5, 0.2), xs, (0, 0.2, 0.4, 0.6, 0.8, 1), _one)
    a3 = _panel(f, boxes[2], (0, 2), (0, 100), (0.5, 20), xs, (0, 20, 40, 60, 80, 100))
    a1.label(0, 14, "power in watts", "ink", 12.5, "start", dx=2, dy=-12)
    a2.label(0, 1, "share reaching the wire", "ink", 12.5, "start", dx=2, dy=-12)
    a3.label(0, 100, "watts on each metre", "ink", 12.5, "start", dx=2, dy=-12)
    for ax, top in ((a1, 12), (a2, 0.5), (a3, 24)):
        ax.seg(0.5, ax.yr[0], 0.5, ax.yr[1], "muted", 1.3, dash=True)
        ax.label(2, ax.yr[0], "length in m", "ink", 11.5, "end", dy=33)
    a1.plot(_wire_power, "path", 3, domain=(0, 2))
    a2.plot(lambda x: 2 * x / (2 * x + 1), "done", 3, domain=(0, 2))
    a3.plot(lambda x: 96 / (2 * x + 1) ** 2, "compare", 3, domain=(0, 2))
    a1.dot(0.5, 12, "path")
    a2.dot(0.5, 0.5, "done")
    a3.dot(0.5, 24, "compare")
    a1.label(0.5, 12, "top: 12", "path", 12.5, "start", dx=8, dy=-6, bold=True)
    a2.label(0.5, 0.5, "one half", "done", 12.5, "start", dx=8, dy=14, bold=True)
    a3.label(0.5, 24, "24", "compare", 12.5, "start", dx=8, dy=-6, bold=True)
    return f


@figure("pq-syrup")
def _():
    f = Fig(660, 360, "The grams of sugar in each litre against the hours of boiling, from 0 to 20 hours. The curve starts at 20 grams a litre and creeps upward: 40 after 10 hours, 120 after 16 and 7 tenths hours, 240 after 18 and a third hours. Then it turns steeply upward and reaches 870 grams a litre, the ready syrup, after 19.54 hours.")
    ax = _panel(f, (72, 34, 520, 270), (0, 20), (0, 900), (2, 100), tuple(range(0, 21, 2)), (0, 200, 400, 600, 800))
    ax.label(0, 900, "grams of sugar in each litre", "ink", 13, "start", dx=6, dy=-12)
    ax.label(20, 0, "hours of boiling", "ink", 12, "end", dy=33)
    ax.plot(lambda t: 12000 / (600 - 30 * t), "path", 3, domain=(0, 19.54))
    ax.dot(0, 20, "path")
    ax.dot(18.333, 240, "path")
    ax.dot(19.54, 870, "warn")
    ax.label(0, 20, "sap: 20", "ink", 12.5, "start", dx=10, dy=-10)
    ax.label(18.333, 240, "240, with 50 litres left", "ink", 12.5, "end", dx=-10, dy=-4)
    ax.label(19.54, 870, "syrup: 870", "warn", 12.5, "end", dx=-10, dy=4, bold=True)
    return f


@figure("pq-real")
def _():
    f = Fig(660, 340, "The gain in what a wage buys, in per cent, against the rise of prices over the year, from 0 to 100 per cent, when wages rise by 20 points more than prices. A dashed level line at 20 shows the rule of subtracting per cents. A curve shows the true gain: it starts at 20 where prices do not rise, passes 19.4 at 3 per cent inflation and 12.5 at 60 per cent inflation, and falls to 10 at 100 per cent.")
    ax = _panel(f, (72, 34, 520, 250), (0, 100), (0, 24), (10, 4), tuple(range(0, 101, 10)), (0, 4, 8, 12, 16, 20, 24))
    ax.label(0, 24, "gain in what a wage buys, per cent", "ink", 13, "start", dx=6, dy=-12)
    ax.label(100, 0, "rise of prices in per cent", "ink", 12, "end", dy=33)
    ax.seg(0, 20, 100, 20, "muted", 2, dash=True)
    ax.plot(lambda b: 20 / (1 + b / 100), "path", 3, domain=(0, 100))
    ax.dot(3, 20 / 1.03, "path")
    ax.dot(60, 12.5, "warn")
    ax.label(100, 20, "the rule: 20", "ink", 12.5, "end", dx=-6, dy=-8)
    ax.label(3, 20 / 1.03, "calm year: 19.4", "ink", 12.5, "start", dx=-2, dy=52)
    ax.label(60, 12.5, "wages +80, prices +60: 12.5", "warn", 12.5, "start", dx=-40, dy=24, bold=True)
    return f


@figure("pq-valley")
def _():
    f = Fig(660, 440, "The graph of x squared plus 3, divided by x minus 1, for x from −5 to 7. A dashed vertical line stands at x = 1, where the function does not exist. On the left of it the curve rises to a hilltop at the point (−1, −2), passes through (0, −3) and falls away steeply downward. On the right of it the curve comes down steeply from above, passes through (2, 7), has a valley at the point (3, 6) and rises again. The whole right branch lies above the whole left branch.")
    ax = _panel(f, (72, 30, 520, 370), (-5, 7), (-14, 18), (1, 2), tuple(v for v in range(-5, 8) if v != 0), tuple(v for v in range(-12, 19, 4) if v != 0))
    ax.seg(1, -14, 1, 18, "muted", 1.5, dash=True)
    ax.plot(_two_branches, "path", 3, domain=(-5, 0.72))
    ax.plot(_two_branches, "path", 3, domain=(1.34, 7))
    ax.dot(-1, -2, "warn")
    ax.dot(3, 6, "done")
    ax.dot(0, -3, "muted")
    ax.dot(2, 7, "muted")
    ax.label(-1, -2, "hilltop (−1, −2)", "warn", 12.5, "end", dx=-8, dy=-12, bold=True)
    ax.label(3, 6, "valley (3, 6)", "done", 12.5, "start", dx=10, dy=18, bold=True)
    ax.label(0, -3, "(0, −3)", "ink", 12, "end", dx=-6, dy=18)
    ax.label(2, 7, "(2, 7)", "ink", 12, "start", dx=10, dy=-4)
    return f


@figure("pq-twins")
def _():
    f = Fig(660, 330, "Two panels with curves of the same shape. Left panel: the efficiency of the transformer against its load from 0 to 50 kilowatts, on a scale from 0.95 to 0.99. The curve rises steeply, reaches its top of 0.9858 at 25 kilowatts and falls slowly to 0.982 at 50. Right panel: the cars passing each second against the speed from 0 to 30 metres a second. The curve rises steeply, reaches its top of 0.44 at 7.9 metres a second and falls slowly to 0.28 at 30.")
    le = _panel(f, (64, 46, 240, 220), (0, 50), (0.95, 0.99), (10, 0.01), (0, 10, 20, 30, 40, 50), (0.95, 0.96, 0.97, 0.98, 0.99), _two)
    ri = _panel(f, (392, 46, 240, 220), (0, 30), (0, 0.5), (5, 0.1), (0, 5, 10, 15, 20, 25, 30), (0, 0.1, 0.2, 0.3, 0.4, 0.5), _one)
    le.label(0, 0.99, "efficiency", "ink", 13, "start", dx=4, dy=-12)
    ri.label(0, 0.5, "cars a second", "ink", 13, "start", dx=4, dy=-12)
    le.label(50, 0.95, "load in kW", "ink", 12, "end", dy=33)
    ri.label(30, 0, "speed in m/s", "ink", 12, "end", dy=33)
    le.plot(lambda x: x / (x + 0.18 + 0.000288 * x * x), "path", 3, domain=(3.52, 50))
    ri.plot(lambda v: v / (5 + v + 0.08 * v * v), "done", 3, domain=(0, 30))
    le.seg(25, 0.95, 25, 0.9858, "muted", 1.3, dash=True)
    ri.seg(7.906, 0, 7.906, 0.4415, "muted", 1.3, dash=True)
    le.dot(25, 0.9858, "path")
    ri.dot(7.906, 0.4415, "done")
    le.label(25, 0.9858, "top: 0.9858 at 25", "path", 12.5, "middle", dy=-12, bold=True)
    ri.label(7.906, 0.4415, "top: 0.44 at 7.9", "done", 12.5, "start", dx=4, dy=-12, bold=True)
    return f


@figure("pq-count")
def _():
    f = Fig(660, 400, "The countdown in seconds against the time since touchdown, from 0 to 50 seconds, for three brakings. All three curves start at 25 seconds. With the braking 1.2 the curve is a straight line that falls to 0 at 50 seconds. With the braking 1.0 the curve lies below that line, bends downward and reaches 0 after 35.5 seconds. With the braking 1.5 the curve lies above the line, falls more and more slowly to a lowest point of 20 seconds after 20 seconds, and then turns upward, steeper and steeper, leaving the picture at the top before 36 seconds.")
    ax = _panel(f, (72, 34, 520, 310), (0, 50), (0, 45), (5, 5), tuple(range(0, 51, 5)), tuple(range(0, 46, 5)))
    ax.label(0, 45, "countdown *T* in seconds", "ink", 13, "start", dx=6, dy=-12)
    ax.label(50, 0, "seconds since touchdown", "ink", 12, "end", dy=33)
    ax.plot(_countdown(1.0), "warn", 3, domain=(0, 35.505))
    ax.plot(_countdown(1.2), "path", 3, domain=(0, 49.99))
    ax.plot(_countdown(1.5), "done", 3, domain=(0, 35.42))
    ax.dot(20, 20, "done")
    ax.dot(35.505, 0, "warn")
    ax.dot(50, 0, "path")
    ax.label(20, 20, "lowest: 20 s after 20 s", "done", 12.5, "start", dx=6, dy=20, bold=True)
    ax.label(33, 34, "braking 1.5", "done", 12.5, "end", dx=-10, bold=True)
    ax.label(40, 5, "braking 1.2", "path", 12.5, "start", dx=6, dy=-10, bold=True)
    ax.label(24, 9.3, "braking 1.0", "warn", 12.5, "end", dx=-10, dy=10, bold=True)
    return f


@figure("pq-f1")
def _():
    f = Fig(660, 360, "F one against the precision from 0 to 1, as three curves, one for each of three values of the recall. For the recall 0.9 the curve rises all the way, from 0 to 0.95, and bends only gently. For the recall 0.5 it rises to 0.67 and flattens in its right half. For the recall 0.25 it rises quickly at the very left and is nearly level from a precision of 0.5 on, ending at 0.4. A dot on the lowest curve marks the search of the text, with the precision 0.75 and F one equal to 0.375.")
    ax = _panel(f, (72, 34, 500, 270), (0, 1), (0, 1), (0.1, 0.1), tuple(v / 10 for v in range(0, 11, 2)), tuple(v / 10 for v in range(0, 11, 2)), _one)
    ax.label(0, 1, "*F*₁", "ink", 14, "start", dx=6, dy=-12)
    ax.label(1, 0, "precision", "ink", 12, "end", dy=33)
    for r, colour in ((0.9, "done"), (0.5, "path"), (0.25, "warn")):
        ax.plot(lambda p, r=r: 2 * p * r / (p + r), colour, 3, domain=(0, 1))
        ax.label(1, 2 * r / (1 + r), f"recall {show(r)}", colour, 12.5, "start", dx=6, dy=4, bold=True)
    ax.dot(0.75, 0.375, "warn")
    ax.label(0.75, 0.375, "the search of the text: 0.375", "ink", 12.5, "middle", dx=-10, dy=22)
    return f


# -- 9.5 the chain rule ---------------------------------------------------------


def _copy_curve(x):
    return x * x * (3 - 2 * x)


def _squash_run(x, steps, w=2.0):
    """The state after some steps of x -> w x / sqrt(1 + x^2), and the product of the rates on the way."""
    product = 1.0
    for _ in range(steps):
        product *= w / (1 + x * x) ** 1.5
        x = w * x / math.sqrt(1 + x * x)
    return x, product


def _undo_cubic(y):
    """The x with x^3 + x = y, by halving."""
    lo, hi = -2.0, 3.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if mid**3 + mid < y:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


@figure("ch-rings")
def _():
    f = Fig(660, 330, "Above, the cross-sections of two trunks drawn to one scale: a small disc for the young oak, with the radius 120 millimetres and a last ring of 4 millimetres, and a disc five times as wide for the old oak, with the radius 600 millimetres and a last ring of 1 millimetre. Below, the two last rings unrolled into strips. The strip of the young oak is short and tall: 754 millimetres long and 4 wide, with the area 3,016 square millimetres. The strip of the old oak is five times as long and a quarter as tall: 3,770 millimetres long and 1 wide, with the area 3,770 square millimetres.")
    f.circle(62, 84, 12, "done", "done", 3)
    f.text(86, 70, "young oak", "done", 13.5, "start", True)
    f.text(86, 88, "radius 120 mm", "ink", 12.5, "start")
    f.text(86, 105, "last ring 4 mm", "ink", 12.5, "start")
    f.circle(330, 84, 60, "path", "path", 2)
    f.text(404, 70, "old oak", "path", 13.5, "start", True)
    f.text(404, 88, "radius 600 mm", "ink", 12.5, "start")
    f.text(404, 105, "last ring 1 mm", "ink", 12.5, "start")
    x0, sx, sy = 50, 0.148, 15
    f.text(x0, 176, "the last rings, unrolled", "ink", 12.5, "start")
    f.rect(x0, 190, 754 * sx, 4 * sy, "done", "done", 1.8)
    f.text(x0 + 754 * sx + 12, 213, "754 mm long, 4 mm wide", "ink", 12.5, "start")
    f.text(x0 + 754 * sx + 12, 232, "754 · 4 = 3,016 mm²", "done", 13, "start", True)
    f.rect(x0, 276, 3770 * sx, 1 * sy, "path", "path", 1.8)
    f.text(x0, 310, "3,770 mm long, 1 mm wide", "ink", 12.5, "start")
    f.text(x0 + 3770 * sx, 310, "3,770 · 1 = 3,770 mm²", "path", 13, "end", True)
    return f


@figure("ch-relay")
def _():
    f = Fig(660, 330, "Two panels. Left panel: the inner function, u equal to x squared plus 1, for x from 0 to 2, with its tangent at the point where x is 1 and u is 2. A small step h to the right along the tangent goes with a rise of 2 h. The tangent is labelled slope 2 at x equal to 1. An arrow labelled u equal to 2 leads to the right panel. Right panel: the outer function, y equal to u cubed, for u from 0 to 3, with its tangent at the point where u is 2 and y is 8, labelled slope 12 at u equal to 2. A hollow dot at u equal to 1 is labelled as the wrong place, where the slope would be 3.")
    le = _panel(f, (56, 50, 230, 230), (0, 2), (0, 5), (0.5, 1), (0, 0.5, 1, 1.5, 2), (0, 1, 2, 3, 4, 5))
    ri = _panel(f, (400, 50, 230, 230), (0, 3), (0, 30), (0.5, 5), (0, 1, 2, 3), (0, 10, 20, 30))
    le.label(0, 5, "inner: *u* = *x*² + 1", "ink", 13, "start", dx=4, dy=-14)
    ri.label(0, 30, "outer: *y* = *u*³", "ink", 13, "start", dx=4, dy=-14)
    le.label(2, 0, "*x*", "ink", 13, "end", dy=33)
    ri.label(3, 0, "*u*", "ink", 13, "end", dy=33)
    le.plot(lambda x: x * x + 1, "path", 3)
    le.seg(0.3, 0.6, 2, 4, "done", 1.8)
    le.seg(1, 2, 1.4, 2, "ink", 1.6)
    le.seg(1.4, 2, 1.4, 2.8, "ink", 1.6)
    le.label(1.2, 2, "*h*", "ink", 13, "middle", dy=16)
    le.label(1.4, 2.4, "2*h*", "ink", 13, "start", dx=6, dy=4)
    le.dot(1, 2, "done")
    le.label(1, 2, "slope 2 at *x* = 1", "done", 12.5, "end", dx=-8, dy=-8, bold=True)
    ri.plot(lambda u: u**3, "path", 3)
    ri.seg(1.4, 0.8, 3, 20, "done", 1.8)
    ri.dot(2, 8, "done")
    ri.label(2, 8, "slope 12", "done", 12.5, "end", dx=-10, dy=-22, bold=True)
    ri.label(2, 8, "at *u* = 2", "done", 12.5, "end", dx=-10, dy=-6, bold=True)
    ri.dot(1, 1, "warn", hollow=True)
    ri.label(1, 1, "wrong place:", "warn", 12, "middle", dx=4, dy=-34)
    ri.label(1, 1, "slope 3", "warn", 12, "middle", dx=4, dy=-18)
    f.line(304, 165, 356, 165, "ink", 1.8, arrow=True)
    f.text(330, 153, "*u* = 2", "ink", 13.5, "middle", True)
    return f


@figure("ch-layers")
def _():
    f = Fig(660, 220, "Four boxes in a row, joined by arrows from left to right. The first box says double, add 1. The value 0.5 arrives at it, and its rate there is 2. The second box says cube. The value 2 arrives, and the rate there is 12. The third box says add 1. The value 8 arrives, and the rate there is 1. The fourth box says root. The value 9 arrives, and the rate there is one sixth. The value 3 leaves the chain. Below stands the product: 2 times 12 times 1 times one sixth is 4.")
    links = (("double, add 1", "0.5", "2"), ("cube", "2", "12"), ("add 1", "8", "1"), ("root", "9", "⅙"))
    for i, (name, arrives, rate) in enumerate(links):
        x = 28 + i * 152
        f.rect(x, 62, 112, 46, "path", "path", 1.8, r=6)
        f.text(x + 56, 90, name, "ink", 13.5, "middle", True)
        f.text(x + 56, 48, f"arrives: {arrives}", "ink", 13)
        f.text(x + 56, 130, f"rate there: {rate}", "done", 13, "middle", True)
        f.line(x + 114, 85, x + 150, 85, "ink", 1.6, arrow=True)
    f.text(28 + 4 * 152 + 6, 90, "3", "ink", 15, "start", True)
    f.text(330, 184, "the rate of the chain: 2 · 12 · 1 · ⅙ = 4", "done", 14.5, "middle", True)
    return f


@figure("ch-logistic")
def _():
    f = Fig(660, 380, "The curve of 4 v times 1 minus v for v from 0 to 1, an arch that rises from 0 to its top of 1 at v equal to 0.5 and falls back to 0. Three dots lie on it, each with a short piece of its tangent. The first is at v equal to 0.2, where the curve is at 0.64 and rises with the slope 2.4. The second is at v equal to 0.64, where the curve is at 0.92 and falls with the slope minus 1.12. The third is at v equal to 0.92, where the curve is at 0.29 and falls steeply with the slope minus 3.37. Under the arch stands the product of the three slopes, 9.07.")
    ax = _panel(f, (72, 34, 500, 290), (0, 1), (0, 1), (0.1, 0.1), tuple(v / 10 for v in range(0, 11, 2)), tuple(v / 10 for v in range(0, 11, 2)), _one)
    ax.label(0, 1, "value after the round", "ink", 13, "start", dx=6, dy=-12)
    ax.label(1, 0, "value before the round", "ink", 12, "end", dy=33)
    ax.plot(lambda v: 4 * v * (1 - v), "path", 3)
    for v, half, text, anchor, dx, dy in ((0.2, 0.07, "round 1: slope 2.4", "start", 14, 14), (0.64, 0.07, "round 2: slope −1.12", "start", 10, -12), (0.9216, 0.045, "round 3: slope −3.37", "end", -14, 6)):
        y, slope = 4 * v * (1 - v), 4 - 8 * v
        ax.seg(v - half, y - slope * half, v + half, y + slope * half, "done", 2.2)
        ax.dot(v, y, "done")
        ax.label(v, y, text, "done", 12.5, anchor, dx=dx, dy=dy, bold=True)
    ax.label(0.5, 0.12, "2.4 · (−1.12) · (−3.3728) = 9.07", "ink", 13.5, "middle", bold=True)
    return f


@figure("ch-percent")
def _():
    f = Fig(660, 300, "Two pairs of bars. The left pair shows the growth in per cent of the tree's own mass in a year: a tall bar of 8.33 for the young oak and a very short bar of 0.42 for the old oak. The right pair shows the growth in kilograms in a year: a short bar of 23.5 for the young oak and a tall bar of 65.7 for the old oak.")
    base = 236
    for x0, title, young, old, top, fmt in ((70, "per cent of its own mass a year", 8.33, 0.417, 8.33, _two), (390, "kilograms a year", 23.5, 65.7, 65.7, _one)):
        f.text(x0, 34, title, "ink", 13.5, "start", True)
        f.line(x0 - 10, base, x0 + 220, base, "ink", 1.5)
        for i, (value, colour, name) in enumerate(((young, "done", "young oak"), (old, "path", "old oak"))):
            x = x0 + 10 + i * 110
            h = 170 * value / top
            f.rect(x, base - h, 80, h, colour, colour, 1.8)
            f.text(x + 40, base - h - 8, fmt(value), colour, 13.5, "middle", True)
            f.text(x + 40, base + 20, name, "ink", 12.5)
    return f


@figure("ch-inherit")
def _():
    f = Fig(660, 330, "Two panels. Left panel: the curve of the square root of x squared minus 4 x plus 13 for x from minus 2 to 6. It falls from 5 to its lowest point of 3 at x equal to 2 and rises again to 5, and a dashed line marks x equal to 2. Right panel: the curve of the square of x squared minus 1 for x from minus 2 to 2, shaped like the letter W: it touches 0 at x equal to minus 1 and at x equal to 1 and has a low hill of height 1 between them at x equal to 0. A dashed parabola shows the inside, x squared minus 1, which has its lowest point at x equal to 0 and passes through 0 at minus 1 and 1. Dots mark the three level places of the W.")
    le = _panel(f, (56, 50, 240, 220), (-2, 6), (0, 6), (1, 1), (-2, 0, 2, 4, 6), (0, 2, 4, 6))
    ri = _panel(f, (392, 50, 240, 220), (-2, 2), (-2, 4), (1, 1), (-2, -1, 0, 1, 2), (-2, 0, 2, 4))
    le.label(-2, 6, "root of a parabola", "ink", 13, "start", dx=4, dy=-26)
    ri.label(-2, 4, "square of a parabola", "ink", 13, "start", dx=4, dy=-26)
    le.plot(lambda x: math.sqrt(x * x - 4 * x + 13), "path", 3)
    le.seg(2, 0, 2, 3, "muted", 1.3, dash=True)
    le.dot(2, 3, "path")
    le.label(2, 3, "level at *x* = 2,", "path", 12.5, "start", dx=8, dy=24, bold=True)
    le.label(2, 3, "where the inside is", "path", 12.5, "start", dx=8, dy=40, bold=True)
    ri.plot(lambda x: x * x - 1, "compare", 1.8, dash=True)
    ri.plot(lambda x: (x * x - 1) ** 2, "path", 3)
    for x, y in ((-1, 0), (0, 1), (1, 0)):
        ri.dot(x, y, "path")
    ri.label(0.45, -1.25, "inside: *x*² − 1", "compare", 12.5, "start", dy=4, bold=True)
    ri.label(0, 1, "inside level", "path", 12, "start", dx=8, dy=-12, bold=True)
    ri.label(1, 0, "inside is 0", "path", 12, "start", dx=10, dy=18, bold=True)
    return f


@figure("ch-long")
def _():
    f = Fig(660, 350, "The product of the rates of a chain against the number of its links, from 0 to 50, on a vertical scale whose marks are 0.001, 0.01, 0.1, 1, 10, 100 and 1,000. Three straight lines start at 1. With the rate 1.1 in every link the line rises and reaches 117 after 50 links. With the rate 1 it stays level at 1. With the rate 0.9 the line falls and reaches 0.0052 after 50 links.")
    ax = _panel(f, (84, 34, 480, 260), (0, 50), (-3, 3), (10, 1), (0, 10, 20, 30, 40, 50), ())
    for k, text in zip(range(-3, 4), ("0.001", "0.01", "0.1", "1", "10", "100", "1,000")):
        f.text(ax.x - 8, ax.Y(k), text, "muted", 11, "end")
    ax.label(0, 3, "product of the rates", "ink", 13, "start", dx=6, dy=-12)
    ax.label(50, -3, "number of links", "ink", 12, "end", dy=33)
    for rate, colour, value in ((1.1, "warn", "117"), (0.9, "done", "0.0052")):
        ax.plot(lambda n, rate=rate: n * math.log10(rate), colour, 3)
        ax.dot(50, 50 * math.log10(rate), colour)
        ax.label(50, 50 * math.log10(rate), value, colour, 13, "start", dx=10, dy=4, bold=True)
    ax.label(25, 25 * math.log10(1.1), "every rate 1.1", "warn", 12.5, "end", dx=-8, dy=-8, bold=True)
    ax.label(25, 25 * math.log10(0.9), "every rate 0.9", "done", 12.5, "end", dx=-8, dy=18, bold=True)
    ax.seg(0, 0, 50, 0, "path", 3)
    ax.label(38, 0, "every rate 1", "path", 12.5, "middle", dy=-9, bold=True)
    return f


@figure("ch-corner")
def _():
    f = Fig(660, 340, "The curve of the absolute value of x squared minus 1 for x from minus 2.5 to 2.5. It comes down steeply from the left, touches 0 at x equal to minus 1 in a sharp corner, rises in a rounded hill to 1 at x equal to 0, comes down to a second sharp corner at 0 where x is 1, and rises steeply again. A dashed curve below the axis between minus 1 and 1 shows the inside, x squared minus 1, where it is negative. At the right corner the two slopes are labelled: minus 2 on the left and 2 on the right.")
    ax = _panel(f, (130, 34, 400, 250), (-2.5, 2.5), (-1.5, 4), (1, 1), (-2, -1, 0, 1, 2), (-1, 0, 1, 2, 3, 4))
    ax.plot(lambda x: x * x - 1, "muted", 1.8, domain=(-1, 1), dash=True)
    ax.plot(lambda x: abs(x * x - 1), "path", 3)
    ax.dot(-1, 0, "warn")
    ax.dot(1, 0, "warn")
    ax.label(1, 0, "slope −2 from the left,", "warn", 12.5, "start", dx=12, dy=22, bold=True)
    ax.label(1, 0, "2 from the right", "warn", 12.5, "start", dx=12, dy=38, bold=True)
    ax.label(-0.15, -1, "the inside, where it is negative", "muted", 12, "end", dy=20)
    ax.label(-1, 0, "corner", "warn", 12.5, "end", dx=-12, dy=22, bold=True)
    return f


@figure("ch-siren")
def _():
    f = Fig(660, 480, "Above, a straight road with the ambulance at five places: 100 metres and 25 metres before the nearest point, at the nearest point, and 25 metres and 100 metres past it, at the times minus 4, minus 1, 0, 1 and 4 seconds. A listener stands 20 metres beside the nearest point, and a line of sight runs from the listener to each place. The pitch heard at the five moments is 754, 743, 700, 662 and 653 hertz. Below, the rate at which the distance changes against the time from minus 6 to 6 seconds, as three curves for listeners 5, 20 and 80 metres from the road. Each curve rises from near minus 25 metres a second through 0 at the time 0 to near 25. For the listener at 5 metres the curve crosses almost as a step. For 20 metres it crosses within about two seconds. For 80 metres it rises slowly over the whole picture.")
    cx, road, sc = 330, 66, 2.6
    f.line(50, road, 620, road, "ink", 2.2, arrow=True)
    f.text(620, road + 18, "25 m/s", "ink", 12, "end")
    ear = (cx, road + 20 * sc)
    for x, t, hz in ((-100, "−4 s", "754"), (-25, "−1 s", "743"), (0, "0 s", "700"), (25, "1 s", "662"), (100, "4 s", "653")):
        px = cx + x * sc
        f.line(ear[0], ear[1], px, road, "muted", 1.2)
        f.dot(px, road, "path", 5)
        f.text(px, road - 30, t, "ink", 12.5, "middle", True)
        f.text(px, road - 13, f"{hz} Hz", "path", 12.5)
    f.dot(ear[0], ear[1], "done", 5.5)
    f.text(ear[0] + 12, ear[1] + 5, "listener, 20 m from the road", "done", 12.5, "start", True)
    ax = _panel(f, (72, 196, 520, 230), (-6, 6), (-30, 30), (1, 10), (-6, -4, -2, 0, 2, 4, 6), (-30, -20, -10, 0, 10, 20, 30))
    ax.label(-6, 30, "rate of the distance in metres a second", "ink", 13, "start", dx=6, dy=-12)
    ax.label(6, -30, "seconds after the nearest point", "ink", 12, "end", dy=33)
    for a, colour in ((80, "done"), (20, "path"), (5, "warn")):
        ax.plot(lambda t, a=a: 625 * t / math.sqrt(a * a + 625 * t * t), colour, 3)
    ax.label(0.6, 24.3, "5 m", "warn", 12.5, "start", dx=0, dy=-9, bold=True)
    ax.label(1.0, 19.5, "20 m", "path", 12.5, "start", dx=12, dy=17, bold=True)
    ax.label(3.0, 18.8, "80 m", "done", 12.5, "start", dx=10, dy=18, bold=True)
    return f


@figure("ch-power")
def _():
    f = Fig(660, 330, "Two panels. Left panel: the acceleration of the car in metres a second squared against its speed from 0 to 200 kilometres an hour. Up to 34 kilometres an hour it is level at 8, the limit of the tyres. From there it falls along a curve: 5.4 at 50, 2.7 at 100 and 1.8 at 150 kilometres an hour. Right panel: power in kilowatts against the speed from 0 to 160 kilometres an hour. The power of the motor is a level line at 150. The power that the brakes take out is a straight line through the origin that reaches 320 at 72 and 640 at 144 kilometres an hour. The two lines cross at 34 kilometres an hour.")
    le = _panel(f, (64, 50, 240, 220), (0, 200), (0, 10), (50, 2), (0, 50, 100, 150, 200), (0, 2, 4, 6, 8, 10))
    ri = _panel(f, (392, 50, 240, 220), (0, 160), (0, 700), (40, 100), (0, 40, 80, 120, 160), (0, 200, 400, 600))
    le.label(0, 10, "acceleration in m/s²", "ink", 13, "start", dx=4, dy=-14)
    ri.label(0, 700, "power in kilowatts", "ink", 13, "start", dx=4, dy=-14)
    le.label(200, 0, "speed in km/h", "ink", 12, "end", dy=33)
    ri.label(160, 0, "speed in km/h", "ink", 12, "end", dy=33)
    le.plot(lambda v: min(8.0, 75 / (v / 3.6)) if v > 0 else 8.0, "path", 3)
    le.seg(33.75, 0, 33.75, 8, "muted", 1.3, dash=True)
    le.label(33.75, 8, "grip of the tyres: 8", "ink", 12.5, "start", dx=-10, dy=-9)
    for v, a in ((50, 5.4), (100, 2.7), (150, 1.8)):
        le.dot(v, a, "path")
        le.label(v, a, _one(a), "path", 12.5, "start", dx=8, dy=-8, bold=True)
    ri.seg(0, 150, 160, 150, "path", 3)
    ri.plot(lambda v: 16 * v / 3.6, "warn", 3, domain=(0, 157.5))
    ri.dot(72, 320, "warn")
    ri.dot(144, 640, "warn")
    ri.label(72, 320, "320", "warn", 12.5, "end", dx=-8, dy=-6, bold=True)
    ri.label(144, 640, "640", "warn", 12.5, "end", dx=-8, dy=-6, bold=True)
    ri.label(100, 440, "brakes", "warn", 12.5, "start", dx=12, dy=14, bold=True)
    ri.label(160, 150, "motor: 150", "path", 12.5, "end", dx=-4, dy=-9, bold=True)
    return f


@figure("ch-copies")
def _():
    f = Fig(660, 350, "Two panels. Left panel: the curve of one copy, the tone that comes out against the tone that goes in, both from 0 to 1. The curve is shaped like the letter S: it lies below the dashed diagonal for tones below 0.5 and above it for tones above 0.5, and it is flat near 0 and near 1. A staircase starts at the tone 0.3 and steps down along the curve to 0.216, 0.12 and 0.04. At the three landings the slopes of the curve are 1.26, 1.02 and 0.63. Right panel: the factor by which a small difference of tone has been multiplied, against the number of copies from 1 to 6. The true factor is 1.26, 1.28, 0.81, 0.19, 0.01 and 0. The power of 1.26 rises instead: 1.26, 1.59, 2, 2.52, 3.18 and 4.")
    le = _panel(f, (56, 50, 250, 250), (0, 1), (0, 1), (0.2, 0.2), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 0.2, 0.4, 0.6, 0.8, 1), _one)
    ri = _panel(f, (392, 50, 240, 250), (0.5, 6.5), (0, 4.5), (1, 1), (1, 2, 3, 4, 5, 6), (0, 1, 2, 3, 4))
    le.label(0, 1, "tone out against tone in", "ink", 13, "start", dx=4, dy=-14)
    ri.label(0.5, 4.5, "factor for a small difference", "ink", 13, "start", dx=4, dy=-14)
    ri.label(6.5, 0, "copies", "ink", 12, "end", dy=33)
    le.seg(0, 0, 1, 1, "muted", 1.3, dash=True)
    le.plot(_copy_curve, "path", 3)
    x = 0.3
    le.seg(x, 0, x, _copy_curve(x), "done", 1.6)
    for landing in range(3):
        y = _copy_curve(x)
        le.dot(x, y, "done")
        le.seg(x, y, y, y, "done", 1.6)
        if landing < 2:
            le.seg(y, y, y, _copy_curve(y), "done", 1.6)
        x = y
    le.label(0.44, 0.2, "slopes at the landings:", "done", 12.5, "start", bold=True)
    le.label(0.44, 0.2, "1.26, then 1.02, then 0.63", "done", 12.5, "start", dy=17, bold=True)
    true, power = [], []
    for n in range(1, 7):
        value, product = 0.3, 1.0
        for _ in range(n):
            product *= 6 * value * (1 - value)
            value = _copy_curve(value)
        true.append((n, product))
        power.append((n, 1.26**n))
    for points, colour in ((power, "warn"), (true, "path")):
        for (a, b), (c, d) in zip(points, points[1:]):
            ri.seg(a, b, c, d, colour, 2.4)
        for a, b in points:
            ri.dot(a, b, colour)
    ri.label(4, 2.52, "1.26 to the power *n*", "warn", 12.5, "end", dx=-12, dy=-12, bold=True)
    ri.label(3, 0.81, "true factor", "path", 12.5, "end", dx=-4, dy=24, bold=True)
    return f


@figure("ch-inverse")
def _():
    f = Fig(660, 410, "A square picture with both axes from minus 1 to 4. One curve, x cubed plus x, rises steeply through the origin and through the point 1, 2, where a piece of its tangent is labelled slope 4. A second curve, the function that undoes it, is the mirror image of the first in the dashed diagonal: it rises slowly through the origin and through the point 2, 1, where a piece of its tangent is labelled slope one quarter.")
    ax = _panel(f, (160, 34, 330, 330), (-1, 4), (-1, 4), (1, 1), (-1, 0, 1, 2, 3, 4), (-1, 0, 1, 2, 3, 4))
    ax.seg(-1, -1, 4, 4, "muted", 1.3, dash=True)
    ax.plot(lambda x: x**3 + x, "path", 3)
    ax.plot(_undo_cubic, "done", 3)
    ax.seg(0.7, 0.8, 1.4, 3.6, "path", 1.5)
    ax.seg(0.8, 0.7, 3.6, 1.4, "done", 1.5)
    ax.dot(1, 2, "path")
    ax.dot(2, 1, "done")
    ax.label(1, 2, "slope 4", "path", 12.5, "end", dx=-10, dy=-2, bold=True)
    ax.label(2, 1, "slope ¼", "done", 12.5, "start", dx=4, dy=20, bold=True)
    ax.label(1.3, 3.5, "*x*³ + *x*", "path", 13, "end", dx=-12, dy=0, bold=True)
    ax.label(3.9, 1.4, "undoes it", "done", 13, "end", dx=0, dy=-12, bold=True)
    return f


@figure("ch-bump")
def _():
    f = Fig(660, 410, "Two pictures, one above the other, both along the road from 1.5 metres before the middle of the bump to 1.5 metres past it. Above: the height of the road. It is flat at 0, rises smoothly from the foot at minus 1 metre to the top of 0.1 metres in the middle, and comes down smoothly to the other foot at 1 metre. Below: the bend of the profile. It is 0 on the flat road, jumps to 0.8 at each foot, falls along a parabola to minus 0.4 at the top, and passes through 0 about 0.58 metres on each side of the middle.")
    top = _panel(f, (72, 44, 520, 100), (-1.5, 1.5), (0, 0.12), (0.5, 0.04), (), (0, 0.04, 0.08, 0.12), _two)
    low = _panel(f, (72, 206, 520, 160), (-1.5, 1.5), (-0.8, 1), (0.5, 0.2), (-1.5, -1, -0.5, 0, 0.5, 1, 1.5), (-0.4, 0, 0.4, 0.8), _one)
    top.label(-1.5, 0.12, "height of the road in metres", "ink", 13, "start", dx=6, dy=-12)
    low.label(-1.5, 1, "bend *H*″ of the profile", "ink", 13, "start", dx=6, dy=-12)
    low.label(1.5, -0.8, "metres along the road", "ink", 12, "end", dy=33)
    top.plot(lambda x: 0.1 * (1 - x * x) ** 2 if abs(x) < 1 else 0.0, "path", 3)
    top.dot(0, 0.1, "path")
    top.label(0, 0.1, "top: 0.1", "path", 12.5, "start", dx=10, dy=-9, bold=True)
    low.seg(-1.5, 0, -1, 0, "done", 3)
    low.seg(1, 0, 1.5, 0, "done", 3)
    low.plot(lambda x: -0.4 + 1.2 * x * x, "done", 3, domain=(-1, 1))
    for x in (-1, 1):
        low.dot(x, 0, "done", hollow=True)
        low.dot(x, 0.8, "done")
    low.dot(0, -0.4, "done")
    low.label(0, -0.4, "−0.4 at the top", "done", 12.5, "start", dx=10, dy=20, bold=True)
    low.label(1, 0.8, "0.8 at the foot", "done", 12.5, "start", dx=10, dy=4, bold=True)
    return f


@figure("ch-unit")
def _():
    f = Fig(660, 350, "Two panels. Left panel: the product of the rates against the number of steps from 0 to 20, on a vertical scale whose marks run from one millionth to 10,000 in steps of a factor of 100. For the start 0.5 the line stays near 1 for two steps and then falls steadily, below one millionth after 13 steps. For the start 0.001 the line rises steadily to 653 after 10 steps, turns, and falls just as steadily to 0.005 after 20 steps. Right panel: the state after 3, 6 and 12 steps against the start from minus 1 to 1. After 3 steps the curve is a gentle S through the origin. After 6 steps it is nearly level at minus 1.7 for negative starts and at 1.7 for positive starts, with a steep piece through the origin. After 12 steps it is a step: level at minus 1.73 on the left, level at 1.73 on the right, and almost vertical at 0.")
    le = _panel(f, (84, 50, 226, 240), (0, 20), (-6, 4), (5, 1), (0, 5, 10, 15, 20), ())
    ri = _panel(f, (392, 50, 240, 240), (-1, 1), (-2, 2), (0.5, 1), (-1, -0.5, 0, 0.5, 1), (-2, -1, 0, 1, 2))
    for k, text in ((-6, "0.000001"), (-4, "0.0001"), (-2, "0.01"), (0, "1"), (2, "100"), (4, "10,000")):
        f.text(le.x - 8, le.Y(k), text, "muted", 11, "end")
    le.label(0, 4, "product of the rates", "ink", 13, "start", dx=4, dy=-14)
    ri.label(-1, 2, "state reached", "ink", 13, "start", dx=4, dy=-14)
    le.label(20, -6, "steps", "ink", 12, "end", dy=33)
    ri.label(1, -2, "start", "ink", 12, "end", dy=33)

    def logs(start):
        values = [math.log10(_squash_run(start, n)[1]) for n in range(0, 21)]

        def fn(x):
            i = min(int(x), 19)
            return values[i] + (x - i) * (values[i + 1] - values[i])

        return fn

    le.plot(logs(0.5), "done", 3)
    le.plot(logs(0.001), "warn", 3)
    le.dot(10, math.log10(_squash_run(0.001, 10)[1]), "warn")
    le.label(10, 2.82, "653", "warn", 12.5, "middle", dx=0, dy=-10, bold=True)
    le.label(15.3, 1.3, "start 0.001", "warn", 12.5, "start", bold=True)
    le.label(6, -2, "start 0.5", "done", 12.5, "end", dx=-10, dy=6, bold=True)
    for steps, colour in ((3, "compare"), (6, "path"), (12, "done")):
        ri.plot(lambda x, steps=steps: _squash_run(x, steps)[0], colour, 2.6, samples=800)
    for i, (text, colour) in enumerate((("after 3 steps", "compare"), ("after 6 steps", "path"), ("after 12 steps", "done"))):
        ri.label(0.18, -0.5 - 0.42 * i, text, colour, 12.5, "start", bold=True)
    return f


# -- 9.6 exponentials and logarithms -------------------------------------------


def _pot(t, floor=0.0):
    """Pressure in the vacuum pot in millibars after t seconds."""
    return floor + (1000 - floor) * math.exp(-t / 20)


def _tablet(t, front=8.0, out=0.15, into=1.2):
    """Level of the drug in milligrams per litre t hours after the tablet."""
    return front * (math.exp(-out * t) - math.exp(-into * t))


def _sig(x):
    return 1 / (1 + math.exp(-x))


def _pumpkin(t):
    return 600 * _sig((t - 45) / 8)


@figure("dexp-pot")
def _():
    f = Fig(660, 350, "The pressure in the pot in millibars against the time from 0 to 100 seconds. The curve starts at 1,000, passes 607 after 10 seconds and 368 after 20, and flattens towards zero. It reaches 30 millibars after 70 seconds. A straight line through the first two readings falls much faster and reaches 30 millibars after 25 seconds. A dashed level line marks 30 millibars.")
    ax = Axes(f, (86, 40, 500, 262), (0, 100), (0, 1100), grid=(10, 200), ticks=(10, 200), xname="", yname="", fmt=_thousands)
    ax.label(0, 1100, "millibars", "ink", 13, "start", dx=10, dy=-12)
    ax.label(100, 0, "seconds", "ink", 13, "end", dy=33)
    ax.seg(0, 30, 100, 30, "muted", 1.3, dash=True)
    ax.seg(0, 1000, 25.41, 0, "warn", 2)
    ax.plot(_pot, "path", 3)
    for t in (0, 10):
        ax.dot(t, _pot(t), "ink")
    ax.dot(24.65, 30, "warn")
    ax.dot(70.13, 30, "path")
    ax.label(10, _pot(10), "607 after 10 s", "ink", 12.5, "start", dx=12, dy=-4)
    ax.label(30, 470, "the friend's line: 30 millibars after 25 s", "warn", 12.5, "start", bold=True)
    ax.label(70.13, 30, "the gauge: 30 millibars after 70 s", "path", 12.5, "middle", dy=-34, bold=True)
    return f


@figure("dexp-own")
def _():
    f = Fig(660, 380, "The curve of e to the x from minus 3 to 2.2, rising from almost zero through the height 1 at 0, 2.72 at 1 and 7.39 at 2. At each of these three points a straight tangent line is drawn, with a dashed vertical line from the point down to the axis. The tangent at 0 meets the axis at minus 1, the tangent at 1 meets it at 0, and the tangent at 2 meets it at 1. Under the axis each run from the meeting point to the foot of the dashed line is marked with the length 1.")
    ax = _panel(f, (70, 30, 530, 300), (-3.2, 2.6), (-1.4, 9), (1, 1), (-3, -2, -1, 0, 1, 2), (0, 2, 4, 6, 8))
    ax.plot(math.exp, "path", 3, domain=(-3.2, 2.2))
    for a, colour in ((0, "done"), (1, "compare"), (2, "warn")):
        h = math.exp(a)
        ax.seg(a - 1.25, -0.25 * h, a + 0.22, 1.22 * h, colour, 1.8)
        ax.seg(a, 0, a, h, "muted", 1.2, dash=True)
        ax.dot(a, h, colour)
        ax.dot(a - 1, 0, colour, hollow=True)
        ax.seg(a - 0.94, -0.75, a - 0.06, -0.75, colour, 2)
        ax.label(a - 0.5, -0.75, "1", colour, 12.5, "middle", dy=16, bold=True)
    ax.label(0, 1, "height 1, slope 1", "done", 12.5, "end", dx=-12, dy=-6, bold=True)
    ax.label(-0.15, math.e, "height 2.72, slope 2.72", "compare", 12.5, "end", dy=4, bold=True)
    ax.label(2, math.exp(2), "height 7.39, slope 7.39", "warn", 12.5, "end", dx=-12, dy=-6, bold=True)
    return f


@figure("dexp-tau")
def _():
    f = Fig(660, 350, "The pressure in the pot against the time from 0 to 100 seconds, falling from 1,000 millibars. Three straight tangent lines touch the curve at 0, 20 and 40 seconds, at the heights 1,000, 368 and 135. The first reaches zero at 20 seconds, the second at 40 seconds and the third at 60 seconds. Each tangent runs 20 seconds from its touching point to the axis.")
    ax = Axes(f, (86, 40, 500, 262), (0, 100), (0, 1100), grid=(10, 200), ticks=(10, 200), xname="", yname="", fmt=_thousands)
    ax.label(0, 1100, "millibars", "ink", 13, "start", dx=10, dy=-12)
    ax.label(100, 0, "seconds", "ink", 13, "end", dy=33)
    ax.plot(_pot, "path", 3)
    for t0, colour, text, dx, dy in ((0, "done", "touches at 0, lands at 20", 14, -2), (20, "compare", "touches at 20, lands at 40", 14, -6), (40, "warn", "touches at 40, lands at 60", 12, -10)):
        ax.seg(t0, _pot(t0), t0 + 20, 0, colour, 2)
        ax.dot(t0, _pot(t0), colour)
        ax.dot(t0 + 20, 0, colour, hollow=True)
        ax.label(t0 + 5, _pot(t0) * 0.75, text, colour, 12.5, "start", dx=dx, dy=dy, bold=True)
    return f


@figure("dexp-mirror")
def _():
    f = Fig(660, 430, "Two curves and a dashed diagonal line through the origin. The exponential curve rises through the point (0, 1) and climbs steeply to the upper left of the diagonal. The logarithm rises through the point (1, 0) and flattens to the lower right of it. Each curve is the mirror image of the other in the diagonal. A tangent with the slope 2 touches the exponential at the point (0.69, 2). A tangent with the slope one half touches the logarithm at the point (2, 0.69). The two tangents are mirror images as well.")
    ax = Axes(f, (150, 26, 360, 360), (-2.5, 4.5), (-2.5, 4.5), grid=(1, 1), ticks=(1, 1), xname="", yname="")
    ax.seg(-2.4, -2.4, 4.4, 4.4, "muted", 1.3, dash=True)
    ax.plot(math.exp, "path", 3, domain=(-2.5, 1.5))
    ax.plot(math.log, "done", 3, domain=(0.085, 4.5))
    k = math.log(2)
    ax.seg(k - 0.9, 2 - 1.8, k + 0.9, 2 + 1.8, "path", 1.6)
    ax.seg(2 - 1.8, k - 0.9, 2 + 1.8, k + 0.9, "done", 1.6)
    ax.dot(k, 2, "path")
    ax.dot(2, k, "done")
    ax.label(-0.3, 2.5, "slope 2", "path", 12.5, "end", dy=4, bold=True)
    ax.label(2, k, "slope ½", "done", 12.5, "start", dx=6, dy=20, bold=True)
    ax.label(1.5, 4.2, "exponential", "path", 12.5, "start", dx=8, dy=0, bold=True)
    ax.label(4.4, 1.48, "logarithm", "done", 12.5, "end", dx=0, dy=-12, bold=True)
    ax.label(3.6, 3.6, "*y* = *x*", "muted", 12.5, "start", dx=8, dy=10)
    return f


@figure("dexp-pumpkin")
def _():
    f = Fig(660, 340, "Two panels with the days from 20 to 70 along the bottom. Left panel: the weight of the pumpkin in kilograms, with six dots at 25, 80, 209, 391, 520 and 575 kilograms. The curve through them is S-shaped, flat at first, steepest near day 45, and flat again at the end. Right panel: the logarithm of the weight, with dots at 3.23, 4.38, 5.34, 5.97, 6.25 and 6.35. This curve is steepest at the start and flattens all the way.")
    le = _panel(f, (64, 50, 240, 226), (20, 70), (0, 600), (10, 100), (20, 30, 40, 50, 60, 70), (0, 200, 400, 600))
    ri = _panel(f, (392, 50, 240, 226), (20, 70), (3, 6.5), (10, 0.5), (20, 30, 40, 50, 60, 70), (3, 4, 5, 6))
    le.label(20, 600, "weight in kilograms", "ink", 13, "start", dx=4, dy=-14)
    ri.label(20, 6.5, "ln of the weight", "ink", 13, "start", dx=4, dy=-14)
    le.label(70, 0, "day", "ink", 12, "end", dy=33)
    ri.label(70, 3, "day", "ink", 12, "end", dy=33)
    le.plot(_pumpkin, "path", 3)
    ri.plot(lambda t: math.log(_pumpkin(t)), "done", 3)
    for t in (20, 30, 40, 50, 60, 70):
        le.dot(t, _pumpkin(t), "path")
        ri.dot(t, math.log(_pumpkin(t)), "done")
    le.seg(45, 0, 45, 300, "muted", 1.3, dash=True)
    le.label(47, 130, "steepest near day 45", "path", 12.5, "start", bold=True)
    ri.label(30, math.log(_pumpkin(30)), "steepest at the start", "done", 12.5, "start", dx=14, dy=22, bold=True)
    return f


@figure("dexp-xx")
def _():
    f = Fig(660, 350, "The curve of x to the power x for x from 0 to 2. It starts near the height 1 at the left edge, where an open circle marks the point that it approaches. It dips to its lowest point, 0.692, at x = 0.368, rises through the point (1, 1) and reaches 4 at x = 2, where it is still getting steeper.")
    ax = Axes(f, (86, 36, 500, 266), (0, 2.1), (0, 4.4), grid=(0.5, 1), ticks=(0.5, 1), xname="", yname="")
    ax.plot(lambda x: x ** x, "path", 3, domain=(0.0005, 2))
    lo = 1 / math.e
    ax.seg(lo, 0, lo, lo ** lo, "muted", 1.3, dash=True)
    ax.dot(0, 1, "path", hollow=True)
    ax.dot(lo, lo ** lo, "done")
    ax.dot(1, 1, "ink")
    ax.dot(2, 4, "ink")
    ax.label(lo, lo ** lo, "lowest: 0.692 at 0.368", "done", 12.5, "start", dx=10, dy=22, bold=True)
    ax.label(1, 1, "(1, 1)", "ink", 12.5, "start", dx=10, dy=14)
    ax.label(2, 4, "(2, 4)", "ink", 12.5, "end", dx=-12, dy=-2)
    ax.label(0, 1, "towards 1", "path", 12.5, "start", dx=10, dy=-12)
    return f


@figure("dexp-shapes")
def _():
    f = Fig(660, 340, "Two panels. Left panel: the bell curve, a solid hill that is 1 high at x = 0 and falls to almost zero at minus 3 and 3. Its derivative is drawn dashed: positive on the left with a top of 0.61 at minus 1, zero at x = 0, and negative on the right with a bottom of minus 0.61 at 1. Right panel: the pulse, a solid curve that starts at zero, rises to its top of 0.37 at x = 1 and dies away towards 6. Its derivative, dashed, starts at 1, crosses zero at x = 1, dips to minus 0.14 at x = 2 and returns towards zero.")
    le = _panel(f, (64, 50, 240, 226), (-3, 3), (-0.8, 1.2), (1, 0.4), (-3, -2, -1, 0, 1, 2, 3), (-0.8, -0.4, 0, 0.4, 0.8, 1.2))
    ri = _panel(f, (392, 50, 240, 226), (0, 6), (-0.4, 1.2), (1, 0.4), (0, 1, 2, 3, 4, 5, 6), (-0.4, 0, 0.4, 0.8, 1.2))
    le.label(-3, 1.2, "the bell", "ink", 13, "start", dx=4, dy=-14)
    ri.label(0, 1.2, "the pulse", "ink", 13, "start", dx=4, dy=-14)
    le.plot(lambda x: -x * math.exp(-x * x / 2), "compare", 2.2, dash=True)
    le.plot(lambda x: math.exp(-x * x / 2), "path", 3)
    ri.plot(lambda x: (1 - x) * math.exp(-x), "compare", 2.2, dash=True)
    ri.plot(lambda x: x * math.exp(-x), "path", 3)
    le.dot(0, 1, "path")
    ri.dot(1, math.exp(-1), "path")
    ri.dot(1, 0, "compare")
    le.dot(0, 0, "compare")
    le.label(-1, 0.607, "its slope", "compare", 12.5, "end", dx=-10, dy=-8, bold=True)
    ri.label(2.2, 0.26, "top at 1", "path", 12.5, "start", dx=6, dy=-22, bold=True)
    ri.label(0.4, 0.75, "its slope", "compare", 12.5, "start", dx=12, dy=-6, bold=True)
    return f


@figure("dexp-sigmoid")
def _():
    f = Fig(660, 340, "Two panels. Left panel: the sigmoid for x from minus 6 to 6, a solid S-shaped curve that rises from almost 0 through one half at x = 0 to almost 1. Its slope is drawn dashed: a low hill with its top of one quarter at x = 0, almost zero beyond minus 5 and 5. Right panel: the softplus for x from minus 5 to 5, a solid curve that lies almost on zero on the far left, passes 0.69 at x = 0 and runs along the diagonal line on the right. A dashed line with a corner at the origin, level on the left and the diagonal on the right, is drawn for comparison.")
    le = _panel(f, (64, 50, 240, 226), (-6, 6), (0, 1.1), (2, 0.25), (-6, -4, -2, 0, 2, 4, 6), (0, 0.25, 0.5, 0.75, 1))
    ri = _panel(f, (392, 50, 240, 226), (-5, 5), (0, 5.2), (1, 1), (-4, -2, 0, 2, 4), (0, 1, 2, 3, 4, 5))
    le.label(-6, 1.1, "the sigmoid", "ink", 13, "start", dx=4, dy=-14)
    ri.label(-5, 5.2, "the softplus", "ink", 13, "start", dx=4, dy=-14)
    le.plot(lambda x: _sig(x) * (1 - _sig(x)), "compare", 2.2, dash=True)
    le.plot(_sig, "path", 3)
    le.dot(0, 0.5, "path")
    le.dot(0, 0.25, "compare")
    le.label(0, 0.25, "slope: at most ¼", "compare", 12.5, "start", dx=12, dy=-6, bold=True)
    ri.seg(-5, 0, 0, 0, "muted", 1.6, dash=True)
    ri.seg(0, 0, 5, 5, "muted", 1.6, dash=True)
    ri.plot(lambda x: math.log(1 + math.exp(x)), "path", 3)
    ri.dot(0, math.log(2), "path")
    ri.label(0, math.log(2), "0.69", "path", 12.5, "end", dx=-10, dy=-8, bold=True)
    ri.label(-4.6, 1.2, "slope near 0", "ink", 12.5, "start")
    ri.label(2.7, 1.5, "slope near 1", "ink", 12.5, "start")
    return f


@figure("dexp-tablet")
def _():
    f = Fig(660, 340, "Two panels with the hours after the tablet from 0 to 24 along the bottom. Left panel: the level of the drug in milligrams per litre. The solid curve rises steeply to its top of 5.2 after 2 hours and falls to 1.3 after 12 hours and 0.2 after 24. A dashed curve, the fraction of lesson 9.2, has its top of 5 at 2 hours as well and falls much more slowly, to 0.8 after 24 hours. Right panel: the logarithm of the level. The curve rises to 1.65 at 2 hours, bends over, and from about 6 hours on runs along a dashed straight line that falls from 2.08 at the left edge to minus 1.52 at 24 hours.")
    le = _panel(f, (64, 50, 240, 226), (0, 24), (0, 6), (4, 1), (0, 4, 8, 12, 16, 20, 24), (0, 1, 2, 3, 4, 5, 6))
    ri = _panel(f, (392, 50, 240, 226), (0, 24), (-2, 2.5), (4, 0.5), (0, 4, 8, 12, 16, 20, 24), (-2, -1, 0, 1, 2))
    le.label(0, 6, "level in mg/L", "ink", 13, "start", dx=4, dy=-14)
    ri.label(0, 2.5, "ln of the level", "ink", 13, "start", dx=4, dy=-14)
    le.label(24, 0, "hours", "ink", 12, "end", dy=33)
    ri.label(24, -2, "hours", "ink", 12, "end", dy=33)
    le.plot(lambda t: 20 * t / (t * t + 4), "compare", 2.2, dash=True)
    le.plot(_tablet, "path", 3)
    le.dot(1.98, _tablet(1.98), "path")
    le.label(1.98, _tablet(1.98), "5.20 after 1.98 h", "path", 12.5, "start", dx=10, dy=-6, bold=True)
    le.label(15, 1.25, "lesson 9.2", "compare", 12.5, "start", dx=4, dy=-10, bold=True)
    ri.seg(0, math.log(8), 24, math.log(8) - 3.6, "compare", 1.8, dash=True)
    ri.plot(lambda t: math.log(_tablet(t)), "path", 3, domain=(0.08, 24))
    ri.label(9, 1.3, "tail: slope −0.15", "compare", 12.5, "start", bold=True)
    return f


@figure("dexp-likelihood")
def _():
    top = math.exp(5 * math.log(0.001) - 5)
    f = Fig(660, 470, "Two panels, one above the other, with the failure rate from 0.2 to 3 failures in a thousand hours along the bottom. Upper panel: the likelihood as a share of its largest value. It is a lopsided hill that rises steeply from 0.02 at the left edge to its top at 1 failure in a thousand hours and falls more slowly to 0.01 at the right edge. Lower panel: the logarithm of the likelihood, a much broader and gentler hill from minus 43.6 at the left edge over minus 39.5 at the top to minus 44.1 at the right edge. A dashed vertical line through both panels shows that the two tops are at the same failure rate.")
    up = _panel(f, (96, 44, 500, 170), (0.2, 3), (0, 1.1), (0.2, 0.25), (), (0, 0.5, 1))
    lo = _panel(f, (96, 252, 500, 170), (0.2, 3), (-45, -39), (0.2, 1), (0.2, 0.6, 1, 1.4, 1.8, 2.2, 2.6, 3), (-45, -43, -41, -39))
    up.label(0.2, 1.1, "likelihood, as a share of its largest value", "ink", 13, "start", dx=4, dy=-12)
    lo.label(0.2, -39, "ln of the likelihood", "ink", 13, "start", dx=4, dy=-12)
    lo.label(3, -45, "failures in a thousand hours", "ink", 12, "end", dy=33)
    up.plot(lambda k: math.exp(5 * math.log(k / 1000) - 5 * k) / top, "path", 3)
    lo.plot(lambda k: 5 * math.log(k / 1000) - 5 * k, "done", 3)
    f.line(up.X(1), up.y, up.X(1), lo.y + lo.h, "muted", 1.3, dash=True)
    up.dot(1, 1, "path")
    lo.dot(1, 5 * math.log(0.001) - 5, "done")
    up.label(1.25, 1, "top at 1", "path", 12.5, "start", dy=-2, bold=True)
    lo.label(1, -39.54, "top at 1", "done", 12.5, "start", dx=12, dy=22, bold=True)
    return f


@figure("dexp-leak")
def _():
    shown = ((0, 1000), (40, 139), (80, 22.2), (120, 6.47), (160, 4.33), (200, 4.05))
    f = Fig(660, 340, "Two panels with the time from 0 to 200 seconds along the bottom. Left panel: the logarithm of the pressure, with six dots. The curve starts at 6.9 and falls along a dashed straight line at first. From about 80 seconds on it bends away from the line and settles on a dashed level line at 1.39, which is the logarithm of 4. The dashed straight line goes on down and reaches 0 at 138 seconds. Right panel: the logarithm of the pressure above 4 millibars, with six dots. They lie on one straight line that falls from 6.9 at the start to minus 3.1 at 200 seconds.")
    le = _panel(f, (64, 50, 240, 226), (0, 200), (0, 7.5), (40, 1), (0, 40, 80, 120, 160, 200), (0, 1, 2, 3, 4, 5, 6, 7))
    ri = _panel(f, (392, 50, 240, 226), (0, 200), (-4, 8), (40, 2), (0, 40, 80, 120, 160, 200), (-4, -2, 0, 2, 4, 6, 8))
    le.label(0, 7.5, "ln of the pressure", "ink", 13, "start", dx=4, dy=-14)
    ri.label(0, 8, "ln of the pressure above 4", "ink", 13, "start", dx=4, dy=-14)
    le.label(200, 0, "seconds", "ink", 12, "end", dy=33)
    ri.label(200, -4, "seconds", "ink", 12, "end", dy=33)
    le.seg(0, math.log(1000), 138.1, 0, "compare", 1.8, dash=True)
    le.seg(0, math.log(4), 200, math.log(4), "muted", 1.3, dash=True)
    le.plot(lambda t: math.log(_pot(t, 4)), "path", 3)
    ri.plot(lambda t: math.log(996) - t / 20, "done", 3)
    for t, p in shown:
        le.dot(t, math.log(p), "path")
        ri.dot(t, math.log(p - 4), "done")
    le.label(200, math.log(4), "ln 4", "muted", 12.5, "end", dx=-4, dy=-8)
    le.label(60, 3.9, "tight pot", "compare", 12.5, "end", dx=-14, dy=24, bold=True)
    le.label(110, 2.2, "this run", "path", 12.5, "start", dx=8, dy=-12, bold=True)
    ri.label(100, 1.9, "slope −0.05", "done", 12.5, "start", dx=12, dy=-8, bold=True)
    return f


def _gompertz_alive(age):
    b = math.log(2) / 8
    return math.exp(-(0.001 / b) * (math.exp(b * (age - 30)) - 1))


def _gompertz_deaths(age):
    return 0.001 * 2 ** ((age - 30) / 8) * _gompertz_alive(age)


@figure("dexp-gompertz")
def _():
    f = Fig(660, 470, "Two panels, one above the other, with the age from 30 to 110 years along the bottom. Upper panel: the share of the starting group that is still alive. It stays near 1 until about 50, is 0.95 at 50 and 0.7 at 70, falls most steeply near 80, where it is 0.42, and is almost zero by 100. Lower panel: the deaths in each year of age as a share of the starting group. The curve rises slowly at first, then faster, to its top of 0.032 at the age of 81.5, and falls steeply to almost zero by 100. A dashed vertical line through both panels marks the age of 81.5.")
    up = _panel(f, (96, 44, 500, 170), (30, 110), (0, 1.1), (10, 0.25), (), (0, 0.5, 1))
    lo = _panel(f, (96, 252, 500, 170), (30, 110), (0, 0.04), (10, 0.01), (30, 40, 50, 60, 70, 80, 90, 100, 110), (0, 0.01, 0.02, 0.03, 0.04))
    up.label(30, 1.1, "share still alive", "ink", 13, "start", dx=4, dy=-12)
    lo.label(30, 0.04, "deaths in a year of age, as a share of the group", "ink", 13, "start", dx=4, dy=-12)
    lo.label(110, 0, "age in years", "ink", 12, "end", dy=33)
    up.plot(_gompertz_alive, "path", 3)
    lo.plot(_gompertz_deaths, "warn", 3)
    f.line(up.X(81.5), up.y, up.X(81.5), lo.y + lo.h, "muted", 1.3, dash=True)
    up.dot(81.5, _gompertz_alive(81.5), "path")
    lo.dot(81.5, _gompertz_deaths(81.5), "warn")
    up.label(81.5, _gompertz_alive(81.5), "0.37 alive at 81.5", "path", 12.5, "start", dx=12, dy=-4, bold=True)
    lo.label(86, _gompertz_deaths(81.5), "top: 0.032 at 81.5", "warn", 12.5, "start", dy=-2, bold=True)
    return f


@figure("dexp-gan")
def _():
    f = Fig(660, 360, "Two curves against the score that the discriminator gives to a fake, from minus 6 to 6. The curve of ln(1 − D) lies almost on zero for scores below minus 3, bends downwards around a score of 0, where it is minus 0.69, and falls along a straight line with the slope minus 1 for positive scores, to minus 6 at the right edge. The curve of ln D is its mirror image: it rises along a straight line with the slope 1 from minus 6 at the left edge, bends around a score of 0, and lies almost on zero for scores above 3. The two curves cross at the score 0.")
    ax = Axes(f, (86, 36, 500, 276), (-6.5, 6.5), (-6.6, 0.8), grid=(1, 1), ticks=(2, 1), xname="", yname="")
    ax.label(6.5, 0, "score *s*", "ink", 13, "end", dy=-10)
    ax.plot(lambda s: math.log(1 - _sig(s)), "warn", 3, domain=(-6.5, 6))
    ax.plot(lambda s: math.log(_sig(s)), "done", 3, domain=(-6, 6.5))
    ax.dot(-4, math.log(1 - _sig(-4)), "warn")
    ax.dot(-4, math.log(_sig(-4)), "done")
    ax.label(-5.9, -1.15, "ln(1 − *D*): rate −0.018", "warn", 12.5, "start", bold=True)
    ax.label(-4, math.log(_sig(-4)), "ln *D*: rate 0.982", "done", 12.5, "start", dx=14, dy=8, bold=True)
    ax.label(-5.6, -2.6, "fake rejected", "ink", 12.5, "start")
    ax.label(5.9, -2.6, "fake accepted", "ink", 12.5, "end")
    return f


# -- 9.7 trigonometric, inverse and hyperbolic functions ---------------------------

_SWELL = 2 * math.pi / 10


def _pi_labels(ax, items, dy=14):
    """Tick labels such as π/2 along the lower edge of a box."""
    for v, s in items:
        ax.f.text(ax.X(v), ax.y + ax.h + dy, s, "muted", 11)


def _lift(t):
    return 10 * (1 - math.exp(-2 * t) * (math.cos(10 * t) + 0.2 * math.sin(10 * t)))


def _turning(i, n=1.333):
    """The angle in degrees by which a raindrop turns a ray that goes in at i degrees."""
    return 180 + 2 * i - 4 * math.degrees(math.asin(math.sin(math.radians(i)) / n))


@figure("dtrig-deck")
def _():
    f = Fig(660, 330, "The height of a ship's deck in metres against the time from 0 to 20 seconds: a sine wave between minus 2 and 2 with a period of 10 seconds. Short tangent lines are drawn at nine moments. At 0, 10 and 20 seconds, where the wave crosses zero going up, the tangent rises steeply. At 5 and 15 seconds it falls as steeply. At the tops, 2.5 and 12.5 seconds, and at the bottoms, 7.5 and 17.5 seconds, the tangent is level.")
    ax = _panel(f, (70, 40, 540, 240), (0, 20), (-3, 3), (2.5, 1), (0, 5, 10, 15, 20), (-2, -1, 0, 1, 2))
    ax.label(0, 3, "height of the deck in metres", "ink", 13, "start", dx=6, dy=-14)
    ax.label(20, -3, "seconds", "ink", 12, "end", dy=33)
    wave = lambda t: 2 * math.sin(_SWELL * t)  # noqa: E731
    ax.plot(wave, "path", 3)
    for k in range(9):
        t = 2.5 * k
        m = 2 * _SWELL * math.cos(_SWELL * t)
        run = 1.1 if abs(m) < 0.1 else 1.5
        a, b = max(0, t - run), min(20, t + run)
        colour = "done" if abs(m) < 0.1 else "warn"
        ax.seg(a, wave(t) + m * (a - t), b, wave(t) + m * (b - t), colour, 2)
        ax.dot(t, wave(t), colour)
    ax.label(10, 0, "steepest: 1.26 m/s", "warn", 12.5, "start", dx=22, dy=16, bold=True)
    ax.label(12.5, 2, "level: the deck stands still", "done", 12.5, "middle", dy=-16, bold=True)
    return f


@figure("dtrig-circle")
def _():
    f = Fig(660, 420, "A circle of radius 1 with its centre at the crossing of two axes. A point on the circle stands at the angle t, about 30 degrees. An arrow, the radius, runs from the centre to the point. Its two parts are marked: cos t along the horizontal axis and sin t upwards. A second arrow of the same length, the velocity, starts at the point and stands at a right angle to the radius, pointing up and to the left. Its two parts are marked as well: sin t to the left and cos t upwards.")
    cx, cy, r, t = 230, 245, 140, math.radians(30)
    f.line(cx - r - 30, cy, cx + r + 40, cy, "ink", 1.2, arrow=True)
    f.line(cx, cy + r + 24, cx, cy - r - 40, "ink", 1.2, arrow=True)
    f.circle(cx, cy, r, "muted", None, 1.5)
    px, py = cx + r * math.cos(t), cy - r * math.sin(t)
    vx, vy = px - r * math.sin(t), py - r * math.cos(t)
    f.line(cx, cy, px, cy, "path", 1.4, dash=True)
    f.line(px, cy, px, py, "path", 1.4, dash=True)
    f.line(px, py, vx, py, "compare", 1.4, dash=True)
    f.line(vx, py, vx, vy, "compare", 1.4, dash=True)
    f.line(cx, cy, px, py, "path", 3, arrow=True)
    f.line(px, py, vx, vy, "compare", 3, arrow=True)
    f.arc(cx, cy, 40, 0, 30, "ink", 1.2)
    f.text(cx + 52, cy - 13, "*t*", "ink", 14)
    q = 13
    ux, uy = -math.cos(t), math.sin(t)
    wx, wy = -math.sin(t), -math.cos(t)
    f.poly([(px + q * ux, py + q * uy), (px + q * ux + q * wx, py + q * uy + q * wy), (px + q * wx, py + q * wy)], "ink", None, 1.1)
    f.dot(px, py, "ink")
    f.text((cx + px) / 2, cy + 16, "cos *t*", "path", 13)
    f.text(px + 10, (cy + py) / 2 + 8, "sin *t*", "path", 13, "start")
    f.text((px + vx) / 2 - 4, py - 12, "sin *t*", "compare", 13)
    f.text(vx - 10, (py + vy) / 2, "cos *t*", "compare", 13, "end")
    f.text(440, 160, "the radius", "path", 14, "start", bold=True)
    f.text(440, 182, "(cos *t*, sin *t*)", "path", 14, "start")
    f.text(440, 228, "the velocity", "compare", 14, "start", bold=True)
    f.text(440, 250, "(−sin *t*, cos *t*)", "compare", 14, "start")
    f.text(440, 296, "the same arrow,", "ink", 13, "start")
    f.text(440, 315, "a quarter turn ahead", "ink", 13, "start")
    return f


@figure("dtrig-slope")
def _():
    f = Fig(660, 450, "Two panels over the angles from 0 to 2 pi. Upper panel: one period of the sine, with short tangent lines at nine places a quarter of pi apart. The tangents rise at 45 degrees at 0 and at 2 pi, are level at the top and at the bottom, and fall at 45 degrees at pi. Lower panel: nine dots that show the slopes of those tangents, 1, 0.71, 0, minus 0.71, minus 1, minus 0.71, 0, 0.71 and 1, and through them the curve of the cosine.")
    ticks = ((0, "0"), (math.pi / 2, "π/2"), (math.pi, "π"), (1.5 * math.pi, "3π/2"), (2 * math.pi, "2π"))
    up = _panel(f, (70, 34, 540, 170), (-0.4, 6.7), (-1.4, 1.4), (math.pi / 2, 1), (), (-1, 0, 1))
    lo = _panel(f, (70, 250, 540, 170), (-0.4, 6.7), (-1.4, 1.4), (math.pi / 2, 1), (), (-1, 0, 1))
    _pi_labels(up, ticks)
    _pi_labels(lo, ticks)
    up.label(0, 1.4, "the sine", "ink", 13, "start", dx=12, dy=-12)
    lo.label(0, 1.4, "its slope at each place: the cosine", "ink", 13, "start", dx=12, dy=-12)
    up.plot(math.sin, "path", 3, domain=(0, 2 * math.pi))
    lo.plot(math.cos, "compare", 3, domain=(0, 2 * math.pi))
    for k in range(9):
        x = k * math.pi / 4
        m = math.cos(x)
        run = 0.42 / math.sqrt(1 + m * m)
        up.seg(x - run, math.sin(x) - m * run, x + run, math.sin(x) + m * run, "compare", 2)
        up.dot(x, math.sin(x), "path")
        lo.dot(x, m, "compare")
    return f


@figure("dtrig-three")
def _():
    f = Fig(660, 520, "Three panels over one period of ten seconds. Top: the height of the deck, a sine wave that starts at zero, has its top of 2 metres at 2.5 seconds and its bottom at 7.5 seconds. Middle: the speed, a cosine wave that starts at its top of 1.26 metres a second, is zero at 2.5 seconds and has its bottom at 5 seconds. Bottom: the acceleration, a sine wave upside down, with its bottom of minus 0.79 at 2.5 seconds and its top of 0.79 metres a second squared at 7.5 seconds. Dashed vertical lines at 2.5, 5 and 7.5 seconds run through all three panels.")
    rows = (
        ("height in metres", 34, (-3, 3), (-2, 0, 2), lambda t: 2 * math.sin(_SWELL * t), "path"),
        ("speed in metres a second", 198, (-1.9, 1.9), (-1, 0, 1), lambda t: 2 * _SWELL * math.cos(_SWELL * t), "compare"),
        ("acceleration in metres a second squared", 362, (-1.2, 1.2), (-0.5, 0, 0.5), lambda t: -2 * _SWELL ** 2 * math.sin(_SWELL * t), "warn"),
    )
    for title, top, yr, ys, fn, colour in rows:
        ax = _panel(f, (70, top, 540, 120), (0, 10), yr, (2.5, ys[2] - ys[1]), (0, 2.5, 5, 7.5, 10), ys, fmt=_one if yr[1] < 1.5 else show)
        ax.label(0, yr[1], title, "ink", 13, "start", dx=6, dy=-12)
        for t in (2.5, 5, 7.5):
            ax.seg(t, yr[0], t, yr[1], "muted", 1.2, dash=True)
        ax.plot(fn, colour, 3)
        if colour == "path":
            ax.dot(2.5, 2, colour)
            ax.label(2.5, 2, "top: 2.0", colour, 12.5, "start", dx=8, dy=-11, bold=True)
        elif colour == "compare":
            ax.dot(0, 2 * _SWELL, colour)
            ax.dot(10, 2 * _SWELL, colour)
            ax.label(0, 2 * _SWELL, "top: 1.26", colour, 12.5, "start", dx=10, dy=-11, bold=True)
        else:
            ax.dot(7.5, 2 * _SWELL ** 2, colour)
            ax.label(7.5, 2 * _SWELL ** 2, "top: 0.79", colour, 12.5, "start", dx=8, dy=-11, bold=True)
    f.text(272, 502, "seconds", "ink", 12)
    return f


@figure("dtrig-tan")
def _():
    f = Fig(660, 450, "Two panels over the angles from minus 1.45 to 1.45 radians. Upper panel: one piece of the tangent, rising from far below on the left through zero to far above on the right, with three straight tangent lines at minus 1, 0 and 1. The one at 0 has the slope 1 and the other two the slope 3.43. Lower panel: the slope of the tangent at every place, a valley-shaped curve with its lowest value 1 at the angle 0, the value 3.43 at minus 1 and at 1, and rising steeply out of the panel towards both edges.")
    up = _panel(f, (70, 34, 540, 170), (-1.5, 1.5), (-6, 6), (0.5, 2), (-1.5, -1, -0.5, 0, 0.5, 1, 1.5), (-4, 0, 4))
    lo = _panel(f, (70, 250, 540, 170), (-1.5, 1.5), (0, 12), (0.5, 2), (-1.5, -1, -0.5, 0, 0.5, 1, 1.5), (0, 4, 8, 12))
    up.label(-1.5, 6, "the tangent", "ink", 13, "start", dx=6, dy=-12)
    lo.label(-1.5, 12, "its slope: 1 + tan² *x*", "ink", 13, "start", dx=6, dy=-12)
    up.plot(math.tan, "path", 3, domain=(-1.45, 1.45))
    lo.plot(lambda x: 1 + math.tan(x) ** 2, "compare", 3, domain=(-1.45, 1.45))
    for x in (-1, 0, 1):
        m = 1 + math.tan(x) ** 2
        run = 0.6 / math.sqrt(1 + (m / 4) ** 2)
        up.seg(x - run, math.tan(x) - m * run, x + run, math.tan(x) + m * run, "compare", 2)
        up.dot(x, math.tan(x), "path")
        lo.dot(x, m, "compare")
    lo.label(0, 1, "lowest: 1", "compare", 12.5, "start", dx=12, dy=-13, bold=True)
    lo.label(1, 3.43, "3.43", "compare", 12.5, "end", dx=-10, dy=-4, bold=True)
    lo.label(-1, 3.43, "3.43", "compare", 12.5, "start", dx=10, dy=-4, bold=True)
    return f


@figure("dtrig-fade")
def _():
    f = Fig(660, 340, "A wave that fades, for the time from 0 to 3.2. It swings between two dashed bounding curves, an exponential that falls from 1 towards zero and its mirror image below the axis. The first top of the wave is 0.70 high at the time 0.33, the first bottom is minus 0.32 at 1.12, and each later swing is smaller. Filled dots mark the tops and bottoms. Open dots mark the places where the wave touches a bounding curve, each a little later than the filled dot beside it.")
    ax = _panel(f, (70, 34, 540, 250), (0, 3.2), (-1.1, 1.1), (0.4, 0.5), (0, 0.4, 0.8, 1.2, 1.6, 2, 2.4, 2.8, 3.2), (-1, -0.5, 0, 0.5, 1), fmt=_one)
    ax.plot(lambda t: math.exp(-t), "muted", 1.6, dash=True)
    ax.plot(lambda t: -math.exp(-t), "muted", 1.6, dash=True)
    wave = lambda t: math.exp(-t) * math.sin(4 * t)  # noqa: E731
    ax.plot(wave, "path", 3)
    for k in range(4):
        touch = (math.pi / 2 + k * math.pi) / 4
        level = (math.atan(4) + k * math.pi) / 4
        ax.dot(touch, wave(touch), "muted", hollow=True)
        ax.dot(level, wave(level), "path")
    ax.label(0.37, 0.36, "top: 0.33", "path", 12.5, "middle", bold=True)
    ax.label(0.39, 0.675, "the sine's own top, at 0.39", "muted", 12.5, "start", dx=12, dy=-12)
    ax.label(3.2, -1.1, "time", "ink", 12, "end", dy=33)
    return f


@figure("dtrig-inverse")
def _():
    f = Fig(660, 350, "Two panels. Left panel: the arcsine for x from minus 1 to 1, a solid curve that rises from minus 1.57 to 1.57 and stands upright at both ends. Its slope is drawn dashed: a valley with the lowest value 1 at x = 0 that rises out of the panel towards both ends. Right panel: the arctangent for x from minus 5 to 5, a solid curve that rises through zero and flattens towards 1.57 on the right and minus 1.57 on the left, with those two levels as thin dashed lines. Its slope, dashed, is a hill with the top 1 at x = 0 that dies away on both sides.")
    le = _panel(f, (64, 50, 240, 240), (-1.1, 1.1), (-2, 4), (0.5, 1), (-1, -0.5, 0, 0.5, 1), (-2, -1, 0, 1, 2, 3, 4))
    ri = _panel(f, (392, 50, 240, 240), (-5, 5), (-2, 2), (1, 1), (-4, -2, 0, 2, 4), (-2, -1, 0, 1, 2))
    le.label(-1.1, 4, "the arcsine", "ink", 13, "start", dx=4, dy=-14)
    ri.label(-5, 2, "the arctangent", "ink", 13, "start", dx=4, dy=-14)
    le.plot(lambda x: 1 / math.sqrt(1 - x * x), "compare", 2.2, domain=(-0.999, 0.999), dash=True, samples=800)
    le.plot(math.asin, "path", 3, domain=(-1, 1), samples=800)
    for s in (-1, 1):
        ri.seg(-5, s * math.pi / 2, 5, s * math.pi / 2, "muted", 1.1, dash=True)
    ri.plot(lambda x: 1 / (1 + x * x), "compare", 2.2, dash=True)
    ri.plot(math.atan, "path", 3)
    le.dot(0, 1, "compare")
    ri.dot(0, 1, "compare")
    le.label(0, 1, "slope 1", "compare", 12.5, "start", dx=10, dy=-14, bold=True)
    ri.label(0, 1, "slope 1", "compare", 12.5, "end", dx=-12, dy=-10, bold=True)
    le.label(0.12, 2.7, "its slope", "compare", 12.5, "start", bold=True)
    ri.label(2.2, 0.17, "its slope", "compare", 12.5, "start", dx=4, dy=-12, bold=True)
    return f


@figure("dtrig-linger")
def _():
    f = Fig(660, 370, "Two panels. Left panel: half a swing, the height from minus 1 to 1 against the time from minus 1.57 to 1.57, an S-shaped curve that is steep in the middle and level at both ends. Level lines cut the height into ten equal bands, and dashed vertical lines mark the moments at which the curve crosses from one band into the next. Those moments lie close together in the middle and far apart at the two ends. Right panel: the share of the time for each unit of height against the height. Ten bars, one for each band, are tall at the two ends, about 1.02, and low in the middle, about 0.32. A U-shaped curve runs through the bars and rises out of the panel at both ends.")
    le = _panel(f, (64, 60, 240, 240), (-1.6, 1.6), (-1, 1), (0, 0.2), (-1.5, -1, -0.5, 0, 0.5, 1, 1.5), (-1, -0.6, -0.2, 0.2, 0.6, 1), fmt=_one)
    ri = _panel(f, (392, 60, 240, 240), (-1, 1), (0, 1.4), (0.2, 0.2), (-1, -0.6, -0.2, 0.2, 0.6, 1), (0, 0.4, 0.8, 1.2), fmt=_one)
    le.label(-1.6, 1, "half a swing: height against time", "ink", 13, "start", dx=4, dy=-28)
    ri.label(-1, 1.4, "share of the time per unit of height", "ink", 13, "start", dx=4, dy=-28)
    le.label(1.6, -1, "time", "ink", 12, "end", dy=33)
    ri.label(1, 0, "height", "ink", 12, "end", dy=33)
    for k in range(1, 10):
        y = -1 + 0.2 * k
        le.seg(math.asin(y), -1, math.asin(y), y, "compare", 1.3, dash=True)
    le.plot(math.sin, "path", 3, domain=(-math.pi / 2, math.pi / 2))
    for k in range(10):
        a, b = -1 + 0.2 * k, -1 + 0.2 * (k + 1)
        h = (math.asin(min(1, b)) - math.asin(max(-1, a))) / math.pi / 0.2
        ri.area([(a, 0), (a, h), (b, h), (b, 0)], "compare")
        ri.seg(a, h, b, h, "compare", 1.6)
    ri.plot(lambda y: 1 / (math.pi * math.sqrt(1 - y * y)), "path", 2.6, domain=(-0.9999, 0.9999), samples=900)
    ri.label(-0.9, 1.02, "20.5%", "compare", 12, "start", dx=14, dy=-10, bold=True)
    ri.label(0.08, 0.13, "6.4% each", "ink", 12, "start", bold=True)
    return f


@figure("dtrig-hyper")
def _():
    f = Fig(660, 350, "Two panels. Left panel: cosh, a valley-shaped curve with its lowest point 1 at x = 0, and sinh, a curve that rises through zero with the slope 1 and comes close to cosh on the right. A short level tangent touches cosh at its lowest point, and a short tangent with the slope 1 touches sinh at zero. Right panel: tanh, a solid S-shaped curve that rises through zero and flattens towards 1 and minus 1. Its slope is drawn dashed, a hill with the top 1 at x = 0. Below it lies a smaller dashed hill, the slope of the sigmoid, with the top one quarter.")
    le = _panel(f, (64, 50, 220, 240), (-2.2, 2.2), (-4, 4), (1, 1), (-2, -1, 0, 1, 2), (-4, -2, 0, 2, 4))
    ri = _panel(f, (352, 50, 280, 240), (-4, 4), (-1.2, 1.2), (1, 0.5), (-4, -2, 0, 2, 4), (-1, -0.5, 0, 0.5, 1), fmt=_one)
    le.label(-2.2, 4, "cosh and sinh", "ink", 13, "start", dx=4, dy=-14)
    ri.label(-4, 1.2, "tanh and its slope", "ink", 13, "start", dx=4, dy=-14)
    le.plot(math.cosh, "path", 3)
    le.plot(math.sinh, "done", 3)
    le.seg(-0.7, 1, 0.7, 1, "done", 1.8)
    le.seg(-0.6, -0.6, 0.6, 0.6, "path", 1.8)
    le.dot(0, 1, "path")
    le.dot(0, 0, "done")
    le.label(-1.25, 3.0, "cosh", "path", 12.5, "start", bold=True)
    le.label(-1.4, -1.9, "sinh", "done", 12.5, "end", dx=-10, bold=True)
    sig = lambda x: 1 / (1 + math.exp(-x))  # noqa: E731
    ri.plot(lambda x: sig(x) * (1 - sig(x)), "muted", 2, dash=True)
    ri.plot(lambda x: 1 - math.tanh(x) ** 2, "compare", 2.2, dash=True)
    ri.plot(math.tanh, "path", 3)
    ri.label(2.2, 0.976, "tanh", "path", 12.5, "start", dy=-12, bold=True)
    ri.label(-0.55, 0.75, "slope of tanh", "compare", 12.5, "end", dx=-6, bold=True)
    ri.seg(2, 0.1, 2.4, -0.2, "muted", 1)
    ri.label(3.9, -0.3, "slope of the sigmoid", "muted", 12, "end")
    return f


@figure("dtrig-lift")
def _():
    f = Fig(660, 350, "The sinking of the cabin floor in millimetres against the time from 0 to 2 seconds. The curve starts at zero, sinks to its deepest value of 15.33 after 0.31 seconds, comes back to 7.15, goes to 11.52 and settles towards a dashed level line at 10. Two dashed bounding curves, one above and one below the level line, close in on it from 20.2 and from minus 0.2 at the start. Five dots mark the turning places, which are 0.31 seconds apart.")
    ax = Axes(f, (86, 36, 500, 262), (0, 2), (0, 18), grid=(0.2, 2), ticks=(0.2, 2), xname="", yname="")
    ax.label(0, 18, "sinking in millimetres", "ink", 13, "start", dx=10, dy=-10)
    ax.label(2, 0, "seconds", "ink", 13, "end", dy=33)
    ax.seg(0, 10, 2, 10, "muted", 1.3, dash=True)
    ax.plot(lambda t: 10 + 10.198 * math.exp(-2 * t), "compare", 1.6, dash=True)
    ax.plot(lambda t: 10 - 10.198 * math.exp(-2 * t), "compare", 1.6, dash=True)
    ax.plot(_lift, "path", 3)
    for k in range(1, 6):
        ax.dot(k * math.pi / 10, _lift(k * math.pi / 10), "path")
    ax.label(0.314, 15.33, "15.33", "path", 12.5, "start", dx=10, dy=-8, bold=True)
    ax.label(0.628, 7.15, "7.15", "path", 12.5, "middle", dy=-19, bold=True)
    ax.label(0.942, 11.52, "11.52", "path", 12.5, "start", dx=6, dy=-12, bold=True)
    ax.label(2, 10, "final level", "muted", 12.5, "end", dy=-17)
    return f


@figure("dtrig-drop")
def _():
    f = Fig(660, 420, "A round raindrop with one ray of light. The ray comes in level from the left and meets the drop high on its left side. There it is bent downwards a little, crosses the drop to the upper right, is thrown back from the inside of the surface, crosses the drop again to the bottom, and leaves downwards to the left. Dashed lines from the centre of the drop through the place where the ray goes in and through the place where it is thrown back are the radii. The angle i is marked outside the drop between the incoming ray and the radius, and the angle r inside the drop between the bent ray and the radius. At the place where the ray leaves, an arc marks the angle D of 138 degrees between the first direction of the ray and its last, and a smaller arc marks the 42 degrees that are missing to a half turn.")
    cx, cy, r = 330, 190, 140
    i, rr = math.radians(59.41), math.radians(40.2248)
    at = lambda deg: (cx + r * math.cos(math.radians(deg)), cy - r * math.sin(math.radians(deg)))  # noqa: E731
    a_in = 180 - math.degrees(i)
    step = 180 - 2 * math.degrees(rr)
    pa, pb, pc = at(a_in), at(a_in - step), at(a_in - 2 * step)
    f.circle(cx, cy, r, "muted", "muted", 1.5)
    ext = lambda p, k: (cx + (p[0] - cx) * k, cy + (p[1] - cy) * k)  # noqa: E731
    f.line(cx, cy, *ext(pa, 1.45), "muted", 1.2, dash=True)
    f.line(cx, cy, *pb, "muted", 1.2, dash=True)
    f.line(40, pa[1], pa[0], pa[1], "path", 2.6, arrow=True)
    f.poly([pa, pb, pc], "path", None, 2.6)
    d_out = math.radians(-(180 + 2 * math.degrees(i) - 4 * math.degrees(rr)))
    end = (pc[0] + 150 * math.cos(d_out), pc[1] - 150 * math.sin(d_out))
    f.line(pc[0], pc[1], end[0], end[1], "path", 2.6, arrow=True)
    f.line(pc[0] - 150, pc[1], pc[0] + 110, pc[1], "muted", 1.2, dash=True)
    turn = 180 + 2 * math.degrees(i) - 4 * math.degrees(rr)
    f.arc(pc[0], pc[1], 46, 0, -turn, "compare", 1.6)
    f.arc(pc[0], pc[1], 78, -turn, -180, "warn", 1.6)
    f.text(pc[0] + 58, pc[1] + 40, "*D* = 138°", "compare", 13, "start", bold=True)
    f.text(pc[0] - 92, pc[1] + 34, "42°", "warn", 13, "end", bold=True)
    f.arc(pa[0], pa[1], 30, 180 - math.degrees(i), 180, "ink", 1.2)
    f.text(pa[0] - 44, pa[1] - 14, "*i*", "ink", 15)
    f.arc(pa[0], pa[1], 44, -math.degrees(i), -(math.degrees(i) - math.degrees(rr)), "ink", 1.2)
    f.text(pa[0] + 58, pa[1] + 40, "*r*", "ink", 15)
    for p in (pa, pb, pc):
        f.dot(p[0], p[1], "path", 4)
    f.dot(cx, cy, "muted", 3)
    f.text(44, pa[1] - 14, "sunlight", "path", 13, "start", bold=True)
    f.text(pb[0] + 12, pb[1] - 10, "thrown back", "ink", 12.5, "start")
    return f


@figure("dtrig-bow")
def _():
    f = Fig(660, 350, "The turning D of a ray in degrees against the angle i at which it goes into the drop, from 0 to 90 degrees. The curve starts at 180 degrees for i = 0, falls to its lowest value, 137.9 degrees, at i = 59.4 degrees, and rises again to 165.6 degrees at i = 90. A dashed level line one degree above the lowest value cuts the curve at i = 52.4 and at i = 65.9. Between those two places the curve is drawn thick.")
    ax = Axes(f, (86, 36, 500, 262), (0, 90), (130, 185), grid=(10, 10), ticks=(10, 10), xname="", yname="", fmt=_thousands)
    ax.label(0, 185, "turning *D* in degrees", "ink", 13, "start", dx=10, dy=-10)
    ax.label(90, 130, "angle *i* in degrees", "ink", 13, "end", dy=33)
    ax.plot(_turning, "path", 2.6)
    ax.seg(40, 138.92, 80, 138.92, "muted", 1.2, dash=True)
    ax.plot(_turning, "warn", 6, domain=(52.43, 65.9))
    ax.dot(59.41, _turning(59.41), "ink")
    ax.label(59.41, 137.92, "smallest turning: 137.9° at 59.4°", "ink", 12.5, "middle", dy=20, bold=True)
    ax.label(59, 146, "these rays leave within 1°", "warn", 12.5, "middle", dy=-4, bold=True)
    return f


@figure("dtrig-squat")
def _():
    f = Fig(660, 520, "Three panels over two seconds. Top: the height of the hip, one smooth wave between minus 0.25 and 0.25 metres on which no ripple can be seen. Middle: the speed, a cosine wave between minus 0.8 and 0.8 metres a second with a fine ripple on it. Bottom: the acceleration. A dashed smooth wave between minus 2.5 and 2.5 is the part that belongs to the patient. The solid curve swings rapidly around it, twenty times in the two seconds, between about minus 6.4 and 6.4 metres a second squared.")
    w, v = math.pi, 20 * math.pi
    rows = (
        ("height in metres", 34, (-0.34, 0.34), (-0.2, 0, 0.2), lambda t: 0.25 * math.sin(w * t) + 0.001 * math.sin(v * t), "path"),
        ("speed in metres a second", 198, (-1.1, 1.1), (-0.5, 0, 0.5), lambda t: 0.25 * w * math.cos(w * t) + 0.001 * v * math.cos(v * t), "compare"),
        ("acceleration in metres a second squared (dashed: the patient alone, 2.47 at most)", 362, (-7.5, 7.5), (-5, 0, 5), lambda t: -0.25 * w * w * math.sin(w * t) - 0.001 * v * v * math.sin(v * t), "warn"),
    )
    for title, top, yr, ys, fn, colour in rows:
        ax = _panel(f, (70, top, 540, 120), (0, 2), yr, (0.25, ys[2] - ys[1]), (0, 0.5, 1, 1.5, 2), ys, fmt=show if yr[1] > 5 else _one)
        ax.label(0, yr[1], title, "ink", 13, "start", dx=6, dy=-12)
        if colour == "warn":
            ax.plot(lambda t: -0.25 * w * w * math.sin(w * t), "ink", 2, dash=True)
        ax.plot(fn, colour, 2.4, samples=900)
    f.text(272, 502, "seconds", "ink", 12)
    return f


@figure("dtrig-window")
def _():
    f = Fig(660, 330, "A view from above. A level line along the bottom is the track, with a small box for the train and an arrow that shows it moving to the right at 40 metres a second. A dashed line runs from the window straight up, at a right angle to the track, and is marked d. A thing stands at the upper right, at the distance d from the track and x ahead of the window along the track. A solid line of sight runs from the window to the thing. The angle between the dashed line and the line of sight is marked theta.")
    wx, wy, tx, ty = 190, 270, 470, 80
    f.line(40, wy + 14, 630, wy + 14, "ink", 2)
    f.rect(wx - 60, wy, 120, 28, "path", "path", 1.5, r=4)
    f.line(wx + 70, wy + 14, wx + 150, wy + 14, "path", 2.4, arrow=True)
    f.text(wx + 110, wy + 38, "40 m/s", "path", 13, bold=True)
    f.line(wx, wy, wx, ty, "muted", 1.4, dash=True)
    f.line(wx, ty, tx, ty, "muted", 1.4, dash=True)
    f.line(wx, wy, tx, ty, "compare", 2.4)
    f.arc(wx, wy, 52, 90, math.degrees(math.atan2(wy - ty, tx - wx)), "ink", 1.3)
    f.text(wx + 24, wy - 66, "*θ*", "ink", 15)
    f.text(wx - 12, (wy + ty) / 2, "*d*", "ink", 15, "end")
    f.text((wx + tx) / 2, ty - 14, "*x*", "ink", 15)
    f.dot(tx, ty, "compare", 6)
    f.dot(wx, wy, "ink", 4)
    f.text(tx + 14, ty, "the thing", "compare", 13, "start", bold=True)
    f.text(wx, wy + 44, "the window", "ink", 12.5)
    f.text(600, wy - 2, "the track", "ink", 12.5, "end")
    return f


@figure("dtrig-sinc")
def _():
    f = Fig(660, 340, "The share of the true slope that the symmetric quotient finds, from 0 to 1, against the number of samples in one period, from 2 to 40. The curve starts at 0 for 2 samples, rises quickly to 0.64 for 4 samples and 0.94 for 10, and comes close to 1. A dashed level line marks 0.99, which the curve reaches at 26 samples. Dots mark the values for 2, 4, 10 and 26 samples.")
    ax = Axes(f, (86, 36, 500, 250), (0, 40), (0, 1.1), grid=(5, 0.2), ticks=(5, 0.2), xname="", yname="")
    ax.label(0, 1.1, "share of the true slope", "ink", 13, "start", dx=10, dy=-10)
    ax.label(40, 0, "samples in one period", "ink", 13, "end", dy=33)
    share = lambda m: math.sin(2 * math.pi / m) / (2 * math.pi / m)  # noqa: E731
    ax.seg(0, 0.99, 40, 0.99, "muted", 1.2, dash=True)
    ax.plot(share, "path", 3, domain=(2, 40))
    for m, text, dx, dy, anchor in ((2, "2: nothing", 12, -10, "start"), (4, "4: 0.64", 12, 4, "start"), (10, "10: 0.94", 10, 16, "start"), (26, "26: 0.99", 0, 20, "middle")):
        ax.dot(m, share(m), "path")
        ax.label(m, share(m), text, "path", 12.5, anchor, dx=dx, dy=dy, bold=True)
    return f


@figure("dtrig-siren")
def _():
    f = Fig(660, 350, "The share of the outputs of a sine unit for each unit of output, against the output from minus 1 to 1. A solid U-shaped curve, the arcsine law, is 0.32 high in the middle and rises out of the panel at both ends. A dashed curve, the true spread for a = 2, is lower in the middle, 0.25, follows the same kind of shape up to the outputs minus 0.91 and 0.91, and jumps there to twice its height. Thin vertical lines mark those two outputs.")
    ax = _panel(f, (86, 48, 500, 250), (-1, 1), (0, 2), (0.25, 0.5), (-1, -0.5, 0, 0.5, 1), (0, 0.5, 1, 1.5, 2), fmt=_one)
    ax.label(-1, 2, "share of the outputs per unit of output", "ink", 13, "start", dx=6, dy=-28)
    ax.label(1, 0, "output of the unit", "ink", 13, "end", dy=33)
    edge = math.sin(2)
    for s in (-1, 1):
        ax.seg(s * edge, 0, s * edge, 2, "muted", 1.1)
    law = lambda y: 1 / (math.pi * math.sqrt(1 - y * y))  # noqa: E731
    ax.plot(law, "path", 3, domain=(-0.9999, 0.9999), samples=900)
    ax.plot(lambda y: 0.25 / math.sqrt(1 - y * y), "compare", 2.4, domain=(-edge, edge), dash=True)
    for a, b in ((-0.9999, -edge), (edge, 0.9999)):
        ax.plot(lambda y: 0.5 / math.sqrt(1 - y * y), "compare", 2.4, domain=(a, b), dash=True, samples=300)
    ax.label(0.08, 0.318, "the arcsine law", "path", 12.5, "start", dy=-17, bold=True)
    ax.label(0.08, 0.25, "the true spread for *a* = 2", "compare", 12.5, "start", dy=18, bold=True)
    ax.label(edge, 1.75, "0.91", "muted", 12, "end", dx=-6)
    return f


# -- 9.8 implicit differentiation and related rates --------------------------------


def _shore(c, x):
    """The upper shoreline of the ground with two hollows at the level c, or None where there is none."""
    inner = -(x * x + 9) + math.sqrt(36 * x * x + c)
    return math.sqrt(inner) if inner >= 0 else None


def _shore_ends(c):
    """The stretches of x over which the shoreline at the level c exists, on the side x >= 0."""
    root = math.sqrt(c)
    return (math.sqrt(max(0.0, 9 - root)), math.sqrt(9 + root))


def _shore_draw(ax, c, colour, width=2.5, dash=False, steps=160):
    """Both halves of the shoreline at the level c, drawn as closed loops."""
    lo, hi = _shore_ends(c)
    for side in ((1,) if lo == 0 else (1, -1)):
        xs = [lo + (hi - lo) * (1 - math.cos(math.pi * i / steps)) / 2 for i in range(steps + 1)]
        top = [(x, _shore(c, x) or 0.0) for x in xs]
        if lo == 0:
            loop = top + [(x, -y) for x, y in reversed(top)] + [(-x, -y) for x, y in top] + [(-x, y) for x, y in reversed(top)]
        else:
            loop = top + [(x, -y) for x, y in reversed(top)]
        ax.f.poly([(ax.X(side * x), ax.Y(y)) for x, y in loop], colour, None, width, closed=True, dash=dash)


@figure("impl-winch")
def _():
    f = Fig(660, 330, "A harbour wall on the left with a winch on top of it, 3 metres above the water line. Ropes run from the winch to five positions of a boat on the water line: 7.2 metres from the wall, then 5.88, 4.49, 2.94 and 0 metres. Between any two neighbouring positions the winch has taken in 1.2 metres of rope. The stretches of water between them are 1.32, 1.39, 1.55 and 2.94 metres. On the right a small sketch shows the boat's motion as a level arrow and, much shorter, the part of that arrow that points along a steep rope.")
    s, x0, yw = 52, 78, 232
    top = yw - 3 * s
    f.rect(x0 - 30, top, 30, 3 * s + 40, "ink", "muted", 1.5)
    f.line(x0 - 60, yw + 40, 490, yw + 40, "muted", 1)
    f.line(x0, yw, 478, yw, "path", 1.2, dash=True)
    f.circle(x0 - 10, top - 9, 9, "ink", "active", 1.5)
    f.text(x0 - 10, top - 30, "winch", "ink", 13)
    ropes = (7.8, 6.6, 5.4, 4.2, 3.0)
    xs = [math.sqrt(length * length - 9) for length in ropes]
    for i, x in enumerate(xs):
        f.line(x0, top, x0 + s * x, yw, "compare", 2.2 if i == 0 else 1.4)
        f.dot(x0 + s * x, yw, "path", 4.5)
    hull = x0 + s * xs[0]
    f.poly([(hull - 4, yw - 6), (hull + 64, yw - 6), (hull + 52, yw + 12), (hull + 6, yw + 12)], "ink", "path", 1.5, closed=True)
    f.dot(hull, yw, "path", 4.5)
    for a, b in zip(xs, xs[1:]):
        f.brace(x0 + s * b + 3, x0 + s * a - 3, yw + 10, f"{a - b:.2f} m", "path", True, 12.5)
    f.text(x0 + 150, top - 2, "1.2 m less rope from each position to the next", "compare", 13, "start")
    f.line(x0 - 44, top, x0 - 44, yw, "ink", 1)
    f.line(x0 - 49, top, x0 - 39, top, "ink", 1)
    f.line(x0 - 49, yw, x0 - 39, yw, "ink", 1)
    f.text(x0 - 52, (top + yw) / 2, "3 m", "ink", 13, "end")
    f.text(x0 + s * 3.6, yw + 56, "water covered by the boat", "path", 13)
    # the small sketch on the right
    px, py, ang = 636, 176, math.radians(67.4)
    ux, uy = -math.cos(ang), -math.sin(ang)
    f.line(px - 6 * ux, py - 6 * uy, px + 128 * ux, py + 128 * uy, "compare", 1.4)
    v = 104
    part = v * math.cos(ang)
    f.line(px, py, px - v, py, "path", 3, arrow=True)
    f.line(px - v, py, px + part * ux, py + part * uy, "muted", 1.2, dash=True)
    f.line(px, py, px + part * ux, py + part * uy, "warn", 3, arrow=True)
    f.dot(px, py, "ink", 4)
    f.text(px - v / 2, py + 18, "the boat's motion", "path", 12.5)
    f.text(px - 34, py - 62, "the part along", "warn", 12.5, "end")
    f.text(px - 34, py - 46, "the rope", "warn", 12.5, "end")
    f.text(px + 128 * ux + 4, py + 128 * uy - 12, "rope", "compare", 12.5)
    return f


@figure("impl-pile")
def _():
    f = Fig(660, 330, "Left: a cone of road salt seen from the side at two sizes, with the same centre line. The small pile is 1.5 metres high and 5 metres across, the large one 3 metres high and 10 metres across. On each lies the salt of ten more minutes as a layer of even thickness measured straight up: 22 centimetres on the small pile and 6 centimetres on the large one. Right: the height of the pile against the time from 0 to 180 minutes. The curve rises steeply at first and then more and more slowly. It passes 1.5 metres after 20 minutes and 3 metres after 157 minutes.")
    s, cx, base = 27, 168, 262
    def cone(h, colour, fill, width, dash=False):
        r = h / 0.6
        f.poly([(cx - s * r, base), (cx, base - s * h), (cx + s * r, base)], colour, fill, width, closed=True, dash=dash)
    grown = lambda h: (h ** 3 + 5 / 2.909) ** (1 / 3)  # noqa: E731
    cone(grown(3.0), "new", "new", 1.2)
    cone(3.0, "ink", "muted", 1.5)
    cone(grown(1.5), "new", "new", 1.2)
    cone(1.5, "ink", "path", 1.5)
    f.line(20, base, 316, base, "ink", 1.5)
    f.line(cx, base, cx, base - s * 3.0, "muted", 1, dash=True)
    f.text(cx + 8, base - s * 0.7, "1.5 m", "ink", 12.5, "start")
    f.text(cx + 8, base - s * 2.2, "3 m", "ink", 12.5, "start")
    f.text(cx - 30, base - s * 3.0 - 44, "the salt of ten more minutes:", "new", 12.5, "middle", bold=True)
    f.text(cx - 30, base - s * 3.0 - 27, "22 cm on the small pile,", "new", 12.5)
    f.text(cx - 30, base - s * 3.0 - 10, "6 cm on the large one", "new", 12.5)
    f.brace(cx - s * 2.5, cx + s * 2.5, base + 6, "5 m", "ink", True, 12.5)
    f.brace(cx - s * 5, cx + s * 5, base + 32, "10 m", "ink", True, 12.5)
    ax = _panel(f, (390, 50, 240, 212), (0, 180), (0, 3.5), (30, 0.5), (0, 60, 120, 180), (0, 1, 2, 3))
    ax.label(0, 3.5, "height in metres", "ink", 13, "start", dx=6, dy=-14)
    ax.label(180, 0, "minutes", "ink", 12, "end", dy=33)
    ax.plot(lambda t: (0.5 * t / 2.909) ** (1 / 3), "path", 3, samples=600)
    ax.dot(19.64, 1.5, "ink", "1.5 m after 20 min", dx=10, dy=12, size=12)
    ax.dot(157.1, 3.0, "ink", "3 m after 157 min", dx=-8, dy=-15, anchor="end", size=12)
    return f


@figure("impl-circle")
def _():
    f = Fig(660, 410, "A circle of radius 5 round the origin. A dashed vertical line at x equal to 3 meets it at two points, (3, 4) and (3, minus 4). At (3, 4) a tangent falls to the right with the slope minus three quarters, and a thin line from the origin to that point meets the tangent at a right angle. At (3, minus 4) a tangent rises to the right with the slope plus three quarters. At (5, 0), the point furthest to the right, the tangent stands upright.")
    ax = _panel(f, (40, 30, 392, 336), (-7, 7), (-6, 6), 1, (-5, 5), (-5, 5))
    ax.f.poly([(ax.X(5 * math.cos(math.radians(a))), ax.Y(5 * math.sin(math.radians(a)))) for a in range(0, 361, 2)], "path", None, 3, closed=True)
    ax.seg(3, -5.8, 3, 5.8, "muted", 1.3, dash=True)
    ax.seg(0, 0, 3, 4, "muted", 1.3)
    for (px, py), m in (((3, 4), -0.75), ((3, -4), 0.75)):
        ax.seg(px - 2.6, py - 2.6 * m, px + 2.6, py + 2.6 * m, "compare", 2.4)
        ax.dot(px, py, "ink")
    ax.seg(5, -2.6, 5, 2.6, "warn", 2.4)
    ax.dot(5, 0, "ink")
    q = 0.36
    ux, uy = -0.6, -0.8
    wx, wy = 0.8, -0.6
    ax.f.poly([(ax.X(3 + q * ux), ax.Y(4 + q * uy)), (ax.X(3 + q * ux + q * wx), ax.Y(4 + q * uy + q * wy)), (ax.X(3 + q * wx), ax.Y(4 + q * wy))], "ink", None, 1.1)
    f.text(458, 92, "at (3, 4)", "compare", 14, "start", bold=True)
    f.text(458, 113, "slope −3/4", "compare", 14, "start")
    f.text(458, 160, "at (3, −4)", "compare", 14, "start", bold=True)
    f.text(458, 181, "slope +3/4", "compare", 14, "start")
    f.text(458, 228, "at (5, 0)", "warn", 14, "start", bold=True)
    f.text(458, 249, "upright: no slope", "warn", 14, "start")
    f.text(458, 296, "one *x*, two points,", "ink", 13, "start")
    f.text(458, 315, "two slopes", "ink", 13, "start")
    ax.label(7, 0, "*x*", "ink", 14, "start", dx=14)
    ax.label(0, 6, "*y*", "ink", 14, dy=-20)
    return f


@figure("impl-shore")
def _():
    f = Fig(660, 440, "A map with three closed shorelines of one piece of ground, which has two hollows at 3 and at minus 3 on the horizontal axis and a pass between them at the origin. At the level 52 the shoreline is two separate ovals, one round each hollow. At the level 81 it is a figure of eight that crosses itself at the pass. At the level 160 it is one loop round both hollows, narrower in the middle. A dashed circle of radius 3 round the origin passes through both hollows and through the highest and the lowest point of every oval. On the outer loop the point (1, 2) is marked with a short tangent that rises gently to the right.")
    ax = _panel(f, (44, 34, 572, 364), (-5.5, 5.5), (-3.5, 3.5), 1, (-5, -4, -3, -2, -1, 1, 2, 3, 4, 5), (-3, -2, -1, 1, 2, 3))
    ax.f.poly([(ax.X(3 * math.cos(math.radians(a))), ax.Y(3 * math.sin(math.radians(a)))) for a in range(0, 361, 3)], "muted", None, 1.4, closed=True, dash=True)
    _shore_draw(ax, 52, "done", 2.4)
    _shore_draw(ax, 81, "warn", 2.4)
    _shore_draw(ax, 160, "path", 3)
    ax.dot(3, 0, "ink", "hollow", dx=0, dy=16, anchor="middle", size=12)
    ax.dot(-3, 0, "ink", "hollow", dx=0, dy=16, anchor="middle", size=12)
    ax.label(0, 0, "pass", "ink", 12, "start", dx=8, dy=16)
    ax.seg(1 - 1.5, 2 - 1.5 / 7, 1 + 1.5, 2 + 1.5 / 7, "compare", 2.6)
    ax.dot(1, 2, "ink", "(1, 2): slope 1/7", dx=-6, dy=-16, anchor="middle", size=12.5)
    ax.label(3.0, 0.72, "52", "done", 13, bold=True)
    ax.label(-3.0, 0.72, "52", "done", 13, bold=True)
    ax.label(3.78, -1.36, "81", "warn", 13, bold=True)
    ax.label(4.3, -2.05, "160", "path", 13, "start", bold=True)
    ax.label(5.5, 0, "east", "ink", 12, "start", dx=14)
    ax.label(0, 3.5, "north", "ink", 12, dy=-20)
    return f


@figure("impl-fail")
def _():
    f = Fig(660, 250, "Four small panels side by side. First: a shoreline that turns round at its point furthest to the right, where its tangent stands upright; below it, B is 0 and A is not. Second: two branches of a shoreline that cross at one point, with two tangents; below it, A and B are both 0. Third: a single point with two faint rings round it, the bottom of a hollow; below it, A and B are both 0. Fourth: an empty panel, an equation with no points at all; below it, the formula still gives a number.")
    w, top, hgt = 138, 44, 138
    lefts = [22 + i * (w + 21) for i in range(4)]
    titles = ("an upright tangent", "a crossing", "a single point", "no points at all")
    notes = ("*B* = 0, *A* not 0", "*A* = 0 and *B* = 0", "*A* = 0 and *B* = 0", "the formula still answers")
    for x, t, note in zip(lefts, titles, notes):
        f.rect(x, top, w, hgt, "muted", None, 1.2, r=6)
        f.text(x + w / 2, top - 16, t, "ink", 13, bold=True)
        f.text(x + w / 2, top + hgt + 20, note, "ink", 12.5)

    def to(i, win):
        x0, x1, y0, y1 = win
        return lambda x, y: (lefts[i] + (x - x0) / (x1 - x0) * w, top + hgt - (y - y0) / (y1 - y0) * hgt)

    # 1: the level 256 near (5, 0)
    p = to(0, (4.2, 5.3, -1.6, 1.6))
    xs = [5 - 1.2 * (1 - math.cos(math.pi * i / 240)) / 2 for i in range(121)]
    upper = [(x, _shore(256, x)) for x in xs]
    f.poly([p(x, -y) for x, y in reversed(upper)] + [p(x, y) for x, y in upper], "path", None, 3)
    f.line(*p(5, -1.35), *p(5, 1.35), "warn", 2.4)
    f.dot(*p(5, 0), "ink", 4.5)
    # 2: the level 81 near the pass
    p = to(1, (-1.0, 1.0, -1.0, 1.0))
    f.line(*p(-0.85, -0.85), *p(0.85, 0.85), "warn", 2)
    f.line(*p(-0.85, 0.85), *p(0.85, -0.85), "warn", 2)
    xs = [0.9 * i / 80 for i in range(81)]
    right = [(x, _shore(81, x)) for x in xs]
    for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        f.poly([p(sx * x, sy * y) for x, y in right], "path", None, 3)
    f.dot(*p(0, 0), "ink", 4.5)
    # 3: the level 0, with two low levels round it
    p = to(2, (2.0, 4.0, -1.0, 1.0))
    for c in (4, 16):
        lo, hi = _shore_ends(c)
        xs = [lo + (hi - lo) * (1 - math.cos(math.pi * i / 80)) / 2 for i in range(81)]
        ring = [(x, _shore(c, x) or 0.0) for x in xs]
        f.poly([p(x, y) for x, y in ring] + [p(x, -y) for x, y in reversed(ring)], "muted", None, 1.1, closed=True, dash=True)
    f.dot(*p(3, 0), "path", 5)
    # 4: nothing
    f.text(lefts[3] + w / 2, top + hgt / 2 - 10, "level −5:", "muted", 13)
    f.text(lefts[3] + w / 2, top + hgt / 2 + 10, "nothing to draw", "muted", 13)
    return f


@figure("impl-root")
def _():
    f = Fig(660, 430, "A square panel with both axes from 0.4 to 1.1. The line y equals x rises at 45 degrees. A falling curve, y equals cos x, crosses it at 0.739. A second falling curve, y equals 1.2 cos x, lies higher and crosses the line at 0.819. At the first crossing a vertical arrow shows how far the curve was lifted, 0.148, and an arrow along the line shows that the crossing moved by only 0.080.")
    ax = _panel(f, (64, 36, 364, 364), (0.4, 1.1), (0.4, 1.1), 0.1, (0.4, 0.6, 0.8, 1.0), (0.4, 0.6, 0.8, 1.0), fmt=_one)
    ax.plot(lambda x: x, "ink", 2)
    ax.plot(math.cos, "path", 3)
    ax.plot(lambda x: 1.2 * math.cos(x), "compare", 3)
    a, b = 0.739085, 0.819289
    ax.seg(a, a, a, 1.2 * a, "warn", 2.2, arrow=True)
    ax.seg(a, a - 0.035, b, b - 0.035, "done", 2.2, arrow=True)
    ax.dot(a, a, "ink")
    ax.dot(b, b, "ink")
    ax.label(0.42, 0.955, "*y* = cos *x*", "path", 13, "start", dy=14)
    ax.label(0.5, 1.2 * math.cos(0.5), "*y* = 1.2 cos *x*", "compare", 13, "start", dx=10, dy=-10)
    ax.label(1.0, 1.0, "*y* = *x*", "ink", 13, "end", dx=-10, dy=-8)
    f.text(452, 150, "*a* = 1:", "path", 14, "start", bold=True)
    f.text(452, 171, "crossing at 0.739", "path", 14, "start")
    f.text(452, 216, "*a* = 1.2:", "compare", 14, "start", bold=True)
    f.text(452, 237, "crossing at 0.819", "compare", 14, "start")
    f.text(452, 284, "the curve was lifted", "warn", 13, "start", bold=True)
    f.text(452, 303, "by 0.148 at the old crossing", "warn", 13, "start")
    f.text(452, 346, "the crossing moved", "done", 13, "start", bold=True)
    f.text(452, 365, "by only 0.080", "done", 13, "start")
    return f


@figure("impl-box")
def _():
    f = Fig(660, 400, "A stretch of a shoreline that runs from left to right and rises gently, with the point (1, 2) marked on it. A rectangle is drawn round the point, from 0.4 to 1.6 across and from 1.5 to 2.5 upwards. Five upright lines cross the rectangle from its lower edge to its upper edge, each with an arrow that points up, and each meets the shoreline at one dot. The lower edge is marked as lying below the level c along its whole length, the upper edge as lying above it.")
    s, x0, y0 = 210, 60, 370
    X = lambda x: x0 + s * x  # noqa: E731
    Y = lambda y: y0 - s * (y - 1.2)  # noqa: E731
    f.rect(X(0.4), Y(2.5), s * 1.2, s * 1.0, "ink", "muted", 1.5)
    f.line(X(0.4), Y(1.5), X(1.6), Y(1.5), "done", 4)
    f.line(X(0.4), Y(2.5), X(1.6), Y(2.5), "warn", 4)
    for i in range(5):
        x = 0.4 + 0.3 * i
        f.line(X(x), Y(1.5), X(x), Y(2.5) + 9, "compare", 1.6, arrow=True)
    f.poly([(X(2 * i / 100), Y(_shore(160, 2 * i / 100))) for i in range(101)], "path", None, 3)
    for i in range(5):
        x = 0.4 + 0.3 * i
        f.dot(X(x), Y(_shore(160, x)), "path" if i != 2 else "ink", 4.5)
    f.text(X(1.0) + 8, Y(2.0) + 16, "(1, 2)", "ink", 12.5, "start")
    f.text(X(1.0), Y(2.5) - 14, "above the level *c* all along this edge", "warn", 13, bold=True)
    f.text(X(1.0), Y(1.5) + 16, "below the level *c* all along this edge", "done", 13, bold=True)
    f.text(X(1.6) + 14, Y(2.36), "the shore,", "path", 13, "start", bold=True)
    f.text(X(1.6) + 14, Y(2.36) + 18, "where the height is *c*", "path", 13, "start")
    f.text(X(1.6) + 14, Y(1.82), "up every line", "compare", 13, "start", bold=True)
    f.text(X(1.6) + 14, Y(1.82) + 18, "the ground rises", "compare", 13, "start")
    f.text(X(1.6) + 14, Y(1.82) + 36, "all the way (*B* > 0)", "compare", 13, "start")
    return f


def _ram(phi_deg):
    """Length of the tipper's ram in metres when the lines to its two ends stand phi degrees apart."""
    return math.sqrt(10.76 - 10.4 * math.cos(math.radians(phi_deg)))


def _tilt_rate(phi_deg):
    """Degrees a second by which the bed turns while the ram grows by 5 centimetres a second."""
    return math.degrees(_ram(phi_deg) * 0.05 / (5.2 * math.sin(math.radians(phi_deg))))


def _leak(u):
    return 0.5 * 2 ** (u / 10)


@figure("impl-tipper")
def _():
    f = Fig(660, 350, "Left: a triangle with the corners H, A and B. H is the hinge. A, the foot of the ram, lies 2.6 metres from H on a line that points 15 degrees below the level. B, the head of the ram, lies 2.0 metres from H on the bed. With the bed down, B lies level with H and the ram from A to B is short, 0.85 metres. With the bed up, B has swung 50 degrees upwards and the ram is 2.52 metres long. Right: the speed at which the bed turns, in degrees a second, against the tilt of the bed from 0 to 50 degrees. The solid curve starts at 1.8, sinks to 1.43 and ends at 1.53. A dashed curve, for a design with the foot level with the hinge, comes down from far above the panel near 0 degrees, passes 2.3 at 10 degrees and ends at 1.45.")
    s, hx, hy = 92, 36, 250
    pt = lambda r, deg: (hx + s * r * math.cos(math.radians(deg)), hy - s * r * math.sin(math.radians(deg)))  # noqa: E731
    a = pt(2.6, -15)
    f.line(hx, hy, *a, "ink", 2.5)
    for tilt, colour, wid in ((0, "muted", 5), (50, "path", 5)):
        f.line(hx, hy, *pt(3.0, tilt), colour, wid)
        f.line(*a, *pt(2.0, tilt), "warn", 3)
        f.dot(*pt(2.0, tilt), "ink", 4.5)
    f.dot(hx, hy, "ink", 5)
    f.dot(*a, "ink", 4.5)
    f.arc(hx, hy, 46, -15, 50, "compare", 1.4)
    f.text(hx - 8, hy - 16, "H", "ink", 14, bold=True)
    f.text(a[0] + 12, a[1] + 8, "A", "ink", 14, bold=True)
    b0, b1 = pt(2.0, 0), pt(2.0, 50)
    f.text(b0[0] + 12, b0[1] - 14, "B, bed down", "ink", 12.5, "start")
    f.text(b1[0] + 12, b1[1] - 4, "B, bed up", "ink", 12.5, "start")
    f.text(hx + 62, hy - 14, "*φ*", "compare", 14)
    f.text((hx + a[0]) / 2 - 6, (hy + a[1]) / 2 + 18, "2.6 m", "ink", 12.5)
    f.text(*[v + d for v, d in zip(pt(1.0, 50), (-22, -8))], "2.0 m", "path", 12.5)
    f.text((a[0] + b1[0]) / 2 + 10, (a[1] + b1[1]) / 2 - 6, "ram 2.52 m", "warn", 12.5, "start")
    f.text((a[0] + b0[0]) / 2 + 12, (a[1] + b0[1]) / 2 + 4, "0.85 m", "warn", 12.5, "start")
    ax = _panel(f, (400, 46, 230, 240), (0, 50), (0, 10), (10, 2), (0, 10, 20, 30, 40, 50), (0, 2, 4, 6, 8, 10))
    ax.label(0, 10, "degrees a second", "ink", 13, "start", dx=6, dy=-14)
    ax.label(50, 0, "tilt of the bed in degrees", "ink", 12, "end", dy=33)
    ax.plot(lambda t: _tilt_rate(t), "compare", 2.5, domain=(0.5, 50), dash=True, samples=800)
    ax.plot(lambda t: _tilt_rate(t + 15), "path", 3)
    ax.label(26, 1.43, "this truck", "path", 12.5, dy=16, bold=True)
    ax.label(7, 6.2, "foot level", "compare", 12.5, "start", bold=True)
    ax.label(7, 6.2, "with the hinge", "compare", 12.5, "start", dy=17, bold=True)
    return f


@figure("impl-canal")
def _():
    f = Fig(660, 360, "Left: a map with a slanted oval, the line of equal height at 300 metres, round a summit at the origin. The point P at (5, 5) is marked, with a short tangent that falls to the right and a short arrow that points away from the summit, the way of the rain. Four more points are marked where the oval runs due north or due east. A small frame round P shows the part that the right panel enlarges. Right: the enlarged stretch from 4.8 to 6.3 towards the east. The line of equal height bends away below the straight tangent. At 6 units east the stake on the tangent stands 4.8 metres outside the line, and at 5.1 units the gap of 4.5 centimetres cannot be seen.")
    ax = _panel(f, (36, 44, 312, 264), (-12, 12), (-10.15, 10.15), 2, (-10, -5, 5, 10), (-10, -5, 5, 10))
    lim = math.sqrt(800 / 7)
    xs = [lim * math.cos(math.pi * i / 200) for i in range(201)]
    upper = [(x, (-x + math.sqrt(max(0.0, 800 - 7 * x * x))) / 4) for x in xs]
    lower = [(x, (-x - math.sqrt(max(0.0, 800 - 7 * x * x))) / 4) for x in reversed(xs)]
    f.poly([(ax.X(x), ax.Y(y)) for x, y in upper + lower], "path", None, 2.6, closed=True)
    ax.dot(0, 0, "ink", "summit, 400 m", dx=8, dy=14, size=12)
    for px, py in ((10.69, -2.67), (-10.69, 2.67), (3.78, -7.56), (-3.78, 7.56)):
        ax.dot(px, py, "done")
    ax.seg(2.6, 5 + 0.6 * 2.4, 8.2, 5 - 0.6 * 3.2, "compare", 2.2)
    ax.seg(5, 5, 5 + 1.5 * 1.2, 5 + 2.5 * 1.2, "warn", 2, arrow=True)
    ax.dot(5, 5, "ink", "P", dx=-9, dy=15, anchor="end", size=13)
    f.rect(ax.X(4.8), ax.Y(5.2), ax.X(6.3) - ax.X(4.8), ax.Y(4.1) - ax.Y(5.2), "ink", None, 1)
    ax.label(-12, 10.15, "300 m", "path", 12.5, "start", dx=8, dy=14, bold=True)
    ax.label(12, 0, "east", "ink", 12, "start", dx=12, dy=-12)
    ax.label(0, 10.15, "north", "ink", 12, dy=-20)
    zx = _panel(f, (404, 84, 232, 186), (4.8, 6.3), (4.0, 5.2), (0.3, 0.2), (4.8, 5.1, 5.4, 5.7, 6.0, 6.3), (4.0, 4.4, 4.8, 5.2), fmt=_one)
    f.rect(404, 84, 232, 186, "ink", None, 1)
    zx.plot(lambda x: (-x + math.sqrt(800 - 7 * x * x)) / 4, "path", 3)
    zx.seg(4.8, 5.12, 6.3, 4.22, "compare", 2.2)
    zx.dot(5, 5, "ink", "P", dx=8, dy=-12, size=13)
    zx.dot(5.1, 4.94, "compare")
    zx.dot(6, 4.4, "compare")
    zx.seg(6, 4.4, 6, 4.3523, "warn", 2.4)
    zx.label(6.28, 4.4, "the stake:", "compare", 12.5, "end", dy=-56, bold=True)
    zx.label(6.28, 4.4, "4.8 m outside", "compare", 12.5, "end", dy=-39)
    zx.label(5.1, 4.94, "after 10 m: 4.5 cm", "compare", 12.5, "start", dx=8, dy=-12)
    zx.label(5.05, 4.28, "the line of 300 m", "path", 12.5, "start", bold=True)
    zx.label(5.05, 4.28, "bends away inwards", "path", 12.5, "start", dy=17)
    zx.label(4.8, 5.2, "the frame, enlarged", "ink", 12.5, "start", dx=4, dy=-14)
    return f


@figure("impl-heat")
def _():
    f = Fig(660, 350, "Left: watts against the temperature above the air from 0 to 60 kelvin. A straight line through the origin, the heat that the fin removes, reaches 30 watts at 60 kelvin. Three curves that bend upwards show the heat that arrives for three loads. For 8 watts the curve crosses the line at 20 kelvin and again at 51. For 12.04 watts it only touches the line, at 38.5 kelvin. For 14 watts it lies above the line everywhere. Right: the settled temperature against the load from 0 to 24 watts. A solid curve rises from 1 kelvin at no load through 10 kelvin at 4 watts, 20 at 8 and 30 at 11, grows steeper and ends with an upright tangent at 12.04 watts and 38.5 kelvin. From there a dashed branch runs back to the left and upwards. A straight line through 10 kelvin at 4 watts with 2 kelvin for each watt runs on to 42 kelvin at 20 watts, far to the right of where the curve ends.")
    ax = _panel(f, (56, 46, 250, 240), (0, 60), (0, 30), (10, 5), (0, 20, 40, 60), (0, 10, 20, 30))
    ax.label(0, 30, "watts", "ink", 13, "start", dx=6, dy=-14)
    ax.label(60, 0, "kelvin above the air", "ink", 12, "end", dy=33)
    ax.plot(lambda u: 0.5 * u, "done", 3)
    for load, colour, dash in ((8, "path", False), (12.03998, "warn", False), (14, "compare", True)):
        ax.plot(lambda u, load=load: load + _leak(u), colour, 2.5, dash=dash, samples=600)
    ax.dot(20, 10, "ink")
    ax.dot(51.49, 25.745, "ink", hollow=True)
    ax.dot(38.507, 19.2535, "warn")
    ax.label(59, 6, "the fin removes", "done", 12.5, "end", bold=True)
    ax.label(2, 8.5, "8 W", "path", 12.5, "start", dy=10, bold=True)
    ax.label(2, 12.5, "12.04 W", "warn", 12.5, "start", dy=15, bold=True)
    ax.label(2, 14.5, "14 W", "compare", 12.5, "start", dy=-12, bold=True)
    bx = _panel(f, (392, 46, 240, 240), (0, 24), (0, 60), (4, 10), (0, 4, 8, 12, 16, 20, 24), (0, 20, 40, 60))
    bx.label(0, 60, "settled kelvin above the air", "ink", 13, "start", dx=6, dy=-14)
    bx.label(24, 0, "load in watts", "ink", 12, "end", dy=33)
    load = lambda u: 0.5 * u - _leak(u)  # noqa: E731
    low = [(load(u), u) for u in [1.0756 + (38.507 - 1.0756) * i / 300 for i in range(301)]]
    high = [(load(u), u) for u in [38.507 + (58.8 - 38.507) * i / 200 for i in range(201)]]
    f.poly([(bx.X(a), bx.Y(u)) for a, u in high if a >= 0], "warn", None, 2.2, dash=True)
    f.poly([(bx.X(max(a, 0.0)), bx.Y(u)) for a, u in low], "path", None, 3)
    bx.seg(0, 2, 24, 50, "compare", 2)
    for a, u in ((4, 10), (8, 20), (11, 30)):
        bx.dot(a, u, "ink")
    bx.dot(12.04, 38.507, "warn")
    bx.dot(20, 42, "compare", hollow=True)
    bx.label(13.2, 24, "the curve ends", "warn", 12.5, "start", bold=True)
    bx.label(13.2, 24, "at 12.04 W", "warn", 12.5, "start", dy=17)
    bx.label(23.6, 42, "the engineer's", "compare", 12.5, "end", dy=-41, bold=True)
    bx.label(23.6, 42, "42 K at 20 W", "compare", 12.5, "end", dy=-24)
    bx.label(0.7, 44, "upper crossing:", "warn", 12.5, "start")
    bx.label(0.7, 44, "a threshold, no", "warn", 12.5, "start", dy=17)
    bx.label(0.7, 44, "resting place", "warn", 12.5, "start", dy=34)
    return f


@figure("impl-pool")
def _():
    f = Fig(660, 250, "A swimming pool seen from the side, 25 metres long. Its rim is level. The floor slopes evenly from the shallow end on the left, 1.0 metre below the rim, to the deep end on the right, 2.5 metres below the rim. Two water levels are drawn. The lower one, with the depth d equal to 0.9 metres at the deep end, covers only the right part of the sloping floor, 15 metres of it. The higher one, with d equal to 2.0 metres, reaches from wall to wall. The depths are drawn larger than the lengths.")
    x0, x1, rim, vs = 70, 570, 60, 60
    floor_l, floor_r = rim + 1.0 * vs, rim + 2.5 * vs
    lvl = lambda d: floor_r - d * vs  # noqa: E731
    f.poly([(x0, lvl(2.0)), (x1, lvl(2.0)), (x1, floor_r), (x0, floor_l)], "path", "path", 0, closed=True)
    wet = x1 - (0.9 / 1.5) * (x1 - x0)
    f.poly([(wet, lvl(0.9)), (x1, lvl(0.9)), (x1, floor_r)], "compare", "compare", 0, closed=True)
    f.line(x0, lvl(2.0), x1, lvl(2.0), "path", 2.5)
    f.line(wet, lvl(0.9), x1, lvl(0.9), "compare", 2.5)
    f.poly([(x0, rim), (x0, floor_l), (x1, floor_r), (x1, rim)], "ink", None, 2.5)
    f.line(x0 - 30, rim, x0, rim, "ink", 2.5)
    f.line(x1, rim, x1 + 30, rim, "ink", 2.5)
    f.brace(x0, x1, rim - 8, "25 m", "ink", False, 12.5)
    f.text(x0 - 10, (rim + floor_l) / 2, "1.0 m", "ink", 12.5, "end")
    f.text(x1 + 10, (rim + floor_r) / 2 - 30, "2.5 m", "ink", 12.5, "start")
    f.line(x1 + 44, lvl(0.9), x1 + 44, floor_r, "compare", 1.4)
    f.line(x1 + 39, lvl(0.9), x1 + 49, lvl(0.9), "compare", 1.4)
    f.line(x1 + 39, floor_r, x1 + 49, floor_r, "compare", 1.4)
    f.text(x1 + 52, (lvl(0.9) + floor_r) / 2, "*d*", "compare", 14, "start")
    f.text((x0 + x1) / 2 - 60, lvl(2.0) + 18, "later: it reaches from wall to wall", "path", 12.5, bold=True)
    f.brace(wet, x1, floor_r + 8, "early: only this length is wet", "compare", True, 12.5)
    return f


@figure("impl-ships")
def _():
    f = Fig(660, 420, "A map with your own ship at the origin and north upwards. Another ship starts 4 kilometres east and 3 kilometres north. One track leaves that point in the direction 8 to the west and 5 to the south. It passes a little to the north and west of the origin, and a short line from the origin to the nearest point of the track is marked 424 metres. A second track leaves the same point in the direction 8 to the west and 6 to the south and runs straight through the origin.")
    ax = _panel(f, (60, 30, 420, 360), (-2, 5), (-2, 4), 1, (-2, -1, 1, 2, 3, 4, 5), (-2, -1, 1, 2, 3, 4))
    ax.seg(4, 3, 4 - 8 * 0.72, 3 - 6 * 0.72, "warn", 2.4, arrow=True)
    ax.seg(4, 3, 4 - 8 * 0.72, 3 - 5 * 0.72, "path", 2.8, arrow=True)
    ax.seg(0, 0, -0.2247, 0.3596, "done", 2.4)
    ax.dot(-0.2247, 0.3596, "path")
    ax.dot(4, 3, "ink", "seen first: 5 km away", dx=-4, dy=-16, anchor="end", size=12.5)
    ax.dot(0, 0, "ink")
    ax.label(0, 0, "your ship", "ink", 12.5, "start", dx=10, dy=16)
    f.text(498, 120, "velocity (−8, −5):", "path", 13, "start", bold=True)
    f.text(498, 139, "passes at 424 m", "path", 13, "start")
    f.text(498, 158, "after 32 minutes", "path", 13, "start")
    f.text(498, 206, "velocity (−8, −6):", "warn", 13, "start", bold=True)
    f.text(498, 225, "the bearing stands", "warn", 13, "start")
    f.text(498, 244, "still, a collision", "warn", 13, "start")
    f.text(498, 292, "nearest distance", "done", 13, "start", bold=True)
    ax.label(5, 0, "east", "ink", 12, "start", dx=14)
    ax.label(0, 4, "north", "ink", 12, dy=-20)
    return f


@figure("impl-pass")
def _():
    f = Fig(660, 330, "Left: a figure of eight lying on its side, the shoreline at the level of the pass. It reaches from minus 4.24 to 4.24 across and crosses itself at the origin. Two dashed straight lines through the origin at 45 degrees, y equals x and y equals minus x, touch its two branches there. Right: a curve with a loop in the upper right quarter, whose tip lies at (4.5, 4.5), and two long wings that run off to the upper left and to the lower right. At the origin one branch of the curve touches the horizontal axis and the other touches the vertical axis.")
    ax = _panel(f, (36, 60, 286, 215), (-5, 5), (-3.75, 3.75), 1, (-4, -2, 2, 4), (-2, 2))
    ax.seg(-3.4, -3.4, 3.4, 3.4, "warn", 1.8, dash=True)
    ax.seg(-3.4, 3.4, 3.4, -3.4, "warn", 1.8, dash=True)
    _shore_draw(ax, 81, "path", 3)
    ax.dot(0, 0, "ink")
    ax.label(3.4, 3.4, "*y* = *x*", "warn", 12.5, "start", dx=4, dy=-4)
    ax.label(3.4, -3.4, "*y* = −*x*", "warn", 12.5, "start", dx=4, dy=6)
    ax.label(-5, 3.75, "the shoreline at the level 81", "ink", 13, "start", dy=-30)
    bx = _panel(f, (380, 26, 256, 256), (-5, 6), (-5, 6), 1, (-4, -2, 2, 4), (-4, -2, 2, 4))
    loop = [(9 * t / (1 + t ** 3), 9 * t * t / (1 + t ** 3)) for t in [i / 150 for i in range(151)]]
    loop = loop + [(y, x) for x, y in reversed(loop)]
    f.poly([(bx.X(x), bx.Y(y)) for x, y in loop], "path", None, 3)
    wing = [(9 * t / (1 + t ** 3), 9 * t * t / (1 + t ** 3)) for t in [-0.49 * i / 150 for i in range(151)]]
    f.poly([(bx.X(x), bx.Y(y)) for x, y in wing], "path", None, 3)
    f.poly([(bx.X(y), bx.Y(x)) for x, y in wing], "path", None, 3)
    bx.seg(-1.6, 0, 2.2, 0, "warn", 3.2)
    bx.seg(0, -1.6, 0, 2.2, "warn", 3.2)
    f.poly([(bx.X(x), bx.Y(y)) for x, y in loop[:40]], "path", None, 3)
    f.poly([(bx.X(x), bx.Y(y)) for x, y in loop[-40:]], "path", None, 3)
    bx.dot(0, 0, "ink")
    bx.dot(4.5, 4.5, "ink", "(4.5, 4.5)", dx=20, dy=-24, anchor="end", size=12)
    bx.label(-5, 6, "*x*³ + *y*³ = 9*xy*", "ink", 13, "start", dx=4, dy=-12)
    bx.label(-4.7, -2.6, "tangents at", "warn", 12.5, "start", bold=True)
    bx.label(-4.7, -2.6, "the origin:", "warn", 12.5, "start", dy=17, bold=True)
    bx.label(-4.7, -2.6, "the two axes", "warn", 12.5, "start", dy=34)
    return f


@figure("impl-spiral")
def _():
    f = Fig(660, 420, "A circle of radius 5 round the origin and a chain of 40 straight steps of length 1 that starts on the circle at (3, 4) and runs clockwise. Each step is drawn along the tangent of the circle through the dot it starts from, so each one ends a little further out than it began. The dots leave the circle steadily. After 40 steps, a little less than a full round, the last dot is 8.1 from the origin.")
    ax = _panel(f, (40, 26, 374, 374), (-8.5, 8.5), (-8.5, 8.5), 1, (-5, 5), (-5, 5))
    f.poly([(ax.X(5 * math.cos(math.radians(a))), ax.Y(5 * math.sin(math.radians(a)))) for a in range(0, 361, 2)], "muted", None, 2, closed=True)
    x, y = 3.0, 4.0
    pts = [(x, y)]
    for _i in range(40):
        r = math.hypot(x, y)
        x, y = x + y / r, y - x / r
        pts.append((x, y))
    f.poly([(ax.X(px), ax.Y(py)) for px, py in pts], "warn", None, 1.8)
    for px, py in pts:
        ax.dot(px, py, "path")
    ax.dot(3, 4, "ink", "start (3, 4)", dx=-10, dy=-14, anchor="end", size=12.5)
    f.text(438, 120, "the circle", "muted", 13, "start", bold=True)
    f.text(438, 139, "*x*² + *y*² = 25", "muted", 13, "start")
    f.text(438, 186, "40 steps of length 1,", "warn", 13, "start", bold=True)
    f.text(438, 205, "each along the tangent", "warn", 13, "start")
    f.text(438, 252, "every step adds 1", "path", 13, "start", bold=True)
    f.text(438, 271, "to *x*² + *y*²:", "path", 13, "start")
    f.text(438, 290, "25, 26, 27, …, 65", "path", 13, "start")
    return f


@figure("impl-deq")
def _():
    f = Fig(660, 440, "A square panel with the input z on the horizontal axis and the output of the layer on the vertical axis, both from 0 to 1. A straight line at 45 degrees marks output equal to input. A solid curve, tanh of 0.8 z plus 0.5, starts at 0.46, rises and bends to the right, and crosses the line at 0.82. A staircase starts at 0 on the horizontal axis, goes up to the curve at 0.46, across to the line, up to the curve at 0.70, across to the line, and so on in smaller and smaller steps into the crossing. A dashed curve for the weight 1 in place of 0.8 lies a little higher and crosses the line at 0.88.")
    ax = _panel(f, (64, 32, 360, 360), (0, 1), (0, 1), 0.1, (0, 0.2, 0.4, 0.6, 0.8, 1.0), (0.2, 0.4, 0.6, 0.8, 1.0), fmt=_one)
    ax.plot(lambda z: z, "ink", 2)
    ax.plot(lambda z: math.tanh(z + 0.5), "compare", 2.2, dash=True)
    ax.plot(lambda z: math.tanh(0.8 * z + 0.5), "path", 3)
    z = 0.0
    stairs = [(0.0, 0.0)]
    for _i in range(9):
        new = math.tanh(0.8 * z + 0.5)
        stairs += [(z, new), (new, new)]
        z = new
    f.poly([(ax.X(a), ax.Y(b)) for a, b in stairs], "warn", None, 1.8)
    ax.dot(0.819637, 0.819637, "ink")
    ax.dot(0.881225, 0.881225, "compare", hollow=True)
    ax.label(0, 0.23, "layer 1", "warn", 12, "start", dx=8)
    ax.label(0.4621, 0.56, "layer 2", "warn", 12, "end", dx=-8)
    ax.label(0.3, 0.3, "output = input", "ink", 12.5, "start", dx=10, dy=10)
    f.text(446, 110, "the layer,", "path", 13, "start", bold=True)
    f.text(446, 129, "tanh(0.8*z* + 0.5)", "path", 13, "start")
    f.text(446, 176, "its fixed point: 0.8196", "ink", 13, "start", bold=True)
    f.text(446, 223, "the stack of layers,", "warn", 13, "start", bold=True)
    f.text(446, 242, "one step for each", "warn", 13, "start")
    f.text(446, 289, "weight 1 in place of 0.8:", "compare", 13, "start", bold=True)
    f.text(446, 308, "the crossing moves to 0.8812", "compare", 13, "start")
    ax.label(1, 0, "input *z*", "ink", 12, "end", dy=33)
    ax.label(0, 1, "output", "ink", 12, "start", dx=8, dy=-14)
    return f


# -- 9.9 linear approximation and error propagation --------------------------------


def _age(s):
    """The radiocarbon age in thousand years for the share s of carbon-14 that is left."""
    return -8.267 * math.log(s)


@figure("lin-dating")
def _():
    f = Fig(680, 350, "Two panels. Left: the age in thousand years against the share that is left, from 0 to 0.8. The curve comes down steeply from the top left and flattens to the right. Three dots lie on it: A at the share 0.67 and 3,311 years, where the curve is nearly level, with the note plus or minus 37 years; B at 0.05 and 24,766 years, with the note minus 482 and plus 511; C at 0.004 and 45,646 years, where the curve is nearly upright, with the note minus 4,626 and plus 11,460. Right: the curve near C, for shares from 0 to 0.01 and ages from 36 to 60 thousand years. A thick bar on the lower edge runs from 0.001 to 0.007. Thin lines carry its two ends and its middle up to the curve and across to the left edge, where a thick bar runs from 41,020 to 57,106, with the middle at 45,646 far below its centre. A dashed straight line touches the curve at C, and two open dots on it mark where it would put the ends: 6,200 years above and below the middle.")
    ax = Axes(f, (58, 44, 262, 246), (0, 0.8), (0, 60), grid=(0.2, 10), ticks=(0.2, 10), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (0, 0.2, 0.4, 0.6, 0.8), (0, 20, 40, 60))
    ax.label(0, 60, "thousand years", "ink", 13, "start", dx=10, dy=-12)
    ax.label(0.8, 0, "share that is left", "ink", 13, "end", dy=33)
    ax.plot(_age, "path", 2.8, domain=(0.00072, 0.8), samples=900)
    for name, s, note, dy in (("A", 0.670, "A: ±37 years", -24), ("B", 0.050, "B: −482 and +511", -4), ("C", 0.004, "C: −4,626 and +11,460", -4)):
        ax.dot(s, _age(s), "ink")
        ax.label(s, _age(s), note, "ink", 12.5, "middle" if name == "A" else "start", dx=0 if name == "A" else 10, dy=dy, bold=True)
    bx = Axes(f, (412, 44, 230, 246), (0, 0.010), (36, 60), grid=(0.002, 4), ticks=(0.002, 4), xname="", yname="", tick_labels=False)
    _edge_labels(bx, (0, 0.002, 0.004, 0.006, 0.008, 0.010), (), lambda v: f"{v:.3f}")
    _edge_labels(bx, (), (36, 44, 52, 60))
    bx.label(0, 60, "thousand years", "ink", 13, "start", dx=10, dy=-12)
    bx.label(0.010, 36, "share", "ink", 13, "end", dy=33)
    slope = -8.267 / 0.004
    line = lambda s: _age(0.004) + slope * (s - 0.004)  # noqa: E731
    bx.seg(0.0004, line(0.0004), 0.0086, line(0.0086), "done", 1.6, dash=True)
    for s in (0.001, 0.004, 0.007):
        bx.seg(s, 36, s, _age(s), "muted", 1.1, dash=True)
        bx.seg(s, _age(s), 0, _age(s), "muted", 1.1, dash=True)
    bx.plot(_age, "path", 2.8, domain=(0.00072, 0.010), samples=900)
    bx.seg(0.001, 36, 0.007, 36, "compare", 5)
    bx.seg(0, _age(0.007), 0, _age(0.001), "warn", 5)
    bx.dot(0.001, line(0.001), "done", hollow=True)
    bx.dot(0.007, line(0.007), "done", hollow=True)
    bx.dot(0.004, _age(0.004), "ink")
    bx.label(0.004, _age(0.004), "C", "ink", 13, "start", dx=8, dy=-10, bold=True)
    bx.label(0.0012, _age(0.001), "57,106", "warn", 12, "start", dx=6, dy=-2, bold=True)
    bx.label(0.0072, _age(0.007), "41,020", "warn", 12, "start", dx=6, dy=-8, bold=True)
    bx.label(0.0046, 54.6, "the line says ±6,200", "done", 12, "start")
    return f


@figure("lin-line")
def _():
    f = Fig(640, 330, "A curve that rises and flattens, and its tangent line at a point above the place a on the horizontal axis. A step h to the right leads to the place a plus h. Three lengths are marked there. From the axis up to the height of the point: the value f of a, which is known. From that height up to the tangent line: the rate times the step. And the short piece between the tangent line and the curve, which lies below it: the miss.")
    ax = Axes(f, (60, 26, 500, 252), (0, 6.6), (0, 9.2), grid=0, ticks=0, xname="", yname="", tick_labels=False)
    g = lambda x: 3 * math.sqrt(x)  # noqa: E731
    a, h = 2.0, 2.6
    m = 3 / (2 * math.sqrt(a))
    ya, yl, yc = g(a), g(a) + m * h, g(a + h)
    ax.seg(a, 0, a, ya, "muted", 1.2, dash=True)
    ax.seg(a, ya, a + h, ya, "muted", 1.2, dash=True)
    ax.seg(a + h, 0, a + h, ya, "path", 4)
    ax.seg(a + h, ya, a + h, yl, "done", 4)
    ax.seg(a + h + 0.1, yc, a + h + 0.1, yl, "warn", 4)
    ax.seg(0.5, ya + m * (0.5 - a), 6.3, ya + m * (6.3 - a), "done", 1.8)
    ax.plot(g, "path", 3, domain=(0.2, 6.3))
    ax.dot(a, ya, "ink")
    ax.label(a, 0, "*a*", "ink", 14, "middle", dy=16)
    ax.label(a + h, 0, "*a* + *h*", "ink", 14, "middle", dy=16)
    f.brace(ax.X(a), ax.X(a + h), ax.Y(ya) + 8, "the step *h*")
    ax.label(a + h, ya / 2, "the value *f*(*a*)", "path", 13, "start", dx=12, bold=True)
    ax.label(a + h, (ya + yc) / 2, "rate times step:", "done", 13, "start", dx=12, bold=True)
    ax.label(a + h, (ya + yc) / 2, "*f*′(*a*) · *h*", "done", 13, "start", dx=12, dy=17, bold=True)
    ax.label(a + h, yl, "the miss", "warn", 13, "end", dx=-6, dy=-12, bold=True)
    ax.label(6.3, g(6.3), "the curve", "path", 13, "start", dx=7, dy=4)
    ax.label(6.3, ya + m * (6.3 - a), "the tangent", "done", 13, "start", dx=7)
    return f


@figure("lin-gap")
def _():
    f = Fig(680, 320, "Two panels. Left: the square root of x from 0 to 100 and its tangent line at 25, which runs from 2.5 at the left edge to 12.5 at the right edge. The two touch at 25 and separate on both sides, the line above the curve. Short vertical bars mark the gap at 61, where it is 0.79, and at 100, where it is 2.5. Right: the slope against x from 25 to 100. The slope of the line is a level line at 0.1. The slope of the curve starts at 0.1 and falls, to 0.064 at 61 and 0.05 at 100. The region between the two, from 25 to 61, is shaded, and a vertical bar at 61 marks the distance between them there.")
    ax = Axes(f, (52, 40, 262, 226), (0, 100), (0, 13), grid=(25, 2.5), ticks=(25, 2.5), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (0, 25, 50, 75, 100), (0, 5, 10))
    ax.label(100, 0, "*x*", "ink", 13, "end", dy=33)
    ax.seg(0, 2.5, 100, 12.5, "done", 1.8)
    ax.plot(math.sqrt, "path", 2.8, domain=(0, 100), samples=600)
    for x in (61, 100):
        ax.seg(x, math.sqrt(x), x, 5 + 0.1 * (x - 25), "warn", 4)
    ax.dot(25, 5, "ink")
    ax.label(61, 8.6, "gap 0.79", "warn", 12.5, "end", dx=-8, dy=-8, bold=True)
    ax.label(100, 12.5, "gap 2.5", "warn", 12.5, "end", dx=-8, dy=-2, bold=True)
    ax.label(72, math.sqrt(72), "the root", "path", 12.5, "start", dx=2, dy=16)
    ax.label(84, 10.9, "the line", "done", 12.5, "end", dx=-8, dy=-8)
    bx = Axes(f, (402, 40, 240, 226), (25, 100), (0.04, 0.11), grid=(25, 0.01), ticks=(25, 0.01), xname="", yname="", tick_labels=False)
    _edge_labels(bx, (25, 50, 75, 100), ())
    _edge_labels(bx, (), (0.04, 0.06, 0.08, 0.10), lambda v: f"{v:.2f}")
    bx.label(25, 0.11, "slope", "ink", 13, "start", dx=10, dy=-12)
    bx.label(100, 0.04, "*x*", "ink", 13, "end", dy=33)
    slope = lambda x: 0.5 / math.sqrt(x)  # noqa: E731
    xs = [25 + 36 * i / 60 for i in range(61)]
    bx.area([(25, 0.1), (61, 0.1)] + [(x, slope(x)) for x in reversed(xs)], "warn")
    bx.seg(25, 0.1, 100, 0.1, "done", 2)
    bx.plot(slope, "path", 2.8, domain=(25, 100))
    bx.seg(61, slope(61), 61, 0.1, "warn", 4)
    bx.label(98, 0.1, "the line keeps 0.1", "done", 12.5, "end", dy=-10)
    bx.label(64, 0.0525, "the curve", "path", 12.5, "start")
    bx.label(61, 0.083, "the stray", "warn", 12.5, "start", dx=8, bold=True)
    bx.label(61, 0.083, "of the slope", "warn", 12.5, "start", dx=8, dy=15, bold=True)
    return f


@figure("lin-dy")
def _():
    f = Fig(680, 310, "Two panels with the same curve, which bends upward, and its tangent line at a point. Left: a step dx to the right. A vertical bar at the end of the step has two parts. The lower part reaches from the height of the point up to the tangent line and is labelled dy. The upper part reaches from the tangent line up to the curve and is labelled gap. A bracket over both parts is labelled delta y. Right: half the step. The part dy is half as long as on the left, and the gap is a quarter as long.")
    g = lambda x: 0.5 * x * x  # noqa: E731
    for i, dx in enumerate((2.0, 1.0)):
        ax = Axes(f, (36 + i * 330, 30, 280, 226), (0, 3.7), (0, 5.2), grid=0, ticks=0, xname="", yname="", tick_labels=False)
        x1 = 1 + dx
        ax.seg(1, 0.5, x1, 0.5, "muted", 1.2, dash=True)
        ax.seg(0.55, 0.05, 3.55, 3.05, "done", 1.8)
        ax.plot(g, "path", 3, domain=(0, 3.2))
        ax.seg(x1, 0.5, x1, 0.5 + dx, "done", 5)
        ax.seg(x1, 0.5 + dx, x1, g(x1), "warn", 5)
        ax.dot(1, 0.5, "ink")
        f.brace(ax.X(1), ax.X(x1), ax.Y(0.5) + 8, "*dx*")
        ax.label(x1, 0.5 + dx / 2, "*dy*", "done", 14, "start", dx=10, bold=True)
        ax.label(x1, g(x1), "gap", "warn", 13, "end", dx=-8, dy=-9, bold=True)
        bx = ax.X(x1) + 38
        f.line(bx, ax.Y(0.5), bx, ax.Y(g(x1)), "ink", 1.3)
        f.line(bx - 4, ax.Y(0.5), bx + 4, ax.Y(0.5), "ink", 1.3)
        f.line(bx - 4, ax.Y(g(x1)), bx + 4, ax.Y(g(x1)), "ink", 1.3)
        f.text(bx + 8, (ax.Y(0.5) + ax.Y(g(x1))) / 2, "Δ*y*", "ink", 14, "start")
        f.text(36 + i * 330 + 140, 284, ("a step *dx*", "half the step")[i], "ink", 13)
    return f


@figure("lin-box")
def _():
    f = Fig(640, 370, "The litres at the pump on the horizontal axis, from 40.5 to 42.1, and the kilometres on the vertical axis, from 603 to 621. Slanting lines that are nearly parallel and evenly spaced mark the places of equal consumption, from 6.55 at the top left to 6.95 at the bottom right, in steps of 0.05. A rectangle reaches from 40.8 to 41.8 litres and from 606 to 618 kilometres. A dot in its middle, at 41.3 litres and 612 kilometres, lies on the line 6.75. The lower right corner of the rectangle lies on the line 6.90 and the upper left corner on the line 6.60.")
    ax = Axes(f, (86, 44, 440, 266), (40.5, 42.1), (603, 621), grid=(0.5, 3), ticks=(0.5, 3), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (40.5, 41, 41.5, 42), (603, 606, 609, 612, 615, 618, 621))
    ax.label(40.5, 621, "kilometres", "ink", 13, "start", dx=10, dy=-26)
    ax.label(42.1, 603, "litres", "ink", 13, "end", dy=33)
    f.rect(ax.X(40.8), ax.Y(618), ax.X(41.8) - ax.X(40.8), ax.Y(606) - ax.Y(618), "compare", "compare", 0)
    for k in range(9):
        c = 6.55 + 0.05 * k
        main = abs(c - 6.75) < 1e-9
        ax.plot(lambda v, c=c: 100 * v / c, "path" if main else "muted", 2.2 if main else 1.2)
        right = 100 * 42.1 / c
        if right <= 621:
            ax.label(42.1, right, f"{c:.2f}", "path" if main else "muted", 12, "start", dx=16)
        else:
            ax.label(621 * c / 100, 621, f"{c:.2f}", "path" if main else "muted", 12, "middle", dy=-9)
    f.rect(ax.X(40.8), ax.Y(618), ax.X(41.8) - ax.X(40.8), ax.Y(606) - ax.Y(618), "compare", None, 2)
    ax.dot(41.3, 612, "ink")
    ax.label(41.3, 612, "6.75", "ink", 13, "start", dx=9, dy=12, bold=True)
    ax.dot(41.8, 606, "warn")
    ax.label(41.8, 606, "highest: 6.90", "warn", 12.5, "end", dx=-8, dy=-12, bold=True)
    ax.dot(40.8, 618, "new")
    ax.label(40.8, 618, "lowest: 6.60", "new", 12.5, "start", dx=8, dy=15, bold=True)
    ax.label(41.3, 606, "pump: ±0.5 litres", "compare", 12, "middle", dy=15)
    ax.label(41.8, 613.5, "±6 km", "compare", 12, "start", dx=8)
    return f


@figure("lin-legs")
def _():
    f = Fig(680, 250, "Two right triangles. Left: a level leg of 0.082 and an upright leg of 0.066, with a hypotenuse of 0.105. Below the triangle the two legs are laid end to end in one straight bar of 0.148. Right: a long level leg of 0.79 and a short upright leg of 0.26. The hypotenuse, 0.83, is hardly longer than the long leg. Below it the two legs laid end to end make a bar of 1.05.")
    for x0, k, a, b, la, lb, lc, ls in ((50, 1500, 0.082, 0.066, "0.082", "0.066", "0.105", "end to end: 0.148"), (376, 250, 0.794, 0.257, "0.79", "0.26", "0.83", "end to end: 1.05")):
        y0 = 150
        w, h = a * k, b * k
        f.poly([(x0, y0), (x0 + w, y0), (x0 + w, y0 - h)], "muted", "done", 0, closed=True)
        f.line(x0, y0, x0 + w, y0, "compare", 3.5)
        f.line(x0 + w, y0, x0 + w, y0 - h, "new", 3.5)
        f.line(x0, y0, x0 + w, y0 - h, "done", 3.5)
        f.poly([(x0 + w - 11, y0), (x0 + w - 11, y0 - 11), (x0 + w, y0 - 11)], "ink", None, 1.1)
        f.text(x0 + w / 2, y0 + 15, la, "compare", 13, "middle", True)
        f.text(x0 + w + 9, y0 - h / 2, lb, "new", 13, "start", True)
        f.text(x0 + w / 2 - 10, y0 - h / 2 - 14, lc, "done", 13, "end", True)
        f.line(x0, y0 + 50, x0 + w, y0 + 50, "compare", 3.5)
        f.line(x0 + w, y0 + 50, x0 + w + h, y0 + 50, "new", 3.5)
        f.line(x0 + w, y0 + 44, x0 + w, y0 + 56, "ink", 1.2)
        f.text(x0 + (w + h) / 2, y0 + 70, ls, "ink", 13)
    return f


@figure("lin-budget")
def _():
    f = Fig(640, 290, "Top: three level bars for the contributions in per cent. The bar of the mass is very short, 0.066. The bar of the diameter is long, 0.794. The bar of the height is in between, 0.257. Bottom: one bar for the sum of the squares, 0.700, cut into three parts. The part of the diameter, 0.630, fills nine tenths of the bar. The part of the height, 0.066, fills most of the rest, and the part of the mass, 0.004, is a sliver at the end.")
    names, pc, sq = ("mass", "diameter", "height"), (0.066, 0.794, 0.257), (0.004, 0.630, 0.066)
    colours = ("new", "warn", "compare")
    x0, k = 120, 520
    f.text(x0, 24, "contributions in per cent", "ink", 13, "start")
    for i in range(3):
        y = 40 + 30 * i
        f.rect(x0, y, pc[i] * k, 20, colours[i], "solid-" + colours[i], 1)
        f.text(x0 - 10, y + 10, names[i], "ink", 13, "end")
        f.text(x0 + pc[i] * k + 8, y + 10, f"{pc[i]:.3f}", colours[i], 13, "start", True)
    f.text(x0, 168, "their squares, which add up to 0.700", "ink", 13, "start")
    k2 = 440 / 0.700
    x = x0
    for i in (1, 2, 0):
        f.rect(x, 184, sq[i] * k2, 26, colours[i], "solid-" + colours[i], 1)
        x += sq[i] * k2
    f.text(x0 + sq[1] * k2 / 2, 228, "diameter: 0.630", "warn", 13, "middle", True)
    f.text(x0 + sq[1] * k2 + sq[2] * k2 / 2, 228, "height: 0.066", "compare", 13, "middle", True)
    f.text(x0 + 440 + 6, 254, "mass: 0.004", "new", 13, "end", True)
    f.line(x0 + 440 - 1, 212, x0 + 440 - 1, 244, "new", 1.1)
    return f


def _carry(f, ax, fn, x1, x2, values=None):
    """A doubt on the horizontal axis, carried through the curve to the vertical axis."""
    lo, hi = ax.yr[0], ax.xr[0]
    for x in (x1, x2):
        ax.seg(x, lo, x, fn(x), "muted", 1.1, dash=True)
        ax.seg(x, fn(x), hi, fn(x), "muted", 1.1, dash=True)
    ax.seg(x1, lo, x2, lo, "compare", 5)
    if values is None:
        n = 200
        ys = [fn(x1 + (x2 - x1) * i / n) for i in range(n + 1)]
        ax.seg(hi, min(ys), hi, max(ys), "warn", 5)
    else:
        for v in values:
            ax.dot(hi, v, "warn")


@figure("lin-fail")
def _():
    f = Fig(680, 250, "Four small panels. In each, a thick bar on the horizontal axis marks a doubt of the input, thin lines carry its ends up to a curve and across to the vertical axis, and a thick bar there marks the results. First panel, a level tangent: the doubt sits around the top of a hill, both ends land at the same height below the top, and the bar of results hangs down from the top. Second panel, an upright tangent: a root curve that starts straight up, a short bar of doubt at its start and a long bar of results. Third panel, a long step: a curve that falls steeply and then flattens, a wide doubt, and a bar of results that reaches much further above the middle than below it. Fourth panel, a jump: a level stretch, then a higher level stretch, with the doubt across the jump, and two separate dots as the only results.")
    hill = lambda x: 4 - (x - 3) ** 2  # noqa: E731
    root = lambda x: 2 * math.sqrt(x)  # noqa: E731
    fall = lambda x: 4 / x  # noqa: E731
    step = lambda x: 1.2 if x < 3 else 3.8  # noqa: E731
    titles = ("a level tangent", "an upright tangent", "a long step", "a jump")
    for i in range(4):
        ax = Axes(f, (34 + i * 163, 30, 130, 150), (0, 6), (0, 5), grid=0, ticks=0, xname="", yname="", tick_labels=False)
        if i == 0:
            _carry(f, ax, hill, 2.1, 3.9)
            ax.plot(hill, "path", 2.8, domain=(1, 5))
            ax.dot(3, 4, "ink")
        elif i == 1:
            _carry(f, ax, root, 0.0, 0.8)
            ax.plot(root, "path", 2.8, domain=(0, 5.8))
        elif i == 2:
            _carry(f, ax, fall, 0.9, 3.5)
            ax.plot(fall, "path", 2.8, domain=(0.82, 5.8))
            ax.seg(2.2, 0, 2.2, fall(2.2), "muted", 1.1, dash=True)
            ax.seg(2.2, fall(2.2), 0, fall(2.2), "muted", 1.1, dash=True)
            ax.dot(2.2, fall(2.2), "ink")
        else:
            _carry(f, ax, step, 2.3, 3.7, values=(1.2, 3.8))
            ax.seg(0.4, 1.2, 3, 1.2, "path", 2.8)
            ax.seg(3, 3.8, 5.8, 3.8, "path", 2.8)
            ax.dot(3, 1.2, "path", hollow=True)
            ax.dot(3, 3.8, "path")
        f.text(34 + i * 163 + 65, 206, titles[i], "ink", 13)
    return f


def _balance(f, x, y, w, reading):
    """A balance: a box with a display, a short post and a pan. Returns the height of the pan."""
    f.rect(x, y, w, 34, "ink", "muted", 1.5, r=4)
    f.rect(x + w / 2 - 34, y + 7, 68, 20, "ink", None, 1.1, r=2)
    f.text(x + w / 2, y + 17, reading, "ink", 13, "middle", True, True)
    f.line(x + w / 2, y, x + w / 2, y - 8, "ink", 1.5)
    f.line(x + 8, y - 8, x + w - 8, y - 8, "ink", 3)
    return y - 8


def _glass(f, x, y, w, h, level):
    """A glass with water up to `level` pixels below its rim."""
    f.rect(x, y + level, w, h - level, "path", "path", 0)
    f.poly([(x, y), (x, y + h), (x + w, y + h), (x + w, y)], "ink", None, 1.6)


@figure("lin-ring")
def _():
    f = Fig(680, 300, "Three small drawings of a balance. First: a ring lies on the pan, and the display shows 7.52 grams. Second: the balance stands on a bench, and the ring hangs on a thread from a hook under the balance into a glass of water below the bench. The display shows 7.03 grams. Under these two drawings stands the difference, 0.49 grams. Third, to the right of a dividing line: a glass of water stands on the pan, and the ring hangs in the water on a thread from a stand beside the balance, without touching the glass. The display shows 0.49 grams directly.")
    f.text(180, 20, "two readings and a difference", "ink", 13)
    pan = _balance(f, 30, 196, 116, "7.52 g")
    f.circle(88, pan - 11, 9, "warn", None, 3)
    f.text(88, 252, "in air", "ink", 13)
    f.line(184, 128, 336, 128, "ink", 2.5)
    f.line(192, 128, 192, 236, "ink", 1.5)
    f.line(328, 128, 328, 236, "ink", 1.5)
    _balance(f, 204, 94, 112, "7.03 g")
    _glass(f, 232, 160, 56, 74, 14)
    f.line(260, 128, 260, 198, "ink", 1.1)
    f.circle(260, 207, 9, "warn", None, 3)
    f.text(260, 252, "in water", "ink", 13)
    f.text(180, 280, "7.52 − 7.03 = 0.49 g", "ink", 13, "middle", True)
    f.line(372, 34, 372, 284, "muted", 1.1, dash=True)
    f.text(526, 20, "one reading", "ink", 13)
    pan = _balance(f, 430, 196, 140, "0.49 g")
    _glass(f, 472, pan - 76, 56, 74, 14)
    f.line(616, 230, 616, 56, "ink", 2.5)
    f.line(594, 230, 638, 230, "ink", 2.5)
    f.line(616, 56, 500, 56, "ink", 2.5)
    f.line(500, 56, 500, pan - 40, "ink", 1.1)
    f.circle(500, pan - 31, 9, "warn", None, 3)
    f.text(500, 252, "the display was set to zero", "ink", 13)
    f.text(500, 270, "before the ring went in", "ink", 13)
    return f


_CELL = ((0, 2.50), (10, 3.00), (20, 3.20), (40, 3.26), (60, 3.29), (80, 3.32), (90, 3.34), (100, 3.45))


@figure("lin-battery")
def _():
    f = Fig(640, 330, "The voltage of a cell at rest against its charge from 0 to 100 per cent, as eight dots joined by straight pieces. The voltage rises steeply from 2.5 volts at 0 per cent to 3.2 volts at 20 per cent. From there to 90 per cent the line is nearly level: 3.26 at 40, 3.29 at 60, 3.32 at 80 and 3.34 at 90 per cent. Over the last ten per cent it rises steeply again, to 3.45 volts.")
    ax = Axes(f, (70, 36, 500, 240), (0, 100), (2.4, 3.6), grid=(20, 0.2), ticks=(20, 0.2), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (0, 20, 40, 60, 80, 100), ())
    _edge_labels(ax, (), (2.4, 2.6, 2.8, 3.0, 3.2, 3.4, 3.6), lambda v: f"{v:.1f}")
    ax.label(0, 3.6, "volts", "ink", 13, "start", dx=10, dy=-12)
    ax.label(100, 2.4, "charge in per cent", "ink", 13, "end", dy=33)
    f.poly([(ax.X(q), ax.Y(v)) for q, v in _CELL], "path", None, 2.8)
    for q, v in _CELL:
        ax.dot(q, v, "path")
    return f


@figure("lin-adv")
def _():
    f = Fig(640, 340, "The change of a sum against the number of inputs n, from 0 to 800, with both axes in the same unit. A straight line rises from 0 to 784 at n equal to 784: errors with signs chosen by an opponent. A second curve, the root of n, rises quickly at first and then hardly at all, and reaches only 28 at n equal to 784: errors with signs chosen by chance. Dots mark both curves at 784.")
    ax = Axes(f, (76, 36, 480, 250), (0, 800), (0, 800), grid=(200, 200), ticks=(200, 200), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (0, 200, 400, 600, 800), (0, 200, 400, 600, 800))
    ax.label(0, 800, "change of the sum", "ink", 13, "start", dx=10, dy=-12)
    ax.label(800, 0, "number of inputs *n*", "ink", 13, "end", dy=33)
    ax.plot(lambda n: n, "warn", 2.8, domain=(0, 784))
    ax.plot(math.sqrt, "path", 2.8, domain=(0, 784), samples=800)
    ax.dot(784, 784, "warn")
    ax.dot(784, 28, "path")
    ax.label(784, 784, "784", "warn", 13, "start", dx=9, bold=True)
    ax.label(784, 28, "28", "path", 13, "start", dx=9, dy=-2, bold=True)
    ax.label(430, 430, "an opponent: *n*", "warn", 13, "end", dx=-12, dy=-8, bold=True)
    ax.label(430, math.sqrt(430), "chance: √*n*", "path", 13, "middle", dy=-16, bold=True)
    return f


# -- 9.10 the second derivative --------------------------------


_SHARE = (4, 10, 19, 31, 42, 50, 55)


@figure("sec-campaign")
def _():
    f = Fig(680, 340, "Two panels. Left: the share of adults with a first dose at the end of weeks 0 to 6: 4, 10, 19, 31, 42, 50 and 55 per cent, joined by a line that is steepest around week 3. A dashed level line marks the target of 70. Four straight dashed lines start at the points of weeks 3, 4, 5 and 6 and reach the target in weeks 6.25, 6.5, 7.5 and 9. A dashed curve starts at week 6 and levels off at 57. Right: a bar for the gain of each week, 6, 9, 12, 11, 8 and 5, and above the bars from week 2 on the change of the gain: +3, +3, −1, −3 and −3.")
    ax = _panel(f, (52, 40, 330, 242), (0, 10), (0, 80), (1, 10), (0, 2, 4, 6, 8, 10), (0, 20, 40, 60, 80))
    ax.label(0, 80, "per cent", "ink", 13, "start", dx=10, dy=-12)
    ax.label(10, 0, "end of week", "ink", 13, "end", dy=33)
    ax.seg(0, 70, 10, 70, "ink", 1.4, dash=True)
    ax.label(0.2, 70, "the target", "ink", 12.5, "start", dy=-9)
    for w in (3, 4, 5, 6):
        gain = _SHARE[w] - _SHARE[w - 1]
        end = w + (70 - _SHARE[w]) / gain
        ax.seg(w, _SHARE[w], end, 70, "compare", 1.6, dash=True)
        ax.dot(end, 70, "compare", hollow=True)
    ax.plot(lambda t: 55 + 3.5 * (t - 6) - 1.5 * (t - 6) ** 2 if t < 7.17 else 57.04, "warn", 2, domain=(6, 10), dash=True)
    ax.label(10, 57, "the nurse: 57", "warn", 12.5, "end", dy=18, bold=True)
    for w in range(6):
        ax.seg(w, _SHARE[w], w + 1, _SHARE[w + 1], "path", 2.8)
    for w, s in enumerate(_SHARE):
        ax.dot(w, s, "path")
    bx = _panel(f, (438, 40, 212, 242), (0.4, 6.6), (0, 16), (1, 2), (1, 2, 3, 4, 5, 6), (0, 4, 8, 12))
    bx.label(0.4, 16, "gain in the week", "ink", 13, "start", dx=8, dy=-12)
    bx.label(6.6, 0, "week", "ink", 13, "end", dy=33)
    half = (bx.X(1) - bx.X(0.4)) * 0.62
    for w in range(1, 7):
        gain = _SHARE[w] - _SHARE[w - 1]
        f.rect(bx.X(w) - half, bx.Y(gain), 2 * half, bx.Y(0) - bx.Y(gain), "path", "path", 1.2)
        if w > 1:
            c = gain - (_SHARE[w - 1] - _SHARE[w - 2])
            bx.label(w, gain, f"{c:+d}".replace("-", "−"), "done" if c > 0 else "warn", 14, "middle", dy=-11, bold=True)
    return f


@figure("sec-four")
def _():
    f = Fig(660, 420, "Four small panels in two rows. Each shows a curve with three short tangent pieces, early, in the middle and late. Upper left: a rising curve that gets steeper, slope positive, second derivative positive. Upper right: a rising curve that gets flatter, slope positive, second derivative negative. Lower left: a falling curve that gets flatter, slope negative, second derivative positive. Lower right: a falling curve that gets steeper, slope negative, second derivative negative.")
    up = lambda x: 0.4 + 3.2 * x * x  # noqa: E731
    cases = (
        ("rises, faster and faster", "*f*′ > 0,  *f*″ > 0", up, lambda x: 6.4 * x),
        ("rises, slower and slower", "*f*′ > 0,  *f*″ < 0", lambda x: 4 - up(1 - x), lambda x: 6.4 * (1 - x)),
        ("falls, slower and slower", "*f*′ < 0,  *f*″ > 0", lambda x: up(1 - x), lambda x: -6.4 * (1 - x)),
        ("falls, faster and faster", "*f*′ < 0,  *f*″ < 0", lambda x: 4 - up(x), lambda x: -6.4 * x),
    )
    for i, (name, signs, g, slope) in enumerate(cases):
        x0, y0 = 30 + (i % 2) * 320, 30 + (i // 2) * 200
        ax = Axes(f, (x0, y0, 280, 130), (0, 1), (0, 4), grid=0, ticks=0, xname="", yname="", tick_labels=False)
        colour = "done" if "″ > 0" in signs else "warn"
        ax.plot(g, "path", 2.8, domain=(0, 1))
        for x in (0.15, 0.5, 0.85):
            w = 0.13 / math.hypot(1, slope(x) * 130 / 4 / 280)
            ax.seg(x - w, g(x) - w * slope(x), x + w, g(x) + w * slope(x), colour, 3.4)
            ax.dot(x, g(x), "ink")
        f.text(x0 + 140, y0 - 11, name, "ink", 13.5, bold=True)
        f.text(x0 + 140, y0 + 150, signs, colour, 13.5, bold=True)
    return f


@figure("sec-bend")
def _():
    f = Fig(680, 300, "Two panels. Left: a curve shaped like a bowl. Three tangents touch it and lie below it everywhere else. A chord joins two of its points and lies above the curve between them. Right: a curve shaped like a dome. Its three tangents lie above it, and its chord lies below it.")
    for i, (title, sign) in enumerate((("convex: *f*″ > 0", 1), ("concave: *f*″ < 0", -1))):
        g = (lambda x: 1.3 + 0.35 * (x - 3.8) ** 2) if sign > 0 else (lambda x: 5.9 - 0.35 * (x - 3.8) ** 2)
        d = lambda x, s=sign: 0.7 * s * (x - 3.8)  # noqa: E731
        ax = Axes(f, (24 + i * 336, 40, 300, 230), (0, 7.6), (0, 7.2), grid=0, ticks=0, xname="", yname="", tick_labels=False)
        for a in (1.2, 3.8, 5.8):
            w = {1.2: 1.05, 3.8: 1.35, 5.8: 1.0}[a]
            ax.seg(a - w, g(a) - w * d(a), a + w, g(a) + w * d(a), "done", 2)
        p, q = 2.2, 7.1
        ax.seg(p, g(p), q, g(q), "compare", 2.2)
        ax.plot(g, "path", 3, domain=(0.05, 7.55))
        for a in (1.2, 3.8, 5.8):
            ax.dot(a, g(a), "done")
        for a in (p, q):
            ax.dot(a, g(a), "compare")
        f.text(24 + i * 336 + 150, 24, title, "ink", 14, bold=True)
        ax.label(4.9, g(p) + (g(q) - g(p)) * 2.7 / 4.9, "a chord", "compare", 13, "end", dx=-4, dy=-12 if sign > 0 else 20, bold=True)
        ax.label(3.8, g(3.8), "a tangent", "done", 13, "middle", dx=-14, dy=20 if sign > 0 else -14, bold=True)
    return f


@figure("sec-rain")
def _():
    f = Fig(620, 330, "The yield in tonnes for each hectare against the rain in hundred millimetres, from 0 to 8. The curve rises, flattens and has its top near 6. Dots mark 4.0 tonnes at 2, 6.4 tonnes at 4 and 7.2 tonnes at 6. A straight line joins the dots at 2 and 6. Its middle, above 4, is at 5.6, and a thick bar reaches from there up to the curve at 6.4.")
    ax = _panel(f, (58, 34, 500, 246), (0, 8), (0, 8), (1, 1), tuple(range(0, 9)), (0, 2, 4, 6, 8))
    ax.label(0, 8, "tonnes", "ink", 13, "start", dx=10, dy=-12)
    ax.label(8, 0, "rain in hundred millimetres", "ink", 13, "end", dy=33)
    g = lambda w: 2.4 * w - 0.2 * w * w  # noqa: E731
    ax.plot(g, "path", 3, domain=(1, 7))
    ax.seg(2, 4.0, 6, 7.2, "compare", 2.2)
    ax.seg(4, 5.6, 4, 6.4, "warn", 5)
    for w, note, dx, dy in ((2, "dry year: 4.0", 12, 14), (6, "wet year: 7.2", 0, -14)):
        ax.dot(w, g(w), "compare")
        ax.label(w, g(w), note, "ink", 13, "start" if w == 2 else "middle", dx=dx, dy=dy)
    ax.dot(4, 6.4, "path")
    ax.label(4, 6.4, "every year the same: 6.4", "path", 13, "end", dx=-8, dy=-12, bold=True)
    ax.dot(4, 5.6, "compare")
    ax.label(4, 5.6, "average of the two: 5.6", "compare", 13, "start", dx=10, dy=17, bold=True)
    return f


@figure("sec-inflect")
def _():
    f = Fig(690, 280, "Three panels. Left: an S-shaped curve with its tangent at the point in the middle, where it is steepest. The tangent lies below the curve to the left of the point and above it to the right. The curve is a bowl before the point and a dome after it. Middle: the graph of x to the fourth, a bowl with a very flat bottom at 0. Right: the cube root, which is a bowl to the left of 0, passes 0 upright and is a dome to the right.")
    sg = lambda t: 1 / (1 + math.exp(-t))  # noqa: E731
    ax = Axes(f, (24, 44, 206, 200), (-5, 5), (-0.12, 1.12), grid=0, ticks=0, xname="", yname="", tick_labels=False)
    ax.seg(-2.3, 0.5 - 2.3 / 4, 2.3, 0.5 + 2.3 / 4, "done", 2)
    ax.plot(sg, "path", 3, domain=(-5, 5))
    ax.dot(0, 0.5, "warn")
    ax.label(0, 0.5, "steepest here", "warn", 12.5, "start", dx=10, dy=8, bold=True)
    ax.label(-4.8, sg(-3), "bowl", "path", 12.5, "start", dy=-14)
    ax.label(4.8, sg(3), "dome", "path", 12.5, "end", dy=22)
    f.text(127, 26, "an S-curve", "ink", 13.5, bold=True)
    bx = Axes(f, (250, 44, 196, 174), (-1.6, 1.6), (0, 5), grid=0, ticks=0, xname="", yname="", tick_labels=False)
    bx.plot(lambda x: x ** 4, "path", 3, domain=(-1.48, 1.48))
    bx.dot(0, 0, "warn")
    bx.label(0, 0, "*f*″ = 0, no change", "warn", 12.5, "middle", dy=22, bold=True)
    f.text(348, 26, "*y* = *x*⁴", "ink", 13.5, bold=True)
    cx = Axes(f, (468, 44, 200, 200), (-3, 3), (-1.7, 1.7), grid=0, ticks=0, xname="", yname="", tick_labels=False)
    cx.plot(lambda x: math.copysign(abs(x) ** (1 / 3), x), "path", 3, domain=(-2.9, 2.9), samples=1200)
    cx.dot(0, 0, "warn")
    cx.label(0, 0, "a change, no *f*″", "warn", 12.5, "start", dx=12, dy=20, bold=True)
    f.text(568, 26, "the cube root of *x*", "ink", 13.5, bold=True)
    return f


@figure("sec-train")
def _():
    f = Fig(640, 520, "Three panels below one another over the first 25 seconds of the train. Upper: the position in metres, a curve that rises from 0 to 250 and gets steeper all the way. Middle: the speed in metres a second, an S-shaped curve from 0 to 20, steepest at 12.5 seconds, where it is 10. Lower: the acceleration in metres per second squared, an arch from 0 up to 1.2 at 12.5 seconds and back to 0. A dashed vertical line at 12.5 seconds runs through all three.")
    specs = (
        ("position, m", (0, 250), (5, 50), (0, 100, 200), lambda t: 500 * ((t / 25) ** 3 - (t / 25) ** 4 / 2), "path"),
        ("speed, m/s", (0, 20), (5, 5), (0, 10, 20), _metro, "done"),
        ("acceleration, m/s²", (0, 1.5), (5, 0.5), (0, 0.5, 1.0, 1.5), _metro_acc, "warn"),
    )
    for i, (name, yr, grid, ys, g, colour) in enumerate(specs):
        ax = _panel(f, (64, 34 + i * 164, 540, 112), (0, 25), yr, grid, (0, 5, 10, 15, 20, 25), ys, show if i < 2 else _one)
        ax.seg(12.5, yr[0], 12.5, yr[1], "muted", 1.3, dash=True)
        ax.plot(g, colour, 2.8, domain=(0, 25))
        ax.dot(12.5, g(12.5), colour)
        ax.label(0, yr[1], name, "ink", 13, "start", dx=10, dy=-11)
        if i == 2:
            ax.label(25, 0, "seconds", "ink", 13, "end", dy=33)
    return f


@figure("sec-table")
def _():
    f = Fig(680, 330, "Two panels. Left: three dots of a curve at equal steps h. A dashed chord joins the outer two. The middle dot lies below the chord, and a thick bar shows the distance, labelled half of the second difference. Right: bars for the second differences at the numbers 21 to 25: 2, 65, −124, 65 and 2.")
    g = lambda x: 0.45 * (x - 0.6) ** 2 + 0.8  # noqa: E731
    ax = Axes(f, (30, 36, 280, 240), (0, 4.4), (0, 6.2), grid=0, ticks=0, xname="", yname="", tick_labels=False)
    xs = (0.9, 2.3, 3.7)
    ax.plot(g, "path", 2.8, domain=(0.3, 3.95))
    ax.seg(xs[0], g(xs[0]), xs[2], g(xs[2]), "compare", 1.8, dash=True)
    mid = (g(xs[0]) + g(xs[2])) / 2
    ax.seg(xs[1], g(xs[1]), xs[1], mid, "warn", 5)
    for x, name in zip(xs, ("*x* − *h*", "*x*", "*x* + *h*")):
        ax.seg(x, 0, x, g(x), "muted", 1.2, dash=True)
        ax.dot(x, g(x), "ink")
        ax.label(x, 0, name, "ink", 13.5, "middle", dy=17)
    ax.label(xs[1], mid, "half of the", "warn", 12.5, "end", dx=-10, dy=-18, bold=True)
    ax.label(xs[1], mid, "second difference", "warn", 12.5, "end", dx=-10, dy=-3, bold=True)
    bx = _panel(f, (392, 36, 262, 240), (20.4, 25.6), (-140, 80), (1, 20), (), (-120, -80, -40, 0, 40, 80))
    bx.label(20.4, 80, "second difference", "ink", 13, "start", dx=8, dy=-12)
    half = (bx.X(21) - bx.X(20)) * 0.28
    for n, v in zip(range(21, 26), (2, 65, -124, 65, 2)):
        colour = "warn" if v < 0 else "path"
        f.rect(bx.X(n) - half, bx.Y(max(v, 0)), 2 * half, abs(bx.Y(v) - bx.Y(0)), colour, colour, 1.2)
        bx.label(n, v, str(v).replace("-", "−"), colour, 13, "middle", dy=-9 if v > 0 else 17, bold=True)
        bx.label(n, -140, str(n), "ink", 13, "middle", dy=17)
    bx.label(25.6, -140, "*n*", "ink", 13, "end", dy=33)
    return f


@figure("sec-parabola")
def _():
    f = Fig(680, 320, "Two panels. Left: a wavy curve with its tangent at a point on its way up and the parabola that has the same value, slope and bend there. The parabola follows the curve much farther than the tangent and leaves it in the end. Right: the miss of the tangent in dollars against the step in megawatts, from −30 to 30, for the two power stations. Both are bowls. That of station A reaches the level of 10 dollars at a step of 12.9 on each side, that of station B at 22.4.")
    g = lambda x: 3.0 + 2.1 * math.sin(0.9 * (x - 1.8))  # noqa: E731
    a = 2.5
    m, c = 2.1 * 0.9 * math.cos(0.9 * (a - 1.8)), -2.1 * 0.81 * math.sin(0.9 * (a - 1.8))
    ax = Axes(f, (28, 34, 290, 246), (0, 7.2), (0, 6.8), grid=0, ticks=0, xname="", yname="", tick_labels=False)
    ax.seg(0.35, g(a) + m * (0.35 - a), 4.0, g(a) + m * (4.0 - a), "done", 2)
    ax.plot(lambda x: g(a) + m * (x - a) + c / 2 * (x - a) ** 2, "warn", 2.2, domain=(0.45, 6.6), dash=True)
    ax.plot(g, "path", 3, domain=(0.1, 6.9))
    ax.dot(a, g(a), "ink")
    ax.label(4.0, g(a) + m * (4.0 - a), "tangent", "done", 13, "start", dx=6, dy=4, bold=True)
    ax.label(5.75, g(a) + m * 3.25 + c / 2 * 3.25 ** 2, "parabola", "warn", 13, "start", dx=8, dy=0, bold=True)
    ax.label(5.0, g(5.0), "curve", "path", 13, "end", dx=-8, dy=8, bold=True)
    bx = _panel(f, (400, 34, 252, 246), (-30, 30), (0, 25), (10, 5), (-30, -20, -10, 0, 10, 20, 30), (0, 10, 20))
    bx.label(-30, 25, "the line misses by, $", "ink", 13, "start", dx=8, dy=-12)
    bx.label(30, 0, "step in megawatts", "ink", 13, "end", dy=33)
    bx.seg(-30, 10, 30, 10, "ink", 1.3, dash=True)
    bx.plot(lambda h: 0.06 * h * h, "path", 2.8, domain=(-30, 30))
    bx.plot(lambda h: 0.02 * h * h, "compare", 2.8, domain=(-30, 30))
    for h, colour in ((math.sqrt(10 / 0.06), "path"), (math.sqrt(10 / 0.02), "compare")):
        for s in (-1, 1):
            bx.dot(s * h, 10, colour)
            bx.seg(s * h, 0, s * h, 10, colour, 1.3, dash=True)
    bx.label(-16.5, 0.06 * 16.5 ** 2, "A", "path", 14, "start", dx=8, dy=-4, bold=True)
    bx.label(-27, 0.02 * 27 ** 2, "B", "compare", 14, "start", dx=9, dy=0, bold=True)
    bx.label(12.9, 10, "12.9", "path", 12.5, "end", dx=-15, dy=17, bold=True)
    bx.label(22.4, 10, "22.4", "compare", 12.5, "start", dx=5, dy=17, bold=True)
    return f


@figure("sec-log")
def _():
    f = Fig(680, 290, "Two panels over the years 0 to 20. Left: sales in millions, which grow from 40 to 430 along a curve that bends upward. Right: the natural logarithm of the same sales, which grows from 3.7 to 6.1 along a curve that bends downward.")
    g = lambda t: 40 + 9.5 * t + 0.5 * t * t  # noqa: E731
    ax = _panel(f, (56, 38, 262, 206), (0, 20), (0, 500), (5, 100), (0, 5, 10, 15, 20), (0, 100, 200, 300, 400, 500))
    ax.label(0, 500, "sales, millions", "ink", 13, "start", dx=10, dy=-12)
    ax.label(20, 0, "years", "ink", 13, "end", dy=33)
    ax.seg(0, g(0), 20, g(20), "muted", 1.3, dash=True)
    ax.plot(g, "path", 3, domain=(0, 20))
    bx = _panel(f, (396, 38, 262, 206), (0, 20), (3, 7), (5, 1), (0, 5, 10, 15, 20), (3, 4, 5, 6, 7))
    bx.label(0, 7, "logarithm of the sales", "ink", 13, "start", dx=10, dy=-12)
    bx.label(20, 3, "years", "ink", 13, "end", dy=33)
    bx.seg(0, math.log(g(0)), 20, math.log(g(20)), "muted", 1.3, dash=True)
    bx.plot(lambda t: math.log(g(t)), "warn", 3, domain=(0, 20))
    return f


@figure("sec-turn")
def _():
    f = Fig(640, 330, "A curve that climbs and gets steeper. Two points close to each other are marked on it, each with its tangent. Between them the curve has the length ds, and it goes dx to the right and y prime times dx up. Where the two tangents cross, the small angle between them is labelled d theta, the turning.")
    g = lambda x: 0.09 * x ** 2.4 + 0.5  # noqa: E731
    d = lambda x: 0.216 * x ** 1.4  # noqa: E731
    ax = Axes(f, (30, 24, 580, 280), (0, 7.4), (0, 7.4 * 280 / 580), grid=0, ticks=0, xname="", yname="", tick_labels=False)
    p, q = 2.2, 4.3
    ax.plot(g, "path", 3, domain=(0.2, 4.95))
    ax.seg(p - 1.3, g(p) - 1.3 * d(p), p + 2.95, g(p) + 2.95 * d(p), "done", 1.8)
    ax.seg(q - 1.9, g(q) - 1.9 * d(q), q + 0.65, g(q) + 0.65 * d(q), "compare", 1.8)
    ax.seg(p, g(p), q, g(p), "muted", 1.4, dash=True)
    ax.seg(q, g(p), q, g(q), "muted", 1.4, dash=True)
    ax.dot(p, g(p), "ink")
    ax.dot(q, g(q), "ink")
    f.brace(ax.X(p), ax.X(q), ax.Y(g(p)) + 8, "*dx*")
    ax.label(q, (g(p) + g(q)) / 2, "*y*′ · *dx*", "ink", 13, "start", dx=9, dy=8)
    m = 3.4
    ax.label(m, g(m), "*ds*", "path", 14, "end", dx=-9, dy=-9, bold=True)
    cx = (g(q) - q * d(q) - g(p) + p * d(p)) / (d(p) - d(q))
    cy = g(p) + d(p) * (cx - p)
    r = 118
    f.arc(ax.X(cx), ax.Y(cy), r, math.degrees(math.atan(d(p))), math.degrees(math.atan(d(q))), "warn", 3)
    t = (math.atan(d(p)) + math.atan(d(q))) / 2
    f.text(ax.X(cx) + r * math.cos(t) + 26, ax.Y(cy) - r * math.sin(t) - 38, "the turning *dθ*", "warn", 13.5, "start", bold=True)
    return f


_DRUG = lambda t: 20 * t / (t * t + 4)  # noqa: E731


@figure("sec-drug")
def _():
    f = Fig(650, 450, "Two panels over the hours 0 to 9. Upper: the level of the drug in milligrams per litre. It rises to 5 at 2 hours and falls. A dot marks the point of inflection at 3.46 hours and the level 4.33. The tangent there reaches the level 3 at 5.59 hours, and the curve reaches it at 6 hours. Lower: the rate of the level, which falls from 5 through 0 at 2 hours to its lowest value of −0.625 at 3.46 hours and then rises slowly towards 0.")
    rate = lambda t: 20 * (4 - t * t) / (t * t + 4) ** 2  # noqa: E731
    ti = math.sqrt(12)
    ax = _panel(f, (58, 34, 560, 208), (0, 9), (0, 6), (1, 1), (), (0, 1, 2, 3, 4, 5, 6))
    ax.label(0, 6, "level, mg/L", "ink", 13, "start", dx=10, dy=-12)
    ax.seg(0, 3, 9, 3, "ink", 1.3, dash=True)
    ax.seg(2.1, 4.330 - 0.625 * (2.1 - ti), 7.4, 4.330 - 0.625 * (7.4 - ti), "done", 2)
    ax.plot(_DRUG, "path", 3, domain=(0, 9))
    ax.dot(ti, _DRUG(ti), "warn")
    ax.label(ti, _DRUG(ti), "fastest fall: 3.46 h", "warn", 13, "start", dx=8, dy=-12, bold=True)
    ax.dot(5.592, 3, "done")
    ax.label(5.592, 3, "5.59", "done", 13, "end", dx=-4, dy=18, bold=True)
    ax.dot(6, 3, "path")
    ax.label(6, 3, "6.00", "path", 13, "start", dx=6, dy=-10, bold=True)
    ax.label(0.9, 5.1, "dome", "path", 13, "end")
    ax.label(7.9, _DRUG(7.9), "bowl", "path", 13, "middle", dy=-13)
    bx = _panel(f, (58, 282, 560, 124), (0, 9), (-1, 1), (1, 0.5), tuple(range(0, 10)), (-1, -0.5, 0, 0.5, 1), _one)
    bx.label(0, 1, "rate, mg/L an hour", "ink", 13, "start", dx=10, dy=-11)
    bx.label(9, -1, "hours", "ink", 13, "end", dy=33)
    bx.seg(0, 0, 9, 0, "ink", 1.3)
    bx.plot(rate, "warn", 3, domain=(1.3, 9))
    bx.dot(ti, -0.625, "warn")
    bx.label(ti, -0.625, "lowest: −0.625", "warn", 13, "start", dx=8, dy=19, bold=True)
    return f


_ROCKET = (0.0, 3.3, 13.0, 28.9, 50.7, 73.4, 92.8, 109.1, 122.5, 133.2, 141.3, 146.8, 149.8, 150.3, 148.5)


@figure("sec-rocket")
def _():
    f = Fig(600, 320, "Ten dots that show the height of a rocket in metres every half second from 0 to 4.5 seconds: 0, 3.3, 13.0, 28.9, 50.7, 73.4, 92.8, 109.1, 122.5 and 133.2. They rise slowly at first, then steeply, then less steeply.")
    ax = _panel(f, (58, 34, 510, 236), (0, 5), (0, 160), (0.5, 20), (0, 1, 2, 3, 4, 5), (0, 40, 80, 120, 160))
    ax.label(0, 160, "height, m", "ink", 13, "start", dx=10, dy=-12)
    ax.label(5, 0, "seconds", "ink", 13, "end", dy=33)
    for i, h in enumerate(_ROCKET[:10]):
        ax.dot(i / 2, h, "path")
    return f


@figure("sec-top")
def _():
    f = Fig(620, 320, "The height of the rocket from 3 to 8 seconds. Filled dots mark the readings that the computer has, 109.1, 122.5 and 133.2 metres at 3.5, 4.0 and 4.5 seconds. A dashed parabola runs through them, reaches its top of 149.4 metres at 6.23 seconds and falls. Open dots show the later readings: 141.3, 146.8, 149.8, 150.3 and 148.5 metres at 5.0 to 7.0 seconds. The parabola stays within a metre of them up to 6 seconds and is about 3 metres too low at 7.")
    ax = _panel(f, (58, 34, 530, 236), (3, 8), (100, 160), (0.5, 10), (3, 4, 5, 6, 7, 8), (100, 120, 140, 160))
    ax.label(3, 160, "height, m", "ink", 13, "start", dx=10, dy=-12)
    ax.label(8, 100, "seconds", "ink", 13, "end", dy=33)
    ax.plot(lambda t: 122.5 + 24.1 * (t - 4) - 5.4 * (t - 4) ** 2, "warn", 2.4, domain=(3.2, 8), dash=True)
    top = 4 + 24.1 / 10.8
    ax.seg(top, 100, top, 149.4, "warn", 1.3, dash=True)
    ax.label(top, 149.4, "forecast top: 6.23 s, 149.4 m", "warn", 13, "middle", dy=-18, bold=True)
    for i in range(7, 15):
        ax.dot(i / 2, _ROCKET[i], "path", hollow=i > 9)
    ax.label(4, 122.5, "what the computer has", "path", 13, "start", dx=14, dy=10, bold=True)
    return f


@figure("sec-tram")
def _():
    f = Fig(690, 330, "Left: the track seen from above, from 20 metres before the joint to 32 metres after it. It runs straight along a dashed line and then bends to the left, away from that line. The joint at 0 is marked, and there is no kink. Right: the sideways acceleration against the distance. For the plain arc it is 0 up to the joint, jumps there to 0.98 and stays. With a transition it climbs in a straight line from 0 at the joint to 0.98 at 20 metres and stays.")
    arc = lambda x: 0 if x < 0 else 50 - math.sqrt(2500 - x * x)  # noqa: E731
    k = 290 / 54
    ax = Axes(f, (26, 60, 290, 200), (-21, 33), (-10, -10 + 200 / k), grid=0, ticks=0, xname="", yname="", tick_labels=False)
    ax.seg(-20, 0, 32, 0, "muted", 1.3, dash=True)
    for off in (-0.8, 0.8):
        ax.plot(lambda x, o=off: arc(x) + o, "path", 2.4, domain=(-20, 32))
    ax.dot(0, 0, "warn")
    ax.label(0, 0, "the joint", "warn", 13, "start", dx=9, dy=24, bold=True)
    ax.label(-20, 0, "straight", "path", 13, "start", dy=-16)
    ax.label(24, arc(24), "radius 50 m", "path", 13, "end", dx=-14, dy=-10)
    f.text(171, 30, "the track from above", "ink", 13.5, bold=True)
    bx = _panel(f, (396, 60, 264, 200), (-20, 40), (0, 1.2), (10, 0.2), (-20, 0, 20, 40), (0, 0.4, 0.8, 1.2), _one)
    bx.label(-20, 1.2, "sideways acceleration, m/s²", "ink", 13, "start", dx=-4, dy=-21)
    bx.label(40, 0, "metres from the joint", "ink", 13, "end", dy=33)
    bx.seg(-20, 0, 0, 0, "warn", 4)
    bx.seg(0, 0, 0, 0.98, "warn", 1.6, dash=True)
    bx.seg(0, 0.98, 40, 0.98, "warn", 3)
    bx.dot(0, 0, "warn", hollow=True)
    bx.dot(0, 0.98, "warn")
    bx.seg(0, 0, 20, 0.98, "done", 3)
    bx.label(-1, 0.98, "plain arc", "warn", 13, "end", dx=-6, dy=4, bold=True)
    bx.label(12, 0.55, "with a transition", "done", 13, "start", dx=6, dy=10, bold=True)
    return f


@figure("sec-board")
def _():
    f = Fig(640, 270, "A diving board seen from the side. Its left end is clamped in a block. From there it runs to the right for 3 metres and sags, more and more, with an arrow for the weight of a person at the free end. A dashed level line shows where the board lies without the person. The sag at the end is labelled 10.8 centimetres. Near the block the board is marked: bent most. At the free end it is marked: straight.")
    sx, sy = 160, 160 * 5
    x0, y0 = 72, 90
    y = lambda x: 0.002 * (9 * x * x - x ** 3)  # noqa: E731
    pts = [(x0 + sx * i / 50 * 3, y0 + sy * y(i / 50 * 3)) for i in range(51)]
    f.line(x0, y0, x0 + 3 * sx, y0, "muted", 1.3, dash=True)
    f.poly([(a, b - 5) for a, b in pts] + [(a, b + 5) for a, b in reversed(pts)], "path", "path", 1.6, closed=True)
    f.rect(x0 - 46, y0 - 34, 46, 68, "ink", None, 1.8)
    for i in range(5):
        f.line(x0 - 46, y0 - 20 + i * 13, x0 - 34, y0 - 32 + i * 13, "ink", 1.1)
    xe, ye = pts[-1]
    f.line(xe, ye - 62, xe, ye - 10, "warn", 3, arrow=True)
    f.text(xe - 10, ye - 46, "a person", "warn", 13, "end", bold=True)
    f.line(xe + 16, y0, xe + 16, ye, "ink", 1.4)
    f.line(xe + 11, y0, xe + 21, y0, "ink", 1.4)
    f.line(xe + 11, ye, xe + 21, ye, "ink", 1.4)
    f.text(xe + 24, (y0 + ye) / 2 + 4, "10.8 cm", "ink", 13, "start")
    f.text(x0 + 8, y0 + 38, "bent most", "ink", 13, "start", bold=True)
    f.text(xe, ye + 28, "straight", "ink", 13, "middle", bold=True)
    f.text(x0, 238, "*x* = 0", "ink", 13)
    f.text(xe, 238, "*x* = 3 m", "ink", 13)
    return f


@figure("sec-pixels")
def _():
    f = Fig(600, 320, "Brightness against the place in the row for nine pixels. The row before sharpening: 60, 60, 60, 80, 120, 160, 180, 180, 180, a gentle rise. The row after: 60, 60, 40, 60, 120, 180, 200, 180, 180. It dips to 40 just before the edge, rises more steeply and overshoots to 200 just after it.")
    ax = _panel(f, (58, 34, 510, 236), (0.5, 9.5), (0, 220), (1, 20), (1, 2, 3, 4, 5, 6, 7, 8, 9), (0, 40, 80, 120, 160, 200))
    ax.label(0.5, 220, "brightness", "ink", 13, "start", dx=10, dy=-12)
    ax.label(9.5, 0, "pixel", "ink", 13, "end", dy=33)
    before = (60, 60, 60, 80, 120, 160, 180, 180, 180)
    after = (60, 60, 40, 60, 120, 180, 200, 180, 180)
    for row, colour, w in ((before, "path", 2.4), (after, "warn", 2.8)):
        for i in range(8):
            ax.seg(i + 1, row[i], i + 2, row[i + 1], colour, w, dash=colour == "path")
        for i, v in enumerate(row):
            ax.dot(i + 1, v, colour, hollow=colour == "path")
    ax.label(3, 40, "dark line", "warn", 13, "middle", dy=22, bold=True)
    ax.label(7, 200, "bright line", "warn", 13, "middle", dy=-13, bold=True)
    ax.label(3.9, 78, "before", "path", 13, "end", dx=-10, dy=-12, bold=True)
    ax.label(5.75, 165, "after", "warn", 13, "end", dx=-14, dy=0, bold=True)
    return f


@figure("sec-paper")
def _():
    f = Fig(690, 390, "Left, two panels over x from −4 to 4. Upper: the curve 1.7159 times the hyperbolic tangent of two thirds of x, which passes through −1 at −1 and through 1 at 1 and levels off beyond. Lower: its second derivative, which has a peak of 0.587 near −1, passes 0 at 0 and has a trough of −0.587 near 1. Right: the cost E = 3(W − 2)² + 1, a bowl with its bottom at 2. Three searches start at 5. With the rate one sixth the first step lands at 2. With 0.1 the steps land at 3.2, 2.48 and 2.19. With 0.4 they land at −2.2 and 7.88, each higher than before.")
    g = lambda x: 1.7159 * math.tanh(2 * x / 3)  # noqa: E731
    b = lambda x: -1.7159 * 8 / 9 * math.tanh(2 * x / 3) * (1 - math.tanh(2 * x / 3) ** 2)  # noqa: E731
    ax = _panel(f, (48, 34, 268, 150), (-4, 4), (-2, 2), (1, 1), (), (-2, -1, 0, 1, 2))
    ax.label(-4, 2, "*f*(*x*)", "ink", 13, "start", dx=6, dy=-11)
    bx = _panel(f, (48, 216, 268, 130), (-4, 4), (-0.8, 0.8), (1, 0.4), (-4, -2, 0, 2, 4), (-0.8, -0.4, 0, 0.4, 0.8), _one)
    bx.label(-4, 0.8, "*f*″(*x*)", "ink", 13, "start", dx=6, dy=-11)
    bx.label(4, -0.8, "*x*", "ink", 13, "end", dy=33)
    for x in (-1, 1):
        ax.seg(x, -2, x, g(x), "muted", 1.3, dash=True)
        bx.seg(x, 0.8, x, b(x), "muted", 1.3, dash=True)
    ax.plot(g, "path", 3, domain=(-4, 4))
    bx.plot(b, "warn", 3, domain=(-4, 4))
    for x in (-1, 1):
        ax.dot(x, g(x), "ink")
        bx.dot(x, b(x), "ink")
    e = lambda w: 3 * (w - 2) ** 2 + 1  # noqa: E731
    cx = _panel(f, (400, 34, 262, 312), (-4, 8.6), (0, 110), (2, 20), (-4, -2, 0, 2, 4, 6, 8), (0, 20, 40, 60, 80, 100))
    cx.label(-4, 110, "cost *E*", "ink", 13, "start", dx=8, dy=-11)
    cx.label(8.6, 0, "weight *W*", "ink", 13, "end", dy=33)
    cx.plot(e, "path", 2.8, domain=(-3.9, 7.95))
    for rate, colour, n, w in ((0.4, "warn", 2, 2.2), (0.1, "compare", 3, 2.2), (1 / 6, "done", 1, 2.6)):
        p = 5.0
        for _i in range(n):
            q = p - rate * 6 * (p - 2)
            cx.seg(p, e(p), q, e(q), colour, w, dash=rate == 0.1)
            cx.dot(q, e(q), colour)
            p = q
    cx.dot(5, e(5), "ink")
    cx.label(5, e(5), "start", "ink", 13, "start", dx=8, dy=6, bold=True)
    cx.label(-2.2, e(-2.2), "0.4", "warn", 13, "end", dx=-9, dy=2, bold=True)
    cx.label(7.88, e(7.88), "0.4", "warn", 13, "end", dx=-9, dy=0, bold=True)
    cx.label(3.5, 14.5, "1/6", "done", 13, "end", dx=-9, dy=2, bold=True)
    cx.label(3.2, e(3.2), "0.1", "compare", 13, "start", dx=10, dy=7, bold=True)
    return f


# -- 9.11 maxima and minima ------------------------------------


def _pipe911(r):
    """Watts that a metre of the pipe loses when the rubber reaches out to r millimetres."""
    return 100 * math.pi / (math.log(r / 5) / 0.15 + 100 / r)


@figure("max-pipe")
def _():
    f = Fig(640, 330, "The loss of heat in watts for each metre of pipe against the thickness of the rubber from 0 to 100 millimetres. The curve starts at 15.7 for the bare pipe, climbs steeply to its top of 22.5 at 10 millimetres and then falls slowly. A dashed level line at 15.7 runs from the start and meets the curve again at 79 millimetres.")
    ax = _panel(f, (56, 40, 550, 236), (0, 100), (0, 25), (10, 5), tuple(range(0, 101, 20)), (0, 5, 10, 15, 20, 25))
    ax.label(0, 25, "watts for each metre", "ink", 13, "start", dx=10, dy=-14)
    ax.label(100, 0, "rubber in millimetres", "ink", 13, "end", dy=33)
    ax.seg(0, _pipe911(5), 100, _pipe911(5), "ink", 1.4, dash=True)
    ax.plot(lambda t: _pipe911(5 + t), "path", 3, domain=(0, 100))
    ax.dot(10, _pipe911(15), "warn")
    ax.label(10, _pipe911(15), "derivative 0: the greatest loss, 22.5", "warn", 13, "start", dx=4, dy=-13, bold=True)
    ax.dot(0, _pipe911(5), "done")
    ax.label(0, _pipe911(5), "bare pipe: 15.7", "done", 13, "start", dx=12, dy=19, bold=True)
    ax.dot(79, _pipe911(84), "ink")
    ax.label(79, _pipe911(84), "79 mm: 15.7 again", "ink", 13, "middle", dy=-14)
    return f


@figure("max-kinds")
def _():
    f = Fig(690, 230, "Five small panels, each with a curve and a marked point. First: a hilltop with a level tangent. Second: a valley floor with a level tangent. Third: a rising curve that becomes level for an instant and goes on rising. Fourth: two straight pieces that meet in a peak, without a tangent. Fifth: a curve that is still climbing where the range ends at a dashed vertical line.")
    cases = (
        ("hilltop", "*f*′ = 0", lambda x: 2.2 - 1.6 * (x - 1) ** 2, 1.0, True),
        ("valley", "*f*′ = 0", lambda x: 0.6 + 1.6 * (x - 1) ** 2, 1.0, True),
        ("pause", "*f*′ = 0", lambda x: 1.4 + 1.1 * (x - 1) ** 3, 1.0, True),
        ("corner", "no *f*′", lambda x: 2.2 - 1.4 * abs(x - 1), 1.0, False),
        ("edge", "*f*′ > 0", lambda x: 0.5 + 0.55 * x + 0.25 * x * x, 1.7, False),
    )
    for i, (name, note, g, c, level) in enumerate(cases):
        x0 = 14 + i * 135
        ax = Axes(f, (x0, 40, 120, 130), (0, 2), (0, 2.8), grid=0, ticks=0, xname="", yname="", tick_labels=False)
        if level:
            ax.seg(c - 0.5, g(c), c + 0.5, g(c), "done", 2)
        ax.plot(g, "path", 3, domain=(0.05, 1.95 if name != "edge" else c))
        if name == "edge":
            ax.seg(c, 0, c, 2.8, "ink", 1.4, dash=True)
        ax.dot(c, g(c), "warn")
        f.text(x0 + 60, 24, name, "ink", 13.5, bold=True)
        f.text(x0 + 60, 196, note, "done" if level else "warn", 13.5, bold=True)
    return f


@figure("max-signs")
def _():
    f = Fig(620, 420, "Two panels over x from −2.5 to 2.5. Upper: the curve 3 x to the fifth minus 20 x cubed. It rises to 64 at −2, falls, is level for an instant at 0 where its value is 0, falls on to −64 at 2 and rises. Lower: its derivative. It is positive up to −2, negative from −2 to 0, touches the axis at 0, is negative again up to 2 and positive after that. Dashed vertical lines join the three places.")
    g = lambda x: 3 * x**5 - 20 * x**3  # noqa: E731
    d = lambda x: 15 * x * x * (x * x - 4)  # noqa: E731
    ax = _panel(f, (58, 34, 530, 180), (-2.5, 2.5), (-90, 90), (0.5, 30), (), (-60, 0, 60))
    bx = _panel(f, (58, 262, 530, 120), (-2.5, 2.5), (-75, 105), (0.5, 30), (-2, -1, 0, 1, 2), (-60, 0, 60))
    for x in (-2, 0, 2):
        f.line(ax.X(x), 34, ax.X(x), 214, "ink", 1.3, dash=True)
        f.line(ax.X(x), 262, ax.X(x), 382, "ink", 1.3, dash=True)
    ax.plot(g, "path", 3, domain=(-2.5, 2.5))
    bx.plot(d, "warn", 3, domain=(-2.45, 2.45))
    for x, s, dy in ((-2, "hilltop, 64", -14), (0, "pause, 0", -14), (2, "valley, −64", 21)):
        ax.dot(x, g(x), "path")
        ax.label(x, g(x), s, "ink", 13, "end" if x > 0 else "start", dx=-8 if x > 0 else 8, dy=dy, bold=True)
        bx.dot(x, 0, "warn")
    for x, s in ((-2.28, "+"), (-1, "−"), (1, "−"), (2.28, "+")):
        bx.label(x, 60 if s == "+" else 34, s, "done" if s == "+" else "warn", 20, "end" if x < -2 else ("start" if x > 2 else "middle"), dx=-4 if x < -2 else (4 if x > 2 else 0), bold=True)
    f.text(64, 20, "*g*", "path", 14, "start", bold=True)
    f.text(64, 248, "its derivative *g*′", "warn", 13.5, "start", bold=True)
    return f


@figure("max-open")
def _():
    f = Fig(690, 250, "Three panels. Left: a cubic curve with a hilltop on the left and a valley on the right, whose right end climbs above the height of the hilltop, which a dashed line marks. Middle: a curve that is 0 at 0 and climbs on both sides towards a dashed line at the height 1 without reaching it. Right: a curve with a valley at −1 and a hilltop at 1 that returns to the axis on both sides.")
    ax = Axes(f, (20, 44, 206, 170), (-4.1, 4.4), (-24, 34), grid=0, ticks=0, xname="", yname="", tick_labels=False)
    ax.seg(-4.1, 16, 4.4, 16, "ink", 1.3, dash=True)
    ax.plot(lambda x: x**3 - 12 * x, "path", 3, domain=(-4.05, 4.36))
    ax.dot(-2, 16, "warn")
    ax.label(-2, 16, "16", "warn", 13, "middle", dy=-12, bold=True)
    ax.label(4.2, 26, "higher", "path", 13, "end", dx=-10, dy=-4)
    bx = Axes(f, (242, 44, 206, 170), (-6, 6), (-0.15, 1.25), grid=0, ticks=0, xname="", yname="", tick_labels=False)
    bx.seg(-6, 1, 6, 1, "ink", 1.3, dash=True)
    bx.plot(lambda x: x * x / (1 + x * x), "path", 3, domain=(-6, 6))
    bx.dot(0, 0, "done")
    bx.label(0, 1, "1 is never reached", "ink", 12.5, "start", dx=8, dy=-11)
    bx.label(0, 0, "smallest: 0", "done", 13, "start", dx=26, dy=-8, bold=True)
    cx = Axes(f, (464, 44, 206, 170), (-7, 7), (-0.72, 0.72), grid=0, ticks=0, xname="", yname="", tick_labels=False)
    cx.plot(lambda x: x / (1 + x * x), "path", 3, domain=(-7, 7))
    cx.dot(1, 0.5, "warn")
    cx.dot(-1, -0.5, "done")
    cx.label(1, 0.5, "largest: ½", "warn", 13, "start", dx=2, dy=-13, bold=True)
    cx.label(-1, -0.5, "smallest: −½", "done", 13, "end", dx=8, dy=20, bold=True)
    for x, s in ((123, "*x*³ − 12*x*"), (345, "*x*² ÷ (1 + *x*²)"), (567, "*x* ÷ (1 + *x*²)")):
        f.text(x, 26, s, "ink", 14, bold=True)
    return f


@figure("max-edge")
def _():
    f = Fig(680, 320, "Two panels. Left: the profit in thousands of dollars against the tonnes of cheese. The curve climbs to 360 at 6 tonnes, where a dashed vertical line marks the full cellar and a tangent shows the slope 30. Beyond the line the curve is drawn thin up to its hilltop of 405 at 9 tonnes. Right: the growth rate for a wire that is right 45 times in 100, against the stake from 0 to 0.4. It starts at 0 and falls all the way.")
    ax = _panel(f, (52, 40, 318, 228), (0, 11), (0, 450), (1, 50), tuple(range(0, 11, 2)), (0, 100, 200, 300, 400))
    p = lambda x: 90 * x - 5 * x * x  # noqa: E731
    ax.label(0, 450, "thousand dollars", "ink", 13, "start", dx=10, dy=-13)
    ax.label(11, 0, "tonnes", "ink", 13, "end", dy=33)
    ax.plot(p, "muted", 1.8, domain=(6, 11), dash=True)
    ax.plot(p, "path", 3, domain=(0, 6))
    ax.seg(6, 0, 6, 450, "ink", 1.6, dash=True)
    ax.seg(4.4, 360 - 1.6 * 30, 7.8, 360 + 1.8 * 30, "done", 2)
    ax.dot(6, 360, "warn")
    ax.label(6, 360, "best: 360", "warn", 13, "end", dx=-10, dy=-12, bold=True)
    ax.label(7.8, 414, "slope 30", "done", 13, "middle", dx=6, dy=-12, bold=True)
    ax.dot(9, 405, "muted")
    ax.label(9, 405, "out of reach", "muted", 12.5, "middle", dx=8, dy=20)
    ax.label(6, 60, "the cellar is full", "ink", 12.5, "start", dx=8)
    bx = _panel(f, (446, 40, 210, 228), (0, 0.4), (-0.2, 0.05), (0.1, 0.05), (0, 0.1, 0.2, 0.3, 0.4), (-0.2, -0.1, 0))
    bx.label(0, 0.05, "growth per bet", "ink", 13, "start", dx=8, dy=-13)
    bx.label(0.4, -0.2, "stake", "ink", 13, "end", dy=33)
    bx.seg(0, 0, 0.4, 0, "ink", 1.3)
    bx.plot(lambda s: 0.45 * math.log2(1 + s) + 0.55 * math.log2(1 - s), "path", 3, domain=(0, 0.4))
    bx.dot(0, 0, "warn")
    bx.label(0, 0, "best: no bet", "warn", 13, "start", dx=12, dy=-14, bold=True)
    return f


@figure("max-flat")
def _():
    f = Fig(660, 280, "Two panels with a peak of the same height. A strip below the top is shaded in both. Left: a level hilltop. The curve is inside the strip over a wide range of places, which a bracket below marks. Right: a peak with a corner. The curve is inside the strip only over a narrow range.")
    for i, (title, g, half) in enumerate((("a level top", lambda x: 4 - x * x, 0.7071), ("a corner", lambda x: 4 - 2.2 * abs(x), 0.5 / 2.2))):
        x0 = 24 + i * 328
        ax = Axes(f, (x0, 40, 284, 180), (-1.7, 1.7), (0.6, 4.5), grid=0, ticks=0, xname="", yname="", tick_labels=False)
        ax.area([(-1.7, 3.5), (1.7, 3.5), (1.7, 4), (-1.7, 4)], "done")
        ax.seg(-1.7, 3.5, 1.7, 3.5, "done", 1.3, dash=True)
        ax.seg(-1.7, 4, 1.7, 4, "done", 1.3, dash=True)
        for s in (-half, half):
            ax.seg(s, 3.5, s, 0.6, "warn", 1.5, dash=True)
        ax.plot(g, "path", 3, domain=(-1.5, 1.5))
        ax.dot(0, 4, "warn")
        f.brace(ax.X(-half), ax.X(half), 224, "good enough", "warn")
        f.text(x0 + 142, 24, title, "ink", 14, bold=True)
    return f


@figure("max-canoe")
def _():
    f = Fig(680, 330, "Two panels. Left: the energy in joules for each metre upstream against the speed through the water from 1.2 to 3 metres a second. The curve comes down from beyond every bound next to a dashed vertical line at 1.2, reaches its lowest value of 194.4 at 1.8 and climbs again. A second dashed line at 2.03 marks the slowest speed that is in time for the gate, and the curve to its right is drawn thicker. Right: the energy for each metre downstream against the speed from 0 to 2. It starts at 0 and climbs.")
    e = lambda v, u: 20 * v**3 / (v - u)  # noqa: E731
    ax = _panel(f, (56, 40, 340, 236), (1, 3), (0, 400), (0.2, 50), (1, 1.4, 1.8, 2.2, 2.6, 3), (0, 100, 200, 300, 400))
    ax.label(1, 400, "upstream, J for each metre", "ink", 13, "start", dx=8, dy=-14)
    ax.label(3, 0, "speed in the water, m/s", "ink", 13, "end", dy=33)
    ax.seg(1.2, 0, 1.2, 400, "ink", 1.4, dash=True)
    gate = 1.2 + 4000 / 4800
    ax.seg(gate, 0, gate, 400, "warn", 1.4, dash=True)
    ax.plot(lambda v: e(v, 1.2) if v > 1.301 else 1e9, "path", 2.2, domain=(1.302, gate))
    ax.plot(lambda v: e(v, 1.2), "path", 4, domain=(gate, 3))
    ax.dot(1.8, 194.4, "done")
    ax.label(1.8, 194.4, "1.8: 194", "done", 13, "middle", dx=-10, dy=22, bold=True)
    ax.dot(gate, e(gate, 1.2), "warn")
    ax.label(gate, e(gate, 1.2), "2.03: 202", "warn", 13, "start", dx=10, dy=20, bold=True)
    ax.label(gate, 350, "in time for the gate", "warn", 12.5, "start", dx=8)
    ax.label(1.2, 40, "standing still", "ink", 12, "start", dx=6)
    bx = _panel(f, (456, 40, 200, 236), (0, 2), (0, 60), (0.5, 10), (0, 0.5, 1, 1.5, 2), (0, 20, 40, 60))
    bx.label(0, 60, "downstream", "ink", 13, "start", dx=8, dy=-14)
    bx.label(2, 0, "m/s", "ink", 13, "end", dy=33)
    bx.plot(lambda v: e(v, -1.2), "path", 3, domain=(0, 2))
    bx.dot(0, 0, "done")
    bx.label(0, 0, "drift: 0", "done", 13, "start", dx=12, dy=-14, bold=True)
    return f


@figure("max-shop")
def _():
    f = Fig(640, 340, "The profit of a day in dollars against the opening hours from 2 to 13. A thick curve climbs to 360 at 8 hours, has a corner there and falls. Two thin dashed curves continue the two formulas beyond the corner. The first has its top of 364.50 at 9 hours, to the right of the corner. The second has its top of 378 at 6 hours, to the left of it.")
    low = lambda x: 81 * x - 4.5 * x * x  # noqa: E731
    high = lambda x: 54 * x - 4.5 * x * x + 216  # noqa: E731
    ax = _panel(f, (56, 36, 550, 250), (2, 13), (100, 420), (1, 40), tuple(range(2, 14)), (100, 180, 260, 340, 420))
    ax.label(2, 420, "dollars a day", "ink", 13, "start", dx=10, dy=-13)
    ax.label(13, 100, "opening hours", "ink", 13, "end", dy=33)
    ax.plot(low, "compare", 1.8, domain=(8, 13), dash=True)
    ax.plot(high, "done", 1.8, domain=(2, 8), dash=True)
    ax.plot(low, "path", 3.6, domain=(2, 8))
    ax.plot(high, "path", 3.6, domain=(8, 13))
    ax.dot(8, 360, "warn")
    ax.label(8, 360, "best: 8 hours, 360", "warn", 13, "middle", dy=50, bold=True)
    ax.dot(9, 364.5, "compare", hollow=True)
    ax.label(9, 364.5, "9 hours: normal wage only", "compare", 12.5, "start", dx=2, dy=-14)
    ax.dot(6, 378, "done", hollow=True)
    ax.label(6, 378, "6 hours: overtime wage only", "done", 12.5, "middle", dx=-28, dy=-14)
    return f


_SUN911 = lambda v, s=3.0: v * max(9 - math.exp(v - 16), s - math.exp(v - 34))  # noqa: E731


@figure("max-solar")
def _():
    f = Fig(650, 330, "The power in watts against the voltage from 0 to 35 volts. The curve climbs in an almost straight line to 130.1 watts at 15.4 volts, falls steeply to 53.4 watts at 17.8 volts, turns in a corner, climbs in a straight line to 91.9 watts at 31.6 volts and falls steeply to 0 at 35.1. An arrow shows the box climbing from the right end to the second hilltop.")
    ax = _panel(f, (56, 40, 560, 236), (0, 36), (0, 160), (2, 20), tuple(range(0, 37, 4)), (0, 40, 80, 120, 160))
    ax.label(0, 160, "watts", "ink", 13, "start", dx=10, dy=-14)
    ax.label(36, 0, "volts", "ink", 13, "end", dy=33)
    ax.plot(_SUN911, "path", 3, domain=(0, 35.098), samples=1400)
    for v, s, colour, dx, dy, anchor in ((15.4, "15.4 V: 130.1 W", "done", 0, -14, "middle"), (17.79, "a corner: 53.4 W", "ink", 6, 21, "start"), (31.614, "the box: 91.9 W", "warn", 0, -14, "middle")):
        ax.dot(v, _SUN911(v), colour)
        ax.label(v, _SUN911(v), s, colour, 13, anchor, dx=dx, dy=dy, bold=True)
    ax.seg(35.7, 12, 34.6, 74, "warn", 1.8, arrow=True)
    return f


@figure("max-prime")
def _():
    f = Fig(600, 330, "The graph of a derivative over x from −5 to 6, made of straight pieces. It falls from 2 at −5 to 0 at −3 and to −1 at −2, rises to 0 at −1, falls to −1 at 0 and to −2 at 1. There it jumps to 3 and falls through 0 at 4 to −2 at 6. Open circles mark the two ends at the jump.")
    ax = _panel(f, (48, 40, 510, 240), (-5, 6), (-3, 4), (1, 1), tuple(range(-5, 7)), tuple(range(-3, 5)))
    ax.label(-5, 4, "*f*′(*x*)", "warn", 14, "start", dx=10, dy=-14, bold=True)
    ax.label(6, -3, "*x*", "ink", 14, "end", dy=33)
    ax.seg(-5, 0, 6, 0, "ink", 1.6)
    left = ((-5, 2), (-3, 0), (-2, -1), (-1, 0), (0, -1), (1, -2))
    f.poly([(ax.X(x), ax.Y(y)) for x, y in left], "warn", None, 3)
    f.poly([(ax.X(x), ax.Y(y)) for x, y in ((1, 3), (4, 0), (6, -2))], "warn", None, 3)
    ax.seg(1, -2, 1, 3, "muted", 1.3, dash=True)
    for y in (-2, 3):
        ax.dot(1, y, "warn", hollow=True)
    return f


@figure("max-farms")
def _():
    f = Fig(680, 420, "Three panels below one another over a road from 0 to 11 kilometres. Dashed vertical lines mark the farms at 0, 1, 2, 6 and 11. Upper: the sum of the distances, a chain of straight pieces with its lowest point, 16, at 2. Middle: the sum of the squares, a bowl with its lowest point, 82, at 4. Lower: the longest distance, a V with its lowest point, 5.5, at 5.5.")
    farms = (0, 1, 2, 6, 11)
    specs = (
        ("sum of the distances", lambda x: sum(abs(x - a) for a in farms), (13, 36), 2, "16 at 2", "path"),
        ("sum of the squares", lambda x: sum((x - a) ** 2 for a in farms), (40, 340), 4, "82 at 4", "done"),
        ("longest distance", lambda x: max(abs(x - a) for a in farms), (4, 12), 5.5, "5.5 at 5.5", "warn"),
    )
    for i, (name, g, yr, best, note, colour) in enumerate(specs):
        y0 = 34 + i * 122
        ax = Axes(f, (40, y0, 600, 88), (-0.4, 11.4), yr, grid=0, ticks=0, xname="", yname="", tick_labels=False)
        for a in farms:
            ax.seg(a, yr[0], a, yr[1], "muted", 1.2, dash=True)
        ax.plot(g, colour, 3, domain=(-0.3, 11.3), samples=1180)
        ax.dot(best, g(best), "ink")
        ax.label(best, g(best), note, "ink", 13, "start" if best == 2 else "middle", dx=10 if best == 2 else 0, dy=-14, bold=True)
        ax.label(3.0, yr[1], name, colour, 13, "start", dy=-8, bold=True)
        if i == 2:
            for a in farms:
                f.text(ax.X(a), y0 + 104, str(a), "ink", 12.5)
            f.text(ax.X(8.5), y0 + 104, "kilometres along the road", "ink", 12.5)
    return f


@figure("max-berries")
def _():
    f = Fig(650, 330, "The harvest from one bush in grams against the time in minutes. The curve starts at 0 at the arrival and climbs less and less steeply. A straight line starts at −9 minutes, when the walk began, and touches the curve at 6 minutes and 360 grams. A dashed line starts at −4 minutes and touches the curve at 4 minutes and 300 grams.")
    g = lambda t: 600 * t / (t + 4)  # noqa: E731
    ax = _panel(f, (52, 36, 560, 244), (-10, 16), (0, 600), (2, 100), tuple(range(-10, 17, 2)), (0, 200, 400, 600))
    ax.label(-10, 600, "grams", "ink", 13, "start", dx=10, dy=-13)
    ax.label(16, 0, "minutes at the bush", "ink", 13, "end", dy=33)
    ax.seg(0, 0, 0, 600, "ink", 1.4)
    ax.seg(-9, 0, 13.5, 24 * 22.5, "done", 2.2)
    ax.seg(-4, 0, 9.5, 37.5 * 13.5, "compare", 1.8, dash=True)
    ax.plot(g, "path", 3, domain=(0, 16))
    ax.dot(6, 360, "done")
    ax.label(6, 360, "walk 9 minutes: stay 6", "done", 13, "start", dx=8, dy=19, bold=True)
    ax.dot(4, 300, "compare")
    ax.label(9.5, 506, "walk 4 minutes: stay 4", "compare", 13, "end", dx=-14, dy=0, bold=True)
    ax.dot(-9, 0, "done")
    ax.dot(-4, 0, "compare")
    ax.label(-5.2, 0, "the walk", "ink", 13, "middle", dx=-8, dy=-12)
    return f


@figure("max-herring")
def _():
    f = Fig(640, 330, "The yearly growth of the herring stock in thousand tonnes against the stock from 0 to 500. The curve is a dome with its top of 50 at 250. A level line at 50 touches the top. A second level line at 48 cuts the curve at 200 and at 300. Arrows on the second line point to the left below 200, to the right between 200 and 300 and to the left above 300.")
    g = lambda s: 0.4 * s * (1 - s / 500)  # noqa: E731
    ax = _panel(f, (56, 40, 550, 236), (100, 400), (30, 56), (20, 2), (100, 150, 200, 250, 300, 350, 400), (30, 40, 50))
    ax.label(100, 56, "growth or catch in a year", "ink", 13, "start", dx=10, dy=-14)
    ax.label(400, 30, "stock in thousand tonnes", "ink", 13, "end", dy=33)
    ax.plot(g, "path", 3, domain=(100, 400))
    ax.seg(100, 50, 400, 50, "warn", 2)
    ax.seg(100, 48, 400, 48, "done", 2, dash=True)
    ax.dot(250, 50, "warn")
    ax.label(250, 50, "quota 50: no margin", "warn", 13, "middle", dy=-14, bold=True)
    ax.dot(200, 48, "done", hollow=True)
    ax.dot(300, 48, "done")
    ax.label(200, 48, "200: the border", "done", 13, "middle", dx=20, dy=30, bold=True)
    ax.label(300, 48, "300: settles here", "done", 13, "middle", dx=-22, dy=30, bold=True)
    y = 44.0
    for a, b in ((180, 140), (222, 278), (380, 340)):
        ax.seg(a, y - 2.6 if a == 222 else y - 6, b, y - 2.6 if a == 222 else y - 6, "ink", 1.8, arrow=True)
    ax.label(250, 41.4, "recovers", "ink", 12.5, "middle", dy=17)
    ax.label(160, 38, "shrinks", "ink", 12.5, "middle", dy=17)
    ax.label(360, 38, "shrinks", "ink", 12.5, "middle", dy=17)
    return f


@figure("max-aloha")
def _():
    f = Fig(690, 340, "Two panels. Left: the useful share S of the channel against the traffic G from 0 to 1.5. The curve climbs to 0.184 at G = 0.5 and falls slowly. Level dashed lines at 0.113, 0.170 and 0.184 belong to 200, 300 and 324 users. The line for 300 users cuts the curve at 0.327 and 0.726. Right: the same curve with the axes exchanged. A thick part climbs from the origin to the point S = 0.184, G = 0.5, where its direction is vertical, and a thin part goes on upwards and back to the left.")
    s = lambda g: g * math.exp(-2 * g)  # noqa: E731
    ax = _panel(f, (54, 40, 350, 246), (0, 1.5), (0, 0.22), (0.25, 0.05), (0, 0.5, 1, 1.5), (0, 0.05, 0.1, 0.15, 0.2))
    ax.label(0, 0.22, "useful share *S*", "ink", 13, "start", dx=8, dy=-14)
    ax.label(1.5, 0, "traffic *G*", "ink", 13, "end", dy=33)
    for k in (200, 300, 324):
        v = k * 0.034 / 60
        ax.seg(0, v, 1.5, v, "ink", 1.3, dash=True)
        ax.label(1.5, v, f"{k} users", "ink", 12.5, "end", dx=-4, dy=14 if k == 300 else -8)
    ax.plot(s, "path", 3, domain=(0, 1.5))
    for g in (0.32685, 0.7256):
        ax.dot(g, 0.17, "done" if g < 0.5 else "warn")
    ax.label(0.32685, 0.17, "0.327", "done", 13, "start", dx=3, dy=19, bold=True)
    ax.label(0.7256, 0.17, "0.726", "warn", 13, "end", dx=-2, dy=19, bold=True)
    bx = _panel(f, (470, 40, 196, 246), (0, 0.22), (0, 1.5), (0.05, 0.25), (0, 0.1, 0.2), (0, 0.5, 1, 1.5))
    bx.label(0, 1.5, "traffic *G*", "ink", 13, "start", dx=8, dy=-14)
    bx.label(0.22, 0, "share *S*", "ink", 13, "end", dy=33)
    pts = [(bx.X(s(i / 200)), bx.Y(i / 200)) for i in range(0, 301)]
    f.poly(pts[100:], "muted", None, 1.8)
    f.poly(pts[:101], "path", None, 3.6)
    bx.seg(1 / (2 * math.e), 0.2, 1 / (2 * math.e), 0.8, "warn", 1.6, dash=True)
    bx.dot(1 / (2 * math.e), 0.5, "warn")
    bx.label(0.02, 0.8, "not in the paper", "muted", 12.5, "start", dx=2, dy=-4)
    bx.label(0.02, 0.45, "in the paper", "path", 12.5, "start", dx=2, bold=True)
    return f


# -- 9.12 optimisation from words ------------------------------


@figure("opt-concert")
def _():
    f = Fig(680, 310, "Two panels over the price of a ticket from 10 to 30 dollars. Left: two hill-shaped curves. The takings have their top of 4,500 dollars at a price of 15. The money left over has its top of 3,380 dollars at a price of 17. Both reach 0 at 30. Right: the margin climbs from 60 per cent at 10 dollars to 87 per cent at 30 dollars, where a hollow dot carries the words: nobody comes.")
    ax = _panel(f, (60, 40, 330, 216), (10, 30), (0, 5000), (5, 1000), (10, 15, 20, 25, 30), (0, 1000, 2000, 3000, 4000, 5000), _thousands)
    ax.label(10, 5000, "dollars in one evening", "ink", 13, "start", dx=8, dy=-14)
    ax.label(30, 0, "price of a ticket", "ink", 13, "end", dy=33)
    t = lambda p: p * (600 - 20 * p)  # noqa: E731
    s = lambda p: (p - 4) * (600 - 20 * p)  # noqa: E731
    ax.plot(t, "path", 3, domain=(10, 30))
    ax.plot(s, "done", 3, domain=(10, 30))
    ax.dot(15, 4500, "path")
    ax.label(15, 4500, "takings: 15", "path", 13, "start", dx=8, dy=-12, bold=True)
    ax.dot(17, 3380, "done")
    ax.label(17, 3380, "left over: 17", "done", 13, "middle", dx=-6, dy=20, bold=True)
    bx = _panel(f, (456, 40, 200, 216), (10, 30), (0, 100), (5, 20), (10, 15, 20, 25, 30), (0, 20, 40, 60, 80, 100))
    bx.label(10, 100, "margin in per cent", "ink", 13, "start", dx=8, dy=-14)
    bx.label(30, 0, "price of a ticket", "ink", 13, "end", dy=33)
    bx.plot(lambda p: 100 * (p - 4) / p, "warn", 3, domain=(10, 30))
    bx.dot(30, 100 * 26 / 30, "warn", hollow=True)
    bx.label(30, 100 * 26 / 30, "nobody comes", "warn", 13, "end", dx=0, dy=24, bold=True)
    return f


@figure("opt-cans")
def _():
    f = Fig(640, 290, "Four cans standing side by side on one line, drawn to the same scale. The first is 81 millimetres wide and 81 tall. The second is 75 wide and 96 tall. The third is 71 wide and 108 tall. The fourth is 73 wide and 110 tall and has a rim at the top and at the bottom.")
    k = 1.55
    base = 214
    for i, (w, h, one, two, colour) in enumerate(((81.49, 81.49, "metal in", "the can", "path"), (75.2, 95.7, "metal", "bought", "path"), (70.8, 108.1, "bought, lids", "thicker", "path"), (73, 110, "on the", "shelf", "warn"))):
        cx = 88 + i * 155
        x0, x1, top = cx - w * k / 2, cx + w * k / 2, base - h * k
        ry = 9
        side = [(x0, top), (x0, base)] + [(cx - w * k / 2 * math.cos(math.radians(a)), base + ry * math.sin(math.radians(a))) for a in range(0, 181, 6)] + [(x1, top)]
        f.poly(side, colour, colour, 2, closed=True)
        lid = [(cx + w * k / 2 * math.cos(math.radians(a)), top + ry * math.sin(math.radians(a))) for a in range(0, 360, 6)]
        f.poly(lid, colour, None, 2, closed=True)
        f.text(cx, (top + base) / 2 + 4, f"{show(w, 0)} × {show(h, 0)}", "ink", 14, bold=True)
        f.text(cx, base + 34, one, "ink", 13)
        f.text(cx, base + 52, two, "ink", 13)
    return f


@figure("opt-tug")
def _():
    f = Fig(660, 340, "Three curves against the number of days between two cleanings, from 0 to 45. A straight line climbs from 0 to 225. A falling curve comes down from above. They cross at 18 days, at 90 dollars each. Their sum has its lowest point there, 180 dollars. At 9 days and at 36 days the sum is 225, and a dashed level line joins the two points.")
    ax = _panel(f, (60, 36, 570, 250), (0, 45), (0, 320), (5, 40), tuple(range(0, 46, 9)), tuple(range(0, 321, 80)))
    ax.label(0, 320, "dollars a day", "ink", 13, "start", dx=8, dy=-14)
    ax.label(45, 0, "days between two cleanings", "ink", 13, "end", dy=33)
    ax.plot(lambda t: 5 * t, "done", 2.5, domain=(0, 45))
    ax.plot(lambda t: 1620 / t, "compare", 2.5, domain=(5.07, 45))
    ax.plot(lambda t: 5 * t + 1620 / t, "path", 3.2, domain=(5.63, 45))
    ax.seg(9, 225, 36, 225, "ink", 1.3, dash=True)
    ax.seg(18, 0, 18, 180, "ink", 1.3, dash=True)
    for t in (9, 36):
        ax.dot(t, 225, "ink")
        ax.seg(t, 0, t, 225, "ink", 1.1, dash=True)
    ax.dot(18, 90, "ink")
    ax.dot(18, 180, "warn")
    ax.label(18, 180, "best: 90 + 90 = 180", "warn", 13, "start", dx=8, dy=20, bold=True)
    ax.label(27, 225, "both 225", "ink", 12.5, "middle", dy=-9)
    ax.label(41, 205, "dust", "done", 13, "start", dx=2, dy=20, bold=True)
    ax.label(41, 1620 / 41, "cleaning", "compare", 13, "middle", dy=-11, bold=True)
    ax.label(43, 5 * 43 + 1620 / 43, "sum", "path", 13, "end", dx=-10, dy=-8, bold=True)
    return f


@figure("opt-log")
def _():
    f = Fig(620, 310, "Two panels. Left: a circle with a rectangle inside it, higher than wide, whose corners lie on the circle. A dashed diagonal is divided into three equal parts by two dots. From one dot a line at a right angle goes to one corner, from the other dot to the opposite corner. Right: the strength of the beam against its width from 0 to 30 centimetres. It climbs to 10,392 at 17.3 and falls to 0 at 30. A second dot at 21.2 marks the square beam.")
    cx, cy, r = 146, 156, 116
    f.circle(cx, cy, r, "ink", "muted", 2)
    w, h = 1 / math.sqrt(3), math.sqrt(2 / 3)
    P = [(cx - r * w, cy + r * h), (cx + r * w, cy + r * h), (cx + r * w, cy - r * h), (cx - r * w, cy - r * h)]
    f.poly(P, "path", "path", 2.4, closed=True)
    a, c = P[0], P[2]
    f.line(a[0], a[1], c[0], c[1], "ink", 1.6, dash=True)
    m1 = (a[0] + (c[0] - a[0]) / 3, a[1] + (c[1] - a[1]) / 3)
    m2 = (a[0] + 2 * (c[0] - a[0]) / 3, a[1] + 2 * (c[1] - a[1]) / 3)
    f.line(m1[0], m1[1], P[1][0], P[1][1], "warn", 2)
    f.line(m2[0], m2[1], P[3][0], P[3][1], "warn", 2)
    for m in (m1, m2):
        f.dot(m[0], m[1], "warn")
    f.text(cx, cy + r * h + 14, "*w*", "path", 14, bold=True)
    f.text(cx - r * w - 13, cy + 5, "*h*", "path", 14, bold=True)
    f.text(cx, 24, "30 cm across", "ink", 13)
    ax = _panel(f, (348, 40, 250, 216), (0, 30), (0, 12000), (5, 2000), (0, 10, 20, 30), (0, 4000, 8000, 12000), _thousands)
    ax.label(0, 12000, "strength", "ink", 13, "start", dx=8, dy=-14)
    ax.label(30, 0, "width in centimetres", "ink", 13, "end", dy=33)
    g = lambda x: x * (900 - x * x)  # noqa: E731
    ax.plot(g, "path", 3, domain=(0, 30))
    b = 30 / math.sqrt(3)
    ax.seg(b, 0, b, g(b), "ink", 1.3, dash=True)
    ax.dot(b, g(b), "warn")
    ax.label(b, g(b), "17.3", "warn", 13, "middle", dy=-13, bold=True)
    q = 30 / math.sqrt(2)
    ax.dot(q, g(q), "ink")
    ax.label(q, g(q), "square", "ink", 13, "start", dx=10, dy=-3)
    return f


def _wood912(x):
    """Hours from the hiker to the hut when the path enters the wood at x."""
    return math.hypot(2, x) / 5 + math.hypot(1.5, 4 - x) / 2.5


@figure("opt-wood")
def _():
    f = Fig(690, 350, "Left: a map. The hiker stands at the lower left, 2 kilometres below the edge of a wood. The hut lies at the upper right, 1.5 kilometres beyond the edge and 4 kilometres along. A dashed straight line joins them. The best path runs flatter through the meadow, meets the edge at 3.29 kilometres and climbs steeply through the wood. The angles alpha and beta lie between the path and the perpendicular to the edge. Right: the time in minutes against the place of entry from 0 to 4. The curve falls from 127 to 86 at 3.29 and rises a little.")
    k = 82
    x0, ye = 34, 146
    f.rect(x0 - 14, ye - 1.7 * k, 4.32 * k, 1.7 * k, "done", "done", 0.8)
    f.line(x0 - 14, ye, x0 - 14 + 4.32 * k, ye, "ink", 2)
    A, B, E = (x0, ye + 2 * k), (x0 + 4 * k, ye - 1.5 * k), (x0 + 3.291 * k, ye)
    f.line(A[0], A[1], B[0], B[1], "muted", 1.8, dash=True)
    f.line(A[0], A[1], E[0], E[1], "path", 3)
    f.line(E[0], E[1], B[0], B[1], "path", 3)
    f.line(E[0], ye - 78, E[0], ye + 78, "ink", 1.3, dash=True)
    for p, c in ((A, "ink"), (E, "warn"), (B, "ink")):
        f.dot(p[0], p[1], c)
    f.text(A[0] + 8, A[1] + 20, "hiker", "ink", 13, "start", bold=True)
    f.text(B[0] - 10, B[1] - 2, "hut", "ink", 13, "end", bold=True)
    f.text(x0, ye - 112, "wood: 2.5 km/h", "ink", 13, "start")
    f.text(x0 + 4.1 * k, ye + 128, "meadow: 5 km/h", "ink", 13, "end")
    f.text(E[0] - 24, ye + 46, "*α*", "warn", 15, bold=True)
    f.text(E[0] + 12, ye - 54, "*β*", "warn", 15, bold=True)
    ax = _panel(f, (456, 40, 210, 226), (0, 4), (80, 130), (1, 10), (0, 1, 2, 3, 4), (80, 90, 100, 110, 120, 130))
    ax.label(0, 130, "minutes", "ink", 13, "start", dx=8, dy=-14)
    ax.label(4, 80, "entry, km along", "ink", 13, "end", dy=33)
    ax.plot(lambda x: 60 * _wood912(x), "path", 3, domain=(0, 4))
    s = 8 / 3.5
    ax.dot(s, 60 * _wood912(s), "muted")
    ax.label(s, 60 * _wood912(s), "straight line", "ink", 12.5, "start", dx=2, dy=-12)
    ax.dot(3.291, 60 * _wood912(3.291), "warn")
    ax.label(3.291, 60 * _wood912(3.291), "3.29: 86.0", "warn", 13, "middle", dx=-14, dy=20, bold=True)
    return f


@figure("opt-cable")
def _():
    f = Fig(660, 470, "Upper part: a map. The fish farm lies 600 metres below the straight coast. A cable runs through the water to a landing point 250 metres along the coast and from there along the coast to the transformer at 1,500 metres. A shaded band on the coast from 150 to 350 metres marks rocks. Lower part: the cost in thousands of dollars against the landing point from 0 to 1,500. It falls from 153 to 147 at 250 and rises to 210. The band from 150 to 350 is shaded, and the curve has dots at its two edges, both near 148.")
    X = lambda m: 62 + m * 0.37  # noqa: E731
    yc = 40
    f.rect(X(-130), yc, 0.37 * 1720, 150, "new", "new", 0.8)
    f.line(X(-130), yc, X(1590), yc, "ink", 2.4)
    f.rect(X(150), yc - 7, 0.37 * 200, 14, "warn", "warn", 1)
    fy = yc + 0.2 * 600
    f.line(X(0), yc, X(0), fy, "ink", 1.2, dash=True)
    f.line(X(0), fy, X(250), yc, "path", 3)
    f.line(X(250), yc, X(1500), yc, "path", 4.5)
    f.dot(X(0), fy, "ink", 6)
    f.dot(X(1500), yc, "ink", 6)
    f.dot(X(250), yc, "done", 5)
    f.text(X(0) + 12, fy + 8, "fish farm", "ink", 13, "start", bold=True)
    f.text(X(1500), yc - 16, "transformer", "ink", 13, "end", bold=True)
    f.text(X(250), yc - 16, "rocks", "warn", 13, bold=True)
    f.text(X(0) - 6, yc + 62, "600", "ink", 13, "end")
    f.text(X(170), yc + 62, "650 m in the sea", "path", 13, "start", bold=True)
    f.text(X(860), yc + 22, "1,250 m along the coast", "path", 13, bold=True)
    c = lambda x: (130 * math.hypot(x, 600) + 50 * (1500 - x)) / 1000  # noqa: E731
    ax = _panel(f, (62, 232, 0.37 * 1500, 186), (0, 1500), (140, 220), (100, 10), (0, 250, 500, 750, 1000, 1250, 1500), (140, 160, 180, 200, 220))
    ax.area([(150, 140), (350, 140), (350, 220), (150, 220)], "warn")
    ax.label(0, 220, "thousand dollars", "ink", 13, "start", dx=8, dy=-12)
    ax.label(1500, 140, "landing point in metres", "ink", 13, "end", dy=33)
    ax.plot(c, "path", 3, domain=(0, 1500))
    ax.dot(250, c(250), "done")
    ax.label(250, c(250), "147.0", "done", 13, "middle", dy=-13, bold=True)
    for x, s, an, dx in ((150, "147.9", "end", -6), (350, "147.8", "start", 6)):
        ax.dot(x, c(x), "warn")
        ax.label(x, c(x), s, "warn", 13, an, dx=dx, dy=-14, bold=True)
    return f


@figure("opt-pipe")
def _():
    f = Fig(640, 340, "Three curves against the inside diameter from 0.8 to 1.8 decimetres. The price of the pipe is a line that climbs from 4,000 to 9,000 dollars. The price of the electricity falls steeply from above to about 200. Their sum has a valley of 7,560 at 1.26. Four dots on the sum mark the sizes in the shop: 11,274 at 0.9, 7,984 at 1.1, 7,561 at 1.25 and 8,381 at 1.6.")
    ax = _panel(f, (68, 36, 540, 250), (0.8, 1.8), (0, 14000), (0.1, 2000), (0.8, 1.0, 1.2, 1.4, 1.6, 1.8), tuple(range(0, 14001, 2000)), _thousands)
    ax.label(0.8, 14000, "dollars in 15 years", "ink", 13, "start", dx=8, dy=-14)
    ax.label(1.8, 0, "inside diameter in decimetres", "ink", 13, "end", dy=33)
    ax.plot(lambda d: 5000 * d, "done", 2.5, domain=(0.8, 1.8))
    ax.plot(lambda d: 4000 / d**5, "compare", 2.5, domain=(0.8, 1.8))
    k = lambda d: 5000 * d + 4000 / d**5  # noqa: E731
    ax.plot(k, "path", 3.2, domain=(0.836, 1.8))
    for d, s, an, dx, dy in ((0.9, "0.9", "start", 9, -4), (1.1, "1.1", "start", 3, -13), (1.25, "1.25", "middle", 3, -14), (1.6, "1.6", "middle", -4, -14)):
        ax.dot(d, k(d), "warn" if d == 1.25 else "ink")
        ax.label(d, k(d), s, "warn" if d == 1.25 else "ink", 13, an, dx=dx, dy=dy, bold=True)
    ax.label(1.7, 8500, "pipe", "done", 13, "middle", dx=12, dy=20, bold=True)
    ax.label(1.55, 4000 / 1.55**5, "electricity", "compare", 13, "middle", dy=-13, bold=True)
    ax.label(1.0, 9000, "sum", "path", 13, "start", dx=10, dy=-6, bold=True)
    return f


@figure("opt-corner")
def _():
    f = Fig(690, 330, "Left: the corner from above. A passage 1.6 metres wide comes from the left and meets a passage 0.9 metres wide that goes up. A pipe touches the inner corner, the outer wall below and the outer wall on the right. Its angle with the wide passage is theta. Right: the room for a pipe against theta from 15 to 80 degrees. The curve has a valley of 3.49 metres at 50.5 degrees. A dashed level line at 4 metres cuts it at 33 and 66 degrees, and one at 3.4 metres stays below it.")
    k = 82
    ox, oy = 262, 278
    wide, slim = 1.6 * k, 0.9 * k
    f.poly([(20, oy), (ox, oy), (ox, 24)], "ink", None, 3)
    f.poly([(20, oy - wide), (ox - slim, oy - wide), (ox - slim, 24)], "ink", None, 3)
    th = math.atan((1.6 / 0.9) ** (1 / 3))
    c = (ox - slim, oy - wide)
    low = (c[0] - wide / math.tan(th), oy)
    top = (ox, c[1] - slim * math.tan(th))
    f.line(low[0], low[1], top[0], top[1], "path", 5)
    f.dot(c[0], c[1], "warn", 5)
    f.arc(low[0], low[1], 34, 0, math.degrees(th), "warn", 2)
    f.text(low[0] + 48, low[1] - 15, "*θ*", "warn", 15, bold=True)
    f.line(40, oy - 4, 40, oy - wide + 4, "ink", 1.3, arrow=True)
    f.line(40, oy - wide + 4, 40, oy - 4, "ink", 1.3, arrow=True)
    f.text(48, oy - wide / 2 + 4, "1.6 m", "ink", 13, "start")
    f.line(ox - slim + 4, 42, ox - 4, 42, "ink", 1.3, arrow=True)
    f.line(ox - 4, 42, ox - slim + 4, 42, "ink", 1.3, arrow=True)
    f.text(ox - slim / 2, 32, "0.9 m", "ink", 13)
    ax = _panel(f, (376, 40, 290, 226), (15, 80), (3, 6), (5, 0.5), (20, 30, 40, 50, 60, 70, 80), (3, 4, 5, 6))
    ax.label(15, 6, "room in metres", "ink", 13, "start", dx=8, dy=-14)
    ax.label(80, 3, "angle *θ* in degrees", "ink", 13, "end", dy=33)
    room = lambda t: 1.6 / math.sin(math.radians(t)) + 0.9 / math.cos(math.radians(t))  # noqa: E731
    ax.plot(room, "path", 3, domain=(19.2, 77.9))
    ax.seg(15, 4, 80, 4, "warn", 1.6, dash=True)
    ax.seg(15, 3.4, 80, 3.4, "done", 1.6, dash=True)
    ax.label(80, 4, "4 m", "warn", 13, "end", dx=-4, dy=-9, bold=True)
    ax.label(80, 3.4, "3.4 m", "done", 13, "end", dx=-4, dy=17, bold=True)
    b = math.degrees(th)
    ax.dot(b, room(b), "ink")
    ax.label(b, room(b), "narrowest: 3.49", "ink", 13, "middle", dy=27, bold=True)
    return f


@figure("opt-gutter")
def _():
    f = Fig(640, 410, "Upper part: three cross-sections made from the same strip. Upright walls 7.5 high on a base of 15, area 112.5. A base of 10 with two walls of 10 at 60 degrees, area 129.9. A half circle, area 143.2. Lower part: the area against the angle from 0 to 120 degrees for walls that are thirds. It climbs from 0 to 129.9 at 60 degrees and falls. At 90 degrees it is 100.")
    k = 6.4
    y = 132
    f.poly([(40, y - 7.5 * k), (40, y), (40 + 15 * k, y), (40 + 15 * k, y - 7.5 * k)], "path", None, 4)
    f.text(40 + 7.5 * k, y - 20, "112.5", "ink", 14, bold=True)
    s3 = math.sqrt(3) / 2
    cx = 320
    f.poly([(cx - 10 * k, y - 10 * s3 * k), (cx - 5 * k, y), (cx + 5 * k, y), (cx + 10 * k, y - 10 * s3 * k)], "warn", None, 4)
    f.text(cx, y - 20, "129.9", "ink", 14, bold=True)
    r = 30 / math.pi * k
    f.arc(546, y - r, r, 180, 360, "path", 4)
    f.text(546, y - 20, "143.2", "ink", 14, bold=True)
    for x, s in ((40 + 7.5 * k, "upright walls"), (cx, "walls at 60 degrees"), (546, "half circle")):
        f.text(x, 30, s, "ink", 13)
    ax = _panel(f, (68, 186, 540, 172), (0, 120), (0, 150), (10, 25), (0, 30, 60, 90, 120), (0, 50, 100, 150))
    ax.label(0, 150, "area in cm²", "ink", 13, "start", dx=8, dy=-12)
    ax.label(120, 0, "angle of the walls in degrees", "ink", 13, "end", dy=33)
    g = lambda t: 100 * math.sin(math.radians(t)) * (1 + math.cos(math.radians(t)))  # noqa: E731
    ax.plot(g, "path", 3, domain=(0, 120))
    ax.dot(60, g(60), "warn")
    ax.label(60, g(60), "60°: 129.9", "warn", 13, "middle", dy=20, bold=True)
    ax.dot(90, 100, "ink")
    ax.label(90, 100, "90°: 100", "ink", 13, "start", dx=9, dy=-6)
    return f


@figure("opt-queue")
def _():
    f = Fig(620, 310, "The cost of a day in dollars against the spare capacity from 0 to 60 requests a second. The curve comes down from above, has its lowest point of 80 at 20 and climbs slowly to 133 at 60. The dashed line for the spare capacity climbs from 0, and the dashed curve for the waiting falls. An arrow at the left edge says: at a spare capacity of 1 the cost is 794.")
    ax = _panel(f, (56, 36, 530, 220), (0, 60), (0, 250), (5, 50), (0, 10, 20, 30, 40, 50, 60), (0, 50, 100, 150, 200, 250))
    ax.label(0, 250, "dollars a day", "ink", 13, "start", dx=8, dy=-14)
    ax.label(60, 0, "spare capacity, requests a second", "ink", 13, "end", dy=33)
    ax.plot(lambda s: 2 * s, "done", 2, domain=(0, 60), dash=True)
    ax.plot(lambda s: 800 / s, "compare", 2, domain=(3.2, 60), dash=True)
    ax.plot(lambda s: 2 * s + 800 / s, "path", 3.2, domain=(3.3, 60))
    ax.dot(20, 80, "warn")
    ax.label(20, 80, "best: 20", "warn", 13, "middle", dy=-14, bold=True)
    ax.label(60, 100, "spare capacity", "done", 13, "end", dx=-2, dy=16, bold=True)
    ax.label(48, 800 / 48, "waiting", "compare", 13, "middle", dy=-11, bold=True)
    ax.label(56, 2 * 56 + 800 / 56, "sum", "path", 13, "end", dx=-6, dy=-8, bold=True)
    ax.label(5, 222, "far above the picture: 794 at a spare capacity of 1", "ink", 12.5, "start", dx=14)
    return f


@figure("opt-river")
def _():
    f = Fig(690, 400, "Two maps with a river drawn as a level line. Left: the first village lies 3 kilometres above it, the second 5 kilometres above it and 6 kilometres farther along. Two pipes meet at the pump at 2.25 kilometres. A dashed line leads on from the pump to the mirror image of the second village below the river. Right: the same villages. One pipe goes up from the river at 1.27 kilometres to a fork 2.27 kilometres above it, where it splits into two pipes.")
    k = 38
    for i in (0, 1):
        x0 = 44 + i * 344
        yr = 224
        f.line(x0 - 26, yr, x0 + 6 * k + 30, yr, "new", 5)
        A, B = (x0, yr - 3 * k), (x0 + 6 * k, yr - 5 * k)
        f.line(A[0], A[1], A[0], yr, "ink", 1.1, dash=True)
        f.line(B[0], B[1], B[0], yr, "ink", 1.1, dash=True)
        f.text(A[0] - 7, yr - 1.5 * k + 4, "3", "ink", 13, "end")
        f.text(B[0] + 7, yr - 2.5 * k + 4, "5", "ink", 13, "start")
        if i == 0:
            P, M = (x0 + 2.25 * k, yr), (B[0], yr + 3.9 * k)
            f.line(P[0], P[1], A[0], A[1], "path", 3)
            f.line(P[0], P[1], B[0], B[1], "path", 3)
            e = (P[0] + 3.75 * k * 0.78, yr + 5 * k * 0.78)
            f.line(P[0], P[1], e[0], e[1], "muted", 2, dash=True, arrow=True)
            f.dot(P[0], P[1], "warn", 6)
            f.text(P[0] - 4, yr + 22, "pump at 2.25", "warn", 13, "end", bold=True)
            f.text(e[0] - 14, e[1] - 6, "to the mirror image", "ink", 12.5, "end")
            f.text(x0 + 3 * k, 22, "two pipes: 10 km", "ink", 14, bold=True)
        else:
            J, P = (x0 + 1.268 * k, yr - 2.268 * k), (x0 + 1.268 * k, yr)
            f.line(P[0], P[1], J[0], J[1], "path", 3)
            f.line(J[0], J[1], A[0], A[1], "path", 3)
            f.line(J[0], J[1], B[0], B[1], "path", 3)
            f.dot(P[0], P[1], "warn", 6)
            f.dot(J[0], J[1], "done", 5)
            f.text(J[0] + 12, J[1] + 16, "fork", "done", 13, "start", bold=True)
            f.text(P[0], yr + 22, "pump", "warn", 13, "middle", bold=True)
            f.text(x0 + 3 * k, 22, "with a fork: 9.2 km", "ink", 14, bold=True)
        for p in (A, B):
            f.dot(p[0], p[1], "ink", 6)
    return f


@figure("opt-flats")
def _():
    f = Fig(600, 310, "The chance to get the best flat against the number of flats that are refused, from 0 to 9. Nine dots: 0.283, 0.366, 0.399, 0.398, 0.373, 0.327, 0.265, 0.189 and 0.1 for 1 to 9 refused flats. At 0 the chance is 0.1. A thin curve for a large number of flats starts at 0, has its top at 3.68 and falls to 0 at 10.")
    ax = _panel(f, (56, 36, 510, 220), (0, 10), (0, 0.5), (1, 0.1), tuple(range(11)), (0, 0.1, 0.2, 0.3, 0.4, 0.5))
    ax.label(0, 0.5, "chance to get the best", "ink", 13, "start", dx=8, dy=-14)
    ax.label(10, 0, "flats refused at the start, out of 10", "ink", 13, "end", dy=33)
    ax.plot(lambda r: 0 if r <= 0 else -(r / 10) * math.log(r / 10), "muted", 2, domain=(0, 10))
    p = [0.1] + [r / 10 * sum(1 / j for j in range(r, 10)) for r in range(1, 10)]
    for r, v in enumerate(p):
        ax.dot(r, v, "warn" if r == 3 else "path")
    ax.label(3, p[3], "3: 0.399", "warn", 13, "middle", dy=-14, bold=True)
    ax.label(8, 0.8 * math.log(1.25), "many flats", "ink", 12.5, "end", dx=-8, dy=8)
    return f


def _save912(t):
    """Time and energy (in units of 10) for a minute of work in the paper's model, omega = 1/2, mu = 300."""
    a, b = 5, 1 - 16 / 300
    time = t / ((t - a) * (b - t / 600))
    fails = time / 300
    compute = 1 + fails * (5 + (t * t - 100) / (2 * t) + 50 / (2 * t))
    disk = 10 / (t - a) + fails * (10 + 100 / (2 * t))
    return time, time + compute + 10 * disk


@figure("opt-checkpoint")
def _():
    f = Fig(680, 430, "Upper part: a time line with three periods. Each period is a long bar for work and a short bar for the checkpoint. In the third period a failure strikes, and an arrow leads back to the last checkpoint: the work since then is done again. Lower part, left: the time for a minute of work against the period from 20 to 250 minutes. It has its lowest point of 1.286 at 53 minutes. Right: the energy. It has its lowest point of 4.05 at 128 minutes.")
    y = 50
    x = 40
    for i in range(3):
        w = 150 if i < 2 else 104
        f.rect(x, y, w, 30, "path", "path", 1.5)
        f.text(x + w / 2, y + 20, "work", "ink", 13)
        if i < 2:
            f.rect(x + w, y, 34, 30, "compare", "compare", 1.5)
            f.text(x + w + 17, y + 20, "C", "ink", 13, bold=True)
            x += w + 34
    fx = x + 104
    f.line(fx, y - 16, fx, y + 46, "warn", 3)
    f.text(fx + 8, y - 6, "failure", "warn", 13, "start", bold=True)
    f.rect(fx + 10, y, 60, 30, "ink", "muted", 1.5)
    f.text(fx + 40, y + 20, "D + R", "ink", 12.5)
    f.line(fx, y + 58, x + 4, y + 58, "warn", 2, arrow=True)
    f.text((x + fx) / 2, y + 76, "done again", "warn", 13, bold=True)
    f.brace(40, 224, y + 36, "one period *T*", "ink")
    ax = _panel(f, (56, 186, 270, 186), (0, 250), (1, 2.2), (50, 0.2), (50, 100, 150, 200, 250), (1, 1.4, 1.8, 2.2), _one)
    bx = _panel(f, (386, 186, 270, 186), (0, 250), (3, 9), (50, 1), (50, 100, 150, 200, 250), (3, 5, 7, 9))
    ax.label(0, 2.2, "time for a minute of work", "ink", 13, "start", dx=8, dy=-12)
    bx.label(0, 9, "energy for a minute of work", "ink", 13, "start", dx=8, dy=-12)
    for q in (ax, bx):
        q.label(250, 1 if q is ax else 3, "period in minutes", "ink", 13, "end", dy=33)
    ax.plot(lambda t: _save912(t)[0], "path", 3, domain=(20, 250))
    bx.plot(lambda t: _save912(t)[1], "warn", 3, domain=(22, 250))
    ax.dot(53.3, _save912(53.3)[0], "path")
    ax.label(53.3, _save912(53.3)[0], "53", "path", 13, "middle", dy=-13, bold=True)
    bx.dot(128.1, _save912(128.1)[1], "warn")
    bx.label(128.1, _save912(128.1)[1], "128", "warn", 13, "middle", dy=-13, bold=True)
    bx.dot(53.3, _save912(53.3)[1], "path")
    bx.label(53.3, _save912(53.3)[1], "53: a fifth more", "path", 13, "start", dx=8, dy=-6, bold=True)
    return f


# -- 9.13 sketching a curve from its formula -------------------


def _pump(x):
    return 2 * x * x / math.sqrt(x**4 - 7.84 * x * x + 16)


@figure("sk-pump")
def _():
    f = Fig(680, 300, "Two panels over the speed from 0 to 1,400 turns a minute. Both show four dots: 0.7 at 100 turns, 2.2 at 600, 2.1 at 1,000 and 2.0 at 1,400. Left: a dashed curve climbs through the dots and stays level at about 2. Right: the true curve climbs to a narrow peak of 10 at 202 turns, falls back quickly and passes through the same four dots.")
    pts = ((1, 0.66), (6, 2.24), (10, 2.08), (14, 2.04))
    for i in (0, 1):
        ax = _panel(f, (48 + i * 340, 40, 274, 206), (0, 14), (0, 11), (2, 1), (0, 2, 4, 6, 8, 10, 12, 14), (0, 2, 4, 6, 8, 10))
        ax.label(0, 11, "shake", "ink", 13, "start", dx=6, dy=-14)
        ax.label(14, 0, "hundred turns a minute", "ink", 13, "end", dy=33)
        if i == 0:
            ax.plot(lambda x: 2.1 * (1 - math.exp(-0.38 * x * x / (0.6 + 0.4 * x))), "compare", 2.6, dash=True)
            ax.label(7, 4.2, "four readings and a guess", "compare", 13, bold=True)
        else:
            ax.plot(_pump, "path", 3, samples=1400)
            ax.dot(2.02, 10.05, "warn")
            ax.label(2.02, 10.05, "202 turns: 10.05", "warn", 13, "start", dx=12, dy=2, bold=True)
            ax.label(7, 4.2, "the formula", "path", 13, "start", bold=True)
        for x, y in pts:
            ax.dot(x, y, "ink")
    return f


@figure("sk-debts")
def _():
    f = Fig(680, 330, "Two panels. Left: a curve that comes up from below at minus 3, has a hill of 13.66 at minus 1.853, comes down to touch the axis at 1, has a second hill of 6.05 at 3.103 and goes down through 4. Right: three branches separated by dashed upright lines at minus 1 and 3. The left branch falls from just below 1 through minus 2 and dives. The middle branch falls from far above to far below through 2. The right branch falls from far above towards 1.")
    ax = Axes(f, (28, 38, 288, 262), (-4, 5), (-6, 16), grid=(1, 2), ticks=(1, 4))
    ax.plot(lambda x: -0.25 * (x + 3) * (x - 1) ** 2 * (x - 4), "path", 3)
    for x, y, t, dx, an in ((-1.853, 13.661, "(−1.853, 13.66)", 10, "start"), (3.103, 6.053, "(3.103, 6.05)", 0, "middle")):
        ax.dot(x, y, "warn")
        ax.label(x, y, t, "warn", 13, an, dx=dx, dy=-13 if an == "middle" else 4, bold=True)
    ax.dot(1, 0, "done")
    bx = Axes(f, (370, 38, 280, 262), (-6, 8), (-6, 8), grid=(1, 1), ticks=(2, 2))
    for v in (-1, 3):
        bx.seg(v, -6, v, 8, "ink", 1.4, dash=True)
    bx.seg(-6, 1, 8, 1, "ink", 1.2, dash=True)
    bx.plot(lambda x: (x * x - 4) / (x * x - 2 * x - 3), "path", 3, domain=(-6, -1.001))
    bx.plot(lambda x: (x * x - 4) / (x * x - 2 * x - 3), "path", 3, domain=(-0.999, 2.999))
    bx.plot(lambda x: (x * x - 4) / (x * x - 2 * x - 3), "path", 3, domain=(3.001, 8))
    bx.label(5.6, 5.6, "falls,", "done", 13, bold=True)
    bx.label(5.6, 4.7, "always", "done", 13, bold=True)
    return f


@figure("sk-skeleton")
def _():
    f = Fig(600, 370, "A parabola through the origin and the two branches of 4 over x, both dashed, and their sum as a thick curve. On the right the sum comes down along the branch of 4 over x, has its lowest point at 2 with the height 3, and goes up along the parabola. On the left it comes down along the parabola, crosses the axis at minus 2.52 and dives along the other branch.")
    ax = Axes(f, (40, 40, 510, 296), (-7, 7), (-7, 11), grid=(1, 1), ticks=(1, 2))
    ax.plot(lambda x: x * x / 4, "done", 2, dash=True)
    for d in ((-7, -0.01), (0.01, 7)):
        ax.plot(lambda x: 4 / x, "compare", 2, domain=d, dash=True, samples=1400)
        ax.plot(lambda x: x * x / 4 + 4 / x, "path", 3.2, domain=d, samples=1400)
    ax.dot(2, 3, "warn")
    ax.label(2, 3, "valley (2, 3)", "warn", 13, "middle", dx=8, dy=-18, bold=True)
    ax.dot(-2.52, 0, "ink")
    ax.label(-2.52, 0, "−2.52", "ink", 13, "end", dx=-4, dy=36, bold=True)
    ax.label(-3.2, 5, "x²/4", "done", 14, "start", bold=True)
    ax.label(5.6, 0.72, "4/x", "compare", 14, "middle", dy=-13, bold=True)
    ax.label(5.1, 9, "the sum", "path", 14, "end", dx=-8, bold=True)
    return f


def _cube_exp(x):
    return x**3 * math.exp(-x)


@figure("sk-arcs")
def _():
    f = Fig(660, 330, "The curve of x cubed times e to the minus x from minus 1 to 8. It comes up from below on the left and is level at 0, goes on rising, bends over at 1.27 with the height 0.57, has its hill at 3 with the height 1.34, bends again at 4.73 with the height 0.93 and settles towards the axis. The parts that bend like a dome and the parts that bend like a bowl are drawn in two colours, and dots mark the places where they meet.")
    ax = Axes(f, (36, 36, 580, 250), (-1, 8), (-1, 1.8), grid=(1, 0.5), ticks=(1, 0.5))
    a, b = 3 - math.sqrt(3), 3 + math.sqrt(3)
    for d, c in (((-1, 0), "compare"), ((0, a), "done"), ((a, b), "compare"), ((b, 8), "done")):
        ax.plot(_cube_exp, c, 3.4, domain=d)
    ax.seg(2.3, _cube_exp(3), 3.7, _cube_exp(3), "ink", 1.4)
    ax.seg(-0.5, 0, 0.5, 0, "ink", 2.2)
    for x, s in ((a, 0.784), (b, -0.342)):
        y = _cube_exp(x)
        ax.seg(x - 0.55, y - 0.55 * s, x + 0.55, y + 0.55 * s, "ink", 1.4)
    for x in (0, a, 3, b):
        ax.dot(x, _cube_exp(x), "ink")
    ax.label(3, 1.344, "hill (3, 1.34)", "ink", 13, dy=-14, bold=True)
    ax.label(a, _cube_exp(a), "(1.27, 0.57)", "ink", 13, "start", dx=10, dy=10, bold=True)
    ax.label(b, _cube_exp(b), "(4.73, 0.93)", "ink", 13, "start", dx=10, dy=-10, bold=True)
    ax.label(0, 0, "level, no turn", "ink", 13, "start", dx=12, dy=30, bold=True)
    ax.label(4.2, -0.62, "dome", "compare", 14, bold=True)
    ax.label(5.2, -0.62, "bowl", "done", 14, bold=True)
    return f


@figure("sk-forced")
def _():
    f = Fig(680, 236, "Three small drawings. Left: a curve between two dashed upright lines comes down from far above, has a lowest point marked by a dot and goes up again. Middle: a curve with two hills and a valley between them. Two dots on the slopes mark where the bend changes. Right: a curve comes down from a hill and settles above a dashed level line. A dot on the way down marks the change of bend.")
    ax = Axes(f, (20, 28, 180, 160), (0, 4), (0, 6), grid=0, ticks=0, xname="", yname="")
    ax.seg(0.3, 0, 0.3, 6, "muted", 1.4, dash=True)
    ax.seg(3.7, 0, 3.7, 6, "muted", 1.4, dash=True)
    g = lambda x: 0.55 / (x - 0.3) + 0.9 / (3.7 - x) + 0.6  # noqa: E731
    ax.plot(g, "path", 3, domain=(0.31, 3.69))
    m = min((0.31 + 0.001 * i for i in range(3380)), key=g)
    ax.dot(m, g(m), "warn")
    f.text(110, 212, "a lowest point", "ink", 13, bold=True)
    bx = Axes(f, (252, 28, 180, 160), (0, 6), (0, 6), grid=0, ticks=0, xname="", yname="")
    h = lambda x: 4.4 * math.exp(-((x - 1.7) ** 2) / 0.9) + 3.4 * math.exp(-((x - 4.5) ** 2) / 1.0) + 0.6  # noqa: E731
    bx.plot(h, "path", 3)
    d2 = lambda x: h(x + 1e-3) - 2 * h(x) + h(x - 1e-3)  # noqa: E731
    for lo, hi in ((1.8, 2.8), (3.4, 4.4)):
        for _k in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if (d2(mid) > 0) == (d2(lo) > 0) else (lo, mid)
        bx.dot(lo, h(lo), "done")
    f.text(342, 212, "a valley and two bends", "ink", 13, bold=True)
    cx = Axes(f, (484, 28, 180, 160), (0, 6), (0, 6), grid=0, ticks=0, xname="", yname="")
    q = lambda x: 1.4 + 4 * (x / 1.4) ** 2 * math.exp(2 - 2 * x / 1.4)  # noqa: E731
    cx.seg(0, 1.4, 6, 1.4, "ink", 1.3, dash=True)
    cx.plot(q, "path", 3, domain=(0, 6))
    xi = 1.4 * (1 + 1 / math.sqrt(2))
    cx.dot(xi, q(xi), "done")
    f.text(574, 212, "a bend before the level", "ink", 13, bold=True)
    return f


@figure("sk-edges")
def _():
    f = Fig(680, 236, "Four small panels, each with a curve that begins at the origin. The square root starts straight up. x times its logarithm starts straight down, turns at 0.37 and comes back to the axis at 1. x squared times its logarithm leaves along the axis, sinks later and comes back at 1. e to the minus 1 over x lies on the axis at first and then rises.")
    items = (("√x", lambda x: math.sqrt(x), (0, 1.2), (0, 0.5, 1)), ("x ln x", lambda x: x * math.log(x) if x > 0 else 0, (-0.5, 0.25), (-0.5, -0.25, 0, 0.25)), ("x² ln x", lambda x: x * x * math.log(x) if x > 0 else 0, (-0.5, 0.25), (-0.5, -0.25, 0, 0.25)), ("e to the −1/x", lambda x: math.exp(-1 / x) if x > 0 else 0, (0, 0.5), (0, 0.25, 0.5)))
    for i, (name, g, yr, ys) in enumerate(items):
        ax = _panel(f, (38 + i * 168, 28, 128, 152), (0, 1.2), yr, (0.2, 0.25), (0, 0.5, 1), ys)
        if yr[0] < 0:
            ax.seg(0, 0, 1.2, 0, "ink", 1.2)
        ax.plot(g, "path", 3, samples=900)
        ax.dot(0, 0, "warn")
        f.text(38 + i * 168 + 64, 214, name, "ink", 14, bold=True)
    return f


@figure("sk-family")
def _():
    f = Fig(600, 350, "Four curves through the origin. For a equal to minus 1 the curve rises steeply all the way. For a equal to 0 it rises with a level pause at the origin. For a equal to 1 it has a small hill at minus 0.58 and a small valley at 0.58. For a equal to 3 it has a hill of 2 at minus 1 and a valley of minus 2 at 1.")
    ax = Axes(f, (44, 38, 500, 280), (-2.5, 2.5), (-4, 4), grid=(0.5, 1), ticks=(1, 1))
    for a, c in ((-1, "compare"), (0, "ink"), (1, "done"), (3, "path")):
        ax.plot(lambda x, a=a: x**3 - a * x, c, 3 if a == 3 else 2.4)
        if a > 0:
            r = math.sqrt(a / 3)
            ax.dot(-r, 2 * r**3, c)
            ax.dot(r, -2 * r**3, c)
    for x, t, c, an in ((1.38, "a = −1", "compare", "end"), (1.587, "0", "ink", "middle"), (1.797, "1", "done", "middle"), (2.196, "3", "path", "middle")):
        ax.label(x, 4, t, c, 14, an, dx=6 if an == "end" else 0, dy=-12, bold=True)
    ax.label(-1, 2, "hill", "path", 13, dy=-12, bold=True)
    ax.label(1, -2, "valley", "path", 13, dy=16, bold=True)
    return f


@figure("sk-window")
def _():
    f = Fig(680, 290, "Two panels with the same function. Left: from minus 10 to 10, with heights from minus 22 million to 0. The curve comes up steeply from the lower left corner and then lies on the axis. Right: from minus 1 to 10, with heights from minus 1 to 2. The curve has a level place at 0 and a hill of 1.34 at 3, and it settles towards the axis.")
    ax = _panel(f, (74, 38, 250, 206), (-10, 10), (-22.1, 2), (5, 5), (-10, -5, 0, 5, 10), (-20, -15, -10, -5, 0))
    ax.label(-10, 2, "millions", "ink", 13, "start", dx=6, dy=-14)
    ax.plot(lambda x: _cube_exp(x) / 1e6, "path", 3, samples=900)
    ax.label(1.5, -11, "nothing to see?", "compare", 14, bold=True)
    bx = _panel(f, (402, 38, 250, 206), (-1, 10), (-1, 2), (1, 0.5), (0, 2, 4, 6, 8, 10), (-1, 0, 1, 2))
    bx.seg(-1, 0, 10, 0, "ink", 1.2)
    bx.plot(_cube_exp, "path", 3)
    for x in (0, 3 - math.sqrt(3), 3, 3 + math.sqrt(3)):
        bx.dot(x, _cube_exp(x), "ink")
    return f


@figure("sk-motor")
def _():
    f = Fig(660, 350, "The turning force against the slip from minus 1 to 1. The curve is the same after half a turn about the origin. On the right it rises steeply to 80 at 0.2 and falls, first quickly and later slowly, to 30.8 at 1. A level line at 60 meets it at 0.09 and at 0.443. A level line at 90 passes above it. A level line at 40 lies above the curve at the right end. On the left there is a valley of minus 80 at minus 0.2.")
    ax = Axes(f, (52, 34, 570, 282), (-1, 1), (-100, 100), grid=(0.2, 20), ticks=(0.2, 40), xname="", yname="", fmt=show)
    T = lambda s: 800 * s / (1 + 25 * s * s)  # noqa: E731
    ax.label(1, 0, "slip *s*", "ink", 13, "end", dy=32)
    ax.label(0, 100, "newton metres", "ink", 13, "start", dx=12, dy=-8)
    ax.seg(0, 90, 1, 90, "warn", 1.6, dash=True)
    ax.seg(0, 60, 1, 60, "done", 1.6, dash=True)
    ax.plot(T, "path", 3.2)
    ax.dot(0.2, 80, "path")
    ax.label(0.2, 80, "80", "path", 13, "end", dx=-9, dy=-5, bold=True)
    ax.dot(0.0903, 60, "done")
    ax.dot(0.443, 60, "compare")
    ax.label(0.443, 60, "stops from here", "compare", 13, "start", dx=8, dy=-10, bold=True)
    ax.label(0.0903, 60, "runs", "done", 13, "end", dx=-30, dy=0, bold=True)
    ax.label(1, 90, "load 90: stalls", "warn", 13, "end", dy=-10, bold=True)
    ax.dot(1, 800 / 26, "ink")
    ax.label(1, 800 / 26, "at rest: 30.8", "ink", 13, "end", dx=-4, dy=16, bold=True)
    for s in (-1, 1):
        ax.dot(s * math.sqrt(3) / 5, s * 40 * math.sqrt(3), "ink", hollow=True)
    ax.dot(-0.2, -80, "path")
    ax.label(-0.62, -84, "driven: a generator", "path", 13, bold=True)
    return f


@figure("sk-lens")
def _():
    f = Fig(620, 380, "The curve with a dashed upright line at 10 and a dashed slanting line. On the right a valley at 20 with the height 40, between the upright line and the slanting line. A level line at 45 meets it at 15 and at 30. A level line at 35 passes below the valley. On the left a hill at the origin, from which the curve dives along the upright line.")
    ax = Axes(f, (44, 34, 530, 312), (-20, 60), (-40, 100), grid=(10, 20), ticks=(10, 20), xname="", yname="")
    g = lambda u: u * u / (u - 10)  # noqa: E731
    ax.label(60, 0, "lamp to glass, cm", "ink", 13, "end", dy=32)
    ax.label(-20, 100, "lamp to wall, cm", "ink", 13, "start", dx=4, dy=4)
    ax.seg(10, -40, 10, 100, "ink", 1.4, dash=True)
    ax.seg(-20, -10, 60, 70, "ink", 1.4, dash=True)
    ax.plot(g, "path", 3.2, domain=(-20, 9.99), samples=1200)
    ax.plot(g, "path", 3.2, domain=(10.01, 60), samples=1200)
    ax.seg(12, 45, 60, 45, "done", 1.5)
    ax.seg(12, 35, 60, 35, "warn", 1.5)
    ax.dot(15, 45, "done")
    ax.dot(30, 45, "done")
    ax.dot(20, 40, "path")
    ax.label(60, 45, "wall at 45: twice", "done", 13, "end", dy=-9, bold=True)
    ax.label(60, 35, "wall at 35: never", "warn", 13, "end", dy=13, bold=True)
    ax.dot(0, 0, "path")
    ax.label(9, -30, "magnifying glass", "path", 13, "end", dx=-14, bold=True)
    return f


@figure("sk-heights")
def _():
    f = Fig(680, 290, "Two panels over the height from 140 to 200 centimetres. Left: two dashed bells with their tops at 163 and 176, and their sum with one broad flat hill at 169.5. Right: two dashed bells with their tops at 159 and 180, and their sum with two hills and a valley at 169.5.")
    for i, half in enumerate((6.5, 10.5)):
        ax = _panel(f, (28 + i * 334, 40, 296, 204), (140, 200), (0, 1.5), (10, 0.25), (140, 150, 160, 170, 180, 190, 200), ())
        lo, hi = 169.5 - half, 169.5 + half
        b = lambda x, m: math.exp(-((x - m) ** 2) / 98)  # noqa: E731
        ax.plot(lambda x, lo=lo: b(x, lo), "compare", 1.8, dash=True)
        ax.plot(lambda x, hi=hi: b(x, hi), "done", 1.8, dash=True)
        ax.plot(lambda x, lo=lo, hi=hi: b(x, lo) + b(x, hi), "path", 3.2)
        ax.label(200, 0, "centimetres", "ink", 13, "end", dy=33)
        ax.label(170, 1.5, "13 apart: one hill" if i == 0 else "21 apart: two hills", "path", 14, dy=-14, bold=True)
        ax.dot(169.5, 2 * math.exp(-(half**2) / 98), "warn")
    return f


@figure("sk-five")
def _():
    f = Fig(680, 430, "Five small panels. a: a curve that falls, has a valley at (−2, −2), rises to a hill at (2, 2) and falls. b: a curve that touches the axis at 0 and settles at 4 on both sides. c: two branches beside a dashed upright line at 2, with a hill at (−1, −2) on the left one and a valley at (5, 10) on the right one. d: two branches beside the y-axis, both diving there. The right one crosses the axis at 1 and has a low hill at 2. e: a curve that comes down from the left, touches the axis at 0 and has a hill at 2.")
    items = (
        ("a", (-5, 5), (-5, 5), 1, 2, lambda x: (12 * x - x**3) / 8, ((-5, 5),), ((-2, -2), (2, 2)), ((0, 0),)),
        ("b", (-6, 6), (-1, 5), 1, 2, lambda x: 4 * x * x / (x * x + 3), ((-6, 6),), ((0, 0),), ((-1, 1), (1, 1))),
        ("c", (-10, 14), (-14, 22), 2, 4, lambda x: (x * x + 5) / (x - 2), ((-10, 1.99), (2.01, 14)), ((-1, -2), (5, 10)), ()),
        ("d", (-4, 8), (-2, 1), 1, 2, lambda x: 1 / x - 1 / x**2, ((-4, -0.01), (0.01, 8)), ((2, 0.25),), ((3, 2 / 9),)),
        ("e", (-1.5, 8), (-0.5, 2), 1, 2, lambda x: x * x * math.exp(-x), ((-1.5, 8),), ((0, 0), (2, 4 * math.exp(-2))), ((2 - math.sqrt(2), 0.191), (2 + math.sqrt(2), 0.384))),
    )
    for i, (name, xr, yr, g, t, fn, doms, ext, inf) in enumerate(items):
        x0, y0 = 26 + (i % 3) * 222, 34 + (i // 3) * 204
        gy = {"c": 4, "d": 0.5, "e": 0.5}.get(name, 1)
        ax = Axes(f, (x0, y0, 184, 148), xr, yr, grid=(g, gy), ticks=(t, {"c": 8, "d": 1, "e": 1}.get(name, 2)), xname="", yname="")
        if name == "c":
            ax.seg(2, yr[0], 2, yr[1], "ink", 1.3, dash=True)
            ax.seg(xr[0], xr[0] + 2, xr[1], xr[1] + 2, "ink", 1.2, dash=True)
        if name == "b":
            ax.seg(xr[0], 4, xr[1], 4, "ink", 1.2, dash=True)
        for d in doms:
            ax.plot(fn, "path", 2.8, domain=d, samples=900)
        for p in ext:
            ax.dot(*p, "warn")
        for p in inf:
            ax.dot(*p, "done")
        f.text(x0 + 178, y0 + 10, f"({name})", "ink", 14, "end", bold=True)
    return f


def _hermite(knots):
    """A smooth curve through (x, y, slope) triples, cubic between two of them."""
    def g(x):
        for (a, ya, sa), (b, yb, sb) in zip(knots, knots[1:]):
            if a <= x <= b:
                h = b - a
                t = (x - a) / h
                return ya * (1 + 2 * t) * (1 - t) ** 2 + yb * t * t * (3 - 2 * t) + h * (sa * t * (1 - t) ** 2 - sb * t * t * (1 - t))
        return None
    return g


@figure("sk-repair")
def _():
    f = Fig(620, 320, "A curve that comes up from below through minus 2, has a hill of 4 at 0, falls through the axis between 1 and 2, has a valley of minus 1 at 3, rises through the axis again and settles below a dashed level line at 2. Hollow dots at 1 and at 5 mark the changes of bend.")
    ax = Axes(f, (40, 32, 540, 256), (-3, 11), (-4, 5), grid=(1, 1), ticks=(1, 1))
    ax.seg(-3, 2, 11, 2, "ink", 1.3, dash=True)
    left = lambda x: 4 - x * x * (1 - 0.06 * x) * 0.893 if x <= 0 else None  # noqa: E731
    mid = _hermite(((0, 4, 0), (1, 2.35, -2.75), (3, -1, 0), (5, 0.45, 1.0)))
    ax.plot(lambda x: left(x) if x <= 0 else (mid(x) if x <= 5 else 2 - 1.55 * math.exp(-(x - 5) / 1.55)), "path", 3.2, samples=1400)
    for p, t, dy in (((0, 4), "(0, 4)", -14), ((3, -1), "(3, −1)", 17)):
        ax.dot(*p, "warn")
        ax.label(*p, t, "warn", 13, dx=26 if dy < 0 else 0, dy=dy + (10 if dy < 0 else 0), bold=True)
    ax.dot(-2, 0, "ink")
    ax.dot(1, 2.35, "done", hollow=True)
    ax.dot(5, 0.45, "done", hollow=True)
    ax.label(5, 0.45, "our choice: 5", "done", 13, "middle", dx=12, dy=36, bold=True)
    return f


@figure("sk-match")
def _():
    f = Fig(680, 420, "Four graphs. A: level at the origin, then rising like a straight line on the right and falling like one on the left. B: touches the axis at 0, has a hill of one half on each side and returns to the axis. C: touches the axis at 0 and settles at 1 on both sides. D: level at the origin, with a hill on the right and a valley on the left, and returns slowly to the axis.")
    items = (("A", lambda x: x**3 / (1 + x * x), (-4, 4), 1), ("B", lambda x: x * x / (1 + x**4), (-1, 1.5), 0.5), ("C", lambda x: x * x / (1 + x * x), (-1, 1.5), 0.5), ("D", lambda x: x**3 / (1 + x**4), (-1, 1), 0.5))
    for i, (name, g, yr, gy) in enumerate(items):
        x0, y0 = 34 + (i % 2) * 334, 32 + (i // 2) * 202
        ax = Axes(f, (x0, y0, 286, 154), (-5, 5), yr, grid=(1, gy), ticks=(1, 2 if name == "A" else 0.5), xname="", yname="")
        ax.plot(g, "path", 3)
        f.text(x0 + 14, y0 + 14, name, "ink", 17, "start", bold=True)
    return f


@figure("sk-coil")
def _():
    f = Fig(600, 420, "Two graphs above each other over the time from minus 3 to 3. Above: a bell-shaped hill with the height 1 at 0. Below: a curve with a valley of minus 0.86 at minus one half, a zero at 0 and a hill of 0.86 at one half. Dashed upright lines join the points of inflection above with the valley and the hill below, and the hill above with the zero below.")
    ax = Axes(f, (50, 30, 500, 140), (-3, 3), (0, 1.2), grid=(0.5, 0.2), ticks=(1, 0.4), xname="*t*", yname="")
    bx = Axes(f, (50, 212, 500, 180), (-3, 3), (-1, 1), grid=(0.5, 0.25), ticks=(1, 0.5), xname="*t*", yname="")
    g = lambda t: (1 + t * t) ** -1.5  # noqa: E731
    u = lambda t: 3 * t * (1 + t * t) ** -2.5  # noqa: E731
    for t in (-0.5, 0, 0.5):
        f.line(ax.X(t), ax.Y(g(t)), bx.X(t), bx.Y(u(t)), "ink", 1.2, dash=True)
    ax.plot(g, "path", 3)
    bx.plot(u, "done", 3)
    for t in (-0.5, 0.5):
        ax.dot(t, g(t), "ink")
        bx.dot(t, u(t), "warn")
    ax.dot(0, 1, "warn")
    bx.dot(0, 0, "ink")
    ax.label(3, 1.05, "field through the ring", "path", 14, "end", bold=True)
    bx.label(3, 0.8, "voltage", "done", 14, "end", bold=True)
    bx.label(0.5, 0.859, "0.86", "warn", 13, "start", dx=9, dy=-4, bold=True)
    return f


@figure("sk-planet")
def _():
    f = Fig(620, 350, "A curve against the distance from 0 to 6. It comes down steeply from far above near 0, crosses the axis at one half, has its lowest point of minus 1 at the distance 1 and climbs slowly towards 0 from below. A level line at minus 0.75 meets it at 0.67 and at 2. A level line at 0.5 meets it once, at 0.45.")
    ax = Axes(f, (56, 32, 520, 280), (0, 6), (-1.25, 1.25), grid=(0.5, 0.25), ticks=(1, 0.5), xname="*r*", yname="")
    ax.label(0, 1.25, "height, energy", "ink", 13, "start", dx=60, dy=-6)
    v = lambda r: 1 / r**2 - 2 / r  # noqa: E731
    ax.plot(v, "path", 3.2, domain=(0.2, 6), samples=1600)
    ax.seg(2 / 3, -0.75, 2, -0.75, "done", 2.4)
    ax.dot(2 / 3, -0.75, "done")
    ax.dot(2, -0.75, "done")
    ax.label(2, -0.75, "to and fro between 0.67 and 2", "done", 13, "start", dx=10, dy=4, bold=True)
    ax.seg(0.449, 0.5, 6, 0.5, "warn", 2, arrow=True)
    ax.dot(0.449, 0.5, "warn")
    ax.label(6, 0.5, "comes in once and leaves", "warn", 13, "end", dy=-12, bold=True)
    ax.dot(1, -1, "ink")
    ax.label(1, -1, "(1, −1)", "ink", 13, dy=17, bold=True)
    ax.dot(1.5, -8 / 9, "ink", hollow=True)
    return f


@figure("sk-campaign")
def _():
    f = Fig(620, 330, "The profit in thousands of euros against the money spent, from 0 to 10 thousand. The curve starts at 0, dips to minus 2.6 at about 0.5, crosses the axis at 1.15, climbs to 17.6 at 4.1, falls and crosses the axis again at 7.85.")
    ax = Axes(f, (52, 32, 520, 256), (0, 10), (-20, 25), grid=(1, 5), ticks=(1, 10), xname="", yname="")
    ax.label(0, 25, "profit", "ink", 13, "start", dx=12, dy=-6)
    ax.label(10, -20, "thousand euros spent", "ink", 13, "end", dy=18)
    p = lambda x: 90 * x * x / (x * x + 9) - 10 * x  # noqa: E731
    ax.plot(p, "path", 3.2)
    ax.seg(4.1, 0, 4.1, p(4.1), "ink", 1.2, dash=True)
    ax.dot(4.1, p(4.1), "done")
    ax.label(4.1, p(4.1), "4,100 euros", "done", 13, dy=-14, bold=True)
    ax.dot(0.5, p(0.5), "warn")
    ax.label(0.5, p(0.5), "the careful trial", "warn", 13, "start", dx=6, dy=26, bold=True)
    for x in (1.146, 7.854):
        ax.dot(x, 0, "ink")
        ax.label(x, 0, show(x), "ink", 13, "start" if x > 2 else "end", dx=8 if x > 2 else -4, dy=-12, bold=True)
    return f


@figure("sk-gas")
def _():
    f = Fig(680, 330, "Two panels. Left: a curve that starts level at 0.043, climbs to a hill at 0.128 and falls slowly. A level line below the top meets it twice, a line at the top touches it, and a line above it does not meet it. Right: three pressure curves against the volume. The lowest one falls, has a valley, a small hill and falls again. The middle one falls with one level place at 0.128. The highest one falls all the way.")
    R, a, b = 0.08314, 3.64, 0.0427
    ax = _panel(f, (48, 40, 270, 240), (0.04, 0.4), (0, 32), (0.1, 4), (0.1, 0.2, 0.3, 0.4), (0, 8, 16, 24, 32))
    ax.label(0.04, 32, "*q*(*V*)", "ink", 14, "start", dx=6, dy=-14)
    ax.label(0.4, 0, "volume, litres", "ink", 13, "end", dy=33)
    ax.plot(lambda V: 2 * a * (V - b) ** 2 / V**3, "path", 3, domain=(b, 0.4))
    for T, c, t in ((280, "done", "280: two"), (303.8, "warn", "303.8: one"), (330, "compare", "330: none")):
        ax.seg(0.04, R * T, 0.4, R * T, c, 1.6, dash=True)
        ax.label(0.4, R * T, t, c, 12, "end", dx=-4 if T != 303.8 else -80, dy=-8.5 if T != 280 else 12, bold=True)
    bx = _panel(f, (398, 40, 260, 240), (0.04, 0.4), (0, 200), (0.1, 25), (0.1, 0.2, 0.3, 0.4), (0, 50, 100, 150, 200))
    bx.label(0.04, 200, "pressure, bar", "ink", 13, "start", dx=6, dy=-14)
    bx.label(0.4, 0, "volume, litres", "ink", 13, "end", dy=33)
    p = lambda V, T: R * T / (V - b) - a / V**2  # noqa: E731
    for T, c in ((280, "done"), (303.8, "warn"), (330, "compare")):
        bx.plot(lambda V, T=T: p(V, T), c, 2.8, domain=(0.044, 0.4), samples=900)
    for V in (0.09535, 0.18506):
        bx.dot(V, p(V, 280), "done")
    bx.dot(3 * b, p(3 * b, 303.8), "warn")
    bx.label(0.22, 110, "330", "compare", 13, "start", dx=-4, dy=6, bold=True)
    bx.label(0.13, 20, "280", "done", 13, "middle", dy=8, bold=True)
    return f


@figure("sk-cubics")
def _():
    f = Fig(660, 250, "Three small graphs through the origin. Left: a curve with a hill on the left and a valley on the right. Middle: a curve that rises with a level pause at the origin. Right: a curve that rises steeply all the way.")
    for i, (name, k) in enumerate((("*u*³ − *u*", -1), ("*u*³", 0), ("*u*³ + *u*", 1))):
        ax = Axes(f, (24 + i * 218, 26, 180, 174), (-1.6, 1.6), (-1.6, 1.6), grid=(0.5, 0.5), ticks=(1, 1), xname="", yname="")
        ax.plot(lambda u, k=k: u**3 + k * u, "path", 3)
        ax.dot(0, 0, "warn")
        f.text(24 + i * 218 + 90, 226, name, "ink", 15, bold=True)
    return f


@figure("sk-swish")
def _():
    f = Fig(680, 340, "Two panels. Left: the curve S from minus 6 to 4 with the dashed line y = u. It comes from just below the axis, has a valley of minus 0.278 at minus 1.278, passes through the origin and approaches the line from below. Two short upright strokes of equal length mark the depth of the valley and the gap to the line at 1.278. Right: three curves in a window from minus 25 to 10. For beta equal to 10 the curve looks like a kinked line. For beta equal to 1 it has a small dip near 0. For beta equal to 0.1 it has a wide dip of minus 2.8 at minus 12.8. A dotted frame marks the window from minus 5 to 3.")
    S = lambda u: u / (1 + math.exp(-u))  # noqa: E731
    ax = Axes(f, (28, 36, 280, 268), (-5, 4), (-1.5, 4), grid=(1, 1), ticks=(1, 1), xname="*u*", yname="")
    ax.seg(-1.5, -1.5, 4, 4, "ink", 1.4, dash=True)
    ax.plot(S, "path", 3.2)
    w = 1.2785
    ax.seg(-w, 0, -w, S(-w), "warn", 4)
    ax.seg(w, w, w, S(w), "warn", 4)
    ax.label(-w, S(-w), "0.278", "warn", 13, dy=16, bold=True)
    ax.label(w, 1.1, "0.278", "warn", 13, "start", dx=12, dy=8, bold=True)
    ax.label(2.6, 2.6, "*y* = *u*", "ink", 13, "end", dx=-10, dy=-6)
    bx = Axes(f, (366, 36, 280, 268), (-25, 9), (-5, 7), grid=(5, 1), ticks=(5, 2), xname="*x*", yname="")
    for beta, c in ((10, "compare"), (0.1, "done"), (1, "path")):
        bx.plot(lambda x, beta=beta: x / (1 + math.exp(-min(beta * x, 600)) if beta * x > -600 else math.inf), c, 2.8)
    f.rect(bx.X(-5), bx.Y(3), bx.X(3) - bx.X(-5), bx.Y(-2) - bx.Y(3), "ink", None, 1.6, dash=True)
    bx.dot(-12.785, -2.785, "warn")
    bx.label(-12.785, -2.785, "−12.8, depth 2.8", "warn", 13, dx=6, dy=34, bold=True)
    bx.label(-21, -3.2, "β = 0.1", "done", 13, "middle", dy=0, bold=True)
    bx.label(-1.5, -0.8, "1", "path", 14, "end", dx=-6, bold=True)
    bx.label(4, 5, "10", "compare", 14, "end", dx=-4, bold=True)
    bx.label(-5, 3, "their window", "ink", 13, "end", dx=-6, dy=8, bold=True)
    return f


# -- 9.14 the mean value theorem ------------------------------------


def _hermite914(knots):
    """A smooth curve through (x, y, slope) triples, cubic between two of them."""
    def g(x):
        for (a, ya, sa), (b, yb, sb) in zip(knots, knots[1:]):
            if a <= x <= b:
                h = b - a
                t = (x - a) / h
                return ya * (1 + 2 * t) * (1 - t) ** 2 + yb * t * t * (3 - 2 * t) + h * (sa * t * (1 - t) ** 2 - sb * t * t * (1 - t))
        return None
    return g


def _parallel914(g, a, b, slope, steps=4000):
    """The places between a and b at which g has the given slope."""
    e, out = 1e-5, []
    d = lambda x: (g(x + e) - g(x - e)) / (2 * e) - slope  # noqa: E731
    xs = [a + 2 * e + (b - a - 4 * e) * i / steps for i in range(steps + 1)]
    for p, q in zip(xs, xs[1:]):
        if d(p) * d(q) < 0:
            for _i in range(50):
                m = (p + q) / 2
                if d(p) * d(m) <= 0:
                    q = m
                else:
                    p = m
            out.append((p + q) / 2)
    return out


@figure("mvt-dive")
def _():
    f = Fig(680, 330, "Two panels with the depth in metres downwards over the time in minutes. Left, minutes 40 to 42: a dashed straight line from 27.0 metres up to 5.4 metres and three curves between the same two points. On each curve dots mark the places where it runs parallel to the straight line. Right, minutes 42 to 44: a level line at 5.4 metres, and a second line that goes up to the surface in 36 seconds, stays there for 48 seconds and comes down again.")
    ax = _panel(f, (50, 40, 280, 246), (40, 42), (-30, 0), (0.5, 5), (40, 41, 42), (0, -10, -20, -30), lambda v: show(-v))
    ax.label(40, 0, "depth", "ink", 13, "start", dy=-14)
    ax.label(42, -30, "minutes", "ink", 13, "end", dy=33)
    ax.seg(40, -27, 42, -5.4, "ink", 1.6, dash=True)
    curves = (
        (((40, -27, 0), (40.8, -24.6, 9), (42, -5.4, 14)), "path"),
        (((40, -27, 22), (41, -8.6, 9), (42, -5.4, 0)), "compare"),
        (((40, -27, 3), (40.6, -21, 14), (41.3, -14.6, 5.5), (42, -5.4, 12)), "done"),
    )
    for knots, colour in curves:
        g = _hermite914(knots)
        ax.plot(g, colour, 2.6)
        for c in _parallel914(g, 40, 42, 10.8):
            ax.dot(c, g(c), colour)
    bx = _panel(f, (388, 40, 268, 246), (42, 44), (-8, 0), (0.5, 1), (42, 43, 44), (0, -2, -4, -6, -8), lambda v: show(-v))
    bx.label(42, 0, "depth", "ink", 13, "start", dy=-14)
    bx.label(44, -8, "minutes", "ink", 13, "end", dy=33)
    bx.seg(42, -5.4, 44, -5.4, "path", 2.8)
    for p, q in (((42, -5.4), (42.6, 0)), ((42.6, 0), (43.4, 0)), ((43.4, 0), (44, -5.4))):
        bx.seg(*p, *q, "warn", 2.8)
    bx.label(43, -5.4, "waits", "path", 13, dy=18, bold=True)
    bx.label(43, 0, "at the surface", "warn", 13, dy=18, bold=True)
    for x in (42, 44):
        bx.dot(x, -5.4, "ink")
    for x, y in ((40, -27), (42, -5.4)):
        ax.dot(x, y, "ink")
    return f


@figure("mvt-ruler")
def _():
    f = Fig(600, 340, "A smooth curve between two places a and b. A straight line joins its two ends. Three dashed lines are parallel to it, each further up. The highest one only touches the curve, at a place c, and there the direction of the curve is the same.")
    g = lambda x: 1.2 + 5.4 * (1 - math.exp(-0.62 * (x - 1))) - 0.04 * (x - 1) ** 2  # noqa: E731
    ax = Axes(f, (36, 30, 530, 270), (0, 9), (0, 8), grid=(1, 1), ticks=(20, 20), xname="", yname="", tick_labels=False)
    a, b = 1, 8
    m = (g(b) - g(a)) / (b - a)
    c = _parallel914(g, a, b, m)[0]
    lift = g(c) - g(a) - m * (c - a)
    for part, colour, dash in ((0, "ink", False), (0.36, "muted", True), (0.7, "muted", True), (1, "warn", True)):
        ax.seg(a - 0.5, g(a) - 0.5 * m + part * lift, b + 0.5, g(b) + 0.5 * m + part * lift, colour, 2.2 if part in (0, 1) else 1.5, dash=dash)
    ax.plot(g, "path", 3.2, domain=(a, b))
    for x, t in ((a, "a"), (b, "b")):
        ax.dot(x, g(x), "ink")
        ax.seg(x, 0, x, g(x), "muted", 1.2, dash=True)
        ax.label(x, 0, f"*{t}*", "ink", 15, dy=16)
    ax.seg(c, 0, c, g(c), "warn", 1.2, dash=True)
    ax.dot(c, g(c), "warn")
    ax.label(c, 0, "*c*", "warn", 15, dy=16, bold=True)
    ax.label(c, g(c), "last touch", "warn", 13, "end", dx=-14, dy=-14, bold=True)
    ax.seg(6.3, g(a) + m * (6.3 - a) + 0.1, 6.3, g(a) + m * (6.3 - a) + lift - 0.1, "muted", 1.6, arrow=True)
    return f


@figure("mvt-count")
def _():
    f = Fig(680, 320, "Two panels for x from minus 2 to 2. Left: a rising exponential curve and a straight line that meet at (0, 1) and at (1, 3). Right: the difference of the two, a curve that comes down from the left, crosses the axis at 0, has its lowest point at 0.57 and crosses the axis upwards at 1.")
    ax = Axes(f, (36, 34, 288, 250), (-2, 2), (-4, 6), grid=(0.5, 1), ticks=(1, 2))
    ax.plot(lambda x: 3**x, "path", 3)
    ax.plot(lambda x: 2 * x + 1, "compare", 2.6)
    for p in ((0, 1), (1, 3)):
        ax.dot(*p, "warn")
    ax.label(1.36, 5.2, "3ˣ", "path", 15, "end", dx=2, bold=True)
    ax.label(-1.2, -2.6, "2x + 1", "compare", 14, "start", bold=True)
    bx = Axes(f, (376, 34, 280, 250), (-2, 2), (-1, 4), grid=(0.5, 0.5), ticks=(1, 1))
    d = lambda x: 3**x - 2 * x - 1  # noqa: E731
    bx.plot(d, "path", 3)
    c = math.log(2 / math.log(3)) / math.log(3)
    bx.seg(c - 0.45, d(c), c + 0.45, d(c), "done", 2.6)
    bx.dot(c, d(c), "done")
    bx.label(c, d(c), "level once", "done", 13, dy=20, bold=True)
    for x in (0, 1):
        bx.dot(x, 0, "warn")
    bx.label(0.14, 3.24, "the difference", "path", 13, "start", bold=True)
    return f


@figure("mvt-floors")
def _():
    f = Fig(600, 330, "Three panels, one below the other, over the same interval. At the bottom the second derivative, a curve that never touches the axis. In the middle the first derivative, a rising curve with one zero. At the top the function, a bowl with two zeros. Dashed upright lines lead from the level place of the function down to the zero of the first derivative.")
    fn = (lambda x: 0.16 * (x - 1.6) * (x - 7.2) * (1 + 0.04 * x), lambda x: None, lambda x: None)[0]
    e = 1e-3
    d1 = lambda x: (fn(x + e) - fn(x - e)) / (2 * e)  # noqa: E731
    d2 = lambda x: (fn(x + e) - 2 * fn(x) + fn(x - e)) / e**2  # noqa: E731
    c = next(x / 1000 for x in range(9000) if d1(x / 1000) > 0)
    for i, (g, yr, name, count, colour) in enumerate((
        (fn, (-1.6, 2.2), "f", "at most two zeros", "path"),
        (d1, (-1.4, 1.8), "f′", "at most one zero", "compare"),
        (d2, (-0.25, 0.8), "f″", "no zero", "done"),
    )):
        y0 = 18 + i * 104
        ax = Axes(f, (52, y0, 360, 86), (0, 9), yr, grid=(1, 20), ticks=(20, 20), xname="", yname="", tick_labels=False)
        ax.plot(lambda x, g=g, yr=yr: g(x) if yr[0] <= g(x) <= yr[1] else None, colour, 3)
        f.text(26, y0 + 43, name, colour, 17, bold=True)
        f.text(432, y0 + 43, count, colour, 14, "start", bold=True)
        if i == 0:
            for z in (1.6, 7.2):
                ax.dot(z, 0, "warn")
            ax.seg(c, fn(c), c, yr[0], "muted", 1.3, dash=True)
            ax.dot(c, fn(c), "compare")
        if i == 1:
            ax.seg(c, yr[1], c, 0, "muted", 1.3, dash=True)
            ax.dot(c, 0, "warn")
    return f


@figure("mvt-gap")
def _():
    f = Fig(680, 300, "Two panels with a gap at 0. Left: the two branches of minus 1 over x. Each branch rises, the left one from just above 0 up out of the picture, the right one from far below up towards 0. A dot at (−1, 1) lies higher than a dot at (1, −1). Right: a function that is 1 on the left of the gap and 3 on the right, with an open circle at each inner end.")
    ax = Axes(f, (32, 32, 290, 236), (-4, 4), (-4, 4), grid=(1, 1), ticks=(2, 2))
    for d in ((-4, -0.2), (0.2, 4)):
        ax.plot(lambda x: -1 / x if abs(x) >= 0.25 else None, "path", 3, domain=d, samples=900)
    ax.dot(-1, 1, "warn")
    ax.label(-1, 1, "(−1, 1)", "warn", 13, "end", dx=-4, dy=-14, bold=True)
    ax.dot(1, -1, "warn")
    ax.label(1, -1, "(1, −1)", "warn", 13, "start", dx=8, dy=14, bold=True)
    bx = Axes(f, (366, 32, 290, 236), (-4, 4), (-1, 5), grid=(1, 1), ticks=(2, 2))
    bx.seg(-4, 1, 0, 1, "path", 3.2)
    bx.seg(0, 3, 4, 3, "path", 3.2)
    bx.dot(0, 1, "path", hollow=True)
    bx.dot(0, 3, "path", hollow=True)
    bx.label(-2.2, 1, "slope 0", "done", 13, dy=-14, bold=True)
    bx.label(2.2, 3, "slope 0", "done", 13, dy=-14, bold=True)
    return f


@figure("mvt-diamond")
def _():
    f = Fig(680, 310, "Two panels. Left: from one dot two straight lines open to the right like a cone, one rising and one falling, and a wavy curve runs between them. Right: two dots with a rising and a falling line from each. The lines enclose a shape with four sides, a curve runs inside it from dot to dot, and the upper corner is marked as the highest hidden value.")
    k = 1.1
    ax = Axes(f, (32, 30, 290, 250), (0, 8), (0, 8), grid=(1, 1), ticks=(20, 20), xname="", yname="", tick_labels=False)
    p = (1, 4)
    ax.area([p, (4.6, 7.96), (4.6, 0.04)], "path")
    ax.seg(*p, 4.6, 7.96, "compare", 2.2, dash=True)
    ax.seg(*p, 4.6, 0.04, "compare", 2.2, dash=True)
    ax.plot(lambda x: 4 + 0.75 * math.sin(1.3 * (x - 1)), "path", 3, domain=(1, 4.6))
    ax.dot(*p, "ink")
    ax.label(3, 6.2, "up at *K*", "compare", 13, "end", dx=-12, dy=-6, bold=True)
    ax.label(3, 1.8, "down at *K*", "compare", 13, "end", dx=-12, dy=10, bold=True)
    bx = Axes(f, (366, 30, 290, 250), (0, 8), (0, 8), grid=(1, 1), ticks=(20, 20), xname="", yname="", tick_labels=False)
    a, fa, b, fb = 1, 3.4, 7, 4.6
    h = b - a
    s = h / 2 + (fb - fa) / (2 * k)
    top = (a + s, (fa + fb) / 2 + k * h / 2)
    low = (b - s, (fa + fb) / 2 - k * h / 2)
    bx.area([(a, fa), top, (b, fb), low], "path")
    for q in (top, low):
        bx.seg(a, fa, *q, "compare", 2.2, dash=True)
        bx.seg(b, fb, *q, "compare", 2.2, dash=True)
    g = _hermite914(((a, fa, 0.9), (2.7, 4.7, 0), (4.8, 3.2, 0), (b, fb, 0.8)))
    bx.plot(g, "path", 3)
    bx.dot(a, fa, "ink")
    bx.dot(b, fb, "ink")
    bx.dot(*top, "warn")
    bx.label(*top, "the highest hidden value", "warn", 13, dy=-15, dx=-16, bold=True)
    return f


@figure("mvt-ladder")
def _():
    f = Fig(600, 340, "The sine from 0 to 4 as a thick curve, with three others. The straight line x lies above it. The curve x minus x cubed over 6 lies below it and leaves it at about 1.5. The curve with the next term lies above it and leaves it at about 2.5.")
    ax = Axes(f, (40, 30, 520, 276), (0, 4), (-1.5, 2.5), grid=(0.5, 0.5), ticks=(1, 1))
    clip = lambda g: (lambda x: g(x) if -1.5 <= g(x) <= 2.5 else None)  # noqa: E731
    ax.plot(clip(lambda x: x), "compare", 2.4)
    ax.plot(clip(lambda x: x - x**3 / 6), "done", 2.4)
    ax.plot(clip(lambda x: x - x**3 / 6 + x**5 / 120), "warn", 2.4)
    ax.plot(math.sin, "path", 3.6)
    ax.label(2.2, 2.2, "*x*", "compare", 15, "end", dx=-14, bold=True)
    ax.label(2.93, -1.2, "two terms", "done", 13, "end", dx=-14, bold=True)
    ax.label(3.72, 1.55, "three terms", "warn", 13, "end", dx=-20, bold=True)
    ax.label(3.5, -0.35, "sin *x*", "path", 14, "end", dx=-14, dy=10, bold=True)
    return f


@figure("mvt-key")
def _():
    f = Fig(680, 344, "Two panels. Left: a falling curve crosses the rising diagonal at the fixed point p. Two dashed lines through p with the slopes k and minus k form a double cone, and the curve lies inside it. A path of level and upright pieces starts at a value to the right and winds in towards p. Right: the gap after 0 to 20 rounds of the cosine key on a logarithmic scale, dots that fall along a straight line, and a dashed line above them that falls more slowly.")
    ax = Axes(f, (32, 34, 290, 262), (0, 8), (0, 8), grid=(1, 1), ticks=(20, 20), xname="", yname="", tick_labels=False)
    p, k = 4, 0.8
    g = lambda x: p - 2.1 * math.tanh((x - p) / 3.1) - 0.05 * (x - p)  # noqa: E731
    ax.area([(p, p), (8, p + 4 * k), (8, p - 4 * k)], "done")
    ax.area([(p, p), (0, p + 4 * k), (0, p - 4 * k)], "done")
    for q in (k, -k):
        ax.seg(0, p - 4 * q, 8, p + 4 * q, "done", 1.8, dash=True)
    ax.seg(0, 0, 8, 8, "ink", 1.6)
    ax.plot(g, "path", 3.2)
    x = 7.6
    y = 0
    for _i in range(6):
        ax.seg(x, y, x, g(x), "warn", 1.8)
        ax.seg(x, g(x), g(x), g(x), "warn", 1.8)
        y = x = g(x)
    ax.dot(p, p, "ink")
    ax.seg(p, 0, p, p, "muted", 1.3, dash=True)
    ax.label(p, 0, "*p*", "ink", 15, dy=16, bold=True)
    ax.label(7.6, 0, "start", "warn", 13, dy=15, bold=True)
    ax.label(1.0, g(1.0), "*g*", "path", 15, dy=-14, bold=True)
    bx = _panel(f, (410, 34, 246, 262), (0, 20), (-4.4, 0), (2, 1), (0, 5, 10, 15, 20), (0, -1, -2, -3, -4), lambda v: {0: "1", -1: "0.1", -2: "0.01", -3: "0.001", -4: "0.0001"}[round(v)])
    bx.label(20, -4.4, "rounds", "ink", 13, "end", dy=33)
    fix, v = 0.7390851332151607, 1.0
    for i in range(21):
        bx.dot(i, math.log10(abs(v - fix)), "path")
        v = math.cos(v)
    bx.plot(lambda t: math.log10((1 - fix) * math.sin(1) ** t), "warn", 2.6, dash=True)
    bx.label(13, -0.95, "guarantee", "warn", 13, bold=True)
    bx.label(6.5, -2.9, "true gap", "path", 13, bold=True)
    return f


@figure("mvt-tilt")
def _():
    f = Fig(680, 310, "Two panels. Left: a curve above the straight line through its two ends, with upright bars from the line to the curve. The longest bar is drawn thicker, at the place c, and there a dashed line touches the curve parallel to the straight line. Right: the same bars standing on a level axis. Their tops form a hill that is level at c.")
    g = lambda x: 1.2 + 0.42 * x + 2.5 * math.sin(math.pi * (x - 1) / 6) ** 1.0 * (1 + 0.09 * (x - 4))  # noqa: E731
    a, b = 1, 7
    m = (g(b) - g(a)) / (b - a)
    line = lambda x: g(a) + m * (x - a)  # noqa: E731
    c = _parallel914(g, a, b, m)[0]
    ax = Axes(f, (32, 30, 290, 244), (0, 8), (0, 7), grid=(1, 1), ticks=(20, 20), xname="", yname="", tick_labels=False)
    bx = Axes(f, (366, 30, 290, 244), (0, 8), (0, 7), grid=(1, 1), ticks=(20, 20), xname="", yname="", tick_labels=False)
    for i in range(1, 12):
        x = a + i * 0.5
        ax.seg(x, line(x), x, g(x), "muted", 1.6)
        bx.seg(x, 0, x, g(x) - line(x), "muted", 1.6)
    ax.seg(c, line(c), c, g(c), "warn", 3.4)
    bx.seg(c, 0, c, g(c) - line(c), "warn", 3.4)
    ax.seg(a, g(a), b, g(b), "ink", 1.8)
    ax.seg(c - 2, g(c) - 2 * m, c + 2, g(c) + 2 * m, "warn", 1.8, dash=True)
    bx.seg(c - 2, g(c) - line(c), c + 2, g(c) - line(c), "warn", 1.8, dash=True)
    ax.plot(g, "path", 3.2, domain=(a, b))
    bx.plot(lambda x: g(x) - line(x), "path", 3.2, domain=(a, b))
    for z in (ax, bx):
        z.label(c, 0, "*c*", "warn", 15, dy=16, bold=True)
        z.label(a, 0, "*a*", "ink", 15, dy=16)
        z.label(b, 0, "*b*", "ink", 15, dy=16)
    ax.label(1.2, 6.2, "the curve and the line", "ink", 13, "start", bold=True)
    bx.label(1.2, 6.2, "the height above the line", "ink", 13, "start", bold=True)
    return f


@figure("mvt-table")
def _():
    f = Fig(680, 300, "Two panels with the falling curve of e to the minus x from 0 to 3.2. Left: a staircase of level pieces, each centred on an entry of the table, crosses the curve again and again, and the space between the two is shaded. Right: straight lines from entry to entry lie close above the curve and only a thin sliver is left.")
    g = lambda x: math.exp(-x)  # noqa: E731
    h = 0.8
    boxes = [Axes(f, (44 + i * 338, 30, 284, 230), (0, 3.2), (0, 1), grid=(0.4, 0.2), ticks=(0.8, 0.2), xname="", yname="") for i in (0, 1)]
    ax, bx = boxes
    for i in range(5):
        lo, hi = max(0, (i - 0.5) * h), min(3.2, (i + 0.5) * h)
        pts = [(lo + (hi - lo) * j / 20, g(lo + (hi - lo) * j / 20)) for j in range(21)]
        ax.area([(lo, g(i * h)), *pts, (hi, g(i * h))], "warn")
        ax.seg(lo, g(i * h), hi, g(i * h), "warn", 2.6)
        if i < 4:
            a, b = i * h, (i + 1) * h
            pts = [(a + h * j / 20, g(a + h * j / 20)) for j in range(21)]
            bx.area([*pts, (b, g(b))], "warn")
            bx.seg(a, g(a), b, g(b), "warn", 2.6)
    for z in boxes:
        z.plot(g, "path", 2.6)
        for i in range(5):
            z.dot(i * h, g(i * h), "ink")
    ax.label(1.3, 0.86, "nearest entry", "warn", 13, "start", bold=True)
    bx.label(1.3, 0.86, "straight lines", "warn", 13, "start", bold=True)
    return f


@figure("mvt-pipe")
def _():
    f = Fig(600, 330, "The size of the gap over the rounds 0 to 4, on a logarithmic scale from 0.0001 to 100. One line of dots starts at 2.25 and falls by about a factor of eleven in each round. The other starts at 0.0036 and rises by about the same factor, and at the third round it lies above the first line.")
    ax = _panel(f, (70, 34, 480, 246), (0, 4), (-4, 2), (1, 1), (0, 1, 2, 3, 4), (-4, -3, -2, -1, 0, 1, 2), lambda v: {-4: "0.0001", -3: "0.001", -2: "0.01", -1: "0.1", 0: "1", 1: "10", 2: "100"}[round(v)])
    ax.label(4, -4, "rounds", "ink", 13, "end", dy=33)
    ax.label(0, 2, "gap to the solution", "ink", 13, "start", dx=8, dy=-14)
    ka, kb = 5.41e-5, 2.51e-5
    g = lambda u: -2 * math.log10(ka + kb * u)  # noqa: E731
    back = lambda u: (10 ** (-u / 2) - ka) / kb  # noqa: E731
    fix = 7.0
    for _i in range(60):
        fix = g(fix)
    for step, u, colour, name, at in ((g, 5.0, "done", "ours, from 5", (1.75, -3.2)), (back, 7.25, "warn", "his, from 7.25", (2.05, 0.75))):
        last = None
        for i in range(5):
            q = (i, math.log10(abs(u - fix)))
            if last:
                ax.seg(*last, *q, colour, 1.8)
            ax.dot(*q, colour)
            last, u = q, step(u)
        ax.label(*at, name, colour, 14, "start" if colour == "done" else "end", bold=True)
    return f


@figure("mvt-boat")
def _():
    f = Fig(680, 330, "Left: a circle with a radius of 60 metres. Two dots on it are 20 seconds apart, joined by a dashed straight line of 103.9 metres, which is shorter than the arc between them. Right: two waves over the 60 seconds of a lap, the rates to the east and to the north. The first is zero at 0, 30 and 60 seconds and the second at 15 and 45 seconds.")
    cx, cy, r = 160, 168, 112
    f.circle(cx, cy, r, "path", None, 3)
    a0, a1 = math.radians(20), math.radians(140)
    p, q = [(cx + r * math.cos(a), cy - r * math.sin(a)) for a in (a0, a1)]
    f.line(*p, *q, "warn", 2.4, dash=True)
    f.line(cx, cy, cx + r * math.cos(-0.9), cy - r * math.sin(-0.9), "muted", 1.4)
    f.text(cx + 48, cy + 34, "60 m", "ink", 13, "end")
    f.dot(*p, "ink", 5)
    f.dot(*q, "ink", 5)
    f.text((p[0] + q[0]) / 2 - 2, (p[1] + q[1]) / 2 + 22, "103.9 m", "warn", 14, bold=True)
    f.text(p[0] + 12, p[1] - 6, "first report", "ink", 12, "start")
    f.text(q[0] + 4, q[1] - 14, "20 s later", "ink", 12, "end")
    f.dot(cx, cy, "muted", 3)
    ax = _panel(f, (376, 40, 280, 244), (0, 60), (-8, 8), (5, 2), (0, 15, 30, 45, 60), (-8, -4, 0, 4, 8))
    ax.label(0, 8, "metres a second", "ink", 13, "start", dx=8, dy=-14)
    ax.label(60, -8, "seconds", "ink", 13, "end", dy=33)
    v, w = 2 * math.pi, 2 * math.pi / 60
    ax.plot(lambda t: -v * math.sin(w * t), "compare", 2.8)
    ax.plot(lambda t: v * math.cos(w * t), "done", 2.8)
    for t in (0, 30, 60):
        ax.dot(t, 0, "compare")
    for t in (15, 45):
        ax.dot(t, 0, "done")
    ax.label(8, -6.3, "east", "compare", 14, "start", dx=26, dy=12, bold=True)
    ax.label(30, -6.3, "north", "done", 14, dy=12, dx=10, bold=True)
    return f


@figure("mvt-kiln")
def _():
    f = Fig(600, 330, "The temperature over ten minutes. From the reading 812 a line rises steeply by 6 degrees a minute to a corner of 838.4 degrees after 4.4 minutes and from there falls by 4 degrees a minute to the reading 816. Below, a line falls to 789.6 degrees after 5.6 minutes and rises again. The four lines enclose a shaded shape. A dashed level line at 830 marks where the glaze is spoiled.")
    ax = _panel(f, (56, 34, 500, 250), (0, 10), (785, 845), (1, 5), (0, 2, 4, 6, 8, 10), (790, 800, 810, 820, 830, 840))
    ax.label(0, 845, "degrees", "ink", 13, "start", dx=8, dy=-12)
    ax.label(10, 785, "minutes", "ink", 13, "end", dy=33)
    top, low = (4.4, 838.4), (5.6, 789.6)
    ax.area([(0, 812), top, (10, 816), low], "path")
    ax.seg(0, 830, 10, 830, "warn", 1.8, dash=True)
    ax.label(9.9, 830, "glaze spoiled above", "warn", 13, "end", dy=-11, bold=True)
    for z in (top, low):
        ax.seg(0, 812, *z, "path", 2.6)
        ax.seg(*z, 10, 816, "path", 2.6)
        ax.dot(*z, "compare")
    ax.label(*top, "838.4", "compare", 14, dy=-14, bold=True)
    ax.label(*low, "789.6", "compare", 14, dy=-16, bold=True)
    ax.dot(0, 812, "ink")
    ax.dot(10, 816, "ink")
    ax.label(0, 812, "812", "ink", 14, "start", dx=40, dy=0, bold=True)
    ax.label(10, 816, "816", "ink", 14, "end", dx=-44, dy=0, bold=True)
    return f


@figure("mvt-search")
def _():
    f = Fig(600, 340, "The five tests at 60 to 100 degrees with the uptakes 52, 57, 63, 60 and 54, joined by four shaded diamonds. The upper corners are at 58.5, 64, 65.5 and 61. A dashed level line at 63 marks the best test. Only the second and the third diamond reach above it.")
    ax = _panel(f, (52, 34, 500, 256), (60, 100), (48, 68), (5, 2), (60, 70, 80, 90, 100), (48, 52, 56, 60, 64, 68))
    ax.label(60, 68, "dye taken up, per cent", "ink", 13, "start", dx=8, dy=-14)
    ax.label(100, 48, "°C", "ink", 13, "end", dy=33)
    pts = ((60, 52), (70, 57), (80, 63), (90, 60), (100, 54))
    k = 0.8
    ax.seg(60, 63, 100, 63, "ink", 1.5, dash=True)
    for (a, fa), (b, fb) in zip(pts, pts[1:]):
        h = b - a
        s = h / 2 + (fb - fa) / (2 * k)
        hi, lo = (fa + fb) / 2 + k * h / 2, (fa + fb) / 2 - k * h / 2
        colour = "warn" if hi > 63 else "path"
        ax.area([(a, fa), (a + s, hi), (b, fb), (b - s, lo)], colour)
        for z in ((a + s, hi), (b - s, lo)):
            ax.seg(a, fa, *z, colour, 1.8)
            ax.seg(b, fb, *z, colour, 1.8)
        ax.dot(a + s, hi, colour)
        ax.label(a + s, hi, show(hi), colour, 14, dy=-14, bold=True)
    for p in pts:
        ax.dot(*p, "ink")
    return f


@figure("mvt-critic")
def _():
    f = Fig(600, 320, "Three curves over the numbers from 0 to 6. All three fall with the slope minus 1 from 0 to 2 and rise with the slope 1 at the end from 3 to 6. Between 2 and 3 the first makes a sharp valley at 2.5, the second is level and the third keeps on falling before it turns at 3. Filled dots mark the real samples 0 and 6 on the axis and hollow dots the made samples 2 and 3.")
    ax = Axes(f, (44, 30, 510, 250), (0, 6), (-3.5, 1.5), grid=(0.5, 0.5), ticks=(1, 1), xname="", yname="")
    ax.seg(0, 0, 2, -2, "path", 3.4)
    for knots, colour in (
        (((2, -2), (2.5, -2.5), (3, -2), (6, 1)), "path"),
        (((2, -2), (3, -2)), "done"),
        (((2, -2), (3, -3), (6, 0)), "compare"),
    ):
        for p, q in zip(knots, knots[1:]):
            ax.seg(*p, *q, colour, 3.2 if colour == "path" else 2.8)
    for x in (0, 6):
        ax.dot(x, 0, "ink")
    for x in (2, 3):
        ax.dot(x, 0, "ink", hollow=True)
    ax.label(1.05, -1, "slope −1", "path", 13, "start", dx=10, dy=-4, bold=True)
    ax.label(4.3, -0.7, "slope 1", "path", 13, "end", dx=-10, dy=-8, bold=True)
    ax.label(2.5, -2, "level", "done", 13, dy=-14, bold=True)
    ax.label(2.5, 0.6, "nothing is forced here", "ink", 13, bold=True)
    ax.seg(2.5, 0.4, 2.5, -1.45, "muted", 1.4, arrow=True)
    return f


# -- 9.15 L'Hopital's rule --------------------------------------------


def _ten915(k):
    """10 to the power k, as people write it."""
    return "10" + str(int(k)).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))


def _panel915(f, box, xr, yr, grid, xs, ys, fx=show, fy=show):
    """Like _panel, with a way to write the numbers for each edge."""
    ax = Axes(f, box, xr, yr, grid=grid, ticks=grid, xname="", yname="", tick_labels=False)
    _edge_labels(ax, xs, (), fx)
    _edge_labels(ax, (), ys, fy)
    return ax


def _gate915(v):
    """The opening rate of the nerve's gate."""
    u = (10 - v) / 10
    return 0.1 if abs(u) < 1e-9 else 0.1 * u / math.expm1(u)


@figure("lh-nerve")
def _():
    f = Fig(680, 330, "Two panels. Left: a gently rising curve from 0.058 at 0 millivolts to 0.158 at 20, with an open circle at 10 millivolts and 0.1. Right: the value of the formula on a computer against the distance from 10 on a logarithmic scale, from 1 down to a hundred-millionth of a millionth. The dots go to 0.1 and stay there, and the last ones on the left jump down to 0.096 and to 0.08.")
    ax = _panel(f, (50, 40, 280, 246), (0, 20), (0, 0.2), (2.5, 0.025), (0, 5, 10, 15, 20), (0, 0.05, 0.1, 0.15, 0.2))
    ax.label(0, 0.2, "rate", "ink", 13, "start", dy=-14)
    ax.label(20, 0, "millivolts", "ink", 13, "end", dy=33)
    ax.plot(_gate915, "path", 3)
    for v in (0, 5, 15, 20):
        ax.dot(v, _gate915(v), "path")
    ax.dot(10, 0.1, "warn", hollow=True)
    ax.label(10, 0.1, "error", "warn", 13, "start", dx=8, dy=17, bold=True)
    bx = _panel915(f, (400, 40, 256, 246), (-15.5, 0.5), (0.07, 0.11), (0.5, 0.005), (-15, -10, -5, 0), (0.07, 0.08, 0.09, 0.1, 0.11), _ten915)
    bx.label(-15.5, 0.11, "the computer says", "ink", 13, "start", dy=-14)
    bx.label(0.5, 0.07, "distance from 10", "ink", 13, "end", dy=33)
    bx.seg(-15.5, 0.1, 0.5, 0.1, "muted", 1.4, dash=True)
    for k in range(0, -16, -1):
        u = (10 - (10 - 10.0**k)) / 10
        bottom = math.exp(u) - 1
        if bottom:
            y = 0.1 * u / bottom
            bx.dot(k, y, "warn" if abs(y - 0.1) > 0.0008 and k < -9 else "path")
    return f


@figure("lh-lens")
def _():
    f = Fig(700, 280, "Three square windows around the origin with the curves sine of 2x and e to the x minus 1. In the first window, 2 wide to each side, both are curved. In the second, ten times enlarged, they are nearly straight. In the third, a hundred times enlarged, they are two straight lines through the origin, one twice as steep as the other.")
    for i, (r, name) in enumerate(((2, "as it is"), (0.2, "10 times larger"), (0.02, "100 times larger"))):
        ax = Axes(f, (20 + i * 232, 44, 200, 200), (-r, r), (-r, r), grid=(r / 4, r / 4), ticks=(20, 20), xname="", yname="", tick_labels=False)
        clip = lambda g, r=r: (lambda x: g(x) if abs(g(x)) <= r else None)  # noqa: E731
        ax.plot(clip(lambda x: math.sin(2 * x)), "path", 3)
        ax.plot(clip(lambda x: math.exp(x) - 1), "compare", 3)
        f.text(120 + i * 232, 28, name, "ink", 13, bold=True)
        if i:
            x = 0.4 * r
            ax.seg(x, 0, x, math.sin(2 * x), "path", 1.4, dash=True)
            ax.dot(x, math.sin(2 * x), "path")
            ax.dot(x, math.exp(x) - 1, "compare")
        else:
            ax.label(-1.92, 1.0, "sin 2*x*", "path", 13, "start", dy=-6, bold=True)
            ax.label(0.96, 1.62, "*eˣ* − 1", "compare", 13, "end", dx=-10, bold=True)
        f.text(120 + i * 232, 262, f"from {show(-r)} to {show(r)}", "muted", 12)
    return f


@figure("lh-rounds")
def _():
    f = Fig(680, 330, "Two panels. Left: three curves from 0 to 2 that are all 0 at 0: sine x, which leaves at once, 1 minus cosine x, which leaves more slowly, and x minus sine x, which stays flat for the longest time. Right: the same three on two logarithmic scales, three straight lines with the slopes 1, 2 and 3.")
    trio = ((math.sin, "path", "sin *x*"), (lambda x: 2 * math.sin(x / 2) ** 2, "compare", "1 − cos *x*"), (lambda x: x - math.sin(x) if x > 0.02 else x**3 / 6, "warn", "*x* − sin *x*"))
    ax = _panel(f, (46, 34, 280, 250), (0, 2), (0, 1.5), (0.25, 0.25), (0, 0.5, 1, 1.5, 2), (0, 0.5, 1, 1.5))
    for g, colour, _name in trio:
        ax.plot(g, colour, 3)
    ax.label(0.62, 0.62, "sin *x*", "path", 14, "end", dx=-10, dy=-6, bold=True)
    ax.label(1.78, 1.28, "1 − cos *x*", "compare", 14, "end", dx=-10, bold=True)
    ax.label(1.4, 0.4, "*x* − sin *x*", "warn", 14, "start", dx=6, dy=20, bold=True)
    bx = _panel915(f, (398, 34, 258, 250), (-2, 0), (-7, 0), (0.5, 1), (-2, -1, 0), (-6, -4, -2, 0), _ten915, _ten915)
    for (g, colour, _name), slope, y in zip(trio, (1, 2, 3), ((-1.75, -1.1), (-1.85, -2.9), (-1.05, -5.6))):
        bx.plot(lambda t, g=g: math.log10(g(10**t)), colour, 3)
        bx.label(*y, f"slope {slope}", colour, 13, "start", bold=True)
    return f


@figure("lh-lead")
def _():
    f = Fig(680, 320, "Two panels over the time from 0 to 10 minutes. Left: the distance of the lorry, a line that starts at 2 kilometres and rises to 17, and the distance of the bus, a line from 0 to 10. Right: the quotient of the two, a curve that comes down from far above, 3.5 at one minute, and approaches a dashed line at 1.5.")
    ax = _panel(f, (50, 40, 270, 236), (0, 10), (0, 20), (1, 2.5), (0, 2, 4, 6, 8, 10), (0, 5, 10, 15, 20))
    ax.label(0, 20, "kilometres", "ink", 13, "start", dy=-14)
    ax.label(10, 0, "minutes", "ink", 13, "end", dy=33)
    ax.seg(0, 2, 10, 17, "path", 3)
    ax.seg(0, 0, 10, 10, "compare", 3)
    ax.label(5.4, 10.1, "lorry", "path", 14, "end", dx=-10, dy=-8, bold=True)
    ax.label(6.4, 6.4, "bus", "compare", 14, "start", dx=8, dy=12, bold=True)
    bx = _panel(f, (386, 40, 270, 236), (0, 10), (0, 5), (1, 0.5), (0, 2, 4, 6, 8, 10), (0, 1, 2, 3, 4, 5))
    bx.label(0, 5, "quotient of the distances", "ink", 13, "start", dy=-14)
    bx.label(10, 0, "minutes", "ink", 13, "end", dy=33)
    bx.plot(lambda t: 1.5 + 2 / t if t and 1.5 + 2 / t <= 5 else None, "path", 3, domain=(0, 10), samples=900)
    bx.seg(0, 1.5, 10, 1.5, "warn", 2, dash=True)
    bx.label(5.6, 1.5, "quotient of the speeds, 1.5", "warn", 13, dy=17, bold=True)
    bx.dot(1, 3.5, "path")
    return f


@figure("lh-forms")
def _():
    f = Fig(700, 396, "A map. On the left the forms: a product 0 times infinity, a difference infinity minus infinity, and the three powers 1 to infinity, 0 to the 0 and infinity to the 0. Arrows with instructions lead to the right to a box with the two quotients 0 over 0 and infinity over infinity. The powers go first to the product by taking the logarithm. From the quotient box an arrow leads down to: compare the rates. A last arrow leads back to the powers: e to the limit.")
    def box(x, y, w, h, lines, colour, size=16):
        f.rect(x, y, w, h, colour, fill=None, width=2)
        for i, t in enumerate(lines):
            f.text(x + w / 2, y + h / 2 + (i - (len(lines) - 1) / 2) * 22, t, colour if i == 0 else "ink", size if i == 0 else 13, bold=i == 0)
    box(20, 26, 150, 60, ("∞ − ∞",), "compare")
    box(20, 156, 150, 60, ("0 · ∞",), "path")
    f.rect(20, 296, 150, 74, "done", fill=None, width=2)
    for x, base, top in ((44, "1", "∞"), (88, "0", "0"), (128, "∞", "0")):
        f.text(x, 335, base, "done", 17, bold=True)
        f.text(x + (13 if base == "∞" else 11), 326, top, "done", 12, bold=True)
    box(470, 126, 200, 120, ("0 ⁄ 0   or   ∞ ⁄ ∞", "both parts differentiated", "form checked each time"), "warn")
    f.line(170, 56, 466, 146, "compare", 2.2, arrow=True)
    f.text(330, 74, "one fraction", "compare", 14, "start", bold=True)
    f.line(170, 186, 466, 186, "path", 2.2, arrow=True)
    f.text(318, 170, "one factor below the line", "path", 14, bold=True)
    f.line(95, 296, 95, 220, "done", 2.2, arrow=True)
    f.text(106, 258, "take the logarithm", "done", 14, "start", bold=True)
    f.line(570, 246, 570, 333, "warn", 2.2)
    f.line(570, 333, 174, 333, "warn", 2.2, arrow=True)
    f.text(372, 318, "only for powers: back with *e* to the limit", "warn", 14, bold=True)
    return f


@figure("lh-powers")
def _():
    f = Fig(680, 320, "Two panels. Left, x from 0 to 1.5: the curve x to the power x comes from an open circle at height 1, dips to 0.69 and rises, and the curve x times ln x comes from an open circle at 0, dips to minus 0.37 and rises. Right, x from 0 to 20: the curve x to the power 1 over x rises steeply from 0, has its top 1.44 at 2.72 and comes down slowly towards a dashed line at 1.")
    ax = _panel(f, (46, 34, 280, 246), (0, 1.5), (-0.5, 2), (0.25, 0.25), (0, 0.5, 1, 1.5), (-0.5, 0, 0.5, 1, 1.5, 2))
    ax.plot(lambda x: x**x if x > 0 else None, "path", 3)
    ax.plot(lambda x: x * math.log(x) if x > 0 else None, "compare", 3)
    ax.dot(0, 1, "path", hollow=True)
    ax.dot(0, 0, "compare", hollow=True)
    ax.label(1.18, 1.22, "*xˣ*", "path", 16, "end", dx=-8, dy=-10, bold=True)
    ax.label(0.8, -0.2, "*x* ln *x*", "compare", 14, "start", dx=6, dy=16, bold=True)
    bx = _panel(f, (392, 34, 264, 246), (0, 20), (0, 1.75), (2.5, 0.25), (0, 5, 10, 15, 20), (0, 0.5, 1, 1.5))
    bx.plot(lambda x: x ** (1 / x) if x > 0.05 else 0, "path", 3, samples=900)
    bx.seg(0, 1, 20, 1, "warn", 2, dash=True)
    e = math.e
    bx.dot(e, e ** (1 / e), "done")
    bx.label(e, e ** (1 / e), "top at *e*", "done", 13, "start", dx=6, dy=-13, bold=True)
    bx.label(12, 1, "1", "warn", 14, dy=17, bold=True)
    bx.label(16.6, 1.3, "*x* to the power 1/*x*", "path", 13, "end", dx=14, dy=-4, bold=True)
    return f


@figure("lh-meter")
def _():
    f = Fig(640, 320, "Kilowatt hours a day over the time from 0 to 10 days. The power is a wave between 0 and 24 with one hill a day. The average since the start swings a little in the first days and settles on 12.")
    ax = _panel(f, (50, 40, 560, 236), (0, 10), (0, 30), (1, 5), tuple(range(0, 11, 2)), (0, 10, 20, 30))
    ax.label(0, 30, "kilowatt hours a day", "ink", 13, "start", dy=-14)
    ax.label(10, 0, "days", "ink", 13, "end", dy=33)
    ax.plot(lambda t: 12 + 12 * math.sin(2 * math.pi * t), "muted", 1.8, samples=1200)
    ax.plot(lambda t: 12 + 6 / math.pi * (1 - math.cos(2 * math.pi * t)) / t if t > 0 else 12, "path", 3.4, samples=1200)
    ax.seg(0, 12, 10, 12, "warn", 1.6, dash=True)
    ax.label(0.42, 24, "the power now", "muted", 13, "start", dy=-14, bold=True)
    ax.label(3.0, 24, "the average since the start", "path", 13, "start", dx=30, dy=-14, bold=True)
    return f


@figure("lh-zone")
def _():
    f = Fig(640, 340, "The relative error against the distance u from the hole, both on logarithmic scales, u from a hundred-millionth of a millionth to 1. The error of the formula is a line that falls to the right from about 1 to about ten to the minus 16. The error of the straight line rises to the right, twice as steeply. They cross at u of about ten to the minus 5, at an error of about ten to the minus 11.")
    ax = _panel915(f, (64, 40, 546, 256), (-16, 0), (-18, 0), (1, 1), (-16, -12, -8, -4, 0), (-16, -12, -8, -4, 0), _ten915, _ten915)
    ax.label(-16, 0, "relative error", "ink", 13, "start", dy=-14)
    ax.label(0, -18, "distance *u*", "ink", 13, "end", dy=33)
    ax.area([(-16, -18), (-16, 0), (-4.97, 0), (-4.97, -18)], "done")
    ax.seg(-16, 0, 0, -16, "path", 3)
    ax.seg(-8.46, -18, 0, math.log10(1 / 12), "compare", 3)
    ax.dot(-4.97, -11.03, "warn")
    ax.label(-4.97, -11.03, "change over here", "warn", 13, "start", dx=14, bold=True)
    ax.label(-10.4, -5.6, "the formula", "path", 14, "start", dx=16, dy=-8, bold=True)
    ax.label(-3.3, -9.3, "the straight line", "compare", 14, "start", bold=True)
    ax.label(-13.6, -15.4, "use the straight line", "done", 13, "start", bold=True)
    return f


@figure("lh-path")
def _():
    f = Fig(600, 350, "A curved path in the plane from a start to an end, with g to the right and f upwards. A straight line joins the two ends. A dashed line parallel to it touches the path at one point, marked with the time c. An arrow at this point shows the direction of travel, split into a step f′ upwards and a step g′ to the right.")
    ax = Axes(f, (44, 26, 520, 280), (0, 10), (0, 7), grid=(1, 1), ticks=(20, 20), xname="*g*", yname="*f*", tick_labels=False)
    when = lambda x: (math.sqrt(0.3025 + 1.8 * (x - 1) / 7.6) - 0.55) / 0.9  # noqa: E731
    path = lambda x: 1 + 5.2 * (1 - (1 - min(when(x), 1)) ** 2.3) - 0.9 * when(x) ** 2  # noqa: E731
    ax.plot(path, "path", 3.2, domain=(1, 8.6))
    a, b = (1, path(1)), (8.6, path(8.6))
    m = (b[1] - a[1]) / (b[0] - a[0])
    cx = max((1 + 7.6 * i / 2000 for i in range(2001)), key=lambda x: path(x) - m * x)
    cy = path(cx)
    ax.seg(*a, *b, "ink", 2.2)
    ax.seg(cx - 2.6, cy - 2.6 * m, cx + 3.9, cy + 3.9 * m, "warn", 2, dash=True)
    ax.seg(cx, cy, cx, cy + 3 * m, "compare", 2.4, arrow=True)
    ax.seg(cx, cy + 3 * m, cx + 3, cy + 3 * m, "compare", 2.4, arrow=True)
    ax.label(cx + 1.5, cy + 3 * m, "*g*′(*c*)", "compare", 14, dy=-15, bold=True)
    ax.label(cx, cy + 1.5 * m, "*f*′(*c*)", "compare", 14, "end", dx=-8, bold=True)
    ax.dot(cx, cy, "warn")
    ax.label(cx, cy, "time *c*", "warn", 14, "start", dx=8, dy=20, bold=True)
    ax.dot(*a, "ink")
    ax.dot(*b, "ink")
    ax.label(*a, "time *a*", "ink", 14, "start", dx=2, dy=20, bold=True)
    ax.label(*b, "time *b*", "ink", 14, "start", dx=8, dy=16, bold=True)
    return f


@figure("lh-press")
def _():
    f = Fig(600, 330, "The work in kilojoules against the number n from 0.9 to 1.45. The curve rises from about 206 through an open circle at n = 1 and 230 up to 378 at 1.4. A dashed straight line touches it at the open circle and lies below it further right.")
    ax = _panel(f, (54, 40, 516, 246), (0.9, 1.45), (150, 400), (0.05, 25), (0.9, 1, 1.1, 1.2, 1.3, 1.4), (150, 200, 250, 300, 350, 400))
    ax.label(0.9, 400, "work in kilojoules", "ink", 13, "start", dy=-14)
    ax.label(1.45, 150, "*n*", "ink", 15, "end", dy=33)
    w = lambda n: 100 * math.log(10) if abs(n - 1) < 1e-6 else 100 / (n - 1) * (10 ** (n - 1) - 1)  # noqa: E731
    ax.seg(0.9, w(1) - 26.5, 1.45, w(1) + 265.1 * 0.45, "compare", 2, dash=True)
    ax.plot(w, "path", 3)
    ax.dot(1, w(1), "warn", hollow=True)
    ax.label(1, w(1), "the logarithm, 230.3", "warn", 13, "start", dx=8, dy=24, bold=True)
    ax.dot(1.4, w(1.4), "path")
    ax.label(1.4, w(1.4), "in a flash, 378", "path", 13, "end", dx=-10, dy=-8, bold=True)
    ax.label(1.35, w(1) + 265.1 * 0.35, "slope 265", "compare", 13, "start", dx=-10, dy=20, bold=True)
    return f


@figure("lh-wash")
def _():
    f = Fig(600, 320, "The share of drivers turned away against the load from 0 to 4. The curve is almost 0 up to a load of 0.4, passes an open circle at load 1 and 0.2, and rises towards 1.")
    ax = _panel(f, (54, 40, 516, 236), (0, 4), (0, 1), (0.5, 0.1), (0, 1, 2, 3, 4), (0, 0.2, 0.4, 0.6, 0.8, 1))
    ax.label(0, 1, "share turned away", "ink", 13, "start", dy=-14)
    ax.label(4, 0, "load", "ink", 13, "end", dy=33)
    ax.plot(lambda s: s**4 / (1 + s + s**2 + s**3 + s**4), "path", 3)
    ax.seg(0, 0.2, 1, 0.2, "muted", 1.3, dash=True)
    ax.seg(1, 0, 1, 0.2, "muted", 1.3, dash=True)
    ax.dot(1, 0.2, "warn", hollow=True)
    ax.label(1, 0.2, "one fifth", "warn", 13, "start", dx=12, dy=8, bold=True)
    return f


@figure("lh-pumps")
def _():
    f = Fig(640, 330, "The mean age of the failed pumps in years against the mean life of all pumps from 1 to 60 years. The curve rises steeply to about 2.1 at a life of 5 years and then runs almost level, just below a dashed line at 2.5. A level band between 2.26 and 2.54 covers the curve from a life of about 9 years on.")
    ax = _panel(f, (54, 40, 556, 246), (0, 60), (0, 3), (5, 0.25), (0, 10, 20, 30, 40, 50, 60), (0, 1, 2, 3))
    ax.label(0, 3, "mean age of the failed pumps in years", "ink", 13, "start", dy=-14)
    ax.label(60, 0, "mean life in years", "ink", 13, "end", dy=33)
    ax.area([(0, 2.26), (60, 2.26), (60, 2.54), (0, 2.54)], "warn")
    ax.seg(0, 2.5, 60, 2.5, "ink", 1.6, dash=True)
    ax.plot(lambda t: t - 5 / math.expm1(5 / t) if t > 0.05 else t, "path", 3, samples=900)
    for t, name, dx, dy in ((2.4, "what the manager believed: 2.4 years", 12, 6), (20.8, "2.4", 0, 20)):
        y = t - 5 / math.expm1(5 / t)
        ax.dot(t, y, "path")
        ax.label(t, y, name, "path", 13, "start" if dx else "middle", dx=dx, dy=dy, bold=True)
    ax.label(44, 2.26, "uncertain by chance", "warn", 13, dy=17, bold=True)
    return f


@figure("lh-bell")
def _():
    f = Fig(680, 330, "The distance of the bell from the middle over 120 seconds, two curves. Pulled in its own rhythm the bell swings further and further out, in a widening wedge up to 0.57 metres. Pulled every 3.1 seconds it swings out to 0.14 metres, comes back to rest after 93 seconds and starts again.")
    b, w0, w = 0.02, 2 * math.pi / 3, 2 * math.pi / 3.1
    for i, (g, colour, name) in enumerate((
        (lambda t: b * t * math.sin(w0 * t) / (2 * w0), "path", "pulls every 3.0 seconds"),
        (lambda t: b * (math.cos(w * t) - math.cos(w0 * t)) / (w0**2 - w**2), "compare", "pulls every 3.1 seconds"),
    )):
        ax = _panel(f, (50 + 342 * i, 40, 264, 246), (0, 120), (-0.6, 0.6), (10, 0.1), (0, 30, 60, 90, 120), (-0.6, -0.3, 0, 0.3, 0.6))
        ax.plot(g, colour, 1.8, samples=2400)
        ax.label(0, 0.6, name, colour, 13, "start", dy=-14, bold=True)
        ax.label(120, -0.6, "seconds", "ink", 13, "end", dy=33)
        edge = (lambda t: b * t / (2 * w0)) if i == 0 else (lambda t: 0.1437)
        for sign in (1, -1):
            ax.plot(lambda t, sign=sign: sign * edge(t), "warn", 1.6, dash=True)
    return f


@figure("lh-moths")
def _():
    f = Fig(620, 330, "The number of effective species against the dial q from 0 to 6. Garden A begins at 6, falls steeply, passes an open circle at q = 1 and 2.62 and ends near 1.4. Garden B begins at 3 and falls slowly, with an open circle at 2.95, to about 2.75. The curves cross just before q = 1.")
    ax = _panel(f, (50, 40, 540, 246), (0, 6), (0, 7), (0.5, 1), (0, 1, 2, 3, 4, 5, 6), (0, 2, 4, 6))
    ax.label(0, 7, "effective species", "ink", 13, "start", dy=-14)
    ax.label(6, 0, "dial *q*", "ink", 13, "end", dy=33)
    for shares, colour, name, at, dy in (([0.75] + [0.05] * 5, "path", "garden A", 4.2, 20), ([0.4, 0.35, 0.25], "compare", "garden B", 4.2, -14)):
        ent = math.exp(-sum(p * math.log(p) for p in shares))
        d = lambda q, s=shares, e=ent: e if abs(q - 1) < 1e-4 else sum(p**q for p in s) ** (1 / (1 - q))  # noqa: E731
        ax.plot(d, colour, 3)
        ax.dot(1, ent, colour, hollow=True)
        ax.label(at, d(at), name, colour, 14, dy=dy, bold=True)
    return f


@figure("lh-diamond")
def _():
    f = Fig(620, 320, "The heat in joules for one degree against the temperature from 0 to 3,000 kelvin. The curve is 0 up to about 150 kelvin, has the value 6.1 at 300, rises in an S and approaches a dashed line at 24.94 from below.")
    ax = _panel915(f, (50, 40, 540, 236), (0, 3000), (0, 30), (250, 5), (0, 500, 1000, 1500, 2000, 2500, 3000), (0, 10, 20, 30), _thousands)
    ax.label(0, 30, "joules for a degree", "ink", 13, "start", dy=-14)
    ax.label(3000, 0, "kelvin", "ink", 13, "end", dy=33)
    c = lambda t: 0 if t < 40 else 24.94 * (660 / t / math.sinh(660 / t)) ** 2  # noqa: E731
    ax.seg(0, 24.94, 3000, 24.94, "ink", 1.8, dash=True)
    ax.plot(c, "path", 3)
    ax.dot(300, c(300), "warn")
    ax.label(300, c(300), "at room temperature", "warn", 13, "start", dx=12, dy=6, bold=True)
    ax.label(700, 24.94, "the old rule", "ink", 13, dy=-13, bold=True)
    return f


@figure("lh-dial")
def _():
    f = Fig(640, 330, "The rate of the first share against alpha minus 1 on a logarithmic scale from one hundred-thousandth to 1. A smooth line runs at 0.203 and rises a little at the right end. The dots computed with seven digits lie on it down to about one thousandth. Closer to the hole they scatter wildly, up to the edge of the picture, from minus 2 to 2.")
    p1, p2 = 0.8, 0.2
    ent = -(p1 * math.log(p1) + p2 * math.log(p2))
    limit = p1 / 2 * (p1 * math.log(p1) ** 2 + p2 * math.log(p2) ** 2 - math.log(p1) ** 2)
    short = lambda x: struct.unpack("f", struct.pack("f", x))[0]  # noqa: E731

    def rate(d, r):
        a1 = r(r(1 + d) - 1)
        p = [r(p1), r(p2)]
        h = [r(-x * r(math.log(x))) for x in p]
        q = [r(x ** r(1 - a1)) for x in p]
        q1 = r(q[0] / r(sum(q)))
        return r(r(r(p[0] - q1) / r(a1 * a1)) + r(r(h[0] - r(q1 * r(sum(h)))) / a1))

    assert abs(limit - 0.20324) < 1e-4 and abs(ent - 0.500402) < 1e-6
    ax = _panel915(f, (54, 40, 556, 246), (-5, 0), (-2, 2), (0.5, 0.5), (-5, -4, -3, -2, -1, 0), (-2, -1, 0, 1, 2), _ten915)
    ax.label(-5, 2, "rate of the first share", "ink", 13, "start", dy=-14)
    ax.label(0, -2, "α − 1", "ink", 14, "end", dy=33)
    ax.plot(lambda t: rate(10**t, float), "path", 3)
    for i in range(0, 101):
        y = rate(10 ** (-5 + i / 20), short)
        if -2 < y < 2:
            ax.dot(-5 + i / 20, y, "warn")
    ax.label(-1, 0.2, "exact", "path", 14, dy=-16, bold=True)
    ax.label(-3.1, 1.2, "with seven digits", "warn", 14, "start", bold=True)
    return f


# -- 9.16 Newton's method ---------------------------------------------


def _tank916(t):
    """The tank's function for a quarter: zero at the right angle."""
    return t - math.sin(t) - math.pi / 2


def _path916(f, slope, x, rounds):
    """The guesses of the bare rule."""
    out = [x]
    for _ in range(rounds):
        x -= f(x) / slope(x)
        out.append(x)
    return out


def _walk916(ax, g, guesses, colour="compare", dots=True):
    """From each guess up or down to the curve, then along the tangent to the next guess."""
    for a, b in zip(guesses, guesses[1:]):
        ax.seg(a, 0, a, g(a), "muted", 1.4, dash=True)
        ax.seg(a, g(a), b, 0, colour, 2)
        if dots:
            ax.dot(a, g(a), "path")


@figure("nw-tank")
def _():
    f = Fig(680, 330, "Left: the round end of a tank, 1.60 metres high, with oil up to 0.477 metres. The surface line spans the angle θ at the centre, 2.31 radians. Right: the curve θ minus sine θ from 0 to 2π. It starts level at 0, climbs and ends at 6.28. A dashed line at the height 1.571 meets it at θ = 2.31.")
    cx, cy, r, t = 170, 166, 122, 2.30988
    pts = [(cx + r * math.sin(t * (0.5 - k / 60)), cy + r * math.cos(t * (0.5 - k / 60))) for k in range(61)]
    f.poly(pts, "done", "done", 1, closed=True)
    f.circle(cx, cy, r, "ink", width=2.5)
    a, b = pts[0], pts[-1]
    f.line(cx, cy, *a, "path", 2)
    f.line(cx, cy, *b, "path", 2)
    f.arc(cx, cy, 16, 270 - math.degrees(t) / 2, 270 + math.degrees(t) / 2, "path", 2)
    f.text(cx, cy + 36, "*θ*", "path", 17, bold=True)
    f.line(cx + r + 14, cy + r, cx + r + 14, a[1], "warn", 2, arrow=True)
    f.text(cx + r + 20, (cy + r + a[1]) / 2 + 5, "depth", "warn", 13, "start", bold=True)
    f.text(cx, cy - 60, "air", "muted", 14)
    f.text(cx, cy + r - 26, "oil, a quarter", "ink", 14, bold=True)
    ax = _panel(f, (396, 40, 262, 246), (0, 6.4), (0, 6.4), (1, 1), (0, 1, 2, 3, 4, 5, 6), (0, 1, 2, 3, 4, 5, 6))
    ax.label(0, 6.4, "*θ* − sin *θ*", "path", 14, "start", dy=-14, bold=True)
    ax.label(6.4, 0, "*θ*", "ink", 15, "end", dy=33)
    ax.plot(lambda x: x - math.sin(x), "path", 3, domain=(0, 2 * math.pi))
    ax.seg(0, math.pi / 2, t, math.pi / 2, "warn", 1.8, dash=True)
    ax.seg(t, math.pi / 2, t, 0, "warn", 1.8, dash=True)
    ax.label(0.1, math.pi / 2, "*π* ⁄ 2", "warn", 14, "start", dx=6, dy=-10, bold=True)
    ax.dot(t, math.pi / 2, "warn")
    return f


@figure("nw-tangent")
def _():
    f = Fig(620, 350, "The curve of the tank near its zero, for θ from 1.6 to 2.8. At the guess 2 the curve lies 0.48 below the axis. The tangent there climbs and crosses the axis at 2.339, a little to the right of the solution 2.310. The height 0.4801 and the step 0.3390 are marked.")
    ax = Axes(f, (48, 24, 548, 288), (1.6, 2.8), (-0.95, 0.75), grid=(0.1, 0.25), ticks=(20, 20), xname="", yname="", tick_labels=False)
    for v in (1.6, 1.8, 2.2, 2.6, 2.8):
        f.text(ax.X(v), 330, show(v), "muted", 11)
    for v in (-0.75, -0.5, -0.25, 0, 0.25, 0.5):
        f.text(40, ax.Y(v), show(v), "muted", 11, "end")
    ax.seg(1.6, 0, 2.8, 0, "ink", 1.8)
    g, m = _tank916(2), 1 - math.cos(2)
    ax.seg(1.7, g - 0.3 * m, 2.74, g + 0.74 * m, "compare", 2.4)
    ax.plot(_tank916, "path", 3.2)
    ax.seg(2, 0, 2, g, "warn", 2.4, arrow=False)
    ax.seg(2, 0.02, 2 - g / m, 0.02, "done", 3, arrow=True)
    ax.label(2, g / 2, "height 0.4801", "warn", 14, "end", dx=-9, bold=True)
    ax.label(2.17, 0, "step 0.3390", "done", 14, dy=-16, bold=True)
    ax.label(2.5, g + 0.5 * m, "tangent, slope 1.4161", "compare", 14, "start", dx=-4, dy=20, bold=True)
    ax.label(2.58, _tank916(2.58), "the curve", "path", 14, "end", dx=-10, dy=-4, bold=True)
    ax.dot(2, g, "path")
    ax.dot(2, 0, "ink")
    ax.dot(2 - g / m, 0, "done")
    ax.label(2, 0, "2", "ink", 14, "end", dx=-6, dy=-12, bold=True)
    ax.label(2 - g / m, 0, "2.3390", "done", 14, "start", dx=6, dy=18, bold=True)
    return f


@figure("nw-miss")
def _():
    f = Fig(620, 340, "A curve that bends upwards and crosses the axis at the solution r. From the guess x, right of r at the distance e, the tangent runs down to the axis and crosses it a little to the right of r. Below r, a short vertical piece between the axis and the tangent is marked: half the bend times e squared. The short level piece between r and the new guess is the new error.")
    ax = Axes(f, (24, 20, 572, 300), (0, 10), (-3.4, 6), grid=(1, 1), ticks=(20, 20), xname="", yname="", tick_labels=False)
    g = lambda x: 0.09 * (x - 2.5) ** 2 + 0.5 * (x - 2.5)  # noqa: E731
    x0, m = 8, 0.18 * 5.5 + 0.5
    ax.seg(0, 0, 10, 0, "ink", 1.8)
    ax.plot(g, "path", 3.2, domain=(0.2, 8.9))
    line = lambda x: g(x0) + m * (x - x0)  # noqa: E731
    new = x0 - g(x0) / m
    ax.seg(2.2, line(2.2), 8.25, line(8.25), "compare", 2.4)
    ax.seg(x0, 0, x0, g(x0), "muted", 1.6, dash=True)
    ax.dot(x0, g(x0), "path")
    ax.dot(2.5, 0, "ink")
    ax.dot(new, 0, "done")
    ax.dot(x0, 0, "ink")
    ax.label(2.5, 0, "*r*", "ink", 16, "end", dx=-6, dy=-12, bold=True)
    ax.label(x0, 0, "*x*", "ink", 16, "start", dx=8, dy=-12, bold=True)
    ax.label(new, 0, "new guess", "done", 14, "start", dx=6, dy=19, bold=True)
    ax.label(7.3, line(7.3), "tangent", "compare", 14, "start", dx=12, dy=10, bold=True)
    ax.label(6.6, g(6.6), "curve", "path", 14, "end", dx=-12, dy=-6, bold=True)
    ax.seg(new, 1.5, 2.5, 1.5, "done", 2.2)
    for v in (2.5, new):
        ax.seg(v, 0, v, 1.7, "done", 1.2, dash=True)
    ax.label((new + 2.5) / 2, 1.5, "new error", "done", 14, dy=-12, bold=True)
    ax.seg(2.5, -3.05, x0, -3.05, "ink", 1.6)
    for v in (2.5, x0):
        ax.seg(v, -2.85, v, -3.25, "ink", 1.6)
    ax.label((2.5 + x0) / 2 + 0.5, -3.05, "old error *e*", "ink", 14, dy=-10, bold=True)
    ax.seg(2.5, 0, 2.5, line(2.5), "warn", 2.6)
    ax.dot(2.5, line(2.5), "warn")
    ax.label(2.5, -1.4, "the miss", "warn", 14, "end", dx=-10, bold=True)
    return f


@figure("nw-digits")
def _():
    f = Fig(620, 330, "Correct decimals after each round, from 0 to 10 rounds, for three methods. Halving: dots on a very flat line that reaches 3 after ten rounds. A rule with the factor one tenth: a straight line that reaches 10 after ten rounds. Newton: dots at 1, 2, 5, 10 and 20 that shoot up and leave the picture after round 4.")
    ax = _panel(f, (48, 40, 540, 246), (0, 10), (0, 20), (1, 2), tuple(range(11)), (0, 4, 8, 12, 16, 20))
    ax.label(0, 20, "correct decimals", "ink", 13, "start", dy=-14)
    ax.label(10, 0, "rounds", "ink", 13, "end", dy=33)
    root = 2.0945514815423265915
    newton = [-math.log10(abs(v)) for v in (2 - root, 2.1 - root, 1.664e-5, 1.559e-10, 1.368e-20)]
    f.poly([(ax.X(k), ax.Y(v)) for k, v in enumerate(newton)], "done", None, 2.4)
    for k, v in enumerate(newton):
        ax.dot(k, v, "done")
    for slope, base, colour in ((1, 0.02, "path"), (math.log10(2), 0.3, "warn")):
        ax.seg(0, base, 10, base + slope * 10 if slope < 1 else 10, colour, 2.4)
        for k in range(11):
            ax.dot(k, base + slope * k, colour)
    ax.label(3.6, 15, "Newton: doubled in each round", "done", 14, "start", dx=10, bold=True)
    ax.label(6.6, 6.6, "factor 0.1: one more in each round", "path", 14, "middle", dx=20, dy=-52, bold=True)
    ax.label(8, 2.7, "halving: 0.3 more in each round", "warn", 14, "middle", dx=-10, dy=-18, bold=True)
    return f


@figure("nw-fail")
def _():
    f = Fig(700, 460, "Six small panels. 1: the tank's curve, a nearly level tangent at 0.5 that leaves the picture to the right. 2: the cubic x cubed minus 2x plus 2, with two tangents that lead from 0 to 1 and from 1 back to 0. 3: the hill x times e to the minus x with tangents on its falling side that lead from 2 to 4, to 5.3 and on. 4: the cube root, with guesses that jump from side to side, each twice as far out. 5: a curve that touches the axis at 1, with tangents that come nearer by half each time. 6: the parabola x squared plus 1 above the axis, with tangents that lead to and fro.")
    def pane(i, title, xr, yr, g, start, slope, rounds, samples=400):
        x, y = 16 + (i % 3) * 228, 34 + (i // 3) * 226
        ax = Axes(f, (x, y, 212, 172), xr, yr, grid=((xr[1] - xr[0]) / 8, (yr[1] - yr[0]) / 8), ticks=(500, 500), xname="", yname="", tick_labels=False)
        f.text(x + 106, y - 14, title, "ink", 13, bold=True)
        ax.seg(xr[0], 0, xr[1], 0, "ink", 1.6)
        ax.plot(lambda v: g(v) if yr[0] <= g(v) <= yr[1] else None, "path", 2.8, samples=samples)
        guesses = _path916(g, slope, start, rounds)
        for a, b in zip(guesses, guesses[1:]):
            m = slope(a)
            lo, hi = sorted((a, b))
            lo, hi = max(lo, xr[0]), min(hi, xr[1])
            if lo < hi:
                ax.seg(a, 0, a, g(a), "muted", 1.2, dash=True)
                p, q = (a, max(min(b, xr[1]), xr[0]))
                ax.seg(p, g(a), q, g(a) + m * (q - a), "compare", 1.9)
                ax.dot(a, g(a), "path")
        ax.dot(start, 0, "warn")
        f.text(ax.X(start) + (20 if i == 3 else 0), ax.Y(0) + (16 if g(start) > 0 else -14), show(start), "warn", 12, bold=True)
        return ax
    cube = lambda v: math.copysign(abs(v) ** (1 / 3), v)  # noqa: E731
    pane(0, "nearly level", (0, 6.4), (-2.2, 5), _tank916, 0.5, lambda v: 1 - math.cos(v), 1)
    pane(1, "a circle", (-2.2, 1.8), (-1.6, 3.6), lambda v: v**3 - 2 * v + 2, 0, lambda v: 3 * v * v - 2, 2)
    pane(2, "a run without end", (0, 8), (-0.1, 0.42), lambda v: v * math.exp(-v), 2, lambda v: (1 - v) * math.exp(-v), 4)
    pane(3, "upright at the zero", (-5, 5), (-2.1, 2.1), cube, 0.5, lambda v: 1 / (3 * abs(v) ** (2 / 3)), 3, 1500)
    pane(4, "a double zero", (-0.2, 2.2), (-0.9, 4.6), lambda v: (v - 1) ** 2 * (v + 2), 2, lambda v: 3 * v * v - 3, 4)
    pane(5, "no zero", (-2.4, 2.4), (-0.7, 4.4), lambda v: v * v + 1, 0.5, lambda v: 2 * v, 4)
    return f


@figure("nw-safe")
def _():
    f = Fig(700, 340, "Two panels with the curve of the tank. Left: from the start π, right of the solution, the tangent leads to 2.356 and from there to 2.310, always to the right of the solution. Right: from the start 1.4, left of the solution, the first tangent passes the solution and leads to 2.793, on the other side. From there the next tangent comes back.")
    for i, (start, name, colour) in enumerate(((math.pi, "from the safe side", "done"), (1.4, "from the other side", "warn"))):
        ax = _panel(f, (44 + i * 346, 40, 290, 250), (1, 3.4), (-1.5, 2.1), (0.2, 0.3), (1, 1.4, 1.8, 2.2, 2.6, 3, 3.4), (-1.2, -0.6, 0, 0.6, 1.2, 1.8))
        ax.label(1, 2.1, name, colour, 14, "start", dy=-14, bold=True)
        ax.label(3.4, -1.5, "*θ*", "ink", 15, "end", dy=33)
        ax.seg(1, 0, 3.4, 0, "ink", 1.8)
        guesses = _path916(_tank916, lambda v: 1 - math.cos(v), start, 2)
        _walk916(ax, _tank916, guesses)
        ax.plot(_tank916, "path", 3)
        for v in guesses[:2]:
            ax.dot(v, _tank916(v), "path")
            ax.dot(v, 0, colour)
        up = _tank916(start) > 0
        ax.label(start, 0, "*π*" if i == 0 else "1.4", colour, 14, dy=18 if up else -14, bold=True)
        ax.label(guesses[1], 0, f"{guesses[1]:.3f}", colour, 14, "start", dx=4 if i == 0 else -22, dy=18, bold=True)
        ax.dot(2.30988, 0, "ink", hollow=True)
    return f


@figure("nw-led")
def _():
    f = Fig(700, 340, "Two panels, the voltage across. Left: the curve with the exponential, from 1.6 to 2.05 volts. It is nearly level at minus 3.4, turns up sharply and leaves the picture at 1.96. Tangents from 1.95 come down in steps of a little less than 0.05. Right: the curve with the logarithm from 1 to 5 volts, almost a straight line, with one tangent from 1 that lands on the solution 1.823.")
    g = lambda v: v + 2 * math.exp(20 * (v - 1.8)) - 5  # noqa: E731
    ax = _panel(f, (48, 40, 286, 250), (1.6, 2.05), (-5, 45), (0.05, 5), (1.6, 1.7, 1.8, 1.9, 2.0), (0, 10, 20, 30, 40))
    ax.label(1.6, 45, "with the exponential", "ink", 14, "start", dy=-14, bold=True)
    ax.label(2.05, -5, "volts", "ink", 13, "end", dy=33)
    ax.seg(1.6, 0, 2.05, 0, "ink", 1.8)
    guesses = _path916(g, lambda v: 1 + 40 * math.exp(20 * (v - 1.8)), 1.95, 4)
    _walk916(ax, g, guesses)
    ax.plot(lambda v: g(v) if g(v) <= 45 else None, "path", 3, samples=900)
    for v in guesses[:4]:
        ax.dot(v, g(v), "path")
    ax.dot(1.823137, 0, "warn")
    h = lambda v: v - 1.8 - 0.05 * math.log((5 - v) / 2) if v < 4.9999 else None  # noqa: E731
    bx = _panel(f, (396, 40, 286, 250), (1, 5), (-1.5, 3.5), (0.5, 0.5), (1, 2, 3, 4, 5), (-1, 0, 1, 2, 3))
    bx.label(1, 3.5, "with the logarithm", "ink", 14, "start", dy=-14, bold=True)
    bx.label(5, -1.5, "volts", "ink", 13, "end", dy=33)
    bx.seg(1, 0, 5, 0, "ink", 1.8)
    m = 1 + 0.05 / 4
    bx.seg(1, h(1), 4.6, h(1) + 3.6 * m, "compare", 2, dash=True)
    bx.plot(h, "path", 3)
    bx.seg(1, 0, 1, h(1), "muted", 1.4, dash=True)
    bx.dot(1, h(1), "path")
    bx.dot(1.823137, 0, "warn")
    bx.label(1.823137, 0, "1.823", "warn", 14, "end", dx=-6, dy=-13, bold=True)
    bx.label(3.4, h(3.4), "curve and tangent", "path", 14, "end", dx=-10, dy=-4, bold=True)
    return f


@figure("nw-comet")
def _():
    f = Fig(700, 340, "Two panels. Left: Kepler's curve for the comet with M = 0.05, for E from 0 to 1.2. It dips slightly below the axis, turns up and crosses it at 0.580. Three tangents lead from 1.017 down to the solution. Right: the curve for M = 1 from 0 to 3.2. It starts at minus 1, almost level. The tangent at 0 runs to the right almost level below the axis and leaves the picture.")
    e = 0.967
    for i, (m, xr, yr, grid, xs, ys, name) in enumerate((
        (0.05, (0, 1.2), (-0.1, 0.3), (0.1, 0.05), (0, 0.2, 0.4, 0.6, 0.8, 1, 1.2), (-0.1, 0, 0.1, 0.2, 0.3), "*M* = 0.05, from 1.017"),
        (1, (0, 3.2), (-1.5, 2.5), (0.4, 0.5), (0, 0.8, 1.6, 2.4, 3.2), (-1, 0, 1, 2), "*M* = 1, from 0"))):
        ax = _panel(f, (48 + i * 350, 40, 286, 250), xr, yr, grid, xs, ys)
        ax.label(xr[0], yr[1], name, "ink", 14, "start", dy=-14, bold=True)
        ax.label(xr[1], yr[0], "*E*", "ink", 15, "end", dy=33)
        ax.seg(xr[0], 0, xr[1], 0, "ink", 1.8)
        g = lambda v, m=m: v - e * math.sin(v) - m  # noqa: E731
        slope = lambda v: 1 - e * math.cos(v)  # noqa: E731
        if i == 0:
            guesses = _path916(g, slope, 1.017, 3)
            _walk916(ax, g, guesses)
            ax.plot(g, "path", 3)
            for v in guesses[:3]:
                ax.dot(v, g(v), "path")
            ax.label(1.017, 0, "1.017", "ink", 13, dy=17, bold=True)
            ax.label(0.7229, 0, "0.723", "ink", 13, dy=17, dx=6, bold=True)
            ax.dot(0.57968, 0, "warn")
            ax.label(0.57968, 0, "0.580", "warn", 13, "end", dx=-8, dy=-12, bold=True)
        else:
            ax.seg(0, -1, 3.2, -1 + 3.2 * 0.033, "compare", 2.4)
            ax.plot(g, "path", 3)
            ax.dot(0, -1, "path")
            ax.dot(1.91144, 0, "warn")
            ax.label(1.91144, 0, "1.911", "warn", 13, "end", dx=-8, dy=-12, bold=True)
            ax.label(3.2, -0.9, "to 30.3", "compare", 14, "end", dx=-6, dy=19, bold=True)
    return f


@figure("nw-drain")
def _():
    f = Fig(640, 360, "The flow as a share of the full pipe against the depth as a share of the full depth. The curve rises from 0, passes 0.5 at half depth, reaches 1 at a depth of 0.82, has its top 1.076 at 0.94 and falls back to 1 at the full depth. A level line at 1.05 cuts it at the depths 0.874 and 0.985. A level line at 1.10 passes above it.")
    ax = _panel(f, (54, 40, 556, 270), (0.4, 1), (0.3, 1.2), (0.05, 0.1), (0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1), (0.4, 0.6, 0.8, 1, 1.2))
    ax.label(0.4, 1.2, "flow ⁄ flow of the full pipe", "ink", 13, "start", dy=-14)
    ax.label(1, 0.3, "depth ⁄ full depth", "ink", 13, "end", dy=33)
    q = lambda t: (t - math.sin(t)) ** (5 / 3) / (2 * math.pi * t ** (2 / 3))  # noqa: E731
    ax.seg(0.4, 1.05, 1, 1.05, "ink", 1.7, dash=True)
    ax.seg(0.4, 1.1, 1, 1.1, "warn", 1.7, dash=True)
    ax.plot(lambda h: q(2 * math.acos(1 - 2 * min(h, 1))), "path", 3, samples=900)
    ax.label(0.42, 1.05, "315 litres, 1.05", "ink", 13, "start", dy=14, bold=True)
    ax.label(0.42, 1.1, "330 litres, 1.10", "warn", 13, "start", dy=-12, bold=True)
    ax.dot(0.87399, 1.05, "done")
    ax.dot(0.98521, 1.05, "warn")
    ax.label(0.87399, 1.05, "real: 52.4 cm", "done", 14, "end", dx=8, dy=46, bold=True)
    ax.seg(0.862, 0.93, 0.8725, 1.035, "done", 1.4)
    ax.label(0.985, 1.05, "59.1 cm", "warn", 14, "end", dx=8, dy=74, bold=True)
    ax.seg(0.969, 0.85, 0.984, 1.032, "warn", 1.4)
    return f


@figure("nw-starts")
def _():
    f = Fig(640, 380, "A cubic for x from −6 to 7. It comes from below, crosses the axis at −3, has a hilltop of 3.5 at −1.4, crosses at 1, has a valley of −2.1 at 2.7, crosses at 4 and rises steeply. Six starts are marked on the axis and on the curve: A at −5, B at −1.2 just right of the hilltop, C at 0, D at 2.6 just left of the valley bottom, E at 3 just right of it and F at 6.")
    ax = Axes(f, (30, 20, 584, 330), (-6, 7), (-9, 9), grid=(1, 1), ticks=(1, 3), xname="*x*", yname="")
    g = lambda x: (x + 3) * (x - 1) * (x - 4) / 6  # noqa: E731
    ax.plot(lambda x: g(x) if abs(g(x)) <= 9 else None, "path", 3, samples=900)
    for name, x, dx, dy in (("A", -5, 0, -15), ("B", -1.2, 9, -14), ("C", 0, 13, -10), ("D", 2.6, -9, 18), ("E", 3, 11, 17), ("F", 6, 13, -13)):
        if abs(g(x)) <= 9:
            ax.seg(x, 0, x, g(x), "muted", 1.4, dash=True)
            ax.dot(x, g(x), "warn")
            ax.label(x, g(x), name, "warn", 16, dx=dx, dy=dy, bold=True)
        else:
            ax.seg(x, 0, x, math.copysign(8.6, g(x)), "muted", 1.4, dash=True)
            ax.label(x, 0, name, "warn", 16, dx=dx, dy=dy, bold=True)
        ax.dot(x, 0, "warn")
    return f


@figure("nw-goat")
def _():
    f = Fig(440, 330, "A round meadow with a post on its left edge. A larger circle around the post, with a radius of 11.59 metres, covers the left half of the grass, shaded, and reaches over the edge of the meadow. Two ropes run from the post to the two points where the circles meet, and the angle a between them is marked.")
    cx, cy, s = 232, 164, 13.2
    a = 1.905695729
    r = 20 * math.cos(a / 2)
    px = cx - 10 * s
    pts = [(px + r * s * math.cos(-a / 2 + a * k / 40), cy + r * s * math.sin(-a / 2 + a * k / 40)) for k in range(41)]
    end = math.atan2(pts[-1][1] - cy, pts[-1][0] - cx)
    back = [(cx + 10 * s * math.cos(end + (2 * math.pi - 2 * end) * k / 60), cy + 10 * s * math.sin(end + (2 * math.pi - 2 * end) * k / 60)) for k in range(61)]
    f.poly(pts + back, "done", "done", 1, closed=True)
    f.circle(cx, cy, 10 * s, "ink", width=2.5)
    f.arc(px, cy, r * s, -70, 70, "done", 2)
    for p in (pts[0], pts[-1]):
        f.line(px, cy, *p, "warn", 2.4)
        f.dot(*p, "ink")
    f.dot(px, cy, "ink", 5.5)
    f.arc(px, cy, 30, -math.degrees(a) / 2, math.degrees(a) / 2, "warn", 2)
    f.text(px + 50, cy + 5, "*a*", "warn", 17, bold=True)
    f.text(px - 10, cy + 5, "post", "ink", 14, "end", bold=True)
    f.text((px + pts[0][0]) / 2 + 12, (cy + pts[0][1]) / 2 + 2, "rope", "warn", 14, "start", bold=True)
    f.text(cx + 78, cy + 5, "other half", "muted", 13)
    f.text(px + 96, cy + 54, "goat's half", "ink", 13, bold=True)
    return f


@figure("nw-saver")
def _():
    f = Fig(640, 330, "The curve F against the monthly rate from −0.1 to 0.7 per cent. It falls from 0.017 through 0 at the rate 0, has its lowest value −0.017 at 0.21 per cent, crosses the axis at 0.409 per cent and rises. A tangent from the start 0.1 per cent leads to the left, to −0.042 per cent. A tangent from 0.6 per cent leads down towards 0.409.")
    ax = _panel915(f, (62, 40, 548, 246), (-0.1, 0.7), (-0.03, 0.06), (0.1, 0.01), (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7), (-0.02, 0, 0.02, 0.04, 0.06))
    ax.label(-0.1, 0.06, "*F*", "ink", 15, "start", dy=-14)
    ax.label(0.7, -0.03, "rate in per cent a month", "ink", 13, "end", dy=33)
    ax.seg(-0.1, 0, 0.7, 0, "ink", 1.8)
    g = lambda p: (1 + p / 100) ** 84 - 1 - p  # noqa: E731
    slope = lambda p: 0.84 * (1 + p / 100) ** 83 - 1  # noqa: E731
    for start, colour, rounds in ((0.1, "warn", 1), (0.6, "done", 2)):
        guesses = _path916(g, slope, start, rounds)
        _walk916(ax, g, guesses, colour)
    ax.plot(lambda p: g(p) if g(p) <= 0.06 else None, "path", 3)
    for start, colour in ((0.1, "warn"), (0.6, "done")):
        ax.dot(start, g(start), "path")
        ax.dot(start, 0, colour)
    ax.label(0.1, 0, "start 0.1", "warn", 13, "start", dx=2, dy=-13, bold=True)
    ax.label(0.6, 0, "start 0.6", "done", 13, dy=17, bold=True)
    ax.dot(0, 0, "warn", hollow=True)
    ax.label(0, 0, "nonsense: 0", "warn", 13, "start", dx=8, dy=-40, bold=True)
    ax.seg(0.012, 0.0105, 0.003, 0.0025, "warn", 1.3)
    ax.dot(0.40916, 0, "done")
    ax.label(0.40916, 0, "0.409", "done", 13, "end", dx=-4, dy=-13, bold=True)
    return f


@figure("nw-bar")
def _():
    f = Fig(660, 300, "The cosine from 0 to 12.6 and the curve 1 over cosh x, which starts at 1 as well and falls to nearly nothing by x = 5. They meet at 0 and then at 4.730, 7.853 and 10.996, right beside the places where the cosine is 0.")
    ax = _panel(f, (46, 30, 588, 226), (0, 12.6), (-1.2, 1.2), (1, 0.4), (0, 2, 4, 6, 8, 10, 12), (-1, 0, 1), show)
    ax.seg(0, 0, 12.6, 0, "ink", 1.6)
    ax.plot(math.cos, "path", 3)
    ax.plot(lambda x: 1 / math.cosh(x), "compare", 2.4)
    for x, dx in ((4.73004, -2), (7.8532, 4), (10.9956, -2)):
        ax.dot(x, math.cos(x), "warn")
        ax.label(x, 0, f"{x:.3f}", "warn", 13, "end" if dx < 0 else "start", dx=-8 if dx < 0 else 8, dy=-13, bold=True)
    ax.label(1.15, 1 / math.cosh(1.15), "1 ⁄ cosh *x*", "compare", 14, "start", dx=10, dy=-8, bold=True)
    ax.label(6.28, 1, "cos *x*", "path", 14, "start", dx=26, dy=4, bold=True)
    return f


@figure("nw-bike")
def _():
    f = Fig(640, 350, "The power needed downhill minus 50 watts, against the speed from −4 to 21 metres a second. The curve starts at minus 50 at speed 0, falls to a valley of −191 at 7.1, crosses the axis at 13.0 and climbs steeply. The tangent at 0 leads to the left, to −1.67. The tangent from 20 leads down to 15.5 and the next one to 13.5.")
    ax = _panel(f, (58, 40, 552, 262), (-4, 21), (-300, 1000), (1, 100), (0, 5, 10, 15, 20), (-200, 0, 200, 400, 600, 800, 1000))
    ax.label(-4, 1000, "watts too much or too little", "ink", 13, "start", dy=-14)
    ax.label(21, -300, "metres a second", "ink", 13, "end", dy=33)
    ax.seg(-4, 0, 21, 0, "ink", 1.8)
    g = lambda v: 0.2 * v**3 - 30 * v - 50  # noqa: E731
    slope = lambda v: 0.6 * v * v - 30  # noqa: E731
    ax.seg(-4, -50 + 120, 5.5, -50 - 165, "warn", 2.2)
    _walk916(ax, g, _path916(g, slope, 20, 2), "done")
    ax.plot(lambda v: g(v) if g(v) <= 1000 else None, "path", 3)
    ax.dot(0, -50, "path")
    ax.dot(20, g(20), "path")
    ax.dot(-5 / 3, 0, "warn")
    ax.label(-5 / 3, 0, "−1.67", "warn", 14, "start", dx=2, dy=-15, bold=True)
    ax.dot(20, 0, "done")
    ax.label(20, 0, "20", "done", 14, dy=18, bold=True)
    ax.dot(15.476, 0, "done")
    ax.label(15.476, 0, "15.5", "done", 14, "start", dx=2, dy=18, bold=True)
    ax.dot(13.0084, 0, "ink", hollow=True)
    ax.label(13.0084, 0, "13.0", "ink", 14, "end", dx=-8, dy=-13, bold=True)
    return f


@figure("nw-angle")
def _():
    f = Fig(680, 330, "Left: the start 0.5 and twelve guesses for x squared plus 1, joined by lines. They jump up and down between −2.4 and 2.8 without order. Right: a half circle with the angles that belong to the first five guesses, numbered 0 to 4. The angles are 63.4, 126.9, 73.7, 147.5 and 115.1 degrees. Each is twice the one before, with half turns left out.")
    ax = _panel(f, (44, 40, 330, 246), (0, 12), (-4, 4), (1, 1), (0, 2, 4, 6, 8, 10, 12), (-4, -2, 0, 2, 4))
    ax.label(0, 4, "guess", "ink", 13, "start", dy=-14)
    ax.label(12, -4, "round", "ink", 13, "end", dy=33)
    ax.seg(0, 0, 12, 0, "ink", 1.6)
    x, pts = 0.5, []
    for k in range(13):
        pts.append((k, x))
        x = (x - 1 / x) / 2
    f.poly([(ax.X(a), ax.Y(b)) for a, b in pts], "muted", None, 1.4)
    for a, b in pts:
        ax.dot(a, b, "path")
    cx, cy, r = 536, 252, 118
    f.line(cx - r - 14, cy, cx + r + 14, cy, "ink", 1.6)
    f.arc(cx, cy, r, 0, 180, "ink", 2)
    t = math.atan2(1, 0.5)
    for k in range(5):
        px, py = cx + r * math.cos(t), cy - r * math.sin(t)
        f.line(cx, cy, px, py, "warn" if k == 0 else "path", 2)
        f.dot(px, py, "warn" if k == 0 else "path")
        f.text(cx + (r + 16) * math.cos(t), cy - (r + 16) * math.sin(t) + 5, str(k), "warn" if k == 0 else "path", 15, bold=True)
        t = 2 * t % math.pi
    f.text(cx, cy + 26, "the angle doubles in each round", "ink", 13, bold=True)
    return f


@figure("nw-fast")
def _():
    f = Fig(700, 340, "Left: the relative error in per cent for x from 1 to 4. The start swings between minus 3.44 and plus 3.40, falling and rising twice. After one round the error is a line just below 0, never lower than minus 0.18. Right: the error after one round against the error before it, both in per cent. A curve like an upside-down parabola with its top at 0. At minus 3.42 it has the value minus 0.174 and at plus 3.42 the value minus 0.178.")
    ax = _panel(f, (48, 40, 330, 246), (1, 4), (-4, 4), (0.25, 1), (1, 2, 3, 4), (-4, -2, 0, 2, 4))
    ax.label(1, 4, "error in per cent", "ink", 13, "start", dy=-14)
    ax.label(4, -4, "*x*", "ink", 15, "end", dy=33)
    ax.seg(1, 0, 4, 0, "ink", 1.6)

    def miss(x):
        e = 0 if x < 2 else 1 if x < 4 else 2
        code = 190.43243014812469 - (127 + e + x / 2**e - 1) / 2
        k = math.floor(code)
        return 2.0 ** (k - 127) * (1 + code - k) * math.sqrt(x) - 1

    after = lambda d: -1.5 * d * d - 0.5 * d**3  # noqa: E731
    ax.plot(lambda x: 100 * miss(x), "path", 3, samples=900)
    ax.plot(lambda x: 100 * after(miss(x)), "done", 3, samples=900)
    ax.label(2.55, 2.4, "the start", "path", 14, bold=True)
    ax.label(2.02, -0.2, "after one round", "done", 14, "start", dx=26, dy=17, bold=True)
    bx = _panel(f, (450, 40, 230, 246), (-4, 4), (-0.24, 0.02), (1, 0.02), (-4, -2, 0, 2, 4), (-0.2, -0.1, 0))
    bx.label(-4, 0.02, "error after, per cent", "ink", 13, "start", dy=-14)
    bx.label(4, -0.24, "error before, per cent", "ink", 13, "end", dy=33)
    bx.seg(-4, 0, 4, 0, "ink", 1.6)
    bx.plot(lambda p: 100 * after(p / 100), "done", 3, domain=(-3.9, 3.9))
    for p, name, side in ((-3.42, "−0.174", "start"), (3.42, "−0.178", "end")):
        bx.seg(p, 0, p, 100 * after(p / 100), "muted", 1.3, dash=True)
        bx.dot(p, 100 * after(p / 100), "warn")
        bx.label(p, 100 * after(p / 100), name, "warn", 13, side, dx=10 if p < 0 else -10, dy=14, bold=True)
    return f


# -- Stage 9 mixed practice ----------------------------------------------------


@figure("mix9-clock")
def _():
    f = Fig(320, 300, "A clock face at 3 o'clock. The minute hand points up and is 1.2 metres long. The hour hand points to the right and is 0.9 metres long. A line D of 1.5 metres joins the two tips. The angle between the hands is marked.")
    cx, cy, u = 160, 154, 96
    f.circle(cx, cy, 134, "ink", None, 2)
    for k in range(12):
        a = math.radians(30 * k)
        f.line(cx + 124 * math.cos(a), cy - 124 * math.sin(a), cx + 134 * math.cos(a), cy - 134 * math.sin(a), "ink", 2)
    f.line(cx, cy, cx, cy - 1.2 * u, "path", 4)
    f.line(cx, cy, cx + 0.9 * u, cy, "compare", 5)
    f.line(cx, cy - 1.2 * u, cx + 0.9 * u, cy, "warn", 2, dash=True)
    f.arc(cx, cy, 24, 0, 90, "ink", 1.8)
    f.text(cx + 30, cy - 26, "*θ*", "ink", 17, bold=True)
    f.dot(cx, cy - 1.2 * u, "path")
    f.dot(cx + 0.9 * u, cy, "compare")
    f.dot(cx, cy, "ink")
    f.text(cx - 10, cy - 58, "1.2 m", "path", 14, "end", bold=True)
    f.text(cx + 46, cy + 22, "0.9 m", "compare", 14, bold=True)
    f.text(cx + 60, cy - 70, "*D*", "warn", 17, "start", bold=True)
    return f


@figure("mix9-lake")
def _():
    f = Fig(640, 340, "The rate at which a lake's level changes over one year, from month 0 to 12. The curve starts at 13 centimetres a month, falls through 0 at month 1 to nearly minus 10 a little after month 3, climbs through 0 at month 6 to nearly plus 10 a little before month 9, and falls through 0 at month 11 to minus 13.")
    rate = lambda x: -(x - 1) * (x - 6) * (x - 11) / 5  # noqa: E731
    ax = _panel(f, (56, 40, 560, 256), (0, 12), (-15, 15), (1, 5), range(0, 13), (-15, -10, -5, 0, 5, 10, 15))
    ax.label(0, 15, "centimetres a month", "ink", 13, "start", dy=-14)
    ax.label(12, -15, "months since 1 January", "ink", 13, "end", dy=33)
    ax.seg(0, 0, 12, 0, "ink", 1.6)
    ax.plot(rate, "path", 3)
    return f


@figure("mix9-ring")
def _():
    f = Fig(560, 320, "An ellipse that lies aslant, from lower left to upper right. It crosses the y axis at plus and minus 1.73 and the x axis at plus and minus 3.46. It reaches from minus 4 to 4 across and from minus 2 to 2 upwards. The point (0, 1.73) is marked.")
    ax = _panel(f, (48, 34, 480, 240), (-5, 5), (-2.5, 2.5), (1, 0.5), (-4, -2, 0, 2, 4), (-2, -1, 0, 1, 2))
    ax.seg(-5, 0, 5, 0, "ink", 1.4)
    ax.seg(0, -2.5, 0, 2.5, "ink", 1.4)
    pts = []
    for k in range(181):
        a = math.radians(2 * k)
        # x - y = 3 cos a and sqrt(3) y = 2 sqrt(3) sin a give x^2 - 2xy + 4y^2 = 12
        y = 2 * math.sin(a)
        pts.append((ax.X(y + 2 * math.sqrt(3) * math.cos(a)), ax.Y(y)))
    f.poly(pts, "path", None, 3, closed=True)
    ax.dot(0, math.sqrt(3), "warn")
    ax.label(0, math.sqrt(3), "(0, √3)", "warn", 14, "end", dx=-10, dy=-10, bold=True)
    ax.label(5, -2.5, "*x* in centimetres", "ink", 13, "end", dy=33)
    ax.label(-5, 2.5, "*y* in centimetres", "ink", 13, "start", dy=-12)
    return f


@figure("mix9-lamp")
def _():
    f = Fig(680, 280, "A round hill, 200 metres wide and 40 metres high, on level ground. On its top a mast of 30 metres with a lamp. A straight ray leaves the lamp, touches the hill on the right slope low down and meets the ground just beyond the foot. The part of the slope below the touching point and a narrow strip of ground are dark.")
    ax = Axes(f, (40, 20, 610, 210), (-125, 125), (-6, 80), grid=(25, 20), ticks=(25, 20), xname="", yname="", tick_labels=False)
    _edge_labels(ax, (-100, -50, 0, 50, 100), (0, 20, 40, 60, 80))
    hill = lambda x: 40 - x * x / 250  # noqa: E731
    top = [(ax.X(x), ax.Y(hill(x))) for x in range(-100, 101, 4)]
    f.poly(top, "muted", "muted", 1, closed=True)
    ax.plot(hill, "path", 3, domain=(-100, 100))
    ax.seg(-125, 0, -100, 0, "ink", 2.4)
    ax.seg(100, 0, 125, 0, "ink", 2.4)
    ax.seg(0, 40, 0, 70, "ink", 3)
    t = math.sqrt(7500)
    ax.seg(0, 70, t + 10 / (2 * t / 250), 0, "new", 2.2)
    ax.plot(hill, "ink", 6, domain=(t, 100))
    ax.dot(0, 70, "new")
    ax.dot(t, hill(t), "warn")
    ax.label(0, 70, "lamp", "new", 14, "end", dx=-12, dy=0, bold=True)
    ax.label(0, 55, "30 m", "ink", 13, "end", dx=-10, dy=6, bold=True)
    ax.label(0, 20, "hill", "ink", 15, bold=True)
    ax.label(t, hill(t), "last ray", "warn", 14, "start", dx=2, dy=-26, bold=True)
    ax.label(125, -6, "metres", "ink", 13, "end", dy=33)
    return f


@figure("mix9-jack")
def _():
    f = Fig(520, 330, "A car jack: a rhombus of four equal arms, 16 centimetres each. A long horizontal screw runs through the left and the right corner. The width w is measured between these corners, the height h between the lower and the upper corner. A plate at the top carries the car.")
    cx, cy, w, h = 250, 170, 150, 92
    corners = [(cx - w, cy), (cx, cy - h), (cx + w, cy), (cx, cy + h)]
    f.line(cx - w - 40, cy, cx + w + 60, cy, "muted", 4)
    f.poly(corners, "path", None, 5, closed=True)
    for px, py in corners:
        f.dot(px, py, "ink")
    f.line(cx - 34, cy - h - 8, cx + 34, cy - h - 8, "ink", 6)
    f.line(cx - 44, cy + h + 8, cx + 44, cy + h + 8, "ink", 6)
    f.line(cx, cy + h - 8, cx, cy - h + 10, "done", 2, arrow=True)
    f.text(cx + 12, cy - 30, "*h*", "done", 18, "start", bold=True)
    f.brace(cx - w, cx + w, cy + h + 24, "*w*", "warn", below=True, size=18)
    f.text(cx - w / 2 - 14, cy - h / 2 - 10, "16 cm", "path", 14, "end", bold=True)
    f.text(cx + w + 58, cy - 12, "screw", "muted", 14, "end")
    return f


@figure("mix9-primes")
def _():
    f = Fig(620, 380, "The graph of x divided by the logarithm of x. Between 0 and 1 a branch below the axis starts at 0 and drops ever faster towards an upright dashed line at 1. Right of 1 a branch comes down from above, has a valley at x equal to 2.72 with the same height, and climbs slowly. A point of inflection is marked at 7.39 with the height 3.69.")
    ax = _panel(f, (48, 34, 540, 300), (0, 12), (-4, 8), (1, 1), (0, 2, 4, 6, 8, 10, 12), (-4, -2, 0, 2, 4, 6, 8))
    ax.seg(0, 0, 12, 0, "ink", 1.4)
    ax.seg(1, -4, 1, 8, "compare", 1.8, dash=True)
    g = lambda x: x / math.log(x)  # noqa: E731
    ax.plot(g, "path", 3, domain=(0.0001, _root_mix9(-4, 0.5, 0.99)), samples=500)
    ax.plot(g, "path", 3, domain=(_root_mix9(8, 1.01, 2), 12), samples=700)
    ax.dot(0, 0, "path", hollow=True)
    ax.dot(math.e, math.e, "done")
    ax.label(math.e, math.e, "valley (*e*, *e*)", "done", 14, "middle", dx=20, dy=26, bold=True)
    ax.dot(math.e**2, math.e**2 / 2, "warn")
    ax.label(math.e**2, math.e**2 / 2, "inflection (7.39, 3.69)", "warn", 14, "middle", dx=20, dy=-18, bold=True)
    ax.label(12, -4, "*x*", "ink", 15, "end", dy=33)
    return f


def _root_mix9(goal, a, b):
    """The place between a and b where x / ln x has the value goal."""
    up = b / math.log(b) > goal
    for _ in range(80):
        m = (a + b) / 2
        if (m / math.log(m) > goal) == up:
            b = m
        else:
            a = m
    return (a + b) / 2


# -- Stage 9 paper lab ---------------------------------------------------------


@figure("lab9-tangent")
def _():
    f = Fig(560, 400, "A rising curve over a level axis that starts at A. The point V lies on the curve, X straight below it on the axis. The tangent at V meets the axis at B, left of X. VX is called v, and the piece from B to X is the subtangent. From V a level line dx runs to the right, and from its end an upright line dv goes up to the tangent.")
    ax = Axes(f, (40, 24, 480, 324), (0, 6.4), (-0.4, 7), grid=99, ticks=99, xname="", yname="", tick_labels=False)
    ax.seg(0, 0, 6.4, 0, "ink", 2)
    ax.plot(lambda x: x * x / 4, "path", 3.2, domain=(0, 5.25))
    ax.seg(1.8, -0.4, 5.45, 6.9, "compare", 2.2)
    ax.seg(4, 0, 4, 4, "ink", 2.4)
    ax.seg(4, 4, 5.2, 4, "done", 3)
    ax.seg(5.2, 4, 5.2, 6.4, "warn", 3)
    for x, y in ((4, 4), (4, 0), (2, 0), (0, 0)):
        ax.dot(x, y, "ink")
    ax.label(0, 0, "A", "ink", 16, dy=24, bold=True)
    ax.label(2, 0, "B", "ink", 16, dx=12, dy=24, bold=True)
    ax.label(4, 0, "X", "ink", 16, dx=4, dy=24, bold=True)
    ax.label(4, 4, "V", "ink", 16, "end", dx=-10, dy=-8, bold=True)
    ax.label(4, 2, "*v*", "ink", 17, "start", dx=10, dy=5, bold=True)
    ax.label(4.6, 4, "*dx*", "done", 17, dy=22, bold=True)
    ax.label(5.2, 5.2, "*dv*", "warn", 17, "start", dx=10, dy=5, bold=True)
    ax.label(3, 0, "subtangent", "muted", 14, dy=-9, bold=True)
    ax.label(2.8, 1.96, "curve", "path", 14, "end", dx=-8, dy=-4, bold=True)
    ax.label(3.05, 2.1, "tangent", "compare", 14, "end", dx=-46, dy=-36, bold=True)
    return f


@figure("lab9-shapes")
def _():
    f = Fig(640, 420, "Four small graphs above their axes. Upper row: x squared rises and bulges downwards, and 1 over x falls and bulges downwards. Lower row: the square root of x rises and bulges upwards, and 10 minus x squared falls and bulges upwards.")
    f.text(210, 22, "rising: *dv* positive", "ink", 15, bold=True)
    f.text(490, 22, "falling: *dv* negative", "ink", 15, bold=True)
    panes = (
        (90, 40, lambda x: x * x, (0.2, 1.8), (0, 3.6), "*x*²", "path", 1.55),
        (370, 40, lambda x: 1 / x, (0.3, 1.8), (0, 3.6), "1/*x*", "path", 0.42),
        (90, 236, lambda x: math.sqrt(x), (0.02, 1.8), (0, 1.8), "√*x*", "compare", 1.3),
        (370, 236, lambda x: 10 - x * x, (0.02, 1.8), (0, 13), "10 − *x*²", "compare", 1.15),
    )
    for x0, y0, g, dom, yr, name, colour, at in panes:
        ax = Axes(f, (x0, y0, 240, 150), (0, 1.9), yr, grid=99, ticks=99, xname="", yname="", tick_labels=False)
        ax.seg(0, 0, 1.9, 0, "ink", 2)
        ax.plot(g, colour, 3.2, domain=dom)
        ax.seg(1, 0, 1, g(1), "muted", 1.4, dash=True)
        ax.dot(1, g(1), "ink")
        ax.label(1, 0, "1", "ink", 14, dy=20)
        side = "end" if x0 == 90 else "start"
        ax.label(at, g(at), name, colour, 17, side, dx=-12 if side == "end" else 12, dy=-8 if y0 == 40 else -16, bold=True)
    f.text(42, 118, "*ddv* > 0", "path", 14, "middle", bold=True)
    f.text(42, 314, "*ddv* < 0", "compare", 14, "middle", bold=True)
    return f


@figure("lab9-root")
def _():
    f = Fig(560, 380, "A falling curve through the point Y at x equal to 2 and y equal to 4, with the axis below. The tangent at Y runs down to the right and meets the axis at D, at 3.28. A dashed line through Y rises to the right with the opposite slope and crosses the curve.")
    ax = _panel(f, (50, 24, 470, 310), (0, 4), (0, 8), (0.5, 1), (0, 1, 2, 3, 4), (0, 2, 4, 6, 8))
    ax.seg(0, 0, 4, 0, "ink", 2)

    def height(x):
        return math.sqrt(max(100 / (x * x) - 9, 0))

    ax.plot(height, "path", 3.2, domain=(100 / math.sqrt(73) / 10 + 0.001, 10 / 3), samples=900)
    ax.seg(0.72, 8, 3.28, 0, "compare", 2.4)
    ax.seg(0.72, 0, 3.28, 8, "warn", 2, dash=True)
    ax.seg(2, 0, 2, 4, "ink", 2)
    ax.dot(2, 4, "ink")
    ax.dot(3.28, 0, "compare")
    ax.dot(2, 0, "ink")
    ax.label(2, 4, "Y", "ink", 16, "end", dx=-20, dy=6, bold=True)
    ax.label(2, 0, "X", "ink", 16, "end", dx=-8, dy=-10, bold=True)
    ax.label(3.28, 0, "D", "compare", 16, "start", dx=12, dy=-10, bold=True)
    ax.label(2.6, 2.12, "tangent", "compare", 14, "end", dx=-8, dy=8, bold=True)
    ax.label(2.9, 6.8, "with the printed minus", "warn", 14, "end", dx=-14, dy=-6, bold=True)
    return f


@figure("lab9-light")
def _():
    f = Fig(560, 380, "A level line SS. C lies above it on the left and E below it on the right. P is the foot of C and Q the foot of E on the line. The way goes from C down to F, a point on the line between P and Q, and on to E with a bend.")
    u, y0, x0 = 48, 200, 110
    f.rect(20, y0, 520, 160, "muted", None, 0.01)
    f.line(24, y0, 536, y0, "ink", 2.4)
    px, fx, qx = x0, x0 + 3 * u, x0 + 7 * u
    cy, ey = y0 - 3.4 * u, y0 + 3 * u
    f.line(px, y0, px, cy, "muted", 2, dash=True)
    f.line(qx, y0, qx, ey, "muted", 2, dash=True)
    f.line(px, cy, fx, y0, "path", 3.4)
    f.line(fx, y0, qx, ey, "compare", 3.4)
    for x, y in ((px, y0), (fx, y0), (qx, y0), (px, cy), (qx, ey)):
        f.dot(x, y, "ink")
    f.text(px, cy - 14, "C", "ink", 17, bold=True)
    f.text(qx, ey + 26, "E", "ink", 17, bold=True)
    f.text(px - 8, y0 + 24, "P", "ink", 17, bold=True)
    f.text(qx + 8, y0 - 12, "Q", "ink", 17, bold=True)
    f.text(fx - 4, y0 + 26, "F", "ink", 17, bold=True)
    f.text(34, y0 - 10, "S", "ink", 17, bold=True)
    f.text(526, y0 - 10, "S", "ink", 17, bold=True)
    f.text(px - 14, (cy + y0) / 2, "*c*", "muted", 17, "end", bold=True)
    f.text(qx + 14, (ey + y0) / 2, "*e*", "muted", 17, "start", bold=True)
    f.text((px + fx) / 2 + 12, (cy + y0) / 2 - 4, "*f*", "path", 18, "start", bold=True)
    f.text((fx + qx) / 2 - 14, (ey + y0) / 2 + 14, "*g*", "compare", 18, "end", bold=True)
    f.text((px + fx) / 2, y0 + 22, "*p* − *x*", "ink", 16, bold=True)
    f.text((fx + qx) / 2 + 14, y0 - 12, "*x*", "ink", 17, bold=True)
    f.text(430, 60, "density *h*", "path", 15, bold=True)
    f.text(130, 340, "density *r*", "compare", 15, bold=True)
    return f


_SIX918 = (-16, -5, 3.5, 9, 16, 35)


def _height918(x):
    """The height at which the six distances add up to 117.5."""
    a, b = 0.0, 40.0
    for _ in range(60):
        m = (a + b) / 2
        if sum(math.hypot(x - p, m) for p in _SIX918) > 117.5:
            b = m
        else:
            a = m
    return a


@figure("lab9-six")
def _():
    f = Fig(660, 250, "A level axis with six fixed points called 4 to 9. An arched curve starts on the axis left of the point 5, passes over it and comes down between the points 8 and 9. The point 3 on the curve is joined to all six points by thin lines. Its foot on the axis is called 2. The tangent at 3 meets the axis far to the left at T.")
    u, x0, y0 = 8.2, 320, 200

    def at(x, y):
        return x0 + u * x, y0 - u * y

    f.line(12, y0, 648, y0, "ink", 2)
    f.line(*at(-37, -0.68), *at(16, 17.48), "compare", 2.4)
    for p in _SIX918:
        f.line(*at(0, 12), *at(p, 0), "muted", 1.5)
    xs = [-10.75 + 33.25 * (1 - math.cos(math.pi * k / 160)) / 2 for k in range(161)]
    f.poly([at(x, _height918(x)) for x in xs], "path", None, 3.4)
    f.line(*at(0, 12), *at(0, 0), "ink", 1.6, dash=True)
    for n, p in zip("456789", _SIX918):
        f.dot(*at(p, 0), "ink")
        f.text(at(p, 0)[0], y0 + 24, n, "ink", 16, bold=True)
    f.dot(*at(0, 12), "warn", 5.5)
    f.dot(*at(-35.03, 0), "compare")
    f.text(at(0, 12)[0] - 2, at(0, 12)[1] - 16, "3", "warn", 17, bold=True)
    f.text(at(0, 0)[0], y0 + 24, "2", "ink", 16, bold=True)
    f.text(at(-35, 0)[0], y0 + 24, "T", "compare", 16, bold=True)
    f.text(at(20, 0)[0] + 24, at(0, 8)[1], "curve", "path", 14, "start", bold=True)
    f.text(at(-20, 0)[0] - 6, at(0, 7)[1], "tangent", "compare", 14, "end", bold=True)
    return f


def _net918(f, low, mid, top, names, edges, colour):
    """The network of Problem 12: input, two hidden units, two outputs, with a label on each connection."""
    (ix, iy), hidden, outs = low, mid, top
    ways = [((ix, iy), h) for h in hidden] + [(h, o) for o in outs for h in hidden]
    for (a, b), (s, t, dx, side, *low) in zip(ways, edges):
        f.line(*a, *b, "muted", 2)
        x, y = a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])
        f.text(x + dx, y + (low[0] if low else 5), s, colour, 16, side, bold=True)
    for (x, y), n in zip([(ix, iy)] + list(hidden) + list(outs), names):
        f.circle(x, y, 25, "ink", "path", 2.2)
        f.text(x, y + 5, n, "ink", 14, bold=True)


@figure("lab9-net")
def _():
    f = Fig(520, 420, "One input unit at the bottom with the state 1. It is connected to two hidden units, with the weights 1 and minus 1. The first hidden unit is connected to the first output with 2 and to the second with minus 1. The second hidden unit is connected to the first output with minus 1 and to the second with 3. Wanted at the top are 1 and 0.")
    outs = ((130, 90), (390, 90))
    hidden = ((130, 230), (390, 230))
    edges = (("1", 0.5, -14, "end"), ("−1", 0.5, 14, "start"), ("2", 0.5, -12, "end"), ("−1", 0.7, 6, "start", -12), ("−1", 0.7, -6, "end", -12), ("3", 0.5, 12, "start"))
    _net918(f, (260, 366), hidden, outs, ("1", "", "", "", ""), edges, "compare")
    f.text(130, 46, "wanted: 1", "done", 15, bold=True)
    f.text(390, 46, "wanted: 0", "done", 15, bold=True)
    f.text(60, 96, "output 1", "ink", 14, bold=True)
    f.text(464, 96, "output 2", "ink", 14, bold=True)
    f.text(56, 236, "hidden 1", "ink", 14, bold=True)
    f.text(466, 236, "hidden 2", "ink", 14, bold=True)
    f.text(296, 372, "input", "ink", 14, "start", bold=True)
    return f


@figure("lab9-back")
def _():
    f = Fig(640, 420, "The same network with derivatives. At the output units minus 0.0415 and 0.1295, at the hidden units minus 0.0418 and 0.0846. On the connections: input to hidden minus 0.0418 and 0.0846, hidden 1 to output 1 minus 0.0304, hidden 2 to output 1 minus 0.0112, hidden 1 to output 2 0.0947, hidden 2 to output 2 0.0348. Arrows at the side point downwards.")
    outs = ((130, 70), (510, 70))
    hidden = ((130, 225), (510, 225))
    edges = (("−0.0418", 0.5, -12, "end"), ("0.0846", 0.5, 12, "start"), ("−0.0304", 0.5, -10, "end"), ("−0.0112", 0.73, 2, "start", -14), ("0.0947", 0.73, -2, "end", -14), ("0.0348", 0.5, 10, "start"))
    _net918(f, (320, 366), hidden, outs, ("1", "", "", "", ""), edges, "compare")
    for (x, y), s in zip(outs + hidden, ("−0.0415", "0.1295", "−0.0418", "0.0846")):
        f.text(x + (-34 if x < 320 else 34), y + 6, s, "warn", 16, "end" if x < 320 else "start", bold=True)
    f.line(320, 14, 320, 66, "warn", 3, arrow=True)
    f.text(332, 34, "the way back", "warn", 14, "start", bold=True)
    f.text(356, 372, "input", "ink", 14, "start", bold=True)
    return f


@figure("lab9-ways")
def _():
    f = Fig(660, 360, "Two diagrams of the same calculation: x and y at the bottom, the letters n, p, q, r and s in the middle, E at the top. Left: arrows run upwards from x to n, p, q and s and from y to r, and on to E, in two colours for two runs. Right: arrows run downwards from E to the five letters and on to x and y, all in one colour for one run.")
    for x0, down in ((20, False), (350, True)):
        f.text(x0 + 145, 20, "downwards: one run" if down else "upwards: a run for each letter", "ink", 15, bold=True)
        top = (x0 + 145, 62)
        mids = [(x0 + 25 + 60 * k, 182) for k in range(5)]
        x, y = (x0 + 90, 306), (x0 + 215, 306)
        ways = [(x, mids[k], "path") for k in (0, 1, 2, 4)] + [(y, mids[3], "compare")]
        ways += [(mids[k], top, "compare" if k == 3 else "path") for k in range(5)]
        ways += [(x, top, "path"), (y, top, "compare")]
        for a, b, c in ways:
            d = math.hypot(b[0] - a[0], b[1] - a[1])
            ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
            p, q = (a[0] + 19 * ux, a[1] + 19 * uy), (b[0] - 21 * ux, b[1] - 21 * uy)
            if down:
                p, q, c = (b[0] - 19 * ux, b[1] - 19 * uy), (a[0] + 21 * ux, a[1] + 21 * uy), "warn"
            f.line(*p, *q, c, 2, arrow=True)
        for (cx, cy), s in zip([top] + mids + [x, y], ("E", "*n*", "*p*", "*q*", "*r*", "*s*", "*x*", "*y*")):
            f.circle(cx, cy, 17, "ink", "active", 2)
            f.text(cx, cy + 6, s, "ink", 16, bold=True)
    return f


@figure("lab9-confident")
def _():
    f = Fig(560, 330, "The graph of y squared times 1 minus y between 0 and 1. It rises slowly from 0, reaches 0.148 at two thirds and falls steeply to 0 at 1.")
    ax = _panel(f, (64, 34, 460, 246), (0, 1), (0, 0.16), (0.1, 0.02), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 0.04, 0.08, 0.12, 0.16))
    ax.plot(lambda y: y * y * (1 - y), "path", 3.4)
    ax.seg(2 / 3, 0, 2 / 3, 4 / 27, "muted", 1.6, dash=True)
    ax.dot(2 / 3, 4 / 27, "done")
    ax.label(2 / 3, 4 / 27, "greatest at 2/3", "done", 14, "end", dx=-24, dy=-6, bold=True)
    ax.dot(0.99, 0.0098, "warn")
    ax.label(0.99, 0.0098, "very wrong,", "warn", 14, "end", dx=-40, dy=-20, bold=True)
    ax.label(0.99, 0.0098, "hardly pushed", "warn", 14, "end", dx=-40, dy=-3, bold=True)
    ax.label(0, 0.16, "push", "ink", 14, "start", dx=12, dy=-10)
    ax.label(1, 0, "state *y*", "ink", 14, "end", dy=36)
    return f


@figure("lab9-sym")
def _():
    f = Fig(660, 470, "Six input units in a column in the middle, a hidden unit on each side and the output unit at the top. The weights to the left hidden unit are 14.2, minus 3.6, 7.2, minus 7.2, 3.6 and minus 14.2 from top to bottom, those to the right one minus 14.2, 3.6, minus 7.1, 7.1, minus 3.6 and 14.2. The hidden units have the bias minus 1.1 and send the weight minus 8.8 to the output unit, whose bias is 6.4.")
    left, right, top = (96, 286), (564, 286), (330, 44)
    rows = [(330, 136 + 60 * k) for k in range(6)]
    names = (("14.2", "−14.2"), ("−3.6", "3.6"), ("7.2", "−7.1"), ("−7.2", "7.1"), ("3.6", "−3.6"), ("−14.2", "14.2"))
    for h, side, k in ((left, -1, 0), (right, 1, 1)):
        f.line(h[0], h[1], top[0] + side * 22, top[1] + 12, "compare", 2.4)
        f.text((h[0] + top[0]) / 2 + side * 14, (h[1] + top[1]) / 2 - 16, "−8.8", "compare", 17, "end" if side < 0 else "start", bold=True)
        for (x, y), pair in zip(rows, names):
            f.line(h[0], h[1], x, y, "muted", 1.6)
            lx = x + side * 62
            ly = y + (h[1] - y) * 62 / abs(h[0] - x)
            good = not pair[k].startswith("−")
            f.text(lx, ly - 5 - 17 * abs(h[1] - y) / abs(h[0] - x), pair[k], "done" if good else "warn", 15, bold=True)
        f.circle(h[0], h[1], 27, "ink", "path", 2.4)
        f.text(h[0], h[1] + 5, "−1.1", "ink", 15, bold=True)
    f.circle(top[0], top[1], 27, "ink", "path", 2.4)
    f.text(top[0], top[1] + 5, "6.4", "ink", 15, bold=True)
    for k, (x, y) in enumerate(rows):
        f.circle(x, y, 17, "ink", "active", 2.2)
        f.text(x, y + 5, str(k + 1), "ink", 15, bold=True)
    f.line(280, 286, 380, 286, "ink", 1.6, dash=True)
    f.text(top[0] + 40, top[1] - 8, "output", "ink", 14, "start", bold=True)
    f.text(left[0], left[1] + 50, "hidden", "ink", 14, bold=True)
    f.text(right[0], right[1] + 50, "hidden", "ink", 14, bold=True)
    return f


_LONG918 = ((0, 8.00), (1, 4.41), (2, 3.50), (3, 3.71), (4, 3.86), (6, 3.97), (10, 4.00), (20, 4.00), (100, 4.00), (2000, 4.00), (4000, 4.00), (4300, 4.00), (4500, 4.00), (4600, 3.99), (4640, 3.97), (4660, 3.94), (4670, 3.90), (4680, 3.79), (4690, 3.54), (4700, 3.54), (4720, 3.53), (4760, 3.52), (4800, 3.51), (4840, 3.48), (4880, 3.44), (4900, 3.41), (4920, 3.32), (4940, 3.12), (4960, 2.79), (4980, 2.26), (5000, 1.72), (5020, 1.22), (5040, 0.73), (5060, 0.41), (5073, 0.29))
_SHORT918 = ((0, 8.00), (1, 6.57), (2, 4.83), (3, 3.80), (4, 3.51), (5, 3.54), (7, 3.72), (10, 3.87), (20, 3.96), (50, 3.97), (70, 3.95), (90, 3.92), (100, 3.88), (110, 3.81), (120, 3.68), (135, 3.52), (150, 3.51), (250, 3.50), (400, 3.50), (500, 3.49), (600, 3.46), (650, 3.42), (700, 3.34), (750, 3.19), (800, 2.96), (850, 2.61), (900, 2.17), (950, 1.75), (1000, 1.33), (1050, 0.94), (1100, 0.63), (1150, 0.43), (1203, 0.29))


@figure("lab9-runs")
def _():
    f = Fig(660, 350, "The error against the number of sweeps, from 0 to 5,200. The curve for the smaller step drops to 3.5, stays there until about sweep 600 and is at 0.3 after 1,203. The curve for the larger step lies flat at 4.0 until about 4,650, drops to 3.5, waits there for 200 sweeps and falls to 0.3 at 5,073.")
    ax = _panel915(f, (54, 34, 580, 262), (0, 5200), (0, 5), (500, 0.5), (0, 1000, 2000, 3000, 4000, 5000), (0, 1, 2, 3, 4, 5), lambda v: f"{v:,.0f}", show)
    for points, colour in ((_LONG918, "warn"), (_SHORT918, "path")):
        pts = [(ax.X(t), ax.Y(e)) for t, e in points if e <= 5]
        f.poly(pts, colour, None, 3)
        f.dot(*pts[-1], colour)
    ax.label(2600, 4, "*ε* = 0.1", "warn", 16, dy=-12, bold=True)
    ax.label(1000, 1.33, "*ε* = 0.03", "path", 16, "start", dx=14, bold=True)
    ax.label(0, 5, "error E", "ink", 14, "start", dx=12, dy=-10)
    ax.label(5200, 0, "sweeps", "ink", 14, "end", dy=36)
    return f


@figure("lab9-trap")
def _():
    f = Fig(620, 350, "The error E against the weight w from minus 5 to 6. From the left it falls into a valley at minus 0.33 with the height 0.19, climbs over a hill at 1.1 with the height 0.52 and then sinks very slowly to 0.5. A point at minus 1 has an arrow into the valley, a point at 2 has an arrow to the right.")
    ax = _panel(f, (54, 30, 540, 262), (-5, 6), (0, 0.6), (1, 0.1), (-4, -2, 0, 2, 4, 6), (0, 0.2, 0.4, 0.6))

    def s(x):
        return 1 / (1 + math.exp(-x))

    def err(w):
        return (s(4 * w) ** 2 + (1 - s(w)) ** 2) / 2

    ax.plot(err, "path", 3.4, samples=700)
    ax.dot(-0.3284, err(-0.3284), "done")
    ax.label(-0.3284, err(-0.3284), "valley 0.191", "done", 14, dy=28, bold=True)
    ax.dot(1.104, err(1.104), "compare")
    ax.label(1.104, err(1.104), "hill 0.519", "compare", 14, dy=-16, bold=True)
    ax.dot(-1, err(-1), "ink")
    ax.dot(2, err(2), "ink")
    f.line(ax.X(-1) - 6, ax.Y(err(-1)) + 26, ax.X(-0.55) - 8, ax.Y(err(-0.4)) + 14, "ink", 2, arrow=True)
    f.line(ax.X(2) + 6, ax.Y(0.5) + 26, ax.X(3.6), ax.Y(0.5) + 26, "ink", 2, arrow=True)
    ax.label(4.6, 0.5, "plain", "warn", 15, dy=-14, bold=True)
    ax.label(-5, 0.6, "E", "ink", 14, "start", dy=-10)
    ax.label(6, 0, "weight *w*", "ink", 14, "end", dy=36)
    return f
