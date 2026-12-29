"""Figures of Stage 9, Differential calculus."""

from __future__ import annotations

import math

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
