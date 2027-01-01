#!/bin/bash
# Rendu complet : rendre.sh <dossier de travail>  (4 morceaux en parallèle, environ 3 minutes) -> livraison/Le_cahier_de_Lome.mp4
set -e; T=${1:?dossier}; cd "$(dirname "$0")"; node film/debuts.js
N=$(python3 -c "import json;print(int(json.load(open('debuts.json'))['fin']*25))"); P=(); : > $T/liste.txt
for k in 0 1 2 3; do node film/rendu.js film $((N*k/4)) $((N*(k+1)/4)) $T/seg$k.mp4 & P+=($!); echo "file seg$k.mp4" >> $T/liste.txt; done
for p in ${P[@]}; do wait $p; done
ffmpeg -y -loglevel error -f concat -i $T/liste.txt -i mix.wav -c:v libx264 -preset medium -crf 23 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart livraison/Le_cahier_de_Lome.mp4
ffprobe -v error -show_entries format=duration,size:stream=width,height,r_frame_rate,nb_frames -of default=nw=1 livraison/Le_cahier_de_Lome.mp4
