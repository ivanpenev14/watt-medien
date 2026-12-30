"""Watt?! V22 Magnetfeld und Spule: Nachts auf dem Schrottplatz, die runde Magnetscheibe eines Krans hält ein altes Auto
in der Luft, darunter sitzt ein Waschbär und schaut hoch. Illustrationsstil der Thumbnails (V13-Bausteine), kein Mensch,
kein Firmenlogo. Baut v22_a.html, v22_b.html (1280x720) und v22_tiktok.html (1080x1920).
Aufruf: python3 v22_bau.py ZIELORDNER   (danach werkzeuge/thumbs_render.sh ZIELORDNER)
"""
import sys, os, random
sys.path.insert(0, "/mnt/project-files/youtube-kanal/video13/thumbs")
from v13_bau import seite, UMRISS  # noqa: E402

DEFS2 = '''
<linearGradient id="nacht" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#081426"/><stop offset=".6" stop-color="#10263F"/><stop offset="1" stop-color="#193653"/></linearGradient>
<linearGradient id="scheibe" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#7F8D9B"/><stop offset=".5" stop-color="#C6D0DA"/><stop offset="1" stop-color="#6E7B88"/></linearGradient>
<linearGradient id="kappe" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#DCE4EC"/><stop offset="1" stop-color="#8E9BA8"/></linearGradient>
<linearGradient id="boden" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#3A3029"/><stop offset="1" stop-color="#1B1612"/></linearGradient>
<linearGradient id="auto" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#6FB1E0"/><stop offset="1" stop-color="#2F6FA3"/></linearGradient>
<linearGradient id="wb" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#B4BDC7"/><stop offset="1" stop-color="#7B8793"/></linearGradient>
<linearGradient id="wbD" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#8E99A5"/><stop offset="1" stop-color="#5E6975"/></linearGradient>
<radialGradient id="mond" cx=".5" cy=".5" r=".5">
  <stop offset="0" stop-color="#FFF6D0" stop-opacity=".55"/><stop offset=".45" stop-color="#FFE9A6" stop-opacity=".16"/><stop offset="1" stop-color="#FFE9A6" stop-opacity="0"/></radialGradient>
<radialGradient id="feld" cx=".5" cy=".5" r=".5">
  <stop offset="0" stop-color="#22D3EE" stop-opacity=".50"/><stop offset=".6" stop-color="#22D3EE" stop-opacity=".12"/><stop offset="1" stop-color="#22D3EE" stop-opacity="0"/></radialGradient>
<pattern id="warn" width="44" height="44" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
  <rect width="44" height="44" fill="#FFC400"/><rect width="22" height="44" fill="#1A222C"/></pattern>'''


def sterne(b, h, n, seed):
    rnd = random.Random(seed)
    t = []
    for _ in range(n):
        x, y, r = rnd.uniform(0, b), rnd.uniform(0, h * 0.62), rnd.uniform(1.5, 4.0)
        t.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#FFF" opacity="{rnd.uniform(.3, .85):.2f}"/>')
    return "\n".join(t)


def mond(x, y, r=58):
    return (f'<circle cx="{x}" cy="{y}" r="{r*3.2:.0f}" fill="url(#mond)"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFF1BF" stroke="{UMRISS}" stroke-width="7"/>'
            f'<circle cx="{x - r*0.3:.0f}" cy="{y - r*0.2:.0f}" r="{r*0.18:.0f}" fill="#E9D79A"/>'
            f'<circle cx="{x + r*0.25:.0f}" cy="{y + r*0.3:.0f}" r="{r*0.12:.0f}" fill="#E9D79A"/>')


def schrott(b, y, seed=7):
    """Dunkle Schrotthaufen und gepresste Autopakete am Horizont."""
    rnd = random.Random(seed)
    t, x = [], -40
    while x < b:
        w = rnd.randint(150, 260)
        if rnd.random() < 0.45:
            n = rnd.randint(2, 4)
            for k in range(n):
                t.append(f'<rect x="{x + rnd.randint(-8, 8)}" y="{y - (k + 1) * 46}" width="{w - 30}" height="44" fill="#0C1B2D" stroke="#14283E" stroke-width="3"/>')
        else:
            h = rnd.randint(70, 150)
            p = [(x, y)]
            for k in range(1, 6):
                p.append((x + w * k / 6, y - h * (1 - abs(k - 3) / 3.4) - rnd.randint(0, 26)))
            p.append((x + w, y))
            t.append('<polygon points="' + " ".join(f"{a:.0f},{c:.0f}" for a, c in p) + '" fill="#0C1B2D"/>')
        x += w + rnd.randint(-20, 10)
    return "\n".join(t)


