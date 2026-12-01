import sys, json, subprocess, wave
import numpy as np
sys.path.insert(0, "/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad/kanal/werkzeuge")
import elevenlabs_tts as e
D="/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad/v15/strom"
vor="Trotzdem steht da dein Gewicht auf hundert Gramm genau."
V={"f":"Wie wiegt die Waage mit Strom?","p":"Wie wiegt die Waage mit Strom."}
def lade(p):
    w=wave.open(p); y=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float)/32768; return y,w.getframerate()
def f0(seg,sr):
    seg=seg-seg.mean()
    if np.sqrt((seg**2).mean())<0.01: return None
    c=np.correlate(seg,seg,'full')[len(seg)-1:]; lo,hi=int(sr/300),int(sr/70)
    k=lo+np.argmax(c[lo:hi]); return sr/k if c[k]>0.3*c[0] else None
for name,text in V.items():
    for t in (1,2,3):
        mp3,al=e.sprich(text,vor,"",None); n=f"w{name}_t{t}"
        open(f"{D}/{n}.mp3","wb").write(mp3); json.dump(al,open(f"{D}/{n}.align.json","w"))
        subprocess.run(["ffmpeg","-v","error","-y","-i",f"{D}/{n}.mp3","-ar","48000","-ac","1",f"{D}/{n}.wav"],check=True)
        ch,st,en=al["characters"],al["character_start_times_seconds"],al["character_end_times_seconds"]
        k=max(x for x,c in enumerate(ch) if not c.isspace()); a0=min(x for x,c in enumerate(ch) if not c.isspace())
        txt="".join(ch); j=txt.find("Strom"); t0=st[j]; ende=en[j+4]
        y,sr=lade(f"{D}/{n}.wav"); fr=[f0(y[int(x*sr):int((x+0.04)*sr)],sr) for x in np.arange(t0,ende-0.03,0.02)]
        v=[x for x in fr if x]; h=len(v)//2
        print(n,"Sprache",round(st[a0],2),"-",round(en[k],2),"Strom",round(t0,2),"-",round(ende,2),"f0 1.H",round(np.median(v[:h])) if h else 0,"2.H",round(np.median(v[h:])) if v[h:] else 0,"Ende",round(np.median(v[-4:])) if len(v)>=4 else 0,"Holperer",e.holperer(mp3,al))
