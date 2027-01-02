# suite des scènes (essais 2 à 4, jeu des deux photos, côte, moustique, fin)
R=lambda P:[(a/.3,b/.3) for a,b in P]
GR=R([(1150,120),(1155,170),(1110,220),(1115,265),(1150,300),(1195,335),(1210,390),(1260,450),(1310,505),(1345,570),(1360,650),(1360,715),(1340,780),(1385,840),(1450,880),(1500,930),(1525,1010)])
PR2=R([(1145,165),(1075,150),(1000,118),(900,140),(860,205),(815,280),(810,335),(870,345),(850,405),(775,460),(670,500),(665,560),(715,620),(740,680),(745,733)])
DM=R([(815,722),(850,708),(930,705),(1010,705),(1080,735),(1130,765),(1180,820)])
IG='Photos : IGN';IGT='Photo : IGN. Tracé simplifié'
def co(x,y,z):F,f=vue('cote',x,y,z);return F.copy(),f
def mo(f,P):return [f(*q) for q in P]
def fleche(F,a,b,c,w,p):
    if p<=0:return
    p=eo(p);q=(L(a[0],b[0],p),L(a[1],b[1],p))
    for col,ww in(((20,20,20),w+10),(c[::-1],w)):cv2.arrowedLine(F,(int(a[0]),int(a[1])),(int(q[0]),int(q[1])),col,ww,cv2.LINE_AA,tipLength=min(.45,w*3.2/max(40,math.hypot(q[0]-a[0],q[1]-a[1]))))
def voile(F,x0,x1,c,a):F[:,max(0,int(x0)):max(0,int(x1))]=(F[:,max(0,int(x0)):max(0,int(x1))]*(1-a)+np.array(c[::-1])*a).astype(np.uint8)
@S
def bilan(t,d,e):
    F=vue('em',L(960,1000,pr(t,0,d)),560,1.3)[0].copy();E(F,t,.1,960,330,'ESSAI 1 : Y VIVRE',150);E(F,t,e['x'],960,620,'DIFFICILE',190,ROU,BLA,-4);note(F,'Carte d’état-major, XIXe siècle : IGN');return F
@S
def digues(t,d,e):
    u=pr(t,0,d);F,f=co(L(3640,3700,u),L(1560,1600,u),L(.37,.42,u))
    trait(F,mo(f,DM),AMB,16,pr(t,e['m'],1.6));trait(F,mo(f,GR),ROU,14,pr(t,e['r'],1.9));trait(F,mo(f,PR2),ROU,14,pr(t,e['r'],1.9))
    x,y=f(*DM[3]);E(F,t,e['m']+.2,x+40,y+130,'1859 : LA MER',100,AMB);x,y=f(*GR[9]);E(F,t,e['r']+.2,x+330,y-90,'1869 : LE RHÔNE',100,ROU,BLA)
    x,y=f(*VAC);E(F,t,e['a'],x,y-70,'À L’ABRI ?',150);note(F,IGT);return F
