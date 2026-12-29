import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *

def lumi(x, y, s=1, mood="sleepy", glow=True, color="#ffd94a"):
    b = (f'<circle r="34" fill="url(#glow)" opacity=".75"/>' if glow else "") + P(STAR_D, color, k=3, sw=2)
    if mood == "happy":
        b += eye(-6, -2, .32) + eye(6, -2, .32) + smile(0, 6, 4, "open")
    elif mood == "yawn":
        b += eye(-6, -2, .32, True) + eye(6, -2, .32, True) + smile(0, 6, 3.2, "o")
    else:
        b += eye(-6, -2, .32, True) + eye(6, -2, .32, True) + smile(0, 6, 3.5)
    b += cheeks(-10, 10, 4, 2.5)
    return g(x, y, s, b)

def cottage(x, y, s=1):
    b = cast(90, 10, 2) + R(-70, -90, 140, 90, "#e6d3b5", rx=4)
    b += P("M-88,-86 L0,-160 L88,-86 Z", "#9a4a3a", k=8) + R(30, -170, 20, 46, "#8a7a6a", rx=2)
    b += P("M-20,0 V-46 A20,20 0 0,1 20,-46 V0Z", "#8a5a3c", k=4)
    b += R(-58, -66, 30, 28, "#ffd27a", rx=3, k=0) + line("M-43,-66 V-38 M-58,-52 H-28", OL, 2.5)
    b += R(30, -66, 30, 28, "#ffd27a", rx=3, k=0) + line("M45,-66 V-38 M30,-52 H60", OL, 2.5)
    return g(x, y, s, f'<circle cx="0" cy="-50" r="110" fill="url(#glow)" opacity=".35"/>' + b)

night = lambda: sky("night") + night_ground()
d = sys.argv[1]
pages = {
  "capa.svg": svg(sky("night"), moon(660, 110, 50), night_ground(), lumi(400, 270, 6.5, "yawn"), lumi(150, 120, 1.6, "sleepy", False, "#fff0b3"), lumi(640, 300, 1.4, "sleepy", False, "#fff0b3")),
  "pagina-1.svg": svg(sky("night"), night_ground(), lumi(400, 250, 4.8, "happy"), lumi(150, 150, 2, "happy"), lumi(650, 140, 1.8, "happy"), lumi(250, 380, 1.4, "happy"), lumi(560, 400, 1.6, "happy")),
  "pagina-2.svg": svg(sky("night"), night_ground(), lumi(380, 280, 5.2, "yawn", False, "#d9c27a"), text_fx(560, 150, "Aaaah...", 46, "#fff6d0"), text_fx(620, 230, "z z z", 38, "#c8c2e8")),
  "pagina-3.svg": svg(sky("night"), night_ground(), moon(590, 170, 85), lumi(280, 320, 4.4, "sleepy", True, "#e6cf7d"), text_fx(560, 330, "Shhh...", 40, "#fff6d0")),
  "pagina-4.svg": svg(sky("night"), night_ground(), cottage(400, 520, 1.3), lumi(400, 170, 4.5, "sleepy"), "".join(lumi(x, y, 1, "sleepy", False, "#fff0b3") for x, y in [(120, 110), (690, 90), (220, 250), (610, 260)])),
}
for name, content in pages.items():
    open(os.path.join(d, name), "w").write(content)
print("ok")
