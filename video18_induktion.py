"""Watt?! Video 18: Induktion (Magnet und Spule, Induktionsgesetz, Lenz, Wirbelstroeme, Induktionsherd).
Haken: Katze schlaeft auf dem eingeschalteten Induktionsfeld, daneben kocht der Topf (haken.md, Kaltstart mit Tier, Ivan 26.11.).
Rendern: WATT_CUES=stimme/cues.json /root/watt-venv/bin/manim -r 2560,1440 --fps 60 --disable_caching video18_induktion.py Szene01 ...
"""
from video18_teile import *  # noqa: F401,F403


# --- Szene 1: Haken (Kaltstart, kein Logo, kein Titel) ----------------------------------------------------
class Szene01(WattScene):
    def construct(self):
        hd = herd([0, -0.6, 0], 1.25)
        an = ValueTracker(0.0)
        tp = topf(hd.zone_l + P(0, 0.35), 1.1, an=an.get_value)
        kz = katze(hd.zone_r + P(0, 0.3), 1.0, blick=-1)
        self.add(hd, tp, kz)
        puls(kz.koerper, 0.012, 0.35)
        # Wasser kocht
        self.bis_wort(0, "kocht")
        self.play(an.animate.set_value(1.0), run_time=self.rt(0.8, 1), rate_func=smooth)
        # Katze schlaeft
        self.bis_wort(1, "Katze")
        self.add(kz.zzz)
        self.bis_wort(1, "schläft")
        # Platte eingeschaltet
        self.bis_wort(2, "eingeschaltet")
        ring = Circle(1.25 * 1.25, stroke_color=ROT_HELL, stroke_width=5, stroke_opacity=0.0).move_to(hd.zone_r)
        self.add(ring)
        self.play(ring.animate.set_stroke(opacity=0.8), hd.anz_r.animate.scale(1.3), run_time=self.rt(0.5, 3))
        flimmern(ring, 0.35, 0.8, 1.2, stroke=True)
        puls(hd.anz_r, 0.08, 1.2)
        # ganze Hitze / gar keine
        self.bis_wort(3, "Hitze")
        hw = heisswellen(tp.m + P(0, 1.35), 1.0)
        heiss = badge("heiß", ORANGE, NAVY, 30).move_to(tp.m + P(0, 2.55))
        self.add(hw)
        self.play(FadeIn(heiss, scale=1.3), run_time=self.rt(0.4, 3, wort="Katze"))
        puls(heiss, 0.04, 0.9)
        self.bis_wort(3, "keine")
        kalt = badge("kalt", CYAN, NAVY, 30).move_to(kz.m + P(0.2, 1.65))
        self.play(FadeIn(kalt, scale=1.3), run_time=self.rt(0.4, 4))
        puls(kalt, 0.04, 0.9, 0.5)
        self.rhetorische_frage(4)
        self.ende()


# --- Szene 2: Intro -----------------------------------------------------------------------------------------
class Szene02(WattScene):
    def construct(self):
        logo = self.logo_intro(k_weiter=1)
        self.bis(1)
        self.play(logo.animate.scale(0.3).move_to([0, 2.85, 0]), run_time=self.rt(0.8, 1, 0.3), rate_func=smooth)
        self.bis_wort(1, "Induktion")
        titel = T("Induktion", 92, GELB, HEAVY).move_to([0, 1.1, 0])
        self.play(Write(titel), run_time=self.rt(0.8, 2))
        schweben(titel, 0.035, 0.45)
        # Magnetfeld -> Strom, ohne Beruehrung
        self.bis_wort(2, "Magnetfeld")
        mg = magnet([-3.6, -1.2, 0], 1.6, 0.5, 1.0)
        fl = feldlinien(mg, 0.9)
        self.play(FadeIn(mg, shift=RIGHT * 0.3), run_time=0.4)
        self.add(fl)
        schweben(mg, 0.04, 0.5)
        self.bis_wort(2, "Strom")
        sp = spule([1.2, -1.2, 0], n=7, b=2.6, h=1.1)
        fluss = Fluss([sp.links, sp.links + DOWN * 0.5, sp.rechts + DOWN * 0.5, sp.rechts], n=8, tempo=1.0, farbe=GELB, radius=0.05, rand=0.1)
        self.play(FadeIn(sp, shift=LEFT * 0.3), run_time=self.rt(0.4, 2, wort="ohne"))
        self.add(fluss)
        self.bis_wort(2, "ohne")
        luft = VGroup(doppelpfeil([-2.6, -1.2, 0], [-0.4, -1.2, 0], CYAN, 4, 0.2), T("berührt nichts", 26, CYAN, BOLD).move_to([-1.5, -0.65, 0]))
        self.play(FadeIn(luft), run_time=self.rt(0.4, 3))
        # Versprechen: Topf heizt, Platte heiss?
        self.bis_wort(3, "Topf")
        tp = topf([4.9, -1.5, 0], 0.75, an=1.0)
        self.play(FadeIn(tp, shift=UP * 0.2), run_time=self.rt(0.5, 3, wort="Platte"))
        schweben(tp, 0.03, 0.4)
        self.bis_wort(3, "Platte")
        warn = warnschild([4.9, -2.9, 0], 0.55)
        self.play(FadeIn(warn, scale=0.6), run_time=self.rt(0.4, 4))
        wackeln(warn, 0.08, 1.3)
        self.ende()


