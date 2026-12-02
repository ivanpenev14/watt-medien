"""Watt?! Video 18 (Induktion): gemeinsame Bausteine fuer Hauptvideo und Shorts.
Herd, Topf, Katze, Spule, Magnet, Voltmeter mit Nullmitte, Dynamo, Kupferrohr, Zug, Herdschnitt.
Stil wie V13/V14 (karte, badge, ergebnis, countdown). Polung (+/-) an jedem Messgeraet (Ivan 23.11.)."""
import sys
from pathlib import Path
sys.path.insert(0, "/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad/kanal/werkzeuge")
from watt_manim import *  # noqa: F401,F403

setze_sprechtext(Path(__file__).with_name("video18_sprechtext.txt"))

ORANGE = "#FF8A3D"
ROT_HELL = "#F2545B"
WASSER = "#4FC3E0"
GRUEN = "#5FCB6E"
METALL = "#C3CDD8"
METALL_D = "#8A97A5"
KUPFER = "#D9823B"
GLAS = "#1E2B38"
GLAS_RAND = "#4A5C70"
FELL = "#E8A552"
FELL_D = "#A8651F"
BLAU = "#4F7BE0"
GLUT = "#FF5A1F"
UMRISS = "#0B1622"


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


# --- Herd, Topf, Katze -------------------------------------------------------------------------------
def herd(mitte, s=1.0):
    """Induktionskochfeld von schraeg oben: dunkle Glasplatte, zwei Kochzonen (Ringe), vorne ein Bedienstreifen
    mit zwei Anzeigen. g.zone_l / g.zone_r = Mitten der Zonen, g.anz_l / g.anz_r = Anzeigen (Text)."""
    m = np.array(mitte, dtype=float)
    platte = RoundedRectangle(width=8.4 * s, height=3.6 * s, corner_radius=0.25 * s, stroke_color=GLAS_RAND,
                              stroke_width=5, fill_color=GLAS, fill_opacity=1).move_to(m)
    rand = RoundedRectangle(width=8.7 * s, height=3.9 * s, corner_radius=0.3 * s, stroke_color=METALL_D,
                            stroke_width=6, fill_color="#111E2B", fill_opacity=1).move_to(m)
    zl, zr = m + P(-2.1 * s, 0.25 * s), m + P(2.1 * s, 0.25 * s)
    ringe = VGroup()
    for z in (zl, zr):
        ringe.add(Circle(1.25 * s, stroke_color="#6E8094", stroke_width=3, stroke_opacity=0.9).move_to(z),
                  Circle(0.12 * s, stroke_color="#6E8094", stroke_width=2).move_to(z))
    streifen = RoundedRectangle(width=3.0 * s, height=0.42 * s, corner_radius=0.1 * s, stroke_width=0,
                                fill_color="#0D1A26", fill_opacity=1).move_to(m + P(0, -1.38 * s))
    anz_l = T("9", 22 * s, ROT_HELL, HEAVY).move_to(m + P(-0.95 * s, -1.38 * s))
    anz_r = T("9", 22 * s, ROT_HELL, HEAVY).move_to(m + P(0.95 * s, -1.38 * s))
    knopf = VGroup(*[Circle(0.07 * s, stroke_width=0, fill_color="#3A4A5C", fill_opacity=1).move_to(m + P(x * s, -1.38 * s))
                     for x in (-0.3, 0, 0.3)])
    g = VGroup(rand, platte, ringe, streifen, knopf, anz_l, anz_r)
    g.platte, g.zone_l, g.zone_r, g.anz_l, g.anz_r, g.s = platte, zl, zr, anz_l, anz_r, s
    return g


