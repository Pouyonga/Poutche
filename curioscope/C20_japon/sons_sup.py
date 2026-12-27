# Sons recréés pour cette vidéo (aucun enregistrement) : ronflements de transformateur, tic-tac des deux horloges -> sons_sup.wav
import json,sys,numpy as np,soundfile as sf
sys.path.insert(0,'../../fabrique');from temps import resolve
T=json.load(open('timings.json'));R=lambda r:resolve(r,T);SR=44100;N=int(T[-1]['end']*SR)+SR;o=np.zeros((N,2));g=np.random.default_rng(3)
def pose(t,x,v=1,pan=0):
    i=int(t*SR);n=min(len(x),N-i);o[i:i+n,0]+=x[:n]*v*(1-max(0,pan));o[i:i+n,1]+=x[:n]*v*(1+min(0,pan))
def ronfle(f,d):   # le noyau vibre deux fois par aller-retour : 100 Hz pour du 50, 120 Hz pour du 60 ; harmoniques audibles sur un téléphone
    t=np.arange(int(d*SR))/SR;x=sum(a*np.sin(2*np.pi*f*k*t+p) for k,a,p in((1,1,0),(2,.8,1.1),(3,.55,.4),(4,.42,2),(5,.22,.7),(6,.16,1.9)))
    x*=1+.05*np.sin(2*np.pi*1.3*t);e=np.clip(np.minimum(t,d-t)/.12,0,1);return x/np.abs(x).max()*e
pose(R('s29:fin')+.05,ronfle(100,R('s30')-R('s29:fin')-.15),.18);pose(R('s30:fin')+.05,ronfle(120,R('s31')-R('s30:fin')-.15),.18)
def tic(f):
    t=np.arange(int(.05*SR))/SR;return (np.sin(2*np.pi*f*t)+.5*g.normal(0,1,len(t)))*np.exp(-t*130)
a,b=R('s41')+.5+.2,R('s42')-.35
for f,pas,pan in((1500,.42,.75),(2100,.35,-.75)):   # six coups à l'ouest (à gauche) pour cinq à l'est (à droite)
    for t in np.arange(a,b,pas): pose(t,tic(f),.13,pan)
sf.write('sons_sup.wav',o.astype('float32'),SR)
