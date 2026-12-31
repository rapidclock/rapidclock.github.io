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
    a(10, low(kim) == (2, -1, 2, -2, -1) and low(lou) == (-2, 1, -1, 2, 0) and low(mx) == (1, 0, 1, -1, -1) and _dot(kim, lou) == 234 and _all([(234 / math.sqrt(259 * 255), "0.911"), (gap(kim, lou), "6.8"), (gap(kim, mx), "9.2"), (-11 / math.sqrt(140), "-0.93"), (7 / math.sqrt(56), "0.94")]) and _dot(low(kim), low(lou)) == -11 and _dot(low(kim), low(mx)) == 7, says="(a) Yes. (b) Their taste is opposite; lists of positive numbers of similar size look alike even then. (c) −0.93 and 0.94. (d) If the level is what you want to know, or if there is nothing left.")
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


# ----- 12.3 lines, planes and the cross product -----


def _less(u, v):
    """The difference of two lists."""
    return tuple(p - q for p, q in zip(u, v))


@page(S + "lines-planes-and-the-cross-product/")
def _(a):
    A, B, C = (0, 0, F(9, 2)), (4, 0, 4), (2, 4, F(9, 4))
    u, v = _less(B, A), _less(C, A)
    n = _cross(u, v)
    a("step 1", _mix((1, F(1, 2)), (A, u)) == (2, 0, F(17, 4)) and u == (4, 0, F(-1, 2)), says="$$\\mathbf x = A + t\\,\\mathbf u = (4t,\\; 0,\\; 4.5 - 0.5t)$$")
    a("step 2", all(_dot((1, 4, 8), q) == 36 for q in (A, B, C)) and _dot((1, 4, 8), (3, 1, F(7, 2))) == 35 and _len((1, 4, 8)) == 9 and rounds_to(-1 / 9, "-0.11"), says="Put its top into the left side: 3 + 4 + 28 = 35.")
    a("step 3", n == (2, 8, 16) and _dot(n, u) == _dot(n, v) == 0 and rounds_to(math.degrees(math.acos(8 / 9)), "27.3"), says="cos θ = 8/9, so θ = 27.3°.")
    flat = lambda i, j: abs(u[i] * v[j] - u[j] * v[i]) / 2
    a("step 4", _len(n) == 18 and (flat(1, 2), flat(0, 2), flat(0, 1)) == (1, 4, 8) and 1 + 16 + 64 == 81, says="1² + 4² + 8² = 81 = 9² ✓")
    a("step 6", _cross((10, 4, 2), (4, 2, 14)) == (52, -132, 4) and [p * q for p, q in zip((52, -132, 4), (12, 5, 9))] == [624, -660, 36], says="is 624 − 660 + 36 = 0 ✓")
    t = F(23, 12)
    a("step 7", _dot((1, 4, 8), (1, 1 + t, 1 + t)) == 36 and rounds_to(t, "1.92") and rounds_to(1 + t, "2.92") and rounds_to((1 + t) / 2, "1.46") and (1 + t) / 2 > 1, says="So t = 23/12 = 1.92 and the point is (1, 2.92, 2.92).")
    a("formula, the length", all(_dot(_cross(p, q), _cross(p, q)) == _dot(p, p) * _dot(q, q) - _dot(p, q) ** 2 for p, q in itertools.product(((1, 2, 3), (2, -1, 1), (0, 5, -7), (4, 4, 1)), repeat=2)), says="$$\\text{area}^2 = \\lvert\\mathbf u\\rvert^2\\,\\lvert\\mathbf v\\rvert^2 - (\\mathbf u\\cdot\\mathbf v)^2$$")

    roof = _cross((8, 0, 0), (0, 6, 3))
    spot = _mix((1, F(7, 5)), ((5, 1, 7), (-2, 1, -2)))
    a("example 1", roof == (0, -24, 48) and _dot((0, -1, 2), spot) == 6 == _dot((0, -1, 2), (0, 6, 6)) == _dot((0, -1, 2), (5, 1, F(7, 2))) and spot == (F(11, 5), F(12, 5), F(21, 5)) and rounds_to(0.8 / 2.8 * 100, "29"), says="So t = 1.4, and the tip throws its shadow at (2.2, 2.4, 4.2).")
    line, cable = (1, 1, 0), (1, 2, 2)
    nn = _cross(line, cable)
    p, q = (40, 40, 30), _mix((1, 15), ((31, 4, 3), cable))
    a("example 2", nn == (2, -2, 1) and _mix((1, 27), ((31, 4, 3), cable)) == (58, 58, 57) and _dot((31, 4, -27), nn) == 27 and q == (46, 34, 33) and _less(q, p) == (6, -6, 3) and _len(_less(q, p)) == 9, says="So (40, 40, 30) on the power line and (46, 34, 33) on the cable.")
    one, two = (lambda s: (6 * s, 2 * s, 40)), (lambda s: (60 - 2 * s, -20 + 6 * s, 34 + s))
    near = min(_len(_less(two(k / 100), one(k / 100))) for k in range(0, 1500))
    a("example 3", one(8) == two(6) == (48, 16, 40) and rounds_to(near, "9.0") and rounds_to(F(566, 81), "7.0"), says="*The paths do cross*, at (48, 16, 40).")

    u, v = (1, 2, 3), (2, -1, 1)
    n = _cross(u, v)
    a(1, n == (5, 5, -5) and _cross(v, u) == (-5, -5, 5) and _cross(u, u) == (0, 0, 0) and _cross(u, _mix((5,), (v,))) == (25, 25, -25) and _cross(u, _mix((1, 3), (v, u))) == n and _all([(_len(n), "8.66"), (_len(n) / 2, "4.33"), (_len(u) * _len(v), "9.165"), (_len(n) / _len(u) / _len(v), "0.945"), (_angle(u, v), "70.9")]), says="(a) (5, 5, −5). (b) 4.33 and 70.9°. (c) (−5, −5, 5), 0, (25, 25, −25), (5, 5, −5).")
    n = _cross((2, 1, 0), (0, 2, 1))
    a(2, n == (1, -2, 4) and all(_dot(n, q) == 9 for q in ((1, 0, 2), (3, 1, 2), (1, 2, 3), (5, 2, 2))) and _dot(n, (0, 0, 2)) == 8 and rounds_to(9 / _len(n), "1.96"), says="(a) x − 2y + 4z = 9. (b) The first is, the second is not. (c) (0, 0, 2.25). (d) 1.96.")
    at = lambda t: (1 + 3 * t, -2 + 2 * t, 4 - 2 * t)
    a(3, at(1) == (4, 0, 2) and at(3) == (10, 4, -2) and at(-1) == (-2, -4, 6) and at(2) == (7, 2, 0) and _all(list(zip(at(1 / 3), ("2", "-1.33", "3.33")))) and all(at(2 - 2 * s) == (7 - 6 * s, 2 - 4 * s, 4 * s) for s in range(4)), says="(a) (1 + 3t, −2 + 2t, 4 − 2t). (b) (2, −1.33, 3.33). (c) Yes, no. (d) (7, 2, 0). (e) Yes.")
    n = (2, -1, 2)
    a(4, _len(n) == 3 and _dot(n, n) == 9 and F(15 - 9, 3) == 2 and close((9 - 4.5) / 3, 1.5) and rounds_to(_angle(n, (1, 2, 2)), "63.6") and _dot(n, (1, 2, 2)) == 4, says="(a) 3, at (2, −1, 2). (b) 2 and 1.5. (c) 63.6°. (d) An upright wall.")
    e1, e2, e3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    a(5, _cross(_cross(e1, e1), e2) == (0, 0, 0) and _cross(e1, _cross(e1, e2)) == (0, -1, 0) and _cross(e1, (7, 1, 0)) == _cross(e1, e2) == e3, says="(a) and (d) are true.")
    arm = (0.25, 0, 0.04)
    bad = (-40, -80 * math.sin(math.radians(60)), 0)
    a(6, _near(_cross(arm, (0, -80, 0)), (3.2, 0, -20), 1e-9) and _all([(_cross(arm, bad)[2], "-17.3"), (45 / 80, "0.56"), (20 * math.sin(math.radians(120)), "17.3")]), says="(a) (3.2, 0, −20); the third turns, the first tilts. (b) 17.3 newton metres. (c) 0.56 m. (d) Only the part across the arm turns.")
    P, Q, R, T = (1, 1, 1), (4, 1, 1), (1, 3, 1), (1, 1, 5)
    tri = lambda x, y, z: _dot(x, _cross(y, z))
    parts = [tri(P, R, Q), tri(P, Q, T), tri(P, T, R), tri(Q, R, T)]
    a(7, parts == [-6, -12, -8, 50] and sum(parts) == 24 and tri(Q, T, R) == -50 and rounds_to(F(-76, 6), "-12.7") and [_cross(R, Q), _cross(Q, T), _cross(T, R), _cross(R, T)] == [(2, 3, -11), (4, -19, 3), (-14, 4, 2), (14, -4, -2)], says="(a) 4 cm³. (b) −6, −12, −8, 50, together 24. (c) Pyramids from the origin, with a sign. (d) −12.7; an edge that is used twice in the same direction.")
    a(8, _all([(0.564 / math.sqrt(3), "0.326"), (0.564 / math.sqrt(13), "0.156"), ((0.564 / 0.282) ** 2, "4")]) and [t for t in itertools.product(range(5), repeat=3) if _dot(t, t) == 4] == [(0, 0, 2), (0, 2, 0), (2, 0, 0)], says="(a) x + y + z = a, 0.326 nm. (b) 2x + 3y = a, 0.156 nm. (c) a divided by the length of (h, k, l). (d) (2, 0, 0), (0, 2, 0) or (0, 0, 2).")
    valley = _cross((0, -3, 4), (-1, 0, 1))
    a(9, valley == (-3, -4, -3) and _all([(math.degrees(math.atan(0.75)), "36.9"), (math.degrees(math.atan(1)), "45"), (0.8 * math.sqrt(34), "4.66"), (math.sqrt(21.76), "4.66"), (math.degrees(math.atan(0.6)), "31.0")]), says="(a) (0, −3, 4) with 36.9° and (−1, 0, 1) with 45°. (b) (3, 4, 3). (c) 4.66 m. (d) 31.0°, flatter than both.")
    hand = (1.4, 1.6)
    a(10, _all([(4 * 1.4 + 3 * 1.6 - 12, "-1.6"), (1.6 / 5, "0.32"), (40 * 1.4 + 30 * 1.6 - 120, "-16"), (4 * 1.656 + 3 * 1.792, "12.0")]) and _near(_mix((1, 0.32), (hand, (0.8, 0.6))), (1.656, 1.792), 1e-9), says="(a) −1.6, and it goes on. (b) 0.32 m. (c) Both tests are blind to a factor. (d) It gets worse. (e) Divide by 5, and ask where the wall ends.")
    p, q = (4, 1, -2), (-1, 3, 5)
    r = _mix((-1, -1), (p, q))
    a(11, _cross(p, q) == _cross(q, r) == _cross(r, p) and 3 * 4 == 12 and close(4 * 5 * 3 / 5, 12), says="(b) The law of sines. (c) Hidden in the area.")
    a(12, _all([(math.sqrt(3), "1.73"), (math.sqrt(2 / 3), "0.816"), (3 * math.sqrt(3) / 2 * 2 / 3, "1.73"), (math.sqrt(1 - 1 / 3), "0.816")]) and max(sum(map(abs, d)) / _len(d) for d in itertools.product(range(-6, 7), repeat=3) if any(d)) <= math.sqrt(3) + 1e-12, says="(a) the size of $$d_1$$. (b) One of each pair, three together. (c) 1 for light straight onto a face, 1.73 along a diagonal. (d) A regular hexagon.")
    w = (3, -2, -1, 1, 1)
    a(13, _dot(w, (1, 1, 0, 2, 0)) == 3 and _len(w) == 4 and _dot(w, (1, 2, 0, 2, 0)) == 1 and _dot(w, (1, 1, 1, 2, 0)) == 2 and all(_dot(x, y) == 0 for x in ((-1, -1, 1, 0), (0, -1, 0, 1)) for y in ((1, 0, 1, 0), (0, 1, 1, 1))), says='(a) Junk, at the distance 0.25. (b) "Meeting" or "invoice", once. (c) A plane, spanned by the two vectors. (d) Only in three dimensions a single line is left.')

    start, go = (1, 1, 0), (2, -1, 4)

    def seen(q):
        """The corner q, moved to the start of the ray, slid and stretched."""
        x, y, z = _less(q, start)
        return (x - F(go[0], go[2]) * z, y - F(go[1], go[2]) * z, F(z, go[2]))

    A, B, C = seen((5, 1, 4)), seen((2, 1, 8)), seen((2, -3, 4))
    two = lambda x, y: x[0] * y[1] - x[1] * y[0]
    U, V, W = two(C, B), two(A, C), two(B, A)
    t = F(U * A[2] + V * B[2] + W * C[2], U + V + W)
    hit = _mix((1, t), (start, go))
    a("paper (a) to (d)", (A, B, C) == ((2, 1, 1), (-3, 2, 2), (-1, -3, 1)) and (U, V, W) == (-11, -5, -7) and t == F(28, 23) and two(A, B) == 7 and _mix((F(11, 23), F(5, 23), F(7, 23)), ((5, 1, 4), (2, 1, 8), (2, -3, 4))) == hit and _all(list(zip(hit, ("3.43", "-0.22", "4.87")))), says="The point is P + tD = (3.43, −0.22, 4.87).")
    A, B, C = (1, 1), (2, 1), (3, 1)
    a("paper, the correction", (two(C, B), two(A, C), two(B, A)) == (1, -2, 1), says="U = 3 · 1 − 1 · 2 = 1, V = 1 · 1 − 1 · 3 = −2, W = 2 · 1 − 1 · 1 = 1.")


# ----- 12.4 matrices as machines -----


def _apply(m, x):
    """A matrix, given as a tuple of rows, times a list."""
    assert all(len(row) == len(x) for row in m)
    return tuple(_dot(row, x) for row in m)


def _turn(degrees, k=1):
    """The matrix that turns the plane against the clock and stretches it by k."""
    c, s = k * math.cos(math.radians(degrees)), k * math.sin(math.radians(degrees))
    return ((c, -s), (s, c))


@page(S + "matrices-as-machines/")
def _(a):
    baker = ((-1, F(-1, 5)), (0, 1))
    wrong = ((-1, F(1, 5)), (0, 1))
    a("step 2", _apply(baker, (3, 5)) == (-4, 5) == _mix((3, 5), ((-1, 0), (F(-1, 5), 1))) and _apply(wrong, (0, 5))[0] > 0, says="Type **−1 0 −0.2 1**.")
    sacks = ((10, 4, 12), (4, 2, 5), (2, 14, 9))
    a("step 5", _apply(sacks, (3, 3, 0)) == (42, 18, 48) and _near(_apply(((0.92, -0.45, 0), (-0.10, -0.42, 1)), (2, 4, 2.25)), (0.04, 0.37), 1e-9), says="\\begin{pmatrix} 42 \\\\ 18 \\\\ 48 \\end{pmatrix}$$")
    a("step 6", _apply(((1, 0, 5), (0, 1, 2)), (7, 3, 1)) == (12, 5), says="\\begin{pmatrix} x + 5 \\\\ y + 2 \\end{pmatrix}$$")
    m = ((3, 1), (1, 4))
    a("step 7", _apply(m, (2, 0)) == (6, 2) and _apply(m, (1, 1)) == (4, 5), says="lands at (4, 5) − (3, 1) = (1, 4).")
    w = (2, 1, -2)
    shadow = tuple(tuple(F(p * q, 9) for q in w) for p in w)
    a("a shadow", tuple(9 * v for row in shadow for v in row) == (4, 2, -4, 2, 1, -2, -4, -2, 4) and all(_apply(shadow, x) == tuple(F(_dot(w, x), 9) * v for v in w) for x in ((1, 2, 3), (190, 100, -120), (0, 2, 1))), says="$$P = \\frac19\\begin{pmatrix} 4 & 2 & -4 \\\\ 2 & 1 & -2 \\\\ -4 & -2 & 4 \\end{pmatrix}$$")

    scan = ((F(98, 100), F(-5, 100)), (F(4, 100), 1))
    a("example 1", _apply(scan, (10, 10)) == (F(93, 10), F(104, 10)) and _apply(scan, (25, 16)) == (F(237, 10), 17) and _all([(_len((25, 16)), "29.7"), (_len((23.7, 17)), "29.2"), (_len((0.98, 0.04)), "0.981"), (_len((0.05, 1)), "1.001"), (math.degrees(math.atan(0.04 / 0.98)), "2.3"), (math.degrees(math.atan(0.05)), "2.9")]), says="The mark is at (25, 16) on the sheet.")
    desk = ((F(7, 10), F(9, 10), F(2, 10), F(5, 10)), (F(7, 10), F(3, 10), F(8, 10), F(5, 10)))
    a("example 2", _apply(desk, (2, -1, 3, 4)) == (F(31, 10), F(55, 10)) == _apply(desk, (7, -1, 3, -3)) and _apply(desk, (5, 0, 0, -7)) == (0, 0) and _less(*desk) == (0, F(6, 10), F(-6, 10), 0), says="the inputs (2, −1, 3, 4) and (7, −1, 3, −3) both give (3.1, 5.5).")
    true = lambda x, y: _mix((1, 1), (_apply(((1, F(-4, 100)), (F(1, 100), F(99, 100))), (x, y)), (3, 3)))
    guess = ((F(103, 100), F(-1, 100)), (F(4, 100), F(102, 100)))
    a("example 3", true(100, 0) == (103, 4) and true(0, 100) == (-1, 102) and true(50, 50) == (51, 53) == _apply(guess, (50, 50)) and true(200, 200) == (195, 203) and _apply(guess, (200, 200)) == (204, 212) and all(_less(_apply(guess, (x, y)), true(x, y)) == (3 * (F(x + y, 100) - 1),) * 2 for x in range(0, 201, 25) for y in range(0, 201, 25)), says="It should come out at (204, 212). It is at (195, 203)")

    A, B = ((2, -1), (0, 3), (1, 1)), ((1, 0, 2), (-1, 1, 0))
    a(1, _apply(A, (4, -1)) == (9, -3, 3) == _mix((4, -1), ((2, 0, 1), (-1, 3, 1))) and _apply(B, (2, 1, -3)) == (-4, -1) and _apply(A, (F(1, 2), 1)) == (0, 3, F(3, 2)), says="(a) $$A\\mathbf x$$ and $$B\\mathbf y$$. (b) (9, −3, 3). (c) (−4, −1). (d) (0.5, 1).")
    a(2, _apply(((0, 1), (-1, 0)), (2, 1)) == (1, -2) and _apply(((1, F(-1, 5)), (0, 1)), (0, 5)) == (-1, 5) and _apply(((1, 1, 1), (F(1, 3),) * 3), (3, 6, 9)) == (18, 6), says="the seven matrices above.")
    mirror = ((0.6, 0.8), (0.8, -0.6))
    a(3, rounds_to(math.degrees(math.atan2(0.8, 0.6)), "53.1") and rounds_to(math.degrees(math.atan2(0.8, 0.6)) / 2, "26.6") and _near(_apply(mirror, (2, 1)), (2, 1), 1e-9) and _apply(((2, 4), (1, 2)), (2, 0)) == _apply(((2, 4), (1, 2)), (0, 1)) == (4, 2) and _near(_apply(_turn(-45, math.sqrt(2)), (1, 0)), (1, -1), 1e-9) and _near(_apply(_turn(-45, math.sqrt(2)), (0, 1)), (1, 1), 1e-9), says="(a) turn by 53.1° against the clock; (b) mirror on the line through (2, 1); (c) turn by 45° with the clock and stretch by √2; (d) flatten onto the direction (2, 1); (e) stretch by 3 to the side and flip up and down.")
    mean = lambda x: tuple(t - F(sum(x), 5) for t in x)
    a(4, mean((10, 0, 0, 0, 0)) == (8, -2, -2, -2, -2) and all(mean(_mix((2, 3), (x, y))) == _mix((2, 3), (mean(x), mean(y))) for x, y in (((1, 2, 3, 4, 9), (5, 0, 0, 1, -2)), ((0, 0, 1, 7, 7), (3, 3, 3, 3, 3)))), says="(a), (c) and (d) are linear, (b) and (e) are not.")
    m = ((2, 1), (3, -2))
    a(5, _apply(m, (1, 1)) == (3, 1) and _apply(m, (1, -1)) == (1, 5) and _apply(m, (4, 2)) == (10, 8) == _mix((3, 1), ((3, 1), (1, 5))) and _apply(((3, 0), (1, 0)), (1, 1)) == _apply(((0, 3), (0, 1)), (1, 1)) == (3, 1), says="(a) (10, 8). (b) Columns (2, 3) and (1, −2). (c) Only that the columns add up to (3, 1). (d) The machine is not linear, or the test is wrong.")
    sepia = ((0.393, 0.769, 0.189), (0.349, 0.686, 0.168), (0.272, 0.534, 0.131))
    red, blue = _apply(sepia, (200, 60, 30)), _apply(sepia, (30, 60, 200))
    a(6, _all(list(zip(_apply(sepia, (100,) * 3), ("135.1", "120.3", "93.7"))) + list(zip(red, ("130.4", "116.0", "90.4"))) + list(zip(blue, ("95.7", "85.2", "66.4"))) + list(zip(_apply(sepia, (255,) * 3), ("344.5", "306.8", "238.9"))) + [(q[i] / q[i + 1], ("1.12", "1.28")[i]) for q in (red, blue) for i in (0, 1)] + [(255 / 1.351, "188.7"), (1 / 1.351, "0.740"), (255 * 1.203 / 1.351, "227"), (255 * 0.937 / 1.351, "177")]) and 188 * 1.351 < 255 < 189 * 1.351, says="(a) (135.1, 120.3, 93.7). (b) Green, column 2. (c) The quotients agree, because the columns are almost parallel. (d) (255, 255, 239); from 189 on. (e) Multiply all nine numbers by 0.740.")
    draw = ((1, F(4, 10), 0), (0, F(3, 10), 1))
    a(7, _apply(draw, (80, 40, 180)) == (96, 192) and _apply(draw, (-4, 10, -3)) == (0, 0) and _apply(draw, (14, 40, 38)) == _apply(draw, (30, 0, 50)) == (30, 50) and _len((0.4, 0.3)) == 0.5, says="(a) The columns are (1, 0), (0.4, 0.3), (0, 1), and the depth becomes 20 cm. (b) (96, 192). (c) All multiples of (−4, 10, −3). (d) (14, 40, 38). (e) The depth is lost.")
    h = math.sqrt(3) / 2
    wheels = ((-1, 0, 0.2), (0.5, -h, 0.2), (0.5, h, 0.2))
    cols = tuple(zip(*wheels))
    move = tuple(_dot(c, (0, 0.5, 0.5)) / _dot(c, c) for c in cols)
    a(8, all(abs(_dot(cols[i], cols[j])) < 1e-12 for i, j in ((0, 1), (0, 2), (1, 2))) and _all([(_dot(cols[0], cols[0]), "1.5"), (_dot(cols[1], cols[1]), "1.5"), (_dot(cols[2], cols[2]), "0.12"), (move[0], "0.33"), (move[2], "1.67"), (math.degrees(move[2]), "95"), (math.degrees(1.5), "86"), (move[0] / move[2], "0.20")]) and abs(move[1]) < 1e-12 and _near(_apply(wheels, (0, 0, 1.5)), (0.3, 0.3, 0.3), 1e-9), says="(a) (0, −0.866, 0.866); wheel 1 slides; for turning all equally fast. (b) The distance from the middle in metres; the direction of the wheel. (c) It turns on the spot with 1.5 rad/s. (d) The three formulas. (e) It moves to the right with 0.33 m/s and spins with 1.67 rad/s.")
    table = ((F(7, 10), F(2, 10), F(1, 10)), (F(3, 10), F(5, 10), F(2, 10)), (F(2, 10), F(2, 10), F(6, 10)))
    flip = tuple(zip(*table))
    a(9, _apply(table, (50, 30, 20)) == (43, 34, 28) and _apply(flip, (50, 30, 20)) == (48, 29, 23) and all(sum(c) == 1 for c in zip(*flip)) and _apply(table, (40, 40, 40)) == (40, 40, 40) != _apply(flip, (40, 40, 40)), says="(a) (43, 34, 28), and five umbrellas too many. (b) (48, 29, 23). (c) To 1, since no umbrella gets lost. (d) The average waiting time of somebody who borrows at A.")
    blur = lambda n: tuple(tuple(F(1, 3) if abs(i - j) < 2 else 0 for j in range(n)) for i in range(n))
    a(10, _apply(blur(5), (0, 0, 90, 0, 0)) == (0, 30, 30, 30, 0) and _apply(blur(5), (90, 90, 0, 0, 0)) == (60, 60, 30, 0, 0) and _apply(blur(5), (60,) * 5) == _apply(blur(5), (90, 30, 60, 90, 30)) == (40, 60, 60, 60, 40) and _apply(blur(5), (30, -30, 0, 30, -30)) == (0,) * 5 and [x for x in itertools.product(range(-3, 4), repeat=4) if not any(_apply(blur(4), x))] == [(0,) * 4], says="(a) The matrix above. (b) (0, 30, 30, 30, 0) and (60, 60, 30, 0, 0). (c) Both give (40, 60, 60, 60, 40). (d) It gives 0, so sharpening has no unique answer. (e) No, with four points only 0 gives 0.")
    d4 = ((0, 1, 0, 0), (0, 0, 2, 0), (0, 0, 0, 3), (0, 0, 0, 0))
    g = lambda x: math.exp(2 * x) * (2 * math.cos(3 * x) + 3 * math.sin(3 * x)) / 13
    a(11, _apply(d4, (5, -2, 0, 4)) == (-2, 0, 12, 0) and _apply(((2, 3), (-3, 2)), (F(2, 13), F(3, 13))) == (1, 0) and all(close((g(x + 1e-5) - g(x - 1e-5)) / 2e-5, math.exp(2 * x) * math.cos(3 * x), 1e-6) for x in (0, 0.4, 1.1)), says="(a) The matrix with 1, 2, 3 above the diagonal. (b) The constants; everything with x³. (c) A quarter turn with the clock, and four of them make a full turn. (d) Columns (2, −3) and (3, 2); $$\\tfrac{1}{13}e^{2x}(2\\cos 3x + 3\\sin 3x)$$.")
    for t in (10, 25, 70):
        c, s = math.cos(math.radians(2 * t)), math.sin(math.radians(2 * t))
        u = (math.cos(math.radians(t)), math.sin(math.radians(t)))
        assert _near(_apply(((c, s), (s, -c)), (3, 4)), _less(tuple(2 * _dot(u, (3, 4)) * v for v in u), (3, 4)), 1e-9)
    a(12, rounds_to(20 * math.tan(math.radians(2)), "0.70"), says="(a) The matrix above. (b) 2P − I. (c) At 50°; by 2°; 0.70 m. (d) Equal numbers on the diagonal mean a turn, opposite ones a mirror. (If both are 0, look at the two others.)")
    see = lambda x, y, z: (F(x) / z, F(y) / z)
    a(13, see(0, F(3, 2), 3) == see(0, 3, 6) == (0, F(1, 2)) and _all([(1.5 / 9, "0.167"), ((0.5 + 1.5 / 9) / 2, "0.333"), (1.5 / 6, "0.25")]) and _near(_apply(((1, 0, 0, 0), (0, 1, 0, -1.6), (0, 0, 1, 0)), (0.5, 2.2, 8, 1)), (0.5, 0.6, 8), 1e-9) and (0.5 / 8, round(0.6 / 8, 9)) == (0.0625, 0.075), says="(a) No, both are drawn at (0, 0.5). (b) On straight lines to (0, 0). (c) At $$(d_1/d_3, d_2/d_3)$$. (d) The middle does not stay the middle. (e) The matrix above; at (0.0625, 0.075).")

    a("paper (a)", close(0.4 - 0.5, -0.1) and close(-0.3 - 0.5, -0.8), says="(a) x runs from 0.4 − 0.5 = −0.1 to 0.9, and y from −0.8 to 0.2.")
    a("paper (d), (e)", close(2.4 * 0.25, 0.6) and rounds_to(sum(map(abs, _turn(30)[0])), "1.37"), says="For the turn in (c) the sum is 1.37.")
    square, wide = (_turn(90), (64, 32))
    pix = lambda x, y: tuple(p * k for p, k in zip(_apply(square, (x / 64, y / 32)), wide))
    a("paper (f)", _near(pix(64, 0), (0, 32), 1e-9) and _near(pix(0, 32), (-64, 0), 1e-9), says="The clock face becomes an ellipse, 4 times as wide as it is high.")


# ----- 12.5 matrix multiplication -----


def _times(*machines):
    """The matrix product of two or more matrices given as tuples of rows."""
    out = machines[-1]
    for m in reversed(machines[:-1]):
        assert len(m[0]) == len(out)
        out = tuple(tuple(_dot(row, col) for col in zip(*out)) for row in m)
    return out


def _flip(m):
    """The transpose."""
    return tuple(zip(*m))


def _power(m, n):
    """The n-th power of a square matrix, n at least 1."""
    return _times(*([m] * n))


