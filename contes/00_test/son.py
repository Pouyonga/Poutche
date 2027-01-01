# Bande-son entièrement calculée ici (aucun fichier extérieur, aucun crédit) : musique, ambiances, bruitages, mixage. -> mix.wav
import numpy as np,soundfile as sf,json,subprocess,glob
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;rng=np.random.default_rng(7)
D=dict(json.load(open('debuts.json'))['d']);FIN=json.load(open('debuts.json'))['fin'];N=int(FIN*SR)
L={f"{l['sc']}.{l['i']}":l for l in json.load(open('lignes.json'))}
d=lambda k:L[k]['debut'];f=lambda k:L[k]['fin'];mot=lambda k,w:next(m[0] for m in L[k]['mots'] if w in m[2].lower())
def filt(x,a=None,b=None,o=2):
    if a:x=sosfilt(butter(o,a,'hp',fs=SR,output='sos'),x)
    if b:x=sosfilt(butter(o,b,'lp',fs=SR,output='sos'),x)
    return x
mus=np.zeros((N,2));amb=np.zeros((N,2));fx=np.zeros((N,2))
def pose(bus,x,t,g=1.,pan=0.):
    i=int(t*SR);x=x[:max(0,N-i)]
    if i<0 or len(x)==0:return
    a=(pan+1)*np.pi/4;bus[i:i+len(x)]+=np.outer(x*g,[np.cos(a)*1.414,np.sin(a)*1.414])
def env(n,pts):  # pts (t s, gain) -> courbe
    t=np.arange(n)/SR;return np.interp(t,*zip(*pts))
# --- instruments
def corde(fr,dur=2.6,br=.5):   # guitare claire : corde pincée (Karplus-Strong accordée)
    n=int(dur*SR);P=SR/fr-.5;p=int(P);e=filt(rng.uniform(-1,1,p),None,1800+3800*br);e-=e.mean();pk=max(1,int(p*.18));e=e-np.roll(e,pk)*.8
    y=np.zeros(n+p+1);y[:p]=e;fra=P-p;dec=.9975 if fr<300 else .9962
    k=p+1
    # bouclage par blocs d'une période : y[i]=dec*(moyenne filtrée de y[i-P])
    buf=y.copy();buf[:p]=e
    i=p
    while i<n:
        m=min(p-1,n-i);a=buf[i-p:i-p+m];b=buf[np.maximum(0,np.arange(i-p-1,i-p-1+m))];c=(a*(1-fra)+b*fra)
        buf[i:i+m]=dec*(.72*c+.28*b);i+=m
    x=buf[:n]*np.exp(-np.arange(n)/SR*.9);x=filt(x,80,5200);x[-2000:]*=np.linspace(1,0,2000);return x/np.abs(x).max()
def cloche(fr,dur=.9):t=np.arange(int(dur*SR))/SR;x=sum(a*np.sin(2*np.pi*fr*r*t)*np.exp(-t*k) for r,a,k in[(1,1,5),(1.51,.5,8),(2.74,.45,12),(4.1,.2,20),(5.43,.12,28)]);return x*np.minimum(1,t/.001)/1.9
def hochet(v=1):n=int(.09*SR);t=np.arange(n)/SR;return filt(rng.normal(0,1,n),4200,11000)*np.exp(-t*42)*np.minimum(1,t/.006)*.5*v
def tambour(fr=72,dur=.55,cl=.3):t=np.arange(int(dur*SR))/SR;ph=2*np.pi*np.cumsum(fr*(1+.9*np.exp(-t*38)))/SR;return (np.sin(ph)*np.exp(-t*8)+cl*filt(rng.normal(0,1,len(t)),200,1800)*np.exp(-t*60))*np.minimum(1,t/.0015)
H=lambda m:440*2**((m-69)/12);CO={}
def note(t,m,g=.5,pan=-.12,br=.5):
    k=(m,round(br,1))
    if k not in CO:CO[k]=corde(H(m),2.6,br)
    pose(mus,CO[k],t,g,pan)
def arpege(t0,t1,pas,motif,g=.34,br=.45):  # motif : notes MIDI ou None
    t=t0;i=0
    while t<t1-.1:
        m=motif[i%len(motif)]
        if m is not None:
            h=rng.normal(0,.007);note(t+h,m,g*(1 if i%6==0 else .72)*rng.uniform(.85,1.05),br=br)
        t+=pas;i+=1
