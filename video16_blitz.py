"""Watt?! Video 16 (Kondensator), Fassung Kamerablitz (Ivan 9.12. 22:44 «wir bleiben beim kamerablitz»).
Szene01 = Einstieg (Kaltstart), Szene02 = Intro (was ist ein Kondensator, wofür), Szene09 = Auflösung
(im Final nach Szene 8, 1,5 s Vorlauf mit dem originalen «Und jetzt die Auflösung.»).
Rendern: render.sh Szene01 Szene02 Szene09
"""
import sys
sys.path.insert(0, "/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad/kanal/video18")
from video18_teile import *  # noqa: F401,F403

ELKO = "#2C5A8C"
FENSTER = "#DDE7F2"


# --- Bausteine ---------------------------------------------------------------------------------------------
def kamera(mitte, s=1.0):
    """Kamera von vorn mit aufgestecktem Blitzgerät. mitte = Mitte des Kamerakörpers."""
    m = np.array(mitte, dtype=float)
    g = VGroup()
    koerper = RoundedRectangle(width=3.4 * s, height=2.1 * s, corner_radius=0.22 * s, stroke_color=WEISS,
                               stroke_width=4, fill_color=NAVY2, fill_opacity=1).move_to(m)
    griff = RoundedRectangle(width=0.7 * s, height=1.9 * s, corner_radius=0.18 * s, stroke_width=0,
                             fill_color="#0F2236", fill_opacity=1).move_to(m + P(-1.25 * s, 0))
    o = m + UP * 1.05 * s
    buckel = Polygon(o + P(-0.75 * s, 0), o + P(0.75 * s, 0), o + P(0.5 * s, 0.38 * s), o + P(-0.5 * s, 0.38 * s),
                     stroke_color=WEISS, stroke_width=4, fill_color=NAVY2, fill_opacity=1)
    knopf = RoundedRectangle(width=0.45 * s, height=0.16 * s, corner_radius=0.05 * s, stroke_color=WEISS,
                             stroke_width=3, fill_color=ROT_HELL, fill_opacity=1).move_to(o + P(1.15 * s, 0.08 * s))
    linse_a = Circle(0.8 * s, stroke_color=WEISS, stroke_width=4, fill_color=METALL_D, fill_opacity=1).move_to(m + P(0.2 * s, -0.05 * s))
    linse_m = Circle(0.62 * s, stroke_color=METALL, stroke_width=3, fill_color="#2A3644", fill_opacity=1).move_to(linse_a)
    linse_i = Circle(0.42 * s, stroke_color=GLAS_RAND, stroke_width=3, fill_color=GLAS, fill_opacity=1).move_to(linse_a)
    glanz_l = Arc(radius=0.3 * s, start_angle=1.9, angle=0.9, arc_center=linse_a.get_center(), stroke_color=WEISS,
                  stroke_width=4)
    # Aufsteckblitz
    fuss = Rectangle(width=0.55 * s, height=0.14 * s, stroke_width=0, fill_color=METALL_D, fill_opacity=1
                     ).move_to(o + P(0, 0.38 * s + 0.07 * s))
    bb = o + UP * (0.52 * s + 0.45 * s)
    gehaeuse = RoundedRectangle(width=0.95 * s, height=0.9 * s, corner_radius=0.1 * s, stroke_color=WEISS, stroke_width=4,
                                fill_color="#1B2633", fill_opacity=1).move_to(bb)
    kk = bb + UP * (0.45 * s + 0.4 * s)
    kopf = RoundedRectangle(width=1.5 * s, height=0.8 * s, corner_radius=0.12 * s, stroke_color=WEISS, stroke_width=4,
                            fill_color="#1B2633", fill_opacity=1).move_to(kk)
    fenster = RoundedRectangle(width=1.2 * s, height=0.52 * s, corner_radius=0.06 * s, stroke_color=METALL, stroke_width=2,
                               fill_color=FENSTER, fill_opacity=0.35).move_to(kk)
    rillen = VGroup(*[Line(kk + P(x * s, -0.22 * s), kk + P(x * s, 0.22 * s)) for x in np.linspace(-0.45, 0.45, 7)]
                    ).set_stroke(WEISS, 2, 0.35)
    glanz = RoundedRectangle(width=1.2 * s, height=0.52 * s, corner_radius=0.06 * s, stroke_width=0,
                             fill_color=WEISS, fill_opacity=0).move_to(kk)
    g.add(griff, koerper, buckel, knopf, linse_a, linse_m, linse_i, glanz_l, fuss, gehaeuse, kopf, fenster, rillen, glanz)
    g.knopf, g.fenster, g.glanz, g.kopf = knopf, fenster, glanz, kopf
    g.blitzgeraet = VGroup(fuss, gehaeuse, kopf, fenster, rillen)
    return g


def strahlen(mitte, r0=0.5, r1=1.6, n=10, farbe=WEISS, sw=6):
    m = np.array(mitte, dtype=float)
    return VGroup(*[Line(m + r0 * np.array([np.cos(a), np.sin(a), 0]), m + r1 * np.array([np.cos(a), np.sin(a), 0]))
                    for a in np.linspace(0, TAU, n, endpoint=False) + 0.15]).set_stroke(farbe, sw)


