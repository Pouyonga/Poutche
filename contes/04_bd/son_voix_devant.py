# Mixage « la voix d'abord » : musique et ambiances restent au moins 20 dB sous chaque réplique, et ne remontent pas entre deux mots.
# usage : python son_voix_devant.py <dossier avec pistes.npz et lignes.json> <sortie.wav>   (pistes.npz : V, mus, amb, fx, sil sortis de ../03_anime/son.py)
import numpy as np,soundfile as sf,json,subprocess,sys
from scipy.ndimage import uniform_filter1d,minimum_filter1d
D,S=sys.argv[1:3];SR=48000;p=np.load(D+'/pistes.npz');V,mus,amb,fx,sil=[p[k].astype('f4') for k in('V','mus','amb','fx','sil')];N=len(V)
L=json.load(open(D+'/lignes.json'));db=lambda x:20*np.log10(x+1e-9);P=480;M=N//P   # pas de 10 ms
niv=lambda x,w:np.sqrt(uniform_filter1d((x[:M*P].reshape(M,P,-1)**2).mean((1,2)),max(1,int(w*100))).clip(0))
bed=mus*.30+amb*.55;nb=niv(bed,.3);nf=niv(fx,.15)
ref=np.median([np.sqrt((V[int(l['debut']*SR):int(l['fin']*SR)]**2).mean()) for l in L])
cible=np.full(M,ref*10**(-10/20))                       # entre les répliques : 10 dB sous la voix
for l in L:                                            # pendant une réplique : 21 dB sous cette voix (voix plus douce = musique plus basse)
    i,j=int(l['debut']*SR),int(l['fin']*SR);v=np.sqrt((V[i:j]**2).mean());a,b=max(0,int((l['debut']-.35)*100)),int((l['fin']+.55)*100);cible[a:b]=np.minimum(cible[a:b],v*10**(-21/20))
def gain(n,c):g=np.minimum(1,c/(n+1e-9));g=minimum_filter1d(g,25);return uniform_filter1d(g,45)
G=lambda g:np.interp(np.arange(N),np.arange(M)*P+P/2,g).astype('f4')[:,None]
bed*=G(gain(nb,cible));fx*=.7*G(gain(nf*.7,cible*10**(10/20)))   # bruitages : brefs, 10 dB plus libres
fond=(bed+fx)*sil[:,None];out=V[:,None]+fond;out[-SR//2:]*=np.linspace(1,0,SR//2)[:,None]
sf.write(D+'/pre.wav',out/np.abs(out).max()*.9,SR)
subprocess.run(f'ffmpeg -y -loglevel error -i {D}/pre.wav -af acompressor=threshold=-18dB:ratio=1.6:attack=12:release=180,alimiter=limit=0.9 -ar 48000 {D}/pre2.wav',shell=True,check=True)
r=subprocess.run(f'ffmpeg -hide_banner -i {D}/pre2.wav -af loudnorm=print_format=json -f null -',shell=True,capture_output=True,text=True).stderr;m=json.loads(r[r.rindex('{'):])
subprocess.run(f"ffmpeg -y -loglevel error -i {D}/pre2.wav -af volume={-15-float(m['input_i'])}dB,alimiter=limit=0.84:level=0 -ar 48000 {S}",shell=True,check=True)
e=[]
for l in L:
    i,j=int(l['debut']*SR),int(l['fin']*SR);e.append((db(np.sqrt((V[i:j]**2).mean()))-db(np.sqrt((fond[i:j]**2).mean())),l['id']))
e.sort();print('écarts voix/fond les plus faibles (dB) :',[(round(float(a),1),k) for a,k in e[:8]])
nv=niv(V,.4);n=niv(fond,.4);parole=np.zeros(M,bool)
for l in L:parole[int(l['debut']*100):int(l['fin']*100)]=1
print('fond le plus fort, pendant la voix %.1f dB, hors voix %.1f dB ; voix moyenne %.1f dB'%(db(n[parole].max()),db(n[~parole].max()),db(ref)))
