"""Draw the project atlas and the README project index, from assets/projects.json.

One data file, two outputs:

- assets/atlas.svg: every project of the year on one timeline, one lane per
  kind of work (systems, creative, products, lab). A bar runs from the first
  commit or note to the latest activity; the colour says whether it is live,
  in progress or paused, a diamond marks public source.
- README.md, between the index markers: the same projects as tables, with the
  proof and the links. Regenerated, never edited by hand.

Stdlib only, no network, deterministic: the same JSON gives the same bytes.

    python scripts/build_atlas.py
"""
import json
import re
import sys
from datetime import date
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "assets" / "projects.json"
OUT = ROOT / "assets" / "atlas.svg"
README = ROOT / "README.md"
START, END = "<!-- index:start -->", "<!-- index:end -->"

T = {
    "bg": "#08090B", "panel": "#101317", "rule": "#232830", "grid": "#171B21",
    "text": "#F5F7FA", "dim": "#8B949E", "faint": "#4A515B", "accent": "#F0883E",
    "ok": "#3FB950", "mid": "#C9D1D9",
    "mono": "ui-monospace,SFMono-Regular,'JetBrains Mono',Consolas,monospace",
    "sans": "-apple-system,'Segoe UI',Inter,Helvetica,Arial,sans-serif",
}
STATUS = {  # bar colour, opacity, label
    "live": (T["accent"], 1.0, "live"),
    "active": (T["mid"], 0.9, "in progress"),
    "done": (T["dim"], 0.7, "done"),
    "paused": (T["faint"], 1.0, "paused"),
}
MARKS = {"live": "🟠", "active": "⚪", "done": "✅", "paused": "⚫"}
W = 1200
LEFT, X0, X1, PROOF = 64, 340, 868, 900   # name column, timeline, proof column
ROW, LANE_GAP, TOP = 32, 26, 150


def load(path=DATA):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def day(s):
    """'2026-05' or '2026-05-14' -> date (first of the month when no day)."""
    parts = [int(x) for x in s.split("-")]
    return date(parts[0], parts[1], parts[2] if len(parts) > 2 else 1)


def validate(d):
    """Refuse data the page should never show: unknown lanes or statuses,
    duplicate slugs, a repo link on closed source, a non-https link."""
    lanes = {l["id"] for l in d["lanes"]}
    seen = set()
    for p in d["projects"]:
        for key in ("slug", "name", "lane", "status", "start", "last", "what", "proof"):
            if not p.get(key):
                raise ValueError(f"{p.get('slug', '?')}: missing {key}")
        if p["slug"] in seen:
            raise ValueError(f"duplicate slug {p['slug']}")
        seen.add(p["slug"])
        if p["lane"] not in lanes:
            raise ValueError(f"{p['slug']}: unknown lane {p['lane']}")
        if p["status"] not in STATUS:
            raise ValueError(f"{p['slug']}: unknown status {p['status']}")
        if day(p["start"]) > day(p["last"]):
            raise ValueError(f"{p['slug']}: starts after its last activity")
        links = p.get("links", {})
        if "repo" in links and not p.get("open"):
            raise ValueError(f"{p['slug']}: a closed-source project cannot link its repo")
        for url in links.values():
            if not url.startswith("https://"):
                raise ValueError(f"{p['slug']}: link must be https: {url}")
    return d


def ordered(d):
    """Lanes in their declared order; inside a lane, tier first, then the order
    the projects are written in the data file. The hierarchy is an editorial
    decision, so it lives in the data, not in a sort key."""
    rank = {l["id"]: i for i, l in enumerate(d["lanes"])}
    pos = {p["slug"]: i for i, p in enumerate(d["projects"])}
    return sorted(d["projects"], key=lambda p: (rank[p["lane"]], p.get("tier", 9), pos[p["slug"]]))


def months(a, b):
    out, y, m = [], a.year, a.month
    while (y, m) <= (b.year, b.month):
        out.append(date(y, m, 1))
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return out


