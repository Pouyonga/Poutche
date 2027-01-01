# scènes : f(t, durée, instants) -> image BGR
SC={}
def S(f):SC[f.__name__]=f;return f
def av(n,t,d,z0=.56,z1=.66,c=None,k=None):   # zoom lent sur une vue (gm ou sm)
    X,Y=c or (GMv if n[:2]=='gm' else SMv);return vue(n,X,Y,L(z0,z1,pr(t,0,d)))[0]
@S
def ouvre(t,d,e):   # 56 habitants -> 8 440
    a=av('gm_v',t,d);F=rideau(a,av('gm_a',t,d),pr(t,e['r'],.9)) if t>=e['r'] else a
    E(F,t,.1,960,220,'56 HABITANTS',190,AMB,out=e['r']+.35);E(F,t,.1,960,400,'1968',110,out=e['r']+.35)
    E(F,t,e['n'],960,220,'PLUS DE 8 000',190,ROU,BLA);E(F,t,e['g'],960,400,'LA GRANDE-MOTTE',110);note(F,'Photos : IGN, 1950-1965'if t<e['r']+.45 else 'Photo : IGN, aujourd’hui');return F
@S
def vol(t,d,e):   # de La Grande-Motte aux Saintes-Maries
    p=io(pr(t,.1,2.2));z=L(1.3,.62,math.sin(math.pi*min(1,p))**1) if p<1 else 1.3
    x,y=L(GM[0]+250,SM[0],p),L(GM[1],SM[1]-120,p);z=L(.9,.36,eo(pr(t,0,1.1)))if t<1.6 else L(.36,.8,io(pr(t,1.6,2.4)));F,f=vue('cote',x,y,z)
    F=F.copy();A,B=f(*GM),f(*SM);M=[(L(A[0],B[0],u),L(A[1],B[1],u)+150*math.sin(math.pi*u)*(z/.36)) for u in np.linspace(0,1,40)];trait(F,M,AMB,12,pr(t,.3,1.6),46)
    for q,a in((A,0),(B,1.7)):
        if t>=a:rond(F,*q,26,BLA);rond(F,*q,18,ROU)
    if t<2.5:E(F,t,.35,A[0]+30,A[1]-90,'La Grande-Motte',70);E(F,t,.9,(A[0]+B[0])/2-60,(A[1]+B[1])/2+250,'30 km',130,AMB)
    E(F,t,e['s'],B[0],B[1]-150,'Les Saintes-Maries',96);note(F,'Photos : IGN, aujourd’hui');return F
@S
def saintes(t,d,e):
    a=av('sm_v',t,d);F=rideau(a,av('sm_a',t,d),pr(t,e['r'],.9)) if t>=e['r'] else a
    o=e['r']+.35;E(F,t,.1,960,190,'2 244 HABITANTS',180,AMB,out=o);E(F,t,.1,960,360,'1968',110,out=o);E(F,t,e['q'],960,820,'40 FOIS PLUS QU’EN FACE',120,ROU,BLA,out=o)
    E(F,t,e['n'],960,190,'2 433',200,ROU,BLA);E(F,t,e['n'],960,370,'aujourd’hui',100);note(F,'Photos : IGN, 1950-1965'if t<e['r']+.45 else 'Photo : IGN, aujourd’hui');return F
def deux(t,d,a='gm_a',b='sm_a',z=.5,zz=.56):
    F=np.zeros((H,W,3),np.uint8)
    for n,x0,cx,cy in((a,0,GMv[0]+40,1120),(b,1,SMv[0]+20,1230)):
        k=vue(n,cx,cy,L(z,zz,pr(t,0,d)))[0];F[:,x0*960:(x0+1)*960]=k[:,480:1440]
    cv2.rectangle(F,(953,0),(967,H),(255,255,255),-1);return F
@S
def question(t,d,e):
    F=deux(t,d);E(F,t,e['v'],1440,200,'PRESQUE VIDE',130,AMB);E(F,t,e['g'],480,200,'LA GRANDE-MOTTE',110);E(F,t,e['v']-.5 if 0 else .15,1440,900,'CAMARGUE',110);E(F,t,e['k'],960,545,'30 km',130,ROU,BLA);note(F,'Photos : IGN, aujourd’hui');return F