class Blasen(VGroup):
    """Kochblasen: steigen in einem Rechteck (mitte, breite, hoehe) auf, platzen oben. an: 0..1 (Zahl oder Funktion)."""

    def __init__(self, mitte, breite, hoehe, n=9, farbe=WEISS, seed=2, an=1.0):
        super().__init__()
        self.m, self.b, self.h = np.array(mitte, dtype=float), breite, hoehe
        self.an = an
        rng = np.random.default_rng(seed)
        self.teile = []
        for i in range(n):
            c = Circle(rng.uniform(0.03, 0.07), stroke_width=0, fill_color=farbe, fill_opacity=0)
            c._x = rng.uniform(-0.45, 0.45) * breite
            c._y = rng.uniform(0, 1)
            c._v = rng.uniform(0.5, 0.9)
            c.move_to(self.m + P(c._x, -hoehe / 2 + c._y * hoehe))
            self.teile.append(c)
            self.add(c)
        self.add_updater(lambda m, dt: m._schritt(dt))

    def _schritt(self, dt):
        a = self.an() if callable(self.an) else self.an
        for c in self.teile:
            c._y += c._v * dt * a
            if c._y > 1.0:
                c._y = 0.0
                c._x = np.random.uniform(-0.45, 0.45) * self.b
            c.move_to(self.m + P(c._x + 0.03 * np.sin(6 * c._y), -self.h / 2 + c._y * self.h))
            c.set_fill(opacity=a * (0.75 if c._y < 0.85 else 0.75 * (1 - c._y) / 0.15))


class Dampf(VGroup):
    """Heller Dampf ueber dem Topf (wie Rauch in V14, aber weiss und ruhiger)."""

    def __init__(self, quelle, staerke=1.0, n=6, farbe=WEISS, seed=3, breite=0.5):
        super().__init__()
        self.q = np.array(quelle, dtype=float)
        self.staerke, self.breite = staerke, breite
        self.rng = np.random.default_rng(seed)
        self.teile = []
        for i in range(n):
            c = Circle(0.1, stroke_width=0, fill_color=farbe, fill_opacity=0).move_to(self.q)
            c._alter = i * 0.4
            c._x = self.rng.uniform(-1, 1) * breite
            self.teile.append(c)
            self.add(c)
        self.add_updater(lambda m, dt: m._schritt(dt))

    def _schritt(self, dt):
        st = self.staerke() if callable(self.staerke) else self.staerke
        for c in self.teile:
            c._alter += dt
            if c._alter > 2.4:
                c._alter = 0.0
                c._x = self.rng.uniform(-1, 1) * self.breite
                c.set(width=0.2)
            a = c._alter
            c.move_to(self.q + P(c._x + 0.15 * np.sin(2.0 * a + c._x), 0.5 * a))
            c.set(width=0.2 + 0.45 * a)
            c.set_fill(opacity=st * max(0.0, 0.32 * (1 - a / 2.4)) if a > 0 else 0)


def topf(mitte, s=1.0, an=1.0):
    """Kochtopf von schraeg oben: Koerper, Rand, Wasserflaeche (Ellipse), Griffe. g.wasser, g.blasen, g.dampf.
    an: Zahl oder Funktion 0..1 fuer Blasen und Dampf."""
    m = np.array(mitte, dtype=float)
    koerper = RoundedRectangle(width=2.3 * s, height=1.5 * s, corner_radius=0.12 * s, stroke_color=UMRISS,
                               stroke_width=4, fill_color=METALL, fill_opacity=1).move_to(m)
    schatten = Rectangle(width=2.3 * s, height=0.5 * s, stroke_width=0, fill_color=METALL_D, fill_opacity=0.7
                         ).move_to(m + P(0, -0.5 * s))
    rand = Ellipse(width=2.3 * s, height=0.75 * s, stroke_color=UMRISS, stroke_width=4, fill_color=METALL_D,
                   fill_opacity=1).move_to(m + P(0, 0.75 * s))
    wasser = Ellipse(width=1.95 * s, height=0.58 * s, stroke_width=0, fill_color=WASSER, fill_opacity=0.95
                     ).move_to(m + P(0, 0.75 * s))
    griffe = VGroup(RoundedRectangle(width=0.5 * s, height=0.22 * s, corner_radius=0.08 * s, stroke_color=UMRISS, stroke_width=3,
                                     fill_color=UMRISS, fill_opacity=1).move_to(m + P(-1.35 * s, 0.45 * s)),
                    RoundedRectangle(width=0.5 * s, height=0.22 * s, corner_radius=0.08 * s, stroke_color=UMRISS, stroke_width=3,
                                     fill_color=UMRISS, fill_opacity=1).move_to(m + P(1.35 * s, 0.45 * s)))
    blasen = Blasen(m + P(0, 0.75 * s), 1.7 * s, 0.4 * s, n=8, an=an)
    dampf = Dampf(m + P(0, 1.0 * s), an, breite=0.6 * s)
    g = VGroup(griffe, koerper, schatten, rand, wasser, blasen, dampf)
    g.wasser, g.blasen, g.dampf, g.koerper, g.m, g.s = wasser, blasen, dampf, koerper, m, s
    return g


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


