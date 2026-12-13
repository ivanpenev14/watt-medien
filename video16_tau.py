"""Watt?! Video 16 (Kondensator), Nachbau 13.12. nach Ivans Befunden («wieso immer 5 tau», «zeitgemässe beispiele»).
Szene22 = warum gerade 5 τ (ersetzt den Schluss der alten Lade-Szene), Szene23 = Entladen und Energie (ohne
Werkstattlampe), Szene25 = Fotoblitz, Rollladenmotor, Chip, Szene28 = der Blitz heute. Dazu LED-Lampe für die Abspann-Karte.
Rendern: render.sh [vorschau] Szene22 ...
"""
import json
import sys

B = "/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad/v16"
sys.path.insert(0, B + "/blitz")
from video16_blitz import *  # noqa: F401,F403

_AL = {}


def wz(nr, wort, n=0, nach=False):
    """Genaue Wortzeit (Szenenzeit) aus der Zeichen-Zuordnung der Stimme."""
    if nr not in _AL:
        _AL[nr] = json.load(open(f"{B}/tau/stimme/s{nr}.align.json"))
    al = _AL[nr]
    text = "".join(al["characters"])
    i = -1
    for _ in range(n + 1):
        i = text.find(wort, i + 1)
        assert i >= 0, (nr, wort)
    if nach:
        return al["character_end_times_seconds"][i + len(wort) - 1] + 0.2
    return al["character_start_times_seconds"][i] + 0.2


# --- Bausteine ---------------------------------------------------------------------------------------------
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


def led_lampe(s=1.0):
    """LED-Lampe (Leuchtmittel): helle Kuppel, weißer Kühlkörper mit «LED», Schraubsockel."""
    kuppel = Circle(0.5 * s, stroke_color=GELB, stroke_width=4, fill_color=GELB, fill_opacity=0.9)
    korpus = Polygon(P(-0.5 * s, -0.02 * s), P(0.5 * s, -0.02 * s), P(0.3 * s, -0.66 * s), P(-0.3 * s, -0.66 * s),
                     stroke_color=WEISS, stroke_width=3, fill_color=WEISS, fill_opacity=1)
    txt = T("LED", max(8, int(20 * s)), NAVY, HEAVY).move_to(P(0, -0.33 * s))
    sockel = RoundedRectangle(width=0.5 * s, height=0.34 * s, corner_radius=0.04 * s, stroke_width=0, fill_color=METALL_D,
                              fill_opacity=1).move_to(P(0, -0.83 * s))
    rillen = VGroup(*[Line(P(-0.25 * s, y * s), P(0.25 * s, y * s)) for y in (-0.76, -0.88)]).set_stroke(NAVY, 2.5)
    return VGroup(kuppel, korpus, txt, sockel, rillen)


def led_bild():
    """Bild für die Abspann-Karte «Wechselstrom: 50 Hz»: LED-Lampe über einer Sinuswelle."""
    lampe = led_lampe(1.0)
    welle = VMobject().set_points_smoothly([P(x, 0.22 * np.sin(x * TAU / 1.3)) for x in np.linspace(-1.35, 1.35, 40)]
                                           ).set_stroke(CYAN, 7)
    welle.next_to(lampe, DOWN, 0.16)
    hz = T("50 Hz", 22, CYAN, HEAVY).next_to(welle, RIGHT, 0.12)
    return VGroup(lampe, welle, hz)


def studioblitz(mitte, s=1.0):
    m = np.array(mitte, dtype=float)
    box = Polygon(m + P(-0.95, 0.85) * s, m + P(0.35, 0.55) * s, m + P(0.35, -0.55) * s, m + P(-0.95, -0.85) * s,
                  stroke_color=WEISS, stroke_width=4, fill_color="#1B2633", fill_opacity=1)
    front = Polygon(m + P(-0.95, 0.85) * s, m + P(-1.12, 0.85) * s, m + P(-1.12, -0.85) * s, m + P(-0.95, -0.85) * s,
                    stroke_color=WEISS, stroke_width=3, fill_color=FENSTER, fill_opacity=0.45)
    glanz = front.copy().set_stroke(width=0).set_fill(WEISS, 0)
    kopf = RoundedRectangle(width=0.8 * s, height=0.62 * s, corner_radius=0.08 * s, stroke_color=WEISS, stroke_width=4,
                            fill_color="#1B2633", fill_opacity=1).move_to(m + P(0.75, 0) * s)
    fuss = m + P(0.75, -1.9) * s
    stativ = VGroup(Line(m + P(0.75, -0.31) * s, fuss), Line(fuss + UP * 0.45 * s, fuss + P(-0.5, 0) * s),
                    Line(fuss + UP * 0.45 * s, fuss + P(0.5, 0) * s)).set_stroke(METALL, 5)
    g = VGroup(stativ, box, front, glanz, kopf)
    g.glanz, g.front = glanz, front
    return g


def handy_rueckseite(mitte, s=1.0):
    m = np.array(mitte, dtype=float)
    k = RoundedRectangle(width=1.9 * s, height=3.5 * s, corner_radius=0.3 * s, stroke_color=WEISS, stroke_width=4,
                         fill_color=NAVY2, fill_opacity=1).move_to(m)
    insel = RoundedRectangle(width=1.0 * s, height=1.0 * s, corner_radius=0.2 * s, stroke_color=METALL, stroke_width=3,
                             fill_color="#0F2236", fill_opacity=1).move_to(m + P(-0.28, 1.05) * s)
    linsen = VGroup(*[VGroup(Circle(0.18 * s, stroke_color=METALL, stroke_width=3, fill_color=GLAS, fill_opacity=1),
                             Circle(0.08 * s, stroke_width=0, fill_color="#2A3644", fill_opacity=1)).move_to(insel.get_center() + P(x, y) * s)
                      for x, y in ((-0.22, 0.22), (-0.22, -0.22))])
    led = Circle(0.11 * s, stroke_color=WEISS, stroke_width=2, fill_color="#FFE9A8", fill_opacity=1
                 ).move_to(insel.get_center() + P(0.24, 0.22) * s)
    hof = Circle(0.34 * s, stroke_width=0, fill_color=GELB, fill_opacity=0).move_to(led)
    g = VGroup(k, insel, linsen, hof, led)
    g.led, g.hof = led, hof
    return g


