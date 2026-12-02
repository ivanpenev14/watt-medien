"""Watt?! Shorts 18-b (Prüfungsfrage Induktionsgesetz) und 18-c (Magnet im Kupferrohr): eigene Szenen.
Zeiten aus stimme/cues_shorts.json (ShortInduktion, ShortRohr; +0,25 s Versatz wie make_short2).
Rendern: WATT_CUES=stimme/cues_shorts.json $VENV/bin/manim -r 2560,1440 --fps 60 --disable_caching video18_shorts.py ShortInduktion ShortRohr
Hochformat: alles Wichtige mittig, grosse Schrift (Band wird auf 1080 px Breite verkleinert).
"""
from video18_teile import *  # noqa: F401,F403
from video18_induktion import formel_induktion  # noqa: F401


class ShortInduktion(WattScene):
    def construct(self):
        sp = spule([-3.6, 1.3, 0], n=10, b=4.2, h=1.6, sw=7)
        self.bis_wort(1, "Spule")
        self.play(FadeIn(sp, shift=UP * 0.2), run_time=self.rt(0.5, 1, wort="fünfhundert"))
        self.bis_wort(1, "fünfhundert")
        b1 = badge("N = 500", GELB, NAVY, 40).move_to([-3.6, -0.5, 0])
        self.play(FadeIn(b1, scale=1.2), run_time=self.rt(0.4, 2))
        self.bis_wort(2, "zehn")
        b2 = badge("Δt = 10 ms", WEISS, NAVY, 40).move_to([-3.6, -1.5, 0])
        self.play(FadeIn(b2, scale=1.2), run_time=self.rt(0.4, 2, wort="null"))
        self.bis_wort(2, "null")
        b3 = badge("Φ: 0 → 2 mWb", CYAN, NAVY, 40).move_to([-3.6, -2.5, 0])
        self.play(FadeIn(b3, scale=1.2), run_time=self.rt(0.4, 3))
        schweben(VGroup(b1, b2, b3), 0.02, 0.5)
        durch = VGroup(*[pfeil(sp.m + P(-2.8, y), sp.m + P(2.8, y), CYAN, 5, 0.25).set_stroke(opacity=0.8) for y in (-0.45, 0, 0.45)])
        self.play(*[GrowArrow(d) for d in durch], run_time=self.rt(0.5, 3))
        # Frage und drei Antworten
        self.bis_wort(3, "Spannung")
        fr = T("U = ?", 80, CYAN, HEAVY).move_to([2.8, 2.2, 0])
        self.play(FadeIn(fr, scale=1.2), run_time=self.rt(0.4, 4))
        wackeln(fr, 0.04, 1.0)
        opt = VGroup(*[badge(t, NAVY2, WEISS, 50) for t in ("1 V", "100 V", "1000 V")]).arrange(DOWN, buff=0.35).move_to([2.8, -0.2, 0])
        for o in opt:
            o[0].set_stroke(GRAU, 3)
        for i, w in enumerate(("ein", "hundert", "tausend")):
            self.bis_wort(4, w)
            self.play(FadeIn(opt[i], scale=1.3), run_time=0.35)
            schweben(opt[i], 0.03, 0.5, 0.2 * i)
        # Denkpause (Countdown kommt aus make_short2), Antwort
        self.bis(6)
        alle_updater_weg(opt)
        self.play(opt[1][0].animate.set_fill(GELB).set_stroke(GELB, 3), opt[1][1].animate.set_color(NAVY),
                  opt[0].animate.set_opacity(0.3), opt[2].animate.set_opacity(0.3), run_time=self.rt(0.5, 7))
        puls(opt[1], 0.05, 0.9)
        # Loesung
        self.bis_wort(7, "nullkomma")
        self.play(FadeOut(opt[0]), FadeOut(opt[2]), opt[1].animate.move_to([2.8, -2.9, 0]), run_time=0.4)
        f = formel_induktion([2.8, 2.2, 0], 44)
        alle_updater_weg(fr)
        self.play(ReplacementTransform(fr, f), run_time=0.4)
        l1 = MT('0,002 Wb / 0,01 s = <span foreground="#22D3EE">0,2 Wb/s</span>', 36, WEISS, BOLD).move_to([2.8, 0.7, 0])
        self.play(FadeIn(l1, shift=UP * 0.15), run_time=self.rt(0.5, 7, wort="Volt"))
        self.bis_wort(7, "Volt pro")
        l2 = MT('= 0,2 V je Windung', 36, WEISS, BOLD).move_to([2.8, -0.1, 0])
        self.play(FadeIn(l2, shift=UP * 0.15), run_time=self.rt(0.5, 8))
        self.bis_wort(8, "fünfhundert")
        l3 = MT('500 · 0,2 V = <span foreground="#FFC400">100 V</span>', 36, WEISS, BOLD).move_to([2.8, -0.9, 0])
        self.play(FadeIn(l3, shift=UP * 0.15), run_time=self.rt(0.5, 8, wort="hundert"))
        self.bis_wort(8, "hundert")
        erg = ergebnis("U = 100 V", 56).move_to([2.8, -2.9, 0])
        alle_updater_weg(opt[1])
        self.play(ReplacementTransform(opt[1], erg), run_time=self.rt(0.5, 9))
        puls(erg, 0.03, 0.9)
        self.ende()