def katze(mitte, s=1.0, blick=-1):
    """Schlafende Katze, zusammengerollt, von der Seite: Koerper (Ellipse), Kopf, Ohren, geschlossene Augen,
    Schwanz ueber dem Koerper. g.kopf, g.koerper, g.zzz (Schlafzeichen, separat hinzufuegen)."""
    m = np.array(mitte, dtype=float)
    koerper = Ellipse(width=2.4 * s, height=1.05 * s, stroke_color=FELL_D, stroke_width=4, fill_color=FELL, fill_opacity=1
                      ).move_to(m)
    streifen = VGroup(*[Arc(radius=0.55 * s, start_angle=PI * 0.35, angle=PI * 0.3, arc_center=m + P(x * s, -0.35 * s),
                            stroke_color=FELL_D, stroke_width=4) for x in (-0.25, 0.2, 0.65)])
    kx = blick * 0.95 * s
    kopf = Circle(0.46 * s, stroke_color=FELL_D, stroke_width=4, fill_color=FELL, fill_opacity=1).move_to(m + P(kx, 0.25 * s))
    ohren = VGroup(Polygon(m + P(kx - 0.38 * s, 0.5 * s), m + P(kx - 0.42 * s, 0.95 * s), m + P(kx - 0.08 * s, 0.68 * s),
                           stroke_color=FELL_D, stroke_width=4, fill_color=FELL, fill_opacity=1),
                   Polygon(m + P(kx + 0.38 * s, 0.5 * s), m + P(kx + 0.42 * s, 0.95 * s), m + P(kx + 0.08 * s, 0.68 * s),
                           stroke_color=FELL_D, stroke_width=4, fill_color=FELL, fill_opacity=1))
    innen = VGroup(Polygon(m + P(kx - 0.33 * s, 0.56 * s), m + P(kx - 0.37 * s, 0.85 * s), m + P(kx - 0.14 * s, 0.66 * s),
                           stroke_width=0, fill_color="#F2B8B8", fill_opacity=1),
                   Polygon(m + P(kx + 0.33 * s, 0.56 * s), m + P(kx + 0.37 * s, 0.85 * s), m + P(kx + 0.14 * s, 0.66 * s),
                           stroke_width=0, fill_color="#F2B8B8", fill_opacity=1))
    augen = VGroup(Arc(radius=0.11 * s, start_angle=PI * 1.15, angle=PI * 0.7, arc_center=m + P(kx - 0.17 * s, 0.3 * s),
                       stroke_color=UMRISS, stroke_width=3),
                   Arc(radius=0.11 * s, start_angle=PI * 1.15, angle=PI * 0.7, arc_center=m + P(kx + 0.17 * s, 0.3 * s),
                       stroke_color=UMRISS, stroke_width=3))
    nase = Polygon(m + P(kx - 0.06 * s, 0.1 * s), m + P(kx + 0.06 * s, 0.1 * s), m + P(kx, 0.02 * s),
                   stroke_width=0, fill_color="#D9707A", fill_opacity=1)
    mund = VGroup(Arc(radius=0.07 * s, start_angle=PI, angle=PI * 0.9, arc_center=m + P(kx - 0.07 * s, 0.0), stroke_color=UMRISS, stroke_width=2),
                  Arc(radius=0.07 * s, start_angle=0, angle=-PI * 0.9, arc_center=m + P(kx + 0.07 * s, 0.0), stroke_color=UMRISS, stroke_width=2))
    schnurr = VGroup(*[Line(m + P(kx + d * 0.2 * s, y * s), m + P(kx + d * 0.62 * s, (y + dy) * s), stroke_color=WEISS, stroke_width=2,
                            stroke_opacity=0.8) for d in (-1, 1) for y, dy in ((0.12, 0.05), (0.04, -0.05))])
    sx = -blick
    schwanz = CubicBezier(m + P(sx * 1.1 * s, -0.1 * s), m + P(sx * 1.9 * s, 0.1 * s), m + P(sx * 1.5 * s, 0.95 * s),
                          m + P(sx * 0.3 * s, 0.6 * s), stroke_color=FELL_D, stroke_width=9 * s)
    schwanz2 = CubicBezier(m + P(sx * 1.1 * s, -0.1 * s), m + P(sx * 1.9 * s, 0.1 * s), m + P(sx * 1.5 * s, 0.95 * s),
                           m + P(sx * 0.3 * s, 0.6 * s), stroke_color=FELL, stroke_width=5 * s)
    pfoten = VGroup(Ellipse(width=0.42 * s, height=0.22 * s, stroke_color=FELL_D, stroke_width=3, fill_color=FELL, fill_opacity=1
                            ).move_to(m + P(kx * 0.45, -0.45 * s)),
                    Ellipse(width=0.42 * s, height=0.22 * s, stroke_color=FELL_D, stroke_width=3, fill_color=FELL, fill_opacity=1
                            ).move_to(m + P(kx * 0.1, -0.5 * s)))
    g = VGroup(schwanz, schwanz2, koerper, streifen, pfoten, ohren, innen, kopf, augen, nase, mund, schnurr)
    g.kopf, g.koerper, g.m, g.s = kopf, koerper, m, s
    g.zzz = Zzz(m + P(kx + 0.35 * s, 0.75 * s), s)
    return g


