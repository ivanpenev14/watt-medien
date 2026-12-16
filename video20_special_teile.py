"""Watt?! Video 20, Weihnachtsspecial (Was kostet die Weihnachtsbeleuchtung wirklich?): Bausteine.
Haus mit Lichterketten, Tanne, Schnee, Netzteil, Stromzaehler, Auto, Backofen, Wallbox, Lichtervorhang, Tasse, Teller,
Hotel, Fahrrad, Zeitschaltuhr. Stil wie V18/V19 (karte, badge, ergebnis, countdown).
Bildregel: kein Mensch, keine Hand. DACH-neutral: Preis als Beispielwert in Rappen und Cent."""
import sys
from pathlib import Path
sys.path.insert(0, "/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad/kanal/werkzeuge")
from watt_manim import *  # noqa: F401,F403

setze_sprechtext(Path(__file__).with_name("video20_special_sprechtext.txt"))

ORANGE = "#FF8A3D"
ROT_HELL = "#F2545B"
GRUEN = "#5FCB6E"
METALL = "#C3CDD8"
METALL_D = "#8A97A5"
BRAUN = "#B5773C"
BRAUN_D = "#6B3F2A"
BLAU = "#4F7BE0"
UMRISS = "#0B1622"
WARM = "#FFD27A"
SCHNEE = "#E6F0FA"
TANNE = "#1F7A45"
TANNE_D = "#14522E"
HAUSW = "#27476A"
DACH = "#8A3F3F"
DRAHT = "#3F5B4A"
BUNT = (WARM, "#FF5A5A", GRUEN, "#4FC3E0", GELB)


def P(x, y):
    return np.array([x, y, 0], dtype=float)


# --- Standardbausteine (V13/V14/V18/V19) -------------------------------------------------------------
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


def alles_weg(scene, run_time=0.5):
    """Alles ausser Sternenstaub, Schnee und HUD ausblenden (Updater vorher weg)."""
    fest = (scene.hg, getattr(scene, "schnee", None))
    alt = Group(*[m for m in scene.mobjects if m not in fest and not getattr(m, "_hud_w", None)
                  and not isinstance(m, ValueTracker)])
    for m in alt.get_family():
        m.clear_updaters()
    scene.play(FadeOut(alt, shift=UP * 0.3), run_time=run_time)
    scene.aufraeumen(*hud_teile(scene), *[m for m in fest[1:] if m is not None])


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


def zug(pts, farbe, sw=5):
    return VMobject(stroke_color=farbe, stroke_width=sw).set_points_as_corners([np.array(p, dtype=float) for p in pts])


# --- Weihnachten ---------------------------------------------------------------------------------------
class Schnee(VGroup):
    """Leiser Schneefall ueber das ganze Bild, liegt hinter allem ausser dem Sternenstaub."""

    def __init__(self, n=60, seed=5):
        rng = np.random.default_rng(seed)
        self.p = np.column_stack([rng.uniform(-7.3, 7.3, n), rng.uniform(-4.2, 4.2, n)])
        self.v = rng.uniform(0.35, 0.8, n)
        self.ph = rng.uniform(0, TAU, n)
        self.t = 0.0
        super().__init__(*[Dot(radius=r, color=SCHNEE, fill_opacity=o)
                           for r, o in zip(rng.uniform(0.03, 0.06, n), rng.uniform(0.35, 0.7, n))])
        self.set_z_index(-8)
        self.add_updater(Schnee._schritt)
        self._schritt(0)

    def _schritt(self, dt):
        self.t += dt
        self.p[:, 1] -= self.v * dt
        self.p[self.p[:, 1] < -4.2, 1] += 8.4
        for i, d in enumerate(self.submobjects):
            d.move_to([self.p[i, 0] + 0.18 * np.sin(self.ph[i] + 0.9 * self.t), self.p[i, 1], 0])


class Weihnacht(WattScene):
    """WattScene mit Schneefall."""

    def setup(self):
        super().setup()
        self.schnee = Schnee()
        self.add(self.schnee)


