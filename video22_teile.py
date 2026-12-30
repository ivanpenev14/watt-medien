"""Watt?! Video 22 (Magnetfeld und Spule: Wie hält Strom ein ganzes Auto fest?): Bausteine.
Waschbär, Schrottplatz mit Kran und Magnetscheibe, Auto, Konservendose, gerader Leiter im Schrägbild mit Kompass und Feldlinien,
Schraube, Spule mit Feld, Eisenkern, Schütz, Magnetventil, Türöffner, Ringkern. Stil wie V18 bis V21.
Bildregel: kein Mensch, keine Hand, kein Firmenlogo; + und − an jeder Gleichspannungsquelle. Farben: Strom orange, Feld cyan, Eisen grau.
Der erste Teil (Standardbausteine) ist aus video21_teile.py übernommen."""
import sys
from pathlib import Path
sys.path.insert(0, "/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad/kanal/werkzeuge")
from watt_manim import *  # noqa: F401,F403

setze_sprechtext(Path(__file__).with_name("video22_sprechtext.txt"))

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
STAHL = "#55606D"
STAHL_D = "#3A434E"
WARM = "#FFD27A"
WASSER = "#4FC3E0"
PELZ = "#8E929C"
PELZ_D = "#565A66"
PELZ_H = "#ECE8E0"
MASKE = "#1D2026"
ERDE = "#2A2420"
ROST = "#8A4B2A"
STROM = ORANGE
FELD = CYAN
NORD = ROT_HELL
SUED = GRUEN


def P(x, y):
    return np.array([x, y, 0], dtype=float)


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


def _glatt(pts, **kw):
    v = VMobject(**kw)
    v.set_points_smoothly([np.array(p, dtype=float) for p in pts] + [np.array(pts[0], dtype=float)])
    return v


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


def mond(mitte, r=0.55):
    m = np.array(mitte, dtype=float)
    schein = VGroup(*[Circle(r * f, stroke_width=0, fill_color=WARM, fill_opacity=0.045).move_to(m) for f in (2.6, 2.1, 1.7, 1.35)])
    scheibe = Circle(r, stroke_width=0, fill_color="#F3EBD2", fill_opacity=1).move_to(m)
    krater = VGroup(*[Circle(r * q, stroke_width=0, fill_color="#D9CFB0", fill_opacity=1).move_to(m + P(x * r, y * r))
                      for x, y, q in ((-0.3, 0.25, 0.2), (0.3, -0.1, 0.14), (-0.1, -0.4, 0.11))])
    return VGroup(schein, scheibe, krater)


def wolke_form(mitte, s=1.0, farbe="#1B2D42"):
    m = np.array(mitte, dtype=float)
    return VGroup(*[Ellipse(width=b * s, height=h * s, fill_color=farbe, fill_opacity=0.92, stroke_width=0).move_to(m + P(x * s, y * s))
                    for x, y, b, h in ((0, 0, 2.6, 0.8), (-0.9, -0.12, 1.6, 0.6), (0.95, -0.1, 1.8, 0.62), (0.2, 0.3, 1.5, 0.7))])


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


def bruch(oben, unten, size=44, farbe=WEISS):
    """Bruch aus zwei Markup-Texten. g.oben, g.strich, g.unten."""
    o, u = MT(oben, size, farbe, HEAVY), MT(unten, size, farbe, HEAVY)
    l = Line(LEFT, RIGHT, stroke_color=farbe, stroke_width=4).set(width=max(o.width, u.width) + 0.24)
    g = VGroup(o, l, u).arrange(DOWN, buff=0.16)
    g.oben, g.strich, g.unten = o, l, u
    return g


def drehen(mob, um, tempo=1.0):
    """mob dreht sich dauernd um den Punkt um (tempo in Umdrehungen je Sekunde, positiv = im Uhrzeigersinn)."""
    um = np.array(um, dtype=float)
    mob.add_updater(lambda m, dt: m.rotate(-TAU * tempo * dt, about_point=um))
    return mob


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



def gleichquelle(mitte, s=1.0, farbe=WEISS, plus_oben=True):
    """Schaltzeichen Gleichspannungsquelle: lange dünne Platte = Plus, kurze dicke = Minus, mit + und − daneben.
    plus_oben=False: umgepolt. g.oben, g.unten (Anschlusspunkte), g.pm (Polzeichen)."""
    m = np.array(mitte, dtype=float)
    v = 1 if plus_oben else -1
    plus = Line(m + P(-0.38 * s, 0.1 * s * v), m + P(0.38 * s, 0.1 * s * v), stroke_color=farbe, stroke_width=5)
    minus = Line(m + P(-0.2 * s, -0.1 * s * v), m + P(0.2 * s, -0.1 * s * v), stroke_color=farbe, stroke_width=11)
    dr = VGroup(Line(m + P(0, 0.1 * s), m + P(0, 0.42 * s), stroke_color=farbe, stroke_width=5),
                Line(m + P(0, -0.1 * s), m + P(0, -0.42 * s), stroke_color=farbe, stroke_width=5))
    pm = polung(m + P(0.62 * s, 0.3 * s * v), m + P(0.62 * s, -0.3 * s * v), GELB, int(30 * s))
    g = VGroup(dr, plus, minus, pm)
    g.oben, g.unten, g.pm = m + P(0, 0.42 * s), m + P(0, -0.42 * s), pm
    return g


def gleichquelle_quer(mitte, s=1.0, farbe=WEISS, plus_links=True):
    """Gleichspannungsquelle liegend (Platten senkrecht). g.links, g.rechts, g.pm."""
    m = np.array(mitte, dtype=float)
    v = -1 if plus_links else 1
    plus = Line(m + P(0.1 * s * v, -0.38 * s), m + P(0.1 * s * v, 0.38 * s), stroke_color=farbe, stroke_width=5)
    minus = Line(m + P(-0.1 * s * v, -0.2 * s), m + P(-0.1 * s * v, 0.2 * s), stroke_color=farbe, stroke_width=11)
    dr = VGroup(Line(m + P(-0.1 * s, 0), m + P(-0.42 * s, 0), stroke_color=farbe, stroke_width=5),
                Line(m + P(0.1 * s, 0), m + P(0.42 * s, 0), stroke_color=farbe, stroke_width=5))
    pm = polung(m + P(0.3 * s * v, 0.62 * s), m + P(-0.3 * s * v, 0.62 * s), GELB, int(30 * s))
    g = VGroup(dr, plus, minus, pm)
    g.links, g.rechts, g.pm = m + P(-0.42 * s, 0), m + P(0.42 * s, 0), pm
    return g


