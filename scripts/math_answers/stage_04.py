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
