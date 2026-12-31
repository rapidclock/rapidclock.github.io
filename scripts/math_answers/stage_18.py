"""Answer checks of Stage 18, complex analysis."""

from __future__ import annotations

import cmath
import itertools
import math

from . import close, page, rounds_to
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


# ----- 18.2 analytic functions as maps -----


def _middle(R, r, d):
    """The points p and q and the ratio k for a circle of radius r, shifted by d, in one of radius R."""
    t = (R * R + d * d - r * r) / d
    p = (t - math.sqrt(t * t - 4 * R * R)) / 2
    return p, R * R / p, p * r / (R * (p - d))


def _disc(z, a):
    """The map of the disc to itself that brings a into the middle."""
    return (z - a) / (1 - complex(a).conjugate() * z)


def _bend(u, x, y, h=1e-3):
    """u_xx + u_yy at a place."""
    return (u(x + h, y) + u(x - h, y) + u(x, y + h) + u(x, y - h) - 4 * u(x, y)) / h / h


@page(S + "analytic-functions-as-maps/")
def _(a):
    pi, e, deg = math.pi, cmath.exp, lambda z: math.degrees(cmath.phase(z))
    around = [e(2j * pi * k / 40) for k in range(40)]
    w = lambda z: (z - 2.5) / (z - 10)  # noqa: E731
    heat = lambda z: 20 + 40 * math.log(0.5 / abs(w(z))) / math.log(2)  # noqa: E731
    a("step 1 and 6, the two losses", _all([(2 * pi * 0.04 * 40 / math.log(2.5), "11.0"), (2 * pi * 0.04 * 40 / math.log(2), "14.5"), (math.log(2.5) / math.log(2), "1.32"), (60 * pi * 1.6 / math.log(2), "435"), (60 * pi * 1.6 / math.log(2.5), "329")]) and 495 < 4.8 * 60 * pi * 1.6 * (1 / math.log(2) - 1 / math.log(2.5)) < 515, says="With thirty metres that is 435 watts instead of 329.")
    pairs = {"z^2": (lambda x, y: x * x - y * y, lambda x, y: 2 * x * y), "e^z": (lambda x, y: math.exp(x) * math.cos(y), lambda x, y: math.exp(x) * math.sin(y)), "ln z": (lambda x, y: math.log(math.hypot(x, y)), lambda x, y: math.atan2(y, x))}
    a("step 2, two solutions each", all(abs(_bend(u, 0.7, 0.4)) < 1e-4 and abs(_bend(v, 0.7, 0.4)) < 1e-4 for u, v in pairs.values()), says="The real part of f obeys Laplace's equation.")
    a("step 5, both circles", all(close(abs(w(5 * t)), 0.5) and close(abs(w(2 + 2 * t)), 0.25) for t in around) and _all([(abs(5j - 2.5), "5.59"), (abs(5j - 10), "11.18"), (abs(0.5 + 4j), "4.03"), (abs(-7 + 4j), "8.06"), (abs(-0.5 + 2j), "2.06"), (abs(-8 + 2j), "8.25")]) and _middle(5, 2, 2)[:2] == (2.5, 10), says="p = 2.5 and q = 10")
    a("step 6, places in the wool", _all([(heat(4.5), "38.4"), (heat(-2.5), "32.9")]), says="it is 38.4 degrees. In the middle of the thick side, at −2.5, it is 32.9 degrees.")
    flow = lambda z: abs(-7.5 / (z - 10) ** 2 / w(z))  # noqa: E731
    a("step 7, nine to one", close(flow(5) / flow(-5), 9) and close(abs(w(2)), 0.0625) and _all([(7.5 / 225, "0.033"), (7.5 / 25, "0.30")]), says="the flow is 9 times as strong as at the thick side")
    a("the formula for k", all(close(_middle(R, r, d)[2] + 1 / _middle(R, r, d)[2], (R * R + r * r - d * d) / (R * r)) for R, r, d in ((5, 2, 2), (9, 2, 5), (7, 1, 3), (10, 6, 3.5))), says="For Dara's pipe the right side is")
    f, jac = (lambda z: z**3 + e(z)), abs(3 * (0.6 + 0.3j) ** 2 + e(0.6 + 0.3j)) ** 2
    hill = lambda p, q: math.sin(p) * q * q  # noqa: E731
    img = f(0.6 + 0.3j)
    a("the map in second derivatives", close(_bend(lambda x, y: hill(f(complex(x, y)).real, f(complex(x, y)).imag), 0.6, 0.3), jac * _bend(hill, img.real, img.imag), rel=1e-3), says="its strength on each square centimetre gets the factor")
    wind = lambda z: abs(1 - 9 / z**2)  # noqa: E731
    a("example 1, the wind gauge", _all([(wind(-4.5), "0.56"), (wind(4.5 * e(1.25j * pi)), "1.09"), (wind(-4.5j), "1.44"), (9 / 4.5**2, "0.444"), (math.sqrt(90), "9.5"), (1.4444**3, "3.0"), (math.degrees(math.acos(0.2222)) / 2, "38.6")]) and all(abs((3 * t + 9 / (3 * t)).imag) < 1e-12 for t in around), says="The arm would have to be 6.5 metres long")
    v = lambda z, c=24: (z + 1j * c) / (z - 1j * c)  # noqa: E731
    part = sum(48 / (x * x + 576) * 0.01 for x in [-24 + 0.01 * (k + 0.5) for k in range(4800)]) / 2 / pi
    a("example 2, the pipe under the snow", all(close(abs(v(-26j + 10 * t)), 0.2) for t in around) and all(close(abs(v(x)), 1) for x in (-50, 3, 80)) and _all([(2 * pi * 1.5 * 40 / math.log(5), "234"), (math.hypot(75, 10), "75.7"), (math.hypot(75, 20), "77.6"), (part, "0.500"), (abs(10 - 2j), "10.20"), (abs(10 - 50j), "50.99")]), says="c = 24, and")
    see = lambda y: (y * 1j - 60) / (y * 1j + 60)  # noqa: E731
    share = lambda lo, hi: (math.degrees(math.atan(hi / 60)) - math.degrees(math.atan(lo / 60))) / 180  # noqa: E731
    raw = lambda lo, hi: (deg(see(hi)) - deg(see(lo))) / 360  # noqa: E731
    a("example 3, the well and the seam", _all([(deg(see(60)), "90.0"), (deg(see(-20)), "-143.1"), (100 * raw(-20, 60), "65"), (100 * share(-20, 60), "35"), (100 * raw(-1, 1), "98.9"), (100 * share(-1, 1), "1.1"), (100 * raw(-20, 20), "79.5"), (100 * share(-20, 20), "20.5"), (100 * raw(-60, 60), "50"), (100 * share(-60, 60), "50")]) and _same(see(-20), -0.8 - 0.6j), says="Here this is (45° + 18.4°)/180° = **35 per cent**.")
    cube = lambda z: z**3 - 3 * z  # noqa: E731
    a(1, _all([(abs(2 + 2j), "2.83"), (deg(2 + 2j), "45.0"), (cube(1.1), "-1.969")]) and _same(cube(1 + 0.1j), -2.03 - 0.001j), says="(a) 30°, 2.83 times, turned by 45°. (b) 60° and 90°. (c) At 1 and −1, angles are doubled. (d) Nowhere.")
    half = lambda z: (z - 1j) / (z + 1j)  # noqa: E731
    a(2, _near([half(z) for z in (0, 1, -1, 1j)], [-1, -1j, 1j, 0], 1e-12) and all(_same(half(1j * (1 + t) / (1 - t)), t) for t in (0.3j, -0.5, 0.2 - 0.7j)) and abs(half(2 + 3j)) < 1 < abs(half(2 - 3j)), says="(a) −1, −i, i, 0, and nearly 1. (b) The circle with the radius 1. (c) The inside, the outside. (d) $$z = i\\,\\tfrac{1+w}{1-w}$$.")
    spots = (1 + 1j, 0.4 - 0.7j, -1.2 + 0.3j)
    a(3, all(_same(z * z + 4j * z, complex(z.real**2 - z.imag**2 - 4 * z.imag, 2 * z.real * z.imag + 4 * z.real)) and _same(e(-z), complex(math.exp(-z.real) * math.cos(z.imag), -math.exp(-z.real) * math.sin(z.imag))) and _same(z**3, complex(z.real**3 - 3 * z.real * z.imag**2, 3 * z.real**2 * z.imag - z.imag**3)) for z in spots) and close(_bend(lambda x, y: x * x + y * y, 1, 2), 4, rel=1e-5), says="(a) z² + 4iz. (b) No. (c) $$e^{-z}$$. (d) z³. (e) 2 ln z, but the partner 2θ has a seam.")
    a(4, all(close(abs(1 / (3 + 2 * t) - 0.6), 0.4) for t in around) and _same(1 / (3 + 2j), 0.2308 - 0.1538j, 1e-4) and close(1 / 0.6, 5 / 3), says="(a) 1 and 0.2. (b) Centre 0.6, radius 0.4. (c) To 1/3; 5/3 goes to the new centre. (d) 315° of the 360°, the part round 1, because one over z enlarges what is near 0.")
    p, q, k = _middle(9, 2, 5)
    a(5, _near([p, q, k], [5.4, 15, 3], 1e-9) and _all([(math.log(4.5) / math.log(3), "1.369")]), says="(a) 2 and 12. (b) 5.4 and 15. (c) 3. (d) 37 %.")
    k = _middle(5, 1.5, 1.5)[2]
    ohms, least = 50 * math.log(k) / math.log(5 / 1.5), math.exp(0.98 * math.log(5 / 1.5))
    a(6, close(k, 3) and _all([(ohms, "45.6"), (100 * (50 - ohms) / (50 + ohms), "4.6"), (least, "3.254"), (math.sqrt(27.25 - 7.5 * (least + 1 / least)), "0.73")]), says="(b) 45.6 ohms. (c) 4.6 %. (d) 0.73 mm.")
    a(7, close(2 * 1 / 4, 0.5) and close(2 * 0.25 / 4, 0.125) and close(2 * (0.5 / 4) ** (-1 / 3), 4) and close(2 * (0.0625 / 4) ** (-1 / 3), 8) and close(180 / 270, 2 / 3) and close(180 / 360 - 1, -0.5), says="(a) In proportion to r. (b) 0.5 and 0.125 m/s. (c) $$z^{2/3}$$, as $$r^{-1/3}$$. (d) 4 and 8 m/s. (e) $$r^{\\pi/\\alpha-1}$$; as $$1/\\sqrt r$$, without limit.")
    under = lambda x: 3 * math.acos(x / 10) / pi  # noqa: E731
    lift = lambda x, b=10: 3 / pi / math.sqrt(x * x - b * b)  # noqa: E731
    a(8, _near([under(0), under(5), under(-5)], [1.5, 1, 2], 1e-9) and _all([(math.sqrt(100 + 9 / pi**2), "10.045"), (math.sqrt(400 + 9 / pi**2) - 20, "0.023"), (3 / pi, "0.955")]) and close(lift(math.sqrt(100 + 9 / pi**2)), 1) and close((10 * cmath.cos(1e-6 + 0.7j) - 10 * cmath.cos(0.7j)).imag / 1e-6 / -10, math.sinh(0.7), rel=1e-4), says="(a) The foot; the meadow; the ground below the river. (b) 1.5, 2 and 1 metres. (d) On a strip of 5 centimetres at the foot, there. (e) The craters move to its edge.")
    a(9, all(close(abs(_disc(t, 0.3 - 0.5j)), 1) for t in around) and _all([(_disc(0.9, 0.6).real, "0.652"), (_disc(-0.6, 0.6).real, "-0.882"), (1 / 0.64, "1.56"), (_disc(0.5, -0.6).real, "0.846")]) and _same(_disc(_disc(0.3 + 0.4j, 0.6), -0.6), 0.3 + 0.4j), says="(b) To −0.6, 0, 0.652 and −0.882. (c) 1.56 and 0.64. (d) At 0.846. (e) A tap on the person who was in the middle at first, now at −0.6.")
    a(10, close(abs(1 - 9 / (3j) ** 2), 2) and abs(_bend(lambda x, y: 1 / math.hypot(x, y), 1, 1)) > 0.1 and abs(_bend(lambda x, y: math.log(abs(w(complex(x, y)))), 1, 3)) < 1e-4, says="Yes: (a), (c), (e) with the same total source, (f) if it is nearly flat. No: (b), (d).")
    A, B, C, D, E = 7 + 1j, 5 + 5j, 2 + 6j, -1 - 3j, -3 + 2j
    stone = lambda z: (z - A) * (B - C) / ((z - C) * (B - A))  # noqa: E731
    tilt = abs((stone(E + 1e-6) - stone(E)) / 1e-6)
    a(11, _near([stone(A), stone(B), stone(D)], [0, 1, -2 / 3], 1e-12) and _same(stone(E), -1.110 - 0.012j, 6e-4) and _all([(tilt, "0.122"), (abs(stone(E).imag) / tilt, "0.10"), (abs(E - 2 - 1j), "5.099")]) and all(close(abs(z - 2 - 1j), 5) for z in (A, B, C, D)), says="(c) w = −2/3, yes. (d) w = −1.110 − 0.012i, about 10 centimetres.")
    fall = lambda t: deg(_disc(1j, t)) / 180  # noqa: E731
    a(12, _same(_disc(1j, 0.6), (-15 + 8j) / 17) and _all([(100 * fall(0.6), "84.4"), (100 * fall(0.9), "96.7"), (deg(_disc(1j, 0.6)), "151.9"), (deg(_disc(1j, 0.9)), "174.0")]) and close(fall(0), 0.5), says="(b) ½ and s. (c) To (−15 ± 8i)/17. (d) 84.4 % and 96.7 %. (e) The temperature at each place.")
    best = math.exp(math.log(2.5) / 1.05)
    a(13, _near([_middle(5, 2, 2)[2], _middle(18, 5, 7)[2], _middle(14, 3, 10)[2]], [2, 3, 2], 1e-9) and _all([(math.sqrt(21 * math.log(2.5) * (1 - 1 / 1.05)), "0.96"), (math.sqrt(29 - 10 * (best + 1 / best)), "0.94"), (best, "2.393"), (math.log(2.5) - 4 / 21, "0.726")]), says="(b) The first and the third. (d) 0.96 cm by the rule, 0.94 cm exactly.")

    def twist(factor):
        L = math.log(factor)
        move = L / (1 - 1j * L / 2 / pi)
        return math.exp(move.real), math.degrees(move.imag)

    lens = sum(4 * (x * x + y * y) for x in [k / 100 + 0.005 for k in range(-100, 100)] for y in [k / 100 + 0.005 for k in range(-100, 100)]) / 1e4 / 2
    a("the paper, ship and nurse", _all([(twist(227)[0], "22.4"), (twist(227)[1], "153.8"), (twist(6.5)[0], "5.58"), (twist(6.5)[1], "29.3")]) and close(lens, 16 / 3, rel=1e-3) and _near([(1 + 1j) ** 2, (1 - 1j) ** 2, (1 + 0.4j) ** 2], [2j, -2j, 0.84 + 0.8j], 1e-12), says="5.58 times smaller, turned by 29.3°.")


# ----- 18.3 integrals along a path -----


def _turns(p, corners, closed=True):
    """How many full turns somebody at p makes while a friend walks along the corners."""
    ends = corners[1:] + corners[:1] if closed else corners[1:]
    return sum(cmath.phase((b - p) / (a - p)) for a, b in zip(corners, ends)) / 2 / math.pi


def _walk(f, way, n=2000):
    """The integral of f along way(t), t from 0 to 1, by midpoints."""
    spots = [way(k / 2 / n) for k in range(2 * n + 1)]
    return sum(f(spots[2 * k + 1]) * (spots[2 * k + 2] - spots[2 * k]) for k in range(n))


def _inside(corners):
    """The area inside straight sides, positive if it is on the left."""
    return sum((a.conjugate() * b).imag for a, b in zip(corners, corners[1:] + corners[:1])) / 2


def _short(d):
    """An angle in degrees, brought to between -180 and 180."""
    return (d + 180) % 360 - 180


