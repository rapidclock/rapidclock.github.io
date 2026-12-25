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
