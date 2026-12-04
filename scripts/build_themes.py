"""Static assets for the two finance-themed READMEs.

  assets/wallstreet/  header, badges, section titles, stack   (Financial District / art deco)
  assets/bloomberg/   header, badges, section titles, stack   (Bloomberg Terminal)

stats / langs / contributions for both themes come from generate_stats.py.
"""
import random
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent / "assets"
W = 860

MONO = "SFMono-Regular, Menlo, Consolas, 'Liberation Mono', 'DejaVu Sans Mono', monospace"
SERIF = "'Didot', 'Bodoni 72', Georgia, 'Times New Roman', serif"

# Which chart the Bloomberg header uses: "candles" or "line".
# Change it here, or run:  python3 scripts/build_themes.py line   (or candles)
HEADER_CHART = "candles"

SUBTITLES = ["Deploying & monitoring ML models", "Performance · data processing", "Python · PyTorch · Go"]
STACK = ["Python", "PyTorch", "Docker", "Go", "PostgreSQL", "Redis", "Linux", "FastAPI"]
FACTS = [
    ("Role", ["Machine Learning Engineer"]),
    ("Firm", ["Tractian"]),
    ("Education", ["UNESP · Information Systems"]),
    ("Focus", ["Performance · Model deployment", "Monitoring · Data processing"]),
    ("Location", ["Bauru, Brasil"]),
]
REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}.sub{opacity:0!important}.sub.s0{opacity:1!important}}"
SUB_CSS = ("@keyframes sub{0%{opacity:0}3%{opacity:1}30%{opacity:1}33%{opacity:0}100%{opacity:0}}"
           ".sub{opacity:0;animation:sub 12s infinite}")


def svg(w, h, label, style, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
            f'aria-label="{escape(label)}">\n<title>{escape(label)}</title>\n<defs>{defs}</defs>\n'
            f'<style>{style}</style>\n{body}\n</svg>\n')


def write(theme, name, content):
    d = ROOT / theme
    d.mkdir(parents=True, exist_ok=True)
    (d / name).write_text(content, encoding="utf-8")


# --------------------------------------------------------------------------- Wall Street

NAVY, NAVY2, GOLD, GOLD_DIM = "#0b1220", "#16233f", "#d4af37", "#8f7632"
IVORY, MIST, BLDG = "#e8e4d8", "#8a93a6", "#111a30"
GROUND = 268


def windows(x0, y0, x1, y1, rnd, step=7, size=2.2, lit=0.42, twinkle=0.06):
    out = []
    y = y0
    while y + size <= y1:
        x = x0
        while x + size <= x1:
            if rnd.random() < lit:
                op = rnd.choice([.35, .5, .7])
                if rnd.random() < twinkle:
                    out.append(f'<rect class="tw" style="animation-delay:{rnd.uniform(0, 4):.1f}s" x="{x:.1f}" y="{y:.1f}" '
                               f'width="{size}" height="{size}" fill="{GOLD}"/>')
                else:
                    out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{size}" height="{size}" fill="{GOLD}" opacity="{op}"/>')
            x += step
        y += step
    return "".join(out)


