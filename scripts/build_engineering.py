"""Static assets for the engineering README (assets/engineering/).

Kept apart from build_themes.py so the archived Bloomberg and Wall Street versions never change.
stats / langs / contributions for this theme come from generate_stats.py.
"""
import math
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets" / "engineering"
W = 860
MONO = "SFMono-Regular, Menlo, Consolas, 'Liberation Mono', 'DejaVu Sans Mono', monospace"
BG, PANEL, LINE = "#0e0f11", "#17191d", "#3a3f47"
SILVER, STEEL, GRAY, YELLOW, WHITE = "#e6e9ee", "#8fa3b8", "#8c929b", "#ffd400", "#ffffff"
CH = 7.8  # monospace advance at 13px

STACK = ["Python", "PyTorch", "Docker", "Go", "PostgreSQL", "Redis", "Linux", "FastAPI"]
FACTS = [
    ("Role", ["Machine Learning Engineer"]),
    ("Company", ["Tractian"]),
    ("Education", ["UNESP · Information Systems"]),
    ("Focus", ["Event-driven pipelines · ML systems", "LLMs · NLP · Computer Vision"]),
    ("Location", ["Bauru, Brasil"]),
]
TAPE = ["Event-driven pipelines · Kafka · NATS", "Low latency · Fault tolerance",
        "Observability · Grafana · Datadog", "LLM evaluation · NLP · Computer Vision"]


def svg(w, h, label, style, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
            f'aria-label="{escape(label)}">\n<title>{escape(label)}</title>\n<style>{style}</style>\n{body}\n</svg>\n')


def gear_path(teeth, m):
    r, step = m * teeth / 2, 2 * math.pi / teeth
    tip, root = r + m * .9, r - m * 1.15
    pts = []
    for k in range(teeth):
        for frac, rad in ((-.32, root), (-.17, tip), (.17, tip), (.32, root)):
            a = (k + frac) * step
            pts.append(f"{rad * math.cos(a):.2f},{rad * math.sin(a):.2f}")
    return "M" + " L".join(pts) + " Z"


def gear_train():
    """Four meshing gears: speed is inversely proportional to tooth count, neighbours counter-rotate."""
    m, base = 7, 0.75  # module (px), seconds per tooth
    spec = [(24, None, SILVER), (14, -35, YELLOW), (10, 60, STEEL), (10, 95, SILVER)]  # teeth, angle from previous, colour
    x, y, phase, prev, out = 620.0, 190.0, 0.0, None, []
    for i, (n, ang, color) in enumerate(spec):
        if ang is not None:
            t, step_a, step_b = math.radians(ang), 2 * math.pi / prev, 2 * math.pi / n
            d = m * (prev + n) / 2
            x, y = x + d * math.cos(t), y + d * math.sin(t)
            fa = ((t - phase) / step_a) % 1
            phase = t + math.pi - step_b * ((.5 - fa) % 1)
        r = m * n / 2
        hub = max(r * .2, 8)
        spokes = "".join(
            f'<line x1="0" y1="0" x2="{(r - m * 2) * math.cos(a):.1f}" y2="{(r - m * 2) * math.sin(a):.1f}" '
            f'stroke="{color}" stroke-width="{4 if n > 12 else 3}" stroke-opacity=".75"/>'
            for a in (math.radians(120 * s) for s in range(3)))
        sign = 1 if i % 2 == 0 else -1
        out.append(
            f'<g transform="translate({x:.2f} {y:.2f})"><g>'
            f'<animateTransform attributeName="transform" type="rotate" from="0" to="{sign * 360}" dur="{n * base}s" repeatCount="indefinite"/>'
            f'<g transform="rotate({math.degrees(phase):.2f})">'
            f'<path d="{gear_path(n, m)}" fill="{PANEL}" stroke="{color}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<circle r="{r - m * 2:.1f}" fill="none" stroke="{color}" stroke-opacity=".45"/>{spokes}'
            f'<circle r="{hub:.1f}" fill="{BG}" stroke="{color}" stroke-width="1.6"/><circle r="3" fill="{color}"/></g></g></g>')
        prev = n
    return "".join(out)


