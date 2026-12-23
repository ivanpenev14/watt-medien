#!/usr/bin/env python3
"""brumm.py <ziel.wav> <gesamtdauer> <pegel_rms> <t0:t1:ein:aus> [...]
Synthetisches Trafo-Brummen (100 Hz Grundton + 200/300/400 Hz), 48 kHz mono, sonst Stille.
Jedes Fenster t0..t1 (Sekunden im Film) mit Ein-/Ausblendzeit. pegel_rms = Effektivwert im Fenster (0..1)."""
import sys, wave
import numpy as np

ziel, dauer, pegel = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
sr = 48000
n = int(round(dauer * sr))
t = np.arange(n) / sr
ton = (1.0 * np.sin(2 * np.pi * 100 * t) + 0.5 * np.sin(2 * np.pi * 200 * t + 0.6)
       + 0.25 * np.sin(2 * np.pi * 300 * t + 1.3) + 0.12 * np.sin(2 * np.pi * 400 * t + 2.1))
ton *= 1.0 + 0.06 * np.sin(2 * np.pi * 0.31 * t)
ton /= np.sqrt(np.mean(ton[:sr * 4] ** 2))
huelle = np.zeros(n)
for f in sys.argv[4:]:
    t0, t1, ein, aus = (float(x) for x in f.split(":"))
    h = np.clip((t - t0) / ein, 0, 1) * np.clip((t1 - t) / aus, 0, 1)
    huelle = np.maximum(huelle, 0.5 - 0.5 * np.cos(np.pi * h))
x = ton * huelle * pegel
with wave.open(ziel, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
print(f"{ziel}: {dauer:.2f} s, Pegel {pegel} (= {20 * np.log10(pegel):.1f} dBFS), Fenster {sys.argv[4:]}")
