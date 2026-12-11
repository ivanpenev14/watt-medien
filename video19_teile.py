"""Watt?! Video 19 (Schutzleiter): gemeinsame Bausteine fuer Hauptvideo und Shorts.
Waschmaschine, Hund, Sicherungskasten, Schaltbild (Netz, Sicherung, Metallgehaeuse, Adern L/N/PE, Koerper als Widerstand),
Stecker CH/Schuko/Euro, Schutzklassen-Zeichen. Stil wie V18 (karte, badge, ergebnis, countdown).
Bildregel: kein Mensch, keine Hand; der Koerper ist ein Widerstand. DACH-neutral: Schutzkontakt, T12 und Schuko."""
import sys
from pathlib import Path
sys.path.insert(0, "/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad/kanal/werkzeuge")
from watt_manim import *  # noqa: F401,F403

setze_sprechtext(Path(__file__).with_name("video19_sprechtext.txt"))

ORANGE = "#FF8A3D"
ROT_HELL = "#F2545B"
WASSER = "#4FC3E0"
GRUEN = "#5FCB6E"
METALL = "#C3CDD8"
METALL_D = "#8A97A5"
KUPFER = "#D9823B"
BRAUN = "#B5773C"
BLAU = "#4F7BE0"
FELL = "#C98F52"
FELL_D = "#7A4E22"
BLECH = "#DDE4EB"
UMRISS = "#0B1622"


# --- Standardbausteine (V13/V14/V18) -----------------------------------------------------------------
# --- Standardbausteine (V13/V14) ---------------------------------------------------------------------
def karte(inhalt, farbe=GELB, pad=0.35):
    r = RoundedRectangle(width=inhalt.width + 2 * pad, height=inhalt.height + 2 * pad, corner_radius=0.18,
                         stroke_color=farbe, stroke_width=4, fill_color=NAVY2, fill_opacity=1).move_to(inhalt)
    return VGroup(r, inhalt)


def badge(text, farbe=GELB, textfarbe=NAVY, size=40, markup=False):
    t = MT(text, size, textfarbe, HEAVY) if markup else T(text, size, textfarbe, HEAVY)
    return VGroup(RoundedRectangle(width=t.width + 0.5, height=t.height + 0.35, corner_radius=0.25, stroke_width=0,
                                   fill_color=farbe, fill_opacity=1), t)


def ergebnis(text, size=60, markup=False):
    t = MT(text, size, NAVY, HEAVY) if markup else T(text, size, NAVY, HEAVY)
    return VGroup(RoundedRectangle(width=t.width + 0.6, height=t.height + 0.45, corner_radius=0.2, stroke_width=0,
                                   fill_color=GELB, fill_opacity=1), t)


def aufleuchten(mob, farbe=GELB, breite=8):
    return mob.animate(rate_func=there_and_back).set_stroke(farbe, breite)


def alle_updater_weg(*mobs):
    for m in mobs:
        for f in m.get_family():
            f.clear_updaters()


def hud_teile(scene):
    return [m for m in scene.mobjects if getattr(m, "_hud_w", None)]


def kreuz(mitte, g=0.25, farbe=ROT_HELL, sw=7):
    return VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(farbe, sw).scale(g).move_to(mitte)


def polung(plus, minus, farbe=WEISS, size=24):
    """Plus- und Minuszeichen an zwei Punkten (Ivan 23.11.: Polung an jeder Gleichspannungsquelle und jedem Messgerät)."""
    return VGroup(T("+", size, farbe, HEAVY).move_to(plus), T("−", size, farbe, HEAVY).move_to(minus))


def alles_weg(scene, run_time=0.5):
    """Alles ausser Sternenstaub und HUD ausblenden (Updater vorher weg)."""
    alt = Group(*[m for m in scene.mobjects if m is not scene.hg and not getattr(m, "_hud_w", None)
                  and not isinstance(m, ValueTracker)])
    for m in alt.get_family():
        m.clear_updaters()
    scene.play(FadeOut(alt, shift=UP * 0.3), run_time=run_time)
    scene.aufraeumen(*hud_teile(scene))


