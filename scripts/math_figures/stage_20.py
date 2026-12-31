"""Figures of Stage 20, reading and reproducing papers."""

from __future__ import annotations

import math
import random

from . import Axes, Fig, figure


# -- 20.1 the anatomy of a paper's mathematics ----------------------------------


def _box(f, x, y, w, h, lines, colour="path", fill=True, dash=False, size=13, bold=True):
    """A box with its centre at (x, y) and one or more centred lines of text."""
    f.rect(x - w / 2, y - h / 2, w, h, colour, colour if fill else None, 1.8, dash, 6)
    for i, line in enumerate(lines):
        f.text(x, y + (i - (len(lines) - 1) / 2) * (size + 3.5), line, "ink", size, bold=bold and i == 0)


def _up(f, below, above, colour="ink", dash=False):
    """An arrow from the top of one box to the bottom of another. Each box is (x, y, w, h)."""
    (x0, y0, _, h0), (x1, y1, w1, h1) = below, above
    top, foot = y0 - h0 / 2, y1 + h1 / 2 + 3
    aim = x1 + max(-w1 * 0.36, min(w1 * 0.36, (x0 - x1) * 0.45))
    f.line(x0, top, aim, foot, colour, 1.6, dash, True)


@figure("an-pool")
def _():
    f = Fig(342, 200, "A pool seen from above, 25 metres long and 12.5 metres wide. A lifeguard stands in the middle of the lower long side. Two lines run to the far corners, each 17.7 metres long.")
    x0, y0, s = 21, 26, 12
    f.rect(x0, y0, 25 * s, 12.5 * s, "path", "path", 2.4)
    gx, gy = x0 + 12.5 * s, y0 + 12.5 * s
    for cx in (x0, x0 + 25 * s):
        f.line(gx, gy, cx, y0, "active", 1.8, True)
        f.dot(cx, y0, "active", 5)
    f.dot(gx, gy, "done", 8)
    f.text(gx - 96, y0 + 98, "17.7 m", "active", 15, bold=True)
    f.text(gx + 96, y0 + 98, "17.7 m", "active", 15, bold=True)
    f.text(gx, y0 - 13, "25 m", "ink", 14)
    f.text(gx, y0 + 18, "far corners", "ink", 13)
    f.text(gx, gy + 18, "lifeguard", "done", 14, bold=True)
    return f


@figure("an-four")
def _():
    f = Fig(342, 214, "The same pool with four lifeguards, two on each long side. Around each one lies half a circle with a radius of 9 metres. Together the four cover the whole pool.")
    x0, y0, s = 21, 28, 12
    f.rect(x0, y0, 25 * s, 12.5 * s, "path", None, 2.4)
    arcs = []
    for gx in (6.25, 18.75):
        for gy, turn in ((0, 1), (12.5, -1)):
            pts = [(gx + 9 * math.cos(math.pi * k / 90), gy + turn * 9 * math.sin(math.pi * k / 90)) for k in range(91)]
            pts = [(x0 + s * px, y0 + s * py) for px, py in pts if 0 <= px <= 25]
            arcs.append(pts)
            ends = [(x0 + s * min(25, gx + 9), y0 + s * gy), (x0 + s * max(0, gx - 9), y0 + s * gy)]
            f.poly([ends[0], *pts, ends[1]], None, "done", 0, closed=True)
    for pts in arcs:
        f.poly(pts, "done", None, 1.6)
    for gx in (6.25, 18.75):
        for gy in (0, 12.5):
            f.dot(x0 + s * gx, y0 + s * gy, "done", 8)
    f.line(x0 + 12.5 * s, y0, x0 + 12.5 * s, y0 + 12.5 * s, "muted", 1.4, True)
    f.line(x0, y0 + 6.25 * s, x0 + 25 * s, y0 + 6.25 * s, "muted", 1.4, True)
    f.line(x0 + 6.25 * s, y0, x0, y0 + 6.25 * s, "active", 2)
    f.text(x0 + 25, y0 + 20, "8.8 m", "active", 14, bold=True)
    f.text(171, y0 + 12.5 * s + 24, "four posts, 9 m each", "ink", 14)
    return f


_PAGE = {
    "claim": (118, 28, 150, 38, ["Corollary", "25 m by 12.5 m"], "done"),
    "theorem": (118, 98, 150, 38, ["Theorem", "if …, then safe"], "path"),
    "remark": (276, 28, 112, 38, ["Remark", "second accident"], "muted"),
    "l2": (194, 168, 84, 32, ["Lemma 2"], "path"),
    "l1": (92, 168, 84, 32, ["Lemma 1"], "warn"),
    "speed": (250, 98, 66, 38, ["v = 1.6", "from [1]"], "active"),
    "time": (314, 98, 50, 38, ["20 s", "[2]"], "active"),
    "straight": (62, 234, 112, 38, ["swims straight,", "same speed"], "warn"),
    "once": (180, 234, 108, 38, ["starts at", "once"], "warn"),
    "pyth": (290, 234, 96, 38, ["Pythagoras"], "active"),
}


@figure("an-map")
def _():
    f = Fig(342, 286, "A map with ten boxes. On top the corollary. Under it the theorem and the two numbers from outside. Under the theorem Lemma 1, Lemma 2 and the two assumptions. Under Lemma 2 Pythagoras. The remark stands beside them without any arrow.")
    b = _PAGE
    for low, high in (("theorem", "claim"), ("speed", "claim"), ("time", "claim"), ("l1", "theorem"), ("l2", "theorem"), ("straight", "theorem"), ("once", "theorem"), ("pyth", "l2")):
        if low == "straight":
            f.line(24, 215, 60, 120, "ink", 1.6, False, True)
        elif low == "once":
            f.line(143, 215, 134, 120, "ink", 1.6, False, True)
        elif low == "time":
            f.line(314, 79, 196, 40, "ink", 1.6, False, True)
        elif low == "speed":
            f.line(240, 79, 180, 50, "ink", 1.6, False, True)
        else:
            _up(f, b[low][:4], b[high][:4])
    for x, y, w, h, lines, colour in b.values():
        _box(f, x, y, w, h, lines, colour, dash=colour == "muted", fill=colour != "muted")
    f.text(171, 272, "ground: the boxes with no arrow coming in", "ink", 13)
    return f


@figure("an-piano")
def _():
    f = Fig(342, 236, "On top the title: lessons give more points. Under it two boxes: children with lessons had 6 points more, and a dashed box with a question mark: apart from the piano the groups are alike. Under the first box: 412 answers, one test, the calculation.")
    top, left, right = (171, 30, 250, 34), (96, 108, 160, 44), (262, 108, 144, 44)
    _up(f, left, top)
    _up(f, right, top, "warn", True)
    for x, w in ((42, 72), (120, 72), (210, 88)):
        _up(f, (x, 190, w, 38), left)
    _box(f, *top, ["lessons give more points"], "done", size=14)
    _box(f, *left, ["with lessons:", "6 points more"], "path")
    _box(f, *right, ["?  otherwise the", "groups are alike"], "warn", fill=False, dash=True)
    _box(f, 42, 190, 72, 38, ["412", "answers"], "active")
    _box(f, 120, 190, 72, 38, ["one", "test"], "active")
    _box(f, 210, 190, 92, 38, ["calculation", "± 3.7"], "path")
    return f


@figure("an-spinach")
def _():
    f = Fig(342, 268, "Two maps. On the left three texts, each with an arrow to the claim. On the right the same texts all hang on the article of 1981, which hangs on nothing. Beside it stands a lecture of 1972 with the word may.")
    f.text(82, 14, "what Signe drew", "ink", 13, bold=True)
    f.text(256, 14, "what is there", "ink", 13, bold=True)
    for dx in (0, 172):
        _box(f, 84 + dx, 48, 128, 32, ["decimal point"], "done")
        for i, name in enumerate(("1995", "web", "1981") if dx == 0 else ("1995", "web")):
            x = (30 + 54 * i if dx == 0 else 48 + 72 * i) + dx
            _up(f, (x, 122, 48, 30), (84 + dx, 48, 128, 32))
            _box(f, x, 122, 48, 30, [name], "active")
    for x in (220, 292):
        _up(f, (256, 186, 62, 30), (x, 122, 48, 30))
    _box(f, 256, 186, 62, 30, ["1981"], "active")
    f.line(256, 238, 256, 204, "warn", 1.6, True, True)
    f.text(256, 250, "nothing", "warn", 14, bold=True)
    _box(f, 84, 214, 140, 44, ["1972, a lecture:", "“may well have”"], "muted", fill=False, dash=True)
    return f


@figure("an-seven")
def _():
    f = Fig(292, 300, "Corollary 6 on top, on Theorem 5 and assumption C. Theorem 5 on Lemma 2 and Lemma 4. Lemma 2 on Lemma 1 and A, and it carries Remark 7. Lemma 4 on Lemma 3 and B. Lemma 3 on the citation 7.")
    b = {
        "Corollary 6": (190, 24, 100, 30, "done"), "Theorem 5": (150, 88, 94, 30, "path"), "(C)": (250, 88, 40, 30, "warn"),
        "Remark 7": (50, 88, 84, 30, "done"), "Lemma 2": (84, 154, 78, 30, "path"), "Lemma 4": (206, 154, 78, 30, "path"),
        "Lemma 1": (46, 220, 78, 30, "active"), "(A)": (120, 220, 40, 30, "warn"), "Lemma 3": (190, 220, 78, 30, "path"), "(B)": (262, 220, 40, 30, "warn"), "[7]": (190, 280, 40, 28, "active"),
    }
    for low, high in (("Theorem 5", "Corollary 6"), ("(C)", "Corollary 6"), ("Lemma 2", "Theorem 5"), ("Lemma 4", "Theorem 5"), ("Lemma 2", "Remark 7"), ("Lemma 1", "Lemma 2"), ("(A)", "Lemma 2"), ("Lemma 3", "Lemma 4"), ("(B)", "Lemma 4"), ("[7]", "Lemma 3")):
        _up(f, b[low][:4], b[high][:4])
    for name, (x, y, w, h, colour) in b.items():
        _box(f, x, y, w, h, [name], colour)
    return f


@figure("an-bell")
def _():
    f = Fig(292, 150, "Two boxes, bell and radio. An arrow runs from the bell to the radio and one back. From a third box, telephone, an arrow runs to the radio.")
    _box(f, 52, 46, 84, 38, ["bell"], "path", size=15)
    _box(f, 226, 46, 84, 38, ["radio"], "path", size=15)
    f.line(97, 36, 181, 36, "warn", 2, False, True)
    f.line(181, 56, 97, 56, "warn", 2, False, True)
    f.text(139, 22, "sets the clock", "warn", 13)
    f.text(139, 72, "gives the hour", "warn", 13)
    f.line(226, 112, 226, 70, "done", 2, False, True)
    _box(f, 226, 130, 104, 32, ["telephone"], "done", size=15)
    return f


@figure("an-words")
def _():
    f = Fig(342, 196, "Three words of the abstract, each with an arrow to an older paper: unconditional to Miller 1975, who needs a hypothesis; deterministic to Solovay, Strassen and Rabin, who toss coins; polynomial-time to Adleman, Pomerance and Rumely 1983, who are a little too slow.")
    rows = [("unconditional", "Miller 1975", "needs a hypothesis", "path"), ("deterministic", "Rabin and others", "toss coins", "active"), ("polynomial-time", "Adleman and others", "a little too slow", "compare")]
    for i, (word, who, why, colour) in enumerate(rows):
        y = 34 + 64 * i
        _box(f, 72, y, 134, 36, [word], colour, size=15)
        f.line(143, y, 184, y, colour, 2, False, True)
        f.text(192, y - 9, who, "ink", 14, "start", bold=True)
        f.text(192, y + 10, why, "ink", 14, "start")
    return f


@figure("an-aks")
def _():
    f = Fig(342, 400, "On top the title. Under it Theorem 4.1, the test never lies, and Theorem 5.1, it is polynomial. Theorem 4.1 stands on Lemma 2.1 and Lemma 4.9, this on 4.7 and 4.8, these on 4.5 and 4.6 and a textbook. Theorem 5.1 stands on Lemma 4.3 and this on the cited bound for the least common multiple. On the right, Theorem 5.3 with a better exponent stands on Fouvry's theorem, and a dashed box, exponent 6, on a conjecture.")
    b = {
        "title": (120, 24, 170, 32, ["PRIMES is in P"], "done"),
        "t41": (66, 94, 118, 40, ["Theorem 4.1", "never lies"], "path"),
        "t51": (194, 94, 112, 40, ["Theorem 5.1", "polynomial"], "path"),
        "t53": (292, 170, 92, 40, ["Theorem 5.3", "exponent 7.5"], "path"),
        "six": (292, 324, 92, 40, ["exponent 6", "conjecture"], "muted"),
        "l21": (40, 170, 70, 30, ["Lemma 2.1"], "path"),
        "l49": (118, 170, 70, 30, ["Lemma 4.9"], "path"),
        "l43": (200, 170, 70, 30, ["Lemma 4.3"], "path"),
        "l47": (48, 240, 70, 30, ["Lemma 4.7"], "path"),
        "l48": (126, 240, 70, 30, ["Lemma 4.8"], "path"),
        "nair": (204, 240, 70, 40, ["Lemma 3.1", "cited"], "active"),
        "l45": (142, 310, 108, 30, ["Lemmas 4.5, 4.6"], "path"),
        "book": (44, 310, 78, 40, ["finite fields", "textbook"], "active"),
        "fou": (292, 248, 92, 40, ["Lemma 5.2", "cited, deep"], "active"),
    }
    for low, high in (("t41", "title"), ("t51", "title"), ("l21", "t41"), ("l49", "t41"), ("l43", "t51"), ("l47", "l49"), ("l48", "l49"), ("nair", "l43"), ("l45", "l47"), ("l45", "l48"), ("book", "l47")):
        _up(f, b[low][:4], b[high][:4])
    _up(f, b["fou"][:4], b["t53"][:4])
    for name, (x, y, w, h, lines, colour) in b.items():
        _box(f, x, y, w, h, lines, colour, fill=colour != "muted", dash=colour == "muted", size=12)
    f.text(171, 384, "“cited”: proved somewhere else", "ink", 13)
    return f


# -- 20.2 notation you have never seen ------------------------------------------


def _throw(f, x0, base, step, start, long, colour, width=2.0, tall=0.42):
    """An arc from the beat of a throw to the beat at which the ball is thrown again."""
    r = long * step / 2
    middle = x0 + start * step + r
    height = r * 2 * tall
    f.poly([(middle - r * math.cos(math.pi * k / 40), base - height * math.sin(math.pi * k / 40)) for k in range(41)], colour, None, width)