def auto(x, y, s=1.0):
    """Altes Auto von der Seite, Dachmitte oben bei (x, y). Rund 430 breit, 165 hoch (vor Skalierung)."""
    U = UMRISS
    t = [f'<g transform="translate({x},{y}) scale({s})" stroke-linejoin="round" stroke-linecap="round">']
    t.append(f'<path d="M -128,62 L -92,8 Q -86,0 -74,0 L 60,0 Q 74,0 84,10 L 132,62 Z" fill="url(#auto)" stroke="{U}" stroke-width="10"/>')
    t.append(f'<path d="M -208,60 L 196,60 Q 216,62 216,82 L 216,112 Q 216,126 202,126 L -202,126 Q -216,126 -216,112 L -216,76 Q -216,62 -208,60 Z" fill="url(#auto)" stroke="{U}" stroke-width="10"/>')
    t.append(f'<path d="M -104,56 L -76,16 L -10,16 L -10,56 Z" fill="#BFE6FA" stroke="{U}" stroke-width="6"/>')
    t.append(f'<path d="M 6,56 L 6,16 L 58,16 L 104,56 Z" fill="#BFE6FA" stroke="{U}" stroke-width="6"/>')
    t.append(f'<line x1="-2" y1="62" x2="-2" y2="122" stroke="{U}" stroke-width="5"/>')
    t.append(f'<rect x="-44" y="72" width="26" height="8" rx="4" fill="{U}"/>')
    t.append(f'<rect x="196" y="74" width="22" height="20" rx="6" fill="#FFE27A" stroke="{U}" stroke-width="5"/>')
    t.append(f'<rect x="-220" y="76" width="14" height="18" rx="5" fill="#F2545B" stroke="{U}" stroke-width="5"/>')
    for rx, ry, rr in ((-150, 92, 15), (70, 100, 12), (150, 78, 9)):
        t.append(f'<ellipse cx="{rx}" cy="{ry}" rx="{rr * 1.5:.0f}" ry="{rr}" fill="#B8683A" opacity=".9"/>')
    for wx in (-130, 128):
        t.append(f'<circle cx="{wx}" cy="128" r="42" fill="#1C2530" stroke="{U}" stroke-width="9"/>')
        t.append(f'<circle cx="{wx}" cy="128" r="17" fill="#AEB9C4" stroke="{U}" stroke-width="5"/>')
    t.append('</g>')
    return "\n".join(t)


def dose(x, y, s=1.0, rot=0):
    """Leere Konservendose, Mitte (x, y)."""
    U = UMRISS
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<rect x="-26" y="-36" width="52" height="72" rx="7" fill="#D5DDE5" stroke="{U}" stroke-width="7"/>'
            + "".join(f'<line x1="-22" y1="{k}" x2="22" y2="{k}" stroke="#8E9BA8" stroke-width="5"/>' for k in (-18, -6, 6, 18))
            + f'<rect x="-26" y="-36" width="52" height="12" rx="5" fill="#F4F6F8" stroke="{U}" stroke-width="5"/></g>')


def kran(x, y, s=1.0, seil=900):
    """Runde Magnetscheibe eines Krans an drei Ketten, Unterkante Mitte bei (x, y)."""
    U = UMRISS
    t = [f'<g transform="translate({x},{y}) scale({s})" stroke-linejoin="round" stroke-linecap="round">']
    t.append('<ellipse cx="0" cy="40" rx="330" ry="170" fill="url(#feld)"/>')
    t.append(f'<line x1="0" y1="-350" x2="0" y2="{-seil}" stroke="{U}" stroke-width="18"/>')
    t.append(f'<line x1="0" y1="-350" x2="0" y2="{-seil}" stroke="#8E9BA8" stroke-width="8"/>')
    for kx in (-128, 0, 128):
        t.append(f'<line x1="0" y1="-318" x2="{kx}" y2="-104" stroke="{U}" stroke-width="18"/>')
        t.append(f'<line x1="0" y1="-318" x2="{kx}" y2="-104" stroke="#AEB9C4" stroke-width="8" stroke-dasharray="16 10"/>')
    t.append(f'<rect x="-34" y="-372" width="68" height="64" rx="12" fill="#FFC400" stroke="{U}" stroke-width="9"/>')
    t.append(f'<circle cx="0" cy="-340" r="11" fill="{U}"/>')
    t.append(f'<path d="M -160,-72 L -122,-112 L 122,-112 L 160,-72 Z" fill="url(#kappe)" stroke="{U}" stroke-width="10"/>')
    t.append(f'<rect x="-200" y="-76" width="400" height="76" rx="18" fill="url(#scheibe)" stroke="{U}" stroke-width="10"/>')
    t.append(f'<rect x="-196" y="-50" width="392" height="24" fill="url(#warn)" stroke="{U}" stroke-width="5"/>')
    t.append(f'<rect x="-184" y="-6" width="368" height="16" rx="6" fill="#39434E" stroke="{U}" stroke-width="7"/>')
    t.append('</g>')
    return "\n".join(t)


