"""yuv420p-Frames 2560x1440 von stdin (p5 ab alt 399.45): «ab 8.12.» -> «ab 15.12.» auf der Abspann-Karte.
Bild + alpha * (Neu - Alt), verschoben wie FadeIn(shift=RIGHT*0.35). Aufruf: patch.py T0 F0 DUR"""
import sys, numpy as np
from math import exp
W, H = 2560, 1440
F = "/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad/v16/blitz/fix/"
def planes(b):
    y = np.frombuffer(b, np.uint8, W * H).reshape(H, W)
    u = np.frombuffer(b, np.uint8, W * H // 4, W * H).reshape(H // 2, W // 2)
    v = np.frombuffer(b, np.uint8, W * H // 4, W * H * 5 // 4).reshape(H // 2, W // 2)
    return [p.astype(np.int16) for p in (y, u, v)]
A, N = planes(open(F + "karte_Alt.yuv", "rb").read()), planes(open(F + "karte_Neu.yuv", "rb").read())
D = [n - a for n, a in zip(N, A)]
OHNE = planes(open("/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad/v16/tau/karte/ohne.yuv", "rb").read())
LEDV = planes(open("/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad/v16/tau/karte/led.yuv", "rb").read())
D2 = [o - l for o, l in zip(OHNE, LEDV)]   # Karte ohne Datum minus Karte mit «ab 15.12.»
BOX2 = [(596, 794, 222, 720), (298, 397, 111, 360), (298, 397, 111, 360)]
LED = planes(open("/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad/v16/tau/karte/led.yuv", "rb").read())
LY0, LY1, LX0, LX1, FE = 726, 1022, 774, 1206, 12
def gewicht(h, w, f):
    gy = np.minimum(np.minimum(np.arange(h) + 1, h - np.arange(h)) / f, 1.0)
    gx = np.minimum(np.minimum(np.arange(w) + 1, w - np.arange(w)) / f, 1.0)
    return np.outer(gy, gx)
GW = [gewicht(LY1 - LY0, LX1 - LX0, FE), gewicht((LY1 - LY0) // 2, (LX1 - LX0) // 2, FE // 2), gewicht((LY1 - LY0) // 2, (LX1 - LX0) // 2, FE // 2)]
LBOX = [(LY0, LY1, LX0, LX1), (LY0 // 2, LY1 // 2, LX0 // 2, LX1 // 2), (LY0 // 2, LY1 // 2, LX0 // 2, LX1 // 2)]
GW2 = [gewicht(794 - 596, 720 - 222, FE), gewicht(397 - 298, 360 - 111, FE // 2), gewicht(397 - 298, 360 - 111, FE // 2)]
BOX = [(590, 800, 100, 760), (295, 400, 50, 380), (295, 400, 50, 380)]
T0, F0, DUR = map(float, sys.argv[1:4])
PX = 0.35 * W / (8.0 * 16 / 9)
sg = lambda x: 1 / (1 + exp(-x)); e = sg(-5)
smooth = lambda t: min(max((sg(10 * (t - 0.5)) - e) / (1 - 2 * e), 0.0), 1.0)
n = W * H * 3 // 2
# Einblenden aus dem alten Final gemessen (Frame: Verschiebung px, Deckkraft)
TAB = {1228: (61, 0.02), 1229: (59, 0.064), 1230: (54, 0.156), 1231: (46, 0.306), 1232: (37, 0.484), 1233: (26, 0.647),
       1234: (17, 0.807), 1235: (10, 0.915), 1236: (5, 0.973), 1237: (3, 1.0), 1238: (1, 1.0)}
i = 0
while True:
    b = sys.stdin.buffer.read(n)
    if len(b) < n:
        break
    if i == 1227:
        P = planes(b)
        HALT = [P[0][320:1090, 150:1260].copy(), P[1][160:545, 75:630].copy(), P[2][160:545, 75:630].copy()]
    elif 1228 <= i <= 1238:
        # Einblenden der Karte (0,18 s) nicht nachbilden: Kartenbereich bleibt wie davor, Karte steht ab 1239 fertig da
        P = planes(b)
        P[0][320:1090, 150:1260] = HALT[0]; P[1][160:545, 75:630] = HALT[1]; P[2][160:545, 75:630] = HALT[2]
        b = b"".join(p.astype(np.uint8).tobytes() for p in P)
    elif i >= 1239:
        P = planes(b)
        # Datumsband weg: Kartenbereich mit weichem Rand aus der Karte ohne Datum kopieren (Differenz liess einen Schatten)
        for k, (y0, y1, x0, x1) in enumerate(BOX2):
            P[k][y0:y1, x0:x1] = np.rint(P[k][y0:y1, x0:x1] * (1 - GW2[k]) + OHNE[k][y0:y1, x0:x1] * GW2[k]).astype(np.int16)
        for k, (y0, y1, x0, x1) in enumerate(LBOX):
            P[k][y0:y1, x0:x1] = np.rint(P[k][y0:y1, x0:x1] * (1 - GW[k]) + LED[k][y0:y1, x0:x1] * GW[k]).astype(np.int16)
        b = b"".join(np.clip(p, 0, 255).astype(np.uint8).tobytes() for p in P)
    sys.stdout.buffer.write(b)
    i += 1
sys.stderr.write(f"Frames {i}\n")
