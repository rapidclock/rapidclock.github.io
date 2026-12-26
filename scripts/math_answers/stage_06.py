"""Answer checks of Stage 6, Trigonometry."""

from __future__ import annotations

import datetime
import math

from . import F, close, page, rounds_to, sig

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


# ----- 6.2 right triangles -----


@page(S + "right-triangles/")
def _(a):
    rad, deg = math.radians, math.degrees

    def sin(x):
        return math.sin(rad(x))

    def cos(x):
        return math.cos(rad(x))

    def tan(x):
        return math.tan(rad(x))

    def asin(x):
        return deg(math.asin(x))

    def acos(x):
        return deg(math.acos(x))

    def atan(x):
        return deg(math.atan(x))

    def tree(angle):
        return 25.0 * tan(angle) + 1.6

    # the opening: the tree by a drawing to scale
    a("tree", close(25.0 / 2, 12.5) and _all(((5 * tan(37), "3.77"), (10 * tan(37), "7.54"), (12.5 * tan(37), "9.42"), (tan(37), "0.754"), (9.42 * 2, "18.8"), (tree(37), "20.4"))) and tree(37) > 19 and close(1 / 20, 0.05), says="It would reach the house.")
    # Step 3: the three ratios and the table
    table = ((10, "0.174", "0.985", "0.176"), (20, "0.342", "0.940", "0.364"), (30, "0.500", "0.866", "0.577"), (40, "0.643", "0.766", "0.839"), (50, "0.766", "0.643", "1.192"), (60, "0.866", "0.500", "1.732"), (70, "0.940", "0.342", "2.747"), (80, "0.985", "0.174", "5.671"))
    a("ratios", 3**2 + 4**2 == 5**2 and close(3 / 5, 0.6) and close(4 / 5, 0.8) and close(3 / 4, 0.75) and all(rounds_to(sin(x), s) and rounds_to(cos(x), c) and rounds_to(tan(x), t) for x, s, c, t in table) and rounds_to(math.sin(30), "-0.988") and close(sin(30), 0.5), says="If the display shows −0.988, the calculator has taken 30 as radians.")
    # Step 4: a side times a ratio
    a("use", rounds_to(tan(37), "0.7536") and rounds_to(25.0 * 0.7536, "18.84") and rounds_to(18.84 + 1.6, "20.4") and rounds_to(100 * sin(10), "17.4") and rounds_to(100 * cos(10), "98.5"), says="as in the drawing, and the next tree takes one line more")
    # Step 5: exact values
    r2, r3 = math.sqrt(2), math.sqrt(3)
    a("special", close(sin(45), 1 / r2) and close(cos(45), 1 / r2) and close(tan(45), 1) and close(sin(30), 0.5) and close(cos(30), r3 / 2) and close(tan(30), 1 / r3) and close(sin(60), r3 / 2) and close(cos(60), 0.5) and close(tan(60), r3) and _all(((r3 / 2, "0.866"), (1 / r3, "0.577"), (1 / r2, "0.707"), (r3, "1.732"))) and close(math.sqrt(2**2 - 1**2), r3), says="A ladder that leans at 60° reaches up 0.866 of its length.")
    # Step 6: how the ratios change
    a("change", all(close(cos(x), sin(90 - x)) for x in range(1, 90)) and _all(((tan(80), "5.67"), (tan(89), "57.3"), (tan(89.9), "573"), (sin(60), "0.866"))) and sin(60) < 2 * sin(30) and all(sin(x) < sin(x + 1) and cos(x) > cos(x + 1) and tan(x) < tan(x + 1) for x in range(89)), says="Twice the angle does not give twice the sine")
    # Step 7: back to the angle
    a("back", _all(((1 / 12, "0.0833"), (atan(1 / 12), "4.76"), (atan(0.10), "5.71"), (deg(1 / 12), "4.77"))) and close(atan(1), 45), says="A slope of 100% is 45°. It is not a vertical wall.")

    def grows(x):
        return 100 * (tan(x + 1) / tan(x) - 1)

    # Step 8: the cost of one degree
    a("error", _all(((tree(36), "19.8"), (tree(37), "20.4"), (tree(38), "21.1"), (grows(5), "20.1"), (grows(20), "5.5"), (grows(45), "3.6"), (grows(70), "5.7"), (grows(85), "25.1"))) and rounds_to(tree(38) - tree(37), "0.69") and rounds_to(100 * (tree(38) - tree(37)) / (tree(37) - 1.6), "3.7") and 0.6 < tree(37) - tree(36) < 0.7 and tree(36) > 19 and min(range(1, 89), key=grows) in (44, 45), says="stand about as far from the tree as it is tall")
    a("formula", all(close(sin(x) ** 2 + cos(x) ** 2, 1) and close(sin(x) / cos(x), tan(x)) for x in range(1, 90)), says="**The tangent is sine by cosine.**")
    # the three worked examples
    a("ex1", _all(((tan(3), "0.05241"), (8000 * tan(3), "419"), (cos(3), "0.99863"), (8000 / 0.99863, "8011"), (8000 / cos(3), "8011"), (rad(3), "0.05236"), (8000 * 0.05236, "419"), (math.hypot(8000, 419), "8011"), (1852 * 0.05241, "97"), (1852 * tan(3) / 0.3048, "318"))) and close(8011 - 8000, 11), says="**Answer:** about 419 m high, with 8,011 m still to fly.")
    lift = asin(420 / 1350)
    a("ex2", _all(((420 / 1350, "0.3111"), (lift, "18.1"), (cos(18.1), "0.9505"), (1350 * 0.9505, "1283"), (1350 * cos(lift), "1283"), (math.sqrt(1350**2 - 420**2), "1283"), (100 * 420 / 1283, "32.7"), (tan(18.1), "0.327"))), says="**Answer:** the lift climbs at 18.1°, and the stations are 1,283 m apart on the map.")
    mast = 50 / (1 / tan(24) - 1 / tan(32))
    a("ex3", _all(((1 / tan(32), "1.6003"), (1 / tan(24), "2.2460"), (2.2460 - 1.6003, "0.6457"), (50 / 0.6457, "77.4"), (mast, "77.4"), (1.6003 * 77.4, "123.9"), (mast / tan(32), "123.9"), (77.4 + 1.5, "78.9"), (123.9 + 50, "173.9"), (tan(24), "0.4452"), (173.9 * 0.4452, "77.4"), (50 * tan(32), "31"))), says="**Answer:** the mast is 78.9 m tall, and its foot is 123.9 m from the bank.")
    a("mistakes", _all(((tan(40), "0.839"), (2 * tan(20), "0.728"), (1 / sin(30), "2"))) and close(asin(0.5), 30) and close(tan(45), 1), says="The tangent of 40° is 0.839, and twice the tangent of 20° is 0.728.")
    # the thirteen problems
    a(1, 8**2 + 15**2 == 17**2 and 64 + 225 == 289 and _all(((8 / 17, "0.471"), (15 / 17, "0.882"), (8 / 15, "0.533"), (atan(0.533), "28.1"), (atan(8 / 15), "28.1"), (90 - 28.1, "61.9"), (0.471**2, "0.222"), (0.882**2, "0.778"), (0.471**2 + 0.882**2, "1.000"))), says="(b) 0.471, 0.882 and 0.533. (c) 28.1° and 61.9°.")
    a(2, _all(((sin(35), "0.5736"), (12 * sin(35), "6.88"), (cos(35), "0.8192"), (12 * cos(35), "9.83"), (tan(62), "1.8807"), (7.5 * tan(62), "14.11"), (cos(62), "0.4695"), (7.5 / cos(62), "15.98"), (sin(18), "0.3090"), (4.2 / sin(18), "13.59"), (tan(18), "0.3249"), (4.2 / tan(18), "12.93"), (sin(40), "0.643"), (6.88**2 + 9.83**2, "144.0"), (7.5**2 + 14.11**2, "255.3"), (15.98**2, "255.4"), (4.2**2 + 12.93**2, "184.8"), (13.59**2, "184.7"))) and 40 + 50 == 90, says="(a) 6.88 and 9.83. (b) 14.11 and 15.98. (c) 13.59 and 12.93. (d) Not enough is given")
    a(3, close(10 * sin(60), 5 * r3) and rounds_to(5 * r3, "8.66") and close(8 * sin(30), 4) and close(sin(60) * cos(30) + cos(60) * sin(30), 1) and close(3 / 4 + 1 / 4, 1) and rounds_to(5**2 + 8.66**2, "100"), says="(a) 5√3 ≈ 8.66. (b) 4 m. (c) 1.")
    a(4, close(1 - 0.6**2, 0.64) and close(math.sqrt(0.64), 0.8) and close(0.6 / 0.8, 0.75) and 12**2 + 5**2 == 169 == 13**2 and close(12 / 5, 2.4) and _all(((12 / 13, "0.923"), (5 / 13, "0.385"), (0.923 / 0.385, "2.40"), (0.923**2 + 0.385**2, "1.000"))), says="(a) 0.8 and 0.75. (b) 12/13 ≈ 0.923 and 5/13 ≈ 0.385.")
    van = asin(0.55 / 2.0)
    a(5, close(12 * 0.76, 9.12) and _all(((math.hypot(9.12, 0.76), "9.15"), (0.55 / 2.0, "0.275"), (van, "16.0"), (van, "15.96"), (math.sqrt(2.0**2 - 0.55**2), "1.92"), (0.55 / 1.92, "0.286"), (tan(van), "0.286"), (tan(15.96), "0.286"), (100 / 12, "8.3"), (28.6 / (100 / 12), "3.4"), (atan(1 / 12), "4.764"), (sin(4.764), "0.08305"), (0.76 / 0.08305, "9.15"))), says="(a) 9.12 m on the ground and 9.15 m along the ramp. (b) 16.0°, 28.6%, about 3.4 times too steep")
    a(6, _all(((acos(0.25), "75.5"), (sin(75.5), "0.968"), (6.0 * 0.968, "5.81"), (6.0 * sin(acos(0.25)), "5.81"), (acos(0.4), "66.4"), (sin(66.4), "0.916"), (6.0 * 0.916, "5.50"), (6.0 * sin(acos(0.4)), "5.50"), (math.sqrt(6.0**2 - 1.5**2), "5.81"), (math.sqrt(6.0**2 - 2.4**2), "5.50"))) and close(6.0 / 4, 1.5) and close(2.4 / 6.0, 0.4) and close(2.4 - 1.5, 0.9) and close(5.81 - 5.50, 0.31), says="(a) 75.5°. (b) 5.81 m. (c) 66.4° and 5.50 m.")
    road = atan(0.12)
    a(7, _all(((road, "6.84"), (road, "6.843"), (sin(6.843), "0.11915"), (2500 * 0.11915, "297.9"), (2500 * sin(road), "297.9"), (300 - 297.9, "2.1"), (100 * 2.1 / 297.9, "0.7"), (sin(road), "0.1191"), (2500 * cos(6.843), "2482"), (0.12 * 2500 * cos(road), "297.9"), (297.9 / 2482, "0.120"))) and close(0.12 * 2500, 300), says="(a) 6.84°. (b) 297.9 m. (c) 0.7% too much")
    a(8, close(1.7 * sin(30), 0.85) and _all(((1.7 * cos(30), "1.47"), (tan(18), "0.3249"), (0.85 / 0.3249, "2.62"), (0.85 / tan(18), "2.62"), (1.7 * cos(30) + 0.85 / tan(18), "4.09"), (1 / tan(18), "3.08"))) and close(1.47 + 2.62, 4.09), says="(a) 0.85 m high, covering 1.47 m of roof. (b) 2.62 m. (c) 4.09 m from lower edge to lower edge.")
    a(9, _all(((sin(3.97), "0.0692"), (56 * 0.0692, "3.88"), (56 * sin(3.97), "3.88"), (cos(3.97), "0.9976"), (56 * 0.9976, "55.87"), (56 * cos(3.97), "55.87"), (100 * (56 - 55.87), "13"), (3.88**2 + 55.87**2, "3136.5"), (sin(10), "0.174"), (cos(10), "0.985"))) and 56**2 == 3136, says="(a) 3.88 m. (b) 13 cm.")
    d1, d2 = 40 / tan(3.2), 40 / tan(5.1)
    a(10, _all(((tan(3.2), "0.05591"), (d1, "715"), (tan(5.1), "0.08925"), (d2, "448"), (d1 - d2, "267"), (267 / 60, "4.45"), (4.45 / 0.5144, "8.7"), ((d1 - d2) / 60 / 0.5144, "8.7"), (1 / tan(3.2), "17.89"), (1 / tan(5.1), "11.20"), (267 / (17.89 - 11.20), "39.9"))) and 715 - 448 == 267, says="(a) 715 m and 448 m. (b) 4.45 m/s, about 8.7 knots.")
    earth = 6371000

    def far(h):
        return math.sqrt(2 * earth * h + h * h)

    dip = math.acos(earth / (earth + 30))
    a(11, 2 * earth * 30 + 900 == 382260900 and _all(((far(30), "19551"), (far(30) / 1000, "19.6"), (far(20), "15964"), (19.55 + 15.96, "35.5"), ((far(30) + far(20)) / 1000, "35.5"), (earth / (earth + 30), "0.9999953"), (deg(dip), "0.176"), (60 * deg(dip), "10.5"), (19.55 / 6371, "0.00307"), (deg(19.55 / 6371), "0.176"))) and close(math.hypot(earth, far(30)), earth + 30) and 1 / 7 < deg(dip) < 1 / 5, says="(a) 19.6 km. (b) 35.5 km. (c) 0.176°")
    a(12, _all(((12 * sin(35), "6.9"), (tan(35), "0.7002"), (12 * 0.7002, "8.4"), (12 * tan(35), "8.4"), (12 * 0.577, "6.9"), (12 / cos(35), "14.65"), (14.65 * sin(35), "8.4"))) and 12 * tan(30) < 12 * tan(35) < 12 * tan(45) and close(12 * tan(45), 12), says="(a) The 12 m were taken for the hypotenuse. (b) 8.4 m.")

    def biruni(minutes, h=321.5):
        c = math.cos(rad(minutes / 60))
        return h * c / (1 - c)

    def gap(minutes):
        return 1 - math.cos(rad(minutes / 60))

    a(13, _all(((34 / 60, "0.5667"), (math.cos(rad(34 / 60)), "0.99995109"), (gap(34), "0.00004891"), (gap(33), "0.00004607"), (gap(35), "0.00005183"), (biruni(34) / 1000, "6573"), (biruni(33) / 1000, "6978"), (biruni(35) / 1000, "6203"), (100 * (6573 - 6371) / 6371, "3.2"), (rad(34 / 60), "0.009890"), (6573 * 0.009890, "65.0"), (math.sqrt(2 * 6573 * 0.3215), "65.0"), (100 / 432, "0.2"))) and close(sig(321.5 * 0.99995 / 0.00004891, 4), 6573000) and close(7.2 * 60, 432) and 5 < 100 * (6978 - 6573) / 6573 < 7 and 5 < 100 * (6573 - 6203) / 6573 < 7 and abs(biruni(34) / 1000 - 6371) / 6371 > 0.01, says="(b) 6,573 km. (c) 6,978 km and 6,203 km")
    # the paper: Aristarchus
    true_angle = acos(384400 / 149600000)
    gain = 360 / 29.53 / 24
    a("paper", close(90 - 90 / 30, 87) and _all(((cos(87), "0.0523"), (1 / 0.0523, "19.1"), (1 / cos(87), "19.1"), (sin(3), "0.0523"), (1 / 18, "0.0556"), (384400 / 149600000, "0.00257"), (true_angle, "89.85"), (149600000 / 384400, "389"), (gain, "0.51"), (90 - true_angle, "0.15"), ((90 - true_angle) / gain * 60, "17"), (3 / gain, "5.9"))) and 18 < 1 / cos(87) < 20 and 1 / 20 < sin(3) < 1 / 18 and 19 < 389 / 19.1 < 21, says="That lies between 18 and 20.")

    def height(distance, angle, eye=0.0):
        return distance * tan(angle) + eye

    def two_sights(far_angle, near_angle, step):
        back_far, back_near = 1 / tan(far_angle), 1 / tan(near_angle)
        rise = step / (back_far - back_near)
        return rise, rise * back_near

    rise, away = two_sights(24, 32, 50.0)
    a("code", _all(((height(25.0, 36, 1.6), "19.76"), (height(25.0, 37, 1.6), "20.44"), (height(25.0, 38, 1.6), "21.13"), (rise, "77.4"), (away, "123.9"))), says="77.4 123.9")


# ----- 6.3 the unit circle -----


def _by_reference(degrees):
    """Cosine and sine from the quadrant and the reference angle, as in Step 5 of lesson 6.3."""
    turn = degrees % 360
    if turn <= 90:
        ref, sx, sy = turn, 1, 1
    elif turn <= 180:
        ref, sx, sy = 180 - turn, -1, 1
    elif turn <= 270:
        ref, sx, sy = turn - 180, -1, -1
    else:
        ref, sx, sy = 360 - turn, 1, -1
    return sx * math.cos(math.radians(ref)), sy * math.sin(math.radians(ref))


@page(S + "the-unit-circle/")
def _(a):
    rad, deg, pi = math.radians, math.degrees, math.pi
    r2, r3 = math.sqrt(2), math.sqrt(3)

    def sin(x):
        return math.sin(rad(x))

    def cos(x):
        return math.cos(rad(x))

    def wheel(minutes):
        return 50 * cos(12 * minutes), 50 * sin(12 * minutes)

    every = range(-720, 721)
    # the opening: the big wheel
    a("wheel", close(360 / 30, 12) and _all(((wheel(4)[1], "37.2"), (wheel(4)[0], "33.5"), (50 * sin(180 - 132), "37.2"), (50 * cos(180 - 132), "33.5"), (50 * sin(240 - 180), "43.3"), (50 * cos(240 - 180), "25.0"))) and close(4 * 12, 48) and close(11 * 12, 132) and close(20 * 12, 240), says="Three moments took three drawings")
    # Step 1 to Step 3: the definition
    a("define", all(close(cos(x), cos(x + 360)) and close(sin(x), sin(x + 360)) for x in every) and close(cos(240), cos(600)) and close(sin(240), sin(-120)) and [(round(cos(x)), round(sin(x))) for x in (0, 90, 180, 270, 360)] == [(1, 0), (0, 1), (-1, 0), (0, -1), (1, 0)] and all(-1 <= cos(x) <= 1 and -1 <= sin(x) <= 1 for x in every), says="**sine and cosine always lie between −1 and 1**")
    # Step 4 and Step 5: sign and size
    a("reference", all(close(cos(x), _by_reference(x)[0], abs_=1e-12) and close(sin(x), _by_reference(x)[1], abs_=1e-12) for x in every) and _all(((cos(150), "-0.866"), (sin(150), "0.5"), (cos(240), "-0.5"), (sin(240), "-0.866"), (cos(315), "0.707"), (sin(315), "-0.707"), (50 * cos(240), "-25.0"), (50 * sin(240), "-43.3"))) and 1000 - 720 == 280 and -130 + 360 == 230 and close(cos(1000), cos(280)) and close(sin(-130), sin(230)), says="To the left and below, with no words needed.")
    # Step 6: symmetries
    a("mirrors", all(close(cos(-x), cos(x)) and close(sin(-x), -sin(x)) and close(cos(180 - x), -cos(x)) and close(sin(180 - x), sin(x)) and close(cos(x + 180), -cos(x)) and close(sin(x + 180), -sin(x)) and close(cos(90 - x), sin(x)) and close(sin(90 - x), cos(x)) and close(cos(x + 90), -sin(x)) and close(sin(x + 90), cos(x)) for x in every), says="a quarter turn moves the point")
    # Step 7: the special angles
    table = ((0, 0, 1, 0), (30, pi / 6, r3 / 2, 1 / 2), (45, pi / 4, r2 / 2, r2 / 2), (60, pi / 3, 1 / 2, r3 / 2), (90, pi / 2, 0, 1), (120, 2 * pi / 3, -1 / 2, r3 / 2), (135, 3 * pi / 4, -r2 / 2, r2 / 2), (150, 5 * pi / 6, -r3 / 2, 1 / 2), (180, pi, -1, 0))
    a("special", all(close(rad(x), t) and close(cos(x), c, abs_=1e-12) and close(sin(x), s, abs_=1e-12) for x, t, c, s in table) and all(close(sin(x), math.sqrt(k) / 2) for k, x in enumerate((0, 30, 45, 60, 90))) and rounds_to(r2 / 2, "0.707") and rounds_to(r3 / 2, "0.866") and close(r2 / 2, 1 / r2), says="The cosines are the same list backwards.")
    # Step 8: radians
    a("radians", _all(((math.sin(2), "0.909"), (math.cos(2), "-0.416"), (deg(2), "114.6"), (sin(2), "0.035"), (2 * pi, "6.28"))) and 90 < deg(2) < 180, says="**When an angle has no degree sign, it is in radians.**")
    # Step 9: two angles
    a("two", close(sin(30), 0.5) and close(sin(150), 0.5) and close(deg(math.asin(0.5)), 30) and all(-90 <= deg(math.asin(v / 10)) <= 90 and 0 <= deg(math.acos(v / 10)) <= 180 for v in range(-10, 11)) and all(close(sin(180 - x), sin(x)) and close(cos(360 - x), cos(x)) for x in every), says="decided by the problem and never by the calculator")
    a("formula", all(close(cos(x) ** 2 + sin(x) ** 2, 1) for x in every), says="it holds all the way round")
    # the three worked examples
    x27, y27 = wheel(27)
    a("ex1", 27 * 12 == 324 and 360 - 324 == 36 and _all(((cos(36), "0.809"), (sin(36), "0.588"), (cos(324), "0.809"), (sin(324), "-0.588"), (x27, "40.5"), (50 * 0.809, "40.5"), (y27, "-29.4"), (50 * 0.588, "29.4"), (55 + y27, "25.6"), (55 - 29.4, "25.6"), (55 + wheel(4)[1], "92.2"), (55 + wheel(11)[1], "92.2"), (math.sin(324), "-0.404"))) and close(180 - 48, 132), says="**Answer:** 40.5 m to the right of the axle and 29.4 m below it, 25.6 m above the ground.")
    a("ex2", 90 - 220 == -130 and -130 + 360 == 230 and 230 - 180 == 50 and _all(((cos(50), "0.6428"), (sin(50), "0.7660"), (120 * 0.6428, "77.1"), (120 * 0.7660, "91.9"), (120 * cos(-130), "-77.1"), (120 * sin(-130), "-91.9"), (math.hypot(77.1, 91.9), "120.0"))) and abs(120 * sin(-130)) > abs(120 * cos(-130)), says="**Answer:** 91.9 km south and 77.1 km west of the port.")
    up = deg(math.asin(0.6))
    a("ex3", close((85 - 55) / 50, 0.6) and _all(((up, "36.87"), (180 - up, "143.13"), (180 - 2 * up, "106.26"), (106.26 / 12, "8.9"), (36.87 / 12, "3.1"), (143.13 / 12, "11.9"), (55 + 50 * sin(143.13), "85.0"), (90 - 36.87, "53.13"), (53.13 / 12, "4.4"))) and close(30 / 2, 15) and 0 < 106.26 / 12 < 15, says="**Answer:** about 8.9 minutes of the 30, from 3.1 to 11.9 minutes after the start.")
    a("mistakes", _all(((cos(120), "-0.5"), (sin(120), "0.866"), (math.sin(2), "0.909"), (sin(2), "0.035"), (sin(30) ** 2, "0.25"))) and close(sin(90), 1) and 180 - 120 == 60, says="A point at 120° is high up, so its sine is large, 0.866 and not 0.5.")
    # the thirteen problems
    a(1, close(sin(150), 1 / 2) and close(cos(225), -r2 / 2) and close(sin(300), -r3 / 2) and close(cos(-60), 1 / 2) and close(math.sin(7 * pi / 6), -1 / 2) and close(math.cos(11 * pi / 6), r3 / 2) and close(sin(810), 1) and close(deg(7 * pi / 6), 210) and close(deg(11 * pi / 6), 330) and 810 - 720 == 90 and _all(((cos(225), "-0.707"), (sin(300), "-0.866"), (math.cos(11 * pi / 6), "0.866"))), says="(a) 1/2. (b) −√2/2. (c) −√3/2. (d) 1/2. (e) −1/2. (f) √3/2. (g) 1.")
    a(2, cos(100) < 0 < sin(100) and cos(200) < 0 and sin(200) < 0 and cos(350) > 0 > sin(350) and -100 + 360 == 260 and cos(-100) < 0 and sin(-100) < 0 and pi < 4 < 3 * pi / 2 and rounds_to(3 * pi / 2, "4.71") and 1000 - 720 == 280 and _all(((math.cos(4), "-0.654"), (math.sin(4), "-0.757"), (cos(1000), "0.174"), (sin(1000), "-0.985"))), says="(a) second: −, +. (b) third: −, −. (c) fourth: +, −. (d) third: −, −. (e) third: −, −. (f) fourth: +, −.")
    second = 180 - deg(math.asin(0.28))
    a(3, close(0.28**2, 0.0784) and close(1 - 0.0784, 0.9216) and close(math.sqrt(0.9216), 0.96) and close(1 - 0.6**2, 0.64) and close(math.sqrt(0.64), 0.8) and rounds_to(second, "163.7") and rounds_to(cos(163.7), "-0.960") and close(cos(second), -0.96) and close(0.0784 + 0.9216, 1), says="(a) −0.96. (b) 0.8 or −0.8: not decided by what is given.")
    a(4, _all(((sin(200), "-0.342"), (-sin(20), "-0.342"), (cos(310), "0.643"), (cos(50), "0.643"), (sin(-75), "-0.966"), (-sin(75), "-0.966"), (pi - 3, "0.1416"), (math.cos(3), "-0.990"), (-math.cos(0.1416), "-0.990"))) and pi / 2 < 3 < pi, says="(a) −sin 20° = −0.342. (b) cos 50° = 0.643. (c) −sin 75° = −0.966. (d) −cos 0.1416 = −0.990.")
    a(5, 90 - 6 * 20 == -30 and 90 - 6 * 50 == -210 and -210 + 360 == 150 and _all(((12 * cos(-30), "10.39"), (12 * sin(-30), "-6.00"), (12 * cos(150), "-10.39"), (12 * sin(150), "6.00"), (12 * cos(30), "10.39"))) and close(50 - 20, 30), says="(b) (10.39, −6.00) cm. (c) (−10.39, 6.00) cm, the opposite point.")
    east, north = 2.0 * sin(70) + 3.0 * sin(200), 2.0 * cos(70) + 3.0 * cos(200)
    a(6, all(close(cos(90 - x), sin(x)) and close(sin(90 - x), cos(x)) for x in range(360)) and _all(((2.0 * sin(70), "1.879"), (2.0 * cos(70), "0.684"), (3.0 * sin(200), "-1.026"), (3.0 * cos(200), "-2.819"), (east, "0.853"), (north, "-2.135"), (east, "0.85"), (-north, "2.14"), (math.hypot(0.853, 2.135), "2.30"), (math.hypot(east, north), "2.30"))) and 1 < math.hypot(east, north) < 5, says="(b) 0.85 km east and 2.14 km south. (c) 2.30 km.")
    blades = (-45, 75, 195)
    tips = [90 + 40 * sin(x) for x in blades]
    a(7, _all(zip([sin(x) for x in blades], ("-0.7071", "0.9659", "-0.2588"), strict=True)) and _all(zip([cos(x) for x in blades], ("0.7071", "0.2588", "-0.9659"), strict=True)) and _all(zip(tips, ("61.7", "128.6", "79.6"), strict=True)) and close(sum(sin(x) for x in blades), 0, abs_=1e-12) and close(sum(cos(x) for x in blades), 0, abs_=1e-12) and all(close(sum(sin(x + k * 120) for k in range(3)), 0, abs_=1e-12) for x in range(360)) and rounds_to((61.7 + 128.6 + 79.6) / 3, "90.0") and close(-0.7071 + 0.9659 - 0.2588, 0) and close(0.7071 + 0.2588 - 0.9659, 0), says="(a) −45°, 75° and 195°. (b) 61.7 m, 128.6 m and 79.6 m. (c) Both sums are 0.")
    a(8, close(400 + 150 * cos(60), 475) and _all(((150 * sin(60), "129.9"), (300 - 150 * sin(60), "170.1"), (300 + 150 * sin(60), "429.9"), (150 * cos(20), "141.0"), (400 + 150 * cos(200), "259.0"), (150 * sin(20), "51.3"), (300 - 150 * sin(200), "351.3"))) and 20 * 10 == 200 and close(300 - 150 * sin(-60), 300 + 150 * sin(60)), says="(a) (475, 170.1). (b) (475, 429.9), the direction −60° for the player. (c) (259.0, 351.3).")
    holes = [(60 * cos(x), 60 * sin(x)) for x in (90, 162, 234, 306, 378)]
    shown = (("0", "60.00"), ("-57.06", "18.54"), ("-35.27", "-48.54"), ("35.27", "-48.54"), ("57.06", "18.54"))
    a(9, close(360 / 5, 72) and 378 - 360 == 18 and all((abs(x) < 1e-9 if sx == "0" else rounds_to(x, sx)) and rounds_to(y, sy) for (x, y), (sx, sy) in zip(holes, shown, strict=True)) and _all(((60 * cos(18), "57.06"), (60 * sin(18), "18.54"), (60 * cos(54), "35.27"), (60 * sin(54), "48.54"), (2 * 60 * sin(36), "70.53"), (math.hypot(57.06, 60 - 18.54), "70.53"))) and close(sum(x for x, _ in holes), 0, abs_=1e-9) and close(sum(y for _, y in holes), 0, abs_=1e-9) and close(60 + 18.54 - 48.54 - 48.54 + 18.54, 0), says="(b) 70.53 mm.")
    a(10, all(close(sin(x - 90), -cos(x)) for x in every) and _all(((55 - 50 * cos(48), "21.5"), (50 * cos(48), "33.5"), (55 - 50 * cos(132), "88.5"), (55 - 50 * cos(240), "80.0"))) and close(55 - 50 * cos(0), 5) and close(55 - 50 * cos(180), 105), says="(b) 21.5 m, 88.5 m and 80.0 m. (c) 5 m at boarding and 105 m at the top.")
    a(11, 180 - 120 == 60 and close(0.80 * cos(120), -0.40) and _all(((0.80 * sin(120), "0.69"), (0.80 * cos(30), "0.69"), (0.80 * sin(30), "0.40"), (math.hypot(0.40, 0.69), "0.80"))), says="(b) (−0.40, 0.69) m.")
    a(12, close(sum(sin(k) for k in range(1, 360)), 0, abs_=1e-9) and close(sum(cos(k) for k in range(360)), 0, abs_=1e-9) and close(sum(sin(k) ** 2 for k in range(1, 90)), 44.5) and len(range(1, 45)) == 44 and close(sin(45) ** 2, 0.5) and close(89 / 2, 44.5) and close(sin(180), 0, abs_=1e-12), says="(a) 0. (b) 0. (c) 44.5.")

    def inner(p, q):
        return cos(p) * cos(q) + sin(p) * sin(q)

    def chord2(p, q):
        return (cos(p) - cos(q)) ** 2 + (sin(p) - sin(q)) ** 2

    a(13, all(close(chord2(p, q), 2 - 2 * inner(p, q)) and close(inner(p, q), cos(p - q), abs_=1e-12) for p in range(0, 360, 7) for q in range(0, 360, 11)) and close(chord2(75, 15), 1) and close(inner(75, 15), 0.5) and _all(((cos(130), "-0.6428"), (cos(70), "0.3420"), (sin(130), "0.7660"), (sin(70), "0.9397"), (cos(130) * cos(70), "-0.2198"), (sin(130) * sin(70), "0.7198"), (inner(130, 70), "0.5000"), (inner(90, 30), "0.5"))) and close(-0.2198 + 0.7198, 0.5), says="(d) It is the cosine of the difference, cos(α − β).")
    # the paper: Box and Muller
    length = math.sqrt(-2 * math.log(0.3))
    x1, x2 = length * math.cos(2 * pi * 0.7), length * math.sin(2 * pi * 0.7)
    a("paper", close(0.7 * 360, 252) and 252 - 180 == 72 and _all(((-2 * math.log(0.3), "2.408"), (length, "1.552"), (cos(72), "0.309"), (sin(72), "0.951"), (1.552 * 0.309, "0.480"), (1.552 * 0.951, "1.476"), (x1, "-0.480"), (x2, "-1.476"), (0.480**2 + 1.476**2, "2.409"), (math.exp(-2), "0.135"), (100 * math.exp(-4.5), "1.1"))) and close(x1 * x1 + x2 * x2, -2 * math.log(0.3)) and math.log(0.3) < 0, says="So 13.5% of the points lie further than 2 from the origin")
    rows = [(m, 12 * m, *wheel(m)) for m in (4, 11, 20, 27)]
    a("code", [f"{m:2d} {t:3d} {x:6.1f} {y:6.1f} {55 + y:5.1f}" for m, t, x, y in rows] == [" 4  48   33.5   37.2  92.2", "11 132  -33.5   37.2  92.2", "20 240  -25.0  -43.3  11.7", "27 324   40.5  -29.4  25.6"] and -130 % 360 == 230 and f"{x1:.3f} {x2:.3f}" == "-0.480 -1.476", says="27 324   40.5  -29.4  25.6")


# ----- 6.4 sine waves -----

_ALMANAC = {21: "8:29", 52: "10:21", 80: "12:15", 111: "14:21", 141: "16:04", 172: "16:50", 202: "16:05", 233: "14:20", 264: "12:16", 294: "10:15", 325: "8:26", 355: "7:39"}
_HOURS = {21: 8.489, 52: 10.348, 80: 12.255, 111: 14.343, 141: 16.066, 172: 16.833, 202: 16.084, 233: 14.326, 264: 12.267, 294: 10.256, 325: 8.439, 355: 7.651}


def _mins(text):
    """Minutes in a time written as hours:minutes."""
    hours, mins = text.split(":")
    return 60 * int(hours) + int(mins)


def _day_model(d, start=80):
    """The sine model of lesson 6.4 for the day in Berlin, in hours."""
    return 12.24 + 4.59 * math.sin(2 * math.pi * (d - start) / 365)


@page(S + "sine-waves/")
def _(a):
    rad, deg, pi = math.radians, math.degrees, math.pi

    def sin(x):
        return math.sin(rad(x))

    def cos(x):
        return math.cos(rad(x))

    model = {d: round(60 * _day_model(d)) for d in _ALMANAC}
    shown_model = ("8:20", "10:07", "12:14", "14:34", "16:13", "16:50", "16:12", "14:28", "12:07", "9:52", "8:12", "7:39")
    shown_off = (-9, -14, -1, 13, 9, 0, 7, 8, -9, -23, -14, 0)
    # the opening: the almanac and the first guess
    grow = _mins("16:50") - _mins("7:39")
    a("almanac", all(abs(60 * _HOURS[d] - _mins(t)) <= 0.5 for d, t in _ALMANAC.items()) and grow == 9 * 60 + 11 and 10 + 172 == 182 and rounds_to(grow / 182, "3") and rounds_to(31 * grow / 182, "94") and _mins("7:39") + 94 == _mins("9:13") and _mins("9:13") - _mins("8:29") == 44 and _mins("8:29") - _mins("7:39") == 50 and _mins("12:15") - _mins("10:21") == 114 and _mins("16:50") - _mins("16:04") == 46, says="The guess is wrong by 44 minutes")
    # Step 1: the wave from the circle
    a("wave", [round(sin(x)) for x in (0, 90, 180, 270, 360)] == [0, 1, 0, -1, 0] and all(close(sin(x + 180), -sin(x)) and close(sin(x + 90), cos(x)) and close(sin(x + 360), sin(x)) for x in range(360)), says="it begins at the top")
    # Step 2: midline and amplitude
    a("midline", _all((((16.83 + 7.65) / 2, "12.24"), ((16.83 - 7.65) / 2, "4.59"), (16.83 - 7.65, "9.18"), (_mins("16:50") / 60, "16.83"), (_mins("7:39") / 60, "7.65"))), says="The amplitude is half of the full swing.")
    # Step 3: period and frequency
    a("period", _all(((2 * pi * 50, "314"), (1000 / 440, "2.27"), (2 * pi * 440, "2765"), (2 * pi / 30, "0.209"), (2 * pi / 365, "0.0172"), (2 * pi / 4, "1.57"), (4 / (2 * pi), "0.64"))) and close(1 / 0.02, 50) and close(60 / 30, 2), says="**The number in front of t is not the frequency.**")
    # Step 4: the start
    angle21 = 2 * pi * (21 - 80) / 365
    a("start", _all(((angle21, "-1.016"), (deg(angle21), "-58.2"), (math.sin(angle21), "-0.850"), (12.24 - 4.59 * 0.850, "8.34"), (_day_model(21), "8.34"))) and model[21] == _mins("8:20") and _mins("8:29") - model[21] == 9, says="The model is 9 minutes off where the straight-line guess was 44 minutes off.")
    # Step 5: the phase
    a("phase", _all(((-2 * pi * 80 / 365, "-1.377"), (deg(-2 * pi * 80 / 365), "-78.9"))) and all(close(_day_model(d), 12.24 + 4.59 * math.sin(2 * pi / 365 * d - 2 * pi * 80 / 365)) for d in range(366)) and all(close(sin(x + 90), cos(x)) for x in range(360)), says="The phase is an angle. The shift is a time.")
    # Step 6: the model against the almanac
    a("fit", tuple(f"{m // 60}:{m % 60:02d}" for m in model.values()) == shown_model and tuple(model[d] - _mins(t) for d, t in _ALMANAC.items()) == shown_off and max(abs(x) for x in shown_off) == 23 and sum(abs(x) <= 15 for x in shown_off) == 11, says="23 minutes off in October")
    # Step 7: the fastest change
    a("rate", _all(((4.59 * 2 * pi / 365, "0.079"), (60 * 4.59 * 2 * pi / 365, "4.7"))) and all(abs(math.sin(x) - x) < 0.001 for x in (0.05, 0.1, 0.15)), says="the fastest rate of change of a sine wave is")
    a("formula", close(1000 * 0.02 / 4, 5) and close(365 / 4 / 30.4, 3, rel=0.01) and all(close(-sin(x), sin(x + 180)) for x in range(360)), says="a quarter of a turn is 5 ms for the socket and three months for the year")
    # the three worked examples
    w = 100 * pi
    first = math.asin(200 / 325)
    a("ex1", _all(((w, "314.2"), (w * 0.003, "0.942"), (deg(w * 0.003), "54"), (math.sin(0.942), "0.809"), (325 * 0.809, "262.9"), (325 * math.sin(w * 0.003), "262.9"), (200 / 325, "0.6154"), (first, "0.6629"), (pi - 0.6629, "2.4787"), (1000 * 0.6629 / w, "2.11"), (1000 * 2.4787 / w, "7.89"), ((2.11 + 7.89) / 2, "5.00"), (sin(0.942), "0.016"), (325 * sin(0.942), "5"))) and close(2 * pi / w, 0.02) and close(1 / 0.02, 50) and close(325 * math.sin(w * 0.00211), 200, rel=0.002), says="**Answer:** amplitude 325 V, period 20 ms, frequency 50 Hz.")

    def lungs(t):
        return 2.65 + 0.25 * math.sin(2 * pi * (t - 1.25) / 5)

    a("ex2", close((2.9 + 2.4) / 2, 2.65) and close((2.9 - 2.4) / 2, 0.25) and close(60 / 12, 5) and close(5 / 4, 1.25) and _all(((2 * pi * (-0.25) / 5, "-0.314"), (math.sin(-0.314), "-0.309"), (2.65 - 0.25 * 0.309, "2.57"), (lungs(1), "2.57"), (lungs(1) - 2.4, "0.17"))) and close(lungs(0), 2.4) and close(lungs(2.5), 2.9) and all(close(lungs(t / 10), 2.65 - 0.25 * math.cos(2 * pi * t / 50)) for t in range(100)) and 0.3 < (lungs(1) - 2.4) / 0.5 < 0.37 and close(1 / 2.5, 2 / 5), says="and $$V(1) = 2.57$$ L.")
    om = 2 * pi / 365
    a("ex3", _all(((om, "0.017214"), (om * 80, "1.377"), (0.017214 * 172 - 1.377, "1.584"), (pi / 2, "1.571"), (math.sin(1.584), "1.000"), (12.24 + 4.59, "16.83"), (0.017214 * 172 - 80, "-77.04"), (12.24 + 4.59 * math.sin(0.017214 * 172 - 80), "7.66"), (12.24 + 4.59 * math.sin(0.017214 * 80 - 80), "12.62"))) and 12 < 80 / (2 * pi) < 13, says="**Answer:** c = 12.24 h, A = 4.59 h, ω = 0.017214 rad a day and φ = −1.377 rad.")
    a("mistakes", close(4 / 2, 2) and rounds_to(4 / (2 * pi), "0.64"), says="A tide that rises and falls by 4 m has the amplitude 2 m.")
    # the thirteen problems
    a(1, _all(((pi, "3.14"), (1 / pi, "0.318"), (1 / 12, "0.083"))) and close(2 * pi / (100 * pi), 0.02) and close(2 * pi / (pi / 6), 12) and close(2 - 0.5, 1.5) and close(20 - 8, 12) and close(20 + 8, 28) and close(20 - 8 * math.sin(pi / 6 * 3), 12), says="In (d) the amplitude is 8 and not −8.")

    def p2(t):
        return 2 * math.sin(pi * t / 4) + 1

    a(2, close(2 * pi / (pi / 4), 8) and [round(p2(t), 9) for t in (0, 2, 4, 6, 8)] == [1, 3, 1, -1, 1] and rounds_to(p2(1), "2.41") and rounds_to(2 * 0.707 + 1, "2.41") and p2(1) > 2, says="the points (0, 1), (2, 3), (4, 1), (6, −1) and (8, 1)")

    def p3(t, shift=0.0):
        return -1 + 4 * math.sin(2 * pi * (t - shift) / 10)

    a(3, close(p3(0), -1) and p3(0.1) > -1 and close(-1 + 4 * math.cos(0), 3) and close(-1 - 4 * math.cos(0), -5) and close(p3(3, 3), -1) and p3(3.1, 3) > -1 and all(close(-1 - 4 * math.cos(2 * pi * t / 10), p3(t, 2.5)) for t in range(20)), says="For example (c) is also")
    a(4, _all(((pi / 6, "0.524"),)) and close((pi / 3) / 2, pi / 6) and close(1.2 / 3, 0.4) and all(close(math.sin(2 * t + pi / 3), math.sin(2 * (t + pi / 6))) and close(math.sin(3 * t - 1.2), math.sin(3 * (t - 0.4))) for t in range(10)), says="(a) π/6 ≈ 0.524. (b) To the right by 0.4. (c) Not enough is given")
    a(5, _all(((1 / 440, "0.00227"), (1000 / 440, "2.27"), (1000 / 880, "1.14"), (44100 / 440, "100.2"), (44100 / 15000, "2.94"), (440 * 2.27, "999"))), says="(a) 2.27 ms. (b) 1.14 ms. (c) About 100 values, and 2.94 values.")

    def temp(d):
        return 9.5 + 10.5 * math.sin(2 * pi * (d - 110) / 365)

    warm = deg(math.asin(5.5 / 10.5))
    a(6, close(110 + 365 / 4, 201.25) and close(201.25 + 365 / 2, 383.75) and close(383.75 - 365, 18.75) and close(temp(201.25), 20.0) and close(temp(18.75), -1.0) and _all(((2 * pi * (15 - 110) / 365, "-1.635"), (deg(2 * pi * (15 - 110) / 365), "-93.7"), (math.sin(2 * pi * (15 - 110) / 365), "-0.998"), (9.5 - 10.5 * 0.998, "-1.0"), (temp(15), "-1.0"), (5.5 / 10.5, "0.5238"), (warm, "31.59"), (180 - warm, "148.41"), (31.59 / 360 * 365, "32.0"), (148.41 / 360 * 365, "150.5"), (150.5 - 32.0, "118"), (10.5 * 2 * pi / 365, "0.18"), (7 * 10.5 * 2 * pi / 365, "1.3"), ((142.0 + 260.5) / 2, "201.25"))) and close(temp(142.0), 15, rel=0.002) and close(temp(260.5), 15, rel=0.002) and 31 + 28 + 31 + 30 + 22 == 142 and 243 + 17 == 260 and 181 + 20 == 201 and 90 + 20 == 110, says="(a) 20 July with 20.0 °C and 19 January with −1.0 °C. (b) −1.0 °C. (c) About 118 days.")

    def car(t):
        return 4 * math.sin(2 * pi * 1.2 * t)

    a(7, _all(((1 / 1.2, "0.83"), (2 * pi * 0.12, "0.754"), (math.sin(0.754), "0.685"), (4 * 0.685, "2.74"), (car(0.1), "2.74"), (2 * pi * 0.6, "3.770"), (deg(2 * pi * 0.6), "216"), (-4 * sin(36), "-2.35"), (car(0.5), "-2.35"), (4 * 2 * pi * 1.2, "30.2"))) and 216 - 180 == 36, says="(a) 0.83 s. (b) 2.74 cm above and 2.35 cm below the rest position. (c) 30.2 cm/s")

    def sun(d):
        return 40 + 23.44 * math.sin(2 * pi * (d - 80) / 365)

    a(8, close(40 + 23.44, 63.44) and close(40 - 23.44, 16.56) and _all(((2 * pi * (35 - 80) / 365, "-0.775"), (deg(2 * pi * (35 - 80) / 365), "-44.4"), (math.sin(2 * pi * (35 - 80) / 365), "-0.699"), (40 - 23.44 * 0.699, "23.6"), (sun(35), "23.6"), (1 / math.tan(rad(63.44)), "0.50"), (1 / math.tan(rad(16.56)), "3.36"), ((16.56 + 40) / 2, "28.3"))) and close(90 - 50, 40) and 10 + 35 == 45 and 10 + 80 == 90, says="(a) 63.44° and 16.56°. (b) 23.6°. (c) 0.50 m and 3.36 m.")
    late = 0.20 / 343
    a(9, _all(((late, "0.000583"), (1000 * late, "0.583"), (0.583 / 2, "0.2915"), (0.2915 * 360, "104.9"), (0.2915 * 2 * pi, "1.83"), (2 * pi * 500 * 0.000583, "1.83"), (343 / (2 * 0.20), "857.5"), (1000 / 1715, "0.583"))) and close(343 / 0.20, 1715) and close(1000 / 500, 2), says="(a) 0.583 ms. (b) 0.2915 of a period, 104.9°, 1.83 rad. (c) 857.5 Hz.")

    def p10(t):
        return 3 + 4 * math.cos(2 * pi * (t - 2) / 12)

    a(10, close((7 + -1) / 2, 3) and close((7 - -1) / 2, 4) and 2 * (8 - 2) == 12 and close(p10(2), 7) and close(p10(8), -1) and close(p10(0), 5) and close(p10(5), 3) and all(close(p10(t), 3 + 4 * math.sin(2 * pi * (t + 1) / 12)) for t in range(-2, 17)) and close(360 / 12, 30) and close(deg(2 * pi * 3 / 12), 90), says="(c) 5 and 3.")
    a(11, _all(((2 * pi / 4, "1.571"), (4 / (2 * pi), "0.637"), (8 * pi, "25.13"), (deg(4 * 0.25), "57"))), says="(b) 0.637 Hz and 1.571 s. (c) sin(8πt).")
    squares = [sin(30 * k) ** 2 for k in range(12)]
    a(12, [round(x, 2) for x in squares] == [0, 0.25, 0.75, 1, 0.75, 0.25, 0, 0.25, 0.75, 1, 0.75, 0.25] and close(sum(squares), 6) and close(6 / 12, 0.5) and close(325**2 / 2, 52812.5) and _all(((math.sqrt(52812.5), "229.8"), (325 / math.sqrt(2), "229.8"), (230 * math.sqrt(2), "325.3"))) and close(sum(sin(k) ** 2 for k in range(360)) / 360, 0.5), says="(c) 52,812.5, and 229.8 V.")

    def lake(x, t):
        return 0.6 * math.sin(2 * pi * x / 25 - 2 * pi * t / 4)

    a(13, all(close(lake(0, t / 4), -0.6 * math.sin(2 * pi * t / 16)) and close(lake(6.25 + 6.25 * t / 4, t / 4), 0.6) for t in range(20)) and close(lake(12.5, 1), 0.6) and close(25 / 4, 6.25) and rounds_to(343 / 440, "0.78") and close(2 * pi * 12.5 / 25 - 2 * pi / 4, pi / 2) and all(close(lake(x + 25, 0.3), lake(x, 0.3)) for x in range(8)), says="(c) At x = 6.25 + 6.25t, moving at 6.25 m/s.")
    # the paper: Shannon's sampling theorem
    seven = [math.sin(2 * pi * 7 * k / 8) for k in range(8)]
    one = [-math.sin(2 * pi * k / 8) for k in range(8)]
    a("paper", all(close(x, y, abs_=1e-9) for x, y in zip(seven, one, strict=True)) and [round(x, 3) for x in seven] == [0, -0.707, -1, -0.707, 0, 0.707, 1, 0.707] and [315 * k for k in range(8)] == [0, 315, 630, 945, 1260, 1575, 1890, 2205] and close(1 / (2 * 4), 1 / 8) and close(44100 / 2, 22050) and 44100 / 15000 > 2 and close(7 / 8, 1 - 1 / 8), says="the wave of 7 Hz has exactly the values of a wave of 1 Hz turned upside down")

    def worst(start):
        return max(abs(round(60 * _day_model(d, start)) - _mins(t)) for d, t in _ALMANAC.items())

    best = min(range(60, 101), key=worst)
    a("code", worst(80) == 23 and best == 81 and worst(81) == 19 and [f"{d:3d} {t:>5} {model[d] // 60:2d}:{model[d] % 60:02d} {model[d] - _mins(t):+3d}" for d, t in _ALMANAC.items()][3] == "111 14:21 14:34 +13", says="Moving the start by one day brings the worst difference down from 23 to 19 minutes.")


# ----- 6.5 tangent and the reciprocal functions -----


def _kasten_young(z):
    """The air mass over a round Earth by the formula of Kasten and Young (1989), z in degrees."""
    return 1 / (math.cos(math.radians(z)) + 0.50572 * (96.07995 - z) ** -1.6364)


@page(S + "tangent-and-reciprocal-functions/")
def _(a):
    rad, deg, pi = math.radians, math.degrees, math.pi

    def tan(x):
        return math.tan(rad(x))

    def sec(x):
        return 1 / math.cos(rad(x))

    def csc(x):
        return 1 / math.sin(rad(x))

    def cot(x):
        return math.cos(rad(x)) / math.sin(rad(x))

    def atan(v):
        return deg(math.atan(v))

    # the opening: the lighthouse
    spots = [2 * tan(15 * t) for t in range(6)]
    gains = [spots[t] - spots[t - 1] for t in range(1, 6)]
    a("opening", _all(tuple(zip(spots[1:], ("0.536", "1.155", "2.000", "3.464", "7.464"), strict=True)) + tuple(zip(gains, ("0.536", "0.619", "0.845", "1.464", "4.000"), strict=True)) + ((5 * 0.536, "2.68"), (2 * tan(88.5), "76"), (2 * tan(89.85), "764"), (2 * tan(105), "-7.46"))) and close(360 / 24, 15) and close(15 * 5.9, 88.5) and close(15 * 5.99, 89.85), says="After 5 seconds the spot is 7.46 km from P, not 2.68 km.")
    # Step 1: the wall
    a("wall", _all(((tan(35), "0.70"), (tan(60), "1.73"), (tan(120), "-1.73"))), says="So the height on the wall **is** the slope.")
    # Step 2: next to 90 degrees
    near = ((80, "5.67"), (85, "11.43"), (89, "57.29"), (89.9, "573.0"), (89.99, "5730"), (90.01, "-5730"), (91, "-57.29"), (95, "-11.43"))
    a("near90", all(rounds_to(tan(x), s) for x, s in near) and _all(((deg(1), "57.3"), (57.3 / 5, "11.46"), (57.3 / 0.1, "573"))) and all(close(tan(90 - e), 57.2958 / e, rel=0.003) for e in (5, 1, 0.1, 0.01)), says="Already 5° before 90° the rule gives 11.46 where the tangent is 11.43.")
    # Step 3: signs, period, special values
    signs = {45: "+", 135: "-", 225: "+", 315: "-"}
    a("period", all((tan(x) > 0) == (s == "+") for x, s in signs.items()) and all(close(tan(x + 180), tan(x)) and close(tan(-x), -tan(x)) and close(tan(180 - x), -tan(x)) for x in (10, 35, 70, 130, 200, 310)) and _all(((1 / math.sqrt(3), "0.577"), (math.sqrt(3), "1.732"), (tan(210), "0.577"))) and close(tan(135), -1) and close(24 / 2, 12), says="Its **period is 180°**, or π.")
    # Step 4: the graph and the lighthouse formula
    a("graph", close(pi / (pi / 12), 12) and all(close(2 * math.tan(pi * t / 12), 2 * tan(15 * t)) for t in (1, 2, 3, 4, 5, 7)) and close(2 * math.tan(pi * 3 / 12), 2) and close(pi * 6 / 12, pi / 2) and close(pi * 18 / 12, pi / 2 + pi) and close(tan(45), 1) and close(tan(-45), -1) and abs(math.sin(pi * 12 / 12)) < 1e-12, says="The asymptotes are where the bracket is $$\\tfrac{\\pi}{2}$$ plus a multiple of π: at 6, 18 and 30 seconds.")
    # Step 5: the secant
    a("secant", close(2 * sec(60), 4) and rounds_to(2 * sec(75), "7.73") and close(1 / 0.5, 2) and close(1 / 0.1, 10) and all(abs(sec(x)) >= 1 for x in range(0, 360, 7)) and all(close(sec(x + 360), sec(x)) for x in (20, 100, 200)) and sec(120) < 0 and close(sec(120) * math.cos(rad(120)), 1) and close(sec(120) * math.sin(rad(120)), tan(120)), says="The secant **never** takes a value between −1 and 1.")
    # Step 6: cosecant and cotangent
    a("cot", _all(((cot(30), "1.73"), (cot(10), "5.67"), (cot(1), "57.3"), (cot(120), "-0.58"))) and close(cot(45), 1) and all(close(cot(x), tan(90 - x)) and close(csc(x), sec(90 - x)) for x in (10, 35, 70, 130, 200)) and abs(cot(90)) < 1e-12, says="But at 90° the tangent has no value, while $$\\cot 90° = \\tfrac{0}{1} = 0$$ is a perfectly good number")
    # Step 7: three triangles
    a("triangles", all(close(1 + tan(x) ** 2, sec(x) ** 2) and close(cot(x) ** 2 + 1, csc(x) ** 2) for x in (20, 35, 100, 250, 340)) and close(1 + 2.4**2, 6.76) and close(math.sqrt(6.76), 2.6) and _all(((-1 / 2.6, "-0.385"), (2.4 * -1 / 2.6, "-0.923"))) and close((5 / 13) ** 2 + (12 / 13) ** 2, 1) and close(12 / 5, 2.4), says="$$\\sec^2\\theta = 1 + 2.4^2 = 6.76 \\qquad \\sec\\theta = -2.6$$")
    # Step 8: the table and the calculator
    a("six", rounds_to(sec(35), "1.221") and close(csc(30), 2) and close(deg(math.asin(0.5)), 30) and all(close(tan(x + 180), tan(x)) and close(cot(x + 180), cot(x)) and close(csc(x + 360), csc(x)) for x in (25, 110)) and all(abs(csc(x)) >= 1 for x in range(1, 360, 7) if x % 180), says="Only the power −1 is read differently.")
    a("formula", all(close(math.cos(rad(x)) / math.cos(rad(x)), 1) and close(math.sin(rad(x)) / math.cos(rad(x)), tan(x)) and close(math.cos(rad(x)) / math.sin(rad(x)), cot(x)) for x in (20, 35, 70)) and close(1 / 0.5, 2) and close(1 / 0.8, 1.25) and abs(tan(85) - 57.3 / 5) / tan(85) < 0.005, says="The table of Step 2 shows that 5° is small enough for two digits.")
    # the three worked examples
    a("ex1", _all(((tan(35), "0.7002"), (4 * tan(35), "2.80"), (math.cos(rad(35)), "0.8192"), (4 * sec(35), "4.88"), (4 * sec(35), "4.883"), (2 * 4.883 * 10, "97.7"), (4.0**2 + 2.80**2, "23.84"), (math.sqrt(23.84), "4.88"), (80 * sec(35), "97.7"), (sec(35), "1.221"), (100 * (sec(35) - 1), "22"))), says="**Answer:** the ridge is 2.80 m above the walls, a rafter is 4.88 m long, and the roof has 97.7 m².")
    crane = atan(4 / 1.5)
    a("ex2", close(360 / 40, 9) and close(pi / (pi / 20), 20) and _all(((4 / 1.5, "2.667"), (crane, "69.44"), (crane / 9, "7.72"), (crane / 9, "7.716"), ((crane + 180) / 9, "27.72"), (crane + 180, "249.44"), (crane + 360, "429.44"), (1.5 * tan(9 * 7.716), "4.00"), (1.5 * sec(69.44), "4.27"), (math.hypot(1.5, 4.0), "4.27"))) and close(1.5 * tan(9 * 5), 1.5) and close(1.5 * tan(9 * 25), 1.5) and close(1.5 * tan(9 * 15), -1.5) and close(1.5 * tan(9 * 35), -1.5) and (crane + 360) / 9 > 40 and all(close(1.5 * math.tan(pi * t / 20), 1.5 * tan(9 * t)) for t in (2, 5, 7, 13)), says="The spot passes the crane after 7.72 s and after 27.72 s.")
    table = {60: ("2.00", "1.99"), 80: ("5.76", "5.59"), 85: ("11.47", "10.31"), 89: ("57.30", "26.31")}
    a("ex3", _all(((1 / 1.5, "0.6667"), (deg(math.acos(1 / 1.5)), "48.19"), (90 - 48.19, "41.81"), (57.3 / 5, "11.46"), (_kasten_young(90), "37.92"))) and all(rounds_to(sec(z), s) and rounds_to(_kasten_young(z), k) for z, (s, k) in table.items()) and _all(((100 * (sec(60) / _kasten_young(60) - 1), "0.3"), (100 * (sec(80) / _kasten_young(80) - 1), "3"), (100 * (sec(85) / _kasten_young(85) - 1), "11"), (100 * (sec(89) / _kasten_young(89) - 1), "118"))) and sec(89) > 2 * _kasten_young(89) and close(sec(85) / _kasten_young(85), 1.1, rel=0.02), says="Over a round Earth the last two are about 10.3 and 26, and the air mass at sunset is about 38.")
    a("mistakes", close(csc(30), 2) and abs(cot(90)) < 1e-12 and math.tan(pi / 2) > 1e16 and math.tan(pi / 2) < 2e16, says="it answers with something like 16 followed by fifteen more digits")
    # the thirteen problems
    a(1, close(tan(135), -1) and close(sec(60), 2) and close(csc(210), -2) and abs(cot(90)) < 1e-12 and close(sec(180), -1) and close(cot(315), -1) and close(math.tan(2 * pi / 3), -math.sqrt(3)) and close(1 / math.cos(5 * pi / 4), -math.sqrt(2)) and abs(math.cos(rad(270))) < 1e-12 and abs(math.sin(0)) < 1e-12 and _all(((math.sqrt(3), "1.732"), (math.sqrt(2), "1.414"), (math.sin(rad(120)), "0.866"), (math.sin(rad(135)), "0.707"))), says="**Answer:** (a) −1. (b) 2. (c) −2. (d) 0. (e) None. (f) −1. (g) −1. (h) None. (i) $$-\\sqrt{3}$$. (j) $$-\\sqrt{2}$$.")
    a(2, all(close(tan(2 * (x + 90)), tan(2 * x)) and close(sec((x + 720) / 2), sec(x / 2)) and close(cot(x + 180 - 30), cot(x - 30)) for x in (7, 50, 111)) and all(close(1 / math.sin(pi * (t + 2)), 1 / math.sin(pi * t)) for t in (0.3, 0.8, 1.4)) and all(abs(math.cos(rad(2 * (45 + 90 * k)))) < 1e-9 and abs(math.cos(rad((180 + 360 * k) / 2))) < 1e-9 and abs(math.sin(pi * k)) < 1e-9 and abs(math.sin(rad(30 + 180 * k - 30))) < 1e-9 for k in range(-2, 3)), says="**Answer:** (a) 90°, and $$45° + k \\cdot 90°$$. (b) 720°, and $$180° + k \\cdot 360°$$. (c) 2, and every whole number. (d) 180°, and $$30° + k \\cdot 180°$$.")
    q2 = 180 + atan(-0.75)
    q4 = -deg(math.acos(1 / 3))
    a(3, 90 < q2 < 180 and close(1 + 0.75**2, 1.5625) and close(sec(q2), -1.25) and close(math.cos(rad(q2)), -0.8) and close(math.sin(rad(q2)), 0.6) and _all(((cot(q2), "-1.333"), (csc(q2), "1.667"), (tan(q4), "-2.828"), (math.sin(rad(q4)), "-0.943"), (0.943**2, "0.889"), (0.333**2, "0.111"))) and close(sec(q4), 3) and close(3**2 - 1, 8) and close(1 / 0.8, 1.25), says="(b) tan θ = −2.828 and sin θ = −0.943. (c) There is no such angle.")

    def p4(t):
        return 3 * math.tan(pi * t / 4)

    a(4, close(pi / 4 * 4, pi) and close(p4(1), 3) and abs(p4(0)) < 1e-12 and abs(p4(4)) < 1e-9 and rounds_to(p4(1.5), "7.24") and close(p4(3), -3) and close(p4(-1), -3) and close(pi * 2 / 4, pi / 2) and close(pi * 6 / 4, pi / 2 + pi) and rounds_to(deg(pi * 1.5 / 4), "67.5"), says="(b) The asymptote at t = 6 and the zero at t = 4. (c) 7.24 and −3.")
    a(5, all(close(sec(x), 2) for x in (60, 300)) and all(close(csc(x), -2) for x in (210, 330)) and all(close(cot(x), 1) for x in (45, 225)) and all(abs(tan(x)) < 1e-12 for x in (0, 180)) and all(abs(cot(x)) < 1e-12 for x in (90, 270)) and 1 / 0.5 > 1, says="**Answer:** (a) 60° and 300°. (b) 210° and 330°. (c) 45° and 225°. (d) None. (e) 0° and 180°. (f) 90° and 270°.")
    lat = math.sin(rad(52))
    lines = [atan(lat * tan(15 * h)) for h in (1, 2, 3, 4, 5)]
    seven = atan(lat * tan(105))
    a(6, rounds_to(lat, "0.7880") and _all(tuple(zip(lines, ("11.92", "24.46", "38.24", "53.77", "71.22"), strict=True)) + tuple(zip((tan(15 * h) for h in (1, 2, 4, 5)), ("0.2679", "0.5774", "1.7321", "3.7321"), strict=True)) + tuple(zip((lat * tan(15 * h) for h in (1, 2, 3, 4, 5)), ("0.2111", "0.4550", "0.7880", "1.3649", "2.9409"), strict=True)) + ((seven, "-71.22"), (seven + 180, "108.78"), (24.46 - 11.92, "12.54"), (38.24 - 24.46, "13.78"), (53.77 - 38.24, "15.53"), (71.22 - 53.77, "17.45"))) and close(90 - 71.22, 108.78 - 90) and atan(lat * tan(89.999)) > 89.99, says="**Answer:** (a) 11.92°, 24.46° and 38.24°. (b) 53.77° and 71.22°. (c) No value. The line is at 90° to the noon line. (d) At 108.78°.")
    a(7, _all(((sec(30), "1.155"), (sec(72), "3.236"), (sec(72) ** 2, "10.47"), (sec(15) ** 2, "1.07"), (2.17 * 10.47, "22.7"), (30.4 * 1.07, "32.5"), (22.7 / 32.5, "0.70"), (30.4 / 2.17, "14"), (deg(math.acos(1 / 3)), "70.53"), (1 / 3, "0.3333"))) and close(sec(60), 2) and close(sec(0), 1), says="(b) 10.47 and 1.07. (c) On the map Greenland looks 0.70 times as large as Africa. In truth Africa is 14 times as large. (d) 70.53°.")
    a(8, _all(((11 * csc(30), "22.0"), (11 * csc(10), "63.35"), (11 * csc(3), "210.2"), (11 * cot(30), "19.05"), (11 * cot(10), "62.38"), (11 * cot(3), "209.9"), (63.35 / 22.0, "2.88"), (2.88**2, "8.29"), ((csc(10) / csc(30)) ** 2, "8.29"), (11 * csc(1), "630"), (math.sqrt(2 * 6371 * 11), "374"), (math.hypot(19.05, 11), "22.0"))), says="(b) 8.29 times.")
    v80 = 80 / 3.6
    a(9, _all(((v80, "22.22"), (v80**2, "493.8"), (9.81 * 120, "1177.2"), (v80**2 / (9.81 * 120), "0.4195"), (atan(v80**2 / 1177.2), "22.76"), (4 * v80**2 / 1177.2, "1.678"), (atan(4 * v80**2 / 1177.2), "59.21"), (59.21 / 22.76, "2.6"), (tan(40), "0.8391"), (9.81 * 150 * 0.8391, "1234.7"), (math.sqrt(1234.7), "35.14"), (3.6 * 35.14, "126.5"), (3.6 * math.sqrt(9.81 * 150 * tan(89)), "1045"))), says="**Answer:** (a) 22.76°. (b) 59.21°, which is not double. (c) 126.5 km/h.")
    a(10, _all(((atan(1 / 40), "1.43"), (10000 / 15, "667"), (57.3 / 1.43, "40.1"))) and close(cot(atan(1 / 40)), 40) and 1200 * 40 == 48000 and close(10000 / 40, 250) and 600 - 250 == 350 and 350 - 300 == 50 and 600 * 15 == 9000 and 10000 / 15 > 600, says="(b) 1.43°. (c) 48 km. (d) The glider gets over with 50 m to spare. The hang glider is on the ground after 9 km.")
    a(11, all(abs(cot(90 + 180 * k)) < 1e-9 for k in range(-2, 3)) and all(close(tan(x) * cot(x), 1) for x in (10, 80, 100, 170, 200, 290, 350)), says="(b) $$x = 90° + k \\cdot 180°$$. (c) For every angle that is not a multiple of 90°.")
    k73 = 9.81 * 4.2**2 / (2 * 7.3**2)
    disc = 4.2**2 - 4 * 1.6236 * 2.5736
    steep, flat = (4.2 + 0.962) / 3.2472, (4.2 - 0.962) / 3.2472
    k70 = 9.81 * 4.2**2 / (2 * 7.0**2)
    a(12, close(3.05 - 2.10, 0.95) and _all(((9.81 * 4.2**2, "173.05"), (2 * 7.3**2, "106.58"), (k73, "1.6236"), (k73 + 0.95, "2.5736"), (disc, "0.926"), (math.sqrt(0.926), "0.962"), (2 * 1.6236, "3.2472"), (steep, "1.5897"), (flat, "0.9972"), (atan(1.5897), "57.83"), (atan(0.9972), "44.92"), (k70, "1.7658"), (k70 + 0.95, "2.7158"), (4.2**2 - 4 * 1.7658 * 2.7158, "-1.54"), (4.2 * 0.9972, "4.188"), (1.6236 * (1 + 0.9972**2), "3.238"), (4.188 - 3.238, "0.95"))) and close(2 * 7.0**2, 98) and all(close(4.2 * t - k73 * sec(atan(t)) ** 2, 0.95, rel=0.001) for t in (steep, flat)), says="(b) T = 1.5897 or 0.9972, which is 57.83° or 44.92°. (c) No angle is enough.")
    w = 2 * pi / 24
    light = 299792 / (2 * 0.2618)
    a(13, _all(((w, "0.2618"), (2 * 0.2618, "0.524"), (2 * 0.2618 * 4, "2.094"), (2.094 / 0.524, "4.0"), (math.sqrt(light), "756.7"), (2 * 756.7, "1513"), (deg(math.acos(1 / 756.7)), "89.924"), (2 * tan(58.5), "3.264"), (2 * tan(61.5), "3.684"), (3.684 - 3.264, "0.420"), (0.420 / 0.2, "2.10"))) and close(light, 572560, rel=1e-5) and close(sec(60) ** 2, 4) and close(15 * 3.9, 58.5) and close(15 * 4.1, 61.5) and close(math.sqrt(756.7**2 - 1), 756.7, rel=1e-5) and close((tan(60.001) - tan(59.999)) / rad(0.002), sec(60) ** 2, rel=1e-4), says="(c) 0.524 km/s and 2.094 km/s. (d) About 1,513 km from P, at 89.924°. No law is broken.")
    # the paper: Kannala and Brandt
    angles = (10, 30, 45, 60, 80, 89)
    a("paper", _all(tuple(zip((4 * tan(x) for x in angles), ("0.71", "2.31", "4.00", "6.93", "22.69", "229.2"), strict=True)) + tuple(zip((4 * rad(x) for x in (*angles, 90)), ("0.70", "2.09", "3.14", "4.19", "5.59", "6.21", "6.28"), strict=True)) + ((0.5 + 0.5**3 / 3, "0.5417"), (0.5 + 0.5**3 / 3 + 2 * 0.5**5 / 15, "0.5458"), (math.tan(0.5), "0.5463"), (4 * tan(80), "23"), (tan(85), "11.43"), (100 * (tan(10) / rad(10) - 1), "1"))), says="At 0.5 rad the first two terms give 0.5417 and the first three give 0.5458")
    # the code
    big = 2 * math.tan(2 * pi * 6 / 24)
    a("code", f"{big:.3f}" == "32662478706390740.000" and rounds_to(big / 9.461e12, "3452") and rounds_to(1e17 * (pi / 2 - 1.5707963267948966), "0") and 5e-17 < abs(math.cos(pi / 2)) < 7e-17 and rounds_to(1 / math.cos(pi / 2) / 1e16, "1.6") and f"{1 / math.cos(rad(90)):.2f}" == "16331239353195370.00" and f"{_kasten_young(89):.2f}" == "26.31", says="32,662,478,706,390,740 km, which is some 3,500 light years")


# ----- 6.6 inverse trigonometric functions -----


@page(S + "inverse-trigonometric-functions/")
def _(a):
    rad, deg, pi, sqrt = math.radians, math.degrees, math.pi, math.sqrt

    def sin(x):
        return math.sin(rad(x))

    def cos(x):
        return math.cos(rad(x))

    def tan(x):
        return math.tan(rad(x))

    def asin(v):
        return deg(math.asin(v))

    def acos(v):
        return deg(math.acos(v))

    def atan(v):
        return deg(math.atan(v))

    def atan2(y, x):
        return deg(math.atan2(y, x))

    def table(y, x):
        """atan2 by the table of Step 8, from the plain arctangent."""
        if x > 0:
            return atan(y / x)
        if x < 0:
            return atan(y / x) + (180 if y >= 0 else -180)
        return 90 if y > 0 else -90

    # the opening: the helicopter
    a("opening", _all(((9.6 / 7.2, "1.3333"), (atan(1.3333), "53.13"), (90 - 53.13, "36.87"))) and close(atan(-9.6 / -7.2), atan(9.6 / 7.2)), says="so the app shows 36.87°")
    # Step 1: many angles with one sine
    a("many", _all(((asin(0.6), "36.87"), (180 - 36.87, "143.13"), (36.87 + 360, "396.87"), (143.13 - 360, "-216.87"))) and all(rounds_to(sin(x), "0.600") for x in (36.87, 143.13, 396.87, -216.87)) and close(3**2, (-3) ** 2), says="at 36.87° and at 143.13°")
    # Step 2: the arcsine
    a("arcsin", _all(((asin(-1), "-90"), (asin(-0.6), "-36.87"), (asin(0), "0"), (asin(0.5), "30"), (asin(0.6), "36.87"), (asin(1), "90"))) and all(close(asin(-x), -asin(x)) for x in (0.1, 0.5, 0.6, 0.93, 1)) and all(asin(x / 20) < asin((x + 1) / 20) for x in range(-20, 20)), says="A negative number gives a negative angle")
    # Step 3: the arccosine
    a("arccos", _all(((acos(-1), "180"), (acos(-0.6), "126.87"), (acos(-0.5), "120"), (acos(0), "90"), (acos(0.6), "53.13"), (acos(1), "0"), (36.87 + 53.13, "90.00"))) and all(close(acos(-x), 180 - acos(x)) and close(asin(x) + acos(x), 90) and close(asin(-x) + acos(-x), 90) for x in (0, 0.1, 0.5, 0.6, 0.93, 1)) and close(cos(-60), cos(60)), says="always add up to a right angle")
    # Step 4: the arctangent
    a("arctan", _all(((atan(0), "0"), (atan(1), "45"), (atan(sqrt(3)), "60"), (atan(-1), "-45"), (atan(10), "84.29"), (atan(100), "89.43"), (atan(1000), "89.94"), (90 - 57.3 / 1000, "89.94"), (12 / 100, "0.12"), (atan(0.12), "6.84"), (atan(2), "63.43"))) and all(close(atan(x), 90 - 57.2958 / x, abs_=0.2) for x in (10, 100, 1000)) and all(-90 < atan(x) < 90 for x in (-1e9, -5, 0, 5, 1e9)) and all(close(atan(-x), -atan(x)) for x in (0.3, 1, 7)), says="The arctangent turns a slope into an angle.")
    # Step 5: there and back
    back = {70: ("0.940", "70"), 150: ("0.500", "30"), 200: ("-0.342", "-20"), 400: ("0.643", "40")}
    a("back", all(rounds_to(sin(x), s) and rounds_to(asin(sin(x)), b) for x, (s, b) in back.items()) and all(close(sin(asin(x)), x) for x in (-1, -0.3, 0, 0.3, 0.77, 1)) and all(close(asin(sin(x)), x) for x in (-90, -40, 0, 33, 90)) and _all(((acos(cos(300)), "60"), (atan(tan(135)), "-45"))), says="In went 150°, and back came 30°.")
    # Step 6: the other angle
    a("other", _all(((asin(0.8), "53.13"), (180 - 53.13, "126.87"), (acos(-0.4), "113.58"), (360 - 113.58, "246.42"), (atan(-2), "-63.43"), (-63.43 + 180, "116.57"), (sin(126.87), "0.8"), (cos(246.42), "-0.4"), (tan(116.57), "-2.0"))) and all(close(sin(180 - asin(c)), c) and close(cos(360 - acos(c)), c) and close(tan(atan(c) + 180), c) for c in (-0.9, -0.4, 0.28, 0.8)) and 90 < 180 - asin(0.8) < 180 and 180 < 360 - acos(-0.4) < 270 and 90 < atan(-2) + 180 < 180, says="never take the first angle on trust")
    # Step 7: a function of an inverse function
    a("inside", all(close(math.cos(math.asin(x)), sqrt(1 - x * x)) and close(math.sin(math.atan(x)), x / sqrt(1 + x * x)) and close(math.cos(math.atan(x)), 1 / sqrt(1 + x * x)) for x in (-0.9, -0.6, 0, 0.3, 0.6, 0.99)) and all(close(math.tan(math.asin(x)), x / sqrt(1 - x * x)) for x in (-0.9, -0.6, 0, 0.3, 0.6)) and _all(((sqrt(1 - 0.36), "0.8"), (2 / sqrt(5), "0.894"), (math.cos(math.asin(-0.6)), "0.8"), (math.sin(math.acos(-0.8)), "0.6"))), says="The triangle gives the size. The sign comes from the range.")
    # Step 8: the two-argument arctangent
    points = ((3, 4), (-3, 4), (-3, -4), (3, -4), (0, 2), (0, -2), (-5, 0), (5, 0), (-7.2, -9.6), (-77.1, -91.9), (1, 1000), (-1, 0.001))
    a("atan2", all(close(table(y, x), atan2(y, x)) for x, y in points) and _all(((atan(1.3333) - 180, "-126.87"), (53.13 - 180, "-126.87"), (atan2(-9.6, -7.2), "-126.87"), (90 - -126.87, "216.87"), (sqrt(7.2**2 + 9.6**2), "12.0"), (atan2(-7.2, -9.6), "-143.13"), (-143.13 + 360, "216.87"))) and close(atan2(1, 0), 90) and all(close((90 - atan2(n, e)) % 360, atan2(e, n) % 360) for e, n in ((7.2, 9.6), (-7.2, 9.6), (-7.2, -9.6), (7.2, -9.6), (0, 5), (-4, 0))), says="That is south-west")
    a("formula", all(close(cos(90 - asin(x)), x) and 0 <= 90 - asin(x) <= 180 and close(acos(x), 90 - asin(x)) for x in (-1, -0.7, -0.2, 0, 0.4, 1)) and all(close(math.cos(math.atan2(y, x)), x / math.hypot(x, y)) and close(math.sin(math.atan2(y, x)), y / math.hypot(x, y)) for x, y in points) and atan(-4 / 3) < 0, says="The second check is the one that people forget.")
    # the three worked examples
    view = {24: ("0.75", "36.870", "73.74"), 50: ("0.36", "19.799", "39.60"), 200: ("0.09", "5.143", "10.29")}
    a("ex1", all(rounds_to(18 / f, q) and rounds_to(atan(18 / f), h) and rounds_to(2 * float(h), w) and rounds_to(2 * atan(18 / f), w) for f, (q, h, w) in view.items()) and _all(((50 * tan(19.799), "18.00"), (200 / 24, "8.3"), (73.74 / 10.29, "7.2"), (deg(2 * 0.09), "10.31"))), says="73.74° at 24 mm, 39.60° at 50 mm and 10.29° at 200 mm")
    june = 2 * acos(-tan(52.5) * tan(23.44)) / 15
    december = 2 * acos(tan(52.5) * tan(23.44)) / 15
    a("ex2", _all(((tan(52.5), "1.3032"), (tan(23.44), "0.4336"), (1.3032 * 0.4336, "0.565"), (acos(-0.565), "124.40"), (2 * 124.40 / 15, "16.59"), (june, "16.59"), (acos(0.565), "55.60"), (2 * 55.60 / 15, "7.41"), (december, "7.41"), (16.59 + 7.41, "24.00"), (0.59 * 60, "35"), (0.41 * 60, "25"))) and 12 < (16 * 60 + 50) - (16 * 60 + 35) < 18 and 12 < (7 * 60 + 39) - (7 * 60 + 25) < 18 and close(124.40 + 55.60, 180), says="16.59 h on 21 June and 7.41 h on 21 December")
    a("ex2-tromso", _all(((tan(69.65), "2.6961"), (2.6961 * 0.4336, "1.169"), (90 - 23.44, "66.56"))) and tan(69.65) * tan(23.44) > 1 and close(tan(66.56) * tan(23.44), 1, rel=1e-9) and tan(66.5) * tan(23.44) < 1, says="This is the Arctic Circle.")
    a("ex3", _all(((sin(70), "0.9397"), (sin(110), "0.9397"), (asin(0.9397), "70.00"), (cos(110), "-0.3420"), (atan(0.9397 / -0.3420), "-70.00"), (-70.00 + 180, "110.00"), (atan2(0.9397, -0.3420), "110.00"), (0.9397 / 0.3420, "2.7477"), (atan(2.7477), "70.00"), (0.9397**2, "0.8830"), (0.3420**2, "0.1170"), (0.8830 + 0.1170, "1.0000"), (110 - 90, "20"), (90 - 70, "20"))), says="With $$\\theta = \\operatorname{atan2}(s, c)$$, which gives 110°.")
    # problems
    a(1, _all(((asin(0.5), "30"), (acos(-0.5), "120"), (atan(-1), "-45"), (asin(-sqrt(3) / 2), "-60"), (acos(0), "90"), (atan(sqrt(3)), "60"), (acos(sqrt(2) / 2), "45"))) and all(close(rad(d), v) for d, v in ((30, pi / 6), (120, 2 * pi / 3), (-45, -pi / 4), (-60, -pi / 3), (90, pi / 2), (60, pi / 3), (45, pi / 4))), says="(a) 30°, π/6. (b) 120°, 2π/3. (c) −45°, −π/4. (d) −60°, −π/3. (e) 90°, π/2. (f) 60°, π/3. (g) 45°, π/4. (h) None.")
    a(2, close(sin(asin(0.3)), 0.3) and _all(((asin(sin(130)), "50"), (acos(cos(330)), "30"), (atan(tan(160)), "-20"), (acos(cos(-40)), "40"), (asin(sin(250)), "-70"), (acos(cos(200)), "160"), (math.asin(math.sin(4)), "-0.858"), (pi - 4, "-0.858"), (sin(250), "-0.940"), (sin(-70), "-0.940"), (3 * pi / 2, "4.71"))) and pi < 4 < 3 * pi / 2, says="(a) 0.3. (b) 50°. (c) 30°. (d) −20°. (e) 40°. (f) −70°. (g) 160°. (h) π − 4, which is −0.858 rad.")
    a(3, _all(((math.tan(math.asin(0.6)), "0.75"), (sqrt(1 - 0.36), "0.8"), (sqrt(169 - 25), "12"), (math.tan(math.acos(5 / 13)), "2.4"), (sqrt(576 + 49), "25"), (math.sin(math.atan(7 / 24)), "0.28"), (math.tan(math.acos(-0.8)), "-0.75"), (math.cos(math.atan(-3)), "0.316"), (1 / sqrt(10), "0.316"), (atan(-3), "-71.57"), (cos(-71.57), "0.316"))) and all(close(1 / math.cos(math.atan(x)), sqrt(1 + x * x)) for x in (-5, -0.4, 0, 2, 30)), says="(a) 0.75. (b) 2.4. (c) 0.28. (d) −0.75. (e) 0.316.")
    a(4, _all(((atan(4 / 3), "53.13"), (atan2(4, 3), "53.13"), (atan2(4, -3), "126.87"), (-53.13 + 180, "126.87"), (atan2(-4, -3), "-126.87"), (53.13 - 180, "-126.87"), (atan2(-4, 3), "-53.13"), (atan2(-2, 0), "-90"), (atan2(0, -5), "180"), (atan(4 / -3), "-53.13"), (atan(-4 / -3), "53.13"), (atan(0 / -5), "0"))), says="(a) 53.13°. (b) 126.87°. (c) −126.87°. (d) −53.13°. (e) −90°. (f) 180°.")
    a(5, _all(((asin(0.28), "16.26"), (180 - 16.26, "163.74"), (acos(-0.7), "134.43"), (360 - 134.43, "225.57"), (atan(-1.5), "-56.31"), (-56.31 + 360, "303.69"), (atan(0.75), "36.87"), (36.87 + 180, "216.87"), (sin(163.74), "0.28"), (cos(225.57), "-0.70"), (tan(303.69), "-1.50"), (tan(216.87), "0.75"), (sin(30), "0.5"), (sin(150), "0.5"))) and all(cos(x) < 0 for x in range(91, 180, 7)), says="(a) 163.74°. (b) 225.57°. (c) 303.69°. (d) 216.87°. (e) Cannot be decided: 30° or 150°. (f) No such angle.")
    a(6, _all(((91.9 / 77.1, "1.192"), (atan(1.192), "50.0"), (90 - 50.0, "40.0"), (atan2(-91.9, -77.1), "-130.0"), (50.0 - 180, "-130.0"), (90 - -130.0, "220.0"), (77.1 / 91.9, "0.8390"), (atan(0.8390), "40.0"), (40.0 - 180, "-140.0"), (atan2(-77.1, -91.9), "-140.0"), (-140.0 + 360, "220.0"), (sqrt(91.9**2 + 77.1**2), "119.96"), (120 * sin(220), "-77.1"), (120 * cos(220), "-91.9"), (220.0 - 40.0, "180"))), says="(b) −130.0° from east, and the bearing 220.0°. (c) 220.0°. (d) 120 km.")
    a(7, _all(((sin(50), "0.7660"), (0.7660 / 1.33, "0.576"), (asin(0.576), "35.17"), (asin(sin(50) / 1.33), "35.17"), (sin(40), "0.6428"), (1.33 * 0.6428, "0.8549"), (asin(0.8549), "58.75"), (sin(60), "0.8660"), (1.33 * 0.8660, "1.152"), (1 / 1.33, "0.7519"), (asin(0.7519), "48.8"), (asin(1 / 1.33), "48.8"), (1 / 2.42, "0.4132"), (asin(0.4132), "24.4"))) and asin(sin(50) / 1.33) < 50 and 40 < asin(1.33 * sin(40)) and 40 < asin(1 / 1.33) < 60, says="(a) 35.17°. (b) 58.75°.")
    a("p7-limit", 1.33 * sin(60) > 1 and 1.33 * sin(48.7) < 1 < 1.33 * sin(48.8), says="(d) 48.8° for water and 24.4° for diamond.")
    a(8, _all(((pi * 9.026, "28.356"), (1.5 / 28.356, "0.0529"), (atan(0.0529), "3.03"), (atan(1.5 / (pi * 9.026)), "3.03"), (atan(0.15), "8.53"), (0.15 * 28.356, "4.25"), (pi * 16, "50.27"), (20 / 50.27, "0.3979"), (atan(0.3979), "21.70"))) and 1.5 / 28.356 < 0.15 < 20 / 50.27 and atan(0.0529) < atan(0.15) < atan(0.3979), says="(a) 3.03°. (b) Yes, because 3.03° is less than 8.53°. (c) 4.25 mm. (d) 21.70°, and it does not hold.")
    a(9, close(9.81 * 8 / 144, 0.545) and _all(((asin(0.545), "33.02"), (33.02 / 2, "16.51"), (180 - 33.02, "146.98"), (146.98 / 2, "73.49"), (9.81 * 16 / 144, "1.09"), (144 / 9.81, "14.68"), (16.51 + 73.49, "90.00"), (144 * sin(33.02) / 9.81, "8.00"), (144 * sin(2 * 73.49) / 9.81, "8.00"), (144 * sin(2 * 16.51) / 9.81, "8.00"))) and 144 / 9.81 < 16, says="(a) 16.51°. (b) 73.49°. (c) Not possible. (d) 14.68 m, at 45°.")
    phase = {50: ("0.3142", "17.44"), 1000: ("6.283", "80.96"), 10000: ("62.83", "89.09")}
    a(10, close(1000 * 0.000001, 0.001) and all(rounds_to(2 * pi * f * 0.001, x) and rounds_to(atan(2 * pi * f * 0.001), p) and rounds_to(atan(float(x)), p) for f, (x, p) in phase.items()) and _all(((2 * pi * 0.001, "0.006283"), (1 / 0.006283, "159.2"), (1000 / 50, "20"), (17.44 / 360 * 20, "0.969"), (90 - 57.3 / 62.83, "89.09"))) and close(atan(2 * pi * 159.2 * 0.001), 45, abs_=0.01), says="(a) 17.44°, 80.96° and 89.09°. (b) 159.2 Hz. (c) No. (d) 0.969 ms.")
    fixed = [(e, n, (atan(n / e) + (180 if e < 0 else 0)) % 360, atan2(n, e) % 360) for e, n in ((3, 4), (-3, 4), (-3, -4), (3, -4))]
    a(11, all(close(got, want) for _e, _n, got, want in fixed) and _all(((atan(4 / 3), "53.13"), (-53.13 + 180, "126.87"), (53.13 + 180, "233.13"), (233.13 - 360, "-126.87"), (atan2(5, 0), "90"), (atan2(-5, 0), "-90"))), says="(a) All four are right. (b) Any position with east = 0. (c) atan2(north, east).")
    rows = {0.5: ("75.96", "57.99", "17.97"), 0.8: ("68.20", "45.00", "23.20"), 1.1: ("61.19", "36.03", "25.16"), 1.2: ("59.04", "33.69", "25.35"), 1.3: ("56.98", "31.61", "25.37"), 1.5: ("53.13", "28.07", "25.06"), 2: ("45.00", "21.80", "23.20"), 5: ("21.80", "9.09", "12.71")}
    best = sqrt(0.8 * 2.0)
    a(12, all(rounds_to(atan(2.0 / d), u) and rounds_to(atan(0.8 / d), v) and rounds_to(float(u) - float(v), w) and rounds_to(atan(2.0 / d) - atan(0.8 / d), w) for d, (u, v, w) in rows.items()) and _all(((best, "1.265"), (atan(2.0 / best), "57.69"), (atan(0.8 / best), "32.31"), (57.69 - 32.31, "25.38"), (57.69 + 32.31, "90.00"), (25.37 - 25.06, "0.31"), (2.0 / 5, "0.4"), (0.8 / 2, "0.4"), (0.8 * 2, "1.6"))) and all(atan(2.0 / best) - atan(0.8 / best) > atan(2.0 / d) - atan(0.8 / d) for d in (0.3, 1.0, 1.2, 1.26, 1.27, 1.3, 2, 9)) and all(close(atan(2.0 / d) - atan(0.8 / d), atan(2.0 / (1.6 / d)) - atan(0.8 / (1.6 / d))) for d in (0.5, 0.8, 1.1, 3)) and 25.16 > 25.37 - 1 / 3, says="(a) 17.97°, 23.20°, 23.20° and 12.71°. (b) About 1.3 m. (c) At 1.265 m the angle is 25.38°")
    a(13, all(close(atan(x) + atan(1 / x), 90) and close(atan(-x) + atan(-1 / x), -90) for x in (0.01, 0.25, 1, 2, 4, 300)) and _all(((atan(-2), "-63.43"), (atan(-0.5), "-26.57"), (-63.43 + -26.57, "-90.00"), (atan(0.25), "14.04"), (90 - 14.04, "75.96"), (atan(4), "75.96"))), says="(c) 75.96°.")
    # the paper: Lowe 2004
    a("paper", _all(((sqrt(30**2 + 40**2), "50"), (atan(40 / 30), "53.13"), (atan(-40 / -30), "53.13"), (atan2(-40, -30), "-126.87"), (-126.87 + 360, "233.13"), (360 / 36, "10"))) and 50 <= atan(40 / 30) < 60 and 230 <= atan2(-40, -30) + 360 < 240, says="Thirty-six bins of 10° each cover a full turn.")
    # the code section

    def bearing(east, north):
        return atan2(east, north) % 360

    def naive(east, north):
        return 90 - atan(north / east)

    def day(lat, decl):
        x = -tan(lat) * tan(decl)
        return 24.0 if x <= -1 else 0.0 if x >= 1 else 2 * acos(x) / 15

    shown = {(7.2, 9.6): ("36.87", "36.87"), (-7.2, 9.6): ("143.13", "323.13"), (-7.2, -9.6): ("36.87", "216.87"), (7.2, -9.6): ("143.13", "143.13")}
    days = {0: ("12.00", "12.00"), 52.5: ("16.59", "7.41"), 66.5: ("23.42", "0.58"), 69.65: ("24.00", "0.00")}
    a("code", all(rounds_to(naive(e, n), w) and rounds_to(bearing(e, n), r) for (e, n), (w, r) in shown.items()) and all(rounds_to(day(lat, 23.44), j) and rounds_to(day(lat, -23.44), d) for lat, (j, d) in days.items()) and rounds_to(asin(sin(150)), "30.00") and 1.33 * sin(60) > 1, says="asin(1.152): math domain error")


# ----- 6.7 identities you can rebuild -----


@page(S + "identities-you-can-rebuild/")
def _(a):
    rad, deg, pi, sqrt = math.radians, math.degrees, math.pi, math.sqrt
    angles = (-250, -91, -20, 7, 35, 50, 130, 200, 250, 340, 415)

    def sin(x):
        return math.sin(rad(x))

    def cos(x):
        return math.cos(rad(x))

    def tan(x):
        return math.tan(rad(x))

    def left(n):
        return 23.45 * sin(360 * (n + 284) / 365)

    def right(n):
        return -23.45 * cos(360 * (n + 10) / 365)

    # the opening: the two sides of the library's formula
    table = {1: ("-23.01", "-23.03"), 50: ("-11.93", "-12.02"), 100: ("7.53", "7.44"), 172: ("23.45", "23.45"), 266: ("-1.01", "-0.91"), 355: ("-23.45", "-23.45")}
    a("opening", all(rounds_to(left(n), u) and rounds_to(right(n), v) for n, (u, v) in table.items()) and _all(((360 / 365 * 384, "378.74"), (sin(378.74), "0.3213"), (23.45 * 0.3213, "7.53"), (360 / 365 * 110, "108.49"), (cos(108.49), "-0.3171"), (-23.45 * -0.3171, "7.44"))) and 31 + 28 + 31 + 10 == 100 and 31 + 19 == 50 and 151 + 21 == 172 and 243 + 23 == 266 and 334 + 21 == 355, says="Close, and not equal.")
    # Step 1
    a("identity", _all(((sin(60), "0.866"), (2 * sin(30), "1"))) and all(close(sin(2 * x), 2 * sin(x), abs_=1e-12) for x in (0, 180, 360)) and all(close(sin(x + 360), sin(x)) for x in angles) and close(sin(30), 0.5) and close(sin(150), 0.5), says="Three angles agree, and the fourth does not.")
    # Step 2
    a("pythagoras", all(close(cos(x) ** 2 + sin(x) ** 2, 1) and close(tan(x) ** 2 + 1, 1 / cos(x) ** 2) and close(1 + 1 / tan(x) ** 2, 1 / sin(x) ** 2) for x in angles) and _all(((cos(130), "-0.6428"), (sin(130), "0.7660"), (0.6428**2, "0.4132"), (0.7660**2, "0.5868"), (0.4132 + 0.5868, "1.0000"), (tan(130), "-1.192"), (1 / cos(130), "-1.556"), (1 + 1.192**2, "2.421"), (1.556**2, "2.421"))), says="The x is negative, and its square does not care")
    # Step 3
    a("mirrors", all(close(cos(-x), cos(x)) and close(sin(-x), -sin(x)) and close(sin(180 - x), sin(x)) and close(cos(180 - x), -cos(x)) and close(sin(90 - x), cos(x)) and close(cos(90 - x), sin(x)) for x in angles) and _all(((cos(35), "0.8192"), (sin(35), "0.5736"), (sin(-35), "-0.5736"), (cos(145), "-0.8192"), (sin(55), "0.8192"), (cos(55), "0.5736"), (sin(145), "0.5736"), (cos(-35), "0.8192"))), says="Each mirror gives a pair of identities.")
    # Step 4
    a("turns", all(close(sin(x + 180), -sin(x)) and close(cos(x + 180), -cos(x)) and close(tan(x + 180), tan(x)) and close(cos(x + 90), -sin(x)) and close(sin(x + 90), cos(x)) and close(cos(x - 90), sin(x)) and close(sin(x - 90), -cos(x)) and close(sin(x - 180), sin(x + 180)) for x in angles), says="On a graph a turn is a shift.")
    # Step 5
    rows = {"-x": (-1, "s", 1, "c"), "90-x": (1, "c", 1, "s"), "90+x": (1, "c", -1, "s"), "180-x": (1, "s", -1, "c"), "180+x": (-1, "s", -1, "c"), "270-x": (-1, "c", -1, "s"), "270+x": (-1, "c", 1, "s"), "360-x": (-1, "s", 1, "c")}
    new = {"-x": lambda x: -x, "90-x": lambda x: 90 - x, "90+x": lambda x: 90 + x, "180-x": lambda x: 180 - x, "180+x": lambda x: 180 + x, "270-x": lambda x: 270 - x, "270+x": lambda x: 270 + x, "360-x": lambda x: 360 - x}

    def part(kind, x):
        return sin(x) if kind == "s" else cos(x)

    a("rebuild", all(close(sin(new[k](x)), s1 * part(f1, x)) and close(cos(new[k](x)), s2 * part(f2, x)) for k, (s1, f1, s2, f2) in rows.items() for x in angles) and _all(((cos(20), "0.94"), (sin(20), "0.34"), (sin(250), "-0.9397"), (cos(20), "0.9397"), (270 - 20, "250"))), says="Large means cos θ, and negative means a minus sign.")
    # Step 6
    worst = max(abs(left(n / 20) - right(n / 20)) for n in range(20, 7301))
    a("library", all(close(left(n), 23.45 * sin(360 * (n - 81) / 365)) and close(right(n), 23.45 * sin(360 * (n - 81.25) / 365)) for n in (1, 50, 100, 172, 266, 355)) and _all(((365 - 81, "284"), (365 / 4, "91.25"), (10 - 91.25, "-81.25"), (23.45 * 2 * pi / 365, "0.40"), (23.45 * 2 * pi / 365 / 4, "0.10"), (worst, "0.10"), (0.25 * 24, "6"), (0.10 / 0.53, "0.2"))) and 31 + 28 + 22 == 81, says="The right side is the left side six hours later.")
    # Step 7
    a("moves", all(close((sin(x) + cos(x)) ** 2, 1 + 2 * sin(x) * cos(x)) and close(1 / cos(x) - cos(x), sin(x) * tan(x)) and close(1 - cos(x) ** 2, (1 - cos(x)) * (1 + cos(x))) for x in angles) and close((-1) ** 2, 1**2), says="So arriving at something true proves nothing about the place where you started.")
    # Step 8
    a("limits", all(close(sqrt(1 - sin(x) ** 2), abs(cos(x))) for x in angles) and any(sqrt(1 - sin(x) ** 2) > cos(x) + 0.1 for x in angles) and all(close(tan(x) * (1 / tan(x)), 1) for x in angles) and close(sin(0), 0) and not close(sin(60), 2 * sin(30)) and close(sin(0 + 90), cos(0)) and not close(sin(0 + 90), sin(0) + sin(90) + 1), says="The identity gives the size of the cosine.")
    a("formula", all(close(sin(x + 90), sin(90 - (-x))) and close(sin(90 - (-x)), cos(-x)) and close(cos(-x), cos(x)) for x in angles), says="So the quarter-turn identities follow from two mirror identities")
    # the three worked examples
    frac = {0: "0", 15: "0.031", 30: "0.094", 45: "0.125", 60: "0.094", 75: "0.031", 90: "0"}
    a("ex1", all(rounds_to(0.5 * cos(x) ** 2 * sin(x) ** 2, s) for x, s in frac.items()) and _all(((cos(15) ** 2, "0.933"), (sin(15) ** 2, "0.067"), (cos(30) ** 2, "0.75"), (sin(30) ** 2, "0.25"), (cos(75) ** 2, "0.067"))) and all(close(cos(90 - x), sin(x)) for x in angles) and all(0.5 * cos(x) ** 2 * sin(x) ** 2 <= 0.125 + 1e-12 for x in range(91)) and close(F(1, 2) * F(1, 2) * F(1, 2), F(1, 8)), says="At 45°, and then one eighth of the lamp's light passes.")
    a("ex2", all(close((1 - cos(x)) / sin(x), sin(x) / (1 + cos(x))) for x in angles) and _all(((cos(50), "0.6428"), (sin(50), "0.7660"), ((1 - 0.6428) / 0.7660, "0.4663"), (0.7660 / 1.6428, "0.4663"), (1 + 0.6428, "1.6428"))), says="As recipes for a calculation they are not.")
    tiny = rad(0.001)
    a("ex2-digits", rounds_to(math.cos(tiny), "0.9999999998") and rounds_to(math.sin(tiny) * 1e5, "1.745329252") and close(1 - 0.9999999998, 2e-10, rel=1e-6) and rounds_to(2e-10 / 0.00001745329252 * 1e5, "1.146") and rounds_to(0.00001745329252 / 1.9999999998 * 1e6, "8.727") and rounds_to(math.tan(tiny / 2) * 1e6, "8.727") and rounds_to(1.146e-5 / 8.727e-6, "1.31") and close(sin(0) / (1 + cos(0)), 0), says="the two results differ by 31%")
    a("ex3", _all(((cos(120), "-0.5"), (sqrt(1 - 0.25), "0.866"), (sin(120), "0.866"), (cos(240), "-0.5"), (sin(240), "-0.866"), (0.75 + 0.25, "1"), (0.866**2, "0.75"))) and all(close(sqrt(1 - cos(x) ** 2), sin(x)) for x in (0, 30, 90, 120, 180)) and all(sqrt(1 - cos(x) ** 2) > sin(x) + 0.1 for x in (190, 240, 300, 350)) and all(sin(x) >= 0 for x in range(181)), says="For bearings from 0° to 180°.")
    # problems
    a(1, all(close(sin(180 + x), -sin(x)) and close(cos(360 - x), cos(x)) and close(sin(x - 90), -cos(x)) and close(cos(270 + x), sin(x)) and close(tan(180 - x), -tan(x)) and close(cos(x - 180), -cos(x)) and close(sin(450 + x), cos(x)) and close(tan(90 + x), -1 / tan(x)) for x in angles) and _all(((cos(290), "0.3420"), (sin(20), "0.3420"), (tan(110), "-2.747"), (-1 / tan(20), "-2.747"), (470 - 360, "110"))), says="(a) −sin θ. (b) cos θ. (c) −cos θ. (d) sin θ. (e) −tan θ. (f) −cos θ. (g) cos θ. (h) −cot θ.")
    a(2, _all(((sin(160), "0.3420"), (cos(200), "-0.9397"), (sin(110), "0.9397"), (cos(290), "0.3420"), (sin(-70), "-0.9397"), (tan(250), "2.75"), (0.9397 / 0.3420, "2.75"), (cos(1100), "0.9397"), (sin(340), "-0.3420"), (3 * 360 + 20, "1100"), (0.3420**2, "0.1170"), (0.9397**2, "0.8830"), (0.1170 + 0.8830, "1.0000"))), says="(a) 0.3420. (b) −0.9397. (c) 0.9397. (d) 0.3420. (e) −0.9397. (f) 2.75. (g) 0.9397. (h) −0.3420.")
    a(3, all(close((1 - sin(x) ** 2) / cos(x), cos(x)) and close(sin(x) * (cos(x) / sin(x)), cos(x)) and close(sin(x) ** 4 - cos(x) ** 4, sin(x) ** 2 - cos(x) ** 2) and close((sin(x) + cos(x)) ** 2 + (sin(x) - cos(x)) ** 2, 2) and close(cos(x) / (1 - sin(x)) - tan(x), 1 / cos(x)) and close(sin(90 - x) ** 2 + sin(180 - x) ** 2, 1) for x in angles) and _all(((cos(40), "0.7660"), (sin(40), "0.6428"), (tan(40), "0.8391"), (0.7660 / (1 - 0.6428) - 0.8391, "1.305"), (1 / cos(40), "1.305"))), says="(a) cos θ. (b) cos θ. (c) sin² θ − cos² θ. (d) 2. (e) sec θ. (f) 1.")
    a(4, close(cos(0 + 90), 0, abs_=1e-12) and close(cos(0) + cos(90), 1) and all(close(cos(x) ** 2 - sin(x) ** 2, 1 - 2 * sin(x) ** 2) and close((1 + tan(x) ** 2) * cos(x) ** 2, 1) and close(sin(x + 180), sin(x - 180)) for x in angles) and _all(((sin(45) + cos(45), "1.414"), (sin(0) + cos(0), "1"), (sin(90) + cos(90), "1"), (sqrt(cos(180) ** 2), "1"), (cos(180), "-1"), (cos(40) ** 2 - sin(40) ** 2, "0.1736"), (1 + tan(40) ** 2, "1.7041"), (cos(40) ** 2, "0.5868"), (1.7041 * 0.5868, "1.0000"), (sin(220), "-0.6428"), (sin(-140), "-0.6428"))), says="(b), (e) and (f) are identities. (a) fails at 0°, (c) at 45° and (d) at 180°.")
    a(5, all(close(tan(x) + 1 / tan(x), 1 / (sin(x) * cos(x))) and close(1 / (1 - sin(x)) + 1 / (1 + sin(x)), 2 / cos(x) ** 2) and close((1 - tan(x) ** 2) / (1 + tan(x) ** 2), cos(x) ** 2 - sin(x) ** 2) for x in angles) and _all(((tan(40), "0.8391"), (1 / tan(40), "1.1918"), (0.8391 + 1.1918, "2.031"), (1 / cos(40), "1.3054"), (1 / sin(40), "1.5557"), (1.3054 * 1.5557, "2.031"), (2 / cos(40) ** 2, "3.408"), (1 / (1 - sin(40)) + 1 / (1 + sin(40)), "3.408"), (cos(40) ** 2 - sin(40) ** 2, "0.1736"))), says="The three chains above.")

    def tide(k, t):
        x = 30 * t
        return {"A": 2.1 + 1.4 * sin(x), "B": 2.1 + 1.4 * cos(30 * (t - 3)), "C": 2.1 - 1.4 * sin(30 * (t - 6)), "D": 2.1 + 1.4 * cos(30 * (t + 3)), "E": 2.1 + 1.4 * sin(30 * (t + 12))}[k]

    hours = (0, 0.7, 2, 3, 5.5, 9, 11.2)
    a(6, all(close(tide(k, t), tide("A", t)) for k in "BCE" for t in hours) and not close(tide("D", 2), tide("A", 2)) and all(close(tide("D", t), 2.1 + 1.4 * sin(30 * (t - 6))) and close(tide("D", t) + tide("A", t), 4.2) for t in hours) and _all(((sin(60), "0.8660"), (2.1 + 1.4 * 0.8660, "3.31"), (2.1 - 1.4 * 0.8660, "0.89"), (tide("D", 2), "0.89"), (3.31 + 0.89, "4.20"), (30 * 3, "90"), (30 * 12, "360"))), says="(a) B, C and E. (b) A gives 3.31 m and D gives 0.89 m.")

    def piston(x):
        return 40 * cos(x) + sqrt(140**2 - (40 * sin(x)) ** 2)

    mid = deg(math.acos(1 / 7))
    a(7, _all(((piston(0), "180"), (piston(60), "155.65"), (piston(90), "134.16"), (piston(180), "100"), (sqrt(18400), "135.65"), (sqrt(18000), "134.16"), (140**2 - (40 * sin(60)) ** 2, "18400"), (140**2 - 40**2, "18000"), (mid, "81.79"), (piston(mid), "140.00"), (40 / 7, "5.71"), (1 - 1 / 49, "0.9796"), (1600 * 0.9796, "1567.4"), (sqrt(19600 - 1567.4), "134.29"), (5.71 + 134.29, "140.00"), (140**2 - 1600, "18000"), (2 * 140 * 40, "11200"), (1600 / 11200, "0.1429"))) and all(close(piston(-x), piston(x)) for x in angles) and piston(90) < 140, says="(b) 180 mm, 155.65 mm, 134.16 mm and 100 mm.")
    a("p7-middle", close(piston(mid), 140) and close(piston(-mid), 140) and mid < 90, says="(d) At 81.79°.")
    a(8, _all(((80 / 0.8, "100"), (1 - 0.8**2, "0.36"), (sqrt(0.36), "0.6"), (100 * 0.6, "60"), (deg(math.acos(0.8)), "36.87"), (60 - 60, "0"), (-60 - 60, "-120"), (sqrt(80**2 + 120**2), "144.2"), (80**2 + 120**2, "20800"), (80 / 144.2, "0.555"), (80**2 + 60**2, "10000"), ((144.2 / 100 - 1) * 100, "44"), ((1 - 80 / 100) * 100, "20"))) and all(close((100 * cos(x)) ** 2 + (100 * sin(x)) ** 2, 100**2) for x in angles) and close(cos(-36.87), cos(36.87)), says="(e) 144.2 kVA and the power factor 0.555.")
    ts = (0, 25, 60, 135, 250, 333)
    a(9, all(close((3 * cos(t)) ** 2 + (3 * sin(t)) ** 2, 9) and close((3 * cos(t)) ** 2 / 9 + (2 * sin(t)) ** 2 / 4, 1) and close(3 * cos(t - 90), 3 * sin(t)) and close(3 * cos(t + 180), -3 * cos(t)) for t in ts) and _all(((3 * cos(60), "1.5"), (3 * cos(-30), "2.598"), (1.5**2 + 2.598**2, "9.00"))), says="(d) $$y = -x$$, a falling line. (e) $$y = x$$, a rising line.")
    x1, v1 = 0.03 * math.cos(1), -0.6 * math.sin(1)
    a(10, _all(((sqrt(200 / 0.5), "20"), (0.03 * 20, "0.6"), (0.5 * 0.5, "0.25"), (0.5 * 200, "100"), (100 * 0.0009, "0.09"), (20 * 0.05, "1"), (x1, "0.01621"), (v1, "-0.5049"), (0.25 * 0.5049**2, "0.0637"), (100 * 0.01621**2, "0.0263"), (0.0637 + 0.0263, "0.0900"), (0.25 * 0.36, "0.09"), (100 * 0.0001, "0.01"), (0.09 - 0.01, "0.08"), (0.08 / 0.25, "0.32"), (sqrt(0.32), "0.566"), (sqrt(0.09 / 0.25), "0.6"))) and all(close(0.25 * (0.6 * math.sin(20 * t)) ** 2 + 100 * (0.03 * math.cos(20 * t)) ** 2, 0.09) for t in (0, 0.05, 0.1, 0.33, 1.7)), says="(b) The sum is 0.09 J at every moment. (c) 0.566 m/s.")
    a(11, close(cos(0), 1) and close(sin(0 - 90), -1) and all(close(sin(90 - x), -sin(x - 90)) and close(cos(x), -sin(x - 90)) and close(cos(x), sin(x + 90)) and close(cos(90 - x), cos(x - 90)) for x in angles) and _all(((sin(150), "0.5"), (cos(60), "0.5"), (-sin(-90), "1"))), says="(c) $$\\cos\\theta = \\sin(\\theta + 90°)$$, a shift to the left.")
    px, py = cos(35), sin(35)
    a(12, close(cos(125), -py) and close(sin(125), px) and close(cos(-55), py) and close(sin(-55), -px) and close(cos(215), -px) and close(sin(215), -py) and _all(((-py, "-0.5736"), (px, "0.8192"), (90 - -35, "125"), (-(90 - 35), "-55"), (180 - -35, "215"), (-(180 - 35), "-145"), (215 - 360, "-145"))) and all(close(cos(x + 90), cos(90 - (-x))) and close(cos(90 - (-x)), sin(-x)) and close(sin(-x), -sin(x)) for x in angles), says="(a) To $$(y, -x)$$, a quarter turn back. (b) To $$(-y, x)$$, a quarter turn.")
    product = 1.0
    for k in range(1, 90):
        product *= tan(k)
    twelve = [sin(x) ** 2 for x in range(0, 360, 30)]
    a(13, all(close(sin(x) ** 2 + sin(90 - x) ** 2, 1) and close(sin(x) ** 2 + sin(x + 90) ** 2, 1) and close(tan(x) * tan(90 - x), 1) for x in angles) and close(sum(sin(k) ** 2 for k in range(1, 90)), 44.5) and close(sum(twelve), 6) and close(sum(twelve) / 12, 0.5) and close(product, 1) and _all(((sin(45) ** 2, "0.5"), (44 + 0.5, "44.5"), (tan(1), "0.01746"), (tan(89), "57.29"), (0.01746 * 57.29, "1.000"), (2 * 44 + 1, "89"))), says="(b) 44.5. (c) Six pairs that each add up to 1. (d) 1.")
    # the paper: Loshchilov and Hutter 2017
    sched = {0: ("1", "1", "0.05"), 0.25: ("0.7071", "0.8536", "0.0427"), 0.5: ("0", "0.5", "0.025"), 0.75: ("-0.7071", "0.1464", "0.0073"), 1: ("-1", "0", "0")}
    a("paper", all(rounds_to(math.cos(q * pi), c) and rounds_to(0.5 * (1 + math.cos(q * pi)), h) and rounds_to(0.05 * 0.5 * (1 + math.cos(q * pi)), e) for q, (c, h, e) in sched.items()) and _all(((0.8536 + 0.1464, "1.0000"), (10 + 20, "30"), (10 + 20 + 40, "70"), (25 - 10, "15"), (15 / 20, "0.75"), ((1 - 0.8536) * 100, "15"))) and all(close(math.cos(pi - x), -math.cos(x)) and close(0.5 * (1 + math.cos(x)) + 0.5 * (1 + math.cos(pi - x)), 1) for x in (0, 0.3, 1.1, 2.5)), says="The values at ¼ and at ¾ add up to exactly 1.")
    # the code section
    gap, day = max((abs(left(n) - right(n)), n) for n in range(1, 366))
    a("code", rounds_to(gap, "0.1009") and day == 81 and close(math.sin(1e-8) / (1 + math.cos(1e-8)), 5e-9) and (1 - math.cos(1e-8)) / math.sin(1e-8) == 0 and all(close(sqrt(1 - cos(x) ** 2), abs(sin(x))) for x in angles) and not all(close(math.sin(x - pi / 2), math.cos(x)) for x in (0.3, 1.0, 2.0)), says="0.1009 degrees on day 81")


# ----- 6.8 angle sums -----


@page(S + "angle-sums/")
def _(a):
    rad, deg, pi, sqrt = math.radians, math.degrees, math.pi, math.sqrt
    angles = (-250, -91, -20, 7, 35, 50, 130, 200, 250, 340, 415)
    pairs = [(x, y) for x in angles for y in (-130, -40, 15, 25, 77, 160, 290)]

    def sin(x):
        return math.sin(rad(x))

    def cos(x):
        return math.cos(rad(x))

    def tan(x):
        return math.tan(rad(x))

    def atan(x):
        return deg(math.atan(x))

    def turn(x, y, b):
        return x * cos(b) - y * sin(b), x * sin(b) + y * cos(b)

    def same(p, q):
        return close(p[0], q[0], abs_=1e-9) and close(p[1], q[1], abs_=1e-9)

    # the opening: one pixel of the photo
    ang = deg(math.atan2(50, 120))
    a("opening", close(math.hypot(120, 50), 130) and 4000 * 3000 == 12_000_000 and 4 * 12 == 48 and _all(((ang, "22.62"), (22.62 + 30, "52.62"), (cos(52.62), "0.6071"), (sin(52.62), "0.7946"), (130 * 0.6071, "78.92"), (130 * 0.7946, "103.30"), (cos(30), "0.8660"), (0.8660 * 120, "103.92"), (0.5 * 50, "25"), (103.92 - 25, "78.92"), (0.5 * 120, "60"), (0.8660 * 50, "43.30"), (60 + 43.30, "103.30"), (sin(22.62), "0.3846"), (0.3846 + 0.5, "0.8846"))) and same(turn(120, 50, 30), (130 * cos(ang + 30), 130 * sin(ang + 30))), says="The same place, from four multiplications.")
    # Step 1
    a("step1", close(sin(30), 0.5) and close(sin(150), 0.5) and close(sin(180), 0, abs_=1e-12) and rounds_to(sin(60), "0.866") and cos(30) > 0 > cos(150), says="The new height needs both old coordinates.")
    # Step 2: the turning rule
    pts = ((120, 50), (3, 2), (-4, 1.5), (0.3, -7), (-2, -2))
    a("turning", all(same(turn(x, y, b), (math.hypot(x, y) * cos(deg(math.atan2(y, x)) + b), math.hypot(x, y) * sin(deg(math.atan2(y, x)) + b))) for x, y in pts for b in angles) and all(same(turn(x, y, 0), (x, y)) and same(turn(x, y, 90), (-y, x)) and same(turn(x, y, 180), (-x, -y)) and same(turn(x, y, -40), (x * cos(40) + y * sin(40), -x * sin(40) + y * cos(40))) for x, y in pts) and same(turn(1, 0, 30), (cos(30), sin(30))) and same(turn(0, 1, 30), (-sin(30), cos(30))), says="and it is the rule of the photo editor")
    # Step 3
    a("sum", all(close(cos(x + y), cos(x) * cos(y) - sin(x) * sin(y), abs_=1e-12) and close(sin(x + y), sin(x) * cos(y) + cos(x) * sin(y), abs_=1e-12) for x, y in pairs) and _all((((sqrt(6) + sqrt(2)) / 4, "0.9659"), ((sqrt(6) - sqrt(2)) / 4, "0.2588"), (sin(75), "0.9659"), (cos(75), "0.2588"), (0.9659**2, "0.9330"), (0.2588**2, "0.0670"), (0.9330 + 0.0670, "1"), (sin(35) * cos(25), "0.5198"), (cos(35) * sin(25), "0.3462"), (0.5198 + 0.3462, "0.8660"), (cos(35) * cos(25), "0.7424"), (sin(35) * sin(25), "0.2424"), (0.7424 - 0.2424, "0.5"))) and close(sqrt(2) / 2 * sqrt(3) / 2 + sqrt(2) / 2 / 2, (sqrt(6) + sqrt(2)) / 4), says="These are the **sum formulas**.")
    # Step 4
    a("difference", all(close(cos(x - y), cos(x) * cos(y) + sin(x) * sin(y), abs_=1e-12) and close(sin(x - y), sin(x) * cos(y) - cos(x) * sin(y), abs_=1e-12) for x, y in pairs) and all(close(cos(x) ** 2 + sin(x) ** 2, 1) and close(sin(x + 90), cos(x), abs_=1e-12) and close(cos(x + 180), -cos(x), abs_=1e-12) and close(sin(90 - x), cos(x), abs_=1e-12) for x in angles) and not close(cos(50) ** 2 - sin(50) ** 2, 1), says="**Set β equal to α.**")
    # Step 5
    ok = [(x, y) for x, y in pairs if abs(cos(x)) > 0.05 and abs(cos(y)) > 0.05 and abs(cos(x + y)) > 0.05 and abs(cos(x - y)) > 0.05]
    phi = (F(3, 4) - F(5, 12)) / (1 + F(3, 4) * F(5, 12))
    a("tangent", len(ok) > 30 and all(close(tan(x + y), (tan(x) + tan(y)) / (1 - tan(x) * tan(y)), rel=1e-9) and close(tan(x - y), (tan(x) - tan(y)) / (1 + tan(x) * tan(y)), rel=1e-9) for x, y in ok) and phi == F(16, 63) and F(3, 4) - F(5, 12) == F(1, 3) and 1 + F(3, 4) * F(5, 12) == F(21, 16) and _all(((16 / 63, "0.2540"), (atan(16 / 63), "14.25"), (atan(3 / 4), "36.87"), (atan(5 / 12), "22.62"), (36.87 - 22.62, "14.25"), (0.2 / 0.99, "0.2020"), (1 / 0.75, "1.333"), (1 - 0.1 * 0.1, "0.99"))) and close(1 + 2 * -0.5, 0), says="**slopes do not add**")
    # Step 6
    table = {15: ("11.591", "0.633", "7.34"), 30: ("10.392", "1.223", "12.71"), 45: ("8.485", "1.730", "14.68"), 60: ("6.000", "2.119", "12.71"), 75: ("3.106", "2.363", "7.34")}
    a("double", all(close(sin(2 * x), 2 * sin(x) * cos(x), abs_=1e-12) and close(cos(2 * x), cos(x) ** 2 - sin(x) ** 2, abs_=1e-12) and close(cos(2 * x), 2 * cos(x) ** 2 - 1, abs_=1e-12) and close(cos(2 * x), 1 - 2 * sin(x) ** 2, abs_=1e-12) for x in angles) and all(close(tan(2 * x), 2 * tan(x) / (1 - tan(x) ** 2), rel=1e-9) for x in (7, 35, 50, 130, 200)) and rounds_to(2 * 0.5 * 0.8660, "0.8660") and all(rounds_to(12 * cos(th), v) and rounds_to(2 * 12 * sin(th) / 9.81, tm) and rounds_to(float(v) * float(tm), d) and rounds_to(144 * sin(2 * th) / 9.81, d) for th, (v, tm, d) in table.items()) and all(144 * sin(2 * th) / 9.81 <= 144 / 9.81 + 1e-12 for th in range(91)) and close(sin(2 * 16.51), sin(2 * 73.49), rel=1e-9) and close(16.51 + 73.49, 90), says="So the best angle is 45°, for every speed.")
    # Step 7
    mean = sum(sin(k + 0.5) ** 2 for k in range(360)) / 360
    a("squares", all(close(cos(x) ** 2, 0.5 * (1 + cos(2 * x)), abs_=1e-12) and close(sin(x) ** 2, 0.5 * (1 - cos(2 * x)), abs_=1e-12) and close(0.5 * (1 + cos(x)), cos(x / 2) ** 2, abs_=1e-12) and close(abs(cos(x / 2)), sqrt((1 + cos(x)) / 2), abs_=1e-12) and close(abs(sin(x / 2)), sqrt((1 - cos(x)) / 2), abs_=1e-12) for x in angles) and all(close(tan(x / 2), sin(x) / (1 + cos(x)), rel=1e-9) and close(tan(x / 2), (1 - cos(x)) / sin(x), rel=1e-9) for x in (-250, -91, 7, 35, 50, 130, 200)) and close(mean, 0.5) and _all((((1 - 0.8660) / 2, "0.0670"), (sqrt(0.0670), "0.2588"), (sin(15), "0.2588"), (0.5 / 1.8660, "0.268"), (tan(15), "0.268"), (1 + 0.8660, "1.8660"))), says="**The square of a sine wave is again a wave.**")
    # Step 8
    ts = (0, 0.013, 0.1, 0.27, 0.5, 0.81)
    two = 2 * pi
    a("products", all(close(sin(x) * cos(y), 0.5 * (sin(x + y) + sin(x - y)), abs_=1e-12) and close(cos(x) * cos(y), 0.5 * (cos(x - y) + cos(x + y)), abs_=1e-12) and close(sin(x) * sin(y), 0.5 * (cos(x - y) - cos(x + y)), abs_=1e-12) for x, y in pairs) and all(close(math.cos(two * 5 * t) * math.cos(two * 3 * t), 0.5 * math.cos(two * 2 * t) + 0.5 * math.cos(two * 8 * t), abs_=1e-12) for t in ts) and _all(((cos(50), "0.6428"), (cos(10), "0.9848"), (0.6428 * 0.9848, "0.6330"), (cos(40), "0.7660"), (0.5 * (0.7660 + 0.5), "0.6330"), (5 - 3, "2"), (5 + 3, "8"))), says="**Multiplying two waves moves their frequencies.**")
    a("table", all(close(tan(x) * cos(x), sin(x), abs_=1e-12) for x in (7, 35, 50)) and close(sin(40) * cos(40), 0.5 * sin(80)) and close(cos(40) ** 2 - sin(40) ** 2, cos(80)), says="a half angle, with the sign from the quadrant")
    # the proof from the chord
    a("proof", all(close((cos(x) - cos(y)) ** 2 + (sin(x) - sin(y)) ** 2, 2 - 2 * (cos(x) * cos(y) + sin(x) * sin(y)), abs_=1e-12) and close((cos(x - y) - 1) ** 2 + sin(x - y) ** 2, 2 - 2 * cos(x - y), abs_=1e-12) and close(sin(x + y), cos((90 - x) - y), abs_=1e-12) for x, y in pairs), says="No step asked where the two angles lie.")

    # Example 1: the power of a motor
    def volt(ms):
        return 325 * sin(18 * ms)

    def amp(ms):
        return 5.0 * sin(18 * ms - 36.87)

    def power(ms):
        return 650 - 812.5 * cos(36 * ms - 36.87)

    grid = [k / 50 for k in range(1001)]
    a("ex1", all(close(volt(ms) * amp(ms), power(ms), abs_=0.05) for ms in grid) and _all(((325 * 5.0, "1625"), (1625 / 2, "812.5"), (cos(36.87), "0.8"), (812.5 * 0.8, "650"), (650 - 812.5, "-162.5"), (650 + 812.5, "1462.5"), (36.87 / 18, "2.05"), (90 - 36.87, "53.13"), (sin(53.13), "0.8"), (5.0 * 0.8, "4.0"), (325 * 4.0, "1300"), (180 - 36.87, "143.13"), (cos(143.13), "-0.8"), (650 + 812.5 * 0.8, "1300"), (18 * 5, "90"), (360 / 18, "20"), (1000 / 10, "100"))) and all((power(ms) < 0) == (0 < ms % 10 < 36.87 / 18) for ms in grid if abs(ms % 10) > 0.01 and abs(ms % 10 - 36.87 / 18) > 0.01) and all(close(1625 * sin(x) ** 2, 812.5 - 812.5 * cos(2 * x), abs_=1e-9) for x in angles) and close(power(3.3), power(13.3)), says="(b) 650 W. (c) 100 times a second, between −162.5 W and 1462.5 W.")
    # Example 2: the mixer
    a("ex2", _all(((109.2 - 98.5, "10.7"), (109.2 + 98.5, "207.7"), (101.3 + 10.7, "112.0"), (119.9 - 109.2, "10.7"), (119.9 + 109.2, "229.1"), (2 * 10.7, "21.4"), (87.5 + 21.4, "108.9"), (108 - 87.5, "20.5"), (90 + 2 * 5, "100"), (98.5 * 3.6, "354.6"), (109.2 * 3.6, "393.12"), (10.7 * 3.6, "38.52"), (207.7 * 3.6, "747.72"), (cos(354.6), "0.9956"), (cos(393.12), "0.8375"), (0.9956 * 0.8375, "0.8338"), (cos(38.52), "0.7824"), (cos(747.72), "0.8852"), (0.5 * (0.7824 + 0.8852), "0.8338"), (360 * 0.01, "3.6"))) and 87.5 + 21.4 > 108 and 2 * 10.7 > 108 - 87.5 and 87.5 < 90 + 2 * 5 < 108 and all(close(math.cos(two * 98.5 * t) * math.cos(two * 109.2 * t), 0.5 * math.cos(two * 10.7 * t) + 0.5 * math.cos(two * 207.7 * t), abs_=1e-9) and close(math.cos(two * 119.9 * t) * math.cos(two * 109.2 * t), 0.5 * math.cos(two * 10.7 * t) + 0.5 * math.cos(two * 229.1 * t), abs_=1e-9) for t in ts), says="(c) 10.7 MHz again, and 229.1 MHz, so it is heard as well.")
    # Example 3: the gearbox
    th = deg(math.atan2(-0.96, 0.28))
    a("ex3", _all((((1 + 0.28) / 2, "0.64"), (sqrt(0.64), "0.8"), ((1 - 0.28) / 2, "0.36"), (sqrt(0.36), "0.6"), (th, "-73.74"), (th + 360, "286.26"), (th / 2, "-36.87"), ((th + 360) / 2, "143.13"), (cos(th / 2), "0.8"), (sin(th / 2), "-0.6"), (cos((th + 360) / 2), "-0.8"), (sin((th + 360) / 2), "0.6"), (0.64 - 0.36, "0.28"), (2 * 0.8 * -0.6, "-0.96"), (2 * -0.8 * 0.6, "-0.96"), (2 * 0.8 * 0.6, "0.96"), (atan(0.6 / 0.8), "36.87"))) and close(0.28**2 + 0.96**2, 1) and close(143.13 - -36.87, 180), says="(c) Two, opposite each other: −36.87°, with $$(0.8, -0.6)$$, and 143.13°, with $$(-0.8, 0.6)$$.")
    a("mistakes", rounds_to(2 * sin(60), "1.73") and close(cos(0), 1) and close(sin(90), 1) and close(sin(180) / 2, 0, abs_=1e-12) and rounds_to((0.5 + 0.5) / (1 - 0.25), "1.33") and same(turn(1, 0, 90), (0, 1)), says="A slope of 0.5 on a slope of 0.5 is 1.33 and not 1.")

    # problems
    r2, r3, r6 = sqrt(2), sqrt(3), sqrt(6)
    a(1, _all((((r6 - r2) / 4, "0.2588"), (sin(15), "0.2588"), ((r2 - r6) / 4, "-0.2588"), (cos(105), "-0.2588"), (2 + r3, "3.732"), (tan(75), "3.732"), (sin(195), "-0.2588"), (cos(255), "-0.2588"), (2 - r3, "0.2679"), (tan(15), "0.2679"), ((2 + r3) * (2 - r3), "1"))) and close((r3 + 1) / (r3 - 1), (r3 + 1) ** 2 / 2) and close((r3 - 1) / (r3 + 1), (r3 - 1) ** 2 / 2) and close((1 + 1 / r3) / (1 - 1 / r3), 2 + r3), says="(c) $$2 + \\sqrt3 \\approx 3.732$$. (f) $$2 - \\sqrt3 \\approx 0.2679$$.")
    sa, ca, sb, cb = F(5, 13), F(12, 13), F(15, 17), F(-8, 17)
    al, be = deg(math.asin(5 / 13)), 180 - deg(math.asin(15 / 17))
    a(2, sa**2 + ca**2 == 1 and sb**2 + cb**2 == 1 and sa * cb + ca * sb == F(140, 221) and ca * cb - sa * sb == F(-171, 221) and sa * cb - ca * sb == F(-220, 221) and ca * cb + sa * sb == F(-21, 221) and (F(5, 12) - F(15, 8)) / (1 + F(5, 12) * F(15, 8)) == F(-140, 171) and F(5, 12) - F(15, 8) == F(-35, 24) and 1 + F(5, 12) * F(15, 8) == F(171, 96) and 13 * 17 == 221 and 140**2 + 171**2 == 221**2 == 48841 and 220**2 + 21**2 == 48841 and 140**2 == 19600 and 171**2 == 29241 and 220**2 == 48400 and _all(((al, "22.62"), (be, "118.07"), (22.62 + 118.07, "140.69"), (sin(140.69), "0.6335"), (140 / 221, "0.6335"))) and 90 < al + be < 180 and -180 < al - be < -90, says="(b) $$\\tfrac{140}{221}$$ and $$-\\tfrac{171}{221}$$, second quadrant.")
    t3 = 180 - deg(math.asin(0.28))
    a(3, _all(((0.28**2, "0.0784"), (1 - 0.0784, "0.9216"), (-sqrt(0.9216), "-0.96"), (2 * 0.28 * -0.96, "-0.5376"), (1 - 2 * 0.0784, "0.8432"), (-0.5376 / 0.8432, "-0.6376"), (2 * 0.8432**2 - 1, "0.4220"), ((-0.96) ** 3, "-0.884736"), (4 * -0.884736 + 2.88, "-0.6589"), (3 * 0.96, "2.88"), (t3, "163.74"), (2 * t3, "327.48"), (3 * t3, "491.22"), (491.22 - 360, "131.22"), (cos(131.22), "-0.659"), (cos(3 * t3), "-0.6589"), (cos(4 * t3), "0.4220"), (sin(2 * t3), "-0.5376"))) and all(close(cos(3 * x), 4 * cos(x) ** 3 - 3 * cos(x), abs_=1e-12) for x in angles) and 270 < 2 * t3 < 360, says="(a) −0.96. (b) −0.5376, 0.8432 and −0.6376. (c) The fourth. (d) 0.4220.")
    a(4, _all(((sqrt(2 - r2) / 2, "0.3827"), (sin(22.5), "0.3827"), (sqrt(2 + r2) / 2, "0.9239"), (cos(22.5), "0.9239"), (r2 - 1, "0.4142"), (tan(22.5), "0.4142"), (0.3827**2, "0.1465"), (0.9239**2, "0.8536"), (0.1465 + 0.8536, "1.0001"), (sin(30) ** 4, "0.0625"), (0.375 - 0.5 * 0.5 + 0.125 * -0.5, "0.0625"))) and close(r2 / (2 + r2), r2 - 1) and all(close(cos(3 * x) ** 2, 0.5 * (1 + cos(6 * x)), abs_=1e-12) and close(sin(x) ** 2 * cos(x) ** 2, (1 - cos(4 * x)) / 8, abs_=1e-12) and close(0.5 * cos(x) ** 2 * sin(x) ** 2, sin(2 * x) ** 2 / 8, abs_=1e-12) and close(sin(x) ** 4, 3 / 8 - cos(2 * x) / 2 + cos(4 * x) / 8, abs_=1e-12) for x in angles) and close(sin(90) ** 2 / 8, 1 / 8) and close(sum(sin(k + 0.5) ** 4 for k in range(360)) / 360, 3 / 8), says="(d) 45°, one eighth.")
    a(5, all(close(sin(5 * x) * cos(3 * x), 0.5 * (sin(8 * x) + sin(2 * x)), abs_=1e-12) and close(sin(x) * sin(x), 0.5 * (1 - cos(2 * x)), abs_=1e-12) for x in angles) and close(cos(75) * cos(15), 0.25) and close(sin(75) * sin(15), 0.25) and _all((((r3 + r2) / 4, "0.7866"), (sin(52.5) * cos(7.5), "0.7866"), (sin(52.5), "0.7934"), (cos(7.5), "0.9914"), (0.7934 * 0.9914, "0.7866"), (440 - 3, "437"), (440 + 3, "443"))) and all(close(2 * math.cos(two * 440 * t) * math.cos(two * 3 * t), math.cos(two * 437 * t) + math.cos(two * 443 * t), abs_=1e-9) for t in ts), says="(d) $$\\tfrac{\\sqrt3 + \\sqrt2}{4} \\approx 0.7866$$. (e) 437 Hz and 443 Hz.")
    cafe = turn(250, 600, 30)
    stat = turn(-400, 300, 30)
    a(6, _all(((250 * 0.8660, "216.5"), (600 * 0.5, "300"), (216.5 - 300, "-83.5"), (250 * 0.5, "125"), (600 * 0.8660, "519.6"), (125 + 519.6, "644.6"), (-400 * 0.8660, "-346.4"), (300 * 0.5, "150"), (-346.4 - 150, "-496.4"), (300 * 0.8660, "259.8"), (-200 + 259.8, "59.8"), (cafe[0], "-83.5"), (cafe[1], "644.6"), (stat[0], "-496.4"), (stat[1], "59.8"), (math.hypot(250, 600), "650"), (83.5**2 + 644.6**2, "422481"), (sqrt(422481), "650.0"), (496.4**2 + 59.8**2, "249989"), (sqrt(249989), "500.0"), (math.hypot(400, 300), "500"), (atan(83.5 / 644.6), "7.38"), (deg(math.atan2(250, 600)), "22.62"), (30 - 22.62, "7.38"), (cos(20), "0.9397"), (sin(20), "0.3420"), (-83.5 * 0.9397, "-78.46"), (644.6 * 0.3420, "220.45"), (-78.46 - 220.45, "-298.9"), (-83.5 * 0.3420, "-28.56"), (644.6 * 0.9397, "605.73"), (-28.56 + 605.73, "577.2"), (cos(50), "0.6428"), (sin(50), "0.7660"), (250 * 0.6428, "160.7"), (600 * 0.7660, "459.6"), (160.7 - 459.6, "-298.9"), (250 * 0.7660, "191.5"), (600 * 0.6428, "385.7"), (191.5 + 385.7, "577.2"), (deg(math.atan2(-400, 300)), "-53.13"), (30 - -53.13, "83.13"))) and same(turn(*cafe, 20), turn(250, 600, 50)) and same(turn(*turn(3, -2, 77), 130), turn(3, -2, 207)), says="(c) 7.38° to the left. (d) $$(-298.9, 577.2)$$ both ways. (e) With the clock.")
    hx, hy = 0.5 * cos(40) + 0.4 * cos(70), 0.5 * sin(40) + 0.4 * sin(70)
    a(7, _all(((0.50 * cos(40), "0.3830"), (0.50 * sin(40), "0.3214"), (0.40 * cos(70), "0.1368"), (0.40 * sin(70), "0.3759"), (0.3830 + 0.1368, "0.5198"), (0.3214 + 0.3759, "0.6973"), (hx, "0.5198"), (hy, "0.6973"), (cos(40), "0.7660"), (sin(40), "0.6428"), (0.7660 * 0.8660, "0.6634"), (0.6428 * 0.5, "0.3214"), (0.6634 - 0.3214, "0.3420"), (0.6428 * 0.8660, "0.5567"), (0.7660 * 0.5, "0.3830"), (0.5567 + 0.3830, "0.9397"), (cos(70), "0.3420"), (sin(70), "0.9397"), (2 * 0.50 * 0.40, "0.40"), (0.25 + 0.16 + 0.40 * 0.8660, "0.7564"), (sqrt(0.7564), "0.8697"), (math.hypot(hx, hy), "0.8697"), (0.70**2, "0.49"), ((0.49 - 0.41) / 0.40, "0.2"), (deg(math.acos(0.2)), "78.46"), (0.5198**2 + 0.6973**2, "0.7564"), (sqrt(0.25 + 0.16 + 0.40), "0.90"), (sqrt(0.25 + 0.16 - 0.40), "0.10"))) and all(close(math.hypot(0.5 * cos(x) + 0.4 * cos(x + y), 0.5 * sin(x) + 0.4 * sin(x + y)) ** 2, 0.41 + 0.4 * cos(y), abs_=1e-12) for x, y in pairs), says="(c) r = 0.8697 m. (d) 78.46°, or −78.46°.")

    def wave(kind, f, t):
        return math.sin(two * f * t) if kind == "s" else math.cos(two * f * t)

    def signal(t):
        return 3 * wave("s", 5, t) + 2 * wave("s", 8, t)

    def mean_with(kind, f):
        return sum(signal((k + 0.5) / 2000) * wave(kind, f, (k + 0.5) / 2000) for k in range(2000)) / 2000

    a(8, all(close(signal(t) * wave("s", 5, t), 1.5 - 1.5 * wave("c", 10, t) + wave("c", 3, t) - wave("c", 13, t), abs_=1e-9) and close(signal(t) * wave("s", 8, t), 1.5 * wave("c", 3, t) - 1.5 * wave("c", 13, t) + 1 - wave("c", 16, t), abs_=1e-9) and close(signal(t) * wave("s", 6, t), 1.5 * wave("c", 1, t) - 1.5 * wave("c", 11, t) + wave("c", 2, t) - wave("c", 14, t), abs_=1e-9) and close(signal(t) * wave("c", 5, t), 1.5 * wave("s", 10, t) + wave("s", 13, t) + wave("s", 3, t), abs_=1e-9) for t in ts) and close(mean_with("s", 5), 1.5, abs_=1e-9) and close(mean_with("s", 8), 1, abs_=1e-9) and close(mean_with("s", 6), 0, abs_=1e-9) and close(mean_with("c", 5), 0, abs_=1e-9) and _all(((360 * 5 * 0.05, "90"), (360 * 8 * 0.05, "144"), (sin(144), "0.5878"), (3 + 2 * 0.5878, "4.1756"), (cos(54), "0.5878"), (-cos(234), "0.5878"), (1.5 + 1.5 + 0.5878 + 0.5878, "4.1756"), (360 * 10 * 0.05, "180"), (360 * 3 * 0.05, "54"), (360 * 13 * 0.05, "234"), (2 * 1.5, "3"))), says="(c) Average 1, amplitude 2. (d) Average 0: no 6 Hz. (e) Average 0, although the tone is there.")

    def view(d, lo=0.8, hi=2.0):
        return atan(hi / d) - atan(lo / d)

    best = max((view(d / 1000), d / 1000) for d in range(300, 4000))
    kick = max((view(d / 100, 10, 15.6), d / 100) for d in range(100, 6000))
    a(9, all(close(tan(view(d)), 1.2 * d / (d * d + 1.6), rel=1e-9) and d + 1.6 / d >= 2 * sqrt(1.6) - 1e-12 for d in (0.5, 0.8, 1.1, 1.265, 1.5, 2, 5)) and _all(((1.2 * 1.5, "1.8"), (2.25 + 1.6, "3.85"), (1.8 / 3.85, "0.4675"), (atan(0.4675), "25.06"), (view(1.5), "25.06"), (sqrt(1.6), "1.265"), (2 * sqrt(1.6), "2.52982"), (1.2 / 2.52982, "0.47434"), (atan(0.47434), "25.38"), (best[0], "25.38"), (best[1], "1.265"), (10 + 5.6, "15.6"), (10 * 15.6, "156"), (sqrt(156), "12.49"), (5.6 / (2 * 12.49), "0.2242"), (atan(0.2242), "12.64"), (kick[0], "12.64"), (kick[1], "12.49"), (view(5, 10, 15.6), "8.79"), (view(30, 10, 15.6), "9.04"), (atan(2.0 / 1.265), "57.69"), (atan(0.8 / 1.265), "32.31"), (57.69 + 32.31, "90"))), says="(d) 12.49 m back, where the angle is 12.64°.")
    p1, p2, dl = 52.52, 48.86, 13.40 - 2.35
    exact = math.acos(sin(p1) * sin(p2) + cos(p1) * cos(p2) * cos(dl))
    hav = sin((p1 - p2) / 2) ** 2 + cos(p1) * cos(p2) * sin(dl / 2) ** 2
    tiny = sin(0.00045)
    a(10, close(2 * math.asin(sqrt(hav)), exact, rel=1e-9) and all(close(sin((x - y) / 2) ** 2 + cos(x) * cos(y) * sin(z / 2) ** 2, (1 - (sin(x) * sin(y) + cos(x) * cos(y) * cos(z))) / 2, abs_=1e-12) for x, y, z in ((52.52, 48.86, 11.05), (10, -35, 80), (-60, 20, 170), (0, 0, 1))) and _all(((dl, "11.05"), (sin(p1), "0.7936"), (sin(p2), "0.7531"), (cos(p1), "0.6085"), (cos(p2), "0.6579"), (cos(dl), "0.9815"), (0.7936 * 0.7531, "0.5977"), (0.6085 * 0.6579 * 0.9815, "0.3929"), (0.5977 + 0.3929, "0.9906"), (deg(math.acos(0.9906)), "7.862"), (rad(7.862), "0.13722"), (0.13722 * 6371, "874"), ((p1 - p2) / 2, "1.83"), (dl / 2, "5.525"), (sin(1.83), "0.03193"), (sin(5.525), "0.09628"), (0.03193**2, "0.001020"), (0.6085 * 0.6579 * 0.09628**2, "0.003711"), (0.001020 + 0.003711, "0.004731"), (sqrt(0.004731), "0.06878"), (deg(math.asin(0.06878)), "3.944"), (2 * 3.944, "7.888"), (rad(7.888), "0.13767"), (0.13767 * 6371, "877"), (exact * 6371, "877"), (deg(math.acos(0.9905)) - deg(math.acos(0.9906)), "0.04"), (cos(0.0009), "0.99999999988"), (tiny * 1e6, "7.854"), (rad(0.0009) * 1e5, "1.5708"), (rad(0.0009) * 6371000, "100"), (2 * pi * 6371 / 360, "111.2"), (3.66 * 111.2, "407"), (11.05 * 111.2 * 0.633, "778"), (math.hypot(407, 778), "878"), ((0.6085 + 0.6579) / 2, "0.633"))) and rad(deg(math.acos(0.9905)) - deg(math.acos(0.9906))) * 6371 > 4 and round(cos(0.0009), 8) == 1 and close(sqrt(tiny**2), tiny), says="(a) 874 km. (d) 877 km, and this is the one to trust. (e) The first gives 0 m and the second 100 m.")
    a(11, _all(((cos(45) * cos(30) - sin(45) * sin(30), "0.2588"), (cos(45) * cos(30) + sin(45) * sin(30), "0.9659"), (cos(15), "0.9659"), (cos(75), "0.2588"), (cos(30), "0.866"), (sin(75), "0.9659"))) and cos(15) > cos(30) and not close(cos(50) ** 2 - sin(50) ** 2, 1), says="(b) The minus should be a plus, and cos 15° = 0.9659.")
    t1 = F(1, 5)
    t2 = 2 * t1 / (1 - t1 * t1)
    t4 = 2 * t2 / (1 - t2 * t2)
    a(12, (F(1, 2) + F(1, 3)) / (1 - F(1, 6)) == 1 and t2 == F(5, 12) and t4 == F(120, 119) and (t4 - 1) / (1 + t4) == F(1, 239) and F(2, 5) * F(25, 24) == F(5, 12) and F(5, 6) * F(144, 119) == F(120, 119) and 119**2 + 120**2 == 28561 == 169**2 and _all(((atan(0.2), "11.30993"), (4 * 11.30993, "45.2397"), (atan(1 / 239), "0.2397"), (45.2397 - 0.2397, "45.0000"), (4 * atan(0.2) - atan(1 / 239), "45.0000"), (atan(0.5) + atan(1 / 3), "45.0000"), (0.24 + 180, "180.24"), (0.24 - 180, "-179.76"))) and close(16 * math.atan(0.2) - 4 * math.atan(1 / 239), pi), says="(b) $$\\tfrac{5}{12}$$ and $$\\tfrac{120}{119}$$. (c) $$\\tfrac{1}{239}$$.")

    def total(x, n):
        return (cos(x / 2) - cos((n + 0.5) * x)) / (2 * sin(x / 2))

    a(13, all(close(2 * sin(k * x) * sin(x / 2), cos((k - 0.5) * x) - cos((k + 0.5) * x), abs_=1e-12) for k in (1, 2, 7) for x in angles) and all(close(sum(sin(k * x) for k in range(1, n + 1)), total(x, n), abs_=1e-9) for x, n in ((30, 12), (1, 180), (60, 2), (7, 25), (130, 9))) and close(total(30, 12), 0, abs_=1e-12) and _all(((0.5 * 30, "15"), (12.5 * 30, "375"), (total(1, 180), "114.59"), (1 / tan(0.5), "114.59"), (114.59 / 180, "0.6366"), (2 / pi, "0.6366"), (sin(60) + sin(120), "1.732"), ((0.866 + 0.866) / 1, "1.732"), (2 * sin(30), "1"), (180.5 - 180, "0.5"))) and close(cos(180.5), -cos(0.5)), says="(c) 0. (d) 114.59, and the average 0.6366.")

    # the paper: Volder 1959
    x, y, reached, steps = 1.0, 0.0, 0.0, []
    for k in range(5):
        sign = 1 if reached < 30 else -1
        x, y = x - sign * y / 2**k, y + sign * x / 2**k
        reached += sign * atan(2.0**-k)
        steps.append((sign, x, y, reached))
    k5 = math.prod(sqrt(1 + 4.0**-k) for k in range(5))
    k23 = math.prod(sqrt(1 + 4.0**-k) for k in range(23))
    a("paper", [s[0] for s in steps] == [1, -1, 1, -1, 1] and [(s[1], s[2]) for s in steps[:4]] == [(1, 1), (1.5, 0.5), (1.375, 0.875), (1.484375, 0.703125)] and _all(((atan(1), "45"), (atan(0.5), "26.565"), (atan(0.25), "14.036"), (atan(0.125), "7.125"), (atan(0.0625), "3.576"), (45 - 26.565, "18.435"), (18.435 + 14.036, "32.471"), (32.471 - 7.125, "25.346"), (25.346 + 3.576, "28.922"), (steps[4][1], "1.440430"), (steps[4][2], "0.795898"), (1.5 - 0.5 / 4, "1.375"), (0.5 + 1.5 / 4, "0.875"), (k5, "1.645689"), (1 + 4.0**-3, "1.015625"), (1 + 4.0**-4, "1.00390625"), (1.440430 / 1.645689, "0.8753"), (0.795898 / 1.645689, "0.4836"), (cos(28.922), "0.8753"), (sin(28.922), "0.4836"), (k23, "1.646760258"))) and all(close(sin(x_) + cos(x_) * tan(al_), sin(x_ + al_) / cos(al_), abs_=1e-12) and close(1 / cos(al_), sqrt(1 + tan(al_) ** 2)) for x_ in angles for al_ in (45, 26.565, 7.125)) and abs(k23 - 1.646760255) < 5e-9, says="The two agree in nine digits, and the tenth differs.")

    # the code section
    def cordic(target):
        cx, cy, got = 1.0, 0.0, 0.0
        for k in range(24):
            sign = 1 if got < target else -1
            cx, cy = cx - sign * cy * 2.0**-k, cy + sign * cx * 2.0**-k
            got += sign * atan(2.0**-k)
        stretch = math.prod(sqrt(1 + 4.0**-k) for k in range(24))
        return cx / stretch, cy / stretch

    home = (120.0, 50.0)
    for _ in range(12):
        home = turn(*home, 30)
    a("code", all(close(cordic(t)[0], cos(t), abs_=5e-7) and close(cordic(t)[1], sin(t), abs_=5e-7) for t in (30, 75, -50)) and rounds_to(math.prod(sqrt(1 + 4.0**-k) for k in range(24)), "1.646760258") and rounds_to(turn(120, 50, 30)[0], "78.92") and rounds_to(turn(120, 50, 30)[1], "103.30") and close(home[0], 120, abs_=1e-9) and close(home[1], 50, abs_=1e-9), says="stretch 1.646760258")


# ----- 6.9 trigonometric equations -----


def _zeros(fn, lo=0.0, hi=360.0, eps=2e-3):
    """The places in [lo, hi) where fn is zero, to one decimal, from a scan in steps of 0.01."""
    hit = [lo + i / 100 for i in range(round((hi - lo) * 100)) if abs(fn(lo + i / 100)) < eps]
    groups = []
    for x in hit:
        if groups and x - groups[-1][-1] < 0.02:
            groups[-1].append(x)
        else:
            groups.append([x])
    if len(groups) > 1 and groups[0][0] == lo and hi - groups[-1][-1] < 0.02:
        groups[0] = [x - (hi - lo) for x in groups.pop()] + groups[0]
    return [round((g[0] + g[-1]) / 2, 1) + 0.0 for g in groups]


def _crossings(fn, lo, hi, parts=20000):
    """How often fn changes its sign between lo and hi."""
    values = [fn(lo + (hi - lo) * (i + 0.5) / parts) for i in range(parts)]
    return sum(1 for i in range(1, parts) if (values[i - 1] > 0) != (values[i] > 0))


def _clock(t):
    """Hours after midnight as a clock time."""
    minutes = round(t * 60)
    return f"{minutes // 60 % 24:02d}:{minutes % 60:02d}"


@page(S + "trigonometric-equations/")
def _(a):
    rad, deg, pi, sqrt = math.radians, math.degrees, math.pi, math.sqrt
    angles = (-250, -91, -20, 7, 35, 50, 130, 200, 250, 340, 415)
    pairs = [(x, y) for x in angles for y in (-130, -40, 15, 25, 77, 160, 290)]

    def sin(x):
        return math.sin(rad(x))

    def cos(x):
        return math.cos(rad(x))

    def tan(x):
        return math.tan(rad(x))

    def asin(x):
        return deg(math.asin(x))

    def acos(x):
        return deg(math.acos(x))

    def atan(x):
        return deg(math.atan(x))

    def tide(t):
        return 3.0 + 2.0 * cos(28.8 * (t - 1.5))

    def grid(lo, hi, step=0.25):
        return [lo + i * step for i in range(round((hi - lo) / step) + 1)]

    def away(x, *marks):
        return all(abs(x - m) > 0.02 for m in marks)

    # the opening
    day = [1.5 + (107.46 + 360 * k) / 28.8 for k in (0, 1)] + [1.5 + (-107.46 + 360 * k) / 28.8 for k in (1, 2)]
    a("opening", close(28.8 * 12.5, 360) and _all(((acos(-0.3), "107.46"), (107.46 / 28.8, "3.731"), (1.5 + 3.731, "5.231"), (tide(12), "4.07"), (tide(1.5), "5.0"), ((2.4 - 3.0) / 2.0, "-0.3"))) and [_clock(t) for t in sorted(day)] == ["05:14", "10:16", "17:44", "22:46"] and all(close(tide(t), 2.4, abs_=0.001) for t in day) and _crossings(lambda t: tide(t) - 2.4, 0, 24) == 4 and tide(10.5) > 2.4, says="by noon it stands at 4.07 m")
    # Steps 2 and 3: the basic equations
    a("basic", _all(((asin(0.8), "53.13"), (180 - 53.13, "126.87"), (asin(-0.3), "-17.46"), (180 + 17.46, "197.46"), (-17.46 + 360, "342.54"), (-107.46 + 360, "252.54"), (atan(2), "63.43"), (63.43 + 180, "243.43"), (sin(126.87), "0.8"), (cos(72.54), "0.3"), (sin(197.46), "-0.3"), (cos(252.54), "-0.3"), (tan(243.43), "2.00"))) and _zeros(lambda x: sin(x) - 0.8) == [53.1, 126.9] and _zeros(lambda x: sin(x) + 0.3) == [197.5, 342.5] and _zeros(lambda x: cos(x) + 0.3) == [107.5, 252.5] and _zeros(lambda x: tan(x) - 2) == [63.4, 243.4] and _zeros(lambda x: sin(x) - 1) == [90.0] and _zeros(lambda x: sin(x) + 1) == [270.0] and _zeros(sin) == [0.0, 180.0] and _zeros(lambda x: sin(x) - 1.2) == [], says="You do not have to learn the table.")
    # Step 4: an angle in disguise
    a("inner", _all(((1.5 + 107.46 / 28.8, "5.231"), (1.5 - 107.46 / 28.8, "-2.231"), (360 / 28.8, "12.5"))) and _zeros(lambda x: sin(3 * x) - 0.5) == [10.0, 50.0, 130.0, 170.0, 250.0, 290.0] and close(30 / 3, 10) and close(150 / 3, 50) and close(360 / 3, 120), says="Six solutions.")
    # Step 5: the window
    a("window", _all(((5.231 + 12.5, "17.731"), (5.231 + 25, "30.231"), (5.231 - 12.5, "-7.269"), (-2.231 + 12.5, "10.269"), (-2.231 + 25, "22.769"), (28.8 * 6.5, "187.2"), (3.0 + 2.0 * cos(187.2), "1.02"))) and [_clock(t) for t in (5.231, 10.269, 17.731, 22.769, -2.231 + 24)] == ["05:14", "10:16", "17:44", "22:46", "21:46"] and len(_zeros(lambda x: sin(5 * x) - 0.2)) == 10 and close(2 * 12.5, 25), says="Never assume that it starts at 0.")
    # Step 6: algebra first
    a("algebra", _zeros(lambda x: 2 * sin(x) ** 2 - sin(x) - 1) == [90.0, 210.0, 330.0] and _zeros(lambda x: 2 * cos(x) ** 2 + 3 * sin(x) - 3) == [30.0, 90.0, 150.0] and _zeros(lambda x: sin(2 * x) - sin(x)) == [0.0, 60.0, 180.0, 300.0] and all(close((2 * s + 1) * (s - 1), 2 * s * s - s - 1) and close((2 * s - 1) * (s - 1), 2 * s * s - 3 * s + 1) for s in (-0.7, 0.2, 0.5, 1.3)), says="one function of one angle on the left, a number on the right")
    # Step 7: moves that lose and moves that invent
    a("traps", _zeros(lambda x: 2 * cos(x) - 1) == [60.0, 300.0] and _zeros(lambda x: sin(x) - cos(x)) == [45.0, 225.0] and _zeros(lambda x: sin(x) + cos(x) - 1) == [0.0, 90.0] and _zeros(lambda x: sin(2 * x)) == [0.0, 90.0, 180.0, 270.0] and _zeros(lambda x: sin(x) + cos(x) + 1) == [180.0, 270.0] and all(close((sin(x) + cos(x)) ** 2, 1 + sin(2 * x), abs_=1e-12) for x in angles) and close(2 * sin(90), 2) and close(cos(90), 0, abs_=1e-12), says="So this equation has no solution.")
    # Step 8: the same function on both sides
    a("same", _zeros(lambda x: cos(3 * x) - cos(x)) == [0.0, 90.0, 180.0, 270.0] and _zeros(lambda x: sin(2 * x) - cos(x)) == [30.0, 90.0, 150.0, 270.0] and _zeros(lambda x: cos(x) * (2 * sin(x) - 1)) == [30.0, 90.0, 150.0, 270.0] and all(close(cos(x), sin(90 - x), abs_=1e-12) for x in angles), says="Two roads to one answer are a good check.")
    # Step 9: inequalities
    a("inequality", _all(((252.54 - 107.46, "145.08"), (145.08 / 28.8, "5.04"), (100 * 145.08 / 360, "40.3"), (107.46 + 360, "467.46"))) and all((tide(t) < 2.4) == (5.231 < t < 10.269 or 17.731 < t < 22.769) for t in grid(0, 24, 0.01) if away(t, 5.231, 10.269, 17.731, 22.769)) and all((sin(x) > 0.5) == (30 < x < 150) for x in grid(0, 360) if away(x, 30, 150)) and all((cos(x) > -0.3) == (-107.46 < x < 107.46) for x in grid(-180, 180) if away(x, -107.46, 107.46)) and all((tan(x) > 1) == (45 < x < 90 or 225 < x < 270) for x in grid(0, 360) if away(x, 45, 90, 225, 270)), says="solve the equation, mark the crossings, test one point in every stretch")
    # Step 10: no algebra
    seq = [1.0]
    for _ in range(200):
        seq.append(math.cos(seq[-1]))
    in_degrees = 1.0
    for _ in range(200):
        in_degrees = cos(in_degrees)
    a("fixed", _all(((math.cos(0.7), "0.7648"), (math.cos(0.8), "0.6967"), (math.cos(0.75), "0.7317"), (math.cos(0.725), "0.7485"), (math.cos(1), "0.54"), (seq[1], "0.5403"), (seq[2], "0.8576"), (seq[3], "0.6543"), (seq[4], "0.7935"), (seq[5], "0.7014"), (seq[-1], "0.7391"), (deg(0.7391), "42.35"), (in_degrees, "0.99985"))) and _crossings(lambda x: math.cos(x) - x, -20, 20) == 1 and math.cos(0.75) < 0.75 and math.cos(0.725) > 0.725, says="As an angle that is 42.35°.")
    # the proof
    a("proof", all(close(sin(x) - sin(y), 2 * cos((x + y) / 2) * sin((x - y) / 2), abs_=1e-12) and close(cos(x) - cos(y), -2 * sin((x + y) / 2) * sin((x - y) / 2), abs_=1e-12) and close(sin(x) * cos(y) - cos(x) * sin(y), sin(x - y), abs_=1e-12) and close(sin(x + y) - sin(x - y), 2 * cos(x) * sin(y), abs_=1e-12) for x, y in pairs), says="there is no third factor that could hide another solution")

    # Example 1: the wiper
    def blade(t):
        return 55 - 55 * cos(240 * t)

    a("ex1", _all(((-20 / 55, "-0.3636"), (acos(-0.3636), "111.32"), (111.32 / 240, "0.4638"), (360 / 240, "1.5"), (0.4638 + 1.5, "1.964"), (0.4638 + 3, "3.464"), (-0.4638 + 1.5, "1.036"), (-0.4638 + 3, "2.536"), (-0.4638 + 4.5, "4.036"), (1.036 - 0.464, "0.572"), (1.964 - 1.036, "0.928"), (0.572 + 0.928, "1.5"), (360 - 111.32, "248.68"), (248.68 - 111.32, "137.36"), (137.36 / 360, "0.382"), (240 * 0.4638, "111.31"), (cos(111.31), "-0.3634"), (55 + 55 * 0.3634, "74.99"), (blade(0.75), "110"))) and _crossings(lambda t: blade(t) - 75, 0, 4) == 5 and all(close(blade(t), 75, abs_=0.05) for t in (0.464, 1.036, 1.964, 2.536, 3.464)) and all(close(blade(t), 55, abs_=1e-9) for t in (0.375, 1.125, 1.875)) and sum(1 for t in grid(0, 1.5, 0.0005) if blade(t) > 75) / 3000 < 0.385, says="(a) 0.464 s, 1.036 s, 1.964 s, 2.536 s and 3.464 s. (b) 0.572 s and 0.928 s in turn.")

    # Example 2: a tone and its octave
    def octave(u):
        return cos(u) + cos(2 * u)

    a("ex2", _zeros(octave) == [60.0, 180.0, 300.0] and _all(((360 * 220 / 1000, "79.2"), (60 / 79.2, "0.758"), (180 / 79.2, "2.273"), (300 / 79.2, "3.788"), (360 / 79.2, "4.545"), (cos(170), "-0.9848"), (cos(340), "0.9397"), (-0.9848 + 0.9397, "-0.045"), (octave(190), "-0.045"), (2 * -1 - 1, "-3"))) and octave(50) > 0 > octave(70) and octave(290) < 0 < octave(310) and all(octave(u) <= 1e-12 for u in grid(150, 210)) and all(close(octave(u), (2 * cos(u) - 1) * (cos(u) + 1), abs_=1e-12) for u in angles), says="(b) At 0.758 ms, 2.273 ms and 3.788 ms.")

    # Example 3: the weight on the spring
    def weight(u):
        return 3 * sin(u) + 4 * cos(u)

    a("ex3", _zeros(lambda u: weight(u) - 4) == [0.0, 73.7] and _zeros(lambda u: 3 * sin(u) - 4 * cos(u) - 4) == [106.3, 180.0] and _all(((asin(0.96), "73.74"), (180 - 73.74, "106.26"), (3 * 0.96, "2.88"), (4 * 0.28, "1.12"), (2.88 + 1.12, "4"), (2.88 - 1.12, "1.76"), (weight(180), "-4"), (weight(106.26), "1.76"), (73.74 / 720, "0.1024"), (0.1024 + 0.5, "0.6024"), (106.26 / 720, "0.148"), (180 / 720, "0.25"), (cos(53.13), "0.6"), (sin(53.13), "0.8"), (126.87 - 53.13, "73.74"), (24 / 25, "0.96"))) and close(0.96**2 + 0.28**2, 1) and all(close(16 * (1 - s * s) - (4 - 3 * s) ** 2, -(25 * s * s - 24 * s)) for s in (-0.5, 0.3, 0.96)) and all(close(weight(u), 5 * sin(u + 53.13), abs_=1e-3) for u in angles) and max(weight(u) for u in grid(0, 360)) < 5.0001, says="(a) At 0.102 s, 0.5 s, 0.602 s and 1 s. (b) Twice.")

    # problems
    a(1, _zeros(lambda x: sin(x) - sqrt(3) / 2) == [60.0, 120.0] and _zeros(lambda x: cos(x) + 0.5) == [120.0, 240.0] and _zeros(lambda x: tan(x) + 1) == [135.0, 315.0] and _zeros(lambda x: sin(x) + 0.6) == [216.9, 323.1] and _zeros(lambda x: cos(x) - 1.2) == [] and _zeros(lambda x: sin(x) + 1) == [270.0] and _all(((asin(-0.6), "-36.87"), (180 + 36.87, "216.87"), (360 - 36.87, "323.13"), (sin(120), "0.866"), (cos(240), "-0.5"), (tan(315), "-1"), (sin(216.87), "-0.6"), (atan(-1), "-45"))), says="(a) 60° and 120°. (b) 120° and 240°. (c) 135° and 315°. (d) 216.87° and 323.13°.")
    a(2, _zeros(lambda x: sin(2 * x) - 0.5) == [15.0, 75.0, 195.0, 255.0] and _zeros(lambda x: cos(3 * x - 30), 0, 180.01) == [40.0, 100.0, 160.0] and _zeros(lambda x: tan(x / 2) - 1, 0, 720) == [90.0, 450.0] and _zeros(lambda x: 2 * cos(x + 20) - 1) == [40.0, 280.0] and len(_zeros(lambda x: sin(4 * x) + 0.9)) == 8 and _zeros(lambda x: cos(x / 3) - 0.5) == [180.0] and _all(((sin(510), "0.5"), (3 * 160 - 30, "450"), (tan(225), "1"), (2 * cos(300), "1"))), says="(a) 15°, 75°, 195° and 255°. (b) 40°, 100° and 160°. (c) 90° and 450°. (d) 40° and 280°. (e) Eight, and one.")
    a(3, _zeros(lambda x: 2 * cos(x) ** 2 - cos(x) - 1) == [0.0, 120.0, 240.0] and _zeros(lambda x: sin(x) ** 2 - sin(x)) == [0.0, 90.0, 180.0] and _zeros(lambda x: 2 * sin(x) ** 2 + 3 * cos(x) - 3) == [0.0, 60.0, 300.0] and _zeros(lambda x: tan(x) ** 2 - 3) == [60.0, 120.0, 240.0, 300.0] and _zeros(lambda x: cos(2 * x) - sin(x)) == [30.0, 150.0, 270.0] and _zeros(lambda x: 2 * sin(x) ** 2 - 5 * sin(x) + 2) == [30.0, 150.0] and _all(((2 * 0.25 + 0.5 - 1, "0"), (2 * 0.75 + 1.5, "3"), (cos(540), "-1"), (sin(270), "-1"), (2 * 0.25 - 2.5 + 2, "0"))) and all(close((2 * s - 1) * (s - 2), 2 * s * s - 5 * s + 2) for s in (-1, 0.3, 2.5)), says="(a) 0°, 120° and 240°. (b) 0°, 90° and 180°. (c) 0°, 60° and 300°. (d) 60°, 120°, 240° and 300°. (e) 30°, 150° and 270°.")
    a(4, _zeros(lambda x: sin(3 * x) - sin(x)) == [0.0, 45.0, 135.0, 180.0, 225.0, 315.0] and _zeros(lambda x: cos(2 * x) - cos(x + 30)) == [30.0, 110.0, 230.0, 350.0] and _zeros(lambda x: 3 * sin(x) - cos(x)) == [18.4, 198.4] and rounds_to(atan(1 / 3), "18.43") and _zeros(lambda x: tan(2 * x) - tan(x + 40)) == [40.0, 220.0] and _zeros(lambda x: sin(x) - cos(x) - 1) == [90.0, 180.0] and _all(((sin(135), "0.7071"), (sin(405), "0.7071"), (cos(220), "-0.766"), (cos(140), "-0.766"))) and close(tan(440), tan(80)) and close(tan(260), tan(80)) and all(close((sin(x) - cos(x)) ** 2, 1 - sin(2 * x), abs_=1e-12) for x in angles), says="(a) 0°, 45°, 135°, 180°, 225° and 315°. (b) 30°, 110°, 230° and 350°. (c) 18.43° and 198.43°. (d) 40° and 220°. (e) 90° and 180°.")
    a(5, _all(((acos(-0.2), "101.54"), (360 - 101.54, "258.46"), (258.46 - 101.54, "156.92"), (tan(60), "1.73"), (tan(120), "-1.73"), (tan(240), "1.73"), (tan(300), "-1.73"), (tan(20), "0.36"), (sqrt(0.5), "0.7071"))) and all((sin(x) >= 0.5) == (30 <= x <= 150) for x in grid(0, 360) if away(x, 30, 150)) and all((cos(x) < -0.2) == (101.54 < x < 258.46) for x in grid(0, 360) if away(x, 101.54, 258.46)) and all((tan(x) < 1) == (x < 45 or 90 < x < 225 or x > 270) for x in grid(0, 360) if away(x, 45, 90, 225, 270)) and all((2 * sin(x) ** 2 < 1) == (x < 45 or 135 < x < 225 or x > 315) for x in grid(0, 360) if away(x, 45, 135, 225, 315)) and all((sin(2 * x) > 0) == (0 < x < 90 or 180 < x < 270) for x in grid(0, 360) if away(x, 0, 90, 180, 270, 360)) and all((2 * sin(x) ** 2 < 1) == (cos(2 * x) > 0) for x in grid(0, 360) if away(x, 45, 135, 225, 315)), says="(b) $$101.54° < x < 258.46°$$. (c) From 0° to 45°, from 90° to 225° and from 270° to 360°.")
    start = datetime.date(2025, 1, 1)
    dates = [(start + datetime.timedelta(days=n - 1)).strftime("%-d %B") for n in (103, 240, 12, 331)]

    def length(d):
        return 12.24 + 4.59 * sin(360 / 365 * (d - 80))

    a(6, dates == ["13 April", "28 August", "12 January", "27 November"] and _all(((1.76 / 4.59, "0.38344"), (asin(0.38344), "22.55"), (180 - 22.55, "157.45"), (80 + 365 / 360 * 22.55, "102.86"), (80 + 365 / 360 * 157.45, "239.64"), (239.64 - 102.86, "136.8"), ((8 - 12.24) / 4.59, "-0.92375"), (asin(-0.92375), "-67.48"), (180 + 67.48, "247.48"), (80 + 365 / 360 * -67.48, "11.58"), (80 + 365 / 360 * 247.48, "330.92"), (11.58 + 365, "376.58"), (376.58 - 330.92, "45.7"), ((17 - 12.24) / 4.59, "1.037"), (12.24 + 4.59, "16.83"), (80 + 91.25, "171.25"), (171.25 - 102.86, "68.39"), (239.64 - 171.25, "68.39"), (sin(22.55), "0.3835"), (12.24 + 4.59 * 0.3835, "14.00"), (365 / 4, "91.25"))) and close(length(102.86), 14, abs_=0.01) and close(length(330.92), 8, abs_=0.01) and sum(1 for d in range(1, 366) if length(d) > 14) == 137 and sum(1 for d in range(1, 366) if length(d) < 8) in (45, 46), says="(a) About 13 April and 28 August. (b) About 137 days. (c) About 12 January and 27 November, and about 46 days. (d) Never.")
    a(7, _all(((360 * 440 / 1000, "158.4"), (12 / 15, "0.8"), (asin(0.8), "53.13"), (180 - 53.13, "126.87"), (180 + 53.13, "233.13"), (360 - 53.13, "306.87"), (53.13 / 158.4, "0.335"), (126.87 / 158.4, "0.801"), (233.13 / 158.4, "1.472"), (306.87 / 158.4, "1.937"), (360 / 158.4, "2.273"), (126.87 - 53.13, "73.74"), (2 * 73.74 / 360, "0.41"), (12 / 12.5, "0.96"), (asin(0.96), "73.74"), (180 - 73.74, "106.26"), (106.26 - 73.74, "32.52"), (2 * 32.52 / 360, "0.181"), (233.13 - 53.13, "180"))) and close(sum(1 for u in grid(0, 360, 0.01) if abs(15 * sin(u)) > 12) / 36000, 0.4097, abs_=0.001) and close(sum(1 for u in grid(0, 360, 0.01) if abs(12.5 * sin(u)) > 12) / 36000, 0.1807, abs_=0.001) and all(abs(12 * sin(u)) <= 12 for u in grid(0, 360)), says="(b) 41%. (c) No. (d) About 18%, and it ends at 12 V.")
    orders = {lam: [m for m in range(-9, 10) if abs(m * lam / 1666.7) <= 1] for lam in (532, 650)}
    a(8, _all(((1e6 / 600, "1666.7"), (532 / 1666.7, "0.3192"), (asin(0.3192), "18.61"), (2 * 0.3192, "0.6384"), (asin(0.6384), "39.67"), (3 * 0.3192, "0.9576"), (asin(0.9576), "73.26"), (4 * 0.3192, "1.2768"), (tan(18.61), "0.3367"), (2.0 * 0.3367, "0.67"), (tan(39.67), "0.8293"), (2.0 * 0.8293, "1.66"), (tan(73.26), "3.3247"), (2.0 * 3.3247, "6.65"), (650 / 1666.7, "0.39"), (asin(0.39), "22.95"), (2 * 0.39, "0.78"), (asin(0.78), "51.26"), (3 * 0.39, "1.17"), (1e6 / 532, "1880"), (1666.7 / 532, "3.13"), (1666.7 / 650, "2.56"))) and len(orders[532]) == 7 and len(orders[650]) == 5 and orders[532][-1] == 3 and orders[650][-1] == 2, says="(b) Seven. (c) 0.67 m, 1.66 m and 6.65 m. (d) Five. (e) More than 1880.")
    cands = [5.25 + 15 * k for k in range(10)]
    a(9, _all(((360 * 2 / 30, "24"), (126 / 24, "5.25"), (360 / 24, "15"), (360 * 2 / 300, "2.4"), (47 / 2.4, "19.58"), (51 / 2.4, "21.25"), (2 / 2.4, "0.83"), (2 / 24, "0.083"), (7.5 * 2.4, "18"), (24 * 20.25, "486"), (486 - 360, "126"), (2.4 * 20.25, "48.6"), (360 / 2.4, "150"))) and cands[:4] == [5.25, 20.25, 35.25, 50.25] and [d for d in cands if 19.58 <= d <= 21.25] == [20.25] and all(close(24 * d % 360, 126) for d in cands), says="(b) From 19.58 m to 21.25 m. (c) 20.25 m.")

    def bottom(x):
        return cos(x) + 0.75 * sin(x)

    a(10, _all(((40 * 9.81, "392.4"), (0.75 * 392.4, "294.3"), (294.3 / 1.2, "245.25"), (294.3 / 0.75, "392.4"), (0.75**2, "0.5625"), (1.2**2, "1.44"), (2 * 1.2 * 0.75, "1.8"), (1.8**2, "3.24"), (4 * 1.5625 * 0.44, "2.75"), (sqrt(3.24 - 2.75), "0.7"), (2 * 1.5625, "3.125"), ((1.8 + 0.7) / 3.125, "0.8"), ((1.8 - 0.7) / 3.125, "0.352"), (asin(0.8), "53.13"), (asin(0.352), "20.61"), (cos(20.61), "0.936"), (0.75 * 0.352, "0.264"), (0.936 + 0.264, "1.2"), (0.6 + 0.75 * 0.8, "1.2"), (0.8 + 0.75 * 0.6, "1.25"), (294.3 / 1.25, "235.4"), (tan(36.87), "0.75"), (acos(0.96), "16.26"), (36.87 + 16.26, "53.13"), (36.87 - 16.26, "20.61"), (53.13 - 36.87, "16.26"), (180 - 53.13, "126.87"), (180 - 20.61, "159.39"), (cos(36.87), "0.8"), (sin(36.87), "0.6"), (1.2 / 1.25, "0.96"))) and _zeros(lambda x: bottom(x) - 1.2, 0, 90) == [20.6, 53.1] and close(bottom(126.87), 0, abs_=1e-3) and all(close(bottom(x), 1.25 * cos(x - 36.87), abs_=1e-4) for x in angles) and all((294.3 / bottom(x) < 245.25) == (20.61 < x < 53.13) for x in grid(0, 90) if away(x, 20.61, 53.13)) and max(bottom(x) for x in grid(0, 90, 0.01)) < 1.25 + 1e-9, says="(b) At 20.61° and at 53.13°. (c) Between those two angles. (d) At 36.87°, with 235.4 N.")
    a(11, _zeros(lambda x: cos(2 * x) - 0.5) == [30.0, 150.0, 210.0, 330.0] and _zeros(lambda x: 2 * sin(x) * cos(x) - cos(x)) == [30.0, 90.0, 150.0, 270.0] and _zeros(lambda x: cos(x) - sin(x) - 1) == [0.0, 270.0] and all((cos(x) > 0.5) == (x < 60 or x > 300) for x in grid(0, 360) if away(x, 60, 300)) and _all(((cos(300), "0.5"), (cos(90) - sin(90), "-1"), (cos(180) - sin(180), "-1"), (cos(270) - sin(270), "1"), (cos(180), "-1"), (300 - 60, "240"), (360 / 3, "120"))), says="(a) 30°, 150°, 210° and 330°. (b) 30°, 90°, 150° and 270°. (c) 0° and 270°.")

    def gap(x):
        return math.sin(x) - x / 10

    lo, hi = 2.8, 2.9
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if gap(mid) > 0 else (lo, mid)
    a(12, _crossings(gap, -12, 12, 24001) == 7 and _all(((pi, "3.14"), (2 * pi, "6.28"), (3 * pi, "9.42"), (4 * pi, "12.57"), (pi / 10, "0.31"), (2 * pi / 10, "0.63"), (2.5 * pi, "7.85"), (2.5 * pi / 10, "0.79"), (3 * pi / 10, "0.94"), (math.sin(2.8), "0.3350"), (math.sin(2.9), "0.2392"), (math.sin(2.85), "0.2875"), (math.sin(2.875), "0.2634"), (math.sin(2.86), "0.2779"), (lo, "2.85"), (math.sin(1), "0.8415"), (1 + 0.2056 * 0.8415, "1.1730"), (math.sin(1.1730), "0.9219"), (1 + 0.2056 * 0.9219, "1.1895"), (math.sin(1.1895), "0.9282"), (1 + 0.2056 * 0.9282, "1.1908"), (math.sin(1.1908), "0.9287"), (1 + 0.2056 * 0.9287, "1.1909"), (math.sin(1.1909), "0.9287"), (deg(1.1909), "68.23"), (deg(1), "57.30"), (0.2056 * 57.30, "11.78"), (0.2056 * 0.9287, "0.1909"), (1.1909 - 0.1909, "1.0000"))) and gap(2.8) > 0 > gap(2.9) and gap(2.85) > 0 > gap(2.86) and gap(2.875) < 0 and gap(7.0) < 0 < gap(7.1) and gap(8.4) > 0 > gap(8.5), says="(a) Seven. (b) 2.85. (c) E = 1.1909, or 68.23°.")

    def samples(f, count=17):
        return [sin(45 * f * n) for n in range(count)]

    def same(p, q):
        return all(close(x, y, abs_=1e-9) for x, y in zip(p, q, strict=True))

    one = samples(1)
    a(13, all(same(samples(1 + 8 * k), one) for k in range(5)) and all(close(samples(3 + 8 * k)[1], one[1], abs_=1e-9) and not same(samples(3 + 8 * k), one) for k in range(5)) and all(same(samples(7 + 8 * k), [-v for v in one]) for k in range(5)) and not same(samples(5), [-v for v in one]) and [f / 100 for f in range(400) if same(samples(f / 100), one)] == [1.0] and _all(((sin(270), "-1"), (sin(810), "1"), (sin(945), "-0.7071"), (sin(225), "-0.7071"), (-sin(135), "-0.7071"), (sin(1215), "0.7071"), (45 * 21, "945"), (45 * 27, "1215"), (180 - 45, "135"))), says="(d) $$f = 7 + 8k$$: 7 Hz, 15 Hz, 23 Hz and so on. (e) Only 1 Hz.")

    # the paper: Boyer, Brassard, Hoyer and Tapp 1996
    def rule(n, steps):
        k = ell = 1 / sqrt(n)
        out = []
        for _ in range(steps + 1):
            out.append((k, ell))
            k, ell = ((n - 2) * k + 2 * (n - 1) * ell) / n, ((n - 2) * ell - 2 * k) / n
        return out

    th = asin(0.25)
    shown = ("14.48", "43.43", "72.39", "101.34", "130.30", "159.25", "188.21")
    chance = ("0.0625", "0.473", "0.908", "0.961", "0.582", "0.125", "0.020")
    formula_ok = all(close(k, sin((2 * j + 1) * asin(1 / sqrt(n))), abs_=1e-9) and close(ell, cos((2 * j + 1) * asin(1 / sqrt(n))) / sqrt(n - 1), abs_=1e-9) for n in (4, 16, 64, 1024) for j, (k, ell) in enumerate(rule(n, 30)))
    lemma_ok = all(close(sum(sin((2 * j + 1) * asin(1 / sqrt(n))) ** 2 for j in range(m)) / m, 0.5 - sin(4 * m * asin(1 / sqrt(n))) / (4 * m * sin(2 * asin(1 / sqrt(n)))), abs_=1e-9) for n in (16, 64, 1000) for m in (1, 4, 9))
    big, four = asin(1 / 1024), asin(1 / 512)
    a("paper", formula_ok and lemma_ok and rounds_to(th, "14.4775") and all(rounds_to((2 * j + 1) * 14.4775, s) and rounds_to(sin((2 * j + 1) * th) ** 2, c) for j, (s, c) in enumerate(zip(shown, chance, strict=True))) and _all(((14 / 16 * 0.25 + 30 / 16 * 0.25, "0.6875"), (14 / 16 * 0.25 - 2 / 16 * 0.25, "0.1875"), (0.6875**2, "0.473"), (2 * th, "28.96"), (90 / (2 * th) - 0.5, "2.61"), (180 / (2 * th), "6.22"), (2.61 + 6.22, "8.8"), (2.61 + 2 * 6.22, "15.0"), (45 / 14.4775, "3.11"), (big, "0.055953"), (45 / 0.055953, "804.2"), (1609 * 0.055953, "90.03"), (3217 * 0.055953, "180.00"), (four, "0.111906"), (1609 * 0.111906, "180.057"), (sin(0.057) ** 2 * 1e8, "99"), ((0.0625 + 0.473 + 0.908 + 0.961) / 4, "0.601"), (-sin(16 * th), "0.7841"), (sin(2 * th), "0.4841"), (0.5 + 0.7841 / (16 * 0.4841), "0.601"), (2 * 804 + 1, "1609"), (2 * 1608 + 1, "3217"), (1 / 16, "0.0625"))) and sin(13 * th) ** 2 < 1 / 16 and math.floor(45 / th) == 3 and math.floor(45 / big) == 804 and sin(1609 * four) ** 2 < 1e-6 and sin(3217 * big) ** 2 < 1e-6 and close(2**20, 1024**2), says="less than one in a million")

    # the code section
    found = []
    for angle, word in ((107.46, "opens"), (-107.46, "closes")):
        for k in range(-1, 6):
            t = 1.5 + (angle + 360 * k) * 12.5 / 360
            if 0 <= t < 48:
                found.append((t, word))
    board = [f"day {int(t // 24) + 1}  {_clock(t)} {word}" for t, word in sorted(found)]
    a("code", board == ["day 1  05:14 opens", "day 1  10:16 closes", "day 1  17:44 opens", "day 1  22:46 closes", "day 2  06:14 opens", "day 2  11:16 closes", "day 2  18:44 opens", "day 2  23:46 closes"] and [f"{k * k:.4f}" for k, _ in rule(16, 6)] == ["0.0625", "0.4727", "0.9084", "0.9613", "0.5817", "0.1255", "0.0204"], says="day 2  23:46 closes")


# ----- 6.10 any triangle -----


def _solve(a, b, c):
    """The three angles of the triangle with the sides a, b, c, in degrees, each facing its side."""
    def angle(x, y, z):
        return math.degrees(math.acos((y * y + z * z - x * x) / (2 * y * z)))

    return angle(a, b, c), angle(b, c, a), angle(c, a, b)


def _ssa(a, b, angle_a):
    """Every (B, C, c) that fits the sides a, b and the angle A facing a."""
    ratio = b * math.sin(math.radians(angle_a)) / a
    if ratio > 1 + 1e-9:
        return []
    first = math.degrees(math.asin(min(ratio, 1.0)))
    found = []
    for angle_b in ([first] if 180 - 2 * first < 1e-4 else [first, 180 - first]):
        angle_c = 180 - angle_a - angle_b
        if angle_c > 1e-9:
            found.append((angle_b, angle_c, a * math.sin(math.radians(angle_c)) / math.sin(math.radians(angle_a))))
    return found


def _forward(bac, abc, cbl, bcl):
    """The angle at A between C and L (paper section of 6.10)."""
    acb, blc = 180 - bac - abc, 180 - cbl - bcl
    ac = math.sin(math.radians(abc)) / math.sin(math.radians(bac))
    cl = math.sin(math.radians(cbl)) / math.sin(math.radians(blc))
    acl = math.radians(acb + bcl)
    return math.degrees(math.atan2(cl * math.sin(acl), ac - cl * math.cos(acl)))


@page(S + "any-triangle/")
def _(a):
    rad, deg, sqrt = math.radians, math.degrees, math.sqrt

    def sin(x):
        return math.sin(rad(x))

    def cos(x):
        return math.cos(rad(x))

    def tan(x):
        return math.tan(rad(x))

    def asin(x):
        return deg(math.asin(x))

    def acos(x):
        return deg(math.acos(x))

    def third(p, q, angle):
        return sqrt(p * p + q * q - 2 * p * q * cos(angle))

    def fits(found, shown):
        return len(found) == len(shown) and all(rounds_to(v, s) for tri, row in zip(found, shown, strict=True) for v, s in zip(tri, row, strict=True))

    # the opening
    fa, fb = 12 * sin(67) / sin(61), 12 * sin(52) / sin(61)
    a("opening", _all(((90 - 38, "52"), (337 - 270, "67"), (180 - 52 - 67, "61"), (1 / tan(52), "0.7813"), (1 / tan(67), "0.4245"), (12 / (0.7813 + 0.4245), "9.952"), (9.952 / sin(52), "12.63"), (9.952 / sin(67), "10.81"), (sin(52), "0.7880"), (sin(67), "0.9205"), (sin(61), "0.8746"), (12 * 0.7880 / 0.8746, "10.81"), (12 * 0.9205 / 0.8746, "12.63"), (fa, "12.63"), (fb, "10.81"))) and all(close(v, 61, abs_=1e-9) for v in (_solve(12, fa, fb)[0],)) and close(fa * cos(52) + fb * cos(67), 12), says="12.63$$ km from tower A and")
    # Steps 2 and 3: the law of sines
    a("sines", _all(((12 / sin(61), "13.72"), (10.81 / sin(52), "13.72"), (12.63 / sin(67), "13.72"), (90 - 80, "10"), (360 - 270 + 75, "165"), (180 - 10 - 165, "5"), (sin(10), "0.17365"), (sin(5), "0.08716"), (sin(165), "0.25882"), (12 * 0.17365 / 0.08716, "23.91"), (12 * 0.25882 / 0.08716, "35.63"), (sin(15), "0.25882"))) and close(23.91 * sin(165), 35.63 * sin(10), abs_=0.01) and all(close(p / sin(x), q / sin(y), rel=1e-9) for p, q, r in ((3, 5, 7), (7, 8, 13), (4, 5, 6), (2.5, 6, 6.5)) for (x, y, _z) in (_solve(p, q, r),)), says="The longest side, 35.63 km, faces the largest angle, 165°")
    # Step 4: the law of cosines
    a("cosines", _all(((95 - 38, "57"), (12.63**2, "159.52"), (7.5**2, "56.25"), (2 * 12.63 * 7.5, "189.45"), (cos(57), "0.54464"), (189.45 * 0.54464, "103.18"), (159.52 + 56.25, "215.77"), (215.77 - 103.18, "112.59"), (sqrt(112.59), "10.61"), (sqrt(215.77), "14.69"), (third(5, 8, 0), "3"), (third(5, 8, 30), "4.44"), (third(5, 8, 60), "7"), (third(5, 8, 90), "9.43"), (third(5, 8, 120), "11.36"), (third(5, 8, 150), "12.58"), (third(5, 8, 180), "13"), (sqrt(25 + 64), "9.43"), (0.50**2 + 0.40**2, "0.41"), (2 * 0.50 * 0.40, "0.40"))) and all(close(0.41 + 0.40 * cos(beta), third(0.50, 0.40, 180 - beta) ** 2) for beta in (0, 35, 90, 150.31, 180)), says="So $$c = \\sqrt{112.59} = 10.61$$ km.")
    # Step 5: angles from three sides
    a("angles", _all(((10.61**2, "112.57"), (159.52 + 112.57 - 56.25, "215.84"), (2 * 12.63 * 10.61, "268.01"), (215.84 / 268.01, "0.8053"), (acos(0.8053), "36.36"), (180 - 57 - 36.36, "86.64"), ((9 + 25 - 49) / 30, "-0.5"), (acos(-0.5), "120"), (sin(120), "0.866"), (asin(0.866), "60"), ((4 + 9 - 36) / 12, "-1.92"))) and rounds_to(_solve(7.5, 12.63, 10.611)[0], "36.36") and rounds_to(_solve(7, 3, 5)[0], "120"), says="The two short sticks together measure 5 and cannot span the 6.")
    # Step 6: two sides and an angle that is not between them
    a("ambiguous", [len(_ssa(x, 10, 30)) for x in (4, 5, 6, 12)] == [0, 1, 2, 1] and fits(_ssa(6, 10, 30), (("56.44", "93.56", "11.98"), ("123.56", "26.44", "5.34"))) and fits(_ssa(12, 10, 30), (("24.62", "125.38", "19.57"),)) and fits(_ssa(5, 10, 30), (("90", "60", "8.66"),)) and _all(((10 * 0.5, "5"), (5 / 4, "1.25"), (5 / 6, "0.8333"), (asin(0.8333), "56.44"), (180 - 56.44, "123.56"), (180 - 30 - 56.44, "93.56"), (180 - 30 - 123.56, "26.44"), (6 * sin(93.56) / sin(30), "11.98"), (6 * sin(26.44) / sin(30), "5.34"), (5 / 12, "0.41667"), (asin(0.41667), "24.62"), (180 - 24.62, "155.38"), (180 - 30 - 24.62, "125.38"), (12 * sin(125.38) / 0.5, "19.57"), (20 * cos(30), "17.32"), ((20 * cos(30)) ** 2, "300"), (100 - 36, "64"), (4 * 64, "256"), (sqrt(300 - 256), "6.633"), ((17.32 + 6.633) / 2, "11.98"), ((17.32 - 6.633) / 2, "5.34"), (4 * (100 - 16), "336"), (100 - 144, "-44"), ((17.32 + sqrt(300 + 176)) / 2, "19.57"), ((17.32 - sqrt(300 + 176)) / 2, "-2.25"))), says="The quadratic counts the triangles for you.")
    # Step 7: the area
    a("area", _all(((0.5 * 12 * 12.63 * 0.7880, "59.7"), (0.5 * 12 * 9.952, "59.7"), (0.5 * 5 * 8 * sin(30), "10"), (0.5 * 5 * 8 * sin(150), "10"))) and all(close(0.5 * p * q * sin(z), 0.5 * q * r * sin(x)) and close(0.5 * p * q * sin(z), 0.5 * r * p * sin(y)) for p, q, r in ((3, 5, 7), (13, 14, 15), (4, 5, 6)) for (x, y, z) in (_solve(p, q, r),)), says="Fold the hinge shut or open it flat, and the area goes to zero.")
    # Step 9: thin triangles
    a("thin", _all(((12 * sin(52.5) / sin(60), "10.99"), (12 * sin(51.5) / sin(62), "10.64"), (12 * sin(10.5) / sin(4), "31.35"), (12 * sin(9.5) / sin(6), "18.95"), (sin(60), "0.866"), (sin(62), "0.883"), (sin(4), "0.0698"), (sin(5), "0.0872"), (sin(6), "0.1045"), (100 * (10.99 - 10.81) / 10.81, "2"), (100 * (0.883 - 0.866) / 2 / 0.866, "1"))) and close((0.1045 - 0.0698) / 2 / 0.0872, 0.2, abs_=0.005), says="anywhere between 19 km and 31 km")
    # the proof
    a("proof", all(close((q * cos(z) - p) ** 2 + (q * sin(z)) ** 2, p * p + q * q - 2 * p * q * cos(z)) and close(third(p, q, z) / sin(z), p / sin(_solve(p, q, third(p, q, z))[0])) for p, q, z in ((3, 5, 120), (4, 7, 35), (2, 9, 90), (6, 6, 150), (1, 8, 171))), says="Both laws are Pythagoras, applied to a triangle that was laid on a pair of axes.")
    # Example 1: the tunnel
    a("ex1", _all(((480**2, "230400"), (650**2, "422500"), (2 * 480 * 650, "624000"), (cos(73), "0.29237"), (624000 * 0.29237, "182439"), (652900 - 182439, "470461"), (sqrt(470461), "685.9"), (sin(73), "0.9563"), (480 * 0.9563 / 685.9, "0.6692"), (asin(0.6692), "42.01"), (180 - 73 - 42.01, "64.99"), (685.9 / 2, "343"), (tan(0.1), "0.001745"), (343 * 0.001745, "0.60"), (480**2 + 685.9**2 - 650**2, "278359"), (2 * 480 * 685.9, "658464"), (278359 / 658464, "0.42274"), (acos(0.42274), "64.99"), (1000 * tan(0.1), "1.75"))) and all(rounds_to(v, s) for v, s in zip(_solve(480, 650, third(480, 650, 73)), ("42.01", "64.99", "73.00"), strict=True)), says="(a) 685.9 m. (b) 64.99° at the first mouth and 42.01° at the second. (c) 0.60 m.")
    # Example 2: the lightning
    bolt = _ssa(2.74, 4.0, 35)
    a("ex2", len(bolt) == 2 and _all(((343 * 8.0, "2744"), (sin(35), "0.57358"), (4.0 * 0.57358, "2.29"), (4.0 * 0.57358 / 2.74, "0.83734"), (asin(0.83734), "56.86"), (180 - 56.86, "123.14"), (180 - 35 - 56.86, "88.14"), (180 - 35 - 123.14, "21.86"), (sin(88.14), "0.9995"), (sin(21.86), "0.3723"), (2.74 * 0.9995 / 0.57358, "4.77"), (2.74 * 0.3723 / 0.57358, "1.78"), (4770 / 343, "13.9"), (1780 / 343, "5.2"), (2 * 4.0 * cos(35), "6.553"), (4.0**2 - 2.74**2, "8.492"), (6.553**2, "42.94"), (4 * 8.492, "33.97"), (sqrt(42.94 - 33.97), "2.995"), ((6.553 + 2.995) / 2, "4.77"), ((6.553 - 2.995) / 2, "1.78"), (bolt[0][2], "4.77"), (bolt[1][2], "1.78"))), says="(a) 2.74 km. (b) Two. (c) 4.77 km and 1.78 km. (d) The near one, 1.78 km from your friend.")
    # Example 3: the robot arm, backwards
    elbow, shoulder, hand = _solve(0.25, 0.40, 0.50)
    up = 53.13 + 52.41
    wrong = 53.13 + 68.21
    a("ex3", _all(((sqrt(0.15**2 + 0.20**2), "0.25"), (deg(math.atan2(0.20, 0.15)), "53.13"), (0.50**2 + 0.40**2 - 0.25**2, "0.3475"), (0.3475 / 0.40, "0.86875"), (elbow, "29.69"), (0.50**2 + 0.25**2 - 0.40**2, "0.1525"), (0.1525 / 0.25, "0.61"), (shoulder, "52.41"), (hand, "97.90"), (180 - 29.69 - 52.41, "97.90"), (up, "105.54"), (53.13 - 52.41, "0.72"), (180 - 29.69, "150.31"), (105.54 - 150.31, "-44.77"), (0.50 * cos(105.54), "-0.134"), (0.40 * cos(-44.77), "0.284"), (0.50 * sin(105.54), "0.482"), (0.40 * sin(-44.77), "-0.282"), (-0.134 + 0.284, "0.150"), (0.482 - 0.282, "0.200"), (sqrt(1 - 0.86875**2), "0.49525"), (0.50 * 0.49525 / 0.25, "0.9905"), (asin(0.9905), "82.10"), (180 - 29.69 - 82.10, "68.21"), (180 - 82.10, "97.90"), (wrong, "121.34"), (sqrt((0.50 * cos(wrong) - 0.15) ** 2 + (0.50 * sin(wrong) - 0.20) ** 2), "0.47"), (0.40**2 + 0.25**2, "0.2225"), (0.40 / sin(68.21), "0.431"), (0.25 / 0.49525, "0.505"), ((0.41 - 0.95**2) / 0.40, "-1.23"), (sqrt(0.01), "0.10"), (sqrt(0.81), "0.90"))) and close((0.41 - 0.10**2) / 0.40, 1) and close((0.41 - 0.90**2) / 0.40, -1) and all(close(0.50 * cos(t) + 0.40 * cos(t + turn), 0.15, abs_=5e-4) and close(0.50 * sin(t) + 0.40 * sin(t + turn), 0.20, abs_=5e-4) for t, turn in ((105.54, -150.31), (0.72, 150.31))), says="(a) 29.69° at the elbow, 52.41° at the shoulder and 97.90° at the hand. (b) At 105.54° or at 0.72°.")

    # problems
    a(1, _all(((180 - 40 - 60, "80"), (sin(40), "0.6428"), (sin(80), "0.9848"), (sin(60), "0.8660"), (10 * 0.6428 / 0.9848, "6.53"), (10 * 0.8660 / 0.9848, "8.79"), (180 - 25 - 110, "45"), (sin(110), "0.9397"), (sin(25), "0.4226"), (sin(45), "0.7071"), (8 * 0.9397 / 0.4226, "17.79"), (8 * 0.7071 / 0.4226, "13.39"), (180 - 135 - 15, "30"), (sin(135), "0.7071"), (sin(15), "0.2588"), (20 * 0.5 / 0.7071, "14.14"), (20 * 0.2588 / 0.7071, "7.32"), (10 * sin(40) / sin(80), "6.53"), (10 * sin(60) / sin(80), "8.79"), (8 * sin(110) / sin(25), "17.79"), (8 * sin(45) / sin(25), "13.39"), (20 * sin(30) / sin(135), "14.14"), (20 * sin(15) / sin(135), "7.32"))), says="(a) C = 80°, a = 6.53, b = 8.79. (b) B = 45°, b = 13.39, c = 17.79. (c) A = 30°, a = 14.14, c = 7.32.")
    a(2, _all(((third(5, 8, 60), "7"), (third(3, 5, 120), "7"), (-56 / 112, "-0.5"), (184 / 208, "0.8846"), (acos(0.8846), "27.80"), (180 - 120 - 27.80, "32.20"), (acos(0.75), "41.41"), (acos(0.5625), "55.77"), (acos(0.125), "82.82"), (41.41 + 55.77 + 82.82, "180.00"), ((25 + 36 - 144) / 60, "-1.38"), (sqrt(34), "5.83"), ((25 + 36 - 16) / 60, "0.75"), ((16 + 36 - 25) / 48, "0.5625"), ((16 + 25 - 36) / 40, "0.125"))) and all(rounds_to(v, s) for v, s in zip(_solve(13, 7, 8), ("120", "27.80", "32.20"), strict=True)) and all(rounds_to(v, s) for v, s in zip(_solve(4, 5, 6), ("41.41", "55.77", "82.82"), strict=True)), says="(a) 7. (b) 7. (c) 120°, 27.80° and 32.20°. (d) 41.41°, 55.77° and 82.82°. (e) None: there is no such triangle.")
    a(3, [len(_ssa(x, 10, 40)) for x in (5, 8, 10, 15)] == [0, 2, 1, 1] and [len(_ssa(x, 10, 120)) for x in (8, 14)] == [0, 1] and fits(_ssa(8, 10, 40), (("53.46", "86.54", "12.42"), ("126.54", "13.46", "2.90"))) and fits(_ssa(10, 10, 40), (("40", "100", "15.32"),)) and fits(_ssa(15, 10, 40), (("25.37", "114.63", "21.21"),)) and fits(_ssa(14, 10, 120), (("38.21", "21.79", "6.00"),)) and _all(((10 * sin(40), "6.43"), (10 * 0.64279 / 5, "1.29"), (6.4279 / 8, "0.80349"), (asin(0.80349), "53.46"), (8 * sin(86.54) / 0.64279, "12.42"), (8 * sin(13.46) / 0.64279, "2.90"), (6.4279 / 15, "0.42853"), (asin(0.42853), "25.37"), (180 - 25.37, "154.63"), (15 * sin(114.63) / 0.64279, "21.21"), (10 * 0.86603 / 8, "1.08"), (10 * 0.86603 / 14, "0.61859"), (asin(0.61859), "38.21"), (14 * sin(21.79) / 0.86603, "6.00"), (2 * 10 * cos(40), "15.32"), (12.42 + 2.90, "15.32"), (12.42 * 2.90, "36.0"))), says="(a) None. (b) Two: B = 53.46°, C = 86.54°, c = 12.42, or B = 126.54°, C = 13.46°, c = 2.90. (c) One: B = 40°, C = 100°, c = 15.32.")
    a(4, _all(((0.5 * 7 * 10 * sin(30), "17.5"), (0.5 * 6 * 9 * sin(150), "13.5"), (140 / 364, "0.3846"), (0.5 * 13 * 14 * 12 / 13, "84"), (0.5 * 5 * 8, "20"), (80 * cos(30), "69.28"), (sqrt(89 - 69.28), "4.44"), (sqrt(89 + 69.28), "12.58"), (0.5 * 14 * 12, "84"))) and close(140 / 364, 5 / 13) and close(sqrt(1 - 25 / 169), 12 / 13) and close(0.5 * 13 * 14 * sin(_solve(15, 13, 14)[0]), 84), says="(a) 17.5. (b) 13.5. (c) 84. (d) 20, at 90°. The area is 10 at 30°, with the third side 4.44, and at 150°, with the third side 12.58.")
    a(5, close(9 * 9 + 12 * 12, 15 * 15) and rounds_to(_solve(15, 9, 12)[0], "90") and _all(((180 - 48 - 77, "55"), (9 * sin(50), "6.89"), (9 * sin(40), "5.79"))) and len(_ssa(7, 9, 50)) == 2 and len(_ssa(9, 7, 50)) == 1 and len(_ssa(5, 9, 40)) == 0 and 3 + 4 < 8, says="(e) Law of sines or the quadratic, two. (f) Law of sines, one. (g) None. (h) None.")
    a(6, _all(((180 - 35, "145"), (180 - 21 - 145, "14"), (sin(21), "0.35837"), (sin(14), "0.24192"), (500 * 0.35837 / 0.24192, "740.7"), (sin(35), "0.57358"), (740.7 * 0.57358, "425"), (1 / tan(21), "2.6051"), (1 / tan(35), "1.4281"), (2.6051 - 1.4281, "1.1770"), (500 / 1.1770, "425"), (34.9 - 21.1, "13.8"), (500 * sin(21.1) / sin(13.8), "754.6"), (sin(34.9), "0.57215"), (754.6 * 0.57215, "432"), (35.1 - 20.9, "14.2"), (500 * sin(20.9) / sin(14.2), "727.1"), (sin(35.1), "0.57501"), (727.1 * 0.57501, "418"), ((432 - 418) / 2, "7"))) and close(500 / (1 / tan(21) - 1 / tan(35)), 500 * sin(21) / sin(14) * sin(35)), says="(a) 21° at P, 145° at Q and 14° at the top. (b) 740.7 m, and the height is 425 m. (c) 425 m again. (d) 432 m and 418 m.")
    a(7, _all(((2 * 400 * 150, "120000"), (cos(10), "0.98481"), (120000 * 0.98481, "118177"), (182500 - 118177, "64323"), (sqrt(64323), "253.62"), (sin(10), "0.17365"), (150 * 0.17365 / 253.62, "0.10270"), (asin(0.10270), "5.89"), (180 - 10 - 5.89, "164.11"), (180 - 164.11, "15.89"), (150 + 253.62 - 400, "3.62"), (150**2 + 253.62**2, "86823"), (400 * 0.17365 / 253.62, "0.27387"), (asin(0.27387), "15.89"), (10 + 5.89, "15.89"), (100 * 3.62 / 400, "0.9"))) and rounds_to(_solve(400, 150, third(400, 150, 10))[0], "164.11"), says="(a) 253.6 km. (b) 15.89° to the right. (c) 3.6 km. (d) 164.11°.")
    px, py = 1.843, 2.616
    a(8, _all(((25 + 10.24 - 16.81, "18.43"), (18.43 / 32, "0.57594"), (acos(0.57594), "54.83"), (3.2 * 0.57594, "1.843"), (3.2**2 - 1.843**2, "6.843"), (sqrt(6.843), "2.616"), ((2.0 - px) ** 2, "0.0246"), ((4.0 - py) ** 2, "1.9155"), (sqrt(0.0246 + 1.9155), "1.39"), (sqrt(0.0246 + 6.616**2), "6.62"), (4.0 + py, "6.616"), (18.25 / 15, "1.22"), ((5.0 - px) ** 2, "9.967"), (py**2, "6.843"), (sqrt(9.967 + 6.843), "4.10"), (1.5 + 3.0, "4.5"))) and close(math.hypot(px, py), 3.2, abs_=1e-3) and close(math.hypot(5 - px, py), 4.1, abs_=1e-3), says="(a) 54.83°. (b) (1.843, 2.616) or (1.843, −2.616). (c) The upper one.")
    wind = _ssa(180, 40, 60)
    a(9, len(wind) == 1 and _all(((60 + 180, "240"), (240 - 180, "60"), (sin(60), "0.86603"), (40 * 0.86603 / 180, "0.19245"), (asin(0.19245), "11.10"), (180 - 60 - 11.10, "108.90"), (sin(108.90), "0.94609"), (180 * 0.94609 / 0.86603, "196.6"), (180 - 11.10, "168.90"), (200 / 180, "1.11"), (180 * cos(11.10), "176.63"), (40 * cos(60), "20"), (176.63 + 20, "196.63"), (40 * sin(60), "34.64"), (180 * sin(11.10), "34.65"), (wind[0][0], "11.10"), (wind[0][2], "196.6"))), says="(b) 11.10°. (c) 196.6 km. (d) One, because the known angle faces the longer known side.")

    def depth(angle):
        return 0.12 * sin(angle) / sin(180 - 2 * angle)

    a(10, _all(((180 - 2 * 86.57, "6.86"), (sin(86.57), "0.99821"), (sin(6.86), "0.11944"), (0.12 * 0.99821 / 0.11944, "1.003"), (180 - 2 * 89.66, "0.68"), (sin(89.66), "0.99998"), (sin(0.68), "0.011868"), (0.12 * 0.99998 / 0.011868, "10.11"), (depth(86.62), "1.018"), (depth(86.52), "0.988"), (depth(89.71), "11.85"), (depth(89.61), "8.81"), (180 - 2 * 86.62, "6.76"), (180 - 2 * 86.52, "6.96"), (180 - 2 * 89.71, "0.58"), (180 - 2 * 89.61, "0.78"), ((1.018 - 0.988) / 2 * 100, "1.5"), ((11.85 - 8.81) / 2, "1.5"))) and close(deg(math.atan(1.0 / 0.06)), 86.57, abs_=0.01) and close(deg(math.atan(10.0 / 0.06)), 89.66, abs_=0.01), says="(a) 1.003 m. (b) 10.11 m. (c) From 0.988 m to 1.018 m, and from 8.81 m to 11.85 m. (d) About a hundred.")
    two = _ssa(9, 10, 30)
    side = third(5, 8, 25)
    a(11, fits(two, (("33.75", "116.25", "16.14"), ("146.25", "3.75", "1.18"))) and _all(((10 * 0.5 / 9, "0.5556"), (asin(0.5556), "33.75"), (180 - 33.75, "146.25"), (180 - 30 - 146.25, "3.75"), (9 * sin(3.75) / 0.5, "1.18"), (9 * sin(116.25) / 0.5, "16.14"), (sqrt(129), "11.36"), (sqrt(89), "9.43"), (third(5, 8, 120), "11.36"), (10 * sin(50) / sin(60), "8.85"), (180 - 50 - 60, "70"), (sin(50), "0.76604"), (sin(70), "0.93969"), (10 * 0.76604 / 0.93969, "8.15"), (side, "4.0615"), (8 * sin(25) / 4.0615, "0.83244"), (asin(0.83244), "56.35"), (180 - 25 - 56.35, "98.65"), (5**2 + 4.0615**2, "41.5"), (180 - 56.35, "123.65"), (180 - 25 - 123.65, "31.35"), (5 * sin(25) / 4.0615, "0.52027"), (asin(0.52027), "31.35"))) and all(rounds_to(v, s) for v, s in zip(_solve(8, 5, side), ("123.65", "31.35", "25.00"), strict=True)), says="(a) A second triangle exists, with B = 146.25°, C = 3.75° and c = 1.18. (b) c = 11.36. (c) a = 8.15. (d) B = 123.65° and A = 31.35°.")

    def heron(p, q, r):
        half = (p + q + r) / 2
        return half * (half - p) * (half - q) * (half - r)

    a(12, _all(((sqrt(heron(13, 14, 15)), "84"), (21 * 8 * 7 * 6, "7056"), ((48 + 61 + 73) / 2, "91"), (91 * 43 * 30 * 18, "2113020"), (sqrt(2113020), "1453.6"), (heron(3, 4, 7), "0"), (48**2 + 61**2 - 73**2, "696"), (2 * 48 * 61, "5856"), (696 / 5856, "0.11885"), (sqrt(1 - 0.11885**2), "0.99291"), (0.5 * 48 * 61 * 0.99291, "1453.6"))) and heron(3, 4, 8) < 0 and close(7.5 - 8, -0.5) and all(close(sqrt(heron(p, q, r)), 0.5 * p * q * sin(_solve(r, p, q)[0])) and close(16 * heron(p, q, r), (p + q + r) * (p + q - r) * (p - q + r) * (-p + q + r)) for p, q, r in ((13, 14, 15), (3, 5, 7), (48, 61, 73), (4, 5, 6))), says="(a) 84. (b) 1453.6 m². (c) 0, a triangle squashed flat, and a negative number under the root, no triangle.")
    big = _solve(78, 40, 40)[0]
    a(13, _all(((40**2 + 40**2 - 78**2, "-2884"), (-2884 / 3200, "-0.90125"), (big, "154.32"), (sin(154.32), "0.4333"), (78.0 / (2 * 0.4333), "90.0"), (40 * 40 * 78 / (4 * 90.0), "346.7"), (sqrt(40**2 - 39**2), "8.888"), (0.5 * 78 * 8.888, "346.6"), (2 * 8.888, "17.776"), (1600 / 17.776, "90.0"), (39**2 + 79, "1600"))) and all(close(p / sin(x), 2 * p * q * r / sqrt((p + q + r) * (p + q - r) * (p - q + r) * (-p + q + r)), rel=1e-9) for p, q, r in ((13, 14, 15), (40, 40, 78), (5, 7, 8)) for (x, _y, _z) in (_solve(p, q, r),)), says="(c) 90.0 m. (d) $$\\tfrac{abc}{4R}$$, and 346.7 m² for the stakes.")

    # the paper: Niculescu and Nath 2003
    a("paper", _all(((50 + 70 + 60, "180"), (180 - 80 - 75, "25"), (sin(70), "0.93969"), (sin(50), "0.76604"), (0.93969 / 0.76604, "1.227"), (sin(80), "0.98481"), (sin(25), "0.42262"), (0.98481 / 0.42262, "2.330"), (60 + 75, "135"), (1.227**2, "1.5055"), (2.330**2, "5.4289"), (-2 * 1.227 * 2.330 * cos(135), "4.0431"), (1.5055 + 5.4289 + 4.0431, "10.9775"), (sqrt(10.9775), "3.313"), (sin(135), "0.70711"), (2.330 * 0.70711 / 3.313, "0.4973"), (asin(0.4973), "29.82"), (_forward(50, 70, 80, 75), "29.82"), (_forward(50, 70, 81, 74), "30.53"), (_forward(50, 70, 81, 74) - _forward(50, 70, 80, 75), "0.7"), (180 - 10 - 8, "162"), (_forward(50, 70, 10, 8), "27.15"), (_forward(50, 70, 11, 7), "29.98"), (_forward(50, 70, 11, 7) - _forward(50, 70, 10, 8), "2.8"), (deg(0.35), "20.05"), (100 / (2 * sin(40)), "77.8"), (2.83 / 0.71, "4"))), says="The same two errors now do 2.8° of damage, four times as much.")
    # the code section
    rows = [f"a = {x}: {len(_ssa(x, 10, 30))}" for x in (4, 5, 6, 12)]
    a("code", rows == ["a = 4: 0", "a = 5: 1", "a = 6: 2", "a = 12: 1"] and f"{_forward(50, 70, 80, 75):6.2f} {_forward(50, 70, 81, 74):6.2f}" == " 29.82  30.53" and f"{_forward(50, 70, 10, 8):6.2f} {_forward(50, 70, 11, 7):6.2f}" == " 27.15  29.98" and 10 * sin(30) / 5 < 1 and rounds_to(asin(10 * sin(30) / 5), "89.9999988"), says="flat          27.15  29.98  2.83")


# ----- 6.11 adding waves -----


def _one(a, b):
    """Amplitude and phase in degrees of a sin x + b cos x."""
    return math.hypot(a, b), math.degrees(math.atan2(b, a))


def _add(waves):
    """One wave for (amplitude, phase in degrees) pairs."""
    a = sum(size * math.cos(math.radians(phase)) for size, phase in waves)
    b = sum(size * math.sin(math.radians(phase)) for size, phase in waves)
    return _one(a, b)


@page(S + "adding-waves/")
def _(a):
    rad, deg, sqrt = math.radians, math.degrees, math.sqrt

    def sin(x):
        return math.sin(rad(x))

    def cos(x):
        return math.cos(rad(x))

    def asin(x):
        return deg(math.asin(x))

    def acos(x):
        return deg(math.acos(x))

    def atan(x):
        return deg(math.atan(x))

    def wave(a_, b_, size, phase):
        found = _one(a_, b_)
        return rounds_to(found[0], size) and rounds_to(found[1], phase)

    # the opening
    a("opening", _all(((360 * 100 * 0.0001, "3.6"), (2 * sin(1.8) * 100, "6"), (360 * 2000 * 0.0001, "72"), (2 * sin(36) * 100, "118"))),
      says="| the hum of an engine, 100 Hz | 6% of the noise |")

    # Step 1
    table = (("1", 0), ("1.414", 45), ("1", 90), ("0", 135), ("-1", 180), ("-1.414", 225), ("-1", 270), ("0", 315))
    a("pointwise", all(rounds_to(sin(x) + cos(x), shown) for shown, x in table) and _all(((sin(30) + cos(30), "1.366"), (sin(75), "0.9659"), (1.414 * 0.9659, "1.366"), (sqrt(2), "1.414"))),
      says="It fits. Two things about this sum deserve a question.")

    # Step 3
    a("recipe", wave(3, 4, "5", "53.13") and wave(-3, 4, "5", "126.87") and wave(-3, -4, "5", "-126.87") and wave(3, -4, "5", "-53.13") and _all(((5 * sin(53.13), "4"), (5 * sin(143.13), "3"), (atan(4 / -3), "-53.13"), (90 - 53.13, "36.87"))) and close(5 * sin(20 + 53.13), 5 * cos(20 - 36.87), abs_=1e-9),
      says="$$5\\,\\sin(x + 53.13°) = 5\\,\\cos(x - 36.87°)$$")

    # Step 4
    a("parts", _all(((10 * cos(30), "8.66"), (10 * sin(30), "5"))) and close(10 * sin(17 + 30), 8.66 * sin(17) + 5 * cos(17), abs_=0.01),
      says="$$10\\,\\sin(x + 30°) = 8.66\\,\\sin x + 5\\,\\cos x$$")

    # Step 5
    a("glance", _all(((1 / 1.4142, "0.7071"), (asin(0.7071), "45"), (180 - 45, "135"), (sqrt(0.75**2 + 1), "1.25"), (atan(1 / 0.75), "53.13"), (90 - 53.13, "36.87"), (90 - 53.13, "36.87"), (-53.13 + 180, "126.87"))) and close(cos(36.87) + 0.75 * sin(36.87), 1.25, abs_=1e-4),
      says="The wave $$1.25\\,\\sin(\\theta + 53.13°)$$ peaks where")

    # Step 6
    row = (("8", 0), ("7", 60), ("5.83", 90), ("4.36", 120), ("2", 180))
    equal = (("2", 0), ("1.732", 60), ("1.414", 90), ("1", 120), ("0.518", 150), ("0", 180))
    total = _add([(3, 0), (5, 60)])
    a("two", all(rounds_to(sqrt(34 + 30 * cos(d)), shown) for shown, d in row) and all(rounds_to(2 * cos(d / 2), shown) for shown, d in equal) and _all(((5 * cos(60), "2.5"), (5 * sin(60), "4.330"), (3 + 2.5, "5.5"), (5.5**2, "30.25"), (4.330**2, "18.75"), (sqrt(30.25 + 18.75), "7"), (atan(4.330 / 5.5), "38.21"), (total[0], "7"), (total[1], "38.21"), (9 + 25 + 30 * 0.5, "49"))),
      says="$$3\\,\\sin x + 5\\,\\sin(x + 60°) = 7\\,\\sin(x + 38.21°)$$")

    # Step 7
    rows = ((100, "3.6", "0.063"), (200, "7.2", "0.126"), (500, "18", "0.313"), (1000, "36", "0.618"), (1667, "60", "1.000"), (2000, "72", "1.176"), (5000, "180", "2.000"))
    a("cancel", all(rounds_to(360 * f * 0.0001, angle) and rounds_to(2 * sin(float(angle) / 2), left) for f, angle, left in rows) and _all(((asin(0.05), "2.866"), (2 * 2.866, "5.73"), (360 / 5.73, "63"), (1.8 * cos(3.6), "1.79645"), (sqrt(1.81 - 1.79645), "0.116"), (_add([(1, 0), (0.9, 180 - 3.6)])[0], "0.116"), (_add([(1, 0), (1, 180 - 72)])[0], "1.176"))),
      says="Together they leave 0.116.")

    # Step 8
    t = 0.0123
    a("beats", 444 - 440 == 4 and (444 + 440) / 2 == 442 and (444 - 440) / 2 == 2 and close(math.sin(2 * math.pi * 444 * t) + math.sin(2 * math.pi * 440 * t), 2 * math.cos(2 * math.pi * 2 * t) * math.sin(2 * math.pi * 442 * t), abs_=1e-9),
      says="So there are two swells in each cycle of the slow factor, and 4 swells in a second.")

    # Step 9
    u, v = 70.0, 22.0
    m, d = (u + v) / 2, (u - v) / 2
    a("products", close(sin(u) + sin(v), 2 * sin(m) * cos(d), abs_=1e-12) and close(sin(u) - sin(v), 2 * cos(m) * sin(d), abs_=1e-12) and close(cos(u) + cos(v), 2 * cos(m) * cos(d), abs_=1e-12) and close(cos(u) - cos(v), -2 * sin(m) * sin(d), abs_=1e-12) and close(sin(5 * 17) - sin(17), 2 * cos(3 * 17) * sin(2 * 17), abs_=1e-12) and _all(((2 * 0.866 * 0.866, "1.5"), (sin(60), "0.866"), (cos(30), "0.866"))),
      says="$$1 + 0.5 = 2 \\cdot \\sin 60° \\cdot \\cos 30° = 2 \\cdot 0.866 \\cdot 0.866 = 1.5$$")

    # the proof
    p, q, al, be = 2.3, 1.7, 25.0, 140.0
    a("proof", close((p * cos(al) + q * cos(be)) ** 2 + (p * sin(al) + q * sin(be)) ** 2, p * p + q * q + 2 * p * q * cos(be - al), abs_=1e-12),
      says="&= A^2 + B^2 + 2AB\\,\\cos(\\beta - \\alpha)")

    # Example 1
    a("ex1", wave(120, 50, "130", "22.62") and 120**2 + 50**2 == 16900 and _all(((90 - 22.62, "67.38"), (67.38 / 360 * 20, "3.74"), (30 - 22.62, "7.38"), (150 - 22.62, "127.38"), (7.38 / 360 * 20, "0.41"), (127.38 / 360 * 20, "7.08"), (sin(67.38), "0.9231"), (cos(67.38), "0.3846"), (120 * 0.9231, "110.77"), (50 * 0.3846, "19.23"), (110.77 + 19.23, "130.00"), (22.62 + 360, "382.62"))) and close(120 * sin(7.38) + 50 * cos(7.38), 65, abs_=0.01) and close(120 * sin(127.38) + 50 * cos(127.38), 65, abs_=0.01),
      says="(c) After 3.74 ms. (d) At 0.41 ms and at 7.08 ms.")

    # Example 2
    a("ex2", _all(((12 * 12.42, "149.04"), (149.04 / 0.42, "354.9"), (354.9 / 24, "14.79"), (360 * 3 / 14.79, "73.02"), (cos(73.02), "0.2920"), (1.5**2 + 0.5**2, "2.5"), (2.5 + 1.5 * 0.2920, "2.938"), (sqrt(2.938), "1.71"), ((2.25 - 2.5) / 1.5, "-0.16667"), (acos(-0.16667), "99.59"), (99.59 / 360 * 14.79, "4.09"), (12 * 12.4206 / 0.4206 / 24, "14.77"), (sqrt(2.25 + 0.25), "1.58"))) and close(1 / 12 - 1 / 12.42, 0.42 / 149.04, abs_=1e-12),
      says="**Answer:** (a) 2.0 m and 1.0 m. (b) 14.79 days. (c) 1.71 m. (d) 4.09 days.")

    # Example 3
    a("ex3", wave(-30, 40, "50", "126.87") and _all(((atan(40 / 30), "53.13"), (180 - 53.13, "126.87"), (126.87 + 180, "306.87"), (360 - 306.87, "53.13"), (sin(5), "0.08716"), (100 * 0.08716, "8.72"), (8.72 / 50 * 100, "17"), (asin(0.025), "1.433"), (2 * 1.433, "2.87"), (50 * sin(126.87), "40"), (50 * sin(216.87), "-30"), (atan(40 / -30), "-53.13"), (50 * sin(-53.13), "-40"), (_add([(50, 126.87), (50, 306.87 + 10)])[0], "8.72"))),
      says="(c) 8.72 N is left, and the place must be right to within 2.87°.")

    a(1, wave(4, 3, "5", "36.87") and wave(3, 4, "5", "53.13") and wave(1.732, -1, "2", "-30") and wave(-5, -12, "13", "-112.62") and wave(-8, 6, "10", "143.13") and _all(((atan(1 / 1.732), "30"), (atan(12 / 5), "67.38"), (180 - 67.38, "112.62"), (atan(6 / 8), "36.87"), (180 - 36.87, "143.13"), (10 * cos(60), "5"), (10 * sin(60), "8.66"), (6 * cos(-150), "-5.20"), (6 * sin(-150), "-3"), (5 * sin(36.87), "3.00"), (sin(-112.62), "-0.9231"), (13 * -0.9231, "-12.00"), (10 * sin(143.13), "6"))),
      says="(c) $$13\\,\\sin(x - 112.62°)$$. (d) $$10\\,\\sin(x + 143.13°)$$.")

    a(2, wave(8, 15, "17", "61.93") and _all(((90 - 61.93, "28.07"), (28.07 + 180, "208.07"), (sqrt(13), "3.606"), (1 - 3.606, "-2.606"), (1 + 3.606, "4.606"), (sqrt(49 + 576), "25"), (sqrt(5), "2.236"), (sin(28.07), "0.4705"), (cos(28.07), "0.8824"), (8 * 0.4705, "3.764"), (15 * 0.8824, "13.236"), (3.764 + 13.236, "17.00"))),
      says="(a) 17, at x = 28.07°. The smallest value, −17, is at x = 208.07°. (b) Between −2.606 and 4.606. (c) No. (d) For c from −2.236 to 2.236.")

    a(3, _all(((1.2 / 1.4142, "0.8485"), (asin(0.8485), "58.05"), (180 - 58.05, "121.95"), (58.05 - 45, "13.05"), (121.95 - 45, "76.95"), (atan(12 / 5), "67.38"), (150 - 67.38, "82.62"), (390 - 67.38, "322.62"), (360 + 67.38, "427.38"), (sin(322.62), "-0.6071"), (cos(322.62), "0.7946"), (5 * -0.6071, "-3.04"), (12 * 0.7946, "9.54"), (-3.04 + 9.54, "6.50"), (sin(13.05), "0.2258"), (cos(13.05), "0.9742"), (0.2258 + 0.9742, "1.2000"))) and all(close(sin(x) + cos(x), 1.2, abs_=1e-3) for x in (13.05, 76.95)) and all(close(1.732 * sin(x) - cos(x), 1, abs_=1e-3) for x in (60, 180)) and all(close(5 * sin(x) + 12 * cos(x), 6.5, abs_=1e-2) for x in (82.62, 322.62)),
      says="(a) 13.05° and 76.95°. (b) 60° and 180°. (c) 82.62° and 322.62°. (d) No solution.")

    total = _add([(4, 0), (3, 120)])
    a(4, 9 + 16 - 24 == 1 and _all(((sqrt(9 + 16 + 24 * 0.5), "6.08"), (2 * 5 * cos(60), "5"), (-21 / 24, "-0.875"), (acos(-0.875), "151.04"), (4 + 3 * cos(120), "2.5"), (3 * sin(120), "2.598"), (2.5**2, "6.25"), (2.598**2, "6.75"), (sqrt(13), "3.61"), (atan(2.598 / 2.5), "46.10"), (total[0], "3.61"), (total[1], "46.10"), (16 + 9 + 24 * -0.5, "13"))),
      says="(a) 5. (b) 6.08. (c) 1. (d) 5. (e) 151.04°. (f) $$3.61\\,\\sin(x + 46.10°)$$.")

    zeros = [x for x in range(181) if abs(sin(3 * x) + sin(x)) < 1e-9]
    a(5, zeros == [0, 90, 180] and (256 + 260) / 2 == 258 and 260 - 256 == 4 and _all(((2 * 0.7071 * 0.8660, "1.2247"), (sin(75) + sin(15), "1.2247"), (-2 * 0.7071 * 0.5, "-0.7071"), (cos(75) - cos(15), "-0.7071"), (sin(75), "0.9659"), (sin(15), "0.2588"), (0.9659 + 0.2588, "1.2247"), (0.2588 - 0.9659, "-0.7071"), (1 / 4, "0.25"))),
      says="(c) 258 Hz, 4 beats a second, 0.25 s apart. (d) 437 Hz or 443 Hz, and it was 437 Hz. (e) 0°, 90° and 180°.")

    three = _add([(325, 0), (325, -120), (325, -240)])
    between = _add([(325, 0), (325, -120 + 180)])
    a(6, three[0] < 1e-9 and _all(((325 * -0.5, "-162.5"), (325 * 0.86603, "281.46"), (325 + 162.5, "487.5"), (487.5**2 + 281.46**2, "316876"), (sqrt(316876), "562.9"), (atan(281.46 / 487.5), "30.00"), (between[0], "562.9"), (between[1], "30.00"), (562.9 / 1.4142, "398.0"), (562.9 / 325, "1.732"), (2 * 2 * cos(60), "2"), (_add([(2, 0), (2, -120)])[0], "2"), (2 * sin(60), "1.732"))),
      says="(b) $$562.9\\,\\sin(x + 30°)$$ volts. (c) $$\\tfrac{562.9}{1.4142} = 398.0$$ V, rounded to 400 V.")

    a(7, _all(((180 * sin(30), "90"), (180 * sin(60), "155.88"), (155.88 / 2, "77.94"), (2 * cos(77.94), "0.418"), (2 * cos(45), "1.414"), (2 * cos(90), "0"), (asin(0.5), "30"), (180 * 0.5 - 90, "0"), (180 * -0.5 - 90, "-180"), (3.00e8 / 2.4e9, "0.125"), (0.125 / 2 * 100, "6.25"), (1e12 / 2.4e9, "417"), (1e12 / 2.4e9 / 4, "104"))),
      says="(a) 2, 1.414, 0.418 and 0. (b) Strongest at θ = 30°, zero at θ = −30°. (c) 6.25 cm, and 104 picoseconds.")

    a(8, _all(((2.0 / 4.0, "0.5"), (asin(0.5), "30"), (180 - 30, "150"), (cos(30), "0.866"), (cos(150), "-0.866"), (30 / 360, "0.0833"), (30 / 360 * 1000, "83.3"))) and close(sin(37 + 30), sin(37) * cos(30) + sin(30) * cos(37), abs_=1e-12) and close(sin(90 + 30), cos(30), abs_=1e-12),
      says="(c) 30° or 150°. (d) 30°. (e) 83.3 microseconds.")

    def comb(f):
        return sqrt(1.64 + 1.6 * cos(360 * f * 0.001))

    a(9, _all(((comb(250), "1.28"), (comb(500), "0.2"), (comb(1000), "1.8"), (comb(1500), "0.2"), (comb(750), "1.28"), (1 + 0.64, "1.64"), (360 * 250 * 0.001, "90"), (360 * 1500 * 0.001, "540"), (1.8 / 0.2, "9"), (math.log10(9), "0.9542"), (20 * 0.9542, "19.1"), (0.5 * 343 / 0.02, "8575"), (0.343 / 343 * 1000, "1.0"))) and all(rounds_to(comb(f), "0.2") for f in (500, 1500, 2500, 3500)) and all(rounds_to(comb(f), "1.8") for f in (1000, 2000, 3000, 4000)),
      says="(c) 19.1 dB. (d) 8575 Hz.")

    sizes = {}
    for x in (-3, -1, 1, 3):
        for y in (-3, -1, 1, 3):
            sizes[x * x + y * y] = sizes.get(x * x + y * y, 0) + 1
    a(10, sizes == {2: 4, 10: 8, 18: 4} and wave(1, 1, "1.414", "45") and wave(3, 1, "3.162", "18.43") and wave(3, 3, "4.243", "45") and wave(-1, 3, "3.162", "108.43") and wave(-3, 3, "4.243", "135") and _all(((cos(20), "0.9397"), (sin(20), "0.3420"), (3 * 0.9397 - 0.3420, "2.477"), (3 * 0.3420 + 0.9397, "1.966"), (sqrt(10), "3.1623"), (2 / 3.1623, "0.63245"), (asin(0.63245), "39.23"), (39.23 - 18.43, "20.80"), (cos(20.80), "0.9348"), (sin(20.80), "0.3551"), (3 * 0.9348 - 0.3551, "2.449"), (2 / 4.243, "0.4714"), (asin(0.4714), "28.13"), (180 - 28.13, "151.87"), (151.87 - 135, "16.87"), (cos(16.87), "0.9570"), (sin(16.87), "0.2902"), (3 * 0.9570, "2.871"), (3 * 0.2902, "0.871"), (2.871 - 0.871, "2.000"), (180 - atan(3), "108.43"), (atan(1 / 3), "18.43"))),
      says="(d) 20.80°. (e) 16.87°, so the corner bursts are lost first.")

    a(11, wave(2, -2, "2.83", "-45") and wave(1, 1.732, "2", "60") and 306 - 300 == 6 and _all(((2.83 * sin(135), "2.00"), (2.83 * sin(45), "2.00"), (2 * 4 * cos(45), "5.66"), (1.732 * 0.866, "1.5"), (-0.5 + 1.5, "1.0"), (150 - 60, "90"), (390 - 60, "330"))) and all(close(sin(x) + 1.732 * cos(x), 1, abs_=1e-3) for x in (90, 330)),
      says="(a) $$2.83\\,\\sin(x - 45°)$$. (b) The amplitude is 5.66. (c) 6 beats a second. (d) x = 90° and x = 330°.")

    def chain(count, step):
        return _add([(1, k * step) for k in range(count)])[0]

    a(12, chain(4, 90) < 1e-9 and chain(6, 60) < 1e-9 and chain(8, 45) < 1e-9 and chain(3, 120) < 1e-9 and close(chain(8, 10), sin(40) / sin(5), abs_=1e-9) and close(chain(8, 67.5), 1 / sin(33.75), abs_=1e-9) and close(chain(2, 50), 2 * cos(25), abs_=1e-9) and _all(((sin(40), "0.64279"), (sin(5), "0.087156"), (0.64279 / 0.087156, "7.38"), (sin(33.75), "0.5556"), (-1 / 0.5556, "-1.80"), (360 / 8, "45"), (360 / 64, "5.6"))),
      says="(c) 7.38, 0 and 1.80. (d) 45° for N = 8 and 5.6° for N = 64.")

    c, p = 77.0, 13.0
    a(13, close((1 + 0.5 * cos(p)) * sin(c), sin(c) + 0.25 * sin(c + p) + 0.25 * sin(c - p), abs_=1e-12) and close(0.25 * (sin(c + p) + sin(c - p)), 0.5 * cos(p) * sin(c), abs_=1e-12) and 1005 - 995 == 10 and 1 + 0.5 == 1.5 and 2 * 0.25 == 0.5,
      says="(b) 1000 kHz with the amplitude 1, and 995 kHz and 1005 kHz with 0.25 each.")

    # the paper
    eps = 360 * 8.0e-18 / 1.064e-6
    a("paper", close(1.0e-21 * 4000, 4.0e-18, rel=1e-9) and f"{eps:.1e}" == "2.7e-09" and f"{300 * 2.7e-9:.1e}" == "8.1e-07" and f"{2 * sin(4.05e-7):.1e}" == "1.4e-08" and 400 < 1.7e-15 / 4.0e-18 < 450 and _all(((2.2 * cos(10), "2.1666"), (1 + 1.21, "2.21"), (sqrt(2.21 - 2.1666), "0.208"), (2 * sin(5), "0.174"), (1000 / 35 / 2, "14.3"), (1000 / 250 / 2, "2.0"), (_add([(1, 0), (1.1, 170)])[0], "0.208"))),
      says="$$2 \\cdot \\sin(4.05 \\cdot 10^{-7}\\,°) = 1.4 \\cdot 10^{-8}$$")

    # the program
    def leftover(frequency, delay):
        return _add([(1, 0), (1, 180 - 360 * frequency * delay)])[0]

    a("code", [f"{leftover(f, 0.0001):.3f}" for f in (100, 200, 500, 1000, 2000, 5000)] == ["0.063", "0.126", "0.313", "0.618", "1.176", "2.000"] and [f"{chain(n, s):.3f}" for n, s in ((3, 120), (8, 0), (8, 10), (8, 45), (8, 67.5), (64, 5.625))] == ["0.000", "8.000", "7.375", "0.000", "1.800", "0.000"],
      says=" 8 waves,  10.000 apart: 7.375")


# ----- 6.12 vectors in the plane -----


def _felt_power(angle, rider=8.0, wind=6.0, k=0.2):
    """Watts against the air for a wind that comes from `angle` degrees off the nose."""
    t = math.radians(angle)
    felt = (-wind * math.sin(t), -wind * math.cos(t) - rider)
    return -k * math.hypot(*felt) * felt[1] * rider


def _break_even(rider, wind):
    """The wind direction at which the wind costs as much as still air, by halving."""
    still = _felt_power(0, rider, 0.0)
    low, high = 90.0, 180.0
    for _ in range(50):
        middle = (low + high) / 2
        if _felt_power(middle, rider, wind) > still:
            low = middle
        else:
            high = middle
    return (low + high) / 2


@page(S + "vectors-in-the-plane/")
def _(a):
    rad, deg, sqrt, hypot = math.radians, math.degrees, math.sqrt, math.hypot

    def sin(x):
        return math.sin(rad(x))

    def cos(x):
        return math.cos(rad(x))

    def atan(x):
        return deg(math.atan(x))

    def acos(x):
        return deg(math.acos(x))

    def atan2(y, x):
        return deg(math.atan2(y, x))

    def dot(p, q):
        return sum(pi * qi for pi, qi in zip(p, q, strict=True))

    def cosine(p, q):
        return dot(p, q) / sqrt(dot(p, p) * dot(q, q))

    # the opening
    a("opening", _all(((hypot(6, 8), "10"), (atan(6 / 8), "36.87"), (6 * sin(45), "4.243"), (4.243 - 8, "-3.757"), (hypot(4.243, 3.757), "5.67"))),
      says="The rider feels a wind of 10 m/s. It comes from ahead and from the left, 36.87° off the nose of the bike.")

    # Step 2
    a("components", _all(((10 * cos(30), "8.660"), (10 * sin(30), "5.000"), (6 * cos(135), "-4.243"), (6 * sin(135), "4.243"), (hypot(5, 12), "13"), (atan2(12, -5), "112.62"), (hypot(8, 6), "10"), (atan2(-6, 8), "-36.87"), (hypot(3, 3), "4.243"), (atan2(-3, -3), "-135"), (20 * sin(240), "-17.321"), (20 * cos(240), "-10.000"))),
      says="| (−5, 12) | 13 | 112.62° |")

    # Step 3
    a("add", _all(((hypot(4, 1), "4.123"), (hypot(1, 3), "3.162"), (4.123 + 3.162, "7.285"), (hypot(5, 4), "6.403"), (hypot(400, 300), "500"))),
      says="The sum (5, 4) has the length 6.403.")

    # Step 4
    a("felt", _all(((hypot(0, 14), "14.00"), (hypot(6, 8), "10.00"), (atan(6 / 8), "36.9"), (hypot(4.243, 3.757), "5.67"), (atan(4.243 / 3.757), "48.5"), (6 - 8, "-2"))),
      says="| the south-west | (4.243, 4.243) | (4.243, −3.757) | 5.67 m/s | 48.5° left of the nose |")

    # Step 5
    a("unit", _all(((hypot(300, 400), "500"), (15 * 300 / 500, "9"), (15 * 400 / 500, "12"), (500 / 15, "33.3"), (hypot(0.6, 0.8), "1"))),
      says="The flight takes $$\\tfrac{500}{15} = 33.3$$ s.")

    # Step 6
    a("dot", _all(((4.243 * 0.6 + 4.243 * 0.8, "5.940"), (6 * cos(8.13), "5.940"), (53.13 - 45, "8.13"), (dot((7, 1), (3, 4)), "25"), (sqrt(50), "7.0711"), (25 / (7.0711 * 5), "0.7071"), (acos(0.7071), "45"), (atan(1 / 7), "8.13"), (atan(4 / 3), "53.13"), (dot((3, 4), (4, -3)), "0"), (dot((3, 4), (-5, 0)), "-15"), (acos(-0.6), "126.87"))),
      says="With the numbers: $$4.243 \\cdot 0.6 + 4.243 \\cdot 0.8 = 5.940$$ m/s.")

    # Step 7
    a("angle", _all(((dot((2, 5), (6, 1)), "17"), (29 * 37, "1073"), (sqrt(1073), "32.7567"), (17 / 32.7567, "0.51898"), (acos(0.51898), "58.74"), (dot((1, 0), (2, 3)), "2"), (dot((1, 0), (2, -7)), "2"))),
      says="So $$\\cos\\theta = \\tfrac{17}{32.7567} = 0.51898$$ and θ = 58.74°.")

    # Step 8
    a("hill", _all(((1200 * 9.81, "11772"), (sqrt(10144), "100.717"), (100 / 100.717, "0.99288"), (12 / 100.717, "0.11915"), (-11772 * 0.11915, "-1402.6"), (-11772 * 0.99288, "-11688.2"), (hypot(1402.6, 11688.2), "11772"), (1402.6 / 9.81, "143"), (dot((40, 30), (20, 0)), "800"), (hypot(40, 30), "50"), (atan(30 / 40), "36.87"))),
      says="\\vec{W}\\cdot\\hat{u} &= -11772 \\cdot 0.11915 = -1402.6 \\text{ N}")

    # Step 9
    a("more", _all(((dot((1, 2, 2), (2, -1, 2)), "4"), (sqrt(dot((1, 2, 2), (1, 2, 2))), "3"), (sqrt(dot((2, -1, 2), (2, -1, 2))), "3"), (acos(4 / 9), "63.61"))),
      says="the angle between them is 63.61°")

    # Example 1
    east, north = 6.000 + 5.142 - 3.420, 10.392 - 6.128 - 9.397
    a("ex1", _all(((12 * sin(30), "6.000"), (12 * cos(30), "10.392"), (8 * sin(140), "5.142"), (8 * cos(140), "-6.128"), (10 * sin(200), "-3.420"), (10 * cos(200), "-9.397"), (east, "7.722"), (north, "-5.133"), (7.722**2, "59.629"), (5.133**2, "26.348"), (sqrt(59.629 + 26.348), "9.27"), (7.722 / 5.133, "1.5044"), (atan(1.5044), "56.39"), (360 - 56.39, "303.6"), (4 * sin(170), "0.695"), (4 * cos(170), "-3.939"), (7.722 + 0.695, "8.417"), (-5.133 - 3.939, "-9.072"), (8.417**2, "70.846"), (9.072**2, "82.301"), (sqrt(70.846 + 82.301), "12.38"), (8.417 / 9.072, "0.92780"), (atan(0.92780), "42.86"), (360 - 42.86, "317.1"), (12 + 8 + 10, "30"))),
      says="The way home is (−8.417, 9.072). Its length is $$\\sqrt{70.846 + 82.301} = 12.38$$ km.")

    # Example 2
    a("ex2", _all(((cos(10), "0.98481"), (sin(10), "0.17365"), (cos(25), "0.90631"), (sin(25), "0.42262"), (0.98481 / 0.90631, "1.0866"), (0.42262 * 1.0866, "0.45922"), (0.17365 + 0.45922, "0.63287"), (150 / 0.63287, "237.0"), (1.0866 * 237.0, "257.5"), (237.0 * 0.17365, "41.2"), (257.5 * 0.42262, "108.8"), (41.2 + 108.8, "150.0"), (237.0 * 0.98481, "233.4"), (257.5 * 0.90631, "233.4"), (150 / sin(35), "261.5"), (261.5 * sin(65), "237.0"), (261.5 * sin(80), "257.5"), (75 / sin(45), "106"), (75 / sin(25), "177"), (75 / sin(10), "432"), (75 / sin(5), "861"), (75 / sin(2), "2149"))),
      says="So $$T_1 = \\tfrac{150}{0.63287} = 237.0$$ N, and $$T_2 = 1.0866 \\cdot 237.0 = 257.5$$ N.")

    # Example 3
    t, n, v = (0.8, 0.6), (-0.6, 0.8), (2, -6)
    after = (-2.0 * t[0] + 6.0 * n[0], -2.0 * t[1] + 6.0 * n[1])
    soft = (-2.0 * t[0] + 4.8 * n[0], -2.0 * t[1] + 4.8 * n[1])
    bad = (v[0] - 2 * dot(v, (-3, 4)) * -3, v[1] - 2 * dot(v, (-3, 4)) * 4)
    a("ex3", _all(((dot(v, t), "-2.0"), (dot(v, n), "-6.0"), (after[0], "-5.2"), (after[1], "3.6"), (sqrt(40), "6.325"), (5.2**2 + 3.6**2, "40"), (soft[0], "-4.48"), (soft[1], "2.64"), (hypot(2.0, 4.8), "5.2"), (dot(after, t), "-2.0"), (dot(after, n), "6.0"), (dot((2, 6), t), "5.2"), (bad[0], "-178"), (bad[1], "234"), (hypot(*bad), "294"))),
      says="**Answer:** (a) (−5.2, 3.6) m/s. (b) The speed is 6.325 m/s before and after. (c) (−4.48, 2.64) m/s, with the speed 5.2 m/s.")

    # the problems
    a(1, _all(((8 * cos(60), "4.000"), (8 * sin(60), "6.928"), (5 * cos(200), "-4.698"), (5 * sin(200), "-1.710"), (30 * sin(310), "-22.981"), (30 * cos(310), "19.284"), (hypot(8, 15), "17"), (15 / 8, "1.875"), (atan(1.875), "61.93"), (180 - 61.93, "118.07"), (atan2(15, -8), "118.07"), (hypot(7, 24), "25"), (24 / 7, "3.4286"), (atan(3.4286), "73.74"), (-180 + 73.74, "-106.26"), (atan2(-24, -7), "-106.26"), (hypot(9, 40), "41"), (atan(0.225), "12.68"), (360 - 12.68, "347.32"), (17 * cos(118.07), "-8.00"), (17 * sin(118.07), "15.00"), (41 * sin(347.32), "-9.00"), (41 * cos(347.32), "40.00"))),
      says="**Answer:** (a) (4.000, 6.928). (b) (−4.698, −1.710). (c) −22.981 km east, 19.284 km north. (d) 17 and 118.07°. (e) 25 and −106.26°. (f) 41 km at the azimuth 347.32°.")

    a(2, _all(((2 * 3 - 3 * -5, "21"), (2 * -4 - 3 * 12, "-44"), (hypot(3, 4), "5"), (hypot(5, 12), "13"), (hypot(2, 8), "8.246"), (50 / 13, "3.846"), (-120 / 13, "-9.231"), (3.846**2, "14.79"), (9.231**2, "85.21"), (sqrt(14.79 + 85.21), "10.00"), (3 - 5 + 2, "0"), (-4 + 12 - 8, "0"))),
      says="**Answer:** (a) (−2, 8), (8, −16), (21, −44). (b) 5, 13 and 8.246. (c) (0.6, −0.8). (d) (3.846, −9.231). (e) (2, −8).")

    a(3, _all(((dot((2, 5), (4, -1)), "3"), (dot((6, -2), (1, 3)), "0"), (dot((-3, 4), (5, 12)), "33"), (33 / 65, "0.50769"), (acos(0.50769), "59.49"), (dot((1, 2), (-3, 1)), "-1"), (sqrt(50), "7.0711"), (-1 / 7.0711, "-0.14142"), (acos(-0.14142), "98.13"), (dot((6, 3), (2, -4)), "0"), (sqrt(29), "5.3852"), (2 / 5.3852, "0.3714"), (5 / 5.3852, "0.9285"), (atan2(4, -3), "126.87"), (atan2(12, 5), "67.38"), (126.87 - 67.38, "59.49"))),
      says="**Answer:** (a) 3, below 90°. (b) 0, a right angle. (c) 59.49°. (d) 98.13°. (e) k = 6. (f) (0.3714, 0.9285) and (−0.3714, −0.9285).")

    a(4, _all(((10 * 0.8 - 5 * 0.6, "5"), (dot((4, 3), (6, -8)), "0"), (sqrt(2), "1.4142"), (1 / 1.4142, "0.7071"), (11 * 0.7071, "7.778"), (7.778 * 0.7071, "5.5"), (dot((5.5, 5.5), (-3.5, 3.5)), "0"), (dot((30, 40), (12, -5)), "160"), (hypot(12, 5), "13"), (160 / 13, "12.31"), (hypot(30, 40), "50"), (5**2 + 10**2, "125"), (dot((10, -5), (10, -5)), "125"))),
      says="**Answer:** (a) (4, 3) along and (6, −8) across. (b) (5.5, 5.5) along and (−3.5, 3.5) across. (c) −4, against the direction. (d) 160 J, and 12.31 N.")

    loose, tight = (3, 4, 9), (3, 4, 5)
    a(5, _all(((hypot(5, 12), "13"), ((225 - 169) / 120, "0.46667"), (acos(0.46667), "62.18"), ((100 - 169) / 120, "-0.575"), (acos(-0.575), "125.10"), (sqrt(169 + 120 * cos(62.18)), "15.0"), (sqrt(169 + 120 * cos(125.10)), "10.0"))) and loose[0] + loose[1] < loose[2] and tight[0] ** 2 + tight[1] ** 2 == tight[2] ** 2,
      says="**Answer:** (a) 17 N and 7 N. (b) 13 N. (c) 62.18°. (d) 125.10°. (e) No for 3, 4, 9. Yes for 3, 4, 5.")

    a(6, _all(((25 * sin(100), "24.620"), (25 * cos(100), "-4.341"), (sin(240), "-0.86603"), (cos(240), "-0.5"), (24.620 * -0.86603, "-21.322"), (25 * cos(100) * -0.5, "2.171"), (-21.322 + 2.171, "-19.15"), (24.620 * -0.5, "-12.310"), (-4.341 * 0.86603, "-3.759"), (-12.310 - 3.759, "-16.07"), (-21.322 - 2.171, "-23.49"), (12.310 - 3.759, "8.55"), (25 * cos(40), "19.15"), (25 * sin(40), "16.07"), (25 * cos(20), "23.49"), (25 * sin(20), "8.55"), (30 * sin(150), "15.000"), (30 * cos(150), "-25.981"), (15 * 0.86603, "12.990"), (30 * cos(150) * -0.5, "12.990"), (-12.990 - 12.990, "-25.98"), (25.981 * 0.86603, "22.500"), (7.5 - 22.5, "-15.00"), (19.15**2, "366.72"), (16.07**2, "258.24"), (366.72 + 258.24, "624.96"), (19.15 * 2, "38"))),
      says="A headwind of 23.49 knots and a crosswind of 8.55 knots from the left. Runway 30 is fine.")

    a(7, _all(((sqrt(100.25), "10.0125"), (10 / 10.0125, "0.99875"), (0.5 / 10.0125, "0.049938"), (2 * 0.049938, "0.099876"), (400 / 0.099876, "4005"), (4005 / 9.81, "408"), (sqrt(102.25), "10.1119"), (1.5 / 10.1119, "0.14834"), (400 / (2 * 0.14834), "1348"), (1348 / 400, "3.4"), (70 * 9.81, "686.7"), (sqrt(226), "15.0333"), (1 / 15.0333, "0.066519"), (686.7 / (2 * 0.066519), "5162"), (5162 / 686.7, "7.5"), (sqrt(225.09), "15.0030"), (0.3 / 15.0030, "0.019996"), (686.7 / (2 * 0.019996), "17171"), (17171 / 686.7, "25"), (17171 / 9810, "1.75"), (atan(0.05), "2.8624"), (400 / (2 * sin(2.8624)), "4005"))),
      says="**Answer:** (a) T = 4005 N. (b) Ten times the push. (c) 1348 N. (d) 5162 N, which is 7.5 times the weight, and 17171 N, which is 25 times the weight.")

    def drift(heading):
        return 60 * (1.25 - sin(heading)) / cos(heading)

    a(8, _all(((hypot(0.75, 1.0), "1.25"), (0.75 * 60, "45"), (deg(math.asin(0.75)), "48.59"), (sqrt(1 - 0.5625), "0.66144"), (60 / 0.66144, "90.71"), (drift(0), "75.0"), (drift(30), "52.0"), (drift(45), "46.1"), (drift(53.13), "45.0"), (drift(60), "46.1"), (sin(53.13), "0.8"), (cos(53.13), "0.6"), (1.25 - 0.8, "0.45"), (dot((-0.8, 0.6), (0.45, 0.6)), "0"), (0.75 - sin(48.59), "0.00"))) and min(drift(x / 10) for x in range(890)) > 44.99,
      says="**Answer:** (a) (0.75, 1.0) m/s, 1.25 m/s, 60 s, 45 m downstream. (b) No. (c) 48.59° upstream of straight across, 90.71 s. (d) Drifts of 75.0, 52.0, 46.1, 45.0 and 46.1 m. The best heading is 53.13°.")

    guard, look, left = (2, 1), (0.6, 0.8), (-0.8, 0.6)
    people = {"A": (6, 9), "B": (10, 2), "C": (5, -3), "D": (9, 9), "E": (-2, 4), "F": (-1, -3)}
    arrows = {k: (p[0] - guard[0], p[1] - guard[1]) for k, p in people.items()}
    seen = sorted(k for k, r in arrows.items() if hypot(*r) <= 10 and dot(r, look) >= 0.5 * hypot(*r))
    squared = sorted(k for k, r in arrows.items() if dot(r, look) ** 2 >= 0.25 * dot(r, r) and dot(r, r) <= 100)
    lefts = sorted(k for k, r in arrows.items() if dot(r, left) > 1e-9)
    a(9, seen == ["A", "B"] and squared == ["A", "B", "F"] and lefts == ["A", "E"] and _all(((hypot(4, 8), "8.944"), (hypot(8, 1), "8.062"), (hypot(7, 8), "10.630"), (dot(arrows["A"], look), "8.8"), (dot(arrows["B"], look), "5.6"), (dot(arrows["C"], look), "-1.4"), (dot(arrows["D"], look), "10.6"), (dot(arrows["F"], look), "-5"), (8.944 / 2, "4.472"), (8.062 / 2, "4.031"), (10.630 / 2, "5.315"), (dot(arrows["A"], left), "1.6"), (dot(arrows["B"], left), "-5.8"), (dot(arrows["C"], left), "-4.8"), (dot(arrows["D"], left), "-0.8"), (dot(arrows["E"], left), "5.0"), (acos(8.8 / 8.944), "10.3"), (acos(5.6 / 8.062), "46.0"), (acos(-1.4 / 5), "106.3"))) and abs(dot(arrows["E"], look)) < 1e-9 and abs(dot(arrows["F"], left)) < 1e-9,
      says="**Answer:** (b) A and B are seen. C, E and F are outside the angle, and D is too far away. (c) F. Test the sign of $$\\vec{r}\\cdot\\hat{u}$$ before squaring. (d) A and E.")

    a(10, _all(((hypot(12, 5), "13"), (12 / 13, "0.92308"), (5 / 13, "0.38462"), (6 / 13, "0.4615"), (-82 / 13, "-6.308"), (6.308 / 13, "0.4852"), (0.4852 * 60, "29.1"), (-6 + 12 * 0.4852, "-0.178"), (-2 + 5 * 0.4852, "0.426"), (12 * 12 + 5 * 5, "169"), (2 * (-6 * 12 - 2 * 5), "-164"), (6 * 6 + 2 * 2, "40"), (164 / (2 * 169), "0.4852"), (164**2 / (4 * 169), "39.787"), (40 - 39.787, "0.213"), (sqrt(0.213), "0.4615"), (dot((8, -6), (0.8, 0.6)), "2.8"), (dot((8, -6), (-0.6, 0.8)), "-9.6"), (9.6 / 10, "0.96"), (0.96 * 60, "57.6"), (8 + 4 * 0.96, "11.84"), (-6 + 8 * 0.96, "1.68"), (2.24**2, "5.0176"), (1.68**2, "2.8224"), (sqrt(7.84), "2.8"))),
      says="**Answer:** (a) 13 km/h, (0.92308, 0.38462) and (−0.38462, 0.92308). (b) 0.4615 km, too close. (c) After 0.4852 h, at 12:29, at (−0.178, 0.426). (e) 2.8 km, after 0.96 h.")

    a(11, _all(((hypot(30, 40), "50"), (atan(40 / 30), "53.13"), (hypot(4, 1), "4.1231"), (hypot(2, 4), "4.4721"), (dot((4, 1), (-2, 4)), "-4"), (-4 / (4.1231 * 4.4721), "-0.21693"), (acos(-0.21693), "102.53"), (dot((-4, -1), (-2, 4)), "4"), (acos(0.21693), "77.47"), (atan(2 / -6), "-18.43"), (atan2(2, -6), "161.57"), (2 * 0.6 + 9 * 0.8, "8.4"), (sqrt(85), "9.22"), (10 / 14, "0.714"), (13 / (4.1231 * 5.3852), "0.58549"), (acos(0.58549), "54.16"), (dot((-2, -5), (2, -4)), "16"), (16 / (5.3852 * 4.4721), "0.66436"), (acos(0.66436), "48.37"), (54.16 + 77.47 + 48.37, "180.00"), (2 * 5 + 0, "10"), (2 * 4 + 2, "10"))),
      says="**Answer:** (a) 50 kN. (b) 77.47°. (c) 161.57°. (d) Every (x, y) with 2x + y = 10. (e) 8.4 N. (f) (0.6, 0.8).")

    a(12, _all(((4 * 5 - 1 * 2, "18"), (4.1231 * 5.3852, "22.204"), (13 / 22.204, "0.5855"), (acos(0.5855), "54.16"), (22.204 / 2, "11.102"), (sin(54.16), "0.81066"), (11.102 * 0.81066, "9.00"), (40 * 32 - 5 * 48, "1040"), (48 * 38 - 32 * 10, "1504"), ((1040 + 1504) / 2, "1272"), (40 * 10 - 5 * 20, "300"), (40 * 2 - 5 * 30, "-70"), (48 * 38, "1824"), (1272 / 1824, "0.70"), (17 * 29 - 13 * 13, "324"))),
      says="**Answer:** (c) 9. (d) Positive when $$\\vec{b}$$ lies to the left of $$\\vec{a}$$. (e) 1272 square metres. Well 1 is on the side of the plot and well 2 is outside.")

    a(13, _all(((dot((8, 4), (2, -4)), "0"), (dot((2, -4), (-8, -4)), "0"), (dot((9, -3), (-1, -3)), "0"), (dot((5, 4), (5, 4)) + dot((3, -2), (3, -2)), "54"), (2 * 17 + 2 * 10, "54"), ((1 + 5 + 3) / 3, "3"), ((1 + 2 + 6) / 3, "3"), (1 + 2 / 3 * (4 - 1), "3"), (hypot(3, 4), "5"), (hypot(-4, 3), "5"))),
      says="(c) The sum is 54 on both sides. (d) The medians meet at")

    # the paper
    words = {"man": (3.0, 1.0), "woman": (1.2, 3.0), "king": (4.2, 3.6), "queen": (2.2, 5.8), "boy": (2.2, 0.6), "girl": (0.4, 2.2), "prince": (3.2, 3.4), "princess": (1.4, 5.0), "apple": (-1.5, 0.5)}
    x = (4.2 - 3.0 + 1.2, 3.6 - 1.0 + 3.0)
    table = (("woman", "19.68", "3.2311", "0.9997"), ("queen", "37.76", "6.2032", "0.9991"), ("princess", "31.36", "5.1923", "0.9913"), ("girl", "13.28", "2.2361", "0.9748"), ("prince", "26.72", "4.6690", "0.9393"), ("king", "30.24", "5.5317", "0.8973"), ("man", "12.80", "3.1623", "0.6644"), ("boy", "8.64", "2.2804", "0.6219"), ("apple", "-0.80", "1.5811", "-0.0830"))
    rows = all(rounds_to(dot(x, words[w]), d) and rounds_to(hypot(*words[w]), length) and rounds_to(float(d) / (6.0926 * float(length)), c) for w, d, length, c in table)
    order = [w for w, *_ in table] == sorted(words, key=lambda w: -cosine(x, words[w]))
    one = (0.4 + 1.2, 2.2 + 2.6)
    two = (0.4 + 1.1, 2.2 + 2.7)
    a("paper", rows and order and _all(((x[0], "2.4"), (x[1], "5.6"), (hypot(*x), "6.0926"), (6.0926 * 6.2032, "37.794"), (37.76 / 37.794, "0.9991"), (acos(cosine(x, words["queen"])), "2.43"), (acos(cosine(x, words["princess"])), "7.56"), (hypot(0.2, 0.2), "0.283"), (hypot(1.2, 2.6), "2.864"), (hypot(1.2, 2.6), "2.8636"), (hypot(1.0, 2.8), "2.9732"), ((1.20 + 7.28) / (2.8636 * 2.9732), "0.9960"), (8869 + 10675, "19544"), (0.533 * 19544 / 100, "104"), ((1 - 0.533) * 19544 / 100, "91"), (hypot(*one), "5.0596"), ((3.52 + 27.84) / (5.0596 * 6.2032), "0.9992"), ((2.24 + 24.00) / (5.0596 * 5.1923), "0.9988"), ((1.2 + 1.0) / 2, "1.1"), ((2.6 + 2.8) / 2, "2.7"), (hypot(*two), "5.1245"), ((2.10 + 24.50) / (5.1245 * 5.1923), "0.9997"), ((3.30 + 28.42) / (5.1245 * 6.2032), "0.9979"), (3.2311 / 6.0926, "0.53"))),
      says="For queen: $$\\tfrac{37.76}{6.0926 \\cdot 6.2032} = \\tfrac{37.76}{37.794} = 0.9991$$.")

    # the code
    a("code", _all(((_felt_power(0, 8.0, 0.0), "102.4"), (_felt_power(0), "313.6"), (_felt_power(30), "285.7"), (_felt_power(60), "214.1"), (_felt_power(90), "128.0"), (_felt_power(120), "57.7"), (_felt_power(150), "18.4"), (_felt_power(180), "6.4"), (0.2 * 10 * 8, "16"), (0.2 * 8 * 8, "12.8"), (128.0 / 102.4, "1.25"), (_break_even(8.0, 2.0), "93.5"), (_break_even(8.0, 6.0), "99.7"), (_break_even(8.0, 10.0), "103.4"), (99.7 / 1.8, "55"), (93.5 / 1.8, "52"), (103.4 / 1.8, "57"))),
      says="wind from  90: felt 10.00 m/s from 36.9, 128.0 W")


@page(S + "polar-coordinates-and-parametric-curves/")
def _(a):
    rad, deg, sqrt, hypot, pi = math.radians, math.degrees, math.sqrt, math.hypot, math.pi

    def sin(x):
        return math.sin(rad(x))

    def cos(x):
        return math.cos(rad(x))

    def tan(x):
        return math.tan(rad(x))

    def atan(x):
        return deg(math.atan(x))

    def acos(x):
        return deg(math.acos(x))

    def atan2(y, x):
        return deg(math.atan2(y, x))

    def db(x):
        return 20 * math.log10(abs(x))

    def kick(v, angle):
        vx, vy = v * cos(angle), v * sin(angle)
        tw, tg = 9.15 / vx, 20 / vx
        return vy * tw - 4.905 * tw**2, vy * tg - 4.905 * tg**2

    def scores(v, angle):
        wall, goal = kick(v, angle)
        return wall > 2.30 and 0 < goal < 2.44

    # the opening
    a("opening", _all(((2 / cos(20), "2.13"), (2 / cos(40), "2.61"), (2 / cos(60), "4.00"), (2.13 * sin(20), "0.73"), (2.61 * sin(40), "1.68"), (4.00 * 0.86603, "3.46"), (2.13 * cos(20), "2.00"), (2.61 * cos(40), "2.00"))),
      says="| to the left | 0.00 m | 0.73 m | 1.68 m | 3.46 m |")

    # Step 1
    a("address", _all(((hypot(1.5, 2.0), "2.5"), (2.0 / 1.5, "1.3333"), (atan(1.3333), "53.13"), (180 - 53.13, "126.87"), (atan2(2.0, -1.5), "126.87"), (hypot(3, 4), "5"), (atan2(4, 3), "53.13"))),
      says="The robot turns to 126.87° and drives 2.5 m.")

    # Step 3
    a("turn", _all(((sqrt(25 + 25 - 50 * cos(60)), "5"), (2 * 0.017453, "0.035"), (8 * 0.017453, "0.140"), (2 * (tan(1) - tan(0)), "0.035"), (2 * (tan(31) - tan(30)), "0.047"), (2 * (tan(61) - tan(60)), "0.144"), (2 * (tan(81) - tan(80)), "1.285"))),
      says="| gap on the wall to the next reading | 0.035 m | 0.047 m | 0.144 m | 1.285 m |")

    # Step 4
    a("curves", _all(((4 * cos(30), "3.464"), (4 * cos(60), "2"), (4 * cos(120), "-2"), (4 * cos(150), "-3.464"), (4 * cos(180), "-4"))) and close((4 * cos(50) * cos(50) - 2) ** 2 + (4 * cos(50) * sin(50)) ** 2, 4),
      says="| r | 4 | 3.464 | 2 | 0 | −2 | −3.464 | −4 |")

    # Step 5
    a("line", _all(((2 / cos(-30), "2.309"), (2 / cos(0), "2.000"), (2 / cos(30), "2.309"), (2 / cos(60), "4.000"), (2 / cos(70), "5.848"), (1 * 0.86603 + 1 * 0.5, "1.366"), (2 - 1.366, "0.634"), (2 / 0.5, "4"), (0.86603 / 0.5, "1.732"), (hypot(3, 4), "5"), (10 / 5, "2"), (atan2(0.8, 0.6), "53.13"))),
      says="| r | 2.309 | 2.000 | 2.309 | 4.000 | 5.848 |")

    # Step 6
    a("clock", _all((((2 - 0.5) / 0.24, "6.25"), (0.2 + 0.18 * 6.25, "1.325"), (hypot(0.24, 0.18), "0.30"), (0.18 / 0.24, "0.75"), (0.2 - 0.75 * 0.5, "-0.175"))),
      says="$$y = 0.2 + 0.18 \\cdot 6.25 = 1.325$$")

    # Step 7
    a("ellipse", _all(((4 * cos(45), "2.828"), (2 * sin(45), "1.414"), (1.414 / 2.828, "0.5"), (atan(0.5), "26.57"))),
      says="$$\\arctan\\frac{1.414}{2.828} = \\arctan 0.5 = 26.57°$$")

    # Step 8
    a("ball", _all((((9 + sqrt(81 + 4 * 4.905 * 1.5)) / 9.81, "1.9886"), ((9 - sqrt(81 + 4 * 4.905 * 1.5)) / 9.81, "-0.1538"), (12 * 1.9886, "23.86"), (9 / 9.81, "0.9174"), (1.5 + 9 * 0.9174 - 4.905 * 0.9174**2, "5.63"), (12 * 0.9174, "11.01"), (9 / 12, "0.75"), (4.905 / 144, "0.034063"), (1.5 + 9 * 1.0 - 4.905, "5.60"))),
      says="The two solutions are 1.9886 s and −0.1538 s.")

    # Step 9
    a("timetables", _all(((0.5 + 0.24 * 5, "1.7"), (0.2 + 0.18 * 5, "1.1"), (2.9 - 0.2 * 6, "1.7"), (0.5 + 0.1 * 6, "1.1"), (0.44**2 + 0.08**2, "0.2"), (2 * 2.4 * 0.44 + 2 * 0.3 * 0.08, "2.16"), (2.4**2 + 0.3**2, "5.85"), (2.16 / 0.4, "5.4"), (0.2 * 5.4**2 - 2.16 * 5.4 + 5.85, "0.018"), (sqrt(0.018), "0.134"))),
      says="So the centres come as close as $$\\sqrt{0.018} = 0.134$$ m.")

    # Example 1
    a("ex1", _all(((0.5 + 0.5 * cos(45), "0.854"), (0.5 + 0.5 * cos(135), "0.146"), (db(0.854), "-1.4"), (db(0.5), "-6.0"), (db(0.146), "-16.7"), (0.37 + 0.63 * cos(45), "0.815"), (0.37 + 0.63 * cos(135), "-0.0755"), (0.37 - 0.63, "-0.26"), (db(0.815), "-1.8"), (db(0.37), "-8.6"), (db(0.0755), "-22.4"), (db(0.26), "-11.7"), (-0.37 / 0.63, "-0.5873"), (acos(-0.5873), "125.97"))),
      says="| in decibels | 0 | −1.4 | −6.0 | −16.7 | silent |")

    # Example 2
    a("ex2", _all(((17 * cos(27), "15.147"), (17 * sin(27), "7.7178"), (9.15 / 15.147, "0.60408"), (7.7178 * 0.60408 - 4.905 * 0.60408**2, "2.872"), (20 / 15.147, "1.3204"), (7.7178 * 1.3204 - 4.905 * 1.3204**2, "1.639"), (7.7178 / 9.81, "0.78673"), (15.147 * 0.78673, "11.92"), (7.7178 * 0.78673 - 4.905 * 0.78673**2, "3.036"), (tan(27), "0.50953"), (4.905 / 15.147**2, "0.021379")))
      and scores(17, 23.6) and not scores(17, 23.5) and scores(17, 29.8) and not scores(17, 29.9)
      and scores(20, 20.8) and not scores(20, 20.7) and scores(20, 22.2) and not scores(20, 22.3)
      and not any(scores(25, k / 10) for k in range(1, 600)),
      says="$$y = 7.7178 \\cdot 1.3204 - 4.905 \\cdot 1.3204^2 = 10.1906 - 8.5517 = 1.639$$")

    # Example 3
    cu = 3 * cos(20) + sin(20)
    lo, hi = cu - sqrt(cu * cu - 9.75), cu + sqrt(cu * cu - 9.75)
    seen = [k for k in range(360) if (3 * cos(k) + sin(k)) > 0 and (3 * cos(k) + sin(k)) ** 2 >= 9.75]
    a("ex3", _all(((3 * 0.93969 + 1 * 0.34202, "3.1611"), (2 * cu, "6.3222"), (6.3222**2 - 39, "0.9702"), (sqrt(0.9702), "0.9850"), ((6.3222 - 0.9850) / 2, "2.669"), ((6.3222 + 0.9850) / 2, "3.654"), (lo, "2.669"), (hi, "3.654"), (3 * sqrt(3) + 1, "6.19615"), (6.19615**2 - 39, "-0.6077"), ((3 * sqrt(3) + 1) ** 2 - 39, "-0.6077"), (sqrt(9.75), "3.1225"), (sqrt(10), "3.1623"), (atan(1 / 3), "18.4"), (3.1225 / 3.1623, "0.9874"), (acos(0.9874), "9.1"), (atan(1 / 3) - acos(sqrt(0.975)), "9.3"), (atan(1 / 3) + acos(sqrt(0.975)), "27.5"), (hypot(2.508 - 3, 0.913 - 1), "0.4996")))
      and seen == list(range(10, 28)) and len(seen) == 18,
      says="**Answer:** 2.669 m in the direction 20°. Nothing in the direction 30°. The pillar is seen from 9.3° to 27.5°, in 18 readings.")

    # Your turn
    a(1, _all(((6 * cos(60), "3.000"), (6 * sin(60), "5.196"), (4 * cos(225), "-2.828"), (3 * cos(220), "-2.298"), (3 * sin(220), "-1.928"), (hypot(-7, 24), "25"), (atan2(24, -7), "106.26"), (hypot(5, -5), "7.071"), (atan2(-5, 5), "-45"), (hypot(-2, -7), "7.280"), (atan2(-7, -2), "-105.95"))),
      says="(e) (25, 106.26°). (f) (7.071, −45°). (g) (7.280, −105.95°). (h) (3, −90°).")
    a(2, _all(((16 + 49 - 2 * 4 * 7 * cos(60), "37"), (sqrt(37), "6.083"), (4 * cos(25), "3.625"), (4 * sin(25), "1.690"), (7 * cos(85), "0.610"), (7 * sin(85), "6.973"), (3.625 - 0.610, "3.015"), (1.690 - 6.973, "-5.283"), (hypot(3.015, 5.283), "6.083"))),
      says="(c) 30° to the left, and 90° to the right. (d) 6.083 m.")
    a(3, _all(((hypot(5, 12), "13"), (39 / 13, "3"), (atan2(12, 5), "67.38"), (atan2(0, -1), "180"))) and close(8 * cos(40) * cos(40), 4 + 4 * cos(80)),
      says="(g) d = 3 and α = 67.38°, with $$r = \\tfrac{3}{\\cos(\\theta - 67.38°)}$$.")
    a(4, _all(((sqrt(4 + 9), "3.606"), (4 + 2 / 3, "4.667"), (2 + 3 * cos(120), "0.5"), (-1 + 3 * 0.86603, "1.598"), ((0.5 - 2) ** 2 + (1.598 + 1) ** 2, "9.00"), (5 * cos(30), "4.330"), (2 * sin(30), "1.000"), (atan(1.000 / 4.330), "13.00"), (-2 + 12 / 3, "2"), (5 - 6 / 3, "3"), (-2 + 12 * 5 / 6, "8"))),
      says="(d) (4.330, 1.000), in the direction 13.00°.")
    a(5, _all(((hypot(5, 12), "13"), (atan(12 / 5), "67.38"), (sqrt(144 + 23.544), "12.9439"), ((12 + 12.9439) / 9.81, "2.5427"), (5 * 2.5427, "12.71"), (12 / 9.81, "1.2232"), (1.2 + 12 * 1.2232 - 4.905 * 1.2232**2, "8.539"), (12 / 5, "2.4"), (4.905 / 25, "0.1962"), (1.2 + 9.6 - 0.1962 * 16, "7.661"), (7.661 - 7.5, "0.16"))),
      says="(d) $$y = 1.2 + 2.4x - 0.1962x^2$$. Over the branch, by 0.16 m.")
    east = 2 * sin(350) + 4 * sin(5) + 6 * sin(15) + 12 * sin(30)
    north = 2 * cos(350) + 4 * cos(5) + 6 * cos(15) + 12 * cos(30)
    a(6, _all((((350 + 5 + 15 + 30) / 4, "100"), (atan2(sin(350) + sin(5) + sin(15) + sin(30), cos(350) + cos(5) + cos(15) + cos(30)), "10.00"), (east / 4, "1.889"), (north / 4, "5.536"), (hypot(1.889, 5.536), "5.849"), (1.889 / 5.536, "0.3412"), (atan(0.3412), "18.84"), ((2 + 4 + 6 + 12) / 4, "6.0"), (5.849 / 6.0, "0.975"))),
      says="(d) 5.85 m/s from 18.84°, against a mean speed of 6.0 m/s.")
    a(7, _all(((sqrt(1600 + 1849 - 2 * 40 * 43 * cos(6)), "5.28"), (hypot(43 * sin(36) - 40 * sin(30), 43 * cos(36) - 40 * cos(30)), "5.28"), (40 * rad(1.5), "1.05"), (200 * rad(1.5), "5.24"), (40 * rad(0.1), "0.070"), (200 * rad(0.1), "0.349"))),
      says="(c) 1.05 NM and 5.24 NM. (d) 0.070 NM and 0.349 NM across, against 0.05 NM along.")
    turns = (58 - 25) / 0.0016
    a(8, _all(((turns, "20625"), (2 * pi * 41.5 * turns / 1e6, "5.38"), (5378 / 1.3, "4137"), (4137 / 60, "69"), (4 * 0.0008 * 372423, "1191.754"), (sqrt(625 + 1191.754), "42.6234"), ((-25 + 42.6234) / 0.0016, "11015"), (25 + 0.0016 * 11015, "42.62"), (100 * 17.62 / 33, "53"), (100 * 30 / 69, "43"))),
      says="(c) Just under 69 minutes. (d) 42.62 mm.")
    a(9, _all(((249.261 - 206.650, "42.611"), (249.261 + 206.650, "455.911"), (42.611 / 455.911, "0.09346"), (206.650 * (1 + 0.09346), "225.96"), (1 + 0.09346 * cos(60), "1.04673"), (225.96 / 1.04673, "215.87"), (249.261 / 206.650, "1.2062"), (1.2062**2, "1.455"), (1 - 0.09346**2, "0.991265"), (225.96 / 0.991265, "227.95"), (0.09346 * 227.95, "21.30"), (sqrt(0.991265), "0.99562"), (227.95 * 0.99562, "226.95"))),
      says="(d) An ellipse with a = 227.95, b = 226.95 and its centre 21.30 million km from the Sun.")

    def bez(t):
        return (2 * t * (1 - t) * 4 + t * t * 12, 2 * t * (1 - t) * 8)

    a(10, bez(0.25) == (2.25, 3.0) and bez(0.5) == (5.0, 4.0) and bez(0.75) == (8.25, 3.0) and bez(1) == (12, 0)
      and (0.75 * 1 + 0.25 * 6, 0.75 * 2 + 0.25 * 6) == (2.25, 3.0) and (3 * 2.25, 3 * 3) == (6.75, 9),
      says="(c) A = (1, 2), B = (6, 6), point (2.25, 3). (d) It moves to (6.75, 9).")
    a(11, _all(((sqrt(9 + 16), "5"), (40 + atan(4 / 3), "93.13"), (hypot(-4, 4), "5.657"), (atan2(4, -4), "135"), (atan(3), "71.57"), (1 / sqrt(10), "0.31623"), (3 / sqrt(10), "0.94868"), (6 * 0.31623, "1.897"), (2 * 0.94868, "1.897"), (1.897**2 / 36 + 1.897**2 / 4, "1.000"))),
      says="(a) (5, 93.13°). (b) (5.657, 135°). (c) t = 71.57°, the point (1.897, 1.897).")

    def wheel(t):
        return (7 * t - 0.35 * math.sin(20 * t), 0.35 - 0.35 * math.cos(20 * t))

    a(12, _all(((7 / 0.35, "20"), (wheel(pi / 40)[0], "0.200"), (wheel(pi / 20)[0], "1.100"), (wheel(pi / 20)[1], "0.700"), (wheel(3 * pi / 40)[0], "1.999"), (wheel(pi / 10)[0], "2.199"), (2 * pi * 0.35, "2.199"), (1000 * wheel(0.01)[1], "7.0"), (1000 * 14 * 0.01, "140"), (0.46 * 0.2, "0.092"), (0.50 * 0.19867, "0.0993"), (0.092 - 0.0993, "-0.0073"), (0.46 - 0.50 * 0.98007, "-0.030"))),
      says="(e) At (−0.0073, −0.030): it has moved backwards.")
    a(13, close((6 * cos(25) + 8 * sin(25)) * cos(25) - 3, 5 * cos(2 * 25 - 53.13), 1e-4) and _all(((hypot(6, 8), "10"), (atan2(8, 6), "53.13")))
      and all(F(1 - t * t, 1 + t * t) ** 2 + F(2 * t, 1 + t * t) ** 2 == 1 for t in (F(1, 2), F(2, 3), F(1, 4)))
      and (F(1 - F(1, 4), 1 + F(1, 4)), F(1, 1 + F(1, 4))) == (F(3, 5), F(4, 5)) and (F(1 - F(4, 9), 1 + F(4, 9)), F(F(4, 3), 1 + F(4, 9))) == (F(5, 13), F(12, 13))
      and (F(1 - F(1, 16), 1 + F(1, 16)), F(F(1, 2), 1 + F(1, 16))) == (F(15, 17), F(8, 17)),
      says="**Answer:** (a) Centre (3, 4), radius 5.")

    # In a paper
    dots = [(1, 5), (2, 4), (4, 2), (5, 1), (0, 1), (4, 5)]
    votes = {}
    for angle in (0, 45, 90, 135):
        for x, y in dots:
            cell = (angle, math.floor(x * cos(angle) + y * sin(angle) + 1e-9))
            votes[cell] = votes.get(cell, 0) + 1
    a("paper", votes[(45, 4)] == 4 and sorted(votes.values())[-2] == 2 and votes[(135, 0)] == 2 and votes[(0, 4)] == 2
      and _all(((6 * 0.7071, "4.243"), (1 * 0.7071, "0.707"), (9 * 0.7071, "6.364"), (4 * 0.7071, "2.828"), (2 * 0.7071, "1.414"), (hypot(1, 5), "5.099"), (atan2(5, 1), "78.69"), (hypot(2, 4), "4.472"), (atan2(4, 2), "63.43"), (atan2(1, 5), "11.31"), (hypot(4, 5), "6.403"), (atan2(5, 4), "51.34"), (6 * 4, "24"), (6 * 5 / 2, "15"), (1000 * 9, "9000"), (1000 * 999 / 2, "499500"), (60 * sqrt(2), "84.85"), (cos(80), "0.17365"), (20 * sin(80), "19.696"), (0.17365 * -30 + 19.696, "14.49"), (0.17365 * 29 + 19.696, "24.73"), (24.73 - 14.49, "10.2")))
      and max(sum(1 for x in range(-30, 30) if 2 * k <= 0.17365 * x + 19.696 < 2 * k + 2) for k in range(5, 14)) == 12,
      says="In the column for 45°, four values fall into the cell from 4 to 5. No other cell of the table holds more than two.")

    # In code
    a("code", _all(((2 * cos(20) - 1.5 * sin(20), "1.366"), (2 * sin(20) + 1.5 * cos(20), "2.094"), (hypot(1.366, 2.094), "2.500"), (atan2(2 * sin(20) + 1.5 * cos(20), 2 * cos(20) - 1.5 * sin(20)), "56.87"), (20 + atan(1.5 / 2), "56.87"))),
      says="corner at x = 1.366, y = 2.094")


@page(S + "small-angles/")
def _(a):
    rad, deg, sqrt, hypot, pi = math.radians, math.degrees, math.sqrt, math.hypot, math.pi
    sin, cos, tan = math.sin, math.cos, math.tan

    def sind(x):
        return sin(rad(x))

    def cosd(x):
        return cos(rad(x))

    def tand(x):
        return tan(rad(x))

    def limit(f, tol, hi=1.5):
        """The angle in degrees at which the error share f reaches tol, by halving."""
        lo = 1e-6
        for _ in range(100):
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if f(mid) > tol else (mid, hi)
        return deg(lo)

    def drive(alpha, beta, way, side=4000.0):
        x = y = heading = 0.0
        for _ in range(4):
            chord = side if beta == 0 else side * sin(beta / 2) / (beta / 2)
            x += chord * cos(heading + beta / 2)
            y += chord * sin(heading + beta / 2)
            heading += beta + way * (pi / 2 - alpha)
        return x, y

    # the opening
    a("opening", _all(((4000 * tand(0.5), "34.9"), (4000 / cosd(0.5) - 4000, "0.15"), (rad(0.5), "0.008727"), (4000 * 0.008727, "34.9"), (4000 * 0.008727**2 / 2, "0.15"))) and 225 < 34.9 / 0.15 < 235,
      says="| laser level | 0.5° | 34.9 mm |")

    # Step 1
    a("circle", _all(((rad(30), "0.523599"), (tand(30), "0.577350"), (1 - cosd(30), "0.133975"), (sind(10), "0.173648"), (tand(10), "0.176327"), (1 - cosd(10), "0.015192"), (rad(5), "0.087266"), (sind(5), "0.087156"), (tand(5), "0.087489"), (1 - cosd(5), "0.003805"), (sind(1), "0.017452"), (tand(1), "0.017455"), (1 - cosd(1), "0.000152"), (sind(0.5), "0.008727"), (tand(0.5), "0.008727"), (1 - cosd(0.5), "0.000038"))),
      says="| 5° | 0.087266 | 0.087156 | 0.087489 | 0.003805 |")
    a("units", _all(((rad(1), "0.01745"), (rad(1 / 60), "0.000291"), (rad(1 / 3600), "0.00000485"), (1000 * rad(1), "17.5"), (1000 * rad(1 / 60), "0.29"), (1e6 * rad(1 / 3600), "4.85"))),
      says="| 1 minute of arc, a 60th of a degree | 0.000291 | 0.29 mm for each metre |")

    # Step 2
    a("squeeze", _all(((cos(0.5), "0.877583"), (sin(0.5) / 0.5, "0.958851"), (cos(0.1), "0.995004"), (sin(0.1) / 0.1, "0.998334"), (cos(0.01), "0.999950"), (sin(0.01) / 0.01, "0.999983"))) and all(sin(x) < x < tan(x) for x in (0.01, 0.1, 0.5, 1.0, 1.5)),
      says="| 0.5 | 0.877583 | 0.958851 |")

    # Step 3
    a("sine", _all(((sin(0.8), "0.717356"), (0.8 - sin(0.8), "0.082644"), (0.8**3 / 6, "0.085333"), (sin(0.4), "0.389418"), (0.4 - sin(0.4), "0.010582"), (0.4**3 / 6, "0.010667"), (0.2 - sin(0.2), "0.001331"), (0.2**3 / 6, "0.001333"), (0.1 - sin(0.1), "0.000167"), (0.1**3 / 6, "0.000167"), (0.5 - 0.5**3 / 6, "0.479167"), (rad(1) ** 2 / 6, "0.00005"), (0.1**2 / 6, "0.0017"), (0.245**2 / 6, "0.01"), (0.524**2 / 6, "0.046"), (deg(0.245), "14"), (deg(0.1), "5.7"))),
      says="| 0.4 | 0.389418 | 0.010582 | 0.010667 |")

    # Step 4
    a("cosine", _all(((cos(0.8), "0.696707"), (cos(0.8) - 0.68, "0.016707"), (0.8**4 / 24, "0.017067"), (cos(0.4), "0.921061"), (cos(0.4) - 0.92, "0.001061"), (0.4**4 / 24, "0.001067"), (cos(0.2), "0.980067"), (cos(0.2) - 0.98, "0.000067"), (0.2**4 / 24, "0.000067"), (cos(0.1) - 0.995, "0.000004"), (sqrt(2 * 0.001), "0.0447"), (1001 * 0.0447, "44.7"), (sqrt(1001**2 - 1000**2), "44.7"), (2 / rad(0.5), "229"))),
      says="| 0.4 | 0.921061 | 0.920000 | 0.001061 | 0.001067 |")

    # Step 5
    a("orders", _all(((sin(0.2), "0.198669"), (sin(0.05), "0.049979"), (1 - cos(0.2), "0.019933"), (1 - cos(0.1), "0.004996"), (1 - cos(0.05), "0.001250"), (0.05 - sin(0.05), "0.000021"), (tan(0.2) - sin(0.2), "0.004041"), (tan(0.1) - sin(0.1), "0.000501"), (tan(0.05) - sin(0.05), "0.000063"))) and close(sin(0.6) / (2 * sin(0.3)), cos(0.3)),
      says="| tan x − sin x | 0.004041 | 0.000501 | 0.000063 | x³ ⁄ 2 | third |")
    a("chord", _all(((0.5236**2 / 24, "0.0114"), (1 - 2 * sind(15) / rad(30), "0.011"), (8 * 0.017453, "0.1396"), (0.017453**2 / 24, "0.0000127"), (139.6 * 0.0000127, "0.002"), (rad(5), "0.0873"), (0.0873**2 / 8, "0.00095"), (sqrt(0.8 / 1000), "0.0283"), (2 * pi / 0.0283, "222"))),
      says="which gives x = 0.0283 and $$\\tfrac{2\\pi}{0.0283} = 222$$ strokes")

    # Step 6
    shares = (lambda x: x / sin(x) - 1, lambda x: 1 - x / tan(x), lambda x: 1 / cos(x) - 1, lambda x: (cos(x) - (1 - x * x / 2)) / cos(x))
    table = {0.05: ("31", "22", "18", "53"), 0.01: ("14", "9.9", "8.1", "38"), 0.001: ("4.4", "3.1", "2.6", "22"), 0.0001: ("1.4", "1.0", "0.8", "13")}
    a("budget", all(rounds_to(limit(f, tol), shown) for tol, row in table.items() for f, shown in zip(shares, row, strict=True)) and _all(((sqrt(0.06), "0.245"),)),
      says="| 1% | 14° | 9.9° | 8.1° | 38° |")

    # Step 7
    a("change", _all(((0.5 + 0.017453 * 0.866025, "0.515115"), (sind(31), "0.515038"), (0.515115 - 0.515038, "0.00008"), (25 * 0.017453, "0.4363"), (cosd(37) ** 2, "0.6378"), (0.4363 / 0.6378, "0.684"), (4.59 * 2 * pi / 365, "0.0790"), (0.0790 * 60, "4.74"), (30 * 360 / 365, "29.6"), (4.74 * cosd(29.6), "4.12"))),
      says="which is 4.74 minutes a day, on 21 March")
    a("price", _all(((200 * rad(1) / sind(10), "20.1"), (200 * rad(1) / sind(40), "5.4"), (200 * rad(1) / sind(90), "3.5"), (200 * rad(1) / sind(140), "5.4"), (200 * rad(1) / sind(170), "20.1"), (100 * (tand(6) / tand(5) - 1), "20.1"), (100 * (tand(86) / tand(85) - 1), "25.1"))),
      says="| 2ε ⁄ sin 2a | 20.1% | 5.4% | 3.5% | 5.4% | 20.1% |")

    # the proofs: the two guarantees hold on a fine grid
    grid = [k * pi / 400 for k in range(1, 401)]
    a("guarantee", all(x - x**3 / 6 <= sin(x) <= x and 1 - x * x / 2 <= cos(x) <= 1 - x * x / 2 + x**4 / 24 for x in grid) and close(sin(0.9), 3 * sin(0.3) - 4 * sin(0.3) ** 3),
      says="know that you are wrong by at most $$\\tfrac{x^3}{6}$$")

    # Example 1
    r_earth = 6371000
    a("horizon", _all(((sqrt(2 * r_earth * 1.7), "4654"), (sqrt(2 * r_earth * 25), "17848"), (20 - 4.65, "15.35"), (15350**2 / (2 * r_earth), "18.5"), (sqrt(2 * 6371 * 11), "374.4"), (6371 * math.acos(6371 / 6382), "374.1"), (math.acos(6371 / 6382), "0.059"))),
      says="From the beach the horizon is 4.65 km away. From the bridge it is 17.8 km away.")

    # Example 2
    tw10, tw40 = deg(math.asin(sind(10) / 1.33)), deg(math.asin(sind(40) / 1.33))
    a("pool", _all(((1 / 1.33, "0.752"), (2 * 0.752, "1.50"), (sind(10) / 1.33, "0.13056"), (tw10, "7.502"), (tand(7.502), "0.13169"), (2 * 0.13169 / 0.176327, "1.494"), (sind(40) / 1.33, "0.48330"), (tw40, "28.90"), (tand(28.90), "0.5520"), (tand(40), "0.8391"), (2 * 0.5520 / 0.8391, "1.316"), (1 / 1.33**2, "0.5653"), ((1 - 0.5653) / 2, "0.217"), (sqrt(0.01 / 0.217), "0.215"), (deg(0.215), "12"), (0.217 * 0.1745**2, "0.0066"), (100 * (1.504 / 1.494 - 1), "0.7"), (100 * (1.504 / 1.316 - 1), "14"))),
      says="$$d = 2.00 \\cdot \\frac{\\tan 28.90°}{\\tan 40°} = 2.00 \\cdot \\frac{0.5520}{0.8391} = 1.316 \\text{ m}$$")

    # Example 3
    a("rail", _all(((6 * 0.000012, "0.000072"), (sqrt(0.000072), "0.008485"), (1000.012 * 0.008485 / 4, "2.121"), (sin(0.008485), "0.0084848982"), (0.008485 / 0.0084848982, "1.0000120"), (500.006**2 - 500**2, "6.000036"), (sqrt(6.000036), "2.449"), (1 / (2 * 0.008485), "59"))),
      says="**Answer:** about 2.12 m.")

    # the problems
    a(1, _all(((3 * 0.017453, "0.05236"), (0.2 * 0.017453, "0.0034906"), (2 * 0.017453, "0.034906"), (1 - 0.034906**2 / 2, "0.999391"), (0.04 - 0.04**3 / 6, "0.0399893"), (0.0087265**2 / 2, "0.0000381"), (0.02 / 0.017453, "1.146"), (0.0003 / 0.000291, "1.03"), (sind(3), "0.052336"), (tand(0.2), "0.0034907"), (cosd(2), "0.999391"), (sin(0.04), "0.0399893"), (1 - cosd(0.5), "0.0000381"), (deg(math.asin(0.02)), "1.146"), (0.05236**2 / 6, "0.00046"))),
      says="**Answer:** (a) 0.05236. (b) 0.0034906. (c) 0.999391. (d) 0.04, then 0.0399893. (e) 0.0000381. (f) 1.146°. (g) 1.03 minutes of arc.")
    a(2, _all(((rad(8), "0.1396263"), (rad(30), "0.523599"), (0.1396263**2, "0.0194955"), (0.0194955 / 6, "0.00325"), (sind(8), "0.1391731"), (0.1396263 / 0.1391731, "1.00326"), (0.0194955 / 3, "0.00650"), (tand(8), "0.1405408"), (0.1396263 / 0.1405408, "0.99349"), (0.523599**2, "0.274156"), (0.274156 / 6, "0.0457"), (0.523599 / 0.5, "1.0472"), (1 - 0.274156 / 2, "0.862922"), (cosd(30), "0.866025"), (0.866025 - 0.862922, "0.00310"), (0.274156**2 / 24, "0.00313"), (0.0009145 / 0.0004532, "2.02"))),
      says="**Answer:** (a) Predicted 0.325%, true 0.326%. (b) Predicted 0.650%, true 0.651%. (c) Predicted 4.57%, true 4.72%. (d) Predicted 0.00313, true 0.00310. (e) The sine, and it is twice as close.")
    a(3, _all(((sqrt(0.006), "0.0775"), (deg(0.0775), "4.4"), (sqrt(0.015), "0.1225"), (deg(0.1225), "7.0"), (sqrt(0.0002), "0.01414"), (deg(0.01414), "0.81"), (sqrt(0.024), "0.1549"), (deg(0.1549), "8.9"), (sqrt(0.0024), "0.04899"), (2 * pi / 0.04899, "128.3"), (sin(0.0775), "0.0774224"), (0.0775 / 0.0774224, "1.001002"))) and 1 - 129 * sin(pi / 129) / pi < 0.0001 < 1 - 128 * sin(pi / 128) / pi,
      says="**Answer:** (a) 4.4°. (b) 7.0°. (c) 0.81°. (d) 8.9°. (e) 129 sides.")
    a(4, _all(((0.866025 + 0.0174533 * 0.5, "0.874752"), (0.707107 + 0.0174533 * 0.707107, "0.719448"), (1 + 0.0174533 / 0.5, "1.034907"), (sind(61), "0.874620"), (cosd(44), "0.719340"), (tand(46), "1.035530"), (0.2 * 0.0174533, "0.0034907"), (cosd(32), "0.848048"), (cosd(32) ** 2, "0.71919"), (80 * 0.0034907 / 0.71919, "0.388"), (80 * tand(32), "49.99"), (80 * tand(32.2), "50.38"), (0.0174533**2, "0.0003"))),
      says="**Answer:** (a) 0.874752. (b) 0.719448. (c) 1.034907. (d) By about 0.39 m.")
    a(5, _all(((0.06**2 / 2, "0.0018"), (0.06**3 / 6, "0.000036"), (0.06**3 / 2, "0.000108"), (0.03**2 / 2, "0.00045"), (0.03**3 / 6, "0.0000045"), (0.03**3 / 2, "0.0000135"), (sin(0.06), "0.059964"), (1 - cos(0.06), "0.0017995"), (0.06 - sin(0.06), "0.0000360"), (tan(0.06) - sin(0.06), "0.0001081"), (0.02**2 / 2, "0.0002"), (0.06 / 0.0002, "300"))),
      says="**Answer:** (a) 0.06, 0.0018, 0.000036, 0.000108. (b) 0.03, 0.00045, 0.0000045, 0.0000135.")
    a(6, _all(((rad(5) ** 2 / 6, "0.00127"), (rad(10) ** 2 / 6, "0.00508"), (rad(20) ** 2 / 6, "0.0203"), (0.994 / 9.81, "0.101325"), (sqrt(0.101325), "0.318316"), (2 * pi * 0.318316, "2.000"), (0.034907**2 / 16, "0.0000762"), (86400 * 0.0000762, "6.6"), (0.069813**2 / 16, "0.0003046"), (86400 * 0.0003046, "26.3"), (26.3 - 6.6, "19.7"), (deg(0.4), "22.9"))),
      says="**Answer:** (a) 0.13%, 0.51% and 2.0%. (b) 2.000 s. (c) 6.6 s and 26.3 s a day. (d) 19.7 s a day. (e) 22.9°.")
    off = [100 * (v / (60 * sind(v)) - 1) for v in (5, 10, 20, 40)]
    a(7, _all(((60 * sind(5), "5.23"), (60 * sind(10), "10.42"), (60 * sind(20), "20.52"), (60 * sind(30), "30.00"), (60 * sind(40), "38.57"), (off[0], "-4.4"), (off[1], "-4.0"), (off[2], "-2.5"), (off[3], "3.7"), (60 / 57.3, "1.047"), (1 - 57.3 / 60, "0.045"), (sqrt(0.27), "0.52"), (deg(0.52), "30"), (3 / 40 * 60, "4.5"), (deg(math.atan(3 / 40)), "4.29"), (deg(math.atan(3 / 60)), "2.86"), (4.29 + 2.86, "7.15"), (7.15 * 1.047, "7.49"))),
      says="| 60 sin θ | 5.23 | 10.42 | 20.52 | 30.00 | 38.57 |")
    a(8, _all(((1000 * 0.02**2 / 9.6, "0.042"), (1000 * 0.1**2 / 9.6, "1.04"), (1000 * 0.3**2 / 9.6, "9.4"), (0.3 / 2.4, "0.125"), (sqrt(1 - 0.015625), "0.992157"), (1.2 / 0.992157, "1.209486"), (1000 * (1.209486 - 1.2), "9.49"), (0.0001 * 9.6, "0.00096"), (sqrt(0.00096), "0.031"), (25 * 0.042, "1.05"))),
      says="(c) 0.042 mm, 1.04 mm and 9.4 mm by the rule, and 9.49 mm exactly for 30 cm. (d) About 6 cm across.")
    a(9, _all(((rad(5) ** 2 / 2, "0.0038"), (rad(10) ** 2 / 2, "0.0152"), (rad(20) ** 2 / 2, "0.0609"), (1 - cosd(20), "0.0603"), (120 / 130, "0.92308"), (2 * 0.07692, "0.15384"), (sqrt(0.15384), "0.3922"), (deg(0.3922), "22.5"), (deg(math.acos(0.92308)), "22.6"), (sqrt(0.02), "0.1414"), (deg(0.1414), "8.1"), (4 / 0.1414, "28.3"), (deg(math.atan(4 / 28.3)), "8.05"), (cosd(8.05), "0.99015"))),
      says="**Answer:** (a) 0.38%, 1.5% and 6.1%, and exactly 6.0% at 20°. (b) 22.5° by the rule, 22.6° exactly. (c) At least about 28 m.")
    x, y = 1.0, 0.0
    for _ in range(100):
        x, y = x - 0.05 * y, y + 0.05 * x
    a(10, _all(((1.0025**62.83, "1.170"), (1.0001**314.16, "1.0319"), (1 + pi * 0.01, "1.0314"), (0.001 / pi, "0.00032"), (0.004 / pi, "0.001273"), (0.001273 ** (1 / 3), "0.108"), (2 * pi / 0.108, "58"), (1 + pi * 0.000125 / 4, "1.000098"))) and close(hypot(x, y), 1.0025**50) and 19000 < 2 * pi / 0.00032 < 20000,
      says="(b) 1.170 and 1.0319. (c) ε below 0.00032, about 20,000 steps a turn. (d) ε up to 0.108, which is 58 steps a turn.")
    a(11, _all(((4 * 0.017453, "0.0698"), (50 * 0.0698, "3.49"), (0.0087**2 / 2, "0.000038"), (0.3**3 / 6, "0.0045"), (sin(0.3), "0.2955"), (0.0045 / 0.2955, "0.015"), (tan(0.1), "0.1003347"), (sin(0.1), "0.0998334"), ((0.1003347 - 0.0998334) / 0.001, "0.501"), (10 * 0.017453, "0.1745"), (sind(170), "0.1736"), (0.01 + 0.995**2, "1.000025"))),
      says="**Answer:** (a) 3.49. (b) 0.0038%. (c) 1.5%.")
    p6, p12, q12, p24 = 3.0, 12 * sind(15), 12 * tand(15), 24 * sind(7.5)
    a(12, _all(((6 * tand(30), "3.46410"), (p12, "3.10583"), (q12, "3.21539"), (pi - 3, "0.14159"), (pi - 3.10583, "0.03576"), (0.14159 / 0.03576, "3.96"), ((4 * 3.10583 - 3) / 3, "3.14111"), ((2 * 3.10583 + 3.21539) / 3, "3.14235"), (96 * sind(1.875), "3.141032"), (96 * tand(1.875), "3.142715"), ((2 * 3.141032 + 3.142715) / 3, "3.141593"), (p24, "3.132629"), ((4 * 3.132629 - 3.105829) / 3, "3.141562"), (pi, "3.141593"))) and close(p6, 6 * sind(30)),
      says="**Answer:** (a) 3 and 3.46410, then 3.10583 and 3.21539. (b) Both errors fall to a quarter. (c) 3.14111. (d) 3.14235 and 3.141593.")
    eps = 0.0174533
    worst = max(abs(sin(v + eps) - sin(v) - eps * cos(v)) for v in [k * pi / 50 for k in range(100)])
    a(13, _all(((eps**2 / 2, "0.000152"), (eps**3 / 6, "0.000001"), (2 * 0.100335 * 0.049979**2, "0.000501"))) and worst <= eps**2 / 2 + eps**3 / 6 and close(tan(0.3) - sin(0.3), 2 * tan(0.3) * sin(0.15) ** 2) and abs(tan(0.7 + 0.001) - tan(0.7) - 0.001 / cos(0.7) ** 2) < 2e-6,
      says="gives the bound")

    # the paper
    al = rad(-1.03)
    xa, ya = drive(al, 0.0, 1)
    a("paper", _all(((al, "-0.017977"), (-8000 * al, "143.8"), (xa, "146.3"), (ya, "-138.6"), (xa + 8000 * al, "2.5"), (ya - 8000 * al, "5.2"), (100 * 2.5 / 146.3, "1.7"), (100 * 5.2 / 138.6, "3.8"), (8000 * al * al, "2.6"), (16000 * al * al, "5.2"), (rad(-1.03), "-0.01798"), (rad(0.57), "0.00995"), (-0.01798 - 0.00995, "-0.02793"), (8000 * 0.02793, "223.4"), (223.4 * sqrt(2), "316"), (0.01798 - 0.00995, "0.00803"), (8000 * 0.00803, "64.2"), (64.2 * sqrt(2), "91"))),
      says="the same four lines end at (146.3, −138.6) mm")

    # the program
    be = rad(0.57)
    ccw, cw = drive(al, be, 1), drive(al, be, -1)
    big_ccw, big_cw = drive(rad(-10.3), rad(5.7), 1), drive(rad(-10.3), rad(5.7), -1)
    a("code", _all(((ccw[0], "230.3"), (ccw[1], "-209.7"), (cw[0], "64.4"), (cw[1], "63.5"), (hypot(*ccw), "311"), (deg((cw[0] + ccw[0]) / -16000), "-1.055"), (deg((cw[0] - ccw[0]) / -16000), "0.594"), (deg((cw[1] - ccw[1]) / -16000), "-0.978"), (deg((cw[1] + ccw[1]) / -16000), "0.523"), (big_ccw[0], "2521.0"), (big_ccw[1], "-826.4"), (big_cw[0], "657.0"), (big_cw[1], "570.1"), (deg((big_cw[0] + big_ccw[0]) / -16000), "-11.380"), (deg((big_cw[0] - big_ccw[0]) / -16000), "6.675"), (deg((big_cw[1] - big_ccw[1]) / -16000), "-5.001"), (deg((big_cw[1] + big_ccw[1]) / -16000), "0.918"), (100 * (1.055 / 1.03 - 1), "2.4"), (100 * (0.594 / 0.57 - 1), "4.2"), (100 * (1 - 0.978 / 1.03), "5.0"), (100 * (1 - 0.523 / 0.57), "8.2"))),
      says="  from the y-values: alpha = -5.001, beta = 0.918 deg")


# ----- mixed practice -----


@page(S + "mixed-practice/")
def _(a):
    pi, rad, deg = math.pi, math.radians, math.degrees
    sin, cos, tan = (lambda x: math.sin(rad(x))), (lambda x: math.cos(rad(x))), (lambda x: math.tan(rad(x)))
    asin, acos, atan = (lambda x: deg(math.asin(x))), (lambda x: deg(math.acos(x))), (lambda x: deg(math.atan(x)))

    # 1 a hard disk
    w = 7200 / 60 * 2 * pi
    a(1, rounds_to(w, "754") and rounds_to(0.046 * 754, "34.7") and rounds_to(0.020 * 754, "15.1") and rounds_to(1000 / 120, "8.33") and rounds_to(500 / 120, "4.17") and close(46 / 20, 2.3) and rounds_to(34.7 / 15.1, "2.30") and rounds_to(34.7 * 3.6, "125"), says="**Answer:** (a) 754 rad/s. (b) 34.7 m/s and 15.1 m/s. (c) At most 8.33 ms, on average 4.17 ms. (d) 2.3 times as many.")

    # 2 one value and one sign
    th = 180 + asin(5 / 13)
    s, c = F(-5, 13), F(-12, 13)
    a(2, 1 - F(25, 169) == F(144, 169) and s / c == F(5, 12) and 2 * s * c == F(120, 169) and c * c - s * s == F(119, 169) and rounds_to(asin(5 / 13), "22.62") and rounds_to(th, "202.62") and close(sin(th), -5 / 13) and tan(th) > 0 and rounds_to(2 * 202.62 - 360, "45.24") and rounds_to(tan(45.24), "1.0084") and rounds_to(120 / 119, "1.0084") and rounds_to(asin(-5 / 13), "-22.62"), says="(c) $$\\tfrac{120}{169}$$ and $$\\tfrac{119}{169}$$. Quadrant I. (d) 202.62°.")

    # 3 a roof truss
    c2 = 5.2**2 + 3.9**2 - 2 * 5.2 * 3.9 * cos(105)
    side = math.sqrt(c2)
    big = asin(3.9 * sin(105) / side)
    a(3, rounds_to(cos(105), "-0.25882") and close(5.2**2, 27.04) and close(3.9**2, 15.21) and rounds_to(-2 * 5.2 * 3.9 * cos(105), "10.50") and rounds_to(c2, "52.75") and rounds_to(math.sqrt(52.75), "7.263") and rounds_to(sin(105), "0.96593") and rounds_to(3.9 * 0.96593 / 7.2628, "0.51869") and rounds_to(big, "31.2") and rounds_to(180 - 105 - big, "43.8") and rounds_to(5.2 * sin(31.24), "2.70") and rounds_to(3.9 * sin(43.76), "2.70") and 5.2 < side < 9.1, says="**Answer:** (a) 7.26 m. (b) 31.2° on the long side and 43.8° on the short side. (c) 2.70 m.")

    # 4 a sine plus a cosine
    x1 = 180 - asin(0.5 / math.sqrt(2)) - 45
    x2 = asin(0.5 / math.sqrt(2)) - 45 + 360
    a(4, rounds_to(math.sqrt(2), "1.414") and rounds_to(0.5 / 1.41421, "0.35355") and rounds_to(asin(0.35355), "20.70") and close(180 - 20.70, 159.30) and rounds_to(x1, "114.30") and rounds_to(x2, "335.70") and close(sin(x1) + cos(x1), 0.5) and close(sin(x2) + cos(x2), 0.5) and rounds_to(x1 + x2 - 360, "90.00") and rounds_to(sin(114.30), "0.9114") and rounds_to(cos(114.30), "-0.4115") and 1.5 > math.sqrt(2) and all(close(sin(x) + cos(x), math.sqrt(2) * sin(x + 45)) for x in (10, 100, 250)), says="(b) x = 114.30° or x = 335.70°. (c) No solution.")

    # 5 a loudspeaker cone
    ang = 200 * pi * 0.0012
    a(5, rounds_to(ang, "0.754") and rounds_to(deg(ang), "43.2") and rounds_to(sin(43.2), "0.6845") and rounds_to(1.5 * 0.6845, "1.03") and rounds_to(1 / 1.5, "0.6667") and rounds_to(asin(0.6667), "41.81") and close(180 - 41.81, 138.19) and close(138.19 - 41.81, 96.38) and rounds_to(96.38 / 180, "0.535") and rounds_to(1.5 * 200 * pi, "942") and close(4 * 1.5 / 0.01, 600) and rounds_to(pi / 2, "1.5708") and rounds_to(600 * 1.5708, "942"), says="(b) 1.03 mm out. (c) 53.5% of the time. (d) 0.94 m/s.")

    # 6 the partner of a cosine
    a(6, close(acos(-0.5), 120) and close(cos(240), -0.5) and close(cos(60), 0.5) and close(360 - 120, 240) and all(close(sin(180 - x), sin(x)) and close(cos(360 - x), cos(x)) and close(tan(x + 180), tan(x)) for x in (20, 75, 130)), says="The solutions are x = 120° and x = 240°.")

    # 7 a solar panel
    sx, sy = cos(35), sin(35)
    nx, ny = sin(20), cos(20)
    a(7, _all(((sx, "0.8192"), (sy, "0.5736"), (nx, "0.3420"), (ny, "0.9397"), (0.3420 * 0.8192, "0.2802"), (0.9397 * 0.5736, "0.5390"), (nx * sx + ny * sy, "0.8192"), (-nx * sx + ny * sy, "0.2588"), (cos(75), "0.2588"), (sin(35), "0.574"))) and close(0.2802 + 0.5390, 0.8192) and close(-0.2802 + 0.5390, 0.2588) and close(90 - 35, 55) and close(70 - 35, 35) and close(110 - 35, 75), says="(c) A tilt of 55°. A flat panel gets 57%. (d) 26%.")

    # 8 exact values
    a(8, close(sin(37.5) * cos(7.5), (math.sqrt(2) + 1) / 4) and close(cos(105) + cos(15), math.sqrt(2) / 2) and close(cos(15) ** 2 - sin(15) ** 2, math.sqrt(3) / 2) and close(sin(15) * cos(15), 0.25) and rounds_to(sin(37.5), "0.608761") and rounds_to(cos(7.5), "0.991445") and rounds_to(0.608761 * 0.991445, "0.60355") and rounds_to((1.41421 + 1) / 4, "0.60355") and rounds_to(cos(105), "-0.2588") and rounds_to(cos(15), "0.9659") and rounds_to(-0.2588 + 0.9659, "0.7071"), says="**Answer:** (a) $$\\tfrac{\\sqrt{2} + 1}{4}$$. (b) $$\\tfrac{\\sqrt{2}}{2}$$. (c) $$\\tfrac{\\sqrt{3}}{2}$$. (d) $$\\tfrac{1}{4}$$.")

    # 9 a bridge cable
    a(9, rounds_to(62 / 95, "0.6526") and rounds_to(atan(62 / 95), "33.1") and 62**2 == 3844 and 95**2 == 9025 and rounds_to(math.sqrt(12869), "113.4") and rounds_to(31 / 95, "0.3263") and rounds_to(atan(31 / 95), "18.1") and rounds_to(atan(62 / 95) / 2, "16.6") and rounds_to(atan(0.06526), "3.734") and rounds_to(atan(0.03263), "1.869") and rounds_to(3.734 / 2, "1.867") and abs(1.869 / 1.867 - 1) < 0.0015 and rounds_to(113.4 * sin(33.1), "61.9"), says="**Answer:** (a) 33.1°. (b) 113.4 m. (c) No. It is 18.1°, and half would be 16.6°.")

    # 10 two triangles
    sh = 7.0 * sin(35) / 5.0
    h1, h2 = asin(sh), 180 - asin(sh)
    d1, d2 = 5.0 * sin(180 - 35 - h1) / sin(35), 5.0 * sin(180 - 35 - h2) / sin(35)
    b = 2 * 7.0 * cos(35)
    root = math.sqrt(11.4681**2 - 96)
    a(10, rounds_to(sin(35), "0.57358") and rounds_to(7.0 * 0.57358 / 5.0, "0.80301") and rounds_to(h1, "53.42") and rounds_to(h2, "126.58") and rounds_to(180 - 35 - h1, "91.58") and rounds_to(180 - 35 - h2, "18.42") and rounds_to(d1, "8.71") and rounds_to(d2, "2.75") and rounds_to(5.0 * sin(91.58) / sin(35), "8.71") and rounds_to(5.0 * sin(18.42) / sin(35), "2.75") and rounds_to(b, "11.4681") and close(49 - 25, 24) and rounds_to(root, "5.960") and rounds_to((11.4681 + 5.960) / 2, "8.71") and rounds_to((11.4681 - 5.960) / 2, "2.75") and close(d1 * d2, 24, 1e-9), says="**Answer:** Either 8.71 km or 2.75 km. The three facts fit two triangles.")

    # 11 a figure of eight
    def spot(t):
        return math.sin(t), math.sin(2 * t)

    pts = [spot(t) for t in (0, pi / 4, pi / 2, 3 * pi / 4, pi)]
    a(11, _all(((pts[1][0], "0.707"), (pts[1][1], "1"), (pts[2][0], "1"), (pts[3][0], "0.707"), (pts[3][1], "-1"))) and all(abs(v) < 1e-12 for v in (pts[0][0], pts[0][1], pts[2][1], pts[4][0], pts[4][1])) and all(close(y * y, 4 * x * x * (1 - x * x)) for x, y in map(spot, (0.3, 1.1, 2.5, 4.0, 5.7))) and rounds_to(spot(pi / 6)[1], "0.866") and close(spot(pi / 6)[0], 0.5) and close(4 * 0.25 * 0.75, 0.75) and close(spot(5 * pi / 4)[1], 1) and rounds_to(spot(5 * pi / 4)[0], "-0.707"), says="(c) $$y^2 = 4x^2(1 - x^2)$$. (d) At (0.707, 1) and (−0.707, 1).")

    # 12 a ladder
    drop1 = math.sqrt(24) - math.sqrt(25 - 1.01**2)
    drop4 = 3 - math.sqrt(25 - 4.01**2)
    a(12, rounds_to(math.sqrt(24), "4.89898") and close(25 - 1.01**2, 23.9799) and rounds_to(math.sqrt(23.9799), "4.89693") and rounds_to(drop1, "0.00205") and rounds_to(1 / 4.899 * 10, "2.04") and rounds_to(4 / 3 * 10, "13.3") and rounds_to(math.sqrt(25 - 4.01**2), "2.98662") and rounds_to(drop4, "0.01338") and rounds_to(drop4 * 1000, "13.4"), says="(a) About 2 mm. (b) $$e \\approx \\tfrac{x}{h}\\,d$$. (c) 13.4 mm.")

    # 13 two fans
    r2 = 16 + 9 + 24 * cos(70)
    part_s, part_c = 4 + 3 * cos(70), 3 * sin(70)
    a(13, rounds_to(24 * cos(70), "8.21") and rounds_to(r2, "33.21") and rounds_to(math.sqrt(33.21), "5.76") and rounds_to(3 * cos(70), "1.0261") and rounds_to(part_c, "2.8191") and rounds_to(part_s, "5.0261") and rounds_to(2.8191 / 5.0261, "0.5609") and rounds_to(atan(part_c / part_s), "29.3") and rounds_to(5.0261**2, "25.262") and rounds_to(2.8191**2, "7.947") and rounds_to(math.sqrt(33.209), "5.76") and close(math.hypot(4, 3), 5) and all(close(4 * sin(x) + 3 * sin(x - 70), math.sqrt(r2) * sin(x - atan(part_c / part_s))) for x in (0, 40, 200)), says="**Answer:** (a) 5.76 mPa. (b) 29.3°. (c) Between 1 mPa and 7 mPa. (d) 5 mPa.")

    # 14 inverse functions inside functions
    a(14, close(math.sin(math.atan(4)), 4 / math.sqrt(17)) and close(math.cos(2 * math.atan(1 / 3)), 0.8) and close(asin(0.6) + acos(0.6), 90) and close(asin(sin(200)), -20) and rounds_to(atan(4), "75.96") and rounds_to(sin(75.96), "0.9701") and rounds_to(math.sqrt(17), "4.1231") and rounds_to(atan(1 / 3), "18.43") and rounds_to(cos(36.87), "0.8000") and rounds_to(asin(0.6), "36.87") and rounds_to(acos(0.6), "53.13"), says="**Answer:** (a) $$\\tfrac{4}{\\sqrt{17}}$$. (b) $$\\tfrac{4}{5}$$. (c) No value. (d) −20°.")

    # 15 a spotlight that swings
    def place(t):
        return 5 * tan(40 * sin(30 * t))

    t1, t2 = asin(atan(0.4) / 40) / 30, (180 - asin(atan(0.4) / 40)) / 30
    a(15, close(360 / 30, 12) and rounds_to(tan(40), "0.8391") and rounds_to(5 * 0.8391, "4.20") and rounds_to(sin(60), "0.8660") and rounds_to(40 * 0.8660, "34.64") and rounds_to(tan(34.64), "0.69088") and rounds_to(place(2), "3.45") and rounds_to(atan(0.4), "21.80") and rounds_to(21.80 / 40, "0.545") and rounds_to(asin(0.545), "33.0") and close(180 - 33.0, 147.0) and rounds_to(33.0 / 30, "1.10") and rounds_to(147.0 / 30, "4.90") and rounds_to(t1, "1.10") and rounds_to(t2, "4.90") and close(place(t1), 2.0) and close(place(t2), 2.0) and rounds_to(40 * sin(33), "21.79") and rounds_to(5 * tan(21.79), "2.00") and close(3 - 1.90, 1.10) and close(3 + 1.90, 4.90), says="**Answer:** (a) 12 s. (b) 4.20 m. (c) 3.45 m to the right of the middle. (d) At 1.10 s and at 4.90 s.")

    # 16 identities and impostors
    def rows(x):
        return (
            (sin(x) ** 4 - cos(x) ** 4, 1 - 2 * cos(x) ** 2),
            (tan(x) + 1 / tan(x), 2 / sin(2 * x)),
            (sin(2 * x), 2 * sin(x)),
            (math.sqrt(1 - sin(x) ** 2), cos(x)),
        )

    shown30 = (("-0.5", "-0.5"), ("2.309", "2.309"), ("0.866", "1"), ("0.866", "0.866"))
    shown120 = (("0.5", "0.5"), ("-2.309", "-2.309"), ("-0.866", "1.732"), ("0.5", "-0.5"))
    table = all(rounds_to(v[0], s[0]) and rounds_to(v[1], s[1]) for v, s in zip(rows(30), shown30, strict=True)) and all(rounds_to(v[0], s[0]) and rounds_to(v[1], s[1]) for v, s in zip(rows(120), shown120, strict=True))
    a(16, table and all(close(*rows(x)[0]) and close(*rows(x)[1]) and close(sin(2 * x), 2 * sin(x) * cos(x)) and close(math.sqrt(1 - sin(x) ** 2), abs(cos(x))) for x in (17, 133, 211, 305)) and close(sin(360), 2 * sin(180), 1e-9), says="**Answer:** (a) and (b) are identities. (c) and (d) are not.")

    # 17 two tugs
    across = 30 * sin(20)
    th = asin(across / 24)
    a(17, rounds_to(sin(20), "0.34202") and rounds_to(30 * 0.34202, "10.26") and rounds_to(10.26 / 24, "0.4275") and rounds_to(th, "25.3") and rounds_to(180 - th, "154.7") and rounds_to(30 * cos(20), "28.19") and rounds_to(24 * cos(25.31), "21.70") and close(28.19 + 21.70, 49.89) and close(28.19 - 21.70, 6.49) and rounds_to(10.26 / 9, "1.14") and close(24 * sin(th), across), says="**Answer:** (a) 25.3° to the right of the line. (b) 49.9 kN. (c) There is no such angle. (d) 10.26 kN, straight across the line.")

    # 18 a parabola in polar form
    def polar(t):
        r = 2 / (1 + cos(t))
        return r, r * cos(t), r * sin(t)

    shown = {0: ("1", "1", "0"), 60: ("1.333", "0.667", "1.155"), 90: ("2", "0", "2"), 120: ("4", "-2", "3.464")}
    a(18, all(rounds_to(v, s) or (s == "0" and abs(v) < 1e-12) for t, row in shown.items() for v, s in zip(polar(t), row, strict=True)) and all(close(y * y, 4 - 4 * x) and close(r, 2 - x) and close(math.hypot(x, y), 2 - x) for r, x, y in map(polar, (10, 75, 140, 170, 250))) and rounds_to(1.155**2, "1.334") and rounds_to(4 - 4 * 0.667, "1.332") and rounds_to(3.464**2, "12.00") and polar(179.9)[0] > 1e5, says="(c) $$y^2 = 4 - 4x$$, a parabola. (d) The focus is the origin and the directrix is the line x = 2.")

    # 19 a golf hole
    a(19, close(54 / 3000, 0.018) and rounds_to(deg(0.018), "1.03") and close(54 / 6000, 0.009) and rounds_to(deg(0.009), "0.52") and rounds_to(rad(2), "0.03491") and rounds_to(3000 * 0.03491, "105") and close(105 - 54, 51) and rounds_to(atan(0.018), "1.031") and rounds_to(3000 * tan(2), "104.8") and 0.5e-4 < 0.018**2 / 3 < 1.5e-4, says="**Answer:** (a) 1.03° to either side. (b) 0.52°, which is half, because the angles are small. (c) By 105 mm. It does not drop.")

    # 20 a wrong sign
    a(20, rounds_to(cos(130), "-0.6428") and rounds_to(cos(50), "0.6428") and rounds_to(9600 * 0.6428, "6171") and close(6400 + 3600 - 6171, 3829) and rounds_to(math.sqrt(3829), "61.9") and close(10000 + 6171, 16171) and rounds_to(math.sqrt(16171), "127.2") and rounds_to(math.sqrt(80**2 + 60**2 - 2 * 80 * 60 * cos(130)), "127.2") and close(math.hypot(80, 60), 100) and rounds_to(sin(130), "0.76604") and rounds_to(2400 * 0.76604, "1838.5") and rounds_to(0.5 * 80 * 60 * sin(130), "1838.5") and 100 < math.sqrt(16171) < 140, says="(b) cos 130° is −0.6428. The side is 127.2 m long. (c) 1,838.5 m².")

    # 21 a carousel
    def gap(phi):
        return math.hypot(10 - 6 * cos(phi), 6 * sin(phi))

    phi = acos(-8 / 120)
    a(21, close(360 / 20, 18) and close(7 * 18, 126) and rounds_to(cos(126), "-0.5878") and rounds_to(sin(126), "0.8090") and rounds_to(6 * -0.5878, "-3.53") and rounds_to(6 * 0.8090, "4.85") and rounds_to(13.527**2, "182.98") and rounds_to(4.854**2, "23.56") and rounds_to(math.sqrt(206.54), "14.37") and rounds_to(gap(126), "14.37") and close(gap(180), 16) and close(gap(0), 4) and all(close(gap(x) ** 2, 136 - 120 * cos(x)) for x in (33, 126, 250)) and rounds_to(-8 / 120, "-0.06667") and rounds_to(phi, "93.82") and close(360 - 93.82, 266.18) and close(266.18 - 93.82, 172.36) and rounds_to(172.36 / 18, "9.58") and rounds_to(93.82 / 18, "5.21") and rounds_to(266.18 / 18, "14.79") and rounds_to(136 + 120 * 0.5878, "206.54") and close(gap(phi), 12), says="**Answer:** (a) At (−3.53, 4.85). (b) 14.37 m. (c) At t = 10 s, 16 m. (d) For 9.58 s.")

    # 22 water in a pipe
    r, depth = 0.30, 0.15
    whole = 2 * math.acos((r - depth) / r)
    water = 0.5 * r * r * (whole - math.sin(whole))
    a(22, close(deg(whole), 120) and rounds_to(whole, "2.0944") and rounds_to(0.5 * 0.09 * 2.0944, "0.09425") and rounds_to(sin(120), "0.8660") and rounds_to(0.045 * 0.8660, "0.03897") and close(0.09425 - 0.03897, 0.05528) and rounds_to(water, "0.05528") and rounds_to(pi * 0.09, "0.2827") and rounds_to(0.05528 / 0.2827, "0.196") and rounds_to(0.30 * 2.0944, "0.628") and rounds_to(0.045 * pi, "0.1414") and abs(0.1414 - 0.2827 / 2) < 1e-4 and close(0.045 * 120, 5.4) and rounds_to(5.4 / 0.2827, "19"), says="**Answer:** (a) 120°. (b) 0.0553 m². (c) No. It fills 19.6%. (d) 0.628 m.")

    # 23 a sum that is a product
    def both(x, y, z):
        return tan(x) + tan(y) + tan(z), tan(x) * tan(y) * tan(z)

    a(23, close(tan(75), 2 + math.sqrt(3)) and close(both(45, 60, 75)[0], 3 + 2 * math.sqrt(3)) and close(*both(45, 60, 75)) and _all(((tan(100), "-5.67128"), (tan(50), "1.19175"), (tan(30), "0.57735"), (-5.67128 + 1.19175 + 0.57735, "-3.9022"), (-5.67128 * 1.19175 * 0.57735, "-3.9022"), (tan(200), "0.36397"), (tan(40), "0.83910"), (tan(-60), "-1.73205"), (0.36397 + 0.83910 - 1.73205, "-0.5290"), (0.36397 * 0.83910 * -1.73205, "-0.5290"))) and all(close(*both(x, y, 180 - x - y)) for x, y in ((20, 30), (100, 50), (200, 40), (71, 64))), says="**Answer:** (a) Both sides are $$3 + 2\\sqrt{3}$$. (b) Both sides are −3.9022.")

    # 24 a belt round two pulleys
    al = asin(0.25)
    straight = math.sqrt(0.80**2 - 0.20**2)
    total = 2 * straight + 0.30 * rad(180 + 2 * al) + 0.10 * rad(180 - 2 * al)
    a(24, rounds_to(straight, "0.7746") and rounds_to(al, "14.478") and close(180 + 2 * 14.478, 208.956) and close(180 - 2 * 14.478, 151.044) and rounds_to(rad(208.956), "3.6470") and rounds_to(rad(151.044), "2.6362") and rounds_to(0.30 * 3.6470, "1.0941") and rounds_to(0.10 * 2.6362, "0.2636") and rounds_to(2 * 0.7746 + 1.0941 + 0.2636, "2.907") and rounds_to(total, "2.907") and rounds_to(pi * 0.30 + pi * 0.10, "1.257") and rounds_to(1.600 + 1.257, "2.857") and rounds_to(total - (1.6 + pi * 0.4), "0.050") and close(208.956 + 151.044, 360), says="**Answer:** (a) 0.775 m. (b) 208.96° on the large pulley and 151.04° on the small one. (c) 2.907 m. (d) The estimate is 5 cm too short.")

    # the closing table names every problem
    listed = "1, 19, 22, 24 | 9, 12, 22, 24 | 2, 21 | 5, 15 | 9, 15 | 6, 14, 17 | 2, 16 | 2, 8, 11, 23 | 4, 5, 6, 15, 21 | 3, 10, 20, 21 | 4, 13 | 7, 12, 17 | 11, 18 | 5, 9, 12, 19"
    seen = {int(n) for part in listed.split("|") for n in part.split(",")}
    a("table", seen == set(range(1, 25)), says="| 5, 9, 12, 19 | [Small Angles](/math/trigonometry/small-angles/) |")


# ----- paper lab: Bessel 1838 and Vaswani 2017 -----

# Bessel's 85 nights of star a, in thousandths: distance less 461", time t, coefficient f.
_BESSEL_A = """
1050 -369  635   619 -367  624   693 -364  611   726 -342  513   940 -337  487
 912 -323  414   841 -312  363   597 -309  349   633 -304  321   779 -296  270
 502 -279  184   814 -271  138   591 -268  123   614 -249   12   760 -246   -3
 708 -208 -222   512 -175 -398   395 -107 -699   321  -83 -779   233   -3 -897
 306   -1 -897   168   23 -886   226   28 -881   175   44 -855   485   47 -852
 112   56 -837   491   88 -751   620   99 -715    48  113 -665   675  337  514
 880  340  529   811  345  553   686  361  623   915  372  661  1015  375  680
 813  380  701   902  386  721   840  389  730   978  392  740   879  416  817
1100  419  825   867  446  885   951  449  889   658  474  919   886  485  926
 940  488  928  1111  490  928  1132  493  928  1168  496  929   790  499  928
 778  518  921   927  524  917   631  534  910   851  543  892   973  575  825
 817  592  778   803  611  713   579  636  615   833  638  604   707  649  556
 770  652  543   812  660  500   822  674  432   691  679  405   911  685  377
 774  687  363   832  698  304   599  701  289   579  704  273   620  707  259
 748  709  244   552  712  229   443  715  214   519  720  183   695  723  168
 744  726  153   638  728  138   505  731  122   778  734  106   631  737   90
 540  739   75   515  742   59   675  745   43   684  748   27   436  750   16
"""


# The dates of the 85 nights, as days after 31 December 1837.
_BESSEL_DAYS = """
-135 -134 -133 -125 -123 -118 -114 -113 -111 -108 -102  -99  -98  -91  -90  -76  -64
 -39  -30   -1    0    8   10   14   17   20   32   36   41  123  124  126  132  136
 137  139  141  142  143  152  153  163  164  173  177  178  179  180  181  182  189
 191  195  198  210  216  223  232  233  237  238  241  246  248  250  251  255  256
 257  258  259  260  261  263  264  265  266  267  268  269  270  271  272  273  274
"""


def _bessel_rows():
    v = [int(w) / 1000 for w in _BESSEL_A.split()]
    return [tuple(v[i:i + 3]) for i in range(0, len(v), 3)]


def _eliminate(matrix, right):
    size = len(right)
    table = [[*matrix[i], right[i]] for i in range(size)]
    for i in range(size):
        pivot = table[i][i]
        table[i] = [x / pivot for x in table[i]]
        for j in range(size):
            if j != i:
                factor = table[j][i]
                table[j] = [x - factor * y for x, y in zip(table[j], table[i], strict=True)]
    return [row[size] for row in table]


def _bessel_fit(data, parallax=True):
    """Least squares for D = D0 + c t + p f: the numbers, the sum of squares, the mean errors."""
    terms = [(1.0, t, f) if parallax else (1.0, t) for _, t, f in data]
    size = len(terms[0])
    matrix = [[sum(row[i] * row[j] for row in terms) for j in range(size)] for i in range(size)]
    right = [sum(row[i] * night[0] for row, night in zip(terms, data, strict=True)) for i in range(size)]
    found = _eliminate(matrix, right)
    squares = sum((night[0] - sum(x * y for x, y in zip(found, row, strict=True))) ** 2 for row, night in zip(terms, data, strict=True))
    sigma = math.sqrt(squares / (len(data) - size))
    errors = [sigma * math.sqrt(_eliminate(matrix, [1.0 if i == j else 0.0 for i in range(size)])[j]) for j in range(size)]
    return found, squares, errors


def _bessel_wave(t):
    """The one-wave model of the coefficient, t in years from the start of 1838."""
    days = -59170 + 365.25 * t
    g = math.radians((357.528 + 0.9856003 * days) % 360)
    lon = 280.460 + 0.9856474 * days + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g)
    r = 1.00014 - 0.01671 * math.cos(g) - 0.00014 * math.cos(2 * g)
    return 0.9126 * r * math.sin(math.radians(lon - 334.3 - 34.78))


@page(S + "paper-lab/")
def _(a):
    def sin(x):
        return math.sin(math.radians(x))

    def cos(x):
        return math.cos(math.radians(x))

    year = 365.25 * 86400
    arcsec = math.pi / (180 * 3600)
    rows = _bessel_rows()

    # 1 a third of an arc second
    a(1, rounds_to(arcsec * 1e6, "4.84814") and rounds_to(1 / 4.84814e-6, "206265") and rounds_to(206265 / 0.3136, "657733") and sig(657733, 4) == 657700 and rounds_to(0.3136 * 4.84814, "1.5204") and 7e-13 < (1.5204e-6) ** 2 / 3 < 8.5e-13 and rounds_to(0.020 / 1.5204e-6, "13154") and rounds_to(1 / 1.5204e-6, "657722") and close(math.tan(0.3136 * arcsec) * 657733, 1, rel=1e-5), says="**Answer:** (a) 4.84814 · 10⁻⁶ rad. (b) 206,265 AU. (c) 657,733 AU, which is his 657700 after rounding. (d) A share of about 8 · 10⁻¹³. (e) About 13 km.")

    # 2 the light time
    a(2, close(year, 31557600) and rounds_to(657700 * 499 / 1e8, "3.2819") and rounds_to(3.2819e8 / 3.15576e7, "10.40") and rounds_to(10.3 * 31557600 / 657700, "494") and rounds_to(10.40 / 10.3, "1.010") and rounds_to(499 / 494, "1.010") and rounds_to(10.25 * year / 657700, "492") and rounds_to(10.35 * year / 657700, "497") and 494 == 8 * 60 + 14 and 499 == 8 * 60 + 19 and close(8 * 60 + 13.2, 493.2) and rounds_to(657700 * 493.2 / 31557600, "10.28") and 10.25 * year / 657700 < 8 * 60 + 13.2 < 10.35 * year / 657700, says="**Answer:** (a) 10.40 years. (b) About 494 s for 1 AU, some 5 s less than the value of today. Delambre's 493.2 s, the value of the time, gives 10.28 years.")

    # 3 the star's own motion from two rates
    e_, n_ = 4.088, 3.110
    a(3, close(201.49 - 109.37, 92.12) and _all(((sin(201.49), "-0.3663"), (cos(201.49), "-0.9305"), (sin(109.37), "0.9434"), (cos(109.37), "-0.3317"), (0.9434 * 0.9305, "0.8778"), (0.3663 * 0.3317, "0.1215"), (2.825 * 0.9305, "2.6287"), (4.3915 * 0.3317, "1.4567"), (4.0854 / 0.9993, "4.088"), (0.9434 * 4.088 - 2.825, "1.0316"), (1.0316 / 0.3317, "3.110"), (e_**2, "16.712"), (n_**2, "9.672"), (math.sqrt(26.384), "5.137"), (4.3915**2, "19.285"), (2.825**2, "7.981"), (math.sqrt(19.285 + 7.981), "5.222"), (-0.3663 * e_, "-1.4974"), (-0.9305 * n_, "-2.8939"), (-1.4974 - 2.8939, "-4.391"))) and close(0.8778 + 0.1215, 0.9993) and close(2.6287 + 1.4567, 4.0854) and close(16.712 + 9.672, 26.384) and abs(0.9434 * e_ - 0.3317 * n_ - 2.825) < 2e-3 and 0.002 < (5.137 - 5.123) / 5.137 < 0.004 and 0.016 < 5.222 / 5.137 - 1 < 0.018, says="**Answer:** (a) 92.12°. (b) (−0.3663, −0.9305) and (0.9434, −0.3317). (c) E = 4.088 and N = 3.110. (d) 5.137″ a year, against his 5.123″. (e) 5.222″, close because the directions are nearly perpendicular.")

    # 4 the table: t, a doubtful date, the raw distances
    d1, d85, d10, d14, d16, d17 = (datetime.date(*x) for x in ((1837, 8, 18), (1838, 10, 1), (1838, 1, 10), (1838, 1, 14), (1838, 1, 16), (1838, 1, 17)))
    steps = {(22, 23): "1.8", (23, 24): "5.8", (24, 25): "1.1", (25, 26): "3.3", (23, 25): "6.9"}
    a(4, (d85 - d1).days == 409 and rounds_to(409 / 365.25, "1.120") and close(rows[84][1] - rows[0][1], 1.119) and rounds_to(1 / 365.25, "0.00274") and all(rounds_to((rows[q - 1][1] - rows[p - 1][1]) / 0.00274, s) for (p, q), s in steps.items()) and (d16 - d10).days == 6 and (d17 - d16).days == 1 and (d14 - d10).days == 4 and rounds_to(0.029 / 7, "0.00414") and rounds_to(-0.881 + 4 * 0.00414, "-0.864") and rounds_to(-0.881 + 6 * 0.00414, "-0.856") and rounds_to(0.369 * 0.009, "0.0033") and rounds_to(0.0543 * 0.0055, "0.0003") and rounds_to(4.3915 * -0.369, "-1.620") and close(462.050 - 1.620, 460.430) and rounds_to(4.3915 * 0.750, "3.294") and close(461.436 + 3.294, 464.730) and close(464.730 - 460.430, 4.300) and rounds_to(4.3915 * 1.119, "4.914") and close(4.914 - 4.300, 0.614) and close(462.050 - 461.436, 0.614) and rows[23] == (0.175, 0.044, -0.855) and 35 < 0.13 / 0.0033 < 45, says="**Answer:** (a) 409 days are 1.120 years, and t grows by 1.119. (b) Row 24: its t goes with 16 January. (c) −0.855 also goes with 16 January. (d) At most 0.003″, against 0.13″ for one night. (e) 460.430″ and 464.730″, which are 4.300″ apart.")

    # 5 the yearly ellipse
    a(5, rounds_to(sin(51.86), "0.7865") and rounds_to(0.7865 * 0.3136, "0.2466") and close(2 * 0.3136, 0.6272) and close(2 * 0.2466, 0.4932) and close(360 - 334.3, 25.7) and all(close((0.3136 * sin(u) / 0.3136) ** 2 + (-0.7865 * 0.3136 * cos(u) / (0.7865 * 0.3136)) ** 2, 1) for u in range(0, 360, 15)), says="**Answer:** (a) (0, −0.2466), (0.3136, 0), (0, 0.2466), (−0.3136, 0), in arc seconds. (b) 0.627″ by 0.493″. (c) A circle of radius p, and a line of length 2p. (d) About 22 or 23 February.")

    # 6 the coefficient as one wave
    amp, phi = math.hypot(0.7496, 0.5206), math.degrees(math.atan2(0.5206, 0.7496))
    a(6, close(201.49 + 27.066, 228.556) and _all(((sin(228.556), "-0.7496"), (cos(228.556), "-0.6619"), (0.7865 * 0.6619, "0.5206"), (0.7496**2, "0.5619"), (0.5206**2, "0.2710"), (math.sqrt(0.8329), "0.9126"), (amp, "0.9126"), (0.5206 / 0.7496, "0.6945"), (phi, "34.78"), (9.08 / 0.95, "9.6"), (0.7496 * sin(124.78), "0.6157"), (-0.5206 * cos(124.78), "0.2970"), (0.6157 + 0.2970, "0.9127"))) and close(0.5619 + 0.2710, 0.8329) and close(124.78 + 334.3 - 360, 99.08) and all(abs(0.7496 * sin(u) - 0.5206 * cos(u) - 0.9126 * sin(u - 34.78)) < 2e-4 for u in range(0, 360, 5)) and sin(51.86) < amp < 1 and max(row[2] for row in rows) == 0.929 and [row[2] for row in rows[47:50]] == [0.928, 0.929, 0.928], says="**Answer:** (a) $$f = R\\,(0.7496 \\sin u - 0.5206 \\cos u)$$. (b) $$f = 0.9126\\,R \\sin(u - 34.78°)$$. (c) At L = 99.08°, on 30 June or 1 July, where his table has its largest entry. (d) The direction to star a, and C must lie between 0.7865 and 1.")

    # 7 seven entries rebuilt from the Sun's place
    seven = [(1, 145.6, 1.0116, "171.3", "136.52", "0.6881", "0.635"), (14, 188.5, 1.0002, "214.2", "179.42", "0.0101", "0.009"), (21, 280.1, 0.9833, "305.8", "271.02", "-0.9998", "-0.897"), (29, 321.7, 0.9874, "347.4", "312.62", "-0.7359", "-0.663"), (30, 42.9, 1.0089, "68.6", "33.82", "0.5566", "0.512"), (49, 98.5, 1.0167, "124.2", "89.42", "0.9999", "0.928"), (62, 156.0, 1.0092, "181.7", "146.92", "0.5458", "0.503")]
    built = all(rounds_to((lon - 334.3) % 360, u) and rounds_to(float(u) - 34.78, w) and rounds_to(sin(float(w)), s) and rounds_to(0.9126 * r * float(s), f) and abs(float(f) - rows[no - 1][2]) <= 0.003 + 1e-9 for no, lon, r, u, w, s, f in seven)
    days = [int(w) for w in _BESSEL_DAYS.split()]
    gaps = [abs(_bessel_wave((day + 0.375) / 365.25) - row[2]) for day, row in zip(days, rows, strict=True)]
    a(7, built and len(days) == 85 and days[0] == -135 and days[23] == 14 and days[84] == 274 and max(g for i, g in enumerate(gaps) if i != 23) < 0.008 and 0.010 < gaps[23] < 0.012 and rounds_to(abs(_bessel_wave(16.375 / 365.25) + 0.855), "0.002") and rounds_to(0.25 * 0.9856 * 0.9126 * math.pi / 180, "0.004"), says="**Answer:** 0.635, 0.009, −0.897, −0.663, 0.512, 0.928 and 0.503. His column has 0.635, 0.012, −0.897, −0.665, 0.514, 0.929 and 0.500.")

    # 8 the top and the bottom of the column
    a(8, rounds_to(0.9126 * 1.0167, "0.928") and rounds_to(0.9126 * 0.9833, "0.897") and rounds_to(0.929 / 0.897, "1.036") and rounds_to(1.0167 / 0.9833, "1.034") and rounds_to((0.929 + 0.897) / 2, "0.913") and min(row[2] for row in rows) == -0.897 and [row[2] for row in rows[19:21]] == [-0.897, -0.897], says="**Answer:** (a) The Earth's distance from the Sun, which is a factor of the wave. (b) 0.928 and 0.897 by the wave, against his 0.929 and 0.897.")

    # 9 sixteen nights with a pencil
    win, summ = rows[18:26], rows[43:51]
    a(9, [r[0] for r in win] == [0.321, 0.233, 0.306, 0.168, 0.226, 0.175, 0.485, 0.112] and [r[0] for r in summ] == [0.658, 0.886, 0.940, 1.111, 1.132, 1.168, 0.790, 0.778] and close(sum(r[0] for r in win), 2.026) and close(sum(r[2] for r in win), -6.884) and close(sum(r[0] for r in summ), 7.463) and close(sum(r[2] for r in summ), 7.407) and _all(((2.026 / 8, "0.2533"), (-6.884 / 8, "-0.8605"), (7.463 / 8, "0.9329"), (7.407 / 8, "0.9259"), (sum(r[1] for r in win) / 8, "0.014"), (sum(r[1] for r in summ) / 8, "0.493"), (0.6796 / 1.7864, "0.380"), (0.0543 * 0.479, "0.0260"), (0.7056 / 1.7864, "0.395"), (0.1327 / math.sqrt(8), "0.0469"), (math.hypot(0.0469, 0.0469), "0.0663"), (0.0663 / 1.7864, "0.037"), (0.395 * 1.7864, "0.7056"))) and close(0.9329 - 0.2533, 0.6796) and close(0.9259 + 0.8605, 1.7864) and close(0.493 - 0.014, 0.479) and close(0.6796 + 0.0260, 0.7056) and max(r[0] for r in win) < min(r[0] for r in summ) and abs(0.380 - 0.3690) < 0.0283 and abs(0.395 - 0.3690) < 0.0283, says="**Answer:** (a) All eight summer distances are larger than all eight winter distances. (b) Winter: 461.2533 and −0.8605. Summer: 461.9329 and 0.9259. (c) p = 0.380. (d) p = 0.395. (e) Yes: both are within one mean error of 0.3690.")

    # 10 the mean errors
    a(10, _all(((math.sqrt(1.4448 / 85), "0.1304"), (math.sqrt(1.4448 / 84), "0.1311"), (math.sqrt(1.4448 / 83), "0.1319"), (math.sqrt(1.4448 / 82), "0.1327"), (1.4448 / 82, "0.017620"), (2.4469 / 95, "0.025757"), (math.sqrt(2.4469 / 95), "0.1605"), (4.4487 / 1.4448, "3.08"), ((4.4487 - 1.4448) / 4.4487, "0.675"), (0.0202 / 0.3136, "0.0644"), (1 / 15, "0.0667"), (0.3136 / 0.0202, "15.5"))) and 85 - 3 == 82 and 98 - 3 == 95, says="**Answer:** (a) 82 for star a and 95 for star b, the number of nights less 3. (b) Three numbers were fitted, and each uses up one observation. (c) By 3.08. The wave explains 67.5% of the sum. (d) 0.0644, a little less than 1/15.")

    # 11 star a against star b
    w1, w2 = 1 / 0.0283**2, 1 / 0.0278**2
    a(11, close(0.3690 - 0.2605, 0.1085) and _all(((0.0283**2, "0.000801"), (0.0278**2, "0.000773"), (math.sqrt(0.001574), "0.0397"), (0.1085 / 0.0397, "2.7"), (w1, "1248.6"), (w2, "1293.9"), (1248.6 * 0.3690, "460.73"), (1293.9 * 0.2605, "337.06"), ((460.73 + 337.06) / 2542.5, "0.3138"), (1 / math.sqrt(2542.5), "0.0198"))) and close(0.000801 + 0.000773, 0.001574) and close(1248.6 + 1293.9, 2542.5) and close((0.3690 + 0.2605) / 2, 0.31475) and abs(0.3138 - 0.3136) < 0.00021 and abs(0.0198 - 0.0202) < 0.00041 and 100 < 1 / math.erfc(2.7 / math.sqrt(2)) < 200, says="**Answer:** (a) 0.1085 ± 0.0397, which is 2.7 mean errors. (b) A parallax of star b, or chance. He does not decide, and assumes equal values. (c) 0.3138 ± 0.0198, against his 0.3136 ± 0.0202.")

    # 12 the speed of the star
    a(12, _all(((5.123 / 0.3136, "16.34"), (16.34 * 149.6e6 / year, "77.5"), (2 * math.pi * 149.6e6 / year, "29.8"), (77.5 / 29.8, "2.6"), (77.5 / 299792 * 1e4, "2.585"), (2.585e-4 * 206265, "53.3"), (year / 493.2, "63985"), (16.34 / 63985 * 206265, "52.7"), (29.8 / 299792 * 206265, "20.5"), (2.6 * 20.5, "53.3"))), says="**Answer:** (a) 16.34 AU a year, a lower limit because only the motion across the line of sight shows. (b) 77.5 km/s, which is 2.6 times the Earth's 29.8 km/s. (c) 53.3″, or 52.7″ with the light time of his day.")

    # 13 the mass of the pair
    a(13, close(360 / (2 / 3), 540) and _all(((15 / 0.3136, "47.83"), (47.83**3, "109421"), (109421 / 291600, "0.375"), (109421 / 490000, "0.223"), (20 / 0.3136, "63.78"), (63.78**3, "259450"), (259450 / 291600, "0.890"), (658503 / 490000, "1.34"), (5.20**3, "140.6"), (11.86**2, "140.7"), (140.6 / 140.7, "1.00"))) and 540**2 == 291600 and 700**2 == 490000 and 87**3 == 658503 and 109421 / 291600 < 0.5, says="**Answer:** (a) 360° divided by ⅔° a year. (b) 47.83 AU. (c) 0.375 Sun masses. (d) No. A larger T lowers the mass (0.223) and a larger axis raises it (0.890), so two lower limits bound nothing.")

    # 14 Bessel against Gaia
    a(14, _all(((206265 / 0.28615, "720828"), (720828 / 63241, "11.40"), (657700 / 63241, "10.40"), (0.3136 / 0.28615, "1.096"), ((0.3136 - 0.28615) / 0.0202, "1.36"), ((0.3690 - 0.28615) / 0.0283, "2.93"), ((0.2605 - 0.28615) / 0.0278, "-0.92"), (0.3483 / 0.28615, "1.217"), (0.06215 / 0.0533, "1.17"), (11.40 / 10.40, "1.096"))) and close(0.3483 - 0.28615, 0.06215) and 0.085 < 1 - 1 / 1.096 < 0.09 and 250 < 1 / math.erfc(2.93 / math.sqrt(2)) < 350 and 0.30 < math.erfc(1 / math.sqrt(2)) < 0.34 and 300 < 0.0202 / 0.00006 < 400, says="**Answer:** (a) 720,828 AU or 11.40 light years. He put the star 9% too near. (b) 1.36, 2.93 and −0.92 mean errors. (c) No: 0.3483″ is 22% too large, because the error was not one of chance. (d) k = 1.17.")

    # 15 the toy encoding
    def pe(pos, size=8):
        out = []
        for i in range(size // 2):
            angle = pos / 10000 ** (2 * i / size)
            out += [math.sin(angle), math.cos(angle)]
        return out

    shown = {0: "0 1 0 1 0 1 0 1", 1: "0.8415 0.5403 0.0998 0.9950 0.0100 1.0000 0.0010 1.0000", 10: "-0.5440 -0.8391 0.8415 0.5403 0.0998 0.9950 0.0100 1.0000"}
    a(15, close(10000 ** 0.25, 10) and all(rounds_to(v, s) for pos, row in shown.items() for v, s in zip(pe(pos), row.split(), strict=True)) and rounds_to(sin(1), "0.0175") and rounds_to(2 * math.pi, "6.28") and rounds_to(0.5440**2, "0.2959") and rounds_to(0.8391**2, "0.7041") and close(0.2959 + 0.7041, 1), says="**Answer:** (a) 1, 0.1, 0.01 and 0.001 rad a step. (b) See the table. (c) No unit means radians, and only then is the fastest hand back after 2π = 6.28 positions. (d) pos grows without limit, and the sines and cosines stay between −1 and 1.")

    # 16 the wavelengths
    a(16, _all(((math.log(10000), "9.2103"), (9.2103 / 256, "0.035978"), (math.exp(0.035978), "1.03663"), (10000 ** (1 / 256), "1.03663"), (10000 / 1.03663, "9646.6"), (10000 ** (510 / 512), "9646.6"), (2 * math.pi * 9646.6, "60611"), (2 * math.pi * 10000, "62832"), (2 * math.pi, "6.283"), (2 * math.pi * 10, "62.83"), (2 * math.pi * 100, "628.3"), (2 * math.pi * 1000, "6283"), (100 / 6.283, "15.9"), (100 / 9646.6, "0.01037"), (math.degrees(0.01037), "0.59"), (256 * 0.035978, "9.2104"), (math.exp(9.2104) / 1000, "10.00"))), says="**Answer:** (a) $$\\lambda_i = 2\\pi \\cdot 10000^{2i/d_{\\text{model}}}$$. (b) The ratio is 1.03663. (c) From 6.283 to 60,611 positions, where the sentence says 62,832. (d) From 6.283 to 6,283, where the sentence would say 62,832. (e) 15.9 turns, and 0.59°.")

    # 17 a shift is a turn
    s1, c1, s2, c2 = 0.84147, 0.54030, 0.90930, -0.41615
    a(17, _all(((math.sin(1), "0.84147"), (math.cos(1), "0.54030"), (math.sin(2), "0.90930"), (math.cos(2), "-0.41615"), (s1 * c2, "-0.35018"), (c1 * s2, "0.49129"), (-0.35018 + 0.49129, "0.1411"), (c1 * c2, "-0.22485"), (s1 * s2, "0.76515"), (-0.22485 - 0.76515, "-0.9900"), (math.sin(3), "0.1411"), (math.cos(3), "-0.9900"), (math.sin(0.5), "0.4794"), (math.sin(math.pi - 0.5), "0.4794"), (math.cos(0.5), "0.8776"), (math.cos(math.pi - 0.5), "-0.8776"), (0.1411**2, "0.0199"), (0.9900**2, "0.9801"))) and all(close(math.sin(w * (p + k)), math.sin(w * p) * math.cos(w * k) + math.cos(w * p) * math.sin(w * k)) and close(math.cos(w * (p + k)), math.cos(w * p) * math.cos(w * k) - math.sin(w * p) * math.sin(w * k)) for w in (1, 0.1, 0.001) for p in (0, 1, 7) for k in (1, 2, 50)), says="**Answer:** (a) The new sine is s cos ωk + c sin ωk, and the new cosine is c cos ωk − s sin ωk. (b) 0.1411 and −0.9900, which are sin 3 and cos 3. (c) It turns each hand by the angle ω k. (d) No: the sine alone does not fix the hand, because two angles share it.")

    # 18 the dot product of two positions
    def dot(u, v):
        return sum(x * y for x, y in zip(u, v, strict=True))

    def share(k, size=512):
        return dot(pe(7, size), pe(7 + k, size)) / (size // 2)

    toy = {1: ("0.5403 0.9950 1.0000 1.0000", "3.535", "27.9"), 2: ("-0.4161 0.9801 0.9998 1.0000", "2.564", "50.1"), 3: ("-0.9900 0.9553 0.9996 1.0000", "1.965", "60.6")}
    toy_ok = all(all(rounds_to(math.cos(k * 10**-i), s) for i, s in enumerate(cs.split())) and rounds_to(dot(pe(5), pe(5 + k)), total) and rounds_to(math.degrees(math.acos(dot(pe(5), pe(5 + k)) / 4)), angle) for k, (cs, total, angle) in toy.items())
    big = {1: "0.9731", 2: "0.9052", 3: "0.8271", 5: "0.7406", 10: "0.6789", 20: "0.6155", 50: "0.5121", 100: "0.4373"}
    falls = [share(k) for k in range(46)]
    a(18, toy_ok and _all(((dot(pe(0), pe(4)), "2.267"), (dot(pe(0), pe(5)), "3.160"), (dot(pe(0), pe(6)), "3.784"), (dot(pe(0), pe(7)), "3.516"), (math.cos(6), "0.9602"), (math.degrees(math.acos(0.884)), "27.9"), (math.degrees(math.acos(0.641)), "50.1"), (math.degrees(math.acos(0.491)), "60.6"), (3.535 / 4, "0.884"), (2.564 / 4, "0.641"), (1.965 / 4, "0.491"))) and all(rounds_to(share(k), s) for k, s in big.items()) and close(dot(pe(9), pe(9)), 4) and close(dot(pe(9, 512), pe(9, 512)), 256) and all(falls[k] < falls[k - 1] for k in range(1, 44)) and falls[44] > falls[43] and close(share(3), dot(pe(300, 512), pe(303, 512)) / 256) and dot(pe(0), pe(6)) > dot(pe(0), pe(1)), says="**Answer:** (a) cos ωk for one clock, and the sum of cos ωᵢk over all clocks for the encodings. (b) The root of half the dimension: 2 and 16. (c) 3.535, 2.564 and 1.965, with the angles 27.9°, 50.1° and 60.6°. (d) The dot product rises again, to 3.784, because the fastest clock has nearly made a full turn.")

    # 19 slow hands and chords
    chords = [2 - 2 * math.cos(10**-i) for i in range(4)]
    a(19, _all(((math.sqrt(0.06), "0.245"), (1 - 0.245**2 / 2, "0.970"), (0.245 * 9646.6, "2363"), (chords[0], "0.9194"), (chords[1], "0.009992"), (chords[2], "0.0001"), (chords[3], "0.000001"), (0.9194 + 0.009992 + 0.0001 + 0.000001, "0.9295"), (math.sqrt(0.9295), "0.964"), (math.sqrt(0.9194), "0.959"), (share(1), "0.97306"), (1 - 0.97306, "0.02694"), (512 * 0.02694, "13.79"), (math.sqrt(13.79), "3.71"), (math.degrees(math.acos(0.97306)), "13.3"), (math.sin(0.245), "0.24256"), (0.24256 / 0.245, "0.990"), (math.dist(pe(4), pe(5)), "0.964"), (math.dist(pe(4, 512), pe(5, 512)), "3.71"))) and all(close(2 - 2 * math.cos(w), (2 * math.sin(w / 2)) ** 2) for w in (1, 0.1, 0.01)) and abs(math.sin(0.245) / 0.245 - 1) < 0.0101, says="**Answer:** (a) Up to position 245, and the column holds 0.001 · pos. (b) Up to position 2,363. (c) 0.964, of which the fastest clock alone gives 0.959. (d) 3.71, against a length of 16.")

    # 20 what the experiment shows
    a(20, 25.8 - 25.7 < 0.11 and close(4.92, 4.92), says="**Answer:** (a) \"since … can be represented\" marks a fact, \"we hypothesized\" a guess, and \"may allow\" a hope. (b) Whether learned positions translate worse: they do not, 25.7 against 25.8 with equal perplexity. (c) None. (d) They are defined for every position and need no training.")

    # the program and its two extra fits
    (d0, c, p), squares, errors = _bessel_fit(rows)
    (_, _), flat, _ = _bessel_fit(rows, parallax=False)
    (_, c29, p29), sq29, err29 = _bessel_fit(rows[:29])
    a("fit", len(rows) == 85 and _all(((461 + d0, "461.6091"), (c, "-0.0539"), (p, "0.3687"), (squares, "1.4435"), (math.sqrt(squares / 82), "0.1327"), (errors[2], "0.028"), (errors[1], "0.040"), (flat, "4.4432"), (p29, "0.283"), (c29, "-0.329"), (err29[2], "0.165"), (math.sqrt(sq29 / 26), "0.1544"))) and abs(errors[2] - 0.0283) < 2e-4 and abs(errors[1] - 0.0398) < 2e-4 and 5.5 < c29 / -0.054 < 6.5, says="The first 29 nights give a parallax of 0.283″ and a drift correction of −0.329″ a year, six times the −0.054 of the full table.")

    # the count behind "commonly"
    large = [r for r in rows if abs(r[2]) > 0.3]
    same = sum(1 for r in large if (r[0] - (0.6094 - 0.0543 * r[1])) * r[2] > 0)
    a("signs", len(large) == 60 and same == 57, says="on 57 of those 60 the error of his third column has the sign of the coefficient")