@S
def sel(t,d,e):   # coupe en papier : la nappe salée, la crue qui rince, le soleil qui la fait remonter
    F=np.full((H,W,3),0,np.uint8);F[:]=(np.linspace(1.04,.9,H)[:,None,None]*np.array([214,196,150])).clip(0,255).astype(np.uint8)
    x=np.arange(0,W+1,12);Y=560+14*np.sin(x/170)+8*np.sin(x/61);terre(F,Y)
    c=pr(t,e['c'],.9)*(1-pr(t,e['p'],1.));h=io(pr(t,e['s'],3.2));s0=L(1200,830,eo(pr(t,.2,1.)));s1=L(s0+60*c,590,h);ys=s1+9*np.sin(x/90+t*1.6);ys=np.maximum(ys,Y+16)
    cv2.fillPoly(F,[np.int32(np.r_[np.c_[x,ys],[[W,H],[0,H]]])],(190,165,110),cv2.LINE_AA);g=random.Random(3)
    for i in range(150):
        X,V=g.uniform(0,W),g.uniform(0,1);yy=np.interp(X,x,ys)+20+V*(H-np.interp(X,x,ys));
        if yy<H:cv2.rectangle(F,(int(X),int(yy)),(int(X)+9,int(yy)+9),(255,255,255),-1)
    if c>0:   # crue : eau douce au-dessus, qui s'infiltre
        yw=Y.min()-10-70*io(c)+6*np.sin(x/80+t*4);o=F.copy();cv2.fillPoly(o,[np.int32(np.r_[np.c_[x,yw],np.c_[x,Y][::-1]])],(205,150,70),cv2.LINE_AA);F[:]=cv2.addWeighted(o,.85,F,.15,0)
        for i in range(9):
            X=120+i*210;q=(t*1.3+i*.37)%1;fleche(F,(X,600+60*q),(X,690+60*q),(70,150,205),14,c)
    if t>=e['o']:   # soleil
        k=eo(pr(t,e['o'],.5));cv2.circle(F,(1560,int(L(-150,190,k))),105,AMB[::-1],-1,cv2.LINE_AA)
        for j in range(12):
            a=j*math.pi/6+t*.3;y=L(-150,190,k);cv2.line(F,(int(1560+130*math.cos(a)),int(y+130*math.sin(a))),(int(1560+170*math.cos(a)),int(y+170*math.sin(a))),AMB[::-1],14,cv2.LINE_AA)
        for i in range(8):
            X=150+i*225;q=(t*.8+i*.29)%1;fleche(F,(X,880-120*q),(X,760-120*q),(255,255,255),12,pr(t,e['s'],.5)*(h<.99))
    if h>.6:   # croûte blanche
        a=pr(h,.6,.4);n=int(len(x)*a);
        if n>2:cv2.polylines(F,[np.int32(np.c_[x[:n],Y[:n]-5])],False,(255,255,255),30,cv2.LINE_AA)
    # pousses : vertes puis sèches
    for i in range(14):
        X=90+i*135;b=np.interp(X,x,Y);m=pr(h,.55+.02*i,.2);v=(int(L(70,90,m)),int(L(140,130,m)),int(L(60,150,m)));l=L(95,60,m);dx=L(0,40,m)
        for s in(-1,0,1):cv2.line(F,(int(X),int(b)),(int(X+s*26+dx),int(b-l+abs(s)*18)),v,9,cv2.LINE_AA)
    E(F,t,e['n'],960,930,'DE L’EAU SALÉE',130,BLE,BLA,out=e['c']);E(F,t,e['c'],760,200,'LA CRUE RINCE',130,BLE,BLA,out=e['p']);E(F,t,e['p'],760,200,'PLUS DE CRUES',130,out=e['s']);E(F,t,e['s'],700,200,'LE SEL REMONTE',150,ROU,BLA);E(F,t,e['r'],700,390,'PLUS RIEN NE POUSSE',100);note(F,'Schéma CurioScope');return F
