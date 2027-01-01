# usage : ap.sh sortie.jpg t1,t2,...   (planche d'aperçus)
rm -f ap_*.jpg; node render.js ap $2 && ffmpeg -v error -y -pattern_type glob -i 'ap_*.jpg' -vf scale=640:-1,tile=3x6:padding=6 -frames:v 1 $1; rm -f ap_*.jpg