def waschbaer(x, y, s=1.0):
    """Sitzender Waschbär von der Seite, schaut nach rechts oben. Mitte unten (x, y), rund 400 hoch (vor Skalierung)."""
    U = UMRISS
    D = "#232B35"
    t = [f'<g transform="translate({x},{y}) scale({s})" stroke-linejoin="round" stroke-linecap="round">']
    # Schwanz mit Ringen
    schwanz = "M -30,-20 Q -150,-10 -235,-46 Q -300,-84 -268,-150 Q -236,-196 -170,-150 Q -110,-104 -40,-110 Z"
    t.append(f'<clipPath id="sclip"><path d="{schwanz}"/></clipPath>')
    t.append(f'<path d="{schwanz}" fill="url(#wb)" stroke="{U}" stroke-width="10"/>')
    t.append('<g clip-path="url(#sclip)">')
    for x1, y1, x2, y2 in ((-78, -140, -70, 0), (-128, -150, -124, 0), (-180, -180, -182, 0), (-236, -200, -232, -10)):
        t.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{D}" stroke-width="24"/>')
    t.append(f'<path d="M -268,-60 Q -300,-110 -266,-160 Q -244,-186 -212,-170 Q -262,-140 -268,-60 Z" fill="{D}"/>')
    t.append('</g>')
    t.append(f'<path d="{schwanz}" fill="none" stroke="{U}" stroke-width="10"/>')
    # Rumpf
    t.append(f'<path d="M -100,0 Q -150,-130 -70,-232 Q 6,-298 80,-246 Q 128,-150 108,0 Z" fill="url(#wb)" stroke="{U}" stroke-width="10"/>')
    t.append(f'<path d="M 34,-248 Q 114,-212 114,-140 Q 106,-50 70,-26 Q 34,-110 24,-180 Q 18,-222 34,-248 Z" fill="#E3E8ED" stroke="{U}" stroke-width="7"/>')
    # Hinterlauf
    t.append(f'<path d="M -96,0 Q -112,-74 -52,-100 Q 2,-104 12,-52 Q 14,-14 -8,0 Z" fill="url(#wbD)" stroke="{U}" stroke-width="9"/>')
    t.append(f'<path d="M -34,0 Q -34,-22 -4,-22 L 36,-22 Q 54,-22 54,-8 L 54,0 Z" fill="{D}" stroke="{U}" stroke-width="8"/>')
    # Vorderlauf
    t.append(f'<path d="M 58,-150 L 66,-18 Q 66,0 84,0 L 124,0 Q 134,0 132,-12 Q 128,-24 112,-24 L 110,-150 Z" fill="url(#wb)" stroke="{U}" stroke-width="9"/>')
    t.append(f'<path d="M 65,-40 L 66,-18 Q 66,0 84,0 L 124,0 Q 134,0 132,-12 Q 128,-24 112,-24 L 111,-40 Z" fill="{D}" stroke="{U}" stroke-width="8"/>')
    # Kopf, nach oben gedreht
    t.append('<g transform="translate(58,-306) rotate(-24)">')
    t.append(f'<path d="M -66,-38 Q -84,-104 -32,-88 Q -16,-72 -20,-50 Z" fill="url(#wbD)" stroke="{U}" stroke-width="9"/>')
    t.append('<path d="M -58,-48 Q -66,-84 -38,-76 Q -30,-66 -32,-54 Z" fill="#E3E8ED"/>')
    t.append(f'<path d="M 10,-60 Q 16,-112 56,-92 Q 66,-70 50,-48 Z" fill="url(#wbD)" stroke="{U}" stroke-width="9"/>')
    t.append('<path d="M 22,-62 Q 26,-94 48,-82 Q 54,-70 44,-56 Z" fill="#E3E8ED"/>')
    t.append(f'<path d="M -88,0 Q -94,-64 -22,-74 Q 50,-80 80,-34 L 140,2 Q 152,12 140,26 L 86,46 Q 40,72 -22,64 Q -72,58 -104,46 Q -76,26 -88,0 Z" fill="url(#wb)" stroke="{U}" stroke-width="10"/>')
    t.append(f'<path d="M 44,-4 Q 92,-12 140,4 Q 151,12 140,25 L 86,45 Q 56,58 30,52 Q 22,22 44,-4 Z" fill="#F4F6F8" stroke="{U}" stroke-width="6"/>')
    t.append(f'<path d="M -44,-18 Q 10,-50 64,-28 Q 74,-4 46,16 Q 0,36 -56,34 Q -72,8 -44,-18 Z" fill="{D}" stroke="{U}" stroke-width="6"/>')
    t.append('<path d="M -40,-30 Q 12,-62 68,-36" fill="none" stroke="#F4F6F8" stroke-width="10"/>')
    t.append('<circle cx="26" cy="-6" r="15" fill="#FFF"/>')
    t.append(f'<circle cx="31" cy="-10" r="8" fill="{U}"/>')
    t.append('<circle cx="34" cy="-13" r="3" fill="#FFF"/>')
    t.append(f'<ellipse cx="141" cy="12" rx="14" ry="12" fill="{U}"/>')
    t.append('</g>')
    t.append('</g>')
    return "\n".join(t)


