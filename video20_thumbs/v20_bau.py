"""Watt?! V20 Weihnachtsspecial: Haus bei Nacht voller Lichterketten (das «Haus gegenüber»), Tanne mit Lichtern,
Schnee. Illustrationsstil der Thumbnails (V13-Bausteine), kein Mensch.
Baut v20_a.html, v20_b.html (1280x720) und v20_tiktok.html (1080x1920).
Aufruf: python3 v20_bau.py ZIELORDNER   (danach thumbs_render.sh ZIELORDNER)
"""
import sys, os, math, random
sys.path.insert(0, "/mnt/project-files/youtube-kanal/video13/thumbs")
from v13_bau import seite, UMRISS  # noqa: E402

DEFS2 = '''
<linearGradient id="nacht" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#0A1830"/><stop offset=".65" stop-color="#132C4A"/><stop offset="1" stop-color="#1B3A5C"/></linearGradient>
<linearGradient id="wand" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#3C5674"/><stop offset="1" stop-color="#263B54"/></linearGradient>
<linearGradient id="dach" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#5A2E35"/><stop offset="1" stop-color="#3A1C22"/></linearGradient>
<linearGradient id="schnee" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#F4F9FF"/><stop offset="1" stop-color="#B9CCE0"/></linearGradient>
<linearGradient id="fenster" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#FFE9A6"/><stop offset="1" stop-color="#FFB933"/></linearGradient>
<linearGradient id="tanne" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#2E8B57"/><stop offset="1" stop-color="#14523A"/></linearGradient>
<radialGradient id="warm" cx=".5" cy=".5" r=".5">
  <stop offset="0" stop-color="#FFD45A" stop-opacity=".55"/><stop offset=".5" stop-color="#FFC400" stop-opacity=".18"/><stop offset="1" stop-color="#FFC400" stop-opacity="0"/></radialGradient>
<radialGradient id="gG" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFE27A" stop-opacity=".9"/><stop offset="1" stop-color="#FFC400" stop-opacity="0"/></radialGradient>
<radialGradient id="gC" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#7FE9FF" stop-opacity=".9"/><stop offset="1" stop-color="#22D3EE" stop-opacity="0"/></radialGradient>
<radialGradient id="gR" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FF8A8F" stop-opacity=".9"/><stop offset="1" stop-color="#F2545B" stop-opacity="0"/></radialGradient>
<radialGradient id="gN" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#9BF0A8" stop-opacity=".9"/><stop offset="1" stop-color="#5FCB6E" stop-opacity="0"/></radialGradient>'''

FARBEN = [("#FFF3B8", "gG"), ("#FFE27A", "gG"), ("#B8F4FF", "gC"), ("#FFB3B6", "gR"), ("#FFE27A", "gG"), ("#C5F7CC", "gN")]


