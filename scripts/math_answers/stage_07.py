"""Answer checks of Stage 7, Complex numbers."""

from __future__ import annotations

import cmath
import math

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
