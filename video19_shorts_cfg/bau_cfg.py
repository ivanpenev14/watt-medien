"""Erzeugt die make_short2-Configs fuer 19-a/b/c (youtube, tiktok, instagram) und setzt die Zeiten mit short_timing."""
import json, subprocess, copy, sys
S = "/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad"
V = S + "/kanal/video19"
R = S + "/v19/media/videos/video19_schutzleiter/1440p60/"
RS = S + "/v19/media/videos/video19_shorts/1440p60/"
W = S + "/kanal/werkzeuge/short_timing.py"
basis = {
 "a": dict(
  segments=[[R + "Szene01.mp4", 0.0, 13.45, 0], [R + "Szene02.mp4", 4.8, 10.1, 0, 0.3], [R + "Szene03.mp4", 27.2, 30.1, 0, 0.3],
            [R + "Szene05.mp4", 9.2, 12.4, 0, 0.3], [R + "Szene05.mp4", 23.4, 25.2, 0, 0.3], [R + "Szene05.mp4", 30.2, 32.2, 0, 0.3],
            [R + "Szene04.mp4", 1.0, 4.0, 0, 0.3], [R + "Szene08.mp4", 36.0, 51.0, 0, 0.4]],
  rahmen=[{"z": 1.0, "cx": 960, "cy": 540}] * 8,
  tag="WATT?! · ALLTAGSRÄTSEL", titel="230 V am Gehäuse,\\Nund der Hund schläft?",
  hook={"text": "Klick?!", "bis": 1.1},
  cover={"bild": [R + "Szene01.mp4", 8.0], "gross": "Klick?!", "band": "230 V am Gehäuse", "out": V + "/shorts/short19-a_hund_cover.jpg"},
  captions=[[0, 0, "Der Hund schläft\\Nan der Waschmaschine."], [0, 0, "Drinnen löst sich ein Draht\\Nund berührt das Metallgehäuse."],
            [0, 0, "Jetzt stehen 230 V am Gehäuse.", "Gelb"], [0, 0, "Im Sicherungskasten macht es klick,\\Nund der Hund schläft einfach weiter."],
            [0, 0, "Gerettet hat ihn ein Draht, der sonst nie\\Netwas tut: der grün-gelbe Schutzleiter."], [0, 0, "Er verbindet das Gehäuse\\Nmit der Erde."],
            [0, 0, "Bei einem Fehler fließt der Strom\\Nüber ihn zurück,"], [0, 0, "und zwar so stark, dass die Sicherung\\Nsofort abschaltet."],
            [0, 0, "Weißt du, was ohne diesen Draht\\Npassiert wäre?", "Gelb"], [0, 0, "Schreib es in die Kommentare."]],
  plan={"captions": [[0, 0], [1, 1], [2, 2], [3, 4], [5, 6], [7, 7], [8, 8], [9, 10], [11, 12], [13, 13]], "cta": 14, "abo": 16},
  cta="Die ganze Erklärung auf YouTube:\\N▶ Schutzleiter", name="short19-a_hund"),
 "b": dict(
  segments=[[RS + "ShortFehlerstrom.mp4", 0, 52.49, 0]], rahmen=[{"z": 0.92, "cx": 960, "cy": 540}],
  tag="WATT?! · PRÜFUNGSRELEVANT", titel="Fehlerstrom:\\N20, 200 oder 2000 A?",
  hook={"text": "230 V · 1,15 Ω", "bis": 1.1},
  cover={"bild": [RS + "ShortFehlerstrom.mp4", 19.5], "gross": "? A", "band": "Prüfungsfrage!", "out": V + "/shorts/short19-b_pruefungsfrage-fehlerstrom_cover.jpg"},
  captions=[[0, 0, "Prüfungsfrage!", "Gelb"], [0, 0, "In einem Gerät berührt der Außenleiter\\Ndas Metallgehäuse."],
            [0, 0, "Die Spannung beträgt 230 V,\\Ndie Fehlerschleife hat 1,15 Ω."], [0, 0, "Wie groß ist der Fehlerstrom:\\N20 A, 200 A oder 2000 A?"],
            [0, 0, "Halte kurz an und rechne.", "Gelb"], [0, 0, "200 A", "Gelb"], [0, 0, "230 V / 1,15 Ω = 200 A"],
            [0, 0, "Ein Leitungsschutzschalter B16\\Nlöst spätestens bei 80 A sofort aus,"], [0, 0, "er schaltet hier also sofort ab."],
            [0, 0, "Hattest du es richtig?", "Gelb"], [0, 0, "Schreib es in die Kommentare."]],
  plan={"captions": [[0, 0], [1, 1], [2, 3], [4, 5], [6, 6], [7, 7], [8, 9], [10, 10], [11, 11], [12, 12], [13, 13]], "cta": 14, "abo": 16, "frage_ende": 6, "antwort": 7},
  cta="Die ganze Erklärung auf YouTube:\\N▶ Schutzleiter", name="short19-b_pruefungsfrage-fehlerstrom"),
 "c": dict(
  segments=[[RS + "ShortFoehn.mp4", 0, 51.24, 0]], rahmen=[{"z": 0.92, "cx": 960, "cy": 540}],
  tag="WATT?! · ALLTAGSRÄTSEL", titel="Föhn ohne Schutzleiter:\\Nist das gefährlich?",
  hook={"text": "Nur 2 Stifte?!", "bis": 1.1},
  cover={"bild": [RS + "ShortFoehn.mp4", 8.2], "gross": "2 Stifte", "band": "kein Schutzleiter?!", "out": V + "/shorts/short19-c_foehn_cover.jpg"},
  captions=[[0, 0, "Dein Föhn hat nur zwei Stifte\\Nam Stecker."], [0, 0, "Die Waschmaschine hat drei Kontakte."], [0, 0, "Dem Föhn fehlt also der Schutzleiter."],
            [0, 0, "Ist das gefährlich?", "Gelb"], [0, 0, "Die Waschmaschine hat\\Nein Metallgehäuse."],
            [0, 0, "Berührt innen ein Draht das Gehäuse,\\Ndann leitet der Schutzleiter den Strom ab,"], [0, 0, "und die Sicherung schaltet ab."],
            [0, 0, "Der Föhn ist anders gebaut,\\Ner hat eine doppelte Isolierung."], [0, 0, "Selbst wenn eine Isolierung versagt,\\Nhält die zweite,"],
            [0, 0, "und kein Teil, das du anfasst,\\Ngerät unter Spannung."], [0, 0, "Das ist die Schutzklasse II,", "Gelb"],
            [0, 0, "und du erkennst sie am Zeichen\\Nmit den zwei Quadraten."], [0, 0, "Nur vor Wasser schützt sie nicht:\\NDer Föhn gehört nie an die Badewanne."],
            [0, 0, "Findest du das Zeichen\\Nauf deinem Ladegerät?", "Gelb"], [0, 0, "Schreib es in die Kommentare."]],
  plan={"captions": [[0, 0], [1, 1], [2, 2], [3, 3], [4, 4], [5, 6], [7, 7], [8, 9], [10, 11], [12, 14], [15, 15], [16, 16], [17, 17], [18, 18], [19, 19]], "cta": 20, "abo": 22},
  cta="Die ganze Erklärung auf YouTube:\\N▶ Schutzleiter", name="short19-c_foehn"),
}
for k, b in basis.items():
    cfg = {kk: b[kk] for kk in ("segments", "rahmen", "tag", "titel", "hook", "cover", "captions")}
    cfg["extras"] = [[0, 0, "CTA", b["cta"]], [0, 0, "Stempel", "Abonnieren"]]
    cfg["endkarte"] = {"ab": 0, "video": "Schutzleiter", "zeile": "Ganzes Video auf YouTube"}
    cfg["audio"] = V + f"/stimme/short19-{k}.wav"
    cfg["out"] = V + f"/shorts/{b['name']}.mp4"
    cfg["ass"] = V + f"/shorts/ass/{b['name']}_youtube.ass"
    cfg["varianten"] = ["youtube"]
    p = V + f"/shorts/cfg/short19-{k}_youtube.json"
    json.dump(cfg, open(p, "w"), ensure_ascii=False, indent=1)
    out = subprocess.run(["python3", W, p, json.dumps(b["plan"])], capture_output=True, text=True)
    if out.returncode:
        print(k, "short_timing FEHLER", out.stderr[-600:]); continue
    cfg = json.load(open(p))
    cta_start = cfg["extras"][0][0]; abo = cfg["extras"][1][0]
    dauer = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", cfg["audio"]], capture_output=True, text=True).stdout) + 0.25
    cfg["extras"][1] = [abo, round(dauer + 2.0, 2), "Stempel", "Abonnieren"]
    ab = round(min(abo, dauer + 2.0 - 3.5), 2)   # Abspann mindestens 3,5 s sichtbar
    cfg["endkarte"]["ab"] = ab
    cfg["extras"][0][1] = round(ab - 0.1, 2)
    caps = cfg["captions"]
    for i in range(len(caps) - 1):               # Untertitel duerfen sich nicht ueberlappen
        if caps[i][1] > caps[i + 1][0] - 0.05:
            caps[i][1] = round(caps[i + 1][0] - 0.05, 2)
    json.dump(cfg, open(p, "w"), ensure_ascii=False, indent=1)
    print(k, "youtube: CTA", cta_start, "Abo/Endkarte", abo, "Dauer", round(dauer, 2))
    for v in ("tiktok", "instagram"):
        c2 = copy.deepcopy(cfg)
        c2["audio"] = V + f"/stimme/short19-{k}_folg.wav"
        c2["varianten"] = [v]
        c2["ass"] = V + f"/shorts/ass/{b['name']}_{v}.ass"
        c2["extras"][1][3] = "Folgen"
        json.dump(c2, open(V + f"/shorts/cfg/short19-{k}_{v}.json", "w"), ensure_ascii=False, indent=1)
