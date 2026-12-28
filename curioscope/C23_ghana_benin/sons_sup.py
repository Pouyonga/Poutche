# Sons recréés (aucun enregistrement) : papier gommé qu'on décolle, étiquette qu'on plaque -> sons_sup.wav
import json,sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
sys.path.insert(0,'../../fabrique');from temps import resolve
T=json.load(open('timings.json'));R=lambda r:resolve(r,T);SR=44100;N=int((T[-1]['end']+2)*SR);o=np.zeros((N,2));g=np.random.default_rng(3)
def pose(t,x,v=1,pan=0):
    i=max(0,int(t*SR));n=min(len(x),N-i);o[i:i+n,0]+=x[:n]*v*(1-max(0,pan));o[i:i+n,1]+=x[:n]*v*(1+min(0,pan))
def bande(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def decolle(d):   # arrachage : petits craquements de plus en plus serrés
    n=int(d*SR);t=np.linspace(0,1,n);b=bande(g.normal(0,1,n),900,7000);gr=np.repeat(g.random(n//180+1)**3,180)[:n];x=b*(.25+gr)*np.sin(np.pi*t)**.6*(.5+.5*t);return x/np.abs(x).max()
def plaque():
    n=int(.16*SR);t=np.arange(n)/SR;x=np.sin(2*np.pi*95*t)*np.exp(-t*38)+.5*bande(g.normal(0,1,n),500,3500)*np.exp(-t*70);return x/np.abs(x).max()
pose(R('s0/w:empire')-.9,decolle(.5),.10);pose(R('s0/w:empire')+.32,plaque(),.16,-.3)
pose(R('s15')+.1,plaque(),.16,-.3)
pose(R('s63/w:Ghana')+.1,plaque(),.16)
pose(R('s107')-.75,decolle(1.3),.13);pose(R('s108'),decolle(.6),.09);pose(R('s109')-.55,decolle(.55),.17)
pose(R('s113/w:leff')+.1 if 0 else R('s113:fin')-.3,plaque(),.14)
sf.write('sons_sup.wav',o.astype('float32'),SR)
