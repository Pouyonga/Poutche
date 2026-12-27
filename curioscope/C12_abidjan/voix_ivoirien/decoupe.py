# Découpe du vocal (l'original reste hors du dépôt) : python3 decoupe.py v.wav
import subprocess,sys
C=dict(ce_soir=(.38,2.32),enjailler=(5.82,6.98),nouchi=(8.95,9.88),cadeauter=(10.6,11.55),siester=(12.12,13.22),zouglou=(13.95,14.88),gaou=(15.9,16.75),mogo=(17.98,18.66),bramogo=(21.18,22.2),djor=(22.88,23.5),vais_djor=(27.3,29.8),veux=(43.28,46.98),gaou_meme=(63.0,65.85),yafohi=(66.42,69.32),yafohi2=(70.4,71.2))
for k,(a,b) in C.items():
    d=b-a
    subprocess.run(f"ffmpeg -v error -y -ss {a} -t {d} -i {sys.argv[1]} -af highpass=f=80,afftdn=nr=8,afade=t=in:d=0.02,afade=t=out:st={d-0.05:.3f}:d=0.05,loudnorm=I=-17:TP=-2:LRA=7,aresample=48000 -ac 1 {k}.wav".split(),check=True)
