"""Watt?! Video 16 (Kondensator), neue Stellen nach Ivan 8.12.: Lämpchen ersetzt durch «Schlag trotz gezogenem Stecker».
Szene01 = Einstieg (0:00), Szene02 = Intro, Szene09 = Auflösung (wird im Final ab 378,25 s eingesetzt, 1,5 s Vorlauf).
Rendern: WATT_CUES=stimme/cues_film.json /root/watt-venv/bin/manim -r 2560,1440 --fps 60 video16_neu.py Szene01 ...
"""
import sys
sys.path.insert(0, "/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad/kanal/video18")
from video18_teile import *  # noqa: F401,F403

PLATINE = "#1F5C46"
PLATINE_R = "#3FA37A"
ELKO = "#2C5A8C"


def steckdose(mitte, s=1.0):
    """Steckdose von vorn (T13-Stil wie im übrigen Video)."""
    return stecker_icon(s).move_to(mitte)


def netzteil(mitte, b=4.4, h=2.6, text="Netzteil"):
    g = VGroup()
    g.gehaeuse = RoundedRectangle(width=b, height=h, corner_radius=0.18, stroke_color=WEISS, stroke_width=4,
                                  fill_color=NAVY2, fill_opacity=1).move_to(mitte)
    g.deckel = RoundedRectangle(width=b - 0.16, height=h - 0.16, corner_radius=0.14, stroke_width=0,
                                fill_color="#1B3A58", fill_opacity=1).move_to(mitte)
    g.name = T(text, 34, WEISS, BOLD).move_to(mitte)
    g.schrauben = VGroup(*[VGroup(Circle(0.11, stroke_color=METALL, stroke_width=3, fill_color=NAVY, fill_opacity=1),
                                  Line(LEFT * 0.08, RIGHT * 0.08, stroke_color=METALL, stroke_width=3)).move_to(
        np.array(mitte) + P(sx * (b / 2 - 0.3), sy * (h / 2 - 0.3))) for sx in (-1, 1) for sy in (-1, 1)])
    g.add(g.gehaeuse, g.deckel, g.name, g.schrauben)
    g.links = g.gehaeuse.get_left()
    return g


def elko(mitte, h=1.6, b=0.75, beschriftung=True, minus_links=False):
    m = np.array(mitte, dtype=float)
    sg = -1 if minus_links else 1
    koerper = RoundedRectangle(width=b, height=h, corner_radius=0.12, stroke_color=WEISS, stroke_width=3,
                               fill_color=ELKO, fill_opacity=1).move_to(m)
    deckel = Ellipse(width=b, height=0.22, stroke_color=WEISS, stroke_width=3, fill_color=METALL_D, fill_opacity=1
                     ).move_to(m + UP * h / 2)
    streifen = Rectangle(width=0.16, height=h - 0.3, stroke_width=0, fill_color=METALL, fill_opacity=1
                         ).move_to(m + sg * RIGHT * (b / 2 - 0.15))
    minus = T("−", 22, NAVY, HEAVY).move_to(streifen.get_top() + DOWN * 0.18)
    beine = VGroup(Line(m + P(-0.17, -h / 2), m + P(-0.17, -h / 2 - 0.4)),
                   Line(m + P(0.17, -h / 2), m + P(0.17, -h / 2 - 0.4))).set_stroke(METALL, 4)
    g = VGroup(beine, koerper, streifen, minus, deckel)
    if beschriftung:
        schrift = VGroup(T("470 µF", max(16, int(22 * h / 1.6)), WEISS, HEAVY),
                         T("400 V", max(14, int(18 * h / 1.6)), GELB, BOLD)).arrange(DOWN, buff=0.05)
        schrift.rotate(PI / 2).move_to(m - sg * RIGHT * 0.1)
        g.add(schrift)
    g.plus = m + P(-0.17 * sg, -h / 2 - 0.4)
    g.minus = m + P(0.17 * sg, -h / 2 - 0.4)
    g.m = m
    return g


def blitz(mitte, g=1.0, farbe=GELB):
    return blitz_form(g, farbe).move_to(mitte)


def akku(mitte, s=1.0):
    k = RoundedRectangle(width=1.3 * s, height=0.6 * s, corner_radius=0.08 * s, stroke_color=WEISS, stroke_width=3,
                         fill_color=NAVY2, fill_opacity=1)
    pol = Rectangle(width=0.1 * s, height=0.26 * s, stroke_width=0, fill_color=WEISS, fill_opacity=1).next_to(k, RIGHT, 0)
    fuell = Rectangle(width=0.9 * s, height=0.38 * s, stroke_width=0, fill_color=GRUEN, fill_opacity=0.85).move_to(k)
    return VGroup(k, pol, fuell, T("Akku", int(20 * s), NAVY, HEAVY).move_to(k)).move_to(mitte)


