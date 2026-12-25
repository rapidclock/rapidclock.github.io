"""Answer checks of Stage 4, Exponentials, logarithms and power laws."""

from __future__ import annotations

import math

from . import F, close, page, rounds_to, sig  # noqa: F401

S = "/math/exponentials-and-logarithms/"


@page(S + "exponential-growth-and-decay/")
def _(a):
    # the lesson's own numbers
    a("accounts", rounds_to(1000 * 1.05**2, "1102.50") and rounds_to(1000 * 1.05**3, "1157.63") and rounds_to(1000 * 1.05**10, "1628.89") and rounds_to(1000 * 1.05**20, "2653.30") and rounds_to(1000 * 1.05**50, "11467.40"), says="11,467.40")
    a("iodine table", [round(100 * 0.5**k, 2) for k in (4, 6, 7)] == [6.25, 1.56, 0.78] and 0.5**7 < 0.01 < 0.5**6, says="on day 56")
    a("half step", rounds_to(math.sqrt(0.5), "0.7071") and 0.75 * 0.75 == 0.5625, says="0.5625")
    a("days table", [round(100 * 0.5 ** (t / 8), 1) for t in (-8, 2, 4, 12, 16)] == [200, 84.1, 70.7, 35.4, 25], says="84.1")
    a("bracket 5%", rounds_to(1.05**14, "1.98") and rounds_to(1.05**15, "2.08"), says="a little over 14 years")
    true = [math.log(2) / math.log(1 + r / 100) for r in (1, 2, 3.5, 5, 7, 10, 20, 50)]
    a("rule of 70 table", [round(v, 1) for v in true] == [69.7, 35.0, 20.1, 14.2, 10.2, 7.3, 3.8, 1.7], says="| True doubling time | 69.7 | 35.0 | 20.1 | 14.2 | 10.2 | 7.3 | 3.8 | 1.7 |")
    a("month", rounds_to(1.06 ** (1 / 12), "1.00487") and rounds_to(1.005**12, "1.0617") and rounds_to(1.01**12, "1.1268"), says="1.00487")
    a("three days", rounds_to(2 ** (1 / 3), "1.26") and rounds_to(1.1**12, "3.14"), says="26% a day")
    a("example 1", 2 * 5730 == 11460 and rounds_to(20000 / 5730, "3.49") and rounds_to(0.125 * 0.707, "0.088") and rounds_to(0.5**3.49, "0.089"), says="11,460")
    a("example 2", rounds_to(1.035**20, "1.990") and rounds_to(2.5 / 1.990, "1.256") and rounds_to(1.035**6, "1.229") and rounds_to(1.035**7, "1.272") and [round(40 * 1.035**t, 1) for t in (20, 26, 27)] == [79.6, 97.8, 101.3] and round(60 / 1.4) == 43, says="during the 27th year")
    a("example 3 wrong", [round(v, 3) for v in (76 / 90, 64.8 / 76, 55.8 / 64.8)] == [0.844, 0.853, 0.861] and rounds_to(0.844**12, "0.131") and rounds_to(90 * 0.844**12, "11.8"), says="11.8")
    a("example 3", rounds_to(35.8 / 44.8, "0.799") and rounds_to(0.8**12, "0.0687") and rounds_to(20 + 70 * 0.8**12, "24.8") and close(20 + 70 * 0.512, 55.84), says="24.8")
    a("slow", 690 < math.log(2) / math.log(1.001) < 700 and rounds_to(1.05**10, "1.63"), says="700 years")

    a(1, close(1.2 * 0.8, 0.96) and 120 - 24 == 96, says="a loss of 4%")
    f = lambda t: 200 * 1.5**t  # noqa: E731
    a(2, [f(t) for t in (0, 1, 2, 3, 4)] == [200, 300, 450, 675, 1012.5] and rounds_to(f(-1), "133.3") and [64 * F(3, 4) ** t for t in range(4)] == [64, 48, 36, 27], says="1{,}012.5")
    h = lambda t: 80 * 4**t  # noqa: E731
    a(3, [h(t) for t in (0.5, -1, 1.5, -0.5)] == [160, 20, 640, 40], says="160, 20, 640 and 40")
    a(4, close(3000 * 1.4**2, 5880) and rounds_to(0.97**7, "0.808") and rounds_to(2.5 * 0.97**7, "2.02") and 800 / 16 == 50 and round(800 * 0.5**0.5) == 566 and 5 * 3**3 == 135, says="5,880 cells")
    a(5, 12 * 2**3 == 96 and 5 * 3**2 == 45 and 5 * 3**4 == 405 and 120 * F(1, 2) == 60 and 120 * F(1, 2) ** 3 == 15, says="(b) $$5 \\cdot 3^t$$")
    a(6, 2**10 == 1024 and rounds_to(100 * 0.5**6, "1.56") and rounds_to(100 * 0.5**7, "0.78") and 30 - 6 == 24, says="day 24")
    a(7, rounds_to(120 * 0.5**1.5, "42.4") and 120 * 0.5**2 + 120 * 0.5 == 90 and 2**6 < 120 < 2**7 and rounds_to(120 / 128, "0.94") and close(120 * 0.5**1.5, math.sqrt(60 * 30)), says="90 mg")
    a(8, rounds_to(1.02**70, "4.00") and round(1.07**70) == 114 and 2**7 == 128 and rounds_to(math.log(2) / math.log(1.07), "10.24") and rounds_to(70 / 10.24, "6.8") and round(2 ** (70 / 10.24)) == 114 and rounds_to(1.07**10, "1.967") and round(1.967**7) == 114 and round(114 / 4) in (28, 29) and round(100 * (128 / 1.07**70 - 1)) == 12, says="about 114")
    a(9, rounds_to(1.008**52, "1.513") and rounds_to(0.8 ** (1 / 12), "0.9816") and rounds_to(100 * (1 - 0.8 ** (1 / 12)), "1.84") and rounds_to(math.sqrt(3), "1.732") and rounds_to(0.9816**12, "0.800"), says="51.3% a year, 1.84% a month, and 73% an hour")
    a(10, rounds_to(1.1**10, "2.594") and round(20000 * 1.1**10, -2) == 51900 and round(20000 * 1.1**7, -1) == 38970 and round(20000 * 1.1**8, -1) == 42870, says="during the 8th year")
    a(11, [n for n in range(1, 13) if 2**n > n**3] == [1, 10, 11, 12] and all(2**n > n**3 for n in range(10, 400)) and rounds_to(1.25**3, "1.953") and rounds_to((4 / 3) ** 3, "2.37") and 2.5e13 < 1e21 / 3.2e7 < 3.5e13 and 1e21 / 3.2e7 / 1.4e10 > 2000, says="for every $$n \\geq 10$$")
    a(12, 12 * 27 == 324 and math.isqrt(324) == 18 and F(18, 12) == F(3, 2) and 12 / 1.5 == 8 and 27 * 1.5 == 40.5, says="$$f(4) = 18$$, $$f(0) = 8$$ and $$f(8) = 40.5$$")
    L = F(80 * 35 - 50 * 50, 80 + 35 - 100)
    a(13, L == 20 and (50 - L) ** 2 == (80 - L) * (35 - L) and F(50 - L, 80 - L) == F(1, 2) and 20 + 7.5 == 27.5 and 20 + 3.75 == 23.75 and F(50, 80) == F(5, 8) and F(50 - 40, 80 - 40) == F(1, 4), says="27.5 and 23.75")
    a("paper", rounds_to(100 * 0.5**5, "3.1") and rounds_to(100 * 0.5**10, "0.098") and rounds_to(600 / 55.6, "10.8") and rounds_to(100 * 0.5 ** (600 / 55.6), "0.056") and rounds_to(0.5**10 / 0.5 ** (600 / 55.6), "1.7") and abs(60 / 55.6 - 1) < 0.08, says="0.056")
    a("task", close(F(90 * 648, 10) - 76 * 76, F(56)) and (90 * 64.8 - 76 * 76) / (90 + 64.8 - 152) - 20 < 1e-9, says="r_0 + r_2 - 2\\,r_1")


@page(S + "the-number-e/")
def _(a):
    e = math.e
    exp = math.exp
    year = 365 * 24 * 3600
    bal = [10000 * 1.12, 10000 * 1.01**12, 10000 * (1 + 0.12 / 365) ** 365, 10000 * (1 + 0.12 / year) ** year]
    a("banks", year == 31536000 and [round(b, 2) for b in bal] == [11200.00, 11268.25, 11274.75, 11274.97] and rounds_to(bal[1] - bal[0], "68.25") and rounds_to(bal[2] - bal[1], "6.50") and round(bal[3] - bal[2], 2) == 0.22 and year / 365 == 86400 and rounds_to(10000 * exp(0.12), "11274.97"), says="11,274.97")
    comp = lambda n: (1 + 1 / n) ** n  # noqa: E731
    a("table n", [round(comp(n), 5) for n in (2, 4, 12, 52, 365, 8760, 10**6)] == [2.25, 2.44141, 2.61304, 2.6926, 2.71457, 2.71813, 2.71828], says="| 2 | 2.25 | 2.44141 | 2.61304 | 2.69260 | 2.71457 | 2.71813 | 2.71828 |")
    lay = lambda x, count: sum(x**k / math.factorial(k) for k in range(count))  # noqa: E731
    a("layers", [round(lay(1, c), 5) for c in range(2, 9)] == [2, 2.5, 2.66667, 2.70833, 2.71667, 2.71806, 2.71825] and [math.factorial(k) for k in range(2, 7)] == [2, 6, 24, 120, 720], says="| 2 | 2.5 | 2.66667 | 2.70833 | 2.71667 | 2.71806 | 2.71825 |")
    a("rate 5%", [round((1 + 0.05 / n) ** n, 6) for n in (4, 12, 365)] == [1.050945, 1.051162, 1.051267] and rounds_to(exp(0.05), "1.051271") and rounds_to(exp(0.12), "1.127497"), says="1.051271")
    ks = (-1, -0.5, -0.1, -0.05, 0.01, 0.05, 0.1, 0.5, 1)
    a("table k", [round(exp(k), 4) for k in ks] == [0.3679, 0.6065, 0.9048, 0.9512, 1.0101, 1.0513, 1.1052, 1.6487, 2.7183] and [round(100 * (exp(k) - 1), 1) for k in ks] == [-63.2, -39.3, -9.5, -4.9, 1.0, 5.1, 10.5, 64.9, 171.8], says="| Factor per step, $$b = e^k$$ | 0.3679 | 0.6065 | 0.9048 | 0.9512 | 1.0101 | 1.0513 | 1.1052 | 1.6487 | 2.7183 |")
    a("iodine", rounds_to(0.5 ** (1 / 8), "0.9170") and rounds_to(exp(-0.0866), "0.9170") and rounds_to(100 * (1 - 0.5 ** (1 / 8)), "8.30") and rounds_to(0.693 / 8, "0.0866") and rounds_to(1 / 0.0866, "11.5"), says="8.30%")
    sc = lambda b, h: (b**h - 1) / h  # noqa: E731
    a("slopes", [[round(sc(b, h), 4) for h in (0.1, 0.01, 0.001)] for b in (2, e, 3)] == [[0.7177, 0.6956, 0.6934], [1.0517, 1.005, 1.0005], [1.1612, 1.1047, 1.0992]], says="| for $$b = e$$ | 1.0517 | 1.0050 | 1.0005 |")
    xs = (-1, -0.1, 0.01, 0.05, 0.1, 0.5, 1)
    a("small x", [round(exp(x), 5) for x in (0.01, 0.05, 0.1)] == [1.01005, 1.05127, 1.10517] and [round(1 + x + x * x / 2, 5) for x in xs] == [0.5, 0.905, 1.01005, 1.05125, 1.105, 1.625, 2.5] and all(exp(x) >= 1 + x for x in xs), says="| $$1 + x + \\tfrac{x^2}{2}$$ | 0.5 | 0.905 | 1.01005 | 1.05125 | 1.105 | 1.625 | 2.5 |")
    a("tau table", [round(100 * exp(-k), 1) for k in (1, 2, 3, 4)] == [36.8, 13.5, 5.0, 1.8] and rounds_to(100 * exp(-5), "0.67"), says="| 36.8% | 13.5% | 5.0% | 1.8% | 0.67% |")
    a("0.693", rounds_to(exp(0.69), "1.994") and rounds_to(exp(0.70), "2.014") and rounds_to(exp(0.693), "2.000") and rounds_to(math.log(2), "0.693"), says="e^{0.693} \\approx 2")
    a("chance", rounds_to(1 / e, "0.368") and abs(0.99**100 - 1 / e) < 0.002 and abs((1 - 1e-6) ** 1e6 - 1 / e) < 1e-6, says="37%")
    a("example 1", rounds_to(1.04**10, "1.48024") and rounds_to(5000 * 1.04**10, "7401.22") and rounds_to((1 + 0.04 / 12) ** 120, "1.49083") and rounds_to(5000 * (1 + 0.04 / 12) ** 120, "7454.16") and rounds_to(lay(0.4, 6), "1.491819") and rounds_to(exp(0.4), "1.491825") and rounds_to(5000 * exp(0.4), "7459.12") and [round(0.4**k / math.factorial(k), 6) for k in (3, 4, 5)] == [0.010667, 0.001067, 0.000085] and round(7454.16 - 7401.22, 2) == 52.94 and round(7459.12 - 7454.16, 2) == 4.96, says="7,459.12")
    a("example 2", rounds_to(0.0866**2 / 2, "0.00375") and rounds_to(1 - 0.0866 + 0.0866**2 / 2, "0.91715") and rounds_to(exp(-0.0866), "0.91704") and rounds_to(0.693 / 0.0866, "8.0") and rounds_to(0.0866 / 24, "0.00361") and rounds_to(100 * (1 - exp(-0.0866 / 24)), "0.36") and rounds_to(100 * (1 - exp(-0.866)), "57.9") and rounds_to(0.917**8, "0.500"), says="57.9%")
    V = lambda t: 12 * exp(-t / 2)  # noqa: E731
    a("example 3", [round(V(t), 2) for t in (0.1, 1, 2, 4)] == [11.41, 7.28, 4.41, 1.62] and [12 - 6 * t for t in (0.1, 1, 2, 4)] == [11.4, 6, 0, -12] and rounds_to(exp(4), "54.6") and rounds_to(exp(5), "148.4") and rounds_to(exp(4.8), "121.5") and rounds_to(12 * exp(-4.8), "0.099") and rounds_to(7.28 - 6, "1.3"), says="9.6 seconds")

    a(1, F(3, 2) ** 2 == F(9, 4) and F(4, 3) ** 3 == F(64, 27) and F(5, 4) ** 4 == F(625, 256) and rounds_to(64 / 27, "2.370") and rounds_to(625 / 256, "2.441") and 0.89 < (625 / 256) / e < 0.91, says="\\tfrac{625}{256}")
    a(2, rounds_to(2.718**2, "7.39") and rounds_to(1 / 2.718, "0.368") and rounds_to(math.sqrt(2.718), "1.65") and rounds_to(1 / 7.39, "0.135") and rounds_to(0.368 * 1.65**2, "1.00"), says="7.39, 0.368, 1.65, 1, 7.39 and 0.135")
    a(3, close(exp(2 * 1.3) * exp(3 * 1.3), exp(5 * 1.3)) and close(exp(1.3) / exp(-1.3), exp(2.6)) and close(math.sqrt(exp(6 * 1.3)), exp(3 * 1.3)) and exp(0) + exp(0) == 2, says="$$e^{5x}$$, $$e^{2x}$$, $$e^{2x}$$, $$e^x$$, $$e^{3x}$$, and false")
    a(4, [round(exp(x), 5) for x in (0.02, -0.03, 0.1, 0.5)] == [1.0202, 0.97045, 1.10517, 1.64872] and [round(1 + x + x * x / 2, 5) for x in (0.02, -0.03, 0.1, 0.5)] == [1.0202, 0.97045, 1.105, 1.625] and [sig(exp(x), 3) for x in (0.02, -0.03, 0.1, 0.5)] == [1.02, 0.970, 1.11, 1.65] and rounds_to(exp(0.1) - 1.1, "0.0052") and rounds_to(exp(0.5) - 1.5, "0.149"), says="| $$e^{0.5}$$ | 1.5 | 1.625 | 1.64872 |")
    a(5, rounds_to(exp(0.3), "1.350") and rounds_to(0.693 / 0.3, "2.31") and rounds_to(exp(-0.5), "0.6065") and rounds_to(0.693 * 2, "1.39") and rounds_to(exp(0.3 * 2.31), "2.00"), says="doubles every 2.31 units")
    a(6, rounds_to(1.06**5, "1.33823") and rounds_to(2000 * 1.06**5, "2676.45") and rounds_to(1.005**60, "1.34885") and rounds_to(2000 * 1.005**60, "2697.70") and rounds_to(exp(0.3), "1.34986") and rounds_to(2000 * exp(0.3), "2699.72") and rounds_to(exp(0.06), "1.0618") and round(2699.72 - 2697.70, 2) == 2.02 and round(2697.70 - 2676.45, 2) == 21.25, says="2,676.45, 2,697.70 and 2,699.72")
    a(7, rounds_to(exp(-0.2), "0.819") and rounds_to(exp(-2), "0.135") and rounds_to(exp(-4), "0.0183") and rounds_to(exp(-5), "0.0067") and rounds_to(exp(-4.6), "0.01005") and close(4.6 / 0.2, 23) and rounds_to(100 * exp(-1.2), "30"), says="about 23 m")
    lam = 0.693 / 30.1
    a(8, rounds_to(lam, "0.0230") and rounds_to(30.1 / 0.693, "43.4") and rounds_to(1 - 0.023 + 0.023**2 / 2, "0.9773") and rounds_to(100 * (1 - exp(-lam)), "2.28") and rounds_to(lam * 40, "0.921") and rounds_to(exp(-0.921), "0.398") and rounds_to(40 / 30.1, "1.33") and rounds_to(0.5 ** (40 / 30.1), "0.398"), says="about 40% is still there")
    a(9, rounds_to((1 - 1 / 365) ** 365, "0.3674") and rounds_to(1 / e, "0.3679") and rounds_to(0.999**1000, "0.3677") and round(1000 * 0.999**1000) == 368 and round(100 * (1 - (1 - 1 / 365) ** 365)) == 63, says="about 368 empty slots")
    a(10, rounds_to(100 * exp(-1), "36.8") and rounds_to(100 * exp(-2), "13.5") and rounds_to(0.693 * 4, "2.8") and close(4.6 * 4, 18.4) and exp(-4.6) < 0.0101 and rounds_to(100 * exp(-5), "0.67"), says="2.8 s")
    a(11, 0.5**2 == 0.25 and rounds_to(0.9**10, "0.3487") and rounds_to(0.99**100, "0.3660") and all(1 - F(1, n) == 1 / (1 + F(1, n - 1)) for n in range(2, 60)) and rounds_to((1 + 1 / 99) ** 100, "2.732") and rounds_to(1 / 2.732, "0.3660"), says="0.25, 0.3487 and 0.3660")
    a(12, rounds_to(2**0.001, "1.000693387") and rounds_to(3**0.001, "1.001099216") and rounds_to(2**3.001, "8.005547100") and rounds_to(0.000693387 / 0.001, "0.6934") and rounds_to(0.001099216 / 0.001, "1.0992") and rounds_to(0.6934 * 8, "5.55") and rounds_to((8.005547100 - 8) / 0.001, "5.5471") and rounds_to(exp(0.693), "2.000") and rounds_to(exp(1.0986), "3.000"), says="0.693 and 1.099")
    a(13, close(0.03 - 0.03**2 / 2, 0.02955) and close(0.07 - 0.07**2 / 2, 0.06755) and rounds_to(0.693 / 0.06755, "10.26") and rounds_to(math.log(2) / math.log(1.07), "10.24") and rounds_to(math.log(1.5), "0.405") and rounds_to(0.4**3 / 6, "0.011") and rounds_to(1 + 0.02955 + 0.02955**2 / 2, "1.029987") and rounds_to(exp(0.02955), "1.029991") and rounds_to(math.log(1.03), "0.0296") and rounds_to(math.log(1.07), "0.0677"), says="10.26 years")
    soft = lambda zs, T: [exp(z / T) / sum(exp(w / T) for w in zs) for z in zs]  # noqa: E731
    a("paper", [round(q, 3) for q in soft((2, 1, 0), 1)] == [0.665, 0.245, 0.09] and [round(q, 3) for q in soft((2, 1, 0), 2)] == [0.506, 0.307, 0.186] and rounds_to(e**2 + e + 1, "11.107") and rounds_to(e + exp(0.5) + 1, "5.367") and rounds_to(exp(0.5), "1.649") and 21000 < exp(10) < 23000, says="0.506,\\ 0.307,\\ 0.186")


