"""Copilot chat: a short conversation that appears message by message, in a loop."""
from html import escape

from common import NAVY, ORANGE, icon, save

# who, seconds before the message appears, lines of text
CHAT = [
    ("me", 0, ["My flow failed at 3 in the morning. Again."]),
    ("copilot", 1.8, ["Found it: SharePoint throttled the trigger.",
                      "I added a retry policy and ran it again. ✅ Succeeded"]),
    ("me", 4.5, ["Nice. Publish the helpdesk agent to Teams."]),
    ("copilot", 5.8, ["Done 🚀 People are already asking it about printers."]),
    ("me", 8.0, ["And my coffee?"]),
    ("copilot", 9.2, ["I have no tool for that. Escalating to a human: Elliot ☕"]),
]
LOOP = 16                    # seconds before the conversation starts over

WIDTH = 900
FONT_SIZE = 19
LINE_HEIGHT = 28
PADDING = 18
GAP = 16
CHARACTER_WIDTH = 9.6        # average, used to size the bubbles

THEMES = {
    "light": {"page": "#FFFFFF", "border": "#D5DBE2", "bubble": "#F1F4F7", "text": NAVY},
    "dark": {"page": "#1B2633", "border": NAVY, "bubble": NAVY, "text": "#F1F4F7"},
}


def keyframes(number, start):
    """Hide the message, show it at its time, keep it until the loop ends."""
    begin = 100 * start / LOOP
    return (
        f"@keyframes message{number} {{ 0%, {begin:.1f}% {{ opacity: 0 }} "
        f"{begin + 2:.1f}%, 97% {{ opacity: 1 }} 100% {{ opacity: 0 }} }}\n"
        f".message{number} {{ animation: message{number} {LOOP}s infinite }}"
    )


def build(theme_name, theme):
    rules = "\n".join(keyframes(i, start) for i, (_, start, _) in enumerate(CHAT))
    messages = []
    y = 82
    for number, (who, _, lines) in enumerate(CHAT):
        width = max(len(line) for line in lines) * CHARACTER_WIDTH + 2 * PADDING
        height = len(lines) * LINE_HEIGHT + PADDING
        mine = who == "me"
        x = WIDTH - 32 - width if mine else 84
        fill = "#C2500D" if mine else theme["bubble"]
        color = "#FFFFFF" if mine else theme["text"]

        messages.append(f'<g class="message{number}">')
        if not mine:
            messages.append(icon("copilot", 52, y + 23, 32))
        messages.append(f'<rect x="{x:.0f}" y="{y}" width="{width:.0f}" height="{height}" rx="14" fill="{fill}"/>')
        for row, line in enumerate(lines):
            text_y = y + 30 + row * LINE_HEIGHT
            messages.append(f'<text x="{x + PADDING:.0f}" y="{text_y}" fill="{color}">{escape(line)}</text>')
        messages.append("</g>")
        y += height + GAP

    height = y + 12
    parts = [
        f"<style>\ntext {{ font: {FONT_SIZE}px 'Segoe UI', Inter, Helvetica, Arial, sans-serif }}\n{rules}\n"
        "@media (prefers-reduced-motion: reduce) { g { animation: none !important } }\n</style>",
        f'<rect x="1" y="1" width="{WIDTH - 2}" height="{height - 2}" rx="16" '
        f'fill="{theme["page"]}" stroke="{theme["border"]}" stroke-width="2"/>',
        icon("copilot", 48, 34, 30),
        f'<text x="74" y="41" style="font-weight: 600" fill="{theme["text"]}">A normal Tuesday with Copilot</text>',
        f'<path d="M1 64 H{WIDTH - 1}" stroke="{theme["border"]}" stroke-width="2"/>',
        *messages,
    ]
    save(f"chat-{theme_name}.svg", WIDTH, height, parts)


for theme_name, theme in THEMES.items():
    build(theme_name, theme)