def elko(mitte, b=1.2, h=2.4, oben="470 µF", unten="400 V"):
    """Stehender Elko mit Beinen unten, + und − an den Beinen. g.korpus, g.plus, g.minus (Beinenden)."""
    m = np.array(mitte, dtype=float)
    k = RoundedRectangle(width=b, height=h, corner_radius=0.14, stroke_color=WEISS, stroke_width=4, fill_color=ELKO,
                         fill_opacity=1).move_to(m)
    streifen = Rectangle(width=0.22, height=h - 0.3, stroke_width=0, fill_color=METALL, fill_opacity=1
                         ).move_to(k.get_right() + LEFT * 0.19)
    strich = VGroup(*[Line(LEFT * 0.06, RIGHT * 0.06).move_to(streifen.get_center() + UP * y) for y in (-0.6, 0, 0.6)]
                    ).set_stroke(NAVY, 3)
    txt = VGroup(T(oben, 30, WEISS, HEAVY), T(unten, 24, GELB, BOLD)).arrange(DOWN, buff=0.08).rotate(PI / 2
                                                                                                     ).move_to(m + LEFT * 0.13)
    xp, xm = m[0] - 0.28, m[0] + 0.32
    beine = VGroup(Line([xp, m[1] - h / 2, 0], [xp, m[1] - h / 2 - 0.5, 0]), Line([xm, m[1] - h / 2, 0], [xm, m[1] - h / 2 - 0.5, 0])
                   ).set_stroke(METALL, 5)
    pol = polung([xp - 0.3, m[1] - h / 2 - 0.3, 0], [xm + 0.3, m[1] - h / 2 - 0.3, 0], WEISS, 30)
    g = VGroup(beine, k, streifen, strich, txt, pol)
    g.korpus = k
    return g