# --- Waschbär ------------------------------------------------------------------------------------------------
def waschbaer_form(fuss, s=1.0, blick=1, phase=0.0, gang=0.0, ohr=0.0, nick=0.0, schweif=0.0):
    """Waschbär von der Seite. fuss = Bodenpunkt unter der Körpermitte. phase/gang: Beinstellung, ohr 0..1: Ohren hoch,
    nick > 0: Kopf nach oben (rad), schweif: -1..1. Grauer Pelz, schwarze Maske, Ringelschwanz."""
    f, b = np.array(fuss, dtype=float), blick
    m = f + P(0, (0.74 + 0.03 * gang * np.sin(2 * phase)) * s)

    def Q(x, y):
        return m + P(b * x * s, y * s)

    def mitte_schwanz(u):
        return np.array([-0.7 - 1.15 * u, 0.12 + 0.6 * u ** 1.4 + 0.13 * schweif * np.sin(PI * 0.9 * u)])

    def breite(u):
        return 0.2 + 0.08 * np.sin(PI * min(1.15 * u, 1.0)) - 0.09 * u
    us = np.linspace(0, 1, 26)
    oben, unten = [], []
    for u in us:
        d = mitte_schwanz(min(u + 0.02, 1.0)) - mitte_schwanz(max(u - 0.02, 0.0))
        d /= np.linalg.norm(d) + 1e-9
        nrm = np.array([-d[1], d[0]])
        c = mitte_schwanz(u)
        oben.append(Q(*(c + nrm * breite(u))))
        unten.append(Q(*(c - nrm * breite(u))))
    spitze = Q(*(mitte_schwanz(1.0) + np.array([-0.1, 0.05])))
    schwanz = Polygon(*oben, spitze, *unten[::-1], fill_color=PELZ, fill_opacity=1, stroke_color=PELZ_D, stroke_width=3)
    ringe = VGroup()
    for a, e in ((4, 7), (10, 13), (16, 19), (22, 25)):
        pts = oben[a:e + 1] + ([spitze] if e == 25 else []) + unten[a:e + 1][::-1]
        ringe.add(Polygon(*pts, fill_color=MASKE, fill_opacity=1, stroke_width=0))
    L = 0.52 * s
    beine_h, beine_v = VGroup(), VGroup()
    for hx, off, vorn in ((-0.55, 0.0, False), (0.42, PI, False), (-0.4, PI, True), (0.57, 0.0, True)):
        a = gang * 0.42 * np.sin(phase + off)
        hip = Q(hx, -0.22)
        ob = RoundedRectangle(width=0.2 * s, height=L, corner_radius=0.09 * s, fill_color=PELZ if vorn else PELZ_D, fill_opacity=1,
                              stroke_color=PELZ_D, stroke_width=3).move_to(hip + DOWN * L / 2)
        un = RoundedRectangle(width=0.22 * s, height=0.2 * s, corner_radius=0.08 * s, fill_color=MASKE, fill_opacity=1,
                              stroke_width=0).move_to(hip + DOWN * (L - 0.1 * s))
        (beine_v if vorn else beine_h).add(VGroup(ob, un).rotate(b * a, about_point=hip))
    koerper = Ellipse(width=1.7 * s, height=0.95 * s, stroke_color=PELZ_D, stroke_width=4, fill_color=PELZ, fill_opacity=1).move_to(m)
    ruecken = Ellipse(width=1.05 * s, height=0.98 * s, stroke_width=0, fill_color=PELZ, fill_opacity=1).move_to(Q(-0.28, 0.04))
    bauch = Ellipse(width=0.9 * s, height=0.3 * s, stroke_width=0, fill_color=PELZ_H, fill_opacity=0.55).move_to(Q(0.05, -0.3))
    H = Q(0.92, 0.42)

    def K(x, y):
        return H + P(b * x * s, y * s)
    o = ohr
    ohr_h = VGroup(Circle(0.15 * s, fill_color=PELZ_D, fill_opacity=1, stroke_color=PELZ_D, stroke_width=3).move_to(K(0.12, 0.36 + 0.05 * o)))
    ohr_v = VGroup(Circle(0.16 * s, fill_color=PELZ, fill_opacity=1, stroke_color=PELZ_D, stroke_width=3).move_to(K(-0.2, 0.33 + 0.06 * o)),
                   Circle(0.08 * s, fill_color=PELZ_H, fill_opacity=1, stroke_width=0).move_to(K(-0.2, 0.33 + 0.06 * o)))
    kopf = Ellipse(width=0.92 * s, height=0.76 * s, stroke_color=PELZ_D, stroke_width=4, fill_color=PELZ, fill_opacity=1).move_to(H)
    backe = Polygon(K(-0.44, -0.02), K(-0.56, -0.3), K(-0.16, -0.36), fill_color=PELZ_H, fill_opacity=1, stroke_color=PELZ_D, stroke_width=3)
    schnauze = Ellipse(width=0.5 * s, height=0.3 * s, stroke_color=PELZ_D, stroke_width=3, fill_color=PELZ_H, fill_opacity=1).move_to(K(0.36, -0.13))
    braue = Ellipse(width=0.52 * s, height=0.16 * s, stroke_width=0, fill_color=PELZ_H, fill_opacity=1).rotate(b * -0.25).move_to(K(0.08, 0.2))
    maske = Ellipse(width=0.5 * s, height=0.26 * s, stroke_width=0, fill_color=MASKE, fill_opacity=1).rotate(b * -0.3).move_to(K(0.1, 0.03))
    nase = Dot(K(0.6, -0.1), radius=0.07 * s, color=MASKE)
    auge = Dot(K(0.16, 0.05), radius=0.06 * s, color=WEISS)
    pupille = Dot(K(0.175, 0.05), radius=0.035 * s, color=UMRISS)
    kopfgr = VGroup(ohr_h, backe, kopf, ohr_v, braue, maske, schnauze, nase, auge, pupille)
    if abs(nick) > 1e-6:
        kopfgr.rotate(b * nick, about_point=Q(0.62, 0.3))
    return VGroup(schwanz, ringe, beine_h, koerper, ruecken, bauch, beine_v, kopfgr)


class Waschbaer:
    """Waschbär mit Trackern: x (Ort), gang (0..1), ohr (0..1), nick (Kopf hoch > 0), y (Hüpfer). self.mob in die Szene legen.
    Der Schwanz pendelt immer leicht, die Beinphase folgt dem Ort. maul(): Punkt vor der Schnauze (für die Dose)."""

    def __init__(self, x, boden, s=0.75, blick=1):
        self.x, self.gang, self.ohr, self.nick, self.y = ValueTracker(x), ValueTracker(0.0), ValueTracker(0.0), ValueTracker(0.0), ValueTracker(0.0)
        self.boden, self.s, self.blick = boden, s, blick
        self.mob = always_redraw(self.bau)

    def bau(self):
        x = self.x.get_value()
        t = uhr()
        zucken = 0.25 * max(0.0, np.sin(TAU * 0.29 * t)) ** 8
        return waschbaer_form([x, self.boden + self.y.get_value(), 0], self.s, self.blick, phase=TAU * x / (1.05 * self.s), gang=self.gang.get_value(),
                              ohr=self.ohr.get_value() + zucken, nick=self.nick.get_value() + 0.02 * np.sin(TAU * 0.35 * t),
                              schweif=0.6 * np.sin(TAU * 0.4 * t))

    def maul(self):
        s, b = self.s, self.blick
        hals = np.array([self.x.get_value() + b * 0.62 * s, self.boden + self.y.get_value() + (0.74 + 0.3) * s, 0])
        w = b * self.nick.get_value()
        v = np.array([b * 1.03 * s, -0.02 * s, 0])
        return hals + np.array([v[0] * np.cos(w) - v[1] * np.sin(w), v[0] * np.sin(w) + v[1] * np.cos(w), 0])

    def schnauze_x(self):
        return self.x.get_value() + self.blick * 1.55 * self.s


def dose_form(s=1.0):
    """Leere Konservendose (Stahlblech), stehend, Mitte im Ursprung. Rillen, offener Deckelrand."""
    b, h = 0.36 * s, 0.46 * s
    rumpf = RoundedRectangle(width=b, height=h, corner_radius=0.03 * s, fill_color="#C9D2DB", fill_opacity=1, stroke_color=UMRISS, stroke_width=2.5)
    rillen = VGroup(*[Line(P(-b / 2 + 0.02 * s, y * s), P(b / 2 - 0.02 * s, y * s), stroke_color=METALL_D, stroke_width=2.5) for y in (-0.1, 0.0, 0.1)])
    rand_o = Line(P(-b / 2, h / 2 - 0.04 * s), P(b / 2, h / 2 - 0.04 * s), stroke_color=METALL_D, stroke_width=3)
    rand_u = Line(P(-b / 2, -h / 2 + 0.04 * s), P(b / 2, -h / 2 + 0.04 * s), stroke_color=METALL_D, stroke_width=3)
    glanz = Line(P(-b / 2 + 0.07 * s, -h / 2 + 0.08 * s), P(-b / 2 + 0.07 * s, h / 2 - 0.08 * s), stroke_color=WEISS, stroke_width=3, stroke_opacity=0.7)
    return VGroup(rumpf, rillen, rand_o, rand_u, glanz)


