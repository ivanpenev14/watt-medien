"""Erzeugt die make_short2-Configs fuer die Shorts zum Weihnachtsspecial 20-a/b (youtube, tiktok, instagram)
und setzt die Zeiten mit short_timing. Aufruf: python3 bau_cfg.py [a] [b]  (ohne Angabe: beide)."""
import json, subprocess, copy, sys
S = "/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad"
V = S + "/kanal/video20"
R = S + "/v20/media/videos/video20_special/1440p60/"
RS = S + "/v20/media/videos/video20_special_shorts/1440p60/"
W = S + "/kanal/werkzeuge/short_timing.py"
O = V + "/shorts_special"
S1, S8 = R + "Szene01.mp4", R + "Szene08.mp4"
basis = {
 # 20-a aus Filmteilen: Szene01 (Haus, Frage, drei Moeglichkeiten), Szene08 (Aufloesung), zum Schluss noch einmal das Haus.
 # Zeiten: Bild = Ton + 0,25 s. Wortzeiten Short/Film abgeglichen (2000 Laempchen 4,9; jeden Abend 6,2; Kaffee 12,3;
 # Abendessen 14,1; Wochenende 17,1; 80 W 21,5; 80 W * 200 h 22,8; 16 kWh 24,6; 4.80 26,4; Tasse 27,3; ein Kaffee 29,0).
 "a": dict(
  segments=[[S1, 0.0, 6.0, 0], [S1, 8.2, 21.1, 0, 0.3], [S8, 16.9, 18.9, 0, 0.3], [S8, 22.75, 26.15, 0, 0.3], [S8, 26.7, 28.6, 0, 0.3],
            [S8, 31.2, 32.0, 0, 0.3], [S8, 37.7, 42.55, 0, 0.3], [S1, 0.0, 8.72, 0, 0.4]],   # Schluss: Haus bis 40,6 s (TikTok-Endkarte kommt erst 2,5 s vor Ende)
  # Aufloesung (Szene08): Faktor 1,05, das ganze Haus bleibt im Bild (1,3 schnitt das Haus am linken Rand an)
  rahmen=[{"z": 1.0, "cx": 960, "cy": 540}] * 3 + [{"z": 1.05, "cx": 985, "cy": 540}] * 4 + [{"z": 1.0, "cx": 960, "cy": 540}],
  tag="WATT?! · ALLTAGSRÄTSEL", titel="2000 Lämpchen am Haus:\\Nwas kostet der Strom?",
  hook={"text": "2000 Lämpchen", "bis": 1.1},
  cover={"bild": [S1, 4.4], "gross": "Wie teuer?", "band": "2000 Lämpchen am Haus", "out": O + "/short20-a_haus_cover.jpg"},
  captions=[[0, 0, "Das Haus gegenüber leuchtet\\Nseit Ende November wie ein Flughafen."], [0, 0, "2000 Lämpchen,\\Njeden Abend 5 Stunden lang."],
            [0, 0, "Was kostet das an Strom,\\Ndie ganze Saison?", "Gelb"], [0, 0, "So viel wie ein Kaffee,"],
            [0, 0, "so viel wie ein Abendessen\\Nim Restaurant,"], [0, 0, "oder so viel wie ein Wochenende\\Nim Hotel?"],
            [0, 0, "2000 LEDs brauchen zusammen\\Nnur 80 W."], [0, 0, "In 40 Tagen (200 Stunden)\\Nsind das 16 kWh."],
            [0, 0, "Und die kosten ungefähr so viel\\Nwie ein Kaffee.", "Gelb"], [0, 0, "Hättest du das gedacht?", "Gelb"],
            [0, 0, "Schreib es in die Kommentare."]],
  plan={"captions": [[0, 0], [1, 2], [3, 4], [5, 5], [6, 6], [7, 7], [8, 8], [9, 9], [10, 10], [11, 11], [12, 12]], "cta": 13, "abo": 14},
  cta="Die ganze Rechnung auf YouTube:\\N▶ Weihnachtsbeleuchtung", name="short20-a_haus"),
 "b": dict(
  segments=[[RS + "ShortLichtervorhang.mp4", 0, 55.86, 0]], rahmen=[{"z": 0.92, "cx": 960, "cy": 540}],
  tag="WATT?! · PRÜFUNGSRELEVANT", titel="Lichtervorhang:\\N0,18, 1,8 oder 18 kWh?",
  hook={"text": "10 W · 30 Tage", "bis": 1.1},
  cover={"bild": [RS + "ShortLichtervorhang.mp4", 18.0], "gross": "? kWh", "band": "Prüfungsfrage!", "out": O + "/short20-b_pruefungsfrage-lichtervorhang_cover.jpg"},
  captions=[[0, 0, "Prüfungsfrage: Ein Lichtervorhang\\Nmit LEDs hat eine Leistung von 10 W."], [0, 0, "Er leuchtet 6 Stunden am Tag,\\N30 Tage lang."],
            [0, 0, "Wie viel Energie braucht er\\Nin dieser Zeit?"], [0, 0, "0,18 kWh, 1,8 kWh\\Noder 18 kWh?", "Gelb"],
            [0, 0, "Halte kurz an und rechne.", "Gelb"], [0, 0, "Es sind 1,8 kWh.", "Gelb"],
            [0, 0, "6 Stunden mal 30 Tage,\\Ndas sind 180 Stunden."], [0, 0, "10 W mal 180 Stunden,\\Ndas ergibt 1800 Wh,"], [0, 0, "also 1,8 kWh."],
            [0, 0, "Bei 30 Rappen oder Cent je kWh kostet das\\Nnur 54 Rappen oder Cent."],
            [0, 0, "Hattest du es richtig?", "Gelb"], [0, 0, "Schreib es in die Kommentare."]],
  plan={"captions": [[0, 0], [1, 2], [3, 3], [4, 5], [6, 6], [7, 7], [8, 9], [10, 11], [12, 12], [13, 13], [14, 14], [15, 15]],
        "cta": 16, "abo": 17, "frage_ende": 6, "antwort": 7},
  cta="Die ganze Erklärung auf YouTube:\\N▶ Weihnachtsbeleuchtung", name="short20-b_pruefungsfrage-lichtervorhang"),
}
welche = [a for a in sys.argv[1:] if a in basis] or list(basis)
for k in welche:
    b = basis[k]
    cfg = {kk: b[kk] for kk in ("segments", "rahmen", "tag", "titel", "hook", "cover", "captions")}
    cfg["extras"] = [[0, 0, "CTA", b["cta"]], [0, 0, "Stempel", "Abonnieren"]]
    cfg["endkarte"] = {"ab": 0, "video": "Weihnachtsbeleuchtung", "zeile": "Ganzes Video auf YouTube"}
    cfg["audio"] = V + f"/stimme_special/short20-{k}.wav"
    cfg["out"] = O + f"/{b['name']}.mp4"
    cfg["ass"] = O + f"/ass/{b['name']}_youtube.ass"
    cfg["varianten"] = ["youtube"]
    p = O + f"/cfg/short20-{k}_youtube.json"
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
    for v in ("tiktok", "instagram"):
        c2 = copy.deepcopy(cfg)
        c2["audio"] = V + f"/stimme_special/short20-{k}_folg.wav"
        c2["varianten"] = [v]
        c2["ass"] = O + f"/ass/{b['name']}_{v}.ass"
        c2["extras"][1][3] = "Folgen"
        json.dump(c2, open(O + f"/cfg/short20-{k}_{v}.json", "w"), ensure_ascii=False, indent=1)