def aa_zelle(mitte, s=1.0, senkrecht=False, text="1,5 V"):
    """AA-Batterie: Pluspol rechts (senkrecht: oben). Mit + und − daneben."""
    k = RoundedRectangle(width=1.9 * s, height=0.6 * s, corner_radius=0.08 * s, stroke_color=WEISS, stroke_width=3,
                         fill_color="#243447", fill_opacity=1)
    band = Rectangle(width=0.45 * s, height=0.6 * s, stroke_width=0, fill_color=KUPFER, fill_opacity=1
                     ).move_to(k.get_right() + LEFT * 0.3 * s)
    nub = Rectangle(width=0.12 * s, height=0.26 * s, stroke_color=WEISS, stroke_width=2, fill_color=METALL,
                    fill_opacity=1).next_to(k, RIGHT, 0)
    t = T(text, int(24 * s), WEISS, HEAVY).move_to(k.get_center() + LEFT * 0.2 * s)
    g = VGroup(k, band, nub, t)
    if senkrecht:
        g.rotate(PI / 2)
    g.move_to(mitte)
    if senkrecht:
        g.plus, g.minus = nub.get_top(), k.get_bottom()
        pol = polung(g.plus + P(0.42 * s, -0.12 * s), g.minus + P(0.42 * s, 0.14 * s), WEISS, int(28 * s))
    else:
        g.plus, g.minus = nub.get_right(), k.get_left()
        pol = polung(g.plus + RIGHT * 0.22 * s, g.minus + LEFT * 0.22 * s, WEISS, int(28 * s))
    g.add(pol)
    return g


def blitzroehre(mitte, l=3.0, d=0.55, senkrecht=False):
    rohr = RoundedRectangle(width=l, height=d, corner_radius=d / 2 - 0.01, stroke_color=GLAS_RAND, stroke_width=4,
                            fill_color=GLAS, fill_opacity=1)
    kern = RoundedRectangle(width=l - 0.3, height=d * 0.55, corner_radius=d * 0.27, stroke_width=0,
                            fill_color=WEISS, fill_opacity=0)
    hof = RoundedRectangle(width=l + 0.5, height=d + 0.5, corner_radius=(d + 0.5) / 2 - 0.01, stroke_width=0,
                           fill_color=GELB, fill_opacity=0)
    el = VGroup(Rectangle(width=0.22, height=d * 0.45).move_to(rohr.get_left() + RIGHT * 0.2),
                Rectangle(width=0.22, height=d * 0.45).move_to(rohr.get_right() + LEFT * 0.2)
                ).set_style(fill_color=METALL, fill_opacity=1, stroke_width=0)
    g = VGroup(hof, rohr, kern, el)
    if senkrecht:
        g.rotate(PI / 2)
    g.move_to(mitte)
    g.kern, g.hof = kern, hof
    if senkrecht:
        g.oben, g.unten = rohr.get_top(), rohr.get_bottom()
    return g


def wasserkocher(mitte, s=1.0):
    m = np.array(mitte, dtype=float)
    koerper = Polygon(m + P(-0.42, -0.5) * s, m + P(0.42, -0.5) * s, m + P(0.32, 0.42) * s, m + P(-0.32, 0.42) * s,
                      stroke_color=WEISS, stroke_width=3, fill_color=NAVY2, fill_opacity=1)
    deckel = RoundedRectangle(width=0.7 * s, height=0.14 * s, corner_radius=0.06 * s, stroke_color=WEISS, stroke_width=3,
                              fill_color=METALL_D, fill_opacity=1).move_to(m + UP * 0.47 * s)
    griff = Arc(radius=0.33 * s, start_angle=-PI / 2, angle=PI, arc_center=m + P(0.38, 0.0) * s,
                stroke_color=WEISS, stroke_width=5)
    tuelle = Polygon(m + P(-0.35, 0.3) * s, m + P(-0.6, 0.42) * s, m + P(-0.55, 0.3) * s, m + P(-0.37, 0.15) * s,
                     stroke_color=WEISS, stroke_width=3, fill_color=NAVY2, fill_opacity=1)
    sockel = RoundedRectangle(width=1.0 * s, height=0.14 * s, corner_radius=0.05 * s, stroke_width=0,
                              fill_color=METALL_D, fill_opacity=1).move_to(m + DOWN * 0.58 * s)
    lampe = Dot(m + P(0.0, -0.32) * s, radius=0.06 * s, color=ROT_HELL)
    return VGroup(griff, tuelle, koerper, deckel, sockel, lampe)


def kondensator_symbol(mitte, s=1.0, farbe=WEISS):
    m = np.array(mitte, dtype=float)
    return VGroup(Line(m + P(-0.14 * s, 0.55 * s), m + P(-0.14 * s, -0.55 * s)),
                  Line(m + P(0.14 * s, 0.55 * s), m + P(0.14 * s, -0.55 * s)),
                  Line(m + P(-0.9 * s, 0), m + P(-0.14 * s, 0)),
                  Line(m + P(0.14 * s, 0), m + P(0.9 * s, 0))).set_stroke(farbe, 6)


def handy(mitte, s=1.0):
    k = RoundedRectangle(width=0.8 * s, height=1.45 * s, corner_radius=0.14 * s, stroke_color=WEISS, stroke_width=3,
                         fill_color=NAVY2, fill_opacity=1)
    bild = RoundedRectangle(width=0.62 * s, height=1.12 * s, corner_radius=0.06 * s, stroke_width=0,
                            fill_color="#163A2C", fill_opacity=1)
    return VGroup(k, bild, T("Watt?!", int(14 * s), GELB, HEAVY).move_to(bild)).move_to(mitte)


