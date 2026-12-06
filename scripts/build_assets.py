"""Generate the SVGs in assets/: the hero (light + dark) and one still tile per project.

Text is converted to outlines so the cards look the same on every machine
(GitHub renders README SVGs as <img>, which can't load web fonts).
Needs fontTools and two OFL fonts; defaults are the Windows copies:
  NOTO=<NotoSansSC-VF.ttf> MONO=<CascadiaMono.ttf> python scripts/build_assets.py
"""
import os
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

FONTS = "C:/Windows/Fonts"
NOTO = os.environ.get("NOTO", f"{FONTS}/NotoSansSC-VF.ttf")
MONO = os.environ.get("MONO", f"{FONTS}/CascadiaMono.ttf")
OUT = os.path.join(os.path.dirname(__file__), "..", "assets")

W = 1300
BG, CARD, PANEL = "#0d1117", "#11161d", "#0a0d12"
INK, MUTED, DIM, LINE = "#e6edf3", "#8b949e", "#484f58", "rgba(140,148,158,.28)"


class Face:
    def __init__(self, path, wght):
        font = instancer.instantiateVariableFont(TTFont(path), {"wght": wght})
        self.glyphs = font.getGlyphSet()
        self.cmap = font.getBestCmap()
        self.upm = font["head"].unitsPerEm


print("loading fonts…")
FACES = {
    "sans": Face(NOTO, 400), "sansm": Face(NOTO, 500), "sansb": Face(NOTO, 700), "sansk": Face(NOTO, 900),
    "mono": Face(MONO, 400), "monob": Face(MONO, 700),
}


def ntos(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


def layout(s, size, face):
    """Yield (face, glyph, x-offset) and return total advance, with CJK fallback to Noto."""
    primary, fallback = FACES[face], FACES["sansb" if face.endswith("b") else "sans"]
    x, out = 0.0, []
    for ch in s:
        f = primary if ord(ch) in primary.cmap else fallback
        name = f.cmap.get(ord(ch))
        if name is None:
            continue
        out.append((f, name, x))
        x += f.glyphs[name].width * size / f.upm
    return out, x


def width(s, size, face="sans"):
    return layout(s, size, face)[1]


def T(s, x, y, size, face="sans", fill=INK, anchor="start", attrs=""):
    glyphs, w = layout(s, size, face)
    x0 = x - (w if anchor == "end" else w / 2 if anchor == "middle" else 0)
    cmds = []
    for f, name, dx in glyphs:
        k = size / f.upm
        pen = SVGPathPen(f.glyphs, ntos=ntos)
        f.glyphs[name].draw(TransformPen(pen, (k, 0, 0, -k, x0 + dx, y)))
        cmds.append(pen.getCommands())
    return f'<path fill="{fill}" {attrs} d="{"".join(cmds)}"/>'


def d(sec):
    return f'style="animation-delay:{sec}s"'


def chip(x, y, text, color, filled=False):
    w = width(text, 13, "monob") + 24
    bg = f'fill="{color}"' if filled else 'fill="none"'
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="26" rx="13" {bg} stroke="{color}" stroke-opacity=".55"/>'
            + T(text, x + 12, y + 17.5, 13, "monob", BG if filled else color)), w


# ---------------------------------------------------------------- hero (light + dark, for <picture>)
THEMES = {
    "dark": {"ink": "#E6EDF3", "muted": "#9198A1", "faint": "#3D444D"},
    "light": {"ink": "#1F2328", "muted": "#59636E", "faint": "#D1D9E0"},
}
# what each project takes in, and what it gives back: the one idea the page is built on
PAIRS = [(".OSV 360 footage", "a reframed MP4", "#5B8DEF"),
         ("70 golf clips", "a full-round vlog", "#3FB27F"),
         ("deck.pdf", "a sourced research report", "#E8735A"),
         ("a Japanese song", "a grammar lesson", "#2BB3A3")]
