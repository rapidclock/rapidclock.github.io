"""Answer checks of Stage 12, Linear algebra."""

from __future__ import annotations

import itertools
import math

from . import F, close, page, rounds_to

S = "/math/linear-algebra/"


def _all(pairs):
    """True when every (value, shown) pair rounds as shown."""
    return all(rounds_to(value, shown) for value, shown in pairs)


def _mix(amounts, vectors):
    """The linear combination: so many of each vector, added up part by part."""
    return tuple(sum(c * v[i] for c, v in zip(amounts, vectors)) for i in range(len(vectors[0])))


def _dot(u, v):
    """The dot product of two lists."""
    return sum(p * q for p, q in zip(u, v))


def _cross(u, v):
    """The cross product of two vectors in space."""
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def _near(u, v, eps=1e-9):
    """Two lists that agree in every place."""
    return len(u) == len(v) and all(abs(float(p) - float(q)) <= eps for p, q in zip(u, v))


# ----- 12.1 vectors in any number of dimensions -----


def _address(u, v, w):
    """The amounts of two plane vectors that give a third, exactly."""
    d = F(u[0] * v[1] - u[1] * v[0])
    return (F(w[0] * v[1] - w[1] * v[0]) / d, F(u[0] * w[1] - u[1] * w[0]) / d)


