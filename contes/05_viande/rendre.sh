#!/bin/bash
# Rendu du film entier (4 processus) puis assemblage. usage : ./rendre.sh <dossier de travail> <son.wav> <sortie.mp4>
cd "$(dirname "$0")"; export R=$1; mkdir -p $R; export N=12365
seq 0 250 $((N-1)) | xargs -P4 -I{} bash -c 'i={}; f=$R/c$(printf %05d $i).mp4; j=$((i+250)); [ $j -gt $N ] && j=$N; [ -s $f ] || { node film/rendu.js film film $i $j $R/t$i.mp4 && mv $R/t$i.mp4 $f; }'
[ -s "$2" ] || exit 0
(cd $R; ls c*.mp4 | sed "s/.*/file '&'/" > l.txt); ffmpeg -y -loglevel error -f concat -safe 0 -i $R/l.txt -i $2 -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest $3
