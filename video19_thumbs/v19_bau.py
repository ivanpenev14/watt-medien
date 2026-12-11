"""Watt?! V19: Waschmaschine von vorn mit rotem Schein (230 V am Gehaeuse), davor ein schlafender Hund.
Illustrationsstil der Thumbnails (V13-Bausteine), kein Mensch.
Baut v19_a.html, v19_b.html (1280x720) und v19_tiktok.html (1080x1920).
Aufruf: python3 v19_bau.py ZIELORDNER   (danach thumbs_render.sh ZIELORDNER)
"""
import sys, os
sys.path.insert(0, "/mnt/project-files/youtube-kanal/video13/thumbs")
from v13_bau import seite, hintergrund, UMRISS  # noqa: E402

DEFS2 = '''
<linearGradient id="blech" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#F6F8FA"/><stop offset=".55" stop-color="#DDE4EA"/><stop offset="1" stop-color="#A9B5C1"/></linearGradient>
<linearGradient id="blende" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#C9D3DD"/><stop offset="1" stop-color="#8C9AA8"/></linearGradient>
<radialGradient id="glasG" cx=".4" cy=".35" r=".7">
  <stop offset="0" stop-color="#2F6C92"/><stop offset=".6" stop-color="#16364F"/><stop offset="1" stop-color="#0B1E2E"/></radialGradient>
<radialGradient id="gefahr" cx=".5" cy=".5" r=".5">
  <stop offset="0" stop-color="#FF3B46" stop-opacity=".85"/><stop offset=".55" stop-color="#FF3B46" stop-opacity=".35"/><stop offset="1" stop-color="#FF3B46" stop-opacity="0"/></radialGradient>
<linearGradient id="fell" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#E2A65C"/><stop offset="1" stop-color="#B0702C"/></linearGradient>
<linearGradient id="ohr" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#8A5220"/><stop offset="1" stop-color="#6B3D15"/></linearGradient>
<linearGradient id="bodenG" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#1B3248"/><stop offset="1" stop-color="#0A1826"/></linearGradient>'''


def blitz(x, y, s=1.0, winkel=0):
    return (f'<g transform="translate({x},{y}) rotate({winkel}) scale({s})">'
            f'<polygon points="10,-60 -30,6 -4,6 -14,60 34,-14 6,-14 22,-60" fill="#FFC400" stroke="{UMRISS}" stroke-width="7" stroke-linejoin="round"/></g>')


def maschine(x, y, s=1.0):
    """Frontlader von vorn, Mitte unten (x, y), Breite 360*s, Hoehe 450*s."""
    t = [f'<g transform="translate({x},{y}) scale({s})">']
    t.append('<ellipse cx="0" cy="-220" rx="390" ry="400" fill="url(#gefahr)"/>')
    t.append('<ellipse cx="0" cy="8" rx="230" ry="26" fill="#000" opacity=".4"/>')
    for fx in (-130, 130):
        t.append(f'<rect x="{fx - 26}" y="-14" width="52" height="22" rx="5" fill="#1B2733" stroke="{UMRISS}" stroke-width="6"/>')
    t.append(f'<rect x="-180" y="-450" width="360" height="440" rx="22" fill="url(#blech)" stroke="#FF3B46" stroke-width="22" opacity=".9"/>')
    t.append(f'<rect x="-180" y="-450" width="360" height="440" rx="22" fill="url(#blech)" stroke="{UMRISS}" stroke-width="10"/>')
    t.append(f'<rect x="-164" y="-436" width="328" height="70" rx="12" fill="url(#blende)" stroke="{UMRISS}" stroke-width="6"/>')
    t.append(f'<circle cx="-118" cy="-401" r="22" fill="#F6F8FA" stroke="{UMRISS}" stroke-width="6"/>')
    t.append(f'<line x1="-118" y1="-401" x2="-106" y2="-416" stroke="{UMRISS}" stroke-width="6" stroke-linecap="round"/>')
    t.append(f'<rect x="20" y="-424" width="124" height="46" rx="8" fill="#0B1622"/>')
    t.append('<text x="82" y="-388" text-anchor="middle" font-size="36" font-weight="900" fill="#22D3EE">40°</text>')
    t.append(f'<circle cx="0" cy="-190" r="138" fill="#B4C0CC" stroke="{UMRISS}" stroke-width="10"/>')
    t.append(f'<circle cx="0" cy="-190" r="102" fill="url(#glasG)" stroke="{UMRISS}" stroke-width="8"/>')
    for a in (20, 140, 260):
        t.append(f'<path d="M 62,0 A 62,62 0 0 1 4,62" fill="none" stroke="#39B8D6" stroke-width="14" stroke-linecap="round" transform="translate(0,-190) rotate({a})"/>')
    t.append('<path d="M -70,-236 q 26,-34 62,-40" fill="none" stroke="#FFF" stroke-width="9" stroke-linecap="round" opacity=".55"/>')
    t.append(f'<rect x="126" y="-226" width="20" height="72" rx="8" fill="#5C6B7A" stroke="{UMRISS}" stroke-width="5"/>')
    t.append('</g>')
    return "\n".join(t)


