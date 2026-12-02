"""Watt?! V18: Induktionskochfeld von schraeg vorn, links ein Topf mit kochendem Wasser (Dampf), rechts eine schlafende
Katze auf der eingeschalteten Zone (Anzeige 9). Illustrationsstil der Thumbnails (V13-Bausteine), kein Mensch.
Baut v18_a.html, v18_b.html (1280x720) und v18_tiktok.html (1080x1920).
Aufruf: python3 v18_bau.py ZIELORDNER   (danach render.sh ZIELORDNER)
"""
import sys, os, math
sys.path.insert(0, "/mnt/project-files/youtube-kanal/video13/thumbs")
from v13_bau import seite, hintergrund, UMRISS  # noqa: E402

DEFS2 = '''
<linearGradient id="glas" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#2A3A4C"/><stop offset=".5" stop-color="#16222E"/><stop offset="1" stop-color="#0B141D"/></linearGradient>
<linearGradient id="rahmen" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#C9D3DD"/><stop offset=".5" stop-color="#8C9AA8"/><stop offset="1" stop-color="#5C6B7A"/></linearGradient>
<linearGradient id="topfG" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#F3F6F9"/><stop offset=".35" stop-color="#C5CFD9"/><stop offset=".7" stop-color="#8E9CAB"/><stop offset="1" stop-color="#5B6977"/></linearGradient>
<linearGradient id="wasserG" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#7FE0F2"/><stop offset="1" stop-color="#2FA7C4"/></linearGradient>
<radialGradient id="dampf" cx=".5" cy=".5" r=".5">
  <stop offset="0" stop-color="#FFFFFF" stop-opacity=".85"/><stop offset=".6" stop-color="#FFFFFF" stop-opacity=".35"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient>
<radialGradient id="glut" cx=".5" cy=".5" r=".5">
  <stop offset="0" stop-color="#FF8A3D" stop-opacity=".8"/><stop offset="1" stop-color="#FF8A3D" stop-opacity="0"/></radialGradient>
<radialGradient id="kaltG" cx=".5" cy=".5" r=".5">
  <stop offset="0" stop-color="#22D3EE" stop-opacity=".45"/><stop offset="1" stop-color="#22D3EE" stop-opacity="0"/></radialGradient>
<linearGradient id="fell" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#F3B65E"/><stop offset="1" stop-color="#C98430"/></linearGradient>
<radialGradient id="anzG" cx=".5" cy=".5" r=".5">
  <stop offset="0" stop-color="#FF4A52" stop-opacity=".9"/><stop offset="1" stop-color="#FF4A52" stop-opacity="0"/></radialGradient>'''


def herd(x, y, s=1.0):
    """Kochfeld in leichter Aufsicht, Mitte vorne (x, y), Breite ca. 1100*s. Zonen links/rechts."""
    t = []
    t.append(f'<g transform="translate({x},{y}) scale({s})">')
    t.append(f'<polygon points="-620,30 620,30 540,-330 -540,-330" fill="#000" opacity=".45" transform="translate(14,22)"/>')
    t.append(f'<polygon points="-600,20 600,20 520,-320 -520,-320" fill="url(#rahmen)" stroke="{UMRISS}" stroke-width="12" stroke-linejoin="round"/>')
    t.append(f'<polygon points="-570,0 570,0 494,-300 -494,-300" fill="url(#glas)" stroke="{UMRISS}" stroke-width="8" stroke-linejoin="round"/>')
    # Zonen (perspektivische Ellipsen)
    for zx, lit in ((-270, False), (270, True)):
        if lit:
            t.append(f'<ellipse cx="{zx}" cy="-150" rx="300" ry="190" fill="url(#kaltG)"/>')
        t.append(f'<ellipse cx="{zx}" cy="-150" rx="200" ry="110" fill="none" stroke="#7E90A3" stroke-width="5" opacity=".9"/>')
        t.append(f'<ellipse cx="{zx}" cy="-150" rx="16" ry="9" fill="none" stroke="#7E90A3" stroke-width="4"/>')
    # Bedienstreifen vorne
    t.append(f'<rect x="-230" y="-70" width="460" height="52" rx="14" fill="#0A1420" stroke="{UMRISS}" stroke-width="4"/>')
    for ax, txt in ((-120, "9"), (120, "9")):
        t.append(f'<circle cx="{ax}" cy="-44" r="46" fill="url(#anzG)"/>')
        t.append(f'<text x="{ax}" y="-28" text-anchor="middle" font-size="46" font-weight="900" fill="#FF5A62">{txt}</text>')
    for kx in (-30, 0, 30):
        t.append(f'<circle cx="{kx}" cy="-44" r="9" fill="#3A4A5C"/>')
    t.append('</g>')
    return "\n".join(t)


