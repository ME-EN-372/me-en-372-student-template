#!/usr/bin/env python3
"""One definition of "what is an equation" for every surface this course ships.

Why this exists: the same equation had four fates depending on where a student
met it. In a lecture deck it was typed as ordinary text runs. On Canvas it
arrived as literal `$\\sigma = M_{max} c / I$`, because the renderer in
canvas_lib.py ran plain Python-Markdown with no math extension. On the website
it did the same, because the GitBuilding theme loads no math engine. Only in a
markdown file read on GitHub did it render, and only there by luck, because
GitHub happens to support the delimiters the lab sheets already used.

The delimiters are the ones the repository already uses and GitHub already
renders, so no existing file has to change its notation:

    $ ... $      inline
    $$ ... $$    display

Currency is the trap in that choice, and it is not hypothetical: the graham
cracker lab has a materials table reading `| $3.78 | $7.56 |`, and a naive
parser reads "3.78 | " as an equation. So a dollar of money is written `\\$`,
which is ordinary markdown and what GitHub's own docs recommend for exactly
this collision. `check_currency()` finds the ones that are still bare, and
`escape_currency()` fixes them, so the convention is enforced rather than
merely documented.

Three kinds of text are never scanned for math, because a dollar inside them is
data rather than notation: fenced code blocks, inline code spans, and HTML
attribute values (`src="...$..."`).

Canvas rendering uses Canvas's own equation-image endpoint rather than MathJax
delimiters. That is deliberate. `/equation_images/<latex>` is what the Canvas
rich-content editor itself emits, it is rendered server-side to SVG, and it
therefore survives the places MathJax does not run: the mobile apps, the
"print to PDF" path, quiz-question stems, and SpeedGrader.

Self-test:
    python scripts/math_markdown.py
"""

from __future__ import annotations

import html as _html
import re
import urllib.parse

# A span is math only if it survives all of these. They exist because each one
# was violated by real text in this repository, not as defensive programming.
_CODE_FENCE = re.compile(r"^([ \t]*)(```+|~~~+)[^\n]*\n.*?^\1\2[^\n]*$",
                         re.M | re.S)
_INLINE_CODE = re.compile(r"(?<!`)(`+)(?!`).+?(?<!`)\1(?!`)", re.S)
# Code inside built HTML rather than inside markdown. The website's math pass
# runs over GitBuilding's generated pages, so a fenced block has already become
# `<pre><code>...</code></pre>` by the time it is scanned, and blanking the tags
# alone leaves `echo $HOME ... $PATH` looking exactly like an inline equation.
_HTML_CODE = re.compile(r"<(pre|code|script|style)\b[^>]*>.*?</\1\s*>", re.S | re.I)
_HTML_TAG = re.compile(r"<[^>\n]+>")

# Display math first: $$...$$ may span lines.
_DISPLAY = re.compile(r"(?<!\\)\$\$(?P<tex>.+?)(?<!\\)\$\$", re.S)
# Inline math: no whitespace just inside the delimiters, no newline within.
_INLINE = re.compile(r"(?<!\\)(?<!\$)\$(?P<tex>[^\s$][^\n$]*?[^\s$\\]|[^\s$\\])"
                     r"(?<!\\)\$(?!\$)")

# A bare dollar immediately followed by a digit, where nothing later on the
# line closes it as notation. This is what `check_currency` reports.
_CURRENCY = re.compile(r"(?<!\\)\$(?=[0-9])")
# The escape that convention puts in, which has to come back out again before
# the text is published. See `unescape_currency`.
_ESCAPED_DOLLAR = re.compile(r"\\\$")


def _blanked(text: str) -> str:
    """A copy with code and tags replaced by placeholders of equal length.

    Offsets are preserved so spans found here index straight into the original.
    """
    out = list(text)
    for pattern in (_CODE_FENCE, _INLINE_CODE, _HTML_CODE, _HTML_TAG):
        for m in pattern.finditer("".join(out)):
            for i in range(m.start(), m.end()):
                if out[i] != "\n":
                    out[i] = "\x00"
    return "".join(out)


def math_spans(text: str) -> list[tuple[int, int, str, bool]]:
    """Every math span as (start, end, latex, is_display), left to right."""
    scan = _blanked(text)
    spans: list[tuple[int, int, str, bool]] = []
    for m in _DISPLAY.finditer(scan):
        spans.append((m.start(), m.end(), text[m.start("tex"):m.end("tex")].strip(), True))
    taken = {i for s, e, _, _ in spans for i in range(s, e)}
    for m in _INLINE.finditer(scan):
        if m.start() in taken:
            continue
        spans.append((m.start(), m.end(), text[m.start("tex"):m.end("tex")].strip(), False))
    spans.sort()
    return spans