@S
def vigne(t,d,e):   # on noie l'insecte
    F=np.full((H,W,3),0,np.uint8);F[:]=(np.linspace(1.04,.9,H)[:,None,None]*np.array([214,196,150])).clip(0,255).astype(np.uint8);x=np.arange(0,W+1,12);Y=620+10*np.sin(x/150);terre(F,Y);f=pr(t,e['i'],2.5);o=pr(t,e['w'],2.2)
    for i in range(4):
        X=270+i*460;m=f*(1-pr(t,e['w']+1.6,1.));R_=(45,70,105);cv2.line(F,(X,620),(X-10,470),R_,34,cv2.LINE_AA)
        for s in(-1,1):
            cv2.line(F,(X-10,480),(X+s*130,400),R_,16,cv2.LINE_AA)
            for k in range(3):cv2.line(F,(X,640),(X+s*(40+50*k),760+50*k*(k<2)+30),R_,10,cv2.LINE_AA)
            for k in range(4):
                v=tuple(int(L(a,b,m)) for a,b in zip((70,140,70),(80,150,190)));cv2.circle(F,(int(X+s*(40+32*k)),int(440-16*k-12*math.sin(k))),int(38-8*m),v,-1,cv2.LINE_AA)
    g=random.Random(5)
    for i in range(34):   # les insectes, aux racines
        if f*34<i:break
        X,V=g.uniform(150,1770),g.uniform(700,880);w=pr(t,e['w']+.9+g.uniform(0,.9),.9);y=V-260*w if w else V+4*math.sin(t*9+i);
        if w<1:
            p=(int(X+5*math.sin(t*11+i)),int(y));[cv2.line(F,(p[0]+j*9,p[1]),(p[0]+j*9+j*6,p[1]+17),(20,20,25),4,cv2.LINE_AA) for j in(-1,0,1)];cv2.ellipse(F,p,(18,12),0,0,360,(30,160,215),-1,cv2.LINE_AA);cv2.ellipse(F,p,(18,12),0,0,360,(20,20,25),3,cv2.LINE_AA)
    if o>0:
        yy=L(H,520,eo(o))+6*np.sin(x/80+t*4);q=F.copy();cv2.fillPoly(q,[np.int32(np.r_[np.c_[x,yy],[[W,H],[0,H]]])],(205,150,70),cv2.LINE_AA);F[:]=cv2.addWeighted(q,.6,F,.4,0);cv2.polylines(F,[np.int32(np.c_[x,yy])],False,(250,235,210),8,cv2.LINE_AA)
    E(F,t,e['i']-.6,960,180,'LE PHYLLOXÉRA',140,AMB,out=e['w']);E(F,t,e['w'],960,180,'L’HIVER, SOUS L’EAU',140,BLE,BLA);E(F,t,e['n'],960,930,'INSECTE NOYÉ',130,ROU,BLA);note(F,'Schéma CurioScope, insecte très agrandi');return F
@S
def domaines(t,d,e):
    u=pr(t,0,d);F=vue('rizieres',L(900,1250,u),L(620,780,u),L(1.35,.86,io(u)))[0].copy();E(F,t,e['c'],960,190,'ÇA COÛTE CHER',150);E(F,t,e['p'],960,540,'PETIT PAYSAN : NON',120,ROU,BLA);E(F,t,e['g'],960,890,'TRÈS GRANDS DOMAINES',130,AMB);note(F,'Photo : IGN, nord de la Camargue, aujourd’hui');return F
@S
def saline(t,d,e):
    u=pr(t,0,d);F=vue('salin2',L(1500,1380,u),L(760,800,u),L(1.5,.95,io(u)))[0].copy();E(F,t,e['v'],960,200,'UN MARAIS SALANT IMMENSE',120);E(F,t,e['h'],960,860,'30 000 HECTARES',170,AMB);note(F,'Photo : IGN, Salin-de-Giraud, aujourd’hui');return F
@S
def voisins(t,d,e):
    u=pr(t,0,d);F,f=co(L(3500,3560,u),L(2050,2030,u),L(.5,.56,u));v=f(*VAC);N=f(3500,1180);B=f(3960,2800)
    fleche(F,(N[0],N[1]+30),(v[0]-60,v[1]-60),(70,150,225),34,pr(t,e['v'],.9));fleche(F,(B[0]-20,B[1]-60),(v[0]+70,v[1]+110),(255,255,255),34,pr(t,e['s']+.3,.9))
    E(F,t,e['n'],N[0],max(95,N[1]-20),'AU NORD : EAU DOUCE',105,BLE,BLA);E(F,t,e['s'],B[0]-60,B[1]+10,'AU SUD : EAU SALÉE',105)
    r=1+.05*math.sin(t*5)
    if t>=e['e']:cv2.ellipse(F,(int(v[0]),int(v[1]+25)),(int(300*r),int(190*r)),0,0,360,ROU[::-1],14,cv2.LINE_AA)
    E(F,t,e['e'],v[0],v[1]+20,'UN SEUL ÉTANG',100,AMB);E(F,t,e['d'],v[0]+520,v[1]+20,'SEL DILUÉ',100,ROU,BLA);note(F,IG+', aujourd’hui');return F
