"""Answer checks of Stage 18, complex analysis."""

from __future__ import annotations

import cmath
import math

from . import close, page
from .stage_12 import _all
from .stage_17 import _near

S = "/math/complex-analysis/"


# ----- 18.1 differentiating a complex function -----


def _split(f, z, step=1e-5):
    """The honest part A and the mirror part B of a map at a place."""
    a = (f(z + step) - f(z - step)) / (2 * step)
    b = (f(z + 1j * step) - f(z - 1j * step)) / (2 * step)
    return (a - 1j * b) / 2, (a + 1j * b) / 2


def _same(x, y, tol=1e-6):
    """Two complex numbers agree."""
    return abs(x - y) <= tol


def _late(c, stop, n=200):
    """x'(t) = -c x(t - 1) with x = 1 before t = 0, n values for each delay."""
    x = [1.0] * (n + 1)
    for i in range(int(stop * n)):
        x.append(x[-1] - c * (x[-1 - n] + x[-n]) / 2 / n)
    return x[n:]


def _tops(x):
    """The turning points of a list."""
    return [x[i] for i in range(1, len(x) - 1) if (x[i] - x[i - 1]) * (x[i + 1] - x[i]) < 0]


def _descend(f, slope, z, rounds):
    """Newton's method in the plane, with all places on the way."""
    way = [z]
    for _ in range(rounds):
        way.append(way[-1] - f(way[-1]) / slope(way[-1]))
    return way