def netzteil_icon(mitte, s=1.0):
    k = RoundedRectangle(width=1.2 * s, height=0.8 * s, corner_radius=0.1 * s, stroke_color=WEISS, stroke_width=3,
                         fill_color=NAVY2, fill_opacity=1)
    stifte = VGroup(Line(LEFT * 0.6 * s + UP * 0.15 * s, LEFT * 0.85 * s + UP * 0.15 * s),
                    Line(LEFT * 0.6 * s + DOWN * 0.15 * s, LEFT * 0.85 * s + DOWN * 0.15 * s)).set_stroke(METALL, 4)
    return VGroup(stifte, k).move_to(mitte)


def rollladen(mitte, s=1.0, anteil=0.6):
    """Fenster mit Rollladenkasten und Rohrmotor. g.panzer_fn(a) liefert den Panzer für den Stand a (0 offen, 1 zu)."""
    m = np.array(mitte, dtype=float)
    b, h = 2.0 * s, 1.9 * s
    rahmen = Rectangle(width=b, height=h, stroke_color=WEISS, stroke_width=4, fill_color="#1E4F78", fill_opacity=1).move_to(m)
    sprossen = VGroup(Line(m + UP * h / 2, m + DOWN * h / 2), Line(m + LEFT * b / 2, m + RIGHT * b / 2)).set_stroke(WEISS, 2, 0.6)
    kasten = RoundedRectangle(width=b + 0.26 * s, height=0.44 * s, corner_radius=0.07 * s, stroke_color=WEISS, stroke_width=3,
                              fill_color=METALL_D, fill_opacity=1).move_to(m + UP * (h / 2 + 0.2 * s))
    motor = VGroup(Circle(0.17 * s, stroke_color=WEISS, stroke_width=2, fill_color=KUPFER, fill_opacity=1),
                   T("M", max(8, int(15 * s)), NAVY, HEAVY)).move_to(kasten.get_right() + LEFT * 0.3 * s)

    def panzer_fn(a, dx=0.0):
        hh = max(0.03, (h - 0.04) * float(a))
        oben = m[1] + h / 2
        p = Rectangle(width=b - 0.1 * s, height=hh, stroke_width=0, fill_color=METALL, fill_opacity=1
                      ).move_to([m[0] + dx, oben - hh / 2, 0])
        lam = VGroup()
        y = oben - hh + 0.02
        while y < oben - 0.02:
            lam.add(Line([m[0] + dx - b / 2 + 0.06 * s, y, 0], [m[0] + dx + b / 2 - 0.06 * s, y, 0]))
            y += 0.17 * s
        lam.set_stroke(METALL_D, 2.5)
        return VGroup(p, lam)

    panzer = panzer_fn(anteil)
    g = VGroup(rahmen, sprossen, panzer, kasten, motor)
    g.panzer_fn, g.panzer, g.kasten, g.motor, g.rahmen = panzer_fn, panzer, kasten, motor, rahmen
    return g


def waschmaschine_motor(mitte, s=1.0):
    k = RoundedRectangle(width=1.4 * s, height=1.55 * s, corner_radius=0.14 * s, stroke_color=WEISS, stroke_width=3,
                         fill_color=NAVY2, fill_opacity=1)
    tuer = Circle(0.45 * s, stroke_color=METALL, stroke_width=5, fill_color="#1E4F78", fill_opacity=1
                  ).move_to(k.get_center() + DOWN * 0.13 * s)
    knopf = Dot(radius=0.07 * s, color=GELB).move_to(k.get_corner(UL) + P(0.25 * s, -0.2 * s))
    mot = VGroup(Circle(0.3 * s, stroke_color=WEISS, stroke_width=3, fill_color=KUPFER, fill_opacity=1),
                 T("M", int(22 * s), NAVY, HEAVY)).move_to(k.get_right() + P(0.42 * s, -0.45 * s))
    return VGroup(k, tuer, knopf, mot).move_to(mitte)


def kessel(mitte, s=1.0):
    k = RoundedRectangle(width=1.6 * s, height=0.8 * s, corner_radius=0.38 * s, stroke_color=WEISS, stroke_width=3,
                         fill_color=NAVY2, fill_opacity=1).move_to(mitte)
    m = np.array(mitte, dtype=float)
    uhr_ = Circle(0.24 * s, stroke_color=WEISS, stroke_width=3, fill_color=NAVY, fill_opacity=1).move_to(m + UP * 0.72 * s)
    stiel = Line(m + UP * 0.4 * s, m + UP * 0.48 * s, stroke_color=WEISS, stroke_width=3)
    ventil = Rectangle(width=0.18 * s, height=0.22 * s, stroke_color=WEISS, stroke_width=3, fill_color=METALL_D,
                       fill_opacity=1).move_to(m + P(0.88, 0.05) * s)
    fuesse = VGroup(Line(m + P(-0.45, -0.4) * s, m + P(-0.45, -0.58) * s), Line(m + P(0.45, -0.4) * s, m + P(0.45, -0.58) * s)
                    ).set_stroke(WEISS, 3)
    g = VGroup(fuesse, k, stiel, uhr_, ventil)
    g.uhr, g.ventil = uhr_, ventil
    return g


class BlitzSzene(WattScene):
    def weiss(self, staerke=0.85, run_time=0.8):
        """Fotoblitz über das ganze Bild: sofort hell, dann ausklingen."""
        r = Rectangle(width=config.frame_width + 0.4, height=config.frame_height + 0.4, stroke_width=0,
                      fill_color=WEISS, fill_opacity=0)
        self.hud(r)
        r.set_z_index(50)
        self.add(r)

        def f(m, a):
            m.set_fill(opacity=staerke * (1 - a) ** 2)

        return UpdateFromAlphaFunc(r, f, run_time=run_time, remover=True)


