ffmpeg -v error -y -f concat -i seg/l.txt -c copy video_sansson.mp4
ffmpeg -v error -y -i video_sansson.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart pythagore.mp4