@page(S + "matrix-multiplication/")
def _(a):
    B, A = ((4, 3, 6), (3, 4, 2), (3, 5, 0)), ((4, 6), (2, 8), (3, 10))
    BA = ((40, 108), (26, 70), (22, 58))
    a("the third table", _times(B, A) == BA and _apply(A, (30, 20)) == (240, 220, 290) and _apply(B, (240, 220, 290))[0] == _apply(BA, (30, 20))[0] == 3360, says="30 · 40 + 20 · 108 = 3,360 grams of cocoa ✓.")
    wide, quarter = ((2, 0), (0, 1)), ((0, -1), (1, 0))
    a("step 4", _times(quarter, wide) == ((0, -1), (2, 0)) and _times(wide, quarter) == ((0, -2), (1, 0)), says="$$SQ = \\begin{pmatrix} 0 & -2 \\\\ 1 & 0 \\end{pmatrix}$$")
    a("step 5", (1000**3 + 1000**2) / (2 * 1000**2) == 500.5, says="The second way is 500 times cheaper")
    a("step 6", _times(((0, 0), (0, 1)), ((1, 0), (0, 0))) == ((0, 0), (0, 0)), says="*A product can be 0 although no factor is 0.*")
    price = (3, F(1, 5), 2)
    pieces = _apply(_flip(B), price)
    a("step 7", pieces == (F(186, 10), F(198, 10), F(184, 10)) and _apply(_flip(A), pieces)[0] == _dot(price, (40, 26, 22)) == F(1692, 10) and _flip(BA) == _times(_flip(A), _flip(B)), says="4 · 18.6 + 2 · 19.8 + 3 · 18.4 = 169.2 cents ✓.")

    shift = lambda x, y: ((1, 0, x), (0, 1, y), (0, 0, 1))
    R = ((0, -1, 0), (1, 0, 0), (0, 0, 1))
    whole = _times(shift(200, 150), R, shift(-200, -150))
    a("example 1", _times(R, shift(-200, -150)) == ((0, -1, 150), (1, 0, -200), (0, 0, 1)) and whole == ((0, -1, 350), (1, 0, -50), (0, 0, 1)) and _apply(whole, (140, 110, 1)) == (240, 90, 1) and _apply(whole, (260, 190, 1)) == (160, 210, 1) and _apply(whole, (200, 150, 1)) == (200, 150, 1) and _apply(_times(shift(-200, -150), R, shift(200, 150)), (140, 110, 1)) == (-460, 190, 1), says="*The corner:* (−110 + 350, 140 − 50) = (240, 90).")
    huts = ((0, 1, 1, 0), (1, 0, 1, 0), (1, 1, 0, 1), (0, 0, 1, 0))
    walks = lambda n, i, j: sum(all(huts[p][q] for p, q in zip((i, *mid), (*mid, j))) for mid in itertools.product(range(4), repeat=n - 1))
    a("example 2", all(_power(huts, n)[i][j] == walks(n, i, j) for n in (2, 3) for i in range(4) for j in range(4)) and _power(huts, 2) == ((2, 1, 1, 1), (1, 2, 1, 1), (1, 1, 3, 0), (1, 1, 0, 1)) and _power(huts, 3)[2][3] == 3 and [_power(huts, 3)[i][i] for i in range(4)] == [2, 2, 2, 0], says="In two days: 0.")
    C = ((F(3, 2), F(-1, 2), 0), (F(-1, 10), F(13, 10), F(-1, 5)), (0, F(-3, 5), F(8, 5)))
    P = ((1, 0, 0), (F(3, 10), F(7, 10), 0), (0, F(1, 5), F(4, 5)))
    brick = (120, 40, 30)
    a("example 3", _apply(C, brick) == (160, 34, 24) and _near(_apply(_times(P, C), brick), (160, 71.8, 26)) and _apply(P, brick) == (120, 64, 32) and _near(_apply(_times(C, P), brick), (148, 64.8, 12.8)) and _apply(C, (100,) * 3) == _apply(P, (100,) * 3) == (100,) * 3 and _near(sum(_times(P, C), ()), (1.5, -0.5, 0, 0.38, 0.76, -0.14, -0.02, -0.22, 1.24)), says="0.38 · 120 + 0.76 · 40 − 0.14 · 30 = 71.8 ✓.")

    A, B, C = ((1, 2), (3, 0)), ((2, -1), (1, 4)), ((1, 0, 2), (-1, 3, 1))
    a(1, _times(A, B) == ((4, 7), (6, -3)) and _times(B, A) == ((-1, 4), (13, 2)) and _times(A, C) == ((-1, 6, 4), (3, 0, 6)) and _apply(A, _apply(B, (1, -1))) == (-3, 9) == _apply(_times(A, B), (1, -1)) and len(_times(_flip(C), A)) == 3 and len(_times(C, _flip(C))) == 2, says="(a), (c) see above. (b) AC (2 × 3), $$C^{\\mathsf T}A$$ (3 × 2) and $$CC^{\\mathsf T}$$ (2 × 2) exist. (d) (−3, 9).")
    K, Q, one = ((1, 0), (0, -1)), quarter, ((1, 0), (0, 1))
    a(2, _times(K, Q) == ((0, -1), (-1, 0)) and _times(Q, K) == ((0, 1), (1, 0)) and _power(K, 2) == one == _power(Q, 4) and _power(Q, 2) == ((-1, 0), (0, -1)) and 2027 % 4 == 3 and _power(Q, 3) == ((0, 1), (-1, 0)), says="(a) Mirrors on y = −x and on y = x. (b) I, −I, I. (c) A quarter turn with the clock. (d) For example Q and K.")
    drop = ((0, 1), (0, 0))
    a(3, _power(drop, 2) == ((0, 0), (0, 0)) and _times(K, Q) != _times(Q, K) and _times(Q, ((1, 0), (0, 0))) == ((0, 0), (1, 0)) and _flip(_times(((5, 2), (-1, 3)), ((4, 0), (7, 0))))[1] == (0, 0) and _times(((2, 0), (0, 5)), ((3, 0), (0, 7))) == _times(((3, 0), (0, 7)), ((2, 0), (0, 5))), says="(a) false, (b) false, (c) true, (d) false, (e) true.")
    A = ((1, 0), (2, -1), (2, 1))
    a(4, _times(_flip(A), A) == ((9, 0), (0, 2)) and _times(A, _flip(A)) == ((1, 2, 2), (2, 5, 3), (2, 3, 5)) and _times(A, ((2, 0), (0, 5))) == tuple((2 * p, 5 * q) for p, q in A), says="(a) see above. (b) Lengths 3 and √2, right angle. (c) By $$(BA)^{\\mathsf T} = A^{\\mathsf T}B^{\\mathsf T}$$. (d) Columns times 2 and 5; rows times 2 and 5.")
    a(5, 5 * 800 * 10 + 5 * 10 * 2000 == 140000 and 800 * 10 * 2000 + 5 * 800 * 2000 == 24000000 and 10 * 2000 + 800 * 10 + 5 * 800 == 32000 and rounds_to(24 / 0.14, "171"), says="(a) CBA; 2000 in, 5 out. (b) 140,000 and 24,000,000. (c) From right to left, 32,000. (d) The narrow place should stay narrow as long as possible.")
    rain = ((F(8, 10), F(3, 10), 0, F(1, 10)), (0, F(6, 10), F(5, 10), 0), (F(1, 10), 0, F(4, 10), F(7, 10)))
    lake = ((F(9, 10), F(5, 10), 0), (0, F(4, 10), F(8, 10)))
    value = _apply(_flip(rain), _apply(_flip(lake), (F(9, 10), F(4, 10))))
    a(6, _apply(rain, (100, 200, 50, 120)) == (152, 145, 114) and _apply(lake, (152, 145, 114)) == (F(2093, 10), F(1492, 10)) and value == (F(680, 1000), F(609, 1000), F(433, 1000), F(305, 1000)) and _dot(value, (100, 200, 50, 120)) == _dot((F(2093, 10), F(1492, 10)), (F(9, 10), F(4, 10))) == F(24805, 100), says="(a) 209.3 and 149.2 thousand cubic metres; 248,050 kWh. (b) 0.680, 0.609, 0.433, 0.305. (c) It agrees. (d) Valley 2. (e) Losses.")
    link = lambda deg, r: _times(_turn(deg)[0:0] + tuple((*row, 0) for row in _turn(deg)) + ((0, 0, 1),), shift(r, 0))
    shovel = lambda p, q: _apply(_times(link(p, 5), link(q, 3)), (0, 0, 1))
    a(7, rounds_to(shovel(60, -90)[0], "5.10") and rounds_to(shovel(60, -90)[1], "2.83") and rounds_to(_len(shovel(60, -90)[:2]), "5.83") and all(close(_len(shovel(p, q)[:2]) ** 2, 34 + 30 * math.cos(math.radians(q))) for p in (10, 60) for q in (-120, -80, 20)), says="(a) First the shift, then the turn. (b) The two formulas. (c) (5.10, 2.83). (d) $$\\sqrt{34 + 30\\cos\\beta}$$; only on β; 5.83 m. (e) $$M_1$$.")
    X, Z = ((1, 0, 0), (0, 0, -1), (0, 1, 0)), ((0, -1, 0), (1, 0, 0), (0, 0, 1))
    c, s = math.cos(math.radians(1)), math.sin(math.radians(1))
    x1, z1 = ((1, 0, 0), (0, c, -s), (0, s, c)), ((c, -s, 0), (s, c, 0), (0, 0, 1))
    a(8, _times(Z, X) == ((0, 0, 1), (1, 0, 0), (0, 1, 0)) and _times(X, Z) == ((0, -1, 0), (0, 0, -1), (1, 0, 0)) and _power(_times(Z, X), 3) == ((1, 0, 0), (0, 1, 0), (0, 0, 1)) and rounds_to(_times(z1, x1)[0][2], "0.0003") and _times(x1, z1)[0][2] == 0, says="(a) To the right; towards you. (b) see above. (c) It lies as at the start. (d) sin²δ against 0, for 1° a difference of 0.0003.")
    old, turn = ((3, 0), (0, 1)), ((0, 1), (-1, 0))
    a(9, _times(((1, 2),), old, turn) == ((-2, 3),) and _apply(_times(_flip(turn), _flip(old)), (1, 2)) == (-2, 3) and _apply(_times(old, turn), (1, 2)) == (6, -1) and _len((3, 2)) == _len((-2, 3)) != _len((6, -1)), says="(a) S. (b) $$R^{\\mathsf T}S^{\\mathsf T}$$. (c) (−2, 3) in both; the student gets (6, −1). (d) XW.")
    T = ((1, 1, 0), (1, 0, 0), (1, 1, 1), (0, 1, 1))
    a(10, _times(_flip(T), T) == ((3, 2, 1), (2, 3, 2), (1, 2, 2)) and _times(T, _flip(T))[0] == (2, 1, 2, 1) and sum(map(sum, T)) == 8, says="(a) The matrix above. (b) Common species of two places; (2, 1, 2, 1). (c) The first holds in the data (2 of 2), the second does not (2 of 3). (d) It suggests goods; together does not mean because.")
    mirror = lambda t: ((math.cos(math.radians(2 * t)), math.sin(math.radians(2 * t))), (math.sin(math.radians(2 * t)), -math.cos(math.radians(2 * t))))
    a(11, all(_near(sum(_times(mirror(t), mirror(u)), ()), sum(_turn(2 * (t - u)), ()), 1e-9) for t, u in ((90, 0), (117, 27), (70, 25), (33, 33), (10, 80))) and _near(sum(_turn(180), ()), (-1, 0, 0, -1), 1e-9), says="(a) A turn by 2(θ − φ). (b) Back where it came from; no. (c) The direction does not change. (d) By 90°; errors of the mounting cancel. (e) No, except at 90° and for parallel mirrors.")
    net = lambda x: max(x, 0) + max(-x, 0)
    W1, W2, b1, b2 = ((2, 1), (1, -1)), ((1, 3), (0, -1)), (4, -2), (1, 5)
    two = lambda x: _mix((1, 1), (_apply(W2, _mix((1, 1), (_apply(W1, x), b1))), b2))
    one_layer = lambda x: _mix((1, 1), (_apply(_times(W2, W1), x), _mix((1, 1), (_apply(W2, b1), b2))))
    a(12, all(net(x) == abs(x) for x in range(-5, 6)) and all(two(x) == one_layer(x) for x in ((0, 0), (3, -1), (-2, 7))), says="(a) $$W_2W_1$$ and $$W_2\\mathbf b_1 + \\mathbf b_2$$. (b) It equals one layer. (c) $$\\lvert x\\rvert$$ with the kink, 0 without. (d) A line has no corner. (e) diag(1, 0) or diag(0, 1), depending on x.")
    G, fib = ((1, 1), (1, 0)), [0, 1]
    while len(fib) < 40:
        fib.append(fib[-1] + fib[-2])
    a(13, all(_power(G, n) == ((fib[n + 1], fib[n]), (fib[n], fib[n - 1])) for n in range(1, 30)) and fib[12] == 144 and all(fib[2 * n] == fib[n] * (fib[n + 1] + fib[n - 1]) and fib[2 * n + 1] == fib[n + 1] ** 2 + fib[n] ** 2 for n in range(1, 19)) and 64 + 32 + 4 == 100, says="(a) The matrix above. (b) By induction. (c) 144. (d) 8. (e) $$F_{2n} = F_n(F_{n+1} + F_{n-1})$$ and $$F_{2n+1} = F_{n+1}^2 + F_n^2$$.")

    q, k, v = ((1, 1), (2, 0), (0, 1)), ((1, 2), (0, 1), (2, 0)), ((1, 0), (0, 2), (3, 1))
    weights, small = _times(q, _flip(k)), _times(_flip(k), v)
    a("paper (a)", weights == ((3, 1, 2), (2, 0, 4), (2, 1, 0)) and small == ((7, 2), (2, 2)) and _times(weights, v) == _times(q, small) == ((9, 4), (14, 4), (2, 2)), says="Then (1, 1) times S is (9, 4), (2, 0) times S is (14, 4), and (0, 1) times S is (2, 2) ✓.")
    a("paper (b), (c)", [sum(w) for w in weights] == [_dot(r, (3, 3)) for r in q] and rounds_to(F(4, 6), "0.67") and _times(_flip((*k, (1, 1))), (*v, (2, 2))) == ((9, 4), (4, 4)), says="S becomes the table with the rows (9, 4) and (4, 4), and z becomes (4, 4).")
    a("paper (d), (e)", 784 / 32 == 24.5 and 3072 / 32 == 96 and _all([(300.1 / 61.3, "4.9"), (70.4 / 61.3, "1.15")]) and 3072**2 > 9 * 10**6, says="24.5 for N = 784, and 96 for N = 3072.")


# ----- 12.6 solving Ax = b -----


def _steps(rows):
    """The staircase form with every pivot 1 and its column cleared, and the pivot columns."""
    m = [[F(v) for v in row] for row in rows]
    top, pivots = 0, []
    for c in range(len(m[0]) - 1):
        i = next((i for i in range(top, len(m)) if m[i][c] != 0), None)
        if i is None:
            continue
        m[top], m[i] = m[i], m[top]
        m[top] = [v / m[top][c] for v in m[top]]
        m = [row if j == top else [p - row[c] * q for p, q in zip(row, m[top])] for j, row in enumerate(m)]
        pivots.append(c)
        top += 1
    return m, pivots


def _family(rows):
    """One solution and the free directions of an augmented matrix, or None."""
    m, pivots = _steps(rows)
    n = len(rows[0]) - 1
    if any(row[-1] != 0 and not any(row[:-1]) for row in m):
        return None
    at = {c: m[r] for r, c in enumerate(pivots)}
    one = tuple(at[c][-1] if c in at else F(0) for c in range(n))
    ways = [tuple(-at[c][k] if c in at else F(int(c == k)) for c in range(n)) for k in range(n) if k not in at]
    return one, ways


def _tag(rows, b):
    """The augmented matrix."""
    return [(*row, v) for row, v in zip(rows, b)]