# --- Schrottplatz, Kran, Auto -----------------------------------------------------------------------------------
def auto_form(mitte_unten, s=1.0, farbe="#4E86A6"):
    """Altes Auto von der Seite, ohne Marke: Karosserie, Fenster, Räder, Rost. mitte_unten = Bodenpunkt unter der Mitte.
    g.dach = Mitte der Dachoberkante."""
    f = np.array(mitte_unten, dtype=float)

    def A(x, y):
        return f + P(x * s, y * s)
    karosse = Polygon(A(-1.8, 0.3), A(-1.8, 0.74), A(-1.5, 0.88), A(-0.98, 0.93), A(-0.62, 1.36), A(0.56, 1.36), A(1.02, 0.93), A(1.62, 0.84),
                      A(1.8, 0.68), A(1.8, 0.3), fill_color=farbe, fill_opacity=1, stroke_color=UMRISS, stroke_width=4).round_corners(0.07 * s)
    f1 = Polygon(A(0.03, 1.27), A(0.5, 1.27), A(0.84, 0.95), A(0.03, 0.95), fill_color="#16283A", fill_opacity=1, stroke_color=UMRISS, stroke_width=2.5)
    f2 = Polygon(A(-0.56, 1.27), A(-0.08, 1.27), A(-0.08, 0.95), A(-0.83, 0.95), fill_color="#16283A", fill_opacity=1, stroke_color=UMRISS, stroke_width=2.5)
    tuer = VGroup(Line(A(-0.02, 0.93), A(-0.02, 0.36), stroke_color=UMRISS, stroke_width=2.5, stroke_opacity=0.7),
                  Line(A(0.2, 0.8), A(0.42, 0.8), stroke_color=UMRISS, stroke_width=3))
    rost = VGroup(Ellipse(width=0.42 * s, height=0.16 * s, fill_color=ROST, fill_opacity=0.9, stroke_width=0).move_to(A(-1.25, 0.58)),
                  Ellipse(width=0.3 * s, height=0.13 * s, fill_color=ROST, fill_opacity=0.9, stroke_width=0).move_to(A(1.3, 0.52)),
                  Ellipse(width=0.24 * s, height=0.1 * s, fill_color=ROST, fill_opacity=0.9, stroke_width=0).move_to(A(0.5, 0.5)))
    licht = RoundedRectangle(width=0.14 * s, height=0.2 * s, corner_radius=0.04 * s, fill_color="#DCE6F0", fill_opacity=0.9, stroke_color=UMRISS,
                             stroke_width=2).move_to(A(1.7, 0.7))
    stoss = Line(A(-1.8, 0.36), A(1.8, 0.36), stroke_color=UMRISS, stroke_width=3, stroke_opacity=0.6)
    raeder = VGroup()
    for x in (-1.1, 1.1):
        raeder.add(Circle(0.36 * s, fill_color=NAVY, fill_opacity=1, stroke_width=0).move_to(A(x, 0.34)),
                   Circle(0.3 * s, fill_color="#1B222B", fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(A(x, 0.3)),
                   Circle(0.13 * s, fill_color=METALL_D, fill_opacity=1, stroke_color=UMRISS, stroke_width=2).move_to(A(x, 0.3)))
    g = VGroup(karosse, f1, f2, tuer, rost, licht, stoss, raeder)
    g.dach, g.karosse = A(0, 1.36), karosse
    g.dach_jetzt = lambda: np.array([karosse.get_center()[0] + 0.0, karosse.get_top()[1], 0])
    return g


def pressauto(mitte_unten, b=3.3, h=0.62, farbe="#7A6A4A"):
    """Flach gepresstes Auto für den Stapel."""
    f = np.array(mitte_unten, dtype=float)
    k = RoundedRectangle(width=b, height=h, corner_radius=0.1, fill_color=farbe, fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(f + P(0, h / 2))
    falten = VGroup(*[Line(f + P(x * b, 0.1 * h + 0.25 * h * ((i * 7) % 3)), f + P((x + 0.09) * b, 0.75 * h - 0.12 * h * (i % 2)), stroke_color=UMRISS,
                           stroke_width=2.5, stroke_opacity=0.6) for i, x in enumerate((-0.4, -0.27, -0.1, 0.05, 0.2, 0.33))])
    fenster = RoundedRectangle(width=0.36 * b, height=0.14 * h, corner_radius=0.03, fill_color="#16283A", fill_opacity=1, stroke_width=0).move_to(f + P(0.02 * b, 0.8 * h))
    raeder = VGroup(*[Ellipse(width=0.5, height=0.32, fill_color="#1B222B", fill_opacity=1, stroke_color=UMRISS, stroke_width=2).move_to(f + P(x * b, 0.18)) for x in (-0.3, 0.3)])
    return VGroup(raeder, k, falten, fenster)


def schrottplatz(y=-2.6):
    """Boden, ferne Schrotthaufen und Zaun. Alles hinter den Figuren."""
    boden = Rectangle(width=15.2, height=1.9, fill_color=ERDE, fill_opacity=1, stroke_width=0).move_to([0, y - 0.95, 0])
    kante = Line([-7.6, y, 0], [7.6, y, 0], stroke_color="#5A5048", stroke_width=4)
    spuren = VGroup(*[Line([x, y - 0.5 - 0.3 * (i % 2), 0], [x + 1.6, y - 0.5 - 0.3 * (i % 2), 0], stroke_color="#3A322C", stroke_width=5) for i, x in enumerate((-6.8, -3.9, -0.8, 2.2, 4.9))])
    fern = VGroup(Polygon([-7.6, y, 0], [-6.9, y + 1.2, 0], [-5.6, y + 1.65, 0], [-4.4, y + 1.1, 0], [-3.6, y + 1.4, 0], [-2.5, y, 0], fill_color="#101C2A", fill_opacity=1, stroke_width=0),
                  Polygon([-1.6, y, 0], [-0.7, y + 0.9, 0], [0.4, y + 1.25, 0], [1.3, y + 0.7, 0], [1.9, y, 0], fill_color="#101C2A", fill_opacity=1, stroke_width=0),
                  Polygon([2.6, y, 0], [3.5, y + 1.3, 0], [4.9, y + 1.8, 0], [6.3, y + 1.2, 0], [7.6, y + 1.5, 0], [7.6, y, 0], fill_color="#101C2A", fill_opacity=1, stroke_width=0))
    zaun = VGroup(*[Line([x, y, 0], [x, y + 0.95, 0], stroke_color="#33414F", stroke_width=4) for x in np.arange(-7.2, 7.4, 1.2)],
                  *[Line([-7.6, y + h, 0], [7.6, y + h, 0], stroke_color="#33414F", stroke_width=2.5) for h in (0.35, 0.65, 0.95)])
    return VGroup(fern, zaun, boden, spuren, kante)


def haufen(fuss, b=2.4, h=0.9, seed=3):
    """Kleiner Schrotthaufen im Vordergrund: Hügel mit Blechteilen, Rohr und Rad."""
    f = np.array(fuss, dtype=float)
    rng = np.random.default_rng(seed)
    hg = Polygon(f + P(-b / 2, 0), f + P(-b * 0.32, h * 0.62), f + P(-b * 0.08, h), f + P(b * 0.2, h * 0.8), f + P(b * 0.4, h * 0.4), f + P(b / 2, 0),
                 fill_color="#3B4048", fill_opacity=1, stroke_color=UMRISS, stroke_width=3)
    teile = VGroup()
    for i in range(7):
        x, y = rng.uniform(-0.36, 0.36) * b, rng.uniform(0.12, 0.62) * h
        if abs(x) / b > 0.3:
            y *= 0.5
        farbe = ["#6E7884", "#8A4B2A", "#566371", "#7A6A4A", "#4E86A6"][i % 5]
        teile.add(Rectangle(width=rng.uniform(0.25, 0.5), height=rng.uniform(0.08, 0.16), fill_color=farbe, fill_opacity=1, stroke_color=UMRISS,
                            stroke_width=2).rotate(rng.uniform(-0.7, 0.7)).move_to(f + P(x, y)))
    rad = VGroup(Circle(0.2, fill_color="#1B222B", fill_opacity=1, stroke_color=UMRISS, stroke_width=2), Circle(0.08, fill_color=METALL_D, fill_opacity=1, stroke_width=0)
                 ).move_to(f + P(-b * 0.22, 0.2))
    return VGroup(hg, teile, rad)


def magnetscheibe(unten, s=1.0, an=0.0):
    """Runde Lasthebemagnet-Scheibe von der Seite: Stahlgehäuse, glatte Haftfläche unten, drei Ketten zum Ring.
    unten = Mitte der Unterkante. an 0..1: Kontrollleuchte und Schimmer an der Haftfläche. g.ring (Punkt)."""
    u = np.array(unten, dtype=float)
    B, H = 2.1 * s, 0.42 * s
    koerper = RoundedRectangle(width=B, height=H, corner_radius=0.08 * s, fill_color=STAHL, fill_opacity=1, stroke_color=UMRISS, stroke_width=4).move_to(u + P(0, H / 2))
    flaeche = Rectangle(width=B * 0.94, height=0.08 * s, fill_color=EISEN, fill_opacity=1, stroke_width=0).move_to(u + P(0, 0.06 * s))
    rippe = Line(u + P(-B / 2 + 0.06 * s, H * 0.62), u + P(B / 2 - 0.06 * s, H * 0.62), stroke_color=STAHL_D, stroke_width=3)
    kappe = RoundedRectangle(width=1.0 * s, height=0.2 * s, corner_radius=0.05 * s, fill_color=STAHL_D, fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(u + P(0, H + 0.1 * s))
    ring = u + P(0, H + 0.8 * s)
    ketten = VGroup(*[Line(u + P(x * s, H + (0.2 * s if x == 0 else 0)), ring, stroke_color=METALL_D, stroke_width=4) for x in (-0.8, 0.0, 0.8)])
    oese = Circle(0.09 * s, stroke_color=METALL, stroke_width=4, fill_color=NAVY, fill_opacity=1).move_to(ring)
    a = float(np.clip(an, 0, 1))
    lampe = Dot(u + P(0.3 * s, H + 0.1 * s), radius=0.055 * s, color=interpolate_color(ManimColor("#2A3440"), ManimColor(GELB), a))
    g = VGroup(ketten, oese, koerper, rippe, flaeche, kappe, lampe)
    # immer gleich viele Teile (always_redraw: wechselnde Teilezahl bringt die Zeichenreihenfolge während einer Animation durcheinander)
    t = uhr()
    g.add(Rectangle(width=B * 0.94, height=0.06 * s, fill_color=FELD, fill_opacity=0.55 * a, stroke_width=0).move_to(u + P(0, -0.02 * s)))
    for i in range(9):
        x = (-0.42 + 0.105 * i) * B
        l = (0.12 + 0.07 * np.sin(TAU * 0.9 * t + 1.3 * i)) * s * max(a, 0.02)
        g.add(Line(u + P(x, -0.05 * s), u + P(x, -0.05 * s - l), stroke_color=FELD, stroke_width=3, stroke_opacity=0.7 * a))
    g.ring = ring
    return g


class Kran:
    """Ausleger mit Laufkatze, Seil und Magnetscheibe. Tracker: x (Laufkatze), tief (Ausleger-Unterkante bis Scheiben-Unterkante), an (0..1).
    self.fest (Turm, Ausleger, Kabine ohne sichtbare Person) und self.haenger (bewegt) in die Szene legen. unter(): Mitte der Haftfläche."""

    def __init__(self, x=0.0, tief=2.0, y_ausleger=2.75, s=1.0, turm_x=6.7, boden=-2.6):
        self.x, self.tief, self.an = ValueTracker(x), ValueTracker(tief), ValueTracker(0.0)
        self.ya, self.s = y_ausleger, s
        ya = y_ausleger
        gurt = VGroup(Line([-7.6, ya + 0.14, 0], [7.6, ya + 0.14, 0], stroke_color="#6B7480", stroke_width=6),
                      Line([-7.6, ya - 0.14, 0], [7.6, ya - 0.14, 0], stroke_color="#6B7480", stroke_width=6))
        streben = VGroup()
        xs = np.arange(-7.6, 7.61, 0.56)
        for i, x0 in enumerate(xs[:-1]):
            a, b = (ya - 0.14, ya + 0.14) if i % 2 == 0 else (ya + 0.14, ya - 0.14)
            streben.add(Line([x0, a, 0], [xs[i + 1], b, 0], stroke_color="#4E5763", stroke_width=3))
        turm = VGroup(Rectangle(width=0.5, height=ya - boden, fill_color="#3C4652", fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to([turm_x, (ya + boden) / 2, 0]))
        for k in range(8):
            yk = boden + (ya - boden) * (k + 0.5) / 8
            turm.add(Line([turm_x - 0.25, yk - 0.3, 0], [turm_x + 0.25, yk + 0.3, 0], stroke_color="#56616E", stroke_width=3))
        kab_m = np.array([turm_x - 0.95, ya - 0.85, 0])
        kabine = VGroup(RoundedRectangle(width=1.3, height=1.0, corner_radius=0.08, fill_color="#D9A441", fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(kab_m),
                        RoundedRectangle(width=0.8, height=0.5, corner_radius=0.05, fill_color=WARM, fill_opacity=0.85, stroke_color=UMRISS, stroke_width=3).move_to(kab_m + P(-0.12, 0.1)),
                        Line(kab_m + P(-0.65, -0.3), kab_m + P(0.65, -0.3), stroke_color=UMRISS, stroke_width=2.5, stroke_opacity=0.6))
        self.fenster = kabine[1]
        self.fest = VGroup(turm, streben, gurt, kabine)
        self.haenger = always_redraw(self._haenger)

    def pendel(self):
        return 0.03 * np.sin(TAU * 0.21 * uhr()) * min(1.0, self.tief.get_value() / 2.0)

    def unter(self):
        return np.array([self.x.get_value() + self.pendel(), self.ya - 0.14 - self.tief.get_value(), 0])

    def _haenger(self):
        x, ya = self.x.get_value(), self.ya
        katze = VGroup(RoundedRectangle(width=0.7, height=0.26, corner_radius=0.05, fill_color="#3C4652", fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to([x, ya - 0.3, 0]),
                       *[Circle(0.08, fill_color=METALL_D, fill_opacity=1, stroke_color=UMRISS, stroke_width=2).move_to([x + dx, ya - 0.14, 0]) for dx in (-0.22, 0.22)])
        sch = magnetscheibe(self.unter(), self.s, self.an.get_value())
        seil = VGroup(*[Line([x + dx, ya - 0.43, 0], sch.ring, stroke_color=METALL_D, stroke_width=3) for dx in (-0.08, 0.08)])
        return VGroup(seil, katze, sch)


# --- Feldlinien -----------------------------------------------------------------------------------------------
class Feldbahn(VGroup):
    """Feldlinie als Linienzug mit laufenden Pfeilspitzen (zeigen die Richtung). punkte: dichte Punktfolge in Feldrichtung.
    an: Zahl oder Funktion 0..1 (Deckkraft), tempo in Einheiten je Sekunde, geschlossen: Ring."""

    def __init__(self, punkte, n=2, tempo=0.7, an=1.0, farbe=FELD, sw=4, geschlossen=True, tri=0.17, phase=0.0, deck=0.85, rand=0.35, glatt=False):
        pts = np.array([np.array(p, dtype=float) for p in punkte])
        if geschlossen:
            pts = np.vstack([pts, pts[:1]])
        self.pts, self.an, self.tempo, self.geschlossen, self.deck, self.rand, self.phase = pts, an, tempo, geschlossen, deck, rand, phase
        seg = np.linalg.norm(np.diff(pts, axis=0), axis=1)
        self.cum = np.concatenate([[0], np.cumsum(seg)])
        self.L = float(self.cum[-1])
        self.linie = VMobject(stroke_color=farbe, stroke_width=sw)
        (self.linie.set_points_smoothly if glatt else self.linie.set_points_as_corners)(list(pts))
        self.koepfe = []
        for _ in range(n):
            k = Triangle(fill_color=farbe, fill_opacity=1, stroke_width=0).set(height=tri)
            k._w = 0.0
            self.koepfe.append(k)
        super().__init__(self.linie, *self.koepfe)
        self.add_updater(lambda m: m._upd())
        self._upd()

    def ort(self, s):
        s = s % self.L if self.geschlossen else float(np.clip(s, 0, self.L))
        k = min(int(np.searchsorted(self.cum, s, side="right")) - 1, len(self.pts) - 2)
        a = (s - self.cum[k]) / max(self.cum[k + 1] - self.cum[k], 1e-9)
        return self.pts[k] + a * (self.pts[k + 1] - self.pts[k]), self.pts[k + 1] - self.pts[k]

    def _upd(self):
        a = float(np.clip(self.an() if callable(self.an) else self.an, 0, 1))
        self.linie.set_stroke(opacity=self.deck * a)
        n = len(self.koepfe)
        for i, k in enumerate(self.koepfe):
            s = (uhr() * self.tempo + (i / n + self.phase) * self.L) % self.L
            p, d = self.ort(s)
            w = np.arctan2(d[1], d[0]) - PI / 2
            k.rotate(w - k._w)
            k._w = w
            k.move_to(p)
            op = a
            if not self.geschlossen:
                op *= min(1.0, s / self.rand, (self.L - s) / self.rand)
            k.set_fill(opacity=max(0.0, op))


def ellipse_punkte(mitte, r, k=1.0, richtung=1, n=72, start=0.0):
    """Punkte auf einer Ellipse (Kreis im Schrägbild: k < 1). richtung +1: gegen den Uhrzeigersinn."""
    m = np.array(mitte, dtype=float)
    return [m + P(r * np.cos(start + richtung * TAU * i / n), k * r * np.sin(start + richtung * TAU * i / n)) for i in range(n)]


def kompass(mitte, r=0.42, k=1.0, winkel=PI / 2):
    """Kompass (im Schrägbild k < 1): Dose, Nadel mit rotem Nordende. winkel: Richtung des Nordendes in der Plattenebene."""
    m = np.array(mitte, dtype=float)
    dose = Ellipse(width=2 * r, height=2 * r * k, fill_color="#E9EEF3", fill_opacity=1, stroke_color=METALL_D, stroke_width=4).move_to(m)
    innen = Ellipse(width=1.72 * r, height=1.72 * r * k, fill_color="#F7FAFC", fill_opacity=1, stroke_color=METALL, stroke_width=2).move_to(m)

    def pt(w, l):
        return m + P(l * np.cos(w), k * l * np.sin(w))
    nord = Polygon(pt(winkel, 0.86 * r), pt(winkel + PI / 2, 0.2 * r), pt(winkel - PI / 2, 0.2 * r), fill_color="#E5372D", fill_opacity=1, stroke_color=UMRISS, stroke_width=1)
    sued = Polygon(pt(winkel + PI, 0.86 * r), pt(winkel + PI / 2, 0.2 * r), pt(winkel - PI / 2, 0.2 * r), fill_color="#3D4A5C", fill_opacity=1, stroke_color=UMRISS, stroke_width=1)
    achse = Dot(m, radius=0.05 * r / 0.42, color=UMRISS)
    return VGroup(dose, innen, sued, nord, achse)


def strom_rein(mitte, r=0.24, farbe=STROM):
    """Leiterquerschnitt, Strom vom Betrachter weg: Kreis mit Kreuz."""
    m = np.array(mitte, dtype=float)
    return VGroup(Circle(r, fill_color=NAVY2, fill_opacity=1, stroke_color=farbe, stroke_width=5).move_to(m),
                  Line(m + P(-0.6 * r, -0.6 * r), m + P(0.6 * r, 0.6 * r), stroke_color=farbe, stroke_width=5),
                  Line(m + P(-0.6 * r, 0.6 * r), m + P(0.6 * r, -0.6 * r), stroke_color=farbe, stroke_width=5))


def strom_raus(mitte, r=0.24, farbe=STROM):
    """Leiterquerschnitt, Strom auf den Betrachter zu: Kreis mit Punkt."""
    m = np.array(mitte, dtype=float)
    return VGroup(Circle(r, fill_color=NAVY2, fill_opacity=1, stroke_color=farbe, stroke_width=5).move_to(m), Dot(m, radius=0.3 * r, color=farbe))


def schraube_seite(kopf_mitte, s=1.0, phase=0.0, farbe=METALL):
    """Schraube von der Seite, Spitze nach unten. phase verschiebt die Gewindegänge (sieht aus wie Drehen)."""
    c = np.array(kopf_mitte, dtype=float)
    kopf = RoundedRectangle(width=0.62 * s, height=0.2 * s, corner_radius=0.06 * s, fill_color=farbe, fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(c)
    schaft = Polygon(c + P(-0.14 * s, -0.1 * s), c + P(0.14 * s, -0.1 * s), c + P(0.14 * s, -1.0 * s), c + P(0, -1.25 * s), c + P(-0.14 * s, -1.0 * s),
                     fill_color=METALL_D, fill_opacity=1, stroke_color=UMRISS, stroke_width=3)
    gew = VGroup()
    p = 0.18 * s
    for i in range(-1, 6):   # immer 7 Linien, die ausserhalb des Schafts unsichtbar (feste Teilezahl für always_redraw)
        y0 = -0.16 * s - (i + (phase % 1.0)) * p
        drin = -1.0 * s < y0 - 0.08 * s and y0 < -0.12 * s
        yz = y0 if drin else -0.5 * s
        gew.add(Line(c + P(-0.17 * s, yz), c + P(0.17 * s, yz - 0.08 * s), stroke_color=WEISS, stroke_width=3, stroke_opacity=1.0 if drin else 0.0))
    return VGroup(schaft, gew, kopf)


def schraube_kopf(mitte, r=0.34, winkel=0.0, farbe=METALL):
    """Schraubenkopf von oben (Blick auf den Kreuzschlitz)."""
    m = np.array(mitte, dtype=float)
    kopf = Circle(r, fill_color=farbe, fill_opacity=1, stroke_color=UMRISS, stroke_width=4).move_to(m)
    schlitz = VGroup(*[Line(m + 0.66 * r * np.array([np.cos(winkel + q), np.sin(winkel + q), 0]), m - 0.66 * r * np.array([np.cos(winkel + q), np.sin(winkel + q), 0]),
                            stroke_color=UMRISS, stroke_width=6) for q in (0, PI / 2)])
    return VGroup(kopf, schlitz)


# --- Spule ----------------------------------------------------------------------------------------------------
class Spule(VGroup):
    """Zylinderspule von der Seite. hinten: Drahtstücke hinter dem Kern (dunkel), vorn: Drahtstücke vor dem Kern (hell).
    Der Strom tritt links oben ein und läuft vorn nach unten: Feld im Inneren nach rechts, Nordpol rechts.
    self.hinten, self.vorn (je n Linien), self.p_ein (links oben), self.p_aus (rechts unten), self.m, self.L, self.R."""

    def __init__(self, mitte, L=4.0, R=0.8, n=8, farbe=KUPFER, sw=9):
        m = np.array(mitte, dtype=float)
        self.m, self.L, self.R, self.n = m, L, R, n
        p = L / n
        self.hinten, self.vorn = VGroup(), VGroup()
        for i in range(n):
            x0 = m[0] - L / 2 + i * p
            self.vorn.add(Line([x0 + 0.08 * p, m[1] + R, 0], [x0 + 0.58 * p, m[1] - R, 0], stroke_color=farbe, stroke_width=sw))
            self.hinten.add(Line([x0 + 0.58 * p, m[1] - R, 0], [x0 + 1.08 * p, m[1] + R, 0], stroke_color="#8A5226", stroke_width=sw * 0.7))
        self.p_ein = np.array([m[0] - L / 2 + 0.08 * p, m[1] + R, 0])
        self.p_aus = np.array([m[0] + L / 2 + 0.08 * p, m[1] + R, 0])
        super().__init__(self.hinten, self.vorn)

    def pfeile(self, farbe=WEISS, g=0.2):
        """Kleine Strompfeile auf den vorderen Drahtstücken (zeigen nach unten)."""
        gr = VGroup()
        for l in self.vorn:
            d = l.get_end() - l.get_start()
            t = Triangle(fill_color=farbe, fill_opacity=1, stroke_width=0).set(height=g).rotate(np.arctan2(d[1], d[0]) - PI / 2).move_to(l.get_center())
            gr.add(t)
        return gr


def spulenfeld(mitte, L, R, an=1.0, innen=(0.0,), schleifen=((0.3, 1.35, 0.7), (0.55, 2.1, 1.3)), tempo=0.8, sw=4, n_pfeile=2):
    """Feldlinien einer Spule: im Inneren gerade nach rechts, aussen in Bögen zurück (wie beim Stabmagneten).
    schleifen: (Anteil von R für die Höhe innen, Bogenhöhe, Überstand). Gibt eine VGroup aus Feldbahnen zurück."""
    m = np.array(mitte, dtype=float)
    g = VGroup()
    for q in innen:
        pts = [m + P(x, q * R) for x in np.linspace(-L / 2 - 1.5, L / 2 + 1.5, 40)]
        g.add(Feldbahn(pts, n=2, tempo=tempo, an=an, geschlossen=False, sw=sw, rand=0.6))
    for i, (q, hb, ue) in enumerate(schleifen):
        for sg in (1, -1):
            # geschlossene, längliche Schleife (Superellipse): flache Seite im Spuleninneren (Feld nach rechts), aussen im Bogen zurück
            y0, a_, b_ = m[1] + sg * q * R, L / 2 + ue, hb / 2
            pts = []
            for w in np.linspace(-PI / 2, 1.5 * PI, 120, endpoint=False):
                c, s_ = np.cos(w), np.sin(w)
                pts.append(np.array([m[0] + a_ * np.sign(c) * abs(c) ** 0.8, y0 + sg * (b_ + b_ * np.sign(s_) * abs(s_) ** 0.8), 0]))
            g.add(Feldbahn(pts, n=n_pfeile, tempo=tempo, an=an, geschlossen=True, sw=sw, phase=0.13 * i))
    return g


def stabmagnet(mitte, b=2.4, h=0.6):
    """Stabmagnet: links Südpol (grün), rechts Nordpol (rot), mit S und N."""
    m = np.array(mitte, dtype=float)
    s = Rectangle(width=b / 2, height=h, fill_color=SUED, fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(m + P(-b / 4, 0))
    n = Rectangle(width=b / 2, height=h, fill_color=NORD, fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(m + P(b / 4, 0))
    return VGroup(s, n, T("S", int(34 * h / 0.6), NAVY, HEAVY).move_to(s), T("N", int(34 * h / 0.6), NAVY, HEAVY).move_to(n))


def eisenkern(mitte, b, h, farbe=EISEN):
    m = np.array(mitte, dtype=float)
    k = VGroup(RoundedRectangle(width=b, height=h, corner_radius=0.06, fill_color=farbe, fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(m))
    for q in (-0.25, 0.0, 0.25):
        k.add(Line(m + P(-b / 2 + 0.08, q * h), m + P(b / 2 - 0.08, q * h), stroke_color=EISEN_D, stroke_width=2, stroke_opacity=0.8))
    return k


def feder(a, b, n=6, breite=0.14, farbe=METALL, sw=4):
    """Zickzack-Feder von a nach b."""
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    d = b - a
    l = np.linalg.norm(d)
    e = d / max(l, 1e-9)
    q = np.array([-e[1], e[0], 0])
    pts = [a, a + e * 0.08 * l]
    for i in range(n):
        pts.append(a + e * (0.08 + 0.84 * (i + 0.5) / n) * l + q * breite * (1 if i % 2 == 0 else -1))
    pts += [a + e * 0.92 * l, b]
    return VMobject(stroke_color=farbe, stroke_width=sw).set_points_as_corners(pts)


def wicklung_schnitt(mitte, b, h, nx=5, ny=3, farbe=KUPFER):
    """Spule im Schnitt: Feld mit Drahtquerschnitten."""
    m = np.array(mitte, dtype=float)
    g = VGroup(RoundedRectangle(width=b, height=h, corner_radius=0.04, fill_color="#5C3517", fill_opacity=1, stroke_color=UMRISS, stroke_width=2.5).move_to(m))
    r = min(b / nx, h / ny) * 0.36
    for i in range(nx):
        for j in range(ny):
            g.add(Circle(r, fill_color=farbe, fill_opacity=1, stroke_width=0).move_to(m + P((i - (nx - 1) / 2) * b / nx, (j - (ny - 1) / 2) * h / ny)))
    return g


def ringkern(mitte, b=3.4, h=2.6, d=0.55, n=9, farbe=KUPFER):
    """Geschlossener Eisenkern (Rahmen) mit einer Spule auf dem linken Schenkel. g.kern, g.w, g.p_o, g.p_u (Anschlüsse links),
    g.bahn (Punkte der mittleren Feldlinie, im Uhrzeigersinn)."""
    m = np.array(mitte, dtype=float)
    aussen = RoundedRectangle(width=b, height=h, corner_radius=0.08, fill_color=EISEN, fill_opacity=1, stroke_color=UMRISS, stroke_width=4).move_to(m)
    innen = Rectangle(width=b - 2 * d, height=h - 2 * d, fill_color=NAVY, fill_opacity=1, stroke_color=UMRISS, stroke_width=4).move_to(m)
    fh = h - 2 * d - 0.3
    w = VGroup()
    ab = fh / n
    for i in range(n):
        y = m[1] + fh / 2 - ab * (i + 0.5)
        w.add(RoundedRectangle(width=d + 0.34, height=min(0.22, ab * 0.74), corner_radius=min(0.22, ab * 0.74) / 2.05, fill_color=farbe, fill_opacity=1,
                               stroke_color=UMRISS, stroke_width=2).move_to([m[0] - (b - d) / 2, y, 0]))
    g = VGroup(aussen, innen, w)
    bw, bh, r = b - d, h - d, 0.25
    x0, x1, y0, y1 = m[0] - bw / 2, m[0] + bw / 2, m[1] - bh / 2, m[1] + bh / 2
    pts = []
    for (cx, cy, w0) in ((x0 + r, y1 - r, PI), (x1 - r, y1 - r, PI / 2), (x1 - r, y0 + r, 0), (x0 + r, y0 + r, -PI / 2)):
        pts += [np.array([cx + r * np.cos(w0 - q), cy + r * np.sin(w0 - q), 0]) for q in np.linspace(0, PI / 2, 8)]
    dicht = []
    for a_, b_ in zip(pts, pts[1:] + pts[:1]):
        nn = max(1, int(np.linalg.norm(b_ - a_) / 0.08))
        dicht += [a_ + (b_ - a_) * j / nn for j in range(nn)]
    g.kern, g.w, g.bahn = aussen, w, dicht
    g.p_o, g.p_u = np.array([m[0] - b / 2 - 0.02, w[0].get_y(), 0]), np.array([m[0] - b / 2 - 0.02, w[-1].get_y(), 0])
    return g


# --- Beispiele von heute: Schütz, Magnetventil, Türöffner (Schnittbilder, lokal x -1.9..1.9, y 0..3.2) -----------------
def _Q(o, s):
    o = np.array(o, dtype=float)
    return lambda x, y: o + P(s * x, s * y)


def _re(Q, x0, x1, y0, y1, farbe, rand=UMRISS, sw=2.5, deck=1.0):
    a, b = Q(x0, y0), Q(x1, y1)
    return Rectangle(width=abs(b[0] - a[0]), height=abs(b[1] - a[1]), fill_color=farbe, fill_opacity=deck, stroke_color=rand, stroke_width=sw).move_to((a + b) / 2)


def _spule_block(Q, s, x, y, b, h, nx, ny, an):
    g = VGroup(wicklung_schnitt(Q(x, y), b * s, h * s, nx, ny))
    g.add(Rectangle(width=b * s, height=h * s, fill_color=GELB, fill_opacity=0.38 * an, stroke_color=GELB, stroke_width=4, stroke_opacity=min(1.0, an)).move_to(Q(x, y)))
    return g


def schuetz_form(o, s=1.0, z=0.0, an=0.0, eisen_rand=UMRISS):
    """Schütz im Schnitt: unten Eisenkern mit Spule, darüber der Anker (z = 1: angezogen), Stange, Kontaktbrücke, feste Kontakte, Feder."""
    Q = _Q(o, s)
    g = VGroup()
    ya = 1.59 - 0.4 * z
    yb = ya + 1.36
    g.add(Line(Q(0, ya + 0.14), Q(0, yb - 0.08), stroke_color=METALL, stroke_width=5 * s))
    g.add(feder(Q(0, 2.2), Q(0, yb - 0.08), n=5, breite=0.17 * s, sw=3.5 * s))
    g.add(_re(Q, -1.2, 1.2, 0, 0.3, EISEN), _re(Q, -1.2, -0.9, 0.3, 1.05, EISEN), _re(Q, -0.25, 0.25, 0.3, 1.05, EISEN), _re(Q, 0.9, 1.2, 0.3, 1.05, EISEN))
    for sx in (-1, 1):
        g.add(_spule_block(Q, s, sx * 0.575, 0.67, 0.55, 0.62, 3, 3, an))
        g.add(Line(Q(sx * 0.13, 2.2), Q(sx * 1.9, 2.2), stroke_color=METALL_D, stroke_width=6 * s))
        g.add(Line(Q(sx * 0.75, 2.335), Q(sx * 1.9, 2.335), stroke_color=KUPFER, stroke_width=8 * s))
        g.add(_re(Q, sx * 0.6 - 0.16, sx * 0.6 + 0.16, 2.2, 2.47, KUPFER))
    g.add(_re(Q, -1.2, 1.2, ya - 0.14, ya + 0.14, EISEN, eisen_rand, 3.5 if eisen_rand != UMRISS else 2.5))
    g.add(_re(Q, -0.8, 0.8, yb - 0.08, yb + 0.08, KUPFER))
    return g


def schuetz_strom(o, s, an, n=7):
    Q = _Q(o, s)
    return Stromfluss([Q(-1.9, 2.335), Q(-0.6, 2.335), Q(-0.6, 2.55), Q(0.6, 2.55), Q(0.6, 2.335), Q(1.9, 2.335)], n=n, versatz=lambda: 1.6 * uhr() * s, farbe=GELB,
                      radius=0.075 * s, an=an, rand=0.2)


def ventil_form(o, s=1.0, z=0.0, an=0.0, wasser=0.0, eisen_rand=UMRISS):
    """Magnetventil im Schnitt: Zulauf unten links, Ventilsitz, Ablauf rechts; Kolben (Eisen) im Rohr, Spule darum, Feder darüber. z = 1: Kolben oben."""
    Q = _Q(o, s)
    g = VGroup()
    wand = "#4A5564"
    g.add(_re(Q, -1.9, 0.5, 0.0, 0.5, WASSER, wand, 3))
    g.add(_re(Q, -0.75, 1.9, 0.62, 1.15, "#12202F", wand, 3))
    g.add(_re(Q, -0.75, 1.9, 0.62, 1.15, WASSER, wand, 0, deck=wasser))
    g.add(_re(Q, -1.9, -0.22, 0.5, 0.62, wand, UMRISS, 2), _re(Q, 0.22, 0.62, 0.5, 0.62, wand, UMRISS, 2), _re(Q, 0.5, 0.62, 0.0, 0.5, wand, UMRISS, 2))
    g.add(_re(Q, -0.22, 0.22, 0.5, 0.62, WASSER, WASSER, 0))
    g.add(_re(Q, -0.3, 0.3, 1.15, 2.95, "#12202F", wand, 3))
    yk = 0.62 + 0.4 * z
    g.add(feder(Q(0, 2.95), Q(0, yk + 1.3), n=5, breite=0.17 * s, sw=3.5 * s))
    for sx in (-1, 1):
        g.add(_spule_block(Q, s, sx * 0.64, 1.95, 0.6, 1.1, 3, 5, an))
    g.add(_re(Q, -0.24, 0.24, yk + 0.1, yk + 1.3, EISEN, eisen_rand, 3.5 if eisen_rand != UMRISS else 2.5))
    g.add(_re(Q, -0.28, 0.28, yk, yk + 0.1, "#1B222B"))
    return g


def ventil_wasser(o, s, an, n=7):
    Q = _Q(o, s)
    return Stromfluss([Q(-1.9, 0.25), Q(0, 0.25), Q(0, 0.82), Q(1.9, 0.9)], n=n, versatz=lambda: 1.5 * uhr() * s, farbe=WEISS, radius=0.07 * s, an=an, rand=0.2)


def tuer_form(o, s=1.0, z=0.0, an=0.0, auf=0.0, eisen_rand=UMRISS):
    """Elektrischer Türöffner von oben: links der Rahmen mit Spule, Anker (z = 1: weggezogen) und schwenkbarer Falle, rechts das Türblatt mit Riegel.
    auf 0..1: Tür aufgedrückt (nur sinnvoll bei z = 1)."""
    Q = _Q(o, s)
    g = VGroup()
    g.add(_re(Q, -1.9, -0.05, 0.0, 3.2, "#233549", "#5C7187", 3))
    yk = 1.48 - 0.5 * z
    g.add(feder(Q(-0.58, 0.06), Q(-0.58, yk - 0.75), n=4, breite=0.13 * s, sw=3.5 * s))
    for x in (-0.94, -0.22):
        g.add(_spule_block(Q, s, x, 0.62, 0.3, 0.72, 2, 4, an))
    g.add(_re(Q, -0.72, -0.44, yk - 0.75, yk, EISEN, eisen_rand, 3.5 if eisen_rand != UMRISS else 2.5))
    falle = _re(Q, -1.2, -0.2, 1.5, 1.7, METALL)
    falle.rotate(-auf * 30 * DEGREES, about_point=Q(-1.2, 1.6))
    g.add(falle, Dot(Q(-1.2, 1.6), radius=0.07 * s, color=UMRISS))
    blatt = _re(Q, 0.05, 1.9, 1.75, 2.15, "#A9744A")
    riegel = _re(Q, -0.6, 0.05, 1.85, 2.05, METALL_D)
    tx = T("Tür", int(22 * s), NAVY, BOLD).move_to(Q(1.1, 1.95))
    tuer = VGroup(riegel, blatt, tx)
    tuer.rotate(-auf * 10 * DEGREES, about_point=Q(1.9, 1.95))
    g.add(tuer)
    return g


def eauto_form(mitte_unten, s=1.0, farbe="#3FA7B5"):
    f = np.array(mitte_unten, dtype=float)

    def A(x, y):
        return f + P(x * s, y * s)
    karosse = Polygon(A(-1.7, 0.3), A(-1.7, 0.72), A(-1.35, 0.9), A(-0.85, 0.95), A(-0.4, 1.3), A(0.6, 1.3), A(1.15, 0.95), A(1.6, 0.85), A(1.7, 0.6), A(1.7, 0.3),
                      fill_color=farbe, fill_opacity=1, stroke_color=UMRISS, stroke_width=3).round_corners(0.1 * s)
    fenster = Polygon(A(-0.72, 0.95), A(-0.36, 1.22), A(0.55, 1.22), A(0.98, 0.95), fill_color="#16283A", fill_opacity=1, stroke_color=UMRISS, stroke_width=2)
    raeder = VGroup(*[VGroup(Circle(0.3 * s, fill_color="#1B222B", fill_opacity=1, stroke_color=UMRISS, stroke_width=3), Circle(0.12 * s, fill_color=METALL, fill_opacity=1, stroke_width=0)
                             ).move_to(A(x, 0.3)) for x in (-1.0, 1.05)])
    g = VGroup(karosse, fenster, Line(A(0.12, 1.22), A(0.12, 0.4), stroke_color=UMRISS, stroke_width=2, stroke_opacity=0.6), raeder)
    g.buchse = A(-1.55, 0.72)
    return g


def wallbox_icon(mitte, s=1.0, led=0.0):
    """Wallbox an der Wand, Kabel zum Elektroauto. led: 0 grau, 0.5 gelb (Auto meldet sich), 1 grün (lädt). g.kabel = Punktfolge Box -> Auto."""
    m = np.array(mitte, dtype=float)
    bm = m + P(-1.15 * s, 0.35 * s)
    box = RoundedRectangle(width=0.95 * s, height=1.4 * s, corner_radius=0.14 * s, fill_color="#E3E8EE", fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(bm)
    farbe = interpolate_color(ManimColor("#7C8794"), ManimColor(GELB), min(1.0, 2 * led)) if led <= 0.5 else interpolate_color(ManimColor(GELB), ManimColor(GRUEN), 2 * led - 1)
    ring = Circle(0.2 * s, stroke_color=farbe, stroke_width=6, fill_color="#16283A", fill_opacity=1).move_to(bm + P(0, 0.3 * s))
    blitz = blitz_form(0.16 * s).set_fill(farbe, 1).set_stroke(width=0).move_to(ring)
    auto = eauto_form(m + P(0.75 * s, -1.0 * s), 0.62 * s)
    a, b = bm + P(0, -0.7 * s), auto.buchse
    kab = [a + (b - a) * q + P(0, -0.28 * s * np.sin(PI * q)) for q in np.linspace(0, 1, 24)]
    kabel = VMobject(stroke_color="#1B222B", stroke_width=7 * s).set_points_smoothly(kab)
    wand = Line(m + P(-1.75 * s, -1.0 * s), m + P(-1.75 * s, 1.2 * s), stroke_color="#5C7187", stroke_width=5)
    boden = Line(m + P(-1.75 * s, -1.0 * s), m + P(1.85 * s, -1.0 * s), stroke_color="#5C7187", stroke_width=5)
    halter = Line(m + P(-1.75 * s, 0.35 * s), bm + P(-0.47 * s, 0), stroke_color="#5C7187", stroke_width=5)
    g = VGroup(wand, boden, halter, kabel, box, ring, blitz, auto)
    g.kabel = kab
    return g


def waschmaschine_icon(mitte, s=1.0, pegel=0.0):
    """Waschmaschine von vorn; pegel 0..1: Wasserstand im Bullauge."""
    m = np.array(mitte, dtype=float)
    g = VGroup(RoundedRectangle(width=1.9 * s, height=2.3 * s, corner_radius=0.12 * s, fill_color="#E8ECF0", fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(m),
               Line(m + P(-0.95 * s, 0.72 * s), m + P(0.95 * s, 0.72 * s), stroke_color=UMRISS, stroke_width=2.5),
               Circle(0.13 * s, fill_color=METALL_D, fill_opacity=1, stroke_color=UMRISS, stroke_width=2).move_to(m + P(0.6 * s, 0.94 * s)),
               RoundedRectangle(width=0.7 * s, height=0.2 * s, corner_radius=0.05 * s, fill_color="#16283A", fill_opacity=1, stroke_width=0).move_to(m + P(-0.4 * s, 0.94 * s)))
    c, r = m + P(0, -0.2 * s), 0.62 * s
    g.add(Circle(r + 0.1 * s, fill_color=METALL, fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(c), Circle(r, fill_color="#16283A", fill_opacity=1, stroke_color=UMRISS, stroke_width=2).move_to(c))
    pg = max(pegel, 0.03)
    h = -r + 1.25 * r * min(pg, 1.0)
    w0 = np.arcsin(np.clip(h / r, -1, 1))
    pts = [c + P(r * 0.96 * np.cos(w), r * 0.96 * np.sin(w)) for w in np.linspace(PI - w0, TAU + w0, 30)]
    well = [pts[-1] + (pts[0] - pts[-1]) * q + P(0, 0.035 * s * np.sin(TAU * (3 * q + 0.8 * uhr()))) for q in np.linspace(0, 1, 14)[1:-1]]
    g.add(Polygon(*pts, *well, fill_color=WASSER, fill_opacity=0.9 if pegel > 0.02 else 0.0, stroke_width=0))
    return g


def haustuer_icon(mitte, s=1.0, knopf=0.0, auf=0.0):
    """Haustür mit Rahmen, links die Sprechanlage mit Knopf (knopf 0..1 leuchtet). auf 0..1: Tür steht einen Spalt offen."""
    m = np.array(mitte, dtype=float)
    rahmen = Rectangle(width=1.5 * s, height=2.5 * s, fill_color="#0E1B2B", fill_opacity=1, stroke_color="#5C7187", stroke_width=6).move_to(m + P(0.45 * s, 0))
    b = 1.36 * s * (1 - 0.3 * auf)
    blatt = Rectangle(width=b, height=2.36 * s, fill_color="#A9744A", fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(m + P(0.45 * s + 0.68 * s - b / 2, 0))
    fenster = RoundedRectangle(width=0.5 * b, height=0.7 * s, corner_radius=0.05 * s, fill_color="#16283A", fill_opacity=1, stroke_color=UMRISS, stroke_width=2).move_to(blatt.get_center() + P(0, 0.55 * s))
    griff = Circle(0.08 * s, fill_color=METALL, fill_opacity=1, stroke_color=UMRISS, stroke_width=2).move_to(blatt.get_left() + P(0.17 * s, -0.1 * s))
    pm = m + P(-1.05 * s, 0.2 * s)
    tafel = RoundedRectangle(width=0.55 * s, height=1.0 * s, corner_radius=0.08 * s, fill_color="#C9D2DB", fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(pm)
    gitter = VGroup(*[Line(pm + P(-0.15 * s, (0.32 - 0.08 * k) * s), pm + P(0.15 * s, (0.32 - 0.08 * k) * s), stroke_color=UMRISS, stroke_width=2) for k in range(3)])
    kf = interpolate_color(ManimColor("#7C8794"), ManimColor(GELB), knopf)
    kn = Circle(0.14 * s, fill_color=kf, fill_opacity=1, stroke_color=UMRISS, stroke_width=2.5).move_to(pm + P(0, -0.2 * s))
    g = VGroup(rahmen, blatt, fenster, griff, tafel, gitter, kn)
    g.add(Circle((0.2 + 0.1 * (0.5 + 0.5 * np.sin(TAU * 1.2 * uhr()))) * s, stroke_color=GELB, stroke_width=3, stroke_opacity=0.7 * knopf).move_to(kn))
    return g