def _beats(f, x0, base, step, many, throws=None, size=13):
    f.line(x0 - 8, base, x0 + (many - 1) * step + 8, base, "muted", 1.4)
    for k in range(many):
        f.dot(x0 + k * step, base, "ink", 2.6)
        f.text(x0 + k * step, base + 14, str(k), "muted", size - 1)
        if throws and k < len(throws):
            f.text(x0 + k * step, base + 31, str(throws[k]), "ink", size + 1, bold=True)


_BALLS = ("path", "active", "done")


@figure("nt-three")
def _():
    f = Fig(342, 150, "A line of beats from 0 to 9. From each beat an arc leads to the beat three later. The arcs belong to three balls in turn.")
    x0, base, step = 26, 92, 32
    for k in range(7):
        _throw(f, x0, base, step, k, 3, _BALLS[k % 3], 2.4)
    _beats(f, x0, base, step, 10, [3] * 7)
    f.text(x0 + 8 * step, base + 31, "throws", "muted", 13)
    f.text(x0 - 10, 36, "ball", "ink", 13, "start")
    for k in range(7):
        f.text(x0 + (k + 1.5) * step, 36, str(k % 3 + 1), _BALLS[k % 3], 14, bold=True)
    return f


@figure("nt-collide")
def _():
    f = Fig(342, 316, "Two lines of beats. Above, the throws 5, 3, 1, 5, 3, 1: their arcs end at the beats 5, 4, 3, 8, 7, 6, each at another beat. Below, the throws 4, 3, 2: all three arcs end at beat 4.")
    x0, step = 26, 36
    base = 118
    f.text(x0 - 8, 14, "531", "ink", 15, "start", True)
    for k, a in enumerate((5, 3, 1, 5, 3, 1)):
        _throw(f, x0, base, step, k, a, "done", 2.2, 0.46)
    _beats(f, x0, base, step, 9, [5, 3, 1, 5, 3, 1])
    for k in range(3, 9):
        f.dot(x0 + k * step, base, "done", 5)
    base = 256
    f.text(x0 - 8, 178, "432", "ink", 15, "start", True)
    for k, a in enumerate((4, 3, 2)):
        _throw(f, x0, base, step, k, a, "warn", 2.2, 0.46)
    _beats(f, x0, base, step, 9, [4, 3, 2])
    x = x0 + 4 * step
    f.dot(x, base, "warn", 7)
    f.text(x + 14, base - 34, "three balls at once", "warn", 14, "start", True)
    return f


@figure("nt-lanes")
def _():
    f = Fig(342, 196, "Three rows, one for each ball, over the beats 0 to 14. In each row bars of the lengths 5, 3 and 1 follow each other without a gap.")
    x0, step, many = 62, 18, 15
    a = (5, 3, 1)
    for row, first in enumerate((0, 1, 2)):
        y = 24 + row * 44
        f.text(8, y + 13, f"ball {row + 1}", "ink", 13, "start")
        at = first
        while at < many:
            long = a[at % 3]
            end = min(at + long, many)
            f.rect(x0 + at * step, y, (end - at) * step, 26, _BALLS[row], _BALLS[row], 1.8)
            if end - at == long:
                f.text(x0 + (at + long / 2) * step, y + 13, str(long), "ink", 13, bold=True)
            at += long
    for k in range(0, many + 1, 3):
        f.line(x0 + k * step, 158, x0 + k * step, 164, "muted", 1.2)
        f.text(x0 + k * step, 176, str(k), "muted", 12)
    f.text(30, 176, "beat", "muted", 12)
    return f


@figure("nt-loss")
def _():
    f = Fig(342, 262, "Five boxes, one below the other: a chance of each kind, its logarithm, only the true kind counts, the average over all photographs, and minus. Beside each stands the sign that says it.")
    rows = [
        ("p(c | x)", "the chance for each kind", "0.1, 0.1, 0.8", "path"),
        ("log", "take the logarithm", "−2.30, −2.30, −0.22", "path"),
        ("[y = c], Σ", "pick the true kind", "−0.22", "active"),
        ("E", "average over all photos", "−0.675", "path"),
        ("−", "turn the sign", "L = 0.675", "done"),
    ]
    for k, (sign, words, number, colour) in enumerate(rows):
        y = 26 + k * 52
        f.text(72, y, sign, "ink", 14, "end", True)
        f.rect(84, y - 18, 250, 36, colour, colour, 1.8, False, 6)
        f.text(209, y - 7.5, words, "ink", 13)
        f.text(209, y + 8.5, number, "ink", 13, bold=True)
        if k < 4:
            f.line(209, y + 18, 209, y + 32, "ink", 1.6, False, True)
    return f


@figure("nt-council")
def _():
    f = Fig(290, 136, "A number line of votes from 0 to 17. The sums that the five others can reach are marked: 0, 2, 4, 6, 8, 10, 12, 14 and 16, all even. At 11 there is an empty ring. A dashed line at 12 marks the majority.")
    x0, step, y = 17, 15, 78
    f.line(x0 - 6, y, x0 + 17 * step + 6, y, "muted", 1.4)
    for k in range(18):
        x = x0 + k * step
        if k % 2 == 0 and k <= 16:
            f.dot(x, y, "path", 5.5)
        else:
            f.line(x, y - 4, x, y + 4, "muted", 1.2)
        if k % 2 == 0:
            f.text(x, y + 18, str(k), "ink", 12)
    x = x0 + 11 * step
    f.circle(x, y, 7, "warn", None, 2)
    f.text(x, y - 19, "11", "warn", 13, bold=True)
    f.line(x0 + 12 * step, 34, x0 + 12 * step, y - 9, "done", 2, True)
    f.text(x0 + 12 * step, 22, "accepted from 12", "done", 13, bold=True)
    f.text(145, 122, "votes of the five others", "ink", 13)
    return f


@figure("nt-pins")
def _():
    f = Fig(342, 176, "Two bell curves around 8.00 with the same dashed limits at 7.90 and 8.10. The left one is wide and lies mostly outside the limits. The right one is narrow and lies almost wholly inside.")
    for x0, sigma, name, share in ((87, 0.2, "0.04 as variance", "62 % outside"), (257, 0.04, "0.04 as scatter", "1.2 % outside")):
        s, base, top = 190, 128, 84
        curve = [(x0 + s * d, base - top * (0.04 / sigma) ** 0.35 * math.exp(-(d**2) / 2 / sigma**2)) for d in [k / 200 - 0.4 for k in range(161)]]
        inside = [(x, y) for x, y in curve if abs(x - x0) <= s * 0.1 + 0.01]
        f.poly([(inside[0][0], base), *inside, (inside[-1][0], base)], None, "done", 0, closed=True)
        f.poly(curve, "path", None, 2.2)
        f.line(x0 - 78, base, x0 + 78, base, "muted", 1.4)
        for d in (-0.1, 0.1):
            f.line(x0 + s * d, 34, x0 + s * d, base, "active", 1.8, True)
        f.text(x0, 14, name, "ink", 14, bold=True)
        f.text(x0 - s * 0.1 - 4, base + 15, "7.90", "ink", 12, "end")
        f.text(x0 + s * 0.1 + 4, base + 15, "8.10", "ink", 12, "start")
        f.text(x0, base + 36, share, "ink", 14)
    return f


@figure("nt-swap")
def _():
    f = Fig(290, 190, "Two pictures of the same six beats. On the left throws 4 and 4 start at beats 0 and 1 and end at 4 and 5. On the right the throws 5 and 3 start at the same beats and end at 5 and 4.")
    for x0, throws, name in ((16, (4, 4), "4, 4"), (164, (5, 3), "5, 3")):
        base, step = 122, 22
        f.text(x0 + 2.5 * step, 16, name, "ink", 15, bold=True)
        for k, a in enumerate(throws):
            _throw(f, x0, base, step, k, a, ("path", "active")[k], 2.6, 0.6)
        f.line(x0 - 6, base, x0 + 5 * step + 6, base, "muted", 1.4)
        for k in range(6):
            f.dot(x0 + k * step, base, "done" if k in (4, 5) else "ink", 5 if k in (4, 5) else 2.6)
            f.text(x0 + k * step, base + 16, str(k), "muted", 12)
    f.text(145, 170, "the ends 4 and 5 stay occupied", "done", 13, bold=True)
    return f


@figure("nt-pairs")
def _():
    f = Fig(290, 176, "Twice the same triangle of six dots with j from 1 to 3 across and k from 1 to j upwards. On the left the dots are joined in columns, on the right in rows.")
    for x0, columns, name in ((40, True, "first k, then j"), (186, False, "first j, then k")):
        s, base = 34, 128
        at = lambda j, k: (x0 + (j - 1) * s, base - (k - 1) * s)  # noqa: E731, B023
        for m in (1, 2, 3):
            ends = (at(m, 1), at(m, m)) if columns else (at(m, m), at(3, m))
            (xa, ya), (xb, yb) = ends
            f.rect(min(xa, xb) - 9, min(ya, yb) - 9, abs(xa - xb) + 18, abs(ya - yb) + 18, "active", "active", 1.6, False, 9)
        for j in (1, 2, 3):
            f.text(x0 + (j - 1) * s, base + 24, str(j), "muted", 12)
            f.text(x0 - 25, base - (j - 1) * s, str(j), "muted", 12)
            for k in range(1, j + 1):
                f.dot(*at(j, k), "path", 4.5)
        f.text(x0 + 3 * s - 9, base + 24, "j", "ink", 13, bold=True)
        f.text(x0 - 25, base - 3 * s + 6, "k", "ink", 13, bold=True)
        f.text(x0 + s, base + 42, name, "ink", 13)
    return f


# -- 20.3 filling the gaps -----------------------------------------------------


def _round(cx, cy, r, degrees):
    """A point on a circle; the angle counts clockwise from straight up."""
    a = math.radians(degrees)
    return cx + r * math.sin(a), cy - r * math.cos(a)


def _foot(p, a, b):
    """The foot of the perpendicular from p to the line through a and b."""
    (ax, ay), (bx, by), (px, py) = a, b, p
    dx, dy = bx - ax, by - ay
    t = ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)
    return ax + t * dx, ay + t * dy


@figure("fg-card")
def _():
    f = Fig(342, 230, "A wheel from the front: hub circle, rim circle, and a spoke from a hole in the hub to the rim. Lines from the middle to its two ends have the lengths r and R, with the angle alpha between them. Beside it a right triangle with the legs w and d and the long side L.")
    cx, cy, R, r = 106, 110, 94, 36
    f.circle(cx, cy, R, "ink", None, 2.2)
    f.circle(cx, cy, r, "ink", None, 1.6)
    hole, end = _round(cx, cy, r, 67.5), _round(cx, cy, R, 0)
    f.line(cx, cy, *end, "muted", 1.5, True)
    f.line(cx, cy, *hole, "muted", 1.5, True)
    f.poly([_round(cx, cy, 17, 67.5 * k / 20) for k in range(21)], "active", None, 1.8)
    f.text(cx + 17, cy - 20, "α", "active", 15, bold=True)
    f.line(*hole, *end, "path", 3)
    f.dot(*hole, "path", 4)
    f.dot(*end, "path", 4)
    f.dot(cx, cy, "ink", 2.6)
    f.text(cx - 11, cy - 56, "R", "ink", 15, bold=True)
    f.text(cx + 18, cy + 5, "r", "ink", 15, bold=True)
    f.text(cx + 36, cy - 58, "d", "path", 15, bold=True)
    f.text(cx, 218, "from the front", "muted", 13)
    tall = math.dist(hole, end)
    x, y, w = 256, 60, 46
    f.line(x, y - 20, x, y + tall + 22, "muted", 1.3, True)
    f.line(x, y, x, y + tall, "path", 2)
    f.line(x, y + tall, x + w, y + tall, "active", 2)
    f.line(x + w, y + tall, x, y, "done", 3.2)
    f.poly([(x, y + tall - 9), (x + 9, y + tall - 9), (x + 9, y + tall)], "muted", None, 1.2)
    f.dot(x, y, "path", 4)
    f.dot(x + w, y + tall, "path", 4)
    f.text(x - 11, y + tall / 2, "d", "path", 15, bold=True)
    f.text(x + w / 2, y + tall + 14, "w", "active", 15, bold=True)
    f.text(x + w / 2 + 14, y + tall / 2 - 6, "L", "done", 16, bold=True)
    f.text(x + 12, 218, "true length", "muted", 13)
    return f


@figure("fg-tests")
def _():
    f = Fig(342, 164, "Three small wheels. In the first the spoke runs straight outwards and has the length R minus r. In the second it runs from the lower side of the hub through the middle to the rim, R plus r. In the third there is no hub, and the spoke has the length R.")
    cases = [("no turn", "R − r", 17, 0), ("half a turn", "R + r", 17, 180), ("no hub", "R", 0, 0)]
    for k, (name, length, r, turn) in enumerate(cases):
        cx, cy, R = 57 + k * 114, 60, 48
        f.circle(cx, cy, R, "ink", None, 1.8)
        if r:
            f.circle(cx, cy, r, "ink", None, 1.4)
        hole, end = _round(cx, cy, r, turn), _round(cx, cy, R, 0)
        f.line(*hole, *end, "path", 3)
        f.dot(*hole, "path", 4)
        f.dot(*end, "path", 4)
        if not turn and r:
            f.dot(cx, cy, "ink", 2)
        f.text(cx, 128, name, "ink", 14, bold=True)
        f.text(cx, 149, length, "path", 14)
    return f


@figure("fg-banks")
def _():
    f = Fig(342, 206, "Above, a wide jump from the box R, r, w, alpha to the box L, marked at once. Below, the same boxes with a stone d in the middle. The first short step is called law of cosines, the second Pythagoras.")
    for y in (38, 128):
        _box(f, 47, y, 82, 36, ["R, r, w, α"], "ink", False)
        _box(f, 309, y, 48, 36, ["L"], "done")
    f.line(92, 38, 282, 38, "muted", 1.8, True, True)
    f.text(187, 22, "“it follows at once”", "muted", 13)
    f.circle(196, 128, 21, "path", "path", 2)
    f.text(196, 128, "d", "ink", 17, bold=True)
    f.line(92, 128, 171, 128, "path", 2.2, False, True)
    f.line(221, 128, 282, 128, "path", 2.2, False, True)
    f.text(131, 158, "law of", "ink", 13)
    f.text(131, 174, "cosines", "ink", 13)
    f.text(251, 166, "Pythagoras", "ink", 13)
    f.text(196, 192, "the stone", "path", 13, bold=True)
    f.line(196, 182, 196, 154, "path", 1.2)
    return f


