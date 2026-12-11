"""Watt?! Hörprüfung der GANZEN Tonspur (Ivan 11.12.: «lernst du nichts aus den vorherigen korrekturen?»).
Aufruf: python3 hoerpruefung.py <video oder wav> [bericht.json]
Findet, was der Text allein nicht zeigt, auch in wiederverwendeten alten Teilen:
 1 Tonlage: Satz, dessen mittlere Tonhöhe stark von den Nachbarsätzen abweicht (eingespleisster Take)
 2 Atem/Geräusch in Satzpausen
 3 Wortdoppel über die Satzgrenze («ein. Ein»), sehr kurze Sätze, Satzreste
 4 Lautheitssprung eines Satzes gegen die Nachbarn
 5 druckt JEDEN Satz mit Zeit, Tonhöhe und Pegel: diese Liste ist Satz für Satz auf Sinn zu lesen.
Exit 1 bei FEHLER."""
import json, os, re, subprocess, sys
import numpy as np
SR = 16000

def f0_rahmen(seg):
    seg = seg - seg.mean()
    if np.sqrt((seg ** 2).mean()) < 0.02:
        return None
    c = np.correlate(seg, seg, "full")[len(seg) - 1:]
    lo, hi = int(SR / 260), int(SR / 60)
    k = lo + int(np.argmax(c[lo:hi]))
    return SR / k if c[k] > 0.45 * c[0] else None

