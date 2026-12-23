"""Watt?! Video 21: Der Transformator – warum brummt der Trafo? (Hauptfilm, 8 Szenen)
Fachkern: zwei Wicklungen auf einem Eisenkern, U1/U2 = N1/N2, P1 = P2 (ideal), I1/I2 = N2/N1, nur Wechselspannung.
Rahmen: Fuchs nachts vor der Trafostation; Auflösung Magnetostriktion, 50 Hz im Netz, 100 Hz Brummton.
Beispiele von heute: Klingeltrafo (230 V / 12 V), Trafostation (z. B. 20 000 V / 400 V), Ladegerät (Schaltnetzteil),
Gartenbewässerung (230 V / 24 V). Zahlen und Quellen: video21_faktencheck.md.
Rendern: WATT_CUES=stimme/cues.json manim -r 2560,1440 --fps 60 --disable_caching video21_transformator.py SzeneNN"""
from video21_teile import *  # noqa: F401,F403

A_S, F_S = 0.05, 0.45   # gemeinsames Schweben (Grösse, Frequenz): alles, was zusammengehört, schwebt im Gleichtakt


def mit(*mobs, phase=0.0):
    for m in mobs:
        schweben(m, A_S, F_S, phase)
    return mobs[0] if len(mobs) == 1 else mobs


def drift(phase=0.0):
    return lambda: UP * A_S * np.sin(TAU * (F_S * uhr() + phase))


def chip(text, farbe=WEISS, size=26, rand=GRAU, markup=False):
    t = MT(text, size, farbe, BOLD) if markup else T(text, size, farbe, BOLD)
    r = RoundedRectangle(width=t.width + 0.44, height=t.height + 0.32, corner_radius=0.14, stroke_color=rand, stroke_width=3, fill_color=NAVY2,
                         fill_opacity=1).move_to(t)
    return VGroup(r, t)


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


U1S, U2S = O("U<sub>1</sub>"), G("U<sub>2</sub>")
N1S, N2S = O("N<sub>1</sub>"), G("N<sub>2</sub>")
I1S, I2S = O("I<sub>1</sub>"), G("I<sub>2</sub>")
P1S, P2S = O("P<sub>1</sub>"), G("P<sub>2</sub>")


def verhaeltnis(a1, a2, b1, b2, size=44):
    """a1/a2 = b1/b2 als zwei Brüche. g.l, g.gleich, g.r"""
    l, r = bruch(a1, a2, size), bruch(b1, b2, size)
    gl = T("=", size, WEISS, HEAVY)
    g = VGroup(l, gl, r).arrange(RIGHT, buff=0.3)
    g.l, g.gleich, g.r = l, gl, r
    return g


def block(mitte, farbe, b=1.0, h=0.24):
    return RoundedRectangle(width=b, height=h, corner_radius=0.06, fill_color=farbe, fill_opacity=1, stroke_color=UMRISS, stroke_width=2).move_to(mitte)


# --- Szene 1: Kaltstart, der Fuchs und der graue Kasten ------------------------------------------------------
class Szene01(WattScene):
    def construct(self):
        Y = -2.6
        st = strasse(Y)
        md = mond([5.7, 3.0, 0], 0.5)
        wolke = wolke_form([-8.6, 3.05, 0], 1.1)
        wolke.add_updater(lambda m, dt: m.shift(RIGHT * 0.42 * dt))
        wolke2 = wolke_form([1.5, 2.2, 0], 0.7)
        wolke2.add_updater(lambda m, dt: m.shift(RIGHT * 0.3 * dt))
        lat = laterne([-6.3, Y, 0], 3.5, 1)
        for i, e in enumerate(lat.kegel):
            e.add_updater(lambda m, i=i: m.set_fill(opacity=0.05 + 0.012 * np.sin(TAU * 0.5 * uhr() + i)))
        h1, h2 = haus_klein([-3.9, Y, 0], 0.8, (0, 1, 0)), haus_klein([-2.0, Y, 0], 0.8, (0, 0, 1))
        kasten = trafostation([3.0, Y, 0], 1.05)
        hum = ValueTracker(0.3)
        wellen = Brummwellen(kasten.m, 1.78, 3, hum.get_value)
        zittern(kasten, 0.014, 9.0, hum.get_value)
        fu = Fuchs(-8.6, Y, 0.8, 1)
        self.add(md, wolke, wolke2, st, h1, h2, lat, wellen, kasten, fu.mob)
        schweben(md, 0.06, 0.4)
        # Fuchs trabt herein, bleibt vor dem Kasten stehen, spitzt die Ohren
        self.bis(1)
        fu.gang.set_value(1.0)
        self.play(fu.x.animate.set_value(-0.75), run_time=self.t_wort(1, "bleibt") - self.jetzt() - 0.05, rate_func=linear)
        self.play(fu.gang.animate.set_value(0.0), fu.x.animate.set_value(-0.6), run_time=0.3)
        self.bis_wort(1, "spitzt")
        self.play(fu.ohr.animate.set_value(1.0), fu.nick.animate.set_value(0.1), run_time=0.35)
        # Der Kasten brummt
        self.bis(2)
        self.play(hum.animate.set_value(1.0), kasten.schild.animate(rate_func=there_and_back).scale(1.25), run_time=self.rt(0.6, 3))
        # Tag und Nacht, immer derselbe tiefe Ton
        self.bis_wort(3, "am Tag")
        so = sonne_icon([-3.6, 2.9, 0], 0.26)
        ts = T("am Tag", 26, WEISS, BOLD).move_to([-3.6, 2.15, 0])
        self.play(FadeIn(so, scale=0.6), FadeIn(ts), run_time=self.rt(0.4, 3, wort="in der Nacht"))
        drehen(so, so[0].get_center(), 0.12)
        self.bis_wort(3, "in der Nacht")
        mo = mond_icon([-1.3, 2.9, 0], 0.32)
        tn = T("in der Nacht", 26, WEISS, BOLD).move_to([-1.3, 2.15, 0])
        self.play(FadeIn(mo, scale=0.6), FadeIn(tn), run_time=self.rt(0.4, 3, wort="immer"))
        schweben(VGroup(mo, tn), 0.04, 0.5)
        schweben(ts, 0.04, 0.5, 0.3)
        self.bis_wort(3, "immer")
        ton = Kurve([-2.45, 1.05, 0], lambda t: 0.85 * np.sin(TAU * 1.1 * t), b=4.3, h=1.1, farbe=GELB, fenster=3.0)
        tt = T("immer derselbe tiefe Ton", 26, GELB, BOLD).move_to([-2.45, 0.2, 0])
        self.play(FadeIn(ton, shift=UP * 0.15), FadeIn(tt, shift=UP * 0.1), run_time=self.rt(0.5, 4))
        schweben(tt, 0.04, 0.5, 0.15)
        # innen dreht sich nichts: kein Motor, kein Zahnrad
        self.bis(4)
        mt_ = motor_icon([1.4, 1.35, 0], 0.46)
        zr = zahnrad([3.25, 1.35, 0], 0.5)
        ti = T("innen dreht sich nichts", 28, WEISS, BOLD).move_to([2.3, 2.5, 0])
        self.play(FadeIn(ti, shift=DOWN * 0.15), run_time=self.rt(0.5, 4, wort="kein Motor"))
        schweben(ti, 0.04, 0.5)
        self.bis_wort(4, "kein Motor")
        self.play(FadeIn(mt_, scale=0.7), run_time=0.3)
        drehen(mt_.pfeil, mt_.m, 0.6)
        k1 = kreuz(mt_.m, 0.5, ROT_HELL, 9)
        self.play(Create(k1), run_time=self.rt(0.35, 4, wort="kein Zahnrad"))
        mt_.pfeil.clear_updaters()
        self.bis_wort(4, "kein Zahnrad")
        self.play(FadeIn(zr, scale=0.7), run_time=0.3)
        drehen(zr[0], zr[1].get_center(), -0.35)
        k2 = kreuz(zr[1].get_center(), 0.5, ROT_HELL, 9)
        self.play(Create(k2), run_time=self.rt(0.35, 5))
        zr[0].clear_updaters()
        puls(k1, 0.06, 0.9)
        puls(k2, 0.06, 0.9, 0.4)
        # Was brummt da.
        self.rhetorische_frage(5)
        self.ende()


# --- Szene 2: Willkommen, Thema --------------------------------------------------------------------------------
class Szene02(WattScene):
    def construct(self):
        logo = self.logo_intro(k_weiter=1)
        self.bis(1)
        alle_updater_weg(logo)
        self.play(logo.animate.scale(0.26).move_to([0, 3.0, 0]), run_time=self.rt(0.8, 1, 0.3), rate_func=smooth)
        titel = T("Der Transformator", 68, GELB, HEAVY).move_to([0, 1.5, 0])
        self.bis_wort(1, "Transformator")
        self.play(Write(titel), run_time=self.rt(0.9, 1, wort="kurz"))
        schweben(titel, 0.035, 0.45)
        self.bis_wort(1, "kurz")
        unter = T("kurz: Trafo", 40, WEISS, HEAVY).move_to([0, 0.7, 0])
        self.play(FadeIn(unter, shift=UP * 0.15), run_time=self.rt(0.4, 2))
        schweben(unter, 0.035, 0.45, 0.2)

        # drei Ziele
        def ziel(x, icon, zeilen, farbe):
            r = RoundedRectangle(width=4.1, height=2.2, corner_radius=0.2, stroke_color=farbe, stroke_width=4, fill_color=NAVY2, fill_opacity=1).move_to([x, -1.0, 0])
            icon.move_to([x, -0.48, 0])
            t = VGroup(*[T(z, 24, WEISS, BOLD) for z in zeilen]).arrange(DOWN, buff=0.1).move_to([x, -1.52, 0])
            g = VGroup(r, icon, t)
            g.icon = icon
            return g
        i1 = trafo_symbol(0.62)
        i2 = VGroup(balken([-0.9, 0.0, 0], 1.0, 0.36, ORANGE), pfeil([0.25, 0, 0], [0.75, 0, 0], WEISS, 4, 0.16), balken([0.9, 0.0, 0], 0.3, 0.36, GELB))
        i3 = Kurve(ORIGIN, lambda t: 0.9 * np.sin(TAU * 0.8 * t), b=1.9, h=0.8, farbe=CYAN, fenster=2.5)
        z1 = ziel(-4.5, i1, ["Wie ist er", "aufgebaut?"], ORANGE)
        z2 = ziel(0.0, i2, ["aus hoher Spannung", "wird kleine"], GELB)
        z3 = ziel(4.5, i3, ["nur mit", "Wechselspannung"], CYAN)
        for z, wort, nach in ((z1, "aufgebaut", "hohen"), (z2, "hohen", "warum"), (z3, "warum", None)):
            self.bis_wort(2, wort)
            self.play(FadeIn(z, shift=UP * 0.25), run_time=self.rt(0.5, 2, wort=nach) if nach else self.rt(0.5, 3))
            if z is not z3:
                wackeln(z.icon, 0.05, 0.8)
        schweben(VGroup(z1[0], z1[2]), 0.04, 0.45)
        schweben(VGroup(z2[0], z2[2]), 0.04, 0.45, 0.25)
        # und am Ende: warum der graue Kasten brummt
        self.bis_wort(3, "warum")
        ks = trafostation([-0.9, -3.8, 0], 0.5)
        wl = Brummwellen(ks.m, 0.85, 2, None, WEISS, 0.9, 0.7, 0.8)
        zittern(ks, 0.012, 9.0)
        self.play(FadeIn(ks, shift=UP * 0.2), run_time=self.rt(0.5, 3, wort="brummt"))
        self.add(wl)
        self.bis_wort(3, "brummt")
        fz = T("?", 80, GELB, HEAVY).move_to([1.6, -3.15, 0])
        self.play(FadeIn(fz, scale=1.6), run_time=0.4)
        wackeln(fz, 0.09, 1.0)
        self.ende()


