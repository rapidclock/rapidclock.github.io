"""Figures of Stage 20, reading and reproducing papers."""

from __future__ import annotations

import math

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