@figure("fg-mirror")
def _():
    f = Fig(342, 236, "The upper half of a wheel. From place 0 on the hub a spoke runs to place 3 on the rim, to the right. From place 1 one runs to place minus 2, to the left. The dashed line at one half stands between them, and they cross on it.")
    cx, cy, R, r, step = 171, 204, 158, 54, 22.5
    turn = lambda place: (place - 0.5) * step  # noqa: E731
    f.poly([_round(cx, cy, R, -92 + 184 * k / 60) for k in range(61)], "ink", None, 2)
    f.poly([_round(cx, cy, r, -92 + 184 * k / 60) for k in range(61)], "ink", None, 1.6)
    f.line(cx, cy, cx, 30, "active", 1.6, True)
    f.text(cx, 18, "mirror at ½", "active", 13, bold=True)
    for place in range(-3, 5):
        x, y = _round(cx, cy, R, turn(place))
        f.dot(x, y, "muted", 3)
        tx, ty = _round(cx, cy, R - 15 if place not in (3, -2) else R - 15, turn(place) + (7 if place == 3 else -7 if place == -2 else 0))
        f.text(tx, ty, str(place).replace("-", "−"), "ink", 12.5, bold=place in (3, -2))
    for place in range(-3, 5):
        x, y = _round(cx, cy, r, turn(place))
        f.dot(x, y, "muted", 2.6)
        if place in (0, 1):
            tx, ty = _round(cx, cy, r - 15, turn(place) * 1.15)
            f.text(tx, ty, str(place).replace("-", "−"), "ink", 12, bold=place in (0, 1))
    f.line(*_round(cx, cy, r, turn(0)), *_round(cx, cy, R, turn(3)), "path", 3)
    f.line(*_round(cx, cy, r, turn(1)), *_round(cx, cy, R, turn(-2)), "done", 3)
    a, b = _round(cx, cy, r, turn(0)), _round(cx, cy, R, turn(3))
    t = (cx - a[0]) / (b[0] - a[0])
    f.dot(cx, a[1] + t * (b[1] - a[1]), "warn", 5.5)
    f.dot(cx, cy, "ink", 3)
    return f


@figure("fg-wind")
def _():
    f = Fig(342, 176, "A tube of air that flows from left to right and widens. In its middle stands the wheel. The arrows in the air become shorter: v in front, the mean of v and u at the wheel, u behind.")
    top = lambda x: 24 + 40 / (1 + math.exp(-(x - 171) / 34))  # noqa: E731
    cy = 80
    xs = [14 + k * 6.28 for k in range(51)]
    f.poly([(x, cy - top(x)) for x in xs] + [(x, cy + top(x)) for x in reversed(xs)], "path", "path", 1.8, True)
    wide = top(171)
    f.line(171, cy - wide, 171, cy + wide, "active", 4.5)
    f.circle(171, cy, 5, "active", "solid-active", 1)
    for x, long in ((22, 78), (184, 52), (290, 26)):
        for dy in (-13, 13):
            f.line(x, cy + dy, x + long, cy + dy, "ink", 2, False, True)
    f.text(61, 161, "v", "ink", 15, bold=True)
    f.text(171, 161, "½(v + u)", "ink", 15, bold=True)
    f.text(303, 161, "u", "ink", 15, bold=True)
    f.text(171, 15, "the wheel", "active", 13, bold=True)
    return f


@figure("fg-line")
def _():
    f = Fig(286, 134, "Circles with the numbers 0, 1, 2, 3 in a row. Between neighbours one arrow leads to the right, marked 18, and one back, marked 20. A dashed line marks the border between 1 and 2.")
    xs = [26 + 72 * k for k in range(4)]
    for k, x in enumerate(xs):
        f.circle(x, 64, 17, "path", "path", 1.8)
        f.text(x, 64, str(k), "ink", 15, bold=True)
        if k < 3:
            f.line(x + 20, 55, x + 51, 55, "done", 2, False, True)
            f.line(x + 52, 74, x + 21, 74, "active", 2, False, True)
            f.text(x + 36, 41, "18", "done", 13, bold=True)
            f.text(x + 36, 89, "20", "active", 13, bold=True)
    f.text(xs[3] + 36, 64, "…", "ink", 18)
    f.line(134, 18, 134, 31, "warn", 1.8, True)
    f.line(134, 99, 134, 113, "warn", 1.8, True)
    f.text(134, 10, "a border", "warn", 13, bold=True)
    f.text(143, 126, "people in the shop", "muted", 13)
    return f


def _wedge(f, corners, circles, colour):
    f.poly(corners, "ink", None, 1.8, True)
    for x, y, r in circles:
        f.circle(x, y, r, colour, colour, 1.8)


@figure("fg-marble")
def _():
    f = Fig(342, 356, "Above, two equal triangles with sides of equal length: one with three touching circles, one with a large circle and two small ones in corners. Below, a long thin triangle twice: with the three touching circles, and with three circles in a row.")
    s = 150.0
    h = s * math.sqrt(3) / 2
    r = s * (math.sqrt(3) - 1) / 4
    for x0, kind in ((10, 0), (182, 1)):
        y0 = 146
        corners = [(x0, y0), (x0 + s, y0), (x0 + s / 2, y0 - h)]
        if kind == 0:
            circles = [(x0 + s / 2 - r, y0 - r, r), (x0 + s / 2 + r, y0 - r, r), (x0 + s / 2, y0 - h + 2 * r, r)]
        else:
            q = h / 3
            circles = [(x0 + s / 2, y0 - q, q)]
            circles += [(x0 + math.sqrt(3) * q / 3, y0 - q / 3, q / 3), (x0 + s - math.sqrt(3) * q / 3, y0 - q / 3, q / 3)]
        _wedge(f, corners, circles, "path" if kind == 0 else "done")
    f.text(85, 166, "72.9 per cent", "ink", 13, bold=True)
    f.text(257, 166, "73.9 per cent", "ink", 13, bold=True)
    scale = 3.0
    tall, base = 100 * scale, 20 * scale
    half = math.atan(0.1)
    for y0, kind in ((222, 0), (308, 1)):
        x0 = 20
        corners = [(x0, y0 - base / 2), (x0, y0 + base / 2), (x0 + tall, y0)]
        if kind == 0:
            r1, r2 = 8.271 * scale, 4.751 * scale
            circles = [(x0 + tall - r1 / math.sin(half), y0, r1), (x0 + r2, y0 - r2, r2), (x0 + r2, y0 + r2, r2)]
        else:
            q, circles, x = 9.0499 * scale, [], x0
            for _k in range(3):
                circles.append((x + q, y0, q))
                x, q = x + 2 * q, q * 0.8190
        _wedge(f, corners, circles, "path" if kind == 0 else "done")
        f.text(262, y0 - 26, "35.7 per cent" if kind == 0 else "54.6 per cent", "ink", 13, bold=True)
    return f


@figure("fg-field")
def _():
    f = Fig(342, 250, "A field with a right angle at the lower left. The sides are 300, 400 and 500 metres long. A dashed line from the upper corner to the middle of the lower side cuts it into two halves.")
    s, x0, y0 = 0.68, 46, 222
    c, a, b = (x0, y0), (x0 + 400 * s, y0), (x0, y0 - 300 * s)
    m = (x0 + 200 * s, y0)
    f.poly([c, m, b], "done", "done", 1, True)
    f.poly([c, a, b], "ink", None, 2.6, True)
    f.line(*b, *m, "active", 2.2, True)
    f.text(x0 - 20, y0 - 150 * s, "300", "ink", 14, bold=True)
    f.text(x0 + 212 * s, y0 - 172 * s, "500", "ink", 14, bold=True)
    f.text(x0 + 100 * s, y0 + 15, "200", "ink", 14, bold=True)
    f.text(x0 + 300 * s, y0 + 15, "200", "ink", 14, bold=True)
    f.text(x0 + 46, y0 - 36, "hedge 500", "ink", 13)
    f.text(x0 + 154, y0 - 36, "hedge 700", "ink", 13)
    return f


def _proof(f, a, b, c, p, e, g, m, spots):
    """The triangle ABC with the point P, its two feet and the middle of BC."""
    f.poly([a, b, c], "ink", None, 2.4, True)
    f.line(*a, *p, "active", 1.6, True)
    f.line(*m, *p, "active", 1.6, True)
    for q in (e, g):
        f.line(*p, *q, "done", 2)
    for q in (b, c):
        f.line(*p, *q, "muted", 1.5)
    for name, at, (dx, dy) in spots:
        f.dot(*at, "ink", 3.4)
        f.text(at[0] + dx, at[1] + dy, name, "ink", 15, bold=True)


@figure("fg-false")
def _():
    f = Fig(300, 216, "A triangle ABC with A on top. A point P is drawn inside it. From P lines lead to B and C and at right angles to the points E on AB and F on AC.")
    a, b, c, p = (136, 22), (26, 192), (276, 192), (151, 124)
    e, g = _foot(p, a, b), _foot(p, a, c)
    _proof(f, a, b, c, p, e, g, (151, 192), [("A", a, (0, -14)), ("B", b, (-12, 8)), ("C", c, (13, 8)), ("P", p, (13, 12)), ("E", e, (-13, -6)), ("F", g, (13, -8))])
    return f


@figure("fg-true")
def _():
    f = Fig(286, 290, "The true drawing for the sides 5, 8 and 6. P lies below the side BC. The foot E lies on the extension of AB beyond B, the foot F on AC.")
    s, x0, y0 = 37, 38, 206
    put = lambda x, y: (x0 + x * s, y0 - y * s)  # noqa: E731
    top = math.sqrt(25 - 0.0625)
    a, b, c, p = put(-0.25, top), put(0, 0), put(6, 0), put(3, -1.35169)
    e, g = _foot(p, a, b), _foot(p, a, c)
    f.line(*b, *e, "ink", 1.6, True)
    _proof(f, a, b, c, p, e, g, put(3, 0), [("A", a, (12, -8)), ("B", b, (-14, 0)), ("C", c, (10, 12)), ("P", p, (4, 16)), ("E", e, (-14, 4)), ("F", g, (14, -8))])
    f.text(18, (a[1] + b[1]) / 2, "5", "ink", 14, bold=True)
    f.text((a[0] + c[0]) / 2 + 14, (a[1] + c[1]) / 2 - 18, "8", "ink", 14, bold=True)
    f.text(put(1.3, 0)[0], y0 - 11, "6", "ink", 14, bold=True)
    return f


@figure("fg-hills")
def _():
    f = Fig(288, 232, "Three curves over x from minus 5 to 5. For 6 seen and 3 expected a hill with its top at 0.69. For 1 and 5 a hill with its top at minus 1.61. For 0 and 3 a curve that rises towards 0 on the left without a top.")
    x0, y0, w, h = 34, 14, 246, 176
    X = lambda x: x0 + (x + 5) / 10 * w  # noqa: E731
    Y = lambda y: y0 - y / 16 * h  # noqa: E731
    for y in (0, -5, -10, -15):
        f.line(x0, Y(y), x0 + w, Y(y), "muted", 0.7)
        f.text(x0 - 6, Y(y), str(y).replace("-", "−"), "muted", 12, "end")
    for x in (-4, -2, 0, 2, 4):
        f.line(X(x), y0 + h, X(x), y0 + h + 4, "ink", 1.2)
        f.text(X(x), y0 + h + 16, str(x).replace("-", "−"), "muted", 12)
    f.line(x0, y0 + h, x0 + w, y0 + h, "ink", 1.4)
    f.text(x0 + w - 2, y0 + h + 33, "x", "ink", 14, bold=True)
    log1 = lambda x: -math.log(1 + math.exp(-x))  # noqa: E731
    for seen, made, colour, at in ((6, 3, "path", (-2.55, -13.2)), (1, 5, "active", (1.25, -12.6)), (0, 3, "done", (-3.6, -1.6))):
        points = [(x / 20, seen * log1(x / 20) + made * log1(-x / 20)) for x in range(-100, 101)]
        points = [(X(x), Y(y)) for x, y in points if y >= -16]
        f.poly(points, colour, None, 2.6)
        f.text(X(at[0]) + (0 if seen != 6 else -26), Y(at[1]), f"{seen}, {made}", colour, 14, bold=True)
        if seen:
            x = math.log(seen / made)
            f.dot(X(x), Y(seen * log1(x) + made * log1(-x)), colour, 5)
    return f


# -- 20.4 testing a claim -------------------------------------------------------


def _marks(f, x0, x1, y, values, at, colour="ink", tall=9):
    """A number line with marks at the given values; `at` turns a value into a place."""
    f.line(x0, y, x1, y, "ink", 1.6)
    for value in values:
        f.line(at(value), y - tall, at(value), y + tall, colour, 2.2)


def _cross(f, x, y, r=6, colour="warn"):
    f.line(x - r, y - r, x + r, y + r, colour, 2.6)
    f.line(x - r, y + r, x + r, y - r, colour, 2.6)


@figure("tc-flyer")
def _():
    f = Fig(342, 178, "Three horizontal bars. The saving that the flyer claims, 14 million kilowatt hours, is four times as long as the bar for everything that the old lamps used, 3.5 million. The true saving, 2.24 million, is a little shorter than that.")
    for i, (value, colour, name) in enumerate(((14, "warn", "saved, says the flyer: 14 million kWh"), (3.52, "ink", "used by all the old lamps: 3.52 million"), (2.24, "done", "really saved: 2.24 million"))):
        y = 14 + 56 * i
        f.text(16, y, name, "ink", 13, "start", bold=True)
        f.rect(16, y + 11, 310 * value / 14, 22, colour, colour, 1.8, False, 3)
    x = 16 + 310 * 3.52 / 14
    for y in (23, 79, 135):
        f.line(x, y, x, y + 38, "muted", 1.4, True)
    f.text(x + 10, 153, "the ceiling: nobody saves more", "muted", 12.5, "start")
    return f


