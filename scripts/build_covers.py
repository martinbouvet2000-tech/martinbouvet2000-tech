"""Generate the project covers used in the profile README.

One system, five projects: same grid, same type scale, same restrained accent;
a different concept glyph per project. Stdlib only, no network.

    python scripts/build_covers.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "covers"

T = {  # design tokens
    "bg": "#0B0D10", "surface": "#11151A", "border": "#252A31",
    "text": "#F5F7FA", "muted": "#8B949E", "accent": "#F0883E",
    "sans": "-apple-system,'Segoe UI',Inter,Helvetica,Arial,sans-serif",
    "mono": "ui-monospace,SFMono-Regular,Consolas,monospace",
}
W, H = 1200, 260


def night_glyph() -> str:
    """nightshift: a 24-hour arc, the agent working through the night."""
    p = ['<g transform="translate(1000,130)">']
    p.append(f'<path d="M0 -84 A84 84 0 0 1 59 59" fill="none" stroke="{T["text"]}" '
             f'stroke-opacity=".06" stroke-width="26"/>')
    p.append(f'<circle r="84" fill="none" stroke="{T["border"]}"/>')
    for hour, label in ((0, "00"), (6, "06"), (12, "12"), (18, "18")):
        import math
        a = (hour / 24) * 2 * math.pi - math.pi / 2
        x1, y1 = 84 * math.cos(a), 84 * math.sin(a)
        x2, y2 = 93 * math.cos(a), 93 * math.sin(a)
        tx, ty = 108 * math.cos(a), 108 * math.sin(a)
        p.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{T["muted"]}"/>')
        p.append(f'<text x="{tx:.1f}" y="{ty + 4:.1f}" text-anchor="middle" font-family="{T["mono"]}" '
                 f'font-size="10" fill="{T["muted"]}">{label}</text>')
    for x, y in ((-6, -70), (52, -50), (70, 8), (-70, 6)):
        p.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{T["accent"]}"/>')
    p.append(f'<line x1="0" y1="0" x2="-42" y2="-42" stroke="{T["text"]}" stroke-width="2" stroke-linecap="round"/>')
    p.append(f'<circle r="3" fill="{T["text"]}"/>')
    p.append("</g>")
    return "".join(p)


def couple_glyph() -> str:
    """Nous Deux: two spaces, one link, locked at the database."""
    p = ['<g transform="translate(1000,130)">']
    p.append(f'<circle cx="-62" cy="0" r="40" fill="none" stroke="{T["muted"]}" stroke-opacity=".7"/>')
    p.append(f'<circle cx="62" cy="0" r="40" fill="none" stroke="{T["accent"]}"/>')
    p.append(f'<path d="M-62 0V-24M-62 0l16 12" stroke="{T["muted"]}" stroke-linecap="round" fill="none"/>')
    p.append(f'<path d="M62 0V-20M62 0l-18 10" stroke="{T["accent"]}" stroke-linecap="round" fill="none"/>')
    p.append(f'<path d="M-22 0h44" stroke="{T["border"]}" stroke-dasharray="4 5"/>')
    p.append(f'<rect x="-9" y="-11" width="18" height="15" rx="3" fill="{T["bg"]}" stroke="{T["accent"]}"/>')
    p.append(f'<path d="M-4 -11v-5a4 4 0 0 1 8 0v5" fill="none" stroke="{T["accent"]}"/>')
    p.append(f'<text x="0" y="62" text-anchor="middle" font-family="{T["mono"]}" font-size="10" '
             f'fill="{T["muted"]}">ROW-LEVEL SECURITY</text>')
    p.append("</g>")
    return "".join(p)


def gates_glyph() -> str:
    """Claude Code Stage 4: four maturity levels, the last one gated by hooks and CI."""
    p = ['<g transform="translate(900,150)">']
    for i, h in enumerate((22, 40, 60, 84)):
        x = i * 52
        last = i == 3
        p.append(f'<rect x="{x}" y="{-h}" width="34" height="{h}" rx="4" '
                 f'fill="{T["accent"] if last else "none"}" fill-opacity="{0.16 if last else 0}" '
                 f'stroke="{T["accent"] if last else T["muted"]}" stroke-opacity="{1 if last else .7}"/>')
        p.append(f'<text x="{x + 17}" y="22" text-anchor="middle" font-family="{T["mono"]}" '
                 f'font-size="10" fill="{T["text"] if last else T["muted"]}">S{i + 1}</text>')
    p.append(f'<rect x="223" y="-104" width="22" height="18" rx="3" fill="{T["bg"]}" stroke="{T["accent"]}"/>')
    p.append(f'<path d="M228 -104v-6a6 6 0 0 1 12 0v6" fill="none" stroke="{T["accent"]}"/>')
    p.append(f'<path d="M-8 0h250" stroke="{T["border"]}"/>')
    p.append(f'<text x="117" y="46" text-anchor="middle" font-family="{T["mono"]}" font-size="10" '
             f'fill="{T["muted"]}">HOOKS · CI · BUDGETS · DRIFT GUARD</text>')
    p.append("</g>")
    return "".join(p)


# Shows per season in the published index (site/data/shows.json, 2026-10-23).
PODIUM_SEASONS = (351, 98, 27, 348, 102, 24, 21, 20, 21, 20, 11, 11, 14, 18, 7, 6, 2, 2)


def runway_glyph() -> str:
    """Podium: the 18 indexed seasons as a skyline; the two ready-to-wear weeks lit."""
    p = ['<g transform="translate(858,170)">']
    top = max(PODIUM_SEASONS)
    for i, n in enumerate(PODIUM_SEASONS):
        h = max(3, 120 * (n / top) ** 0.6)
        x = i * 15
        p.append(f'<rect x="{x}" y="{-h:.1f}" width="9" height="{h:.1f}" rx="2" '
                 f'fill="{T["accent"] if n >= 300 else T["muted"]}" fill-opacity="{1 if n >= 300 else .55}"/>')
    p.append(f'<path d="M-6 8h276" stroke="{T["border"]}"/>')
    p.append(f'<text x="0" y="28" font-family="{T["mono"]}" font-size="10" fill="{T["muted"]}">'
             f'18 SEASONS · 1,103 SHOWS · 587 HOUSES</text>')
    p.append("</g>")
    return "".join(p)


def stamp_glyph() -> str:
    """Cachet: an invoice, its stamp, and the two checkers it goes through."""
    p = ['<g transform="translate(880,128)">']
    p.append(f'<rect x="-36" y="-56" width="78" height="104" rx="6" fill="none" stroke="{T["muted"]}"/>')
    for i, wdt in enumerate((52, 52, 34, 44)):
        p.append(f'<path d="M-24 {-38 + i * 14}h{wdt}" stroke="{T["muted"]}" stroke-opacity=".8"/>')
    p.append(f'<circle cx="28" cy="30" r="22" fill="{T["bg"]}" stroke="{T["accent"]}" stroke-width="2"/>')
    p.append(f'<circle cx="28" cy="30" r="16" fill="none" stroke="{T["accent"]}" stroke-dasharray="2 3"/>')
    p.append(f'<path d="M20 30l6 6 11-12" fill="none" stroke="{T["accent"]}" stroke-width="2" '
             f'stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(f'<path d="M62 -4h30" stroke="{T["accent"]}" stroke-width="2"/>')
    p.append(f'<path d="M88 -9l8 5-8 5z" fill="{T["accent"]}"/>')
    for i, (label, n) in enumerate((("PDF CHECKS", "18"), ("FACTUR-X XML", "12"))):
        y = -40 + i * 44
        p.append(f'<rect x="108" y="{y}" width="150" height="32" rx="6" fill="none" stroke="{T["accent"]}"/>')
        p.append(f'<text x="120" y="{y + 20}" font-family="{T["mono"]}" font-size="10" '
                 f'fill="{T["text"]}">{label}</text>')
        p.append(f'<text x="246" y="{y + 21}" text-anchor="end" font-family="{T["mono"]}" font-size="13" '
                 f'fill="{T["accent"]}">{n}</text>')
    p.append("</g>")
    return "".join(p)


PROJECTS = [
    {"slug": "nightshift", "index": "01", "kind": "AI SYSTEM", "name": "nightshift",
     "tagline": "A second brain that works while you sleep.", "glyph": night_glyph,
     "readouts": [("STATUS", "OPEN SOURCE · v0.3", True), ("TESTS", "129", False),
                  ("CI TARGETS", "LINUX · WIN · DOCKER", False), ("RUNS", "NIGHTLY · 00:30", False)]},
    {"slug": "claude-code-stage-4", "index": "02", "kind": "DEVELOPER TOOLING", "name": "Claude Code Stage 4",
     "tagline": "Gates an AI agent cannot talk its way past.", "glyph": gates_glyph,
     "readouts": [("STATUS", "OPEN SOURCE", True), ("PRACTICES", "14", False),
                  ("ENFORCED BY", "HOOKS · CI", False), ("INSTALL", "NPX SKILLS ADD", False)]},
    {"slug": "podium", "index": "03", "kind": "DATA × DESIGN", "name": "Podium",
     "tagline": "Every 2026 fashion week, indexed.", "glyph": runway_glyph,
     "readouts": [("STATUS", "LIVE · OPEN SOURCE", True), ("SHOWS", "1,103", False),
                  ("HOUSES", "587", False), ("SEASONS", "18", False)]},
    {"slug": "cachet", "index": "04", "kind": "PRODUCT", "name": "Cachet",
     "tagline": "E-invoicing compliance for very small businesses.", "glyph": stamp_glyph,
     "readouts": [("STATUS", "LIVE", True), ("TESTS", "150 UNIT · 49 E2E", False),
                  ("LIGHTHOUSE", "100 A11Y · SEO", False), ("CODE", "PRIVATE", False)]},
    {"slug": "nous-deux", "index": "05", "kind": "PRODUCT", "name": "Nous Deux",
     "tagline": "Warm product, paranoid backend.", "glyph": couple_glyph,
     "readouts": [("STATUS", "LIVE", True), ("TESTS", "430", False),
                  ("MIGRATIONS", "24", False), ("SIGN-UPS", "CAPPED AT 2", False)]},
]


def readouts(p) -> str:
    """The instrument row: four values you can check against the repo.
    Columns are as wide as their longest text, so a long value never runs
    into the next one."""
    out, x = [], 64
    for label, value, live in p["readouts"]:
        out.append(f'<text x="{x}" y="196" font-family="{T["mono"]}" font-size="10" '
                   f'fill="{T["muted"]}" letter-spacing="1.8">{label}</text>')
        vx = x + (14 if live else 0)
        if live:
            out.append(f'<circle cx="{x + 4}" cy="{214}" r="3.5" fill="{T["accent"]}"/>')
        out.append(f'<text x="{vx}" y="219" font-family="{T["mono"]}" font-size="14" '
                   f'fill="{T["text"]}">{value}</text>')
        x += round(max(len(value) * 8.5 + (vx - x), len(label) * 7.8, 110)) + 34
    return "".join(out)


def cover(p) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" \
role="img" aria-labelledby="t-{p['slug']} d-{p['slug']}">
  <title id="t-{p['slug']}">{p['index']} — {p['name']}</title>
  <desc id="d-{p['slug']}">{p['tagline']} \
{' '.join(f'{k} {v}.' for k, v, _ in p['readouts'])}</desc>
  <defs>
    <pattern id="g-{p['slug']}" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="{T['border']}" stroke-width="1" stroke-opacity=".55"/>
    </pattern>
  </defs>
  <rect width="{W}" height="{H}" rx="14" fill="{T['bg']}"/>
  <rect width="{W}" height="{H}" rx="14" fill="url(#g-{p['slug']})"/>
  <rect x="0" y="0" width="4" height="{H}" rx="2" fill="{T['accent']}"/>
  <text x="64" y="54" font-family="{T['mono']}" font-size="12" fill="{T['accent']}" \
letter-spacing="2.6">{p['index']} / {p['kind']}</text>
  <text x="64" y="106" font-family="{T['sans']}" font-size="42" font-weight="700" \
fill="{T['text']}" letter-spacing="-0.5">{p['name']}</text>
  <text x="64" y="142" font-family="{T['sans']}" font-size="20" fill="{T['muted']}">{p['tagline']}</text>
  <line x1="64" y1="168" x2="760" y2="168" stroke="{T['border']}"/>
  {readouts(p)}
  {p['glyph']()}
</svg>
"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for p in PROJECTS:
        path = OUT / f"{p['slug']}.svg"
        path.write_text(cover(p), encoding="utf-8")
        print(f"{path.relative_to(ROOT)}  {path.stat().st_size} bytes")


if __name__ == "__main__":
    main()
