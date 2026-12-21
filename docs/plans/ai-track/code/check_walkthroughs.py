"""Check the "Build it by hand" walkthroughs against the programs they describe.

For every file in ../build-by-hand/:
  1. each Python fragment must be a contiguous slice of the page's program
     (indentation ignored), so the walkthrough can never drift from tested code;
  2. no fragment may contain the `__main__` guard, because the site's example
     checker would then try to run a fragment as a whole program;
  3. the output shown under "Check it" must be the program's real output;
  4. the walkthrough has the agreed shape: a goal sentence, at least three
     builds, a deliberate bug and exercises.

Run from this folder: python3 check_walkthroughs.py
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).parent
FENCE = re.compile(r"```(python|text)\n(.*?)\n```", re.S)


def strip(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.strip()]


def is_slice(fragment: list[str], program: list[str]) -> bool:
    n = len(fragment)
    return any(program[i:i + n] == fragment for i in range(len(program) - n + 1))


def check(path: pathlib.Path) -> list[str]:
    text = path.read_text()
    name = re.search(r"Program: `code/(\w+\.py)`", text)
    if not name:
        return [f"{path.name}: no program named"]
    program = strip((HERE / name.group(1)).read_text())
    expected = (HERE / "expected" / name.group(1).replace(".py", ".txt")).read_text().strip()
    problems, saw_output = [], False
    check_it = text.find("## Check it")
    for match in FENCE.finditer(text):
        kind, body = match.groups()
        if kind == "python":
            if "__main__" in body:
                problems.append(f"{path.name}: a fragment contains the __main__ guard")
            if not is_slice(strip(body), program):
                problems.append(f"{path.name}: fragment not found in {name.group(1)}: {strip(body)[0]!r}")
        elif check_it != -1 and match.start() > check_it and not saw_output:
            saw_output = True
            if body.strip() != expected:
                problems.append(f"{path.name}: output under 'Check it' differs from expected/{name.group(1)[:-3]}.txt")
    if not saw_output:
        problems.append(f"{path.name}: no output shown under 'Check it'")
    if len(re.findall(r"^## Build \d+: ", text, re.M)) < 3:
        problems.append(f"{path.name}: fewer than three builds")
    for needed in ("**What you will have at the end.**", "**Break it on purpose.**", "## Take it further"):
        if needed not in text:
            problems.append(f"{path.name}: missing {needed!r}")
    return problems


def main() -> int:
    files = sorted((HERE.parent / "build-by-hand").glob("*.md"))
    files = [f for f in files if f.name != "README.md"]
    problems = [p for f in files for p in check(f)]
    for p in problems:
        print(p)
    print(f"{len(files)} walkthroughs checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