# --- Szene 3: Aufbau und Prinzip, Wechsel- gegen Gleichspannung ---------------------------------------------------
class Szene03(WattScene):
    def construct(self):
        self.kapitel("Aufbau und Prinzip", run_time=0.4)
        f = 0.4                                   # Zeitlupe: 0,4 Schwingungen je Sekunde im Bild
        w = TAU * f
        t8 = self.t_wort(8, "stärker")
        tref = t8 - round(t8 * f) / f            # Feld geht bei «stärker» durch null und wächst
        t_strom = self.t_satz(7)
        t_feld = self.t_wort(7, "Magnetfeld") - 0.3
        t_aus = self.t_satz(12)
        t_ein = self.t_wort(13, "baut") - 0.1
        t_ac = self.t_satz(19) + 0.35
        t18 = self.t_wort(18, "Strom")
        lampe_an = ValueTracker(0.0)

        def modus(t):
            return "ac" if (t < t_aus or t >= t_ac) else ("aus" if t < t_ein else "dc")

        def u_ein(t):
            m = modus(t)
            return np.cos(w * (t - tref)) if m == "ac" else (0.0 if m == "aus" else 0.8)

        def feld(t=None):
            t = uhr() if t is None else t
            m = modus(t)
            if m == "ac":
                return (rampe(t, t_feld, 0.8) if t < t_aus else rampe(t, t_ac, 0.6)) * np.sin(w * (t - tref))
            if m == "aus":
                return np.sin(w * (t_aus - tref)) * np.exp(-(t - t_aus) / 0.15)
            return 1 - np.exp(-(t - t_ein) / 0.5)

        def u_aus(t):
            m = modus(t)
            if m == "ac":
                return 0.5 * (1.0 if t < t_aus else rampe(t, t_ac, 0.6)) * np.cos(w * (t - tref))
            return 0.0 if m == "aus" else 0.9 * np.exp(-(t - t_ein) / 0.3)

        def hell():
            t = uhr()
            m = modus(t)
            if m == "ac":
                return (lampe_an.get_value() if t < t_aus else rampe(t, t_ac, 0.6)) * (0.82 + 0.18 * abs(np.cos(w * (t - tref))))
            return 0.0 if m == "aus" else 0.9 * np.exp(-(t - t_ein) / 0.3)

        def weg_strom():
            t = uhr()
            m = modus(t)
            if m == "ac":
                return 0.55 * np.sin(w * (t - tref))
            s0 = 0.55 * np.sin(w * (t_aus - tref))
            if m == "aus":
                return s0
            return s0 + 0.9 * (t - t_ein) + (2.2 * (t - t18) ** 2 if t > t18 else 0.0)

        tr = Trafo([0, 0.1, 0], 4.4, 3.2, 0.62, 10, 5)
        fm = tr.feld_mob(feld)
        # Kern, dann die zwei Spulen
        l_kern = T("Kern aus Eisen", 28, METALL, BOLD).move_to([0, 2.2, 0])
        umr = VGroup(tr.kern[-2].copy().set_stroke(METALL_D, 4), tr.kern[-1].copy().set_stroke(METALL_D, 4))
        self.play(Create(umr[0]), Create(umr[1]), run_time=self.rt(1.3, 0, wort="drei"))
        self.bis_wort(0, "drei")
        c3 = chip("3 Teile", GELB, 30, GELB).move_to([0, 3.05, 0])
        self.play(FadeIn(c3, scale=1.25), run_time=0.4)
        puls(c3, 0.04, 0.9)
        puls(umr, 0.012, 0.8)
        self.bis_wort(1, "Kern")
        alle_updater_weg(umr)
        self.play(FadeIn(tr.kern), FadeOut(umr), FadeIn(l_kern, shift=DOWN * 0.15), run_time=self.rt(0.6, 1, wort="zwei"))
        self.bis_wort(1, "zwei")
        l_sp = T("zwei Spulen aus Kupferdraht", 28, ORANGE, BOLD).move_to([0, -2.1, 0])
        self.play(LaggedStart(*[FadeIn(b_, scale=1.3) for b_ in tr.w1], lag_ratio=0.08), LaggedStart(*[FadeIn(b_, scale=1.3) for b_ in tr.w2], lag_ratio=0.16),
                  FadeIn(l_sp, shift=UP * 0.15), run_time=self.rt(1.0, 2))
        self.add(tr.dr1, tr.dr2, tr.kern, tr.w1, tr.w2)
        self.play(FadeIn(tr.dr1), FadeIn(tr.dr2), run_time=0.3)
        self.add(tr)
        mit(tr, l_kern, l_sp)
        # Eingang = Primärwicklung, Ausgang = Sekundärwicklung
        xq = -4.4
        q_ac = wechselquelle([xq, 0.1, 0], 0.44)
        dq = VGroup(zug([tr.p1o, [xq, tr.p1o[1], 0], q_ac.oben], PRIM), zug([q_ac.unten, [xq, tr.p1u[1], 0], tr.p1u], PRIM))
        l_ein = T("Eingang", 28, WEISS, BOLD).move_to([xq, 1.75, 0])
        self.bis_wort(2, "Eingang")
        alle_updater_weg(l_sp, c3)
        self.play(FadeOut(l_sp), FadeOut(c3), FadeIn(q_ac, scale=0.8), Create(dq[0]), Create(dq[1]), FadeIn(l_ein, shift=DOWN * 0.1), run_time=self.rt(0.5, 2, wort="Primär"))
        mit(q_ac, dq, l_ein)
        self.bis_wort(2, "Primär")
        l_p = T("Primärwicklung", 26, PRIM, HEAVY).move_to([-2.2, -2.15, 0])
        self.play(FadeIn(l_p, shift=UP * 0.15), run_time=0.35)
        self.play(*[aufleuchten(b_, WEISS, 6) for b_ in tr.w1], run_time=self.rt(0.6, 2, wort="die am"))
        mit(l_p)
        self.bis_wort(2, "die am")
        la = led_lampe([4.55, 0.1, 0], 1.0, hell).rotate(-PI / 2, about_point=[4.55, 0.1, 0])
        xk = 3.62
        dl = VGroup(zug([tr.p2o, [xk - 0.25, tr.p2o[1], 0], [xk - 0.25, 0.22, 0], [xk + 0.12, 0.22, 0]], SEK), zug([tr.p2u, [xk - 0.25, tr.p2u[1], 0], [xk - 0.25, -0.02, 0], [xk + 0.12, -0.02, 0]], SEK))
        l_aus = T("Ausgang", 28, WEISS, BOLD).move_to([4.55, 1.75, 0])
        self.play(FadeIn(la, scale=0.8), Create(dl[0]), Create(dl[1]), FadeIn(l_aus, shift=DOWN * 0.1), run_time=self.rt(0.5, 2, wort="Sekundär"))
        mit(la, dl, l_aus)
        self.bis_wort(2, "Sekundär")
        l_s = T("Sekundärwicklung", 26, SEK, HEAVY).move_to([2.05, -2.15, 0])
        self.play(FadeIn(l_s, shift=UP * 0.15), run_time=0.35)
        self.play(*[aufleuchten(b_, WEISS, 6) for b_ in tr.w2], run_time=self.rt(0.6, 3))
        mit(l_s)
        # keine leitende Verbindung
        self.bis(3)
        kv = VGroup(T("keine leitende", 26, WEISS, BOLD), T("Verbindung", 26, WEISS, BOLD)).arrange(DOWN, buff=0.08).move_to([0, 0.4, 0])
        dp = doppelpfeil([-1.25, -0.45, 0], [1.25, -0.45, 0], ROT_HELL, 5, 0.2)
        luecke = kreuz([0, -0.45, 0], 0.2, ROT_HELL, 7)
        self.bis_wort(3, "keine")
        self.play(FadeIn(kv, scale=1.15), GrowFromCenter(dp), run_time=self.rt(0.6, 3, wort="Verbindung"))
        self.play(Create(luecke), run_time=0.3)
        mit(kv, dp, luecke)
        # trotzdem: am Ausgang eine Spannung
        self.bis(4)
        fz = T("?", 72, GELB, HEAVY).move_to([6.1, 0.95, 0])
        self.play(lampe_an.animate.set_value(1.0), run_time=self.rt(0.8, 4, wort="Spannung"))
        self.bis_wort(4, "Spannung")
        self.play(FadeIn(fz, scale=1.6), run_time=0.35)
        wackeln(fz, 0.09, 1.0)
        # so geht das: Wechselspannung an der Primärwicklung
        self.bis(5)
        alle_updater_weg(kv, dp, luecke, fz, l_ein, l_aus, l_kern)
        self.play(FadeOut(kv), FadeOut(dp), FadeOut(luecke), FadeOut(fz), FadeOut(l_ein), FadeOut(l_aus), FadeOut(l_kern), run_time=self.rt(0.5, 6))
        self.bis(6)
        k_ein = Kurve([-5.15, -2.55, 0], u_ein, b=2.5, h=1.3, farbe=PRIM, fenster=3.2)
        b_ac = badge("Wechselspannung", PRIM, NAVY, 26).move_to([-4.85, 1.75, 0])
        self.play(FadeIn(b_ac, shift=DOWN * 0.15), FadeIn(k_ein, shift=UP * 0.15), q_ac.kreis.animate(rate_func=there_and_back).set_stroke(WEISS, 9), run_time=self.rt(0.7, 7))
        mit(b_ac, k_ein.rahmen, k_ein.null)
        # Strom pendelt, das Feld im Kern mit ihm
        self.bis(7)
        pfad1 = [q_ac.oben, [xq, tr.p1o[1], 0], tr.p1o, tr.w1[0].get_left()]
        pfad2 = [tr.w1[-1].get_left(), tr.p1u, [xq, tr.p1u[1], 0], q_ac.unten]
        an1 = lambda: rampe(uhr(), t_strom, 0.5) * (0.0 if t_ac - 0.3 < uhr() < t_ac else 1.0)
        s1 = Stromfluss(pfad1, 5, weg_strom, WEISS, 0.06, an=an1, drift=drift())
        s2 = Stromfluss(pfad2, 5, weg_strom, WEISS, 0.06, an=an1, drift=drift())
        self.add(s1, s2)
        self.bis_wort(7, "fünfzig")
        b50 = badge("50-mal pro Sekunde", WEISS, NAVY, 24).move_to([-4.85, 2.5, 0])
        zl = T("hier in Zeitlupe", 22, GRAU, BOLD).move_to([-5.15, -3.52, 0])
        self.play(FadeIn(b50, scale=1.2), run_time=0.35)
        self.play(FadeIn(zl), run_time=0.3)
        mit(b50, zl)
        self.add(fm)
        self.bis_wort(7, "Magnetfeld")
        l_feld = T("Magnetfeld im Eisenkern", 28, FELD, HEAVY).move_to([0, 2.2, 0])
        self.play(FadeIn(l_feld, shift=DOWN * 0.15), run_time=self.rt(0.5, 8))
        mit(l_feld)
        # stärker, schwächer, dreht sich um
        orte = ([-0.95, 0.75, 0], [0.95, 0.75, 0], [0, -0.35, 0])
        cs = [chip(tx, FELD, 24, FELD).move_to(o) for tx, o in zip(("stärker", "schwächer", "dreht sich um"), orte)]
        for c_, wort, nach in zip(cs, ("stärker", "schwächer", "dreht"), ("wieder", "und dann", None)):
            self.bis_wort(8, wort)
            self.play(FadeIn(c_, scale=1.2), run_time=self.rt(0.35, 8, wort=nach) if nach else 0.35)
        mit(*cs)
        # der Kern führt das Feld durch die zweite Spule
        self.bis(9)
        alle_updater_weg(*cs, b50)
        rahm = RoundedRectangle(width=1.5, height=2.6, corner_radius=0.2, stroke_color=WEISS, stroke_width=6).move_to(tr.w2)
        self.play(*[FadeOut(c_) for c_ in cs], FadeOut(b50), run_time=0.35)
        self.bis_wort(9, "durch")
        self.play(Create(rahm), run_time=self.rt(0.6, 10))
        mit(rahm)
        puls(rahm, 0.04, 0.9)
        # Feld ändert sich -> Spannung
        self.bis(10)
        k_aus = Kurve([5.15, -2.55, 0], u_aus, b=2.5, h=1.3, farbe=SEK, fenster=3.2)
        regel = karte(MT(f'{C("Feld ändert sich")}  →  {G("Spannung")}', 28, WEISS, HEAVY), GELB, 0.24).move_to([0, 2.5, 0])
        alle_updater_weg(l_feld)
        self.bis_wort(10, "ändert")
        self.play(FadeOut(l_feld), FadeIn(regel[0]), FadeIn(regel[1][:14]), run_time=self.rt(0.5, 10, wort="erzeugt"))
        self.bis_wort(10, "erzeugt")
        self.play(FadeIn(regel[1][14:]), FadeIn(k_aus, shift=UP * 0.15), run_time=self.rt(0.6, 11))
        mit(regel, k_aus.rahmen, k_aus.null)
        # Induktion, wie beim Induktionsherd
        self.bis(11)
        alle_updater_weg(rahm)
        b_ind = badge("Induktion", GELB, NAVY, 30).move_to([4.55, 3.1, 0])
        hm = herd_mini([6.3, 2.95, 0], 0.6)
        th = T("wie beim Induktionsherd", 22, WEISS, BOLD).move_to([5.3, 2.3, 0])
        self.play(FadeOut(rahm), FadeIn(b_ind, scale=1.3), run_time=self.rt(0.45, 11, wort="Induktionsherd"))
        puls(b_ind, 0.03, 0.8)
        self.bis_wort(11, "Induktionsherd")
        self.play(FadeIn(hm, shift=DOWN * 0.15), FadeIn(th, shift=UP * 0.1), run_time=self.rt(0.5, 12))
        mit(hm, th)

        # und mit Gleichspannung?
        self.bis(12, -0.04)
        alle_updater_weg(b_ind, hm, th, regel, b_ac, q_ac)
        q_dc = gleichquelle([xq, 0.1, 0], 1.0, WEISS)
        b_dc = badge("Gleichspannung", WEISS, NAVY, 26).move_to([-4.85, 1.75, 0])
        self.play(FadeOut(b_ind), FadeOut(hm), FadeOut(th), FadeOut(regel), FadeOut(b_ac), FadeOut(q_ac), FadeIn(q_dc), FadeIn(b_dc, shift=DOWN * 0.15),
                  run_time=self.rt(0.6, 12, 0.5))
        mit(q_dc, b_dc)
        self.bis_wort(12, "Gleichspannung")
        self.play(Indicate(q_dc.pm, scale_factor=1.4, color=GELB), run_time=self.rt(0.7, 13))
        # Einschalten: Feld baut sich einmal auf und bleibt stehen
        self.bis_wort(13, "baut")
        c_auf = chip("Feld baut sich einmal auf", FELD, 26, FELD).move_to([0, 2.3, 0])
        self.play(FadeIn(c_auf, shift=DOWN * 0.15), run_time=self.rt(0.5, 13, wort="bleibt"))
        self.bis_wort(13, "bleibt")
        c_st = chip("und bleibt stehen", FELD, 26, FELD).move_to([0, 2.3, 0])
        self.play(ReplacementTransform(c_auf, c_st), run_time=self.rt(0.5, 14))
        mit(c_st)
        # keine Änderung, keine Spannung, 0 V
        self.bis_wort(14, "also")
        rahm2 = RoundedRectangle(width=1.5, height=2.6, corner_radius=0.2, stroke_color=GRAU, stroke_width=6).move_to(tr.w2)
        ks = T("keine Spannung", 26, WEISS, BOLD).move_to([5.15, -1.55, 0])
        self.play(Create(rahm2), FadeIn(ks, shift=UP * 0.1), run_time=self.rt(0.6, 15))
        mit(rahm2, ks)
        self.bis_wort(15, "null")
        nv = ergebnis("0 V", 46).move_to([4.55, 1.75, 0])
        self.play(FadeIn(nv, scale=1.3), run_time=0.4)
        puls(nv, 0.04, 0.9)
        # noch schlimmer: nur der Drahtwiderstand bremst, Strom zu gross, Wicklung heiss
        self.bis(16)
        ws = warnschild([2.75, 2.55, 0], 0.8)
        alle_updater_weg(rahm2, c_st)
        self.play(FadeIn(ws, scale=0.6), FadeOut(rahm2), FadeOut(c_st), run_time=self.rt(0.45, 17))
        wackeln(ws, 0.08, 1.2)
        self.bis_wort(17, "nur")
        alle_updater_weg(l_p)
        l_r = T("nur der Drahtwiderstand bremst", 26, ROT_HELL, HEAVY).move_to([-3.6, -1.6, 0])
        self.play(FadeOut(l_p), FadeIn(l_r, shift=UP * 0.15), run_time=self.rt(0.5, 18))
        mit(l_r)
        self.bis_wort(18, "Strom")
        heiss = ValueTracker(0.0)
        for b_ in tr.w1:
            b_.add_updater(lambda m: m.set_fill(interpolate_color(ManimColor(PRIM), ManimColor("#FF2A2A"), heiss.get_value())))
        self.add(heiss)
        bz = badge("Strom viel zu groß", ROT_HELL, WEISS, 24).move_to([-4.6, 2.55, 0])
        self.play(FadeIn(bz, shift=RIGHT * 0.2), heiss.animate.set_value(0.5), run_time=self.rt(0.6, 18, wort="Wicklung"))
        self.bis_wort(18, "Wicklung")
        hw = heisswellen(tr.w1.get_top() + UP * 0.75, 1.0, 3, ROT_HELL)
        th2 = T("Wicklung wird heiß", 26, ROT_HELL, HEAVY).move_to([0.3, 2.5, 0])
        self.play(FadeIn(hw), FadeIn(th2, shift=DOWN * 0.1), heiss.animate.set_value(1.0), run_time=self.rt(0.6, 19))
        mit(th2, bz)
        # darum: immer Wechselspannung
        self.bis(19, -0.03)
        alle_updater_weg(ws, bz, hw, th2, l_r, nv, ks, b_dc, q_dc)
        q_ac2 = wechselquelle([xq, 0.1, 0], 0.44)
        fazit = karte(MT(f'Ein Trafo braucht {G("Wechselspannung")}', 32, WEISS, HEAVY), GELB, 0.26).move_to([0, 2.5, 0])
        self.play(FadeOut(ws), FadeOut(bz), FadeOut(hw), FadeOut(th2), FadeOut(l_r), FadeOut(nv), FadeOut(ks), FadeOut(b_dc), FadeOut(q_dc),
                  FadeIn(q_ac2), heiss.animate.set_value(0.0), run_time=0.4)
        mit(q_ac2)
        self.bis_wort(19, "braucht")
        l_p2 = T("Primärwicklung", 26, PRIM, HEAVY).move_to([-2.2, -2.15, 0])
        self.play(FadeIn(fazit, scale=0.9), FadeIn(l_p2), run_time=self.rt(0.6, 20))
        mit(fazit, l_p2)
        self.ende()