def countdown(scene, mitte, t_ende):
    """Denkpause: Ring läuft ab bis t_ende (Muster Video 12/E2, einheitlich seit 9.11.)."""
    rest = ValueTracker(1.0)
    rm = np.array(mitte, dtype=float)
    spur = Circle(radius=0.6, stroke_color=GELB, stroke_width=7, stroke_opacity=0.18).move_to(rm)
    bogen = always_redraw(lambda: Arc(radius=0.6, start_angle=PI / 2 - TAU * (1 - rest.get_value()),
                                      angle=-TAU * max(0.001, rest.get_value()), arc_center=rm,
                                      stroke_color=GELB, stroke_width=7))
    pause = VGroup(Rectangle(width=0.14, height=0.45), Rectangle(width=0.14, height=0.45).shift(RIGHT * 0.28)
                   ).set_style(fill_color=WEISS, fill_opacity=1, stroke_width=0).move_to(rm)
    scene.add(spur, bogen)
    scene.play(FadeIn(pause, scale=1.4), run_time=0.4)
    puls(pause, 0.08, 1.0)
    scene.play(rest.animate.set_value(0.0), run_time=max(0.5, t_ende - scene.jetzt() - 0.1), rate_func=linear)
    bogen.clear_updaters()
    pause.clear_updaters()
    scene.play(FadeOut(pause), FadeOut(bogen), FadeOut(spur), run_time=0.3)


def leitung(a, b, farbe, hang=0.6, sw=5):
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    return CubicBezier(a, a + DOWN * hang, b + DOWN * hang, b, stroke_color=farbe, stroke_width=sw)


def P(x, y):
    return np.array([x, y, 0], dtype=float)



class Zzz(VGroup):
    """Schlaf-Zeichen: kleine z steigen vom Kopf auf und verblassen."""

    def __init__(self, quelle, s=1.0, n=3):
        super().__init__()
        self.q = np.array(quelle, dtype=float)
        self.s = s
        self.teile = []
        for i in range(n):
            t = T("z", int(26 * s), WEISS, HEAVY).move_to(self.q)
            t._alter = i * 0.9
            self.teile.append(t)
            self.add(t)
        self.add_updater(lambda m, dt: m._schritt(dt))

    def _schritt(self, dt):
        for t in self.teile:
            t._alter += dt
            if t._alter > 2.7:
                t._alter = 0.0
            a = t._alter
            t.move_to(self.q + P(0.25 * self.s * a, 0.45 * self.s * a))
            t.set_opacity(max(0.0, 0.9 * (1 - a / 2.7)) if a > 0.05 else 0)
            t.scale_to_fit_height(max(0.01, (0.16 + 0.1 * a) * self.s))



# --- Adern -------------------------------------------------------------------------------------------
def zug(pts, farbe, sw=6):
    return VMobject(stroke_color=farbe, stroke_width=sw).set_points_as_corners([np.array(p, dtype=float) for p in pts])


def pe_zug(pts, sw=6):
    """Gruen-gelbe Ader als Polygonzug: gruene Linie, gelbe Striche darueber. g[0] gruen, g[1] gelb."""
    pts = [np.array(p, dtype=float) for p in pts]
    lang = sum(np.linalg.norm(b - a) for a, b in zip(pts[:-1], pts[1:]))
    gr = VMobject(stroke_color=GRUEN, stroke_width=sw).set_points_as_corners(pts)
    ge = DashedVMobject(VMobject(stroke_color=GELB, stroke_width=sw).set_points_as_corners(pts),
                        num_dashes=max(3, int(lang / 0.36)), dashed_ratio=0.5)
    g = VGroup(gr, ge)
    g.pts = pts
    return g


def funke(mitte, s=1.0, farbe=GELB):
    """Kleiner Funkenstern (8 Strahlen), flimmert separat."""
    m = np.array(mitte, dtype=float)
    return VGroup(*[Line(m + 0.08 * s * np.array([np.cos(a), np.sin(a), 0]), m + (0.3 if i % 2 == 0 else 0.2) * s * np.array([np.cos(a), np.sin(a), 0]),
                         stroke_color=farbe, stroke_width=5) for i, a in enumerate(np.linspace(0, TAU, 8, endpoint=False))])


