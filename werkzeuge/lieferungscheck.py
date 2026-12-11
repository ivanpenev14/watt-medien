#!/usr/bin/env python3
"""Lieferungscheck (Fehlertagebuch, Ivan 1.12.): prüft ein fertiges Video (Final oder Short) gegen die
bekannten Fehlerarten, bevor es an Ivan geht.
  python3 lieferungscheck.py <video.mp4> [--kurz]
Prüft per ElevenLabs Speech-to-Text (Schlüssel setzt der Proxy):
  1 Abkürzungen (CAT/Kat, FI, LS, RCD ...) und buchstabierte Wörter (O-H-M)
  2 Fragesätze: Tonhöhe am letzten Wort muss fallen (f0 Ende <= 1,25 x erste Hälfte)
  3 Satzreste: Sätze mit <= 2 Wörtern (Rest-Wort nach Schnitt)
  4 Einheiten mit Ohm: Wortdauer 0,45-0,95 s
  5 Lücken > 2,5 s mitten im Ton (nur Hinweis, Denkpausen sind gewollt)
  6 Bild-/Tonlänge gleich, Nachlauf nach dem letzten Wort 1,0-3,0 s (Shorts: bis 8 s)
  7 Pegel: Spitze <= -0,5 dBTP, Lautheit -19..-13 LUFS
  8 Hörprüfung der GANZEN Tonspur (hoerpruefung.py: Tonlage/Pegel je Satz, Wortdoppel, Atem); Satzliste in <video>_hoer.txt
Ausgabe: OK / HINWEIS / FEHLER je Punkt, Exit 1 bei FEHLER."""
import json, os, re, subprocess, sys, tempfile, wave
import numpy as np

W_FRAGE = {"wie", "was", "wo", "warum", "wann", "wer", "wen", "wem", "welche", "welcher", "welches", "wieviel", "wieso", "weshalb", "woher", "wohin", "wozu", "womit", "wodurch"}
EINLEITUNG = {"und", "oder", "also", "erstens", "zweitens", "drittens", "viertens", "aber", "jetzt", "nun"}
ABK = {"cat", "kat", "fi", "ls", "rcd", "nin", "din", "vde", "sev", "efz", "qv", "dc", "ac", "pe", "kv", "ma", "ka"}
ERLAUBT_KURZ = {"jetzt du", "willkommen bei watt", "bis dann bei watt", "genau", "richtig", "merke", "und jetzt du", "zusammengefasst",
                "die lösung", "die auflösung", "stopp", "was ist da passiert", "worum es geht"}


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def dauer_streams(p):
    out = run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "csv=p=0", p]).stdout
    d = {}
    for z in out.split():
        t, v = z.split(",")[:2]
        d[t] = float(v)
    return d