@page(S + "integrals-along-a-path/")
def _(a):
    pi, e = math.pi, cmath.exp
    deg = lambda z: math.degrees(cmath.phase(z))  # noqa: E731
    bar = lambda z: z.conjugate()  # noqa: E731
    line = lambda p, q: (lambda t: p + t * (q - p))  # noqa: E731
    circle = lambda r, m=0: (lambda t: m + r * e(2j * pi * t))  # noqa: E731
    steps = lambda p, c: [deg((v - p) / (u - p)) for u, v in zip(c, c[1:] + c[:1])]  # noqa: E731
    zone = [-3 - 2j, 4 - 2j, 4 + 3j, 2 + 3j, 2 - 1j, -1 - 1j, -1 + 3j, -3 + 3j]
    a("step 1, the zone", _near(steps(0, zone), [119.7, 63.4, 19.4, -82.9, -108.4, -116.6, 26.6, 78.7], 0.06) and _near(steps(3, zone), [98.1, 135.0, 36.9, 116.6, -31.0, -50.9, 10.3, 45.0], 0.06) and _near([_turns(0, zone), _turns(3, zone)], [0, 1], 1e-9) and _same((4 - 2j) / (-3 - 2j), (-8 + 14j) / 13), says="Its angle is 119.7°.")
    star = [1j * e(4j * pi * k / 5) for k in range(5)]
    a("the visual, a star", close(_turns(0, star), 2) and close(_turns(0.7j, star), 1), says="In its middle the winding number is 2.")
    corner = lambda f, p, q, r: _walk(f, line(p, q)) + _walk(f, line(q, r))  # noqa: E731
    a("step 3, two ways", _same(_walk(lambda z: z * z, line(0, 1 + 1j)), (-2 + 2j) / 3) and _same(corner(lambda z: z * z, 0, 1, 1 + 1j), (-2 + 2j) / 3) and _same(_walk(bar, line(0, 1 + 1j)), 1) and _same(corner(bar, 0, 1, 1 + 1j), 1 + 1j), says="Two ways, two results. The difference is i.")
    egg = lambda t: 0.5 + 2 * e(2j * pi * t) + 0.5j * math.sin(4 * pi * t)  # noqa: E731
    a("step 4, the powers", all(_same(_walk(lambda z, n=n: z**n, egg), 2j * pi if n == -1 else 0, 1e-4) for n in (-3, -2, -1, 0, 1, 2)), says="| 1/z | 2πi |")
    a("step 6, the bound", _all([(200 * pi / 9999, "0.063")]) and abs(_walk(lambda z: 1 / (z * z + 1), circle(100))) <= 200 * pi / 9999, says="For R = 100 that is 0.063")
    f = lambda z: z**3 - 2j * bar(z) + 1  # noqa: E731
    work = sum((bar(f(z)) * bar(h)).real for z, h in [(egg((k + 0.5) / 2000), egg((k + 1) / 2000) - egg(k / 2000)) for k in range(2000)])
    flow = sum((bar(f(z)) * bar(-1j * h)).real for z, h in [(egg((k + 0.5) / 2000), egg((k + 1) / 2000) - egg(k / 2000)) for k in range(2000)])
    a("two real integrals", _same(_walk(f, egg), complex(work, flow), 1e-3), says="Then the real part is its work along the path.")
    foot = lambda z: z.real - math.sqrt(400 - z.imag**2)  # noqa: E731

    def wheel(corners, s, n=1500):
        total, spots = 0, [p + (q - p) * k / n for p, q in zip(corners, corners[1:] + corners[:1]) for k in range(n)] + corners[:1]
        for p, q in zip(spots, spots[1:]):
            u = ((p + q) / 2 - foot((p + q) / 2)) / 20
            total += ((foot(q) + s * (q - foot(q)) / 20 - foot(p) - s * (p - foot(p)) / 20) / u).imag
        return total

    card = [10, 16, 16 + 12j, 10 + 12j]
    phi = math.asin(0.6)
    a("example 1, the small wheel", close(wheel(card, 0), 3.6, rel=1e-5) and close(wheel(card, 7), 3.6, rel=1e-5) and close(20 * wheel([11 + 2j, 17 + 5j, 9 + 11j], 5), _inside([11 + 2j, 17 + 5j, 9 + 11j]), rel=1e-4) and _all([(20 * (phi - math.sin(2 * phi) / 2) / 2, "1.64"), (phi, "0.64"), (1.85 * 20, "37")]), says="The meadow has **37 hectares**.")
    corks = {2: -1 + 4j, 2j: -2 - 3j, -2: 5 - 4j, -2j: 6 + 3j}
    parts = [bar(v) * 1j * z for z, v in corks.items()]
    total = sum(parts) * pi / 2
    field = lambda z: 2 + (total / (2j * pi)) / z  # noqa: E731
    a("example 2, the corks", _near(parts, [8 - 2j, 4 - 6j, 8 - 10j, 12 - 6j], 1e-12) and _all([(total.real, "50.3"), (-total.imag, "37.7"), (total.real / 4 / pi, "4"), (-total.imag / 4 / pi, "3"), (-total.imag / 100 * 0.2 * 1000, "75")]) and all(_same(field(z), bar(v)) for z, v in corks.items()) and _same(_walk(field, circle(2, 5)), 0, 1e-4) and all(abs(sum(z / (z - d) for z in corks) / 4 - 1) < 0.004 for d in (0.5, 0.5j, 0.35 + 0.35j)), says="so **75 litres per second**. A torrent.")
    park, play = [0, 10, 10 + 8j, 8j], [3 + 2j, 7 + 2j, 7 + 5j, 3 + 5j]
    a("example 3, the playground", close(_turns(5 + 3j, park) + _turns(5 + 3j, play), 2) and abs(_turns(5 + 3j, park) + _turns(5 + 3j, play[::-1])) < 1e-9 and close(_inside(park) + _inside(play), 92) and close(_inside(park) + _inside(play[::-1]), 68), says="and the area is 80 − 12 = 68")
    a(1, _same(_walk(lambda z: z, line(0, 2 + 1j)), 1.5 + 2j) and _same(corner(lambda z: z, 0, 2, 2 + 1j), 1.5 + 2j) and _same(_walk(bar, line(0, 2 + 1j)), 2.5) and _same(corner(bar, 0, 2, 2 + 1j), 2.5 + 2j), says="(a), (b) 1.5 + 2i. (c) 2.5 and 2.5 + 2i. (d) 2i, a triangle with the area 1.")
    a(2, all(_same(_walk(g, circle(r)), v[i], 1e-4) for g, v in ((lambda z: z, (0, 0)), (lambda z: 1 / z, (2j * pi, 2j * pi)), (bar, (2j * pi, 18j * pi)), (lambda z: 1 / z**2, (0, 0)), (lambda z: abs(z) ** 2, (0, 0))) for i, r in enumerate((1, 3))), says="(a) 0, 0. (b) 2πi, 2πi. (c) 2πi, 18πi. (d) 0, 0. (e) 0, 0.")
    four = [1, 1 + 2j, -2 + 1j, -1 - 2j]
    a(3, _near(steps(0, four), [63.4, 90, 90, 116.6], 0.06) and _near(steps(4, four), [-33.7, 24.2, 31.3, -21.8], 0.06) and close(_turns(0, four), 1) and abs(_turns(4, four)) < 1e-9, says="(a) 63.4°, 90°, 90°, 116.6°. (b) Yes. (c) The sum is 0. (d) 116.6°.")
    house, bow = [1, 5 + 1j, 6 + 4j, 2 + 5j], [0, 4, 3j, 4 + 3j]
    a(4, close(_inside(house), 16) and _near([2 * _inside([0, p, q]) for p, q in zip(house, house[1:] + house[:1])], [1, 14, 22, -5], 1e-9) and _inside(bow) == 0 and _same(_walk(bar, line(1 + 2j, 4 - 1j)), (1 - 2j + 4 + 1j) * (3 - 3j) / 2), says="(b) 16. (c) 0. (d) A loop does not feel a shift, but rounding does; subtract the first corner first.")
    arch = lambda r: (lambda t: r * e(1j * pi * t))  # noqa: E731
    a(5, _all([(10 * pi / 96, "0.327"), (100 * pi / 9996, "0.0314")]) and abs(_walk(lambda z: 1 / (z * z + 4), arch(10))) < 0.327 and _same(_walk(lambda z: 1 / z, arch(7)), 1j * pi, 1e-5) and all(abs(e(1j * arch(5)(k / 20))) <= 1 for k in range(21)) and close(abs(e(1j * -5j)), math.exp(5)), says="(a) πR, and R² − 4. (b) 0.327 and 0.0314. (c) At most 1; up to $$e^R$$. (d) The bound is π and the value πi.")
    crank = [5, 3 + 4j, -3 + 4j, -5, -3 - 4j, 4 - 3j]
    a(6, _near(steps(0, crank), [53.1, 73.7, 53.1, 53.1, 90, 36.9], 0.06) and _near(steps(0, [z + 6 for z in crank]), [24.0, 29.2, -53.1, -53.1, 36.4, 16.7], 0.06) and close(_turns(0, crank), 1) and abs(_turns(0, [z + 6 for z in crank])) < 1e-9 and _near(steps(0, [5, 3 + 4j, 4 - 3j]), [53.1, -90, 36.9], 0.06) and 5 / 2 * 60 == 150, says="(a) One round. (b) 0. (c) Below 150 a minute. (d) 0; subtract the middle of the circle.")
    loop, delta = [90, 112, 135, 158, 0, 22, 45, 68, 90], [90, 68, 45, 22, 0, 158, 135, 112, 90]
    bends = lambda list_: sum(_short(2 * (q - p)) / 2 for p, q in zip(list_, list_[1:]))  # noqa: E731
    a(7, bends(loop) == 180 and bends(delta) == -180, says="(a) +180°. (b) −180°. (c) A ridge has no arrow; take $$e^{2i\\varphi}$$. (d) 0. (e) They are equal.")
    rounds = lambda list_: [_short(q - p) for p, q in zip(list_, list_[1:] + list_[:1])]  # noqa: E731
    a(8, _short(-160 - 170) == 30 and _all([(30 / 3.6, "8.3")]) and rounds([20, 90, 60, -10]) == [70, -30, -70, 30] and rounds([10, 100, -160, -70]) == [90, 100, 90, 80], says="(a) +30°, 8.3 m, less than 50 m per pixel. (b) 0. (c) 360°. (d) They differ by 100 m. (e) A steep wall or noise; cut lines that must not be crossed.")
    beat, high = [50 + 5j, 120 + 10j, 120 + 80j, 90 + 120j, 50 + 95j], [50 + 5j, 120 + 10j, 120 + 120j, 90 + 160j, 50 + 135j]
    joule = 0.000133
    a(9, _inside(beat) == 6775 and _inside(high) == 9575 and _all([(6775 * joule, "0.90"), (6775 * joule * 70 / 60, "1.05"), (2800 * joule, "0.37"), (100 * 2800 / 6775, "41")]), says="(b) 0.90 J. (c) 1.05 W. (d) 0.37 J, 41 % more. (e) It is an engine and not a pump.")
    turn = lambda way: sum(deg(v / u) for u, v in zip([q - p for p, q in zip(way, way[1:] + way[:1])], [q - p for p, q in zip(way[1:] + way[:1], way[2:] + way[:2])]))  # noqa: E731
    room = [0, 4, 4 + 2j, 6 + 2j, 6 + 5j, 5j]
    a(10, close(turn(room), 360) and close(turn(room[::-1]), -360) and close(turn([0, 5, 6 + 3j, 2 + 1j, 5j]), 360) and abs(turn([0, 4, 3j, 4 + 3j])) < 1e-9, says="(a) +360° or −360°. (b) −360°: a block; +360°: the outer wall. (c) After −360°; leave the block. (d) 360°. (e) 0.")
    poly = lambda z: 3 - 2 * z + z**3 + 5 * z**4  # noqa: E731
    mean = lambda n, places: sum(poly(e(2j * pi * k / places)) * e(-2j * pi * k * n / places) for k in range(places)) / places  # noqa: E731
    a(11, _near([mean(0, 4), mean(0, 5), mean(1, 5), mean(3, 5), mean(4, 5)], [8, 3, -2, 1, 5], 1e-9) and _same(_walk(lambda z: poly(z) / z**4, circle(1)), 2j * pi, 1e-4) and _near([poly(1), poly(1j), poly(-1)], [7, 8 - 3j, 9], 1e-12), says="(a) 2πi · cₙ. (b) The mean of p(z)/zⁿ. (d) 8 and 3. (e) The field had only a constant and a part with 1/z.")
    small = [z * 0.01 + 0.4 + 0.3j for z in (0, 1, 1 + 1j, 1j)]
    g = lambda z: (2 - 1j) * z + (0.5 + 3j) * bar(z) + 7  # noqa: E731
    ring = sum(_walk(g, line(p, q), 20) for p, q in zip(small, small[1:] + small[:1]))
    a(12, _same(ring, 2j * (0.5 + 3j) * 1e-4, 1e-12) and _same(_walk(lambda z: abs(z) ** 2, circle(1, 1)), 2j * pi, 1e-4), says="(a) 2iBS. (b) 0. (c) Inner sides cancel. (d) 2πi both ways.")
    pull = lambda word, nail: [c for c in word if c.lower() != nail]  # noqa: E731

    def free(word):
        rest = []
        for c in word:
            if rest and rest[-1] == c.swapcase():
                rest.pop()
            else:
                rest.append(c)
        return not rest

    a(13, not free("AB") and not free("ABab") and free(pull("ABab", "a")) and free(pull("ABab", "b")) and not free(pull("AB", "a")), says="(a) AB still hangs; A B A⁻¹ B⁻¹ falls in both cases. (b) Nothing in the word cancels. (c) 0 and 0. (d) 0 and 0: the integral does not feel the order.")
    wall = [e(1j * math.radians(45 + 270 * k / 900)) for k in range(901)]
    part = lambda z: _turns(z, wall, closed=False)  # noqa: E731
    a("the paper, a wall with a gap", _near([part(0), part(0.5), part(2), part(-2), part(math.sqrt(0.5) - 1e-6), part(math.sqrt(0.5) + 1e-6)], [0.75, 0.591, 0.159, -0.081, 0.5, 0.5], 6e-4) and _all([(2 * math.degrees(math.atan2(0.70711, 0.20711)), "147.3"), (2 * math.degrees(math.atan2(0.70711, 1.29289)), "57.4"), (2 * math.degrees(math.atan2(0.70711, 2.70711)), "29.3")]), says="One half, on both sides.")
    a("the paper, speeds and the lost angle", _all([(1000**0.94 / 10, "66"), (1000**0.43 / 10, "1.9"), (math.degrees(math.atan(14 / -8)), "-60.3"), (18.88 + 1.67 + 9.22 + 0.12, "29.9")]), says="the arctangent of −1.75 is −60.3°")


# ----- 18.4 Cauchy's theorem -----


def _road(f, start, end, n=400):
    """The integral of f on the straight road from start to end, by two Gauss points in each of n steps."""
    h, g = (end - start) / n, 0.5 / math.sqrt(3)
    return sum(f(start + (k + 0.5 - g) * h) + f(start + (k + 0.5 + g) * h) for k in range(n)) * h / 2


def _swing(z):
    return cmath.exp(1j * z * z)


