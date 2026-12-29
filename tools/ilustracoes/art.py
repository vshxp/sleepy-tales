"""Ilustrações SVG (800x600) em estilo de livro infantil: contorno, sombreado e papel antigo."""
import math

W, H = 800, 600
OL = "#4a2f1d"
SW = 3.5
INK = OL
_n = [0]


def uid(p="i"):
    _n[0] += 1
    return f"{p}{_n[0]}"


def _hx(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    A, B = _hx(a), _hx(b)
    return "#" + "".join(f"{round(A[i] + (B[i] - A[i]) * t):02x}" for i in range(3))


def dk(c, t=.25):
    return mix(c, "#2b1408", t)


def lt(c, t=.4):
    return mix(c, "#fffaf0", t)


def _attrs(a):
    return " ".join(f'{k.rstrip("_").replace("_", "-")}="{v}"' for k, v in a.items())


def el(tag, **a):
    return f"<{tag} {_attrs(a)}/>"


def form(tag, fill, k=6, sw=SW, ol=True, **a):
    """Forma com sombra (luz vindo do alto à esquerda) e contorno."""
    out = ""
    if k:
        cid = uid("c")
        out += f'<clipPath id="{cid}">{el(tag, **a)}</clipPath>'
        out += el(tag, fill=dk(fill, .22), **a)
        out += f'<g clip-path="url(#{cid})"><g transform="translate({-k:.1f} {-k:.1f})">{el(tag, fill=fill, **a)}</g></g>'
    else:
        out += el(tag, fill=fill, **a)
    if ol:
        out += el(tag, fill="none", stroke=OL, stroke_width=sw, stroke_linejoin="round", stroke_linecap="round", **a)
    return out


def C(cx, cy, r, fill, k=None, **kw):
    return form("circle", fill, k=max(1.5, r * .22) if k is None else k, cx=cx, cy=cy, r=r, **kw)


def E(cx, cy, rx, ry, fill, k=None, **kw):
    return form("ellipse", fill, k=max(1.5, min(rx, ry) * .25) if k is None else k, cx=cx, cy=cy, rx=rx, ry=ry, **kw)


def P(d, fill, k=6, **kw):
    return form("path", fill, k=k, d=d, **kw)


def R(x, y, w, h, fill, rx=0, k=None, **kw):
    return form("rect", fill, k=max(1.5, min(w, h) * .16) if k is None else k, x=x, y=y, width=w, height=h, rx=rx, **kw)


def line(d, color=OL, w=SW, **kw):
    return el("path", d=d, fill="none", stroke=color, stroke_width=w, stroke_linecap="round", stroke_linejoin="round", **kw)


def hl(cx, cy, rx, ry, rot=-30, op=.6):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#fffdf5" opacity="{op}" transform="rotate({rot} {cx} {cy})"/>'


def g(x, y, s, body, flip=False):
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx} {s})">{body}</g>'


def cast(rx=50, ry=10, y=2):
    return f'<ellipse cx="0" cy="{y}" rx="{rx}" ry="{ry}" fill="#3a2410" opacity=".2"/>'


def eye(cx, cy, s=1, closed=False):
    if closed:
        return (line(f"M{cx - 7 * s},{cy} Q{cx},{cy + 6 * s} {cx + 7 * s},{cy}", w=3 * s)
                + line(f"M{cx + 6 * s},{cy + 1} l{3 * s},{3 * s}", w=2 * s))
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{6.5 * s}" ry="{8.5 * s}" fill="#2b1a12"/>'
            f'<circle cx="{cx - 2 * s}" cy="{cy - 3 * s}" r="{2.8 * s}" fill="#fff"/>'
            f'<circle cx="{cx + 2.4 * s}" cy="{cy + 3 * s}" r="{1.3 * s}" fill="#fff"/>')


def cheeks(x1, x2, y, r=7):
    return (f'<ellipse cx="{x1}" cy="{y}" rx="{r}" ry="{r * .65}" fill="#ff8a7a" opacity=".45"/>'
            f'<ellipse cx="{x2}" cy="{y}" rx="{r}" ry="{r * .65}" fill="#ff8a7a" opacity=".45"/>')


def smile(cx, cy, w=8, kind="smile"):
    if kind == "open":
        return (P(f"M{cx - w},{cy - 2} Q{cx},{cy + w * 1.4} {cx + w},{cy - 2} Z", "#8a2a2a", k=0, sw=2.5)
                + f'<ellipse cx="{cx}" cy="{cy + w * .55}" rx="{w * .45}" ry="{w * .25}" fill="#ff8f8f"/>')
    if kind == "o":
        return E(cx, cy + 3, w * .55, w * .7, "#8a2a2a", k=0, sw=2.5)
    if kind == "sad":
        return line(f"M{cx - w},{cy + 4} Q{cx},{cy - 4} {cx + w},{cy + 4}", w=3)
    return line(f"M{cx - w},{cy} Q{cx},{cy + w * .9} {cx + w},{cy}", w=3)


# ------------------------------------------------------------------ céu e chão
SKIES = {
    "day": ("#7fc2e6", "#fbe8bf"),
    "sunset": ("#f09a78", "#ffe3a6"),
    "night": ("#1d2457", "#4b3f86"),
    "rain": ("#8b95a6", "#d6d0c0"),
    "dawn": ("#b9a3e3", "#ffe3cf"),
}


def defs():
    return ('<defs>'
            '<radialGradient id="glow"><stop offset="0" stop-color="#fff1b8" stop-opacity=".95"/>'
            '<stop offset="1" stop-color="#fff1b8" stop-opacity="0"/></radialGradient>'
            '<radialGradient id="vig" cx=".5" cy=".5" r=".72"><stop offset=".62" stop-color="#7a4a1a" stop-opacity="0"/>'
            '<stop offset="1" stop-color="#5a3210" stop-opacity=".42"/></radialGradient>'
            '<filter id="paper" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" seed="7"/>'
            '<feColorMatrix values="0 0 0 0 .4 0 0 0 0 .26 0 0 0 0 .1 0 0 0 .32 0"/></filter>'
            '</defs>')


def sky(kind="day"):
    top, bottom = SKIES[kind]
    sid = uid("sky")
    out = (f'<linearGradient id="{sid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
           f'<stop offset="1" stop-color="{bottom}"/></linearGradient><rect width="{W}" height="{H}" fill="url(#{sid})"/>')
    if kind == "night":
        out += dots()
    elif kind in ("day", "dawn", "sunset"):
        tint = {"day": "#ffffff", "dawn": "#fff2f6", "sunset": "#fff0dc"}[kind]
        out += cloud(140, 95, .9, tint) + cloud(470, 70, .65, tint)
    return out


def dots():
    pts = [(80, 70), (190, 150), (320, 60), (560, 90), (700, 160), (740, 50), (120, 260), (660, 280), (450, 40), (260, 220), (380, 170), (610, 30)]
    return "".join(f'<circle cx="{x}" cy="{y}" r="{1.6 + (i % 3) * .7}" fill="#fff6d0" opacity=".9"/>' for i, (x, y) in enumerate(pts))


def _hills(y, amp, color, seed, ol=True, sw=3):
    a, b, c = (seed * 37) % 120, (seed * 53) % 90, (seed * 71) % 100
    d = f"M-20,{y + 10} C{120 + a},{y - amp} {240 + b},{y - amp * .3} {400 + c},{y - amp * .8} S{700 - a},{y - amp * .2} 820,{y - amp * .6} V620 H-20 Z"
    return P(d, color, k=8, sw=sw) if ol else el("path", d=d, fill=color)


def ground(color="#7cbf5e", dark="#5c9e48", y=470, far=None):
    far = far or mix(dark, "#cfe0d0", .45)
    out = _hills(y - 60, 60, far, 3, ol=False)
    out += "".join(f'<circle cx="{x}" cy="{y - 72 + (x % 37) // 4}" r="{10 + x % 7}" fill="{mix(far, "#3f6a3a", .25)}"/>' for x in (60, 95, 640, 672, 705))
    out += _hills(y - 22, 50, dark, 5, sw=2.5)
    out += _hills(y + 22, 42, color, 2)
    tuft = lt(color, .25)
    out += "".join(line(f"M{x},{y + 72 + (x * 7) % 30} l-5,-12 M{x},{y + 72 + (x * 7) % 30} l1,-15 M{x},{y + 72 + (x * 7) % 30} l7,-11", dk(color, .35), 2.5) for x in range(40, 800, 95))
    out += "".join(f'<circle cx="{x}" cy="{y + 95 + (x * 3) % 25}" r="3" fill="{tuft}"/>' for x in range(70, 800, 130))
    return out


def night_ground():
    return ground("#3a3a78", "#2a2860", far="#3a3570")