_s=xy(43.10,3.95,10);Q=lambda lat,lon:(xy(lat,lon,10)[0]-_s[0]+1500,xy(lat,lon,10)[1]-_s[1]+950)
GM2,SM2,FO2,PO2=Q(43.5585,4.085),Q(43.4515,4.4285),Q(43.425,4.90),Q(43.515,4.13)
def su(x,y,z):F,f=vue('sud',x,y,z);return F.copy(),f
COT=[Q(a,b) for a,b in((42.45,3.15),(42.56,3.05),(42.70,3.04),(42.90,3.05),(43.05,3.08),(43.18,3.20),(43.27,3.42),(43.30,3.55),(43.41,3.72),(43.52,3.92),(43.555,4.04),(43.53,4.13))]
@S
def mission(t,d,e):   # 1963 : on retient les touristes ; puis la station pilote
    u=io(pr(t,0,d*.9));F,f=su(L(1180,1050,u),L(820,760,u),L(.75,1.05,u))
    a,b=f(*Q(43.45,3.9)),f(*Q(41.72,3.35));fleche(F,a,b,AMB,30,pr(t,e['e'],1.4)*(t<e['m']));E(F,t,.05,f(*Q(43.72,3.0))[0],190,'1963',190,ROU,BLA,out=e['m']);x,y=b;E(F,t,e['e']+.5,min(1500,x+380),min(880,y-60),'VERS L’ESPAGNE',105,AMB,out=e['m'])
    if t>=e['m']:
        trait(F,mo(f,COT),AMB,16,pr(t,e['m']+.2,2.2))
        for i,q in enumerate((1,3,5,7,9,10)):
            if t>e['m']+.5+i*.28:rond(F,*f(*COT[q]),20,BLA);rond(F,*f(*COT[q]),13,ROU)
    E(F,t,e['m'],1180,760,'DES STATIONS SUR LA CÔTE',105);note(F,IG+'. Points : illustration');return F
@S
def pilote(t,d,e):
    F=av('gm_v',t,d,.5,.7);E(F,t,e['s'],500,250,'DU SABLE QUI BOUGE',95);E(F,t,e['m'],1350,430,'DES MARAIS',110);E(F,t,e['e'],720,640,'DE L’EAU SALÉE',105,BLE,BLA);note(F,'Photo : IGN, 1950-1965');return F
def etiq2(F,t,g,dr,at):E(F,t,at,480,190,g,105,AMB);E(F,t,at,1440,190,dr,105,AMB)
@S
def quiz(t,d,e):
    F=deux(t,d,'gm_v','sm_v',.5,.58)
    if t<e['r']:E(F,t,e['d'],480,160,'À GAUCHE ?',110);E(F,t,e['d']+.35,1440,160,'À DROITE ?',110)
    E(F,t,.1,960,930,'LAQUELLE DEVIENDRA UNE VILLE ?',90,AMB,out=e['c'])
    if e['c']<=t<e['r']:
        r=(t-e['c'])/(e['r']-e['c'])*3;k=3-int(min(2.99,r));cv2.circle(F,(960,540),150,(30,30,30),-1,cv2.LINE_AA);cv2.ellipse(F,(960,540),(150,150),-90,0,360*(1-r%1),(255,255,255),26,cv2.LINE_AA);E(F,t,e['c']+(3-k)*(e['r']-e['c'])/3,960,540,str(k),200,ROU,BLA,0)
    if t>=e['r']:
        voile(F,967,W,(15,20,25),.55*eo(pr(t,e['r'],.4)));cv2.rectangle(F,(10,10),(945,1070),ROU[::-1],20);E(F,t,e['r'],480,160,'LA GRANDE-MOTTE',110,ROU,BLA);E(F,t,e['r']+.4,1440,160,'CAMARGUE',110)
    E(F,t,e['h'],480,870,'DES CHAMPS, UN MARAIS',80,AMB);note(F,'Photos : IGN, 1950-1965');return F
