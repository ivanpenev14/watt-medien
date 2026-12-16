"""Watt?! Short 20-b zum Weihnachtsspecial (Pruefungsfrage Lichtervorhang): eigene Szene.
Short 20-a (Haus gegenueber) entsteht aus Filmteilen (Szene01, Szene08 von video20_special.py), siehe shorts_special/cfg/bau_cfg.py.
Zeiten aus stimme_special/cues_shorts.json (ShortLichtervorhang; +0,25 s Versatz wie make_short2).
Rendern: WATT_CUES=stimme_special/cues_shorts.json $VENV/bin/manim -r 2560,1440 --fps 60 --disable_caching video20_special_shorts.py ShortLichtervorhang
Hochformat: alles Wichtige mittig, grosse Schrift (Band wird auf 1080 px Breite verkleinert). Countdown kommt aus make_short2.
Rechnung: 6 h * 30 = 180 h; 10 W * 180 h = 1800 Wh = 1,8 kWh; 1,8 kWh * 30 Rp./kWh = 54 Rp. (Beispielwert 30 Rp. bzw. 30 ct je kWh).
"""
from video20_special_teile import *  # noqa: F401,F403


class ShortLichtervorhang(Weihnacht):
    def construct(self):
        xl, x = -3.9, 3.2
        # Lichtervorhang am Balkon: zuerst gross in der Mitte, dann nach links oben
        lv = lichtervorhang([xl, 3.3, 0], 4.4, 9, 1.45)
        ziel = lv.get_center()
        lv.scale(1.45).move_to([0, 0.7, 0])
        self.add(lv)
        self.bis_wort(1, "Lichtervorhang")
        name = badge("Lichtervorhang mit LEDs", NAVY2, WEISS, 40).move_to([0, -2.3, 0])
        name[0].set_stroke(GRAU, 3)
        self.play(FadeIn(name, scale=1.2), run_time=self.rt(0.4, 1, wort="Leistung"))
        self.bis_wort(1, "Leistung")
        self.play(lv.animate.scale(1 / 1.45).move_to(ziel), FadeOut(name, shift=LEFT * 0.5), run_time=self.rt(0.6, 1, wort="zehn"))
        # gegeben
        self.bis_wort(1, "zehn")
        b1 = badge("P = 10 W", GELB, NAVY, 40).move_to([xl, 0.6, 0])
        self.play(FadeIn(b1, scale=1.2), run_time=self.rt(0.4, 2))
        self.bis_wort(2, "sechs")
        b2 = badge("6 h am Tag", WEISS, NAVY, 40).move_to([xl, -0.4, 0])
        self.play(FadeIn(b2, scale=1.2), run_time=self.rt(0.4, 2, wort="dreißig"))
        self.bis_wort(2, "dreißig")
        b3 = badge("30 Tage", WEISS, NAVY, 40).move_to([xl, -1.4, 0])
        self.play(FadeIn(b3, scale=1.2), run_time=self.rt(0.4, 3))
        schweben(VGroup(b1, b2, b3), 0.02, 0.5)
        # Frage und drei Antworten
        self.bis_wort(3, "Energie")
        fr = T("W = ?", 80, CYAN, HEAVY).move_to([x, 2.5, 0])
        self.play(FadeIn(fr, scale=1.2), run_time=self.rt(0.4, 4))
        wackeln(fr, 0.04, 1.0)
        opt = VGroup(*[badge(t, NAVY2, WEISS, 50) for t in ("0,18 kWh", "1,8 kWh", "18 kWh")]).arrange(DOWN, buff=0.35).move_to([x, -0.1, 0])
        for o in opt:
            o[0].set_stroke(GRAU, 3)
        for i, w in enumerate(("Nullkommaeinsacht", "einskommaacht", "achtzehn")):
            self.bis_wort(4, w)
            self.play(FadeIn(opt[i], scale=1.3), run_time=0.35)
            schweben(opt[i], 0.03, 0.5, 0.2 * i)
        # Denkpause (Countdown kommt aus make_short2), Antwort
        self.bis(6)
        alle_updater_weg(opt)
        self.play(opt[1][0].animate.set_fill(GELB).set_stroke(GELB, 3), opt[1][1].animate.set_color(NAVY),
                  opt[0].animate.set_opacity(0.3), opt[2].animate.set_opacity(0.3), run_time=self.rt(0.5, 7))
        puls(opt[1], 0.05, 0.9)
        # Loesung: zuerst die Zeit
        self.bis(7)
        f = T("W = P · t", 64, CYAN, HEAVY).move_to([x, 2.5, 0])
        alle_updater_weg(fr, opt[1])
        self.play(FadeOut(opt[0]), FadeOut(opt[2]), opt[1].animate.move_to([x, -2.9, 0]), ReplacementTransform(fr, f), run_time=0.4)
        puls(opt[1], 0.04, 0.9)
        l1 = MT('t = 6 h · 30', 40, WEISS, BOLD).move_to([x, 1.35, 0])
        self.play(FadeIn(l1, shift=UP * 0.15), aufleuchten(b2[0], GELB, 8), aufleuchten(b3[0], GELB, 8), run_time=self.rt(0.5, 7, wort="das sind"))
        self.bis_wort(7, "das sind")
        l1b = MT(f't = 6 h · 30 = {G("180 h")}', 40, WEISS, BOLD).move_to([x, 1.35, 0])
        self.play(ReplacementTransform(l1, l1b), run_time=self.rt(0.5, 8))
        # dann die Arbeit
        self.bis(8)
        l2 = MT('10 W · 180 h', 40, WEISS, BOLD).move_to([x, 0.45, 0])
        self.play(FadeIn(l2, shift=UP * 0.15), aufleuchten(b1[0], WEISS, 8), run_time=self.rt(0.5, 8, wort="das ergibt"))
        self.bis_wort(8, "das ergibt")
        l2b = MT(f'10 W · 180 h = {G("1800 Wh")}', 40, WEISS, BOLD).move_to([x, 0.45, 0])
        self.play(ReplacementTransform(l2, l2b), run_time=self.rt(0.5, 8, wort="also"))
        self.bis_wort(8, "also")
        l3 = MT(f'= {G("1,8 kWh")}', 44, WEISS, HEAVY).move_to([x, -0.45, 0])
        self.play(FadeIn(l3, shift=UP * 0.15), run_time=self.rt(0.5, 9))
        schweben(VGroup(f, l1b, l2b, l3), 0.02, 0.45)
        # Kosten mit dem Beispielwert
        self.bis_wort(9, "dreißig")
        b4 = badge(f'{C("30 Rp.")} oder {C("30 ct")} je kWh', NAVY2, WEISS, 28, markup=True).move_to([xl, -2.45, 0])
        b4[0].set_stroke(GRAU, 3)
        bb = badge("Beispielwert", ROT_HELL, WEISS, 24).move_to([xl, -3.2, 0])
        self.play(FadeIn(b4, scale=1.15), FadeIn(bb, scale=1.2), run_time=self.rt(0.5, 9, wort="kostet"))
        wackeln(bb, 0.03, 0.9)
        self.bis_wort(9, "kostet")
        l4 = MT('1,8 kWh · 30 Rp./kWh', 36, WEISS, BOLD).move_to([x, -1.45, 0])
        self.play(FadeIn(l4, shift=UP * 0.15), run_time=self.rt(0.5, 9, wort="vierundfünfzig"))
        self.bis_wort(9, "vierundfünfzig")
        erg = ergebnis("54 Rp. oder 54 ct", 46).move_to([x, -2.75, 0])
        alle_updater_weg(opt[1])
        self.play(ReplacementTransform(opt[1], erg), run_time=self.rt(0.5, 10))
        puls(erg, 0.03, 0.9)
        # Hattest du es richtig?
        self.bis(10)
        hk = haken([x + 2.6, -0.45, 0], 0.45, GRUEN, 9)
        self.play(Create(hk), run_time=0.4)
        puls(hk, 0.08, 0.9)
        self.ende()
