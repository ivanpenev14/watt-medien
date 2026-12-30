"""Watt?! Video 22: Magnetfeld und Spule – wie hält Strom ein ganzes Auto fest? (Hauptfilm, 8 Szenen)
Fachkern: jeder Strom hat ein Magnetfeld (Ørsted 1820, Schraubenregel), Spule bündelt das Feld (Θ = N · I),
Eisenkern verstärkt es (Permeabilitätszahl, H = Θ / l in A/m, B in Tesla, Sättigung bei rund 2 T).
Rahmen: Waschbär auf dem Schrottplatz, Kran mit Lasthebemagnet; Auflösung: Spule im Eisentopf, Strom aus = Feld weg.
Beispiele von heute: Schütz in der Wallbox, Magnetventil in der Waschmaschine, elektrischer Türöffner.
Zahlen und Quellen: video22_faktencheck.md.
Rendern: WATT_CUES=stimme/cues.json manim -r 2560,1440 --fps 60 --disable_caching video22_magnetfeld.py SzeneNN"""
from video22_teile import *  # noqa: F401,F403

A_S, F_S = 0.05, 0.45   # gemeinsames Schweben


def mit(*mobs, phase=0.0):
    for m in mobs:
        schweben(m, A_S, F_S, phase)
    return mobs[0] if len(mobs) == 1 else mobs


def chip(text, farbe=WEISS, size=26, rand=GRAU, markup=False):
    t = MT(text, size, farbe, BOLD) if markup else T(text, size, farbe, BOLD)
    r = RoundedRectangle(width=t.width + 0.44, height=t.height + 0.32, corner_radius=0.14, stroke_color=rand, stroke_width=3, fill_color=NAVY2,
                         fill_opacity=1).move_to(t)
    return VGroup(r, t)


def deck(g, v):
    """Deckkraft aller Teile mit v malnehmen (anders als set_opacity bleiben unsichtbare Teile unsichtbar)."""
    for m in g.get_family():
        if isinstance(m, VMobject) and len(m.points):
            m.set_fill(opacity=m.get_fill_opacity() * v, family=False)
            m.set_stroke(opacity=m.get_stroke_opacity() * v, family=False)
    return g


def rampe(t, t0, dauer=0.6):
    return float(np.clip((t - t0) / dauer, 0.0, 1.0))


def passt(mob, breite):
    if mob.width > breite:
        mob.scale_to_fit_width(breite)
    return mob


def zeit_einblenden(mob, t0, dauer=0.5):
    """Blendet mob ab t0 über die Uhr ein (läuft neben anderen play-Aufrufen her)."""
    fam = [m for m in mob.get_family() if isinstance(m, VMobject)]
    basis = [(m.get_fill_opacity(), m.get_stroke_opacity()) for m in fam]

    def upd(_):
        a = rampe(uhr(), t0, dauer)
        for m, (fo, so) in zip(fam, basis):
            m.set_fill(opacity=fo * a, family=False)
            m.set_stroke(opacity=so * a, family=False)
    mob.add_updater(upd)
    upd(mob)
    return mob


def durchgestrichen(inhalt, farbe=ROT_HELL):
    """Roter Strich quer über inhalt (für «kein …»)."""
    return Line(inhalt.get_corner(DL) + P(-0.08, -0.04), inhalt.get_corner(UR) + P(0.08, 0.04), stroke_color=farbe, stroke_width=7)


def schalter(a, b, zu=0.0, farbe=WEISS):
    """Schalter zwischen den Punkten a und b (waagrecht oder senkrecht). zu 0..1."""
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    d = b - a
    w0 = np.arctan2(d[1], d[0])
    w = w0 + (1 - zu) * 0.55
    hebel = Line(a, a + np.linalg.norm(d) * np.array([np.cos(w), np.sin(w), 0]), stroke_color=farbe, stroke_width=5)
    return VGroup(hebel, Dot(a, radius=0.07, color=farbe), Dot(b, radius=0.07, color=farbe))


TH = C("Θ")
NS, IS = G("N"), O("I")
HS, BS = "H", C("B")
LS = '<span font_family="DejaVu Serif"><i>l</i></span>'   # Länge l, klar anders als das I für den Strom


def haken_icon(mitte, s=1.0, farbe=METALL):
    m = np.array(mitte, dtype=float)
    return VGroup(Line(m + P(0, 0.5 * s), m + P(0, 0.05 * s), stroke_color=farbe, stroke_width=7),
                  Arc(radius=0.26 * s, start_angle=PI / 2, angle=-1.35 * PI, arc_center=m + P(0, -0.21 * s), stroke_color=farbe, stroke_width=7))


def greifer_icon(mitte, s=1.0, farbe=METALL):
    m = np.array(mitte, dtype=float)
    return VGroup(Line(m + P(0, 0.5 * s), m + P(0, 0.2 * s), stroke_color=farbe, stroke_width=7),
                  Arc(radius=0.36 * s, start_angle=PI * 0.62, angle=PI * 0.78, arc_center=m + P(0.16 * s, -0.12 * s), stroke_color=farbe, stroke_width=7),
                  Arc(radius=0.36 * s, start_angle=PI * 0.38, angle=-PI * 0.78, arc_center=m + P(-0.16 * s, -0.12 * s), stroke_color=farbe, stroke_width=7),
                  Dot(m + P(0, 0.2 * s), radius=0.07 * s, color=farbe))


def klack_ringe(scene, ort, farbe=GELB, run_time=0.45):
    """Kurzer Aufprall-Stern: zwei Ringe laufen auseinander."""
    ort = np.array(ort, dtype=float)
    r1, r2 = Circle(0.1, stroke_color=farbe, stroke_width=6).move_to(ort), Circle(0.1, stroke_color=WEISS, stroke_width=4).move_to(ort)

    def w1(m, a):
        m.become(Circle(0.1 + 0.55 * a, stroke_color=farbe, stroke_width=6 * (1 - a) + 0.5, stroke_opacity=1 - a).move_to(ort))

    def w2(m, a):
        m.become(Circle(0.05 + 0.32 * a, stroke_color=WEISS, stroke_width=4 * (1 - a) + 0.5, stroke_opacity=1 - a).move_to(ort))
    return AnimationGroup(UpdateFromAlphaFunc(r1, w1, remover=True), UpdateFromAlphaFunc(r2, w2, remover=True), run_time=run_time)


STAPEL_X, AUTO_X = 4.1, 0.5


def stapel_bau(Y):
    return VGroup(pressauto([STAPEL_X, Y, 0], 3.0, 0.55), pressauto([STAPEL_X + 0.05, Y + 0.55, 0], 2.9, 0.5, "#5E7A5A"))


# --- Szene 1: Kaltstart, Waschbär und Magnetkran ------------------------------------------------------------------
class Szene01(WattScene):
    def construct(self):
        Y = -2.6
        pl = schrottplatz(Y)
        md = mond([-5.6, 3.45, 0], 0.32)
        hf = haufen([-6.1, Y, 0], 1.9, 0.7)
        stapel = stapel_bau(Y)
        au = auto_form([AUTO_X, Y, 0], 1.0)
        kr = Kran(x=-1.25, tief=1.25)
        wb = Waschbaer(-8.8, Y, 0.75, 1)
        ds = dose_form(1.0).rotate(PI / 2)
        halt = {"an": "maul", "off": P(-1.24, 0.22)}

        def dose_upd(m):
            if halt["an"] == "maul":
                m.move_to(wb.maul())
            elif halt["an"] == "scheibe":
                m.move_to(kr.unter() + halt["off"])
        ds.add_updater(dose_upd)
        self.add(md, pl, hf, stapel, kr.fest, au, kr.haenger, wb.mob, ds)
        schweben(md, 0.05, 0.4)
        kr.fenster.add_updater(lambda m: m.set_fill(opacity=0.72 + 0.1 * np.sin(TAU * 0.6 * uhr())))
        self.play(kr.tief.animate.set_value(1.55), run_time=self.t_satz(1) - 0.1, rate_func=smooth)
        # Waschbär trabt mit der Dose herein
        wb.gang.set_value(1.0)
        self.play(wb.x.animate.set_value(-3.45), kr.tief.animate.set_value(1.35), run_time=self.t_satz(2) - self.jetzt() - 0.75, rate_func=linear)
        self.play(wb.gang.animate.set_value(0.0), wb.x.animate.set_value(-3.3), run_time=0.3)
        # über ihm die Scheibe
        self.bis_wort(2, "hängt")
        self.play(wb.nick.animate.set_value(0.42), wb.ohr.animate.set_value(1.0), kr.tief.animate.set_value(2.25), run_time=self.rt(1.6, 3), rate_func=smooth)
        # kein Haken, kein Greifer
        hk, gf = haken_icon([1.0, 1.55, 0], 0.9), greifer_icon([2.5, 1.5, 0], 0.9)
        self.bis_wort(3, "Haken")
        self.play(FadeIn(hk, scale=0.7), run_time=0.3)
        k1 = kreuz(hk.get_center(), 0.45, ROT_HELL, 9)
        self.play(Create(k1), run_time=self.rt(0.35, 3, wort="Greifer"))
        self.bis_wort(3, "Greifer")
        self.play(FadeIn(gf, scale=0.7), run_time=0.3)
        k2 = kreuz(gf.get_center(), 0.45, ROT_HELL, 9)
        self.play(Create(k2), run_time=self.rt(0.35, 4))
        puls(k1, 0.06, 0.9)
        puls(k2, 0.06, 0.9, 0.4)
        # der Kran schaltet ein, Klack: die Dose klebt an der Scheibe
        self.bis_wort(4, "schaltet")
        self.play(kr.an.animate.set_value(1.0), run_time=self.rt(0.45, 4, wort="Klack"))
        self.warte_bis(self.t_wort(4, "Klack") - 0.12)
        self.t_klack = self.jetzt() + 0.2
        print("KLACK Szene01 %.3f" % self.t_klack)
        ds.clear_updaters()
        ziel = kr.unter() + halt["off"]
        self.play(ds.animate(rate_func=rush_into).move_to(ziel).rotate(-PI / 2), wb.y.animate(rate_func=there_and_back).set_value(0.16), run_time=0.2)
        halt["an"] = "scheibe"
        ds.add_updater(dose_upd)
        kl = T("Klack!", 34, GELB, HEAVY).move_to(ziel + P(-1.2, 0.05))
        self.play(klack_ringe(self, ziel + P(0.19, 0)), FadeIn(kl, scale=1.5), wb.nick.animate.set_value(0.62), wb.x.animate.set_value(-3.6), run_time=0.45)
        wackeln(kl, 0.06, 1.3)
        # die Scheibe fährt zum Auto, senkt sich, hebt es hoch
        self.warte_bis(self.t_satz(5) - 1.15)
        alle_updater_weg(k1, k2, kl)
        self.play(FadeOut(VGroup(hk, gf, k1, k2, kl)), kr.x.animate.set_value(AUTO_X), kr.tief.animate.set_value(1.9), wb.nick.animate.set_value(0.5),
                  run_time=self.t_wort(5, "senkt") - self.jetzt() + 0.1, rate_func=smooth)
        tief_dach = (2.75 - 0.14) - (Y + 1.36)
        self.play(kr.tief.animate.set_value(tief_dach), run_time=self.t_wort(5, "hebt") - self.jetzt() - 0.25, rate_func=smooth)
        self.play(klack_ringe(self, kr.unter()), run_time=0.25)
        au.add_updater(lambda m: m.shift(kr.unter() - m.dach_jetzt()))
        self.play(kr.tief.animate.set_value(1.85), wb.nick.animate.set_value(0.68), run_time=self.rt(1.5, 6), rate_func=smooth)
        # kein Seil, keine Klammer, kein Kleber
        for wort, name, x in (("Seil", "Seil", -5.2), ("Klammer", "Klammer", -3.35), ("Kleber", "Kleber", -1.4)):
            self.bis_wort(6, wort)
            c = chip(name, WEISS, 28, GRAU).move_to([x, 1.75, 0])
            st = durchgestrichen(c)
            self.play(FadeIn(c, scale=1.2), run_time=0.25)
            self.play(Create(st), run_time=0.25)
            schweben(VGroup(c, st), 0.04, 0.5, x)
        # Was hält da das Auto fest.
        self.rhetorische_frage(7)
        self.ende()


# --- Szene 2: Willkommen, Thema --------------------------------------------------------------------------------
class Szene02(WattScene):
    def construct(self):
        logo = self.logo_intro(k_weiter=1)
        self.bis(1)
        alle_updater_weg(logo)
        self.play(logo.animate.scale(0.26).move_to([0, 3.0, 0]), run_time=self.rt(0.8, 1, 0.3), rate_func=smooth)
        titel = T("Magnetfeld und Spule", 64, GELB, HEAVY).move_to([0, 1.6, 0])
        self.bis_wort(1, "Magnetfeld")
        self.play(Write(titel), run_time=self.rt(1.1, 2))
        schweben(titel, 0.035, 0.45)

        # drei Ziele
        def ziel(x, zeilen, farbe):
            r = RoundedRectangle(width=4.1, height=2.2, corner_radius=0.2, stroke_color=farbe, stroke_width=4, fill_color=NAVY2, fill_opacity=1).move_to([x, -0.55, 0])
            t = VGroup(*[T(z, 24, WEISS, BOLD) for z in zeilen]).arrange(DOWN, buff=0.1).move_to([x, -1.1, 0])
            return VGroup(r, t)
        z1 = ziel(-4.5, ["Jeder Strom hat", "ein Magnetfeld"], ORANGE)
        z2 = ziel(0.0, ["Die Spule", "bündelt das Feld"], CYAN)
        z3 = ziel(4.5, ["Eisen macht", "es viel stärker"], METALL)
        ym = -0.1
        t1, t2, t3 = self.t_wort(2, "warum jeder"), self.t_wort(2, "wie eine"), self.t_wort(2, "warum Eisen")
        i1 = VGroup(strom_rein([-4.5, ym, 0], 0.16),
                    Feldbahn(ellipse_punkte([-4.5, ym, 0], 0.3, 1, -1, 40), n=1, tempo=0.7, an=lambda: rampe(uhr(), t1 + 0.2, 0.4), sw=3, tri=0.13),
                    Feldbahn(ellipse_punkte([-4.5, ym, 0], 0.5, 1, -1, 50), n=2, tempo=0.7, an=lambda: 0.7 * rampe(uhr(), t1 + 0.3, 0.4), sw=3, tri=0.13))
        sp2 = Spule([0.0, ym, 0], 1.7, 0.3, 6, sw=5)
        f2 = Feldbahn([[x, ym, 0] for x in np.linspace(-1.75, 1.75, 30)], n=2, tempo=0.9, an=lambda: rampe(uhr(), t2 + 0.2, 0.4), geschlossen=False, sw=4, tri=0.15)
        sp3 = Spule([4.5, ym, 0], 1.7, 0.3, 6, sw=5)
        k3 = eisenkern([4.5, ym, 0], 2.0, 0.34)
        f3 = VGroup(*[Feldbahn([[x, ym + dy, 0] for x in np.linspace(4.5 - 1.75, 4.5 + 1.75, 30)], n=2, tempo=0.9, an=lambda: rampe(uhr(), t3 + 0.3, 0.4), geschlossen=False,
                               sw=4, tri=0.14, phase=ph) for dy, ph in ((0.42, 0.0), (-0.42, 0.25))])
        self.warte_bis(t1)
        self.play(FadeIn(z1, shift=UP * 0.25), FadeIn(i1[0], scale=0.7), run_time=self.rt(0.5, 2, wort="wie eine"))
        self.add(i1[1], i1[2])
        self.warte_bis(t2)
        self.play(FadeIn(z2, shift=UP * 0.25), FadeIn(sp2.hinten), FadeIn(sp2.vorn), run_time=self.rt(0.5, 2, wort="warum Eisen"))
        self.add(sp2.hinten, f2, sp2.vorn)
        self.warte_bis(t3)
        self.play(FadeIn(z3, shift=UP * 0.25), FadeIn(sp3.hinten), FadeIn(k3), FadeIn(sp3.vorn), run_time=self.rt(0.5, 3))
        self.add(sp3.hinten, k3, sp3.vorn, f3)
        # wovon die Stärke abhängt, wie du sie berechnest
        self.bis_wort(3, "wovon")
        c1 = chip(f'{TH} = {NS} · {IS}', WEISS, 34, GELB, markup=True).move_to([-4.5, -2.75, 0])
        self.play(FadeIn(c1, shift=UP * 0.15), run_time=self.rt(0.5, 3, wort="berechnest"))
        self.bis_wort(3, "berechnest")
        hb = bruch(TH, LS, 30)
        c2i = VGroup(MT("H =", 34, WEISS, BOLD), hb).arrange(RIGHT, buff=0.18)
        c2 = VGroup(RoundedRectangle(width=c2i.width + 0.5, height=c2i.height + 0.3, corner_radius=0.14, stroke_color=GELB, stroke_width=3, fill_color=NAVY2, fill_opacity=1).move_to(c2i), c2i
                    ).move_to([-1.9, -2.95, 0])
        c1.generate_target()
        c1.target.move_to([-4.5, -2.95, 0])
        self.play(MoveToTarget(c1), FadeIn(c2, shift=UP * 0.15), run_time=self.rt(0.5, 4))
        schweben(c1, 0.035, 0.45)
        schweben(c2, 0.035, 0.45, 0.3)
        # am Ende: warum der Kran das Auto wieder loslässt
        self.bis_wort(4, "warum")
        an = ValueTracker(1.0)
        um = np.array([3.6, -2.72, 0])
        sch = always_redraw(lambda: magnetscheibe(um, 0.55, an.get_value()))
        au = auto_form(um + P(0, -1.36 * 0.42), 0.42)
        self.play(FadeIn(sch, shift=DOWN * 0.2), FadeIn(au, shift=DOWN * 0.2), run_time=self.rt(0.5, 4, wort="loslässt"))
        self.bis_wort(4, "loslässt")
        fz = T("?", 80, GELB, HEAVY).move_to([5.6, -3.0, 0])
        self.play(an.animate.set_value(0.0), au.animate(rate_func=rush_into).shift(DOWN * 0.42), FadeIn(fz, scale=1.6), run_time=0.45)
        wackeln(fz, 0.09, 1.0)
        self.play(au.animate(rate_func=there_and_back).shift(UP * 0.05), run_time=0.25)
        self.ende()