def stecker_mit_kabel(spitze, s=1.0):
    """Stecker von der Seite: Körper + zwei Stifte nach links (spitze = Stiftende)."""
    sp = np.array(spitze, dtype=float)
    koerper = RoundedRectangle(width=0.7 * s, height=0.55 * s, corner_radius=0.1 * s, stroke_color=WEISS, stroke_width=3,
                               fill_color=NAVY2, fill_opacity=1).move_to(sp + RIGHT * (0.3 + 0.35) * s)
    stifte = VGroup(Line(sp + UP * 0.12 * s, sp + UP * 0.12 * s + RIGHT * 0.3 * s),
                    Line(sp + DOWN * 0.12 * s, sp + DOWN * 0.12 * s + RIGHT * 0.3 * s)).set_stroke(METALL, 5)
    g = VGroup(stifte, koerper)
    g.hinten = koerper.get_right()
    return g


def handy(mitte, s=1.0):
    k = RoundedRectangle(width=0.8 * s, height=1.45 * s, corner_radius=0.14 * s, stroke_color=WEISS, stroke_width=3,
                         fill_color=NAVY2, fill_opacity=1)
    bild = RoundedRectangle(width=0.62 * s, height=1.12 * s, corner_radius=0.06 * s, stroke_width=0,
                            fill_color="#163A2C", fill_opacity=1)
    return VGroup(k, bild, T("Watt?!", int(14 * s), GELB, HEAVY).move_to(bild)).move_to(mitte)


def waschmaschine(mitte, s=1.0):
    k = RoundedRectangle(width=1.4 * s, height=1.55 * s, corner_radius=0.14 * s, stroke_color=WEISS, stroke_width=3,
                         fill_color=NAVY2, fill_opacity=1)
    tuer = Circle(0.45 * s, stroke_color=METALL, stroke_width=5, fill_color="#1E4F78", fill_opacity=1).move_to(k.get_center() + DOWN * 0.13 * s)
    knopf = Dot(radius=0.07 * s, color=GELB).move_to(k.get_corner(UL) + P(0.25 * s, -0.2 * s))
    return VGroup(k, tuer, knopf).move_to(mitte)


def netzteil_icon(mitte, s=1.0):
    k = RoundedRectangle(width=1.2 * s, height=0.8 * s, corner_radius=0.1 * s, stroke_color=WEISS, stroke_width=3,
                         fill_color=NAVY2, fill_opacity=1)
    stifte = VGroup(Line(LEFT * 0.6 * s + UP * 0.15 * s, LEFT * 0.85 * s + UP * 0.15 * s),
                    Line(LEFT * 0.6 * s + DOWN * 0.15 * s, LEFT * 0.85 * s + DOWN * 0.15 * s)).set_stroke(METALL, 4)
    return VGroup(stifte, k).move_to(mitte)


def kondensator_symbol(mitte, s=1.0, farbe=WEISS):
    m = np.array(mitte, dtype=float)
    return VGroup(Line(m + P(-0.14 * s, 0.55 * s), m + P(-0.14 * s, -0.55 * s)),
                  Line(m + P(0.14 * s, 0.55 * s), m + P(0.14 * s, -0.55 * s)),
                  Line(m + P(-0.9 * s, 0), m + P(-0.14 * s, 0)),
                  Line(m + P(0.14 * s, 0), m + P(0.9 * s, 0))).set_stroke(farbe, 6)


def anzeige(mitte, wert, b=2.3, h=1.1):
    """Messgerät-Anzeige mit Zahl (V) und + / − an den Buchsen."""
    k = RoundedRectangle(width=b, height=h, corner_radius=0.16, stroke_color=WEISS, stroke_width=4,
                         fill_color=NAVY2, fill_opacity=1).move_to(mitte)
    zahl = always_redraw(lambda: T(f"{wert.get_value():.0f} V", 46, GELB, HEAVY).move_to(k.get_center() + UP * 0.08))
    plus = np.array(mitte) + P(-0.45, -h / 2 - 0.35)
    minus = np.array(mitte) + P(0.45, -h / 2 - 0.35)
    buchsen = VGroup(Circle(0.1, stroke_color=ROT_HELL, stroke_width=4).move_to(plus),
                     Circle(0.1, stroke_color=WEISS, stroke_width=4).move_to(minus))
    g = VGroup(k, zahl, buchsen, polung(plus + RIGHT * 0.25 + DOWN * 0.02, minus + RIGHT * 0.25 + DOWN * 0.02, WEISS, 22))
    g.plus, g.minus = plus, minus
    return g