def pegel(p):
    out = run(["ffmpeg", "-v", "info", "-i", p, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", out)
    pk = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", out)
    return (float(i[-1]) if i else None, float(pk[-1]) if pk else None)


def asr(wav):
    out = run(["curl", "-s", "-X", "POST", "https://api.elevenlabs.io/v1/speech-to-text", "-F", "model_id=scribe_v1",
               "-F", "language_code=deu", "-F", "timestamps_granularity=word", "-F", f"file=@{wav}"]).stdout
    return json.loads(out)


def f0(seg, sr):
    seg = seg - seg.mean()
    if np.sqrt((seg ** 2).mean()) < 0.01:
        return None
    c = np.correlate(seg, seg, "full")[len(seg) - 1:]
    lo, hi = int(sr / 300), int(sr / 70)
    k = lo + int(np.argmax(c[lo:hi]))
    return sr / k if c[k] > 0.3 * c[0] else None


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    p = sys.argv[1]
    kurz = "--kurz" in sys.argv or "short" in os.path.basename(p)
    bef = []  # (stufe, zeit, text)
    basis = "/tmp/claude-0/-home-user/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad"
    tmp = tempfile.mkdtemp(prefix="lief_", dir=basis if os.path.isdir(basis) else None)
    wav = os.path.join(tmp, "a.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-vn", "-ar", "16000", "-ac", "1", wav], check=True)
    d = dauer_streams(p)
    w = wave.open(wav); sr = w.getframerate()
    y = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768
    a = asr(wav)
    woerter = [x for x in a.get("words", []) if x.get("type") == "word"]
    if not woerter:
        sys.exit("FEHLER: keine Spracherkennung (" + str(a)[:200] + ")")
    # Sätze aus Wörtern (Satzende an .?!)
    saetze, akt = [], []
    for x in woerter:
        akt.append(x)
        if re.search(r"[.?!]$", x["text"]):
            saetze.append(akt); akt = []
    if akt:
        saetze.append(akt)
    # 1 Abkürzungen / buchstabiert
    for x in woerter:
        t = x["text"].strip(".,?!:;")
        formel = re.fullmatch(r"[RUIPXL][A-Za-z0-9ₐ-ₜ₀-₉]{0,2}", t)  # Formelzeichen wie RX, R1, Uk sind erlaubt
        if t.lower() in ABK or (re.fullmatch(r"[A-ZÄÖÜ]{3,4}", t) and t not in ("LED", "USB", "WLAN", "EFZ")) and not formel or re.search(r"\w-\w-\w", t):
            bef.append(("FEHLER", x["start"], f"Abkürzung/buchstabiert gesprochen: «{x['text']}» (ausschreiben)"))
    # 2 Fragesätze
    for s in saetze:
        if s[-1]["text"].endswith("?"):
            lw = s[-1]
            fr = [f0(y[int(t * sr):int((t + 0.04) * sr)], sr) for t in np.arange(lw["start"], max(lw["start"] + 0.05, lw["end"] - 0.03), 0.02)]
            v = [q for q in fr if q]
            if len(v) >= 6:
                h = len(v) // 2
                e1, e2 = float(np.median(v[:h])), float(np.median(v[-4:]))
                txt = " ".join(q["text"] for q in s)
                erstes = re.sub(r"[^\wäöüß]", "", s[0]["text"].lower())
                zweites = re.sub(r"[^\wäöüß]", "", s[1]["text"].lower()) if len(s) > 1 else ""
                # W-Frage: erstes Wort ist Fragewort, oder Einleitung («Und», «Zweitens:») + Fragewort; «Weißt du, warum?» ist eine Ja/Nein-Frage
                janein = erstes not in W_FRAGE and not (erstes in EINLEITUNG and zweites in W_FRAGE)
                if (e2 > 1.25 * e1 or e2 > 150) and janein:
                    bef.append(("HINWEIS", lw["start"], f"Ja/Nein-Frage endet steigend ({e1:.0f}→{e2:.0f} Hz), bei Entscheidungsfragen erlaubt (Ivan 1.12.: nur W-Fragen fallend): «{txt}»"))
                elif e2 > 1.25 * e1 or e2 > 150:
                    bef.append(("FEHLER", lw["start"], f"Frage endet steigend ({e1:.0f}→{e2:.0f} Hz): «{txt}»"))
                else:
                    bef.append(("OK", lw["start"], f"Frage fällt ({e1:.0f}→{e2:.0f} Hz): «{txt[:60]}»"))
    # 3 Satzreste
    for s in saetze:
        txt = " ".join(q["text"] for q in s)
        kern = re.sub(r"[^\wäöüß ]", "", txt.lower()).strip()
        if len(s) <= 2 and kern not in ERLAUBT_KURZ and not re.fullmatch(r"\d+", kern):
            bef.append(("HINWEIS", s[0]["start"], f"sehr kurzer Satz/Satzrest: «{txt}»"))
    # 4 Einheiten
    for i, x in enumerate(woerter):
        t = x["text"].lower().strip(".,?!:;")
        if t.endswith("ohm") and t != "ohm":
            du = x["end"] - x["start"]
            if not (0.45 <= du <= 0.95):
                bef.append(("HINWEIS", x["start"], f"Einheit «{x['text']}» {du:.2f} s (Soll 0,45–0,95 s, anhören)"))
        if t == "ohm" and i > 0:
            vorher = woerter[i - 1]["text"].lower()
            if vorher in ("milli", "mega", "kilo"):
                du = x["end"] - woerter[i - 1]["start"]
                if not (0.5 <= du <= 1.0):
                    bef.append(("HINWEIS", woerter[i - 1]["start"], f"Einheit «{vorher} Ohm» {du:.2f} s (Soll 0,5–1,0 s, anhören)"))
    # 5 Lücken
    for a_, b_ in zip(woerter, woerter[1:]):
        g = b_["start"] - a_["end"]
        if g > 2.5:
            bef.append(("HINWEIS", a_["end"], f"Lücke {g:.1f} s nach «{a_['text']}» (Denkpause oder Szenenwechsel?)"))
    # 6 Längen
    if "video" in d and "audio" in d and abs(d["video"] - d["audio"]) > 0.1:
        bef.append(("FEHLER", d["audio"], f"Bild {d['video']:.2f} s, Ton {d['audio']:.2f} s (apad auf Bildlänge)"))
    nach = d.get("video", 0) - woerter[-1]["end"]
    grenze = 8.0 if kurz else 3.0
    if nach < 1.0 or nach > grenze:
        bef.append(("FEHLER", woerter[-1]["end"], f"Nachlauf nach dem letzten Wort {nach:.1f} s (Soll 1,0–{grenze:.0f} s)"))
    else:
        bef.append(("OK", woerter[-1]["end"], f"Nachlauf {nach:.1f} s"))
    # 7 Pegel
    lufs, pk = pegel(p)
    if lufs is not None and pk is not None:
        st = "OK" if (-19 <= lufs <= -13 and pk <= -0.5) else "FEHLER"
        bef.append((st, 0.0, f"Lautheit {lufs:.1f} LUFS, Spitze {pk:.1f} dBTP"))
    # Ausgabe
    bef.sort(key=lambda b: (b[0] != "FEHLER", b[0] != "HINWEIS", b[1]))
    print(f"{os.path.basename(p)}: {len(woerter)} Wörter, {len(saetze)} Sätze, {d.get('video', 0):.1f} s")
    for st, t, txt in bef:
        m, s_ = divmod(int(t), 60)
        print(f"{st:8s} {m}:{s_:02d}  {txt}")
    fehler = [b for b in bef if b[0] == "FEHLER"]
    print("ERGEBNIS:", "FEHLER" if fehler else "ok", f"({len(fehler)} Fehler, {sum(1 for b in bef if b[0]=='HINWEIS')} Hinweise)")
    json.dump({"datei": p, "befunde": bef, "text": a.get("text", "")}, open(os.path.join(tmp, "bericht.json"), "w"), ensure_ascii=False)
    print("Bericht:", os.path.join(tmp, "bericht.json"))
    # 8 Hörprüfung (Ivan 11.12.): IMMER die ganze Tonspur, auch wiederverwendete alte Teile
    hoer_fehler = False
    if "--ohne-hoer" not in sys.argv:
        hp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hoerpruefung.py")
        hb = os.path.splitext(p)[0] + "_hoer.txt"
        r = subprocess.run([sys.executable, hp, p, os.path.join(tmp, "hoer.json")], capture_output=True, text=True)
        open(hb, "w").write(r.stdout + r.stderr)
        zeilen = (r.stdout.strip().splitlines() or ["ERGEBNIS: FEHLER (Hörprüfung lief nicht)"])
        for z in zeilen:
            if z.startswith(("FEHLER", "HINWEIS")):
                print("HÖR " + z)
        print("HÖRPRÜFUNG", zeilen[-1], "| alle Sätze lesen:", hb)
        hoer_fehler = r.returncode != 0
    sys.exit(1 if (fehler or hoer_fehler) else 0)


if __name__ == "__main__":
    main()
