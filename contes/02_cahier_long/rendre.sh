#!/bin/bash
# rendre.sh <dossier> : rendu complet en morceaux de 250 images, 4 à la fois ; reprend où il s'est arrêté
cd "$(dirname "$0")/film"; D=$1; mkdir -p $D; N=8052
seq 0 250 $((N-1)) | xargs -P4 -I{} bash -c 'i={}; j=$((i+250)); [ $j -gt '$N' ] && j='$N'; o='$D'/c$(printf %05d $i).mp4; [ -s $o ] || { node rendu.js film film $i $j $o.part.mp4 && mv $o.part.mp4 $o && echo $i; }'
