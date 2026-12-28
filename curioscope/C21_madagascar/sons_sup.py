# Sons recréés (aucun enregistrement) : deux petits coups de bois par mot jumeau, un à gauche (Madagascar), un à droite (Bornéo) -> sons_sup.wav
import json,sys,numpy as np,soundfile as sf
sys.path.insert(0,'../../fabrique');from temps import resolve
T=json.load(open('timings.json'));R=lambda r:resolve(r,T);SR=44100;N=int(T[-1]['end']*SR)+SR;o=np.zeros((N,2));g=np.random.default_rng(3)
def pose(t,x,v=1,pan=0):
    i=int(t*SR);n=min(len(x),N-i);o[i:i+n,0]+=x[:n]*v*(1-max(0,pan));o[i:i+n,1]+=x[:n]*v*(1+min(0,pan))
def bois(f):
    t=np.arange(int(.22*SR))/SR;x=np.sin(2*np.pi*f*t)*np.exp(-t*34)+.45*np.sin(2*np.pi*f*2.71*t)*np.exp(-t*60)+.12*g.normal(0,1,len(t))*np.exp(-t*300)
    return x/np.abs(x).max()
def couple(t,ec=.2,v=.13): pose(t,bois(330),v,-.55);pose(t+ec,bois(392),v,.55)
for r in('s2+0.05','s31:fin','s32:fin','s33:fin','s34:fin','s35:fin','s43','s47','s50:fin','s170','s191'): couple(R(r)+.06)
sf.write('sons_sup.wav',o.astype('float32'),SR)