@page(S + "cauchys-theorem/")
def _(a):
    pi, e = math.pi, cmath.exp
    ring = lambda m, r=0.5: (lambda t: m + r * e(2j * pi * t))  # noqa: E731
    tree = math.sqrt(pi / 8) * (1 + 1j)
    place = lambda s: 10 * _road(_swing, 0, s / 10, 60 * s // 10)  # noqa: E731
    rest = lambda T: _road(_swing, T, T + 7 * e(0.25j * pi))  # noqa: E731
    walk = {40: (5.94, 7.47), 50: (6.11, 5.28), 60: (5.44, 6.38), 80: (6.84, 6.02), 100: (6.01, 5.84)}
    a("the walk", all(_same(place(s), complex(*v), 0.008) for s, v in walk.items()) and close(abs(place(100) - 10 * tree), 0.5, abs_=0.005) and close(50 / 5000, 0.01), says="*five kilometres* of path.")
    a("step 4, two nails", _same(_walk(lambda z: 1 / (z - 1) + 3 / (z + 2), ring(0, 5)), 8j * pi, 1e-4), says="So the loop brings 8πi.")
    a("step 5, the tree", _same(rest(0), tree) and _all([(tree.real, "0.6267"), (10 * tree.real, "6.27")]) and all(abs(_road(_swing, R, R * (1 + 1j))) < 1 / 2 / R for R in (1, 2, 4, 8)), says="The tree stands **6.27 metres to the east and 6.27 metres to the north**")
    s = [4 * pi * d / 25 for d in (1, 2, 3)]
    a("example 1, the dish", _near(s, [0.50, 1.01, 1.51], 0.005) and _near([100 * math.exp(-v * v) for v in s], [78, 36, 10], 0.5) and _same(_road(lambda x: math.exp(-x * x / 2 / s[0] ** 2) * e(1j * x), -5, 5) / s[0] / math.sqrt(2 * pi), math.exp(-s[0] ** 2 / 2), 1e-9) and close(4 * pi * 3 / 75, s[0]) and _all([(s[0], "0.503"), (math.exp(-s[0] ** 2 / 2), "0.88")]), says="**One fifth of the signal is gone**")
    k = pi / 0.125 * (1 / 2000 + 1 / 3000)
    full = 2 * tree
    power = lambda y: abs(rest(y * math.sqrt(k)) / full if y >= 0 else 1 - rest(-y * math.sqrt(k)) / full) ** 2  # noqa: E731
    a("example 2, the angle", _all([(1 / math.sqrt(k), "6.91"), (k, "0.02094"), (100 * k, "2.09"), (math.degrees(100 * k), "120"), (50 * (1 / 2000 + 1 / 3000), "0.0417"), (10 * math.sqrt(k), "1.447")]), says="**Answer:** 120°; t = y/6.91.")
    a("example 2, no hill", _all([(full.real, "1.253"), (abs(full), "1.772")]), says="with the size 1.772.")
    a("example 2, it touches", close(power(0), 0.25), says="Half of the sum, a quarter of the power.")
    T = 10 * math.sqrt(k)
    a("example 2, higher", _all([(1 / 2 / 1.447, "0.3455"), (1 / 2 / T / abs(full), "0.195"), (100 * (1 / 2 / T / abs(full)) ** 2, "3.8"), (100 * power(10), "3.3")]), says="At most 3.8 per cent of the power.")
    a("example 2, lower", _same(rest(T), -0.302 - 0.108j, 0.0006) and _all([(abs(full - rest(T)), "2.067"), (100 * power(-10), "136")]), says="**Answer:** 136 per cent of the power.")
    a("example 2, the advice", close(power(-6.7), 1, abs_=0.01) and _all([(100 * power(-7.35), "109"), (math.sqrt(pi / k), "12.2"), (0.6 * math.sqrt(pi / k), "7.35")]), says="about 7 metres above the hill")
    lamp = lambda c: _road(lambda u: 1 / (1 + (u + 1j * c) ** 2), -400, 400, 40000) + 2 / 400  # noqa: E731
    a("example 3, the lamp", _near([lamp(c).real for c in (0, 0.5, 1.1, 2)], [pi, pi, 0, 0], 2e-4), says="| 1.1 | 0.0000 |")

    two = ring(0, 2)
    a(1, _near([abs(_walk(f, two)) for f in (lambda z: e(z) * cmath.cos(z), lambda z: 1 / (z - 3), lambda z: 1 / (z * z + 1), lambda z: e(1 / (z - 4)))], [0] * 4, 1e-4) and _same(_walk(lambda z: z.conjugate(), two), 8j * pi, 1e-4) and _same(_walk(lambda z: 1 / (z * z + 1), ring(1j)), pi, 1e-4), says="(a) 0. (b) 0. (c) 8πi. (d) 0, but the theorem does not say so. (e) 0.")
    f = lambda z: (5 * z - 2) / z / (z - 1)  # noqa: E731
    A, B = _walk(f, ring(0)), _walk(f, ring(1))
    a(2, _near([A.imag / pi, B.imag / pi, _walk(f, two).imag / pi, (A - B).imag / pi, (3 * A - B).imag / pi], [4, 6, 10, -2, 6], 1e-4), says="(b) 4πi, 6πi, 10πi. (c) −2πi. (d) 6πi.")
    c = [0, 1, 1 + 1j * pi, 1j * pi]
    sides = [_road(cmath.exp, p, q) for p, q in zip(c, c[1:] + c[:1])]
    a(3, all(_same(u, v) for u, v in zip(sides, (math.e - 1, -2 * math.e, math.e - 1, 2))) and _same(sum(sides), 0) and _all([(2 * math.e, "5.44"), (math.e * pi, "8.54"), (2 / pi, "0.637")]), says="(a) e − 1, −2e, e − 1, 2. (b) 0. (c) 5.44 against 8.54, because the arrows turn.")
    size = lambda f, deg: abs(f(4 * e(1j * math.radians(deg))))  # noqa: E731
    falls = lambda f, good: all((size(f, d) < 1) == any(u < d < v or u < d - 360 < v for u, v in good) for d in (k_ + 0.5 for k_ in range(360)))  # noqa: E731
    a(4, falls(lambda z: e(-z * z), [(-45, 45), (135, 225)]) and falls(lambda z: e(1j * z), [(0, 180)]) and falls(lambda z: e(1j * z**3), [(0, 60), (120, 180), (240, 300)]) and falls(lambda z: e(-z), [(-90, 90)]) and all(abs(e(1j * (3 * e(1j * math.radians(d))) ** 3).imag) < 1e-12 for d in (30, 150, 270)), says="(a) 45° to both sides of 0° and 180°. (b) The upper half, best at 90°. (c) Three valleys, best at 30°, 150°, 270°. (d) The right half, best at 0°.")
    up, low = (lambda t: e(1j * pi * (1 - t))), (lambda t: e(1j * pi * (1 + t)))
    a(5, _same(_walk(lambda z: 1 / z, up), -1j * pi) and _same(_walk(lambda z: 1 / z, low), 1j * pi) and _same(_walk(lambda z: 1 / z**2, up), -2, 1e-5) and _same(_walk(lambda z: 1 / z**2, low), -2, 1e-5), says="(a) −πi and πi. (b) They differ by a loop, 2πi. (c) −2 both times; it does not hold. (d) Only with an agreement about what is left out.")
    miss = lambda T: abs(rest(T) - 1j * e(1j * T * T) / 2 / T)  # noqa: E731
    a(6, all(abs(rest(T)) <= 1 / 2 / T and miss(T) <= 1 / 4 / T**3 for T in (1, 1.5, 2, 3, 5)) and close(50 / 50, 1) and close(10 / 4 / 125, 0.02) and close(abs(place(50) - 10 * tree), 1, abs_=0.003), says="(a) 50/s; after 50 m. (b) 1/(2T). (c) 1 m, the radius of the bend. (d) Exactly to the left. (e) 2 cm.")
    whole = 2 * _road(_swing, 0, 0.9)
    wide = lambda lam: 0.9 * math.sqrt(6 * lam / 2 / pi)  # noqa: E731
    small = 0.5 * math.sqrt(2 * pi / 6 / 3.4)
    a(7, _same(whole, 1.69 + 0.46j, 0.006) and _all([(100 * abs(whole) / abs(full), "99"), (2 * wide(0.34), "1.0"), (2 * wide(3.4), "3.2"), (small, "0.28"), (100 * abs(2 * _road(_swing, 0, small) / full) ** 2, "10")]) and abs(2 * math.sqrt(36.25) - 12 - 0.25 / 6) < 2e-4, says="(b) About 99 per cent. (c) 1.0 m and 3.2 m. (d) 10 per cent. (e) A thin voice without its low tones.")
    wells = [40, 30, 20]
    a(8, [wells[0] + wells[1], wells[1] + wells[2], wells[0] + wells[2], 104 - sum(wells), wells[0] - wells[1]] == [70, 50, 60, 14, 10], says="(a) 40, 30, 20. (c) 14 litres a minute are taken secretly. (d) About five. (e) 10. (f) With rain every place gives water; subtract the rain times the area.")
    cube = _road(lambda z: e(1j * z**3), 0, 5 * e(1j * pi / 6))
    line = lambda a_, lam: (2 * cube.real) ** 2 / pi * (2 * pi * a_ / lam) ** (1 / 3)  # noqa: E731
    a(9, _all([(math.gamma(4 / 3), "0.893"), (cube.real, "0.773"), (cube.imag, "0.446"), (2 * cube.real, "1.547"), (4 * cube.real**2 / pi, "0.761"), (line(0.04, 5e-7), "61"), (line(40, 10), "2.2"), (100 * (650 / 450) ** (1 / 3), "113")]), says="(a) √(πa/k). (b) 0.773 + 0.446i. (c) 1.547 · (a²/k) to the power ⅓. (d) About 61 times. (e) About 2.2 times.")
    h = lambda t, c: _road(lambda w: e(1j * w * t) / (1 + 1j * w), -300 + 1j * c, 300 + 1j * c, 30000) / 2 / pi  # noqa: E731
    a(10, abs(h(-1, 0)) < 2e-3 and abs(h(-1, -4)) < 2e-3 and _same(h(1, 0), math.exp(-1), 2e-3), says="(a) The lower half. (b) At i/τ, above. (c) 0. (d) By the formula it answers before the question; in truth it runs away. (e) Not live; in a recording one may look ahead, or one waits.")
    a(11, all(_same(_walk(f, ring(0)), v, 1e-4) for f, v in ((lambda z: cmath.sin(z) / z, 0), (lambda z: (e(z) - 1) / z, 0), (lambda z: (1 - cmath.cos(z)) / z**2, 0), (lambda z: e(z) / z, 2j * pi), (lambda z: e(z) / z**2, 2j * pi))), says="(a) 0. (b) 0. (c) 0, 0, 0. (d) 2πi and 2πi. (e) At 1/r; no.")
    totals = {6 * m + 10 * n for m in range(-9, 10) for n in range(-9, 10)}
    a(12, {22, 4, 2} <= totals and all(v % 2 == 0 for v in totals) and 6 * 6 - 35 == 1 and _all([(5 * math.sqrt(2) - 7, "0.071")]), says="(a) (2, 1) and (−1, 1). (b) Yes, (2, −1). (c) No, all totals are even. (d) All whole numbers. (e) (−7, 5) gives 0.071.")
    hat = lambda g, f, c=0: _road(lambda t: g(t) * e(-2j * pi * f * t), -40 + 1j * c, 40 + 1j * c, 8000)  # noqa: E731
    bell = lambda z: e(-pi * z * z)  # noqa: E731
    a(13, all(close(math.exp(pi * b * b - 2 * pi * b * f), math.exp(-pi * f * f)) if b == f else math.exp(pi * b * b - 2 * pi * b * f) > math.exp(-pi * f * f) for f in (1, 2) for b in (0.5, 1, 1.5, 2, 3)) and _same(hat(bell, 1), math.exp(-pi), 1e-9) and _same(hat(bell, 1, -0.7), math.exp(-pi), 1e-9) and _same(hat(lambda t: 1 / (1 + t * t), 1), pi * math.exp(-2 * pi), 2e-4), says="(a) $$e^{-2\\pi bf}$$. (c) Height 1, the exact rate. (d) a = f, the transform itself. (e) Height 0, only 1/f².")

    rule = lambda h_: h_ / math.sqrt(pi) * sum(math.exp(-((k_ * h_) ** 2)) for k_ in range(-80, 81))  # noqa: E731
    a("paper, the table", _near([rule(2 * pi / n) for n in (3, 4)], [1.21, 1.037], 0.005) and close(rule(2 * pi / 5), 1.0039, abs_=6e-5) and close(rule(2 * pi / 8), 1.00000023, abs_=6e-9) and _all([(2 * math.exp(-6.25), "0.0039"), (2e8 * math.exp(-16), "23"), (2e17 * math.exp(-36), "46")]), says="| 2π/5 | 1.0039 |")
    mean = lambda n: math.fsum(math.sqrt(1 - 0.36 * math.sin(2 * pi * k_ / n) ** 2) for k_ in range(n)) / n  # noqa: E731
    true = mean(40)
    miss = [true - mean(n) for n in (4, 8, 12, 16, 20)]
    a("paper, the ellipse", _all([(mean(4), "0.9000"), (mean(8), "0.902769"), (true, "0.9027799278"), (math.sqrt(0.82), "0.905539"), (math.log(3), "1.099"), (1e5 * miss[0], "278"), (1e7 * miss[1], "107")]) and _near([u / v for u, v in zip(miss, miss[1:4])], [260, 154, 127], 1.0) and close(miss[3] / miss[4], 114, abs_=1.5) and close(math.cosh(math.log(3)), 5 / 3), says="From row to row the error falls by 260, then by 154, then by 127, then by 114.")
    cosine = lambda n: 2 * pi / n * math.fsum(math.exp(math.cos(2 * pi * k_ / n)) for k_ in range(n))  # noqa: E731
    bound = min(4 * pi * math.exp(math.cosh(b / 100)) / (math.exp(b / 10) - 1) for b in range(100, 600))
    a("paper, bound and truth", _all([(1e9 * bound, "28"), (4e9 * pi * (math.e / 20) ** 10, "27")]) and close(4 * pi * (math.e / 20) ** 10 / abs(cosine(10) - cosine(30)), 8, abs_=0.3), says="and the true error is eight times smaller.")
    airy = lambda x: (2 * _road(lambda z: e(1j * (z**3 / 3 + x * z)), 0, 8 * e(1j * pi / 6)).real) ** 2  # noqa: E731
    a("code, the bright line", _near([airy(0), airy(-1), airy(2)], [4.976, 11.322, 0.048], 0.002) and max(range(-14, 5), key=lambda k_: airy(k_ / 2)) == -2, says="at x = −1.")


# ----- 18.5 Cauchy's integral formula -----


_WHEEL = [26, 25, 22, 20, 18, 17, 17, 18, 18, 19, 22, 24]


def _spots(n, r=1.0):
    """n places evenly on the ring with the radius r."""
    return [r * cmath.exp(2j * math.pi * k / n) for k in range(n)]


def _weigh(a, n=12):
    """The weights of n places on the rim for the place a."""
    return [(1 - abs(a) ** 2) / abs(z - a) ** 2 for z in _spots(n)]


def _two_means(readings, a):
    """The plain weighted mean of the readings and the one divided by the weights."""
    w = _weigh(a, len(readings))
    s = sum(u * v for u, v in zip(w, readings))
    return s / len(readings), s / sum(w)


@page(S + "cauchys-integral-formula/")
def _(a):
    pi, e = math.pi, cmath.exp
    ring = lambda m=0, r=1.0: (lambda t: m + r * e(2j * pi * t))  # noqa: E731
    mean = lambda f, n=720, r=1.0: sum(f(z) for z in _spots(n, r)) / n  # noqa: E731
    a("step 1, the middle", close(sum(_WHEEL), 246) and close(sum(_WHEEL) / 12, 20.5), says="**20.5 degrees**")
    a("step 2, z squared", _same(_walk(lambda z: z * z / (z - 0.3 - 0.4j), ring()) / 2j / pi, (0.3 + 0.4j) ** 2, 1e-4) and _same(_walk(lambda z: z * z / (z - 1.3 - 0.4j), ring()), 0, 1e-4), says="Divided by 2πi that is **a²** ✓.")
    a("step 3, the weights", _near(_weigh(0.5)[:7], [3, 1.95, 1, 0.6, 0.43, 0.35, 0.33], 0.006) and close(_weigh(0.5)[0] / _weigh(0.5)[6], 9) and _all([(_two_means(_WHEEL, 0.5)[0], "22.9")]) and close(mean(lambda z: (1 - 0.81) / abs(z - 0.9) ** 2), 1), says="**22.9 degrees**")
    sl = lambda f, m, p, r=1.0: math.factorial(m) * mean(lambda z: f(p + z) / z**m, 720, r)  # noqa: E731
    a("step 4, slopes", _same(sl(cmath.exp, 1, 0.3), e(0.3)) and _same(sl(cmath.sin, 3, 0.2), -cmath.cos(0.2)) and _same(sl(cmath.exp, 1, 0.3, 4.0), e(0.3)), says="**Once a slope, always a slope.**")
    a("step 6, twelve places", 2**12 == 4096 and _all([(0.9**12, "0.28")]), says="Half-way that is 1/4,096.")
    b = 0.4 - 0.3j
    a("the mirror place", all(_same(z / (z - b) - z / (z - 1 / b.conjugate()), (1 - abs(b) ** 2) / abs(z - b) ** 2) for z in _spots(7)), says="A real number.")
    seen = lambda y, w=4: 2 * math.degrees(math.atan(w / 2 / y))  # noqa: E731
    a("example 1, the drone", _near([seen(y) for y in (3, 5, 10, 20)], [67.4, 43.6, 22.6, 11.4], 0.05) and _near([40 * seen(y) / 180 for y in (3, 5, 10, 20)], [15.0, 9.7, 5.0, 2.5], 0.05), says="**5.0 nanotesla**")
    two = lambda x, y: 40 / pi * sum(math.atan((x - c + 1) / y) - math.atan((x - c - 1) / y) for c in (-4, 4))  # noqa: E731
    a("example 1, two walls", _near([two(4, 2), two(0, 2), two(4, 5), two(0, 5)], [12.6, 5.3, 6.5, 6.2], 0.05), says="the instrument shows 12.6 above a wall and 5.3 between them")
    D = [7, -3 + 2j, 3, -3 - 2j]
    part = lambda n: sum(d / u**n for d, u in zip(D, _spots(4))) / 4  # noqa: E731
    a("example 2, the magnet", _same(part(0), 1) and _same(part(1), 2) and _same(part(2), 4) and close(1 + 2 / 4 + 4 / 16, 1.75), says="**Answer:** 1, 2 and 4.")
    a("example 2, turned", _same(1 + 3 * e(1j * pi / 3), 2.5 + 2.6j, 0.01) and _same(sum((u * u + 3 * u**6) / u**2 for u in [z * e(1j * pi / 12) for z in _spots(4)]) / 4, 1 + 3 * e(1j * pi / 3)), says="in place of 4.")
    w9 = _weigh(0.9)
    a("example 3, near the oven", _all([(sum(u * v for u, v in zip(w9, _WHEEL)), "549.7"), (sum(w9), "21.45"), (w9[0], "19"), (w9[1], "0.76"), (0.19 / (1.81 - 1.8 * math.cos(math.radians(10))), "5.1")]) and _near(_two_means(_WHEEL, 0.9), [45.8, 25.6], 0.05), says="45.8 degrees is hotter than *every* thermometer.")
    a("example 3, the table", _near(_two_means(_WHEEL, 0.5) + _two_means(_WHEEL, 0.8) + _two_means(_WHEEL, 0.9 * e(1j * pi / 12)), [22.9, 22.9, 28.5, 24.8, 13.8, 24.6], 0.05), says="| 0.9, at 15° | 13.8 | 24.6 |")

    big = ring(0, 2)
    want = {lambda z: e(z) / (z - 1): 2j * pi * math.e, lambda z: cmath.cos(z) / z: 2j * pi, lambda z: e(z) / (z - 3): 0, lambda z: z**3 / (z - 1) ** 2: 6j * pi, lambda z: cmath.sin(z) / z**4: -1j * pi / 3}
    a(1, all(_same(_walk(f, big), v, 2e-3) for f, v in want.items()), says="(a) 2πe i. (b) 2πi. (c) 0. (d) 6πi. (e) −πi/3.")
    f = lambda z: e(z) / (z * z + 1)  # noqa: E731
    A, B = _walk(f, ring(1j, 0.5)), _walk(f, ring(-1j, 0.5))
    a(2, _same(A, pi * e(1j), 1e-3) and _same(B, -pi * e(-1j), 1e-3) and _same(A + B, 2j * pi * math.sin(1), 1e-3) and _same(A - B, 2 * pi * math.cos(1), 1e-3) and _same(A, 1.70 + 2.64j, 0.006), says="(a) $$\\pi e^i$$. (b) $$-\\pi e^{-i}$$. (c) 2πi sin 1. (d) 2π cos 1.")
    a(3, _same(mean(lambda z: (3 + z) ** 7), 2187) and _same(mean(lambda z: 1 / (2 + z)), 0.5) and _same(mean(lambda z: math.exp(z.real) * math.cos(z.imag)), 1) and _same(mean(lambda z: math.log(5 + 4 * z.real)), 2 * math.log(2)) and _all([(2 * math.log(2), "1.386"), (math.log(9), "2.2")]), says="(a) 2,187. (b) ½. (c) 1. (d) 2 ln 2. (e) There is a nail inside.")
    sizes = lambda f: [abs(f(z)) for r in range(11) for z in _spots(72, r / 10)]  # noqa: E731
    a(4, close(max(sizes(lambda z: z * z + 2)), 3) and close(min(sizes(lambda z: z * z + 2)), 1) and close(max(sizes(cmath.exp)), math.e) and close(min(sizes(cmath.exp)), 1 / math.e) and min(sizes(lambda z: z * z)) == 0, says="(a) 3 at ±1, 1 at ±i. (b) e at 1, 1/e at −1. (c) 1 on the rim, 0 in the middle. (d) True if f has no zero inside.")
    a(5, [10 / 2, 2 * 10 / 4, 10 / 1, 2 * 2.5, 2.5 * 4] == [5, 5, 10, 5, 10], says="(a) 10. (b) 5. (c) 5. (d) 10. (e) 10.")
    w5 = _weigh(0.5)
    squares = sum(v * v for v in w5)
    a(6, _near([6 / 12] + [6 * w5[k] / 12 for k in (0, 3, 6)], [0.5, 1.5, 0.3, 0.17], 0.005) and _all([(0.5 / math.sqrt(12), "0.14"), (squares, "20.1"), (0.5 * math.sqrt(squares) / 12, "0.19"), (144 / squares, "7.2")]), says="(a) 0.5. (b) 1.5, 0.3 and 0.17. (c) 0.14. (d) 0.19. (e) On the side of the oven.")
    L = lambda w: -0.5 * w + 0.3 * w**2 + 0.1 * w**5  # noqa: E731
    a(7, close(mean(lambda z: math.log(abs(1 + L(z)))), 0, abs_=1e-9) and _all([(20 / 3, "6.7"), (10 ** (20 / 60), "2.15"), (20 / 23, "0.87")]), says="(a) 0 and 1. (b) ln(1 + L). (c) The value in the middle is 0. (d) The rest gets louder by 6.7 dB on average. (e) By 0.87 dB.")
    fade = lambda lam, h: math.exp(-2 * pi * h / lam)  # noqa: E731
    a(8, _all([(fade(1000, 450), "0.059"), (fade(450, 450), "0.0019"), (1e13 * fade(100, 450), "5"), (2 * pi * 450 / math.log(1e4), "307"), (2 * pi * 450 / math.log(1e6), "205"), (2 * pi * 3 / math.log(1e4), "2.0")]) and close(1 / fade(100, 450), 2e12, rel=0.06), says="(b) $$e^{-2\\pi h/\\lambda}$$. (c) 0.059, 0.0019, 5 · 10⁻¹³. (d) About 307 km. (e) 2.0 km. (f) It multiplies them by the same huge factor.")
    B9 = 7 / math.log(2)
    a(9, _all([(B9, "10.1"), (2 * pi * 0.8 * B9, "51"), (24 + B9 * math.log(20), "54"), (24 + B9 * math.log(40), "61")]) and close(mean(lambda z: math.log(abs(z - 4)), 720, 10), math.log(10)), says="(a) Equal. (b) B = 10.1. (c) 51 W per metre. (d) 54 and 61 degrees; the rings cannot tell. (e) Yes; the readings are higher in the east.")
    g = lambda z: 1 / (2 - z)  # noqa: E731
    near = lambda h: (g(2 * h) - 4 * g(h) + 6 * g(0) - 4 * g(-h) + g(-2 * h)) / h**4  # noqa: E731
    a(10, close(16 * 5e-11 / 1e-8, 0.08) and close(16 * 5e-11 / 1e-12, 800) and _all([(near(0.1), "0.7595"), (0.75 / 2**16, "0.0000114")]) and _same(24 * mean(lambda z: g(z) / z**4, 16), 0.750011444, 1e-8) and close(24 * 5e-11, 1.2e-9), says="(a) 0.08. (b) The formula is only about right for large h. (c) The mean of f/z⁴, times 24. (d) z²⁰; 0.0000114. (e) At most 1.2 · 10⁻⁹. (f) r < 2; r helps against rounding and N against confusion.")
    a(11, all(2 * R**1.5 / R**2 < 2 / math.sqrt(R) + 1e-12 for R in (10, 1e3, 1e6)) and close(abs(cmath.sin(5j)), math.sinh(5)), says="(a) f′ = 0 everywhere. (b) 1/p. (c) 1/p would be constant. (d) It is not bounded in the plane. (e) A polynomial of degree 1 at most.")
    FN = lambda f, n, p: sum(f(z) * z / (z - p) for z in _spots(n)) / n  # noqa: E731
    a(12, all(_same(FN(lambda z, m=m: z**m, 12, 0.9), 0.9**m / (1 - 0.9**12)) for m in range(12)) and _same(FN(lambda z: z**12, 12, 0.9) / FN(lambda z: 1, 12, 0.9), 1) and _all([(0.9**12, "0.282"), (1 / (1 - 0.9**12), "1.39"), (1 / (1 - 0.5**12), "1.00024")]), says="(a) 1/(1 − aᴺ). (b) aᵐ/(1 − aᴺ). (c) aᵐ; for polynomials of degree less than N. (d) 1.39 and 1.00024. (e) It says 1.")
    k13 = lambda z: z * (z - 0.5) / (1 - 0.5 * z)  # noqa: E731
    a(13, all(abs(k13(z)) <= abs(z) + 1e-12 for r in range(1, 10) for z in _spots(36, r / 10)), says="(a) It is bounded; f′(0). (b) 1/r. (c) $$\\lvert f(z)\\rvert$$ ≤ $$\\lvert z\\rvert$$, $$\\lvert f'(0)\\rvert$$ ≤ 1. (d) A turn. (e) Only turns. (f) A turn.")

    K = lambda z, q=0.5, n=4: (1 - q**n) / (1 - q * z)  # noqa: E731
    four = [K(z) for z in _spots(4)]
    back = [sum(v / z**j for v, z in zip(four, _spots(4))) / 4 for j in range(4)]
    wrong = [sum(v * z**j for v, z in zip(four, _spots(4))) / 4 for j in range(4)]
    a("paper, the four values", _near([four[0].real, four[1].real, four[1].imag, four[2].real], [1.875, 0.75, 0.375, 0.625], 1e-9) and _near([v.real for v in back], [1, 0.5, 0.25, 0.125], 1e-9), says="| i | 0.75 + 0.375i |")
    a("paper, the wrong sign", _near([v.real for v in wrong], [1, 0.125, 0.25, 0.5], 1e-9), says="1, 0.125, 0.25, 0.5")
    a("paper, no numerator", _all([(16 / 15, "1.067"), (8 / 15, "0.533"), (0.999**1000, "0.368"), (1 / (1 - 0.999**1000), "1.58")]), says="The tail bites the head")
    a("paper, the sizes", 64 * 64 * 16384 == 67108864 and 128 * 128 == 16384 and len(str(int(2 ** (256 / 3)))) == 26, says="a number with 26 digits")


# ----- 18.6 Taylor and Laurent series -----


def _planets(n):
    """The list of y = e cos y up to e^n."""
    y, c, s = [0.0] * (n + 1), [1.0] + [0.0] * n, [0.0] * (n + 1)
    for m in range(1, n + 1):
        y[m] = c[m - 1]
        c[m] = -sum(s[m - 1 - k] * (k + 1) * y[k + 1] for k in range(m)) / m
        s[m] = sum(c[m - 1 - k] * (k + 1) * y[k + 1] for k in range(m)) / m
    return y


def _ahead(e, start=0.5):
    """The true lead: y = e cos y, by Newton's method."""
    y = start
    for _ in range(80):
        y -= (y - e * cmath.cos(y)) / (1 + e * cmath.sin(y))
    return y


def _read(f, r, n, places=720, b=0.0):
    """The number at the power n of the list of f, read off the ring with the radius r round b."""
    return sum(f(b + z) / z**n for z in _spots(places, r)) / places


def _times(a, b):
    """The product of two lists, cut off at the shorter length."""
    n = min(len(a), len(b))
    return [sum(a[j] * b[k - j] for j in range(k + 1)) for k in range(n)]


@page(S + "taylor-and-laurent-series/")
def _(a):
    pi, e = math.pi, cmath.exp
    c = _planets(121)
    part = lambda ecc, terms: sum(c[k] * ecc**k for k in range(2 * terms))  # noqa: E731
    a("the list", _near(c[1:10:2], [1, -1 / 2, 13 / 24, -541 / 720, 9509 / 8064], 1e-12), says="\\frac{541\\,e^7}{720}")
    rows = {1: (0.200, 0.500, 0.700), 2: (0.196, 0.438, 0.529), 3: (0.196, 0.454, 0.620), 6: (0.196, 0.450, 0.566), 14: (0.196, 0.450, 0.572), 30: (0.196, 0.450, 0.561), 60: (0.196, 0.450, 0.369)}
    a("the table of the clock", all(_near([part(v, n) for v in (0.2, 0.5, 0.7)], row, 0.00055) for n, row in rows.items()) and _near([_ahead(v).real for v in (0.2, 0.5, 0.7, 1)], [0.196, 0.450, 0.584, 0.739], 0.0005), says="| 60 | 0.196 | 0.450 | 0.369 |")
    a("Halley", close(part(0.967, 30) / 1e6, -5.6, rel=0.01), says="thirty terms give a lead of −5.6 million")
    t = 1.2
    for _ in range(60):
        t = 1 / math.tanh(t)
    rho = t / math.cosh(t)
    y0 = 1j * t
    a("step 2, the nail", _all([(t, "1.1997"), (rho, "0.6627")]) and _same(cmath.cos(y0) + y0 * cmath.sin(y0), 0) and _same(y0 / cmath.cos(y0), 1j * rho), says="**The nail sits at an eccentricity of 0.6627i.**")
    ez2 = lambda z: e(z) / z**2  # noqa: E731
    a("step 3, both directions", all(_same(_read(ez2, r, n), 1 / math.factorial(n + 2) if n > -3 else 0, 1e-9) for r in (0.5, 2) for n in range(-4, 4)), says="By hand you hardly ever need the integral.")
    echo = lambda z: 1 / (1 + 2 * z)  # noqa: E731
    a("step 3, the echo", _near([_read(echo, 0.3, n) for n in (0, 1, 2)], [1, -2, 4]) and _near([_read(echo, 1, n) for n in (0, -1, -2)], [0, 0.5, -0.25]), says="**A list has an address.**")
    a("step 4, the storm", all(_same(_read(lambda z: e(1 / z), 0.7, -n), 1 / math.factorial(n), 1e-9) for n in range(6)) and _same(_read(lambda z: cmath.sin(z) / z, 0.7, 0), 1) and _same(_read(lambda z: cmath.sin(z) / z, 0.7, -1), 0), says="it is like a storm")
    M, r, q = math.exp(2), 2, 1.2
    left = [abs(e(q * 1j) - sum((q * 1j) ** n / math.factorial(n) for n in range(N))) for N in range(1, 12)]
    a("the guarantee", all(v <= M * r / (r - q) * (q / r) ** (N + 1) for N, v in enumerate(left)) and all(1 / math.factorial(n) <= M / r**n for n in range(20)), says="*And it is a guarantee that you can calculate.*")

    ways = [1]
    for n in range(1, 19):
        ways.append(sum(math.comb(n, k) * ways[n - k] for k in range(1, n + 1)))
    ln2 = math.log(2)
    guess = lambda n: math.factorial(n) / (2 * ln2 ** (n + 1))  # noqa: E731
    a("example 1, races", ways[:6] == [1, 1, 3, 13, 75, 541] and ways[10] == 102247563 and _all([(guess(1), "1.04"), (guess(2), "3.003"), (guess(3), "12.996"), (guess(4), "74.999"), (guess(5), "541.002"), (guess(10), "102247563.005"), (math.hypot(ln2, 2 * pi), "6.32")]), says="| 10 | 102,247,563.005 | 102,247,563 |")
    pair = lambda n: 2 * (math.factorial(n) * (0.5 / complex(ln2, 2 * pi) ** (n + 1)).real)  # noqa: E731
    a("example 1, sixteen", all(abs(pair(n)) < 0.5 for n in range(1, 17)) and abs(pair(17)) > 0.5, says="Up to sixteen runners rounding gives the exact number.")
    house = lambda z: 20 / (2.5 - z - 1 / z)  # noqa: E731
    warm = [_read(house, 1, n).real for n in range(-4, 5)]
    a("example 2, the houses", _near(warm[4:8], [13.3, 6.7, 3.3, 1.7], 0.05) and close(warm[3], warm[5]) and _near([_read(house, 0.3, n) for n in range(4)], [0, -20, -50, -105], 1e-6) and close(house(1).real, 40) and _same(house(0.4j), 20 / 3 / (0.4j - 0.5) - 80 / 3 / (0.4j - 2)), says="**Answer:** 13.3, 6.7, 3.3 and 1.7 degrees.")
    a("example 2, Kerry's own loss", close(50 * 40 / 3, 666.7, rel=1e-4), says="only 667 leave through")
    terms = [c[k] * 0.7**k for k in range(1, 61, 2)]
    a("example 3, the terms", _near(terms[:7], [0.700, -0.1715, 0.091, -0.062, 0.048, -0.039, 0.034], 0.00055) and min(range(30), key=lambda k: abs(terms[k])) == 13 and _all([(abs(terms[13]), "0.0248"), ((0.7 / rho) ** 2, "1.116")]) and _near([part(0.7, 13), part(0.7, 14)], [0.596, 0.572], 0.0005), says="The terms never get below 0.0248.")
    a("example 3, the factors", _near([abs(v / u) for u, v in zip(terms[:6], terms[1:7])], [0.25, 0.53, 0.68, 0.77, 0.83, 0.87], 0.0051), says="A healthy list has factors that settle somewhere *below* 1.")
    step = [2 * rho if k % 2 else 0.0 for k in range(24)]
    fresh = [0.0] * 24
    for number in reversed(c[:24]):
        fresh = _times(fresh, step)
        fresh[0] += number
    s = lambda ecc: (math.hypot(rho, ecc) - rho) / ecc  # noqa: E731
    new = lambda ecc, n: sum(fresh[k] * s(ecc) ** k for k in range(2 * n))  # noqa: E731
    a("example 3, the new list", _near(fresh[1:10:2], [1.3255, 0.1611, 0.0485, 0.0190, 0.0084], 6e-5) and _all([(s(0.7), "0.4303")]) and _near([new(0.7, n) for n in (1, 2, 3, 4)], [0.5704, 0.5832, 0.5839, 0.5840], 6e-5) and _near([new(0.967, n) for n in (1, 2, 3, 4)], [0.698, 0.722, 0.724, 0.724], 0.0006) and _near([_ahead(0.7), _ahead(0.967)], [0.5840, 0.7243], 6e-5), says="| true | 0.5840 | 0.724 |")
    a("example 3, cut", all(abs(_ahead(ecc) - sum(fresh[k] * s(ecc) ** k for k in range(24))) < 0.02 for ecc in (1, 1.5, 2)), says="Every orbit is now inside the disc.")

    q1 = lambda z: 1 / (z * z - 2 * z + 10)  # noqa: E731
    bern = lambda z: z / (e(z) - 1)  # noqa: E731
    a(1, all(abs(z * z - 2 * z + 10) < 1e-12 for z in (1 + 3j, 1 - 3j)) and _all([(abs(1 + 3j), "3.16"), (abs(2j + 1), "2.24"), (4 * pi * pi, "39.5")]) and _same(_read(q1, 1.5, 3), _read(q1, 3.0, 3), 1e-9) and _same(_read(bern, 3, 4), -1 / 720, 1e-12) and _same(_read(bern, 3, 6), 1 / 30240, 1e-12) and 30240 / 720 == 42, says="(a) 3.16. (b) 3. (c) π/2. (d) 2π. (e) 2.24.")
    kinds = {
        1: (lambda z: (e(z) - 1) / z, {0: 1, 1: 1 / 2, 2: 1 / 6, -1: 0, -2: 0}),
        2: (lambda z: cmath.cos(z) / z**3, {-3: 1, -1: -1 / 2, 1: 1 / 24, -4: 0, -2: 0}),
        3: (lambda z: z * z * e(1 / z), {2: 1, 1: 1, 0: 1 / 2, -1: 1 / 6, -2: 1 / 24}),
        4: (lambda z: (z - cmath.sin(z)) / z**5, {-2: 1 / 6, 0: -1 / 120, -1: 0, -3: 0, -5: 0}),
    }
    a(2, all(_same(_read(f, 0.8, n), v, 1e-9) for f, row in kinds.values() for n, v in row.items()), says="(a) nothing, 0. (b) pole of order 3, −πi. (c) essential, πi/3. (d) pole of order 2, 0.")
    f3 = lambda z: 5 / ((z - 1) * (z + 4))  # noqa: E731
    a(3, _near([_read(f3, 0.5, n) for n in (0, 1, 2)], [-5 / 4, -15 / 16, -65 / 64]) and _near([_read(f3, 2, n) for n in (-3, -2, -1, 0, 1, 2)], [1, 1, 1, -1 / 4, 1 / 16, -1 / 64]) and _near([_read(f3, 6, n) for n in (-1, -2, -3, -4)], [0, 5, -15, 65], 1e-6) and _all([(f3(2), "0.8333")]), says="(a) 1/(z − 1) − 1/(z + 4). (b) −5/4 − 15z/16 − 65z²/64. (c), (d) see above. (e) 0.8333. (f) 0, 2πi, 0.")
    cot = lambda z: 1 / cmath.tan(z)  # noqa: E731
    a(4, _near([_read(cot, 1, n) for n in (-1, 1, 3)], [1, -1 / 3, -1 / 45]) and _near([_read(lambda z: 1 / cmath.sin(z), 1, n) for n in (-1, 1, 3)], [1, 1 / 6, 7 / 360]) and _all([(2 - 1 / 6 - 1 / 360, "1.8306"), (cot(0.5).real, "1.8305")]), says="(a) 1/z + z/6 + 7z³/360. (b) 1/z − z/3 − z³/45. (c) 0 < size of z < π. (d) 1.8306 against 1.8305.")
    a(5, all(abs(math.sin(pi * n)) < 1e-12 and abs(math.sin(pi / (1 / n))) < 1e-12 for n in range(1, 9)) and 1j**2 == -1, says="True, false, false, true, false.")
    size = lambda ecc, n: 0.8 / n**1.5 * (ecc / 0.6627) ** n  # noqa: E731
    first = lambda ecc: next(n for n in range(1, 999, 2) if size(ecc, n) < 1e-4)  # noqa: E731
    lead = lambda M, ecc: abs(ecc * cmath.cos(M + ecc * 0))  # noqa: E731
    a(6, first(0.44) == 13 and first(0.65) == 105 and min(range(1, 99, 2), key=lambda n: size(0.7, n)) == 27 and _all([(math.hypot(0.317, 0.609), "0.687"), (math.hypot(0.803, 0.275), "0.849"), (size(0.44, 11) * 1e4, "2.4"), (size(0.44, 13) * 1e4, "0.8")]) and lead(0, 1) == 1, says="(a) The first four. (b) n = 13 and n = 105, 7 and 53 terms. (c) n = 27. (d) 0.687. (e) It fails later, before M = 1.")

    def _brink(M, E):
        """Where 1 = ecc cos E and M = E - ecc sin E hold together, near E."""
        for _ in range(60):
            E += (E - cmath.tan(E) - M) / cmath.tan(E) ** 2
        return 1 / cmath.cos(E)

    a("problem 6, the nails at other times", _same(_brink(1, 1.17 + 1.14j), 0.317 + 0.609j, 0.0006) and _same(_brink(0.2, 0.505 + 0.724j), 0.803 + 0.275j, 0.0006) and _same(_brink(pi / 2, 1.57 + 1.2j), 1j * rho, 1e-6), says="A quarter of the year is the worst time.")
    lam = 0.021 * 0.979**2
    a(7, [math.comb(3 * n - 2, n - 1) // n for n in range(1, 7)] == [1, 2, 7, 30, 143, 728] and close(max(x * (1 - x) ** 2 for x in [k / 3000 for k in range(3001)]), 4 / 27) and _all([(4 / 27, "0.148"), (0.75 / (728 / 143), "0.147"), (lam, "0.02013"), (5 * math.sqrt(4 / 27 / lam), "13.6"), (0.02086 * 0.97914**2, "0.0200")]), says="(a) 2 and 7. (b) 4/27 = 0.148. (c) It snaps. (d) 0.147. (e) 13.6 volts. (f) Only Rune's nail can be reached.")
    chi = [1, 6, 30, 150, 726, 3510, 16710, 79494, 375174, 1769686]
    r = [0] + [chi[n] / chi[n - 1] for n in range(1, 10)]
    back = lambda n: (n * r[n] - (n - 2) * r[n - 2]) / 2  # noqa: E731
    mean = (back(8) + back(9)) / 2
    a(8, _all([(r[6], "4.7607"), (r[7], "4.7573"), (r[8], "4.7195"), (r[9], "4.7170"), (1 / r[9], "0.212"), (back(8), "4.596"), (back(9), "4.576"), (1 / mean, "0.2181"), (1 / math.atanh(1 / mean), "4.51"), (1 + 9 * (r[9] / mean - 1), "1.26")]) and abs(1 / mean / 0.218094 - 1) < 1 / 3000, says="(a) On the positive line, the temperature of the magnet's birth. (b) About 0.212. (c) 4.596 and 4.576. (d) A second nail at −R. (e) 0.2181, 4.51 J/k. (f) About 1.26.")
    fold = [1]
    for n in range(1, 101):
        fold.append(fold[n - 1] + sum((fold[k] - (k == 0)) * fold[n - 2 - k] for k in range(n - 1)))
    big = 1.104 * 2.618**100 / 1000
    a(9, fold[:9] == [1, 1, 1, 2, 4, 8, 17, 37, 82] and close(fold[100] / big, 1, rel=0.03) and _all([(big / 1e38, "6.9"), ((3 - math.sqrt(5)) / 2, "0.382"), (big / 1e9 / 3.156e7 / 1e22, "2")]), says="(a) 2 and 4. (b) See above. (c) 0.382 is the nearest. (d) 2.618; 6.9 · 10³⁸ ways, 2 · 10²² years. (e) By building it from the best shorter pieces.")
    a(10, _all([(math.exp(-75) * 1e33, "2.7"), (math.exp(75) * 1e-3 / 1e29, "3.7"), (math.exp(75) * 1e-3 / 3.156e7 / 1e22, "1"), (math.exp(-250 / 19) * 1e6, "2")]) and 6 * 2e-6 * (7.5 / 9) ** 510 < 1e-45 and close(9 / 1.5, 6), says="(a) 2.7 · 10⁻³³, some 10²² years. (b) Only zeros. (c) Essential; 0, infinity, turning. (d) R = 10, yes, no. (e) 1/F; the slope of ln I over 1/F.")
    d = lambda z: pi / cmath.tan(pi * z) - 1 / z - sum(2 * z / (z * z - n * n) for n in range(1, 20001))  # noqa: E731
    a(11, all(abs(d(z)) < 5e-4 for z in (0.3, 0.4 + 1j, 2.5 + 0.5j)) and close(sum(1 / n**2 for n in range(1, 11)), 1.550, abs_=5e-4) and close(sum(1 / n**4 for n in range(1, 2000)), pi**4 / 90, rel=1e-8) and close(1.550 + 0.095, pi**2 / 6, abs_=5e-4), says="(b) d is 0. (d) π²/6 and π⁴/90. (e) No.")
    z5 = lambda k: 1 / complex(math.log(5), 2 * pi * k)  # noqa: E731
    a(12, all(_same(e(1 / z5(k)), 5, 1e-9) and _same(e(1 / (-1j / (pi * (2 * k + 1)))), -1, 1e-9) for k in (-3, 0, 1, 50)) and _all([(abs(z5(1)), "0.154"), (abs(z5(100)), "0.0016"), (abs(z5(0)), "0.6213")]), says="(a) z = 1/(ln 5 + 2πik); 0.154 and 0.0016. (b) −i/(π(2k + 1)). (c) An exponential is never 0. (d) See above. (e) No.")
    wall = lambda z: sum(z ** (2**k) for k in range(16))  # noqa: E731
    a(13, _same(wall(0.6j), 0.6j + wall(-0.36), 1e-9) and abs(wall(0.999)) > 5.9 and 0.999**512 > 0.59 and _near([_read(lambda z: 1 / (1 - z), 1.2, n, b=-0.5) for n in (0, 1, 2)], [2 / 3, 4 / 9, 8 / 27]) and close(sum((2 / 3) ** (n + 1) * (-1) ** n for n in range(99)), 0.4), says="(a) 1. (b), (c) It grows without limit. (d) At all roots of 1 of the orders 2, 4, 8, …; no gap. (e) 1.5; 0.4.")

    a("the paper, the table", _near([500, 1 / math.sqrt(pi * 500), -1 / (2 * math.sqrt(pi * 500**3))], [math.comb(500, 1), math.comb(1000, 500) / 4**500, -math.comb(1000, 500) / 4**500 / 999], 1e-4), says="| √(1 − z) | −1/(2√(πn³)) |")
    rings = [1, 0, 0]
    for n in range(3, 11):
        rings.append((n - 1) * rings[n - 1] + math.comb(n - 1, 2) * rings[n - 3])
    level = math.exp(-0.75) / math.sqrt(10 * pi)
    a("the paper, the playground", rings[10] == 286884 and _all([(math.exp(-0.75), "0.472"), (level, "0.0843"), (rings[10] / 3628800, "0.0791"), (level * (1 - 5 / 80), "0.0790")]), says="it is 0.0791")
    line = lambda n: math.sqrt(2 / pi) / n**1.5 / rho**n  # noqa: E731
    a("the paper, the planets", _all([(line(7), "0.767"), (541 / 720, "0.751"), (line(13), "3.58"), (c[13], "3.54"), (math.sqrt(2 / pi), "0.80")]) and _same(_ahead(1j * rho * 0.999, 1.1j) - y0, -1j * math.sqrt(2 * 0.001), 0.001), says="For n = 7 it is 0.767 against 0.751.")
    F = lambda u: sum(0.5 / math.cosh(2**j * u) for j in range(12) if 2**j * u < 700)  # noqa: E731
    a("the paper, a test", all(close(F(u) - F(2 * u), 0.5 / math.cosh(u), abs_=1e-9) and abs(0.5 / math.cosh(u) - 0.5 + u * u / 4) < u**4 for u in (0.2, 0.4)), says="*It does not fit.*")
    tail = lambda x: sum(math.exp(-v) / v * 0.004 for v in [x + 0.004 * (k + 0.5) for k in range(4000)])  # noqa: E731
    a("the paper, the longest cycle", close(sum((1 - math.exp(-tail(0.05 * (k + 0.5)))) * 0.05 for k in range(160)), 0.624, abs_=0.002), says="With the dt in its place G is 0.624.")


# ----- 18.7 residues -----


def _tag(f, at, r=0.05, places=240):
    """The residue of f at a singularity, read off a small ring."""
    return _read(f, r, -1, places, at)


def _count(f, middle, radius, places):
    """Full turns of the arrow of f along a ring, and the largest step in degrees."""
    values = [f(middle + u) for u in _spots(places, radius)]
    steps = [cmath.phase(q / p) for p, q in zip(values, values[1:] + values[:1])]
    return round(sum(steps) / 2 / math.pi), math.degrees(max(abs(t) for t in steps))


def _sums(f, middle, radius, places, powers, h=1e-5):
    """How many zeros, their sum, the sum of their squares and so on, measured from the middle."""
    shares = [(u, (f(middle + u + h) - f(middle + u - h)) / 2 / h / f(middle + u)) for u in _spots(places, radius)]
    return [sum(q * u ** (n + 1) for u, q in shares) / places for n in range(powers)]


def _root(f, z, h=1e-6):
    """Newton's method in the plane."""
    for _ in range(80):
        z -= f(z) * 2 * h / (f(z + h) - f(z - h))
    return z


def _decks(z, damper=0.0, second=61 / 120):
    """Zero where Ari's bridge can swing by itself (z in hertz)."""
    pi = math.pi
    pole = (1 + 1j * damper * z) * cmath.sin(pi * z / 2) * cmath.sin(second * pi * z)
    return cmath.sin((0.5 + second) * pi * z) + 192 / (pi * z) * pole


def _three_pieces(z):
    """The same for three equal pieces on two poles, by carrying height and slope along the deck."""
    k, length = 2 * math.pi * z / 96, 48.4 / 3
    y, d = 0, 1
    for piece in range(3):
        y, d = y * cmath.cos(k * length) + d * cmath.sin(k * length) / k, d * cmath.cos(k * length) - y * k * cmath.sin(k * length)
        d += 4 * y if piece < 2 else 0
    return y


def _angle(z):
    return math.degrees(cmath.phase(z)) % 360


@page(S + "residues/")
def _(a):
    pi, e = math.pi, cmath.exp
    f = _decks
    a("the scan", _all([(f(1.6 + k / 10).real, s) for k, s in enumerate(("11.49", "5.97", "2.22", "0.28", "0.05", "1.32", "3.75", "6.96", "10.51"))]), says="There is no change of sign.")
    a("step 2, four ways", _same(_tag(lambda z: 1 / (z * z + 4), 2j), 1 / 4j) and _same(_tag(lambda z: e(z) / cmath.sin(z), pi), -math.exp(pi)) and _same(_tag(lambda z: z * z * e(1 / z), 0, 1), 1 / 6), says="The tag at 0 is $$\\tfrac16$$.")
    row = {0: (10.5, 0), 1: (8.3 + 7.7j, 43), 2: (-1.1 + 13.1j, 95), 3: (-13.1 + 5.6j, 157), 4: (-9.6 - 9.6j, 225), 5: (4.8 - 11.2j, 293), 6: (11.5, 0)}
    ring = [f(2 + u) for u in _spots(12, 0.4)]
    a("step 4, the table", all(_same(ring[k], v, 0.075) and (abs(_angle(ring[k]) - d) < 0.5 or abs(_angle(ring[k]) - d) > 359.5) for k, (v, d) in row.items()), says="| 1.65 + 0.20i | 4.8 − 11.2i | 293° |")
    a("step 4, the count", _count(f, 2, 0.4, 12)[0] == 2 and round(_count(f, 2, 0.4, 12)[1]) == 68 and _count(f, 2, 0.4, 4)[0] == 0 and _count(f, 2, 0.4, 3)[0] == -1, says="With four places on the ring the same count gives 0, and with three it gives −1.")
    many, first, second = (v.real for v in _sums(f, 2, 0.4, 16, 3))
    product = (first**2 - second) / 2
    root = math.sqrt(first**2 / 4 - product)
    low, high = 2 + first / 2 - root, 2 + first / 2 + root
    a("step 5, the places", _all([(many, "2.000"), (first, "-0.07289"), (second, "0.003976"), (product, "0.000669"), (first / 2 + root, "-0.0108"), (first / 2 - root, "-0.0621"), (high, "1.989"), (low, "1.938"), (_sums(f, 2, 0.4, 4, 1)[0].real, "1.995")]) and abs(f(low)) < 1e-4 and abs(f(high)) < 1e-4 and min(low - 1.6, 2.4 - high) > 1 / 3, says="**The frequencies are 1.989 and 1.938 hertz.**")
    a("step 5, two poles", _count(_three_pieces, 2, 0.4, 400)[0] == 0 and _count(_three_pieces, 2.5, 1, 400)[0] == 3, says="Ari's new formula turns 0 times on the same ring.")
    dip = min(f(1.94 + k / 1e5).real for k in range(5000))
    away = _root(lambda z: f(z) + 0.1, 1.96 + 0.03j)
    a("step 6, the leash", close(dip, -0.053, abs_=5e-4) and min(abs(f(2 + u)) for u in _spots(3600, 0.4)) > 10.5 and _same(away, 1.963 + 0.024j, 7e-4) and _count(lambda z: f(z) + 0.1, 2, 0.4, 48)[0] == 2, says="With f + 0.1 they sit at 1.963 ± 0.024i.")

    # example 1
    w, q, d = 4 * pi, 280 / 12000, 0.08
    step = lambda s, t: e(s * t) * q * s / (s * s + w * w) ** 2  # noqa: E731
    a("example 1, the double nail", _same(_tag(lambda s: step(s, 3.1), 1j * w, 0.5), -1j * q * 3.1 / 4 / w * e(3.1j * w), 1e-9) and _all([(w, "12.57"), (q, "0.0233"), (q * 12 / 2 / w, "0.011"), (w * w * q * 12 / 2 / w, "1.8"), (w * w, "158")]), says="158 · 0.0111 = **1.8 m/s²**")
    amp = q / 2 / d / w
    x = v = 0.0
    top, n = [0.0, 0.0], 48000
    for case, rub in enumerate((0.0, d)):
        x = v = 0.0
        for k in range(n):
            h, t = 12 / n, 12 * k / n
            v += h * (q * math.cos(w * t) - 2 * rub * v - w * w * x)
            x += h * v
            top[case] = max(top[case], abs(x)) if t > 11.5 else top[case]
    a("example 1, friction", _all([(amp, "0.0116"), (1 - math.exp(-12 * d), "0.617"), (amp * 0.617, "0.0072"), (amp * 0.617 * w * w, "1.1")]) and close(top[0], 0.0110, abs_=1e-4) and close(top[1], 0.0071, abs_=1e-4), says="gives 0.0110 and 0.0071 metres")

    # example 2
    boat = lambda c: lambda z: z + c * e(-z)  # noqa: E731
    half = lambda c, r: [r * e(1j * pi * (k / 900 - 0.5)) for k in range(900)] + [1j * r * (1 - k / 450) for k in range(900)]  # noqa: E731
    around = lambda c, r: round(_turns(0, [boat(c)(z) for z in half(c, r)]))  # noqa: E731
    a("example 2, the counts", [around(1, 2), around(1.7, 2.7), around(8, 9), around(7.8, 9)] == [0, 2, 4, 2] and all(_same(_root(boat(1), -0.3 + 1.3j), -0.318 + 1.337j, 6e-4) for _ in (0,)), says="Two turns, so **two** solutions on the right.")
    axis = lambda c, y, deg: abs(_angle(boat(c)(1j * y)) - deg) < 0.55  # noqa: E731
    a("example 2, the tables", all(axis(1, y, g) for y, g in ((2, 111), (1.5, 82), (1, 16), (0, 0))) and all(axis(1.7, y, g) for y, g in ((2.7, 128), (1.9, 152), (1.7, 176), (1.6, 243), (1.5, 302), (0, 0))) and _all([(5 * pi / 2, "7.85"), (9 * pi / 2, "14.1")]), says="| 1.6 | −0.05 − 0.10i | 243° |")

    # example 3
    cot = lambda z: cmath.cos(z) / cmath.sin(z)  # noqa: E731
    tidy = lambda b: lambda z: cot(pi * z / 2) + cot(b * pi * z) + 192 / pi / z  # noqa: E731
    g = tidy(61 / 120)
    a("example 3, the tidy formula", all(_count(g, 2, 0.4, n)[0] == 0 and _count(g, 2, 0.4, n)[1] < 15 for n in (12, 24, 1000)) and _count(g, 1.938, 0.02, 48)[0] == 1 and _all([(120 / 61, "1.967")]) and abs(g(2)) > 1e9, says="So the loop says 2 − 2 = 0.")
    even = lambda z: _decks(z, 0.0, 0.5)  # noqa: E731
    a("example 3, equal halves", _count(tidy(0.5), 2, 0.4, 24)[0] == 0 and _count(even, 2, 0.4, 24)[0] == 2 and _all([(_root(even, 1.95).real, "1.959")]) and abs(even(2)) < 1e-12, says="So g has 0 + 1 = 1 zero there, at 1.959.")

    # the problems
    a(1, _same(_tag(lambda z: 1 / (z * z + 9), 3j), -1j / 6) and _same(_tag(lambda z: (z + 1) / z / (z - 2), 0), -0.5) and _same(_tag(lambda z: (z + 1) / z / (z - 2), 2), 1.5) and _same(_tag(lambda z: e(2 * z) / z**4, 0, 0.5), 4 / 3) and _same(_tag(cmath.tan, pi / 2), -1) and _same(_tag(lambda z: z**3 * e(1 / z), 0, 0.5), 1 / 24), says="(a) −i/6. (b) −½ and 1.5. (c) 4/3. (d) −1. (e) 1/24.")
    a(2, 2 * (4 - 1) == 6 and _same(-2j * pi * 2j, 4 * pi) and 2 * (4 + 1) == 10 and _same(2j * pi * (3 + 2j), -4 * pi + 6j * pi) and 2 * 4 - 1 == 7, says="(a) 6πi. (b) 4π. (c) 10πi. (d) −4π + 6πi. (e) Twice round P, once round Q.")
    ratio = lambda z: z * z * (z - 3) / (z - 1) ** 3 / (z + 5)  # noqa: E731
    five = lambda z: z**5 - 3 * z**2 + 2  # noqa: E731
    a(3, [_count(ratio, 0, r, 400)[0] for r in (2, 4, 6)] == [-1, 0, -1] and _count(five, 0, 50, 100)[0] == 5 and _count(e, 0, 100, 4000)[0] == 0, says="(a) −1, 0, −1. (b) 5. (c) 0. (d) 6 and −3.")

    def part(*ends):
        def f_(z):
            out = 1
            for c in ends:
                out /= z - c
            return out
        return f_

    a(4, _near([_tag(part(0, 1, -2), c) for c in (0, 1, -2)], [-1 / 2, 1 / 3, 1 / 6], 1e-9) and _near([_tag(lambda z: (z + 4) * part(1, 2, 3)(z), c) for c in (1, 2, 3)], [2.5, -6, 3.5], 1e-9) and _same(_tag(part(1, 1, -1), 1), -0.25) and _near([_tag(lambda z: z * part(1, -2)(z), c) for c in (1, -2)], [1 / 3, 2 / 3], 1e-9), says="(a) −½, ⅓, ⅙, sum 0. (b) A huge ring brings nothing. (c) At 2 it is −6. (d) −¼. (e) 1.")
    a(5, _same(_tag(lambda z: 1 / z**2, 0), 0) and _same(_tag(lambda z: 3 * z * z / z**3, 0), 3) and _count(lambda z: z + 5, 0, 1, 60)[0] == 0 and _count(lambda z: 10 * z + 5, 0, 1, 60)[0] == 1, says="Only (c) is true.")
    table = {0.1: (1.939 + 0.0065j, 1.989 + 0.0009j), 0.3: (1.947 + 0.0148j, 1.990 + 0.0027j), 1: (1.964 + 0.0105j, 1.994 + 0.0060j), 5: (1.967 + 0.0021j, 2.000 + 0.0020j)}
    swings = {k: (_root(lambda z: _decks(z, k), v[0]), _root(lambda z: _decks(z, k), v[1])) for k, v in table.items()}  # noqa: B023
    a("problem 6, the table", all(abs(u.real - v.real) < 5.1e-4 and abs(u.imag - v.imag) < 6e-5 for k in table for u, v in zip(swings[k], table[k])) and all(_count(lambda z: _decks(z, k), 2, 0.4, 24)[0] == 2 for k in table), says="| 5 | 1.967 + 0.0021i | 2.000 + 0.0020i |")  # noqa: B023
    worse = {k: min(z.imag for z in v) for k, v in swings.items()}
    a(6, _all([(math.log(2) / 2 / pi / 0.0148, "7.5"), (math.log(2) / 2 / pi / 0.0027, "41"), (math.log(2) / 2 / pi / 0.0060, "18")]) and max(worse, key=worse.get) == 1, says="(a) It dies away; 7.5 and 41 seconds. (b) No sign off the line; the ring says 2. (c) The pole stands still. (d) It holds the pole fast. (e) The damper 1; better in the middle of each half.")
    ways = lambda n: sum((n - 5 * k) // 2 + 1 for k in range(n // 5 + 1))  # noqa: E731
    coins = lambda n: lambda z: 1 / (1 - z) / (1 - z * z) / (1 - z**5) / z ** (n + 1)  # noqa: E731
    big = lambda n: (2 * n * n + 16 * n + 27) / 40  # noqa: E731
    a(7, [ways(10), ways(100), ways(200)] == [10, 541, 2081] and _same(_tag(coins(10), 1, 0.3), -big(10), 1e-8) and _same(_tag(coins(10), -1, 0.3), -1 / 8, 1e-9) and _all([(abs(_tag(coins(10), e(0.4j * pi), 0.2)), "0.09"), (big(100) + 0.125, "540.8"), (big(200) + 0.125, "2080.8"), (big(10) + 0.125, "9.8")]), says="(a) The tag at 0 of F/zⁿ⁺¹. (b) 1 (order 3), −1 and four more (order 1), sum 0. (c) −⅛ for even n. (d) 541. (e) 2,081.")
    U, G = 10.0, 2 * pi * 2 * 20
    wind = lambda z: (U + G / 2j / pi / z + 7 / z**2 - 3j / z**3) ** 2  # noqa: E731
    push = 0.6j * _walk(lambda z: wind(z), lambda t: 3 * e(2j * pi * t))
    a(8, _same(_tag(wind, 0, 2), U * G / 1j / pi, 1e-8) and _same(push, 1.2j * U * G, 0.05) and _all([(G, "251"), (1.2 * U * 251, "3012"), (1.2 * U * G, "3016"), (3016 * 25 / 1000, "75"), (75400 / 9.81 / 1000, "7.7")]), says="(a) UΓ/(πi). (b) X = 0, Y = −ρUΓ, across the wind. (c) 251 m²/s and 75,000 newtons. (d) Nothing. (e) No push at all; air is not that simple.")
    beta = [(n + 0.5) * pi for n in range(400)]
    stone = lambda s: 1 / s / cmath.cosh(cmath.sqrt(s))  # noqa: E731
    warm = lambda t, n: 1 - sum(2 / b / math.sin(b) * math.exp(-b * b * t) for b in beta[:n])  # noqa: E731
    a(9, _same(_tag(stone, -beta[0] ** 2, 0.5), -4 / pi, 1e-8) and _same(_tag(stone, -beta[1] ** 2, 0.5), 4 / 3 / pi, 1e-8) and _all([(warm(0.5, 9), "0.63"), (warm(1, 9), "0.89"), (warm(0.1, 3 - 1), "0.051"), (4 / pi, "1.273"), (4 / 3 / pi, "0.424"), (beta[0] ** 2, "2.47"), (beta[1] ** 2, "22.2"), (math.log(40 / pi) / beta[0] ** 2 * 12.5, "12.9"), (math.log(40 / pi) / beta[0] ** 2 * 50, "52")]) and abs(warm(0, 400)) < 1e-3 and abs(warm(0.2, 9) - warm(0.2, 1)) < 0.006, says="(a) 0 and −(n + ½)²π²/T; no seam. (b) 1, then −4/π, 4/(3π), −4/(5π) and so on. (c) 63 and 89 per cent. (d) 12.9 and 52 minutes. (e) Yes.")
    line = lambda z: z**4 - e(3 * (z - 1))  # noqa: E731
    zeros = [_root(line, -0.3), _root(line, -0.1 + 0.4j), _root(line, -0.1 - 0.4j)]
    C = 1 / ((1 - zeros[0]) * (1 - zeros[1]) * (1 - zeros[2])).real
    s1, s2, s3 = sum(zeros).real, (zeros[0] * zeros[1] + zeros[0] * zeros[2] + zeros[1] * zeros[2]).real, (zeros[0] * zeros[1] * zeros[2]).real
    cubic = [1, -s1, s2, -s3]
    chance = [-C * v for v in (-cubic[3], cubic[3] - cubic[2], cubic[2] - cubic[1], cubic[1] - 1)]
    state = [1.0] + [0.0] * 119
    come = [math.exp(-3) * 3**k / math.factorial(k) for k in range(40)]
    for _ in range(400):
        stay = [sum(state[:5])] + state[5:] + [0.0] * 4
        state = [sum(stay[n - k] * come[k] for k in range(min(n, 39) + 1)) for n in range(120)]
    a(10, _count(line, 0, 1.05, 400)[0] == 4 and _near(zeros, [-0.360, -0.129 + 0.409j, -0.129 - 0.409j], 8e-4) and _near(chance, state[:4], 1e-4) and _all([(C, "0.510"), (chance[0], "0.034"), (chance[2], "0.174"), (chance[3], "0.194"), (1 - state[0] * math.exp(3), "0.32"), (1 - sum(state[:5]), "0.32"), (1.05**4, "1.216"), (math.exp(0.15), "1.162"), (cubic[1], "0.619"), (cubic[2], "0.277"), (cubic[3], "0.066")]) and close(chance[1], 0.1075, abs_=5.1e-4), says="(a) 1.216 > 1.162, so 4. (b) P is finite there. (c) 0.034, 0.108, 0.174, 0.194. (d) In 32 per cent of the minutes. (e) C = 0; the queue grows without end.")
    quiet = [_root(lambda z: 3 * z * z - (16 + 8j) * z + 12 + 24j, z) for z in (3.9 + 1j, 1.4 + 1.7j)]
    a(11, _near(quiet, [3.88 + 0.97j, 1.46 + 1.70j], 0.006) and all(abs(sum(1 / (z - c) for c in (0, 6, 2 + 4j))) < 1e-9 for z in quiet) and _same(sum(quiet), (16 + 8j) / 3, 1e-9) and _same(quiet[0] * quiet[1], 4 + 8j, 1e-9), says="(b) n − 1. (c) 3z² − (16 + 8i)z + 12 + 24i = 0. (e) Nowhere; close together they cancel.")
    four = lambda z: z**4 - 6 * z + 3  # noqa: E731
    a(12, _count(four, 0, 2, 100)[0] == 4 and _count(four, 0, 1, 100)[0] == 1 and _all([(_root(four, 0.5).real, "0.51"), (_root(four, 1.6).real, "1.60"), (abs(_root(four, -1 + 1.6j)), "1.91"), (math.sqrt(0.047 / 80), "0.024")]) and all(abs(f(1.963 + t).real - (-0.053 + 80 * t * t)) < 0.012 for t in (-0.03, 0, 0.03)), says="(a) 4. (b) 1 and 3. (c) −ε/f′(a). (d) ±i√ε, a thousand times as far. (e) 1.963 ± 0.024i.")
    cosines = [1, 0, -1 / 2, 0, 1 / 24, 0, -1 / 720]
    power = lambda n: cosines if n == 1 else _times(power(n - 1), cosines)  # noqa: E731
    tree = [n ** (n - 1) / math.factorial(n) for n in range(1, 60)]
    T = sum(v * 0.3 ** (k + 1) for k, v in enumerate(tree))
    a(13, close(power(3)[2] / 3, -1 / 2) and close(power(5)[4] / 5, 13 / 24) and close(power(7)[6] / 7, -541 / 720) and _near(tree[:4], [1, 1, 1.5, 8 / 3]) and close(T, 0.3 * math.exp(T), abs_=1e-6) and _all([(1 / math.e, "0.368")]), says="(a) y/eⁿ⁺¹. (c) The number at yⁿ⁻¹ of (cos y)ⁿ. (d) −½ and 13/24. (e) nⁿ⁻¹/n!, up to 1/e.")

    # the paper
    gate = lambda n: _tag(lambda z: ((z - 2) / (z - 1) / (z - 3), 1 / (z - 1) / (z - 3))[n], 3)  # noqa: E731
    a("paper, two rows", _near([gate(0), gate(1)], [0.5, 0.5], 1e-9), says="The tag is ½ in all four places.")
    half_circle = ((0.183434642495649, 0.362683783378361), (0.525532409916328, 0.313706645877887), (0.796666477413626, 0.222381034453374), (0.960289856497536, 0.101228536290376))
    eight = [(e(-0.5j * pi * (s * x - 1)), v) for x, v in half_circle for s in (1, -1)]
    rough = lambda t: sum(v / 2 * (u / (u - t)).real for u, v in eight)  # noqa: E731
    a("paper, the gate", _all([(rough(1.3), "0.00085"), (rough(2), "-0.00002"), (rough(0), "1.000"), (rough(1), "0.50")]), says="At t = 1.3 only 0.00085 is left")
    n = 4000
    turn = [pi * (1 - (k + 0.5) / n) for k in range(n)]
    printed = sum(-1j * e(1j * t) * pi / n * (e(-1j * t) - e(1j * t)) for t in turn) / -2j / pi
    right = sum(-1j * e(1j * t) * pi / n * e(-1j * t) - (1j * e(-1j * t) * pi / n) * e(1j * t) for t in turn) / -2j / pi
    a("paper, the smallest matrix", _same(-sum(v / 2 for _u, v in eight), -1, 1e-9) and _same(printed, 0.5, 1e-6) and _same(right, 1, 1e-9), says="The printed sum gives −1, the printed integral ½.")
    a("paper, the times", _all([(523 / 7.8, "67"), (5492 / 12.2, "450")]) and close(3.0e-6 / 2.9e-12, 1e6, rel=0.05), says="that is times 67")


# ----- 18.8 real integrals by residues -----


def _round_trip(f, n=2000):
    """The integral of f over a whole round."""
    return 2 * math.pi * sum(f(2 * math.pi * k / n) for k in range(n)) / n


def _whole(f, n=4000):
    """The integral of a fraction from -infinity to infinity, with x = tan t."""
    steps = (math.pi * ((k + 0.5) / n - 0.5) for k in range(n))
    return math.pi / n * sum(f(math.tan(t)) / math.cos(t) ** 2 for t in steps)


def _waves(f, far=300.0, h=0.02):
    """The integral of a waving function over the whole line, faded out gently far away."""
    n = int(2.2 * far / h)
    return h * math.fsum(f((k + 0.5) * h) * math.exp(-(((k + 0.5) * h / far) ** 6)) for k in range(-n, n))


def _lid(f, r, n=6000):
    """The integral over the upper half circle from r to -r."""
    turns = (cmath.exp(1j * math.pi * (k + 0.5) / n) for k in range(n))
    return 1j * math.pi / n * sum(f(r * u) * r * u for u in turns)


def _mean_power(e, power, n=4000):
    return _round_trip(lambda t: (1 + e * math.cos(t)) ** -power, n) / 2 / math.pi


def _light(x):
    return (cmath.sin(x) / x) ** 2 if x else 1.0


def _rail(x, b=math.sqrt(1.25)):
    """The depth of the rail as a share of the depth below the wheel."""
    return math.exp(-b * x) * (math.cos(b * x) + math.sin(b * x))


@page(S + "real-integrals-by-residues/")
def _(a):
    pi, e = math.pi, cmath.exp
    a("step 1, the gauge", _all([(_mean_power(0.6, 1), "1.25"), (0.25 / 1.1, "0.23"), (math.log(1.1) / math.acosh((100 + 121 - 0.36) / 220), "1.2498")]) and _same(_tag(lambda z: 1 / 0.3 / (z + 3) / (z + 1 / 3), -1 / 3), 1.25), says="**An empty tank is shown as 23 per cent full.**")
    a("step 1, the table", _all([(_mean_power(v, 1), s) for v, s in ((0.1, "1.005"), (0.2, "1.021"), (0.4, "1.091"), (0.8, "1.667"), (0.9, "2.294"))]), says="| 0.9 | 2.294 |")
    quart = lambda z: 1 / (1 + z**4)  # noqa: E731
    a("step 2, the lid", close(_whole(quart), pi / math.sqrt(2), rel=1e-9) and _all([(pi / math.sqrt(2), "2.221"), (10 * pi / 9999, "0.003")]) and abs(_lid(quart, 10)) < 0.0032 and _same(sum(_tag(quart, e(1j * pi * k / 4)) for k in (1, 3)), -1j * math.sqrt(2) / 4), says="That is 2.221.")
    loud = lambda z: cmath.cos(z) / (1 + z * z)  # noqa: E731
    a("step 3, the loud lid", all(close(_road(loud, -r, r, 400).real, x, abs_=6e-4) and close(_lid(loud, r).real, y, abs_=6e-4) for r, x, y in ((2, 1.457, 3.391), (5, 1.086, 3.762), (10, 1.149, 3.699), (20, 1.160, 3.688))), says="| 20 | 1.160 | 3.688 |")
    calm = lambda k: lambda x: math.cos(k * x) / (1 + x * x)  # noqa: E731
    a("step 3, the quiet lid", _all([(pi / math.e, "1.156"), (_waves(calm(1)), "1.156")]) and all(close(_waves(calm(k)), pi * math.exp(-k), abs_=2e-3) for k in (2, 3)), says="**π/e = 1.156**")
    si = lambda k: lambda x: math.sin(k * x) / x  # noqa: E731
    a("step 4", close(_waves(si(1)), pi, abs_=1e-6) and close(_waves(si(-2)), -pi, abs_=1e-6), says="So I = π for the whole line")
    root = lambda b: 2 * _whole(lambda u: abs(u) ** (2 * b - 1) / (1 + u * u), 40000) / 2  # noqa: E731
    a("step 5, the seam", close(root(0.5), pi, rel=1e-9) and close(root(0.75), pi / math.sin(0.75 * pi), rel=1e-2), says="so}\\quad I = \\pi$$")
    arch = lambda x: _road(lambda t: cmath.exp(-x * cmath.sin(t)), 0, pi, 200).real  # noqa: E731
    a("Jordan's lemma", all(2 * t / pi <= math.sin(t) + 1e-12 for t in (k * pi / 200 for k in range(101))) and all(r * arch(r) <= pi * (1 - math.exp(-r)) for r in (0.5, 2, 9, 40)), says="Up to 90 degrees sin t is at least 2t/π.")

    # example 1
    m, k = 20, 20 * (4 * pi) ** 2
    down = lambda c: lambda w: k - m * w * w + 1j * c * w  # noqa: E731
    size = lambda c, w: abs((k + 1j * c * w) / down(c)(w)) ** 2  # noqa: E731
    sums = {c: _whole(lambda t: size(c, 15 * t) * 15, 40000) for c in (50, 100, 251, 600, 1250)}  # noqa: B023
    a("example 1, the sum", all(close(v, pi * (k / c + c / m), rel=1e-6) for c, v in sums.items()) and _all([(k, "3158"), (math.sqrt(k * m), "251"), (math.sqrt(10), "3.2")]) and close(math.sqrt(k * m) / 2 / math.sqrt(k * m), 0.5), says="c = \\sqrt{km} = 251")
    typical = {c: math.sqrt(0.1 / 4 / pi * v) for c, v in sums.items()}
    beyond = 2 * _road(lambda w: size(251, w.real), 200 * pi, 20000, 4000).real / sums[251]
    a("example 1, the table", _all([(typical[50], "1.28"), (typical[100], "0.96"), (typical[251], "0.79"), (typical[600], "0.94"), (typical[1250], "1.28")]) and beyond < 0.01, says="| 251 | **0.79 m/s²** |")

    # example 2
    EI, K, P, b = 6.4e6, 4e7, 1e5, math.sqrt(1.25)
    beam = lambda x: P / 2 / pi * _whole(lambda t: 3 * math.cos(3 * t * x) / (EI * (3 * t) ** 4 + K), 20000)  # noqa: E731
    a("example 2, the shape", all(close(beam(x), P * b / 2 / K * _rail(x), abs_=2e-8) for x in (0, 1, 2.5)) and _all([((K / 4 / EI) ** 0.25, "1.118"), (beam(0) * 1000, "1.40"), (beam(1) * 1000, "0.61"), (_rail(1), "0.437")]), says="**Answer:** 1.40 mm, and 0.61 mm one metre away.")
    a("example 2, lifted", _all([(3 * pi / 4 / b, "2.11"), (pi / b, "2.81"), (_rail(pi / b), "-0.043"), (-1.3975 * _rail(pi / b), "0.060"), (K * 6e-5, "2400"), (_rail(2.5), "-0.037"), (1.3975 * (1 + _rail(2.5)), "1.35")]), says="**Answer:** Beyond 2.11 m; most at 2.81 m, by 0.060 mm.")

    # example 3
    mid = _road(_light, -pi, pi, 40).real
    a("example 3, the slit", _all([(mid, "2.836"), (mid / pi, "0.903")]) and close(_waves(lambda x: (1 - math.cos(2 * x)) / 2 / x / x, 2000, 0.05), pi, abs_=2e-3) and all(close(_road(_light, -r, r, 200).real, v, abs_=6e-4) and _same(_lid(_light, r), -v, 6e-4) for r, v in ((2, 2.690), (5, 2.949), (10, 3.037))) and _same(_tag(lambda z: (1 - e(2j * z)) / 2 / z / z, 0), -1j), says="**90.3 per cent**")
    a("what people get wrong", 10900 < math.cosh(10) < 11100, says="If the size is 11,000, this is no quiet side.")

    # the problems
    five = lambda t: 5 + 4 * math.cos(t)  # noqa: E731
    a(1, _near([_round_trip(lambda t: 1 / five(t)), _round_trip(lambda t: 1 / (2 + math.sin(t))), _round_trip(lambda t: math.cos(t) / five(t)), _round_trip(lambda t: five(t) ** -2)], [2 * pi / 3, 2 * pi / math.sqrt(3), -pi / 3, 10 * pi / 27], 1e-9) and _all([(2 * pi / math.sqrt(3), "3.628"), (10 * pi / 27, "1.164"), (5 / 27, "0.185")]), says="(a) 2π/3. (b) 2π/√3. (c) −π/3. (d) 10π/27.")
    nine = lambda g: lambda z: g(z) / (z * z + 9)  # noqa: E731
    under = lambda f: _lid(lambda z: -f(-z), 60)  # noqa: E731
    slow = nine(lambda z: z * e(1j * z))
    a(2, abs(_lid(nine(lambda z: 1), 60)) < 0.06 and _same(_lid(nine(lambda z: z), 60), 1j * pi, 0.02) and abs(_lid(slow, 60)) < 0.06 and abs(under(nine(lambda z: e(-2j * z)))) < 0.01 and abs(_lid(nine(cmath.sin), 20)) > 0.5, says="(a) both. (b) neither, it is worth πi or −πi. (c) only above. (d) only below.")
    a(3, _near([_whole(lambda x: 1 / (x * x + 4 * x + 13)), _whole(lambda x: (x * x + 1) ** -2), _whole(lambda x: x * x / (x * x + 1) / (x * x + 4)), _whole(lambda x: 1 / (x * x + 9)) / 2], [pi / 3, pi / 2, pi / 3, pi / 6], 1e-9), says="(a) π/3. (b) π/2. (c) π/3. (d) π/6; only an even function may be halved.")
    a(4, _near([_waves(lambda x: math.cos(2 * x) / (x * x + 9)), _waves(lambda x: x * math.sin(x) / (x * x + 1)), _waves(calm(3)), _waves(lambda x: math.cos(x) / (x * x + 2 * x + 5))], [pi / 3 * math.exp(-6), pi / math.e, pi * math.exp(-3), pi / 2 * math.exp(-2) * math.cos(1)], 1e-5) and _all([(pi / 3 * math.exp(-6), "0.0026"), (pi / math.e, "1.156"), (pi * math.exp(-3), "0.156"), (pi / 2 * math.exp(-2) * math.cos(1), "0.115")]), says="(c) πe⁻³, lid below. (d) (π/2)e⁻² cos 1.")
    a(5, _near([_waves(si(3)), _waves(lambda x: math.sin(x) / x / (x * x + 1)), _waves(lambda x: math.cos(pi * x / 2) / (1 - x * x))], [pi, pi * (1 - 1 / math.e), pi], 1e-5) and _all([(pi * (1 - 1 / math.e), "1.986")]) and _same(_lid(lambda z: 1 / (z - 2), 4000), 1j * pi, 2e-3), says="(a) π, for every positive factor. (b) π(1 − 1/e). (c) π. (d) The lid is worth πi.")
    J = {v: [_mean_power(v, n, 20000) for n in (1, 2, 3)] for v in (0.5, 0.8, 0.95)}
    h0 = {v: j[1] / j[2] for v, j in J.items()}
    load = {v: _round_trip(lambda t: math.cos(t) * ((1 + v * math.cos(t)) ** -2 - h0[v] * (1 + v * math.cos(t)) ** -3), 20000) / 2 / pi for v in J}  # noqa: B023
    a(6, all(close(h0[v], 2 * (1 - v * v) / (2 + v * v), rel=1e-9) and close(load[v], v / (2 + v * v) / math.sqrt(1 - v * v), rel=1e-9) for v in J) and _all([(h0[0.8], "0.273"), (load[0.5], "0.257"), (load[0.8], "0.505"), (load[0.95], "1.048"), (4 * J[0.8][0] - 3 * h0[0.8] * J[0.8][1], "2.88")]), says="(c) 0.273. (d) 0.257, 0.505, 1.048. (e) 2.88 against 1.67.")
    kT, C = 4.14e-21, 5e-15
    heat = lambda R: _whole(lambda x: 4 * kT * R / (1 + x * x)) / 2 / (2 * pi * R * C)  # noqa: E731
    a(7, close(heat(1e4), kT / C, rel=1e-9) and close(heat(5e3), kT / C, rel=1e-9) and _all([(math.sqrt(kT / C) * 1000, "0.91"), (math.sqrt(kT * C) / 1.6e-19, "28"), (math.sqrt(2 * kT * C) / 1.6e-19, "40")]), says="(b) kT/C. (c) Nothing changes. (d) 0.91 mV, 28 electrons.")
    life = lambda n: _road(lambda x: 1 / (1 + x**n), 0, 1, 60).real + _road(lambda y: y ** (n - 2) / (1 + y**n), 0, 1, 60).real  # noqa: E731
    a(8, all(close(life(n), pi / n / math.sin(pi / n), rel=1e-9) for n in (2, 3, 5)) and _all([(life(3), "1.209"), (4 * life(3), "4.84"), (4 * life(2), "6.28")]), says="(c) 4.84 years.")

    def shed(n, at, parts=3600):
        """Principal value: places of equal distance on both sides of the bad one."""
        full = [math.cos(n * t) / (math.cos(t) - math.cos(at)) for t in (at + 2 * pi * (j + 0.5) / parts for j in range(parts))]
        return math.fsum(full) * 2 * pi / parts / 2

    gust = 4 * 4000 / (1.2 * 25 * 15 * pi)
    drag = lambda s: _road(lambda t: (cmath.sin(t) + 3 * s * cmath.sin(3 * t)) * (cmath.sin(t) + s * cmath.sin(3 * t)), 0, pi, 40).real / (pi / 2)  # noqa: E731
    a(9, all(close(shed(n, 2 * pi * 200 / 3600), pi * math.sin(n * pi / 9) / math.sin(pi / 9), abs_=1e-6) for n in (0, 1, 2, 5)) and _all([(gust, "11.3"), (gust / 30, "0.38"), (4000 * gust / 30 / 25, "60"), (4000 * gust / 30 / 25 * (15 / 18) ** 2, "42")]) and all(close(drag(s), 1 + 3 * s * s, rel=1e-9) for s in (0.2, -0.2)), says="(c) 11.3 m²/s and 0.38 m/s. (d) 60 N; 42 N. (e) 1 + 3s².")
    row = lambda h, x: math.fsum(h / (h * h + (n + x) ** 2) for n in range(-40000, 40001)) + 2 * h / 40000.5  # noqa: E731
    high = [math.atanh(math.sqrt(q)) / pi for q in (0.9, 0.99)]
    a(10, all(close(row(h, 0), pi / math.tanh(pi * h), rel=1e-6) and close(row(h, 0.5), pi * math.tanh(pi * h), rel=1e-4) for h in (0.25, 1)) and _all([(high[0], "0.579"), (high[1], "0.953"), (40 * high[0], "23"), (40 * high[1], "38")]), says="(b) π coth πh. (c) π tanh πh. (d) 23 cm and 38 cm. (e) No.")
    bell = lambda q: _waves(lambda x: math.cos(q * x) / math.cosh(min(abs(x), 300)), 60)  # noqa: E731
    a(11, all(close(bell(q), pi / math.cosh(pi * q / 2), abs_=1e-6) for q in (0, 1, 2)) and _all([(bell(1), "1.252")]), says="(c) π/cosh(πk/2); the area is π.")
    home = lambda n: _round_trip(lambda t: math.cos(t) ** n, 400) / 2 / pi  # noqa: E731
    a(12, all(close(home(2 * q), math.comb(2 * q, q) / 4**q) for q in range(1, 6)) and close(sum(0.6**n * home(n) for n in range(80)), 1.25, rel=1e-9) and close(1 - math.sqrt(1 - 0.36), 0.2), says="(c) r = 1 − √(1 − s²), 0.2.")
    odd = (3, 5, 7, 9, 11, 13, 15)
    many = lambda ds: (1 + 2 * math.fsum(math.sin(x) / x * math.prod(math.sin(x / d) * d / x for d in ds) for x in range(1, 4000))) / pi  # noqa: E731
    gap = sum(1 / d for d in odd) - 1
    lost = 2 * gap**7 / math.factorial(7) * math.prod(d / 2 for d in odd)
    a(13, _all([(sum(1 / d for d in odd[:-1]), "0.955"), (1 + gap, "1.0218"), (lost / 2 * 1e12, "7.35"), (lost * 1e11, "1.47")]) and close(many(odd[:-1]), 1, abs_=2e-14) and close(1 - many(odd), lost, rel=1e-2) and math.prod(odd) == 2027025, says="(d) 0.955 < 1 < 1.022. (e) 1.47·10⁻¹¹ of the whole.")

    # the paper
    turn = lambda x: _road(lambda t: e(1j * (t + x * e(1j * t))), 0, pi, 60) / 2j  # noqa: E731
    five_ = (abs(_road(lambda t: e(5j * e(1j * t)), 0, pi, 60)), arch(5), 2 * _road(lambda t: cmath.exp(-5 * cmath.sin(t)), 0, pi / 2, 60).real, 2 * _road(lambda t: cmath.exp(-10 * t / pi), 0, pi / 2, 60).real, pi * (1 - math.exp(-5)) / 5)
    a("the paper", all(_same(turn(x), math.sin(x) / x) for x in (0.5, 3, 8)) and _all([(v, s) for v, s in zip(five_, ("0.042", "0.421", "0.421", "0.624", "0.624"))]) and 10 + 8 + 8 + 16 == 42 and 10 + 8 + 8 + 8 == 34 and 9 + 15 + 4 == 28 and 20 + 15 - 3 == 32 and 58 + 20 + 30 == 108, says="For X = 5 the five numbers are 0.042, 0.421, 0.421, 0.624 and 0.624")


# ----- 18 mixed practice -----


def _through(points, heights, x):
    """The one polynomial through all the points, read at x (Lagrange)."""
    total = 0.0
    for a, h in zip(points, heights):
        part = h
        for b in points:
            if b != a:
                part *= (x - b) / (a - b)
        total += part
    return total


def _brackets(numbers):
    """The numbers in front of the powers in the product of all 1 + z^k."""
    out = [1]
    for k in numbers:
        out = [(out[n] if n < len(out) else 0) + (out[n - k] if n >= k else 0) for n in range(len(out) + k)]
    return out


def _mean_round(fn, n=4000):
    """The mean of a function of the angle over a whole round."""
    return sum(fn(2 * math.pi * (k + 0.5) / n) for k in range(n)) / n


@page(S + "mixed-practice/")
def _(a):
    root, ln, exp, pi, sin, cos, tan, atan = math.sqrt, math.log, math.exp, math.pi, math.sin, math.cos, math.tan, math.atan
    turn = lambda x: cmath.exp(2j * pi * x)  # noqa: E731
    many = lambda f, middle, r, places: _count(f, middle, r, places)[0]  # noqa: E731

    # 1 the shortest way, tested the long way
    ring = lambda f, r, n=720: 2j * pi / n * sum(f(r * turn(k / n)) * r * turn(k / n) for k in range(n))  # noqa: E731
    a(1, _same(ring(lambda z: z.conjugate(), 3), 18j * pi, 1e-9) and _same(ring(lambda z: cmath.exp(z * z), 2), 0, 1e-9) and close(abs(2 - 1j), root(5)) and _same((1 + 1j) ** 3, -2 + 2j, 1e-12) and _same(_tag(lambda z: cmath.exp(z) / z**4, 0, 1.0), 1 / 6, 1e-9) and many(lambda z: z**7 + 10 * z + 1, 0, 1, 720) == 1 and abs(_waves(lambda x: cos(2 * x) / (x * x + 9)) - pi / 3 * exp(-6)) < 1e-5 and rounds_to(pi / 3 * exp(-6), "0.0026"), says="(a) 18πi. (b) 0. (c) 50. (d) √5. (e) −2 + 2i. (f) 1/6. (g) No. (h) One. (i) π e⁻⁶/3 = 0.0026.")
    # 2 six rings of arrows
    turns = [many(f, 0, 1, 720) for f in (lambda z: z + 0.5, lambda z: 1 / z**2, lambda z: z + 2, lambda z: z**2, lambda z: 1 / z, lambda z: (z - 0.3) / (z + 0.3))]
    twelve = [turn(k / 12) for k in range(12)]
    a(2, turns == [1, -2, 0, 2, -1, 0] and all(_same(1 / z, z.conjugate(), 1e-12) for z in twelve) and all(((z - 0.3) / (z + 0.3)).real > 0 for z in twelve) and _same(sum(z + 2 for z in twelve) / 12, 2, 1e-12), says="(a) 1 G, 2 F, 3 A, 4 B, 5 C and D, 6 E. (b) +1, −2, 0, +2, −1, 0. (c) On a ring of another size. (d) By a loop, the mean of z · f(z), which is 0 for A and −0.6 for E, or by the value in the middle: zeros minus nails is 0 in both.")
    # 3 the painter's rags
    until = lambda u: ln((u + 1) ** 2 / (u * u - u + 1)) / 6 + (atan((2 * u - 1) / root(3)) + pi / 6) / root(3)  # noqa: E731
    whole = 2 * pi / (3 * root(3))
    a(3, close(until(1e6), whole, rel=1e-6) and rounds_to(whole, "1.2092") and rounds_to(2.5 * whole, "3.02") and rounds_to(2.5 * until(1), "2.09") and rounds_to(150 * (whole - until(1)), "56") and rounds_to(150 / 18, "8") and rounds_to(150 * (whole - until(3)), "8.2") and rounds_to(150 * (whole - until(5)), "3") and rounds_to(pi / 50 / sin(pi / 50), "1.00"), says="(a) T times the integral of 1/(1 + u³). (b) 2π/(3√3) = 1.209, so 3.02 h. (c) After 2.09 h, then 56 minutes. (d) 8 minutes. (e) It goes to T. (f) The rule ends at the fire; the time is good, and a warm hand is no alarm.")
    # 4 the mower: turns of the arrow of the speed
    speeds = (lambda t: complex(-1.25 * sin(t), 0.85 * cos(t)), lambda t: complex(1.3 * cos(t), 1.9 * cos(2 * t)), lambda t: 1j * (turn(t / 2 / pi) + 1.6 * turn(t / pi)), lambda t: 1j * (2 * turn(t / pi) - 1.2 * turn(-t / 2 / pi)))
    a(4, [round(_turns(0, [f(2 * pi * k / 400) for k in range(400)])) for f in speeds] == [1, 0, 2, 2] and many(lambda z: z + 2 * 0.45 * z * z, 0, 1, 720) == 1 and many(lambda z: z + 2 * 0.55 * z * z, 0, 1, 720) == 2, says="(a) z′, and its turns round 0. (b) 1, 0, 2, 2. (c) Once for a < ½, twice for a > ½, with a tip at ½. (d) 40 laps the other way; eights from the start. (e) No twist, but it winds round the tree once in each eight.")
    # 5 the diver
    k8, k3 = (2 * pi / 8) ** 2 / 9.81, (2 * pi / 3) ** 2 / 9.81
    a(5, rounds_to(k8, "0.0629") and rounds_to(exp(-10 * k8), "0.53") and rounds_to(ln(10) / k8, "37") and rounds_to(exp(-10 * k3), "0.011") and rounds_to(exp(-pi), "0.043") and rounds_to(2 * pi / k8, "100") and rounds_to(exp(-12 * k8), "0.47"), says="(a) It has a slope, and that is the same as both. (b) ωA $$e^{-kd}$$; it goes round in a circle. (c) 0.53 m; 37 m. (d) One per cent. (e) 4.3 per cent is left. (f) Circles through the bottom; it holds only in deep water.")
    # 6 the price of a rose
    price = [5.0, 5.0, 5.0, 9.0]
    for _ in range(400):
        price.append(0.5 * price[-1] + 0.3 * price[-4] + 1)
    other = [5.0, 9.0]
    for _ in range(100):
        other.append(1.2 * other[-1] - 0.5 * other[-2] + 1.5)
    largest = _root(lambda z: z**4 - 0.5 * z**3 - 0.3, 1.0).real
    a(6, close(price[-1], 5) and close(other[-1], 5) and min(other) < 5 and many(lambda z: z**4 - 0.5 * z**3 - 0.3, 0, 0.93, 720) == 4 and 0.93**4 > 0.5 * 0.93**3 + 0.3 and rounds_to(ln(10) / -ln(0.93), "32") and rounds_to(largest, "0.905") and rounds_to(ln(10) / -ln(largest), "23") and rounds_to(root(0.5), "0.71"), says="(a) 5 euros. (b) z⁴ = 0.5z³ + 0.3. (c) 0.8 < 1, so all four are inside: it calms down to 5. (d) At most 32 weeks. (e) No: size 0.71, it swings to 5 euros.")
    # 7 nickel at the corners
    grow = lambda alpha: 180 / alpha - 1  # noqa: E731
    a(7, close(grow(270), -1 / 3) and close(grow(90), 1) and close(grow(180), 0, abs_=1e-12) and close(grow(360), -0.5) and close(10 * 8 ** (1 / 3), 20) and close(10 / 8, 1.25) and close(10 * 64 ** (1 / 3), 40), says="(a) $$z^{\\pi/\\alpha}$$; $$r^{\\pi/\\alpha-1}$$. (b) −1/3, 1, 0, −1/2. (c) 20 and 1.25 µm; 40 µm. (d) The ratio stays; round the edges, or help with anodes. (e) The heat runs in the wall, and there the angle is 270°.")
    # 8 the table with a slip
    f = lambda z: z**3 - 10 * z  # noqa: E731
    seen = {complex(x, y): f(complex(x, y)) for x in range(4) for y in range(4)}
    seen[2 + 1j] = -13 + 1j
    miss = {z: sum(seen[z + s] for s in (1, 1j, -1, -1j)) / 4 - seen[z] for z in (1 + 1j, 2 + 1j, 1 + 2j, 2 + 2j)}
    a(8, _same(f(2 + 1j), -18 + 1j, 1e-9) and _same(miss[2 + 1j], -5, 1e-9) and _same(miss[1 + 1j], 1.25, 1e-9) and _same(miss[2 + 2j], 1.25, 1e-9) and _same(miss[1 + 2j], 0, 1e-9) and rounds_to((sum(cmath.exp(0.1 * s) for s in (1, 1j, -1, -1j)).real / 4 - 1) * 1e6, "4"), says="(a) Only h⁴, h⁸ and so on; the fourth slope is 0. (b) At 2 + i, −18 + i. (c) 2i or 1 + 3i is too large by 8. (d) The four corners. (e) By 4 · 10⁻⁶; yes.")
    # 9 the autopilot
    book = lambda u: u - u**3 / 3 + 2 * u**5 / 15 - 17 * u**7 / 315 + 62 * u**9 / 2835  # noqa: E731
    late = lambda u: 1 - 2 * exp(-2 * u) + 2 * exp(-4 * u)  # noqa: E731
    a(9, rounds_to(4 * math.tanh(10 / 12), "2.73") and rounds_to(4 * book(10 / 12), "2.73") and rounds_to(4 * math.tanh(25 / 12), "3.88") and rounds_to(4 * book(25 / 12), "45") and rounds_to(6 * pi, "18.8") and rounds_to(18 + abs(complex(18, 6 * pi)), "44") and rounds_to(4 * late(10 / 12), "2.77") and rounds_to(4 * late(25 / 12), "3.878") and rounds_to(4 * math.tanh(25 / 12), "3.878"), says="(a) 2.73 and 2.73; 3.88 and 45. (b) No: up to 18.8 s, nails at ±iπ/2. (c) The nail at an imaginary time. (d) Up to 44 s. (e) For all t > 0; 2.77 and 3.878.")
    # 10 the sail
    high = lambda z: (2.6 + 0.1 * z + z * z / 45).real  # noqa: E731
    a(10, all(close(high(3 * turn(k / 24)), 2.6 + 0.3 * cos(2 * pi * k / 24) + 0.2 * cos(4 * pi * k / 24)) for k in range(24)) and close(0.1 + 2 * -2.25 / 45, 0, abs_=1e-12) and close(0.05 * 22.5, 1.125) and rounds_to(high(-2.25), "2.49") and rounds_to(4.125 / 7.5, "0.55") and rounds_to(min(high(3 * turn(k / 720)) for k in range(720)), "2.34"), says="(a) 2.6 m. (b) 2.6 + 0.1z + z²/45. (c) No. (d) At −2.25, a saddle. (e) A disc of 1.1 m round it. (f) Tilt it by more than 0.55 m instead of 0.3.")
    # 11 three averages
    big, e = 2.22, 0.848
    small = big * root(1 - e * e)
    a(11, rounds_to(small, "1.18") and close(_mean_round(lambda t: big * (1 - e * e) / (1 + e * cos(t))), small) and close(_mean_round(lambda t: big * (1 - e * cos(t)) ** 2), big * (1 + e * e / 2)) and rounds_to(big * (1 + e * e / 2), "3.02") and close(_mean_round(lambda t: (1 - e * cos(t)) / (big * (1 - e * cos(t))) ** 2), 1 / (big * small)) and rounds_to(root(big * small), "1.62") and rounds_to(big**1.5, "3.3"), says="(a) b = 1.18. (b) a = 2.22, by the two foci. (c) a(1 + e²/2) = 3.02. (d) Cato. (e) 1/(ab); a circle of radius 1.62.")
    # 12 the lamp on the scales
    ways = _brackets(range(1, 11))
    a(12, sum(ways) == 1024 and [sum(ways[r::5]) for r in range(5)] == [208, 204, 204, 204, 204] and sum(ways[0::10]) == 104 and ways[20] == 31 and len(ways) == 56 and sum(ways[20::36]) == 31 and sum(ways[20::35]) == 32, says="(a) The ways with the total n. (b) The number of ways with a multiple of 5. (d) 208, and 204 for each other remainder. (e) 104. (f) 31; 36 places.")
    # 13 true, false, or it depends
    stormy = lambda z: cmath.sin(1 / (1 - z))  # noqa: E731
    a(13, _same(ring(lambda z: 1 / z**2, 1), 0, 1e-9) and close(abs(cmath.exp(1j * (2 + 1j))), exp(-1)) and all(abs(stormy(1 - 1 / (pi * n))) < 1e-9 for n in (1, 2, 3)) and rounds_to(1 - 1 / pi, "0.68"), says="(a) True. (b) False. (c) True for the largest; for the smallest only without a zero. (d) Up to a constant, if there is no hole. (e) Only for real z. (f) False. (g) Only if it crosses no tag. (h) Only where f′ is not 0. (i) Only if they crowd inside.")
    # 14 the bend in the track
    a(14, rounds_to(pi / ln(3), "2.86") and rounds_to(0.5 * pi / ln(3), "1.43") and rounds_to(100 * (ln(3) - 1), "10") and rounds_to(2 / ln(3), "1.82") and rounds_to((2 / ln(3)) ** 2, "3.3") and rounds_to(2 / (3 * ln(3)), "0.61") and rounds_to(pi / ln(1.5), "7.75") and rounds_to(2 / (4 * ln(1.5)), "1.23") and rounds_to(ln(3) / pi, "0.35"), says="(b) ln z; 2.86 squares, 1.43 mΩ. (c) 10 per cent too much. (d) 1.82 times, the heat 3.3 times. (e) 7.75 squares and only 1.23 times. (f) 0.35; the product is 1.")
    # 15 the cable in the pillar
    four = [complex(11.3, 29.2), complex(10.1, 41.0), complex(14.4, 48.5), complex(38.7, 48.3)]
    ones = sum(0.1 * 1j**k * v for k, v in enumerate(four)) / 4
    twos = sum(0.01 * (-1) ** k * v for k, v in enumerate(four)) / 4
    true = lambda z: -1.2j / (z - (0.02 - 0.05j)) + 18 + 40j  # noqa: E731
    a(15, _same(ones, 0.105 - 1.198j, 6e-4) and _same(twos / ones, 0.020 - 0.050j, 5e-4) and all(_same(true(0.1 * 1j**k), v, 0.08) for k, v in enumerate(four)), says="(a) Nothing. (b) 0.105 − 1.198i, about 6 A. (c) 2 cm east, 5 cm south. (d) Both get the factor 1/(1 − (a/r)⁴). (e) No: there and back cancel.")
    # 16 six lines
    a(16, _same(ring(lambda z: 1 / (z * z + 1), 2), 0, 1e-9) and _same(ring(lambda z: cmath.sin(z) / z**2, 5), 2j * pi, 1e-9) and rounds_to(math.sinh(5), "74") and _same(sum(cmath.exp(1.5j * t) * 1j for t in [-pi + 2 * pi * (k + 0.5) / 4000 for k in range(4000)]) * 2 * pi / 4000, -4j / 3, 1e-5), says="(a) Right. (b) Infinite; −2 for a road round the nail. (c) 2πi. (d) −4i/3 with the seam in the west. (e) No, a slope in one point is not enough. (f) No, 0 is not inside the region.")
    # 17 doses in the fridge
    bites = lambda n: exp(-2) * 2**n / math.factorial(n)  # noqa: E731
    tail = lambda n: 1 - sum(bites(k) for k in range(n))  # noqa: E731
    lid = lambda n: exp(n - 2) * (2 / n) ** n  # noqa: E731
    a(17, all(rounds_to(lid(n), s) and rounds_to(tail(n), t) for n, s, t in ((8, "0.0062", "0.0011"), (9, "0.00145", "0.00024"), (10, "0.00031", "0.00005"))) and lid(10) < 0.001 < lid(9) and tail(9) < 0.001 < tail(8) and close(lid(2), 1), says="(b) $$e^{2(r-1)}/r^n$$, best at r = n/2. (c) Because $$r^{k-n}\\ge1$$. (d) 9 doses by the guarantee, 8 really. (e) Bites in groups do not follow Poisson's rule.")
    # 18 twelve rods
    warm = lambda x, rods, amp, half: -amp * ln(abs(1 - (x * turn(half / (2 * rods))) ** rods))  # noqa: E731
    a(18, rounds_to(warm(0.5, 12, 20, 0), "0.005") and rounds_to(warm(0.9, 12, 20, 0), "6.6") and rounds_to(warm(0.9, 12, 20, 1), "-5.0") and rounds_to(warm(0.8, 12, 20, 0), "1.4") and rounds_to(warm(0.8, 12, 20, 1), "-1.3") and rounds_to(warm(0.8, 6, 40, 0), "12.2") and rounds_to(warm(0.8, 6, 40, 1), "-9.3") and rounds_to(exp(-2 * pi), "0.002") and rounds_to(20 * ln(3), "22"), says="(a) −A ln $$\\lvert z^{12}-R^{12}\\rvert$$. (b) 0.005 degrees; +6.6 and −5.0. (c) +1.4/−1.3 against +12.2/−9.3. (d) One spacing away the rods are no longer seen. (e) 22 degrees.")
    # 19 the camera
    p = lambda s, K: s**4 + 2 * s**3 + 6 * s * s + 5 * s + K  # noqa: E731
    half_disc = lambda K, r=30.0: round(sum(cmath.phase(p(b, K) / p(c, K)) for c, b in zip(rim(r), rim(r)[1:] + rim(r)[:1])) / (2 * pi))  # noqa: E731
    rim = lambda r: [complex(0, r - 2 * r * k / 6000) for k in range(6000)] + [r * cmath.exp(1j * pi * (k / 2000 - 0.5)) for k in range(2000)]  # noqa: E731
    a(19, half_disc(4) == 0 and half_disc(8.7) == 0 and half_disc(8.8) == 2 and half_disc(12) == 2 and _same(p(1j * root(2.5), 8.75), 0, 1e-9) and rounds_to(10 / (2 * pi / root(2.5)), "2.5"), says="(a) All zeros on the left. (b) +90, −90; +180 for a pair on the left. (c) Four to the left. (d) Yes. (e) K < 8.75; it swings 2.5 times a second. (f) No turn; two.")
    # 20 the ditch
    hill = lambda x: 20 / (1 + x * x)  # noqa: E731
    six, more = [-5, -3, -1, 1, 3, 5], list(range(-5, 6))
    chart = lambda pts, x: _through(pts, [hill(v) for v in pts], x)  # noqa: E731
    a(20, rounds_to(chart(six, 0), "11.3") and rounds_to(chart(six, 4), "-0.96") and rounds_to(hill(4), "1.18") and rounds_to(chart(more, 4.5), "31.6") and rounds_to(hill(4.5), "0.94") and rounds_to(chart(more, 4.7), "39"), says="(b) 11.3 m instead of 20; −0.96 m instead of 1.18. (c) 31.6 m instead of 0.94. (d) The nails ±i. (e) More points at the ends, or short pieces.")
    # 21 two whirls
    strong = 2 * pi * 0.2 * 0.075
    x, y, b = 0.1 / root(1 - 0.01 / 9), 3.0, 0.1
    for _ in range(200000):
        r2, h = x * x + y * y, 0.0005
        dx, dy = strong / (4 * pi) * x * x / (y * r2), -strong / (4 * pi) * y * y / (x * r2)
        u, v = x + h / 2 * dx, y + h / 2 * dy
        r2 = u * u + v * v
        x, y = x + h * strong / (4 * pi) * u * u / (v * r2), y - h * strong / (4 * pi) * v * v / (u * r2)
    a(21, rounds_to(strong, "0.094") and rounds_to(2 * pi * 0.1 / 0.075, "8.4") and close(1 / x**2 + 1 / y**2, 1 / b**2, rel=1e-6) and x > 2 and rounds_to(y, "0.100"), says="(a) Γ/(2πr), to the left; Γ. (b) Side by side, straight on, Γ/(2πd). (c) 0.094 m²/s. (d) Round each other, 8.4 s. (e) A mirror image of each, turning the other way. (f) To 10 cm; then they part along the wall.")
    # 22 a hundred coin tosses
    sign, seed = [], 7
    for _ in range(100):
        seed = (1103515245 * seed + 12345) % 2**31
        sign.append(1 if seed >> 16 & 1 else -1)
    poly = lambda z: sum(c * z ** (99 - k) for k, c in enumerate(sign))  # noqa: E731
    a(22, many(poly, 0, 2, 4000) == 99 and many(poly, 0, 0.5, 4000) == 0 and many(poly, 0, 1.5, 4000) >= 94 and many(poly, 0, 2 / 3, 4000) <= 5 and close(_mean_round(lambda t: ln(abs(turn(t / 2 / pi) - 1.7))), ln(1.7)) and close(_mean_round(lambda t: ln(abs(turn(t / 2 / pi) - 0.6))), 0, abs_=1e-9) and int(0.5 * ln(100) / ln(1.5)) == 5, says="(a) r⁹⁹ is larger than the rest. (b) The same for 1/z. (c) 1. (d) Mean value of ln(z − a) or ln(1 − $$\\bar a$$z). (e) At most 5. (f) At most 5; at least 89 of 99.")
    # 23 the pedal
    step = lambda z, w: (1 - w * z) / (z - w)  # noqa: E731
    holes = lambda w: [2 * atan((1 - w) / (1 + w) * tan(k * pi / 8)) for k in (1, 3)]  # noqa: E731
    a(23, all(close(abs(step(turn(k / 17), 0.8)), 1) for k in range(17)) and many(lambda z: step(z, 0.8), 0, 1, 720) == -1 and all(abs(1 + step(cmath.exp(1j * v), w) ** 4) < 1e-9 for w in (0.8, 0.9) for v in holes(w)) and all(rounds_to(v / (2 * pi) * 44100, s) for v, s in zip(holes(0.8) + holes(0.9), ("646", "3679", "306", "1774"))), says="(a) (1 − az)/(z − a). (b) It changes only the times. (c) Zero 1/a, nail a; one turn to the right. (d) Two. (e) 646 and 3,679 Hz; 306 and 1,774 Hz. (f) Three.")
    # 24 three old friends
    G = math.gamma
    a(24, all(close(G(s) * G(1 - s), pi / sin(pi * s)) for s in (0.1, 0.3, 0.5, 0.77)) and close(G(0.5), root(pi)) and close(pi / 3 / sin(pi / 3), whole) and all(close(math.prod(sin(pi * k / n) for k in range(1, n)), n / 2 ** (n - 1)) and close(math.prod(G(k / n) for k in range(1, n)), (2 * pi) ** ((n - 1) / 2) / root(n)) for n in (2, 3, 5, 8)) and all(close(1e-6 * G(-m + 1e-6), (-1) ** m / math.factorial(m), rel=1e-4) for m in range(5)), says="(a) π/sin πs. (b) √π, the area of the bell. (c) By x = uⁿ; Problem 3. (d) $$(2\\pi)^{(n-1)/2}/\\sqrt n$$. (e) At 0, −1, −2, …, with the tags (−1)ᵐ/m!; no zero.")


# ----- 18.10 paper lab -----


def _pocket(strength):
    return lambda z: -strength * (1 + z / 10) ** 2 / (1 + z) ** 3


def _howls(w, top=1e5, n=20000):
    """Turns of the arrow from 1 to w on the way down the imaginary axis (howling waves)."""
    span, total, old = math.asinh(top), 0.0, w(1j * top) - 1
    for k in range(1, n + 1):
        new = w(1j * math.sinh(span * (1 - 2 * k / n))) - 1
        total += cmath.phase(new / old)
        old = new
    return total / (2 * math.pi)


def _rook_sums(table):
    ways = {0: 1}
    for row in table:
        after = dict(ways)
        for used, value in ways.items():
            for j, entry in enumerate(row):
                if not used >> j & 1:
                    after[used | 1 << j] = after.get(used | 1 << j, 0) + value * (entry - 1)
        ways = after
    out = [0] * (len(table) + 1)
    for used, value in ways.items():
        out[bin(used).count("1")] += value
    return out


def _path(table):
    """Coefficients of per(J + z(A - J)), lowest power first."""
    n = len(table)
    return [math.factorial(n - k) * r for k, r in enumerate(_rook_sums(table))]


def _all_roots(numbers, rounds=200):
    """All zeros of a polynomial, highest power first (Weierstrass's method)."""
    p = [c / numbers[0] for c in numbers]
    at = [(0.4 + 0.9j) ** k * (1 + max(abs(c) for c in p) ** (1 / (len(p) - 1))) for k in range(len(p) - 1)]
    for _ in range(rounds):
        for k, z in enumerate(at):
            value = 0
            for c in p:
                value = value * z + c
            at[k] = z - value / math.prod(z - v for j, v in enumerate(at) if j != k)
    return at


def _permanent(table):
    return sum(math.prod(table[i][s[i]] for i in range(len(table))) for s in itertools.permutations(range(len(table))))


def _log_list(g, m):
    """The first m terms of the list of ln(g(z)/g(0))."""
    c = [x / g[0] for x in g] + [0] * m
    f = [0]
    for k in range(1, m + 1):
        f.append(c[k] - sum(j * f[j] * c[k - j] for j in range(1, k)) / k)
    return f[1:]


_NIGHTS = [[0.9, 1, 0.8], [1, 0.9, 0.9], [0.8, 1, 1]]
_ONES = [[int(i == j) for j in range(4)] for i in range(4)]


@page(S + "paper-lab/")
def _(a):
    # 1 and 2: the list, the formula, two loops
    total = lambda q, n: sum(q**k for k in range(n + 1))  # noqa: E731
    a(1, _all([(total(0.8, n), s) for n, s in ((1, "1.8"), (2, "2.44"), (3, "2.95"), (10, "4.57"))]) and [total(-2, n) for n in (1, 2, 3, 10)] == [-1, 3, -5, 683] and [total(2, n) for n in (1, 2, 3, 10)] == [3, 7, 15, 2047] and close(1 / (1 - 0.8), 5) and close(1 / 3, 1 / (1 + 2)), says="(a) 1.8, 2.44, 2.95, 4.57; −1, 3, −5, 683; 3, 7, 15, 2,047; (b) 5, ⅓ and −1; (c) the list is wrong about −2, the formula is wrong about 2; (d) a state that would keep itself up but is never reached")
    x = [1]
    for _k in range(4):
        x.append(1 - 2 * x[-1])
    v, h = 0.0, 1e-4
    for _k in range(int(5 / h)):
        v += h * (-v - 2 * (1 + v))
    a(2, x == [1, -1, 3, -5, 11] and close(1 + v, 1 / 3, rel=1e-3) and abs(-2 * cmath.exp(-1j * math.pi) - 2) < 1e-12, says="(a) 1, −1, 3, −5, 11; (b) x = ⅓ + ⅔$$e^{-3t}$$, and it becomes ⅓; (c) loop A at ω = π, 3π, 5π, … with the factor 2, loop B never; (d) it names one rate, and a disturbance contains them all")
    # 3 and 4: single trips
    hill = lambda n, t: math.exp(-t) * t**n / math.factorial(n)  # noqa: E731
    trip = lambda n, t: _road(lambda u: math.exp(-(t - u.real)) * hill(n - 1, u.real), 0, t, 200).real  # noqa: E731
    a(3, _all([(hill(n, n), s) for n, s in ((1, "0.368"), (2, "0.271"), (3, "0.224"))]) and all(close(trip(n, 1.7), hill(n, 1.7), rel=1e-6) for n in (1, 2, 3)) and close(sum(hill(n, 2.5) for n in range(60)), 1), says="(a) f₁ = B²t$$e^{-\\alpha t}$$, f₂ = ½B³t²$$e^{-\\alpha t}$$, in general (42); (b) at t = n/α, with the heights 1, 0.368, 0.271, 0.224 times α; (c) every trip dies out, the sum dies out for B < α, stays for B = α and runs away for B > α; (d) new trips come up while the old ones sink")
    share = [math.exp(-6) * 6**n / math.factorial(n) for n in range(40)]
    a(4, rounds_to(math.exp(6), "403") and rounds_to(math.exp(3), "20") and rounds_to(sum(share[:12]), "0.980") and rounds_to(sum(share[:13]), "0.991") and sum(share[:12]) < 0.99 < sum(share[:13]), says="(a) integrate the bound of the trip before; (b) at most 403 B, really 20 B; (c) twelve; (d) the sum exists at every time, but nothing is said about late times; the old list has no time in it")
    # 5 and 6: the far road, two formulas
    B, al = 2.0, 1.0
    w = lambda z: B / (z + al)  # noqa: E731
    a(5, rounds_to(math.sqrt(3), "1.73") and abs(w(1.7320508j)) - 1 < 1e-6 and abs(_tag(lambda z: w(z) / (1 - w(z)) * cmath.exp(0.7 * z), 1, 0.5) - 2 * math.exp(0.7)) < 1e-9 and close(1 / (1 - w(0)), -1) and all(abs(w(4 * cmath.exp(1j * k / 10))) < 1 for k in range(-15, 16)), says="(a) outside the circle round −α with radius 2α; $$\\lvert \\omega\\rvert$$ ≤ 1.73 α does not belong to it; (b) on s+, and the sum is F/(1 − w); (c) at z = α, with 2α$$e^{\\alpha t}$$, and nothing is left; (d) 0 after the blow and −2α$$e^{\\alpha t}$$ before it, an answer before the question")
    slope = lambda z: -B / (z + al) ** 2  # noqa: E731
    s = -sum(1.3 / (n + 1) * B * math.exp(-1.3) * (B * 1.3) ** n / math.factorial(n) for n in range(60))
    a(6, abs(_tag(lambda z: slope(z) / (1 - w(z)) * cmath.exp(1.3 * z), 1, 0.5) + math.exp(1.3)) < 1e-9 and close(s, -math.exp(-1.3) * (math.exp(2.6) - 1)) and close(-w(1) / slope(1), B), says="(a) $$-r\\,e^{z_jt}$$, the minus is missing; (b) minus, by adding the trips; (c) it ought to be B$$e^{(B-\\alpha)t}$$, and (39) needs w′ in the denominator and a minus in front; (d) no, the rule only asks whether a growing term exists")
    # 7 and 8: the rule, equal stages
    turns = lambda f: round(_howls(f), 3)  # noqa: E731
    a(7, turns(lambda z: 0.5 / (z + 1)) == 0 and turns(w) == 1 and all(close(abs(w(1j * y) - 1), 1) for y in (0.3, 1, 7)), says="(a) the places with w = 1 on the right, and there are no nails because the network alone comes to rest; (b) w is nearly 0 there; the picture of the imaginary axis is enough; (c) the point 1 lies inside for B > α; (d) no, then the arrow must turn once for each nail, the other way round")
    edge = lambda m: math.cos(math.pi / m) ** -m  # noqa: E731
    stage = lambda G, m: (lambda z: -G / (1 + z) ** m)  # noqa: E731
    a(8, _all([(edge(3), "8"), (edge(4), "4"), (edge(6), "2.37"), (edge(10), "1.65"), (edge(100), "1.05")]) and turns(stage(900, 2)) == 0 and turns(stage(7.9, 3)) == 0 and turns(stage(8.1, 3)) == 2 and turns(stage(3.9, 4)) == 0 and turns(stage(4.1, 4)) == 2 and close((-1 + 2**0.5 * cmath.exp(0.25j * math.pi)).real, 0, abs_=1e-12), says="(a) two stages turn by less than half a circle; stable for every B; (b) ω = α tan(180°/m); 8, 4 and 2.37; (c) −α + B/√2 ± iB/√2; (d) it must be B/√2 − α; (e) the limit goes to 1, a pure delay")
    # 9 and 10: the hall, the lazy stage
    late = 6.3 / 340
    tone = 6 / late
    gain = 0.7 + 0.55 * (tone - 300) / 25
    a(9, close(6.8 / 340, 0.02) and rounds_to(325 * 0.02, "6.5") and rounds_to(325 * late, "6.02") and rounds_to(tone, "324") and rounds_to(gain, "1.22") and rounds_to(math.log(2) / math.log(gain) * late, "0.06"), says="(a) the two cases stand crosswise, a rate with AJ ≥ 1 means unstable; (b) all crossings go the same way and cannot cancel; (c) 300, 350 and 400 Hz, no howl, and 325 Hz comes back upside down; (d) 324 Hz comes back in step with 1.22, and it howls; (e) keep every tone below 1")
    most = lambda tau: 2 / tau + 4 + 2 * tau  # noqa: E731
    lazy = lambda G, tau: (lambda z: -G / ((1 + z) * (1 + tau * z) ** 2))  # noqa: E731
    a(10, close(most(1), 8) and rounds_to(most(1 / 48), "100") and rounds_to(most(1 / 12), "28.2") and turns(lazy(99, 1 / 48)) == 0 and turns(lazy(101, 1 / 48)) == 2 and turns(lazy(100, 1 / 12)) == 2 and turns(lazy(28, 1 / 12)) == 0, says="(a) ω² = (1 + 2τ)/τ², G = 2/τ + 4 + 2τ; (b) 8 ✓, and τ about 1/48; (c) the limit falls to 28, it howls; (d) one lazy stage, all others much faster")
    # 11 and 12: the pocket
    r8, r35 = math.sqrt(8), math.sqrt(35)
    root = lambda A: [z for z in _all_roots([1, 3 + A / 100, 3 + A / 5, 1 + A]) if z.real > 1e-9]  # noqa: E731
    in_step = lambda A, rate, y: (_pocket(A)(rate + 1j * y))  # noqa: E731
    a(11, _same(_pocket(100)(1j * r8), 4, 1e-9) and _same(_pocket(100)(1j * r35), 0.625, 1e-9) and [turns(_pocket(A)) for A in (10, 100, 200)] == [0, 2, 0] and [len(root(A)) for A in (10, 24.9, 25.1, 159, 161, 200)] == [0, 0, 2, 2, 0, 0] and close((0.37 - 0.27) / 0.004, 25) and close((0.37 + 0.27) / 0.004, 160), says="(a) A/25 and A/160; (b) 0.4 and 0.0625; 4 and 0.625; 8 and 1.25; (c) none, two, none; stable, unstable, stable; (d) A = 25 and A = 160; (e) a growing wave would have to come back in step and exactly once as strong, and it is out of step before that")
    a("11 in step at a growth of 0.1", abs(in_step(200, 0.1, 3.67).imag) < 0.02 and rounds_to(in_step(200, 0.1, 3.67).real, "4.1") and abs(in_step(200, 0.1, 5.05).imag) < 0.02 and rounds_to(in_step(200, 0.1, 5.05).real, "1.8") and all(in_step(200, 0.2, y / 50).imag > 0 or in_step(200, 0.2, y / 50).real < 0 for y in range(1, 3000)), says="At σ = 0.2 there is no rate in step any more.")
    a(12, _pocket(200)(1j * r8).real > 7.99 and turns(_pocket(200)) == 0 and turns(_pocket(100)) == 2 and all(turns(stage(G, 3)) == 0 for G in (1, 3, 7)), says="(a) wherever the angle turns back, as in Figures 3 and 4; (b) it begins to howl and goes on; (c) it passes through the howling band; (d) no, less strength is safe there")
    # 13 and 14: where the rule ends
    grow = lambda A, e: (-(2 + e - A) + math.sqrt((2 + e - A) ** 2 - 8 * e * (1 - A))) / (4 * e)  # noqa: E731
    a(13, rounds_to(grow(3, 0.01), "51.4") and rounds_to(-100 / grow(3, 0.01), "-1.94") and rounds_to(grow(3, 0.001), "501") and grow(1.01, 1e-3) > 0 and turns(lambda z: 3 * (1 + z) / ((1 + 2 * z) * (1 + 0.01 * z))) == 1, says="(a) (A − 1)/(2 − A), it agrees; (b) one should not; (c) −1.94 and +51.4; (d) the product of the roots is negative for A > 1; the smaller ε, the faster; (e) leaving out is allowed only where it can be shown to shift and not to create")
    boat = lambda c: (lambda z: z + c * cmath.exp(-z))  # noqa: E731
    a(14, rounds_to(math.pi / 2, "1.571") and rounds_to(2.5 * math.pi, "7.85") and rounds_to(4.5 * math.pi, "14.1") and abs(boat(math.pi / 2)(0.5j * math.pi)) < 1e-12, says="(a) a huge half circle through the left side; (b) at ω = π/2 with 2c/π, so c < 1.571; (c) the same limit, and the next pairs at 7.85 and 14.1")
    # 15 and 16: the permanent, the mirror
    year = 3.156e7
    a(15, close(_permanent(_NIGHTS), 4.716) and rounds_to(math.factorial(20) / 1e9 / year, "77") and rounds_to(20 * 2**20 / 1e6, "21") and rounds_to(60 * 2**60 / 1e18, "69") and 2150 < 60 * 2**60 / 1e9 / year < 2250 and rounds_to(math.factorial(60) / 1e81, "8"), says="(a) 4.716; (b) the average number of plans that work, no chance; that there is a plan is certain; (c) it goes from 2 to 4, so rows must not be added; (d) 77 years and 8·10⁸¹ products; with Ryser a fiftieth of a second and 2,200 years")
    p, q = (1 + 1j) / 2, (1 - 1j) / 2
    a(16, abs(_permanent([[p, q], [q, p]])) < 1e-12 and rounds_to(abs(p - 1), "0.707") and close(4 * math.asin(math.sqrt(0.5)), math.pi), says="(a) 0, they always leave together, marbles would part in half of the cases; (b) 0.707, so δ must be smaller; (c) between ±arcsin δ, and 4 arcsin δ must reach 180°")
    # 17 and 18: the walk from J
    g = _path(_NIGHTS)
    a(17, _near(g, [6, -1.4, 0.12, -0.004], 1e-9) and close(sum(g), 4.716) and rounds_to((20 * 19 * 18 * 17) ** 2 / 24 / 1e8, "5.6"), says="(a) k rooks and (n − k)! ways for the rest; (b) −0.7, 0.12 and −0.004, g = 6 − 1.4z + 0.12z² − 0.004z³; (c) 5.6·10⁸")
    f = _log_list(g, 5)
    sums = [math.log(6) + sum(f[:m]) for m in (1, 2, 3)]
    a(18, _all([(f[0], "-0.23333"), (2 * f[1], "-0.01444"), (6 * f[2], "-0.00141"), (math.exp(sums[0]), "4.7513"), (math.exp(sums[1]), "4.7171"), (math.exp(sums[2]), "4.71604"), (6 * (1 - 0.7 / 9) ** 3, "4.706")]), says="(a) −0.23333, −0.01444, −0.00141; (b) 4.7513, 4.7171, 4.71604; (c) all plans, each factor with the average deviation; (d) n times the list of ln(1 + b)")
    # 19 to 21: the nearest zero
    bound = lambda n, m, b: n / ((m + 1) * b**m * (b - 1))  # noqa: E731
    leash = lambda b: 1.4 * b + 0.12 * b * b + 0.004 * b**3  # noqa: E731
    zeros = _all_roots(g[::-1])
    a(19, rounds_to(min(abs(z) for z in zeros), "10") and _all([(bound(3, 1, 10), "0.017"), (bound(3, 2, 10), "0.0011"), (bound(3, 3, 10), "0.00008"), (sums[0] - math.log(4.716), "0.0075"), (sums[1] - math.log(4.716), "0.00024"), (sums[2] - math.log(4.716), "0.00001"), (leash(3.2), "5.84"), (leash(3.3), "6.07"), (bound(3, 2, 3.2), "0.044")]), says="(a) a geometric tail for each of at most n zeros; (b) 10 away; 0.017, 0.0011, 0.00008 against 0.0075, 0.00024, 0.00001; (c) β = 3.2; (d) no, 0.2 is too far from 1; (e) an error η of f is a factor $$e^{\\eta}$$ of per A")
    two = sum(-2 / k * 2 ** (-k / 2) * math.cos(math.pi * k / 4) for k in range(1, 9))
    ones = _path(_ONES)
    tail = lambda m: math.log(24) + sum(_log_list(ones, m))  # noqa: E731
    fixed = [sum(1 for s in itertools.permutations(range(4)) if sum(s[i] == i for i in range(4)) == j) for j in range(5)]
    a(20, rounds_to(math.log(2) + two, "0.0013") and fixed == [9, 8, 6, 0, 1] and ones == [24, -72, 84, -44, 9] and rounds_to(min(abs(z) for z in _all_roots(ones[::-1])), "0.966") and _all([(tail(3), "-1.16"), (tail(8), "0.01"), (tail(10), "0.50"), (tail(100), "-1.70"), (tail(300), "595")]), says="(a) 1 ± i, the sum gives 0.0013; (b) 6 orders with two fixed, 8 with one, 9 with none; (c) a zero at the distance 0.966, so the list diverges at 1; (d) a coincidence, later the sums run away")
    need = lambda n, b: next(m for m in range(999) if bound(n, m, b) < 0.01)  # noqa: E731
    count = lambda n, m: math.perm(n, m) ** 2 / math.factorial(m)  # noqa: E731
    a(21, need(20, 195 / 190) == 225 and [need(n, 3.9) for n in (20, 40)] == [4, 5] and [need(n, 10) for n in (20, 40)] == [2, 3] and _all([(count(20, 4) / 1e8, "6"), (count(40, 5) / 1e13, "5"), (count(20, 2) / 1e4, "7"), (count(40, 3) / 1e8, "6"), (20 * 2**20 / 1e7, "2"), (40 * 2**40 / 1e13, "4")]) and need(310, 195 / 190) > 310 and need(320, 195 / 190) < 320, says="(a) the polynomial has only the degree 20, so 225 slopes are absurd; (b) 4 and 5; (c) 2 and 3, and then it beats the exact method by far; (d) the powers of β have to beat n; between a power and an exponential")
    # 22 and 23: arrows in a fan
    old = lambda t, d: 2 * d / ((1 - d) * math.sqrt(math.cos(t + 2 * math.asin(d))))  # noqa: E731
    seen, t = [], 0.0
    for _k in range(4):
        t = old(t, 0.1)
        seen.append(t)
    a(22, _all([(seen[0], "0.2245"), (seen[1], "0.2328"), (seen[2], "0.2333"), (seen[3], "0.2333"), (old(0, 0.3), "0.947"), (old(old(0, 0.3), 0.3), "7.03"), (2 * math.sqrt(0.5), "1.41"), (math.sqrt(3), "1.73"), (old(0.7611, 0.195), "0.7611")]) and min(old(k / 1000, 0.1953) - k / 1000 for k in range(1100)) < 0 < min(old(k / 1000, 0.1955) - k / 1000 for k in range(1100)), says="(a) each scalar product is at least cos α times the lengths; (b) it promises 1.41, the sum is 1.73; (c) θ must come out no larger than it went in; (d) 0.2333, and it bursts; (e) it is just below the largest δ for which there is a fixed point, 0.1954")
    new = lambda t, d: 2 * d / ((1 - d) * math.cos(t / 2 + math.asin(d)))  # noqa: E731
    a(23, _all([(new(1.0724, 0.27), "1.0724"), (math.cos(math.radians(30)), "0.866"), (math.cos(math.radians(45)), "0.707")]) and min(new(k / 1000, 0.2795) - k / 1000 for k in range(1500)) < 0 < min(new(k / 1000, 0.2797) - k / 1000 for k in range(1500)) and close(2 * math.asin(0.5 / math.cos(math.pi / 4)), math.pi / 2), says="(a) shadows on the middle line; 0.866 against 0.707 and 0.707 against 0; (b) three arrows at 120° cancel; (c) 1.0724 comes back ✓; (d) the leash δ$$\\lvert u\\rvert$$/cos(θ/2), seen from 0; (e) 2 arcsin 0.7071 = 90°, so entries within ½ of 1 never give 0")
    # 24 and 25: the question, both papers
    block = lambda m: [[p if (i < m) == (j < m) else q for j in range(2 * m)] for i in range(2 * m)]  # noqa: E731
    u, r = 0.6 + math.sqrt(0.29) * 1j, 0.3
    three = [[u, u.conjugate(), r], [u.conjugate(), r, u], [r, u, u.conjugate()]]
    a(24, abs(_permanent(block(3))) < 1e-9 and abs(_permanent(block(2))) > 0.9 and all(abs(sum(math.comb(m, k) ** 2 * (-1) ** (m - k) for k in range(m + 1))) == 0 for m in (1, 3, 5, 7)) and abs(_permanent(three)) < 1e-12 and close(max(abs(x - 1) for row in three for x in row), 0.7) and rounds_to(abs(u - 1), "0.671"), says="(a) four choices and four orders; (b) i/2 and −i/2, and the terms cancel in pairs; (c) no, there are zeros at the distance 0.7071 for 6, 10, 14, … rows; (d) the permanent is 0 and the largest distance 0.7")
    way = lambda z: sum(c * z**k for k, c in enumerate(ones))  # noqa: E731
    ring = lambda deg: way(cmath.exp(1j * math.radians(deg)))  # noqa: E731
    a(25, _same(way(1), 1, 1e-9) and _same(way(1j), -51 - 28j, 1e-9) and _same(way(-1), 233, 1e-9) and _same(ring(30), -0.85 + 0.54j, 6e-3) and _same(ring(60), -14.5 + 2.6j, 0.06) and _same(ring(120), -30.5 - 127.3j, 0.06) and _same(ring(150), 123.9 - 160.5j, 0.08) and [round(_count(way, 0, R, 720)[0], 2) for R in (0.9, 1, 1.7)] == [0, 2, 4] and round(_count(lambda z: sum(c * z**k for k, c in enumerate(g)), 0, 3.2, 720)[0], 2) == 0, says="(a) 1, −51 − 28i, 233, and two turns; (b) two zeros inside, as in Problem 20; (c) none, the leash is too short; (d) Nyquist counts turns for one loop, Barvinok bounds a whole crowd; (e) if $$\\lvert AJ\\rvert$$ < 1 for all ω the loop is stable")
