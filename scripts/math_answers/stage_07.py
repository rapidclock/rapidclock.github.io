"""Answer checks of Stage 7, Complex numbers."""

from __future__ import annotations

import cmath
import math
from itertools import pairwise

from . import F, close, page, rounds_to

S = "/math/complex-numbers/"


def _all(pairs):
    """True when every (value, shown) pair rounds as shown."""
    return all(rounds_to(value, shown) for value, shown in pairs)


def _same(z, w, tol=1e-9):
    """Two complex numbers agree."""
    return abs(z - w) <= tol


class G:
    """An exact complex number a + bi with fractions as parts."""

    def __init__(self, a, b=0):
        self.a, self.b = F(str(a)), F(str(b))

    def __add__(self, o):
        return G(self.a + o.a, self.b + o.b)

    def __sub__(self, o):
        return G(self.a - o.a, self.b - o.b)

    def __mul__(self, o):
        return G(self.a * o.a - self.b * o.b, self.a * o.b + self.b * o.a)

    def __pow__(self, k):
        out = G(1)
        for _ in range(k):
            out = out * self
        return out

    def __eq__(self, o):
        return self.a == o.a and self.b == o.b

    __hash__ = None


def _roots2(a, b, c):
    """Both solutions of a z^2 + b z + c = 0, the one with the plus sign first."""
    r = cmath.sqrt(b * b - 4 * a * c)
    return (-b + r) / (2 * a), (-b - r) / (2 * a)


def _cubic(p, q):
    """The three solutions of x^3 = p x + q by the formula, with u v = p / 3."""
    root = cmath.sqrt((q / 2) ** 2 - (p / 3) ** 3)
    u = complex(q / 2 + root) ** (1 / 3)
    if abs(u) < 1e-12:
        u = complex(q / 2 - root) ** (1 / 3)
    turn = complex(-0.5, math.sqrt(3) / 2)
    return [u * turn**k + p / 3 / (u * turn**k) for k in range(3)]


def _solves(p, q, *found):
    """The formula's three solutions are the ones shown, in any order."""
    left = _cubic(p, q)
    for z in found:
        best = min(left, key=lambda w: abs(w - z))
        if abs(best - z) > 1e-7:
            return False
        left.remove(best)
    return True


# ----- 7.1 why i had to be invented -----


@page(S + "why-i-had-to-be-invented/")
def _(a):
    r2, r3, r6, r15 = map(math.sqrt, (2, 3, 6, 15))

    def ball(h, s):
        return h**3 - 3 * h * h + 4 * s

    a("table", _all(zip((ball(h, 0.6) for h in (0, 1, 1.1, 1.13, 1.14, 1.2, 2)), ("2.4", "0.4", "0.101", "0.012", "-0.017", "-0.192", "-1.6"), strict=True)), says="| 2.4 | 0.4 | 0.101 | 0.012 | −0.017 | −0.192 | −1.6 |")
    a("densities", all(close((1 - 2 * s) ** 2 - 1, d) for s, d in ((0.1, -0.36), (0.5, -1), (0.6, -0.96), (0.9, -0.36), (1.2, 0.96))) and rounds_to(min(_cubic(3, 2 - 4 * 1.2), key=lambda z: abs(z.imag)).real, "-2.08"), says="$$y = -2.08$$")
    a("cardano", close((1 + r3) ** 3, 10 + math.sqrt(108)) and close((1 - r3) ** 3, 10 - math.sqrt(108)) and _all(((math.sqrt(108), "10.3923"), (10 + math.sqrt(108), "20.3923"), (1 + r3, "2.7321"), (r3 - 1, "0.7321"))) and _solves(-6, 20, 2, -1 + 3j, -1 - 3j), says="$$2 + (-1 + 3i) + (-1 - 3i) = 0$$")
    a("bombelli", G(2, 1) ** 2 == G(3, 4) and G(2, 1) ** 3 == G(2, 11) and _solves(15, 4, 4, -2 + r3, -2 - r3) and _all(((-2 + r3, "-0.268"), (-2 - r3, "-3.732"))), says="4, −0.268 and −3.732")
    a("rules", G(3, 2) + G(1, -5) == G(4, -3) and G(3, 2) * G(1, -5) == G(13, -13) and G(0, 1) ** 23 == G(0, -1) and close(math.sqrt(0.96), 0.9798, rel=1e-4), says="= 13 - 13i")
    a("tens", _same(_roots2(1, -10, 40)[0], 5 + r15 * 1j) and _same((5 + r15 * 1j) * (5 - r15 * 1j), 40), says="= 25 - (-15) = 40")
    # the derivation, tried on sample numbers
    u, v = 1.7, -0.4
    x0 = u + v
    a("derivation", close((u + v) ** 3, 3 * u * v * (u + v) + u**3 + v**3) and close(x0 * x0 - 4 * (x0 * x0 - 3 * u * v), -3 * (u - v) ** 2), says="= -3\\,(u - v)^2")
    # examples
    s = 0.876096
    a("oak", G("0.28", "0.96") ** 2 == G("-0.8432", "0.5376") and G("0.28", "0.96") ** 3 == G("-0.752192", "-0.658944") and close(1.56**2 * 1.44 / 4, s) and _all(((0.752192**2, "0.565793"), (1 - 0.752192**2, "0.434207"), (0.658944**2, "0.434207"), ((-0.56 + math.sqrt(0.56**2 + 4 * 2.6864)) / 2, "1.3828"), ((-0.56 - math.sqrt(0.56**2 + 4 * 2.6864)) / 2, "-1.9428"))) and close(1.504384 / 0.56, 2.6864), says="$$h = 2.3828$$ and $$h = -0.9428$$")
    a("bus", _same(_roots2(1, -12, 40)[0], 6 + 2j) and close(20 + 0.5 * 36 - 36, 2) and rounds_to(math.sqrt(40), "6.32") and G(6, 2) ** 2 == G(32, 24), says="= 6 \\pm 2i")
    three = [math.degrees(math.acos(-0.2)) / 3 + 120 * k for k in range(3)]
    ys = [2 * math.cos(math.radians(t)) for t in three]
    a("ball", _all(zip(three + ys, ("33.846", "153.846", "273.846", "1.6611", "-1.7952", "0.1341"), strict=True)) and _solves(3, -0.4, *ys) and rounds_to(complex(0.06707, -0.99775).__pow__(3).real, "-0.2000") and rounds_to(complex(0.06707, -0.99775).__pow__(3).imag, "0.9798"), says="| 273.846° | 0.1341 | 1.1341 |")
    # the problems
    i = G(0, 1)
    a(1, i**7 == G(0, -1) and i**102 == G(-1) and G(0, 3) ** 2 == G(-9) and G(0, -2) ** 3 == G(0, 8) and G(2, 5) + G(4, -7) == G(6, -2) and G(2, 5) * G(4, -7) == G(43, 6) and G(1, 1) ** 2 == G(0, 2) and G(1, -2) ** 3 == G(-11, 2) and _same(cmath.sqrt(-50), 5 * r2 * 1j) and _same(cmath.sqrt(-8) * cmath.sqrt(-2), -4), says="(a) $$-i$$. (b) −1. (c) −9. (d) $$8i$$. (e) $$6 - 2i$$. (f) $$43 + 6i$$. (g) $$2i$$. (h) $$-11 + 2i$$. (i) $$5\\sqrt{2}\\,i$$. (j) −4.")
    a(2, _same(_roots2(1, 0, 49)[0], 7j) and _same(_roots2(1, -6, 13)[0], 3 + 2j) and _same(_roots2(2, 2, 5)[0], -0.5 + 1.5j) and _same(_roots2(1, -2, 5)[0], 1 + 2j), says="(a) $$\\pm 7i$$. (b) $$3 \\pm 2i$$. (c) $$-0.5 \\pm 1.5i$$. (d) $$1 \\pm 2i$$.")
    a(3, 14**2 - 3**3 == 169 and _solves(9, 28, 4, -2 + r3 * 1j, -2 - r3 * 1j) and _same(4 * (-2 + r3 * 1j) * (-2 - r3 * 1j), 28), says="(a) $$D = 169$$ and $$x = 4$$. (b) $$-2 \\pm \\sqrt{3}\\,i$$. (c) Sum 0 and product 28.")
    a(4, 18**2 - 10**3 == -676 and G(3, 1) ** 3 == G(18, 26) and G(3, 1) * G(3, -1) == G(10) and _solves(30, 36, 6, -3 + r3, -3 - r3), says="(a) $$D = -676$$. (b) $$3 - i$$, because the product of the pair is $$10 = \\tfrac{p}{3}$$. (c) $$x = 6$$. (d) $$-3 \\pm \\sqrt{3}$$, and all three are real.")
    a(5, G("-0.28", "0.96") ** 3 == G("0.752192", "-0.658944") and close(2 - 4 * 0.123904, 1.504384) and close(0.44**2 * 2.56 / 4, 0.123904) and close(1 - 0.123904, 0.876096), says="(a) $$y^3 = 3y + 1.504384$$. (b) $$D = -0.434207$$, and the depth is 0.44 m. (c) 1.56 m.")
    a(6, _same(_roots2(1, -8, 18)[0], 4 + r2 * 1j) and close(45 - 20 * 4 + 2.5 * 16, 5) and close(20 * 4 - 2.5 * 16, 40) and _roots2(1, -8, 12) == (6, 2) and 20 - 5 * 2 == 10, says="(a) $$t = 4 \\pm \\sqrt{2}\\,i$$. (b) The car stops after 4 s, 5 m before the tree. (c) 40 m. (d) It hits the tree after 2 s, and the solution 6 s has no meaning on the road.")
    a(7, G(2, 3) ** 2 == G(-5, 12) and G(0, -2) ** 2 == G(-4) and G(0, 1) ** 2 == G(-1), says="(a) The step $$\\sqrt{(-1)(-1)} = \\sqrt{-1}\\cdot\\sqrt{-1}$$. (b) The solutions are $$\\pm 2i$$. (c) $$-5 + 12i$$. (d) It has three real solutions.")
    a(8, 25 - 27 == -2 and _same((-1 + r2 * 1j) ** 3, 5 + r2 * 1j) and _solves(9, 10, -2, 1 + r6, 1 - r6) and close((r6 - 2) * (r6 + 1) * (r6 + 4), 10) and _all(((r6 - 2, "0.449"), (r6 + 1, "3.449"), (r6 + 4, "6.449"), (-r6 - 2, "-4.449"), (0.449 * 3.449 * 6.449, "9.99"))), says="(a) $$y^3 = 9y + 10$$. (b) $$D = -2$$. (c) $$y = -2$$ and $$x = -5$$, which is not a side. (d) $$x = \\sqrt{6} - 2 = 0.449$$ dm.")
    w = complex(10 - math.sqrt(108)) ** (1 / 3)
    a(9, _same((1 + r3 * 1j) ** 3, -8) and rounds_to(w.real, "0.3660") and rounds_to(w.imag, "0.6340") and rounds_to(((1 + r3) * w).real, "1.000") and rounds_to(((1 + r3) * w).imag, "1.732") and close((1 + r3) * (1 - r3), -2), says="(a) Yes. (b) −2 and $$1 \\pm \\sqrt{3}\\,i$$. (c) The two cube roots do not have the product $$\\tfrac{p}{3} = -2$$. The second one must be −0.7321.")
    c = [2 * math.cos(math.radians(t)) for t in (20, 140, 260)]
    a(10, _solves(3, 1, *c) and _all(zip(c, ("1.8794", "-1.5321", "-0.3473"), strict=True)) and close(sum(c), 0, abs_=1e-9), says="(b) $$D = -\\tfrac{3}{4}$$. (c) 1.8794, −1.5321 and −0.3473, with the sum 0. (d) No, and so $$\\cos 20°$$ cannot be written with real roots.")
    a(11, _same(((1 + 1j) / r2) ** 2, 1j) and G(2, 3) ** 2 == G(-5, 12) and G(0, -1) ** 3 == i, says="(a) $$\\pm\\tfrac{1 + i}{\\sqrt{2}}$$. (b) $$\\pm(2 + 3i)$$. (c) $$(-i)^3 = i$$.")
    a(12, all(G(p, q) + G(p, -q) == G(2 * p) and G(p, q) * G(p, -q) == G(p * p + q * q) for p, q in ((2, 1), (-3, 5), (7, -4))) and all((G(p, q) ** 3).b == -((G(p, -q) ** 3).b) and (G(p, q) ** 3).a == (G(p, -q) ** 3).a for p, q in ((2, 1), (-3, 5), (7, -4))) and all(close((1 - 2 * t) ** 2 - 1, -4 * t * (1 - t)) for t in (0.1, 0.6, 1.2)), says="(a) Sum $$2a$$, product $$a^2 + b^2$$, equation $$x^2 - 2a\\,x + (a^2 + b^2) = 0$$. (b) The two cube roots can be taken as a mirror pair, so their sum is real. (c) D is zero for $$s = 0$$ and $$s = 1$$, where the ball just touches the surface from above or from below.")
    a(13, G(2, -3) + G(2, 3) == G(4) and G(2, -3) * G(2, 3) == G(13) and G(0, 4) ** 3 == G(0, -64) and G(0, -4) ** 3 == G(0, 64) and G(0, 4) ** 4 == G(256) and G(2, 1) ** 2 == G(3, 4), says="(a) $$b = -4$$ and $$c = 13$$. (b) $$z^3$$ is $$64i$$ or $$-64i$$, and $$z^4 = 256$$. (c) $$2 - i$$. (d) The question has no answer.")
    # the paper
    us = [cmath.exp(1j * math.radians(t)) for t in three]
    a("kopp", _all([(z.real, s) for z, s in zip(us, ("0.8305", "-0.8976", "0.0671"), strict=True)] + [(z.imag, s) for z, s in zip(us, ("0.5570", "0.4408", "-0.9977"), strict=True)]) and all(_same(z**3 + 1 / z**3, -0.4) for z in us), says="| 0.0671 − 0.9977 i | 0.0671 + 0.9977 i | 0.1341 |")


# ----- 7.2 arithmetic with complex numbers -----


def _norm(z):
    """a^2 + b^2 of an exact complex number."""
    return z.a * z.a + z.b * z.b


@page(S + "arithmetic-with-complex-numbers/")
def _(a):
    m = G(48, 14)
    a("opening", m * G("23.5", 13) == G(946, 953) and _norm(m) == 2500 and rounds_to(math.hypot(23.5 - 18.92, 13 - 19.06), "7.6") and round(48 * 18.92 - 14 * 19.06) == 641 and 48 * 946 + 14 * 953 == 58750 and 48 * 953 - 14 * 946 == 32500, says="= 23.5 + 13i")
    a("box", G(3, 2) * G(1, -5) == G(13, -13) and G(2, 4) * G(3, 2) == G(-2, 16) and G(3, 2) * G(3, -2) == G(13), says="= -2 + 16i")
    a("divide", rounds_to(((6 + 8j) / (3 + 2j)).real, "2.615") and rounds_to(((6 + 8j) / (3 + 2j)).imag, "0.923") and G("0.12", "-0.16") * G(3, 4) == G(1), says="= 2.615 + 0.923\\,i")
    a("parts", (G(3, 2) ** 2).a == 5 and (G(0, 1) * G(3, 2)).a == -2 and G(3, -2) * G(1, 5) == G(13, 13), says="| zw | **no** | the real part is 13, not 3 · 1 = 3 |")
    a("equations", G(2, 1) * G(2, -3) + G(3) == G(10, -4) and G(3, 4) + G(2) * G(3, -4) == G(9, -4), says="$$z = 3 + 4i$$")
    a("check", 13 * 26 == 338 == 2 * 169 and 49 + 169 == 218 and rounds_to(1300 / 169, "7.692") and rounds_to(100 / 13, "7.692"), says="$$49 + 169 = 218$$")
    # examples
    k, c = G(36, -15), G(200, 900)
    a("posts", k * G(10, 5) + c == G(635, 930) and k * G(34, 12) + c == G(1604, 822) and k * G(25, 18) + c == G(1370, 1173) and _norm(k) == 39**2 and 969**2 + 108**2 == 975**2, says="= 25 + 18i")
    a("circuit", G(8, 6) * G(0, -10) == G(60, -80) and G(10, -5) * G(8, -4) == G(60, -80) and rounds_to(1 / 0.06, "16.67") and close(1 / 0.08, 12.5) and _same(1 / (10 - 5j), 0.08 + 0.04j), says="= 10 - 5i")
    c3 = G(200, 1500)
    wrong = (759 - 612j) / (24 + 7j)
    a("mirror", k * G(10, -5) + c3 == G(485, 1170) and k * G(34, -12) + c3 == G(1244, 558) and k * G(20, -30) + c3 == G(470, 120) and _all(((wrong.real, "22.2912"), (wrong.imag, "-32.0016"), ((wrong * (10 + 25j)).real, "1022.95"), ((wrong * (10 + 25j)).imag, "237.26"))) and close(abs(wrong), 39), says="$$(485 + 1023) + (1170 + 237)\\,i = 1508 + 1407i$$")
    # the problems
    a(1, G(5, -3) - G(8, -7) == G(-3, 4) and G(4, 3) * G(2, -1) == G(11, 2) and G("0.6", "-0.8") * G("0.6", "0.8") == G(1) and G(3, -4) * G(1, 1) == G(7, -1) and G("2.2", "0.4") * G(3, 4) == G(5, 10) and G(13, -9) * G("0.2") == G("2.6", "-1.8") and G(-3, -2) * G(0, 2) == G(4, -6) and _same(((1 + 1j) / (1 - 1j)) ** 10, -1), says="(a) $$-3 + 4i$$. (b) $$11 + 2i$$. (c) 1. (d) $$3 - 4i$$. (e) $$2.2 + 0.4i$$. (f) $$13 - 9i$$. (g) $$-3 - 2i$$. (h) −1.")
    a(2, G(4, -3) * G("0.16", "0.12") == G(1) and G(4, -3) * G(1, 2) == G(10, 5) and G(4, -3) ** 2 == G(7, -24) and G(4, -3) * G(1, -2) == G(-2, -11), says="(a) $$4 + 3i$$, 25 and $$0.16 + 0.12\\,i$$. (b) $$10 - 5i$$. (c) 7 and −24. (d) $$-2 - 11i$$ and $$-2 + 11i$$, which are conjugates of each other. (e) No, 10 is not 4.")
    z = G("-0.4", "-1.2")
    a(3, G(3, -1) * G(3, 2) == G(11, 3) and G(1, -1) * z + G(3) == G(0, 2) * z - G(1) and G(3) * G(2, 3) - G(0, 1) * G(2, -3) == G(3, 7) and G(0, 1) * (G(1, -1) - G(2)) == G(1, -1), says="(a) $$3 + 2i$$. (b) $$-0.4 - 1.2i$$. (c) $$2 + 3i$$. (d) $$1 - i$$.")
    a(4, G(7, 4) * G(3, -2) == G(29, -2) and G(5, -6) * G(2, 3) == G(28, 3) and G(8, 1) * G(4, -7) == G(39, -52) and G(6, 5) * G(1, -3) == G(21, -13) and _norm(G(25, -52)) == 3329 and _norm(G(21, 13)) == 610, says="(c) is certainly wrong, and the right product is $$39 - 52i$$. (d) is wrong too: it is $$21 - 13i$$, and the check cannot see signs.")
    a(5, G(-12, 5) * G(15, 8) == G(-220, -21) and G(-12, 5) * G(7, 7) == G(-119, -49) and _norm(G(-12, 5)) == 169, says="(a) $$m = -12 + 5i$$. (b) At (11, 9). Yes, by working with differences from star P. (c) 13 pixels, and the photo is nearly upside down.")
    i1, i2 = 230 / (12.5 + 9.2j), 230 / (19.25 + 0.2j)
    a(6, _all(((i1.real, "11.93"), (i1.imag, "-8.78"), (abs(i1), "14.82"), (abs(i1) ** 2 / 2, "109.8"), (i2.real, "11.95"), (i2.imag, "-0.12"), (abs(i2), "11.95"), (abs(i2) ** 2 / 2, "71.4"), (100 * (1 - (abs(i2) / abs(i1)) ** 2), "35"))) and G("18.75") * G(12, -16) == G(12, 9) * G(0, -25), says="(a) $$11.93 - 8.78\\,i$$, 14.82 A and 109.8 W. (b) 18.75 ohms. (c) $$11.95 - 0.12\\,i$$, 11.95 A and 71.4 W. The heat in the cable falls by 35%.")
    z, seen = G(0), []
    for _k in range(5):
        z = z * z + G("0.5", "0.5")
        seen.append(z)
    w = G(0, 1)
    a(7, _all(((seen[3].a, "-1.6875"), (seen[3].b, "-0.25"), (seen[4].a, "3.285"), (seen[4].b, "1.344"), (_norm(seen[2]), "2.3125"), (_norm(seen[3]), "2.910"), (_norm(seen[4]), "12.60"))) and (w * w + w) == G(-1, 1) and G(-1, 1) ** 2 + w == G(0, -1) and G(0, -1) ** 2 + w == G(-1, 1), says="(a) It belongs to the set: the values alternate between $$-1 + i$$ and $$-i$$. (b) It leaves at step 5, with $$a^2 + b^2 = 12.60$$. (c) It belongs to the set: −1 and 0 alternate.")
    a(8, _same(1 / (2 + 3j), (2 - 3j) / 13) and _all(((2 / 13, "0.154"), (3 / 13, "0.231"))) and G(2, 1) * G(2, -1) == G(5) and G(1, 2) * G(0, 1) == G(-2, 1) and G(3, 4) ** 2 == G(-7, 24), says="(a) $$\\tfrac{2 - 3i}{13}$$. (b) $$2 + i$$. (c) $$-2 - i$$. (d) The real part is −7.")
    p = G("2.2", "0.4")
    a(9, G("0.6", "-0.8") * m == G(40, -30) and G("0.016", "0.012") * G(40, -30) == G(1) and G("0.016", "0.012") * G(0, -100) == G("1.2", "-1.6") and m * p == G(40, -30) * p + G(0, 100) == G(100, 50), says="(a) $$v = (40 - 30i)\\,z + 100i$$. (b) $$z = (0.016 + 0.012i)(v - 100i)$$. (c) Yes, at 2.2 m east and 0.4 m north.")
    ways = {(x, y) for x in range(1, 34) for y in range(x, 34) if x * x + y * y == 1105}
    a(10, ways == {(4, 33), (9, 32), (12, 31), (23, 24)} and G(8, 1) ** 2 == G(63, 16) and G(7, 4) ** 2 == G(33, 56) and 63**2 + 16**2 == 65**2 == 33**2 + 56**2, says="(a) $$9 + 4$$ and $$16 + 1$$. (b) $$65 = 16 + 49 = 64 + 1$$. (c) $$9^2 + 32^2$$, $$23^2 + 24^2$$, $$33^2 + 4^2$$ and $$31^2 + 12^2$$. (d) 16, 63, 65 and 33, 56, 65.")

    def three(p, q, r, s):
        k1, k2, k3 = r * (p + q), p * (s - r), q * (r + s)
        return k1 - k3, k1 + k2

    a(11, three(3, 2, 1, -5) == (13, -13) and all(three(*v) == (v[0] * v[2] - v[1] * v[3], v[0] * v[3] + v[1] * v[2]) for v in ((2, 7, -3, 4), (-5, 1, 6, 9))) and 3 * 3 + 5 == 4 * 3 + 2, says="(a) The real part is $$k_1 - k_3 = 13$$ and the imaginary part is $$k_1 + k_2 = -13$$. (b) By multiplying out. (c) For $$M > 3$$.")
    f = G(1, 1) ** 3 - G(2) * G(1, 1) + G(5)
    a(12, G(4, -3) * G(1, -2) + G(4, 3) * G(1, 2) == G(-4) and f == G(1) and _same(1 / (3 + 4j) + 1 / (3 - 4j), 0.24), says="(a) A number plus its conjugate is twice the real part. (b) The conjugate of a zero is a zero. (c) Bring the two fractions to the denominator $$z\\,\\bar{z}$$.")
    a(13, G(3, 4) * G(3, -4) == G(25) and G(0, 1) * G(2, -2) == G(2, 2), says="(a) Endlessly many, $$3 + yi$$. (b) None. (c) Two, $$3 \\pm 4i$$. (d) None. (e) Endlessly many, $$x\\,(1 + i)$$. (f) One, $$5 - 7i$$.")
    # the paper
    a("baudin", G("2.2", "-0.4") * G(4, 3) == G(10, 5) and close(4 + 3 * 0.75, 6.25) and rounds_to(2.0**1023 / 1e307, "9.0"), says="= 2.2 - 0.4\\,i")


# ----- 7.3 the complex plane -----


def _deg(z):
    """The argument in degrees, as the principal value."""
    return math.degrees(cmath.phase(z))