@page(S + "solving-linear-systems/")
def _(a):
    slips = [(1, 2, 1, 75), (2, 5, 3, 182)]
    a("the slips", _family([*slips, (1, 4, 4, 153)]) == ((25, 18, 14), []) and _apply(((1, 2, 1), (2, 5, 3), (1, 4, 4)), (25, 18, 14)) == (75, 182, 153), says="*A sack weighs 25 kilograms, a box 18, a bucket 14.*")
    a("the family", _family([*slips, (1, 3, 2, 107)]) == ((11, 32, 0), [(1, -1, 1)]) and _family([*slips, (1, 3, 2, 110)]) is None and 182 - 75 == 107, says="x + y = 11 + z + 32 − z = 43.")
    a("the work", all(sum((n - k) ** 2 for k in range(1, n)) == (n - 1) * n * (2 * n - 1) // 6 for n in range(1, 30)) and rounds_to(1000**3 / 3 / 1e6, "333"), says="for a thousand about 330 million")
    a("LU", _times(((1, 0, 0), (2, 1, 0), (1, 2, 1)), ((1, 2, 1), (0, 1, 1), (0, 0, 1))) == ((1, 2, 1), (2, 5, 3), (1, 4, 4)), says="This is called the **LU decomposition**")

    volts = (F(25, 2), F(116, 10))
    a("example 1", _family([(1, 1, -1, 0), (F(1, 10), 0, 4, volts[0]), (0, F(1, 5), 4, volts[1])]) == ((5, -2, 3), []) and 61 * 3 == 183, says="$$I_3 = 183/61 = 3$$. Then $$-I_2 + 123 = 125$$, so $$I_2 = -2$$. Then $$I_1 = 3 + 2 = 5$$.")
    corner = ((1, 0, 0, -1), (-1, 1, 0, 0), (0, -1, 1, 0), (0, 0, -1, 1))
    a("example 2", _family(_tag(corner, (200, -120, 150, -230))) == ((200, 80, 230, 0), [(1, 1, 1, 1)]) and _family(_tag(corner, (200, -140, 150, -230))) is None and 200 - 140 + 150 - 230 == -20, says="*at least* 200, 80, 230 and 0 cars")
    glaze = ((70, 40, 60), (20, 30, 23), (10, 30, 17))
    third = tuple(F(2 * p + q, 3) for p, q, _ in glaze)
    s = F(16, 30)
    a("example 3", _family(_tag(glaze, (56, 24, 20))) == ((F(-4, 5), F(-1, 5), 2), []) and _family(_tag(glaze, (54, 26, 20))) == ((F(9, 5), F(6, 5), -2), []) and _all([(third[1], "23.33"), (third[2], "16.67"), (F(-59, 10) + F(17, 3) * F(11, 10), "0.3333"), (F(-84, 10) + F(17, 3) * F(16, 10), "0.6667"), (30 - 10 * s, "24.7"), (30 - 20 * s, "19.3"), (s, "0.533")]) and third[0] == 60 and len(_steps([(p, q, r, 0) for (p, q, _), r in zip(glaze, third)])[1]) == 2, says="x = −0.8, y = −0.2, z = 2.")

    base = [(1, -1, 2, 3), (2, 1, 1, 9)]
    a(1, _family([*base, (3, 3, -1, 16)]) == ((5, 0, -1), []) and _family([*base, (3, 3, 0, 15)]) == ((4, 1, 0), [(-1, 1, 1)]) and _family([*base, (3, 3, 0, 17)]) is None and _family([(0, 2, 1, 7), (1, 1, 1, 6), (3, 1, -1, 2)]) == ((1, 2, 3), []), says="(a) (5, 0, −1). (b) (4 − z, 1 + z, z) for every z. (c) none. (d) (1, 2, 3).")
    a(2, _family([(1, 2, 0, 4), (0, 0, 1, 3), (0, 0, 0, 0)]) == ((4, 0, 3), [(-2, 1, 0)]) and _family([(1, 2, 0, 4), (0, 0, 1, 3), (0, 0, 0, 1)]) is None and _family([(2, 1, 8), (0, 3, 6), (0, 0, 0), (0, 0, 0)]) == ((3, 2), []) and _family([(1, 0, 2, -1, 5), (0, 1, -3, 4, 1)]) == ((5, 1, 0, 0), [(-2, 3, 1, 0), (1, -4, 0, 1)]), says="(a) (4 − 2y, y, 3), infinitely many. (b) none. (c) one, (3, 2). (d) (5 − 2z + w, 1 + 3z − 4w, z, w), infinitely many.")
    hang = lambda k, m: _family([(1, 1, 1, 2), (1, 2, 3, 5), (1, 3, k, m)])
    a(3, hang(5, 8) == ((-1, 3, 0), [(1, -2, 1)]) and hang(5, 9) is None and hang(6, 9) == ((0, 1, 1), []) and hang(F(501, 100), F(803, 100)) == ((2, -3, 3), []) and hang(F(501, 100), F(802, 100))[0][2] == 2 and hang(F(501, 100), F(797, 100))[0][2] == -3, says="(a) One if k ≠ 5, none if k = 5 and m ≠ 8, infinitely many if k = 5 and m = 8. (b) (−1 + z, 3 − 2z, z). (c) (0, 1, 1) and (2, −3, 3).")
    a(4, _family([(1, 1, 1, 1, 1), (1, 1, 1, 1, 2), (1, 0, 0, 0, 3)]) is None and _family([(1, 0, 2), (0, 1, 3), (0, 0, 0)]) == ((2, 3), []) and _family([(1, 0, 2), (0, 1, 3), (0, 0, 1)]) is None, says="(a) false, (b) false, (c) true, (d) false, (e) true.")
    A = ((1, 2), (3, 1), (1, -3))
    a(5, _family(_tag(A, (4, 7, -1))) == ((2, 1), []) and _family(_tag(A, (1, 1, 1))) is None and all((_family(_tag(A, b)) is not None) == (2 * b[0] - b[1] + b[2] == 0) for b in itertools.product(range(-2, 3), repeat=3)), says="(a) Yes, with the input (2, 1). No. (b) $$2b_1 - b_2 + b_3 = 0$$. (c) A plane through 0.")
    atoms = [(2, 2, -2, 0, 0), (4, 0, 0, -2, 0), (0, 4, 0, -1, 0)]
    a(6, _family(atoms)[1] == [(F(1, 2), F(1, 4), F(3, 4), 1)] and rounds_to(100 * 92.01 / 64.10, "143.5") and _family([*atoms, (32, 92, -28, -18, 0)])[1] == [(F(1, 2), F(1, 4), F(3, 4), 1)], says="(a) 2a + 2b = 2c, 4a = 2d, 4b = d. (b) Every multiple of (2, 1, 3, 4). (c) 143.5 kg. (d) A row 0 = 0.")
    rays = [(1, 1, 0, 0, 7), (0, 0, 1, 1, 9), (1, 0, 1, 0, 6), (0, 1, 0, 1, 10)]
    three = [tuple(int(k // 3 == r) for k in range(9)) + (0,) for r in range(3)] + [tuple(int(k % 3 == c) for k in range(9)) + (0,) for c in range(3)]
    a(7, _family(rays) == ((-3, 10, 9, 0), [(1, -1, -1, 1)]) and _mix((1, 3), ((-3, 10, 9, 0), (1, -1, -1, 1))) == (0, 7, 6, 3) and _family([*rays, (1, 0, 0, 1, 5)]) == ((1, 6, 5, 4), []) and len(_family([*rays, (0, 1, 1, 0, 11)])[1]) == 0 and len(_family(three)[1]) == 4 and 512**2 == 262144, says="(a) (t, 7 − t, 6 − t, 3 + t); the pattern (1, −1, −1, 1). (b) t from 0 to 6; d − a = 3 and b − c = 1. (c) (1, 6, 5, 4); yes. (d) At least 4. (e) Many directions are needed.")
    heat = [(4, -1, -1, 0, 100), (-1, 4, 0, -1, 120), (-1, 0, 4, -1, 20), (0, -1, -1, 4, 40)]
    exact, _none = _family(heat)
    t, rounds = (F(0),) * 4, []
    for _k in range(12):
        t = ((100 + t[1] + t[2]) / 4, (120 + t[0] + t[3]) / 4, (20 + t[0] + t[3]) / 4, (40 + t[1] + t[2]) / 4)
        rounds.append(t)
    miss = [max(abs(p - q) for p, q in zip(exact, r)) for r in rounds]
    a(8, exact == (F(85, 2), F(95, 2), F(45, 2), F(55, 2)) and rounds[2] == (F(305, 8), F(345, 8), F(145, 8), F(185, 8)) and all(p == 2 * q for p, q in zip(miss, miss[1:])) and miss[11] < F(1, 100) < miss[10], says="(b) 42.5, 47.5, 22.5 and 27.5 °C. (c) The error halves. (d) 12. (e) The matrix is almost empty, and the method of (c) leaves it so.")
    a(9, _family([(1, 1, 5), (1, -1, 1)]) == ((3, 2), []) and _family([(2, 0, 6), (2, 0, 6)]) == ((3, 0), [(0, 1)]) and _family([(1, 1, 5), (0, 2, 4)]) == _family([(1, 1, 5), (-1, -5, -13)]) == ((3, 2), []), says="(a) (3, 2); both rows became the same. (b) First and second yes, third no, fourth only for k ≠ 1. (c) All rows below the pivot row.")
    lamp = ((6, 2, 2), (3, 7, 1), (0, 1, 9))
    a(10, _apply(lamp, (1, 1, 1)) == (10, 11, 10) and _family(_tag(lamp, (F(3, 2), F(27, 4), F(11, 2)))) == ((F(-1, 4), 1, F(1, 2)), []) and _apply(lamp, (0, 1, F(1, 2))) == (3, F(15, 2), F(11, 2)), says="(a) (1, 1, 1) and (0.5, 0.5, 0.5). (b) (−0.25, 1, 0.5). (c) The colour cannot be made; with red at 0 it is (3, 7.5, 5.5). (d) A family with one free number, to save power for example.")
    a(11, _all([(1e9 / 3e10, "0.03"), (1e15 / 3e10 / 3600, "9"), (1e18 / 3e10 / 86400 / 365, "1.1"), (200 * 1e12 / 3e10 / 3600, "1.9"), (1e12 / 3e10 + 200 * 1e8 / 1e10, "35")]) and 5e6 / 1e10 < 1e-3, says="(a) 0.03 s, about 9 hours, about a year. (b) Almost 2 hours against 35 seconds. (c) About 5n, for a million points less than a millisecond.")

    def tiny(first, second):
        """Two equations, every single result rounded to three significant digits."""
        r = lambda v: float(f"{v:.3g}")
        (p, q, e), (c, d, g) = first, second
        k = r(c / p)
        y = r(r(g - r(k * e)) / r(d - r(k * q)))
        return r(r(e - r(q * y)) / p), y

    one, two = (0.0004, 1.2, 2.4), (1.5, 1.4, 5.8)
    x, y = _family([(F(4, 10000), F(12, 10), F(24, 10)), (F(15, 10), F(14, 10), F(58, 10))])[0]
    a(12, tiny(one, two) == (0, 2) == tiny((40, 120000, 240000), two) and tiny(two, one) == (2, 2) and rounds_to(x, "2.0006") and rounds_to(y, "1.9993"), says="(a) (0, 2). (b) (2, 2). (c) (2.0006, 1.9993). (d) When 1.4 and 5.8 were added to numbers in the thousands. (e) No.")
    press = lambda n, x: tuple(sum(x[j] for j in range(max(0, i - 1), min(n, i + 2))) % 2 for i in range(n))
    goals = lambda n: [press(n, x) for x in itertools.product((0, 1), repeat=n)]
    a(13, [x for x in itertools.product((0, 1), repeat=3) if press(3, x) == (1, 1, 1)] == [(0, 1, 0)] and len(set(goals(3))) == 8 and set(goals(2)) == {(0, 0), (1, 1)} and press(5, (1, 1, 0, 1, 1)) == (0,) * 5 and set(goals(5)) == {b for b in itertools.product((0, 1), repeat=5) if (b[0] + b[1] + b[3] + b[4]) % 2 == 0} and len(set(goals(5))) == 16, says="(b) Press the middle one. (c) Yes. (d) Both on or both off. (e) Two solutions or none; the number of lit lamps among 1, 2, 4 and 5 must be even.")

    file = [x for x in itertools.product((0, 1), repeat=3) if (x[0], sum(x) % 2, (x[1] + x[2]) % 2, (x[0] + x[1]) % 2) == (1, 0, 1, 1)]
    stuck = [x for x in itertools.product((0, 1), repeat=3) if ((x[0] + x[1]) % 2, (x[1] + x[2]) % 2, sum(x) % 2) == (1, 1, 0)]
    a("paper (a), (b)", file == stuck == [(1, 0, 1)], says="The file is 1, 0, 1.")
    good = lambda k, more=0: math.prod(1 - 2.0 ** -(i + more) for i in range(1, k + 1))
    a("paper (c)", F(7 * 6 * 4, 512) == F(21, 64) and _all([(F(21, 64), "0.328"), (good(11), "0.289"), (good(60), "0.289"), (1 - good(60), "0.711")]), says="7 · 6 · 4/512 = 0.328")
    a("paper (d), (e)", all(1 - good(50, e) <= 2.0**-e for e in range(20)) and 2.0**-20 < 1e-6 < 2.0**-19 and 2.0**-10 < 1e-3 and rounds_to(10 * math.log(1e6), "138") and 2.0**-7 < 0.01 < 2.0**-6 and 1 - 0.999**10000 > 0.9999, says="10,000 · ln(1,000,000) = 138,000 plain pieces.")


# ----- 12.7 the inverse -----


def _unit(n):
    """The identity matrix."""
    return tuple(tuple(F(int(i == j)) for j in range(n)) for i in range(n))


def _inverse(rows):
    """The inverse, column by column, or None."""
    n = len(rows)
    got = [_family(_tag(rows, e)) for e in _unit(n)]
    if any(g is None or g[1] for g in got):
        return None
    return tuple(zip(*(g[0] for g in got)))


def _scale(c, rows):
    """c times a matrix."""
    return tuple(tuple(c * v for v in row) for row in rows)


def _plus(*many):
    """The sum of matrices."""
    return tuple(tuple(sum(v) for v in zip(*rows)) for rows in zip(*many))


@page(S + "the-inverse/")
def _(a):
    half = F(1, 2)
    M = ((1, half), (F(2, 5), 1))
    back = ((F(5, 4), F(-5, 8)), (F(-1, 2), F(5, 4)))
    a("microphones", _inverse(M) == back and _apply(M, (6, 4)) == (8, F(32, 5)) and _apply(back, (8, F(32, 5))) == (6, 4), says="v = 10 − 4 = 6 and g = −4 + 8 = 4 ✓")
    a("the same place", _inverse(((1, half), (1, half))) is None and 6 + half * 4 == 7 + half * 2 == 8 and _apply(((1, half), (1, half)), (1, -2)) == (0, 0), says="Voice 6 and guitar 4 sound at both microphones like voice 7 and guitar 2.")
    near = _inverse(((1, F(9, 10)), (F(9, 10), 1)))
    a("almost singular", _all([(near[0][0], "5.26"), (near[0][1], "-4.74"), (F(1, 10) * (near[0][0] - near[0][1]), "1.0")]), says="In the voice this becomes up to 5.26 · 0.1 + 4.74 · 0.1 = 1.0.")

    barrels = ((2, 1, 0), (0, 1, 1), (1, 0, 1))
    card = _scale(F(1, 3), ((1, -1, 1), (1, 2, -2), (-1, 1, 2)))
    a("example 1", _inverse(barrels) == card and _apply(card, (11, 8, 9)) == (4, 3, 5) and _apply(card, (12, 3, 3)) == (4, 4, -1), says="For (12, 3, 3) the card says 4, 4 and −1 litres.")
    A = ((F(1, 10), half), (F(1, 5), 0))
    whole = _inverse(_plus(_unit(2), _scale(-1, A)))
    worn = _inverse(_plus(_unit(2), _scale(-1, ((F(3, 5), F(9, 10)), (F(4, 5), 0)))))
    a("example 2", whole == ((F(5, 4), F(5, 8)), (F(1, 4), F(9, 8))) and _apply(whole, (40, 24)) == (65, 37) and _apply(whole, (0, 4)) == (F(5, 2), F(9, 2)) and _plus(_unit(2), A, _times(A, A)) == ((F(121, 100), F(55, 100)), (F(22, 100), F(11, 10))) and worn == ((F(-25, 8), F(-45, 16)), (F(-5, 2), F(-5, 4))), says="Production: 50 + 15 = 65 units of electricity and 10 + 27 = 37 units of water.")
    dark = lambda n: n[1] / math.hypot(*n)
    a("example 3", _dot((6, 1), (-3, 2)) == -16 and _dot((6, 1), (-1, 6)) == 0 and _apply(_inverse(((3, 0), (0, 1))), (-1, 2)) == (F(-1, 3), 2) and dark((-3, 2)) < dark((-1, 2)) < dark((-1, 6)), says="(6, 1) · (−3, 2) = −18 + 2 = −16")

    one, two, three = ((3, 1), (5, 2)), ((2, 4), (1, 2)), ((4, 3), (2, 1))
    a(1, _inverse(one) == ((2, -1), (-5, 3)) and _apply(_inverse(one), (4, 7)) == (1, 1) and _apply(_inverse(one), (1, 0)) == (2, -5) and _inverse(two) is None and _apply(two, (1, 1)) == _apply(two, (3, 0)) == (6, 3) and _inverse(three) == ((-half, F(3, 2)), (1, -2)), says="(a) See above; B has none. (b) (1, 1) and (2, −5). (c) For example (1, 1) and (3, 0).")
    pairs = [(((0, -1), (1, 0)), ((0, 1), (-1, 0))), (((1, 3), (0, 1)), ((1, -3), (0, 1))), (((0, 1), (1, 0)), ((0, 1), (1, 0))), (((4, 0), (0, -2)), ((F(1, 4), 0), (0, -half))), (((1, 0, 5), (0, 1, -2), (0, 0, 1)), ((1, 0, -5), (0, 1, 2), (0, 0, 1))), (((3, -4), (4, 3)), ((F(3, 25), F(4, 25)), (F(-4, 25), F(3, 25))))]
    a(2, all(_inverse(p) == q for p, q in pairs), says="(a) the transpose, (b) with −3, (c) itself, (d) diag(1/4, −1/2), (e) shift by (−5, 2), (f) the transpose over 25.")
    G = ((1, 1), (1, 0))
    a(3, _inverse(_plus(_unit(2), _unit(2))) == _scale(half, _unit(2)) and _times(G, G) == _plus(G, _unit(2)) and _inverse(G) == _plus(G, _scale(-1, _unit(2))) == ((0, 1), (1, -1)) and any(v.denominator > 1 for row in _inverse(three) for v in row), says="(a) false, (b) true, (c) true, (d) true, (e) false.")
    slips = ((1, 2, 1), (2, 5, 3), (1, 4, 4))
    undo = ((8, -4, 1), (-5, 3, -1), (3, -2, 1))
    a(4, _inverse(slips) == undo and _apply(undo, (75, 182, 154)) == (26, 17, 15) and F(1, 4) * 13 == F(13, 4) and 25 - 3.25 == 21.75 and 25 + 3.25 == 28.25, says='(a) See above. (b) (+1, −1, +1). (c) 3.25 kg. (d) Say "between 21.75 and 28.25".')
    A, B = ((1, 1), (0, 1)), ((1, 0), (2, 1))
    X = _times(_inverse(A), B)
    a(5, X == ((-1, -1), (2, 1)) and _times(X, A) == ((-1, -2), (2, 3)) != B and _times(B, _inverse(A)) == ((1, -1), (2, -1)) and _times(_times(B, _inverse(A)), A) == B, says="(a) $$A^{-1}B$$, $$BA^{-1}$$, $$A^{-1}CB^{-1}$$, $$(A + I)^{-1}B$$. (b) The inverse is on the wrong side; multiply X by A as a test.")

    A, t = ((6, 8), (8, -6)), (50, 400)
    film = lambda p: tuple(u + v for u, v in zip(_apply(A, p), t))
    a(6, film((10, 20)) == (270, 360) and _times(A, A) == _scale(100, _unit(2)) and film((12, 31)) == (370, 310) and _less(_apply(_inverse(A), (370, 310)), t) == (-3, -389), says="(a) (270, 360). (b) A² = 100 I, so the inverse is A/100. (c) (12, 31). (d) (−3, −389); the shift must be undone first. (e) To 0.3 m.")
    BT = _apply(_inverse(((1, F(1, 10)), (F(2, 5), 1))), (F(1, 10), F(2, 5)))
    rounds, tax = [], F(0)
    for _k in range(5):
        bonus = F(1, 10) * (160000 - tax)
        tax = F(2, 5) * (160000 - bonus)
        rounds.append((bonus, tax))
    change = [max(abs(p - q) for p, q in zip(u, v)) for u, v in zip(rounds, rounds[1:])]
    a(7, BT == (F(1, 16), F(3, 8)) and _scale(160000, (BT,)) == ((10000, 60000),) and rounds[2] == (F(100096, 10), F(5999616, 100)) and change[2] > 1 > change[3] and all((u[0] - 10000) == F(1, 25) * (w[0] - 10000) for u, w in zip(rounds[1:], rounds)), says="(b) B = 0.0625P, T = 0.375P. (c) 10,000 and 60,000. (d) About four rounds; each multiplies the error by 0.04.")
    close_by, apart = ((F(80, 100), F(70, 100)), (F(70, 100), F(69, 100))), ((F(20, 100), F(60, 100)), (F(60, 100), F(10, 100)))
    r1, o1 = _apply(_inverse(close_by), (F(151, 100), F(139, 100)))
    r2, o2 = _apply(_inverse(apart), (F(81, 100), F(70, 100)))
    a(8, _apply(close_by, (1, 1)) == (F(3, 2), F(139, 100)) and _apply(apart, (1, 1)) == (F(4, 5), F(7, 10)) and _all([(r1, "1.11"), (o1, "0.89"), (r2, "0.997"), (o2, "1.018"), (_inverse(close_by)[0][0], "11.13"), (_inverse(close_by)[0][1], "-11.29"), (_inverse(close_by)[1][1], "12.90")]), says="(a) Numbers of 11 to 13 in the inverse. (b) 1.11 and 0.89. (c) 0.997 and 1.018. (d) Where the two differ most.")
    blur = lambda n: tuple(tuple(F(int(abs(i - j) <= 1), 3) for j in range(n)) for i in range(n))
    sharp = _scale(3, ((1, 0, -1, 1), (0, 0, 1, -1), (-1, 1, 0, 0), (1, -1, 0, 1)))
    a(9, _inverse(blur(4)) == sharp and _apply(sharp, (40, 60, 90, 50)) == (0, 120, 60, 90) and _apply(sharp, (40, 61, 90, 50)) == (0, 120, 63, 87) and _apply(blur(5), (1, -1, 0, 1, -1)) == (0,) * 5 and [n for n in range(2, 12) if _inverse(blur(n)) is None] == [2, 5, 8, 11], says="(b) (0, 120, 60, 90). (c) (0, 120, 63, 87). (d) Its invisible pattern. (e) Lost is lost.")
    gap, lens = lambda d: ((1, d), (0, 1)), lambda f: ((1, 0), (F(-1, f), 1))
    way = _times(gap(60), lens(50), gap(300))
    a(10, way == ((F(-1, 5), 0), (F(-1, 50), -5)) and F(1, 300) + F(1, 60) == F(1, 50) and _apply(way, (40, 0))[0] == -8 and _apply(_inverse(way), (-8, F(1, 50))) == (40, F(-164, 1000)) and all(_times(gap(b), lens(f), gap(c)) == ((1 - F(b, f), c + b - F(c * b, f)), (F(-1, f), 1 - F(c, f))) for b, f, c in ((3, 7, 11), (5, 2, 9))), says="(c) The upper right one; 1/a + 1/b = 1/f. (d) 60 mm; 8 mm, upside down. (e) From the height 40 mm, with the slope −0.164.")

    A = ((1, 0), (0, 1), (1, 1))
    best = _scale(F(1, 3), ((2, -1, 1), (-1, 2, 1)))
    a(11, all(_times(X, A) == _unit(2) for X in (((1, 0, 0), (0, 1, 0)), ((0, -1, 1), (0, 1, 0)), best)) and _family(_tag(A, (1, 1, 1))) is None and _all([(F(3, 10) * F(4, 3), "0.4"), (0.3 * math.sqrt(6) / 3, "0.245")]), says="(a) For example rows (1, 0, 0), (0, 1, 0), and rows (0, −1, 1), (0, 1, 0). (b) A does not reach every list. (d) 0.4 against 0.3 in the worst case, 0.245 against 0.3 for independent noises.")
    A = ((0, 0, 0), (3, 0, 0), (6, 4, 0))
    total = _plus(_unit(3), A, _times(A, A))
    a(12, _times(A, A, A) == _scale(0, _unit(3)) and total == ((1, 0, 0), (3, 1, 0), (18, 4, 1)) == _inverse(_plus(_unit(3), _scale(-1, A))) and _apply(total, (10, 5, 20)) == (10, 35, 220) and 35 * 4 + 10 * 6 + 20 == 220, says="(a) $$I - A^{n+1}$$. (b) $$(I - A)^{-1}$$ is the sum. (c) A wheel has no parts. (d) 10, 35 and 220.")
    more = ((3, 1, 0), (0, 1, 1), (1, 0, 1))
    u = tuple(row[0] for row in card)
    s = card[0][0]
    rule = tuple(tuple(card[i][j] - u[i] * card[0][j] / (1 + s) for j in range(3)) for i in range(3))
    a(13, rule == _inverse(more) == _scale(F(1, 4), ((1, -1, 1), (1, 3, -3), (-1, 1, 3))) and _inverse(((-1, 1, 0), (0, 1, 1), (1, 0, 1))) is None and 1000**3 // (3 * 1000**2) == 333, says="(a) A table; a number; $$\\mathbf u = \\mathbf v = \\mathbf e_1$$. (c) The card above. (d) 3n² against n³. (e) The new matrix is singular.")

    hill = "kpcoharngzeysmwflviqduxbtj"
    code = lambda m, v: tuple(x % 26 for x in _apply(m, v))
    T = ((11, 0, 3), (9, 22, 0), (6, 7, 11))
    word = [hill.index(c) for c in "mississippik"]
    a("paper (a)", "".join(hill[x] for k in range(0, 12, 3) for x in code(T, word[k : k + 3])) == "bqtseiaepyfc" and _apply(T, (13, 18, 12)) == (179, 513, 336) and code(T, (13, 18, 12)) == (23, 19, 24), says="That is \"bqt\", as in the paper.")
    K, L = ((5, 2), (3, 7)), ((11, 8), (25, 19))
    mod = lambda m: tuple(tuple(x % 26 for x in row) for row in m)
    P, C = ((13, 14), (14, 13)), ((15, 18), (7, 3))
    a("paper (b), (c)", mod(_times(L, K)) == mod(_times(P, P)) == _unit(2) and mod(_times(K, P)) == C and mod(_times(L, C)) == P and mod(_times(C, P)) == K and "phsd" == "".join(chr(97 + x) for x in (15, 7, 18, 3)), says="The word is a gift: 13² + 14² = 365 = 1, and 2 · 13 · 14 = 364 = 0.")
    a("paper (d), (e)", 26**5 == 11881376 and 26**3 == 17576 and [word[k] for k in (1, 4, 7, 10)] == [18] * 4 and [x for x in range(26) if math.gcd(x, 26) == 1] == [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25], says="there are almost twelve million blocks")
    keys = sum(1 for p, q, r, s in itertools.product(range(26), repeat=4) if math.gcd(p * s - q * r, 26) == 1)
    a("read closely", (4 - 169) % 26 == 17 and math.gcd(17, 26) == 1 and math.gcd(2, 26) > 1 and math.gcd(13, 26) > 1 and keys == 157248, says="The determinant is 4 − 169 = −165 = 17")


# ----- 12.8 determinants -----


def _det(rows):
    """The determinant, by crossing out along the first row."""
    if not rows:
        return 1
    return sum((-1) ** k * x * _det([(*row[:k], *row[k + 1 :]) for row in rows[1:]]) for k, x in enumerate(rows[0]))


@page(S + "determinants/")
def _(a):
    pressed = ((F(13, 10), F(3, 10)), (F(1, 5), F(11, 10)))
    slid = F(11, 10) - F(3, 13) * F(1, 5)
    a("the press", _det(pressed) == F(137, 100) == F(13, 10) * slid and _all([(slid, "1.0538"), (0.8 / 1.37, "0.584"), (0.8 / 1.43, "0.56")]) and 0.8 / 1.43 < 0.57 < 0.8 / 1.37, says="The sheet has 0.8/1.37 = 0.584 millimetres left.")
    a("gallery", close(_det(_turn(37)), 1) and _det(((1, 7), (0, 1))) == 1 and _det(((2, 0), (0, 5))) == 10 and _det(((-1, 0), (0, 1))) == -1, says="A mirror does not change the size of anything.")
    a("greenhouse", _det(((2, 1, 0), (0, 1, 1), (1, 0, 1))) == 3 == _dot((2, 0, 1), _cross((1, 1, 0), (0, 1, 1))), says="Do you remember that all numbers on the gardener's card were thirds?")
    a("the stairs", _det(((0, 2, 1), (1, 3, 2), (2, 4, 7))) == -8 and _all([(math.factorial(20) / 1e18, "2.4"), (math.factorial(20) / 1e9 / 3600 / 24 / 365, "77")]) and 2600 < 20**3 / 3 < 2700, says="That is −(1 · 2 · 4) = −8.")
    a("rules", _det(((2, 0), (0, 2))) == 4 and _det(_times(pressed, ((1, 2), (3, 5)))) == -_det(pressed) and _det(_flip(((1, 2, 0), (3, -1, 2), (0, 4, 1)))) == -15, says="det I = 1, and det(I + I) = 4 in the plane, not 2.")

    edge = 0.3615
    near = ((0, 1, 1), (1, 0, 1), (1, 1, 0))
    a("example 1", _det(near) == 2 and _det(_flip(((1, 1, 0), (1, -1, 0), (0, 1, 1)))) == -2 and _all([(edge**3, "0.04724"), (edge**3 / 4, "0.01181"), (1.055 / 1.181 * 10, "8.93"), (63.55 / 6.022, "10.55")]), says="Cross out along the first row: 0 − 1 · (0 − 1) + 1 · (1 − 0) = 2.")
    lamp = lambda *p: tuple(F(v, 10000) for v in p)
    red, green, blue, white, laser = lamp(6400, 3300), lamp(3000, 6000), lamp(1500, 600), lamp(3127, 3290), lamp(1700, 8000)
    tile = lambda p, q: _det((_less(p, blue), _less(q, blue)))
    one, two = tile(red, green), tile(lamp(6800, 3200), lamp(2650, 6900))
    share = lambda w: (tile(w, green) / one, tile(red, w) / one)
    bent = lambda p: tuple(k * v / (-2 * p[0] + 12 * p[1] + 3) for k, v in zip((4, 9), p))
    spread = lambda p, q: _det((_less(bent(p), bent(blue)), _less(bent(q), bent(blue))))
    a("example 2", one == F(2241, 10000) and two == F(3040, 10000) and _all([(one / 2, "0.112"), (share(white)[0], "0.21"), (share(white)[1], "0.39"), (1 - sum(share(white)), "0.40"), (share(laser)[0], "-0.45"), (two / one, "1.36"), (spread(lamp(6800, 3200), lamp(2650, 6900)) / spread(red, green), "1.26")]), says="Red: 0.0475/0.2241 = 0.21. Green: 0.0879/0.2241 = 0.39. Blue: 0.40.")
    pair = ((1000, 999), (999, 998))
    a("example 3", _det(pair) == -1 and _inverse(pair) == ((-998, 999), (999, -1000)) and _apply(pair, (1, 1)) == (1999, 1997) and _apply(_inverse(pair), (F(3999, 2), 1997)) == (-498, F(1001, 2)) and _all([(_len((1000, 999)), "1413.5"), (_len((999, 998)), "1412.1"), (1e7 / (_len((1000, 999)) * _len((999, 998))), "5")]), says="1 − 998 · 0.5 = −498 units of the first gas and 1 + 999 · 0.5 = 500.5 of the second")

    a(1, [_det(m) for m in (((4, 1), (2, 3)), ((2, -3), (-4, 6)), ((0, 1), (1, 0)), ((1, 2, 0), (3, -1, 2), (0, 4, 1)), ((2, 5, 7), (0, 3, 1), (0, 0, -1)))] == [10, 0, -1, -15, -6], says="10, 0, −1, −15, −6.")
    A = ((1, 2, 0), (0, 5, 3), (0, 0, 1))
    r, q = A[0], A[1]
    more = tuple((*row[:2], row[2] + 4 * row[0]) for row in A)
    a(2, _det(A) == 5 and [_det(m) for m in (_inverse(A), _scale(2, A), _scale(-1, A), _times(A, A), tuple((row[1], row[0], row[2]) for row in A), more, (r, _scale(3, (q,))[0], A[2]), _times(_flip(A), A))] == [F(1, 5), 40, -5, 25, -5, 5, 15, 25], says="1/5, 40, −5, 25, −5, 5, 15, 25.")
    a(3, _det(((2, 1, 3), (4, 5, 1), (6, 2, 4))) == -40 == 2 * 3 * F(-20, 3) and 2 * 3 * -20 == -120, says="(a) −40 and −120. (b) Student 1. (c) Divide by 3. (d) Yes.")
    ring = lambda k: ((k, 1, 1), (1, k, 1), (1, 1, k))
    a(4, all(_det(ring(k)) == (k - 1) ** 2 * (k + 2) for k in range(-6, 7)) and _det(ring(3)) == 20 and [len(_family(_tag(ring(k), (0, 0, 0)))[1]) for k in (1, -2, 3)] == [2, 1, 0], says="k = 1 (onto a line) and k = −2 (onto a plane).")
    a(5, _len((3, 1)) ** 2 > 9.9 and _det(((1, 2), (2, 1))) == -3 and _det(_times(A, ring(3))) == _det(_times(ring(3), A)) and _inverse(((2, 1), (5, 3))) == ((3, -1), (-5, 2)) and close(_det(_turn(10)), 1), says="(a) false, (b) false, (c) true, (d) true, (e) true, (f) false.")

    u, v = (4, 1), (1, 5)
    a(6, _all([(10000 / (5 * 4.33), "462"), (_len((2.5, 4.33)), "5.00"), (10000 / 19, "526"), (_len(u), "4.12"), (_len(v), "5.10")]) and _det((u, v)) == 19 and _less(u, v) == (3, -4) and _det(((5, 6), (9, 7))) == -19 and _det(((5, 6), (3, -4))) == -38 and _mix((1, 1), (u, v)) == (5, 6) and _mix((2, 1), (u, v)) == (9, 7) and _mix((2, -1), ((5, 6), (9, 7))) == v and rounds_to(462 / 400 * 100 - 100, "15"), says="(a) 400. (b) 5.00 m, 462. (c) 526, 4.12 m. (d) Yes; no, that one misses half of the trees.")
    p, q, r = (1, 1, 1), (1, -1, -1), (-1, 1, -1)
    down = lambda w: (w[0], w[1], -w[2])
    a(7, _det((p, q, r)) == 4 and _det((q, p, r)) == -4 == _det(tuple(map(down, (p, q, r)))) == _det((p, q, (-1, -1, 1))) and _mix((-1, -1, -1), (p, q, r)) == (-1, -1, 1), says="(a) 4. (b) Stays; becomes −4. (c) −4, the wrong smell. (d) Other units, or, if the lengths are as usual, a wrong position in the file.")
    glass, gap = ((1, 0), (F(-1, 100), 1)), ((1, 100), (0, 1))
    a(8, _det(glass) == _det(gap) == 1 == _det(_times(gap, glass)) and _times(gap, glass) == ((0, 100), (F(-1, 100), 1)) and _all([(50 * 0.0093, "0.465"), (100 * 0.0093, "0.93"), (0.465 / 2, "0.2325")]) and abs((50 / 0.93) ** 2 - 2890) < 5 and abs((50 / 0.2325) ** 2 - 46250) < 10 and abs(46000 / 400000 - 1 / 9) < 0.01, says="(a) 1 each time. (b) 0.465; 0.93 mm. (c) 2,890. (d) At least 0.23 mm, at most 46,000 times. (e) No.")
    market = lambda a_, d, s, t: _family([(d, 1, a_), (s, -1, s * t)])[0]
    a(9, market(90, 3, 2, 0) == (18, 36) and market(90, 3, 2, 5) == (20, 30) and all(market(a_, d, s, t)[0] == F(a_ + s * t, d + s) for a_, d, s, t in ((90, 3, 2, 5), (70, 1, 6, 4))), says="(a) p = (a + st)/(d + s). (b) By s/(d + s). (c) 18 and 36; 20, 15 and 30. (d) If they cannot do without it.")
    a(10, _det(((F(-105, 100), 0), (0, F(98, 100)))) == F(-1029, 1000) and rounds_to(1 / 1.029, "0.972") and _det(((F(-1, 100), 0), (0, F(-1, 100)))) == F(1, 10000) and _det(((0, 2), (2, 0))) == -4, says="(a) −, mirrored. (b) Readable. (c) diag(−1.05, 0.98), 3 per cent less. (d) It is only turned. (e) No.")

    fib = [1, 1]
    while len(fib) < 14:
        fib.append(fib[-1] + fib[-2])
    a(11, _det(((8, 5), (3, 2))) == 1 and _det(((13, 8), (5, 3))) == -1 and _all([(_len((8, 3)), "8.54"), (1 / _len((8, 3)), "0.117")]) and all(fib[n] * fib[n - 2] - fib[n - 1] ** 2 == (-1) ** n for n in range(2, 13)) and all(_det(_power(((1, 1), (1, 0)), n)) == (-1) ** n for n in range(1, 9)), says="(a) 1; the line is a gap. (b) 0.117 of a square. (c) −1; they overlap by one square. (d) Both sides are $$\\det G^n$$.")
    V = lambda *x: tuple((1, t, t * t) for t in x)
    room = lambda *x: _det(V(*x)) / math.prod(_len(c) for c in zip(*V(*x)))
    a(12, _det(V(1, 2, 4)) == 6 and all(_det(V(x, y, z)) == (y - x) * (z - x) * (z - y) for x, y, z in itertools.product(range(-3, 4), repeat=3)) and _det(V(1000, 1001, 1002)) == _det(V(-1, 0, 1)) == 2 and _all([(room(-1, 0, 1), "0.58"), (1e10 * room(1000, 1001, 1002), "4")]), says="(a) 6. (b) See above. (c) Exactly one if the places are different. (d) 0.58 against 4 · 10⁻¹⁰; count from the middle.")

    def ways(paths):
        """The table without village 0, and the choices of three paths that connect all four."""
        full = [[sum(p in e for e in paths) if p == q else -sum({p, q} == set(e) for e in paths) for q in range(4)] for p in range(4)]
        good = 0
        for trio in itertools.combinations(paths, 3):
            seen = {0}
            for _k in range(3):
                seen |= {v for e in trio if seen & set(e) for v in e}
            good += len(seen) == 4
        return _det(full), _det([row[1:] for row in full[1:]]), good

    five = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]
    a(13, ways(five) == (0, 8, 8) and ways([*five, (1, 3)]) == (0, 16, 16) and _det(((1, -1, 0), (-1, 3, -1), (0, -1, 2))) == 3 and _det(((3, -1), (-1, 2))) == 5, says="(a) 8. (b) 16. (c) 0, the columns add up to zero. (d) The choices without and with the path. (e) The network is in pieces.")

    B = ((3, 3, 0), (0, 1, 2))
    L = _times(_flip(B), B)
    part = lambda Y: _det([[L[i][j] for j in Y] for i in Y])
    teams = {Y: part(Y) for k in range(4) for Y in itertools.combinations(range(3), k)}
    a("paper (a) to (d)", L == ((9, 9, 0), (9, 10, 2), (0, 2, 4)) and [*teams.values()] == [1, 9, 10, 4, 9, 36, 36, 0] and sum(teams.values()) == 105 == _det(_plus(L, _unit(3))) and _all([(3600 / 105, "34"), (900 / 105, "9")]), says="1 + 9 + 10 + 4 + 9 + 36 + 36 + 0 = 105")
    like = lambda s, k=0: ((1 + k, s, F(4, 5)), (s, 1 + k, F(4, 5)), (F(4, 5), F(4, 5), 1 + k))
    chance = lambda s: 100 * _det(like(s)) / _det(like(s, 1))
    a("paper (e)", _det(like(F(1, 2))) == F(11, 100) and _det(like(F(3, 5))) == F(128, 1000) and _det(like(F(28, 100))) == 0 and _det(like(F(27, 100))) < 0 and _all([(chance(F(1, 2)), "2.0"), (chance(F(3, 5)), "2.3")]) and chance(F(1, 2)) < chance(F(3, 5)), says="1 + 0.768 − 0.36 − 0.64 − 0.64 = 0.128")


# ----- 12.9 subspaces, basis, dimension and rank -----


def _reduced(rows):
    """The reduced staircase without its rows of zeros, and the columns of the pivots."""
    rows, pivots = [[F(x) for x in row] for row in rows], []
    for c in range(len(rows[0])):
        top = len(pivots)
        i = next((i for i in range(top, len(rows)) if rows[i][c]), None)
        if i is None:
            continue
        rows[top], rows[i] = rows[i], rows[top]
        rows[top] = [x / rows[top][c] for x in rows[top]]
        rows = [row if k == top else [x - row[c] * y for x, y in zip(row, rows[top])] for k, row in enumerate(rows)]
        pivots.append(c)
    return tuple(tuple(row) for row in rows[: len(pivots)]), pivots


def _rank(rows):
    return len(_reduced(rows)[1])


def _null(rows):
    """One vector for each free unknown, with a 1 in its place."""
    table, pivots = _reduced(rows)
    out = []
    for free in (c for c in range(len(rows[0])) if c not in pivots):
        out.append(tuple(F(1) if c == free else -table[pivots.index(c)][free] if c in pivots else F(0) for c in range(len(rows[0]))))
    return out


def _mod2(rows):
    """The rank with 1 + 1 = 0; every row is a whole number read as binary digits."""
    basis = []
    for r in rows:
        for b in basis:
            r = min(r, r ^ b)
        if r:
            basis.append(r)
    return len(basis)


@page(S + "subspaces-basis-dimension-and-rank/")
def _(a):
    cooker = ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1))
    floor, rule = (0, 2, 9, 4), (1, -1, 1, -1)
    a("the cooker", _rank(cooker) == 3 and _family(_tag(cooker, floor)) is None and _family(_tag(cooker, (0, 2, 6, 4)))[0] == (0, 2, 4) and _apply(_flip(cooker), rule) == (0, 0, 0) and _dot(rule, floor) == 3 and _apply(cooker, (0, 2, 5)) == (0, 2, 7, 5) and _family(_tag(cooker, (0, 5, 9, 4))) is not None and _family(_tag(cooker, (0, 2, 9, 7))) is not None and _dot(rule, (1, 2, 9, 4)) == 4, says="If foot 2 touches the floor, foot 4 hangs in the air by exactly these 3 millimetres.")
    a("stool in a line", _null(((1, 0, 0), (1, F(1, 2), 0), (1, 1, 0))) == [(0, 0, 1)] and _rank(((1, 1, 0, 0), (0, 0, 1, 1), (0, 1, 1, 0))) == 3, says="The third column is zero. You can tip this stool backwards as far as you like")
    panel = ((1, 0, 0, 1, 1), (1, 1, 0, 1, 0), (1, 1, 1, 0, 0), (1, 0, 1, 0, 1))
    short, pivots = _reduced(panel)
    a("the panel", short == ((1, 0, 0, 1, 1), (0, 1, 0, 0, -1), (0, 0, 1, -1, 0)) and pivots == [0, 1, 2] and _null(panel) == [(-1, 0, 1, 1, 0), (-1, 1, 0, 0, 1)] and _null(_flip(panel)) == [(-1, 1, -1, 1)] and _times(cooker, short) == panel, says="For the panel: 5 = 3 + 2.")

    ball = ((1, 0, 0, 1, 1), (-3, 1, 1, 1, -1), (0, -1, 0, -2, -1))
    air, water = (1.2, 25, 0.22, 0.000018), (1000, 366667 * 0.001 / 55, 0.055, 0.001)
    push = lambda q: q[0] * q[1] ** 2 * q[2] ** 2
    a("example 1", _null(ball) == [(-1, -2, -2, 1, 0), (-1, -1, -1, 0, 1)] and _all([(air[0] * air[1] * air[2] / air[3], "366667"), (water[1], "6.67"), (push(water), "134.4"), (push(air), "36.3"), (36.3 * 10.2 / 134.4, "2.75")]) and 0.6 < 2.75 / (0.43 * 9.81) < 0.7, says="Football: ρvD/μ = 1.2 · 25 · 0.22/0.000018 = 366,667.")
    hinge = lambda points: _flip(tuple((-(points[-1][1] - q), points[-1][0] - p) for p, q in points[:-1]))
    bent, straight = hinge(((0, 0), (3, 0), (1, 2), (0, 4))), hinge(((0, 0), (0, 3), (0, F(29, 5)), (0, 8)))
    a("example 2", bent == ((-4, -4, -2), (0, -3, -1)) and _null(bent) == [(F(-1, 6), F(-1, 3), 1)] and straight == ((-8, -5, F(-11, 5)), (0, 0, 0)) and _rank(straight) == 1 and _family(_tag((*bent, (1, 1, 1)), (1, 0, 0))) == ((F(-1, 3), F(-1, 6), F(1, 2)), []), says="so b = −1/6, a = −1/3 and c = 1/2.")
    pairs = {"AB": 320, "BC": 145, "AC": 465, "CD": -210, "DE": 505, "CE": 295, "AD": 265}
    row = lambda p: tuple((b == p[1]) - (b == p[0]) for b in "ABCDE")
    bolts, every = tuple(map(row, pairs)), tuple(row(p + q) for p in "ABCDE" for q in "ABCDE" if p < q)
    heights = (21240, 21560, 21705, 21495, 22000)
    circle = lambda *k: sum(s * pairs[p] for p, s in k)
    a("example 3", _rank(bolts) == _rank(every) == 4 and _null(bolts) == [(1, 1, 1, 1, 1)] and _rank((*bolts, (1, 0, 0, 0, 0))) == 5 and len(_null(_flip(bolts))) == 3 and [circle(("AB", 1), ("BC", 1), ("AC", -1)), circle(("AC", 1), ("CD", 1), ("AD", -1)), circle(("CD", 1), ("DE", 1), ("CE", -1))] == [0, -10, 0] and _apply(bolts, heights) == tuple(255 if p == "AD" else v for p, v in pairs.items()), says="Now the heights: A 212.40, B 215.60, C 217.05, D 214.95, E 220.00.")

    a(1, _rank(((1, 1, 1),)) == 1 and _rank(((1, -1, 0), (0, 1, -1))) == 2, says="Yes: (a) with 2, (e) with 1, (g) with 1. No: (b), (c), (d), (f).")
    A = ((1, 2, 2, 1), (2, 4, 1, 5), (3, 6, 0, 9))
    a(2, _reduced(A) == (((1, 2, 0, 3), (0, 0, 1, -1)), [0, 2]) and _null(A) == [(-2, 1, 0, 0), (-3, 0, 1, 1)] and _null(_flip(A)) == [(1, -2, 1)] and _family(_tag(A, (5, 4, 3)))[0] == (1, 0, 2, 0), says="(a) 2, with (1, 2, 3) and (2, 1, 0). (b) (−2, 1, 0, 0) and (−3, 0, 1, 1). (c) $$b_1 - 2b_2 + b_3 = 0$$. (d) The family above.")
    wide = ((1, 0, 2, 0), (0, 1, 1, 0), (1, 1, 3, 0), (0, 0, 0, 0), (2, 0, 4, 0), (0, 0, 0, 0), (0, 3, 3, 0))
    full = tuple(tuple(int(i == j) + int(j == i + 1) for j in range(7)) for i in range(7))
    a(3, 9 - 4 == 5 and 6 - 4 == 2 and _rank(((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))) == 4 and _rank(full) == 7 and _rank(wide) == _rank(_times(full, wide)) == 2, says="(a) 5, and 2 conditions. (b) No. (c) No. (d) One solution each. (e) At least a line; in $$\\mathbb R^4$$ perhaps only a point. (f) 2.")
    v, w = (1, 2, 0, 1), (2, 1, 3, 0)
    rules = ((3, 0, -2, -3), (0, 3, -1, -6))
    a(4, _rank((v, w, (3, 3, 3, 1), (1, -1, 3, -1))) == 2 and _apply(rules, v) == _apply(rules, w) == _apply(rules, (4, 5, 3, 2)) == (0, 0) and _apply(rules, (1, 0, 0, 0)) != (0, 0) and _mix((2, 1), (v, w)) == (4, 5, 3, 2) and _rank((v, w, (1, 0, 0, 0), (0, 1, 0, 0))) == 4, says="(a) 2. (b) $$3w_1 = 2w_3 + 3w_4$$ and $$3w_2 = w_3 + 6w_4$$. (c) Yes, no. (d) For example with (1, 0, 0, 0) and (0, 1, 0, 0).")
    grid = lambda m, n, fn: tuple(tuple(fn(i, j) for j in range(1, n + 1)) for i in range(1, m + 1))
    a(5, [_rank(t) for t in (grid(5, 5, lambda i, j: i * j), grid(4, 7, lambda i, j: 7 * (i - 1) + j), grid(8, 8, lambda i, j: (i + j) % 2), ((4, 1, 8), (0, 0, 5), (0, 0, 2)))] == [1, 2, 2, 2] and [_rank(((1, t), (t, 4))) for t in (-3, -2, 0, 1, 2)] == [2, 1, 2, 2, 1], says="(a) 1. (b) 2. (c) 2. (d) 2. (e) 2, but 1 for t = 2 and t = −2.")

    blur = lambda n: grid(n, n, lambda i, j: int(abs(i - j) <= 1))
    first = lambda t: (120 - t, t, 66, 99 - t, 9 + t)
    edge = ((2, 1, 0, 0, 0), *blur(5)[1:4], (0, 0, 0, 1, 2))
    a(6, _rank(blur(5)) == 4 and _null(_flip(blur(5))) == [(-1, 1, 0, -1, 1)] and all(_apply(blur(5), first(t)) == (120, 186, 165, 174, 108) for t in (20, 55, 91)) and [t for t in range(-50, 150) if all(0 <= x <= 100 for x in first(t))] == list(range(20, 92)) and _rank(edge) == 5 and [n for n in range(1, 13) if _rank(blur(n)) < n] == [2, 5, 8, 11], says="(a) 4, and $$y_2 - y_1 = y_4 - y_5$$. (b) The second. (c) The family above with t from 20 to 91; the middle point is 66. (d) No. (e) 2, 5, 8, 11, …")
    drop, star = ((1, 1, 0, 0), (0, -3, 1, 0), (-2, 0, 0, -1)), ((-1, 1, 0, 0), (3, -3, 1, 0), (-2, 0, 0, -1))
    a(7, _null(drop) == [(F(-1, 2), F(1, 2), F(3, 2), 1)] and _null(star) == [(F(-1, 2), F(-1, 2), 0, 1)] and _all([(1000 * 0.03**3 / 0.072, "0.375"), (math.sqrt(0.375), "0.6124"), (11 / 15 * 0.6124, "0.449"), (1000 * 0.0015**3 / 0.072 * 1e5, "4.688"), (math.sqrt(4.688e-5), "0.006847"), (0.449 / 0.006847, "65.6"), (math.sqrt(8) / 2 / math.pi, "0.450")]) and close(4**1.5, 8), says="(a) (−1/2, 1/2, 3/2, 1). (b) $$f = C\\sqrt{\\sigma/(\\rho R^3)}$$. (c) 0.449. (d) 66 per second. (e) The radius drops out. (f) The constant, and what is missing from the list.")
    well = lambda t: _mix((1, t), ((80, 30, 50, 45), (-20, 20, 30, 5)))
    four, fifth = tuple(map(well, (0, 1, 2, F(-3, 5)))), (70, 52, 65, F(145, 2))
    a(8, four[1:] == ((60, 50, 80, 50), (40, 70, 110, 55), (92, 18, 32, 42)) and _rank(four) == 2 and _rank((*four, fifth)) == 3 and _less(fifth, well(F(1, 2))) == (0, 12, 0, 25) and well(F(-3, 2)) == (110, 0, 5, F(75, 2)) and well(4) == (0, 110, 170, 65) and rounds_to(25 / 12, "2.08") and rounds_to(96.06 / 45.98, "2.09"), says="(a) 2, so at least two springs. (b) Only limits: one between (110, 0, 5, 37.5) and well 4, one between well 3 and (0, 110, 170, 65). (c) No, a third source, probably washing water. (d) No, that is noise.")
    eye = ((F(179, 10), F(435, 10), F(41, 10)), (F(35, 10), F(272, 10), F(39, 10)), (F(3, 100), F(18, 100), F(147, 100)))
    gone = _null((eye[0], eye[2]))[0]
    green, orange = (F(1, 10), F(6, 10), F(2, 10)), (F(82, 100), F(3, 10), F(22, 100))
    a(9, _rank(eye) == 3 and _all([(-gone[0] / gone[1], "2.41"), (-gone[2] / gone[1], "0.07"), (0.3 * 2.41, "0.72")]) and [round(float(x), 3) for x in (*_apply(eye, green), *_apply(eye, orange))] == [28.71, 17.45, 0.405, 28.63, 11.888, 0.402], says="(a) No two settings look alike. (b) Rows 1 and 3, with the multiples of (2.41, −1, 0.07). (c) For example (0.82, 0.30, 0.22). (d) The difference must be far from the null space. (e) At least 297 dimensions are lost, so three lamps can imitate many lights.")
    days = ((120, 60), (80, 100), (200, 90), (150, 30))
    takings = lambda p, q: tuple((x, y, x + y, p * x + q * y) for x, y in days)
    now = takings(9, 4)
    a(10, [d[3] for d in now] == [1320, 1120, 2160, 1470] and _reduced(now) == (((1, 0, 1, 9), (0, 1, 1, 4)), [0, 1]) and all(_rank(tuple((d[i], d[j]) for d in now)) == 2 for i in range(4) for j in range(i)) and all((d[3] - 4 * d[2]) / 5 == d[0] for d in now) and _rank(tuple(d[2:] for d in takings(7, 7))) == 1 and _rank(((1, 1, 0), (1, 0, 1), (1, 1, 0))) == 2, says="(a) 2. (b) All the days; keep columns 1 and 2 of the original. (c) Yes, here each pair works. (d) No, guests and takings no longer suffice. (e) The three new columns are dependent.")

    lamps = [int("".join(map(str, r)), 2) for r in blur(5)]
    press = lambda *k: tuple(sum(int(abs(i - j) <= 1) for j in k) % 2 for i in range(1, 6))
    reach = {press(*(k + 1 for k in range(5) if n >> k & 1)) for n in range(32)}
    digits = [tuple(n >> k & 1 for k in range(6)) for n in range(64)]
    even = lambda d, *k: sum(d[i - 1] for i in k) % 2 == 0
    passed = [d for d in digits if even(d, 1, 2, 5, 6) and even(d, 2, 3, 4, 5)]
    a(11, _mod2(lamps) == 4 and press(1, 2, 4, 5) == (0,) * 5 and len(reach) == 16 and all(even(r, 1, 2, 4, 5) for r in reach) and press(4, 5) == press(1, 2) == (0, 0, 1, 0, 0) and _mod2([0b110011, 0b011110, 0b101101]) == 2 and len(passed) == 16 and all(even(d, 1, 3, 4, 6) for d in passed), says="(a) 1, 2, 4 and 5 together. (b) 16. (c) An even number among lamps 1, 2, 4, 5. (d) Buttons 4 and 5, or 1 and 2. (e) The third check is the sum of the two others; 16 rows.")
    magic = lambda p, q, c: (p, q, 3 * c - p - q, 4 * c - 2 * p - q, c, 2 * p + q - 2 * c, p + q - c, 2 * c - q, 2 * c - p)
    lines = ((0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6))
    line = lambda k: tuple(int(i in k) for i in range(9))
    same = lambda ks: tuple(_less(line(k), line(ks[0])) for k in ks[1:])
    a(12, magic(2, 7, 5) == (2, 7, 6, 9, 5, 1, 4, 3, 8) and all(sum(magic(3, -4, 7)[i] for i in k) == 21 for k in lines) and _rank(same(lines)) == 6 and _rank(same(lines[:6])) == 4, says="(b) c = s/3. (c) The square above, dimension 3. (d) 2, 7, 6; 9, 5, 1; 4, 3, 8. (e) 6, so one equation is superfluous. (f) 5.")
    seq = [1, 8]
    while len(seq) < 9:
        seq.append(seq[-1] + 6 * seq[-2])
    a(13, seq[:6] == [1, 8, 14, 62, 146, 518] and all(seq[n] == 2 * 3**n - (-2) ** n for n in range(9)) and [q for q in range(-9, 10) if q * q == q + 6] == [-2, 3] and -2 == -2 + 6 * -2 + 12, says="(b) 2. (c) Yes, with q = 3 and q = −2. (d) $$a_n = 2\\cdot 3^n - (-2)^n$$, $$a_5 = 518$$. (e) It is not a subspace, but it is −2 plus the subspace.")

    d, r = 12288, 4
    a("the count in the paper", _all([(2 * d * r, "98304"), (d * d, "150994944"), (d * d / (2 * d * r), "1536"), (192 * 2 * d * r / 1e6, "18.9"), (2 * 192 * 2 * d * r / 1e6, "37.7"), (2 * 192 * 2 * d * r / 2**20, "36")]) and 9200 < 175e9 / 18.9e6 < 9300 and _times(((2,), (-1,), (0,)), ((1, 0, 3),)) == ((2, 0, 6), (-1, 0, -3), (0, 0, 0)), says="In GPT-3 the matrices concerned have 12,288 rows and as many columns.")


# ----- 12.10 change of basis -----


def _in_net(machine, *arrows):
    """The table of a machine in the net with these arrows."""
    p = _flip(arrows)
    return _times(_inverse(p), machine, p)


def _from_net(table, *arrows):
    """The usual table of a machine whose table in the net with these arrows is given."""
    p = _flip(arrows)
    return _times(p, table, _inverse(p))


def _trace(rows):
    return sum(rows[i][i] for i in range(len(rows)))


def _four_bits(x):
    """Rounded to 4 bits, the largest entry gets the 7; and the length of the error."""
    step = max(abs(v) for v in x) / 7
    y = [round(v / step) * step for v in x]
    return y, math.dist(x, y)


@page(S + "change-of-basis/")
def _(a):
    along, across = (F(4, 5), F(3, 5)), (F(-3, 5), F(4, 5))
    dry = _from_net(((1, 0), (0, F(95, 100))), along, across)
    low, left = _flip(dry)
    a("the board", dry == ((F(982, 1000), F(24, 1000)), (F(24, 1000), F(968, 1000))) and _apply(_inverse(_flip((along, across))), (100, 0)) == (80, -60) and _all([(100 * _len(low), "98.23"), (100 * _len(left), "96.83"), (_angle(low, left), "87.2"), (_angle(low, (1, 0)), "1.4"), (_angle(left, (0, 1)), "1.4"), (0.95 ** 3, "0.857")]) and _trace(dry) == F(195, 100) and _det(dry) == F(95, 100), says="The lower edge was (100, 0) and is now (98.2, 2.4). The left edge was (0, 100) and is now (2.4, 96.8). They have the lengths 98.23 and 96.83.")
    a("the slant is not nothing", _trace(((1, 1), (0, 1))) == 2 and _det(((1, 1), (0, 1))) == 1 and _in_net(((1, 0), (0, 1)), (3, 1), (1, 2)) == ((1, 0), (0, 1)), says="And it is certainly not \"nothing\".")

    h = math.sqrt(3) / 2
    turn, spot = ((0, -1), (1, 1)), lambda p: (p[0] + p[1] / 2, p[1] * h)
    six = lambda p: (p[0] * 0.5 - p[1] * h, p[0] * h + p[1] * 0.5)
    a("example 1", _apply(turn, (3, 2)) == (-2, 5) and _near(spot((-2, 5)), six(spot((3, 2))), 1e-12) and close(_len(spot((3, 2))) ** 2, 19) and _all([(math.sqrt(19), "4.36"), (math.sqrt(13), "3.61"), (h, "0.866")]) and _power(turn, 6) == ((1, 0), (0, 1)), says="For (3, 2) this is 9 + 6 + 4 = 19, so the distance is 4.36. Pythagoras would have said √13 = 3.61.")
    half = F(1, 2)
    motors = ((half, half), (half, -half))
    worn = _from_net(((F(98, 100), 0), (0, 1)), *motors)
    edge, side = _flip(worn)
    a("example 2", worn == ((F(99, 100), F(-1, 100)), (F(-1, 100), F(99, 100))) and _apply(_inverse(_flip(motors)), (10, 0)) == (10, 10) and _all([(100 * _len(edge), "99.0"), (_angle(edge, side), "91.2"), (100 * _len(_apply(worn, (1, 1))), "138.6"), (100 * _len(_apply(worn, (-1, 1))), "141.4"), (0.98 / 0.99, "0.99"), (1 / 0.99, "1.01")]) and _in_net(((F(1005, 1000), F(15, 1000)), (F(15, 1000), F(1005, 1000))), *motors) == ((F(102, 100), 0), (0, F(99, 100))), says="The angle between the two edges at the first corner is 91.2 degrees.")
    camera = ((F(3, 5), F(-4, 5)), (F(4, 5), F(3, 5)))
    hole, hand, seen = (3, 4), (0, 0), []
    for _k in range(2):
        away = _less(hole, hand)
        move = _apply(_flip(camera), _apply(_flip(camera), away))
        hand = (hand[0] + move[0], hand[1] + move[1])
        seen.append(_len(_less(hole, hand)))
    slow = abs(1 - 0.5 * complex(0.6, -0.8) ** 2)
    a("example 3", _apply(camera, (5, 0)) == (3, 4) and _apply(_flip(camera), (5, 0)) == (3, -4) and close(seen[0], 8) and close(seen[1], 12.8) and slow > 1 and _all([(_angle((3, 4), (3, -4)), "106")]) and 2 * math.sin(math.radians(10)) < 1, says="Now the hole is 8 centimetres away instead of 5. It looks again, moves again, and is 12.8 centimetres away.")

    p = _flip(((3, 1), (1, 2)))
    a(1, _apply(p, (2, -1)) == (5, 0) and _apply(_inverse(p), (4, -7)) == (3, -5) and _apply(_inverse(p), (1, 0)) == (F(2, 5), F(-1, 5)) and _apply(p, (5, 0)) == (15, 5) and _apply(p, (15, 5)) == (50, 25), says="(a) (5, 0). (b) (3, −5). (c) (0.4, −0.2).")
    van = _times(((1, 0), (0, F(8, 5))), ((24, 90), (3, 6)), ((F(1, 60), 0), (0, F(1, 60))))
    a(2, van == ((F(2, 5), F(3, 2)), (F(2, 25), F(4, 25))) and _apply(van, (30, 60)) == (102, 12) and _trace(van) == F(56, 100), says="0.4 · 30 + 1.5 · 60 = 102 kilometres, and 0.08 · 30 + 0.16 · 60 = 12 euros.")
    A = ((7, -2), (4, 1))
    a(3, _in_net(A, (1, 2), (1, 1)) == ((3, 0), (0, 5)) and _in_net(A, (1, 1), (1, 2)) == ((5, 0), (0, 3)) and _apply(_power(A, 3), (1, 0)) == (223, 196) and _apply(_power(A, 2), (1, 0)) == (41, 32), says="Step by step in the old net: (1, 0), (7, 4), (41, 32), (223, 196) ✓.")
    a(4, _det(((1, 2), (3, 4))) == -2 and _det(((2, 1), (0, 3))) == 6 and _in_net(((1, 2), (3, 4)), (0, 1), (1, 0)) == ((4, 3), (2, 1)) and _in_net(((half, half), (half, half)), (1, 1), (1, -1)) == ((1, 0), (0, 0)) and _in_net(((2, 1), (0, 3)), (1, 1), (1, 0)) == ((3, 0), (0, 2)) and _apply(((2, 1), (0, 2)), (0, 1)) == (1, 2), says="(a) no. (b) yes, axes swapped. (c) no. (d) yes, net (1, 1), (1, −1). (e) yes, net (1, 1), (1, 0).")
    third = F(1, 3)
    u, v, w = ((third, 2 * third, 2 * third), (2 * third, third, -2 * third), (2 * third, -2 * third, third))
    net = _flip((u, v, w))
    a(5, _times(_flip(net), net) == _unit(3) and _apply(_flip(net), (9, 3, -6)) == (1, 11, 2) and _det(net) == -1 and _dot((9, 3, -6), (9, 3, -6)) == 126 == 1 + 121 + 4, says="The address is (1, 11, 2).")
    wide = lambda k: _from_net(((1, 0), (0, k)), (1, 1), (1, -1))
    a(6, wide(F(3, 2)) == ((F(5, 4), F(-1, 4)), (F(-1, 4), F(5, 4))) and _apply(wide(F(3, 2)), (1, 1)) == (1, 1) and wide(-1) == ((0, 1), (1, 0)) and wide(0) == ((half, half), (half, half)), says="The guitar (1, 0) becomes (1.25, −0.25).")
    ground = _from_net(((10, 0), (0, 1)), (F(4, 5), F(-3, 5)), (F(3, 5), F(4, 5)))
    a(7, ground == ((F(676, 100), F(-432, 100)), (F(-432, 100), F(424, 100))) and _all([(math.degrees(math.atan2(4.32, 6.76)), "32.6"), (100 * 4.32 / 6.76, "63.9")]) and _det(ground) == 10, says="That is a direction of 32.6 degrees *downwards*. After 100 metres the water is 100 · 4.32/6.76 = 63.9 metres deeper than the tank.")
    grey = (0.299, 0.587, 0.114)
    y = _dot(grey, (200, 190, 60))
    a(8, _all([(y, "178.17"), ((200 - y) / 1.402, "15.57"), ((60 - y) / 1.772, "-66.69"), (178.17 + 0.344 * 66.69 - 0.714 * 15.57, "189.99")]) and abs(_dot(grey, (14.02, -7.14, 0))) < 0.01 and abs(_dot(grey, (0, -0.344, 1.772))) < 0.001 and close(sum(grey), 1), says="The brightness changes by 0.299 · 14.02 − 0.587 · 7.14 = 4.19 − 4.19 = 0.")
    shift = ((1, -20, 400), (0, 1, -40), (0, 0, 1))
    a(9, _apply(shift, (3, half, F(1, 100))) == (-3, F(1, 10), F(1, 100)) and close(50 - 20 * 0.1965, 46.07) and _all([(0.1965 / 46.07, "0.00427"), (0.236 / 0.00393, "60.1"), (0.236 / 0.00427, "55.3"), (20 + 0.236 / 0.00393, "80.1"), (20 + 0.236 / 0.00427, "75.3")]), says="So the coil has 80.1 °C. The technician finds 0.236/0.00427 = 55.3, so 75.3 °C.")
    tie = ((F(43, 10), F(-3, 10)), (F(-3, 10), F(43, 10)))
    fast = math.sqrt(4.6)
    t = math.pi / (fast - 2)
    a(10, _in_net(tie, (1, 1), (1, -1)) == ((4, 0), (0, F(46, 10))) and _all([(fast, "2.145"), (t, "21.7"), (2 * t, "43")]) and abs(20 * math.cos(2 * t) + 20 * math.cos(fast * t)) < 1e-9 and max(abs(20 * math.cos(2 * s) - 20 * math.cos(fast * s)) for s in (t - 0.8 + k / 100 for k in range(161))) > 39.9, says="which gives t = 21.7 seconds. At this time the second swing makes its full 40 centimetres.")
    whole = [n for n in range(1, 40) if abs(2 * math.cos(2 * math.pi / n) - round(2 * math.cos(2 * math.pi / n))) < 1e-9]
    a(11, whole == [1, 2, 3, 4, 6] and _all([(2 * math.cos(math.radians(72)), "0.618"), (2 * math.cos(math.radians(45)), "1.414"), (2 * math.cos(math.radians(144)), "-1.618")]), says="Only 1, 2, 3, 4 and 6 steps to a full turn are possible, not 5 and not 8.")
    w2 = _cross(u, v)
    quarter = _from_net(((1, 0, 0), (0, 0, -1), (0, 1, 0)), u, v, w2)
    b = tuple(tuple(third * x for x in row) for row in ((2, -1, 2), (2, 2, -1), (-1, 2, 2)))
    a(12, w2 == (-2 * third, 2 * third, -third) and quarter == tuple(tuple(F(x, 9) for x in row) for row in ((1, -4, 8), (8, 4, 1), (-4, 7, 4))) and _apply(quarter, (1, 2, 2)) == (1, 2, 2) and _det(quarter) == 1 and _times(_flip(b), b) == _unit(3) and _det(b) == 1 and _trace(b) == 2 and _apply(b, (1, 1, 1)) == (1, 1, 1) and _power(b, 6) == _unit(3), says="60 degrees about (1, 1, 1).")
    B = ((2, 7), (5, 11))
    a(13, _in_net(B, (1, 0), (0, 2)) == ((2, 14), (F(5, 2), 11)) and _in_net(((2, 0), (0, 11)), (1, 0), (1, 1)) == ((2, 2 - 11), (0, 11)) and _in_net(B, (0, 1), (-1, 0)) == ((11, -5), (-7, 2)) and _in_net(((3, 4), (-4, 3)), (F(3, 5), F(4, 5)), (F(-4, 5), F(3, 5))) == ((3, 4), (-4, 3)) and _in_net(((3, 1), (1, 3)), (1, 1), (1, -1)) == ((4, 0), (0, 2)), says="No. It is diag(4, 2) in the net (1, 1), (1, −1).")

    H = tuple(tuple(half * x for x in row) for row in ((1, 1, 1, 1), (1, -1, 1, -1), (1, 1, -1, -1), (1, -1, -1, 1)))
    x, z = (21, 1, -1, 1), (20, 1, -2, 3)
    back = _apply(H, _four_bits(_apply(H, x))[0])
    a("the paper by hand", _times(H, H) == _unit(4) and _apply(H, x) == (11, 9, 11, 11) and _all([(_four_bits(x)[1], "1.73"), (_four_bits(_apply(H, x))[1], "0.43"), (9 / (11 / 7), "5.73"), (_four_bits((11, 9, 11, 11))[0][1], "9.43"), (back[0], "21.21"), (back[1], "0.79"), (_four_bits(z)[1], "1.32"), (_four_bits(_apply(H, z))[1], "0.78")]) and _apply(H, z) == (11, 7, 10, 12) and _apply(H, (11, -9, 11, 11)) == (12, 10, -10, 10), says="The error is √(0.714² + 0.143² + 0.286²) = 0.78.")


# ----- 12.11 eigenvalues and eigenvectors -----


def _own(A, value, v):
    """Is v an eigenvector of A with this eigenvalue?"""
    out = _apply(A, v)
    return any(v) and all(p == value * q or abs(p - value * q) < 1e-9 for p, q in zip(out, v))


def _pair(A):
    """The two eigenvalues of a 2 by 2 matrix, the larger one first (complex ones as complex numbers)."""
    half, root = (A[0][0] + A[1][1]) / 2, (A[0][0] + A[1][1]) ** 2 / 4 - _det(A)
    r = math.sqrt(root) if root >= 0 else complex(0, math.sqrt(-root))
    return half + r, half - r


def _linked(n, links):
    """A network as a table of zeros and ones."""
    return tuple(tuple(1 if (i, j) in links or (j, i) in links else 0 for j in range(n)) for i in range(n))


def _largest(A, rounds=600):
    x = [1.0] * len(A)
    for _k in range(rounds):
        y = [p + q for p, q in zip(_apply(A, x), x)]
        x = [v / _len(y) for v in y]
    return _dot(_apply(A, x), x)


@page(S + "eigenvalues-and-eigenvectors/")
def _(a):
    shirt = ((F(88, 100), F(16, 100)), (F(6, 100), F(92, 100)))
    tilt = lambda v: math.degrees(math.atan2(*_apply(shirt, v)[::-1]))
    a("the shirt", _own(shirt, 1, (4, 3)) and _own(shirt, F(8, 10), (2, -1)) and _all([(tilt((1, 0)), "3.9"), (tilt((1, 1)), "43.3"), (tilt((0, 1)), "80.1"), (tilt((-1, 1)), "129.9")]) and _in_net(shirt, (4, 3), (2, -1)) == ((1, 0), (0, F(8, 10))) and _mix((2, -4), ((4, 3), (2, -1))) == (0, 10) and _apply(shirt, (0, 10)) == (F(16, 10), F(92, 10)), says="So λ = 1 or λ = 0.8, and there are no others.")
    a("a turn and a slant", _pair(((0, -1), (1, 0))) == (1j, -1j) and _pair(((1, 1), (0, 1))) == (1, 1) and _null(((0, 1), (0, 0))) == [(1, 0)] and _all([(_pair(((1, 1), (F(1, 10000), 1)))[0], "1.01"), (_pair(((1, 1), (F(1, 10000), 1)))[1], "0.99")]), says="and the eigenvalues jump from 1 and 1 to 0.99 and 1.01.")
    long, short = (4 * F(1, 1), 3), (2, -1)
    a("not the greatest shrinking", min(_len(_apply(shirt, (math.cos(t / 100), math.sin(t / 100)))) for t in range(315)) < 0.795 and _dot(long, short) == 5, says="The shirt too shrinks a little more in another direction than in (2, −1).")

    axle = ((80, 30), (30, 0))
    a("example 1", _own(axle, 90, (3, 1)) and _own(axle, -10, (1, -3)) and _det(axle) == -900 and _own(((0, 1), (1, 0)), 1, (1, 1)) and _own(((0, 1), (1, 0)), -1, (1, -1)) and rounds_to(math.degrees(math.atan2(1, 3)), "18.4"), says="So along (3, 1), that is 18.4 degrees away from the axis of the axle")
    weights = [(x, y) for x, y in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 2), (-1, -2))]
    h = F(1, 2)
    J = ((sum(h * y * y for x, y in weights), -sum(h * x * y for x, y in weights), 0), (-sum(h * x * y for x, y in weights), sum(h * x * x for x, y in weights), 0), (0, 0, sum(h * (x * x + y * y) for x, y in weights)))
    a("example 2", J == ((5, -2, 0), (-2, 2, 0), (0, 0, 7)) and _own(J, 1, (1, 2, 0)) and _own(J, 6, (2, -1, 0)) and _own(J, 7, (0, 0, 1)) and rounds_to(_angle(_apply(J, (1, 0, 0)), (1, 0, 0)), "21.8"), says="It points 21.8 degrees away from the axis.")
    weeks = lambda strong: [_apply(_power(((F(8, 10), strong), (0, F(1, 2))), n), (0, 10)) for n in range(1, 15)]
    plan = weeks(5)
    cases = [sum(w) for w in plan]
    a("example 3", _own(((F(8, 10), 5), (0, h)), h, (5, F(-3, 10))) and plan[0] == (50, 5) and plan[1] == (65, F(25, 10)) and _all([(plan[2][0], "64.5"), (plan[3][0], "57.85"), (cases[1], "67.5"), (_angle((1, 0), (5, -0.3)), "3.4"), (500 / 3, "166.7"), (100 / 3, "33.3"), (0.8 * 500 / 3, "133.3"), (500 / 3 / 2, "83.3")]) and cases[11] > 10 > cases[12] and float(max(w[0] for w in weeks(h))) == 6.5, says="Only after 13 weeks are there fewer than 10 cases again.")

    a(1, _own(((4, 1), (2, 3)), 5, (1, 1)) and _own(((4, 1), (2, 3)), 2, (1, -2)) and _own(((1, 4), (1, 1)), 3, (2, 1)) and _own(((1, 4), (1, 1)), -1, (2, -1)) and _own(((3, 1), (0, 2)), 3, (1, 0)) and _own(((3, 1), (0, 2)), 2, (1, -1)), says="(a) 5 with (1, 1), 2 with (1, −2). (b) 3 with (2, 1), −1 with (2, −1). (c) 3 with (1, 0), 2 with (1, −1).")
    ones = ((1, 1, 1),) * 3
    a(2, _own(ones, 3, (1, 1, 1)) and _own(ones, 0, (1, -1, 0)) and _own(ones, 0, (0, 1, -1)) and _own(((-1, 0), (0, -1)), -1, (3, 7)) and all(isinstance(v, complex) for v in _pair(((math.cos(0.5236), -math.sin(0.5236)), (math.sin(0.5236), math.cos(0.5236))))), says="(f) 3 with (1, 1, 1), and 0 with the plane x + y + z = 0.")
    beads, r = ((2, -1, 0), (-1, 2, -1), (0, -1, 2)), math.sqrt(2)
    a(3, _own(beads, 2, (1, 0, -1)) and _own(beads, 2 - r, (1, r, 1)) and _own(beads, 2 + r, (1, -r, 1)) and _apply(beads, (1, 1, 1)) == (1, 0, 1) and _det(beads) == 4 and _all([(2 - r, "0.586"), (2 + r, "3.414")]), says="So the third is 6 − 2 − (2 − √2) = 2 + √2 = 3.414.")
    six = ((1, 6), (1, 0))
    side = ((4, 2), (1, 3))
    a(4, _power(six, 2) == ((7, 6), (1, 6)) and _plus(_power(six, 2), _scale(-1, six), _scale(-6, _unit(2))) == ((0, 0), (0, 0)) and _own(side, 5, (2, 1)) and _own(side, 2, (1, -1)) and not _own(side, 5, (1, 1)), says="(a) 9, 4; 6, −4; 8, 3; 1/3, −1/2, always with v and w.")
    turned = _pair(((3, -2), (4, -1)))[0]
    a(5, _pair(((1, -1), (1, 1)))[0] == 1 + 1j and turned == 1 + 2j and _all([(abs(turned), "2.24"), (math.degrees(math.atan2(2, 1)), "63.4")]) and _pair(((1, 3), (0, 1))) == (1, 1), says="(b) 1 ± 2i: 63.4° and √5 in a slanted net.")
    house = ((2, -1), (-1, 1))
    fast, slow = _pair(house)
    a(6, _all([(slow, "0.382"), (fast, "2.618"), (math.sqrt(400 * slow), "12.36"), (math.sqrt(400 * fast), "32.36"), (math.sqrt(400 * slow) / 2 / math.pi, "1.97"), (math.sqrt(400 * fast) / 2 / math.pi, "5.15"), (2 - slow, "1.618"), (2 - fast, "-0.618")]) and _own(house, slow, (1, 2 - slow)) and _own(house, fast, (1, 2 - fast)), says="Divide by 2π: 1.97 and 5.15 swings per second.")
    fair, odd = ((1, 2, 6), (h, 1, 3), (F(1, 6), F(1, 3), 1)), ((1, 2, 4), (h, 1, 3), (F(1, 4), F(1, 3), 1))
    w = (2, 1.1447, 0.4368)
    got = _apply(odd, w)
    a(7, _own(fair, 3, (6, 3, 1)) and _rank(fair) == 1 and _all([(got[0], "6.0366"), (got[1], "3.4551"), (got[2], "1.3184")]) and all(rounds_to(p / q, "3.018") for p, q in zip(got, w)) and _all([(100 * v / sum(w), t) for v, t in zip(w, ("56", "32", "12"))]), says="Divide by the arrow: 3.018 each time.")
    board, again = ((F(91, 100), F(3, 100)), (F(3, 100), F(99, 100))), ((F(90, 100), F(3, 100)), (F(3, 100), F(99, 100)))
    big, small = _pair(again)
    a(8, _own(board, 1, (1, 3)) and _own(board, F(9, 10), (3, -1)) and _all([(math.degrees(math.atan2(3, 1)), "71.6"), (big, "0.999"), (small, "0.891"), (math.degrees(math.atan2(float(big) - 0.9, 0.03)), "73.2"), (100 * (1 - small), "10.9")]) and _det(again) == F(8901, 10000), says="(a) Along (1, 3), 71.6°, with 10 per cent across. (b) It is not exactly across the grain. (c) 73.2° and 10.9 per cent.")
    q = F(1, 4)
    mean = ((0, q, q, 0), (q, 0, 0, q), (q, 0, 0, q), (0, q, q, 0))
    wrong = (F(-85, 2), F(-95, 2), F(-45, 2), F(-55, 2))
    rounds = math.log(2) / -math.log(math.cos(math.pi / 1001))
    a(9, _own(mean, h, (1, 1, 1, 1)) and _own(mean, -h, (1, -1, -1, 1)) and _own(mean, 0, (1, 0, 0, -1)) and _own(mean, 0, (0, 1, -1, 0)) and _mix((-35, F(-15, 2), F(-25, 2)), ((1, 1, 1, 1), (1, 0, 0, -1), (0, 1, -1, 0))) == wrong and _dot(wrong, (1, -1, -1, 1)) == 0 and _apply(mean, wrong) == (F(-35, 2),) * 4 and 140500 < rounds < 141500 and rounds_to(math.cos(math.pi / 1001), "0.999995"), says="(d) About 141,000.")
    hall = ((h, F(2, 10)), (F(3, 10), F(4, 10)))
    m = F(50, 26)
    second = ((h, F(2, 10)), (F(3, 10) * m, F(4, 10) * m))
    a(10, _own(hall, F(7, 10), (1, 1)) and _own(hall, F(2, 10), (2, -3)) and _all([(1 / 0.7, "1.43"), (m, "1.92"), (_pair(second)[1], "0.27")]) and close(_pair(second)[0], 1), says="(a) 1.43. (b) Both equally. (c) Up to 1.92.")
    a(11, all((x + z) ** 2 - 4 * (x * z - y * y) == (x - z) ** 2 + 4 * y * y for x in range(-3, 4) for y in range(-3, 4) for z in range(-3, 4)) and _dot((3, 1), (1, -3)) == 0, says="A sum of squares is never negative. So the root is real.")
    t = F(1, 9)
    R = tuple(tuple(t * x for x in row) for row in ((1, -4, 8), (8, 4, 1), (-4, 7, 4)))
    a(12, _times(_flip(R), R) == _unit(3) and _det(R) == 1 and _det(_plus(R, _scale(-1, _unit(3)))) == 0 and _own(R, 1, (1, 2, 2)) and _det(_plus(((0, -1), (1, 0)), _scale(-1, _unit(2)))) == 2, says="So R − I is singular, and 1 is an eigenvalue.")
    all4 = _linked(4, {(i, j) for i in range(4) for j in range(i)})
    star = _linked(10, {(0, k) for k in range(1, 10)})
    a(13, _own(all4, 3, (1, 1, 1, 1)) and all(_own(all4, -1, v) for v in ((1, -1, 0, 0), (0, 1, -1, 0), (0, 0, 1, -1))) and _trace(_power(all4, 2)) == 12 and _trace(_power(all4, 3)) == 24 and _own(star, 3, (3,) + (1,) * 9) and _own(star, -3, (-3,) + (1,) * 9) and _rank(star) == 2 and _trace(_power(star, 3)) == 0, says="(d) 3 and three times −1. (e) √d, −√d, and otherwise 0.")

    ring, small_star, web = _linked(5, {(k, (k + 1) % 5) for k in range(5)}), _linked(5, {(0, k) for k in range(1, 5)}), _linked(100, {(0, k) for k in range(1, 100)})
    a("the paper by hand", _own(ring, 2, (1,) * 5) and _own(small_star, 2, (2, 1, 1, 1, 1)) and _all([(math.sqrt(99), "9.95"), (0.016 * math.sqrt(99), "0.159"), (0.016 * 1.98, "0.032"), (1 - 0.2 + 0.11 * 2, "1.02"), (0.11 * 1.6, "0.176"), (2 * 31180 / 10900, "5.72"), (0.001 * 58.7211, "0.0587")]) and close(_largest(web), math.sqrt(99)), says="The largest eigenvalue of S is 1 − 0.2 + 0.11 · 2 = 1.02 in both.")
    letters, links = "ABCDEFGH", "AB AC AD BC CD DE EF EG EH".split()
    without = lambda gone: _largest(_linked(8 - len(gone), {tuple([c for c in letters if c not in gone].index(c) for c in pair) for pair in links if not set(pair) & set(gone)}))
    a("whom to protect", _all([(without(""), "2.70"), (without("E"), "2.56"), (without("D"), "2.00")]) and min(letters, key=without) == "D", says="The best choice is D, with three connections, because D holds the dense part together: 2.00.")


# ----- 12.12 diagonalisation and matrix powers -----


def _after(A, x, k):
    """The state after k steps."""
    for _i in range(k):
        x = _apply(A, x)
    return x


def _slem(A, rounds=3000):
    """Second largest eigenvalue in size of a symmetric table of chances: the average is taken away in each step."""
    n = len(A)
    x = [math.sin(1 + 2.5 * k) for k in range(n)]
    for _k in range(rounds):
        mean = sum(x) / n
        x = _apply(A, [v - mean for v in x])
        x = [v / _len(x) for v in x]
    return math.sqrt(_dot(x, _apply(A, _apply(A, x))))


def _walk(n, links):
    """A symmetric table of chances: weights on the connections (counted from 1), the rest is staying."""
    A = [[0] * n for _i in range(n)]
    for (i, j), w in links.items():
        A[i - 1][j - 1] = A[j - 1][i - 1] = w
    for i in range(n):
        A[i][i] = 1 - sum(A[i])
    return tuple(tuple(row) for row in A)


@page(S + "diagonalisation-and-matrix-powers/")
def _(a):
    t = lambda k: F(k, 10)
    town = ((t(7), t(1)), (t(3), t(9)))
    up, down = [[_after(town, x, k) for k in range(6)] for x in ((800, 0), (0, 800))]
    a("day after day", _all([(u[i], s) for row, u in zip((("560.0", "240.0"), ("416.0", "384.0"), ("329.6", "470.4"), ("277.8", "522.2"), ("246.7", "553.3")), up[1:]) for i, s in enumerate(row)]) and _all([(u[i], s) for row, u in zip((("80.0", "720.0"), ("128.0", "672.0"), ("156.8", "643.2"), ("174.1", "625.9"), ("184.4", "615.6")), down[1:]) for i, s in enumerate(row)]), says="Each is 0.6 times the one before.")
    P, D = ((1, 1), (3, -1)), ((1, 0), (0, t(6)))
    q = lambda k: t(6) ** k
    a("into the net and back", _own(town, 1, (1, 3)) and _own(town, t(6), (1, -1)) and _times(P, D, _inverse(P)) == town and all(_power(town, k) == _scale(F(1, 4), ((1 + 3 * q(k), 1 - q(k)), (3 - 3 * q(k), 3 + q(k)))) for k in range(1, 7)) and all(_after(town, (800, 0), k)[0] == 200 + 600 * q(k) for k in range(31)) and rounds_to(200 + 600 * q(30), "200.0001"), says="*In a month 200 scooters stand up there.*")
    night = lambda x, s: (_apply(town, x)[0] + s, _apply(town, x)[1] - s)
    a("the van", night((300, 500), 40) == (300, 500) and F(40) / (1 - t(6)) == 100, says="The van must carry 40 a night, and not 100.")
    a("how long", _all([(math.log(0.01) / math.log(0.6), "9.02")]) and 458 < math.log(0.01) / math.log(0.99) < 459 and _plus(_scale(t(6), _unit(2)), _scale(t(4), ((F(1, 4),) * 2, (F(3, 4),) * 2))) == town, says="With 0.99 in place of 0.6 it would take 459 days.")
    B = ((3, 1), (2, 2))
    a("the largest wins", [_after(B, (1, 0), k) for k in range(5)] == [(1, 0), (3, 2), (11, 10), (43, 42), (171, 170)] and _own(B, 4, (1, 1)) and _own(B, 1, (1, -2)) and _all([(43 / 11, "3.91"), (171 / 43, "3.98")]), says="Without any equation you have found an eigenvector and its eigenvalue")
    new, old = _pair(((t(1), t(5)), (t(2), 0))), _pair(((t(6), t(9)), (t(8), 0)))
    a("the island", _all([(new[0], "0.37"), (new[1], "-0.27")]) and close(old[0], 1.2) and close(old[1], -0.6), says="Trace 0.6, determinant −0.72, so 1.2 and −0.6.")
    bars = [1, 2]
    while len(bars) < 17:
        bars.append(2 * bars[-1] + 3 * bars[-2])
    a("the drummer", all(4 * v == 3 * 3 ** n + (-1) ** n for n, v in enumerate(bars)) and bars[16] == 32285041 and _own(((2, 3), (1, 0)), 3, (3, 1)) and _own(((2, 3), (1, 0)), -1, (-1, 1)), says="For 16 beats you get 32,285,041 bars.")
    a("why a chain settles", all(sum(abs(x) for x in _apply(town, (v, -v))) == (1 - t(4)) * 2 * v for v in (1, 5)) and close(0.6 / 0.4, 1.5) and close(0.99 / 0.01, 99), says="For λ = 0.6 that is 1.5 times the last change.")

    pit = ((0, 2), (t(3), t(7)))
    years = [_after(pit, (0, 17), k) for k in range(11)]
    a("example 1", _own(pit, F(12, 10), (5, 3)) and _own(pit, F(-1, 2), (4, -1)) and all(y == (20 * F(12, 10) ** k - 20 * F(-1, 2) ** k, 12 * F(12, 10) ** k + 5 * F(-1, 2) ** k) for k, y in enumerate(years)) and _all([(years[k][i], s) for k, i, s in ((1, 0, "34"), (1, 1, "11.9"), (2, 0, "23.8"), (2, 1, "18.5"), (3, 0, "37.1"), (3, 1, "20.1"), (4, 0, "40.2"), (4, 1, "25.2"), (10, 0, "123.8"), (10, 1, "74.3"))]) and rounds_to(math.log(2) / math.log(1.2), "3.8") and close(_pair(((0, 2), (0.15, 0.7)))[0], 1), says="If only 15 per cent of the young survive, the number just holds")
    body = ((F(1, 2), t(4)), (t(3), t(6)))
    blood = [_after(body, (700, 0), k) for k in range(13)]
    p, r = 300 / (1 - 0.9 ** 6), 100 / (1 - 0.2 ** 6)
    a("example 2", _own(body, t(9), (1, 1)) and _own(body, t(2), (4, -3)) and all(x[0] == 300 * t(9) ** k + 400 * t(2) ** k for k, x in enumerate(blood)) and blood[1][0] == 350 and blood[2][0] == 259 and _all([(blood[3][0], "221.9"), (blood[6][0], "159"), (blood[6][1], "159"), (700 / 64, "11"), (math.log(0.5) / math.log(0.9), "6.6"), (0.9 ** 6, "0.5314"), (300 / 0.4686, "640.2"), (r, "100.0"), (p + 4 * r, "1040"), (p * 0.9 ** 6 + 4 * r * 0.2 ** 6, "340"), (700 / (1 - 1 / 64), "711"), (100 * ((p + 4 * r) / 711 - 1), "46")]), says="*The truth is 46 per cent higher.*")
    cellar = lambda valve: _walk(4, {(1, 2): t(4), (2, 3): valve, (3, 4): t(4)})
    tanks = cellar(F(9, 100))
    hours = [_after(tanks, (1000, 0, 0, 0), k) for k in range(31)]
    fixed = cellar(t(4))
    mixed = lambda A: next(k for k in range(200) if max(abs(v - 250) for v in _after(A, (1000, 0, 0, 0), k)) <= 25)
    a("example 3", _own(tanks, F(92, 100), (5, 4, -4, -5)) and _own(tanks, t(1), (4, -5, 5, -4)) and _own(tanks, t(2), (1, -1, -1, 1)) and _own(tanks, 1, (1,) * 4) and _all([(hours[k][0], s) for k, s in ((1, "600"), (2, "520"), (3, "490"), (4, "469"), (5, "451"), (8, "406.47"), (9, "393.95"), (10, "382.44"))]) and _all(list(zip(hours[10], ("382", "356", "144", "118")))) and _all([((hours[9][0] - hours[10][0]) / (hours[8][0] - hours[9][0]), "0.92"), (11.51 * 0.92 / 0.08, "132"), (5000 / 82, "61.0"), (math.log(305 / 25) / -math.log(0.92), "30.0"), (_slem(fixed), "0.766")]) and mixed(tanks) == 30 and mixed(fixed) == 11, says="Thirty hours, and not ten.")
    a("entry by entry", rounds_to(0.7 ** 2 + 0.3 ** 2, "0.58"), says="The squares of 0.7 and 0.3 have the sum 0.58.")

    A = ((5, -3), (2, 0))
    a(1, _own(A, 3, (3, 2)) and _own(A, 2, (1, 1)) and _power(A, 5) == ((665, -633), (422, -390)) and _inverse(A) == ((0, F(1, 2)), (F(-1, 3), F(5, 6))) and _power(A, 2) == ((19, -15), (10, -6)) == _power(((13, -15), (10, -12)), 2), says="(b) Rows (665, −633), (422, −390).")
    a(2, 0.3 ** 4 < 0.01 < 0.3 ** 3 and _all([(math.log(0.5) / math.log(0.95), "13.5"), (1.02 ** 35, "2.0"), (math.degrees(math.atan2(0.8, 0.6)), "53.1")]) and close(abs(0.6 + 0.8j), 1), says="(b) Dies out while flipping, half-life 13.5 steps.")
    three = ((t(8), t(2), t(1)), (t(1), t(7), t(3)), (t(1), t(1), t(6)))
    a(3, _own(three, 1, (9, 7, 4)) and _apply(three, (1, 1, 1))[0] == F(11, 10) and all(_own(((1 - x, y), (x, 1 - y)), 1, (y, x)) and _own(((1 - x, y), (x, 1 - y)), 1 - x - y, (1, -1)) for x in (t(1), t(4)) for y in (t(3), t(9))), says="(b) 45, 35 and 20 per cent.")
    def rule(m, n, x, y, k):
        for _i in range(k):
            x, y = y, m * y + n * x
        return x
    a(4, all(rule(1, 6, 0, 5, n) == 3 ** n - (-2) ** n and rule(4, -4, 1, 6, n) == (1 + 2 * n) * 2 ** n for n in range(12)) and [rule(1, -1, 0, 1, n) for n in range(8)] == [0, 1, 1, 0, -1, -1, 0, 1] and rule(1, -1, 0, 1, 100) == -1, says="(c) Period 6, $$x_{100} = -1$$.")
    trap = ((1, F(1, 2)), (0, F(1, 2)))
    a(5, _power(((0, 1), (0, 0)), 2) == ((0, 0), (0, 0)) and _own(trap, 1, (1, 0)) and _own(trap, F(1, 2), (1, -1)) and _power(trap, 9)[1][0] == 0 and float(_power(trap, 30)[0][1]) > 0.999999, says="(a) True. (b) False. (c) False. (d) True. (e) False. (f) False.")
    bad = lambda k: 0.1 + 0.9 * 0.9 ** k
    a(6, close(0.01 / 0.10 * 0.5, 0.05) and _all([(0.1 * 0.5 * 0.91 * 0.5, "0.0228"), (0.1 * 0.5 * 0.91 * 0.5 / 0.0025, "9"), (100 * bad(1) / 2, "45.5"), (bad(10), "0.414"), (100 * bad(10) / 2, "20.7"), (math.log(18) / -math.log(0.9), "27.4")]) and bad(28) <= 0.15 < bad(27), says="(c) 45.5 and 20.7 per cent. (d) 28 seconds.")
    plan_a = ((t(8), 0, t(6)), (t(2), t(7), 0), (0, t(3), t(4)))
    plan_b = ((t(8), t(4), t(6)), (t(2), t(4), 0), (0, t(2), t(4)))
    cost = lambda x: (x[1] * t(4) * 50000 + x[2] * t(6) * 200000) / 1000000
    start = (650, F(1300, 3), F(1300, 6))
    a(7, _own(plan_a, 1, (3, 2, 1)) and _own(plan_b, 1, (900, 300, 100)) and start[2] * t(6) * 200000 == 26000000 and cost((900, 300, 100)) == 18 and _all([(cost(start), "34.7"), (cost(_apply(plan_b, start)), "26.9"), (math.sqrt(0.12), "0.346"), (0.12 ** 1.5, "0.04")]) and _det(plan_b) == F(12, 100) and _trace(plan_b) - 1 == t(6), says="(b) 26 and 18 million dollars. (c) 34.7 million.")
    Q = ((0, t(4), t(6)), (t(6), 0, 0), (t(4), 0, 0))
    visits = [row[0] for row in _inverse(_plus(_unit(3), _scale(-1, Q)))]
    a(8, _all(list(zip(visits, ("1.923", "1.154", "0.769")))) and _all([(sum(visits), "3.85"), (visits[1] * t(6), "0.69"), (visits[2] * t(4), "0.31"), (math.sqrt(0.48), "0.693"), (0.48 ** 10, "0.00065"), (1 / 0.48 ** 10, "1540")]) and _own(Q, math.sqrt(0.48), (math.sqrt(0.48), 0.6, 0.4)) and _det(Q) == 0, says="(d) 3.85 points, 69 per cent. (e) 0.065 per cent.")
    shirt = ((F(88, 100), F(16, 100)), (F(6, 100), F(92, 100)))
    lean = lambda k: math.degrees(math.atan2(*map(float, _after(shirt, (0, 1), k))))
    hem = _after(shirt, (1, 0), 10)
    rise = math.degrees(math.atan2(float(hem[1]), float(hem[0])))
    a(9, all(_after(shirt, (0, 1), k) == (t(8) - t(8) * t(8) ** k, t(6) + t(4) * t(8) ** k) for k in range(12)) and _all([(lean(1), "9.9"), (lean(5), "36.3"), (lean(10), "48.0"), (lean(11), "49.1"), (math.degrees(math.atan2(4, 3)), "53.1"), (rise, "30.0"), (90 - lean(10) - rise, "12.0"), (_len(hem), "0.536"), (_len(_after(shirt, (0, 1), 10)), "0.961"), (0.8 ** 10, "0.107"), (0.536 * 0.961 * math.sin(math.radians(12.0)), "0.107")]) and _mix((t(1), t(3)), ((4, 3), (2, -1))) == (1, 0), says="(b) 9.9, 36.3 and 48.0 degrees; 53.1. (c) 11.")
    ray = lambda L: ((1, L), (-2, 1 - 2 * L))
    far = [_after(ray(F(5, 2)), (F(1, 10), 0), k)[0] for k in range(11)]
    a(10, all(_det(ray(L)) == 1 for L in (F(1, 2), 1, F(5, 2))) and _power(ray(F(1, 2)), 3) == ((-1, 0), (0, -1)) and _power(ray(F(1, 2)), 6) == _unit(2) and _all([(_pair(ray(F(5, 2)))[1], "-2.618"), (_pair(ray(F(5, 2)))[0], "-0.382"), (far[2], "-0.4"), (far[4], "-2.9"), (far[10], "-935")]) and 15000 < ((3 + math.sqrt(5)) / 2) ** 10 < 15200 and _pair(ray(2)) == (-1, -1) and _rank(_plus(ray(2), _unit(2))) == 1, says="(d) For 0 < L < 2R.")
    fit = lambda v: _apply(_inverse(((v[1], -v[0]), (v[2], -v[1]))), (v[2], v[3]))
    clean, late = fit((700, 350, 259, F(2219, 10))), fit([F(v, 10) for v in (1773, 1595, 1435, 1291)])
    a(11, all(_power(m, 2) == _plus(_scale(_trace(m), m), _scale(-_det(m), _unit(2))) for m in (town, body, A, ((3, -7), (2, 11)))) and clean == (F(11, 10), F(18, 100)) and _all([(late[0], "0.51"), (late[1], "-0.35"), (_pair(((late[0], -late[1]), (1, 0)))[0], "0.90"), (_pair(((late[0], -late[1]), (1, 0)))[1], "-0.39"), (0.2 ** 5, "0.0003"), (177.3 * 143.5 - 159.5 ** 2, "2.3")]) and _all([(blood[k][0], s) for k, s in ((5, "177.28"), (6, "159.46"), (7, "143.49"), (8, "129.14"))]), says="(c) 0.9 and 0.2. (d) 0.90 and −0.39.")
    def frog(n, x):
        return tuple((x[m - 1] + x[(m + 1) % n]) / 2 for m in range(n))
    w = lambda n, j: [complex(math.cos(2 * math.pi * j * m / n), math.sin(2 * math.pi * j * m / n)) for m in range(n)]
    lazy = lambda n: math.log(0.01) / math.log(0.5 + 0.5 * math.cos(2 * math.pi / n))
    a(12, all(abs(p - math.cos(2 * math.pi * j / n) * r) < 1e-12 for n in (4, 5, 12) for j in range(n) for p, r in zip(frog(n, w(n, j)), w(n, j))) and frog(4, (F(1, 2), 0, F(1, 2), 0)) == (0, F(1, 2), 0, F(1, 2)) and _all([(0.5 + 0.5 * math.cos(math.pi / 6), "0.933"), (0.5 + 0.5 * math.cos(math.pi / 12), "0.98296"), (lazy(12), "66.4"), (lazy(24), "268"), (lazy(24) / lazy(12), "4.0")]), says="(d) ½ + ½ cos(j · 360°/n). (e) 67 and about 268.")
    dogs = tuple(tuple(F(4 - k, 4) if i == k + 1 else F(k, 4) if i == k - 1 else 0 for k in range(5)) for i in range(5))
    a(13, _own(dogs, 1, (1, 4, 6, 4, 1)) and _own(dogs, -1, (1, -4, 6, -4, 1)) and _all([(25 + 25 * 0.96 ** 60, "27.2"), (0.96 ** 60, "0.0864"), (2 ** 50 / 1e15, "1.13"), (2 ** 50 / 31557600 / 1e6, "36")]), says="(d) $$1/2^n$$; 16 seconds and about 36 million years.")

    e = F(1, 11)
    simple, best = _walk(4, {(1, 2): F(1, 3), (2, 3): F(1, 3), (2, 4): F(1, 3), (3, 4): F(1, 3)}), lambda d: _walk(4, {(1, 2): 5 * e, (2, 3): 3 * e, (2, 4): 3 * e, (3, 4): d})
    away = lambda P, s, k: sum(abs(v - F(1, 4)) for v in _after(P, _unit(4)[s - 1], k)) / 2
    a("the paper by hand", _own(simple, F(2, 3), (2, 0, -1, -1)) and _own(simple, F(-1, 3), (1, -3, 1, 1)) and _own(simple, 0, (0, 0, 1, -1)) and _own(best(4 * e), 7 * e, (5, 1, -3, -3)) and _own(best(4 * e), -4 * e, (2, -4, 1, 1)) and all(_own(best(d), 8 * e - 2 * d, (0, 0, 1, -1)) and _own(best(d), 7 * e, (5, 1, -3, -3)) for d in (e / 2, 15 * e / 2, 3 * e)) and _all([(1 / math.log(1 / 0.6), "1.96"), (1 / math.log(1.5), "2.47"), (1 / math.log(11 / 7), "2.21"), (math.log(100) / math.log(1.5), "11.4"), (math.log(100) / math.log(11 / 7), "10.2"), (1 / math.log(7 / 3), "1.18"), (1 / math.log(1 / 0.931), "14.0"), (1 / math.log(1 / 0.88), "7.8"), (1 / math.log(1 / 0.796), "4.4")]), says="So d may be anything from 1/22 to 15/22.")
    a("not the fastest from place 2", _all([(away(simple, 2, 2), "0.083"), (away(best(4 * e), 2, 2), "0.105"), (away(simple, 2, 10), "0.00001"), (away(best(4 * e), 2, 10), "0.0015")]) and all(away(simple, 2, k) < away(best(4 * e), 2, k) for k in range(2, 20)), says="After ten steps it is 0.00001 against 0.0015.")
    s = F(1, 7)
    five = _walk(5, {(i, j): 2 * s for i in (1, 3) for j in (2, 4, 5)})
    links = {(1, 2), (1, 3), (1, 5), (2, 4), (2, 5), (3, 4), (3, 5), (4, 5)}
    a("third and fourth example", _own(five, 3 * s, (0, 1, 0, -1, 0)) and _own(five, 3 * s, (0, 1, 0, 0, -1)) and _own(five, s, (1, 0, -1, 0, 0)) and _trace(five) == 11 * s and close(_slem(_walk(5, {l: 1 / 4 for l in links})), 1 / 4) and close(_slem(_walk(5, {l: 1 / (4 if 5 in l else 3) for l in links})), 7 / 12), says="The cleverer rule, named after Metropolis and Hastings, gives 7/12.")


# ----- 12.13 orthogonality and least squares -----


def _normal(columns, b, k=0):
    """Least squares by the normal equations: the answer and the errors. k is added to the diagonal."""
    A = _flip(tuple(tuple(c) for c in columns))
    n = len(columns)
    left = _plus(_times(_flip(A), A), _scale(k, _unit(n)))
    x = _apply(_inverse(left), _apply(_flip(A), tuple(b)))
    return x, tuple(p - q for p, q in zip(b, _apply(A, x)))


def _right(columns, e, eps=1e-9):
    """Do the errors stand at right angles to every column?"""
    return all(abs(_dot(c, e)) < eps for c in columns)


def _foot(columns):
    """The projection matrix onto the span of independent columns."""
    A = _flip(tuple(tuple(c) for c in columns))
    return _times(A, _inverse(_times(_flip(A), A)), _flip(A))


@page(S + "orthogonality-and-least-squares/")
def _(a):
    pair, scale = ((1, 0, 1), (0, 1, 1)), (F(520), F(810), F(1390))
    x, e = _normal(pair, scale)
    a("hedgehogs", x == (540, 830) and e == (-20, -20, 20) and _dot(e, e) == 1200 and 60 ** 2 == 3600 and F(2 * 520 + 580, 3) == 540, says="The small hedgehog weighs about **540 grams**.")
    P = _foot(pair)
    back = _scale(F(1, 3), ((2, -1, 1), (-1, 2, 1)))
    A = _flip(pair)
    a("the matrix of 12.7", _times(_inverse(_times(_flip(A), A)), _flip(A)) == back and P == _scale(F(1, 3), ((2, -1, 1), (-1, 2, 1), (1, 1, 2))) and _times(P, P) == P and _flip(P) == P and _trace(P) == 2, says="twice the direct weighing, minus the second, plus the third")
    q2 = tuple(F(v) - F(1, 2) * u for u, v in zip(*pair))
    a("own part", q2 == (F(-1, 2), 1, F(1, 2)) and _dot(q2, scale) == 1245 and _dot(q2, q2) == F(3, 2) and F(1245) / F(3, 2) == 830, says="*That is already the weight of the large hedgehog.*")
    off = _inverse(((1, 0, 1), (0, 1, 1), (1, 1, 1)))
    a("scale with an offset", _apply(off, scale) == (580, 870, -60), says="*This also explains everything, and without any error.*")

    ones, way, read = (1,) * 5, (0, 1, 2, 3, 4), (F(100), F(86), F(75), F(61), F(48))
    line, err = _normal((ones, way), read)
    a("battery", line == (F(998, 10), F(-129, 10)) and err == tuple(F(v, 10) for v in (2, -9, 10, -1, -2)) and _dot(way, read) == 611 and sum(read) == 370 and _right((ones, way), err) and rounds_to(99.8 / 12.9, "7.74") and _dot((-2, -1, 0, 1, 2), read) == -129, says="**after 77 kilometres**")
    a("spread", _dot(err, err) == F(19, 10) and rounds_to(math.sqrt(1.9 / 3), "0.8") and 34 < math.sqrt(1200) < 35, says="= 0.8 per cent.")
    slip = (100, 86, 75, 16, 48)
    bad, worse = _normal((ones, way), tuple(F(v) for v in slip))
    size = lambda c, m: sum(abs(v - c - m * t) for t, v in zip(way, slip))
    through = [(F(slip[i] * j - slip[j] * i, j - i), F(slip[j] - slip[i], j - i)) for i in range(5) for j in range(i + 1, 5)]
    a("two digits swapped", bad == (F(998, 10), F(-174, 10)) and worse == tuple(F(v, 10) for v in (2, 36, 100, -316, 178)) and rounds_to(998 / 17.4, "57.4") and min(through, key=lambda q: size(*q)) == (100, -13) and size(100, -13) == 47, says="the battery seems to last for only 57 kilometres")

    meal, plan = ((F(10), F(4), F(2)), (F(4), F(2), F(14))), (F(48), F(20), F(50))
    x, e = _normal(meal, plan)
    got = tuple(p - q for p, q in zip(plan, e))
    fat = (F(48) - F(14 * 13, 170), F(20), F(50) - F(14, 170))
    share, part = _normal(tuple(tuple(v / t for v, t in zip(c, plan)) for c in meal), (F(1),) * 3)
    a("example 1", 120 * 216 - 76 ** 2 == 20144 and _all([(x[0], "3.561"), (x[1], "3.062"), (got[0], "47.86"), (got[1], "20.37"), (got[2], "49.99"), (e[0], "0.145"), (e[1], "-0.367"), (e[2], "0.011"), (_len(e), "0.395"), (14 / math.sqrt(1259), "0.395"), (fat[0], "46.93"), (share[0], "3.523"), (share[1], "3.065")]) and _cross(*meal) == (52, -132, 4) and _dot((13, -33, 1), fat) == 0 and max(abs(v) for v in part) < F(112, 10000), says="*The badger loses a gram of protein because someone chose another unit.*")

    turn = [math.radians(60 * k) for k in range(6)]
    three, warm = ((1,) * 6, tuple(map(math.cos, turn)), tuple(map(math.sin, turn))), (36.6, 36.2, 36.4, 36.9, 37.3, 37.4)
    x, e = _normal(three, warm)
    a("example 2", all(abs(_dot(p, q)) < 1e-12 for p, q in ((three[0], three[1]), (three[0], three[2]), (three[1], three[2]))) and _all([(_dot(c, c), s) for c, s in zip(three, ("6", "3", "3"))]) and _all([(x[0], "36.8"), (x[1], "-0.117"), (x[2], "-0.606"), (math.hypot(x[1], x[2]), "0.617"), (180 + math.degrees(math.atan(x[2] / x[1])), "259.1")]) and _all([(p, s) for p, s in zip(e, ("-0.083", "-0.017", "0.067", "-0.017", "-0.083", "0.133"))]), says="*The clock has not moved at all.*")
    five = tuple(c[:5] for c in three)
    y, r = _normal(five, warm[:5])
    a("example 2, one missing", _all([(y[0], "36.756"), (y[1], "-0.161"), (y[2], "-0.529"), (_dot(y, [c[5] for c in three]), "37.13"), (max(abs(v) for v in r), "0.022"), ((180 + math.degrees(math.atan(y[2] / y[1]))) / 15, "16.9"), (_dot(five[0], five[2]), "0.866"), (_dot(five[1], five[2]), "0.433"), (_dot(five[1], warm[:5]), "-19.05"), (_dot(five[2], warm[:5]), "30.57")]) and close((37.4 - _dot(y, [c[5] for c in three])) / max(abs(v) for v in r), 12), says="twelve times its largest error on those that it has seen")

    n, power = (4, 5, 6, 7, 8), tuple(F(v) for v in (45, 71, 106, 158, 224))
    x, e = _normal((ones, n), power)
    mean = sum(power) / 5
    whole = sum((v - mean) ** 2 for v in power)
    cube, e3 = _normal((ones, tuple(F(v ** 3, 100) for v in n)), power)
    bowl, e2 = _normal((ones, n, tuple(v * v for v in n)), power)
    a("example 3", x == (F(-1462, 10), F(445, 10)) and _all([(v, s) for v, s in zip(e, ("13.2", "-5.3", "-14.8", "-7.3", "14.2"))]) and _all([(whole, "20479"), (_dot(e, e), "676"), (100 * (1 - _dot(e, e) / whole), "97"), (x[0] + 12 * x[1], "388"), (cube[0], "20.3"), (cube[1], "39.9"), (cube[0] + F(1728, 100) * cube[1], "710"), (((600 - cube[0]) / cube[1] * 100) ** (1 / 3), "11.3"), (bowl[0], "89.4"), (bowl[1], "-38.6"), (bowl[2], "6.93"), (bowl[0] + 12 * bowl[1] + 144 * bowl[2], "623")]) and _all([(v, s) for v, s in zip(e3, ("-0.8", "0.9", "-0.4", "0.9", "-0.5"))]) and max(abs(v) for v in e2) < 1.65, says="*At 1,100 turns the hay gets dry.*")
    a("slanted shadows", F(1910, 2) == 955 and F(2200, 2) == 1100, says="955 and 2200/2 = 1100 grams")

    p1, b1 = ((1, 1, 1), (1, 0, -1)), (F(7), F(1), F(-2))
    x, e = _normal(p1, b1)
    a(1, x == (2, F(9, 2)) and e == (F(1, 2), -1, F(1, 2)) and tuple(p - q for p, q in zip(b1, e)) == (F(13, 2), 2, F(-5, 2)) and _dot(b1, (1, -2, 1)) == 3 and rounds_to(math.sqrt(1.5), "1.22"), says="(c) 1.22.")
    q = ((1, 1, 1, 1), (-3, -1, 1, 3), (1, -1, -1, 1))
    y4 = (F(1), F(2), F(2), F(5))
    s2, s3 = _normal(((1,) * 4, (0, 1, 2, 3)), y4)[1], _normal(((1,) * 4, (0, 1, 2, 3), (0, 1, 4, 9)), y4)[1]
    a(2, all(_dot(q[i], q[j]) == 0 for i, j in ((0, 1), (0, 2), (1, 2))) and [F(_dot(c, y4)) / _dot(c, c) for c in q] == [F(5, 2), F(3, 5), F(1, 2)] and s2 == tuple(F(v, 10) for v in (3, 1, -11, 7)) and s3 == tuple(F(v, 10) for v in (-2, 6, -6, 2)) and _dot(s2, s2) == F(18, 10) and _dot(s3, s3) == F(8, 10) and all(_dot((-1, 3, -3, 1), c) == 0 for c in q), says="It has fallen by 1.")
    t = lambda k: F(k, 10)
    six = [((t(2), t(4)), (t(4), t(8))), ((1, 1), (0, 0)), ((0, 1), (1, 0)), _scale(F(1, 3), ((2, -1, -1), (-1, 2, -1), (-1, -1, 2))), _unit(2)]
    flat = [_times(m, m) == m and _flip(m) == m for m in six]
    a(3, flat == [True, False, False, True, True] and _times(six[1], six[1]) == six[1] and _times(six[2], six[2]) == _unit(2) and [_trace(m) for m in (six[0], six[3])] == [1, 2] and _apply(six[3], (1, 1, 1)) == (0, 0, 0) and _times(six[3], six[3]) == six[3], says="(b) is a slanted shadow, (c) a mirror.")
    ring = _flip(((1, -1, 0, 0), (0, 1, -1, 0), (0, 0, 1, -1), (-1, 0, 0, 1)))
    a(4, all(_apply(ring, (205 + s, 70 + s, 225 + s, s)) == (205, -135, 155, -225) for s in (0, 30)) and tuple(v + 5 for v in (200, -140, 150, -230)) == (205, -135, 155, -225) and _rank(ring) == 3, says="205 in, 135 out, 155 in, 225 out.")
    w, e5 = _normal(((1, 2),), (F(1), F(3)))
    a(5, w == (F(7, 5),) and e5 == (F(-2, 5), F(1, 5)) and sum(e5) == F(-1, 5), says="Fit the points (1, 1) and (2, 3) with y = wx")

    chest, child = (0, 6, -6, 0, 0, 6, -6, 0), (1, 0, 0, 1, 0, 0, 1, 0)
    belly = tuple(F(c) + F(m, 2) for c, m in zip(child, chest))
    x, e = _normal((chest,), belly)
    low = tuple(m + F(2, 5) * c for m, c in zip(chest, child))
    z, left = _normal((low,), belly)
    beat = lambda k: 1 if k % 3 == 0 else 0
    a(6, belly == (1, 3, -3, 1, 0, 3, -2, 0) and _dot(belly, chest) == 66 and x == (F(66, 144),) and e == tuple(F(v, 4) for v in (4, 1, -1, 4, 0, 1, 3, 0)) and _dot(child, chest) == -6 and sum(beat(k) * (chest * 2)[k] for k in range(12)) == 0 and _dot(belly, low) == 66 and close(float(_dot(low, low)), 139.68) and _all([(z[0], "0.4725"), (z[0] * F(2, 5), "0.19")]) and _all([(v, s) for v, s in zip(left, ("0.81", "0.16", "-0.16", "0.81", "0", "0.16", "0.65", "0"))]), says="(b) At 1, 4 and 7.")
    bat, e7 = _normal(((1, 0, t(6)), (0, 1, t(8))), (F(4), F(3), t(53)))
    inside = sum(1 for k in range(8) if len({k & 1, (k >> 1) & 1, (k >> 2) & 1}) == 1)
    a(7, bat == (F(415, 100), F(32, 10)) and e7 == (F(-15, 100), F(-2, 10), F(1, 4)) and F(inside, 8) == F(1, 4) and all(t(6) * (4 - u) + t(8) * (3 - v) - (t(53) - t(6) * u - t(8) * v) == F(-1, 2) for u, v in ((0, 0), (4, 3), (9, -2))), says="(c) One quarter.")
    weigh = lambda rows: (sum(v / s ** 2 for v, s in rows) / sum(1 / s ** 2 for v, s in rows), 1 / math.sqrt(sum(1 / s ** 2 for v, s in rows)))
    one = weigh([(53, 1.5), (50, 0.5)])
    allin, step = weigh([(53, 1.5), (50, 0.5), (51, 1)]), weigh([one, (51, 1)])
    a(8, close(one[0], 50.3) and rounds_to(one[1], "0.47") and close(2.25 / 2.5, 0.9) and close(53 + 0.9 * (50 - 53), 50.3) and rounds_to(allin[0], "50.43") and rounds_to(allin[1], "0.43") and close(allin[0], step[0]) and close(allin[1], step[1]) and rounds_to(50 * 60 / 1500, "2") and rounds_to(math.sqrt(0.625), "0.79"), says="(d) 50.43 m both ways.")
    first, second = tuple(F(v) for v in (4, 5, 6, 7, 8)), tuple(F(v) for v in (4, 7, 6, 5, 8))
    to, e9 = _normal((ones, first), second)
    fro, _e = _normal((ones, second), first)
    at = lambda v: to[0] + to[1] * v
    a(9, to[1] == fro[1] == F(3, 5) and at(6) == 6 and at(8) == F(72, 10) and at(4) == F(48, 10) and at(11) == 9 and e9 == tuple(F(v, 5) for v in (-4, 8, 0, -8, 4)), says="(d) 9 was to be expected anyway.")
    app = lambda k: 100 - 20 * k + F(109, 12) * k ** 2 - F(7, 2) * k ** 3 + F(5, 12) * k ** 4
    four, _e = _normal(((1,) * 4, way[:4]), read[:4])
    a(10, [app(k) for k in range(7)] == [100, 86, 75, 61, 48, 50, 91] and four[0] + 4 * four[1] == F(97, 2) and four[1] == F(-128, 10) and 4 * 61 - 6 * 75 + 4 * 86 - 100 == 38, says="(d) The line predicts 48.5, the curve 38, measured were 48.")

    area = lambda f, m=20000: sum(f(-1 + (2 * k + 1) / m) for k in range(m)) * 2 / m
    para = lambda v: 3 / 16 + 15 / 16 * v * v
    miss = lambda v: abs(v) - para(v)
    a(11, all(abs(area(lambda v, g=g: miss(v) * g(v))) < 1e-7 for g in (lambda v: 1, lambda v: v, lambda v: v * v)) and abs(area(lambda v: (v * v - 1 / 3) ** 2) - 8 / 45) < 1e-7 and F(1, 6) / F(8, 45) == F(15, 16) and rounds_to(miss(8 / 15), "0.08") and max(abs(miss(k / 1000)) for k in range(1001)) == 3 / 16, says="(d) At 0, by 3/16.")
    H = _foot((ones, way))
    out = []
    for i in range(5):
        keep = [j for j in range(5) if j != i]
        u, _e = _normal((ones[:4], tuple(way[j] for j in keep)), tuple(read[j] for j in keep))
        out.append(read[i] - u[0] - u[1] * way[i])
    a(12, [H[i][i] for i in range(5)] == [F(1, 5) + F((k - 2) ** 2, 10) for k in range(5)] == [t(6), t(3), t(2), t(3), t(6)] and _trace(H) == 2 and out == [err[i] / (1 - H[i][i]) for i in range(5)] and _all([(v, s) for v, s in zip(out, ("0.5", "-1.29", "1.25", "-0.14", "-0.5"))]) and close(_foot(three)[5][5], 0.5), says="(d) 0.5, −1.29, 1.25, −0.14, −0.5.")
    def short(rows, need):
        return _apply(_flip(rows), _apply(_inverse(_times(rows, _flip(rows))), need))
    boat = ((F(1),) * 4, (F(-2), F(-1), F(1), F(2)))
    lame = tuple(r[:3] for r in boat)
    a(13, short(boat, (40, 20)) == (6, 8, 12, 14) and short(lame, (40, 20)) == (0, 10, 30) and short(lame, (40, 34)) == (-4, 9, 35) and sum(v * v for v in (6, 8, 12, 14)) == 440 and 15 ** 2 + 25 ** 2 == 850 and rounds_to(1000 / 440, "2.3"), says="sum of squares 1,000. (e)")

    C = ((1, 0.98), (0.98, 1))
    ridge = lambda g, k: _apply(_inverse(_plus(C, _scale(k, _unit(2)))), g)
    a("paper: count along", all(_near(ridge(g, k), v, 0.0051) for g, k, v in (((0.97, 0.91), 0, (1.97, -1.03)), ((0.97, 0.91), 0.1, (0.70, 0.20)), ((0.97, 0.93), 0, (1.48, -0.52)), ((0.97, 0.93), 0.1, (0.62, 0.29)))) and _own(C, 1.98, (1, 1)) and _all([(1 / 1.98 + 1 / 0.02, "50.5"), (2 / (1 - 0.98 ** 2), "50.5"), (math.sqrt(1 - 0.98 ** 2), "0.199")]), says="The small one is tamed.")
    far = lambda beta, k: sum((l * 0.01 + k * k * al * al) / (l + k) ** 2 for l, al in ((1.98, (beta[0] + beta[1]) / math.sqrt(2)), (0.02, (beta[0] - beta[1]) / math.sqrt(2))))
    a("paper: two truths", _all([(far((0.5, 0.5), 0), "0.505"), (far((0.5, 0.5), 0.1), "0.0196"), (far((1, -0.5), 0), "0.505"), (far((1, -0.5), 0.1), "0.800"), (0.01 / 1.125, "0.0089"), (far((0.5, 0.5), 0) / far((0.5, 0.5), 0.1), "26")]) and all(far((1, -0.5), k / 10000) < far((1, -0.5), 0) for k in range(1, 89)) and all(far((0.5, 0.5), k / 1000) < far((0.5, 0.5), 0) for k in range(1, 101)), says="*Now ridge makes it worse.*")


# ----- 12.14 symmetric matrices and quadratic forms -----


def _form(A, x):
    """The quadratic form x^T A x."""
    return _dot(x, _apply(A, x))


def _axes(A, eps=1e-9):
    """The eigenvalues of a symmetric 2x2 table, the smaller one first."""
    (a, b), (_c, d) = A
    r = math.hypot((a - d) / 2, b)
    return (a + d) / 2 - r, (a + d) / 2 + r


def _pivots(A):
    """The pivots of the staircase without swapping rows, or None if one of them is 0 too early."""
    m = [[F(v) if isinstance(v, int) else v for v in row] for row in A]
    out = []
    for i in range(len(m)):
        out.append(m[i][i])
        if m[i][i] == 0:
            return out if i == len(m) - 1 else None
        for r in range(i + 1, len(m)):
            f = m[r][i] / m[i][i]
            m[r] = [p - f * q for p, q in zip(m[r], m[i])]
    return out


def _outer(q):
    """The projection onto the line of q, exactly."""
    n = F(_dot(q, q))
    return tuple(tuple(a * b / n for b in q) for a in q)


@page(S + "symmetric-matrices-and-quadratic-forms/")
def _(a):
    A = ((7, -4), (-4, 1))
    E = lambda x, y: 7 * x * x - 8 * x * y + y * y
    seen = [((1, 0), 7), ((0, 1), 1), ((1, 1), 0), ((1, 2), -5), ((1, -1), 16), ((2, 4), -20)]
    a("lamp", all(E(*v) == n == _form(A, v) for v, n in seen), says="*There it is.*")
    a("lamp turned", _own(A, 9, (2, -1)) and _own(A, -1, (1, 2)) and _dot((2, -1), (1, 2)) == 0 and all(E(x, y) == F(9 * (2 * x - y) ** 2 - (x + 2 * y) ** 2, 5) for x in range(-3, 4) for y in range(-3, 4)), says="*The mixed term is gone.*")
    a("sum of shadows", _plus(_scale(9, _outer((2, -1))), _scale(-1, _outer((1, 2)))) == A, says="*Take this apart, change the weights as you like, and put it together again.*")
    a("pivots of the lamp", _pivots(A) == [7, F(-9, 7)] and rounds_to(-9 / 7, "-1.29") and all(E(x, y) == 7 * (x - F(4, 7) * y) ** 2 - F(9, 7) * y * y for x in range(-2, 3) for y in range(-2, 3)), says="*The pivots are the same numbers.*")
    a("round the circle", all(-1 - 1e-9 <= E(math.cos(t / 50), math.sin(t / 50)) <= 9 + 1e-9 for t in range(320)), says="They have to, and they say nothing about the ends.")
    P = lambda x, y: 90 - 3 * x * x + 8 * x * y - 3 * y * y
    a("baker", [P(1, 0), P(-1, 0), P(0, 1), P(0, -1), P(1, 1)] == [87, 87, 87, 87, 92] and _own(((-3, 4), (4, -3)), 1, (1, 1)) and _own(((-3, 4), (4, -3)), -7, (1, -1)), says="gives 90 − 3 + 8 − 3 = **92 points**")
    a("valley of 9.3", _own(((8, 6), (6, 8)), 14, (1, 1)) and _own(((8, 6), (6, 8)), 2, (1, -1)) and F(14, 2) == 7, says="*Those were the eigenvalues, and the sum and the difference were the eigenvectors (1, 1) and (1, −1).*")
    a("far-out test", all(q * q - 4 * p * r == -4 * _det(((F(p), F(q, 2)), (F(q, 2), F(r)))) for p in range(-3, 4) for q in range(-3, 4) for r in range(-3, 4)), says="A view from far away has become a proof.")

    K = ((5, 2), (2, 8))
    k = 1 / math.sqrt(5)
    tip = (6 * k, -3 * k)
    top = max(math.sqrt(36 / _form(K, (math.cos(t / 5000), math.sin(t / 5000)))) * math.cos(t / 5000) for t in range(-8000, 8000))
    a("kayak", _own(K, 4, (2, -1)) and _own(K, 9, (1, 2)) and close(_form(K, tip), 36) and rounds_to(tip[0], "2.683") and rounds_to(tip[1], "-1.342") and rounds_to(6 * math.pi, "18.8") and close(top, math.sqrt(8), 1e-6) and rounds_to(top, "2.83") and rounds_to(math.sqrt(7.2), "2.68") and close(_form(K, (math.sqrt(8), -math.sqrt(8) / 4)), 36), says="Then 4.5x² = 36, so x = √8 = **2.83** kilometres.")
    lamp = lambda p, h: ((p + h, -h), (-h, h - 3))
    a("lamp parts", lamp(3, 4) == A and all(_det(lamp(3, h)) == -9 for h in range(1, 60)) and all(_det(lamp(p, h)) == p * h - 3 * p - 3 * h for p in range(20) for h in range(20)) and lamp(3, 8) == ((11, -8), (-8, 5)), says="*Always −9, whatever h is.*")
    a("lower spring", all((_axes(lamp(p, 4))[0] > 1e-9) == (p > 12) for p in range(40)) and lamp(12, 4) == ((16, -4), (-4, 1)) and _apply(lamp(12, 4), (1, 4)) == (0, 0), says="four times as much as now")
    low, high = _axes(lamp(20, 4))
    a("twenty", rounds_to(low, "0.32") and rounds_to(high, "24.68") and rounds_to((24 - low) / 4, "5.9"), says="only a third of the smaller single test")
    a("stiff rod", all((_det(lamp(6, h)) > 0) == (h > 6) for h in range(3, 30)) and F(3 * 6, 6 - 3) == 6, says="With p = 6, for example, h must be above 6.")
    c = math.cos(math.radians(115))
    G = lambda c, n: tuple(tuple(1.0 if i == j else c for j in range(n)) for i in range(n))
    piv = _pivots(G(c, 4))
    a("four tubes", rounds_to(c, "-0.4226") and rounds_to(4 - 12 * 0.4226, "-1.07") and rounds_to(4 + 12 * c, "-1.07") and rounds_to(3 + 6 * c, "0.46") and _own(G(-0.25, 4), 0.25, (1, 1, 1, 1)) and _own(G(-0.25, 4), 1.25, (1, -1, 0, 0)), says="*A squared length cannot be negative.*")
    a("pivots of the tubes", [round(v, 3) for v in piv[:3]] == [1, 0.821, 0.381] and rounds_to(piv[3], "-2.46") and min(_pivots(G(c, 3))) > 0, says="The first three pass, and the fourth gives the alarm.")
    c2 = math.cos(math.radians(100))
    a("angle of methane", rounds_to(math.degrees(math.acos(-1 / 3)), "109.5") and rounds_to(1 + 3 * c2, "0.479") and rounds_to(1 - c2, "1.174") and min(_pivots(G(c2, 4))) > 0, says="So the only angle for four tubes in a knot is 109.5°")
    a("mistakes", 5 + 4 + 8 == sum(map(sum, K)) and _form(((5, 4), (0, 8)), (3, -2)) == _form(K, (3, -2)) and _form(((1, 2), (2, 1)), (1, -1)) == -2, says="Both must give the same, here 17.")

    B1 = ((1, 0, 2), (0, -1, -3), (2, -3, 2))
    three = lambda x, y, z: x * x - y * y + 2 * z * z + 4 * x * z - 6 * y * z
    a(1, _form(((3, 5), (5, 3)), (2, 7)) == 3 * 4 + 10 * 14 + 3 * 49 and all(_form(B1, (x, y, z)) == three(x, y, z) for x in range(-2, 3) for y in range(-2, 3) for z in range(-2, 3)) and all(_form(((1, 7), (-1, 2)), v) == _form(((1, 3), (3, 2)), v) for v in ((1, 0), (0, 1), (1, 1), (2, -3))) and _det(((1, 3), (3, 2))) == -7 and 3 ** 2 - 4 * 9 < 0, says="Its determinant is 2 − 9 = −7, so it is a saddle.")
    M = ((2, -2), (-2, 5))
    P1, P2 = _outer((2, 1)), _outer((1, -2))
    r6 = math.sqrt(6)
    S6 = tuple(tuple(float(p) + r6 * float(q) for p, q in zip(u, v)) for u, v in zip(P1, P2))
    a(2, _plus(P1, _scale(6, P2)) == M and _inverse(M) == _scale(F(1, 6), ((5, 2), (2, 2))) and _power(M, 3) == ((44, -86), (-86, 173)) and _det(_power(M, 3)) == 216 and _near(_times(S6, S6)[0], M[0]) and _near(_times(S6, S6)[1], M[1]) and _plus(_scale(2, P1), _scale(3, P2)) == _scale(F(1, 5), ((11, -2), (-2, 14))) and _plus(_scale(-2, P1), _scale(3, P2)) == _plus(M, _scale(-3, _unit(2))), says="*Just change the weights.*")
    kind = lambda T: tuple(int(v > 1e-9) - int(v < -1e-9) for v in _axes(T))
    H = F(1, 2)
    a(3, kind(((2, 1), (1, 2))) == (1, 1) and kind(((1, 3), (3, 9))) == (0, 1) and kind(((-1, 2), (2, -5))) == (-1, -1) and kind(((0, H), (H, 0))) == (-1, 1) and kind(((4, 2), (2, -1))) == (-1, 1) and _apply(((1, 0, -1), (0, 1, 0), (-1, 0, 1)), (1, 0, 1)) == (0, 0, 0) and _det(((-1, 2), (2, -5))) == 1, says="It is (x − z)² + y².")
    X, Y = ((1, 0), (0, 2)), ((0, 1), (1, 0))
    a(4, _form(((1, 2), (2, 1)), (1, -1)) == -2 and _times(X, Y) == ((0, 1), (2, 0)) and _flip(_times(X, Y)) != _times(X, Y) and _det(((1, 0, 0), (0, -1, 0), (0, 0, -1))) == 1 and all(_axes(T)[1] >= max(T[0][0], T[1][1]) for T in (A, K, M)) and close(_axes(_plus(A, _scale(5, _unit(2))))[0], 4), says="*So the diagonal gives you a first estimate for free.*")
    C = ((2, 2), (2, -1))
    near = tuple(math.sqrt(8) * v / math.sqrt(5) for v in (2, 1))
    a(5, 4 ** 2 + 4 * 2 == 24 and _det(C) == -6 and _own(C, 3, (2, 1)) and _own(C, -2, (1, -2)) and close(_form(C, near), 24) and rounds_to(near[0], "2.53") and rounds_to(near[1], "1.26") and all((_axes(((2, 2), (2, F(j, 4))))[0] > 1e-9) == (j > 8) for j in range(-8, 30)) and rounds_to(math.sqrt(8), "2.83"), says="*two parallel lines*")
    I = ((177, -104), (-104, 177))
    inv = _inverse(I)
    way = _apply(inv, (0, -1))
    a(6, _own(I, 281, (1, -1)) and _own(I, 73, (1, 1)) and 41 <= 100 * 73 / 177 < 42 and way[0] * 177 == way[1] * 104 and way[0] < 0 and rounds_to(354 / 73, "4.8") and _plus(I, ((177, 104), (104, 177))) == _scale(354, _unit(2)), says="*It moves not only in the direction in which you push.*")
    patch = lambda gs: tuple(tuple(sum(g[i] * g[j] for g in gs) for j in range(2)) for i in range(2))
    edge, chim = patch([(1, 2), (2, 4), (2, 4), (1, 2)]), patch([(3, 1), (3, 1), (-1, 2), (-1, 2)])
    score = lambda T: _det(T) - F(1, 20) * _trace(T) ** 2
    lo, hi = _axes(chim)
    a(7, edge == ((10, 20), (20, 40)) and _own(edge, 50, (1, 2)) and _own(edge, 0, (2, -1)) and chim == ((20, 2), (2, 10)) and rounds_to(hi, "20.4") and rounds_to(lo, "9.6") and score(edge) == -125 and score(chim) == 151, says="*A corner is a place where the smallest eigenvalue is large.*")
    ice, soup = (3, 1, -1, -3), (-2, 1, -1, 2)
    T = ((F(_dot(ice, ice), 4), F(_dot(ice, soup), 4)), (F(_dot(ice, soup), 4), F(_dot(soup, soup), 4)))
    mix = lambda s, x: s[0] * x * x + s[1] * x * (1 - x) + s[2] * (1 - x) ** 2
    own8 = (F(5), F(-5), F(5, 2))
    best = min((F(j, 100) for j in range(101)), key=lambda x: mix(own8, x))
    a(8, T == ((5, F(-5, 2)), (F(-5, 2), F(5, 2))) and best == F(2, 5) and mix(own8, best) == F(1, 2) and rounds_to(100 * math.sqrt(0.5), "71") and rounds_to(100 * math.sqrt(5), "224") and rounds_to(100 * math.sqrt(2.5), "158") and _apply(T, (F(2, 5), F(3, 5))) == (H, H) and all(mix((5, 5, F(5, 2)), F(j, 20)) == F(5, 2) * F(j, 20) ** 2 + F(5, 2) for j in range(21)) and tuple(F(2, 5) * p + F(3, 5) * q for p, q in zip(ice, soup)) == (0, 1, -1, 0), says="*Less than half of what the calmer product alone has.*")
    W = ((1, -1, 0), (-1, 2, -1), (0, -1, 1))
    a(9, all(_form(W, v) == (v[1] - v[0]) ** 2 + (v[2] - v[1]) ** 2 for v in ((1, 4, 2), (3, -1, 0))) and _own(W, 0, (1, 1, 1)) and _own(W, 1, (1, 0, -1)) and _own(W, 3, (1, -2, 1)) and rounds_to(math.sqrt(3), "1.73") and _pivots(((2, -1, 0), (-1, 2, -1), (0, -1, 1))) == [2, F(3, 2), F(1, 3)] and _pivots(W)[-1] == 0, says="*All three are positive, so it is a bowl.*")
    rows = ((1, 0), (0, 1), (F(3, 5), F(4, 5)))
    N = _times(_flip(rows), rows)
    a(10, N == ((F(136, 100), F(48, 100)), (F(48, 100), F(164, 100))) and _det(N) == 2 and _own(N, 1, (4, -3)) and _own(N, 2, (3, 4)) and rounds_to(20 / math.sqrt(2), "14") and _plus(N, _outer((4, -3))) == _scale(2, _unit(2)) and _dot(_apply(rows, (F(4, 5), F(-3, 5))), _apply(rows, (F(4, 5), F(-3, 5)))) == 1, says="A new measurement helps most in the direction of the smallest eigenvalue.")
    g = lambda t: 300 * math.cos(t) ** 2 + 320 * math.sin(t) * math.cos(t) + 60 * math.sin(t) ** 2
    a(11, close(g(0), 300) and close(g(math.pi / 4), 340) and close(g(math.pi / 2), 60) and _own(((300, 160), (160, 60)), 380, (2, 1)) and _own(((300, 160), (160, 60)), -20, (1, -2)) and rounds_to(math.degrees(math.atan(0.5)), "26.6") and close(max(g(j / 1000) for j in range(3142)), 380, 1e-3) and math.hypot(1.5, 2) == 2.5, says="*There are your right angles again.*")
    Ks, Ms = ((5, -4), (-4, 8)), ((1, 0), (0, 4))
    Ni = ((1, 0), (0, H))
    a(12, _times(Ni, Ks, Ni) == ((5, -2), (-2, 2)) and _own(((5, -2), (-2, 2)), 1, (1, 2)) and _own(((5, -2), (-2, 2)), 6, (2, -1)) and _apply(Ks, (1, 1)) == _apply(Ms, (1, 1)) and _apply(Ks, (4, -1)) == (24, -24) == _apply(_scale(6, Ms), (4, -1)) and _dot((1, 1), _apply(Ms, (4, -1))) == 0 and _dot((1, 1), (4, -1)) == 3, says="*They are at right angles if you measure with the masses.*")
    R = ((2, 1, -1), (0, 3, 1), (0, 0, 1))
    Gg = lambda s: ((4, 2, -2), (2, 10, 2), (-2, 2, s))
    a(13, _times(_flip(R), R) == Gg(3) and _pivots(Gg(3)) == [4, 9, 1] and _apply(Gg(2), (2, -1, 3)) == (0, 0, 0) and all((_pivots(Gg(F(j, 4)))[-1] > 0) == (j > 8) for j in range(-8, 30)), says="*So whenever R can be found, there are arrows for this table.*")

    a("crawling", rounds_to(math.log(1000) / math.log(1.002), "3457") and rounds_to(2.5 / 2.48, "1.008") and round(math.log(1000) / math.log(2.5 / 2.48), -1) == 860 and 2 ** 10 == 1024 and [close(1 - 0.1 * v, w) for v, w in ((10, 0), (-2, 1.2), (-0.02, 1.002))] == [True] * 3 and 2.5 / 12.5 == 0.2 and 2.5 / 0.5 == 5, says="*Such weak slopes are what looks like a plateau from outside.*")
    Hh = _scale(2, A)
    s = _apply(Hh, (1, 1))
    size = _plus(_scale(18, _outer((2, -1))), _scale(2, _outer((1, 2))))
    step = _apply(_inverse(size), s)
    a("one step", s == (6, -6) and close(E(0.7, 1.3), -2.16) and size == ((F(148, 10), F(-64, 10)), (F(-64, 10), F(52, 10))) and _det(size) == 36 and step == (F(-1, 5), F(-7, 5)) and E(F(6, 5), F(12, 5)) == F(-72, 10), says="*Newton has gained nothing at all, and it will never move again.*")
    a("lemma without the word symmetric", _form(((1, 10), (0, -1)), (1, 1)) == 10 and _trace(((1, 10), (0, -1))) == 0 and _det(((1, 10), (0, -1))) == -1, says="**10 ≤ 2 is false.**")
    a("cone", rounds_to((1 - math.sqrt(0.5)) / 2, "0.146"), says="*Eigenvalues are not coins.")
    a("monkey saddle", all(close((lambda f: (f(1e-3, 0) - 2 * f(0, 0) + f(-1e-3, 0)) / 1e-6)(q), 0, 1e-6) for q in (lambda x, y: x ** 3 - 3 * x * y * y, lambda y, x: x ** 3 - 3 * x * y * y)), says="*If an eigenvalue is 0, the form does not decide what the landscape does in this direction.")


# ----- 12.15 the singular value decomposition -----


def _sigmas(A):
    """The singular values of a matrix with two rows or two columns, the larger one first."""
    left = _times(_flip(A), A) if len(A[0]) == 2 else _times(A, _flip(A))
    small, large = _axes(left)
    return math.sqrt(large), math.sqrt(max(small, 0))


def _size(A):
    """The square of the length of a matrix."""
    return sum(v * v for row in A for v in row)


def _layer(c, u, v):
    """c times the table of products of u and v."""
    return tuple(tuple(c * p * q for q in v) for p in u)


@page(S + "the-singular-value-decomposition/")
def _(a):
    t = lambda v: F(v, 10)
    M = ((t(12), t(4)), (t(11), t(12)))
    v1, v2, u1, u2 = (t(8), t(6)), (t(-6), t(8)), (t(6), t(8)), (t(-8), t(6))
    a("slab", _det(M) == 1 and _apply(M, v1) == (t(12), t(16)) and _apply(M, v2) == (t(-4), t(3)) and _dot(_apply(M, v1), _apply(M, v2)) == 0 and rounds_to(math.hypot(1.2, 1.1), "1.63") and rounds_to(math.hypot(0.4, 1.2), "1.26"), says="**They still stand at a right angle.**")
    ang = lambda x: math.degrees(_angle(_apply(M, (math.cos(x), math.sin(x))), _apply(M, (-math.sin(x), math.cos(x)))))
    unit = math.degrees(1) if ang(0) > 180 else 1
    grow = [ang(j / 100) / unit for j in range(0, 158)]
    a("the cross", rounds_to(grow[0], "29") and rounds_to(180 - grow[0], "151") and grow[0] < 90 < grow[-1] and close(ang(math.atan2(3, 4)) / unit, 90) and rounds_to(math.degrees(math.atan2(3, 4)), "36.9"), says="*The angle has grown from 29° to 151° without a jump.")
    G = _times(_flip(M), M)
    a("the pair", G == ((F(265, 100), F(18, 10)), (F(18, 10), F(16, 10))) and _own(G, 4, (4, 3)) and _own(G, F(1, 4), (-3, 4)), says="*They are the squares of the stretches,*")
    a("three factors", _plus(_layer(2, u1, v1), _layer(F(1, 2), u2, v2)) == M and _layer(2, u1, v1) == ((F(96, 100), F(72, 100)), (F(128, 100), F(96, 100))) and _layer(F(1, 2), u2, v2) == ((F(24, 100), F(-32, 100)), (F(-18, 100), F(24, 100))) and _size(_layer(2, u1, v1)) == 4, says="0.9216 + 0.5184 + 1.6384 + 0.9216 = 4")
    big, small = _pair(M)
    a("eigenvalues of the slab", rounds_to(float(big), "1.86") and rounds_to(float(small), "0.54"), says="Here the eigenvalues are 1.86 and 0.54, and the largest stretch is 2.")

    phi = (1 + math.sqrt(5)) / 2
    C = ((1, 1), (0, 1))
    s = _sigmas(C)
    a("cards", _times(_flip(C), C) == ((1, 1), (1, 2)) and close(s[0], phi) and close(s[1], 1 / phi) and _near(_apply(C, (1, phi)), (phi * phi, phi)) and _near(_apply(C, (-phi, 1)), (1 - phi, 1)) and rounds_to(math.degrees(math.atan(phi)), "58.3") and rounds_to(math.degrees(math.atan(1 / phi)), "31.7") and rounds_to(math.degrees(math.atan(phi) - math.atan(1 / phi)), "26.6"), says="*The long axis lies much flatter than 45°.*")
    far = _sigmas(((1, 10), (0, 1)))
    a("pushed further", rounds_to(far[0], "10.1") and rounds_to(far[1], "0.099") and close(far[0] - far[1], 10) and rounds_to(math.degrees(math.atan(far[1])), "5.7"), says="the long axis lies at 5.7°")
    K = ((22, 76, 74), (98, 134, 76), (161, 98, 22))
    L1, L2, L3 = _layer(30, (1, 2, 2), (2, 2, 1)), _layer(10, (2, 1, -2), (-2, 1, 2)), _layer(1, (2, -2, 1), (1, -2, 2))
    a("kiosks", _apply(K, (2, 2, 1)) == (270, 540, 540) and _apply(_flip(K), (1, 2, 2)) == (540, 540, 270) and _apply(K, (-2, 1, 2)) == (180, 90, -180) and _apply(K, (1, -2, 2)) == (18, -18, 9) and _cross((2, 2, 1), (-2, 1, 2)) == (3, -6, 6) and _plus(L1, L2, L3) == K, says="*Is it really a singular pair?*")
    a("two layers", L1 == ((60, 60, 30), (120, 120, 60), (120, 120, 60)) and L2 == ((-40, 20, 40), (-20, 10, 20), (40, -20, -40)) and _plus(L1, L2) == ((20, 80, 70), (100, 130, 80), (160, 100, 20)) and _size(K) == 81081 == 270 ** 2 + 90 ** 2 + 81 and rounds_to(math.sqrt(8181), "90.4") and rounds_to(100 * 72900 / 81081, "90") and _size(L3) == 81, says="This is the nearest table of rank 2.")
    a("lake", _mix((30, -10), ((2, 2, 1), (-2, 1, 2))) == (80, 50, 10) and 2 * 7 == 14 and 2 * (1000 + 500 + 1) == 3002, says="*That is how a shop guesses what you like")
    fish = ((3, 4), (-2, -1), (-3, 0), (2, -3))
    scaled = lambda p, q: _times(_flip(tuple((p * x, q * y) for x, y in fish)), tuple((p * x, q * y) for x, y in fish))
    g, m = _axes(scaled(1, 10)), _axes(scaled(F(10), F(1, 100)))
    a("trout", scaled(1, 1) == ((26, 8), (8, 26)) and scaled(1, 10) == ((26, 80), (80, 2600)) and rounds_to(g[1], "2602.5") and rounds_to(g[0], "23.5") and rounds_to(100 * g[1] / sum(g), "99.1") and rounds_to(80 / (g[1] - 26), "0.03") and rounds_to(100 * m[1] / sum(m), "99.9999") and [x - y for x, y in fish] == [-1, -1, -3, 5] and _own(((26, 8), (8, 26)), 34, (1, 1)) and _own(((26, 8), (8, 26)), 18, (1, -1)), says="Fish D jumps out at once.")

    pairs = [(((3, 0), (0, -2)), (3, 2)), (((0, -2), (5, 0)), (5, 2)), (_turn(20), (1, 1)), (((1, 1), (1, 1)), (2, 0)), (((0, 0, 4), (0, 1, 0)), (4, 1))]
    a(1, all(_near(_sigmas(T), w, 1e-7) for T, w in pairs) and math.hypot(3, 4) == 5, says="A singular value is never negative.")
    A2 = ((6, -2), (7, 6))
    a(2, _times(_flip(A2), A2) == ((85, 30), (30, 40)) and _near(_sigmas(A2), (10, 5)) and _apply(A2, (2, 1)) == (10, 20) and _apply(A2, (-1, 2)) == (-10, 5) and _det(A2) == 50 and _size(A2) == 125 and close(abs(_pair(A2)[0] - 6), math.sqrt(14)) and 144 - 200 < 0, says="**A surviving right angle always exists, a direction that stays the same does not.**")
    A3, near = ((3, 0), (4, 5)), ((F(3, 2), F(3, 2)), (F(9, 2), F(9, 2)))
    a(3, _near(_sigmas(A3), (math.sqrt(45), math.sqrt(5))) and _det(near) == 0 and _size(_plus(A3, _scale(-1, near))) == 5 and _det(((3, 3.75), (4, 5))) == 0 and rounds_to(math.sqrt(5), "2.24") and rounds_to(math.sqrt(45), "6.71"), says="*The theorem counts squares and treats all entries alike.*")
    Z = ((0, 1), (0, 0))
    a(4, _sigmas(Z) == (1, 0) and _times(Z, Z) == ((0, 0), (0, 0)) and all(_near(_sigmas(T), _sigmas(_flip(T))) and close(_sigmas(_inverse(T))[0], 1 / _sigmas(T)[1]) and abs(_pair(T)[0]) <= _sigmas(T)[0] + 1e-9 for T in (A2, A3, C)) and _sigmas(_plus(A2, A3))[0] <= _sigmas(A2)[0] + _sigmas(A3)[0] and _near(_sigmas(_turn(90)), (1, 1)) and rounds_to(math.sqrt(50), "7.07"), says="The order is reversed: the smallest σ gives the largest one of the inverse.")
    lamp = ((1, 1, 0), (0, 1, 1))
    a(5, _near(_sigmas(lamp), (math.sqrt(3), 1)) and _apply(_flip(lamp), (1, 1)) == (1, 2, 1) and _apply(_flip(lamp), (1, -1)) == (1, 0, -1) and _apply(lamp, (1, -1, 1)) == (0, 0) and _apply(lamp, (2, 1, -1)) == (3, 0) and _dot((2, 1, -1), (1, -1, 1)) == 0 and _apply(_flip(lamp), _apply(_inverse(_times(lamp, _flip(lamp))), (3, 0))) == (2, 1, -1), says="It would cost squares and bring nothing.")
    leg = lambda d: ((2 * math.cos(math.radians(d)), math.cos(math.radians(d))), (0, -math.sin(math.radians(d))))
    squat, straight = _sigmas(leg(60)), _sigmas(leg(10))
    a(6, _near(squat, (math.sqrt(1.5), math.sqrt(0.5))) and rounds_to(squat[0], "1.22") and rounds_to(squat[1], "0.71") and rounds_to(straight[0], "2.20") and rounds_to(straight[1], "0.155") and rounds_to(math.sin(math.radians(60)), "0.87") and rounds_to(math.sin(math.radians(10)), "0.17") and 4.9 < math.sin(math.radians(60)) / math.sin(math.radians(10)) < 5.1, says="*Where the foot is slow, it is strong. Where it is fast, it is weak.*")
    ray = ((F(67, 100), F(27, 100)), (F(22, 100), F(18, 100)))
    r = _sigmas(ray)
    wrong = _apply(_inverse(ray), (F(2, 100), F(-2, 100)))
    second = _sigmas(((0.31, 0.20), (0.22, 0.18)))
    a(7, _apply(ray, (1, 20)) == (F(607, 100), F(382, 100)) and _det(ray) == F(612, 10000) and rounds_to(r[0], "0.772") and rounds_to(r[1], "0.079") and 9.5 < r[0] / r[1] < 10 and rounds_to(float(wrong[0]), "0.147") and rounds_to(float(wrong[1]), "-0.29") and rounds_to(2 / 6.07, "0.3") and rounds_to(2 / 3.82, "0.5") and rounds_to(second[0], "0.465") and rounds_to(second[1], "0.025") and 3 < r[1] / second[1] < 3.2 and rounds_to(100 * math.hypot(*map(float, wrong)) / math.hypot(1, 20), "1.6") and rounds_to(0.2205 / math.hypot(0.491, 0.2205), "0.41"), says="In this direction the machine is nearly blind.")
    rest = math.pi ** 2 / 6 - sum(1 / k ** 2 for k in range(1, 51))
    a(8, 50 * 5001 == 250050 and rounds_to(100 * 250050 / 6e6, "4.2") and _rank(((0, 1, 0), (1, 0, 1), (0, 1, 0))) == 2 and 50 * 201 > 10 ** 4 and rounds_to(100 * math.sqrt(0.5), "71") and rounds_to(rest, "0.0198") and rounds_to(1 / 50.5, "0.0198") and rounds_to(100 * rest * 6 / math.pi ** 2, "1.2") and rounds_to(100 * math.sqrt(rest * 6 / math.pi ** 2), "11"), says="*The distance is still 71 per cent of the whole length*")
    plan, stones = ((5, 0), (-5, 5), (0, -5)), ((t(42), t(29)), (t(-71), t(13)), (t(29), t(-42)))
    H = tuple(tuple(sum(p[i] * q[j] for p, q in zip(plan, stones)) for j in range(2)) for i in range(2))
    turn = math.degrees(math.atan2(H[0][1] - H[1][0], H[0][0] + H[1][1]))
    miss = lambda R, qs: sum((float(q[0]) - w[0]) ** 2 + (float(q[1]) - w[1]) ** 2 for q, w in ((q, _apply(R, p)) for p, q in zip(plan, qs)))
    back = tuple((-q[0], q[1]) for q in stones)
    a(9, H == ((t(565), 8), (-50, t(275))) and rounds_to(turn, "34.6") and rounds_to(miss(_turn(turn), stones), "0.04") and min(miss(_turn(d), stones) for d in range(0, 360)) >= miss(_turn(turn), stones) and rounds_to(min(miss(_turn(d / 4), back) for d in range(0, 1440)), "102") and close(sum(_sigmas(H)), math.hypot(84, 58)) and _size(stones) == t(1042) and _size(plan) == 100, says="det R = −1 in place of 1")
    W = ((8, -1), (11, 8))
    a(10, _times(_flip(W), W) == ((185, 80), (80, 65)) and _near(_sigmas(W), (15, 5)) and _apply(W, (2, 1)) == (15, 30) and _apply(W, (-1, 2)) == (-10, 5) and _det(W) == 75 and (_apply(W, (1, 1))[0], _apply(W, (1, -1))[0]) == (7, 9), says="*Each message arrives alone, as if it had a wire of its own.*")
    stretch = _plus(_layer(2, v1, v1), _layer(F(1, 2), v2, v2))
    R = _plus(_layer(1, u1, v1), _layer(1, u2, v2))
    a(11, stretch == ((F(146, 100), F(72, 100)), (F(72, 100), F(104, 100))) and _times(R, stretch) == M and _times(stretch, stretch) == G and rounds_to(math.degrees(math.atan2(R[1][0], R[0][0])), "16.26") and rounds_to(math.degrees(math.atan(0.7 / 2.4)), "16.26") and rounds_to(math.degrees(math.atan(-0.5)), "-26.6"), says="*That is the hidden turn of Example 1.*")
    blind = lambda n: tuple(tuple(int(i == j) - int(i < j) for j in range(n)) for i in range(n))
    powers = lambda n: tuple(2 ** (n - 2 - j) if j < n - 1 else 1 for j in range(n))
    holed = lambda n: blind(n)[:-1] + ((F(-1, 2 ** (n - 2)),) + blind(n)[-1][1:],)
    a(12, powers(5) == (8, 4, 2, 1, 1) and _det(blind(5)) == 1 and all(_apply(blind(n), powers(n)) == (0,) * (n - 1) + (1,) and set(_apply(holed(n), powers(n))) == {0} for n in (5, 30)) and _det(holed(5)) == 0 and rounds_to(_len(powers(5)), "9.27") and rounds_to(1 / math.sqrt(86), "0.108") and 1 / _len(powers(30)) < 4e-9 and 2 ** 28 > 268e6 and rounds_to(1e9 / 2 ** 28, "3.7") and rounds_to(1 / math.sqrt(_largest(_times(_inverse(_flip(blind(5))), _inverse(blind(5))))), "0.093"), says="*The table is that close to one without an inverse, and you do not see it.*")
    wall = ((-3, -2), (-2, 0), (2, 0), (3, 2))
    Q = _times(_flip(wall), wall)
    a(13, Q == ((26, 12), (12, 8)) and _own(Q, 32, (2, 1)) and _own(Q, 2, (1, -2)) and sum(F(_dot(p, (1, -2)) ** 2, 5) for p in wall) == 2 and rounds_to(12 / 26, "0.46") and rounds_to(8 / 12, "0.67"), says="*The line of the wall lies between them.*")

    l = math.sqrt(81081)
    a("their bound", rounds_to(l, "284.7") and rounds_to(284.7 * math.sqrt(2 / 3), "232.5") and rounds_to(284.7 * math.sqrt(1 / 3), "164.4") and rounds_to(math.sqrt(270 ** 2 + 81), "270.1") and rounds_to(math.sqrt(270 ** 2 + 90 ** 2), "284.6"), says="The two others are **saddles**.")
    B = _plus(L1, L2)
    a("best for the product too", _plus(_layer(F(270 ** 2, 9), (1, 2, 2), (1, 2, 2)), _layer(F(90 ** 2, 9), (2, 1, -2), (2, 1, -2))) == _times(B, _flip(B)), says="*Squares of numbers that are not negative keep their order.*")
    tilt = lambda e: _layer(90 / _len((2 + e, 1 + 2 * e, -2 + 2 * e)) / _len((-2 + 2 * e, 1 + 2 * e, 2 + e)), (2 + e, 1 + 2 * e, -2 + 2 * e), (-2 + 2 * e, 1 + 2 * e, 2 + e))
    off = lambda T: _size(_plus(K, _scale(-1, T)))
    a("a saddle among the tables", off(tilt(0.05)) < off(tilt(0)) < off(_scale(1.05, tilt(0))) and off(tilt(0)) < off(_scale(0.95, tilt(0))) and close(off(tilt(0)), 270 ** 2 + 81), says="So up in one direction and down in another.")


# ----- 12.16 reading matrix formulas -----


def _had(A, B):
    """The product of two tables place by place."""
    return tuple(tuple(p * q for p, q in zip(r, s)) for r, s in zip(A, B))


def _shares(row):
    """Softmax: e to the power of each number, divided by the sum."""
    powers = [math.exp(v) for v in row]
    return tuple(v / sum(powers) for v in powers)


def _kron(B, A):
    """Every entry of B times the whole table A."""
    return tuple(tuple(b * x for b in r for x in s) for r in B for s in A)


def _far(X):
    """All squared distances between the rows of X."""
    return tuple(tuple(sum((p - q) ** 2 for p, q in zip(u, v)) for v in X) for u in X)


@page(S + "reading-matrix-formulas/")
def _(a):
    P3 = ((0, 2, 1), (3, 0, 4), (1, 0, 0))
    ones = (1, 1, 1)
    a("plants", _apply(P3, ones) == (3, 7, 1) and _apply(_flip(P3), ones) == (4, 2, 5) and _trace(_times(P3, P3)) == 14 and _size(P3) == 31 and _trace(_times(_flip(P3), P3)) == 31, says="Every pair appears twice, so 2 · (2 · 3 + 1 · 1 + 4 · 0) = 14.")
    A0, B0 = ((1, 2, 0), (3, 1, 2), (0, 1, 4)), ((2, 0, 1), (1, 3, 0), (4, 1, 2))
    a("three routes", _times(A0, B0)[0][1] == 6 and _times(_flip(A0), B0)[0][1] == 9 and _times(A0, _flip(B0))[0][1] == 7, says="The same two tables, three ways to place the letters.")
    up, down = ((2, 1), (0, 1), (1, 0)), ((1, 0, 2), (1, 1, 0))
    one, two = _times(up, down), _times(down, up)
    a("tours", tuple(one[i][i] for i in range(3)) == (3, 1, 2) and tuple(two[k][k] for k in range(2)) == (4, 2), says="3 + 1 + 2 tours begin in the villages and 4 + 2 at the lakes")
    x = (3, -4, 12)
    a("bars", _len(x) == 13 and sum(map(abs, x)) == 19 and max(map(abs, x)) == 12, says="root of the sum of squares")
    sign = lambda i, j, k: (i - j) * (j - k) * (k - i) // 2
    R3 = range(3)
    cross = lambda u, v: tuple(sum(sign(i, j, k) * u[j] * v[k] for j in R3 for k in R3) for i in R3)
    tests = ((1, 2, -3), (4, 0, 5), (-2, 7, 1))
    a("sign symbol", sign(0, 1, 2) == 1 and sign(0, 2, 1) == -1 and all(cross(u, v) == _cross(u, v) for u in tests for v in tests) and sum(sign(i, j, k) * tests[0][i] * tests[1][j] * tests[2][k] for i in R3 for j in R3 for k in R3) == _det(tests), says="the determinant of three arrows is")

    X = ((1, 2), (4, 6), (-2, 6))
    r = tuple(_size((u,)) for u in X)
    XX = _times(X, _flip(X))
    D = _far(X)
    a("nests", r == (5, 52, 40) and XX == ((5, 16, 10), (16, 52, 28), (10, 28, 40)) and D == ((0, 25, 25), (25, 0, 36), (25, 36, 0)) and all(D[i][j] == r[i] + r[j] - 2 * XX[i][j] for i in R3 for j in R3) and 2.6e13 < 5200000 ** 2 < 2.8e13 and 5e5 < 5200000 ** 2 * 2 ** -24 < 2e6, says="So the distances are 5, 5 and 6 metres.")
    Q, K, V = ((1, 2, 0, 1), (0, 0, 2, 1)), ((0, 0, 1, 0), (0, 1, 1, 0), (2, 1, 0, 0)), ((60, 30), (90, 10), (120, 2))
    scores = _scale(F(1, 2), _times(Q, _flip(K)))
    P = tuple(_shares(row) for row in scores)
    Z = _times(P, V)
    a("two guests", scores == ((0, 1, 2), (1, 1, 0)) and all(rounds_to(v, w) for row, ws in zip(P, (("0.090", "0.245", "0.665"), ("0.422", "0.422", "0.155"))) for v, w in zip(row, ws)) and rounds_to(Z[0][0], "107") and rounds_to(Z[0][1], "6.5") and rounds_to(Z[1][0], "82") and rounds_to(Z[1][1], "17"), says="*Each row of Z is a weighted mean of the rows of V.*")
    wrong = _flip(tuple(_shares(c) for c in _flip(scores)))
    a("the wrong direction", all(rounds_to(v, w) for v, w in zip(wrong[0], ("0.27", "0.5", "0.88"))) and rounds_to(sum(wrong[0]), "1.65") and rounds_to(_times(wrong, V)[0][0], "167"), says="*They add up to 1.65.*")
    order = (2, 0, 1)
    K2, V2 = tuple(K[n] for n in order), tuple(V[n] for n in order)
    Z2 = _times(tuple(_shares(row) for row in _scale(F(1, 2), _times(Q, _flip(K2)))), V2)
    a("another order", all(_near(p, q) for p, q in zip(Z, Z2)) and all(rounds_to(v, w) for v, w in zip(_shares((0, 10, 20)), ("0.000", "0.000", "1.000"))), says="*So Z does not change.*")
    n, p = (10, 200, 90), (F(4, 10), F(1, 10), F(1, 10))
    mn, mp = F(sum(n), 3), sum(p) / 3
    a("buses", _dot(n, p) == 33 and F(33, sum(n)) == F(11, 100) and mp == F(2, 10) and sum(n) * sum(p) / 3 == 60 and F(_dot(n, p)) / 3 - mn * mp == sum((u - mn) * (v - mp) for u, v in zip(n, p)) / 3 == -9 and rounds_to(100 * float((F(4, 10) + 29) / 291), "10.1"), says="That is **11 per cent**, about half.")

    A, B, c = ((1, 2), (3, 4)), ((2, -1), (0, 5)), (7, 3)
    R2 = range(2)
    odd = lambda M, v: tuple(sum(M[i][j] * v[j] for i in R2) for j in R2)
    a(1, tuple(sum(A[i][j] * B[j][k] * c[k] for j in R2 for k in R2) for i in R2) == _apply(_times(A, B), c) and odd(((1, 0), (0, 1)), (5, 7)) == (5, 7) and odd(((1, 1), (1, 1)), (5, 7)) == (10, 14) and _apply(((1, 1), (1, 1)), (5, 7)) == (12, 12), says="*This one looks like A**x** and is something else.*")
    C, d = ((1, -2), (6, 3)), (2, 9)
    s3 = lambda f: sum(f(i, j, k) for i in R2 for j in R2 for k in R2)
    a(2, tuple(sum(c[j] * A[k][j] * B[k][i] for j in R2 for k in R2) for i in R2) == _apply(_times(_flip(B), A), c) and tuple(tuple(sum(A[i][k] * d[k] * B[k][j] for k in R2) for j in R2) for i in R2) == _times(A, ((d[0], 0), (0, d[1])), B) and s3(lambda i, j, k: A[i][j] * B[j][k] * C[i][k]) == _trace(_times(A, B, _flip(C))) and _apply(_had(A, A), (1, 1)) == (5, 25), says="*The order in the formula was no help at all. The letters were.*")
    H = tuple(tuple(int(i == j) - F(1, 3) for j in R3) for i in R3)
    a(3, tuple(tuple(sum(A[i][k] * B[m][k] * C[m][j] for k in R2 for m in R2) for j in R2) for i in R2) == _times(A, _flip(B), C) and s3(lambda i, k, m: A[k][i] * B[k][m] * A[m][i]) == _trace(_times(_flip(A), B, A)) and _apply(H, (1, 5, 9)) == (-4, 0, 4) and _times(H, H) == H, says="It **subtracts the mean**.")
    E, G, J = ((0, 1), (0, 0)), ((0, 0), (1, 0)), ((1, 0), (0, 0))
    turn = ((0, -1), (1, 0))
    a(4, _trace(_times(E, G, J)) == 1 and _trace(_times(J, G, E)) == 0 and _trace(_times(turn, turn)) == -2 and _trace(_times(E, E)) == 0 and _dot(c, _apply(A, d)) == _dot(d, _apply(_flip(A), c)) and sum(map(sum, _had(((1, 2), (2, 5)), ((0, 3), (-3, 0))))) == 0, says="CB = 0, so tr(CBA) = 0.")
    W = ((2, 2), (-1, 1))
    sg = _sigmas(W)
    a(5, (7, 5, 4) == (3 + 4, _len((3, 0, -4)), 4) and _len((3, 3, 3, 3)) == 6 and _times(_flip(W), W) == ((5, 3), (3, 5)) and rounds_to(math.sqrt(_size(W)), "3.16") and rounds_to(sg[0], "2.83") and rounds_to(sg[1], "1.41") and rounds_to(sum(sg), "4.24"), says="*The same order as in (b), since these are the three norms of the list of the σ.*")
    T = ((0, 1, 1, 1, 0), (0, 0, 1, 1, 1), (0, 0, 0, 1, 1), (0, 0, 0, 0, 1), (1, 0, 0, 0, 0))
    wins = tuple(sum(row) for row in T)
    rounds = sum(1 for t in itertools.combinations(range(5), 3) if not any(sum(T[i][j] for j in t) == 2 for i in t))
    a(6, wins == (3, 3, 2, 1, 1) and all(T[i][j] + T[j][i] == 1 for i in range(5) for j in range(i)) and _times(T, T)[0] == (0, 0, 1, 2, 3) and _trace(_power(T, 3)) == 9 and rounds == 3 and 10 - sum(math.comb(w, 2) for w in wins) == 3, says="*You do not even have to know who pecks whom, only how many each one pecks.*")
    BB = _scale(F(-1, 2), _times(H, D, H))
    places = ((0, F(8, 3)), (3, F(-4, 3)), (-3, F(-4, 3)))
    a(7, BB == _scale(F(1, 9), ((64, -32, -32), (-32, 97, -65), (-32, -65, 97))) and _own(BB, F(32, 3), (2, -1, -1)) and _own(BB, 18, (0, 1, -1)) and _far(places) == D and _times(places, _flip(places)) == BB and F(sum(map(sum, D)), 9) == F(172, 9), says="*The map may be shifted, turned or mirrored.*")
    N = ((0, 2, 0), (2, 0, 1), (0, 1, 0))
    L = tuple(tuple((sum(N[i]) if i == j else 0) - N[i][j] for j in R3) for i in R3)
    heat = (22, 18, 12)
    a(8, L == ((2, -2, 0), (-2, 3, -1), (0, -1, 1)) and _apply(_scale(-1, L), heat) == (-8, 2, 6) and _form(L, heat) == 68 == F(sum(N[i][j] * (heat[i] - heat[j]) ** 2 for i in R3 for j in R3), 2) and _apply(L, ones) == (0, 0, 0), says="*everywhere the same temperature, and then nothing flows.*")
    drone = ((2, (1, 1, 0)), (2, (-1, -1, 0)), (1, (0, 0, 2)), (1, (0, 0, -2)))
    I3 = _plus(*(_scale(m, tuple(tuple(_dot(q, q) * int(i == j) - q[i] * q[j] for j in R3) for i in R3)) for m, q in drone))
    about = lambda n: sum(m * (_dot(q, q) - F(_dot(n, q) ** 2, _dot(n, n))) for m, q in drone)
    a(9, I3 == ((12, -4, 0), (-4, 12, 0), (0, 0, 8)) and _own(I3, 16, (1, -1, 0)) and _own(I3, 8, (1, 1, 0)) and _own(I3, 8, (0, 0, 1)) and about((1, -1, 0)) == 16 and about((1, 1, 0)) == about((0, 0, 1)) == about((1, 1, 3)) == 8, says="*The δ has turned $$n_in_j$$ into $$n_in_i = 1$$.*")
    across, along = lambda m: F(39, 1 + m * m), lambda m: F(39 * m, 1 + m * m)
    a(10, across(8) == F(6, 10) and along(8) == F(48, 10) and across(0) == 39 and close(float(across(8)) ** 2 + float(along(8)) ** 2, 39 ** 2 / 65) and rounds_to(39 / math.sqrt(65), "4.84") and across(8) < 2 and along(8) < 8 and 19 < 39 / 2 < 20, says="The dangerous part falls with the square of m.")
    U, Y = ((1, 2), (0, 3), (4, -1)), ((2, 5), (1, 1))
    a(11, sum(_dot(u, v) ** 2 for u in U for v in Y) == _trace(_times(_flip(U), U, _flip(Y), Y)) and 3 * 10 ** 9 / (2 * 10 ** 6 + 1000) > 1000 and 10 ** 7 / (2 * 1000 * 100) == 50, says="*Fifty times less, and the million numbers in between need never be stored.*")
    A2, B2 = ((1, 2), (0, 1)), ((3, 0), (1, 1))
    big = _kron(B2, A2)
    stack = lambda M: tuple(v for col in _flip(M) for v in col)
    a(12, big == ((3, 6, 0, 0), (0, 3, 0, 0), (1, 2, 1, 2), (0, 1, 0, 1)) and all(_apply(big, stack(X2)) == stack(_times(A2, X2, _flip(B2))) for X2 in (J, A, C)) and _apply(big, (1, 0, 0, 0)) == (3, 0, 1, 0) and _apply(_kron(((2, 1), (1, 2)), W), (1, 0, 1, 0)) == tuple(3 * v for v in (2, -1, 2, -1)), says="*Nobody ever writes the large one down. It is there for thinking, not for calculating.*")
    delta = lambda i, j: int(i == j)
    a(13, all(sum(sign(i, j, k) * sign(i, l, m) for i in R3) == delta(j, l) * delta(k, m) - delta(j, m) * delta(k, l) for j in R3 for k in R3 for l in R3 for m in R3) and all(_cross(u, _cross(v, w)) == tuple(p * _dot(u, w) - q * _dot(u, v) for p, q in zip(v, w)) for u in tests for v in tests for w in tests) and _cross((1, 0, 0), _cross((1, 0, 0), (0, 1, 0))) == (0, -1, 0) and _trace(H) == 2, says="*Each δ renames one letter, and nothing else has to be thought about.*")

    a("ice and steam", all(rounds_to(math.log(v), w) for v, w in ((8.9, "2.19"), (0.085, "-2.47"), (1.36, "0.31"), (0.96, "-0.04"))) and rounds_to(6.6e-5 / 7.8e-4, "0.085") and rounds_to(3.0 / 2.2, "1.36"), says="*These are the four dot products of one single arrow,*")
    w, wt = ((1, 2), (0, 1), (3, -1)), ((2, 1), (1, 1), (0, 4))
    M2 = ((2, 1), (1, 1))
    a("nothing changes", _times(_times(w, M2), _flip(_times(wt, _flip(_inverse(M2))))) == _times(w, _flip(wt)) and _rank(_times(w, _flip(wt))) == 2, says="**Nothing changes.**")
    b, bt = (3, -1, 2), (5, 4, -6)
    logX = tuple(tuple(_dot(w[i], wt[k]) + b[i] + bt[k] for k in R3) for i in R3)
    less = lambda u, v: tuple(p - q for p, q in zip(u, v))
    a("the biases fall away", all(_dot(less(w[i], w[j]), less(wt[i], wt[j])) == logX[i][i] + logX[j][j] - logX[i][j] - logX[j][i] for i in R3 for j in R3), says="All the biases fall away:")


# ----- Stage 12 mixed practice -----


@page(S + "mixed-practice/")
def _(a):
    I2, I3 = _unit(2), _unit(3)
    R3 = range(3)
    # 1 seven quick questions
    a(1, 1 * 2 * 3 * (10 - 6) == 24 and _rank(_layer(1, (1, 2, 3, 4, 5, 6), (2, 0, 1, 5))) == 1 and _times(((0, 1), (1, 0)), ((0, 1), (1, 0))) == I2 and _rank(_times(((1, 0), (0, 1), (2, 3)), _flip(((1, 0), (0, 1), (2, 3))))) == 2, says="(a) No. (b) 24. (c) 6 by 4, rank 1. (d) No. (e) The first. (f) No. (g) One of them is **0**.")
    # 2 piano
    legs = ((1, 1, 1), (0, 12, 3), (0, 0, 15))
    share = _apply(_inverse(legs), (1, 6, 3))
    guest = _apply(_inverse(legs), (1, 12, 6))
    area = lambda p, q, r: abs(F(_det(((q[0] - p[0], q[1] - p[1]), (r[0] - p[0], r[1] - p[1]))), 2))
    a(2, tuple(480 * v for v in share) == (168, 216, 96) and tuple(80 * v for v in guest) == (-24, 72, 32) and tuple(480 * v + 80 * w for v, w in zip(share, guest)) == (144, 288, 128) and 168 / F(3, 10) == 560 and area((0, 0), (12, 0), (6, 3)) == 18 and area((0, 0), (12, 0), (3, 15)) == 90 and share[2] == F(18, 90), says="(b) 168, 216, 96 kg. (c) 144, 288, 128 kg, it does not tip. (d) The share of C is the quotient of the two areas, by Cramer's rule. (e) The share of each single leg.")
    # 3 mattress
    X, Y, Z = ((1, 0, 0), (0, -1, 0), (0, 0, -1)), ((-1, 0, 0), (0, 1, 0), (0, 0, -1)), ((-1, 0, 0), (0, -1, 0), (0, 0, 1))
    quarter = ((0, -1, 0), (1, 0, 0), (0, 0, 1))
    group = {I3}
    while True:
        more = group | {_times(m, g) for g in group for m in (X, Y, Z, quarter)}
        if more == group:
            break
        group = more
    a(3, _times(X, Y) == _times(Y, X) == Z and _times(X, X) == I3 and _times(X, Z) == Y and _times(quarter, X) != _times(X, quarter) and _apply(_times(quarter, X), (1, 0, 0)) == (0, 1, 0) and _apply(_times(X, quarter), (1, 0, 0)) == (0, -1, 0) and len(group) == 8 and {_det(m) for m in group} == {1}, says="(b) A spin, and I. No. (c) Four, but one move repeated reaches only two. (d) Alternate roll and flip. (e) It matters, 8 positions.")
    # 4 duckweed
    t = lambda v: F(v, 10)
    D = ((t(12), t(8)), (t(3), t(14)))
    six = _apply(_power(D, 6), (1, 1))
    a(4, _own(D, t(18), (4, 3)) and _own(D, t(8), (2, -1)) and rounds_to(float(six[0]), "40.8") and rounds_to(float(six[1]), "30.6") and rounds_to(1.8**6, "34.01") and rounds_to(0.8**6, "0.26") and rounds_to(0.8 / 1.8, "0.44") and _mix((t(3), t(-1)), ((4, 3), (2, -1))) == (1, 1) and all(_mix((F(x + 2 * y, 10), F(3 * x - 4 * y, 10)), ((4, 3), (2, -1))) == (x, y) for x, y in ((1, 0), (0, 1), (5, 2))), says="(a) 1.5 and 2.2. (b) 1.8 with (4, 3), 0.8 with (2, −1). (c) About 40.8 and 30.6. (d) 4 to 3, and the deviation is multiplied by 0.44 each week. (e) No, and no.")
    # 5 debts
    M = ((-1, 0, 1, 0, 1), (1, -1, 0, 0, 0), (0, 1, -1, -1, 0), (0, 0, 0, 1, -1))
    owed = (30, 50, 20, 15, 40)
    pay = (30 - 20 - 10, -20 + 20, 15 - 15, -25 + 10 + 15)
    a(5, _apply(M, owed) == (30, -20, 15, -25) and pay == (0, 0, 0, 0) and sum(owed) == 155 and 20 + 10 + 15 == 45 and _rank(M) == 3 and all(set(_apply(M, v)) == {0} for v in ((1, 1, 1, 0, 0), (0, 0, -1, 1, 1))) and _apply(_flip(M), (1, 1, 1, 1)) == (0,) * 5 and all(p + q != 0 for p, q in itertools.combinations((30, -20, 15, -25), 2)), says="(b) (30, −20, 15, −25), three payments. (c) Circles of debts. (d) 0, so the balances add up to 0. (e) Each payment finishes at least one person.")
    # 6 plate
    rim = ((-5, 0), (5, 0), (F(-3), t(6)), (F(3), t(6)), (0, 1))
    rows = tuple((y, 1) for _x, y in rim)
    right = tuple(x * x + y * y for x, y in rim)
    N, b = _times(_flip(rows), rows), _apply(_flip(rows), right)
    u, s = map(float, _apply(_inverse(N), b))
    low = (0.81 - 25) / 1.8
    a(6, N == ((F(172, 100), F(22, 10)), (F(22, 10), 5)) and b == (F(12232, 1000), F(6972, 100)) and rounds_to(u, "-24.53") and rounds_to(s, "24.74") and rounds_to(math.sqrt(s + u * u / 4), "13.2") and rounds_to(low, "-13.44") and rounds_to(math.sqrt(25 + low * low), "14.3") and 25 + 144 == 169, says="(b) 13 cm. (c) About 13.2 cm. (d) 14.3 cm, so a small piece says little.")
    # 7 crane
    biggest = lambda v: max(map(abs, v))
    a(7, (biggest((30, 40)), sum((30, 40)), _len((30, 40))) == (40, 70, 50) and rounds_to(_len((28, 28)), "39.6") and _len((0, 38)) < _len((28, 28)) and rounds_to(38 / 28, "1.36") and 38 / 28 < math.sqrt(2) and all(biggest(v) <= _len(v) <= math.sqrt(2) * biggest(v) + 1e-9 for v in ((3, 1), (-2, 5), (4, 4), (0, 7))), says="(a) 40, 70, 50 s: largest, sum, root of squares. (c) It takes (0, 38), 10 seconds too slow. (d) 41 per cent. (e) $$\\max(\\lvert x\\rvert/2, \\lvert y\\rvert)$$.")
    # 8 cat
    Q = ((0, F(1, 2), F(1, 2)), (F(1, 2), 0, F(1, 2)), (F(1, 3), F(1, 3), 0))
    Q2 = _times(Q, Q)
    a(8, _apply(_inverse(_plus(I3, _scale(-1, Q))), (1, 1, 1)) == (9, 9, 7) and max(sum(row) for row in Q2) == F(5, 6), says="(b) 9, 9 and 7 hours. (c) The mean number of hours in each room. (d) Because the garden can be reached from everywhere.")
    # 9 smudge
    one, two = ((6, 10, 16), (9, 15, 24), (15, 25, 40)), ((6, 10, 16), (9, 13, 19), (15, 19, 25))
    a(9, _rank(one) == 1 and _rank(two) == 2 and _det(((1, 2, 3), (4, 5, 6), (7, 8, 9))) == 0 and _det(((1, 2, 3), (4, 5, 6), (7, 8, 10))) == -3 and {_det(((1, 2, 3), (2, 4, 7), (5, 10, z))) for z in range(-5, 20)} == {0} and 6 * 15 == 10 * 9 and 6 + 13 == 10 + 9, says="(a) 40 and 25. (b) 1 and 2. (c) 9. (d) Every number is possible.")
    # 10 phone
    up, north, east = ((F(2, 3), F(-2, 3), F(1, 3)), (F(1, 3), F(2, 3), F(2, 3)), (F(2, 3), F(1, 3), F(-2, 3)))
    seen, field = (6.54, -6.54, 3.27), (-23.3, 43.3, -1.7)
    c = _cross(field, tuple(v / 9.81 for v in seen))
    a(10, close(_len(seen), 9.81) and _cross(north, up) == east and _cross(up, east) == north and all(rounds_to(v, w) for v, w in zip(c, ("13.3", "6.6", "-13.3"))) and 19.8 < _len(c) < 20.1 and _near(field, tuple(float(20 * n - 45 * w) for n, w in zip(north, up)), 0.05) and rounds_to(math.degrees(math.atan2(east[1], north[1])), "27") and rounds_to(math.degrees(math.asin(2 / 3)), "42"), says='(a) (2, −2, 1)/3. (b) The part along "up" has no cross product with "up". (c) (1, 2, 2)/3. (d) 27° east of north, 42° downwards. (e) Upper edge straight up or down.')
    # 11 bank notes
    S2 = ((1, t(8)), (t(8), 1))
    q = lambda v: _form(_inverse(S2), v)
    a(11, q((F(3, 2), F(3, 2))) == F(5, 2) and q((t(12), t(-12))) == F(144, 10) and _own(S2, t(18), (1, 1)) and _own(S2, t(2), (1, -1)) and rounds_to(3 * math.sqrt(1.8), "4.02") and rounds_to(3 * math.sqrt(0.2), "1.34") and q((t(22), 2)) == F(882, 180) + F(1, 10) and rounds_to(float(q((t(22), 2))), "5.0"), says="(a) 2.5 and 14.4. (b) 1.8 and 0.2. (c) An ellipse, 4.02 and 1.34. (d) It accepts the first and rejects the second, both wrongly.")
    # 12 bus or bicycle
    B = ((t(8), t(3)), (t(2), t(7)))
    back = _inverse(B)
    days = [(F(54, 100), F(46, 100))]
    for _k in range(4):
        days.append(_apply(back, days[-1]))
    a(12, _apply(B, days[0])[0] == F(57, 100) and [d[0] for d in days] == [F(54, 100), F(48, 100), F(36, 100), F(12, 100), F(-36, 100)] and back == ((t(14), t(-6)), (t(-4), t(16))) and _apply(back, (t(1), t(9)))[0] == t(-4) and (_apply(B, (0, 1))[0], _apply(B, (1, 0))[0]) == (t(3), t(8)) and _own(B, 1, (6, 4)) and _own(B, F(1, 2), (1, -1)), says="(a) 57 per cent. (b) 48 per cent. (c) −40 per cent, so the rule did not hold. (d) 30 to 80 per cent. (e) Three days.")
    # 13 notes
    E, G = ((0, 1), (0, 0)), ((0, 0), (1, 0))
    H = ((1, 2), (2, 1))
    a(13, _det(_plus(I2, I2)) == 4 and _times(E, E) == _times(G, G) == ((0, 0), (0, 0)) and _own(_plus(E, G), 1, (1, 1)) and _own(_plus(E, G), -1, (1, -1)) and _times(((1, 0), (0, 0)), ((0, 0), (0, 1))) == ((0, 0), (0, 0)) and _det(_scale(2, H)) == 4 * _det(H) and _form(H, (1, -1)) == -2 and _own(H, 3, (1, 1)) and _own(H, -1, (1, -1)), says="True: (c) and (g). False: the others.")
    # 14 robot
    R, d = ((t(8), t(-6)), (t(6), t(8))), (2, 0)
    spots = [(0, 0)]
    for _k in range(9):
        spots.append(tuple(x + y for x, y in zip(_apply(R, spots[-1]), d)))
    centre = _apply(_inverse(_plus(I2, _scale(-1, R))), d)
    a(14, spots[1:4] == [(2, 0), (F(36, 10), F(12, 10)), (F(416, 100), F(312, 100))] and centre == (1, 3) and {(p[0] - 1) ** 2 + (p[1] - 3) ** 2 for p in spots} == {10} and rounds_to(math.sqrt(10), "3.16") and rounds_to(1 / (2 * math.sin(math.radians(0.5))), "57") and _inverse(_plus(I2, _scale(-1, R))) == ((F(1, 2), F(-3, 2)), (F(3, 2), F(1, 2))), says="(a) (2, 0), (3.6, 1.2), (4.16, 3.12). (c) (1, 3), always 3.16 m. (d) Radius 57 m. (e) I − R has no inverse, and there is no circle.")
    # 15 lenses
    lens = _plus(((2, 0), (0, 0)), ((1, 1), (1, 1)))
    weak, strong = _axes(lens)
    a(15, lens == ((3, 1), (1, 1)) and rounds_to(strong, "3.41") and rounds_to(weak, "0.59") and _near(_apply(lens, (1, math.sqrt(2) - 1)), (strong, strong * (math.sqrt(2) - 1))) and close(math.degrees(math.atan(math.sqrt(2) - 1)), 22.5) and all(_near(sorted(_axes(_plus(_layer(2, (1, 0), (1, 0)), _layer(2, (cos, sin), (cos, sin))))), sorted((2 - 2 * abs(cos), 2 + 2 * abs(cos)))) for cos, sin in ((0.6, 0.8), (0.8, 0.6), (0, 1), (1, 0))), says="(b) 3.41 at 22.5°, 0.59 at right angles to it. (c) 2 in all directions, and a cylinder of 4. (d) C(1 ± cos φ). (e) Because every symmetric table with two rows is a round part plus one cylinder.")
    # 16 fire engines
    off = lambda v: tuple(x - F(sum(v), len(v)) for x in v)
    size, engines, damage = off((1, 2, 3, 4, 5)), off((3, 9, 10, 11, 17)), off((14, 15, 18, 23, 30))
    rest1, rest2 = _rest(engines, size), _rest(damage, size)
    fit = _apply(_inverse(_times((size, engines), _flip((size, engines)))), (_dot(size, damage), _dot(engines, damage)))
    a(16, engines == (-7, -1, 0, 1, 7) and damage == (-6, -5, -2, 3, 10) and _dot(engines, damage) == 120 and _dot(engines, engines) == 100 and rounds_to(120 / math.sqrt(100 * 174), "0.91") and tuple(rest1) == (-1, 2, 0, -2, 1) and tuple(rest2) == (2, -1, -2, -1, 2) and _dot(rest1, rest2) == 0 and fit == (4, 0), says="(a) 0.91. (b) 1.2 thousand euros per engine. (c) 0. (d) 4 for the size and 0 for the engines. (e) That the size of the fire is behind both.")
    # 17 restaurant
    room = lambda s: tuple(tuple(1 if i == j else -s for j in R3) for i in R3)
    loud = lambda s: _apply(_inverse(room(s)), (1, 1, 1))
    steps = [1.0]
    for _k in range(4):
        steps.append(1 + 1.2 * steps[-1])
    a(17, loud(t(3)) == (F(5, 2),) * 3 and loud(t(4)) == (5,) * 3 and loud(t(6)) == (-5,) * 3 and loud(F(45, 100)) == (10,) * 3 and _det(room(F(1, 2))) == 0 and all(_det(room(s)) == (1 - 2 * s) * (1 + s) ** 2 for s in (t(1), t(3), t(7))) and all(rounds_to(v, w) for v, w in zip(steps, ("1.0", "2.2", "3.64", "5.4"))), says="(b) 2.5 and 5. (c) (1 − 2a)(1 + a)², none for a = ½. (d) −5, in truth it gets louder and louder. (e) a < 1/(n − 1).")
    # 18 averages
    factor = lambda deg: (1 + 2 * math.cos(math.radians(deg))) / 3
    wave = [math.cos(math.radians(50) * k) for k in range(40)]
    a(18, (10 + 4 + 10, 4 + 10 + 4) == (24, 18) and rounds_to(factor(360 / 7), "0.75") and close(factor(120), 0) and close(factor(180), -1 / 3) and factor(130) < 0 < factor(110) and all(close((wave[k - 1] + wave[k] + wave[k + 1]) / 3, factor(50) * wave[k]) for k in range(1, 39)) and rounds_to(100 * (1 + math.cos(math.radians(360 / 7))) / 2, "81"), says="(a) 8,000 and 6,000. (b) (1 + 2 cos θ)/3. (c) 75 per cent. (d) Three days is wiped out, two to below three days is turned upside down. (e) No factor is negative.")
    # 19 pane
    B3, C3, D3 = (2, 1, 2), (2, -2, -1), (F(402, 100), F(-98, 100), F(97, 100))
    n = _cross(B3, C3)
    wrong = tuple(p - q for p, q in zip(D3, (4, -1, 1)))
    out = F(_dot(n, D3), 9)
    flat = tuple(w - out * F(v, 9) for w, v in zip(wrong, n))
    a(19, _dot(B3, C3) == 0 and _len(B3) == _len(C3) == 3 and n == (3, 6, -6) and out == F(4, 100) and wrong == (F(2, 100), F(2, 100), F(-3, 100)) and rounds_to(_len(wrong), "0.0412") and rounds_to(_len(flat), "0.01"), says="(a) Yes, 3 m. (b) (4, −1, 1). (c) 4 cm, not all right. (d) This time nearly, but not in general.")
    # 20 three pushes
    push = lambda th: (((1, -math.tan(th / 2)), (0, 1)), ((1, 0), (math.sin(th), 1)))
    S3, T3 = ((1, F(-1, 3)), (0, 1)), ((1, 0), (F(3, 5), 1))
    three = lambda th: _times(push(th)[0], push(th)[1], push(th)[0])
    a(20, _times(S3, T3, S3) == ((t(8), t(-6)), (t(6), t(8))) and all(_near(three(math.radians(g))[r], ((math.cos(math.radians(g)), -math.sin(math.radians(g))), (math.sin(math.radians(g)), math.cos(math.radians(g))))[r]) for g in (10, 36.87, 90, -10, 135) for r in (0, 1)) and rounds_to(math.degrees(math.acos(0.8)), "36.9"), says="(a) The turn by 36.9°. (c) A row is moved as a whole. (d) Eigenvalues do not multiply, determinants do. (e) 180°. Half a turn first, then −10°.")
    # 21 boule
    match = ((1, -1, 0, 0), (0, 1, -1, 0), (1, 0, -1, 0), (0, 0, 1, -1))
    points = (4, 3, 5, 2)
    L = _times(_flip(match), match)
    best = (F(23, 3), F(13, 3), 2, 0)
    a(21, L == ((2, -1, -1, 0), (-1, 2, -1, 0), (-1, -1, 3, -1), (0, 0, -1, 1)) and _apply(_flip(match), points) == (9, -1, -6, -2) and _apply(L, best) == (9, -1, -6, -2) and _apply(L, (1, 1, 1, 1)) == (0, 0, 0, 0) and _apply(match, best) == (F(10, 3), F(7, 3), F(17, 3), 2) and rounds_to(23 / 3, "7.67"), says="(a) 7 against 5. (c) 7.67, 4.33, 2, 0. (d) Only differences count. (e) A wins by about 7.7, on the word of a single match.")
    # 22 stork
    s5, c5 = math.sin(math.radians(5)), math.cos(math.radians(5))
    lines = ((-s5, c5), (s5, c5))
    big, small = _sigmas(lines)
    worst = [abs(_apply(_inverse(lines), (50 * p, 50 * q))[k]) for k in (0, 1) for p, q in ((1, -1), (1, 1))]
    a(22, rounds_to(big, "1.41") and rounds_to(small, "0.123") and rounds_to(max(worst[:2]), "574") and rounds_to(max(worst[2:]), "50") and rounds_to(50 / math.sin(math.radians(45)), "71") and rounds_to((100 * s5 + 50) / (2 * s5 * s5 + 1), "58") and rounds_to(2 * s5 * s5 + 1, "1.0152") and close(big * small, math.sin(math.radians(10))), says="(b) 1.41 and 0.123. (c) 574 m along x, 50 m along y. (d) 71 m. (e) 58 m in place of 574, and no.")
    # 23 genes
    ridge = lambda k: _apply(_inverse(_plus(_layer(1, (1, 2, 2), (1, 2, 2)), _scale(k, I3))), (9, 18, 18))
    a(23, ridge(9) == (F(1, 2), 1, 1) and _dot(ridge(9), (1, 2, 2)) == F(9, 2) and _near(tuple(map(float, ridge(F(1, 10**6)))), (1, 2, 2), 1e-5) and 20000**3 == 8 * 10**12 and 8e12 / (5e7 + 125000) > 1e5, says="(a) W is 20,000 by 3, prediction **x**W. (b) 50. With k > 0 no eigenvalue is 0. (d) By more than a factor of 100,000. (e) (0.5, 1, 1) and nearly (1, 2, 2).")
    # 24 washing line
    K = ((2, -1, 0), (-1, 2, -1), (0, -1, 2))
    sag = lambda *w: _apply(_inverse(K), tuple(F(v, 100) for v in w))
    deepest = {w: max(sag(*w)) for w in itertools.permutations((10, 20, 5))}
    a(24, _inverse(K) == _scale(F(1, 4), ((3, 2, 1), (2, 4, 2), (1, 2, 3))) and sag(10, 20, 5) == (F(1875, 10000), F(275, 1000), F(1625, 10000)) and sag(10, 5, 20) == (F(15, 100), F(2, 10), F(2, 10)) and min(deepest.values()) == F(2, 10) and {w for w, v in deepest.items() if v == F(2, 10)} == {(10, 5, 20), (20, 5, 10)} and all(_form(K, v) == v[0] ** 2 + (v[0] - v[1]) ** 2 + (v[1] - v[2]) ** 2 + v[2] ** 2 for v in ((1, 2, 3), (-4, 0, 5), (2, 7, -1))), says="(a) 18.75, 27.5, 16.25 cm. (b) A weight at 3 lowers 1 as much as the same weight at 1 lowers 3. (c) The lightest in the middle: 20 cm. (d) Positive definite. (e) The line takes the shape with the lowest energy.")


# ----- Stage 12 paper lab -----


@page(S + "paper-lab/")
def _(a):
    sqrt, sin, cos, pi, rad, ln = math.sqrt, math.sin, math.cos, math.pi, math.radians, math.log
    lat = [d + m / 60 + s / 3600 for d, m, s in ((51, 2, 10.5), (48, 50, 49.75), (46, 10, 42.5), (43, 12, 54.4), (41, 21, 44.8))]
    arcs = (62472.59, 76145.74, 84424.55, 52749.48)
    apart = [lat[i] - lat[i + 1] for i in range(4)]
    both = [cos(rad(lat[i] + lat[i + 1])) for i in range(4)]
    number, c, al = (0.003398, 0.000475, -0.002625, -0.001529, 0.000279), (4.912, 2.720, 0.048, -2.914, -4.765), (-0.590, -0.027, 0.324, 0.277, 0.014)

    def earth(without=None, shift=0.0):
        seen = list(lat)
        seen[2] += shift / 3600
        k, x, y = [0.0], [0.0], [0.0]
        for i in range(4):
            d = seen[i] - seen[i + 1]
            k.append(k[-1] - (arcs[i] / 28500 - d))
            x.append(x[-1] - arcs[i] / 28500)
            y.append(y[-1] - 270 / pi * sin(rad(d)) * cos(rad(seen[i] + seen[i + 1])))
        keep = [i for i in range(5) if i != without]
        ones, xx, yy = [1.0] * len(keep), [x[i] for i in keep], [y[i] for i in keep]
        # take away the averages, then two unknowns by Cramer
        flat = lambda v: [p - sum(v) / len(v) for p in v]
        kk, xx, yy = flat([k[i] for i in keep]), flat(xx), flat(yy)
        det = _dot(xx, xx) * _dot(yy, yy) - _dot(xx, yy) ** 2
        cc = (-_dot(xx, kk) * _dot(yy, yy) + _dot(yy, kk) * _dot(xx, yy)) / det
        aa = (-_dot(yy, kk) * _dot(xx, xx) + _dot(xx, kk) * _dot(xx, yy)) / det
        level = -(sum(k[i] + cc * x[i] + aa * y[i] for i in keep)) / len(keep)
        return aa, cc, [3600 * (k[i] + level + cc * x[i] + aa * y[i]) for i in range(5)]

    # 1 the rule
    a(1, close(-_dot((1, 1), (-3, -5)) / 2, 4) and _dot((1, -1), (1, 1)) == 0, says="(a) The vertex x = −Σbr/Σb² is his equation. (b) ΣbE = 0, the errors stand at a right angle to the column. (c) No, the sum grows by Σe². (d) It must be bδx + cδy + fδz. (e) When the columns are linearly dependent.")
    # 2 a degree
    share = 1.5 / 320
    whole = sum((1 - share * cos(rad(2 * (n + 0.5) / 100))) / 100 for n in range(9000))
    part = sum(cos(rad(2 * (40 + (n + 0.5) / 100))) / 100 for n in range(1000))
    a(2, rounds_to(share, "0.0047") and abs(share * 111000 - 520) < 5 and close(whole, 90, 1e-9) and close(part, 180 / pi * sin(rad(10)) * cos(rad(90)), 1e-6), says="(a) The integral of the lengths; 180/π turns radians into degrees. (b) 520 metres longer, 520 metres shorter. (c) At 45°.")
    # 3 a line through four degrees
    deg = [arcs[i] / apart[i] for i in range(4)]
    x, y = (-0.172, -0.088, 0.011, 0.094), (38.1, 33.1, -10.5, -27.8)
    det = 4 * _dot(x, x) - sum(x) ** 2
    q = (4 * _dot(x, y) - sum(x) * sum(y)) / det
    p = (sum(y) - q * sum(x)) / 4
    a(3, _all([(apart[0], "2.189097"), (deg[0], "28538.1"), (deg[1], "28533.1"), (deg[2], "28489.5"), (deg[3], "28472.2"), (both[0], "-0.172"), (both[1], "-0.088"), (both[2], "0.011"), (sum(x), "-0.155"), (sum(y), "32.9"), (_dot(x, x), "0.046285"), (_dot(x, y), "-12.1947"), (det, "0.161115"), (q, "-271.1"), (p, "-2.3"), (-q / 1.5 / 28497.7, "0.00634"), (1 / (-q / 1.5 / 28497.7), "158"), (28500 * 0.0047 * 0.266, "36")]) and abs(deg[0] - deg[3] - 66) < 0.2 and all(abs(p + q * u - v - e) < 0.06 for u, v, e in zip(x, y, (6.2, -11.5, 5.2, 0.0))), says="(a) 28,538.1 modules, −0.172. (b) Yes, but almost twice as much: 66 against 36. (c) p = −2.3, q = −271.1. (d) D = 28,497.7 and α = 1/158.")
    # 4 five errors
    a(4, _all([(arcs[0] / 28500, "2.192021"), (270 / pi, "85.944"), (sin(rad(apart[0])), "0.038198"), (both[0], "-0.17164"), (0.013123 / 5, "0.002625"), (0.239 / 5, "0.048"), (1.622 / 5, "0.324")]) and rounds_to(270 / pi * sin(rad(apart[0])) * both[0], "-0.563") and abs(arcs[0] / 28500 - apart[0] - 0.002923) < 2e-6 and all(abs(arcs[i] / 28500 - apart[i] - v) < 1.5e-6 for i, v in ((1, 0.0031), (2, -0.001096), (3, -0.001808))) and close(0.006023 + 0.0031 + 0.001096 + 0.002904, 0.013123) and close(4.864 + 2.672 - 2.962 - 4.813, -0.239) and close(0.914 + 0.351 + 0.047 + 0.310, 1.622), says="(a) 0.002923, 2.192, 0.563. (b) The four equations fix only differences; the common level is free. (c) As above. (d) The sum of all five errors is zero, E‴ = −0.002625 + 0.048 C + 0.324 α.")
    # 5 the two equations
    C, al1 = _normal((c, al), [-v for v in number])[0]
    err = [3600 * (k + 0.0000778 * u + 0.00675 * v) for k, u, v in zip(number, c, al)]
    bad = 62.726 * -0.531 - 3.830**2
    his = (-0.73, 1.83, -1.55, 0.42, 0.03)
    a(5, abs(_dot(c, number) - 0.020983) < 2e-6 and abs(_dot(c, c) - 62.726) < 2e-3 and rounds_to(_dot(c, al), "-3.830") and abs(_dot(al, number) + 0.003287) < 3e-6 and rounds_to(_dot(al, al), "0.531") and _all([(al1, "0.0068"), (1 / 0.00675, "148"), (28500 / 1.0000778, "28497.78"), (0.003287 / 0.531, "0.0061902"), (3.830 / 0.531, "7.2128"), (3.830 * 7.2128, "27.625"), (3.830 * 0.0061902, "0.023708"), (0.002725 / 35.101, "0.0000776"), (err[1], "1.82"), (err[2], "-1.56"), (err[3], "0.41"), (err[4], "0.01"), (sum(map(abs, his)) / 5, "0.91"), ((62.726 * 0.003287 + 3.830 * -0.020983) / bad, "-0.0026")]) and close(sum(his), 0, 1e-9) and abs(_dot(his, c)) < 0.06 and rounds_to(2 / 3600 * pi / 180 * 2000, "0.019"), says="(a) 0 = 0.020983 + 62.726 C − 3.830 α. (b) 0 = −0.003287 − 3.830 C + 0.531 α. (c) A sum of squares is never negative; with the minus the Earth would be a lemon. (d) α = 0.00675 = 1/148, C = 0.0000778, D = 28,497.78. (e) −0.73″, 1.83″, −1.55″, 0.42″, 0.03″, with the sum 0.")
    # 6 the best fit and the wrong Earth
    k2 = (0.001554, 0.000391, -0.001612, -0.000663, 0.000323)
    c2 = -_dot(k2, c) / 62.726
    e2 = [3600 * (k + c2 * u) for k, u in zip(k2, c)]
    move = (62.726 * 0.324 + 3.830 * 0.048) / (62.726 * 0.531 - 3.830**2)
    a(6, all(abs(k + v / 320 - w) < 1.5e-6 for k, v, w in zip(number, al, k2)) and _all([(_dot(k2, c), "0.009012"), (c2, "-0.0001437"), (28500 / (1 + c2), "28504.1"), (sum(v * v for v in his), "6.5"), (40000000 / 1296000, "31"), (move, "1.10"), (move / 3600, "0.0003"), ((0.09 + 0.17) / 2, "0.13"), (lat[0] - lat[4], "9.67")]) and abs(sum(v * v for v in (3.06, 0, 5.83, 0.88, 3.62)) - 57.2) < 0.05 and all(abs(p - q) < 0.02 for p, q in zip(e2, (3.06, 0, -5.83, -0.88, 3.62))) and rounds_to(earth(shift=1)[0], "0.00707") and rounds_to(sum(arcs) * 2 * 1.949 / 1000, "1075"), says="(a) C = −0.000144, D = 28,504.1. (b) 6.5 against 57.2; the better fit is further from the truth. (c) 31 metres; α changes by 0.0003, a tenth of its true value. (d) All the points lie near 45°, where α is hardly visible; measure near the equator and near the pole.")
    # 7 leave one out
    out = [1 / earth(without=i)[0] for i in range(5)]
    a(7, rounds_to(1 / earth()[0], "148") and [round(v) for v in out[:3]] == [121, 140, 176] and rounds_to(abs(earth(without=0)[2][0]), "5.5") and max(range(5), key=lambda i: abs(earth()[2][i])) == 1 and rounds_to(1e3 * (28509.4 / 28504.1 - 1), "0.19") and rounds_to(1e3 * (28509.4 / 28497.78 - 1), "0.41") and rounds_to(28504.1 / (28504.1 - 28497.78) / 1000, "4.5"), says="(a) The Panthéon; no, 1/140 is worse. (b) α is badly determined, between 1/121 and 1/176. (c) Evaux; an outlier is an outlier only for a model. (d) No, an end point has a large leverage; 5.5″ is the honest error.")
    # 8 three photographs
    faces = ((1, 1, 1, 0, 0), (0, 0, 0, 2, 2), (-1, -1, -1, -2, -2))
    a(8, [sum(v) for v in zip(*faces)] == [0] * 5 and _rank(faces) == 2 and 128 * 128 == 16384 and round(16384**2 / 1e6) == 268 and 16 * 17 // 2 == 136 and rounds_to(136 * 16384 / 1e6, "2.2") and 256 * 256 == 65536, says="(a) Ψ has hair 6 and eyes 5; the differences as above. (b) Zero, always. (c) The columns add up to zero, so the rank is at most M − 1. (d) 268 million; 256; 2.2 million multiplications.")
    # 9 small and large
    small = [[_dot(p, q) for q in faces] for p in faces]
    large = [[_dot(p, q) for q in zip(*faces)] for p in zip(*faces)]
    u = (1, 1, 1, 3, 3)
    back = [_dot(f, u) for f in faces]
    a(9, _own(large, 18, u) and _own(small, 18, back) and _apply(small, (1, 1, 1)) in ([0, 0, 0], (0, 0, 0)) and _trace(large) == _trace(small) == 22, says="(a) A**v** must not be zero; it is zero for μ = 0. (b) No, Aᵀ**u** leads back. (c) √μ; divide by it. (d) The 1/M is lost; it changes the eigenvalues and not the eigenvectors.")
    # 10 eigenfaces
    w = (2, 2, 2, -1, -1)
    a(10, small == [[3, 0, -3], [0, 8, -8], [-3, -8, 11]] and _own(small, 18, (1, 4, -5)) and _own(small, 4, (-3, 2, 1)) and [p + 4 * q - 5 * r for p, q, r in zip(*faces)] == [6, 6, 6, 18, 18] and [-3 * p + 2 * q + r for p, q, r in zip(*faces)] == [-4, -4, -4, 2, 2] and _own(large, 4, w) and _dot(u, u) == 21 and _dot(w, w) == 14 and _dot(u, w) == 0 and 36 * 21 == 18 * 42, says="(a) The matrix above. (b) 18, 4 and 0. (c) (1, 1, 1, 3, 3)/√21 and (2, 2, 2, −1, −1)/√14. (d) Neither, a mixture of both.")
    # 11 addresses
    one, two = [v / sqrt(21) for v in u], [v / sqrt(14) for v in w]
    at = [(_dot(f, one), _dot(f, two)) for f in faces]
    a(11, _all([(at[0][0], "0.655"), (at[0][1], "1.604"), (at[1][0], "2.619"), (at[1][1], "-1.069"), (at[2][0], "-3.273"), (at[2][1], "-0.535"), (sum(p * p for p, _ in at), "18"), (sum(q * q for _, q in at), "4"), (18 / 22 * 100, "82"), (at[0][0] ** 2, "0.43")]) and all(close(18 * at[0][0] * p + 4 * at[0][1] * q, 6) for p, q in zip(one, two)) and all(close(at[0][0] * p + at[0][1] * q, v, 1e-9) or abs(at[0][0] * p + at[0][1] * q - v) < 1e-12 for p, q, v in zip(one, two, faces[0])) and _all([(at[0][0] * one[0], "0.14"), (at[0][0] * one[3], "0.43"), (at[1][0] * one[0], "0.57"), (at[1][0] * one[3], "1.71"), (at[2][0] * one[0], "-0.71"), (at[2][0] * one[3], "-2.14")]), says="(a) See the table. (b) (1, 1, 1, 0, 0). (c) (6, 6, 6, 6, 6); a training photograph has to come back exactly. (d) Person 1 keeps 0.43 of 3; the eigenvalue is the total that a direction keeps, over all people.")
    # 12 distance from face space
    a(12, abs(8 - at[1][0] ** 2 - at[1][1] ** 2) < 1e-9 and rounds_to(8 + at[1][0] + at[1][1], "9.55") and 7 * 25 == 175 and 5 * 16 == 80, says='(a) The sign before the last term must be a minus; this term is zero. (b) Minus instead of plus, and squares; 9.55 instead of 0. (c) Any change in the seven other pixels, for example ε² = 175. (d) ε² = 80, "not a face".')
    # 13 the cloud
    dark = [v + 2 for v in faces[2]]
    a(13, dark == list(faces[0]) and _all([(_dot((1,) * 5, one), "1.96"), (_dot((1,) * 5, two), "1.07")]) and abs(_dot(dark, one) - at[0][0]) < 1e-12 and abs(_dot(dark, two) - at[0][1]) < 1e-12 and 7 * 4 == 28, says="(a) ω₁ grows by 1.96k, ω₂ by 1.07k; the first. (b) Person 1, with distance 0; ε² = 28. (c) Subtract each photograph's own average. (d) A lamp from one side is not a constant. (e) Pixels are compared by their place, and a new size moves everything to another place.")
    # 14 four pages
    S4 = [[0, F(1, 2), 1, F(1, 3)], [0, 0, 0, F(1, 3)], [0, F(1, 2), 0, F(1, 3)], [1, 0, 0, 0]]
    a(14, _own(S4, 1, (6, 2, 3, 6)) and all(sum(col) == 1 for col in zip(*S4)) and 6 + 2 + 3 + 6 == 17 and [sum(1 for v in row if v) for row in S4] == [3, 1, 2, 1], says="(a) Weather first with 3, Boats and Camping last with 1. (b) The matrix above; each column has the sum 1. (c) 6/17, 2/17, 3/17, 6/17; Camping. (d) It is Aᵀ that is needed; with A a page is honoured for its own links.")
    # 15 c
    loss = [[0, 1, 0], [F(1, 2), 0, 0], [F(1, 2), 0, 0]]
    v = (1, sqrt(0.5), sqrt(0.5))
    after = [sum(float(m) * t for m, t in zip(row, v)) for row in loss]
    a(15, all(close(p, sqrt(0.5) * q) for p, q in zip(after, v)) and _all([(sqrt(0.5), "0.707"), (sqrt(2), "1.41"), (sum(v), "2.414"), (sum(after), "1.707")]), says="(a) The eigenvalue is 1/c. (b) λ = 0.707, c = 1.41, larger than 1. (c) What gets lost has to be put back, so c must be above 1.")
    # 16 the trap
    trap = [[0, 1, 0, 0], [F(1, 2), 0, 0, 0], [F(1, 2), 0, 0, 1], [0, 0, 1, 0]]
    seen, now = [], (F(1, 4),) * 4
    for _ in range(4):
        now = tuple(_apply(trap, now))
        seen.append(now)
    jump = (1, 0, 0, 0)
    for _ in range(6):
        jump = tuple(_apply(trap, jump))
    a(16, seen[1] == (F(1, 8), F(1, 8), F(3, 8), F(3, 8)) and seen[2] == (F(1, 8), F(1, 16), F(7, 16), F(3, 8)) and seen[3] == (F(1, 16), F(1, 16), F(7, 16), F(7, 16)) and jump == (F(1, 8), 0, 0, F(7, 8)) and _own(trap, 1, (0, 0, 1, 1)) and _own(trap, -1, (0, 0, 1, -1)), says="(a) See the table. (b) C and D get everything; the left pair loses half in two rounds. (c) The rank jumps between C and D for ever. (d) The loop has the eigenvalue −1.")
    # 17 the source
    s, t = F(20, 23), F(3, 92)
    A = (s * t + t) / (1 - s * s / 2)
    B = s * A / 2 + t
    c3 = (s * A / 2 + s * t + t) / (1 - s * s)
    D = s * c3 + t
    a(17, F(1, 1) / (1 + F(15, 100)) == s and A + B + c3 + D == 1 and A == s * B + t and c3 == s * (A / 2 + D) + t and _all([(float(s), "0.870"), (float(1 - s), "0.130"), (float(t), "0.0326"), (float(A), "0.0980"), (float(B), "0.0752"), (float(c3), "0.4248"), (float(D), "0.4020"), (float(c3 + D), "0.83"), (float(s * t + t), "0.06096"), (float(1 - s * s / 2), "0.62193"), (float(1 - s * s), "0.24386"), (float(s * A / 2), "0.04262")]), says="(a) c = 1/(1 + e) = 0.870. (b) 13 per cent. (c) 0.098, 0.075, 0.425, 0.402. (d) No, 83 per cent sit in the loop.")
    # 18 the printed program
    first = _apply(trap, (F(1, 4),) * 4)
    a(18, sum(first) == 1 and sum(_apply(trap, first)) == 1 and sum(_apply(loss, (F(1, 3),) * 3)) < 1 and 1 - s * sum(first) == F(3, 23) and _all([(float(s * first[0] + t), "0.25"), (float(s * first[1] + t), "0.141")]), says="(a) d = 0, twice. (b) The simple rank, trap included. (c) Only with pages that have no links, and these were removed. (d) R ← cAR.")
    # 19 how many rounds
    read = {10: 1.27e6, 20: 6.3e4, 30: 5.5e3, 40: 660, 50: 100}
    a(19, _all([(ln(10) / ln(1.15), "16.5"), (ln(2) / ln(1.15), "5"), ((read[20] / read[10]) ** 0.1, "0.74"), ((read[30] / read[20]) ** 0.1, "0.78"), ((read[40] / read[30]) ** 0.1, "0.81"), ((read[50] / read[40]) ** 0.1, "0.83"), (70.3 / 83.8, "0.84")]) and abs(16.5 * ln(20 / 23) - ln(0.1)) < 0.01, says="(a) The source cancels, and links alone never enlarge the sum. (b) At most 0.87; 16.5 rounds per digit, for every number of pages. (c) Almost nothing; the source guarantees it for every web. (d) 0.74, 0.78, 0.81, 0.83, on the way to at most 0.87. (e) At most 5 rounds, and it was 5.")
    # 20 a farm
    gain = lambda m, k: (1 + k * m) / (1 + k)
    n, m, k = 5000, 1000, float(s)
    T = 1.0
    for _ in range(400):
        T = k * m * (k * T / m + (1 - k) / n) + (1 - k) / n
    a(20, rounds_to(gain(1000, k), "466") and close(T * n, gain(m, k), 1e-9) and close(gain(1, k), 1) and rounds_to(1 / (1 - k * k), "4.1") and rounds_to(k / (1 + k), "0.47"), says="(a) T = (1 + cm)/(1 + c) · 1/n. (b) 466 times the average, for nothing. (c) 0; with b from outside 4.1 b. (d) Right for the personal source, wrong for the equal one.")