def skyline():
    rnd = random.Random(7)
    fill = f'fill="{BLDG}" stroke="{GOLD}" stroke-opacity=".35" stroke-width=".8" stroke-linejoin="round"'
    pts = lambda p: " ".join(f"{x},{y}" for x, y in p)
    o = []
    # back row: faint, lower contrast
    o.append(f'<g opacity=".55"><polygon points="{pts([(396,268),(396,214),(430,214),(430,268)])}" {fill}/>'
             f'<polygon points="{pts([(700,268),(700,176),(742,176),(742,268)])}" {fill}/></g>')
    # NYSE: pediment, frieze, columns, steps
    o.append(f'<polygon points="{pts([(436,226),(490,202),(544,226)])}" {fill}/>')
    o.append(f'<rect x="440" y="226" width="100" height="8" {fill}/>')
    o.append(f'<rect x="444" y="234" width="92" height="30" {fill}/>')
    for i in range(7):
        x = 450 + i * 13.3
        o.append(f'<line x1="{x:.1f}" y1="236" x2="{x:.1f}" y2="264" stroke="{GOLD}" stroke-opacity=".6" stroke-width="2.4"/>')
    o.append(f'<rect x="436" y="264" width="108" height="4" {fill}/>')
    # stepped art-deco tower
    o.append(f'<polygon points="{pts([(556,268),(556,150),(563,150),(563,124),(570,124),(570,100),(575,100),(575,84),(581,84),(581,100),(586,100),(586,124),(593,124),(593,150),(600,150),(600,268)])}" {fill}/>')
    o.append(f'<line x1="578" y1="84" x2="578" y2="58" stroke="{GOLD}" stroke-width="1.2"/>')
    o.append(windows(560, 154, 596, 262, rnd))
    # obelisk tower
    o.append(f'<polygon points="{pts([(612,268),(664,268),(655,92),(638,50),(621,92)])}" {fill}/>')
    o.append(f'<line x1="638" y1="50" x2="638" y2="14" stroke="{GOLD}" stroke-width="1.4"/>')
    o.append(f'<line x1="638" y1="56" x2="638" y2="268" stroke="{GOLD}" stroke-opacity=".25" stroke-width=".8"/>')
    o.append(windows(620, 100, 656, 262, rnd, lit=.35))
    # setback block with antenna
    o.append(f'<polygon points="{pts([(670,268),(670,152),(678,152),(678,136),(700,136),(700,152),(708,152),(708,268)])}" {fill}/>')
    o.append(f'<line x1="689" y1="136" x2="689" y2="112" stroke="{GOLD}" stroke-width="1"/>')
    o.append(windows(674, 156, 705, 262, rnd))
    # crown tower with arches
    o.append(f'<polygon points="{pts([(716,268),(716,130),(758,130),(758,268)])}" {fill}/>')
    for k, (dx, top) in enumerate([(0, 66), (5, 82), (10, 98)]):
        o.append(f'<path d="M{716 + dx},130 Q737,{top} {758 - dx},130" fill="none" stroke="{GOLD}" stroke-opacity="{.8 - k * .15:.2f}" stroke-width="1.2"/>')
    o.append(f'<line x1="737" y1="70" x2="737" y2="38" stroke="{GOLD}" stroke-width="1.2"/>')
    o.append(windows(720, 136, 754, 262, rnd))
    # low blocks
    o.append(f'<polygon points="{pts([(764,268),(764,184),(798,184),(798,268)])}" {fill}/>')
    o.append(windows(768, 190, 794, 262, rnd, lit=.38))
    o.append(f'<polygon points="{pts([(802,268),(802,156),(836,156),(836,268)])}" {fill}/>')
    o.append(windows(806, 162, 832, 262, rnd, lit=.38))
    return "".join(o)


