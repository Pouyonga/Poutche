#!/bin/bash
# voir.sh <sortie.jpg> <colonnes> <scene:t> ... : planche de contrôle
cd "$(dirname "$0")/film"; O=$1; K=$2; shift 2; D=$(mktemp -d); i=0; for g in 0 1 2 3; do A[$g]=; done
rm -f $O; for s in "$@"; do g=$((i%4)); A[$g]+=" ${s%%:*} ${s##*:} - $D/$(printf %03d $i).jpg"; i=$((i+1)); done
for g in 0 1 2 3; do [ -n "${A[$g]}" ] && (node rendu.js image ${A[$g]} 2>&1 | grep -E "ERREUR|Error|at " | head -6) & done; wait
ffmpeg -y -loglevel error -i $D/%03d.jpg -vf "scale=800:-1,tile=${K}x$(((i+K-1)/K)):padding=4" -frames:v 1 $O; rm -r $D
