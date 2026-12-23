"""Watt?! Video 21 (Der Transformator: Warum brummt der Trafo?): Bausteine.
Fuchs, Trafostation bei Nacht, Brummwellen, schematischer Transformator (Kern, zwei Wicklungen, Feld), Kurvenkarten,
Wechsel- und Gleichspannungsquelle (mit + und −), LED-Lampe, Sicherungskasten mit Klingeltrafo, Türstation,
Häuserzeile, Ladegerät, altes Steckernetzteil, Handy, Hosentasche, Regner. Stil wie V18 bis V20 (karte, badge, ergebnis,
countdown). Bildregel: kein Mensch, keine Hand, kein Firmenlogo. Farben: Primär orange, Sekundär gelb, Feld cyan."""
import sys
from pathlib import Path
sys.path.insert(0, "/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad/kanal/werkzeuge")
from watt_manim import *  # noqa: F401,F403

setze_sprechtext(Path(__file__).with_name("video21_sprechtext.txt"))

ORANGE = "#FF8A3D"
ROT_HELL = "#F2545B"
GRUEN = "#5FCB6E"
METALL = "#C3CDD8"
METALL_D = "#8A97A5"
KUPFER = "#D9823B"
BLAU = "#4F7BE0"
UMRISS = "#0B1622"
EISEN = "#7E8B99"
EISEN_D = "#56626F"
FERRIT = "#3C4652"
FELL = "#E8792B"
FELL_D = "#A34E14"
FELL_H = "#F6EBDD"
PFOTE = "#3A2416"
KASTEN = "#8E99A6"
KASTEN_H = "#A9B4C0"
KASTEN_D = "#5B6673"
WARM = "#FFD27A"
HAUSW = "#27476A"
WASSER = "#4FC3E0"
PRIM = ORANGE
SEK = GELB
FELD = CYAN


def P(x, y):
    return np.array([x, y, 0], dtype=float)


# --- Standardbausteine (V13/V14/V18/V19/V20) ----------------------------------------------------------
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


def alles_weg(scene, run_time=0.5, behalten=()):
    """Alles ausser Sternenstaub, HUD und behalten ausblenden (Updater vorher weg)."""
    fest = [scene.hg, *behalten]
    fam_fest = {id(f) for m in behalten for f in m.get_family()}
    alt = Group(*[m for m in scene.mobjects if m not in fest and id(m) not in fam_fest and not getattr(m, "_hud_w", None)
                  and not isinstance(m, ValueTracker)])
    for m in alt.get_family():
        m.clear_updaters()
    scene.play(FadeOut(alt, shift=UP * 0.3), run_time=run_time)
    scene.aufraeumen(*hud_teile(scene), *behalten)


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


def balken(links, breite, hoehe=0.42, farbe=GELB):
    """Waagrechter Balken, linke Kante bei links."""
    l = np.array(links, dtype=float)
    return RoundedRectangle(width=max(breite, 0.05), height=hoehe, corner_radius=min(0.08, max(breite, 0.05) / 2.1, hoehe / 2.1),
                            stroke_width=0, fill_color=farbe, fill_opacity=1).move_to(l + RIGHT * max(breite, 0.05) / 2)


def zeile_karte(x, y, breite=5.4, hoehe=0.74):
    return RoundedRectangle(width=breite, height=hoehe, corner_radius=0.14, stroke_color=GRAU, stroke_width=3, fill_color=NAVY2,
                            fill_opacity=1).move_to([x, y, 0])


def videos_icon(s=1.0):
    """Drei gestaffelte Videokarten mit Play-Dreieck fuer die Abspann-Karte "Alle Videos" (kein Folgethema)."""
    karten = VGroup(*[RoundedRectangle(width=1.5 * s, height=0.9 * s, corner_radius=0.1 * s, fill_color=f, fill_opacity=1, stroke_color=CYAN,
                                       stroke_width=4 * s).shift(P(dx * s, dy * s))
                      for dx, dy, f in ((-0.36, 0.24, "#16304A"), (-0.18, 0.12, "#1D3D5C"), (0.0, 0.0, "#24496E"))])
    play = Triangle(color=GELB, fill_opacity=1, stroke_width=0).rotate(-PI / 2).set(height=0.42 * s).move_to(karten[-1])
    return VGroup(karten, play)


def G(text):
    return f'<span foreground="{GELB}">{text}</span>'


def C(text):
    return f'<span foreground="{CYAN}">{text}</span>'


def R(text):
    return f'<span foreground="{ROT_HELL}">{text}</span>'


def O(text):
    return f'<span foreground="{ORANGE}">{text}</span>'


def heisswellen(mitte, s=1.0, n=3, farbe=ORANGE):
    """Zitternde Waermelinien ueber einem Punkt (dt-basiert, aus V18)."""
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
        for w in gg:
            w.set_stroke(opacity=0.45 + 0.4 * np.sin(2.5 * gg._t + w._ph))
    g.add_updater(upd)
    return g


# --- Fuchs ---------------------------------------------------------------------------------------------
def _glatt(pts, **kw):
    v = VMobject(**kw)
    v.set_points_smoothly([np.array(p, dtype=float) for p in pts] + [np.array(pts[0], dtype=float)])
    return v