@S
def chantier(t,d,e):   # avant / après, zoom sur le port
    u=pr(t,0,d);X,Y=L(2000,1950,u),L(1150,1230,u);z=L(.6,1.0,io(u));a=vue('gm_v',X,Y,z)[0].copy();F=rideau(a,vue('gm_a',X,Y,z)[0],pr(t,e['r'],1.3)) if t>=e['r'] else a
    E(F,t,e['d'],960,200,'SABLE + BOUE',150,AMB,out=e['r']);E(F,t,e['r'],960,200,'UN PORT',150,BLE,BLA,out=e['p']);E(F,t,e['p'],960,200,'DES PYRAMIDES',150,ROU,BLA);note(F,IG+', 1950-1965 puis aujourd’hui');return F
@S
def limite(t,d,e):   # quatre départements, et la limite
    z=io(pr(t,e['z'],1.8));F,f=su(L(1180,1620,z),L(800,520,z),L(.9,3.1,z));
    for i,(n,q) in enumerate((('PYRÉNÉES-ORIENTALES',Q(42.60,2.55)),('AUDE',Q(43.10,2.65)),('HÉRAULT',Q(43.62,3.35)),('GARD',Q(43.95,4.15)))):
        if z<.5:x,y=f(*q);E(F,t,e['q']+.25*i,cl(x,480,1700),cl(y,90,900),n,80,AMB)
    if z>0:
        P=[f(*Q(a,b)) for a,b in((43.72,4.47),(43.60,4.40),(43.55,4.36),(43.50,4.29),(43.455,4.24),(43.40,4.24))];trait(F,P,ROU,16,pr(t,e['z']+1.1,1.2),44)
    if z>=.9:
        x,y=f(*PO2);rond(F,x,y,24,BLA);rond(F,x,y,16,AMB);E(F,t,e['p'],x-60,y-95,'PORT-CAMARGUE',88,AMB);x,y=f(*SM2)
        if t>=e['s']:rond(F,x,y,24,BLA);rond(F,x,y,16,ROU)
        E(F,t,e['s'],min(1560,x),y+95,'LES SAINTES-MARIES',88)
    E(F,t,e['l'],760,960,'JUSTE UNE LIGNE ?',105);note(F,IG+'. Limite simplifiée');return F
@S
def fos(t,d,e):   # on suit la côte vers la droite
    p=io(pr(t,.1,e['f']-.1));x,y=L(SM[0],FOS[0]-60,p),L(SM[1]-60,FOS[1]-60,math.sin(p*math.pi/2)**2);z=L(.75,.62,math.sin(math.pi*p))+.1*p
    if t<e['v']:F,f=co(x,y,z);E(F,t,e['f'],960,200,'FOS-SUR-MER',170,ROU,BLA);note(F,IG+', aujourd’hui');return F
    u=t-e['v'];h,w=I('fos_v').shape[:2];c=(w/2,h/2);zz=L(W/w*1.0,W/w*1.15,pr(u,0,d-e['v']));a=vue('fos_v',*c,zz)[0];F=rideau(a,vue('fos_a',*c,zz)[0],pr(u,1.,1.2)).copy()
    E(F,t,e['v']+.1,960,200,'UN PORT GÉANT',150);E(F,t,e['a'],960,880,'PÉTROLE ET ACIER',130,AMB);note(F,IG+', 1950-1965 puis aujourd’hui');return F
