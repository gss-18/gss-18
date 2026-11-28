"""Generate the profile README graphics (light + dark SVGs), styled to match gsstrivikram.vercel.app.

Inputs (assets/data/), all real project data:
  event_study.json   monthly inside-vs-outside effect, NYC congestion pricing (nyc-congestion)
  far_scores.json    top-1 retrieval scores on FAR test questions by type, plus the calibrated floor (abstain-rag)

GitHub shows SVGs as images: no web fonts, no scripts, no hover. So the graphics use system font stacks and
CSS animations that end on a complete frame (reduced-motion users see that final frame straight away).

Usage: python3 assets/make_assets.py
"""

from __future__ import annotations

import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"
MINUS = "−"

THEMES = {
    "light": {"bg": "#fbf8f1", "paper": "#ffffff", "ink": "#16130f", "ink2": "#6b645a", "grid": "#16130f", "soft": "#f3efe6"},
    "dark": {"bg": "#14120f", "paper": "#1e1b17", "ink": "#f6f1e7", "ink2": "#b3aa9c", "grid": "#f6f1e7", "soft": "#2a2620"},
}
Y, G, B, P, O = "#ffd84d", "#7ee0a8", "#9cc3ff", "#ffb4c8", "#ffb37a"
ON = "#16130f"  # text on a colored fill, same in both themes


def style() -> str:
    return f"""<style>
  .s {{ font-family: {SANS}; }} .m {{ font-family: {MONO}; }}
  .grow {{ transform-box: fill-box; transform-origin: left; transform: scaleX(0); animation: grow .9s cubic-bezier(.2,.7,.2,1) .4s forwards; }}
  .pop {{ opacity: 0; animation: pop .5s ease-out forwards; }}
  .blink {{ animation: blink 1.8s ease-in-out infinite; }}
  @keyframes grow {{ to {{ transform: scaleX(1); }} }}
  @keyframes pop {{ to {{ opacity: 1; }} }}
  @keyframes blink {{ 50% {{ opacity: .35; }} }}
  @media (prefers-reduced-motion: reduce) {{
    .grow {{ animation: none; transform: none; }} .pop {{ animation: none; opacity: 1; }} .blink {{ animation: none; }}
  }}
</style>"""


def grid(t: dict, w: int, h: int) -> str:
    return (f'<defs><pattern id="g" width="32" height="32" patternUnits="userSpaceOnUse">'
            f'<path d="M32 0H0V32" fill="none" stroke="{t["grid"]}" stroke-opacity="0.05"/></pattern></defs>'
            f'<rect width="{w}" height="{h}" fill="{t["bg"]}"/><rect width="{w}" height="{h}" fill="url(#g)"/>')


def box(t: dict, x, y, w, h, fill=None, r=18, sh=6) -> str:
    """The site's signature card: thick outline plus a hard offset shadow."""
    return (f'<rect x="{x + sh}" y="{y + sh}" width="{w}" height="{h}" rx="{r}" fill="{t["ink"]}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill or t["paper"]}" stroke="{t["ink"]}" stroke-width="2.5"/>')


def scale(d0, d1, r0, r1):
    return lambda v: r0 + (v - d0) / (d1 - d0) * (r1 - r0)