@page(S + "vectors-in-any-number-of-dimensions/")
def _(a):
    pellets, grain, third = (10, 4, 2), (4, 2, 14), (12, 5, 9)
    sacks = (pellets, grain, third)
    a("problem, the table", all(_mix(m, sacks) == (48, 20, 36) for m in ((4, 2, 0), (3, F(3, 2), 1), (2, 1, 2), (0, 0, 4))), says="| 3 | 1.5 | 1 | 48 | 20 | 36 |")
    a("step 1", _mix((3,), (pellets,)) == (30, 12, 6) and _mix((1, 1), (pellets, grain)) == (14, 6, 16), says="$$\\mathbf p + \\mathbf g = \\begin{pmatrix} 10 + 4 \\\\ 4 + 2 \\\\ 2 + 14 \\end{pmatrix}")
    a("step 3, the third sack", _mix((1, F(1, 2)), (pellets, grain)) == third, says="\"Complete\" is one scoop of pellets and half a scoop of grain, already mixed.")
    plane = lambda v: v[2] == 33 * v[1] - 13 * v[0]
    a("step 4, the plane", all(plane(v) for v in sacks) and all(_address((10, 4), (4, 2), (P, Q)) == (F(P, 2) - Q, F(5 * Q, 2) - P) for P, Q in ((48, 20), (7, 3), (1, 9))) and not plane((48, 20, 50)) and rounds_to((50 + 13 * 48) / 33, "20.42"), says="its carbohydrates are 33 times its fat minus 13 times its protein.")
    a("step 4, honey", not plane((0, 0, 10)) and _mix((4, 2, F(7, 5)), (pellets, grain, (0, 0, 10))) == (48, 20, 50), says="four scoops of pellets, two of grain and 1.4 spoons of honey hit the ration")
    a("step 5", plane((14, 8, 82)) and _mix((-1, 6), (pellets, grain)) == (14, 8, 82), says="But its amounts are a = −1 and b = 6.")
    a("formula, the net", _mix((3, 5), ((2, -1), (1, 4))) == (11, 17), says="= 11\\,\\mathbf u + 17\\,\\mathbf v")

    bells, pipes, wire, goal = (F(78, 100), F(22, 100), 0), (F(7, 10), 0, F(3, 10)), (1, 0, 0), (F(528, 10), 6, F(12, 10))
    x, y = F(6) / bells[1], F(12, 10) / pipes[2]
    z = goal[0] - x * bells[0] - y * pipes[0]
    a("example 1", _mix((x, y, z), (bells, pipes, wire)) == goal and x + y + z == 60 and _all([(x, "27.27"), (y, "4"), (z, "28.73"), (x * bells[0], "21.27"), (y * pipes[0], "2.8"), (x + y, "31"), (100 * (x * bells[0] + y * pipes[0]) / (x + y), "77")]), says="27.27 kg of bells, 4 kg of pipes and 28.73 kg of wire.")
    jets = ((4, 0), (-2, 3), (-2, -3))
    low = (0, F(1, 12), F(5, 12))
    a("example 2", _mix((1, 1, 1), jets) == (0, 0) and _mix((F(3, 4), 1, 0), jets) == (1, 3) and _mix(low, jets) == (-1, -1) and _mix([c + F(1, 2) for c in low], jets) == (-1, -1) and _all([(low[1], "0.083"), (low[2], "0.417"), (low[1] + F(1, 2), "0.583"), (low[2] + F(1, 2), "0.917"), (sum(low), "0.5"), (sum(low) + F(3, 2), "2.0")]), says="It costs four times the gas (2.0 instead of 0.5).")
    flyers, radio = (10, 20, 31), (5, 10, 15)
    a("example 3", _mix((5, -4), (flyers, radio)) == (30, 60, 95) and _mix((1, 4), (flyers, radio)) == (30, 60, 91) and _mix((-2, 10), (flyers, radio)) == (30, 60, 88) and _mix((1, -2), (flyers, radio)) == (0, 0, 1) and rounds_to(84 / 20, "4.2") and rounds_to(3 - 4.2 / 2, "0.9") and rounds_to(0.9 * 31 + 4.2 * 15, "91"), says="Then a = 1 and b = 4, and the radio is a success. With 88 guests, a = −2 and b = 10.")
    a("pitfall, tin", rounds_to(0.1 * 10 + 0.9 * 20, "19"), says="so it is 19 per cent")

    u, v, w = (2, -1, 3), (0, 4, 1), (1, 2, -2)
    a(1, _mix((3, -2), (u, v)) == (6, -11, 7) and _mix((2, 1, -3), (u, v, w)) == (1, -4, 13) and _mix((3, 2), (u, v)) == (6, 5, 11), says="(a) (6, −11, 7). (b) (1, −4, 13). (c) Yes, 3 and 2. (d) No.")
    a(2, _address((3, 1), (-1, 2), (7, 7)) == (3, 2) and _address((3, 1), (-1, 2), (1, 0)) == (F(2, 7), F(-1, 7)) and _mix((3, 1), ((3, 1), (-6, -2))) == (3, 1), says="(a) 3 and 2. (b) 2/7 and −1/7. (c) The multiples of (3, 1). (d) For example 1 and 0, or 3 and 1.")
    a(3, 1 * 7 - 2 * 3 == 1 and _mix((1, -2, 1), ((1, 2, 3), (4, 5, 6), (7, 8, 9))) == (0, 0, 0) and _mix((-1, 2, -1), ((4, 1), (2, 3), (0, 5))) == (0, 0), says="(a) Independent. (b) Dependent, 1, −2, 1. (c) Independent. (d) Dependent, 0, 1, 0. (e) Dependent, −1, 2, −1.")
    a(4, all(q[2] == 2 * q[0] - q[1] for q in ((1, 0, 2), (0, 1, -1), (1, 1, 1))), says="(a) The line y = −2x. (b) The plane z = 2x − y. (c) The line x = y = z. (d) The plane of (b). (e) The point 0.")
    a(5, _mix((2, -1, 0), ((1, 0), (2, 0), (0, 1))) == (0, 0), says="(a) False. (b) True. (c) False. (d) False. (e) True.")
    photo, street = (150, 90, 210, 60), (200, 50, 250, 100)
    scene = [(F(q) - F(1, 5) * r) / F(4, 5) for q, r in zip(photo, street)]
    a(6, scene == [F(275, 2), 100, 200, 50] and 0.5 / 0.8 <= 0.63 and rounds_to(0.5 / 0.05, "10") and rounds_to(0.5 * 0.95 / 0.05, "9.5") and rounds_to(1 / 0.05, "20") and rounds_to(-0.95 / 0.05, "-19"), says="(a) 137.5, 100, 200, 50. (b) At most 0.63. (c) Up to about 20. (d) Only that it was at least (255 − 0.2 · street)/0.8.")
    fuel, oxygen, dioxide, water, monoxide = (3, 8, 0), (0, 0, 2), (1, 0, 2), (0, 2, 1), (1, 0, 1)
    a(7, _mix((1, 5, -3, -4), (fuel, oxygen, dioxide, water)) == (0, 0, 0) and _mix((1, F(7, 2), -3, -4), (fuel, oxygen, monoxide, water)) == (0, 0, 0), says="(a) 5 oxygen; 3 carbon dioxide and 4 water. (b) The amounts are a round trip. (c) Two different round trips exist. (d) It does use less oxygen, but it makes a poison.")
    fields = {(3 * i + j, i + 2 * j) for i in range(-40, 41) for j in range(-40, 41)}
    a(8, (10, 5) in fields and (7, 7) not in fields and all(((q, r) in fields) == ((2 * q - r) % 5 == 0) for q in range(-10, 11) for r in range(-10, 11)), says="(a) Yes, 3 and 1. (b) No. (c) 2x − y is a multiple of 5. (d) One fifth.")
    test = lambda t: tuple(t[k] - 2 * t[k + 1] + t[k + 2] for k in range(len(t) - 2))
    a(9, test((82, 71, 62, 49)) == (2, -4) and test((82, 71, 60, 49)) == (0, 0) and [test([int(i == k) for i in range(4)]) for k in range(4)] == [(1, 0), (-2, 1), (1, -2), (0, 1)], says="(a) (1, 1, 1, 1) and (0, 1, 2, 3). (b) Both second differences are 0. (c) The third, 2 degrees too high. (d) Four.")
    cars, stoves = (8, 2, 0.5), (5, 0.2, 4)
    ww = (30 - 4 * 4.5) / 4.2
    cc = (30 - 5 * ww) / 8
    a(10, _near(_mix((2, 3), (cars, stoves)), (31, 4.6, 13)) and _all([(ww, "2.86"), (cc, "1.96"), (0.5 * cc, "0.98"), (4 * ww, "11.43"), (0.5 * cc + 4 * ww, "12.4"), (20 - 0.5 * cc - 4 * ww, "7.6")]) and _near(_mix((1, 1), (cars, stoves)), (13, 2.2, 4.5)), says="(a) 2 from cars, 3 from stoves. (b) 1.96 and 2.86; there are 7.6 too many. (c) Fireworks. (d) No, it lies in the span of the others.")
    ring = lambda x: [x[k] + x[(k + 1) % len(x)] for k in range(len(x))]
    a(11, ring([20, 31, 45, 12, 28]) == [51, 76, 57, 40, 48] and 51 - 76 + 57 - 40 + 48 == 40 and ring([20, 31, 45, 12]) == ring([21, 30, 46, 11]) == [51, 76, 57, 32], says="(a) 20, 31, 45, 12, 28. (b) Many solutions. (c) Four dependent vectors, five independent ones. (d) For odd numbers.")
    basis = (lambda x: (x - 1) * (x - 2), lambda x: x * (x - 2), lambda x: x * (x - 1))
    comb = lambda m, x: sum(c * g(x) for c, g in zip(m, basis))
    a(12, all(comb((F(1, 2), -3, F(7, 2)), x) == x * x + x + 1 and comb((F(3, 2), -4, F(9, 2)), x) == 2 * x * x - x + 3 for x in range(-4, 5)) and [2 * x * x - x + 3 for x in (0, 1, 2)] == [3, 4, 9], says="(a) ½, −3, 3.5. (b) Put in 0, 1 and 2. (c) Values at 0, 1, 2 with fixed factors. (d) 2x² − x + 3.")
    br = lambda p, q: p[0] * q[1] - p[1] * q[0]
    u, v, w = (2, 1), (-1, 3), (-2, -3)
    trip = lambda u, v, w: _mix((br(v, w), br(w, u), br(u, v)), (u, v, w))
    a(13, (br(v, w), br(w, u), br(u, v)) == (9, 4, 7) and all(trip(*q) == (0, 0) for q in itertools.permutations(((2, 1), (-1, 3), (-2, -3), (5, 7), (0, -4)), 3)) and br((-2, 3), (-2, -3)) == br((-2, -3), (4, 0)) == br((4, 0), (-2, 3)) == 12, says="(a) 9, 4, 7, and the combination is (0, 0). (b) All products cancel. (c) Any three are dependent. (d) A round trip with positive amounts makes every direction possible.")

    pre, sdog, lion, dog = (1.0, 0.5, -0.2, 0.8), (1.4, 0.6, -0.5, 0.8), (1.1, 1.1, -0.2, 1.0), (1.0, 0.6, -0.3, 0.9)
    diff = lambda m: [p - q for p, q in zip(m, pre)]
    tau = _mix((1, 1, -1), (diff(sdog), diff(lion), diff(dog)))
    a("paper (a), (b)", _near(tau, (0.5, 0.6, -0.2, 0.1)) and _near(_mix((1, 1), (pre, tau)), (1.5, 1.1, -0.4, 0.9)) and _near(_mix((1, 1, -1), (sdog, lion, dog)), (1.5, 1.1, -0.4, 0.9)), says="and the model is (1.5, 1.1, −0.4, 0.9).")
    a("paper (d), (e)", _all([(1 - 8 * 0.3, "-1.4"), (100 * (89.9 - 88.6) / (91.1 - 88.6), "52"), (100 * 0.7 / 1.1, "64"), (100 * 0.1 / 0.5, "20"), (94.0 - 64.8, "29.2"), (64.8 - 19.0, "45.8")]) and 11 * 11 == 121, says="Small: (89.9 − 88.6)/(91.1 − 88.6) = 52 per cent. Base: 0.7/1.1 = 64 per cent. Large: 0.1/0.5 = 20 per cent.")