def kessel(mitte, s=1.0):
    k = RoundedRectangle(width=1.6 * s, height=0.8 * s, corner_radius=0.38 * s, stroke_color=WEISS, stroke_width=3,
                         fill_color=NAVY2, fill_opacity=1).move_to(mitte)
    m = np.array(mitte, dtype=float)
    uhr = Circle(0.24 * s, stroke_color=WEISS, stroke_width=3, fill_color=NAVY, fill_opacity=1).move_to(m + UP * 0.72 * s)
    stiel = Line(m + UP * 0.4 * s, m + UP * 0.48 * s, stroke_color=WEISS, stroke_width=3)
    zeiger = Line(uhr.get_center(), uhr.get_center() + P(0.14, 0.12) * s, stroke_color=ROT_HELL, stroke_width=4)
    fuesse = VGroup(Line(m + P(-0.45, -0.4) * s, m + P(-0.45, -0.58) * s), Line(m + P(0.45, -0.4) * s, m + P(0.45, -0.58) * s)
                    ).set_stroke(WEISS, 3)
    return VGroup(fuesse, k, stiel, uhr, zeiger)


# --- Szene 1: Einstieg (Kaltstart) --------------------------------------------------------------------------------
class Szene01(WattScene):
    def construct(self):
        sd = steckdose([-5.2, 0.45, 0], 2.0)
        nt = netzteil([1.2, 0.45, 0], 5.4, 3.3)
        st = stecker_mit_kabel(sd.get_right() + LEFT * 0.4, 1.15)
        kabel = always_redraw(lambda: leitung(st[1].get_right(), nt.links + DOWN * 0.6, WEISS, 0.5, 5))
        self.add(sd, kabel, st, nt)
        schweben(nt, 0.03, 0.4)
        # Stecker draussen, seit einer Minute
        self.bis_wort(0, "Stecker")
        self.play(st.animate.shift(P(1.2, -2.0)), run_time=self.rt(0.8, 0, wort="seit"), rate_func=smooth)
        kz = kreuz(sd.get_right() + P(0.4, -0.75), 0.3)
        self.play(Create(kz), run_time=0.3)
        puls(kz, 0.06, 0.9)
        self.bis_wort(0, "Minute")
        uhr_b = badge("seit 1 min ausgesteckt", GELB, NAVY, 32).move_to(P(-4.0, -2.75))
        self.play(FadeIn(uhr_b, scale=1.2), run_time=self.rt(0.4, 1))
        puls(uhr_b, 0.04, 0.8)
        # aufschrauben: Schrauben drehen sich raus, Deckel weg, Platine sichtbar
        self.bis_wort(1, "schraubst")
        for f in nt.get_family():
            f.clear_updaters()
        innen = VGroup()
        pl = RoundedRectangle(width=4.9, height=2.8, corner_radius=0.1, stroke_color=PLATINE_R, stroke_width=3,
                              fill_color=PLATINE, fill_opacity=1).move_to(nt.gehaeuse)
        gl = VGroup(RoundedRectangle(width=0.9, height=0.6, corner_radius=0.06, stroke_color=WEISS, stroke_width=2,
                                     fill_color=NAVY, fill_opacity=1), T("Gleich-\nrichter", 14, WEISS, BOLD)
                    ).move_to(pl.get_center() + P(-1.4, -0.35))
        gl[1].move_to(gl[0])
        ek = elko(pl.get_center() + P(0.7, 0.25), 1.6, 0.75)
        bahnen = VGroup(Line(pl.get_left() + RIGHT * 0.1 + UP * (gl.get_center()[1] - pl.get_center()[1]), gl.get_left()),
                        Line(gl.get_right(), [ek.plus[0], gl.get_center()[1], 0]), Line([ek.plus[0], gl.get_center()[1], 0], ek.plus),
                        Line(ek.minus, [ek.minus[0], pl.get_bottom()[1] + 0.25, 0]),
                        Line([ek.minus[0], pl.get_bottom()[1] + 0.25, 0], [pl.get_right()[0] - 0.3, pl.get_bottom()[1] + 0.25, 0])
                        ).set_stroke(GELB, 3, 0.7)
        innen.add(pl, bahnen, gl, ek)
        self.add(innen)
        self.bring_to_front(nt.deckel, nt.name, nt.schrauben)
        self.play(*[Rotate(s, PI, run_time=0.7) for s in nt.schrauben], run_time=self.rt(0.7, 1, wort="Netzteil"))
        self.bis_wort(1, "Werkstattlampe")
        self.play(FadeOut(nt.schrauben), VGroup(nt.deckel, nt.name).animate.shift(UP * 3.2).set_opacity(0),
                  run_time=self.rt(0.8, 1, wort="berührst"), rate_func=smooth)
        self.remove(nt.deckel, nt.name)
        schweben(innen, 0.03, 0.4)
        # beruehrst die Platine -> Schlag
        self.bis_wort(1, "berührst")
        zeig = Arrow(ek.get_right() + P(1.9, 1.1), ek.get_right() + P(0.25, 0.25), buff=0, stroke_width=7,
                     color=WEISS, max_tip_length_to_length_ratio=0.18)
        self.play(GrowArrow(zeig), run_time=self.rt(0.4, 1, wort="zuckt"))
        self.bis_wort(1, "zuckt")
        bl = VGroup(blitz(ek.get_right() + P(0.9, 0.7), 0.9), blitz(ek.get_right() + P(1.5, 0.1), 0.6).rotate(0.5))
        schlag = badge("Schlag!", ROT_HELL, WEISS, 44).move_to(P(5.1, 2.85))
        self.play(FadeIn(bl, scale=1.6), FadeIn(schlag, scale=1.4), self.camera.frame.animate.scale(0.97),
                  run_time=0.25)
        self.play(self.camera.frame.animate.scale(1 / 0.97), run_time=0.25)
        flimmern(bl, 0.4, 1.0, 3.0, stroke=False, fill=True)
        wackeln(schlag, 0.06, 1.4)
        # kein Akku, kein Kabel
        self.bis_wort(2, "Akku")
        ak = akku(P(1.6, -2.75), 1.2)
        akx = kreuz(ak.get_center(), 0.42)
        self.play(FadeIn(ak, shift=UP * 0.2), run_time=0.35)
        self.play(Create(akx), run_time=self.rt(0.35, 2, wort="Kabel"))
        puls(VGroup(ak, akx), 0.04, 0.9)
        self.bis_wort(2, "Kabel")
        self.play(kz.animate.scale(1.6), Indicate(st, color=ROT_HELL), run_time=self.rt(0.6, 3))
        self.rhetorische_frage(3)
        self.ende()