def indoor(wall="#e6d3b5", floor="#b07f52", stripe="#d8c19c"):
    wid = uid("wall")
    out = (f'<linearGradient id="{wid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{dk(wall, .18)}"/>'
           f'<stop offset="1" stop-color="{wall}"/></linearGradient><rect width="{W}" height="{H}" fill="url(#{wid})"/>')
    seam = mix(OL, wall, .55)
    for r in range(8):
        for x in range(-60, 860, 96):
            xx = x + (48 if r % 2 else 0)
            out += (f'<rect x="{xx + 3}" y="{8 + r * 58}" width="88" height="50" rx="9" fill="{stripe}" opacity=".75"/>'
                    f'<rect x="{xx + 3}" y="{8 + r * 58}" width="88" height="50" rx="9" fill="none" stroke="{seam}" stroke-width="2" opacity=".55"/>')
    out += f'<rect y="462" width="{W}" height="140" fill="{floor}"/>'
    out += "".join(line(f"M0,{y} H800", dk(floor, .25), 2.5) for y in (500, 540, 580))
    out += "".join(line(f"M{x},{462 + 38 * ((x // 160) % 3)} v38", dk(floor, .25), 2.5) for x in range(80, 800, 160))
    out += f'<rect y="452" width="{W}" height="14" fill="{dk(floor, .35)}"/>' + line("M0,452 H800", OL, 3) + line("M0,466 H800", OL, 2.5)
    out += f'<rect y="466" width="{W}" height="24" fill="#2b1408" opacity=".12"/>'
    return out


def sun(x=690, y=100, r=50):
    rays = "".join(P(f"M{x + math.cos(a) * (r + 8):.1f},{y + math.sin(a) * (r + 8):.1f} L{x + math.cos(a + .14) * (r + 34):.1f},{y + math.sin(a + .14) * (r + 34):.1f} L{x + math.cos(a + .28) * (r + 8):.1f},{y + math.sin(a + .28) * (r + 8):.1f} Z", "#f7b733", k=0, sw=2.5)
                   for a in [i * math.pi / 5 for i in range(10)])
    return (f'<circle cx="{x}" cy="{y}" r="{r * 2.1}" fill="url(#glow)"/>{rays}' + C(x, y, r, "#ffd23f", k=8)
            + eye(x - 16, y - 6, 1) + eye(x + 16, y - 6, 1) + cheeks(x - 28, x + 28, y + 10, 8) + smile(x, y + 12, 12))


def moon(x=650, y=110, r=55):
    mid = uid("m")
    return (f'<circle cx="{x}" cy="{y}" r="{r * 1.9}" fill="url(#glow)" opacity=".8"/>'
            f'<mask id="{mid}"><rect x="{x - r * 2}" y="{y - r * 2}" width="{r * 4}" height="{r * 4}" fill="#fff"/><circle cx="{x + r * .55}" cy="{y - r * .3}" r="{r * .86}" fill="#000"/></mask>'
            f'<g mask="url(#{mid})">{C(x, y, r, "#fff0b5", k=r * .15)}</g>'
            + line(f"M{x - r * .55},{y - r * .05} q5,5 10,0", w=3) + cheeks(x - r * .55, x - r * .55, y + r * .22, 6)
            + line(f"M{x - r * .62},{y + r * .4} q8,6 16,0", w=3))


def cloud(x, y, s=1, color="#ffffff"):
    d = "M-80,20 C-100,20 -100,-10 -78,-12 C-80,-40 -40,-50 -25,-30 C-15,-62 35,-62 42,-30 C62,-44 96,-30 86,-5 C106,0 102,22 80,22 Z"
    return g(x, y, s, P(d, color, k=8) + hl(-30, -22, 14, 6, -20, .7))


def rain_drops():
    out = ""
    for x in range(30, 800, 70):
        for y in (150 + (x * 7) % 90, 330 + (x * 3) % 80):
            out += P(f"M{x},{y} q-6,12 0,16 q6,-4 0,-16 Z", "#9fc0e8", k=0, sw=2)
    return out


def rainbow(x=400, y=470, r=330):
    cols = ["#e8605a", "#f39c4a", "#f6d356", "#86c96a", "#5aa9dd", "#9a7bd0"]
    out = "".join(f'<path d="M{x - (r - i * 20)},{y} A{r - i * 20},{r - i * 20} 0 0,1 {x + (r - i * 20)},{y}" stroke="{c}" stroke-width="20" fill="none" opacity=".92"/>'
                  for i, c in enumerate(cols))
    out += f'<path d="M{x - r - 10},{y} A{r + 10},{r + 10} 0 0,1 {x + r + 10},{y}" stroke="{OL}" stroke-width="3" fill="none"/>'
    out += f'<path d="M{x - r + 110},{y} A{r - 110},{r - 110} 0 0,1 {x + r - 110},{y}" stroke="{OL}" stroke-width="3" fill="none"/>'
    return out + cloud(x - r + 20, y - 10, .6) + cloud(x + r - 20, y - 10, .6)


STAR_D = "M0,-22 L6.5,-7 L22,-6 L10,4 L14,20 L0,11 L-14,20 L-10,4 L-22,-6 L-6.5,-7 Z"


def star(x, y, s=1, color="#ffd94a", face=False):
    body = P(STAR_D, color, k=3, sw=2.5)
    if face:
        body += f'<circle cx="-4.5" cy="-1" r="1.8" fill="{OL}"/><circle cx="4.5" cy="-1" r="1.8" fill="{OL}"/>' + line("M-3,4 q3,3 6,0", w=1.8)
    return g(x, y, s, f'<circle r="26" fill="url(#glow)" opacity=".6"/>' + body)


def sparkle(x, y, s=1, color="#fff3a8"):
    return g(x, y, s, P("M0,-16 Q2,-2 16,0 Q2,2 0,16 Q-2,2 -16,0 Q-2,-2 0,-16Z", color, k=0, sw=2))


def heart(x, y, s=1, color="#ef5d7a"):
    return g(x, y, s, P("M0,13 C-22,-2 -15,-20 0,-9 C15,-20 22,-2 0,13Z", color, k=3, sw=2.5) + hl(-7, -7, 4, 2.5))


def note(x, y, s=1, color="#5b3f8f"):
    return g(x, y, s, E(0, 0, 10, 7.5, color, k=0, sw=2.5, transform="rotate(-20)") + R(6, -36, 5, 36, color, k=0, sw=2)
             + P("M11,-36 Q27,-30 22,-14 Q20,-24 11,-24Z", color, k=0, sw=2))


def bubble(x, y, r=14):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#cdeeff" fill-opacity=".55" stroke="{OL}" stroke-width="2.5"/>'
            + hl(x - r * .35, y - r * .35, r * .28, r * .18, -40, .9))


def text_fx(x, y, txt, size=40, color="#ffffff", rot=0):
    return (f'<text x="{x}" y="{y}" font-family="Trebuchet MS, Verdana, sans-serif" font-weight="bold" font-size="{size}" fill="{color}" '
            f'stroke="{OL}" stroke-width="{max(4, size // 8)}" stroke-linejoin="round" paint-order="stroke" text-anchor="middle" transform="rotate({rot} {x} {y})">{txt}</text>')


def qmark(x, y, s=1):
    return text_fx(x, y, "?", int(64 * s), "#ffd23f")