@S
def parc(t,d,e):   # le parc ? 1970 ; la photo d'avant
    F=vue('cote',VAC[0]-60,VAC[1]+60,L(.62,.7,pr(t,0,d)))[0].copy()if t<e['a'] else av('sm_v',t-e['a'],d-e['a'],.62,.74,(1750,1050))
    if t<e['a']:E(F,t,.1,960,300,'LE PARC NATUREL ?',150);E(F,t,e['d'],960,520,'créé en 1970',150,AMB);E(F,t,e['a']-.75,960,760,'TROP TARD',150,ROU,BLA,-5)
    else:E(F,t,e['a']+.1,960,190,'AVANT LE PARC',150);E(F,t,e['v'],960,880,'DÉJÀ VIDE',170,AMB)
    note(F,'Photo : IGN'+('' if t<e['a'] else ', 1950-1965'));return F
@S
def essais(t,d,e):   # vieille carte : ce qu'on a tenté
    F=vue('em',L(900,1010,pr(t,0,d)),L(560,500,pr(t,0,d)),L(1.15,1.45,io(pr(t,0,d))))[0].copy()
    E(F,t,e['v'],480,300,'Y VIVRE',130);E(F,t,e['c'],960,520,'Y CULTIVER',130,r=2);E(F,t,e['s'],1440,740,'Y VENDRE DU SEL',130);note(F,'Carte d’état-major, XIXe siècle : IGN');return F
Z=.66;CX,CY=(PA[0]+PC[0])/2+40,(PA[1]+PC[1])/2-60
def delta(z=Z,x=None,y=None):F,f=vue('cote',x or CX,y or CY,z);return F.copy(),f
def lettres(F,f,t,T,g=None):
    for k,(q,c,a) in {'A':(PA,AMB,T[0]),'B':(PB,AMB,T[1]),'C':(PC,AMB,T[2])}.items():
        if t>=a:
            x,y=f(*q);s=1+.35*(1-eo(pr(t,a,.3)));rond(F,x,y,74*s,(20,20,20));rond(F,x,y,68*s,BLA);rond(F,x,y,60*s,ROU if g==k else c);colle(F,lettre(k),x,y)
@functools.lru_cache(None)
def lettre(k):
    im=Image.new('RGBA',(140,140),(0,0,0,0));ImageDraw.Draw(im).text((70,70),k,font=ImageFont.truetype(POL,100),fill=(42,37,35,255),anchor='mm');return np.array(im)[...,[2,1,0,3]]
@S
def jeu(t,d,e):
    z=L(.36,Z,io(pr(t,0,1.9)));F,f=delta(z,L(3100,CX,io(pr(t,0,1.9))),L(1900,CY,io(pr(t,0,1.9))))
    lettres(F,f,t,(e['a'],e['b'],e['c']))
    for n,(la,lo) in {'Rhône':(43.475,4.735),'Étang de Vaccarès':(43.545,4.575)}.items():
        if t>2:E(F,t,2.,*f(*C(la,lo)),n,54,BLE,BLA,0)
    # la maison hésite entre les trois places
    if t>=e['m']:
        Q=[(330,260)]+[f(*q) for q in(PA,PB,PC)];h=[e['m'],e['a'],e['b'],e['c'],e['t']];i=max(j for j in range(5) if t>=h[j])
        if i<4:
            b=Q[i];a=Q[i-1] if i else (330,-200);u=io(pr(t,h[i],.55));x,y=L(a[0],b[0],u),L(a[1],b[1],u)-150*(i>0)-120*math.sin(math.pi*u)
            if i==3 and 0:pass
        else:u=io(pr(t,h[4],.5));x,y=L(Q[3][0],330,u),L(Q[3][1]-150,300,u)
        colle(F,maison(),x,y+(8*math.sin(t*9) if i==4 else 0),1,.85 if i<4 else 1.05)
    if t>=e['t']:
        r=t-e['x'];k=3-int(cl(r,0,2.999));
        if 0<=r<3.05:cv2.ellipse(F,(1000,880),(150,150),-90,0,360*(1-(r%1)),(255,255,255),26,cv2.LINE_AA);E(F,t,e['x']+3-k,1000,880,str(k),200,ROU,BLA,0)
    note(F);return F
