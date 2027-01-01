# Bande-son entièrement calculée ici (aucun fichier extérieur, aucun crédit) : musique, ambiances, bruitages, mixage. -> mix.wav
import numpy as np,soundfile as sf,json,subprocess,glob
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;rng=np.random.default_rng(7)
FIN=322.1;N=int(FIN*SR)
L={l['id']:l for l in json.load(open('lignes.json'))}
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

LENT=[45,None,57,60,64,60, 41,None,57,60,65,60, 48,None,55,60,64,None, 43,None,55,59,62,None]
NUIT_=[45,None,52,None,57,None, 41,None,53,None,57,None, 43,None,50,None,55,None, 40,None,52,None,55,None]
OMB=[45,None,52,None,53,None,45,None,52,None,50,None]
def battements(t0,t1,p0,p1,g0,g1):
    t=t0
    while t<t1:
        u=(t-t0)/(t1-t0);pose(mus,tambour(58+14*u,.7,.18),t,g0+(g1-g0)*u);pose(mus,tambour(58,.5,.1),t+.3,(g0+(g1-g0)*u)*.55);t+=p0+(p1-p0)*u
# accroche : tension, puis titre
battements(.4,f('accroche.1'),1.1,.8,.3,.42)
T=f('accroche.1')+.2
for t,n in[(T,45),(T+.2,57),(T+.4,60),(T+.6,64),(T+.9,69)]:note(t,n,.55)
pose(mus,tambour(54,1,.2),T,.6)
# deuil : guitare lente, notes isolées quand Ayoko annonce la dette
arpege(d('deuil.0')-.3,f('deuil.0')+.2,P*1.3,LENT,.32,.35)
for t,n in[(d('deuil.1'),45),(d('deuil.1')+2.4,40),(d('deuil.2')-.1,45),(f('deuil.2')+.1,41),(d('deuil.3'),40),(f('deuil.4')+.1,45)]:note(t,n,.48);pose(mus,tambour(56,.9,.08),t,.26)
arpege(d('deuil.5')+.1,f('deuil.5')+.6,P*1.45,LENT,.3,.3)
arpege(d('premier_soir.0')-.5,f('premier_soir.2')+.2,P*1.7,NUIT_,.27,.25)
for q,n in enumerate([60,64,67,72]):note(f('premier_soir.3')+.9+q*.22,n,.34)
# apprendre, cliente : la vie reprend
arpege(d('apprendre.0')-.3,f('apprendre.1')+.1,P*.95,B,.29,.6);groove(d('apprendre.0')-.3,f('apprendre.0'),P*.95,1)
for t,n in[(d('apprendre.2')-.1,57),(f('apprendre.3')+.15,45),(f('apprendre.3')+.4,52)]:note(t,n,.42)
arpege(d('cliente.0')-.3,f('cliente.0')+.1,P*.93,B,.34,.6);groove(d('cliente.0')-.3,f('cliente.0')-1.2,P*.93,1.05)
arpege(d('cliente.2')-.5,f('cliente.2')+1.1,P*1.5,LENT,.28,.3)
# visite de l'oncle : motif grave
arpege(d('visite.0')-.2,f('visite.4')+.2,P*1.7,OMB,.34,.3)
for k_ in('visite.1','visite.3'):pose(mus,tambour(50,1,.1),f(k_)+.05,.34)
note(f('visite.4')+.45,40,.6)
# tabouret : presque rien
for q,(t,n) in enumerate([(d('tabouret.0'),45),(d('tabouret.0')+2.2,52),(d('tabouret.0')+4.3,57),(d('tabouret.0')+6.5,53),(d('tabouret.0')+8.4,48),(d('tabouret.1')-.2,45),(f('tabouret.2')+.15,41),(f('tabouret.2')+.6,57),(f('tabouret.2')+1.0,60),(f('tabouret.2')+1.4,64)]):note(t,n,.42,br=.25)
# chiffre : le cœur monte
battements(d('chiffre.0'),f('chiffre.0')+.3,1.3,.8,.26,.42)
note(f('chiffre.1')+.1,40,.55);note(f('chiffre.2')+.1,41,.5)
# portail, la nuit
arpege(d('portail.0')-.3,f('portail.0')+.3,P*1.55,NUIT_,.3,.25)
for t,n in[(d('portail.2')-.2,45),(f('portail.2')+.15,40),(f('portail.3')+.15,45),(f('portail.3')+.6,52)]:note(t,n,.46)
# le feu : serre, puis plus de musique quand Ayoko crie
battements(d('feu.0')-.3,f('feu.3'),1.05,.7,.3,.44);battements(d('feu.4')-.2,f('feu.5'),.72,.44,.28,.42)
# après le silence : guitare seule
arpege(f('page.1')+1.0,f('page.2')+.4,P*1.4,LENT,.3,.28)
for t,n in[(d('aveu.0')-.3,45),(d('aveu.0')+3.1,52),(d('aveu.1')-.25,57),(f('aveu.1')+.2,53),(f('aveu.2')+.2,48),(d('aveu.3')-.1,45),(f('aveu.3')+.2,41),(d('aveu.4')+2.3,40),(f('aveu.4')+.2,45),(d('aveu.5')-.1,57)]:note(t,n,.42,br=.28)
arpege(d('aveu.6')-.1,f('aveu.6')+1.5,P*1.4,[48,None,60,64,67,64,45,None,60,64,69,64,41,None,57,60,65,60,43,None,59,62,67,62],.33,.35)
# matin : l'oncle, tension légère
arpege(d('matin.0')-.3,f('matin.2')+.1,P*1.5,OMB,.32,.35);pose(mus,tambour(50,1,.1),d('matin.1')-.15,.42)
for t,n in[(d('matin.3')-.1,45),(f('matin.3')+.1,40)]:note(t,n,.5)
for q,n in enumerate([57,60,64,69]):note(f('matin.3')+.25+q*.16,n,.38)
# fin
arpege(d('fin.0')-.5,f('fin.0')+.2,P*.93,B,.36,.65);groove(d('fin.0')-.5,f('fin.0'),P*.93,1)
e=f('fin.1');arpege(e+.2,FIN-1.3,P*1.0,[48,None,64,67,72,67,76,None,72,67,72,79],.38,.6);note(FIN-1.25,48,.5);note(FIN-1.25,72,.4)
# --- ambiances
def feu(n):
    b=filt(rng.normal(0,1,n),60,420)*.55+filt(rng.normal(0,1,n),900,5200)*.05;t=np.arange(n)/SR;b*=.75+.25*np.interp(t,np.arange(0,n/SR+1,.23),rng.uniform(0,1,len(np.arange(0,n/SR+1,.23))))
    for _ in range(int(n/SR*17)):
        i=rng.integers(0,n-3000);m=rng.integers(120,1500);b[i:i+m]+=filt(rng.normal(0,1,m),rng.uniform(700,2500),9000,1)*np.exp(-np.arange(m)/m*6)*rng.exponential(.5)
    return b
