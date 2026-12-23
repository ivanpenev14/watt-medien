"""Watt?! V21 Transformator: Nachts an der Strassenecke, ein Fuchs sitzt vor dem grauen Trafokasten und spitzt die Ohren,
der Kasten brummt (Schallbögen). Illustrationsstil der Thumbnails (V13-Bausteine), kein Mensch, kein Firmenlogo.
Baut v21_a.html, v21_b.html (1280x720) und v21_tiktok.html (1080x1920).
Aufruf: python3 v21_bau.py ZIELORDNER   (danach werkzeuge/thumbs_render.sh ZIELORDNER)
"""
import sys, os, math, random
sys.path.insert(0, "/mnt/project-files/youtube-kanal/video13/thumbs")
from v13_bau import seite, UMRISS  # noqa: E402

DEFS2 = '''
<linearGradient id="nacht" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#081426"/><stop offset=".6" stop-color="#10263F"/><stop offset="1" stop-color="#193653"/></linearGradient>
<linearGradient id="kasten" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#9AA8B6"/><stop offset=".5" stop-color="#C6D0DA"/><stop offset="1" stop-color="#7F8D9B"/></linearGradient>
<linearGradient id="kdach" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#DCE4EC"/><stop offset="1" stop-color="#8E9BA8"/></linearGradient>
<linearGradient id="sockel" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#5C6976"/><stop offset="1" stop-color="#39434E"/></linearGradient>
<linearGradient id="strasse" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#2B3B4D"/><stop offset="1" stop-color="#162230"/></linearGradient>
<linearGradient id="fuchs" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#FF9A3D"/><stop offset="1" stop-color="#E0661B"/></linearGradient>
<linearGradient id="fuchsD" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#F07F2A"/><stop offset="1" stop-color="#C4530F"/></linearGradient>
<radialGradient id="mond" cx=".5" cy=".5" r=".5">
  <stop offset="0" stop-color="#FFF6D0" stop-opacity=".55"/><stop offset=".45" stop-color="#FFE9A6" stop-opacity=".16"/><stop offset="1" stop-color="#FFE9A6" stop-opacity="0"/></radialGradient>
<radialGradient id="brumm" cx=".5" cy=".5" r=".5">
  <stop offset="0" stop-color="#22D3EE" stop-opacity=".42"/><stop offset=".6" stop-color="#22D3EE" stop-opacity=".10"/><stop offset="1" stop-color="#22D3EE" stop-opacity="0"/></radialGradient>'''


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


