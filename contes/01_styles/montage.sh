#!/bin/bash
# montage.sh : les 6 styles à la suite, numérotés -> livraison/les_6_styles.mp4 + planche + une image par style
cd "$(dirname "$0")"; mkdir -p livraison
D=$(python3 -c "import json;print(next(l['debut'] for l in json.load(open('../00_test/lignes.json')) if (l['sc'],l['i'])==('06',1))-.5)")
ffmpeg -y -loglevel error -ss $D -i ../00_test/livraison/Le_cahier_de_Lome.mp4 -t 7.3 -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k clips/6_ombres.mp4
N=("1  PEINTURE" "2  BANDE DESSINÉE" "3  PAPIER DÉCOUPÉ" "4  PEINTURE SOUS VERRE" "5  GRAVURE" "6  OMBRES (le film test)"); F=../00_test/film/polices/gros.ttf; I=(); G=""
i=0; for f in clips/[1-6]_*.mp4; do I+=(-i $f); G+="[$i:v]fps=25,scale=1920:1080,setsar=1,drawtext=fontfile=$F:text='${N[$i]}':fontsize=46:fontcolor=white:box=1:boxcolor=black@0.72:boxborderw=18:x=60:y=h-120[v$i];[$i:a]aresample=48000,aformat=channel_layouts=stereo[a$i];"; i=$((i+1)); done
for k in 0 1 2 3 4 5; do G+="[v$k][a$k]"; done
ffmpeg -y -loglevel error "${I[@]}" -filter_complex "${G}concat=n=6:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -preset medium -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart livraison/les_6_styles.mp4
i=0; J=(); for f in clips/[1-6]_*.mp4; do ffmpeg -y -loglevel error -ss 5.9 -i $f -frames:v 1 -q:v 2 -vf "drawtext=fontfile=$F:text='${N[$i]}':fontsize=56:fontcolor=white:box=1:boxcolor=black@0.72:boxborderw=18:x=50:y=h-130" livraison/$(basename $f .mp4).jpg; J+=(-i livraison/$(basename $f .mp4).jpg); i=$((i+1)); done
ffmpeg -y -loglevel error "${J[@]}" -filter_complex "[0]scale=960:540[a];[1]scale=960:540[b];[2]scale=960:540[c];[3]scale=960:540[d];[4]scale=960:540[e];[5]scale=960:540[f];[a][b]hstack[x];[c][d]hstack[y];[e][f]hstack[z];[x][y][z]vstack=3" -frames:v 1 -q:v 2 livraison/planche.jpg
ffprobe -v error -show_entries format=duration,size -of csv=p=0 livraison/les_6_styles.mp4
