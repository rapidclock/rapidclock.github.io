"""Answer checks of Stage 6, Trigonometry."""

from __future__ import annotations

import math

from . import F, close, page, rounds_to, sig  # noqa: F401

S = "/math/trigonometry/"


def _all(pairs):
    """True when every (value, shown) pair rounds as shown."""
    return all(rounds_to(value, shown) for value, shown in pairs)


def _half_chord(c):
    """On a circle of radius 1: the chord of half the angle of the chord c."""
    return math.sqrt(2 - math.sqrt(4 - c * c))


# ----- 6.1 angles and radians -----


@page(S + "angles-and-radians/")
def _(a):
    pi, rad, deg = math.pi, math.radians, math.degrees
    # the opening: the standard track
    straight, kerb, lane = 84.39, 36.50, 1.22

    def path(k):
        return kerb + 0.30 if k == 1 else kerb + (k - 1) * lane + 0.20

    def lap(k):
        return 2 * straight + 2 * pi * path(k)

    lanes = (1, 2, 3, 4, 8)
    a("track", _all(zip(map(path, lanes), ("36.80", "37.92", "39.14", "40.36", "45.24"), strict=True)) and _all(zip((2 * pi * path(k) for k in lanes), ("231.22", "238.26", "245.92", "253.59", "284.25"), strict=True)) and _all(zip(map(lap, lanes), ("400.00", "407.04", "414.70", "422.37", "453.03"), strict=True)) and _all(zip((lap(k) - lap(1) for k in lanes[1:]), ("7.04", "14.70", "22.37", "53.03"), strict=True)) and rounds_to(2 * straight, "168.78") and all(rounds_to(lap(k + 1) - lap(k), "7.67") for k in range(2, 8)) and rounds_to(path(2) - path(1), "1.12"), says="The runner in lane 8 starts 53.03 m ahead.")
    a("small track", close(30.00 + lane + 0.20, 31.42) and close(31.42 + lane, 32.64) and rounds_to(2 * pi * 32.64, "205.08") and rounds_to(2 * pi * 31.42, "197.42") and rounds_to(2 * pi * lane, "7.67") and rounds_to(pi * lane, "3.83") and close(360 * 1.22, 439.2), says="It is the same step.")
    # Step 1 to Step 5
    a("degrees", sum(1 for q in range(1, 361) if 360 % q == 0) == 24 and all(360 % q == 0 for q in (2, 3, 4, 5, 6, 8, 9, 10, 12)) and [360 // q for q in (1, 2, 4, 6, 8, 12)] == [360, 180, 90, 60, 45, 30] and 1000 == 2 * 360 + 280 and rounds_to(48 + 51 / 60 + 24 / 3600, "48.8567"), says="360 has 24 divisors")
    a("share", rounds_to(180 / 360 * 2 * pi * 36.80, "115.61") and _all(((60 / 360 * 2 * pi * r, s) for r, s in ((1, "1.047"), (2, "2.094"), (3, "3.142")))), says="s = \\frac{180}{360} \\cdot 2\\pi \\cdot 36.80 = 115.61")
    a("radian", _all(((2 * pi, "6.283"), (2 * pi - 6, "0.283"), (pi, "3.142"), (pi / 2, "1.571"), (deg(1), "57.3"))) and deg(1) < 60, says="1 \\text{ rad} = \\frac{360^\\circ}{2\\pi} \\approx 57.3^\\circ")
    turns, rest = divmod(deg(30), 360)
    a("convert", _all(((pi / 4, "0.785"), (deg(2), "114.6"), (pi / 6, "0.524"), (pi / 3, "1.047"), (3 * pi / 2, "4.712"), (rest, "279"))) and turns == 4 and close(rad(30), pi / 6) and close(rad(270), 3 * pi / 2), says="four full turns and 279° more")
    # Step 6 to Step 8
    a("sector", rounds_to(pi / 180, "0.01745") and rounds_to(1.22 * 2 * pi, "7.67") and rounds_to(1.22 * pi, "3.83") and rounds_to(12 * 1.571, "18.85") and rounds_to(0.5 * 12**2 * 1.571, "113.1") and all(close(th / (2 * pi) * pi * r * r, 0.5 * r * r * th) for th in (0.3, 2.0) for r in (1.5, 12.0)), says="113.1")
    a("rates", rounds_to(2 * pi / 60, "0.105") and 86164 == 23 * 3600 + 56 * 60 + 4 and rounds_to(2 * pi / 86164 * 1e5, "7.292") and rounds_to(6378000 * 7.292e-5, "465") and rounds_to(465 * 3.6, "1674"), says="v = 6{,}378{,}000 \\cdot 7.292 \\cdot 10^{-5} = 465")
    chords = {90: math.sqrt(2), 60: 1.0}
    chords[30] = _half_chord(chords[60])
    chords[15] = _half_chord(chords[30])
    chords[7.5] = _half_chord(chords[15])
    table = ((90, "1.5708", "1.4142", "10"), (60, "1.0472", "1.0000", "4.5"), (30, "0.5236", "0.5176", "1.1"), (15, "0.2618", "0.2611", "0.29"), (7.5, "0.13090", "0.13081", "0.07"))
    quarters = [(1 - chords[x / 2] / rad(x / 2)) / (1 - chords[x] / rad(x)) for x in (60, 30, 15)]
    a("small", close(2 / 60, 1 / 30) and 1.8 < deg(1 / 30) < 2 and close(1.8 * 30, 54) and all(rounds_to(rad(x), arc) and rounds_to(chords[x], chord) and rounds_to(100 * (1 - chords[x] / rad(x)), short) for x, arc, chord, short in table) and all(0.24 < q < 0.26 for q in quarters), says="Below 15° the arc and the chord differ by less than 0.3%")
    # the three worked examples
    a("ex1", rounds_to(rad(0.52), "0.009076") and rounds_to(384400 * 0.009076, "3489") and rounds_to(384400 * rad(0.515), "3455") and rounds_to(384400 * rad(0.525), "3522") and 384400 * rad(0.515) < 3475 < 384400 * rad(0.525) and 0.25 < 3489 / 12742 < 0.30, says="**Answer:** about 3,500 km.")
    wheel = 80 * 50 / 17
    a("ex2", rounds_to(50 / 17, "2.941") and rounds_to(wheel, "235.3") and rounds_to(235.3 * 2 * pi / 60, "24.64") and rounds_to(0.335 * 24.64, "8.254") and rounds_to(8.254 * 3.6, "29.7") and rounds_to(2 * pi * 0.335, "2.105") and rounds_to(2.941 * 2.105, "6.19") and rounds_to(80 * 6.19, "495") and close(495 * 60, 29700) and rounds_to(0.335 * wheel * 2 * pi / 60 * 3.6, "29.7"), says="**Answer:** about 29.7 km/h.")
    theta = (1.714 - 1.180) / 0.34
    big_r = (1.714 + 1.180) / (2 * theta)
    a("ex3", close(1.714 - 1.180, 0.534) and rounds_to(theta, "1.571") and rounds_to(1.571 * 180 / pi, "90.0") and close(1.714 + 1.180, 2.894) and rounds_to(2.894 / (2 * 1.571), "0.921") and rounds_to(big_r, "0.921") and close(0.921 - 0.17, 0.751) and rounds_to(0.751 * 1.571, "1.180") and close((big_r - 0.17) * theta, 1.180) and close((big_r + 0.17) * theta, 1.714) and rounds_to(pi / 2, "1.571"), says="the robot has turned 1.571 rad, a quarter turn of 90° to the left, on a curve of radius 0.92 m.")
    a("mistakes", 12 * 90 == 1080 and rounds_to(3000 * 2 * pi / 60, "314") and rounds_to(2 * pi, "6.3") and close(30 / 60, 0.5), says="which is 314 rad/s")
    # the thirteen problems
    a(1, close(rad(72), 2 * pi / 5) and rounds_to(2 * pi / 5, "1.257") and close(deg(5 * pi / 6), 150) and rounds_to(deg(2.5), "143.2") and close(-450 / 360, -1.25) and close(rad(-450), -5 * pi / 2) and rounds_to(-5 * pi / 2, "-7.854") and rounds_to(rad(1000), "17.45") and 1000 % 360 == 280 and rounds_to(17.45 / (2 * pi), "2.78") and rounds_to(0.78 * 360, "281") and 280 - 360 == -80, says="(a) 2π/5 ≈ 1.257 rad. (b) 150°. (c) 143.2°. (d) −1.25 turns, −5π/2 ≈ −7.854 rad. (e) 17.45 rad, and the spoke points 280° further round.")
    swing = rad(110)
    a(2, rounds_to(swing, "1.920") and rounds_to(0.60 * 1.920, "1.152") and close(0.60**2 - 0.15**2, 0.3375) and rounds_to(0.5 * 1.920 * 0.3375, "0.324") and rounds_to(pi * 0.3375, "1.060") and rounds_to(110 / 360, "0.306") and rounds_to(0.306 * 1.060, "0.324"), says="(a) 1.15 m. (b) 0.324 m².")
    a(3, rounds_to(2 * pi / 60, "0.1047") and rounds_to(0.30 * 0.1047, "0.0314") and close(25 * 6, 150) and rounds_to(5 * pi / 6, "2.618") and 12 * 3600 == 43200 and rounds_to(2 * pi / 43200 * 1e4, "1.454") and close(360 / 720, 0.5) and rounds_to(360 / 5.5, "65.45") and rounds_to(0.4545 * 60, "27") and rounds_to(0.5 * 65.45, "32.7") and rounds_to(6 * 65.45, "392.7") and close(392.7 - 360, 32.7), says="(a) 0.0314 m/s. (b) −5π/6 ≈ −2.618 rad. (c) 1.454 · 10⁻⁴ rad/s, which is 0.5° a minute. (d) 65.45 minutes.")
    a(4, rounds_to(rad(48.8567), "0.8527") and rounds_to(deg(0.3), "17.1887") and rounds_to(0.1887 * 60, "11.32") and rounds_to(0.32 * 60, "19") and rounds_to(17 + 11 / 60 + 19 / 3600, "17.1886") and rounds_to(rad(17.1886), "0.3000"), says="(a) 0.8527 rad. (b) 17° 11′ 19″.")
    a(5, close(360 / 50, 7.2) and rounds_to(2 * pi / 50, "0.1257") and 50 * 5000 == 250000 and sig(250000 / (2 * pi), 4) == 39790 and sig(5000 / 0.12566, 4) == 39790 and close(250000 * 0.1575, 39375) and close(250000 * 0.185, 46250) and rounds_to(100 * (1 - 39375 / 40008), "1.6") and rounds_to(100 * (46250 / 40008 - 1), "15.6"), says="(a) 7.2°, 0.1257 rad. (b) 250,000 stadia around, radius about 39,790 stadia. (c) 39,375 km or 46,250 km.")
    minute = rad(1 / 60)
    a(6, 90 * 60 == 5400 and rounds_to(10000 / 5400, "1.852") and (37 * 60 + 48) - (35 * 60 + 12) == 156 == 2 * 60 + 36 and rounds_to(156 * 1.852, "288.9") and close(156 / 12, 13) and rounds_to(minute * 1e4, "2.9089") and rounds_to(1.852 / 2.9089e-4, "6367") and 1.852 / 2.9089e-4 < 6378, says="(a) 1.852 km. (b) 156 nautical miles, 288.9 km. (c) 13 hours. (d) About 6,367 km.")
    a(7, rounds_to(minute * 1e4, "2.909") and rounds_to(6000 * 5 * 2.909e-4, "8.7") and rounds_to(6000 * 2.909e-4, "1.75") and rounds_to(300 * 2.909e-4, "0.0873") and rounds_to(25.4 / 0.0873, "291") and close(6000 / 300, 20) and close(1.75 / 20, 0.0875), says="(a) 8.7 mm tall, with strokes of 1.75 mm. (b) 0.087 mm, about 290 dots to the inch.")
    spin = 100 / 3 * 2 * pi / 60
    a(8, rounds_to(spin, "3.491") and rounds_to(0.146 * 3.491, "0.510") and rounds_to(0.060 * 3.491, "0.209") and close(1.3 / 0.025, 52.0) and rounds_to(52.0 / (2 * pi) * 60, "497") and rounds_to(1.3 / 0.058, "22.4") and rounds_to(1.3 / 0.058 / (2 * pi) * 60, "214") and rounds_to(0.510 / 0.209, "2.44") and rounds_to(146 / 60, "2.43") and rounds_to(497 / 214, "2.32") and rounds_to(58 / 25, "2.32") and rounds_to(100 * 0.510, "51") and rounds_to(100 * 0.209, "21"), says="(a) 0.510 m/s and 0.209 m/s. (b) 497 and 214 turns a minute. (c) The compact disc.")
    year = 365.25 * 86400
    a(9, rounds_to(2 * pi / year * 1e7, "1.991") and rounds_to(149.6e6 * 1.991e-7, "29.8") and rounds_to(360 / 365.25, "0.9856") and rounds_to(2 * pi / 365.25, "0.01720") and rounds_to(360 / 86164, "0.004178") and rounds_to(0.9856 / 0.004178, "236") and 236 == 3 * 60 + 56 and 86164 + 236 == 86400 == 24 * 3600 and round(366.25 * 86164) == 31557565 and close(year, 31557600) and 31557600 - 31557565 == 35, says="(a) 29.8 km/s. (b) 0.9856°, or 0.0172 rad. (c) 236 s. (d) 86,400 s, which is 24 hours.")
    a(10, rounds_to(60 * pi / 180, "1.047") and rounds_to(100 * (1 - 1 / 1.047), "4.5") and rounds_to(180 / pi, "57.3") and close(6 / 240 * 60, 1.5) and close(6 / 240, 0.025) and rounds_to(0.025 * 57.3, "1.43") and rounds_to(100 * (1.5 / 1.43 - 1), "5"), says="(a) 1.047 miles, so the rule is 4.5% low.")
    a(11, rounds_to(1 / (2 * pi), "0.159") and rounds_to(100 / (2 * pi), "15.9") and rounds_to(2 * pi * 1.75, "11.0") and all(close(2 * pi * (r + 1 / (2 * pi)) - 2 * pi * r, 1, abs_=1e-6) for r in (0.11, 6378000.0)), says="(a) 15.9 cm. (b) 15.9 cm as well. (c) 11.0 m.")
    a(12, close(0.5 * 25**2 * 110, 34375) and rounds_to(pi * 25**2, "1963") and 17 < 34375 / 1963 < 18 and rounds_to(rad(110), "1.920") and rounds_to(0.5 * 625 * 1.920, "600") and rounds_to(110 / 360 * 1963, "600") and rounds_to(600 * 57.3, "34380"), says="The area is 600 m².")
    c30, c15 = _half_chord(1.0), _half_chord(_half_chord(1.0))
    c7, c3 = _half_chord(c15), _half_chord(_half_chord(c15))
    a(13, rounds_to(math.sqrt(2), "1.4142") and rounds_to(2 - math.sqrt(3), "0.267949") and _all(((c30, "0.517638"), (c15, "0.261052"), (c7, "0.130806"), (c3, "0.065438"))) and rounds_to(96 * 0.065438, "6.282") and _all(((6 * 1.0 / 2, "3"), (12 * 0.517638 / 2, "3.106"), (24 * 0.261052 / 2, "3.133"), (48 * 0.130806 / 2, "3.139"), (96 * 0.065438 / 2, "3.141"))) and 96 * c3 / 2 < pi and rounds_to(3 + 10 / 71, "3.1408") and rounds_to(3 + 1 / 7, "3.1429") and 3 + 10 / 71 < pi < 3 + 1 / 7 and rounds_to(0.517638 / 2, "0.258819") and all(close(_half_chord(c) ** 2, (c / 2) ** 2 + (1 - math.sqrt(1 - c * c / 4)) ** 2) for c in (0.3, 1.0, 1.7)) and all(0.2 < (pi - m * q / 2) / (pi - k * p / 2) < 0.3 for (k, p), (m, q) in (((6, 1.0), (12, c30)), ((12, c30), (24, c15)), ((24, c15), (48, c7)), ((48, c7), (96, c3)))), says="(c) 0.517638, 0.261052, 0.130806, 0.065438. (d) π is more than 3.141.")
    # the paper: Borenstein and Feng 1996, Figure 11
    arc = pi / 2 * 170
    curve = 170 * 2.00084 / 0.00084
    a("paper", rounds_to(arc, "267.04") and close(336.17 / 2, 168.085) and rounds_to(267.04 / 168.085, "1.5887") and rounds_to(deg(267.04 / 168.085), "91.03") and rounds_to(90 * 340 / 336.17, "91.03") and rounds_to(rad(1.03), "0.018") and rounds_to(4000 * 0.018, "72") and rounds_to(4000 * rad(1.03), "72") and rounds_to(100 * 0.00084, "0.084") and sig(curve, 4) == 404900 and close((curve + 170) / (curve - 170), 1.00084) and rounds_to(curve / 1000, "405") and rounds_to(4 / 405, "0.0099") and rounds_to(deg(4 / 405), "0.57") and 4 * 4 == 16, says="The robot turned 1.03° too far at every corner of the square.")
    # the program
    wrapped = pi - (pi - rad(1000)) % (2 * pi)
    spot = [deg((267.04 + 267.04) / base) for base in (340.0, 336.17)]
    a("code", rounds_to(theta, "1.5706") and rounds_to(deg(theta), "89.99") and rounds_to(big_r, "0.9213") and round(rad(0.52) * 384400) == 3489 and rounds_to(deg(wrapped), "-80.0") and rounds_to(spot[0], "90.0") and rounds_to(spot[1], "91.03") and (267.04 - 267.04) == 0, says="1.5706 89.99 0.9213")
