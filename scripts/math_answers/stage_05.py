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
