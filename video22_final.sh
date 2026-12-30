#!/bin/bash
# final.sh [klack-spitze, 0 = ohne Klack]: Schnitt (CRF 22) -> Klack (Szene 1 und 8) + Tonfix in EINEM Schritt -> Final
# Die Prüfungen (qualitaet, lieferungscheck) laufen danach getrennt.
set -e
S=/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad
SPITZE=${1:-0.2}
R=$S/v22/media/videos/video22_magnetfeld/1440p60
O=$S/v22/schnitt
mkdir -p $O/arbeit
CRF=22 bash $S/kanal/werkzeuge/schnitt.sh $R $S/kanal/video22/stimme $O/video22_roh.mp4 $O/arbeit
python3 - <<PY > $O/starts.txt
import subprocess
t = 0.0
for i in range(1, 9):
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration", "-of", "csv=p=0", "$O/arbeit/t%02d.mp4" % i]).split()[0])
    print(f"{i} {t:.3f} {d:.3f}")
    t += d
print(f"9 {t:.3f} 0")
PY
cat $O/starts.txt
vd=$(ffprobe -v error -select_streams v:0 -show_entries stream=duration -of csv=p=0 $O/video22_roh.mp4)
k1=$(grep -h "^KLACK Szene01" $S/v22/rend_Szene01.log | tail -1 | awk '{print $3}')
k8=$(grep -h "^KLACK Szene08" $S/v22/rend_Szene08.log | tail -1 | awk '{print $3}')
s8=$(awk '$1==8{print $2}' $O/starts.txt)
t1=$k1; t8=$(python3 -c "print(round($s8+$k8, 3))")
echo "Klack bei $t1 und $t8 (Szene 8 ab $s8)"
if [ "$SPITZE" = "0" ]; then
  ffmpeg -v error -y -i $O/video22_roh.mp4 -af "aresample=48000,alimiter=limit=0.79:attack=3:release=40:level=false,apad=whole_dur=$vd,atrim=0:$vd" \
    -c:v copy -c:a aac -ar 48000 -b:a 160k -movflags +faststart $O/video22_final_1440p.mp4
else
  python3 $S/v22/klack.py $O/klack.wav $vd $SPITZE $t1 $t8
  ffmpeg -v error -y -i $O/video22_roh.mp4 -i $O/klack.wav -filter_complex \
    "[0:a]aresample=48000[s];[s][1:a]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.79:attack=3:release=40:level=false,apad=whole_dur=$vd,atrim=0:$vd[a]" \
    -map 0:v -map "[a]" -c:v copy -c:a aac -ar 48000 -b:a 160k -movflags +faststart $O/video22_final_1440p.mp4
fi
ffprobe -v error -show_entries stream=codec_type,duration -of csv=p=0 $O/video22_final_1440p.mp4 | tr '\n' ' '; echo
cp $O/video22_final_1440p.mp4 $S/kanal/video22/video22_final_1440p.mp4
ls -l $S/kanal/video22/video22_final_1440p.mp4
md5sum $S/kanal/video22/video22_final_1440p.mp4
echo FERTIG