def heisswellen(mitte, s=1.0, n=3, farbe=ORANGE):
    """Drei zitternde Waermelinien ueber einem Punkt (dt-basiert)."""
    m = np.array(mitte, dtype=float)
    g = VGroup()
    for i in range(n):
        x = (i - (n - 1) / 2) * 0.35 * s
        w = ParametricFunction(lambda t, x=x: m + P(x + 0.07 * s * np.sin(4 * t), t * 0.6 * s), t_range=[0, 1.6],
                               stroke_color=farbe, stroke_width=4)
        w._ph = i * 0.7
        g.add(w)
    g._t = 0.0

    def upd(gg, dt):
        gg._t += dt
        for i, w in enumerate(gg):
            w.set_stroke(opacity=0.45 + 0.4 * np.sin(2.5 * gg._t + w._ph))
    g.add_updater(upd)
    return g


# --- Spule, Magnet, Voltmeter ---------------------------------------------------------------------------
def spule(mitte, n=8, b=3.4, h=1.3, farbe=KUPFER, sw=6):
    """Luftspule von der Seite: n Windungen als Ellipsen nebeneinander, Anschluesse links/rechts.
    g.links / g.rechts = Anschlussenden (unten), g.m, g.b, g.h."""
    m = np.array(mitte, dtype=float)
    g = VGroup()
    hinten = RoundedRectangle(width=b, height=h * 0.92, corner_radius=0.1, stroke_width=0, fill_color=NAVY2, fill_opacity=0.5).move_to(m)
    g.add(hinten)
    dx = b / n
    for i in range(n):
        g.add(Ellipse(width=dx * 1.25, height=h, stroke_color=farbe, stroke_width=sw).move_to(m + P(-b / 2 + dx * (i + 0.5), 0)))
    links, rechts = m + P(-b / 2 - 0.35, -h / 2 - 0.6), m + P(b / 2 + 0.35, -h / 2 - 0.6)
    g.add(Line(m + P(-b / 2 + dx * 0.5 - dx * 0.6, -0.1), links, stroke_color=farbe, stroke_width=sw * 0.8),
          Line(m + P(b / 2 - dx * 0.5 + dx * 0.6, -0.1), rechts, stroke_color=farbe, stroke_width=sw * 0.8))
    g.links, g.rechts, g.m, g.b, g.h = links, rechts, m, b, h
    return g