def ws_header():
    sub = "".join(
        f'<text class="sub s{k}" style="animation-delay:{k * 4}s" x="48" y="214">{escape(t)}</text>'
        for k, t in enumerate(SUBTITLES))
    cols, x = [], 20
    widths = [190, 110, 200, 210, 110]
    for i, ((label, lines), cw) in enumerate(zip(FACTS, widths)):
        tx = x + 14
        cols.append(f'<text class="k" x="{tx}" y="302">{escape(label.upper())}</text>')
        for n, line in enumerate(lines):
            cols.append(f'<text class="f" x="{tx}" y="{324 + n * 17}">{escape(line)}</text>')
        x += cw
        if i < len(widths) - 1:
            cols.append(f'<line x1="{x}" y1="288" x2="{x}" y2="352" stroke="{GOLD}" stroke-opacity=".25"/>')
    style = (f"text{{font-family:{SERIF}}}"
             f".eyebrow{{font-size:12px;letter-spacing:4px;fill:{GOLD}}}"
             f".name{{font-size:50px;fill:{IVORY};letter-spacing:.5px}}"
             f".sub{{font-size:18px;font-style:italic;fill:{MIST}}}"
             f".k{{font-size:10px;letter-spacing:2.5px;fill:{GOLD}}}.f{{font-size:13px;fill:{IVORY}}}"
             f".tw{{animation:tw 4s ease-in-out infinite}}@keyframes tw{{0%,100%{{opacity:.15}}50%{{opacity:.9}}}}"
             f"{SUB_CSS}{REDUCED}")
    defs = (f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#080d19"/>'
            f'<stop offset="1" stop-color="{NAVY2}"/></linearGradient>'
            f'<linearGradient id="gl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{GOLD}"/>'
            f'<stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient>')
    body = f'''<rect width="{W}" height="372" rx="6" fill="url(#sky)"/>
<rect x="8.5" y="8.5" width="{W - 17}" height="355" rx="3" fill="none" stroke="{GOLD}" stroke-opacity=".55"/>
<rect x="13.5" y="13.5" width="{W - 27}" height="345" rx="2" fill="none" stroke="{GOLD}" stroke-opacity=".18"/>
{skyline()}
<line x1="20" y1="{GROUND}" x2="{W - 20}" y2="{GROUND}" stroke="{GOLD}" stroke-width="1.2"/>
<rect x="20" y="{GROUND}" width="{W - 40}" height="84" fill="#080d19" fill-opacity=".55"/>
<text class="eyebrow" x="48" y="92">MACHINE LEARNING ENGINEER</text>
<text class="name" x="46" y="150">Pedro Crespan</text>
<rect x="48" y="168" width="96" height="1.5" fill="url(#gl)"/>
{sub}
<line x1="20" y1="288" x2="{W - 20}" y2="288" stroke="{GOLD}" stroke-opacity=".25"/>
{"".join(cols)}'''
    return svg(W, 372, "Pedro Crespan, Machine Learning Engineer at Tractian. UNESP, Information Systems. Bauru, Brasil.", style, body, defs)


def ws_section(title):
    tw = len(title) * 14 + 20
    cx = W / 2
    style = f"text{{font-family:{SERIF};font-size:15px;letter-spacing:6px;fill:{GOLD}}}"
    body = (f'<line x1="20" y1="22" x2="{cx - tw / 2 - 18:.0f}" y2="22" stroke="{GOLD}" stroke-opacity=".5"/>'
            f'<line x1="{cx + tw / 2 + 18:.0f}" y1="22" x2="{W - 20}" y2="22" stroke="{GOLD}" stroke-opacity=".5"/>'
            f'<rect x="{cx - tw / 2 - 12:.0f}" y="19" width="6" height="6" fill="{GOLD}" transform="rotate(45 {cx - tw / 2 - 9:.0f} 22)"/>'
            f'<rect x="{cx + tw / 2 + 6:.0f}" y="19" width="6" height="6" fill="{GOLD}" transform="rotate(45 {cx + tw / 2 + 9:.0f} 22)"/>'
            f'<text x="{cx + 3}" y="27.5" text-anchor="middle">{escape(title.upper())}</text>')
    return svg(W, 44, title, style, body)


def ws_stack():
    n, h = len(STACK), 84
    cw = (W - 40) / n
    style = (f"text{{font-family:{SERIF}}}.n{{font-size:14px;letter-spacing:.8px;fill:{IVORY}}}"
             f".i{{font-size:10px;letter-spacing:2px;fill:{GOLD}}}")
    body = [f'<rect x=".5" y=".5" width="{W - 1}" height="{h - 1}" rx="4" fill="{NAVY}" stroke="{GOLD}" stroke-opacity=".45"/>',
            f'<line x1="20" y1="1.5" x2="{W - 20}" y2="1.5" stroke="{GOLD}" stroke-width="1.5"/>']
    for i, name in enumerate(STACK):
        cx = 20 + cw * i + cw / 2
        body.append(f'<text class="i" x="{cx:.1f}" y="32" text-anchor="middle">{i + 1:02d}</text>')
        body.append(f'<text class="n" x="{cx:.1f}" y="58" text-anchor="middle">{escape(name)}</text>')
        if i:
            body.append(f'<line x1="{20 + cw * i:.1f}" y1="22" x2="{20 + cw * i:.1f}" y2="64" stroke="{GOLD}" stroke-opacity=".22"/>')
    return svg(W, h, "Stack: " + ", ".join(STACK), style, "\n".join(body))