# --- Waschmaschine, Hund, Sicherungskasten -----------------------------------------------------------
def waschmaschine(mitte, s=1.0):
    """Frontlader von vorn. g.gehaeuse, g.tuer, g.glas, g.wirbel (dreht mit g.v), g.ziffern, g.anzeige, g.m, g.s,
    g.rechts / g.links / g.oben / g.unten = Kantenmitten des Gehaeuses."""
    m = np.array(mitte, dtype=float)
    geh = RoundedRectangle(width=2.6 * s, height=3.2 * s, corner_radius=0.16 * s, stroke_color=METALL_D, stroke_width=5,
                           fill_color=BLECH, fill_opacity=1).move_to(m)
    blende = RoundedRectangle(width=2.4 * s, height=0.5 * s, corner_radius=0.1 * s, stroke_color=METALL_D, stroke_width=3,
                              fill_color=METALL, fill_opacity=1).move_to(m + P(0, 1.22 * s))
    knopf = Circle(0.16 * s, stroke_color=METALL_D, stroke_width=3, fill_color=WEISS, fill_opacity=1).move_to(m + P(-0.8 * s, 1.22 * s))
    strich = Line(knopf.get_center(), knopf.get_center() + P(0.09 * s, 0.11 * s), stroke_color=METALL_D, stroke_width=3)
    anzeige = RoundedRectangle(width=0.8 * s, height=0.3 * s, corner_radius=0.05 * s, stroke_width=0, fill_color=UMRISS,
                               fill_opacity=1).move_to(m + P(0.6 * s, 1.22 * s))
    ziffern = T("40°", 20 * s, CYAN, HEAVY).move_to(anzeige)
    tm = m + P(0, -0.3 * s)
    tuer = Circle(0.95 * s, stroke_color=METALL_D, stroke_width=5, fill_color="#B4C0CC", fill_opacity=1).move_to(tm)
    glas = Circle(0.7 * s, stroke_color="#5B6B7D", stroke_width=4, fill_color="#16364F", fill_opacity=1).move_to(tm)
    wirbel = VGroup(*[Arc(radius=0.42 * s, start_angle=a, angle=1.5, arc_center=tm, stroke_color=WASSER, stroke_width=7 * s)
                      for a in (0, TAU / 3, 2 * TAU / 3)],
                    *[Arc(radius=0.2 * s, start_angle=a + 0.8, angle=1.2, arc_center=tm, stroke_color=WEISS, stroke_width=4 * s,
                          stroke_opacity=0.7) for a in (0, TAU / 2)])
    griff = RoundedRectangle(width=0.14 * s, height=0.5 * s, corner_radius=0.05 * s, stroke_width=0, fill_color=METALL_D,
                             fill_opacity=1).move_to(tm + P(0.82 * s, 0))
    fuesse = VGroup(*[Rectangle(width=0.3 * s, height=0.12 * s, stroke_width=0, fill_color="#2A3644", fill_opacity=1
                                ).move_to(m + P(x * s, -1.66 * s)) for x in (-0.95, 0.95)])
    g = VGroup(fuesse, geh, blende, knopf, strich, anzeige, ziffern, tuer, glas, wirbel, griff)
    g.gehaeuse, g.tuer, g.glas, g.wirbel, g.ziffern, g.anzeige, g.m, g.s, g.tm = geh, tuer, glas, wirbel, ziffern, anzeige, m, s, tm
    g.rechts, g.links, g.oben, g.unten = m + P(1.3 * s, 0), m + P(-1.3 * s, 0), m + P(0, 1.6 * s), m + P(0, -1.72 * s)
    g.v = 1.0
    wirbel.add_updater(lambda w, dt: w.rotate(-dt * g.v * TAU * 0.55, about_point=g.glas.get_center()))
    return g