def licht(x, y, i, r=9):
    f, g = FARBEN[i % len(FARBEN)]
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*3.4:.1f}" fill="url(#{g})"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}" stroke="{UMRISS}" stroke-width="{r*0.33:.1f}"/>')


def kette(p, n, start=0, r=9, hang=0.0):
    """Lichter gleichmässig entlang des Polygonzugs p (Liste von Punkten), optional leicht durchhängend."""
    seg = [(math.dist(p[i], p[i + 1]), p[i], p[i + 1]) for i in range(len(p) - 1)]
    ges = sum(s[0] for s in seg)
    t = []
    draht = "M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y in p)
    t.append(f'<path d="{draht}" fill="none" stroke="#0B1622" stroke-width="{max(2.5, r*0.35):.1f}" opacity=".85"/>')
    for k in range(n):
        d = (k + 0.5) / n * ges
        for l, a, b in seg:
            if d <= l:
                u = d / l
                x, y = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + hang * math.sin(math.pi * u)
                t.append(licht(x, y, start + k, r))
                break
            d -= l
    return "\n".join(t)


def haus(x, y, s=1.0):
    """Haus von vorn, Mitte unten (x, y). Breite 560, Wandhöhe 300, First 230 darüber (vor Skalierung)."""
    t = [f'<g transform="translate({x},{y}) scale({s})">']
    t.append('<ellipse cx="0" cy="-260" rx="520" ry="430" fill="url(#warm)"/>')
    # Kamin
    t.append(f'<rect x="150" y="-500" width="64" height="130" fill="#4A2A30" stroke="{UMRISS}" stroke-width="9"/>')
    t.append(f'<rect x="138" y="-516" width="88" height="30" rx="8" fill="url(#schnee)" stroke="{UMRISS}" stroke-width="7"/>')
    # Wand
    t.append(f'<rect x="-280" y="-300" width="560" height="300" fill="url(#wand)" stroke="{UMRISS}" stroke-width="10"/>')
    # Dach
    t.append(f'<polygon points="-330,-290 0,-540 330,-290" fill="url(#dach)" stroke="{UMRISS}" stroke-width="10" stroke-linejoin="round"/>')
    # Schnee auf dem Dach
    t.append(f'<path d="M -318,-298 L 0,-540 L 318,-298 L 286,-300 Q 250,-330 214,-352 Q 150,-380 96,-432 Q 40,-470 0,-496 Q -44,-466 -100,-430 Q -160,-376 -216,-350 Q -256,-326 -286,-300 Z" fill="url(#schnee)" stroke="{UMRISS}" stroke-width="7" stroke-linejoin="round"/>')
    # Fenster
    for fx in (-200, 80):
        t.append(f'<rect x="{fx}" y="-240" width="120" height="120" rx="8" fill="url(#fenster)" stroke="{UMRISS}" stroke-width="8"/>')
        t.append(f'<line x1="{fx+60}" y1="-240" x2="{fx+60}" y2="-120" stroke="{UMRISS}" stroke-width="6"/>')
        t.append(f'<line x1="{fx}" y1="-180" x2="{fx+120}" y2="-180" stroke="{UMRISS}" stroke-width="6"/>')
    # Rundfenster im Giebel
    t.append(f'<circle cx="0" cy="-390" r="38" fill="url(#fenster)" stroke="{UMRISS}" stroke-width="8"/>')
    # Tür
    t.append(f'<rect x="-52" y="-170" width="104" height="170" rx="8" fill="#7A3B2A" stroke="{UMRISS}" stroke-width="8"/>')
    t.append(f'<circle cx="30" cy="-84" r="8" fill="#FFC400" stroke="{UMRISS}" stroke-width="4"/>')
    # Lichterketten: Dachkanten, Traufe, Fenster, Tür
    t.append(kette([(-330, -282), (0, -532)], 13, 0, 11))
    t.append(kette([(0, -532), (330, -282)], 13, 3, 11))
    t.append(kette([(-280, -296), (280, -296)], 16, 1, 9, hang=22))
    for fx in (-200, 80):
        t.append(kette([(fx - 12, -108), (fx - 12, -252), (fx + 132, -252), (fx + 132, -108), (fx - 12, -108)], 16, 2, 7))
    t.append(kette([(-66, 0), (-66, -184), (66, -184), (66, 0)], 12, 4, 7))
    t.append(kette([(-280, -14), (-80, -14)], 6, 0, 8))
    t.append(kette([(80, -14), (280, -14)], 6, 2, 8))
    t.append('</g>')
    return "\n".join(t)


def tanne(x, y, s=1.0):
    t = [f'<g transform="translate({x},{y}) scale({s})">']
    t.append('<ellipse cx="0" cy="-200" rx="210" ry="260" fill="url(#warm)" opacity=".8"/>')
    t.append(f'<rect x="-18" y="-40" width="36" height="46" fill="#5B3A22" stroke="{UMRISS}" stroke-width="7"/>')
    for i, (w, yo, hh) in enumerate(((150, -40, 150), (120, -140, 140), (88, -230, 130))):
        t.append(f'<polygon points="{-w},{yo} 0,{yo-hh} {w},{yo}" fill="url(#tanne)" stroke="{UMRISS}" stroke-width="9" stroke-linejoin="round"/>')
        t.append(f'<path d="M {-w*0.55:.0f},{yo-hh*0.45:.0f} L 0,{yo-hh} L {w*0.55:.0f},{yo-hh*0.45:.0f} Q {w*0.2:.0f},{yo-hh*0.62:.0f} 0,{yo-hh*0.52:.0f} Q {-w*0.2:.0f},{yo-hh*0.62:.0f} {-w*0.55:.0f},{yo-hh*0.45:.0f} Z" fill="url(#schnee)" stroke="{UMRISS}" stroke-width="6" stroke-linejoin="round"/>')
    t.append(kette([(-118, -62), (118, -98)], 7, 1, 9))
    t.append(kette([(-92, -162), (92, -196)], 6, 3, 9))
    t.append(kette([(-60, -250), (60, -280)], 4, 0, 9))
    # Stern
    pts = []
    for k in range(10):
        r = 34 if k % 2 == 0 else 14
        a = -math.pi / 2 + k * math.pi / 5
        pts.append(f"{r*math.cos(a):.1f},{-372 + r*math.sin(a):.1f}")
    t.append(f'<circle cx="0" cy="-372" r="70" fill="url(#gG)"/>')
    t.append(f'<polygon points="{" ".join(pts)}" fill="#FFC400" stroke="{UMRISS}" stroke-width="7" stroke-linejoin="round"/>')
    t.append('</g>')
    return "\n".join(t)


def preisschild(x, y, s=1.0, winkel=12, text="?"):
    return (f'<g transform="translate({x},{y}) rotate({winkel}) scale({s})">'
            f'<path d="M -120,-70 L 70,-70 L 130,0 L 70,70 L -120,70 Z" fill="#F2545B" stroke="{UMRISS}" stroke-width="10" stroke-linejoin="round"/>'
            f'<circle cx="84" cy="0" r="14" fill="{UMRISS}"/>'
            f'<text x="-30" y="42" text-anchor="middle" font-size="120" font-weight="900" fill="#FFF">{text}</text></g>')


def flocken(b, h, n, seed):
    rnd = random.Random(seed)
    t = []
    for _ in range(n):
        x, y, r = rnd.uniform(0, b), rnd.uniform(0, h * 0.86), rnd.uniform(2.5, 6.5)
        t.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#FFF" opacity="{rnd.uniform(.35, .85):.2f}"/>')
    return "\n".join(t)


def thumb(gross, band, b=1280, h=720, lay=None, txt_x=40, txt_y=60, gr=220, bandgr=54, logo_y=None):
    lay = lay or dict(hx=905, hy=654, hs=0.92, tx=1196, ty=668, ts=0.5, px=500, py=480, ps=0.8, boden=640)
    bo = lay["boden"]
    breite_band = len(band) * bandgr * 0.6 + 70
    return f'''
<rect width="{b}" height="{h}" fill="url(#nacht)"/>
{flocken(b, h, 70 if h < 1000 else 130, 20)}
<path d="M 0,{bo} Q {b*0.25:.0f},{bo-26} {b*0.5:.0f},{bo-6} T {b},{bo-14} L {b},{h} L 0,{h} Z" fill="url(#schnee)" stroke="{UMRISS}" stroke-width="7"/>
{haus(lay["hx"], lay["hy"], lay["hs"])}
{tanne(lay["tx"], lay["ty"], lay["ts"])}
{preisschild(lay["px"], lay["py"], lay["ps"])}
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
    w("v20_a.html", seite("Watt?! V20 A", 1280, 720, thumb("Teuer?!", "2000 Lämpchen", gr=180, bandgr=52, txt_y=50), DEFS2, "#0E2232"))
    w("v20_b.html", seite("Watt?! V20 B", 1280, 720, thumb("2000", "Lämpchen. Was kostet das?!", gr=200, bandgr=38, txt_y=50), DEFS2, "#0E2232"))
    w("v20_tiktok.html", seite("Watt?! V20 TikTok", 1080, 1920,
      thumb("Teuer?!", "2000 Lämpchen", 1080, 1920,
            lay=dict(hx=490, hy=1545, hs=1.36, tx=925, ty=1568, ts=0.95, px=800, py=700, ps=1.05, boden=1520),
            txt_x=60, txt_y=330, gr=235, bandgr=58, logo_y=1625), DEFS2, "#0E2232"))
    print("v20_a.html, v20_b.html, v20_tiktok.html geschrieben")


if __name__ == "__main__":
    main()