def thumb(gross, band, b=1280, h=720, lay=None, txt_x=40, txt_y=60, gr=220, bandgr=54, logo_y=None):
    lay = lay or dict(kx=965, ky=250, ks=1.0, as_=1.0, wx=560, wy=676, ws=0.66, mx=1226, my=92, boden=636, dx=1130, dy=252, ds=0.62)
    bo = lay["boden"]
    breite_band = len(band) * bandgr * 0.6 + 70
    ky, ks = lay["ky"], lay["ks"]
    return f'''
<rect width="{b}" height="{h}" fill="url(#nacht)"/>
{sterne(b, h, 60 if h < 1000 else 110, 22)}
{mond(lay["mx"], lay["my"], 44 if h < 1000 else 70)}
{schrott(b, bo + 4)}
<rect x="0" y="{bo}" width="{b}" height="{h - bo}" fill="url(#boden)" stroke="{UMRISS}" stroke-width="7"/>
<rect x="0" y="{bo}" width="{b}" height="14" fill="#5A4B3F" stroke="{UMRISS}" stroke-width="5"/>
{kran(lay["kx"], ky, ks)}
{auto(lay["kx"], ky + 12 * ks, lay["as_"] * ks)}
{dose(lay["dx"], lay["dy"] + 30 * ks, lay["ds"] * ks, 6)}
{waschbaer(lay["wx"], lay["wy"], lay["ws"])}
<rect width="{b}" height="{h}" fill="url(#vignette)"/>
<rect width="{b}" height="{h}" fill="url(#links)"/>
<g font-weight="900">
 <text x="{txt_x}" y="{txt_y + gr*0.8:.0f}" font-size="{gr}" fill="none" stroke="{UMRISS}" stroke-width="{gr*0.12:.0f}" stroke-linejoin="round">{gross}</text>
 <text x="{txt_x}" y="{txt_y + gr*0.8:.0f}" font-size="{gr}" fill="url(#txtY)">{gross}</text>
</g>
<g transform="translate({txt_x + 10},{txt_y + gr*1.04:.0f}) rotate(-4)">
 <rect x="0" y="0" width="{breite_band:.0f}" height="{bandgr*1.6:.0f}" rx="14" fill="#F2545B" stroke="{UMRISS}" stroke-width="6"/>
 <text x="35" y="{bandgr*1.16:.0f}" font-size="{bandgr}" font-weight="800" fill="#FFF">{band}</text>
</g>
<text x="40" y="{logo_y or h-40}" font-size="{b*0.05:.0f}" font-weight="900" fill="#FFF" stroke="{UMRISS}" stroke-width="8" paint-order="stroke">Watt<tspan fill="#22D3EE">?</tspan><tspan fill="#FFC400">!</tspan></text>'''


def main():
    ziel = sys.argv[1]
    os.makedirs(ziel, exist_ok=True)
    w = lambda n, s: open(os.path.join(ziel, n), "w", encoding="utf-8").write(s)
    w("v22_a.html", seite("Watt?! V22 A", 1280, 720, thumb("Hält?!", "ohne Haken", gr=190, bandgr=52, txt_y=44), DEFS2, "#0E2232"))
    w("v22_b.html", seite("Watt?! V22 B", 1280, 720, thumb("Nur Strom", "hält das Auto?!", gr=128, bandgr=50, txt_y=56), DEFS2, "#0E2232"))
    w("v22_tiktok.html", seite("Watt?! V22 TikTok", 1080, 1920,
      thumb("Hält?!", "ohne Haken", 1080, 1920,
            lay=dict(kx=720, ky=1080, ks=1.45, as_=1.0, wx=262, wy=1600, ws=0.82, mx=930, my=250, boden=1470, dx=959, dy=1083, ds=0.62),
            txt_x=60, txt_y=330, gr=185, bandgr=58, logo_y=1668), DEFS2, "#0E2232"))
    print("v22_a.html, v22_b.html, v22_tiktok.html geschrieben")


if __name__ == "__main__":
    main()
