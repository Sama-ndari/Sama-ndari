"""Draws the profile: a gamer in front of a Linux desktop, in two versions, wide
and phone. Run it from anywhere, then commit .github/assets:

    python3 tools/draw.py
"""

from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / ".github" / "assets"
MONO = "ui-monospace,'JetBrains Mono','DejaVu Sans Mono',Menlo,Consolas,monospace"

NAME = "Jules César Junior NDAYISENGA"
FACTS = [
    ("OS", "Kali Linux"),
    ("Shell", "zsh"),
    ("Role", "AI Engineer"),
    ("Work", "Asyst Resources"),
    ("Founder", "Ijwi ry'Ikirundi AI"),
    ("Code", "Python, TypeScript, NestJS, Dart"),
    ("Before", "Emergency Medicine"),
    ("Goal", "Building AI for Africa"),
]
ALT = f"{NAME}. " + ". ".join(f"{key}: {value}" for key, value in FACTS) + "."

SCREEN = "#080c12"
TEXT, SOFT = "#f0f6fc", "#9198a1"
# From the avatar: the light of the eyes, red, and gold. The wall is GitHub's own.
USER, HOST, KEY = "#38e1d2", "#ff6b52", "#ffc04a"
SWATCHES = ["#8c1a12", "#c8281a", "#e8541f", "#ffb52e", "#ffd36b", "#8fe9dd", "#38e1d2"]

# The penguin wears the armour of the avatar: K red, G gold, E light, O beak
PENGUIN = """
....KKKKKK....
...KKGGGGKK...
...KGGGGGGK...
...KEEGGEEK...
...KGOOOOGK...
...KKGOOGKK...
..KKKKKKKKKK..
.KKKKKEEKKKKK.
.KKGKKEEKKGKK.
KKKGGKKKKGGKKK
KKKKGGGGGGKKKK
GG.KKGGGGKK.GG
...KKKKKKKK...
..GGGK..KGGG..
..GGGG..GGGG..
""".split()
INKS = {"K": "#b3261a", "G": "#f0a92b", "E": "#7ff5e6", "O": "#ff7a1c"}