# ----- 12.2 dot product, length and projection -----


def _len(u):
    """The length of a list of numbers."""
    return math.sqrt(_dot(u, u))


def _angle(u, v):
    """The angle between two lists, in degrees."""
    return math.degrees(math.acos(max(-1.0, min(1.0, _dot(u, v) / (_len(u) * _len(v))))))


def _rest(u, v):
    """What is left of u when its projection onto v is taken out."""
    t = _dot(u, v) / _dot(v, v)
    return tuple(p - t * q for p, q in zip(u, v))


def _navigation(p, q):
    """The 1,023 signs of a navigation satellite from its two taps."""
    g, h, out = [1] * 10, [1] * 10, []
    for _ in range(1023):
        out.append(1 - 2 * (g[9] ^ h[p - 1] ^ h[q - 1]))
        g = [g[2] ^ g[9]] + g[:9]
        h = [h[1] ^ h[2] ^ h[5] ^ h[7] ^ h[8] ^ h[9]] + h[:9]
    return out


@page(S + "dot-product-length-and-projection/")
def _(a):
    A, B, C, D = (1, 1, 1, 1, -1, -1, -1, -1), (1, 1, -1, -1, 1, 1, -1, -1), (1, -1, 1, -1, 1, -1, 1, -1), (1, -1, -1, 1, -1, 1, 1, -1)
    heard = (2, 0, 4, 6, -6, -4, 0, -2)
    a("problem", heard == _mix((3, -2, 1), (A, B, D)) and [_dot(heard, q) for q in (A, B, C, D)] == [24, -16, 0, 8] and all(_dot(p, q) == (8 if p == q else 0) for p in (A, B, C, D) for q in (A, B, C, D)), says="**3, −2, 0, 1.** And now the phone knows everything.")
    bad = (2.4, -0.7, 3.8, 6.5, -5.1, -4.6, 0.9, -2.2)
    a("problem, noise", _all([(round(_dot(bad, q), 6) / 8, s) for q, s in ((A, "2.88"), (B, "-2.13"), (C, "0.38"), (D, "1.18"))]), says="divided by 8, are 2.88, −2.13, 0.38 and 1.18.")
    a("step 1, the bill", rounds_to(_dot((2, 0, 3, 1), (1.2, 0.8, 2.5, 4)), "13.90"), says="2.40 + 0 + 7.50 + 4.00 = 13.90")
    a("step 2", _len((3, 4, 12)) == 13 and rounds_to(math.sqrt(8), "2.83") and _len((180, 75)) == 195 and rounds_to(_len((1.8, 75)), "75.02"), says="Write the height in metres, and the length is 75.02.")
    a("step 3", _dot((1, 2, 2, 4), (4, 2, 2, 1)) == 16 and rounds_to(_angle((1, 2, 2, 4), (4, 2, 2, 1)), "50.2"), says="So cos θ = 16/25 = 0.64, and θ = 50.2°.")
    a("step 5", _rest((6, 3, 0), (2, 2, 1)) == (2, -1, -2) and _dot((6, 3, 0), (2, 2, 1)) == 18, says="The projection is (4, 4, 2), and the rest is (2, −1, −2).")

    def middle(n, share=0.95):
        """Half the width of the range of angles round 90 degrees that holds a share of all random pairs."""
        step = 0.01
        f = [math.sin(math.radians(k * step)) ** (n - 2) for k in range(1, 18000)]
        total, k, have = sum(f), 0, f[8999]
        while have < share * total:
            k += 1
            have += f[8999 - k] + f[8999 + k]
        return k * step

    a("step 7, the table", all(abs(middle(n) - w) < 0.7 for n, w in ((2, 86), (10, 37), (100, 11), (1000, 4))) and rounds_to(100 / math.sqrt(1000), "3"), says="| 1,000 numbers | 86° to 94° |")
    one, two = _navigation(2, 6), _navigation(3, 7)
    octal = lambda s: int("".join(str((1 - x) // 2) for x in s[:10]), 2)
    seen = {_dot(one, (two + two)[k:k + 1023]) for k in range(1023)}
    a("step 7, the real patterns", (octal(one), octal(two)) == (0o1440, 0o1620) and _dot(one, one) == 1023 and seen == {63, -1, -65} and rounds_to(6500 / 1023, "6.4") and rounds_to(math.sqrt(1023), "32"), says="is one of three numbers: 63, −1 or −65.")

    m, d = (190, 100, -120), (2, 1, -2)
    r = _rest(m, d)
    a("example 1", _dot(m, d) == 720 and r == (30, 20, 40) and _all([(_len(r), "53.9"), (_len(m), "246.0"), (math.hypot(240, 53.85), "246.0"), (240 * math.tan(math.radians(1)), "4.2"), (_len(r) - 50, "3.9")]), says="Its length is $$\\sqrt{900 + 400 + 1600} = \\sqrt{2900} = 53.9$$ metres.")
    remover, alcohol, ammonia = (8, 1, 4, 0), (4, 7, 4, 0), (1, 2, 2, 4)
    gases = (remover, alcohol, ammonia)
    a("example 2 (a)", [_len(g) for g in gases] == [9, 9, 5] and _all([(_angle(remover, alcohol), "47.2"), (_angle(remover, ammonia), "66.4"), (_angle(alcohol, ammonia), "54.7")]), says="and 26/45 = 0.578, so 54.7°.")
    x = (1.4, 2.4, 1.2, 0.2)
    far = [_len([p - q for p, q in zip(g, x)]) for g in gases]
    a("example 2 (b), (c)", _all(list(zip(far, ("7.3", "6.0", "3.9")))) and _all(list(zip((_dot(x, g) for g in gases), ("18.4", "27.2", "9.4")))) and _all(list(zip((_dot(x, g) / _len(g) / 3.033 for g in gases), ("0.674", "0.996", "0.620")))) and _all(list(zip((_angle(x, g) for g in gases), ("48", "5", "52")))) and rounds_to(27.2 / 81, "0.34") and _near(_rest(x, alcohol), (0.06, 0.05, -0.14, 0.2), 0.006) and rounds_to(_len(_rest(x, alcohol)), "0.26"), says="t = 27.2/81 = 0.34.")
    mix = (6, 4, 4, 0)
    a("example 2 (d), (e)", _mix((F(1, 2), F(1, 2)), (remover, alcohol)) == mix and _dot(mix, remover) == _dot(mix, alcohol) == 68 and _all([(_angle(mix, remover), "23.6"), (_angle(mix, ammonia), "58"), (68 / 81, "0.84"), (_len((0.1, 0.2, 0.1, 0.2)), "0.32"), (_angle((-0.1, 0.2, 0.1, -0.2), alcohol), "61")]) and all(_dot((-0.1, 0.2, 0.1, -0.2), g) < 0 for g in (remover, ammonia)), says="Note that the shadow on each of the two is 68/81 = 0.84, and not 0.5.")
    u, v = (1, 0), (F(3, 5), F(4, 5))
    wrong, right = _mix((5, 9), (u, v)), (5, F(15, 2))
    a("example 3", wrong == (F(52, 5), F(36, 5)) and _dot(right, u) == 5 and _dot(right, v) == 9 and _mix((F(-5, 8), F(75, 8)), (u, v)) == right and _all([(_len(wrong), "12.6"), (_len(right), "9.0"), (math.degrees(math.atan2(7.5, 5)), "56")]), says="you get b = 9.375 and a = −0.625.")
    a("pitfall, small angles", rounds_to(math.degrees(math.acos(0.9998)), "1.1") and math.acos(1.0) == 0, says="can mean anything between 0° and 1.1°.")

    p, q, w = (1, 2, -2, 4), (3, 0, 4, 0), (0, 2, 0, -1)
    a(1, _len(p) == _len(q) == 5 and rounds_to(_len(w), "2.236") and _dot(p, q) == -5 and _dot(p, w) == _dot(q, w) == 0 and _all([(_angle(p, q), "101.5"), (_len([s - t for s, t in zip(p, q)]), "7.75")]), says="(a) 5, 5, 2.236. (b) −5 and 101.5°. (c) a and c, b and c. (d) 7.75.")
    a(2, F(_dot((1, 0), (2, 5)), _dot((1, 0), (1, 9))) == 2, says="(a) vector, (d) and (f) number, the others are nonsense. You cannot cancel a vector.")
    r = _rest((7, 3, 8, 2), (1, 1, 1, 1))
    a(3, r == (2, -2, 3, -3) and rounds_to(_len(r), "5.10") and min(range(0, 101), key=lambda c: sum((z - c / 10) ** 2 for z in (7, 3, 8, 2))) == 50, says="(a) 5, (5, 5, 5, 5) and (2, −2, 3, −3). (b) The average. (c) The scatter, 5.10. (d) 5.")
    e1, e2, e3 = (1, 2, 2), (2, 1, -2), (2, -2, 1)
    a(4, _dot((2, 3, -1), (2, 2, 10)) == 0 and _dot(e3, e1) == _dot(e3, e2) == _dot(e1, e2) == 0 and [F(_dot((3, 6, -3), e), 9) for e in (e1, e2, e3)] == [1, 2, -1] and _mix((1, 2, -1), (e1, e2, e3)) == (3, 6, -3), says="(a) 2. (b) (2, −2, 1) or a multiple of it. (c) The amounts are 1, 2 and −1.")
    a(5, _dot((1, 0), (2, 5)) == _dot((1, 0), (2, 9)) and _dot((1, 0), (0, 1)) == 0, says="(c), (d) and (f) are true.")
    ping = (1, 1, 1, -1, -1, 1, -1)
    back = (0.3, -0.6, 0.2, 0.9, 1.4, 0.6, -0.7, -1.3, 0.5, -0.8, 0.4, -0.2)
    a(6, _all([(_dot(back[k:k + 7], ping), s) for k, s in enumerate(("-1.1", "-0.9", "0.8", "6.2", "0.9", "-0.5"))]) and [_dot(ping[k:], ping[: 7 - k]) for k in range(1, 7)] == [0, -1, 0, -1, 0, -1] and _all([(1500 * 0.026 / 2, "19.5"), (6.2 / 7, "0.89")]), says="(a) −1.1, −0.9, 0.8, 6.2, 0.9, −0.5. (b) After 26 ms, 19.5 m. (c) No. (d) Its shifted copies are almost orthogonal to it.")
    bonds = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))
    a(7, all(_dot(s, t) == -1 for s, t in itertools.combinations(bonds, 2)) and _mix((1, 1, 1, 1), bonds) == (0, 0, 0) and _all([(_angle(bonds[0], bonds[1]), "109.5"), (2 * 0.109**2 * 4 / 3, "0.03168"), (math.sqrt(2 * 0.109**2 * 4 / 3), "0.178"), (math.cos(math.radians(104.5)), "-0.250"), (math.sin(math.radians(104.5)), "0.968")]), says="(a) 109.5°, for each pair. (b) 0, they balance. (c) 0.178 nm. (d) −0.250, along (1, 0) and (−0.250, 0.968).")
    hi, az = math.radians(35), math.radians(140)
    sun = (math.cos(hi) * math.sin(az), math.cos(hi) * math.cos(az), math.sin(hi))
    up = math.cos(math.pi / 6)
    a(8, _all(list(zip(sun, ("0.527", "-0.628", "0.574")))) and _all([(_dot(sun, (0, -0.5, up)), "0.8105"), (_dot(sun, (0.5, 0, up)), "0.760"), (_dot(sun, (0, 0.5, up)), "0.183"), (_dot(sun, (0, 1, 0)), "-0.628"), (100 * (1 - math.cos(math.radians(10))), "1.5"), (sum(round(z * z, 3) for z in (0.527, 0.628, 0.574)), "1.001")]), says="(a) (0.527, −0.628, 0.574). (b) 81, 76 and 18 per cent. (c) The formula says −0.63, and the truth is 0. (d) Both are right.")
    sway, box = (3, -1, -4, 1, 2, -1), (21.6, 19.4, 18.1, 20.4, 21.1, 19.4)
    r = _rest(box, sway)
    a(9, _dot(sway, sway) == 32 and _all([(_dot(box, sway), "16.2"), (16.2 / 32, "0.506"), (sum(r) / 6, "20.00"), (sum(box[:3]) / 3, "19.7"), (sum(r[:3]) / 3, "20.04")]) and all(abs(s - t) < 0.0051 for s, t in zip(r, (20.08, 19.91, 20.13, 19.89, 20.09, 19.91))) and max(abs(s - 20) for s in r) < 0.13, says="(a) t = 0.506, and at most 0.13 kg is left. (b) p is orthogonal to the list of ones; each single reading becomes usable. (c) 19.7 against 20.04 kg. (d) Every true effect that swings with the waves.")
    kim, lou, mx = (9, 6, 9, 5, 6), (5, 8, 6, 9, 7), (4, 3, 4, 2, 2)
    low = lambda t: _rest(t, (1,) * 5)
    gap = lambda s, t: _len([z - y for z, y in zip(s, t)])
    a(10, low(kim) == (2, -1, 2, -2, -1) and low(lou) == (-2, 1, -1, 2, 0) and low(mx) == (1, 0, 1, -1, -1) and _dot(kim, lou) == 234 and _all([(234 / math.sqrt(259 * 255), "0.911"), (gap(kim, lou), "6.8"), (gap(kim, mx), "9.2"), (-11 / math.sqrt(140), "-0.93"), (7 / math.sqrt(56), "0.94")]) and _dot(low(kim), low(lou)) == -11 and _dot(low(kim), low(mx)) == 7, says="(a) Yes. (b) Their taste is opposite; positive lists always look alike. (c) −0.93 and 0.94. (d) If the level is what you want to know, or if there is nothing left.")
    km, lt = (120, 310, 80, 240), (7.6, 18.9, 5.6, 14.9)
    each = [t / s for s, t in zip(km, lt)]
    a(11, _dot(km, km) == 174500 and _all([(_dot(km, lt), "10795"), (100 * sum(lt) / sum(km), "6.27"), (100 * sum(each) / 4, "6.41"), (100 * _dot(km, lt) / _dot(km, km), "6.19")]) and _all(list(zip((100 * e for e in each), ("6.33", "6.10", "7.00", "6.21")))), says="(a) 6.27, 6.41 and 6.19. (b) Smallest sum of squared errors. (c) Orthogonal to the list of ones, and to x. (d) The first. The second counts the short trip as much as the long ones.")
    corners = list(itertools.product((1, -1), repeat=8))
    a(12, _all([(math.degrees(math.acos(1 / math.sqrt(n))), s) for n, s in ((2, "45"), (3, "54.7"), (4, "60"), (100, "84.3"))]) and sum(_dot(corners[37], c) == 0 for c in corners) == 70 and sum(_dot(corners[37], c) ** 2 for c in corners) == 8 * 256 and rounds_to(7000 / 256, "27") and 88 < math.degrees(math.acos(1 / math.sqrt(1023))) < 90, says="(a) 45°, 54.7°, 60°, 84.3°. (b) 70. (c) No, the sum is odd. (d) Only the n squares are left. (e) About 3 per cent.")
    arms = ((1, 0), (-0.5, math.sqrt(3) / 2), (-0.5, -math.sqrt(3) / 2))
    wind = [2 / 3 * z for z in _mix((5.0, 1.2, -6.2), arms)]
    a(13, all(_near(_mix([_dot(z, e) for e in arms], arms), (1.5 * z[0], 1.5 * z[1]), 1e-9) for z in ((1, 0), (2, -7), (0.3, 5))) and _all([(wind[0], "5.0"), (wind[1], "4.27"), (_len(wind), "6.6"), (_dot(wind, arms[1]), "1.2"), (_dot(wind, arms[2]), "-6.2")]), says="(a) and (b) by multiplying out; outside the span the sum of squares is smaller. (d) (5.0, 4.27), 6.6 m/s. The sum of the readings must be 0, and that is a test.")

    vv, grad = (3, 4), (5, -2)
    r = _rest(grad, vv)
    step = [-0.5 * 0.4 * z for z in r]
    new = [s + t for s, t in zip(vv, step)]
    a("paper (a), (b)", _near(r, (4.16, -3.12), 1e-9) and _near(step, (-0.832, 0.624), 1e-9) and _near(new, (2.168, 4.624), 1e-9) and _all([(_len(r), "5.2"), (_len(new), "5.107"), (_angle(vv, new), "11.7")]), says="The new $$\\mathbf v$$ is (2.168, 4.624), and its length is $$\\sqrt{25 + 1.04^2} = 5.107$$.")

    def turns(rate):
        """The turn in degrees at step 1, 100 and 10,000, from length 1."""
        size, out = 1.0, []
        for k in range(1, 10001):
            if k in (1, 100, 10000):
                out.append(math.degrees(math.atan(rate / size)))
            size += rate * rate / size
        return out

    a("paper (d), the table", all(_all(list(zip(turns(rate), shown))) for rate, shown in ((0.01, ("0.57", "0.57", "0.33")), (0.1, ("5.7", "3.3", "0.40")), (1, ("45", "4.0", "0.41")), (10, ("84", "3.3", "0.40")))), says="| 0.01 | 0.57° | 0.57° | 0.33° |")
