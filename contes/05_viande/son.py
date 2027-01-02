# Son du film entier : instruments de ../03_anime/son.py + bruitages propres à ce film, puis mixage « voix devant ».
# usage : python3 son.py <dossier de travail>  -> <dossier>/mix.wav
import os,subprocess,sys
s=open('../03_anime/son.py').read();s=s[:s.index('# accroche : tension')].replace('FIN=322.1','FIN=494.61')
a=open('son_apercu.py').read();c=a[a.index('def souffle'):a.index("V,_=sf.read('voix.wav')")]
b=open('../03_anime/son.py').read()
def bloc(x,y):i=b.index(x);return b[i:b.index(y,i)]
exec(s);exec(c);exec(bloc('def zone','F=lambda'));F=lambda a,b:int((b-a)*SR)
exec(bloc('MER=','T=f('));exec(bloc('voix=[]',"a,b=d('deuil.0')-.5,d('deuil.0')+3.4"));exec(bloc('def oiseaux',"oiseaux(d('visite.0')"));exec(bloc('def bruit','def claque'));exec(bloc('def pas','\n'));exec(bloc('def coup','def plume'))
def Z(x,a,b,g,pan=0):zone(x(F(a,b)),[(a,0),(a+.6,1),(b-.6,.9),(b,0)],pan,g)
def grince(dur=1.5,f0=310):n=int(dur*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*np.cumsum(f0+.3*f0*np.sin(2*np.pi*1.1*t)+rng.normal(0,12,n))/SR)*np.exp(-((t-dur/2)/(dur*.28))**2)*.35+bruit(n,300,1500,2)*.1
def miaou(dur=.8,f0=520):
    t=np.arange(int(dur*SR))/SR;u=t/dur;fr=f0*(1+.75*np.sin(np.pi*u)**1.3)*(1+.012*np.sin(2*np.pi*7*t));ph=2*np.pi*np.cumsum(fr)/SR
    return filt(sum(np.sin(k*ph)/k**1.1*(1 if k<4 else .5) for k in range(1,9)),350,3600)*np.sin(np.pi*u)**.7*.4
def clou(g=1):t=np.arange(int(.12*SR))/SR;return (np.sin(2*np.pi*2100*t)*np.exp(-t*70)+.7*np.sin(2*np.pi*3350*t)*np.exp(-t*95)+bruit(len(t),1500,6000,120)*.6)*g
def sable(dur):n=int(dur*SR);t=np.arange(n)/SR;return filt(rng.normal(0,1,n),1800,7000)*(.5+.5*np.sin(2*np.pi*1.9*t)**2)*np.minimum(1,t/.2)*np.minimum(1,(dur-t)/.3)*.35
def marche(t0,t1,p=.46,g=.24,pan=0):
    i=0
    while t0<t1:pose(fx,pas(.8),t0,g,pan+(-1)**i*.12);t0+=p;i+=1
def coeur(t0,t1,p=.95,g=.34):
    while t0<t1:pose(mus,tambour(52,.5,.05),t0,g);pose(mus,tambour(48,.5,.04),t0+.26,g*.6);t0+=p
def notes(l,g=.44,br=.3):
    for t,n in l:note(t,n,g,br=br)