# --- Szene 22: warum gerade 5 τ ------------------------------------------------------------------------------
class Szene22(BlitzSzene):
    def construct(self):
        N = 22
        titel = T("Warum gerade 5 τ?", 34, GRAU, BOLD).to_corner(UL, buff=0.5)
        self.hud(titel)
        ox, oy, ex, hy = -5.7, -2.4, 1.5, 4.6
        top = oy + hy

        def anteil(t):
            return 1 - np.exp(-t)

        def pk(t):
            return np.array([ox + ex * t, oy + hy * anteil(t), 0.0])

        xa = Line([ox, oy, 0], [ox + 6.25 * ex, oy, 0]).set_stroke(GRAU, 3)
        ya = Line([ox, oy, 0], [ox, top + 0.5, 0]).set_stroke(GRAU, 3)
        voll = DashedLine([ox, top, 0], [ox + 6.25 * ex, top, 0], dash_length=0.12).set_stroke(WEISS, 3, 0.75)
        l100 = T("100 %", 24, WEISS, BOLD).next_to(voll, LEFT, 0.14)
        lu = T("Spannung", 22, GRAU, BOLD).rotate(PI / 2).move_to([ox - 0.42, oy + hy / 2 - 0.7, 0])
        ticks = VGroup(*[Line([ox + ex * i, oy - 0.1, 0], [ox + ex * i, oy + 0.1, 0]) for i in range(1, 6)]).set_stroke(GRAU, 3)
        tl = VGroup(*[T(f"{i} τ", 26, WEISS, BOLD).move_to([ox + ex * i, oy - 0.42, 0]) for i in range(1, 6)])
        lz = T("Zeit", 22, GRAU, BOLD).move_to([ox + 6.25 * ex - 0.35, oy - 0.4, 0])
        achsen = VGroup(xa, ya, voll, l100, lu, ticks, tl, lz)

        t = ValueTracker(0.0)
        gx, gb = 5.8, 1.2
        g_r = RoundedRectangle(width=gb, height=hy + 0.16, corner_radius=0.12, stroke_color=WEISS, stroke_width=4,
                               fill_color=NAVY2, fill_opacity=1).move_to([gx, oy + hy / 2, 0])
        g_f = always_redraw(lambda: Rectangle(width=gb - 0.18, height=max(0.002, hy * anteil(t.get_value())), stroke_width=0,
                                              fill_color=GELB, fill_opacity=0.85
                                              ).move_to([gx, oy + hy * anteil(t.get_value()) / 2, 0]))
        g_l = T("Kondensator", 24, WEISS, BOLD).move_to([gx, oy - 0.42, 0])
        kurve = always_redraw(lambda: VMobject().set_points_as_corners(
            [pk(x) for x in np.linspace(0, max(t.get_value(), 0.01), 140)]).set_stroke(CYAN, 7))
        stand = always_redraw(lambda: DashedLine(pk(t.get_value()), [gx - gb / 2, pk(t.get_value())[1], 0], dash_length=0.08
                                                 ).set_stroke(GELB, 2, 0.5))
        spitze = always_redraw(lambda: Dot(pk(t.get_value()), radius=0.09, color=CYAN))

        def strom_pfeil():
            a = float(np.exp(-t.get_value()))
            return pfeil([gx, top + 0.3 + 0.3 + 1.0 * a, 0], [gx, top + 0.3, 0], GELB, 5 + 9 * a, 0.2 + 0.1 * a)

        strom = always_redraw(strom_pfeil)
        l_strom = T("Strom", 26, GELB, BOLD).move_to([gx - 1.15, top + 0.75, 0])
        self.add(achsen, g_r, g_f, g_l, t, kurve, stand, spitze, strom, l_strom)

        def marke(i, text, farbe=GELB, dx=0.8, dy=-0.5, size=28):
            p = pk(i)
            d = Dot(p, radius=0.11, color=farbe)
            v = DashedLine(p, [p[0], oy, 0], dash_length=0.08).set_stroke(farbe, 2, 0.7)
            b = badge(text, farbe, NAVY, size).move_to(p + P(dx, dy))
            return VGroup(v, d, b)

        # Satz 0: nach 1 τ 63 %
        self.warte_bis(0.5)
        t63 = wz(N, "dreiundsechzig")
        self.play(t.animate.set_value(1.0), run_time=max(1.0, t63 - self.jetzt() - 0.05), rate_func=linear)
        m1 = marke(1, "63 %", dx=0.85, dy=-0.45)
        self.play(FadeIn(m1, scale=1.2), run_time=0.4)
        puls(m1[2], 0.08, 0.8)
        # Satz 1: immer langsamer, je voller, desto weniger Strom
        self.bis(1)
        vor = DashedVMobject(VMobject().set_points_as_corners([pk(x) for x in np.linspace(1.0, 6.2, 80)]), num_dashes=46
                             ).set_stroke(CYAN, 3, 0.45)
        self.play(Create(vor), run_time=self.rt(1.6, 1, wort="je voller"), rate_func=linear)
        self.warte_bis(wz(N, "je voller"))
        self.play(aufleuchten(g_r, GELB, 14), run_time=0.7)
        self.warte_bis(wz(N, "desto weniger"))
        b_w = badge("weniger Strom", GELB, NAVY, 28).move_to([gx - 1.95, top + 0.85, 0])
        self.play(ReplacementTransform(l_strom, b_w), run_time=0.45)
        puls(b_w, 0.08, 0.8, phase=0.3)
        # Satz 2: in jedem weiteren τ wieder 63 % von dem, was noch fehlt
        x1, y1, y2 = pk(1)[0], pk(1)[1], pk(2)[1]
        self.warte_bis(wz(N, "weiteren Tau"))
        luecke = Line([x1, y1, 0], [x1, top, 0]).set_stroke(ROT_HELL, 8)
        l_f = T("fehlt noch", 24, ROT_HELL, BOLD).move_to([x1 + 0.95, top - 0.3, 0])
        self.play(Create(luecke), FadeIn(l_f, shift=UP * 0.15), run_time=0.5)
        self.warte_bis(wz(N, "wieder dreiundsechzig"))
        teil = Line([x1, y1, 0], [x1, y2, 0]).set_stroke(GELB, 12)
        l_t = T("davon\n63 %", 24, GELB, BOLD).move_to([x1 - 0.72, (y1 + y2) / 2 + 0.1, 0])
        self.play(Create(teil), FadeIn(l_t, shift=UP * 0.15), run_time=0.5)
        hilf = DashedLine([x1, y2, 0], [pk(2)[0], y2, 0], dash_length=0.08).set_stroke(GELB, 3, 0.8)
        self.warte_bis(wz(N, "was noch fehlt"))
        self.play(Create(hilf), Indicate(l_f, color=ROT_HELL, scale_factor=1.15), run_time=0.6)
        # Satz 3: 86, 95, 98, über 99 Prozent
        marken = [m1]
        folge = [("Nach zwei Tau", "sechsundachtzig", "86 %"), ("nach drei Tau", "fünfundneunzig", "95 %"),
                 ("nach vier Tau", "achtundneunzig", "98 %"), ("nach fünf Tau", "über neunundneunzig", "über 99 %")]
        for i, (wa, wb, txt) in enumerate(folge, start=2):
            self.warte_bis(wz(N, wa))
            if i == 2:
                alle_updater_weg(b_w)
                self.play(FadeOut(vor), FadeOut(l_f), FadeOut(l_t), FadeOut(b_w), run_time=0.25)
            self.play(t.animate.set_value(float(i)), run_time=max(0.5, wz(N, wb) - self.jetzt() - 0.05), rate_func=smooth)
            m = marke(i, txt, dx=1.0 if i == 5 else 0.8, dy=-1.0 if i == 5 else -0.52)
            rest = Line(pk(i), [pk(i)[0], top, 0]).set_stroke(ROT_HELL, 6)
            m.add(rest)
            if i == 2:
                self.play(FadeIn(m, scale=1.2), FadeOut(teil), FadeOut(hilf), FadeOut(luecke), run_time=0.4)
                m1.add(Line(pk(1), [x1, top, 0]).set_stroke(ROT_HELL, 6))
            else:
                self.play(FadeIn(m, scale=1.2), run_time=0.4)
            puls(m[2], 0.08, 0.8, phase=0.2 * i)
            marken.append(m)
        # Satz 4: ganz voll wird er rechnerisch nie (Lupe auf das Kurvenende)
        self.bis(4)
        lm, lr = np.array([3.55, -0.2, 0.0]), 0.95
        kl = Circle(0.22, stroke_color=WEISS, stroke_width=3).move_to([ox + 5.5 * ex, top - 0.02, 0])
        ri = (lm - kl.get_center()) / np.linalg.norm(lm - kl.get_center())
        stiel = Line(kl.get_center() + 0.22 * ri, lm - lr * ri).set_stroke(WEISS, 3)
        ring = Circle(lr, stroke_color=WEISS, stroke_width=5, fill_color=NAVY, fill_opacity=1).move_to(lm)
        l_voll = DashedLine(lm + P(-0.78, 0.32), lm + P(0.78, 0.32), dash_length=0.1).set_stroke(WEISS, 4)
        l_txt = T("100 %", 18, WEISS, BOLD).move_to(lm + P(-0.2, 0.6))
        g = ValueTracker(0.55)
        l_kur = always_redraw(lambda: Line(lm + P(-0.78, 0.32 - g.get_value() - 0.14), lm + P(0.78, 0.32 - g.get_value())
                                           ).set_stroke(CYAN, 7))
        l_abst = always_redraw(lambda: doppelpfeil(lm + P(0.4, 0.3), lm + P(0.4, 0.32 - g.get_value() - 0.03), ROT_HELL, 3, 0.09))
        lupe = VGroup(kl, stiel, ring, l_voll, l_txt)
        self.play(FadeIn(lupe), t.animate.set_value(5.6), run_time=0.6)
        self.add(g, l_kur, l_abst)
        b_nie = badge("nie ganz 100 %", ROT_HELL, WEISS, 24).move_to([lm[0], -1.55, 0])
        t_aber = wz(N, "aber das letzte") - 0.25
        self.play(g.animate.set_value(0.3), run_time=max(0.3, wz(N, "rechnerisch nie") - self.jetzt()), rate_func=linear)
        self.play(FadeIn(b_nie, scale=1.2), g.animate.set_value(0.24), run_time=0.45, rate_func=linear)
        puls(b_nie, 0.08, 0.9)
        self.play(g.animate.set_value(0.15), run_time=max(0.3, t_aber - self.jetzt()), rate_func=linear)
        alle_updater_weg(b_nie)
        self.remove(l_kur, l_abst)
        k_l = karte(T("das letzte Prozent\nmerkt niemand", 26, WEISS, BOLD), GRUEN, 0.25).move_to([3.1, -0.3, 0])
        self.play(FadeOut(lupe), FadeOut(b_nie), FadeIn(k_l, scale=1.15), t.animate.set_value(6.0), run_time=0.6)
        schweben(k_l, 0.06, 0.5)
        # Satz 5/6: Faustregel
        self.warte_bis(wz(N, "Faustregel"))
        regel = ergebnis("Faustregel: 5 τ = voll", 32).move_to([0.85, 3.4, 0])
        self.play(FadeIn(regel, scale=1.2), FadeOut(strom), run_time=0.5)
        self.remove(strom)
        puls(regel, 0.04, 0.7)
        self.warte_bis(wz(N, "Nach fünf Tau ist"))
        zone = Rectangle(width=1.25 * ex, height=hy, stroke_width=0, fill_color=GRUEN, fill_opacity=0.2
                         ).move_to([ox + 5.625 * ex, oy + hy / 2, 0])
        zone.set_z_index(-1)
        self.play(FadeIn(zone), Indicate(marken[4][2], color=GRUEN, scale_factor=1.2), run_time=0.6)
        self.warte_bis(wz(N, "Kondensator voll") + 0.5)
        self.play(aufleuchten(g_r, GRUEN, 14), run_time=0.7)
        # Satz 7: hier 5 Sekunden
        self.bis(7)
        alle_updater_weg(k_l)
        b_tau = T("τ = 1 s", 26, GRAU, BOLD).move_to([ox + ex, oy - 0.98, 0])
        b_5s = badge("hier: 5 s", GRUEN, NAVY, 30).move_to([ox + 5 * ex, oy - 1.0, 0])
        self.play(FadeOut(k_l), FadeIn(b_tau), run_time=0.35)
        self.warte_bis(wz(N, "fünf Sekunden"))
        self.play(FadeIn(b_5s, scale=1.25), run_time=0.4)
        puls(b_5s, 0.08, 0.8)
        # Satz 8/9: gilt beim Laden und beim Entladen: 5 τ, dann ist Schluss
        self.warte_bis(wz(N, "beim Laden"))
        b_la = badge("Laden", CYAN, NAVY, 23).move_to([4.3, 3.4, 0])
        b_en = badge("Entladen", GELB, NAVY, 23).move_to([5.97, 3.4, 0])
        self.play(FadeIn(b_la, scale=1.2), run_time=0.35)
        self.warte_bis(wz(N, "beim Entladen"))
        self.play(FadeIn(b_en, scale=1.2), run_time=0.35)
        puls(b_la, 0.05, 0.8)
        puls(b_en, 0.05, 0.8, phase=0.4)
        self.warte_bis(wz(N, "Fünf Tau, dann"))
        alle_updater_weg(regel)
        regel2 = ergebnis("5 τ, dann ist Schluss", 32).move_to([0.85, 3.4, 0])
        self.play(ReplacementTransform(regel, regel2), run_time=0.5)
        puls(regel2, 0.05, 0.7)
        self.ende()
        self.wait(0.3)


