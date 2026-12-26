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
    a(7, _all(((w, "0.04363"), (rad, "114.6"), (hit, "156.9"), (hit / 2.5, "62.8"), (1 - 220 / 114.6, "-0.920"))) and _reads(spot, "-134.5", "112.9") and _reads(114.6 * (-1.1736 + 0.9848j), "-134.5", "112.9") and rounds_to(abs(rad * (cmath.exp(1j * w) - 1)), "5.0"), says="(a) 114.6 m, centre 114.6 m to the west; (b) z = 114.6 (e^(0.04363 i t) − 1); (c) −134.5 + 112.9i; (d) yes, after 62.8 s")
    t = math.tan(math.radians(22.6))
    a(8, _all(((t, "0.4163"), (math.log(5) / t, "3.866"), (math.log(5) / t / 2 / pi, "0.615"), (math.sin(math.radians(22.6)), "0.3843"), (160 / 0.3843, "416"), (math.log(5) / 4.7124, "0.3415"), (1 / t, "2.40"))) and rounds_to(math.degrees(math.atan(0.3415)), "18.9"), says="(a) −0.4163 + i; (b) 0.615 turns; (c) 416 km; (d) 18.9°")
    slow = [(-2.664 + 2 * pi * k) / (2 * pi * 3.2e-6) / 1000 for k in (-1, 0, 1, 2)]
    a(9, _all(zip(slow, ("-445", "-132", "180", "493"))) and _all(((0.95 / 5.027e-3, "189"), (0.05 / 5.027e-3, "10"), (0.05 / 20.11e-3, "2.5"), (1000 / 3.2, "312.5"), (2 * pi * 0.18 * 4, "4.524"), (2 * pi * 0.18 * 0.8, "0.905"))) and [f for f in slow if 179 < f < 199] == slow[2:3], says="(a) 189 kHz ± 10 kHz; (b) −445, −132, 180, 493 kHz, each ± 2.5 kHz; (c) 180 kHz; (d) e^(−4.524i)")
    a(10, _all(((math.hypot(30, 400), "401.1"), (401.1 * 0.05, "20.06"), (4 * math.exp(-20.06), "0.000000008"), (abs(4 * cmath.exp((-30 + 400j) * 0.05)), "0.893"), (20 / 2 / pi, "3.2"), (4 / math.e, "1.47"), (4 / math.e**2, "0.54"))), says="He took the size of the exponent. The size is set by the real part alone: 0.893 mm.")
    fair = (1 + 0.05j) / (1 - 0.05j)
    a(11, close(abs(fair), 1) and close(cmath.phase(fair), 2 * math.atan(0.05)) and _all(((1.01**31.5, "1.368"), (63 * math.atan(0.1), "6.2791"), (6.3 - 63 * math.atan(0.1), "0.0209"), (126 * math.atan(0.05), "6.2948"), (6.3 - 126 * math.atan(0.05), "0.0052"), (math.degrees(0.0209), "1.2"), (math.degrees(0.0052), "0.3"), (50 * 1.368, "68"))), says="(a) z_new = z (1 + iε/2)/(1 − iε/2); (b) numerator and denominator are conjugates; (c) 2 arctan(ε/2); (d) plain: factor 1.368 and 1.2° behind; fair: factor 1 and 0.3° behind")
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
    a(7, all(G(p, q) ** 4 == G(-4) for p in (1, -1) for q in (1, -1)) and _all(((_deg(-0.95 + 3.80j), "104.04"), (_deg(-0.95 + 3.80j) / 4, "26.0"), (_deg(0.49 + 1.30j), "69.3"), (_deg(0.49 + 1.30j) - 45, "24.3"))) and got**2 == G("-1.4499", "1.274") and _reads((0.49 + 1.30j) ** 4, "0.48", "-3.69"), says="(a) −4 for all; (b) −4 e^(4iφ); (c) 26.0°, 116.0°, 206.0° or 296.0°; (d) 26.0°")
    sets = ((0, 6), (0, 4, 8), (0, 3, 6, 9), (0, 4, 8, 1, 7), (2, 3, 5, 6, 9, 10, 11), range(0, 12, 2), (1, 2, 4, 5, 7, 8, 10, 11), (1, 2, 3, 5, 6, 7, 9, 10, 11), (1, 2, 3, 4, 5, 7, 8, 9, 10, 11), range(12))
    a(8, all(_slots(12, *s) < 1e-12 and len(set(s)) == len(s) for s in sets) and [len(s) for s in sets] == [2, 3, 4, 5, 7, 6, 8, 9, 10, 12] and close(_slots(12, *range(1, 12)), 1), says="(a) the sum of the ω^k is 0; (b) for example 0, 6; 0, 4, 8; 0, 3, 6, 9; (c) 0, 4, 8, 1, 7; (d) 2, 3, 5, 6, 9, 10, 11; (e) 1 and 11")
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