def choc(t,n=40,g=.5):pose(mus,tambour(52,1,.15),t,g);note(t,n,g);note(t+.02,n+12,g*.5)
RIRE=[45,None,57,60,57,64, 52,None,57,60,64,62, 43,None,55,59,55,62, 45,None,57,60,64,69]
m=mot
# --- règle : légère, malicieuse
arpege(d('regle.0')-.2,f('regle.1')+.1,P*.98,RIRE,.32,.6);groove(d('regle.0')-.2,f('regle.1')+.1,P*.98,.9)
pose(fx,clou(),m('regle.0','cadenas'),.25)
for i in range(1,11):pose(fx,clou(.7),m('regle.0','chaque')-.15+.9+i*.42,.10,.2)
pose(fx,metal(),m('regle.1','petit')+.1,.16)
arpege(d('regle.2')-.2,m('regle.2','vendredi')-.3,P*1.2,A,.32,.45);choc(m('regle.2','manque')-.05,41)
notes([(d('regle.3')-.1,45),(m('regle.3','neuf'),44),(f('regle.3')+.05,40),(d('regle.4')-.1,45),(d('regle.5')-.1,41),(f('regle.5')+.15,45),(f('regle.5')+.6,52),(f('regle.5')+1.0,57)])
# --- honte
battements(d('honte.0')-.2,f('honte.0'),.9,.7,.24,.34);arpege(d('honte.0')-.2,f('honte.1'),P*1.15,A,.3,.45)
for w in('lendemain','jour','aussi','bout'):pose(fx,coup(.6),m('honte.0',w)-.1,.25)
for i,n in enumerate([72,72,76,72,79,76,72,67]):pose(mus,cloche(H(n),.6),m('honte.1','enfants')+i*.27,.13,.2)
arpege(d('honte.2')-.4,f('honte.4')+.3,P*1.6,NUIT_,.28,.25);choc(m('honte.4','retenez')-.1,40,.35)
# --- suspects : pizzicato d'enquête
arpege(d('suspects.0')-.8,f('suspects.1')+.4,P*.95,[45,None,None,57,None,56, 57,None,None,52,None,None, 45,None,None,60,None,59, 57,None,52,None,50,None],.34,.7)
groove(d('suspects.0')-.8,f('suspects.1'),P*.95,.7,1,0)
for t in(m('suspects.0','premier'),d('suspects.1')-.2,d('suspects.2')-.2):pose(mus,tambour(64,.8,.3),t,.5);note(t,45,.5)
k=m('suspects.0','crie')
for i in range(4):pose(fx,miaou(.8-.08*i,500+45*i),k+i*.62,.30,.3)
pose(fx,miaou(.55,560),m('suspects.0','premier')+.9,.16,.1)
pose(fx,souffle(.5),m('suspects.1','saute'),.35);pose(fx,pas(1.4),m('suspects.1','saute')+.65,.4)
for i in range(7):pose(fx,coup(.5),m('suspects.1','poches')+.45+i*.13,.16,(-1)**i*.4)
arpege(d('suspects.2')-.3,f('suspects.3')+.2,P*1.6,OMB,.32,.3);pose(fx,metal(),m('suspects.2','clé'),.16)
# --- assiette : presque rien
notes([(d('assiette.0')-.4,45),(d('assiette.0')+2.1,52),(d('assiette.0')+4.4,57),(d('assiette.0')+6.6,53),(d('assiette.0')+9,48),(d('assiette.0')+11.3,45),(f('assiette.0')+.2,41),(f('assiette.0')+.7,57),(f('assiette.0')+1.2,60),(f('assiette.1')+.3,45),(f('assiette.1')+.8,57),(f('assiette.1')+1.3,60),(f('assiette.1')+1.8,64),(f('assiette.1')+2.6,53)],.42,.25)
pose(fx,clou(.8),m('assiette.0','vide')+.02,.22)
# --- conseil
battements(d('conseil.0')-.3,f('conseil.0'),1.0,.75,.26,.4);arpege(d('conseil.0')-.3,f('conseil.0'),P*1.3,OMB,.32,.4);pose(fx,metal(),m('conseil.0','marmite')+.1,.34)
coeur(d('conseil.1'),f('conseil.1'),.9,.3);choc(f('conseil.1')+.1,40,.55)
arpege(d('conseil.2')-.1,d('conseil.3')-.5,P*1.7,LENT,.3,.28);notes([(d('conseil.3')-.1,45),(m('conseil.3','seule'),52)]);choc(f('conseil.3')+.1,45,.45)
# --- piège
arpege(d('piege.0')-.4,f('piege.0')+.3,P*1.05,[45,None,52,57,60,57, 44,None,52,56,59,56, 43,None,50,55,58,55, 42,None,50,54,57,54],.3,.5);groove(d('piege.0')-.4,f('piege.0'),P*1.05,.5,1,0)
pose(fx,bruit(int(.6*SR),300,2200,6)*.8,m('piege.0','indigo')+.35,.3)
choc(m('piege.0','doigts')-.1,45,.4);pose(fx,souffle(.45),m('piege.1','souffle')+.15,.8)
for i in range(9):pose(fx,clou(.6 if i%2 else .9),f('piege.1')+.35+i*.5,.10,.1)
for i in range(12):pose(mus,cloche(392,1.6),f('piege.1')+4.15+i*.001,.02) if i==0 else None
pose(mus,cloche(196,2.5),f('piege.1')+4.15,.5);pose(mus,cloche(196,2.5),f('piege.1')+4.75,.3)
pose(fx,grince(1.7,300),m('piege.2','grince')-.45,.34,-.2);coeur(d('piege.2')-.3,f('piege.2')+1.5,.92,.34)
marche(m('piege.2','ombre')-.2,m('piege.2','clé')-.3,.5,.16,.2)
pose(fx,clou(1.3),m('piege.2','tourne')+.1,.40);pose(fx,metal(),m('piege.2','tourne')+.45,.20)
pose(fx,bruit(int(.7*SR),1500,6000,5)*.5,m('piege.2','feuille')-.2,.30);pose(fx,grince(1.3,240),m('piege.2','sort'),.20,.2)
# --- poursuite
battements(f('piege.2')+1.5,f('poursuite.0')+.3,.8,.62,.26,.40);arpege(f('piege.2')+1.2,f('poursuite.0')-.5,P*.92,OMB,.30,.45);choc(m('poursuite.0','mari')-.05,40,.55)
marche(225.7,d('poursuite.0')+3,.44,.18,-.2);marche(235,237.2,.46,.2,-.2)
arpege(f('poursuite.0')+1.2,f('poursuite.1')+.5,P*1.55,NUIT_,.32,.28);pose(fx,bruit(int(.8*SR),1800,8000,4)*.8,m('poursuite.1','chaque')+.5,.42)
arpege(f('poursuite.1')+.5,d('poursuite.2')+2,P*1.5,LENT,.3,.3);coeur(d('poursuite.2')+1,f('poursuite.2')+.2,.8,.34)
pose(fx,grince(1.0,220),m('poursuite.2','pousse')+.05,.30);pose(fx,coup(1.1),m('poursuite.2','pousse')+.65,.4)
# --- cabane, puis silence vrai après « mon père »
notes([(d('cabane.0')-.2,45),(d('cabane.0')+2.2,53),(f('cabane.0')+.3,52),(f('cabane.0')+1.2,57)],.4,.25);choc(f('cabane.1')+.08,40,.6)
notes([(f('cabane.2')+.1,41),(m('cabane.3','plus')-.1,45),(f('cabane.3')+.4,48),(f('cabane.3')+.9,57),(f('cabane.3')+1.4,60),(f('cabane.3')+1.9,64)],.42,.28)
arpege(d('verite.0')-.2,f('verite.0')+.5,P*1.35,LENT,.33,.35);arpege(d('verite.1')-.6,m('verite.1','alors')-.2,P*1.5,OMB,.3,.3);arpege(m('verite.1','alors')-.1,f('verite.1')+1.2,P*1.35,[45,None,57,60,64,60, 41,None,57,60,65,60],.33,.35)
for w in('abandonnée','veuve'):pose(mus,tambour(54,.9,.2),m('verite.1',w)-.4,.4)
pose(fx,sable(2.0),m('verite.1','rempli')-.1,.5);arpege(d('verite.2')-.3,f('verite.2')+.3,P*1.5,NUIT_,.3,.28)
coeur(d('verite.3'),f('verite.3'),.85,.28);notes([(d('verite.4')-.1,45),(d('verite.5')-.1,41),(f('verite.5')+.3,40),(f('verite.5')+1.1,52),(f('verite.5')+1.7,57),(f('verite.5')+2.4,53)],.46,.25)
# --- complot : la malice revient
notes([(d('complot.0')-.1,45),(d('complot.1')-.1,52),(m('complot.1','demain'),57),(d('complot.2')-.1,44)],.44,.45)
e=f('complot.3')
for q,n in enumerate([45,57,60,64,69]):note(e+.15+q*.14,n,.5)
pose(mus,tambour(60,.9,.3),e+.9,.5)
# --- les mains
battements(d('mains.0')-.9,f('mains.0'),.95,.75,.3,.42);coeur(f('mains.2')+.2,m('mains.3','bleues')-1.2,.95,.34);arpege(f('mains.2')+.3,m('mains.3','firmin'),P*1.2,OMB,.28,.45)
T=m('mains.3','bleues')-.1;choc(T,40,.75);pose(fx,metal(),T,.24)
notes([(f('mains.3')+1.7,45),(f('mains.3')+2.3,53),(d('mains.4')-.1,57),(f('mains.4')+.15,41),(f('mains.5')+.15,45)],.42,.25)
battements(d('mains.6'),f('mains.6')+.2,.6,.42,.3,.5);pose(fx,grince(1.8,210),m('mains.6','portail')-.5,.36);choc(m('mains.6','mort')-.1,40,.8)
# --- le mort
notes([(d('mort.0')-.1,45)]);pose(fx,coup(1.2),m('mort.0',"s'évanouit")+.62,.5,-.4);[pose(mus,cloche(523,1.2),m('mort.0','trois')+i*.33,.14,.2) for i in range(3)]
notes([(f('mort.1')+.25,40)],.5);pose(fx,clou(1),m('mort.2','louche'),.3);battements(m('mort.2','marche')-.2,f('mort.2')+1.9,.95,.5,.32,.55);marche(m('mort.2','marche')-.1,f('mort.2')-.4,.62,.34)
notes([(m('mort.3','quatre')-.1,45),(f('mort.3')+.1,41),(f('mort.3')+.5,57),(f('mort.4')+.2,45),(f('mort.4')+.7,53),(f('mort.5')+.25,40)],.44,.25)
pose(fx,clou(1.2),m('mort.6','ouvre')-.2,.3);pose(fx,metal(),m('mort.6','ouvre')+.25,.24)
notes([(m('mort.7','un')+.3,57),(m('mort.7','deux')+.4,60),(m('mort.7','trois')+.4,64),(f('mort.7')+.9,53),(f('mort.7')+1.6,57)],.42,.25)
arpege(d('mort.8')-.3,d('cle.0')-.9,P*1.45,[41,None,57,60,65,60,48,None,60,64,67,64,45,None,57,60,64,60,43,None,55,59,62,59],.34,.35)
# --- la clé
arpege(d('cle.0')-.6,f('cle.0')+.1,P*1.15,A,.3,.45);pose(mus,tambour(60,.8,.2),m('cle.0','nourri'),.4);pose(mus,tambour(50,.9,.2),m('cle.0','pardonné'),.5);pose(fx,clou(.8),d('cle.0')+1.3,.2)
arpege(d('cle.1')-.3,f('cle.3')+.2,P*1.35,[48,None,60,64,67,64,45,None,60,64,69,64,41,None,57,60,65,60,43,None,59,62,67,62],.33,.38)
pose(fx,metal(),f('cle.1')+.6,.14);pose(fx,coup(1),m('cle.3','posée')+.1,.42);notes([(d('cle.4')-.1,45),(m('cle.4',"c'est"),52),(f('cle.4')+.1,57),(f('cle.4')+.3,60),(f('cle.4')+.5,64),(f('cle.4')+.8,69)],.46,.5)
arpege(d('cle.5')-.2,m('cle.5','plus')-.6,P*1.5,NUIT_,.3,.3);arpege(m('cle.5','plus')-.5,d('chat.0')-.6,P*.95,B,.36,.65);groove(m('cle.5','plus')-.5,d('chat.0')-.8,P*.95,1)
# --- le chat
arpege(d('chat.0')-.3,m('chat.0','manque')-.4,P*1.0,RIRE,.32,.6);pose(fx,metal(),m('chat.0','ouvre')+.2,.2);choc(m('chat.0','manque')-.05,41,.45)
pose(fx,miaou(.6,540),f('chat.1')+.25,.20,.3)
for q,n in enumerate([57,60,64,69]):note(m('chat.2','deux')+.1+q*.13,n,.48)
arpege(f('chat.2')+.5,d('fin.0')-.6,P*1.0,B,.34,.6)
# --- fin
for w in('père','mère','fils'):pose(mus,tambour(54,1,.2),m('fin.0',w)-.25,.42);note(m('fin.0',w)-.2,{'père':45,'mère':41,'fils':43}[w],.5)
e=f('fin.0');notes([(m('fin.0','et vous') if any('et vous' in x[2].lower() for x in L['fin.0']['mots']) else e-2.5,48)]);arpege(e+.3,FIN-1.4,P*1.05,[48,None,64,67,72,67,76,None,72,67,72,79],.38,.6);groove(e+.9,FIN-2.2,P*1.05,.8);note(FIN-1.35,48,.5);note(FIN-1.35,72,.4)
# --- ambiances
n1=.030
for a,b in[(d('honte.2')-.3,f('honte.4')+.5),(m('suspects.0','enferme')-.2,m('suspects.0','manque')-.3),(d('suspects.2')-.4,f('assiette.1')+3),(m('piege.0','nuit')-.2,m('piege.0','doigts')-.3),(d('piege.1')-.4,d('poursuite.2')),(d('cle.5')-.3,m('cle.5','plus')-.6)]:Z(grillons,a,b,n1,-.3)
Z(grillons,d('cabane.0')-.5,d('verite.0')-.4,.012,-.3);Z(grillons,d('verite.3')-.3,f('complot.3')+1.2,.012,-.3)
for a,b,g in[(f('poursuite.1')+.4,d('verite.0')-.4,.06),(m('verite.1','alors')-.2,f('verite.1')+1.5,.045),(d('verite.3')-.3,f('complot.3')+1,.03)]:Z(MER,a,b,g,.2)
Z(lambda n:filt(rng.normal(0,1,n),900,7000),d('verite.2')-.3,m('verite.2','firmin')-.3,.05)
for a,b,g in[(m('honte.0','tout')-.2,f('honte.1')+.2,.14),(d('conseil.0')-.2,f('conseil.0')+.4,.09),(d('mains.0')-.5,f('mains.0')+.3,.09),(f('mains.3')+.6,d('mains.4')-.4,.13),(d('mort.0')-.2,f('mort.0')+.3,.13),(m('verite.1','tout')-.2,f('verite.1')+1.2,.08),(d('cle.1')-.4,f('cle.1')+.5,.08),(m('cle.5','plus')-.5,f('cle.5')+2.2,.08)]:Z(foule,a,b,g)
for a,b in[(d('regle.0')-.3,f('regle.1')+3),(d('honte.1'),f('honte.1')),(d('suspects.1')-.3,f('suspects.1')),(d('conseil.0')-.3,f('conseil.3')+2),(d('mains.0')-.8,f('mains.2')),(d('mort.0'),d('mort.2')),(f('mort.5'),f('cle.4')),(d('fin.0'),FIN-1)]:oiseaux(a,b,.010)
# coq à l'aube du procès
t=np.arange(int(1.5*SR))/SR;fr=np.interp(t,[0,.18,.2,.38,.42,.62,.95,1.5],[620,760,700,900,820,1150,1080,640]);am=np.interp(t,[0,.03,.16,.2,.24,.37,.41,.46,1.1,1.5],[0,1,.8,0,1,.8,0,1,.8,0]);ph=2*np.pi*np.cumsum(fr*(1+.01*np.sin(2*np.pi*28*t)))/SR
pose(fx,filt(sum(np.sin(k*ph)/k for k in range(1,8)),500,5000)*am*.35,f('complot.3')+2.0,.26,.3)
# vrai silence après « je te présente mon père » et avant « Bonjour, Philo »
sil=np.ones(N)
for a,b in[(f('cabane.1')+.9,d('cabane.2')),(f('mort.0')+.05,d('mort.1')+.1)]:
    i,j=int(a*SR),int(b*SR);sil[i:j]=0;k=int(.1*SR);sil[i-k:i]=np.linspace(1,0,k);sil[j:j+k]=np.linspace(0,1,k)
V,_=sf.read('voix.wav');V=V if V.ndim==1 else V.mean(1);V=np.pad(V[:N],(0,max(0,N-len(V))));V=filt(V,75);V=V+.16*filt(V,2300,6500)
T=sys.argv[1];os.makedirs(T,exist_ok=True);np.savez(T+'/pistes.npz',V=V,mus=mus,amb=amb,fx=fx*.72,sil=sil);json.dump(list(L.values()),open(T+'/lignes.json','w'))
subprocess.run(['python3','../04_bd/son_voix_devant.py',T,T+'/mix.wav'],check=True)
