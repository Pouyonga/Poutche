# Images de la vidéo : photos (créateur + ikea.com), plans officiels des magasins, captures nettoyées. sec/ n'est pas versionné.
import pymupdf as fitz,json,shutil,glob,os
import numpy as np
from PIL import Image,ImageFilter
R='/tmp/claude-0/s/641583827983/scratchpad/recu/20/'
def ph(n,f,w=1920,h=1080,y=.5):
    im=Image.open(f).convert('RGB');W,H=im.size;k=w/h
    if n=='bougie': im=im.crop((60,60,W-60,H-60));W,H=im.size
    if W/H>k: c=int(H*k);im=im.crop(((W-c)//2,0,(W+c)//2,H))
    else: c=int(W/k);t=int((H-c)*y);im=im.crop((0,t,W,t+c))
    im=im.resize((w,h),Image.LANCZOS)
    if W<1000: im=im.filter(ImageFilter.UnsharpMask(3,90,2))
    im.save(f'assets/ph_{n}.jpg',quality=92)
for n,i,y in (('fleche',8,.5),('sacjaune',4,.4),('cuisine',7,.4),('entree',11,.5),('panneaux',12,.1),('facade',9,.4),('nuit',10,.5),('conseil',6,.4),('ticket',1,.05),('ticketfr',3,.5),('chariot',14,.0)): ph(n,f'{R}i{i}.jpg',y=y)
P='sec/prod/'
for n,f,y in (('billy1','billy_1',.5),('billy2','billy_2',.5),('billy3','billy_3',.5),('sac2','frakta_5',.6),('sac3','frakta_6',.5),('sac4','frakta_3',.6),('bougie','glimma_1',.6),('bougie2','glimma_2',.5),('bougie3','glimma_3',.7),('coussin','gurli_1',.7),('boite','samla_1',.6),('boite2','samla_4',.5),('boite3','samla_6',.6),('serviette','serv_2',.4),('tasse','tasse_2',.6),('tasse2','tasse_3',.6),('plante','fejka_1',.4),('plante2','fejka_2',.4)): ph(n,P+f+'.jpg',y=y)
L=sorted(os.listdir('sec/rimg'))
def rim(n,d,y=.5): ph(n,'sec/rimg/'+[f for f in L if f.startswith(d)][0],y=y)
for n,d in (('pots','dc24'),('chambre','eb62'),('vrac','fd1c'),('monter','femme'),('verres','9f14'),('salon','c40d'),('seconde','s_e25f'),('monter2','s_un-homme'),('buanderie','s_petite'),('garde','215f'),('etabli','036c')):
    try: rim(n,d,.7)
    except IndexError: print('manque',n)
# plans : r = zone en points ; traits = tracé surligné (seul ajout)
def plan(n,pdf,pg,clip,src,traits=(),box=None,ep=9):
    d=fitz.open(f'sec/{pdf}.pdf');p=d[pg-1];k=fitz.Rect(clip) if clip else p.rect;z=2600/k.width
    m=fitz.Matrix(z,z);g=p.get_pixmap(matrix=m,clip=k);A=np.frombuffer(g.samples,np.uint8).reshape(g.h,g.w,g.n)[:,:,:3].astype(float)
    if traits:   # surligneur : le bleu devient jaune sous le trait, le texte blanc devient bleu nuit
        q=fitz.open().new_page(width=p.rect.width,height=p.rect.height)
        for t in traits: q.draw_polyline([fitz.Point(*x) for x in t],color=(0,0,0),width=ep,lineCap=1,lineJoin=1)
        M=q.get_pixmap(matrix=m,clip=k);M=1-np.frombuffer(M.samples,np.uint8).reshape(M.h,M.w,M.n)[:,:,:1]/255.
        w=np.clip((A[:,:,:1]-28)/227,0,1);A=A*(1-M)+M*((1-w)*np.array([255,219,0])+w*np.array([0,40,95]))
    Image.fromarray(A.astype(np.uint8)).save(f'assets/{n}.png');j={'source':src}
    if box: r=fitz.Rect(box);j['hl']={'x':(r.x0-k.x0)/k.width,'y':(r.y0-k.y0)/k.height,'w':r.width/k.width,'h':r.height/k.height}
    json.dump(j,open(f'assets/{n}.json','w'))
a=858.898/2400;C=lambda x,y:(x*a,183.3+y*a)       # coordonnées lues sur le plan de Caen
b=847.559/2576;V=lambda x,y:(x*b,45+y*b)          # ... de Vitrolles
bx=lambda f,q:(*f(q[0],q[1]),*f(q[2],q[3]))
SC='ikea.com/fr, plan du magasin de Caen (décembre 2025)';SV='ikea.com/fr, plan du magasin de Vitrolles'
K='pl_caen25';full=bx(C,(8,2,2392,603))
plan('c_page',K,1,None,SC)
plan('c_plan',K,1,full,SC)
plan('c_3',K,1,bx(C,(40,60,1240,600)),SC,box=bx(C,(340,322,398,382)))
plan('c_24',K,1,bx(C,(1180,60,2380,600)),SC,box=bx(C,(1742,424,1803,483)))
route=[C(*q) for q in ((368,352),(935,352),(1010,453),(1772,453))]
plan('c_route',K,1,full,SC,[route],ep=12)
plan('c_resto',K,1,bx(C,(640,60,1840,600)),SC,box=bx(C,(863,321,924,383)))
plan('c_court',K,1,full,SC,[[C(*q) for q in ((116,468),(120,505),(140,522),(1010,522),(1040,515),(1047,490))]],ep=12)
plan('c_court2',K,1,full,SC,[[C(*q) for q in ((116,468),(120,505),(140,522),(1010,522),(1040,515),(1047,490))],[C(*q) for q in ((1345,520),(1352,540),(1385,557),(1880,557),(1912,540),(1917,460))]],ep=12)
W='pl_vit';fv=bx(V,(110,95,2430,725))
plan('v_plan',W,2,fv,SV)
plan('v_court',W,2,fv,SV,[[V(*q) for q in ((196,555),(196,680),(210,696),(1925,696),(1941,680),(1941,590))]],ep=11)
plan('v_mot',W,2,bx(V,(110,470,1310,850)),SV,box=bx(V,(545,684,645,708)))
plan('v_liste',W,1,None,SV)
for n,pg,s in (('toulon',2,'Toulon'),('clermont',2,'Clermont-Ferrand'),('nord',1,'Paris Nord')):
    r=fitz.open(f'sec/pl_{n}.pdf')[pg-1].rect;plan('t_'+n,'pl_'+n,pg,(0,30,r.width,r.height*.42),'ikea.com/fr, plan du magasin de '+s)
# captures web : retire seulement les lignes de texte coupées en haut et en bas
def net(nom,haut=0,bas=1):
    f=f'assets/{nom}.json';q=f'assets/{nom}.png'
    if not os.path.exists(f'sec/brut_{nom}.png'): shutil.copy(q,f'sec/brut_{nom}.png');shutil.copy(f,f'sec/brut_{nom}.json')
    im=Image.open(f'sec/brut_{nom}.png').convert('RGB');j=json.load(open(f'sec/brut_{nom}.json'));A=np.asarray(im).astype(int);H=im.height
    vide=(A.max(1)-A.min(1)).max(1)<25;t=int(haut*H);e=int(bas*H);h=j['hl'];y0,y1=h['y']*H,(h['y']+h['h'])*H
    while t<y0-6 and not vide[t]: t+=1
    while e>y1+6 and not vide[e-1]: e-=1
    h['y']=(y0-t)/(e-t);h['h']=(y1-y0)/(e-t);im.crop((0,t,im.width,e)).save(q);json.dump(j,open(f,'w'),ensure_ascii=False)
for f in sorted(glob.glob('assets/n_*.json')+[f'assets/{x}.json' for x in 'm_half m_forget m_poche s_55 s_coupon d_60 l_short v_56 v_14 v_boul j_188 j_joko j_src'.split()]): net(os.path.basename(f)[:-5])
net('au',.33,.60)
# fiches produits : photo, nom et prix, sans le menu du site
for n,y in dict(billy=295,gurli=257,samla=294,fejka=296,glimma=300,serv=257).items():
    q=f'sec/brut_p_{n}.png'
    if not os.path.exists(q): shutil.copy(f'assets/p_{n}.png',q)
    im=Image.open(q);s=im.width/1500;x0,y0,x1,y1=330,185,1480,600;im.crop([int(v*s) for v in (x0,y0,x1,y1)]).save(f'assets/p_{n}.png')
    json.dump({'source':'ikea.com/fr','hl':dict(x=(908-x0)/(x1-x0),y=(y-y0)/(y1-y0),w=(150 if n in('glimma','serv') else 105)/(x1-x0),h=36/(y1-y0))},open(f'assets/p_{n}.json','w'))
r=fitz.open('sec/pl_vit.pdf')[0].rect
plan('v_liste2','pl_vit',1,(r.width*.35,r.height*.06,r.width*.66,r.height*.27),SV,box=(r.width*.508,r.height*.196,r.width*.629,r.height*.221))
def rogne(n,q):   # recadrage d'une capture (x0,y0,x1,y1 en fractions)
    for e in ('png','json'):
        if os.path.exists(f'assets/{n}.{e}') and not os.path.exists(f'sec/brut_{n}.{e}'): shutil.copy(f'assets/{n}.{e}',f'sec/brut_{n}.{e}')
    im=Image.open(f'sec/brut_{n}.png');W,H=im.size;im.crop((int(q[0]*W),int(q[1]*H),int(q[2]*W),int(q[3]*H))).save(f'assets/{n}.png')
    if os.path.exists(f'sec/brut_{n}.json'):
        j=json.load(open(f'sec/brut_{n}.json'));h=j['hl'];h.update(x=(h['x']-q[0])/(q[2]-q[0]),y=(h['y']-q[1])/(q[3]-q[1]),w=h['w']/(q[2]-q[0]),h=h['h']/(q[3]-q[1]));json.dump(j,open(f'assets/{n}.json','w'))
rogne('l_deny_titre',(0,.42,1,1))
rogne('r_365',(0,0,.93,.83))
