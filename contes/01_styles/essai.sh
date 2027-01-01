#!/bin/bash
# planche des 5 styles : essai.sh <sortie.jpg> <t> <bouche>
cd "$(dirname "$0")"; S=$(mktemp -d); for s in gouache bd papier verre lino; do timeout 100 node rendu.js image $s $2 $3 $S/$s.jpg & done; wait
ffmpeg -y -loglevel error -i $S/gouache.jpg -i $S/bd.jpg -i $S/papier.jpg -i $S/verre.jpg -i $S/lino.jpg -filter_complex "[0]scale=960:-1[a];[1]scale=960:-1[b];[2]scale=960:-1[c];[3]scale=960:-1[d];[4]scale=960:-1,pad=1920:540[e];[a][b]hstack[x];[c][d]hstack[y];[x][y][e]vstack=3" -frames:v 1 $1