def ws_badge(code, label):
    cw = 8.2
    lw, vw, h = 34, int(len(label) * cw + 26), 30
    w = lw + vw
    style = f"text{{font-family:{SERIF};font-size:12px;letter-spacing:1.6px}}"
    body = (f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="3" fill="{NAVY}" stroke="{GOLD}"/>'
            f'<rect x=".5" y=".5" width="{lw}" height="{h - 1}" rx="3" fill="{GOLD}"/><rect x="{lw - 6}" y=".5" width="6" height="{h - 1}" fill="{GOLD}"/>'
            f'<text x="{lw / 2 + .8}" y="19.5" text-anchor="middle" fill="#0b1220" font-weight="700">{code}</text>'
            f'<text x="{lw + vw / 2 + .8}" y="19.5" text-anchor="middle" fill="{IVORY}">{escape(label.upper())}</text>')
    return svg(w, h, f"{code}: {label}", style, body)


# --------------------------------------------------------------------------- Bloomberg

AMBER, AMBER_DIM, BLACK = "#e6e9ee", "#2a2d31", "#000000"  # terminal accent (silver)
SECTION_COLORS = {k: AMBER for k in ("About", "Stack", "Stats", "Contributions")}
BWHITE, BGRAY, BGREEN, BRED = "#ffffff", "#8c929b", "#4af6c3", "#ff433d"
CH = 7.8  # monospace advance at 13px