# la mineur -> do majeur, 12/8
A=[45,None,57,60,64,60, 52,None,57,60,64,None, 41,None,57,60,65,60, 43,None,55,59,62,None]
B=[48,None,64,67,72,67, 43,None,62,67,71,None, 45,None,64,69,72,69, 41,None,60,65,69,65]
BELL=[1,0,1,0,1,1,0,1,0,1,0,1]
def groove(t0,t1,pas,g=1,bell=1,tam=1):
    t=t0;i=0
    while t<t1-.05:
        if bell and BELL[i%12]:pose(mus,cloche(905 if i%12 else 610),t+rng.normal(0,.004),.085*g*bell,.35)
        pose(mus,hochet(1 if i%3==0 else .5),t+rng.normal(0,.005),.16*g,-.4)
        if tam and i%12 in(0,5,8):pose(mus,tambour(78 if i%12==0 else 104,.5),t,.24*g*tam,.05)
        t+=pas;i+=1
P=.205
arpege(D['lome']+.1,d('02.1')-.2,P,A,.36);arpege(d('02.1')-.1,f('02.1')+.3,P*1.25,A,.24)
for t,m in[(d('02.2')-.1,45),(f('02.2')+.1,40),(d('02.4')-.2,45),(f('02.4')+.1,41)]:note(t,m,.5);pose(mus,tambour(58,.9,.1),t,.34)
arpege(D['ballots']+.1,f('03.1')-.1,P*.93,B,.33,.6);groove(D['ballots']+.1,d('03.1')-.3,P*.93,1)
for t,m in[(d('03.2')-.1,57),(f('03.3')+.15,45)]:note(t,m,.42)
arpege(d('04.0')-.2,f('04.1'),P*1.7,[45,None,52,None,53,None,45,None,52,None,50,None],.34,.3)
for t in np.arange(d('05.0'),f('05.2'),1.35):pose(mus,tambour(56,.9,.06),t,.34);pose(mus,tambour(56,.7,.06),t+.3,.2)
note(mot('05.0','monté')-.1,40,.55);note(f('05.2')+.12,45,.5)
# nuit du feu : le tambour serre, puis plus rien quand elle entre
t=D['choix']+.1;stop=f('06.3')+.1
while t<stop:
    u=(t-D['choix'])/(stop-D['choix']);pose(mus,tambour(60+18*u,.6,.25),t,.3+.16*u);pose(mus,tambour(92,.35,.3),t+.5*(.9-.5*u),.16+.1*u,.2);t+=.92-.5*u
# après le silence : guitare seule
arpege(mot('08.0','afi')+.75,d('08.2')-.15,P*1.25,B,.34,.35)
for t,m in[(d('08.2')+.05,45),(d('08.3')-.3,57),(mot('08.3','héritage'),52),(mot('08.3','dette')-.1,53),(f('08.3')+.1,45),(f('08.3')+.3,57),(f('08.3')+.5,60)]:note(t,m,.42,br=.3)
q=mot('09.2','une');arpege(D['final']+.3,f('09.1')+.1,P*.93,B,.34,.6);groove(D['final']+.3,f('09.1')+.1,P*.93,.8)
e=f('09.2');arpege(e+.18,FIN-1.3,P*.93,[48,None,64,67,72,67,76,None,72,67,72,79],.4,.65);groove(e+.18,FIN-1.0,P*.93,1);note(FIN-1.25,48,.5);note(FIN-1.25,72,.4)
# --- ambiances
def feu(n):
    b=filt(rng.normal(0,1,n),60,420)*.55+filt(rng.normal(0,1,n),900,5200)*.05;t=np.arange(n)/SR;b*=.75+.25*np.interp(t,np.arange(0,n/SR+1,.23),rng.uniform(0,1,len(np.arange(0,n/SR+1,.23))))
    for _ in range(int(n/SR*17)):
        i=rng.integers(0,n-3000);m=rng.integers(120,1500);b[i:i+m]+=filt(rng.normal(0,1,m),rng.uniform(700,2500),9000,1)*np.exp(-np.arange(m)/m*6)*rng.exponential(.5)
    return b
def zone(x,pts,pan=0,g=1):
    t0=pts[0][0];n=len(x);a=x*env(n,[(t-t0,v) for t,v in pts]);pose(amb,a,t0,g,pan)