class Lichterkette(VGroup):
    """Draht durch punkte mit n Laempchen, die funkeln. hell: 0..1 (Zahl oder Funktion). self.draht, self.leds."""

    def __init__(self, punkte, n=12, farben=(WARM,), r=0.07, sw=2.5, draht_farbe=DRAHT, glatt=True, seed=1, hell=1.0,
                 schein=2.4, tempo=1.0, rand=0.5):
        pts = [np.array(p, dtype=float) for p in punkte]
        self.draht = VMobject(stroke_color=draht_farbe, stroke_width=sw)
        if glatt and len(pts) > 2:
            self.draht.set_points_smoothly(pts)
        else:
            self.draht.set_points_as_corners(pts)
        rng = np.random.default_rng(seed)
        self.leds, self.scheine = VGroup(), VGroup()
        for i in range(n):
            q = self.draht.point_from_proportion((i + rand) / (n - 1 + 2 * rand))
            f = farben[i % len(farben)]
            self.scheine.add(Dot(q, radius=r * schein, color=f, fill_opacity=0.24))
            self.leds.add(Dot(q, radius=r, color=f, fill_opacity=1))
        self.ph = rng.uniform(0, TAU, n)
        self.fr = rng.uniform(0.5, 1.3, n) * tempo
        self.hell = hell
        self.t = 0.0
        super().__init__(self.draht, self.scheine, self.leds)
        self.add_updater(Lichterkette._schritt)
        self._schritt(0)

    def _schritt(self, dt):
        self.t += dt
        h = self.hell() if callable(self.hell) else self.hell
        for i, (l, s) in enumerate(zip(self.leds, self.scheine)):
            k = 0.62 + 0.38 * np.sin(self.ph[i] + TAU * self.fr[i] * self.t)
            l.set_fill(opacity=max(0.14, h * k))
            s.set_fill(opacity=0.26 * h * k)


def tanne(fuss, s=1.0):
    """Tanne mit Stern; fuss = Mitte der Stammunterkante. g.zickzack = Punkte fuer eine Lichterkette."""
    m = np.array(fuss, dtype=float)
    stamm = Rectangle(width=0.24 * s, height=0.45 * s, fill_color=BRAUN_D, fill_opacity=1, stroke_width=0).move_to(m + P(0, 0.22 * s))
    ebenen = VGroup(*[Polygon(m + P(-b * s, y0 * s), m + P(b * s, y0 * s), m + P(0, y1 * s), fill_color=TANNE, fill_opacity=1,
                              stroke_color=TANNE_D, stroke_width=3)
                      for b, y0, y1 in ((1.0, 0.4, 1.75), (0.8, 1.1, 2.3), (0.58, 1.75, 2.85))])
    stern = Star(5, outer_radius=0.22 * s, inner_radius=0.09 * s, color=GELB, fill_opacity=1, stroke_width=0).move_to(m + P(0, 2.95 * s))
    g = VGroup(stamm, ebenen, stern)
    g.stern = stern
    g.zickzack = [m + P(x * s, y * s) for x, y in ((-0.2, 2.35), (0.32, 2.0), (-0.45, 1.6), (0.52, 1.3), (-0.68, 0.85), (0.78, 0.58))]
    return g


def haus(fuss, s=1.0):
    """Haus bei Nacht von vorn; fuss = Mitte der Bodenkante. g.dl, g.first, g.dr = Dachpunkte, g.fenster = Liste,
    g.tuer, g.wand."""
    m = np.array(fuss, dtype=float)
    b, h = 4.2 * s, 2.5 * s
    wand = Rectangle(width=b, height=h, fill_color=HAUSW, fill_opacity=1, stroke_color=UMRISS, stroke_width=4).move_to(m + P(0, h / 2))
    dl, dr, first = m + P(-b / 2 - 0.4 * s, h), m + P(b / 2 + 0.4 * s, h), m + P(0, h + 1.7 * s)
    kamin = Rectangle(width=0.42 * s, height=0.9 * s, fill_color="#6B3232", fill_opacity=1, stroke_color=UMRISS, stroke_width=3
                      ).move_to(m + P(1.25 * s, h + 0.95 * s))
    kschnee = RoundedRectangle(width=0.52 * s, height=0.14 * s, corner_radius=0.06 * s, fill_color=SCHNEE, fill_opacity=1, stroke_width=0
                               ).move_to(kamin.get_top())
    dach = Polygon(dl, dr, first, fill_color=DACH, fill_opacity=1, stroke_color=UMRISS, stroke_width=4)
    dschnee = VGroup(Line(dl, first), Line(first, dr)).set_stroke(SCHNEE, 9 * s)
    fenster = VGroup()
    for x, y in ((-1.25, 1.4), (1.25, 1.4)):
        f = Rectangle(width=1.0 * s, height=1.0 * s, fill_color=WARM, fill_opacity=0.9, stroke_color=UMRISS, stroke_width=4).move_to(m + P(x * s, y * s))
        kr = VGroup(Line(f.get_top(), f.get_bottom()), Line(f.get_left(), f.get_right())).set_stroke(UMRISS, 3)
        fenster.add(VGroup(f, kr))
    giebel = Circle(0.3 * s, fill_color=WARM, fill_opacity=0.9, stroke_color=UMRISS, stroke_width=4).move_to(m + P(0, h + 0.62 * s))
    tuer = RoundedRectangle(width=0.8 * s, height=1.5 * s, corner_radius=0.08 * s, fill_color=BRAUN_D, fill_opacity=1, stroke_color=UMRISS,
                            stroke_width=4).move_to(m + P(0, 0.75 * s))
    knauf = Dot(m + P(0.26 * s, 0.72 * s), radius=0.05 * s, color=GELB)
    g = VGroup(kamin, kschnee, wand, dach, dschnee, fenster, giebel, tuer, knauf)
    g.dl, g.dr, g.first, g.fenster, g.tuer, g.wand, g.s, g.m, g.h, g.b = dl, dr, first, fenster, tuer, wand, s, m, h, b
    return g


