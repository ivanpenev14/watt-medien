"""Erzeugt die make_short2-Configs fuer die Shorts zum Transformator 21-a/b (youtube, tiktok, instagram)
und setzt die Zeiten mit short_timing. Aufruf: python3 bau_cfg.py [a] [b]  (ohne Angabe: beide)."""
import json, subprocess, copy, sys
S = "/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad"
V = S + "/kanal/video21"
R = S + "/v21/media/videos/video21_transformator/1440p60/"
RS = S + "/v21/media/videos/video21_shorts/1440p60/"
W = S + "/kanal/werkzeuge/short_timing.py"
O = V + "/shorts"
S1, S8 = R + "Szene01.mp4", RS + "Szene08Short.mp4"   # Szene 8 ohne Kapitelmarke (Szene08Short in video21_shorts.py)
GANZ = {"z": 1.0, "cx": 960, "cy": 540}
basis = {
 # 21-a aus Filmteilen: Szene01 (Fuchs, Kasten brummt, Tag und Nacht, innen dreht sich nichts, Frage),
 # Szene08 (Blick in den Kasten, Magnetostriktion, 50 Hz -> 100 Bewegungen -> 100 Hz), Schluss noch einmal Fuchs und Kasten.
 # Zeiten: Bild = Ton + 0,25 s. Abgleich Short/Film (Short-Zeit <-> Szenenzeit):
 #   Kasten brummt 4,4 <-> S1 8,35; am Tag 5,56 <-> 10,23; Dabei 7,70 <-> 13,73; Was brummt da 10,5 <-> 18,68;
 #   Im Kasten 11,75 <-> S8 21,99; Eisenkern 15,2 <-> 25,45; Magnetostriktion 20,75 <-> 36,06; zweimal 23,1 <-> 42,81;
 #   fünfzig 25,07 <-> 46,97; hundert Bewegungen 26,9 <-> 48,81; hundert Hertz 30,3 <-> 52,24; Gehäuse 31,85 <-> 53,77.
 "a": dict(
  segments=[[S1, 4.0, 8.35, 0], [S1, 8.35, 9.35, 0], [S1, 10.02, 11.72, 0, 0.3], [S1, 13.08, 15.83, 0, 0.3], [S1, 18.0, 19.8, 0, 0.35],
            [S8, 21.84, 29.94, 0, 0.35], [S8, 35.01, 37.71, 0, 0.3], [S8, 42.1, 44.2, 0, 0.3], [S8, 46.4, 57.4, 0, 0.3],
            [S1, 4.0, 13.6, 0, 0.4], [S8, 54.0, 56.5, 0, 0.4]],
  rahmen=[GANZ] * 11,
  tag="WATT?! · ALLTAGSRÄTSEL", titel="Der graue Kasten brummt:\\Nwas brummt da?",
  hook={"text": "Brummt?!", "bis": 1.1},
  cover={"bild": [S1, 9.2], "gross": "Brummt?!", "band": "Der graue Kasten an der Straße", "out": O + "/short21-a_fuchs_cover.jpg"},
  captions=[[0, 0, "Mitten in der Nacht bleibt ein Fuchs\\Nvor einem grauen Kasten stehen."], [0, 0, "Der Kasten brummt,\\Nam Tag und in der Nacht."],
            [0, 0, "Dabei dreht sich in seinem Inneren\\Ngar nichts."], [0, 0, "Was brummt da?", "Gelb"],
            [0, 0, "Im Kasten steckt ein Transformator."], [0, 0, "Sein Eisenkern ändert im Magnetfeld\\Nein winziges bisschen seine Form."],
            [0, 0, "Dieser Effekt heißt Magnetostriktion."], [0, 0, "Das passiert zweimal pro Schwingung."],
            [0, 0, "Bei 50 Hz im Netz sind das\\N100 Bewegungen pro Sekunde."], [0, 0, "Der Kern schwingt mit 100 Hz,\\Nund das Gehäuse schwingt mit.", "Gelb"],
            [0, 0, "Hast du so einen Kasten\\Nin deiner Nähe?", "Gelb"], [0, 0, "Schreib es in die Kommentare."]],
  plan={"captions": [[0, 0], [1, 2], [3, 3], [4, 4], [5, 5], [6, 6], [7, 7], [8, 8], [9, 9], [10, 11], [12, 12], [13, 13]], "cta": 14, "abo": 15},
  cta="Die ganze Erklärung auf YouTube:\\N▶ Transformator", name="short21-a_fuchs"),
 "b": dict(
  segments=[[RS + "ShortGarten.mp4", 0, 50.05, 0]], rahmen=[{"z": 0.92, "cx": 960, "cy": 540}],
  tag="WATT?! · PRÜFUNGSRELEVANT", titel="Transformator:\\N48, 96 oder 192 Windungen?",
  hook={"text": "230 V auf 24 V", "bis": 1.1},
  cover={"bild": [RS + "ShortGarten.mp4", 18.6], "gross": "Wie viele?", "band": "Prüfungsfrage!", "out": O + "/short21-b_pruefungsfrage-windungen_cover.jpg"},
  captions=[[0, 0, "Prüfungsfrage: Ein Transformator\\Nmacht aus 230 V 24 V."], [0, 0, "Seine Primärwicklung hat\\N920 Windungen."],
            [0, 0, "Wie viele Windungen braucht\\Ndie Sekundärwicklung?"], [0, 0, "48, 96 oder 192?", "Gelb"],
            [0, 0, "Halte kurz an und rechne.", "Gelb"], [0, 0, "Es sind 96 Windungen.", "Gelb"],
            [0, 0, "Die Spannungen verhalten sich\\Nwie die Windungszahlen."], [0, 0, "920 mal 24, geteilt durch 230,\\Ndas ergibt 96."],
            [0, 0, "Zur Probe: Die kleinere Spannung gehört\\Nzur Wicklung mit weniger Windungen."],
            [0, 0, "Hattest du es richtig?", "Gelb"], [0, 0, "Schreib es in die Kommentare."]],
  plan={"captions": [[0, 0], [1, 1], [2, 2], [3, 4], [5, 5], [6, 6], [7, 7], [8, 10], [11, 11], [12, 12], [13, 13]],
        "cta": 14, "abo": 15, "frage_ende": 5, "antwort": 6},
  cta="Die ganze Erklärung auf YouTube:\\N▶ Transformator", name="short21-b_pruefungsfrage-windungen"),
}
welche = [a for a in sys.argv[1:] if a in basis] or list(basis)
for k in welche:
    b = basis[k]
    cfg = {kk: b[kk] for kk in ("segments", "rahmen", "tag", "titel", "hook", "cover", "captions")}
    cfg["extras"] = [[0, 0, "CTA", b["cta"]], [0, 0, "Stempel", "Abonnieren"]]
    cfg["endkarte"] = {"ab": 0, "video": "Transformator", "zeile": "Ganzes Video auf YouTube"}
    cfg["audio"] = V + f"/stimme_shorts/short21-{k}.wav"
    cfg["out"] = O + f"/{b['name']}.mp4"
    cfg["ass"] = O + f"/ass/{b['name']}_youtube.ass"
    cfg["varianten"] = ["youtube"]
    p = O + f"/cfg/short21-{k}_youtube.json"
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
        c2["audio"] = V + f"/stimme_shorts/short21-{k}_folg.wav"
        c2["varianten"] = [v]
        c2["ass"] = O + f"/ass/{b['name']}_{v}.ass"
        c2["extras"][1][3] = "Folgen"
        json.dump(c2, open(O + f"/cfg/short21-{k}_{v}.json", "w"), ensure_ascii=False, indent=1)