def main():
    p = sys.argv[1]
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", p, "-vn", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"])
    y = np.frombuffer(raw, np.int16).astype(float) / 32768
    tmp = p + ".hoer.mp3"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-vn", "-ac", "1", "-ar", "16000", "-b:a", "64k", tmp], check=True)
    out = subprocess.run(["curl", "-s", "-X", "POST", "https://api.elevenlabs.io/v1/speech-to-text", "-F", "model_id=scribe_v1",
                          "-F", "language_code=deu", "-F", "timestamps_granularity=word", "-F", f"file=@{tmp}"],
                         capture_output=True, text=True).stdout
    os.remove(tmp)
    a = json.loads(out)
    w = [x for x in a.get("words", []) if x.get("type") == "word"]
    if not w:
        sys.exit("FEHLER: keine Spracherkennung " + out[:200])
    saetze, akt = [], []
    for x in w:
        akt.append(x)
        if re.search(r"[.?!:]$", x["text"]):
            saetze.append(akt); akt = []
    if akt:
        saetze.append(akt)
    info = []
    for s in saetze:
        t0, t1 = s[0]["start"], s[-1]["end"]
        fr = [f0_rahmen(y[int(t * SR):int((t + 0.04) * SR)]) for t in np.arange(t0, max(t0 + 0.05, t1 - 0.04), 0.02)]
        v = [q for q in fr if q]
        seg = y[int(t0 * SR):int(t1 * SR)]
        n = len(seg) // 160
        r = np.sqrt((seg[:n * 160].reshape(n, 160) ** 2).mean(1)) if n else np.array([1e-6])
        laut = 20 * np.log10(max(1e-6, float(np.sqrt((r[r > 0.02] ** 2).mean())) if (r > 0.02).any() else 1e-6))
        info.append({"t0": t0, "t1": t1, "text": " ".join(q["text"] for q in s), "f0": float(np.median(v)) if len(v) >= 8 else None,
                     "f0_start": float(np.median(v[:8])) if len(v) >= 16 else None, "db": laut, "n": len(s)})
    bef = []
    for i, s in enumerate(info):
        nb = [info[j] for j in range(max(0, i - 3), min(len(info), i + 4)) if j != i and info[j]["f0"]]
        if s["f0"] and len(nb) >= 3:
            m = float(np.median([q["f0"] for q in nb]))
            ab = 12 * np.log2(s["f0"] / m)
            s["f0_ab"] = round(ab, 1)
            # Gemessen 11.12. an je 4 frischen Takes: kurze Sätze spricht die Stimme von sich aus tiefer («Der Strom wird kleiner.»
            # 89–108 Hz, «Das dauert ein paar Sekunden.» 80–85 Hz bei Nachbarn um 110 Hz), Ansagen wie «Erstens:» höher.
            # FEHLER ist darum nur, was ausserhalb dieser natürlichen Spanne liegt: ein Satz ab 5 Wörtern deutlich HÖHER
            # (eingespleisster Take, z. B. 16B «Halte kurz an und rechne.» +5,2) oder ein langer Satz deutlich tiefer.
            erster = i == 0
            if (ab > (4.5 if erster else 3.5) and s["n"] >= 5) or (ab < -3.5 and s["n"] >= 7):
                bef.append(("FEHLER", s["t0"], f"Tonlage {ab:+.1f} Halbtöne gegen die Nachbarsätze ({s['f0']:.0f} statt {m:.0f} Hz): «{s['text'][:70]}»"))
            elif abs(ab) > 3.0:
                bef.append(("HINWEIS", s["t0"], f"Tonlage {ab:+.1f} Halbtöne ({s['f0']:.0f} statt {m:.0f} Hz), bei kurzen Sätzen natürlich; Wortlaut und Anschluss lesen: «{s['text'][:70]}»"))
            elif abs(ab) > 2.5:
                bef.append(("HINWEIS", s["t0"], f"Tonlage {ab:+.1f} Halbtöne gegen die Nachbarsätze: «{s['text'][:70]}»"))
        nbl = [info[j]["db"] for j in range(max(0, i - 3), min(len(info), i + 4)) if j != i]
        if nbl and s["n"] >= 3:
            dl = s["db"] - float(np.median(nbl))
            s["db_ab"] = round(dl, 1)
            if abs(dl) > 3.5:
                bef.append(("FEHLER" if abs(dl) > 5 else "HINWEIS", s["t0"], f"Lautheit {dl:+.1f} dB gegen die Nachbarsätze: «{s['text'][:70]}»"))
        if i:
            v_ = info[i - 1]
            a_w = re.sub(r"[^\wäöüß]", "", v_["text"].split()[-1].lower()); b_w = re.sub(r"[^\wäöüß]", "", s["text"].split()[0].lower())
            if a_w == b_w:
                bef.append(("FEHLER" if s["t0"] - v_["t1"] < 1.2 else "HINWEIS", s["t0"], f"Wortdoppel über die Satzgrenze: «… {v_['text'][-30:]} | {s['text'][:30]} …» (umformulieren)"))
            # Atem in der Pause
            g0, g1 = v_["t1"] + 0.08, s["t0"] - 0.06
            if g1 - g0 > 0.08:
                seg = y[int(g0 * SR):int(g1 * SR)]; n = len(seg) // 160
                r = np.sqrt((seg[:n * 160].reshape(n, 160) ** 2).mean(1))
                k = int((r > 0.006).sum())
                if k >= 6 and r.max() < 0.06:
                    bef.append(("FEHLER" if r.max() > 0.015 else "HINWEIS", g0, f"Geräusch/Atem in der Pause ({k * 10} ms, Spitze {20 * np.log10(r.max()):.0f} dB) vor «{s['text'][:40]}»"))
    for s in info:
        m, sek = divmod(s["t0"], 60)
        print(f"{int(m)}:{sek:05.2f} f0 {s['f0'] or 0:4.0f} ({s.get('f0_ab', 0):+.1f}) {s['db']:6.1f} dB ({s.get('db_ab', 0):+.1f})  {s['text']}")
    print()
    bef.sort(key=lambda b: (b[0] != "FEHLER", b[1]))
    for st, t, txt in bef:
        m, sek = divmod(int(t), 60)
        print(f"{st:8s} {m}:{sek:02d}  {txt}")
    fehler = sum(1 for b in bef if b[0] == "FEHLER")
    print("ERGEBNIS:", "FEHLER" if fehler else "ok", f"({fehler} Fehler, {len(bef) - fehler} Hinweise, {len(info)} Sätze)")
    if len(sys.argv) > 2:
        json.dump({"saetze": info, "befunde": bef, "woerter": w}, open(sys.argv[2], "w"), ensure_ascii=False)
    sys.exit(1 if fehler else 0)

if __name__ == "__main__":
    main()
