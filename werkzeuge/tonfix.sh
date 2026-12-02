#!/bin/bash
# tonfix.sh <datei.mp4>: Ton auf Bildlänge, True Peak sicher unter -1 dBTP (Limiter -2 dB vor AAC), Bild unverändert
f=$1; vd=$(ffprobe -v error -select_streams v:0 -show_entries stream=duration -of csv=p=0 "$f")
ffmpeg -v error -y -i "$f" -c:v copy -af "alimiter=limit=0.79:attack=3:release=40:level=false,apad=whole_dur=$vd,atrim=0:$vd" -c:a aac -b:a 160k -movflags +faststart "${f%.mp4}_tp.mp4" && mv "${f%.mp4}_tp.mp4" "$f"
ffmpeg -hide_banner -nostats -i "$f" -af ebur128=peak=true -f null - 2>&1 | grep "Peak:" | tail -1 | sed "s|^|$(basename $f) TP|"
ffprobe -v error -show_entries stream=codec_type,duration -of csv=p=0 "$f" | tr '\n' ' '; echo