def magnet(mitte, l=1.6, h=0.5, s=1.0):
    """Stabmagnet: N rot links, S blau rechts. g.nord / g.sued Enden."""
    m = np.array(mitte, dtype=float)
    l, h = l * s, h * s
    n = Rectangle(width=l / 2, height=h, stroke_color=UMRISS, stroke_width=3, fill_color=ROT_HELL, fill_opacity=1).move_to(m + P(-l / 4, 0))
    sd = Rectangle(width=l / 2, height=h, stroke_color=UMRISS, stroke_width=3, fill_color=BLAU, fill_opacity=1).move_to(m + P(l / 4, 0))
    g = VGroup(n, sd, T("N", int(26 * s), WEISS, HEAVY).move_to(n), T("S", int(26 * s), WEISS, HEAVY).move_to(sd))
    g.l, g.h = l, h
    return g


def feldlinien(mag, staerke=1.0, farbe=CYAN, n=3):
    """Feldlinien um einen Stabmagneten (folgen ihm per always_redraw). staerke: Zahl oder Funktion (Deckkraft)."""
    def bau():
        c = mag.get_center()
        st = staerke() if callable(staerke) else staerke
        g = VGroup()
        for i in range(1, n + 1):
            r = 0.35 * i * mag.h / 0.5 + mag.l * 0.15
            for vz in (1, -1):
                a = ArcBetweenPoints(c + P(mag.l / 2 + 0.05, vz * 0.06 * i), c + P(-mag.l / 2 - 0.05, vz * 0.06 * i),
                                     angle=-vz * (PI * 0.75 + 0.2 * i), stroke_color=farbe, stroke_width=2.5,
                                     stroke_opacity=st * (0.75 - 0.15 * i))
                g.add(a)
        return g
    return always_redraw(bau)


def voltmeter_mitte(mitte, anteil, r=0.9, farbe=WEISS, text="V", plus_links=False):
    """Zeigerinstrument mit Nullpunkt in der Mitte: anteil -1..1 (Tracker). Mit + und − Klemmen (polung).
    g.kreis, g.klemme_p, g.klemme_m (Punkte unten)."""
    m = np.array(mitte, dtype=float)
    ring = Circle(r, stroke_color=farbe, stroke_width=4, fill_color=NAVY2, fill_opacity=1).move_to(m)
    z0 = m + DOWN * r * 0.3
    skala = Arc(radius=r * 0.8, start_angle=PI * 0.82, angle=-PI * 0.64, arc_center=z0, stroke_color=GRAU, stroke_width=3)
    striche = VGroup(*[Line(z0 + r * 0.72 * np.array([np.cos(a), np.sin(a), 0]), z0 + r * 0.88 * np.array([np.cos(a), np.sin(a), 0]),
                            stroke_color=GRAU if k != 3 else WEISS, stroke_width=2 if k != 3 else 3)
                       for k, a in enumerate(np.linspace(PI * 0.82, PI * 0.18, 7))])
    null = T("0", int(16 * r / 0.9), WEISS, BOLD).move_to(z0 + UP * r * 1.0)
    mi, pl = T("−", int(18 * r / 0.9), GRAU, BOLD).move_to(z0 + r * 1.0 * np.array([np.cos(PI * 0.86), np.sin(PI * 0.86), 0])), \
        T("+", int(18 * r / 0.9), GRAU, BOLD).move_to(z0 + r * 1.0 * np.array([np.cos(PI * 0.14), np.sin(PI * 0.14), 0]))

    def zeiger():
        a = PI / 2 - PI * 0.32 * max(-1.0, min(1.0, anteil.get_value()))
        return Line(z0, z0 + r * 0.84 * np.array([np.cos(a), np.sin(a), 0]), stroke_color=GELB, stroke_width=4)

    kp, km = m + P(r * 0.45, -r - 0.22), m + P(-r * 0.45, -r - 0.22)
    if plus_links:   # + links, − rechts: Leitungen von einer Spule links kreuzen sich dann nicht (Mediaplan 2.12.)
        kp, km = km, kp
    klemmen = VGroup(Dot(kp, 0.07, color=ROT_HELL), Dot(km, 0.07, color=GRAU))
    pol = polung(kp + DOWN * 0.26, km + DOWN * 0.26, WEISS, int(24 * r / 0.9))
    g = VGroup(ring, skala, striche, null, mi, pl, always_redraw(zeiger), Dot(radius=0.05, color=GELB).move_to(z0),
               T(text, int(20 * r / 0.9), CYAN, HEAVY).move_to(m + DOWN * r * 0.7), klemmen, pol)
    g.kreis, g.klemme_p, g.klemme_m = ring, kp, km
    return g