def haus_lichter(hs, hell=1.0, baum=None):
    """Lichterketten am Haus: Dachkanten, Traufe, Fensterrahmen, Tuer (und Baum). Gibt VGroup der Ketten zurueck."""
    s, m, h, b = hs.s, hs.m, hs.h, hs.b
    ab = P(0, -0.16 * s)
    ketten = VGroup(
        Lichterkette([hs.dl + ab + P(0.2 * s, 0), hs.first + P(0, -0.3 * s), hs.dr + ab + P(-0.2 * s, 0)], 22, BUNT, 0.065 * s, glatt=False, seed=2, hell=hell),
        Lichterkette([m + P(-b / 2 + 0.1 * s, h - 0.2 * s), m + P(-b / 4, h - 0.42 * s), m + P(0, h - 0.2 * s), m + P(b / 4, h - 0.42 * s),
                      m + P(b / 2 - 0.1 * s, h - 0.2 * s)], 14, (WARM,), 0.055 * s, seed=3, hell=hell),
    )
    for i, f in enumerate(hs.fenster):
        r = f[0]
        e = [r.get_corner(UL) + P(-0.1 * s, 0.1 * s), r.get_corner(UR) + P(0.1 * s, 0.1 * s), r.get_corner(DR) + P(0.1 * s, -0.1 * s),
             r.get_corner(DL) + P(-0.1 * s, -0.1 * s)]
        ketten.add(Lichterkette(e + [e[0]], 12, (WARM, "#FF5A5A"), 0.05 * s, glatt=False, seed=4 + i, hell=hell, rand=0.0))
    t = hs.tuer
    ketten.add(Lichterkette([t.get_corner(DL) + P(-0.12 * s, 0), t.get_corner(UL) + P(-0.12 * s, 0.12 * s), t.get_corner(UR) + P(0.12 * s, 0.12 * s),
                             t.get_corner(DR) + P(0.12 * s, 0)], 9, (GRUEN, WARM), 0.05 * s, glatt=False, seed=7, hell=hell))
    if baum is not None:
        ketten.add(Lichterkette(baum.zickzack, 14, BUNT, 0.06 * s, glatt=False, seed=8, hell=hell))
    return ketten


def schneeboden(y=-2.6):
    """Verschneiter Boden bis zum unteren Bildrand."""
    fl = Rectangle(width=14.6, height=4.2 + y, fill_color="#A9BED6", fill_opacity=1, stroke_width=0).move_to([0, (y - 4.2) / 2, 0])
    kante = Line([-7.3, y, 0], [7.3, y, 0], stroke_color=SCHNEE, stroke_width=8)
    return VGroup(fl, kante)