def haeuser(b, y, seed=4, frei=None):
    """Dunkle Häuserzeile am Horizont, ein paar warme Fenster."""
    rnd = random.Random(seed)
    t, x = [], -20
    while x < b:
        w, h = rnd.randint(110, 190), rnd.randint(90, 190)
        giebel = rnd.random() < 0.6
        if giebel:
            t.append(f'<polygon points="{x},{y} {x},{y-h} {x+w/2:.0f},{y-h-48} {x+w},{y-h} {x+w},{y}" fill="#0C1B2D"/>')
        else:
            t.append(f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="#0C1B2D"/>')
        for _ in range(rnd.randint(0, 2)):
            fx, fy = x + rnd.randint(16, w - 40), y - rnd.randint(34, h - 20)
            if frei and frei[0] - 30 < fx < frei[1] + 30:
                continue
            t.append(f'<rect x="{fx}" y="{fy}" width="20" height="24" fill="#FFC95A" opacity=".75"/>')
        x += w + rnd.randint(-6, 14)
    return "\n".join(t)


def blitzdreieck(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<polygon points="0,-58 56,40 -56,40" fill="#FFC400" stroke="{UMRISS}" stroke-width="9" stroke-linejoin="round"/>'
            f'<polygon points="6,-30 -16,8 -2,8 -10,32 18,-4 4,-4 12,-30" fill="{UMRISS}"/></g>')


def station(x, y, s=1.0):
    """Kompakte Trafostation von vorn, Mitte unten (x, y). Breite 380, Höhe 330 (vor Skalierung)."""
    t = [f'<g transform="translate({x},{y}) scale({s})">']
    t.append('<ellipse cx="0" cy="-170" rx="330" ry="270" fill="url(#brumm)"/>')
    t.append(f'<rect x="-200" y="-34" width="400" height="34" fill="url(#sockel)" stroke="{UMRISS}" stroke-width="9"/>')
    t.append(f'<rect x="-180" y="-300" width="360" height="270" fill="url(#kasten)" stroke="{UMRISS}" stroke-width="10"/>')
    t.append(f'<path d="M -206,-296 L -190,-334 L 190,-334 L 206,-296 Z" fill="url(#kdach)" stroke="{UMRISS}" stroke-width="10" stroke-linejoin="round"/>')
    # Doppeltür mit Lüftungsschlitzen
    for dx in (-158, 6):
        t.append(f'<rect x="{dx}" y="-272" width="152" height="226" rx="6" fill="#B3BEC9" stroke="{UMRISS}" stroke-width="7"/>')
        for k in range(5):
            yy = -122 + k * 15
            t.append(f'<line x1="{dx+22}" y1="{yy}" x2="{dx+130}" y2="{yy}" stroke="#5C6976" stroke-width="7" stroke-linecap="round"/>')
    t.append(f'<rect x="-12" y="-176" width="12" height="44" rx="5" fill="#39434E" stroke="{UMRISS}" stroke-width="4"/>')
    t.append(blitzdreieck(82, -206, 0.82))
    t.append('</g>')
    return "\n".join(t)


def boegen(x, y, s=1.0, n=3, links=True, farbe="#22D3EE"):
    """Schallbögen (das Brummen), vom Kasten weg."""
    t = [f'<g transform="translate({x},{y}) scale({-s if links else s},{s})" fill="none" stroke-linecap="round">']
    for k in range(n):
        r = 46 + k * 40
        d = f'M {r*math.cos(math.radians(-42)):.1f},{r*math.sin(math.radians(-42)):.1f} A {r},{r} 0 0 1 {r*math.cos(math.radians(42)):.1f},{r*math.sin(math.radians(42)):.1f}'
        t.append(f'<path d="{d}" stroke="{UMRISS}" stroke-width="{24 - k*2}"/>')
        t.append(f'<path d="{d}" stroke="{farbe}" stroke-width="{13 - k*1.5:.1f}" opacity="{1 - k*0.2:.2f}"/>')
    t.append('</g>')
    return "\n".join(t)


def fuchs(x, y, s=1.0):
    """Sitzender Fuchs von der Seite, schaut nach rechts oben, Ohren gespitzt. Mitte unten (x, y), rund 400 hoch (vor Skalierung)."""
    U = UMRISS
    t = [f'<g transform="translate({x},{y}) scale({s})" stroke-linejoin="round" stroke-linecap="round">']
    # Schwanz (liegt nach links, Spitze weiss)
    t.append(f'<path d="M -30,-20 Q -150,-10 -235,-46 Q -300,-84 -268,-150 Q -236,-196 -170,-150 Q -110,-104 -40,-110 Z" fill="url(#fuchsD)" stroke="{U}" stroke-width="10"/>')
    t.append(f'<path d="M -236,-48 Q -300,-84 -268,-150 Q -246,-182 -212,-170 Q -238,-118 -236,-48 Z" fill="#FFF7EC" stroke="{U}" stroke-width="8"/>')
    # Rumpf
    t.append(f'<path d="M -86,0 Q -128,-130 -58,-236 Q 6,-300 70,-250 Q 112,-150 96,0 Z" fill="url(#fuchs)" stroke="{U}" stroke-width="10"/>')
    # Brust weiss
    t.append(f'<path d="M 22,-262 Q 104,-222 104,-150 Q 70,-128 38,-150 Q 30,-204 -2,-242 Z" fill="#FFF7EC" stroke="{U}" stroke-width="7"/>')
    # Hinterlauf
    t.append(f'<path d="M -84,0 Q -98,-70 -44,-96 Q 4,-100 14,-50 Q 16,-14 -6,0 Z" fill="url(#fuchsD)" stroke="{U}" stroke-width="9"/>')
    t.append(f'<path d="M -30,0 Q -30,-22 0,-22 L 34,-22 Q 50,-22 50,-8 L 50,0 Z" fill="#2A1E1A" stroke="{U}" stroke-width="8"/>')
    # Vorderläufe (dunkle Strümpfe)
    t.append(f'<path d="M 50,-150 L 58,-18 Q 58,0 76,0 L 114,0 Q 124,0 122,-12 Q 118,-24 102,-24 L 100,-150 Z" fill="url(#fuchs)" stroke="{U}" stroke-width="9"/>')
    t.append(f'<path d="M 56,-62 L 58,-18 Q 58,0 76,0 L 114,0 Q 124,0 122,-12 Q 118,-24 102,-24 L 101,-62 Z" fill="#2A1E1A" stroke="{U}" stroke-width="8"/>')
    # Kopf
    t.append(f'<path d="M -8,-300 Q -14,-372 52,-388 Q 112,-392 138,-346 L 214,-300 Q 224,-290 212,-280 L 120,-250 Q 60,-232 16,-262 Q -4,-278 -8,-300 Z" fill="url(#fuchs)" stroke="{U}" stroke-width="10"/>')
    # Wange und Schnauze unten weiss
    t.append(f'<path d="M 214,-298 Q 222,-290 212,-281 L 120,-251 Q 66,-236 26,-258 Q 60,-290 110,-292 Q 160,-294 214,-298 Z" fill="#FFF7EC" stroke="{U}" stroke-width="7"/>')
    t.append(f'<ellipse cx="212" cy="-292" rx="14" ry="12" fill="{U}"/>')
    # Ohren
    t.append(f'<path d="M 4,-352 L 2,-462 L 66,-384 Z" fill="url(#fuchs)" stroke="{U}" stroke-width="10"/>')
    t.append(f'<path d="M 2,-462 L 4,-416 L 28,-430 Z" fill="#2A1E1A" stroke="{U}" stroke-width="6"/>')
    t.append(f'<path d="M 70,-384 L 104,-478 L 136,-360 Z" fill="url(#fuchs)" stroke="{U}" stroke-width="10"/>')
    t.append(f'<path d="M 104,-478 L 92,-436 L 118,-428 Z" fill="#2A1E1A" stroke="{U}" stroke-width="6"/>')
    t.append(f'<path d="M 86,-386 L 104,-440 L 122,-374 Z" fill="#7A3B1F"/>')
    # Auge
    t.append(f'<ellipse cx="118" cy="-330" rx="13" ry="15" fill="{U}"/>')
    t.append('<circle cx="123" cy="-336" r="5" fill="#FFF"/>')
    t.append('</g>')
    return "\n".join(t)


def thumb(gross, band, b=1280, h=720, lay=None, txt_x=40, txt_y=60, gr=220, bandgr=54, logo_y=None):
    lay = lay or dict(sx=1030, sy=640, ss=1.12, fx=505, fy=668, fs=0.78, bx=812, by=452, bs=0.95, mx=1180, my=96, boden=628)
    bo = lay["boden"]
    breite_band = len(band) * bandgr * 0.6 + 70
    return f'''
<rect width="{b}" height="{h}" fill="url(#nacht)"/>
{sterne(b, h, 60 if h < 1000 else 110, 21)}
{mond(lay["mx"], lay["my"], 46 if h < 1000 else 70)}
{haeuser(b, bo + 4, frei=(lay["sx"] - 215*lay["ss"], lay["sx"] + 215*lay["ss"]))}
<rect x="0" y="{bo}" width="{b}" height="{h - bo}" fill="url(#strasse)" stroke="{UMRISS}" stroke-width="7"/>
<rect x="0" y="{bo}" width="{b}" height="16" fill="#52606E" stroke="{UMRISS}" stroke-width="5"/>
{station(lay["sx"], lay["sy"], lay["ss"])}
{boegen(lay["bx"], lay["by"], lay["bs"])}
{fuchs(lay["fx"], lay["fy"], lay["fs"])}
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
    w("v21_a.html", seite("Watt?! V21 A", 1280, 720, thumb("Brummt?!", "Tag und Nacht", gr=170, bandgr=52, txt_y=44), DEFS2, "#0E2232"))
    w("v21_b.html", seite("Watt?! V21 B", 1280, 720, thumb("100 Hz", "Was brummt da?!", gr=180, bandgr=50, txt_y=44), DEFS2, "#0E2232"))
    w("v21_tiktok.html", seite("Watt?! V21 TikTok", 1080, 1920,
      thumb("Brummt?!", "Tag und Nacht", 1080, 1920,
            lay=dict(sx=650, sy=1380, ss=1.75, fx=400, fy=1565, fs=1.15, bx=318, by=1010, bs=1.5, mx=900, my=240, boden=1360),
            txt_x=60, txt_y=330, gr=190, bandgr=58, logo_y=1668), DEFS2, "#0E2232"))
    print("v21_a.html, v21_b.html, v21_tiktok.html geschrieben")


if __name__ == "__main__":
    main()