def dynamo(mitte, winkel, s=1.0):
    """Fahrrad-Dynamo (schematisch): Rad mit Speichen dreht sich (winkel-Tracker, rad), am Rand ein kleiner Magnet,
    daneben eine feste Spule, die zu einer Lampe fuehrt. g.lampe (Kreis), g.gluehen (Glow-Kreis)."""
    m = np.array(mitte, dtype=float)
    R = 1.5 * s
    reifen = Circle(R, stroke_color=METALL, stroke_width=10 * s).move_to(m)
    felge = Circle(R * 0.86, stroke_color=METALL_D, stroke_width=3).move_to(m)

    def speichen():
        w = winkel.get_value()
        g = VGroup()
        for k in range(8):
            a = w + k * TAU / 8
            g.add(Line(m, m + R * 0.86 * np.array([np.cos(a), np.sin(a), 0]), stroke_color=METALL_D, stroke_width=2.5))
        mg = magnet(m + R * 0.86 * np.array([np.cos(w), np.sin(w), 0]), 0.5, 0.26, s).rotate(w + PI / 2)
        g.add(mg)
        return g

    nabe = Circle(0.14 * s, stroke_width=0, fill_color=METALL, fill_opacity=1).move_to(m)
    sp = spule(m + P(R + 0.75 * s, 0), n=5, b=0.9 * s, h=0.8 * s, sw=5)
    lampe_m = m + P(R + 0.75 * s, 1.9 * s)
    gluehen = Circle(0.6 * s, stroke_width=0, fill_color=GELB, fill_opacity=0.0).move_to(lampe_m)
    lampe = Circle(0.3 * s, stroke_color=WEISS, stroke_width=4, fill_color=NAVY2, fill_opacity=1).move_to(lampe_m)
    kreuzl = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(WEISS, 3).scale(0.2 * s).move_to(lampe_m)
    draht = VGroup(Line(sp.links, sp.links + UP * 0.2), Line(sp.rechts, sp.rechts + UP * 0.2)).set_stroke(KUPFER, 4)
    zul = VGroup(Line(sp.links + P(0, 0.0), P(sp.links[0], lampe_m[1])), Line(P(sp.links[0], lampe_m[1]), lampe_m + LEFT * 0.3 * s),
                 Line(sp.rechts, P(sp.rechts[0], lampe_m[1])), Line(P(sp.rechts[0], lampe_m[1]), lampe_m + RIGHT * 0.3 * s)
                 ).set_stroke(KUPFER, 4)
    g = VGroup(zul, gluehen, reifen, felge, always_redraw(speichen), nabe, sp, lampe, kreuzl)
    g.lampe, g.gluehen, g.m, g.R = lampe, gluehen, m, R
    return g


def kupferrohr(mitte, h=5.0, b=0.95):
    """Kupferrohr senkrecht, halb durchsichtig, damit der Magnet drin sichtbar bleibt."""
    m = np.array(mitte, dtype=float)
    rohr = RoundedRectangle(width=b, height=h, corner_radius=0.08, stroke_color=KUPFER, stroke_width=6, fill_color=KUPFER, fill_opacity=0.28).move_to(m)
    kante = VGroup(Line(m + P(-b / 2 + 0.16, h / 2), m + P(-b / 2 + 0.16, -h / 2), stroke_color=KUPFER, stroke_width=2, stroke_opacity=0.6),
                   Ellipse(width=b, height=0.28, stroke_color=KUPFER, stroke_width=4, fill_color="#5A3A20", fill_opacity=1).move_to(m + P(0, h / 2)),
                   Ellipse(width=b, height=0.28, stroke_color=KUPFER, stroke_width=4).move_to(m + P(0, -h / 2)))
    g = VGroup(rohr, kante)
    g.m, g.h, g.b = m, h, b
    return g


