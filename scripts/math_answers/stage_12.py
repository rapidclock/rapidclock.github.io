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
