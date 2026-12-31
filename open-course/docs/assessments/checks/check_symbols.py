"""Check that the sheet and the practice exams use only the notation page's symbols.

For the equation sheet and both practice exams and keys, this script lists
every subscripted symbol written in math ($\\sigma_a$, $M_B$, $I_{\\min}$,
including those inside a larger expression such as an integral's limits)
and looks for the same symbol on the notation page
(docs/course/notation.md). Braces and spaces in the subscript are evened out,
so $I_{\\min}$ and $I_\\min$ count as one symbol.

It prints each page with the symbols the notation page does not define, and
exits non-zero if there is any.

Run from anywhere:  python check_symbols.py
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOCS = HERE.parent.parent
PAGES = [
    "assessments/equation-sheet.md",
    "assessments/exam-1-practice.md",
    "assessments/exam-1-practice-key.md",
    "assessments/exam-2-practice.md",
    "assessments/exam-2-practice-key.md",
]
# A base (a letter, or a command such as \sigma) with a subscript. The
# lookahead lets matches overlap, so x_A is found inside \int_{x_A}.
TOKEN = re.compile(
    r"(?=(\\[a-zA-Z]+|(?<![\\a-zA-Z])[A-Za-z])_(\{[^{}]*\}|\\[a-zA-Z]+|[A-Za-z0-9]))"
)
NOT_SYMBOLS = {r"\text", r"\mathrm", r"\dfrac", r"\frac", r"\displaystyle",
               r"\int", r"\sum", r"\left", r"\right", r"\sqrt", r"\lim"}


def symbols(text):
    found = set()
    for math in re.findall(r"\$\$?(.+?)\$\$?", text, re.S):
        for base, sub in TOKEN.findall(math):
            if base in NOT_SYMBOLS:
                continue
            found.add(base + "_" + sub.strip("{}").replace(" ", ""))
    return found


def main():
    defined = symbols((DOCS / "course/notation.md").read_text(encoding="utf-8"))
    bad = 0
    for page in PAGES:
        missing = sorted(symbols((DOCS / page).read_text(encoding="utf-8")) - defined)
        bad += len(missing)
        print(f"{page}: {'all defined' if not missing else 'not on the notation page: ' + ', '.join(missing)}")
    print(f"{bad} undefined symbol(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