def netzteil(mitte, s=1.0, text="4 W"):
    """Steckernetzteil mit Typenschild. g.wert = Leistungsangabe, g.schild, g.unten = Kabelabgang."""
    m = np.array(mitte, dtype=float)
    stifte = VGroup(*[Line(m + P(x * s, 0.9 * s), m + P(x * s, 1.3 * s), stroke_color=METALL_D, stroke_width=9 * s) for x in (-0.3, 0.3)])
    geh = RoundedRectangle(width=1.6 * s, height=1.9 * s, corner_radius=0.22 * s, fill_color="#F1F4F8", fill_opacity=1, stroke_color=UMRISS,
                           stroke_width=4).move_to(m)
    schild = RoundedRectangle(width=1.25 * s, height=1.15 * s, corner_radius=0.06 * s, fill_color="#DCE4EC", fill_opacity=1, stroke_color="#9FB0C0",
                              stroke_width=2).move_to(m + P(0, -0.1 * s))
    zeilen = VGroup(*[Line(m + P(-0.5 * s, y * s), m + P(x * s, y * s), stroke_color="#9FB0C0", stroke_width=4 * s) for y, x in ((0.3, 0.5), (0.12, 0.2))])
    wert = T(text, 34 * s, NAVY, HEAVY).move_to(m + P(0, -0.33 * s))
    g = VGroup(stifte, geh, schild, zeilen, wert)
    g.wert, g.schild, g.unten = wert, schild, m + P(0, -0.95 * s)
    return g


def stromzaehler(mitte, h=2.2):
    """Stromzaehler (Muster V11). g.fenster = Anzeige, g.led."""
    m = np.array(mitte, dtype=float)
    w = h * 0.78
    geh = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=UMRISS, stroke_width=5, fill_color="#DCE4EC", fill_opacity=1).move_to(m)
    fenster = RoundedRectangle(width=w * 0.84, height=h * 0.22, corner_radius=0.04, stroke_color=UMRISS, stroke_width=3, fill_color="#0C1E33",
                               fill_opacity=1).move_to(m + UP * h * 0.2)
    led = Circle(h * 0.04, stroke_width=0, fill_color=ROT, fill_opacity=1).move_to(m + DOWN * h * 0.1 + LEFT * w * 0.22)
    led_t = T("kWh", int(30 * h / 2.2), "#33475B", BOLD).move_to(m + DOWN * h * 0.1 + RIGHT * w * 0.12)
    klemme = Rectangle(width=w * 0.86, height=h * 0.16, stroke_color=UMRISS, stroke_width=3, fill_color="#9FB0C0", fill_opacity=1
                       ).move_to(m + DOWN * (h / 2 - h * 0.12))
    g = VGroup(geh, fenster, led, led_t, klemme)
    g.fenster, g.led = fenster, led
    return g


def rechnung(mitte, h=2.0):
    """Stromrechnung als Blatt. g.kwh = Zeile mit kWh."""
    m = np.array(mitte, dtype=float)
    w = h * 0.78
    blatt = Polygon([-w / 2, h / 2, 0], [w / 2 - 0.3, h / 2, 0], [w / 2, h / 2 - 0.3, 0], [w / 2, -h / 2, 0], [-w / 2, -h / 2, 0],
                    stroke_color=UMRISS, stroke_width=4, fill_color=WEISS, fill_opacity=1)
    kopf = T("Stromrechnung", int(10 * h / 2.0), NAVY, HEAVY).move_to([-w / 2 + 0.14, h / 2 - 0.26, 0], aligned_edge=LEFT)
    zeilen = VGroup(*[Line([-w / 2 + 0.16, h / 2 - 0.62 - i * 0.26 * h / 2.0, 0], [w / 2 - 0.2 - 0.3 * (i % 2), h / 2 - 0.62 - i * 0.26 * h / 2.0, 0],
                           stroke_color="#9FB0C0", stroke_width=5) for i in range(3)])
    kwh = T("kWh", int(22 * h / 2.0), NAVY, HEAVY).move_to([-w / 2 + 0.16, -h / 2 + 0.34, 0], aligned_edge=LEFT)
    betrag = RoundedRectangle(width=0.55 * h / 2.0, height=0.3 * h / 2.0, corner_radius=0.07, stroke_width=0, fill_color=GELB, fill_opacity=1
                              ).move_to([w / 2 - 0.42 * h / 2.0, -h / 2 + 0.34, 0])
    g = VGroup(blatt, kopf, zeilen, kwh, betrag).move_to(m)
    g.kwh, g.betrag = kwh, betrag
    return g