# --- Szene 3: Magnet und Spule, Dynamo, Faraday ----------------------------------------------------------------
class Szene03(WattScene):
    def construct(self):
        self.kapitel("Magnet und Spule", run_time=self.rt(0.5, 1))
        ant = ValueTracker(0.0)
        sp = spule([-1.2, 0.4, 0], n=9, b=3.6, h=1.4)
        vm = voltmeter_mitte([4.3, 0.1, 0], ant, 0.95, plus_links=True)
        # + links, − rechts: rote Leitung innen (flach), graue aussen (tief), keine Kreuzung, Klemmen von der Seite
        l1 = CubicBezier(sp.rechts, sp.rechts + DOWN * 1.3, vm.klemme_p + DOWN * 0.6 + LEFT * 0.9, vm.klemme_p, stroke_color=ROT_HELL, stroke_width=5)
        l2 = CubicBezier(sp.links, sp.links + DOWN * 2.4, vm.klemme_m + DOWN * 0.7 + RIGHT * 1.1, vm.klemme_m, stroke_color=GRAU, stroke_width=5)
        mg = magnet([-5.4, 0.4, 0], 1.7, 0.55, 1.0)
        fst = ValueTracker(0.8)
        fl = feldlinien(mg, fst.get_value)
        # drei Dinge
        self.bis_wort(1, "Spule")
        self.play(FadeIn(sp, shift=UP * 0.2), run_time=self.rt(0.5, 1, wort="Voltmeter"))
        self.bis_wort(1, "Voltmeter")
        self.play(FadeIn(vm, shift=UP * 0.2), Create(l1), Create(l2), run_time=self.rt(0.6, 1, wort="Magneten"))
        self.bis_wort(1, "Magneten")
        self.play(FadeIn(mg, shift=RIGHT * 0.3), run_time=self.rt(0.5, 2))
        self.add(fl)
        # still in der Spule: 0 V
        self.bis(2)
        self.play(mg.animate.move_to(sp.m), run_time=self.rt(0.7, 2, wort="still"), rate_func=smooth)
        fst.add_updater(lambda m, dt: m.set_value(0.75 + 0.25 * np.sin(TAU * 0.6 * uhr())))   # Feld atmet leicht (kein Standbild)
        t_ruhe = self.jetzt()
        schweben(mg, 0.06, 0.4)   # Magnet schwebt leicht, Feldlinien folgen (Detektor: Zeiger allein ist zu klein)
        self.add(fst, ant)   # Tracker-Updater laufen nur, wenn die Tracker in der Szene sind
        ant.add_updater(lambda m, dt: m.set_value(0.3 * np.exp(-0.15 * (uhr() - t_ruhe)) * np.sin(TAU * 1.0 * (uhr() - t_ruhe))))   # Zeiger pendelt sich auf 0 ein
        self.bis_wort(2, "null")
        ant.clear_updaters()
        self.play(ant.animate.set_value(0.0), run_time=0.3)
        nullv = badge("0 V", WEISS, NAVY, 30).move_to(vm.kreis.get_top() + UP * 0.45)
        self.play(FadeIn(nullv, scale=1.2), run_time=self.rt(0.4, 3))
        puls(nullv, 0.08, 0.8)
        schweben(nullv, 0.06, 0.5)
        # egal wie stark
        self.bis_wort(3, "stark")
        fst.clear_updaters()
        self.play(fst.animate.set_value(1.0), mg.animate.scale(1.12), run_time=self.rt(0.5, 4, rand=0.7), rate_func=there_and_back)
        self.bis(4, -0.04)
        for b_ in mg.get_family():
            b_.clear_updaters()
        self.play(FadeOut(nullv), mg.animate.move_to([-5.0, 0.4, 0]), run_time=0.45, rate_func=smooth)
        # hinein: Zeiger nach rechts
        self.bis_wort(4, "hinein")
        self.play(mg.animate.move_to(sp.m + LEFT * 0.4), ant.animate(rate_func=there_and_back).set_value(0.7), run_time=self.rt(1.0, 4, wort="rechts"), rate_func=smooth)
        rechts = badge("Zeiger rechts", GELB, NAVY, 24).move_to(vm.kreis.get_top() + UP * 0.45)
        self.play(FadeIn(rechts, shift=UP * 0.1), run_time=self.rt(0.3, 5))
        # heraus: links
        self.bis_wort(5, "heraus")
        self.play(mg.animate.move_to([-5.0, 0.4, 0]), ant.animate(rate_func=there_and_back).set_value(-0.7), run_time=self.rt(1.0, 5, wort="links"), rate_func=smooth)
        links = badge("Zeiger links", GELB, NAVY, 24).move_to(vm.kreis.get_top() + UP * 0.45)
        self.play(ReplacementTransform(rechts, links), run_time=self.rt(0.3, 6))
        # schneller: weiter
        self.bis_wort(6, "schneller")
        self.play(mg.animate.move_to(sp.m + LEFT * 0.4), ant.animate(rate_func=there_and_back).set_value(1.0), run_time=0.45, rate_func=smooth)
        self.play(mg.animate.move_to([-5.0, 0.4, 0]), ant.animate(rate_func=there_and_back).set_value(-1.0), run_time=0.45, rate_func=smooth)
        weiter = badge("schneller → weiter", GELB, NAVY, 24).move_to(vm.kreis.get_top() + UP * 0.45)
        self.play(ReplacementTransform(links, weiter), run_time=self.rt(0.3, 7))
        # Das ist Induktion
        self.bis(7)
        ind = badge("Induktion", GELB, NAVY, 40).move_to([-1.2, 2.7, 0])
        self.play(FadeIn(ind, scale=1.3), run_time=self.rt(0.5, 8))
        puls(ind, 0.04, 0.9)
        self.bis_wort(8, "ändert")
        satz = MT('Magnetfeld <span foreground="#FFC400">ändert sich</span>  →  Spannung in der Spule', 30, WEISS, BOLD).move_to([0.2, -2.3, 0])
        self.play(FadeIn(satz, shift=UP * 0.2), run_time=self.rt(0.6, 9))
        self.bis_wort(9, "Änderung")
        merk = MT('nicht das Feld, seine <span foreground="#FFC400">Änderung</span>', 28, CYAN, BOLD).move_to([0.2, -3.0, 0])
        self.play(FadeIn(merk, shift=UP * 0.15), run_time=self.rt(0.5, 10))
        # Dynamo
        self.bis(10)
        alles_weg(self, self.rt(0.5, 10, 0.6))
        self.kapitel("Magnet und Spule")
        w = ValueTracker(0.0)
        dy = dynamo([-1.8, -0.6, 0], w, 1.0)
        self.add(dy)
        self.play(FadeIn(dy), run_time=self.rt(0.5, 11))
        dy.v = 0.0

        def dreh(m, dt):
            w.increment_value(-m.v * dt)
            m.gluehen.set_fill(opacity=min(0.6, 0.2 * m.v))
            m.lampe.set_fill(GELB if m.v > 0.3 else NAVY2, opacity=1)
        dy.add_updater(dreh)
        schweben(dy, 0.025, 0.4)
        self.bis_wort(11, "aus")
        aus = badge("steht: Licht aus", GRAU, WEISS, 26).move_to([3.3, 1.2, 0])
        self.play(FadeIn(aus, shift=UP * 0.1), run_time=self.rt(0.4, 12))
        # faehrst du
        self.bis_wort(12, "Fährst")
        dy.v = 1.6
        self.bis_wort(12, "leuchtet")
        an = badge("fährt: Licht an", GELB, NAVY, 26).move_to([3.3, 1.2, 0])
        self.play(ReplacementTransform(aus, an), run_time=self.rt(0.4, 13))
        self.bis_wort(13, "schneller")
        dy.v = 3.2
        self.bis_wort(13, "heller")
        heller = badge("schneller: heller", GELB, NAVY, 26).move_to([3.3, 1.2, 0])
        self.play(ReplacementTransform(an, heller), run_time=self.rt(0.4, 14))
        # Faraday
        self.bis_wort(14, "Faraday")
        fa = karte(VGroup(T("Michael Faraday", 32, WEISS, BOLD), T("1831", 44, GELB, HEAVY)).arrange(DOWN, buff=0.12), GELB).move_to([3.3, -1.3, 0])
        self.play(FadeIn(fa, shift=UP * 0.2), run_time=self.rt(0.6, 15))
        schweben(fa, 0.03, 0.45)
        self.ende()


