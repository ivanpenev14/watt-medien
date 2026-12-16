"""Abspann-Datum im fertigen Final tauschen: yuv420p-Frames 2560x1440 von stdin, Karte Alt/Neu als PNG (gleicher Titel).
Aufruf: patch2.py alt.png neu.png  -> stdout Frames. Kartenbereich wird während des Einblendens (16 Frames) gehalten,
ab der fertig stehenden Karte kommt im Datumsfeld Bild + (Neu - Alt) dazu."""
import sys, subprocess, numpy as np
W, H = 2560, 1440; n = W * H * 3 // 2
def planes(b):
    y = np.frombuffer(b, np.uint8, W * H).reshape(H, W)
    u = np.frombuffer(b, np.uint8, W * H // 4, W * H).reshape(H // 2, W // 2)
    v = np.frombuffer(b, np.uint8, W * H // 4, W * H * 5 // 4).reshape(H // 2, W // 2)
    return [p.astype(np.int16) for p in (y, u, v)]
def png(p): return planes(subprocess.check_output(["ffmpeg", "-v", "error", "-i", p, "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], stdin=subprocess.DEVNULL))
A, N = png(sys.argv[1]), png(sys.argv[2])
D = [b - a for a, b in zip(A, N)]
ys, xs = np.where(np.abs(D[0]) > 4)
y0, y1, x0, x1 = (ys.min() - 24) // 2 * 2, (ys.max() + 26) // 2 * 2, (xs.min() - 24) // 2 * 2, (xs.max() + 26) // 2 * 2
def gewicht(h, w, f):
    gy = np.minimum(np.minimum(np.arange(h) + 1, h - np.arange(h)) / f, 1.0)
    gx = np.minimum(np.minimum(np.arange(w) + 1, w - np.arange(w)) / f, 1.0)
    return np.outer(gy, gx)
GW = [gewicht(y1 - y0, x1 - x0, 12), gewicht(y1 // 2 - y0 // 2, x1 // 2 - x0 // 2, 6), gewicht(y1 // 2 - y0 // 2, x1 // 2 - x0 // 2, 6)]
BOX = [(y0, y1, x0, x1), (y0 // 2, y1 // 2, x0 // 2, x1 // 2), (y0 // 2, y1 // 2, x0 // 2, x1 // 2)]
KA = [(320, 1090, 150, 1260), (160, 545, 75, 630), (160, 545, 75, 630)]
puffer = []; fertig = False; i = 0; out = sys.stdout.buffer
def mass(P): return float(np.abs(P[0][y0 - 24:y1 + 24, x0 - 24:x1 + 24] - A[0][y0 - 24:y1 + 24, x0 - 24:x1 + 24]).mean())
def flush_halten():
    # die letzten 16 Frames vor «fertig»: Kartenbereich wie im Frame davor
    k = max(0, len(puffer) - 16)
    for j, b in enumerate(puffer):
        if j < k or k == 0:
            out.write(b)
        else:
            P = planes(b); Q = planes(puffer[k - 1])
            for p, q, (a, c, d, e) in zip(P, Q, KA): p[a:c, d:e] = q[a:c, d:e]
            out.write(b"".join(p.astype(np.uint8).tobytes() for p in P))
    sys.stderr.write(f"gehalten ab Frame {i - len(puffer) + k} bis {i - 1}\n")
while True:
    b = sys.stdin.buffer.read(n)
    if len(b) < n: break
    if not fertig:
        P = planes(b); m = mass(P)
        if m < 1.5:
            fertig = True; sys.stderr.write(f"Karte fertig ab Frame {i} (Mass {m:.2f})\n"); flush_halten(); puffer = []
        else:
            puffer.append(b)
            if len(puffer) > 40: out.write(puffer.pop(0))
    if fertig:
        P = planes(b)
        # Datumsband weg: Bereich mit weichem Rand aus der Karte ohne Datum kopieren (Differenz liesse einen Schatten)
        for k, (a, c, d, e) in enumerate(BOX): P[k][a:c, d:e] = np.rint(P[k][a:c, d:e] * (1 - GW[k]) + N[k][a:c, d:e] * GW[k]).astype(np.int16)
        out.write(b"".join(np.clip(p, 0, 255).astype(np.uint8).tobytes() for p in P))
    i += 1
if not fertig:
    for b in puffer: out.write(b)
    sys.stderr.write("KARTE NIE FERTIG\n")
sys.stderr.write(f"Frames {i}, Box {BOX[0]}\n")
