"""Tonspur V16 (tau): ton_b (F-Zeitachse) + neue Szenen 22/23/25/28 + Satz in Szene 2 ersetzt. Alles samplegenau (800 Samples je Bild)."""
import wave, subprocess, sys, json, numpy as np
S = '/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad'
B = S + '/v16/tau/'; SR = 48000

def lies(f):
    w = wave.open(f); assert w.getframerate() == SR and w.getnchannels() == 1 and w.getsampwidth() == 2, f
    return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64)

def ff(src, dst, af):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', af, '-ac', '1', '-ar', str(SR), '-c:a', 'pcm_s16le', dst], check=True)
    return lies(dst)

def bilder(f):
    return int(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v', '-show_entries', 'stream=nb_read_frames',
                               '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip())

def rms_laut(x, fenster=0.05):
    n = int(fenster * SR); k = len(x) // n
    e = (x[:k * n].reshape(k, n) ** 2).mean(axis=1)
    laut = e[e > (10 ** (-35 / 20) * 32768) ** 2]
    return np.sqrt(laut.mean())

T = lies(S + '/v16/blitz/hoer/ton_b.wav')
assert len(T) == 27436 * 800
# --- Satz in Szene 2: «Du findest ihn im Kamerablitz, im Netzteil und im Rollladenmotor.» ---
tk = ff(B + 'hoer/takes/E_t3.wav', B + 'ton/E.wav', 'aresample=48000')
tk = tk[:int(3.93 * SR)]  # danach Einatmer (4,02-4,22 s)
hu = np.abs(tk) > 300
a, e = np.argmax(hu), len(tk) - np.argmax(hu[::-1])
tk = tk[max(0, a - 240):min(len(tk), e + 2400)]
tk[:240] *= np.linspace(0, 1, 240); tk[-2400:] *= np.linspace(1, 0, 2400)
ref = np.sqrt((rms_laut(T[int(20.3 * SR):int(32.3 * SR)]) ** 2 + rms_laut(T[int(37.2 * SR):int(43.7 * SR)]) ** 2) / 2)
g = ref / rms_laut(tk) * float(sys.argv[1] if len(sys.argv) > 1 else 1.0)
tk *= g
z0, z1 = int(32.36 * SR), int(37.12 * SR)
print('Satz 2: Take %.2f s, Gain %.2f, alt bis 36.72, neu bis %.2f' % (len(tk) / SR, g, 32.645 + len(tk) / SR), 'Rest im Fenster', np.abs(T[z0:z0 + 480]).max(), np.abs(T[z1 - 480:z1]).max())
T[z0:z1] = 0
s0 = int(32.645 * SR) - 240
assert s0 + len(tk) < z1
T[s0:s0 + len(tk)] += tk
# --- Einatmer zwischen «... speichert Ladung,» und «seine Kapazität» (alt 426,585-426,795 s) leiser ---
m0, m1, fl = int(426.585 * SR), int(426.795 * SR), int(0.015 * SR)
r = np.sqrt((T[m0:m1] ** 2).mean()); assert 300 < r < 1200, r
gw = np.ones(m1 - m0) * 0.05
gw[:fl] = 1 - 0.95 * (1 - np.cos(np.linspace(0, np.pi, fl))) / 2; gw[-fl:] = gw[:fl][::-1]
T[m0:m1] *= gw
# --- neue Szenen ---
R = B + 'media/videos/video16_tau/1440p60/'
N = {k: bilder(R + 'Szene%d.mp4' % k) for k in (22, 23, 25, 28)}
print('Bilder', N)
NORM = 'aresample=48000,loudnorm=I=-16.5:TP=-2:LRA=7,aresample=48000'
def block(nr, nb):
    x = ff(B + 'stimme/s%d.wav' % nr, B + 'ton/s%d_n.wav' % nr, NORM)
    x[-4800:] *= np.linspace(1, 0, 4800) ** 2
    x = np.concatenate([np.zeros(9600), x]); n = nb * 800
    if len(x) > n:
        assert np.abs(x[n:]).max() < 60, (nr, np.abs(x[n:]).max(), (len(x) - n) / SR)
        x = x[:n]
    print('Szene', nr, 'Stimme bis %.2f s, Block %.2f s' % ((len(x) - np.argmax(np.abs(x[::-1]) > 200)) / SR, n / SR))
    return np.concatenate([x, np.zeros(n - len(x))])
c = lambda t: int(round(t * SR))
teile = [T[:c(150.25)], block(22, N[22]), block(23, N[23] - 54), T[c(211.5):c(257.5)], block(25, N[25] - 60), T[c(282.1):c(423.15)],
         block(28, N[28]), T[c(423.15):]]
aus = np.concatenate(teile)
soll = (22171 + N[22] + N[23] + N[25] + N[28]) * 800
assert len(aus) == soll, (len(aus), soll)
st = np.cumsum([0] + [len(t) for t in teile]) / SR
print('Nahtstellen neu [s]:', [round(float(v), 4) for v in st])
json.dump({'naehte': [float(v) for v in st], 'bilder': N}, open(B + 'ton/naehte.json', 'w'))
w = wave.open(B + 'cut/ton.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes(np.clip(np.rint(aus), -32767, 32767).astype(np.int16).tobytes()); w.close()
print('ton.wav %.4f s = %d Bilder' % (len(aus) / SR, len(aus) // 800))