def formel_induktion(mitte, size=60, minus=False, farbe=CYAN):
    """U = (−)N · ΔΦ / Δt als Bruch. g.teile: dict U, N, dPhi, dt, minus."""
    m = np.array(mitte, dtype=float)
    u = T("U", size, farbe, HEAVY)
    gl = T("=", size, WEISS, BOLD)
    mi = T("−", size, ROT_HELL, HEAVY) if minus else None
    n = T("N", size, GELB, HEAVY)
    pkt = T("·", size, WEISS, BOLD)
    dphi = T("ΔΦ", size, CYAN, HEAVY)
    dt = T("Δt", size, WEISS, HEAVY)
    bruchstrich = Line(LEFT * 0.6, RIGHT * 0.6, stroke_color=WEISS, stroke_width=4).scale_to_fit_width(max(dphi.width, dt.width) + 0.3)
    bruch = VGroup(dphi, bruchstrich, dt).arrange(DOWN, buff=0.12)
    teile = [u, gl] + ([mi] if minus else []) + [n, pkt, bruch]
    g = VGroup(*teile).arrange(RIGHT, buff=0.25).move_to(m)
    g.teile = dict(U=u, N=n, dPhi=dphi, dt=dt, minus=mi)
    return g


# --- Szene 4: Induktionsgesetz ---------------------------------------------------------------------------------
class Szene04(WattScene):
    def construct(self):
        self.kapitel("Induktionsgesetz", run_time=self.rt(0.5, 1))
        sp = spule([-3.6, 0.6, 0], n=8, b=3.2, h=1.3)
        mg = magnet([-6.4, 0.6, 0], 1.5, 0.5, 0.9)
        fst = ValueTracker(0.9)
        fl = feldlinien(mg, fst.get_value)
        self.play(FadeIn(sp, shift=UP * 0.2), run_time=self.rt(0.5, 1))
        schweben(sp, 0.03, 0.4)
        self.bis_wort(1, "Fluss")
        self.play(FadeIn(mg, shift=RIGHT * 0.2), run_time=0.3)
        self.add(fl)
        self.play(mg.animate.move_to(sp.m + LEFT * 1.0), run_time=self.rt(0.7, 2), rate_func=smooth)
        # Phi
        self.bis_wort(2, "Phi")
        phi = badge("magnetischer Fluss Φ", CYAN, NAVY, 30).move_to([-3.6, 2.5, 0])
        self.play(FadeIn(phi, scale=1.2), run_time=self.rt(0.5, 2, wort="durch"))
        puls(phi, 0.03, 0.9)
        self.bis_wort(2, "durch")
        durch = VGroup(*[pfeil(sp.m + P(-2.3, y), sp.m + P(2.3, y), CYAN, 4, 0.2) for y in (-0.35, 0, 0.35)])
        for i, d in enumerate(durch):
            d.set_stroke(opacity=0.8)
        self.play(*[GrowArrow(d) for d in durch], run_time=self.rt(0.6, 3))
        # Weber
        self.bis_wort(3, "Weber")
        wb = badge("[Φ] = Wb (Weber)", WEISS, NAVY, 26).move_to([-3.6, -1.1, 0])
        self.play(FadeIn(wb, shift=UP * 0.1), run_time=self.rt(0.4, 4))
        # Formel
        self.bis(4)
        f = formel_induktion([3.2, 1.4, 0], 66)
        self.play(FadeIn(f, shift=UP * 0.2), run_time=self.rt(0.7, 5))
        self.bis_wort(5, "Uh")
        self.play(Indicate(f.teile["U"], color=CYAN, scale_factor=1.3), run_time=self.rt(0.5, 5, wort="Enn"))
        self.bis_wort(5, "Enn")
        self.play(Indicate(f.teile["N"], color=GELB, scale_factor=1.3), run_time=self.rt(0.5, 5, wort="Delta Phi"))
        self.bis_wort(5, "Delta Phi")
        self.play(Indicate(f.teile["dPhi"], color=CYAN, scale_factor=1.3), run_time=self.rt(0.5, 5, wort="Delta t"))
        self.bis_wort(5, "Delta t")
        self.play(Indicate(f.teile["dt"], color=WEISS, scale_factor=1.3), run_time=self.rt(0.5, 6))
        # Legende
        zeilen = [MT('<span foreground="#FFC400">N</span>  Windungszahl', 30, WEISS, BOLD),
                  MT('<span foreground="#22D3EE">ΔΦ</span>  Flussänderung in Wb', 30, WEISS, BOLD),
                  MT('Δt  Zeit der Änderung in s', 30, WEISS, BOLD)]
        leg = VGroup(*zeilen).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([3.2, -0.6, 0])
        for i, w in enumerate(("Windungszahl", "Änderung", "Zeit")):
            self.bis_wort(6, w)
            self.play(FadeIn(leg[i], shift=RIGHT * 0.2), run_time=self.rt(0.4, 6, wort=("Änderung", "Zeit", None)[i]) if i < 2 else self.rt(0.4, 7))
        # 1 Wb/s = 1 V
        self.bis_wort(7, "Weber")
        einh = ergebnis("1 Wb/s = 1 V", 40).move_to([3.2, -2.4, 0])
        self.play(FadeIn(einh, scale=1.2), run_time=self.rt(0.5, 8))
        puls(einh, 0.03, 0.9)
        # dreierlei
        self.bis(8)
        self.play(FadeOut(leg), FadeOut(wb), FadeOut(durch), run_time=self.rt(0.4, 9))
        drei = [MT('mehr <span foreground="#FFC400">N</span>  →  mehr U', 32, WEISS, BOLD),
                MT('größeres <span foreground="#22D3EE">ΔΦ</span>  →  mehr U', 32, WEISS, BOLD),
                MT('kürzeres Δt  →  mehr U', 32, WEISS, BOLD)]
        dg = VGroup(*drei).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([3.2, -0.6, 0])
        for i in range(3):
            self.bis(9 + i)
            self.play(FadeIn(dg[i], shift=RIGHT * 0.25), run_time=self.rt(0.5, 10 + i))
            schweben(dg[i], 0.02, 0.45, 0.3 * i)
        # Magnet liegen bleibt
        self.bis(12)
        self.play(mg.animate.move_to(sp.m), run_time=self.rt(0.8, 13), rate_func=smooth)
        self.play(fst.animate.set_value(1.0), run_time=0.3)
        schleier, fz = self.rhetorische_frage(13, wort="passiert")
        # Nichts
        self.bis(14)
        alle_updater_weg(fz)
        self.play(FadeOut(schleier), FadeOut(fz), run_time=0.4)
        self.remove(schleier, fz)
        nix = badge("nichts", GRAU, WEISS, 36).move_to([-3.6, -1.1, 0])
        self.play(FadeIn(nix, scale=1.3), run_time=self.rt(0.4, 15))
        self.bis_wort(15, "ändert")
        gross = badge("Φ groß, ΔΦ = 0", CYAN, NAVY, 30).move_to([-3.6, -1.1, 0])
        self.play(FadeOut(nix), FadeIn(gross, scale=1.2), run_time=self.rt(0.4, 16))
        self.bis_wort(16, "Spannung")
        null = ergebnis("ΔΦ = 0  →  U = 0", 40).move_to([3.2, -2.4, 0])
        alle_updater_weg(einh)
        self.play(FadeOut(einh, shift=DOWN * 0.2), FadeIn(null, shift=UP * 0.2), run_time=self.rt(0.5, 17))
        puls(null, 0.03, 0.9)
        self.ende()