def bb_header(chart="candles"):
    """chart: "line" (decorative sparkline) or "candles" (green/red candlesticks)."""
    h = 352
    # decorative sparkline (no values: purely visual)
    rnd = random.Random(21)
    px0, py0, pw, ph = 520, 62, 300, 226
    ys = []
    v = 0.15
    for i in range(41):
        v = min(0.95, max(0.05, v + rnd.uniform(-.06, .085)))
        ys.append(v)
    pts = [(px0 + pw * i / 40, py0 + ph * (1 - y)) for i, y in enumerate(ys)]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    grid = "".join(f'<line x1="{px0}" y1="{py0 + ph * k / 8:.0f}" x2="{px0 + pw}" y2="{py0 + ph * k / 8:.0f}" stroke="{AMBER}" stroke-opacity=".14" stroke-dasharray="2 4"/>'
                   for k in range(9))
    last = pts[-1]
    if chart == "line":
        chart_svg = (f'<polyline class="draw" points="{line}" fill="none" stroke="{BGREEN}" stroke-width="2" stroke-linejoin="round"/>'
                     f'<circle class="blip" cx="{last[0]:.1f}" cy="{last[1]:.1f}" r="3.5" fill="{BGREEN}"/>')
    else:
        crnd = random.Random(5)
        n_c, closes, c0 = 24, [], 0.2
        candles = []
        for i in range(n_c):
            o = c0
            bias = .055 * max(0, (i - 11) / (n_c - 12))  # stronger climb over the last candles
            c = min(.94, max(.08, o + crnd.uniform(-.07 + bias, .095 + bias)))
            hi = min(.97, max(o, c) + crnd.uniform(.015, .06))
            lo = max(.03, min(o, c) - crnd.uniform(.015, .06))
            candles.append((o, c, hi, lo))
            c0 = c
        pitch, bw = pw / n_c, 7
        Y = lambda v: py0 + ph * (1 - v)
        parts = []
        for i, (o, c, hi, lo) in enumerate(candles):
            col = BGREEN if c >= o else BRED
            cx = px0 + pitch * i + pitch / 2
            top, bot = Y(max(o, c)), Y(min(o, c))
            parts.append(f'<g class="cd" style="animation-delay:{i * 0.07:.2f}s">'
                         f'<line x1="{cx:.1f}" y1="{Y(hi):.1f}" x2="{cx:.1f}" y2="{Y(lo):.1f}" stroke="{col}" stroke-width="1.2"/>'
                         f'<rect x="{cx - bw / 2:.1f}" y="{top:.1f}" width="{bw}" height="{max(bot - top, 1.5):.1f}" fill="{col}"/></g>')
        chart_svg = "".join(parts)
    # facts table
    rows, y = [], 196
    for label, lines in FACTS:
        for n, line_ in enumerate(lines):
            lab = f'<text class="k" x="24" y="{y}">{escape(label)}</text><text class="d" x="{24 + CH * 11}" y="{y}" fill="{AMBER_DIM}">{"." * 12}</text>' if n == 0 else ""
            rows.append(f'{lab}<text class="v" x="{24 + CH * 11 + 100}" y="{y}">{escape(line_)}</text>')
            y += 22
    # ticker tape
    tape = "   ▲   ".join(t.upper() for t in SUBTITLES) + "   ▲   "
    tw = len(tape) * CH
    ty = h - 14
    tape_g = "".join(
        f'<text class="tape" x="{k * tw:.0f}" y="{ty}" xml:space="preserve">{escape(tape)}</text>' for k in range(3))
    style = (f"text{{font-family:{MONO};font-size:13px}}"
             f".bar{{font-weight:700;fill:{BLACK}}}.name{{font-size:40px;font-weight:700;fill:{AMBER};letter-spacing:1px}}"
             f".role{{font-size:15px;font-weight:700;fill:{BWHITE};letter-spacing:.5px}}.firm{{font-size:15px;fill:{AMBER}}}"
             f".k{{fill:{AMBER};font-weight:700}}.v{{fill:{BWHITE}}}.d{{font-size:13px}}.h{{font-size:11px;fill:{BGRAY};letter-spacing:1px}}"
             f".tape{{fill:{BGREEN};font-weight:700}}.slide{{animation:slide 38s linear infinite}}"
             f"@keyframes slide{{to{{transform:translateX(-{tw:.0f}px)}}}}"
             f".cur{{animation:blink 1s steps(1) infinite}}@keyframes blink{{50%{{opacity:0}}}}"
             f".draw{{stroke-dasharray:900;stroke-dashoffset:900;animation:draw 2.4s ease-out forwards}}@keyframes draw{{to{{stroke-dashoffset:0}}}}"
             f".cd{{opacity:0;animation:cd .35s ease-out forwards}}@keyframes cd{{to{{opacity:1}}}}"
             f".blip{{animation:blip 1.6s ease-in-out infinite}}@keyframes blip{{50%{{opacity:.25}}}}"
             f"@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.draw{{stroke-dashoffset:0}}.cd{{opacity:1}}}}")
    body = f'''<rect width="{W}" height="{h}" fill="{BLACK}"/>
<rect x=".5" y=".5" width="{W - 1}" height="{h - 1}" fill="none" stroke="{AMBER}" stroke-opacity=".5"/>
<rect width="{W}" height="30" fill="{AMBER}"/>
<text class="bar" x="14" y="20">PCRESPAN US &lt;EQUITY&gt;   DES</text>
<text class="bar" x="{W - 14}" y="20" text-anchor="end">Description</text>
<text class="name" x="24" y="86">PEDRO CRESPAN</text>
<text class="role" x="24" y="116">MACHINE LEARNING ENGINEER</text>
<text class="firm" x="24" y="138">TRACTIAN<tspan class="cur" fill="{AMBER}"> █</tspan></text>
<rect x="{px0 - 8}" y="{py0 - 16}" width="{pw + 16}" height="{ph + 32}" fill="none" stroke="{AMBER}" stroke-opacity=".3"/>
{grid}
{chart_svg}
<line x1="14" y1="160" x2="480" y2="160" stroke="{AMBER}" stroke-opacity=".5"/>
<text class="h" x="24" y="177">DESCRIPTION</text>
{"".join(rows)}
<line x1="0" y1="{h - 34}" x2="{W}" y2="{h - 34}" stroke="{AMBER}"/>
<clipPath id="tape"><rect x="0" y="{h - 33}" width="{W}" height="32"/></clipPath>
<g clip-path="url(#tape)"><g class="slide">{tape_g}</g></g>'''
    return svg(W, h, "Pedro Crespan, Machine Learning Engineer at Tractian. UNESP, Information Systems. Bauru, Brasil.", style, body)


