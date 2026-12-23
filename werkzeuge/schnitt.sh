#!/bin/bash
# Watt?! Schnitt: legt pro Szene die Stimme unter das gerenderte Bild und hängt alles zusammen.
# Aufruf: schnitt.sh <render-ordner mit Szene01.mp4..> <stimm-ordner mit s01.wav..> <ziel.mp4> [arbeitsordner]
# Die Szenen sind mit WATT_CUES auf die Stimmlänge gerendert; der Ton startet 0,2 s nach Szenenbeginn.
# CRF=22 vor dem Aufruf: kleinere Datei (GitHub nimmt höchstens 100 MiB je Datei); Standard 18.
# Ist eine Szene doch kürzer als Ton + 0,6 s, wird ihr letztes Bild gehalten.
set -e
V=$1; A=$2; ZIEL=$3; O=${4:-$(mktemp -d)}
mkdir -p "$O"; rm -f "$O"/t*.mp4 "$O"/list.txt
for v in "$V"/Szene*.mp4; do
  i=$(basename "$v" .mp4); i=${i#Szene}
  va=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$v")
  au=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$A/s$i.wav")
  need=$(python3 -c "print(max($va, $au+0.8))")
  pad=$(python3 -c "print(max(0.0, $need-$va))")
  ffmpeg -v error -y -i "$v" -i "$A/s$i.wav" -filter_complex \
    "[0:v]tpad=stop_mode=clone:stop_duration=$pad,fps=60,format=yuv420p[v];[1:a]adelay=200|200,aresample=48000,apad,atrim=0:$need,loudnorm=I=-16:TP=-1.5,alimiter=limit=0.84:attack=3:release=40:level=false[a]" \
    -map "[v]" -map "[a]" -t "$need" -c:v libx264 -preset medium -crf ${CRF:-18} -c:a aac -b:a 160k "$O/t$i.mp4"
  echo "file '$O/t$i.mp4'" >> "$O/list.txt"
  echo "Szene$i: Bild $va s, Ton $au s, Länge $need s"
done
ffmpeg -v error -y -f concat -safe 0 -i "$O/list.txt" -c copy "$ZIEL"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$ZIEL"