def svg(d):
    today = day(d["updated"])
    first = min(day(p["start"]) for p in d["projects"]).replace(day=1)
    ticks = months(first, today)
    span = (date(today.year + (today.month == 12), today.month % 12 + 1, 1) - first).days

    def x(dt):
        return X0 + (X1 - X0) * (dt - first).days / span

    rows = ordered(d)
    lanes = [l for l in d["lanes"] if any(p["lane"] == l["id"] for p in rows)]
    height = TOP + len(rows) * ROW + len(lanes) * (LANE_GAP + 36) + 70
    live = sum(p["status"] == "live" for p in rows)
    public = sum(bool(p.get("open")) for p in rows)

    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" '
         f'viewBox="0 0 {W} {height}" role="img" aria-labelledby="at ad">',
         f'<title id="at">Project atlas, {first:%B %Y} to {today:%B %Y}</title>',
         f'<desc id="ad">{len(rows)} projects on one timeline, grouped by lane: '
         + escape("; ".join(f'{l["label"]}: ' + ", ".join(p["name"] for p in rows
                                                          if p["lane"] == l["id"])
                            for l in lanes))
         + f'. {live} live, {public} with public source.</desc>',
         f'<rect width="{W}" height="{height}" rx="14" fill="{T["bg"]}"/>',
         f'<rect x=".5" y=".5" width="{W - 1}" height="{height - 1}" rx="14" fill="none" '
         f'stroke="{T["rule"]}"/>',
         f'<text x="{LEFT}" y="56" font-family="{T["mono"]}" font-size="14" fill="{T["accent"]}" '
         f'letter-spacing="2.6">{f"ATLAS / {first:%b %Y} → {today:%b %Y}".upper()}</text>',
         f'<text x="{LEFT}" y="96" font-family="{T["sans"]}" font-size="32" font-weight="700" '
         f'fill="{T["text"]}">{len(rows)} projects, one timeline</text>']

    # Legend, right-aligned on the title row.
    lx = W - 64
    legend = [("diamond", "public source"), ("paused", "paused"), ("done", "done"),
              ("active", "in progress"), ("live", "live")]
    for kind, label in legend:
        lx -= len(label) * 8 + 10
        o.append(f'<text x="{lx}" y="96" font-family="{T["mono"]}" font-size="13" '
                 f'fill="{T["dim"]}">{label}</text>')
        if kind == "diamond":
            o.append(f'<path d="M{lx - 12} 86l6 6-6 6-6-6z" fill="{T["text"]}"/>')
        else:
            color, op, _ = STATUS[kind]
            o.append(f'<rect x="{lx - 28}" y="88" width="20" height="7" rx="3.5" fill="{color}" '
                     f'fill-opacity="{op}"/>')
        lx -= 44

    # Month grid.
    grid_bottom = height - 54
    for t in ticks:
        tx = x(t)
        o.append(f'<line x1="{tx:.1f}" y1="{TOP - 14}" x2="{tx:.1f}" y2="{grid_bottom}" '
                 f'stroke="{T["grid"]}"/>')
        o.append(f'<text x="{tx + 4:.1f}" y="{TOP - 20}" font-family="{T["mono"]}" font-size="12" '
                 f'fill="{T["faint"]}" letter-spacing="1.4">{f"{t:%b}".upper()}</text>')
    nx = x(today)
    o.append(f'<line x1="{nx:.1f}" y1="{TOP - 14}" x2="{nx:.1f}" y2="{grid_bottom}" '
             f'stroke="{T["accent"]}" stroke-opacity=".45" stroke-dasharray="2 4"/>')
    o.append(f'<text x="{PROOF}" y="{TOP - 20}" font-family="{T["mono"]}" font-size="12" '
             f'fill="{T["faint"]}" letter-spacing="1.4">PROOF</text>')

    y = TOP
    for lane in lanes:
        y += LANE_GAP
        members = [p for p in rows if p["lane"] == lane["id"]]
        o.append(f'<text x="{LEFT}" y="{y}" font-family="{T["mono"]}" font-size="13" '
                 f'fill="{T["accent"]}" letter-spacing="2.2">{escape(lane["label"].upper())}'
                 f'<tspan fill="{T["faint"]}">  {len(members):02d}</tspan></text>')
        o.append(f'<line x1="{LEFT}" y1="{y + 9}" x2="{W - 64}" y2="{y + 9}" stroke="{T["rule"]}"/>')
        y += 36
        for p in members:
            color, op, _ = STATUS[p["status"]]
            name_fill = T["text"] if p["status"] in ("live", "active", "done") else T["dim"]
            o.append(f'<text x="{LEFT}" y="{y}" font-family="{T["sans"]}" font-size="17" '
                     f'fill="{name_fill}">{escape(p["name"])}</text>')
            a, b = x(day(p["start"])), x(day(p["last"]))
            w = max(b - a, 8)
            o.append(f'<rect x="{a:.1f}" y="{y - 10}" width="{w:.1f}" height="8" rx="4" '
                     f'fill="{color}" fill-opacity="{op}"/>')
            if p.get("open"):
                cx = a + w + 10
                o.append(f'<path d="M{cx:.1f} {y - 13}l6 6-6 6-6-6z" fill="{T["text"]}"/>')
            o.append(f'<text x="{PROOF}" y="{y}" font-family="{T["mono"]}" font-size="13" '
                     f'fill="{T["dim"]}">{escape(p["proof_short"] if p.get("proof_short") else p["proof"])}</text>')
            y += ROW

    o.append(f'<text x="{LEFT}" y="{height - 26}" font-family="{T["mono"]}" font-size="12" '
             f'fill="{T["faint"]}" letter-spacing="1.2">'
             f'{live} LIVE · {public} PUBLIC SOURCE · DRAWN FROM ASSETS/PROJECTS.JSON · '
             f'UPDATED {today:%Y-%m-%d}</text>')
    o.append("</svg>")
    return "\n".join(o) + "\n"