# --- Szene 3: Der gerade Leiter, Kompass, Schraubenregel ----------------------------------------------------------
def drehpfeil(mitte, rx, ry, phase, farbe=GELB, sw=5, deck=1.0):
    """Drehpfeil im Schrägbild (im Uhrzeigersinn von oben gesehen): Ellipse, hinten blasser, mit laufender Spitze."""
    m = np.array(mitte, dtype=float)
    vorn = VMobject(stroke_color=farbe, stroke_width=sw, stroke_opacity=deck).set_points_smoothly([m + P(rx * np.cos(w), ry * np.sin(w)) for w in np.linspace(0, -PI, 24)])
    hinten = VMobject(stroke_color=farbe, stroke_width=sw * 0.7, stroke_opacity=0.4 * deck).set_points_smoothly([m + P(rx * np.cos(w), ry * np.sin(w)) for w in np.linspace(PI, 0, 24)])
    w = -TAU * (phase % 1.0)
    d = np.array([rx * np.sin(w), -ry * np.cos(w), 0])
    vorne_dran = np.sin(w) < 0
    sp = Triangle(fill_color=farbe, fill_opacity=(1.0 if vorne_dran else 0.45) * deck, stroke_width=0).set(height=0.2).rotate(np.arctan2(d[1], d[0]) - PI / 2).move_to(
        m + P(rx * np.cos(w), ry * np.sin(w)))
    return VGroup(hinten, vorn, sp)


class Szene03(WattScene):
    def construct(self):
        C0, K = np.array([-0.4, -1.25, 0]), 0.36
        XQ, YT, YB, XD = -5.8, 2.45, -3.45, -0.4
        self.kapitel("Der gerade Leiter")
        platte = Polygon(C0 + P(-3.1, -0.98), C0 + P(3.1, -0.98), C0 + P(2.7, 0.98), C0 + P(-2.7, 0.98), fill_color="#22364D", fill_opacity=1, stroke_color="#5C7187", stroke_width=3)
        kante = Polygon(C0 + P(-3.1, -0.98), C0 + P(3.1, -0.98), C0 + P(3.1, -1.12), C0 + P(-3.1, -1.12), fill_color="#16263A", fill_opacity=1, stroke_color="#5C7187", stroke_width=3)
        loch = Ellipse(width=0.34, height=0.12, fill_color=NAVY, fill_opacity=1, stroke_width=0).move_to(C0)
        d_oben = Line([XD, YT, 0], C0, stroke_color=KUPFER, stroke_width=10).set_z_index(4)
        d_unten = Line([XD, C0[1] - 1.12, 0], [XD, YB, 0], stroke_color=KUPFER, stroke_width=10)
        self.play(FadeIn(VGroup(kante, platte, loch), shift=UP * 0.3), run_time=0.7)
        self.bis_wort(0, "mit einem")
        self.play(Create(d_oben), run_time=0.7, rate_func=linear)
        self.play(Create(d_unten), run_time=0.35, rate_func=linear)

        # Stromkreis
        src = gleichquelle([XQ, -0.5, 0], 1.0)
        sa, sb = np.array([-3.75, YT, 0]), np.array([-2.95, YT, 0])
        zu = ValueTracker(0.0)
        sch = always_redraw(lambda: schalter(sa, sb, zu.get_value()))
        l1 = zug([src.oben, [XQ, YT, 0], sa], WEISS)
        l2 = zug([sb, [XD, YT, 0]], WEISS)
        l3 = zug([[XD, YB, 0], [XQ, YB, 0], src.unten], WEISS)
        self.bis(1)
        self.play(Create(l2), Create(l1), Create(l3), FadeIn(sch), run_time=self.rt(1.0, 1, wort="Gleichspannungsquelle"))
        self.bis_wort(1, "Gleichspannungsquelle")
        self.play(FadeIn(src, scale=0.7), run_time=0.5)
        self.play(Indicate(src.pm, color=GELB, scale_factor=1.35), run_time=0.7)
        phi, nw, kd = ValueTracker(-PI / 2), ValueTracker(PI / 2), ValueTracker(0.0)

        def komp_bau():
            f = phi.get_value()
            g = kompass(C0 + P(1.5 * np.cos(f), K * 1.5 * np.sin(f)), 0.68, K, nw.get_value() + 0.1 * np.sin(TAU * 0.45 * uhr()))
            return g.set_opacity(kd.get_value()) if kd.get_value() < 0.999 else g
        komp = always_redraw(komp_bau).set_z_index(3)
        self.bis_wort(1, "Kompass")
        self.add(komp)
        self.play(kd.animate.set_value(1.0), run_time=0.5)
        # kein Strom: Nadel nach Norden
        self.bis(2)
        ks = chip("kein Strom", GRAU, 24).move_to([-3.35, 1.8, 0])
        self.play(FadeIn(ks, shift=UP * 0.1), run_time=0.4)
        mit(ks)
        npf = pfeil(C0 + P(2.2, 0.15), C0 + P(2.2, 0.8), GRAU, 5, 0.18)
        nt = T("Norden", 24, GRAU, BOLD).move_to(C0 + P(2.2, 1.28))
        self.bis_wort(2, "Norden")
        self.play(GrowArrow(npf), FadeIn(nt), run_time=0.5)
        self.play(nw.animate(rate_func=there_and_back).increment_value(0.22), run_time=0.8)

        # Schalter zu: Strom fließt, Nadel dreht weg
        strom, weg = ValueTracker(0.0), ValueTracker(0.0)
        weg.add_updater(lambda m, dt: m.increment_value(dt * 1.5 * strom.get_value()))
        self.add(weg)
        an_s = lambda: min(1.0, 1.5 * abs(strom.get_value()))
        f1 = Stromfluss([src.oben, [XQ, YT, 0], [XD, YT, 0], C0], n=12, versatz=weg.get_value, farbe=STROM, radius=0.07, an=an_s).set_z_index(6)
        f2 = Stromfluss([[XD, C0[1] - 1.12, 0], [XD, YB, 0], [XQ, YB, 0], src.unten], n=9, versatz=weg.get_value, farbe=STROM, radius=0.07, an=an_s).set_z_index(6)

        def ipf():
            s = strom.get_value()
            a = min(1.0, abs(s))
            y1, y2 = (2.0, 1.2) if s >= 0 else (1.2, 2.0)
            return VGroup(pfeil([XD - 1.2, y1, 0], [XD - 1.2, y2, 0], STROM, 6, 0.22), MT(IS, 34, WEISS, HEAVY).move_to([XD - 1.6, 1.6, 0])).set_opacity(a)
        ip = always_redraw(ipf)
        self.bis_wort(3, "schließt")
        self.add(f1, f2, ip)
        alle_updater_weg(ks)
        self.play(zu.animate.set_value(1.0), FadeOut(ks), run_time=0.3)
        self.play(strom.animate.set_value(1.0), run_time=0.5)
        self.bis_wort(3, "dreht")
        self.play(nw.animate.set_value(PI + 0.4), run_time=0.45, rate_func=smooth)
        self.play(nw.animate.set_value(PI - 0.18), run_time=0.3, rate_func=smooth)
        self.play(nw.animate.set_value(PI), run_time=0.25, rate_func=smooth)

        # Ørsted 1820
        self.bis(4)
        oe = VGroup(T("Hans Christian Ørsted", 26, WEISS, BOLD), T("1820", 54, GELB, HEAVY)).arrange(DOWN, buff=0.22)
        ok = passt(karte(oe, GELB, 0.32), 3.9).move_to([4.95, 1.3, 0])
        self.play(FadeIn(ok[0]), FadeIn(oe[0], shift=UP * 0.15), run_time=0.5)
        self.bis_wort(4, "achtzehnhundertzwanzig")
        self.play(FadeIn(oe[1], scale=1.5), run_time=0.4)
        mit(ok)

        # Magnetfeld: Ringe
        fcw, fccw, fs, gef = ValueTracker(0.0), ValueTracker(0.0), ValueTracker(1.0), ValueTracker(0.0)
        RAD = (0.75, 1.5, 2.25)
        BAS, DEL, DW = (1.0, 0.8, 0.6), (0.0, -0.3, -0.4), (3.0, 0.0, -2.0)
        ringe = VGroup()
        for i, r in enumerate(RAD):
            for ri, tr in ((-1, fcw), (1, fccw)):
                fb = Feldbahn(ellipse_punkte(C0, r, K, ri, 72, -PI / 2), n=2 + i, tempo=1.1, sw=4, tri=0.19,
                              an=lambda i=i, tr=tr: tr.get_value() * (BAS[i] + gef.get_value() * DEL[i]))
                fb.add_updater(lambda m, i=i: m.linie.set_stroke(width=(4.0 + gef.get_value() * DW[i]) * fs.get_value()))
                ringe.add(fb)
        ringe.set_z_index(2)
        self.bis(5)
        alle_updater_weg(ok)
        self.play(FadeOut(ok, shift=UP * 0.2), FadeOut(npf), FadeOut(nt), run_time=0.4)
        self.add(ringe)
        self.bis_wort(5, "entsteht")
        mf = chip("Magnetfeld", CYAN, 34, CYAN).move_to([4.95, 1.9, 0])
        self.play(fcw.animate.set_value(1.0), FadeIn(mf, shift=UP * 0.15), run_time=self.rt(1.0, 6))
        mit(mf)
        self.bis(6)
        fl = VGroup(T("Feldlinien:", 28, WEISS, BOLD), T("geschlossene Kreise", 28, CYAN, BOLD)).arrange(DOWN, buff=0.14)
        passt(fl, 3.8).move_to([4.95, 0.75, 0])
        self.play(FadeIn(fl[0], shift=UP * 0.1), run_time=0.4)
        self.bis_wort(6, "geschlossene")
        self.play(FadeIn(fl[1], shift=UP * 0.1), fs.animate(rate_func=there_and_back).set_value(1.7), run_time=0.8)
        mit(fl, phase=0.3)
        # Kompass wandert einmal im Kreis
        self.bis_wort(7, "zeigt")
        self.play(phi.animate.increment_value(-TAU), nw.animate.increment_value(-TAU), run_time=self.rt(3.4, 8), rate_func=smooth)

        # größer Strom, stärkeres Feld
        self.bis(8)
        alle_updater_weg(mf, fl)
        c1, c2 = chip("Strom größer", ORANGE, 30, ORANGE).move_to([4.95, 1.9, 0]), chip("Feld stärker", CYAN, 30, CYAN).move_to([4.95, 0.75, 0])
        pf = pfeil([4.95, 1.55, 0], [4.95, 1.12, 0], WEISS, 5, 0.18)
        self.play(FadeOut(mf), FadeOut(fl), FadeIn(c1, shift=UP * 0.1), strom.animate.set_value(2.2), run_time=0.6)
        self.bis_wort(8, "desto")
        self.play(GrowArrow(pf), FadeIn(c2, shift=UP * 0.1), fs.animate.set_value(1.9), run_time=0.6)
        # weiter weg, schwächer
        self.bis(9)
        c3, c4 = chip("weiter weg", GELB, 30, GELB).move_to([4.95, 1.9, 0]), chip("Feld schwächer", CYAN, 30, CYAN).move_to([4.95, 0.75, 0])
        ab = pfeil(C0 + P(0.3, 0), C0 + P(2.6, 0), GELB, 5, 0.2).set_z_index(3)
        self.play(FadeOut(c1), FadeOut(c2), FadeOut(pf), strom.animate.set_value(1.0), fs.animate.set_value(1.0), run_time=0.5)
        self.bis_wort(9, "weiter")
        self.play(GrowArrow(ab), FadeIn(c3, shift=UP * 0.1), run_time=0.6)
        self.bis_wort(9, "desto")
        pf2 = pfeil([4.95, 1.55, 0], [4.95, 1.12, 0], WEISS, 5, 0.18)
        self.play(GrowArrow(pf2), FadeIn(c4, shift=UP * 0.1), gef.animate.set_value(1.0), run_time=0.7)

        # Schraubenregel
        self.bis(10)
        self.play(FadeOut(c3), FadeOut(c4), FadeOut(pf2), FadeOut(ab), gef.animate.set_value(0.3), run_time=0.45)
        bd = passt(badge("Schraubenregel", GELB, NAVY, 34), 3.6).move_to([5.0, 3.25, 0])
        self.bis_wort(10, "Schraubenregel")
        self.play(FadeIn(bd, scale=0.7), run_time=0.45)
        kz = passt(T("auch: Korkenzieherregel", 24, GRAU, BOLD), 3.6).move_to([5.0, 2.5, 0])
        self.bis_wort(10, "Korkenzieherregel")
        self.play(FadeIn(kz, shift=UP * 0.1), run_time=0.4)
        ys, sd, dreh, dp = ValueTracker(2.1), ValueTracker(0.0), ValueTracker(0.0), ValueTracker(0.0)
        dreh.add_updater(lambda m, dt: m.increment_value(dt * dp.get_value()))
        self.add(dreh)

        def schraube_bau():
            g = VGroup(schraube_seite([XD, ys.get_value(), 0], 0.9, -dreh.get_value()),
                       drehpfeil([XD, ys.get_value() - 0.02, 0], 0.6, 0.2, dreh.get_value() * 0.8, GELB, 5))
            return deck(g, sd.get_value())
        scr = always_redraw(schraube_bau).set_z_index(5)
        self.bis_wort(11, "Schraube")
        self.add(scr)
        self.play(sd.animate.set_value(1.0), run_time=0.5)
        self.bis_wort(11, "hineindrehst")
        t_pm = self.t_wort(11, "Plus")
        self.play(dp.animate.set_value(1.0), run_time=0.3)
        self.play(ys.animate.set_value(1.6), run_time=max(0.4, t_pm - self.jetzt()), rate_func=linear)
        self.play(ys.animate.set_value(1.35), Indicate(src.pm[0], color=WEISS, scale_factor=1.6), run_time=0.6, rate_func=linear)
        self.bis_wort(11, "Minus")
        self.play(ys.animate.set_value(1.1), Indicate(src.pm[1], color=WEISS, scale_factor=1.6), run_time=0.6, rate_func=linear)

        # Blick von oben: Drehrichtung = Feldrichtung
        M = np.array([5.08, 0.1, 0])
        ins = ValueTracker(0.0)
        rahmen = RoundedRectangle(width=3.4, height=3.6, corner_radius=0.2, stroke_color=GRAU, stroke_width=3, fill_color=NAVY2, fill_opacity=1).move_to([5.08, 0.05, 0])
        tt = T("Blick von oben", 24, GRAU, BOLD).move_to([5.08, 1.52, 0])
        tu = T("im Uhrzeigersinn", 24, WEISS, BOLD).move_to([5.08, -1.42, 0])
        dw, fw = ValueTracker(5.0), ValueTracker(4.0)
        iv = VGroup()
        for ri, tr in ((-1, fcw), (1, fccw)):
            a = Feldbahn(ellipse_punkte(M, 0.55, 1, ri, 60, PI / 2), n=1, tempo=1.3, farbe=GELB, sw=5, tri=0.2, an=lambda tr=tr: ins.get_value() * tr.get_value())
            a.add_updater(lambda m: m.linie.set_stroke(width=dw.get_value()))
            b = Feldbahn(ellipse_punkte(M, 1.05, 1, ri, 80, PI / 2), n=3, tempo=1.1, sw=4, tri=0.19, an=lambda tr=tr: ins.get_value() * tr.get_value())
            b.add_updater(lambda m: m.linie.set_stroke(width=fw.get_value()))
            iv.add(a, b)

        def quer():
            g = strom_rein(M, 0.24) if strom.get_value() >= 0 else strom_raus(M, 0.24)
            return g.set_opacity(ins.get_value() * min(1.0, abs(strom.get_value())))
        qs = always_redraw(quer)
        self.bis(12)
        self.add(rahmen, iv, qs)
        self.play(FadeIn(rahmen), FadeIn(tt), ins.animate.set_value(1.0), ys.animate(rate_func=linear).set_value(0.95), run_time=0.5)
        self.bis_wort(12, "drehst")
        self.play(dw.animate(rate_func=there_and_back).set_value(10.0), ys.animate(rate_func=linear).set_value(0.75), run_time=0.8)
        self.bis_wort(12, "Feldlinien")
        self.play(fw.animate(rate_func=there_and_back).set_value(9.0), fs.animate(rate_func=there_and_back).set_value(1.9), FadeIn(tu, shift=UP * 0.1), run_time=0.8)

        # Umpolen
        self.bis(13)
        self.play(sd.animate.set_value(0.0), dp.animate.set_value(0.0), run_time=0.35)
        self.remove(scr)
        src2 = gleichquelle([XQ, -0.5, 0], 1.0, plus_oben=False)
        self.bis_wort(13, "um")
        self.play(Rotate(VGroup(src[1], src[2]), PI, about_point=np.array([XQ, -0.5, 0])), ReplacementTransform(src.pm[0], src2.pm[0]), ReplacementTransform(src.pm[1], src2.pm[1]),
                  run_time=0.6)
        self.play(Indicate(src2.pm, color=WEISS, scale_factor=1.35), strom.animate.set_value(-1.0), fcw.animate.set_value(0.0), FadeOut(tu), run_time=self.rt(1.0, 14))
        self.bis(14)
        tu2 = passt(T("gegen den Uhrzeigersinn", 24, WEISS, BOLD), 2.9).move_to([5.08, -1.42, 0])
        self.play(fccw.animate.set_value(1.0), FadeIn(tu2), run_time=0.7)
        self.bis_wort(14, "Nadel")
        self.play(nw.animate.increment_value(-PI - 0.4), run_time=0.5, rate_func=smooth)
        self.play(nw.animate.increment_value(0.58), run_time=0.3, rate_func=smooth)
        self.play(nw.animate.increment_value(-0.18), run_time=0.25, rate_func=smooth)
        self.ende()


