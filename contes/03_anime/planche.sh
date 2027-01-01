#!/bin/bash
# planche.sh <scene> <t0> <t1> <pas> <sortie.jpg> [colonnes]
cd "$(dirname "$0")/film"; T=$(mktemp -d); N=${6:-5}
for g in 0 1 2 3; do (A=$(python3 -c "
t=$2;i=0;o=[]
while t<$3:
    if i%4==$g:o+=['$1','%.2f'%t,'-','$T/%03d.jpg'%i]
    t+=$4;i+=1
print(' '.join(o))"); [ -n "$A" ] && node rendu.js image $A) & done; wait
K=$(ls $T | wc -l); ffmpeg -y -loglevel error -framerate 1 -i $T/%03d.jpg -vf "scale=480:-1,tile=${N}x$(( (K+N-1)/N )):padding=3" -frames:v 1 $5; rm -r $T
