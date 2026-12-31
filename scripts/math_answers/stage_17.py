"""Answer checks of Stage 17, Fourier analysis."""

from __future__ import annotations

import cmath
import math

from . import close, page, rounds_to
from .stage_12 import _all
from .stage_14 import _area
from .stage_16 import _alike

S = "/math/fourier-analysis/"


# ----- 17.1 building a function from waves -----


def _choir(x, sizes):
    """The sum of size * sin(nx) over the pairs (n, size)."""
    return sum(b * math.sin(n * x) for n, b in sizes)


def _odds(count, factor=1.0):
    return [(n, factor / n) for n in range(1, 2 * count, 2)]


def _boxy(deg):
    return 0 if deg % 180 == 0 else 1 if deg % 360 < 180 else -1


@page(S + "building-a-function-from-waves/")
def _(a):
    r = math.radians
    at = lambda deg, count: _choir(r(deg), _odds(count))  # noqa: E731
    a("the problem, the heat", close(325.27**2 / 2, 230**2, rel=1e-3), says="that is also 230²")
    a("step 2, the table", _all([(at(d, n), v) for d, row in ((10, ("0.174", "0.340", "0.494", "0.918", "0.782")), (45, ("0.707", "0.943", "0.801", "0.820", "0.792")), (90, ("1.000", "0.667", "0.867", "0.760", "0.780"))) for n, v in zip((1, 2, 3, 10, 50), row, strict=True)]) and rounds_to(math.pi / 4, "0.785") and rounds_to(4 / math.pi, "1.273"), says="which is 0.785")
    volts = [230 * 4 / math.pi / n for n in (1, 3, 5, 7)]
    a("step 3, volts and shares", _all(list(zip(volts, ("293", "98", "59", "42"), strict=True))) and rounds_to(100 * volts[0] / 325.27, "90") and close(293**2 / 2, 42925, abs_=1) and close(98**2 / 2, 4802) and close(59**2 / 2, 1741, abs_=1) and close(42**2 / 2, 882) and _all([(100 * v * v / 2 / 52900, t) for v, t in zip(volts, ("81", "9", "3", "1.7"), strict=True)]), says="The first wave has 81 per cent of it, the second 9, the third 3 per cent.")
    a("step 3, distortion", rounds_to(math.sqrt(1 / (8 / math.pi**2) - 1), "0.48") and rounds_to(math.sqrt(0.19 / 0.81), "0.48"), says="√(0.19/0.81) = 0.48")
    odd2 = lambda n: sum(1 / k**2 for k in range(1, 2 * n, 2))  # noqa: E731
    a("step 4, the kettle", rounds_to(8 / math.pi**2 * odd2(10), "0.980") and rounds_to(8 / math.pi**2 * odd2(100), "0.998") and close(odd2(200000), math.pi**2 / 8, rel=1e-5) and close(sum(1 / k**2 for k in range(1, 400000)), math.pi**2 / 6, rel=1e-5), says="S = \\frac{\\pi^2}{6}")
    top = lambda n: 4 / math.pi * at(90 / n, n)  # noqa: E731
    a("step 7, the horn", _all([(top(n), v) for n, v in ((1, "1.273"), (2, "1.200"), (3, "1.188"), (5, "1.182"), (10, "1.180"), (100, "1.179"))]) and all(4 / math.pi * at(d / 20, 5) <= top(5) + 1e-9 for d in range(3601)), says="its height stays at 1.179")
    si = lambda u: _area(lambda v: math.sin(v) / v, 0, u)  # noqa: E731
    a("the formula", all(close(at(d, 7), _area(lambda t: math.sin(14 * t) / (2 * math.sin(t)), 0, r(d)), rel=1e-6) for d in (10, 77, 140)) and all(abs(at(90, n) - at(d, n)) <= 1 / (2 * n * math.sin(r(d))) for n in (1, 3, 10, 40) for d in range(1, 90)) and rounds_to(si(math.pi), "1.852") and close(3.1416 - 1.7226 + 0.51 - 0.0856 + 0.0091, 1.8525, abs_=1e-6) and rounds_to(2 / math.pi * si(math.pi), "1.179"), says="Half of it is 0.926, and times 4/π that is 1.179.")

    rest = [(n, 4 / math.pi * math.cos(r(30 * n)) / n) for n in range(1, 4001, 2)]
    box = lambda deg: (_boxy(deg + 30) + _boxy(deg - 30)) / 2  # noqa: E731
    a("example 1, the shape", all(close(_choir(r(d), rest), box(d), abs_=0.01) for d in (10, 45, 90, 120, 170, 200, 300)), says="That is exactly a box that rests.")
    a("example 1, the table", _all([(1 / n, x) for n, x in ((3, "0.333"), (5, "0.200"), (7, "0.143"), (9, "0.111"), (11, "0.091"))]) and _all([(math.cos(r(30 * n)) / n, x) for n, x in ((1, "0.866"), (5, "-0.173"), (7, "-0.124"), (11, "0.079"))]) and abs(math.cos(r(90))) < 1e-9 and abs(math.cos(r(270))) < 1e-9, says="The waves 3, 9, 15 and so on are all gone.")
    v = 230 * math.sqrt(1.5)
    a("example 1, heat and volts", rounds_to(rest[0][1], "1.103") and rounds_to(rest[0][1] ** 2 / 2, "0.608") and rounds_to(0.608 / 0.667, "0.912") and rounds_to(math.sqrt(math.pi**2 / 9 - 1), "0.31") and rounds_to(v, "282") and rounds_to(v * rest[0][1], "311") and rounds_to(10 / 3, "3.3"), says="is then 282 · 1.103 = 311 volts")
    bracket = [1 - 1 / 5, 1 - 1 / 5 + 1 / 7, 1 - 1 / 5 + 1 / 7 - 1 / 11, 1 - 1 / 5 + 1 / 7 - 1 / 11 + 1 / 13]
    a("example 1, the test", _all(list(zip(bracket, ("0.80", "0.94", "0.85", "0.93"), strict=True))) and rounds_to(math.pi / (2 * math.sqrt(3)), "0.91"), says="The bracket is 0.80, then 0.94, 0.85, 0.93")
    hills = lambda x: 2 / math.pi - 4 / math.pi * sum(math.cos(2 * k * x) / (4 * k * k - 1) for k in range(1, 3000))  # noqa: E731
    a("example 2", all(close(hills(x), abs(math.sin(x)), abs_=1e-3) for x in (0, 0.4, 1.5, 2.8, 4)) and close(-1 / 2 + 1 / 6, -1 / 3) and close(-1 / 6 + 1 / 10, -1 / 15) and rounds_to(60 / math.pi, "19.1") and rounds_to(120 / (3 * math.pi), "12.7") and rounds_to(120 / (15 * math.pi), "2.5"), says="Mean 19.1 volts, and 12.7 volts at 100 hertz.")
    a("example 3", rounds_to(4 / math.pi * (1 / 2 + 1 / 3 + 1 / 10), "1.188") and rounds_to(800 / math.pi**2 * odd2(3), "93") and rounds_to(1 / 1.188, "0.84") and rounds_to(math.pi / 4, "0.79") and rounds_to(20 * math.log10(4 / math.pi), "2") and all(4 / math.pi * at(90 / n, n) <= 4 / math.pi + 1e-9 for n in range(1, 60)), says="That is about 2 decibels.")

    f1 = lambda deg: _choir(r(deg), [(1, 1), (2, 1 / 2), (3, 1 / 3)])  # noqa: E731
    a(1, _all([(f1(30), "1.266"), (f1(60), "1.299"), (f1(90), "0.667"), (f1(120), "0.433"), (f1(270), "-0.667"), ((math.pi - r(60)) / 2, "1.047"), ((math.pi - r(120)) / 2, "0.524")]) and abs(f1(180)) < 1e-12, says="(a) 1.266, 1.299, 0.667, 0.433, 0. (b) −0.667. (c) 1.047 and 0.524 on the line. (d) ¼ and 1/9.")
    a(2, [f for f in (125, 200, 250, 375, 500, 600, 625) if f % 125 == 0] == [125, 250, 375, 500, 625] and math.gcd(300, 500, 700) == 100 and math.gcd(440, 660) == 220, says="(a) 125, 250, 375, 500, 625. (b) 100 times. (c) 220 times. (d) Never.")
    stairs = lambda x: (0.5, 1, 0.5, -0.5, -1, -0.5)[int((x % (2 * math.pi)) / (math.pi / 3))]  # noqa: E731
    slant = lambda x: 1 - (x % (2 * math.pi)) / math.pi  # noqa: E731
    peak = lambda x: abs(2 - 2 * ((x % (2 * math.pi)) / math.pi)) - 1  # noqa: E731
    hill = lambda x: math.exp(-3 * (1 - math.cos(x)))  # noqa: E731
    spots = (0.3, 0.9, 1.7, 2.6)
    odd = lambda f: all(close(f(-x), -f(x), abs_=1e-9) for x in spots)  # noqa: E731
    even = lambda f: all(close(f(-x), f(x), abs_=1e-9) for x in spots)  # noqa: E731
    half = lambda f: all(close(f(x + math.pi), -f(x), abs_=1e-9) for x in spots)  # noqa: E731
    a(3, odd(slant) and odd(stairs) and even(hill) and even(peak) and [half(f) for f in (hill, slant, stairs, peak)] == [False, False, True, True] and _area(hill, 0, 2 * math.pi) > 0.5 and all(abs(_area(f, 0, 2 * math.pi)) < 1e-3 for f in (slant, stairs, peak)), says="(a) Sines: B, C. Cosines: A, D. (b) C and D. (c) A. (d) B and C 1/n, D 1/n², A faster.")
    a(4, _all([(5 / 3, "1.67"), (5 / 5, "1.00"), (5 / 7, "0.71"), (5 / 9, "0.56"), (5 / 25, "0.20"), (5 / 49, "0.10"), (5 / 27, "0.19"), (5 / 125, "0.04"), (5 / 343, "0.015"), (5 / 21, "0.24"), (5 / 441, "0.011"), (5 / 9261, "0.0005"), (5 / 21 / 0.02, "12")]), says="(a) 1/n, 1/n², 1/n³. (b) Jump, corner, change of the bend. (c) 0.24, 0.011, 0.0005. (d) Q and R.")
    s = lambda deg: _boxy(deg)  # noqa: E731
    ladder = [s(d) + s(2 * d) / 2 + s(4 * d) / 4 for d in range(22, 360, 45)]
    a(5, rounds_to(24 / math.pi, "7.64") and rounds_to(8 / math.pi, "2.55") and ladder == [1.75, 1.25, 0.75, 0.25, -0.25, -0.75, -1.25, -1.75] and _all([(4 / math.pi / n, x) for n, x in ((1, "1.273"), (2, "0.637"), (3, "0.424"), (4, "0.318"))]) and all(close(math.sin(3 * (x + math.pi / 2)), -math.cos(3 * x), abs_=1e-9) for x in spots), says="(a) 6 + 7.64 sin x + 2.55 sin 3x. (b) (4/π)(cos x − ⅓ cos 3x). (c) 100, 300, 500 Hz. (d) 1.273, 0.637, 0.424, 0.318.")
    a(6, math.ceil(300 / 41.2) == 8 and rounds_to(8 * 41.2, "330") and rounds_to(9 * 41.2, "371") and rounds_to(10 * 41.2, "412") and math.ceil(300 / 110) == 3 and 3400 // 110 == 30 and math.gcd(180, 240, 300) == 60, says="(a) From the eighth on. (b) 41.2 Hz; the sum still repeats 41.2 times a second. (c) The 3rd to the 30th. (d) 180, 240, 300 Hz and so on.")
    a(7, _all([(1200 / 343, "3.50"), (343 / 1.2, "286"), (2400 / 343, "7.00"), (343 / 2.4, "143"), (3 * 343 / 2.4, "429"), (5 * 343 / 2.4, "715")]), says="(a) 3.50 ms, 286 times. (b) It is upside down; 143 times. (c) Only odd multiples: 143, 429, 715 Hz. (d) By 2 and by 3.")
    two = lambda n: math.cos(r(12 * n)) + math.cos(r(48 * n))  # noqa: E731
    a(8, abs(two(3)) < 1e-9 and abs(two(5)) < 1e-9 and rounds_to(two(1), "1.647") and rounds_to(100 * two(7) / 7 / two(1), "8.8") and rounds_to(-100 * two(11) / 11 / two(1), "9.1") and rounds_to((36 + 4 * 42) / 90, "2.27") and rounds_to((4 / math.pi * two(1)) ** 2 / 2, "2.20") and rounds_to((4 / math.pi * two(1)) ** 2 / 2 / ((36 + 4 * 42) / 90), "0.97"), says="(a), (b) See above. (c) 8.8 and 9.1 per cent. (d) See the figure. (e) 97 per cent.")
    wires = lambda x, n: sum(math.sin(n * (x - r(120 * k))) for k in range(3))  # noqa: E731
    a(9, all(abs(wires(x, 1)) < 1e-9 and abs(wires(x, 5)) < 1e-9 and close(wires(x, 3), 3 * math.sin(3 * x), abs_=1e-9) and close(wires(x, 6), 3 * math.sin(6 * x), abs_=1e-9) for x in spots) and rounds_to(math.hypot(40, 24), "46.6") and rounds_to(72 / math.hypot(40, 24), "1.54") and rounds_to(72**2 / 2176, "2.4"), says="(a) They are the same. (b) 72 A. (c) 46.6 against 72, so 2.4 times the heat. (d) n = 3, 6, 9 and so on. (e) No fuse sits in the neutral.")
    wheel = math.pi * 0.92
    a(10, rounds_to(wheel, "2.89") and rounds_to(25 / wheel, "8.65") and rounds_to(25 / 0.6, "41.7") and rounds_to(50 / 0.6, "83.3") and rounds_to(wheel / 0.6, "4.82") and rounds_to(5 * 25 / wheel, "43.2") and sum(1 for k in range(1, 20) if k * 25 / wheel < 100) == 11, says="(a) Multiples of 8.65 Hz. (b) 41.7 and 83.3 Hz. (c) Sharp knock, soft swing. (d) Something with its own motor; it does not move with the speed. (e) At none.")
    tent = lambda x: math.pi / 4 * (math.pi / 2 - x)  # noqa: E731
    a(11, all(close(sum(math.cos(n * x) / n**2 for n in range(1, 20001, 2)), tent(x), abs_=1e-4) for x in (0, 0.5, 2, 3)) and close(_area(lambda x: tent(x) ** 2, 0, math.pi) / math.pi, math.pi**4 / 192, rel=1e-6) and rounds_to(math.pi**4 / 96, "1.0147") and rounds_to(math.pi**4 / 90, "1.0823") and rounds_to(1 + 1 / 16 + 1 / 81 + 1 / 256, "1.0788") and all(0 <= at(d, n) <= 1 for n in range(1, 30) for d in range(3, 181, 3)), says="(a) See above. (b) π²/8. (c) The horn is narrow and not high, so it has no area in the end. (d) π⁴/96 and π⁴/90.")
    soft = lambda n: [(k, 4 / math.pi * (1 - k / (2 * n)) / k) for k in range(1, 2 * n, 2)]  # noqa: E731
    slope = lambda n, x: sum((1 - k / (2 * n)) * math.cos(k * x) for k in range(1, 2 * n, 2))  # noqa: E731
    a(12, rounds_to(_choir(r(30), soft(3)), "0.764") and rounds_to(_choir(r(90), soft(3)), "0.891") and all(close(slope(n, x), math.sin(n * x) ** 2 * math.cos(x) / (2 * n * math.sin(x) ** 2), abs_=1e-9) for n in (1, 2, 3, 8) for x in spots) and close(slope(5, 0), 2.5) and all(_choir(r(90), soft(n)) < 1 for n in range(1, 60)), says="(a) 0.764 and 0.891. (b) No horns. (c) Half the slope. (d) Soft edges against ghosts.")
    cot = lambda deg: 2 / math.pi * math.log(1 / math.tan(r(deg / 2)))  # noqa: E731
    waves = lambda deg: 4 / math.pi * sum(math.cos(n * r(deg)) / n for n in range(1, 40001, 2))  # noqa: E731
    crest = max(abs(sum(math.cos(k * 2 * math.pi * i / 2000 + math.pi * k * k / 100) for k in range(1, 101))) for i in range(2000))
    a(13, all(close(cot(d), waves(d), abs_=1e-3) for d in (10, 45, 90, 150)) and abs(cot(90)) < 1e-12 and rounds_to(cot(45), "0.561") and rounds_to(cot(10), "1.551") and rounds_to(math.sqrt(50), "7.1") and crest < 12, says="(a) 1; no limit at 0. (b) See above. (c) 0, 0.561, 1.551. (d) 100 against 7.1.")

    off = lambda t, n: abs(2 * _choir(t, [(k, 1 / k) for k in range(1, n + 1)]) - (math.pi - t)) / math.sqrt(2)  # noqa: E731
    apart = lambda n: max(min(t, off(t, n)) for t in [k * 0.0005 for k in range(1, 1600)])  # noqa: E731
    a("the paper", rounds_to(2 * si(math.pi), "3.704") and rounds_to(4 * si(math.pi), "7.41") and rounds_to(2 * math.pi, "6.28") and rounds_to(2**0.25, "1.19") and rounds_to(math.sqrt(2) / 0.01, "141") and rounds_to(apart(100), "0.111") and rounds_to(apart(140), "0.093") and rounds_to(2 * si(math.pi) - math.pi, "0.56"), says="finds 0.111 for 100 waves, and 0.093 for 140")