# --- Szene 2: Intro --------------------------------------------------------------------------------------------
class Szene02(WattScene):
    def construct(self):
        logo = self.logo_intro(k_weiter=1)
        self.bis(1)
        self.play(logo.animate.scale(0.3).move_to([0, 2.85, 0]), run_time=self.rt(0.8, 1, 0.3), rate_func=smooth)
        self.bis_wort(1, "Kondensator")
        titel = T("Der Kondensator", 92, GELB, HEAVY).move_to([0, 1.15, 0])
        self.play(Write(titel), run_time=self.rt(0.8, 2))
        schweben(titel, 0.035, 0.45)
        y = -1.15
        self.bis_wort(2, "Bauteil")
        ks = kondensator_symbol([-4.9, y, 0], 0.9)
        self.play(Create(ks), run_time=0.5)
        schweben(ks, 0.04, 0.5)
        self.bis_wort(2, "Ladung")
        lb = badge("speichert Ladung", CYAN, NAVY, 30).move_to([-4.9, y - 1.05, 0])
        self.play(FadeIn(lb, scale=1.2), run_time=0.4)
        puls(lb, 0.04, 0.8)
        icons = [(netzteil_icon([-1.7, y, 0], 1.2), "Netzteil"), (handy([1.2, y, 0], 1.0), "Handy"),
                 (waschmaschine([4.3, y, 0], 1.0), "Waschmaschine")]
        for i, (ic, wort) in enumerate(icons):
            self.bis_wort(2, wort)
            self.play(FadeIn(ic, shift=UP * 0.25), run_time=self.rt(0.45, 3) if i == 2 else 0.45)
            schweben(ic, 0.04, 0.45, phase=i * 0.7)
        nt_ic = icons[0][0]
        self.bis_wort(3, "Schlag")
        bl = blitz(nt_ic.get_center() + P(0.9, 0.75), 0.55)
        fz = T("?", 64, GELB, HEAVY).next_to(bl, RIGHT, 0.08)
        self.play(FadeIn(bl, scale=1.5), FadeIn(fz, scale=1.3), run_time=0.35)
        flimmern(bl, 0.5, 1.0, 2.0, stroke=False, fill=True)
        wackeln(fz, 0.08, 1.0)
        self.bis_wort(3, "Netzteil")
        warn = badge("Netzteil nicht gleich aufschrauben!", ROT_HELL, WEISS, 32).move_to([-1.0, -3.05, 0])
        self.play(FadeIn(warn, shift=UP * 0.2), run_time=self.rt(0.5, 4))
        puls(warn, 0.035, 0.8)
        self.ende()


