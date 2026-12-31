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
