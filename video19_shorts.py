"""Watt?! Shorts 19-b (Prüfungsfrage Fehlerstrom) und 19-c (Föhn ohne Schutzleiter, Schutzklasse II): eigene Szenen.
Zeiten aus stimme/cues_shorts.json (ShortFehlerstrom, ShortFoehn; +0,25 s Versatz wie make_short2).
Rendern: WATT_CUES=stimme/cues_shorts.json $VENV/bin/manim -r 2560,1440 --fps 60 --disable_caching video19_shorts.py ShortFehlerstrom ShortFoehn
Hochformat: alles Wichtige mittig, grosse Schrift (Band wird auf 1080 px Breite verkleinert).
"""
from video19_teile import *  # noqa: F401,F403
from video19_schutzleiter import ladegeraet  # noqa: F401


class ShortFehlerstrom(WattScene):
    def construct(self):
        # Fehlerschleife links: oben Aussenleiter mit Schalter, unten Schutzleiter, links Netz, rechts Gehaeuse
        x0, x1, yo, yu = -6.3, -1.2, 2.3, -0.5
        ym = (yo + yu) / 2
        quelle = Circle(0.45, stroke_color=WEISS, stroke_width=5, fill_color=NAVY, fill_opacity=1).move_to([x0, ym, 0])
        welle = FunctionGraph(lambda x: 0.15 * np.sin(TAU * x / 0.54), x_range=[-0.27, 0.27], stroke_color=WEISS, stroke_width=5).move_to(quelle)
        ql = VGroup(Line([x0, yo, 0], [x0, ym + 0.45, 0]), Line([x0, ym - 0.45, 0], [x0, yu, 0])).set_stroke(WEISS, 5)
        geh = RoundedRectangle(width=1.6, height=yo - yu + 1.0, corner_radius=0.12, stroke_color=METALL, stroke_width=8, fill_color="#102438", fill_opacity=1
                               ).move_to([x1, ym, 0])
        ls = RoundedRectangle(width=0.9, height=0.8, corner_radius=0.06, stroke_color=UMRISS, stroke_width=3, fill_color="#E6EDF3", fill_opacity=1).move_to([-4.2, yo, 0])
        hb = RoundedRectangle(width=0.28, height=0.3, corner_radius=0.04, stroke_width=0, fill_color=GRUEN, fill_opacity=1).move_to([-4.2, yo + 0.14, 0])
        La = zug([[x0, yo, 0], [-4.65, yo, 0]], BRAUN, 8)
        Lb = zug([[-3.75, yo, 0], [x1 - 0.8, yo, 0]], BRAUN, 8)
        Lc = zug([[x1 - 0.8, yo, 0], [x1 - 0.2, yo, 0], [x1 + 0.3, yo - 0.5, 0]], BRAUN, 8)
        pe = pe_zug([[x1 - 0.8, yu, 0], [x0, yu, 0]], 8)
        self.add(geh, quelle, welle, ql)
        puls(welle, 0.15, 0.8)
        gn = T("Gerät", 30, METALL, BOLD).move_to([x1, yu - 0.85, 0])
        self.bis_wort(1, "Gerät")
        self.play(FadeIn(gn, shift=UP * 0.1), aufleuchten(geh, GELB, 11), run_time=self.rt(0.5, 1, wort="Außenleiter"))
        self.bis_wort(1, "Außenleiter")
        self.play(Create(La), FadeIn(ls), FadeIn(hb), Create(Lb), FadeIn(pe), run_time=self.rt(0.5, 1, wort="Metallgehäuse"))
        self.bis_wort(1, "Metallgehäuse")
        fk = funke([x1 + 0.34, yo - 0.52, 0], 1.0)
        self.play(Create(Lc), run_time=self.rt(0.3, 2))
        self.add(fk)
        flimmern(fk, 0.3, 1.0, 5.0)
        fl = Fluss([[x0, yo, 0], [x1 - 0.2, yo, 0], [x1 + 0.3, yo - 0.5, 0], [x1 + 0.3, yu - 0.2, 0], [x1 - 0.8, yu - 0.2, 0], [x1 - 0.8, yu, 0], [x0, yu, 0]],
                   n=14, tempo=2.6, farbe=ORANGE, radius=0.085, rand=0.3)
        self.add(fl)
        # Werte
        self.bis_wort(2, "zweihundertdreißig")
        b1 = badge("U = 230 V", GELB, NAVY, 40).move_to([-4.6, -1.75, 0])
        self.play(FadeIn(b1, scale=1.2), run_time=self.rt(0.4, 2, wort="Fehlerschleife"))
        self.bis_wort(2, "Fehlerschleife")
        b2 = badge("R = 1,15 Ω", WEISS, NAVY, 40).move_to([-4.6, -2.75, 0])
        b2t = T("Fehlerschleife", 30, WEISS, BOLD).move_to([-3.85, ym, 0])
        self.play(FadeIn(b2, scale=1.2), FadeIn(b2t), run_time=self.rt(0.4, 3))
        schweben(VGroup(b1, b2), 0.02, 0.5)
        # Frage und drei Antworten
        x = 3.2
        self.bis_wort(3, "Fehlerstrom")
        fr = T("I = ?", 80, CYAN, HEAVY).move_to([x, 2.4, 0])
        self.play(FadeIn(fr, scale=1.2), run_time=self.rt(0.4, 4))
        wackeln(fr, 0.04, 1.0)
        opt = VGroup(*[badge(t, NAVY2, WEISS, 50) for t in ("20 A", "200 A", "2000 A")]).arrange(DOWN, buff=0.35).move_to([x, -0.1, 0])
        for o in opt:
            o[0].set_stroke(GRAU, 3)
        for i, w in enumerate(("zwanzig", "zweihundert", "zweitausend")):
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
        self.bis(7)
        f = T("I = U / R", 64, CYAN, HEAVY).move_to([x, 2.4, 0])
        alle_updater_weg(fr)
        self.play(FadeOut(opt[0]), FadeOut(opt[2]), opt[1].animate.move_to([x, -2.9, 0]), ReplacementTransform(fr, f), run_time=0.4)
        self.bis_wort(7, "durch")
        l1 = MT('230 V / 1,15 Ω', 40, WEISS, BOLD).move_to([x, 1.2, 0])
        self.play(FadeIn(l1, shift=UP * 0.15), run_time=self.rt(0.5, 7, wort="das ergibt"))
        self.bis_wort(7, "das ergibt")
        l1b = MT('230 V / 1,15 Ω = <span foreground="#FFC400">200 A</span>', 40, WEISS, BOLD).move_to([x, 1.2, 0])
        self.play(ReplacementTransform(l1, l1b), run_time=self.rt(0.5, 8))
        # B16 loest bei 80 A sofort aus
        self.bis_wort(8, "Leitungsschutzschalter")
        b3 = badge("Leitungsschutzschalter B16", CYAN, NAVY, 24).move_to([-4.2, yo + 0.95, 0])
        self.play(FadeIn(b3, shift=DOWN * 0.1), aufleuchten(ls, GELB, 9), run_time=self.rt(0.6, 8, wort="achtzig"))
        self.bis_wort(8, "achtzig")
        l2 = MT('B16: sofort ab <span foreground="#22D3EE">80 A</span>', 40, WEISS, BOLD).move_to([x, 0.2, 0])
        self.play(FadeIn(l2, shift=UP * 0.15), run_time=self.rt(0.5, 8, wort="er schaltet"))
        self.bis_wort(8, "er schaltet")
        l3 = VGroup(MT('<span foreground="#FFC400">200 A</span>  &gt;  <span foreground="#22D3EE">80 A</span>', 44, WEISS, HEAVY), haken(ORIGIN, 0.4, GRUEN, 9)
                    ).arrange(RIGHT, buff=0.4).move_to([x, -1.0, 0])
        erg = ergebnis("schaltet sofort ab", 46).move_to([x, -2.9, 0])
        alle_updater_weg(fl, fk, opt[1])
        self.remove(fl, fk)
        self.play(FadeIn(l3, shift=UP * 0.15), ReplacementTransform(opt[1], erg), hb.animate.shift(DOWN * 0.3).set_fill(ROT_HELL),
                  Lb.animate.set_stroke(GRAU), Lc.animate.set_stroke(GRAU), run_time=self.rt(0.5, 9))
        puls(erg, 0.03, 0.9)
        schweben(VGroup(f, l1b, l2, l3), 0.02, 0.45)
        self.ende()


