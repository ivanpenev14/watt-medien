"""Watt?! Atemgeräusche aus einer Sprachspur entfernen (Ivan 11.12.: «machst du so atemgeräusche»).
Aufruf: python3 atem_weg.py ein.wav aus.wav [woerter.json] [--nur-zeigen]
woerter.json: Liste der STT-Wörter ({"text","start","end"}) oder Bericht von hoerpruefung.py; fehlt sie, läuft die STT selbst.
Stumm wird nur, was ALLE Bedingungen erfüllt:
 - liegt in einer Sprechpause >= 250 ms (zwischen Sprach-Läufen > LAUT)
 - liegt in einer STT-Wortlücke (kein Wort wird angeschnitten)
 - gehört nicht zum Ausklang des letzten Wortes (zusammenhängend) und ist kein Verschlusslaut-Nachschlag
   (kurze Insel <= 140 ms, Beginn <= 130 ms nach dem Ausklang: das t von «Volt», «Kapazität»; oder Insel mit hartem
   Einsatz <= 250 ms, die noch im STT-Wort beginnt: «Takt», «Effekt»). Atem, der ohne Stille am Ausklang hängt
   (Minimum, dann langsames Anschwellen >= 140 ms), wird ab dem Minimum stumm.
 - liegt nicht in den letzten 60 ms vor dem Sprechbeginn (Anlaut), ausser davor ist ein klarer Einbruch
Länge und alles andere bleiben gleich. Danach IMMER hoerpruefung.py und Textvergleich der STT."""
import json, os, re, subprocess, sys, wave
import numpy as np
SR, F = 48000, 480
LAUT, STILL = 2000, 100

def stt(wav):
    mp3 = wav + ".stt.mp3"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-ac", "1", "-ar", "16000", "-b:a", "64k", mp3], check=True)
    out = subprocess.run(["curl", "-s", "-X", "POST", "https://api.elevenlabs.io/v1/speech-to-text", "-F", "model_id=scribe_v1",
                          "-F", "language_code=deu", "-F", "timestamps_granularity=word", "-F", f"file=@{mp3}"],
                         capture_output=True, text=True).stdout
    os.remove(mp3)
    return [x for x in json.loads(out).get("words", []) if x.get("type") == "word"]

def main():
    arg = [a for a in sys.argv[1:] if not a.startswith("--")]
    ein, aus = arg[0], arg[1]
    y = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", ein, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"]),
                      np.int16).astype(float).copy()
    if len(arg) > 2:
        d = json.load(open(arg[2])); w = d["woerter"] if isinstance(d, dict) else d
    else:
        w = stt(ein)
    n = len(y) // F
    r = np.sqrt((y[:n * F].reshape(n, F) ** 2).mean(1))
    # Sprach-Läufe: >= 3 Rahmen über LAUT
    sp = np.zeros(n, bool); i = 0
    while i < n:
        if r[i] > LAUT:
            j = i
            while j < n and r[j] > LAUT: j += 1
            if j - i >= 3: sp[i:j] = True
            i = j
        else: i += 1
    # erlaubte Zone aus den STT-Wortlücken
    ok = np.zeros(n, bool)
    grenzen = [(0.0, w[0]["start"])] + [(a["end"], b["start"]) for a, b in zip(w, w[1:])] + [(w[-1]["end"], n / 100)]
    for a, b in grenzen:
        a0, b0 = int(round((a + 0.05) * 100)), int(round((b - 0.03) * 100))
        if b0 > a0: ok[max(0, a0):min(n, b0)] = True
    g = np.ones(n); bericht = []
    idx = np.where(sp)[0]
    k = 0
    while k < len(idx) - 1:
        a, b = idx[k], idx[k + 1]
        if b - a - 1 >= 25:                     # Pause a+1 .. b-1
            p0, p1 = a + 1, b
            t = p0                               # Ausklang: zusammenhängend bis zum ersten stillen Rahmen
            while t < p1 and r[t] >= STILL:
                # Atem hängt direkt am Ausklang: Minimum, danach langsames Anschwellen über >= 140 ms
                if r[t] < 1000 and t > p0 and r[t] <= r[t - 1] and t + 1 < p1 and r[t] <= r[t + 1]:
                    v = t
                    while v < p1 and r[v] >= STILL: v += 1
                    nach = r[t + 1:min(v, t + 13)]
                    if v - t >= 14 and len(nach) >= 6 and (nach >= 1.6 * r[t]).sum() >= 3 \
                            and r[t + 1:t + 4].max() < 0.6 * r[t:v].max() and int(np.argmax(r[t:v])) >= 6:
                        break
                t += 1
            # Wortteil nach dem Ausklang stehen lassen: Verschlusslaut-Nachschlag (kurze Insel kurz nach dem Wort)
            # oder Insel mit hartem Einsatz, die noch im STT-Wort beginnt (das t von «Takt», «Effekt», «steigt»)
            for _ in range(3):                   # «Takt»: k-Lösung und t-Lösung sind zwei Inseln
                u = t
                while u < p1 and r[u] < STILL: u += 1
                if u >= p1: break
                v = u
                while v < p1 and r[v] >= STILL: v += 1
                hart = r[u:u + 3].max() >= 0.6 * r[u:v].max()
                if v < p1 - 6 and ((u - t <= 13 and v - u <= 14) or (hart and v - u <= 25 and not ok[u])): t = v
                else: break
            # Anlaut: letzte 60 ms, oder bis zum Einbruch davor
            e = p1 - 6
            fenster = r[max(t, p1 - 12):p1]
            if len(fenster) >= 4:
                m = int(np.argmin(fenster)); pos = max(t, p1 - 12) + m
                vor = r[max(t, pos - 15):pos]
                if len(vor) and fenster[m] < 0.35 * np.median(vor) and fenster[m] < 400: e = max(e, pos)
            if e - t >= 4:
                zone = np.arange(t, e)
                zone = zone[ok[zone]]
                if len(zone) and (r[zone] > STILL).sum() >= 4 and r[zone].max() < 2 * LAUT:
                    z0, z1 = zone[0], zone[-1] + 1
                    g[z0:z1] = 0
                    bericht.append((z0 / 100, (r[z0:z1] > STILL).sum() * 10, 20 * np.log10(max(1, r[z0:z1].max()) / 32768)))
        k += 1
    gs = np.repeat(g, F)
    kern = np.hanning(2 * 720 + 1); kern /= kern.sum()
    gs = np.minimum(np.convolve(gs, kern, mode="same"), 1.0)
    gs = np.concatenate([gs, np.ones(len(y) - len(gs))])
    for t0, ms, db in bericht:
        m, s = divmod(t0, 60)
        print(f"stumm {int(m)}:{s:05.2f}  {ms:4d} ms  Spitze {db:5.1f} dB")
    print(f"{len(bericht)} Stellen")
    if "--nur-zeigen" in sys.argv: return
    out = np.clip(y * gs, -32768, 32767).astype(np.int16)
    wv = wave.open(aus, "wb"); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes(out.tobytes()); wv.close()

if __name__ == "__main__":
    main()