# --- Szene 23: Entladen und Energie -------------------------------------------------------------------------
class Szene23(BlitzSzene):
    def construct(self):
        N = 23
        self.wait(0.15)
        kap = self.kapitel("Entladen und Energie", run_time=0.4)
        xl, xr, yo, yu = -6.1, -2.6, 1.25, -1.75
        ym = (yo + yu) / 2
        # Schaltung: Quelle links, Widerstand oben, Kondensator rechts
        q = VGroup(Circle(0.48, stroke_color=CYAN, stroke_width=4, fill_color=NAVY, fill_opacity=1),
                   T("10 V", 22, CYAN, HEAVY)).move_to([xl, ym, 0])
        q_pol = polung([xl - 0.3, ym + 0.75, 0], [xl - 0.3, ym - 0.75, 0], WEISS, 28)
        l_q = VGroup(Line([xl, yo, 0], [xl, ym + 0.48, 0]), Line([xl, ym - 0.48, 0], [xl, yu, 0])).set_stroke(WEISS, 4)
        xw = (xl + xr) / 2
        r = Rectangle(width=1.1, height=0.42, stroke_color=WEISS, stroke_width=4, fill_color=NAVY, fill_opacity=1).move_to([xw, yo, 0])
        r_l = T("1 kΩ", 24, WEISS, BOLD).next_to(r, UP, 0.14)
        oben = VGroup(Line([xl, yo, 0], [xw - 0.55, yo, 0]), Line([xw + 0.55, yo, 0], [xr, yo, 0])).set_stroke(WEISS, 4)
        unten = Line([xl, yu, 0], [xr, yu, 0]).set_stroke(WEISS, 4)
        c_pl = VGroup(Line([xr - 0.42, ym + 0.13, 0], [xr + 0.42, ym + 0.13, 0]),
                      Line([xr - 0.42, ym - 0.13, 0], [xr + 0.42, ym - 0.13, 0])).set_stroke(CYAN, 7)
        c_lt = VGroup(Line([xr, yo, 0], [xr, ym + 0.13, 0]), Line([xr, ym - 0.13, 0], [xr, yu, 0])).set_stroke(WEISS, 4)
        c_pol = polung([xr - 0.7, ym + 0.38, 0], [xr - 0.7, ym - 0.4, 0], WEISS, 28)
        c_l = T("1000 µF", 24, WEISS, BOLD).move_to([xr + 1.0, ym - 0.55, 0])
        t = ValueTracker(0.0)
        u_t = always_redraw(lambda: T(f"U = {de(10 * np.exp(-t.get_value()), 1)} V", 28, GELB, HEAVY
                                      ).move_to([xr + 1.15, ym + 0.45, 0]))
        schaltung = VGroup(l_q, oben, unten, r, r_l, c_lt, c_pl, c_pol, c_l)
        self.warte_bis(0.6)
        self.play(FadeIn(schaltung), FadeIn(q), FadeIn(q_pol), run_time=0.5)
        self.add(t, u_t)
        schweben(VGroup(q, q_pol), 0.04, 0.5)
        # Satz 1: Quelle weg, Anschlüsse über den Widerstand verbinden
        self.warte_bis(wz(N, "Quelle weg"))
        alle_updater_weg(q, q_pol)
        self.play(FadeOut(VGroup(q, q_pol), shift=LEFT * 0.8), FadeOut(l_q), run_time=0.6)
        self.warte_bis(wz(N, "verbindest"))
        bruecke = Line([xl, yo, 0], [xl, yu, 0]).set_stroke(GELB, 6)
        self.play(Create(bruecke), run_time=0.8)
        self.warte_bis(wz(N, "Kondensators"))
        self.play(Indicate(VGroup(c_pl, c_pol, c_l), color=GELB, scale_factor=1.3), run_time=0.8)
        self.warte_bis(wz(N, "über den Widerstand") + 0.25)
        self.play(aufleuchten(r, GELB, 12), Indicate(r_l, color=GELB, scale_factor=1.35), run_time=self.rt(0.9, 2))
        # Diagramm rechts
        ox, oy, ex, hy = 0.7, -2.2, 1.05, 3.5
        top = oy + hy

        def pk(x):
            return np.array([ox + ex * x, oy + hy * np.exp(-x), 0.0])

        xa = Line([ox, oy, 0], [ox + 5.6 * ex, oy, 0]).set_stroke(GRAU, 3)
        ya = Line([ox, oy, 0], [ox, top + 0.45, 0]).set_stroke(GRAU, 3)
        l100 = T("100 %", 22, WEISS, BOLD).next_to([ox, top, 0], LEFT, 0.14)
        lu = T("Spannung", 22, GRAU, BOLD).next_to(ya, UP, 0.08).shift(RIGHT * 0.45)
        ticks = VGroup(*[Line([ox + ex * i, oy - 0.1, 0], [ox + ex * i, oy + 0.1, 0]) for i in range(1, 6)]).set_stroke(GRAU, 3)
        tl = VGroup(*[T(f"{i} τ", 24, WEISS, BOLD).move_to([ox + ex * i, oy - 0.4, 0]) for i in range(1, 6)])
        achsen = VGroup(xa, ya, l100, lu, ticks, tl)
        kurve = always_redraw(lambda: VMobject().set_points_as_corners(
            [pk(x) for x in np.linspace(0, max(t.get_value(), 0.01), 120)]).set_stroke(GELB, 7))
        spitze = always_redraw(lambda: Dot(pk(t.get_value()), radius=0.09, color=GELB))
        # Strompunkte: + Platte, oben nach links durch den Widerstand, links runter, unten zurück
        weg = [np.array(p, dtype=float) for p in ([xr, ym + 0.13, 0], [xr, yo, 0], [xl, yo, 0], [xl, yu, 0], [xr, yu, 0],
                                                  [xr, ym - 0.13, 0])]
        seg = [np.linalg.norm(b - a) for a, b in zip(weg[:-1], weg[1:])]
        cum, L = np.concatenate([[0], np.cumsum(seg)]), sum(seg)
        punkte = VGroup(*[Dot(radius=0.085, color=GELB) for _ in range(9)])
        ph = [0.0]

        def laufen(m, dt):
            a = float(np.exp(-t.get_value()))
            ph[0] += dt * 3.2 * a
            for i, d in enumerate(m):
                s = (ph[0] + i * L / len(m)) % L
                k = min(int(np.searchsorted(cum, s, side="right")) - 1, len(seg) - 1)
                d.move_to(weg[k] + (s - cum[k]) / seg[k] * (weg[k + 1] - weg[k]))
                d.set_fill(opacity=min(1.0, 0.25 + 1.2 * a) * min(1.0, s / 0.3, (L - s) / 0.3))

        self.bis(2)
        self.play(FadeIn(achsen), run_time=0.35)
        punkte.add_updater(laufen)
        self.add(kurve, spitze, punkte)
        t37 = wz(N, "siebenunddreißig")
        self.play(t.animate.set_value(1.0), run_time=t37 - self.jetzt() - 0.05, rate_func=linear)
        p1 = pk(1)
        m37 = VGroup(DashedLine(p1, [p1[0], oy, 0], dash_length=0.08).set_stroke(GELB, 2, 0.7), Dot(p1, radius=0.11, color=GELB),
                     badge("37 %", GELB, NAVY, 28).move_to(p1 + P(0.85, 0.45)))
        self.play(FadeIn(m37, scale=1.2), run_time=0.4)
        puls(m37[2], 0.08, 0.8)
        self.warte_bis(wz(N, "nach fünf Tau"))
        self.play(t.animate.set_value(5.0), run_time=max(0.8, wz(N, "praktisch leer") - self.jetzt() - 0.45), rate_func=smooth)
        p5 = pk(5)
        m5 = VGroup(DashedLine([p5[0], oy + 0.9, 0], [p5[0], oy, 0], dash_length=0.08).set_stroke(GRUEN, 2, 0.7),
                    Dot(p5, radius=0.11, color=GRUEN), badge("praktisch leer", GRUEN, NAVY, 28).move_to([5.0, oy + 1.25, 0]))
        self.play(FadeIn(m5, scale=1.2), run_time=0.3)
        puls(m5[2], 0.08, 0.8, phase=0.3)
        # Satz 4: Energieformel
        self.bis(4)
        self.wait(0.3)
        punkte.clear_updaters()
        alt = VGroup(schaltung, bruecke, achsen, m37, m5, punkte)
        alle_updater_weg(alt)
        self.remove(kurve, spitze, u_t)
        self.play(FadeOut(alt), run_time=0.35)
        xe, ye = -3.0, -0.75
        ek = elko([xe, ye, 0], 1.3, 2.6, " ", " ")
        hof = VGroup(*[RoundedRectangle(width=1.3 + d, height=2.6 + d, corner_radius=0.14 + d / 2, stroke_width=0, fill_color=GELB,
                                        fill_opacity=0.07).move_to([xe, ye, 0]) for d in (0.3, 0.6, 0.9)])
        b_frage = badge("Wie viel Energie?", GELB, NAVY, 30).move_to([xe, ye + 2.1, 0])
        self.play(FadeIn(hof), FadeIn(ek, shift=UP * 0.2), run_time=0.4)
        hof.add_updater(lambda m: m.set_fill(opacity=0.07 + 0.04 * np.sin(TAU * 0.9 * uhr())))
        self.warte_bis(wz(N, "geladenen"))
        self.play(FadeIn(b_frage, scale=1.2), run_time=0.4)
        puls(b_frage, 0.08, 0.8)
        fx, fy = 2.75, 2.0
        f_w, f_h, f_c, f_u = (T("W =", 76, WEISS, HEAVY), T("½ ·", 76, WEISS, HEAVY), T("C ·", 76, WEISS, HEAVY),
                              T("U²", 76, GELB, HEAVY))
        fo = VGroup(f_w, f_h, f_c, f_u).arrange(RIGHT, buff=0.28, aligned_edge=DOWN).move_to([fx, fy, 0])
        for teil_, wort in ((f_w, "W ist gleich"), (f_h, "ein halb"), (f_c, "mal C"), (f_u, "mal U")):
            self.warte_bis(wz(N, wort))
            self.play(FadeIn(teil_, shift=UP * 0.2), run_time=0.35)
        schweben(fo, 0.05, 0.45)
        # Satz 5: Spannung geht im Quadrat ein
        self.warte_bis(wz(N, "im Quadrat ein"))
        b_q = badge("doppelte Spannung → vierfache Energie", GELB, NAVY, 26).move_to([fx, 0.75, 0])
        self.play(Indicate(f_u, color=GELB, scale_factor=1.35), FadeIn(b_q, scale=1.15), run_time=0.7)
        puls(b_q, 0.05, 0.8)
        # Satz 6: Elko im Netzteil, 470 µF an 325 V
        self.bis(6)
        alle_updater_weg(b_frage)
        nt = netzteil_icon([-5.6, ye, 0], 1.7)
        nt_l = T("Netzteil", 26, WEISS, BOLD).move_to([-5.45, ye - 1.15, 0])
        lupe = VGroup(DashedLine([-4.55, ye + 0.6, 0], [xe - 0.7, ye + 1.3, 0], dash_length=0.08),
                      DashedLine([-4.55, ye - 0.6, 0], [xe - 0.7, ye - 1.3, 0], dash_length=0.08)).set_stroke(GRAU, 2)
        self.warte_bis(wz(N, "Elko in einem"))
        self.play(FadeOut(b_frage), FadeIn(nt, shift=RIGHT * 0.2), FadeIn(nt_l), Create(lupe), run_time=0.5)
        ek2 = elko([xe, ye, 0], 1.3, 2.6, "470 µF", "400 V")
        self.warte_bis(wz(N, "vierhundertsiebzig"))
        b_c = badge("470 µF", GELB, NAVY, 30).move_to([xe, ye + 1.95, 0])
        self.play(FadeIn(ek2[4]), FadeIn(b_c, scale=1.2), run_time=0.4)
        puls(b_c, 0.08, 0.8)
        self.warte_bis(wz(N, "dreihundertfünfundzwanzig"))
        b_u = badge("325 V", ROT_HELL, WEISS, 30).move_to([xe, ye - 2.3, 0])
        self.play(FadeIn(b_u, scale=1.2), run_time=0.4)
        puls(b_u, 0.08, 0.8, phase=0.4)
        # Satz 7: fast 25 Joule
        self.bis(7)
        rech = T("W = ½ · 470 µF · (325 V)²", 34, WEISS, BOLD).move_to([fx, -0.45, 0])
        self.play(FadeIn(rech, shift=UP * 0.15), run_time=0.4)
        self.warte_bis(wz(N, "fünfundzwanzig Dschuul"))
        erg = ergebnis("fast 25 J", 60).move_to([fx, -1.7, 0])
        self.play(FadeIn(erg, scale=1.3), run_time=0.4)
        puls(erg, 0.05, 0.7)
        # Satz 8: kräftiger Schlag, bleibt lange geladen
        self.warte_bis(wz(N, "kräftigen Schlag"))
        b_s = badge("kräftiger Schlag", ROT_HELL, WEISS, 26).move_to([0.6, -3.1, 0])
        ws = warnschild([xe + 1.45, ye + 0.5, 0], 0.9)
        self.play(FadeIn(b_s, scale=1.2), FadeIn(ws, scale=1.3), self.blitzlicht(ROT, 0.22, 0.6), run_time=0.6)
        wackeln(ws, 0.08, 1.2)
        self.warte_bis(wz(N, "behält seine Ladung"))
        b_b = badge("bleibt lange geladen", GELB, NAVY, 26).move_to([4.55, -3.1, 0])
        self.play(FadeIn(b_b, scale=1.2), run_time=0.4)
        puls(b_b, 0.07, 0.8)
        self.warte_bis(wz(N, "Stecker draußen"))
        gez = T("Stecker gezogen", 22, GRAU, BOLD).move_to([-5.45, ye - 1.55, 0])
        self.play(VGroup(nt, nt_l).animate.set_opacity(0.4), FadeOut(lupe), FadeIn(gez), run_time=0.5)
        self.ende()
        self.wait(0.5)
        inhalt = VGroup(nt, nt_l, gez, ek, ek2[4], hof, b_c, b_u, fo, b_q, rech, erg, b_s, ws, b_b)
        alle_updater_weg(inhalt)
        self.play(FadeOut(inhalt), run_time=0.15)
        self.play(einblenden(kap, 0.15, aus=True), run_time=0.15)
        self.remove(kap)
        self.wait(0.2)


