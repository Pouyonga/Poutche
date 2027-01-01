# montage C25 -> scenes.json. python3 monter.py [apercu]  (apercu : seulement jusqu'à s31)
import json,sys
sys.path.insert(0,'../../fabrique')
from temps import resolve
CR=json.load(open('assets/credits.json'));S=[];_T=json.load(open('timings.json'));_P=json.load(open('anim/plan.json'))
SR=lambda t:dict(type='source',text=t)
def sc(start,type='video',src=None,els=(),**k):
    d=dict(start=start,type=type)
    if src: d['src']='assets/'+src
    d.update(k); d['elements']=list(els); S.append(d); return d
def Fd(start,*els,**k): return sc(start,'fond',None,els,**k)
def A(start,n,*els,**k): return sc(start,'video','a_'+n+'.mp4',els,**k)
def A2(start,n,*els,**k): return A(start,n,*els,debut=round(max(0,resolve(start,_T)-_P[n]['t0']),2),**k)
def D(start,src,ent,fr,source,**k):
    els=[]
    if fr: els.append(dict(type='papier',at=ent or start,text=fr,pos=[960,k.pop('yfr',925)],size=k.pop('sfr',68),r=-.7))
    source and els.append(SR('Source : '+source))
    k={'largeur':1640,'hauteur':760,'dy':-85,'dy_hl':-85,**k}
    if k.get('zoom_hl'): k['zoom_hl']=min(k['zoom_hl'],k.pop('zmax',1.1))
    if ent: k['entourer']=ent
    if k['largeur']*k.get('zoom_hl',1)<=1900: k['fixe_x']=True
    return sc(start,'doc',src+'.png',els,**k)
PAP={'ambre':dict(bg=[240,190,85]),'bleu':dict(bg=[51,70,95],color=[255,255,255]),'blanc':{},'rouge':dict(bg=[226,69,47],color=[255,255,255])}
def T(at,text,pos=(960,900),size=110,color='blanc',**k): return dict(type='papier',at=at,text=text,pos=[pos[0],min(pos[1],860 if size>105 else 930)],size=size,r=(len(text)%5-2)*.7 or -1,**PAP[color],**k)
def P(start,n,*els,z=(1.0,1.12),c=((.5,.5),(.5,.5)),**k):
    if 'p_'+n not in CR: print('PHOTO MANQUANTE',n); return Fd(start,*els)
    q=CR['p_'+n]; return sc(start,'photo','p_'+n+'.jpg',[*els,SR(q['titre']+' · '+q['musee'])],zoom=list(z),centre=[list(x) for x in c],**k)
Y='ambre';BL='bleu';RO='rouge'
# --- ouverture : 56 habitants
A('s0','ouvre')
D('s1/w:lInsee-0.25','d_insee_gm','s1/w:lInsee+0.3','56 habitants en 1968, à La Grande-Motte' if 0 else '« 56 » : le recensement de 1968','Insee, dossier complet, commune 34344',largeur=1840,zoom_hl=1.0,dy=-60,dy_hl=-60)
A2('s2-0.4','ouvre')
A('s3','vol')
A('s4','saintes')
A('s7','question')
A('s8','parc')
A('s11','essais')
A('s12','jeu')
A('s18','rate')
A('s20','profil')
A('s24','assiette')
A('s27','plage')
P('s31','moustique',T('s31/w:leau-0.1','L’EAU QUI DORT',(520,880),110,BL),z=(1.0,1.14),c=((.5,.5),(.58,.45)))
D('s34','d_palu','s34/w:1943-0.3','La dernière épidémie : 1943, environ 400 malades','Ponçon et al., Emerging Infectious Diseases, 2007',zoom_hl=1.1)
if 'apercu' in sys.argv: S.append(dict(start='s35',type='fond',elements=[]))
json.dump(dict(scenes=S,accent=[240,190,85],fond=[22,58,70],volume_bruitages=.6,rendu=dict(sat=1.02,con=1.03,bri=1.0),vignette=45,grain=.015,fondu=.12,musique=dict(serie=3,plan=[[0,'tension'],['s31','enquete'],['s69','tension'],['s94','enquete'],['s140','tension'],['s170','conclusion']])),open('scenes.json','w'),ensure_ascii=False,indent=1);print(len(S),'scènes')
