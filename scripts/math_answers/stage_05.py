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