# --- Szene 5: Lenz, Kupferrohr, Wirbelstrombremse -------------------------------------------------------------
class Szene05(WattScene):
    def construct(self):
        self.kapitel("Regel von Lenz", run_time=self.rt(0.5, 1))
        f = formel_induktion([-3.2, 1.6, 0], 60, minus=True)
        self.play(FadeIn(f, shift=UP * 0.2), run_time=self.rt(0.6, 1))
        schweben(f, 0.03, 0.45)
        self.bis_wort(1, "Minus")
        self.play(Indicate(f.teile["minus"], color=ROT_HELL, scale_factor=1.6), run_time=self.rt(0.6, 2))
        kreis = Circle(0.45, stroke_color=ROT_HELL, stroke_width=4).move_to(f.teile["minus"])
        self.play(Create(kreis), run_time=0.3)
        schweben(kreis, 0.03, 0.45)
        self.bis(2)
        lenz = karte(MT('Der induzierte Strom wirkt seiner\n<span foreground="#FFC400">Ursache entgegen</span>.', 30, WEISS, BOLD), GELB).move_to([-3.2, -0.6, 0])
        self.play(FadeIn(lenz, shift=UP * 0.2), run_time=self.rt(0.6, 3))
        schweben(lenz, 0.03, 0.45)
        self.bis_wort(3, "Lenz")
        lb = badge("Regel von Lenz", GELB, NAVY, 30).move_to([-3.2, -2.2, 0])
        self.play(FadeIn(lb, scale=1.2), run_time=self.rt(0.4, 4))
        puls(lb, 0.03, 0.9)
        # Kupferrohr
        self.bis_wort(4, "Kupferrohr")
        rohr = kupferrohr([3.6, -0.1, 0], 5.6, 1.0)
        self.play(FadeIn(rohr, shift=UP * 0.2), run_time=self.rt(0.5, 5))
        cu = badge("Kupferrohr", KUPFER, NAVY, 24).move_to([5.2, 2.6, 0])
        self.play(FadeIn(cu), run_time=0.3)
        self.bis_wort(5, "hineinfallen")
        mg = magnet([3.6, 3.3, 0], 1.0, 0.5, 1.0).rotate(-PI / 2)
        self.play(FadeIn(mg, shift=DOWN * 0.2), run_time=0.3)
        y0, y1 = 3.3, -2.5
        t0 = self.jetzt()
        t_ende = self.t_satz(8) - 0.4
        tempo = (y0 - y1) / max(2.0, t_ende - t0)

        def fall(m, dt):
            if m.get_center()[1] > y1:
                m.shift(DOWN * tempo * dt)
        mg.add_updater(fall)
        self.bis_wort(5, "Zeitlupe")
        zl = badge("wie in Zeitlupe", GELB, NAVY, 24).move_to([1.3, 2.6, 0])
        self.play(FadeIn(zl, shift=UP * 0.1), run_time=self.rt(0.4, 6))
        self.bis_wort(6, "berührt")
        nb = badge("berührt nichts", WEISS, NAVY, 24).move_to([1.3, 1.9, 0])
        self.play(FadeIn(nb, shift=UP * 0.1), run_time=self.rt(0.4, 7))
        # Stroeme im Rohr + Gegenfeld
        self.bis_wort(7, "Ströme")
        wi = wirbel(mg.get_center, 1.1, 0.3, 0.55, GELB, 10, 1.3)
        self.add(wi)
        self.play(FadeIn(wi), run_time=0.3)
        self.bis_wort(7, "bremst")
        brems = always_redraw(lambda: pfeil(mg.get_center() + P(0.95, -0.9), mg.get_center() + P(0.95, 0.1), ROT_HELL, 6, 0.25))
        self.add(brems)
        bb = badge("Gegenfeld bremst", ROT_HELL, WEISS, 24).move_to([1.3, 1.2, 0])
        self.play(FadeIn(bb, shift=UP * 0.1), run_time=self.rt(0.4, 8))
        # Spule wehrt sich / haelt fest
        self.bis(8)
        self.play(FadeOut(lenz), FadeOut(f), FadeOut(kreis), run_time=0.4)
        sp = spule([-2.9, 0.9, 0], n=7, b=2.6, h=1.1)
        m2 = magnet([-5.6, 0.9, 0], 1.3, 0.45, 0.9)
        self.play(FadeIn(sp), FadeIn(m2), run_time=self.rt(0.4, 8, wort="wehrt"))
        self.play(m2.animate.move_to(sp.m + LEFT * 1.1), run_time=self.rt(0.8, 8, wort="wehrt"), rate_func=smooth)
        self.bis_wort(8, "wehrt")
        gegen = pfeil(sp.m + LEFT * 2.6, sp.m + LEFT * 3.5, ROT_HELL, 6, 0.25)
        wehrt = badge("Spule wehrt sich", ROT_HELL, WEISS, 24).move_to([-2.9, -0.6, 0])
        self.play(GrowArrow(gegen), FadeIn(wehrt, shift=UP * 0.1), run_time=self.rt(0.4, 9))
        self.bis_wort(9, "heraus")
        self.play(m2.animate.move_to([-5.6, 0.9, 0]), run_time=self.rt(0.7, 9, wort="fest"), rate_func=smooth)
        self.bis_wort(9, "fest")
        hin = pfeil([-4.6, 0.9, 0], [-3.8, 0.9, 0], ROT_HELL, 6, 0.25)
        haelt = badge("Spule hält fest", ROT_HELL, WEISS, 24).move_to([-2.9, -0.6, 0])
        self.play(ReplacementTransform(gegen, hin), ReplacementTransform(wehrt, haelt), run_time=self.rt(0.4, 10))
        # Zug
        self.bis(10)
        alles_weg(self, self.rt(0.5, 10, 0.5))
        self.kapitel("Regel von Lenz")
        schiene = Line([-7.5, -1.9, 0], [7.5, -1.9, 0], stroke_color=METALL_D, stroke_width=8)
        schwellen = VGroup(*[Rectangle(width=0.25, height=0.5, stroke_width=0, fill_color="#3A4A5C", fill_opacity=1).move_to([x, -2.25, 0])
                             for x in np.arange(-7.2, 7.4, 0.9)])
        z = zug([-4.2, -1.6, 0], 0.95)
        self.add(schwellen, schiene, z)
        z.v = 4.0

        def fahrt(m, dt):
            m.shift(RIGHT * m.v * dt)
            m.v = max(0.0, m.v - 1.6 * dt)
        z.add_updater(fahrt)
        self.bis_wort(10, "Lastwagen")
        lkw = badge("auch Lastwagen (Retarder)", WEISS, NAVY, 24).move_to([-4.0, 1.8, 0])
        self.play(FadeIn(lkw, shift=UP * 0.1), run_time=self.rt(0.4, 10, wort="Wirbelstrombremse"))
        self.bis_wort(10, "Wirbelstrombremse")
        wsb = badge("Wirbelstrombremse", ROT_HELL, WEISS, 32).move_to([2.6, 1.8, 0])
        self.play(FadeIn(wsb, scale=1.2), run_time=self.rt(0.4, 11))
        puls(wsb, 0.03, 0.9)
        self.bis_wort(11, "Metallteil")
        feld = always_redraw(lambda: VGroup(*[ArcBetweenPoints(z.bremse.get_center() + P(x, -0.15), z.bremse.get_center() + P(x, -0.4), angle=0,
                                                              stroke_color=CYAN, stroke_width=3) for x in (-1.2, -0.6, 0, 0.6, 1.2)]))
        self.add(feld)
        self.bis_wort(11, "bremsen")
        wi2 = wirbel(lambda: z.bremse.get_center() + P(0, -0.5), 1.4, 0.18, 0.1, GELB, 12, 1.2)
        self.add(wi2)
        self.bis_wort(11, "Reibung")
        ohne = badge("ohne Reibung · ohne Verschleiß", GELB, NAVY, 28).move_to([2.6, 0.9, 0])
        self.play(FadeIn(ohne, shift=UP * 0.1), run_time=self.rt(0.5, 12))
        self.ende()