def hund(mitte, s=1.0, blick=1):
    """Schlafender Hund, zusammengerollt, von der Seite; Kopf liegt in Richtung blick auf den Pfoten.
    g.kopf, g.koerper, g.m, g.zzz (Schlafzeichen, separat hinzufuegen)."""
    m = np.array(mitte, dtype=float)
    b = blick
    koerper = Ellipse(width=2.5 * s, height=1.15 * s, stroke_color=FELL_D, stroke_width=4, fill_color=FELL, fill_opacity=1).move_to(m)
    fleck = Ellipse(width=0.9 * s, height=0.5 * s, stroke_width=0, fill_color=FELL_D, fill_opacity=0.55).move_to(m + P(-b * 0.35 * s, 0.22 * s))
    sx = -b
    schwanz = CubicBezier(m + P(sx * 1.1 * s, 0.0), m + P(sx * 1.75 * s, -0.1 * s), m + P(sx * 1.5 * s, -0.7 * s),
                          m + P(sx * 0.5 * s, -0.55 * s), stroke_color=FELL_D, stroke_width=11 * s)
    schwanz2 = CubicBezier(m + P(sx * 1.1 * s, 0.0), m + P(sx * 1.75 * s, -0.1 * s), m + P(sx * 1.5 * s, -0.7 * s),
                           m + P(sx * 0.5 * s, -0.55 * s), stroke_color=FELL, stroke_width=6 * s)
    kx = b * 1.0 * s
    km = m + P(kx, -0.12 * s)
    pfoten = VGroup(Ellipse(width=0.6 * s, height=0.24 * s, stroke_color=FELL_D, stroke_width=3, fill_color=FELL, fill_opacity=1
                            ).move_to(m + P(kx + b * 0.45 * s, -0.5 * s)),
                    Ellipse(width=0.6 * s, height=0.24 * s, stroke_color=FELL_D, stroke_width=3, fill_color=FELL, fill_opacity=1
                            ).move_to(m + P(kx - b * 0.15 * s, -0.52 * s)))
    kopf = Ellipse(width=0.98 * s, height=0.84 * s, stroke_color=FELL_D, stroke_width=4, fill_color=FELL, fill_opacity=1).move_to(km)
    schnauze = Ellipse(width=0.62 * s, height=0.42 * s, stroke_color=FELL_D, stroke_width=3, fill_color="#E9C79A", fill_opacity=1
                       ).move_to(km + P(b * 0.4 * s, -0.16 * s))
    nase = Ellipse(width=0.18 * s, height=0.14 * s, stroke_width=0, fill_color=UMRISS, fill_opacity=1).move_to(km + P(b * 0.66 * s, -0.1 * s))
    auge = Arc(radius=0.1 * s, start_angle=PI * 1.15, angle=PI * 0.7, arc_center=km + P(b * 0.12 * s, 0.14 * s),
               stroke_color=UMRISS, stroke_width=3)
    ohr = Ellipse(width=0.38 * s, height=0.72 * s, stroke_color=UMRISS, stroke_width=2, fill_color=FELL_D, fill_opacity=1
                  ).rotate(b * 0.3).move_to(km + P(-b * 0.3 * s, 0.02 * s))
    halsband = Line(km + P(-b * 0.52 * s, 0.32 * s), km + P(-b * 0.42 * s, -0.36 * s), stroke_color=ROT_HELL, stroke_width=7 * s)
    g = VGroup(schwanz, schwanz2, koerper, fleck, pfoten, halsband, kopf, schnauze, nase, auge, ohr)
    g.kopf, g.koerper, g.m, g.s = kopf, koerper, m, s
    g.zzz = Zzz(km + P(b * 0.1 * s, 0.6 * s), s)
    return g


def sicherungskasten(mitte, s=1.0, n=4):
    """Kleiner Verteiler mit n Sicherungsautomaten; g.hebel[i] = Hebel (oben gruen = ein)."""
    m = np.array(mitte, dtype=float)
    kasten = RoundedRectangle(width=(0.44 * n + 0.5) * s, height=1.55 * s, corner_radius=0.1 * s, stroke_color=METALL_D,
                              stroke_width=4, fill_color="#22303F", fill_opacity=1).move_to(m)
    g = VGroup(kasten)
    g.hebel = []
    for i in range(n):
        x = (i - (n - 1) / 2) * 0.44 * s
        a = RoundedRectangle(width=0.36 * s, height=1.0 * s, corner_radius=0.04 * s, stroke_color=UMRISS, stroke_width=2,
                             fill_color="#E6EDF3", fill_opacity=1).move_to(m + P(x, 0))
        nut = RoundedRectangle(width=0.2 * s, height=0.62 * s, corner_radius=0.03 * s, stroke_width=0, fill_color="#9FB0C0",
                               fill_opacity=1).move_to(m + P(x, 0.02 * s))
        h = RoundedRectangle(width=0.18 * s, height=0.26 * s, corner_radius=0.03 * s, stroke_width=0, fill_color=GRUEN,
                             fill_opacity=1).move_to(m + P(x, 0.2 * s))
        g.add(a, nut, h)
        g.hebel.append(h)
    g.m, g.s = m, s
    return g


def hebel_aus(kasten, i):
    return kasten.hebel[i].animate.shift(DOWN * 0.36 * kasten.s).set_fill(ROT_HELL)