@figure("tc-net")
def _():
    f = Fig(342, 262, "Six boxes. At the top the lamps, 8,000 times 70 watts times 4,000 hours, and the 340,000 euros. Below them 14 million and 2.24 million kilowatt hours. Both upper boxes are joined to 2.24 million by full lines and to 14 million by crossed lines. A dashed arrow leads from each of the two amounts down to a number of households, 4,000 and 640.")
    left, right = 88, 254
    top, middle, low = 34, 132, 230
    f.line(left, top + 24, right - 14, middle - 23, "done", 2.4)
    f.line(right, top + 24, right, middle - 23, "done", 2.4)
    f.line(left - 24, top + 24, left - 24, middle - 23, "warn", 2, True)
    f.line(right - 34, top + 24, left + 18, middle - 23, "warn", 2, True)
    _cross(f, left - 24, (top + middle) / 2)
    _cross(f, left + 36, middle - 33)
    _box(f, left, top, 156, 46, ("8,000 lamps", "70 W, 4,000 hours"), "ink", False)
    _box(f, right, top, 140, 46, ("340,000 euros", "from the bill"), "ink", False)
    _box(f, left, middle, 150, 44, ("14 million kWh", "on the flyer"), "warn")
    _box(f, right, middle, 150, 44, ("2.24 million kWh", "calculated"), "done")
    for x, many, colour in ((left, "4,000 households", "warn"), (right, "640 households", "done")):
        f.line(x, middle + 23, x, low - 24, "muted", 1.8, True, True)
        f.text(x + 10, (middle + low) / 2, "child", "muted", 13, "start")
        _box(f, x, low, 150, 44, (many, "÷ 3,500 kWh"), colour, False, True)
    return f


@figure("tc-grid")
def _():
    f = Fig(342, 208, "Two pieces of a number line with marks 0.05 apart. On the upper one, from 11.00 to 11.20, a narrow band around 11.08 lies between the marks 11.05 and 11.10 and touches neither. On the lower one, from 11.70 to 11.90, the band around 11.80 has a mark in its middle.")
    for start, printed, y, colour, word in ((11.00, 11.08, 60, "warn", "printed: 11.08, no mark in its room"), (11.70, 11.80, 164, "done", "printed: 11.80, a mark in its room")):
        def at(value, start=start):
            return 31 + (value - start) * 1400
        f.text(171, y - 40, word, "ink", 13.5, bold=True)
        f.rect(at(printed - 0.005), y - 22, 14, 44, colour, colour, 1.6, False, 2)
        marks = [start + 0.05 * k for k in range(5)]
        _marks(f, 16, 326, y, marks, at, "ink", 12)
        for value in marks:
            f.text(at(value), y + 32, f"{value:.2f}", "muted", 12.5)
    return f


