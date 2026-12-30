"""Watt?! Short 22-b zu «Magnetfeld und Spule» (Prüfungsfrage Durchflutung): eigene Szene.
Short 22-a (Waschbär und Kran) entsteht aus Filmteilen (Szene01, Szene08 von video22_magnetfeld.py, beide im
Schrottplatz-Teil ohne Kapitelmarke), siehe shorts/cfg/bau_cfg.py.
Zeiten aus stimme_shorts/cues_shorts.json (ShortDurchflutung; +0,25 s Versatz wie make_short2).
Rendern: WATT_CUES=stimme_shorts/cues_shorts.json $VENV/bin/manim -r 2560,1440 --fps 60 --disable_caching
         --media_dir S/v22/media_shorts video22_shorts.py ShortDurchflutung
Hochformat: alles Wichtige mittig, grosse Schrift (Band wird auf 1080 px Breite verkleinert). Countdown kommt aus make_short2.
Rechnung: Θ = N · I = 600 · 0,5 A = 300 A. Falsch: 600 : 0,5 = 1200 (geteilt statt multipliziert).
"""
from video22_teile import *  # noqa: F401,F403
from video22_magnetfeld import passt, haken, durchgestrichen, TH, NS, IS  # noqa: F401


class ShortDurchflutung(WattScene):
    def construct(self):
        xl, x = -3.7, 3.1
        # Eisenkern mit Spule: zuerst gross in der Mitte, dann nach links oben
        RM = np.array([xl + 0.6, 1.85, 0])
        rg = ringkern(RM, 3.4, 2.4, 0.5, 9)
        tick = ValueTracker(0.0)
        tick.add_updater(lambda m, dt: m.increment_value(dt))
        self.add(tick)
        for i, w_ in enumerate(rg.w):   # Windungen glimmen der Reihe nach (dauernde Bewegung)
            w_.add_updater(lambda m, i=i: m.set_fill(interpolate_color(ManimColor(KUPFER), ManimColor(GELB),
                                                                       0.5 * max(0.0, np.sin(2.4 * tick.get_value() - 0.55 * i)) ** 4)))
        rg.scale(1.5).move_to([0, 0.4, 0])
        self.add(rg)
        self.bis_wort(1, "hat")
        self.play(rg.animate.scale(1 / 1.5).move_to(RM), run_time=self.rt(0.6, 1, wort="sechshundert"))
        # gegeben
        ys = (-0.55, -1.65)
        rk = [zeile_karte(xl, y_, 5.7, 0.84) for y_ in ys]
        self.bis_wort(1, "sechshundert")
        g1 = passt(MT(f'{NS} = {G("600")} Windungen', 38, WEISS, BOLD), 5.2).move_to([xl, ys[0], 0])
        ln = MT(f'{NS} = {G("600")}', 30, WEISS, BOLD).move_to([RM[0] - 1.0, RM[1] + 1.55, 0])
        self.play(FadeIn(rk[0]), FadeIn(g1, shift=RIGHT * 0.15), FadeIn(ln), run_time=self.rt(0.45, 2))
        # Quelle und Strom
        src = gleichquelle([xl - 2.55, RM[1], 0], 0.9)
        pa, pb = [src.oben, [xl - 2.55, rg.p_o[1], 0], rg.p_o], [rg.p_u, [xl - 2.55, rg.p_u[1], 0], src.unten]
        la, lb = zug(pa, WEISS), zug(pb, WEISS)
        strom, weg, fl = ValueTracker(0.0), ValueTracker(0.0), ValueTracker(0.0)
        weg.add_updater(lambda m, dt: m.increment_value(dt * 1.3 * strom.get_value()))
        self.add(weg)
        d1 = Stromfluss(pa, n=3, versatz=weg.get_value, farbe=STROM, radius=0.07, an=lambda: min(1.0, strom.get_value()))
        d2 = Stromfluss(pb, n=3, versatz=weg.get_value, farbe=STROM, radius=0.07, an=lambda: min(1.0, strom.get_value()))
        ml = Feldbahn(rg.bahn, n=3, tempo=0.9, farbe=FELD, sw=4, tri=0.2, an=fl.get_value)
        self.bis(2)
        self.play(FadeIn(src, scale=0.7), Create(la), Create(lb), run_time=self.rt(0.6, 2, wort="nullkommafünf"))
        self.add(d1, d2)
        self.bis_wort(2, "nullkommafünf")
        g2 = MT(f'{IS} = {O("0,5 A")}', 38, WEISS, BOLD).move_to([xl, ys[1], 0])
        li = MT(f'{IS} = {O("0,5 A")}', 26, WEISS, BOLD).move_to([xl - 1.85, rg.p_o[1] + 0.42, 0])
        self.add(ml)
        self.play(strom.animate.set_value(1.0), fl.animate.set_value(1.0), FadeIn(rk[1]), FadeIn(g2, shift=RIGHT * 0.15), FadeIn(li),
                  run_time=self.rt(0.5, 3))
        geg = VGroup(*rk, g1, g2)
        schweben(geg, 0.02, 0.5)
        # Frage und drei Antworten
        self.bis_wort(3, "Durchflutung")
        fr = MT(f'{TH} = ?', 80, WEISS, HEAVY).move_to([x, 2.6, 0])
        self.play(FadeIn(fr, scale=1.2), run_time=self.rt(0.45, 4))
        wackeln(fr, 0.04, 1.0)
        opt = VGroup(*[badge(t, NAVY2, WEISS, 50) for t in ("120 A", "300 A", "1200 A")]).arrange(DOWN, buff=0.4).move_to([x, -0.35, 0])
        for o in opt:
            o[0].set_stroke(GRAU, 3)
        for i, wort in enumerate(("Hundertzwanzig", "dreihundert", "tausendzweihundert")):
            self.bis_wort(4, wort)
            self.play(FadeIn(opt[i], scale=1.3), run_time=0.35)
            schweben(opt[i], 0.03, 0.5, 0.2 * i)
        # Denkpause (Countdown kommt aus make_short2), Antwort
        self.bis(6)
        alle_updater_weg(opt)
        self.play(opt[1][0].animate.set_fill(GELB).set_stroke(GELB, 3), opt[1][1].animate.set_color(NAVY),
                  opt[0].animate.set_opacity(0.3), opt[2].animate.set_opacity(0.3), run_time=self.rt(0.5, 7))
        puls(opt[1], 0.05, 0.9)
        # Lösung: Wortformel, Formel, Zahlen
        self.bis(7)
        wf = VGroup(MT('Durchflutung =', 40, WEISS, HEAVY), MT(f'{G("Windungszahl")} · {O("Strom")}', 40, WEISS, HEAVY)).arrange(DOWN, buff=0.16).move_to([x, 2.85, 0])
        alle_updater_weg(fr, opt[1])
        self.play(FadeOut(opt[0]), FadeOut(opt[2]), opt[1].animate.move_to([x, -2.9, 0]), FadeOut(fr, scale=0.8), run_time=0.4)
        puls(opt[1], 0.04, 0.9)
        self.play(FadeIn(wf, shift=UP * 0.12), run_time=self.rt(0.5, 7, wort="Windungszahl"))
        self.bis_wort(7, "Windungszahl")
        self.play(aufleuchten(rk[0], GELB, 8), run_time=self.rt(0.5, 7, wort="Strom"))
        self.bis_wort(7, "Strom")
        self.play(aufleuchten(rk[1], GELB, 8), strom.animate(rate_func=there_and_back).set_value(2.2), run_time=self.rt(0.6, 8))
        f = MT(f'{TH} = {NS} · {IS}', 60, WEISS, HEAVY).move_to([x, 1.45, 0])
        for teil, wort in ((f[0:2], "Theta"), (f[2:3], "Enn"), (f[3:5], "mal")):
            self.bis_wort(8, wort)
            self.play(FadeIn(teil, scale=1.3), run_time=0.3)
        schweben(VGroup(wf, f), 0.02, 0.45)
        # Rechnung
        q = MT(f'{TH} = {G("600")} · {O("0,5 A")}', 52, WEISS, HEAVY).move_to([x, 0.45, 0])
        self.bis(9)
        self.play(FadeIn(q[0:5], shift=UP * 0.12), aufleuchten(rk[0], GELB, 8), run_time=self.rt(0.5, 9, wort="mal"))
        self.bis_wort(9, "mal")
        self.play(FadeIn(q[5:], shift=UP * 0.12), aufleuchten(rk[1], GELB, 8), run_time=self.rt(0.5, 9, wort="das ergibt"))
        schweben(q, 0.02, 0.45, 0.2)
        self.bis_wort(9, "das ergibt")
        erg = ergebnis('Θ = 300 A', 56).move_to([x, -2.9, 0])
        alle_updater_weg(opt[1])
        self.play(ReplacementTransform(opt[1], erg), run_time=self.rt(0.5, 10))
        puls(erg, 0.03, 0.9)
        # typischer Fehler: geteilt statt multipliziert
        self.bis(10)
        ft = T("geteilt statt multipliziert", 28, ROT_HELL, HEAVY)
        fz = MT(f'{G("600")} : {O("0,5")} = 1200', 44, WEISS, HEAVY)
        fin = VGroup(ft, fz).arrange(DOWN, buff=0.22)
        fk = karte(fin, ROT_HELL, 0.26).move_to([x, -0.98, 0])
        self.play(FadeIn(fk[0]), FadeIn(ft), run_time=self.rt(0.45, 10, wort="landet"))
        self.bis_wort(10, "landet")
        strich = durchgestrichen(fz)
        self.play(FadeIn(fz, shift=UP * 0.1), run_time=0.35)
        wackeln(fz, 0.03, 1.0)
        self.warte_bis(self.t_satz(11) - 0.6)   # erst lesen lassen, dann durchstreichen
        alle_updater_weg(fz)
        self.play(Create(strich), run_time=0.4)
        schweben(VGroup(fk, strich), 0.02, 0.45, 0.2)
        # Hattest du es richtig?
        self.bis(11)
        hk = haken([x + 2.7, -2.9, 0], 0.5, GRUEN, 9)
        self.play(Create(hk), run_time=0.4)
        puls(hk, 0.08, 0.9)
        self.ende()