@S
def rate(t,d,e):   # B : les pieds dans l'eau
    z=L(Z,1.5,io(pr(t,.2,2.0)));F,f=delta(z,L(CX,PB[0]-60,io(pr(t,.2,2))),L(CY,PB[1],io(pr(t,.2,2))))
    x,y=f(*PB);b=e['e'];u=pr(t,b,1.1)
    M=maison()
    if u>0:
        k=int(M.shape[0]*L(.9,.58,eo(u)));m=M[:k]
        for j,(rr,al) in enumerate(((1,.9),(1.45,.6),(1.9,.35))):
            q=(t*.7+j/3)%1;cv2.ellipse(F,(int(x),int(y+70)),(int(150+170*q),int(40+46*q)),0,0,360,(255,250,240),max(1,int(9*(1-q))),cv2.LINE_AA)
        o=F.copy();cv2.ellipse(o,(int(x),int(y+74)),(190,52),0,0,360,(150,110,60),-1,cv2.LINE_AA);F[:]=cv2.addWeighted(o,.75,F,.25,0);colle(F,m,x,y+74-m.shape[0]*.9/2-4+6*math.sin(t*5),1,.95)
    else:colle(F,M,x,y-20,1,.95)
    E(F,t,.15,960,150,'B : AU MILIEU',130,AMB);E(F,t,b,960,930,'LES PIEDS DANS L’EAU',150,BLE,BLA);note(F);return F
PR=[(q['lon'],q['lat'],q['z']) for q in json.load(open(ICI+'/sources/profil.json'))['elevations']]
@S
def profil(t,d,e):   # la ligne sur la photo, puis le relief mesuré
    p=io(pr(t,.9,1.0));F,f=delta(L(Z,.42,io(pr(t,0,1))),L(CX,C(43.55,4.59)[0],io(pr(t,0,1))),L(CY,C(43.485,4.59)[1],io(pr(t,0,1))))
    P=[f(*C(b,a)) for a,b,_ in PR];trait(F,P,ROU,12,pr(t,.3,1.5))
    y0=int(L(H,560,p));
    if p>0:
        F[y0:]=(F[y0:]*.12+np.array([35,26,20])*.88).astype(np.uint8);b,x0,x1=940,150,1770;K=105;n=len(PR);u=pr(t,e['g']-.3,1.6);N=max(2,int(n*u))
        if t>e['g']-.3:
            X=np.linspace(x0,x1,n)[:N];zz=np.convolve(np.pad([max(q[2],0) for q in PR],2,'edge'),np.ones(5)/5,'valid')[:N];Y=b-zz*K
            cv2.fillPoly(F,[np.int32(np.r_[np.c_[X,Y],[[X[-1],b+40],[X[0],b+40]]])],(96,150,190),cv2.LINE_AA);cv2.polylines(F,[np.int32(np.c_[X,Y])],False,(226,243,251),9,cv2.LINE_AA)
            i0=[i for i,q in enumerate(PR) if q[2]<-.05 and q[0]>4.54 and q[0]<4.637]
            if N>i0[-1]:a_,b_=np.linspace(x0,x1,n)[[i0[0],i0[-1]]];cv2.rectangle(F,(int(a_),b-7),(int(b_),b+40),(175,125,60),-1)
        cv2.line(F,(x0,b),(x1,b),(150,150,150),2,cv2.LINE_AA)
        xr=x0+(x1-x0)*(4.718-4.44)/.295;xm=x0+(x1-x0)*(4.68-4.44)/.295;xv=x0+(x1-x0)*(4.59-4.44)/.295
        if u>=1:E(F,t,e['r'],xr-10,b-340,'RHÔNE : 2 m',80,AMB,r=0);E(F,t,e['m'],xm-170,b-215,'moins d’1 m',80,r=0);E(F,t,e['v'],xv,b-130,'ÉTANG : 0',80,BLE,BLA,0)
    note(F,'Altitudes : IGN, RGE ALTI. Hauteur très exagérée');return F