def hund(x, y, s=1.0):
    """Schlafender Hund, zusammengerollt, Kopf rechts auf den Pfoten, Mitte (x, y)."""
    t = [f'<g transform="translate({x},{y}) scale({s})">']
    t.append('<ellipse cx="0" cy="92" rx="330" ry="40" fill="#000" opacity=".4"/>')
    # Schwanz links
    t.append(f'<path d="M -230,40 C -360,40 -360,-70 -270,-70" fill="none" stroke="{UMRISS}" stroke-width="50" stroke-linecap="round"/>')
    t.append('<path d="M -230,40 C -360,40 -360,-70 -270,-70" fill="none" stroke="#B0702C" stroke-width="32" stroke-linecap="round"/>')
    # Koerper
    t.append(f'<ellipse cx="-20" cy="0" rx="280" ry="125" fill="url(#fell)" stroke="{UMRISS}" stroke-width="10"/>')
    t.append('<ellipse cx="-70" cy="-40" rx="110" ry="56" fill="#9A5E22" opacity=".55"/>')
    # Hinterpfote, Vorderpfoten
    t.append(f'<ellipse cx="-150" cy="92" rx="70" ry="30" fill="url(#fell)" stroke="{UMRISS}" stroke-width="8"/>')
    t.append(f'<ellipse cx="250" cy="98" rx="80" ry="28" fill="#EBC592" stroke="{UMRISS}" stroke-width="8"/>')
    # Kopf
    t.append(f'<ellipse cx="200" cy="10" rx="125" ry="100" fill="url(#fell)" stroke="{UMRISS}" stroke-width="10"/>')
    # Schnauze
    t.append(f'<ellipse cx="290" cy="50" rx="78" ry="54" fill="#EBC592" stroke="{UMRISS}" stroke-width="9"/>')
    t.append(f'<ellipse cx="352" cy="30" rx="24" ry="19" fill="{UMRISS}"/>')
    t.append(f'<path d="M 300,78 q 26,14 52,-4" fill="none" stroke="{UMRISS}" stroke-width="6" stroke-linecap="round"/>')
    # Auge zu
    t.append(f'<path d="M 212,-8 q 26,22 52,0" fill="none" stroke="{UMRISS}" stroke-width="9" stroke-linecap="round"/>')
    # Schlappohr
    t.append(f'<path d="M 120,-70 C 70,-60 60,60 110,100 C 160,110 190,20 180,-50 Z" fill="url(#ohr)" stroke="{UMRISS}" stroke-width="9" stroke-linejoin="round"/>')
    # Halsband
    t.append('<path d="M 92,-82 q -22,80 4,170" fill="none" stroke="#E0457B" stroke-width="16" stroke-linecap="round" opacity=".0"/>')
    # Zzz
    for zx, zy, fs, o in ((150, -150, 58, .95), (100, -225, 74, .8), (150, -305, 92, .6)):
        t.append(f'<text x="{zx}" y="{zy}" font-size="{fs}" font-weight="900" fill="#FFF" opacity="{o}" stroke="{UMRISS}" stroke-width="6" paint-order="stroke">z</text>')
    t.append('</g>')
    return "\n".join(t)


def thumb(gross, band, b=1280, h=720, lay=None, txt_x=40, txt_y=60, gr=220, bandgr=54, logo_y=None, boden_y=None):
    lay = lay or dict(mx=1040, my=640, ms=0.98, hx=645, hy=552, hs=0.62, bl=[(820, 200, 0.9, -18), (1235, 330, 0.75, 20)])
    boden_y = boden_y or lay["my"] - 40
    breite_band = len(band) * bandgr * 0.6 + 70
    blitze = "\n".join(blitz(*bz) for bz in lay["bl"])
    return f'''
{hintergrund(b, h)}
<rect x="0" y="{boden_y}" width="{b}" height="{h - boden_y}" fill="url(#bodenG)"/>
<line x1="0" y1="{boden_y}" x2="{b}" y2="{boden_y}" stroke="#2C4A66" stroke-width="5"/>
{maschine(lay["mx"], lay["my"], lay["ms"])}
{hund(lay["hx"], lay["hy"], lay["hs"])}
{blitze}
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
<text x="40" y="{logo_y or h-40}" font-size="{b*0.05:.0f}" font-weight="900" fill="#FFF">Watt<tspan fill="#22D3EE">?</tspan><tspan fill="#FFC400">!</tspan></text>'''


def main():
    ziel = sys.argv[1]
    os.makedirs(ziel, exist_ok=True)
    open(os.path.join(ziel, "v19_a.html"), "w", encoding="utf-8").write(
        seite("Watt?! V19 A", 1280, 720, thumb("Klick?!", "230 V am Gehäuse", gr=205, bandgr=48, txt_y=64), DEFS2, "#0E2232"))
    open(os.path.join(ziel, "v19_b.html"), "w", encoding="utf-8").write(
        seite("Watt?! V19 B", 1280, 720, thumb("230 V", "und der Hund schläft?!", gr=215, bandgr=44, txt_y=64), DEFS2, "#0E2232"))
    open(os.path.join(ziel, "v19_tiktok.html"), "w", encoding="utf-8").write(
        seite("Watt?! V19 TikTok", 1080, 1920,
              thumb("Klick?!", "230 V am Gehäuse", 1080, 1920, lay=dict(mx=700, my=1560, ms=1.9, hx=335, hy=1480, hs=0.8, bl=[(320, 800, 1.5, -18), (1005, 1010, 1.2, 20)]),
                    txt_x=60, txt_y=330, gr=230, bandgr=56, logo_y=1680), DEFS2, "#0E2232"))
    print("v19_a.html, v19_b.html, v19_tiktok.html geschrieben")


if __name__ == "__main__":
    main()