# --- Szene 4: Windungszahlen und Spannung, Klingeltrafo, Trafostation --------------------------------------------
class Szene04(WattScene):
    def construct(self):
        self.kapitel("Windungszahlen", run_time=0.4)
        w = TAU * 0.4
        t0 = self.jetzt()
        tr = Trafo([-4.3, 0.1, 0], 3.4, 3.2, 0.56, 10, 5, draht=0.45)
        fm = tr.feld_mob(lambda: rampe(uhr(), t0 + 0.3, 0.8) * np.sin(w * uhr()))
        kl = VGroup(*[Dot(p_, radius=0.09, color=f_) for p_, f_ in ((tr.p1o, PRIM), (tr.p1u, PRIM), (tr.p2o, SEK), (tr.p2u, SEK))])
        self.play(FadeIn(tr), FadeIn(kl), run_time=0.45)
        self.add(fm)
        mit(tr, kl)
        # Spannung am Ausgang? -> Windungszahlen
        self.bis_wort(0, "Spannung")
        lu2 = MT(f'{U2S} = ?', 40, WEISS, HEAVY).move_to([-1.05, 0.1, 0])
        self.play(FadeIn(lu2, scale=1.3), run_time=self.rt(0.5, 0, wort="bestimmen"))
        wackeln(lu2, 0.05, 0.9)
        self.bis_wort(0, "Windungszahlen")
        n1 = MT(N1S, 40, WEISS, HEAVY).move_to([tr.w1.get_x(), -2.0, 0])
        n2 = MT(N2S, 40, WEISS, HEAVY).move_to([tr.w2.get_x(), -2.0, 0])
        l_wz = T("Windungszahlen", 26, WEISS, BOLD).move_to([-4.3, -2.7, 0])
        self.play(FadeIn(n1, shift=UP * 0.15), FadeIn(n2, shift=UP * 0.15), FadeIn(l_wz), *[aufleuchten(b_, WEISS, 6) for b_ in [*tr.w1, *tr.w2]],
                  run_time=self.rt(0.8, 1))
        mit(n1, n2, l_wz)
        # jede Windung bekommt gleich viel Spannung ab
        x1, x2, y0, dy = -0.6, 1.3, -1.6, 0.31
        bl1 = [block([x1, y0 + dy * i, 0], PRIM) for i in range(10)]
        bl2 = [block([x2, y0 + dy * i, 0], SEK) for i in range(5)]

        def flug(bl, band):
            bl.generate_target()
            bl.move_to(band.get_center()).stretch_to_fit_width(band.width)
            return MoveToTarget(bl)
        self.bis(1)
        alle_updater_weg(lu2)
        self.play(FadeOut(lu2), aufleuchten(tr.w1[9], WEISS, 7), flug(bl1[0], tr.w1[9]), run_time=self.rt(0.9, 1, wort="gleich"))
        self.bis_wort(1, "gleich")
        c1 = chip("jede Windung: gleich viel Spannung", WEISS, 26).move_to([1.2, 2.75, 0])
        self.play(FadeIn(c1, shift=DOWN * 0.15), run_time=self.rt(0.5, 1, wort="auf der Primär"))
        mit(c1)
        self.bis_wort(1, "auf der Primär")
        lp = T("Primärseite", 24, PRIM, BOLD).move_to([x1 - 0.15, -2.1, 0])
        self.play(LaggedStart(*[flug(bl1[i], tr.w1[9 - i]) for i in range(1, 10)], lag_ratio=0.18), FadeIn(lp),
                  run_time=self.rt(1.5, 1, wort="wie auf"))
        self.bis_wort(1, "wie auf")
        ls = T("Sekundärseite", 24, SEK, BOLD).move_to([x2 + 0.25, -2.1, 0])
        self.play(LaggedStart(*[flug(bl2[i], tr.w2[4 - i]) for i in range(5)], lag_ratio=0.22), FadeIn(ls), run_time=self.rt(1.3, 2))
        s1, s2 = VGroup(*bl1), VGroup(*bl2)
        mit(s1, s2, lp, ls, phase=0.2)
        # weniger Windungen -> kleinere Spannung
        self.bis_wort(2, "weniger")
        c2 = chip("weniger Windungen  →  kleinere Spannung", WEISS, 24, SEK).move_to([1.65, -3.15, 0])
        self.play(FadeIn(c2[0]), FadeIn(c2[1][:16]), *[aufleuchten(b_, WEISS, 6) for b_ in tr.w2], Indicate(n2, scale_factor=1.3, color=WEISS),
                  run_time=self.rt(0.7, 2, wort="dann"))
        self.bis_wort(2, "dann")
        m1 = doppelpfeil([x1 - 0.75, y0 - 0.14, 0], [x1 - 0.75, y0 + dy * 9 + 0.14, 0], PRIM, 4, 0.16)
        m2 = doppelpfeil([x2 + 0.75, y0 - 0.14, 0], [x2 + 0.75, y0 + dy * 4 + 0.14, 0], SEK, 4, 0.16)
        lu1 = MT(U1S, 36, WEISS, HEAVY).move_to([x1 - 1.18, -0.2, 0])
        lu2b = MT(U2S, 36, WEISS, HEAVY).move_to([x2 + 1.2, -1.0, 0])
        self.play(GrowFromCenter(m1), FadeIn(lu1), GrowFromCenter(m2), FadeIn(lu2b), FadeIn(c2[1][16:]), run_time=self.rt(0.7, 3))
        mit(m1, m2, lu1, lu2b, phase=0.2)
        mit(c2)
        # Formel
        ver = verhaeltnis(U1S, U2S, N1S, N2S, 46)
        card = karte(ver, GELB, 0.32).move_to([5.0, 1.0, 0])
        self.bis(3)
        self.play(FadeIn(card[0], scale=0.9), run_time=self.rt(0.5, 4))
        for teil, wort, nach in (([ver.l.oben], "Uh eins", "Uh zwei"), ([ver.l.strich, ver.l.unten], "Uh zwei", "gleich"), ([ver.gleich], "gleich", "Enn eins"),
                                 ([ver.r.oben], "Enn eins", "Enn zwei"), ([ver.r.strich, ver.r.unten], "Enn zwei", None)):
            self.bis_wort(4, wort)
            self.play(*[FadeIn(t_, scale=1.3) for t_ in teil], run_time=self.rt(0.4, 4, wort=nach) if nach else 0.4)
        self.add(card)
        mit(card, phase=0.4)

        # Teil B: Klingeltrafo im Sicherungskasten
        self.bis(5, -0.09)
        alle_updater_weg(card)
        alles_weg(self, 0.35, behalten=(card,))
        vk = verteiler([-3.9, 0.7, 0], 1.0)
        l_vk = T("Sicherungskasten", 22, WEISS, BOLD).move_to([-5.2, 2.4, 0])
        self.play(card.animate.scale(0.6).move_to([5.8, 3.05, 0]), FadeIn(vk, shift=UP * 0.2), FadeIn(l_vk), run_time=self.rt(0.7, 5, wort="Klingeltrafo"))
        mit(card, phase=0.4)
        self.bis_wort(5, "Klingeltrafo")
        rk = RoundedRectangle(width=1.78, height=1.88, corner_radius=0.14, stroke_color=GELB, stroke_width=7).move_to(vk.trafo[0])
        l_kt = T("Klingeltrafo", 28, GELB, HEAVY).move_to([-2.95, -0.98, 0])
        self.play(Create(rk), FadeIn(l_kt, shift=UP * 0.15), run_time=self.rt(0.6, 6))
        mit(vk, l_vk, rk, l_kt)
        # Türklingel / Türsprechanlage, 230 V -> 12 V
        self.bis_wort(6, "Türklingel")
        ts = tuerstation([0.85, 0.7, 0], 0.9)
        ya = vk.klu[1].get_y()
        kab = Line([vk.klu[1].get_x(), ya, 0], [0.85 - 0.56, ya, 0], stroke_color=SEK, stroke_width=6)
        l_ts = T("Türsprechanlage", 22, WEISS, BOLD).move_to([0.85, -0.78, 0])
        self.play(FadeIn(ts, shift=LEFT * 0.2), Create(kab), run_time=self.rt(0.6, 6, wort="Türsprech"))
        sk = Stromfluss([kab.get_start(), kab.get_end()], 5, lambda: 0.3 * np.sin(w * uhr()), WEISS, 0.05, drift=drift())
        self.add(sk)
        mit(ts, kab)
        wackeln(ts.glocke, 0.3, 2.6)
        puls(ts.ring, 0.1, 2.6)
        self.bis_wort(6, "Türsprech")
        self.play(FadeIn(l_ts, shift=UP * 0.1), run_time=self.rt(0.4, 6, wort="zweihundert"))
        mit(l_ts)
        xp, bp = 4.5, 4.0
        self.bis_wort(6, "zweihundert")
        b230 = badge("230 V", PRIM, NAVY, 26).move_to([-2.75, 2.4, 0])
        zu = VGroup(*[Line([k_.get_x(), k_.get_y(), 0], [k_.get_x(), 2.14, 0], stroke_color=PRIM, stroke_width=5) for k_ in vk.klo])
        r1 = MT(f'{U1S} = {O("230 V")}', 34, WEISS, HEAVY).move_to([xp, 1.9, 0])
        self.play(FadeIn(zu), FadeIn(b230, scale=1.2), FadeIn(r1, shift=UP * 0.15), run_time=self.rt(0.5, 6, wort="zwölf"))
        self.bis_wort(6, "zwölf")
        b12 = badge("12 V", SEK, NAVY, 26).move_to([-0.66, ya + 0.48, 0])
        r2 = MT(f'{U2S} = {G("12 V")}', 34, WEISS, HEAVY).move_to([xp, 1.25, 0])
        self.play(FadeIn(b12, scale=1.2), FadeIn(r2, shift=UP * 0.15), run_time=self.rt(0.5, 7))
        mit(zu, b230, b12)
        mit(r1, r2, phase=0.3)
        # Beispiel: 1150 Windungen, 0,2 V pro Windung, 60 Windungen
        self.bis_wort(7, "in unserem")
        bb = badge("Beispiel", ROT_HELL, WEISS, 20).move_to([xp + 1.5, 0.64, 0])
        self.play(FadeIn(bb, scale=1.2), run_time=self.rt(0.4, 7, wort="tausend"))
        self.bis_wort(7, "tausend")
        r3 = passt(MT(f'{N1S} = {O("1150")} Windungen', 30, WEISS, HEAVY), bp).move_to([xp, -0.1, 0])
        self.play(FadeIn(r3, shift=UP * 0.15), run_time=self.rt(0.5, 8))
        self.bis(8)
        r4 = passt(MT(f'230 V : 1150 = {C("0,2 V")} pro Windung', 26, WEISS, BOLD), bp).move_to([xp, -0.82, 0])
        self.play(FadeIn(r4, shift=UP * 0.15), run_time=self.rt(0.6, 9))
        mit(r3, r4, bb, phase=0.3)
        self.bis_wort(9, "zwölf")
        r5 = passt(MT(f'{G("12 V")} : {C("0,2 V")}', 30, WEISS, BOLD), bp).move_to([xp, -1.53, 0])
        self.play(FadeIn(r5, shift=UP * 0.15), run_time=self.rt(0.5, 9, wort="sechzig"))
        self.bis_wort(9, "sechzig")
        erg = passt(ergebnis(f'{sub("N", "2")} = 60 Windungen', 34, markup=True), bp).move_to([xp, -2.45, 0])
        self.play(FadeIn(erg, scale=1.2), run_time=0.45)
        puls(erg, 0.03, 0.9)
        mit(r5, phase=0.3)

        # Teil C: der graue Kasten ist eine Trafostation
        self.bis(10, 0.03)
        alle_updater_weg(card)
        alles_weg(self, 0.4, behalten=(card,))
        Y = -1.2
        erd = Rectangle(width=15.2, height=2.9, fill_color="#1B1611", fill_opacity=1, stroke_width=0).move_to([0, Y - 1.45, 0])
        kante = Line([-7.6, Y, 0], [7.6, Y, 0], stroke_color="#55636F", stroke_width=4)
        st = trafostation([-2.6, Y, 0], 0.95)
        hz = haeuserzeile([1.6, Y, 0], 3, 0.85, muster=((0, 0, 0), (0, 0, 0), (0, 0, 0)))
        wl = Brummwellen(st.m, 0.95 * 1.5 + 0.2, 2, None, WEISS, 1.0, 0.6, 0.8)
        self.play(FadeIn(erd), FadeIn(kante), FadeIn(st, shift=UP * 0.2), FadeIn(hz, shift=UP * 0.2), run_time=0.6)
        self.add(wl)
        zittern(st, 0.01, 9.0)
        mit(card, phase=0.4)
        self.bis_wort(11, "Trafostation")
        b_ts = badge("Trafostation", GELB, NAVY, 28).move_to([-2.6, 1.85, 0])
        self.play(FadeIn(b_ts, scale=1.25), run_time=0.45)
        puls(b_ts, 0.03, 0.8)
        # Mittelspannung über ein Kabel im Boden, zum Beispiel 20 000 V
        self.bis_wort(12, "Kabel")
        pm_ = [[-7.4, -2.75, 0], [-3.3, -2.75, 0], [-3.3, Y, 0]]
        mk = zug(pm_, PRIM, 7)
        self.play(Create(mk), run_time=self.rt(0.9, 12, wort="Mittelspannung"), rate_func=linear)
        sm = Stromfluss(pm_, 8, lambda: 0.35 * np.sin(w * uhr()), WEISS, 0.05)
        self.add(sm)
        self.bis_wort(12, "Mittelspannung")
        l_ms = T("Mittelspannung", 26, PRIM, HEAVY).move_to([-5.3, -2.0, 0])
        self.play(FadeIn(l_ms, shift=UP * 0.1), run_time=self.rt(0.5, 12, wort="zum Beispiel"))
        mit(l_ms)
        self.bis_wort(12, "zum Beispiel")
        b20 = badge(f"zum Beispiel {de(20000)} V", PRIM, NAVY, 24).move_to([-4.7, -3.38, 0])
        self.play(FadeIn(b20, scale=1.15), run_time=self.rt(0.5, 13))
        mit(b20)
        # im Kasten: Transformator, 400 V, ein Fünfzigstel
        self.bis_wort(13, "Transformator")
        hg_ = RoundedRectangle(width=1.5, height=1.4, corner_radius=0.1, fill_color=NAVY2, fill_opacity=0.92, stroke_color=CYAN, stroke_width=4).move_to(st.tuer)
        sym = trafo_symbol(0.95).move_to(hg_)
        self.play(FadeIn(hg_, scale=0.8), FadeIn(sym, scale=0.8), run_time=self.rt(0.5, 13, wort="vierhundert"))
        zittern(VGroup(hg_, sym), 0.01, 9.0)
        self.bis_wort(13, "vierhundert")
        xh = [h_.wand.get_x() for h_ in hz]
        pn = [[-1.9, Y, 0], [-1.9, -2.2, 0], [xh[-1], -2.2, 0]]
        nk = zug(pn, SEK, 7)
        b400 = badge("400 V", SEK, NAVY, 26).move_to([-0.55, -2.78, 0])
        self.play(Create(nk), FadeIn(b400, scale=1.2), run_time=self.rt(0.8, 13, wort="also"), rate_func=linear)
        sn = Stromfluss(pn, 10, lambda: 0.35 * np.sin(w * uhr() + 0.5), WEISS, 0.05)
        self.add(sn)
        mit(b400)
        self.bis_wort(13, "also")
        calc = MT(f'{O(de(20000) + " V")} : 50 = {G("400 V")}', 28, WEISS, HEAVY).move_to([3.3, -3.3, 0])
        self.play(FadeIn(calc, shift=UP * 0.15), run_time=self.rt(0.6, 14))
        mit(calc)
        # die ganze Strasse, 230 V an der Steckdose
        self.bis_wort(14, "versorgt")
        hoch = [zug([[x_, -2.2, 0], [x_, Y, 0]], SEK, 6) for x_ in xh]
        licht = [f_.animate.set_fill(WARM) for h_, mu in zip(hz, ((1, 0, 1), (0, 1, 1), (1, 1, 0))) for f_, an in zip(h_.fenster, mu) if an]
        self.play(LaggedStart(*[Create(h_) for h_ in hoch], lag_ratio=0.3), LaggedStart(*licht, lag_ratio=0.15), run_time=self.rt(1.4, 14, wort="und daraus"))
        self.bis_wort(14, "zweihundert")
        b230c = badge("230 V", WEISS, NAVY, 26).move_to([xh[1], 1.3, 0])
        t_sd = T("an der Steckdose", 24, WEISS, BOLD).move_to([xh[1], 0.75, 0])
        self.play(FadeIn(b230c, scale=1.2), run_time=self.rt(0.4, 14, wort="Steckdose"))
        self.bis_wort(14, "Steckdose")
        self.play(FadeIn(t_sd, shift=UP * 0.1), run_time=self.rt(0.4, 15))
        mit(b230c, t_sd, phase=0.3)
        # mehr Windungen am Ausgang -> grössere Spannung
        self.bis(15)
        mt_ = Trafo([0.0, 2.55, 0], 1.6, 1.5, 0.24, 3, 7, draht=0.22)
        self.play(FadeIn(mt_, scale=0.8), run_time=self.rt(0.5, 15, wort="mehr"))
        self.bis_wort(15, "mehr", nach=True)
        za = T("mehr Windungen", 22, GELB, HEAVY).move_to([2.8, 2.8, 0])
        self.play(FadeIn(za, shift=LEFT * 0.15), *[aufleuchten(b_, WEISS, 5) for b_ in mt_.w2], run_time=self.rt(0.6, 15, wort="wird"))
        self.bis_wort(15, "wird")
        zb = T("→ größere Spannung", 22, WEISS, HEAVY).move_to([2.8, 2.34, 0])
        self.play(FadeIn(zb, shift=LEFT * 0.15), run_time=self.rt(0.5, 16))
        mit(mt_, za, zb, phase=0.1)
        self.ende()