def fuchs_form(fuss, s=1.0, blick=1, phase=0.0, gang=0.0, ohr=0.0, nick=0.0, schweif=0.0):
    """Stehender oder trabender Fuchs von der Seite. fuss = Bodenpunkt unter der Körpermitte.
    phase/gang: Beinstellung beim Traben, ohr 0..1: Ohren gespitzt, nick: Kopfneigung (rad), schweif: -1..1."""
    f, b = np.array(fuss, dtype=float), blick
    m = f + P(0, (0.98 + 0.035 * gang * np.sin(2 * phase)) * s)

    def Q(x, y):
        return m + P(b * x * s, y * s)

    w = schweif
    schwanz = _glatt([Q(-0.78, 0.12), Q(-1.3, 0.42 + 0.1 * w), Q(-1.9, 0.3 + 0.24 * w), Q(-2.32, -0.12 + 0.36 * w),
                      Q(-1.88, -0.24 + 0.26 * w), Q(-1.3, -0.14 + 0.1 * w), Q(-0.8, -0.16)],
                     fill_color=FELL, fill_opacity=1, stroke_color=FELL_D, stroke_width=4)
    spitze = _glatt([Q(-1.92, 0.27 + 0.24 * w), Q(-2.3, -0.12 + 0.36 * w), Q(-1.9, -0.22 + 0.26 * w), Q(-1.8, 0.02 + 0.25 * w)],
                    fill_color=FELL_H, fill_opacity=1, stroke_width=0)
    L = 0.78 * s
    beine_h, beine_v = VGroup(), VGroup()
    for hx, off, vorn in ((-0.66, 0.0, False), (0.5, PI, False), (-0.5, PI, True), (0.66, 0.0, True)):
        a = gang * 0.42 * np.sin(phase + off)
        hip = Q(hx, -0.2)
        ob = RoundedRectangle(width=0.17 * s, height=L, corner_radius=0.08 * s, fill_color=FELL if vorn else FELL_D, fill_opacity=1,
                              stroke_color=FELL_D, stroke_width=3).move_to(hip + DOWN * L / 2)
        un = RoundedRectangle(width=0.17 * s, height=0.3 * s, corner_radius=0.08 * s, fill_color=PFOTE, fill_opacity=1,
                              stroke_width=0).move_to(hip + DOWN * (L - 0.15 * s))
        bein = VGroup(ob, un).rotate(b * a, about_point=hip)
        (beine_v if vorn else beine_h).add(bein)
    hals = Polygon(Q(0.45, 0.28), Q(0.82, 0.9), Q(1.22, 0.5), Q(0.82, -0.1), fill_color=FELL, fill_opacity=1, stroke_width=0)
    koerper = Ellipse(width=1.9 * s, height=0.78 * s, stroke_color=FELL_D, stroke_width=4, fill_color=FELL, fill_opacity=1).move_to(m)
    brust = Ellipse(width=0.56 * s, height=0.34 * s, stroke_width=0, fill_color=FELL_H, fill_opacity=1).move_to(Q(0.6, -0.1))
    H = Q(1.08, 0.68)

    def K(x, y):
        return H + P(b * x * s, y * s)

    o = ohr
    ohr_h = Polygon(K(-0.02, 0.26), K(0.26, 0.22), K(0.16 - 0.1 * (1 - o), 0.56 + 0.2 * o), fill_color=FELL_D, fill_opacity=1,
                    stroke_color=FELL_D, stroke_width=3)
    ohr_v = Polygon(K(-0.26, 0.2), K(0.04, 0.32), K(-0.14 - 0.14 * (1 - o), 0.6 + 0.24 * o), fill_color=FELL, fill_opacity=1,
                    stroke_color=FELL_D, stroke_width=3)
    ohr_i = Polygon(K(-0.19, 0.27), K(0.0, 0.34), K(-0.13 - 0.12 * (1 - o), 0.52 + 0.2 * o), fill_color=PFOTE, fill_opacity=1, stroke_width=0)
    schnauze = Polygon(K(0.18, 0.14), K(0.16, -0.27), K(0.8, -0.14), fill_color=FELL, fill_opacity=1, stroke_color=FELL_D, stroke_width=4)
    kopf = Circle(0.36 * s, stroke_color=FELL_D, stroke_width=4, fill_color=FELL, fill_opacity=1).move_to(H)
    wange = Polygon(K(-0.08, -0.31), K(0.74, -0.16), K(0.2, -0.06), fill_color=FELL_H, fill_opacity=1, stroke_width=0)
    nase = Dot(K(0.79, -0.14), radius=0.065 * s, color=UMRISS)
    auge = Dot(K(0.13, 0.07), radius=0.055 * s, color=UMRISS)
    glanz = Dot(K(0.145, 0.085), radius=0.018 * s, color=WEISS)
    kopfgr = VGroup(ohr_h, schnauze, kopf, wange, ohr_v, ohr_i, nase, auge, glanz)
    if abs(nick) > 1e-6:
        kopfgr.rotate(b * nick, about_point=Q(0.9, 0.5))
    return VGroup(schwanz, spitze, beine_h, hals, koerper, brust, beine_v, kopfgr)


class Fuchs:
    """Fuchs mit Trackern: x (Ort), gang (0..1), ohr (0..1), nick. self.mob in die Szene legen.
    Der Schweif pendelt immer leicht, die Beinphase folgt dem Ort (keine rutschenden Pfoten)."""

    def __init__(self, x, boden, s=0.8, blick=1):
        self.x, self.gang, self.ohr, self.nick = ValueTracker(x), ValueTracker(0.0), ValueTracker(0.0), ValueTracker(0.0)
        self.boden, self.s, self.blick = boden, s, blick
        self.mob = always_redraw(self.bau)

    def bau(self):
        x = self.x.get_value()
        t = uhr()
        zucken = 0.12 * max(0.0, np.sin(TAU * 0.31 * t)) ** 8
        return fuchs_form([x, self.boden, 0], self.s, self.blick, phase=TAU * x / (1.3 * self.s), gang=self.gang.get_value(),
                          ohr=self.ohr.get_value() + zucken, nick=self.nick.get_value(), schweif=0.55 * np.sin(TAU * 0.42 * t))

    def kopf(self):
        return np.array([self.x.get_value() + self.blick * 1.08 * self.s, self.boden + 1.66 * self.s, 0])


# --- Nachtstrasse, Trafostation, Brummen ------------------------------------------------------------------
def trafostation(fuss, s=1.0):
    """Grauer Kasten (Kompaktstation) von vorn, ohne Logo: Sockel, Korpus, Flachdach, Doppeltuer, Lueftungsgitter,
    Warnschild (gelbes Dreieck mit Blitz). fuss = Mitte der Bodenkante. g.korpus, g.tuer, g.schild, g.gitter, g.m (Mitte)."""
    f = np.array(fuss, dtype=float)
    b, h = 3.0 * s, 2.05 * s
    sockel = Rectangle(width=b + 0.24 * s, height=0.2 * s, fill_color="#465059", fill_opacity=1, stroke_color=UMRISS, stroke_width=3
                       ).move_to(f + P(0, 0.1 * s))
    m = f + P(0, 0.2 * s + h / 2)
    korpus = Rectangle(width=b, height=h, fill_color=KASTEN, fill_opacity=1, stroke_color=UMRISS, stroke_width=4).move_to(m)
    dach = RoundedRectangle(width=b + 0.4 * s, height=0.26 * s, corner_radius=0.06 * s, fill_color=KASTEN_D, fill_opacity=1,
                            stroke_color=UMRISS, stroke_width=4).move_to(m + P(0, h / 2 + 0.1 * s))
    tuer = Rectangle(width=1.86 * s, height=1.62 * s, fill_color=KASTEN_H, fill_opacity=1, stroke_color=UMRISS, stroke_width=3
                     ).move_to(m + P(-0.4 * s, -0.08 * s))
    naht = Line(tuer.get_top(), tuer.get_bottom(), stroke_color=UMRISS, stroke_width=3)
    griffe = VGroup(*[RoundedRectangle(width=0.07 * s, height=0.3 * s, corner_radius=0.03 * s, fill_color=KASTEN_D, fill_opacity=1,
                                       stroke_color=UMRISS, stroke_width=2).move_to(tuer.get_center() + P(dx * s, -0.05 * s))
                      for dx in (-0.12, 0.12)])
    gitter = VGroup(Rectangle(width=0.62 * s, height=1.0 * s, fill_color=KASTEN_D, fill_opacity=1, stroke_color=UMRISS, stroke_width=3
                              ).move_to(m + P(1.05 * s, 0.1 * s)))
    for k in range(5):
        y = m[1] + (0.1 - 0.36 + 0.18 * k) * s
        gitter.add(Line([m[0] + 0.8 * s, y, 0], [m[0] + 1.3 * s, y, 0], stroke_color=UMRISS, stroke_width=3))
    dreieck = Triangle(fill_color=GELB, fill_opacity=1, stroke_color=UMRISS, stroke_width=3).set(height=0.44 * s)
    blitz = blitz_form(0.2 * s, UMRISS).move_to(dreieck.get_center() + DOWN * 0.04 * s)
    schild = VGroup(dreieck, blitz).move_to(tuer.get_center() + P(-0.47 * s, 0.38 * s))
    g = VGroup(sockel, korpus, dach, tuer, naht, griffe, gitter, schild)
    g.sockel, g.korpus, g.dach, g.tuer, g.naht, g.griffe, g.gitter, g.schild, g.m, g.s = sockel, korpus, dach, tuer, naht, griffe, gitter, schild, m, s
    return g