def glanz_kurve(m, a, hoch=1.0):
    m.set_fill(opacity=hoch if a < 0.12 else hoch * (1 - (a - 0.12) / 0.88) ** 1.5)


# --- Szene 1: Einstieg (Kaltstart) -----------------------------------------------------------------------------
class Szene01(BlitzSzene):
    def construct(self):
        kam = kamera(P(-3.75, -1.05), 1.25)
        self.add(kam)
        schweben(kam, 0.05, 0.4)
        # Satz 0: Klick, Blitz, Zimmer taghell
        self.bis_wort(0, "Klick")
        self.play(kam.knopf.animate.shift(DOWN * 0.07), run_time=0.15)
        klick = T("Klick!", 44, WEISS, HEAVY).move_to(kam.knopf.get_center() + P(0.6, 0.65))
        st = strahlen(kam.glanz.get_center(), 1.0, 2.6, 12)
        self.add(st)
        self.play(kam.knopf.animate.shift(UP * 0.07), FadeIn(klick, scale=1.4), self.weiss(0.9, 1.0),
                  UpdateFromAlphaFunc(kam.glanz, glanz_kurve), FadeOut(st, scale=1.5), run_time=1.0)
        wackeln(klick, 0.08, 1.2)
        self.bis_wort(0, "tausendstel")
        b1 = badge("1/1000 s", GELB, NAVY, 60).move_to(P(3.4, 1.6))
        self.play(FadeIn(b1, scale=1.3), run_time=0.4)
        puls(b1, 0.05, 0.8)
        self.bis_wort(0, "taghell")
        th = badge("ganzes Zimmer taghell", CYAN, NAVY, 34).move_to(P(3.4, 0.1))
        st2 = strahlen(kam.glanz.get_center(), 0.9, 2.0, 12, sw=4)
        self.add(st2)
        self.play(FadeIn(th, scale=1.2), self.weiss(0.45, 0.6), UpdateFromAlphaFunc(kam.glanz, glanz_kurve),
                  FadeOut(st2, scale=1.4), run_time=0.6)
        puls(th, 0.04, 0.7, phase=0.3)
        # Satz 1: zwei Batterien, 3 V
        self.bis(1)
        alle_updater_weg(b1, th, klick)
        self.play(FadeOut(b1), FadeOut(th), FadeOut(klick), run_time=0.35)
        self.bis_wort(1, "Blitzgerät")
        rahmen = SurroundingRectangle(kam.blitzgeraet, color=GELB, buff=0.15, corner_radius=0.15, stroke_width=6)
        self.play(Create(rahmen), run_time=0.45)
        self.bis_wort(1, "Batterien")
        zellen = VGroup(aa_zelle(ORIGIN, 1.45), aa_zelle(ORIGIN, 1.45)).arrange(DOWN, buff=0.55)
        kt = karte(zellen, GELB, 0.5).move_to(P(3.4, 1.05))
        verb = Line(kam.kopf.get_right() + RIGHT * 0.15, kt[0].get_left() + LEFT * 0.1, stroke_color=GELB, stroke_width=4)
        verb.set_stroke(opacity=0.7)
        self.play(Create(verb), FadeIn(kt, shift=LEFT * 0.3), run_time=self.rt(0.5, 1, wort="drei"))
        schweben(kt, 0.05, 0.45, phase=0.2)
        self.bis_wort(1, "drei")
        e3 = ergebnis("2 × 1,5 V = 3 V", 56).move_to(P(3.4, -1.75))
        self.play(FadeIn(e3, scale=1.2), run_time=0.4)
        puls(e3, 0.04, 0.8)
        # Satz 2: Blitzröhre braucht über 300 V, mehr Leistung als drei Wasserkocher
        self.bis_wort(2, "Blitzröhre")
        alle_updater_weg(kt, e3)
        self.play(FadeOut(kt), FadeOut(e3), FadeOut(verb), run_time=0.35)
        rr = blitzroehre(P(3.4, 1.75), 4.0, 0.75)
        r_lbl = T("Blitzröhre", 38, WEISS, BOLD).next_to(rr, UP, 0.12)
        verb2 = Line(kam.kopf.get_right() + RIGHT * 0.15, rr.get_left() + LEFT * 0.05, stroke_color=GELB, stroke_width=4
                     ).set_stroke(opacity=0.7)
        self.play(FadeIn(rr, shift=LEFT * 0.3), FadeIn(r_lbl), Create(verb2), run_time=0.45)
        schweben(VGroup(rr, r_lbl), 0.04, 0.45, phase=0.5)
        self.bis_wort(2, "dreihundert")
        b300 = badge("über 300 V", ROT_HELL, WEISS, 54).move_to(P(3.4, 0.4))
        self.play(FadeIn(b300, scale=1.3), run_time=0.4)
        puls(b300, 0.05, 0.85)
        self.bis_wort(2, "kurzen")
        self.play(UpdateFromAlphaFunc(rr.kern, glanz_kurve), UpdateFromAlphaFunc(rr.hof, lambda m, a: glanz_kurve(m, a, 0.5)),
                  UpdateFromAlphaFunc(kam.glanz, glanz_kurve), self.weiss(0.35, 0.6), run_time=0.6)
        self.bis_wort(2, "Wasserkocher")
        wk = VGroup(*[wasserkocher(P(x, -1.65), 1.4) for x in (1.5, 3.45, 5.4)])
        self.play(LaggedStart(*[FadeIn(w, shift=UP * 0.25) for w in wk], lag_ratio=0.25), run_time=self.rt(0.9, 3))
        for i, w in enumerate(wk):
            schweben(w, 0.05, 0.5, phase=i * 0.3)
        bw = badge("mehr als 3 Wasserkocher", GELB, NAVY, 32).move_to(P(3.45, -3.25))
        self.play(FadeIn(bw, scale=1.2), run_time=self.rt(0.4, 3))
        puls(bw, 0.04, 0.8)
        # Satz 3: Woher kommt diese Kraft.
        self.rhetorische_frage(3)
        self.ende()


