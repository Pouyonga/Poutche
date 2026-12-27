# rendu par morceaux de 20 s, 4 à la fois ; relancer « bash rendu.sh 3 7 » ne refait que ces morceaux, puis assemble
N=$(python3 -c "import soundfile as s;print(int(s.info('voice.wav').duration*30))"); L=600; K=$(( (N+L-1)/L ))
[ $# = 0 ] && set -- $(seq 0 $((K-1)))
echo "$@" | tr ' ' '\n' | xargs -P4 -I{} bash -c 'a=$(({}*'$L'));b=$((a+'$L'));[ $b -gt '$N' ] && b='$N';python3 ../../fabrique/montage.py . --troncon $a $b troncons/{}.mp4 >/dev/null && echo fait {}'
for i in $(seq 0 $((K-1))); do echo "file 'troncons/$i.mp4'"; done > liste.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i liste.txt -i mix.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart video.mp4 && ffprobe -v error -show_entries format=duration,size -of csv=p=0 video.mp4