# --- Szene 6: Induktionsherd im Schnitt ------------------------------------------------------------------------
class Szene06(WattScene):
    def construct(self):
        self.kapitel("Der Induktionsherd", run_time=self.rt(0.5, 1))
        hs = herdschnitt([0, -1.6, 0], 1.0, b=8.0)
        self.play(FadeIn(hs.glas), FadeIn(hs[0]), FadeIn(hs[1]), run_time=self.rt(0.6, 1))
        self.bis_wort(1, "Glasplatte")
        glas_b = badge("Glasplatte", WEISS, NAVY, 22).move_to([-5.2, -1.2, 0])
        self.play(FadeIn(glas_b), run_time=0.3)
        self.bis_wort(1, "Spule")
        self.play(FadeIn(hs.spule, shift=UP * 0.1), run_time=self.rt(0.5, 2))
        sp_b = badge("flache Spule", KUPFER, NAVY, 22).move_to([-5.2, -2.0, 0])
        self.play(FadeIn(sp_b), run_time=0.3)
        # Wechselstrom: Markierungen wechseln, Feldlinien kippen
        self.bis_wort(2, "Wechselstrom")
        ph = ValueTracker(0.0)

        def marken():
            g = VGroup()
            vz = 1 if np.sin(ph.get_value()) >= 0 else -1
            for c in hs.spule:
                if c._seite * vz > 0:
                    g.add(Dot(c.get_center(), 0.05, color=WEISS))
                else:
                    g.add(kreuz(c.get_center(), 0.07, WEISS, 3))
            return g
        mk = always_redraw(marken)
        self.add(mk)

        def feld():
            g = VGroup()
            a = np.sin(ph.get_value())
            for i, r in enumerate((0.9, 1.5, 2.1)):
                arc = Arc(radius=r, start_angle=0, angle=PI, arc_center=hs.m + P(0, -0.3), stroke_color=CYAN, stroke_width=3,
                          stroke_opacity=0.25 + 0.55 * abs(a))
                g.add(arc)
                sp = arc.point_from_proportion(0.5)
                g.add(Triangle(stroke_width=0, fill_color=CYAN, fill_opacity=0.25 + 0.55 * abs(a)).scale(0.12).rotate(PI if a < 0 else 0).move_to(sp))
            return g
        fl = always_redraw(feld)
        self.add(fl)
        ph.add_updater(lambda m, dt: m.increment_value(dt * 2 * PI * 1.5))
        self.add(ph)
        self.bis_wort(2, "Kilohertz")
        khz = badge("20–50 kHz", CYAN, NAVY, 30).move_to([-5.2, 1.2, 0])
        self.play(FadeIn(khz, scale=1.2), run_time=self.rt(0.4, 2, wort="zehntausende"))
        langsam = T("(hier stark verlangsamt)", 20, GRAU, NORMAL).move_to([-5.2, -0.25, 0])   # unter dem Badge «Wechselfeld» (Mediaplan 2.12.)
        self.add(langsam)
        self.bis_wort(2, "umdreht")
        wf = badge("Wechselfeld", CYAN, NAVY, 26).move_to([-5.2, 0.3, 0])
        self.play(FadeIn(wf, shift=UP * 0.1), run_time=self.rt(0.4, 3))
        schweben(wf, 0.05, 0.5)
        # Topf drauf
        self.bis_wort(3, "Topf")
        an = ValueTracker(0.0)
        tp = topf_schnitt([0, hs.y_glas, 0], 1.0, an=an.get_value)
        self.play(FadeIn(tp, shift=DOWN * 0.4), run_time=self.rt(0.6, 3, wort="Topfboden"))
        self.bis_wort(3, "Topfboden")
        bodb = badge("Topfboden (Stahl)", METALL, NAVY, 22).move_to([4.6, hs.y_glas + 0.13, 0])
        self.play(FadeIn(bodb, shift=LEFT * 0.1), aufleuchten(tp.boden, GELB, 6), run_time=self.rt(0.5, 4))
        puls(bodb, 0.06, 0.8)
        schweben(bodb, 0.05, 0.5)
        # Stroeme im Boden
        self.bis_wort(5, "Ströme")
        wi = wirbel(lambda: tp.m + P(0, tp.bd / 2), 1.6, 0.14, 0.0, GELB, 14, 1.4)
        wi2 = wirbel(lambda: tp.m + P(0, tp.bd / 2), 2.6, 0.18, 0.0, GELB, 18, 1.1)
        self.add(wi, wi2)
        self.play(FadeIn(wi), FadeIn(wi2), run_time=self.rt(0.4, 6))
        self.bis_wort(6, "Wirbelströme")
        ws = badge("Wirbelströme", GELB, NAVY, 30).move_to([4.6, 1.3, 0])
        self.play(FadeIn(ws, scale=1.2), run_time=self.rt(0.4, 6, wort="Widerstand"))
        puls(ws, 0.03, 0.9)
        self.bis_wort(6, "Widerstand")
        waerme = MT('Strom · Widerstand →\n<span foreground="#FF8A3D">Wärme</span>', 24, WEISS, BOLD).move_to([5.0, 0.45, 0])   # zweizeilig: rechts vom Topf, im Bild (Mediaplan 2.12.: «Wärm» abgeschnitten)
        self.play(FadeIn(waerme, shift=UP * 0.1), run_time=self.rt(0.5, 7))
        # Topf heizt von innen
        self.bis_wort(7, "heizt")
        self.play(tp.boden.animate.set_fill(GLUT), run_time=self.rt(0.8, 7, wort="kocht"))
        flimmern(tp.boden, 0.75, 1.0, 1.3, stroke=False, fill=True)
        self.bis_wort(7, "kocht")
        self.play(an.animate.set_value(1.0), run_time=self.rt(0.8, 8))
        innen = badge("heizt von innen", ORANGE, NAVY, 26).move_to([4.6, -0.3, 0])
        self.play(FadeIn(innen, shift=UP * 0.1), run_time=0.3)
        # Brummen
        self.bis_wort(8, "Brummen")
        noten = VGroup(*[T("♪", 34, GELB, BOLD).move_to(tp.m + P(-2.3 + 0.0 * i, 0.3 + 0.5 * i)) for i in range(3)])
        for i, n in enumerate(noten):
            schweben(n, 0.08, 0.7, 0.4 * i)
        self.play(FadeIn(noten, shift=UP * 0.2), run_time=self.rt(0.5, 8, wort="mitschwingen"))
        self.bis_wort(8, "mitschwingen")
        wackeln(tp.boden, 0.012, 2.5)
        self.bis(9, -0.02)
        self.play(FadeOut(noten), run_time=0.3)
        # Glas: keine Stroeme, nur Kontaktwaerme
        self.bis_wort(9, "Glasplatte")
        self.play(FadeOut(ws), FadeOut(waerme), FadeOut(innen), FadeOut(bodb), run_time=0.3)
        kg = badge("Glas: keine Ströme", CYAN, NAVY, 26).move_to([4.6, 1.3, 0])
        self.play(FadeIn(kg, scale=1.2), aufleuchten(hs.glas, CYAN, 6), run_time=self.rt(0.5, 10))
        self.bis_wort(10, "berührt")
        kontakt = Rectangle(width=tp.w, height=0.16, stroke_width=0, fill_color=ORANGE, fill_opacity=0.0).move_to(hs.glas.get_center())
        self.add(kontakt)
        self.play(kontakt.animate.set_fill(opacity=0.75), run_time=0.4)
        wk = badge("nur warm vom Topf", ORANGE, NAVY, 22).move_to([4.6, 0.5, 0])
        self.play(FadeIn(wk, shift=UP * 0.1), run_time=self.rt(0.4, 11))
        # Katze
        self.bis_wort(11, "Fell")
        kz = katze([5.3, hs.y_glas + 0.42, 0], 0.55, blick=-1)
        self.play(FadeOut(kg), FadeOut(wk), FadeIn(kz, shift=DOWN * 0.2), run_time=self.rt(0.4, 11, wort="nichts"))
        puls(kz.koerper, 0.012, 0.35)
        self.bis_wort(11, "nichts")
        kf = badge("Fell: keine Ströme", CYAN, NAVY, 24).move_to([4.6, 1.5, 0])
        self.play(FadeIn(kf, scale=1.2), run_time=self.rt(0.4, 12))
        # Topferkennung
        self.bis(12)
        self.play(FadeOut(kf), FadeOut(kz), run_time=0.3)
        self.bis_wort(13, "prüft")
        frage = T("?", 60, GELB, HEAVY).move_to([0, 1.9, 0])
        self.play(FadeIn(frage, scale=0.5), run_time=0.3)
        wackeln(frage, 0.1, 1.2)
        self.bis_wort(14, "Fehlt")
        alle_updater_weg(tp)
        self.play(tp.animate.shift(UP * 2.3 + RIGHT * 2.5), FadeOut(wi), FadeOut(wi2), FadeOut(kontakt), run_time=self.rt(0.7, 14, wort="Leistung"), rate_func=smooth)
        self.remove(wi, wi2)
        self.bis_wort(14, "Leistung")
        ph.clear_updaters()
        self.play(ph.animate.set_value(0.0), run_time=0.3)
        ohne = badge("ohne Topf: keine Leistung", WEISS, NAVY, 22).move_to([-4.4, 0.3, 0])
        self.play(ReplacementTransform(wf, ohne), FadeOut(frage), run_time=self.rt(0.4, 14, wort="blinkt"))
        self.bis_wort(14, "blinkt")
        anz = badge("Anzeige blinkt", ROT_HELL, WEISS, 24).move_to([-5.2, -0.5, 0])
        self.play(FadeIn(anz), run_time=0.3)
        flimmern(anz, 0.3, 1.0, 1.5, stroke=False, fill=True)
        # Magnet-Test
        self.bis_wort(15, "Magnet")
        self.play(FadeOut(anz), run_time=0.3)
        mg = magnet(tp.m + P(-0.3, -0.9), 0.9, 0.3, 0.9)
        self.play(FadeIn(mg, shift=UP * 0.2), run_time=0.3)
        self.bis_wort(16, "hängen")
        self.play(mg.animate.move_to(tp.m + P(-0.3, -0.16)), run_time=self.rt(0.5, 16, wort="taugt"), rate_func=rush_into)
        self.bis_wort(16, "taugt")
        hk = haken(tp.m + P(2.3, -0.3), 0.45, GRUEN, 8)
        tb = badge("Magnet hält → geeignet", GRUEN, NAVY, 26).move_to([2.5, hs.y_glas + 0.6, 0])
        self.play(Create(hk), FadeIn(tb, shift=UP * 0.1), run_time=self.rt(0.5, 17))
        self.ende()