HERO_CSS = (
    "@keyframes cyc{0%{opacity:0;transform:translateY(10px)}4%,21%{opacity:1;transform:none}25%,100%{opacity:0;transform:translateY(-6px)}}"
    ".cyc{opacity:0;animation:cyc 12s cubic-bezier(.3,0,.2,1) infinite}"
    "@media (prefers-reduced-motion: reduce){.cyc{animation:none}.cyc0{opacity:1}}"
)


def hero(theme):
    t = THEMES[theme]
    h = 300
    b = [T("Izzy Xia", 0, 104, 92, "sansk", t["ink"]),
         T("I build AI tools at SVTR, and small ones for my own life.", 4, 156, 26, "sans", t["muted"])]
    b.append(f'<path d="M4 196H1296" stroke="{t["faint"]}" stroke-width="1.5"/>')
    for i, (src, out, col) in enumerate(PAIRS):
        x = 4
        g = [T(src, x, 262, 34, "mono", t["muted"])]
        x += width(src, 34, "mono") + 22
        g.append(f'<path d="M{x:.0f} 250h44m-12-11 12 11-12 11" fill="none" stroke="{col}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
        x += 66
        g.append(T(out, x, 262, 34, "sansb", t["ink"]))
        g.append(f'<rect x="{x:.0f}" y="274" width="{width(out, 34, "sansb"):.0f}" height="4" rx="2" fill="{col}"/>')
        b.append(f'<g class="cyc cyc{i}" style="animation-delay:{i*3}s">' + "".join(g) + "</g>")
    alt = "Izzy Xia. I build AI tools at SVTR, and small ones for my own life."
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-labelledby="t">'
            f'<title id="t">{alt}</title><style>{HERO_CSS}</style>{"".join(b)}</svg>')


# ---------------------------------------------------------------- mockups (panel origin 650,36; size 602x288)
PX, PY, PW, PH = 650, 36, 602, 288



def m_bpskill(c):
    b = [f'<rect x="{PX+32}" y="{PY+44}" width="118" height="164" rx="8" fill="#161b22" stroke="{LINE}"/>',
         f'<path d="M{PX+124} {PY+44}v26h26" fill="none" stroke="{LINE}"/>',
         T("deck.pdf", PX+46, PY+72, 13, "monob", c)]
    b += [f'<rect x="{PX+46}" y="{PY+90+i*18}" width="{[86,70,90,58,80,66][i]}" height="5" rx="2.5" fill="{DIM}"/>' for i in range(6)]
    b.append(f'<path d="M{PX+160} {PY+126}h22m-8-7 8 7-8 7" fill="none" stroke="{c}" stroke-width="2"/>')
    claims = [("C1", "ARR $1.2M", "Verified", "#3fb950"), ("C2", "F500 pilot", "No source", "#8b949e"),
              ("C3", "CEO ex-FAANG", "Verified", "#3fb950"), ("C4", "20% MoM", "Conflict", "#ff7b72")]
    for i, (k, text, status, col) in enumerate(claims):
        y = PY + 44 + i * 42
        b.append(f'<g class="fade" {d(i*0.45)}><rect x="{PX+192}" y="{y}" width="208" height="34" rx="7" fill="#161b22" stroke="{LINE}"/>'
                 + T(k, PX+204, y+22, 12, "monob", DIM) + T(text, PX+232, y+22, 13, "sans", INK)
                 + f'<circle cx="{PX+380-width(status, 12, "sansm"):.0f}" cy="{y+17}" r="4" fill="{col}"/>' + T(status, PX+390, y+22, 12, "sansm", col, "end") + "</g>")
    for i, (k, v) in enumerate([("Team", 7), ("Market", 6), ("Product", 7), ("Traction", 4), ("Moat", 5)]):
        y = PY + 52 + i * 30
        b.append(T(k, PX+424, y+10, 12, "sans", MUTED))
        b.append(f'<rect x="{PX+482}" y="{y+1}" width="76" height="10" rx="5" fill="#21262d"/>'
                 f'<rect class="wide" {d(1.8+i*0.2)} x="{PX+482}" y="{y+1}" width="{v*7.6:.0f}" height="10" rx="5" fill="{c}"/>')
        b.append(T(str(v), PX+574, y+10, 12, "monob", INK, "end"))
    b.append(f'<g class="fade" {d(3)}>' + chip(PX+424, PY+212, "WATCH · 6.1", c, True)[0] + "</g>")
    return "".join(b)


