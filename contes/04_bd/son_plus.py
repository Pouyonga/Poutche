# Bruitages ajoutés pour la version dessin animé, posés sur la bande-son de ../03_anime/son.py (voix, musique et ambiances inchangées).
# usage : python son_plus.py <mix.wav> <sortie.wav>
import numpy as np,soundfile as sf,sys
from scipy.signal import butter,sosfilt
SR=48000;rng=np.random.default_rng(11);M,_=sf.read(sys.argv[1]);N=len(M);X=np.zeros((N,2))
def filt(x,a,b):return sosfilt(butter(2,[a,b],'bp',fs=SR,output='sos'),x)
T=lambda d:np.arange(int(d*SR))/SR
def pose(x,t,g,p=0):
    i=int(t*SR);x=x[:N-i];a=(p+1)*np.pi/4;X[i:i+len(x)]+=np.outer(x/np.abs(x).max()*g,[np.cos(a)*1.414,np.sin(a)*1.414])
def souffle(d=.35):t=T(d);return filt(rng.normal(0,1,len(t)),500,4200)*np.sin(np.pi*t/d)**2
def tampon():t=T(.4);return np.sin(2*np.pi*70*t)*np.exp(-t*18)+filt(rng.normal(0,1,len(t)),150,1800)*np.exp(-t*45)*1.2
def allumette():t=T(.9);return filt(rng.normal(0,1,len(t)),1800,9000)*(np.exp(-t*9)*np.minimum(1,t/.02)+.25*np.exp(-t*2.5))
def page():t=T(.5);return filt(rng.normal(0,1,len(t)),1300,7500)*(np.exp(-((t-.13)/.07)**2)+.7*np.exp(-((t-.32)/.08)**2))
def piece():t=T(.45);f=rng.uniform(3300,4200);return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in[(1,.6,15),(1.47,.5,19),(2.09,.35,26)])
def moto(d):t=T(d);f=62+10*np.sin(2*np.pi*t/d);ph=2*np.pi*np.cumsum(f)/SR;return filt(np.sign(np.sin(ph))*.5+rng.normal(0,.25,len(t)),70,900)*np.sin(np.pi*t/d)**1.2
def poule():
    o=np.zeros(int(.9*SR))
    for s in(0,.22,.5):t=T(.11);i=int(s*SR);o[i:i+len(t)]+=sum(np.sin(2*np.pi*(620+260*np.sin(np.pi*t/.11))*h*t)/h for h in(1,2,3))*np.sin(np.pi*t/.11)**2
    return o
def tiroir():t=T(.7);return filt(rng.normal(0,1,len(t)),120,1400)*(.5+.5*np.sign(np.sin(2*np.pi*22*t)))*np.sin(np.pi*t/.7)
for t in(1.86,5.05,35.92,146.85,217.55):pose(souffle(),t-.15,.045)           # changements de plan forts
pose(moto(3.2),10.2,.05,-.2)
for t,p in((11.3,.4),(66.6,.2),(107.0,0),(125.9,.4),(303.0,.4)):pose(poule(),t,.028,p)
for t in(10.45,64.65,70.1,84.1,106.8,282.85):pose(souffle(.18),t,.03)            # petits panneaux
pose(tampon(),28.55,.11);pose(tampon(),168.1,.20);pose(tampon(),269.35,.12)      # 300 000, PAS PAYÉ, DETTE
pose(allumette(),117.3,.11,.2);pose(tiroir(),212.6,.13)
for i in range(9):pose(piece(),112.85+i*.14,.022,rng.uniform(-.6,.6))
for t in(226.75,233.75,234.5,235.15):pose(page(),t,.06)
Y=M+X*.5;p=np.abs(Y).max();Y*=min(1,.84/p);sf.write(sys.argv[2],Y,SR);print('crête',round(p,3))