# --- Szene 2: Intro: was ist ein Kondensator, wofür braucht man ihn ---------------------------------------------
class Szene02(BlitzSzene):
    def construct(self):
        logo = self.logo_intro(k_weiter=1)
        self.bis(1)
        self.play(logo.animate.scale(0.3).move_to([0, 2.85, 0]), run_time=self.rt(0.8, 1, 0.3), rate_func=smooth)
        self.bis_wort(1, "Kondensator")
        titel = T("Der Kondensator", 92, GELB, HEAVY).move_to([0, 1.15, 0])
        self.play(Write(titel), run_time=self.rt(0.8, 2))
        schweben(titel, 0.035, 0.45)
        y = -1.25
        # Satz 2: Speicher für elektrische Ladung
        self.bis_wort(2, "Kondensator")
        ks = kondensator_symbol([-4.4, y, 0], 1.15)
        self.play(Create(ks), run_time=0.5)
        schweben(ks, 0.04, 0.5)
        self.bis_wort(2, "Speicher")
        lb = badge("Speicher für Ladung", CYAN, NAVY, 30).move_to([-4.3, y - 1.55, 0])
        self.play(FadeIn(lb, scale=1.2), run_time=0.4)
        puls(lb, 0.04, 0.8)
        # Satz 3: langsam füllen, auf einmal abgeben
        self.bis_wort(3, "füllt")
        tm = np.array([0.3, y, 0])
        tank = RoundedRectangle(width=1.6, height=1.5, corner_radius=0.16, stroke_color=WEISS, stroke_width=4,
                                fill_color=NAVY2, fill_opacity=1).move_to(tm)
        stand = ValueTracker(0.0)
        boden = tank.get_bottom()[1] + 0.08
        fuell = always_redraw(lambda: Rectangle(width=1.44, height=max(0.001, 1.34 * stand.get_value()), stroke_width=0,
                                                fill_color=GELB, fill_opacity=0.85
                                                ).move_to([tm[0], boden + 0.67 * stand.get_value(), 0]))
        zufluss = Fluss([tm + P(-2.0, 0.55), tm + P(-0.85, 0.55)], n=4, tempo=0.6, farbe=GELB, radius=0.07)
        self.play(FadeIn(tank), run_time=0.3)
        self.add(fuell, zufluss)
        self.bis_wort(3, "langsam")
        bl1 = badge("langsam füllen", GELB, NAVY, 30).move_to(tm + DOWN * 1.55)
        self.play(FadeIn(bl1, scale=1.2), stand.animate.set_value(0.9), run_time=self.rt(2.0, 3, wort="alles"),
                  rate_func=linear)
        puls(bl1, 0.04, 0.8)
        self.bis_wort(3, "auf einmal")
        self.remove(zufluss)
        bz = blitz_form(0.9, GELB).move_to(tm + P(2.4, 0.1))
        strom = Fluss([tm + P(0.85, 0.0), tm + P(2.0, 0.0)], n=6, tempo=4.0, farbe=GELB, radius=0.08)
        self.add(strom)
        self.play(stand.animate.set_value(0.0), FadeIn(bz, scale=1.6), run_time=0.35, rate_func=rush_into)
        self.remove(strom)
        flimmern(bz, 0.5, 1.0, 2.0, stroke=False, fill=True)
        ba = badge("alles auf einmal", ROT_HELL, WEISS, 30).move_to(tm + P(4.3, -1.55))
        self.play(FadeIn(ba, scale=1.2), run_time=self.rt(0.35, 4))
        puls(ba, 0.04, 0.8, phase=0.4)
        # Satz 4: wo steckt er drin
        self.bis(4)
        alt = VGroup(ks, lb, tank, fuell, bl1, bz, ba)
        alle_updater_weg(alt)
        self.play(FadeOut(alt), run_time=0.4)
        xs = (-4.4, 0.0, 4.4)
        icons = [(kamera(ORIGIN, 0.52), "Kamerablitz", "Kamerablitz"),
                 (netzteil_icon(ORIGIN, 1.5), "Netzteil", "Netzteil"),
                 (rollladen(ORIGIN, 0.8, 0.55), "Rollladenmotor", "Rollladenmotor")]
        gruppen = []
        for i, (ic, wort, name) in enumerate(icons):
            ic.move_to([xs[i], y + 0.1, 0])
            lbl = T(name, 28, WEISS, BOLD).move_to([xs[i], y - 1.6, 0])
            gruppen.append(VGroup(ic, lbl))
            self.bis_wort(4, wort)
            self.play(FadeIn(ic, shift=UP * 0.25), FadeIn(lbl), run_time=self.rt(0.45, 5) if i == 2 else 0.45)
            schweben(gruppen[-1], 0.04, 0.45, phase=i * 0.7)
        kb = gruppen[0]
        # Satz 5: wie aus 3 V ein Blitz wird
        self.bis_wort(5, "drei")
        rest = VGroup(*gruppen[1:])
        for g in gruppen:
            alle_updater_weg(g)
        self.play(rest.animate.set_opacity(0.3), kb.animate.scale(1.15), run_time=0.45)
        schweben(kb, 0.04, 0.45)
        b3 = badge("3 V", GELB, NAVY, 38).next_to(icons[0][0], RIGHT, 0.2).shift(DOWN * 0.45)
        self.play(FadeIn(b3, scale=1.2), run_time=0.35)
        puls(b3, 0.05, 0.8)
        self.bis_wort(5, " Blitz ")
        cam = icons[0][0]
        st = strahlen(cam.glanz.get_center(), 0.4, 1.3, 10, sw=5)
        bz2 = blitz_form(0.6, GELB).move_to(cam.glanz.get_center() + P(1.0, 0.2))
        self.add(st)
        self.play(UpdateFromAlphaFunc(cam.glanz, glanz_kurve), FadeOut(st, scale=1.4), FadeIn(bz2, scale=1.5),
                  self.weiss(0.4, 0.6), run_time=0.6)
        flimmern(bz2, 0.5, 1.0, 2.0, stroke=False, fill=True)
        self.ende()