def uhr_icon(mitte, r=0.5, farbe=WEISS):
    """Uhr mit Zeiger; g.zeiger dreht sich mit drehen(g)."""
    m = np.array(mitte, dtype=float)
    kreis = Circle(r, stroke_color=farbe, stroke_width=5, fill_color=NAVY2, fill_opacity=1).move_to(m)
    striche = VGroup(*[Line(m + r * 0.78 * np.array([np.cos(a), np.sin(a), 0]), m + r * 0.94 * np.array([np.cos(a), np.sin(a), 0]),
                            stroke_color=farbe, stroke_width=3) for a in np.arange(0, TAU, TAU / 12)])
    zeiger = Line(m, m + UP * r * 0.72, stroke_color=GELB, stroke_width=6)
    klein = Line(m, m + RIGHT * r * 0.45, stroke_color=farbe, stroke_width=6)
    g = VGroup(kreis, striche, klein, zeiger)
    g.zeiger, g.m = zeiger, m
    return g


def drehen(mob, um, tempo=1.0):
    """mob dreht sich dauernd um den Punkt um (tempo in Umdrehungen je Sekunde, positiv = im Uhrzeigersinn)."""
    um = np.array(um, dtype=float)
    mob.add_updater(lambda m, dt: m.rotate(-TAU * tempo * dt, about_point=um))
    return mob


def auto(mitte, s=1.0, farbe="#3D7BD9"):
    """Auto von der Seite, faehrt nach rechts. g.raeder = Raeder mit Speiche (drehen), g.dose = Ladeanschluss hinten."""
    m = np.array(mitte, dtype=float)
    k = VMobject().set_points_as_corners([m + P(x * s, y * s) for x, y in
                                          [(-1.05, -0.2), (-1.05, 0.12), (-0.75, 0.2), (-0.45, 0.58), (0.35, 0.58), (0.7, 0.2), (1.05, 0.1),
                                           (1.08, -0.2), (-1.05, -0.2)]]).set_stroke(UMRISS, 4).set_fill(farbe, 1)
    fen = Polygon(m + P(-0.62 * s, 0.22 * s), m + P(-0.38 * s, 0.5 * s), m + P(0.3 * s, 0.5 * s), m + P(0.55 * s, 0.22 * s), fill_color="#BFE3F5",
                  fill_opacity=0.9, stroke_color=UMRISS, stroke_width=3)
    steg = Line(m + P(-0.04 * s, 0.22 * s), m + P(-0.04 * s, 0.5 * s), stroke_color=UMRISS, stroke_width=3)
    licht = Dot(m + P(1.0 * s, 0.0), radius=0.06 * s, color=WARM)
    raeder = VGroup()
    for x in (-0.6, 0.62):
        c = m + P(x * s, -0.22 * s)
        raeder.add(VGroup(Circle(0.22 * s, stroke_color=UMRISS, stroke_width=4, fill_color="#1B2430", fill_opacity=1).move_to(c),
                          Line(c + LEFT * 0.16 * s, c + RIGHT * 0.16 * s, stroke_color=METALL, stroke_width=3),
                          Line(c + DOWN * 0.16 * s, c + UP * 0.16 * s, stroke_color=METALL, stroke_width=3)))
    g = VGroup(k, fen, steg, licht, raeder)
    g.raeder, g.dose, g.s = raeder, m + P(-0.95 * s, 0.05 * s), s
    return g


