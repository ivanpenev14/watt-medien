"""Erzeugt die make_short2-Configs fuer 18-a/b/c (youtube, tiktok, instagram) und setzt die Zeiten mit short_timing."""
import json, subprocess, copy, sys
S = "/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad"
V = S + "/kanal/video18"
R = S + "/v18/media/videos/video18_induktion/1440p60/"
RS = S + "/v18/media/videos/video18_shorts/1440p60/"
W = S + "/kanal/werkzeuge/short_timing.py"
basis = {
 "a": dict(
  segments=[[R + "Szene01.mp4", 0.2, 10.9, 0], [R + "Szene06.mp4", 16.0, 20.3, 0, 0.3], [R + "Szene06.mp4", 26.0, 33.1, 0, 0.3],
            [R + "Szene06.mp4", 48.0, 54.1, 0, 0.3], [R + "Szene06.mp4", 61.6, 66.0, 0, 0.3], [R + "Szene08.mp4", 36.9, 48.6, 0, 0.4]],
  rahmen=[{"z": 1.0, "cx": 960, "cy": 540}] * 6,
  tag="WATT?! · ALLTAGSRÄTSEL", titel="Katze auf dem Herd,\\Nund das Wasser kocht?",
  hook={"text": "Kalt?!", "bis": 1.1},
  cover={"bild": [R + "Szene01.mp4", 9.0], "gross": "Kalt?!", "band": "Katze auf dem Herd", "out": V + "/shorts/short18-a_katze_cover.jpg"},
  captions=[[0, 0, "Auf dem Herd kocht\\Nein Topf Wasser."], [0, 0, "Direkt daneben schläft die Katze\\Nauf der eingeschalteten Platte."],
            [0, 0, "Dem Wasser die ganze Hitze,\\Nder Katze gar keine.", "Gelb"], [0, 0, "Der Induktionsherd heizt\\Nnicht die Platte, sondern den Topf."],
            [0, 0, "Eine Spule unter dem Glas:\\Nihr Wechselfeld erzeugt Ströme im Topfboden."], [0, 0, "Nur dort wird es heiß.\\NIn Glas und Fell fließt nichts."],
            [0, 0, "Weißt du, warum der Herd\\Nohne Topf gar nicht einschaltet?", "Gelb"], [0, 0, "Schreib es in die Kommentare."]],
  plan={"captions": [[0, 0], [1, 1], [2, 3], [4, 5], [6, 7], [8, 9], [10, 11], [12, 12]], "cta": 13, "abo": 15},
  cta="Die ganze Erklärung auf YouTube:\\N▶ Induktion", name="short18-a_katze"),
 "b": dict(
  segments=[[RS + "ShortInduktion.mp4", 0, 43.9, 0]], rahmen=[{"z": 0.92, "cx": 960, "cy": 540}],
  tag="WATT?! · PRÜFUNGSRELEVANT", titel="Induktion:\\N1, 100 oder 1000 V?",
  hook={"text": "500 Wdg · 2 mWb · 10 ms", "bis": 1.1},
  cover={"bild": [RS + "ShortInduktion.mp4", 15.0], "gross": "? V", "band": "Prüfungsfrage!", "out": V + "/shorts/short18-b_pruefungsfrage-induktion_cover.jpg"},
  captions=[[0, 0, "Prüfungsfrage!", "Gelb"], [0, 0, "Eine Spule hat 500 Windungen."], [0, 0, "Der Fluss steigt in 10 ms\\Nvon 0 auf 2 mWb."],
            [0, 0, "Induzierte Spannung:\\N1 V, 100 V oder 1000 V?"], [0, 0, "Halte kurz an und rechne.", "Gelb"], [0, 0, "100 V", "Gelb"],
            [0, 0, "ΔΦ = 0,002 Wb in 0,01 s,\\Ndas sind 0,2 V je Windung."], [0, 0, "500 Windungen · 0,2 V = 100 V"],
            [0, 0, "Hattest du es richtig?", "Gelb"], [0, 0, "Schreib es in die Kommentare."]],
  plan={"captions": [[0, 0], [1, 1], [2, 2], [3, 4], [5, 5], [6, 6], [7, 8], [9, 9], [10, 10], [11, 11]], "cta": 12, "abo": 14, "frage_ende": 5, "antwort": 6},
  cta="Die ganze Erklärung auf YouTube:\\N▶ Induktion", name="short18-b_pruefungsfrage-induktion"),
 "c": dict(
  segments=[[RS + "ShortRohr.mp4", 0, 42.88, 0]], rahmen=[{"z": 0.92, "cx": 960, "cy": 540}],
  tag="WATT?! · ALLTAGSRÄTSEL", titel="Magnet im Kupferrohr:\\Nwas bremst ihn?",
  hook={"text": "Zeitlupe?!", "bis": 1.1},
  cover={"bild": [RS + "ShortRohr.mp4", 12.0], "gross": "Zeitlupe", "band": "nichts berührt ihn?!", "out": V + "/shorts/short18-c_kupferrohr_cover.jpg"},
  captions=[[0, 0, "Ein Magnet fällt\\Ndurch ein Kupferrohr."], [0, 0, "Und er fällt wie in Zeitlupe.", "Gelb"], [0, 0, "Nichts berührt ihn,\\Nkeine Reibung, kein Luftkissen."],
            [0, 0, "Was bremst ihn?", "Gelb"], [0, 0, "Sein Magnetfeld bewegt sich durch das Kupfer\\Nund erzeugt im Rohr Ströme."],
            [0, 0, "Diese Ströme bauen ein eigenes Feld auf,\\Ndas gegen die Bewegung wirkt."], [0, 0, "Regel von Lenz: Der induzierte Strom\\Nwehrt sich gegen seine Ursache."],
            [0, 0, "Genau so bremsen schnelle Züge,\\Nohne dass sich etwas berührt."], [0, 0, "Fällt der Magnet im Plastikrohr\\Ngenauso langsam?", "Gelb"],
            [0, 0, "Schreib es in die Kommentare."]],
  plan={"captions": [[0, 0], [1, 1], [2, 4], [5, 5], [6, 7], [8, 9], [10, 10], [11, 12], [13, 13], [14, 14]], "cta": 15, "abo": 17},
  cta="Die ganze Erklärung auf YouTube:\\N▶ Induktion", name="short18-c_kupferrohr"),
}
for k, b in basis.items():
    cfg = {kk: b[kk] for kk in ("segments", "rahmen", "tag", "titel", "hook", "cover", "captions")}
    cfg["extras"] = [[0, 0, "CTA", b["cta"]], [0, 0, "Stempel", "Abonnieren"]]
    cfg["endkarte"] = {"ab": 0, "video": "Induktion", "zeile": "Ganzes Video auf YouTube"}
    cfg["audio"] = V + f"/stimme/short18-{k}.wav"
    cfg["out"] = V + f"/shorts/{b['name']}.mp4"
    cfg["ass"] = V + f"/shorts/ass/{b['name']}_youtube.ass"
    cfg["varianten"] = ["youtube"]
    p = V + f"/shorts/cfg/short18-{k}_youtube.json"
    json.dump(cfg, open(p, "w"), ensure_ascii=False, indent=1)
    out = subprocess.run(["python3", W, p, json.dumps(b["plan"])], capture_output=True, text=True)
    if out.returncode:
        print(k, "short_timing FEHLER", out.stderr[-600:]); continue
    cfg = json.load(open(p))
    cta_start = cfg["extras"][0][0]; abo = cfg["extras"][1][0]
    cfg["extras"][0][1] = round(abo - 0.1, 2)
    dauer = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", cfg["audio"]], capture_output=True, text=True).stdout) + 0.25
    cfg["extras"][1] = [abo, round(dauer + 2.0, 2), "Stempel", "Abonnieren"]
    cfg["endkarte"]["ab"] = round(abo, 2)
    json.dump(cfg, open(p, "w"), ensure_ascii=False, indent=1)
    print(k, "youtube: CTA", cta_start, "Abo/Endkarte", abo, "Dauer", round(dauer, 2))
    for v in ("tiktok", "instagram"):
        c2 = copy.deepcopy(cfg)
        c2["audio"] = V + f"/stimme/short18-{k}_folg.wav"
        c2["varianten"] = [v]
        c2["ass"] = V + f"/shorts/ass/{b['name']}_{v}.ass"
        c2["extras"][1][3] = "Folgen"
        json.dump(c2, open(V + f"/shorts/cfg/short18-{k}_{v}.json", "w"), ensure_ascii=False, indent=1)