# --- Szene 25: Fotoblitz, Rollladenmotor, Chip (im Final ohne die ersten 0,9 s) --------------------------------
class Szene25(BlitzSzene):
    def construct(self):
        N = 25
        self.wait(0.95)
        kap = self.kapitel("Fotoblitz, Motor, Chip", run_time=0.3)
        xs = (-4.7, 0.0, 4.7)
        # 1 Fotoblitz
        cam = kamera([xs[0], -0.2, 0], 0.5)
        ks = kondensator_symbol([xs[0], -1.75, 0], 0.75)
        u = ValueTracker(0.0)
        ut = always_redraw(lambda: T(f"{int(round(u.get_value()))} V", 34, GELB, HEAVY).move_to([xs[0], -2.75, 0]))
        self.warte_bis(1.3)
        self.play(FadeIn(cam, shift=UP * 0.2), Create(ks), run_time=0.45)
        self.add(u, ut)
        self.warte_bis(wz(N, "lädt ein Kondensator"))
        self.play(u.animate.set_value(300), run_time=wz(N, "Volt und gibt") - self.jetzt(), rate_func=linear)
        self.warte_bis(wz(N, "gibt alles"))
        st = strahlen(cam.glanz.get_center(), 0.45, 1.25, 10, sw=5)
        self.add(st)
        self.play(u.animate.set_value(0), UpdateFromAlphaFunc(cam.glanz, glanz_kurve), FadeOut(st, scale=1.4),
                  self.weiss(0.45, 0.6), run_time=0.6)
        self.warte_bis(wz(N, "tausendstel"))
        b1 = badge("alles in 1/1000 s", GELB, NAVY, 28).move_to([xs[0], 2.15, 0])
        self.play(FadeIn(b1, scale=1.2), run_time=0.4)
        puls(b1, 0.08, 0.8)
        # 2 Rollladenmotor
        ry = 0.05
        rl = rollladen([xs[1], ry, 0], 0.95, 0.12)
        a = ValueTracker(0.12)
        dx = ValueTracker(0.0)
        panzer = always_redraw(lambda: rl.panzer_fn(a.get_value(), dx.get_value()))
        ks2 = kondensator_symbol([xs[1], -1.75, 0], 0.7)
        self.warte_bis(wz(N, "Im Rollladenmotor"))
        self.play(FadeIn(VGroup(rl.rahmen, rl[1]), shift=UP * 0.2), FadeIn(rl.kasten), FadeIn(rl.motor), run_time=0.45)
        self.add(a, dx, panzer, rl.kasten, rl.motor)
        self.warte_bis(wz(N, "Betriebskondensator"))
        b2 = badge("Betriebskondensator", CYAN, NAVY, 26).move_to([xs[1], -2.8, 0])
        self.play(Create(ks2), FadeIn(b2, scale=1.2), a.animate.set_value(0.4), run_time=0.6, rate_func=linear)
        puls(b2, 0.07, 0.8, phase=0.3)
        b2w = T("versorgt die 2. Wicklung", 25, WEISS, BOLD).move_to([xs[1], -3.42, 0])
        tw = wz(N, "zweite Wicklung")
        self.play(a.animate.set_value(0.4 + 0.2 * max(0.2, tw - self.jetzt())), run_time=max(0.2, tw - self.jetzt()), rate_func=linear)
        self.play(FadeIn(b2w, scale=1.2), a.animate.set_value(a.get_value() + 0.09), run_time=0.45, rate_func=linear)
        t_k = wz(N, "kaputt")
        self.play(a.animate.set_value(min(0.92, a.get_value() + 0.2 * max(0.2, t_k - self.jetzt()))),
                  run_time=max(0.2, t_k - self.jetzt()), rate_func=linear)
        # Satz 2: kaputt, brummt, läuft nicht an
        kx = kreuz([xs[1], -1.75, 0], 0.42)
        self.play(Create(kx), run_time=0.4)
        self.warte_bis(wz(N, "brummt"))
        b3 = badge("brummt, läuft nicht an", ROT_HELL, WEISS, 26).move_to([xs[1], 2.15, 0])
        dx.add_updater(lambda m: m.set_value(0.035 * np.sin(TAU * 11 * uhr())))
        self.play(FadeIn(b3, scale=1.2), run_time=0.4)
        puls(b3, 0.07, 0.8, phase=0.6)
        wackeln(rl.motor, 0.25, 6.0)
        # 3 Chip
        self.bis(3)
        cx, cy = 4.25, 0.3
        ic = VGroup(Rectangle(width=1.5, height=1.1, stroke_color=WEISS, stroke_width=4, fill_color="#1B2633", fill_opacity=1),
                    T("Chip", 26, WEISS, HEAVY)).move_to([cx, cy, 0])
        pins = VGroup(*[Line([cx + x, cy + s_ * 0.55, 0], [cx + x, cy + s_ * 0.85, 0]) for x in (-0.5, -0.17, 0.17, 0.5)
                        for s_ in (1, -1)]).set_stroke(METALL, 4)
        kk = VGroup(Line([cx + 1.45, cy - 0.15, 0], [cx + 1.45, cy - 0.85, 0]), Line([cx + 1.75, cy - 0.15, 0], [cx + 1.75, cy - 0.85, 0])
                    ).set_stroke(METALL, 4)
        ker = VGroup(Ellipse(width=0.8, height=0.66, stroke_color=WEISS, stroke_width=2, fill_color=ORANGE, fill_opacity=1),
                     T("100 nF", 13, NAVY, HEAVY)).move_to([cx + 1.6, cy + 0.12, 0])
        self.warte_bis(wz(N, "jedem Chip"))
        self.play(FadeIn(VGroup(pins, ic), shift=UP * 0.2), run_time=0.4)
        self.warte_bis(wz(N, "kleiner Kondensator"))
        self.play(FadeIn(VGroup(kk, ker), scale=1.3), run_time=0.4)
        puls(ker, 0.1, 0.9)
        tief = ValueTracker(0.0)
        x0, x1, yl = 3.3, 6.2, -1.75

        def linie():
            d = tief.get_value()
            xm = (x0 + x1) / 2 + 0.5 * np.sin(TAU * 0.5 * uhr())
            return VMobject().set_points_as_corners([P(x0, yl), P(xm - 0.28, yl), P(xm, yl - d), P(xm + 0.28, yl), P(x1, yl)]
                                                    ).set_stroke(GRUEN, 5)

        ln = always_redraw(linie)
        self.warte_bis(wz(N, "kurze Spannungseinbrüche"))
        self.add(tief, ln)
        self.play(tief.animate.set_value(0.55), run_time=0.5)
        self.warte_bis(wz(N, "abfängt") - 0.1)
        b4 = badge("fängt Einbrüche ab", GRUEN, NAVY, 26).move_to([4.75, -2.8, 0])
        self.play(tief.animate.set_value(0.07), FadeIn(b4, scale=1.2), run_time=0.5)
        puls(b4, 0.07, 0.8)
        self.ende()
        self.wait(0.45)
        dx.clear_updaters()
        self.remove(panzer, ut, ln)
        inhalt = VGroup(cam, ks, b1, rl.rahmen, rl[1], rl.kasten, rl.motor, ks2, kx, b2, b2w, b3, pins, ic, kk, ker, b4)
        alle_updater_weg(inhalt)
        self.play(FadeOut(inhalt), run_time=0.15)
        self.play(einblenden(kap, 0.15, aus=True), run_time=0.15)
        self.remove(kap)
        self.wait(0.25)


