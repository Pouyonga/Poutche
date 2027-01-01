#!/bin/bash
# planche-contact : apercus.sh <sortie.jpg> <u> plan…   (4 rendus en parallèle, dans un dossier neuf à chaque fois)
S=$(mktemp -d /tmp/claude-0/s/316039155460/scratchpad/ap.XXXX); O=$1; U=$2; shift 2; i=0; A=("" "" "" "")
for p in "$@"; do A[$((i%4))]+=" $p $U $S/$(printf %02d $i).jpg"; i=$((i+1)); done
for a in "${A[@]}"; do [ -n "$a" ] && node film/rendu.js image $a & done; wait
ffmpeg -y -loglevel error -pattern_type glob -i "$S/*.jpg" -vf "scale=640:-1,tile=3x$(( (i+2)/3 )):padding=6" -frames:v 1 $O