def usine(F,x,y,s,a):
    if a<=0:return
    s*=a;x,y=int(x),int(y);k=lambda v:int(v*s)
    cv2.rectangle(F,(x-k(46),y-k(34)),(x+k(46),y),(250,240,230),-1);cv2.rectangle(F,(x-k(41),y-k(30)),(x+k(41),y),BLE[::-1],-1)
    for j in(-26,2,28):cv2.rectangle(F,(x+k(j)-k(9),y-k(86)),(x+k(j)+k(9),y-k(30)),(250,240,230),-1);cv2.rectangle(F,(x+k(j)-k(6),y-k(82)),(x+k(j)+k(6),y-k(30)),ROU[::-1],-1)
def immeuble(F,x,y,s,a):
    if a<=0:return
    s*=a;x,y=int(x),int(y);k=lambda v:int(v*s);P=[(-46,0),(-34,-36),(-22,-62),(0,-92),(22,-62),(34,-36),(46,0)];cv2.fillPoly(F,[np.int32([(x+k(a_)*1.12,y+k(b_)*1.06) for a_,b_ in P])],(60,50,40),cv2.LINE_AA);cv2.fillPoly(F,[np.int32([(x+k(a_),y+k(b_)) for a_,b_ in P])],(240,248,255),cv2.LINE_AA)
    for r,n in((-14,4),(-36,3),(-58,2)):
        for j in range(n):X=x+k((j-(n-1)/2)*19);cv2.rectangle(F,(X-k(5),y+k(r)-k(6)),(X+k(5),y+k(r)+k(4)),BLE[::-1],-1)