def terre(F,Y,c=(96,150,190)):
    P=np.c_[np.arange(0,W+1,12),Y];cv2.fillPoly(F,[np.int32(np.r_[P,[[W,H],[0,H]]])],c,cv2.LINE_AA);cv2.polylines(F,[np.int32(P)],False,(226,243,251),10,cv2.LINE_AA)
@S
def assiette(t,d,e):   # coupe en papier : le fleuve coule plus haut que la plaine
    F=np.full((H,W,3),(222,205,170),np.uint8);F[:]=(np.linspace(1.04,.86,H)[:,None,None]*np.array([214,196,150])).clip(0,255).astype(np.uint8)
    x=np.arange(0,W+1,12);h=io(pr(t,e['b'],2.3))
    bos=lambda c,l:np.exp(-((x-c)/l)**2);Y=820-h*(230*bos(1130,95)+230*bos(1560,95)+150*np.exp(-((x-1345)/210)**4))+ (0)
    lit=(x>1165)&(x<1525);Y=np.where(lit,820-h*150+95*np.sin(np.pi*(x-1165)/360),Y)
    niv=820-h*190-12-46*io(pr(t,e['d'],.5))-6*math.sin(t*3);o=pr(t,e['d']+.3,2.6);yb=L(835,700,eo(o));EAU=(200,150,75)
    if o>0:
        g=x<1300;X=x[g];S=yb+5*np.sin(X/70+t*4);cv2.fillPoly(F,[np.int32(np.r_[np.c_[X,S],[[1300,H],[0,H]]])],EAU,cv2.LINE_AA);cv2.polylines(F,[np.int32(np.c_[X,S])],False,(245,230,200),7,cv2.LINE_AA)
    cv2.fillPoly(F,[np.int32([(1120,niv),(1572,niv),(1540,900),(1150,900)])],EAU,cv2.LINE_AA);terre(F,Y)
    if 0<o:   # l'eau passe par-dessus la berge et coule sur le talus
        g=(x>=900)&(x<=1180);X,S=x[g][::-1],np.minimum(Y[g][::-1]-14,10**6);S[X>1120]=np.minimum(S[X>1120],niv+4);n=max(2,int(len(X)*min(1,o*3)));q=S[:n]<yb+20
        cv2.polylines(F,[np.int32(np.c_[X[:n],S[:n]][q])],False,(245,230,200),40,cv2.LINE_AA);cv2.polylines(F,[np.int32(np.c_[X[:n],S[:n]][q])],False,EAU,28,cv2.LINE_AA)
    k=maison();colle(F,k,520,(L(735,650,eo(o))+5*math.sin(t*4)*(o>0)),1,.75)
    E(F,t,.3,1345,300,'LE RHÔNE',110,BLE,BLA);E(F,t,e['t'],1345,450,'sur un trottoir',90,AMB);E(F,t,.6,420,480,'LA PLAINE',100);E(F,t,e['a'],560,250,'UNE ASSIETTE CREUSE',120,ROU,BLA);note(F,'Schéma CurioScope, hauteurs exagérées');return F
@S
def plage(t,d,e):   # C puis A
    if t<e['w']:
        F=vue('sm_a',L(2060,2200,pr(t,0,e['w'])),L(1230,1180,pr(t,0,e['w'])),L(.8,1.0,pr(t,0,e['w'])))[0].copy();E(F,t,.1,960,190,'C : LA PLAGE',130,AMB);E(F,t,e['m'],960,360,'1 m au-dessus de la mer',100);E(F,t,e['g'],960,900,'LA MER GRIGNOTE',140,BLE,BLA)
    else:
        u=t-e['w'];F,f=delta(L(Z,1.1,io(pr(u,0,2.5))),L(CX,PA[0],io(pr(u,0,2.5))),L(CY,PA[1],io(pr(u,0,2.5))));x,y=f(*PA);colle(F,maison(),x-120,y-40,1,.9);E(F,t,e['a'],960,190,'LA MOINS MAUVAISE : A',130,AMB);E(F,t,e['p'],960,930,'AU BORD DU FLEUVE',130)
    note(F,'Photos : IGN, aujourd’hui');return F
