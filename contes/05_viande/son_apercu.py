# Son de l'aperçu (0 à 45 s) : instruments de ../03_anime/son.py, puis mixage « voix devant ». Lancer depuis ce dossier.
import os,subprocess
s=open('../03_anime/son.py').read();s=s[:s.index('# accroche : tension')].replace('FIN=322.1','FIN=45.0');exec(s)
def souffle(d=.35):t=np.arange(int(d*SR))/SR;return filt(rng.normal(0,1,len(t)),500,4200)*np.sin(np.pi*t/d)**2
def metal():t=np.arange(int(.8*SR))/SR;return sum(a*np.sin(2*np.pi*fr*t)*np.exp(-t*k) for fr,a,k in[(410,1,9),(905,.6,12),(1630,.35,16),(2710,.2,22)])+filt(rng.normal(0,1,len(t)),900,5000)*np.exp(-t*60)*.6
def grillons(n):
    t=np.arange(n)/SR;o=np.zeros(n)
    for fr,v,ph in[(4150,2.9,0),(4480,2.3,.4),(3900,3.3,.7)]:g=((t*v+ph)%1)<.42;o+=np.sin(2*np.pi*fr*t)*np.clip(np.sin(2*np.pi*31*t+ph),0,1)*np.convolve(g.astype(float),np.ones(600)/600,'same')
    return o/3
a=f('accroche.0');g=grillons(int(a*SR));g*=np.minimum(1,np.arange(len(g))[::-1]/SR/.5);pose(amb,g,0,.03)
battements(.3,a,1.1,.8,.3,.42);pose(fx,metal(),1.0,.30)
for t,n in[(d('accroche.1')-.1,40),(d('accroche.2')-.2,45),(mot('accroche.2','neuf')-.1,41),(mot('accroche.2','sena')-.2,40)]:note(t,n,.5)
t0=f('accroche.2')+.45
for i,n in enumerate([45,57,60,64,69]):note(t0+i*.18,n,.55)
pose(mus,tambour(54,1,.2),t0,.6);pose(fx,metal(),t0+.3,.25);arpege(t0+1.2,d('maison.0')-.5,P,A,.34,.5)
arpege(d('maison.0')-.4,mot('maison.0','belle-mère')-.2,P*.95,B,.32,.6);groove(d('maison.0')-.4,mot('maison.0','belle-mère')-.2,P*.95,.9);note(mot('maison.0','belle-mère'),40,.5)
m=mot('maison.1','mari');arpege(d('maison.1')-.1,m,P*1.4,LENT,.3,.3);arpege(m,mot('maison.1','fils')-.3,P*1.7,NUIT_,.3,.25);arpege(mot('maison.1','fils')-.3,f('maison.1')+1,P*1.3,LENT,.32,.4)
for w in('dieu','morts','marmite'):pose(mus,tambour(56,.9,.1),mot('maison.2',w),.4);note(mot('maison.2',w),45,.45)
pose(fx,metal(),mot('maison.2','marmite')+.1,.22);note(f('maison.2')+.3,45,.4);note(f('maison.2')+.8,52,.35)
V,_=sf.read('voix.wav');V=filt(V[:N],75);V=V+.16*filt(V,2300,6500)
T='/tmp/claude-0/s/316039155460/scratchpad/son05';os.makedirs(T,exist_ok=True)
np.savez(T+'/pistes.npz',V=V,mus=mus,amb=amb,fx=fx,sil=np.ones(N));json.dump([l for l in L.values() if l['fin']<45],open(T+'/lignes.json','w'))
subprocess.run(['python3','../04_bd/son_voix_devant.py',T,T+'/apercu.wav'],check=True)
