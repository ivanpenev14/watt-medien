"""Watt?! Weihnachts-Short (Fr 25.12.2026): Raclette, Stromausfall, drei gekochte Kartoffeln bringen eine LED zum Leuchten.
Idee Ivan 2.12.2026. Keine Menschen im Bild (Regel), die Familie ist nur ueber Teller, Ofen und Baum da.
Zeiten: stimme/cues_shorts.json (ShortKartoffel); tonlos: stimme/cues_shorts_est.json (geschaetzt).
Rendern: WATT_CUES=stimme/cues_shorts_est.json $VENV/bin/manim -r 2560,1440 --fps 60 --disable_caching video20_shorts.py ShortKartoffel
Hochformat: alles Wichtige mittig, grosse Schrift (Band wird auf 1080 px Breite verkleinert). Polung + an Kupfer, − an Zink (Ivan 23.11.).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "video18"))
from video18_teile import *  # noqa: F401,F403  (badge, karte, ergebnis, polung, leitung, P, countdown, Farben)

setze_sprechtext(Path(__file__).with_name("video20_sprechtext.txt"))

HOLZ = "#5A3A24"
HOLZ_D = "#3E2817"
TUCH = "#7A1F2B"
TANNE = "#2E7D4F"
TANNE_D = "#1F5A38"
KART = "#D9A441"
KART_D = "#B07E2C"
ZINK = "#B8C2CC"
ZINK_D = "#7F8B96"
LEDROT = "#F2545B"
WARM = "#FFD08A"


# --- Bausteine ---------------------------------------------------------------------------------------
def tisch(y=-1.4):
    platte = Rectangle(width=16, height=0.45, stroke_width=0, fill_color=HOLZ, fill_opacity=1).move_to([0, y - 0.22, 0])
    kante = Rectangle(width=16, height=0.12, stroke_width=0, fill_color=HOLZ_D, fill_opacity=1).move_to([0, y - 0.5, 0])
    tuch = RoundedRectangle(width=9.0, height=0.5, corner_radius=0.05, stroke_width=0, fill_color=TUCH, fill_opacity=1
                            ).move_to([0, y - 0.22, 0])
    g = VGroup(platte, kante, tuch)
    g.y = y
    return g


def raclette_ofen(mitte, s=1.0):
    """Tischofen von vorn: Haube mit Heizstab (gluehend), darunter zwei Pfaennchen. g.glut = Heizstab."""
    m = np.array(mitte, dtype=float)
    haube = RoundedRectangle(width=3.6 * s, height=0.8 * s, corner_radius=0.15 * s, stroke_color=UMRISS, stroke_width=4,
                             fill_color=METALL_D, fill_opacity=1).move_to(m + P(0, 0.9 * s))
    glut = RoundedRectangle(width=3.0 * s, height=0.14 * s, corner_radius=0.07 * s, stroke_width=0, fill_color=GLUT,
                            fill_opacity=1).move_to(m + P(0, 0.42 * s))
    schein = RoundedRectangle(width=3.2 * s, height=0.5 * s, corner_radius=0.2 * s, stroke_width=0, fill_color=ORANGE,
                              fill_opacity=0.25).move_to(m + P(0, 0.3 * s))
    fuesse = VGroup(*[Rectangle(width=0.16 * s, height=0.95 * s, stroke_width=0, fill_color=UMRISS, fill_opacity=1
                                ).move_to(m + P(x * s, 0.05 * s)) for x in (-1.65, 1.65)])
    pfannen = VGroup()
    for x in (-0.75, 0.75):
        pf = VGroup(Polygon(m + P((x - 0.55) * s, -0.3 * s), m + P((x + 0.55) * s, -0.3 * s), m + P((x + 0.45) * s, -0.52 * s),
                            m + P((x - 0.45) * s, -0.52 * s), stroke_color=UMRISS, stroke_width=3, fill_color="#2B3845", fill_opacity=1),
                    Ellipse(width=1.0 * s, height=0.22 * s, stroke_width=0, fill_color=GELB, fill_opacity=0.9).move_to(m + P(x * s, -0.3 * s)),
                    Line(m + P((x + 0.5) * s, -0.4 * s), m + P((x + 1.1) * s, -0.4 * s), stroke_color=UMRISS, stroke_width=5))
        pfannen.add(pf)
    g = VGroup(fuesse, schein, glut, haube, pfannen)
    g.glut, g.schein, g.m = glut, schein, m
    return g


def teller(mitte, s=1.0):
    m = np.array(mitte, dtype=float)
    t = Ellipse(width=1.7 * s, height=0.5 * s, stroke_color=GRAU, stroke_width=3, fill_color=WEISS, fill_opacity=1).move_to(m)
    k = Ellipse(width=0.7 * s, height=0.26 * s, stroke_width=0, fill_color=KART, fill_opacity=1).move_to(m + P(-0.2 * s, 0.05 * s))
    c = Ellipse(width=0.55 * s, height=0.2 * s, stroke_width=0, fill_color=GELB, fill_opacity=1).move_to(m + P(0.3 * s, 0.02 * s))
    return VGroup(t, k, c)


def baum(mitte, s=1.0):
    """Tannenbaum mit Lichterkette. g.lichter = Dots, g.stern."""
    m = np.array(mitte, dtype=float)
    stamm = Rectangle(width=0.35 * s, height=0.6 * s, stroke_width=0, fill_color=HOLZ, fill_opacity=1).move_to(m + P(0, 0.3 * s))
    stufen = VGroup()
    for i, (b, h, y) in enumerate(((2.6, 1.4, 0.6), (2.1, 1.3, 1.5), (1.5, 1.2, 2.4))):
        stufen.add(Polygon(m + P(-b / 2 * s, y * s), m + P(b / 2 * s, y * s), m + P(0, (y + h) * s),
                           stroke_color=TANNE_D, stroke_width=3, fill_color=TANNE, fill_opacity=1))
    stern = Star(5, outer_radius=0.28 * s, inner_radius=0.13 * s, stroke_width=0, fill_color=GELB, fill_opacity=1).move_to(m + P(0, 3.65 * s))
    rng = np.random.default_rng(7)
    lichter = VGroup()
    for i in range(14):
        y = 0.75 + 2.6 * i / 13
        halbb = 1.2 * (1 - (y - 0.6) / 3.2) + 0.1
        x = rng.uniform(-halbb, halbb) * 0.85
        lichter.add(Dot(radius=0.07 * s, color=(ROT_HELL, GELB, CYAN, WEISS)[i % 4]).move_to(m + P(x * s, y * s)))
    g = VGroup(stamm, stufen, lichter, stern)
    g.lichter, g.stern = lichter, stern
    return g


def kartoffel(mitte, s=1.0, winkel=0.0):
    """Gekochte Kartoffel von der Seite. g.augen (Punkte), g.m, g.s."""
    m = np.array(mitte, dtype=float)
    k = Ellipse(width=1.9 * s, height=1.15 * s, stroke_color=KART_D, stroke_width=4, fill_color=KART, fill_opacity=1)
    k.points = k.points + np.array([0.08 * s * np.sin(3 * np.arctan2(p[1], p[0])) * np.array([1, 0.6, 0]) for p in k.points])
    k.rotate(winkel).move_to(m)
    augen = VGroup(*[Dot(radius=0.05 * s, color=KART_D).move_to(m + P(x * s, y * s)) for x, y in ((-0.5, 0.2), (0.3, -0.25), (0.6, 0.3))])
    g = VGroup(k, augen)
    g.m, g.s, g.koerper = m, s, k
    return g


def zinknagel(oben, laenge=1.0, s=1.0):
    """Verzinkter Nagel, Kopf oben bei 'oben', Spitze nach unten. g.oben = Anschlusspunkt."""
    o = np.array(oben, dtype=float)
    schaft = Polygon(o + P(-0.07 * s, 0), o + P(0.07 * s, 0), o + P(0.07 * s, -laenge * 0.75 * s), o + P(0, -laenge * s),
                     o + P(-0.07 * s, -laenge * 0.75 * s), stroke_color=ZINK_D, stroke_width=2, fill_color=ZINK, fill_opacity=1)
    kopf = Rectangle(width=0.3 * s, height=0.08 * s, stroke_width=0, fill_color=ZINK_D, fill_opacity=1).move_to(o + P(0, 0.04 * s))
    g = VGroup(schaft, kopf)
    g.oben = o + P(0, 0.08 * s)
    g.schaft = schaft
    return g


def muenze(oben, r=0.26, s=1.0):
    """Kupfermuenze, steckt hochkant in der Kartoffel. g.oben = Anschlusspunkt."""
    o = np.array(oben, dtype=float)
    c = Circle(radius=r * s, stroke_color="#8A4A1C", stroke_width=3, fill_color=KUPFER, fill_opacity=1).move_to(o + P(0, -r * s))
    ring = Circle(radius=r * 0.7 * s, stroke_color="#8A4A1C", stroke_width=2, fill_opacity=0).move_to(c)
    g = VGroup(c, ring)
    g.oben = o
    return g


def led(mitte, s=1.0, farbe=LEDROT):
    """LED von der Seite: Kuppel, Sockel, zwei Beine (langes Bein = Anode +, links). g.schein, g.anode, g.kathode."""
    m = np.array(mitte, dtype=float)
    kuppel = VGroup(Arc(radius=0.3 * s, start_angle=0, angle=PI, arc_center=m + P(0, 0.15 * s)),
                    Line(m + P(-0.3 * s, 0.15 * s), m + P(-0.3 * s, -0.15 * s)), Line(m + P(0.3 * s, 0.15 * s), m + P(0.3 * s, -0.15 * s)),
                    Line(m + P(-0.3 * s, -0.15 * s), m + P(0.3 * s, -0.15 * s))).set_stroke(farbe, 4)
    fuell = VGroup(Arc(radius=0.3 * s, start_angle=0, angle=PI, arc_center=m + P(0, 0.15 * s), fill_color=farbe, fill_opacity=0.85, stroke_width=0),
                   Rectangle(width=0.6 * s, height=0.3 * s, stroke_width=0, fill_color=farbe, fill_opacity=0.85).move_to(m))
    sockel = Rectangle(width=0.72 * s, height=0.1 * s, stroke_width=0, fill_color=farbe, fill_opacity=0.85).move_to(m + P(0, -0.2 * s))
    anode = m + P(-0.15 * s, -0.95 * s)
    kathode = m + P(0.15 * s, -0.75 * s)
    beine = VGroup(Line(m + P(-0.15 * s, -0.25 * s), anode), Line(m + P(0.15 * s, -0.25 * s), kathode)).set_stroke(ZINK, 4)
    schein = Circle(radius=0.9 * s, stroke_width=0, fill_color=WARM, fill_opacity=0).move_to(m + P(0, 0.1 * s))
    g = VGroup(schein, beine, sockel, fuell, kuppel)
    g.schein, g.anode, g.kathode, g.m, g.s = schein, anode, kathode, m, s
    return g


def draht(a, b, farbe=GRAU, hoch=0.6, sw=4):
    """Drahtbogen ueber zwei Anschlusspunkte (nach oben gewoelbt)."""
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    return CubicBezier(a, a + UP * hoch, b + UP * hoch, b, stroke_color=farbe, stroke_width=sw)


def bogen_punkte(a, b, hoch=0.6, n=12):
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    return [(1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * (a + UP * hoch) + 3 * (1 - t) * t ** 2 * (b + UP * hoch) + t ** 3 * b
            for t in np.linspace(0, 1, n)]


def zelle_gitter(mitte, nx=5, ny=3, w=0.95, h=0.62, offen=False):
    """Kartoffelzellen: Rechtecke mit Zellwaenden. offen=True: Waende geplatzt (Luecken)."""
    m = np.array(mitte, dtype=float)
    g = VGroup()
    for i in range(nx):
        for j in range(ny):
            c = m + P((i - (nx - 1) / 2) * w, (j - (ny - 1) / 2) * h)
            if offen:
                ecken = [c + P(-w / 2, -h / 2), c + P(w / 2, -h / 2), c + P(w / 2, h / 2), c + P(-w / 2, h / 2)]
                for k in range(4):
                    a, b = ecken[k], ecken[(k + 1) % 4]
                    g.add(Line(a, a + 0.3 * (b - a), stroke_color=KART_D, stroke_width=3),
                          Line(a + 0.7 * (b - a), b, stroke_color=KART_D, stroke_width=3))
            else:
                g.add(Rectangle(width=w, height=h, stroke_color=KART_D, stroke_width=3, fill_color=KART, fill_opacity=0.35).move_to(c))
    return g


# --- Short ---------------------------------------------------------------------------------------------
class ShortKartoffel(WattScene):
    def construct(self):
        # Bild 0: Heiligabend, Tisch mit Raclette, Baum, warmes Licht
        warm = FullScreenRectangle(stroke_width=0, fill_color=WARM, fill_opacity=0.10)
        self.add(warm)
        t = tisch(-1.4)
        ofen = raclette_ofen([-2.6, -1.4, 0], 0.9)
        tl = teller([-5.4, -1.3, 0], 0.9)
        tr = teller([0.5, -1.3, 0], 0.9)
        bm = baum([4.6, -1.5, 0], 1.0)
        self.add(t, tl, tr, ofen, bm)
        flimmern(ofen.glut, 0.75, 1.0, 1.3, fill=True, stroke=False)
        flimmern(ofen.schein, 0.15, 0.3, 1.3, fill=True, stroke=False)
        for i, l in enumerate(bm.lichter):
            flimmern(l, 0.45, 1.0, 0.9 + 0.1 * i, i * 0.17, fill=True, stroke=False)
        puls(bm.stern, 0.06, 0.6)
        titel = badge("Heiligabend", GELB, NAVY, 48).move_to([-2.0, 2.6, 0])
        self.play(FadeIn(titel, shift=DOWN * 0.2), run_time=self.rt(0.5, 0, wort="plötzlich"))
        schweben(titel, 0.03, 0.5)
        # Licht aus
        self.bis_wort(0, "aus")
        dunkel = FullScreenRectangle(stroke_width=0, fill_color=NAVY, fill_opacity=0)
        dunkel.set_z_index(5)
        self.add(dunkel)
        for l in bm.lichter:
            l.clear_updaters()
        self.play(dunkel.animate.set_fill(opacity=0.62), warm.animate.set_fill(opacity=0),
                  bm.lichter.animate.set_fill(opacity=0.12), bm.stern.animate.set_fill(opacity=0.25), run_time=0.5)
        ofen.glut.set_z_index(6); ofen.schein.set_z_index(6)
        aus = badge("Stromausfall", ROT_HELL, WEISS, 44).move_to([-2.0, 1.6, 0])
        aus.set_z_index(7)
        self.play(FadeIn(aus, scale=1.2), run_time=self.rt(0.4, 1))
        schweben(aus, 0.03, 0.5)
        # s1: Ofen glueht nach (Glut wird langsam schwaecher)
        self.bis(1)
        for m in (ofen.glut, ofen.schein):
            m.clear_updaters()
        self.play(ofen.glut.animate.set_fill(opacity=0.45), ofen.schein.animate.set_fill(opacity=0.08), run_time=self.rt(1.6, 2))
        flimmern(ofen.glut, 0.3, 0.5, 0.9, fill=True, stroke=False)
        # s2/s3: die Idee, drei Kartoffeln in Reihe auf dem Tisch (Vordergrund, ueber dem Schleier)
        self.bis(2)
        alle_updater_weg(titel, aus)
        self.play(FadeOut(titel), FadeOut(aus), run_time=0.4)
        idee = badge("Idee!", GELB, NAVY, 48).move_to([0, 2.9, 0])
        idee.set_z_index(7)
        self.play(FadeIn(idee, scale=1.3), run_time=self.rt(0.4, 3))
        schweben(idee, 0.03, 0.5)
        ks = VGroup(*[kartoffel([x, -0.6, 0], 0.85, w) for x, w in ((-1.9, 0.1), (0.0, -0.08), (1.9, 0.05))])
        ks.set_z_index(8)
        self.bis(3)
        for m in (ofen.glut, ofen.schein):
            m.clear_updaters()
        self.play(ofen.animate.shift(LEFT * 1.9), FadeOut(tl), FadeOut(tr), run_time=0.5)
        flimmern(ofen.glut, 0.3, 0.5, 0.9, fill=True, stroke=False)
        self.play(LaggedStart(*[FadeIn(k, shift=UP * 0.3) for k in ks], lag_ratio=0.3), run_time=self.rt(0.8, 3, wort="Kupfermünze"))
        nagel, muenz, pol = VGroup(), VGroup(), VGroup()
        for k in ks:
            n = zinknagel(k.m + P(-0.45, 0.4), 0.8, 0.85)
            mu = muenze(k.m + P(0.45, 0.42), 0.23, 0.85)
            nagel.add(n); muenz.add(mu)
            pol.add(polung(mu.oben + P(0.0, 0.36), n.oben + P(0.0, 0.36), WEISS, 28))
        for grp in (nagel, muenz, pol):
            grp.set_z_index(9)
        self.bis_wort(3, "Zinknagel")
        self.play(LaggedStart(*[FadeIn(n, shift=DOWN * 0.3) for n in nagel], lag_ratio=0.2), run_time=self.rt(0.6, 3, wort="Kupfermünze"))
        self.bis_wort(3, "Kupfermünze")
        self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.3) for m in muenz], lag_ratio=0.2), run_time=self.rt(0.6, 3, wort="drei"))
        # Reihe: Muenze (+) der linken Kartoffel -> Nagel (−) der naechsten
        d1 = draht(muenz[0].oben, nagel[1].oben, GRAU, 0.5)
        d2 = draht(muenz[1].oben, nagel[2].oben, GRAU, 0.5)
        l = led([0, 1.7, 0], 0.9)
        l.set_z_index(9)
        d3 = draht(nagel[0].oben, l.kathode, GRAU, 1.1)      # − der Kette zur Kathode
        d4 = draht(muenz[2].oben, l.anode, ROT_HELL, 1.1)    # + der Kette zur Anode
        for d in (d1, d2, d3, d4):
            d.set_z_index(8)
        self.bis_wort(3, "drei")
        self.play(Create(d1), Create(d2), FadeIn(pol), run_time=self.rt(0.7, 3, wort="LED"))
        self.bis_wort(3, "LED")
        alle_updater_weg(idee)
        self.play(FadeOut(idee), FadeIn(l, shift=DOWN * 0.2), Create(d3), Create(d4), run_time=self.rt(0.7, 4))
        lpol = polung(l.anode + P(-0.28, 0.0), l.kathode + P(0.28, 0.0), WEISS, 30)
        lpol.set_z_index(9)
        self.add(lpol)
        # s4: sie leuchtet
        self.bis_wort(4, "leuchtet")
        self.play(l.schein.animate.set_fill(opacity=0.55), dunkel.animate.set_fill(opacity=0.5), run_time=0.5)
        puls(l.schein, 0.07, 1.2)
        for k in ks:
            schweben(k, 0.02, 0.4)
        # s5: Woher kommt der Strom. (rhetorische Frage)
        schleier, fz = self.rhetorische_frage(5)
        # s6: Nicht aus der Kartoffel -> Schnitt auf eine Kartoffel gross
        self.bis(6)
        fz.clear_updaters()
        alle_updater_weg(ks, l)
        alt = VGroup(t, ofen, bm, ks, nagel, muenz, pol, d1, d2, d3, d4, l, lpol)
        alle_updater_weg(alt)
        self.play(FadeOut(alt), FadeOut(fz), FadeOut(schleier), FadeOut(dunkel), FadeOut(warm), run_time=0.6)
        self.aufraeumen()
        K = kartoffel([0, -0.6, 0], 2.2, 0.05)
        N = zinknagel(K.m + P(-1.5, 1.0), 1.9, 1.6)
        M = muenze(K.m + P(1.5, 1.05), 0.27, 1.9)
        L = led([0, 2.35, 0], 0.9)
        dl = draht(N.oben, L.kathode, GRAU, 1.1)
        dr = draht(M.oben, L.anode, ROT_HELL, 1.1)
        pol2 = polung(M.oben + P(0.0, 0.5), N.oben + P(0.0, 0.5), WEISS, 34)
        nicht = badge("nicht aus der Kartoffel", GRAU, WEISS, 36).move_to([0, -2.9, 0])
        self.play(FadeIn(K, scale=0.9), FadeIn(N), FadeIn(M), FadeIn(L), Create(dl), Create(dr), FadeIn(pol2), run_time=self.rt(0.7, 6, wort="Kartoffel"))
        self.play(FadeIn(nicht, shift=UP * 0.2), run_time=self.rt(0.4, 7))
        L.schein.set_fill(opacity=0.45)
        puls(L.schein, 0.06, 1.2)
        schweben(K, 0.02, 0.4)
        # s7/s8: Energie im Zink: Elektronen vom Nagel ueber die LED zur Muenze
        self.bis(7)
        alle_updater_weg(nicht)
        zink = badge("Zink", ZINK, NAVY, 40).move_to(N.oben + P(-1.3, -1.9))
        kupf = badge("Kupfer", KUPFER, NAVY, 40).move_to(M.oben + P(1.4, -1.9))
        self.play(FadeOut(nicht), FadeIn(zink, scale=1.2), run_time=self.rt(0.4, 7, wort="Zink"))
        schweben(zink, 0.03, 0.5)
        self.bis(8)
        pfad = bogen_punkte(N.oben, L.kathode, 1.1) + [L.m + P(0.15, -0.25), L.m + P(-0.15, -0.25)] + bogen_punkte(L.anode, M.oben, 1.1)[::-1]
        el = Fluss(pfad, n=9, tempo=1.3, farbe=CYAN, radius=0.075, rand=0.15)
        el.set_z_index(9)
        el.an = 0.0
        self.add(el)
        self.play(UpdateFromAlphaFunc(ValueTracker(0), lambda m, a: setattr(el, "an", a)), run_time=0.6)
        em = T("e⁻", 30, CYAN, HEAVY).move_to([-2.3, 2.2, 0])
        self.play(FadeIn(em), run_time=0.3)
        schweben(em, 0.03, 0.5)
        # Zink loest sich auf: kleine Teilchen loesen sich vom Nagel in die Kartoffel
        teil = Fluss([N.oben + P(0.0, -1.3), N.oben + P(0.6, -1.8), N.oben + P(1.3, -2.0)], n=5, tempo=0.5, farbe=ZINK, radius=0.06, rand=0.2)
        teil.set_z_index(9)
        self.add(teil)
        self.bis_wort(8, "Kupfer")
        self.play(FadeIn(kupf, scale=1.2), run_time=self.rt(0.4, 9))
        schweben(kupf, 0.03, 0.5)
        # s9: Zwei verschiedene Metalle
        self.bis(9)
        zwei = karte(T("zwei verschiedene Metalle", 40, GELB, HEAVY), GELB).move_to([0, -2.9, 0])
        self.play(FadeIn(zwei, shift=UP * 0.2), run_time=self.rt(0.5, 10))
        puls(zwei, 0.02, 0.8)
        # s10: Salzbruecke: Ionen wandern in der Kartoffel
        self.bis(10)
        alle_updater_weg(zwei)
        ionen = Fluss([N.oben + P(0.2, -1.6), K.m + P(-0.6, -0.2), K.m + P(0.4, -0.35), M.oben + P(-0.2, -1.1)], n=7, tempo=0.9, farbe=WEISS, radius=0.06, rand=0.2)
        ionen.set_z_index(9)
        salz = badge("Kartoffel = Salzbrücke", WEISS, NAVY, 38).move_to([0, -2.9, 0])
        self.play(FadeOut(zwei, shift=DOWN * 0.15), FadeIn(salz, shift=UP * 0.15), run_time=0.5)
        self.add(ionen)
        schweben(salz, 0.03, 0.5)
        # s11: 0,9 V je Kartoffel, drei in Reihe fast 3 V
        self.bis(11)
        v1 = badge("≈ 0,9 V", GELB, NAVY, 44).move_to([0, -0.55, 0])
        v1.set_z_index(10)
        self.play(FadeIn(v1, scale=1.3), run_time=self.rt(0.4, 11, wort="drei"))
        puls(v1, 0.04, 0.9)
        self.bis_wort(11, "drei")
        alle_updater_weg(salz, zink, kupf, em)
        rechnung = MT('3 · 0,9 V ≈ <span foreground="#FFC400">2,7 V</span>', 44, WEISS, BOLD).move_to([0, -2.9, 0])
        self.play(FadeOut(salz, shift=DOWN * 0.15), FadeIn(rechnung, shift=UP * 0.15), FadeOut(zink), FadeOut(kupf), FadeOut(em), run_time=0.5)
        schweben(rechnung, 0.03, 0.5)
        self.bis_wort(11, "genug")
        ledv = badge("LED braucht ≈ 2 V", LEDROT, WEISS, 34).move_to([3.9, 2.4, 0])
        self.play(FadeIn(ledv, shift=LEFT * 0.2), run_time=self.rt(0.4, 12))
        schweben(ledv, 0.03, 0.5)
        # s12: Und warum gekocht.
        self.bis(12)
        alle_updater_weg(v1, rechnung, ledv, K, L, el, teil, ionen)
        rest = VGroup(K, N, M, L, dl, dr, pol2, v1, rechnung, ledv, el, teil, ionen)
        self.play(FadeOut(rest), run_time=0.5)
        self.aufraeumen()
        frage = T("Warum gekocht?", 56, GELB, HEAVY).move_to([0, 2.8, 0])
        self.play(FadeIn(frage, shift=DOWN * 0.2), run_time=self.rt(0.5, 13))
        wackeln(frage, 0.02, 0.6)
        # s13: Zellwaende platzen, Innenwiderstand sinkt
        self.bis(13)
        roh = VGroup(zelle_gitter([-3.5, 0.2, 0]), badge("roh", KART_D, WEISS, 36).move_to([-3.5, -1.7, 0]))
        gek = VGroup(zelle_gitter([3.5, 0.2, 0], offen=True), badge("gekocht", GELB, NAVY, 36).move_to([3.5, -1.7, 0]))
        self.play(FadeIn(roh), run_time=self.rt(0.5, 13, wort="platzen"))
        self.bis_wort(13, "platzen")
        self.play(FadeIn(gek), run_time=self.rt(0.5, 13, wort="Innenwiderstand"))
        i_roh = VGroup(*[Dot(radius=0.08, color=CYAN).move_to(P(-3.5 + dx, 0.2 + dy)) for dx, dy in ((-1.9, 0.0), (-0.95, 0.62), (0.0, -0.62), (0.95, 0.0), (1.9, 0.62))])
        for i, d in enumerate(i_roh):
            schweben(d, 0.12, 0.9, 0.2 * i, richtung=RIGHT)
        i_gek = Fluss([P(1.1, 0.2), P(5.9, 0.2)], n=10, tempo=2.4, farbe=CYAN, radius=0.08, rand=0.2)
        i_gek2 = Fluss([P(1.1, -0.42), P(5.9, -0.42)], n=8, tempo=2.0, farbe=CYAN, radius=0.07, rand=0.2)
        self.add(i_roh, i_gek, i_gek2)
        self.bis_wort(13, "Innenwiderstand")
        ri = MT('R<sub>i</sub> sinkt auf ≈ <span foreground="#FFC400">ein Zehntel</span>', 42, WEISS, BOLD).move_to([0, -2.9, 0])
        self.play(FadeIn(ri, shift=UP * 0.2), run_time=self.rt(0.5, 13, wort="genug"))
        schweben(ri, 0.03, 0.5)
        self.bis_wort(13, "genug")
        mehr = badge("mehr Strom", CYAN, NAVY, 38).move_to([3.5, 1.75, 0])
        self.play(FadeIn(mehr, scale=1.2), run_time=self.rt(0.4, 14))
        puls(mehr, 0.04, 0.9)
        # s14: Frohe Weihnachten: zurueck auf den Tisch, LED leuchtet, Baum im LED-Licht
        self.bis(14)
        alle_updater_weg(frage, roh, gek, ri, mehr, i_roh, i_gek, i_gek2)
        self.play(FadeOut(VGroup(frage, roh, gek, ri, mehr, i_roh, i_gek, i_gek2)), run_time=0.4)
        self.aufraeumen()
        dunkel2 = FullScreenRectangle(stroke_width=0, fill_color=NAVY, fill_opacity=0.45)
        t2 = tisch(-1.4)
        bm2 = baum([4.6, -1.5, 0], 1.0)
        bm2.lichter.set_fill(opacity=0.12)
        bm2.stern.set_fill(opacity=0.3)
        ofen2 = raclette_ofen([-4.2, -1.4, 0], 0.8)
        ofen2.glut.set_fill(opacity=0.4); ofen2.schein.set_fill(opacity=0.06)
        ks2 = VGroup(*[kartoffel([x, -0.55, 0], 0.85, w) for x, w in ((-1.9, 0.1), (0.0, -0.08), (1.9, 0.05))])
        n2 = VGroup(*[zinknagel(k.m + P(-0.45, 0.4), 0.8, 0.85) for k in ks2])
        m2 = VGroup(*[muenze(k.m + P(0.45, 0.42), 0.23, 0.85) for k in ks2])
        p2 = VGroup(*[polung(mu.oben + P(0, 0.36), n.oben + P(0, 0.36), WEISS, 26) for mu, n in zip(m2, n2)])
        l2 = led([0, 1.6, 0], 0.8)
        dd = VGroup(draht(m2[0].oben, n2[1].oben, GRAU, 0.5), draht(m2[1].oben, n2[2].oben, GRAU, 0.5),
                    draht(n2[0].oben, l2.kathode, GRAU, 1.1), draht(m2[2].oben, l2.anode, ROT_HELL, 1.1))
        l2.schein.set_fill(opacity=0.55)
        szene = VGroup(t2, ofen2, bm2, ks2, n2, m2, p2, dd, l2)
        for m in (ks2, n2, m2, p2, dd, l2):
            m.set_z_index(8)
        self.add(dunkel2)
        self.play(FadeIn(szene), run_time=0.6)
        puls(l2.schein, 0.07, 1.2)
        flimmern(ofen2.glut, 0.25, 0.45, 0.9, fill=True, stroke=False)
        for k in ks2:
            schweben(k, 0.02, 0.4)
        frohe = karte(T("Frohe Weihnachten!", 46, GELB, HEAVY), GELB).move_to([-2.9, 3.0, 0])
        frohe.set_z_index(10)
        self.play(FadeIn(frohe, scale=1.1), run_time=self.rt(0.6, 14, wort="probier"))
        schweben(frohe, 0.03, 0.5)
        # s15: Watt?!
        self.bis(15)
        watt = T("Watt?!", 56, WEISS, HEAVY).move_to([4.8, 3.0, 0])
        watt.set_z_index(10)
        self.play(FadeIn(watt, shift=UP * 0.2), run_time=self.rt(0.5, 15, wort="Watt"))
        puls(watt, 0.03, 0.8)
        self.ende()