def bb_section(idx, title):
    c = SECTION_COLORS[title]
    style = f"text{{font-family:{MONO};font-size:14px;font-weight:700}}"
    body = (f'<rect width="{W}" height="28" fill="{c}"/><rect x="0" y="0" width="34" height="28" fill="{BLACK}"/>'
            f'<text x="17" y="19" text-anchor="middle" fill="{c}">{idx}</text>'
            f'<text x="48" y="19" fill="{BLACK}">{escape(title.upper())}</text>')
    return svg(W, 48, title, style, body)


def bb_stack():
    n, h = len(STACK), 90
    cw = W / n
    style = (f"text{{font-family:{MONO}}}.n{{font-size:13px;font-weight:700;fill:{BWHITE}}}"
             f".i{{font-size:10px;fill:{BGRAY}}}.u{{font-size:11px;fill:{BGREEN}}}")
    sc = SECTION_COLORS["Stack"]
    body = [f'<rect x=".5" y=".5" width="{W - 1}" height="{h - 1}" fill="{BLACK}" stroke="{sc}" stroke-opacity=".6"/>']
    for i, name in enumerate(STACK):
        cx = cw * i + cw / 2
        if i:
            body.append(f'<line x1="{cw * i:.1f}" y1="12" x2="{cw * i:.1f}" y2="{h - 12}" stroke="{sc}" stroke-opacity=".3"/>')
        body.append(f'<text class="i" x="{cx:.1f}" y="26" text-anchor="middle">{i + 1:02d}</text>'
                    f'<text class="n" x="{cx:.1f}" y="50" text-anchor="middle">{escape(name.upper())}</text>'
                    f'<text class="u" x="{cx:.1f}" y="72" text-anchor="middle">▲</text>')
    return svg(W, h, "Stack: " + ", ".join(STACK), style, "\n".join(body))


def bb_badge(code, label):
    lw, vw, h = 34, int(len(label) * 8 + 24), 28
    w = lw + vw
    style = f"text{{font-family:{MONO};font-size:12px;font-weight:700}}"
    body = (f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" fill="{BLACK}" stroke="{AMBER}"/>'
            f'<rect width="{lw}" height="{h}" fill="{AMBER}"/>'
            f'<text x="{lw / 2}" y="18" text-anchor="middle" fill="{BLACK}">{code}</text>'
            f'<text x="{lw + vw / 2}" y="18" text-anchor="middle" fill="{AMBER}">{escape(label.upper())}</text>')
    return svg(w, h, f"{code}: {label}", style, body)


BADGES = [("badge-linkedin", "IN", "LinkedIn"), ("badge-researchgate", "RG", "ResearchGate"), ("badge-location", "LOC", "Bauru, Brasil")]
SECTIONS = ["About", "Stack", "Stats", "Contributions"]

if __name__ == "__main__":
    write("wallstreet", "header.svg", ws_header())
    write("wallstreet", "stack.svg", ws_stack())
    for s in SECTIONS:
        write("wallstreet", f"section-{s.lower()}.svg", ws_section(s))
    for name, code, label in BADGES:
        write("wallstreet", f"{name}.svg", ws_badge(code, label))

    import sys
    chart = sys.argv[1] if len(sys.argv) > 1 else HEADER_CHART
    if chart not in ("candles", "line"):
        raise SystemExit("usage: build_themes.py [candles|line]")
    write("bloomberg", "header-candles.svg", bb_header("candles"))
    write("bloomberg", "header-line.svg", bb_header("line"))
    write("bloomberg", "header.svg", bb_header(chart))  # the one the README uses
    write("bloomberg", "stack.svg", bb_stack())
    for i, s in enumerate(SECTIONS, 1):
        write("bloomberg", f"section-{s.lower()}.svg", bb_section(i, s))
    for name, code, label in BADGES:
        write("bloomberg", f"{name}.svg", bb_badge(code, label))
    print("themed assets written to", ROOT)