STYLE = """
.cursor{animation:blink 1.1s steps(1) infinite}
.rgb{animation:rgb 9s linear infinite}
.late{animation-delay:-3s}
.later{animation-delay:-6s}
.fan{animation:spin 2.4s linear infinite;transform-box:fill-box;transform-origin:center}
.light{animation:glow 3s ease-in-out infinite}
.head{animation:nod 3.2s ease-in-out infinite}
@keyframes blink{50%{opacity:0}}
@keyframes rgb{0%,100%{color:#ffb52e}20%{color:#ff6a2b}40%{color:#e8321f}60%{color:#ff6a2b}80%{color:#ffd36b}}
@keyframes spin{to{transform:rotate(360deg)}}
.glow{animation:glow 6s ease-in-out infinite}
@keyframes glow{50%{opacity:.65}}
@keyframes nod{50%{transform:translateY(3px)}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def text(x, y, parts, size, anchor="start"):
    """One line of (words, colour, is bold)."""
    spans = "".join(
        f'<tspan fill="{ink}"{" font-weight=\"700\"" if bold else ""}>{escape(words)}</tspan>'
        for words, ink, bold in parts
    )
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" '
            f'xml:space="preserve">{spans}</text>')


def penguin(x, y, size):
    """The pixel penguin; its eyes and its chest glow."""
    pixels = []
    for row, line in enumerate(PENGUIN):
        start = 0
        while start < len(line):
            end = start
            while end < len(line) and line[end] == line[start]:
                end += 1
            if line[start] != ".":
                pixels.append(
                    f'<rect x="{x + start * size}" y="{y + row * size}" '
                    f'width="{(end - start) * size}" height="{size}" fill="{INKS[line[start]]}"/>')
            start = end
    lights = (f'<g class="light" fill="#c9fff7"><rect x="{x + 4 * size}" y="{y + 3 * size}" width="{2 * size}" height="{size}"/>'
            f'<rect x="{x + 8 * size}" y="{y + 3 * size}" width="{2 * size}" height="{size}"/><rect x="{x + 6 * size}" y="{y + 7 * size}" width="{2 * size}" height="{2 * size}"/></g>')
    return f'<g shape-rendering="crispEdges">{"".join(pixels)}{lights}</g>'


def room(width, height, desk):
    """Dark wall lit by the screen, LED tiles, and the desk."""
    tiles = "".join(
        f'<path class="rgb {pace}" color="#ffb52e" fill="currentColor" opacity="{shade}" '
        f'd="M{x} {y}l22 -13 22 13v25l-22 13 -22 -13z"/>'
        for x, y, pace, shade in ((24, 84, "", .9), (70, 84, "late", .55), (47, 123, "later", .75),
                                  (width - 114, 84, "late", .9), (width - 68, 84, "", .55),
                                  (width - 91, 123, "later", .75))) if width > 600 else ""
    return (f'<rect width="{width}" height="{height}" fill="#0d1117"/>'
            f'<ellipse class="glow" cx="{width / 2}" cy="{desk - 210}" '
            f'rx="{width * .62}" ry="{desk * .72}" fill="url(#glow)"/>{tiles}'
            f'<rect y="{desk}" width="{width}" height="{height - desk}" fill="#070a0f"/>'
            f'<rect class="rgb late" color="#ff6a2b" y="{desk}" width="{width}" height="5" '
            f'fill="currentColor"/>')


def monitor(x, y, w, h, desk):
    """The frame of the screen and its foot."""
    middle = x + w / 2
    return (f'<path fill="#151b23" d="M{middle - 34} {y + h}h68l10 {desk - y - h - 8}h40v8h-168v-8h40z"/>'
            f'<rect class="rgb" color="#ffb52e" x="{x - 13}" y="{y - 13}" width="{w + 26}" '
            f'height="{h + 26}" rx="20" fill="none" stroke="currentColor" stroke-width="3"/>'
            f'<rect x="{x - 9}" y="{y - 9}" width="{w + 18}" height="{h + 18}" rx="16" fill="#05060c"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{SCREEN}"/>')


def fan(x, y, pace):
    blades = "".join(f'<path d="M0 0Q14 -16 4 -27Q-10 -22 0 0Z" transform="rotate({turn})"/>'
                     for turn in range(0, 360, 60))
    return (f'<g class="rgb {pace}" color="#ff6a2b" transform="translate({x} {y})">'
            f'<circle r="33" fill="#070a0f" stroke="currentColor" stroke-width="5"/>'
            f'<g class="fan" fill="currentColor" opacity=".8"><circle r="28" fill="none"/>{blades}</g>'
            f'</g>')


def tower(x, y):
    """The computer, with its three fans."""
    return (f'<rect x="{x}" y="{y}" width="98" height="262" rx="10" fill="#151b23" stroke="#3d444d" '
            f'stroke-width="3"/>{fan(x + 49, y + 48, "")}{fan(x + 49, y + 129, "late")}'
            f'{fan(x + 49, y + 210, "later")}')


def controller(x, y):
    """A gamepad resting on the desk."""
    return (f'<g transform="translate({x} {y})"><path fill="#e9dcc0" d="M18 0h52c12 0 17 10 20 26 3 14 1 '
            f'22-7 22-7 0-11-6-17-14H22C16 42 12 48 5 48-3 48-5 40-2 26 1 10 6 0 18 0Z"/>'
            f'<path fill="#0d1117" d="M20 10h6v6h6v6h-6v6h-6v-6h-6v-6h6z"/>'
            f'<circle cx="62" cy="13" r="4" fill="#ff6a2b"/><circle cx="71" cy="20" r="4" fill="#38e1d2"/>'
            f'<circle cx="62" cy="27" r="4" fill="#ffb52e"/></g>')


def gamer(middle, top):
    """Seen from behind: hair, headset, hoodie, and the back of the chair."""
    head = (f'<g class="head"><rect x="-15" y="66" width="30" height="34" fill="#6d4330"/>'
            f'<ellipse cx="0" cy="44" rx="39" ry="42" fill="#141a22" stroke="#3d444d" stroke-width="2"/>'
            f'<path fill="none" stroke="#ffc04a" stroke-width="9" d="M-42 48C-46 -14 46 -14 42 48"/>'
            f'<rect x="-54" y="34" width="20" height="38" rx="9" fill="#ffc04a"/>'
            f'<rect x="34" y="34" width="20" height="38" rx="9" fill="#ffc04a"/>'
            f'<g class="rgb" color="#ff6a2b" fill="currentColor"><rect x="-56" y="41" width="7" height="24" rx="3"/>'
            f'<rect x="49" y="41" width="7" height="24" rx="3"/></g></g>')
    body = '<path fill="#7c1712" d="M-132 240C-130 132 -86 98 -34 90H34C86 98 130 132 132 240Z"/>'
    chair = ('<path fill="#10151d" stroke="#3d444d" stroke-width="3" d="M-74 240V138C-74 112 -58 104 -36 104H36'
             'C58 104 74 112 74 138V240Z"/><g class="rgb late" color="#ff6a2b" fill="currentColor">'
             '<path d="M-52 240V140q0-10 10-10h4V240Z"/><path d="M52 240V140q0-10 -10-10h-4V240Z"/></g>'
             '<rect x="-24" y="124" width="48" height="26" rx="8" fill="#151b23"/>')
    return f'<g transform="translate({middle} {top})">{body}{head}{chair}</g>'


def bar(x, y, w, is_phone):
    """Status bar of the desktop: workspaces, site, place."""
    boxes = "".join(
        f'<rect x="{x + 14 + index * 27}" y="{y + 9}" width="20" height="15" rx="5" '
        f'fill="{USER if index == 0 else "#3d444d"}"/>' for index in range(3 if is_phone else 5))
    site = [("samandari.dev", TEXT, True)]
    names = (text(x + w - 16, y + 22, site, 14, "end") if is_phone else
             text(x + w / 2, y + 22, site, 14, "middle")
             + text(x + w - 16, y + 22, [("Bujumbura", KEY, True)], 14, "end"))
    return (f'<path fill="#151b23" d="M{x} {y + 34}v-25q0-9 9-9h{w - 18}q9 0 9 9v25z"/>{boxes}{names}')


def prompt(x, y, command, size):
    return text(x, y, [("samandari", USER, True), ("@", SOFT, False), ("WaMandaranga", HOST, True),
                       (" ~ $ ", SOFT, False), (command, TEXT, True)], size)


def facts(x, y, size, step):
    """Name, facts and the row of colours, like fastfetch."""
    lines = [text(x, y, [(NAME, USER, True)], size)]
    for index, (key, value) in enumerate(FACTS):
        lines.append(text(x, y + (index + 1) * step + 5,
                          [(key.ljust(9), KEY, True), (value, TEXT, False)], size))
    top = y + (len(FACTS) + 1) * step - 5
    lines += [f'<rect x="{x + index * 28}" y="{top}" width="28" height="11" fill="{colour}"/>'
              for index, colour in enumerate(SWATCHES)]
    return "".join(lines)


def terminal(x, y, w, h, is_phone):
    """What the screen shows."""
    size = 16 if is_phone else 17
    left, end = x + 24, y + h - 20
    if is_phone:
        body = penguin(x + w // 2 - 63, y + 84, 9) + facts(left, y + 258, size, 27)
    else:
        body = penguin(x + 34, y + 128, 11) + facts(x + 224, y + 106, size, 26)
    # 27 letters of prompt, 0.602 em each in the usual monospace fonts.
    cursor = (f'<rect class="cursor" x="{left + 27 * size * .602:.0f}" y="{end - size * .85:.0f}" '
              f'width="{size * .55:.0f}" height="{size * 1.1:.0f}" fill="{TEXT}"/>')
    return (bar(x, y, w, is_phone) + prompt(left, y + 64, "fastfetch", size) + body
            + prompt(left, end, "", size) + cursor)


def picture(is_phone):
    """The whole scene."""
    width, height, desk = (520, 900, 690) if is_phone else (1000, 720, 545)
    screen = (30, 34, 460, 560) if is_phone else (148, 36, 704, 412)
    x, y, w, h = screen
    things = "" if is_phone else tower(884, desk - 258) + controller(34, desk - 40)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{escape(ALT)}" font-family="{MONO}">
<style>{STYLE}</style>
<defs><radialGradient id="glow"><stop offset="0" stop-color="#c42a18" stop-opacity=".62"/><stop offset=".6" stop-color="#5c130e" stop-opacity=".35"/><stop offset="1" stop-color="#5c130e" stop-opacity="0"/></radialGradient><clipPath id="edge"><rect width="{width}" height="{height}" rx="18"/></clipPath></defs>
<g clip-path="url(#edge)">
{room(width, height, desk)}
{monitor(x, y, w, h, desk)}
{terminal(x, y, w, h, is_phone)}
{things}
{gamer(width / 2, height - 236)}
</g>
</svg>
'''


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    for shape, is_phone in (("wide", False), ("phone", True)):
        (ASSETS / f"desktop-{shape}.svg").write_text(picture(is_phone), "utf-8")


if __name__ == "__main__":
    main()
