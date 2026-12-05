"""Builds assets/terminal.svg and terminal-still.svg: an illustrative Sabaq AI run.

The gate's vocabulary (PASS, REFUSE, low_similarity, "This isn't in your
syllabus") matches SabaqAI's docs/confidence-guardrails.md. The scores and page
numbers are illustrative. Text is converted to paths, so no font is needed to view it.

Usage:  pip install fonttools
        python scripts/build_terminal.py path/to/JetBrainsMono[wght].ttf
Font (OFL): https://github.com/google/fonts/tree/main/ofl/jetbrainsmono
"""
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

SPACE, BAR, INK, SKY, AMBER, MUTED = "#0a1230", "#141d45", "#f4f7ff", "#38bdf8", "#ffb454", "#a9b6e0"
GREEN, RED = "#4ade80", "#f87171"
OUT = Path(__file__).resolve().parent.parent / "assets"

FONT = TTFont(sys.argv[1])
CMAP = FONT.getBestCmap()
GLYPHS = FONT.getGlyphSet(location={"wght": 500})
SIZE, LEFT, TOP, LINE = 19, 40, 100, 31
SCALE = SIZE / FONT["head"].unitsPerEm
ADVANCE = GLYPHS[CMAP[ord("m")]].width * SCALE  # monospaced: every glyph is this wide
WIDTH, HEIGHT, LOOP, CLEAR = 1200, 600, 24.0, 22.5


def mono(text, x, y):
    pen = SVGPathPen(GLYPHS, lambda v: f"{v:.1f}".removesuffix(".0"))
    for i, char in enumerate(text):
        GLYPHS[CMAP[ord(char)]].draw(TransformPen(pen, (SCALE, 0, 0, -SCALE, x + i * ADVANCE, y)))
    return pen.getCommands()


def col(n):
    return LEFT + n * ADVANCE


def row(n):
    return TOP + n * LINE


def kt(seconds):
    return f"{seconds / LOOP:.4f}"


def discrete(attr, frames):
    """frames: [(seconds, value)], first at 0. Holds each value until the next frame."""
    assert frames[0][0] == 0 and all(a[0] < b[0] for a, b in zip(frames, frames[1:])), frames
    times = ";".join(kt(t) for t, _ in frames)
    values = ";".join(str(v) for _, v in frames)
    return (f'<animate attributeName="{attr}" dur="{LOOP}s" repeatCount="indefinite" '
            f'calcMode="discrete" keyTimes="{times}" values="{values}"/>')


# Script: (row, start second, segments, typed). Segments are (text, colour).
PROMPT = [("$ ", SKY)]
SCRIPT = [
    (0, 0.5, PROMPT, False),
    (0, 0.9, [('sabaq ask "What is photosynthesis?"', INK)], True),
    (1, 3.4, [("searching Biology 9, FBISE", MUTED)], False),
    (2, 4.1, [("0.91", AMBER), ("  Ch 11  Photosynthesis", INK), ("        p. 142", MUTED)], False),
    (3, 4.4, [("0.84", AMBER), ("  Ch 11  Light reactions", INK), ("       p. 145", MUTED)], False),
    (4, 4.7, [("0.58", AMBER), ("  Ch 12  Respiration", INK), ("           p. 168", MUTED)], False),
    (5, 5.7, [("PASS", GREEN), ("  top score 0.91, 3 supporting passages", MUTED)], False),
    (6, 6.4, [("Plants use sunlight to turn water and CO2 into glucose and oxygen.", INK)], True),
    (7, 8.9, [("[Biology 9, Ch 11, p. 142]", SKY)], False),
    (9, 10.1, PROMPT, False),
    (9, 10.5, [('sabaq ask "Who won the 1992 Cricket World Cup?"', INK)], True),
    (10, 13.4, [("searching Biology 9, FBISE", MUTED)], False),
    (11, 14.4, [("REFUSE", RED), ("  low_similarity, so no model call was made", MUTED)], False),
    (12, 15.2, [("This isn't in your syllabus.", INK)], False),
    (13, 15.7, [("Try a topic from your Biology 9 chapters.", MUTED)], False),
    (14, 16.6, PROMPT, False),
]
COMMAND_SPEED, ANSWER_SPEED = 0.055, 0.034  # seconds per character
BARS = [(2, 4.1, 0.91), (3, 4.4, 0.84), (4, 4.7, 0.58)]
BAR_X, BAR_W = col(48), 300