def zone(x,pts,pan=0,g=1):
    t0=pts[0][0];n=len(x);a=x*env(n,[(t-t0,v) for t,v in pts]);pose(amb,a,t0,g,pan)
F=lambda a,b:int((b-a)*SR)

MER=lambda n:filt(rng.normal(0,1,n),150,1500)*(.35+.65*np.sin(np.pi*np.arange(n)/SR/5.3)**2)
T=f('accroche.1');zone(feu(F(0,T+1.6)),[(0,.9),(T,.8),(T+1.6,0)],0,.17)
a,b=d('deuil.0')-.5,d('deuil.0')+7;zone(MER(F(a,b)),[(a,0),(a+.6,1),(b-3,.4),(b,0)],.2,.045)
voix=[]
for p in sorted(glob.glob('voix/*.mp3')):voix.append(np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-af','atempo=1.12','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float))
def foule(n):
    o=np.zeros(n)
    for k in range(26):
        v=voix[k%len(voix)];v=np.interp(np.arange(0,len(v),rng.uniform(.86,1.2)),np.arange(len(v)),v)[::-1 if k%2 else 1];o+=np.resize(np.roll(v,rng.integers(0,len(v))),n)*rng.uniform(.4,1)
    return filt(o,260,2100)/6
a,b=d('deuil.0')-.5,d('deuil.0')+3.4;zone(foule(F(a,b)),[(a,0),(a+.5,.6),(b-.6,.4),(b,0)],0,.13)
a,b=d('apprendre.0')-.3,f('apprendre.3');zone(foule(F(a,b)),[(a,0),(a+.6,1),(a+4,.5),(f('apprendre.0'),.3),(d('apprendre.1'),.9),(f('apprendre.1'),.7),(b,0)],0,.15)
a,b=d('cliente.0')-.3,d('cliente.2')-.5;zone(foule(F(a,b)),[(a,0),(a+.6,.7),(b-.8,.35),(b,0)],0,.13)
a,b=d('fin.0')-.5,d('fin.1');zone(foule(F(a,b)),[(a,0),(a+.6,.7),(a+6,.4),(b,0)],0,.13);zone(MER(F(a,FIN)),[(a,0),(a+1,1),(FIN-1,.8),(FIN,0)],.2,.04)
def grillons(n):
    t=np.arange(n)/SR;o=np.zeros(n)
    for fr,v,ph in[(4150,2.9,0),(4480,2.3,.4),(3900,3.3,.7)]:g=((t*v+ph)%1)<.42;o+=np.sin(2*np.pi*fr*t)*np.clip(np.sin(2*np.pi*31*t+ph),0,1)*np.convolve(g.astype(float),np.ones(600)/600,'same')
    return o/3
