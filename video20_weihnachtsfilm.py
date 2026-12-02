"""Watt?! Weihnachts-Short 25.12.2026 als eigenstaendiger Film (Ivan 2.12. 15:42: kein Ankuendigungs-Short-Rahmen,
Familie beim Raclette sichtbar, Headline menschlich und verspielt). Hochformat 1080x1920, Bildbreite 8 Einheiten,
Hoehe 14,22 (x ±4, y ±7,1). Wichtiges zwischen y −4,5 und 5,5 und x ±3,3 (TikTok-Bedienleiste rechts/unten).
Untertitel kommen nachtraeglich als ASS (werkzeuge-Stil), nicht in der Szene.
Rendern: WATT_CUES=stimme/cues_shorts_est.json $VENV/bin/manim -r 1080,1920 --fps 60 --disable_caching video20_weihnachtsfilm.py WeihnachtsFilm
Polung: + an Kupfer, − an Zink (Ivan 23.11.). Figuren: flaechig, mit Umriss, keine Strichmaennchen.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "video18"))
from video18_teile import *  # noqa: F401,F403
from video20_shorts import (HOLZ, HOLZ_D, TUCH, TANNE, TANNE_D, KART, KART_D, ZINK, ZINK_D, LEDROT, WARM,
                            raclette_ofen, baum, kartoffel, zinknagel, led, draht, bogen_punkte, zelle_gitter)

config.pixel_width, config.pixel_height = 1080, 1920
config.frame_width, config.frame_height = 8.0, 8.0 * 1920 / 1080

setze_sprechtext(Path(__file__).with_name("video20_sprechtext.txt"))

HAUT1, HAUT2, HAUT3 = "#F1C9A5", "#D9A273", "#F5D6B8"
BRAUN, BLOND, SCHWARZ, GRAUH = "#5B3A1E", "#E8C25A", "#1E1A1C", "#C9CCD2"
PULLI_ROT, PULLI_GRUEN, PULLI_GELB, PULLI_LILA = "#C23B3B", "#2E8B57", "#F0B429", "#7A4FA3"
WAND = "#13263A"
BODEN = "#0E1C2B"
TISCH_Y = -1.3


def kupferdraht(oben, laenge=1.0, s=1.0):
    """Stueck blanker Kupferdraht, oben mit kleinem Haken, steckt in der Kartoffel. g.oben = Anschlusspunkt."""
    o = np.array(oben, dtype=float)
    d = VGroup(Line(o, o + P(0, -laenge * s)),
               Arc(radius=0.12 * s, start_angle=PI, angle=-PI, arc_center=o + P(0.12 * s, 0))).set_stroke(KUPFER, 7 * s)
    g = VGroup(d)
    g.oben = o + P(0.24 * s, 0)
    return g


def person(fuss, s=1.0, pulli=PULLI_ROT, haut=HAUT1, haar=BRAUN, frisur="kurz", brille=False, muster=None):
    """Sitzende Figur von vorn (Unterkoerper hinter dem Tisch). fuss = Punkt am Tischrand unter der Figur.
    g.kopf, g.augen, g.mund, g.arm_l, g.arm_r, g.hand_l, g.hand_r, g.schulter_l/r, g.mitte."""
    f = np.array(fuss, dtype=float)
    koerper = RoundedRectangle(width=1.2 * s, height=1.5 * s, corner_radius=0.32 * s, stroke_color=UMRISS, stroke_width=3,
                               fill_color=pulli, fill_opacity=1).move_to(f + P(0, 0.55 * s))
    kragen = Arc(radius=0.22 * s, start_angle=PI, angle=PI, arc_center=f + P(0, 1.3 * s), stroke_width=0,
                 fill_color=haut, fill_opacity=1)
    km = f + P(0, 1.62 * s)
    kopf = Circle(radius=0.36 * s, stroke_color=UMRISS, stroke_width=3, fill_color=haut, fill_opacity=1).move_to(km)
    ohren = VGroup(*[Circle(radius=0.08 * s, stroke_color=UMRISS, stroke_width=2, fill_color=haut, fill_opacity=1
                            ).move_to(km + P(x * 0.36 * s, -0.02 * s)) for x in (-1, 1)])
    if frisur == "kurz":
        haare = VGroup(Arc(radius=0.37 * s, start_angle=0.15, angle=PI - 0.3, arc_center=km, stroke_width=0,
                           fill_color=haar, fill_opacity=1))
    elif frisur == "lang":
        haare = VGroup(Arc(radius=0.38 * s, start_angle=0.05, angle=PI - 0.1, arc_center=km, stroke_width=0, fill_color=haar, fill_opacity=1),
                       *[RoundedRectangle(width=0.2 * s, height=0.75 * s, corner_radius=0.08 * s, stroke_width=0, fill_color=haar,
                                          fill_opacity=1).move_to(km + P(x * 0.37 * s, -0.25 * s)) for x in (-1, 1)])
    elif frisur == "dutt":
        haare = VGroup(Arc(radius=0.37 * s, start_angle=0.1, angle=PI - 0.2, arc_center=km, stroke_width=0, fill_color=haar, fill_opacity=1),
                       Circle(radius=0.14 * s, stroke_width=0, fill_color=haar, fill_opacity=1).move_to(km + P(0, 0.42 * s)))
    else:  # "wirbel" (Kind)
        haare = VGroup(Arc(radius=0.37 * s, start_angle=0.2, angle=PI - 0.4, arc_center=km, stroke_width=0, fill_color=haar, fill_opacity=1),
                       Triangle(stroke_width=0, fill_color=haar, fill_opacity=1).scale(0.09 * s).move_to(km + P(0.12 * s, 0.42 * s)))
    augen = VGroup(*[Dot(radius=0.035 * s, color=UMRISS).move_to(km + P(x * 0.13 * s, 0.03 * s)) for x in (-1, 1)])
    mund = Arc(radius=0.1 * s, start_angle=-PI + 0.6, angle=PI - 1.2, arc_center=km + P(0, -0.1 * s), stroke_color=UMRISS, stroke_width=3)
    wangen = VGroup(*[Dot(radius=0.05 * s, color="#F0A3A3", fill_opacity=0.6).move_to(km + P(x * 0.22 * s, -0.08 * s)) for x in (-1, 1)])
    extras = VGroup()
    if brille:
        extras.add(*[Circle(radius=0.1 * s, stroke_color=UMRISS, stroke_width=2, fill_opacity=0).move_to(km + P(x * 0.13 * s, 0.03 * s)) for x in (-1, 1)],
                   Line(km + P(-0.03 * s, 0.03 * s), km + P(0.03 * s, 0.03 * s), stroke_color=UMRISS, stroke_width=2))
    if muster == "stern":
        extras.add(Star(5, outer_radius=0.17 * s, inner_radius=0.08 * s, stroke_width=0, fill_color=WEISS, fill_opacity=0.9).move_to(f + P(0, 0.75 * s)))
    if muster == "zacken":
        extras.add(*[Polygon(f + P((x - 0.12) * s, 0.55 * s), f + P(x * s, 0.75 * s), f + P((x + 0.12) * s, 0.55 * s), stroke_width=0,
                             fill_color=WEISS, fill_opacity=0.8) for x in (-0.36, -0.12, 0.12, 0.36)])
    # Arme: Oberarm von der Schulter schraeg nach unten vorn auf den Tisch, Hand als Kreis
    sl, sr = f + P(-0.5 * s, 1.0 * s), f + P(0.5 * s, 1.0 * s)
    hl, hr = f + P(-0.75 * s, 0.05 * s), f + P(0.75 * s, 0.05 * s)
    arm_l = Line(sl, hl, stroke_color=pulli, stroke_width=16 * s)
    arm_r = Line(sr, hr, stroke_color=pulli, stroke_width=16 * s)
    for a in (arm_l, arm_r):
        a.set_cap_style(CapStyleType.ROUND)
    hand_l = Circle(radius=0.11 * s, stroke_color=UMRISS, stroke_width=2, fill_color=haut, fill_opacity=1).move_to(hl)
    hand_r = Circle(radius=0.11 * s, stroke_color=UMRISS, stroke_width=2, fill_color=haut, fill_opacity=1).move_to(hr)
    g = VGroup(koerper, extras, kragen, arm_l, arm_r, hand_l, hand_r, ohren, kopf, haare, wangen, augen, mund)
    g.kopf, g.augen, g.mund, g.wangen = kopf, augen, mund, wangen
    g.arm_l, g.arm_r, g.hand_l, g.hand_r = arm_l, arm_r, hand_l, hand_r
    g.schulter_l, g.schulter_r, g.mitte, g.s, g.km, g.haut = sl, sr, f, s, km, haut
    return g


def arm_heben(p, seite="r", winkel=1.9):
    """Dreht einen Arm um die Schulter nach oben (Hand folgt). Gibt Animationen zurueck."""
    arm = p.arm_r if seite == "r" else p.arm_l
    hand = p.hand_r if seite == "r" else p.hand_l
    sch = p.schulter_r if seite == "r" else p.schulter_l
    neu = arm.copy().rotate(winkel if seite == "r" else -winkel, about_point=sch)
    return [Transform(arm, neu), hand.animate.move_to(neu.get_end())]


def mund_o(p):
    return Circle(radius=0.06 * p.s, stroke_color=UMRISS, stroke_width=3, fill_color="#5A2A2A", fill_opacity=1).move_to(p.km + P(0, -0.12 * p.s))


def mund_lachen(p):
    return Arc(radius=0.13 * p.s, start_angle=-PI + 0.45, angle=PI - 0.9, arc_center=p.km + P(0, -0.06 * p.s), stroke_color=UMRISS,
               stroke_width=3, fill_color="#5A2A2A", fill_opacity=1)


def blase(spitze, text, s=1.0, farbe=WEISS, textfarbe=NAVY, size=44):
    """Sprechblase mit kleinem Dreieck zur Figur (Spitze unten links)."""
    sp = np.array(spitze, dtype=float)
    t = T(text, size, textfarbe, HEAVY) if "<" not in text else MT(text, size, textfarbe, HEAVY)
    box = RoundedRectangle(width=t.width + 0.5 * s, height=t.height + 0.4 * s, corner_radius=0.25 * s, stroke_color=UMRISS,
                           stroke_width=3, fill_color=farbe, fill_opacity=1)
    box.move_to(sp + P(0.45 * s + box.width / 2 - 0.3 * s, 0.55 * s + box.height / 2))
    t.move_to(box)
    zipfel = Polygon(sp, sp + P(0.25 * s, 0.6 * s), sp + P(0.65 * s, 0.6 * s), stroke_width=0, fill_color=farbe, fill_opacity=1)
    return VGroup(zipfel, box, t)


def lampe(mitte, s=1.0):
    """Haengelampe: Schnur, Schirm, Gluehen. g.licht (Kegel), g.birne."""
    m = np.array(mitte, dtype=float)
    schnur = Line(m + P(0, 2.0 * s), m + P(0, 0.4 * s), stroke_color=GRAU, stroke_width=3)
    schirm = Polygon(m + P(-0.35 * s, 0.4 * s), m + P(0.35 * s, 0.4 * s), m + P(0.9 * s, -0.2 * s), m + P(-0.9 * s, -0.2 * s),
                     stroke_color=UMRISS, stroke_width=3, fill_color="#C8553D", fill_opacity=1)
    birne = Circle(radius=0.16 * s, stroke_width=0, fill_color=WARM, fill_opacity=1).move_to(m + P(0, -0.15 * s))
    licht = Polygon(m + P(-0.9 * s, -0.2 * s), m + P(0.9 * s, -0.2 * s), m + P(3.6 * s, -5.0 * s), m + P(-3.6 * s, -5.0 * s),
                    stroke_width=0, fill_color=WARM, fill_opacity=0.10)
    g = VGroup(licht, schnur, schirm, birne)
    g.licht, g.birne = licht, birne
    return g


def fenster(mitte, s=1.0):
    m = np.array(mitte, dtype=float)
    rahmen = RoundedRectangle(width=1.9 * s, height=2.2 * s, corner_radius=0.08 * s, stroke_color="#C9B18C", stroke_width=6,
                              fill_color="#081220", fill_opacity=1).move_to(m)
    kreuz = VGroup(Line(m + P(-0.95 * s, 0), m + P(0.95 * s, 0)), Line(m + P(0, -1.1 * s), m + P(0, 1.1 * s))).set_stroke("#C9B18C", 4)
    mond = Circle(radius=0.22 * s, stroke_width=0, fill_color="#F4E7B0", fill_opacity=1).move_to(m + P(0.5 * s, 0.6 * s))
    rng = np.random.default_rng(3)
    flocken = VGroup(*[Dot(radius=0.03 * s, color=WEISS, fill_opacity=0.8).move_to(m + P(rng.uniform(-0.85, 0.85) * s, rng.uniform(-1.0, 1.0) * s))
                       for _ in range(14)])
    g = VGroup(rahmen, mond, flocken, kreuz)
    g.flocken = flocken
    return g


def schuessel(mitte, s=1.0):
    m = np.array(mitte, dtype=float)
    ks = VGroup(*[kartoffel(m + P(x * s, 0.16 * s), 0.3 * s, w) for x, w in ((-0.3, 0.2), (0.28, -0.3), (0.0, 0.1))])
    ks[2].shift(UP * 0.15 * s)
    schale = Polygon(m + P(-0.75 * s, 0.1 * s), m + P(0.75 * s, 0.1 * s), m + P(0.55 * s, -0.4 * s), m + P(-0.55 * s, -0.4 * s),
                     stroke_color=UMRISS, stroke_width=3, fill_color="#3B7EA1", fill_opacity=1)
    rand = Ellipse(width=1.5 * s, height=0.3 * s, stroke_color=UMRISS, stroke_width=3, fill_color="#5BA3C9", fill_opacity=1).move_to(m + P(0, 0.1 * s))
    g = VGroup(ks, schale, rand)
    g.kart = ks
    return g


def batterie(mitte, s=1.0, mit_led=True, schein=0.0):
    """Drei Kartoffeln in Reihe mit Nagel (−) links, Kupferdraht (+) rechts, Verbindungsdraehte, LED oben.
    g.kart, g.nagel, g.kupfer, g.led, g.draehte, g.pol"""
    m = np.array(mitte, dtype=float)
    kart, nagel, kupfer = VGroup(), VGroup(), VGroup()
    for i, x in enumerate((-2.1, 0.0, 2.1)):
        k = kartoffel(m + P(x * s, 0), 0.85 * s, (0.08, -0.05, 0.1)[i])
        n = zinknagel(k.m + P(-0.55 * s, 0.75 * s), 1.05 * s, 0.9 * s)
        c = kupferdraht(k.m + P(0.5 * s, 0.75 * s), 1.0 * s, 0.9 * s)
        kart.add(k); nagel.add(n); kupfer.add(c)
    draehte = VGroup(draht(nagel[1].oben, kupfer[0].oben, GRAU, 0.45 * s, 4), draht(nagel[2].oben, kupfer[1].oben, GRAU, 0.45 * s, 4))
    pol = VGroup(*[polung(c.oben + P(0.0, 0.25 * s), n.oben + P(0, 0.25 * s), WEISS, 26) for n, c in zip(nagel, kupfer)])
    g = VGroup(kart, nagel, kupfer, draehte, pol)
    g.kart, g.nagel, g.kupfer, g.draehte, g.pol, g.m = kart, nagel, kupfer, draehte, pol, m
    if mit_led:
        l = led(m + P(0, 2.4 * s), 1.0 * s)
        dk = draht(nagel[0].oben, l.kathode, GRAU, 1.2 * s, 4)
        da = draht(kupfer[2].oben, l.anode, ROT_HELL, 1.0 * s, 4)
        lp = polung(l.anode + P(-0.2 * s, 0.1 * s), l.kathode + P(0.2 * s, 0.1 * s), WEISS, 26)
        l.schein.set_fill(opacity=schein)
        g.add(dk, da, l, lp)
        g.led, g.dk, g.da = l, dk, da
    return g


def titel_thumb(zeilen, groessen, band=None, drehung=-0.06, mitte=ORIGIN, band_farbe="#E8303B"):
    """Headline im Thumbnail-Stil (V18 «Kalt?!»): Inter Black, Gelbverlauf, dicker dunkler Umriss, leicht gedreht,
    darunter ein rotes gedrehtes Band mit weisser Zeile."""
    g = VGroup()
    for z, s in zip(zeilen, groessen):
        umriss = Text(z, font=FONT, font_size=s, weight=HEAVY).set_fill(UMRISS, 1).set_stroke(UMRISS, width=s * 0.32, opacity=1)
        fuell = Text(z, font=FONT, font_size=s, weight=HEAVY).set_color_by_gradient("#FFE98A", "#FFC400", "#FFA600")
        fuell.set_sheen_direction(DOWN)
        g.add(VGroup(umriss, fuell))
    g.arrange(DOWN, buff=0.1)
    if band:
        bt = T(band, 30, WEISS, BOLD)
        bb = RoundedRectangle(width=bt.width + 0.5, height=bt.height + 0.3, corner_radius=0.1, stroke_color=UMRISS, stroke_width=4,
                              fill_color=band_farbe, fill_opacity=1)
        bgrp = VGroup(bb, bt.move_to(bb)).rotate(0.03).next_to(g, DOWN, buff=0.12).shift(RIGHT * 0.3)
        g.add(bgrp)
    g.rotate(drehung).move_to(mitte)
    return g


class WeihnachtsFilm(WattScene):
    sternenstaub = False

    def sterne(self):
        rng = np.random.default_rng(21)
        g = VGroup(*[Dot(radius=rng.uniform(0.012, 0.03), color=STAUB, fill_opacity=rng.uniform(0.3, 0.9)
                         ).move_to(P(rng.uniform(-3.9, 3.9), rng.uniform(-6.9, 6.9))) for _ in range(46)])
        g.set_z_index(-10)
        for i, d in enumerate(g):
            flimmern(d, 0.3, 1.0, 0.25, phase=i * 0.7, stroke=False, fill=True)
        return g

    def wohnzimmer(self):
        """Baut den Raum und gibt ein dict zurueck."""
        wand = Rectangle(width=8.4, height=9.4, stroke_width=0, fill_color=WAND, fill_opacity=1).move_to(P(0, 2.5))
        boden = Rectangle(width=8.4, height=5.4, stroke_width=0, fill_color=BODEN, fill_opacity=1).move_to(P(0, -4.9))
        leiste = Rectangle(width=8.4, height=0.12, stroke_width=0, fill_color="#1E3448", fill_opacity=1).move_to(P(0, -2.2))
        la = lampe(P(0, 4.9), 0.9)
        fe = fenster(P(-2.3, 3.0), 1.0)
        ba = baum(P(3.25, -2.2), 0.8)
        girlande = VGroup(*[Dot(radius=0.06, color=(ROT_HELL, GELB, CYAN, GRUEN)[i % 4]).move_to(P(-3.9 + i * 0.6, 6.4 - 0.25 * np.sin(i * 0.9)))
                            for i in range(14)])
        # Tisch
        platte = RoundedRectangle(width=8.4, height=0.5, corner_radius=0.05, stroke_width=0, fill_color=HOLZ, fill_opacity=1).move_to(P(0, TISCH_Y - 0.25))
        tuch = Rectangle(width=8.4, height=0.42, stroke_width=0, fill_color=TUCH, fill_opacity=1).move_to(P(0, TISCH_Y - 0.21))
        kante = Rectangle(width=8.4, height=0.08, stroke_width=0, fill_color=HOLZ_D, fill_opacity=1).move_to(P(0, TISCH_Y - 0.54))
        tisch = VGroup(platte, tuch, kante)
        # Familie
        papa = person(P(-2.75, TISCH_Y), 1.0, PULLI_ROT, HAUT1, BRAUN, "kurz", muster="zacken")
        oma = person(P(-0.95, TISCH_Y), 0.95, PULLI_LILA, HAUT3, GRAUH, "dutt", brille=True)
        mama = person(P(0.95, TISCH_Y), 0.97, PULLI_GRUEN, HAUT2, SCHWARZ, "lang")
        sohn = person(P(2.6, TISCH_Y - 0.1), 0.78, PULLI_GELB, HAUT1, BLOND, "wirbel", muster="stern")
        familie = VGroup(papa, oma, mama, sohn)
        ofen = raclette_ofen(P(0, TISCH_Y - 0.2), 0.5)
        sch = schuessel(P(2.3, TISCH_Y - 0.15), 0.9)
        tellerchen = VGroup(*[Ellipse(width=0.9, height=0.26, stroke_color=GRAU, stroke_width=2, fill_color=WEISS, fill_opacity=1
                                      ).move_to(P(x, TISCH_Y - 0.1)) for x in (-2.9, -1.5)])
        for z, g in ((-5, wand), (-5, boden), (-4, leiste), (-3, fe), (-3, ba), (-2, la), (-1, girlande), (0, familie), (2, tisch), (3, ofen), (3, sch), (3, tellerchen)):
            g.set_z_index(z)
        dampf = VGroup(*[Ellipse(width=0.16, height=0.08, stroke_width=0, fill_color=WEISS, fill_opacity=0.35).move_to(ofen.m + P(x, 0.9)) for x in (-0.4, 0.4)])
        dampf.set_z_index(4)
        for i, d in enumerate(dampf):
            schweben(d, 0.12, 0.5, phase=i * 1.5)
        for i, d in enumerate(ba.lichter):
            flimmern(d, 0.5, 1.0, 1.2, phase=i * 0.8, stroke=False, fill=True)
        for i, d in enumerate(girlande):
            flimmern(d, 0.5, 1.0, 0.9, phase=i * 0.6, stroke=False, fill=True)
        puls(ofen.schein, 0.06, 0.9)
        self.add(wand, boden, leiste, fe, ba, la, girlande, familie, tisch, ofen, sch, tellerchen, dampf)
        return dict(wand=wand, boden=boden, leiste=leiste, lampe=la, fenster=fe, baum=ba, girlande=girlande, tisch=tisch, familie=familie,
                    papa=papa, oma=oma, mama=mama, sohn=sohn, ofen=ofen, schuessel=sch, teller=tellerchen, dampf=dampf)

    def construct(self):
        r = self.wohnzimmer()
        # Headline verspielt (Hook), leicht gedreht, oben im Bild
        headline = titel_thumb(["Papa, die", "Kartoffel", "leuchtet!"], [60, 78, 78], "Stromausfall an Heiligabend", mitte=P(0, 2.9)).set_z_index(30)
        self.add(headline)  # ab Bild 1 sichtbar (TikTok: erstes Bild = Cover)
        self.wait(self.rt(3.1, 1))
        self.play(FadeOut(headline), run_time=0.4)

        # Satz 2 «Licht aus.» → Lampe aus, Raum dunkel, Gesichter erschrocken
        self.bis_wort(2, "aus")
        dunkel = Rectangle(width=8.4, height=14.6, stroke_width=0, fill_color=NAVY, fill_opacity=0).set_z_index(5)
        self.add(dunkel)
        muender = [mund_o(p) for p in (r["papa"], r["oma"], r["mama"], r["sohn"])]
        for m in muender:
            m.set_z_index(6)
        self.play(dunkel.animate.set_fill(opacity=0.52), r["lampe"].licht.animate.set_fill(opacity=0), r["lampe"].birne.animate.set_fill(color=GRAU),
                  r["baum"].lichter.animate.set_fill(opacity=0.15), r["girlande"].animate.set_fill(opacity=0.15),
                  *[Transform(p.mund, m) for p, m in zip((r["papa"], r["oma"], r["mama"], r["sohn"]), muender)],
                  *arm_heben(r["mama"], "l", 2.6), run_time=0.35)
        for d in r["baum"].lichter:
            d.clear_updaters()
        for d in r["girlande"]:
            d.clear_updaters()
        r["ofen"].set_z_index(7); r["dampf"].set_z_index(8)  # Ofen bleibt vor dem Schleier, er gluehrt
        bl = blase(r["mama"].km + P(0.25, 0.3), "?!", 0.8, WEISS, NAVY, 40).set_z_index(9)
        self.play(FadeIn(bl, scale=0.6), run_time=self.rt(0.3, 3))
        # Satz 3: Ofen glueht – Glut pulsiert, Schein staerker
        self.bis(3)
        glow = Circle(radius=1.6, stroke_width=0, fill_color=ORANGE, fill_opacity=0).move_to(r["ofen"].m + P(0, 0.4)).set_z_index(6)
        self.add(glow)
        self.play(glow.animate.set_fill(opacity=0.22), r["ofen"].schein.animate.set_fill(opacity=0.5), FadeOut(bl), run_time=self.rt(0.8, 4))
        puls(glow, 0.05, 1.1)
        # Satz 4: Idee – Sohn hebt den Arm, Blase mit Kartoffel + «!»
        self.bis(4)
        self.play(*arm_heben(r["sohn"], "r", 2.2), Transform(r["sohn"].mund, mund_lachen(r["sohn"])), run_time=0.4)
        bl2 = blase(r["sohn"].km + P(0.1, 0.35), "!", 0.9, GELB, NAVY, 44).set_z_index(9)
        kl = kartoffel(bl2[1].get_center() + P(0.0, 0.02), 0.28, 0.2).set_z_index(10)
        bl2[1].set(width=bl2[1].width + 0.6); bl2[2].shift(RIGHT * 0.3)
        kl.move_to(bl2[1].get_center() + P(-0.28, 0))
        self.play(FadeIn(bl2, scale=0.6), FadeIn(kl), run_time=self.rt(0.4, 5))
        # Satz 5: Kartoffeln aus der Schuessel steigen auf und werden gross → Werkbank-Ansicht
        self.bis(5)
        sch = r["schuessel"]
        self.play(FadeOut(bl2), FadeOut(kl), *[k.animate.shift(UP * (0.9 + 0.2 * i)) for i, k in enumerate(sch.kart)], run_time=0.5)
        alt = Group(*[m for m in self.mobjects if m not in (dunkel,)])
        for m in alt.get_family():
            m.clear_updaters()
        self.play(FadeOut(alt), dunkel.animate.set_fill(opacity=0.0), run_time=0.5)
        self.aufraeumen(dunkel)
        self.remove(dunkel)
        st = self.sterne()
        self.add(st)
        kb = badge("Bauanleitung", GELB, NAVY, 40).move_to(P(0, 5.2)).set_z_index(20)
        kart_gross = kartoffel(P(0, 1.2), 1.7, 0.05)
        self.play(FadeIn(kb, shift=DOWN * 0.3), FadeIn(kart_gross, scale=0.6), run_time=self.rt(0.6, 6))
        schweben(kart_gross, 0.05, 0.4)
        s1 = badge("1  gekocht", CYAN, NAVY, 34).next_to(kart_gross, DOWN, buff=0.5)
        self.play(FadeIn(s1), run_time=self.rt(0.4, 6))
        # Satz 6: Nagel und Kupferdraht rein
        self.bis(6)
        ng = zinknagel(kart_gross.m + P(-1.0, 1.4), 1.4, 1.6)
        kd = kupferdraht(kart_gross.m + P(0.95, 1.4), 1.45, 1.6)
        ng.set_z_index(3); kd.set_z_index(3)
        self.play(FadeIn(ng, shift=DOWN * 0.8), run_time=0.5)
        b_n = badge("verzinkter Nagel", ZINK, NAVY, 30).move_to(P(-1.5, 3.9))
        pm = polung(kd.oben + P(0.1, 0.3), ng.oben + P(0, 0.3), WEISS, 40)
        self.play(FadeIn(b_n), FadeIn(pm[1]), run_time=0.4)
        self.wait(self.rt(0.9, 6, wort="Kupferdraht"))
        self.play(FadeIn(kd, shift=DOWN * 0.8), run_time=0.5)
        b_k = badge("Kupferdraht", KUPFER, NAVY, 30).move_to(P(1.55, 3.9))
        s2 = badge("2  zwei verschiedene Metalle", CYAN, NAVY, 34).next_to(kart_gross, DOWN, buff=0.5)
        self.play(FadeIn(b_k), FadeIn(pm[0]), ReplacementTransform(s1, s2), run_time=0.4)
        # Satz 7/8: drei in Reihe
        self.bis(7)
        bat = batterie(P(0, 0.4), 0.95, mit_led=True, schein=0.0)
        bat_lp = bat[-1]
        self.play(FadeOut(VGroup(ng, kd, pm, b_n, b_k)), ReplacementTransform(kart_gross, bat.kart[1]), run_time=0.5)
        self.play(FadeIn(bat.kart[0], shift=RIGHT * 0.5), FadeIn(bat.kart[2], shift=LEFT * 0.5), FadeIn(bat.nagel), FadeIn(bat.kupfer), FadeIn(bat.pol),
                  run_time=self.rt(0.6, 8))
        self.bis(8)
        s3 = badge("3  in Reihe: Nagel an Kupfer", CYAN, NAVY, 34).move_to(s2)
        self.play(Create(bat.draehte), ReplacementTransform(s2, s3), run_time=self.rt(1.2, 9))
        # Satz 9: LED dran, langes Bein an Kupfer = Plus
        self.bis(9)
        s4 = badge("4  LED: langes Bein an +", CYAN, NAVY, 34).move_to(s2)
        self.play(FadeIn(bat.led, shift=DOWN * 0.4), ReplacementTransform(s3, s4), run_time=0.5)
        self.play(Create(bat.da), Create(bat.dk), FadeIn(bat_lp), run_time=self.rt(0.8, 10))
        lb = badge("langes Bein = +", ROT_HELL, WEISS, 28).next_to(bat.led, RIGHT, buff=0.4)
        lb.shift(LEFT * max(0, lb.get_right()[0] - 3.7))
        self.play(FadeIn(lb), run_time=self.rt(0.4, 10))
        # Satz 10: Und sie leuchtet.
        self.bis(10)
        self.play(bat.led.schein.animate.set_fill(opacity=0.6), FadeOut(lb), run_time=0.5)
        puls(bat.led.schein, 0.06, 1.2)
        fl = Fluss([bat.kupfer[2].oben, *bogen_punkte(bat.kupfer[2].oben, bat.led.anode, 1.0 * 0.95, 10)], n=4, tempo=0.9, farbe=GELB, radius=0.05)
        # Satz 11: Aber woher kommt der Strom. → Fragezeichen
        schleier, fz = self.rhetorische_frage(11)
        self.bis(12)
        self.play(FadeOut(schleier), FadeOut(fz), FadeOut(kb), FadeOut(s4), run_time=0.4)
        # Satz 12/13: Zink gibt Elektronen ab, Kupfer nimmt sie an – grosse Zelle
        for m in (bat.led.schein,):
            m.clear_updaters()
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not st])), run_time=0.3)
        self.aufraeumen(st)
        K = kartoffel(P(0, 0.3), 1.9, 0.03)
        N = zinknagel(K.m + P(-1.1, 1.6), 1.15, 1.9)
        C = kupferdraht(K.m + P(1.05, 1.6), 1.2, 1.9)
        L = led(P(0, 4.3), 1.1)
        dkk = draht(N.oben, L.kathode, GRAU, 0.9, 5)
        daa = draht(C.oben, L.anode, ROT_HELL, 0.9, 5)
        L.schein.set_fill(opacity=0.5)
        pp = polung(C.oben + P(0.15, 0.4), N.oben + P(0, 0.4), WEISS, 44)
        for m in (N, C):
            m.set_z_index(3)
        self.play(FadeIn(K), FadeIn(N), FadeIn(C), FadeIn(L), Create(dkk), Create(daa), FadeIn(pp), run_time=0.6)
        b_z = badge("Zink", ZINK, NAVY, 36).move_to(P(-2.85, -0.2))
        b_c = badge("Kupfer", KUPFER, NAVY, 36).move_to(P(2.8, -0.2))
        nz = badge("nicht aus der Kartoffel", WEISS, NAVY, 30).move_to(P(0, -1.6))
        self.play(FadeIn(nz), run_time=0.4)
        self.bis_wort(12, "Zink")
        self.play(FadeIn(b_z), Indicate(N, color=GELB, scale_factor=1.05), run_time=self.rt(0.6, 13))
        self.bis(13)
        # Elektronen: vom Nagel ueber den Draht zur LED und zum Kupfer
        weg = [N.oben, *bogen_punkte(N.oben, L.kathode, 0.9, 10), L.anode, *bogen_punkte(L.anode, C.oben, 0.9, 10)]
        el = Fluss(weg, n=9, tempo=0.85, farbe=CYAN, radius=0.07)
        rng = np.random.default_rng(5)
        zink_teil = VGroup(*[Dot(radius=0.05, color=ZINK).move_to(N.schaft.get_center() + P(rng.uniform(-0.1, 0.1), rng.uniform(-0.8, 0.6))) for _ in range(7)])
        for i, d in enumerate(zink_teil):
            schweben(d, 0.15, 0.35, phase=i, richtung=LEFT + DOWN * 0.5)
        self.add(el, zink_teil)
        self.play(FadeOut(nz), FadeIn(zink_teil), run_time=0.4)
        e_b = badge("gibt Elektronen ab", CYAN, NAVY, 26).move_to(P(-2.0, -1.0))
        self.play(FadeIn(e_b), run_time=self.rt(0.5, 13, wort="Kupfer"))
        self.bis_wort(13, "Kupfer")
        n_b = badge("nimmt sie an", CYAN, NAVY, 26).move_to(P(2.45, -1.0))
        self.play(FadeIn(b_c), FadeIn(n_b), run_time=self.rt(0.5, 14))
        # Satz 14: zwei Metalle = Trick, Kartoffel = Salzbruecke (Ionen wandern in der Kartoffel)
        self.bis(14)
        kt = karte(T("Zwei verschiedene Metalle\n= eine Batterie", 32, GELB, HEAVY), GELB).move_to(P(0, -2.1))
        self.play(FadeIn(kt, shift=UP * 0.3), run_time=self.rt(0.5, 14, wort="Kartoffel"))
        self.bis_wort(14, "Kartoffel")
        ionen = Fluss([K.m + P(-0.9, -0.2), K.m + P(-0.3, 0.1), K.m + P(0.4, -0.2), K.m + P(0.95, 0.05)], n=5, tempo=0.5, farbe=GELB, radius=0.06)
        sb = badge("Kartoffel = Salzbrücke", KART, NAVY, 30).move_to(P(0, -1.3))
        self.add(ionen)
        self.play(FadeIn(sb), FadeOut(e_b), FadeOut(n_b), kt.animate.move_to(P(0, -2.35)), run_time=self.rt(0.5, 15))
        # Satz 15: 0,9 V pro Kartoffel, 3 in Reihe ≈ 2,7 V, LED braucht ≈ 2 V
        self.bis(15)
        v1 = badge("≈ 0,9 V", GELB, NAVY, 36).move_to(P(0, -1.0))  # unter der Kartoffel (Mediaplan 2.12.)
        self.play(FadeOut(kt), FadeOut(sb), FadeIn(v1, scale=0.7), run_time=0.5)
        self.wait(self.rt(0.8, 15, wort="drei"))
        rechnung = MT("3 · 0,9 V ≈ <span foreground='#FFC400'>2,7 V</span>", 44, WEISS, BOLD).move_to(P(0, -1.9))
        self.play(FadeIn(rechnung, shift=UP * 0.3), run_time=0.5)
        self.wait(self.rt(1.2, 15, wort="genug"))
        lb2 = badge("LED braucht ≈ 2 V", ROT_HELL, WEISS, 30).move_to(P(0, -2.45))
        self.play(FadeIn(lb2), run_time=self.rt(0.4, 16))
        # Satz 16: gekocht leitet zehnmal besser als roh – Zellen roh (zu) / gekocht (geplatzt)
        self.bis(16)
        el.clear_updaters(); ionen.clear_updaters()
        for d in zink_teil:
            d.clear_updaters()
        self.play(FadeOut(VGroup(v1, rechnung, lb2, b_z, b_c, pp, el, ionen, zink_teil, dkk, daa, L, N, C)), K.animate.scale(0.45).move_to(P(0, 4.6)), run_time=0.5)
        roh = zelle_gitter(P(-1.95, 1.4), 4, 4, 0.78, 0.6, offen=False)
        gek = zelle_gitter(P(1.95, 1.4), 4, 4, 0.78, 0.6, offen=True)
        tr = VGroup(*[Dot(radius=0.05, color=CYAN).move_to(P(-1.95 + (i - 1.5) * 0.78, 1.4 + (j - 1.5) * 0.6)) for i in range(4) for j in range(4)])
        for i, d in enumerate(tr):
            schweben(d, 0.08, 0.7, phase=i, richtung=RIGHT)
        fl1 = Fluss([P(0.4, 1.4 + 0.9), P(1.95, 1.4 + 0.9), P(3.5, 1.4 + 0.9)], n=5, tempo=0.6, farbe=CYAN, radius=0.05)
        fl2 = Fluss([P(0.4, 1.4 - 0.3), P(1.95, 1.4 - 0.3), P(3.5, 1.4 - 0.3)], n=5, tempo=0.6, farbe=CYAN, radius=0.05)
        fl3 = Fluss([P(0.4, 1.4 + 0.3), P(1.95, 1.4 + 0.3), P(3.5, 1.4 + 0.3)], n=5, tempo=0.6, farbe=CYAN, radius=0.05)
        fl4 = Fluss([P(0.4, 1.4 - 0.9), P(1.95, 1.4 - 0.9), P(3.5, 1.4 - 0.9)], n=5, tempo=0.6, farbe=CYAN, radius=0.05)
        br = badge("roh", GRAU, NAVY, 30).next_to(roh, DOWN, buff=0.3)
        bg = badge("gekocht", GELB, NAVY, 30).next_to(gek, DOWN, buff=0.3)
        self.play(FadeIn(roh), FadeIn(gek), FadeIn(tr), FadeIn(br), FadeIn(bg), run_time=0.5)
        self.add(fl1, fl2, fl3, fl4)
        zehn = MT("Innenwiderstand ≈ <span foreground='#FFC400'>ein Zehntel</span>", 32, WEISS, BOLD).move_to(P(0, -1.3))
        mehr = badge("zehnmal besser", CYAN, NAVY, 30).move_to(P(0, -2.1))
        self.play(FadeIn(zehn, shift=UP * 0.2), run_time=0.4)
        self.play(FadeIn(mehr), run_time=self.rt(0.4, 17))
        # Satz 17: zurueck an den Tisch, Familie froh, Kartoffelbatterie leuchtet, Frohe Weihnachten
        self.bis(17)
        for m in (fl1, fl2, fl3, fl4):
            m.clear_updaters()
        for d in tr:
            d.clear_updaters()
        self.play(FadeOut(VGroup(roh, gek, tr, br, bg, zehn, mehr, fl1, fl2, fl3, fl4, K)), run_time=0.35)
        self.aufraeumen(st)
        self.remove(st)
        r2 = self.wohnzimmer()
        r2["lampe"].licht.set_fill(opacity=0); r2["lampe"].birne.set_fill(color=GRAU)
        r2["baum"].lichter.set_fill(opacity=0.15); r2["girlande"].set_fill(opacity=0.15)
        for d in list(r2["baum"].lichter) + list(r2["girlande"]):
            d.clear_updaters()
        d2 = Rectangle(width=8.4, height=14.6, stroke_width=0, fill_color=NAVY, fill_opacity=0.45).set_z_index(5)
        r2["ofen"].set_z_index(7); r2["dampf"].set_z_index(8)
        r2["schuessel"].set_opacity(0)
        for p in (r2["papa"], r2["oma"], r2["mama"], r2["sohn"]):
            p.mund.become(mund_lachen(p))
        r2["sohn"].shift(LEFT * 0.0)
        bt = batterie(P(1.9, TISCH_Y + 0.25), 0.42, mit_led=True, schein=0.65).set_z_index(9)
        schein2 = Circle(radius=1.5, stroke_width=0, fill_color=WARM, fill_opacity=0.18).move_to(bt.led.m).set_z_index(6)
        puls(schein2, 0.08, 1.0)
        fw = titel_thumb(["Frohe", "Weihnachten!"], [66, 66], "probier es aus", mitte=P(0, 3.4)).set_z_index(30)
        fbox = VGroup()
        self.add(d2, schein2, bt)
        self.play(FadeIn(fw, scale=0.9), *arm_heben(r2["sohn"], "r", 2.2), run_time=0.6)
        logo = VGroup(T("Watt?!", 44, CYAN, HEAVY), T("Elektrotechnik einfach erklärt", 22, GRAU)).arrange(DOWN, buff=0.1).move_to(P(0, -3.6)).set_z_index(30)
        self.play(FadeIn(logo), run_time=self.rt(0.5, 18))
        self.ende_abspann(1.6)