# --- Szene 5: Strom und Leistung, hohe Spannung für weite Strecken, Wirkungsgrad -------------------------------------
class Szene05(WattScene):
    def construct(self):
        self.kapitel("Strom und Leistung", run_time=0.4)
        w = TAU * 0.4
        t0 = self.jetzt()
        tr = Trafo([-3.6, 0.3, 0], 3.4, 3.0, 0.56, 10, 5, draht=0.45)
        fm = tr.feld_mob(lambda: rampe(uhr(), t0 + 0.3, 0.8) * np.sin(w * uhr()))
        xq, xr = -6.45, -0.75
        q = wechselquelle([xq, 0.3, 0], 0.3)
        dq = VGroup(zug([tr.p1o, [xq, tr.p1o[1], 0], q.oben], PRIM), zug([q.unten, [xq, tr.p1u[1], 0], tr.p1u], PRIM))
        rv = widerstand([xr, 0.3, 0], 0.8, 0.36)
        dr = VGroup(zug([tr.p2o, [xr, tr.p2o[1], 0], rv.get_top()], SEK), zug([rv.get_bottom(), [xr, tr.p2u[1], 0], tr.p2u], SEK))
        a1, a2 = ValueTracker(0.22), ValueTracker(0.44)
        an = lambda: rampe(uhr(), self.t_wort(0, "Strom"), 0.4)
        sp = [Stromfluss(pf, n_, (lambda a=a_, vz=vz: vz * a.get_value() * np.sin(w * uhr())), WEISS, r_, an=an, drift=drift())
              for pf, n_, a_, vz, r_ in (([q.oben, [xq, tr.p1o[1], 0], tr.p1o, tr.w1[0].get_left()], 3, a1, 1, 0.05),
                                         ([tr.w1[-1].get_left(), tr.p1u, [xq, tr.p1u[1], 0], q.unten], 3, a1, 1, 0.05),
                                         ([tr.w2[0].get_right(), tr.p2o, [xr, tr.p2o[1], 0], rv.get_top()], 4, a2, -1, 0.065),
                                         ([rv.get_bottom(), [xr, tr.p2u[1], 0], tr.p2u, tr.w2[-1].get_right()], 4, a2, -1, 0.065))]
        self.play(FadeIn(tr), FadeIn(q), FadeIn(dq), FadeIn(rv), FadeIn(dr), run_time=0.45)
        self.add(fm, *sp)
        mit(tr, q, dq, rv, dr)
        self.bis_wort(0, "Strom")
        li1 = MT(I1S, 38, WEISS, HEAVY).move_to([-6.0, 1.52, 0])
        li2 = MT(I2S, 38, WEISS, HEAVY).move_to([-1.1, 1.45, 0])
        self.play(FadeIn(li1, scale=1.4), FadeIn(li2, scale=1.4), run_time=self.rt(0.5, 1))
        mit(li1, li2)
        xp = 3.4
        # Energie vermehren: geht nicht
        self.bis_wort(1, "Energie")
        c_e = chip("Energie vermehren", WEISS, 28).move_to([xp, 2.45, 0])
        self.play(FadeIn(c_e, shift=DOWN * 0.15), run_time=self.rt(0.5, 1, wort="nicht"))
        self.bis_wort(1, "nicht")
        kx = Line(c_e.get_corner(DL) + P(0.1, 0.05), c_e.get_corner(UR) + P(-0.1, -0.05), stroke_color=ROT_HELL, stroke_width=8)
        self.play(Create(kx), run_time=self.rt(0.35, 2))
        mit(c_e, kx)
        # Idealfall: P1 = P2
        self.bis(2)
        tag = badge("Idealfall", GRAU, NAVY, 22).move_to([5.75, 1.05, 0])
        self.play(FadeIn(tag, scale=1.2), run_time=self.rt(0.4, 2, wort="genau"))
        self.bis_wort(2, "genau")
        card_p = karte(MT(f'{P1S} = {P2S}', 50, WEISS, HEAVY), GELB, 0.3).move_to([3.1, 1.05, 0])
        self.play(FadeIn(card_p, scale=0.9), run_time=self.rt(0.5, 2, wort="Leistung ab"))
        self.bis_wort(2, "Leistung ab")
        pa = pfeil([-2.6, -1.75, 0], [-0.9, -1.75, 0], SEK, 6, 0.22)
        la = MT(f'{P2S} gibt er ab', 24, WEISS, BOLD).move_to([-1.75, -2.2, 0])
        self.play(GrowArrow(pa), FadeIn(la), run_time=self.rt(0.5, 2, wort="wie er"))
        self.bis_wort(2, "wie er")
        pe = pfeil([-6.3, -1.75, 0], [-4.6, -1.75, 0], PRIM, 6, 0.22)
        le = MT(f'{P1S} nimmt er auf', 24, WEISS, BOLD).move_to([-5.45, -2.2, 0])
        self.play(GrowArrow(pe), FadeIn(le), run_time=self.rt(0.5, 3))
        mit(tag, card_p, phase=0.3)
        mit(pa, la, pe, le)
        # P = U · I
        self.bis(3)
        f_p = MT(f'P = U · I', 46, CYAN, HEAVY).move_to([xp, -0.3, 0])
        f_t = T("Leistung = Spannung · Strom", 24, WEISS, BOLD).move_to([xp, -0.95, 0])
        self.play(FadeIn(f_p, scale=1.2), run_time=self.rt(0.5, 3, wort="Spannung"))
        self.play(FadeIn(f_t, shift=UP * 0.1), run_time=self.rt(0.4, 4))
        mit(f_p, f_t, phase=0.3)
        # sinkt die Spannung, steigt der Strom (Balken)
        xb = 2.3
        u2, i2 = ValueTracker(2.4), ValueTracker(0.7)
        ze = T("Eingang", 22, PRIM, BOLD).move_to([1.05, -1.9, 0])
        za = T("Ausgang", 22, SEK, BOLD).move_to([1.05, -2.95, 0])
        bu = VGroup(*[T(tx, 22, WEISS, BOLD).move_to([2.0, y_, 0]) for tx, y_ in (("U", -1.74), ("I", -2.06), ("U", -2.79), ("I", -3.11))])
        be = VGroup(balken([xb, -1.74, 0], 2.4, 0.24, PRIM), balken([xb, -2.06, 0], 0.7, 0.24, WEISS))
        ba_u = always_redraw(lambda: balken([xb, -2.79, 0], u2.get_value(), 0.24, SEK))
        ba_i = always_redraw(lambda: balken([xb, -3.11, 0], i2.get_value(), 0.24, WEISS))
        self.bis(4, -0.06)
        self.play(FadeIn(ze), FadeIn(za), FadeIn(bu), FadeIn(be), FadeIn(ba_u), FadeIn(ba_i), run_time=0.3)
        self.bis_wort(4, "Sinkt")
        self.play(u2.animate.set_value(1.2), run_time=self.rt(0.9, 4, wort="muss"))
        self.bis_wort(4, "muss")
        self.play(i2.animate.set_value(1.4), a2.animate.set_value(0.6), run_time=self.rt(0.9, 5))
        # Ströme: genau umgekehrt wie die Windungszahlen
        self.bis(5, -0.05)
        weg = VGroup(c_e, kx, tag, f_p, f_t, ze, za, bu, be, ba_u, ba_i)
        alle_updater_weg(weg, card_p)
        self.play(FadeOut(weg), card_p.animate.scale(0.62).move_to([5.7, 2.75, 0]), run_time=0.4)
        mit(card_p, phase=0.3)
        self.bis_wort(5, "Ströme")
        vu = verhaeltnis(U1S, U2S, N1S, N2S, 34).move_to([3.9, 1.35, 0])
        lu = T("Spannungen", 22, GRAU, BOLD).move_to([1.25, 1.35, 0])
        self.play(FadeIn(vu), FadeIn(lu), run_time=self.rt(0.5, 5, wort="genau"))
        self.bis_wort(5, "genau")
        ls = T("Ströme", 22, WEISS, BOLD).move_to([1.25, -0.75, 0])
        um = T("genau umgekehrt", 26, CYAN, HEAVY).move_to([3.9, -2.25, 0])
        vi = verhaeltnis(I1S, I2S, N2S, N1S, 46)
        card_i = karte(vi, GELB, 0.3).move_to([3.9, -0.75, 0])
        self.play(FadeIn(ls), FadeIn(card_i[0], scale=0.9), FadeIn(um, shift=UP * 0.1), run_time=self.rt(0.6, 6))
        mit(vu, lu, ls, um, phase=0.3)
        for teil, wort, nach in (([vi.l.oben], "Ih eins", "Ih zwei"), ([vi.l.strich, vi.l.unten], "Ih zwei", "gleich"), ([vi.gleich], "gleich", "Enn zwei"),
                                 ([vi.r.oben], "Enn zwei", "Enn eins"), ([vi.r.strich, vi.r.unten], "Enn eins", None)):
            self.bis_wort(6, wort)
            self.play(*[FadeIn(t_, scale=1.3) for t_ in teil], run_time=self.rt(0.4, 6, wort=nach) if nach else 0.4)
        self.add(card_i)
        mit(card_i, phase=0.3)

        # Klingeltrafo in Zahlen
        self.bis(7, -0.06)
        weg = VGroup(vu, lu, ls, um, card_i, card_p)
        alle_updater_weg(weg)
        b_kt = badge("Klingeltrafo", GELB, NAVY, 26).move_to([-3.6, 2.5, 0])
        xe, xa = 1.75, 4.95
        ke = RoundedRectangle(width=3.05, height=3.8, corner_radius=0.18, stroke_color=PRIM, stroke_width=4, fill_color=NAVY2, fill_opacity=1).move_to([xe, 0.75, 0])
        ka = RoundedRectangle(width=3.05, height=3.8, corner_radius=0.18, stroke_color=SEK, stroke_width=4, fill_color=NAVY2, fill_opacity=1).move_to([xa, 0.75, 0])
        he = T("Eingang", 26, PRIM, HEAVY).move_to([xe, 2.25, 0])
        ha = T("Ausgang", 26, SEK, HEAVY).move_to([xa, 2.25, 0])
        self.play(FadeOut(weg), FadeIn(b_kt, scale=1.2), FadeIn(ke), FadeIn(ka), FadeIn(he), FadeIn(ha), run_time=self.rt(0.5, 7, wort="zwölf"))
        puls(b_kt, 0.03, 0.8)
        mit(ke, he)
        mit(ka, ha, phase=0.25)

        def zeile(markup, x, y, size=30):
            return passt(MT(markup, size, WEISS, HEAVY), 2.7).move_to([x, y, 0])
        self.bis_wort(7, "zwölf")
        zu2 = zeile(f'{U2S} = {G("12 V")}', xa, 1.55)
        self.play(FadeIn(zu2, shift=UP * 0.15), run_time=self.rt(0.5, 7, wort="zwei Amp"))
        self.bis_wort(7, "zwei Amp")
        zi2 = zeile(f'{I2S} = {G("2 A")}', xa, 0.85)
        self.play(FadeIn(zi2, shift=UP * 0.15), a2.animate.set_value(0.85), run_time=self.rt(0.5, 7, wort="das sind"))
        self.bis_wort(7, "das sind")
        zr2 = T("12 V · 2 A", 22, GRAU, BOLD).move_to([xa, 0.27, 0])
        zp2 = ergebnis(f'{sub("P", "2")} = 24 W', 30, markup=True).move_to([xa, -0.45, 0])
        self.play(FadeIn(zr2), FadeIn(zp2, scale=1.2), run_time=self.rt(0.6, 8))
        mit(zu2, zi2, zr2, zp2, phase=0.25)
        self.bis_wort(8, "dieselben")
        zp1 = ergebnis(f'{sub("P", "1")} = 24 W', 30, markup=True).move_to([xe, -0.45, 0])
        self.play(ReplacementTransform(zp2.copy().clear_updaters(), zp1), run_time=self.rt(0.7, 8, wort="aber"))
        self.bis_wort(8, "zweihundert")
        zu1 = zeile(f'{U1S} = {O("230 V")}', xe, 1.55)
        self.play(FadeIn(zu1, shift=UP * 0.15), run_time=self.rt(0.5, 9))
        self.bis_wort(9, "rund")
        zi1 = zeile(f'{I1S} = rund {O("0,1 A")}', xe, 0.85, 28)
        zr1 = T("24 W : 230 V", 22, GRAU, BOLD).move_to([xe, 0.27, 0])
        self.play(FadeIn(zi1, shift=UP * 0.15), FadeIn(zr1), a1.animate.set_value(0.1), run_time=self.rt(0.6, 10))
        mit(zu1, zi1, zr1, zp1)
        # kleine Spannung, grosser Strom / grosse Spannung, kleiner Strom
        ya = (-1.68, -2.14)
        ca = [T(tx, 24, SEK, HEAVY).move_to([xa, y_, 0]) for tx, y_ in zip(("kleine Spannung", "großer Strom"), ya)]
        ce = [T(tx, 24, PRIM, HEAVY).move_to([xe, y_, 0]) for tx, y_ in zip(("große Spannung", "kleiner Strom"), ya)]
        for c_, ziel, wort, nach in ((ca[0], zu2, "kleinen Spannung", "großen Strom"), (ca[1], zi2, "großen Strom", "und die"),
                                     (ce[0], zu1, "großen Spannung", "den kleinen"), (ce[1], zi1, "den kleinen", None)):
            self.bis_wort(10, wort)
            self.play(FadeIn(c_, shift=UP * 0.1), Indicate(ziel, scale_factor=1.12, color=WEISS), run_time=self.rt(0.6, 10, wort=nach) if nach else self.rt(0.6, 11))
        mit(*ca, phase=0.25)
        mit(*ce)

        # deshalb: weite Strecken mit hoher Spannung
        self.bis(11, -0.07)
        alles_weg(self, 0.4)
        yb = -2.7
        bd = Boden(yb)
        m1, m2 = gittermast(-5.2, yb, 1.3, 1), gittermast(5.2, yb, 1.3, -1)
        ys = 1.3 - 0.35 - 0.55
        seil = Seil(-4.5, 4.5, ys, 0.75, CYAN, 6)
        strom = ValueTracker(0.5)
        punkte = VGroup(*[Dot(radius=0.06, color=WEISS) for _ in range(7)])

        def p_upd(g):
            for i, d in enumerate(g):
                u = (i + 0.5) / len(g) + 0.05 * strom.get_value() * np.sin(w * uhr())
                d.move_to(seil.punkt(-4.5 + 9.0 * u))
        punkte.add_updater(p_upd)
        self.play(FadeIn(bd), FadeIn(m1, shift=UP * 0.2), FadeIn(m2, shift=UP * 0.2), FadeIn(seil), run_time=0.5)
        self.add(punkte)
        self.bis_wort(11, "weite")
        dp = doppelpfeil([-4.5, -3.2, 0], [4.5, -3.2, 0], WEISS, 4, 0.2)
        l_w = T("weite Strecken", 24, WEISS, BOLD).move_to([0, -3.58, 0])
        self.play(GrowFromCenter(dp), FadeIn(l_w), run_time=self.rt(0.6, 11, wort="hoher"))
        self.bis_wort(11, "hoher")
        k1 = chip("hohe Spannung", CYAN, 24, CYAN).move_to([-4.05, 2.3, 0])
        self.play(FadeIn(k1, scale=1.2), run_time=self.rt(0.5, 12))
        self.bis(12)
        l_gl = T("bei gleicher Leistung", 22, GRAU, BOLD).move_to([-0.35, 1.62, 0])
        self.play(FadeIn(l_gl), run_time=self.rt(0.4, 12, wort="kleiner"))
        self.bis_wort(12, "kleiner")
        k2 = chip("kleiner Strom", WEISS, 24).move_to([-0.35, 2.3, 0])
        p1 = pfeil(k1.get_right() + RIGHT * 0.12, k2.get_left() + LEFT * 0.12, WEISS, 5, 0.18)
        self.play(GrowArrow(p1), FadeIn(k2, scale=1.2), strom.animate.set_value(0.2), run_time=self.rt(0.6, 12, wort="und in"))
        self.bis_wort(12, "weniger")
        k3 = chip("wenig Wärme in der Leitung", ORANGE, 24, ORANGE).move_to([4.2, 2.3, 0])
        p2 = pfeil(k2.get_right() + RIGHT * 0.12, k3.get_left() + LEFT * 0.12, WEISS, 5, 0.18)
        hw = VGroup(*[heisswellen([x_, ys - 0.55, 0], 0.45, 2, ORANGE) for x_ in (-2.2, 0.0, 2.2)])
        self.play(GrowArrow(p2), FadeIn(k3, scale=1.2), FadeIn(hw), run_time=self.rt(0.6, 13))
        mit(k1, k2, k3, p1, p2, l_gl, dp, l_w)

        # Verluste im Trafo, Wirkungsgrad
        self.bis(13, -0.05)
        alles_weg(self, 0.4)
        t1 = self.jetzt()
        tv = Trafo([-3.3, -0.25, 0], 3.8, 3.0, 0.6, 10, 5, draht=0.5)
        fv = tv.feld_mob(lambda: rampe(uhr(), t1 + 0.2, 0.6) * np.sin(w * uhr()))
        self.play(FadeIn(tv, shift=UP * 0.2), run_time=self.rt(0.5, 13, wort="Transformator"))
        self.add(fv)
        mit(tv)
        self.bis_wort(13, "Kupfer")
        hk = VGroup(heisswellen([tv.w1.get_x(), 1.45, 0], 0.75, 3, ORANGE), heisswellen([tv.w2.get_x(), 1.45, 0], 0.75, 3, ORANGE))
        lk = T("Wärme im Kupfer", 26, ORANGE, HEAVY).move_to([-3.3, 2.62, 0])
        self.play(FadeIn(hk), FadeIn(lk, shift=DOWN * 0.1), run_time=self.rt(0.5, 13, wort="im Eisen"))
        self.bis_wort(13, "im Eisen")
        he_ = heisswellen([-3.3, -0.95, 0], 0.75, 3, ROT_HELL)
        le_ = T("Wärme im Eisen", 26, ROT_HELL, HEAVY).move_to([-3.3, -2.25, 0])
        self.play(FadeIn(he_), FadeIn(le_, shift=UP * 0.1), run_time=self.rt(0.5, 14))
        mit(lk, le_)
        # über 99 Prozent
        gm = np.array([3.7, 0.15, 0])
        v = ValueTracker(0.0)
        spur = Circle(radius=1.5, stroke_color=GRAU, stroke_width=16, stroke_opacity=0.25).move_to(gm)
        ring = always_redraw(lambda: Arc(radius=1.5, start_angle=PI / 2, angle=-TAU * max(0.002, v.get_value()), arc_center=gm, stroke_color=GELB, stroke_width=16))
        self.bis_wort(14, "Stromnetz")
        l_gt = T("große Transformatoren im Stromnetz", 22, WEISS, BOLD).move_to([3.7, -2.1, 0])
        self.play(FadeIn(l_gt, shift=UP * 0.1), FadeIn(spur), run_time=self.rt(0.5, 14, wort="Wirkungsgrad"))
        self.add(ring)
        self.bis_wort(14, "Wirkungsgrad")
        l_wg = T("Wirkungsgrad", 30, WEISS, HEAVY).move_to([3.7, 2.2, 0])
        self.play(FadeIn(l_wg, shift=DOWN * 0.1), v.animate.set_value(0.992), run_time=self.rt(1.4, 14, wort="neunund"), rate_func=smooth)
        self.bis_wort(14, "neunund")
        erg = ergebnis("über 99 %", 38).move_to(gm)
        self.play(FadeIn(erg, scale=1.3), run_time=0.45)
        puls(erg, 0.035, 0.9)
        mit(l_gt, l_wg)
        self.ende()