# ------------------------------------------------------------------ lugares
def castle(x=400, y=470, s=1, wall="#ece2cf", roof="#8b5cc4", flag="#d8474f", door="#8a5a3c"):
    gid = uid("cyl")
    shade = dk(wall, .2)
    grad = (f'<linearGradient id="{gid}" x1="0" x2="1"><stop offset="0" stop-color="{lt(wall, .3)}"/><stop offset=".55" stop-color="{wall}"/>'
            f'<stop offset="1" stop-color="{shade}"/></linearGradient>')
    rid = uid("roof")
    grad += (f'<linearGradient id="{rid}" x1="0" x2="1"><stop offset="0" stop-color="{lt(roof, .25)}"/><stop offset=".6" stop-color="{roof}"/>'
             f'<stop offset="1" stop-color="{dk(roof, .25)}"/></linearGradient>')

    def window(wx, wy, w=22, h=34):
        return P(f"M{wx - w / 2},{wy + h / 2} V{wy - h / 2 + w / 2} A{w / 2},{w / 2} 0 0,1 {wx + w / 2},{wy - h / 2 + w / 2} V{wy + h / 2} Z", "#ffd27a", k=4, sw=3) + line(f"M{wx},{wy - h / 2} V{wy + h / 2}", OL, 2)

    def tower(tx, w, h):
        merl = "".join(R(tx - w / 2 + i * (w / 4) - 2, -h - 18, w / 4 * .62, 20, f"url(#{gid})", rx=2, k=0, sw=3) for i in range(5) if tx - w / 2 + i * (w / 4) - 2 < tx + w / 2 - 4)
        bricks = "".join(line(f"M{tx - w / 2 + 8 + (j % 2) * 14},{-h + 60 + j * 34} h18", mix(OL, wall, .55), 2) for j in range(int(h / 34) - 2))
        roof_d = f"M{tx - w / 2 - 12},{-h - 16} Q{tx - 8},{-h - 70} {tx},{-h - 118} Q{tx + 8},{-h - 70} {tx + w / 2 + 12},{-h - 16} Q{tx},{-h - 4} {tx - w / 2 - 12},{-h - 16} Z"
        shingles = "".join(line(f"M{tx - (w / 2 + 6) * f},{-h - 16 - 92 * (1 - f)} Q{tx},{-h - 6 - 92 * (1 - f)} {tx + (w / 2 + 6) * f},{-h - 16 - 92 * (1 - f)}", dk(roof, .35), 2) for f in (.75, .5))
        flag_d = f"M{tx},{-h - 150} C{tx + 14},{-h - 160} {tx + 24},{-h - 140} {tx + 40},{-h - 148} L{tx + 36},{-h - 128} C{tx + 22},{-h - 120} {tx + 12},{-h - 140} {tx},{-h - 130} Z"
        return (R(tx - w / 2, -h, w, h, f"url(#{gid})", k=0) + bricks + merl
                + line(f"M{tx},{-h - 116} V{-h - 152}", OL, 4) + P(flag_d, flag, k=3, sw=2.5)
                + P(roof_d, f"url(#{rid})", k=0) + shingles + window(tx, -h + 70))
    body = grad + cast(210, 16, 2)
    body += R(-140, -190, 280, 190, f"url(#{gid})", k=0)
    body += "".join(R(-138 + i * 40, -210, 24, 22, f"url(#{gid})", rx=2, k=0, sw=3) for i in range(7))
    body += "".join(line(f"M{-120 + (j % 2) * 30 + i * 60},{-170 + j * 30} h24", mix(OL, wall, .55), 2) for i in range(5) for j in range(5))
    body += tower(-150, 84, 270) + tower(150, 84, 270) + tower(0, 76, 320)
    body += P("M-44,0 V-76 A44,44 0 0,1 44,-76 V0 Z", door, k=6) + "".join(line(f"M{dx},-110 V0", dk(door, .35), 2.5) for dx in (-22, 0, 22))
    body += line("M-44,-30 H44 M-44,-70 H44", "#5a4a3a", 4) + C(26, -40, 4, "#e2b85a", k=0, sw=2)
    body += window(-96, -120) + window(96, -120)
    body += P("M-140,-40 q-14,-30 6,-60 q-10,20 6,40 q-8,10 -12,20Z", "#5c9e48", k=0, sw=2.5)
    body += "".join(E(-136 + dx, -60 + dy, 7, 5, "#6fb25a", k=0, sw=2) for dx, dy in [(-4, 0), (6, -22), (-2, -40)])
    return g(x, y, s, body)


def tower_room_window(x=400, y=260, w=300, h=320, sky_kind="night", stars=0, show_moon=True):
    top, bottom = SKIES[sky_kind]
    wid, cid = uid("ws"), uid("win")
    shape = f"M{-w / 2},{h / 2} V{-h / 2 + w / 2} A{w / 2},{w / 2} 0 0,1 {w / 2},{-h / 2 + w / 2} V{h / 2} Z"
    inner = (f'<linearGradient id="{wid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient>'
             f'<clipPath id="{cid}"><path d="{shape}"/></clipPath><path d="{shape}" fill="url(#{wid})"/>')
    content = '<g opacity=".8">' + "".join(f'<circle cx="{cx}" cy="{cy}" r="1.8" fill="#fff6d0"/>' for cx, cy in [(-110, 40), (100, -110), (-60, 120), (120, 90), (-20, -130)]) + '</g>'
    if show_moon:
        content += moon(60, -60, 36)
    spots = [(-70, -90), (-20, -30), (-95, 10), (30, 30), (-40, 85), (85, 60), (10, -115), (-100, -40), (75, -5), (-5, 125)]
    for i in range(stars):
        sx, sy = spots[i]
        content += star(sx, sy, 1.15, face=True)
    stone = "#cdbb9c"
    frame = (f'<path d="{shape}" fill="none" stroke="{stone}" stroke-width="26"/>'
             f'<path d="{shape}" fill="none" stroke="{OL}" stroke-width="3"/>'
             + f'<path d="M{-w / 2 - 13},{h / 2} V{-h / 2 + w / 2} A{w / 2 + 13},{w / 2 + 13} 0 0,1 {w / 2 + 13},{-h / 2 + w / 2} V{h / 2}" fill="none" stroke="{OL}" stroke-width="3"/>'
             + R(-w / 2 - 30, h / 2 - 4, w + 60, 22, "#a8794c", rx=6, k=4))
    return g(x, y, 1, f'{inner}<g clip-path="url(#{cid})">{content}</g>{frame}')


def throne_hall_window(x, y, rain=False):
    cid = uid("tw")
    shape = "M-60,0 V-150 A60,60 0 0,1 60,-150 V0Z"
    fill = "#8d97ab" if rain else "#9fd3ef"
    content = rain_small() if rain else hl(-20, -150, 18, 40, 20, .35)
    panes = "".join(line(f"M{px},-210 V0", "#5a4030", 3) for px in (-30, 0, 30)) + "".join(line(f"M-60,{py} H60", "#5a4030", 3) for py in (-40, -90, -140))
    return g(x, y, 1, f'<clipPath id="{cid}"><path d="{shape}"/></clipPath><path d="{shape}" fill="{fill}"/><g clip-path="url(#{cid})">{g(0, 30, 1.2, content)}{panes}</g>'
                      f'<path d="{shape}" fill="none" stroke="#cdbb9c" stroke-width="20"/><path d="M-70,0 V-150 A70,70 0 0,1 70,-150 V0" fill="none" stroke="{OL}" stroke-width="3"/>'
                      f'<path d="{shape}" fill="none" stroke="{OL}" stroke-width="3"/>' + R(-80, -4, 160, 18, "#a8794c", rx=5, k=3))


def bed(x=560, y=470, s=1, blanket="#6f9fe0", lump=False):
    wood = "#9a6236"
    body = cast(170, 12, 4)
    body += R(-158, -150, 30, 150, wood, rx=10) + C(-143, -156, 12, wood) + R(126, -96, 26, 96, wood, rx=9) + C(139, -102, 10, wood)
    body += R(-140, -64, 280, 40, "#fbf3e2", rx=12)
    body += E(-92, -76, 44, 22, "#fffaf0", k=4) + line("M-120,-80 q20,-8 50,-2", "#d8c8b0", 2.5)
    body += P("M-58,-80 H142 V-22 Q42,-12 -58,-22 Z", blanket, k=8)
    body += "".join(line(f"M{-58 + i * 40},-80 V-20", lt(blanket, .35), 2.5) for i in range(1, 5)) + line("M-58,-52 H142", lt(blanket, .35), 2.5)
    if lump:
        body += E(54, -84, 48, 30, blanket, k=8)
    body += R(-150, -26, 300, 18, dk(wood, .1), rx=6, k=3)
    return g(x, y, s, body)


def table(x=400, y=470, s=1, cloth="#fbf3e2"):
    wood = "#9a6236"
    return g(x, y, s, cast(130, 10, 2) + R(-108, -84, 16, 84, dk(wood, .1), rx=4) + R(92, -84, 16, 84, dk(wood, .1), rx=4)
             + R(-124, -104, 248, 22, wood, rx=6) + P("M-134,-104 H134 L122,-58 Q100,-48 80,-58 Q60,-48 40,-58 Q20,-48 0,-58 Q-20,-48 -40,-58 Q-60,-48 -80,-58 Q-100,-48 -122,-58 Z", cloth, k=5)
             + line("M-128,-90 H128", "#d8474f", 3))


def banner(x, y, color="#d8474f"):
    return (line(f"M{x - 42},{y} H{x + 42}", "#7a5a3a", 6) + P(f"M{x - 32},{y} H{x + 32} V{y + 96} L{x},{y + 76} L{x - 32},{y + 96}Z", color, k=6)
            + line(f"M{x - 24},{y + 8} V{y + 78}", "#e2b85a", 2.5) + line(f"M{x + 24},{y + 8} V{y + 78}", "#e2b85a", 2.5)
            + P(f"M{x},{y + 24} l12,14 l-12,14 l-12,-14 z", "#f2c14e", k=2, sw=2.5))


def door(x=150, y=470, s=1, open_=False):
    body = P("M-64,0 V-172 A64,64 0 0,1 64,-172 V0 Z", "#cdbb9c", k=6)
    if open_:
        body += P("M-50,0 V-166 A50,50 0 0,1 50,-166 V0 Z", "#8d97ab", k=0) + rain_small()
        body += P("M50,0 V-166 L74,-176 V-4 Z", "#8a5a3c", k=4)
    else:
        body += P("M-50,0 V-166 A50,50 0 0,1 50,-166 V0 Z", "#8a5a3c", k=6) + "".join(line(f"M{dx},-210 V0", "#6a4024", 2.5) for dx in (-25, 0, 25))
        body += line("M-50,-40 H50 M-50,-130 H50", "#4a3a2a", 4) + C(32, -84, 5, "#e2b85a", k=0, sw=2)
    return g(x, y, s, body)


def rain_small():
    return "".join(P(f"M{x},{y} q-4,9 0,12 q4,-3 0,-12 Z", "#dfe8ff", k=0, sw=1.5) for x, y in [(-30, -150), (10, -120), (-15, -80), (25, -60), (-30, -30), (5, -180)])