@S
def trois(t,d,e):   # la côte entière
    z=W/6200;F,f=co(3100,1900,L(.335,.345,pr(t,0,d)));g=f(*C(43.55,4.20))[0];r=f(*C(43.4,4.80))[0]
    if t>=e['c']:voile(F,g,r,VER,.34*eo(pr(t,e['c'],.5)))
    if t>=e['u']:voile(F,r,W,ROU,.30*eo(pr(t,e['u'],.5)))
    if t>=e['g']:voile(F,0,g,AMB,.30*eo(pr(t,e['g'],.5)))
    q=random.Random(8);yc=f(*GM)[1]
    for i in range(9):immeuble(F,55+(i%3)*100+30*(i//3%2),yc-30-70*(i%3),1.05,eo(pr(t,e['g']+.12*i,.35)))
    for i in range(7):usine(F,r+60+i*58,f(*FOS)[1]-10-85*(i%3),1.05,eo(pr(t,e['u']+.12*i,.35)))
    if t>=e['k']:   # les deux côtés se remplissent
        for i in range(26):
            a=eo(pr(t,e['k']+.09*i,.35));immeuble(F,q.uniform(30,g-60),q.uniform(yc-420,yc-60),.85,a);usine(F,q.uniform(r+60,W-60),q.uniform(f(*FOS)[1]-430,f(*FOS)[1]-40),.85,a)
    E(F,t,e['g'],g/2+10,820,'VACANCES',105,AMB,r=0);E(F,t,e['u'],(r+W)/2,900,'USINES',105,ROU,BLA,0);E(F,t,e['c'],(g+r)/2,820,'CAMARGUE',140,VER,BLA,0);E(F,t,e['q'],(g+r)/2-20,300,'?',300,BLA,out=e['v']);E(F,t,e['v'],(g+r)/2-20,300,'RESTE VIDE',130)
    note(F,IG+'. Dessins : illustration');return F
def moust(F,x,y,s,t):
    a=.5+.5*math.sin(t*60);o=F.copy()
    for k in(-1,1):cv2.ellipse(o,(int(x+k*8*s),int(y-16*s)),(int(26*s),int(9*s)),-60*k-25*a*k,0,360,(255,255,255),-1,cv2.LINE_AA)
    F[:]=cv2.addWeighted(o,.75,F,.25,0);cv2.line(F,(int(x-30*s),int(y+8*s)),(int(x+14*s),int(y)),(25,25,30),max(3,int(9*s)),cv2.LINE_AA);cv2.circle(F,(int(x+18*s),int(y-2*s)),int(8*s),(25,25,30),-1,cv2.LINE_AA);cv2.line(F,(int(x+22*s),int(y)),(int(x+44*s),int(y+14*s)),(25,25,30),max(2,int(3*s)),cv2.LINE_AA)
    for j in range(3):cv2.polylines(F,[np.int32([(x-8*s+10*j*s,y+3*s),(x-16*s+14*j*s,y+22*s),(x-26*s+17*j*s,y+36*s)])],False,(25,25,30),max(2,int(3*s)),cv2.LINE_AA)
@S
def tue(t,d,e):
    F=deux(t,d,z=.56,zz=.6);q=random.Random(2)
    for i in range(14):
        x,y=q.uniform(80,880),q.uniform(330,800);k=pr(t,.35+.05*i,.3)
        if k<1:moust(F,x+8*math.sin(t*5+i),y+8*math.cos(t*6+i),1.4*(1-k),t+i)
        moust(F,x+960+14*math.sin(t*4+i),y+12*math.cos(t*5+i),1.5,t+i)
    E(F,t,.1,480,180,'ON LE TUE',140,ROU,BLA);E(F,t,e['l'],1440,180,'ON LE LAISSE',140,VER,BLA);note(F,IG+'. Moustiques : dessin');return F
@S
def vent(t,d,e):   # 30 km vers l'ouest
    F,f=co(L(2050,1950,pr(t,0,d)),1900,.58);A,B=f(*SM),f(*GM);p=io(pr(t,e['p'],3.2));q=random.Random(4)
    for i in range(9):
        y=180+i*95;x=(1900-((t*520+i*331)%2300));cv2.line(F,(int(x),y),(int(x+190),y),(255,255,255),4,cv2.LINE_AA)
    for i in range(16):
        u=cl(p*1.15-.01*i);x=L(A[0],B[0],u)+q.uniform(-110,110)+14*math.sin(t*5+i);y=L(A[1],B[1],u)-170*math.sin(math.pi*u)+q.uniform(-80,80)+12*math.cos(t*6+i);moust(F,x,y,1.3,t+i)
    rond(F,*A,24,BLA);rond(F,*A,16,ROU);rond(F,*B,24,BLA);rond(F,*B,16,AMB);E(F,t,e['k'],960,200,'JUSQU’À 30 KM',150,AMB);E(F,t,e['q'],max(300,B[0]),B[1]+150,'QUELLE VILLE ?',105);note(F,IG+'. Moustiques : dessin');return F
@S
def fin(t,d,e):
    F=deux(t,d,z=.5,zz=.6);E(F,t,e['k'],960,545,'30 km',120,AMB,out=e['g']);E(F,t,e['g'],480,200,'LES VACANCIERS',125,ROU,BLA);E(F,t,e['c'],1440,200,'LES MOUSTIQUES',125,VER,BLA);q=random.Random(6)
    if t>=e['c']:
        for i in range(12):moust(F,q.uniform(1040,1860)+14*math.sin(t*4+i),q.uniform(340,960)+12*math.cos(t*5+i),1.6*eo(pr(t,e['c']+.05*i,.3))+.01,t+i)
    note(F,IG+', aujourd’hui. Moustiques : dessin');return F

_PL=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/plan.json'))
@S
def crues(t,d,e):   # 1993, 1994, 2003 : l'assiette se remplit
    q=dict(_PL['assiette']['e']);q['a']=1e9;n=sum(t>=e[k] for k in 'abc');u=0
    if n:k='abc'[n-1];u=io(pr(t,e[k],.5))
    w=(0,.45,1.3,2.9);tt=q['d']-.3+(w[n-1]+(w[n]-w[n-1])*u if n else 0);F=SC['assiette'](tt,_PL['assiette']['d'],q)
    for k,y,x in(('a','1993',300),('b','1994',620),('c','2003',940)):E(F,t,e[k],x,190,y,130,ROU,BLA)
    return F
@S
def creux(t,d,e):return SC['rate'](_PL['rate']['e']['e']-.3+t,_PL['rate']['d']+d,_PL['rate']['e'])
