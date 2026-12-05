"""Builds assets/*.svg for the profile README.

GitHub strips scripts and styles from READMEs, so the 3D is projected here and
baked into SMIL animation. Text is converted to paths so it looks the same on
every device.

Usage:  pip install fonttools
        python scripts/build_art.py path/to/Archivo[wdth,wght].ttf
Font (OFL): https://github.com/google/fonts/tree/main/ofl/archivo
"""
import math
import random
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

SPACE, INK, SKY, AMBER, DEPTH, MUTED = "#0a1230", "#f4f7ff", "#38bdf8", "#ffb454", "#3b479c", "#a9b6e0"
OUT = Path(__file__).resolve().parent.parent / "assets"
FONT = TTFont(sys.argv[1])
UPM = FONT["head"].unitsPerEm
CMAP = FONT.getBestCmap()


def text_path(text, x, y, size, wght=500, wdth=100, anchor="start"):
    """Path data for one line of text with its baseline at (x, y)."""
    glyphs = FONT.getGlyphSet(location={"wght": wght, "wdth": wdth})
    names = [CMAP[ord(c)] for c in text]
    scale = size / UPM
    width = sum(glyphs[n].width for n in names) * scale
    if anchor == "middle":
        x -= width / 2
    pen = SVGPathPen(glyphs, lambda v: f"{v:.1f}".removesuffix(".0"))
    for name in names:
        glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, x, y)))
        x += glyphs[name].width * scale
    return pen.getCommands()


def svg(width, height, label, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" aria-label="{label}">'
        f"<title>{label}</title>{body}</svg>\n"
    )


# ---------------------------------------------------------------- hero
FRAMES, SECONDS = 48, 24
CX, CY, RADIUS, CAMERA, TILT = 872, 220, 112, 4.8, math.radians(18)


def project(point, angle):
    """Rotate about the vertical axis, tilt towards the viewer, apply perspective."""
    x, y, z = point
    x, z = x * math.cos(angle) + z * math.sin(angle), z * math.cos(angle) - x * math.sin(angle)
    y, z = y * math.cos(TILT) - z * math.sin(TILT), y * math.sin(TILT) + z * math.cos(TILT)
    k = CAMERA / (CAMERA - z)
    return CX + x * k * RADIUS, CY + y * k * RADIUS, k, z


def track(attr, values, animate):
    first = f'{attr}="{values[0]}"'
    if not animate:
        return first, ""
    return first, (
        f'<animate attributeName="{attr}" dur="{SECONDS}s" repeatCount="indefinite" '
        f'values="{";".join(values)}"/>'
    )


def element(tag, fixed, tracks, animate):
    pairs = [track(a, v, animate) for a, v in tracks.items()]
    attrs = " ".join(p[0] for p in pairs)
    return f"<{tag} {fixed} {attrs}>{''.join(p[1] for p in pairs)}</{tag}>"