# --- Szene 4: Die Spule, Durchflutung -----------------------------------------------------------------------------
def polknopf(buchstabe, farbe, mitte, r=0.3):
    return VGroup(Circle(r, fill_color=farbe, fill_opacity=1, stroke_color=UMRISS, stroke_width=3), T(buchstabe, 30, NAVY, HEAVY)).move_to(mitte)


def spalten_zeile(text1, text2, f2, y, x=4.5, breite=4.5):
    t = VGroup(T(text1, 26, GRAU, BOLD), T(text2, 26, f2, BOLD)).arrange(RIGHT, buff=0.16)
    passt(t, breite - 0.4).move_to([x, y, 0])
    return VGroup(zeile_karte(x, y, breite, 0.72), t)


class Szene04(WattScene):
    def construct(self):
        CM = np.array([-2.6, 0.55, 0])
        L, R = 3.6, 0.6
        YBAT = -2.75
        self.kapitel("Die Spule")
        # ein einzelner Draht: schwaches Feld
        draht = Line([-5.7, CM[1], 0], [0.5, CM[1], 0], stroke_color=KUPFER, stroke_width=9).set_z_index(3)
        f_d = ValueTracker(0.0)
        dr = VGroup(*[Feldbahn(ellipse_punkte([x, CM[1], 0], 0.2, 3.6, -1, 48), n=1, tempo=0.6, sw=3, tri=0.15, phase=0.3 * i, an=lambda: 0.55 * f_d.get_value())
                      for i, x in enumerate((-4.4, -2.6, -0.8))]).set_z_index(2)
        self.add(dr)
        self.play(Create(draht), run_time=0.6)
        sw_c = chip("schwaches Feld", GRAU, 28).move_to([CM[0], 2.1, 0])
        self.bis_wort(0, "schwaches")
        self.play(f_d.animate.set_value(1.0), FadeIn(sw_c, shift=UP * 0.1), run_time=0.5)
        mit(sw_c)

        # aufwickeln
        sp = Spule(CM, L, R, 8)
        sp.hinten.set_z_index(1)
        sp.vorn.set_z_index(3)
        self.bis(1)
        alle_updater_weg(sw_c)
        self.play(f_d.animate.set_value(0.0), FadeOut(sw_c), run_time=0.35)
        self.remove(dr)
        self.bis_wort(1, "wickelst")
        folge = [m for paar in zip(sp.vorn, sp.hinten) for m in paar]
        self.play(FadeOut(draht, run_time=0.5), LaggedStart(*[Create(m) for m in folge], lag_ratio=0.55), run_time=self.rt(2.2, 2), rate_func=linear)
        # Quelle und Zuleitungen
        bat = gleichquelle_quer([CM[0], YBAT, 0], 1.0)
        z1 = zug([bat.links, [sp.p_ein[0], YBAT, 0], sp.p_ein], WEISS).set_z_index(3)
        z2 = zug([sp.p_aus, [sp.p_aus[0], YBAT, 0], bat.rechts], WEISS).set_z_index(3)
        strom, weg = ValueTracker(0.0), ValueTracker(0.0)
        weg.add_updater(lambda m, dt: m.increment_value(dt * 1.5 * strom.get_value()))
        self.add(weg)
        an_s = lambda: min(1.0, 1.5 * abs(strom.get_value()))
        f1 = Stromfluss([bat.links, [sp.p_ein[0], YBAT, 0], sp.p_ein], n=5, versatz=weg.get_value, farbe=STROM, radius=0.07, an=an_s).set_z_index(6)
        f2 = Stromfluss([sp.p_aus, [sp.p_aus[0], YBAT, 0], bat.rechts], n=5, versatz=weg.get_value, farbe=STROM, radius=0.07, an=an_s).set_z_index(6)
        spf = sp.pfeile(WEISS, 0.2).set_z_index(4)
        self.bis(2)
        self.play(Create(z1), Create(z2), FadeIn(bat, scale=0.7), run_time=0.6)
        self.add(f1, f2)
        self.play(strom.animate.set_value(1.0), FadeIn(spf), run_time=0.4)
        # jede Windung ihr kleines Feld
        p = L / 8
        kl = VGroup(*[pfeil([CM[0] - L / 2 + (i + 0.62) * p, CM[1], 0], [CM[0] - L / 2 + (i + 1.04) * p, CM[1], 0], CYAN, 5, 0.16) for i in range(8)]).set_z_index(5)
        self.bis_wort(2, "eigenes")
        self.play(LaggedStart(*[GrowArrow(a) for a in kl], lag_ratio=0.25), run_time=self.rt(1.8, 2, wort="und im"))
        self.bis_wort(2, "alle")
        self.play(LaggedStart(*[a.animate(rate_func=there_and_back).scale(1.5) for a in kl], lag_ratio=0.1), run_time=self.rt(1.4, 3))
        # die Felder addieren sich
        gross = pfeil([CM[0] - L / 2 - 0.5, CM[1], 0], [CM[0] + L / 2 + 0.7, CM[1], 0], CYAN, 12, 0.4).set_z_index(5)
        self.bis(3)
        self.play(ReplacementTransform(kl, gross), run_time=self.rt(0.9, 4))
        # starkes, gerades Feld im Inneren
        f0, f1i, fa = ValueTracker(0.0), ValueTracker(0.0), ValueTracker(0.0)
        Q, SCHL = 0.42, ((0.42, 1.2, 0.6), (0.7, 1.8, 1.15))
        feld0 = spulenfeld(CM, L, R, an=f0.get_value, innen=(0.0,), schleifen=(), sw=5).set_z_index(2)
        feld1 = spulenfeld(CM, L, R, an=f1i.get_value, innen=(-Q, Q), schleifen=(), sw=5).set_z_index(2)
        felda = spulenfeld(CM, L, R, an=fa.get_value, innen=(), schleifen=SCHL, sw=4).set_z_index(2)
        self.add(feld0, feld1, felda)
        self.bis(4)
        z_in = spalten_zeile("innen:", "stark und gerade", CYAN, 2.0)
        self.play(FadeOut(gross), f0.animate.set_value(1.0), f1i.animate.set_value(1.0), run_time=0.6)
        self.bis_wort(4, "starkes")
        self.play(FadeIn(z_in, shift=UP * 0.12), run_time=0.45)
        # aussen grosse Bögen, wie beim Stabmagneten
        self.bis(5)
        z_au = spalten_zeile("außen:", "große Bögen", CYAN, 1.1)
        self.play(fa.animate.set_value(1.0), f1i.animate.set_value(0.0), run_time=1.0)
        self.bis_wort(5, "großen")
        self.play(FadeIn(z_au, shift=UP * 0.12), run_time=0.45)
        stab = stabmagnet(CM, L + 0.2, 2 * R + 0.16).set_z_index(7)
        self.bis_wort(5, "genau")
        self.play(FadeIn(stab), run_time=0.6)
        z_st = spalten_zeile("wie beim", "Stabmagneten", WEISS, 0.2)
        self.play(FadeIn(z_st, shift=UP * 0.12), run_time=0.45)
        # Nordpol und Südpol
        pn = polknopf("N", NORD, CM + P(L / 2 + 0.55, 0)).set_z_index(7)
        ps = polknopf("S", SUED, CM + P(-L / 2 - 0.5, 0)).set_z_index(7)
        self.bis(6)
        self.play(FadeOut(stab), run_time=0.5)
        self.bis_wort(6, "Nordpol")
        self.play(FadeIn(pn, scale=1.6), run_time=0.4)
        self.bis_wort(6, "Südpol")
        self.play(FadeIn(ps, scale=1.6), run_time=0.4)
        self.bis(7)
        z_n = VGroup(zeile_karte(4.5, -0.85, 4.5, 1.15),
                     VGroup(T("Nordpol:", 26, NORD, BOLD), T("Feldlinien treten aus", 26, WEISS, BOLD)).arrange(DOWN, buff=0.1).move_to([4.5, -0.85, 0]))
        self.play(FadeIn(z_n, shift=UP * 0.12), pn.animate(rate_func=there_and_back).scale(1.35), run_time=0.7)
        self.bis_wort(7, "austreten")
        aus = pfeil(CM + P(L / 2 + 1.0, 0.55), CM + P(L / 2 + 1.75, 0.55), GELB, 7, 0.26).set_z_index(6)
        self.play(GrowArrow(aus), run_time=0.4)
        self.play(aus.animate(rate_func=there_and_back).shift(RIGHT * 0.25), run_time=0.7)

        # Durchflutung
        self.bis(8)
        self.play(FadeOut(VGroup(z_in, z_au, z_st, z_n), shift=RIGHT * 0.3), FadeOut(aus), run_time=0.45)
        bd = passt(badge("Durchflutung", GELB, NAVY, 36), 4.4).move_to([4.5, 2.85, 0])
        self.bis_wort(8, "Durchflutung")
        self.play(FadeIn(bd, scale=0.7), run_time=0.45)
        th = MT(TH, 110, WEISS, BOLD).move_to([4.5, 1.35, 0])
        thn = T("Theta", 28, GRAU, BOLD).move_to([4.5, 0.4, 0])
        self.bis_wort(9, "griechische")
        self.play(FadeIn(th, scale=0.6), run_time=0.5)
        self.bis_wort(9, "Theta")
        self.play(FadeIn(thn, shift=UP * 0.1), th.animate(rate_func=there_and_back).scale(1.12), run_time=0.6)
        fo = passt(MT(f'{TH} = {NS} · {IS}', 70, WEISS, HEAVY), 3.2).move_to([4.4, 1.45, 0])
        ln = T("Windungszahl", 24, GELB, BOLD).next_to(fo[2], DOWN, buff=0.3).shift(LEFT * 0.95)
        li = T("Strom", 24, ORANGE, BOLD).next_to(fo[4], DOWN, buff=0.3).shift(RIGHT * 0.2)
        self.bis(10)
        self.play(ReplacementTransform(th, fo[0]), FadeOut(thn), FadeIn(fo[1]), run_time=0.5)
        self.bis_wort(10, "Windungszahl")
        self.play(FadeIn(fo[2], scale=1.5), FadeIn(ln, shift=UP * 0.1), sp.vorn.animate(rate_func=there_and_back).set_stroke(GELB, 13), run_time=0.7)
        self.bis_wort(10, "mal")
        self.play(FadeIn(fo[3]), run_time=0.25)
        self.bis_wort(10, "Strom")
        self.play(FadeIn(fo[4], scale=1.5), FadeIn(li, shift=UP * 0.1), strom.animate(rate_func=there_and_back).set_value(2.4), run_time=0.8)

        # Beispiele
        def reihe(markup, y):
            t = MT(markup, 40, WEISS, HEAVY)
            passt(t, 4.2).move_to([4.5, y, 0])
            return zeile_karte(4.5, y, 4.7, 0.86), t
        k1, r1 = reihe(f'{G("500")} · {O("2 A")} = {C("1000 A")}', -0.75)
        k2, r2 = reihe(f'{G("1000")} · {O("1 A")} = {C("1000 A")}', -1.8)
        lab1 = chip(f'{NS} = {G("500")},  {IS} = {O("2 A")}', WEISS, 28, GRAU, markup=True).move_to([CM[0], -3.45, 0])
        lab2 = chip(f'{NS} = {G("1000")},  {IS} = {O("1 A")}', WEISS, 28, GRAU, markup=True).move_to([CM[0], -3.45, 0])
        self.bis(11)
        self.play(FadeIn(k1), FadeIn(r1[0:3], shift=UP * 0.1), FadeIn(lab1[0]), FadeIn(lab1[1][0:5]), run_time=0.45)
        self.bis_wort(11, "zwei")
        self.play(FadeIn(r1[3:6], shift=UP * 0.1), FadeIn(lab1[1][5:]), strom.animate.set_value(1.6), run_time=0.45)
        self.bis_wort(11, "tausend")
        self.play(FadeIn(r1[6:], scale=1.3), run_time=0.45)
        # dieselben 1000 A mit 1000 Windungen und 1 A
        sp2 = Spule(CM, L, R, 16, sw=5)
        sp2.hinten.set_z_index(1)
        sp2.vorn.set_z_index(3)
        spf2 = sp2.pfeile(WEISS, 0.13).set_z_index(4)
        self.bis(12)
        self.play(FadeIn(k2), FadeIn(r2[7:], scale=1.3), run_time=0.45)
        self.bis_wort(12, "mit tausend")
        self.play(FadeIn(r2[0:4], shift=UP * 0.1), FadeOut(sp.hinten), FadeOut(sp.vorn), FadeOut(spf), FadeIn(sp2.hinten), FadeIn(sp2.vorn), FadeIn(spf2),
                  FadeOut(lab1), FadeIn(lab2[0]), FadeIn(lab2[1][0:6]), run_time=0.7)
        self.bis_wort(12, "einem")
        self.play(FadeIn(r2[4:7], shift=UP * 0.1), FadeIn(lab2[1][6:]), strom.animate.set_value(0.8), run_time=0.5)
        self.bis(13)
        merk = VGroup(T("Viele Windungen", 28, GELB, BOLD), T("ersetzen großen Strom", 28, WEISS, BOLD)).arrange(DOWN, buff=0.12)
        mk = passt(karte(merk, GELB, 0.22), 4.7).move_to([4.5, -3.05, 0])
        self.play(FadeIn(mk, shift=UP * 0.15), run_time=0.5)
        self.play(aufleuchten(mk[0], WEISS, 9), run_time=0.8)
        self.ende()


