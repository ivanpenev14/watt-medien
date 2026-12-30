#!/usr/bin/env python3
"""klack.py <ziel.wav> <gesamtdauer> <spitze> <t1> [t2 ...]
Synthetisches metallisches Klack (numpy, keine fremden Samples): kurzer Anschlag, gedämpfte Blech-Teiltöne, tiefer Stoß.
48 kHz mono, sonst Stille. spitze = Spitzenwert eines Klacks (0..1). t = Zeitpunkt des Aufpralls im Film (Sekunden)."""
import sys, wave
import numpy as np

ziel, dauer, spitze = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
zeiten = [float(x) for x in sys.argv[4:]]
sr = 48000
rng = np.random.default_rng(22)
n1 = int(0.45 * sr)
t = np.arange(n1) / sr
k = np.zeros(n1)
for f, a, tau in ((410, 1.0, 0.070), (965, 0.7, 0.050), (1630, 0.5, 0.035), (2480, 0.35, 0.025), (3750, 0.2, 0.015)):
    k += a * np.sin(2 * np.pi * f * t + rng.uniform(0, 6.28)) * np.exp(-t / tau)
k += 0.9 * np.sin(2 * np.pi * 95 * t) * np.exp(-t / 0.05)
rausch = rng.standard_normal(n1)
rausch = rausch - np.convolve(rausch, np.ones(24) / 24, "same")          # Hochpass, nur der Anschlag
k += 0.6 * rausch * np.exp(-t / 0.003)
k *= np.clip(t / 0.001, 0, 1)                                              # 1 ms Anstieg, kein Digitalknacks
k *= np.clip((0.45 - t) / 0.05, 0, 1)
k *= spitze / np.abs(k).max()
n = int(round(dauer * sr))
x = np.zeros(n)
for z in zeiten:
    i = int(round(z * sr))
    m = min(n1, n - i)
    if m > 0:
        x[i:i + m] += k[:m]
with wave.open(ziel, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
rms = np.sqrt(np.mean(k[:int(0.15 * sr)] ** 2))
print(f"{ziel}: {dauer:.2f} s, Klack bei {zeiten}, Spitze {spitze} (= {20 * np.log10(spitze):.1f} dBFS), RMS der ersten 150 ms {20 * np.log10(rms):.1f} dBFS")
