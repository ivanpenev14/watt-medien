"""Erzeugt die make_short2-Configs fuer die Shorts zu «Magnetfeld und Spule» 22-a/b (youtube, tiktok, instagram)
und setzt die Zeiten mit short_timing. Aufruf: python3 bau_cfg.py [a] [b]  (ohne Angabe: beide)."""
import json, subprocess, copy, sys
S = "/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad"
V = S + "/kanal/video22"
R = S + "/v22/media/videos/video22_magnetfeld/1440p60/"          # Filmteile, nur lesen
RS = S + "/v22/media_shorts/videos/video22_shorts/1440p60/"      # eigene Short-Szene
W = S + "/kanal/werkzeuge/short_timing.py"
O = V + "/shorts"
S1, S8 = R + "Szene01.mp4", R + "Szene08.mp4"   # Schrottplatz-Teile, beide ohne Kapitelmarke im Bild
SB = RS + "ShortDurchflutung.mp4"
GANZ = {"z": 1.0, "cx": 960, "cy": 540}
basis = {
 # 22-a aus Filmteilen: Szene01 (Waschbär mit Dose, Scheibe ohne Haken/Greifer, Klack, Auto hoch, Frage),
 # Szene08 ab 22 s (Schnittbild Spule im Eisentopf, Strom an, Blech schliesst den Weg, Strom aus, Auto fällt, Merksatz).
 # Zeiten: Bild = Ton + 0,25 s. Abgleich Short/Film (Short-Zeit <-> Szenenzeit):
 #   hängt 5,60 <-> S1 8,50; Haken 8,04 <-> 12,22; Greifer 8,90 <-> 13,26; schaltet 10,39 <-> 14,65; Klack-Bild 12,25 <-> 16,50;
 #   hebt 14,36 <-> 22,33; Was 16,99 <-> 27,10; Spule 20,09 <-> S8 23,69; Topf 21,03 <-> 24,63; Fließt 22,59 <-> 26,09;
 #   Magneten 25,30 <-> 29,11; schließt 27,28 <-> 31,25; Magnet hält 29,65 <-> 33,52; bricht 32,41 <-> 37,17;
 #   Auto fällt 34,35 <-> Klack-Bild 39,05; Ein Elektromagnet 35,14 <-> 43,51.
 "a": dict(
  segments=[[S1, 3.4, 8.3, 0], [S1, 7.85, 10.25, 0, 0.3], [S1, 11.5, 14.0, 0, 0.3], [S1, 14.05, 18.15, 0], [S1, 21.2, 24.2, 0, 0.3],
            [S1, 27.0, 28.9, 0, 0.35], [S8, 22.5, 35.1, 0, 0.35], [S8, 36.1, 39.8, 0, 0.3], [S8, 43.4, 47.2, 0, 0.3],
            [S1, 19.3, 23.3, 0, 0.4], [S8, 40.0, 43.3, 0, 0.4], [S1, 3.4, 10.26, 0, 0.4]],
  rahmen=[GANZ] * 12,
  tag="WATT?! · ALLTAGSRÄTSEL", titel="Der Kran hebt ein Auto:\\NWas hält es fest?",
  hook={"text": "Kein Haken?!", "bis": 1.1},
  cover={"bild": [S1, 23.3], "gross": "Kein Haken?!", "band": "Was hält das Auto fest?", "out": O + "/video22_short22-a_kran_cover.jpg"},
  captions=[[0, 0, "Ein Waschbär trägt nachts\\Neine leere Dose über den Schrottplatz."],
            [0, 0, "Über ihm hängt die Scheibe eines Krans,\\Nohne Haken und ohne Greifer."],
            [0, 0, "Der Kran schaltet ein,\\Nund die Dose klebt an der Scheibe."], [0, 0, "Dann hebt die Scheibe\\Nein ganzes Auto hoch."],
            [0, 0, "Was hält da das Auto fest?", "Gelb"], [0, 0, "In der Scheibe steckt eine Spule\\Nin einem Topf aus Eisen."],
            [0, 0, "Fließt Strom durch die Spule,\\Nwird der Topf zum Magneten."], [0, 0, "Das Autoblech schließt\\Nden Weg der Feldlinien,"],
            [0, 0, "und der Magnet hält es fest."], [0, 0, "Ohne Strom bricht das Feld zusammen,\\Nund das Auto fällt."],
            [0, 0, "Ein Elektromagnet hält also nur,\\Nsolange Strom fließt.", "Gelb"],
            [0, 0, "Hast du so einen Kran\\Nschon einmal gesehen?", "Gelb"], [0, 0, "Schreib es in die Kommentare."]],
  plan={"captions": [[0, 0], [1, 2], [3, 4], [5, 5], [6, 6], [7, 7], [8, 9], [10, 10], [11, 11], [12, 13], [14, 15], [16, 16], [17, 17]],
        "cta": 18, "abo": 19},
  cta="Die ganze Erklärung auf YouTube:\\N▶ Magnetfeld und Spule", name="video22_short22-a_kran"),
 "b": dict(
  segments=[[SB, 0, 48.05, 0]], rahmen=[{"z": 0.92, "cx": 960, "cy": 540}],
  tag="WATT?! · PRÜFUNGSRELEVANT", titel="Durchflutung:\\N120, 300 oder 1200 A?",
  hook={"text": "600 · 0,5 A", "bis": 1.1},
  cover={"bild": [SB, 13.9], "gross": "Wie groß?", "band": "Prüfungsfrage!", "out": O + "/video22_short22-b_pruefungsfrage-durchflutung_cover.jpg"},
  captions=[[0, 0, "Prüfungsfrage: Eine Spule\\Nhat 600 Windungen."], [0, 0, "Der Strom beträgt 0,5 A."],
            [0, 0, "Wie groß ist die Durchflutung?"], [0, 0, "120, 300 oder 1200 A?", "Gelb"],
            [0, 0, "Halte kurz an und rechne.", "Gelb"], [0, 0, "Es sind 300 A.", "Gelb"],
            [0, 0, "Die Durchflutung ist\\NWindungszahl mal Strom."], [0, 0, "Theta ist N mal I."],
            [0, 0, "600 mal 0,5 A,\\Ndas ergibt 300 A."], [0, 0, "Wer teilt statt multipliziert,\\Nlandet bei 1200 A."],
            [0, 0, "Hattest du es richtig?", "Gelb"], [0, 0, "Schreib es in die Kommentare."]],
  plan={"captions": [[0, 0], [1, 1], [2, 2], [3, 4], [5, 5], [6, 6], [7, 7], [8, 8], [9, 10], [11, 12], [13, 13], [14, 14]],
        "cta": 15, "abo": 16, "frage_ende": 5, "antwort": 6},
  cta="Die ganze Erklärung auf YouTube:\\N▶ Magnetfeld und Spule", name="video22_short22-b_pruefungsfrage-durchflutung"),
}
welche = [a for a in sys.argv[1:] if a in basis] or list(basis)
for k in welche:
    b = basis[k]
    cfg = {kk: b[kk] for kk in ("segments", "rahmen", "tag", "titel", "hook", "cover", "captions")}
    cfg["extras"] = [[0, 0, "CTA", b["cta"]], [0, 0, "Stempel", "Abonnieren"]]
    cfg["endkarte"] = {"ab": 0, "video": "Magnetfeld und Spule", "zeile": "Ganzes Video auf YouTube"}
    cfg["audio"] = V + f"/stimme_shorts/short22-{k}.wav"
    cfg["out"] = O + f"/{b['name']}.mp4"
    cfg["ass"] = O + f"/ass/{b['name']}_youtube.ass"
    cfg["varianten"] = ["youtube"]
    p = O + f"/cfg/short22-{k}_youtube.json"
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
    print(k, "youtube: CTA", cta_start, "Abo/Endkarte", abo, "Dauer", round(dauer, 2), "Countdown", cfg.get("countdown"))
    for c in caps:
        print("   ", c[0], c[1], c[2].replace("\\N", " / "))
    for v in ("tiktok", "instagram"):
        c2 = copy.deepcopy(cfg)
        c2["audio"] = V + f"/stimme_shorts/short22-{k}_folg.wav"
        c2["varianten"] = [v]
        c2["ass"] = O + f"/ass/{b['name']}_{v}.ass"
        c2["extras"][1][3] = "Folgen"
        json.dump(c2, open(O + f"/cfg/short22-{k}_{v}.json", "w"), ensure_ascii=False, indent=1)