# --- Szene 5: Der Eisenkern, H und B, Sättigung --------------------------------------------------------------------
MUR = 'μ<sub>r</sub>'


def bereiche(mitte, a, nx=6, ny=4, zelle=0.6, seed=5):
    """Magnetische Bereiche im Eisen: kleine Pfeile, a = 0 durcheinander, a = 1 alle nach rechts (always_redraw)."""
    m = np.array(mitte, dtype=float)
    rng = np.random.default_rng(seed)
    w0 = rng.uniform(-PI, PI, nx * ny)
    # möglichst weit weg von «nach rechts», damit das Ausrichten sichtbar ist
    w0 = np.where(np.abs(w0) < 0.9, w0 + np.sign(w0 + 1e-6) * 1.4, w0)
    ph = rng.uniform(0, TAU, nx * ny)
    feld = VGroup(*[Square(zelle * 0.94, fill_color=EISEN, fill_opacity=1, stroke_color=EISEN_D, stroke_width=2).move_to(
        m + P((i - (nx - 1) / 2) * zelle, (j - (ny - 1) / 2) * zelle)) for i in range(nx) for j in range(ny)])

    def bau():
        av = float(np.clip(a() if callable(a) else a, 0, 1))
        g = VGroup()
        farbe = interpolate_color(ManimColor(NAVY), ManimColor(CYAN), 0.35 + 0.65 * av)
        for k, q in enumerate(feld):
            w = (1 - av) * (w0[k] + 0.25 * np.sin(TAU * 0.5 * uhr() + ph[k])) + av * 0.06 * np.sin(TAU * 0.8 * uhr() + ph[k])
            d = 0.36 * zelle * np.array([np.cos(w), np.sin(w), 0])
            g.add(pfeil(q.get_center() - d, q.get_center() + d, farbe, 5, 0.15))
        return g
    return feld, always_redraw(bau)