class ShortRohr(WattScene):
    def construct(self):
        rohr = kupferrohr([0, -0.3, 0], 6.6, 1.3)
        self.add(rohr)
        mg = magnet([0, 3.6, 0], 1.3, 0.6, 1.0).rotate(-PI / 2)
        self.add(mg)
        y1 = -3.0
        tempo = (3.6 - y1) / max(5.0, self.t_satz(8) - 0.3)

        def fall(m, dt):
            if m.get_center()[1] > y1:
                m.shift(DOWN * tempo * dt)
        mg.add_updater(fall)
        cu = badge("Kupferrohr", KUPFER, NAVY, 36).move_to([3.6, 3.0, 0])
        self.bis_wort(0, "Kupferrohr")
        self.play(FadeIn(cu, scale=1.2), run_time=self.rt(0.4, 1))
        self.bis_wort(1, "Zeitlupe")
        zl = badge("wie in Zeitlupe", GELB, NAVY, 36).move_to([-3.6, 3.0, 0])
        self.play(FadeIn(zl, scale=1.2), run_time=self.rt(0.4, 2))
        puls(zl, 0.03, 0.9)
        self.bis_wort(2, "berührt")
        nb = badge("berührt nichts", WEISS, NAVY, 32).move_to([-3.6, 2.0, 0])
        self.play(FadeIn(nb, shift=UP * 0.1), run_time=self.rt(0.4, 3))
        self.bis_wort(3, "bremst")
        frage = T("?", 120, GELB, HEAVY).move_to([3.6, 1.6, 0])
        self.play(FadeIn(frage, scale=0.5), run_time=self.rt(0.4, 4))
        wackeln(frage, 0.08, 1.2)
        # Stroeme
        self.bis_wort(4, "Ströme")
        self.play(FadeOut(frage), run_time=0.2)
        wi = wirbel(mg.get_center, 1.5, 0.4, 0.7, GELB, 12, 1.3)
        self.add(wi)
        self.play(FadeIn(wi), run_time=0.3)
        st = badge("Ströme im Rohr", GELB, NAVY, 32).move_to([3.6, 2.0, 0])
        self.play(FadeIn(st, shift=UP * 0.1), run_time=self.rt(0.4, 5))
        self.bis_wort(5, "gegen")
        brems = always_redraw(lambda: pfeil(mg.get_center() + P(1.3, -1.1), mg.get_center() + P(1.3, 0.1), ROT_HELL, 8, 0.3))
        self.add(brems)
        gf = badge("Gegenfeld bremst", ROT_HELL, WEISS, 32).move_to([3.6, 1.0, 0])
        self.play(FadeIn(gf, shift=UP * 0.1), run_time=self.rt(0.4, 6))
        # Lenz
        self.bis_wort(6, "Lenz")
        lz = karte(MT('<span foreground="#FFC400">Regel von Lenz</span>\nDer induzierte Strom wirkt\nseiner Ursache entgegen.', 30, WEISS, BOLD), GELB).move_to([-3.6, 0.2, 0])
        self.play(FadeIn(lz, shift=UP * 0.2), run_time=self.rt(0.6, 7))
        schweben(lz, 0.02, 0.45)
        self.bis_wort(8, "Züge")
        z = zug([3.8, -2.4, 0], 0.55)
        schiene = Line([1.6, -2.95, 0], [6.4, -2.95, 0], stroke_color=METALL_D, stroke_width=6)
        self.play(FadeIn(z, shift=LEFT * 0.3), FadeIn(schiene), run_time=self.rt(0.5, 9))
        zb = badge("Wirbelstrombremse", ROT_HELL, WEISS, 26).move_to([3.8, -1.3, 0])
        self.play(FadeIn(zb, shift=UP * 0.1), run_time=0.3)
        # Rate mal: Plastikrohr
        self.bis(9)
        self.play(FadeOut(z), FadeOut(schiene), FadeOut(zb), FadeOut(st), FadeOut(gf), run_time=0.3)
        pl = RoundedRectangle(width=1.3, height=6.6, corner_radius=0.08, stroke_color=GRAU, stroke_width=6, fill_color=GRAU, fill_opacity=0.2).move_to([4.3, -0.3, 0])
        plb = badge("Plastikrohr", GRAU, WEISS, 32).move_to([2.45, 2.7, 0])
        m2 = magnet([4.3, 3.6, 0], 1.3, 0.6, 1.0).rotate(-PI / 2)
        self.play(FadeOut(cu), FadeIn(pl), FadeIn(plb), FadeIn(m2), run_time=self.rt(0.5, 10))
        self.bis_wort(10, "genauso")
        f2 = T("?", 120, GELB, HEAVY).move_to([4.3, -0.5, 0])
        self.play(FadeIn(f2, scale=0.5), run_time=self.rt(0.4, 11))
        wackeln(f2, 0.08, 1.2)
        self.ende()