def badewanne(mitte, s=1.0):
    m = np.array(mitte, dtype=float)
    wanne = RoundedRectangle(width=3.6 * s, height=1.5 * s, corner_radius=0.6 * s, stroke_color=WEISS, stroke_width=6, fill_color=NAVY2, fill_opacity=1).move_to(m)
    wasser = RoundedRectangle(width=3.2 * s, height=0.75 * s, corner_radius=0.36 * s, stroke_width=0, fill_color=WASSER, fill_opacity=0.75).move_to(m + P(0, -0.22 * s))
    rand = Line(m + P(-2.0 * s, 0.75 * s), m + P(2.0 * s, 0.75 * s), stroke_color=WEISS, stroke_width=9)
    fuesse = VGroup(*[Line(m + P(x * s, -0.75 * s), m + P(x * s * 1.1, -1.0 * s), stroke_color=WEISS, stroke_width=7) for x in (-1.1, 1.1)])
    return VGroup(fuesse, wanne, wasser, rand)


class ShortFoehn(WattScene):
    def construct(self):
        # Foehn links, zwei Stifte
        fo = foehn([-4.4, 1.5, 0], 1.15)
        eu = stecker_euro(1.5).move_to([-4.4, -1.3, 0])
        self.add(fo)
        schweben(fo, 0.04, 0.45)
        self.bis_wort(0, "zwei")
        z2 = badge("2 Stifte", WEISS, NAVY, 40).move_to([-4.4, -2.6, 0])
        self.play(FadeIn(eu, scale=0.7), FadeIn(z2, shift=UP * 0.1), run_time=self.rt(0.5, 1))
        schweben(eu, 0.04, 0.5, 0.2)
        # Waschmaschine rechts, drei Kontakte
        self.bis_wort(1, "Waschmaschine")
        wm = waschmaschine([4.1, 0.95, 0], 0.95)
        self.play(FadeIn(wm, shift=UP * 0.2), run_time=self.rt(0.5, 1, wort="drei"))
        self.bis_wort(1, "drei")
        ch = stecker_ch(1.0).move_to([0.6, 1.6, 0])
        sch = stecker_schuko(0.95).move_to([0.6, -0.75, 0])
        z3 = badge("3 Kontakte", GRUEN, NAVY, 40).move_to([2.4, -2.6, 0])
        self.play(FadeIn(ch, scale=0.7), FadeIn(sch, scale=0.7), FadeIn(z3, shift=UP * 0.1), run_time=self.rt(0.5, 2))
        schweben(VGroup(ch, sch), 0.03, 0.5, 0.3)
        # dem Foehn fehlt der Schutzleiter
        self.bis_wort(2, "fehlt")
        ks = badge("kein Schutzleiter", ROT_HELL, WEISS, 38).move_to([-4.2, -2.6, 0])
        self.play(ReplacementTransform(z2, ks), run_time=self.rt(0.5, 3))
        puls(ks, 0.03, 0.9)
        self.bis(3)
        fz = T("?", 150, GELB, HEAVY).move_to([-1.6, 1.2, 0])
        self.play(FadeIn(fz, scale=1.5), run_time=self.rt(0.4, 3, 0.6))
        wackeln(fz, 0.07, 1.1)
        # Waschmaschine: Metallgehaeuse, Fehler, Schutzleiter leitet ab, Sicherung schaltet ab
        self.bis(4)
        alle_updater_weg(fz, ch, sch, fo, eu, ks)
        self.play(FadeOut(fz), FadeOut(ch), FadeOut(sch), FadeOut(z3), fo.animate.set_opacity(0.3), eu.animate.set_opacity(0.3), ks.animate.set_opacity(0.3),
                  run_time=self.rt(0.6, 4, wort="Metallgehäuse"))
        mg = badge("Metallgehäuse", METALL, NAVY, 38).move_to([4.1, 3.15, 0])
        self.bis_wort(4, "Metallgehäuse")
        self.play(aufleuchten(wm.gehaeuse, GELB, 12), FadeIn(mg, shift=DOWN * 0.1), run_time=self.rt(0.7, 5))
        self.bis_wort(5, "Draht")
        fk = funke(wm.m + P(0.95 * 1.3 - 0.1, 0.95 * 1.25), 1.1)
        glut = wm.gehaeuse.copy().set_fill(opacity=0).set_stroke(ROT_HELL, 11)
        self.add(fk)
        self.play(FadeIn(glut), run_time=0.3)
        flimmern(fk, 0.3, 1.0, 5.0)
        flimmern(glut, 0.35, 1.0, 1.4)
        self.bis_wort(5, "Schutzleiter")
        xk = wm.m[0] - 0.95 * 1.3
        yk = wm.m[1] - 0.8
        kab = pe_zug([[xk, yk, 0], [0.6, yk, 0], [0.6, -2.3, 0]], 10)
        er = erde([0.6, -2.3, 0], GRUEN, 6)
        self.play(Create(kab[0]), FadeIn(er), run_time=0.4)
        self.play(FadeIn(kab[1]), run_time=0.2)
        kfl = Fluss(kab.pts, n=10, tempo=3.2, farbe=ORANGE, radius=0.09, rand=0.3)
        self.add(kfl)
        sl = badge("Schutzleiter", GRUEN, NAVY, 34).move_to([-1.3, -0.6, 0])
        self.play(FadeIn(sl, shift=UP * 0.1), run_time=self.rt(0.4, 5, wort="Sicherung"))
        self.bis_wort(5, "Sicherung")
        kl = badge("Sicherung: aus", GELB, NAVY, 38).move_to([4.1, -2.6, 0])
        alle_updater_weg(kfl, fk, glut)
        self.remove(kfl, fk)
        wm.v = 0.0
        self.play(FadeIn(kl, scale=1.3), FadeOut(glut), wm.ziffern.animate.set_opacity(0.12), run_time=0.3)
        wackeln(kl, 0.04, 1.1)
        # Foehn: doppelte Isolierung
        self.bis(6)
        alle_updater_weg(kl)
        self.play(*[FadeOut(m) for m in (wm, mg, kab, er, sl, kl, eu, ks)], fo.animate.set_opacity(1.0), run_time=self.rt(0.6, 6, wort="doppelte"))
        self.bis_wort(6, "doppelte")
        mi = [-4.25, 1.4, 0]
        i1 = RoundedRectangle(width=3.7, height=3.9, corner_radius=0.4, stroke_color=CYAN, stroke_width=7).move_to(mi)
        i2 = RoundedRectangle(width=4.4, height=4.6, corner_radius=0.5, stroke_color=GRUEN, stroke_width=7).move_to(mi)
        di = badge("doppelte Isolierung", WEISS, NAVY, 38).move_to([-4.25, -1.6, 0])
        self.play(Create(i1), run_time=0.4)
        self.play(Create(i2), FadeIn(di, shift=UP * 0.1), run_time=self.rt(0.5, 7))
        # eine versagt, die zweite haelt
        self.bis_wort(7, "versagt")
        riss = kreuz([-4.25 + 1.85, 2.4, 0], 0.26, ROT_HELL, 9)
        self.play(i1.animate.set_stroke(ROT_HELL, opacity=0.55), Create(riss), run_time=self.rt(0.5, 7, wort="hält"))
        self.bis_wort(7, "hält")
        hk = haken([-1.5, 1.4, 0], 0.5, GRUEN, 10)
        self.play(aufleuchten(i2, GELB, 12), Create(hk), run_time=self.rt(0.7, 7, wort="kein Teil"))
        flimmern(i2, 0.7, 1.0, 0.9)
        self.bis_wort(7, "kein Teil")
        ksp = badge("außen keine Spannung", GRUEN, NAVY, 36).move_to([3.0, 1.4, 0])
        self.play(FadeIn(ksp, shift=LEFT * 0.2), run_time=self.rt(0.5, 8))
        puls(ksp, 0.03, 0.8)
        # Schutzklasse II
        self.bis(8)
        z = zeichen_sk2(2.0, GELB).move_to([3.0, 1.6, 0])
        zn = T("Schutzklasse II", 50, GELB, HEAVY).move_to([3.0, -0.35, 0])
        alle_updater_weg(ksp)
        self.play(FadeOut(ksp), FadeOut(hk), run_time=0.25)
        self.play(FadeIn(zn, shift=UP * 0.15), run_time=self.rt(0.5, 8, wort="Zeichen"))
        self.bis_wort(8, "Zeichen")
        self.play(Create(z[0]), run_time=0.4)
        self.play(Create(z[1]), run_time=0.4)
        puls(z, 0.05, 0.9)
        # nie an die Badewanne
        self.bis(9)
        bw = badewanne([3.0, -2.4, 0], 0.85)
        self.play(FadeOut(di), FadeIn(bw, shift=UP * 0.2), run_time=self.rt(0.5, 9, 0.5))
        flimmern(bw[2], 0.5, 0.85, 0.8, stroke=False, fill=True)
        self.bis(10)
        warn = warnschild([-0.4, -2.6, 0], 1.1)
        nie = badge("nie an die Badewanne", ROT_HELL, WEISS, 34).move_to([-4.0, -2.75, 0])
        self.play(FadeIn(warn, scale=0.6), FadeIn(nie, shift=UP * 0.1), run_time=self.rt(0.5, 10, 0.5))
        wackeln(warn, 0.08, 1.3)
        puls(nie, 0.03, 0.9)
        # Ladegeraet: findest du das Zeichen?
        self.bis(11)
        alle_updater_weg(warn, nie, bw[2], i2, z)
        self.play(*[FadeOut(m) for m in (warn, nie, bw, i1, i2, riss, fo, zn)], z.animate.scale(0.6).move_to([3.6, 1.3, 0]), run_time=self.rt(0.6, 11, wort="Ladegerät"))
        self.bis_wort(11, "Ladegerät")
        lg = ladegeraet([-2.6, 0.7, 0], 2.2)
        f2 = T("?", 150, GELB, HEAVY).move_to([0.6, 1.0, 0])
        self.play(FadeIn(lg, shift=UP * 0.2), FadeIn(f2, scale=0.5), run_time=self.rt(0.5, 12))
        schweben(lg, 0.04, 0.45)
        wackeln(f2, 0.08, 1.2)
        puls(z, 0.05, 0.9)
        self.ende()
