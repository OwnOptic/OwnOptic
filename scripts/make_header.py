"""Header banner: Copilot in the middle, the tools it works with around it."""
from common import NAVY, ORANGE, icon, save

WIDTH, HEIGHT = 1200, 340
HUB = (935, 170)

# icon, label, centre x, centre y
TOOLS = [
    ("copilot-studio", "Copilot Studio", 765, 94),
    ("github-copilot", "GitHub Copilot", 935, 70),
    ("foundry", "Microsoft Foundry", 1105, 94),
    ("power-automate", "Power Automate", 765, 246),
    ("dataverse", "Dataverse", 935, 270),
    ("teams", "Teams", 1105, 246),
]

THEMES = {
    "light": {
        "from": "#FFFFFF", "to": "#FDF1E9", "border": "#E5E7EB",
        "name": NAVY, "role": "#C2500D", "text": "#4B5563", "line": NAVY,
    },
    "dark": {
        "from": NAVY, "to": "#1B2633", "border": NAVY,
        "name": "#FFFFFF", "role": "#FF8A45", "text": "#C9D3DE", "line": ORANGE,
    },
}

STYLE = """<style>
text { font-family: 'Segoe UI', Inter, Helvetica, Arial, sans-serif }
.pulse { transform-box: fill-box; transform-origin: center; animation: pulse 2.6s ease-out infinite }
.flow { stroke-dasharray: 6 8; animation: flow 1.2s linear infinite }
@keyframes pulse { from { opacity: .7; transform: scale(1) } to { opacity: 0; transform: scale(1.5) } }
@keyframes flow { to { stroke-dashoffset: -14 } }
@media (prefers-reduced-motion: reduce) { .pulse, .flow { animation: none } }
</style>"""


def tile(name, x, y, size):
    half = size / 2
    return (
        f'<rect x="{x - half}" y="{y - half}" width="{size}" height="{size}" rx="{size / 4}" '
        f'fill="#FFFFFF" stroke="#D5DBE2" stroke-width="1.5"/>'
        + icon(name, x, y, size * 0.62)
    )


def build(theme_name, theme):
    hub_x, hub_y = HUB
    parts = [
        STYLE,
        '<defs><linearGradient id="background" x2="1" y2="1">'
        f'<stop stop-color="{theme["from"]}"/><stop offset="1" stop-color="{theme["to"]}"/>'
        "</linearGradient></defs>",
        f'<rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="16" '
        f'fill="url(#background)" stroke="{theme["border"]}" stroke-width="2"/>',
        f'<rect x="64" y="78" width="56" height="6" rx="3" fill="{ORANGE}"/>',
        f'<text x="64" y="148" font-size="58" font-weight="700" fill="{theme["name"]}">Elliot Margot</text>',
        f'<text x="64" y="194" font-size="25" font-weight="600" fill="{theme["role"]}">'
        "Microsoft MVP · Microsoft 365 Copilot &amp; Copilot Studio</text>",
        f'<text x="64" y="236" font-size="21" fill="{theme["text"]}">I build Copilot agents that do real work,</text>',
        f'<text x="64" y="265" font-size="21" fill="{theme["text"]}">from first idea to production.</text>',
    ]
    for _, _, x, y in TOOLS:
        parts.append(
            f'<path class="flow" d="M{hub_x} {hub_y} L{x} {y}" '
            f'stroke="{theme["line"]}" stroke-width="2.5" stroke-opacity=".55"/>'
        )
    parts.append(
        f'<rect class="pulse" x="{hub_x - 44}" y="{hub_y - 44}" width="88" height="88" rx="22" '
        f'fill="none" stroke="{ORANGE}" stroke-width="3"/>'
    )
    parts.append(tile("copilot", hub_x, hub_y, 88))
    for name, label, x, y in TOOLS:
        parts.append(tile(name, x, y, 56))
        label_y = y - 38 if y < hub_y else y + 48   # outside, clear of the lines
        parts.append(
            f'<text x="{x}" y="{label_y}" font-size="15" font-weight="600" '
            f'text-anchor="middle" fill="{theme["text"]}">{label}</text>'
        )
    save(f"header-{theme_name}.svg", WIDTH, HEIGHT, parts)


for theme_name, theme in THEMES.items():
    build(theme_name, theme)
