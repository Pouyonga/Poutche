# Version allégée d'une vidéo finie + morceaux de 12 Mo pour le Kit.
# usage : python3 livrer.py <dossier_video> V09-soldes   (lit video.mp4 ; écrit V09-soldes.mp4 et kit/V09-soldes_00.mp4, …)
import sys, os, glob, json, subprocess
D, NOM = sys.argv[1:3]; src, out, kit = os.path.join(D, 'video.mp4'), os.path.join(D, NOM + '.mp4'), os.path.join(D, 'kit')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-c:v', 'libx264', '-preset', 'medium', '-crf', '23', '-maxrate', '6M', '-bufsize', '12M', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', out], check=True)
duree = lambda f: float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True, check=True).stdout)
assert abs(duree(src) - duree(out)) < .2, 'durée différente de la vidéo de départ'
os.makedirs(kit, exist_ok=True)
for f in glob.glob(os.path.join(kit, NOM + '_*.mp4')): os.remove(f)
data = open(out, 'rb').read(); T = 12_000_000; parts = []
for i in range(0, len(data), T):
    f = os.path.join(kit, f'{NOM}_{i // T:02d}.mp4'); open(f, 'wb').write(data[i:i + T]); parts.append({'path': os.path.abspath(f), 'size': len(data[i:i + T])})
print(json.dumps({'fichier': os.path.abspath(out), 'size': len(data), 'parts': parts}, ensure_ascii=False, indent=1))