def blaetter(mob):
    fam = [m for m in mob.get_family() if not m.submobjects]
    return fam or [mob]


def zittern(mob, amp=0.012, freq=9.0, staerke=None):
    """Feines Vibrieren (Brummen sichtbar). staerke: None oder Funktion 0..1."""
    for blatt in blaetter(mob):
        z = [0.0]

        def upd(m, z=z):
            k = 1.0 if staerke is None else staerke()
            o = amp * k * np.sin(TAU * freq * uhr())
            m.shift(RIGHT * (o - z[0]))
            z[0] = o
        blatt.add_updater(upd)
    return mob


class Brummwellen(VGroup):
    """Schallbögen links und rechts eines Kastens (mitte, halbe breite), laufen nach aussen und verblassen. staerke: Funktion 0..1."""

    def __init__(self, mitte, halb=1.6, n=3, staerke=None, farbe=WEISS, reichweite=1.5, tempo=0.55, hoehe=0.9):
        self.m, self.halb, self.staerke, self.rw, self.tempo, self.hoehe = np.array(mitte, dtype=float), halb, staerke, reichweite, tempo, hoehe
        self.teile = []
        for seite in (-1, 1):
            for i in range(n):
                a = VMobject(stroke_color=farbe, stroke_width=5)
                a._seite, a._ph = seite, i / n
                self.teile.append(a)
        super().__init__(*self.teile)
        self.add_updater(lambda m: m._upd())
        self._upd()

    def _upd(self):
        k = 1.0 if self.staerke is None else self.staerke()
        for a in self.teile:
            u = (uhr() * self.tempo + a._ph) % 1.0
            r = 0.25 + self.rw * u
            mitte = self.m + RIGHT * a._seite * (self.halb - 0.25)
            w = 0.55 * self.hoehe
            bogen = Arc(radius=r, start_angle=(0 if a._seite > 0 else PI) - w, angle=2 * w, arc_center=mitte)
            a.set_points(bogen.points)
            a.set_stroke(opacity=max(0.0, k * 0.75 * np.sin(PI * u) ** 1.2))


def mond(mitte, r=0.55):
    m = np.array(mitte, dtype=float)
    schein = VGroup(*[Circle(r * f, stroke_width=0, fill_color=WARM, fill_opacity=0.045).move_to(m) for f in (2.6, 2.1, 1.7, 1.35)])
    scheibe = Circle(r, stroke_width=0, fill_color="#F3EBD2", fill_opacity=1).move_to(m)
    krater = VGroup(*[Circle(r * q, stroke_width=0, fill_color="#D9CFB0", fill_opacity=1).move_to(m + P(x * r, y * r))
                      for x, y, q in ((-0.3, 0.25, 0.2), (0.3, -0.1, 0.14), (-0.1, -0.4, 0.11))])
    return VGroup(schein, scheibe, krater)


def strasse(y=-2.6):
    """Gehweg (Linie bei y) und Fahrbahn darunter mit Mittelstrichen."""
    weg = Rectangle(width=15.2, height=0.22, fill_color="#3A4652", fill_opacity=1, stroke_width=0).move_to([0, y - 0.11, 0])
    bahn = Rectangle(width=15.2, height=1.6, fill_color="#131F2D", fill_opacity=1, stroke_width=0).move_to([0, y - 1.02, 0])
    striche = DashedLine([-7.4, y - 1.0, 0], [7.4, y - 1.0, 0], dash_length=0.55, stroke_color=GRAU, stroke_width=4, stroke_opacity=0.7)
    kante = Line([-7.6, y, 0], [7.6, y, 0], stroke_color="#55636F", stroke_width=4)
    return VGroup(bahn, striche, weg, kante)


def laterne(fuss, h=3.6, seite=1):
    """LED-Strassenleuchte mit Lichtkegel. g.kopf (Leuchte), g.kegel."""
    f = np.array(fuss, dtype=float)
    mast = Line(f, f + P(0, h), stroke_color="#55636F", stroke_width=7)
    arm = Line(f + P(0, h), f + P(seite * 0.75, h + 0.08), stroke_color="#55636F", stroke_width=7)
    kopf = RoundedRectangle(width=0.62, height=0.14, corner_radius=0.06, fill_color="#DCE6F0", fill_opacity=1, stroke_color=UMRISS, stroke_width=2
                            ).move_to(f + P(seite * 0.95, h + 0.04))
    kp = kopf.get_bottom()
    kegel = VGroup(*[Polygon(kp + P(-0.2, 0), kp + P(0.2, 0), [kp[0] + 0.2 + br, f[1], 0], [kp[0] - 0.2 - br, f[1], 0], stroke_width=0, fill_color=WARM,
                             fill_opacity=0.05) for br in (1.9, 1.4, 0.9, 0.5)])
    g = VGroup(kegel, mast, arm, kopf)
    g.kopf, g.kegel = kopf, kegel
    return g


