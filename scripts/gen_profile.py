#!/usr/bin/env python3
"""Generate profile SVGs for m4sternoob. Stats pulled from the live portfolio activity.json."""
import json, urllib.request, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK, PANEL, EDGE = "#0b0e14", "#12161f", "#232a38"
CYAN, INDIGO, TEXT, MUTED = "#22d3ee", "#818cf8", "#e8ecf3", "#94a3b8"
FONT = "Segoe UI,Helvetica,Arial,sans-serif"
MONO = "Consolas,Menlo,monospace"

def stats():
    try:
        with urllib.request.urlopen("https://m4ster.pages.dev/activity.json", timeout=15) as r:
            d = json.load(r)
        return d["commits"], d["contributions"], d["prsMerged"], d["projectsLive"]
    except Exception:
        return 5107, 5241, 134, 211

def write(name, svg):
    p = os.path.join(ROOT, "profile", name)
    with open(p, "w") as f: f.write(svg)
    print("wrote", p)

def hero():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="320" viewBox="0 0 1200 320" role="img" aria-label="M4ster — Game Programmer banner">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{INK}"/><stop offset=".55" stop-color="#101828"/><stop offset="1" stop-color="#161233"/></linearGradient>
<linearGradient id="ttl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{INDIGO}"/></linearGradient>
<radialGradient id="orb"><stop offset="0" stop-color="{CYAN}" stop-opacity=".55"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
<radialGradient id="orb2"><stop offset="0" stop-color="{INDIGO}" stop-opacity=".5"/><stop offset="1" stop-color="{INDIGO}" stop-opacity="0"/></radialGradient>
</defs>
<rect width="1200" height="320" rx="18" fill="url(#bg)"/>
<circle cx="1050" cy="60" r="230" fill="url(#orb)"><animate attributeName="cy" values="60;110;60" dur="7s" repeatCount="indefinite"/></circle>
<circle cx="120" cy="290" r="210" fill="url(#orb2)"><animate attributeName="cy" values="290;240;290" dur="9s" repeatCount="indefinite"/></circle>
<g stroke="{EDGE}" stroke-width="1" opacity=".7">{''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="320"/>' for x in range(0,1201,80))}</g>
<text x="70" y="128" font-family="{FONT}" font-size="86" font-weight="800" fill="url(#ttl)" letter-spacing="2">M4STER</text>
<text x="74" y="176" font-family="{FONT}" font-size="30" font-weight="600" fill="{TEXT}">Game Programmer · Unity · Unreal Engine 5 · Native Apps</text>
<text x="74" y="220" font-family="{MONO}" font-size="21" fill="{MUTED}">211 shipped projects · physics-driven multiplayer · AI tooling</text>
<g font-family="{MONO}" font-size="17">
<rect x="74" y="246" width="150" height="34" rx="17" fill="{PANEL}" stroke="{CYAN}"/><text x="149" y="269" text-anchor="middle" fill="{CYAN}">C++ / UE5</text>
<rect x="238" y="246" width="140" height="34" rx="17" fill="{PANEL}" stroke="{INDIGO}"/><text x="308" y="269" text-anchor="middle" fill="{INDIGO}">C# / Unity</text>
<rect x="392" y="246" width="170" height="34" rx="17" fill="{PANEL}" stroke="{EDGE}"/><text x="477" y="269" text-anchor="middle" fill="{TEXT}">Swift · Kotlin</text>
<rect x="576" y="246" width="160" height="34" rx="17" fill="{PANEL}" stroke="{EDGE}"/><text x="656" y="269" text-anchor="middle" fill="{TEXT}">TypeScript</text>
</g>
<g font-family="{MONO}" font-size="20" fill="{CYAN}" opacity=".85">
<text x="1010" y="150">@</text><text x="1050" y="190" fill="{INDIGO}">#</text><text x="980" y="225" fill="#f59e0b">$</text><text x="1085" y="245" fill="#34d399">g</text>
<animate attributeName="opacity" values=".85;.35;.85" dur="3.2s" repeatCount="indefinite"/>
</g>
</svg>'''

def terminal():
    lines = [
        ("$ whoami", CYAN), ("m4ster — game programmer, Ontario, Canada", TEXT),
        ("$ ls ~/shipped | wc -l", CYAN), ("211 projects live — games, apps, tools, automations", TEXT),
        ("$ ./build --all-platforms", CYAN), ("Unity · Unreal 5.6 · Swift · Kotlin · TypeScript ... OK", "#34d399"),
        ("$ motto", CYAN), ('"ship it, verify it live, keep every surface latest"', INDIGO),
    ]
    body, y = "", 92
    for i, (t, c) in enumerate(lines):
        body += (f'<text x="42" y="{y}" font-family="{MONO}" font-size="20" fill="{c}" opacity="0">'
                 f'{html.escape(t)}<animate attributeName="opacity" values="0;1" begin="{0.4+i*0.7:.1f}s" dur="0.3s" fill="freeze"/></text>')
        y += 34
    body += (f'<rect x="42" y="{y-16}" width="12" height="22" fill="{CYAN}">'
             f'<animate attributeName="opacity" values="1;0;1" dur="1s" begin="{0.4+len(lines)*0.7:.1f}s" repeatCount="indefinite"/></rect>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{y+36}" viewBox="0 0 1200 {y+36}" role="img" aria-label="Animated developer terminal">
<rect width="1200" height="{y+36}" rx="16" fill="{INK}" stroke="{EDGE}"/>
<circle cx="34" cy="34" r="8" fill="#f87171"/><circle cx="62" cy="34" r="8" fill="#fbbf24"/><circle cx="90" cy="34" r="8" fill="#34d399"/>
<text x="600" y="41" text-anchor="middle" font-family="{MONO}" font-size="17" fill="{MUTED}">m4ster@github: ~/profile</text>
{body}</svg>'''

def stats_svg(c, contrib, prs, proj):
    items = [("Shipped Projects", proj, CYAN), ("Commits", c, INDIGO),
             ("Contributions", contrib, "#34d399"), ("PRs Merged", prs, "#f59e0b")]
    cells = ""
    for i, (label, val, col) in enumerate(items):
        x = 30 + i * 142
        cells += (f'<text x="{x+62}" y="88" text-anchor="middle" font-family="{FONT}" font-size="38" font-weight="800" fill="{col}">{val:,}</text>'
                  f'<text x="{x+62}" y="122" text-anchor="middle" font-family="{FONT}" font-size="15" fill="{MUTED}">{label}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="600" height="190" viewBox="0 0 600 190" role="img" aria-label="GitHub statistics">
<rect width="600" height="190" rx="14" fill="{PANEL}" stroke="{EDGE}"/>
<text x="30" y="42" font-family="{FONT}" font-size="20" font-weight="700" fill="{TEXT}">GitHub in Numbers</text>
{cells}
<text x="30" y="162" font-family="{MONO}" font-size="13" fill="{MUTED}">auto-updated daily from the live portfolio stats</text>
</svg>'''

def langs_svg():
    langs = [("C++", .92, "#00599C"), ("C#", .86, "#512BD4"), ("TypeScript", .78, "#3178C6"),
             ("Kotlin", .62, "#7F52FF"), ("Swift", .55, "#F05138"), ("Python", .48, "#3776AB")]
    rows, y = "", 74
    for name, frac, col in langs:
        rows += (f'<text x="30" y="{y+5}" font-family="{FONT}" font-size="16" fill="{TEXT}">{name}</text>'
                 f'<rect x="140" y="{y-9}" width="400" height="14" rx="7" fill="{EDGE}"/>'
                 f'<rect x="140" y="{y-9}" width="{int(400*frac)}" height="14" rx="7" fill="{col}">'
                 f'<animate attributeName="width" values="0;{int(400*frac)}" dur="1.2s" fill="freeze"/></rect>')
        y += 30
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="600" height="270" viewBox="0 0 600 270" role="img" aria-label="Most used languages">
<rect width="600" height="270" rx="14" fill="{PANEL}" stroke="{EDGE}"/>
<text x="30" y="42" font-family="{FONT}" font-size="20" font-weight="700" fill="{TEXT}">Most Used Languages</text>
{rows}</svg>'''

def ascii_game():
    # Self-playing Glyphwild ASCII frames: @ hero walks, g goblin chases, $ treasure.
    base = [
        "########################",
        "#......#.......#.......#",
        "#..T...#...~~..#...$...#",
        "#......D...~~..D.......#",
        "#......#.......#...g...#",
        "###.####...#...####.####",
        "#..........#...........#",
        "#...^......#.....T.....#",
        "#..........D...........#",
        "########################",
    ]
    hero_path = [(2,8),(3,8),(4,8),(5,8),(6,8),(7,8),(8,8),(9,8),(10,8),(10,7),(10,6),(11,6),(12,6),(13,6),(14,6),(15,6),(16,6),(17,6),(18,6),(19,6),(20,6),(20,5),(20,4),(20,3),(20,2),(19,2),(18,2)]
    gob_path  = [(19,4),(19,5),(18,5),(17,5),(17,6),(16,6),(15,6),(14,6),(13,6),(12,6),(11,6),(10,6),(10,5),(10,4),(10,3),(11,3),(12,3),(13,3),(14,3),(15,3),(16,3),(17,3),(18,3),(18,2),(18,1),(18,1),(18,1)]
    frames, n = "", len(hero_path)
    dur = n * 0.45
    for i in range(n):
        grid = [list(r) for r in base]
        gx, gy = gob_path[i]; hx, hy = hero_path[i]
        if grid[gy][gx] in ".$": grid[gy][gx] = "g"
        grid[hy][hx] = "@"
        txt = ""
        for r, row in enumerate(grid):
            line = html.escape("".join(row))
            txt += f'<text x="40" y="{86+r*30}" font-family="{MONO}" font-size="26" fill="#34d399" xml:space="preserve">{line}</text>'
        begin = i * 0.45
        frames += (f'<g opacity="0">{txt}<animate attributeName="opacity" '
                   f'values="0;1;1;0" keyTimes="0;0.02;{0.45/dur:.4f};{0.5/dur:.4f}" '
                   f'begin="{begin:.2f}s" dur="{dur:.2f}s" repeatCount="indefinite"/></g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="520" height="430" viewBox="0 0 520 430" role="img" aria-label="Animated ASCII game — Glyphwild self-playing">
<rect width="520" height="430" rx="14" fill="{INK}" stroke="{EDGE}"/>
<text x="40" y="42" font-family="{MONO}" font-size="20" font-weight="700" fill="{CYAN}">M4STER GLYPHWILD — ASCII</text>
{frames}
<text x="40" y="408" font-family="{MONO}" font-size="15" fill="{MUTED}">@ you · g goblin · $ treasure — click to play for real</text>
</svg>'''

if __name__ == "__main__":
    c, contrib, prs, proj = stats()
    write("hero.svg", hero()); write("terminal.svg", terminal())
    write("stats.svg", stats_svg(c, contrib, prs, proj))
    write("top-langs.svg", langs_svg()); write("ascii-game.svg", ascii_game())
    print(c, contrib, prs, proj)