def _shown(pairs):
    """True when each number has the shown modulus and argument in degrees."""
    return all(rounds_to(abs(z), size) and rounds_to(_deg(z), angle) for z, size, angle in pairs)


SKY = [complex(s * x, t * y) for x, y in ((0.71, 0.71), (2.02, 2.02), (2.75, 0.74), (0.74, 2.75)) for s in (1, -1) for t in (1, -1)]


def _by_circle(w):
    """Choose the circle by the modulus, then the number by the direction."""
    ring = SKY[:4] if abs(w) < 1.925 else SKY[4:]
    return min(ring, key=lambda p: abs(_deg(p / w)))


def _by_distance(w):
    return min(SKY, key=lambda p: abs(p - w))


@page(S + "the-complex-plane/")
def _(a):
    w = -1.35 + 1.60j
    a("opening", _by_distance(w) == _by_circle(w) == -2.02 + 2.02j and _all(((abs(w + 0.71 - 0.71j), "1.096"), (abs(w + 2.02 - 2.02j), "0.791"), (abs(w + 0.74 - 2.75j), "1.302"))), says="| −2.02 + 2.02i | 0.67 − 0.42i | 0.791 |")
    a("circle", _shown(((w, "2.093", "130.16"),)) and close((1 + 2.85) / 2, 1.925), says="$$180° - 49.84° = 130.16°$$")
    a("table", all(abs(abs(p) - (1 if k < 4 else 2.85)) < 0.01 for k, p in enumerate(SKY)) and _all(((math.cos(math.pi / 4), "0.71"), (2.85 * math.cos(math.pi / 4), "2.02"), (2.85 * math.cos(math.pi / 12), "2.75"), (2.85 * math.sin(math.pi / 12), "0.74"))), says="| 2.75 + 0.74i | −2.75 + 0.74i | −2.75 − 0.74i | 2.75 − 0.74i |")
    a("arrows", G(3, -1) + G(1, 3) == G(4, 2) and G(1, 3) - G(3, -1) == G(-2, 4) and rounds_to(abs(2 - 4j), "4.472"), says="= -2 + 4i")
    a("size", close(abs(-5 + 12j), 13) and rounds_to(abs((3 + 4j) * (5 - 12j) / (1 + 1j)), "45.96"), says="= 45.96")
    a("argument", _shown(((-3 - 4j, "5", "-126.87"),)) and rounds_to(4 * math.cos(math.radians(150)), "-3.464"), says="= -126.87°")
    a("line", all(close(abs(complex(x, 3 - 2 * x) - 4), abs(complex(x, 3 - 2 * x) + 2j)) for x in (-1, 0, 2, 7.5)), says="y &= 3 - 2x")
    a("guarantee", close(min(abs(p - q) for p in SKY for q in SKY if p != q), 1.42), says="and their distance is 1.42")
    a("triangle", rounds_to(abs(5 + cmath.rect(3, math.pi / 3)), "7") and all(abs(abs(p + q) ** 2 - abs(p) ** 2 - abs(q) ** 2 - 2 * (p * q.conjugate()).real) < 1e-9 for p in SKY for q in SKY), says="+ 2\\operatorname{Re}(z\\,\\bar{w})$$")
    # examples
    p1, p2 = 0.24 - 0.31j, -0.18 + 0.22j
    a("antenna", _all(((abs(p1) ** 2, "0.1537"), (abs(p2) ** 2, "0.0808"), (math.sqrt(0.1), "0.31623"), (abs(p2), "0.28425"), (math.sqrt(0.1) - abs(p2), "0.0320"))) and (abs(p2) + 0.031) ** 2 < 0.1, says="= 0.0320$$")
    b, c = 6 + 3j, 8 + 4j
    edge = [c + cmath.rect(math.sqrt(20), k) for k in range(7)]
    a("boats", all(close(abs(z), 2 * abs(z - b)) for z in edge) and _all(((abs(10 + 1j) / 40 * 60, "15.07"), (abs(4 - 2j) / 20 * 60, "13.42"), (abs(2 - 3j), "3.606"))), says="$$\\lvert z - (8 + 4i) \\rvert < 4.472$$")
    z0, z1 = -88 + 43j, -71 - 62j
    a("scanner", _shown(((z0, "97.9", "153.96"), (z1, "94.3", "-138.87"))) and z1 * z0.conjugate() == 3582 + 8509j and _all(((_deg(z1) - _deg(z0), "-292.83"), (_deg(z1 / z0), "67.17"), ((_deg(z1) - _deg(z0)) / 4.6, "-63.7"), (37 + _deg(z1 / z0) / 4.6, "51.6"), (180 / 4.6, "39"))), says="$$-292.83° + 360° = 67.17°$$")
    # the problems
    a(1, _shown(((-6 + 0j, "6", "180"), (4j, "4", "90"), (5 - 12j, "13", "-67.38"), (-8 + 15j, "17", "118.07"), (complex(-math.sqrt(3), -1), "2", "-150"), (0.3 + 0.4j, "0.5", "53.13"))) and close(13 * 17 / 0.5, 442), says="(a) 6, 180°. (b) 4, 90°. (c) 13, −67.38°. (d) 17, 118.07°. (e) 2, −150°. (f) 0.5, 53.13°. (g) 442.")
    e = cmath.rect(3, math.radians(200))
    a(2, _same(cmath.rect(2, math.pi / 3), complex(1, math.sqrt(3))) and _same(cmath.rect(10, math.radians(-143.13)), -8 - 6j, 1e-3) and _same(cmath.rect(math.sqrt(2), 0.75 * math.pi), -1 + 1j) and _same(cmath.rect(4, -math.pi / 2), -4j) and _all(((e.real, "-2.819"), (e.imag, "-1.026"), (_deg(e), "-160"))), says="(a) $$1 + \\sqrt{3}\\,i$$. (b) $$-8 - 6i$$. (c) $$-1 + i$$. (d) $$-4i$$. (e) $$-2.819 - 1.026\\,i$$, principal value −160°.")
    p, q, r, s = -1 + 2j, 3 + 4j, 5 + 0j, 1 - 2j
    a(3, _all(((abs(q - p), "4.472"), (abs(r - q), "4.472"), (abs(r - p), "6.325"))) and (p + r) / 2 == 2 + 1j == (q + s) / 2 and r - q == s - p == (q - p) * -1j, says="(a) 4.472, 4.472 and 6.325: a right triangle with two equal sides. (b) $$2 + i$$. (c) $$s = 1 - 2i$$.")
    z = -1 + 1j
    a(4, (close(abs(z - 2j), 3), abs(z + 4 - 1j) < 2, close(abs(z - 1), abs(z + 3)), z.imag >= z.real, close(_deg(z - 1), 45), 1 <= abs(z) <= 2) == (False, False, True, True, False, True), says="(a) circle, no. (b) disc, no. (c) vertical line through −1, yes. (d) half-plane, yes. (e) ray, no. (f) ring, yes.")
    a(5, all(close(abs(v - 3 - 1j), math.sqrt(13)) for v in (1 - 2j, 5 + 4j)) and all((abs(complex(x, y) - 2) < abs(complex(x, y) - 6j)) == (3 * y < x + 8) for x in range(-9, 10) for y in range(-9, 10) if 3 * y != x + 8), says="(a) $$\\lvert z - 3 - i \\rvert = \\sqrt{13}$$. (b) $$\\lvert z - 2 \\rvert < \\lvert z - 6i \\rvert$$, or $$y < \\tfrac{x + 8}{3}$$. (c) $$\\lvert z + 3 + 2i \\rvert > 5$$. (d) $$-30° \\le \\arg z \\le 30°$$. (e) $$\\operatorname{Im} z = 4$$.")
    near = 1.80 + 0.05j
    a(6, _by_distance(-0.2 - 1.6j) == _by_circle(-0.2 - 1.6j) == -0.71 - 0.71j and _by_distance(0.3 - 2.2j) == _by_circle(0.3 - 2.2j) == 0.74 - 2.75j and _by_distance(near) == 2.75 + 0.74j and _by_circle(near) == 0.71 + 0.71j and _all(((abs(near - 0.71 - 0.71j), "1.274"), (abs(near - 2.75 - 0.74j), "1.174"), (abs(0.73 - 1.28j) / 2, "0.737"), (2 * 2.85 * math.sin(math.pi / 12), "1.475"))), says="(a) $$-0.71 - 0.71i$$ in both ways. (b) $$0.74 - 2.75i$$ in both ways. (c) $$2.75 + 0.74i$$ by distance and $$0.71 + 0.71i$$ by circle; trust the distance. (d) Shorter than 0.737.")
    at_p = (2.1 + 0.4j, -0.3 + 1.9j, 1.2 - 1.1j, 2.6 + 2.3j, 0.4 + 1j)
    at_q = (1 - 1.6j, -1.4 + 0.2j, 0.3 + 1.7j, -0.9 - 1.1j, 1.1 + 0.9j)
    a(7, _all(((sum(map(abs, at_p)) / 5, "2.05"), (sum(map(abs, at_q)) / 5, "1.57"), (abs(sum(at_p)) / 5, "1.5"), (abs(sum(at_q)) / 5, "0.03"))) and _same(sum(at_p), 6 + 4.5j) and _same(sum(at_q), 0.1 + 0.1j), says="(a) 2.05 against 1.57, which decides nothing. (b) 1.5 at P against 0.03 at Q: look at P. (c) The straight way is never longer than the walk.")
    lift = (-3 + 2j, -1.5 + 1j, -3 + 4j, -5 + 4j, -4 - 4j)
    a(8, [v.real <= -2 and abs(v.imag) <= -v.real and abs(v) <= 6 for v in lift] == [True, False, False, False, True] and _all(((abs(0.5 + 0.5j), "0.707"), (6 - abs(lift[0]), "2.394"))), says="(a) The shared part of a half-plane, a sector and a disc. (b) $$s_1$$ and $$s_5$$ are allowed. $$s_2$$ dies out too slowly, $$s_3$$ swings too far, $$s_4$$ needs a stronger motor. (c) Yes. The nearest edge is 0.707 away.")
    x = (9.4**2 - 13.0**2 + 400) / 40
    y = math.sqrt(9.4**2 - x * x)
    a(9, _all(((x, "7.984"), (y, "4.961"), (abs(complex(x, y) - 10 - 15j), "10.24"), (abs(complex(x, -y) - 10 - 15j), "20.06"))) and 9.4 + 10.3 < 20, says="(a) $$7.98 \\pm 4.96i$$. (b) $$7.98 + 4.96i$$, with 10.24 m against the reading of 10.3 m. (c) $$9.4 + 10.3 < 20$$ contradicts the triangle inequality. The forklift is probably near 9.55 on the line between the receivers.")
    a(10, _all(((abs(-2 + 3j) - 3, "0.606"), (_deg(-6 + 2j), "161.57"), (180 - _deg(-6 + 2j), "18.43"), (abs(-10 + 1j), "10.05"))), says="The zone is $$\\lvert z + 4 + i \\rvert \\le 3$$, and the buoy lies 0.606 km outside it. The direction is 161.57° from east, which is 18.43° north of west.")
    t = cmath.rect(math.sqrt(75), math.radians(_deg(8 + 6j) + 30))
    a(11, _all(((_deg(8 + 6j) - 30, "6.87"), (_deg(8 + 6j) + 30, "66.87"), (_deg(8 + 11j), "53.97"), (t.real, "3.402"), (t.imag, "7.964"))) and close(abs(t - 8 - 6j), 5) and abs(4 + 3j) == 5 and abs(12 + 9j) == 15, says="(a) 5 km at $$4 + 3i$$ and 15 km at $$12 + 9i$$. (b) From 6.87° to 66.87°. (c) False: 53.97° at $$8 + 11i$$ is less than 66.87°.")

    def cubic(v):
        return v**3 + 2 * v * v - 3 * v + 4

    a(12, _all(((cubic(-3.28), "0.069"), (cubic(-3.29), "-0.093"), (2 / 3.3 + 3 / 3.3**2 + 4 / 3.3**3, "0.993"))), says="(a) Sizes and the triangle inequality. (b) All zeros lie inside $$\\lvert z \\rvert < 3.3$$. (c) 0.069 and −0.093, so a zero lies between, 0.02 below the bound; all arrows point in one direction there. (d) See the proof.")
    a(13, rounds_to(math.sqrt(2 * 25 + 2 * 49 - 64), "9.165") and abs(3 + 4j) == abs(3 + 4j - 6) == 5 and abs(2) + abs(2 - 5) == 5, says="(a) The squares of the two diagonals add up to the squares of the four sides. (b) 9.165. (c) A one, B none, C two, D infinitely many, E none. (d) Not decided, between 1 and 7.")
    # the paper
    rule = lambda v, k: v / abs(v) * (abs(v) + k) if abs(v) + k >= 0 else 0
    a("paper", _same(rule(3 + 4j, -1), 2.4 + 3.2j) and _all(((rule(-3 + 1j, -1).real, "-2.051"), (rule(-3 + 1j, -1).imag, "0.684"), (_deg(-3 + 1j), "161.57"), (_deg(-1 + 3j), "108.43"), (abs(0.5 - 0.6j), "0.781"), (_deg(0.5 - 0.6j), "-50.19"))) and rule(0.5 - 0.6j, -1) == 0, says="| 3 + 4i | 5 | 0.6 + 0.8i | 2.4 + 3.2i | 53.13°, 53.13° |")


# ----- 7.4 multiplying is turning and stretching -----


def _pol(r, degrees):
    """The number with this modulus and this argument in degrees."""
    return cmath.rect(r, math.radians(degrees))


def _reads(z, re, im):
    """Both parts round as shown."""
    return rounds_to(z.real, re) and rounds_to(z.imag, im)


@page(S + "multiplying-is-turning-and-stretching/")
def _(a):
    m, d = G("1.2", "0.5"), G(4, -19)
    a("opening", m * G(20, 30) + d == G(13, 27) and m * G(50, 40) + d == G(44, 54) and m * G(30, 10) == G(31, 27) and _shown(((1.2 + 0.5j, "1.3", "22.62"),)) and _all(((31 / 30, "1.03"), (2.7, "2.7"), (abs(30 + 10j), "31.62"), (abs(31 + 27j), "41.11"))), says="= 1.2 + 0.5i$$")
    a("still", m * G(30, 20) + d == G(30, 20) and G("-0.2", "-0.5") * G("-0.2", "0.5") == G("0.29"), says="= 30 + 20i")
    a("quarter", G(0, 1) * G(3, 1) == G(-1, 3) and G(0, 1) ** 2 == G(-1) and G(0, 1) ** 3 == G(0, -1), says="$$i\\,(3 + i) = -1 + 3i$$")
    a("polar", _same(_pol(2, 40) * _pol(3, 25), _pol(6, 65)) and _same(_pol(2, 150) * _pol(3, 100), _pol(6, -110)) and rounds_to(1 / 1.3, "0.769"), says="= 6\\,\\angle\\,65°$$")
    a("about", G(3, 1) + G(0, 1) * (G(5, 2) - G(3, 1)) == G(2, 3) and G(0, 1) * G(5, 2) == G(-2, 5), says="$$2 + 3i$$")
    s = _pol(3, 20) + _pol(4, 50)
    a("not a sum", 20 < _deg(s) < 50 and abs(s) < 7, says="$$3\\,\\angle\\,20° + 4\\,\\angle\\,50°$$ is not $$7\\,\\angle\\,70°$$")
    # examples
    car = G(320, 150) + G("-0.6", "0.8") * G(40, 25)
    a("drones", car == G(276, 167) and G("0.8", "0.6") * G(21, 68) + G(300, 100) == car and _all(((_deg(-0.6 + 0.8j), "126.87"), (_deg(0.8 + 0.6j), "36.87"), (abs(40 + 25j), "47.2"), (abs(-24 + 67j), "71.2"))), says="= 21 + 68i$$")
    oak, birch, j = G(8, 3), G(20, 9), G(0, 1)
    pegs = [(oak - j * (oak - w), birch + j * (birch - w)) for w in (G(0), G("15", "-0.5"), G(-7, 31))]
    a("stone", all((p + q) == G(22, 24) for p, q in pegs) and pegs[0] == (G(11, -5), G(11, 29)), says="(-3 + 6i) = 11 + 12i$$")
    u = _pol(1, 30)
    b = 1.2 * u
    a("wardrobe", all(_same(b + (u * z - b) / u, z + 1.2 * (u - 1)) for z in (0, 1.2, 0.3 - 0.5j)) and _reads(1.2 * (u - 1), "-0.161", "0.600") and _reads(b, "1.039", "0.6"), says="= -0.161 + 0.600i$$")
    # the problems
    r3 = math.sqrt(3)
    a(1, _shown(((2 + 2j, "2.828", "45"), (-3j, "3", "-90"), (-5 + 0j, "5", "180"), (complex(-1, r3), "2", "120"), (-2 * u, "2", "-150"), (3 * _pol(1, 40).conjugate(), "3", "-40"))), says="(a) $$2.828\\,\\angle\\,45°$$. (b) $$3\\,\\angle\\,{-90°}$$. (c) $$5\\,\\angle\\,180°$$. (d) $$2\\,\\angle\\,120°$$. (e) $$2\\,\\angle\\,{-150°}$$. (f) $$3\\,\\angle\\,{-40°}$$.")
    a(2, _reads(_pol(4, 50) * _pol(3, -20), "10.392", "6") and _reads(_pol(10, 80) / _pol(5, -55), "-1.414", "1.414") and _reads(_pol(2, 150) * _pol(3, 100), "-2.052", "-5.638") and _same(_pol(1, 15) ** 6, 1j) and _shown(((_pol(5, 70).conjugate(), "5", "-70"), (1 / _pol(4, -120), "0.25", "120"))), says="(a) $$12\\,\\angle\\,30° = 10.392 + 6i$$. (b) $$2\\,\\angle\\,135° = -1.414 + 1.414i$$. (c) $$6\\,\\angle\\,{-110°} = -2.052 - 5.638i$$. (d) i. (e) $$5\\,\\angle\\,{-70°}$$. (f) $$0.25\\,\\angle\\,120°$$.")
    a(3, _same(_pol(2, -90), -2j) and _same(_pol(1, 180) / 3, -1 / 3) and _reads(_pol(1, 45), "0.7071", "0.7071") and _reads(_pol(1.1, -60), "0.55", "-0.953") and G(1, 2) * G(4, 3) == G(-2, 11) and _shown(((1 + 2j, "2.236", "63.43"),)), says="(a) $$-2i$$. (b) $$-\\tfrac{1}{3}$$. (c) $$0.7071 + 0.7071i$$. (d) $$0.55 - 0.953i$$. (e) $$1 + 2i$$: turn by 63.43° and stretch by 2.236.")
    p, q = 1 + 1j, 4 + 2j
    a(4, q + 1j * (q - p) == 3 + 5j and p + 1j * (q - p) == 4j and p - 1j * (q - p) == 2 - 2j and q - 1j * (q - p) == 5 - 1j and _reads(p + _pol(1, 60) * (q - p), "1.634", "4.098") and _reads(p + _pol(1, -60) * (q - p), "3.366", "-1.098"), says="(a) $$C = 3 + 5i$$, $$D = 4i$$. (b) $$2 - 2i$$ and $$5 - i$$. (c) $$1.634 + 4.098i$$ or $$3.366 - 1.098i$$.")
    a(5, rounds_to(math.cos(math.radians(75)), "0.2588") and close((r3 - 1) / (2 * math.sqrt(2)), math.cos(math.radians(75))) and G(2, 1) * G(3, 1) == G(5, 5) and G(4, 1) * G(5, 3) == G(17, 17), says="(a) $$\\tfrac{\\sqrt{3} - 1}{2\\sqrt{2}}$$, about 0.2588. (b) The sum is 45°. (c) 45° as well.")
    h, r = (0.20 + 2.22j) / (2.02 + 2.02j), -1.70 + 1.35j
    a(6, _reads(h, "0.599", "0.500") and _shown(((h, "0.78", "39.85"),)) and _by_distance(r) == -2.02 + 2.02j and _by_distance(r / (0.6 + 0.5j)) == -0.74 + 2.75j and _reads(r / (0.6 + 0.5j), "-0.566", "2.721") and rounds_to(_deg(r / (0.6 + 0.5j)), "101.74"), says="(a) $$h = 0.599 + 0.500i$$: 78% strength, turned by 39.85°. (b) $$-2.02 + 2.02i$$. (c) $$-0.74 + 2.75i$$.")
    g = (6.4 + 5.8j) / (7.5 + 3j)
    a(7, _reads(g, "1.0023", "0.3724") and _shown(((g, "1.069", "20.38"),)) and rounds_to(1.07**18, "3.38") and 1.07**34 < 10 < 1.07**35, says="(a) $$m = 1.0023 + 0.3724i$$: 20.38° and 6.9% per chamber. (b) 3.38. (c) 35 chambers.")
    still = (12 + 7j) / (1 - 0.002j)
    a(8, _reads(still, "11.986", "7.024") and _same(0.002j * still + 12 + 7j, still) and rounds_to(100 * abs(still - 12 - 7j), "2.8"), says="(a) $$w = 0.002i\\,z + 12 + 7i$$. (b) $$11.986 + 7.024i$$. (c) 2.8 cm.")
    total = _pol(1.5, 40) * _pol(0.8, -15) * _pol(1.25, 170)
    a(9, _shown(((total, "1.5", "-165"), (1 / total, "0.667", "165"))), says="(a) Larger by 1.5, turned by −165°. (b) Factor 0.667, turned by +165°. (c) Size and direction are the same, the place is not.")
    end = 15 + 15j + _pol(10, 30) + _pol(10, 90)
    a(10, _reads(end, "23.66", "30") and 20 + 5j + 1j * (10 + 5j) == 15 + 15j and _all(((abs(10 + 5j), "11.2"), (abs(-30 + 25j), "39.1"), (_deg(_pol(10, 30) + _pol(10, 90)), "60.0"))), says="The part ends at $$23.66 + 30i$$. The turn has to be made around the wrist, and the two movements have to be added by parts.")

    def gap(w1, w2, w3, w4):
        """Van Aubel: i (R - P) - (S - Q) for the centres of the outer squares."""
        c = [(s + t) / 2 - 1j * (t - s) / 2 for s, t in ((w1, w2), (w2, w3), (w3, w4), (w4, w1))]
        return 1j * (c[2] - c[0]) - (c[3] - c[1]), c

    zero, centres = gap(0, 6, 7 + 4j, 2 + 5j)
    a(11, zero == 0 and centres == [3 - 3j, 8.5 + 1.5j, 5 + 7j, -1.5 + 3.5j] and abs(gap(1 - 3j, 4 + 0.5j, 2 + 8j, -5 + 1j)[0]) < 1e-12 and rounds_to(math.sqrt(104), "10.198"), says="(a) Half a side to the right of the middle. (b) $$R - P = 2 + 10i$$ and $$S - Q = -10 + 2i$$. (c) $$S - Q = i\\,(R - P)$$ always: equal length, right angle. This is known as van Aubel's theorem.")
    first = 0.2 - 0.2**3 / 3 + 0.2**5 / 5
    a(12, G(5, 1) ** 2 == G(24, 10) and G(5, 1) ** 4 == G(476, 480) and G(476, 480) * G(239, -1) == G(114244, 114244) and rounds_to(16 * first - 4 / 239, "3.14162") and close(4 * math.atan(0.2) - math.atan(1 / 239), math.pi / 4), says="(a) $$24 + 10i$$ and $$476 + 480i$$. (b) $$114{,}244 + 114{,}244\\,i$$, at exactly 45°. (c) $$\\tfrac{\\pi}{4} = 4\\arctan\\tfrac{1}{5} - \\arctan\\tfrac{1}{239}$$. (d) 3.14162.")
    old, new = (-3 - 1j, 2 - 2j, 1 + 3j), (-3.0 - 2.8j, 3.3 - 1.2j, -0.3 + 4j)
    parts = [w * z.conjugate() for z, w in zip(old, new, strict=True)]
    best = sum(parts) / 28
    miss = lambda k: sum(abs(w - k * z) ** 2 for z, w in zip(old, new, strict=True))
    a(13, _same(sum(parts), 32.5 + 14.5j) and _reads(best, "1.161", "0.518") and _shown(((best, "1.271", "24.04"),)) and all(miss(best) < miss(best + step) for step in (0.01, -0.01, 0.01j, -0.01j)) and _all(tuple(zip(map(_deg, parts), ("24.59", "25.02", "22.72"), strict=True))), says="(a) Expand and add. (b) $$m = \\tfrac{B}{C}$$. (c) $$m = 1.161 + 0.518i$$: larger by 1.271 and turned by 24.04°.")
    # the paper
    hr = (1.2 + 0.5j) * (0.6 + 0.8j)
    a("paper", _same(hr, 0.32 + 1.26j) and close(abs(0.6 + 0.8j), 1) and _all(((abs(hr - 0.4 - 1.2j), "0.100"), (abs(hr + 0.5 - 1.1j), "0.835"), (abs(hr - 1.2 + 0.3j), "1.791"))), says="= 0.32 + 1.26i$$")