# --- Szene 6: Ladegerät, Schaltnetzteil, Trennung vom Netz --------------------------------------------------------------
class Szene06(WattScene):
    def construct(self):
        self.kapitel("Im Ladegerät", run_time=0.4)
        w = TAU * 0.4
        t0 = self.jetzt()
        lad = ladegeraet([-3.9, 0.3, 0], 1.5)
        hy = handy([2.9, 0.3, 0], 1.25, lambda: 0.25 + 0.03 * (uhr() - t0))
        kab = VMobject(stroke_color=METALL, stroke_width=7).set_points_smoothly([np.array(p_, dtype=float) for p_ in (
            lad.buchse, [-2.2, 0.28, 0], [-1.0, -0.6, 0], [0.2, -1.8, 0], [1.9, -2.2, 0], [2.8, -1.9, 0], hy.buchse)])
        self.play(FadeIn(lad, shift=RIGHT * 0.2), FadeIn(hy, shift=LEFT * 0.2), Create(kab), run_time=0.5)
        self.add(hy.fuell)
        sk = Stromfluss([kab.point_from_proportion(a_) for a_ in np.linspace(0, 1, 30)], 9, lambda: 1.1 * uhr(), GELB, 0.06)
        self.add(sk)
        schweben(VGroup(*hy), 0.04, 0.45)
        # darin steckt ein winziger Transformator
        self.bis_wort(1, "darin")
        kt = kern_ei(lad.koerper.get_center(), 0.62, 0.5, FERRIT, 3)
        self.play(lad.koerper.animate.set_fill(opacity=0.22), FadeIn(kt, scale=0.5), run_time=self.rt(0.7, 1, wort="aber"))
        self.bis_wort(1, "aber")
        rg = Circle(0.62, stroke_color=GELB, stroke_width=6).move_to(kt)
        l_w = T("winziger Trafo", 28, GELB, HEAVY).move_to([-3.9, 2.05, 0])
        ln = Line(rg.get_top(), l_w.get_bottom() + DOWN * 0.1, stroke_color=GELB, stroke_width=4)
        self.play(Create(rg), Create(ln), FadeIn(l_w, shift=DOWN * 0.1), run_time=self.rt(0.6, 2))
        puls(rg, 0.06, 0.9)
        schweben(l_w, 0.04, 0.45)

        # früher: Steckernetzteil mit 50-Hz-Trafo
        self.bis(2, -0.04)
        weg = Group(hy, hy.fuell, kab, sk, rg, ln, l_w)
        alle_updater_weg(*weg)
        nt = netzteil_alt([-3.4, 0.2, 0], 1.25)
        b_fr = badge("früher", WEISS, NAVY, 28).move_to([-4.85, 2.3, 0])
        lad_gr = VGroup(lad, kt)
        self.play(FadeOut(weg), lad_gr.animate.scale(0.72).move_to([3.6, 0.2, 0]), FadeIn(nt, shift=RIGHT * 0.3), FadeIn(b_fr, scale=1.2),
                  run_time=self.rt(0.8, 2, wort="ein Trafo"))
        self.bis_wort(2, "ein Trafo")
        l1 = T("Trafo für 50 Hz", 26, WEISS, HEAVY).move_to([-3.4, -1.6, 0])
        self.play(FadeIn(l1, shift=UP * 0.1), Indicate(VGroup(nt.kern, nt.kupfer), scale_factor=1.08, color=WEISS), run_time=self.rt(0.7, 2, wort="mit einem"))
        self.bis_wort(2, "dicken")
        l2 = T("dicker Eisenkern", 26, METALL, HEAVY).move_to([-3.4, -2.15, 0])
        self.play(FadeIn(l2, shift=UP * 0.1), Indicate(nt.kern, scale_factor=1.1, color=WEISS), run_time=self.rt(0.7, 2, wort="und viel"))
        self.bis_wort(2, "viel Kupfer")
        l3 = T("viel Kupferdraht", 26, KUPFER, HEAVY).move_to([-3.4, -2.7, 0])
        self.play(FadeIn(l3, shift=UP * 0.1), Indicate(nt.kupfer, scale_factor=1.15, color=WEISS), run_time=self.rt(0.7, 3))
        mit(l1, l2, l3, b_fr)
        # gross und schwer
        self.bis_wort(3, "groß")
        c_gs = chip("groß und schwer", WEISS, 26).move_to([-2.0, 2.3, 0])
        self.play(FadeIn(c_gs, scale=1.2), nt.animate(rate_func=there_and_back).shift(DOWN * 0.22), run_time=self.rt(0.7, 4))
        mit(nt, c_gs)
        # heute: Schaltnetzteil, drei Schritte
        self.bis(4)
        b_he = badge("heute", GELB, NAVY, 28).move_to([3.6, 2.3, 0])
        self.play(FadeIn(b_he, scale=1.2), Indicate(lad_gr, scale_factor=1.15, color=WEISS), run_time=self.rt(0.7, 4, wort="Schaltnetzteil"))
        self.bis_wort(4, "Schaltnetzteil")
        l_sn = T("Schaltnetzteil", 30, CYAN, HEAVY).move_to([3.6, -1.15, 0])
        self.play(FadeIn(l_sn, shift=UP * 0.15), run_time=self.rt(0.5, 4, wort="drei"))
        mit(b_he, l_sn, lad_gr, phase=0.3)
        self.bis_wort(4, "drei")
        nr = VGroup(*[VGroup(Circle(0.27, fill_color=GELB, fill_opacity=1, stroke_width=0), T(str(k_), 26, NAVY, HEAVY)).move_to([3.6 + 0.75 * (k_ - 2), -1.95, 0])
                      for k_ in (1, 2, 3)])
        self.play(LaggedStart(*[FadeIn(n_, scale=1.5) for n_ in nr], lag_ratio=0.3), run_time=self.rt(0.8, 5, -0.12))
        mit(nr, phase=0.3)

        # Blockbild: Gleichrichter, Schalter, Transformator
        self.bis(5, -0.1)
        alles_weg(self, 0.35)
        yb, yk = 1.3, -0.75

        def blk(k_, name, x):
            r = RoundedRectangle(width=2.9, height=1.25, corner_radius=0.16, stroke_color=CYAN, stroke_width=4, fill_color=NAVY2, fill_opacity=1).move_to([x, yb, 0])
            n_ = VGroup(Circle(0.25, fill_color=GELB, fill_opacity=1, stroke_width=0), T(str(k_), 24, NAVY, HEAVY)).move_to(r.get_corner(UL) + P(0.08, -0.05))
            return VGroup(r, passt(T(name, 26, WEISS, HEAVY), 2.5).move_to(r), n_)
        b1, b2, b3 = blk(1, "Gleichrichter", -4.0), blk(2, "Schalter", 0.0), blk(3, "Transformator", 4.0)
        pf = [pfeil([xa_, yb, 0], [xb_, yb, 0], WEISS, 5, 0.2) for xa_, xb_ in ((-6.85, -5.55), (-2.45, -1.55), (1.55, 2.45), (5.55, 6.85))]
        xs = (-5.85, -2.0, 2.0, 5.85)
        fq = 1.5
        fns = (lambda t: 0.9 * np.sin(TAU * 0.45 * t), lambda t: 0.7, lambda t: 0.7 if np.sin(TAU * fq * t) > 0 else 0.0,
               lambda t: 0.34 if np.sin(TAU * fq * t) > 0 else -0.34)
        ku = [Kurve([x_, yk, 0], fn_, b=1.9, h=1.2, farbe=fa_, fenster=2.6, n=130) for x_, fn_, fa_ in zip(xs, fns, (PRIM, WEISS, CYAN, SEK))]
        vb = [DashedLine([(pf_.get_start()[0] + pf_.get_end()[0]) / 2, yb - 0.15, 0], [(pf_.get_start()[0] + pf_.get_end()[0]) / 2, yk + 0.62, 0], dash_length=0.1,
                         stroke_color=GRAU, stroke_width=3) for pf_ in pf]
        tit = badge("Schaltnetzteil", CYAN, NAVY, 28).move_to([0, 2.72, 0])
        self.play(FadeIn(tit, scale=1.15), FadeIn(b1, shift=UP * 0.15), run_time=self.rt(0.45, 5, wort="Netzspannung"))
        puls(tit, 0.025, 0.8)
        self.bis_wort(5, "Netzspannung")
        la0 = T("Netz: 50 Hz", 22, PRIM, BOLD).move_to([xs[0], -1.68, 0])
        self.play(GrowArrow(pf[0]), FadeIn(vb[0]), FadeIn(ku[0]), FadeIn(la0), run_time=self.rt(0.5, 5, wort="eine Gleich"))
        self.bis_wort(5, "eine Gleich")
        la1 = T("Gleichspannung", 22, WEISS, BOLD).move_to([xs[1], -1.68, 0])
        pm1 = polung([xs[1] - 1.17, yk + 0.38, 0], [xs[1] - 1.17, yk - 0.38, 0], GELB, 24)
        self.play(GrowArrow(pf[1]), FadeIn(vb[1]), FadeIn(ku[1]), FadeIn(la1), FadeIn(pm1), run_time=self.rt(0.5, 6))
        mit(b1, la0, la1, pm1)
        # Schalter zerhackt
        self.bis(6)
        self.play(FadeIn(b2, shift=UP * 0.15), run_time=self.rt(0.45, 6, wort="elektronischer"))
        self.bis_wort(6, "diese")
        la2 = T("zerhackt", 22, CYAN, BOLD).move_to([xs[2], -1.68, 0])
        self.play(GrowArrow(pf[2]), FadeIn(vb[2]), FadeIn(ku[2]), FadeIn(la2), run_time=self.rt(0.5, 6, wort="und zwar"))
        self.bis_wort(6, "zehntausende")
        c_z = chip("zehntausende bis hunderttausende Male pro Sekunde", CYAN, 24, CYAN).move_to([0, -2.7, 0])
        zl = T("im Bild stark verlangsamt", 20, GRAU, BOLD).move_to([0, -3.3, 0])
        self.play(FadeIn(c_z, shift=UP * 0.15), run_time=self.rt(0.6, 6, wort="Male"))
        self.play(FadeIn(zl), run_time=self.rt(0.4, 7))
        mit(b2, la2, c_z, zl, phase=0.2)
        # eine Spannung, die sich ständig ändert, geht auf den Transformator
        self.bis_wort(7, "die sich")
        la2b = T("ändert sich ständig", 22, CYAN, BOLD).move_to([xs[2], -1.68, 0])
        alle_updater_weg(la2)
        self.play(ReplacementTransform(la2, la2b), aufleuchten(ku[2].rahmen, CYAN, 8), run_time=self.rt(0.7, 7, wort="und erst"))
        mit(la2b, phase=0.2)
        self.bis_wort(7, "Transformator")
        la3 = VGroup(T("kleine", 22, SEK, BOLD), T("Spannung", 22, SEK, BOLD)).arrange(DOWN, buff=0.08).move_to([xs[3], -1.82, 0])
        self.play(FadeIn(b3, shift=UP * 0.15), run_time=self.rt(0.4, 8, -0.5))
        self.play(GrowArrow(pf[3]), FadeIn(vb[3]), FadeIn(ku[3]), FadeIn(la3), run_time=self.rt(0.5, 8, -0.15))
        mit(b3, la3, phase=0.4)

        # der Trick: höhere Frequenz, kleinerer Kern
        self.bis(8, -0.2)
        alles_weg(self, 0.35)
        tit2 = badge("Der Trick", GELB, NAVY, 30).move_to([0, 2.72, 0])
        ta, d_ = self.t_wort(9, "höher"), 1.8
        f0, f1 = 0.5, 2.6

        def phase(t):
            x = np.clip(t - ta, 0.0, d_)
            return TAU * (f0 * t + (f1 - f0) * (x * x / (2 * d_) + max(0.0, t - ta - d_)))
        kf = Kurve([-3.4, 0.75, 0], lambda t: 0.9 * np.sin(phase(t)), b=5.2, h=1.7, farbe=CYAN, fenster=3.0, n=220)
        l_f = T("Frequenz", 30, CYAN, HEAVY).move_to([-3.7, 2.0, 0])
        kg = ValueTracker(1.0)
        kern = always_redraw(lambda: kern_ei([3.6, 0.75, 0], 2.7 * kg.get_value(), 2.0 * kg.get_value(), FERRIT, 5))
        l_k = T("Kern", 30, METALL, HEAVY).move_to([3.3, 2.15, 0])
        self.play(FadeIn(tit2, scale=1.2), FadeIn(kf, shift=UP * 0.15), FadeIn(l_f), FadeIn(kern), FadeIn(l_k), run_time=self.rt(0.6, 9))
        puls(tit2, 0.03, 0.8)
        mit(l_f, l_k)
        self.bis_wort(9, "höher")
        pf_h = pfeil([-2.4, 1.78, 0], [-2.4, 2.28, 0], CYAN, 6, 0.2)
        self.play(GrowArrow(pf_h), run_time=self.rt(0.5, 9, wort="desto"))
        mit(pf_h)
        self.bis_wort(9, "kleiner")
        pf_k = pfeil([4.1, 2.4, 0], [4.1, 1.9, 0], METALL, 6, 0.2)
        self.play(kg.animate.set_value(0.36), GrowArrow(pf_k), run_time=self.rt(1.1, 10), rate_func=smooth)
        mit(pf_k)
        # wenig Energie je Schwingung, dafür viel öfter
        y1, y2 = -1.6, -2.8
        bahn = [Line([-2.3, y_, 0], [6.5, y_, 0], stroke_color=GRAU, stroke_width=2, stroke_opacity=0.6) for y_ in (y1, y2)]
        t50 = VGroup(T("bei 50 Hz:", 22, WEISS, BOLD), T("wenige große Portionen", 22, ORANGE, BOLD)).arrange(DOWN, buff=0.1).move_to([-4.6, y1, 0])
        thf = VGroup(T("bei hoher Frequenz:", 22, WEISS, BOLD), T("viele kleine Portionen", 22, CYAN, BOLD)).arrange(DOWN, buff=0.1).move_to([-4.6, y2, 0])
        self.bis(10, -0.03)
        tb = self.jetzt()
        anb = lambda: rampe(uhr(), tb, 0.4)
        s50 = Stromfluss([[-2.3, y1, 0], [6.5, y1, 0]], 3, lambda: 1.0 * uhr(), ORANGE, 0.2, rand=0.5, an=anb)
        self.play(FadeIn(bahn[0]), FadeIn(t50), run_time=0.4)
        self.add(s50)
        self.bis_wort(10, "nur wenig")
        tc = self.jetzt()
        shf = Stromfluss([[-2.3, y2, 0], [6.5, y2, 0]], 24, lambda: 1.0 * uhr(), CYAN, 0.07, rand=0.5, an=lambda: rampe(uhr(), tc, 0.4))
        self.play(FadeIn(bahn[1]), FadeIn(thf[0]), FadeIn(thf[1][:5]), FadeIn(thf[1][5:]), run_time=self.rt(0.5, 10, wort="dafür"))
        self.add(shf)
        self.bis_wort(10, "viel öfter")
        self.play(Indicate(thf[1], scale_factor=1.12, color=WEISS), run_time=self.rt(0.7, 11))
        mit(t50, thf)

        # 20 W in der Hosentasche
        self.bis(11, -0.08)
        alles_weg(self, 0.35)
        l20 = ladegeraet([-3.4, 0.4, 0], 1.3)
        k20 = kern_ei(l20.koerper.get_center(), 0.5, 0.4, FERRIT, 3).set_opacity(0.0)
        ta_ = hosentasche([3.2, -0.5, 0], 1.5).set_z_index(3)
        self.play(FadeIn(l20, shift=UP * 0.2), FadeIn(ta_, shift=UP * 0.2), run_time=self.rt(0.5, 11, wort="zwanzig"))
        self.bis_wort(11, "zwanzig")
        b20 = badge("20 W", GELB, NAVY, 34).move_to([-3.4, 1.95, 0])
        self.play(FadeIn(b20, scale=1.3), run_time=self.rt(0.45, 11, wort="heute"))
        self.bis_wort(11, "in jede")
        self.add(l20, ta_)
        weg_l = ArcBetweenPoints(l20.get_center(), np.array([3.2, 2.0, 0]), angle=-PI / 3)
        self.play(MoveAlongPath(l20, weg_l), b20.animate.move_to([5.75, 1.7, 0]), run_time=self.rt(0.9, 12, -0.45), rate_func=smooth)
        self.play(l20.animate.shift(DOWN * 1.25), run_time=self.rt(0.5, 12, -0.2), rate_func=rush_into)
        self.play(ta_.animate(rate_func=there_and_back).scale(1.04), run_time=self.rt(0.35, 12, -0.08))
        puls(b20, 0.035, 0.9)
        mit(ta_, l20)

        # weglassen geht nicht: der Trafo trennt vom Netz
        self.bis(12, -0.06)
        alles_weg(self, 0.35)
        t1 = self.jetzt()
        tf = Trafo([0, 0.1, 0], 3.6, 2.8, 0.55, 8, 3, kernfarbe=FERRIT, draht=0.6)
        ff = tf.feld_mob(lambda: rampe(uhr(), t1 + 0.2, 0.6) * np.sin(w * uhr()))
        c_wl = chip("Transformator weglassen?", WEISS, 28).move_to([0, 2.6, 0])
        self.play(FadeIn(tf, scale=0.9), FadeIn(c_wl, shift=DOWN * 0.15), run_time=self.rt(0.5, 12, wort="aber"))
        self.add(ff)
        self.bis_wort(12, "aber")
        kx = Line(c_wl.get_corner(DL) + P(0.1, 0.05), c_wl.get_corner(UR) + P(-0.1, -0.05), stroke_color=ROT_HELL, stroke_width=8)
        self.play(Create(kx), run_time=self.rt(0.4, 13))
        mit(c_wl, kx)
        # Netzseite und Handy-Seite
        self.bis(13)
        zo = [Rectangle(width=6.85, height=4.0, fill_color=fa_, fill_opacity=0.13, stroke_color=fa_, stroke_width=3, stroke_opacity=0.6).move_to([sx * 3.5, -0.05, 0]).set_z_index(-2)
              for sx, fa_ in ((-1, ROT_HELL), (1, GRUEN))]
        xq = -4.9
        q = wechselquelle([xq, 0.1, 0], 0.4, ROT_HELL)
        dq = VGroup(zug([tf.p1o, [xq, tf.p1o[1], 0], q.oben], PRIM), zug([q.unten, [xq, tf.p1u[1], 0], tf.p1u], PRIM))
        box = RoundedRectangle(width=2.2, height=1.1, corner_radius=0.14, stroke_color=GRUEN, stroke_width=4, fill_color=NAVY2, fill_opacity=1).move_to([4.9, 0.1, 0])
        bt = T("zum Handy", 24, WEISS, BOLD).move_to(box)
        da = VGroup(zug([tf.p2o, [3.3, tf.p2o[1], 0], [3.3, 0.3, 0], [3.8, 0.3, 0]], SEK), zug([tf.p2u, [3.3, tf.p2u[1], 0], [3.3, -0.1, 0], [3.8, -0.1, 0]], SEK))
        l_n = T("Stromnetz", 28, ROT_HELL, HEAVY).move_to([-4.6, 1.45, 0])
        l_h = T("dein Handy", 28, GRUEN, HEAVY).move_to([4.6, 1.45, 0])
        alle_updater_weg(c_wl, kx)
        self.play(FadeOut(c_wl), FadeOut(kx), FadeIn(zo[0]), FadeIn(q), FadeIn(dq), FadeIn(l_n), run_time=self.rt(0.5, 13, wort="dein Handy"))
        self.bis_wort(13, "dein Handy")
        self.play(FadeIn(zo[1]), FadeIn(box), FadeIn(bt), FadeIn(da), FadeIn(l_h), run_time=self.rt(0.5, 13, wort="vom Strom"))
        s1 = Stromfluss([q.oben, [xq, tf.p1o[1], 0], tf.p1o, tf.w1[0].get_left()], 4, lambda: 0.3 * np.sin(w * uhr()), WEISS, 0.05)
        s2 = Stromfluss([tf.w2[0].get_right(), tf.p2o, [3.3, tf.p2o[1], 0], [3.3, 0.3, 0], [3.8, 0.3, 0]], 4, lambda: -0.4 * np.sin(w * uhr()), WEISS, 0.05)
        self.add(s1, s2)
        self.bis_wort(13, "keine")
        tl = DashedLine([0, -2.05, 0], [0, 1.95, 0], dash_length=0.16, stroke_color=WEISS, stroke_width=5)
        l_kv = T("keine leitende Verbindung", 26, WEISS, HEAVY).move_to([0, -2.5, 0])
        dp = doppelpfeil([-1.0, 0.1, 0], [1.0, 0.1, 0], WEISS, 5, 0.2)
        kz = kreuz([0, 0.1, 0], 0.22, ROT_HELL, 8)
        self.play(Create(tl), FadeIn(l_kv, shift=UP * 0.1), GrowFromCenter(dp), run_time=self.rt(0.7, 14, -0.1))
        self.play(Create(kz), run_time=self.rt(0.3, 14))
        mit(l_kv, l_n, l_h)
        puls(kz, 0.08, 0.9)
        # 230 V hier, kleine Spannung dort
        self.bis_wort(14, "zweihundert")
        b230 = badge("230 V", ROT_HELL, WEISS, 32).move_to([-4.3, -1.4, 0])
        ws = warnschild([-5.95, -1.4, 0], 0.62)
        self.play(FadeIn(b230, scale=1.25), FadeIn(ws, scale=0.6), run_time=self.rt(0.5, 14, wort="und auf"))
        wackeln(ws, 0.08, 1.2)
        self.bis_wort(14, "kleine Spannung")
        bkl = badge("kleine Spannung", GRUEN, NAVY, 26).move_to([3.95, -1.4, 0])
        self.play(FadeIn(bkl, scale=1.2), run_time=self.rt(0.5, 14, wort="gefahrlos"))
        self.bis_wort(14, "gefahrlos")
        hk = haken([6.28, -1.42, 0], 0.5, GRUEN, 9)
        t_g = T("gefahrlos anfassbar", 24, GRUEN, BOLD).move_to([4.6, -2.5, 0])
        self.play(Create(hk), FadeIn(t_g, shift=UP * 0.1), run_time=self.rt(0.5, 15))
        puls(hk, 0.08, 0.9)
        mit(b230, bkl, t_g)
        self.ende()


