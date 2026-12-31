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


# ----- 17.2 finding the coefficients -----


def _part(values, n):
    """a and b of the wave with n swings in evenly spaced readings."""
    turn = [2 * math.pi * n * k / len(values) for k in range(len(values))]
    return tuple(2 * sum(v * g(t) for v, t in zip(values, turn, strict=True)) / len(values) for g in (math.cos, math.sin))


def _coef(f, n, start=0.0, stop=2 * math.pi, steps=4000):
    """a_n and b_n of f by the formulas of Step 4, on the period from start to stop. Midpoints, so jumps do no harm."""
    long, h = stop - start, (stop - start) / steps
    places = [start + (k + 0.5) * h for k in range(steps)]
    return tuple(2 * sum(f(x) * g(2 * math.pi * n * x / long) for x in places) / steps for g in (math.cos, math.sin))


def _seen(n, half=45):
    """The factor of a groove whose contacts lie `half` degrees beside the lowest point."""
    return 1 + (-1) ** n * math.cos(math.radians(n * half)) / math.cos(math.radians(half))


@page(S + "finding-the-coefficients/")
def _(a):
    r = math.radians
    shaft = [63, 43, -31, -39, 8, -1, -49, -29, 40, 45, -1, 11]
    parts = [_part(shaft, n) for n in range(6)]
    sizes = [math.hypot(*p) for p in parts]
    test = [1, 0, -1, 0] * 3
    a("step 2, by hand", [x * t for x, t in zip(shaft, test, strict=True)] == [63, 0, 31, 0, 8, 0, 49, 0, 40, 0, 1, 0] and sum(x * t for x, t in zip(shaft, test, strict=True)) == 192 and 43 + 39 - 1 + 29 + 45 - 11 == 144 and 192 / 12 == 16 and 144 / 12 == 12 and math.hypot(32, 24) == 40, says="The sum of the products is 192, so the mean is 16.")
    a("step 2, the table", _all([(parts[1][0], "24.1"), (parts[1][1], "-17.9"), (parts[2][0], "2.0"), (parts[2][1], "0.9"), (parts[3][0], "32.0"), (parts[3][1], "24.0"), (parts[4][1], "0.3"), (parts[5][0], "-0.1"), (parts[5][1], "-0.1"), (sizes[1], "30"), (sizes[2], "2"), (sizes[3], "40"), (sizes[4], "0"), (sizes[5], "0")]) and abs(parts[4][0]) < 0.05, says="It has three lobes, and nothing else.")
    wide = [shaft[k] + shaft[k + 6] - 10 for k in range(6)]
    a("step 1, the caliper", all(abs(w) < 5 for w in wide) and close(40 + 2 * 0.04, 40.08), says="The circle that fits around them has a diameter of 40.08")
    grid = [k * math.pi / 500 for k in range(1000)]
    mean = lambda f: sum(f(x) for x in grid) / 1000  # noqa: E731
    a("step 3, the means", all(close(mean(lambda x, m=m, n=n, g=g, h=h: g(m * x) * h(n * x)), 0.5 if m == n and g is h else 0, abs_=1e-9) for m in range(1, 6) for n in range(1, 6) for g, h in ((math.cos, math.cos), (math.sin, math.sin), (math.sin, math.cos))), says="We get half of what we want, so we take it twice.")
    square = lambda x: _boxy(math.degrees(x))  # noqa: E731
    a("step 4, the square wave", all(close(_coef(square, n)[1], 4 / math.pi / n if n % 2 else 0, abs_=1e-4) and abs(_coef(square, n)[0]) < 1e-9 for n in range(1, 8)), says="One line, and nothing has fallen from the sky.")
    block = lambda d: lambda x: 1.0 if abs(x) < math.pi * d else 0.0  # noqa: E731
    a("step 5, the block", all(close(_coef(block(d), n, -math.pi, math.pi, 6000)[0], 2 * math.sin(n * math.pi * d) / (n * math.pi), abs_=1e-3) for d in (0.2, 1 / 3, 0.5) for n in range(1, 8)) and all(abs(math.sin(n * math.pi / 3)) < 1e-9 for n in (3, 6, 9)), says="A block that is on for a third of the time has no third wave, no sixth, no ninth.")
    heat = sum(x * x for x in shaft) / 12
    a("step 7, the heats", rounds_to(heat, "1279.5") and _all([((parts[0][0] / 2) ** 2, "25"), (sizes[1] ** 2 / 2, "452.1"), (sizes[2] ** 2 / 2, "2.4"), (sizes[3] ** 2 / 2, "800.0")]) and close(25 + 452.1 + 2.4 + 800, 1279.5), says="That makes 1,279.5. There is no room for anything else.")
    left = lambda c: sum((v - c * t) ** 2 for v, t in zip(shaft, test, strict=True)) / 12  # noqa: E731
    a("step 7, the best number", min(range(100), key=left) == 32 and all(close(left(c), heat - 32**2 / 2 + (c - 32) ** 2 / 2) for c in (0, 10, 50)), says="The number that we found by taking a mean is also the best number that there is.")
    saw = lambda x: (math.pi - x % (2 * math.pi)) / 2  # noqa: E731
    a("the saw", close(_coef(lambda x: saw(x) ** 2, 0)[0] / 2, math.pi**2 / 12, abs_=1e-5) and close(sum(1 / n**2 for n in range(1, 200000)) / 2, math.pi**2 / 12, rel=1e-5), says="That is the same number.")
    two = [saw(x - 0.9) - saw(x - 2.7) for x in (1, 2, 2.6)] + [saw(x - 0.9) - saw(x - 2.7) for x in (0.1, 3, 5, 6)]
    a("a block is two saws", all(close(v, two[0]) for v in two[:3]) and all(close(v, two[3]) for v in two[3:]) and close(two[0] - two[3], math.pi), says="A block is two saws.")

    lake = [16 / (n * math.pi) ** 2 for n in (1, 3, 5)]
    speed = math.sqrt(9.81 * 19)
    a("example 1, the waves", _all([(lake[0], "1.621"), (lake[1], "0.180"), (lake[2], "0.065"), (1.621**2 / 2, "1.314"), (100 * 1.314 / (4 / 3), "98.6"), (9600 / math.pi**4, "98.6"), (speed, "13.65")]) and all(close(2 * _area(lambda x, n=n: 2 * (1 - 2 * x) * math.cos(n * math.pi * x), 0, 1), 8 * (1 - math.cos(n * math.pi)) / (n * math.pi) ** 2, abs_=1e-6) for n in range(1, 6)), says="That is 98.6 per cent.")
    first = 776000 / speed
    level = lambda hours: sum(16 / (n * math.pi) ** 2 * math.cos(2 * math.pi * n * hours * 3600 / first) for n in range(1, 4001, 2))  # noqa: E731
    a("example 1, the harbour", rounds_to(first / 100, "568") and _all([(first / 3600, "15.8"), (first / 3 / 3600, "5.3"), (first / 5 / 3600, "3.2"), (first / 7200, "7.9")]) and all(close(level(t), 2 - 4 * t / 7.894, abs_=2e-3) for t in (0, 1, 3, 5, 7)) and close(level(7.894), -2, abs_=2e-3) and rounds_to(4 / 7.9, "0.5"), says="The level falls evenly from +2 to −2 metres while ωt goes from 0 to π, in 7.9 hours.")
    a("example 2, the table", _all([(_seen(n), v) for n, v in ((2, "1"), (3, "2"), (4, "-0.41"), (5, "2"), (6, "1"), (8, "2.41"))]) and all(abs(_seen(n)) < 1e-9 for n in (1, 7, 9)) and all(close(_seen(n), 1 + (-1) ** n * math.sqrt(2) * math.cos(r(45 * n))) for n in range(1, 10)), says="F is 0 for n = 1, 7 and 9.")
    a("example 2, another groove", all(abs(_seen(n, 60)) < 1e-9 for n in (1, 2, 5, 7)) and close(_seen(3, 60), 3) and 2 * 40 == 80, says="With 60° between the walls (here it is 90°), F is 3 for three lobes, but 0 for two, five and seven.")
    traffic = lambda first_day, days: [900 if (first_day + t) % 7 < 5 else 550 for t in range(days)]  # noqa: E731

    def swing(values):
        turn = [2 * math.pi * t / 7 for t in range(len(values))]
        return 2 * abs(sum(v * cmath.exp(1j * t) for v, t in zip(values, turn, strict=True))) / len(values)

    calm = lambda v: [x - sum(v) / len(v) for x in v]  # noqa: E731
    a("example 3", _all([(swing(traffic(2, 31)), "265"), (swing(traffic(4, 31)), "103"), (swing([800] * 31), "116"), (swing(traffic(2, 28)), "180"), (swing(traffic(4, 28)), "180"), (swing(calm(traffic(2, 31))), "171"), (swing(calm(traffic(4, 31))), "189"), (1 + 2 * math.cos(2 * math.pi / 7), "2.25"), (2 * 800 * 2.25 / 31, "116"), (2 / 7 * 350 * 2 * math.cos(math.pi / 7), "180")]) and (5 * 900 + 2 * 550) / 7 == 800, says="Then the result is 180 in both years.")

    f1 = lambda x: 5 + 3 * math.cos(x) - 2 * math.sin(4 * x)  # noqa: E731
    near = lambda p, q: all(close(u, v, abs_=1e-9) for u, v in zip(p, q, strict=True))  # noqa: E731
    a(1, near(_coef(f1, 0), (10, 0)) and near(_coef(f1, 1), (3, 0)) and near(_coef(f1, 2), (0, 0)) and near(_coef(f1, 4), (0, -2)) and near(_coef(lambda x: math.cos(x) ** 2, 2), (0.5, 0)) and all(close(math.sin(x) * math.cos(3 * x), (math.sin(4 * x) - math.sin(2 * x)) / 2) and close(math.sin(x) ** 3, 0.75 * math.sin(x) - 0.25 * math.sin(3 * x)) for x in (0.4, 1.1, 2.5)) and close(mean(lambda x: (2 + 3 * math.cos(x) - 4 * math.sin(2 * x)) ** 2), 16.5), says="(a) 10, 3, 0, −2. (b) ½ + ½ cos 2x. (c) ½ sin 4x − ½ sin 2x. (d) ¾ sin x − ¼ sin 3x. (e) 16.5.")
    a(2, all(close(_coef(lambda x: x, n, -math.pi, math.pi, 8000)[1], -2 * math.cos(n * math.pi) / n, abs_=1e-3) for n in range(1, 6)) and close(_coef(lambda x: x * x, 0, -math.pi, math.pi)[0] / 2, math.pi**2 / 3, abs_=1e-4), says="(a) A saw, only sines. (b) −2 cos(nπ)/n. (c) π/2. (d) 0; the sum is π²/6.")
    pump = [10 * math.sin(0.2 * n * math.pi) / (n * math.pi) for n in range(1, 10)]
    a(3, _all(list(zip(pump[:4], ("1.87", "1.51", "1.01", "0.47"), strict=True))) and abs(pump[4]) < 1e-9 and all(v < 0 for v in pump[5:]) and _all([(1.87**2 / 2 / 5 * 100, "35"), (1.51**2 / 2 / 5 * 100, "23"), (1.87**2 / 2, "1.75"), (1.51**2 / 2, "1.14"), (1 + 1.87 + 1.51 + 1.01 + 0.47, "5.86")]), says="(a) 1 litre a second. (b) 1.87, 1.51, 1.01, 0.47, 0. (c) n = 5. (d) 20, 35 and 23 per cent. (e) 30 minutes.")
    rest = [1, -13, -9, 0, -7, -8, 9, 23, 14, 0, 9, 14]
    almanac = [(80, 12, 15), (111, 14, 21), (141, 16, 4), (172, 16, 50), (202, 16, 5), (233, 14, 20), (264, 12, 16), (294, 10, 15), (325, 8, 26), (355, 7, 39), (21, 8, 29), (52, 10, 21)]
    third, one = _part(rest, 3), _part(rest, 1)
    small = [v - 2.75 - sum(_part(rest, n)[0] * math.cos(n * k * math.pi / 6) + _part(rest, n)[1] * math.sin(n * k * math.pi / 6) for n in (1, 3)) for k, v in enumerate(rest)]
    a(4, [round(60 * (h + m / 60 - 12.24 - 4.59 * math.sin(2 * math.pi * (d - 80) / 365))) for d, h, m in almanac] == rest and sum(rest) == 33 and _all([(33 / 12, "2.75"), (third[0], "-0.2"), (third[1], "-9.7"), (one[1], "-10.5"), (0.866 * -39, "-33.8"), (4.59 - 10.5 / 60, "4.42"), (math.sqrt(sum(v * v for v in small) / 12), "2")]) and 1 + 9 - 7 - 9 + 14 - 9 == -1 and -13 - 8 - 23 - 14 == -58 and -9 - 7 - 14 - 9 == -39, says="(a) 2.75. (b) −9.7 sin 3θ. (c) −10.5. (d) A maximum is not a coefficient. (e) The two halves of the year are nearly mirror images.")
    hill = lambda x: x * (math.pi - x) if x >= 0 else x * (math.pi + x)  # noqa: E731
    twin = lambda x: abs(x) * (math.pi - abs(x))  # noqa: E731
    a(5, all(close(_coef(hill, n, -math.pi, math.pi)[1], 4 * (1 - math.cos(n * math.pi)) / (math.pi * n**3), abs_=1e-4) and close(_coef(twin, n, -math.pi, math.pi)[0], -2 * (1 + math.cos(n * math.pi)) / n**2, abs_=1e-4) for n in range(1, 7)) and close(_coef(twin, 0, -math.pi, math.pi)[0], math.pi**2 / 3, abs_=1e-4) and close(sum((-1) ** k / (2 * k + 1) ** 3 for k in range(1000)), math.pi**3 / 32) and rounds_to(math.pi**3 / 32, "0.969") and rounds_to(1 - 0.0370 + 0.0080 - 0.0029, "0.968"), says="(a) 8/(πn³) for odd n. (b) π³/32. (c) a₀ = π²/3, and −4/n² for even n. (d) The sum of 1/n² is π²/6. (e) Corner against change of bend.")
    over = lambda f, ms, begin=0.0: sum(math.sin(2 * math.pi * f * t + begin) * math.sin(2 * math.pi * 1000 * t) for t in [(k + 0.5) * ms / 4e7 for k in range(40000)]) / 40000  # noqa: E731
    sun = lambda ms: 2 * (1 - math.cos(2 * math.pi * ms)) / (2 * math.pi * ms)  # noqa: E731
    a(6, abs(sun(10)) < 1e-9 and abs(over(100, 10)) < 1e-9 and close(0.002 * over(1000, 10), 0.001) and _all([(sun(10.25), "0.031"), (sun(10.25) / 0.001, "31"), (1 / math.pi, "0.318")]) and abs(over(1050, 10, 1.2)) > 0.1 and abs(over(1050, 20, 1.2)) < 1e-9, says="(a) 0, 0 and 0.001 volts. (b) 0. (c) 0.031 volts; the door closes on the hand. (d) Count blinks, not milliseconds. (e) No, 20 milliseconds.")
    dial = [-3.5, -13.4, -12.5, -3.9, 3.0, 2.0, -4.0, -6.1, 0.5, 11.4, 16.5, 10.0]
    d1, d2 = _part(dial, 1), _part(dial, 2)
    zero = [(math.degrees(math.atan2(-3.75, 9.09)) + 180 * k) / 2 for k in range(1, 5)]
    a(7, _all([(d1[0], "0.2"), (d1[1], "-7.65"), (d2[0], "-3.75"), (d2[1], "-9.09"), (math.hypot(*d1), "7.65"), (math.hypot(3.75, 9.09), "9.83"), (sum(v * v for v in dial) / 12, "77.7"), (7.65**2 / 2, "29.3"), (9.83**2 / 2, "48.3"), (458 * 0.0167, "7.65"), (229 * 0.0429, "9.82"), (math.tan(r(11.7)) ** 2, "0.0429"), (458 * 0.0934, "42.8"), (229 * 0.04996, "11.4"), (math.tan(r(12.6)) ** 2, "0.04996")]) and _all(list(zip(zero, ("78.8", "168.8", "258.8", "348.8"), strict=True))) and _all([(z / 360 * 365.25, v) for z, v in zip(zero, ("80", "171", "263", "354"), strict=True)]), says="(a) It fits. (b) 7.65 and 9.83 minutes, and next to nothing else. (c) n = 1 the oval way, n = 2 the tilt. (d) Yes. (e) 43 minutes once a year, 11 twice.")
    push = lambda n: 2 * math.sin(0.2 * n * math.pi) / (n * math.pi)  # noqa: E731
    gain = lambda f: 1 / math.sqrt((1 - (f / 40) ** 2) ** 2 + (f / 40 / 25) ** 2)  # noqa: E731
    a(8, _all([(push(1), "0.374"), (push(2), "0.303"), (gain(20), "1.33"), (gain(40), "25"), (push(1) * gain(20), "0.50"), (push(2) * gain(40), "7.6"), (gain(70 / 3), "1.51"), (gain(140 / 3), "2.75"), (push(1) * gain(70 / 3), "0.57"), (push(2) * gain(140 / 3), "0.83"), (7.6 / 0.83, "9"), (push(1) * 25, "9.4")]) and [1200 / n for n in (1, 2, 3, 4, 5)] == [1200, 600, 400, 300, 240] and abs(push(5)) < 1e-9, says="(a) The second wave of the push has 40 hertz. (b) 0.50 and 7.6. (c) 0.57 and 0.83. (d) 1,200, 600, 400, 300.")
    pulse = lambda x: math.cos(3 * (x - math.pi / 2)) if abs(x - math.pi / 2) < math.pi / 6 else -math.cos(3 * (x - 1.5 * math.pi)) if abs(x - 1.5 * math.pi) < math.pi / 6 else 0.0  # noqa: E731
    top = 60 / 67.2
    a(9, rounds_to(_coef(pulse, 1)[1], "0.4135") and rounds_to(0.6366 * 0.6495, "0.4135") and _all([(325 / 2 * 0.4135, "67.2"), (top, "0.893"), (top**2 / 6, "0.133"), (120 / 325, "0.369"), ((120 / 325) ** 2 / 2, "0.068"), (top**2 / 6 / ((120 / 325) ** 2 / 2), "1.95"), (math.sqrt(1.95), "1.4"), ((0.4135 * 0.893) ** 2 / 2, "0.068")]) and close(_coef(lambda x: pulse(x) ** 2, 0)[0] / 2, 1 / 6, abs_=1e-3), says="(a) Only n = 1. (b) 0.4135 I₀. (c) 0.893 A. (d) 0.133 against 0.068. (e) Choose wires for 1.4 times the current.")
    row = [math.sqrt(1 / 12 - 1 / math.pi**2 / 2), math.sqrt(1 / 3 - 2 / math.pi**2 * 1.25), math.sqrt(1 / 12 - 8 / math.pi**4)]
    a(10, _all(list(zip(row, ("0.18", "0.28", "0.035"), strict=True))) and _all([(4 / math.pi**2, "0.405"), (0.3333 - 0.2026 - 0.0507, "0.0800"), (row[0] / row[2], "5"), (row[1] / row[2], "8"), (2 / math.pi, "0.637"), (2 / (3 * math.pi), "0.212"), (2 / (5 * math.pi), "0.127")]) and all(close(2 * _area(lambda x, n=n: math.cos(n * math.pi * x), 0.5, 1), -2 / (n * math.pi) * math.sin(n * math.pi / 2), abs_=1e-6) for n in range(1, 6)), says="(a) 0.18. (b) 0.28. (c) 0.035. (d) Dark edges. (e) Like 1/n; ghosts beside the letter. This is why JPEG photos are stored in cosines, and why text looks bad in them.")
    space = lambda c: mean(lambda t: (20 + c * math.cos(3 * t)) * (20 - 8 * c * math.cos(3 * t))) * math.pi  # noqa: E731
    a(11, close(space(0.04), 400 * math.pi - 4 * math.pi * 0.04**2) and rounds_to(400 * math.pi, "1256.64") and rounds_to(4 * math.pi * 0.04**2, "0.02") and rounds_to(4 * 0.04**2 / 400 * 1e6, "16") and rounds_to(40 * math.pi, "125.66") and 20 / 8 == 2.5, says="(b) πw; nothing. (c) 0.02 mm² less. (d) 2.5 mm. (e) The circle is the largest.")
    a(12, close(saw(1e-12), math.pi / 2) and close(saw(-1e-12), -math.pi / 2) and all(close(square(x), 2 / math.pi * (saw(x) - saw(x - math.pi)), abs_=1e-9) for x in (0.5, 2, 4, 6)), says="The sum is f(x) at every place without a jump, and the middle at a jump.")
    look = lambda n, count: [round(math.cos(2 * math.pi * n * k / count), 9) + 0.0 for k in range(count)]  # noqa: E731
    a(13, [n for n in range(28) if look(n, 12) == look(3, 12)] == [3, 9, 15, 21, 27] and look(15, 13) == look(2, 13) and all(look(n, 41) != look(m, 41) for n in range(21) for m in range(n)) and look(20, 40) != look(19, 40) and all(abs(math.sin(2 * math.pi * 20 * k / 40)) < 1e-9 for k in range(40)), says="(a) Three lobes. (b) 9, 15, 21, 27, … (c) Up to n = 5, if nothing faster is there. (d) The same readings no, 13 yes. (e) 41.")

    a("the paper, counting along", _all([(math.log(0.1) / math.log(0.9), "22"), (math.log(0.1) / math.log(1 - 0.1 / 9), "206"), (math.log(0.1) / math.log(0.999), "2301")]), says="For j = 3 one needs 206 steps, and for j = 10 it takes 2,301.")
    share = lambda p: 5 ** (-2 * p) / (3 ** (-2 * p) + 5 ** (-2 * p))  # noqa: E731
    a("the paper, two waves at eight points", look(3, 8) == look(5, 8) and share(0) == 0.5 and _all([(share(1), "0.265"), (1 - share(1), "0.735"), (share(2), "0.115"), (1 - share(2), "0.885"), (200 * share(1) ** 2, "14"), (200 * share(2) ** 2, "2.6"), (200 * share(0) ** 2, "50")]), says="At the eight points everything is perfect, and in between half of the heat is wrong.")

    def little(p, steps):
        power = [0] + [j ** (-2 * p) for j in range(1, 65)]
        power = [v / sum(power) for v in power]
        at = wrong = heat = 0.0
        for k in range(1, 16):
            same = [j for j in range(1, 65) if j % 32 in (k, 32 - k)]
            whole = sum(power[j] for j in same)
            missing = math.exp(-whole * steps / 2)
            heat += 1 / k**2
            at += missing**2 / k**2
            wrong += sum((power[j] / whole * (1 - missing) - (j == k)) ** 2 for j in same) / k**2
        return at / heat, wrong / heat

    grid_p = (0, 0.5, 1, 1.5, 2)
    a("the paper, the little sum", _all([(little(p, 1000)[1], v) for p, v in zip(grid_p, ("0.7500", "0.0374", "0.0066", "0.0220", "0.0634"), strict=True)]) and _all([(little(1.5, 1000)[0], "0.0191"), (little(2, 1000)[0], "0.0631")]) and min(grid_p, key=lambda p: little(p, 1000)[1]) == 1 and min(grid_p, key=lambda p: little(p, 10000)[1]) == 1.5, says="its best p moves from 1 to 1.5")
    a("the paper, decibels", _all([(10 ** ((25.57 - 19.32) / 10), "4.2"), (10 ** ((30.47 - 18.40) / 10), "16"), (100 * (1 - 10**-0.02), "5")]), says="So the error becomes 4.2 times smaller, and for text 16 times.")
    groove = lambda n, v: abs(_seen(n, 90 - v / 2))  # noqa: E731
    a("the code", rounds_to(min(groove(n, 41) for n in range(2, 11)), "1.16") and rounds_to(min(max(groove(n, 43), groove(n, 150)) for n in range(2, 11)), "1.52") and min(max(groove(n, 90), groove(n, 120), 1 + (-1) ** n) for n in range(2, 11)) > 0.999, says="A groove of 41° multiplies every number of lobes from 2 to 10 by at least 1.16.")