def m_lyrics(c):
    segs = [("夜空", "よぞら"), ("に", ""), ("浮", "う"), ("かぶ", ""), ("星", "ほし")]
    x, y, b = PX + 56, PY + 110, []
    total = sum(width(s, 50, "sansb") for s, _ in segs)
    b.append(f'<rect class="wide" x="{x}" y="{y+10}" width="{total:.0f}" height="4" rx="2" fill="{c}"/>')
    for i, (s, r) in enumerate(segs):
        w = width(s, 50, "sansb")
        b.append(T(s, x, y, 50, "sansb"))
        if r:
            b.append(f'<g class="fade" {d(i*0.3)}>' + T(r, x + w/2, y - 56, 17, "sansm", c, "middle") + "</g>")
        x += w
    b.append(T("yozora ni ukabu hoshi", PX+58, PY+150, 17, "mono", MUTED))
    tr = "Stars floating in the night sky"
    b.append(f'<rect x="{PX+56}" y="{PY+166}" width="{width(tr,16)+28:.0f}" height="32" rx="16" fill="{c}" fill-opacity=".14"/>')
    b.append(T(tr, PX+70, PY+188, 16, "sans", c))
    x = PX + 56
    for i, (w_, pos) in enumerate([("夜空", "noun"), ("に", "particle"), ("浮かぶ", "verb"), ("星", "noun")]):
        label = f"{w_} · {pos}"
        cw = width(label, 14, "sans") + 24
        b.append(f'<g class="fade" {d(1.2+i*0.35)}><rect x="{x:.0f}" y="{PY+222}" width="{cw:.0f}" height="30" rx="6" fill="#161b22" stroke="{LINE}"/>'
                 + T(label, x+12, PY+242, 14, "sans", INK) + "</g>")
        x += cw + 10
    return "".join(b)


def m_triz(c):
    b, hot = [], {1: 0, 35: 1.2, 40: 2.4, 13: 3.6}
    b.append(chip(PX+40, PY+24, "LIGHTER  ↔  STRONGER", c)[0])
    for n in range(40):
        col, row = n % 10, n // 10
        x, y = PX + 40 + col * 53, PY + 68 + row * 44
        b.append(f'<rect x="{x}" y="{y}" width="45" height="36" rx="6" fill="#161b22" stroke="{LINE}"/>')
        b.append(T(f"{n+1:02d}", x+22.5, y+23, 14, "mono", DIM, "middle"))
        if n + 1 in hot:
            b.append(f'<rect class="lit" {d(hot[n+1])} x="{x}" y="{y}" width="45" height="36" rx="6" fill="{c}"/>')
    b.append(T("→  01 Segmentation · 35 Parameter change · 40 Composites", PX+40, PY+270, 15, "sans", INK))
    return "".join(b)