# --- Szene 7: Pruefungsaufgabe --------------------------------------------------------------------------------
class Szene07(WattScene):
    def construct(self):
        jetzt = badge("Jetzt du!", GELB, NAVY, 40).move_to([4.9, 3.35, 0])
        self.kapitel("Prüfungsaufgabe", FadeIn(jetzt, scale=1.5), run_time=self.rt(0.5, 1))
        wackeln(jetzt, 0.05, 1.2)
        sp = spule([-3.4, 1.2, 0], n=10, b=3.6, h=1.3)
        self.bis_wort(1, "Spule")
        self.play(FadeIn(sp, shift=UP * 0.2), run_time=self.rt(0.5, 1, wort="fünfhundert"))
        self.bis_wort(1, "fünfhundert")
        b1 = badge("N = 500", GELB, NAVY, 30).move_to([-3.4, -0.3, 0])
        self.play(FadeIn(b1, scale=1.2), run_time=self.rt(0.4, 2))
        # Fluss steigt
        self.bis_wort(2, "zehn")
        b2 = badge("Δt = 10 ms", WEISS, NAVY, 30).move_to([-3.4, -1.1, 0])
        self.play(FadeIn(b2, scale=1.2), run_time=self.rt(0.4, 2, wort="null"))
        self.bis_wort(2, "null")
        b3 = badge("Φ: 0 → 2 mWb", CYAN, NAVY, 30).move_to([-3.4, -1.9, 0])
        self.play(FadeIn(b3, scale=1.2), run_time=self.rt(0.4, 3))
        schweben(VGroup(b1, b2, b3), 0.02, 0.5)
        durch = VGroup(*[pfeil(sp.m + P(-2.4, y), sp.m + P(2.4, y), CYAN, 4, 0.2).set_stroke(opacity=0.8) for y in (-0.35, 0, 0.35)])
        self.play(*[GrowArrow(d) for d in durch], run_time=self.rt(0.5, 3))
        # Frage
        self.bis_wort(3, "Spannung")
        fr = T("U = ?", 60, CYAN, HEAVY).move_to([2.8, 1.6, 0])
        self.play(FadeIn(fr, scale=1.2), run_time=self.rt(0.4, 4, rand=0.6))
        wackeln(fr, 0.04, 1.0)
        countdown(self, [2.8, -0.6, 0], self.t_satz(4))
        # Loesung
        self.bis(4)
        f = formel_induktion([2.8, 1.6, 0], 50)
        alle_updater_weg(fr)
        self.play(ReplacementTransform(fr, f), run_time=self.rt(0.6, 5))
        x = 2.8
        self.bis_wort(5, "Milliweber")
        l1 = MT('ΔΦ = 2 mWb', 30, WEISS, BOLD).move_to([x, 0.1, 0])
        self.play(FadeIn(l1, shift=UP * 0.15), run_time=self.rt(0.5, 6))
        self.bis_wort(6, "nullkomma")
        l1b = MT('ΔΦ = 2 mWb = <span foreground="#22D3EE">0,002 Wb</span>', 30, WEISS, BOLD).move_to([x, 0.1, 0])
        self.play(ReplacementTransform(l1, l1b), run_time=self.rt(0.5, 7))
        self.bis_wort(7, "Millisekunden")
        l2 = MT('Δt = 10 ms', 30, WEISS, BOLD).move_to([x, -0.6, 0])
        self.play(FadeIn(l2, shift=UP * 0.15), run_time=self.rt(0.5, 8))
        self.bis_wort(8, "nullkomma")
        l2b = MT('Δt = 10 ms = <span foreground="#F5F7FA">0,01 s</span>', 30, WEISS, BOLD).move_to([x, -0.6, 0])
        self.play(ReplacementTransform(l2, l2b), run_time=self.rt(0.5, 9))
        self.bis_wort(9, "durch")
        l3 = MT('0,002 Wb / 0,01 s', 30, WEISS, BOLD).move_to([x, -1.3, 0])
        self.play(FadeIn(l3, shift=UP * 0.15), run_time=self.rt(0.5, 9, wort="ergibt"))
        self.bis_wort(9, "ergibt")
        l3b = MT('0,002 Wb / 0,01 s = <span foreground="#22D3EE">0,2 Wb/s</span>', 30, WEISS, BOLD).move_to([x, -1.3, 0])
        self.play(ReplacementTransform(l3, l3b), run_time=self.rt(0.5, 10))
        self.bis_wort(10, "Volt")
        l4 = MT('= 0,2 V je Windung', 30, WEISS, BOLD).move_to([x, -2.0, 0])
        self.play(FadeIn(l4, shift=UP * 0.15), run_time=self.rt(0.5, 11))
        self.bis_wort(11, "hundert")
        erg = ergebnis("U = 500 · 0,2 V = 100 V", 40).move_to([x, -2.9, 0])
        self.play(FadeIn(erg, scale=1.2), run_time=self.rt(0.5, 12))
        puls(erg, 0.03, 0.9)
        self.ende()