# ----- 7.5 Euler's formula -----


def _steps(z, n):
    """The factor 1 + z / n, n times over, by plain multiplication."""
    out = 1 + 0j
    for _k in range(n):
        out *= 1 + z / n
    return out


@page(S + "eulers-formula/")
def _(a):
    pi, e2 = math.pi, cmath.exp(2j)
    rows = ((1, "2.2361", "63.43"), (2, "2.0000", "90.00"), (4, "1.5625", "106.26"), (10, "1.2167", "113.10"), (100, "1.0202", "114.58"), (1000, "1.0020", "114.59"))
    a("table", _shown((_steps(2j, n), size, angle) for n, size, angle in rows) and _reads(_steps(2j, 10), "-0.4773", "1.1191") and _reads(_steps(2j, 100), "-0.4243", "0.9278") and _reads(_steps(2j, 1000), "-0.4170", "0.9111"), says="| 1000 | −0.4170 + 0.9111i | 1.0020 | 114.59° |")
    a("by hand", G(1, 1) ** 2 == G(0, 2) and G(1, "0.5") ** 2 == G("0.75", 1) and G("0.75", 1) ** 2 == G("-0.4375", "1.5"), says="(0.75 + i)^2 = -0.4375 + 1.5i$$")
    z = (30 + 40j) * e2
    a("drone", _reads(e2, "-0.4161", "0.9093") and _reads(z, "-48.9", "10.6") and close(abs(z), 50) and _all(((2 * pi / 0.2, "31.4"), (math.degrees(2), "114.59"), (2 * pi * 50, "314"))), says="= -48.9 + 10.6i$$")
    a("one step", rounds_to((abs(1 + 0.002j) - 1) * 100, "0.0002") and rounds_to((abs(1 + 0.002j) ** 1000 - 1) * 100, "0.2") and rounds_to(math.exp(0.002), "1.0020"), says="e^{0.002} = 1.0020")
    a("polar", _same(2 * cmath.exp(2j * pi / 3), complex(-1, math.sqrt(3))) and _shown(((3 + 4j, "5", "53.13"),)) and rounds_to(cmath.phase(3 + 4j), "0.9273"), says="3 + 4i = 5\\,e^{0.9273\\,i}")
    a("rate", _all(((math.log(2) / 0.3, "2.31"), (pi, "3.14"), (abs(cmath.exp((-0.3 + 2j) * pi)), "0.39"))), says="e^{-0.3 \\cdot 3.14} = 0.39")
    a("layers", _all(((1 - 0.5 + 1 / 24, "0.5417"), (math.cos(1), "0.5403"), (1 - 1 / 6 + 1 / 120, "0.8417"), (math.sin(1), "0.8415"))), says="\\tfrac{1}{120} = 0.8417$$")
    # examples
    rate = complex(-1 / math.tan(math.radians(40)), 1)
    phi = math.log(24) / 1.1918
    a("falcon", rounds_to(-rate.real, "1.1918") and rounds_to(phi, "2.6666") and rounds_to(math.degrees(phi), "152.8") and _reads(50 * cmath.exp(2.6666j), "-44.5", "22.9") and _all(((1150 / 0.766, "1501"), (100 / math.cos(math.radians(40)) - 100, "31"), (1200 * math.exp(-1.1918), "364"), ((1200 - 364) / 0.766, "1091"), (364 * 0.3037, "111"), (math.exp(-1.1918), "0.3037"))), says="$$50\\,e^{2.6666i} = -44.5 + 22.9i$$")
    A, B, C = G(4, 3), G("-4.23", "1.60"), G("3.58", "-3.26")
    q, r = (-12.12 + 19.09j) / 25, (4.54 - 23.78j) / 25
    turn = _deg(q) / 360
    a("scanner", B * G(4, -3) == G("-12.12", "19.09") and C * G(4, -3) == G("4.54", "-23.78") and _reads(q, "-0.4848", "0.7636") and _reads(r, "0.1816", "-0.9512") and A * G(4, -3) == G(25) and _shown(((q, "0.9045", "122.4"), (r, "0.968", "-79.2"))) and _all(((-3 / math.log(abs(q)), "29.9"), (turn, "0.340"), ((turn - 2) / 0.003, "-553"), ((turn - 1) / 0.003, "-220"), (turn / 0.003, "113"), ((turn + 1) / 0.003, "447"), (_deg(r) / 0.36, "-220"), (0.113 * 360, "41"), (math.exp(-1 / 29.9), "0.967"), (360 - _deg(q), "237.6"))), says="= -0.4848 + 0.7636i$$")
    half = [pi * 270.6 / w for w in (400, 541.2, 700)]
    coat = [100 * abs(0.104 * (1 + cmath.exp(2j * h))) ** 2 for h in half]
    a("coat", _all(zip(half, ("2.1253", "1.5708", "1.2144"))) and _all(zip(coat, ("1.20", "0.00", "0.53"))) and _all(((math.cos(half[0]), "-0.5265"), (math.cos(half[2]), "0.3489"), (4 * 0.104**2, "0.0433"), (abs(1 + cmath.exp(2.4289j)), "0.698"), (100 * (0.52 / 2.52) ** 2, "4.3"))) and _reads(cmath.exp(2.4289j), "-0.7566", "0.6539") and 4.258 - max(coat) > 3, says="| violet | 400 | 2.1253 | −0.5265 | 1.20% |")
    a("sixty", rounds_to(60 // (2 * pi), "9") and rounds_to(math.degrees(60 % (2 * pi)), "197.7"), says="nine full turns and 197.7° more")
    # the problems
    r3 = math.sqrt(3)
    a(1, _same(2 * cmath.exp(1j * pi / 3), complex(1, r3)) and _same(math.sqrt(2) * cmath.exp(-1j * pi / 4), 1 - 1j) and _same(cmath.exp(1j * pi / 2), 1j) and _same(3 * cmath.exp(1j * pi), -3) and _same(cmath.exp(4j * pi), 1) and _reads(cmath.exp(1 + 1j * pi / 2), "0.000", "2.718"), says="(a) i; (b) 1 + √3 i; (c) 1 − i; (d) −3; (e) 1; (f) 2.718i")
    a(2, _same(math.sqrt(2) * cmath.exp(1j * pi / 4), 1 + 1j) and _same(5 * cmath.exp(1j * pi), -5) and _same(2 * cmath.exp(-1j * pi / 2), -2j) and _same(2 * cmath.exp(5j * pi / 6), complex(-r3, 1)) and rounds_to(cmath.phase(3 - 4j), "-0.9273") and abs(3 - 4j) == 5, says="(a) √2 at π/4; (b) 5 at π; (c) 2 at −π/2; (d) 2 at 5π/6; (e) 5 at −0.9273")
    a(3, G(1, 1) ** 6 == G(0, -8) and _same(2 * cmath.exp(0.4j) * 3 * cmath.exp(0.9j), 6 * cmath.exp(1.3j)) and _same(6 * cmath.exp(2j) / (4 * cmath.exp(-1j)), 1.5 * cmath.exp(3j)) and close(abs(5 * cmath.exp(3j)), 5), says="(a) 6 at 1.3; (b) 1.5 at 3; (c) −8i; (d) 5; (e) 2 at −0.7; (f) 1")
    one = 1 + 0.7854j
    two = 0.38315 + 1.5708j
    a(4, _reads(one**2, "0.38315", "1.5708") and _reads(two**2, "-2.3206", "1.2037") and _reads(_steps(1j * pi, 4), "-2.321", "1.204") and _shown(((_steps(1j * pi, 4), "2.614", "152.6"), (1 + 1j * pi / 4, "1.27155", "38.15"))) and _all(((9.8696 / 0.0199007, "495.9"), (pi**2 / 2 / math.log(1.01), "495.9"))) and abs(_steps(1j * pi, 496)) < 1.01 < abs(_steps(1j * pi, 495)), says="(a) −2.321 + 1.204i; (b) size 2.614, angle 152.6°; (c) n = 496")
    a(5, _all(((math.log(2) / 0.5, "1.39"), (2 * pi / 3, "2.09"), (2 * pi / 4, "1.57"), (math.log(2) / 0.1, "6.93"), (pi, "3.14"), (math.log(2) / 0.7, "0.99"), (2 * math.exp(-0.5 * 2.09), "0.70"), (2 * 0.5**1.5, "0.71"))), says="(a) halves every 1.39 s, round 2.09 s counter-clockwise; (b) constant, round 1.57 s counter-clockwise; (c) doubles every 6.93 s, round 3.14 s clockwise; (d) halves every 0.99 s, no turning")
    p, w = G(-24, 33) * G(40, -9), G(33, 56) * G(52, -39)
    left = _deg(-663 + 1536j) - _deg(3900 + 1625j)
    moves = [left / 360 * 2.77 + 2.77 * k for k in (-2, -1, 0, 1)]
    a(6, p == G(-663, 1536) and w == G(3900, 1625) and _all(((_deg(-663 + 1536j), "113.35"), (_deg(3900 + 1625j), "22.62"), (left, "90.73"), (left / 360, "0.2520"), (3.47 / 2.77, "1.253"))) and _all(zip(moves, ("-4.84", "-2.07", "0.70", "3.47"))) and moves[0] - 2.77 < -5 and moves[3] + 2.77 > 5, says="(a) 113.35° and 22.62°; (b) 90.73°; (c) −4.84, −2.07, 0.70 or 3.47 cm; (d) 3.47 cm")
    w = math.radians(2.5)
    rad = 5 / w
    spot = rad * (cmath.exp(40j * w) - 1)
    hit = math.degrees(math.acos(1 - 220 / rad))
    a(7, _all(((w, "0.04363"), (rad, "114.6"), (hit, "156.9"), (hit / 2.5, "62.8"), (1 - 220 / 114.6, "-0.920"))) and _reads(spot, "-134.5", "112.9") and _reads(114.6 * (-1.1736 + 0.9848j), "-134.5", "112.9") and rounds_to(abs(rad * (cmath.exp(1j * w) - 1)), "5.0"), says="(a) 114.6 m, centre 114.6 m to the west; (b) z = 114.6 ($$e^{0.04363 i t}$$ − 1); (c) −134.5 + 112.9i; (d) yes, after 62.8 s")
    t = math.tan(math.radians(22.6))
    a(8, _all(((t, "0.4163"), (math.log(5) / t, "3.866"), (math.log(5) / t / 2 / pi, "0.615"), (math.sin(math.radians(22.6)), "0.3843"), (160 / 0.3843, "416"), (math.log(5) / 4.7124, "0.3415"), (1 / t, "2.40"))) and rounds_to(math.degrees(math.atan(0.3415)), "18.9"), says="(a) −0.4163 + i; (b) 0.615 turns; (c) 416 km; (d) 18.9°")
    slow = [(-2.664 + 2 * pi * k) / (2 * pi * 3.2e-6) / 1000 for k in (-1, 0, 1, 2)]
    a(9, _all(zip(slow, ("-445", "-132", "180", "493"))) and _all(((0.95 / 5.027e-3, "189"), (0.05 / 5.027e-3, "10"), (0.05 / 20.11e-3, "2.5"), (1000 / 3.2, "312.5"), (2 * pi * 0.18 * 4, "4.524"), (2 * pi * 0.18 * 0.8, "0.905"))) and [f for f in slow if 179 < f < 199] == slow[2:3], says="(a) 189 kHz ± 10 kHz; (b) −445, −132, 180, 493 kHz, each ± 2.5 kHz; (c) 180 kHz; (d) $$e^{-4.524i}$$")
    a(10, _all(((math.hypot(30, 400), "401.1"), (401.1 * 0.05, "20.06"), (4 * math.exp(-20.06), "0.000000008"), (abs(4 * cmath.exp((-30 + 400j) * 0.05)), "0.893"), (20 / 2 / pi, "3.2"), (4 / math.e, "1.47"), (4 / math.e**2, "0.54"))), says="He took the size of the exponent. The size is set by the real part alone: 0.893 mm.")
    fair = (1 + 0.05j) / (1 - 0.05j)
    a(11, close(abs(fair), 1) and close(cmath.phase(fair), 2 * math.atan(0.05)) and _all(((1.01**31.5, "1.368"), (63 * math.atan(0.1), "6.2791"), (6.3 - 63 * math.atan(0.1), "0.0209"), (126 * math.atan(0.05), "6.2948"), (6.3 - 126 * math.atan(0.05), "0.0052"), (math.degrees(0.0209), "1.2"), (math.degrees(0.0052), "0.3"), (50 * 1.368, "68"))), says="(a) $$z_{\\text{new}} = z\\,(1 + i\\varepsilon/2)/(1 - i\\varepsilon/2)$$; (b) numerator and denominator are conjugates; (c) 2 arctan(ε/2); (d) plain: factor 1.368 and 1.2° behind; fair: factor 1 and 0.3° behind")
    logs = ((0.6931 + 3j * pi, -2), (complex(1.6094, 0.9273 - 2 * pi), 3 + 4j), (-4j * pi, 1))
    a(12, all(_same(cmath.exp(u), v, 5e-4) for u, v in logs) and _all(((abs(1j**1j), "0.2079"), (math.exp(-pi / 2 - 2 * pi), "0.00039"), (math.exp(-pi / 2 + 2 * pi), "111.3"))) and _same(cmath.exp(1j * (1j * pi / 2)), 1j**1j), says="(a) 2πk i; (b) 0.6931 + (π + 2πk) i; (c) none; (d) 1.6094 + (0.9273 + 2πk) i; (e) 0.2079, one of infinitely many real values")

    def small(u):
        return abs(cmath.exp(1j * u) - 1 - 1j * u) <= u * u

    a(13, all(small(v / 100) for v in range(1, 101)) and all(abs(_steps(1j * v, 400) / abs(_steps(1j * v, 400)) - cmath.exp(1j * v)) <= 2 * v * v / 400 for v in (0.5, 1, 2, 3)), says="The difference is at most 2t²/n for every large n, so it is 0.")
    # the paper
    paper = [(math.cos(0.32 * v) + math.cos(1.15 * v)) / 2 for v in (0.5, 1, 2, 3)]
    a("paper", _all(zip(paper, ("0.913", "0.679", "0.068", "-0.190"))) and _all(zip([math.exp(-v * v / 2) for v in (0.5, 1, 2, 3)], ("0.882", "0.607", "0.135", "0.011"))) and _all(((2 * math.log(40) / 0.01, "738"), (2 * math.log(40) / 0.0001, "73778"), (2 * math.exp(-1.5), "0.45"))), says="= 738$$")


# ----- 7.6 powers and roots -----


def _nth(w, n):
    """All n-th roots of w: the root of the size, the angle over n, equal steps."""
    size, first = abs(w) ** (1 / n), cmath.phase(w) / n
    return [cmath.rect(size, first + 2 * math.pi * k / n) for k in range(n)]


def _match(found, *wanted):
    """The same numbers, in any order."""
    return len(found) == len(wanted) and all(min(abs(z - w) for z in found) < 1e-9 for w in wanted)


def _slots(n, *filled):
    """The sum of the n-th roots of 1 at the filled slots."""
    return abs(sum(cmath.exp(2j * math.pi * k / n) for k in filled))


@page(S + "powers-and-roots/")
def _(a):
    r3, r2 = math.sqrt(3), math.sqrt(2)
    a("opening", _match(_nth(8j, 3), r3 + 1j, -r3 + 1j, -2j) and _same(_pol(2, 150) ** 3, 8j) and G(0, -2) ** 3 == G(0, 8), says="z_2 &= 2e^{3\\pi i/2} = -2i")
    a("tenth power", G(1, 1) ** 2 == G(0, 2) and G(0, 2) ** 5 == G(0, 32), says="= 32\\,e^{5\\pi i/2} = 32i$$")
    a("clock", _same(cmath.exp(2j * math.pi * 17 / 5), cmath.exp(4j * math.pi / 5)) and _match(_nth(1, 3), 1, complex(-0.5, r3 / 2), complex(-0.5, -r3 / 2)), says="$$\\omega^{17} = \\omega^{15}\\cdot\\omega^2 = \\omega^2$$")
    a("sums", all(_slots(n, *range(n)) < 1e-12 for n in range(2, 12)) and all(abs(sum(z**m for z in _nth(1, 6))) < 1e-9 for m in (1, 2, 3, 4, 5)) and close(sum(z**6 for z in _nth(1, 6)).real, 6), says="= \\frac{1 - 1}{\\omega - 1} = 0$$")
    a("factor", _same((3 - 2) * (9 + 6 + 4), 3**3 - 8) and _match(_nth(8, 3), 2, complex(-1, r3), complex(-1, -r3)), says="$$z^3 - 8 = (z - 2)(z^2 + 2z + 4)$$")
    a("principal", _reads((-8) ** (1 / 3), "1.000", "1.732") and _same(cmath.sqrt(-1) * cmath.sqrt(-1), -1), says="with $$1 + 1.732i$$, and it is right")
    # examples
    w8 = cmath.exp(1j * math.pi / 4)
    c = 3 / (1 - w8)
    walk = [3 * sum(w8**j for j in range(k)) for k in range(9)]
    shown = [0, 3, 5.12 + 2.12j, 5.12 + 5.12j, 3 + 7.24j, 7.24j, -2.12 + 5.12j, -2.12 + 2.12j, 0]
    a("bandstand", _reads(c, "1.50", "3.62") and _reads(1 - w8, "0.2929", "-0.7071") and rounds_to(abs(1 - w8) ** 2, "0.5858") and all(abs(p - q) < 0.006 and _same(p, c - c * w8**k) for k, (p, q) in enumerate(zip(walk, shown))) and close(sum(shown).real, 12) and close(sum(shown).imag, 28.96) and rounds_to(2 * c.imag, "7.24"), says="= 1.50 + 3.62i$$")
    boxes = [4 + 4 * math.cos(math.radians(d)) for d in (20, 140, 260)]
    a("boxes", _match(_nth(4 + 4j * r3, 3), _pol(2, 20), _pol(2, 140), _pol(2, 260)) and _all(zip(boxes, ("7.759", "0.936", "3.305"))) and all(close(x * (12 - 2 * x) ** 2, 96) for x in boxes) and _all(zip([12 - 2 * x for x in boxes], ("-3.52", "10.13", "5.39"))) and _all(zip([x - 4 for x in boxes], ("3.7588", "-3.0642", "-0.6946"))) and _all(((0.936 * 10.13**2, "96.0"), (3.305 * 5.39**2, "96.0"))), says="| 140° | −3.0642 | 0.936 | 10.13 |")
    scr = (8, 171, 14, 176)
    m1, m2 = (sum(_pol(1, k * d) for d in scr) / 4 for k in (1, 2))
    a("scratches", sum(scr) / 4 == 92.25 and _reads(m1, "-0.006", "0.152") and _reads(m2, "0.946", "0.074") and _shown(((m1, "0.15", "92.3"), (m2, "0.949", "4.5"))) and rounds_to(_deg(m2) / 2, "2.2") and all(_reads(_pol(1, 2 * d), re, im) for d, re, im in zip(scr, ("0.961", "0.951", "0.883", "0.990"), ("0.276", "-0.309", "0.469", "-0.139"))), says="$$0.946 + 0.074i$$")
    # the problems
    a(1, G(1, 1) ** 8 == G(16) and _same((r3 + 1j) ** 5, -16 * r3 + 16j) and _same(cmath.exp(0.2j * math.pi) ** 10, 1) and _same(((1 - 1j) / r2) ** 101, (-1 + 1j) / r2), says="(a) 16; (b) −16√3 + 16i; (c) 1; (d) (−1 + i)/√2")
    a(2, _match(_nth(-8, 3), -2, 1 + 1j * r3, 1 - 1j * r3) and _match(_nth(-4, 4), 1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j) and _match(_nth(-2j, 2), 1 - 1j, -1 + 1j) and _match(_nth(1, 6), 1, -1, *(complex(s / 2, t * r3 / 2) for s in (1, -1) for t in (1, -1))), says="(a) −2, 1 ± √3 i; (b) ±1 ± i, all four signs; (c) 1 − i, −1 + i; (d) ±1, ½ ± (√3/2) i, −½ ± (√3/2) i")
    w5 = cmath.exp(0.4j * math.pi)
    a(3, _same(w5**17, w5**2) and _same((w5**2).conjugate(), w5**3) and _same(w5 + w5**2 + w5**3 + w5**4, -1) and _same(w5**10, 1) and {2 * k % 5 for k in range(5)} == set(range(5)) and {2 * k % 6 for k in range(6)} == {0, 2, 4}, says="(a) ω²; (b) ω³; (c) −1; (d) 1; (e) yes for five, no for six (only three)")
    six = [-2, 1 + 1j * r3, 1 - 1j * r3, 1, complex(-0.5, r3 / 2), complex(-0.5, -r3 / 2)]
    a(4, G(2, 1) ** 2 == G(3, 4) and all((z - 1) ** 4 == 16 for z in (3, -1, 1 + 2j, 1 - 2j)) and all(abs(z**6 + 7 * z**3 - 8) < 1e-9 for z in six), says="(a) ±(2 + i); (b) 3, −1, 1 ± 2i; (c) −2, 1 ± √3 i, 1, −½ ± (√3/2) i")
    five = _nth(100 + 100j, 5)
    a(5, _shown(((five[0], "2.692", "9"),)) and all(_reads(z, re, im) for z, re, im in zip(five, ("2.66", "0.42", "-2.40", "-1.90", "1.22"), ("0.42", "2.66", "1.22", "-1.90", "-2.40"))) and rounds_to(25**0.2, "1.904") and _same(five[3], -(25**0.2) * (1 + 1j)) and G(1, 1) ** 5 == G(-4, -4), says="size 2.692 at 9°, 81°, 153°, 225° and 297°. The one at 225° is −1.904 (1 + i), with 1.904⁵ = 25.")
    u, v = _pol(1, 50), cmath.exp(1j)
    path = [abs(sum(u**j for j in range(n))) for n in range(37)]
    a(6, path[36] < 1e-12 and min(path[1:36]) > 0.1 and max(path) == path[18] and _all(((path[18], "2.37"), (abs(u - 1), "0.845"), (2.37 * math.sin(math.radians(25)), "1.00"), (44 / 2 / math.pi, "7.003"), (100 * abs((v**44 - 1) / (v - 1)), "1.8"))) and 36 * 50 == 5 * 360, says="(a) (uⁿ − 1)/(u − 1); (b) after 36 drives and 5 turns; (c) 2.37 m; (d) no, because π is irrational")
    got = G("0.49", "1.30")
    a(7, all(G(p, q) ** 4 == G(-4) for p in (1, -1) for q in (1, -1)) and _all(((_deg(-0.95 + 3.80j), "104.04"), (_deg(-0.95 + 3.80j) / 4, "26.0"), (_deg(0.49 + 1.30j), "69.3"), (_deg(0.49 + 1.30j) - 45, "24.3"))) and got**2 == G("-1.4499", "1.274") and _reads((0.49 + 1.30j) ** 4, "0.48", "-3.69"), says="(a) −4 for all; (b) −4 $$e^{4i\\varphi}$$; (c) 26.0°, 116.0°, 206.0° or 296.0°; (d) 26.0°")
    sets = ((0, 6), (0, 4, 8), (0, 3, 6, 9), (0, 4, 8, 1, 7), (2, 3, 5, 6, 9, 10, 11), range(0, 12, 2), (1, 2, 4, 5, 7, 8, 10, 11), (1, 2, 3, 5, 6, 7, 9, 10, 11), (1, 2, 3, 4, 5, 7, 8, 9, 10, 11), range(12))
    a(8, all(_slots(12, *s) < 1e-12 and len(set(s)) == len(s) for s in sets) and [len(s) for s in sets] == [2, 3, 4, 5, 7, 6, 8, 9, 10, 12] and close(_slots(12, *range(1, 12)), 1), says="(a) the sum of the $$\\omega^k$$ is 0; (b) for example 0, 6; 0, 4, 8; 0, 3, 6, 9; (c) 0, 4, 8, 1, 7; (d) 2, 3, 5, 6, 9, 10, 11; (e) 1 and 11")
    lefts = [z for z in _nth(1, 6) if z.real < -1e-9]
    two = [z for z in _nth(-1, 4) if z.real < 0]

    def poly(zeros, s):
        return math.prod((s - z for z in zeros), start=1 + 0j)

    a(9, len(lefts) == 3 and len(two) == 2 and all(_same(poly(lefts, s), s**3 + 2 * s**2 + 2 * s + 1) and _same(poly(two, s), s * s + r2 * s + 1) for s in (2, -3, 1 + 2j)) and _same(poly(lefts, 2), 21) and 21 * 3 == 2**6 - 1, says="(a) the six sixth roots of 1; (b) −1 and −½ ± (√3/2) i; (c) s³ + 2s² + 2s + 1; (d) s² + 1.414 s + 1")

    def rail(x):
        return math.exp(-x) * (math.cos(x) + math.sin(x))

    a(10, G(-1, 1) ** 4 == G(-4) and _all(((math.exp(10), "22026"), (math.exp(-10), "0.000045"), (rail(1), "0.51"), (rail(2), "0.07"), (3 * math.pi / 4, "2.36"), (rail(3 * math.pi / 4), "0.0"))) and rail(2.5) < 0, says="One root of four was used, and it is one that grows. The usable rates are −1 ± i.")
    x = 2 * math.cos(math.radians(72))
    a(11, close(x * x + x, 1) and _all(((x / 2, "0.3090"), ((math.sqrt(5) - 1) / 4, "0.3090"), (2 * math.cos(math.radians(144)), "-1.618"), (math.sqrt(125), "11.18"), (20 * math.sin(math.radians(36)), "11.76"))) and close((math.sqrt(125) - 5) / 2, 10 * math.cos(math.radians(72))), says="(a) mirror images add to twice the real part; (b) cos 72° = (√5 − 1)/4 = 0.3090; (c) it is 2 cos 144°; (d) by drawing √125 with a right triangle")
    a(12, all(_same(z**4 + 1, (z * z - r2 * z + 1) * (z * z + r2 * z + 1)) and _same(z**4 + 4, (z * z - 2 * z + 2) * (z * z + 2 * z + 2)) for z in (2, 1 + 3j, -0.7)) and 10**4 + 4 == 82 * 122 and all(n**4 + 4 == ((n - 1) ** 2 + 1) * ((n + 1) ** 2 + 1) for n in range(1, 30)), says="(a) (z² − √2 z + 1)(z² + √2 z + 1); (b) (z² − 2z + 2)(z² + 2z + 2); (c) both factors are at least 2 for n > 1; (d) 82 · 122")
    a(13, all(close(math.prod(abs(1 - z) for z in _nth(1, n)[1:]), n) for n in range(2, 12)), says="Put z = 1 into 1 + z + … + zⁿ⁻¹ = (z − ω)…(z − ωⁿ⁻¹) and take sizes.")
    # the paper
    arms = (12, 78, -7)
    m4 = sum(_pol(1, 4 * d) for d in arms) / 3
    a("paper", all(_reads(_pol(1, 4 * d), re, im) for d, re, im in zip(arms, ("0.669", "0.669", "0.883"), ("0.743", "-0.743", "-0.469"))) and _reads(m4, "0.740", "-0.156") and _shown(((m4, "0.757", "-11.9"),)) and _all(((_deg(m4) / 4, "-3.0"), (sum(arms) / 3, "27.7"))) and close(abs(_pol(1, 40) - _pol(1, 10)) ** 2, 2 - 2 * math.cos(math.radians(30))), says="$$0.740 - 0.156i$$")


# ----- 7.7 trigonometry from exponentials -----


def _times(p, q):
    """Two lists of arrows {speed: strength}, multiplied: strengths multiply, speeds add."""
    out = {}
    for j, a in p.items():
        for k, b in q.items():
            s = tuple(x + y for x, y in zip(j, k)) if isinstance(j, tuple) else j + k
            out[s] = out.get(s, G(0)) + a * b
    return {k: v for k, v in out.items() if v != G(0)}


def _arrows(p, n):
    out = p
    for _ in range(n - 1):
        out = _times(out, p)
    return out


def _cosines(k=1, a=1):
    return {k: G(F(a, 2)), -k: G(F(a, 2))}


def _sines(k=1, a=1):
    return {k: G(0, -F(a, 2)), -k: G(0, F(a, 2))}


def _waves(p):
    """{speed: (cosine, sine)} of a real wave, exact."""
    assert all(p[k].a == p[-k].a and p[k].b == -p[-k].b for k in p)
    return {k: (2 * p[k].a, -2 * p[k].b) if k else (p[k].a, 0) for k in p if k >= 0}


def _mean_size(n, x):
    """The mean of n arrows, each turned by x: straight from the arrows, and signed by the middle direction."""
    s = sum(cmath.exp(1j * k * x) for k in range(n)) / n
    return (s * cmath.exp(-0.5j * (n - 1) * x)).real


def _bessel(n, x):
    return sum((-1) ** k * (x / 2) ** (2 * k + n) / math.factorial(k) / math.factorial(k + n) for k in range(30))


@page(S + "trigonometry-from-exponentials/")
def _(a):
    cosd, sind = (lambda d: math.cos(math.radians(d))), (lambda d: math.sin(math.radians(d)))
    c1, s1 = _cosines(), _sines()
    c3 = _waves(_arrows(c1, 3))
    a("square", _waves(_arrows(c1, 2)) == {0: (F(1, 2), 0), 2: (F(1, 2), 0)}, says="= \\frac12 + \\frac12\\cos 2\\theta$$")
    a("cube", c3 == {1: (F(3, 4), 0), 3: (F(1, 4), 0)} and 1 - F(3, 10) * c3[1][0] == F(775, 1000) and F(3, 10) * c3[3][0] == F(75, 1000) and rounds_to(100 * 0.075 / 0.775, "10"), says="= 0.775\\cos\\theta - 0.075\\cos 3\\theta$$")
    a("half volume", _all(((0.5 - 0.3 * 0.125 * 0.75, "0.472"), (0.3 * 0.125 * 0.25, "0.0094"), (100 * 0.009375 / 0.471875, "2"))), says="$$0.3 \\cdot 0.125 \\cdot 0.25 = 0.0094$$")
    a("sine cubed", _waves(_arrows(s1, 3)) == {1: (0, F(3, 4)), 3: (0, F(-1, 4))}, says="= \\frac34\\sin\\theta - \\frac14\\sin 3\\theta$$")
    a("products", all(close(cosd(p) * cosd(q), (cosd(p + q) + cosd(p - q)) / 2) and close(sind(p) * sind(q), (cosd(p - q) - cosd(p + q)) / 2) and close(cosd(3 * p), 4 * cosd(p) ** 3 - 3 * cosd(p)) and close(cosd(p) + cosd(q), 2 * cosd((p - q) / 2) * cosd((p + q) / 2)) for p, q in ((37, 81), (110, 23))), says="$$\\cos 3\\theta = 4c^3 - 3c$$")
    chain = sum(_pol(1, 25 * k) for k in range(8))
    a("chain", _shown(((chain, "4.55", "87.5"),)) and rounds_to(sind(100) / sind(12.5), "4.55"), says="sin 100° / sin 12.5° = 4.55")
    # examples
    two = {(1, 0): G(F(1, 2)), (-1, 0): G(F(1, 2)), (0, 1): G(F(1, 2)), (0, -1): G(F(1, 2))}
    cube = {k: 2 * v.a for k, v in _arrows(two, 3).items() if k > (0, 0)}
    a("ghosts", cube[(1, -2)] == cube[(2, -1)] == F(3, 4) and cube[(1, 0)] == F(9, 4) and cube[(3, 0)] == F(1, 4) and sum(cube.values()) == 8 and len(cube) == 8 and close(2 * 98.1 - 97.3, 98.9) and close(2 * 97.3 - 98.1, 96.5) and rounds_to(3 * 97.3, "292") and rounds_to(2 * 98.1 + 97.3, "294") and close(1 - 0.02 * 9 / 4, 0.955), says="$$1 - 0.02 \\cdot \\tfrac94 = 0.955$$")
    a("weaker signal", _all(((0.015 / 8, "0.0019"), (0.5 - 0.02 * 0.125 * 9 / 4, "0.494"), (100 * 0.015 / 0.955, "1.6"), (100 * 0.001875 / 0.494375, "0.4"))), says="The ghost is now 0.4% of a station and no longer 1.6%.")
    turn = lambda f, rate: 2 * math.pi * f / rate
    a("heartbeat", abs(_mean_size(10, turn(50, 500))) < 1e-12 and rounds_to(_mean_size(10, turn(10, 500)), "0.936") and _all(((math.sin(0.62832), "0.58779"), (10 * math.sin(turn(10, 500) / 2), "0.62791"), (turn(10, 500), "0.12566"))), says="= \\frac{0.58779}{0.62791} = 0.936$$")
    a("heartbeat in Canada", rounds_to(_mean_size(10, turn(60, 500)), "-0.160") and abs(_mean_size(25, turn(60, 500))) < 1e-12 and rounds_to(_mean_size(25, turn(10, 500)), "0.637") and rounds_to(_mean_size(10, turn(10, 600)), "0.955") and abs(_mean_size(10, turn(60, 600))) < 1e-12 and _all(((10 * math.sin(0.37699), "3.6812"), (25 * math.sin(turn(10, 500) / 2), "1.5698"), (10 * math.sin(turn(10, 600) / 2), "0.52336"))) and close(4.5 / 500, 0.009), says="= \\frac{0.5}{0.52336} = 0.955$$")
    power = lambda d: 12 * cosd(d) * 0.8 * cosd(d - 60)
    a("buoy", all(close(power(d), 4.8 * cosd(2 * d - 60) + 2.4) for d in range(0, 360, 7)) and close(sum(power(d) for d in range(360)) / 360, 2.4) and close(9.6 * cosd(120), -4.8) and close(power(0), 4.8) and close(0.5 * (12 * _pol(0.8, 60)).real, 2.4), says="the mean power is 2.4 kW")
    # the problems
    v = 0.7
    e = lambda k: cmath.exp(1j * k * v)
    a(1, _same(3 * e(5) + 3 * e(-5), 6 * math.cos(5 * v)) and _same(-2j * e(3) + 2j * e(-3), 4 * math.sin(3 * v)) and _same(5 * e(2) + 5 * e(-2), 10 * math.cos(2 * v)) and _same(3j * e(1) - 3j * e(-1), -6 * math.sin(v)) and _same((2 - 1j) * e(1) + (2 + 1j) * e(-1), 4 * math.cos(v) + 2 * math.sin(v)) and _same(e(1) + 2 * e(-1), 3 * math.cos(v) - 1j * math.sin(v)), says="(a) $$3e^{5it} + 3e^{-5it}$$. (b) $$-2i\\,e^{3it} + 2i\\,e^{-3it}$$. (c) $$10\\cos 2x$$. (d) $$-6\\sin x$$. (e) $$4\\cos x + 2\\sin x$$. (f) $$3\\cos x - i\\sin x$$, which is not real for every x.")
    a(2, _waves(_arrows(c1, 4)) == {0: (F(3, 8), 0), 2: (F(1, 2), 0), 4: (F(1, 8), 0)} and _waves(_arrows(s1, 4)) == {0: (F(3, 8), 0), 2: (F(-1, 2), 0), 4: (F(1, 8), 0)} and _waves(_times(_arrows(s1, 2), _arrows(c1, 2))) == {0: (F(1, 8), 0), 4: (F(-1, 8), 0)}, says="(a) $$\\tfrac38 + \\tfrac12\\cos 2x + \\tfrac18\\cos 4x$$. (b) $$\\tfrac38 - \\tfrac12\\cos 2x + \\tfrac18\\cos 4x$$. (c) $$\\tfrac18 - \\tfrac18\\cos 4x$$. (d) $$\\cos 2x$$, a difference of two squares.")
    a(3, _waves(_times(_sines(5), _cosines(2))) == {3: (0, F(1, 2)), 7: (0, F(1, 2))} and _waves(_times(_sines(3), s1)) == {2: (F(1, 2), 0), 4: (F(-1, 2), 0)} and _waves(_times(_times(c1, _cosines(2)), _cosines(4))) == {k: (F(1, 4), 0) for k in (1, 3, 5, 7)} and close(cosd(20) * cosd(40) * cosd(80), 0.125), says="(a) $$\\tfrac12\\sin 7x + \\tfrac12\\sin 3x$$. (b) $$\\tfrac12\\cos 2x - \\tfrac12\\cos 4x$$. (c) $$\\tfrac14(\\cos x + \\cos 3x + \\cos 5x + \\cos 7x)$$. (d) $$\\tfrac18$$.")
    q = G(F(3, 5), F(4, 5)) ** 4
    a(4, q == G(F(-8432, 10000), F(-5376, 10000)) and all(8 * c**4 - 8 * c**2 + 1 == c**4 - 6 * c**2 * (1 - c**2) + (1 - c**2) ** 2 for c in (F(1, 3), F(2, 7), F(5, 9))), says="(a) $$8c^4 - 8c^2 + 1$$. (b) $$4c^3s - 4cs^3$$. (c) −0.8432 and −0.5376.")
    a(5, _same(e(2) - 1, 2j * math.sin(v) * e(1)) and close(math.sin(7 * v) - math.sin(3 * v), 2 * math.sin(2 * v) * math.cos(5 * v)) and [d for d in range(361) if abs(cosd(d) + cosd(3 * d)) < 1e-9] == [45, 90, 135, 225, 270, 315] and rounds_to(sum(cosd(10 * k) for k in range(1, 9)), "5.215") and close(sind(40) / sind(5) * cosd(45), sum(cosd(10 * k) for k in range(1, 9))), says="(a) $$2i\\sin x\\;e^{ix}$$. (b) $$2\\sin 2x\\cos 5x$$. (c) 45°, 90°, 135°, 225°, 270°, 315°. (d) 5.215.")
    both = {k: _cosines(1).get(k, G(0)) + _cosines(2).get(k, G(0)) for k in (-2, -1, 1, 2)}
    a(6, 1064 / 2 == 532 and set(_waves(_times(both, both))) == {0, 1, 2, 3, 4} and rounds_to(1064 / 3, "354.7") and 1064 / 4 == 266, says="(a) $$A\\cos\\theta + \\tfrac{bA^2}{2} + \\tfrac{bA^2}{2}\\cos 2\\theta$$. (b) 532 nm. (c) It becomes four times as strong. (d) The speeds 0 to 4; new are 3 (354.7 nm) and 4 (266 nm). (e) The rule forces b = 0.")
    th = 2 * math.pi * 440 / 48000
    y = [0, math.sin(th)]
    for _k in range(200):
        y.append(2 * math.cos(th) * y[-1] - y[-2])
    a(7, all(abs(y[k] - math.sin(k * th)) < 1e-9 for k in range(200)) and _all(((th, "0.0575959"), (2 * math.cos(th), "1.996684"), (math.acos(0.9985), "0.054779"), (math.acos(0.9985) / 2 / math.pi * 48000, "418.5"), (2 - 2 * math.cos(th), "0.003316"), (y[2], "0.114937"))) and 0.8 < 12 * math.log2(440 / 418.48) < 1, says="(a) See above. (b) $$2\\cos\\theta$$, 0 and $$\\sin\\theta$$; one multiplication and one subtraction per step. (c) θ = 0.0575959, stored number 1.996684. (d) 418.5 turns a second, nearly a semitone too low.")
    soft = lambda p: abs((cmath.exp(2j * math.pi / p) + 2 + cmath.exp(-2j * math.pi / p)) / 4)
    a(8, soft(2) < 1e-12 and close(soft(4), 0.5) and _all(((soft(20), "0.9755"), (soft(4) ** 10, "0.00098"), (soft(20) ** 10, "0.781"), (2 - soft(20), "1.024"), (2 - soft(4), "1.5"), (2 - soft(2), "2"))), says="(a) $$\\tfrac12 + \\tfrac12\\cos\\theta = \\cos^2\\tfrac\\theta2$$. (b) 0, 0.5 and 0.9755. (c) 0.00098 and 0.781. (d) $$1 + \\sin^2\\tfrac\\theta2$$, which is 2, 1.5 and 1.024. (e) Yes, except for the finest stripes, which are lost.")
    r, ln = 43, 140
    exact = lambda d: r * cosd(d) + math.sqrt(ln**2 - (r * sind(d)) ** 2)
    split = lambda d: ln - r * r / 4 / ln + r * cosd(d) + r * r / 4 / ln * cosd(2 * d)
    a(9, max(abs(exact(d) - split(d)) for d in range(361)) < 0.2 and _all(((r * r / 4 / ln, "3.30"), (4 * r * r / 4 / ln, "13.2"), (r / ln, "0.307"), (4 * r * r / 4 / ln / r, "0.307"))) and abs(sum(_pol(1, d) for d in (20, 200, 200, 20))) < 1e-12 and _same(sum(_pol(1, 2 * d) for d in (20, 200, 200, 20)), _pol(4, 40)) and all(abs(sum(_pol(1, k * d) for d in (20, 140, 260))) < 1e-12 for k in (1, 2)), says="(a) $$l - \\tfrac{r^2}{4l} + r\\cos\\theta + \\tfrac{r^2}{4l}\\cos 2\\theta$$, second wave 3.30 mm. (b) The first cancels, the second adds up to 13.2 mm. (c) 100 times a second. (d) 0.307 times as large. (e) Together they make a pure up-and-down pull that cancels the second wave. (f) No, both waves cancel.")
    a(10, all(close(200 * sind(d) ** 2, 100 - 100 * cosd(2 * d)) and close(sind(d) ** 3, 0.75 * sind(d) - 0.25 * sind(3 * d)) and close(2 * sind(d) + 2 * sind(d - 60), 4 * cosd(30) * sind(d - 30)) for d in (0, 17, 200)) and rounds_to(4 * cosd(30), "3.46") and rounds_to(2 * cosd(30), "1.73"), says="(a) $$(2i)^2 = -4$$ was forgotten; the power is $$100 - 100\\cos 2x$$ watts, mean 100 watts. (b) The sign is wrong; $$\\tfrac34\\sin x - \\tfrac14\\sin 3x$$. (c) A factor 2 was lost; the amplitude is 3.46 amperes.")
    a(11, all(close(cosd(5 * d), 16 * cosd(d) ** 5 - 20 * cosd(d) ** 3 + 5 * cosd(d)) for d in (7, 50, 133)) and all(abs(16 * cosd(d) ** 5 - 20 * cosd(d) ** 3 + 5 * cosd(d)) < 1e-12 for d in (18, 54, 90, 126, 162)) and close(math.sqrt((5 + math.sqrt(5)) / 8), cosd(18)) and _all(((cosd(18), "0.95106"), (cosd(18) ** 2, "0.9045"), (cosd(54) ** 2, "0.3455"), (cosd(54), "0.5878"))), says="(a) See above. (b) cos 90° = 0, so $$16c^4 - 20c^2 + 5 = 0$$. (c) $$\\cos 18° = \\sqrt{\\tfrac{5 + \\sqrt5}{8}} = 0.95106$$; the others are cos 54°, cos 90°, cos 126° and cos 162°.")
    spike = lambda n, d: 1 + 2 * sum(cosd(k * d) for k in range(1, n + 1))
    a(12, all(close(spike(n, d), sind((n + 0.5) * d) / sind(d / 2)) for n in (1, 4, 10) for d in (13, 90, 171)) and spike(10, 0) == 21 and abs(spike(10, 360 / 21)) < 1e-12 and rounds_to(360 / 21, "17.1") and close(sum(spike(10, d) for d in range(360)) / 360, 1), says="(a) See above. (b) 2n + 1. (c) At $$\\tfrac{360°}{2n+1}$$; for n = 10 the spike reaches 17.1° to each side. (d) 1. (e) A shorter pulse needs a wider range of frequencies.")
    a(13, all(_arrows(c1, n) == {n - 2 * k: G(F(math.comb(n, k), 2**n)) for k in range(n + 1)} for n in (4, 7, 10)) and _arrows(c1, 4)[0] == G(F(3, 8)) and 0 not in _arrows(c1, 7) and math.comb(10, 5) == 252 and rounds_to(252 / 1024, "0.246"), says="(a) See above. (b) 0 for odd n, $$\\tfrac{1}{2^n}\\tbinom{n}{n/2}$$ for even n. (c) 0.375 and 0.246. (d) 0.246; every bracket is a coin toss.")
    # the paper
    a("layers", _all(zip((_bessel(n, 1) for n in range(4)), ("0.765", "0.440", "0.115", "0.020"))) and _all(((1 - 1 / 4, "0.750"), (1 / 2 - 1 / 16, "0.438"), (1 / 8, "0.125"), (1 / 48, "0.021"))) and all(abs(p - _bessel(n, 1)) < 0.02 for n, p in enumerate((0.75, 0.4375, 0.125, 1 / 48))), says="| 0 | $$1 - \\tfrac{I^2}{4}$$ | 0.750 | 0.765 |")
    j = ("-0.397", "-0.066", "0.364", "0.430", "0.281", "0.132")
    tone = lambda k: 2 / 720 * sum(math.sin(math.radians(d / 2) + 4 * math.sin(math.radians(d / 2))) * math.sin(k * math.radians(d / 2)) for d in range(720))
    a("folding", _all(zip((_bessel(n, 4) for n in range(6)), j)) and _all(zip((tone(k) for k in range(1, 5)), ("-0.761", "0.364", "0.083", "0.562"))), says="| 200 | −0.066 | +0.430 | 0.364 |")
    a("beats", 2 * 440.5 - 440 == 441 and 900 - 600.5 == 299.5 and 2 * 600.5 - 900 == 301 and abs(sum(math.sin(math.radians(d) + 4 * math.sin(math.radians(d))) for d in range(360))) < 1e-9, says="They beat 1.5 times a second.")


# ----- 7.8 hyperbolic functions -----


def _halve(g, low, high):
    """The place between low and high where g changes its sign."""
    for _ in range(100):
        mid = (low + high) / 2
        low, high = (mid, high) if (g(low) < 0) == (g(mid) < 0) else (low, mid)
    return low


def _string(length, gap):
    """(a, depth) of a hanging string: a from sinh u / u = length / gap."""
    u = _halve(lambda u: math.sinh(u) / u - length / gap, 1e-4, 9)
    a = gap / 2 / u
    return a, a * (math.cosh(u) - 1)


def _disc_way(u, v):
    """The distance of the Poincare disc, equation (1) of the paper."""
    return math.acosh(1 + 2 * abs(u - v) ** 2 / (1 - abs(u) ** 2) / (1 - abs(v) ** 2))


def _speed(lam, h):
    return math.sqrt(9.81 * lam / 2 / math.pi * math.tanh(2 * math.pi * h / lam))


@page(S + "hyperbolic-functions/")
def _(a):
    ch, sh, th, ln = math.cosh, math.sinh, math.tanh, math.log
    e = lambda x: (F(1, 2) * (x + 1 / F(x)), F(1, 2) * (x - 1 / F(x)))  # (cosh, sinh) from e^x, exact
    a("table", _all(zip((ch(x) for x in (0.5, 1, 2, 3)), ("1.1276", "1.5431", "3.7622", "10.0677"))) and _all(zip((sh(x) for x in (0.5, 1, 2, 3)), ("0.5211", "1.1752", "3.6269", "10.0179"))) and close(5 * (math.exp(0.7) + math.exp(-0.7)), 10 * ch(0.7)), says="| sinh x | 0 | 0.5211 | 1.1752 | 3.6269 | 10.0179 |")
    a("identity", all(c * c - s * s == 1 for c, s in map(e, (F(2), F(1, 3), F(7, 5)))), says="$$\\cosh^2 x - \\sinh^2 x = 1$$")
    n = 20000
    long = sum(math.hypot(1.7 / n, ch(1.7 * (k + 1) / n) - ch(1.7 * k / n)) for k in range(n))
    a("length of the curve", abs(long - sh(1.7)) < 1e-6 and abs((ch(1.7 + 1e-6) - ch(1.7 - 1e-6)) / 2e-6 - sh(1.7)) < 1e-6, says="So **sinh x is the length of the curve**")
    a("ratio table", _all((sh(u) / u, s) for u, s in ((0.540, "1.0493"), (0.543, "1.0499"), (0.544, "1.0501"), (0.548, "1.0508"))) and rounds_to(math.sqrt(0.3), "0.548"), says="| sinh u / u | 1.0493 | 1.0499 | 1.0501 | 1.0508 |")
    t, f = _string(21, 20)
    a("street", _all(((t, "18.39"), (10 / t, "0.5437"), (f, "2.79"), (6.5 - f, "3.71"), (18.39 * 0.1515, "2.79"), (ch(0.5437) - 1, "0.1515"), (math.sqrt(10.5**2 - 100), "3.2"))), says="18.39 \\cdot 0.1515 = 2.79 \\text{ metres}$$")
    u = _halve(lambda u: 10 / u * (ch(u) - 1) - 2, 0.01, 3)
    a("allowed string", _all(((u, "0.3948"), (10 / u, "25.33"), (20 / u * sh(u), "20.52"), (2 * 25.33 * sh(0.3948), "20.52"))) and _all(zip((_string(x, 20)[1] for x in (20.1, 20.5, 21, 22)), ("0.87", "1.95", "2.79", "4.01"))), says="| hangs down by | 0.87 m | 1.95 m | 2.79 m | 4.01 m |")
    x, y = 0.37, 1.21
    a("sums", close(ch(x + y), ch(x) * ch(y) + sh(x) * sh(y)) and close(sh(x + y), sh(x) * ch(y) + ch(x) * sh(y)) and close(ch(2 * x), 1 + 2 * sh(x) ** 2) and _same(cmath.cos(1j * x), ch(x)) and _same(cmath.sin(1j * x), 1j * sh(x)) and _same(cmath.cosh(1j * x), math.cos(x)), says="= \\frac{-\\sinh x}{i} = i\\sinh x$$")
    a("way back", all(close(math.asinh(v), ln(v + math.sqrt(v * v + 1))) for v in (-3, 0.2, 5)) and all(close(math.acosh(v), ln(v + math.sqrt(v * v - 1))) for v in (1.1, 6.4)) and all(close(math.atanh(v), ln((1 + v) / (1 - v)) / 2) for v in (-0.5, 0.9)), says="\\frac12\\ln\\frac{1 + y}{1 - y}")
    a("shortcut", close((10.5**2 - f * f) / 2 / f, t) and close(2 * t * math.asinh(10.5 / t), 20), says="a = \\frac{S^2 - f^2}{2f}$$")
    # examples
    a("handle", _all(((ch(1.2), "1.8107"), (160 / ch(1.2), "88.4"), (20 + 160 / ch(1.2), "108"), (ch(2.2), "4.5679"), (160 / ch(2.2), "35.0"), (math.acosh(6.4), "2.543"), (2.543 / 6, "0.42"), (2.543 / 11, "0.23"), (160 * math.exp(-1.2), "48"))), says="= \\ln\\left(6.4 + \\sqrt{6.4^2 - 1}\\right) = 2.543")
    a("power line, morning", _all(((1000 * (ch(0.15) - 1), "11.27"), (1000 * (0.15**2 / 2 + 0.15**4 / 24), "11.27"), (sh(0.15), "0.1505631"), (2000 * sh(0.15), "301.126"))), says="= 2000 \\cdot 0.1505631 = 301.126 \\text{ m}")
    warm = 301.126 * (1 + 50 * 0.000019)
    t2, f2 = _string(warm, 300)
    a("power line, afternoon", _all(((warm, "301.412"), (warm - 301.126, "0.286"), (warm / 300, "1.004707"), (math.sqrt(0.0282024), "0.16794"), (150 / 0.16794, "893.2"), (893.2 * (0.0282 / 2 + 0.0282**2 / 24), "12.62"))) and abs(t2 - 893.2) < 0.3 and abs(f2 - 12.62) < 0.01 and close(24 - 12.62, 11.38) and rounds_to(300 * 0.0282 / 6, "1.41"), says="The lowest point is now $$24 - 12.62 = 11.38$$ metres")
    t3 = 640 / _halve(lambda u: 640 / u * (ch(u) - 1) - 143, 0.01, 3)
    para = lambda x: 143 * (x / 640) ** 2
    chain = lambda x: t3 * (ch(x / t3) - 1)
    a("bridge", rounds_to(t3, "1455.4") and rounds_to(143 / 640**2, "0.00034912") and _all(zip((chain(x) for x in (160, 320, 480)), ("8.80", "35.32", "79.87"))) and _all(zip((para(x) for x in (160, 320, 480)), ("8.94", "35.75", "80.44"))) and _all(zip((para(x) - chain(x) for x in (160, 320, 480)), ("0.13", "0.43", "0.56"))), says="| difference | 0.13 | 0.43 | 0.56 |")
    # the problems
    a(1, e(F(2)) == (F(5, 4), F(3, 4)) and F(3, 4) / F(5, 4) == F(3, 5) and e(F(1, 3)) == (F(5, 3), F(-4, 3)) and e(F(4))[0] == F(2125, 1000) == 1 + 2 * F(3, 4) ** 2, says="(a) 1.25, 0.75, 0.6. (b) $$\\tfrac53$$, $$-\\tfrac43$$, $$-\\tfrac45$$. (c) 2.125 both times. (d) cosh x and tanh x.")
    a(2, e(F(5)) == (F(26, 10), F(24, 10)) and rounds_to(2.4 / 2.6, "0.923") and e(F(1, 2)) == (F(5, 4), F(-3, 4)) and e(F(3)) == (F(5, 3), F(4, 3)), says="(a) 2.6, 0.923 and ln 5. (b) 0.75 or −0.75. (c) $$\\tfrac53$$ and $$\\tfrac43$$. (d) No.")
    a(3, close(sh(2 * x), 2 * sh(x) * ch(x)) and close(ch(x) * ch(y), (ch(x + y) + ch(x - y)) / 2) and close(th(x + y), (th(x) + th(y)) / (1 + th(x) * th(y))) and close((ch(x) + sh(x)) ** 5, ch(5 * x) + sh(5 * x)) and rounds_to(15 / 17, "0.88235") and rounds_to(1.2 / 1.36, "0.88235"), says="(a) $$2\\sinh x\\cosh x$$. (b) $$\\tfrac12(\\cosh(x+y) + \\cosh(x-y))$$. (c) $$\\dfrac{\\tanh x + \\tanh y}{1 + \\tanh x\\tanh y}$$. (d) $$\\cosh nx + \\sinh nx$$, De Moivre's formula.")
    z = cmath.cos(1 + 1j)
    a(4, _same(cmath.cos(1j), ch(1)) and _reads(cmath.sin(2j), "0.0000", "3.6269") and _reads(z, "0.8337", "-0.9889") and close(abs(z) ** 2, math.cos(1) ** 2 + sh(1) ** 2) and rounds_to(abs(z) ** 2, "1.6730") and rounds_to(ln(2 + math.sqrt(3)), "1.317") and _same(cmath.cos(2 * math.pi - 1j * ln(2 + math.sqrt(3))), 2), says="(a) 1.5431 and 3.6269i. (b) 0.8337 − 0.9889i. (c) See above. (d) z = 2πk ± 1.317i.")
    a(5, _all(((ln(1 + math.sqrt(2)), "0.8814"), (ln(3 + math.sqrt(8)), "1.7627"), (ln(19) / 2, "1.4722"), (-2 * ln(2), "-1.386"))) and close(5 * ch(x) + 3 * sh(x), 4 * ch(x + ln(2))) and 5 * e(F(1, 4))[0] + 3 * e(F(1, 4))[1] == 5, says="(a) 0.8814. (b) ±1.7627. (c) 1.4722. (d) 4 cosh(x + ln 2), smallest value 4. (e) 0 and −1.386.")
    g, v = 9.81, 6.80
    t99 = math.atanh(0.99)
    drop = math.acosh(math.exp(10 * g / v**2)) * v / g
    a(6, _all(((t99, "2.6467"), (t99 * v / g, "1.835"), (-ln(0.0199) / 2, "1.9585"), (v * v / g, "4.7136"), (v * v / g * -ln(0.0199) / 2, "9.23"), (10 * g / v**2, "2.1215"), (math.exp(10 * g / v**2), "8.344"), (drop, "1.95"), (math.sqrt(20 / g), "1.43"), (v * v / g * ln(2), "3.27"), (v * drop - v * v / g * ln(2), "9.98"))), says="(a) gt at first, V in the end; V is the greatest speed. (b) 1.835 s and 9.23 m, both fit. (c) 1.95 s against 1.43 s. (d) $$\\ln\\cosh x \\approx x - \\ln 2$$; the lag of 3.27 m.")
    a(7, close(math.atanh(0.6), ln(2)) and close(math.atanh(0.8), ln(3)) and close((0.6 + 0.8) / (1 + 0.48), 35 / 37) and rounds_to(35 / 37, "0.946") and rounds_to(th(10 * ln(2)), "0.9999981") and rounds_to(1e6 * 2 / 1048577, "1.9") and rounds_to(250 * 1.5 / 9e16 * 1e15, "4.2"), says="(a) tanh(a + b). (b) ln 2 and ln 3, speed 0.946. (c) 0.9999981, 1.9 millionths are missing. (d) The correction is 4 parts in 10¹⁵.")
    a(8, _all(((_speed(100, 9999), "12.5"), (_speed(100, 25), "11.97"), (_speed(100, 5), "6.89"), (th(math.pi / 2), "0.9172"), (th(math.pi / 10), "0.3042"), (math.sqrt(g * 5), "7.00"), (t99 / 2 / math.pi, "0.42"), (981 / 2 / math.pi, "156.13"))), says="(a) $$\\sqrt{g\\lambda / 2\\pi}$$. (b) $$\\sqrt{gh}$$. (c) 12.5, 11.97 and 6.89 m/s. (d) From 0.42 λ on. (e) It turns parallel to the beach.")
    arch = lambda x: 211.49 - 20.96 * ch(0.032918 * x)
    wide = math.acosh((211.49 - 100) / 20.96) / 0.032918
    foot = 20.96 * 0.032918 * sh(0.032918 * 91.2)
    a(9, close(arch(0), 190.53) and rounds_to(arch(91.2), "0.03") and _all(((wide, "71.56"), (2 * wide, "143.1"), (foot, "6.93"), (math.degrees(math.atan(foot)), "81.8"), (1 / 0.032918, "30.38"), (20.96 / 30.38, "0.69"))), says="(a) 190.53 m and 0 m. (b) 143.1 m. (c) 6.93, an angle of 81.8°. (d) No. It is a cosh, but squeezed by the factor 0.69, like a chain that is heavier at its ends.")
    safe = lambda z: abs(z) + math.log1p(math.exp(-2 * abs(z))) - ln(2)
    a(10, all(close(safe(z), ln(ch(z))) for z in (-3, 0.5, 1, 10)) and rounds_to(safe(1000), "999.307") and rounds_to(ln(ch(1)), "0.43378") and rounds_to(ln(ch(10)), "9.31") and abs(ln(ch(0.01)) - 0.00005) < 1e-8, says="(a) cosh z ≈ 1 + z²/2, so L ≈ z²/2. (b) L ≈ z − ln 2. (c) The program overflowed; the value is 999.307, from the rearranged formula.")
    w = math.asinh(20 / 4 / math.sqrt(2)) / 3
    a(11, close(sh(3 * x), 3 * sh(x) + 4 * sh(x) ** 3) and _all(((20 / 4 / math.sqrt(2), "3.5355"), (3 * w, "1.9754"), (w, "0.65848"), (sh(w), "0.70711"))) and close(2 * math.sqrt(2) * sh(w), 2) and close(2 * math.sqrt(6 / 3), 2 * math.sqrt(2)), says="(a) $$3\\sinh u + 4\\sinh^3 u$$. (b) $$k = 2\\sqrt2$$. (c) x = 2. (d) $$k = 2\\sqrt{p/3}$$ is real, and sinh takes every value exactly once.")
    q = lambda u: ch(u) / u
    low = min((q(k / 10000), k / 10000) for k in range(5000, 20000))
    thin, fat = _halve(lambda u: q(u) - 2.5, 1.2, 4), _halve(lambda u: q(u) - 2.5, 0.1, 1.2)
    a(12, _all(zip(map(q, (0.5, 1, 1.1, 1.2, 1.3, 1.5, 2, 2.5)), ("2.255", "1.543", "1.517", "1.509", "1.516", "1.568", "1.881", "2.453"))) and _all(((low[0], "1.509"), (low[1], "1.2"), (10 / low[0], "6.63"), (fat, "0.4392"), (thin, "2.532"), (2 / fat, "4.55"), (2 / thin, "0.79"), (6.63 / 2.4, "2.76"))), says="(a) See above. (b) The smallest value is about 1.509 at u = 1.2. (c) 4.55 cm (the one you see) or 0.79 cm. (d) At 6.63 cm.")
    a(13, all(close(1 + 2 * sum(ch(k * x) for k in range(1, n + 1)), sh((n + 0.5) * x) / sh(x / 2)) for n in (2, 5)) and rounds_to(1 + 2 * ch(1) + 2 * ch(2), "11.6106") and _all(((sh(2.5), "6.05020"), (sh(0.5), "0.521095"))), says="(a) $$\\dfrac{\\sinh((n + \\frac12)x)}{\\sinh\\frac x2}$$. (b) 11.6106 on both sides. (c) Both sides are sums of powers of the same number u; if they agree for infinitely many u, they agree for all.")
    # the paper
    a("rings", _all(zip((th(d / 2) for d in (1, 2, 3, 4, 5)), ("0.462", "0.762", "0.905", "0.964", "0.987"))) and all(close(_disc_way(0, r), ln((1 + r) / (1 - r))) for r in (0.3, 0.9)) and _all(((2 * math.pi * sh(1), "7.4"), (2 * math.pi * sh(10) / 100, "692"), (2 * math.pi * 10, "62.8"), (3 * 2**9, "1536"), (62.83 / 1536, "0.04"), (69198 / 1536, "45"))), says="| drawn at r | 0.462 | 0.762 | 0.905 | 0.964 | 0.987 |")
    near, far = _disc_way(0.9, 0.9j), _disc_way(0.99, 0.99j)
    a("two leaves", _all(((1 + 3.24 / 0.0361, "90.75"), (near, "5.20"), (2 * ln(19), "5.89"), (100 * (1 - near / 2 / ln(19)), "12"), (100 * (1 - math.sqrt(0.5)), "29"), (100 * (1 - far / 2 / ln(199)), "7"), (ln(1.99999 / 0.00001), "12.2"))), says="= \\text{arcosh}\\,90.75 = 5.20$$")


# ----- 7.9 rotating arrows -----


def _swing(number, turn, times=1):
    """The swing with this complex number, at the angle `turn` (radians) of its arrow."""
    return (number * cmath.exp(1j * times * turn)).real


def _average(g, turns=1, n=720):
    """The mean of g(angle) over whole turns, taken at equal steps."""
    return sum(g(2 * math.pi * turns * k / n) for k in range(n)) / n


def _car(w, c=5):
    """How the body of the car answers the road, straight from Newton's law, by undoing (k + iwc)(Y - X) = -w^2 X."""
    push = 100 + 1j * w * c
    return push / (push - w * w)


def _quad(p, q):
    """The two solutions of s^2 + p s + q = 0."""
    d = cmath.sqrt(p * p - 4 * q)
    return (-p + d) / 2, (-p - d) / 2


@page(S + "rotating-arrows/")
def _(a):
    pi, ln, e = math.pi, math.log, math.exp
    ang = [2 * pi * k / 7 for k in range(7)]
    fits = lambda number, g: all(close(_swing(number, x), g(x)) for x in ang)
    d = math.radians
    # the steps
    a("dictionary", fits(-3j, lambda x: 3 * math.sin(x)) and fits(4 + 3j, lambda x: 4 * math.cos(x) - 3 * math.sin(x)) and _shown(((3 + 4j, "5.00", "53.13"),)), says="| $$4\\cos\\omega t - 3\\sin\\omega t$$ | 4 + 3i |")
    C, D = _pol(4, 30), _pol(3, 120)
    a("two swings", _reads(C, "3.464", "2.000") and _reads(D, "-1.500", "2.598") and _reads(C + D, "1.964", "4.598") and _shown(((C + D, "5.00", "66.87"),)), says="C + D &= 1.964 + 4.598i = 5\\,e^{i\\,66.87°}")
    h, w = 1e-6, 7.0
    a("rate", _same((2j * cmath.exp(1j * w * h) - 2j) / h, 1j * w * 2j, 1e-3) and _same(cmath.exp(-1j * 2 * pi * 50 * 0.005), -1j), says="\\text{the rate of change of the swing } C \\text{ is the swing } i\\omega\\,C")
    v0, v1 = 5.76 + 1.68j, 8.96 - 0.72j
    H = (v1 - v0) / 20
    U = v0 / H
    a("the fan", _reads(_pol(6.00, 16.26), "5.76", "1.68") and _reads(_pol(8.99, -4.59), "8.96", "-0.72") and _same(H, 0.16 - 0.12j) and _same(U, 18 + 24j) and _same(H * (U + 20), v1) and _shown(((H, "0.200", "-36.87"), (U, "30.0", "53.13"))) and rounds_to(_deg(-U) + 360, "233.13"), says="clip 30 grams to the rim at 233.13°.**")
    left = abs(U + _pol(30, 230))
    a("a small error", _all(((233.13 - 230, "3.13"), (60 * math.sin(d(1.565)), "1.64"), (left, "1.64"), (0.2 * left, "0.33"))), says="$$0.2 \\cdot 1.64 = 0.33$$ millimetres per second")
    amps = 230 / (12 + 9j)
    a("the lamp", _reads(amps, "12.27", "-9.20") and rounds_to(230 * 12.2667, "2821") and close(_average(lambda x: _swing(230 * math.sqrt(2), x) * _swing(amps * math.sqrt(2), x)), 230 * amps.real) and rounds_to(2 * pi * 50, "314.16"), says="230 \\cdot 12.267 = 2821$$ watts")
    s = -2 + 5j
    a("dying swing", close((cmath.exp(s) + cmath.exp(s.conjugate())).real, 2 * e(-2) * math.cos(5)) and rounds_to(e(-pi), "0.043") and all(_same(3 * z * z + 4 * z + 9, 0) for z in _quad(4 / 3, 3)), says="$$\\boxed{\\;m\\,s^2 + c\\,s + k = 0\\;}$$")
    a("the half and the bar", all(close(_average(lambda x: _swing(V, x) * _swing(W, x)), (V * W.conjugate()).real / 2) for V, W in ((3 + 1j, -2 + 5j), (1j, 4 + 4j))), says="and a quarter of that is $$\\tfrac12\\,\\text{Re}(V\\overline{I})$$")
    # the examples
    v = 40 / 3.6
    fast = _car(2 * pi * v / 0.8)
    a("the road", _same(_car(10), 1 - 2j) and close(abs(_car(math.sqrt(200))), 1) and close(abs(_car(math.sqrt(200), 11)), 1) and _all(((10 * 0.8 / 2 / pi, "1.273"), (36 / pi * 0.4, "4.58"), (abs(_car(10)), "2.24"), (v, "11.11"), (2 * pi * v / 0.8, "87.27"), (5 * 87.27, "436.3"), (87.27**2 - 100, "7516"), (abs(100 + 436.3j), "447.6"), (abs(7516 + 436.3j), "7529"), (abs(fast), "0.059"), (math.sqrt(200), "14.14"), (14.142 * 0.8 / 2 / pi, "1.80"), (14.142 * 0.8 / 2 / pi * 3.6, "6.5"), (v / 0.8, "14"))), says="= \\frac{447.6}{7529} = 0.059$$")
    t, slow = _quad(9.2, 101)[0], _quad(40, 101)
    a("the scale", _same(_quad(2, 101)[0], -1 + 10j) and rounds_to(ln(100), "4.605") and _all(((2 * pi / 10, "0.63"), (4.61 / 0.63, "7"), (t.real, "-4.6"), (t.imag, "8.94"), (e(-4.6 * 2 * pi / 8.94), "0.04"), (slow[0].real, "-2.71"), (slow[1].real, "-37.29"), (4.605 / 2.71, "1.70"), (math.sqrt(101), "10.05"), (2 * math.sqrt(50 * 5050), "1005"))) and close((slow[0] * slow[1]).real, 101), says="s = -20 \\pm \\sqrt{400 - 101} = -20 \\pm 17.29$$")
    edge = _deg(cmath.rect(1, math.acos(11 / 24)))
    share = sum(abs(4 + 3j * cmath.exp(2j * pi * k / 100000)) > 6 for k in range(100000)) / 100000
    a("the ferry", _all(((edge, "62.7"), (2 * 62.7 / 360 * 100, "35"), (share * 100, "35"), (share * 2.5, "0.87"))) and close(_average(lambda x: abs(4 + 3 * cmath.exp(1j * x)) ** 2), 25), says="35\\%$$ of the time, or 0.87 seconds in every 2.5.")
    # the problems
    z = 8 - 6j
    a(1, _reads(_pol(2, 135), "-1.414", "1.414") and fits(-6j, lambda x: 6 * math.cos(x - pi / 2)) and fits(z, lambda x: 8 * math.cos(x) + 6 * math.sin(x)) and _shown(((z, "10.00", "-36.87"), (-1 - 1j, "1.414", "-135.00"))) and fits(2j, lambda x: -2 * math.sin(x)) and fits(-1 - 1j, lambda x: -math.cos(x) + math.sin(x)), says="(a) $$-6i$$. (b) $$-1.414 + 1.414i$$. (c) −5. (d) $$8 - 6i$$, $$10\\cos(\\omega t - 36.87°)$$. (e) $$-2\\sin\\omega t$$. (f) $$1.414\\cos(\\omega t - 135°)$$.")
    a(2, _shown(((_pol(6, 20) + _pol(8, 110), "10.00", "73.13"), (_pol(10, 30) + _pol(10, 90), "17.32", "60.00"), (_pol(5, 100) - _pol(5, 40), "5.00", "160.00"))) and _same(1 + _pol(1, 120) + _pol(1, 240), 0) and _all(((6 * math.cos(d(20)), "5.638"), (8 * math.cos(d(110)), "-2.736"), (10 * math.cos(d(73.13)), "2.902"))), says="(a) $$10\\cos(\\omega t + 73.13°)$$. (b) $$17.32\\cos(\\omega t + 60°)$$. (c) 0. (d) $$5\\cos(\\omega t + 160°)$$.")
    w = 2 * pi * 15
    a(3, _all(((w, "94.25"), (w * 15, "1414"), (0.0015 * w * w, "13.324"), (w * 0.015, "1.41"), (w * w * 0.015, "133.2"), (133.2 / 9.81, "13.6"), (4 * 133.24 / 9.81, "54"), (0.060 * 15, "0.90"), (0.9 * pi / 2, "1.41"))), says="(a) $$1414i$$ mm/s and $$-133{,}240$$ mm/s². (b) 1.41 m/s and 13.6 times. (c) 2 times and 4 times.")
    box = lambda f, g=0.5, late=0.002: 1 + g * cmath.exp(-2j * pi * f * late)
    a(4, _same(box(125), 1 - 0.5j) and _same(box(250), 0.5) and _same(box(500), 1.5) and rounds_to(abs(box(125)), "1.118") and min(range(1, 1000), key=lambda f: abs(box(f))) in (250, 750) and all(_same(box(f, 1, 0.01), 0) for f in (50, 150, 250, 350)) and all(_same(box(f, 1, 0.01), 2) for f in (100, 200, 300)), says="(a) $$H = 1 + \\tfrac12 e^{-0.002\\,i\\omega}$$. (b) $$1 - 0.5i$$, 0.5 and 1.5, with sizes 1.118, 0.5 and 1.5. (c) 250, 750, 1250 and so on. (d) 10 ms, and 150, 250, 350 and so on disappear as well.")
    a(5, _same(_quad(6, 25)[0], -3 + 4j) and _same(_quad(10, 16)[0], -2) and _same(_quad(10, 16)[1], -8) and _same(_quad(0, 9)[0], 3j) and _same(_quad(-2, 10)[0], 1 + 3j) and _all(((2 * pi / 4, "1.57"), (ln(2) / 3, "0.231"), (ln(2) / 2, "0.347"), (2 * pi / 3, "2.09"), (ln(2), "0.693"))), says="(a) $$-3 \\pm 4i$$, dying swing, 1.57 s, halves in 0.231 s. (b) −2 and −8, creeps, halves in 0.347 s. (c) $$\\pm 3i$$, steady swing, 2.09 s. (d) $$1 \\pm 3i$$, growing swing, 2.09 s, doubles in 0.693 s.")
    A, B = _pol(1, 216), _pol(1, 288)
    p, q = 30 * math.sin(d(288 - 233.1301)) / math.sin(d(72)), 30 * math.sin(d(233.1301 - 216)) / math.sin(d(72))
    rest = U + 25 * A + 10 * B
    a(6, _same(p * A + q * B, -U, 1e-4) and _reads(A, "-0.8090", "-0.5878") and _reads(B, "0.3090", "-0.9511") and _all(((p, "25.80"), (q, "9.29"), (abs(rest), "0.89"), (0.2 * abs(rest), "0.18"), (24.535 / 0.9511, "25.80"))) and _reads(25 * A, "-20.23", "-14.69") and _reads(10 * B, "3.09", "-9.51") and rounds_to(rest.real, "0.86"), says="(a) Between 216° and 288°. (b) 25.8 g and 9.3 g. (c) 25 g and 10 g, which leaves 0.18 mm/s.")
    w = 2 * pi / 8
    a(7, _all(((w, "0.7854"), (3 * w, "2.356"), (abs(1 + 3j * w), "2.560"), (0.3 * abs(1 + 3j * w), "0.77"), (_deg(1 + 3j * w), "67.0"), (67 / 360 * 8, "1.5"), (60 * w, "47.12"), (0.77 / 47.13, "0.016"), (math.sqrt(1 / 0.81 - 1), "0.4843"), (0.4843 / 0.7854, "0.617"), (0.617 * 60, "37"))), says="(a) See above. (b) 0.77 degrees to each side, and the dial is 1.5 minutes late. (c) Not for the air, but the egg swings by only 0.016 degrees. (d) At most 0.62 minutes, about 37 seconds.")
    r, b = ln(0.75) / 12.5, 2 * pi * 0.8
    a(8, _all(((r, "-0.0230"), (b, "5.027"), (ln(0.1) / 10, "-0.230"), (0.230 / 0.0230, "10"), (0.0230**2 + 5.027**2, "25.271"), (math.sqrt(25.271 - 0.23**2), "5.022"), (math.sqrt(b * b + r * r - 0.23**2) / 2 / pi, "0.799"), (e(-0.230 * 12.5), "0.056"), (0.75**10, "0.056"))), says="(a) $$-0.0230 + 5.027i$$. (b) 10 times. (c) Almost nothing, 0.799 in place of 0.800 swings per second. (d) See above. It makes the swaying ten times smaller.")
    w = 2 * pi / (365 * 86400)
    q = math.sqrt(w / 1.2e-6)
    a(9, _same((q * (1 + 1j)) ** 2, 1j * w / 0.6e-6) and _all(((w * 1e7, "1.9924"), (q, "0.4075"), (ln(15 / 8), "0.6286"), (ln(15 / 8) / q, "1.54"), (ln(15 / 8) / 2 / pi * 365, "36.5"), (math.sqrt(365), "19.1"), (q * math.sqrt(365), "7.78"), (e(-3.89), "0.020"), (7 * e(-3.89), "0.14"), (1 / q, "2.45"), (100 / q / math.sqrt(365), "13"))), says="(a) See above. The real part weakens the swing, and the imaginary part delays it. (b) q = 0.4075 per metre, from 1.54 m on. (c) 36.5 days later. (d) About 0.14 degrees.")
    runs = [0.2 * abs(U + 20 * _pol(1, 120 * k)) for k in range(3)]
    a(10, _all(((6.00 / 0.15, "40"), (0.2 * abs(U - 40), "6.51"), (math.sqrt(484 + 576), "32.56"))) and _all(zip(runs, ("8.99", "8.42", "2.08"))), says="(a) 6.51 mm/s, worse than before. (b) He subtracted sizes in place of arrows. (c) With the same weight at another place: at 120° the reading is 8.42, at 240° it is 2.08.")
    sq = [x * x for x in (8.99, 8.42, 2.08)]
    mean = (80.82 + 70.90 + 4.33) / 3
    a(11, _all(zip(sq, ("80.82", "70.90", "4.33"))) and close(sum(x * x for x in runs) / 3, 36 + 16) and _all(((mean, "52.02"), (math.sqrt(mean - 36), "4.00"), ((80.82 / 0.04 - 1300) / 40, "18.0"), ((70.90 - 4.33) / 0.04 / 40 / math.sqrt(3), "24.0"))), says="(a) See above. (b) h = 0.200 and 30.0 grams. (c) $$U = 18 + 24i$$, so 30 grams at 233°.")
    g = 1.05
    a(12, all(_same(cmath.exp(0.01 * (100 * ln(g) + 200j * pi * k)), g) for k in (-2, 0, 1, 5)) and _all(((100 * ln(0.8), "-22.3"), (ln(1000), "6.908"), (6.908 / 22.3, "0.31"), (100 * ln(g), "4.88"), (0.693 / 4.88, "0.142"), (g**100, "131.5"), (1.02**100, "7.2"), (g**100 / 1.02**100, "18"), (ln(1000) / -ln(0.8), "31"))), says="(a) $$s = 100\\ln g + 200\\pi k\\,i$$ for every whole number k. (b) 0.31 s, and the tones 100, 200, 300 and so on. (c) It grows and doubles every 0.142 s. (d) 131.5 against 7.2. The tone with the largest g outgrows all others.")
    P, Q = 2 + 1j, -1 + 3j
    a(13, abs(_average(lambda x: _swing(P, x, 5) * _swing(Q, x, 7))) < 1e-9 and close(_average(lambda x: (_swing(P, x, 5) + _swing(Q, x, 7)) ** 2), abs(P) ** 2 / 2 + abs(Q) ** 2 / 2) and close(_average(lambda x: (_swing(P, x) + _swing(Q, x)) ** 2), abs(P + Q) ** 2 / 2), says="(a) The mean is at most a fixed number divided by T. (b) The mixed term disappears. (c) $$\\tfrac12\\lvert C + D \\rvert^2$$, between 0 and 4 times one swing. Two lamps have different rates, so their energies add.")
    # the paper
    lam = cmath.exp(-0.015 + 0.08j)
    hk = lambda k: 0.1 * e(-0.015 * k) * math.cos(0.04 * k) ** 2
    a("the memory", _all(((ln(0.01) / ln(0.9), "44"), (ln(0.01) / ln(0.99), "458"), (e(-16000 * 0.00005), "0.45"), (1.001**16000 / 1e6, "9"), (e(0.314), "1.37"), (e(31.4) / 1e13, "4"))), says="$$e^{-0.8} = 0.45$$ of the input is still there")
    a("the curve", all(close(hk(k), (0.05 * abs(lam) ** k + 0.05 * lam**k).real) for k in (0, 20, 39, 74, 100)) and _all(zip(map(hk, (0, 20, 39, 74, 100)), ("0.1000", "0.0360", "0.0000", "0.0319", "0.0095"))) and _all(((0.05 * lam**k).real, s) for k, s in ((20, "-0.0011"), (39, "-0.0278"), (74, "0.0154"), (100, "-0.0016"))) and max(range(50, 100), key=hk) == 74, says="| sum, $$h_k$$ | 0.1000 | 0.0360 | 0.0000 | 0.0319 | 0.0095 |")
    a("the slip", rounds_to((lam**39).real, "-0.557") and rounds_to(e(-0.015 * 39), "0.557") and close(abs(lam**39), e(-0.015 * 39)), says="But $$e^{-0.015 \\cdot 39} = 0.557$$.")


# ----- 7.10 the fundamental theorem of algebra -----


def _horner(coefs, z):
    """The polynomial with these coefficients, highest power first, at z."""
    total = 0
    for c in coefs:
        total = total * z + c
    return total


def _times_poly(*factors):
    """The product of polynomials, each given by its coefficients, highest power first."""
    out = [1]
    for f in factors:
        new = [0] * (len(out) + len(f) - 1)
        for i, x in enumerate(out):
            for j, y in enumerate(f):
                new[i + j] += x * y
        out = new
    return out


def _complete(coefs, *zeros, tol=1e-9):
    """These zeros, with multiplicity, rebuild the polynomial: the list is right and complete."""
    built = _times_poly([coefs[0]], *([1, -z] for z in zeros))
    return len(built) == len(coefs) and all(abs(x - y) < tol for x, y in zip(built, coefs))


def _rounds(coefs, radius=1, share=1.0, n=7200):
    """By how many turns the direction of the polynomial changes while z walks round (a share of) a circle."""
    turned, before = 0, _horner(coefs, radius + 0j)
    for k in range(1, n + 1):
        now = _horner(coefs, cmath.rect(radius, 2 * math.pi * share * k / n))
        turned += cmath.phase(now / before)
        before = now
    return turned / (2 * math.pi)


def _climb(coefs, top=2000, n=40000):
    """By how many degrees the direction of P(iw) turns while w grows from 0 to very large values."""
    turned, before = 0, _horner(coefs, 0j)
    for k in range(1, n + 1):
        now = _horner(coefs, 1j * top * (k / n) ** 3)
        turned += cmath.phase(now / before)
        before = now
    return math.degrees(turned)


@page(S + "fundamental-theorem-of-algebra/")
def _(a):
    pi, ln, e, sq = math.pi, math.log, math.exp, math.sqrt
    d = math.radians
    drone, small = (1, 5, 2, 58, 60), (1, 0, -2, 4)
    # the steps
    a("the drone", _complete(drone, -1, -6, 1 + 3j, 1 - 3j) and _times_poly((1, 7, 6), (1, -2, 10)) == list(drone) and _all(((ln(2), "0.69"), (2 * pi / 3, "2.1"))) and close(_horner(drone, 0), 60), says="= (s^2 + 7s + 6)(s^2 - 2s + 10)$$")
    a("the landscape", close(abs(_horner((1, 0, 1), 0.6j)), 1 - 0.36) and close(abs(_horner((1, 0, 1), 0.6)), 1.36), says="$$\\lvert 1 - y^2 \\rvert$$")
    a("rounds", _complete(small, -2, 1 + 1j, 1 - 1j) and [round(_rounds(small, r), 6) for r in (0.5, 1.7, 2.5)] == [0, 2, 3] and rounds_to(abs(1 + 1j), "1.41"), says="Two rounds. You can count zeros without finding a single one.")
    x, y, seen = 1.0, 4.0, []
    for _k in range(4):
        x, y = x - _horner((1, -5, 6), x) / (x - y), y - _horner((1, -5, 6), y) / (y - x)
        seen += [x, y]
    a("all at once", _all(tuple(zip(seen, ("1.6667", "3.3333", "1.9333", "3.0667", "1.9961", "3.0039", "1.99998", "3.00002")))), says="| 4 | 1.99998 | 3.00002 |")
    a("the road down", _same((0.1j) ** 2 + 1, 0.99), says="In the plane, h = 0.1i does it. The new height is 0.99.")
    # the examples
    seat = (1, 6, 58, 120, 400)
    a("the lorry seat", _complete(seat, -1 + 3j, -1 - 3j, -2 + 6j, -2 - 6j) and _all(((100 * e(-2), "14"), (100 * e(-1), "37"))), says="P(s) = (s^2 + 2s + 10)(s^2 + 4s + 40)")
    z1, z2 = 1j, _pol(1, -120)
    w0, w1 = z1 * z2, -(z1 + z2)
    a("the microphones", rounds_to(math.degrees(math.asin(-2 / 3)), "-41.8") and _reads(w0, "0.866", "-0.500") and _reads(w1, "0.500", "-0.134") and _all(((abs((1 - z1) * (1 - z2)), "2.45"), (abs(1 - 1j), "1.41"), (343 / 1000 / 2 * 100, "17"))) and all(_same(_horner((1, w1, w0), cmath.exp(1j * pi * math.sin(t))), 0) for t in (d(30), math.asin(-2 / 3))), says="$$w_0 = 0.866 - 0.5i, \\qquad w_1 = 0.5 - 0.134i, \\qquad w_2 = 1$$")
    pit = (-100, 220, -61, -66)
    worth = lambda p: sum(c / (1 + p) ** k for k, c in enumerate(pit))
    a("the gravel pit", _complete(pit, 1.1, 1.5, -0.4) and _all(((220 / 1.05, "209.52"), (61 / 1.05**2, "55.33"), (66 / 1.05**3, "57.01"), (worth(0.05), "-2.82"), (worth(0.2), "2.78"))) and abs(worth(0.1)) < 1e-9 and abs(worth(0.5)) < 1e-9, says="&= -100 + 209.52 - 55.33 - 57.01 \\\\[4pt] &= -2.82")
    # the problems
    a(1, _complete((1, 4, 13), -2 + 3j, -2 - 3j) and _complete((1, 1, 4, 4), -1, 2j, -2j) and _complete((1, 0, 0, 0, -81), 3, -3, 3j, -3j) and _complete((1, 0, 5, 0, 4), 1j, -1j, 2j, -2j) and _complete((1, -3, 3, -1), 1, 1, 1), says="(a) $$-2 \\pm 3i$$, does not split. (b) −1 and $$\\pm 2i$$, $$(z + 1)(z^2 + 4)$$. (c) $$\\pm 3$$ and $$\\pm 3i$$, $$(z - 3)(z + 3)(z^2 + 9)$$. (d) $$\\pm i$$ and $$\\pm 2i$$, $$(z^2 + 1)(z^2 + 4)$$. (e) 1, three times, $$(z - 1)^3$$.")
    five = _times_poly(*([1, -z] for z in (3, 2 - 1j, 2 + 1j, 4j, -4j)))
    a(2, all(abs(c.imag) < 1e-12 for c in five) and len(five) == 6 and any(abs(c.imag) > 1e-9 for c in _times_poly((1, -3), (1, -2 + 1j), (1, -4j))) and [k for k in range(8) if (7 - k) % 2 == 0] == [1, 3, 5, 7], says="(a) 1, 3, 5 or 7. (b) 5. (c) It is impossible for degree 4. (d) In 1, 2 or 3 points.")
    a(3, _complete((1, -4, 9, -4, 8), 2 + 2j, 2 - 2j, 1j, -1j) and _times_poly((1, -4, 8), (1, 0, 1)) == [1, -4, 9, -4, 8], says="$$2 - 2i$$, i and −i.")
    a(4, _times_poly((1, 3), (1, -2, 5)) == [1, 1, -1, 15] and _complete((1, 2 + 2j, -3 + 6j), -3, 1 - 2j) and _complete((1, 4.5, 31, 14.5), -2 + 5j, -2 - 5j, -0.5), says="(a) $$z^3 + z^2 - z + 15$$. (b) $$z^2 + (2 + 2i)z - 3 + 6i$$. (c) $$s^3 + 4.5s^2 + 31s + 14.5$$.")
    a(5, _complete((1, -0.5, -1, 4.25, -7.5), 1.5, 0.5 + 1.5j, 0.5 - 1.5j, -2), says="(a) −2. (b) The complex zeros of a real polynomial must be mirror images, and these two are not.")
    w = sq(5)
    b = sq(2.25 - 0.25**2)
    a(6, _complete((1, 6, 5, 0), 0, -1, -5) and _complete((1, 6, 5, 30), 1j * w, -1j * w, -6) and _complete((1, 6, 5, 12.375), -5.5, -0.25 + 1j * b, -0.25 - 1j * b) and _all(((w, "2.236"), (2 * pi / w, "2.81"))), says="(a) 0, −1 and −5. The first is an error that stays. (b) $$\\omega = 2.236$$ per minute and K = 30. (c) −6, and 2.81 minutes. (d) K = 12.375.")
    z = _quad(-1.25, 0.75)[0]
    years = 360 / _deg(z)
    run = [1, 1]
    for _k in range(7):
        run.append(0.5 * run[-1] + 1.5 * (0.5 * run[-1] - 0.5 * run[-2]))
    even, flat = _quad(-1.5, 1)[0], _quad(-0.55, 0.05)
    a(7, _reads(z, "0.625", "0.599") and _shown(((z, "0.866", "43.8"), (even, "1.000", "41.4"))) and _all(((years, "8.2"), (abs(z) ** years, "0.31"), (360 / _deg(even), "8.7"), (flat[0].real, "0.435"), (flat[1].real, "0.115"))) and _all(tuple(zip(run[2:], ("0.5", "-0.125", "-0.531", "-0.570", "-0.314", "0.035", "0.279")))), says="(a) $$z^2 - c(1 + v)z + cv = 0$$. (b) $$0.625 \\pm 0.599i$$, size 0.866, angle 43.8°, a cycle of 8.2 years, 31% left. (c) v = 2, with 8.7 years. (d) No cycles, the disturbance fades.")
    hits = {t: [cmath.sqrt(6.25 - t * t), cmath.sqrt(2.25 - t * t)] for t in (1, 2, 3)}
    ray = lambda t: _times_poly((1, 0, t * t - 6.25), (1, 0, t * t - 2.25))
    torus = lambda x, t: (math.hypot(x, t) - 2) ** 2 - 0.25
    a(8, all(_complete(ray(t), *hits[t], *(-u for u in hits[t])) for t in hits) and [sum(2 for u in hits[t] if u.imag == 0) for t in (1, 2, 3)] == [4, 2, 0] and all(abs(torus(u.real, t)) < 1e-9 for t in hits for u in hits[t] if u.imag == 0) and _all(((hits[1][0].real, "2.291"), (hits[1][1].real, "1.118"), (hits[2][0].real, "1.5"), (hits[2][1].imag, "1.323"), (hits[3][0].imag, "1.658"), (hits[3][1].imag, "2.598"))), says="(a) The outer radius 2.5 and the radius 1.5 of the hole. (b) 4, 2 and 0 hits. (c) At y = 1.5, where two zeros meet at 0 and leave the real axis. (d) No, but the program must be able to deal with fewer than four.")
    one, two = (1, 0.5, 1.5, 0.5), (1, -1, 1.2, -0.4)
    at = lambda c, deg: _horner(c, _pol(1, deg))
    table = ((0, "3.5", "0"), (30, "2.05", "2.18"), (60, "0", "1.73"), (90, "0", "0.5"), (120, "0.5", "0.87"), (150, "-0.55", "1.32"), (180, "-1.5", "0"))
    a(9, all(_reads(at(one, t) + 1e-12 * (1 + 1j), x, y) for t, x, y in table) and all(rounds_to(_deg(at(one, t)), s) for t, s in ((30, "46.8"), (60, "90"), (90, "90"), (120, "60"), (150, "112.6"))) and round(_rounds(one) - 1, 6) == 0 and round(_rounds(one, share=0.5) - 0.5, 6) == 0 and all(rounds_to(_deg(at(two, t)), s) for t, s in ((30, "79"), (60, "150"), (90, "18"), (120, "75"), (150, "128"), (70, "-170"), (75, "-35"))) and round(_rounds(two) - 3, 6) == 0, says="(a) 0°, 46.8°, 90°, 90°, 60°, 112.6°, 180°, in all 180°. (b) One zero inside, so not safe. (c) Three zeros inside, safe.")
    r3 = sq(3)
    wrong = _times_poly((1, -1j, -1), (1, 0, 1), (1, 1j, -1))
    right = _times_poly((1, -r3, 1), (1, 0, 1), (1, r3, 1))
    a(10, all(all(abs(x - y) < 1e-12 for x, y in zip(p, (1, 0, 0, 0, 0, 0, 1))) for p in (wrong, right)) and _same(_pol(1, 30) + _pol(1, 150), 1j) and close(2 * (2 - r3) * (2 + r3), 2), says="(a) Yes. (b) The pairs are mirrored in the wrong axis, so the factors are not real. (c) $$(x^2 - \\sqrt3x + 1)(x^2 + 1)(x^2 + \\sqrt3x + 1)$$.")
    hall = (0.2, 0.3, 0.5, 0.7, 1)
    big = _times_poly((-1, 1), hall)
    a(11, round(_rounds(hall), 6) == 0 and all(close(x, y) for x, y in zip(big, (-0.2, -0.1, -0.2, -0.2, -0.3, 1))) and close(sum(big), 0) and rounds_to(5**0.25, "1.5"), says="(a) $$a_0 - \\left((a_0 - a_1)z + \\dots + a_nz^{n+1}\\right)$$. (b) The bracket reaches the size $$a_0$$ only at z = 1, and $$P(1) > 0$$. (c) Yes, it is safe.")
    fixed = (1, 5, 22, 58, 60)
    q1, q2 = 11 - sq(61), 11 + sq(61)
    left = (_quad(2 * 1.9852, 1.9852**2 + 0.7208**2)[0], _quad(2 * 0.5148, 0.5148**2 + 3.6313**2)[0])
    a(12, abs(_climb(drone)) < 0.5 and abs(_climb(fixed) - 360) < 0.5 and _same(_horner(drone, 3j), 3**4 - 18 + 60 + 3j * (58 - 45)) and _all(((q1, "3.19"), (q2, "18.81"), (11.6**2 - 22 * 11.6 + 60, "-60.6"))) and _complete(fixed, left[0], left[0].conjugate(), left[1], left[1].conjugate(), tol=0.01), says="(a) See above. (b) $$(\\omega^4 - 2\\omega^2 + 60) + i\\omega(58 - 5\\omega^2)$$, and it turns by 0°. (c) Two. (d) It turns by 360°, so all four zeros lie on the left, and the drone is safe.")
    p, q = (1, -1, -2), (-3, 1)
    squares = [x + y for x, y in zip(_times_poly(p, p), [0, 0] + _times_poly(q, q))]
    a(13, squares == [1, -2, 6, -2, 5] and _complete((1, -1 - 3j, 1j - 2), 1j, 1 + 2j) and _complete((1, -2, 6, -2, 5), 1j, -1j, 1 + 2j, 1 - 2j), says="(a) All zeros are mirror pairs, and the leading coefficient is positive. (b) The product of one factor from each pair, times its conjugate. (c) $$(x^2 - x - 2)^2 + (1 - 3x)^2$$.")
    # the paper
    turn = lambda t: cmath.exp(1j * pi / 2 * (math.cos(d(t)) - 1))
    p, m = _pol(1, -120), -1j
    behind = lambda zs, first: max(abs((turn(t / 10) - zs[0]) * (turn(t / 10) - zs[1])) for t in range(first, 1801)) / abs((1 - zs[0]) * (1 - zs[1]))
    a("three rods", rounds_to(math.degrees(math.acos(-1 / 3)), "109.5") and _same(turn(90), -1j) and _same(turn(180), -1) and _complete((1, 1, 1), p, p.conjugate()) and _all(((behind((p, p.conjugate()), 1095), "0.333"), (behind((p, -1), 1095), "0.077"), (behind((m, -1), 900), "0.207"), (abs(1 - p), "1.732"), (2 * math.sin(d(15)), "0.518"), (4 * math.sin(d(22.5)) ** 2, "0.586"))) and _reads(1 - p, "1.500", "0.866"), says="= \\frac{0.268}{1.732 \\cdot 2} = 0.077$$")
    a("the slip", abs(_horner((1, 1 - p, -p), 0)) < 1.001 and rounds_to(abs(_horner((1, 1 - p, -p), 1)), "3.46"), says="Test it for θ = 0. It gives z = 0.")
    # the code
    a("sizes of the zeros", rounds_to(sq(10), "3.16") and [round(_rounds(drone, r), 6) for r in (0.5, 2, 4, 7)] == [0, 1, 3, 4], says="have the sizes 1, $$\\sqrt{10} = 3.16$$ (twice) and 6")


# ----- 7.11 functions of a complex number -----


def _logs(z, turns=2):
    """The logarithms of z on the floors -turns to turns, the principal value in the middle."""
    return [cmath.log(z) + 2j * math.pi * k for k in range(-turns, turns + 1)]


def _stretch(g, z, h=1e-6):
    """By which number g multiplies small arrows at z, tried in four directions. None if the directions disagree."""
    seen = [(g(z + h * d) - g(z)) / (h * d) for d in (1, 1j, -1, cmath.exp(0.7j))]
    return seen[0] if all(abs(s - seen[0]) < 1e-4 * max(1, abs(seen[0])) for s in seen) else None


def _along(path):
    """The change of the logarithm along a path, in small steps."""
    return sum(cmath.log(b / a) for a, b in zip(path, path[1:]))


def _on_circle(points, centre, radius):
    """All points have this distance from the centre."""
    return all(abs(abs(z - centre) - radius) < 1e-9 for z in points)


@page(S + "functions-of-a-complex-number/")
def _(a):
    pi, ln, e, sq = math.pi, math.log, cmath.exp, math.sqrt
    d = math.radians
    inv = lambda z: 1 / z
    # the steps
    a("square of a line", all(_same((1 + 1j * y) ** 2, complex(1 - (2 * y) ** 2 / 4, 2 * y)) for y in (-3, -0.5, 0, 2)), says="$$u = 1 - \\tfrac{v^2}{4}$$")
    a("reciprocal of a line", _on_circle([inv(1 + 1j * y) for y in (-3, -1, 0, 1, 3, 1000)], 0.5, 0.5) and _same(inv(1 - 3j), 0.1 + 0.3j) and _same(inv(1 + 1j), 0.5 - 0.5j), says="| 0.1 + 0.3i | 0.5 + 0.5i | 1 | 0.5 − 0.5i | 0.1 − 0.3i |")
    places = (0.7 + 1.1j, -1.3 + 0.4j, 2 - 1j)
    plain = lambda z: complex(cmath.phase(z), abs(z))
    a("small arrows", all(_same(_stretch(lambda z: z * z, z), 2 * z, 1e-4) and _same(_stretch(inv, z), -1 / z**2, 1e-4) and _same(_stretch(e, z), e(z), 1e-3) and _same(_stretch(cmath.log, z), 1 / z, 1e-4) and _stretch(plain, z) is None for z in places), says="$$\\ln(z + h) - \\ln z \\approx \\frac{h}{z}$$")
    a("logarithms of 2i", all(_same(e(w), 2j) for w in _logs(2j)) and [_reads(w, "0.693", s) for w, s in zip(_logs(2j, 1), ("-4.712", "1.571", "7.854"))] == [True] * 3, says="$$\\ln(2i) = 0.693 + 1.571i$$, or $$0.693 + 7.854i$$, or $$0.693 - 4.712i$$")
    ring = [cmath.rect(1 + 0.4 * math.sin(3 * t), t) for t in (2 * pi * k / 500 for k in range(501))]
    aside = [3 + z for z in ring]
    a("one round, one floor", _same(_along(ring), 2j * pi) and _same(_along(aside), 0) and _same(2 * cmath.log(-1), 2j * pi) and cmath.log(1) == 0, says="When you are back at z = 1, the logarithm is not 0. It is $$2\\pi i$$.")
    # the examples
    s = 1200 / (2 * pi)
    pix = 120 + 90j
    a("the ring", _all(((s, "191"), (ln(2.7), "0.993"), (s * ln(2.7), "190"), (abs(pix), "150"), (_deg(pix), "36.87"), (cmath.phase(pix), "0.6435"), (s * cmath.phase(pix), "123"), (s * ln(1.5), "77"), (20 * s / 110, "34.7"), (20 * s / 260, "14.7"), (20 * 185 / 110, "33.6"), (100 / s, "0.5236"), (100 * math.exp(100 / s), "169"))) and _same(e(1j * 300 / s), 1j), says="100\\,e^w = 169\\,e^{i\\,1.5708} = 169i")
    x1, b2 = sq(600), sq(0.0125 / 50 - 0.0125**2)
    first = 1 / (20 + 1j * x1) + 1j * x1 / 1000
    second = 1 / (0.0125 + 1j * b2) + 1j * 38.7298
    a("the antenna", _same(1 / first, 50) and _same(second, 50, 1e-4) and _all(((x1, "24.5"), (x1 + 10, "34.5"), (x1 / 1000, "0.0245"), (b2, "0.00968"), (b2 / 0.00025, "38.7"))) and max(inv(80 + 1j * x).real for x in range(-200, 201)) <= 0.0125, says="= 50 - 38.7i$$")
    way = [6, 2 + 5j, -4 + 4j, -5 - 2j, 1 - 5j, 5 - 1j, 3 + 5j, -3 + 4j]
    turns = [_deg(q / p) for p, q in zip(way, way[1:])]
    a("the cable", _all(tuple(zip(turns, ("68.2", "66.8", "66.8", "79.5", "67.4", "70.3", "67.8")))) and _all(((sum(turns), "486.9"), (sum(turns) / 360, "1.35"), (_deg(way[-1] / way[0]), "126.9"), (ln(5 / 6), "-0.182"), (math.radians(126.87), "2.214"), (sum(abs(q - p) for p, q in zip(way, way[1:])), "43"), (sum(turns[:3]), "201.8"), (sum(turns[3:6]), "217.2"), (_deg(way[3] / way[0]), "-158.2"), (_deg(way[6] / way[3]), "-142.8"))), says="The sum is 486.9°, and that is $$360° + 126.9°$$.")
    # the problems
    a(1, _same((2 + 1j) ** 2, 3 + 4j) and _same(inv(2 + 1j), 0.4 - 0.2j) and _same((-1j) ** 2, -1) and _same(inv(-1j), 1j) and _reads(e(-1j), "0.540", "-0.841") and _same((-1 + 1j) ** 2, -2j) and _same(inv(-1 + 1j), -0.5 - 0.5j) and _reads(e(ln(2) + 1j * pi / 3), "1.000", "1.732"), says="(a) $$3 + 4i$$ and $$0.4 - 0.2i$$. (b) −1, i and $$0.540 - 0.841i$$. (c) −2i and $$-0.5 - 0.5i$$. (d) $$1 + 1.732i$$.")
    a(2, all(_same(e(w), z) for z in (-1, 1j, -5, 1 + 1j, 1) for w in _logs(z)) and _reads(cmath.log(1j), "0.000", "1.571") and _reads(cmath.log(-5), "1.609", "3.142") and _reads(cmath.log(1 + 1j), "0.347", "0.785") and close(ln(sq(2)), ln(2) / 2), says="(a) $$i(\\pi + 2\\pi k)$$, principal $$i\\pi$$. (b) $$i(\\tfrac\\pi2 + 2\\pi k)$$, principal $$1.571i$$. (c) $$1.609 + i(\\pi + 2\\pi k)$$, principal $$1.609 + 3.142i$$. (d) $$0.347 + i(\\tfrac\\pi4 + 2\\pi k)$$, principal $$0.347 + 0.785i$$. (e) $$2\\pi k\\,i$$, principal 0.")
    grid = [(1 + (j + 0.5) / 300, pi / 3 / 300) for j in range(300)]
    area = lambda grow: sum(r * grow(r) ** 2 * t / 300 for r, t in grid) * 300
    a(3, _all(((pi / 2, "1.571"), (5 * pi, "15.708"), (pi / 8, "0.393"), (ln(2) * pi / 3, "0.726"), (pi / 3, "1.047"))) and all(rounds_to(area(g), v) for g, v in ((lambda r: 1, "1.57"), (lambda r: 2 * r, "15.71"), (lambda r: 1 / r**2, "0.39"), (lambda r: 1 / r, "0.73"))), says="(a) A slice with sizes 1 to 4 and angles 0° to 120°, a slice with sizes ½ to 1 and angles −60° to 0°, and a rectangle 0.693 by 1.047. (b) 1.571, then 15.708, 0.393 and 0.726. (c) They stay right angles.")
    a(4, _on_circle([inv(4 + 1j * y) for y in (-9, 0, 2, 4)], 1 / 8, 1 / 8) and _on_circle([inv(3 + _pol(1, t)) for t in range(0, 360, 40)], 3 / 8, 1 / 8) and not close(inv(3), 3 / 8), says="(a) The circle with the centre ⅛ and the radius ⅛. (b) The circle with the centre ⅜ and the radius ⅛. The point 3 goes to ⅓, which is not the new centre.")
    a(5, _match([e(w / 3) for w in _logs(-8, 1)], 1 + 1j * sq(3), -2, 1 - 1j * sq(3)) and _same((-8 + 0j) ** (1 / 3), 1 + 1j * sq(3)) and _reads(e(1j * cmath.log(2)), "0.769", "0.639") and _all(((math.degrees(ln(2)), "39.7"), (math.exp(-2 * pi), "0.0019"), (math.exp(2 * pi), "535"), (ln(8), "2.079"))), says="(a) $$1 + 1.732i$$, −2 and $$1 - 1.732i$$. The computer returns the first and is right. (b) $$0.769 + 0.639i$$, size 1, angle 39.7°. (c) Infinitely many, $$e^{-2\\pi k}$$ times this one.")
    rods = []
    for t in (20, -30, 5):
        p = _pol(32 * math.cos(d(t)), t)
        q = 1600 / p.conjugate()
        tip = (p + q) / 2 + 1j * p / abs(p) * sq(900 - abs(q - p) ** 2 / 4)
        rods.append(close(abs(tip), 50) and close(abs(tip - p), 30) and close(abs(tip - q), 30) and close(q.real, 50) and _on_circle([p], 16, 16))
    q1, q2 = 1600 / _pol(32 * math.cos(d(20)), -20), 1600 / _pol(32 * math.cos(d(30)), 30)
    a(6, all(rods) and _reads(q1, "50.0", "18.2") and _reads(q2, "50.0", "-28.9") and _all(((32 * math.cos(d(20)), "30.1"), (abs(q1), "53.2"), (32 * math.cos(d(30)), "27.7"), (abs(q2), "57.7"))), says="(a) The difference of two squares, $$OM^2 - t^2 = 2500 - 900$$. (b) Same angle, reciprocal size times 1600. (c) Along the upright line through 50. (d) At $$50 + 18.2i$$ and at $$50 - 28.9i$$.")
    high = lambda lat: -ln(math.tan(d(45 - lat / 2)))
    lat, lon, step = 0.0, 0.0, 1e-3
    while lat < 60:
        lon += step / math.cos(d(lat + step / 2))
        lat += step
    a(7, _all(((high(60), "1.317"), (high(89), "4.741"), (math.degrees(high(60)), "75.5"), (high(89) / 2 / pi, "0.75"), (6371 * pi / 2, "10008"), (6371 * pi / 2 * sq(2), "14153"), (6371 * pi / 3 * sq(2), "9435"))) and rounds_to(lon, "75.5"), says="(a) Parallel lines at right angles to each other, with the heights 1.317 and 4.741. (b) It crosses parallel lines at a fixed angle. (c) 75.5° east. (d) 0.75 of a turn until 89°, and infinitely often until the pole. (e) 14,153 kilometres. No, the rounds become shorter and shorter.")
    wing = lambda z: z + 1 / z
    c = -0.1 + 0.1j
    a(8, all(_same(wing(_pol(1, t)), 2 * math.cos(d(t))) and _same(wing(_pol(1.25, t)), complex(2.05 * math.cos(d(t)), 0.45 * math.sin(d(t)))) for t in range(0, 360, 25)) and all(_same(_stretch(wing, z), 1 - 1 / z**2, 1e-4) and _same(wing(z) - 2, (z - 1) ** 2 / z) for z in places) and rounds_to(abs(1 - c), "1.105") and abs(-1 - c) < abs(1 - c) and _reads(wing(c + 1j * abs(1 - c)), "-0.168", "0.380") and _reads(wing(c - 1j * abs(1 - c)), "-0.198", "-0.019"), says="(a) The line from −2 to 2, covered twice. (b) An ellipse with the half axes 2.05 and 0.45. (c) $$1 - \\tfrac{1}{z^2}$$, which is 0 at 1 and −1. (d) At the tail the map is nearly a square, it doubles the 180° to 360°, and both edges point the same way.")
    brain = lambda z: 17.3 * cmath.log((z + 0.75) / 0.75)
    a(9, _all(((_stretch(brain, 0).real, "23.1"), (_stretch(brain, 10).real, "1.61"), (_stretch(brain, 20).real, "0.83"), (0.1 * 10.75 / 0.75, "1.43"), (10.75 / 0.75, "14"), (brain(3).real, "27.8"), (brain(90).real, "83.0"))), says="(a) $$\\tfrac{17.3}{z + 0.75}$$, so 23.1, 1.61 and 0.83 mm. (b) 1.43 degrees. (c) 27.8 mm and 83.0 mm. (d) Only angles from −90° to 90° occur, so nothing crosses the cut.")
    twice = {round((2 * w).imag / pi) for w in _logs(-1, 3)}
    ones = {round((2 * w).imag / pi) for w in _logs(1, 3)}
    a(10, twice == {-10, -6, -2, 2, 6, 10, 14} and ones == {-12, -8, -4, 0, 4, 8, 12} and all(_same(e(1j * pi * k), 1) for k in twice | ones), says="(a) It gives $$\\ln(-1) = 0$$, which is false because $$e^0 = 1$$. (b) $$\\ln(z^2) = 2\\ln z$$ holds only up to a full turn. (c) $$2\\ln(-1)$$ has the values $$2\\pi i + 4\\pi k\\,i$$, and $$\\ln 1$$ has all $$2\\pi k\\,i$$. The first list is half of the second.")

    def back(path):
        """The root of z^2 - 1 followed along the path, compared with its value at the start."""
        value = begin = cmath.sqrt(path[0] ** 2 - 1)
        for z in path:
            new = cmath.sqrt(z * z - 1)
            value = new if abs(new - value) <= abs(new + value) else -new
        return value / begin

    around = lambda m, r: [m + cmath.rect(r, 2 * pi * k / 900) for k in range(901)]
    a(11, _same(back(around(1, 1)), -1) and _same(back(around(0, 2)), 1) and rounds_to(sq(3), "1.732"), says="(a) It is half the sum of the two angles. (b) $$-\\sqrt3$$ after a round about 1 alone, $$\\sqrt3$$ after a round about both. (c) From −1 to 1. It need not reach to infinity.")
    size = ln(256)
    al = 2j * pi / (size + 2j * pi)
    a(12, _all(((size, "5.545"), (abs(e(al * size)), "22.58"), (_deg(e(al * size)), "157.6"), (size**2 + 4 * pi**2, "70.23"), (4 * pi**2, "39.48"), (2 * pi * size, "34.84"))) and _reads(al, "0.562", "0.496") and _reads(al * size, "3.117", "2.751") and _same(e(al * (size + 2j * pi)), 1), says="(a) By $$\\ln 256 = 5.545$$ and by $$2\\pi i$$. (b) $$\\alpha = 0.562 + 0.496i$$. (c) To $$3.117 + 2.751i$$, so the picture repeats itself 22.58 times smaller and turned by 157.6°.")
    form = lambda A, B, C, z: A * abs(z) ** 2 + 2 * (B.conjugate() * z).real + C
    m, r = 2 - 1j, 1.5
    a(13, all(abs(form(1, -m, abs(m) ** 2 - r * r, z)) < 1e-9 and abs(form(abs(m) ** 2 - r * r, -m.conjugate(), 1, 1 / z)) < 1e-9 for z in (m + _pol(r, t) for t in range(0, 360, 50))) and _same(form(-2, 1 + 0j, 0, 0.5 + 0.5j), 0) and form(0, 1 + 0j, -2, 1 + 7j) == 0, says="(a) Circles have A = 1, B = −m, $$C = \\lvert m \\rvert^2 - r^2$$. Lines have A = 0. (b) $$C\\,\\lvert w \\rvert^2 + 2\\,\\text{Re}(Bw) + A = 0$$. (c) A circle becomes a line if it goes through 0, and a line stays a line if it goes through 0.")
    # the paper
    far = 48 * sq(2)
    a("columns", _all(((far, "67.9"), (ln(far), "4.218"), (far**0.25, "2.87"), (far**0.5, "8.24"), (far**0.75, "23.6"), (pi * far / 96**2 * 100, "2"), (96 * ln(2.4) / ln(far), "19.9"))), says="| distance in pixels | 1 | 2.87 | 8.24 | 23.6 | 67.9 |")
    a("two scales", _all(((96 / ln(far), "22.8"), (96 / 2 / pi, "15.3"), (2 * pi / ln(far), "1.49"))), says="1.49 times as wide as high")


# ----- mixed practice -----
@page(S + "mixed-practice/")
def _(a):
    pi, ln, e, sq = math.pi, math.log, cmath.exp, math.sqrt
    turn = _pol(1, 120)

    # 1 a heater and a motor on one socket
    heater, motor = 230 / 40, 230 / (24 + 32j)
    both = heater + motor
    a(1, _reads(motor, "3.45", "-4.6") and close(abs(motor), 5.75) and _reads(both, "9.2", "-4.6") and rounds_to(abs(both), "10.29") and close(230 * both.real, 2116) and close(230 * heater, 1322.5) and close(230 * motor.real, 793.5), says="**Answer:** (a) No. The currents add to $$9.2 - 4.6i$$, and that has the size 10.29 amperes. (b) 2116 watts.")

    # 2 a wheel in a film
    step = 4.5 * 360 / 24
    a(2, step == 67.5 and step - 72 == -4.5 and close(24 * -4.5 / 360, -0.3) and close(24 * 72 / 360, 4.8) and close(4.5 - 4.8, -0.3), says="**Answer:** (a) By 67.5°. It looks like −4.5°, so the wheel seems to turn backwards 0.3 times a second. (b) At 4.8, 9.6, 14.4, ... turns a second. (c) No.")

    # 3 one value and one sign
    u = -ln(5)
    a(3, close(math.cosh(u), 13 / 5) and close(math.sinh(u), -12 / 5) and close(math.tanh(u), -12 / 13) and close(math.sinh(2 * u), -12.48) and rounds_to(u, "-1.609"), says="**Answer:** $$-\\tfrac{12}{5}$$, $$-\\tfrac{12}{13}$$, $$-12.48$$ and $$u = -\\ln 5 = -1.609$$.")

    # 4 two pegs of a square
    p, q = 2 + 1j, 8 + 5j
    corners = [(p + q) / 2 + s * 1j * (q - p) / 2 for s in (1, -1)]
    a(4, _match(corners, 3 + 6j, 7 + 0j) and close(abs(corners[0] - p) ** 2, 26) and rounds_to(sq(26), "5.10") and _same(q - corners[0], -1j * (corners[0] - p)) and 1j * (q - p) == -4 + 6j, says="**Answer:** (a) At $$3 + 6i$$ and at 7, with a side of 5.10 m. (b) Three.")

    # 5 five lines
    a(5, (3 + 2j) * (3 - 2j) == 13 and abs(3 - 4j) == 5 and _same(1 / 1j, -1j) and _same(cmath.sqrt(-4) * cmath.sqrt(-9), -6) and _same(e(0.5j * pi) * e(1j * pi), e(-0.5j * pi)), says="**Answer:** Wrong are (a), which is 13, (c), which is −i, and (d), which is −6.")

    # 6 the load of a crane
    s = complex(ln(0.75) / 4, 2 * pi / 4)
    late = ln(12) / -s.real
    a(6, _reads(s, "-0.0719", "1.571") and _same(1.2 * e(4 * s), 0.9) and rounds_to(late, "34.6") and rounds_to(late / 4, "8.6") and rounds_to(1.2 * 0.75**8, "0.120") and rounds_to(1.2 * 0.75**9, "0.090"), says="**Answer:** (a) A = 1.2 m and $$s = -0.0719 + 1.571i$$ per second. (b) After 34.6 s. (c) 8.65 swings, so from the ninth on.")

    # 7 how many zeros
    five = [1, 0, 0, 0, 10, 3]
    grid = [x / 100 for x in range(-400, 401)]
    a(7, rounds_to(_rounds(five, 1), "1.000") and rounds_to(_rounds(five, 2), "5.000") and 2**5 > 10 * 2 + 3 and 10 > 1 + 3 and sum((_horner(five, x) < 0) != (_horner(five, y) < 0) for x, y in pairwise(grid)) == 1 and rounds_to(_horner(five, -0.3), "-0.002") and rounds_to(10**0.25, "1.78"), says="**Answer:** (a) One. (b) On this circle $$z^5$$ is larger than the rest, 32 against at most 23, so all five lie inside. (c) One.")

    # 8 one tone times another
    tones = sorted(abs(f + t) for f in (220, 440, 660) for t in (150, -150))
    wave = lambda f, t: math.cos(2 * pi * f * t)
    a(8, tones == [70, 290, 370, 510, 590, 810] and all(close(sum(wave(f, t) for f in (220, 440, 660)) * wave(150, t), sum(wave(f, t) for f in tones) / 2) for t in (0.0, 0.00137, 0.0211)) and math.gcd(*tones) == 10 and math.gcd(220, 440, 660) == 220, says="**Answer:** (a) 70, 370, 290, 590, 510 and 810 Hz. (b) No. (c) Before yes, with 220 Hz. After it no.")

    # 9 two masts
    far = 6 + 8j
    centre, radius = complex(-2, -8 / 3), 20 / 3
    ring = [centre + _pol(radius, t) for t in range(0, 360, 15)]
    a(9, 6 * 4 + 8 * 3 == 48 and abs(4 + 3j) < abs(4 + 3j - far) and close(abs(25 / 3), abs(25 / 3 - far)) and rounds_to(25 / 3, "8.33") and all(close(2 * abs(z), abs(z - far)) for z in ring) and rounds_to(centre.imag, "-2.67") and rounds_to(radius, "6.67") and _same(far / 3, centre + radius * (0.6 + 0.8j)), says="**Answer:** (a) All places with $$6x + 8y \\leq 50$$, a half-plane. Yes. (b) After 8.33 km. (c) A disc around $$-2 - 2.67i$$ with the radius 6.67 km.")

    # 10 three cube roots
    found = _nth(-2 + 2j, 3)
    a(10, all(_same(z**3, -2 + 2j) for z in found) and _match(found, 1 + 1j, _pol(sq(2), 165), _pol(sq(2), 285)) and _reads(_pol(sq(2), 165), "-1.366", "0.366") and _reads(_pol(sq(2), 285), "0.366", "-1.366"), says="**Answer:** $$1 + i$$, $$-1.366 + 0.366i$$ and $$0.366 - 1.366i$$. The computer returns $$1 + i$$.")

    # 11 a broom that stands and a broom that hangs
    fall, h = lambda start: math.acosh(30 / start) / 3, 1e-4
    push = lambda g, t: (g(t + h) - 2 * g(t) + g(t - h)) / h**2
    stand, hang = (lambda t: math.cosh(3 * t)), (lambda t: math.cos(3 * t))
    a(11, all(abs(push(stand, t) / stand(t) - 9) < 1e-4 and abs(push(hang, t) / hang(t) + 9) < 1e-4 for t in (0.1, 0.4, 1.0)) and rounds_to(fall(1), "1.36") and rounds_to(fall(0.1), "2.13") and rounds_to(ln(10) / 3, "0.77") and rounds_to(fall(0.1) - fall(1), "0.77") and rounds_to(2 * pi / 3, "2.1") and rounds_to(ln(30 + sq(899)), "4.094") and rounds_to(ln(600), "6.397"), says="**Answer:** (a) After 1.36 s. (b) 0.77 s. (c) It swings as $$\\cos 3t$$ with a period of 2.1 s. The two are one function, with the rates ±3 and ±3i.")

    # 12 no real zero, but two real factors
    a(12, _times_poly([1, 2, 4], [1, -2, 4]) == [1, 0, 4, 0, 16] and _complete([1, 0, 4, 0, 16], -1 + 1j * sq(3), -1 - 1j * sq(3), 1 + 1j * sq(3), 1 - 1j * sq(3)), says="**Answer:** No real zero does not mean no real factors. $$(x^2 + 2x + 4)(x^2 - 2x + 4)$$.")

    # 13 an old radio
    coil = 2 * pi * 1e6 * 1e-4
    gap = coil * (1.009 - 1 / 1.009)
    a(13, rounds_to(coil, "628.3") and close(1 / (2 * pi * 1e6 * coil) * 1e10, 2.533, 5e-4) and _all(((1.009 * coil, "634.0"), (coil / 1.009, "622.7"), (gap, "11.3"), (abs(10 + 1j * gap), "15.1"), (10 / abs(10 + 1j * gap), "0.66"), (abs(2 + 1j * gap), "11.4"), (2 / abs(2 + 1j * gap), "0.175"), (2 * coil * 0.009, "11.3"))), says="**Answer:** (a) Where the coil and the capacitor have the same ohms. $$C = 2.533 \\cdot 10^{-10}$$ farad. (b) 0.66 times as strong. (c) The resistance must be smaller.")

    # 14 an area from corners
    plot = [10 + 5j, 60 + 15j, 50 + 55j, 5 + 40j]
    parts = [(z.conjugate() * w).imag for z, w in zip(plot, plot[1:] + plot[:1])]
    a(14, parts == [-150, 2550, 1725, -375] and sum(parts) / 2 == 1875 and close((_pol(3, 20).conjugate() * _pol(5, 65)).imag / 2, 7.5 * math.sin(pi / 4)), says="**Answer:** (a) $$\\tfrac12rs\\sin(\\beta - \\alpha)$$. (b) 1875 square metres.")

    # 15 two swings of a footbridge
    bridge = _times_poly([1, 0.2, 4.01], [1, 0.6, 25.09])
    a(15, _complete(bridge, -0.1 + 2j, -0.1 - 2j, -0.3 + 5j, -0.3 - 5j) and all(rounds_to(x, y) for x, y in zip(bridge[1:], ("0.8", "29.22", "7.424", "100.61"))), says="**Answer:** (a) $$-0.1 \\pm 2i$$ and $$-0.3 \\pm 5i$$. (b) $$s^4 + 0.8s^3 + 29.22s^2 + 7.424s + 100.61$$. (c) A negative second coefficient means a zero with a positive real part, so a growing swing.")

    # 16 a needle at half the angle
    needle = lambda t: _deg(cmath.sqrt(_pol(1, t)))
    a(16, close(needle(170), 85) and close(needle(190), -85) and _same(_pol(1, 95) ** 2, _pol(1, 190)) and _same(_pol(1, 95), -_pol(1, -85)), says="**Answer:** (a) 85° and −85°. Right are 85° and 95°. (b) The principal value jumps to the other root at the cut. (c) It must follow the needle from step to step. It needs the history.")

    # 17 two loudspeakers
    a(17, all(close(abs(3 + _pol(5, t)), 7) and close(abs(3 - _pol(5, t)) ** 2, 19) for t in (60, -60)) and rounds_to(sq(19), "4.36"), says="**Answer:** (a) 4.36. (b) 60°. (c) It cannot be decided.")

    # 18 the fourth power of a cosine
    lamp = [math.cos(2 * pi * k / 36000) ** 4 for k in range(36000)]
    a(18, all(close(math.cos(t) ** 4, 3 / 8 + math.cos(2 * t) / 2 + math.cos(4 * t) / 8) for t in (0, 0.4, 1.1, 2.5)) and close(sum(lamp) / len(lamp), 0.375) and rounds_to(0.5**0.25, "0.8409") and rounds_to(math.degrees(math.acos(0.5**0.25)), "32.8") and rounds_to(sum(x > 0.5 for x in lamp) / len(lamp), "0.364"), says="**Answer:** (a) $$\\tfrac38 + \\tfrac12\\cos 2\\theta + \\tfrac18\\cos 4\\theta$$. (b) 0.375. (c) 36% of the time. (d) A power must be taken before the average, not after it.")

    # 19 a table on a floor that shakes
    answer = _pol(5, 100) / _pol(2, 30)
    a(19, _same(answer, _pol(2.5, 70)) and _reads(answer * (3 - 4j), "11.96", "3.63") and close(abs(answer * (3 - 4j)), 12.5) and rounds_to(_deg(3 - 4j), "-53.13") and rounds_to(_deg(answer * (3 - 4j)), "16.87"), says="**Answer:** (a) $$2.5\\,e^{i\\,70°}$$. (b) As $$11.96 + 3.63i$$, with the size 12.5. (c) It cannot be decided, because H is known only for 10 swings a second.")

    # 20 an uncertain coil
    flow = lambda z: 230 / z
    off = [abs(flow(3 + 4j + _pol(0.1, t)) - flow(3 + 4j)) for t in range(0, 360, 10)]
    along, across = (abs(abs(flow((3 + 4j) * (1 + 0.02 * k))) - 46) for k in (1, 1j))
    a(20, _reads(flow(3 + 4j), "27.6", "-36.8") and close(abs(flow(3 + 4j)), 46) and rounds_to(230 * 0.1 / 25, "0.92") and max(off) < 0.95 and min(off) > 0.89 and rounds_to(46 / 1.02, "45.1") and along > 50 * across, says="**Answer:** (a) $$27.6 - 36.8i$$ amperes. (b) By about 0.92 amperes. (c) An error in the direction of $$3 + 4i$$.")

    # 21 three wires
    back = lambda x, y, z: abs(x + y * turn + z * turn**2)
    sizes = [2.5 * k for k in range(5)]
    a(21, back(10, 10, 10) < 1e-9 and rounds_to(back(10, 8, 6), "3.46") and _reads(4 + 2 * turn, "3.000", "1.732") and close(back(10, 10, 0), 10) and all(back(x, y, z) <= max(x, y, z) + 1e-9 for x in sizes for y in sizes for z in sizes), says="**Answer:** (a) 0. (b) 3.46 A. (c) 10 A. (d) No.")

    # 22 a cubic through complex numbers
    u = _pol(sq(2), 15)
    a(22, _same(u**3, 2 + 2j) and _same(2 / u, u.conjugate()) and rounds_to((u + 2 / u).real, "2.732") and _match([_pol(sq(2), t) + 2 / _pol(sq(2), t) for t in (15, 135, 255)], 1 + sq(3), -2, 1 - sq(3)) and _times_poly([1, 2], [1, -2, -2]) == [1, 0, -6, -4], says="**Answer:** (a) No, there is a solution between 0 and 3. (b) $$u = \\sqrt2\\,e^{i\\,15°}$$ and x = 2.732. (c) −2, $$1 + \\sqrt3$$ and $$1 - \\sqrt3$$.")

    # 23 a square of zeros
    a(23, _complete([1, -8, 24, -32, -65], 5, -1, 2 + 3j, 2 - 3j) and all(len({round(abs(z), 9) for z in _nth(c, 4)}) == 1 and _same(_nth(c, 4)[1] / _nth(c, 4)[0], 1j) for c in (-7, 5, 3 - 4j)), says="**Answer:** (a) −1 and $$2 \\pm 3i$$, with $$z^4 - 8z^3 + 24z^2 - 32z - 65$$. (b) Yes, for every c except 0.")

    # 24 Mars seen from the Earth
    seen = lambda t: 1.524 * e(2j * pi * t / 1.881) - e(2j * pi * t)
    lap = 1 / (1 - 1 / 1.881)
    away = [abs(seen(lap * k / 5000)) for k in range(5001)]
    speed = (seen(1e-6) - seen(-1e-6)) / 2e-6
    a(24, rounds_to(lap, "2.135") and rounds_to(0.135 * 365.25 / 7, "7") and rounds_to(min(away), "0.524") and rounds_to(max(away), "2.524") and rounds_to(1.524 * 2 * pi / 1.881, "5.09") and rounds_to(speed.imag, "-1.19") and abs(speed.real) < 1e-6 and rounds_to(_deg(seen(-0.05)), "5.8") and rounds_to(_deg(seen(0.05)), "-5.8"), says="**Answer:** (a) $$1.524\\,e^{2\\pi i\\,t/1.881} - e^{2\\pi i\\,t}$$. (b) After 2.135 years. (c) 0.524 and 2.524 units. (d) The speed at t = 0 is $$-1.19i$$, clockwise, against the direction of both orbits.")


# ----- paper lab -----
def _shunted(k):
    """Steinmetz's load with a condenser of k ohms: D, E, E', C, C1, C0."""
    leads, consumer, condenser = 1 - 10j, 2 - 10j, k * 1j
    d = leads * consumer + leads * condenser + consumer * condenser
    c, c1 = 100 * condenser / d, 100 * consumer / d
    return d, c * consumer, (c + c1) * leads, c, c1, c + c1


def _clocks(k, size=128):
    """The turns of all pairs of a list with this many numbers, at the distance k."""
    return [cmath.exp(1j * k * 10000 ** (-2 * p / size)) for p in range(size // 2)]


def _height(k, size):
    """The mean size of the partial sums of the turns: Figure 2 of the RoFormer paper."""
    total, sizes = 0, []
    for t in _clocks(k, size):
        total += t
        sizes.append(abs(total))
    return sum(sizes) / len(sizes)


@page(S + "paper-lab/")
def _(a):
    pi, ln, e, sq = math.pi, math.log, cmath.exp, math.sqrt
    third = _pol(1, 120)

    # 1 a wave as a circle
    mark = lambda t: 10 * math.cos(math.radians(t - 50)) * _pol(1, t)
    a(1, all(close(abs(mark(t) - _pol(5, 50)), 5) and _same(mark(t), _pol(5, 50) + _pol(5, 2 * t - 50)) and _same(mark(t), mark(t + 180)) for t in range(0, 360, 35)) and rounds_to(10 * math.cos(math.radians(30)), "8.66") and close(10 * math.cos(math.radians(120)), -5) and _same(mark(50), _pol(10, 50)), says="**Answer:** (a) A circle through O with the centre $$\\tfrac{C}{2}\\,e^{i\\tilde\\omega}$$ and the radius $$\\tfrac{C}{2}$$. (b) 8.66 and −5. (c) Twice. The negative values lie on the same circle, so there is only one. (d) B. It must be A O C.")

    # 2 waiting a quarter period
    w = 3 + 4j
    late = _pol(abs(w), _deg(w) + 90)
    a(2, _same(late, complex(-w.imag, w.real)) and _same(late, 1j * w) and _same(e(-0.5j * pi), -1j) and _same(((2 - 5j) * w / (1 + 3j)).conjugate(), (2 + 5j) * w.conjugate() / (1 - 3j)), says="**Answer:** (a) The angle grows by 90°, and that gives −b and a. (b) Twice a quarter period is half a period, so $$j^2 = -1$$ is forced. (c) Both. His angle is the time of the peak, and it grows when the wave comes later. (d) All results become mirror images, and all sizes stay. (e) $$r + i\\,s$$. Change the sign of every i.")

    # 3 the general solution
    ds = {k: _shunted(k)[0] for k in (20, 10, 5)}
    a(3, ds == {20: 302 + 30j, 10: 102, 5: 2 - 15j} and all(_same(_shunted(k)[1] + _shunted(k)[2], 100) and _same(_shunted(k)[1], _shunted(k)[4] * 1j * k) for k in ds), says="**Answer:** (a) $$E_0 = E\\left(1 + \\tfrac{Z_0}{Z} + \\tfrac{Z_0}{Z_1}\\right)$$. (b) Multiply above and below by $$ZZ_1$$. (c) $$302 + 30i$$, 102 and $$2 - 15i$$.")

    # 4 the first column
    d, E, Ep, C, C1, C0 = _shunted(20)
    a(4, _all(((abs(d), "303.5"), (abs(C), "6.59"), (abs(C1), "3.36"), (abs(C0), "3.36"), (abs(E), "67.2"), (abs(Ep), "33.8"), (100 * (68 / abs(E) - 1), "1.2"), (100 * (35.1 / abs(Ep) - 1), "3.9"))) and _reads(E, "66.9", "6.6") and _reads(Ep, "33.1", "-6.6"), says="**Answer:** (a) 6.59, 3.36 and 3.36 amperes. (b) 67.2 and 33.8 volts. (c) At E′, by 3.9%. (d) No. The arrows add to 100, the lengths do not.")

    # 5 the second column
    d, E, Ep, C, C1, C0 = _shunted(10)
    bare = abs(100 / (3 - 20j))
    a(5, _reads(C, "0", "9.80") and _reads(C1, "1.96", "-9.80") and _reads(C0, "1.96", "0") and _reads(E, "98.0", "19.6") and rounds_to(abs(E), "99.98") and rounds_to(abs(Ep), "19.7") and rounds_to(bare, "4.94") and rounds_to(100 * (abs(C0) / bare) ** 2, "16") and rounds_to(abs(C0) ** 2, "3.8") and rounds_to(2 * abs(C) ** 2, "192.2") and rounds_to(100 * C0.real, "196"), says="**Answer:** (a) $$9.80i$$, $$1.96 - 9.80i$$ and 1.96 amperes. (b) The two are nearly opposite arrows, and the current runs to and fro between them. (c) The voltage of the leads is almost at a right angle to the voltage of the consumer. (d) The consumer gets 9.8 amperes in place of 4.94, and the leads carry 1.96 in place of 4.94.")

    # 6 the third column and its two slips
    d, E, Ep, C, C1, C0 = _shunted(5)
    his = 33.0 * (0.99 + 0.13j)
    a(6, _reads(C, "-32.8", "4.4") and _reads(C1, "67.2", "4.4") and _reads(C0, "34.5", "8.7") and _reads(E, "-21.8", "336.2") and _reads(Ep, "121.8", "-336.2") and [round(abs(z), 1) for z in (C, C1, C0)] == [33.0, 67.4, 35.6] and rounds_to(abs(E), "337") and rounds_to(abs(Ep), "358"), says="**Answer:** (a) The second and the third. (b) About 100. The check is passed because E′ was made from E. (c) $$-32.8 + 4.4i$$, $$67.2 + 4.4i$$, $$34.5 + 8.7i$$, $$-21.8 + 336.2i$$ and $$121.8 - 336.2i$$, with the sizes 33.0, 67.4, 35.6, 337 and 358. (d) The minus sign of C was lost, and E and E′ were computed from it. (e) From the wrong 96.3 and the printed C with a minus in front of both parts.")
    a("6, the slips", abs(337 * (0.32 - 0.95j) + 318 * (-0.03 + 1j) - 100) < 3 and close(5 * 96.3, 481.5) and rounds_to(abs(1 - 10j) * 63.6, "639") and rounds_to(337 / 5, "67.4") and _reads(his / abs(his) * (2 - 10j) / abs(2 - 10j), "0.32", "-0.95") and _reads(100 - 337 * (0.32 - 0.95j), "-7.8", "320") and _reads(-his + 96.3 * (1 + 0.06j), "63.6", "1.5") and rounds_to(abs(C0) ** 2 + 2 * abs(C) ** 2, "3450") and rounds_to(100 * C0.real, "3450"), says="= 63.6 + 1.5i$$")

    # 7 his conclusions, and the line on which D runs
    way = 20 + 3j
    near = 2050 / 409
    volts = lambda k: 100 * abs(2 - 10j) * k / abs(-98 - 30j + k * way)
    best = 10504 / 2050
    a(7, _same((-98 - 30j) * way.conjugate(), -2050 - 306j) and rounds_to(near, "5.01") and rounds_to(abs(-98 - 30j + near * way), "15.1") and all(abs(-98 - 30j + k * way) >= abs(-98 - 30j + near * way) for k in (4.9, 5, 5.1)) and rounds_to(best, "5.12") and rounds_to(volts(best), "342") and all(volts(k) <= volts(best) for k in (5, 5.1, 5.15, 5.3)) and rounds_to(abs(C0) / (100 / 3), "1.07") and rounds_to(100 / abs(1 - 10j) / abs(C0), "0.28"), says="**Answer:** (a) No, 7% larger. (b) No, to 28%. (c) Yes. (d) 15.1 at k = 5.01. (e) 342 volts at k = 5.12.")

    # 8 the most that the line delivers
    power = lambda r: 1e4 * r / ((1 + r) ** 2 + 100)
    r = sq(101)
    a(8, all(close(1e4 / power(x), x + 101 / x + 2) for x in (3, 8, 40)) and rounds_to(r, "10.05") and rounds_to(power(r), "452.5") and rounds_to(100 * r / (1 + r), "91") and rounds_to(power(8), "442") and rounds_to(power(13), "439") and max(power(x / 10) for x in range(10, 400)) <= power(r), says="**Answer:** (a) and (b) as shown. (c) $$r = \\sqrt{101} = 10.05$$ ohms. (d) 452.5 watts, and 91% reach the lamps.")

    # 9 with a condenser
    pair = 1 / (1 / 101 + 1 / 10.1j)
    lamps = lambda x, k: abs(100 / (1 - 10j + 1 / (1 / x + 1 / (1j * k))) / (1 / x + 1 / (1j * k))) ** 2 / x
    a(9, _same(pair, 1 + 10j) and close(100 / abs(1 - 10j + pair), 50) and rounds_to(50 * abs(pair), "502") and close(lamps(101, 10.1), 2500) and all(lamps(x, k) <= 2500.0001 for x in (5, 50, 101, 200) for k in (5, 10, 10.1, 20)), says="**Answer:** (a) $$1 + 10i$$ ohms. (b) 50 amperes and 2500 watts. (c) The leads burn $$C^2$$, and $$100C - C^2$$ is at most 2500. (d) 502 volts, so not without changes. (e) That half of the power is lost, that r is fixed and that the voltage rises five times.")

    # 10 three wires
    a(10, close(abs(1 - third), sq(3)) and close(_deg(1 - third), -30) and rounds_to(100 / sq(3), "57.7") and rounds_to(100 / abs(1.22 - 0.1j), "81.7") and rounds_to(100 / abs(0.32 - 0.1j), "298"), says="**Answer:** (a) $$\\sqrt3$$ times as large, turned by −30°, so E = 57.7 volts. (b) With 1 ohm.")

    # 11 the table of four cases, and its regularity
    rows = []
    for line, load in ((0.1, 1), (0.1, -1j), (-0.1j, -1j), (-0.1j, 1)):
        u = 0.01 - 0.05j + line
        w = u / (load + 2 * u)
        v2, v3 = abs(third + w), abs(third**2 + w)
        rows.append((100 / abs(load + 2 * u), 100 * v2, 100 * v3, w.imag, _deg(u) - _deg(load), close(v3**2 - v2**2, -2 * sq(3) * w.imag)))
    printed = ((81.6, 92.6, 98.7), (89.0, 104.9, 89.3), None, (94.0, 86.1, 109.6))
    a(11, all(row[5] for row in rows) and all(abs(x - y) < 0.2 for row, want in zip(rows, printed) if want for x, y in zip(row, want)) and [round(x, 1) for x in rows[2][:3]] == [76.9, 95.3, 94.2] and [row[2] > row[1] for row in rows] == [True, False, False, True] and [row[4] < 0 for row in rows] == [True, False, False, True] and rounds_to(2 * sq(3) * -rows[3][3], "0.4597"), says="**Answer:** (a) Case 3: a load of 1 ohm cannot have 78.4 volts with 72.0 amperes. (b) 76.9 amperes. (c) Because $$uC = 100w$$. (d) As shown. (e) If the line is more inductive than the load, the third is higher. If the load is more inductive, the second. At equal angles they are equal.")

    # 12 the long line
    v2 = (2e-5 - 20e-5j) * (1 - 4j)
    v = cmath.sqrt(v2)
    lap = 2 * pi / -v.imag
    a(12, _reads(v2 * 1e5, "-78", "-28") and _reads(v * 1e3, "4.94", "-28.36") and rounds_to(abs(v2) * 1e3, "0.829") and rounds_to(lap, "221.5") and rounds_to(lap / 2, "110.8") and rounds_to(math.exp(-v.real * lap), "0.335") and abs(25 + 60j) == 65 and rounds_to(25 / 65, "0.385") and 6450 + 3530 == 9980, says="**Answer:** (a) $$v^2 = (-78 - 28i) \\cdot 10^{-5}$$, so $$\\alpha = 4.94 \\cdot 10^{-3}$$ and $$\\beta = 28.36 \\cdot 10^{-3}$$. (b) α shrinks, β turns, and a full turn takes 221.5. (c) 33.5%. (d) 110.8. (e) All of it fits, the voltage to 0.2%.")

    # 13 products that are zero
    def quat(p, q):
        (a1, b1, c1, d1), (a2, b2, c2, d2) = p, q
        return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2, a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)

    a(13, quat((1, 1, 0, 0), (1, 0, 1, 0)) == (1, 1, 1, 1) and quat((1, 0, 1, 0), (1, 1, 0, 0)) == (1, 1, 1, -1) and quat((0, 1, 0, 0), (0, 0, 1, 0)) == (0, 0, 0, 1) and sum(x * x for x in quat((1, 2, 3, 4), (5, 6, 7, 8))) == 30 * 174, says="**Answer:** (a) The sizes multiply. (b) To conclude z = 2 or z = 3 from $$(z - 2)(z - 3) = 0$$. (c) $$1 + h$$ and $$1 - h$$. (d) No. The quaternions are a counterexample. (e) $$1 + i + j + k$$ and $$1 + i + j - k$$. Add that the order of the factors must not matter.")

    # 14 a dot product that knows only the distance
    q, k = 3 + 1j, 1 + 2j
    dot = lambda m, n: (q * e(0.5j * m) * (k * e(0.5j * n)).conjugate()).real
    a(14, q * k.conjugate() == 5 - 5j and rounds_to(dot(3, 1), "6.91") and rounds_to(dot(10, 8), "6.91") and rounds_to(dot(1, 3), "-1.51") and _reads(q * e(1.5j), "-0.785", "3.063") and _reads(k * e(0.5j), "-0.081", "2.235"), says="**Answer:** (a) Multiply out. It is the formula of the mean power. (b) 6.91, 6.91 and −1.51. (c) $$e^{im\\theta}\\,\\overline{e^{in\\theta}} = e^{i(m-n)\\theta}$$. (d) Only $$p_m\\overline{p_n}$$. The two middle terms depend on m or on n alone.")

    # 15 the solutions with a growth
    grown = lambda m, n, g: (q * e((g + 0.5j) * m) * (k * e((-g + 0.5j) * n)).conjugate()).real
    a(15, close(grown(3, 1, 0.3), grown(10, 8, 0.3)) and close(grown(3, 1, 0.3), dot(3, 1) * math.exp(0.6)) and rounds_to(math.exp(10), "22026"), says="**Answer:** (a) They are equal. (b) The step is $$\\Theta_g(1) + \\theta_q - \\theta_k$$, without m. (c) The product is $$\\lvert q \\rvert\\lvert k \\rvert\\,e^{-a(n - m)}$$. (d) $$e^{(a + i\\theta)m}$$ and $$e^{(-a + i\\theta)n}$$. It grows or fades by the factor $$e^{a(m - n)}$$. (e) At 1000 the factor is 22,026, and the numbers become too large and too small. (f) $$x_n$$ must be $$x_m$$.")

    # 16 four numbers at the position 3
    x, y = (1 + 2j) * e(3j), (3 + 4j) * e(0.03j)
    a(16, _reads(x, "-1.272", "-1.839") and _reads(y, "2.879", "4.088") and close(abs(x) ** 2 + abs(y) ** 2, 30) and 768**2 == 589824 and 768**2 / (2 * 768) == 384 and rounds_to(10000 ** (-2 / 128), "0.866") and rounds_to(100 * (1 - 10000 ** (-2 / 128)), "13.4"), says="**Answer:** (a) (−1.272, −1.839, 2.879, 4.088). (b) The length of the list, $$\\sqrt{30}$$. (c) 589,824 and 1536. (d) 0.866 radians per position. It does not break, but the two versions do not fit together.")

    # 17 Abel's rearrangement
    h, t = (2, 1 + 1j, -1), (1, 1j, -1)
    s1, s2, s3 = t[0], t[0] + t[1], sum(t)
    drops = [abs(h[1] - h[0]), abs(h[2] - h[1]), abs(h[2])]
    a(17, sum(x * y for x, y in zip(h, t)) == 2 + 1j == s1 * (h[0] - h[1]) + s2 * (h[1] - h[2]) + s3 * h[2] and rounds_to(max(drops) * (abs(s1) + abs(s2) + abs(s3)), "7.63") and rounds_to(sq(5), "2.24") and rounds_to(_height(250, 128), "6.5") and 64 * 6.5 == 416 and rounds_to(3 + sq(2), "4.41"), says="**Answer:** (a) Use $$t_p = S_{p+1} - S_p$$. (b) Both sides are $$2 + i$$. (c) The triangle inequality, and replacing each factor by the largest. 7.63 against 2.24. (d) At most 416. But 64 is the limit anyway.")

    # 18 the figure and the claim
    at = (8, 51, 100, 183, 250)
    for size, row in ((64, "9.9 5.9 7.5 6.6 3.7"), (128, "19.8 13.2 10.2 10.7 6.5"), (256, "39.5 22.6 18.6 17.7 12.8"), (768, "118.3 67.1 52.8 42.0 37.3")):
        a(f"18, d = {size}", all(rounds_to(_height(k, size), x) for k, x in zip(at, row.split())), says=f"| d = {size} | " + " | ".join(row.split()) + " |")
    same = lambda k: sum(_clocks(k)).real / 64
    a("18, equal tokens", all(rounds_to(same(k), x) for k, x in zip((0, 5, 10, 50, 100, 183, 250, 1000), "1 0.74 0.67 0.55 0.48 0.43 0.31 0.16".split())), says="| Share | 1 | 0.74 | 0.67 | 0.55 | 0.48 | 0.43 | 0.31 | 0.16 |")
    key = _clocks(100)
    other = lambda k: sum((x.conjugate() * t for x, t in zip(key, _clocks(k))), 0j).real / 64
    a(18, close(_height(0, 128), 32.5) and close(_height(0, 256), 64.5) and rounds_to(1 - ln(250) / ln(10000), "0.40") and close(1 - ln(1000) / ln(10000), 0.25) and close(other(100), 1) and rounds_to(other(0), "0.48") and other(90) > other(50) > other(0), says="**Answer:** (a) d = 128, with the height 32.5 at 0. (b) No, it has humps. (c) 40% and 25%. They hold the dot product up. (d) 64, the largest possible, and 0.48 of that. (e) No. Only an upper limit is proved. For equal tokens with pairs of one size the product falls slowly, for others it may swing or rise.")

    # 19 the tables of the second paper
    bert, ro = (88.9, 93.5, 90.5, 85.8, 71.2, 84.6, 83.4), (89.5, 90.7, 88.0, 87.0, 86.4, 80.2, 79.8)
    a(19, [round(y - x, 1) for x, y in zip(bert, ro)] == [0.6, -2.8, -2.5, 1.2, 15.2, -4.4, -3.6] and close(69.79 - 68.29, 1.5) and close(69.79 - 68.10, 1.69) and close(66.07 - 64.07, 2) and rounds_to(8964 / 5, "1793") and rounds_to(0.0019 * 1793, "3.4"), says="**Answer:** (a) In three of six, so \"consistently\" does not fit. (b) Between RoFormer-1024 and RoFormer-512. Against WoBERT it is 1.69. (c) WoBERT with 1024. (d) About 3.")

    # 20 one step after the other
    s = cmath.log(-0.6 + 0.3j)
    a(20, all(_same(e(s * m), (-0.6 + 0.3j) ** m) and _same(e((s + 2j * pi) * m), e(s * m)) for m in range(1, 8)) and close(abs(e((0.2 + 3j) * 4)), math.exp(0.8)) and _reads(-v.conjugate() * 1e3, "-4.94", "-28.36") and _same(e(-v), e(complex(-v.real, -v.imag))) and rounds_to(-v.imag, "0.02836"), says="**Answer:** (a) $$f(m) = f(1)^m = e^{sm}$$ with $$s = \\ln f(1)$$, unique up to multiples of $$2\\pi i$$. (b) If the real part of s is 0. (c) $$-0.00494 + 0.02836i$$ and $$i\\theta$$. (d) A number times the mirror image of another one. The common turn cancels.")
