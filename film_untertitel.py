"""Untertitel (ASS) fuer den Weihnachtsfilm im Hochformat 1080x1920: Stil wie make_short2 (Cap/Gelb), Position y 1470,
hoechstens zwei Zeilen zu ~30 Zeichen. Aufruf: python3 film_untertitel.py cues.json Klasse out.ass [gelb_indices]"""
import json, sys

def zeit(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def umbruch(s, maxz=30):
    if len(s) <= maxz:
        return s
    best, bd = None, 999
    for i, ch in enumerate(s):
        if ch == " " and abs(i - len(s) / 2) < bd:
            best, bd = i, abs(i - len(s) / 2)
    return s if best is None else s[:best] + "\\N" + s[best + 1:]

cues = json.load(open(sys.argv[1]))[sys.argv[2]]
gelb = {int(x) for x in sys.argv[4].split(",")} if len(sys.argv) > 4 else set()
kopf = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 2", "ScaledBorderAndShadow: yes", "", "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        "Style: Cap,Inter,52,&H00FAF7F5,&H00FAF7F5,&H0026180A,&H00000000,-1,0,0,0,100,100,0,0,1,6,0,5,100,100,0,1",
        "Style: Gelb,Inter,52,&H0000C4FF,&H0000C4FF,&H0026180A,&H00000000,-1,0,0,0,100,100,0,0,1,6,0,5,100,100,0,1",
        "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
zeilen = []
saetze = cues["saetze"]
for i, (a, b, text) in enumerate(saetze):
    ende = saetze[i + 1][0] - 0.05 if i + 1 < len(saetze) else b + 0.6
    # Doppelpunkt-Saetze («Und plötzlich:») mit dem naechsten zusammenziehen
    if text.endswith(":") and i + 1 < len(saetze) and len(text) + len(saetze[i + 1][2]) <= 60:
        continue
    if i > 0 and saetze[i - 1][2].endswith(":") and len(saetze[i - 1][2]) + len(text) <= 60:
        a = saetze[i - 1][0]; text = saetze[i - 1][2] + " " + text
    st = "Gelb" if i in gelb else "Cap"
    zeilen.append(f"Dialogue: 0,{zeit(a)},{zeit(ende)},{st},,0,0,0,,{{\\pos(540,1470)}}{umbruch(text)}")
open(sys.argv[3], "w").write("\n".join(kopf + zeilen) + "\n")
print(len(zeilen), "Untertitel →", sys.argv[3])