# --- Szene 9: Auflösung (im Final nach Szene 8, Vorlauf 1,5 s mit originalem «Und jetzt die Auflösung.») ---------
class Szene09(BlitzSzene):
    def construct(self):
        self.wait(0.25)
        self.kapitel("Auflösung: der Elko im Blitzgerät", run_time=0.6)
        yp, ym = 1.5, -1.75
        xb, xw0, xw1, xe, xpl, xmv, xs0, xs1, xr = -6.0, -4.1, -2.7, -0.9, 0.0, 1.4, 2.9, 3.8, 5.2
        # Batterien, Wandler
        zellen = VGroup(aa_zelle([xb, 0.66, 0], 0.78, senkrecht=True), aa_zelle([xb, -0.96, 0], 0.78, senkrecht=True))
        wandler = VGroup(RoundedRectangle(width=2.4, height=1.9, corner_radius=0.14, stroke_color=WEISS, stroke_width=4,
                                          fill_color=NAVY2, fill_opacity=1),
                         T("Spannungs-\nwandler", 28, WEISS, BOLD)).move_to([-3.4, -0.12, 0])
        links = VGroup(Line([xb, zellen[0].plus[1], 0], [xb, yp, 0]), Line([xb, yp, 0], [xw0, yp, 0]),
                       Line([xw0, yp, 0], [xw0, 0.83, 0])).set_stroke(ROT_HELL, 5)
        links_m = VGroup(Line([xb, zellen[1].minus[1], 0], [xb, ym, 0]), Line([xb, ym, 0], [xw0, ym, 0]),
                         Line([xw0, ym, 0], [xw0, -1.07, 0])).set_stroke(GRAU, 5)
        kam = kamera([0, -0.6, 0], 0.85)
        self.warte_bis(0.9)
        self.play(FadeIn(kam, shift=UP * 0.3), run_time=0.5)
        schweben(kam, 0.05, 0.45)
        self.bis_wort(0, "Schaltung")
        alle_updater_weg(kam)
        self.play(kam.animate.scale(0.2).move_to(wandler).set_opacity(0), FadeIn(wandler, scale=0.6), run_time=0.5)
        self.remove(kam)
        schweben(wandler, 0.04, 0.4)
        self.bis_wort(0, "drei")
        b3 = badge("3 V", GELB, NAVY, 40).move_to([-6.1, 2.55, 0])
        self.play(FadeIn(zellen, shift=UP * 0.2), Create(links), Create(links_m), FadeIn(b3, scale=1.2), run_time=0.5)
        puls(b3, 0.05, 0.8)
        self.bis_wort(0, "dreihundertdreißig")
        b330 = badge("3 V → 330 V", ROT_HELL, WEISS, 40).move_to([-3.05, 2.55, 0])
        self.play(FadeIn(b330, scale=1.2), run_time=0.45)
        puls(b330, 0.04, 0.8, phase=0.3)
        # Satz 1: lädt einen Elko
        ek_k = RoundedRectangle(width=1.05, height=2.2, corner_radius=0.12, stroke_color=WEISS, stroke_width=3,
                                fill_color=ELKO, fill_opacity=1).move_to([xe, -0.12, 0])
        ek_s = Rectangle(width=0.2, height=1.9, stroke_width=0, fill_color=METALL, fill_opacity=1
                         ).move_to(ek_k.get_right() + LEFT * 0.15)
        ek_t = VGroup(T("120 µF", 26, WEISS, HEAVY), T("330 V", 22, GELB, BOLD)).arrange(DOWN, buff=0.04
                                                                                         ).rotate(PI / 2).move_to(ek_k.get_center() + LEFT * 0.12)
        u = ValueTracker(0.0)
        ek_f = always_redraw(lambda: Rectangle(width=0.12, height=max(0.001, 1.9 * u.get_value() / 330), stroke_width=0,
                                               fill_color=GELB, fill_opacity=0.9
                                               ).move_to([ek_k.get_left()[0] + 0.14, -1.07 + 0.95 * u.get_value() / 330, 0]))
        ek_pol = polung([xe + 0.35, 1.25, 0], [xe + 0.35, -1.48, 0], WEISS, 30)
        ek_l = VGroup(Line([xe, 0.98, 0], [xe, yp, 0]), Line([xe, -1.22, 0], [xe, ym, 0])).set_stroke(WEISS, 4)
        rechts = VGroup(Line([xw1, 0.83, 0], [xw1, yp, 0]), Line([xw1, yp, 0], [xs0, yp, 0])).set_stroke(ROT_HELL, 5)
        rechts_m = VGroup(Line([xw1, -1.07, 0], [xw1, ym, 0]), Line([xw1, ym, 0], [xr, ym, 0])).set_stroke(GRAU, 5)
        elko = VGroup(ek_l, ek_k, ek_s, ek_t, ek_pol)
        self.bis_wort(1, "lädt")
        self.play(Create(rechts), Create(rechts_m), FadeIn(elko, shift=UP * 0.2), run_time=self.rt(0.6, 1, wort="Elko"))
        self.add(ek_f)
        self.bis_wort(1, "Elko")
        an = anzeige_v([xmv, 0.2, 0], u, 2.2, 1.2)
        mess = VGroup(Line([xpl, yp, 0], [xpl, an.plus[1], 0]), Line([xpl, an.plus[1], 0], an.plus)).set_stroke(ROT_HELL, 4)
        mess_m = Line(an.minus, [an.minus[0], ym, 0]).set_stroke(GRAU, 4)
        self.play(FadeIn(an, shift=LEFT * 0.2), Create(mess), Create(mess_m), run_time=0.45)
        # Auslöser und Blitzröhre schon da (Stromkreis ist zu sehen, Schalter offen)
        piv, kon = np.array([xs0, yp, 0]), np.array([xs1, yp, 0])
        w = ValueTracker(0.55)
        hebel = always_redraw(lambda: Line(piv, piv + 0.92 * np.array([np.cos(w.get_value()), np.sin(w.get_value()), 0]),
                                           stroke_color=WEISS, stroke_width=6))
        punkte = VGroup(Dot(piv, radius=0.08, color=WEISS), Dot(kon, radius=0.08, color=WEISS))
        a_lbl = T("Auslöser", 26, WEISS, BOLD).move_to([(xs0 + xs1) / 2, 1.0, 0])
        rr = blitzroehre([xr, -0.12, 0], 2.4, 0.75, senkrecht=True)
        r_lt = VGroup(Line(kon, [xr, yp, 0]), Line([xr, yp, 0], rr.oben), Line(rr.unten, [xr, ym, 0])).set_stroke(ROT_HELL, 5)
        r_lt[2].set_stroke(GRAU)
        r_lbl = T("Blitzröhre", 28, WEISS, BOLD).rotate(PI / 2).move_to([xr + 0.9, -0.12, 0])
        self.play(FadeIn(punkte), FadeIn(a_lbl), Create(r_lt), FadeIn(rr), FadeIn(r_lbl), run_time=self.rt(0.5, 2))
        self.add(hebel)
        # Satz 2: Laden dauert ein paar Sekunden, Bereitschaftslampe erst danach
        t0, t1 = self.t_satz(2, 0.0), self.t_wort(2, "danach") - 0.15

        def laden(m):
            a = np.clip((uhr() - t0) / (t1 - t0), 0, 1)
            m.set_value(330 * (1 - (1 - a) ** 2.2))

        u.add_updater(laden)
        self.add(u)
        lad = Fluss([[xw1, yp, 0], [xe, yp, 0], [xe, 0.98, 0]], n=6, tempo=1.1, farbe=GELB, radius=0.07)
        self.bis(2)
        self.add(lad)
        lampe = Circle(0.22, stroke_color=WEISS, stroke_width=3, fill_color=GRAU, fill_opacity=1).move_to([-0.45, 2.55, 0])
        l_hof = Circle(0.46, stroke_width=0, fill_color=GRUEN, fill_opacity=0).move_to(lampe)
        l_lbl = T("Bereitschaftslampe", 26, WEISS, BOLD).next_to(lampe, RIGHT, 0.22)
        self.bis_wort(2, "Sekunden")
        bs = badge("lädt ein paar Sekunden", CYAN, NAVY, 30).move_to([-1.3, -2.55, 0])
        self.play(FadeIn(bs, scale=1.2), run_time=0.4)
        puls(bs, 0.04, 0.8)
        self.bis_wort(2, "Bereitschaftslampe")
        self.play(FadeIn(lampe), FadeIn(l_hof), FadeIn(l_lbl), run_time=0.4)
        self.bis_wort(2, "danach")
        u.clear_updaters()
        u.set_value(330)
        self.remove(lad)
        self.play(lampe.animate.set_fill(GRUEN), l_hof.animate.set_fill(opacity=0.35), run_time=0.3)
        flimmern(l_hof, 0.2, 0.45, 1.2, stroke=False, fill=True)
        puls(an[0], 0.03, 0.8)
        # Satz 3: abdrücken, Entladung in 1/1000 s über die Blitzröhre
        self.bis_wort(3, "Drückst")
        alle_updater_weg(bs)
        self.play(w.animate.set_value(0.0), FadeOut(bs), run_time=0.3)
        self.bis_wort(3, "entlädt")
        l_hof.clear_updaters()
        ent = Fluss([[xe, 0.98, 0], [xe, yp, 0], [xr, yp, 0], rr.oben], n=10, tempo=9.0, farbe=GELB, radius=0.08)
        self.add(ent)
        stra = strahlen(rr.get_center(), 0.9, 2.2, 12, farbe=WEISS, sw=5)
        self.add(stra)
        self.play(u.animate.set_value(0), UpdateFromAlphaFunc(rr.kern, glanz_kurve),
                  UpdateFromAlphaFunc(rr.hof, lambda m, a: glanz_kurve(m, a, 0.6)), FadeOut(stra, scale=1.4),
                  self.weiss(0.7, 0.8), lampe.animate.set_fill(GRAU), l_hof.animate.set_fill(opacity=0),
                  run_time=0.8, rate_func=rush_from)
        self.remove(ent)
        self.bis_wort(3, "tausendstel")
        b1 = badge("1/1000 s", GELB, NAVY, 40).move_to([5.5, 2.55, 0])
        self.play(FadeIn(b1, scale=1.3), run_time=0.35)
        puls(b1, 0.05, 0.8)
        self.bis_wort(3, "Blitzröhre")
        self.play(Indicate(r_lbl, color=GELB), w.animate.set_value(0.55), run_time=0.6)
        # Satz 4: Energie 6,5 J
        self.bis_wort(4, "Energie")
        x_re = 6.8
        fw = MT("½ · 120 µF · (330 V)²", 32, WEISS, BOLD)
        ew = ergebnis("W ≈ 6,5 J", 38)
        ew.move_to([0, -2.52, 0]).shift(RIGHT * (x_re - ew.get_right()[0]))
        fw.next_to(ew, LEFT, 0.3)
        self.play(FadeIn(fw, shift=UP * 0.15), run_time=0.45)
        schweben(fw, 0.04, 0.5)
        self.bis_wort(4, "sechseinhalb")
        self.play(FadeIn(ew, scale=1.2), run_time=0.4)
        puls(ew, 0.04, 0.8)
        # Satz 5: auf einmal, über 6 kW
        self.bis_wort(5, "einmal")
        fp = MT("6,5 J : 1/1000 s", 32, WEISS, BOLD)
        ep = ergebnis("P: über 6 kW", 38)
        ep.move_to([0, -3.45, 0]).shift(RIGHT * (x_re - ep.get_right()[0]))
        fp.next_to(ep, LEFT, 0.3)
        self.play(FadeIn(fp, shift=UP * 0.15), run_time=0.45)
        schweben(fp, 0.04, 0.5, phase=0.4)
        self.bis_wort(5, "sechs")
        self.play(FadeIn(ep, scale=1.2), run_time=0.4)
        puls(ep, 0.04, 0.8, phase=0.3)
        # Satz 6/7: Luftkessel
        self.bis_wort(6, "Luftkessel")
        alle_updater_weg(fw, fp)
        self.play(FadeOut(fw), FadeOut(fp), run_time=0.3)
        ks = kessel([-5.9, -3.0, 0], 1.0)
        zm = ks.uhr.get_center()
        zw = ValueTracker(-2.4)
        zeiger = always_redraw(lambda: Line(zm, zm + 0.19 * np.array([np.cos(zw.get_value()), np.sin(zw.get_value()), 0]),
                                            stroke_color=ROT_HELL, stroke_width=4))
        self.play(FadeIn(ks, shift=UP * 0.2), run_time=0.4)
        self.add(zeiger)
        schweben(ks, 0.03, 0.4)
        self.bis_wort(7, "füllt")
        bfl = badge("füllt langsam", CYAN, NAVY, 30).move_to([-2.5, -2.58, 0])
        self.play(FadeIn(bfl, scale=1.2), run_time=0.35)
        puls(bfl, 0.04, 0.8)
        self.play(zw.animate.set_value(-0.6), run_time=self.rt(1.8, 7, wort="Öffnen"), rate_func=linear)
        self.bis_wort(7, "zischt")
        zisch = VGroup(*[Line(ks.ventil.get_right() + P(0.1, 0.12 * k), ks.ventil.get_right() + P(0.9, 0.3 * k))
                         for k in (-1, 0, 1)]).set_stroke(WEISS, 5)
        bz = badge("zischt auf einmal raus", ROT_HELL, WEISS, 30).move_to([-2.5, -3.45, 0])
        self.add(zisch)
        self.play(zw.animate.set_value(-2.4), FadeOut(zisch, shift=RIGHT * 0.4), FadeIn(bz, scale=1.2), run_time=0.45)
        puls(bz, 0.04, 0.8)
        # Ausblenden, danach folgt im Final «Zusammengefasst»
        self.warte_bis(self.t_satz(7, 1.0) + 0.2)
        alt = Group(*[m for m in self.mobjects if m is not self.hg and not isinstance(m, ValueTracker)])
        for m in alt.get_family():
            m.clear_updaters()
        self.play(FadeOut(alt), run_time=self.rt(0.45, 8, minimum=0.3))
        self.aufraeumen()
        self.ende()


def anzeige_v(mitte, wert, b=1.8, h=1.0):
    """Spannungsanzeige mit + / − an den Buchsen (Buchsen unten)."""
    k = RoundedRectangle(width=b, height=h, corner_radius=0.16, stroke_color=WEISS, stroke_width=4,
                         fill_color=NAVY2, fill_opacity=1).move_to(mitte)
    zahl = always_redraw(lambda: T(f"{wert.get_value():.0f} V", 48, GELB, HEAVY).move_to(k.get_center() + UP * 0.05))
    plus = np.array(mitte) + P(-0.45, -h / 2 - 0.35)
    minus = np.array(mitte) + P(0.45, -h / 2 - 0.35)
    buchsen = VGroup(Circle(0.1, stroke_color=ROT_HELL, stroke_width=4).move_to(plus),
                     Circle(0.1, stroke_color=WEISS, stroke_width=4).move_to(minus))
    g = VGroup(k, zahl, buchsen, polung(plus + P(0.25, -0.02), minus + P(0.25, -0.02), WEISS, 22))
    g.plus, g.minus = plus, minus
    return g