@page(S + "logarithms/")
def _(a):
    ln, lg, lb, e = math.log, math.log10, math.log2, math.e
    a("opening", rounds_to(0.5**1.5, "0.354") and rounds_to(0.5**1.4, "0.379") and rounds_to(ln(0.38), "-0.9676") and rounds_to(ln(0.5), "-0.6931") and rounds_to(ln(0.38) / ln(0.5), "1.396") and round(1.396 * 5730, -2) == 8000, says="1.396")
    a("table 1", 2**3 == 8 and 3**4 == 81 and 2**-2 == F(1, 4) and close(4**0.5, 2) and 7**0 == 1, says="| 4 to the what is 2? |")
    a("signs", rounds_to(lg(500), "2.7") and rounds_to(lg(0.002), "-2.7") and lg(10**6) == 6 and lg(10**12) == 12, says="\\log_{10} 0.002 \\approx -2.7")
    a("ln table", [round(ln(y), 3) for y in (1 / e, 0.5, 1, 2, e, 3, 10, 100)] == [-1, -0.693, 0, 0.693, 1, 1.099, 2.303, 4.605], says="| ln y | −1 | −0.693 | 0 | 0.693 | 1 | 1.099 | 2.303 | 4.605 |")
    a("estimates", rounds_to(lg(2), "0.30") and rounds_to(lg(3), "0.48") and rounds_to(10**0.5, "3.16") and rounds_to(lg(4700), "3.672") and rounds_to(10**0.7, "5.0") and 64 < 100 < 128 and rounds_to(e**2, "7.4") and round(e**3) == 20 and rounds_to(ln(10), "2.303") and abs(lb(1000) - 10) < 0.05, says="3.672")
    a("ln small", [round(ln(1 + x), 4) for x in (-0.1, -0.05, 0.05, 0.1)] == [-0.1054, -0.0513, 0.0488, 0.0953] and rounds_to(ln(1.01), "0.00995") and rounds_to(ln(1.5), "0.405") and all(ln(1 + x) < x for x in (-0.1, -0.05, 0.01, 0.05, 0.1, 0.5)) and 0.04 < 1 - ln(1.1) / 0.1 < 0.06, says="| $$\\ln(1 + x)$$ | −0.1054 | −0.0513 | 0.00995 | 0.0488 | 0.0953 | 0.405 |")
    a("rates", rounds_to(ln(1.05), "0.0488") and rounds_to(ln(0.8), "-0.223"), says="\\ln 0.8 \\approx -0.223")
    a("counting", rounds_to(lg(5e22), "22.7") and rounds_to(6.022e23 / 12 / 1e22, "5") and rounds_to(lb(1e6), "20") and rounds_to(lb(1e9), "30") and rounds_to(ln(42 / 40), "0.049") and rounds_to(ln(2), "0.7") and rounds_to(ln(10), "2.3"), says="22.7")
    a("example 1", lb(32) == 5 and close(lg(0.001), -3) and close(ln(27) / ln(9), 1.5) and close(ln(0.25) / ln(8), -2 / 3) and close(9**1.5, 27) and close(8 ** (-2 / 3), 0.25), says="5, −3, $$\\tfrac{3}{2}$$, $$-\\tfrac{2}{3}$$, 5 and $$-\\tfrac{1}{2}$$")
    a("example 2", rounds_to(ln(2.5), "0.9163") and rounds_to(ln(1.035), "0.03440") and rounds_to(ln(2.5) / ln(1.035), "26.6") and rounds_to(ln(2) / ln(1.035), "20.1") and rounds_to(1.035**26.6, "2.497") and rounds_to(40 * 2.497, "99.9"), says="26.6 years")
    a("example 3", rounds_to(ln(1 / 14), "-2.639") and rounds_to(ln(0.8), "-0.2231") and rounds_to(ln(1 / 14) / ln(0.8), "11.83") and rounds_to(5 * ln(1 / 14) / ln(0.8), "59.1") and rounds_to(0.8**11.83, "0.0714") and rounds_to(20 + 70 * 0.8**11.83, "25.0"), says="59.1")

    a(1, 2**5 == 32 and 7**2 == 49 and close(4**1.5, 8) and rounds_to(ln(4), "1.386") and close(2 * 0.693, 1.386), says="\\ln 4 \\approx 1.386")
    a(2, lb(64) == 6 and close(ln(1 / 9) / ln(3), -2) and close(ln(5**0.5) / ln(5), 0.5) and lb(0.125) == -3 and close(ln(8) / ln(16), 0.75) and close(ln(8) / ln(0.5), -3), says="6, −2, 7, $$\\tfrac{1}{2}$$, −3, 3, $$\\tfrac{3}{4}$$ and −3")
    vals = [lg(4700), lb(100), lg(0.03), ln(10), ln(200) / ln(3), lb(1 / 1000)]
    a(3, [math.floor(v) for v in vals] == [3, 6, -2, 2, 4, -10] and [round(v, 2) for v in vals] == [3.67, 6.64, -1.52, 2.30, 4.82, -9.97], says="3.67, 6.64, −1.52, 2.30, 4.82 and −9.97")
    a(4, ln(0.5) < 0 and close(lg(1e-9), -9) and ln(1) == 0 and 0 < lb(1.0001) < 0.001 and rounds_to(lb(1.0001), "0.00014"), says="(a), (b) and (e) do not exist")
    a(5, lb(128) == 7 and close(lg(0.0001), -4) and 3 ** (2 * 2) == 81 and 2**5 == 32 and 4**3 == 64, says="7, −4, 2, 0, 32, 0.01, 1 and 4")
    a(6, rounds_to(lb(1e6), "19.93") and rounds_to(lb(1e9), "29.9") and 2**20 == 1048576 and 2**19 == 524288 and rounds_to(2**30 / 1e9, "1.07") and 1000000 / 20 == 50000, says="20 looks, 30 looks")
    a(7, rounds_to(ln(1.06), "0.05827") and rounds_to(ln(2.5) / ln(1.06), "15.7") and rounds_to(ln(2.5) / 0.06, "15.3") and rounds_to(ln(2.5), "0.92") and rounds_to(1.06**15.7, "2.50") and 8000 * 1.06**15 < 20000 < 8000 * 1.06**16, says="15.7 years")
    n = ln(0.75) / ln(0.5)
    a(8, rounds_to(ln(0.75), "-0.2877") and rounds_to(n, "0.415") and rounds_to(5 / 0.415, "12.0") and rounds_to(0.5 ** (5 / 12), "0.749") and round(600 * 0.749) == 449, says="about 12 hours")
    a(9, rounds_to(ln(1.03), "0.02956") and rounds_to(ln(1.5), "0.4055") and rounds_to(ln(0.8), "-0.2231") and rounds_to(ln(2) / ln(1.03), "23.45") and rounds_to(70 / 3, "23.3") and rounds_to(math.exp(-0.2231), "0.800") and 0.18 < 1 - ln(1.5) / 0.5 < 0.2, says="23.45 years")
    a(10, rounds_to(ln(0.5), "-0.693") and rounds_to(lg(0.5), "-0.301") and lb(0.5) == -1 and rounds_to(1 / lg(2), "3.32") and rounds_to(-0.693 / 2.303, "-0.301") and rounds_to(3.32 * -0.301, "-1.00"), says="base e, base 10 and base 2")
    a(11, rounds_to(lg(2), "0.3010") and rounds_to(lg(5), "0.6990") and rounds_to(lg(8), "0.9031") and 2**100 == 1267650600228229401496703205376 and len(str(2**100)) == 31 and rounds_to(10**0.103, "1.27") and close(100 * 0.30103, 30.103), says="31 digits")
    a(12, all(close(ln(1 / y) / ln(b), -ln(y) / ln(b)) and close(ln(y) / ln(1 / b), -ln(y) / ln(b)) for y in (0.38, 5, 7) for b in (2, 3, 10)) and rounds_to(lb(5), "2.32") and rounds_to(lb(7), "2.81") and close(ln(0.38) / ln(0.5), lb(1 / 0.38)), says="It cannot be decided")
    f = lambda x: lb(x - 3) + 1  # noqa: E731
    inv = lambda x: 2 ** (x - 1) + 3  # noqa: E731
    a(13, f(11) == 4 and f(3.5) == 0 and inv(4) == 11 and inv(0) == 3.5 and f(4) == 1 and all(close(inv(f(x)), x) for x in (3.1, 4, 7, 50)), says="f^{-1}(x) = 2^{x - 1} + 3")
    a("paper", lb(256) == 8 and rounds_to(ln(10**4), "9.210") and rounds_to(ln(10**4) / 0.693, "13.3") and rounds_to(lb(10), "3.32") and rounds_to(lb(1000), "9.97") and 2**10 == 1024, says="13.3")
    a("code", math.floor(lb(1000)) == 9 and len(str(10**6)) == 7 and math.floor(lb(10**6)) + 1 == 20, says="`halvings(n)` is $$\\log_2 n$$ rounded down")