for a,b,g in[(d('premier_soir.0')-.8,d('premier_soir.3')-.4,.026),(d('cliente.2')-.4,d('visite.0')-.5,.020),(d('chiffre.0')-.4,f('chiffre.2')+.6,.018),(d('portail.0')-.5,d('feu.0')-.5,.030)]:zone(grillons(F(a,b)),[(a,0),(a+.6,1),(b-.5,.7),(b,0)],-.3,g)
# le feu, puis un vrai silence sur la première page
a,b=d('feu.0')-.5,d('page.0')-.2;zone(feu(F(a,b)),[(a,0),(a+.6,.7),(d('feu.2'),.8),(f('feu.3')+1,1.1),(d('feu.4'),1.25),(d('feu.4')+10,1.15),(f('feu.4'),.95),(d('feu.6'),1.0),(b-.9,.9),(b,0)],.1,.17)
def oiseaux(t0,t1,g=.014):
    while t0<t1:
        fr=rng.uniform(2500,3900);pa=rng.uniform(-.7,.7)
        for j in range(rng.integers(2,5)):q=int(.07*SR);t=np.arange(q)/SR;pose(amb,np.sin(2*np.pi*np.cumsum(fr*(1+.22*np.sin(np.pi*t/.07)))/SR)*np.sin(np.pi*t/.07)**2,t0+j*.105,g,pa)
        t0+=rng.uniform(.9,2.1)
oiseaux(d('visite.0')-.2,f('visite.4'));oiseaux(d('premier_soir.3'),f('premier_soir.3')+1.5);oiseaux(d('matin.0')-.3,f('matin.4'));oiseaux(f('aveu.6'),f('aveu.6')+2);oiseaux(d('page.0'),f('page.0'),.007)
# --- bruitages utiles (7)
def bruit(n,a,b,k):return filt(rng.normal(0,1,n),a,b)*np.exp(-np.arange(n)/SR*k)
def claque(g=1):   # cahier qu'on ferme
    x=np.zeros(int(.5*SR));y=bruit(len(x),90,1500,32)*1.1+np.sin(2*np.pi*95*np.arange(len(x))/SR)*np.exp(-np.arange(len(x))/SR*26)*.9;pa=bruit(int(.16*SR),1500,7000,16)*np.linspace(0,1,int(.16*SR))*.4;x[:len(pa)]+=pa;x[len(pa):]+=y[:len(x)-len(pa)];return x*g
def piece():t=np.arange(int(.45*SR))/SR;fr=rng.uniform(3300,4200);return sum(a*np.sin(2*np.pi*fr*r*t)*np.exp(-t*k) for r,a,k in[(1,.6,15),(1.47,.5,19),(2.09,.35,26)])*.5+bruit(len(t),400,2500,90)*.5
def page():n=int(.55*SR);t=np.arange(n)/SR;return filt(rng.normal(0,1,n),1300,7500)*(np.exp(-((t-.13)/.07)**2)+.7*np.exp(-((t-.34)/.08)**2))*.5
def pas(k=1):return bruit(int(.14*SR),90,700,42)*1.3*k+bruit(int(.14*SR),1400,4200,70)*.18*k

def coup(g=1):t=np.arange(int(.35*SR))/SR;return (np.sin(2*np.pi*82*t)*np.exp(-t*24)+bruit(len(t),200,1600,48)*.8)*g
def plume(dur):   # stylo sur le papier
    n=int(dur*SR);t=np.arange(n)/SR;return filt(rng.normal(0,1,n),2600,8500)*np.clip(np.sin(2*np.pi*4.3*t)+.5*np.sin(2*np.pi*7.1*t),0,1)*.28