@page(S + "differentiating-a-complex-function/")
def _(a):
    pi, e = math.pi, cmath.exp
    square = lambda z: z * z  # noqa: E731
    ask = lambda f, z, h: (f(z + h) - f(z)) / h  # noqa: E731
    a("step 1, three directions", _near([ask(square, 1 + 1j, h) for h in (0.1, 0.1j, 0.1 + 0.1j)], [2.1 + 2j, 2 + 2.1j, 2.1 + 2.1j]) and _near([square(1 + 1j + h) - 2j for h in (0.1, 0.1j, 0.1 + 0.1j)], [0.21 + 0.2j, -0.21 + 0.2j, 0.42j]), says="| 0.1 + 0.1i | 0.42i | 2.1 + 2.1i |")
    a("step 2, the mirror", _near([ask(lambda z: z.conjugate(), 3 - 1j, h) for h in (0.1, 0.1j, 0.1 + 0.1j)], [1, -1, -1j]), says="To the north-east it is −i.")
    boat, tilt = (lambda z: z + e(-z)), (lambda z: 1 - e(-z))
    way = _descend(boat, tilt, 1j, 6)
    z = way[-1]
    a("step 3, the walk to the solution", _near(way[1:4], [-0.415 + 1.415j, -0.323 + 1.342j, -0.318 + 1.337j], 8e-4) and _near([boat(w) for w in way[:3]], [0.540 + 0.159j, -0.181 - 0.081j, -0.009 - 0.004j], 8e-4) and _near([tilt(w) for w in way[:3]], [0.460 + 0.841j, 0.765 + 1.496j, 0.686 + 1.346j], 8e-4) and _near([q - p for p, q in zip(way[:3], way[1:])], [-0.415 + 0.415j, 0.092 - 0.074j, 0.005 - 0.004j], 8e-4) and abs(boat(z)) < 1e-12, says="So $$z = -0.318 + 1.337i$$.")
    a("step 3, what it means", _all([(2 * pi / z.imag, "4.7"), (3 * 2 * pi / z.imag, "14"), (math.exp(z.real), "0.73"), (math.exp(z.real * 2 * pi / z.imag), "0.22")]), says="a full swing to $$e^{-0.318\\cdot4.7} = 0.22$$")
    x = _late(1, 9)
    other = _descend(boat, tilt, -2 + 7.6j, 8)[-1]
    a("step 3, the boat step by step", all(close(v, w, abs_=0.015) for v, w in zip(_tops(x), (-0.5, 0.24, -0.11))) and close(x[int(200 * 13 / 3)], 0.236, abs_=0.003) and abs(boat(other)) < 1e-9 and other.real < -2 and min(t / 100 + math.exp(-t / 100) for t in range(-300, 300)) >= 1, says="Half a metre to the right after 6 seconds, a quarter of a metre to the left after 13, a tenth to the right after 20.")
    a("step 5, size squared", all(_same(_split(lambda w: w * w.conjugate(), z)[0], z.conjugate()) and _same(_split(lambda w: w * w.conjugate(), z)[1], z) for z in (1 + 2j, -0.5j)), says="so $$A = \\bar z$$ and B = z")
    egg = lambda w: complex(w.real ** 2, w.imag ** 2)  # noqa: E731
    a("the visual, two lines", all(abs(_split(egg, t * (1 + 1j))[1]) < 1e-6 and abs(_split(egg, t * (1 - 1j))[0]) < 1e-6 for t in (0.5, 1, -1.5)), says="You will find two whole lines of them")
    root = lambda w: math.sqrt(abs(w.real * w.imag))  # noqa: E731
    a("where it comes from, the root", root(0.001) == 0 == root(0.001j) and _same(root(0.001 * (1 + 1j)) / (0.001 * (1 + 1j)), 1 / (1 + 1j)), says="the quotient is $$\\tfrac{1}{1+i}$$, not 0")

    H = lambda f: 1 / (1 + math.sqrt(2) * 1j * f / 80 - (f / 80) ** 2) ** 2  # noqa: E731
    D = (H(40.001) - H(39.999)) / 0.002 / H(40)
    a("example 1, the filter", _same(D, -0.00588 - 0.04159j, 1e-5) and _all([(-D.imag / (2 * pi) * 1000, "6.62"), (-D.imag / (2 * pi) * 343, "2.27"), (3.4 - D.imag / (2 * pi) * 343, "5.7"), (math.degrees(cmath.phase(H(39))), "−84.25"), (math.degrees(cmath.phase(H(41))), "−89.02")]) and _same(H(80), -0.5), says="And 3.4 + 2.3 = 5.7.")
    effects = [(lambda w: complex(w.real ** 2 - w.imag ** 2 + 2 * w.imag, 2 * w.real * w.imag - 2 * w.real), 1 + 3j, 2 + 4j, 0), (lambda w: complex(w.real ** 2 + w.imag ** 2, 2 * w.real * w.imag), 1 + 3j, 2, 6j), (lambda w: w / abs(w) ** 2, 1 + 3j, 0, 0.08 - 0.06j), (lambda w: complex(w.real + 0.5 * math.sin(w.real) * math.cosh(w.imag), w.imag + 0.5 * math.cos(w.real) * math.sinh(w.imag)), 1j, 1.7715, 0)]
    a("example 2, four effects", all(_near(_split(f, w), (A, B), 1e-4) for f, w, A, B in effects) and _all([(abs(2 + 4j), "4.5"), (math.degrees(cmath.phase(2 + 4j)), "63")]) and _same(effects[3][0](0.3 + 0.7j), 0.3 + 0.7j + 0.5 * cmath.sin(0.3 + 0.7j)), says="this effect is $$z+\\tfrac12\\sin z$$")
    turned = lambda deg: e(1j * math.radians(deg))  # noqa: E731
    bad = 1 - 0.2 * turned(60) ** 2
    a("example 3, the van", _all([(abs(1 - 0.2 * turned(10) ** 2), "0.81"), (abs(bad), "1.11")]) and 8.5 < abs(bad) ** 20 < 9 and 0.011 < 0.8 ** 20 < 0.012 and _same(bad, 1.1 - 0.173j, 1e-3), says="after twenty rounds almost nine times as much")

    f1 = lambda w: w * w + 3 * w  # noqa: E731
    g1 = lambda w: w * w.conjugate()  # noqa: E731
    a(1, _near([ask(f1, 1 + 2j, 0.1), ask(f1, 1 + 2j, 0.1j), (5 + 4j) * (0.02 - 0.01j), ask(g1, 1 + 2j, 0.1), ask(g1, 1 + 2j, 0.1j)], [5.1 + 4j, 5 + 4.1j, 0.14 + 0.03j, 2.1, -4.1j]), says="(a) 5.1 + 4i and 5 + 4.1i, both go to 5 + 4i. (b) 0.14 + 0.03i. (c) 2.1 and −4.1i, no slope.")
    two = [(lambda w: w ** 3 - 2j * w, 1 + 1j, 4j), (lambda w: 1 / (w - 1j), 2 + 1j, -0.25), (lambda w: e(2j * w), pi / 4 + 1j, -2 * math.exp(-2)), (lambda w: w / (w * w + 1), 1 + 1j, -0.44 + 0.08j)]
    a(2, all(_near(_split(f, w), (s, 0), 1e-6) for f, w, s in two) and _all([(-2 * math.exp(-2), "−0.271")]), says="(a) 4i. (b) −0.25. (c) −0.271. (d) −0.44 + 0.08i; no slope at i and −i.")
    spots = (0.7 - 0.4j, -1.2 + 0.9j, 2 + 2j)
    three = [lambda w: complex(w.real ** 2 - w.imag ** 2 + w.real, 2 * w.real * w.imag + w.imag), lambda w: complex(w.real + w.imag, w.real - w.imag), lambda w: math.exp(-w.imag) * complex(math.cos(w.real), math.sin(w.real)), egg, lambda w: complex(3, w.real)]
    fits = [[abs(_split(f, w)[1]) < 1e-6 for w in spots] for f in three]
    a(3, fits == [[True] * 3, [False] * 3, [True] * 3, [False, False, True], [False] * 3] and all(_same(three[0](w), w * w + w) and _same(three[1](w), (1 + 1j) * w.conjugate()) and _same(three[2](w), e(1j * w)) for w in spots), says="(a) everywhere, z² + z. (b) nowhere. (c) everywhere, $$e^{iz}$$. (d) only on the line x = y. (e) nowhere.")
    a(4, _near([1j * (3 - 2j), (3 - 2j) * (-1 + 1j), 1 / (3 - 2j), -1j * (3 - 2j)], [2 + 3j, -1 + 5j, 0.231 + 0.154j, -2 - 3j], 1e-3) and close(0.01 * abs(3 - 2j) ** 2, 0.13), says="(a) 2 + 3i. (b) −1 + 5i. (c) 0.13 square millimetres. (d) 0.231 + 0.154i. (e) −2 − 3i.")
    five = [(lambda w: w * w.real, lambda w: w / 2), (lambda w: w.conjugate() * w * w, lambda w: w * w), (lambda w: 1 / (w * w + 4), lambda w: 0), (lambda w: e(w.conjugate()), lambda w: e(w.conjugate())), (lambda w: w * w + w.conjugate() ** 2, lambda w: 2 * w.conjugate())]
    a(5, all(_same(_split(f, w)[1], B(w), 1e-5) for f, B in five for w in spots) and _same((1e-9j - 1) ** 0.5, 1j, 1e-6) and _same((-1e-9j - 1) ** 0.5, -1j, 1e-6), says="(a), (b), (e) only at 0. (c) everywhere but ±2i. (d) nowhere. (f) everywhere but on the cut and at 0.")
    A, B = (1.012 + 0.006j + 0.996 - 0.002j) / 2, (1.012 + 0.006j - 0.996 + 0.002j) / 2
    stretch = {th: abs(A + B * e(-2j * math.radians(th))) for th in range(180)}
    a(6, _near([A, B], [1.004 + 0.002j, 0.008 + 0.004j]) and _all([(abs(A) + abs(B), "1.0129"), (abs(A) - abs(B), "0.9951"), (100 * abs(B) / abs(A), "0.9"), (7 * (abs(A) + abs(B)), "7.09")]) and max(stretch, key=stretch.get) == 13 and 89 < 7000 * (abs(A) + abs(B) - 1) < 91.5, says="(a) A = 1.004 + 0.002i, B = 0.008 + 0.004i. (b) +1.3 per cent at 13° north of east, −0.5 per cent at a right angle to it. (c) No, 1.3. (d) 90 m. (e) Only the part A; ±0.9 per cent remain.")
    hasty = 1.7
    h = -(0.5j * pi - 1.7j) / (1 + 1.7j)
    tops = _tops(_late(hasty, 12))
    a(7, _same(h, 0.0565 + 0.0332j, 1e-4) and _all([(1 / math.e, "0.368"), (2 * pi / (pi / 2 + h.imag), "3.92"), (math.exp(h.real * 2 * pi / (pi / 2 + h.imag)), "1.25")]) and _same(0.5j * pi + pi / 2 * e(-0.5j * pi), 0) and len(_tops(_late(0.36, 12))) == 0 and _all([(tops[k], w) for k, w in ((1, "1.34"), (3, "1.68"), (5, "2.09"))]), says="(a) c = 1/e = 0.368. (b) c = ω = π/2. (c) 4 delays. (d) 1.25. (e) About a third of the distance in each delay.")
    a(8, _same(-40 * (0.25 - 0.03j), -10 + 1.2j) and close(-4.0 / 0.10, -40) and _all([(1e6 / (2 * pi * 1.2e6), "0.13")]), says="(a) It makes the ringing die out. (b) −40 MHz; the slope is the same in all directions. (c) 10 MHz lower, 0.13 millionths of a second. (d) The ratio 0.12 of the two parts. (e) For large changes.")
    twirl = lambda w: w * e(1j * abs(w))  # noqa: E731
    A, B = _split(twirl, 1 + 0j)
    a(9, _near([A, B], [e(1j) * (1 + 0.5j), e(1j) * 0.5j], 1e-6) and _all([(abs(A) + abs(B), "1.618"), (abs(A) - abs(B), "0.618"), (math.exp(-pi), "0.043")]) and close(abs(A) ** 2 - abs(B) ** 2, 1, rel=1e-6) and _same(_split(lambda w: e((1 + 0.5j) * cmath.log(w)), 2 + 1j)[1], 0, 1e-6), says="(a) $$e^i(1+i)$$ and $$i\\,e^i$$. (b) 1.618 and 0.618, the area stays. (c) s′ = φ′ = 0. (d) A seam: once round, the size changes by the factor 0.043.")

    def farm(p, u=230 + 0j):
        for _ in range(12):
            F = u * (230 - u.conjugate()) - p * (0.5 - 0.2j)
            A, B = 230 - u.conjugate(), -u
            u += (B * F.conjugate() - A.conjugate() * F) / (abs(A) ** 2 - abs(B) ** 2)
        return u

    most = (-0.5 + math.sqrt(0.25 + 4 * (0.2 / 230) ** 2 * 115 ** 2)) / (2 * (0.2 / 230) ** 2)
    tip = complex(115, -0.2 * most / 230)
    a(10, _near([farm(7400), farm(14800)], [212.4 - 6.4j, 190.2 - 12.9j], 0.06) and _all([(abs(farm(7400)), "212.5"), (abs(farm(14800)), "191")]) and 25_400 < most < 25_500 and close(abs(tip), abs(230 - tip)) and _same(230 + ((3700 - 1480j) / -230).conjugate(), 213.9 - 6.4j, 0.06), says="(b) A = 230 − $$\\bar U$$, B = −U. (c) 213.9 − 6.4i. (d) One car yes (212.5 V), two cars no (191 V). (e) As much voltage is lost in the cable as arrives; more than about 25,500 W cannot be had.")
    A, B = (5 - 1j) / 2, (1 + 1j) / 2
    a(11, _same(A + B, 3) and _same(1j * (A - B), 1 + 2j) and _all([(2 * (abs(A) + abs(B)), "6.51"), (2 * (abs(A) - abs(B)), "3.68")]) and close(abs(A) ** 2 - abs(B) ** 2, 6), says="(a) Twice, to the right. (b) They stand at a right angle before and after. (c) $$\\lvert A\\rvert^2-\\lvert B\\rvert^2 = u_xv_y-u_yv_x$$. (d) 6.51 long and 3.68 wide.")
    a(12, all(_same(-0.5j * w * w, complex(w.real * w.imag, (w.imag ** 2 - w.real ** 2) / 2)) for w in spots), says="(a), (b), (c) East and north arrow must lie on one line and be at a right angle, so both are 0. (d) x² + y²: no. xy: yes, −iz²/2. (e) See above.")
    ring = lambda n, r: sum(e(r * e(2j * pi * k / n)) / (r * e(2j * pi * k / n)) for k in range(n)) / n  # noqa: E731
    a(13, _all([(ring(4, 1).real, "1.0083361"), (4 * ring(4, 1).real, "4.0333"), (1 / 120, "0.0083"), (math.e - 1 / math.e, "2.3504"), (2 * math.sin(1), "1.6829")]) and close(ring(8, 1).real - 1, 1 / math.factorial(9), rel=1e-3) and _same(ring(40, 5), 1, 1e-9), says="(a) The arrows $$1/h_k$$ add up to 0. (b) 1.0083 instead of 1. (c) $$c_1$$, $$c_{N+1}r^N$$, $$c_{2N+1}r^{2N}$$ and so on. (d) 0.0083 and 0.0000028. (e) The mean over the circle, and it is exactly the slope.")

    bends = {"c": lambda w: complex(max(w.real, 0), max(w.imag, 0)), "z": lambda w: w if w.real >= 0 and w.imag >= 0 else 0j, "mod": lambda w: w * max(0, 1 - 1 / abs(w))}
    a("the paper, three bends", _near(_split(bends["c"], -1 + 1j), (0.5, -0.5), 1e-6) and _near(_split(bends["c"], 1 - 1j), (0.5, 0.5), 1e-6) and _near(_split(bends["c"], 1 + 1j) + _split(bends["c"], -1 - 1j), (1, 0, 0, 0), 1e-6) and _near([ask(bends["mod"], 2 + 0j, 1e-6), ask(bends["mod"], 2 + 0j, 1e-6j)], [1, 0.5], 1e-5) and ask(bends["z"], 0j, 0.01 + 0.01j) == 1 and ask(bends["z"], 0j, -0.01) == 0, says="With b = −1 and r = 2 it keeps a step outwards as it is, and halves a step across.")
