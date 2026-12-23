"""Watt?! Short 21-b zum Transformator (Prüfungsfrage Windungszahl): eigene Szene.
Short 21-a (Fuchs am grauen Kasten) entsteht aus Filmteilen (Szene01, Szene08 von video21_transformator.py), siehe shorts/cfg/bau_cfg.py.
Zeiten aus stimme_shorts/cues_shorts.json (ShortGarten; +0,25 s Versatz wie make_short2).
Rendern: WATT_CUES=stimme_shorts/cues_shorts.json $VENV/bin/manim -r 2560,1440 --fps 60 --disable_caching video21_shorts.py ShortGarten
Hochformat: alles Wichtige mittig, grosse Schrift (Band wird auf 1080 px Breite verkleinert). Countdown kommt aus make_short2.
Rechnung: U1 : U2 = N1 : N2, also N2 = N1 * U2 / U1 = 920 * 24 V / 230 V = 96 Windungen (0,25 V je Windung).
"""
from video21_teile import *  # noqa: F401,F403
from video21_transformator import passt, U1S, U2S, N1S, N2S, Szene08  # noqa: F401


class ShortGarten(WattScene):
    def construct(self):
        xl, x = -3.7, 3.1
        w = TAU * 0.4
        # Transformator: zuerst gross in der Mitte, dann nach links oben
        tr = Trafo([xl, 1.95, 0], 3.4, 2.5, 0.5, 10, 3, draht=0.4)
        feld = tr.feld_mob(lambda: np.sin(w * uhr()))
        ziel = tr.get_center()
        tr.scale(1.5).move_to([0, 0.4, 0])
        self.add(tr, feld)
        self.bis_wort(1, "macht")
        self.play(tr.animate.scale(1 / 1.5).move_to(ziel), run_time=self.rt(0.6, 1, wort="zweihundert"))
        n1 = MT(N1S, 40, WEISS, HEAVY).move_to([xl - 2.72, 1.95, 0])
        n2 = MT(N2S, 40, WEISS, HEAVY).move_to([xl + 2.72, 1.95, 0])
        # gegeben
        ys = (-0.3, -1.3, -2.3)
        rk = [zeile_karte(xl, y_, 5.7, 0.84) for y_ in ys]
        self.bis_wort(1, "zweihundert")
        g1 = MT(f'{U1S} = {O("230 V")}', 38, WEISS, BOLD).move_to([xl, ys[0], 0])
        self.play(FadeIn(rk[0]), FadeIn(g1, shift=RIGHT * 0.15), FadeIn(n1), FadeIn(n2), run_time=self.rt(0.45, 1, wort="vierund"))
        self.bis_wort(1, "vierund")
        g2 = MT(f'{U2S} = {G("24 V")}', 38, WEISS, BOLD).move_to([xl, ys[1], 0])
        self.play(FadeIn(rk[1]), FadeIn(g2, shift=RIGHT * 0.15), run_time=self.rt(0.45, 2))
        self.bis_wort(2, "neunhundert")
        g3 = passt(MT(f'{N1S} = {O("920")} Windungen', 38, WEISS, BOLD), 5.2).move_to([xl, ys[2], 0])
        self.play(FadeIn(rk[2]), FadeIn(g3, shift=RIGHT * 0.15), aufleuchten(tr.w1, WEISS, 6), run_time=self.rt(0.5, 3))
        geg = VGroup(*rk, g1, g2, g3)
        schweben(geg, 0.02, 0.5)
        # Frage und drei Antworten
        self.bis_wort(3, "Windungen")
        fr = MT(f'{N2S} = ?', 80, WEISS, HEAVY).move_to([x, 2.6, 0])
        self.play(FadeIn(fr, scale=1.2), aufleuchten(tr.w2, WEISS, 6), run_time=self.rt(0.45, 4))
        wackeln(fr, 0.04, 1.0)
        opt = VGroup(*[badge(t, NAVY2, WEISS, 46) for t in ("48 Windungen", "96 Windungen", "192 Windungen")]).arrange(DOWN, buff=0.38).move_to([x, -0.35, 0])
        for o in opt:
            o[0].set_stroke(GRAU, 3)
        for i, wort in enumerate(("Achtundvierzig", "sechsundneunzig", "hundertzweiundneunzig")):
            self.bis_wort(4, wort)
            self.play(FadeIn(opt[i], scale=1.3), run_time=0.35)
            schweben(opt[i], 0.03, 0.5, 0.2 * i)
        # Denkpause (Countdown kommt aus make_short2), Antwort
        self.bis(6)
        alle_updater_weg(opt)
        self.play(opt[1][0].animate.set_fill(GELB).set_stroke(GELB, 3), opt[1][1].animate.set_color(NAVY),
                  opt[0].animate.set_opacity(0.3), opt[2].animate.set_opacity(0.3), run_time=self.rt(0.5, 7))
        puls(opt[1], 0.05, 0.9)
        # Lösung: Verhältnis
        self.bis(7)
        f = MT(f'{U1S} : {U2S} = {N1S} : {N2S}', 50, WEISS, HEAVY).move_to([x, 2.9, 0])
        alle_updater_weg(fr, opt[1])
        self.play(FadeOut(opt[0]), FadeOut(opt[2]), opt[1].animate.move_to([x, -2.6, 0]), ReplacementTransform(fr, f), run_time=0.45)
        puls(opt[1], 0.04, 0.9)
        self.bis_wort(7, "Windungszahlen")
        self.play(aufleuchten(tr.w1, WEISS, 6), aufleuchten(tr.w2, WEISS, 6), run_time=self.rt(0.6, 8))
        # Rechnung
        q1, q3 = MT(f'{N2S} = {O("920")} ·', 46, WEISS, HEAVY), bruch(G("24 V"), O("230 V"), 42)
        a3 = VGroup(q1, q3).arrange(RIGHT, buff=0.25).move_to([x, 1.55, 0])
        self.bis(8)
        self.play(FadeIn(q1, shift=UP * 0.15), aufleuchten(rk[2], GELB, 8), run_time=self.rt(0.5, 8, wort="vierund"))
        self.bis_wort(8, "vierund")
        self.play(FadeIn(q3.oben, scale=1.3), aufleuchten(rk[1], GELB, 8), run_time=self.rt(0.4, 8, wort="geteilt"))
        self.bis_wort(8, "geteilt")
        self.play(FadeIn(q3.strich), FadeIn(q3.unten, scale=1.3), aufleuchten(rk[0], GELB, 8), run_time=self.rt(0.5, 8, wort="das ergibt"))
        schweben(VGroup(f, a3), 0.02, 0.45)
        self.bis_wort(8, "das ergibt")
        erg = passt(ergebnis(f'{sub("N", "2")} = 96 Windungen', 44, markup=True), 5.0).move_to([x, -2.6, 0])
        alle_updater_weg(opt[1])
        self.play(ReplacementTransform(opt[1], erg), run_time=self.rt(0.5, 9))
        puls(erg, 0.03, 0.9)
        # Probe: kleinere Spannung, weniger Windungen
        self.bis(9)
        pt = T("Probe", 28, GRUEN, HEAVY)
        pz = VGroup(MT(G("kleinere Spannung"), 36, WEISS, HEAVY), MT(G("weniger Windungen"), 36, WEISS, HEAVY)).arrange(DOWN, buff=0.18)
        pin = VGroup(pt, pz).arrange(DOWN, buff=0.2)
        pk = karte(pin, GRUEN, 0.26).move_to([x, -0.55, 0])
        self.play(FadeIn(pk[0]), FadeIn(pt), run_time=self.rt(0.4, 10))
        self.bis(10)
        self.play(FadeIn(pz[0], shift=UP * 0.1), aufleuchten(rk[1], GELB, 8), run_time=self.rt(0.5, 10, wort="Wicklung"))
        self.bis_wort(10, "weniger")
        self.play(FadeIn(pz[1], shift=UP * 0.1), aufleuchten(tr.w2, WEISS, 6), run_time=self.rt(0.5, 11))
        schweben(pk, 0.02, 0.45, 0.2)
        # Hattest du es richtig?
        self.bis(11)
        hk = haken([x + 3.0, -2.6, 0], 0.5, GRUEN, 9)
        self.play(Create(hk), run_time=0.4)
        puls(hk, 0.08, 0.9)
        self.ende()


class Szene08Short(Szene08):
    """Szene 8 des Films ohne die Kapitelmarke «Zusammenfassung» oben links: Bildquelle für Short 21-a.
    Zeiten wie Szene08 (stimme_shorts/cues_szene08short.json = Kopie der Film-Cues unter diesem Namen).
    Rendern: WATT_CUES=stimme_shorts/cues_szene08short.json manim -r 2560,1440 --fps 60 --disable_caching video21_shorts.py Szene08Short"""

    def kapitel(self, text, *mit, run_time=0.6):
        k = T(text, 34, GRAU, BOLD).to_corner(UL, buff=0.5).set_opacity(0)
        self.hud(k)
        self.add(k)
        if mit:
            self.play(*mit, run_time=run_time)
        else:
            self.wait(run_time)
        return k