F=lambda a,b:int((b-a)*SR)
zone(feu(F(0,6.4)),[(0,.9),(5.1,.8),(6.3,0)],0,.17)
a,b=D['lome'],D['morte']+1;n=F(a,b);tt=np.arange(n)/SR;mer=filt(rng.normal(0,1,n),150,1500)*(.35+.65*np.sin(np.pi*tt/5.3)**2);zone(mer,[(a,0),(a+.6,1),(D['freres']+1,.45),(b,0)],.2,.045)
# marché : rumeur faite avec nos propres prises de voix, superposées, décalées, filtrées
voix=[]
for p in sorted(glob.glob('voix/0[2-9]_[ab].mp3')):voix.append(np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-af',f'atempo=1.12','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float))
def foule(n):
    o=np.zeros(n)
    for k in range(26):
        v=voix[k%len(voix)];v=np.interp(np.arange(0,len(v),rng.uniform(.86,1.2)),np.arange(len(v)),v)[::-1 if k%2 else 1];o+=np.resize(np.roll(v,rng.integers(0,len(v))),n)*rng.uniform(.4,1)
    return filt(o,260,2100)/6
a,b=D['ballots']-.3,D['comptoir']+.3;zone(foule(F(a,b)),[(a,0),(a+.7,1),(D['etoffe'],.5),(D['pieces'],.22),(D['rumeur']-.2,.25),(D['rumeur']+.2,.9),(b,0)],0,.16)
zone(foule(F(D['lome'],D['freres']+.5)),[(D['lome'],0),(D['lome']+.5,.5),(D['freres']+.5,0)],0,.13)
a,b=D['kossi']-.2,D['epaule']+.4;n=F(a,b);pl=filt(rng.normal(0,1,n),1100,8500)*.5+filt(rng.normal(0,1,n),200,900)*.25
for _ in range(int(n/SR*40)):i=rng.integers(0,n-900);pl[i:i+800]+=filt(rng.normal(0,1,800),1800,6000)*np.exp(-np.arange(800)/110)*rng.uniform(.3,1.5)
zone(pl,[(a,0),(a+.4,1),(d('04.2')-.1,.7),(b,0)],.15,.07)
def grillons(n):
    t=np.arange(n)/SR;o=np.zeros(n)
    for fr,v,ph in[(4150,2.9,0),(4480,2.3,.4),(3900,3.3,.7)]:g=((t*v+ph)%1)<.42;o+=np.sin(2*np.pi*fr*t)*np.clip(np.sin(2*np.pi*31*t+ph),0,1)*np.convolve(g.astype(float),np.ones(600)/600,'same')
    return o/3
a,b=D['epaule']-.3,D['choix']+.8;zone(grillons(F(a,b)),[(a,0),(a+.5,1),(d('05.1'),.7),(d('05.1')+.3,.25),(b,0)],-.3,.03)
a,b=D['choix'],mot('07.0','ouvre')+.9;S0=f('06.3');zone(feu(F(a,b)),[(a,0),(a+.5,.6),(d('06.1'),.8),(S0,1),(S0+.6,1.9),(D['attente'],1.8),(D['attente']+.5,.9),(d('07.0'),.55),(b,0)],.1,.17)   # puis vrai silence
a,b=D['mains'],D['final']+.3;zone(feu(F(a,b)),[(a,0),(a+1,.35),(b-.8,.3),(b,0)],.2,.1)
a,b=D['final']-.4,FIN;n=F(a,b);tt=np.arange(n)/SR;zone(filt(rng.normal(0,1,n),150,1500)*(.35+.65*np.sin(np.pi*tt/5.3)**2),[(a,0),(a+1,1),(FIN-1,1),(FIN,0)],.2,.045)
for k in range(13):   # oiseaux du matin
    t0=D['final']+.4+k*.83+rng.uniform(0,.4);fr=rng.uniform(2500,3900)
    for j in range(rng.integers(2,5)):m=int(.07*SR);t=np.arange(m)/SR;pose(amb,np.sin(2*np.pi*np.cumsum(fr*(1+.22*np.sin(np.pi*t/.07)))/SR)*np.sin(np.pi*t/.07)**2,t0+j*.105,.016,rng.uniform(-.7,.7))
# --- bruitages utiles (7)
def bruit(n,a,b,k):return filt(rng.normal(0,1,n),a,b)*np.exp(-np.arange(n)/SR*k)
def claque(g=1):   # cahier qu'on ferme
    x=np.zeros(int(.5*SR));y=bruit(len(x),90,1500,32)*1.1+np.sin(2*np.pi*95*np.arange(len(x))/SR)*np.exp(-np.arange(len(x))/SR*26)*.9;pa=bruit(int(.16*SR),1500,7000,16)*np.linspace(0,1,int(.16*SR))*.4;x[:len(pa)]+=pa;x[len(pa):]+=y[:len(x)-len(pa)];return x*g