def canvas_img(latex: str, display: bool = False) -> str:
    """Canvas's own equation markup for one LaTeX string.

    Canvas double-encodes the LaTeX into the path. The `alt` text carries the
    source, which is what a screen reader announces and what survives when the
    image cannot load.
    """
    enc = urllib.parse.quote(urllib.parse.quote(latex, safe=""), safe="")
    esc = _html.escape(latex, quote=True)
    img = (f'<img class="equation_image" title="{esc}" '
           f'src="/equation_images/{enc}?scale=1" '
           f'alt="LaTeX: {esc}" data-equation-content="{esc}" />')
    return f'<p style="text-align: center;">{img}</p>' if display else img


def protect(text: str) -> tuple[str, dict[str, str]]:
    """Swap math spans for inert placeholders before a markdown pass.

    Markdown must never see the LaTeX: `M_{max} c / I` has two underscores, and
    an emphasis pass is entitled to eat them. Placeholders are alphanumeric so
    no markdown construct can match inside one.
    """
    spans = math_spans(text)
    holes: dict[str, str] = {}
    out, last = [], 0
    for i, (start, end, latex, display) in enumerate(spans):
        key = f"zZmathZ{i}Zz"
        holes[key] = canvas_img(latex, display)
        out.append(text[last:start])
        out.append(f"\n\n{key}\n\n" if display else key)
        last = end
    out.append(text[last:])
    return "".join(out), holes


def restore(html: str, holes: dict[str, str]) -> str:
    for key, img in holes.items():
        html = html.replace(f"<p>{key}</p>", img).replace(key, img)
    return html


def to_canvas_html(text: str, render) -> str:
    """Render markdown to Canvas HTML with equations turned into equation images.

    `render` is the caller's markdown function, so this adds math to an existing
    pipeline instead of replacing it.
    """
    protected, holes = protect(text)
    return restore(render(unescape_currency(protected)), holes)


def html_fragment(text: str) -> str:
    """Turn the math spans of an already-HTML fragment into equation images.

    `to_canvas_html` exists for markdown that still has to be rendered. Canvas
    quiz questions are not that: the question bank in canvas-sync-config.json
    holds HTML fragments that are pushed verbatim, so they never met a markdown
    pass and their mathematics stayed typed. Recheck row G-01, on a check-in
    quiz reading `tau_max = 16T/(pi d cubed)`.

    Everything the span parser already knows applies here: `<code>` and `<pre>`
    are skipped, and a bare currency dollar is not math.
    """
    spans = math_spans(text)
    out, last = [], 0
    for start, end, latex, display in spans:
        out.append(text[last:start])
        out.append(canvas_img(latex, display))
        last = end
    out.append(text[last:])
    return unescape_currency("".join(out))


def check_currency(text: str) -> list[tuple[int, str]]:
    """Bare currency dollars, as (line number, line). These need `\\$`."""
    scan = _blanked(text)
    # A dollar that our own parser already claimed as math is not currency.
    claimed = {i for s, e, _, _ in math_spans(text) for i in range(s, e)}
    hits = []
    for m in _CURRENCY.finditer(scan):
        if m.start() in claimed:
            continue
        line = text.count("\n", 0, m.start()) + 1
        hits.append((line, text.splitlines()[line - 1].strip()))
    return sorted(set(hits))


def escape_currency(text: str) -> str:
    """Rewrite bare currency dollars as `\\$`, leaving math and code alone."""
    scan = _blanked(text)
    claimed = {i for s, e, _, _ in math_spans(text) for i in range(s, e)}
    out, last = [], 0
    for m in _CURRENCY.finditer(scan):
        if m.start() in claimed:
            continue
        out.append(text[last:m.start()])
        out.append("\\$")
        last = m.end()
    out.append(text[last:])
    return "".join(out)


