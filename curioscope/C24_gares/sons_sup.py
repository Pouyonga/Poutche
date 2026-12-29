# Tic-tac recréé (aucun enregistrement) : un tic par minute, cinq puis quatre, posé sur l'aiguille -> sons_sup.wav
import json,numpy as np,soundfile as sf
T=json.load(open('timings.json'));P=json.load(open('anim/plan.json'))['nuit'];SR=44100;N=int(T[-1]['end']*SR)+3*SR;o=np.zeros((N,2));g=np.random.default_rng(4)
def tic(f,L=.35):
    t=np.arange(int(L*SR))/SR;x=np.sin(2*np.pi*f*t)*np.exp(-t*45)+.5*np.sin(2*np.pi*f*2.4*t)*np.exp(-t*80)+.35*np.sin(2*np.pi*140*t)*np.exp(-t*22)+.25*g.normal(0,1,len(t))*np.exp(-t*420)
    return x/np.abs(x).max()
def pose(t,x,v,p):
    i=int(t*SR);o[i:i+len(x),0]+=x*v*(1-max(0,p));o[i:i+len(x),1]+=x*v*(1+min(0,p))
e=P['e']
for k,(a,s) in enumerate(((e['tic'],e['pas']),(e['tic2'],e['pas2']))):
    for i in range(5-k): pose(P['t0']+a+i*s,tic(820 if i%2 else 1000),.32,.35)
sf.write('sons_sup.wav',o.astype('float32'),SR)