def m_dashboard(c):
    b = []
    x = PX + 36
    for i, name in enumerate(["Student", "Office", "Job hunt", "Freelance", "Family"]):
        w = width(name, 14, "sansb") + 26
        on = i == 0
        b.append(f'<rect x="{x:.0f}" y="{PY+54}" width="{w:.0f}" height="30" rx="15" fill="{c if on else "none"}" stroke="{c if on else LINE}"/>')
        b.append(T(name, x+13, PY+74, 14, "sansb", BG if on else MUTED))
        x += w + 8
    tiles = [("Quick log", "Lunch $12 · water ×2", True), ("To-do", "Lab report · Fri", True), ("Deadlines", "Midterm · 22 days", True),
             ("Vocab", "18 / 30 words", True), ("Sleep", "Off", False), ("Water · custom", "2 / 8 cups", True)]
    cw, ch = (PW - 72 - 2 * 12) / 3, 54
    for i, (k, v, on) in enumerate(tiles):
        tx, ty = PX + 36 + (i % 3) * (cw + 12), PY + 122 + (i // 3) * (ch + 10)
        g = [f'<rect x="{tx:.0f}" y="{ty}" width="{cw:.0f}" height="{ch}" rx="10" fill="#161b22" stroke="{c if on else LINE}" stroke-opacity="{.6 if on else 1}"/>',
             f'<rect x="{tx+14:.0f}" y="{ty+12}" width="14" height="14" rx="4" fill="{c if on else "none"}" stroke="{c if on else DIM}"/>']
        if on:
            g.append(f'<path d="M{tx+17:.0f} {ty+19}l3 3 5-6" fill="none" stroke="{BG}" stroke-width="2"/>')
        g.append(T(k, tx+38, ty+25, 14, "sansb", INK if on else DIM) + T(v, tx+14, ty+44, 12.5, "sans", MUTED if on else DIM))
        b.append(f'<g class="fade" {d(0.3+i*0.35)}>' + "".join(g) + "</g>")
    return "".join(b)


def m_golf(c):
    b = [f'<rect x="{PX+1}" y="{PY+150}" width="{PW-2}" height="{PH-151}" rx="0" fill="{c}" opacity=".07"/>',
         f'<path d="M{PX} {PY+150}H{PX+PW}" stroke="{LINE}"/>']
    b.append(chip(PX+28, PY+24, "HOLE 4 · PAR 4 · 288 YDS", c, True)[0])
    for i in range(15):
        b.append(f'<rect x="{PX+30+i*14+(8 if i >= 9 else 0)}" y="{PY+62}" width="10" height="4" rx="2" '
                 f'fill="{c if i == 3 else INK}" opacity="{1 if i == 3 else .7 if i < 3 else .2}"/>')
    bx, by = PX + 170, PY + 238
    b.append(f'<path d="M{bx-4} {by-6}A50 70 0 1 1 {bx+44} {by-98}" fill="none" stroke="{c}" stroke-width="4" opacity=".9"/>')
    b.append(f'<g class="fade" {d(0.8)}><path d="M{bx} {by}C{bx+40} {by-220} {bx+170} {by-200} {bx+200} {by-90}" fill="none" stroke="#ff7b72" stroke-width="3.5"/>'
             f'<circle cx="{bx+200}" cy="{by-90}" r="4" fill="#ff7b72"/>'
             + T("BALL TRACKED", bx+110, by-58, 12, "monob", "#ff7b72") + "</g>")
    b.append(f'<circle cx="{bx}" cy="{by}" r="5" fill="{INK}"/>')
    cx0, cy0 = PX + 400, PY + 96
    b.append(f'<rect x="{cx0}" y="{cy0}" width="174" height="170" rx="10" fill="#161b22" stroke="{LINE}"/>')
    b.append(T("TEE SHOT", cx0+14, cy0+24, 12, "monob", c) + T("EST.", cx0+160, cy0+24, 11, "mono", DIM, "end"))
    b.append(T("DRIVER", cx0+14, cy0+54, 22, "monob"))
    for i, (k, v) in enumerate([("BALL", "132 mph"), ("CARRY", "214 yds"), ("TEMPO", "3.1 : 1")]):
        y = cy0 + 86 + i * 30
        b.append(f'<path d="M{cx0+14} {y-14}H{cx0+160}" stroke="{LINE}"/>')
        b.append(T(k, cx0+14, y+4, 12, "mono", MUTED))
        b.append(f'<g class="fade" {d(1.4+i*0.4)}>' + T(v, cx0+160, y+4, 15, "monob", INK, "end") + "</g>")
    return "".join(b)


def m_osvcut(c):
    x0, y0, w, h = PX + 28, PY + 46, PW - 56, 196
    b = [f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="6" fill="#141a22" stroke="{LINE}"/>']
    for k in range(1, 6):  # latitude lines of the equirectangular frame
        y = y0 + h * k / 6
        b.append(f'<path d="M{x0} {y:.0f}H{x0+w}" stroke="{LINE}"/>')
    for k in range(1, 8):  # longitude lines bow outward like a stitched sphere
        x = x0 + w * k / 8
        bow = (k - 4) * 9
        b.append(f'<path d="M{x:.0f} {y0}Q{x+bow:.0f} {y0+h/2} {x:.0f} {y0+h}" fill="none" stroke="{LINE}"/>')
    b.append(f'<path d="M{x0} {y0+122}C{x0+90} {y0+104} {x0+170} {y0+132} {x0+270} {y0+114}S{x0+430} {y0+100} {x0+w} {y0+120}V{y0+h}H{x0}Z" fill="{c}" opacity=".16"/>')
    b.append(f'<circle cx="{x0+392}" cy="{y0+56}" r="14" fill="#FFD866" opacity=".85"/>')
    b.append(f'<path d="M{x0+w*0.75:.0f} {y0}V{y0+h}" stroke="#ff7b72" stroke-width="1.5" stroke-dasharray="4 4"/>')
    fx, fy, fw = x0 + 120, y0 + 52, 176
    b.append(f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fw*9/16:.0f}" rx="4" fill="{c}" fill-opacity=".14" stroke="{c}" stroke-width="2.5"/>')
    b.append(T("16:9", fx + 10, fy + 22, 13, "monob", c))
    for k, lab in enumerate(["0°", "90°", "180°", "270°"]):
        b.append(T(lab, x0 + w * k / 4 + 6, y0 - 10, 12, "mono", DIM))
    return "".join(b)


def _mix(c1, c2, t):
    a = [int(c1[i:i+2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i+2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def tile(key, c, mock, alt):
    """A still 16:9-ish frame of the project's mockup: no motion, no labels outside the art."""
    pad = 16
    vb = f"{PX-pad} {PY-pad} {PW+2*pad} {PH+2*pad}"
    body = (f'<rect x="{PX-pad}" y="{PY-pad}" width="{PW+2*pad}" height="{PH+2*pad}" rx="18" fill="{_mix(PANEL, c, .10)}"/>'
            + mock(c))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{PW+2*pad}" height="{PH+2*pad}" role="img" '
            f'aria-labelledby="t"><title id="t">{alt}</title>{body}</svg>')


TILES = [
    ("osvcut", "#5B8DEF", m_osvcut, "osvcut: a stitched 360 frame with a 16:9 virtual camera"),
    ("golf", "#3FB27F", m_golf, "golf-course-vlog-skill: broadcast-style shot overlay"),
    ("bpskill", "#E8735A", m_bpskill, "bp-parser-skill: claims checked and scored"),
    ("dashboard", "#58A6FF", m_dashboard, "personal-dashboard-skill: presets and modules"),
    ("lyrics", "#2BB3A3", m_lyrics, "Lyrics Parser: furigana, romaji and grammar for a lyric"),
    ("triz", "#E0B12E", m_triz, "ShrimpTRIZ: inventive principles lit up for a trade-off"),
]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    files = {"hero-dark.svg": hero("dark"), "hero-light.svg": hero("light")}
    for key, c, mock, alt in TILES:
        files[f"tile-{key}.svg"] = tile(key, c, mock, alt)
    for n, s in files.items():
        with open(os.path.join(OUT, n), "w", encoding="utf-8") as f:
            f.write(s)
        print(f"{n:24s} {len(s)//1024:>4d} KB")