def unescape_currency(text: str) -> str:
    """Turn the `\\$` convention back into an ordinary dollar sign.

    Markdown will not do this for us. Python-Markdown escapes the punctuation
    markdown itself uses, and `$` is not in that set, so `\\$15` reaches the
    reader with the backslash still attached. GitHub *does* honour it, which is
    the trap: the source file looks right in the place an author checks it and
    wrong on Canvas and on the website, where the student reads it.

    Call this **after** the math spans have been taken out, never before. The
    escape is what stops `\\$15 ... \\$22` on one line from being read as an
    equation, so removing it first would recreate the collision it exists to
    prevent.

    Code is left alone, because there `\\$` is the shell's own escape and means
    something.
    """
    scan = _blanked(text)
    out, last = [], 0
    for m in _ESCAPED_DOLLAR.finditer(scan):
        out.append(text[last:m.start()])
        out.append("$")
        last = m.end()
    out.append(text[last:])
    return "".join(out)


def _selftest() -> int:
    bad = 0

    def check(label, got, want):
        nonlocal bad
        ok = got == want
        print(("ok   " if ok else "FAIL ") + label)
        if not ok:
            print(f"       got  {got!r}\n       want {want!r}")
            bad += 1

    # The failure this module exists to stop: money read as an equation.
    check("currency table is not math",
          math_spans("| Crackers | 2 boxes | $3.78 | $7.56 |"), [])
    check("escaped currency stays literal",
          math_spans(r"costs \$15 excluding tax"), [])
    # Reported once per line, because the fix is applied per line by a human.
    check("a currency table is reported",
          [l for l, _ in check_currency("| a | $3.78 | $7.56 |")], [1])
    check("escape_currency fixes it",
          escape_currency("| a | $3.78 | $7.56 |"), r"| a | \$3.78 | \$7.56 |")

    # Real spans from the lab sheets and tutorials.
    for src, tex in [
        (r"stress is $\sigma = M_{max} c / I$ here", r"\sigma = M_{max} c / I"),
        (r"with $x \le L/2$.", r"x \le L/2"),
        (r"use $I = bt^3/12$", "I = bt^3/12"),
        (r"ratios ($K=1.0, L=12.0$) must", "K=1.0, L=12.0"),
    ]:
        spans = math_spans(src)
        check(f"inline: {tex}", [s[2] for s in spans], [tex])

    check("display math", [s[2:] for s in math_spans("a\n\n$$\\delta = \\frac{PL^3}{3EI}$$\n\nb")],
          [(r"\delta = \frac{PL^3}{3EI}", True)])

    # Code is data, not notation.
    check("fenced code is skipped",
          math_spans("```\ncost=$3 and $x$\n```\n"), [])
    check("inline code is skipped", math_spans("`$PATH` and `$HOME`"), [])
    check("html attributes are skipped",
          math_spans('<img src="a$b$c.png" />'), [])

    # Markdown must not see the LaTeX.
    try:
        import markdown
    except ImportError:
        print("skip markdown round trip: markdown not installed")
    else:
        def render(t):
            return markdown.markdown(t, extensions=["tables", "fenced_code"])
        out = to_canvas_html(r"The factor is $n = S_y / \sigma$ today.", render)
        check("no raw dollars survive to Canvas", "$" in out, False)
        check("emits a Canvas equation image", "equation_image" in out, True)
        check("underscore is not emphasis", "<em>" in out, False)
        disp = to_canvas_html("$$\\delta = \\frac{PL^3}{3EI}$$", render)
        check("display math is centred", "text-align: center" in disp, True)
        money = to_canvas_html(r"It costs \$15 and \$3.78 more.", render)
        check("escaped currency renders as a dollar",
              money.count("$"), 2)
        # Counting dollars is not enough, and this is not a hypothetical: the
        # earlier version of this test counted them, passed, and shipped
        # `\$15` to the Canvas project page in three places. The backslash has
        # to be gone.
        check("escaped currency loses its backslash", "\\$" in money, False)
        table = to_canvas_html(
            "| Costs **\u2264 \\$15 before tax** |\n| --- |\n| a |", render)
        check("... inside a table cell too", "\\$" in table, False)
        shell = to_canvas_html("Run `echo \\$HOME` first.", render)
        check("a shell escape in code is left alone", "\\$HOME" in shell, True)
        built = unescape_currency(
            "<p>costs \\$15</p><pre><code>echo \\$HOME</code></pre>")
        check("built HTML: prose unescaped, code untouched",
              built, "<p>costs $15</p><pre><code>echo \\$HOME</code></pre>")
        check("a dollar inside built-HTML code is not math",
              math_spans("<pre><code>echo $HOME and $PATH</code></pre>"), [])

    print("\nself-test:", "PASS" if not bad else f"{bad} FAILURE(S)")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(_selftest())
