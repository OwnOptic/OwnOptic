"""Animated terminal: a short, looping chat with an agent. Writes assets/terminal.svg."""
import sys
from xml.sax.saxutils import escape

FS = 17; CW = FS * 0.56; W = 900; TOP = 78; STEP = 27
TYPE = 0.045
# (kind, text, colour) kind: cmd = typed after prompt, out = appears at once, gap = pause in seconds
script = [
    ("cmd", 'claude "my flow failed at 3am. again."'),
    ("gap", 0.5),
    ("out", "🤖 Found it: the SharePoint trigger got throttled.", "#E6EDF3"),
    ("out", "🔧 Retry policy added, flow re-run ... ✅ Succeeded", "#3FB950"),
    ("gap", 1.0),
    ("cmd", "copilot-studio publish helpdesk-agent --preflight"),
    ("gap", 0.4),
    ("out", "✓ 12 topics   ✓ 4 knowledge sources   ✓ 0 high risks", "#9AA7B4"),
    ("out", "🚀 Live in Teams. Users already asking it about printers.", "#F26F21"),
    ("gap", 1.0),
    ("cmd", "coffee --refill"),
    ("gap", 0.5),
    ("out", "☕ Out of coffee. Escalating to a human ... 👋 that's me.", "#E6EDF3"),
    ("gap", 3.5),
]
# timeline
t = 0.8; items = []; row = 0
for s in script:
    if s[0] == "gap":
        t += s[1]; continue
    if s[0] == "cmd":
        items.append(("cmd", row, t, s[1])); t += len(s[1]) * TYPE + 0.2
    else:
        items.append(("out", row, t, s[1], s[2])); t += 0.35
    row += 1
T = round(t, 2)
H = TOP + row * STEP + 30

def kt(x): return f"{min(max(x / T, 0), 1):.4f}"

o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
     '<style>.m{font-family:Consolas,"Cascadia Code","SF Mono",Menlo,monospace;font-size:%dpx}</style>' % FS,
     f'<rect width="{W}" height="{H}" rx="14" fill="#1B2633"/>',
     f'<path d="M0 14 Q0 0 14 0 H{W-14} Q{W} 0 {W} 14 V44 H0 Z" fill="#2A3B4E"/>',
     '<circle cx="26" cy="22" r="7" fill="#FF5F57"/><circle cx="50" cy="22" r="7" fill="#FEBC2E"/><circle cx="74" cy="22" r="7" fill="#28C840"/>',
     f'<text class="m" x="{W/2}" y="27" text-anchor="middle" fill="#9AA7B4" font-size="14">elliot@lausanne: ~/agents</text>']
for i, it in enumerate(items):
    y = TOP + it[1] * STEP
    t0 = it[2]
    vis = f'<animate attributeName="opacity" values="0;1;0" keyTimes="0;{kt(t0)};{kt(T-0.15)}" dur="{T}s" calcMode="discrete" repeatCount="indefinite"/>'
    if it[0] == "out":
        o.append(f'<text class="m" x="28" y="{y}" fill="{it[4]}" opacity="0">{escape(it[3])}{vis}</text>')
    else:
        txt = it[3]; n = len(txt); x0 = 28 + 2 * CW
        o.append(f'<text class="m" x="28" y="{y}" fill="#F26F21" font-weight="700" opacity="0">${vis}</text>')
        times = [0] + [t0 + k * TYPE for k in range(1, n + 1)] + [T - 0.15]
        widths = [0] + [round(k * CW + 2, 1) for k in range(1, n + 1)] + [0]
        o.append(f'<clipPath id="c{i}"><rect x="{x0}" y="{y-FS}" height="{FS+8}" width="0">'
                 f'<animate attributeName="width" values="{";".join(map(str, widths))}" keyTimes="{";".join(kt(x) for x in times)}" dur="{T}s" calcMode="discrete" repeatCount="indefinite"/></rect></clipPath>')
        o.append(f'<text class="m" x="{x0}" y="{y}" fill="#E6EDF3" clip-path="url(#c{i})">{escape(txt)}</text>')
# blinking cursor on the last prompt line
y = TOP + row * STEP
o.append(f'<text class="m" x="28" y="{y}" fill="#F26F21" font-weight="700" opacity="0">$<animate attributeName="opacity" values="0;1;0" keyTimes="0;{kt(t-3.4)};{kt(T-0.15)}" dur="{T}s" calcMode="discrete" repeatCount="indefinite"/></text>')
o.append(f'<g opacity="0"><animate attributeName="opacity" values="0;1;0" keyTimes="0;{kt(t-3.4)};{kt(T-0.15)}" dur="{T}s" calcMode="discrete" repeatCount="indefinite"/><rect x="{28+2*CW}" y="{y-FS+3}" width="{CW}" height="{FS}" fill="#F26F21"><animate attributeName="opacity" values="1;0" dur="1s" calcMode="discrete" repeatCount="indefinite"/></rect></g>')
o.append('</svg>')
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(o))
print(T, H)
