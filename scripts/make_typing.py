"""Typing line: each sentence is typed, held, then replaced by the next one."""
from html import escape

from common import ORANGE, save

LINES = [
    "Hi, I'm Elliot! 👋",
    "Microsoft MVP for Microsoft 365 Copilot",
    "I build agents in Copilot Studio",
    "I teach Copilot new skills",
    "Based in Lausanne, Switzerland",
]

WIDTH, HEIGHT = 900, 60
SECONDS_PER_LINE = 4
TOTAL = SECONDS_PER_LINE * len(LINES)

slot = 100 / len(LINES)      # share of the loop each line gets, in percent
typed = slot * 0.40          # fully typed at this point
erased = slot * 0.85         # starts to erase at this point
gone = slot * 0.97           # fully erased

HIDDEN = "clip-path: inset(-10px 100% -10px 0)"
SHOWN = "clip-path: inset(-10px -5px -10px 0)"

style = f"""<style>
text {{
  font: 30px Consolas, 'Cascadia Code', 'SF Mono', Menlo, monospace;
  fill: {ORANGE}; text-anchor: middle; dominant-baseline: middle;
  {HIDDEN}; animation: type {TOTAL}s infinite;
}}
@keyframes type {{
  0% {{ {HIDDEN}; animation-timing-function: steps(30) }}
  {typed:.2f}% {{ {SHOWN} }}
  {erased:.2f}% {{ {SHOWN}; animation-timing-function: steps(30) }}
  {gone:.2f}%, 100% {{ {HIDDEN} }}
}}
@media (prefers-reduced-motion: reduce) {{
  text {{ animation: none }}
  text:first-of-type {{ {SHOWN} }}
}}
</style>"""

parts = [style]
for number, line in enumerate(LINES):
    delay = number * SECONDS_PER_LINE
    parts.append(
        f'<text x="{WIDTH / 2}" y="{HEIGHT / 2}" style="animation-delay: {delay}s">{escape(line)}</text>'
    )
save("typing.svg", WIDTH, HEIGHT, parts)