def haus_klein(fuss, s=1.0, fenster=(1, 0, 1), farbe=HAUSW):
    """Kleines Haus von vorn mit Satteldach; fenster: 1 = erleuchtet. g.fenster."""
    f = np.array(fuss, dtype=float)
    b, h = 1.7 * s, 1.15 * s
    wand = Rectangle(width=b, height=h, fill_color=farbe, fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(f + P(0, h / 2))
    dach = Polygon(f + P(-b / 2 - 0.15 * s, h), f + P(b / 2 + 0.15 * s, h), f + P(0, h + 0.75 * s), fill_color="#7A3B3B", fill_opacity=1,
                   stroke_color=UMRISS, stroke_width=3)
    fe = VGroup()
    for i, an in enumerate(fenster):
        x = (i - (len(fenster) - 1) / 2) * 0.5 * s
        fe.add(Rectangle(width=0.3 * s, height=0.36 * s, fill_color=WARM if an else "#15273A", fill_opacity=1, stroke_color=UMRISS, stroke_width=2
                         ).move_to(f + P(x, h * 0.55)))
    g = VGroup(wand, dach, fe)
    g.fenster, g.wand = fe, wand
    return g


def haeuserzeile(fuss, n=3, s=1.0, abstand=2.1, muster=((1, 0, 1), (0, 1, 1), (1, 1, 0), (0, 1, 0))):
    f = np.array(fuss, dtype=float)
    g = VGroup(*[haus_klein(f + P(i * abstand * s, 0), s, muster[i % len(muster)]) for i in range(n)])
    return g


# --- Transformator (Schema) ---------------------------------------------------------------------------------
class Trafo(VGroup):
    """Schema: Eisenkern als Rahmen, links Primärwicklung (n1 Bänder), rechts Sekundärwicklung (n2 Bänder).
    Anschlusspunkte: p1o/p1u (links oben/unten), p2o/p2u (rechts). self.kern, self.w1, self.w2, self.dr1, self.dr2.
    feld_mob(fn): Feldschleife im Kern (cyan), fn() liefert -1..1; folgt dem Kern beim Verschieben/Skalieren."""

    def __init__(self, mitte, b=4.4, h=3.2, dicke=0.62, n1=10, n2=5, farbe1=PRIM, farbe2=SEK, draht=0.8, kernfarbe=EISEN):
        m = np.array(mitte, dtype=float)
        self.b0, self.h0, self.d0 = b, h, dicke
        tl = [Rectangle(width=dicke, height=h, fill_color=kernfarbe, fill_opacity=1, stroke_width=0).move_to(m + P(sx * (b - dicke) / 2, 0)) for sx in (-1, 1)]
        tj = [Rectangle(width=b, height=dicke, fill_color=kernfarbe, fill_opacity=1, stroke_width=0).move_to(m + P(0, sy * (h - dicke) / 2)) for sy in (-1, 1)]
        aussen = RoundedRectangle(width=b, height=h, corner_radius=0.06, stroke_color=UMRISS, stroke_width=4).move_to(m)
        innen = Rectangle(width=b - 2 * dicke, height=h - 2 * dicke, stroke_color=UMRISS, stroke_width=4).move_to(m)
        bleche = VGroup(*[Rectangle(width=b - 2 * e, height=h - 2 * e, stroke_color=EISEN_D, stroke_width=2, stroke_opacity=0.8).move_to(m)
                          for e in (dicke * 0.33, dicke * 0.66)])
        self.aussen = aussen
        self.kern = VGroup(*tl, *tj, bleche, aussen, innen)
        fh = h - 2 * dicke - 0.3

        def wicklung(n, sx, farbe):
            g = VGroup()
            ab = fh / n
            bh = min(0.24, ab * 0.74)
            for i in range(n):
                y = m[1] + fh / 2 - ab * (i + 0.5)
                g.add(RoundedRectangle(width=dicke + 0.36, height=bh, corner_radius=bh / 2.05, fill_color=farbe, fill_opacity=1,
                                       stroke_color=UMRISS, stroke_width=2).move_to([m[0] + sx * (b - dicke) / 2, y, 0]))
            return g
        self.w1, self.w2 = wicklung(n1, -1, farbe1), wicklung(n2, 1, farbe2)
        xl, xr = m[0] - b / 2 - draht, m[0] + b / 2 + draht
        self.p1o, self.p1u = np.array([xl, self.w1[0].get_y(), 0]), np.array([xl, self.w1[-1].get_y(), 0])
        self.p2o, self.p2u = np.array([xr, self.w2[0].get_y(), 0]), np.array([xr, self.w2[-1].get_y(), 0])
        self.dr1 = VGroup(Line(self.w1[0].get_left(), self.p1o, stroke_color=farbe1, stroke_width=5),
                          Line(self.w1[-1].get_left(), self.p1u, stroke_color=farbe1, stroke_width=5))
        self.dr2 = VGroup(Line(self.w2[0].get_right(), self.p2o, stroke_color=farbe2, stroke_width=5),
                          Line(self.w2[-1].get_right(), self.p2u, stroke_color=farbe2, stroke_width=5))
        super().__init__(self.dr1, self.dr2, self.kern, self.w1, self.w2)

    def feld_mob(self, fn, farbe=FELD):
        def bau():
            c = self.aussen.get_center()
            k = self.aussen.width / self.b0
            bw, bh = (self.b0 - self.d0) * k, (self.h0 - self.d0) * k
            v = float(np.clip(fn(), -1, 1))
            a = abs(v)
            g = VGroup()
            g.add(RoundedRectangle(width=bw, height=bh, corner_radius=0.2 * k, stroke_color=farbe, stroke_width=16 * k, stroke_opacity=0.22 * a).move_to(c))
            g.add(RoundedRectangle(width=bw, height=bh, corner_radius=0.2 * k, stroke_color=farbe, stroke_width=6 * k, stroke_opacity=0.12 + 0.85 * a).move_to(c))
            if a > 0.06:
                sg = 1 if v > 0 else -1          # v > 0: im Uhrzeigersinn
                for ort, richt in ((c + UP * bh / 2, RIGHT), (c + RIGHT * bw / 2, DOWN), (c + DOWN * bh / 2, LEFT), (c + LEFT * bw / 2, UP)):
                    d = sg * richt
                    tri = Triangle(fill_color=farbe, fill_opacity=min(1.0, 0.25 + a), stroke_width=0).set(height=(0.16 + 0.22 * a) * k)
                    tri.rotate(np.arctan2(d[1], d[0]) - PI / 2).move_to(ort)
                    g.add(tri)
            return g
        return always_redraw(bau)


class Kurve(VGroup):
    """Kleine Karte mit laufender Spannungskurve (wie ein Oszilloskop). fn(t) -> -1..1, fenster = gezeigte Sekunden.
    amp: Zahl oder Funktion (Skalierung). self.rahmen, self.spur."""

    def __init__(self, mitte, fn, b=2.2, h=1.2, farbe=GELB, fenster=2.0, amp=1.0, n=70, sw=5, rahmenfarbe=GRAU):
        self.m, self.fn, self.b, self.h, self.fenster, self.amp, self.n = np.array(mitte, dtype=float), fn, b, h, fenster, amp, n
        self.rahmen = RoundedRectangle(width=b, height=h, corner_radius=0.12, stroke_color=rahmenfarbe, stroke_width=3, fill_color=NAVY2,
                                       fill_opacity=1).move_to(self.m)
        self.null = Line(self.m + LEFT * (b / 2 - 0.12), self.m + RIGHT * (b / 2 - 0.12), stroke_color=GRAU, stroke_width=2, stroke_opacity=0.7)
        self.spur = VMobject(stroke_color=farbe, stroke_width=sw)
        super().__init__(self.rahmen, self.null, self.spur)
        self.add_updater(lambda mm: mm._upd())
        self._upd()

    def _upd(self):
        c = self.rahmen.get_center()
        k = self.rahmen.width / self.b
        a = (self.amp() if callable(self.amp) else self.amp) * (self.h / 2 - 0.16) * k
        t = uhr()
        xs = np.linspace(-1, 1, self.n)
        pts = [c + P(x * (self.b / 2 - 0.14) * k, a * float(np.clip(self.fn(t - (1 - x) / 2 * self.fenster), -1.05, 1.05))) for x in xs]
        self.spur.set_points_as_corners(pts)


class Stromfluss(VGroup):
    """Punkte auf einem Polygonzug; versatz() = Weg entlang der Strecke (Wechselstrom: pendelt, Gleichstrom: läuft). an: 0..1."""

    def __init__(self, punkte, n=8, versatz=None, farbe=WEISS, radius=0.055, geschlossen=False, rand=0.25, an=1.0, drift=None):
        self.pts = [np.array(q, dtype=float) for q in punkte]
        self.versatz, self.geschlossen, self.rand, self.an, self.drift = versatz or (lambda: uhr()), geschlossen, rand, an, drift
        super().__init__(*[Dot(radius=radius, color=farbe) for _ in range(n)])
        self.add_updater(lambda m: m._upd())
        self._upd()

    def _upd(self):
        pts = self.pts + ([self.pts[0]] if self.geschlossen else [])
        seg = [np.linalg.norm(b - a) for a, b in zip(pts[:-1], pts[1:])]
        L = sum(seg)
        cum = np.concatenate([[0], np.cumsum(seg)])
        n = len(self.submobjects)
        an = self.an() if callable(self.an) else self.an
        v = self.versatz()
        dr = self.drift() if self.drift else 0
        for i, d in enumerate(self.submobjects):
            s = (v + i * L / n) % L
            k = min(int(np.searchsorted(cum, s, side="right")) - 1, len(seg) - 1)
            a = (s - cum[k]) / max(seg[k], 1e-9)
            d.move_to(pts[k] + a * (pts[k + 1] - pts[k]) + dr)
            op = an
            if not self.geschlossen:
                op *= min(1.0, s / self.rand, (L - s) / self.rand)
            d.set_fill(opacity=max(0.0, op))


def wechselquelle(mitte, r=0.42, farbe=PRIM):
    """Schaltzeichen Wechselspannungsquelle: Kreis mit Sinuswelle. g.oben, g.unten (Anschlusspunkte)."""
    m = np.array(mitte, dtype=float)
    kreis = Circle(r, stroke_color=farbe, stroke_width=5, fill_color=NAVY2, fill_opacity=1).move_to(m)
    welle = ParametricFunction(lambda t: m + P(t * r * 0.6, 0.3 * r * np.sin(PI * t)), t_range=[-1, 1], stroke_color=farbe, stroke_width=5)
    g = VGroup(kreis, welle)
    g.oben, g.unten, g.kreis = m + UP * r, m + DOWN * r, kreis
    return g


def gleichquelle(mitte, s=1.0, farbe=WEISS):
    """Schaltzeichen Gleichspannungsquelle (Batterie): lange Platte = Plus (oben), kurze dicke = Minus, mit + und −.
    g.oben, g.unten (Anschlusspunkte)."""
    m = np.array(mitte, dtype=float)
    plus = Line(m + P(-0.38 * s, 0.1 * s), m + P(0.38 * s, 0.1 * s), stroke_color=farbe, stroke_width=5)
    minus = Line(m + P(-0.2 * s, -0.1 * s), m + P(0.2 * s, -0.1 * s), stroke_color=farbe, stroke_width=11)
    dr = VGroup(Line(m + P(0, 0.1 * s), m + P(0, 0.42 * s), stroke_color=farbe, stroke_width=5),
                Line(m + P(0, -0.1 * s), m + P(0, -0.42 * s), stroke_color=farbe, stroke_width=5))
    pm = polung(m + P(0.62 * s, 0.3 * s), m + P(0.62 * s, -0.3 * s), GELB, int(30 * s))
    g = VGroup(dr, plus, minus, pm)
    g.oben, g.unten, g.pm = m + P(0, 0.42 * s), m + P(0, -0.42 * s), pm
    return g


def led_lampe(mitte, s=1.0, hell=None):
    """LED-Lampe (Kolbenform, Sockel unten). hell: Funktion 0..1 für Leuchten und Lichtschein. g.kolben, g.unten."""
    m = np.array(mitte, dtype=float)
    schein = VGroup(*[Circle(0.5 * s * f, stroke_width=0, fill_color=GELB, fill_opacity=0.0).move_to(m + P(0, 0.12 * s)) for f in (2.4, 1.9, 1.45, 1.1)])
    kolben = Circle(0.42 * s, stroke_color=METALL, stroke_width=4, fill_color="#2A3A4C", fill_opacity=1).move_to(m + P(0, 0.12 * s))
    hals = Polygon(m + P(-0.3 * s, -0.18 * s), m + P(0.3 * s, -0.18 * s), m + P(0.2 * s, -0.5 * s), m + P(-0.2 * s, -0.5 * s), fill_color="#DCE6F0",
                   fill_opacity=1, stroke_color=METALL_D, stroke_width=3)
    sockel = VGroup(*[RoundedRectangle(width=0.4 * s, height=0.1 * s, corner_radius=0.04 * s, fill_color=METALL_D, fill_opacity=1, stroke_color=UMRISS,
                                       stroke_width=2).move_to(m + P(0, (-0.56 - 0.1 * k) * s)) for k in range(3)])
    g = VGroup(schein, hals, sockel, kolben)
    g.kolben, g.unten, g.schein = kolben, m + P(0, -0.82 * s), schein
    if hell is not None:
        def upd(mm):
            a = float(np.clip(hell(), 0, 1))
            kolben.set_fill(interpolate_color(ManimColor("#2A3A4C"), ManimColor("#FFF1B8"), a), opacity=1)
            for e in schein:
                e.set_fill(opacity=0.07 * a)
        g.add_updater(upd)
        upd(g)
    return g


def trafo_symbol(s=1.0, farbe1=PRIM, farbe2=SEK, kern=METALL):
    """Kleines Zeichen: zwei Wicklungen mit Kernstrichen dazwischen."""
    wl = VGroup(*[Arc(radius=0.13 * s, start_angle=-PI / 2, angle=PI, arc_center=P(-0.2 * s, y * s), stroke_color=farbe1, stroke_width=5)
                  for y in (-0.39, -0.13, 0.13, 0.39)])
    wr = VGroup(*[Arc(radius=0.13 * s, start_angle=PI / 2, angle=PI, arc_center=P(0.2 * s, y * s), stroke_color=farbe2, stroke_width=5)
                  for y in (-0.26, 0.0, 0.26)])
    k = VGroup(Line(P(-0.04 * s, -0.55 * s), P(-0.04 * s, 0.55 * s), stroke_color=kern, stroke_width=4),
               Line(P(0.04 * s, -0.55 * s), P(0.04 * s, 0.55 * s), stroke_color=kern, stroke_width=4))
    return VGroup(wl, wr, k)


# --- Sicherungskasten, Klingeltrafo, Türstation -----------------------------------------------------------------
def verteiler(mitte, s=1.0):
    """Kleiner Sicherungskasten von vorn: Gehäuse, Hutschiene, drei Leitungsschutzschalter, rechts der Klingeltrafo.
    g.trafo (Modul), g.schalter, g.schiene, g.gehaeuse."""
    m = np.array(mitte, dtype=float)
    geh = RoundedRectangle(width=4.6 * s, height=2.6 * s, corner_radius=0.16 * s, fill_color="#E4EAF0", fill_opacity=1, stroke_color=UMRISS, stroke_width=4).move_to(m)
    innen = RoundedRectangle(width=4.2 * s, height=2.0 * s, corner_radius=0.1 * s, fill_color="#B9C3CE", fill_opacity=1, stroke_color=METALL_D, stroke_width=3).move_to(m)
    schiene = Rectangle(width=4.0 * s, height=0.26 * s, fill_color=METALL_D, fill_opacity=1, stroke_color=UMRISS, stroke_width=2).move_to(m)
    schalter = VGroup()
    for i in range(3):
        c = m + P((-1.55 + 0.5 * i) * s, 0)
        k = RoundedRectangle(width=0.44 * s, height=1.5 * s, corner_radius=0.05 * s, fill_color="#F5F7FA", fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(c)
        hb = RoundedRectangle(width=0.2 * s, height=0.34 * s, corner_radius=0.04 * s, fill_color="#30404F", fill_opacity=1, stroke_width=0).move_to(c + P(0, 0.12 * s))
        schalter.add(VGroup(k, hb))
    tc = m + P(0.95 * s, 0)
    tk = RoundedRectangle(width=1.5 * s, height=1.6 * s, corner_radius=0.06 * s, fill_color="#F5F7FA", fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(tc)
    sym = trafo_symbol(0.62 * s, PRIM, "#C79A00", METALL_D).move_to(tc + P(0, 0.12 * s))
    klo = VGroup(*[Circle(0.07 * s, fill_color=METALL_D, fill_opacity=1, stroke_color=UMRISS, stroke_width=2).move_to(tc + P(dx * s, 0.62 * s)) for dx in (-0.45, -0.2)])
    klu = VGroup(*[Circle(0.07 * s, fill_color=METALL_D, fill_opacity=1, stroke_color=UMRISS, stroke_width=2).move_to(tc + P(dx * s, -0.62 * s)) for dx in (0.2, 0.45)])
    trafo = VGroup(tk, sym, klo, klu)
    g = VGroup(geh, innen, schiene, schalter, trafo)
    g.trafo, g.schalter, g.schiene, g.gehaeuse, g.klo, g.klu, g.m = trafo, schalter, schiene, geh, klo, klu, m
    return g


def glocke_form(s=1.0, farbe=GELB):
    k = VMobject(fill_color=farbe, fill_opacity=1, stroke_width=0)
    k.set_points_smoothly([P(-0.3 * s, -0.2 * s), P(-0.2 * s, 0.1 * s), P(0, 0.3 * s), P(0.2 * s, 0.1 * s), P(0.3 * s, -0.2 * s), P(0, -0.24 * s), P(-0.3 * s, -0.2 * s)])
    kl = Dot(P(0, -0.3 * s), radius=0.07 * s, color=farbe)
    return VGroup(k, kl)


def tuerstation(mitte, s=1.0):
    """Türsprechanlage aussen: Platte, Kameralinse, Lautsprecherschlitze, Klingeltaste mit Glocke. g.taste, g.ring, g.linse."""
    m = np.array(mitte, dtype=float)
    platte = RoundedRectangle(width=1.25 * s, height=2.5 * s, corner_radius=0.14 * s, fill_color="#2B3644", fill_opacity=1, stroke_color=METALL, stroke_width=4).move_to(m)
    linse = VGroup(Circle(0.2 * s, fill_color="#0C141D", fill_opacity=1, stroke_color=METALL_D, stroke_width=3), Circle(0.08 * s, fill_color=BLAU, fill_opacity=0.9, stroke_width=0)
                   ).move_to(m + P(0, 0.85 * s))
    schlitze = VGroup(*[Line(m + P(-0.3 * s, (0.35 - 0.13 * k) * s), m + P(0.3 * s, (0.35 - 0.13 * k) * s), stroke_color=METALL_D, stroke_width=4) for k in range(4)])
    ring = Circle(0.36 * s, stroke_color=CYAN, stroke_width=5, stroke_opacity=0.9).move_to(m + P(0, -0.65 * s))
    taste = Circle(0.3 * s, fill_color="#3B4A5C", fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(m + P(0, -0.65 * s))
    gl = glocke_form(0.42 * s).move_to(taste)
    g = VGroup(platte, linse, schlitze, ring, taste, gl)
    g.taste, g.ring, g.linse, g.glocke, g.m = taste, ring, linse, gl, m
    return g


# --- Ladegerät, altes Steckernetzteil, Handy ---------------------------------------------------------------------
def ladegeraet(mitte, s=1.0):
    """Heutiges USB-Ladegerät von oben: weisser Körper, zwei runde Stifte (Eurostecker), USB-Buchse. g.buchse (Punkt), g.koerper."""
    m = np.array(mitte, dtype=float)
    stifte = VGroup(*[RoundedRectangle(width=0.5 * s, height=0.1 * s, corner_radius=0.05 * s, fill_color=METALL, fill_opacity=1, stroke_color=UMRISS, stroke_width=2
                                       ).move_to(m + P(-0.72 * s, dy * s)) for dy in (-0.2, 0.2)])
    koerper = RoundedRectangle(width=1.0 * s, height=1.0 * s, corner_radius=0.2 * s, fill_color="#F5F7FA", fill_opacity=1, stroke_color=METALL_D, stroke_width=4).move_to(m)
    buchse = RoundedRectangle(width=0.1 * s, height=0.34 * s, corner_radius=0.05 * s, fill_color="#30404F", fill_opacity=1, stroke_width=0).move_to(m + P(0.42 * s, 0))
    g = VGroup(stifte, koerper, buchse)
    g.buchse, g.koerper, g.stifte = m + P(0.5 * s, 0), koerper, stifte
    return g


def netzteil_alt(mitte, s=1.0):
    """Altes Steckernetzteil mit 50-Hz-Trafo von oben: grosser schwarzer Klotz, zwei Stifte, innen sichtbar der Trafo
    (Eisenkern und Kupferwicklung). g.koerper, g.kern, g.kupfer, g.kabel (Punkt)."""
    m = np.array(mitte, dtype=float)
    stifte = VGroup(*[RoundedRectangle(width=0.6 * s, height=0.12 * s, corner_radius=0.06 * s, fill_color=METALL, fill_opacity=1, stroke_color=UMRISS, stroke_width=2
                                       ).move_to(m + P(-1.5 * s, dy * s)) for dy in (-0.26, 0.26)])
    koerper = RoundedRectangle(width=2.5 * s, height=2.0 * s, corner_radius=0.2 * s, fill_color="#232C37", fill_opacity=1, stroke_color=METALL_D, stroke_width=4).move_to(m)
    kern = VGroup(Rectangle(width=1.7 * s, height=1.45 * s, fill_color=EISEN, fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(m + P(-0.1 * s, 0)))
    for k in range(1, 6):
        y = m[1] + (-0.725 + 1.45 * k / 6) * s
        kern.add(Line([m[0] - 0.95 * s, y, 0], [m[0] + 0.75 * s, y, 0], stroke_color=EISEN_D, stroke_width=2))
    kupfer = VGroup(*[RoundedRectangle(width=0.1 * s, height=1.05 * s, corner_radius=0.05 * s, fill_color=KUPFER, fill_opacity=1, stroke_color=UMRISS, stroke_width=1.5
                                       ).move_to(m + P((-0.6 + 0.11 * k) * s, 0)) for k in range(10)])
    g = VGroup(stifte, koerper, kern, kupfer)
    g.koerper, g.kern, g.kupfer, g.kabel = koerper, kern, kupfer, m + P(1.25 * s, 0)
    return g


def handy(mitte, s=1.0, stand=None):
    """Handy hochkant mit Akku-Anzeige. stand: Funktion 0..1 (Füllung). g.buchse (unten Mitte)."""
    m = np.array(mitte, dtype=float)
    rahmen = RoundedRectangle(width=1.25 * s, height=2.45 * s, corner_radius=0.2 * s, fill_color="#1A2430", fill_opacity=1, stroke_color=METALL, stroke_width=4).move_to(m)
    schirm = RoundedRectangle(width=1.05 * s, height=2.15 * s, corner_radius=0.12 * s, fill_color="#0F2A3F", fill_opacity=1, stroke_width=0).move_to(m)
    ak = RoundedRectangle(width=0.62 * s, height=1.05 * s, corner_radius=0.08 * s, stroke_color=WEISS, stroke_width=4).move_to(m + P(0, -0.05 * s))
    pol = RoundedRectangle(width=0.24 * s, height=0.09 * s, corner_radius=0.03 * s, fill_color=WEISS, fill_opacity=1, stroke_width=0).move_to(m + P(0, 0.54 * s))
    bz = blitz_form(0.3 * s, WEISS).move_to(m + P(0, 0.85 * s))
    g = VGroup(rahmen, schirm, ak, pol, bz)
    if stand is not None:
        u = m + P(0, (-0.05 - 0.525 + 0.06) * s)

        def bau():
            a = float(np.clip(stand(), 0.02, 1))
            hh = 0.93 * s * a
            return RoundedRectangle(width=0.5 * s, height=hh, corner_radius=min(0.05 * s, hh / 2.1), fill_color=GRUEN, fill_opacity=1, stroke_width=0
                                    ).move_to(rahmen.get_center() + P(0, (-0.05 - 0.525 + 0.06) * s * rahmen.width / (1.25 * s) + hh / 2))
        g.fuell = always_redraw(bau)
    g.buchse, g.rahmen = m + P(0, -1.225 * s), rahmen
    return g


def kern_ei(mitte, b=1.6, h=1.3, farbe=EISEN, linien=5):
    """Kleiner Kern mit Wicklung (für den Grössenvergleich)."""
    m = np.array(mitte, dtype=float)
    k = VGroup(Rectangle(width=b, height=h, fill_color=farbe, fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(m))
    for i in range(1, linien + 1):
        y = m[1] - h / 2 + h * i / (linien + 1)
        k.add(Line([m[0] - b / 2, y, 0], [m[0] + b / 2, y, 0], stroke_color=UMRISS, stroke_width=1.5, stroke_opacity=0.5))
    n = 7
    w = VGroup(*[RoundedRectangle(width=b * 0.07, height=h * 0.72, corner_radius=b * 0.03, fill_color=KUPFER, fill_opacity=1, stroke_color=UMRISS, stroke_width=1.5
                                  ).move_to(m + P((-0.27 + 0.09 * i) * b, 0)) for i in range(n)])
    return VGroup(k, w)


def hosentasche(mitte, s=1.0):
    """Aufgenähte Jeanstasche (nur die Tasche, kein Mensch). g.oben = Öffnung."""
    m = np.array(mitte, dtype=float)
    pts = [m + P(-0.95 * s, 1.0 * s), m + P(0.95 * s, 1.0 * s), m + P(0.95 * s, -0.5 * s), m + P(0, -1.1 * s), m + P(-0.95 * s, -0.5 * s)]
    tasche = Polygon(*pts, fill_color="#2F5D9B", fill_opacity=1, stroke_color="#1C3C69", stroke_width=5)
    naht = Polygon(*[m + (p - m) * 0.86 for p in pts], stroke_color="#E3B565", stroke_width=3, fill_opacity=0)
    naht = DashedVMobject(naht, num_dashes=44)
    saum = Line(m + P(-0.95 * s, 0.8 * s), m + P(0.95 * s, 0.8 * s), stroke_color="#E3B565", stroke_width=3)
    g = VGroup(tasche, naht, saum)
    g.oben = m + P(0, 1.0 * s)
    return g


# --- Garten -------------------------------------------------------------------------------------------------
class Regner(VGroup):
    """Versenkregner mit zwei Wasserbögen aus Tropfen. an: Funktion 0..1."""

    def __init__(self, fuss, s=1.0, an=None, n=9):
        f = np.array(fuss, dtype=float)
        self.f, self.s, self.an = f, s, an
        kopf = VGroup(Rectangle(width=0.2 * s, height=0.42 * s, fill_color=METALL_D, fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(f + P(0, 0.21 * s)),
                      RoundedRectangle(width=0.4 * s, height=0.16 * s, corner_radius=0.05 * s, fill_color="#30404F", fill_opacity=1, stroke_color=UMRISS, stroke_width=3
                                       ).move_to(f + P(0, 0.48 * s)))
        self.tropfen = [Dot(radius=0.05 * s, color=WASSER) for _ in range(2 * n)]
        for i, d in enumerate(self.tropfen):
            d._seite, d._ph = (1 if i % 2 else -1), (i // 2) / n
        super().__init__(*self.tropfen, kopf)
        self.kopf = kopf
        self.add_updater(lambda m: m._upd())
        self._upd()

    def _upd(self):
        k = 1.0 if self.an is None else float(self.an())
        q = self.f + P(0, 0.5 * self.s)
        for d in self.tropfen:
            u = (uhr() * 0.8 + d._ph) % 1.0
            x = d._seite * 2.1 * self.s * u * (0.4 + 0.6 * k)
            y = (2.6 * u - 3.1 * u * u) * self.s * (0.4 + 0.6 * k)
            d.move_to(q + P(x, y))
            d.set_fill(opacity=k * min(1.0, 4 * u, 3 * (1 - u)))


def ventil(mitte, s=1.0):
    """Bewässerungsventil: Rohrstück mit Ventilkörper und Magnetspule obenauf. g.spule."""
    m = np.array(mitte, dtype=float)
    rohr = Rectangle(width=2.2 * s, height=0.34 * s, fill_color="#3F7FBF", fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(m)
    koerper = RoundedRectangle(width=0.9 * s, height=0.7 * s, corner_radius=0.12 * s, fill_color="#30404F", fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(m + P(0, 0.12 * s))
    spule = RoundedRectangle(width=0.5 * s, height=0.6 * s, corner_radius=0.08 * s, fill_color=KUPFER, fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(m + P(0, 0.72 * s))
    g = VGroup(rohr, koerper, spule)
    g.spule, g.oben = spule, m + P(0, 1.02 * s)
    return g


# --- kleine Zeichen -------------------------------------------------------------------------------------------
def zahnrad(mitte, r=0.45, n=8, farbe=METALL_D):
    m = np.array(mitte, dtype=float)
    pts, w = [], TAU / n
    for k in range(n):
        a = k * w
        for rr, da in ((0.76 * r, -0.27 * w), (r, -0.15 * w), (r, 0.15 * w), (0.76 * r, 0.27 * w)):
            pts.append(m + rr * np.array([np.cos(a + da), np.sin(a + da), 0]))
    rad = Polygon(*pts, fill_color=farbe, fill_opacity=1, stroke_color=UMRISS, stroke_width=3)
    loch = Circle(0.26 * r, fill_color=NAVY, fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(m)
    return VGroup(rad, loch)


def motor_icon(mitte, r=0.45):
    """Motor-Zeichen: Kreis mit M und Welle, dazu ein Drehpfeil. g.pfeil dreht sich (drehen)."""
    m = np.array(mitte, dtype=float)
    welle = Rectangle(width=0.5 * r, height=0.24 * r, fill_color=METALL_D, fill_opacity=1, stroke_color=UMRISS, stroke_width=2).move_to(m + RIGHT * 1.15 * r)
    kreis = Circle(r, fill_color=NAVY2, fill_opacity=1, stroke_color=METALL, stroke_width=5).move_to(m)
    mm = T("M", int(52 * r), METALL, HEAVY).move_to(m)
    pf = Arc(radius=1.3 * r, start_angle=0.6, angle=1.5 * PI, arc_center=m, stroke_color=CYAN, stroke_width=4).add_tip(tip_length=0.16, tip_width=0.16)
    g = VGroup(welle, kreis, mm, pf)
    g.pfeil, g.m = pf, m
    return g


def sonne_icon(mitte, r=0.3):
    m = np.array(mitte, dtype=float)
    return VGroup(Circle(r, fill_color=GELB, fill_opacity=1, stroke_width=0).move_to(m),
                  *[Line(m + 1.3 * r * np.array([np.cos(a), np.sin(a), 0]), m + 1.75 * r * np.array([np.cos(a), np.sin(a), 0]), stroke_color=GELB, stroke_width=5)
                    for a in np.arange(0, TAU, TAU / 8)])


def mond_icon(mitte, r=0.34):
    m = np.array(mitte, dtype=float)
    return VGroup(Circle(r, fill_color="#F3EBD2", fill_opacity=1, stroke_width=0).move_to(m),
                  Circle(r * 0.86, fill_color=NAVY, fill_opacity=1, stroke_width=0).move_to(m + P(0.36 * r, 0.22 * r)))


def wolke_form(mitte, s=1.0, farbe="#1B2D42"):
    m = np.array(mitte, dtype=float)
    return VGroup(*[Ellipse(width=b * s, height=h * s, fill_color=farbe, fill_opacity=0.92, stroke_width=0).move_to(m + P(x * s, y * s))
                    for x, y, b, h in ((0, 0, 2.6, 0.8), (-0.9, -0.12, 1.6, 0.6), (0.95, -0.1, 1.8, 0.62), (0.2, 0.3, 1.5, 0.7))])


def bruch(oben, unten, size=44, farbe=WEISS):
    """Bruch aus zwei Markup-Texten. g.oben, g.strich, g.unten."""
    o, u = MT(oben, size, farbe, HEAVY), MT(unten, size, farbe, HEAVY)
    l = Line(LEFT, RIGHT, stroke_color=farbe, stroke_width=4).set(width=max(o.width, u.width) + 0.24)
    g = VGroup(o, l, u).arrange(DOWN, buff=0.16)
    g.oben, g.strich, g.unten = o, l, u
    return g


def herd_mini(mitte, s=1.0):
    """Induktionsherd klein (Rückverweis Video 18): Glasplatte, Spule darunter, Topf darauf."""
    m = np.array(mitte, dtype=float)
    platte = Line(m + P(-0.9 * s, 0), m + P(0.9 * s, 0), stroke_color=METALL, stroke_width=6)
    spule = VGroup(*[Ellipse(width=0.26 * s, height=0.2 * s, stroke_color=KUPFER, stroke_width=4).move_to(m + P((-0.45 + 0.3 * k) * s, -0.2 * s)) for k in range(4)])
    topf = RoundedRectangle(width=1.0 * s, height=0.6 * s, corner_radius=0.06 * s, fill_color=METALL_D, fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(m + P(0, 0.33 * s))
    griffe = VGroup(*[Line(m + P(dx * 0.5 * s, 0.45 * s), m + P(dx * 0.68 * s, 0.45 * s), stroke_color=UMRISS, stroke_width=6) for dx in (-1, 1)])
    return VGroup(spule, platte, griffe, topf)


def drehen(mob, um, tempo=1.0):
    """mob dreht sich dauernd um den Punkt um (tempo in Umdrehungen je Sekunde, positiv = im Uhrzeigersinn)."""
    um = np.array(um, dtype=float)
    mob.add_updater(lambda m, dt: m.rotate(-TAU * tempo * dt, about_point=um))
    return mob