def topf(x, y, s=1.0):
    """Topf von schraeg vorn, Mitte Boden (x, y)."""
    t = [f'<g transform="translate({x},{y}) scale({s})">']
    t.append(f'<ellipse cx="0" cy="0" rx="240" ry="60" fill="url(#glut)"/>')
    t.append(f'<rect x="-180" y="-300" width="360" height="300" rx="26" fill="url(#topfG)" stroke="{UMRISS}" stroke-width="10"/>')
    t.append(f'<ellipse cx="0" cy="0" rx="180" ry="48" fill="#8E9CAB" stroke="{UMRISS}" stroke-width="8"/>')
    t.append(f'<rect x="-180" y="-300" width="360" height="280" rx="26" fill="url(#topfG)" stroke="none"/>')
    t.append(f'<rect x="-172" y="-294" width="344" height="270" fill="none" stroke="{UMRISS}" stroke-width="0"/>')
    # Griffe
    for gx in (-250, 250):
        t.append(f'<rect x="{gx - 60}" y="-260" width="120" height="40" rx="18" fill="#1B2733" stroke="{UMRISS}" stroke-width="8"/>')
    # Rand + Wasser
    t.append(f'<ellipse cx="0" cy="-300" rx="186" ry="62" fill="#6F7E8D" stroke="{UMRISS}" stroke-width="10"/>')
    t.append(f'<ellipse cx="0" cy="-300" rx="160" ry="48" fill="url(#wasserG)"/>')
    for bx, by, r in ((-70, -306, 14), (-20, -290, 10), (40, -312, 16), (90, -296, 11), (10, -318, 8), (-110, -296, 9), (120, -312, 7)):
        t.append(f'<circle cx="{bx}" cy="{by}" r="{r}" fill="#FFF" opacity=".85"/>')
    # Dampf
    for dx, dy, r, o in ((-60, -420, 70, .9), (30, -480, 90, .85), (-10, -570, 100, .7), (90, -640, 95, .55), (-80, -690, 85, .45), (40, -780, 90, .3)):
        t.append(f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="url(#dampf)" opacity="{o}"/>')
    t.append('</g>')
    return "\n".join(t)


def katze(x, y, s=1.0):
    """Schlafende Katze, zusammengerollt, Kopf links, Mitte (x, y)."""
    t = [f'<g transform="translate({x},{y}) scale({s})">']
    t.append(f'<ellipse cx="0" cy="70" rx="300" ry="50" fill="#000" opacity=".35"/>')
    # Schwanz
    t.append(f'<path d="M 190,20 C 330,-10 340,-150 200,-140 C 120,-135 90,-80 120,-60" fill="none" stroke="{UMRISS}" stroke-width="46" stroke-linecap="round"/>')
    t.append(f'<path d="M 190,20 C 330,-10 340,-150 200,-140 C 120,-135 90,-80 120,-60" fill="none" stroke="#C98430" stroke-width="30" stroke-linecap="round"/>')
    # Koerper
    t.append(f'<ellipse cx="0" cy="0" rx="290" ry="130" fill="url(#fell)" stroke="{UMRISS}" stroke-width="10"/>')
    for sx in (-60, 20, 100):
        t.append(f'<path d="M {sx},-120 q 25,40 0,90" fill="none" stroke="#B57426" stroke-width="12" stroke-linecap="round"/>')
    # Pfoten
    t.append(f'<ellipse cx="-90" cy="95" rx="55" ry="28" fill="url(#fell)" stroke="{UMRISS}" stroke-width="8"/>')
    t.append(f'<ellipse cx="-10" cy="105" rx="55" ry="28" fill="url(#fell)" stroke="{UMRISS}" stroke-width="8"/>')
    # Ohren
    t.append(f'<polygon points="-300,-60 -320,-170 -230,-110" fill="url(#fell)" stroke="{UMRISS}" stroke-width="9" stroke-linejoin="round"/>')
    t.append(f'<polygon points="-150,-60 -130,-170 -220,-110" fill="url(#fell)" stroke="{UMRISS}" stroke-width="9" stroke-linejoin="round"/>')
    t.append(f'<polygon points="-290,-80 -303,-145 -245,-105" fill="#F2B8B8"/>')
    t.append(f'<polygon points="-160,-80 -147,-145 -205,-105" fill="#F2B8B8"/>')
    # Kopf
    t.append(f'<circle cx="-225" cy="-30" r="110" fill="url(#fell)" stroke="{UMRISS}" stroke-width="10"/>')
    # Augen zu, Nase, Mund, Schnurrhaare
    t.append(f'<path d="M -285,-35 q 25,22 50,0" fill="none" stroke="{UMRISS}" stroke-width="8" stroke-linecap="round"/>')
    t.append(f'<path d="M -215,-35 q 25,22 50,0" fill="none" stroke="{UMRISS}" stroke-width="8" stroke-linecap="round"/>')
    t.append(f'<polygon points="-237,5 -213,5 -225,22" fill="#D9707A"/>')
    t.append(f'<path d="M -225,22 q -12,22 -30,8 M -225,22 q 12,22 30,8" fill="none" stroke="{UMRISS}" stroke-width="5" stroke-linecap="round"/>')
    for d in (-1, 1):
        for yy, dy in ((0, 10), (18, -4), (34, -18)):
            x0 = -225 + d * 60
            t.append(f'<line x1="{x0}" y1="{yy}" x2="{x0 + d * 110}" y2="{yy + dy}" stroke="#FFF" stroke-width="4" opacity=".85"/>')
    # Zzz
    for zx, zy, fs, o in ((-110, -200, 54, .95), (-60, -270, 70, .8), (10, -360, 90, .6)):
        t.append(f'<text x="{zx}" y="{zy}" font-size="{fs}" font-weight="900" fill="#FFF" opacity="{o}" stroke="{UMRISS}" stroke-width="6" paint-order="stroke">z</text>')
    t.append('</g>')
    return "\n".join(t)


def thumb(gross, band, b=1280, h=720, lay=None, txt_x=40, txt_y=60, gr=220, bandgr=54, logo_y=None):
    lay = lay or dict(hx=760, hy=690, hs=0.95, tx=520, ty=560, ts=0.62, kx=1010, ky=510, ks=0.56)
    breite_band = len(band) * bandgr * 0.6 + 70
    return f'''
{hintergrund(b, h)}
{herd(lay["hx"], lay["hy"], lay["hs"])}
{topf(lay["tx"], lay["ty"], lay["ts"])}
{katze(lay["kx"], lay["ky"], lay["ks"])}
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
    open(os.path.join(ziel, "v18_a.html"), "w", encoding="utf-8").write(
        seite("Watt?! V18 A", 1280, 720, thumb("Kalt?!", "Katze auf dem Herd", gr=230, bandgr=46, txt_y=70), DEFS2, "#0E2232"))
    open(os.path.join(ziel, "v18_b.html"), "w", encoding="utf-8").write(
        seite("Watt?! V18 B", 1280, 720, thumb("Eiskalt", "und das Wasser kocht?!", gr=220, bandgr=44, txt_y=70), DEFS2, "#0E2232"))
    open(os.path.join(ziel, "v18_tiktok.html"), "w", encoding="utf-8").write(
        seite("Watt?! V18 TikTok", 1080, 1920,
              thumb("Kalt?!", "Katze auf dem Herd", 1080, 1920, lay=dict(hx=560, hy=1500, hs=0.85, tx=330, ty=1370, ts=0.6, kx=790, ky=1330, ks=0.55),
                    txt_x=60, txt_y=330, gr=230, bandgr=56, logo_y=1680), DEFS2, "#0E2232"))
    print("v18_a.html, v18_b.html, v18_tiktok.html geschrieben")


if __name__ == "__main__":
    main()