def erde_icon(mitte, r=0.62):
    m = np.array(mitte, dtype=float)
    kugel = Circle(r, fill_color="#2F6FA8", fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(m)
    land = VGroup(Polygon(m + P(-0.3 * r, 0.55 * r), m + P(0.15 * r, 0.7 * r), m + P(0.3 * r, 0.3 * r), m + P(0.0, 0.05 * r), m + P(-0.4 * r, 0.2 * r), fill_color="#5FAE6B", fill_opacity=1, stroke_width=0),
                  Polygon(m + P(0.1 * r, -0.15 * r), m + P(0.5 * r, -0.1 * r), m + P(0.45 * r, -0.6 * r), m + P(0.15 * r, -0.7 * r), fill_color="#5FAE6B", fill_opacity=1, stroke_width=0),
                  Polygon(m + P(-0.7 * r, -0.2 * r), m + P(-0.35 * r, -0.15 * r), m + P(-0.4 * r, -0.55 * r), fill_color="#5FAE6B", fill_opacity=1, stroke_width=0))
    linien = VGroup(*[Feldbahn([m + P(sg * (r * 0.25 + b * np.sin(w)), -1.25 * r * np.cos(w)) for w in np.linspace(0.25, PI - 0.25, 30)], n=2, tempo=0.7, sw=3, tri=0.16,
                               geschlossen=False, rand=0.2, phase=0.2 * k, deck=0.8) for k, (sg, b) in enumerate(((1, 0.8 * r), (-1, 0.8 * r), (1, 1.3 * r), (-1, 1.3 * r)))])
    land.add_updater(lambda mob, dt: mob.rotate(0.5 * dt * np.cos(TAU * 0.25 * uhr()), about_point=m))
    return VGroup(linien, kugel, land)


def neodym_icon(mitte, s=1.0):
    m = np.array(mitte, dtype=float)
    mag = VGroup(RoundedRectangle(width=1.1 * s, height=0.42 * s, corner_radius=0.08 * s, fill_color="#C9D2DB", fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(m + P(0, 0.35 * s)),
                 Line(m + P(-0.4 * s, 0.46 * s), m + P(0.25 * s, 0.46 * s), stroke_color=WEISS, stroke_width=4, stroke_opacity=0.8))
    kette = always_redraw(lambda: VGroup(*[Circle(0.11 * s, fill_color=STAHL, fill_opacity=1, stroke_color=UMRISS, stroke_width=2).move_to(
        m + P(0.11 * s * k * np.sin(TAU * 0.4 * uhr()), (0.03 - 0.22 * k) * s)) for k in range(4)]))
    return VGroup(kette, mag)


def mrt_icon(mitte, s=1.0):
    m = np.array(mitte, dtype=float)
    ring = VGroup(RoundedRectangle(width=1.5 * s, height=1.3 * s, corner_radius=0.3 * s, fill_color="#DDE4EA", fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(m + P(0, 0.1 * s)),
                  Circle(0.4 * s, fill_color="#0E1B2B", fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to(m + P(0, 0.12 * s)))
    liege = VGroup(RoundedRectangle(width=1.5 * s, height=0.1 * s, corner_radius=0.04 * s, fill_color="#8FA3B5", fill_opacity=1, stroke_color=UMRISS, stroke_width=2).move_to(m + P(0.35 * s, -0.1 * s)),
                   Rectangle(width=0.2 * s, height=0.42 * s, fill_color="#6B7C8D", fill_opacity=1, stroke_color=UMRISS, stroke_width=2).move_to(m + P(0.85 * s, -0.36 * s)))
    puls_r = always_redraw(lambda: Circle((0.4 + 0.16 * (0.5 + 0.5 * np.sin(TAU * 0.6 * uhr()))) * s, stroke_color=CYAN, stroke_width=4,
                                          stroke_opacity=0.55 + 0.35 * np.sin(TAU * 0.6 * uhr())).move_to(m + P(0, 0.12 * s)))
    return VGroup(ring, puls_r, liege)


class Szene05(WattScene):
    def construct(self):
        CM = np.array([-2.6, 0.55, 0])
        L, R, YBAT, XS = 3.6, 0.6, -2.6, 4.5
        self.kapitel("Der Eisenkern")
        sp = Spule(CM, L, R, 8)
        sp.hinten.set_z_index(1)
        sp.vorn.set_z_index(3)
        spf = sp.pfeile(WEISS, 0.2).set_z_index(4)
        bat = gleichquelle_quer([CM[0], YBAT, 0], 1.0)
        pa, pb = [bat.links, [sp.p_ein[0], YBAT, 0], sp.p_ein], [sp.p_aus, [sp.p_aus[0], YBAT, 0], bat.rechts]
        z1, z2 = zug(pa, WEISS).set_z_index(3), zug(pb, WEISS).set_z_index(3)
        weg = ValueTracker(0.0)
        weg.add_updater(lambda m, dt: m.increment_value(dt * 1.5))
        fl1 = Stromfluss(pa, n=5, versatz=weg.get_value, farbe=STROM, radius=0.07).set_z_index(6)
        fl2 = Stromfluss(pb, n=5, versatz=weg.get_value, farbe=STROM, radius=0.07).set_z_index(6)
        fe, fp = ValueTracker(0.0), ValueTracker(1.0)   # fe: 0 Luft, 1 Eisen; fp: Puls
        feld0 = spulenfeld(CM, L, R, an=lambda: 0.6 + 0.4 * fe.get_value(), innen=(0.0,), schleifen=())
        felda = spulenfeld(CM, L, R, an=lambda: 0.5 + 0.5 * fe.get_value(), innen=(), schleifen=((0.3, 1.0, 0.5),))
        feldb = spulenfeld(CM, L, R, an=fe.get_value, innen=(), schleifen=((0.5, 1.4, 0.9), (0.7, 1.65, 1.3)))
        felder = VGroup(feld0, felda, feldb).set_z_index(2)
        for gr in felder:
            for fb in gr:
                fb.add_updater(lambda m: m.linie.set_stroke(width=(3.0 + 3.0 * fe.get_value()) * fp.get_value()))
        kx = ValueTracker(CM[0] - 6.6)
        kern = eisenkern([kx.get_value(), CM[1], 0], L + 0.5, 0.74).set_z_index(2)
        kern.add_updater(lambda m: m.move_to([kx.get_value(), CM[1], 0]))
        self.add(weg, kern, felder)
        self.play(FadeIn(VGroup(sp.hinten, sp.vorn, spf, bat, z1, z2)), FadeIn(fl1), FadeIn(fl2), run_time=0.7)
        mg = chip("richtiger Magnet", GELB, 30, GELB).move_to([XS, 2.0, 0])
        self.bis_wort(0, "richtigen")
        self.play(FadeIn(mg, shift=UP * 0.12), run_time=0.45)
        mit(mg)
        # Kern hinein
        self.bis(1)
        ek = chip("Kern aus Eisen", WEISS, 26, EISEN).move_to(CM + P(0, -1.05)).set_z_index(7)
        zeit_einblenden(ek, self.t_wort(1, "Kern"), 0.4)
        self.add(ek)
        self.play(kx.animate.set_value(CM[0]), fe.animate.set_value(1.0), run_time=self.rt(2.0, 2), rate_func=smooth)
        # Spule dieselbe, Strom derselbe, Feld viel stärker
        self.bis(2)
        alle_updater_weg(mg, ek)
        za = spalten_zeile("Spule:", "dieselbe", KUPFER, 2.0, XS)
        zb = spalten_zeile("Strom:", "derselbe", ORANGE, 1.1, XS)
        zc = spalten_zeile("Feld:", "viel stärker", CYAN, 0.2, XS)
        self.play(FadeOut(mg), FadeOut(ek), FadeIn(za, shift=UP * 0.12), sp.vorn.animate(rate_func=there_and_back).set_stroke(WEISS, 12), run_time=0.7)
        self.bis_wort(2, "der Strom")
        self.play(FadeIn(zb, shift=UP * 0.12), run_time=0.45)
        self.bis_wort(2, "trotzdem")
        self.play(FadeIn(zc, shift=UP * 0.12), fp.animate(rate_func=there_and_back).set_value(1.7), run_time=1.2)
        self.play(aufleuchten(zc[0], CYAN, 9), run_time=0.8)

        # magnetische Bereiche
        self.bis(3)
        PM = np.array([XS, 0.55, 0])
        aus = ValueTracker(0.0)
        rahmen = RoundedRectangle(width=4.2, height=2.9, corner_radius=0.2, stroke_color=GELB, stroke_width=3, fill_color=NAVY2, fill_opacity=1).move_to(PM)
        zellen, pfeile_b = bereiche(PM, aus.get_value, 6, 4, 0.62)
        lupe = Circle(0.2, stroke_color=GELB, stroke_width=4).move_to(CM + P(0.95, 0)).set_z_index(7)
        l1 = Line(lupe.get_top(), rahmen.get_corner(UL), stroke_color=GELB, stroke_width=2, stroke_opacity=0.6).set_z_index(7)
        l2 = Line(lupe.get_bottom(), rahmen.get_corner(DL), stroke_color=GELB, stroke_width=2, stroke_opacity=0.6).set_z_index(7)
        tb = passt(T("winzige magnetische Bereiche", 26, WEISS, BOLD), 4.2).move_to([XS, 2.4, 0])
        self.play(FadeOut(VGroup(za, zb, zc)), FadeIn(lupe, scale=2.0), run_time=0.4)
        self.play(Create(l1), Create(l2), FadeIn(rahmen), FadeIn(zellen), FadeIn(tb), run_time=0.5)
        self.add(pfeile_b)
        c_a = chip("noch durcheinander", GRAU, 24).move_to([XS, -1.4, 0])
        self.play(FadeIn(c_a), run_time=0.3)
        self.bis_wort(3, "ausrichten")
        c_b = chip("ausgerichtet: Feld wird stärker", CYAN, 24, CYAN)
        passt(c_b, 4.4).move_to([XS, -1.4, 0])
        self.play(aus.animate.set_value(1.0), run_time=self.rt(1.6, 3, wort="verstärken"), rate_func=smooth)
        self.bis_wort(3, "verstärken")
        self.play(FadeOut(c_a), FadeIn(c_b), fp.animate(rate_func=there_and_back).set_value(1.6), run_time=0.9)

        # Permeabilitätszahl
        self.bis(4)
        self.play(FadeOut(VGroup(rahmen, zellen, tb, c_b, lupe, l1, l2)), FadeOut(pfeile_b), run_time=0.4)
        self.remove(pfeile_b)
        bd = passt(badge("Permeabilitätszahl", GELB, NAVY, 34), 4.5).move_to([XS, 2.75, 0])
        mu = MT(MUR, 100, GELB, HEAVY).move_to([XS, 1.55, 0])
        self.bis_wort(4, "Permeabilitätszahl")
        self.play(FadeIn(bd, scale=0.7), run_time=0.45)
        self.play(FadeIn(mu, scale=0.6), run_time=0.45)
        mit(mu)

        def stoff(name, wert, farbe, y):
            t = MT(f'{name}  {MUR} ≈ <span foreground="{farbe}">{wert}</span>', 34, WEISS, HEAVY).scale(0.74).move_to([XS, y, 0])
            return VGroup(zeile_karte(XS, y, 4.7, 0.86), t)
        s_l, s_e = stoff("Luft:", "1", CYAN, 0.2), stoff("Eisen:", "300 bis 10 000", GELB, -0.85)
        self.bis(5)
        self.play(FadeIn(s_l, shift=UP * 0.12), kx.animate.set_value(CM[0] - 6.6), fe.animate.set_value(0.0), run_time=self.rt(1.5, 6))
        self.bis(6)
        self.play(FadeIn(s_e[0]), FadeIn(s_e[1][0:9], shift=UP * 0.12), kx.animate.set_value(CM[0]), fe.animate.set_value(1.0), run_time=1.5)
        self.bis_wort(6, "dreihundert")
        self.play(FadeIn(s_e[1][9:12], scale=1.3), run_time=0.35)
        self.bis_wort(6, "und zehntausend")
        self.play(FadeIn(s_e[1][12:], scale=1.3), run_time=0.45)

        # H und B
        self.bis(7)
        alle_updater_weg(mu)
        self.play(FadeOut(VGroup(bd, mu, s_l, s_e), shift=RIGHT * 0.3), run_time=0.4)
        kh = RoundedRectangle(width=4.7, height=2.75, corner_radius=0.2, stroke_color=WEISS, stroke_width=3, fill_color=NAVY2, fill_opacity=1).move_to([XS, 1.75, 0])
        kb = RoundedRectangle(width=4.7, height=3.3, corner_radius=0.2, stroke_color=CYAN, stroke_width=3, fill_color=NAVY2, fill_opacity=1).move_to([XS, -1.725, 0])
        th_ = MT('Feldstärke <span foreground="#FFFFFF">H</span>', 32, GRAU, HEAVY).move_to([XS, 2.75, 0])
        tb_ = MT(f'Flussdichte {BS}', 32, GRAU, HEAVY).move_to([XS, -0.45, 0])
        self.play(FadeIn(kh), FadeIn(th_), run_time=0.45)
        self.bis_wort(7, "auseinanderhalten")
        self.play(FadeIn(kb), FadeIn(tb_), run_time=0.45)
        self.bis(8)
        h1 = T("gibt die Spule vor", 26, WEISS, BOLD).move_to([XS, 2.2, 0])
        self.play(aufleuchten(kh, GELB, 8), run_time=0.7)
        self.bis_wort(8, "Spule")
        self.play(FadeIn(h1, shift=UP * 0.1), sp.vorn.animate(rate_func=there_and_back).set_stroke(GELB, 12), run_time=0.7)
        # H = Θ / l
        hb = bruch(TH, LS, 40)
        hf = VGroup(MT("H =", 44, WEISS, HEAVY), hb).arrange(RIGHT, buff=0.22).move_to([XS - 0.75, 1.25, 0])
        self.bis(9)
        self.play(FadeIn(hf[0]), run_time=0.35)
        self.bis_wort(9, "Durchflutung")
        self.play(FadeIn(hb.oben, scale=1.4), run_time=0.4)
        self.bis_wort(9, "geteilt")
        self.play(Create(hb.strich), run_time=0.3)
        # mittlere Feldlinie gelb, mit l
        y0, a_, b_ = CM[1] + 0.5 * R, L / 2 + 0.9, 0.7
        mpts = []
        for w in np.linspace(-PI / 2, 1.5 * PI, 120, endpoint=False):
            c, s_ = np.cos(w), np.sin(w)
            mpts.append(np.array([CM[0] + a_ * np.sign(c) * abs(c) ** 0.8, y0 + (b_ + b_ * np.sign(s_) * abs(s_) ** 0.8), 0]))
        ml = DashedVMobject(VMobject(stroke_color=GELB, stroke_width=7).set_points_as_corners(mpts + mpts[:1]), num_dashes=34, dashed_ratio=0.6).set_z_index(5)
        ll = MT(LS, 44, GELB, HEAVY).move_to(CM + P(0, 1.7)).set_z_index(7)
        llk = Circle(0.3, fill_color=NAVY, fill_opacity=0.9, stroke_color=GELB, stroke_width=3).move_to(ll).set_z_index(6)
        self.bis_wort(9, "mittlere")
        self.play(Create(ml), FadeIn(hb.unten, scale=1.4), run_time=self.rt(1.3, 10))
        self.play(FadeIn(llk), FadeIn(ll), run_time=0.3)
        eh = VGroup(T("Einheit:", 24, GRAU, BOLD), T("A/m", 34, GELB, HEAVY)).arrange(DOWN, buff=0.1).move_to([XS + 1.25, 1.25, 0])
        self.bis(10)
        self.play(FadeIn(eh[0]), run_time=0.3)
        self.bis_wort(10, "Ampär")
        self.play(FadeIn(eh[1], scale=1.4), run_time=0.4)
        # B
        self.bis(11)
        self.play(FadeOut(ml), FadeOut(ll), FadeOut(llk), aufleuchten(kb, GELB, 8), run_time=0.7)
        b1 = passt(T("das Feld, das wirklich da ist", 26, WEISS, BOLD), 4.3).move_to([XS, -1.0, 0])
        self.bis_wort(11, "wirklich")
        self.play(FadeIn(b1, shift=UP * 0.1), fp.animate(rate_func=there_and_back).set_value(1.6), run_time=1.0)
        bf = MT(f'{BS} = μ<sub>0</sub> · <span foreground="{GELB}">{MUR}</span> · H', 38, WEISS, HEAVY)
        passt(bf, 4.2).move_to([XS, -1.7, 0])
        bst = passt(T("hängt vom Stoff ab", 24, GELB, BOLD), 4.2).move_to([XS, -2.3, 0])
        self.bis(12)
        self.play(FadeIn(bf, shift=UP * 0.1), run_time=0.45)
        self.bis_wort(12, "Stoff")
        self.play(FadeIn(bst), kern.animate(rate_func=there_and_back).set_stroke(GELB, 8), run_time=0.8)
        eb = VGroup(T("Einheit:", 24, GRAU, BOLD), T("Tesla (T)", 28, GELB, HEAVY)).arrange(RIGHT, buff=0.22).move_to([XS, -2.9, 0])
        self.bis_wort(12, "Einheit")
        self.play(FadeIn(eb[0]), run_time=0.3)
        self.bis_wort(12, "Tesla")
        self.play(FadeIn(eb[1], scale=1.3), run_time=0.4)

        # Werte zum Vergleich
        self.bis(13)
        alles_weg(self, 0.45)
        kopf = MT(f'Flussdichte {BS} im Vergleich', 34, WEISS, HEAVY).move_to([0, 2.55, 0])
        self.play(FadeIn(kopf, shift=UP * 0.15), run_time=0.45)

        def wertkarte(x, y, icon, name, wert, notiz):
            r = RoundedRectangle(width=4.0, height=3.5, corner_radius=0.22, stroke_color=GRAU, stroke_width=3, fill_color=NAVY2, fill_opacity=1).move_to([x, y, 0])
            n = passt(T(name, 26, WEISS, BOLD), 3.6).move_to([x, y - 0.35, 0])
            w = T(wert, 42, GELB, HEAVY).move_to([x, y - 0.95, 0])
            no = T(notiz, 20, GRAU, BOLD).move_to([x, y - 1.45, 0])
            return r, n, w, no, icon
        y1, y2, y3 = -0.85, -0.55, -0.25
        k1 = wertkarte(-4.6, y1, erde_icon([-4.6, y1 + 0.9, 0], 0.52), "Erdmagnetfeld", "knapp 50 µT", "in Mitteleuropa")
        k2 = wertkarte(0.0, y2, neodym_icon([0.0, y2 + 0.85, 0], 1.0), "Neodym-Magnet", "gut 1 T", "Dauermagnet")
        k3 = wertkarte(4.6, y3, mrt_icon([4.6, y3 + 0.85, 0], 0.72), "Magnetresonanztomograf", "1,5 bis 3 T", "in der Medizin")
        for (r, n, w, no, ic), k, wort, wn in ((k1, 14, "fünfzig", "Mitteleuropa"), (k2, 15, "ein Tesla", "Neodym-Magnet"), (k3, 16, "eineinhalb", "Medizin")):
            self.bis(k)
            self.play(FadeIn(r, shift=UP * 0.2), FadeIn(n, shift=UP * 0.2), run_time=0.45)
            self.add(ic)
            self.bis_wort(k, wn)
            self.play(FadeIn(no, shift=UP * 0.1), run_time=0.3)
            self.bis_wort(k, wort)
            self.play(FadeIn(w, scale=1.4), run_time=0.45)
            self.play(aufleuchten(r, GELB, 8), run_time=0.7)
            puls(w, 0.05, 0.7)

        # Sättigung
        self.bis(17)
        alles_weg(self, 0.45)
        O_, BX, BY = np.array([-5.7, -2.75, 0]), 6.3, 2.05
        kurve = lambda x: 2.0 * (1 - np.exp(-7.0 * x))
        pk = lambda x: O_ + P(BX * x, BY * kurve(x))
        ax = VGroup(pfeil(O_, O_ + P(BX + 0.6, 0), WEISS, 5, 0.22), pfeil(O_, O_ + P(0, 5.1), WEISS, 5, 0.22))
        la_h = MT('H', 34, WEISS, HEAVY).move_to(O_ + P(BX + 0.95, 0))
        la_s = T("mehr Strom", 22, ORANGE, BOLD).move_to(O_ + P(BX - 0.35, -0.4))
        la_b = MT(BS, 34, WEISS, HEAVY).move_to(O_ + P(0, 5.4))
        xw = ValueTracker(0.0)

        def kurve_bau():
            x = max(xw.get_value(), 0.004)
            return VMobject(stroke_color=CYAN, stroke_width=8).set_points_smoothly([pk(q) for q in np.linspace(0, x, 60)])
        kv = always_redraw(kurve_bau)
        pkt = always_redraw(lambda: Dot(pk(xw.get_value()), radius=0.13, color=GELB))
        PM2 = np.array([4.75, 0.7, 0])
        rahmen2 = RoundedRectangle(width=4.2, height=2.9, corner_radius=0.2, stroke_color=GRAU, stroke_width=3, fill_color=NAVY2, fill_opacity=1).move_to(PM2)
        zellen2, pfeile2 = bereiche(PM2, lambda: (kurve(xw.get_value()) / 2.0) ** 1.6, 6, 4, 0.62, seed=11)
        tb2 = T("magnetische Bereiche", 24, GRAU, BOLD).move_to([4.75, 2.5, 0])
        self.play(FadeIn(ax), FadeIn(la_h), FadeIn(la_b), FadeIn(la_s), FadeIn(rahmen2), FadeIn(zellen2), FadeIn(tb2), run_time=0.5)
        self.add(kv, pkt, pfeile2)
        self.play(xw.animate.set_value(0.2), run_time=self.rt(1.3, 18), rate_func=linear)
        grenze = DashedLine(O_ + P(0, BY * 2.0), O_ + P(BX + 0.3, BY * 2.0), stroke_color=GELB, stroke_width=4, dash_length=0.16)
        gt = T("rund 2 T", 30, GELB, HEAVY).move_to(O_ + P(1.2, BY * 2.0 + 0.38))
        self.bis_wort(18, "zwei")
        self.play(Create(grenze), FadeIn(gt), xw.animate(rate_func=linear).set_value(0.3), run_time=0.7)
        self.play(xw.animate.set_value(0.55), run_time=self.rt(2.6, 19), rate_func=linear)
        bg = badge("gesättigt", GELB, NAVY, 36).move_to([4.75, -1.45, 0])
        self.bis_wort(19, "gesättigt")
        self.play(FadeIn(bg, scale=0.7), run_time=0.45)
        self.bis_wort(19, "mehr Strom")
        x0 = xw.get_value()
        pw = pfeil(pk(x0) + P(0, -0.75), pk(1.0) + P(0, -0.75), ORANGE, 6, 0.24)
        tw = T("viel mehr Strom", 24, ORANGE, BOLD).next_to(pw, DOWN, buff=0.14)
        self.play(xw.animate.set_value(1.0), GrowArrow(pw), FadeIn(tw), run_time=self.rt(1.6, 19, wort="kaum"), rate_func=linear)
        tk = T("kaum mehr Feld", 24, CYAN, BOLD).move_to(pk(1.0) + P(-1.1, 0.75))
        self.bis_wort(19, "kaum")
        self.play(FadeIn(tk, shift=UP * 0.1), run_time=0.4)
        puls(pkt, 0.12, 1.2)
        self.ende()


# --- Szene 6: Im Alltag – Schütz, Magnetventil, Türöffner ----------------------------------------------------------
def etikett(text, ort, ziel, farbe=WEISS, size=24):
    """Beschriftung mit dünner Hinweislinie und Punkt am Ziel."""
    t = T(text, size, farbe, BOLD).move_to(ort)
    z = np.array(ziel, dtype=float)
    d = z - t.get_center()
    if abs(d[0]) / max(t.width, 0.1) > abs(d[1]) / max(t.height, 0.1):
        a = t.get_center() + P(np.sign(d[0]) * (t.width / 2 + 0.1), 0)
    else:
        a = t.get_center() + P(0, np.sign(d[1]) * (t.height / 2 + 0.1))
    return VGroup(t, Line(a, z, stroke_color=farbe, stroke_width=2.5, stroke_opacity=0.8), Dot(z, radius=0.055, color=farbe))


def sichtbar(bau, vis):
    """always_redraw mit Deckkraft-Tracker (damit sich Schnittbilder ein- und ausblenden lassen)."""
    def f():
        return deck(bau(), vis.get_value())
    return always_redraw(f)


def summen(mitte, s=1.0, an=1.0):
    """Kleine Schallbögen (es summt)."""
    m = np.array(mitte, dtype=float)
    g = VGroup()
    for k in range(3):
        ph = (uhr() * 1.6 + k / 3) % 1.0
        g.add(Arc(radius=(0.18 + 0.42 * ph) * s, start_angle=-0.6, angle=1.2, arc_center=m, stroke_color=GELB, stroke_width=4, stroke_opacity=an * (1 - ph)))
    return g


class Szene06(WattScene):
    def construct(self):
        self.kapitel("Im Alltag")
        O_, S_ = np.array([1.5, -2.95, 0]), 1.6
        IM = np.array([-4.75, -0.1, 0])
        XR = 5.7
        Qw = lambda x, y: O_ + P(S_ * x, S_ * y)
        frag = VGroup(*[VGroup(RoundedRectangle(width=2.6, height=2.6, corner_radius=0.25, stroke_color=GRAU, stroke_width=3, fill_color=NAVY2, fill_opacity=1), T("?", 90, GELB, HEAVY)
                               ).move_to([x, -0.2, 0]) for x in (-3.6, 0, 3.6)])
        self.play(LaggedStart(*[FadeIn(f, scale=0.7) for f in frag], lag_ratio=0.3), run_time=1.3)
        for i, f in enumerate(frag):
            wackeln(f[1], 0.1, 1.0, 0.2 * i)

        def kopf(text):
            return passt(badge(text, GELB, NAVY, 36), 4.2).move_to([1.5, 2.78, 0])

        def name(text):
            return T(text, 30, WEISS, BOLD).move_to(IM + P(0, -1.8))

        # ---- 1: Wallbox, Schütz ----
        vis, vism, z, an, led, lade, sig = [ValueTracker(0.0) for _ in range(7)]
        kab = wallbox_icon(IM, 1.0).kabel
        ic = sichtbar(lambda: wallbox_icon(IM, 1.0, led.get_value()), vis)
        me = sichtbar(lambda: schuetz_form(O_, S_, z.get_value(), an.get_value()), vism)
        sigp = always_redraw(lambda: Dot(kab[int(round((1 - sig.get_value()) * (len(kab) - 1)))], radius=0.1, color=GELB).set_opacity(1.0 if 0.02 < sig.get_value() < 0.98 else 0.0))
        kabs = Stromfluss(kab, n=4, versatz=lambda: 1.2 * uhr(), farbe=GELB, radius=0.06, an=lade.get_value)
        ls = schuetz_strom(O_, S_, lade.get_value)
        nm, kp = name("Wallbox"), kopf("Schütz")
        netz = T("Netz", 22, GRAU, BOLD).move_to(Qw(-1.55, 1.95))
        zauto = T("Auto", 22, GRAU, BOLD).move_to(Qw(1.55, 1.95))
        self.bis(1)
        alle_updater_weg(frag)
        self.add(ic)
        self.play(FadeOut(frag), vis.animate.set_value(1.0), FadeIn(nm), run_time=0.5)
        self.add(sigp, kabs)
        self.bis_wort(1, "Schütz")
        self.add(me, ls)
        self.play(vism.animate.set_value(1.0), FadeIn(kp, scale=0.7), FadeIn(netz), FadeIn(zauto), run_time=0.5)
        mit(kp, nm)
        # ein Schalter, den eine Spule betätigt
        rk = DashedVMobject(RoundedRectangle(width=2.3 * S_, height=1.15 * S_, corner_radius=0.15, stroke_color=GELB, stroke_width=4), num_dashes=40).move_to(Qw(0, 2.68))
        e_sch = etikett("Schalter", [XR, Qw(0, 2.68)[1], 0], Qw(1.2, 2.68), GELB)
        self.bis_wort(2, "Schalter")
        self.play(Create(rk), FadeIn(e_sch), run_time=0.5)
        e_sp = etikett("Spule", Qw(-2.4, 0.67), Qw(-0.87, 0.67), KUPFER)
        self.bis_wort(2, "Spule")
        self.play(FadeIn(e_sp), an.animate(rate_func=there_and_back).set_value(0.9), run_time=0.9)
        # Auto meldet sich, Spule bekommt Strom
        self.bis(3)
        self.play(FadeOut(rk), FadeOut(e_sch), sig.animate(rate_func=linear).set_value(1.0), led.animate.set_value(0.5), run_time=self.rt(1.4, 3, wort="bekommt"))
        self.bis_wort(3, "bekommt")
        c_st = chip("mit Strom", GELB, 26, GELB).move_to([XR, Qw(0, 0.67)[1], 0])
        self.play(an.animate.set_value(1.0), FadeIn(c_st, shift=UP * 0.1), run_time=0.45)
        # Anker, Kontakte, Ladestrom
        e_an = etikett("Anker", [XR - 0.2, Qw(0, 1.19)[1] + 0.1, 0], Qw(1.22, 1.19), WEISS)
        self.bis_wort(4, "zieht")
        self.play(z.animate.set_value(1.0), run_time=0.22, rate_func=rush_into)
        self.play(FadeIn(e_an), run_time=0.3)
        self.bis_wort(4, "Kontakte")
        self.play(klack_ringe(self, Qw(-0.6, 2.5), GELB, 0.5), klack_ringe(self, Qw(0.6, 2.5), GELB, 0.5))
        c_la = chip("Ladestrom", GELB, 26, GELB).move_to([XR, Qw(0, 3.0)[1], 0])
        self.bis_wort(4, "Ladestrom")
        self.play(lade.animate.set_value(1.0), led.animate.set_value(1.0), FadeIn(c_la, shift=UP * 0.1), run_time=0.45)
        # Strom weg: Feder drückt auseinander
        self.bis_wort(5, "weg")
        c_os = chip("ohne Strom", GRAU, 26, GRAU).move_to([XR, Qw(0, 0.67)[1], 0])
        self.play(an.animate.set_value(0.0), FadeOut(c_st), FadeIn(c_os), run_time=0.35)
        e_fe = etikett("Feder", Qw(-1.7, 3.1), Qw(-0.15, 2.5), WEISS)
        self.bis_wort(5, "drückt")
        self.play(z.animate.set_value(0.0), lade.animate.set_value(0.0), led.animate.set_value(0.0), FadeOut(c_la), FadeIn(e_fe), run_time=0.3)
        self.play(e_fe[0].animate(rate_func=there_and_back).scale(1.25), run_time=0.8)

        # ---- 2: Waschmaschine, Magnetventil ----
        self.bis(6)
        alle_updater_weg(kp, nm)
        self.play(vis.animate.set_value(0.0), vism.animate.set_value(0.0), FadeOut(VGroup(nm, kp, netz, zauto, e_sp, e_an, e_fe, c_os)), run_time=0.35)
        self.remove(ic, me, ls, sigp, kabs)
        z2, an2, w2, pegel = [ValueTracker(0.0) for _ in range(4)]
        ic2 = sichtbar(lambda: waschmaschine_icon(IM, 1.0, pegel.get_value()), vis)
        me2 = sichtbar(lambda: ventil_form(O_, S_, z2.get_value(), an2.get_value(), w2.get_value()), vism)
        wd = ventil_wasser(O_, S_, w2.get_value)
        nm2, kp2 = name("Waschmaschine"), kopf("Magnetventil")
        e_wa = etikett("Wasser", Qw(-2.45, 0.25), Qw(-1.8, 0.25), WASSER)
        self.add(ic2)
        self.play(vis.animate.set_value(1.0), FadeIn(nm2), run_time=0.45)
        self.bis_wort(6, "Magnetventil")
        self.add(me2, wd)
        self.play(vism.animate.set_value(1.0), FadeIn(kp2, scale=0.7), FadeIn(e_wa), run_time=0.5)
        mit(kp2, nm2)
        # ohne Strom: zu
        self.bis(7)
        c_o = chip("ohne Strom", GRAU, 26, GRAU).move_to([XR, 2.35, 0])
        self.play(FadeIn(c_o, shift=UP * 0.1), run_time=0.4)
        e_f2 = etikett("Feder", [XR - 0.9, Qw(0, 2.75)[1], 0], Qw(0.14, 2.75), WEISS)
        self.bis_wort(7, "Feder")
        self.play(FadeIn(e_f2), run_time=0.35)
        e_ko = etikett("Kolben", Qw(-2.4, 1.28), Qw(-0.24, 1.28), WEISS)
        self.bis_wort(7, "Kolben")
        self.play(FadeIn(e_ko), run_time=0.35)
        e_vs = etikett("Ventilsitz", [XR - 0.3, Qw(0, 0.3)[1], 0], Qw(0.34, 0.56), WEISS)
        self.bis_wort(7, "Ventilsitz")
        self.play(FadeIn(e_vs), run_time=0.35)
        c_zu = chip("Ventil zu", ROT_HELL, 26, ROT_HELL).move_to([XR, 0.3, 0])
        self.bis_wort(7, "zu")
        self.play(FadeIn(c_zu, shift=UP * 0.1), run_time=0.4)
        # mit Strom: offen
        self.bis(8)
        c_m = chip("mit Strom", GELB, 26, GELB).move_to([XR, 2.35, 0])
        self.play(FadeOut(c_o), FadeIn(c_m), an2.animate.set_value(1.0), run_time=0.45)
        self.bis_wort(8, "zieht")
        self.play(z2.animate.set_value(1.0), run_time=0.3, rate_func=rush_into)
        c_of = chip("Ventil offen", GRUEN, 26, GRUEN).move_to([XR, 0.3, 0])
        self.bis_wort(8, "Wasser")
        self.play(w2.animate.set_value(1.0), FadeOut(c_zu), FadeIn(c_of), run_time=0.45)
        self.play(pegel.animate.set_value(1.0), run_time=self.rt(3.0, 9), rate_func=linear)

        # ---- 3: Haustür, Türöffner ----
        self.bis(9)
        alle_updater_weg(kp2, nm2)
        self.play(vis.animate.set_value(0.0), vism.animate.set_value(0.0), w2.animate.set_value(0.0), FadeOut(VGroup(nm2, kp2, e_wa, e_f2, e_ko, e_vs, c_m, c_of)), run_time=0.35)
        self.remove(ic2, me2, wd)
        z3, an3, auf3, kn, jit = [ValueTracker(0.0) for _ in range(5)]
        ic3 = sichtbar(lambda: haustuer_icon(IM, 1.0, kn.get_value(), auf3.get_value()), vis)
        me3 = sichtbar(lambda: tuer_form(O_, S_, z3.get_value() - 0.07 * jit.get_value() * (0.5 + 0.5 * np.sin(TAU * 6.5 * uhr())), an3.get_value(), auf3.get_value()), vism)
        nm3, kp3 = name("Haustür"), kopf("Türöffner")
        t_ra = T("Rahmen", 22, GRAU, BOLD).move_to(Qw(-1.0, 2.9))
        e_fa = etikett("Falle", Qw(-1.3, 2.3), Qw(-0.95, 1.72), WEISS)
        self.add(ic3)
        self.play(vis.animate.set_value(1.0), FadeIn(nm3), run_time=0.45)
        self.bis_wort(9, "Türöffner")
        self.add(me3)
        self.play(vism.animate.set_value(1.0), FadeIn(kp3, scale=0.7), FadeIn(t_ra), FadeIn(e_fa), run_time=0.5)
        mit(kp3, nm3)
        self.bis_wort(10, "Knopf")
        self.play(kn.animate.set_value(1.0), run_time=0.3)
        e_s3 = etikett("Spule", Qw(-2.45, 0.62), Qw(-1.12, 0.62), KUPFER)
        self.bis_wort(10, "bekommt")
        self.play(an3.animate.set_value(1.0), FadeIn(e_s3), run_time=0.45)
        c_fr = chip("Falle frei", GRUEN, 26, GRUEN).move_to([XR, Qw(0, 1.6)[1], 0])
        self.bis_wort(10, "gibt")
        self.play(z3.animate.set_value(1.0), run_time=0.3, rate_func=rush_into)
        self.play(FadeIn(c_fr, shift=UP * 0.1), run_time=0.35)
        # es summt, Tür lässt sich aufdrücken
        sm = always_redraw(lambda: summen(Qw(0.15, 0.62), S_, jit.get_value()))
        self.bis(11)
        self.add(sm)
        self.play(jit.animate.set_value(1.0), run_time=0.3)
        dr = pfeil(Qw(1.25, 2.95), Qw(1.25, 2.3), GELB, 8, 0.3)
        self.bis_wort(11, "Tür")
        self.play(GrowArrow(dr), run_time=0.35)
        self.play(auf3.animate.set_value(1.0), dr.animate.shift(DOWN * 0.35 * S_), run_time=0.9, rate_func=smooth)

        # ---- alle drei: dasselbe Prinzip ----
        self.bis(12)
        alle_updater_weg(kp3, nm3)
        self.play(vis.animate.set_value(0.0), vism.animate.set_value(0.0), jit.animate.set_value(0.0), FadeOut(VGroup(nm3, kp3, t_ra, e_fa, e_s3, c_fr, dr)), run_time=0.35)
        self.remove(ic3, me3, sm)
        vt, zt, at, lt, hl = [ValueTracker(0.0) for _ in range(5)]
        ST, YT = 0.95, -2.9
        OT = [np.array([x, YT, 0]) for x in (-4.7, 0.0, 4.7)]
        rand = lambda: GELB if hl.get_value() > 0.5 else UMRISS
        t1 = sichtbar(lambda: schuetz_form(OT[0], ST, zt.get_value(), at.get_value(), rand()), vt)
        t2 = sichtbar(lambda: ventil_form(OT[1], ST, zt.get_value(), at.get_value(), lt.get_value(), rand()), vt)
        t3 = sichtbar(lambda: tuer_form(OT[2], ST, zt.get_value(), at.get_value(), lt.get_value(), rand()), vt)
        tl1, tl2 = schuetz_strom(OT[0], ST, lt.get_value, 6), ventil_wasser(OT[1], ST, lt.get_value, 6)
        namen = VGroup(*[chip(n, WEISS, 28, GRAU).move_to([o[0], YT + ST * 3.2 + 0.5, 0]) for n, o in zip(("Schütz", "Magnetventil", "Türöffner"), OT)])
        self.add(t1, t2, t3, tl1, tl2)
        self.play(vt.animate.set_value(1.0), LaggedStart(*[FadeIn(n, shift=UP * 0.15) for n in namen], lag_ratio=0.25), run_time=0.8)
        b1 = passt(chip("Kleine Spule bewegt Eisen", GELB, 32, GELB), 5.6).move_to([-3.45, 2.3, 0])
        b2 = passt(chip("Eisen erledigt die Arbeit", WEISS, 32, WEISS), 5.6).move_to([3.45, 2.3, 0])
        bp = pfeil([-0.42, 2.3, 0], [0.42, 2.3, 0], WEISS, 6, 0.24)
        self.bis(13)
        self.play(at.animate.set_value(1.0), FadeIn(b1, shift=UP * 0.15), run_time=0.5)
        self.bis_wort(13, "bewegt")
        self.play(zt.animate.set_value(1.0), hl.animate.set_value(1.0), run_time=0.35, rate_func=rush_into)
        self.bis_wort(13, "erledigt")
        self.play(GrowArrow(bp), FadeIn(b2, shift=UP * 0.15), lt.animate.set_value(1.0), run_time=0.8)
        self.ende()


# --- Szene 7: Jetzt du – Θ und H berechnen --------------------------------------------------------------------------
def behalte(scene, *mobs):
    """Wie aufraeumen, behält aber auch Sammelgruppen, die Manim nach LaggedStart/AnimationGroup um behaltene Teile legt
    (sonst verschwinden diese Teile mit der Gruppe)."""
    ids = {id(f) for m in mobs for f in m.get_family()}
    for m in list(scene.mobjects):
        if m is scene.hg or isinstance(m, ValueTracker) or getattr(m, "_hud_w", None):
            continue
        if not any(id(f) in ids for f in m.get_family()):
            scene.remove(m)


def haken(mitte, s=0.6, farbe=GRUEN, sw=9):
    m = np.array(mitte, dtype=float)
    return VMobject(stroke_color=farbe, stroke_width=sw).set_points_as_corners([m + P(-0.5 * s, 0.05 * s), m + P(-0.12 * s, -0.35 * s), m + P(0.55 * s, 0.45 * s)])


class Szene07(WattScene):
    def construct(self):
        jetzt = badge("Jetzt du!", GELB, NAVY, 40).move_to([4.9, 3.35, 0])
        self.kapitel("Aufgabe", FadeIn(jetzt, scale=1.5), run_time=self.rt(0.5, 1))
        wackeln(jetzt, 0.05, 1.2)
        xl, xr = -4.0, 3.35
        ys = (2.35, 1.5, 0.65)
        rk = [zeile_karte(xl, y_, 5.0) for y_ in ys]
        # Bild: geschlossener Eisenkern mit Spule
        RM = np.array([-3.2, -1.85, 0])
        rg = ringkern(RM, 3.2, 2.2, 0.5, 9)
        src = gleichquelle([-6.3, RM[1], 0], 0.9)
        pa, pb = [src.oben, [-6.3, rg.p_o[1], 0], rg.p_o], [rg.p_u, [-6.3, rg.p_u[1], 0], src.unten]
        la, lb = zug(pa, WEISS), zug(pb, WEISS)
        strom, weg, fl = ValueTracker(0.0), ValueTracker(0.0), ValueTracker(0.0)
        weg.add_updater(lambda m, dt: m.increment_value(dt * 1.3 * strom.get_value()))
        self.add(weg)
        d1 = Stromfluss(pa, n=3, versatz=weg.get_value, farbe=STROM, radius=0.065, an=lambda: min(1.0, strom.get_value()))
        d2 = Stromfluss(pb, n=3, versatz=weg.get_value, farbe=STROM, radius=0.065, an=lambda: min(1.0, strom.get_value()))
        ml = Feldbahn(rg.bahn, n=3, tempo=0.9, farbe=GELB, sw=4, tri=0.2, an=fl.get_value)
        self.bis(1)
        g1 = MT(f'{NS} = {G("600")} Windungen', 30, WEISS, BOLD).move_to([xl, ys[0], 0])
        ln = MT(f'{NS} = {G("600")}', 26, WEISS, BOLD).move_to(RM + P(-0.9, 1.45))
        self.play(FadeIn(rg, shift=UP * 0.2), run_time=self.rt(0.5, 1, wort="sechshundert"))
        self.bis_wort(1, "sechshundert")
        self.play(FadeIn(rk[0]), FadeIn(g1, shift=RIGHT * 0.15), FadeIn(ln), LaggedStart(*[w.animate(rate_func=there_and_back).set_fill(GELB) for w in rg.w], lag_ratio=0.12),
                  run_time=self.rt(1.2, 2))
        # Strom
        self.bis(2)
        g2 = MT(f'{IS} = {O("0,5 A")}', 30, WEISS, BOLD).move_to([xl, ys[1], 0])
        li = MT(f'{IS} = {O("0,5 A")}', 22, WEISS, BOLD).move_to([-5.9, rg.p_o[1] + 0.36, 0])
        self.play(FadeIn(src, scale=0.7), Create(la), Create(lb), run_time=self.rt(0.6, 2, wort="nullkommafünf"))
        self.add(d1, d2)
        self.bis_wort(2, "nullkommafünf")
        self.play(strom.animate.set_value(1.0), FadeIn(rk[1]), FadeIn(g2, shift=RIGHT * 0.15), FadeIn(li), run_time=self.rt(0.5, 3))
        # mittlere Feldlinienlänge
        self.bis(3)
        self.add(ml)
        self.play(fl.animate.set_value(1.0), run_time=self.rt(0.8, 3, wort="zwanzig"))
        g3 = MT(f'{LS} = 20 cm', 30, WEISS, BOLD).move_to([xl, ys[2], 0])
        ll = MT(f'{LS} = 20 cm', 26, GELB, BOLD).move_to(RM + P(0.12, 0))
        self.bis_wort(3, "zwanzig")
        self.play(FadeIn(rk[2]), FadeIn(g3, shift=RIGHT * 0.15), FadeIn(ll), run_time=self.rt(0.5, 4))
        schweben(VGroup(*rk, g1, g2, g3), 0.03, 0.4)
        # Frage
        self.bis_wort(4, "Durchflutung")
        fr1 = MT(f'{TH} = ?', 56, WEISS, HEAVY).move_to([xr - 1.7, 1.95, 0])
        fr2 = MT('H = ?', 56, WEISS, HEAVY).move_to([xr + 1.7, 1.95, 0])
        self.play(FadeIn(fr1, scale=1.2), run_time=self.rt(0.5, 4, wort="Feldstärke"))
        self.bis_wort(4, "Feldstärke")
        self.play(FadeIn(fr2, scale=1.2), run_time=self.rt(0.5, 5))
        wackeln(fr1, 0.04, 1.0)
        wackeln(fr2, 0.04, 1.0, 0.3)
        self.bis(5)
        halt = T("Halte kurz an und rechne.", 28, GELB, BOLD).move_to([xr, 0.75, 0])
        self.play(FadeIn(halt, shift=UP * 0.1), run_time=0.35)
        countdown(self, [xr, -0.85, 0], self.t_satz(6) - 0.5)
        alle_updater_weg(fr1, fr2)
        self.play(FadeOut(fr1), FadeOut(fr2), FadeOut(halt), run_time=self.rt(0.35, 6))
        behalte(self, jetzt, rg, src, la, lb, d1, d2, ml, ln, li, ll, *rk, g1, g2, g3)
        self.add(weg)

        # Lösung: Durchflutung
        self.bis(6)
        h1 = T("1. Durchflutung", 26, GRAU, BOLD).move_to([xr, 2.55, 0])
        self.play(FadeIn(h1, shift=UP * 0.1), run_time=0.4)
        a1 = MT(f'{TH} = {NS} · {IS}', 42, WEISS, HEAVY).move_to([xr, 1.9, 0])
        for teil, wort in ((a1[0:2], "Theta"), (a1[2:3], "Enn"), (a1[3:5], "mal")):
            self.bis_wort(7, wort)
            self.play(FadeIn(teil, scale=1.3), run_time=0.3)
        a2 = MT(f'{TH} = {G("600")} · {O("0,5 A")} = {C("300 A")}', 42, WEISS, HEAVY)
        passt(a2, 6.3).move_to([xr, 1.1, 0])
        self.bis(8)
        self.play(FadeIn(a2[0:5], shift=UP * 0.12), *[w.animate(rate_func=there_and_back).set_fill(GELB) for w in rg.w], run_time=0.5)
        self.bis_wort(8, "mal")
        self.play(FadeIn(a2[5:10], shift=UP * 0.12), strom.animate(rate_func=there_and_back).set_value(2.2), run_time=0.6)
        self.bis_wort(8, "ergibt")
        self.play(FadeIn(a2[10:11]), run_time=0.25)
        self.bis_wort(8, "dreihundert")
        ra = SurroundingRectangle(a2[11:], color=CYAN, buff=0.12, corner_radius=0.1, stroke_width=4)
        self.play(FadeIn(a2[11:], scale=1.3), run_time=0.35)
        self.play(Create(ra), run_time=0.4)
        # Feldstärke
        self.bis(9)
        h2 = T("2. Feldstärke", 26, GRAU, BOLD).move_to([xr, 0.25, 0])
        self.play(FadeIn(h2, shift=UP * 0.1), run_time=0.4)
        b1b = bruch(TH, LS, 38)
        b1 = VGroup(MT("H =", 42, WEISS, HEAVY), b1b).arrange(RIGHT, buff=0.22).move_to([xr - 1.9, -0.6, 0])
        self.bis(10)
        self.play(FadeIn(b1[0]), run_time=0.3)
        self.bis_wort(10, "Theta")
        self.play(FadeIn(b1b.oben, scale=1.3), run_time=0.3)
        self.bis_wort(10, "geteilt")
        self.play(Create(b1b.strich), run_time=0.25)
        self.bis_wort(10, "Länge")
        self.play(FadeIn(b1b.unten, scale=1.3), fl.animate(rate_func=there_and_back).set_value(0.3), run_time=0.6)
        b2 = MT(f'20 cm = {G("0,2 m")}', 36, WEISS, HEAVY).move_to([xr + 1.55, -0.6, 0])
        self.bis(11)
        self.play(FadeIn(b2[0:4], shift=UP * 0.1), run_time=0.4)
        self.bis_wort(11, "nullkommazwei")
        g3n = MT(f'{LS} = 20 cm = {G("0,2 m")}', 30, WEISS, BOLD).move_to([xl, ys[2], 0])
        self.play(FadeIn(b2[4:], scale=1.2), run_time=0.4)
        alle_updater_weg(g3)
        self.play(FadeOut(g3), FadeIn(g3n), run_time=0.4)
        z1, z2 = bruch(C("300 A"), G("0,2 m"), 36), ergebnis("1500 A/m", 40)
        b3 = VGroup(MT("H =", 42, WEISS, HEAVY), z1, MT("=", 42, WEISS, HEAVY), z2).arrange(RIGHT, buff=0.24)
        passt(b3, 6.3).move_to([xr, -2.1, 0])
        self.bis(12)
        self.play(FadeIn(b3[0]), FadeIn(z1.oben, scale=1.3), run_time=0.4)
        self.bis_wort(12, "geteilt")
        self.play(Create(z1.strich), run_time=0.25)
        self.bis_wort(12, "nullkommazwei")
        self.play(FadeIn(z1.unten, scale=1.3), run_time=0.35)
        self.bis_wort(12, "ergibt")
        self.play(FadeIn(b3[2]), run_time=0.25)
        self.bis_wort(12, "tausendfünfhundert")
        self.play(FadeIn(z2, scale=1.25), run_time=0.45)
        puls(z2, 0.03, 0.9)
        self.bis(13)
        hk = haken([xr + 2.6, -3.15, 0], 0.6, GRUEN, 9)
        self.play(Create(hk), run_time=0.4)
        puls(hk, 0.08, 0.9)

        # zwei typische Fehler
        self.bis(14)
        alle_updater_weg(z2, hk)
        e1 = MT(f'{TH} = {C("300 A")}', 32, WEISS, HEAVY).move_to([xr - 1.75, 2.5, 0])
        e2 = MT('H = <span foreground="%s">1500 A/m</span>' % GELB, 32, WEISS, HEAVY).move_to([xr + 1.45, 2.5, 0])
        self.play(FadeOut(VGroup(h1, a1, a2, ra, h2, b1, b2, b3, hk)), FadeIn(e1), FadeIn(e2), run_time=0.5)

        def fkarte(y, titel):
            r = RoundedRectangle(width=7.1, height=2.25, corner_radius=0.2, stroke_color=ROT_HELL, stroke_width=3, fill_color=NAVY2, fill_opacity=1).move_to([xk, y, 0])
            t = T(titel, 24, ROT_HELL, HEAVY)
            t.move_to([xk - 3.3 + t.width / 2, y + 0.8, 0])
            return r, t

        def notiz(z1, z2, rot, y):
            a = VGroup(T(z1, 24, WEISS, BOLD), T(z2, 24, WEISS, BOLD)).arrange(DOWN, buff=0.1)
            b = T(rot, 24, ROT_HELL, HEAVY)
            g = VGroup(a, b).arrange(DOWN, buff=0.22).scale(0.9).move_to([xk + 1.95, y, 0])
            return g, a, b
        xk = 3.15
        Y1, Y2 = 0.95, -1.6
        r1, t1 = fkarte(Y1, "Fehler 1")
        r2, t2 = fkarte(Y2, "Fehler 2")
        self.bis_wort(14, "Fehler")
        self.play(FadeIn(r1), FadeIn(t1), FadeIn(r2), FadeIn(t2), run_time=0.5)
        # Fehler 1: Zentimeter nicht umgerechnet
        f1b = bruch(C("300 A"), "20 cm", 30)
        f1 = VGroup(MT("H =", 34, WEISS, HEAVY), f1b, MT("= 15", 34, WEISS, HEAVY)).arrange(RIGHT, buff=0.2)
        f1.scale(0.9).move_to([xk - 1.65, Y1 - 0.22, 0])
        n1, n1a, n1b = notiz("Zentimeter", "statt Meter", "100-mal zu wenig", Y1)
        self.bis_wort(15, "zwanzig")
        self.play(FadeIn(f1[0]), FadeIn(f1b), run_time=0.45)
        rr1 = SurroundingRectangle(f1b.unten, color=ROT_HELL, buff=0.07, corner_radius=0.08, stroke_width=4)
        self.bis_wort(15, "ohne")
        self.play(Create(rr1), FadeIn(n1a, shift=UP * 0.1), run_time=0.5)
        self.bis_wort(16, "fünfzehn")
        self.play(FadeIn(f1[2], scale=1.3), run_time=0.35)
        self.bis_wort(16, "hundertmal")
        self.play(FadeIn(n1b, scale=1.2), run_time=0.4)
        puls(n1b, 0.04, 0.9)
        # Fehler 2: Windungszahl vergessen
        f2b = bruch(O("0,5 A"), G("0,2 m"), 30)
        f2 = VGroup(MT("H =", 34, WEISS, HEAVY), f2b).arrange(RIGHT, buff=0.2).scale(0.9).move_to([xk - 1.65, Y2 - 0.22, 0])
        n2, n2a, n2b = notiz("Windungszahl", "vergessen", "Faktor 600 fehlt", Y2)
        self.bis_wort(17, "vergisst")
        self.play(FadeIn(n2a, shift=UP * 0.1), *[w.animate(rate_func=there_and_back).set_fill(ROT_HELL) for w in rg.w], run_time=0.8)
        self.bis_wort(17, "teilst")
        self.play(FadeIn(f2[0]), FadeIn(f2b), run_time=0.45)
        self.bis_wort(18, "Faktor")
        self.play(FadeIn(n2b, scale=1.2), run_time=0.4)
        puls(n2b, 0.04, 0.9, 0.3)
        self.ende()


# --- Szene 8: Zusammenfassung, Auflösung am Schrottplatz, Abspann ------------------------------------------------
def runde_bahn(x0, x1, y0, y1, r=0.14, richtung=1, bauch=0.0):
    """Geschlossene Bahn als Rechteck mit runden Ecken (dichte Punkte). richtung +1: unten von x0 nach x1.
    bauch > 0: die Unterseite hängt als Bogen nach unten durch (Feldlinie durch die Luft)."""
    ecken = ((x0 + r, y1 - r, PI), (x1 - r, y1 - r, PI / 2), (x1 - r, y0 + r, 0), (x0 + r, y0 + r, -PI / 2))
    pts = []
    for i, (cx, cy, w0) in enumerate(ecken):
        pts += [np.array([cx + r * np.cos(w0 - q), cy + r * np.sin(w0 - q), 0]) for q in np.linspace(0, PI / 2, 7)]
        if i == 2 and bauch > 0:
            pts += [np.array([x1 - r - (x1 - x0 - 2 * r) * u, y0 - bauch * np.sin(PI * u) ** 0.8, 0]) for u in np.linspace(0.04, 0.96, 24)]
    dicht = []
    for a_, b_ in zip(pts, pts[1:] + pts[:1]):
        nn = max(1, int(np.linalg.norm(b_ - a_) / 0.06))
        dicht += [a_ + (b_ - a_) * j / nn for j in range(nn)]
    return dicht if richtung < 0 else dicht[::-1]


def warnschild(mitte, s=1.0):
    m = np.array(mitte, dtype=float)
    d = Polygon(m + P(0, 0.42 * s), m + P(-0.46 * s, -0.36 * s), m + P(0.46 * s, -0.36 * s), fill_color=GELB, fill_opacity=1, stroke_color=NAVY, stroke_width=3).round_corners(0.06 * s)
    return VGroup(d, T("!", int(34 * s), NAVY, HEAVY).move_to(m + P(0, -0.07 * s)))


class Szene08(WattScene):
    def construct(self):
        kap = self.kapitel("Zusammenfassung", run_time=0.4)
        xi, xt = -5.3, -3.5

        def links(mob, y):
            return passt(mob, 10.2).move_to([0, y, 0]).align_to(np.array([xt, 0, 0]), LEFT)
        # 1: Strom hat ein Magnetfeld, Richtung mit der Schraubenregel
        self.bis(1)
        y1 = 1.8
        t1 = self.jetzt()
        dr1 = Line([xi, y1 + 0.95, 0], [xi, y1 - 0.95, 0], stroke_color=KUPFER, stroke_width=9)
        st1 = Stromfluss([[xi, y1 + 0.95, 0], [xi, y1 - 0.95, 0]], n=2, versatz=lambda: 0.9 * uhr(), farbe=STROM, radius=0.065, an=lambda: rampe(uhr(), t1, 0.4))
        ring_h = Feldbahn(ellipse_punkte([xi, y1, 0], 1.0, 0.36, -1, 72, -PI / 2), n=2, tempo=1.0, sw=4, tri=0.19, an=lambda: rampe(uhr(), t1 + 0.3, 0.5))
        z1a = links(T("Jeder Strom hat ein Magnetfeld", 32, WEISS, HEAVY), y1 + 0.3)
        z1b = links(MT(f'Richtung: {G("Schraubenregel")}', 32, WEISS, HEAVY), y1 - 0.32)
        self.add(ring_h)
        self.play(Create(dr1), FadeIn(z1a, shift=RIGHT * 0.15), run_time=self.rt(0.5, 1, wort="Richtung"))
        self.add(st1)
        self.bis_wort(1, "Richtung")
        self.play(FadeIn(z1b, shift=RIGHT * 0.15), run_time=self.rt(0.5, 2))
        mit(z1a, z1b)
        # 2: Spule bündelt, Durchflutung
        self.bis(2)
        y2 = -0.2
        t2 = self.jetzt()
        sp2 = Spule([xi, y2, 0], 1.9, 0.5, 5, sw=7)
        f2 = Feldbahn([[x, y2, 0] for x in np.linspace(xi - 1.5, xi + 1.5, 30)], n=2, tempo=0.8, geschlossen=False, sw=4, tri=0.17, rand=0.4, an=lambda: rampe(uhr(), t2 + 0.3, 0.5))
        z2a = links(T("Spule bündelt die Felder der Windungen", 32, WEISS, HEAVY), y2 + 0.3)
        z2b = links(MT(f'Durchflutung {TH} = {NS} · {IS}', 36, WEISS, HEAVY), y2 - 0.36)
        self.play(FadeIn(sp2.hinten), FadeIn(sp2.vorn), FadeIn(z2a, shift=RIGHT * 0.15), run_time=self.rt(0.5, 2, wort="Durchflutung"))
        self.add(sp2.hinten, f2, sp2.vorn)
        self.bis_wort(2, "Durchflutung")
        self.play(FadeIn(z2b, shift=RIGHT * 0.15), run_time=0.5)
        mit(z2a, z2b, phase=0.2)
        # 3: Eisenkern, viel stärker, bis zur Sättigung
        self.bis(3)
        y3 = -2.2
        t3 = self.jetzt()
        sp3 = Spule([xi, y3, 0], 1.9, 0.5, 5, sw=7)
        k3 = eisenkern([xi, y3, 0], 2.5, 0.52)
        f3 = VGroup(*[Feldbahn([[x, y3 + dy, 0] for x in np.linspace(xi - 1.55, xi + 1.55, 30)], n=2, tempo=1.1, geschlossen=False, sw=5, tri=0.18, rand=0.4, phase=ph,
                               an=lambda: rampe(uhr(), t3 + 0.5, 0.5)) for dy, ph in ((0.13, 0.0), (-0.13, 0.25))])
        z3a = links(T("Eisenkern: viel stärkeres Feld", 32, WEISS, HEAVY), y3 + 0.3)
        z3b = links(T("bis das Eisen gesättigt ist", 32, GRAU, HEAVY), y3 - 0.32)
        self.play(FadeIn(sp3.hinten), FadeIn(k3), FadeIn(sp3.vorn), FadeIn(z3a, shift=RIGHT * 0.15), run_time=self.rt(0.5, 3, wort="bis"))
        self.add(sp3.hinten, k3, f3, sp3.vorn)
        self.bis_wort(3, "bis")
        self.play(FadeIn(z3b, shift=RIGHT * 0.15), run_time=0.5)
        mit(z3a, z3b, phase=0.4)

        # zurück zum Schrottplatz: das Auto hängt über dem Stapel, die Dose klebt an der Scheibe
        self.warte_bis(self.t_satz(4) - 0.4)
        kap._hud_w = None
        alles_weg(self, 0.35)
        Y = -2.6
        pl, md, hf, stapel = schrottplatz(Y), mond([-5.6, 3.45, 0], 0.32), haufen([-6.1, Y, 0], 1.9, 0.7), stapel_bau(Y)
        kr = Kran(x=STAPEL_X, tief=2.0)
        kr.an.set_value(1.0)
        au = auto_form([STAPEL_X, Y, 0], 1.0)
        au.shift(kr.unter() - au.dach_jetzt())
        haengt = lambda m: m.shift(kr.unter() - m.dach_jetzt())
        au.add_updater(haengt)
        wb = Waschbaer(0.2, Y, 0.75, 1)
        wb.nick.set_value(0.55)
        wb.ohr.set_value(1.0)
        ds = dose_form(1.0)
        ds._w = 0.0
        off = P(-1.24, 0.22)
        klebt = lambda m: m.move_to(kr.unter() + off)
        ds.add_updater(klebt)
        ds.move_to(kr.unter() + off)
        vorhang = FullScreenRectangle(stroke_width=0, fill_color=NAVY, fill_opacity=1).set_z_index(50)
        self.add(md, pl, hf, stapel, kr.fest, au, kr.haenger, wb.mob, ds, vorhang)
        schweben(md, 0.05, 0.4)
        kr.fenster.add_updater(lambda m: m.set_fill(opacity=0.72 + 0.1 * np.sin(TAU * 0.6 * uhr())))
        self.play(FadeOut(vorhang), run_time=0.6)
        self.play(wb.nick.animate(rate_func=there_and_back).set_value(0.3), run_time=self.rt(0.8, 5))

        # Schnittbild der Scheibe: Spule im Eisentopf
        PM, SP = np.array([-4.25, 0.25, 0]), 0.85
        Q = lambda x, y: PM + P(SP * x, SP * y)
        rahmen = RoundedRectangle(width=6.75, height=3.5, corner_radius=0.2, stroke_color=CYAN, stroke_width=3, fill_color=NAVY2, fill_opacity=0.97).move_to([-3.475, 0.63, 0])
        zeiger = DashedLine([-0.1, 0.75, 0], [2.45, 0.8, 0], stroke_color=CYAN, stroke_width=3, dash_length=0.12).set_stroke(opacity=0.8)
        topf = Polygon(Q(-2.3, 0), Q(-2.3, 1.1), Q(2.3, 1.1), Q(2.3, 0), Q(1.95, 0), Q(1.95, 0.78), Q(0.5, 0.78), Q(0.5, 0), Q(-0.5, 0), Q(-0.5, 0.78), Q(-1.95, 0.78),
                       Q(-1.95, 0), fill_color=EISEN, fill_opacity=1, stroke_color=UMRISS, stroke_width=3)
        bl_l, bl_r = wicklung_schnitt(Q(-1.225, 0.4), 1.3 * SP, 0.62 * SP, 6, 3), wicklung_schnitt(Q(1.225, 0.4), 1.3 * SP, 0.62 * SP, 6, 3)
        strom, weg, zu, fa, fs = ValueTracker(0.0), ValueTracker(0.0), ValueTracker(0.0), ValueTracker(0.0), ValueTracker(0.0)
        weg.add_updater(lambda m, dt: m.increment_value(dt * 1.2 * strom.get_value()))
        self.add(weg)
        glut = VGroup(*[RoundedRectangle(width=1.3 * SP, height=0.62 * SP, corner_radius=0.04, stroke_color=GELB, stroke_width=4, fill_color=GELB, fill_opacity=0.25).move_to(b_) for b_ in (bl_l, bl_r)])
        glut.add_updater(lambda m: m.set_fill(opacity=0.22 * min(1.0, strom.get_value())).set_stroke(opacity=min(1.0, strom.get_value())))
        glut.update()
        yw = 1.6
        xl_, xr_ = Q(-1.225, 0)[0], Q(1.225, 0)[0]
        ya_ = Q(0, 0.71)[1]
        sa, sb = np.array([-4.95, yw, 0]), np.array([-4.4, yw, 0])
        src = gleichquelle_quer([-3.85, yw, 0], 0.7)
        w_a = [src.links, sb]
        w_b = [sa, [xl_, yw, 0], [xl_, ya_, 0]]
        w_c = [[xr_, ya_, 0], [xr_, yw, 0], src.rechts]
        ltg = VGroup(zug(w_a, WEISS, 4), zug(w_b, WEISS, 4), zug(w_c, WEISS, 4))
        sch = always_redraw(lambda: schalter(sa, sb, zu.get_value(), WEISS))
        pkt = VGroup(Stromfluss(w_b, n=2, versatz=weg.get_value, farbe=STROM, radius=0.06, an=lambda: min(1.0, strom.get_value())),
                     Stromfluss(w_c, n=2, versatz=weg.get_value, farbe=STROM, radius=0.06, an=lambda: min(1.0, strom.get_value())))
        xc = PM[0]
        luft = VGroup(Feldbahn(runde_bahn(xc + 0.22, xc + 1.8, Q(0, 0)[1], Q(0, 0.94)[1], 0.14, 1, 0.48), n=2, tempo=0.9, sw=4, tri=0.16, an=fa.get_value),
                      Feldbahn(runde_bahn(xc - 1.8, xc - 0.22, Q(0, 0)[1], Q(0, 0.94)[1], 0.14, -1, 0.48), n=2, tempo=0.9, sw=4, tri=0.16, an=fa.get_value))
        ybl = PM[1] - 0.11
        eng = VGroup(Feldbahn(runde_bahn(xc + 0.22, xc + 1.8, ybl, Q(0, 0.94)[1], 0.1, 1), n=2, tempo=1.2, sw=5, tri=0.17, an=fs.get_value),
                     Feldbahn(runde_bahn(xc - 1.8, xc - 0.22, ybl, Q(0, 0.94)[1], 0.1, -1), n=2, tempo=1.2, sw=5, tri=0.17, an=fs.get_value))
        leg1 = VGroup(Dot(radius=0.11, color=KUPFER), T("Spule", 24, WEISS, BOLD)).arrange(RIGHT, buff=0.16)
        leg2 = VGroup(Dot(radius=0.11, color=EISEN), T("Eisentopf", 24, WEISS, BOLD)).arrange(RIGHT, buff=0.16)
        leg1.move_to([-1.7, 2.0, 0]).align_to(np.array([-2.7, 0, 0]), LEFT)
        leg2.move_to([-1.7, 1.55, 0]).align_to(np.array([-2.7, 0, 0]), LEFT)
        self.bis(5)
        self.play(FadeIn(rahmen), Create(zeiger), FadeIn(topf), FadeIn(bl_l), FadeIn(bl_r), run_time=0.6)
        self.add(glut)
        self.play(FadeIn(ltg), FadeIn(src), FadeIn(sch), run_time=self.rt(0.5, 5, wort="Spule"))
        self.add(pkt, luft, eng)
        self.bis_wort(5, "Spule")
        self.play(FadeIn(leg1, shift=RIGHT * 0.1), Indicate(bl_l, scale_factor=1.12, color=GELB), Indicate(bl_r, scale_factor=1.12, color=GELB), run_time=self.rt(0.7, 5, wort="Topf"))
        self.bis_wort(5, "Topf")
        self.play(FadeIn(leg2, shift=RIGHT * 0.1), aufleuchten(topf, GELB, 7), run_time=self.rt(0.8, 6))
        mit(leg1, leg2)

        def zustand(text):
            c = chip(text, WEISS, 24, GELB)
            return passt(c, 5.9).move_to([-3.475, -0.76, 0])
        # Strom durch die Spule: der Topf wird zum Magneten
        self.bis_wort(6, "Strom")
        self.play(zu.animate.set_value(1.0), run_time=0.3)
        self.play(strom.animate.set_value(1.0), run_time=self.rt(0.5, 6, wort="Topf"))
        self.bis_wort(6, "Topf")
        c1 = zustand("Strom an: Der Topf wird zum Magneten")
        self.play(fa.animate.set_value(1.0), FadeIn(c1, shift=UP * 0.1), aufleuchten(topf, CYAN, 7), run_time=self.rt(0.8, 7))
        mit(c1)
        # das Blech des Autos schließt den Weg der Feldlinien
        blech = RoundedRectangle(width=4.5, height=0.22, corner_radius=0.05, fill_color="#4E86A6", fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to([xc - 0.1, PM[1] - 0.11, 0])
        bt = passt(T("Autoblech", 20, "#8FC1DD", BOLD), 1.5).move_to([-1.1, PM[1] - 0.11, 0])
        blech.shift(DOWN * 0.3)
        self.bis_wort(7, "Blech")
        self.add(blech, luft, eng)
        self.play(FadeIn(blech), FadeIn(bt), run_time=0.3)
        alle_updater_weg(c1)
        c2 = zustand("Das Blech schließt den Weg der Feldlinien")
        self.bis_wort(7, "schließt")
        self.play(blech.animate.shift(UP * 0.3), fa.animate.set_value(0.0), fs.animate.set_value(1.0), FadeOut(c1), FadeIn(c2), run_time=self.rt(0.7, 7, wort="hält"))
        self.bis_wort(7, "hält")
        c3 = zustand("Der Magnet hält das Blech fest")
        self.play(aufleuchten(blech, GELB, 7), FadeOut(c2), FadeIn(c3), run_time=self.rt(0.7, 8))
        mit(c3)
        # Strom ab: das Feld bricht zusammen
        self.bis_wort(8, "Strom")
        t_fall = self.t_satz(9) - 0.1
        self.play(zu.animate.set_value(0.0), strom.animate.set_value(0.0), run_time=0.3)
        alle_updater_weg(c3)
        c4 = zustand("Strom aus: Das Feld bricht zusammen")
        self.play(FadeOut(c3), FadeIn(c4), fs.animate.set_value(0.45), kr.an.animate.set_value(0.45), run_time=0.5)
        mit(c4)
        self.play(fs.animate.set_value(0.0), kr.an.animate.set_value(0.0), run_time=max(0.3, t_fall - self.jetzt()), rate_func=linear)
        # das Auto fällt auf den Stapel, die Dose springt vor den Waschbären
        au.remove_updater(haengt)
        ds.remove_updater(klebt)
        gf = 15.6
        y_a0 = au.get_bottom()[1]
        h_a = y_a0 - (Y + 1.05)
        t_a = float(np.sqrt(2 * h_a / gf))
        p0 = ds.get_center().copy()
        y_h = Y + 1.05 + 0.905 + 0.23
        t_d1 = float(np.sqrt(2 * (p0[1] - y_h) / gf))
        y_b = Y + 0.18
        T2, T3 = 0.62, 0.28
        vy2 = (y_b - y_h + 0.5 * gf * T2 ** 2) / T2
        vy3 = 0.5 * gf * T3

        def dose_flug(m, dt):
            m._t += dt
            t = m._t
            if t < t_d1:
                ort, w = p0 + P(0, -0.5 * gf * t ** 2), 0.0
            elif t < t_d1 + T2:
                u = t - t_d1
                ort, w = np.array([p0[0] - 1.1 * u / T2, y_h + vy2 * u - 0.5 * gf * u ** 2, 0]), 1.5 * PI * u / T2
            elif t < t_d1 + T2 + T3:
                u = t - t_d1 - T2
                ort, w = np.array([p0[0] - 1.1 - 0.22 * u / T3, y_b + vy3 * u - 0.5 * gf * u ** 2, 0]), 1.5 * PI
            else:
                ort, w = np.array([p0[0] - 1.32, y_b, 0]), 1.5 * PI
            m.rotate(w - m._w)
            m._w = w
            m.move_to(ort)
        ds._t = 0.0
        ds.add_updater(dose_flug)
        self.play(au.animate(rate_func=rush_into).shift(DOWN * h_a), blech.animate(rate_func=rush_into).shift(DOWN * 0.75).set_opacity(0), FadeOut(bt), run_time=t_a)
        self.t_klack = self.jetzt()
        print("KLACK Szene08 %.3f" % self.t_klack)
        kl = T("Klack!", 34, GELB, HEAVY).move_to([1.3, 0.12, 0])
        self.play(klack_ringe(self, [STAPEL_X, Y + 1.05, 0]), au.animate(rate_func=there_and_back).shift(UP * 0.07), wb.y.animate(rate_func=there_and_back).set_value(0.2),
                  FadeIn(kl, scale=1.5), kr.tief.animate.set_value(1.9), run_time=0.45)
        wackeln(kl, 0.06, 1.3)
        self.warte_bis(self.t_satz(9) + t_d1 + T2 + T3 + 0.1)
        self.play(wb.nick.animate.set_value(-0.25), kr.x.animate.set_value(STAPEL_X - 0.5), run_time=self.rt(0.6, 9, wort="Dose"))
        self.bis_wort(9, "Dose")
        ds.remove_updater(dose_flug)
        self.play(klack_ringe(self, ds.get_center(), WEISS), wb.gang.animate(rate_func=there_and_back).set_value(1.0), wb.x.animate.set_value(0.42), wb.nick.animate.set_value(-0.55),
                  kr.x.animate.set_value(STAPEL_X - 1.0), kr.tief.animate.set_value(1.6), run_time=self.rt(0.8, 9, wort="Waschbären"))
        self.bis_wort(9, "Waschbären")
        alle_updater_weg(kl)
        self.play(ds.animate.move_to(wb.maul()), FadeOut(kl), run_time=0.25)
        ds.add_updater(lambda m: m.move_to(wb.maul()))
        self.play(wb.nick.animate.set_value(0.18), wb.y.animate(rate_func=there_and_back).set_value(0.12), run_time=self.rt(0.6, 10))

        # Merksatz: hält nur, solange Strom fließt
        self.bis(10)
        alle_updater_weg(rahmen, zeiger, topf, bl_l, bl_r, glut, ltg, src, sch, pkt, luft, eng, leg1, leg2, c4)
        m1 = T("Ein Elektromagnet hält nur,", 34, WEISS, HEAVY)
        m2 = T("solange Strom fließt.", 34, GELB, HEAVY)
        mk = karte(VGroup(m1, m2).arrange(DOWN, buff=0.2), GELB, 0.38)
        passt(mk, 6.3).move_to([-3.3, 0.75, 0])
        self.play(FadeOut(VGroup(rahmen, zeiger, topf, bl_l, bl_r, glut, ltg, src, sch, pkt, luft, eng, leg1, leg2, c4), shift=UP * 0.2), FadeIn(mk[0]), FadeIn(m1, shift=UP * 0.12),
                  kr.x.animate.set_value(STAPEL_X - 1.5), kr.tief.animate.set_value(1.3), run_time=self.rt(0.6, 10, wort="solange"))
        self.bis_wort(10, "solange")
        self.play(FadeIn(m2, shift=UP * 0.12), wb.y.animate(rate_func=there_and_back).set_value(0.1), run_time=0.5)
        puls(m2, 0.03, 0.9)
        t_ab = self.t_satz(11) - 0.75
        self.play(kr.x.animate.set_value(STAPEL_X - 3.0), run_time=max(0.3, t_ab - self.jetzt()), rate_func=smooth)

        # Abspann: unter der Last steht niemand
        alles_weg(self, 0.3)
        ta = self.jetzt()
        ms = magnetscheibe([-4.3, 3.05, 0], 0.5, 1.0)
        ma = auto_form([-4.3, 2.55, 0], 0.36)
        ma.shift(np.array([-4.3, 3.05, 0]) - ma.dach_jetzt())
        tx = MT(f'unter der Last: {G("niemand")}', 30, WEISS, HEAVY).move_to([0.15, 3.1, 0])
        ws = warnschild([4.1, 3.12, 0], 0.8)
        grp = VGroup(ms, ma, tx, ws)
        zeit_einblenden(grp, ta, 0.5)
        self.add(grp)
        self.abspann("Alle Videos", k=12, bild=videos_icon(0.9), datum=None, ueber="Mehr von Watt?!")
        grp.clear_updaters()
        schweben(VGroup(ms, ma), 0.03, 0.5)
        self.bis_wort(11, "niemand")
        self.play(ws.animate(rate_func=there_and_back).scale(1.45), run_time=self.rt(0.6, 12))
        puls(ws, 0.07, 0.9)
        self.bis(12)
        self.abspann_abo_zeigen(run_time=self.rt(1.0, 12, wort="das nächste"))
        self.bis_wort(12, "das nächste")
        self.abspann_video_zeigen(run_time=self.rt(1.0, 13))
        self.bis(13)
        self.abspann_abo_zeigen(run_time=self.rt(1.0, 14))
        self.ende_abspann(0.6)
