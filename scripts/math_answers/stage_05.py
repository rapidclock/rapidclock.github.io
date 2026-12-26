"""Answer checks of Stage 5, Advanced algebra."""

from __future__ import annotations

import math

from . import F, close, page, rounds_to, sig  # noqa: F401

S = "/math/advanced-algebra/"


def _prod(values):
    out = 1
    for v in values:
        out *= v
    return out


@page(S + "sum-and-product-notation/")
def _(a):
    # the lesson's own numbers
    a("dots", sum(2**k for k in range(1, 11)) == 2046 and sum(k * k - k + 2 for k in range(1, 11)) == 350 and [k * k - k + 2 for k in range(1, 7)] == [2, 4, 8, 14, 22, 32], says="2,046")
    a("anatomy", sum(3 * k - 2 for k in range(1, 6)) == 35 and 31 - 7 + 1 == 25, says="25, not 24")
    a("writing", [4 * k + 3 for k in (1, 2, 20)] == [7, 11, 83] and [4 * k + 7 for k in (0, 19)] == [7, 83] and 2 * 50 - 1 == 99, says="k = 20")
    a("no rule", 1 * 3 + 2 * 4 == 11 and 3 * 7 == 21 and 1 + 4 == 5, says="21")
    spread = 498.72 - 24 * 4.5**2
    a("logger", 108.0 / 24 == 4.5 and close(spread, 12.72) and rounds_to(spread / 23, "0.5530") and rounds_to(math.sqrt(spread / 23), "0.744"), says="0.744")
    m2 = 114.1 / 25
    s2 = 535.93 - 25 * m2**2
    a("update", close(108.0 + 6.1, 114.1) and close(498.72 + 6.1**2, 535.93) and close(m2, 4.564) and close(25 * m2**2, 520.7524) and close(s2, 15.1776) and rounds_to(math.sqrt(s2 / 24), "0.795"), says="15.1776")
    a("shift", [(k - 2) ** 2 for k in range(3, 8)] == [1, 4, 9, 16, 25] and sum((k + 1) ** 2 for k in range(1, 5)) - sum(k * k for k in range(1, 5)) == 24 and sum(13 - k for k in range(1, 13)) == sum(range(1, 13)), says="5^2 - 1^2 = 24")
    T = [[4, 1, 3, 2], [0, 5, 2, 2], [3, 3, 1, 6]]
    a("table", [sum(r) for r in T] == [10, 9, 13] and [sum(T[i][j] for i in range(3)) for j in range(4)] == [7, 9, 6, 10] and sum(map(sum, T)) == 32, says="7 + 9 + 6 + 10 = 32")
    a("triangle", sum(1 for i in range(1, 7) for j in range(1, i + 1)) == 21 == sum(1 for j in range(1, 7) for i in range(j, 7)), says="21")
    a("product sign", _prod(range(1, 5)) == 24 and rounds_to(1.10 * 0.95 * 1.20, "1.254"), says="1.254")
    # Example 1
    seats = sum(18 + 4 * k for k in range(1, 13))
    takings = sum((18 + 4 * k) * (30 - k) for k in range(1, 13))
    a("theatre", sum(range(1, 13)) == 78 and sum(k * k for k in range(1, 13)) == 650 and seats == 528 == 216 + 312 and takings == 11836 == 6480 + 7956 - 2600 and all((18 + 4 * k) * (30 - k) == 540 + 102 * k - 4 * k * k for k in range(1, 13)) and rounds_to(takings / seats, "22.42") and 22 * 29 == 638 and 66 * 18 == 1188 and (29 + 18) / 2 == 23.5, says="11{,}836")
    # Example 2
    f = [38, 92, 54, 13, 3]
    n = sum(f)
    cars = sum(x * c for x, c in enumerate(f))
    sq = sum(x * x * c for x, c in enumerate(f))
    mean = cars / n
    direct = sum(c * (x - mean) ** 2 for x, c in enumerate(f))
    a("cars", n == 200 and cars == 251 and mean == 1.255 and sq == 473 and close(n * mean**2, 315.005) and close(sq - n * mean**2, 157.995) and close(direct, 157.995) and rounds_to((sq - n * mean**2) / 199, "0.7939") and rounds_to(math.sqrt(direct / 199), "0.891") and [round(c * (x - mean) ** 2, 3) for x, c in enumerate(f)] == [59.851, 5.982, 29.971, 39.585, 22.605], says="157.995")
    # Example 3
    e = [2, 2, 2.5, 2.5, 3, 3]
    rows = [sum(e[i:]) for i in range(6)]
    cols = [(j + 1) * e[j] for j in range(6)]
    a("deposits", [500 * r for r in (0.004, 0.004, 0.005, 0.005, 0.006, 0.006)] == e and sum(e) == 15 and rows == [15, 13, 11, 8.5, 6, 3] and cols == [2, 4, 7.5, 10, 15, 18] and sum(rows) == sum(cols) == 56.5 and 6 * 15 == 90 and 360 * 361 // 2 == 64980, says="64,980")
    # problems
    a(1, sum(4 * k - 1 for k in range(1, 6)) == 55 and sum(2**j for j in range(5)) == 31 and sum(F(1, i) for i in range(2, 6)) == F(77, 60) and rounds_to(77 / 60, "1.283") and sum((-1) ** k * k for k in range(1, 7)) == 3 and sum(5 for _ in range(3, 8)) == 25, says="55, 31, 77/60, 3 and 25")
    a(2, [5 * k for k in (1, 20)] == [5, 100] and [2 * k + 5 for k in (1, 47)] == [7, 99] and [2 * k - 1 for k in (4, 50)] == [7, 99] and 50 - 4 + 1 == 47 and 2**10 == 1024, says="20, 47, 10 and n terms")
    a(3, 3 * 50 - 2 * (-12) + 20 * 4 == 254 and 150 - 2 * (-12) + 4 == 178 and 50 - 20 * 2.5 == 0 and 2 * 3 + 1 * 4 == 10, says="254, 53, 43, cannot be found, 0")
    a(4, sum((k - 2) ** 2 for k in range(3, 13)) == 385 == sum(j * j for j in range(1, 11)) and sum((k + 1) * 3**k for k in range(10)) == sum(j * 3 ** (j - 1) for j in range(1, 11)) and sum(range(5, 21)) == 200 and 16 * 12.5 == 200 and sum((10 - k) ** 2 for k in range(1, 10)) == 285, says="(c) 200. (d) 285.")
    a(5, _prod(range(1, 6)) == 120 and _prod(1 + F(1, k) for k in range(1, 5)) == 5 and 2**3 * 30 == 240 and 4 * 6 * 10 == 240 and 2**10 == 1024 and _prod(1 + F(1, k) for k in range(1, 6)) == 6, says="120, 5, 240, 20 against 1,024, and 1")
    m = [4, 10, 6]
    x = [0.2, 0.5, 1.4]
    mx = sum(p * q for p, q in zip(m, x))
    a(6, close(mx, 14.2) and close(mx / 20, 0.71) and close((14.2 + 2 * 5.8) / 25.8, 1.0) and close(sum(p * (q + 0.3) for p, q in zip(m, x)) / 20, 1.01), says="5.8 kg")
    y = [210, 340, 185, 420, 265]
    p = [200, 355, 190, 380, 270]
    err = [u - v for u, v in zip(y, p)]
    a(7, err == [10, -15, -5, 40, -5] and sum(v * v for v in err) == 1975 and rounds_to(math.sqrt(395), "19.9") and sum(err) == 25 and rounds_to(math.sqrt(125), "11.2") and rounds_to(100 * 1600 / 1975, "81") and sum(abs(v) for v in err) / 5 == 15, says="about 19.9 loaves")
    B = [[12, 15, 11, 18], [8, 9, 14, 10], [20, 17, 19, 22]]
    a(8, [sum(r) for r in B] == [56, 41, 78] and [sum(B[i][j] for i in range(3)) for j in range(4)] == [40, 41, 44, 50] and 56 + 41 + 78 == 175 and 40 + 41 + 44 + 52 == 177, says="The Q4 total should be 50")
    b = [1012.1, 1013.4, 1014.0, 1012.8, 1013.9, 1012.5, 1013.1, 1013.6, 1012.9, 1013.7]
    sb = sum(b)
    sbb = sum(v * v for v in b)
    mb = sb / 10
    c = [round(v - 1000, 1) for v in b]
    dist = [round(v - 1013.2, 1) for v in b]
    a(9, close(sb, 10132.0) and close(sbb, 10265745.94) and close(mb**2, 1026574.24) and close(sbb - 10 * mb**2, 3.54, 1e-6) and rounds_to(3.54 / 9, "0.3933") and rounds_to(math.sqrt(3.54 / 9), "0.627") and 10 * 1013**2 == 10261690 and close(sbb - 10261690, 4055.94, 1e-6) and rounds_to(math.sqrt(4055.94 / 9), "21.2") and close(10 * 1013.2**2 - 10 * 1013**2, 4052.4, 1e-6) and sig(sbb, 7) == 10265750 and close(10265750 - 10265742.4, 7.6) and rounds_to(math.sqrt(7.6 / 9), "0.919") and rounds_to(100 * (math.sqrt(7.6 / 9) / math.sqrt(3.54 / 9) - 1), "47") and close(sum(c), 132.0) and close(sum(v * v for v in c), 1745.94) and close(10 * 13.2**2, 1742.4) and dist == [-1.1, 0.2, 0.8, -0.4, 0.7, -0.7, -0.1, 0.4, -0.3, 0.5] and close(sum(v * v for v in dist), 3.54), says="(c) 0.92 hPa")
    ps = [0.9, 0.8, 0.95, 0.5, 0.7]
    logs = [round(math.log10(v), 4) for v in ps]
    a(10, close(_prod(ps), 0.2394) and logs == [-0.0458, -0.0969, -0.0223, -0.3010, -0.1549] and close(sum(logs), -0.6209) and rounds_to(10**-0.6209, "0.2394") and rounds_to(100 * 0.3010 / 0.6209, "48") and rounds_to(math.log10(0.9), "-0.045757") and rounds_to(10000 * math.log10(0.9), "-457.57") and rounds_to(10 ** (10000 * math.log10(0.9) + 458), "2.7") and close(0.9 * 0.8, 0.72) and close(0.72 * 0.95, 0.684) and close(0.684 * 0.5, 0.342), says="48% of the sum")
    a(11, sum(1 for i in range(1, 9) for j in range(i + 1, 9)) == 28 == sum(1 for j in range(1, 9) for i in range(1, j)) and 64 - 8 == 56 == 2 * 28 and 20 * 19 // 2 == 190 and 8 * 7 // 2 == 28, says="190 for 20 teams")
    a(12, sum(range(1, 101)) == 5050 == 100 * 101 // 2 and sum(101 - k for k in range(1, 101)) == 5050 and 50 * 51 // 2 == 1275 and sum(range(51, 101)) == 3775 and 50 * 75.5 == 3775 and 12 * 13 // 2 == 78 and 20 * 21 // 2 == 210, says="3{,}775")
    av = (1, 2, 3)
    a(13, sum(av) ** 2 == 36 and sum(v * v for v in av) == 14 and 1 * 2 + 1 * 3 + 2 * 3 == 11 and [sum(u * v for u, v in zip(av, bv)) for bv in ((0, 0, 5), (5, 0, 0), (1, 2, 2))] == [15, 5, 11] and 6 * 5 == 30, says="15, 5 and 11 against 30")
    # the paper and the program
    A = 0.385875 / 0.3316875
    Bk = 0.15 + 0.425 * A
    C = 0.2775 + 0.78625 * A
    a("pagerank", close(0.15 + 0.85 * 0.2775, 0.385875) and close(0.85 * 0.78625, 0.6683125) and close(0.15 + 0.85 * 0.15, 0.2775) and close(0.425 + 0.85 * 0.425, 0.78625) and rounds_to(A, "1.1634") and rounds_to(Bk, "0.6444") and rounds_to(C, "1.1922") and close(A + Bk + C, 3.0) and close(A, 0.15 + 0.85 * C) and close(C, 0.15 + 0.85 * (A / 2 + Bk)) and rounds_to(0.15 + 0.85 * 1.1922, "1.1634") and [round(v / 3, 3) for v in (A, Bk, C)] == [0.388, 0.215, 0.397], says="3.0000")
    a("program", 458 - 323 == 135, says="135 powers of ten")


def _geo(a, r, n):
    return n * a if r == 1 else a * (1 - r**n) / (1 - r)


@page(S + "arithmetic-and-geometric-sequences/")
def _(a):
    # the lesson's own numbers
    def level(n):
        return 500 * (1 - 0.6**n)

    a("opening", 200 + 120 + 72 == 392 and 90 * 200 == 18000, says="392 mg")
    a("two terms", (51 - 23) / 7 == 4 and 23 - 4 * 4 == 7 and 7 + 99 * 4 == 403, says="403")
    well = sum(90 + 6 * k for k in range(80))
    a("well", 90 + 79 * 6 == 564 and well == 26160 == 80 * 654 // 2 and (90 + 564) / 2 == 327 and sum(2 * k - 1 for k in range(1, 8)) == 49, says="26{,}160")
    a("geometric", 486 / 18 == 27 and 2 * 3**9 == 39366 and [200 * 0.6**k for k in range(4)][3] - 43.2 < 1e-9 and close(200 + 43.2, 243.2) and 120 + 72 == 192, says="39{,}366")
    a("dose", close(_geo(200, 0.6, 10), level(10)) and [round(level(n), 1) for n in (1, 2, 3, 5, 10)] == [200, 320, 392, 461.1, 497.0] and round(level(90), 1) == 500.0 and sig(500 * 0.6**90, 1) == 5e-18 and close(0.4 * 500, 200) and close(0.6 * 500, 300), says="461.1")
    root = (-87 + math.sqrt(87**2 + 12 * 10000)) / 6
    a("backwards", 87**2 + 12 * 10000 == 127569 and rounds_to(math.sqrt(127569), "357.17") and rounds_to(root, "45.03") and 45 / 2 * (180 + 264) == 9990 and 46 / 2 * (180 + 270) == 10350 and rounds_to(math.log(0.1) / math.log(0.6), "4.51") and rounds_to(level(4), "435.2") and rounds_to(level(5), "461.1"), says="45.03")
    a("means", rounds_to(math.sqrt(0.75), "0.866") and 1000 * 1.5 * 0.5 == 750 and rounds_to(100 * (1 - math.sqrt(0.75)), "13.4"), says="13.4%")
    # Example 1
    first = 2 * math.pi * 2.005
    last = 2 * math.pi * 5.995
    whole = 400 * (first + last) / 2
    part = 250 * (first + 2 * math.pi * 4.495) / 2
    a("roll", rounds_to(first, "12.598") and rounds_to(last, "37.668") and rounds_to(2 * math.pi * 0.01, "0.0628") and rounds_to((first + last) / 2, "25.133") and rounds_to(whole, "10053") and close(whole, math.pi * (36 - 4) / 0.01) and rounds_to(math.pi * 32, "100.53") and rounds_to(2 * math.pi * 4.495, "28.243") and rounds_to(part, "5105") and rounds_to(100 * part / whole, "51") and 2.5 / 4 == 0.625, says="10{,}053")
    # Example 2
    g = 1.004**120
    total = _geo(301.2, 1.004, 120)
    a("savings", rounds_to(120 * math.log(1.004), "0.47904") and rounds_to(g, "1.61453") and rounds_to(300 * g, "484.36") and rounds_to((g - 1) / 0.004, "153.632") and rounds_to(total, "46274") and rounds_to(36000 * g, "58123") and rounds_to(total - 36000, "10274"), says="46{,}274")
    # Example 3
    a("storage", [2**n - 1 for n in (4, 6, 7)] == [15, 63, 127] and rounds_to(100 / 3.75, "26.7") and 100 / 8 == 12.5 and rounds_to(math.log2(116), "6.86") and 16 + 32 == 48 and 100 - 48 == 52, says="6.86")
    # problems
    a(1, 7 + 19 * 4 == 83 and 3 * 2**9 == 1536 and 100 - 19 * 7 == -33 and F(81, 3**9) == F(1, 243) and 20**2 == 400 and 5 * (-2) ** 9 == -2560 and rounds_to(16 / 9, "1.78"), says="(f) −2,560")
    a(2, (34 - 10) / 6 == 4 and 10 - 12 == -2 and -2 + 49 * 4 == 194 and 162 / 6 == 27 and 2 * 3**7 == 4374 and 48 * 4 == 192, says="$$a_6 = 192$$")
    a(3, 20 * (7 + 83) / 2 == 900 and sum(2 * k - 1 for k in range(1, 51)) == 2500 and 100 - 7 * 14 == 2 and 100 - 7 * 15 == -5 and sum(100 - 7 * k for k in range(15)) == 765 and sum(3 * k + 2 for k in range(10, 41)) == 2387 == 31 * 77, says="900, 2,500, 765 and 2,387")
    a(4, sum(3 * 2**k for k in range(10)) == 3069 and sum(F(81, 3**k) for k in range(8)) == F(3280, 27) and rounds_to(3280 / 27, "121.48") and sum(5 * (-2) ** k for k in range(9)) == 855 and 5 + 20 + 80 + 320 + 1280 == 1705 and 10 + 40 + 160 + 640 == 850 and 3**8 == 6561 and rounds_to(13 / 27, "0.48"), says="3,280/27")
    a(5, (162 / 2) ** 0.25 == 3 and math.sqrt(36) == 6 and rounds_to(math.sqrt(2.16), "1.470") and rounds_to(1.470**2, "2.16") and 1.5**2 == 2.25 and math.sqrt(324) == 18, says="About 47.0%")
    a(6, [round(9.8 * n - 4.9, 1) for n in range(1, 6)] == [4.9, 14.7, 24.5, 34.3, 44.1] and close(4.9 * 25, 122.5) and close(44.1 / 122.5, 0.36) and close(4.9 + 14.7 + 24.5 + 34.3, 78.4), says="36% of it in the last second")
    a(7, sum(128 // 2**k for k in range(1, 8)) == 127 and _geo(64, 0.5, 7) == 127 and 50 + 25 + 12 + 6 + 3 + 2 + 1 == 99, says="(d) 99")
    a(8, 50 * 0.3 == 15 and rounds_to(20 * 0.3 / 0.7, "8.57") and rounds_to(math.log(0.05) / math.log(0.7), "8.4") and rounds_to(1 - 0.7**8, "0.942") and rounds_to(1 - 0.7**9, "0.960") and close(12 / 0.3, 40) and close(0.7 * 40 + 12, 40) and 8 * 12 == 96, says="(d) 40 mg")
    a(9, sum(30 + 2 * k for k in range(24)) == 1272 and 24 * (30 + 78) / 2 == 1296 and rounds_to(1000 * 1.05**9, "1551.33") and rounds_to(1000 * 1.05**10, "1628.89") and sum(2**k for k in range(11)) == 2047, says="(c) 2,047")
    a(10, 3000 + 11 * 3000 == 36000 and 3000 * 2**11 == 6144000 and 10500 / 6000 == 1.75 and rounds_to(6144000 / 36000, "171"), says="36,000 or 6,144,000")
    a(11, 70 + 4 * 45 == 250 == 10 * (7 + 43) // 2 and all(3 * n * n + 5 * n - 3 * (n - 1) ** 2 - 5 * (n - 1) == 6 * n + 2 for n in range(1, 20)) and 3 * 4 + 10 == 22, says="6n + 2")
    prod = 1
    for k in range(10):
        prod *= 2**k
    a(12, prod == 2**45 and rounds_to(2**4.5, "22.6") and rounds_to(math.sqrt(512), "22.6"), says="2^{45}")
    a(13, rounds_to(1 / 0.07, "14.3") and rounds_to(1.07**10, "1.967") and rounds_to((1.07**10 - 1) / 0.07, "13.8") and (1.07**10 - 1) > 0.967 and rounds_to(100 * ((1.07**10 - 1) / 0.07) / (1 / 0.07), "97"), says="13.8")
    # the paper and the program
    a("malthus", 225 / 25 == 9 and 2**9 == 512 and 2**12 == 4096 and sig(2**80, 2) == 1.2e24 and sig(1.2e33 / 1.5e14, 1) == 8e18 and [7 * 2**k for k in range(5)][-1] == 112 and 7 * 5 == 35 and 112 - 35 == 77 and 225 / 3 == 75, says="seventy-seven")
    a("program", rounds_to(_geo(301.2, 1.004, 120), "46273.95") and rounds_to(_geo(200, 0.6, 6), "476.67") and _geo(1, 2, 7) == 127 and _geo(5, 1, 4) == 20, says="46273.95")


def _s1(n):
    return n * (n + 1) // 2


def _s2(n):
    return n * (n + 1) * (2 * n + 1) // 6


def _h(n):
    return sum(F(1, k) for k in range(1, n + 1))


@page(S + "sums-worth-knowing/")
def _(a):
    N = range(1, 31)
    a("opening", [1 + 100, 4 + 81, 9 + 64] == [101, 85, 73] and [4 - 1, 9 - 4, 16 - 9, 25 - 16] == [3, 5, 7, 9] and 9 / 4 == 2.25 and rounds_to(16 / 9, "1.78") and sum(k * k for k in range(1, 11)) == 385, says="1 + 100 = 101")
    km = [23412, 23530, 23530, 23795, 23871, 24103]
    a("counter", [y - x for x, y in zip(km, km[1:])] == [118, 0, 265, 76, 232] and 118 + 0 + 265 + 76 + 232 == 691 == km[-1] - km[0], says="691 km")
    a("odd", all(sum(2 * k + 1 for k in range(n)) == n * n for n in N), says="n^2 - 0^2 = n^2")
    a("sum k", all((n + 1) ** 2 - 1 == 2 * sum(range(1, n + 1)) + n and sum(range(1, n + 1)) == _s1(n) for n in N) and 11**2 - 1 == 120 == 2 * 55 + 10, says="2 \\cdot 55 + 10 = 120")
    a("sum k2", all((n + 1) ** 3 - 1 == 3 * _s2(n) + 3 * _s1(n) + n and _s2(n) == sum(k * k for k in range(1, n + 1)) for n in N) and [_s2(n) for n in (1, 2, 3, 4)] == [1, 5, 14, 30] and _s2(30) == 9455 and [_s2(n) for n in (12, 13, 14)] == [650, 819, 1015] and 1015 - 1000 == 15 and 1000 - 819 == 181, says="9{,}455 \\text{ oranges}")
    a("cubes", all(sum(k**3 for k in range(1, n + 1)) == _s1(n) ** 2 for n in N), says="a surprising form")
    a("leading", round(1000**3 / 3) == 333333333 and 1000**2 // 2 == 500000 and round(1000 / 6) == 167 and _s2(1000) == 333833500 and rounds_to(100 * (_s2(1000) - 1000**3 / 3) / _s2(1000), "0.15") and rounds_to(3000 ** (1 / 3), "14.4") and _s2(100) == 338350 and _s2(200) == 2686700 and rounds_to(_s2(200) / _s2(100), "7.94") and close(100 * 3 / 2000, 0.15) and close(100 * 3 / 20, 15) and _s2(8) == 204 and rounds_to(8**3 / 3, "171") and 8 * 8 // 2 == 32, says="7.94 times")
    a("fractions", [sum(F(1, k * (k + 1)) for k in range(1, n + 1)) for n in (1, 2, 3, 4)] == [F(1, 2), F(2, 3), F(3, 4), F(4, 5)] and sum(F(1, k * (k + 1)) for k in range(1, 100)) == F(99, 100) and all(F(1, k) - F(1, k + 1) == F(1, k * (k + 1)) for k in N), says="\\tfrac{99}{100}")
    a("geometric", all(sum(2**k for k in range(n)) == 2**n - 1 and (r - 1) * sum(r**k for k in range(n)) == r**n - 1 for n in N for r in (3, 5, F(1, 2))), says="2^n - 2^0 = 2^n - 1")
    a("steps table", all((k + 1) ** 3 - k**3 == 3 * k * k + 3 * k + 1 and (k + 1) ** 2 - k * k == 2 * k + 1 and -F(1, k + 1) + F(1, k) == F(1, k * (k + 1)) for k in N), says="Its step, from k to k + 1")
    a("harmonic", _h(1) == 1 and _h(2) == F(3, 2) and rounds_to(float(_h(3)), "1.833") and rounds_to(float(_h(4)), "2.083") and all(_h(2**m) >= 1 + F(m, 2) for m in range(11)) and 1 + 198 / 2 == 100 and rounds_to(float(_h(1000)), "7.485") and rounds_to(math.log(1000), "6.908") and rounds_to(math.log(1000) + 0.5772, "7.485"), says="6.908 + 0.577 = 7.485")
    # Example 1
    a("cannonballs", sum(_s1(k) for k in range(1, 13)) == 364 == (650 + 78) // 2 == 12 * 13 * 14 // 6 and _s2(12) == 650 and _s1(12) == 78 and all(sum(_s1(k) for k in range(1, n + 1)) == n * (n + 1) * (n + 2) // 6 for n in N) and [1, 1 + 3, 1 + 3 + 6] == [1, 4, 10], says="364 balls")
    # Example 2
    def squares(n):
        return sum(1 for k in range(1, n + 1) for x in range(n - k + 1) for y in range(n - k + 1))
    a("board", squares(8) == 204 == sum((9 - k) ** 2 for k in range(1, 9)) == 8 * 9 * 17 // 6 and squares(2) == 5 and squares(3) == 14 == 9 + 4 + 1 and all(squares(n) == _s2(n) for n in range(1, 12)), says="204 squares")
    # Example 3
    a("no top", _s2(20) == 2870 and 900 + 841 + 784 == 2525 and 2870 - 2525 == 345 and 17 * 121 > 345 and sum(k * k for k in range(11, 31)) == 9070 == 9455 - 385 == 2870 + 4200 + 2000 and 20 * _s1(20) == 4200 and 9070 / 20 == 453.5 and 9070 / 2870 > 3, says="9{,}455 - 385 = 9{,}070")
    a("wrong", 1 + 4 == 5 and (1 + 2) ** 2 == 9 and _s2(8) == 204 and rounds_to(8**3 / 3, "171"), says="it gives 171 where the sum is 204")
    # problems
    a(1, _s1(200) == 20100 and _s2(20) == 2870 and sum(k * k + 3 * k for k in range(1, 16)) == 1600 == 1240 + 360 and _s2(15) == 1240 and sum(k**3 for k in range(1, 11)) == 3025 == 55**2 and all(sum(6 * k * k - 2 * k for k in range(1, n + 1)) == 2 * n * n * (n + 1) for n in N) and 4 + (24 - 4) == 24, says="(d) 3,025")
    a(2, rounds_to(sum(math.sqrt(k + 1) - math.sqrt(k) for k in range(1, 21)), "3.583") and rounds_to(math.sqrt(21) - 1, "3.583") and close(sum(math.log10((k + 1) / k) for k in range(1, 100)), 2) and sum(F(1, k * (k + 1)) for k in range(1, 50)) == F(49, 50) and all(sum(3**k - 3 ** (k - 1) for k in range(1, n + 1)) == 3**n - 1 == 2 * sum(3 ** (k - 1) for k in range(1, n + 1)) for n in N) and 1 + 3 + 9 == 13 == (27 - 1) // 2, says="3.583")
    a(3, sum(range(11, 41)) == 765 == 820 - 55 and sum(k * k for k in range(51, 101)) == 295425 == 338350 - 42925 and sum(k * k for k in range(2, 41, 2)) == 11480 == 4 * 2870 and sum(k * k for k in range(1, 40, 2)) == 10660 == 22140 - 11480 and _s2(40) == 22140 and 30 * 25.5 == 765, says="(d) 10,660")
    a(4, 150**3 // 3 == 1125000 and _s2(150) == 1136275 and 1136275 - 1125000 == 11275 and rounds_to(100 * 11275 / 1136275, "0.99") and close(3 / 300, 0.01) and _s1(1999) == 1999000 and _s1(19999) == 199990000 and rounds_to(199990000 / 1999000, "100.05") and [F(n, 2) / _s1(n) for n in (9, 99, 999)] == [F(1, 10), F(1, 100), F(1, 1000)], says="0.99% short")
    Fb = lambda n: F(n**3, 3) + F(n * n, 2)
    a(5, all(_s1(n) ** 2 - _s1(n - 1) ** 2 == n**3 and Fb(n) - Fb(n - 1) == n * n - F(1, 6) and n * (n + 1) * (n + 2) // 3 - (n - 1) * n * (n + 1) // 3 == n * (n + 1) for n in N) and Fb(1) == F(5, 6) and 2 + 6 + 12 == 20 == 3 * 4 * 5 // 3 and Fb(2) == F(14, 3) and 5 - Fb(2) == F(2, 6), says="(a) and (c) are true")
    a(6, _s1(10) == 55 and 55000 / 55 == 1000 and 10 + 9 + 8 + 7 == 34 and 66000 - 34000 == 32000 and 66000 - 4 * 5500 == 44000 and rounds_to(100 * 2 / 11, "18") and all(F(n, _s1(n)) == F(2, n + 1) for n in N) and (10000 + 1000) / 2 == 5500, says="(b) 32,000 dollars")
    a(7, _h(4) / 2 == F(25, 24) and rounds_to(25 / 24, "1.04") and close(4 - 0.5772, 3.4228) and rounds_to(math.exp(3.4228), "30.7") and rounds_to(float(_h(30)), "3.995") and rounds_to(float(_h(31)), "4.027") and rounds_to(math.exp(9.4228), "12367") and sum(1 / k for k in range(1, 12367)) < 10 < sum(1 / k for k in range(1, 12368)) and 1 + 18 / 2 == 10 and 2**18 == 262144 and rounds_to(math.exp(2), "7.4"), says="(b) 31 blocks")
    a(8, sum(k - 1 for k in range(1, 1001)) == 499500 and 999999 * 1000000 // 2 == 499999500000 and rounds_to(499999500000 / 1e8, "5000") and rounds_to(5000 / 60, "83") and rounds_to(math.log2(1e6), "19.93") and sig(1e6 * math.log2(1e6), 3) == 1.99e7 and rounds_to(1e6 * math.log2(1e6) / 1e8, "0.2") and rounds_to(math.log2(1e7), "23.25") and rounds_to(10 * 23.25 / 19.93, "11.7") and rounds_to(0.2 * 11.7, "2.3") and 5.5 < 8300 / 60 / 24 < 6, says="(a) 499,500")
    a(9, F(21, 6) == F(7, 2) and rounds_to(91 / 6, "15.17") and F(91, 6) - F(7, 2) ** 2 == F(35, 12) and rounds_to(35 / 12, "2.917") and rounds_to(math.sqrt(35 / 12), "1.71") and all(F(_s2(n), n) - F(_s1(n), n) ** 2 == F(n * n - 1, 12) for n in N) and F(399, 12) == F(133, 4) and 399 / 12 == 33.25 and rounds_to(math.sqrt(33.25), "5.77") and sum((x - 3.5) ** 2 for x in range(1, 7)) == 17.5, says="33.25 for 20 faces")
    a(10, 12 * 11 // 2 == 66 and (12 - 12) * (12 + 11) == 0 and rounds_to((1 + math.sqrt(801)) / 2, "14.65") and 14 * 13 // 2 == 91 and 15 * 14 // 2 == 105 and 105 - 100 == 5 and all(n * (n - 1) // 2 != 100 for n in range(200)), says="(a) 12 people")
    true11 = sum(F(1, k * (k + 2)) for k in range(1, 51))
    a(11, true11 == F(3875, 5304) == F(1, 2) * (1 + F(1, 2) - F(1, 51) - F(1, 52)) and rounds_to(float(true11), "0.731") and rounds_to(0.5 * (1 - 1 / 52), "0.490") and close(1 / 3 + 1 / 8 + 1 / 15, 0.525) and all(F(1, 2) * (F(1, k) - F(1, k + 2)) == F(1, k * (k + 2)) for k in N), says="\\tfrac{3875}{5304}")
    q = lambda n: sum(1 / k**2 for k in range(1, n + 1))
    a(12, rounds_to(q(10), "1.5498") and rounds_to(q(1000), "1.6439") and all(q(n) < 2 - 1 / n for n in range(2, 200)) and rounds_to(math.pi**2 / 6, "1.6449") and q(2) == 1.25 and 2 - 1 / 10 == 1.9, says="between 1.6439 and 2")
    a(13, sum(2**k for k in range(11)) == 2047 and all(sum(k * 2**k for k in range(1, n + 1)) == (n - 1) * 2 ** (n + 1) + 2 for n in N) and 9 * 2048 + 2 == 18434 and rounds_to(18434 / 2047, "9.005") and 1024 + 512 == 1536 and all((k - 1) * 2 ** (k + 1) - (k - 2) * 2**k == k * 2**k for k in N), says="18,434 for n = 10")
    # the paper and the program
    a("archimedes", 6 * 25 + 1 * 15 == 165 == 3 * 55 and 4 * 36 + 2 * 12 == 168 == 3 * (4 + 16 + 36) and all((n + 1) * n * n + _s1(n) == 3 * _s2(n) and 3 * _s2(n - 1) < n**3 < 3 * _s2(n) for n in N) and [_s2(9), _s2(10), _s2(99), _s2(100)] == [285, 385, 328350, 338350], says="0.32835")
    a("program", [_s2(30), _s2(13), _s2(14), _s2(30) - _s2(10), _s2(20), _s2(1000)] == [9455, 819, 1015, 9070, 2870, 333833500] and rounds_to(sum(1 / k for k in range(1, 1001)), "7.485") and rounds_to(sum(1 / k for k in range(1, 10**6 + 1)), "14.393") and rounds_to(math.log(1000), "6.9"), says="333833500 333333333")


def _inf(a, r):
    return a / (1 - r)


@page(S + "infinite-geometric-series/")
def _(a):
    N = range(1, 31)
    cans = lambda n: 1000 * (1 - 0.7**n) / 0.3
    a("table", [round(cans(n), 1) for n in (1, 2, 3, 4, 5, 10, 20, 30, 40)] == [1000.0, 1700.0, 2190.0, 2533.0, 2773.1, 3239.2, 3330.7, 3333.3, 3333.3] and all(cans(n) < 3333.4 for n in range(1, 200)) and 1000 / 0.3 - cans(10) < 100 < 1000 / 0.3 - cans(9) and 1000 / 0.3 - cans(20) < 3 < 1000 / 0.3 - cans(19) and 1000 / 0.3 - cans(30) < 0.1 < 1000 / 0.3 - cans(29), says="3,239.2")
    a("sum", rounds_to(_inf(1000, 0.7), "3333.3") and rounds_to(0.7**10, "0.028") and rounds_to(0.7**20, "0.0008") and close(0.7**3, 0.343) and rounds_to(0.343 * 1000 / 0.3, "1143.3") and rounds_to(1000 / 0.3 - 2190, "1143.3"), says="1,143.3")
    a("balance", close(0.3 * _inf(1000, 0.7), 1000) and close(_inf(1000, 0.7), 1000 + 0.7 * _inf(1000, 0.7)), says="0.3\\,T = 1000")
    a("square", _inf(F(1, 2), F(1, 2)) == 1 and all(1 - sum(F(1, 2**k) for k in range(1, n + 1)) == F(1, 2**n) for n in N), says="\\frac{1/2}{1 - 1/2} = 1")
    a("cases", [sum(1.5**k for k in range(n)) for n in (1, 2, 3, 4)] == [1, 2.5, 4.75, 8.125] and [sum((-1) ** k for k in range(n)) for n in (1, 2, 3, 4)] == [1, 0, 1, 0] and [sum(F(-1, 2) ** k for k in range(n)) for n in (1, 2, 3, 4, 5)] == [1, F(1, 2), F(3, 4), F(5, 8), F(11, 16)] and float(F(11, 16)) == 0.6875 and _inf(1, F(-1, 2)) == F(2, 3) and _inf(1, 2) == -1, says="0.6875")
    a("how many", rounds_to(math.log(1 / 3333.3) / math.log(0.7), "22.7") and 3333.3 * 0.7**23 < 1 < 3333.3 * 0.7**22 and rounds_to(0.5**10, "0.001") and rounds_to(100 * 0.99**100, "37") and 0.99**459 < 0.01 < 0.99**458 and all(r ** (1 / (1 - r)) < 0.37 and r ** (5 / (1 - r)) < 0.01 for r in (0.1, 0.5, 0.7, 0.9, 0.99, 0.999)), says="22.7")
    a("decimals", _inf(F(3, 10), F(1, 10)) == F(1, 3) and _inf(F(27, 100), F(1, 100)) == F(27, 99) == F(3, 11) and F(1, 10) + _inf(F(6, 100), F(1, 10)) == F(1, 6) and _inf(F(6, 100), F(1, 10)) == F(1, 15), says="\\frac{1}{10} + \\frac{1}{15} = \\frac16")
    a("nines", _inf(F(9, 10), F(1, 10)) == 1 and all(1 - sum(F(9, 10**k) for k in range(1, n + 1)) == F(1, 10**n) for n in N), says="0.999\\ldots = \\frac{9/10}{1 - 1/10}")
    # Example 1
    r = 1 / 1.04
    a("scholarship", [round(12000 / 1.04**k) for k in (1, 2, 3)] == [11538, 11095, 10668] and rounds_to(r, "0.9615") and close(_inf(12000 / 1.04, r), 300000) and rounds_to(r**50, "0.1407") and rounds_to(300000 * (1 - r**50), "257786") and rounds_to(300000 * r**50, "42214") and 0.04 * 300000 == 12000 and rounds_to(12000 / 1.04**100, "238") and rounds_to(100 * r**50, "14"), says="257{,}786")
    # Example 2
    a("chase", 100 / 8 == 12.5 and 3 * 12.5 == 37.5 and rounds_to(37.5 / 8, "4.69") and rounds_to(3 * 37.5 / 8, "14.06") and rounds_to(14.0625 / 8, "1.76") and 3 / 8 == 0.375 and _inf(12.5, 0.375) == 20 and _inf(100, 0.375) == 160 and 8 * 20 == 100 + 3 * 20 == 160, says="\\frac{12.5}{0.625} = 20")
    # Example 3
    t0 = math.sqrt(2 / 4.9)
    rho = math.sqrt(0.75)
    a("ball", _inf(2, 0.75) == 8 and rounds_to(2 + 2 * (1.5 + 1.125 + 0.84375), "8.94") and 2 + 2 * _inf(1.5, 0.75) == 14 == 2 * 8 - 2 and rounds_to(t0, "0.639") and rounds_to(rho, "0.866") and rounds_to(2 * rho / (1 - rho), "12.93") and rounds_to(t0 * (1 + 2 * rho / (1 - rho)), "8.90") and rounds_to(2 * t0 * rho, "1.107") and rounds_to(2 * t0 * rho**2, "0.958") and rounds_to(0.639 + 1.107 + 0.958, "2.70"), says="8.90 \\text{ seconds}")
    a("wrong", _inf(1, F(-1, 3)) == F(3, 4) and _inf(1, F(1, 3)) == F(3, 2) and [round(float(sum(F(-1, 3) ** k for k in range(n))), 2) for n in (1, 2, 3)] == [1, 0.67, 0.78], says="1, 0.67, 0.78")
    # problems
    a(1, _inf(8, 0.5) == 16 and _inf(1, F(-1, 3)) == F(3, 4) and close(3.3 / 3, 1.1) and close(3.63 / 3.3, 1.1) and _inf(F(2, 3), F(2, 3)) == 2 and _inf(5, F(-1, 5)) == F(25, 6) and rounds_to(25 / 6, "4.17") and [8, 12, 14, 15] == [sum(8 / 2**k for k in range(n)) for n in (1, 2, 3, 4)] and [round(sum((2 / 3) ** k for k in range(1, n + 1)), 2) for n in (1, 2, 3, 4)] == [0.67, 1.11, 1.41, 1.6] and [round(sum(5 * (-0.2) ** k for k in range(n)), 2) for n in (1, 2, 3, 4)] == [5, 4, 4.2, 4.16] and rounds_to(1 - 1 / 3 + 1 / 9 - 1 / 27, "0.74"), says="(f) $$\\tfrac{25}{6}$$")
    a(2, close(1 - 6 / 15, 0.6) and 10 * 1.5 == 15 and 1 - F(4, 3) == F(-1, 3) and 1 - F(4) / F(3, 2) == F(-5, 3) and _inf(4, F(-1, 3)) == 3 and [round(float(sum(4 * F(-1, 3) ** k for k in range(n))), 2) for n in (1, 2, 3, 4)] == [4, 2.67, 3.11, 2.96], says="(d) There is no such series")
    a(3, _inf(F(7, 10), F(1, 10)) == F(7, 9) and _inf(F(45, 100), F(1, 100)) == F(5, 11) and _inf(F(23, 1000), F(1, 100)) == F(23, 990) and F(1, 10) + F(23, 990) == F(122, 990) == F(61, 495) and F(24, 10) + _inf(F(9, 100), F(1, 10)) == F(5, 2) and _inf(F(142857, 10**6), F(1, 10**6)) == F(1, 7) and 7 * 142857 == 999999, says="(c) $$\\tfrac{61}{495}$$")
    a(4, rounds_to(0.5**9, "0.00195") and rounds_to(0.5**10, "0.00098") and _inf(100, 0.9) > 999.99 and rounds_to(math.log(0.001) / math.log(0.9), "65.6") and rounds_to(1000 * 0.9**65, "1.06") and rounds_to(1000 * 0.9**66, "0.96") and rounds_to(math.log(0.01) / math.log(0.999), "4602.9") and close(1 / (1 - 0.999), 1000, 1e-6), says="(c) 4,603 terms")
    a(5, close(1 + 0.02 + 0.0004, 1.0204) and rounds_to(1 / 0.98, "1.020408") and rounds_to(0.02**3, "0.000008") and rounds_to(1 / 0.98 - 1.0204, "0.000008") and _inf(1, 0.5) == 2 == 1 / (4 - 3.5), says="1.0204, off by 0.000008")
    a(6, close(_inf(1000, 0.8), 5000) and close(_inf(1000, 0.9), 10000) and rounds_to(math.log(0.05) / math.log(0.8), "13.4") and rounds_to(0.8**13, "0.055") and rounds_to(0.8**14, "0.044") and close(0.2 * 5000, 1000), says="(c) After 14 rounds")
    a(7, F(5, 6) ** 2 * F(1, 6) == F(25, 216) and F(5, 6) ** 4 * F(1, 6) == F(625, 7776) and _inf(F(1, 6), F(25, 36)) == F(6, 11) and rounds_to(6 / 11, "0.545") and _inf(F(5, 36), F(25, 36)) == F(5, 11) and F(5, 6) * F(6, 11) == F(5, 11) and F(6, 11) == F(1, 6) + F(25, 36) * F(6, 11) and 54 < 100 * 6 / 11 < 55 and 45 < 100 * 5 / 11 < 46, says="(b) $$\\tfrac{6}{11}$$")
    T = 0.92**2 / (1 - 0.08**2)
    R = 0.08 + 0.92 * 0.08 * 0.92 / (1 - 0.08**2)
    a(8, close(0.92**2, 0.8464) and rounds_to(0.92 * 0.08 * 0.08 * 0.92, "0.0054") and close(0.08**2, 0.0064) and rounds_to(T, "0.8519") and rounds_to(0.92 * 0.08 * 0.92, "0.0677") and rounds_to(0.0677 / 0.9936, "0.0681") and rounds_to(R, "0.1481") and close(T + R, 1) and close(T, 23 / 27) and rounds_to(100 * (T - 0.8464), "0.55") and rounds_to(100 * T, "85.2") and rounds_to(100 * R, "14.8"), says="(c) About 85.2%")
    a(9, close(_inf(5 / 1.08, 1.03 / 1.08), 100) and rounds_to(1.03 / 1.08, "0.954") and rounds_to(1.06 / 1.08, "0.981") and close(5 / (1.08 - 1.06), 250) and rounds_to(5 / 1.08, "4.63") and close(5 / (1.08 - 1.09), -500) and close(5 / 0.01, 500) and [round(5 * 1.03**k / 1.08 ** (k + 1), 2) for k in (0, 1, 2)] == [4.63, 4.42, 4.21] and rounds_to(100 * 0.954**100, "0.9"), says="(b) 250 dollars")
    a(10, _inf(F(1, 2), F(1, 2)) == 1 and F(1, 16) + F(1, 32) == F(3, 32) and _inf(F(3, 32), F(1, 16)) == F(1, 10) and 0.1 + 0.2 != 0.3 and repr(0.1 + 0.2) == "0.30000000000000004" and rounds_to(3 / 32, "0.0938") and rounds_to(3 / 32 + 3 / 512, "0.0996") and rounds_to(3 / 32 + 3 / 512 + 3 / 8192, "0.09998"), says="0.30000000000000004")
    a(11, [sum(2**k for k in range(n)) for n in range(1, 7)] == [1, 3, 7, 15, 31, 63] and [sum((-1) ** k for k in range(n)) for n in range(1, 7)] == [1, 0, 1, 0, 1, 0] and _inf(1, F(1, 2)) == 2 and [float(sum(F(1, 2**k) for k in range(n))) for n in (1, 2, 3, 4)] == [1, 1.5, 1.75, 1.875], says="1, 3, 7, 15, 31, 63")
    area = lambda n: 1 + sum(F(3 * 4 ** (k - 1), 9**k) for k in range(1, n + 1))
    a(12, [round(3 * (4 / 3) ** n, 2) for n in (0, 1, 2, 3)] == [3, 4, 5.33, 7.11] and rounds_to(math.log(100 / 3) / math.log(4 / 3), "12.2") and 3 * (4 / 3) ** 12 < 100 < 3 * (4 / 3) ** 13 and F(3, 9) == F(1, 3) and F(12, 81) == F(4, 27) and all(F(3 * 4 ** (k - 1), 9**k) == F(1, 3) * F(4, 9) ** (k - 1) for k in N) and 1 + _inf(F(1, 3), F(4, 9)) == F(8, 5) and [round(float(area(n)), 3) for n in (1, 2, 3)] == [1.333, 1.481, 1.547] and rounds_to(float(area(10)), "1.5998"), says="(c) $$\\tfrac85$$")
    mean = lambda n: sum(k * (5 / 6) ** (k - 1) / 6 for k in range(1, n + 1))
    a(13, all((1 - x) * sum(k * x ** (k - 1) for k in range(1, n + 1)) == sum(x**k for k in range(n)) - n * x**n for n in N for x in (F(5, 6), F(-1, 3))) and rounds_to(10 * (5 / 6) ** 10, "1.6") and rounds_to(50 * (5 / 6) ** 50, "0.0055") and rounds_to(100 * (5 / 6) ** 100, "0.0000012") and close(mean(3000), 6) and 1 / F(1, 6) ** 2 == 36 and close(1 / 0.02, 50) and rounds_to((5 / 6) ** 6, "0.335") and rounds_to(mean(6), "1.98") and rounds_to(mean(20), "5.32") and rounds_to(mean(100), "5.999999"), says="(c) 6 throws")
    # the paper and the program
    a("atari", close(1 / (1 - 0.99), 100) and rounds_to(0.99**50, "0.605") and rounds_to(0.99**500, "0.0066") and rounds_to(math.log(0.01) / math.log(0.99), "458.2") and 60 / 4 == 15 and rounds_to(459 / 15, "31") and close(1 / (1 - 0.9), 10) and rounds_to(math.log(0.01) / math.log(0.9), "43.7") and rounds_to(44 / 15, "3") and rounds_to(100 * 0.9**50, "0.5") and rounds_to(0.99**100, "0.37"), says="458.2")
    a("program", [round(cans(n), 1) for n in range(1, 7)] == [1000.0, 1700.0, 2190.0, 2533.0, 2773.1, 2941.2] and F(1, 10) + _inf(F(23, 1000), F(1, 100)) == F(61, 495) and F(4, 10) + _inf(F(9, 100), F(1, 10)) == F(1, 2), says="61/495 1/7 1/2")


def _omega(limit):
    """Number of prime factors, counted with repeats, of 0..limit."""
    spf = list(range(limit + 1))
    for p in range(2, int(limit**0.5) + 1):
        if spf[p] == p:
            for q in range(p * p, limit + 1, p):
                if spf[q] == q:
                    spf[q] = p
    om = [0] * (limit + 1)
    for n in range(2, limit + 1):
        om[n] = om[n // spf[n]] + 1
    return om


def _hanoi_least(n, neighbours=False):
    """Least number of moves for n discs, by a search through all positions.

    With `neighbours`, a disc may only move between pegs next to each other.
    """
    start, goal = (0,) * n, (2,) * n
    seen, layer, moves = {start}, [start], 0
    while goal not in seen:
        nxt = []
        for s in layer:
            tops = {}
            for disc, peg in enumerate(s):  # disc 0 is the smallest
                tops.setdefault(peg, disc)
            for peg, disc in tops.items():
                for to in range(3):
                    if neighbours and abs(to - peg) != 1:
                        continue
                    if to != peg and tops.get(to, n) > disc:
                        t = s[:disc] + (to,) + s[disc + 1 :]
                        if t not in seen:
                            seen.add(t)
                            nxt.append(t)
        layer, moves = nxt, moves + 1
    return moves


def _ltile(size, hole, x0=0, y0=0, out=None):
    """L-shaped pieces that cover a size by size board without the square hole."""
    out = [] if out is None else out
    if size == 1:
        return out
    h = size // 2
    quarters = [(x0, y0), (x0 + h, y0), (x0, y0 + h), (x0 + h, y0 + h)]
    centre = [(x0 + h - 1, y0 + h - 1), (x0 + h, y0 + h - 1), (x0 + h - 1, y0 + h), (x0 + h, y0 + h)]
    piece = []
    for (qx, qy), c in zip(quarters, centre):
        inside = qx <= hole[0] < qx + h and qy <= hole[1] < qy + h
        if not inside:
            piece.append(c)
        _ltile(h, hole if inside else c, qx, qy, out)
    out.append(piece)
    return out


def _ltile_ok(size, hole):
    pieces = _ltile(size, hole)
    squares = [sq for p in pieces for sq in p]
    is_l = all(len(set(p)) == 3 and max(x for x, _ in p) - min(x for x, _ in p) == 1 and max(y for _, y in p) - min(y for _, y in p) == 1 for p in pieces)
    board = {(x, y) for x in range(size) for y in range(size)} - {hole}
    return is_l and len(squares) == len(set(squares)) and set(squares) == board and len(pieces) == (size * size - 1) // 3


def _breaks(rows, cols, rng):
    """Break a bar into single squares in a random order and count the breaks."""
    pieces, count = [(rows, cols)], 0
    while any(r * c > 1 for r, c in pieces):
        i = rng.choice([j for j, (r, c) in enumerate(pieces) if r * c > 1])
        r, c = pieces.pop(i)
        cuts = [("r", k) for k in range(1, r)] + [("c", k) for k in range(1, c)]
        way, k = rng.choice(cuts)
        pieces += [(k, c), (r - k, c)] if way == "r" else [(r, k), (r, c - k)]
        count += 1
    return count


@page(S + "induction/")
def _(a):
    import random

    N = range(1, 41)
    om = _omega(10**6)
    odd, lead, ahead = [0] * (10**6 + 1), 0, True
    for n in range(1, 10**6 + 1):
        lead += 1 if om[n] % 2 else -1
        odd[n] = odd[n - 1] + om[n] % 2
        ahead = ahead and (n < 2 or lead >= 0)
    a("polya", om[1:11] == [0, 1, 1, 2, 1, 2, 1, 3, 2, 2] and [odd[n] for n in (10, 100, 1000, 10**6)] == [5, 51, 507, 500265] and [n - odd[n] for n in (10, 100, 1000, 10**6)] == [5, 49, 493, 499735] and ahead, says="500,265 against 499,735")
    R = lambda n: 1 + math.comb(n, 2) + math.comb(n, 4)
    prime = lambda n: n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))
    a("patterns", [R(n) for n in range(1, 7)] == [1, 2, 4, 8, 16, 31] and all(prime(2 ** (2**n) + 1) for n in range(5)) and 2**32 + 1 == 641 * 6700417 and all(prime(n * n + n + 41) for n in range(40)) and 40 * 40 + 40 + 41 == 41**2, says="31 regions, not 32")
    a("odd sum", all(sum(2 * i - 1 for i in range(1, n + 1)) == n * n and n * n + 2 * n + 1 == (n + 1) ** 2 for n in N), says="k^2 + 2k + 1 = (k + 1)^2")
    a("powers", [2**n > n * n for n in range(1, 7)] == [True, False, False, False, True, True] and [(2**n, n * n) for n in range(1, 7)] == [(2, 1), (4, 4), (8, 9), (16, 16), (32, 25), (64, 36)] and all(2 * k * k - (k + 1) ** 2 == (k - 1) ** 2 - 2 for k in N) and [k for k in N if (k - 1) ** 2 - 2 <= 0] == [1, 2] and all(2**n > n * n for n in range(5, 300)), says="(k - 1)^2 - 2")
    a("divisible", [4**n - 1 for n in range(1, 5)] == [3, 15, 63, 255] and all((4**n - 1) % 3 == 0 for n in N) and all(4 * (3 * m + 1) - 1 == 3 * (4 * m + 1) for m in N), says="3\\,(4m + 1)")
    lines = lambda n: 1 + n * (n + 1) // 2
    a("lines", [lines(n) for n in range(5)] == [1, 2, 4, 7, 11] and all(lines(k) + k + 1 == 1 + (k + 1) * (k + 2) // 2 for k in range(60)), says="1 + \\frac{(k+1)(k+2)}{2}")
    made = lambda p, q, top: {p * i + q * j for i in range(top) for j in range(top)}
    a("stamps", [n for n in range(1, 300) if n not in made(3, 5, 100)] == [1, 2, 4, 7] and 8 == 3 + 5 and 9 == 3 + 3 + 3 and 10 == 5 + 5, says="9 = 3 + 3 + 3")
    # Example 1
    xs = [F(-1), F(-995, 1000), F(-1, 2), F(-5, 1000), F(0), F(5, 100), F(1), F(7, 2)]
    a("bernoulli", all((1 + x) ** n >= 1 + n * x for x in xs for n in N) and all((1 + k * x) * (1 + x) == 1 + (k + 1) * x + k * x * x for x in xs for k in N) and rounds_to(0.995**20, "0.9046") and close(1 - 20 * 0.005, 0.9) and rounds_to(100 * 0.995**20, "90.46") and rounds_to(1.05**10, "1.6289") and close(0.995**2, 0.990025) and close(0.005**2, 0.000025) and (-2) ** 5 == -32 and 1 + 5 * (-3) == -14, says="0.995^{20} \\approx 0.9046")
    # Example 2
    M = [0, 1]
    for k in range(1, 64):
        M.append(2 * M[k] + 1)
    years = (2**64 - 1) / (365.25 * 86400)
    a("hanoi", all(M[n] == 2**n - 1 for n in range(1, 65)) and [_hanoi_least(n) for n in (1, 2, 3, 4, 5)] == [1, 3, 7, 15, 31] and 2**64 - 1 == 18446744073709551615 and 365.25 * 86400 == 31557600 and rounds_to((2**64 - 1) / 1e19, "1.845") and rounds_to(years / 1e11, "5.845") and rounds_to(years / 1e9, "584.5") and rounds_to(years / 13.8e9, "42") and 2**4 == 16 and 3 + 1 + 3 == 7, says="18{,}446{,}744{,}073{,}709{,}551{,}615")
    # problems
    a(1, all(sum(3 * i - 2 for i in range(1, n + 1)) * 2 == n * (3 * n - 1) and 3 * n * n + 5 * n + 2 == (n + 1) * (3 * n + 2) for n in N) and 1 + 4 + 7 + 10 == 22 == 4 * 11 // 2, says="\\tfrac{4 \\cdot 11}{2} = 22")
    a(2, all((5**n - 1) % 4 == 0 and (n**3 + 2 * n) % 3 == 0 and (7**n - 2**n) % 5 == 0 for n in N) and all((k + 1) ** 3 + 2 * (k + 1) == (k**3 + 2 * k) + 3 * k * k + 3 * k + 3 and 7 * 7**k - 2 * 2**k == 7 * (7**k - 2**k) + 5 * 2**k for k in N) and 5**3 - 1 == 124 == 4 * 31 and 4**3 + 8 == 72 == 3 * 24 and 7**3 - 2**3 == 335 == 5 * 67, says="335 = 5 \\cdot 67")
    a(3, all(2**n >= n + 1 for n in range(300)) and [(3**n, n**3) for n in range(1, 6)] == [(3, 1), (9, 8), (27, 27), (81, 64), (243, 125)] and [n for n in range(1, 300) if not 3**n > n**3] == [3] and [k for k in N if not (k + 1) ** 3 <= 3 * k**3] == [1, 2] and all(3 * k * k <= k**3 and 3 * k + 1 <= 4 * k <= k**3 for k in range(3, 60)) and 3**6 == 729 and 6**3 == 216 and 2**5 == 32, says="3^6 = 729 > 216 = 6^3")
    a(4, 100 - 7 == 93 and 20 - 12 == 8, says="93 times")
    a(5, all(sum(2 * i for i in range(1, n + 1)) == n * n + n for n in N) and [(n * n + n, n * n + n + 1) for n in (1, 2, 3)] == [(2, 3), (6, 7), (12, 13)] and all((k * k + k + c) + (2 * k + 2) == (k + 1) ** 2 + (k + 1) + c == k * k + 3 * k + 2 + c for k in N for c in (0, 1, 5)), says="12 and 13")
    a(6, [lines(n) for n in (3, 7, 13, 14)] == [7, 29, 92, 106] and 13 * 14 == 182 < 198 <= 14 * 15 == 210 and 2 * 3 == 6, says="(b) 14 cuts")
    rng = random.Random(5)
    a(7, all(_breaks(r, c, rng) == r * c - 1 for r, c in [(2, 3), (4, 6), (1, 7), (5, 5), (3, 8)] for _ in range(20)) and 1 + 2 + 2 == 5 == 2 + 3 and 24 - 1 == 23, says="23 breaks")
    worst = [0, 1]
    for n in range(2, 5000):
        worst.append(1 + worst[n // 2])  # the larger side has n // 2 names
    a(8, all(worst[n] <= m for m in range(1, 13) for n in range(2**m)) and 2**20 - 1 == 1048575 >= 10**6 and 2**30 - 1 == 1073741823 >= 10**9 and rounds_to(math.log2(1000001), "19.93") and 2**19 - 1 == 524287 < 10**6 and all((2 ** (k + 1) - 2) // 2 == 2**k - 1 for k in N), says="19.93")
    a(9, [n for n in range(1, 300) if n not in made(4, 5, 80)] == [1, 2, 3, 6, 7, 11] and [12, 13, 14, 15] == [4 * 3, 4 * 2 + 5, 4 + 5 * 2, 5 * 3] and 23 == 5 * 3 + 4 * 2 and all((11 - 5 * j) % 4 for j in range(3)), says="23 = 5 + 5 + 5 + 4 + 4")
    six = [135.0, 120.5, 141.0, 118.5, 132.5, 124.0]
    a(10, (7 - 2) * 180 == 900 and sum(six) == 771.5 and 900 - sum(six) == 128.5 and close(sum(six) + 129.3, 900.8) and 135 + 120.5 + 141 == 396.5 and 118.5 + 132.5 + 124 == 375 and (4 - 2) * 180 == 360, says="128.5°")
    a(11, 2**1 == 2 and all(k + k - (k - 1) == k + 1 for k in N) and all(F(2) ** k * F(2) ** k / F(2) ** (k - 1) == F(2) ** (k + 1) for k in range(0, 12)), says="a^{-1}")
    grow = lambda n: n + n * (n - 1) * (n - 2) // 6
    a(12, [R(n) for n in range(1, 11)] == [1, 2, 4, 8, 16, 31, 57, 99, 163, 256] and all(R(n) == 1 + n * (n - 1) // 2 + n * (n - 1) * (n - 2) * (n - 3) // 24 for n in N) and [grow(n) for n in range(1, 7)] == [1, 2, 4, 8, 15, 26] and all(sum((i - 1) * (n - i) + 1 for i in range(1, n + 1)) == grow(n) == R(n + 1) - R(n) for n in N) and [grow(n) == R(n) for n in range(1, 6)] == [True, True, True, True, False] and 1 + 45 + 210 == 256 == 2**8 and 31 + 26 == 57, says="R(10) = 1 + 45 + 210 = 256")
    a(13, [(4**n - 1) // 3 for n in range(1, 5)] == [1, 5, 21, 85] and all(1 + 4 * (4**k - 1) // 3 == (4 ** (k + 1) - 1) // 3 for k in N) and all(_ltile_ok(s, (x, y)) for s in (2, 4, 8) for x in range(s) for y in range(s)) and _ltile_ok(16, (5, 11)) and 63 // 3 == 21, says="21 for 8 by 8")
    # the paper and the program
    def divide(x, y):
        r, q, trace = x, 0, [(x, 0)]
        while y <= r:
            r, q = r - y, q + 1
            trace.append((r, q))
        return trace

    a("paper", divide(17, 5) == [(17, 0), (12, 1), (7, 2), (2, 3)] and 17 == 2 + 5 * 3 and all(x == r + y * q for x in range(40) for y in range(1, 9) for r, q in divide(x, y)) and all(0 <= divide(x, y)[-1][0] < y and len(divide(x, y)) - 1 <= x for x in range(40) for y in range(1, 9)), says="Quotient 3, remainder 2")
    def pay(n):
        base = {8: (1, 1), 9: (3, 0), 10: (0, 2)}
        if n in base:
            return base[n]
        t, f = pay(n - 3)
        return t + 1, f

    a("program", 2**10 - 1 == 1023 and pay(47) == (14, 1) and all(3 * pay(n)[0] + 5 * pay(n)[1] == n for n in range(8, 200)), says="(14, 1)")


def _run(r, d, start, steps):
    """The terms a_0 to a_steps of 'multiply by r, add d'."""
    terms = [start]
    for _ in range(steps):
        terms.append(r * terms[-1] + d)
    return terms


def _gap(r, d, start, n):
    """Term n by the fixed point and the gap."""
    fixed = d / (1 - r)
    return fixed + r**n * (start - fixed)


def _months(payment, loan=200_000, rate=F(5, 1000)):
    """How many payments clear the loan (the last may be smaller)."""
    balance, n = F(loan), 0
    while balance > 0:
        balance, n = balance * (1 + rate) - payment, n + 1
    return n


def _mixed(r, n, first=100.0, growth=1.05):
    """Term n of B(k+1) = r B(k) + first * growth^k, from B(0) = 0."""
    b = 0.0
    for k in range(n):
        b = r * b + first * growth**k
    return b


def _strassen(m, k):
    """Multiplications and additions of numbers, by the two recurrences."""
    mult, add = m**3, m * m * (m - 1)
    for j in range(k):
        mult, add = 7 * mult, 7 * add + 18 * (m * 2**j) ** 2
    return mult, add


@page(S + "recurrences/")
def _(a):
    N = range(0, 41)
    ln = math.log
    # the loan
    B = _run(F(1005, 1000), F(-1200), F(200_000), 360)
    a("loan", [round(b) for b in B[:4]] == [200000, 199800, 199599, 199397] and all(B[n] == 240_000 - 40_000 * F(1005, 1000) ** n == _gap(F(1005, 1000), F(-1200), F(200_000), n) for n in range(361)) and rounds_to(200_000 / 1200, "167") and 200_000 // 200 == 1000 and close(1.005**2, 1.010025) and close(40_000 * 1.005, 40_200) and rounds_to(40_000 * 1.005**2, "40401") and F(-1200) / F(5, 1000) == -240_000 and rounds_to(ln(6) / ln(1.005), "359.2") and rounds_to(B[359], "295.51") and rounds_to(B[359] * F(1005, 1000), "296.99") and B[359] > 0 > B[360] and close(359 * 1200 + 296.99, 431096.99) and rounds_to(B[120], "167224") and rounds_to(B[240], "107592") and _months(1200) == 360, says="431{,}096.99")
    grow = lambda p: B[0] * F(1005, 1000) - p
    a("payments", [200 * p for p in (990, 1000, 1100, 1200, 1500, 2000)] == [198000, 200000, 220000, 240000, 300000, 400000] and grow(990) > B[0] and grow(1000) == B[0] and [_months(p) for p in (1100, 1200, 1500, 2000)] == [481, 360, 221, 139] and rounds_to(481 / 12, "40") and rounds_to(221 / 12, "18.4") and rounds_to(139 / 12, "11.6") and 200_000 * 0.005 == 1000, says="481 months, 40 years")
    lo, hi = _run(F(95, 100), F(2000), F(10_000), 60), _run(F(95, 100), F(2000), F(70_000), 60)
    a("subscribers", F(2000) / F(5, 100) == 40_000 and [round(x) for x in lo[1:4]] == [11500, 12925, 14279] and hi[1:3] == [68500, 67075] and all(lo[n] == _gap(F(95, 100), F(2000), F(10_000), n) and lo[n] < lo[n + 1] < 40_000 < hi[n + 1] < hi[n] for n in range(60)), says="12,925")
    # the added amount changes
    S_ = [F(0)]
    for n in range(40):
        S_.append(F(105, 100) * S_[n] + 2000 * F(103, 100) ** n)
    mix = lambda r, s, c, a0, n: r**n * a0 + c * (r**n - s**n) / (r - s)
    other = [F(3)]
    for n in range(12):
        other.append(F(1, 2) * other[n] + 5 * F(3) ** n)
    a("saver", all(S_[n] == 100_000 * (F(105, 100) ** n - F(103, 100) ** n) == mix(F(105, 100), F(103, 100), 2000, 0, n) for n in N) and S_[1] == 2000 and S_[2] == 4160 == F(105, 100) * 2000 + 2060 and close(1.05**2, 1.1025) and close(1.03**2, 1.0609) and rounds_to(1.05**30, "4.32194") and rounds_to(1.03**30, "2.42726") and rounds_to(S_[30], "189468") and F(2000) / F(105, 100) / (1 - F(103, 105)) == 100_000 and all(other[n] == mix(F(1, 2), F(3), 5, 3, n) for n in range(13)), says="189{,}468")
    # halving rules
    T, C = {1: 0}, {1: 1}
    for m in range(1, 21):
        T[2**m] = 2 * T[2 ** (m - 1)] + 2**m
        C[2**m] = C[2 ** (m - 1)] + 1
    big = 2**20
    a("halving", all(T[2**m] == m * 2**m and C[2**m] == m + 1 for m in range(21)) and big == 1048576 and T[big] == 20 * big and rounds_to(20 * big / 1e6, "21") and rounds_to(big * (big - 1) / 2 / 1e11, "5.5") and sig(big * (big - 1) / 2 / (20 * big), 2) == 26000, says="26,000 times")
    # two steps back
    fib = [0, 1]
    for n in range(2, 45):
        fib.append(fib[-1] + fib[-2])
    ways = lambda n: 1 if n == 0 else sum(ways(n - s) for s in (1, 2) if n - s >= 0)
    phi, psi, r5 = (1 + 5**0.5) / 2, (1 - 5**0.5) / 2, 5**0.5
    a("fibonacci", fib[:11] == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55] and [ways(n) for n in range(1, 8)] == [1, 2, 3, 5, 8, 13, 21] and all(ways(n) == fib[n + 1] for n in range(1, 16)) and all(round((phi**n - psi**n) / r5) == fib[n] and (n < 1 or round(phi**n / r5) == fib[n]) for n in N) and close(phi * phi, phi + 1) and close(psi * psi, psi + 1) and rounds_to(phi, "1.618") and rounds_to(psi, "-0.618") and rounds_to(phi**10 / r5, "55.0036") and rounds_to(psi**10 / r5, "0.0036") and close(phi - psi, r5) and close(phi + psi, 1), says="55.0036")
    # Example 1
    g = 1.005**240
    P = 0.005 * 200_000 * g / (g - 1)
    a("payment", rounds_to(g, "3.3102") and rounds_to(P, "1432.86") and rounds_to(3.3102 * 1000 / 2.3102, "1432.86") and abs(_gap(1.005, -P, 200_000, 240)) < 1e-4 and rounds_to(240 * 1432.86, "343886") and sig(431_097 - 343_886, 3) == 87200 and close(1432.86 - 1200, 232.86) and close(200 * 1432.86, 286_572) and close(286_572 - 200_000, 86_572) and sig(3.3102 * 86_572, 4) == 286_600 and sig(240 * P, 4) == 343_900 and sig(431_096.99, 4) == 431_100 and P > 1000, says="1{,}432.86")
    # Example 2
    lake = _run(0.8, 6, 0, 20)
    Q = lambda m: 26.78 * 0.8**m
    a("lake", close(6 / 0.2, 30) and [round(x, 2) for x in lake[1:4]] == [6, 10.8, 14.64] and all(close(lake[n], 30 - 30 * 0.8**n) for n in range(21)) and rounds_to(0.8**10, "0.1074") and rounds_to(lake[10], "26.78") and rounds_to(30 * (1 - 0.1074), "26.78") and rounds_to(3 / 26.78, "0.1120") and rounds_to(ln(0.1120) / ln(0.8), "9.81") and rounds_to(Q(9), "3.59") and rounds_to(Q(10), "2.88") and Q(9) > 3 > Q(10) and rounds_to(lake[20], "29.65"), says="29.65")
    # Example 3
    up, down = _run(1.2, -100, 520, 20), _run(1.2, -100, 480, 18)
    a("fish", close(100 / 0.2, 500) and _run(1.2, -100, 500, 20)[-1] == 500 and [round(x, 1) for x in up[1:4]] == [524, 528.8, 534.6] and [round(x, 1) for x in down[1:4]] == [476, 471.2, 465.4] and rounds_to(up[10], "624") and rounds_to(up[20], "1267") and rounds_to(down[10], "376") and rounds_to(ln(25) / ln(1.2), "17.7") and rounds_to(down[17], "56") and down[17] > 0 > down[18] and rounds_to(down[5], "450") and rounds_to(down[14], "243") and close(20 * 1.2, 24) and close(24 * 1.2, 28.8) and close(1.2 * 0.85, 1.02), says="\\frac{\\ln 25}{\\ln 1.2} \\approx 17.7")
    # problems
    a(1, all(_run(2, 1, 3, 12)[n] == 4 * 2**n - 1 and _run(F(1, 2), 4, F(10), 12)[n] == 8 + 2 * F(1, 2) ** n and _run(1, 7, 5, 12)[n] == 5 + 7 * n and _run(-1, 6, 1, 12)[n] == 3 - 2 * (-1) ** n for n in range(13)) and 4 * 1024 - 1 == 4095 and rounds_to(8 + 2 / 1024, "8.002") and _run(2, 1, 3, 3) == [3, 7, 15, 31] and _run(0.5, 4, 10, 3) == [10, 9, 8.5, 8.25] and _run(-1, 6, 1, 10)[10] == 1, says="4095")
    a(2, [F(5) / (1 - F(9, 10)), F(6) / (1 + F(1, 2)), F(-20) / (1 - F(11, 10)), F(10) / 2] == [50, 4, 200, 5] and [float(x) for x in _run(F(9, 10), 5, F(100), 3)[1:]] == [95, 90.5, 86.45] and _run(F(-1, 2), 6, F(100), 5)[1:] == [-44, 28, -8, 10, 1] and [float(x) for x in _run(F(11, 10), -20, F(100), 3)[1:]] == [90, 79, 66.9] and _run(1, -3, 100, 3)[1:] == [97, 94, 91] and _run(-1, 10, 100, 4) == [100, -90, 100, -90, 100] and 4 + 96 * F(-1, 2) == -44 and close(200 - 100 * 1.1**2, 79), says="66.9")
    dish = _run(3, -2, 2, 12)
    a(3, dish[:5] == [2, 4, 10, 28, 82] and all(dish[n] == 3**n + 1 for n in range(13)) and all(3 * (1 + 3**k) - 2 == 1 + 3 ** (k + 1) for k in N) and dish[12] == 531442 and _run(3, -2, 1, 12)[-1] == 1, says="531{,}442")
    seq = [None, F(100)]
    for n in range(1, 12):
        seq.append(F(8, 10) * seq[n] + 10)
    a(4, close(50 + 50 * 0.8, 90) and seq[2] == 90 and all(seq[n] == 50 + 50 * F(8, 10) ** (n - 1) for n in range(1, 12)) and rounds_to(seq[10], "56.71") and rounds_to(50 + 50 * 0.8**10, "55.37") and F(10) / (1 - F(8, 10)) == 50, says="56.71")
    fleet = _run(0.75, 300, 2000, 12)
    a(5, close(300 / 0.25, 1200) and fleet[1:4] == [1800, 1650, 1537.5] and all(close(fleet[n], 1200 + 800 * 0.75**n) for n in range(13)) and rounds_to(ln(0.125) / ln(0.75), "7.23") and fleet[7] - 1200 > 100 >= fleet[8] - 1200 and rounds_to(fleet[8], "1280") and rounds_to(fleet[7], "1307") and close(0.25 * 2000, 500) and close(500 / 0.25, 2000), says="7.23")
    pot, months = 300_000.0, 0
    while pot > 0:
        pot, months = 1.003 * pot - 2000, months + 1
    P25 = 0.003 * 300_000 * 1.003**300 / (1.003**300 - 1)
    a(6, rounds_to(2000 / 0.003, "666667") and rounds_to(2000 / 0.003 - 300_000, "366667") and rounds_to(666_667 / 366_667, "1.8182") and rounds_to(ln(1.8182) / ln(1.003), "199.6") and months == 200 == 16 * 12 + 8 and close(0.003 * 300_000, 900) and rounds_to(1.003**300, "2.4563") and rounds_to(P25, "1518") and rounds_to(0.003 * 300_000 * 2.4563 / 1.4563, "1518") and abs(_gap(1.003, -P25, 300_000, 300)) < 1e-3, says="199.6")
    est, fast = _run(F(7, 8), F(300, 8), F(100), 30), _run(F(1, 2), F(150), F(100), 10)
    a(7, F(300, 8) / (1 - F(7, 8)) == 300 and est[1] == 125 == F(7, 8) * 100 + F(300, 8) and close(7 / 8 * 100, 87.5) and close(300 / 8, 37.5) and rounds_to(est[2], "146.9") and rounds_to(est[3], "166.0") and all(est[n] == 300 - 200 * F(7, 8) ** n for n in range(31)) and rounds_to(ln(0.05) / ln(0.875), "22.4") and 300 - est[22] > 10 >= 300 - est[23] and rounds_to(est[22], "289.4") and rounds_to(est[23], "290.7") and all(fast[n] == 300 - 200 * F(1, 2) ** n for n in range(11)) and rounds_to(ln(0.05) / ln(0.5), "4.32") and 300 - fast[4] > 10 >= 300 - fast[5], says="23 measurements")
    rules = {"a": (1, lambda n: n), "b": (2, lambda n: 1), "c": (4, lambda n: n), "d": (3, lambda n: n)}
    cost = {key: {1: 1} for key in rules}
    for key, (branch, extra) in rules.items():
        for m in range(1, 13):
            cost[key][2**m] = branch * cost[key][2 ** (m - 1)] + extra(2**m)
    a(8, all(cost["a"][2**m] == 2 * 2**m - 1 == cost["b"][2**m] and cost["c"][2**m] == 2 * 4**m - 2**m and cost["d"][2**m] == 3 ** (m + 1) - 2 ** (m + 1) for m in range(13)) and [cost[key][1024] for key in "abcd"] == [2047, 2047, 2096128, 175099] and [[cost[key][n] for n in (2, 4)] for key in "abcd"] == [[3, 7], [3, 7], [6, 28], [5, 19]] and rounds_to(math.log2(3), "1.585") and close(3 * 1024 ** math.log2(3) - 2048, 175099, 1e-6) and 3**11 - 2**11 == 175099 and rounds_to(2096128 / 175099, "12"), says="175{,}099")
    temp = _run(0.5, 11, 10.0, 8)
    a(9, temp[:4] == [10, 16, 19, 20.5] and close(11 / 0.5, 22) and 10 * 0.5 + 11 == 16 and close(0.8 * 10 + 8, 16) and close(0.8 * 16 + 8, 20.8) and close(8 / 0.2, 40) and all(close(temp[n], 22 - 12 * 0.5**n) for n in range(9)) and 22 - temp[6] > 0.1 >= 22 - temp[7] and 2**6 == 64 < 120 < 2**7 == 128 and (19 - 16) / (16 - 10) == 0.5, says="20.5 °C")
    open_ = [F(0)]
    for n in range(30):
        open_.append(F(8, 10) * open_[n] + 100 * F(105, 100) ** n)
    share = lambda c, n: _mixed(1 - c, n) / (100 * 1.05**n)
    a(10, [float(x) for x in open_[1:4]] == [100, 185, 258.25] and all(open_[n] == 400 * (F(105, 100) ** n - F(8, 10) ** n) == mix(F(8, 10), F(105, 100), 100, 0, n) for n in range(31)) and close(400 * (1.157625 - 0.512), 258.25) and close(1.05**3, 1.157625) and rounds_to(open_[20], "1057") and rounds_to(100 * 1.05**20, "265") and rounds_to(open_[20] / (100 * F(105, 100) ** 20), "3.98") and close(1 / (1.05 - 0.8), 4) and close(1 / (1.05 - 0.55), 2) and share(0.45, 200) <= 2 + 1e-9 < share(0.44, 200), says="c \\ge 0.45")
    a(11, close((phi - psi) / r5, 1) and close(phi + 1, phi * phi) and close(psi + 1, psi * psi) and all(close(phi**k + phi ** (k - 1), phi ** (k + 1), 1e-6) for k in range(1, 30)) and fib[30] == 832040 and rounds_to(phi**30, "1860498") and rounds_to(r5, "2.236068") and rounds_to(1_860_498 / 2.236068, "832040.0") and abs(psi**30 / r5) < 1e-6 and ways(20) == fib[21] and fib[10:13] == [55, 89, 144] and close(phi * phi - psi * psi, r5), says="832{,}040")
    x = [F(1)]
    for n in range(3):
        x.append((x[n] + 2 / x[n]) / 2)
    gaps = [abs(float(v) - 2**0.5) for v in x]
    a(12, x[1:] == [F(3, 2), F(17, 12), F(577, 408)] and rounds_to(x[2], "1.416667") and rounds_to(x[3], "1.414216") and F(3, 2) + F(4, 3) == F(17, 6) and F(17, 12) + F(24, 17) == F(577, 204) and all(rounds_to(v, shown) for v, shown in zip(gaps, ("0.4142", "0.0858", "0.00245", "0.0000021"))) and [sig(gaps[i + 1] / gaps[i], 2) for i in range(3)] == [0.21, 0.029, 0.00087] and 577**2 == 332929 and 408**2 == 166464 and rounds_to(332929 / 166464, "2.000006") and rounds_to(0.0858**2 / 2.8, "0.0026") and rounds_to(2 * 2**0.5, "2.8"), says="\\tfrac{577}{408}")
    near = _run(3, 2, 0, 64)
    a(13, all(_run(2, 1, 0, 64)[n] == 2**n - 1 and near[n] == 3**n - 1 for n in range(65)) and near[1:4] == [2, 8, 26] and sig(2**64 - 1, 3) == 1.84e19 and sig(3**64 - 1, 3) == 3.43e30 and sig((3**64 - 1) / (2**64 - 1), 2) == 1.9e11 and [_hanoi_least(n, neighbours=True) for n in (1, 2, 3, 4)] == [2, 8, 26, 80], says="3.43 \\times 10^{30}")
    # the paper and the program
    usual = 1024**3 + 1024**2 * 1023
    a("paper", all(_strassen(m, k) == (m**3 * 7**k, (5 + m) * m * m * 7**k - 6 * (m * 2**k) ** 2) for m in range(1, 9) for k in range(9)) and 2 + 1 + 1 + 1 + 1 + 2 + 2 == 10 and 3 + 1 + 1 + 3 == 8 and 18 - 4 == 14 and all(7 * ((5 + m) * 7**k - 6 * 4**k) + 18 * 4**k == (5 + m) * 7 ** (k + 1) - 6 * 4 ** (k + 1) and 18 * (7**k - 4**k) // 3 == 6 * 7**k - 6 * 4**k for m in range(1, 9) for k in range(9)) and 24 == 42 - 18 and 1024**3 == 1073741824 and 1024**2 * 1023 == 1072693248 and usual == 2146435072 and _strassen(1, 10) == (282475249, 1688560038) and sum(_strassen(1, 10)) == 1971035287 and rounds_to(100 * 1971035287 / usual, "92") and _strassen(16, 6) == (481890304, 626189568) and sum(_strassen(16, 6)) == 1108079872 and rounds_to(100 * 1108079872 / usual, "52") and rounds_to(4.7 * 7**10, "1327633670") and _strassen(1, 1) == (7, 18) and _strassen(1024, 0) == (1024**3, 1024**2 * 1023), says="together 1,108,079,872")
    a("program", [round(b) for b in _run(1.005, -1200, 200_000, 360)[:4]] == [200000, 199800, 199599, 199397] and round(_run(1.005, -1200, 200_000, 360)[240]) == 107592 == round(_gap(1.005, -1200, 200_000, 240)) and rounds_to(ln((30_000 - 40_000) / (10_000 - 40_000)) / ln(0.95), "21.4") and lo[21] < 30_000 <= lo[22] and sum(_strassen(1024, 0)) == 2146435072 and 8 * 9 == 72, says="1 10 1971035287")


def _fit(keys, presses=4):
    """How many codes use every one of the keys and no other key."""
    import itertools

    return sum(1 for c in itertools.product(keys, repeat=presses) if set(c) == set(keys))


def _routes(east, north, closed=None):
    """Shortest routes through a grid, counted corner by corner."""
    ways = {(0, 0): 1}
    for x in range(east + 1):
        for y in range(north + 1):
            if (x, y) == (0, 0):
                continue
            ways[(x, y)] = 0 if (x, y) == closed else ways.get((x - 1, y), 0) + ways.get((x, y - 1), 0)
    return ways[(east, north)]


def _shares(total, bins, least=0):
    """Ways to share `total` like things among `bins` places, each getting at least `least`."""
    if bins == 1:
        return 1 if total >= least else 0
    return sum(_shares(total - first, bins - 1, least) for first in range(least, total + 1))


@page(S + "counting/")
def _(a):
    import itertools as it

    C, fact, ln = math.comb, math.factorial, math.log
    digits = "0123456789"
    codes = list(it.product(digits, repeat=4))
    # the opening and the steps
    a("keypad", len(codes) == 10**4 == 10000 and 10000 * 2 == 20000 and rounds_to(20000 / 3600, "5.6") and _fit("2579") == 24 and _fit("257") == 36 and 3**4 == 81 and 24 * 2 == 48 and 36 * 2 == 72, says="the second door has 36")
    pairs = list(it.product("123", repeat=2))
    a("product", len(pairs) == 9 and sum(1 for p in pairs if p[0] != p[1]) == 6 and 2**8 == 256 and 26**3 == 17576 and 4 * 5 * 2 == 40 and [sum(1 for d in digits if d > f) for f in "019"] == [9, 8, 0] and sum(1 for p in it.product(digits, repeat=2) if p[1] > p[0]) == 45 == C(10, 2), says="26^3 = 17{,}576")
    first7, last7 = {c for c in codes if c[0] == "7"}, {c for c in codes if c[3] == "7"}
    a("sum", len(first7) == 1000 and sum(1 for c in codes if c[0] in "78") == 2000 and len(first7 & last7) == 100 and len(first7 | last7) == 1900 and sum(1 for c in codes if "7" in c) == 3439 == 10**4 - 9**4 and 9**4 == 6561, says="10{,}000 - 6561 = 3439")
    shuffles = 8e9 * 13.8e9 * 365.25 * 86400
    a("orders", len(list(it.permutations("2579"))) == 24 == fact(4) and [fact(n) for n in range(1, 11)] == [1, 2, 6, 24, 120, 720, 5040, 40320, 362880, 3628800] and sig(fact(20), 3) == 2.43e18 and sig(fact(52), 3) == 8.07e67 and sig(shuffles, 2) == 3.5e27 and fact(0) == 1, says="8.07 \\times 10^{67}")
    a("ordered", len(list(it.permutations(range(8), 3))) == 336 == 8 * 7 * 6 == fact(8) // fact(5) and sum(1 for c in codes if len(set(c)) == 4) == 5040 == 10 * 9 * 8 * 7 and all(fact(n) // fact(n - k) == math.prod(range(n - k + 1, n + 1)) for n in range(1, 12) for k in range(n + 1)), says="\\frac{8!}{5!}")
    a("combinations", len(list(it.permutations("ABCDE", 3))) == 60 and len(list(it.combinations("ABCDE", 3))) == 10 and fact(3) == 6 and C(20, 4) == 4845 == 5 * 19 * 3 * 17 and C(9, 7) == C(9, 2) == 36 and all(C(n, 2) * 2 == n * (n - 1) and C(n, 0) == C(n, n) == 1 and C(n, 1) == n for n in range(1, 40)) and C(49, 6) == 13983816 and 49 * 48 * 47 * 46 * 45 * 44 == 10068347520 == 720 * 13983816, says="13{,}983{,}816")
    cones = list(it.product("ABCDE", repeat=3))
    cups = {tuple(sorted(c)) for c in cones}
    made = lambda cup: sum(1 for c in cones if tuple(sorted(c)) == cup)
    a("repeats", len(cones) == 125 and 125 % 6 != 0 and [made(tuple(c)) for c in ("ABC", "AAB", "AAA")] == [6, 3, 1] and len(cups) == 35 == C(7, 3) == 7 * 6 * 5 // 6 and [sum(1 for c in cups if len(set(c)) == d) for d in (3, 2, 1)] == [10, 20, 5] and all(len(list(it.combinations_with_replacement(range(n), k))) == C(n + k - 1, k) for n in range(1, 6) for k in range(5)), says="10 + 20 + 5 = 35")
    orders = lambda word: len(set(it.permutations(word)))
    a("alike", orders("2557") == 12 == 24 // 2 and orders("2257") + orders("2557") + orders("2577") == 36 == _fit("257") and orders("LEVEL") == 30 == fact(5) // 4 and all(orders("1" * k + "0" * (n - k)) == C(n, k) for n in range(1, 8) for k in range(n + 1)), says="3 \\cdot 12 = 36")
    words4 = ["".join(w) for w in it.product("01", repeat=4)]
    a("subsets", all(sum(C(n, k) for k in range(n + 1)) == 2**n for n in range(25)) and [sum(1 for w in words4 if w.count("1") == k) for k in range(5)] == [1, 4, 6, 4, 1] and len(words4) == 16 and _routes(6, 4) == 210 == C(10, 4) == 10 * 9 * 8 * 7 // 24 and "EENENNEENE".count("E") == 6 and "EENENNEENE".count("N") == 4, says="210 \\text{ routes}")
    # Example 1
    share = lambda k: F(C(17, k), C(20, k))
    a("sample", C(20, 4) == 4845 and C(17, 4) == 2380 == 17 * 16 * 15 * 14 // 24 and rounds_to(2380 / 4845, "0.491") and C(17, 3) == 680 and 3 * 680 == 2040 and all(share(k) == F((20 - k) * (19 - k) * (18 - k), 6840) == F(C(20 - k, 3), C(20, 3)) for k in range(18)) and 20 * 19 * 18 == 6840 and [(20 - k) * (19 - k) * (18 - k) for k in (4, 6, 8, 10, 11)] == [3360, 2184, 1320, 720, 504] and all(rounds_to(100 * share(k), s) for k, s in zip((4, 6, 8, 10, 11), ("49.1", "31.9", "19.3", "10.5", "7.4"))) and min(k for k in range(18) if share(k) < F(1, 10)) == 11 and [C(3, j) * C(17, 4 - j) for j in range(4)] == [2380, 2040, 408, 17] and 2380 + 2040 + 408 + 17 == 4845, says="2380 + 2040 + 408 + 17")
    # Example 2: K keynote, A and B by one speaker, I before V
    talks = list(it.permutations("KABIVX"))
    apart = lambda o, x, y: abs(o.index(x) - o.index(y)) != 1
    three = list(it.permutations("ABC"))
    a("talks", len(talks) == 720 and sum(1 for o in talks if o[0] == "K") == 120 and sum(1 for o in talks if not apart(o, "A", "B")) == 240 == fact(5) * 2 and sum(1 for o in talks if apart(o, "A", "B")) == 480 and sum(1 for o in talks if o.index("I") < o.index("V")) == 360 and sorted("".join(o) for o in three if apart(o, "A", "B")) == ["ACB", "BCA"] and sorted("".join(o) for o in three if o.index("A") < o.index("B")) == ["ABC", "ACB", "CAB"] and fact(3) - 2 * 2 == 2, says="720 - 240 = 480")
    # Example 3: people 0 to 4 are the designers
    panels = list(it.combinations(range(12), 4))
    des = lambda p: sum(1 for x in p if x < 5)
    by = [sum(1 for p in panels if des(p) == j) for j in range(5)]
    a("panel", len(panels) == 495 == C(12, 4) and C(11, 3) == 165 and 5 * 165 == 825 and by == [35, 175, 210, 70, 5] and sum(by[1:]) == 460 == 495 - 35 and C(7, 4) == C(7, 3) == 35 and [C(5, j) * C(7, 4 - j) for j in range(1, 5)] == [175, 210, 70, 5] and sum(des(p) for p in panels) == 825 == 175 + 420 + 210 + 20, says="175 + 420 + 210 + 20 = 825")
    # problems
    a(1, fact(7) == 5040 == 7 * 720 and fact(10) // fact(7) == 720 == fact(6) and C(9, 2) == C(9, 7) == 36 and C(30, 3) == 4060 == 5 * 29 * 28 and orders("COFFEE") == 180 == 720 // 4, says="4060")
    a(2, 10**6 == 1000000 and len(list(it.permutations(range(15), 3))) == 2730 == 15 * 14 * 13 and C(15, 3) == 455 and len(list(it.combinations_with_replacement(range(4), 6))) == 84 == C(9, 6) == C(9, 3) and fact(7) == 5040 and C(15, 2) == 105 and 455 * 6 == 2730, says="455 \\cdot 6 = 2730")
    a(3, 4**3 == 64 and 4**2 == 16 < 21 <= 64 and 2**6 == 64 and 26**2 == 676 < 1000 <= 26**3 == 17576 and rounds_to(ln(1000) / ln(26), "2.12"), says="16 < 21 \\le 64")
    four = [n for n in range(1000, 10000) if len(set(str(n))) == 4]
    two = [n for n in range(10, 100) if len(set(str(n))) == 2]
    a(4, len(four) == 4536 == 9 * 9 * 8 * 7 == 5040 - 504 and 9 * 8 * 7 == 504 and len(two) == 81 == 9 * 9 == 90 - 9 and len(range(10, 100)) == 90, says="9 \\cdot 9 \\cdot 8 \\cdot 7 = 4536")
    fits = [_fit(digits[:w]) for w in (1, 2, 3, 4)]
    a(5, fits == [1, 14, 36, 24] and 2**4 - 2 == 14 == 8 + 6 and C(4, 2) == 6 and all(_fit(keys) == fits[len(keys) - 1] for keys in ("38", "257", "2579", "06", "149")) and [C(10, w) * fits[w - 1] for w in (1, 2, 3, 4)] == [10, 630, 4320, 5040] and 10 + 630 + 4320 + 5040 == 10000 and [sum(1 for c in codes if len(set(c)) == w) for w in (1, 2, 3, 4)] == [10, 630, 4320, 5040], says="10 + 630 + 4320 + 5040 = 10{,}000")
    a(6, C(12, 2) == 66 and C(13, 2) == 78 == 66 + 12 and max(n for n in range(2, 100) if C(n, 2) <= 1000) == 45 and C(45, 2) == 990 and 45 * 44 == 1980 and 46 * 45 == 2070 and 12 - 1 == 11, says="990 lines")
    year = 365.25 * 86400
    a(7, fact(10) == 3628800 and rounds_to(fact(10) / 1e6, "3.6") and sig(fact(15), 3) == 1.31e12 and rounds_to(fact(15) / 1e6 / 86400, "15") and sig(fact(20), 3) == 2.43e18 and sig(year, 3) == 3.16e7 and sig(fact(20) / 1e6 / year, 2) == 77000 and 15 * 86400 == 1296000 and sig(15 * 86400 * 1e9, 2) == 1.3e15 and [sig(fact(n), 3) for n in (16, 17, 18)] == [2.09e13, 3.56e14, 6.40e15] and fact(17) <= 15 * 86400 * 1e9 < fact(18) and 16 * 17 == 272 < 1000 < 272 * 18 == 4896, says="77,000 years")
    a(8, 2**12 == 4096 and 4096 * 2 == 8192 and rounds_to(8192 / 60 / 24, "5.7") and C(12, 3) == 220 and 1 + 12 + C(12, 2) + 220 == 299 and C(12, 2) == 66 and 299 * 2 == 598 and rounds_to(598 / 60, "10") and 2**30 == 1073741824 and sig(2**30 * 2 / 60 / 24 / 365.25, 3) == 4080 and 1 + 30 + C(30, 2) == 466 and C(30, 2) == 435 and 466 * 2 == 932 and rounds_to(932 / 60, "15.5") and sig(2**30, 3) == 1.07e9 and sig(365.25 * 24 * 60, 3) == 526000, says="1 + 12 + 66 + 220 = 299")
    people = "ABCDEF"
    named = [(t, tuple(x for x in people if x not in t)) for t in it.combinations(people, 3)]
    unnamed = {frozenset(map(frozenset, s)) for s in named}

    def pairings(group):
        if not group:
            return [[]]
        head, rest = group[0], group[1:]
        return [[(head, x)] + more for x in rest for more in pairings(tuple(y for y in rest if y != x))]

    a(9, len(named) == 20 == C(6, 3) and len(unnamed) == 10 and len(pairings(tuple(people))) == 15 and 15 * fact(3) == 90 == C(6, 2) * C(4, 2) and len(pairings(tuple("ABCD"))) == 3 == C(4, 2) // 2, says="\\tfrac{90}{6} = 15")
    sent = "1011001"
    w7 = ["".join(w) for w in it.product("01", repeat=7)]
    far = lambda w: sum(1 for x, y in zip(w, sent) if x != y)
    dist = [sum(1 for w in w7 if far(w) == k) for k in range(8)]
    a(10, len(w7) == 128 and dist == [1, 7, 21, 35, 35, 21, 7, 1] == [C(7, k) for k in range(8)] and 1 + 7 + 21 == 29 and sum(dist) == 128 and sum(dist[0::2]) == 64, says="1 + 7 + 21 = 29")
    a(11, _shares(10, 4) == 286 == C(13, 3) and _shares(10, 4, 1) == 84 == C(9, 3) and _shares(10, 4, 2) == 10 == C(5, 3) == 4 + C(4, 2) and 4**10 == 1048576 and _shares(2, 2) == 3 == C(3, 1), says="1{,}048{,}576")
    a(12, _routes(3, 2) == 10 == C(5, 2) and _routes(6, 4) == 210 and _routes(6, 4, closed=(3, 2)) == 110 == 210 - 100 and rounds_to(100 / 210, "0.476") and all(_routes(x, y) == C(x + y, x) == C(x + y, y) for x in range(8) for y in range(8)) and _routes(2, 2) == 6 and _routes(2, 2, closed=(1, 1)) == 2 and C(2, 1) ** 2 == 4, says="210 - 100 = 110")
    a(13, all(C(n, k) == C(n - 1, k - 1) + C(n - 1, k) and k * C(n, k) == n * C(n - 1, k - 1) for n in range(1, 40) for k in range(1, n + 1)) and C(7, 3) == 35 == C(6, 2) + C(6, 3) and (C(6, 2), C(6, 3)) == (15, 20) and 3 * 35 == 105 == 7 * 15, says="3 \\cdot 35 = 105")
    # the paper and the program
    pos = fact(64) // (fact(32) * fact(8) ** 2 * 2**6)
    logs = [math.log10(fact(64)), math.log10(fact(32)), math.log10(fact(8)), math.log10(2)]
    a("paper", 30 * 30 == 900 and 3 * 40 == 120 and 120 - 6 == 114 and rounds_to(1e114 / year / 1e106, "3") and 1e114 / year / 1e90 > 1e16 and all(rounds_to(v, s) for v, s in zip(logs, ("89.10", "35.42", "4.61", "0.30"))) and close(89.10 - 35.42 - 2 * 4.61 - 6 * 0.30, 42.66) and rounds_to(math.log10(pos), "42.67") and rounds_to(pos / 1e42, "4.6") and rounds_to(10**0.66, "4.6") and 32 + 8 + 8 + 12 + 4 == 64 and sig(4.8e44 / pos, 1) == 100 and 2**3 == 8 < 13 <= 2**4 == 16 and 64 * 4 == 256 and rounds_to(64 * math.log2(13), "236.8") and 1e9 * 1e-6 == 1000 == 16 * 60 + 40 and sig(13.8e9, 2) == 1.4e10, says="42.66")
    a("program", (len(cones), 60, 10, len(cups)) == (125, 60, 10, 35) == (5**3, fact(5) // fact(2), C(5, 3), C(7, 3)) and ["".join(c) for c in it.product("257", repeat=4) if set(c) == set("257")][:5] == ["2257", "2275", "2527", "2557", "2572"] and sum(C(10, w) * fits[w - 1] for w in (1, 2, 3, 4)) == 10000, says="(125, 60, 10, 35) (125, 60, 10, 35)")


def _mul(p, q):
    """The product of two polynomials, each given as {power: coefficient}."""
    out = {}
    for i, x in p.items():
        for j, y in q.items():
            out[i + j] = out.get(i + j, 0) + x * y
    return {k: v for k, v in out.items() if v != 0}


def _power(p, n):
    """The nth power of a polynomial, by multiplying out n brackets."""
    out = {0: 1}
    for _ in range(n):
        out = _mul(out, p)
    return out


def _newton(m, count):
    """Newton's rule: each coefficient of (1 + x)^m from the one before."""
    out, c = [], F(1)
    for k in range(count):
        out.append(c)
        c = c * (m - k) / (k + 1)
    return out


def _at(p, x):
    return sum(c * x**k for k, c in p.items())


@page(S + "binomial-theorem/")
def _(a):
    import itertools as it

    C, fact, ln = math.comb, math.factorial, math.log
    row = lambda n: [C(n, k) for k in range(n + 1)]
    terms = lambda n, x, count: [C(n, k) * x**k for k in range(count)]
    # the opening and the steps
    a("tank", close(2.2**3, 10.648) and close(8 * 1.1, 8.8) and close(8 * 1.3, 10.4) and rounds_to((10.648 - 10.4) * 1000, "248") and rounds_to(10.648 / 8 * 100 - 100, "33.1") and close(1.1**2, 1.21) and close(1.1**3, 1.331) and close(1.1**4, 1.4641) and rounds_to(1.05**12 * 100 - 100, "79.6"), says="2.2^3 = 10.648")
    words = ["".join(w) for w in it.product("ab", repeat=3)]
    a("cube", len(words) == 8 and [sum(1 for w in words if w.count("b") == k) for k in range(4)] == [1, 3, 3, 1] and close(3 * 4 * 0.2, 2.4) and close(3 * 2 * 0.04, 0.24) and close(0.2**3, 0.008) and close(8 + 2.4 + 0.24 + 0.008, 10.648) and close(0.24 + 0.008, 0.248) and close(1 + 0.3 + 0.03 + 0.001, 1.331), says="8 + 2.4 + 0.24 + 0.008 = 10.648")
    counted = all([sum(1 for w in it.product("ab", repeat=n) if w.count("b") == k) for k in range(n + 1)] == row(n) for n in range(1, 11))
    a("pick", counted and words == ["aaa", "aab", "aba", "abb", "baa", "bab", "bba", "bbb"] and row(4) == [1, 4, 6, 4, 1] and close(1 + 0.4 + 0.06 + 0.004 + 0.0001, 1.4641), says="1 + 0.4 + 0.06 + 0.004 + 0.0001 = 1.4641")
    multiplied = all(_power({1: 1, 0: 1}, n) == {k: C(n, k) for k in range(n + 1)} for n in range(13))
    a("theorem", multiplied and row(5) == [1, 5, 10, 10, 5, 1] and sum(row(5)) == 32 == 2**5 and 5 * 4 // 2 == 10 and close(1 + 0.5 + 0.1 + 0.01 + 0.0005 + 0.00001, 1.61051) and close(1.1**5, 1.61051), says="1 + 5 + 10 + 10 + 5 + 1 = 32 = 2^5")
    rows = [[1]]
    for _i in range(12):
        last = rows[-1]
        rows.append([1] + [last[i] + last[i + 1] for i in range(len(last) - 1)] + [1])
    a("pascal", all(rows[n] == row(n) and sum(rows[n]) == 2**n for n in range(13)) and rows[5][1] + rows[5][2] == 15 == rows[6][2] and rows[5][2] == 10 and [rows[n][2] for n in range(2, 8)] == [1, 3, 6, 10, 15, 21] and C(60, 2) == 1770 == 60 * 59 // 2, says="\\tfrac{60 \\cdot 59}{2} = 1770")
    p4 = _power({1: 2, 0: -3}, 4)
    a("brackets", p4 == {4: 16, 3: -96, 2: 216, 1: -216, 0: 81} and 4 * 8 * (-3) == -96 and _at(p4, 1) == 1 == 16 - 96 + 216 - 216 + 81 and _at(p4, 2) == 1 == 256 - 768 + 864 - 432 + 81 and _power({1: 2, 0: -3}, 5)[3] == 720 == 10 * 8 * 9, says="16x^4 - 96x^3 + 216x^2 - 216x + 81")
    fund = terms(12, 0.05, 13)
    a("fund", row(12)[:5] == [1, 12, 66, 220, 495] and close(fund[1], 0.6) and close(fund[2], 0.165) and close(fund[3], 0.0275) and rounds_to(fund[4], "0.0031") and rounds_to(sum(fund[:5]), "1.7956") and len(fund) - 5 == 8 and sum(fund[5:]) < 0.0003 and rounds_to(1.05**12, "1.79586") and close(sum(fund), 1.05**12), says="1 + 0.6 + 0.165 + 0.0275 + 0.0031")
    table = [(5, 0.01, "0.05", "1.05", "1.0510", "1.05101"), (25, 0.002, "0.05", "1.05", "1.0512", "1.05122"), (10, 0.01, "0.1", "1.1", "1.1045", "1.10462"), (12, 0.05, "0.6", "1.6", "1.765", "1.79586"), (30, 0.05, "1.5", "2.5", "3.5875", "4.32194")]
    for n, x, nx, two, three, true in table:
        line = f"| {n} | {x} | {nx} | {two} | {three} | {true} |"
        a(f"table {n}", close(n * x, float(nx)) and close(1 + n * x, float(two)) and rounds_to(1 + n * x + C(n, 2) * x * x, three) and rounds_to((1 + x) ** n, true), says=line)
    off = [(1 + x) ** n - (1 + n * x) for n, x, *_ in table]
    a("shortcut", rounds_to(off[0], "0.001") and rounds_to(off[1], "0.001") and rounds_to(off[2], "0.005") and rounds_to(off[3], "0.2") and C(10, 2) == 45 and close(1 - 0.1 + 45 * 0.0001, 0.9045) and rounds_to(0.99**10, "0.90438") and all(C(n, 2) * x * x < (n * x) ** 2 / 2 for n, x, *_ in table), says="1 - 0.1 + 45\\,(0.0001) = 0.9045")
    even = lambda n: sum(1 for w in it.product("01", repeat=n) if w.count("1") % 2 == 0)
    a("identities", all(sum(row(n)) == 2**n and sum((-1) ** k * C(n, k) for k in range(n + 1)) == 0 and sum(C(n, k) * 2**k for k in range(n + 1)) == 3**n for n in range(1, 30)) and 1 - 6 + 15 - 20 + 15 - 6 + 1 == 0 and 1 + 4 * 2 + 6 * 4 + 4 * 8 + 16 == 81 == 3**4 and all(even(n) * 2 == 2**n for n in range(1, 11)) and 2**10 == 1024 and C(10, 5) == 252 and rounds_to(252 / 1024 * 100, "24.6"), says="1 - 6 + 15 - 20 + 15 - 6 + 1 = 0")
    run = [1]
    for k in range(10):
        run.append(run[-1] * (10 - k) // (k + 1))
    a("ratio", run == row(10) and run[:7] == [1, 10, 45, 120, 210, 252, 210] and all(F(C(n, k + 1), C(n, k)) == F(n - k, k + 1) for n in range(1, 30) for k in range(n)), says="\\xrightarrow{\\times \\frac{6}{5}}\\; 252")
    bound = lambda nx, k: nx**k / fact(k)
    a("bounds", all(C(n, k) * x**k <= (n * x) ** k / fact(k) + 1e-15 for n in (5, 12, 60) for x in (0.01, 0.05, 0.3) for k in range(n + 1)) and close(bound(0.1, 1), 0.1) and close(bound(0.1, 2), 0.005) and rounds_to(bound(0.1, 3), "0.00017") and [bound(2, 1), bound(2, 2)] == [2, 2] and rounds_to(bound(2, 3), "1.33") and rounds_to(bound(2, 4), "0.67"), says="0.00017")
    # worked examples
    pipe = [C(4, k) * (-0.03) ** k for k in range(5)]
    sums = [sum(pipe[:i]) for i in (2, 3, 4)]
    root = math.sqrt(math.sqrt(0.5))
    a("E1", close(pipe[1], -0.12) and close(pipe[2], 0.0054) and close(pipe[3], -0.000108) and close(pipe[4], 0.00000081) and close(sum(pipe), 0.88529281) and close(0.97**4, 0.88529281) and rounds_to(100 - 88.529281, "11.47") and close(0.12**2 / 2, 0.0072) and rounds_to(0.97**4 - 0.88, "0.0053") and close(sums[0], 0.88) and close(sums[1], 0.8854) and close(sums[2], 0.885292) and sums[0] < 0.97**4 < sums[1] and sums[2] < 0.97**4 and rounds_to(math.sqrt(0.5), "0.70711") and rounds_to(root, "0.8409") and rounds_to(1 - root, "0.1591") and close((1 - 0.5) / 4, 0.125) and rounds_to(0.875**4, "0.586") and close(0.97**2, 0.9409) and rounds_to(0.8409**2, "0.7071") and rounds_to(0.7071**2, "0.5000"), says="0.88529281")
    half = F(1, 2)
    e2 = _power({1: 2, -2: -1}, 6)
    a("E2", e2 == {6 - 3 * k: C(6, k) * 2 ** (6 - k) * (-1) ** k for k in range(7)} and e2[0] == 240 == 15 * 16 and e2[3] == -192 and 2 not in e2 and sorted(e2, reverse=True) == [6, 3, 0, -3, -6, -9, -12] and [e2[6 - 3 * k] for k in range(7)] == [64, -192, 240, -160, 60, -12, 1] and sum(e2.values()) == 1, says="64 - 192 + 240 - 160 + 60 - 12 + 1 = 1")
    tr = terms(60, 0.03, 61)
    a("E3", close(60 * 0.03, 1.8) and close(1.8**2 / 2, 1.62) and C(60, 2) == 1770 and C(60, 3) == 34220 and all(rounds_to(v, s) for v, s in zip(tr[2:7], ("1.593", "0.924", "0.395", "0.133", "0.036"))) and rounds_to(sum(tr[:7]), "5.88") and rounds_to(1 + 1.8 + 1.593 + 0.924 + 0.395 + 0.133 + 0.036, "5.88") and rounds_to(sum(tr), "5.89") and rounds_to(ln(1.03), "0.029559") and rounds_to(60 * ln(1.03), "1.7735") and rounds_to(math.exp(1.7735), "5.89") and rounds_to(ln(3), "1.0986") and rounds_to(ln(3) / ln(1.03), "37.2") and rounds_to(1.03**60 - 2.8, "3.1") and rounds_to(1.03**24, "2.03") and rounds_to(ln(2) / ln(1.03), "23.45") and rounds_to(60 / (ln(2) / ln(1.03)), "2.56") and rounds_to(2**2.56, "5.9") and rounds_to(1.03**60 / 2.8, "2"), says="1 + 1.8 + 1.593 + 0.924 + 0.395 + 0.133 + 0.036")
    # problems
    a(1, _power({1: 1, 0: 2}, 4) == {4: 1, 3: 8, 2: 24, 1: 32, 0: 16} and _power({0: 1, 1: -1}, 5) == {0: 1, 1: -5, 2: 10, 3: -10, 4: 5, 5: -1} and [C(3, k) * 2 ** (3 - k) for k in range(4)] == [8, 12, 6, 1] and _power({1: 1, -1: 1}, 4) == {4: 1, 2: 4, 0: 6, -2: 4, -4: 1} and 3**4 == 81 == 1 + 8 + 24 + 32 + 16 and 3**3 == 27 == 8 + 12 + 6 + 1, says="x^4 + 8x^3 + 24x^2 + 32x + 16")
    a(2, rows[6] == [1, 6, 15, 20, 15, 6, 1] and rows[7] == [1, 7, 21, 35, 35, 21, 7, 1] and rows[8] == [1, 8, 28, 56, 70, 56, 28, 8, 1] and rows[8][3] == 56 and rows[7][4] == 35 and 2**12 == 4096 and rows[12][:4] == [1, 12, 66, 220] and F(66 * 10, 3) == 220 == C(12, 3) == 12 * 11 * 10 // 6 and 2 * (1 + 8 + 28 + 56) + 70 == 256, says="66 \\cdot \\tfrac{10}{3} = 220")
    a(3, _power({1: 1, 0: 2}, 7)[3] == 560 == 35 * 16 and C(7, 4) == 35 and C(8, 6) == C(8, 2) == 28 and _power({1: 1, -1: 1}, 6)[0] == 20 == C(6, 3) and _power({0: 3, 1: -1}, 7)[5] == -189 == 21 * 9 * (-1) and C(7, 5) == 21 and C(7, 3) == 35, says="35 \\cdot 16 = 560")
    p3 = _power({1: 3, 0: -2}, 3)
    a(4, p3 == {3: 27, 2: -54, 1: 36, 0: -8} and 27 - 18 + 12 - 8 == 13 and _at(p3, 1) == 1 == 27 - 54 + 36 - 8 and _at(p3, F(2, 3)) == 0 and 27 * F(8, 27) == 8 and 54 * F(4, 9) == 24 and 36 * F(2, 3) == 24 and 3 * 9 * (-2) == -54 and 3 * 3 * 4 == 36, says="27 - 54 + 36 - 8 = 1")
    a(5, 11**3 == 1331 == 1000 + 300 + 30 + 1 and 11**4 == 14641 == 10000 + 4000 + 600 + 40 + 1 and 11**5 == 161051 == 100000 + 50000 + 10000 + 1000 + 50 + 1 and 101**3 == 1030301 == 1000000 + 30000 + 300 + 1 and 101**4 == 104060401 and 99**3 == 970299 == 1000000 - 30000 + 300 - 1 and 121 * 11 == 1331 == 1210 + 121 and 99**2 == 9801 and 9801 * 99 == 980100 - 9801, says="970{,}299")
    a(6, close(1.0012**2, 1.00240144) and close(0.0012**2, 0.00000144) and close(1.0012**3, 1.003604321728) and close(3 * 0.0012**2, 0.00000432) and close(0.0012**3, 0.000000001728) and rounds_to(0.240144 - 0.24, "0.00014") and rounds_to(0.3604321728 - 0.36, "0.00043") and close(1.2**3, 1.728) and close(1 + 0.6 + 0.12 + 0.008, 1.728) and close(1.00240144 * 0.0012, 0.001202881728), says="1.003604321728")
    card = terms(12, 0.015, 13)
    save = terms(12, 0.0025, 13)
    a(7, close(card[1], 0.18) and close(card[2], 0.01485) and rounds_to(card[3], "0.00074") and rounds_to(sum(card[:4]), "1.19559") and rounds_to(card[4], "0.000025") and rounds_to(1.015**12, "1.19562") and rounds_to(1.015**12 * 100 - 100, "19.56") and close(save[2], 0.0004125) and rounds_to(save[3], "0.0000034") and rounds_to(sum(save[:4]), "1.030416") and rounds_to(1.0025**12 * 100 - 100, "3.04") and close(0.01485 / 0.0004125, 36) and close(1.015**2, 1.030225) and rounds_to(1.015**4, "1.061364") and rounds_to(1.061364**3, "1.19562") and rounds_to(1.015**12 - 1.18, "0.01562") and rounds_to(1.0025**12 - 1.03, "0.000416") and rounds_to(0.01562 / 0.000416, "37.5"), says="\\tfrac{0.01485}{0.0004125} = 36")
    sheets = [sum(1 for w in it.product("01", repeat=10) if w.count("1") == k) for k in range(11)]
    top = [C(20, k) for k in range(16, 21)]
    a(8, sheets == row(10) == [1, 10, 45, 120, 210, 252, 210, 120, 45, 10, 1] and sum(sheets) == 1024 and sheets[4] + sheets[5] + sheets[6] == 672 and rounds_to(672 / 1024 * 100, "65.6") and sum(sheets[8:]) == 56 and rounds_to(56 / 1024 * 100, "5.5") and top == [4845, 1140, 190, 20, 1] and sum(top) == 6196 and 2**20 == 1048576 and rounds_to(6196 / 1048576 * 100, "0.59") and rounds_to(56 / 1024 / (6196 / 1048576), "9") and 2 * (1 + 10 + 45 + 120 + 210) + 252 == 1024, says="4845 + 1140 + 190 + 20 + 1 = 6196")
    a(9, close(50.04**3 - 50**3, 300.240064, 1e-9, 1e-6) and close(3 * 2500 * 0.04, 300) and close(3 * 50 * 0.04**2, 0.24) and close(0.04**3, 0.000064) and 6 * 2500 == 15000 and close(15000 * 0.02, 300) and rounds_to(0.240064 / 300.240064 * 100, "0.08") and close(50 * 50 * 0.02, 50) and close(50 * 0.02 * 0.02, 0.02) and close(0.02**3, 0.000008) and [C(3, k) * 2**k for k in range(4)] == [1, 6, 12, 8] and 1 + 6 + 12 + 8 == 27 and close(50.04**2, 2504.0016) and close(2504.0016 * 50, 125200.08) and close(2504.0016 * 0.04, 100.160064), says="300 + 0.24 + 0.000064 = 300.240064")
    a(10, close(12 * 0.005, 0.06) and close(0.06**2 / 2, 0.0018) and close(1.06 + 66 * 0.000025, 1.06165) and rounds_to(1.005**12, "1.06168") and rounds_to((1 - 1.06 / 1.005**12) * 100, "0.16") and rounds_to(ln(1.05), "0.04879") and close(40 * 0.04879, 1.9516) and rounds_to(math.exp(1.9516), "7.04") and rounds_to(1.05**40, "7.04") and rounds_to(0.25**2 / 2, "0.031") and rounds_to(0.031 / 0.7787 * 100, "4") and C(250, 2) == 31125 and rounds_to(0.75 + 31125 * 0.000001, "0.7811") and rounds_to(0.999**250, "0.7787") and rounds_to((1 - 0.75 / 0.999**250) * 100, "3.7") and rounds_to((0.781125 / 0.999**250 - 1) * 100, "0.3") and close(365 * 0.0001, 0.0365) and rounds_to(1.0001**365, "1.0372") and rounds_to(365 * 0.005, "1.8") and rounds_to(1.005**365, "6.2") and rounds_to(ln(0.999), "-0.0010005") and rounds_to(250 * ln(0.999), "-0.25013") and rounds_to(math.exp(-0.25013), "0.7787") and rounds_to(365 * ln(1.005), "1.8205") and rounds_to(math.exp(1.8205), "6.17"), says="0.75 + 31{,}125 \\cdot 0.000001 = 0.7811")
    trays = lambda n: sum(1 for _w in it.product("ioh", repeat=n))
    a(11, all(trays(n) == 3**n == sum(C(n, k) * 2**k for k in range(n + 1)) for n in range(1, 8)) and all(sum(C(n, k) * 3**k for k in range(n + 1)) == 4**n and sum(C(n, k) * (-2) ** k for k in range(n + 1)) == (-1) ** n and sum(k * C(n, k) for k in range(n + 1)) == n * 2 ** (n - 1) and F(4**n, 2 * n + 1) <= C(2 * n, n) <= 4**n and max(row(2 * n)) == C(2 * n, n) for n in range(1, 40)) and 1 + 9 + 27 + 27 == 64 and 1 - 6 + 12 - 8 == -1 and 0 + 4 + 12 + 12 + 4 == 32 and rounds_to(1024 / 11, "93.1") and C(10, 5) == 252, says="1 - 6 + 12 - 8 = -1")
    rate = lambda f, x, h: (f(x + h) - f(x)) / h
    cube = lambda x: x**3
    a(12, all(rounds_to(rate(cube, 2, h), s) and close(12 + 6 * h + h * h, float(s)) for h, s in ((0.1, "12.61"), (0.01, "12.0601"), (0.001, "12.006001"))) and close(2.1**3, 9.261) and close(5 + 0.1 + 0.001 + 0.000005 + 0.00000001, 5.10100501) and 101**5 == 10510100501 == 104060401 * 101 and close(1.01**5, 1.0510100501) and rounds_to(rate(lambda x: x**5, 1, 0.01), "5.10100501") and row(5)[1:] == [5, 10, 10, 5, 1], says="5 + 0.1 + 0.001 + 0.000005 + 0.00000001 = 5.10100501")
    ten = [C(10, k) / 10**k for k in range(11)]
    a(13, all(2 <= (1 + F(1, n)) ** n < 3 for n in range(1, 120)) and all(F(C(n, k), n**k) <= F(1, fact(k)) <= F(1, 2 ** (k - 1)) for n in range(1, 40) for k in range(1, n + 1)) and [rounds_to(v, s) for v, s in zip(ten[:5], ("1", "1", "0.45", "0.12", "0.021"))] == [True] * 5 and rounds_to(1 / 6, "0.167") and rounds_to(1 / 24, "0.042") and rounds_to(1.1**10, "2.594") and rounds_to(1.001**1000, "2.717") and rounds_to(sum(1 / fact(k) for k in range(6)), "2.717"), says="2.594")
    # the paper and the program
    root = [float(c) * 0.21**k for k, c in enumerate(_newton(half, 6))]
    shown = ("1.105", "1.0994875", "1.1000663", "1.0999903")
    square = _mul({0: 1, 1: half, 2: F(-1, 8)}, {0: 1, 1: half, 2: F(-1, 8)})
    three = [float(c) * 3**k for k, c in enumerate(_newton(half, 6))]
    a("paper", [11**k for k in range(5)] == [1, 11, 121, 1331, 14641] and 11**5 == 161051 and _newton(F(4), 7) == [1, 4, 6, 4, 1, 0, 0] and _newton(F(5), 7) == [1, 5, 10, 10, 5, 1, 0] and _newton(F(6), 8) == [1, 6, 15, 20, 15, 6, 1, 0] and _newton(half, 5) == [1, half, F(-1, 8), F(1, 16), F(-5, 128)] and [(half - k) / (k + 1) for k in range(4)] == [half, F(-1, 4), F(-1, 2), F(-5, 8)] and close(root[1], 0.105) and close(root[2], -0.0055125) and rounds_to(root[3], "0.0005788") and rounds_to(root[4], "-0.0000760") and all(rounds_to(sum(root[:i]), s) for i, s in zip((2, 3, 4, 5), shown)) and square == {0: 1, 1: 1, 3: F(-1, 8), 4: F(1, 64)} and 2 * F(1, 16) == F(1, 8) and [three[0], three[1], three[2], three[3]] == [1, 1.5, -1.125, 1.6875] and rounds_to(three[4], "-3.164") and rounds_to(three[5], "6.645") and close(1.1**2, 1.21) and rounds_to(1.0999903**2, "1.20998") and rounds_to(1.0994875**2, "1.208873") and rounds_to(0.21**3 / 8, "0.0011576") and rounds_to(0.21**4 / 64, "0.0000304") and rounds_to(1.21 - 0.0011576 + 0.0000304, "1.208873"), says="1.105, 1.0994875, 1.1000663 and 1.0999903")
    part = lambda m, x, count: float(sum(c * x**k for k, c in enumerate(_newton(m, count))))
    need = next(c for c in range(1, 61) if abs(part(F(60), F(3, 100), c) / 1.03**60 - 1) <= 0.01)
    a("program", [C(2, 0) * 2**4 * 1, -96, 216, -216, 81] == [16, -96, 216, -216, 81] and _newton(half, 6)[5] == F(7, 256) and [round(part(half, F(21, 100), c), 6) for c in range(2, 7)] == [1.105, 1.099487, 1.100066, 1.09999, 1.100002] and need == 6 and round(part(F(60), F(3, 100), 6), 4) == 5.8446 and round(1.03**60, 4) == 5.8916, says="6 5.8446 5.8916")


def _pdiv(f, d):
    """Quotient and remainder of f by d. Coefficient lists, highest power first."""
    left = [F(x) for x in f]
    quotient = []
    while len(left) >= len(d):
        term = left[0] / d[0]
        quotient.append(term)
        for i, x in enumerate(d):
            left[i] -= term * x
        left.pop(0)
    return quotient, left


def _sch(f, c):
    """The bottom row of the short scheme for a division by x - c."""
    row = [f[0]]
    for x in f[1:]:
        row.append(x + c * row[-1])
    return row


def _pmul(f, g):
    out = [0] * (len(f) + len(g) - 1)
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            out[i + j] += x * y
    return out


def _cands(f):
    """Every fraction that can be a zero of f."""
    div = lambda m: [k for k in range(1, abs(m) + 1) if m % k == 0]
    return {s * F(p, q) for p in div(f[-1]) for q in div(f[0]) for s in (1, -1)}


def _halve(f, lo, hi, steps):
    """Halving: the middles, the values there and the stretch that is kept."""
    lo, hi, out = F(lo), F(hi), []
    for _i in range(steps):
        mid = (lo + hi) / 2
        value = _sch(f, mid)[-1]
        if (value > 0) == (_sch(f, hi)[-1] > 0):
            hi = mid
        else:
            lo = mid
        out.append((mid, value, lo, hi))
    return out


def _bitrem(bits, divisor):
    """Remainder of a division of bit strings with 1 + 1 = 0."""
    left = [int(b) for b in bits]
    d = [int(b) for b in divisor]
    for i in range(len(left) - len(d) + 1):
        if left[i]:
            for j, b in enumerate(d):
                left[i + j] ^= b
    return "".join(str(b) for b in left[-(len(d) - 1) :])


@page(S + "polynomials-in-depth/")
def _(a):
    root = math.sqrt
    val = lambda f, x: _sch(f, x)[-1]
    par = [1, -75, 0, 54000]
    # the opening and the steps
    s1, s2 = (15 + root(3825)) / 2, (15 - root(3825)) / 2
    a("parcel", val(par, 60) == 0 == 216000 - 270000 + 54000 and 60**2 * (300 - 240) == 216000 and _pdiv(par, [1, -60]) == ([1, -15, -900], [0]) and (-60) * (-900) == 54000 and 225 + 3600 == 3825 and rounds_to(s1, "38.42") and rounds_to(s2, "-23.42") and close(300 - 4 * 38.42, 146.32) and rounds_to(38.42**2 * 146.32, "215982") and close(s1**2 * (300 - 4 * s1), 216000), says=("38.42^2 \\cdot 146.32 = 215{,}982", "(s - 60)(s^2 - 15s - 900)"))
    f2, d2 = [2, -3, 0, 1, -5], [1, -2, 3]
    q2, r2 = _pdiv(f2, d2)
    a("remainder", q2 == [2, 1, -4] and r2 == [-10, 7] and _pmul(d2, q2) == [2, -3, 0, 11, -12] and val(f2, 1) == -5 and val(d2, 1) == 2 and val(q2, 1) == -1 and val(r2, 1) == -3 and 2 * (-1) + (-3) == -5 and _pdiv([2, -3, 0, 1, -5], [2, 0, 0])[0] == [1, F(-3, 2), 0], says=("2x^4 - 3x^3 + 0x^2 + 11x - 12", "(x^2 - 2x + 3)(2x^2 + x - 4) + (-10x + 7)"))
    a("scheme", _sch(par, 60) == [1, -15, -900, 0] and -75 + 60 == -15 and 60 * (-15) == -900 and 54000 + 60 * (-900) == 0 and _sch([1, 4, 0, -5], -2) == [1, 2, -4, 3] and _pdiv([1, 4, 0, -5], [1, 2]) == ([1, 2, -4], [3]) and 2 * (-4) + 3 == -5, says="x^2 + 2x - 4")
    a("value", _sch(par, 50) == [1, -25, -1250, -8500] and 125000 - 187500 + 54000 == -8500 and 50 * 50 * 100 == 250000 and (216000 - 250000) / 4 == -8500 and (-1) ** 50 + 1 == 2 and _pdiv([1] + [0] * 49 + [1], [1, 1])[1] == [2], says="125{,}000 - 187{,}500 + 54{,}000 = -8500")
    c5 = [2, -3, -11, 6]
    twelve = {F(1), F(-1), F(2), F(-2), F(3), F(-3), F(6), F(-6), F(1, 2), F(-1, 2), F(3, 2), F(-3, 2)}
    a("candidates", _cands(c5) == twelve and len(twelve) == 12 and [val(c5, x) for x in (1, -1, 2, -2)] == [-6, 12, -12, 0] and _sch(c5, -2) == [2, -7, 3, 0] and _pmul([2, -1], [1, -3]) == [2, -7, 3] and {x for x in twelve if val(c5, x) == 0} == {F(-2), F(1, 2), F(3)}, says="f(-2) = -16 - 12 + 22 + 6 = 0")
    a("zeros", {x for x in twelve if val(c5, x) == 0} == {F(-2), F(1, 2), F(3)} and {x for x in twelve if -1 < x < 1} == {F(1, 2), F(-1, 2)} and _pmul([1, F(-1, 2), F(-1, 2)], [2]) == [2, -1, -1] and [val([1, 0, -2], x) for x in (1, -1, 2, -2)] == [-1, -1, 2, 2], says="(x + 2)(2x - 1)(x - 3)")
    m6 = [1, -2, 2, -2, 1]
    a("method", _cands(m6) == {1, -1} and sum(m6) == 0 and _sch(m6, 1) == [1, -1, 1, -1, 0] and _sch([1, -1, 1, -1], 1) == [1, 0, 1, 0] and _pmul(_pmul([1, -1], [1, -1]), [1, 0, 1]) == m6 and _sch(c5, F(1, 2)) == [2, -2, -12, 0] and _pmul([2, -1], [1, -1, -6]) == c5, says=("(x - 1)^2\\,(x^2 + 1)", "(2x - 1)(x^2 - x - 6)"))
    z = [F(-2), F(1, 2), F(3)]
    pairs = lambda r: r[0] * r[1] + r[0] * r[2] + r[1] * r[2]
    a("vieta", sum(z) == F(3, 2) == F(3, 2) and pairs(z) == F(-11, 2) and z[0] * z[1] * z[2] == -3 and close(60 + s1 + s2, 75) and close(60 * s1 * s2, -54000) and close(s1 + s2, 15) and close(s1 * s2, -900) and 60 * 15 - 900 == 0 and F(3, 2) - (-2) - 3 == F(1, 2) and sum(x * x for x in z) == F(53, 4) == F(9, 4) + 11 and _pmul([1, -1], [1, 1, 1]) == [1, 0, 0, -1] and 1 - 4 == -3, says="\\frac{9}{4} + 11 = \\frac{53}{4}")
    n8 = [1, 0, -2, -5]
    h8 = _halve(n8, 2, 3, 10)
    a("halving", [val(n8, x) for x in (1, -1, 5, -5)] == [-6, -4, 110, -120] and val(n8, 2) == -1 and val(n8, 3) == 16 and [float(m) for m, _v, _l, _h in h8[:5]] == [2.5, 2.25, 2.125, 2.0625, 2.09375] and all(rounds_to(v, t) for (_m, v, _l, _h), t in zip(h8, ["5.625", "1.891", "0.346", "-0.351", "-0.009"])) and (h8[4][2], h8[4][3]) == (F(2.09375), F(2.125)) and rounds_to((h8[4][2] + h8[4][3]) / 2, "2.109") and rounds_to((h8[4][3] - h8[4][2]) / 2, "0.016") and float(h8[9][2]) == 2.09375 and float(h8[9][3]) == 2.0947265625 and F("2.0937") < h8[9][2] and h8[9][3] < F("2.0948") and h8[9][2] < F("2.0945") < h8[9][3] and abs(val(n8, 2.0945515)) < 1e-6 and _sch(n8, 2.5) == [1, 2.5, 4.25, 5.625] and 2**10 == 1024, says=("x = 2.109 \\pm 0.016", "between 2.0937 and 2.0948"))
    # the examples
    e1 = [1000, 1000, 1000, -3641]
    box = {x for x in _cands(e1) if 1 < x < F(12, 10)}
    a("E1", val(e1, 1) == -641 and close(val(e1, 1.2), 727) and 1728 + 1440 + 1200 - 3641 == 727 and 11 * 331 == 3641 and all(331 % k for k in range(2, 19)) and len(_cands(e1)) == 128 and box == {F(11, 10)} and _sch(e1, F(11, 10)) == [1000, 2100, 3310, 0] and 2100**2 - 4 * 1000 * 3310 == -8830000 and 1331 + 1210 + 1100 == 3641 and rounds_to(641 / 6000 * 100, "10.7") and rounds_to(11 / 1.2, "9.2") and rounds_to(331 / 1.2, "276"), says=("1331 + 1210 + 1100 = 3641", "2100^2 - 4 \\cdot 1000 \\cdot 3310 = -8{,}830{,}000"))
    e2 = [1, -3, -3, 11, -6]
    a("E2", sum(e2) == 0 and _sch(e2, 1) == [1, -2, -5, 6, 0] and _sch([1, -2, -5, 6], 1) == [1, -1, -6, 0] and _pmul(_pmul(_pmul([1, -1], [1, -1]), [1, 2]), [1, -3]) == e2 and 1 + 1 - 2 + 3 == 3 and 1 * 1 * (-2) * 3 == -6 and [val(e2, x) for x in (-3, 0, 2, 4)] == [96, -6, -4, 54] and all((val(e2, F(k, 10)) < 0) == (-2 < F(k, 10) < 3 and k != 10) for k in range(-60, 61)), says=("(x - 1)^2\\,(x + 2)(x - 3)", "f(-3) = 96"))
    e3 = [1, -75, 0, 50000]
    h1, h2 = _halve(e3, 35, 36, 5), _halve(e3, 61, 62, 5)
    true3 = sorted(x for x in [35.64296373, 61.98744736, -22.63041109])
    a("E3", 2**4 * 5**5 == 50000 and [k for k in range(1, 75) if 50000 % k == 0] == [1, 2, 4, 5, 8, 10, 16, 20, 25, 40, 50] and 75 * 25**2 == 46875 and val(e3, 40) == -6000 and val(e3, 50) == -12500 and not any(val(e3, x) == 0 for x in _cands(e3)) and val(e3, 25) > 0 and val(e3, 35) == 1000 and val(e3, 36) == -544 and val(e3, 61) == -2094 and val(e3, 62) == 28 and all(rounds_to(v, t) for (_m, v, _l, _h), t in zip(h1, ["220.1", "-164.0", "27.6", "-68.3", "-20.4"])) and [float(m) for m, _v, _l, _h in h1] == [35.5, 35.75, 35.625, 35.6875, 35.65625] and (float(h1[4][2]), float(h1[4][3])) == (35.625, 35.65625) and rounds_to((h1[4][2] + h1[4][3]) / 2, "35.64") and (h1[4][3] - h1[4][2]) / 2 == F(1, 64) and rounds_to(1 / 64, "0.016") and all(rounds_to(v, t) for (_m, v, _l, _h), t in zip(h2, ["-1060.4", "-523.1", "-249.3", "-111.1", "-41.6"])) and [float(m) for m, _v, _l, _h in h2] == [61.5, 61.75, 61.875, 61.9375, 61.96875] and (float(h2[4][2]), float(h2[4][3])) == (61.96875, 62.0) and rounds_to((h2[4][2] + h2[4][3]) / 2, "61.98") and close(75 - 35.64 - 61.98, -22.62) and rounds_to(35.64 * 61.98 * (-22.62), "-49967") and abs(-49967 + 50000) / 50000 < 0.001 and close(300 - 4 * 35.64, 157.44) and close(300 - 4 * 61.98, 52.08) and rounds_to(35.64**2 * 157.44, "199982") and rounds_to(61.98**2 * 52.08, "200066") and all(abs(val(e3, x)) < 1e-3 for x in true3) and abs(true3[1] - 35.64) < 0.02 and abs(true3[2] - 61.98) < 0.02 and abs(199982 - 200000) < 100 and abs(200066 - 200000) < 100, says=("35.64 \\cdot 61.98 \\cdot (-22.62) = -49{,}967", "35.64^2 \\cdot 157.44 = 199{,}982", "61.98^2 \\cdot 52.08 = 200{,}066"))
    # the problems
    a(1, _sch([2, 3, -8, 5], -3) == [2, -3, 1, 2] and 3 * 1 + 2 == 5 and _sch([1, 0, 0, 0, -1], 1) == [1, 1, 1, 1, 0] and 2**4 - 1 == 15 == 8 + 4 + 2 + 1 and _pdiv([6, -1, -5, 4], [2, 1, -1]) == ([3, -2], [0, 2]) and 6 - 1 - 5 + 4 == 4 and _pdiv([1, 0, 2, -7], [1, 0, 1]) == ([1, 0], [1, -7]) and 1 + 2 - 7 == -4 == 2 * 1 + (1 - 7), says=("2x^2 - 3x + 1", "x^3 + x^2 + x + 1", "-4x^2 - 2x + 4"))
    p2 = [1, -4, 0, 2, 1]
    a(2, _sch(p2, 3) == [1, -1, -3, -7, -20] and _sch(p2, -2) == [1, -6, 12, -22, 45] and _sch(p2, 1) == [1, -3, -3, -1, 0] and _sch(p2, -1) == [1, -5, 5, -3, 4] and 81 - 108 + 6 + 1 == -20 and 16 + 32 - 4 + 1 == 45 and [val([1, -3, -3, -1], x) for x in (1, -1)] == [-6, -2], says=("1, −1, −3, −7, −20", "1, −6, 12, −22, 45", "(x - 1)(x^3 - 3x^2 - 3x - 1)"))
    p3b, p3d, p3e = [2, 1, -13, 6], [3, -1, 3, -1], [1, 0, -1, -1]
    a(3, _sch([1, -6, 11, -6], 1) == [1, -5, 6, 0] and _pmul(_pmul([1, -1], [1, -2]), [1, -3]) == [1, -6, 11, -6] and val(p3b, 1) == -4 and _sch(p3b, 2) == [2, 5, -3, 0] and _pmul(_pmul([1, -2], [2, -1]), [1, 3]) == p3b and 2 + F(1, 2) - 3 == F(-1, 2) and _sch([1, 0, -3, 2], 1) == [1, 1, -2, 0] and _pmul(_pmul([1, -1], [1, -1]), [1, 2]) == [1, 0, -3, 2] and val(p3d, 1) == 4 and val(p3d, -1) == -8 and _sch(p3d, F(1, 3)) == [3, 0, 3, 0] and _pmul([3, -1], [1, 0, 1]) == p3d and [val(p3e, x) for x in (1, -1, 2)] == [-1, -1, 5] and val(p3e, 1.5) == 0.875 and rounds_to(val(p3e, 1.25), "-0.297") and abs(1.3247 - 1.375) < 0.125, says=("(3x - 1)(x^2 + 1) = 3x^3 + 3x - x^2 - 1", "f(1.25) = -0.297"))
    a(4, _sch([1, 0, -7, 6], 2) == [1, 2, -3, 0] and 8 - 14 + 6 == 0 and _pmul(_pmul([1, -2], [1, 3]), [1, -1]) == [1, 0, -7, 6] and 2 - 3 + 1 == 0 and 2 * (-3) * 1 == -6 and _sch([1, -7, 6], 2) == [1, -5, -4], says=("1, 2, −3, 0", "(x - 2)(x + 3)(x - 1)"))
    p5, z5 = [2, -5, -4, 3], [F(-1), F(1, 2), F(3)]
    a(5, val(p5, 1) == -4 and _sch(p5, -1) == [2, -7, 3, 0] and all(val(p5, x) == 0 for x in z5) and sum(z5) == F(5, 2) and pairs(z5) == -2 and z5[0] * z5[1] * z5[2] == F(-3, 2) and sum(x * x for x in z5) == F(41, 4) == F(25, 4) + 4 and sum(1 / x for x in z5) == F(4, 3) == F(-2) / F(-3, 2), says=("\\frac{25}{4} + 4 = \\frac{41}{4}", "= \\frac{4}{3}"))
    t6, g6 = [1, 1, -2, -140], [1, 1, -2, -150]
    a(6, _pmul(_pmul([1, 0], [1, 2]), [1, -1]) == [1, 1, -2, 0] and _sch(t6, 5) == [1, 6, 28, 0] and 36 - 112 == -76 and 5 * 7 * 4 == 140 and val(g6, 5) == -10 and val(g6, 6) == 90 and rounds_to(val(g6, 5.1), "-1.539") and rounds_to(val(g6, 5.2), "7.248") and rounds_to(val(g6, 5.15), "2.813") and rounds_to(5.125 * 7.125 * 4.125, "150.6") and rounds_to(5.1 * 7.1 * 4.1, "148.5") and rounds_to(5.15 * 7.15 * 4.15, "152.8") and not any(val(g6, x) == 0 for x in _cands(g6)), says=("5.125 \\cdot 7.125 \\cdot 4.125 = 150.6", "g(5.15) = 2.813"))
    p7 = [1, -9, 24, -16]
    a(7, sum(p7) == 0 and _sch(p7, 1) == [1, -8, 16, 0] and _pmul(_pmul([1, -1], [1, -4]), [1, -4]) == p7 and [val(p7, t) for t in range(7)] == [-16, 0, 4, 2, 0, 4, 20] and 1 + 4 + 4 == 9 and 1 * 4 * 4 == 16 and 5 * 4 == 20, says="s(t) = (t - 1)(t - 4)^2")
    p8 = [5, -2, -2, -2]
    c8 = [F(1), F(-1), F(2), F(-2), F(1, 5), F(-1, 5), F(2, 5), F(-2, 5)]
    debt, interest = [1000.0], []
    for _i in range(3):
        interest.append(debt[-1] * 0.097)
        debt.append(debt[-1] * 1.097 - 400)
    a(8, _pmul([200], p8) == [1000, -400, -400, -400] and _cands(p8) == set(c8) and [float(val(p8, x)) for x in c8] == [-1, -7, 26, -46, -2.44, -1.72, -2.8, -1.84] and rounds_to(val(p8, 1.1), "0.035") and rounds_to(val(p8, 1.09), "-0.081") and rounds_to(val(p8, 1.095), "-0.023") and abs(val(p8, 1.09701)) < 1e-4 and rounds_to(debt[1], "697") and rounds_to(debt[2], "365") and abs(debt[3]) < 1 and [round(x) for x in interest] == [97, 68, 35] and 97 + 68 + 35 == 200 and 1000 + 697 + 365 == 2062 and rounds_to(200 / 2062 * 100, "9.7") and 200 / 3000 < 0.07 and close((9.5 + 10) / 2, 9.75), says=("\\frac{200}{2062} = 9.7\\%", "5x^3 - 2x^2 - 2x - 2 = 0"))
    lists = {"A": (2.5, -1.2, 0.8), "B": (2.5, -1.2, 0.9), "C": (2.4, -1.2, 0.9)}
    three = {k: (round(sum(v), 4), round(pairs(v), 4), round(v[0] * v[1] * v[2], 4)) for k, v in lists.items()}
    a(9, three == {"A": (2.1, -1.96, -2.4), "B": (2.2, -1.83, -2.7), "C": (2.1, -1.8, -2.592)} and (105 / 50, -98 / 50, -120 / 50) == (2.1, -1.96, -2.4) and all(abs(val([50, -105, -98, 120], x)) < 1e-9 for x in lists["A"]) and -12 / (2 * (-3)) == 2 and _pmul(_pmul([1, -2], [1, -2]), [1, 3]) == [1, -1, -8, 12] and 2 + 2 - 3 == 1 and 4 - 6 - 6 == -8, says=("x^3 - x^2 - 8x + 12", "−2.592"))
    q10 = lambda x: x * x - 2 * x + 0.9999
    a(10, close(q10(0.99), 0, abs_=1e-12) and close(q10(1.01), 0, abs_=1e-12) and close(0.01 / 0.0001, 100) and close(9 - 4 * 1.9999, 1.0004) and close(1.0002**2, 1.00040004) and rounds_to((3 + root(1.0004)) / 2, "2.0001") and rounds_to((3 - root(1.0004)) / 2, "0.9999") and close(0.9025 - 1.9 + 0.9999, 0.0024) and close(1.1025 - 2.1 + 0.9999, 0.0024) and close(q10(0.95), 0.0024) and close(q10(1.05), 0.0024) and close(root(0.0001), 0.01) and close(0.99 * 1.01, 0.9999) and rounds_to(2.0001 * 0.9999, "1.9999") and close(1.01 - 0.99, 0.02), says=("1.0002^2 = 1.00040004", "0.99 \\cdot 1.01 = 0.9999"))
    x11 = root(2) + root(3)
    phi = (1 + root(5)) / 2
    a(11, [val([1, 0, 0, -5], x) for x in (1, -1, 5, -5)] == [-4, -6, 120, -130] and close(phi**2, phi + 1) and [val([1, -1, -1], x) for x in (1, -1)] == [-1, 1] and close(x11**2, 5 + 2 * root(6)) and close((x11**2 - 5) ** 2, 24) and abs(val([1, 0, -10, 0, 1], x11)) < 1e-9 and [val([1, 0, -10, 0, 1], x) for x in (1, -1)] == [-8, -8] and rounds_to(x11, "3.1463") and rounds_to(x11**2, "9.899") and rounds_to(x11**4, "97.99") and close(97.99 - 98.99 + 1, 0, abs_=1e-9), says=("x^4 - 10x^2 + 1 = 0", "97.99 - 98.99 + 1 = 0"))
    big = [1] + [0] * 100
    a(12, _pdiv(big, [1, -1])[1] == [1] and _pdiv(big, [1, 1])[1] == [1] and _pdiv(big, [1, 0, -1])[1] == [0, 1] and _pdiv([1] + [0] * 101, [1, 0, -1])[1] == [1, 0] and _pdiv(big, [1, -3, 2])[1] == [2**100 - 1, 2 - 2**100] and _pmul([1, -1], [1, -2]) == [1, -3, 2] and _pdiv([1, 0, 0, 0], [1, -3, 2]) == ([1, 3], [7, -6]) and (2**100 - 1) + (2 - 2**100) == 1 and 2 * (2**100 - 1) + 2 - 2**100 == 2**100, says=("7x - 6", "a = 2^{100} - 1"))
    a(13, _sch([1, 0, 0, 0, -16], 2) == [1, 2, 4, 8, 0] and all(_sch([1] + [0] * (k - 1) + [-(c**k)], c) == [c**i for i in range(k)] + [0] for k in range(1, 9) for c in (2, -3, F(1, 2))) and all(sum(c ** (k - 1) for _i in range(k)) == k * c ** (k - 1) for k in range(1, 9) for c in (2, 5)) and all((val([1] + [0] * (k - 1) + [3**k], -3) == 0) == (k % 2 == 1) for k in range(1, 10)) and _sch([1, 0, 0, 8], -2) == [1, -2, 4, 0] and 81 - 16 == 65 == 27 + 18 + 12 + 8 and 27 + 8 == 35 == 5 * (9 - 6 + 4), says=("1, 2, 4, 8, 0", "x^3 + 8 = (x + 2)(x^2 - 2x + 4)"))
    # the paper and the program
    bits = lambda powers, top: "".join("1" if k in powers else "0" for k in range(top, -1, -1))
    G, P = {0, 2, 5, 9}, "110101"
    shifted = {k + 5 for k in G}
    code = shifted | {0, 1}
    err = {3, 6, 7}
    recv = code ^ err
    low = lambda powers, top: "".join("1" if k in powers else "0" for k in range(top + 1))
    missed = [k for k in range(1, 2**15) if _bitrem(format(k, "015b"), P) == "00000"]
    a("paper", low(G, 9) == "1010010001" and bits(shifted, 14) == "100010010100000" and bits({5, 4, 2, 0}, 5) == P and _bitrem(bits(shifted, 14), P) == "00011" and low(code, 14) == "110001010010001" and len(code) == 6 and _bitrem(bits(code, 14), P) == "00000" and bits(err, 7) == "11001000" and _bitrem(bits(err, 7), P) == "11100" == _bitrem(bits(recv, 14), P) and recv == {0, 1, 3, 5, 6, 10, 14} and len(recv) == 7 and int("110010", 2) ^ int("110101", 2) == int("000111", 2) and all(k.bit_count() % 2 == 0 for k in missed) and 15 - 10 == 5, says=("110001010010001", "100010010100000", "X^4 + X^3 + X^2"))
    a("program", _pdiv(par, [1, -60]) == ([1, -15, -900], [0]) and _bitrem("1000100101" + "00000", P) == "00011" and _bitrem("1000100101" + "00011", P) == "00000" and len(missed) == 1023 == 2**10 - 1 and 2**15 - 1 == 32767 and min(k.bit_count() for k in missed) == 4 and format(min(k for k in missed if k.bit_count() == 4), "015b") == "000000000110101" and rounds_to(32767 / 1023, "32"), says=("1023 of 32767", "000000000110101"))


# ----- lesson 5.10: inequalities as tools -----


def _grid(lo, hi, steps=400):
    """Evenly spaced numbers from lo to hi, both ends included."""
    return [lo + (hi - lo) * k / steps for k in range(steps + 1)]


def _dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


@page(S + "inequalities-as-tools/")
def _(a):
    import itertools
    import random

    rng = random.Random(510)
    root = math.sqrt
    cbrt = lambda x: x ** (1 / 3)
    pairs = [(rng.uniform(-9, 9), rng.uniform(-9, 9), rng.uniform(-9, 9)) for _i in range(2000)]
    eps = 1e-9

    # the opening and Step 3
    a("label", close(230 * 6.5, 1495) and close(232 * 6.6, 1531.2) and close(228 * 6.4, 1459.2) and close(1531.2 - 1495, 36.2) and close(230 * 0.1 + 6.5 * 2 + 2 * 0.1, 36.2) and close(23 + 13 + 0.2, 36.2) and rounds_to(2 / 230 * 100, "0.87") and rounds_to(0.1 / 6.5 * 100, "1.54") and rounds_to(0.87 + 1.54, "2.41") and rounds_to(0.0241 * 1495, "36.0") and 2**10 == 1024 and all(abs((230 + du) * (6.5 + di) - 1495) <= 36.2 + eps for du in _grid(-2, 2, 40) for di in _grid(-0.1, 0.1, 40)), says=("232 \\cdot 6.6 = 1531.2", "23 + 13 + 0.2 = 36.2"))
    f1 = lambda x: (3 * x + 2) / (x * x + 1)
    a("bound", f1(1) == 2.5 and f1(2) == 1.6 and 5 / 5 == 1 and 8 / 2 == 4 and all(1.6 - eps <= f1(x) <= 2.5 + eps for x in _grid(1, 2)) and 6.5 / 2 == 3.25 and 1.5**2 + 1 == 3.25 and 8 / 3.25 < 2.47 and all(f1(x) <= 3.25 for x in _grid(1, 1.5)) and all(f1(x) <= 8 / 3.25 for x in _grid(1.5, 2)), says=("1 \\le f(x) \\le 4", "f(x) \\le 3.25"))
    a("triangle", all(abs(x + y) <= abs(x) + abs(y) + eps and abs(x + y) >= abs(x) - abs(y) - eps and abs(x - y) >= abs(x) - abs(y) - eps for x, y, _z in pairs) and close(1000 * 0.005, 5) and abs(5 + 3) == 8 and abs(5 - 3) == 2 and all(abs(x1 * y1 - x * y) <= abs(x1) * abs(y1 - y) + abs(y) * abs(x1 - x) + eps for (x, y, x1), (y1, _u, _v) in itertools.pairwise(pairs)), says=("1000 \\cdot 0.005 = 5",))
    p3 = lambda x: x**3 - 2 * x - 5
    a("below", all(abs(p3(x)) >= 16 for x in _grid(3, 60) + _grid(-60, -3)) and 7 * 3 - 5 == 16 and close(3 - 0.5, 2.5) and close(1 / 2.5, 0.4) and all(1 / (3 + x) <= 0.4 + eps for x in _grid(-0.5, 0.5)) and close(10.0 - 9.8, 0.2) and close(0.1 + 0.1, 0.2) and close(10.1 - 9.7, 0.4) and close(9.9 - 9.9, 0), says=("= 7\\,\\lvert x \\rvert - 5 \\ge 16", "\\frac{1}{2.5} = 0.4"))
    g6 = lambda x: x * x + 16 / x
    a("means", (9 + 4) / 2 == 6.5 and root(9 * 4) == 6 and 6.5 - 4 == 2.5 and close(root(6.5**2 - 2.5**2), 6) and all(root(x * y) <= (x + y) / 2 + eps for x, y in ((abs(u), abs(v)) for u, v, _w in pairs)) and 20 * 20 / 4 == 100 and 2 * root(100) * 2 == 40 and close(3 * cbrt(64), 12) and g6(2) == 12 and all(g6(x) >= 12 - eps for x in _grid(0.2, 12, 2000)) and close(8 * root(4), 2 * root(4 * 16 / 2 * 2)), says=("\\sqrt{6.5^2 - 2.5^2} = \\sqrt{36} = 6", "3\\sqrt[3]{64} = 12"))
    circle = [(5 * math.cos(t), 5 * math.sin(t)) for t in _grid(0, 2 * math.pi, 3600)]
    a("cs", all((x * u + y * v) ** 2 <= (x * x + y * y) * (u * u + v * v) + 1e-6 for (x, y, u), (v, _p, _q) in itertools.pairwise(pairs)) and (2 + 6) / 2 == 4 and (4 + 36) / 2 == 20 and max(3 * x + 4 * y for x, y in circle) <= 25 + eps and 3 * 3 + 4 * 4 == 25 == 3**2 + 4**2 and all(sum(v) ** 2 <= 3 * sum(t * t for t in v) + 1e-6 for v in pairs), says=("(3^2 + 4^2)(x^2 + y^2) = 25 \\cdot 25",))
    pp, qq, rr = (1, 2), (9, 8), (12, 4)
    a("plane", _dist(pp, qq) == 10 and _dist(qq, rr) == 5 and rounds_to(_dist(pp, rr), "11.2") and _dist(pp, rr) < 15, says=("The direct way from P to R is 11.2",))

    # worked examples
    c1 = lambda fuel, km: 100 * fuel / km
    a("E1", rounds_to(c1(28.6, 412), "6.94") and 6.78 <= c1(28.1, 414) < 6.79 and rounds_to(c1(29.1, 410), "7.10") and c1(28.1, 414) < 7.0 < c1(29.1, 410) and rounds_to(0.5 / 28.6 * 100, "1.75") and rounds_to(2 / 412 * 100, "0.49") and rounds_to(0.0224 * 6.94, "0.16") and rounds_to(c1(114.2, 1650), "6.92") and rounds_to(c1(113.7, 1652), "6.88") and rounds_to(c1(114.7, 1648), "6.96") and c1(114.7, 1648) < 7.0, says=("6.78 \\le c \\le 7.10", "6.88 \\le c \\le 6.96"))
    plate = lambda x: x * x + 128 / x
    a("E2", close(4 * 4 * 2, 32) and close(64 * 64, 4096) and close(3 * cbrt(4096), 48) and plate(4) == 48 and rounds_to(plate(3), "51.7") and rounds_to(plate(6), "57.3") and rounds_to(128 / 3, "42.7") and rounds_to(128 / 6, "21.3") and all(plate(x) >= 48 - eps for x in _grid(0.5, 20, 4000)) and 4 * 2 * 2 == 16, says=("3\\sqrt[3]{4096} = 3 \\cdot 16 = 48",))
    cost = lambda q: 120000 / q + 3 * q
    a("E3", 2400 * 50 == 120000 and 6 / 2 == 3 and close(2 * root(360000), 1200) and cost(200) == 1200 and [cost(q) for q in (250, 300, 400)] == [1230, 1300, 1500] and [120000 / q for q in (200, 250, 300, 400)] == [600, 480, 400, 300] and [3 * q for q in (200, 250, 300, 400)] == [600, 750, 900, 1200] and all(cost(q + 1) > cost(q) for q in range(200, 3000)) and all(cost(q) >= 1200 for q in range(1, 3000)) and 2400 / 300 == 8 and close(1230 / 1200, 1.025) and 1300 - 1200 == 100, says=("2\\sqrt{360{,}000} = 1200", "400 + 900 = 1300"))

    # problems
    f1b = lambda x: (2 * x + 5) / (x * x + 3)
    a(1, close(max(abs(3 * x - 7) for x in _grid(1.9, 2.1)), 1.3) and close(min(abs(3 * x - 7) for x in _grid(1.9, 2.1)), 0.7) and close(3 * 1.9 - 7, -1.3) and close(3 * 2.1 - 7, -0.7) and rounds_to(f1b(0), "1.67") and f1b(1) == 1.75 and rounds_to(f1b(2), "1.29") and all(5 / 7 < f1b(x) < 3 for x in _grid(0, 2)) and rounds_to(5 / 7, "0.71") and max(abs(2 * x - 3 * y + 1) for x in _grid(-2, 2, 40) for y in _grid(-3, 3, 40)) == 14 and 2 * 2 - 3 * (-3) + 1 == 14, says=("0.3 + 1 = 1.3", "4 + 9 + 1 = 14"))
    a(2, all(abs(x - y) <= abs(x) + abs(y) + eps and abs(x - y) >= abs(y) - abs(x) - eps and abs(x + y + z) <= abs(x) + abs(y) + abs(z) + eps for x, y, z in pairs) and not abs(1 + (-1)) >= abs(1) + abs(-1) and not abs(3 * 3) <= 3 + 3 and abs(5 - (-2)) == 7 == 5 + 2 and abs(-2) - abs(5) == -3 and all((abs(x - y) == abs(x) + abs(y)) == (x * y <= 0) for x in range(-4, 5) for y in range(-4, 5)), says=("$$a = b = 3$$ give $$9 \\le 6$$",))
    a(3, 2 * root(9) == 6 and 3 + 9 / 3 == 6 and 2 + 9 / 2 == 6.5 and all(x + 9 / x >= 6 - eps for x in _grid(0.1, 30, 3000)) and (18 / 2) ** 2 == 81 and 2 * (9 + 9) == 36 and 2 * (10 + 8) == 36 and 10 * 8 == 80 and 2 * root(36) == 12 and 2 * root(16) == 8 and all(x * x + 16 / (x * x) >= 8 - eps for x in _grid(-9, -0.1) + _grid(0.1, 9)) and 2**4 == 16, says=("2\\sqrt{9} = 6", "\\left(\\frac{18}{2}\\right)^2 = 81"))
    unit = [(math.cos(t), math.sin(t)) for t in _grid(0, 2 * math.pi, 3600)]
    a(4, 4 + 10 + 18 == 32 and 32**2 == 1024 and 1 + 4 + 9 == 14 and 16 + 25 + 36 == 77 and 14 * 77 == 1078 and 5**2 + 12**2 == 169 == 13**2 and max(5 * x + 12 * y for x, y in unit) <= 13 + eps and min(5 * x + 12 * y for x, y in unit) >= -13 - eps and 5 * F(5, 13) + 12 * F(12, 13) == 13 and F(5, 13) ** 2 + F(12, 13) ** 2 == 1 and 20**2 / 4 == 100 and 4 * 25 == 100 and 2 + 4 + 6 + 8 == 20 and 4 + 16 + 36 + 64 == 120, says=("14 \\cdot 77 = 1078", "\\frac{169}{13} = 13"))
    g5 = lambda x: x + 4 / (x * x)
    a(5, g5(4) == 4.25 and 4 / root(4) == 2 and g5(2) == 3 and g5(1) == 5 and rounds_to(g5(3), "3.44") and all(g5(x) >= 3 - eps for x in _grid(0.1, 30, 3000)) and close(3 * cbrt(1), 3), says=("3\\sqrt[3]{1} = 3", "4.25"))
    a(6, close(250 * 0.05, 12.5) and close(12.5 / 250, 0.05) and close(71.42 - 0.05, 71.37) and close(71.42 + 0.05, 71.47) and close(71.50 - 0.05, 71.45) and close(71.50 + 0.05, 71.55) and max(71.37, 71.45) < min(71.47, 71.55) and close(71.50 - 71.42, 0.08) and close(0.08 - 0.10, -0.02) and close(0.08 + 0.10, 0.18) and close(0.08 - 0.01, 0.07) and close(0.08 + 0.01, 0.09) and round(71.449, 1) == 71.4 and close(71.449 - 71.4, 0.049), says=("250 \\cdot 0.05 = 12.5", "between −0.02 and 0.18"))
    a(7, close(152.3 - 151.8, 0.5) and close(152.5 - 151.6, 0.9) and close(152.1 - 152.0, 0.1) and rounds_to(0.2 / 152 * 100, "0.13") and close(0.4 / 0.5, 0.8) and close(0.04 / 0.5, 0.08) and close(0.4 / 5.0, 0.08), says=("152.5 - 151.6 = 0.9", "\\frac{0.4}{0.5} = 80\\%"))
    r8 = cbrt(500 / math.pi)
    can = lambda r: 2 * math.pi * r * r + 2000 / r
    a(8, rounds_to(500 / math.pi, "159.15") and rounds_to(r8, "5.42") and rounds_to(1000 / (math.pi * r8 * r8), "10.84") and close(1000 / (math.pi * r8 * r8), 2 * r8) and rounds_to(3 * cbrt(2 * math.pi * 1e6), "553.6") and rounds_to(can(r8), "553.6") and rounds_to(1000 / (16 * math.pi), "19.89") and rounds_to(2 * math.pi * 16, "100.5") and rounds_to(can(4), "600.5") and rounds_to(600.5 / 553.6, "1.085") and rounds_to(2 * math.pi * 5.42**2, "184.6") and rounds_to(1000 / 5.42, "184.5") and rounds_to(2 * math.pi * 36, "226.2") and rounds_to(2000 / 6, "333.3") and rounds_to(can(6), "559.5") and all(can(r) >= can(r8) - eps for r in _grid(0.5, 30, 3000)), says=("r = 5.42", "100.5 + 500 = 600.5", "= 553.6"))
    a(9, (4 + 36) / 2 == 20 and 4**2 == 16 and 20 / 16 == 1.25 and (1 + 16 + 49) / 3 == 22 and 22 / 16 == 1.375 and (2 + 6) / 2 == 4 == (1 + 4 + 7) / 3, says=("\\frac{4 + 36}{2} = 20", "\\frac{1 + 16 + 49}{3} = 22"))
    a(10, [d - 12 for d in (40, 26, 20)] == [28, 14, 8] and [d - 12 > 12 for d in (40, 26, 20)] == [True, True, False] and 20 + 12 == 32 and 2 * 12 == 24 and [d >= 24 for d in (40, 20, 26)] == [True, False, True], says=("40 - 12 = 28", "20 + 12 = 32"))
    a(11, rounds_to((158 / 3) ** 3, "146,086") and rounds_to(158 / 3, "52.7") and 78 * 50 * 30 == 117000 and 78 + 50 + 30 == 158 and rounds_to(117000 / (158 / 3) ** 3 * 100, "80") and rounds_to(7 / 3, "2.33") and close(cbrt(8), 2) and all((x + y + z) / 3 >= cbrt(x * y * z) - eps for x, y, z in ((abs(u), abs(v), abs(w)) for u, v, w in pairs)), says=("146{,}086", "78 \\cdot 50 \\cdot 30 = 117{,}000"))
    a(12, close(2 / (1 / 40 + 1 / 60), 48) and F(1, 40) + F(1, 60) == F(5, 120) and 120 / 40 == 3 and 120 / 60 == 2 and 240 / 5 == 48 and (1 + 2 + 4) * (1 + F(1, 2) + F(1, 4)) == F(49, 4) and 1.75 * 7 == 12.25 and 14**2 == 196 and 196 / 14 == 14 and 1 + 4 + 9 == 14 and 1 + 2 * 2 + 3 * 3 == 14 and all(x * x + y * y + ((14 - x - 2 * y) / 3) ** 2 >= 14 - 1e-6 for x, y, _z in pairs) and all(sum(abs(t) + 0.1 for t in v) * sum(1 / (abs(t) + 0.1) for t in v) >= 9 - 1e-6 for v in pairs), says=("= 48 \\ \\text{km/h}", "\\frac{196}{14} = 14"))
    e13 = lambda k: (1 + 1 / k) ** k
    a(13, [round(e13(k), 2) for k in (1, 2, 3, 4)] == [2, 2.25, 2.37, 2.44] and all(e13(k) < e13(k + 1) < 3 for k in range(1, 400)) and all(F(k * (k + 1) + k, k * (k + 1)) == F(k + 2, k + 1) for k in range(1, 30)) and (1.5 + 1.5 + 1) / 3 == 4 / 3 and 1.5 * 1.5 == 2.25 and rounds_to((4 / 3) ** 3, "2.370"), says=("\\left(\\frac{4}{3}\\right)^3 = 2.370",))

    # the paper and the program
    pts = [((rng.uniform(0, 9), rng.uniform(0, 9)), (rng.uniform(0, 9), rng.uniform(0, 9)), (rng.uniform(0, 9), rng.uniform(0, 9))) for _i in range(3000)]
    lemma1 = all(_dist(x, c) >= _dist(x, b) - eps for x, b, c in pts if _dist(b, c) >= 2 * _dist(x, b))
    lemma2 = all(_dist(x, c) >= max(0, _dist(x, b) - _dist(b, c)) - eps for x, b, c in pts)
    rounds, fast = (17, 38, 56), (449500, 1085000, 1597000)
    plain = [100000 * k * r for k, r in zip((3, 20, 100), rounds)]
    a("paper", lemma1 and lemma2 and any(_dist(b, c) >= 2 * _dist(x, b) for x, b, c in pts) and [d >= 2 * 5 for d in (12, 9, 30)] == [True, False, True] and 12 - 5 == 7 and 30 - 5 == 25 and 9 - 5 == 4 and min(4, 5) == 4 and 20 - 3 == 17 and plain == [5100000, 76000000, 560000000] and [5.100e06, 7.600e07, 5.600e08] == plain and all(rounds_to(p / f, s) for p, f, s in zip(plain, fast, ("11.3", "70.0", "351"))) and [4.495e05, 1.085e06, 1.597e06] == list(fast) and 100000 * 56 == 5600000 and rounds_to(1597000 / 5600000, "0.29") and rounds_to(5100000 / 449500, "11.35") and 100000 * 100 == 10_000_000, says=("5,100,000", "560,000,000", "= 0.29", "= 11.35"))
    a("program", 20 * 19 // 2 == 190 and 5000 * 20 == 100000 and 20 * 250 == 5000 and round(100 * (1 - 30403 / 100000)) == 70 and round(100 * (1 - 37351 / 100000)) == 63 and close(abs(3.59 - 5.19), 1.6) and close(abs(3.59) - abs(5.19), -1.6), says=("plain 100000 | fast 30403", "plain 100000 | fast 37351", "saved: 63 %"))


# ----- lesson 5.11: partial fractions -----


def _series(top, bottom, count):
    """First coefficients of top / bottom as a series. Lists start with the constant term."""
    out = []
    for k in range(count):
        c = F(top[k]) if k < len(top) else F(0)
        for j in range(1, min(k, len(bottom) - 1) + 1):
            c -= bottom[j] * out[k - j]
        out.append(c / bottom[0])
    return out


def _same(f, g, values):
    """Two functions agree at every one of the given values (exact fractions)."""
    return all(f(F(x)) == g(F(x)) for x in values)


@page(S + "partial-fractions/")
def _(a):
    import itertools

    g, R = 9.81, 6371.0
    weight = lambda r: g * (R / r) ** 2

    def stairs(steps, h=400.0):
        d = h / steps
        rs = [R + k * d for k in range(steps + 1)]
        up = sum(weight(x) for x in rs[:-1]) * d
        lo = sum(weight(x) for x in rs[1:]) * d
        mid = sum(g * R * R * d / (x * y) for x, y in itertools.pairwise(rs))
        return lo, mid, up

    lo4, mid4, up4 = stairs(4)
    lo400, mid400, up400 = stairs(400)
    exact = g * R * 400 / (R + 400)
    w5 = [weight(R + 100 * k) for k in range(5)]
    a("lift", close(9.81 * 400, 3924) and rounds_to(weight(6771), "8.685") and rounds_to(8.685 * 400, "3474") and [round(x, 3) for x in w5] == [9.81, 9.509, 9.222, 8.948, 8.685] and close(9.810 + 9.509 + 9.222 + 8.948, 37.489) and close(9.509 + 9.222 + 8.948 + 8.685, 36.364) and rounds_to(up4, "3749") and rounds_to(lo4, "3636") and rounds_to(lo400, "3691.6") and rounds_to(up400, "3692.8") and rounds_to(exact, "3692.2") and close(mid4, exact) and close(mid400, exact) and lo4 < exact < up4 and lo400 < exact < up400 and close(g * R * R * (1 / R - 1 / (R + 400)), exact), says=("37.489 \\cdot 100 = 3749", "36.364 \\cdot 100 = 3636", "= 3692.2 \\ \\text{kJ}"))
    f1 = lambda x: (5 * x - 4) / ((x - 2) * (x + 1))
    f2 = lambda x: (4 * x * x - 5 * x - 3) / (x * (x - 1) * (x + 3))
    a("cover", _same(f1, lambda x: 2 / (x - 2) + 3 / (x + 1), (0, 1, 3, 5, -4)) and 2 + 3 == 5 and 2 - 2 * 3 == -4 and F(5 * 2 - 4, 2 + 1) == 2 and F(-5 - 4, -1 - 2) == 3 and _same(f2, lambda x: 1 / x - 1 / (x - 1) + 4 / (x + 3), (2, 3, 5, -1, -2)) and F(-3, -3) == 1 and F(4 - 5 - 3, 4) == -1 and F(36 + 15 - 3, 12) == 4 and 1 - 1 + 4 == 4, says=("A - 2B = -4", "C = \\frac{36 + 15 - 3}{(-3)(-4)} = 4"))
    a("pole", rounds_to(f1(2.1), "20.97") and rounds_to(3 / 3.1, "0.97") and rounds_to(f1(2.01), "201.00") and rounds_to(f1(2.001), "2001.00") and rounds_to(f1(1.99), "-199.00") and rounds_to(3 / 2.99, "1.00") and close(2 / 0.1, 20) and close(2 / -0.01, -200), says=("| 2.01 | 201.00 | 200 | 1.00 |", "| 1.99 | −199.00 | −200 | 1.00 |"))
    f4 = lambda x: (x**3 + 2) / (x * x - 1)
    a("heavy", f4(F(2)) == F(10, 3) and F(3, 2) - F(1, 6) == F(4, 3) and F(10, 3) - F(4, 3) == 2 and f4(F(3)) == F(29, 8) and F(3, 4) - F(1, 8) == F(5, 8) and F(29, 8) - F(5, 8) == 3 and _same(f4, lambda x: x + F(3, 2) / (x - 1) - F(1, 2) / (x + 1), (0, 2, 3, 5, -3)) and _pdiv([1, 0, 0, 2], [1, 0, -1]) == ([1, 0], [1, 2]), says=("\\frac{3}{2} - \\frac{1}{6} = \\frac{4}{3}", "x + \\frac{3/2}{x - 1} - \\frac{1/2}{x + 1}"))
    a("double", _same(lambda x: (x + 3) / (x - 1) ** 2, lambda x: 1 / (x - 1) + 4 / (x - 1) ** 2, (0, 2, 3, -1)) and close(1 / 0.01, 100) and close(1 / 0.01**2, 10000), says=("\\frac{1}{x - 1} + \\frac{4}{(x - 1)^2}",))
    f6 = lambda x: (3 * x * x + 2 * x - 1) / ((x - 1) * (x * x + 1))
    a("quad", _same(f6, lambda x: 2 / (x - 1) + (x + 3) / (x * x + 1), (0, 2, 3, -1, 5)) and f6(F(2)) == 3 and F(3 + 2 - 1, 1 + 1) == 2 and 25 - 24 > 0 and _pmul([1, -2], [1, -3]) == [1, -5, 6], says=("\\frac{2}{x - 1} + \\frac{x + 3}{x^2 + 1}",))
    s3 = lambda m: sum(F(1, (3 * k - 2) * (3 * k + 1)) for k in range(1, m + 1))
    a("sum", all(s3(m) == F(m, 3 * m + 1) for m in range(1, 40)) and F(1, 4) + F(1, 28) + F(1, 70) == F(3, 10) and all(F(1, (3 * k - 2) * (3 * k + 1)) == F(1, 3) * (F(1, 3 * k - 2) - F(1, 3 * k + 1)) for k in range(1, 20)), says=("\\frac{1}{3}\\left(1 - \\frac{1}{3n + 1}\\right) = \\frac{n}{3n + 1}",))
    a("series", _series([1], [1, -3, 2], 6) == [2 ** (k + 1) - 1 for k in range(6)] and _pmul([-2, 1], [-1, 1]) == [2, -3, 1] and F(1) / (1 - F(1, 2)) == 2 and F(1, 1 - 2) == -1 and 4 + 2 + 1 == 7, says=("1,\\ 3,\\ 7,\\ 15,\\ 31,",))
    a("gap", close(9.810 - 8.685, 1.125) and close(1.125 * 100, 112.5) and rounds_to(up4 - lo4, "112.5") and rounds_to(up400 - lo400, "1.125") and close(up4 - lo4, 100 * (weight(R) - weight(R + 400))), says=("9.810 - 8.685 = 1.125",))

    # worked examples
    pyr = lambda m: sum(F(6, k * (k + 1) * (k + 2)) for k in range(1, m + 1))
    a("E1", [F(k * (k + 1) * (k + 2), 6) for k in range(1, 6)] == [1, 4, 10, 20, 35] and all(F(6, k * (k + 1) * (k + 2)) == F(3, k) - F(6, k + 1) + F(3, k + 2) for k in range(1, 30)) and 3 - 6 + 3 == 0 and all(pyr(m) == F(3, 2) - F(3, (m + 1) * (m + 2)) for m in range(1, 60)) and pyr(1) == 1 and pyr(2) == F(5, 4) and pyr(5) == F(10, 7) and rounds_to(pyr(100), "1.4997") and 3 - F(3, 2) - F(3, 6) + F(3, 7) == F(10, 7), says=("\\frac{3}{2} - \\frac{3}{42} = \\frac{10}{7}", "After 100 terms it is 1.4997"))
    f8 = lambda x: (2 * x**3 - 3 * x * x - 2 * x + 4) / (x**3 - 2 * x * x + x)
    a("E2", _pdiv([2, -3, -2, 4], [1, -2, 1, 0]) == ([2], [1, -4, 4]) and _pmul([1, 0], _pmul([1, -1], [1, -1])) == [1, -2, 1, 0] and _same(f8, lambda x: 2 + 4 / x - 3 / (x - 1) + 1 / (x - 1) ** 2, (2, 3, -1, 5, -2)) and f8(F(-1)) == F(-1, 4) and 2 - 4 + 1.5 + 0.25 == -0.25 and 4 - 3 == 1, says=("2 - 4 + 1.5 + 0.25 = -0.25", "f(x) = 2 + \\dfrac{4}{x} - \\dfrac{3}{x - 1} + \\dfrac{1}{(x - 1)^2}"))
    r8 = lambda x: float(f"{x:.7e}")
    one, two = r8(1 / 6371000), r8(1 / 6371010)
    a("E3", one == 1.5696123e-07 and two == 1.5696098e-07 and close(one - two, 2.5e-13, rel=1e-6) and rounds_to(g * 6371000.0**2 / 1e14, "3.98184") and rounds_to(2.5e-13 * 3.98184e14, "99.5") and close(9.81 * 10, 98.1) and rounds_to(6371000 / 6371010, "0.9999984") and rounds_to(98.1 * 6371000 / 6371010, "98.0998") and rounds_to(98.1 * (6371000 / 6371010) ** 2, "98.0997") and close(1 / 25, 0.04), says=("= 98.1 \\cdot 0.9999984 = 98.0998", "that is 99.5 J"))

    # problems
    a(1, _same(lambda x: (7 * x - 1) / ((x - 1) * (x + 2)), lambda x: 2 / (x - 1) + 5 / (x + 2), (0, 2, 3, -1)) and _same(lambda x: 1 / (x * x - 9), lambda x: F(1, 6) / (x - 3) - F(1, 6) / (x + 3), (0, 1, 2, 5)) and _same(lambda x: (x + 5) / (x * x + x), lambda x: 5 / x - 4 / (x + 1), (1, 2, 3, -3)) and _same(lambda x: (x * x + 2) / (x * (x - 1) * (x + 1)), lambda x: -2 / x + F(3, 2) / (x - 1) + F(3, 2) / (x + 1), (2, 3, -2, 5)) and F(-1, -2) == F(1, 2) and -2 + 2.5 == 0.5 and F(-1, 18) * 2 == F(-1, 9) and 2 + 5 == 7, says=("-2 + 2.5 = 0.5", "-\\frac{1}{18} - \\frac{1}{18} = -\\frac{1}{9}"))
    a(2, _same(lambda x: (2 * x + 1) / (x - 3), lambda x: 2 + 7 / (x - 3), (0, 1, 2, 5)) and _same(lambda x: (x * x + 1) / (x * x - 1), lambda x: 1 + 1 / (x - 1) - 1 / (x + 1), (0, 2, 3, 5)) and _same(lambda x: x**3 / (x * x - 4), lambda x: x + 2 / (x - 2) + 2 / (x + 2), (0, 1, 3, 5)) and F(27, 5) == F(54, 10) and 3 + 2 + 0.4 == 5.4, says=("3 + 2 + 0.4 = 5.4", "1 + 1 - \\frac{1}{3} = \\frac{5}{3}"))
    a(3, _same(lambda x: (3 * x - 1) / (x - 2) ** 2, lambda x: 3 / (x - 2) + 5 / (x - 2) ** 2, (0, 1, 3, 5)) and _same(lambda x: 1 / (x * x * (x + 1)), lambda x: -1 / x + 1 / (x * x) + 1 / (x + 1), (1, 2, 3, -2)) and _same(lambda x: (x * x + 3) / (x * (x * x + 1)), lambda x: 3 / x - 2 * x / (x * x + 1), (1, 2, 3, -2)) and 3 + 1 + 2 + 2 == 8 == 3 + 1 + 4 and -F(1, 2) + F(1, 4) + F(1, 3) == F(1, 12), says=("3 + 1 + 2 + 2 = 8", "-\\frac{1}{2} + \\frac{1}{4} + \\frac{1}{3} = \\frac{1}{12}"))
    sa = lambda m: sum(F(1, (2 * k - 1) * (2 * k + 1)) for k in range(1, m + 1))
    sb = lambda m: sum(F(1, k * (k + 3)) for k in range(1, m + 1))
    a(4, all(sa(m) == F(m, 2 * m + 1) for m in range(1, 40)) and all(sb(m) == F(1, 3) * (F(11, 6) - F(1, m + 1) - F(1, m + 2) - F(1, m + 3)) for m in range(1, 40)) and sa(3) == F(3, 7) == F(45, 105) and sb(3) == F(73, 180) and F(1, 3) * F(11, 6) == F(11, 18) and close(float(sb(4000)), 11 / 18, abs_=1e-3), says=("\\frac{45}{105} = \\frac{3}{7}", "\\frac{1}{3} \\cdot \\frac{11}{6} = \\frac{11}{18}"))
    f5 = lambda x: (x * x + 3 * x + 1) / (x * x - 1)
    a(5, f5(F(0)) == -1 and -F(5, 2) + F(1, 2) == -2 and F(1 + 3 + 1, 2) == F(5, 2) and F(1 - 3 + 1, -2) == F(1, 2) and _pdiv([1, 3, 1], [1, 0, -1]) == ([1], [3, 2]) and _same(f5, lambda x: 1 + F(5, 2) / (x - 1) + F(1, 2) / (x + 1), (0, 2, 3, 5)) and f5(F(2)) == F(11, 3) and 1 + F(5, 2) + F(1, 6) == F(11, 3), says=("1 + \\frac{5}{2} + \\frac{1}{6} = \\frac{11}{3}", "-\\frac{5}{2} + \\frac{1}{2} = -2"))
    pair = lambda m: 100 * m / (100 + m)
    a(6, all(close(pair(m), 100 - 100**2 / (m + 100)) for m in (10, 1000, 10000, 1e6)) and rounds_to(100 / 1100 * 100, "9.1") and rounds_to(100 / 10100 * 100, "0.99") and 999 * 100 == 99900 and rounds_to(pair(1000), "90.9") and close(100 / (99900 + 100), 0.001), says=("\\frac{100}{1100} = 9.1\\%", "\\frac{100}{10{,}100} = 0.99\\%", "99{,}900"))
    lift = lambda h: g * R * h / (R + h)
    a(7, 6371 + 35786 == 42157 and rounds_to(lift(35786), "53,054") and rounds_to(lift(35786) / 1000, "53.1") and rounds_to(g * R, "62,500", ) and rounds_to(g * R / 1000, "62.5") and all(close(lift(h), g * R - g * R * R / (h + R)) for h in (1, 400, 1e5)) and rounds_to(R / 99, "64.4") and rounds_to(64.4 / 6435.4, "0.0100") and rounds_to(lift(35786) / (g * R) * 100, "85") and rounds_to(400 / 6771 * 100, "5.9") and rounds_to(3924 * (1 - 0.059), "3692") and lift(1e9) < g * R, says=("= 53{,}054", "\\frac{R}{99} = 64.4", "9.81 \\cdot 6371 = 62{,}500"))
    hn = lambda m: sum(F(1, k) for k in range(1, m + 1))
    cn = [F(0)]
    for m in range(1, 40):
        cn.append(m - 1 + F(2, m) * sum(cn))
    a(8, all(F(2 * (k - 1), k * (k + 1)) == F(4, k + 1) - F(2, k) for k in range(1, 40)) and all(cn[m] == 2 * (m + 1) * hn(m) - 4 * m for m in range(1, 40)) and all(F(cn[m], m + 1) == sum(F(2 * (k - 1), k * (k + 1)) for k in range(1, m + 1)) for m in range(1, 40)) and cn[1:4] == [0, 1, F(8, 3)] and rounds_to(float(hn(1000)), "7.4855") and rounds_to(2 * 1001 * 7.4855 - 4000, "10,986") and 1000 * 999 // 2 == 499500 and rounds_to(10986 / 499500 * 100, "2.2") and F(4, 3) - 1 == F(1, 3), says=("C_n = 2\\,(n + 1)\\,H_n - 4n", "= 10{,}986", "499{,}500"))
    f9 = lambda x: (x * x - 4 * x) / (x * x + x - 2)
    a(9, _same(f9, lambda x: 1 - 1 / (x - 1) - 4 / (x + 2), (0, 2, 3, 4, -1)) and f9(F(0)) == 0 and f9(F(4)) == 0 and _pmul([1, -1], [1, 2]) == [1, 1, -2] and _same(lambda x: (-5 * x + 2) / (x * x + x - 2), lambda x: -1 / (x - 1) - 4 / (x + 2), (0, 2, 3, 4)) and F(2, 5) == F(4, 10) and F(1 - 4, 1 + 2) == -1 and F(4 + 8, -2 - 1) == -4, says=("x^2 - 4x", "\\frac{-5x + 2}{x^2 + x - 2}"))
    g10 = lambda x: (x * x + 4 * x) / (x * x - 4)
    a(10, _same(g10, lambda x: 1 + (4 * x + 4) / (x * x - 4), (0, 1, 3, 5)) and _same(g10, lambda x: 1 + 3 / (x - 2) + 1 / (x + 2), (0, 1, 3, 5)) and g10(F(0)) == 0 and g10(F(-4)) == 0 and g10(F(-1)) == 1 and rounds_to(g10(1e6), "1.000004") and rounds_to(g10(2.001), "3001.2499") and close(3000 + 1 + 0.25, 3001.25) and rounds_to(g10(1.9), "-28.7") and close(3.61 + 7.6, 11.21), says=("g(2.001) = 3001.2499", "= -28.7", "g = 1.000004"))
    t11 = lambda m: sum(F(3 * k + 1, k * (k + 1) * (k + 2)) for k in range(1, m + 1))
    u11 = lambda m: sum(F(k * k + 1, k * (k + 1) * (k + 2)) for k in range(1, m + 1))
    a(11, all(F(3 * k + 1, k * (k + 1) * (k + 2)) == F(1, 2) / k + F(2, k + 1) - F(5, 2) / (k + 2) for k in range(1, 30)) and F(1, 2) + 2 - F(5, 2) == 0 and F(1, 2) + F(5, 2) * F(1, 2) == F(7, 4) and rounds_to(float(t11(2)), "0.958") and rounds_to(float(t11(2000)), "1.7485") and float(u11(4000)) > 7 and all(F(1, (x - 5) * (x + 2)) == F(1, 7) * (F(1, x - 5) - F(1, x + 2)) for x in (0, 1, 3, 9)), says=("= \\frac{7}{4}", "after 2,000 terms the sum is 1.7485"))
    a(12, _series([0, 1], [1, -3, 2], 12) == [2**k - 1 for k in range(12)] and _hanoi_least(4) == 15 and F(1, 2) / (1 - F(1, 2)) == 1 and F(1, 1 - 2) == -1 and _pmul([-1, 1], [-2, 1]) == [2, -3, 1], says=("h_n = 2^n - 1",))
    part = lambda m: sum(1 / k**2 for k in range(1, m + 1))
    a(13, rounds_to(part(5), "1.4636") and rounds_to(1.4636 + 1 / 6, "1.6303") and rounds_to(1.4636 + 1 / 5.5, "1.6454") and 21.5 * 22 == 473 and 22.5 * 23 == 517.5 and 1 / 22.5 - 1 / 23 < 0.001 < 1 / 21.5 - 1 / 22 and rounds_to(math.pi**2 / 6, "1.6449") and all(part(m) + 1 / (m + 1) < math.pi**2 / 6 < part(m) + 1 / (m + 0.5) for m in (1, 2, 5, 10, 22, 100)) and all(F(1, 1) / ((k - F(1, 2)) * (k + F(1, 2))) == 1 / (k - F(1, 2)) - 1 / (k + F(1, 2)) for k in range(1, 20)) and rounds_to(part(2) + 1 / 3, "1.583") and rounds_to(part(2) + 1 / 2.5, "1.650") and rounds_to(part(10) + 1 / 11, "1.6407") and rounds_to(part(10) + 1 / 10.5, "1.6450"), says=("1.4636 + \\frac{1}{6} = 1.6303", "1.4636 + \\frac{1}{5.5} = 1.6454", "it is 517.5"))

    # the paper and the program
    e2 = _series([1, -1], [1, -5, 6], 8)
    e5 = _series([1], [1, -1, -1, 1], 12)
    a("paper", e2 == [2 * 3**k - 2**k for k in range(8)] and e2[:7] == [1, 4, 14, 46, 146, 454, 1394] and _pmul([-2, 1], [-3, 1]) == [6, -5, 1] and (1 - F(1, 2)) / (1 - F(3, 2)) == -1 and (1 - F(1, 3)) / (1 - F(2, 3)) == 2 and 5 * 454 - 6 * 146 == 1394 == 2 * 729 - 64 and e5 == [F(2 * k + 3 + (-1) ** k, 4) for k in range(12)] and e5[:8] == [1, 1, 2, 2, 3, 3, 4, 4] and _pmul(_pmul([-1, 1], [-1, 1]), [1, 1]) == [1, -1, -1, 1] and F(1, 2) + F(1, 4) + F(1, 4) == 1 and 3 + 3 - 2 == 4, says=("c_n = 2 \\cdot 3^n - 2^n", "5 \\cdot 454 - 6 \\cdot 146 = 1394", "\\frac{2n + 3 + (-1)^n}{4}"))
    a("program", rounds_to(lo4 / 1000, "3.6364") and rounds_to(up4 / 1000, "3.7489") and rounds_to(stairs(40)[0] / 1000, "3.6866") and rounds_to(stairs(40)[2] / 1000, "3.6978") and rounds_to(lo400 / 1000, "3.6916") and rounds_to(up400 / 1000, "3.6928") and rounds_to(exact / 1000, "3.6922") and e2[6:8] == [1394, 4246] and F(6, 4) != F(4, 2) + F(4, 2), says=("400 steps: 3.6916 < 3.6922 < 3.6928", "[1, 1] gives 4  4 | agrees at x = 3: False"))


# ----- lesson 5.12: conic sections -----


def _on(A, C, D, E, F0, x, y):
    """The left side of A x^2 + C y^2 + D x + E y + F0 at the point (x, y)."""
    return A * x * x + C * y * y + D * x + E * y + F0


_PTS = [(F(p), F(q)) for p in (-3, -1, 0, 2, 5) for q in (-4, -2, 0, 1, 3)]


@page(S + "conic-sections/")
def _(a):
    rt = math.sqrt
    A0, B0 = (0, 0), (30, 0)
    rows = {(24, 10): ("26.0", "11.7", "31.2", "28.0"), (30, 10): ("31.6", "10.0", "37.9", "24.0"), (45, 5): ("45.3", "15.8", "54.3", "37.9"), (20, 15): ("25.0", "18.0", "30.0", "43.3")}
    table = all(rounds_to(_dist(p, A0), r[0]) and rounds_to(_dist(p, B0), r[1]) and rounds_to(_dist(p, A0) / 50 * 60, r[2]) and rounds_to(_dist(p, B0) / 25 * 60, r[3]) for p, r in rows.items())
    border = [(20, 0), (60, 0), (24, 12), (28, 16), (40, 20), (52, 16), (56, 12)]
    a("boats", table and all(close(_dist(p, A0), 2 * _dist(p, B0)) and _on(1, 1, -80, 0, 1200, *p) == 0 and (p[0] - 40) ** 2 + p[1] ** 2 == 400 for p in border) and all(4 * ((x - 30) ** 2 + y * y) - (x * x + y * y) == 3 * _on(1, 1, -80, 0, 1200, x, y) for x, y in _PTS) and rounds_to(math.pi * 400 / 2, "628") and rounds_to(rt(2000), "44.72") and rounds_to(rt(500), "22.36") and _dist((20, 15), B0) < _dist((20, 15), A0), says=("(x - 40)^2 + y^2 = 400", "| (20, 15) | 25.0 | 18.0 | 30.0 min | 43.3 min | A |"))
    a("circle", all(_on(1, 1, -6, 4, -12, x, y) == (x - 3) ** 2 + (y + 2) ** 2 - 25 for x, y in _PTS) and 9 + 4 + 12 == 25 and 9 + 4 - 13 == 0 and 9 + 4 - 14 == -1 and _on(1, 1, -6, 4, 13, 3, -2) == 0 and all(_on(1, 1, -6, 4, 14, x, y) > 0 for x, y in _PTS), says=("(x - 3)^2 + (y + 2)^2 = 25", "(x - 3)^2 + (y + 2)^2 = -1"))
    on_e = lambda x, y: x * x / 9 + y * y / 4
    a("stretch", on_e(F(9, 5), F(8, 5)) == 1 and on_e(F(12, 5), F(6, 5)) == 1 and F(576, 900) + F(144, 400) == 1 and 4 * F(12, 5) ** 2 + 9 * F(6, 5) ** 2 == 36 and rounds_to(6 * math.pi, "18.85") and F(6, 10) ** 2 + F(8, 10) ** 2 == 1, says=("6\\pi = 18.85",))
    c = rt(5)
    d1, d2 = _dist((2.4, 1.2), (-c, 0)), _dist((2.4, 1.2), (c, 0))
    a("string", rounds_to(c, "2.236") and rounds_to(d1, "4.789") and rounds_to(d2, "1.211") and close(d1 + d2, 6) and rounds_to(c / 3, "0.745") and close(5.76 / 9, 0.64) and close(1.44 / 4, 0.36) and close(2 * _dist((0, 2), (c, 0)), 6), says=("\\sqrt{(2.4 + 2.236)^2 + 1.2^2} = 4.789", "e = \\frac{2.236}{3} = 0.745"))
    par = [(-4, 4, "5"), (2, 1, "2"), (3.2, 2.56, "3.56")]
    a("parabola", F(900, 4 * 9) == 25 and 25 - 9 == 16 and all(close(y, x * x / 4) and rounds_to(_dist((x, y), (0, 1)), s) and rounds_to(y + 1, s) for x, y, s in par) and F(1, 4 * 1) == F(1, 4) and all((x * x + (y - 2) ** 2) - (y + 2) ** 2 == x * x - 8 * y for x, y in _PTS), says=("900 = 4p \\cdot 9", "p = 25 \\text{ cm}"))
    ha, hc = 255.0, 500.0
    hb = rt(hc * hc - ha * ha)
    py = hb * rt(400.0**2 / ha**2 - 1)
    a("hyperbola", close(1.5 * 340, 510) and 500 + 255 == 755 and 500 - 255 == 245 and 755 - 245 == 510 and 500**2 - 255**2 == 184975 and rounds_to(hb, "430.1") and rounds_to(hb / ha, "1.69") and rounds_to(_dist((400, py), (-500, 0)), "1,039") and rounds_to(_dist((400, py), (500, 0)), "529") and all(close(_dist((x, hb * rt(x * x / ha / ha - 1)), (-500, 0)) - _dist((x, hb * rt(x * x / ha / ha - 1)), (500, 0)), 510) for x in (255, 300, 400, 1000, 5000)) and close(ha * ha + hb * hb, hc * hc), says=("b^2 = 500^2 - 255^2 = 184{,}975", "\\pm\\frac{430.1}{255} = \\pm 1.69"))
    ends = [(5, -3), (-1, -3), (2, -1), (2, -5)]
    a("square", 4 * 4 == 16 and 9 * 9 == 81 and -61 + 16 + 81 == 36 and all(_on(4, 9, -16, 54, 61, x, y) == 4 * (x - 2) ** 2 + 9 * (y + 3) ** 2 - 36 for x, y in _PTS) and all(_on(4, 9, -16, 54, 61, *p) == 0 for p in ends) and 100 + 81 - 80 - 162 + 61 == 0 and rounds_to(rt(9 - 4), "2.236") and all(_on(4, 9, -16, 54, 97, x, y) == 4 * (x - 2) ** 2 + 9 * (y + 3) ** 2 for x, y in _PTS) and all(_on(9, -16, 54, 64, 17, x, y) == (3 * (x + 3) - 4 * (y - 2)) * (3 * (x + 3) + 4 * (y - 2)) for x, y in _PTS) and all(_on(9, -16, 54, 64, -127, x, y) == 9 * (x + 3) ** 2 - 16 * (y - 2) ** 2 - 144 for x, y in _PTS), says=("-61 + 16 + 81 = 36", "100 + 81 - 80 - 162 + 61 = 0", "3\\,(x + 3) = \\pm 4\\,(y - 2)"))
    disc = lambda A, B, C: B * B - 4 * A * C
    a("farout", disc(0, 1, 0) == 1 and all((disc(A, 0, C) < 0) == (A * C > 0) for A in (-3, -1, 2, 5) for C in (-4, -2, 1, 7)) and close(rt(F(9, 16)), 0.75) and all(A + B * m + C * m * m == C * m * m + B * m + A for A, B, C, m in ((1, 2, 3, 4), (2, -1, 5, 3))), says=("C m^2 + B m + A = 0",))
    a("why", rounds_to(3 - 0.7454 * 2.4, "1.211") and rounds_to(c / 3, "0.7454") and close(_dist((3, 2.25), (0, 1)), 3.25) and close(2.25 + 1, 3.25) and close(1.5 * (1.5 - 3) + 2.25, 0) and close(1.5 * (4 - 3) + 2.25, 3.75) and close(_dist((4, 3.75), (0, 1)), _dist((4, 3.75), (3, -1))) and 3.75 + 1 < _dist((4, 3.75), (0, 1)) and all(A * (x - h) ** 2 == A * x * x - 2 * A * h * x + A * h * h for A, h, x in ((4, 2, F(7, 3)), (9, -3, F(1, 2)))), says=("3 - 0.7454 \\cdot 2.4 = 1.211",))

    # worked examples
    c1 = rt(4500)
    a("E1", rounds_to(c1, "67.08") and rounds_to(2 * c1, "134.2") and rounds_to(90 - c1, "22.9") and rounds_to(math.pi * 90 * 60, "16,965") and rounds_to(math.pi * 90 * 60 / 1e4, "1.70") and rounds_to(8100 - 68.08**2, "3465.1") and rounds_to(rt(3465.1), "58.9") and rounds_to(2 * rt(8100 - 68.08**2), "117.7") and rounds_to(120 - 2 * rt(8100 - 68.08**2), "2.3") and rounds_to(8100 - 66.08**2, "3733.4") and rounds_to(rt(3733.4), "61.1") and rounds_to(2 * rt(3733.4), "122.2") and rounds_to(rt(8100 - 59.5**2), "67.53") and rounds_to(rt(8100 - 60.5**2), "66.63") and rounds_to(60**2 + 67.08**2, "8099.7") and rounds_to(math.pi / 4, "0.785") and 180 * 120 == 21600 and abs(67.53 - 67.08) < 0.5 and abs(66.63 - 67.08) < 0.5, says=("\\sqrt{4500} = 67.08", "\\sqrt{3465.1} = 58.9", "c = \\sqrt{8100 - 59.5^2} = 67.53"))
    y5 = 2 + rt(27)
    a("E2", _on(9, -16, 54, 64, -127, 1, 2) == 0 and _on(9, -16, 54, 64, -127, -7, 2) == 0 and 9 - 64 + 54 + 128 - 127 == 0 and 127 + 81 - 64 == 144 and 16 + 9 == 25 and rounds_to(y5, "7.196") and close(_on(9, -16, 54, 64, -127, 5, y5), 0, abs_=1e-9) and close(2 + 0.75 * 8, 8) and y5 < 8 and -16 * -4 == 64, says=("9 - 64 + 54 + 128 - 127 = 0", "9\\,(x + 3)^2 - 16\\,(y - 2)^2 = 144"))
    a("E3", close(3.3 * 340, 1122) and 500**2 - 561**2 == -64721 and rounds_to(rt(64721), "254.4") and rounds_to(2 * rt(64721), "509") and 561 + 500 == 1061 and 561 - 500 == 61 and 1061 + 61 == 1122 and 1061 - 61 == 1000 and rounds_to(1000 / 340, "2.94") and rounds_to(3.3 - 1000 / 340, "0.36") and rounds_to(1000 / 3.3, "303") and 331.3 - 0.606 * 40 > 303, says=("250{,}000 - 314{,}721 = -64{,}721", "\\frac{1000}{340} = 2.94"))

    # problems
    a(1, all(_on(3, 3, -12, 0, 5, x, y) == 3 * (x - 2) ** 2 + 3 * y * y - 7 and _on(2, -5, 4, 0, -1, x, y) == 2 * (x + 1) ** 2 - 5 * y * y - 3 and _on(0, 1, -2, 6, 1, x, y) == (y + 3) ** 2 - 2 * (x + 4) and _on(1, 4, 2, -8, 1, x, y) == (x + 1) ** 2 + 4 * (y - 1) ** 2 - 4 and _on(1, 0, -6, 0, 5, x, y) == (x - 1) * (x - 5) and _on(-2, -2, 0, 8, 10, x, y) == -2 * (x * x + (y - 2) ** 2 - 9) for x, y in _PTS) and 1 + 4 + 2 - 8 + 1 == 0 and -50 + 40 + 10 == 0, says=("1 + 4 + 2 - 8 + 1 = 0", "-50 + 40 + 10 = 0"))
    a(2, all(_on(1, 1, 4, -10, 4, x, y) == (x + 2) ** 2 + (y - 5) ** 2 - 25 and _on(2, 2, -4, 12, 20, x, y) == 2 * ((x - 1) ** 2 + (y + 3) ** 2) and _on(1, 1, -2, 2, 5, x, y) == (x - 1) ** 2 + (y + 1) ** 2 + 3 for x, y in _PTS) and 4**2 + 4**2 == 32 and rounds_to(rt(32), "5.66") and 4 + 1 + 8 - 10 + 4 == 7 == 32 - 25 and 9 + 25 + 12 - 50 + 4 == 0, says=("4 + 1 + 8 - 10 + 4 = 7", "9 + 25 + 12 - 50 + 4 = 0"))
    a(3, all(_on(25, 9, 50, -36, -164, x, y) == 25 * (x + 1) ** 2 + 9 * (y - 2) ** 2 - 225 for x, y in _PTS) and all(_on(25, 9, 50, -36, -164, *p) == 0 for p in ((-1, 7), (-1, -3), (2, 2), (-4, 2))) and 164 + 25 + 36 == 225 and 25 - 9 == 16 and close(_dist((2, 2), (-1, 6)), 5) and close(_dist((2, 2), (-1, -2)), 5) and rounds_to(math.pi * 15, "47.1") and 100 + 36 + 100 - 72 - 164 == 0, says=("100 + 36 + 100 - 72 - 164 = 0", "\\pi \\cdot 5 \\cdot 3 = 47.1"))
    a(4, all(_on(0, 1, -8, -6, 1, x, y) == (y - 3) ** 2 - 8 * (x + 1) and _on(1, 0, 4, 6, -8, x, y) == (x + 2) ** 2 + 6 * (y - 2) for x, y in _PTS) and _on(0, 1, -8, -6, 1, 1, 7) == 0 and _dist((1, 7), (1, 3)) == 4 == 1 + 3 and _on(1, 0, 4, 6, -8, 4, -4) == 0 and close(_dist((4, -4), (-2, 0.5)), 7.5) and close(rt(6**2 + 4.5**2), 7.5) and close(3.5 + 4, 7.5) and close(1 / (4 * 0.02), 12.5) and close(0.02 * 50**2, 50) and close(rt(50**2 + 37.5**2), 62.5) and close(50 + 12.5, 62.5), says=("\\sqrt{6^2 + 4.5^2} = 7.5", "\\sqrt{50^2 + 37.5^2} = 62.5"))
    a(5, all(_on(4, -1, -8, -6, -9, x, y) == 4 * (x - 1) ** 2 - (y + 3) ** 2 - 4 for x, y in _PTS) and _on(4, -1, -8, -6, -9, 0, -3) == 0 and _on(4, -1, -8, -6, -9, 2, -3) == 0 and F(19, 4) == F(475, 100) and rounds_to(1 + rt(4.75), "3.18") and rounds_to(1 - rt(4.75), "-1.18") and rounds_to(4 * 3.18**2 - 9 - 8 * 3.18 + 18 - 9, "15.0") and 16 - 9 - 16 + 18 - 9 == 0 and 9 + 4 - 9 == 4, says=("4 \\cdot 3.18^2 - 9 - 8 \\cdot 3.18 + 18 - 9 = 15.0", "16 - 9 - 16 + 18 - 9 = 0"))
    a(6, close(1.2**2, 1.44) and close(16 * 0.3, 4.8) and close(1.44 / 4.8, 0.3) and close(1.44 / (16 * 0.2), 0.45) and close(5.8**2, 33.64) and close(16 * 1.7, 27.2) and rounds_to(33.64 / 27.2, "1.24") and close(_dist((0.6, 0.3), (0, 0.3)), 0.6) and close(0.3 + 0.3, 0.6) and close(0.6**2, 4 * 0.3 * 0.3), says=("\\frac{1.44}{4.8} = 0.3", "\\frac{33.64}{27.2} = 1.24"))
    ea, ee = 149.598, 0.0167
    a(7, rounds_to(ee * ea, "2.498") and rounds_to(ea - 2.498, "147.100") and rounds_to(ea + 2.498, "152.096") and rounds_to(rt(1 - ee * ee), "0.99986") and rounds_to(ea * 0.99986, "149.577") and rounds_to(ea - 149.577, "0.021") and rounds_to(15 * 0.00014, "0.002") and rounds_to(15 * ee, "0.25") and close(1 - 0.967, 0.033) and rounds_to(17.83 * 0.033, "0.59") and rounds_to(17.83 * 1.967, "35.07") and rounds_to(rt(1 - 0.967**2), "0.2548") and rounds_to(17.83 * 0.2548, "4.54") and close(147.100 + 152.096, 2 * ea) and close(0.59 + 35.07, 2 * 17.83) and 3.5 < 17.83 / 4.54 < 4 and abs(147.100 - 147.095) < 0.01 and abs(152.096 - 152.100) < 0.01, says=("0.0167 \\cdot 149.598 = 2.498", "17.83 \\cdot 0.2548 = 4.54", "147.100 + 152.096 = 299.196"))
    a(8, 138**2 == 19044 and close(77.5**2, 6006.25) and close(19044 - 6006.25, 13037.75) and rounds_to(rt(13037.75), "114.2") and rounds_to(2 * rt(13037.75), "228.4") and close(0.276 / 1500, 0.000184) and rounds_to(0.2284 / 1500, "0.000152") and rounds_to((0.276 - 0.2284) / 1500 * 1e6, "32") and abs(rt(13037.75) - 114) < 0.5, says=("\\sqrt{13{,}037.75} = 114.2", "\\frac{0.276}{1500} = 0.000184"))
    arch = lambda x: 4 * rt(1 - x * x / 25)
    a(9, rounds_to(rt(1 - 1.69 / 25), "0.9656") and rounds_to(arch(1.3), "3.86") and rounds_to(arch(1.3) - 3.4, "0.46") and close(arch(3.0), 3.2) and close(0.4 + 2.6, 3.0) and close(3.4**2 / 16, 0.7225) and rounds_to(5 * rt(0.2775), "2.63") and rounds_to(5 * rt(0.2775) - 2.6, "0.03") and close(9 / 25 + 10.24 / 16, 1), says=("4 \\cdot 0.9656 = 3.86", "5\\,\\sqrt{0.2775} = 2.63"))
    dA, dB = _dist((30, 40), (-20, 0)), _dist((30, 40), (20, 0))
    a(10, close((16 - 10) / 0.5, 12) and 400 - 36 == 364 and rounds_to(rt(364), "19.08") and rounds_to(rt(364) / 6, "3.18") and rounds_to(dA, "64.03") and rounds_to(dB, "41.23") and rounds_to(10 + 0.5 * dA, "42.02") and rounds_to(16 + 0.5 * dB, "36.62") and rounds_to(0.5 * dA, "32.02") and rounds_to(0.5 * dB, "20.62") and rounds_to(10 + 0.5 * dA - 16 - 0.5 * dB, "5.40") and close((32 - 10) / 0.5, 44) and (32 - 10) / 0.5 > 2 * 20 and 10 + 0.5 * 40 == 30 and 10 + 0.5 * 40 < 32 and 10 + 13 == 16 + 7 == 23 and rounds_to(900 / 36 - 1600 / 364, "20.6") and rounds_to(1600 / 364, "4.4") and dA - dB > 12, says=("d_A - d_B = 12", "10 + 32.02 = 42.02", "\\frac{32 - 10}{0.5} = 44"))
    a(11, all(_on(2, 5, -16, 10, f0, x, y) == 2 * (x - 4) ** 2 + 5 * (y + 1) ** 2 - (37 - f0) for x, y in _PTS for f0 in (0, 19, 37, 50)) and rounds_to(rt(5 / 2), "1.58") and 2 * 9 + 5 * 0 == 18 == 37 - 19 and close(18 / 2, 9) and close(18 / 5, 3.6) and rounds_to(rt(3.6), "1.90") and rounds_to(3 / 1.90, "1.58") and 2 + 5 - 16 - 10 + 19 == 0 and _on(2, 5, -16, 10, 19, 1, -1) == 0, says=("2 + 5 - 16 - 10 + 19 = 0", "\\sqrt{3.6} = 1.90"))
    apo = lambda k, d: (k * k * d / (k * k - 1), k * d / (k * k - 1))
    ok12 = all(close(_dist((apo(k, d)[0] + s * apo(k, d)[1], 0), (0, 0)), k * _dist((apo(k, d)[0] + s * apo(k, d)[1], 0), (d, 0))) and close(_dist((apo(k, d)[0], apo(k, d)[1]), (0, 0)), k * _dist((apo(k, d)[0], apo(k, d)[1]), (d, 0))) for k, d in ((2, 30), (1.25, 30), (3, 7), (1.1, 12)) for s in (-1, 1))
    k2 = F(5, 4)
    a(12, ok12 and apo(2, 30) == (40, 20) and k2**4 * 900 / (k2**2 - 1) ** 2 - k2**2 * 900 / (k2**2 - 1) == k2**2 * 900 / (k2**2 - 1) ** 2 and close(1.25**2, 1.5625) and rounds_to(1.5625 * 30 / 0.5625, "83.3") and rounds_to(1.25 * 30 / 0.5625, "66.7") and rounds_to(apo(1.25, 30)[0] - apo(1.25, 30)[1], "16.7") and close(apo(1.25, 30)[0] + apo(1.25, 30)[1], 150) and rounds_to(30 - 16.67, "13.33") and rounds_to(16.67 / 13.33, "1.25") and close(150 / 120, 1.25), says=("\\frac{1.25 \\cdot 30}{0.5625} = 66.7", "\\frac{16.67}{13.33} = 1.25"))
    q3 = rt(3)
    a(13, all((x + y) ** 2 + (x - y) ** 2 == 2 * x * x + 2 * y * y and (x + y) ** 2 - (x - y) ** 2 == 4 * x * y and 4 * (x * x + x * y + y * y) == 3 * (x + y) ** 2 + (x - y) ** 2 and x * x - 2 * x * y + y * y - x - y == (x - y) ** 2 - (x + y) for x, y in _PTS) and 1 + 1 + 1 == 3 and close(q3 * q3 - q3 * q3 + q3 * q3, 3) and rounds_to(rt(12), "3.46") and rounds_to(q3, "1.73") and rounds_to(rt(2), "1.41") and rounds_to(rt(6), "2.45") and rounds_to(rt(1.73**2 + 1.73**2), "2.45") and disc(0, 1, 0) == 1 and disc(1, 1, 1) == -3 and disc(1, -2, 1) == 0 and (-2) ** 2 - 4 * 1 * 1 == 0, says=("3u^2 + v^2 = 12", "\\sqrt{6} = 2.45", "(-2)^2 - 4 \\cdot 1 \\cdot 1 = 0"))

    # the paper and the program
    fp = lambda x, y: _on(4, 9, -16, 54, 61, x, y)
    a("paper", disc(4, 0, 9) == -144 and 4 * F(1, 3) * F(3, 4) - 0 == 1 and [F(v, 12) for v in (4, 0, 9, -16, 54, 61)] == [F(1, 3), 0, F(3, 4), F(-4, 3), F(9, 2), F(61, 12)] and fp(2, -3) == -36 == 16 + 81 - 32 - 162 + 61 and fp(5, -3) == 0 and fp(6, -3) == 28 == 144 + 81 - 96 - 162 + 61 and rounds_to(28 / 12, "2.33") and -36 / 12 == -3 and 3 - 2 == 1 and disc(3, 0, -2) == 24 and rounds_to(rt(1.5), "1.22") and all(disc(p * p, 2 * p * q, q * q + r * r) == -4 * p * p * r * r for p, q, r in ((1, 2, 3), (2, -1, 5), (0, 4, 1), (3, 3, 0))) and all(disc(k * 4, 0, k * 9) == k * k * -144 for k in (2, -3, F(1, 12))), says=("F = 144 + 81 - 96 - 162 + 61 = 28", "4p^2q^2 - 4p^2\\,(q^2 + r^2) = -4p^2r^2", "\\frac{28}{12} = 2.33"))
    a("program", all(_on(4, -9, 16, 18, 43, x, y) == 4 * (x + 2) ** 2 - 9 * (y - 1) ** 2 + 36 for x, y in _PTS) and _on(4, -9, 16, 18, 43, -2, 3) == 0 and _on(4, -9, 16, 18, 43, -2, -1) == 0 and _on(0, 1, -8, -6, 1, -1, 3) == 0 and _on(1, 0, -6, 0, 5, 1, 7) == 0 and _on(1, 0, -6, 0, 5, 5, -2) == 0 and close(rt(F(9, 16)), 0.75) and disc(3, 0, -2) == 24 and disc(4, 0, 9) == -144, says=("   Example 2: hyperbola, centre (-3, 2), left and right, a = 4, b = 3", "   3x^2 - 2y^2 = 0: 24: two directions to far away, hyperbola family", " up and down: hyperbola, centre (-2, 1), up and down, a = 2, b = 3"))


# ----- Stage 5 mixed practice -----


def _conv(p, q):
    """Product of two polynomials given as lists of coefficients, lowest power first."""
    out = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return out


def _val(p, x):
    """Value of a polynomial given as a list of coefficients, lowest power first."""
    return sum(c * x**k for k, c in enumerate(p))


@page(S + "mixed-practice/")
def _(a):
    import itertools

    ln, comb, fact = math.log, math.comb, math.factorial
    # 1: nine songs
    bags = {tuple(sorted(t)) for t in itertools.product(range(9), repeat=3)}
    a(1, 9 * 8 * 7 * 6 == 3024 and comb(9, 4) == 126 and 2**9 == 512 and 9**3 == 729 and comb(11, 3) == 165 and len(bags) == 165 and 126 * 24 == 3024 and comb(9, 3) == 84 and 84 + 72 + 9 == 165, says="(a) 3,024. (b) 126. (c) 512. (d) 729. (e) 165.")
    # 2: street trees
    tree = lambda k: 20000 + 12000 * 0.9**k
    a(2, close(0.9 * 32000 + 2000, 30800) and close(0.9 * 20000 + 2000, 20000) and rounds_to(ln(24), "3.178") and rounds_to(ln(1 / 0.9), "0.1054") and rounds_to(ln(24) / ln(1 / 0.9), "30.2") and close(tree(1), 30800) and round(tree(30)) == 20509 and round(tree(31)) == 20458 and tree(30) - 20000 > 500 > tree(31) - 20000 and close(0.1 * 30000, 3000), says="(a) 30,800. (b) 20,000. (c) After 31 years. (d) 3,000 a year.")
    # 3: the constant decides
    same = all(close(x * x + 4 * y * y - 6 * x + 8 * y + f, (x - 3) ** 2 + 4 * (y + 1) ** 2 - 13 + f, abs_=1e-9) for x in (-2, 0.5, 3, 7) for y in (-4, -1, 0.25, 2) for f in (9, 13, 14))
    a(3, same and 25 + 4 - 30 - 8 + 9 == 0 and 13 - 9 == 4 and 13 - 13 == 0 and 13 - 14 == -1, says="then the single point (3, −1), then nothing")
    # 4: binomial theorem three times
    p = [1]
    for _i in range(5):
        p = _conv(p, [-3, 2])
    a(4, rounds_to(1.02**5, "1.10408") and rounds_to(1.02**5, "1.1040808") and close(1 + 0.1 + 0.004 + 0.00008, 1.10408) and close(5 * 0.02**4, 0.0000008) and p[3] == 720 and comb(5, 3) * 8 * 9 == 720 and 12 - 3 * 4 == 0 and comb(6, 4) == 15, says="(a) 1.10408. (b) 720. (c) 15.")
    # 5: the tower clock
    a(5, sum(range(1, 13)) == 78 and 12 * 13 // 2 == 78 and 2 * 78 == 156 and 156 + 24 == 180 and 24 * 6.5 == 156, says="180 strokes.")
    # 6: a base case that does not reach the claim
    a(6, [fact(k) for k in (1, 2, 3, 4)] == [1, 2, 6, 24] and [2**k for k in (1, 2, 3, 4)] == [2, 4, 8, 16] and not any(fact(k) > 2**k for k in (1, 2, 3)) and all(fact(k) > 2**k for k in range(4, 80)) and fact(5) == 120, says="The claim is false for 1, 2 and 3 and proved for")
    # 7: zeros of a cubic
    c7 = [6, -11, -3, 2]
    a(7, [_val(c7, x) for x in (1, -1, 2, -2)] == [-6, 12, -12, 0] and _val(c7, F(1, 2)) == 0 and _val(c7, 3) == 0 and _conv([2, 1], [3, -7, 2]) == c7 and _conv([-1, 2], [-3, 1]) == [3, -7, 2] and -2 + F(1, 2) + 3 == F(3, 2) and -2 * F(1, 2) * 3 == -3, says="(c) −6.")
    # 8: the swing
    a(8, close(3.0 / 0.06, 50) and rounds_to(ln(0.1), "-2.3026") and rounds_to(ln(0.94), "-0.0619") and rounds_to(ln(0.1) / ln(0.94), "37.2") and rounds_to(0.94**37, "0.1013") and rounds_to(0.94**38, "0.0952") and close(3.0 + 2.82, 5.82) and close(50 * (1 - 0.8836), 5.82) and close(0.94**2, 0.8836), says="(a) 50 m. (b) After 38 swings.")
    # 9: the floor
    a(9, close(12.1 * 5.1, 61.71) and close(11.9 * 4.9, 58.31) and close(0.1 * 5.1 + 12 * 0.1, 1.71) and close(61.71 - 60, 1.71) and close(60 - 58.31, 1.69) and close(1.71 / 0.01, 171), says="(a) Between 58.31 and 61.71 square metres. (b) At most 1.71 square metres.")
    # 10: partial fractions
    f1 = lambda x: (3 * x + 11) / (x * x - x - 6)
    f2 = lambda x: (x * x + 1) / (x * x - x)
    xs = (-5.5, -1, 0.5, 1, 2, 4, 9.25)
    a(10, all(close(f1(x), 4 / (x - 3) - 1 / (x + 2)) for x in xs) and all(close(f2(x), 1 - 1 / x + 2 / (x - 1)) for x in (-5.5, -1, 0.5, 2, 4)) and close(f1(1), -7 / 3) and close(f2(2), 2.5) and rounds_to(f1(3.01), "399.8") and close(4 / 0.01, 400) and rounds_to(20.03 / (0.01 * 5.01), "399.8"), says="(c) About 399.8.")
    # 11: squares on a Go board
    squares = lambda m: sum(1 for s in range(1, m + 1) for _x in range(m - s + 1) for _y in range(m - s + 1))
    a(11, sum((19 - s) ** 2 for s in range(1, 19)) == 2109 and 18 * 19 * 37 // 6 == 2109 and squares(18) == 2109 and squares(2) == 5 and 18 * 18 == 324, says="2,109 squares.")
    # 12: sums with the sign
    a(12, sum(2 * k - 5 for k in range(3, 11)) == 64 and len(range(3, 11)) == 8 and sum(range(3, 11)) == 52 and 104 - 40 == 64 and [sum(range(1, i + 1)) for i in (1, 2, 3, 4)] == [1, 3, 6, 10] and sum(j for i in range(1, 5) for j in range(1, i + 1)) == 20 and sum(k * k for k in range(1, 5)) == 30 and sum(range(1, 5)) ** 2 == 100 and 8 * (1 + 15) // 2 == 64 and 4 * 5 * 9 // 6 == 30, says="(a) 64. (b) 20. (c) The sum is 30.")
    # 13: the season ticket
    total = sum(960 * 1.03**k for k in range(10))
    a(13, rounds_to(1.03**9, "1.30477") and rounds_to(960 * 1.03**9, "1252.58") and rounds_to(1.03**10 - 1, "0.343916") and rounds_to((1.03**10 - 1) / 0.03, "11.4639") and rounds_to(total, "11005.32") and rounds_to(960 * 1.03**10, "1290.16") and round(10 * 1252.58) == 12526 and 9600 < total < 12526, says="(a) 1,252.58. (b) 11,005.32.")
    # 14: at least one vowel, and PEPPER
    vowels = sum(1 for w in itertools.product("ABCDEFGHIJKLMNOPQRSTUVWXYZ", repeat=2) if set(w) & set("AEIOU"))
    a(14, 26**4 == 456976 and 21**4 == 194481 and 456976 - 194481 == 262495 and vowels == 26**2 - 21**2 and rounds_to(262495 / 456976, "0.574") and rounds_to((21 / 26) ** 4, "0.426") and fact(6) == 720 and len(set(itertools.permutations("PEPPER"))) == 60 and comb(6, 3) * 3 == 60, says="(a) 262,495. (b) 60.")
    # 15: three sets of points
    para = all(close(math.hypot(x, 2 + x * x / 8 - 4), 2 + x * x / 8) for x in (-9, -4, 0, 1.5, 4, 12))
    ell = all(close(math.hypot(5 * math.cos(t) + 3, 4 * math.sin(t)) + math.hypot(5 * math.cos(t) - 3, 4 * math.sin(t)), 10) for t in (0, 0.4, 1.3, 2.2, 3.9, 5.5))
    diff = max(abs(math.hypot(x + 3, y) - math.hypot(x - 3, y)) for x in range(-40, 41) for y in range(-40, 41))
    a(15, para and ell and diff <= 6 + 1e-9 and 4 * 4 == 8 * (4 - 2) and close(math.hypot(4, 0), 4) and math.sqrt(25 - 9) == 4 and math.hypot(3, 4) == 5 and 9 - 25 < 0, says="(c) No points at all.")
    # 16: the credit card
    low = lambda k: 750 + 250 * 1.02**k
    high = lambda k: 1250 - 250 * 1.02**k
    bal, months, paid = 1000.0, 0, 0.0
    while bal > 0:
        bal *= 1.02
        pay = min(25, bal)
        bal, months, paid = bal - pay, months + 1, paid + pay
    a(16, close(0.02 * 1000, 20) and close(15 / 0.02, 750) and close(low(1), 1005) and close(low(2), 1010.10) and rounds_to(low(12), "1067.06") and close(25 / 0.02, 1250) and close(high(1), 995) and rounds_to(ln(5), "1.6094") and rounds_to(ln(1.02), "0.0198") and rounds_to(ln(5) / ln(1.02), "81.3") and rounds_to(high(81), "6.76") and rounds_to(high(81) * 1.02, "6.90") and months == 82 and rounds_to(paid, "2031.90") and close(81 * 25 + 6.90, 2031.90) and 6.8 < 82 / 12 < 7, says="(a) Never: the debt grows. (b) After 82 months")
    # 17: a sum that collapses
    part = lambda m: sum(F(1, k * k - 1) for k in range(2, m + 1))
    form = lambda m: F(1, 2) * (F(3, 2) - F(1, m) - F(1, m + 1))
    a(17, all(part(m) == form(m) for m in range(2, 60)) and part(10) == F(36, 55) and rounds_to(36 / 55, "0.6545") and part(2) == F(1, 3) and part(3) == F(11, 24) and F(3, 4) - part(5000) < F(1, 4000), says="For $$n = 10$$ it is $$\\frac{36}{55}$$")
    # 18: three towns
    a(18, 12 + 7 == 19 and 12 - 7 == 5 and 12 - 7 < 12 < 12 + 7, says="(a) Between 5 km and 19 km.")
    # 19: induction
    a(19, all(3 * sum(k * (k + 1) for k in range(1, m + 1)) == m * (m + 1) * (m + 2) for m in range(1, 120)) and 2 + 6 + 12 == 20 and all((m + 1) * (m + 2) * (F(m, 3) + 1) == F((m + 1) * (m + 2) * (m + 3), 3) for m in range(1, 40)) and all(F(m * (m + 1) * (2 * m + 1), 6) + F(m * (m + 1), 2) == F(m * (m + 1) * (2 * m + 4), 6) == F(m * (m + 1) * (m + 2), 3) for m in range(1, 40)), says="Proved by induction")
    # 20: loops
    loops = lambda m: sum(1 for i in range(1, m + 1) for _j in range(i, m + 1))
    a(20, loops(3) == 6 and loops(60) == 60 * 61 // 2 and 1000 * 1001 // 2 == 500500 and 2000 * 2001 // 2 == 2001000 and rounds_to(2001000 / 500500, "3.998") and comb(1000, 3) == 166167000 and round(1000**3 / 6) == 166666667 and rounds_to(100 * (166666667 / 166167000 - 1), "0.3"), says="(a) 500,500. (b) About four times. (c) 166,167,000")
    # 21: a factor and two remainders
    c21 = [4, -4, -1, 1]
    big = [1, -3] + [0] * 48 + [1]
    a(21, 8 + 4 * (-1) - 8 + 4 == 0 and _val(c21, 2) == 0 and _conv(_conv([-1, 1], [-2, 1]), [2, 1]) == c21 and _val(big, 1) == -1 and _val(big, -1) == 5 and 1 + 2 - 2 == 1 and 1 * 2 * (-2) == -4, says="(c) −1 and 5.")
    # 22: between 2 and 3
    terms = [F(comb(100, k), 100**k) for k in range(101)]
    a(22, sum(terms) == F(101, 100) ** 100 and terms[0] + terms[1] + terms[2] == F(2495, 1000) and all(terms[k] <= F(1, fact(k)) <= F(1, 2 ** (k - 1)) for k in range(1, 101)) and 2 < 1.01**100 < 3 and rounds_to(1.01**100, "2.7048") and 1.01**100 < math.e, says="It is larger than 2 and smaller than 3.")
    # 23: a rule that looks two steps back
    seq = [2, 1]
    while len(seq) < 30:
        seq.append(seq[-1] + 6 * seq[-2])
    ratios = [seq[k + 1] / seq[k] for k in range(5)]
    a(23, seq[:6] == [2, 1, 13, 19, 97, 211] and all(seq[k] == 3**k + (-2) ** k for k in range(30)) and 3 * 3 == 3 + 6 and (-2) ** 2 == -2 + 6 and ratios[0] == 0.5 and ratios[1] == 13 and rounds_to(ratios[2], "1.46") and rounds_to(ratios[3], "5.1") and rounds_to(ratios[4], "2.18") and rounds_to(seq[29] / seq[28], "3.000"), says="(b) $$a_n = 3^n + (-2)^n$$")
    # 24: counted once for each woman
    people = ["w"] * 6 + ["m"] * 5
    good = [c for c in itertools.combinations(range(11), 4) if any(people[i] == "w" for i in c)]
    by_women = [sum(1 for c in good if sum(people[i] == "w" for i in c) == k) for k in (1, 2, 3, 4)]
    a(24, comb(11, 4) == 330 and comb(5, 4) == 5 and len(good) == 325 and by_women == [60, 150, 100, 15] and 6 * comb(10, 3) == 720 and 60 + 300 + 300 + 60 == 720, says="325 committees.")
    a("24, one of each", 330 - 5 - 15 == 310 == 60 + 150 + 100 and 6 * 5 * comb(9, 2) == 1080, says="there are 310.")


# ----- paper lab 5: Hamming 1950 and May 1976 -----


def _ham(v):
    """Hamming's seven-position code symbol for a value from 0 to 15, as a list of digits."""
    d = [0] * 8
    d[3], d[5], d[6], d[7] = [(v >> s) & 1 for s in (3, 2, 1, 0)]
    d[1] = (d[3] + d[5] + d[7]) % 2
    d[2] = (d[3] + d[6] + d[7]) % 2
    d[4] = (d[5] + d[6] + d[7]) % 2
    return d[1:]


def _ham_number(row):
    """The checking number of a row of seven digits."""
    d = [0, *row]
    return 4 * ((d[4] + d[5] + d[6] + d[7]) % 2) + 2 * ((d[2] + d[3] + d[6] + d[7]) % 2) + (d[1] + d[3] + d[5] + d[7]) % 2


def _ham_fix(row):
    """The row after the receiver's repair, and the value it then holds."""
    row = [int(c) for c in row]
    s = _ham_number(row)
    if s:
        row[s - 1] ^= 1
    return "".join(map(str, row)), 8 * row[2] + 4 * row[4] + 2 * row[5] + row[6]


def _apart(x, y):
    return sum(u != v for u, v in zip(x, y, strict=True))


def _mayf(a, x):
    return a * x * (1 - x)


def _may_run(a, x, steps):
    out = [x]
    for _ in range(steps):
        x = _mayf(a, x)
        out.append(x)
    return out


def _may_cycle(a, x, k):
    """A point of period k near x, by Newton's method, and the factor of one round of its cycle."""
    m = 1.0
    for _ in range(80):
        y, m = x, 1.0
        for _ in range(k):
            m *= a * (1 - 2 * y)
            y = _mayf(a, y)
        step = (y - x) / (m - 1)
        x -= step
        if abs(step) < 1e-14:
            break
    y, m = x, 1.0
    for _ in range(k):
        m *= a * (1 - 2 * y)
        y = _mayf(a, y)
    return x, m


def _may_doubling(k, lo, hi):
    """The a between lo and hi at which the factor of the cycle of period k reaches -1."""
    x = _may_run(lo, 0.5, 20000)[-1]
    x, m = _may_cycle(lo, x, k)
    a, step = lo, (hi - lo) / 400
    while m > -1 and a < hi:
        a += step
        x, m = _may_cycle(a, x, k)
    low, high = a - step, a
    for _ in range(45):
        mid = (low + high) / 2
        xm, mm = _may_cycle(mid, x, k)
        if mm > -1:
            low, x = mid, xm
        else:
            high = mid
    return (low + high) / 2


@page(S + "paper-lab/")
def _(a):
    import itertools

    comb, sqrt = math.comb, math.sqrt
    bits = lambda s: [int(c) for c in s]
    text = lambda row: "".join(map(str, row))
    code = [text(_ham(v)) for v in range(16)]
    # 1: one check digit
    par = lambda s: s + str(s.count("1") % 2)
    a(1, par("1011001") == "10110010" and par("0100110") == "01001101" and [s.count("1") % 2 for s in ("11010110", "10011001", "01100101")] == [1, 0, 0] and 2**7 == 128 and rounds_to(8 / 7, "1.143") and rounds_to(32 / 31, "1.032") and rounds_to(1000 / 999, "1.001"), says="(a) `10110010` and `01001101`. (b) Only `11010110` is certainly wrong. (c) 128. (d) 1.143, 1.032 and 1.001.")
    # 2: Hamming's 1/e and 1/2e
    pr = lambda j: comb(100, j) * 0.01**j * 0.99 ** (100 - j)
    passes = sum(pr(j) for j in range(2, 101, 2))
    a(2, rounds_to(pr(0), "0.3660") and rounds_to(pr(1), "0.3697") and rounds_to(pr(2), "0.1849") and comb(100, 2) == 4950 and rounds_to(0.99**98, "0.3735") and rounds_to(1 / math.e, "0.3679") and rounds_to(1 / (2 * math.e), "0.1839") and rounds_to(pr(4), "0.0149") and rounds_to(0.3660 + 0.3697 + 0.1849, "0.9206") and rounds_to(1 - 0.9206, "0.0794") and round(1000 * pr(0)) == 366 and round(1000 * pr(1)) == 370 and round(1000 * pr(2)) == 185 and round(1000 * pr(4)) == 15 and round(1000 * passes) == 200 and 0.30 < passes / (1 - pr(0)) < 0.34 and close((1 - 1 / 10**6) ** (10**6 - 1) / 2, 1 / (2 * math.e), 1e-5), says="(a) 0.3660. (b) 0.3697 and 0.1849.")
    # 3: Table I, as printed in the paper
    printed_m = [0, 0, 1, 1, 2, 3, 4, 4, 5, 6, 7, 8, 9, 10, 11, 11]
    printed_k = [1, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 4, 4, 5]
    ks = [next(k for k in range(1, 9) if 2**k >= length + 1) for length in range(1, 17)]
    ms = [length - k for length, k in zip(range(1, 17), ks, strict=True)]
    best_m = [max(m for m in range(length + 1) if 2**m * (length + 1) <= 2**length) for length in range(1, 17)]
    red = [(length, max(m for m in range(length) if 2**m * (length + 1) <= 2**length)) for length in (7, 15, 31, 63, 127)]
    a(3, ks == printed_k and ms == printed_m and best_m == printed_m and [m for _, m in red] == [4, 11, 26, 57, 120] and all(rounds_to(length / m, shown) for (length, m), shown in zip(red, ("1.75", "1.364", "1.192", "1.105", "1.058"), strict=True)) and 2**6 < 64 + 6 + 1 == 71 and 2**7 >= 64 + 7 + 1 == 72, says="(d) 1.75, 1.364, 1.192, 1.105 and 1.058. (e) 7 check digits.")
    # 4: three rows of Table III, and the positions of the checks
    table3 = ["0000000", "1101001", "0101010", "1000011", "1001100", "0100101", "1100110", "0001111", "1110000", "0011001", "1011010", "0110011", "0111100", "1010101", "0010110", "1111111"]
    a(4, code == table3 and (code[5], code[9], code[12]) == ("0100101", "0011001", "0111100") and [comb(3, j) for j in (1, 2, 3)] == [3, 3, 1] and [comb(4, j) for j in (1, 2, 3, 4)] == [4, 6, 4, 1] and [q.bit_count() for q in (1, 2, 4)] == [1, 1, 1] and [q.bit_count() for q in (3, 5, 6)] == [2, 2, 2], says="(a) `0100101`, `0011001` and `0111100`, as in the paper. (c) 7 = 3 + 4 and 15 = 4 + 11.")
    # 5: four received symbols, and the paper's own example
    got = {s: (_ham_number(bits(s)), *_ham_fix(s)) for s in ("0111000", "0011011", "0000101", "0010110", "1000010")}
    counts = lambda s: [sum(int(s[q - 1]) for q in group) for group in ((1, 3, 5, 7), (2, 3, 6, 7), (4, 5, 6, 7))]
    a(5, got["0111000"] == (5, "0111100", 12) and got["0011011"] == (6, "0011001", 9) and got["0000101"] == (2, "0100101", 5) and got["0010110"] == (0, "0010110", 14) and got["1000010"] == (7, "1000011", 3) and [counts(s) for s in ("0011011", "0000101", "0010110", "1000010")] == [[2, 3, 3], [2, 1, 2], [2, 2, 2], [1, 1, 1]], says="(a) Position 6, value 9. (b) Position 2, value 5. (c) No error, value 14. (d) Position 7, value 3.")
    # 6: nothing left over
    rows = [text(r) for r in itertools.product((0, 1), repeat=7)]
    near = [sum(1 for c in code if _apart(c, r) <= 1) for r in rows]
    a(6, 2**4 == 16 and 2**7 - 16 == 112 and 16 * 7 == 112 and set(near) == {1} and 16 * (1 + 7) == 128 and all(_ham_fix(r)[0] in code for r in rows), says="16 · 8 = 128")
    # 7: two errors
    flip = lambda s, *where: "".join(str(int(c) ^ (q in where)) for q, c in enumerate(s, 1))
    a(7, flip(code[12], 3, 5) == "0101000" and _ham_number(bits("0101000")) == 6 and _ham_fix("0101000") == ("0101010", 2) and _apart("0101010", code[12]) == 3 and flip(code[9], 1, 2) == "1111001" and counts("1111001") == [3, 3, 2] and _ham_fix("1111001") == ("1101001", 1) and all(_ham_number(bits(flip(c, i, j))) == i ^ j for c in code for i in range(1, 8) for j in range(i + 1, 8)) and 3 ^ 5 == 6 and 1 ^ 2 == 3, says="(b) The value 2 is delivered where 12 was sent, three positions wrong. (c) 1 is delivered where 9 was sent.")
    # 8: the eighth digit, Table IV as printed
    table4 = [0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1]
    ext = [c + str(c.count("1") % 2) for c in code]
    verdict = lambda s: (_ham_number(bits(s[:7])), s.count("1") % 2)
    a(8, [c.count("1") for c in code] == [0, 4, 3, 3, 3, 3, 4, 4, 3, 3, 4, 4, 4, 4, 3, 7] and [int(e[7]) for e in ext] == table4 and "10110100" == ext[10] and verdict("10110100") == (0, 0) and verdict("00111110") == (3, 1) and flip("00111110", 3) == ext[7] == "00011110" and verdict("01010000") == (6, 0) and verdict("10011000") == (0, 1) and flip("10011000", 8) == ext[4] and verdict("00101011") == (1, 0) and verdict("10000101") == (7, 1) and flip("10000101", 7) == ext[3] == "10000111" and ext[2] == "01010101" and flip(ext[2], 1, 2, 4) == "10000101" and min(_apart(x, y) for x, y in itertools.combinations(ext, 2)) == 4, says="(a) 0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1.")
    # 9: distance
    cube = ("001", "010", "100", "111")
    a(9, comb(4, 2) == 6 and [_apart(x, y) for x, y in itertools.combinations(cube, 2)] == [2] * 6 and _apart(code[12], code[2]) == 3 and _apart(code[12], code[0]) == 4 and _apart(code[2], code[0]) == 3 and min(_apart(x, y) for x, y in itertools.combinations(code, 2)) == 3 and all(_apart(x, z) <= _apart(x, y) + _apart(y, z) for x in rows[::9] for y in rows[::7] for z in rows[::11]), says="(a) 6 pairs, all at distance 2: single error detection. (b) 3, 4 and 3.")
    # 10: bounds
    heavy = [r for r in rows if r.count("1") >= 5]
    three = ("00000000", "11111000", "00011111")
    a(10, close(2**4 / 5, 3.2) and 1 + 7 + comb(7, 2) == 29 and rounds_to(128 / 29, "4.41") and not any(_apart(x, y) >= 5 for x, y in itertools.combinations(heavy, 2)) and all(_apart(x, y) + _apart(y, z) + _apart(x, z) <= 14 for x in rows[::5] for y in rows[::7] for z in rows[::3]) and [_apart(x, y) for x, y in itertools.combinations(three, 2)] == [5, 5, 6] and _apart("0000000", "1111100") == 5 and 1 + 23 + comb(23, 2) + comb(23, 3) == 2048 == 2**11 and (comb(23, 2), comb(23, 3)) == (253, 1771), says="(b) 29 points, a bound of 4.41, so four.")
    # 11: May's rule
    run = _may_run(4.2, 0.5, 4)
    a(11, close(run[1], 1.05) and close(run[2], -0.2205) and rounds_to(run[3], "-1.1303") and rounds_to(run[4], "-10.113") and all(close(_mayf(q, x), q * (0.25 - (x - 0.5) ** 2)) for q in (0.7, 2.5, 4) for x in (0.1, 0.5, 0.83)) and all(close((q / b) * _mayf(q, b * pop / q), pop * (q - b * pop)) for q, b, pop in ((2.5, 0.01, 40.0), (3.7, 0.002, 900.0))), says="(d) 1.05, −0.2205, −1.1303, −10.113.")
    # 12: iterating by hand
    shown = {2.707: ("0.6767", "0.5922", "0.6537", "0.6128", "0.6423", "0.6219"), 3.2: ("0.8", "0.512", "0.7995", "0.5129", "0.7995", "0.5130"), 3.5: ("0.875", "0.3828", "0.8269", "0.5009", "0.8750", "0.3828"), 3.9: ("0.975", "0.0951", "0.3355", "0.8695", "0.4426", "0.9622")}
    one, two = _may_run(3.9, 0.3, 15), _may_run(3.9, 0.301, 15)
    a(12, all(rounds_to(x, s) for q, row in shown.items() for x, s in zip(_may_run(q, 0.5, 6)[1:], row, strict=True)) and all(rounds_to(one[t], s) for t, s in ((4, "0.1811"), (8, "0.5791"), (12, "0.9479"), (15, "0.9306"))) and all(rounds_to(two[t], s) for t, s in ((4, "0.1729"), (8, "0.4769"), (12, "0.8980"), (15, "0.3649"))) and all(rounds_to(abs(one[t] - two[t]), s) for t, s in ((4, "0.008"), (8, "0.102"), (12, "0.050"), (15, "0.566"))) and rounds_to(_may_run(2.707, 0.3, 12)[-1], "0.6317") and rounds_to(_may_run(2.707, 0.301, 12)[-1], "0.6317"), says="The difference grows from 0.001 to 0.566 in 15 steps.")
    # 13: the fixed point and the gap
    star = 1 - 1 / 2.707
    gaps = [x - star for x in _may_run(2.707, 0.5, 6)]
    a(13, rounds_to(star, "0.6306") and rounds_to(1 - 1 / 3.414, "0.7071") and all(rounds_to(g, s) for g, s in zip(gaps, ("-0.1306", "0.0462", "-0.0384", "0.0232", "-0.0178", "0.0117", "-0.0087"), strict=True)) and all(rounds_to(gaps[t + 1] / gaps[t], s) for t, s in enumerate(("-0.35", "-0.83", "-0.60", "-0.77", "-0.66", "-0.74"))) and all(close(gaps[t + 1], (2 - 2.707) * gaps[t] - 2.707 * gaps[t] ** 2, abs_=1e-12) for t in range(6)) and rounds_to(-0.707 * 0.0462, "-0.03266") and rounds_to(2.707 * 0.0462**2, "0.00578") and close(2 + 1 / sqrt(2), 2.707, abs_=0.0002) and close(2 + sqrt(2), 3.414, abs_=0.0003), says="0.6306 and 0.7071")
    # 14: two values that take turns
    ident = all(close(_mayf(q, _mayf(q, x)) - x, x * (q * x - q + 1) * (-q * q * x * x + q * (q + 1) * x - (q + 1)), abs_=1e-9) for q in (1.7, 2.9, 3.2, 3.9) for x in (-0.4, 0.13, 0.5, 0.77, 1.3))
    cubic = all(close(q * q * (1 - x) * (1 - q * x + q * x * x) - 1, -(q**3) * x**3 + 2 * q**3 * x * x - q * q * (q + 1) * x + q * q - 1, abs_=1e-9) for q in (1.7, 3.2) for x in (-0.4, 0.13, 0.77))
    pair = lambda q: (((q + 1) - sqrt((q + 1) * (q - 3))) / (2 * q), ((q + 1) + sqrt((q + 1) * (q - 3))) / (2 * q))
    lo, hi = pair(3.2)
    a(14, ident and cubic and rounds_to(sqrt(0.84), "0.9165") and rounds_to(lo, "0.5130") and rounds_to(hi, "0.7995") and close(_mayf(3.2, lo), hi) and close(_mayf(3.2, hi), lo) and close(pair(3.5)[0], 3 / 7) and close(pair(3.5)[1], 6 / 7) and F(7, 2) * F(3, 7) * F(4, 7) == F(6, 7) and F(7, 2) * F(6, 7) * F(1, 7) == F(3, 7) and close(pair(3)[0], 2 / 3) and close(pair(3)[1], 2 / 3), says="(d) 0.5130 and 0.7995, then 3/7 and 6/7.")
    # 15: when the two values attract
    prod = lambda q: 4 + 2 * q - q * q
    a(15, all(close(q * q * (1 - 2 * pair(q)[0]) * (1 - 2 * pair(q)[1]), prod(q)) for q in (3.0, 3.2, 3.414, 3.5, 3.8)) and prod(3) == 1 and close(prod(3.2), 0.16) and rounds_to(prod(3.414), "-0.83") and close(prod(3.5), -1.25) and rounds_to((2 - 2.707) ** 2, "0.5") and rounds_to((2 - 3.414) ** 2, "2.0") and rounds_to(1 + sqrt(5), "3.236") and rounds_to(1 + sqrt(6), "3.449") and close(prod(1 + sqrt(6)), -1) and close(prod(1 + sqrt(5)), 0, abs_=1e-12) and all(close(_mayf(q, p + g), _mayf(q, p) + q * (1 - 2 * p) * g - q * g * g) for q in (2.2, 3.7) for p in (0.2, 0.6) for g in (-0.05, 0.01)), says="(e) For a between 3 and 1 + √6 = 3.449.")
    # 16: where the doublings pile up
    t2, t4, t8 = 1 + sqrt(6), _may_doubling(4, 3.47, 3.56), _may_doubling(8, 3.55, 3.568)
    a(16, rounds_to(t2, "3.4495") and rounds_to(t4, "3.5441") and rounds_to(t8, "3.5644") and close(3.4495 - 3, 0.4495) and close(3.5441 - 3.4495, 0.0946) and close(3.5644 - 3.5441, 0.0203) and rounds_to(0.4495 / 0.0946, "4.75") and rounds_to(0.0946 / 0.0203, "4.66") and rounds_to(1 / 4.66, "0.2146") and rounds_to(0.0203 / 0.7854, "0.0258") and close(3.5441 + 0.0258, 3.5699) and rounds_to(0.0203 / 4.66, "0.0044") and rounds_to(0.0203 / 4.66**2, "0.0009") and rounds_to(0.0203 / 4.66**3, "0.0002") and rounds_to(3.5644 + 0.0044 + 0.0009, "3.5697"), says="(b) At about 3.5699, against 3.5700 in the paper.")
    # 17 and 18: Table 2, as printed in the paper
    row1 = [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096]
    row2 = [2, 2, 6, 12, 30, 54, 126, 240, 504, 990, 2046, 4020]
    row3 = [2, 3, 4, 6, 8, 14, 20, 36, 60, 108, 188, 352]
    row4 = [2, 1, 2, 3, 6, 9, 18, 30, 56, 99, 186, 335]
    row5 = [1, 1, 1, 2, 3, 5, 9, 16, 28, 51, 93, 170]
    row6 = [1, 0, 1, 1, 3, 4, 9, 14, 28, 48, 93, 165]
    pts, cyc, tot, stable, basic = {}, {}, {}, {1: 1}, {1: 1}
    for k in range(1, 13):
        pts[k] = 2**k - sum(pts[d] for d in range(1, k) if k % d == 0)
        cyc[k] = pts[k] // k
        tot[k] = sum(cyc[d] for d in range(1, k + 1) if k % d == 0)
        if k > 1:
            harm = stable[k // 2] if k % 2 == 0 else 0
            basic[k] = (cyc[k] - harm) // 2
            stable[k] = basic[k] + harm
    a(17, [2**k for k in range(1, 13)] == row1 and [pts[k] for k in range(1, 13)] == row2 and all(pts[k] % k == 0 for k in pts) and [cyc[k] for k in range(1, 13)] == row4 and [tot[k] for k in range(1, 13)] == row3 and 64 - 10 == 54 and 2 + 2 + 6 + 12 + 54 + 4020 == 4096 and 2 + 1 + 2 + 3 + 9 + 335 == 352, says="Row 2: 126, 240, 504, 990, 2,046, 4,020. Row 4: 18, 30, 56, 99, 186, 335. Row 3: 20, 36, 60, 108, 188, 352.")
    a(18, [stable[k] for k in range(1, 13)] == row5 and [basic[k] for k in range(1, 13)] == row6 and all((cyc[k] - (stable[k // 2] if k % 2 == 0 else 0)) % 2 == 0 for k in range(2, 13)) and [stable[k // 2] if k % 2 == 0 else 0 for k in range(5, 13)] == [0, 1, 0, 2, 0, 3, 0, 5] and (basic[6], stable[6], cyc[6], tot[6]) == (4, 5, 9, 14) and (1 + 8) * 6 == 54 and sum(row6) == 367, says="Row 6: 3, 4, 9, 14, 28, 48, 93, 165. Row 5: 3, 5, 9, 16, 28, 51, 93, 170.")
    # 19: Table 3, as printed in the paper
    table = [("1", "1.0000", "3.5700", "2.5700"), ("3", "3.8284", "3.8495", "0.0211"), ("4", "3.9601", "3.9612", "0.0011"), ("5", "3.7382", "3.7430", "0.0048"), ("5", "3.9056", "3.9065", "0.0009"), ("5", "3.99026", "3.99032", "0.00006"), ("6", "3.6265", "3.6327", "0.0062"), ("6", "3.937516", "3.937649", "0.000133"), ("6", "3.977760", "3.977800", "0.000040"), ("6", "3.997583", "3.997586", "0.000003")]
    order = [period for period, first, _, _ in sorted(table[1:], key=lambda r: float(r[1]))]
    widths = sum(F(w) for _, _, _, w in table[1:])
    a(19, all(F(last) - F(first) == F(w) for _, first, last, w in table) and order == ["6", "5", "3", "5", "6", "4", "6", "5", "6"] and [p for p in order if p != "4"] == ["6", "5", "3", "5", "6", "6", "5", "6"] and rounds_to(1 + sqrt(8), "3.8284") and rounds_to(float(widths), "0.0343") and rounds_to(0.0343 / 0.43, "0.080") and F("0.0211") > widths / 2, says="(e) About 8%.")
    # 20: the recipe for the first odd period
    two = lambda q: _mayf(q, _mayf(q, q / 4))
    r2, gold = sqrt(2), (1 + sqrt(5)) / 2
    tent = lambda q, x: q * x if x < 0.5 else q * (1 - x)
    x3 = gold / (gold * gold + gold + 1)
    a(20, rounds_to(_mayf(3.6, 0.9), "0.3240") and rounds_to(two(3.6), "0.7885") and rounds_to(1 - 1 / 3.6, "0.7222") and rounds_to(two(3.6) - (1 - 1 / 3.6), "0.0663") and rounds_to(_mayf(3.6786, 0.91965), "0.27183") and rounds_to(two(3.6786), "0.72813") and rounds_to(1 - 1 / 3.6786, "0.72816") and rounds_to(two(3.6786) - (1 - 1 / 3.6786), "-0.00003") and rounds_to(_mayf(3.7, 0.925), "0.2567") and rounds_to(two(3.7), "0.7060") and rounds_to(1 - 1 / 3.7, "0.7297") and rounds_to(two(3.7) - (1 - 1 / 3.7), "-0.0238") and close(tent(r2, tent(r2, r2 / 2)), r2 / (1 + r2)) and close(r2**3 - r2**2 - 2 * r2 + 2, 0, abs_=1e-12) and rounds_to(r2, "1.4142") and rounds_to(r2 - 1, "0.414") and rounds_to(gold, "1.6180") and rounds_to(x3, "0.3090") and close(tent(gold, x3), 0.5) and rounds_to(tent(gold, 0.5), "0.8090") and close(tent(gold, tent(gold, tent(gold, x3))), x3) and all(close(tent(q, tent(q, tent(q, q / (q * q + q + 1)))), q / (q * q + q + 1)) for q in (1.65, 1.8, 1.95)), says="(a) The two sides agree at 3.6786 to four decimals. (c) a = √2.")
    # 21: the sentence about the Fibonacci series
    printed = [2, 4, 5, 8, 12, 19, 30, 48, 77, 124, 200, 323]
    psi = (1 - sqrt(5)) / 2
    a(21, not any(printed[i] == printed[i - 1] + printed[i - 2] for i in range(2, 12)) and all(printed[i] == printed[i - 1] + printed[i - 2] - 1 for i in range(2, 12)) and [v - 1 for v in printed] == [1, 3, 4, 7, 11, 18, 29, 47, 76, 123, 199, 322] and all(round(gold**k + psi**k) + 1 == printed[k - 1] for k in range(1, 13)) and rounds_to(gold**12, "321.997") and rounds_to(psi**12, "0.003") and close(gold + psi, 1) and close(gold**2 + psi**2, 3) and rounds_to(100 * 323 / 4096, "8"), says="(e) 323 of 4,096, about 8%.")