def build(animate):
    body, defs, cursor = [], [], [(0.0, col(2), row(0))]
    visible = [(0.0, 0)]
    for index, (r, start, segments, typed) in enumerate(SCRIPT):
        x = col(2) if (r in (0, 9, 14) and segments is not PROMPT) else col(0)
        y = row(r) + SIZE * 0.78
        paths, offset = [], 0
        for text, colour in segments:
            paths.append(f'<path fill="{colour}" d="{mono(text, x + offset * ADVANCE, y)}"/>')
            offset += len(text)
        group = "".join(paths)
        if typed and animate:
            speed = ANSWER_SPEED if r == 6 else COMMAND_SPEED
            frames = [(0.0, 0)] + [(start + i * speed, round(i * ADVANCE, 1)) for i in range(offset + 1)]
            defs.append(f'<clipPath id="t{index}"><rect x="{x}" y="{row(r) - 4}" height="{LINE}" width="0">'
                        f'{discrete("width", frames)}</rect></clipPath>')
            body.append(f'<g clip-path="url(#t{index})">{group}</g>')
            cursor += [(start + i * speed, round(x + i * ADVANCE, 1), row(r)) for i in range(offset + 1)]
            end = start + offset * speed
            visible += [(start - 0.4, 1), (end + 0.5, 0)]
        elif animate:
            body.append(f'<g opacity="0">{discrete("opacity", [(0.0, 0), (start, 1)])}{group}</g>')
        else:
            body.append(group)
        if segments is PROMPT:
            cursor.append((start, col(2), row(r)))
            if r == 14:
                visible.append((start, 1))
    for r, start, score in BARS:
        y, width = row(r) + 3, round(score * BAR_W, 1)
        track = f'<rect x="{BAR_X}" y="{y}" width="{BAR_W}" height="14" rx="7" fill="{BAR}"/>'
        if not animate:
            body.append(track + f'<rect x="{BAR_X}" y="{y}" width="{width}" height="14" rx="7" fill="{AMBER}"/>')
            continue
        grow = (f'<animate attributeName="width" dur="{LOOP}s" repeatCount="indefinite" '
                f'keyTimes="0;{kt(start)};{kt(start + 0.6)};1" values="0;0;{width};{width}"/>')
        body.append(f'<g opacity="0">{discrete("opacity", [(0.0, 0), (start, 1)])}{track}'
                    f'<rect x="{BAR_X}" y="{y}" width="0" height="14" rx="7" fill="{AMBER}">{grow}</rect></g>')

    caret = f'<rect width="11" height="{SIZE + 4}" fill="{SKY}" '
    if animate:
        cursor.sort(key=lambda f: f[0])
        visible.sort(key=lambda f: f[0])
        caret += (f'x="{cursor[0][1]}" y="{cursor[0][2]}">'
                  f'{discrete("x", [(t, x) for t, x, _ in cursor])}{discrete("y", [(t, y) for t, _, y in cursor])}'
                  f'<animate attributeName="opacity" dur="1s" repeatCount="indefinite" calcMode="discrete" '
                  f'keyTimes="0;0.5" values="1;0"/></rect>')
        caret = f'<g opacity="0">{discrete("opacity", visible)}{caret}</g>'
        content = (f'<g>{discrete("opacity", [(0.0, 1), (CLEAR, 0)])}'
                   f'{"".join(body)}{caret}</g>')
    else:
        content = "".join(body) + caret + f'x="{col(2)}" y="{row(14)}"/>'

    chrome = (
        f'<rect width="{WIDTH}" height="{HEIGHT}" rx="20" fill="{SPACE}"/>'
        f'<path fill="{BAR}" d="M20 0H{WIDTH - 20}A20 20 0 0 1 {WIDTH} 20V52H0V20A20 20 0 0 1 20 0Z"/>'
        + "".join(f'<circle cx="{32 + 24 * i}" cy="26" r="7" fill="{c}"/>' for i, c in enumerate((RED, AMBER, GREEN)))
        + f'<path fill="{MUTED}" d="{mono("sabaq ai: an illustrative run", WIDTH / 2 - 15 * ADVANCE, 33)}"/>'
    )
    label = ("Illustrative Sabaq AI terminal run. A question about photosynthesis retrieves three textbook "
             "passages, passes the confidence gate and gets an answer citing Biology 9, chapter 11, page 142. "
             "A question about the 1992 Cricket World Cup is refused for low similarity with no model call: "
             "this isn't in your syllabus.")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" '
            f'height="{HEIGHT}" role="img" aria-label="{label}"><title>{label}</title>'
            f'<defs>{"".join(defs)}</defs>{chrome}{content}</svg>\n')


OUT.mkdir(exist_ok=True)
for name, animate in (("terminal.svg", True), ("terminal-still.svg", False)):
    target = OUT / name
    target.write_text(build(animate), encoding="utf-8", newline="\n")
    print(name, f"{target.stat().st_size / 1024:.0f} KB")
