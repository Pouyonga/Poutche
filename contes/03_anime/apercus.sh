#!/bin/bash
# apercus.sh <dossier> [fraction du plan] : une image par plan, en planches de 20
cd "$(dirname "$0")/film"; D=$1; F=${2:-.6}; mkdir -p $D; rm -f $D/p*.jpg $D/planche*.jpg
node debuts.js 2>/dev/null > $D/d.json
for g in 0 1 2 3; do (A=$(node -e "const l=require('$D/d.json'),n=l.length-1,o=[];for(let i=$g;i<n;i+=4)o.push('film',(l[i]+(l[i+1]-l[i])*$F).toFixed(2),'-','$D/p'+String(i).padStart(3,'0')+'.jpg');console.log(o.join(' '))"); node rendu.js image $A) & done; wait
ffmpeg -y -loglevel error -framerate 1 -i $D/p%03d.jpg -vf "scale=600:-1,tile=4x5:padding=4" $D/planche%d.jpg
