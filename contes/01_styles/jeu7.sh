#!/bin/bash
# jeu7.sh <dossier de travail> : rend la scène d'essai en 4 parties puis assemble avec les voix
set -e; cd "$(dirname "$0")"; D=$1; mkdir -p $D; [ -f son7.wav ] || python3 son_jeu7.py
for k in 0 1 2 3; do node rendu.js film jeu7 $((k*83)) $((k==3?331:k*83+83)) $D/c$k.mp4 & done; wait
printf "file 'c%d.mp4'\n" 0 1 2 3 > $D/c.txt
ffmpeg -y -loglevel error -f concat -i $D/c.txt -i son7.wav -c:v libx264 -preset fast -crf 18 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart livraison/8_nouveaux_personnages.mp4