# --- Schaltbild: Netz links, Sicherung, Metallgehaeuse rechts -----------------------------------------
class Schaltbild:
    """Feste Koordinaten des Schaltbilds. Teile einzeln einblenden; Wege (Listen von Punkten) fuer Fluss()."""
    yL, yN, yPE, yB = 1.5, 0.3, -1.2, -2.75
    xq = -5.35           # rechte Kante des Netz-Kastens
    xs = -3.7            # Sicherung
    xg0, xg1 = 0.7, 4.1  # Gehaeuse links/rechts
    yg0, yg1 = -2.3, 2.2
    xl = 2.4             # Last
    xk = 5.0             # Koerper

    def __init__(self):
        c = self
        box = RoundedRectangle(width=1.5, height=3.5, corner_radius=0.12, stroke_color=GRAU, stroke_width=4, fill_color=NAVY2,
                               fill_opacity=1).move_to([-6.1, 0.15, 0])
        quelle = Circle(0.36, stroke_color=WEISS, stroke_width=4).move_to([-6.3, 0.9, 0])
        welle = FunctionGraph(lambda x: 0.13 * np.sin(TAU * x / 0.44), x_range=[-0.22, 0.22], stroke_color=WEISS, stroke_width=4).move_to(quelle)
        qd = VGroup(Line([-6.3, 1.26, 0], [-6.3, c.yL, 0]), Line([-6.3, c.yL, 0], [c.xq, c.yL, 0]),
                    Line([-6.3, 0.54, 0], [-6.3, c.yN, 0]), Line([-6.3, c.yN, 0], [c.xq, c.yN, 0])).set_stroke(WEISS, 3)
        self.netz = VGroup(box, qd, quelle, welle)
        self.netz_name = VGroup(T("Netz", 26, WEISS, BOLD), T("230 V", 26, GELB, HEAVY)).arrange(DOWN, buff=0.08).move_to([-6.1, 2.45, 0])
        # Verbindung N–PE im Netz und Erdung
        self.bruecke = VGroup(Line([-5.75, c.yN, 0], [-5.75, c.yPE, 0]), Line([-5.75, c.yPE, 0], [c.xq, c.yPE, 0])).set_stroke(GRUEN, 4)
        self.bruecke_punkt = Dot([-5.75, c.yN, 0], radius=0.07, color=GRUEN)
        self.erdung = VGroup(Line([-6.1, -1.6, 0], [-6.1, c.yB, 0], stroke_color=GRUEN, stroke_width=4),
                             Line([-6.1, c.yPE, 0], [-5.75, c.yPE, 0], stroke_color=GRUEN, stroke_width=4),
                             Line([-6.1, c.yPE, 0], [-6.1, -1.6, 0], stroke_color=GRUEN, stroke_width=4))
        # Boden / Erde
        strich = Line([-7.2, c.yB, 0], [7.2, c.yB, 0], stroke_color=GRAU, stroke_width=4)
        schraff = VGroup(*[Line([x, c.yB, 0], [x - 0.22, c.yB - 0.25, 0], stroke_color=GRAU, stroke_width=2, stroke_opacity=0.7)
                           for x in np.arange(-6.9, 7.2, 0.45)])
        self.boden = VGroup(strich, schraff)
        self.boden_name = T("Erde", 22, GRAU, BOLD).move_to([-3.4, c.yB - 0.5, 0])
        # Sicherung
        koerper = RoundedRectangle(width=0.9, height=0.86, corner_radius=0.07, stroke_color=UMRISS, stroke_width=3, fill_color="#E6EDF3",
                                   fill_opacity=1).move_to([c.xs, c.yL, 0])
        nut = RoundedRectangle(width=0.3, height=0.62, corner_radius=0.04, stroke_width=0, fill_color="#9FB0C0", fill_opacity=1).move_to([c.xs, c.yL, 0])
        self.hebel = RoundedRectangle(width=0.26, height=0.28, corner_radius=0.04, stroke_width=0, fill_color=GRUEN, fill_opacity=1
                                      ).move_to([c.xs, c.yL + 0.15, 0])
        self.sicherung = VGroup(koerper, nut, self.hebel)
        self.sicherung_name = T("Sicherung", 22, WEISS, BOLD).move_to([c.xs, c.yL + 0.72, 0])
        # kleine Trommel im Gehaeuse (dreht, solange self.v > 0)
        tm = np.array([3.25, -1.0, 0.0])
        tr = Circle(0.5, stroke_color=METALL_D, stroke_width=4, fill_color="#16364F", fill_opacity=1).move_to(tm)
        tw = VGroup(*[Arc(radius=0.3, start_angle=a, angle=1.5, arc_center=tm, stroke_color=WASSER, stroke_width=6) for a in (0, TAU / 3, 2 * TAU / 3)])
        self.v = 1.0
        tw.add_updater(lambda w, dt: w.rotate(-dt * self.v * TAU * 0.55, about_point=tm))
        self.trommel = VGroup(tr, tw)
        # Gehaeuse, Fuesse, Last
        self.gehaeuse = RoundedRectangle(width=c.xg1 - c.xg0, height=c.yg1 - c.yg0, corner_radius=0.14, stroke_color=METALL, stroke_width=7,
                                         fill_color="#102438", fill_opacity=1).move_to([(c.xg0 + c.xg1) / 2, (c.yg0 + c.yg1) / 2, 0])
        self.gehaeuse_name = T("Metallgehäuse", 22, METALL, BOLD).move_to([2.4, c.yg0 + 0.35, 0])
        self.fuesse = VGroup(*[Rectangle(width=0.5, height=c.yg0 - c.yB - 0.04, stroke_width=0, fill_color="#2A3644", fill_opacity=1
                                         ).move_to([x, (c.yg0 + c.yB) / 2 - 0.02, 0]) for x in (1.3, 3.5)])
        self.last = widerstand([c.xl, 0.9, 0], 0.8, 0.42)
        self.last_draht = VGroup(Line([c.xl, c.yL, 0], [c.xl, 1.3, 0], stroke_color=BRAUN, stroke_width=6),
                                 Line([c.xl, 0.5, 0], [c.xl, c.yN, 0], stroke_color=BLAU, stroke_width=6))
        self.last_name = T("Motor", 20, WEISS, BOLD).move_to([c.xl - 0.75, 0.9, 0])
        # Adern
        self.L1 = zug([[c.xq, c.yL, 0], [c.xs - 0.45, c.yL, 0]], BRAUN)
        self.L2 = zug([[c.xs + 0.45, c.yL, 0], [c.xl, c.yL, 0]], BRAUN)
        self.N = zug([[c.xl, c.yN, 0], [c.xq, c.yN, 0]], BLAU)
        self.PE = pe_zug([[c.xq, c.yPE, 0], [c.xg0, c.yPE, 0]])
        self.PE_punkt = Dot([c.xg0, c.yPE, 0], radius=0.1, color=GRUEN)
        self.nL = T("L", 24, BRAUN, HEAVY).move_to([c.xq + 0.3, c.yL + 0.3, 0])
        self.nN = T("N", 24, BLAU, HEAVY).move_to([c.xq + 0.3, c.yN + 0.3, 0])
        self.nPE = T("PE", 24, GRUEN, HEAVY).move_to([c.xq + 0.36, c.yPE + 0.3, 0])
        # Fehlerdraht (lose -> an der Wand)
        self.f_a = np.array([3.1, c.yL, 0.0])
        self.f_lose = np.array([3.55, 1.95, 0.0])
        self.f_wand = np.array([c.xg1 - 0.04, 1.05, 0.0])
        self.f_zuleitung = zug([[c.xl, c.yL, 0], self.f_a], BRAUN)
        # Koerper als Widerstand
        self.koerper_draht = VGroup(zug([[c.xg1, -0.3, 0], [c.xk, -0.3, 0], [c.xk, -1.0, 0]], ROT_HELL, 5),
                                    zug([[c.xk, -1.9, 0], [c.xk, c.yB, 0]], ROT_HELL, 5))
        self.koerper_r = widerstand([c.xk, -1.45, 0], 0.9, 0.44).set_stroke(ROT_HELL, 5)
        self.koerper_name = VGroup(T("Körper", 24, ROT_HELL, HEAVY), T("≈ 1000 Ω", 24, WEISS, BOLD)).arrange(DOWN, buff=0.1, aligned_edge=LEFT
                                                                                                             ).move_to([c.xk + 1.05, -1.45, 0])

    def hebel_aus(self):
        return self.hebel.animate.shift(DOWN * 0.3).set_fill(ROT_HELL)

    def fehlerdraht(self, t=1.0):
        """Fehlerdraht bei t=0 lose, bei t=1 an der Gehaeusewand."""
        tip = self.f_lose + t * (self.f_wand - self.f_lose)
        return zug([self.f_a, tip], BRAUN)

    # Wege fuer Fluss()
    def weg_betrieb(self):
        c = self
        return [[c.xq, c.yL, 0], [c.xl, c.yL, 0], [c.xl, c.yN, 0], [c.xq, c.yN, 0]]

    def weg_koerper(self):
        c = self
        return [[c.xq, c.yL, 0], self.f_a, self.f_wand, [c.xg1, -0.3, 0], [c.xk, -0.3, 0], [c.xk, c.yB, 0], [-6.1, c.yB, 0], [-6.1, c.yPE, 0]]

    def weg_pe(self):
        c = self
        return [[c.xq, c.yL, 0], self.f_a, self.f_wand, [c.xg1, c.yg0, 0], [c.xg0, c.yg0, 0], [c.xg0, c.yPE, 0], [c.xq, c.yPE, 0],
                [-5.75, c.yPE, 0], [-5.75, c.yN, 0]]