def header():
    h = 352
    grid = "".join(f'<line x1="{x}" y1="46" x2="{x}" y2="304"/>' for x in range(532, 828, 20))
    grid += "".join(f'<line x1="512" y1="{y}" x2="828" y2="{y}"/>' for y in range(66, 304, 20))
    rows, y = [], 196
    for label, lines in FACTS:
        for n, line in enumerate(lines):
            if n == 0:
                rows.append(f'<text class="k" x="24" y="{y}">{escape(label)}</text>'
                            f'<line x1="{24 + CH * 11}" y1="{y - 4}" x2="{24 + CH * 11 + 86}" y2="{y - 4}" stroke="{LINE}" stroke-dasharray="1 5"/>')
            rows.append(f'<text class="v" x="{24 + CH * 11 + 100}" y="{y}">{escape(line)}</text>')
            y += 22
    tape = "".join(t.upper() + "   ◆   " for t in TAPE)
    tw = len(tape) * CH
    tape_g = "".join(f'<text class="tape" x="{k * tw:.0f}" y="{h - 14}" textLength="{tw:.0f}" xml:space="preserve">{escape(tape)}</text>'
                     for k in range(2))
    style = (f"text{{font-family:{MONO};font-size:13px}}"
             f".bar{{font-weight:700;fill:{SILVER};letter-spacing:1px}}.name{{font-size:40px;font-weight:700;fill:{SILVER};letter-spacing:1px}}"
             f".role{{font-size:15px;font-weight:700;fill:{WHITE};letter-spacing:.5px}}.firm{{font-size:15px;fill:{YELLOW}}}"
             f".k{{fill:{STEEL};font-weight:700}}.v{{fill:{WHITE}}}.h{{font-size:11px;fill:{GRAY};letter-spacing:1px}}"
             f".tape{{fill:{SILVER}}}.slide{{animation:slide 45s linear infinite}}@keyframes slide{{to{{transform:translateX(-{tw:.0f}px)}}}}"
             f".cur{{animation:blink 1s steps(1) infinite}}@keyframes blink{{50%{{opacity:0}}}}"
             f"@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}")
    body = f'''<rect width="{W}" height="{h}" fill="{BG}"/>
<rect x=".5" y=".5" width="{W - 1}" height="{h - 1}" fill="none" stroke="{LINE}"/>
<rect width="{W}" height="30" fill="{PANEL}"/><line x1="0" y1="30" x2="{W}" y2="30" stroke="{LINE}"/>
<rect x="14" y="11" width="8" height="8" fill="{YELLOW}"/>
<text class="bar" x="32" y="20">pcrespan / system overview</text>
<text class="h" x="{W - 14}" y="19" text-anchor="end">REV. 2026</text>
<text class="name" x="24" y="86">PEDRO CRESPAN</text>
<text class="role" x="24" y="116">MACHINE LEARNING ENGINEER</text>
<text class="firm" x="24" y="138">TRACTIAN<tspan class="cur"> █</tspan></text>
<rect x="512" y="46" width="316" height="258" fill="none" stroke="{LINE}"/>
<g stroke="{SILVER}" stroke-opacity=".07">{grid}</g>
{gear_train()}
<line x1="14" y1="160" x2="480" y2="160" stroke="{LINE}"/>
<text class="h" x="24" y="177">SPECIFICATIONS</text>
{"".join(rows)}
<line x1="0" y1="{h - 34}" x2="{W}" y2="{h - 34}" stroke="{LINE}"/>
<clipPath id="tape"><rect x="0" y="{h - 33}" width="{W}" height="32"/></clipPath>
<g clip-path="url(#tape)"><g class="slide">{tape_g}</g></g>'''
    return svg(W, h, "Pedro Crespan, Machine Learning Engineer at Tractian. UNESP, Information Systems. Bauru, Brasil.", style, body)


def section(idx, title):
    style = f"text{{font-family:{MONO};font-size:14px;font-weight:700;letter-spacing:1.5px}}"
    end = 66 + len(title) * 10
    body = (f'<rect width="{W}" height="28" fill="{PANEL}"/><rect width="40" height="28" fill="{SILVER}"/>'
            f'<text x="20" y="19" text-anchor="middle" fill="{BG}">{idx:02d}</text>'
            f'<text x="54" y="19" fill="{SILVER}">{escape(title.upper())}</text>'
            f'<line x1="{end}" y1="14" x2="{W - 40}" y2="14" stroke="{LINE}"/>'
            f'<circle cx="{W - 22}" cy="14" r="4" fill="{YELLOW}"/>')
    return svg(W, 48, title, style, body)


def stack():
    h = 90
    cw = W / len(STACK)
    style = f"text{{font-family:{MONO}}}.n{{font-size:13px;font-weight:700;fill:{WHITE}}}.i{{font-size:10px;fill:{GRAY}}}"
    body = [f'<rect x=".5" y=".5" width="{W - 1}" height="{h - 1}" fill="{BG}" stroke="{LINE}"/>']
    for i, name in enumerate(STACK):
        cx = cw * i + cw / 2
        if i:
            body.append(f'<line x1="{cw * i:.1f}" y1="12" x2="{cw * i:.1f}" y2="{h - 12}" stroke="{LINE}"/>')
        body.append(f'<text class="i" x="{cx:.1f}" y="24" text-anchor="middle">{i + 1:02d}</text>'
                    f'<text class="n" x="{cx:.1f}" y="47" text-anchor="middle">{escape(name.upper())}</text>'
                    f'<g transform="translate({cx:.1f} 68)"><path d="{gear_path(8, 2)}" fill="{YELLOW}"/><circle r="2.5" fill="{BG}"/></g>')
    return svg(W, h, "Stack: " + ", ".join(STACK), style, "\n".join(body))


def badge(code, label):
    lw, vw, h = 34, int(len(label) * 8 + 24), 28
    w = lw + vw
    style = f"text{{font-family:{MONO};font-size:12px;font-weight:700}}"
    body = (f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" fill="{BG}" stroke="{LINE}"/>'
            f'<rect width="{lw}" height="{h}" fill="{SILVER}"/>'
            f'<text x="{lw / 2}" y="18" text-anchor="middle" fill="{BG}">{code}</text>'
            f'<text x="{lw + vw / 2}" y="18" text-anchor="middle" fill="{SILVER}">{escape(label.upper())}</text>')
    return svg(w, h, f"{code}: {label}", style, body)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    files = {"header.svg": header(), "stack.svg": stack(),
             "badge-linkedin.svg": badge("IN", "LinkedIn"), "badge-researchgate.svg": badge("RG", "ResearchGate"),
             "badge-location.svg": badge("LOC", "Bauru, Brasil")}
    for i, s in enumerate(["About", "Stack", "Stats", "Contributions"], 1):
        files[f"section-{s.lower()}.svg"] = section(i, s)
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print("engineering assets written to", OUT)