@figure("tc-worth")
def _():
    f = Fig(342, 158, "A hundred small squares. Ninety stand for right means, and all of them pass. Ten stand for wrong means. Eight of these are crossed out, and two are left.")
    for k in range(90):
        x, y = 14 + 14 * (k // 5), 36 + 16 * (k % 5)
        f.rect(x, y, 11, 12, "done", "done", 1.2, False, 2)
    for k in range(10):
        x, y = 294 + 17 * (k // 5), 36 + 16 * (k % 5)
        f.rect(x, y, 12, 12, "warn", "solid-warn" if k in (0, 5) else None, 1.6, False, 2)
        if k not in (0, 5):
            f.line(x, y, x + 12, y + 12, "warn", 1.5)
            f.line(x, y + 12, x + 12, y, "warn", 1.5)
    f.text(140, 18, "90 right ones", "ink", 13.5, bold=True)
    f.text(300, 18, "10 wrong", "ink", 13.5, bold=True)
    f.text(140, 136, "all of them pass", "done", 13)
    f.text(292, 132, "8 are caught,", "warn", 13)
    f.text(292, 149, "2 pass", "warn", 13)
    return f


@figure("tc-paper")
def _():
    f = Fig(342, 196, "A number line from 11.0 to 11.9 with marks every 0.05. Far to the left stands the printed mean 11.08. Further right two strips lie one above the other, one from 11.75 to 11.84 and one from 11.71 to 11.81. The marks 11.75 and 11.80 lie in both.")

    def at(value):
        return 20 + (value - 11.0) * 335
    y = 142
    for low, high, h, colour, word in ((11.749, 11.844, 44, "path", "from t"), (11.714, 11.811, 76, "active", "from 22 per cent")):
        f.rect(at(low), h, at(high) - at(low), 20, colour, colour, 1.6, False, 2)
        f.text(at(low) - 8, h + 10, word, colour, 13.5, "end", bold=True)
    for value in (11.75, 11.80):
        f.line(at(value), 40, at(value), y - 11, "done", 1.6, True)
    _marks(f, 14, 330, y, [11 + 0.05 * k for k in range(19)], at, "muted", 6)
    for value in (11.75, 11.80):
        f.dot(at(value), y, "done", 5)
    f.dot(at(11.08), y, "warn", 5)
    f.text(at(11.08) + 4, y - 40, "printed:", "warn", 13)
    f.text(at(11.08) + 4, y - 23, "11.08", "warn", 14, bold=True)
    f.text(at(11.775), 24, "11.75 and 11.80", "done", 13.5, bold=True)
    for value in (11.0, 11.2, 11.4, 11.6, 11.8):
        f.text(at(value), y + 22, f"{value:.1f}", "muted", 12.5)
    f.text(171, y + 43, "mean of the group in silence", "ink", 13)
    return f


@figure("tc-square")
def _():
    import random
    f = Fig(292, 176, "Two squares of 5 by 5 metres seen from above. In the left one 45 dots with room between them, in the right one 100 dots close together.")
    draw = random.Random(8)
    for x0, many, across, word, colour in ((8, 45, 7, "45 people", "path"), (156, 100, 10, "100 people", "warn")):
        f.rect(x0, 8, 128, 128, "ink", None, 1.8, False, 2)
        cell = 128 / across
        places = [(i, j) for i in range(across) for j in range(across)]
        if many < len(places):
            places = draw.sample(places, many)
        for i, j in places:
            shake = 0.2 if many == 45 else 0.09
            f.dot(x0 + cell * (i + 0.5 + draw.uniform(-shake, shake)), 8 + cell * (j + 0.5 + draw.uniform(-shake, shake)), colour, 4.3)
        f.text(x0 + 64, 154, word, "ink", 14, bold=True)
    return f


@figure("tc-ages")
def _():
    f = Fig(342, 218, "The number line around 22.17, three times. A band shows everything that is rounded to 22.17. The marks for 25 people and whole years are at 22.16 and 22.20, outside of the band. The mark for 24 people is at 22.167, inside. For months there are many marks, and three of them are inside.")

    def at(value):
        return 40 + (value - 22.158) * 5900
    f.rect(at(22.165), 26, at(22.175) - at(22.165), 176, "active", "active", 1.4, True, 2)
    f.text(at(22.17), 13, "22.17", "active", 14, bold=True)
    rows = (("25 people, whole years", [22.16, 22.20], "warn"), ("24 people, whole years", [532 / 24], "done"), ("25 people, months", [k / 300 for k in range(6648, 6662)], "done"))
    for i, (word, values, colour) in enumerate(rows):
        y = 60 + 58 * i
        _marks(f, 14, 328, y, values, at, colour, 10)
        f.text(328, y + 22, word, "ink", 13, "end", bold=True)
    return f


@figure("tc-room")
def _():
    f = Fig(292, 212, "Two pairs of strips. For the drive the product lies between 302 and 314 and the printed 320 stands for 315 to 325, with a small gap between them. For the tile the product lies between 1.56 and 1.82 and the printed 1.8 stands for 1.75 to 1.85, and they overlap.")
    rows = ((8, "(b) kilometres", 299, 328, (301.9, 314.2), (315, 325), "warn", "302 to 314", "315 to 325"), (112, "(d) square metres", 1.52, 1.89, (1.5625, 1.8225), (1.75, 1.85), "done", "1.56 to 1.82", "1.75 to 1.85"))
    for y, word, start, end, product, printed, colour, first, second in rows:
        def at(value, start=start, end=end):
            return 10 + 272 * (value - start) / (end - start)
        f.text(10, y + 6, word, "ink", 13.5, "start", bold=True)
        f.rect(at(product[0]), y + 20, at(product[1]) - at(product[0]), 20, "path", "path", 1.6, False, 2)
        f.rect(at(printed[0]), y + 46, at(printed[1]) - at(printed[0]), 20, colour, colour, 1.6, False, 2)
        f.text(at(sum(product) / 2), y + 31, first, "ink", 12.5)
        f.text(at(printed[0]) - 8, y + 57, "printed: " + second, "ink", 12.5, "end")
        if colour == "done":
            f.rect(at(1.75), y + 14, at(1.8225) - at(1.75), 58, "done", None, 1.8, True, 2)
    return f


@figure("tc-herodotus")
def _():
    f = Fig(292, 208, "A long bar in four blocks. From Asia by sea 0.52 million, from Asia by land 1.8 million, from Europe 0.32 million, and servants 2.64 million. The last block is as long as the other three together.")
    x, scale = 8, 276 / 5.28322
    parts = ((0.51761, "path", "Asia, at sea", "517,610"), (1.8, "active", "Asia, on land", "1,800,000"), (0.324, "compare", "Europe", "324,000"), (2.64161, "warn", "servants, assumed", "2,641,610"))
    for i, (value, colour, word, many) in enumerate(parts):
        f.rect(x, 12, value * scale, 40, colour, colour, 1.8, i == 3, 2)
        x += value * scale
        y = 76 + 25 * i
        f.rect(8, y - 7, 14, 14, colour, colour, 1.6, i == 3, 2)
        f.text(32, y, word, "ink", 13.5, "start")
        f.text(280, y, many, "ink", 13.5, "end")
    f.line(8, 166, 284, 166, "ink", 1.4)
    f.text(32, 184, "together", "ink", 13.5, "start", bold=True)
    f.text(280, 184, "5,283,220", "ink", 13.5, "end", bold=True)
    return f


@figure("tc-power")
def _():
    f = Fig(292, 226, "Power against time. A rectangle 12 minutes wide and 150 kilowatts high holds 30 kilowatt hours. A second one 23 minutes wide and 150 high holds 58, and so does one that is 12 minutes wide and 290 high.")

    def at(minutes, power):
        return 44 + minutes * 9.4, 186 - power * 0.54
    x0, y0 = at(0, 0)
    for wide, tall, colour in ((23.24, 150, "path"), (12, 290.5, "active")):
        x1, y1 = at(wide, tall)
        f.rect(x0, y1, x1 - x0, y0 - y1, colour, None, 2.2, True, 0)
    x1, y1 = at(12, 150)
    f.rect(x0, y1, x1 - x0, y0 - y1, "done", "done", 2, False, 0)
    f.text((x0 + x1) / 2, (y0 + y1) / 2, "30 kWh", "ink", 14, bold=True)
    f.text(at(17.6, 0)[0], at(0, 164)[1], "58 kWh", "path", 13.5, bold=True)
    f.text((x0 + x1) / 2, at(0, 270)[1], "58 kWh", "active", 13.5, bold=True)
    f.line(x0, y0, 282, y0, "ink", 1.8, False, True)
    f.line(x0, y0, x0, 12, "ink", 1.8, False, True)
    for m in (12, 23):
        f.text(at(m, 0)[0], y0 + 16, str(m), "ink", 13)
    f.text(290, y0 - 13, "min", "muted", 12.5, "end")
    for p in (150, 290):
        f.text(x0 - 8, at(0, p)[1], str(p), "ink", 13, "end")
    f.text(x0 - 8, 12, "kW", "muted", 13, "end")
    return f


@figure("tc-digits")
def _():
    f = Fig(342, 214, "Bars for the last digits 0 to 9 with the heights 15, 3, 5, 4, 6, 12, 4, 3, 5 and 3. The bars at 0 and at 5 are far higher than the dashed line at 6, and all the others are at the line or below it.")
    y0 = 172
    for digit, many in enumerate((15, 3, 5, 4, 6, 12, 4, 3, 5, 3)):
        x, colour = 22 + 31 * digit, "warn" if digit in (0, 5) else "path"
        f.rect(x, y0 - 9.6 * many, 21, 9.6 * many, colour, colour, 1.6, False, 1)
        f.text(x + 10.5, y0 - 9.6 * many + 12, str(many), "ink", 13)
        f.text(x + 10.5, y0 + 14, str(digit), "ink", 13, bold=True)
    f.line(14, y0, 332, y0, "ink", 1.8)
    f.line(14, y0 - 57.6, 332, y0 - 57.6, "ink", 1.6, True)
    f.text(262, y0 - 71, "6 of each", "ink", 13)
    f.text(171, y0 + 31, "last digit of the length", "muted", 13)
    return f


@figure("tc-spread")
def _():
    f = Fig(292, 212, "A half ellipse over the scale from 1 to 7, highest in the middle at 3.05. The point with mean 2.1 and standard deviation 2.9 lies above it. The point with mean 6.2 and standard deviation 1.9 lies just below it.")

    def at(m, s):
        return 34 + (m - 1) * 40, 172 - s * 44
    curve = []
    for k in range(121):
        m = 4 - 3 * math.cos(math.pi * k / 120)
        curve.append(at(m, math.sqrt(max(0, (7 - m) * (m - 1)) * 30 / 29)))
    f.poly(curve, "path", "path", 2.4, True)
    f.line(*at(0.9, 0), *at(7.3, 0), "ink", 1.8)
    f.line(*at(1, 0), *at(1, 3.4), "ink", 1.8, False, True)
    for m in range(1, 8):
        f.text(at(m, 0)[0], 188, str(m), "ink", 13)
    for s in (1, 2, 3):
        f.text(20, at(1, s)[1], str(s), "ink", 13)
        f.line(*at(0.93, s), *at(1.07, s), "ink", 1.6)
    f.text(154, 205, "mean", "muted", 13)
    f.text(44, 12, "largest SD", "muted", 13, "start")
    f.dot(*at(2.1, 2.9), "warn", 5.5)
    f.text(at(2.1, 0)[0] - 26, at(0, 2.9)[1] - 14, "2.1 and 2.9", "warn", 13, "start", bold=True)
    f.dot(*at(6.2, 1.9), "done", 5.5)
    f.text(at(6.2, 0)[0] - 8, at(0, 1.9)[1] + 16, "6.2 and 1.9", "done", 13, "end", bold=True)
    return f


@figure("tc-hours")
def _():
    f = Fig(292, 128, "Two bars. For the search 67 hours of a graphics card replace one hour of the other chip. For BERT it is 3.3 hours.")
    for i, (word, value, colour) in enumerate((("the search: 67 hours for one", 67.2, "warn"), ("BERT: 3.3 hours for one", 3.3, "path"))):
        y = 12 + 60 * i
        f.text(10, y, word, "ink", 13.5, "start", bold=True)
        f.rect(10, y + 12, 272 * value / 67.2, 24, colour, colour, 1.8, False, 2)
    return f


# -- 20.5 a derivation together --------------------------------------------------


def _shifts(seed, many, size):
    """Random plane shifts whose x and y follow the bell with the root mean square `size`."""
    dice = random.Random(seed)
    for _ in range(many):
        r, a = size * math.sqrt(-2 * math.log(1 - dice.random())), 2 * math.pi * dice.random()
        yield r * math.cos(a), r * math.sin(a)


@figure("ei-grain")
def _():
    f = Fig(342, 262, "A tangled line of forty straight pieces with a dot at each corner. It crosses itself many times and wanders from its start to an end some distance away. A bar shows the length of ten thousandths of a millimetre.")
    x = y = 0.0
    way = [(x, y)]
    for dx, dy in _shifts(10, 40, 4.63):
        x, y = x + dx, y + dy
        way.append((x, y))
    xs, ys = [p[0] for p in way], [p[1] for p in way]
    s = min(306 / (max(xs) - min(xs)), 206 / (max(ys) - min(ys)))
    left, top = 171 - s * (max(xs) + min(xs)) / 2, 118 - s * (max(ys) + min(ys)) / 2
    points = [(left + s * a, top + s * b) for a, b in way]
    f.poly(points, "path", None, 1.6)
    for a, b in points:
        f.dot(a, b, "path", 2.6)
    for (a, b), colour, word, anchor, side in ((points[0], "active", "start", "start", 10), (points[-1], "done", "end", "end", -10)):
        f.dot(a, b, colour, 5.5)
        f.text(a + side, b - 2, word, "ink", 13, anchor, bold=True)
    f.line(18, 246, 18 + 10 * s, 246, "ink", 2.4)
    f.text(18 + 10 * s + 8, 246, "0.01 mm", "ink", 13, "start")
    return f


@figure("ei-map")
def _():
    f = Fig(292, 290, "A map of five boxes. At the top paragraph 5, the root and N. It stands on paragraph 3, which gives D, and on paragraph 4, which gives the root of 2 D t. Paragraph 3 stands on paragraphs 1 and 2, the pressure, and on the law of friction. Paragraph 4 stands on the assumption of independent steps.")
    top, three, four = (142, 32, 190, 46), (80, 128, 146, 46), (222, 128, 112, 46)
    press, drag, free = (47, 246, 86, 62), (138, 246, 80, 62), (232, 246, 90, 62)
    for below, above in ((three, top), (four, top), (press, three), (drag, three), (free, four)):
        _up(f, below, above)
    _box(f, *top, ("§ 5  λ and N", "numbers"), "done")
    _box(f, *three, ("§ 3  D", "two streams cancel"), "path")
    _box(f, *four, ("§ 4  √(2Dt)", "one ball"), "path")
    _box(f, *press, ("§ 1, § 2", "a ball", "presses"), "path")
    _box(f, *drag, ("friction", "Kirchhoff"), "warn", False, True)
    _box(f, *free, ("assumed", "steps are", "independent"), "warn", False, True)
    return f


@figure("ei-press")
def _():
    f = Fig(342, 158, "Two boxes of the same size with seven balls each. On the left the balls are spread over the whole box. On the right a wall stands in the middle, and all seven balls are in the left half.")
    spots = ((0.12, 0.3), (0.3, 0.74), (0.42, 0.22), (0.55, 0.6), (0.68, 0.32), (0.8, 0.78), (0.9, 0.2))
    for x0, squeeze, word in ((14, 1.0, "the whole box"), (182, 0.5, "only the left half")):
        f.rect(x0, 14, 146, 108, "ink", None, 2)
        if squeeze < 1:
            f.rect(x0 + 73, 14, 73, 108, "muted", "muted", 1.2)
            f.line(x0 + 73, 14, x0 + 73, 122, "ink", 3)
        for a, b in spots:
            f.dot(x0 + 6 + a * (squeeze * 146 - 14), 20 + b * 96, "path", 6)
        f.text(x0 + 73, 141, word, "ink", 13)
    return f


@figure("ei-streams")
def _():
    f = Fig(342, 300, "A tall column of liquid with many balls near the bottom and few near the top. In the middle a slice is marked. An arrow points down from it for the weight, and an arrow points up for the crowd below. Beside the column a curve shows the number of balls falling towards the top.")
    x0, w, low, high = 22, 104, 280, 14
    f.rect(x0, high, w, low - high, "ink", None, 2)
    dice = random.Random(7)
    placed = []
    for _ in range(4000):
        if len(placed) == 62:
            break
        x, y = x0 + 8 + dice.random() * (w - 16), low - 8 - dice.random() * (low - high - 16)
        if dice.random() < math.exp(-(low - y) / 95) and all((x - a) ** 2 + (y - b) ** 2 > 110 for a, b in placed):
            placed.append((x, y))
    f.rect(x0, 158, w, 26, "active", "active", 1.8)
    for x, y in placed:
        f.dot(x, y, "path", 4)
    f.text(x0 + w + 10, 171, "slice", "ink", 13, "start", bold=True)
    f.line(178, 162, 178, 122, "done", 3, False, True)
    f.text(188, 138, "crowd", "ink", 13, "start")
    f.line(178, 180, 178, 220, "warn", 3, False, True)
    f.text(188, 206, "weight", "ink", 13, "start")
    f.line(246, low, 246, high, "ink", 1.6, False, True)
    f.text(256, high + 6, "x", "ink", 14, "start")
    f.line(246, low, 334, low, "ink", 1.6)
    f.poly([(246 + 80 * math.exp(-u / 95), low - u) for u in range(0, 251, 5)], "path", None, 2.6)
    f.text(308, 150, "number", "ink", 13)
    f.text(308, 166, "of balls", "ink", 13)
    return f


@figure("ei-heap")
def _():
    f = Fig(292, 330, "Four rows of bars. At the start eight balls at 0. After one throw four at minus 1 and four at 1. After two throws two, four and two. After three throws one, three, three and one.")
    rows = ({0: 8}, {-1: 4, 1: 4}, {-2: 2, 0: 4, 2: 2}, {-3: 1, -1: 3, 1: 3, 3: 1})
    for i, row in enumerate(rows):
        base = 74 + 80 * i
        f.line(34, base, 282, base, "ink", 1.6)
        f.text(16, base - 14, str(i), "muted", 15, bold=True)
        for place, many in row.items():
            x = 158 + 38 * place
            f.rect(x - 13, base - 7 * many, 26, 7 * many, "path", "path", 1.8)
            f.text(x, base - 7 * many - 10, str(many), "ink", 14, bold=True)
    for place in range(-3, 4):
        f.text(158 + 38 * place, 326 - 4, str(place).replace("-", "−"), "muted", 13)
    return f


@figure("ei-routes")
def _():
    f = Fig(342, 268, "A map with three ways up to the root of 2 D t. From the box independent steps an arrow leads to the equation of diffusion. From there one way goes over the bell and one over the growth of the mean square. A third way leads from the steps straight to the root.")
    goal, bell, grow = (166, 28, 150, 40), (62, 112, 108, 46), (178, 112, 108, 46)
    law, steps = (122, 196, 170, 40), (220, 248, 210, 34)
    _up(f, bell, goal)
    _up(f, grow, goal)
    _up(f, law, bell)
    _up(f, law, grow)
    f.line(160, 230, 146, 219, "ink", 1.6, False, True)
    f.line(284, 230, 284, 70, "done", 2.6)
    f.line(284, 71, 250, 45, "done", 2.6, False, True)
    f.text(291, 112, "add up", "ink", 13, "start", bold=True)
    _box(f, *goal, ("root of 2Dt",), "done", size=15)
    _box(f, *bell, ("the bell", "read off σ"), "path")
    _box(f, *grow, ("mean square", "2D per second"), "path")
    _box(f, *law, ("equation of diffusion",), "path")
    _box(f, *steps, ("independent steps",), "active", size=14)
    return f


@figure("ei-target")
def _():
    f = Fig(342, 342, "Nine circles around one centre and five hundred dots. The dots are dense near the centre and become rare towards the outside. A few lie beyond the last circle.")
    s = 17.6
    for j in range(1, 10):
        f.circle(171, 171, s * j, "muted", None, 1.2)
    for x, y in _shifts(500, 500, 4 * s / math.sqrt(2)):
        if abs(x) < 168 and abs(y) < 168:
            f.dot(171 + x, 171 + y, "path", 2.1)
    return f


@figure("ei-seven")
def _():
    f = Fig(292, 262, "Seven values of N with bars for their usual scatter, from 55 to 80. A solid line stands at 68.9 and a broken line at 60.2. Series 2, 4 and 7 have short bars close to the solid line. Series 3 lies at 55, far below it.")
    def at(value):
        return 40 + (value - 50) * 6
    for value in (50, 60, 70, 80, 90):
        f.line(at(value), 228, at(value), 234, "ink", 1.4)
        f.text(at(value), 246, str(value), "muted", 13)
    f.line(at(50), 228, at(90), 228, "ink", 1.6)
    f.line(at(68.9), 18, at(68.9), 228, "done", 2.2)
    f.line(at(60.2), 18, at(60.2), 228, "warn", 2.2, True)
    f.text(at(60.2), 9, "today", "ink", 12.5)
    f.text(at(68.9) + 6, 9, "mean", "ink", 12.5)
    for i, (name, value, many) in enumerate((("I", 80, 100), ("II", 69.5, 900), ("III", 55, 400), ("IV", 72.5, 1000), ("V", 78, 100), ("VI", 64, 100), ("VII", 68.8, 1500))):
        y, half = 34 + 29 * i, value / math.sqrt(many)
        f.text(16, y, name, "ink", 14, bold=True)
        f.line(at(value - half), y, at(value + half), y, "path", 3)
        for end in (value - half, value + half):
            f.line(at(end), y - 6, at(end), y + 6, "path", 2.4)
        f.dot(at(value), y, "ink", 4.6)
    return f


@figure("ei-line")
def _():
    f = Fig(292, 230, "Four points at 1, 2, 4 and 8 seconds with the mean squares 0.86, 1.53, 3.05 and 5.78. A straight line runs through them and meets the upright axis at 0.16, a little above zero.")
    x0, y0, sx, sy = 40, 196, 28, 27
    for t in (0, 2, 4, 6, 8):
        f.line(x0 + sx * t, y0, x0 + sx * t, y0 + 5, "ink", 1.4)
        f.text(x0 + sx * t, y0 + 17, str(t), "muted", 13)
    for v in (0, 2, 4, 6):
        f.line(x0 - 5, y0 - sy * v, x0, y0 - sy * v, "ink", 1.4)
        f.text(x0 - 16, y0 - sy * v, str(v), "muted", 13)
    f.line(x0, y0, x0 + 246, y0, "ink", 1.6)
    f.line(x0, y0, x0, 14, "ink", 1.6)
    f.text(x0 + 10, 16, "µm²", "ink", 13, "start")
    f.text(x0 + 240, y0 - 12, "s", "ink", 13)
    f.line(x0, y0 - sy * 0.157, x0 + sx * 8.5, y0 - sy * (0.157 + 0.703 * 8.5), "path", 2.4)
    for t, v in ((1, 0.86), (2, 1.53), (4, 3.05), (8, 5.78)):
        f.dot(x0 + sx * t, y0 - sy * v, "active", 5)
    f.dot(x0, y0 - sy * 0.157, "warn", 5)
    f.line(x0 + 92, y0 - 24, x0 + 10, y0 - 7, "warn", 1.6, False, True)
    f.text(x0 + 97, y0 - 26, "0.16 at t = 0", "ink", 13, "start", bold=True)
    return f


# -- 20.6 a result together --------------------------------------------------


def _strip(f, x, y, s, button=None):
    """The seven squares A to G; button is the place 0 to 6."""
    for k, letter in enumerate("ABCDEFG"):
        end = k in (0, 6)
        f.rect(x + k * s, y, s, s, "ink", "muted" if end else None, 1.8)
        f.text(x + (k + 0.5) * s, y + 13, letter, "ink", 13, bold=end)
    if button is not None:
        f.dot(x + (button + 0.5) * s, y + s - 16, "active", 9)


@figure("sd-strip")
def _():
    f = Fig(342, 150, "A strip of seven squares with the letters A to G. The two end squares are shaded. A button lies on D, with an arrow to each side marked one half. Below the squares B to F stands the number 0.5.")
    _strip(f, 17, 44, 44, 3)
    f.line(158, 30, 128, 30, "active", 2.4, False, True)
    f.line(184, 30, 214, 30, "active", 2.4, False, True)
    f.text(112, 30, "½", "ink", 15)
    f.text(230, 30, "½", "ink", 15)
    f.text(39, 104, "left", "ink", 13)
    f.text(303, 104, "right", "ink", 13)
    for k in range(1, 6):
        f.rect(17 + k * 44 + 5, 108, 34, 26, "path", "path", 1.4)
        f.text(17 + (k + 0.5) * 44, 121, "0.5", "ink", 13)
    return f


def _chart(f, box, xs, ys, xname, left, bottom):
    """Plain frame with ticks. xs and ys are (value, word) pairs. Returns the two maps."""
    x, y, w, h = box
    X = lambda v: x + w * (v - left[0]) / (left[1] - left[0])
    Y = lambda v: y + h - h * (v - bottom[0]) / (bottom[1] - bottom[0])
    f.rect(x, y, w, h, "ink", None, 1.6)
    for v, word in xs:
        f.line(X(v), y + h, X(v), y + h + 5, "ink", 1.4)
        f.text(X(v), y + h + 16, word, "ink", 13)
    for v, word in ys:
        f.line(x - 5, Y(v), x, Y(v), "ink", 1.4)
        f.text(x - 9, Y(v), word, "ink", 13, "end")
    if xname:
        f.text(x + w / 2, y + h + 34, xname, "ink", 14)
    return X, Y


@figure("sd-triangle")
def _():
    f = Fig(292, 186, "Two grids of four by four places with t to the right and k upwards. In both, dots stand where t is at most k. On the left lines join the dots of each column, on the right lines join the dots of each row.")
    for x0, columns in ((30, True), (176, False)):
        f.line(x0 - 6, 146, x0 + 104, 146, "ink", 1.6, False, True)
        f.line(x0 - 6, 146, x0 - 6, 26, "ink", 1.6, False, True)
        f.text(x0 + 100, 161, "t", "ink", 14)
        f.text(x0 - 16, 34, "k", "ink", 14)
        at = lambda t, k: (x0 + 14 + 23 * (t - 1), 126 - 26 * (k - 1))
        for j in range(1, 5):
            a, b = (at(j, j), at(j, 4)) if columns else (at(1, j), at(j, j))
            if a != b:
                f.line(*a, *b, "path" if columns else "done", 5)
        for t in range(1, 5):
            for k in range(1, 5):
                if t <= k:
                    f.dot(*at(t, k), "ink", 4.5)
                else:
                    f.dot(*at(t, k), "muted", 2)
        f.text(x0 + 48, 176, "visit by visit" if columns else "change by change", "ink", 13)
    return f


@figure("sd-prints")
def _():
    f = Fig(292, 148, "The strip from B to F with a bar at each of the squares D, C, E and F for the depth of the footprints at the end of the game. F has the depth 1, E 0.5, D 0.31, C 0.13, and B has none.")
    depth = (0, 0.125, 0.3125, 0.5, 1)
    for k, (letter, d) in enumerate(zip("BCDEF", depth)):
        x = 18 + 52 * k
        f.rect(x, 14, 48, 26, "ink", None, 1.6)
        f.text(x + 24, 27, letter, "ink", 14, bold=True)
        if d:
            f.rect(x + 9, 44, 30, 76 * d, "path", "path", 1.6)
        f.text(x + 24, 44 + 76 * d + 14, ("0", "0.13", "0.31", "0.5", "1")[k], "ink", 13)
    return f


@figure("sd-books")
def _():
    f = Fig(292, 246, "A chart with the squares B to F along the bottom and the chance from 0 to 1 upwards. The truth is a straight line. Bosse's five dots lie below it, at 0, 0.2, 0.33, 0.33 and 0.5. Kaija's rings start below it and lie on it at E and F.")
    X, Y = _chart(f, (36, 12, 244, 184), [(k, c) for k, c in enumerate("BCDEF", 1)], [(0, "0"), (0.5, "½"), (1, "1")], "", (0.6, 5.4), (-0.05, 1.05))
    f.line(X(0.6), Y(0.1), X(5.4), Y(0.9), "muted", 2.4)
    for i, (b, k) in enumerate(zip((0, 1 / 5, 1 / 3, 1 / 3, 1 / 2), (1 / 18, 1 / 6, 1 / 3, 2 / 3, 5 / 6)), 1):
        f.dot(X(i), Y(b), "active", 5.5)
        f.circle(X(i), Y(k), 8.5, "done", None, 2.6)
    f.text(X(4) - 14, Y(2 / 3) - 8, "truth", "ink", 13, "end")
    f.dot(70, 236, "active", 5.5)
    f.text(82, 236, "Bosse", "ink", 13, "start")
    f.circle(170, 236, 7, "done", None, 2.6)
    f.text(184, 236, "Kaija", "ink", 13, "start")
    return f


@figure("sd-printed")
def _():
    f = Fig(342, 270, "A curve with eleven points over lambda from 0 to 1. It begins at 0.114, falls to 0.105 near 0.2 and 0.3 and then rises more and more steeply to 0.203 at 1. The word at the last point is Widrow-Hoff. The label of the upright axis reads: error using best alpha.")
    X, Y = _chart(f, (62, 52, 262, 168), [(k / 5, f"{k / 5:.1f}") for k in range(6)], [(k / 50, f".{2 * k}") for k in range(5, 11)], "λ", (-0.05, 1.05), (0.09, 0.21))
    values = (0.114, 0.108, 0.105, 0.105, 0.108, 0.113, 0.120, 0.130, 0.146, 0.169, 0.203)
    points = [(X(k / 10), Y(v)) for k, v in enumerate(values)]
    f.poly(points, "path", None, 2.4)
    for a, b in points:
        f.dot(a, b, "path", 4)
    for k, word in enumerate(("ERROR", "USING", "BEST α")):
        f.text(60, 10 + 15 * k, word, "ink", 12, "end")
    f.text(X(1) - 12, Y(0.203), "Widrow-Hoff", "ink", 13, "end")
    return f


_PRINT = {
    0: (236, 203, 175, 150, 132, 119, 114, 120, 143, 188, 259, 367, 524),
    0.3: (236, 195, 166, 139, 121, 109, 105, 109, 120, 139, 163, 201, 246),
    0.8: (236, 187, 157, 146, 146, 161, 183, 211, 240, 273, 313, 367, 430),
    1: (236, 203, 221, 261, 315, 379, 455, 553, 686),
}


@figure("sd-four")
def _():
    f = Fig(342, 300, "Four curves of the mean error over alpha from 0 to 0.6. All begin at 0.236. The curve for lambda 1 falls a little and then rises steeply to 0.69 at alpha 0.4, where it ends. The other three fall to between 0.1 and 0.15 and rise later. From alpha 0.15 on the one for lambda 0.3 is the lowest.")
    X, Y = _chart(f, (40, 12, 290, 236), [(k / 10, f"{k / 10:.1f}") for k in range(7)], [(k / 10, f".{k}") for k in range(1, 8)], "α", (-0.03, 0.78), (0.05, 0.75))
    for (dial, row), colour in zip(_PRINT.items(), ("done", "path", "compare", "active")):
        points = [(X(k / 20), Y(v / 1000)) for k, v in enumerate(row)]
        f.poly(points, colour, None, 2.4)
        for a, b in points:
            f.dot(a, b, colour, 3.2)
        a, b = points[-1]
        f.text(a + 9, b, f"λ = {dial}", "ink", 13, "start")
    return f


@figure("sd-clock")
def _():
    f = Fig(292, 200, "Lines over the squares B to F: the truth is a straight slope from low to high, and the mean book begins as a level line at one half. After 5, 10 and 20 games it has turned towards the truth, but it is not there yet.")
    X, Y = _chart(f, (36, 12, 244, 164), [(k, c) for k, c in enumerate("BCDEF", 1)], [(0, "0"), (0.5, "½"), (1, "1")], "", (0.6, 5.8), (0, 1))
    b, c = 1 / 3, 1 / 6
    for game in range(21):
        if game in (0, 5, 10, 20):
            shift = (b, c, 0, -c, -b)
            points = [(X(k), Y(k / 6 + v)) for k, v in enumerate(shift, 1)]
            f.poly(points, "path", None, 1.4 + game / 16)
            f.text(X(5) + 7, points[-1][1] + 1, f"{game}", "ink", 12, "start")
        b, c = b - 0.1 * (b - c / 2), c - 0.1 * (2 * c - b)
    f.line(X(1), Y(1 / 6), X(5), Y(5 / 6), "muted", 3)
    f.text(X(4) - 6, Y(4 / 6) - 13, "truth", "ink", 13, "end")
    return f


@figure("sd-argue")
def _():
    f = Fig(292, 160, "Two marks on an upright scale, before and after the game. Before, D is at 0.5 and E at 0.7. After, D is at 0.9 and E at 0.4. The two arrows cross.")
    Y = lambda v: 132 - 200 * (v - 0.35)
    for x, word in ((82, "before"), (212, "after")):
        f.line(x, 14, x, 134, "muted", 2)
        f.text(x, 149, word, "ink", 13)
    for a, b, colour, letter in ((0.5, 0.9, "path", "D"), (0.7, 0.4, "active", "E")):
        f.line(92, Y(a), 200, Y(b), colour, 2.6, False, True)
        f.dot(82, Y(a), colour, 6)
        f.dot(212, Y(b), colour, 6)
        f.text(66, Y(a), f"{letter} {a}", "ink", 13, "end")
        f.text(226, Y(b), f"{letter} {b}", "ink", 13, "start")
    return f


# -- 20.7 a first reproduction alone -----------------------------------------
_L_LIT, _T_LIT = set("adghi"), set("abceh")


def _hill(f, x, y, s, lit, names=True, wrong=()):
    """Nine lanterns in three rows, a to i; lit ones are filled, wrong ones get a ring."""
    for k, who in enumerate("abcdefghi"):
        cx, cy = x + (k % 3) * s, y + (k // 3) * s
        if who in lit:
            f.dot(cx, cy, "path", 10)
        else:
            f.circle(cx, cy, 10, "muted", None, 1.6)
        if who in wrong:
            f.circle(cx, cy, 15, "warn", None, 2.4)
        if names:
            f.text(cx + 14, cy + 12, who, "ink", 13)


@figure("hf-hill")
def _():
    f = Fig(342, 178, "Three panels. The first shows nine lanterns in three rows; a, d, g, h and i are lit and form an L. The second shows the same nine places with a, b, c, e and h lit, a T. The third is a card for person d with the friends g and i, the foes b, c and e, and the rule: light if friends exceed foes, cover if foes exceed friends.")
    _hill(f, 16, 46, 29, _L_LIT)
    _hill(f, 120, 46, 29, _T_LIT)
    f.text(48, 142, "picture L", "ink", 14)
    f.text(152, 142, "picture T", "ink", 14)
    f.rect(212, 22, 124, 122, "ink", None, 1.8)
    f.text(274, 38, "d", "ink", 15, bold=True)
    f.text(220, 60, "friends", "ink", 13, "start")
    f.text(328, 60, "g i", "done", 14, "end", True)
    f.text(220, 80, "foes", "ink", 13, "start")
    f.text(328, 80, "b c e", "warn", 14, "end", True)
    f.line(220, 94, 328, 94, "muted", 1.4)
    f.text(220, 110, "more friends:", "ink", 12, "start")
    f.text(328, 110, "light", "ink", 12, "end")
    f.text(220, 128, "more foes:", "ink", 12, "start")
    f.text(328, 128, "dark", "ink", 12, "end")
    f.text(274, 162, "card of d", "ink", 14)
    return f


@figure("hf-groups")
def _():
    f = Fig(292, 190, "Two groups. On the left a and h joined by a full line, with a dashed line from each to f. On the right d, g and i joined by full lines, b, c and e joined by full lines, and dashed lines from each of the first three to each of the other three.")
    left = {"a": (34, 58), "h": (34, 128), "f": (102, 93)}
    right = {"d": (166, 40), "g": (150, 93), "i": (166, 146), "b": (256, 40), "c": (272, 93), "e": (256, 146)}
    f.line(*left["a"], *left["h"], "done", 4)
    for who in "ah":
        f.line(*left[who], *left["f"], "warn", 2.2, True)
    for side in ("dgi", "bce"):
        for k in range(3):
            f.line(*right[side[k]], *right[side[(k + 1) % 3]], "done", 4)
    for one in "dgi":
        for two in "bce":
            f.line(*right[one], *right[two], "warn", 1.8, True)
    for spot in (left, right):
        for who, (x, y) in spot.items():
            f.circle(x, y, 14, "ink", "path", 1.8)
            f.text(x, y, who, "ink", 15, bold=True)
    f.text(68, 178, "first group", "ink", 14)
    f.text(211, 178, "second group", "ink", 14)
    return f


@figure("hf-choice")
def _():
    f = Fig(292, 262, "At the top nine lanterns with a, d, e and h lit. Two arrows lead down. The left one, for e looking first, ends at the L. The right one, for d looking first, ends at the T.")
    _hill(f, 112, 28, 30, set("adeh"), False)
    f.text(146, 118, "a, d, e, h", "ink", 13)
    f.line(112, 122, 70, 160, "active", 2.6, False, True)
    f.line(180, 122, 222, 160, "active", 2.6, False, True)
    f.text(40, 134, "e first", "ink", 14)
    f.text(252, 134, "d first", "ink", 14)
    _hill(f, 32, 178, 30, _L_LIT, False)
    _hill(f, 200, 178, 30, _T_LIT, False)
    return f


@figure("hf-energy")
def _():
    f = Fig(292, 212, "Two staircases that begin at the middle at height 0. To the right they go down to minus 2 when d covers, minus 4 when b lights and minus 8 when c lights, the T. To the left to minus 2 when e covers, minus 4 when g lights and minus 8 when i lights, the L.")
    Y = lambda e: 26 - 17.5 * e
    for e in (0, -2, -4, -8):
        f.line(28, Y(e), 284, Y(e), "muted", 1)
        f.text(22, Y(e), str(e).replace("-", "−"), "ink", 13, "end")
    f.text(14, 10, "E", "ink", 14, bold=True)
    for sign, who in ((1, "dbc"), (-1, "egi")):
        x, e = 156, 0
        for k, (person, low) in enumerate(zip(who, (-2, -4, -8))):
            x2 = x + sign * (22 if k == 0 else 34)
            f.line(x, Y(e), x2, Y(e), "path", 3.4)
            f.line(x2, Y(e), x2, Y(low) - 1, "active", 2.6, False, True)
            f.text(x2 + sign * 10, (Y(e) + Y(low)) / 2, person, "ink", 14, bold=True)
            x, e = x2, low
        f.line(x, Y(-8), x + sign * 26, Y(-8), "path", 3.4)
        f.text(x + sign * 13, Y(-8) + 17, "T" if sign > 0 else "L", "ink", 16, bold=True)
    f.dot(156, Y(0), "ink", 5)
    return f


def _bell(x, s):
    return math.exp(-x * x / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


@figure("hf-bell")
def _():
    f = Fig(292, 214, "Three bell curves around 0 with standard deviations 14, 21 and 27. A vertical line stands at 50. To the right of it the narrow curve has no visible area, the middle one a little, the wide one clearly more.")
    X = lambda v: 146 + 1.36 * v
    Y = lambda p: 168 - 5000 * p
    f.line(6, 168, 286, 168, "ink", 1.6)
    for n, s, colour in ((5, 14.14, "done"), (10, 21.21, "path"), (15, 26.46, "warn")):
        tail = [(X(v), Y(_bell(v, s))) for v in range(50, 101, 2)]
        f.poly([(X(50), 168), *tail, (X(100), 168)], colour, colour, 1, True)
        f.poly([(X(v), Y(_bell(v, s))) for v in range(-100, 101, 2)], colour, None, 2.8)
    f.text(X(17), 34, "n = 5", "done", 14, "start", True)
    f.text(X(24), 82, "10", "path", 14, "start", True)
    f.text(X(-39), 124, "15", "warn", 14, "end", True)
    f.line(X(50), 168, X(50), 52, "ink", 2, True)
    f.text(X(50) + 6, 60, "wrong", "ink", 13, "start")
    f.text(X(50) + 6, 77, "from here", "ink", 13, "start")
    for v in (-50, 0, 50):
        f.line(X(v), 168, X(v), 174, "ink", 1.4)
        f.text(X(v), 186, str(v).replace("-", "−"), "ink", 13)
    f.text(X(100) - 4, 186, "noise", "ink", 13, "end")
    return f


@figure("hf-print")
def _():
    f = Fig(342, 300, "Two bar charts, one above the other. For ten pictures the bar at 0 is by far the highest, with small bars at 1 to 6 and from 10 upwards. For fifteen pictures the bar at 0 is about as high as that at 20 to 29, and the bar at 30 to 39 is not much lower.")
    places = {0: 0, 1: 1, 2: 2, 3: 3, 5: 5, 6: 6, "10": 9, "20": 11.4, "30": 13.8, "40": 16.2, "50": 18.6}
    X = lambda k: 40 + 15.2 * k
    panels = ((140, "n = 10", 4.3, (26.0, 3.5, 1.6, 0.8, 0.4, 0, 0.5, 1.4, 2.1, 2.5, 2.1)), (262, "n = 15", 4.3, (19.1, 3.2, 5.7, 3.2, 1.7, 1.5, 7.3, 19.2, 14.4, 3.3, 0)))
    for base, name, scale, heights in panels:
        f.line(30, base, 336, base, "ink", 1.6)
        f.line(30, base, 30, base - 116, "ink", 1.6)
        for spot, h in zip(places.values(), heights):
            if h:
                f.rect(X(spot) - 6, base - scale * h, 12, scale * h, "path", "path", 1.4)
        f.text(200, base - 98, name, "ink", 15, bold=True)
    for k in (0, 3, 6):
        f.text(X(k), 277, str(k), "ink", 13)
    for word, k in (("10–", 9), ("20–", 11.4), ("30–", 13.8), ("40–", 16.2), (">49", 18.6)):
        f.text(X(k), 277, word, "ink", 12)
    f.text(183, 293, "wrong lanterns", "ink", 13)
    f.text(24, 18, "share", "ink", 13, "start")
    return f


@figure("hf-lumps")
def _():
    f = Fig(292, 206, "Bars at 0, 1, 2, 3, 4 and 5 or more wrong commands with heights 60, 18, 10, 5, 3 and 3 per cent. Dots for independent lanterns at 40, 37, 17, 5, 1 and 0 per cent. The bar at 0 is much higher than its dot, those at 1 and 2 are lower.")
    X = lambda k: 58 + 42 * k
    Y = lambda p: 160 - 2.2 * p
    f.line(32, 160, 286, 160, "ink", 1.6)
    for p in (0, 20, 40, 60):
        f.line(27, Y(p), 32, Y(p), "ink", 1.4)
        f.text(24, Y(p), str(p), "ink", 13, "end")
    f.line(32, 160, 32, 16, "ink", 1.6)
    for k, (counted, free) in enumerate(zip((60.5, 18.0, 9.7, 5.5, 3.0, 3.4), (39.8, 36.7, 16.9, 5.2, 1.2, 0.2))):
        f.rect(X(k) - 13, Y(counted), 26, 160 - Y(counted), "path", "path", 1.5)
        f.dot(X(k), Y(free), "warn", 5)
        f.text(X(k), 176, "5+" if k == 5 else str(k), "ink", 13)
    f.text(160, 194, "wrong commands per picture", "ink", 13)
    f.text(40, 14, "per cent", "ink", 13, "start")
    f.rect(168, 34, 14, 12, "path", "path", 1.4)
    f.text(188, 40, "counted", "ink", 13, "start")
    f.dot(175, 62, "warn", 5)
    f.text(188, 62, "independent", "ink", 13, "start")
    return f


_NINE = (12, 10, 4, 8, 14, 6, 10, 2, 8)


@figure("hf-nine")
def _():
    f = Fig(292, 204, "A histogram of the 512 possible sums from minus 74 to 74, with a bell curve over it. A vertical line stands at 50. To its right only a few low bars remain, while the bell reaches a little further.")
    sums = {0: 1}
    for size in _NINE:
        new = {}
        for total, many in sums.items():
            for sign in (-1, 1):
                new[total + sign * size] = new.get(total + sign * size, 0) + many
        sums = new
    X = lambda v: 146 + 1.6 * v
    top = max(sums.values())
    Y = lambda c: 156 - 126 * c / top
    f.line(8, 156, 284, 156, "ink", 1.6)
    for total, many in sorted(sums.items()):
        colour = "warn" if total > 50 else "path"
        f.rect(X(total) - 2.6, Y(many), 5.2, 156 - Y(many), colour, colour, 1)
    f.poly([(X(v), Y(512 * 4 * _bell(v, math.sqrt(724)))) for v in range(-84, 85, 2)], "ink", None, 2.2)
    f.line(X(50), 156, X(50), 44, "ink", 2, True)
    f.text(X(50), 32, "50", "ink", 14)
    for v in (-74, 0, 74):
        f.line(X(v), 156, X(v), 162, "ink", 1.4)
        f.text(X(v), 174, str(v).replace("-", "−"), "ink", 13)
    f.text(146, 192, "sum of the nine overlaps with signs", "ink", 13)
    return f


# -- 20.8 a second reproduction alone ----------------------------------------
_SIGNS = ("--++++--", "+--++-+-", "-+-+----", "-+--++-+")


def _shaft(f, x0, y0, degrees, size, colour, width=2.4, arrow=True):
    """A line of the given length from (x0, y0), angle counted upwards."""
    a = math.radians(degrees)
    end = (x0 + size * math.cos(a), y0 - size * math.sin(a))
    f.line(x0, y0, *end, colour, width, False, arrow)
    return end


@figure("jl-climates")
def _():
    f = Fig(342, 206, "A chart over a thousand days. One temperature curve swings between about minus 3 and 25 degrees, another one between 7 and 15 degrees. A dashed line at 11.4 degrees is the average of both.")
    X, Y = _chart(f, (38, 14, 284, 142), [(0, "0"), (365, "365"), (730, "730"), (1000, "1000")], [(0, "0"), (10, "10"), (20, "20")], "day", (0, 1000), (-6, 33))
    for swing, colour in ((14, "path"), (4, "compare")):
        f.poly([(X(t), Y(11.4 + swing * math.sin(2 * math.pi * (t - 60) / 365))) for t in range(0, 1001, 8)], colour, None, 2.6)
    f.line(X(0), Y(11.4), X(1000), Y(11.4), "ink", 1.6, True)
    f.text(X(152), Y(29.2), "Solveig", "path", 14, bold=True)
    f.text(X(334), Y(18.2), "Magnus", "compare", 14, bold=True)
    return f


@figure("jl-toss")
def _():
    f = Fig(292, 214, "Two rows of eight bars. Above, the differences minus 2, 3, minus 1, 0, 5, minus 2, minus 3 and 0, with the sum 0. Below, the same differences with the signs of the first round: 2, minus 3, minus 1, 0, 5, minus 2, 3 and 0, with the sum 4.")
    gaps = (-2, 3, -1, 0, 5, -2, -3, 0)
    turned = [g if s == "+" else -g for g, s in zip(gaps, _SIGNS[0])]
    for base, row in ((60, gaps), (164, turned)):
        f.line(8, base, 226, base, "ink", 1.6)
        for k, v in enumerate(row):
            x = 14 + 27 * k
            if v:
                f.rect(x, base - max(v, 0) * 8, 17, abs(v) * 8, "ink", "done" if v > 0 else "warn", 1.4)
            f.text(x + 8.5, base - v * 8 - 11 if v >= 0 else base - v * 8 + 11, str(v).replace("-", "−"), "ink", 13)
        f.text(258, base - 8, "sum", "ink", 14)
        f.text(258, base + 12, str(sum(row)), "ink", 17, bold=True)
    return f


@figure("jl-fan")
def _():
    f = Fig(292, 214, "Three columns of sixty dots each. With 1 round the dots reach from 0 to more than four times the true value. With 10 rounds they lie between about a half and twice the true value, with 100 rounds close to it.")
    X, Y = _chart(f, (30, 12, 252, 156), [(1, "1"), (2, "10"), (3, "100")], [(0, "0"), (1, "D"), (2, "2D"), (3, "3D"), (4, "4D")], "rounds", (0.5, 3.5), (0, 4.6))
    rng = random.Random(11)
    f.line(X(0.5), Y(1), X(3.5), Y(1), "ink", 1.6, True)
    for col, rounds in ((1, 1), (2, 10), (3, 100)):
        for _k in range(60):
            v = sum(rng.gauss(0, 1) ** 2 for _j in range(rounds)) / rounds
            if v < 4.55:
                f.dot(X(col + rng.uniform(-0.26, 0.26)), Y(v), "path", 2.6)
    return f


@figure("jl-lids")
def _():
    f = Fig(292, 204, "Two charts. Left, for x from 0 to 0.9, the curve of ln(1 minus x) falls below the curve of minus x minus half x squared. Right, for x from 0 to 1.2, the curve with the cube lies above ln(1 plus x), and a dashed curve without the cube lies below it.")
    X, Y = _chart(f, (28, 26, 108, 128), [(0, "0"), (0.5, "0.5")], [(0, "0"), (-1, "−1"), (-2, "−2")], "x", (0, 0.9), (-2.3, 0.1))
    grid = [k / 40 for k in range(37)]
    f.poly([(X(x), Y(math.log(1 - x))) for x in grid if x < 0.9], "ink", None, 2.4)
    f.poly([(X(x), Y(-x - x * x / 2)) for x in grid], "path", None, 2.8)
    f.text(X(0.68), Y(-0.42), "lid", "path", 14, bold=True)
    f.text(X(0.42), Y(-1.36), "ln(1 − x)", "ink", 13)
    X, Y = _chart(f, (178, 26, 108, 128), [(0, "0"), (1, "1")], [(0, "0"), (0.5, "½"), (1, "1")], "x", (0, 1.2), (0, 1.12))
    grid = [k / 40 for k in range(49)]
    f.poly([(X(x), Y(math.log(1 + x))) for x in grid], "ink", None, 2.4)
    f.poly([(X(x), Y(x - x * x / 2 + x ** 3 / 3)) for x in grid], "path", None, 2.8)
    f.poly([(X(x), Y(x - x * x / 2)) for x in grid], "warn", None, 2.4, dash=True)
    f.text(X(0.66), Y(0.94), "lid", "path", 14, bold=True)
    f.text(X(0.86), Y(0.28), "no cube", "warn", 13)
    f.text(82, 12, "ln(1 − x)", "ink", 14)
    f.text(232, 12, "ln(1 + x)", "ink", 14)
    return f


@figure("jl-union")
def _():
    f = Fig(292, 172, "On the left a frame with four discs, three of which overlap. On the right the same four discs side by side without overlap, which fill more space.")
    f.rect(8, 14, 126, 126, "ink", None, 1.8)
    f.rect(158, 14, 126, 126, "ink", None, 1.8)
    for x, y, r in ((46, 58, 24), (68, 76, 24), (80, 50, 20), (108, 116, 15)):
        f.circle(x, y, r, "warn", "warn", 1.8)
    for x, y, r in ((187, 43, 24), (187, 101, 24), (250, 41, 20), (250, 101, 15)):
        f.circle(x, y, r, "warn", "warn", 1.8)
    f.text(71, 158, "at least one", "ink", 14)
    f.text(221, 158, "sum", "ink", 14)
    return f


@figure("jl-stage")
def _():
    f = Fig(292, 158, "Two panels. On the left an arrow points straight up and a line passes through its foot at a slant; the shadow of the arrow on the line is marked. On the right the same picture is turned so that the line lies flat.")
    for x0, y0, line, arrow in ((62, 104, 32, 90), (196, 104, 0, 58)):
        _shaft(f, x0, y0, line + 180, 44, "muted", 2, False)
        _shaft(f, x0, y0, line, 82, "muted", 2, False)
        tip = _shaft(f, x0, y0, arrow, 80, "path", 3)
        size = 80 * math.cos(math.radians(arrow - line))
        foot = (x0 + size * math.cos(math.radians(line)), y0 - size * math.sin(math.radians(line)))
        f.line(*tip, *foot, "ink", 1.4, True)
        f.line(x0, y0, *foot, "active", 6)
    f.text(72, 146, "random line", "ink", 14)
    f.text(216, 146, "random arrow", "ink", 14)
    return f


@figure("jl-best")
def _():
    f = Fig(292, 206, "The curve g of t between 0 and one half. It starts at 1, has its lowest point 0.75 at t = one sixth and rises steeply towards one half. A dashed line lies at 0.25.")
    X, Y = _chart(f, (38, 12, 244, 144), [(0, "0"), (1 / 6, "1/6"), (0.5, "½")], [(0, "0"), (0.5, "0.5"), (1, "1"), (1.5, "1.5")], "t", (0, 0.5), (0, 1.7))
    g = lambda t: 1 / ((1 - 2 * t) * (1 + 6 * t))
    f.line(X(1 / 6), Y(0), X(1 / 6), Y(0.75), "muted", 1.4, True)
    f.poly([(X(t / 200), Y(g(t / 200))) for t in range(0, 84)], "path", None, 2.8)
    f.dot(X(1 / 6), Y(0.75), "path", 5)
    f.text(X(1 / 6), Y(0.93), "0.75", "ink", 14, bold=True)
    f.line(X(0), Y(0.25), X(0.5), Y(0.25), "done", 2.2, True)
    f.text(X(0.36), Y(0.36), "truth 0.25", "done", 14)
    f.text(X(0.33), Y(1.3), "g(t)", "path", 14, bold=True)
    return f


@figure("jl-fibres")
def _():
    f = Fig(342, 132, "Eight line segments of the same length at different slopes, from almost flat to almost upright. Under each of them lies its shadow on a common ground line: long under the flat ones, short under the steep ones.")
    f.line(6, 104, 336, 104, "muted", 1.6)
    for k, h in enumerate((0.42, 0.88, 0.10, 0.66, 0.25, 0.97, 0.55, 0.76)):
        x, wide = 25 + 41.7 * k, 36 * math.sqrt(1 - h * h)
        lean = 1 if k % 2 else -1
        f.line(x - lean * wide / 2, 46 + 18 * h, x + lean * wide / 2, 46 - 18 * h, "path", 4)
        f.line(x - wide / 2, 104, x + wide / 2, 104, "active", 6)
        f.line(x - wide / 2, 52 + 18 * h if lean > 0 else 52 - 18 * h, x - wide / 2, 99, "muted", 1, True)
        f.line(x + wide / 2, 52 - 18 * h if lean > 0 else 52 + 18 * h, x + wide / 2, 99, "muted", 1, True)
    f.text(171, 122, "what the microscope sees", "ink", 14)
    return f


@figure("jl-corners")
def _():
    f = Fig(292, 214, "Share of tries in which all pairs are good, against k from 0 to 280. The curve for lists on a line climbs at once and passes one half at k = 4. The curve for lists that share nothing stays at 0 up to about 130, passes one half near 175 and is almost 1 at 274, where a dashed line marks the theorem.")
    X, Y = _chart(f, (44, 12, 238, 152), [(4, "4"), (100, "100"), (181, "181"), (274, "274")], [(0, "0"), (0.5, "½"), (1, "all")], "k", (0, 290), (0, 1.1))
    line = [(1, 0.259), (2, 0.383), (3, 0.47), (4, 0.537), (6, 0.635), (8, 0.706), (10, 0.759), (14, 0.833), (20, 0.898), (28, 0.944), (40, 0.975), (60, 0.992), (290, 1)]
    corners = [(0, 0), (120, 0.002), (130, 0.008), (140, 0.049), (150, 0.12), (160, 0.257), (170, 0.423), (181, 0.58), (190, 0.697), (200, 0.787), (210, 0.857), (225, 0.917), (240, 0.964), (255, 0.979), (274, 0.994), (290, 0.997)]
    f.line(X(274), Y(0), X(274), Y(1.1), "muted", 1.6, True)
    f.poly([(X(k), Y(v)) for k, v in line], "done", None, 2.8)
    f.poly([(X(k), Y(v)) for k, v in corners], "path", None, 2.8)
    for k, v in corners:
        if k in (120, 150, 181, 210, 274):
            f.dot(X(k), Y(v), "path", 4.4)
    f.text(X(66), Y(0.8), "on a line", "done", 14, bold=True)
    f.text(X(82), Y(0.32), "nothing shared", "path", 14, bold=True)
    return f


# -- 20.9 a third reproduction alone -----------------------------------------
def _icon(f, x, y, what, s=1.0):
    """A boat, a moon or a plum."""
    if what == "boat":
        f.poly([(x - 11 * s, y + 3 * s), (x + 11 * s, y + 3 * s), (x + 6 * s, y + 9 * s), (x - 6 * s, y + 9 * s)], "ink", "solid-path", 1.4, closed=True)
        f.poly([(x, y - 11 * s), (x, y + 1 * s), (x + 8 * s, y + 1 * s)], "ink", "path", 1.4, closed=True)
    elif what == "moon":
        outer = [(x + 10 * s * math.cos(t / 10), y + 10 * s * math.sin(t / 10)) for t in range(10, 54)]
        inner = [(x + 4 * s + 8.4 * s * math.cos(t / 10), y + 8.4 * s * math.sin(t / 10)) for t in range(52, 10, -1)]
        f.poly(outer + inner, "ink", "solid-compare", 1.4, closed=True)
    else:
        f.circle(x, y + 2 * s, 8 * s, "ink", "solid-active", 1.4)
        f.line(x, y - 6 * s, x + 4 * s, y - 12 * s, "ink", 1.8)


def _wheel(f, x, y, r, first):
    """A wheel with the pictures on it; the one given stands on top."""
    names = ("boat", "moon", "plum")
    f.circle(x, y, r, "ink", "muted", 1.8)
    for k in range(3):
        a = math.radians(90 + 120 * k)
        f.line(x, y, x + r * math.cos(a), y + r * math.sin(a), "ink", 1.4)
        b = math.radians(-90 + 120 * k)
        _icon(f, x + 0.6 * r * math.cos(b), y + 0.6 * r * math.sin(b), names[(names.index(first) + k) % 3], r / 54)
    f.poly([(x - 6, y - r - 11), (x + 6, y - r - 11), (x, y - r + 1)], "ink", "solid-warn", 1.2, closed=True)


@figure("bl-fair")
def _():
    f = Fig(342, 214, "Two tents far apart. In front of Hedda's tent a wheel has stopped at the boat, and the answer is yes. In front of Espen's tent a wheel has stopped at the moon, and the answer is no. Between the tents are 80 metres.")
    for x, name, picture, answer, side in ((66, "Hedda", "boat", "yes", 1), (276, "Espen", "moon", "no", -1)):
        f.poly([(x, 14), (x + 54, 84), (x - 54, 84)], "ink", "done", 1.8, closed=True)
        f.text(x, 66, name, "ink", 15, bold=True)
        _wheel(f, x, 156, 44, picture)
        f.text(x + side * 70, 156, answer, "ink", 17, bold=True)
    f.line(134, 72, 208, 72, "ink", 1.6, False, True)
    f.line(208, 72, 134, 72, "ink", 1.6, False, True)
    f.text(171, 58, "80 m", "ink", 15)
    return f


@figure("bl-cards")
def _():
    f = Fig(292, 158, "Eight columns with three dots each for boat, moon and plum. The first and the last column have three equal dots and the number 6 below, the other six columns have the number 2.")
    cards = [(1, 1, 1), (0, 1, 1), (1, 0, 1), (1, 1, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 0)]
    for r, name in enumerate(("boat", "moon", "plum")):
        f.text(28, 22 + 32 * r, name, "ink", 14)
    for k, c in enumerate(cards):
        x = 76 + 27 * k
        f.rect(x - 11, 6, 22, 96, "muted", None, 1.4)
        for r, v in enumerate(c):
            f.circle(x, 22 + 32 * r, 7.5, "ink", "solid-path" if v else None, 1.6)
        f.text(x, 122, str(6 if len(set(c)) == 1 else 2), "ink", 16, bold=True)
    f.text(28, 122, "equal", "ink", 14)
    f.text(170, 146, "of 6 pairs", "ink", 14)
    return f


@figure("bl-lune")
def _():
    f = Fig(292, 196, "A circle seen from the side. The arrow p points straight up, the arrow a prime leans 50 degrees to the right. A line at right angles to a prime cuts the upper half. The piece on the left, with the angle theta prime, has the result minus 1, the rest plus 1.")
    x, y, r, tilt = 141, 130, 104, 50
    at = lambda t, s=r: (x + s * math.cos(math.radians(t)), y - s * math.sin(math.radians(t)))
    f.poly([(x, y)] + [at(t) for t in range(0, 180 - tilt + 1, 2)], "ink", "done", 1.4, closed=True)
    f.poly([(x, y)] + [at(t) for t in range(180 - tilt, 181, 2)], "ink", "warn", 1.4, closed=True)
    f.line(*at(180 - tilt), *at(-tilt, 34), "ink", 1.6, True)
    f.line(x - r - 14, y, x + r + 14, y, "ink", 1.4)
    f.line(x, y, *at(90, 92), "path", 3, False, True)
    f.line(x, y, *at(90 - tilt, 92), "active", 3, False, True)
    f.text(x + 13, y - 84, "p", "path", 16, bold=True)
    f.text(*at(90 - tilt - 11, 84), "a′", "active", 16, bold=True)
    for low, high, s in ((90 - tilt, 90, 38), (180 - tilt, 180, 38)):
        f.poly([at(t, s) for t in range(low, high + 1, 2)], "ink", None, 1.6)
        f.text(*at((low + high) / 2, s + 14), "θ′", "ink", 14)
    f.text(*at(157, 82), "−1", "ink", 16, bold=True)
    f.text(*at(111, 74), "+1", "ink", 16, bold=True)
    f.text(x, 186, "seen from the side", "ink", 13)
    return f


@figure("bl-shadow")
def _():
    f = Fig(292, 212, "A disc of radius 1. On its left a crescent between the edge and half an ellipse is tinted and marked minus 1. The rest is marked plus 1. The half ellipse is half as wide as the disc.")
    x, y, r = 141, 104, 92
    edge = [(x + r * math.cos(math.radians(t)), y - r * math.sin(math.radians(t))) for t in range(90, 271, 3)]
    inner = [(x + r / 2 * math.cos(math.radians(t)), y - r * math.sin(math.radians(t))) for t in range(90, 271, 3)]
    f.circle(x, y, r, "ink", "done", 1.6)
    f.poly(edge + inner[::-1], "ink", "warn", 1.6, closed=True)
    f.dot(x, y, "path", 4)
    f.text(x + 11, y - 12, "p", "path", 16, bold=True)
    f.line(x, y, x + 0.87 * r, y, "active", 3, False, True)
    f.text(x + 48, y + 16, "a", "active", 16, bold=True)
    f.line(x, y, x - r / 2, y, "ink", 1.6, True)
    f.text(x - 23, y - 12, "cos θ", "ink", 13)
    f.text(x - 69, y, "−1", "ink", 16, bold=True)
    f.text(x + 34, y - 48, "+1", "ink", 16, bold=True)
    f.text(x, 206, "seen from above", "ink", 13)
    return f


@figure("bl-kink")
def _():
    f = Fig(292, 222, "Mean of the product against the angle from 0 to 180 degrees. A straight line and a curve both rise from minus 1 to plus 1 and meet at 90 degrees. Near 0 the curve is level. At 39.5 degrees the line lies 0.21 above the curve.")
    X, Y = _chart(f, (30, 12, 240, 164), [(0, "0°"), (90, "90°"), (180, "180°")], [(-1, "−1"), (0, "0"), (1, "1")], "angle", (0, 180), (-1.08, 1.08))
    f.line(X(0), Y(0), X(180), Y(0), "muted", 1.4)
    f.line(X(0), Y(-1), X(180), Y(1), "active", 2.6)
    f.poly([(X(t), Y(-math.cos(math.radians(t)))) for t in range(0, 181, 3)], "path", None, 2.8)
    f.line(X(39.5), Y(-0.771), X(39.5), Y(-0.561), "warn", 4)
    f.text(X(63), Y(-0.86), "0.21", "warn", 15, bold=True)
    f.text(X(24), Y(-0.38), "(10)", "active", 15, bold=True)
    f.text(X(74), Y(-0.55), "(3)", "path", 15, bold=True)
    return f


@figure("bl-steps")
def _():
    f = Fig(292, 216, "Equal results in a million pairs against the angle from 0 to 10 degrees. The dots of the quantum rule climb ever faster to 7,596. A straight line from the first step reaches only 762.")
    X, Y = _chart(f, (44, 14, 234, 158), [(0, "0°"), (5, "5°"), (10, "10°")], [(0, "0"), (4000, "4,000"), (8000, "8,000")], "angle between b and c", (0, 10.6), (0, 8400))
    rule = lambda t: 1e6 * math.sin(math.radians(t / 2)) ** 2
    f.poly([(X(t / 5), Y(rule(t / 5))) for t in range(51)], "path", None, 2.2)
    f.line(X(0), Y(0), X(10), Y(10 * rule(1)), "active", 2.6)
    for t in range(1, 11):
        f.dot(X(t), Y(rule(t)), "path", 3.6)
        f.dot(X(t), Y(t * rule(1)), "active", 3)
    f.text(X(8.4), Y(7650), "7,596", "path", 15, bold=True)
    f.text(X(8.6), Y(1700), "at most 762", "active", 14, bold=True)
    return f


@figure("bl-arrows")
def _():
    f = Fig(292, 176, "Left, three arrows from one point: a and c at a right angle, b in the middle at 45 degrees. Right, three arrows: b is 60 degrees from a and c is 60 degrees from b. A dashed arrow points opposite to b.")
    for x, y, turns, gap in ((22, 124, (0, 45, 90), "45°"), (198, 98, (0, 60, 120), "60°")):
        s = 84 if gap == "45°" else 70
        for t, name, colour in zip(turns, "abc", ("active", "path", "compare")):
            a = math.radians(t)
            f.line(x, y, x + s * math.cos(a), y - s * math.sin(a), colour, 3, False, True)
            f.text(x + (s + 11) * math.cos(a), y - (s + 11) * math.sin(a), name, colour, 16, bold=True)
        for low in turns[:2]:
            step = turns[1]
            f.poly([(x + 26 * math.cos(math.radians(low + step * k / 8)), y - 26 * math.sin(math.radians(low + step * k / 8))) for k in range(9)], "ink", None, 1.4)
            m = math.radians(low + step / 2)
            f.text(x + 44 * math.cos(m), y - 44 * math.sin(m), gap, "ink", 13)
    f.line(198, 98, 198 - 56 * 0.5, 98 + 56 * 0.866, "path", 2, True, True)
    f.text(152, 150, "−b", "path", 15)
    return f


@figure("bl-scale")
def _():
    f = Fig(292, 206, "Four bars. Bell's directions 0.104, the best three directions 0.125, four directions 0.207, and as the last one the error of the arrow as a card, 0.211. The last two are nearly equal.")
    rows = (("Bell's directions", 0.1036, "path"), ("the best three directions", 0.125, "path"), ("four directions", 0.2071, "path"), ("the arrow as a card", 0.2105, "active"))
    for k, (name, value, colour) in enumerate(rows):
        y = 14 + 48 * k
        f.text(6, y, name, "ink", 14, anchor="start")
        f.rect(6, y + 10, 1040 * value, 18, "ink", "solid-" + colour, 1.2)
        f.text(6 + 1040 * value + 24, y + 19, f"{value:.3f}".replace("0.210", "0.211") if k == 3 else f"{value:.3f}", "ink", 14, bold=True)
    return f


@figure("bl-lost")
def _():
    f = Fig(292, 214, "A table with three rows for Espen's pictures and three columns for Hedda's. Hedda's third column is blurred. On the diagonal the pictures are equal and the answers too. Of the other four fields three have different answers and one, in the third row and second column, has equal ones.")
    card = ("yes", "no", "no")
    f.text(175, 10, "Hedda's picture", "ink", 14)
    for j in range(3):
        f.text(118 + 58 * j, 30, f"{j + 1}: {card[j]}" if j < 2 else "3: blurred", "ink", 13)
    for i in range(3):
        y = 44 + 54 * i
        f.text(58, y + 26, f"{i + 1}: {card[i]}", "ink", 13)
        for j in range(3):
            x = 90 + 58 * j
            gone, equal = j == 2, card[i] == card[j]
            f.rect(x, y, 56, 52, "ink", "muted" if gone else "done" if i == j else "active" if equal else None, 1.4)
            if not gone:
                f.text(x + 28, y + 26, "equal" if equal else "not", "ink", 14, bold=i != j)
    f.text(43, 12, "Espen's", "ink", 14)
    f.text(43, 29, "picture", "ink", 14)
    return f


@figure("bl-cousins")
def _():
    f = Fig(292, 228, "Five points on a circle, numbered 1 to 5, each 144 degrees after the one before. Lines join the neighbours and form a star. A dashed line through the centre crosses four of the five lines.")
    x, y, r = 141, 118, 84
    at = [(x + r * math.cos(math.radians(90 + 144 * k)), y - r * math.sin(math.radians(90 + 144 * k))) for k in range(5)]
    f.circle(x, y, r, "muted", None, 1.4)
    c, s = math.cos(math.radians(32)), math.sin(math.radians(32))
    side = [(px - x) * s + (py - y) * c > 0 for px, py in at]
    for k in range(5):
        cut = side[k] != side[(k + 1) % 5]
        f.line(*at[k], *at[(k + 1) % 5], "path" if cut else "warn", 2.4, not cut)
    f.line(x - 118 * c, y + 118 * s, x + 118 * c, y - 118 * s, "ink", 2.2, True)
    for k, (px, py) in enumerate(at):
        f.dot(px, py, "active" if side[k] else "compare", 8)
        f.text(x + (px - x) * 1.24, y + (py - y) * 1.24, str(k + 1), "ink", 15, bold=True)
    return f