# --- Stecker und Zeichen ------------------------------------------------------------------------------
def pe_fleck(mitte, r):
    """Gruen-gelber Kontakt (gruener Kreis, gelber Kern)."""
    return VGroup(Circle(r, stroke_width=0, fill_color=GRUEN, fill_opacity=1), Circle(r * 0.5, stroke_width=0, fill_color=GELB, fill_opacity=1)).move_to(mitte)


def stecker_ch(s=1.0):
    """Schweizer Stecker (Typ 12) von vorn: sechseckige Platte, zwei Stifte, der dritte in der Mitte leicht versetzt. g.pe"""
    sechs = Polygon(*[P(x * s, y * s) for x, y in ((-0.42, 0.62), (0.42, 0.62), (0.85, 0), (0.42, -0.62), (-0.42, -0.62), (-0.85, 0))],
                    stroke_color=WEISS, stroke_width=4, fill_color=NAVY2, fill_opacity=1)
    stifte = VGroup(*[Circle(0.13 * s, stroke_color=UMRISS, stroke_width=2, fill_color=METALL, fill_opacity=1).move_to(P(x * s, 0.1 * s)) for x in (-0.42, 0.42)])
    pe = pe_fleck(P(0, -0.16 * s), 0.14 * s)
    g = VGroup(sechs, stifte, pe)
    g.pe = pe
    return g


