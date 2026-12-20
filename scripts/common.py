"""Shared helpers for the profile images."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS = ROOT / "scripts" / "icons"

ORANGE = "#F26F21"
NAVY = "#2A3B4E"


def icon(name, center_x, center_y, size, color=NAVY):
    """Return a product icon as inline SVG, centred on a point."""
    svg = (ICONS / f"{name}.svg").read_text(encoding="utf-8")
    view_box = re.search(r'viewBox="([^"]+)"', svg).group(1)
    body = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1)
    body = re.sub(r"<title>.*?</title>", "", body)

    # Prefix the ids: several icons share one file and must not clash.
    body = re.sub(r'\bid="', f'id="{name}-', body)
    body = body.replace("url(#", f"url(#{name}-")
    body = body.replace('href="#', f'href="#{name}-')

    # The GitHub Copilot icon has no colour of its own.
    fill = color if name == "github-copilot" else "none"
    x = center_x - size / 2
    y = center_y - size / 2
    return (
        f'<svg x="{x}" y="{y}" width="{size}" height="{size}" '
        f'viewBox="{view_box}" fill="{fill}" fill-rule="evenodd">{body}</svg>'
    )


def save(name, width, height, parts):
    """Write one image into assets/."""
    opening = (
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{width}" height="{height}" viewBox="0 0 {width} {height}">'
    )
    text = "\n".join([opening, *parts, "</svg>\n"])
    (ASSETS / name).write_text(text, encoding="utf-8", newline="\n")
    print(f"{name}: {len(text) // 1024} KB")
