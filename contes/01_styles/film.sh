#!/bin/bash
# film.sh <dossier> : anime les 5 styles (165 images chacun, 4 rendus à la fois) -> clips/N_nom.mp4
cd "$(dirname "$0")"; T=$1; mkdir -p clips $T
J=(); for s in gouache bd papier verre lino; do for k in 0 1 2; do J+=("$s $((k*55)) $((k*55+55)) $T/$s$k.mp4"); done; done
printf '%s\n' "${J[@]}" | xargs -P4 -L1 node rendu.js film
n=0; for s in gouache bd papier verre lino; do n=$((n+1)); printf "file '$s%d.mp4'\n" 0 1 2 > $T/$s.txt; ffmpeg -y -loglevel error -f concat -safe 0 -i $T/$s.txt -i son.wav -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart clips/${n}_$s.mp4; done