# --- Szene 28: der Blitz heute ------------------------------------------------------------------------------
class Szene28(BlitzSzene):
    def construct(self):
        N = 28
        self.wait(0.15)
        self.kapitel("Und heute?", run_time=0.4)
        cam = kamera([-5.0, -0.75, 0], 0.6)
        stu = studioblitz([-1.35, 0.25, 0], 1.0)
        self.warte_bis(0.6)
        self.play(FadeIn(cam, shift=UP * 0.25), run_time=0.45)

        def kamera_blitz(staerke=0.4, lang=1.3):
            st = strahlen(cam.glanz.get_center(), 0.45, lang, 10, sw=5)
            self.add(st)
            return [UpdateFromAlphaFunc(cam.glanz, glanz_kurve), FadeOut(st, scale=1.4), self.weiss(staerke, 0.6)]

        self.play(*kamera_blitz(0.35), run_time=0.6)
        schweben(cam, 0.05, 0.45)
        self.warte_bis(wz(N, "Studioblitze"))
        self.play(FadeIn(stu, shift=UP * 0.25), run_time=0.45)
        self.play(UpdateFromAlphaFunc(stu.glanz, lambda m, al: glanz_kurve(m, al, 0.95)), self.weiss(0.3, 0.5), run_time=0.5)
        schweben(stu, 0.05, 0.45, phase=0.4)
        self.warte_bis(wz(N, "bis heute"))
        b_h = badge("bis heute", GRUEN, NAVY, 32).move_to([-3.2, 2.45, 0])
        self.play(FadeIn(b_h, scale=1.25), run_time=0.4)
        puls(b_h, 0.08, 0.8)
        self.warte_bis(wz(N, "mit Blitzröhre"))
        b_rk = badge("Blitzröhre + Kondensator", GELB, NAVY, 28).move_to([-3.2, -3.05, 0])
        self.play(FadeIn(b_rk, scale=1.2), run_time=0.45)
        puls(b_rk, 0.06, 0.8, phase=0.3)
        # Handy mit LED
        self.bis(1)
        trenn = DashedLine([1.5, 2.6, 0], [1.5, -3.4, 0], dash_length=0.14).set_stroke(GRAU, 3)
        hd = handy_rueckseite([4.2, -0.45, 0], 0.95)
        self.play(Create(trenn), FadeIn(hd, shift=UP * 0.25), run_time=0.45)
        self.warte_bis(wz(N, "eine LED"))
        ls = strahlen(hd.led.get_center(), 0.2, 0.5, 8, farbe=GELB, sw=4)
        b_led = badge("LED", CYAN, NAVY, 32).move_to([6.0, 1.2, 0])
        self.play(hd.hof.animate.set_fill(opacity=0.45), FadeIn(ls), FadeIn(b_led, scale=1.25), run_time=0.4)
        flimmern(hd.hof, 0.3, 0.5, 1.1, stroke=False, fill=True)
        flimmern(ls, 0.5, 1.0, 1.1)
        puls(b_led, 0.08, 0.8)
        schweben(VGroup(hd[0], hd[1], hd[2], hd.led), 0.05, 0.45, phase=0.8)
        # Satz 2: keine Hochspannung, aber viel schwächer
        self.warte_bis(wz(N, "keine Hochspannung"))
        b_k = badge("keine Hochspannung", GRUEN, NAVY, 28).move_to([4.2, -3.05, 0])
        self.play(FadeIn(b_k, scale=1.2), run_time=0.4)
        puls(b_k, 0.06, 0.8, phase=0.5)
        self.warte_bis(wz(N, "viel schwächer"))
        b_s = badge("viel schwächer", GRAU, WEISS, 28).move_to([4.2, 2.45, 0])
        self.play(*kamera_blitz(0.5, 1.7), FadeIn(b_s, scale=1.2), run_time=0.6)
        puls(b_s, 0.06, 0.8, phase=0.2)
        self.ende()


# --- Abspann-Karte (Standbild für den Patch) ----------------------------------------------------------------------
class KarteLed(WattScene):
    datum = "ab 15.12."
    mit_bild = True

    def construct(self):
        self.abspann("Wechselstrom: 50 Hz", datum=self.datum, bild=led_bild() if self.mit_bild else None)
        self.wait(0.5)


class KarteLeer(KarteLed):
    mit_bild = False