@page(S + "laws-of-logarithms/")
def _(a):
    ln, lg, lb, e = math.log, math.log10, math.log2, math.e
    a("opening", rounds_to(300 * lg(0.03), "-457") and 0.03**300 == 0.0 and 0.03**212 > 0 and 0.03**213 == 0.0, says="10^{-457}")
    a("step 1", 8 * 32 == 256 and 3 + 5 == 8 and rounds_to(lg(4), "0.602") and rounds_to(lg(5), "0.699") and rounds_to(10**1.301, "20") and 512 // 16 == 32, says="1.301")
    a("false laws", rounds_to(lg(20), "1.3") and lg(100) == 2 and lg(1000) / lg(10) == 3 and lg(1000) ** 2 == 9 and 2**3 + 2**5 == 40, says="\\log 20 \\approx 1.3")
    a("exp ln", close(e ** (2 * ln(3)), 9) and close(e ** (-ln(5)), 0.2), says="e^{2 \\ln 3} = 9")
    a("constants", rounds_to(ln(10), "2.303") and rounds_to(1 / ln(10), "0.4343") and rounds_to(lb(10), "3.322") and rounds_to(lg(2), "0.3010") and rounds_to(1 / ln(2), "1.443") and rounds_to(ln(2), "0.6931") and rounds_to(ln(100), "4.605") and rounds_to(ln(5), "1.609") and rounds_to(ln(100) / ln(5), "2.861"), says="| ln to $$\\log_2$$ | 1.443 |")
    a("step 8 table", rounds_to(lg(4), "0.602") and rounds_to(lg(6), "0.778") and rounds_to(lg(8), "0.903") and rounds_to(lg(9), "0.954") and rounds_to(lg(1.5), "0.176") and rounds_to(lg(0.03), "-1.523"), says="0.477 - 0.301 = 0.176")
    a("example 1", close(3 * 0.3010 + 2 * 0.4771, 1.8572) and close(0.4771 - 0.3010, 0.1761) and rounds_to(0.4771 / 2, "0.2386") and close(64 * 0.3010, 19.264) and 2**64 == 18446744073709551616 and len(str(2**64)) == 20 and [round(lg(v), 4) for v in (72, 0.25, 3**0.5, 1.5)] == [1.8573, -0.6021, 0.2386, 0.1761], says="18{,}446{,}744{,}073{,}709{,}551{,}616")
    A, B = (0.2, 0.05, 0.1, 0.5), (0.1, 0.1, 0.1, 0.2)
    pa, pb = math.prod(A), math.prod(B)
    a("example 2", close(pa, 0.0005) and close(pb, 0.0002) and rounds_to(sum(lg(p) for p in A), "-3.301") and rounds_to(sum(lg(p) for p in B), "-3.699") and rounds_to(10**0.398, "2.5") and close(pa / pb, 2.5) and close(300 * -1.523, -456.9) and rounds_to(10**0.1, "1.26"), says="1.3 \\times 10^{-457}")
    gm = (100 * 1000 * 1e6) ** (1 / 3)
    a("example 3", round(gm) == 4642 and rounds_to(11 / 3, "3.667") and (100 + 1000 + 10**6) / 3 == 333700 and 1000 * (100 + 1000 + 10**6) == 1001100000 == 3000 * 333700 and round(3000 * 4642, -5) == 13900000 and round(333700 / 4642) == 72 and (1 + 100) / 2 == 50.5, says="1{,}001{,}100{,}000")

    a(1, [round(v, 3) for v in (0.301 + 0.845, 0.845 - 0.301, 2 * 0.845, 0.477 + 0.845 + 1, -3 * 0.301)] == [1.146, 0.544, 1.69, 2.322, -0.903] and rounds_to(0.845 / 2, "0.423") and all(abs(x - y) < 0.002 for x, y in zip((1.146, 0.544, 1.690, 0.423, 2.322, -0.903), (lg(14), lg(3.5), lg(49), lg(7**0.5), lg(210), lg(1 / 8)))), says="1.146, 0.544, 1.690, 0.423, 2.322 and −0.903")
    x, y = 4.0, 2.0
    a(2, close(lb(8 * x / y), 3 + lb(x) - lb(y)) and close(ln(math.sqrt(x / y)), 0.5 * ln(x) - 0.5 * ln(y)) and close(lg(100 * x**3), 2 + 3 * lg(x)) and close(ln(1 / x**4), -4 * ln(x)) and close(ln(e**2 * x), 2 + ln(x)) and lb(16) == 4, says="2 + 3 \\log_{10} x")
    a(3, close(ln(3) + ln(5), ln(15)) and rounds_to(ln(15), "2.7081") and close(0.5 * ln(16) - ln(2), ln(2)) and close(lb(40) - lb(5), 3) and close(3 * ln(x) + 2, ln(e**2 * x**3)) and close(lg(2) + lg(50), 2), says="$$\\ln 15$$, $$\\log_{10} \\tfrac{x^2}{y}$$, $$\\ln 2$$, 3, $$\\ln\\left(e^2 x^3\\right)$$ and 2")
    a(4, rounds_to(ln(2), "0.693") and close(ln(e**3) ** 2, 9) and close(ln(e**3) / ln(e), 3) and close(ln(e**3 / e), 2) and close(ln(e**2), 2) and close(ln(8) / ln(2), 3) and close(ln(2) / ln(8), 1 / 3) and close(ln(5 / 7), -ln(7 / 5)), says="(b), (e) and (f) are true")
    a(5, rounds_to(ln(10) / ln(2), "3.322") and rounds_to(ln(100) / ln(5), "2.861") and rounds_to(ln(0.5) / ln(3), "-0.631") and rounds_to(4.2 / 2.303, "1.824") and rounds_to(3 * 2.3026, "6.908") and close(16 * 0.3010, 4.816) and 2**16 == 65536, says="3.322, 2.861 and −0.631")
    a(6, rounds_to(lg(0.03), "-1.523") and close(200 * -1.523, -304.6) and rounds_to(10**0.4, "2.5") and rounds_to(323 / 1.523, "212.1") and rounds_to(-1.523 * 212, "-322.9") and rounds_to(-1.523 * 213, "-324.4") and close(1000 * -1.523, -1523), says="213 words")
    fs = (1.30, 0.80, 1.10, 1.25)
    a(7, close(math.prod(fs), 1.43) and (30 - 20 + 10 + 25) / 4 == 11.25 and rounds_to(1.1125**4, "1.532") and rounds_to(1.43**0.25, "1.0935") and [round(ln(f), 4) for f in fs] == [0.2624, -0.2231, 0.0953, 0.2231] and rounds_to(sum(ln(f) for f in fs), "0.3577") and rounds_to(sum(ln(f) for f in fs) / 4, "0.0894") and rounds_to(math.exp(0.0894), "1.0935") and rounds_to(1.0935**4, "1.430") and close(0.8 * 1.25, 1), says="9.35% a year")
    a(8, rounds_to(lb(62), "5.954") and rounds_to(8 * lb(62), "47.6") and rounds_to(lb(7776), "12.925") and rounds_to(4 * lb(7776), "51.7") and round(2**4.1) == 17 and rounds_to(62**8 / 1e14, "2.18") and rounds_to(7776**4 / 1e15, "3.66") and rounds_to(7776**4 / 62**8, "16.7"), says="about 17 times")
    a(9, rounds_to(lb(1e6), "19.93") and rounds_to(lb(1e9), "29.9") and rounds_to(lb(1e12), "39.9") and close(lb(1e6) / 6, lb(10)), says="6 and 19.93")
    a(10, rounds_to(lg(1100), "3.041") and rounds_to(lb(12), "3.585") and rounds_to(lb(12) / lb(4), "1.792") and close(lb(12) / lb(4), ln(12) / ln(4)) and rounds_to(4**1.792, "12.0"), says="3.041 and 1.792")
    chain = math.prod(ln(k + 1) / ln(k) for k in range(2, 8))
    a(11, close(chain, 3) and [round(ln(k + 1) / ln(k), 3) for k in range(2, 8)] == [1.585, 1.262, 1.161, 1.113, 1.086, 1.069], says="\\log_2 8 = 3")
    a(12, close((2 - 0.3010) / 2, 0.8495) and rounds_to((3 * 0.3010 + 0.4771 + 2) / 4, "0.8450") and rounds_to(lg(7), "0.84510") and rounds_to(0.8495 - lg(7), "0.0044") and rounds_to(lg(7) - 0.8450, "0.0001") and rounds_to(50 / 49 - 1, "0.0204") and rounds_to(0.0204 / 2.303, "0.0089") and rounds_to(10**0.8450, "6.998") and rounds_to(10**0.8495, "7.071") and rounds_to(100 * (1 - 2400 / 2401), "0.04"), says="0.8495 and 0.8450")
    a(13, rounds_to(math.exp(-1), "0.3679") and rounds_to(ln(1.3679), "0.3133") and rounds_to(-1000 + ln(1 + math.exp(-1)), "-999.687") and rounds_to(e**5, "148.4") and rounds_to(1 + e**5, "149.4") and rounds_to(2 * e**2.5, "24.4"), says="−999.687")
    a("paper", rounds_to(1 / 0.3010, "3.322") and abs(10 / 3 / lb(10) - 1) < 0.004 and rounds_to(6 * 3.322, "19.9") and 2**20 == 1048576, says="3.32 \\log_{10} M")


@page(S + "exponential-and-logarithmic-equations/")
def _(a):
    ln, lg, lb, e, exp = math.log, math.log10, math.log2, math.e, math.exp
    # the lesson's own numbers
    r0 = 7.2 / 992.8
    k = 1 / 0.704 - 1 / 4.468

    def share(t):
        r = r0 * 2 ** (k * t)
        return 100 * r / (1 + r)

    a("opening", rounds_to(share(1), "1.6") and rounds_to(share(2), "3.7") and close(7.2 / 1000, 0.0072) and 30 + 970 == 1000, says="for $$t = 2$$ as 3.7%")
    co2 = lambda t: 420 + 780 * exp(-t / 15)  # noqa: E731
    a("step 1", rounds_to(180 / 780, "0.2308") and rounds_to(ln(0.2308), "-1.466") and rounds_to(15 * 1.466, "22.0") and rounds_to(co2(22), "599.9") and 3 * 2**4 == 48 and close(ln(3) + 4 * ln(2), ln(48)), says="t \\approx 15 \\cdot 1.466 \\approx 22.0")
    a("step 2", 4**20 == 2**40 and 8**2 == 64 == 4**3 and close(9**-1.5, 1 / 27) and abs(2**40 / 1e12 - 1) < 0.1, says="n = 20")
    x = ln(5) / ln(1.5)
    a("step 3", rounds_to(ln(5), "1.6094") and rounds_to(ln(1.5), "0.4055") and rounds_to(x, "3.969") and rounds_to(5 * 2**3.969, "78.3") and rounds_to(3**3.969, "78.3"), says="\\approx 3.969")
    t = lb(0.03093 / 0.007252) / 1.1966
    a("uranium", rounds_to(1 / 0.704, "1.4205") and rounds_to(1 / 4.468, "0.2238") and rounds_to(k, "1.1966") and rounds_to(r0, "0.007252") and rounds_to(30 / 970, "0.03093") and rounds_to(0.03093 / 0.007252, "4.265") and rounds_to(ln(4.265) / ln(2), "2.093") and rounds_to(2.093 / 1.1966, "1.75") and rounds_to(t, "1.75") and rounds_to(share(1.75), "3.0") and rounds_to(1 / 1.1966, "0.84") and rounds_to(0.0309 / 0.00725, "4.3") and rounds_to(2 * 0.84, "1.7") and rounds_to(share(2), "3.7"), says="1.1966\\,t = \\frac{\\ln 4.265}{\\ln 2} \\approx 2.093")
    chain = lambda v: 5 * (exp(v / 10) + exp(-v / 10))  # noqa: E731
    a("step 4", chain(0) == 10 and close((2.5 + 1.5) / 2, 2) and close((2.5 - 1.5) / 2, 0.5) and 6.25 - 4 == 1.5**2 and rounds_to(ln(2), "0.693") and rounds_to(10 * ln(2), "6.93") and close(chain(10 * ln(2)), 12.5) and close(chain(-10 * ln(2)), 12.5) and close(5**2 - 3 * 5 - 10, 0) and rounds_to(ln(5), "1.609"), says="x = \\ln 5 \\approx 1.609")
    a("step 5", rounds_to(9.4 / 3.1, "3.032") and rounds_to(e**3.032, "20.7") and rounds_to(100 / 20.7, "4.8") and rounds_to(9.4 / 4.4, "2.136") and rounds_to(e**2.136, "8.5") and round(100 * (1 - 1 / e**2.136)) == 88 and round(10**2.5) == 316 and rounds_to(e**3, "20.09") and rounds_to((e**3 + 1) / 2, "10.54") and lb(-2.5 + 3) == -1 and rounds_to(e ** (1 / 3.1), "1.38"), says="e^{3.032} \\approx 20.7")
    a("step 6", 420 - 400 == 20 and 780 * exp(-1000 / 15) > 0 and not (5 < 2), says="e^{-t/15} = -\\frac{20}{780}")
    a("step 7", 8 * (8 - 6) == 16 == (-2) * (-2 - 6) and lb(8) + lb(2) == 4 and rounds_to(e**2, "7.39") and close(ln((-(e**2)) ** 2), 4) and close(ln(4**2 - 8), ln(2 * 4)) and (-2) ** 2 - 8 == 2 * -2, says="(x - 8)(x + 2) = 0")
    demand = lambda v: 50 * 2 ** (v / 2)  # noqa: E731
    cap = lambda v: 400 + 150 * v  # noqa: E731
    a("step 8", [round(demand(v)) for v in (0, 4, 8, 10, 11, 12)] == [50, 200, 800, 1600, 2263, 3200] and [cap(v) for v in (0, 4, 8, 10, 11, 12)] == [400, 1000, 1600, 1900, 2050, 2200] and [round(demand(v)) for v in (10.5, 10.75, 10.625, 10.6875)] == [1903, 2075, 1987, 2030] and [math.floor(cap(v) + 0.5) for v in (10.5, 10.75, 10.625, 10.6875)] == [1975, 2013, 1994, 2003] and demand(10.625) < cap(10.625) and demand(10.6875) > cap(10.6875), says="about 10.6 to 10.7 years")
    fish = lambda v: 12000 / (1 + 29 * exp(-0.6 * v))  # noqa: E731
    a("example 1", close(fish(0), 400) and rounds_to(ln(29), "3.367") and rounds_to(3.367 / 0.6, "5.61") and rounds_to(ln(319), "5.765") and rounds_to(5.765 / 0.6, "9.61") and 11 * 29 == 319 and rounds_to(exp(-3.366), "0.03453") and round(12000 / (1 + 29 * 0.03453)) == 5996 and rounds_to(exp(-5.766), "0.003132") and round(12000 / (1 + 29 * 0.003132)) == 11001, says="t \\approx \\frac{3.367}{0.6} \\approx 5.61")
    a("example 2", (6 - 2) * (6 - 5) == 4 == (1 - 2) * (1 - 5) and lb(6 - 2) + lb(6 - 5) == 2 and (6 + 2) / (6 - 5) == 8 and (2 - 4) * (1 - 2) == 2 == (3 - 4) * (1 - 3) and not any(v > 4 and v < 1 for v in (2, 3)), says="Candidates: 2 and 3")
    lake = lambda v: 20 * (exp(-0.2 * v) - exp(-1.5 * v))  # noqa: E731
    a("example 3", rounds_to(ln(0.25), "-1.386") and rounds_to(-1.386 / 1.3, "-1.07") and rounds_to(exp(0.214), "1.239") and rounds_to(exp(1.605), "4.978") and round(20 * (1.239 - 4.978)) == -75 and close(1.5 / 0.2, 7.5) and [round(lake(v), 2) for v in (0.2, 0.3, 1, 2, 6, 7)] == [4.40, 6.08, 11.91, 12.41, 6.02, 4.93] and rounds_to(exp(-9), "0.0001") and rounds_to(exp(-1.2), "0.301") and rounds_to(ln(4) / 0.2, "6.93") and rounds_to(lake(6.93), "5.00") and [round(lake(v), 2) for v in (0.25, 0.225, 0.2375)] == [5.28, 4.85, 5.07] and round(0.23 * 52) == 12, says="t = \\frac{\\ln 4}{0.2} \\approx 6.93")
    a("mistakes", 3 * 2**2 == 12 and 6**2 == 36 and rounds_to(ln(7) / ln(3), "1.771") and rounds_to(ln(7 / 3), "0.847") and rounds_to(exp(-7.2), "0.00075") and rounds_to(exp(-0.0866 * 80), "0.00098") and round(100 * (1 - exp(-7.2) / exp(-0.0866 * 80))) == 24 and round(100 * (0.09 / 0.0866 - 1)) == 4 and lg(4) + lg(3) == lg(12) or close(lg(4) + lg(3), lg(12)), says="e^{-7.2} \\approx 0.00075")

    a(1, 5 * 3**4 == 405 and rounds_to(ln(10) / 0.4, "5.756") and close(200 * exp(-0.4 * ln(10) / 0.4) + 30, 50) and close(4 ** (2.75 + 1), 8 ** (2 * 2.75 - 3)) and rounds_to(lg(7), "0.8451") and rounds_to((1 + lg(7)) / 2, "0.9225"), says="(a) $$x = 4$$. (b) $$t \\approx 5.76$$. (c) $$x = 2.75$$. (d) $$x \\approx 0.9225$$.")
    xa, tb, xc = ln(3) / ln(1.5), ln(3.5) / ln(1.25), ln(25 / 3) / ln(1.6)
    a(2, rounds_to(xa, "2.7095") and close(2**xa, 3 ** (xa - 1)) and rounds_to(2**2.7095, "6.541") and rounds_to(tb, "5.614") and close(7 * 1.2**tb, 2 * 1.5**tb) and rounds_to(7 * 1.2**5.614, "19.48") and rounds_to(xc, "4.511") and close(5 ** (xc + 2), 3 * 2 ** (3 * xc)) and rounds_to(ln(25 / 3), "2.1203") and rounds_to(ln(1.6), "0.4700") and rounds_to(ln(3.5), "1.2528") and rounds_to(ln(1.25), "0.2231") and round(5 ** (4.511 + 2), -1) == 35560 == round(3 * 2 ** (3 * 4.511), -1), says="(a) $$x \\approx 2.7095$$. (b) $$t \\approx 5.614$$. (c) $$x \\approx 4.511$$.")
    a(3, lg(3 * 33 + 1) == 2 and rounds_to(exp(-1), "0.3679") and rounds_to(4 + exp(-1), "4.368") and lb(8**2) == 6 == lb((-8) ** 2) and rounds_to(e**3 / 2, "10.04") and close(3 * ln(2 * e**3 / 2) + 1, 10), says="(c) $$x = 8$$ or $$x = -8$$")
    a(4, 5 * (5 - 3) == 10 == -2 * (-2 - 3) and close(lg(5) + lg(2), 1) and (2 + 2) / (2 - 1) == 4 and -4 - 1 == 2 * -4 + 3 and 3 * (3 + 6) == 27 == -9 * (-9 + 6), says="(a) $$x = 5$$. (b) $$x = 2$$. (c) No solution. (d) $$x = 3$$.")
    a(5, 9 - 21 + 12 == 0 == 16 - 28 + 12 and rounds_to(ln(3), "1.099") and rounds_to(ln(4), "1.386") and 4**2 - 2 ** (2 + 1) - 8 == 0 and close(2 + 6 / 2, 5) and close(3 + 6 / 3, 5) and (-1) ** 2 + 3 * -1 + 2 == 0 == (-2) ** 2 + 3 * -2 + 2, says="(d) No solution.")
    g = 1.08 / 0.97
    a(6, rounds_to(g, "1.1134") and rounds_to(ln(49), "3.8918") and rounds_to(ln(1.1134), "0.10742") and rounds_to(ln(49) / ln(g), "36.2") and rounds_to(ln(441), "6.0890") and rounds_to(ln(441) / ln(g), "56.7") and rounds_to(ln(2) / ln(g), "6.45") and rounds_to(2 * 1.08**36.2, "32.4") and rounds_to(98 * 0.97**36.2, "32.5") and rounds_to(56.7 - 36.2, "20.5") and 3 * 6.45 < 20.5, says="half after about 36 days, 90% after about 57 days")
    z = lambda p: ln(p / (1 - p))  # noqa: E731
    a(7, z(0.5) == 0 and rounds_to(z(0.9), "2.197") and rounds_to(z(0.99), "4.595") and rounds_to(z(0.999), "6.907") and rounds_to(exp(-2.197), "0.1111") and close(1 / (1 + exp(-z(0.9))), 0.9) and rounds_to(z(0.99) - z(0.9), "2.4") and rounds_to(ln(10), "2.3"), says="The scores are 0, 2.197 and 4.595")
    ER = 50000 / 8.314
    a(8, round(ER) == 6014 and rounds_to(1 / 298, "0.0033557") and rounds_to(1 / 308, "0.0032468") and rounds_to(6014 * 0.0001089, "0.655") and rounds_to(exp(ER * (1 / 298 - 1 / 308)), "1.93") and rounds_to(0.6931 / 6014, "0.0001152") and close(0.0033557 - 0.0001152, 0.0032405) and rounds_to(1 / 0.0032405, "308.6") and rounds_to(1 / (1 / 298 - ln(2) / ER), "308.6") and rounds_to(1 / 277, "0.0036101") and close(0.0036101 - 0.0001152, 0.0034949) and rounds_to(1 / 0.0034949, "286.1") and rounds_to(1 / (1 / 277 - ln(2) / ER) - 277, "9.1") and rounds_to(6014 * (0.0033557 - 0.0032405), "0.693"), says="(a) 1.93 times as fast. (b) At 308.6 K, 10.6 degrees warmer.")
    a(9, 3**2 == 3 + 6 and (-2) ** 2 == -2 + 6 and close(2 * ln(3), ln(9)) and rounds_to(2 * 1.0986, "2.1972") and rounds_to(ln(9), "2.1972"), says="the only solution is $$x = 3$$")
    v = lambda s: 55 * (1 - exp(-s / 5.6))  # noqa: E731
    a(10, rounds_to(ln(11), "2.398") and rounds_to(5.6 * ln(11), "13.43") and rounds_to(v(13.43), "50.0") and rounds_to(exp(-13.43 / 5.6), "0.0909") and rounds_to(5.6 * ln(10), "12.89") and rounds_to(5.6 * ln(100), "25.79") and v(10**6) <= 55, says="(a) after about 13.4 seconds. (b) Never")
    kk = -ln(0.8) / 2
    a(11, rounds_to(-ln(0.8), "0.2231") and rounds_to(kk, "0.1116") and rounds_to(ln(2) / kk, "6.21") and rounds_to(ln(4) / 0.1116, "12.4") and rounds_to(ln(2) / 0.1116, "6.2") and close(0.8**3, 0.512), says="It cannot be decided from what is given")
    n1 = 1e9 / 30
    a(12, rounds_to(n1 / 1e7, "3.3") and rounds_to(lb(3.33e7), "24.99") and rounds_to(1e9 / 24.99 / 1e7, "4.00") and rounds_to(lb(4.00e7), "25.25") and rounds_to(1e9 / 25.25 / 1e7, "3.96") and rounds_to(lb(3.96e7), "25.24") and rounds_to(1e9 / 25.24 / 1e7, "3.96") and rounds_to(lb(3.9e7), "25.22") and rounds_to(3.9e7 * lb(3.9e7) / 1e8, "9.83") and rounds_to(4.0e7 * lb(4.0e7) / 1e9, "1.010") and round(100 * (3.96 - 3.33) / 3.96) == 16 and round(100 * (25.24 - 24.99) / 25.24) == 1, says="about 40 million items")
    a(13, 4**2 == 16 and close(4**-1.5, 1 / 8) and close(8 ** (2 / 3), 4) and rounds_to(e**2, "7.389") and rounds_to(1 / e, "0.368") and 2**2 - 2 - 2 == 0 == (-1) ** 2 + 1 - 2 and lb(math.log(9, 3)) == 1 and close(lb(math.log(math.sqrt(3), 3)), -1) and rounds_to(math.sqrt(3), "1.732"), says="(a) $$x = 4$$ in both. (b) $$x = e^2$$ or $$x = e^{-1}$$. (c) $$x = 9$$, and $$x = \\sqrt{3}$$.")
    a("paper", close(1 - 0.999, 0.001) and rounds_to(ln(0.01), "-4.6052") and rounds_to(ln(0.9), "-0.10536") and rounds_to(ln(0.999), "-0.0010005") and rounds_to(ln(0.01) / ln(0.9), "43.7") and rounds_to(ln(0.01) / ln(0.999), "4602.9") and 0.9**44 <= 0.01 < 0.9**43 and 0.999**4603 <= 0.01 < 0.999**4602 and rounds_to(ln(0.5) / ln(0.999), "692.8"), says="from step 4,603 on")
    a("code", rounds_to(ln(4) / 0.2, "6.9315") and round((6.9315 - 6.9309) * 365 * 24) == 5, says="a difference of five hours in seven years")


@page(S + "power-laws-and-scaling/")
def _(a):
    ln, lg, lb, e, sqrt = math.log, math.log10, math.log2, math.e, math.sqrt
    # the lesson's own numbers
    a("opening", close(0.21 * 2800, 588) and close(0.21 * 200000, 42000) and round(588 * 86400 / 4184, -3) == 12000 and round(80 * 86400 / 4184, -1) == 1650 and round(588 / 80) == 7 and 42000 / 2000 == 21 and close(70 / 0.025, 2800) and close(5000 / 0.025, 200000) and rounds_to(2**0.75, "1.68"), says="Proportion is wrong by a factor of 7")
    a("step 1", [rounds_to(10**0.75, "5.62"), rounds_to(100**0.75, "31.6"), round(1000**0.75) == 178, round(2800**0.75) == 385, round(200000**0.75) == 9457] == [True] * 5 and round(0.21 * 385) == 81 and round(0.21 * 9457, -1) == 1990 and rounds_to(sqrt(2800), "52.92") and rounds_to(sqrt(52.92), "7.275") and round(7.275**3) == 385 and rounds_to(2**0.5, "1.41"), says="0.21 \\cdot 9{,}457 \\approx 1{,}990")
    wire = lambda d: 1.72e-8 / (math.pi * (d / 2 * 1e-3) ** 2) * 1000  # noqa: E731
    a("step 2", rounds_to(wire(0.5), "87.6") and rounds_to(wire(2.0), "5.47") and rounds_to(wire(1.6), "8.55") and rounds_to(5.47 / 87.6, "0.0624") and rounds_to(8.55 / 87.6, "0.0976") and rounds_to(ln(0.0976), "-2.327") and rounds_to(ln(3.2), "1.163") and rounds_to(ln(0.0976) / ln(3.2), "-2.00") and close(87.6 / 4, 21.9) and rounds_to(21.9 / 1.6**2, "8.55") and rounds_to(21.9 / 6.25, "3.50") and close(21.9 / 1e6, 0.0000219), says="c = 21.9")
    A = {1: 3, 2: 12, 3: 27, 4: 48, 6: 108, 8: 192}
    B = {1: 3, 2: 6, 3: 12, 4: 24, 6: 96, 8: 384}
    a("step 3", all(A[x] == 3 * x**2 and B[x] == 1.5 * 2**x for x in A) and [A[2] / A[1], A[3] / A[2], round(A[4] / A[3], 2)] == [4, 2.25, 1.78] and [B[2] / B[1], B[4] / B[2], B[8] / B[4]] == [2, 4, 16] and 2**2 == 2**2 and 4**2 == 2**4 and 6**2 == 36 and 2**6 == 64, says="the factors are 4, 2.25 and 1.78")
    x = 685.08
    a("long run", abs(10 * ln(x) - x * ln(1.1)) < 0.01 and 1e28 < 685**10 < 3e28 and 680**10 > 1.1**680 and 690**10 < 1.1**690, says="x = 685")
    a("step 4", 500 * 500 == 250000 and 10**2 == 100 and 10**3 == 1000 and close(1.5**2, 2.25) and close(1.8 / 1.2, 1.5), says="1.5^2 = 2.25")
    a("step 6", rounds_to(sqrt(2), "1.41") and rounds_to(2 ** (1 / 3), "1.26") and rounds_to(1 / 0.75, "1.333") and rounds_to(2 ** (1 / 0.75), "2.52"), says="2^{1.333} \\approx 2.52")
    a("step 7", [round(100 * (k**3 - 1), 2) for k in (1.01, 1.05, 1.1, 1.5, 2)] == [3.03, 15.76, 33.1, 237.5, 700.0] and round(100 * (1.02**2 - 1)) == 4 and round(100 * (1.02**3 - 1)) == 6 and round(100 * (1 - 1.01**-2)) == 2 and rounds_to(100 * (1.01**0.5 - 1), "0.5"), says="237.5%")
    f = lambda v: 50 * v + 0.02 * v * v  # noqa: E731
    a("step 8", 1.9 < f(2) / f(1) < 2.01 and 3.99 < f(2e6) / f(1e6) < 4, says="y = 50\\,x + 0.02\\,x^2")
    k = 1882.7 / 421.7
    a("example 1", rounds_to(k, "4.4645") and rounds_to(16.689 / 1.769, "9.4341") and rounds_to(ln(9.4341), "2.2443") and rounds_to(ln(4.4645), "1.4962") and rounds_to(ln(9.4341) / ln(4.4645), "1.500") and rounds_to(671.1 / 421.7, "1.5914") and rounds_to(1.5914**1.5, "2.0076") and rounds_to(1.769 * 2.0076, "3.551") and rounds_to(1070.4 / 421.7, "2.5383") and rounds_to(2.5383**1.5, "4.0440") and rounds_to(1.769 * 4.0440, "7.154") and rounds_to(1000 / 421.7, "2.3714") and rounds_to((1000 / 421.7) ** 1.5, "3.6517") and rounds_to(1.769 * 3.6517, "6.46") and rounds_to(10 / 1.769, "5.6529") and rounds_to(5.6529 ** (2 / 3), "3.1733") and round(421.7 * 3.1733) == 1338, says="p = \\frac{\\ln 9.4341}{\\ln 4.4645} \\approx \\frac{2.2443}{1.4962} \\approx 1.500")
    a("example 2", 180 / 30 == 6 and close(2.4 * 216, 518.4) and 60 * 36 == 2160 and close(518.4 / 36, 14.4) and close(14.4 / 2.4, 6) and 10 * 30 == 300, says="2.4 \\cdot 6^3 = 2.4 \\cdot 216 = 518.4")
    rows = (100, 200, 400, 800, 1600, 3200, 6400)
    secs = [f(v) / 1000 for v in rows]
    p0 = ln(10.8 / 5.2) / ln(2)
    a("example 3", secs == [5.2, 10.8, 23.2, 52.8, 131.2, 364.8, 1139.2] and rounds_to(10.8 / 5.2, "2.077") and rounds_to(ln(2.077), "0.7309") and rounds_to(p0, "1.054") and round(1000**1.054, -1) == 1450 and round(5.2 * 1450, -2) == 7500 and [round(secs[i + 1] / secs[i], 2) for i in range(6)] == [2.08, 2.15, 2.28, 2.48, 2.78, 3.12] and [round(lb(secs[i + 1] / secs[i]), 2) for i in range(6)] == [1.05, 1.10, 1.19, 1.31, 1.48, 1.64] and [round(1000 * t / v) for t, v in zip(secs, rows)] == [52, 54, 58, 66, 82, 114, 178] and f(100000) == 2.05e8 and rounds_to(f(100000) / 3.6e6, "56.9") and round(f(100000) / 1000 / (5.2 * 1000**p0)) == 27 and rounds_to(secs[6] / (5.2 * 64**p0), "2.7") and 50 * 2500 == 0.02 * 2500**2 and 0.02 * 200**2 / f(200) < 0.08 and 50 * 3200 == 160000 and 0.02 * 3200**2 == 204800, says="56.9 hours")
    a("mistakes", rounds_to(2.077 / 2, "1.04") and 9 / 3 == 3 and rounds_to(100 * (1.1**3 - 1), "33.1") and 2**-2 == 0.25, says="33.1%")

    a(1, [2**3, 3**2, 0.5**2, round(10**0.5, 2), 2**-1, 4**1.5, 0.1**-2] == [8, 9, 0.25, 3.16, 0.5, 8, 100.00000000000001] or (close(0.1**-2, 100) and close(3**-2, 1 / 9) and 4**1.5 == 8 and round(10**0.5, 2) == 3.16), says="8, 9, $$\\tfrac{1}{4}$$, 3.16, $$\\tfrac{1}{2}$$, $$\\tfrac{1}{9}$$, 8 and 100")
    a(2, close(ln(9) / ln(3), 2) and 3 * 2**2 == 12 and 3 * 6**2 == 108 and rounds_to(ln(0.4), "-0.9163") and rounds_to(ln(6.25), "1.8326") and close(ln(0.4) / ln(6.25), -0.5) and close(20 / sqrt(4), 10) and close(20 / sqrt(25), 4) and close(ln(8) / ln(4), 1.5) and rounds_to(3**1.5, "5.196") and rounds_to(5.2 / 3**1.5, "1.00") and rounds_to(12**1.5, "41.57"), says="(a) $$y = 3x^2$$. (b) $$y = \\tfrac{20}{\\sqrt{x}}$$. (c) $$y \\approx x^{1.5}$$.")
    a(3, [5 * v**2 for v in (1, 2, 4, 8)] == [5, 20, 80, 320] == [5 * 4**v for v in (0, 1, 2, 3)] and [6 * v**2 for v in (1, 2, 3, 6)] == [6, 24, 54, 216] and [2 * v + 1 for v in (1, 2, 4, 8)] == [3, 5, 9, 17] and rounds_to(5 / 3, "1.67") and rounds_to(17 / 9, "1.89"), says="(d) neither")
    a(4, rounds_to(2 ** (1 / 3), "1.26") and rounds_to(2 ** (2 / 3), "1.587") and rounds_to(2**1.5, "2.83") and rounds_to(sqrt(1.587), "1.260") and rounds_to(1.587 * 1.260, "2.00"), says="(a) 9 times and 27 times")
    a(5, close(1.02**2, 1.0404) and rounds_to(1.03**3, "1.0927") and close(0.95**2, 0.9025) and rounds_to(0.95**-2, "1.108") and close(1.6**2, 2.56), says="(a) 4%, exactly 4.04%. (b) 9%, exactly 9.27%. (c) 10% brighter, exactly 10.8%.")
    a(6, 32 / 4 == 8 and rounds_to(8**0.75, "4.76") and close(8**0.75, 2**2.25) and round(20 * 4.76) == 95 and 500 / 4 == 125 and rounds_to(125**0.75, "37.4") and close(125**0.75, 5**2.25) and round(20 * 37.4) == 748 and rounds_to(748 / 500, "1.5") and rounds_to(125**-0.25, "0.299") and rounds_to(5 * 0.299, "1.5") and 2500 / 748 > 3, says="(a) about 95 mg, against 160 mg by weight. (b) about 750 mg, against 2,500 mg.")
    a(7, rounds_to(18 / 14, "1.286") and rounds_to((18 / 14) ** 3, "2.125") and close(2400 * 2.125, 5100) and rounds_to(11 / 14, "0.786") and rounds_to((11 / 14) ** 3, "0.485") and round(2400 * 0.485) == 1164 and rounds_to((11 / 14) ** 2, "0.617") and rounds_to(14 / 11, "1.27") and rounds_to(14 * 1.26, "17.6") and rounds_to(14 * 2 ** (1 / 3), "17.6"), says="At 11 knots the ferry burns 38% less and takes 27% longer")
    kt, kd = 1436 / 92.7, 384400 / 6780
    a(8, rounds_to(kt, "15.49") and rounds_to(15.49 ** (2 / 3), "6.214") and round(6780 * 6.214, -1) == 42130 and rounds_to(kd, "56.70") and rounds_to(56.70**1.5, "426.9") and round(92.7 * 426.9, -1) == 39570 and rounds_to(39570 / 1440, "27.5") and rounds_to(27.5 / 27.3, "1.007") and rounds_to(6.214**1.5, "15.49") and abs(42130 - 6370 - 35800) < 100, says="(a) about 42,130 km from the centre. (b) 27.5 days. (c) 0.7% off")
    d = sqrt(16**2 + 9**2)
    a(9, 55 / 40 == 1.375 and rounds_to(1.375**2, "1.891") and rounds_to(40 * 16 / d, "34.9") and rounds_to(40 * 9 / d, "19.6") and round(40 * 16 / d * 40 * 9 / d) == 684 and rounds_to(55 * 16 / d, "47.9") and rounds_to(55 * 9 / d, "27.0") and round(55 * 16 / d * 55 * 9 / d) == 1293 and rounds_to(1293 / 684, "1.89"), says="the screen has 89% more picture, not 37.5%")
    a(10, 3 * 2**2 == 12 == 3 * 2**2 == 18 * 2 - 24 and 3 * 4**2 == 48 == 3 * 2**4 == 18 * 4 - 24 and (3 * 8**2, 3 * 2**8, 18 * 8 - 24) == (192, 768, 120) and (3 * 6**2, 3 * 2**6, 18 * 6 - 24) == (108, 192, 84) and 768 / 120 > 6, says="It cannot be decided from two points which is right")
    q = 200000**0.25
    a(11, rounds_to(sqrt(200000), "447.2") and rounds_to(sqrt(447.2), "21.15") and round(600 / 21.15) == 28 and round(2.5 * 21.15) == 53 and 60 * 24 * 365 == 525600 and rounds_to(600 * 525600 * 2.5 / 1e8, "7.9") and rounds_to(28.4 * 525600 * 52.9 / 1e8, "7.9") and close(q, 21.147, 3), says="(a) about 28 beats a minute. (b) about 53 years.")
    a(12, rounds_to(2800 ** (2 / 3), "198.7") and rounds_to(0.21 * 198.7, "41.7") and round(200000 ** (2 / 3)) == 3420 and round(0.21 * 3420) == 718 and 2**12 == 4096 and rounds_to(1.3**12, "23.3") and rounds_to(1990 / 718, "2.77") and rounds_to(200000 ** (1 / 12), "2.77") and rounds_to(81 / 41.7, "1.94") and rounds_to(2800 ** (1 / 12), "1.94") and 94 / 4 > 1.3**12, says="(b) A ratio of 4,096 in the masses. (c) A ratio of more than 23")
    seq = [50.0]
    for _ in range(6):
        seq.append(10 * lb(seq[-1]))
    a(13, rounds_to(lb(5), "2.32193") and rounds_to(lb(3), "1.58496") and rounds_to(ln(3), "1.09861") and rounds_to(ln(5), "1.60944") and rounds_to(2.32193 * 1.09861, "2.5509") and rounds_to(1.58496 * 1.60944, "2.5509") and rounds_to(e**2.5509, "12.82") and close(3 ** lb(5), 5 ** lb(3)) and [round(v, 2) for v in seq] == [50, 56.44, 58.19, 58.63, 58.73, 58.76, 58.77] and rounds_to(30**10 / 1e14, "5.9") and rounds_to(2**30 / 1e9, "1.1") and rounds_to(2**100 / 1e30, "1.3") and rounds_to(58.77 * 0.30103, "17.69") and rounds_to(10 * lg(58.77), "17.69") and 3e5 < 30**10 / 2**30 < 7e5 and 1e10 < 2**100 / 100**10 < 2e10, says="The second crossing is at about 59")
    L7 = lb(7)
    a("paper", rounds_to(L7, "2.807") and close(2**L7, 7) and rounds_to(4.7 / 2, "2.35") and rounds_to(3 - 2.807, "0.193") and rounds_to(ln(2.35), "0.8544") and rounds_to(0.8544 / 0.193, "4.43") and round(e**4.43) == 84 and rounds_to(3 - L7, "0.19265") and rounds_to(2.35 ** (1 / (3 - L7)), "84.4") and 4.7 * 84**L7 > 2 * 84**3 and 4.7 * 85**L7 < 2 * 85**3 and rounds_to(2 / 4.7, "0.4255") and rounds_to(1000**0.19265, "3.784") and rounds_to(0.4255 * 3.784, "1.6") and rounds_to(1e6**0.19265, "14.32") and rounds_to(0.4255 * 14.32, "6.1") and 6.1 / 1.6 < 4 and rounds_to(lg(7), "0.845") and rounds_to(ln(7), "1.946"), says="from $$n = 85$$ on")


@page(S + "log-scales/")
def _(a):
    ln, lg, lb, e, sqrt = math.log, math.log10, math.log2, math.e, math.sqrt
    half = lambda t1, y1, t2, y2: (t2 - t1) * lg(2) / lg(y1 / y2)  # noqa: E731
    # the lesson's own numbers
    cost = {"2001-09": 95263072, "2004-10": 18519312, "2007-10": 7147571, "2010-01": 46774, "2011-10": 7743, "2015-10": 1245, "2022-05": 525}
    a("opening", round((cost["2001-09"] - cost["2004-10"]) / 1e6) == 77 and rounds_to(cost["2001-09"] / cost["2004-10"], "5.1") and round(cost["2007-10"] / cost["2010-01"]) == 153, says="one part in 153")
    a("step 1", rounds_to(lg(2), "0.301") and rounds_to(lg(20), "1.301") and round(cost["2001-09"] / cost["2022-05"], -2) == 181500 and rounds_to(lg(cost["2001-09"] / cost["2022-05"]), "5.26"), says="5.26 decades")
    a("step 2", [round(lg(k), 2) for k in range(2, 10)] == [0.30, 0.48, 0.60, 0.70, 0.78, 0.85, 0.90, 0.95] and round(1000 * 10**0.5) == 3162 and rounds_to(sqrt(10), "3.16") and round(1000 * 10**0.3, -2) == 2000 and rounds_to(lg(7.743), "0.89") and rounds_to(lg(1.245), "0.10") and round(1000 + 0.10 * 9000, -2) == 1900 and round(1000 + 0.89 * 9000, -3) == 9000, says="halfway between 1,000 and 10,000")
    yrs = (2007 + 9 / 12 - (2001 + 8 / 12), 2010 - (2007 + 9 / 12), 2022 + 4 / 12 - (2015 + 9 / 12))
    dec = (lg(cost["2001-09"] / cost["2007-10"]), lg(cost["2007-10"] / cost["2010-01"]), lg(cost["2015-10"] / cost["2022-05"]))
    a("step 3 table", [round(y, 2) for y in yrs] == [6.08, 2.25, 6.58] and [round(d, 3) for d in dec] == [1.125, 2.184, 0.375] and [round(d / y, 3) for d, y in zip(dec, yrs)] == [0.185, 0.971, 0.057] and rounds_to(lg(2) / (dec[0] / yrs[0]), "1.63") and rounds_to(lg(2) / (dec[1] / yrs[1]), "0.31") and rounds_to(lg(2) / (dec[2] / yrs[2]), "5.3") and rounds_to(12 * lg(2) / (dec[1] / yrs[1]), "3.7") and rounds_to(cost["2007-10"] / cost["2010-01"], "152.8"), says="which is 3.7 months")
    a("step 3 compare", rounds_to(lg(2) / 2, "0.15") and rounds_to(0.971 / 0.15, "6.5") and dec[0] / yrs[0] > lg(2) / 2 and dec[2] / yrs[2] < lg(2) / 4, says="more than six times as steeply")
    p = lg(7170 / 206) / lg(42195 / 1500)
    a("step 4", 3 * 60 + 26 == 206 and 3600 + 59 * 60 + 30 == 7170 and rounds_to(42195 / 1500, "28.13") and rounds_to(lg(28.13), "1.449") and rounds_to(7170 / 206, "34.81") and rounds_to(lg(34.81), "1.542") and rounds_to(p, "1.064") and rounds_to(1.542 / 1.449, "1.064") and rounds_to(2**1.064, "2.09") and rounds_to(100 * (2**0.064 - 1), "4.5") and rounds_to(10**1.064, "11.6") and rounds_to(206 / 1500**p, "0.086"), says="0.086 seconds")
    ten = 206 * (10000 / 1500) ** 1.064
    a("step 4 test", rounds_to((10000 / 1500) ** 1.064, "7.53") and round(ten) == 1551 and 25 * 60 + 51 == round(ten) and 26 * 60 + 11 == 1571 and rounds_to(100 * (1571 / ten - 1), "1.3"), says="The line misses by 1.3%")
    a("step 5", round(lb(1000)) == 10 and round(lb(10**6)) == 20 and round(lb(10**9)) == 30 and rounds_to(lb(10), "3.32"), says="3.32 steps per decade")
    a("step 6", rounds_to(10**3.5, "3162") and rounds_to(lb(10), "3.32") and rounds_to(ln(10), "2.30") and rounds_to(e, "2.72") and round(10**0.3, 1) == 2.0, says="3 dB is three tenths of a decade")
    a("step 7", rounds_to(10**0.1, "1.26") and round(10 ** (6 / 20), 1) == 2.0 and 50 * 2500 == 0.02 * 2500**2 and 50 - 7 == 43, says="it misses by 26%")
    speeds = [d / t for d, t in ((100, 9.58), (200, 19.19), (400, 43.03), (800, 100.91), (1500, 206.0), (5000, 755.36), (10000, 1571.0), (21097.5, 3411.0), (42195, 7170.0))]
    hundred = 206 * (100 / 1500) ** 1.064
    a("step 8", [round(v, 2) for v in speeds] == [10.44, 10.42, 9.30, 7.93, 7.28, 6.62, 6.37, 6.19, 5.88] and rounds_to(hundred, "11.5") and round(100 * (hundred / 9.58 - 1)) == 21 and rounds_to(lg(hundred / 9.58), "0.08") and round(100 * (1 - speeds[3] / speeds[1])) in (24, 25) and round(100 * (1 - 28.13**-0.064)) == 19 and round(100 * (1 - speeds[8] / speeds[4])) == 19 and lg(speeds[0] / speeds[8]) < 0.25, says="costs only 19% of the speed")
    a("why", rounds_to(0.971 / 12, "0.081"), says="0.081 decades a month")
    # Example 1
    census = {1790: 3.929214, 1820: 9.638453, 1840: 17.069453, 1850: 23.191876, 1860: 31.443321, 1900: 76.212168, 2010: 308.745538, 2020: 331.449281}
    a("example 1", rounds_to(lg(40 / 30), "0.125") and rounds_to(30 * 10**0.02, "31.4") and rounds_to(31.4 / 3.9, "8.05") and rounds_to(census[1860] / census[1790], "8.00") and rounds_to(70 / 3, "23.3") and rounds_to(0.6931 / 23.3, "0.02975") and rounds_to(2 ** (1 / 23.3), "1.0302") and rounds_to(30 / 23.3, "1.288") and rounds_to(2 ** (30 / 23.3), "2.441") and rounds_to(3.93 * 2.441, "9.59") and rounds_to(100 * (1 - 9.59 / census[1820]), "0.5") and rounds_to(50 / 23.3, "2.146") and rounds_to(2 ** (50 / 23.3), "4.426") and rounds_to(3.93 * 4.426, "17.39") and rounds_to(100 * (17.39 / census[1840] - 1), "1.9"), says="doubled every 23.3 years")
    a("example 1 check", rounds_to(lg(8), "0.903") and rounds_to(0.903 / 70, "0.0129") and rounds_to(0.301 / 0.0129, "23.3"), says="0.0129 decades a year")
    # Example 2
    five = 206 * (5000 / 1500) ** 1.064
    halfm = 206 * (21097.5 / 1500) ** 1.064
    a("example 2", rounds_to(ln(5000 / 1500), "1.2040") and rounds_to(1.064 * 1.2040, "1.2811") and rounds_to((5000 / 1500) ** 1.064, "3.600") and rounds_to(five, "741.7") and 12 * 60 + 21.7 == 741.7 and rounds_to(100 * (1 - five / 755.36), "1.8") and rounds_to(21097.5 / 1500, "14.065") and rounds_to(ln(14.065), "2.6437") and rounds_to(1.064 * 2.6437, "2.8129") and rounds_to(14.065**1.064, "16.66") and round(halfm) == 3432 and 57 * 60 + 12 == 3432 and 56 * 60 + 51 == 3411 and rounds_to(100 * (halfm / 3411 - 1), "0.6"), says="The line is 0.6% high")
    hm, fm = 50 * 2.10975**1.06, 50 * 4.2195**1.06
    a("example 2 runner", rounds_to(ln(2.10975), "0.7466") and rounds_to(1.06 * 0.7466, "0.7914") and rounds_to(2.10975**1.06, "2.206") and rounds_to(hm, "110.3") and round((hm - 110) * 60) == 19 and rounds_to(ln(4.2195), "1.4397") and rounds_to(1.06 * 1.4397, "1.5261") and rounds_to(4.2195**1.06, "4.600") and rounds_to(fm, "230.0") and round((fm - 230) * 60) == 1 and rounds_to(2**1.06, "2.085") and rounds_to(110.3 * 2.085, "230.0") and round(50 * 2.10975) == 105 and round(50 * 4.2195) == 211, says="which is 3:50:01")
    # Example 3
    raw = [round(1500 * 2 ** (-t / 2.55)) + 40 for t in (0, 2, 4, 6, 8, 10, 12, 14, 16, 20)]
    net = [r - 40 for r in raw]
    a("example 3 data", raw == [1540, 911, 546, 334, 210, 139, 97, 73, 59, 47] and net == [1500, 871, 506, 294, 170, 99, 57, 33, 19, 7], says="counts minus 40")
    a("example 3 wrong", rounds_to(1540 / 47, "32.77") and rounds_to(lg(32.77), "1.515") and rounds_to(20 * 0.3010 / 1.515, "3.97") and round(100 * (3.97 / 2.55 - 1)) == 56 and rounds_to(1540 / 911, "1.690") and rounds_to(lg(1.690), "0.2279") and rounds_to(2 * 0.3010 / 0.2279, "2.64") and rounds_to(97 / 47, "2.064") and rounds_to(lg(2.064), "0.3147") and rounds_to(8 * 0.3010 / 0.3147, "7.65"), says="The result is 56% too long")
    a("example 3 repair", rounds_to(1500 / 57, "26.32") and rounds_to(lg(26.32), "1.420") and rounds_to(12 * 0.3010 / 1.420, "2.54") and rounds_to(1500 / 170, "8.82") and rounds_to(lg(8.82), "0.9455") and rounds_to(8 * 0.3010 / 0.9455, "2.55") and rounds_to(half(0, 1500, 12, 57), "2.54"), says="the half-life is about 2.5 minutes")
    # problems
    a(1, [round(lg(k), 2) for k in (2, 5, 8)] == [0.30, 0.70, 0.90] and [round(100 * 10**f) for f in (0.25, 0.5, 0.75)] == [178, 316, 562] and round(1000 * 10 ** (26 / 40), -1) == 4470 and close(40 * lg(300 / 3), 80) and close(40 * lg(50 / 0.5), 80) and rounds_to(316 / 178, "1.78") and rounds_to(562 / 316, "1.78") and rounds_to(10**0.25, "1.78"), says="(b) 178, 316, 562")
    a(2, 12800 / 200 == 2**6 and close(200 * 2**6, 12800) and round(500 * 10**0.5) == 1581 and rounds_to(0.301 * 4, "1.20") and rounds_to(10**-2.5, "0.003162") and rounds_to(1581 * 10**-2.5, "5.0") and close(1581 * 10 ** (-2 / 4), 500, 0.001), says="halving every 1.20 units")
    a(3, close(lg(30000 / 3) / lg(200 / 2), 2) and close(0.75 * 2**2, 3) and close(0.75 * 200**2, 30000) and close(lg(0.8 / 80) / lg(1000 / 10), -1) and close(800 / 10, 80) and close(800 / 1000, 0.8) and close(lg(50 / 5) / lg(100), 0.5) and close(5 * sqrt(100), 50), says="$$y = 0.75\\,x^2$$")
    a(4, [3 * x + 4 for x in (1, 2, 3, 4, 5)] == [7, 10, 13, 16, 19] and [3 + 2 * lb(x) for x in (1, 2, 4, 8, 16)] == [3, 5, 7, 9, 11] and [80 * 2 ** (-x / 3) for x in (0, 3, 6, 9)] == [80, 40, 20, 10] and [2 * x**2 for x in (1, 3, 9, 27)] == [2, 18, 162, 1458] and [x * x + x for x in (1, 2, 3, 4)] == [2, 6, 12, 20] and rounds_to(20 / 12, "1.67") and 4**2 + 4 == 20 and rounds_to(20 / 6, "3.33"), says="E is straight on none")
    a(5, round(10**3.5) == 3162 and round(2**7.5) == 181 and rounds_to(e**4.6, "99.5") and close((2.6 - 4.6) / 10, -0.2) and rounds_to(ln(2) / 0.2, "3.47") and close(10**3, 1000) and rounds_to(10**0.3, "2.0") and rounds_to(e**-2, "0.1353") and rounds_to(99.5 * e**-2, "13.5") and rounds_to(e**2.6, "13.5"), says="half-life 3.47 hours")
    a(6, rounds_to(10**2.8, "631") and close(2.8 / 14, 0.2) and rounds_to(0.301 / 0.2, "1.5") and round(10**3.8, -1) == 6310 and round(10**5.2, -2) == 158500 and round(10**2.4) == 251 and round((10**5.2 + 10**2.4) / 2, -2) == 79400 and rounds_to(lg(50), "1.70") and close((5.2 - 1.70) / 0.2, 17.5) and rounds_to(14 / 1.505, "9.3") and round(2**9.3, -1) == 630 and round(sqrt(158500 * 251), -1) == 6310, says="after 17.5 days")
    f1900, f2020 = 3.93 * 2 ** (110 / 23.3), 3.93 * 2 ** (230 / 23.3)
    a(7, rounds_to(110 / 23.3, "4.721") and rounds_to(2 ** (110 / 23.3), "26.4") and round(f1900) == 104 and round(100 * (f1900 / 76.2 - 1)) == 36 and rounds_to(230 / 23.3, "9.871") and round(2 ** (230 / 23.3)) == 937 and round(f2020, -1) == 3680 and round(f2020 / 331.4) == 11 and rounds_to(331.4 / 308.7, "1.0735") and rounds_to(lg(1.0735), "0.0308") and rounds_to(1.0735**0.1, "1.0071") and round(10 * 0.3010 / 0.0308) == 98 and rounds_to(8.25 / 10, "0.83") and rounds_to(22.7 / 10, "2.27") and rounds_to(31.44 - 8.25, "23.19") and rounds_to(31.44 / 23.19, "1.356") and rounds_to(100 * (1.356**0.1 - 1), "3.1") and 3.1 / 0.71 > 4 and 0.2 < 0.71 / 3.1 < 0.27 and round(3.93 * 1024, -3) == 4000 and rounds_to(census[2020] - census[2010], "22.7") and rounds_to(census[1860] - census[1850], "8.25"), says="doubling in about 98 years")
    a(8, close(20 * lg(0.1), -20) and rounds_to(10 ** (-26 / 20), "0.050") and rounds_to(20 * lg(0.25), "-12.0") and rounds_to(20 * lg(0.5), "-6.02") and rounds_to(3.32 * 6.02, "20") and close(20 * lg(0.01), -40) and rounds_to(10 ** (-6 / 20), "0.50"), says="−26 dB at 20 kHz")
    a(9, close(lg(0.0005 / 0.05) / lg(10**6 / 100), -0.5) and close(0.05 * sqrt(100), 0.5) and close((0.5 / 0.0001) ** 2, 25e6) and close(0.1 ** (1 / -0.5), 100) and close(0.5 / sqrt(10**6), 0.0005) and 25 * 2 == 50, says="(b) 25 million")
    a(10, 60 / 30 == 2 and 30 / 10 == 3 and close(2 * 100**1.5, 2000) and close(2 * 100**0.5, 20) and close(lg(2000 / 2) / lg(1000 / 10), 1.5), says="the exponent is 1.5")
    a(11, close((4 - 1) / (6 - 2), 0.75) and close(1 - 0.75 * 2, -0.5) and rounds_to(10**-0.5, "0.316") and rounds_to(e**-0.5, "0.607") and rounds_to(e**2, "7.4") and rounds_to(10**0.3, "2.0") and rounds_to(e**0.3, "1.35") and rounds_to(0.3 * ln(10), "0.69"), says="Cannot be decided: 0.316 or 0.607")
    rate = lambda t: 900 * 2 ** (-t / 24.6) + 300 * 2 ** (-t / 143)  # noqa: E731
    slow = [round(300 * 2 ** (-t / 143), 1) for t in (0, 20, 40, 60, 80)]
    a(12, [round(rate(t), 1) for t in (0, 20, 40, 60, 80, 300, 400, 500, 600)] == [1200.0, 784.6, 538.7, 390.3, 298.0, 70.3, 43.2, 26.6, 16.4] and rounds_to(1200 / 784.6, "1.529") and rounds_to(lg(1.529), "0.1844") and rounds_to(20 * 0.3010 / 0.1844, "32.6") and rounds_to(26.6 / 16.4, "1.622") and rounds_to(lg(1.622), "0.2101") and round(100 * 0.3010 / 0.2101) == 143 and rounds_to(70.3 / 16.4, "4.287") and rounds_to(lg(4.287), "0.6322") and round(300 * 0.3010 / 0.6322) == 143 and rounds_to(2 ** (300 / 143), "4.28") and round(70.3 * 4.28) == 301 and slow == [300.0, 272.3, 247.1, 224.3, 203.6] and [round(m - s, 1) for m, s in zip((1200, 784.6, 538.7, 390.3, 298.0), slow)] == [900.0, 512.3, 291.6, 166.0, 94.4] and rounds_to(900 / 94.4, "9.53") and rounds_to(lg(9.53), "0.9791") and rounds_to(80 * 0.3010 / 0.9791, "24.6") and rounds_to(900 / 291.6, "3.086") and rounds_to(lg(3.086), "0.4894") and rounds_to(40 * 0.3010 / 0.4894, "24.6") and rounds_to(60 / 24.6, "2.439") and rounds_to(60 / 143, "0.4196") and rounds_to(900 * 2**-2.439, "166.0") and rounds_to(300 * 2**-0.4196, "224.3") and 143 / 32.6 > 4, says="(c) 24.6 seconds")
    a(13, rounds_to(lb(10**3), "9.966") and rounds_to(lb(10**6), "19.93") and rounds_to(lg(2000), "3.301") and rounds_to(lg(2000) / 3, "1.100") and rounds_to(lg(2e6) / 6, "1.050") and rounds_to(9.966 / 10**0.3, "4.995") and rounds_to(4.995 * 10**13.2 / 1e13, "7.92") and rounds_to(lb(10**12), "39.86") and rounds_to(10**12 * 39.86 / 1e13, "3.99") and rounds_to(7.92 / 3.99, "2.0") and rounds_to(1 + 0.301 / 3, "1.100") and rounds_to(1 + 0.301 / 6, "1.050"), says="By a factor of 2 at")
    # In a paper: Kaplan and others 2020, equation (1.1)
    loss = lambda n: (8.8e13 / n) ** 0.076  # noqa: E731
    a("paper", close(6 * 0.076, 0.456) and rounds_to(10**0.456, "2.86") and rounds_to(ln(8.8e7), "18.29") and rounds_to(0.076 * 18.29, "1.390") and rounds_to(loss(1e6), "4.02") and rounds_to(ln(8.8e4), "11.39") and rounds_to(0.076 * 11.39, "0.866") and rounds_to(loss(1e9), "2.38") and rounds_to(1000**0.076, "1.69") and rounds_to(3 * 0.076, "0.228") and rounds_to(4.02 / 1.69, "2.38") and rounds_to(1 / 0.076, "13.16") and round(2 ** (1 / 0.076), -2) == 9100 and 3.9 < lg(2 ** (1 / 0.076)) < 4 and lg(5.6 / 2.4) < 0.5, says="almost four decades")
    # In code
    a("code", rounds_to(half(2001 + 8 / 12, 95263072, 2007 + 9 / 12, 7147571), "1.63") and rounds_to(half(2007 + 9 / 12, 7147571, 2010, 46774), "0.31") and rounds_to(half(2015 + 9 / 12, 1245, 2022 + 4 / 12, 525), "5.28") and rounds_to(lg(19.19 / 9.58) / lg(2), "1.002"), says="[1.63, 0.31, 5.28]")


@page(S + "mixed-practice/")
def _(a):
    ln, lg, lb, e, sqrt = math.log, math.log10, math.log2, math.e, math.sqrt
    a(1, round(24000 * 0.85**3) == 14739 and rounds_to(0.85**3, "0.614125") and rounds_to(ln(0.5), "-0.6931") and rounds_to(ln(0.85), "-0.1625") and rounds_to(ln(0.5) / ln(0.85), "4.27") and rounds_to(3 * 4.27, "12.8") and rounds_to(ln(0.125) / ln(0.85), "12.8") and rounds_to(100 / 15, "6.67") and rounds_to(0.85**6.67, "0.338") and round(24000 * 0.85**6.67, -2) == 8100 and 24000 * 0.85 == 20400 and round(24000 * 0.85**2) == 17340 and 20400 - 17340 == 3060 and 24000 * 0.15 == 3600, says="(b) About 4.3 years")
    a(2, close(lb(48) - lb(3), 4) and close(lg(25) + lg(4), 2) and close(ln(e**3 * sqrt(e)), 3.5) and close(math.log(32, 8), 5 / 3) and close(2 ** (lb(5) + 3), 40) and close(e ** (-2 * ln(3)), 1 / 9) and close(lg(2 + 2), lg(2) + lg(2)) and not close(lg(1 + 1), lg(1) + lg(1)) and rounds_to(e**-2.197, "0.111"), says="(d) $$\\tfrac53$$")
    a(3, close(26 / 20, 1.3) and close(1.3**2, 1.69) and close(250 * 1.69, 422.5) and rounds_to(3 * 1.69, "5.1") and close(1.3**3, 2.197) and round(250 * 2.197) == 549 and round(math.pi * 100) == 314 and round(math.pi * 169) == 531 and rounds_to(531 / 314, "1.69"), says="About 420 g of flour and 5 eggs")
    a(4, rounds_to(e**0.18, "1.1972") and rounds_to(e**0.9, "2.4596") and round(5000 * e**0.9) == 12298 and rounds_to(1.19**5, "2.3864") and round(5000 * 1.19**5) == 11932 and 12298 - 11932 == 366 and rounds_to(ln(1.19), "0.1740") and e**0.18 > 1.19, says="(c) 19.72%")
    a(5, close(lg(200000 / 2000), 2) and rounds_to(0.301 / 0.1, "3.0") and rounds_to(lg(500), "2.699") and round(10 * lg(500)) == 27 and rounds_to(10**0.1, "1.259") and round(2000 * 0.259, -1) == 520 and round(200000 * 0.259, -2) == 51800 and close(2000 * 10**2, 200000) and rounds_to(lb(5), "2.32") and round(20 + 3 * lb(5)) == 27, says="(d) After about 27 months")
    a(6, close(10 ** (1.5 * 2), 1000) and rounds_to(10**1.5, "31.6") and rounds_to(10**0.3, "2.0") and rounds_to(lg(5), "0.699") and rounds_to(0.699 / 1.5, "0.47") and close(6.2 + 0.47, 6.67) and round(10**4.5, -2) == 31600 and rounds_to(10 ** (1.5 * 0.47), "5.07") and round(31.6**3, -2) == 31600, says="(c) About 6.7")
    x7 = ln(3) / ln(1.8)
    a(7, rounds_to(ln(3), "1.0986") and rounds_to(ln(1.8), "0.5878") and rounds_to(x7, "1.869") and close(3 ** (2 * x7 - 1), 5**x7) and rounds_to(5**1.869, "20.25") and rounds_to(2 * 1.869 - 1, "2.738") and 9 * (9 - 8) == 9 and (-1) * (-1 - 8) == 9 and close(math.log(9, 3) + math.log(1, 3), 2) and rounds_to(ln(4), "1.386") and rounds_to(ln(3), "1.099") and 9 - 21 + 12 == 0 and 16 - 28 + 12 == 0 and close((11 / 9 + 1) / (11 / 9 - 1), 10) and rounds_to(11 / 9, "1.222") and rounds_to(e**-4, "0.0183"), says="(b) $$x = 9$$")
    a(8, rounds_to(ln(1.03), "0.02956") and rounds_to(0.6931 / 0.02956, "23.4") and rounds_to(70 / 3, "23.3") and rounds_to(1.03**33, "2.65") and round(100 * (1.03**33 - 1)) == 165 and 3 * 33 == 99 and rounds_to(0.6931 / 33, "0.0210") and rounds_to(2 ** (1 / 33), "1.0212") and rounds_to(33 / 23.4, "1.41") and rounds_to(2**1.41, "2.66"), says="(b) About 23.4 years")
    a(9, close(7.1 / 5.0, 1.42) and rounds_to(10.0 / 7.1, "1.41") and close(14.1 / 10.0, 1.41) and rounds_to(sqrt(2), "1.41") and close(lb(sqrt(2)), 0.5) and [round(5 * sqrt(t), 1) for t in (1, 2, 4, 8)] == [5.0, 7.1, 10.0, 14.1] and [round(5 * 2 ** (t / 4), 1) for t in (0, 2, 4, 6)] == [5.0, 7.1, 10.0, 14.1] and close(5 * sqrt(16), 20) and close(5 * 2**4, 80), says="(b) 20 and 80")
    press = lambda h: 101.3 * e ** (-h / 8400)  # noqa: E731
    a(10, rounds_to(2240 / 8400, "0.2667") and rounds_to(e**-0.2667, "0.766") and rounds_to(press(2240), "77.6") and rounds_to(8849 / 8400, "1.0535") and rounds_to(e**-1.0535, "0.349") and rounds_to(press(8849), "35.3") and round(8400 * ln(2), -1) == 5820 and rounds_to(ln(101.3 / 75), "0.3006") and round(8400 * ln(101.3 / 75), -1) == 2530 and rounds_to(100 / 8400, "0.0119") and rounds_to(1 - e ** (-100 / 8400), "0.0118") and rounds_to(8849 / 5820, "1.52") and rounds_to(0.5**1.52, "0.349"), says="(b) About 5,820 m")
    a(11, close(10**1, 10) and close(10**2, 100) and close(10**3, 1000), says="Ben: $$y = 10^x$$")
    a(12, rounds_to(2 ** (7 / 12), "1.4983") and rounds_to(440 * 2 ** (7 / 12), "659.3") and rounds_to(1.4983 / 1.5, "0.9989") and rounds_to(100 * (1 - 2 ** (7 / 12) / 1.5), "0.11") and rounds_to(1000 / 440, "2.2727") and rounds_to(lb(1000 / 440), "1.1844") and rounds_to(12 * lb(1000 / 440), "14.2") and rounds_to(440 * 2 ** (14 / 12), "987.8") and rounds_to(440 * 2 ** (15 / 12), "1046.5") and rounds_to(2**7.25, "152.2") and round(27.5 * 2**7.25) == 4186 and close(87 / 12, 7.25) and rounds_to(lg(152.2), "2.18") and rounds_to(7.25 / 3.32, "2.18") and abs(1000 - 987.8) < abs(1046.5 - 1000), says="(c) 14 keys")
    r = 11 / 18
    a(13, 22 - 4 == 18 and 15 - 4 == 11 and rounds_to(r, "0.611") and rounds_to(ln(r), "-0.4925") and rounds_to(ln(4 / 18), "-1.5041") and rounds_to(30 * ln(4 / 18) / ln(r), "91.6") and rounds_to(ln(0.5 / 18), "-3.5835") and round(30 * ln(0.5 / 18) / ln(r)) == 218 and rounds_to(18 * 0.611**2, "6.7") and rounds_to(18 * 0.611**3, "4.1") and 4 < 30 * ln(0.25 / 18) / ln(r) / 60 < 4.5 and 218 / 60 > 3.5, says="(a) After about 92 minutes")
    a(14, rounds_to(10**2.8, "631") and close((0.001 + 0.00001) / 2, 0.000505) and rounds_to(-lg(0.000505), "3.30") and rounds_to(lg(2), "0.30") and close(0.000505 / 0.0001, 5.05) and 10 - 1 == 9, says="(b) pH 3.3")
    a(15, close(0.8**4, 0.4096) and rounds_to(0.5**0.25, "0.841") and rounds_to(100 * (1 - 0.5**0.25), "15.9") and rounds_to(2**0.25, "1.189") and rounds_to(100 * (2**0.25 - 1), "18.9") and rounds_to(1.01**4, "1.0406") and rounds_to(0.841 * 1.189, "1.000") and close(0.64**2, 0.4096), says="(b) By about 16%")
    a(16, 5 * (5 - 3) == 10 and (-2) * (-2 - 3) == 10 and close(lg(5) + lg(2), 1) and close(6.5 * 3.5, 22.75) and rounds_to(lg(22.75), "1.357") and 2 * 6.5 - 3 == 10, says="The solution is $$x = 5$$")
    b17 = 12.5 ** (1 / 34)
    a(17, close(150000 / 12000, 12.5) and rounds_to(ln(12.5), "2.5257") and rounds_to(2.5257 / 34, "0.07429") and rounds_to(b17, "1.0771") and rounds_to(1000000 / 150000, "6.667") and rounds_to(ln(6.667), "1.897") and rounds_to(1.897 / 0.07429, "25.5") and close((150000 - 12000) / 12000, 11.5) and rounds_to(1150 / 34, "33.8") and 12000 * 1.34**34 > 250e6 and rounds_to(34 * 0.07429, "2.526") and rounds_to(e**2.526, "12.5"), says="(a) About 7.7% a year")
    a(18, rounds_to(63 * 0.30103, "18.9649") and rounds_to(10**0.9649, "9.22") and rounds_to(2**63 / 1e18, "9.22") and len(str(2**63)) == 19 and rounds_to(2**64 / 1e19, "1.845") and rounds_to(2**64 / 25 / 1e17, "7.38") and round(7.38e11 / 8e8, -1) == 920 and close(8e8 * 1e6 * 25, 2e16) and rounds_to(1 + 16 * 3.3219, "54.15") and 2**55 > 2e16 > 2**54 and rounds_to(2**55 / 1e16, "3.6") and rounds_to(2**54 / 1e16, "1.8") and round(2**64 / 2e16, -1) == 920 and 2 * 2**63 > 2**64 - 1, says="(d) Square 56")
    a(19, rounds_to(10 * lg(2e8), "83.0") and close(10 * lg(10e8), 90) and rounds_to(10 * lg(1e8 + 1e7), "80.4") and rounds_to(10 * lg(5e8), "87.0") and rounds_to(10 * lg(2), "3.0") and rounds_to(10 * lg(1.1), "0.4"), says="(a) 83 dB, not 160")
    a(20, 14000 / 10 == 1400 and 14000 / 500 == 28 and 14000 / 35 == 400 and rounds_to(ln(500), "6.2146") and rounds_to(1.1 * 6.2146, "6.836") and round(500**1.1) == 931 and round(14000 / 931) == 15 and rounds_to(500**0.1, "1.86") and round(28 / 1.86) == 15, says="(b) Rank 400")
    bill = lambda t: 1000 * 1.05**t  # noqa: E731
    budget = lambda t: 3000 + 200 * t  # noqa: E731
    a(21, [round(bill(t)) for t in (40, 50, 52, 53, 54, 60)] == [7040, 11467, 12643, 13275, 13939, 18679] and [budget(t) for t in (40, 50, 52, 53, 54, 60)] == [11000, 13000, 13400, 13600, 13800, 15000] and all(bill(t) < budget(t) for t in range(54)) and all(bill(t) > budget(t) for t in range(54, 400)) and rounds_to(ln(2) / ln(1.05), "14.2") and 3.5 < lb(14) < 4 and round(lb(13.9) * 14.2) == 54, says="(b) In month 54")
    a(22, close(500 * 2 ** (30 / 3), 8000 * 2 ** (30 / 5)) and 500 * 2**10 == 512000 and 8000 * 2**6 == 512000 and close(30 / 3 - 30 / 5, 4) and rounds_to(2**1.6, "3.03") and close(2 * 12 / 15, 1.6) and close((500 * 2 ** (42 / 3)) / (8000 * 2 ** (42 / 5)), 2**1.6), says="(a) After 30 months")
    prod = 1.0
    for k in range(2, 16):
        prod *= math.log(k + 1, k)
    a(23, close(prod, 4) and len(range(2, 16)) == 14 and rounds_to(lb(3), "1.585") and rounds_to(math.log(4, 3), "1.262") and rounds_to(1.585 * 1.262, "2.000"), says="(b) 4")
    h = lambda k: 2 * 0.75**k  # noqa: E731
    a(24, rounds_to(ln(0.005), "-5.298") and rounds_to(ln(0.75), "-0.2877") and rounds_to(ln(0.005) / ln(0.75), "18.4") and h(18) > 0.01 > h(19) and rounds_to(h(18), "0.0113") and rounds_to(h(19), "0.0085") and rounds_to(lg(0.75), "-0.125") and rounds_to(0.75**8, "0.100") and rounds_to(sqrt(0.75), "0.866") and rounds_to(ln(0.5) / ln(0.866), "4.8") and rounds_to(ln(0.5) / ln(0.75), "2.4"), says="(b) After the 19th bounce")


@page(S + "paper-lab/")
def _(a):
    ln, lg, lb, e = math.log, math.log10, math.log2, math.e

    def lemma2(nodes, r=-0.81):
        return nodes * (1 - nodes ** -(r + 1)) / (2 * (r + 1))

    def effd(nodes, edges, h=4.71):
        return (nodes**2 / (nodes + 2 * edges)) ** (1 / h)

    # Moore 1965
    a(1, [round(2**v) for v in (0, 2.8, 4.2, 4.9, 6.0)] == [1, 7, 18, 30, 64] and rounds_to(2**0.2, "1.149") and rounds_to(16 * 1.149, "18.4") and rounds_to(ln(50), "3.912") and rounds_to(lb(50), "5.64") and rounds_to(lb(1000), "9.97") and rounds_to(lb(65000), "15.99") and 2**16 == 65536 and rounds_to(64 / 65536 * 16, "0.016") and rounds_to(64 / 65536 * 160, "0.16"), says="(d) 0.16 mm")
    a(2, [round(2 ** (rise / years), 2) for rise, years in ((2.8, 3), (1.4, 1), (0.7, 1), (1.1, 1))] == [1.91, 2.64, 1.62, 2.14] and rounds_to(2.8 / 3, "0.93") and close(4.2 - 2.8, 1.4) and close(4.9 - 4.2, 0.7) and close(6.0 - 4.9, 1.1) and rounds_to(lb(10), "3.32") and rounds_to(3 * lb(10), "9.97") and 2**10 == 1024, says="(d) 3.32 years and 9.97 years")
    a(3, 64 * 2**10 == 65536 and 50 * 2**10 == 51200 and rounds_to(100 * (1 - 65000 / 65536), "0.8") and round(100 * (65000 / 51200 - 1)) == 27 and close(64 / 50, 1.28) and rounds_to(65000 / 51200, "1.27"), says="(b) 51,200")
    a(4, close(1 / 0.002, 500) and 500**2 == 250000 and close(65000 / 250000, 0.26) and rounds_to(1 / math.sqrt(2), "0.707") and round(100 * (1 - 1 / math.sqrt(2))) == 29 and 2**26 // 2**16 == 1024 and math.isqrt(1024) == 32 and close(2 / 32, 0.0625) and close(0.002 * 25.4, 0.0508) and rounds_to(50.8 / 32, "1.6") and close(1 / 0.0000625, 16000) and 16000**2 == 256_000_000 and rounds_to(65536 / 250000, "0.262") and rounds_to(65536 / 250000 * 256, "67.1") and 2**26 == 67_108_864, says="(c) 0.0625 mil, about 1.6 micrometres")
    a(5, rounds_to(lg(350), "2.544") and rounds_to(lg(1100), "3.041") and rounds_to(lg(3), "0.477") and rounds_to((2.544 - 3.041) / (1 - 0.477), "-0.95") and rounds_to(math.sqrt(10 * 100), "32") and round(600 / 32) == 19 and rounds_to(lg(600 / 32), "1.27") and 50 * 600 == 30000 and 1000 * 32 == 32000 and close(1100 * 3 / 10, 330), says="(d) 30,000 and 32,000")
    a(6, rounds_to(lb(11), "3.46") and rounds_to(lb(50), "5.64") and rounds_to(lb(1000), "9.97") and close(3.46 - 2.8, 0.66) and close(5.64 - 6.0, -0.36) and close(9.97 - 11, -1.03) and rounds_to(2**0.66, "1.6") and rounds_to(2**0.36, "1.28") and rounds_to(2**1.03, "2.0") and rounds_to(lb(50 / 11), "2.18") and rounds_to(3 / lb(50 / 11), "1.37") and rounds_to(lb(20), "4.32") and rounds_to(5 / lb(20), "1.16") and 50 * 20 * 20 == 20000 and rounds_to(65000 / 20000, "3.3") and rounds_to(10 / 1.16, "8.6") and round(2**8.6, -1) == 390 and 50 * 390 == 19500, says="(d) 20,000, against 65,000 from the line")
    a(7, 64 * 2**10 == 65536 and round(64 * 2 ** (10 / 1.16), -3) == 25000 and 64 * 2**5 == 2048 and rounds_to(10 / 1.16, "8.6") and rounds_to(1.6e10 / 2300 / 1e6, "6.96") and rounds_to(ln(6.96e6), "15.76") and rounds_to(lb(1.6e10 / 2300), "22.7") and 2020 - 1971 == 49 and rounds_to(49 / 22.7, "2.2") and 2020 - 1959 == 61 and sig(2**61, 2) == 2.3e18 and sig(2**61 / 1.6e10, 2) == 1.4e8 and rounds_to(lb(1.6e10), "33.9") and 61 - 34 == 27 and rounds_to(2**27 / 1e8, "1.34") and rounds_to(2**22.7 / 1e6, "6.8"), says="which is 27 doublings")

    # Faloutsos, Faloutsos and Faloutsos 1999
    snaps = ((3015, 5156, 590, 6.34763, -0.811392), (3530, 6432, 745, 6.62082, -0.821274), (4389, 8256, 979, 6.16576, -0.74496))
    a(8, [round(2 * ed / nd, 3) for nd, ed, *_ in snaps] == [3.42, 3.644, 3.762] and rounds_to(4389 / 3015, "1.456") and rounds_to(ln(4389 / 3015), "0.3755") and rounds_to(ln(4389 / 3015) / 13, "0.02888") and rounds_to(e**0.02888, "1.0293") and round(ln(2) / 0.02888) == 24 and 4389 - 3015 == 1374 and rounds_to(1374 / 13, "105.7") and round(3015 + 5 * 1374 / 13) == 3543 and rounds_to(1.0293**5, "1.1553") and round(3015 * 1.1553) == 3483 and 3543 - 3530 == 13 and 3530 - 3483 == 47 and 4389 + 3 * 1374 == 8511 and rounds_to(1.45**3, "3.0486") and round(4389 * 1.45**3) == 13380 and rounds_to(13380 / 8511, "1.57") and rounds_to(2 ** (13 / 24), "1.456"), says="(e) 8,511 and 13,380")
    line = lambda k, r: e ** snaps[k][3] * r ** snaps[k][4]  # noqa: E731
    a(9, rounds_to(e**6.34763, "571.1") and rounds_to(10**-0.8114, "0.1544") and round(line(0, 10)) == 88 and rounds_to(line(0, 100), "13.6") and rounds_to(line(0, 1000), "2.1") and rounds_to(e**6.62082, "750.6") and rounds_to(e**6.16576, "476.2") and round(100 * (1 - 571 / 590)) == 3 and round(100 * (751 / 745 - 1)) == 1 and rounds_to(979 / line(2, 1), "2.06") and rounds_to(lg(2.06), "0.31") and rounds_to(lg(3015), "3.4793") and rounds_to(0.811392 * 3.4793, "2.8231") and rounds_to(10**-2.8231 * 1000, "1.503") and rounds_to(line(0, 3015), "0.86") and rounds_to(10**-2.434 * 1000, "3.68"), says="by the factor 2.06, which is 0.31 of a decade")
    a(10, rounds_to(ln(3015), "8.0114") and round(3015**0.81) == 658 and round(3530**0.82) == 811 and round(4389**0.74) == 496 and round(100 * (658 / 590 - 1)) == 12 and round(100 * (811 / 745 - 1)) == 9 and 0.45 < 476 / 979 < 0.55 and 0.45 < 496 / 979 < 0.55, says="(b) 658, 811 and 496")
    f = lambda d: e**8.11393 * d**-2.20288  # noqa: E731
    a(11, round(f(1)) == 3341 and rounds_to(2**2.20288, "4.60") and round(f(2)) == 726 and rounds_to(3**2.20288, "11.25") and round(f(3)) == 297 and round(0.85 * 4389) == 3731 and 3341 + 726 + 297 == 4364 and 4364 - 3731 == 633 and 4389 - 4364 == 25 and rounds_to(4**2.20288, "21.2") and round(f(4)) == 158 and rounds_to(4364 / 3731, "1.17") and rounds_to(lg(1.17), "0.068") and rounds_to(3341 / 726, "4.60") and rounds_to(726 / 158, "4.59"), says="(d) 25 nodes are left, and the line claims 158 for the outdegree 4 alone")
    ring = lambda h: 2 * h + 1  # noqa: E731
    grid = lambda h: 2 * h * h + 2 * h + 1  # noqa: E731
    near = lambda h: sum(1 for i in range(-h, h + 1) for j in range(-h, h + 1) if abs(i) + abs(j) <= h)  # noqa: E731
    slope = lambda g, lo, hi: lg(g(hi) / g(lo)) / lg(hi / lo)  # noqa: E731
    a(12, [near(h) for h in (1, 2, 3, 4)] == [5, 13, 25, 41] == [grid(h) for h in (1, 2, 3, 4)] and (ring(1), ring(2), ring(10), ring(20)) == (3, 5, 21, 41) and (grid(10), grid(20)) == (221, 841) and [round(slope(g, lo, hi), 2) for g, lo, hi in ((ring, 1, 2), (ring, 10, 20), (grid, 1, 2), (grid, 10, 20))] == [0.74, 0.97, 1.38, 1.93] and round(2**4.7) == 26 and rounds_to(841 / 221, "3.81"), says="(c) Ring 0.74 and 0.97, grid 1.38 and 1.93")
    a(13, 4389**2 == 19_263_321 and 4389 + 2 * 8256 == 20901 and rounds_to(4389**2 / 20901, "921.6") and rounds_to(ln(921.6), "6.826") and rounds_to(6.826 / 4.71, "1.449") and rounds_to(effd(4389, 8256), "4.26") and rounds_to(3015**2 / (3015 + 2 * 5156), "682.1") and rounds_to(3530**2 / (3530 + 2 * 6432), "760.1") and [round(effd(nd, ed, h), 2) for (nd, ed, *_), h in zip(snaps, (4.62, 4.71, 4.86))] == [4.11, 4.09, 4.07] and rounds_to(2 ** (1 / 4.71), "1.16") and rounds_to(1 / 4.71, "0.212") and rounds_to(4.26 * 2 ** (1 / 4.71), "4.94") and rounds_to(ln(4.26), "1.449") and round(e**6.826) in (921, 922), says="(d) 4.11, 4.09 and 4.07")
    a(14, rounds_to(ln(7137), "8.8730") and rounds_to(0.19 * ln(7137), "1.6859") and rounds_to(7137**-0.19, "0.18528") and round(lemma2(7137)) == 15302 and 7137**2 == 50_936_769 and 7137 + 2 * 15301 == 37739 and rounds_to(7137**2 / 37739, "1349.7") and rounds_to(ln(1349.7), "7.2076") and rounds_to(effd(7137, 15301), "4.619") and rounds_to(ln(5763), "8.6592") and rounds_to(5763**-0.19, "0.19296") and round(lemma2(5763)) == 12239 and 5763 + 2 * 12239 == 30241 and rounds_to(5763**2 / 30241, "1098.2") and rounds_to(ln(1098.2), "7.0014") and rounds_to(7.0014 / 4.71, "1.4865") and rounds_to(effd(5763, 12239), "4.42") and rounds_to(5763**2 / (5763 + 2 * 12639), "1069.9") and rounds_to(ln(1069.9), "6.9753") and rounds_to(e ** (6.9753 / 4.71), "4.397") and rounds_to(effd(5763, 12639), "4.397") and 12639 - 12239 == 400 and rounds_to(100 * 400 / 12239, "3.3") and rounds_to(100 * (effd(5763, 12239) / effd(5763, 12639) - 1), "0.6") and rounds_to(100 * (31041 / 30241 - 1), "2.6") and rounds_to(2.6 / 4.71, "0.6") and all(abs(lemma2(nd) - ed) < 2 for nd, ed in ((7137, 15301), (8511, 18384), (6364, 13576), (9227, 19996), (13380, 29421))) and rounds_to(4389**-0.19, "0.2032") and round(lemma2(4389)) == 9203 and rounds_to(100 * (9203 / 8256 - 1), "11.5") and [round(x, 2) for x in (13576 / 8256, 19996 / 13576, 29421 / 19996)] == [1.64, 1.47, 1.47] and rounds_to(1.47 * 1.115, "1.64") and rounds_to(12639 * 0.38 / 5763, "0.8334") and [int(100 * effd(nd, ed)) / 100 for nd, ed in ((5763, 12639), (7137, 15301), (8511, 18384), (6364, 13576), (9227, 19996), (13380, 29421))] == [4.39, 4.61, 4.78, 4.51, 4.86, 5.25], says="(c) 12,239 edges and 4.42, printed as 12639 and 4.39")
    c, d = 20901 / 4389, 2 * 8256 / 4389
    hop = [c * h**4.86 - 1 for h in (1, 2, 3, 4)]
    real = [p / (1 + err) for p, err in zip(hop, (0.02, -0.66, -0.47, 0.17))]
    printed = [d * (d - 1) ** (h - 1) for h in (1, 2, 3, 4)]
    shifted = [d * (d - 1) ** h for h in (1, 2, 3, 4)]
    a(15, rounds_to(c, "4.762") and rounds_to(d, "3.762") and [round(h**4.86, 1) for h in (3, 4)] == [208.4, 843.4] and rounds_to(2**4.86, "29.04") and [round(p, 1) for p in hop[:3]] == [3.8, 137.3, 991.2] and round(hop[3]) == 4015 and [round(p, 2) for p in printed] == [3.76, 10.39, 28.7, 79.28] and rounds_to(real[0], "3.69") and [round(r) for r in real[1:]] == [404, 1870, 3432] and round(100 * 3432 / 4389) == 78 and rounds_to(3.69 * 2.82, "10.4") and rounds_to(shifted[3], "218.98") and [round(p / r - 1, 3) for p, r in zip(printed, real)] == [0.02, -0.974, -0.985, -0.977] and [round(p / r - 1, 3) for p, r in zip(shifted, real)] == [1.817, -0.929, -0.958, -0.936] and all(abs(p / r - 1 - shown) < 0.011 for p, r, shown in zip(shifted, real, (1.82, -0.93, -0.95, -0.93))) and all(abs(p / r - 1 - shown) > 0.02 for p, r, shown in zip(printed, real, (1.82, -0.93, -0.95, -0.93))) and [round(r / p) for p, r in zip(printed[1:], real[1:])] == [39, 65, 43] and [round(r / p) for p, r in zip(shifted[1:], real[1:])] == [14, 24, 16] and [round(r / p, 1) for p, r in zip(hop[1:3], real[1:3])] == [2.9, 1.9] and rounds_to((10.39 - 3.69) / 3.69, "1.82"), says="(c) 3.69, 404, 1,870 and 3,432")
    expo = lambda h: 3.762 * 2.762 ** (h - 1)  # noqa: E731
    powr = lambda h: 4.762 * h**4.86 - 1  # noqa: E731
    a(16, [round(v / 1e6, 2) for v in (expo(13), powr(13), expo(14), powr(14))] == [0.74, 1.23, 2.05, 1.77] and rounds_to(0.74 * 2.762, "2.04") and rounds_to(1.23 * 1.43, "1.76") and all(powr(h) > expo(h) for h in range(2, 14)) and round(powr(2) / expo(2)) == 13 and round(powr(4) / expo(4)) == 51 and rounds_to(4390 / 4.762, "921.9") and rounds_to(ln(921.9) / 4.86, "1.4046") and rounds_to(e**1.4046, "4.07") and rounds_to(ln(4389 / 3.762), "7.062") and rounds_to(ln(2.762), "1.016") and rounds_to(7.062 / 1.016, "6.95") and rounds_to(4.86 * ln(14 / 13), "0.36") and rounds_to(ln(14 / 13), "0.0741") and rounds_to((14 / 13) ** 4.86, "1.43"), says="(c) The power law reaches the whole graph at 4.07 hops and the exponential at 7.95")
    a("program", round(lemma2(9227)) == 19997 and rounds_to(effd(4389, lemma2(4389)), "4.182") and rounds_to(effd(13380, 29421), "5.256"), says="2000   5763    12639    12239     4.39         4.397       4.422  <-- differs")
    a("seam", close(64 / 50, 1.28) and rounds_to(3 / lb(50 / 11), "1.37"), says="covers doubling times from 1.0 to 1.4 years inside the article itself")