def backofen(mitte, s=1.0):
    """Backofen von vorn mit Braten. g.glut (Fenster-Glut, flimmern), g.fenster, g.anzeige."""
    m = np.array(mitte, dtype=float)
    geh = RoundedRectangle(width=3.0 * s, height=2.9 * s, corner_radius=0.12 * s, fill_color="#2C3A4A", fill_opacity=1, stroke_color=METALL,
                           stroke_width=5).move_to(m)
    leiste = Rectangle(width=2.8 * s, height=0.5 * s, fill_color="#1A2532", fill_opacity=1, stroke_width=0).move_to(m + P(0, 1.1 * s))
    knoepfe = VGroup(*[Circle(0.13 * s, fill_color=METALL, fill_opacity=1, stroke_color=UMRISS, stroke_width=2).move_to(m + P(x * s, 1.1 * s))
                       for x in (-1.05, 1.05)])
    anzeige = T("200 °C", 20 * s, ORANGE, HEAVY).move_to(m + P(0, 1.1 * s))
    fenster = RoundedRectangle(width=2.5 * s, height=1.7 * s, corner_radius=0.08 * s, fill_color="#0E141B", fill_opacity=1, stroke_color=METALL_D,
                               stroke_width=4).move_to(m + P(0, -0.2 * s))
    glut = RoundedRectangle(width=2.4 * s, height=1.6 * s, corner_radius=0.08 * s, fill_color=ORANGE, fill_opacity=0.5, stroke_width=0).move_to(fenster)
    rost = Line(m + P(-1.2 * s, -0.62 * s), m + P(1.2 * s, -0.62 * s), stroke_color=METALL_D, stroke_width=4)
    braeter = RoundedRectangle(width=1.5 * s, height=0.22 * s, corner_radius=0.05 * s, fill_color="#39424D", fill_opacity=1, stroke_color=UMRISS,
                               stroke_width=2).move_to(m + P(0, -0.5 * s))
    braten = Ellipse(width=1.15 * s, height=0.6 * s, fill_color="#9A5A2B", fill_opacity=1, stroke_color="#5E3415", stroke_width=3).move_to(m + P(0, -0.18 * s))
    glanz = Arc(radius=0.4 * s, start_angle=PI * 0.55, angle=PI * 0.3, stroke_color="#D69A5E", stroke_width=4).move_to(m + P(-0.15 * s, -0.02 * s))
    griff = Line(m + P(-1.0 * s, 0.76 * s), m + P(1.0 * s, 0.76 * s), stroke_color=METALL, stroke_width=8 * s)
    g = VGroup(geh, leiste, knoepfe, anzeige, fenster, glut, rost, braeter, braten, glanz, griff)
    g.glut, g.fenster, g.anzeige = glut, fenster, anzeige
    return g


def wallbox(mitte, s=1.0):
    """Wallbox an der Wand. g.ring (leuchtet), g.unten = Kabelabgang."""
    m = np.array(mitte, dtype=float)
    geh = RoundedRectangle(width=1.0 * s, height=1.5 * s, corner_radius=0.2 * s, fill_color="#F1F4F8", fill_opacity=1, stroke_color=UMRISS,
                           stroke_width=4).move_to(m)
    ring = Circle(0.26 * s, stroke_color=GRUEN, stroke_width=7 * s).move_to(m + P(0, 0.2 * s))
    bl = blitz_form(0.32 * s, GRUEN).move_to(ring)
    g = VGroup(geh, ring, bl)
    g.ring, g.unten = ring, m + P(0, -0.75 * s)
    return g


def lichtervorhang(mitte, breite=4.4, n=9, laenge=1.9, hell=1.0):
    """Balkongelaender mit Lichtervorhang: oben ein Handlauf, darunter n Straenge mit LEDs. mitte = Mitte des Handlaufs."""
    m = np.array(mitte, dtype=float)
    lauf = Line(m + P(-breite / 2 - 0.25, 0), m + P(breite / 2 + 0.25, 0), stroke_color=METALL, stroke_width=10)
    staebe = VGroup(*[Line(m + P(x, 0), m + P(x, -laenge - 0.5), stroke_color=METALL_D, stroke_width=4)
                      for x in np.linspace(-breite / 2 - 0.25, breite / 2 + 0.25, 7)])
    unten = Line(m + P(-breite / 2 - 0.25, -laenge - 0.5), m + P(breite / 2 + 0.25, -laenge - 0.5), stroke_color=METALL_D, stroke_width=6)
    straenge = VGroup()
    for i, x in enumerate(np.linspace(-breite / 2, breite / 2, n)):
        l = laenge * (0.72 + 0.28 * ((i * 7) % 3) / 2)
        straenge.add(Lichterkette([m + P(x, -0.05), m + P(x, -l)], 6, (WARM, "#BFE3F5"), 0.055, glatt=False, seed=20 + i, hell=hell, rand=0.6))
    g = VGroup(staebe, unten, lauf, straenge)
    g.straenge, g.lauf = straenge, lauf
    return g