def links_md(p):
    names = {"repo": "Source", "live": "Live", "case": "Case study", "page": "Page"}
    return " · ".join(f"[{names.get(k, k.title())}]({v})" for k, v in p.get("links", {}).items()) \
        or "<sub>private</sub>"


def index_md(d):
    """The README tables: one per lane, same order as the atlas."""
    rows = ordered(d)
    out = [f"<details>\n<summary><b>The full index: {len(rows)} projects, with the proof and the "
           f"links</b></summary>\n"]
    for lane in d["lanes"]:
        members = [p for p in rows if p["lane"] == lane["id"]]
        if not members:
            continue
        out.append(f"#### {lane['label']}")
        if lane.get("note"):
            out.append(f"<sub>{lane['note']}</sub>\n")
        out.append("| | Project | What it is | Proof | Links |")
        out.append("|---|---|---|---|---|")
        for p in members:
            mark = MARKS[p["status"]]
            src = " ◆" if p.get("open") else ""
            out.append(f"| {mark} | **{p['name']}**{src} | {p['what']} | {p['proof']} | {links_md(p)} |")
        out.append("")
    out.append("<sub>🟠 live · ⚪ in progress · ✅ done · ⚫ paused · ◆ public source. "
               "Generated from <a href=\"assets/projects.json\">assets/projects.json</a> "
               "by <a href=\"scripts/build_atlas.py\">build_atlas.py</a>.</sub>\n")
    out.append("</details>")
    return "\n".join(out)


def splice(readme, block):
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(readme):
        raise ValueError("README has no index markers")
    return pattern.sub(lambda _: f"{START}\n{block}\n{END}", readme)


def main(argv=sys.argv[1:]):
    d = validate(load())
    OUT.write_text(svg(d), encoding="utf-8")
    print(f"{OUT.relative_to(ROOT)}  {OUT.stat().st_size} bytes  {len(d['projects'])} projects")
    if "--no-readme" not in argv:
        README.write_text(splice(README.read_text(encoding="utf-8"), index_md(d)), encoding="utf-8")
        print("README.md  index regenerated")


if __name__ == "__main__":
    main()