# --- Szene 9: Aufloesung (im Final ab 378,25 s, Vorlauf 1,5 s mit originalem «Und jetzt die Auflösung.») --------
class Szene09(WattScene):
    def construct(self):
        self.wait(0.25)
        self.kapitel("Auflösung: der Elko hält die Spannung", run_time=0.6)
        y0 = 0.5
        y_top, y_r, y_g = 2.35, y0 - 1.65, y0 - 2.75
        sd = steckdose([-6.0, y0, 0], 1.3)
        st = stecker_mit_kabel(sd.get_right() + LEFT * 0.3, 0.9)
        gl = VGroup(RoundedRectangle(width=1.6, height=1.0, corner_radius=0.1, stroke_color=WEISS, stroke_width=3,
                                     fill_color=NAVY2, fill_opacity=1), T("Gleich-\nrichter", 24, WEISS, BOLD)).move_to([-2.9, y0, 0])
        gl[1].move_to(gl[0])
        ek = elko([0.3, y0 + 0.15, 0], 2.3, 1.0, minus_links=True)
        x_ab = 1.6                      # Abstieg der Plusleitung rechts vom Elko
        x_r, x_vm = 3.0, 4.9
        u = ValueTracker(0.0)
        an = anzeige([x_vm, y0 - 0.25, 0], u)
        kab = always_redraw(lambda: leitung(st[1].get_right(), gl.get_left(), WEISS, 0.45, 5))
        gx = gl.get_center()[0]
        plus_l = VGroup(Line([gx, y0 + 0.5, 0], [gx, y_top, 0]), Line([gx, y_top, 0], [x_ab, y_top, 0]),
                        Line([x_ab, y_top, 0], [x_ab, y_r, 0]), Line([x_ab, y_r, 0], [ek.plus[0], y_r, 0]),
                        Line([ek.plus[0], y_r, 0], ek.plus)).set_stroke(ROT_HELL, 5)
        minus_l = VGroup(Line([gx, y0 - 0.5, 0], [gx, y_g, 0]), Line([gx, y_g, 0], [ek.minus[0], y_g, 0]),
                         Line([ek.minus[0], y_g, 0], ek.minus)).set_stroke(GRAU, 5)
        mess = VGroup(Line([x_ab, y_r, 0], [an.plus[0], y_r, 0]), Line([an.plus[0], y_r, 0], an.plus)).set_stroke(ROT_HELL, 4)
        mess_m = VGroup(Line([ek.minus[0], y_g, 0], [an.minus[0], y_g, 0]), Line([an.minus[0], y_g, 0], an.minus)).set_stroke(GRAU, 4)
        pol_ek = polung(ek.plus + P(0.22, 0.1), ek.minus + P(-0.22, 0.1), WEISS, 24)
        # Satz 0: Netzteil von innen
        self.bis_wort(0, "Netzteil")
        self.play(FadeIn(sd), FadeIn(st), run_time=0.4)
        self.add(kab)
        self.bis_wort(0, "Gleichrichter")
        self.play(FadeIn(gl, shift=UP * 0.2), run_time=0.4)
        puls(gl, 0.02, 0.6)
        self.bis_wort(0, "Elko")
        self.play(Create(plus_l), Create(minus_l), FadeIn(ek, shift=UP * 0.2), FadeIn(pol_ek), run_time=self.rt(0.7, 0, wort="geladen"))
        schweben(ek, 0.03, 0.4, phase=0.5)
        self.bis_wort(0, "geladen")
        self.play(FadeIn(an, shift=LEFT * 0.2), Create(mess), Create(mess_m), run_time=0.45)
        self.play(u.animate.set_value(325), run_time=self.rt(1.4, 1), rate_func=smooth)
        puls(an[0], 0.03, 0.8)
        # Satz 1: Stecker raus, Ladung bleibt
        self.bis_wort(1, "Stecker")
        self.play(st.animate.shift(P(0.9, -1.8)), run_time=self.rt(0.6, 1, wort="behält"), rate_func=smooth)
        kz = kreuz(sd.get_right() + P(0.3, -0.6), 0.25)
        self.play(Create(kz), run_time=0.25)
        puls(kz, 0.06, 0.9)
        self.bis_wort(1, "Ladung")
        noch = badge("noch geladen", GELB, NAVY, 28).move_to([ek.m[0], 1.85, 0])
        self.play(FadeIn(noch, scale=1.2), run_time=self.rt(0.4, 2))
        puls(noch, 0.05, 0.9)
        # Satz 2: Entladewiderstand zu gross oder kaputt, Spannung sinkt langsam
        self.bis_wort(2, "Entladewiderstand")
        ym = (y_r + y_g) / 2
        rw = widerstand([x_r, ym, 0], 0.75, 0.3).set_stroke(WEISS, 4)
        r_lt = VGroup(Line([x_r, y_r, 0], rw.get_top()), Line(rw.get_bottom(), [x_r, y_g, 0])).set_stroke(WEISS, 4)
        r_lbl = T("Entlade-\nwiderstand", 22, WEISS, BOLD).next_to(rw, RIGHT, 0.18)
        self.play(FadeIn(rw), Create(r_lt), FadeIn(r_lbl), run_time=0.45)
        self.bis_wort(2, "kaputt")
        rk = kreuz(rw.get_center(), 0.3)
        self.play(Create(rk), run_time=0.3)
        puls(rk, 0.06, 1.0)
        self.bis_wort(2, "sinkt")
        langsam = badge("sinkt nur langsam", CYAN, NAVY, 26).move_to([x_vm, y0 + 0.85, 0])
        self.play(FadeIn(langsam, scale=1.2), run_time=0.35)
        self.play(u.animate.set_value(318), run_time=self.rt(3.2, 3), rate_func=linear)
        # Satz 3: beruehren -> Entladung ueber dich, fast 25 Joule
        self.bis_wort(3, "Platine")
        zeig = Arrow([-1.9, 1.7, 0], [-0.35, 0.75, 0], buff=0, stroke_width=7, color=WEISS, max_tip_length_to_length_ratio=0.18)
        self.play(GrowArrow(zeig), run_time=0.35)
        self.bis_wort(3, "entlädt")
        bl = VGroup(blitz([-0.85, 1.25, 0], 0.75), blitz([-0.95, 0.35, 0], 0.5).rotate(-0.5))
        self.play(FadeIn(bl, scale=1.6), u.animate.set_value(0), self.camera.frame.animate.scale(0.97), run_time=0.3)
        self.play(self.camera.frame.animate.scale(1 / 0.97), run_time=0.25)
        flimmern(bl, 0.35, 1.0, 3.0, stroke=False, fill=True)
        self.bis_wort(3, "25")
        jl = ergebnis("W ≈ 25 J", 46).move_to([4.6, -3.4, 0])
        fm = MT("½ · 470 µF · (325 V)²", 26, WEISS, BOLD).next_to(jl, LEFT, 0.3)
        self.play(FadeIn(jl, scale=1.2), FadeIn(fm), run_time=self.rt(0.5, 4))
        puls(jl, 0.04, 0.8)
        # Satz 4: Kessel unter Druck, Kompressor aus
        self.bis_wort(4, "Kessel")
        ks = kessel([-6.1, -3.3, 0], 0.85)
        druck = badge("steht noch unter Druck", CYAN, NAVY, 24).next_to(ks, RIGHT, 0.3).shift(UP * 0.05)
        self.play(FadeIn(ks, shift=UP * 0.2), run_time=0.4)
        wackeln(ks[-1], 0.15, 2.0)
        self.bis_wort(4, "Druck")
        self.play(FadeIn(druck, scale=1.2), run_time=0.35)
        puls(druck, 0.04, 0.8)
        # Ausblenden, danach folgt im Final «Zusammengefasst»
        self.warte_bis(self.t_satz(4, 1.0) + 0.25)
        alt = Group(*[m for m in self.mobjects if m is not self.hg and not isinstance(m, ValueTracker)])
        for m in alt.get_family():
            m.clear_updaters()
        self.play(FadeOut(alt), run_time=self.rt(0.45, 5, minimum=0.3))
        self.aufraeumen()
        self.ende()