# --- Szene 8: Fehler, Zusammenfassung, Aufloesung Katze, Abspann -----------------------------------------------
class Szene08(WattScene):
    def construct(self):
        self.kapitel("Typischer Fehler", run_time=self.rt(0.5, 1))
        self.bis(1)
        falsch = VGroup(T("U = N · Φ / Δt", 44, GRAU, HEAVY), kreuz(ORIGIN, 0.3, ROT_HELL, 7)).arrange(RIGHT, buff=0.4).move_to([0, 1.8, 0])
        self.play(FadeIn(falsch, shift=UP * 0.2), run_time=self.rt(0.5, 1, wort="Änderung"))
        self.bis_wort(1, "Änderung")
        richtig = VGroup(MT('U = N · <span foreground="#22D3EE">ΔΦ</span> / Δt', 44, WEISS, HEAVY), haken(ORIGIN, 0.35, GRUEN, 8)).arrange(RIGHT, buff=0.4).move_to([0, 0.6, 0])
        self.play(FadeIn(richtig, shift=UP * 0.2), run_time=self.rt(0.5, 2))
        schweben(richtig, 0.03, 0.45)
        self.bis_wort(2, "null")
        nullb = badge("Φ konstant  →  U = 0", CYAN, NAVY, 28).move_to([0, -0.5, 0])
        self.play(FadeIn(nullb, scale=1.2), run_time=self.rt(0.4, 3))
        puls(nullb, 0.03, 0.9)
        self.bis_wort(3, "Millisekunden")
        ms = VGroup(MT('10 ms  ≠  10 s', 36, WEISS, BOLD), badge("sonst 1000× zu klein", ROT_HELL, WEISS, 26)).arrange(RIGHT, buff=0.5).move_to([0, -1.9, 0])
        self.play(FadeIn(ms[0], shift=UP * 0.15), run_time=self.rt(0.4, 3, wort="tausendmal"))
        self.bis_wort(3, "tausendmal")
        self.play(FadeIn(ms[1], scale=1.2), run_time=self.rt(0.4, 4))
        # Zusammengefasst
        self.bis(4)
        alles_weg(self, self.rt(0.5, 4, 0.6))
        for h in hud_teile(self):
            self.remove(h)
        zk = T("Zusammengefasst", 44, WEISS, BOLD).move_to([0, 3.0, 0])
        self.play(FadeIn(zk, shift=DOWN * 0.2), run_time=self.rt(0.5, 5))
        schweben(zk, 0.02, 0.4)
        zeilen = [MT('<span foreground="#22D3EE">Änderung</span> des Magnetfelds → Spannung:  U = N · ΔΦ/Δt', 32, WEISS, BOLD),
                  MT('Induzierter Strom wirkt der <span foreground="#FFC400">Ursache entgegen</span> (Lenz)', 32, WEISS, BOLD),
                  MT('<span foreground="#FF8A3D">Wirbelströme</span> heizen Metall von innen', 32, WEISS, BOLD)]
        for i, (z, y, k) in enumerate(zip(zeilen, (1.5, 0.1, -1.3), (5, 7, 8))):
            z.move_to([0, y, 0])
            self.bis(k)
            self.play(FadeIn(z, shift=RIGHT * 0.3), run_time=self.rt(0.6, k + 1))
            schweben(z, 0.03, 0.45, 0.3 * i)
        # Katze erklaert
        self.bis(9)
        alles_weg(self, self.rt(0.5, 9, 0.5))
        hd = herd([0, -0.9, 0], 1.1)
        tp = topf(hd.zone_l + P(0, 0.3), 0.95, an=1.0)
        kz = katze(hd.zone_r + P(0, 0.25), 0.88, blick=-1)
        self.play(FadeIn(hd), FadeIn(tp), FadeIn(kz), run_time=self.rt(0.5, 10))
        puls(kz.koerper, 0.012, 0.35)
        self.add(kz.zzz)
        self.bis_wort(10, "Wirbelströme")
        wi = wirbel(lambda: tp.m + P(0, -0.65), 1.7, 0.3, 0.0, GELB, 14, 1.3)
        self.add(wi)
        wb = badge("Wirbelströme nur im Topf", GELB, NAVY, 26).move_to([-2.3, 2.3, 0])
        self.play(FadeIn(wb, shift=UP * 0.1), run_time=self.rt(0.5, 11))
        self.bis_wort(11, "Fell")
        gf = badge("Glas und Fell: kein Strom", CYAN, NAVY, 26).move_to([2.6, 2.3, 0])
        self.play(FadeIn(gf, shift=UP * 0.1), run_time=self.rt(0.5, 11, wort="Topf"))
        self.bis_wort(11, "ohne Topf")
        ot = badge("ohne Topf: keine Leistung", WEISS, NAVY, 24).move_to([2.6, 1.55, 0])
        self.play(FadeIn(ot, shift=UP * 0.1), run_time=self.rt(0.5, 12))
        # Achtung Restwaerme
        self.bis(12)
        warn = warnschild([-5.9, 2.7, 0], 0.65)
        self.play(FadeIn(warn, scale=0.6), run_time=self.rt(0.4, 13))
        wackeln(warn, 0.08, 1.3)
        self.bis_wort(13, "Kochen")
        alle_updater_weg(tp)
        self.play(tp.animate.shift(UP * 1.9 + LEFT * 1.5), FadeOut(wi), FadeOut(wb), run_time=self.rt(0.7, 13, wort="heiß"), rate_func=smooth)
        self.remove(wi)
        rest = Circle(1.25 * 1.1, stroke_width=0, fill_color=ORANGE, fill_opacity=0.0).move_to(hd.zone_l)
        self.add(rest)
        self.bis_wort(13, "warm")
        self.play(rest.animate.set_fill(opacity=0.6), run_time=self.rt(0.5, 14))
        flimmern(rest, 0.4, 0.7, 1.0, stroke=False, fill=True)
        rw = badge("Restwärme vom Topf", ORANGE, NAVY, 26).move_to([-0.6, 2.95, 0])
        self.play(FadeIn(rw, shift=UP * 0.1), run_time=0.3)
        self.bis_wort(14, "Restwärme")
        h = T("H", 26 * 1.1, ROT_HELL, HEAVY).move_to(hd.anz_l)
        self.play(Transform(hd.anz_l, h), run_time=self.rt(0.3, 15))
        puls(hd.anz_l, 0.1, 1.2)
        # runter mit der Katze
        self.bis_wort(15, "runter")
        alle_updater_weg(kz, kz.zzz)
        self.play(FadeOut(kz.zzz), kz.animate.shift(DOWN * 2.6 + RIGHT * 2.4).scale(0.8), run_time=self.rt(0.7, 16, rand=0.6), rate_func=smooth)
        # Abspann
        self.bis(16, -0.03)
        alles_weg(self, 0.5)
        bild = stecker_icon(0.9)
        self.abspann("Schutzleiter", k=16, bild=bild, datum="ab 15.12.")
        self.bis_wort(17, "dritte")
        self.abspann_video_zeigen(run_time=self.rt(1.0, 18))
        self.bis(18)
        self.abspann_abo_zeigen(run_time=self.rt(1.0, 19))
        self.bis(19)
        self.abspann_abo_zeigen(run_time=self.rt(1.0, 20))
        self.ende_abspann(1.5)
