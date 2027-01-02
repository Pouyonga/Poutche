#!/bin/bash
# planche.sh <t0> <t1> <pas> <sortie.jpg> [colonnes]
cd "$(dirname "$0")/film"; D=$(mktemp -d); N=$(python3 -c "print(int(($2-$1)/$3+1e-6)+1)")
for g in 0 1 2 3; do (A=$(python3 -c "
for i in range($g,$N,4): print('aveu','%.3f'%($1+i*$3),'-','$D/%04d.jpg'%i,end=' ')"); [ -n "$A" ] && node rendu.js image $A) & done; wait
ffmpeg -y -loglevel error -i $D/%04d.jpg -vf "scale=640:-1,tile=${5:-5}x$(( (N+${5:-5}-1)/${5:-5} )):padding=4" -frames:v 1 $4; rm -r $D