def tasse(mitte, s=1.0):
    """Kaffeetasse mit Untertasse und Dampf (g.dampf, schweben)."""
    m = np.array(mitte, dtype=float)
    unter = Ellipse(width=1.5 * s, height=0.22 * s, fill_color="#DCE4EC", fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(m + P(0, -0.42 * s))
    henkel = Arc(radius=0.2 * s, start_angle=-PI / 2, angle=PI, stroke_color=WEISS, stroke_width=8 * s).move_to(m + P(0.52 * s, 0.0))
    kp = Polygon(m + P(-0.48 * s, 0.32 * s), m + P(0.48 * s, 0.32 * s), m + P(0.36 * s, -0.38 * s), m + P(-0.36 * s, -0.38 * s), fill_color=WEISS,
                 fill_opacity=1, stroke_color=UMRISS, stroke_width=3)
    kaffee = Ellipse(width=0.9 * s, height=0.16 * s, fill_color="#5E3415", fill_opacity=1, stroke_color=UMRISS, stroke_width=2).move_to(m + P(0, 0.32 * s))
    dampf = VGroup(*[FunctionGraph(lambda y, p=p: 0.06 * s * np.sin(9 * y / s + p), x_range=[0, 0.45 * s], stroke_color=WEISS, stroke_width=4,
                                   stroke_opacity=0.7).rotate(PI / 2, about_point=ORIGIN).shift(m + P(x * s, 0.48 * s))
                     for x, p in ((-0.2, 0.0), (0.05, 1.5), (0.28, 3.0))])
    g = VGroup(unter, henkel, kp, kaffee, dampf)
    g.dampf = dampf
    return g


def teller(mitte, s=1.0):
    """Teller mit Speiseglocke, Messer und Gabel."""
    m = np.array(mitte, dtype=float)
    tl = Ellipse(width=1.7 * s, height=0.26 * s, fill_color="#DCE4EC", fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(m + P(0, -0.38 * s))
    glocke = Sector(radius=0.62 * s, start_angle=0, angle=PI, fill_color=METALL, fill_opacity=1, stroke_color=UMRISS, stroke_width=3
                    ).move_arc_center_to(m + P(0, -0.34 * s))
    knauf = Dot(m + P(0, 0.33 * s), radius=0.08 * s, color=METALL_D)
    glanz = Arc(radius=0.45 * s, start_angle=PI * 0.6, angle=PI * 0.25, stroke_color=WEISS, stroke_width=4, stroke_opacity=0.8
                ).move_arc_center_to(m + P(0, -0.34 * s))
    gabel = VGroup(Line(m + P(-1.1 * s, -0.42 * s), m + P(-1.1 * s, 0.3 * s)),
                   *[Line(m + P((-1.1 + dx) * s, 0.05 * s), m + P((-1.1 + dx) * s, 0.3 * s)) for dx in (-0.09, 0.09)]).set_stroke(METALL, 4 * s)
    messer = VGroup(Line(m + P(1.1 * s, -0.42 * s), m + P(1.1 * s, 0.3 * s))).set_stroke(METALL, 6 * s)
    return VGroup(tl, glocke, knauf, glanz, gabel, messer)


def hotel(mitte, s=1.0):
    """Hotel: hohes Haus mit Fensterraster und Schild."""
    m = np.array(mitte, dtype=float)
    bau = Rectangle(width=1.3 * s, height=1.35 * s, fill_color=HAUSW, fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(m + P(0, -0.1 * s))
    fen = VGroup(*[Rectangle(width=0.2 * s, height=0.2 * s, fill_color=WARM if (i + j) % 3 else "#3B5573", fill_opacity=1, stroke_width=0
                             ).move_to(m + P((-0.4 + 0.4 * i) * s, (0.3 - 0.33 * j) * s)) for i in range(3) for j in range(3)])
    tuer = Rectangle(width=0.22 * s, height=0.25 * s, fill_color=BRAUN_D, fill_opacity=1, stroke_width=0).move_to(m + P(0, -0.66 * s))
    fen.remove(fen[5])
    schild = badge("HOTEL", ROT_HELL, WEISS, 15 * s).move_to(m + P(0, 0.78 * s))
    return VGroup(bau, fen, tuer, schild)


def fahrrad(mitte, s=1.0, farbe=CYAN):
    m = np.array(mitte, dtype=float)
    a, b = m + P(-0.75 * s, -0.3 * s), m + P(0.75 * s, -0.3 * s)
    raeder = VGroup(*[Circle(0.45 * s, stroke_color=WEISS, stroke_width=5).move_to(c) for c in (a, b)])
    tret, sattel, lenk = m + P(-0.05 * s, -0.3 * s), m + P(-0.3 * s, 0.35 * s), m + P(0.5 * s, 0.4 * s)
    rahmen = VGroup(Line(a, tret), Line(tret, sattel), Line(sattel, a), Line(sattel, lenk + P(-0.05 * s, -0.1 * s)), Line(tret, lenk + P(-0.05 * s, -0.1 * s)),
                    Line(b, lenk)).set_stroke(farbe, 6 * s)
    sa = Line(sattel + P(-0.18 * s, 0.06 * s), sattel + P(0.16 * s, 0.06 * s), stroke_color=WEISS, stroke_width=8 * s)
    le = Line(lenk + P(-0.05 * s, 0), lenk + P(0.22 * s, 0.1 * s), stroke_color=WEISS, stroke_width=6 * s)
    return VGroup(raeder, rahmen, sa, le)


def zeitschaltuhr(mitte, s=1.0):
    """Zeitschaltuhr zum Einstecken: Gehaeuse, Zifferblatt mit drehendem Zeiger (g.zeiger, g.m)."""
    m = np.array(mitte, dtype=float)
    geh = RoundedRectangle(width=1.3 * s, height=1.7 * s, corner_radius=0.2 * s, fill_color="#F1F4F8", fill_opacity=1, stroke_color=UMRISS,
                           stroke_width=4).move_to(m)
    c = m + P(0, 0.22 * s)
    blatt = Circle(0.46 * s, fill_color=NAVY2, fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(c)
    striche = VGroup(*[Line(c + 0.36 * s * np.array([np.cos(a), np.sin(a), 0]), c + 0.44 * s * np.array([np.cos(a), np.sin(a), 0]),
                            stroke_color=WEISS, stroke_width=2) for a in np.arange(0, TAU, TAU / 12)])
    zeiger = Line(c, c + UP * 0.34 * s, stroke_color=GELB, stroke_width=5)
    dose = VGroup(*[Dot(m + P(x * s, -0.52 * s), radius=0.06 * s, color="#33475B") for x in (-0.2, 0.2)])
    g = VGroup(geh, blatt, striche, zeiger, dose)
    g.zeiger, g.m = zeiger, c
    return g


def sinus_icon(s=1.0):
    """Sinuswelle fuer die Abspann-Karte (Wechselstrom)."""
    achse = Line([-1.0 * s, 0, 0], [1.0 * s, 0, 0], stroke_color=GRAU, stroke_width=3)
    w = FunctionGraph(lambda x: 0.45 * s * np.sin(TAU * x / (1.0 * s)), x_range=[-1.0 * s, 1.0 * s], stroke_color=CYAN, stroke_width=8)
    return VGroup(achse, w)


def videos_icon(s=1.0):
    """Drei gestaffelte Videokarten mit Play-Dreieck fuer die Abspann-Karte "Alle Videos" (kein Folgethema)."""
    karten = VGroup(*[RoundedRectangle(width=1.5 * s, height=0.9 * s, corner_radius=0.1 * s, fill_color=f, fill_opacity=1, stroke_color=CYAN,
                                       stroke_width=4 * s).shift(P(dx * s, dy * s))
                      for dx, dy, f in ((-0.36, 0.24, "#16304A"), (-0.18, 0.12, "#1D3D5C"), (0.0, 0.0, "#24496E"))])
    play = Triangle(color=GELB, fill_opacity=1, stroke_width=0).rotate(-PI / 2).set(height=0.42 * s).move_to(karten[-1])
    return VGroup(karten, play)


def balken(links, breite, hoehe=0.42, farbe=GELB):
    """Waagrechter Balken, linke Kante bei links."""
    l = np.array(links, dtype=float)
    return RoundedRectangle(width=max(breite, 0.05), height=hoehe, corner_radius=min(0.08, max(breite, 0.05) / 2.1), stroke_width=0, fill_color=farbe,
                            fill_opacity=1).move_to(l + RIGHT * max(breite, 0.05) / 2)


def hitze(mitte, breite=4.0, n=6, farbe=ROT_HELL):
    """Aufsteigende Waermeschlieren ueber einer Flaeche (schweben je Linie)."""
    m = np.array(mitte, dtype=float)
    g = VGroup()
    for i, x in enumerate(np.linspace(-breite / 2, breite / 2, n)):
        l = FunctionGraph(lambda y, p=i: 0.05 * np.sin(11 * y + p), x_range=[0, 0.42], stroke_color=farbe, stroke_width=4,
                          stroke_opacity=0.65).rotate(PI / 2, about_point=ORIGIN).shift(m + P(x, 0))
        schweben(l, 0.07, 0.7, 0.17 * i)
        g.add(l)
    return g


def G(text):
    return f'<span foreground="{GELB}">{text}</span>'


def C(text):
    return f'<span foreground="{CYAN}">{text}</span>'


def R(text):
    return f'<span foreground="{ROT_HELL}">{text}</span>'