def wirbel(mob_fn, breite=1.3, hoehe=0.35, abstand=0.55, farbe=GELB, n=10, tempo=1.0):
    """Zwei kreisende Stromringe (Ellipsen) ober- und unterhalb eines bewegten Objekts (Wirbelstroeme)."""
    def pts(vz):
        def f():
            c = mob_fn()
            return [c + P(breite / 2 * np.cos(a), vz * abstand + hoehe / 2 * np.sin(a)) for a in np.linspace(0, TAU, 24)]
        return f
    o = Fluss(pts(1), n=n, tempo=tempo, farbe=farbe, radius=0.045, geschlossen=True, rand=0.0)
    u = Fluss(pts(-1), n=n, tempo=tempo, farbe=farbe, radius=0.045, geschlossen=True, rand=0.0)
    return VGroup(o, u)


def zug(mitte, s=1.0):
    """Schneller Zug von der Seite (ein Wagen mit Front), Raeder, darunter die Schiene. g.bremse = Magnetblock
    zwischen den Raedern, g.schiene."""
    m = np.array(mitte, dtype=float)
    wagen = RoundedRectangle(width=5.2 * s, height=1.3 * s, corner_radius=0.3 * s, stroke_color=UMRISS, stroke_width=4,
                             fill_color=WEISS, fill_opacity=1).move_to(m + P(0, 0.75 * s))
    front = Polygon(m + P(2.6 * s, 1.4 * s), m + P(3.4 * s, 0.6 * s), m + P(3.4 * s, 0.1 * s), m + P(2.6 * s, 0.1 * s),
                    stroke_color=UMRISS, stroke_width=4, fill_color=WEISS, fill_opacity=1)
    streifen = Rectangle(width=6.0 * s, height=0.18 * s, stroke_width=0, fill_color=ROT_HELL, fill_opacity=1).move_to(m + P(0.4 * s, 0.35 * s))
    fenster = VGroup(*[RoundedRectangle(width=0.55 * s, height=0.45 * s, corner_radius=0.08 * s, stroke_width=0, fill_color=NAVY2,
                                        fill_opacity=1).move_to(m + P(x * s, 0.95 * s)) for x in (-2.0, -1.2, -0.4, 0.4, 1.2, 2.0)])
    raeder = VGroup(*[Circle(0.26 * s, stroke_color=UMRISS, stroke_width=3, fill_color=METALL_D, fill_opacity=1).move_to(m + P(x * s, -0.05 * s))
                      for x in (-2.0, -1.3, 1.3, 2.0)])
    bremse = VGroup(Rectangle(width=1.6 * s, height=0.3 * s, stroke_color=UMRISS, stroke_width=3, fill_color=ROT_HELL, fill_opacity=1
                              ).move_to(m + P(-0.45 * s, 0.0)),
                    Rectangle(width=1.6 * s, height=0.3 * s, stroke_color=UMRISS, stroke_width=3, fill_color=BLAU, fill_opacity=1
                              ).move_to(m + P(0.45 * s, 0.0)))
    g = VGroup(wagen, front, streifen, fenster, bremse, raeder)
    g.bremse, g.m, g.s = bremse, m, s
    return g


def herdschnitt(mitte, s=1.0, feld=None, b=7.0):
    """Herd im Schnitt: Glasplatte (duenn, oben), darunter die flache Spule als Reihe von Kreisen (Draht im Schnitt),
    darunter das Gehaeuse. g.glas (Rect), g.spule (VGroup Kreise), g.y_glas (Oberkante Glas), g.m."""
    m = np.array(mitte, dtype=float)
    gehaeuse = RoundedRectangle(width=b, height=1.3 * s, corner_radius=0.1, stroke_color=GLAS_RAND, stroke_width=3, fill_color="#111E2B",
                                fill_opacity=1).move_to(m + P(0, -0.65 * s))
    glas = Rectangle(width=b, height=0.16 * s, stroke_color=GLAS_RAND, stroke_width=3, fill_color=GLAS, fill_opacity=1).move_to(m + P(0, 0.08 * s))
    sp = VGroup()
    n = 12
    for i in range(n):
        x = -2.4 * s + i * 4.8 * s / (n - 1)
        if abs(x) < 0.35 * s:
            continue
        c = Circle(0.15 * s, stroke_color=KUPFER, stroke_width=3, fill_color="#7A4A20", fill_opacity=1).move_to(m + P(x, -0.3 * s))
        c._seite = 1 if x > 0 else -1
        sp.add(c)
    traeger = Rectangle(width=5.4 * s, height=0.1 * s, stroke_width=0, fill_color=METALL_D, fill_opacity=0.8).move_to(m + P(0, -0.55 * s))
    g = VGroup(gehaeuse, traeger, sp, glas)
    g.glas, g.spule, g.y_glas, g.m, g.s = glas, sp, m[1] + 0.16 * s, m, s
    return g