def bridge(x=400, y=470, s=1):
    wood = "#a8743f"
    body = P("M-210,46 Q0,-50 210,46 L210,62 Q0,-30 -210,62 Z", dk(wood, .15), k=4)
    body += "".join(R(-186 + i * 31, -22 + abs(i - 6) * 2.5, 27, 22, wood, rx=3, k=3, sw=2.5) for i in range(12))
    body += R(-192, -70, 12, 70, "#7a4e2a", rx=3) + R(180, -70, 12, 70, "#7a4e2a", rx=3)
    body += line("M-186,-64 Q0,-40 186,-64", "#7a4e2a", 6) + line("M-186,-64 Q0,-40 186,-64", OL, 1.5)
    return g(x, y, s, body)


def river(y=500):
    return (P(f"M-10,{y} Q200,{y - 22} 400,{y} T810,{y} V610 H-10Z", "#5aa9dd", k=6)
            + "".join(line(f"M{x},{y + dy} q16,-8 32,0", "#e8f6ff", 3) for x, dy in [(60, 40), (300, 62), (560, 30), (690, 70)]))


def pond(x=400, y=520, rx=260, ry=60):
    reeds = "".join(line(f"M{x + dx},{y - ry * .3} q-4,-40 {dx // 40},-56", "#5c8a3a", 3.5) + E(x + dx + dx // 40, y - ry * .3 - 52, 4, 11, "#8a5a3a", k=0, sw=2)
                    for dx in (-rx + 18, -rx + 34, rx - 28))
    return (E(x, y, rx, ry, "#4f9dd0", k=0) + E(x - 8, y - 4, rx - 22, ry - 14, "#7cc2e8", k=0, ol=False)
            + line(f"M{x - rx * .5},{y - 6} q20,-6 40,0 M{x + rx * .2},{y + 10} q18,-6 36,0", "#eaf8ff", 3) + reeds)


def tree(x, y, s=1, leaves="#5aa652", fruit=None):
    body = cast(70, 12, 2) + P("M-16,0 C-12,-50 -14,-90 -10,-120 L10,-120 C14,-90 12,-50 16,0 Z", "#8a5a34", k=5)
    body += line("M-4,-30 q4,-10 0,-20 M5,-70 q-4,-8 0,-16", "#5e3a1e", 2.5)
    for cx, cy, r in [(-48, -134, 46), (48, -132, 46), (0, -178, 64), (-30, -196, 34), (34, -194, 36)]:
        body += C(cx, cy, r, leaves, k=r * .28)
    body += hl(-24, -206, 16, 8, -25, .3)
    if fruit:
        body += "".join(C(fx, fy, 11, fruit, k=3) + hl(fx - 4, fy - 4, 3, 2) for fx, fy in [(-30, -170), (24, -204), (42, -140), (-52, -128), (6, -150)])
    return g(x, y, s, body)


def pine(x, y, s=1):
    c = "#2f7a4a"
    body = cast(60, 10, 2) + R(-11, -44, 22, 46, "#7a4e2a", rx=3)
    body += P("M0,-110 C30,-80 60,-60 82,-40 Q0,-26 -82,-40 C-60,-60 -30,-80 0,-110Z", c, k=8)
    body += P("M0,-168 C24,-140 46,-118 64,-100 Q0,-86 -64,-100 C-46,-118 -24,-140 0,-168Z", c, k=7)
    body += P("M0,-226 C18,-200 34,-180 48,-160 Q0,-148 -48,-160 C-34,-180 -18,-200 0,-226Z", c, k=6)
    return g(x, y, s, body)


def bush(x, y, s=1, color="#5c9e48"):
    body = cast(95, 10, 2)
    for cx, cy, r in [(-50, -30, 40), (52, -28, 38), (0, -52, 52), (-24, -18, 34), (26, -16, 34)]:
        body += C(cx, cy, r, color, k=r * .3)
    body += hl(-12, -80, 14, 7, -20, .3)
    body += "".join(C(cx, cy, 4, "#f3e3f0", k=0, sw=1.5) for cx, cy in [(-40, -50), (20, -70), (50, -40), (-10, -30)])
    return g(x, y, s, body)


def flower(x, y, s=1, color="#ef5d7a", center="#ffd23f"):
    petals = "".join(C(math.cos(a) * 12, -52 + math.sin(a) * 12, 10, color, k=2.5, sw=2.5) for a in [i * math.pi * 2 / 5 - math.pi / 2 for i in range(5)])
    return g(x, y, s, line("M0,0 C-3,-20 3,-34 0,-46", "#3f8a3a", 4) + P("M1,-20 q16,-12 20,-4 q-8,10 -20,4Z", "#5aa652", k=0, sw=2)
             + petals + C(0, -52, 7.5, center, k=2, sw=2.5))


def flowers(xs, y=500, colors=("#ef5d7a", "#9a7bd0", "#f39c4a", "#5aa9dd")):
    return "".join(flower(x, y + (i % 2) * 15, 1, colors[i % len(colors)]) for i, x in enumerate(xs))


def rock(x, y, s=1):
    return g(x, y, s, cast(115, 12, 2) + P("M-112,0 C-110,-80 -70,-128 -4,-130 C70,-128 108,-80 112,0 Z", "#a7a39a", k=16)
             + line("M-60,-86 Q-24,-108 16,-102", "#d6d2c6", 7) + line("M30,-40 q20,-10 34,4", dk("#a7a39a", .35), 3))


def puddle(x, y, s=1):
    return g(x, y, s, E(0, 0, 72, 17, "#6f9fd2", k=0) + E(-8, -3, 46, 8, "#a9cbee", k=0, ol=False))


def bucket(x, y, s=1):
    wood = "#a8743f"
    return g(x, y, s, cast(56, 9, 2) + line("M-44,-92 Q0,-150 44,-92", "#6e6a62", 5) + P("M-46,-92 L46,-92 L36,0 L-36,0Z", wood, k=8)
             + line("M-44,-70 H44 M-39,-22 H39", "#5a5550", 5) + E(0, -92, 46, 12, dk(wood, .3), k=0))


def fountain(x, y, s=1):
    stone = "#c2bcb0"
    return g(x, y, s, cast(120, 14, 4) + R(-112, -44, 224, 44, stone, rx=8) + E(0, -44, 112, 22, stone, k=0) + E(0, -46, 96, 15, "#7cc2e8", k=0)
             + R(-12, -116, 24, 72, stone, rx=4) + E(0, -118, 34, 10, stone, k=0)
             + line("M0,-124 Q-40,-170 -66,-58 M0,-124 Q40,-170 66,-58", "#9fd3ef", 7) + line("M0,-124 Q-40,-170 -66,-58 M0,-124 Q40,-170 66,-58", OL, 1.5))


def mirror(x, y, s=1):
    gold = "#d9a93a"
    return g(x, y, s, cast(60, 10, 2) + R(-12, -56, 24, 56, gold, rx=4) + E(0, -156, 74, 104, gold, k=10) + E(0, -156, 60, 90, "#cfe6f2", k=0)
             + line("M-30,-206 L10,-236 M-36,-172 L28,-220", "#ffffff", 7) + C(0, -262, 10, "#d8474f", k=3))


# ------------------------------------------------------------------ personagens
SKIN = {"light": "#ffe0c6", "fair": "#f7d0ae", "tan": "#e3ad7f", "medium": "#c98c5e", "brown": "#9e6640", "dark": "#714428"}
ARMS = {
    "down": ((-46, -74), (46, -74)),
    "up": ((-54, -172), (54, -172)),
    "wave": ((-46, -74), (58, -168)),
    "out": ((-70, -106), (70, -106)),
    "hold": ((-15, -88), (15, -88)),
    "hug": ((4, -98), (-4, -98)),
}


def _arm(sx, sy, ex, ey, skin, sleeve):
    return (line(f"M{sx},{sy} L{ex},{ey}", OL, 19) + line(f"M{sx},{sy} L{ex},{ey}", skin, 12)
            + C(ex, ey, 8.5, skin, k=2, sw=3) + C(sx, sy + 2, 13, sleeve, k=3, sw=3))


def _back_hair(style, hair):
    d = dk(hair, .12)
    if style == "long":
        return P("M-46,-176 C-56,-120 -50,-96 -36,-86 Q0,-80 36,-86 C50,-96 56,-120 46,-176 Z", d, k=6)
    if style == "wavy":
        return P("M-46,-176 C-60,-140 -44,-128 -56,-104 C-48,-90 -36,-86 -28,-84 Q0,-78 28,-84 C36,-86 48,-90 56,-104 C44,-128 60,-140 46,-176 Z", d, k=6)
    if style == "braids":
        out = ""
        for side in (-1, 1):
            for i in range(5):
                out += E(side * (42 + i * 1.5), -150 + i * 17, 10 - i * .6, 11, d, k=3, sw=3)
            out += P(f"M{side * 44},-68 l{side * 12},10 l{-side * 6},4 l{-side * 6},-4 l{-side * 6},4 l{-side * 6},-4 Z", "#d8474f", k=0, sw=2.5)
        return out
    if style == "ponytail":
        return P("M30,-196 C80,-200 88,-150 70,-104 C66,-90 58,-96 60,-110 C66,-140 56,-170 30,-170 Z", d, k=6)
    if style == "puffs":
        return "".join(C(sx * 46, -206, 27, d, k=7) + C(sx * 46, -206, 27, d, k=0, ol=False) for sx in (-1, 1))
    if style == "curly":
        return "".join(C(cx, cy, 20, d, k=5, sw=3) for cx, cy in
                       [(-44, -184), (-50, -154), (-46, -124), (-38, -100), (44, -184), (50, -154), (46, -124), (38, -100), (-28, -212), (28, -212), (0, -220)])
    if style == "bun":
        return C(0, -216, 22, d, k=5)
    if style == "short":
        return P("M-48,-172 C-52,-140 -46,-126 -36,-122 L36,-122 C46,-126 52,-140 48,-172 Z", d, k=6)
    return ""


def _front_hair(style, hair):
    if style == "none":
        return ""
    d = "M-44,-162 C-48,-206 -22,-218 0,-217 C22,-218 48,-206 44,-162 C36,-184 22,-190 10,-186 C4,-198 -10,-194 -16,-186 C-28,-192 -38,-184 -44,-162 Z"
    return P(d, hair, k=5) + line("M-28,-204 Q-14,-212 2,-210", lt(hair, .5), 4)


def _crown(scale=1.0):
    d = "M-24,0 L-27,-28 L-13,-15 L0,-36 L13,-15 L27,-28 L24,0 Q0,6 -24,0 Z"
    gems = C(0, -8, 4.5, "#d8474f", k=1, sw=2) + C(-27, -30, 3.5, "#5aa9dd", k=0, sw=1.8) + C(27, -30, 3.5, "#5aa9dd", k=0, sw=1.8) + C(0, -38, 3.5, "#86c96a", k=0, sw=1.8)
    return f'<g transform="translate(0 -204) scale({scale})">{P(d, "#f2c14e", k=4, sw=3)}{gems}{hl(-12, -10, 4, 2, -20, .8)}</g>'


def person(x, y, s=1, skin="light", hair="#4a2c1a", dress="#e27ab0", hair_style="long", crown=True,
           arms="down", eyes="open", knight=False, beard=False, queen=False, flower_crown=False, flip=False, holding=""):
    sk = SKIN.get(skin, skin)
    robe = beard or queen
    out = [cast(54, 10, 2)]
    out.append(_back_hair(hair_style, hair))
    (lx, ly), (rx, ry) = ARMS[arms]
    if knight:
        out.append(P("M-24,-122 C-46,-90 -48,-50 -40,-30 L-14,-40 Z M24,-122 C46,-90 48,-50 40,-30 L14,-40 Z", "#b8323d", k=4))
        out.append(R(-18, -62, 14, 56, "#5a4a6a", rx=5) + R(4, -62, 14, 56, "#5a4a6a", rx=5))
        out.append(E(-12, -4, 14, 8, "#6a4024", k=2) + E(12, -4, 14, 8, "#6a4024", k=2))
        out.append(P("M-26,-126 Q0,-132 26,-126 L32,-52 Q0,-42 -32,-52 Z", dress, k=8))
        out.append(R(-12, -126, 24, 80, "#3f62a8", rx=2, k=3) + P("M0,-112 l9,15 l-9,15 l-9,-15 z", "#f2c14e", k=2, sw=2.5))
        out.append(R(-32, -70, 64, 9, "#7a4e2a", rx=3, k=0, sw=3) + R(-6, -72, 12, 13, "#e2b85a", rx=2, k=0, sw=2.5))
        sleeve = "#9a98a8"
    elif robe:
        out.append(P("M-24,-128 C-40,-80 -54,-30 -58,0 Q0,10 58,0 C54,-30 40,-80 24,-128 Z", dress, k=10))
        out.append(P("M-8,-126 L-22,4 L-6,6 Z M8,-126 L22,4 L6,6 Z", "#fbf6ea", k=0, sw=2.5))
        out.append("".join(f'<path d="M{sx},{sy} l-2,5 l4,0 z" fill="{OL}"/>' for sx, sy in [(-14, -90), (-18, -50), (-20, -14), (14, -90), (18, -50), (20, -14)]))
        sleeve = dress
    else:
        out.append(E(-15, -2, 13, 7, dk(dress, .35), k=2) + E(15, -2, 13, 7, dk(dress, .35), k=2))
        skirt = "M-20,-94 C-34,-62 -58,-32 -64,-8 Q-48,4 -32,-4 Q-16,6 0,-4 Q16,6 32,-4 Q48,4 64,-8 C58,-32 34,-62 20,-94 Z"
        out.append(P(skirt, dress, k=12))
        out.append(P("M-10,-92 C-18,-62 -26,-32 -28,-6 Q-14,4 0,-4 Q14,4 28,-6 C26,-32 18,-62 10,-92 Z", lt(dress, .35), k=0, sw=2.5))
        out.append(line("M-60,-14 Q-46,-4 -32,-11 Q-16,-1 0,-11 Q16,-1 32,-11 Q46,-4 60,-14", "#f2c14e", 3.5))
        out.append("".join(f'<circle cx="{cx}" cy="{cy}" r="2.4" fill="#fff3c4"/>' for cx, cy in [(-36, -30), (-20, -52), (34, -36), (18, -60), (-44, -18), (46, -20)]))
        out.append(P("M-22,-128 Q0,-134 22,-128 L20,-90 Q0,-84 -20,-90 Z", dk(dress, .08), k=5))
        out.append(R(-21, -100, 42, 8, "#f2c14e", rx=3, k=0, sw=2.5))
        out.append(P("M-12,-128 Q0,-116 12,-128", "none", k=0, sw=2.5))
        sleeve = lt(dress, .2)
    sh_y = -118
    out.append(_arm(-22, sh_y, lx, ly, sk if not knight else "#9a98a8", sleeve))
    out.append(_arm(22, sh_y, rx, ry, sk if not knight else "#9a98a8", sleeve))
    if knight:
        out.append(f'<g transform="translate({lx - 4} {ly - 8})">'
                   + P("M-24,-28 H24 V2 Q24,28 0,38 Q-24,28 -24,2Z", "#3f62a8", k=6) + line("M0,-22 V30 M-18,2 H18", "#f2c14e", 6) + '</g>')
        out.append(C(lx, ly, 8.5, sk, k=2, sw=3) + C(rx, ry, 8.5, sk, k=2, sw=3))
    if holding:
        out.append(f'<g transform="translate(0 -88)">{holding}</g>')
    out.append(R(-8, -138, 16, 14, sk, k=2, sw=3))
    out.append(C(0, -168, 41, sk, k=7))
    if beard:
        out.append(P("M-38,-170 C-42,-116 -10,-104 0,-104 C10,-104 42,-116 38,-170 Q24,-150 0,-148 Q-24,-150 -38,-170 Z", hair, k=6))
        out.append(P("M-18,-150 Q-8,-158 0,-150 Q8,-158 18,-150 Q8,-142 0,-147 Q-8,-142 -18,-150Z", dk(hair, .1), k=0, sw=2.5))
        out.append(C(-40, -178, 10, hair, k=2, sw=3) + C(40, -178, 10, hair, k=2, sw=3))
    closed = eyes == "closed"
    out.append(eye(-15, -168, 1, closed) + eye(15, -168, 1, closed))
    if not closed:
        out.append(line("M-21,-173 l-4,-2 M21,-173 l4,-2", OL, 2))
    out.append(line("M-22,-184 Q-15,-191 -8,-187 M8,-187 Q15,-191 22,-184", dk(hair, .2), 2.5))
    out.append(cheeks(-26, 26, -154, 7.5))
    out.append(line("M-2,-158 q2,2 4,0", dk(sk, .4), 2))
    if not beard:
        mouth = {"sad": "sad", "o": "o", "closed": "smile"}.get(eyes, "open")
        out.append(smile(0, -148, 8, mouth))
    out.append(_front_hair(hair_style, hair))
    if crown:
        out.append(_crown(1.3 if robe else 1))
    if flower_crown:
        out.append("".join(C(cx, -206 + abs(cx) * .12, 8, c, k=2, sw=2.2) + C(cx, -206 + abs(cx) * .12, 2.5, "#ffd23f", k=0, sw=1)
                           for cx, c in [(-30, "#ef5d7a"), (-12, "#f2c14e"), (8, "#9a7bd0"), (26, "#5aa9dd")]))
    return g(x, y, s, "".join(out), flip)


# ------------------------------------------------------------------ bichinhos
def eyes2(cx1, cx2, cy, r=4):
    return eye(cx1, cy, r / 6.5) + eye(cx2, cy, r / 6.5)


def dragon(x, y, s=1, flip=False, mouth="smile"):
    gr, belly = "#6cc070", "#f3e6a0"
    b = cast(80, 12, 2)
    b += P("M-50,-40 C-100,-30 -126,-60 -132,-96 C-112,-70 -86,-62 -56,-64 Z", gr, k=5) + P("M-132,-96 l-14,-4 l6,-14 l12,6 Z", "#f39c4a", k=0, sw=2.5)
    b += P("M-14,-92 C-40,-150 -96,-150 -86,-104 C-70,-118 -52,-108 -40,-92 Z", "#a6e0a0", k=4)
    b += line("M-24,-100 L-70,-130 M-34,-96 L-82,-112", dk("#a6e0a0", .3), 2.5)
    b += E(0, -52, 66, 56, gr, k=12) + E(12, -42, 38, 38, belly, k=6)
    b += line("M-14,-62 Q12,-54 38,-62 M-18,-42 Q12,-34 44,-42 M-14,-22 Q12,-16 40,-22", dk(belly, .25), 2.5)
    b += E(-34, -6, 16, 10, dk(gr, .1), k=2) + E(30, -6, 16, 10, dk(gr, .1), k=2)
    b += "".join(P(f"M{sx},{sy} l8,-16 l8,14 Z", "#f39c4a", k=0, sw=2.5) for sx, sy in [(-46, -96), (-26, -106)])
    b += P("M10,-150 l4,-22 l12,18 Z M44,-154 l10,-20 l6,22 Z", "#f3e6a0", k=0, sw=2.5)
    b += C(36, -112, 44, gr, k=9) + E(66, -100, 26, 20, lt(gr, .2), k=4)
    b += f'<circle cx="72" cy="-106" r="3" fill="{OL}"/><circle cx="84" cy="-102" r="3" fill="{OL}"/>'
    b += eye(22, -122, 1.1) + eye(48, -124, 1.1) + cheeks(14, 60, -100, 7)
    b += smile(62, -88, 8, "o" if mouth == "o" else "open")
    return g(x, y, s, b, flip)


def cat(x, y, s=1, color="#f39c4a", flip=False, sleeping=False):
    b = cast(58, 10, 2)
    b += line("M40,-22 C90,-30 92,-80 70,-96", OL, 17) + line("M40,-22 C90,-30 92,-80 70,-96", color, 10)
    b += E(0, -28, 48, 32, color, k=9)
    b += line("M-28,-46 q6,10 0,20 M-6,-56 q6,12 0,24 M18,-52 q6,10 0,20", dk(color, .3), 3)
    b += E(-24, -2, 12, 7, lt(color, .3), k=2) + E(22, -2, 12, 7, lt(color, .3), k=2)
    b += P("M-30,-84 L-26,-120 L-4,-100 Z", color, k=3) + P("M30,-84 L26,-120 L4,-100 Z", color, k=3)
    b += P("M-26,-92 L-24,-110 L-12,-100 Z M26,-92 L24,-110 L12,-100 Z", "#ffb3b8", k=0, sw=0)
    b += C(0, -76, 33, color, k=6) + E(0, -64, 16, 10, lt(color, .5), k=0, ol=False)
    b += eye(-13, -80, .85, sleeping) + eye(13, -80, .85, sleeping)
    b += P("M-4,-68 L4,-68 L0,-63Z", "#ef7a8a", k=0, sw=1.8) + line("M0,-63 Q-5,-57 -9,-60 M0,-63 Q5,-57 9,-60", OL, 2)
    b += line("M-16,-66 H-40 M-16,-62 L-38,-55 M16,-66 H40 M16,-62 L38,-55", OL, 1.6) + cheeks(-20, 20, -66, 5)
    return g(x, y, s, b, flip)


def duck(x, y, s=1, color="#ffffff", flip=False):
    b = cast(52, 9, 2) + P("M-52,-36 L-74,-56 L-48,-22Z", color, k=3) + E(0, -32, 52, 32, color, k=9)
    b += P("M-24,-40 Q4,-20 26,-38 Q4,-30 -24,-40Z", dk(color, .12), k=0, sw=2.5)
    b += E(-14, 0, 12, 5, "#f39c4a", k=0, sw=2.5) + E(16, 0, 12, 5, "#f39c4a", k=0, sw=2.5)
    b += C(36, -78, 26, color, k=5) + P("M56,-82 Q84,-76 58,-64 Q52,-72 56,-82Z", "#f39c4a", k=2, sw=2.5)
    b += eye(40, -84, .75) + cheeks(30, 30, -70, 5)
    return g(x, y, s, b, flip)


def duckling(x, y, s=1, flip=False):
    c = "#ffdb4d"
    b = cast(26, 5, 1) + E(0, -16, 25, 17, c, k=5, sw=3) + C(17, -40, 14, c, k=3, sw=3)
    b += P("M28,-42 Q42,-38 28,-33Z", "#f39c4a", k=0, sw=2) + eye(20, -43, .45) + line("M10,-54 q2,-8 6,-2 q2,-6 5,0", OL, 2)
    return g(x, y, s, b, flip)


def bunny(x, y, s=1, color="#fbf6ee", flip=False, crown=False):
    b = cast(42, 8, 2)
    for side in (-1, 1):
        b += E(side * 15, -132, 12, 42, color, k=3, transform=f"rotate({side * 8} {side * 15} -132)")
        b += E(side * 15, -130, 5.5, 30, "#ffc1cc", k=0, ol=False, transform=f"rotate({side * 8} {side * 15} -130)")
    b += C(40, -22, 11, "#ffffff", k=2, sw=3) + E(0, -36, 40, 36, color, k=8)
    b += E(-16, -2, 13, 7, color, k=2) + E(16, -2, 13, 7, color, k=2)
    b += C(0, -84, 30, color, k=6) + eye(-11, -88, .75) + eye(11, -88, .75) + cheeks(-18, 18, -76, 5)
    b += P("M-4,-78 H4 L0,-73Z", "#ef7a8a", k=0, sw=1.8) + line("M0,-73 Q-5,-67 -9,-70 M0,-73 Q5,-67 9,-70", OL, 2) + R(-4, -70, 8, 6, "#fff", rx=1, k=0, sw=1.5)
    if crown:
        b += f'<g transform="translate(0 56) scale(.85)">{_crown()}</g>'
    return g(x, y, s, b, flip)


def bird(x, y, s=1, color="#5aa9dd", flip=False):
    b = P("M-24,-2 L-44,-12 L-40,8Z", dk(color, .1), k=0, sw=2.5) + E(0, 0, 27, 21, color, k=5, sw=3)
    b += P("M-6,-2 Q-22,-26 -32,-6 Q-18,2 -6,-2Z", dk(color, .15), k=0, sw=2.5) + E(6, 8, 14, 9, lt(color, .5), k=0, ol=False)
    b += P("M24,-6 L40,0 L24,6Z", "#f39c4a", k=0, sw=2.5) + eye(13, -6, .5) + line("M2,-20 q4,-10 10,-4", OL, 2.5)
    return g(x, y, s, b, flip)


def owl(x, y, s=1, sleeping=False):
    c = "#a8743f"
    b = P("M-34,-82 L-30,-102 L-16,-86 Z M34,-82 L30,-102 L16,-86 Z", c, k=0, sw=2.5) + E(0, -46, 40, 46, c, k=9)
    b += E(0, -34, 25, 29, "#f1d9b0", k=0, sw=2.5) + "".join(line(f"M{vx - 5},{vy} l5,5 l5,-5", dk(c, .2), 2) for vx, vy in [(-8, -40), (8, -40), (0, -28), (-8, -16), (8, -16)])
    if sleeping:
        b += eye(-14, -64, 1, True) + eye(14, -64, 1, True)
    else:
        b += C(-14, -64, 13, "#fff6d0", k=0, sw=2.5) + C(14, -64, 13, "#fff6d0", k=0, sw=2.5) + eye(-14, -64, .9) + eye(14, -64, .9)
    b += P("M-5,-52 L5,-52 L0,-42Z", "#f39c4a", k=0, sw=2)
    b += E(-36, -40, 9, 22, dk(c, .1), k=0, sw=2.5) + E(36, -40, 9, 22, dk(c, .1), k=0, sw=2.5)
    return g(x, y, s, b)


def frog(x, y, s=1, flip=False):
    c = "#6cc070"
    b = cast(50, 8, 2) + E(-36, -4, 20, 8, dk(c, .1), k=2) + E(36, -4, 20, 8, dk(c, .1), k=2)
    b += E(0, -28, 47, 30, c, k=8) + E(0, -18, 30, 16, "#d8f0a8", k=0, ol=False)
    b += C(-21, -56, 16, c, k=3) + C(21, -56, 16, c, k=3) + C(-21, -57, 10, "#fffbe6", k=0, sw=2) + C(21, -57, 10, "#fffbe6", k=0, sw=2)
    b += eye(-21, -57, .65) + eye(21, -57, .65) + smile(0, -34, 16, "open") + cheeks(-32, 32, -36, 6)
    return g(x, y, s, b, flip)


def butterfly(x, y, s=1, color="#ef8fc0"):
    b = E(-15, -9, 15, 12, color, k=3, sw=2.5) + E(15, -9, 15, 12, color, k=3, sw=2.5) + E(-11, 9, 10, 9, dk(color, .1), k=0, sw=2.5) + E(11, 9, 10, 9, dk(color, .1), k=0, sw=2.5)
    b += C(-15, -10, 4, "#fff6d0", k=0, ol=False) + C(15, -10, 4, "#fff6d0", k=0, ol=False)
    b += R(-3, -16, 6, 30, OL, rx=3, k=0, sw=1) + line("M-1,-16 q-6,-10 -10,-12 M1,-16 q6,-10 10,-12", OL, 1.8)
    return g(x, y, s, b)


def mouse(x, y, s=1, flip=False):
    c = "#b9aab8"
    b = cast(34, 6, 1) + line("M-30,-12 Q-62,-6 -66,-34", OL, 7) + line("M-30,-12 Q-62,-6 -66,-34", "#e2b8c8", 3)
    b += E(0, -19, 33, 19, c, k=5) + C(20, -46, 11, c, k=2, sw=3) + C(20, -46, 6, "#ffc1cc", k=0, ol=False)
    b += C(36, -44, 9, c, k=2, sw=3) + C(36, -44, 5, "#ffc1cc", k=0, ol=False)
    b += C(30, -29, 15, c, k=3) + eye(33, -32, .45) + C(45, -26, 3.5, "#ef7a8a", k=0, sw=1.5)
    return g(x, y, s, b, flip)


def pony(x, y, s=1, body="#fbf4e6", spots="#b07a4a", mane="#8a5a3c", flip=False, rider=""):
    spot = "".join(E(cx, cy, r, r * .8, spots, k=0, ol=False) for cx, cy, r in [(-34, -92, 13), (8, -102, 9), (-54, -72, 8), (24, -80, 7)])
    legs = "".join(R(lx, -64, 17, 64, body if i % 3 == 0 else dk(body, .06), rx=6, k=3) + R(lx, -12, 17, 12, "#6a4024", rx=3, k=0, sw=3)
                   for i, lx in enumerate((-64, -40, 22, 46)))
    b = cast(100, 12, 2) + line("M-76,-92 C-112,-84 -112,-50 -100,-30", OL, 21) + line("M-76,-92 C-112,-84 -112,-50 -100,-30", mane, 14)
    b += legs + rider
    b += E(-10, -88, 77, 40, body, k=10) + spot
    b += P("M38,-104 L66,-168 L98,-150 L68,-86Z", body, k=6)
    b += E(90, -160, 36, 25, body, k=6, transform="rotate(22 90 -160)") + E(112, -146, 14, 11, lt(spots, .4), k=0, sw=2.5, transform="rotate(22 112 -146)")
    b += P("M68,-182 L70,-206 L84,-186Z", body, k=0, sw=3)
    b += line("M64,-186 C38,-160 34,-130 44,-100", OL, 21) + line("M64,-186 C38,-160 34,-130 44,-100", mane, 14) + line("M70,-190 q-6,-8 4,-14", mane, 8)
    b += eye(90, -166, .8) + f'<circle cx="116" cy="-148" r="2.4" fill="{OL}"/>' + line("M102,-138 Q110,-133 116,-137", OL, 2.2) + cheeks(96, 96, -150, 5)
    return g(x, y, s, b, flip)


def sheep(x, y, s=1, flip=False, small=False):
    b = cast(56, 9, 2) + R(-36, -42, 12, 42, "#4a3a3a", rx=4, k=0) + R(24, -42, 12, 42, "#4a3a3a", rx=4, k=0)
    for cx, cy, r in [(-40, -60, 22), (-14, -76, 23), (14, -76, 23), (40, -60, 22), (-30, -40, 22), (0, -44, 24), (30, -40, 22)]:
        b += C(cx, cy, r, "#fffaf0", k=r * .25, sw=3)
    b += E(48, -82, 12, 7, "#4a3a3a", k=0, sw=2.5, transform="rotate(-30 48 -82)") + E(76, -82, 12, 7, "#4a3a3a", k=0, sw=2.5, transform="rotate(30 76 -82)")
    b += E(62, -70, 20, 26, "#4a3a3a", k=4) + C(62, -94, 10, "#fffaf0", k=0, sw=2.5)
    b += C(55, -74, 5, "#fff", k=0, sw=1.5) + C(69, -74, 5, "#fff", k=0, sw=1.5) + C(55, -74, 2.5, OL, k=0, ol=False) + C(69, -74, 2.5, OL, k=0, ol=False)
    b += line("M56,-56 q6,4 12,0", "#fff", 2)
    return g(x, y, s * (0.6 if small else 1), b, flip)


def dog(x, y, s=1, flip=False):
    c = "#c48a4a"
    b = cast(56, 9, 2) + line("M-46,-50 Q-80,-72 -64,-94", OL, 16) + line("M-46,-50 Q-80,-72 -64,-94", c, 9)
    b += R(-40, -42, 15, 42, c, rx=6) + R(24, -42, 15, 42, c, rx=6) + E(0, -50, 52, 29, c, k=8) + E(8, -40, 26, 14, lt(c, .4), k=0, ol=False)
    b += R(22, -78, 36, 9, "#d8474f", rx=4, k=0, sw=2.5) + C(40, -66, 5, "#f2c14e", k=0, sw=2)
    b += C(44, -96, 32, c, k=6) + E(20, -92, 11, 26, dk(c, .3), k=3, sw=3) + E(70, -92, 11, 26, dk(c, .3), k=3, sw=3)
    b += E(50, -82, 15, 11, lt(c, .45), k=0, sw=2.5) + eye(34, -102, .7) + eye(56, -102, .7)
    b += E(50, -88, 7, 5, OL, k=0, ol=False) + line("M50,-83 Q50,-74 57,-75", OL, 2) + cheeks(28, 64, -84, 5)
    return g(x, y, s, b, flip)


def chicken(x, y, s=1, flip=False):
    c = "#fffaf0"
    b = cast(36, 7, 2) + line("M-8,0 V-10 M8,0 V-10", "#f39c4a", 4)
    b += P("M-34,-46 L-56,-66 L-50,-30Z", c, k=3) + E(0, -36, 36, 30, c, k=7)
    b += P("M-14,-40 Q4,-24 20,-40 Q4,-32 -14,-40Z", dk(c, .1), k=0, sw=2.5)
    b += P("M18,-90 Q22,-104 28,-90 Q32,-102 38,-86Z", "#e8505a", k=0, sw=2.5) + C(26, -72, 19, c, k=4)
    b += P("M42,-74 L56,-70 L42,-64Z", "#f39c4a", k=0, sw=2.5) + P("M38,-62 Q42,-52 34,-54Z", "#e8505a", k=0, sw=2) + eye(30, -76, .55)
    return g(x, y, s, b, flip)


def cow(x, y, s=1, flip=False):
    c = "#fffaf0"
    b = cast(90, 12, 2) + R(-62, -54, 18, 54, c, rx=6) + R(40, -54, 18, 54, c, rx=6)
    b += line("M-74,-84 Q-96,-62 -90,-40", OL, 9) + line("M-74,-84 Q-96,-62 -90,-40", c, 4)
    b += E(0, -78, 76, 43, c, k=10) + E(-30, -88, 18, 14, "#3b3030", k=0, ol=False) + E(22, -66, 13, 10, "#3b3030", k=0, ol=False)
    b += line("M60,-140 Q52,-156 64,-158 M100,-140 Q108,-156 96,-158", "#e8d8b0", 7) + line("M60,-140 Q52,-156 64,-158 M100,-140 Q108,-156 96,-158", OL, 1.5)
    b += C(80, -112, 33, c, k=6) + E(90, -92, 25, 16, "#ffc1cc", k=3) + f'<circle cx="83" cy="-92" r="3" fill="{OL}"/><circle cx="97" cy="-92" r="3" fill="{OL}"/>'
    b += eye(70, -118, .7) + eye(94, -118, .7) + C(74, -68, 9, "#f2c14e", k=2, sw=2.5)
    return g(x, y, s, b, flip)


def fish(x, y, s=1, color="#f39c4a", flip=False):
    return g(x, y, s, P("M-22,0 L-44,-15 L-40,0 L-44,15Z", dk(color, .1), k=0, sw=2.5) + E(0, 0, 27, 17, color, k=4, sw=3)
             + line("M-4,-12 q4,12 0,24", dk(color, .3), 2) + eye(13, -4, .5), flip)


# ------------------------------------------------------------------ objetos
def crown_item(x, y, s=1):
    return g(x, y + 204 * s, s, _crown())


def cake(x, y, s=1, candle=True, lit=True):
    c = ""
    if candle:
        c = R(-6, -158, 12, 40, "#7cb8e8", rx=3, k=2, sw=2.5) + line("M-6,-150 l12,6 M-6,-138 l12,6 M-6,-126 l12,6", "#fff", 2.5)
        if lit:
            c += f'<circle cx="0" cy="-172" r="18" fill="url(#glow)"/>' + P("M0,-184 Q10,-170 0,-158 Q-10,-170 0,-184Z", "#f7a23a", k=0, sw=2) + P("M0,-176 Q4,-168 0,-162 Q-4,-168 0,-176Z", "#ffe27a", k=0, ol=False)
    straw = "".join(P(f"M{sx},-114 q-10,-16 0,-24 q10,8 0,24Z", "#e8505a", k=0, sw=2.2) + line(f"M{sx},-136 l-4,-5 M{sx},-136 l4,-5", "#5aa652", 2.5) for sx in (-40, -20, 20, 40))
    return g(x, y, s, cast(100, 10, 2) + E(0, 0, 98, 12, "#e8e0d0", k=0) + R(-82, -62, 164, 62, "#f5c6a0", rx=12, k=8)
             + P("M-82,-56 Q-70,-36 -58,-54 Q-46,-34 -32,-54 Q-18,-34 -4,-54 Q10,-34 24,-54 Q38,-34 52,-54 Q66,-34 82,-56 L82,-62 H-82Z", "#fffaf0", k=0, sw=2.5)
             + R(-62, -118, 124, 60, "#ffcde0", rx=12, k=7) + P("M-62,-110 Q-50,-94 -38,-110 Q-24,-92 -10,-110 Q4,-92 18,-110 Q32,-92 46,-110 Q56,-96 62,-110 L62,-118 H-62Z", "#fffaf0", k=0, sw=2.5)
             + straw + c)


def eggs(x, y, n=3):
    return "".join(E(x + i * 30, y, 12, 16, "#fff4dc", k=3, sw=2.5) for i in range(n))


def basket(x, y, s=1, content=""):
    w = "#c48a4a"
    return g(x, y, s, line("M-50,-40 Q0,-112 50,-40", OL, 9) + line("M-50,-40 Q0,-112 50,-40", w, 5) + content
             + P("M-52,-42 H52 L40,0 H-40Z", w, k=6) + line("M-48,-26 H48 M-44,-12 H44", dk(w, .35), 2.5)
             + "".join(line(f"M{bx},-42 L{bx * .8:.0f},0", dk(w, .35), 2) for bx in (-30, -10, 10, 30)))


def milk_pail(x, y, s=1):
    return g(x, y, s, cast(36, 7, 2) + line("M-30,-62 Q0,-104 30,-62", "#6e6a62", 4) + P("M-32,-62 H32 L26,0 H-26Z", "#b8bcc6", k=6)
             + E(0, -62, 32, 9, "#fffaf0", k=0) + line("M-30,-44 H30", "#8a8e98", 3))


def strawberry(x, y, s=1):
    return g(x, y, s, P("M0,22 Q-24,2 -17,-12 Q0,-21 17,-12 Q24,2 0,22Z", "#e8434f", k=4, sw=2.5) + P("M-11,-14 L0,-25 L11,-14 L0,-10Z", "#4f9a48", k=0, sw=2)
             + "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="1.5" ry="2.2" fill="#ffe27a"/>' for dx, dy in [(-7, -3), (6, -1), (0, 8), (-4, 13), (8, 10)]) + hl(-8, -6, 3, 2))


def bowl(x, y, s=1):
    return g(x, y, s, line("M20,-46 L62,-114", OL, 13) + line("M20,-46 L62,-114", "#a8743f", 7)
             + P("M-62,-42 H62 Q57,12 0,12 Q-57,12 -62,-42Z", "#5aa9dd", k=8) + E(0, -42, 62, 13, "#f7e8c4", k=0) + line("M-40,-20 Q0,-8 40,-20", lt("#5aa9dd", .4), 3))


def flour_cloud(x, y):
    return "".join(C(x + dx, y + dy, r, "#fffdf6", k=r * .2, sw=2.5) for dx, dy, r in [(-34, 2, 20), (0, -22, 27), (32, -6, 19), (10, 16, 15), (-54, -26, 12), (48, -32, 12)])


def oven(x, y, s=1, glow=True):
    stone = "#b9876a"
    body = cast(120, 12, 2) + P("M-118,0 V-130 A118,118 0 0,1 118,-130 V0Z", stone, k=12)
    body += "".join(R(bx, by, 36, 26, lt(stone, .15), rx=5, k=0, sw=2) for bx, by in [(-100, -120), (-56, -150), (-12, -168), (32, -150), (72, -120), (-100, -70), (76, -70), (-100, -30), (76, -30)])
    body += P("M-62,0 V-72 A62,62 0 0,1 62,-72 V0Z", "#3b2a2a", k=0)
    if glow:
        body += f'<ellipse cx="0" cy="-30" rx="58" ry="40" fill="url(#glow)"/>' + P("M-34,0 Q-40,-36 -18,-54 Q-16,-30 -4,-24 Q-6,-56 16,-70 Q14,-40 30,-30 Q40,-46 36,-60 Q56,-30 40,0Z", "#f7a23a", k=0, sw=2.5)
        body += P("M-16,0 Q-20,-20 -8,-30 Q0,-14 8,-24 Q18,-12 14,0Z", "#ffe27a", k=0, ol=False)
    body += R(-72, -8, 144, 10, dk(stone, .2), rx=3, k=0, sw=2.5)
    return g(x, y, s, body)


def watering_can(x, y, s=1, pouring=False):
    c = "#c8763c"
    w = ("".join(line(f"M{x1},{y1} L{x2},{y2}", "#9fd3ef", 4) for x1, y1, x2, y2 in [(80, -58, 92, -22), (88, -62, 108, -30), (72, -52, 78, -16)]) if pouring else "")
    return g(x, y, s, line("M-32,-60 Q0,-102 32,-60", OL, 11) + line("M-32,-60 Q0,-102 32,-60", c, 6) + line("M36,-38 L82,-70", OL, 15) + line("M36,-38 L82,-70", c, 9)
             + R(-42, -62, 84, 62, c, rx=10, k=8) + E(84, -72, 8, 12, dk(c, .1), k=0, sw=2.5, transform="rotate(-35 84 -72)") + line("M-30,-40 H30", lt(c, .4), 3) + w)


def sprout(x, y, s=1):
    return g(x, y, s, E(0, 0, 42, 11, "#8a5a34", k=0) + line("M0,0 C-2,-14 2,-28 0,-42", "#3f8a3a", 5)
             + P("M0,-38 Q-30,-56 -34,-38 Q-18,-26 0,-38Z", "#6cc070", k=3, sw=2.5) + P("M0,-42 Q30,-62 36,-44 Q20,-30 0,-42Z", "#6cc070", k=3, sw=2.5))


def seed(x, y, s=1):
    return g(x, y, s, E(0, 0, 10, 14, "#a8743f", k=3, sw=2.5) + line("M-3,-6 Q0,0 -3,6", "#6a4024", 1.8))


def mound(x, y):
    return E(x, y, 52, 15, "#8a5a34", k=4) + line(f"M{x - 30},{y - 4} q10,-6 20,0", "#a8743f", 2.5)


def stem_plant(x, y, h, flower_r=0):
    w = 12 if h > 200 else 7
    out = line(f"M{x},{y} C{x + 18},{y - h * .35} {x - 18},{y - h * .65} {x},{y - h}", OL, w + 6) + line(f"M{x},{y} C{x + 18},{y - h * .35} {x - 18},{y - h * .65} {x},{y - h}", "#4f9a48", w)
    for i in range(int(h // 60)):
        side = 1 if i % 2 else -1
        lx, ly = x + side * 4, y - 40 - i * 60
        out += P(f"M{lx},{ly} Q{lx + side * 30},{ly - 26} {lx + side * 50},{ly - 8} Q{lx + side * 26},{ly + 8} {lx},{ly}Z", "#6cc070", k=3, sw=2.5)
        out += line(f"M{lx + side * 6},{ly - 2} Q{lx + side * 24},{ly - 10} {lx + side * 40},{ly - 8}", dk("#6cc070", .3), 2)
    if flower_r:
        cols = ["#e8605a", "#f39c4a", "#f6d356", "#86c96a", "#5aa9dd", "#9a7bd0", "#ef8fc0", "#e8605a"]
        cx, cy, r = x, y - h, flower_r
        for i, a in enumerate([k * math.pi / 4 for k in range(8)]):
            px, py = cx + math.cos(a) * r * .68, cy + math.sin(a) * r * .68
            out += E(round(px), round(py), round(r * .52), round(r * .33), cols[i], k=4, sw=3, transform=f"rotate({math.degrees(a):.0f} {round(px)} {round(py)})")
        out += C(cx, cy, round(r * .4), "#ffd23f", k=6) + eye(cx - 10, cy - 5, .8) + eye(cx + 10, cy - 5, .8) + cheeks(cx - 18, cx + 18, cy + 6, 5) + smile(cx, cy + 9, 8, "open")
    return out


# ------------------------------------------------------------------ montagem
def svg(*parts):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
            + defs() + "".join(parts)
            + f'<rect width="{W}" height="{H}" filter="url(#paper)"/>'
            + f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
            + '</svg>\n')