def piece():t=np.arange(int(.45*SR))/SR;fr=rng.uniform(3300,4200);return sum(a*np.sin(2*np.pi*fr*r*t)*np.exp(-t*k) for r,a,k in[(1,.6,15),(1.47,.5,19),(2.09,.35,26)])*.5+bruit(len(t),400,2500,90)*.5
def page():n=int(.55*SR);t=np.arange(n)/SR;return filt(rng.normal(0,1,n),1300,7500)*(np.exp(-((t-.13)/.07)**2)+.7*np.exp(-((t-.34)/.08)**2))*.5
def pas(k=1):return bruit(int(.14*SR),90,700,42)*1.3*k+bruit(int(.14*SR),1400,4200,70)*.18*k
for i in range(5):pose(fx,piece(),D['pieces']+.35+i*.38,.12,-.25)
pose(fx,claque(),mot('03.0','referme')+.17,.5)
pose(fx,page(),D['morte']+1.1,.3)
for i,x in enumerate([.5,.78,1.06]):pose(fx,pas(1.1),D['chaussures']+x+.32,.5,-.5+i*.5)
n=int(.9*SR);pose(fx,bruit(n,300,2600,3.5)*np.linspace(0,1,n)**.3*.5,S0+.0,.35)   # souffle du feu quand elle part
t=np.arange(int(1.1*SR))/SR;pose(fx,np.sin(2*np.pi*np.cumsum(48+30*np.exp(-t*20))/SR)*np.exp(-t*4)+bruit(len(t),80,1200,9)*.8,S0+1.25,.42,.3)   # la poutre
pose(fx,page(),mot('07.0','ouvre')+.25,.34)
for i in range(9):pose(fx,pas(.8),D['final']+.15+i*.235,.05+.045*i,-.8+i*.07)
pose(fx,claque(),d('09.2')+.3-.1,.3)
# --- mixage
V,_=sf.read('voix.wav');V=V[:N];V=np.pad(V,(0,N-len(V)));V=filt(V,75);V=V+.16*filt(V,2300,6500)   # un peu de clarté pour petit haut-parleur
ir=rng.normal(0,1,(int(1.3*SR),2))*np.exp(-np.arange(int(1.3*SR))/SR*5.5)[:,None];ir/=np.sqrt((ir**2).sum(0))
def rev(x,g):return x+g*np.stack([filt(fftconvolve(x[:,c],ir[:,c])[:N],200,4500) for c in(0,1)],1)
ev=np.sqrt(filt(V**2,None,4,1).clip(0));duck=1-.62*np.clip(ev/.05,0,1);duck=np.minimum(duck,np.roll(duck,-int(.06*SR)))
mus=rev(mus,.30);fx=rev(fx,.14);sil=np.ones(N);a,b=f('07.0')+.25,d('08.0')-.05;i,j=int(a*SR),int(b*SR);sil[i:j]=0;sil[i-4800:i]=np.linspace(1,0,4800)   # silence vrai
out=V[:,None]*1.0+(mus*.47*duck[:,None]+amb*.74*(1-.35*(1-duck[:,None]))+fx*.8)*sil[:,None]
out[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]
sf.write('pre.wav',out/np.abs(out).max()*.9,SR)
subprocess.run('ffmpeg -y -loglevel error -i pre.wav -af acompressor=threshold=-20dB:ratio=2:attack=12:release=180,alimiter=limit=0.9 -ar 48000 pre2.wav',shell=True,check=True)
r=subprocess.run('ffmpeg -hide_banner -i pre2.wav -af loudnorm=I=-15:TP=-1.5:LRA=14:print_format=json -f null -',shell=True,capture_output=True,text=True).stderr;m=json.loads(r[r.rindex('{'):])
g=-15-float(m['input_i']);subprocess.run(f'ffmpeg -y -loglevel error -i pre2.wav -af volume={g}dB,alimiter=limit=0.84:level=0 -ar 48000 mix.wav',shell=True,check=True);print(m['input_i'],'gain',round(g,1))
# contrôle : voix contre fond, réplique par réplique
bed=(mus*.47*duck[:,None]+amb*.74*(1-.35*(1-duck[:,None]))+fx*.8)*sil[:,None]
for k,l in L.items():
    i,j=int(l['debut']*SR),int(l['fin']*SR);rv=20*np.log10(np.sqrt((V[i:j]**2).mean()));rb=20*np.log10(np.sqrt((bed[i:j]**2).mean())+1e-9);print(k,l['qui'][:4],f'voix {rv:.1f} fond {rb:.1f} écart {rv-rb:.0f} dB')