def stecker_schuko(s=1.0):
    """Schukostecker von vorn: runde Platte, zwei Stifte, Schutzkontakt-Buegel oben und unten am Rand. g.pe"""
    platte = Circle(0.85 * s, stroke_color=WEISS, stroke_width=4, fill_color=NAVY2, fill_opacity=1)
    stifte = VGroup(*[Circle(0.14 * s, stroke_color=UMRISS, stroke_width=2, fill_color=METALL, fill_opacity=1).move_to(P(x * s, 0)) for x in (-0.36, 0.36)])
    pe = VGroup(*[VGroup(RoundedRectangle(width=0.34 * s, height=0.2 * s, corner_radius=0.05 * s, stroke_width=0, fill_color=GRUEN, fill_opacity=1),
                         RoundedRectangle(width=0.17 * s, height=0.1 * s, corner_radius=0.03 * s, stroke_width=0, fill_color=GELB, fill_opacity=1)
                         ).move_to(P(0, y * s)) for y in (0.74, -0.74)])
    g = VGroup(platte, stifte, pe)
    g.pe = pe
    return g


def stecker_euro(s=1.0):
    """Flacher Eurostecker von vorn: schmale Platte, zwei Stifte, kein Schutzkontakt."""
    platte = Polygon(*[P(x * s, y * s) for x, y in ((-0.55, 0.26), (0.55, 0.26), (0.8, 0), (0.55, -0.26), (-0.55, -0.26), (-0.8, 0))],
                     stroke_color=WEISS, stroke_width=4, fill_color=NAVY2, fill_opacity=1)
    stifte = VGroup(*[Circle(0.1 * s, stroke_color=UMRISS, stroke_width=2, fill_color=METALL, fill_opacity=1).move_to(P(x * s, 0)) for x in (-0.38, 0.38)])
    return VGroup(platte, stifte)