# --- Szene 7: Jetzt du (Gartenbewässerung 230 V / 24 V) und die zwei typischen Fehler ------------------------------------
class Szene07(WattScene):
    def construct(self):
        jetzt = badge("Jetzt du!", GELB, NAVY, 40).move_to([4.9, 3.35, 0])
        kap = self.kapitel("Aufgabe", FadeIn(jetzt, scale=1.5), run_time=self.rt(0.5, 1))
        wackeln(jetzt, 0.05, 1.2)
        w = TAU * 0.4
        # Bild: Trafo, Ventil im Boden, Regner
        yg = -1.75
        erd = Rectangle(width=6.9, height=1.7, fill_color="#1B1611", fill_opacity=1, stroke_width=0).move_to([-3.75, yg - 0.85, 0])
        bd = Boden(yg, -7.2, -0.3, 16)
        kb = RoundedRectangle(width=1.3, height=1.1, corner_radius=0.1, fill_color="#F5F7FA", fill_opacity=1, stroke_color=UMRISS, stroke_width=3).move_to([-5.9, -0.9, 0])
        ksym = trafo_symbol(0.6, PRIM, "#C79A00", METALL_D).move_to(kb)
        netz = Line([-7.25, -0.9, 0], [-6.55, -0.9, 0], stroke_color=PRIM, stroke_width=6)
        vt = ventil([-5.9, -2.75, 0], 0.65)
        dr = Line([-5.9, -1.45, 0], vt.oben, stroke_color=SEK, stroke_width=5)
        rohr = VGroup(Line([-7.25, -2.75, 0], [-6.6, -2.75, 0], stroke_color="#3F7FBF", stroke_width=10),
                      zug([[-5.2, -2.75, 0], [-2.5, -2.75, 0], [-2.5, yg, 0]], "#3F7FBF", 10))
        wasser = ValueTracker(0.0)
        rg = Regner([-2.5, yg, 0], 0.75, wasser.get_value)
        l_tr = T("Trafo", 22, WEISS, BOLD).move_to([-5.9, -0.12, 0])
        l_vt = T("Ventil", 22, WEISS, BOLD).move_to([-4.3, -3.13, 0])
        self.bis(1)
        self.play(FadeIn(erd), FadeIn(bd), FadeIn(rohr), FadeIn(vt), FadeIn(rg), FadeIn(kb), FadeIn(ksym), FadeIn(netz), FadeIn(l_tr), run_time=self.rt(0.6, 1, wort="versorgt"))
        self.bis_wort(1, "versorgt")
        self.play(Create(dr), run_time=self.rt(0.4, 1, wort="Ventile"))
        sd = Stromfluss([dr.get_start(), dr.get_end()], 3, lambda: 0.2 * np.sin(w * uhr()), WEISS, 0.045)
        self.add(sd)
        self.bis_wort(1, "Ventile")
        self.play(FadeIn(l_vt, shift=UP * 0.1), Indicate(vt.spule, scale_factor=1.25, color=WEISS), run_time=self.rt(0.6, 1, wort="Garten"))
        self.bis_wort(1, "Garten")
        self.play(wasser.animate.set_value(1.0), run_time=self.rt(0.8, 2))
        wackeln(ksym, 0.04, 0.8)
        # gegeben
        xl = -3.9
        ys = (2.35, 1.5, 0.65)
        rk = [zeile_karte(xl, y_) for y_ in ys]
        self.bis_wort(2, "zweihundert")
        g1 = MT(f'{U1S} = {O("230 V")}', 30, WEISS, BOLD).move_to([xl, ys[0], 0])
        self.play(FadeIn(rk[0]), FadeIn(g1, shift=RIGHT * 0.15), run_time=self.rt(0.5, 2, wort="vierund"))
        self.bis_wort(2, "vierund")
        g2 = MT(f'{U2S} = {G("24 V")}', 30, WEISS, BOLD).move_to([xl, ys[1], 0])
        b24 = badge("24 V", SEK, NAVY, 20).move_to([-5.2, -2.02, 0])
        self.play(FadeIn(rk[1]), FadeIn(g2, shift=RIGHT * 0.15), FadeIn(b24, scale=1.2), run_time=self.rt(0.5, 3))
        self.bis_wort(3, "neunhundert")
        g3 = MT(f'{N1S} = {O("920")} Windungen', 30, WEISS, BOLD).move_to([xl, ys[2], 0])
        self.play(FadeIn(rk[2]), FadeIn(g3, shift=RIGHT * 0.15), run_time=self.rt(0.5, 4))
        schweben(VGroup(*rk, g1, g2, g3), 0.03, 0.4)
        # Frage
        xr = 3.4
        self.bis(4)
        fr = MT(f'{N2S} = ?', 60, WEISS, HEAVY).move_to([xr, 1.9, 0])
        fr2 = passt(T("Windungen der Sekundärwicklung", 26, WEISS, BOLD), 5.8).move_to([xr, 1.05, 0])
        self.play(FadeIn(fr, scale=1.2), run_time=self.rt(0.5, 4, wort="braucht"))
        wackeln(fr, 0.04, 1.0)
        self.bis_wort(4, "braucht")
        self.play(FadeIn(fr2, shift=UP * 0.1), run_time=self.rt(0.4, 5))
        self.bis(5)
        halt = T("Halte kurz an und rechne.", 28, GELB, BOLD).move_to([xr, 0.2, 0])
        self.play(FadeIn(halt, shift=UP * 0.1), run_time=0.35)
        countdown(self, [xr, -1.2, 0], self.t_satz(6) - 0.5)
        # Lösung
        alle_updater_weg(fr)
        self.play(FadeOut(fr2), FadeOut(halt), fr.animate.scale(0.6).move_to([xr, 2.5, 0]), run_time=self.rt(0.4, 6))
        self.bis(6)
        a1 = MT(f'{U1S} : {U2S} = {N1S} : {N2S}', 38, WEISS, HEAVY).move_to([xr, 1.75, 0])
        self.play(FadeIn(a1, shift=UP * 0.15), run_time=self.rt(0.6, 7))
        p1, p2, p3 = MT(f'{N2S} =', 38, WEISS, HEAVY), MT(f'{N1S} ·', 38, WEISS, HEAVY), bruch(U2S, U1S, 34)
        a2 = VGroup(p1, p2, p3).arrange(RIGHT, buff=0.22).move_to([xr, 0.6, 0])
        for teil, wort, nach in (([p1], "Enn zwei", "Enn eins"), ([p2], "Enn eins", "Uh zwei"), ([p3.oben], "Uh zwei", "Uh eins"), ([p3.strich, p3.unten], "Uh eins", None)):
            self.bis_wort(7, wort)
            self.play(*[FadeIn(t_, scale=1.3) for t_ in teil], run_time=self.rt(0.4, 7, wort=nach) if nach else self.rt(0.4, 8))
        schweben(VGroup(a1, a2), 0.03, 0.4)
        q1, q3 = MT(f'{N2S} = {O("920")} ·', 38, WEISS, HEAVY), bruch(G("24 V"), O("230 V"), 34)
        a3 = VGroup(q1, q3).arrange(RIGHT, buff=0.22).move_to([xr, -0.8, 0])
        self.bis(8)
        self.play(FadeIn(q1, shift=UP * 0.15), run_time=self.rt(0.5, 8, wort="vierund"))
        self.bis_wort(8, "vierund")
        self.play(FadeIn(q3.oben, scale=1.3), run_time=self.rt(0.4, 8, wort="geteilt"))
        self.bis_wort(8, "geteilt")
        self.play(FadeIn(q3.strich), FadeIn(q3.unten, scale=1.3), run_time=self.rt(0.5, 8, wort="das ergibt"))
        self.bis_wort(8, "das ergibt")
        erg = passt(ergebnis(f'{sub("N", "2")} = 96 Windungen', 38, markup=True), 5.6).move_to([xr, -2.05, 0])
        self.play(FadeIn(erg, scale=1.2), FadeOut(fr), run_time=self.rt(0.5, 9))
        puls(erg, 0.03, 0.9)
        schweben(a3, 0.03, 0.4)
        self.bis(9)
        hk = haken([xr, -3.1, 0], 0.6, GRUEN, 9)
        self.play(Create(hk), run_time=0.4)
        puls(hk, 0.08, 0.9)

        # Fehler 1: Verhältnis umgedreht
        self.bis(10, -0.13)
        kap._hud_w = None
        alles_weg(self, 0.35)
        self.kapitel("Typische Fehler", run_time=0.3)
        ws = warnschild([-4.2, 2.5, 0], 0.8)
        t1a = T("Fehler 1:", 34, ROT_HELL, HEAVY).move_to([-2.75, 2.5, 0])
        self.play(FadeIn(ws, scale=0.6), FadeIn(t1a, shift=RIGHT * 0.15), run_time=self.rt(0.5, 11))
        wackeln(ws, 0.08, 1.2)
        self.bis(11)
        t1b = T("Verhältnis umgedreht", 34, WEISS, HEAVY)
        t1b.move_to([0, 2.5, 0]).align_to(np.array([-1.6, 0, 0]), LEFT)
        f1, f2, f3 = MT(f'{N2S} =', 38, WEISS, HEAVY), MT(f'{N1S} ·', 38, WEISS, HEAVY), bruch(U1S, U2S, 34)
        wr = VGroup(f1, f2, f3).arrange(RIGHT, buff=0.22).move_to([-3.7, 0.95, 0])
        rr = RoundedRectangle(width=f3.width + 0.3, height=f3.height + 0.3, corner_radius=0.12, stroke_color=ROT_HELL, stroke_width=5).move_to(f3)
        l_v = T("vertauscht", 22, ROT_HELL, BOLD).next_to(rr, RIGHT, 0.2)
        self.play(FadeIn(t1b, shift=RIGHT * 0.15), FadeIn(wr, shift=UP * 0.15), run_time=self.rt(0.6, 11, wort="umgedreht"))
        self.bis_wort(11, "umgedreht")
        self.play(Create(rr), FadeIn(l_v), run_time=self.rt(0.5, 12))
        mit(t1a, t1b)
        mit(wr, rr, l_v, phase=0.2)
        # über 8000 Windungen, über 2000 V
        self.bis(12)
        h1, h3 = MT(f'{N2S} = {O("920")} ·', 34, WEISS, HEAVY), bruch(O("230 V"), G("24 V"), 30)
        r2 = VGroup(h1, h3).arrange(RIGHT, buff=0.2).move_to([-3.7, -0.45, 0])
        self.play(FadeIn(r2, shift=UP * 0.15), run_time=self.rt(0.5, 12, wort="über acht"))
        self.bis_wort(12, "über acht")
        c8 = badge("über 8000 Windungen", ROT_HELL, WEISS, 28).move_to([-3.7, -1.45, 0])
        self.play(FadeIn(c8, scale=1.2), run_time=self.rt(0.5, 12, wort="und die"))
        mit(r2, c8, phase=0.2)
        yb = -2.3
        bu1 = Rectangle(width=0.9, height=0.4, fill_color=PRIM, fill_opacity=1, stroke_width=0).move_to([2.2, yb + 0.2, 0])
        hb = ValueTracker(0.4)
        bu2 = always_redraw(lambda: Rectangle(width=0.9, height=hb.get_value(), fill_color=ROT_HELL, fill_opacity=1, stroke_width=0).move_to([4.2, yb + hb.get_value() / 2, 0]))
        lb1 = VGroup(T("Eingang", 22, WEISS, BOLD), T("230 V", 22, PRIM, HEAVY)).arrange(DOWN, buff=0.08).move_to([2.2, yb - 0.5, 0])
        lb2 = T("Ausgang", 22, WEISS, BOLD).move_to([4.2, yb - 0.36, 0])
        gl = Line([1.4, yb, 0], [5.0, yb, 0], stroke_color=GRAU, stroke_width=3)
        self.bis_wort(12, "nicht sinken")
        self.play(FadeIn(gl), FadeIn(bu1), FadeIn(lb1), FadeIn(bu2), FadeIn(lb2), run_time=self.rt(0.5, 12, wort="sondern"))
        self.bis_wort(12, "sondern")
        b2k = badge("über 2000 V", ROT_HELL, WEISS, 28).move_to([4.2, 1.72, 0])
        st24 = T("statt 24 V", 24, WEISS, BOLD).move_to([5.65, 0.0, 0])
        self.play(hb.animate.set_value(3.6), run_time=self.rt(1.0, 12, wort="zweitausend"), rate_func=rush_from)
        self.play(FadeIn(b2k, scale=1.25), FadeIn(st24), run_time=self.rt(0.5, 13))
        puls(b2k, 0.03, 0.9)
        mit(st24, lb1, lb2)
        # Probe
        self.bis(13)
        pr0 = T("Probe:", 26, GRUEN, HEAVY)
        pr1 = T("kleinere Spannung", 26, WEISS, HEAVY)
        pr2 = T("↔ weniger Windungen", 26, WEISS, HEAVY)
        prg = passt(VGroup(pr0, VGroup(pr1, pr2).arrange(RIGHT, buff=0.18)).arrange(DOWN, buff=0.14), 5.9)
        pk = karte(prg, GRUEN, 0.22).move_to([-3.45, -2.95, 0])
        self.play(FadeIn(pk[0]), FadeIn(pr0), run_time=self.rt(0.5, 14))
        self.bis_wort(14, "kleinere")
        self.play(FadeIn(pr1, shift=UP * 0.1), run_time=self.rt(0.5, 14, wort="gehört"))
        self.bis_wort(14, "weniger")
        kx8 = Line(c8.get_corner(DL) + P(0.08, 0.04), c8.get_corner(UR) + P(-0.08, -0.04), stroke_color=WEISS, stroke_width=7)
        self.play(FadeIn(pr2, shift=UP * 0.1), Create(kx8), run_time=self.rt(0.6, 15))
        mit(kx8, phase=0.2)
        mit(pk)

        # Fehler 2: Strom wie Spannung umgerechnet
        self.bis(15, -0.12)
        alles_weg(self, 0.3)
        ws2 = warnschild([-4.2, 2.5, 0], 0.8)
        t2a = T("Fehler 2:", 34, ROT_HELL, HEAVY).move_to([-2.75, 2.5, 0])
        self.play(FadeIn(ws2, scale=0.6), FadeIn(t2a, shift=RIGHT * 0.15), run_time=self.rt(0.45, 16))
        wackeln(ws2, 0.08, 1.2)
        self.bis(16)
        t2b = T("Strom wie Spannung umgerechnet", 32, WEISS, HEAVY)
        t2b.move_to([0, 2.5, 0]).align_to(np.array([-1.6, 0, 0]), LEFT)
        t1 = self.jetzt()
        tr = Trafo([-3.6, -0.55, 0], 3.2, 2.7, 0.52, 10, 5, draht=0.42)
        fm = tr.feld_mob(lambda: rampe(uhr(), t1 + 0.2, 0.6) * np.sin(w * uhr()))
        xq, xv = -6.3, -0.95
        q = wechselquelle([xq, -0.55, 0], 0.3)
        dq = VGroup(zug([tr.p1o, [xq, tr.p1o[1], 0], q.oben], PRIM), zug([q.unten, [xq, tr.p1u[1], 0], tr.p1u], PRIM))
        rv = widerstand([xv, -0.55, 0], 0.75, 0.34)
        dv = VGroup(zug([tr.p2o, [xv, tr.p2o[1], 0], rv.get_top()], SEK), zug([rv.get_bottom(), [xv, tr.p2u[1], 0], tr.p2u], SEK))
        an = lambda: rampe(uhr(), t1 + 0.3, 0.4)
        sp = [Stromfluss(pf, n_, (lambda a=a_: a * np.sin(w * uhr())), WEISS, r_, an=an, drift=drift())
              for pf, n_, a_, r_ in (([q.oben, [xq, tr.p1o[1], 0], tr.p1o, tr.w1[0].get_left()], 3, 0.12, 0.045),
                                     ([tr.w1[-1].get_left(), tr.p1u, [xq, tr.p1u[1], 0], q.unten], 3, 0.12, 0.045),
                                     ([tr.w2[0].get_right(), tr.p2o, [xv, tr.p2o[1], 0], rv.get_top()], 4, -0.7, 0.07),
                                     ([rv.get_bottom(), [xv, tr.p2u[1], 0], tr.p2u, tr.w2[-1].get_right()], 4, -0.7, 0.07))]
        vf = verhaeltnis(I1S, I2S, N1S, N2S, 40).move_to([3.5, 0.95, 0])
        self.play(FadeIn(t2b, shift=RIGHT * 0.15), FadeIn(tr), FadeIn(q), FadeIn(dq), FadeIn(rv), FadeIn(dv), FadeIn(vf, shift=UP * 0.15),
                  run_time=self.rt(0.6, 16, wort="umgerechnet"))
        self.add(fm, *sp)
        mit(tr, q, dq, rv, dv)
        mit(t2a, t2b)
        self.bis_wort(16, "umgerechnet")
        kxf = Line(vf.get_corner(DL) + P(-0.1, -0.05), vf.get_corner(UR) + P(0.1, 0.05), stroke_color=ROT_HELL, stroke_width=8)
        self.play(Create(kxf), run_time=self.rt(0.4, 17))
        mit(vf, kxf, phase=0.2)
        self.bis(17)
        vr = verhaeltnis(I1S, I2S, N2S, N1S, 40)
        kr = karte(vr, GRUEN, 0.26).move_to([3.5, -0.95, 0])
        self.play(FadeIn(kr, shift=UP * 0.15), run_time=self.rt(0.6, 17, wort="kleineren"))
        self.bis_wort(17, "kleineren")
        ck = chip("kleinere Spannung  ↔  größerer Strom", WEISS, 22, GRUEN).move_to([3.5, -2.75, 0])
        hk2 = haken([5.75, -0.95, 0], 0.5, GRUEN, 9)
        l2a = T("24 V: großer Strom", 20, SEK, BOLD).move_to([-1.9, -2.45, 0])
        l1a = T("230 V: kleiner Strom", 20, PRIM, BOLD).move_to([-5.3, -2.45, 0])
        self.play(FadeIn(ck[0]), FadeIn(ck[1][:16]), FadeIn(l2a), run_time=self.rt(0.5, 17, wort="größeren"))
        self.bis_wort(17, "größeren")
        self.play(FadeIn(ck[1][16:]), Create(hk2), FadeIn(l1a), run_time=self.rt(0.5, 18))
        mit(kr, ck, hk2, l1a, l2a, phase=0.2)
        self.ende()