def hero(animate):
    rng = random.Random(7)
    # clusters, like passages that sit close together in an embedding space
    centres = [(-0.45, -0.3, 0.3), (0.5, 0.1, -0.35), (0.1, 0.5, 0.45), (-0.3, 0.25, -0.5), (0.35, -0.5, 0.3)]
    points = [
        tuple(max(-0.95, min(0.95, c + rng.gauss(0, 0.2))) for c in centre)
        for centre in centres
        for _ in range(18)
    ]
    query = (0.05, -0.05, 0.1)
    nearest = sorted(range(len(points)), key=lambda i: math.dist(points[i], query))[:5]

    angles = [2 * math.pi * f / FRAMES for f in range(FRAMES + 1)]  # last == first: seamless loop
    paths = [[project(p, a) for a in angles] for p in points]
    qpath = [project(query, a) for a in angles]

    def n(v):
        return f"{v:.1f}"

    body = []
    # wireframe cube: the strongest depth cue
    corners = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    cube = [[project(c, a) for a in angles] for c in corners]
    assert all(8 < p[1] < 432 and 560 < p[0] < 1192 for path in cube for p in path), "cube leaves the frame"
    for i in range(8):
        for j in range(i + 1, 8):
            if sum(a != b for a, b in zip(corners[i], corners[j])) == 1:
                body.append(element("line", f'stroke="{DEPTH}" stroke-width="1.5"', {
                    "x1": [n(p[0]) for p in cube[i]], "y1": [n(p[1]) for p in cube[i]],
                    "x2": [n(p[0]) for p in cube[j]], "y2": [n(p[1]) for p in cube[j]],
                }, animate))
    # retrieval links from the question to its nearest passages
    for i in nearest:
        body.append(element("line", f'stroke="{AMBER}" stroke-width="2" stroke-opacity="0.75"', {
            "x1": [n(p[0]) for p in qpath], "y1": [n(p[1]) for p in qpath],
            "x2": [n(p[0]) for p in paths[i]], "y2": [n(p[1]) for p in paths[i]],
        }, animate))
    for i, path in enumerate(paths):
        hit = i in nearest
        body.append(element("circle", f'fill="{AMBER if hit else SKY}"', {
            "cx": [n(p[0]) for p in path], "cy": [n(p[1]) for p in path],
            "r": [n((6 if hit else 3.6) * p[2] ** 2) for p in path],
            "opacity": [f"{1 if hit else max(0.25, min(1, 0.62 + 0.4 * p[3])):.2f}" for p in path],
        }, animate))
    for radius, extra in ((17, f'fill="none" stroke="{AMBER}" stroke-width="2"'), (8, f'fill="{INK}"')):
        body.append(element("circle", f'r="{radius}" {extra}', {
            "cx": [n(p[0]) for p in qpath], "cy": [n(p[1]) for p in qpath],
        }, animate))

    # extruded name: the same outline stacked from the back to the front
    name = text_path("Taha", 64, 168, 138, 900, 112) + text_path("Sohail", 64, 296, 138, 900, 112)
    depth = 14
    layers = []
    for step in range(depth, 0, -1):
        t = step / depth
        rgb = [round(a + (b - a) * t) for a, b in zip((0x25, 0x8f, 0xd0), (0x1c, 0x22, 0x5c))]
        layers.append(f'<use href="#name" fill="#{"".join(f"{c:02x}" for c in rgb)}" '
                      f'transform="translate({step * 0.8:.1f} {step:.1f})"/>')

    background = (
        f'<defs><path id="name" d="{name}"/>'
        f'<radialGradient id="glow"><stop offset="0" stop-color="#1d3a8a" stop-opacity="0.75"/>'
        f'<stop offset="1" stop-color="{SPACE}" stop-opacity="0"/></radialGradient></defs>'
        f'<rect width="1200" height="440" rx="20" fill="{SPACE}"/>'
        f'<ellipse cx="{CX}" cy="{CY}" rx="320" ry="220" fill="url(#glow)"/>'
    )
    title = (
        "".join(layers) + f'<use href="#name" fill="{INK}"/>'
        f'<path fill="{MUTED}" d="{text_path("AI/ML and full-stack developer", 66, 372, 33, 500)}"/>'
    )
    return svg(1200, 440, "Taha Sohail, AI/ML and full-stack developer", background + "".join(body) + title)


# ---------------------------------------------------------------- pipeline
def pipeline(animate):
    steps = [
        ("Question", "typed or spoken", SKY),
        ("Retrieval", "textbook search", SKY),
        ("Confidence", "weak match stops", AMBER),
        ("Generation", "Gemini", SKY),
        ("Citations", "checked on server", SKY),
    ]
    shades = {SKY: ("#7dd3fc", "#1d6fa5", "#124a73"), AMBER: ("#ffd29a", "#c07a24", "#865214")}
    body = [f'<rect width="1200" height="300" rx="20" fill="{SPACE}"/>']
    xs = [130 + 235 * i for i in range(5)]
    body.append(f'<path d="M{xs[0]} 108H{xs[-1]}" stroke="{DEPTH}" stroke-width="4" stroke-dasharray="3 9"/>')
    for x, (title, note, colour) in zip(xs, steps):
        top, left, right = shades[colour]
        # isometric block: top face, then the two visible sides
        body.append(
            f'<path fill="{top}" d="M{x} 70L{x + 66} 103L{x} 136L{x - 66} 103Z"/>'
            f'<path fill="{left}" d="M{x - 66} 103L{x} 136V176L{x - 66} 143Z"/>'
            f'<path fill="{right}" d="M{x + 66} 103L{x} 136V176L{x + 66} 143Z"/>'
            f'<path fill="{INK}" d="{text_path(title, x, 224, 31, 750, anchor="middle")}"/>'
            f'<path fill="{MUTED}" d="{text_path(note, x, 258, 22, 500, anchor="middle")}"/>'
        )
    if animate:
        body.append(
            f'<circle r="9" fill="{INK}" cy="103" cx="{xs[0]}">'
            f'<animate attributeName="cx" dur="6s" repeatCount="indefinite" values="{xs[0]};{xs[-1]}"/>'
            f'<animate attributeName="opacity" dur="6s" repeatCount="indefinite" '
            f'values="0;1;1;0" keyTimes="0;0.08;0.92;1"/></circle>'
        )
    label = ("Sabaq AI pipeline: question, retrieval from the textbook, confidence gate that stops "
             "weak matches, generation with Gemini, citations checked on the server")
    return svg(1200, 300, label, "".join(body))


OUT.mkdir(exist_ok=True)
for stem, build in (("hero", hero), ("pipeline", pipeline)):
    for suffix, animate in (("", True), ("-still", False)):
        target = OUT / f"{stem}{suffix}.svg"
        target.write_text(build(animate), encoding="utf-8", newline="\n")
        print(target.name, f"{target.stat().st_size / 1024:.0f} KB")
