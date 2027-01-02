#!/bin/bash
# survol.sh <dossier> [pas=1] : tout le film en petites vignettes, planches de 48
cd "$(dirname "$0")/film"; D=$1; P=${2:-1}; mkdir -p $D; rm -f $D/*.jpg
for g in 0 1 2 3; do (A=$(python3 -c "
t=.3;i=0
while t<322:
    if i%4==$g: print('film','%.2f'%t,'-','$D/f%04d.jpg'%i,end=' ')
    t+=$P;i+=1"); node rendu.js image $A) & done; wait
ffmpeg -y -loglevel error -framerate 1 -i $D/f%04d.jpg -vf "scale=380:-1,tile=6x8:padding=3" $D/planche%d.jpg