# --- Szene 8: Zusammenfassung, Auflösung (Magnetostriktion, 100 Hz), Abspann ------------------------------------------------
class Szene08(WattScene):
    def construct(self):
        kap = self.kapitel("Zusammenfassung", run_time=0.4)
        w = TAU * 0.4
        xt = -3.75

        def links(mob, y):
            return mob.move_to([0, y, 0]).align_to(np.array([xt, 0, 0]), LEFT)
        # 1: zwei Wicklungen, ein Eisenkern, keine leitende Verbindung
        self.bis(1)
        t0 = self.jetzt()
        m1 = Trafo([-5.35, 1.8, 0], 1.9, 1.4, 0.26, 5, 3, draht=0.22)
        f1 = m1.feld_mob(lambda: rampe(uhr(), t0 + 0.3, 0.6) * np.sin(w * uhr()))
        z1a = links(T("zwei Wicklungen auf einem Eisenkern", 28, WEISS, HEAVY), 2.05)
        z1b = links(T("keine leitende Verbindung dazwischen", 28, GRAU, HEAVY), 1.55)
        self.play(FadeIn(m1, scale=0.8), FadeIn(z1a, shift=RIGHT * 0.15), run_time=self.rt(0.6, 1, wort="ohne"))
        self.add(f1)
        self.bis_wort(1, "ohne")
        self.play(FadeIn(z1b, shift=RIGHT * 0.15), run_time=self.rt(0.5, 2))
        mit(m1, z1a, z1b)
        # 2: Spannungen wie die Windungszahlen, Ströme umgekehrt
        self.bis(2)
        l2a = T("Spannungen", 22, GRAU, BOLD).move_to([-3.0, 0.55, 0])
        r2a = MT(f'{U1S} : {U2S} = {N1S} : {N2S}', 38, WEISS, HEAVY).move_to([-3.0, -0.05, 0])
        self.play(FadeIn(l2a), FadeIn(r2a, shift=UP * 0.15), run_time=self.rt(0.6, 2, wort="die Ströme"))
        self.bis_wort(2, "die Ströme")
        l2b = T("Ströme: genau umgekehrt", 22, GRAU, BOLD).move_to([3.1, 0.55, 0])
        r2b = MT(f'{I1S} : {I2S} = {N2S} : {N1S}', 38, WEISS, HEAVY).move_to([3.1, -0.05, 0])
        self.play(FadeIn(l2b), FadeIn(r2b, shift=UP * 0.15), run_time=self.rt(0.6, 3))
        mit(l2a, r2a, l2b, r2b, phase=0.2)
        # 3: braucht Wechselspannung
        self.bis_wort(3, "Wechselspannung")
        k3 = Kurve([-5.35, -1.9, 0], lambda t: 0.9 * np.sin(TAU * 0.6 * t), b=1.9, h=1.1, farbe=PRIM, fenster=2.6)
        z3a = links(T("braucht Wechselspannung", 28, GELB, HEAVY), -1.65)
        self.play(FadeIn(k3), FadeIn(z3a, shift=RIGHT * 0.15), run_time=self.rt(0.6, 3, wort="weil"))
        self.bis_wort(3, "weil")
        z3b = links(T("nur ein Feld, das sich ändert, erzeugt Spannung", 26, WEISS, BOLD), -2.15)
        self.play(FadeIn(z3b, shift=RIGHT * 0.15), run_time=self.rt(0.6, 4))
        mit(z3a, z3b, phase=0.4)

        # zurück zum grauen Kasten
        self.bis(4, -0.08)
        alles_weg(self, 0.4)
        Y = -2.6
        st = strasse(Y)
        md = mond([6.2, 3.0, 0], 0.45)
        lat = laterne([-6.6, Y, 0], 3.5, 1)
        for i, e in enumerate(lat.kegel):
            e.add_updater(lambda m, i=i: m.set_fill(opacity=0.05 + 0.012 * np.sin(TAU * 0.5 * uhr() + i)))
        kasten = trafostation([3.9, Y, 0], 0.9)
        hum = ValueTracker(0.55)
        wellen = Brummwellen(kasten.m, 0.9 * 1.5 + 0.33, 3, hum.get_value)
        fu = Fuchs(-8.6, Y, 0.8, 1)
        self.play(FadeIn(st), FadeIn(md), FadeIn(lat), FadeIn(kasten, shift=UP * 0.15), run_time=0.5)
        zittern(kasten, 0.014, 9.0, hum.get_value)
        schweben(md, 0.06, 0.4)
        self.add(wellen, fu.mob)
        fu.gang.set_value(1.0)
        self.play(fu.x.animate.set_value(0.65), run_time=max(0.6, self.t_satz(5) - self.jetzt() - 0.55), rate_func=linear)
        self.play(fu.gang.animate.set_value(0.0), fu.x.animate.set_value(0.8), fu.ohr.animate.set_value(1.0), fu.nick.animate.set_value(0.1), run_time=0.35)   # 0.8: Schnauze mit Abstand zum Kasten (vorher 1.25: berührte die Kante)
        # Blick in den Kasten: der Eisenkern
        fq = 0.35
        tref = self.t_wort(7, "stärker")
        fe = lambda t: np.sin(TAU * fq * (t - tref))
        feld_an, verf_an = ValueTracker(0.0), ValueTracker(0.0)
        cm = np.array([-3.45, 0.65, 0])
        cr = RoundedRectangle(width=5.5, height=4.3, corner_radius=0.2, stroke_color=CYAN, stroke_width=4, fill_color=NAVY2, fill_opacity=0.97).move_to(cm)
        rt_ = RoundedRectangle(width=kasten.tuer.width + 0.16, height=kasten.tuer.height + 0.16, corner_radius=0.08, stroke_color=CYAN, stroke_width=5).move_to(kasten.tuer)
        vl = Line(cr.get_corner(UR) + P(-0.06, -0.06), rt_.get_corner(UL), stroke_color=CYAN, stroke_width=3, stroke_opacity=0.6)
        hd = T("im Kasten", 22, CYAN, BOLD).move_to([-5.3, 2.42, 0])
        c0 = np.array([-3.45, 0.9, 0])
        tk = Trafo(c0, 3.0, 2.1, 0.5, 6, 3, draht=0.3)
        fk = tk.feld_mob(lambda: feld_an.get_value() * fe(uhr()))
        self.bis_wort(5, "bewegt")
        self.play(FadeIn(cr, scale=0.9), Create(rt_), Create(vl), FadeIn(hd), FadeIn(tk), run_time=self.rt(0.7, 5, wort="nur"))
        teile = [m_ for m_ in tk.get_family() if len(m_.points)]
        basis = [m_.points.copy() for m_ in teile]

        def verformen(_):
            v = verf_an.get_value() * fe(uhr()) ** 2
            f_ = np.array([1 + 0.055 * v, 1 - 0.04 * v, 1.0])
            for m_, p0 in zip(teile, basis):
                m_.set_points(c0 + (p0 - c0) * f_)
        tk.add_updater(verformen)
        self.add(fk)
        zittern(rt_, 0.014, 9.0, hum.get_value)
        # der Eisenkern ändert im Magnetfeld ein winziges bisschen seine Form
        self.bis_wort(6, "Eisenkern")
        self.play(aufleuchten(tk.aussen, WEISS, 9), run_time=self.rt(0.6, 6, wort="im Magnetfeld"))
        self.bis_wort(6, "im Magnetfeld")
        self.play(feld_an.animate.set_value(1.0), run_time=self.rt(0.7, 6, wort="ein winziges"))
        self.bis_wort(6, "ein winziges")
        geist = DashedVMobject(Rectangle(width=3.0, height=2.1, stroke_color=WEISS, stroke_width=3, stroke_opacity=0.8).move_to(c0), num_dashes=44)
        c_f = chip("ändert seine Form", GELB, 24, GELB).move_to([-2.62, 2.38, 0])
        zn = T("stark übertrieben gezeichnet", 20, GRAU, BOLD).move_to([-3.45, -1.25, 0])
        self.play(verf_an.animate.set_value(1.0), FadeIn(geist), FadeIn(c_f, shift=DOWN * 0.1), run_time=self.rt(0.7, 7, -0.15))
        self.play(FadeIn(zn), run_time=self.rt(0.4, 7))
        # stärker: verformt sich, lässt nach: federt zurück
        self.bis_wort(7, "stärker")
        la = MT(f'{C("Feld stärker")}: verformt sich', 24, WEISS, BOLD).move_to([-3.45, -0.47, 0])
        self.play(FadeIn(la, shift=UP * 0.1), run_time=self.rt(0.5, 7, wort="und lässt"))
        self.bis_wort(7, "und lässt")
        lb = MT(f'{C("Feld schwächer")}: federt zurück', 24, WEISS, BOLD).move_to([-3.45, -0.86, 0])
        self.play(FadeIn(lb, shift=UP * 0.1), run_time=self.rt(0.5, 8))
        # Magnetostriktion
        self.bis_wort(8, "Magnetostriktion")
        b_ms = badge("Magnetostriktion", GELB, NAVY, 32).move_to([2.9, 2.8, 0])
        self.play(FadeIn(b_ms, scale=1.3), run_time=0.5)
        puls(b_ms, 0.03, 0.8)
        # Richtung egal
        self.bis(9)
        lc = MT(f'{C("Richtung des Feldes")}: egal', 24, WEISS, BOLD).move_to([-3.45, -0.66, 0])
        self.play(FadeOut(la), FadeOut(lb), run_time=self.rt(0.35, 9, wort="egal"))
        self.bis_wort(9, "egal")
        self.play(FadeIn(lc, shift=UP * 0.1), run_time=self.rt(0.5, 10))
        # zweimal pro Schwingung
        self.bis(10)
        kA = Kurve([2.05, 1.65, 0], fe, b=2.9, h=1.0, farbe=CYAN, fenster=4.0, n=90)
        kB = Kurve([5.3, 1.65, 0], lambda t: 2 * fe(t) ** 2 - 1, b=2.9, h=1.0, farbe=GELB, fenster=4.0, n=140)
        kB.null.shift(DOWN * 0.34)
        lA = T("Feld", 22, CYAN, BOLD).move_to([2.05, 0.93, 0])
        lB = T("Verformung", 22, GELB, BOLD).move_to([5.3, 0.93, 0])
        self.play(FadeIn(kA), FadeIn(lA), FadeOut(vl), run_time=self.rt(0.5, 10, wort="zweimal"))
        self.bis_wort(10, "zweimal")
        cz = chip("zweimal pro Schwingung", WEISS, 24, GELB).move_to([3.7, 0.28, 0])
        self.play(FadeIn(kB), FadeIn(lB), FadeIn(cz, scale=1.15), run_time=self.rt(0.6, 10, wort="einmal"))
        self.bis_wort(10, "einmal")
        self.play(aufleuchten(kB.rahmen, GELB, 8), run_time=self.rt(0.8, 11))
        # 50 Hz im Netz -> 100 Bewegungen pro Sekunde
        self.bis_wort(11, "fünfzig")
        lA2 = T("Feld: 50 Hz", 22, CYAN, BOLD).move_to([2.05, 0.93, 0])
        self.play(ReplacementTransform(lA, lA2), run_time=self.rt(0.5, 11, wort="hundert"))
        self.bis_wort(11, "hundert")
        cz2 = chip("100 Bewegungen pro Sekunde", WEISS, 24, GELB).move_to([3.7, 0.28, 0])
        self.play(ReplacementTransform(cz, cz2), run_time=self.rt(0.5, 12))
        # der Kern schwingt mit 100 Hz, das Gehäuse schwingt mit
        self.bis_wort(12, "hundert")
        lB2 = T("Verformung: 100 Hz", 22, GELB, BOLD).move_to([5.3, 0.93, 0])
        e100 = ergebnis("100 Hz", 36).move_to([3.7, 0.26, 0])
        self.play(ReplacementTransform(lB, lB2), FadeOut(cz2), FadeIn(e100, scale=1.3), run_time=self.rt(0.6, 12, wort="und das"))
        puls(e100, 0.035, 0.9)
        self.bis_wort(12, "Gehäuse")
        self.play(hum.animate.set_value(1.0), run_time=self.rt(0.7, 13))
        # der tiefe Ton, den der Fuchs hört
        self.bis(13)
        self.play(fu.nick.animate(rate_func=there_and_back).set_value(0.3), run_time=0.5)
        t_ab = self.t_satz(14) - 1.3
        fu.gang.set_value(1.0)
        self.play(fu.x.animate.set_value(0.8 + 2.5 * max(0.3, t_ab - self.jetzt())), run_time=max(0.3, t_ab - self.jetzt()), rate_func=linear)

        # Abspann: solange er brummt, steht er unter Spannung
        kap._hud_w = None
        alles_weg(self, 0.35)
        ta = self.jetzt()
        ks = trafostation([-4.5, 2.72, 0], 0.3)
        tx = MT(f'solange er brummt: {G("unter Spannung")}', 30, WEISS, HEAVY).move_to([0.75, 3.1, 0])
        bl = blitz_form(0.5, GELB).move_to([4.75, 3.1, 0])
        grp = VGroup(ks, tx, bl)
        zeit_einblenden(grp, ta, 0.5)
        wl = Brummwellen(ks.m, 0.3 * 1.5 + 0.18, 2, lambda: rampe(uhr(), ta, 0.5), WEISS, 0.45, 0.7, 0.5)
        zittern(ks, 0.008, 9.0)
        self.add(grp, wl)
        self.abspann("Alle Videos", k=15, bild=videos_icon(0.9), datum=None, ueber="Mehr von Watt?!")
        grp.clear_updaters()
        self.bis_wort(14, "unter")
        self.play(Indicate(bl, scale_factor=1.5, color=WEISS), run_time=self.rt(0.6, 15))
        puls(bl, 0.08, 0.9)
        self.bis(15)
        self.abspann_abo_zeigen(run_time=self.rt(1.0, 15, wort="das nächste"))
        self.bis_wort(15, "das nächste")
        self.abspann_video_zeigen(run_time=self.rt(1.0, 16))
        self.bis(16)
        self.abspann_abo_zeigen(run_time=self.rt(1.0, 17))
        self.ende_abspann(0.8)
