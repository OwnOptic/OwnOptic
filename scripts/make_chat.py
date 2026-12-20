"""Copilot chat: a conversation that scrolls by message by message, in a loop."""
from html import escape

from common import NAVY, icon, save

# who, lines of text
CHAT = [
    ("me", ["My flow failed at 3 in the morning. Again."]),
    ("copilot", ["Found it: SharePoint throttled the trigger.",
                 "I added a retry policy and ran it again. ✅ Succeeded"]),
    ("me", ["Nice. Publish the helpdesk agent to Teams."]),
    ("copilot", ["Done 🚀 People are already asking it about printers."]),
    ("me", ["Is it any good with printers?"]),
    ("copilot", ["\"Is it plugged in?\" solved 9 tickets out of 10. 🖨️"]),
    ("me", ["Summarize my unread emails."]),
    ("copilot", ["148 emails, 3 need you.",
                 "The other 145 are people replying \"Thanks!\" to everyone."]),
    ("me", ["Who named this flow \"final_v2_REAL_final\"?"]),
    ("copilot", ["You did. On a Friday, at 6 in the evening. 👀"]),
    ("me", ["Let's never speak of it again. And my coffee?"]),
    ("copilot", ["Connecting to the coffee machine ... ☕ Brewing."]),
]

# Timing, in seconds
REPLY_AFTER = 1.4            # Copilot answers this long after my message
READ_LINE = 1.9              # reading time for each line Copilot writes
PAUSE_AT_END = 4
FADE = 0.4

# Sizes, in pixels
WIDTH, HEIGHT = 900, 480
TITLE_HEIGHT = 64
FONT_SIZE = 19
LINE_HEIGHT = 28
PADDING = 18
GAP = 16
CHARACTER_WIDTH = 9.6        # average, used to size the bubbles

THEMES = {
    "light": {"page": "#FFFFFF", "border": "#D5DBE2", "bubble": "#F1F4F7", "text": NAVY},
    "dark": {"page": "#1B2633", "border": NAVY, "bubble": NAVY, "text": "#F1F4F7"},
}


def plan():
    """Work out when each message appears, where it sits and how far to scroll."""
    messages = []
    time, y = 0, TITLE_HEIGHT + GAP
    for who, lines in CHAT:
        height = len(lines) * LINE_HEIGHT + PADDING
        scroll = max(0, y + height + GAP - HEIGHT)
        messages.append({"who": who, "lines": lines, "time": time,
                         "y": y, "height": height, "scroll": scroll})
        time += REPLY_AFTER if who == "me" else READ_LINE * len(lines) + 0.6
        y += height + GAP
    return messages, time + PAUSE_AT_END


def animations(messages, loop):
    """One fade per message, plus one scroll for the whole conversation."""
    def percent(seconds):
        return f"{100 * seconds / loop:.2f}%"

    rules = []
    scroll_steps = ["0% { transform: translateY(0) }"]
    previous = 0
    for number, message in enumerate(messages):
        start, end = message["time"], message["time"] + FADE
        rules.append(
            f"@keyframes message{number} {{ 0%, {percent(start)} {{ opacity: 0 }} "
            f"{percent(end)}, 98% {{ opacity: 1 }} 100% {{ opacity: 0 }} }}\n"
            f".message{number} {{ animation: message{number} {loop:.1f}s infinite }}"
        )
        if message["scroll"] != previous:
            scroll_steps.append(f"{percent(start)} {{ transform: translateY(-{previous}px) }}")
            scroll_steps.append(f"{percent(end)} {{ transform: translateY(-{message['scroll']}px) }}")
            previous = message["scroll"]
    scroll_steps.append(f"100% {{ transform: translateY(-{previous}px) }}")
    rules.append("@keyframes scroll { " + "\n".join(scroll_steps) + " }")
    rules.append(f".scroll {{ transform: translateY(-{previous}px); animation: scroll {loop:.1f}s infinite }}")
    return "\n".join(rules)


def bubble(number, message, theme):
    """Draw one message: mine on the right, Copilot's on the left with its icon."""
    mine = message["who"] == "me"
    y, lines = message["y"], message["lines"]
    width = max(len(line) for line in lines) * CHARACTER_WIDTH + 2 * PADDING
    x = WIDTH - 32 - width if mine else 84
    fill = "#C2500D" if mine else theme["bubble"]
    color = "#FFFFFF" if mine else theme["text"]

    parts = [f'<g class="message{number}">']
    if not mine:
        parts.append(icon("copilot", 52, y + 23, 32))
    parts.append(
        f'<rect x="{x:.0f}" y="{y}" width="{width:.0f}" height="{message["height"]}" rx="14" fill="{fill}"/>'
    )
    for row, line in enumerate(lines):
        text_y = y + 30 + row * LINE_HEIGHT
        parts.append(f'<text x="{x + PADDING:.0f}" y="{text_y}" fill="{color}">{escape(line)}</text>')
    parts.append("</g>")
    return "\n".join(parts)


def build(theme_name, theme):
    messages, loop = plan()
    parts = [
        f"<style>\ntext {{ font: {FONT_SIZE}px 'Segoe UI', Inter, Helvetica, Arial, sans-serif }}\n"
        f"{animations(messages, loop)}\n"
        "@media (prefers-reduced-motion: reduce) { g { animation: none !important } }\n</style>",
        f'<clipPath id="window"><rect y="{TITLE_HEIGHT + 1}" width="{WIDTH}" '
        f'height="{HEIGHT - TITLE_HEIGHT - 3}"/></clipPath>',
        f'<rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="16" '
        f'fill="{theme["page"]}" stroke="{theme["border"]}" stroke-width="2"/>',
        icon("copilot", 48, 34, 30),
        f'<text x="74" y="41" style="font-weight: 600" fill="{theme["text"]}">A normal Tuesday with Copilot</text>',
        f'<path d="M1 {TITLE_HEIGHT} H{WIDTH - 1}" stroke="{theme["border"]}" stroke-width="2"/>',
        '<g clip-path="url(#window)"><g class="scroll">',
        *[bubble(number, message, theme) for number, message in enumerate(messages)],
        "</g></g>",
    ]
    save(f"chat-{theme_name}.svg", WIDTH, HEIGHT, parts)
    print(f"loop: {loop:.1f} seconds")


for theme_name, theme in THEMES.items():
    build(theme_name, theme)