def topf_schnitt(mitte, s=1.0, an=1.0, boden_farbe=METALL_D):
    """Topf im Schnitt (Seitenansicht, offen): Wand, dicker Boden, Wasser, Blasen, Dampf. g.boden, g.wasser."""
    m = np.array(mitte, dtype=float)  # m = Mitte der Bodenunterkante
    w, h, bd = 3.4 * s, 2.1 * s, 0.26 * s
    boden = Rectangle(width=w, height=bd, stroke_color=UMRISS, stroke_width=3, fill_color=boden_farbe, fill_opacity=1).move_to(m + P(0, bd / 2))
    wand = VGroup(Rectangle(width=0.14 * s, height=h, stroke_color=UMRISS, stroke_width=3, fill_color=METALL, fill_opacity=1).move_to(m + P(-w / 2 + 0.07 * s, h / 2)),
                  Rectangle(width=0.14 * s, height=h, stroke_color=UMRISS, stroke_width=3, fill_color=METALL, fill_opacity=1).move_to(m + P(w / 2 - 0.07 * s, h / 2)))
    wasser = Rectangle(width=w - 0.28 * s, height=h * 0.62, stroke_width=0, fill_color=WASSER, fill_opacity=0.9).move_to(m + P(0, bd + h * 0.31))
    griffe = VGroup(Rectangle(width=0.45 * s, height=0.16 * s, stroke_width=0, fill_color=UMRISS, fill_opacity=1).move_to(m + P(-w / 2 - 0.22 * s, h * 0.75)),
                    Rectangle(width=0.45 * s, height=0.16 * s, stroke_width=0, fill_color=UMRISS, fill_opacity=1).move_to(m + P(w / 2 + 0.22 * s, h * 0.75)))
    blasen = Blasen(m + P(0, bd + h * 0.31), w - 0.5 * s, h * 0.55, n=10, an=an)
    dampf = Dampf(m + P(0, bd + h * 0.7), an, breite=0.9 * s)
    g = VGroup(griffe, boden, wand, wasser, blasen, dampf)
    g.boden, g.wasser, g.blasen, g.dampf, g.m, g.w, g.bd = boden, wasser, blasen, dampf, m, w, bd
    return g


def stecker_icon(s=1.0):
    """Schweizer Stecker Typ 12 von vorn: Platte, zwei Stifte oben, Schutzleiterstift unten in der Mitte (gelb)."""
    platte = RoundedRectangle(width=1.3 * s, height=1.3 * s, corner_radius=0.2 * s, stroke_color=WEISS, stroke_width=4,
                              fill_color=NAVY2, fill_opacity=1)
    sechs = Polygon(*[P(x * s, y * s) for x, y in ((-0.26, 0.42), (0.26, 0.42), (0.5, 0), (0.26, -0.42), (-0.26, -0.42), (-0.5, 0))],
                    stroke_color=WEISS, stroke_width=3, fill_color=NAVY, fill_opacity=1)
    stifte = VGroup(Circle(0.09 * s, stroke_width=0, fill_color=METALL, fill_opacity=1).move_to(P(-0.25 * s, 0.14 * s)),
                    Circle(0.09 * s, stroke_width=0, fill_color=METALL, fill_opacity=1).move_to(P(0.25 * s, 0.14 * s)),
                    Circle(0.09 * s, stroke_width=0, fill_color=GELB, fill_opacity=1).move_to(P(0, -0.22 * s)))
    return VGroup(platte, sechs, stifte)