def header(t: dict) -> str:
    W, H = 1200, 340
    chat = [
        ("u", "Best project?", 0.6),
        ("t", "→ tool: list_projects(sort='impact')", 1.2),
        ("a", "abstain-rag! It refuses 91% of the", 1.9),
        ("a", "questions it can't answer, before", 1.9),
        ("a", "the LLM even runs. 🙂", 1.9),
    ]
    rows, y = [], 120
    for kind, text, d in chat:
        if kind == "u":
            rows.append(f'<g class="pop" style="animation-delay:{d}s">{box(t, 1000, y - 23, 146, 36, Y, 12, 3)}'
                        f'<text x="1073" y="{y + 0}" text-anchor="middle" class="s" font-size="15" font-weight="600" fill="{ON}">{text}</text></g>')
            y += 50
        elif kind == "t":
            rows.append(f'<g class="pop" style="animation-delay:{d}s"><rect x="782" y="{y - 22}" width="330" height="32" rx="10" '
                        f'fill="{t["soft"]}" stroke="{t["ink"]}" stroke-width="2" stroke-dasharray="6 4"/>'
                        f'<text x="796" y="{y - 1}" class="m" font-size="12.5" fill="{t["ink2"]}">{text}</text></g>')
            y += 44
        else:
            rows.append(f'<text x="798" y="{y}" class="s pop" font-size="15" fill="{t["ink"]}" style="animation-delay:{d}s">{text}</text>')
            y += 22
    answer_box = (f'<rect x="782" y="{y - 22 * 3 - 18}" width="300" height="{22 * 3 + 12}" rx="12" fill="none" stroke="{t["ink"]}" '
                  f'stroke-width="2" class="pop" style="animation-delay:1.9s"/>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"
  aria-label="Hi, I'm Trivikram. I build AI that gets it right, or tells you it can't. Data Scientist and Applied AI Engineer.">
{style()}{grid(t, W, H)}
<rect x="48" y="38" width="340" height="34" rx="17" fill="{t["paper"]}" stroke="{t["ink"]}" stroke-width="2"/>
<circle cx="70" cy="55" r="5.5" fill="#22c55e" class="blink"/>
<text x="84" y="60" class="s" font-size="14.5" font-weight="500" fill="{t["ink"]}">Open to Applied AI &amp; Data Science roles</text>
<text x="48" y="126" class="s" font-size="44" font-weight="800" fill="{t["ink"]}" letter-spacing="-1">Hi, I'm Trivikram 👋</text>
<rect x="272" y="172" width="206" height="22" rx="5" fill="{G}" class="grow"/>
<text x="48" y="190" class="s" font-size="38" font-weight="800" fill="{t["ink"]}" letter-spacing="-1">I build AI that gets it right,</text>
<text x="48" y="236" class="s" font-size="38" font-weight="800" fill="{t["ink"]}" letter-spacing="-1">or tells you it can't.</text>
<text x="48" y="276" class="s" font-size="17" fill="{t["ink2"]}">Data Scientist &amp; Applied AI Engineer at Digital Starr Technologies</text>
<rect x="48" y="294" width="414" height="30" rx="8" fill="none" stroke="{t["ink"]}" stroke-width="2" stroke-dasharray="6 4"/>
<text x="62" y="314" class="s" font-size="13.5" font-weight="600" fill="{t["ink"]}">🏅 Microsoft Certified: Azure AI Apps &amp; Agents</text>
<rect x="390" y="299" width="64" height="20" rx="5" fill="{B}" stroke="{t["ink"]}" stroke-width="1.5"/>
<text x="422" y="314" text-anchor="middle" class="s" font-size="12.5" font-weight="700" fill="{ON}">AI-103</text>
<g transform="rotate(1 970 175)">
  {box(t, 760, 36, 410, 278, None, 20, 8)}
  <path d="M760 56 a20 20 0 0 1 20 -20 h370 a20 20 0 0 1 20 20 v20 h-410 z" fill="{B}"/>
  <line x1="760" y1="76" x2="1170" y2="76" stroke="{t["ink"]}" stroke-width="2.5"/>
  <circle cx="782" cy="56" r="5.5" fill="#fff" stroke="{ON}" stroke-width="2"/><circle cx="800" cy="56" r="5.5" fill="#fff" stroke="{ON}" stroke-width="2"/>
  <circle cx="818" cy="56" r="5.5" fill="#fff" stroke="{ON}" stroke-width="2"/>
  <text x="836" y="61" class="s" font-size="14" font-weight="600" fill="{ON}">ask-trivikram · a tiny agent</text>
  {"".join(rows)}{answer_box}
</g>
</svg>
"""


def card_frame(t: dict, label: str, color: str, q1: str, q2: str, inner: str, foot: str, aria: str) -> str:
    W, H = 400, 300
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{aria}">
{style()}<rect width="{W}" height="{H}" fill="{t["bg"]}"/>
{box(t, 6, 6, W - 22, H - 22, None, 20, 7)}
<rect x="24" y="24" width="{len(label) * 8.2 + 20:.0f}" height="24" rx="7" fill="{color}" stroke="{t["ink"]}" stroke-width="2"/>
<text x="34" y="41" class="m" font-size="13" font-weight="600" fill="{ON}">{label}</text>
<text x="24" y="80" class="s" font-size="21" font-weight="800" fill="{t["ink"]}">{q1}</text>
<text x="24" y="106" class="s" font-size="21" font-weight="800" fill="{t["ink"]}">{q2}</text>
{inner}
<text x="24" y="262" class="s" font-size="13" fill="{t["ink2"]}">{foot}</text>
</svg>
"""


def stat(t: dict, value: str, caption: str, color: str, size=22) -> str:
    return (f'<g class="m"><rect x="262" y="58" width="96" height="44" rx="8" fill="{color}" stroke="{t["ink"]}" stroke-width="2"/>'
            f'<text x="310" y="87" text-anchor="middle" font-size="{size}" font-weight="800" fill="{ON}">{value}</text></g>'
            f'<text x="310" y="120" text-anchor="middle" class="s" font-size="11" fill="{t["ink2"]}">{caption}</text>')


def nyc_card(t: dict) -> str:
    pts = json.loads((DATA / "event_study.json").read_text())
    x0, x1, y0, y1 = 28, 360, 240, 150
    x = scale(pts[0]["o"] - 1, pts[-1]["o"] + 1, x0, x1)
    y = scale(-22, 28, y0, y1)
    dots = "".join(
        f'<circle cx="{x(p["o"]):.1f}" cy="{y(p["p"]):.1f}" r="3" fill="{O if p["o"] >= 0 else B}" stroke="{t["ink"]}" '
        f'stroke-width=".8" class="pop" style="animation-delay:{0.2 + 1.6 * i / len(pts):.2f}s"/>' for i, p in enumerate(pts))
    inner = (f'<g class="m"><text x="24" y="134" font-size="12" fill="{t["ink2"]}">naive <tspan text-decoration="line-through">{MINUS}15.9%</tspan></text>'
             f'<text x="130" y="134" font-size="12" font-weight="700" fill="{t["ink"]}">→ real {MINUS}1.4%</text></g>'
             + stat(t, f"{MINUS}1.4%", "after the pre-trend", Y)
             + f'<line x1="{x(-0.5):.1f}" x2="{x(-0.5):.1f}" y1="150" y2="{y0}" stroke="{O}" stroke-width="2" stroke-dasharray="4 3"/>'
             f'<text x="{x(-0.5) + 5:.1f}" y="160" class="m" font-size="10" font-weight="600" fill="{t["ink2"]}">toll starts</text>'
             f'<line x1="{x0}" x2="{x1}" y1="{y(0):.1f}" y2="{y(0):.1f}" stroke="{t["ink2"]}" stroke-opacity=".5"/>{dots}')
    return card_frame(t, "nyc-congestion", B, "Did congestion pricing", "really cut traffic?", inner,
                      "1.06B trips · causal inference · forecast API",
                      "nyc-congestion: naive minus 15.9 percent, minus 1.4 percent after the pre-trend")


def abstain_card(t: dict) -> str:
    d = json.loads((DATA / "far_scores.json").read_text())
    rows = [("answer", d["answerable"], G), ("near-miss", d["near_miss"], O), ("off-topic", d["ood_llm"] + d["ood_beir"], P)]
    x = scale(0.40, 0.95, 100, 352)
    rng = random.Random(7)
    marks, labels = [], []
    for k, (name, vals, c) in enumerate(rows):
        cy = 166 + k * 28
        labels.append(f'<text x="24" y="{cy + 4}" class="s" font-size="12" fill="{t["ink2"]}">{name}</text>')
        for v in vals[:70]:
            v = min(max(v, 0.40), 0.95)
            marks.append(f'<circle cx="{x(v):.1f}" cy="{cy + rng.uniform(-8, 8):.1f}" r="2.2" fill="{c}" stroke="{t["ink"]}" '
                         f'stroke-width=".5" class="pop" style="animation-delay:{0.2 + 1.4 * rng.random():.2f}s"/>')
    fx = x(d["floor"])
    inner = (stat(t, "91%", "refused, no LLM call", G)
             + f'<rect x="100" y="148" width="{fx - 100:.1f}" height="90" fill="{O}" fill-opacity=".14"/>'
             f'{"".join(labels)}{"".join(marks)}'
             f'<line x1="{fx:.1f}" x2="{fx:.1f}" y1="142" y2="240" stroke="{t["ink"]}" stroke-width="2.2"/>'
             f'<text x="{fx + 5:.1f}" y="150" class="m" font-size="10" font-weight="600" fill="{t["ink"]}">floor</text>'
             f'<text x="104" y="150" class="m" font-size="10" fill="{t["ink2"]}">refuse</text>')
    return card_frame(t, "abstain-rag", G, "When should a RAG", "system refuse?", inner,
                      "label-free gate · LLM judge vs humans · fine-tuning",
                      "abstain-rag: a label-free score floor refuses 91 percent of unanswerable questions")


def rfp_card(t: dict) -> str:
    rows = [("strong fit", 77, G, "GO"), ("partial fit", 41, Y, "REVIEW"), ("no fit", 12, P, "NO-GO")]
    out = []
    for k, (name, score, c, verdict) in enumerate(rows):
        y = 162 + k * 30
        d = 0.4 + k * 0.35
        out.append(f'<text x="24" y="{y + 4}" class="s" font-size="12" fill="{t["ink2"]}">{name}</text>'
                   f'<rect x="100" y="{y - 7}" width="150" height="14" rx="7" fill="{t["soft"]}" stroke="{t["ink"]}" stroke-width="1.5"/>'
                   f'<rect x="100" y="{y - 7}" width="{150 * score / 100:.0f}" height="14" rx="7" fill="{c}" stroke="{t["ink"]}" '
                   f'stroke-width="1.5" class="grow" style="animation-delay:{d}s"/>'
                   f'<text x="262" y="{y + 4}" class="m pop" font-size="11" font-weight="700" fill="{t["ink"]}" style="animation-delay:{d + .5}s">{score} · {verdict}</text>')
    inner = (stat(t, "10,773", "notices scored", P, 18)
             + f'<text x="24" y="138" class="s" font-size="11" fill="{t["ink2"]}">example fit scores, with plain reasons</text>'
             + "".join(out))
    return card_frame(t, "rfp-agent", P, "Which contracts are", "worth bidding on?", inner,
                      "MCP server · tool-calling agent · evals",
                      "rfp-agent: an MCP agent that scores 10,773 federal contract notices for fit")


def main() -> None:
    for old in HERE.glob("*.svg"):
        old.unlink()
    for name, t in THEMES.items():
        (HERE / f"header-{name}.svg").write_text(header(t))
        (HERE / f"card-nyc-{name}.svg").write_text(nyc_card(t))
        (HERE / f"card-abstain-{name}.svg").write_text(abstain_card(t))
        (HERE / f"card-rfp-{name}.svg").write_text(rfp_card(t))
    print("wrote", sorted(p.name for p in HERE.glob("*.svg")))


if __name__ == "__main__":
    main()