def zeichen_sk1(s=1.0, farbe=WEISS):
    """Schutzklasse I: Erdungszeichen im Kreis."""
    k = Circle(0.5 * s, stroke_color=farbe, stroke_width=5)
    e = VGroup(Line(P(0, 0.3 * s), P(0, 0.02 * s)), Line(P(-0.28 * s, 0.02 * s), P(0.28 * s, 0.02 * s)),
               Line(P(-0.18 * s, -0.12 * s), P(0.18 * s, -0.12 * s)), Line(P(-0.08 * s, -0.26 * s), P(0.08 * s, -0.26 * s))).set_stroke(farbe, 5)
    return VGroup(k, e)


def zeichen_sk2(s=1.0, farbe=WEISS):
    """Schutzklasse II: zwei Quadrate ineinander."""
    return VGroup(Square(1.0 * s, stroke_color=farbe, stroke_width=5), Square(0.56 * s, stroke_color=farbe, stroke_width=5))


def zeichen_sk3(s=1.0, farbe=WEISS):
    """Schutzklasse III: Raute mit III."""
    r = Square(0.78 * s, stroke_color=farbe, stroke_width=5).rotate(PI / 4)
    return VGroup(r, T("III", 26 * s, farbe, HEAVY))


def foehn(mitte, s=1.0, farbe="#E06A8C"):
    """Foehn von der Seite: runder Koerper, Duese nach links, Griff nach unten."""
    m = np.array(mitte, dtype=float)
    duese = Polygon(m + P(-0.2 * s, 0.42 * s), m + P(-1.25 * s, 0.3 * s), m + P(-1.25 * s, -0.3 * s), m + P(-0.2 * s, -0.42 * s),
                    stroke_color=UMRISS, stroke_width=4, fill_color=farbe, fill_opacity=1)
    kopf = Circle(0.62 * s, stroke_color=UMRISS, stroke_width=4, fill_color=farbe, fill_opacity=1).move_to(m)
    gitter = Circle(0.3 * s, stroke_color=UMRISS, stroke_width=3, fill_color="#3A2A35", fill_opacity=1).move_to(m)
    griff = Polygon(m + P(-0.1 * s, -0.5 * s), m + P(0.38 * s, -0.45 * s), m + P(0.55 * s, -1.6 * s), m + P(0.1 * s, -1.65 * s),
                    stroke_color=UMRISS, stroke_width=4, fill_color=farbe, fill_opacity=1)
    taste = RoundedRectangle(width=0.14 * s, height=0.32 * s, corner_radius=0.04 * s, stroke_width=0, fill_color=WEISS, fill_opacity=0.9).move_to(m + P(0.14 * s, -0.95 * s))
    g = VGroup(griff, duese, kopf, gitter, taste)
    g.m, g.s, g.kabel = m, s, m + P(0.32 * s, -1.62 * s)
    return g


def gluehlampe(mitte, s=1.0):
    m = np.array(mitte, dtype=float)
    kolben = Circle(0.4 * s, stroke_color=WEISS, stroke_width=4, fill_color=GELB, fill_opacity=0.85).move_to(m)
    sockel = RoundedRectangle(width=0.36 * s, height=0.3 * s, corner_radius=0.05 * s, stroke_color=UMRISS, stroke_width=2, fill_color=METALL_D,
                              fill_opacity=1).move_to(m + P(0, -0.5 * s))
    return VGroup(sockel, kolben)


def trafo_icon(s=1.0):
    """Transformator: Eisenkern, links und rechts eine Wicklung (fuer die Abspann-Karte)."""
    kern = VGroup(RoundedRectangle(width=1.5 * s, height=1.3 * s, corner_radius=0.08 * s, stroke_color=METALL, stroke_width=8),
                  )
    wl = VGroup(*[Arc(radius=0.13 * s, start_angle=PI / 2, angle=PI, arc_center=P(-0.75 * s, y * s), stroke_color=KUPFER, stroke_width=6)
                  for y in (-0.39, -0.13, 0.13, 0.39)])
    wr = VGroup(*[Arc(radius=0.13 * s, start_angle=-PI / 2, angle=PI, arc_center=P(0.75 * s, y * s), stroke_color=GELB, stroke_width=6)
                  for y in (-0.26, 0.0, 0.26)])
    return VGroup(kern, wl, wr)