U=d('apprendre.0');V_=lambda k,u:d(k)+u*(f(k)-d(k))
for i in range(6):pose(fx,piece(),V_('apprendre.0',.60)+.25+i*.23,.11,-.25)
pose(fx,plume(1.1),V_('apprendre.0',.80)+.05,.24);pose(fx,claque(),V_('apprendre.0',.80)+1.35,.45)
for i in range(3):pose(fx,pas(1),d('deuil.3')+.05+i*.5,.42,-.5+i*.5)
pose(fx,coup(.6),V_('deuil.2',.40),.3)
for i in range(3):pose(fx,piece(),V_('cliente.0',.86)+.4+i*.14,.12,.3)
pose(fx,plume(2.4),d('cliente.2')-.2,.16);pose(fx,plume(.9),f('cliente.2')+.15,.24)
for i in range(6):pose(fx,pas(.8),d('visite.0')-.3+i*.48,.3,-.4+i*.1)
pose(fx,claque(1.1),119.74,.62)
n=int(1.6*SR);tt=np.arange(n)/SR;pose(fx,np.sin(2*np.pi*np.cumsum(310+90*np.sin(2*np.pi*1.1*tt)+rng.normal(0,12,n))/SR)*np.exp(-((tt-.8)/.45)**2)*.3+bruit(n,300,1500,2)*.1,V_('portail.0',.13)+.5,.12,-.2)   # portail qui grince
for i in range(5):pose(fx,pas(.7),V_('portail.0',.42)+.3+i*.62,.2,0)
for i in range(7):pose(fx,pas(1),V_('feu.4',.58)+.12+i*.40,.34,(-1)**i*.15)
pose(fx,coup(1),V_('feu.4',.74)+1.3,.35)
n=int(.9*SR);S0=f('feu.3')+.5;pose(fx,bruit(n,300,2600,3.5)*np.linspace(0,1,n)**.3*.5,S0,.35)
t=np.arange(int(1.1*SR))/SR;pose(fx,np.sin(2*np.pi*np.cumsum(48+30*np.exp(-t*20))/SR)*np.exp(-t*4)+bruit(len(t),80,1200,9)*.8,f('feu.6')+.1,.45,.2)   # poutre
pose(fx,page(),V_('page.0',.62)+.9,.34)
for i in range(4):pose(fx,page(),d('page.2')+.1+i*.9,.2)
for i in range(7):pose(fx,pas(.9),d('matin.0')-.4+i*.24,.06+.05*i,-.7+i*.07)
pose(fx,plume(2.2),V_('fin.0',.72),.15)
for i in range(6):pose(fx,pas(1),195.0+i*.24,.42,-.3+i*.08)
pose(fx,coup(.5),114.95,.25)
# --- mixage
V,_=sf.read('voix.wav');V=V[:N];V=np.pad(V,(0,N-len(V)));V=filt(V,75);V=V+.16*filt(V,2300,6500)   # un peu de clarté pour petit haut-parleur
ir=rng.normal(0,1,(int(1.3*SR),2))*np.exp(-np.arange(int(1.3*SR))/SR*5.5)[:,None];ir/=np.sqrt((ir**2).sum(0))
def rev(x,g):return x+g*np.stack([filt(fftconvolve(x[:,c],ir[:,c])[:N],200,4500) for c in(0,1)],1)
ev=np.sqrt(filt(V**2,None,4,1).clip(0));duck=1-.74*np.clip(ev/.05,0,1);duck=np.minimum(duck,np.roll(duck,-int(.06*SR)))
mus=rev(mus,.30);fx=rev(fx,.14);sil=np.ones(N);a,b=f('page.1')+.10,f('page.1')+.95;i,j=int(a*SR),int(b*SR);sil[i:j]=0;sil[i-4800:i]=np.linspace(1,0,4800)   # silence vrai
out=V[:,None]*1.0+(mus*.47*duck[:,None]+amb*.74*(1-.80*(1-duck[:,None]))+fx*.8)*sil[:,None]
out[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]
sf.write('pre.wav',out/np.abs(out).max()*.9,SR)
subprocess.run('ffmpeg -y -loglevel error -i pre.wav -af acompressor=threshold=-20dB:ratio=2:attack=12:release=180,alimiter=limit=0.9 -ar 48000 pre2.wav',shell=True,check=True)
r=subprocess.run('ffmpeg -hide_banner -i pre2.wav -af loudnorm=I=-15:TP=-1.5:LRA=14:print_format=json -f null -',shell=True,capture_output=True,text=True).stderr;m=json.loads(r[r.rindex('{'):])
g=-15-float(m['input_i']);subprocess.run(f'ffmpeg -y -loglevel error -i pre2.wav -af volume={g}dB,alimiter=limit=0.84:level=0 -ar 48000 mix.wav',shell=True,check=True);print(m['input_i'],'gain',round(g,1))
# contrôle : voix contre fond, réplique par réplique
bed=(mus*.47*duck[:,None]+amb*.74*(1-.80*(1-duck[:,None]))+fx*.8)*sil[:,None]
for k,l in L.items():
    i,j=int(l['debut']*SR),int(l['fin']*SR);rv=20*np.log10(np.sqrt((V[i:j]**2).mean()));rb=20*np.log10(np.sqrt((bed[i:j]**2).mean())+1e-9);print(k,l['qui'][:4],f'voix {rv:.1f} fond {rb:.1f} écart {rv-rb:.0f} dB')
