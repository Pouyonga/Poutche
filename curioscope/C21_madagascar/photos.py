# photos/*.jpg + photos/credits.json -> assets/p_*.jpg + assets/credits.json
# R : recadrages (nom d'arrivée : photo, x0, y0, x1 en parts de l'image ; hauteur = 16/9) ; coupe aussi les visages
import json,os
from PIL import Image
C=json.load(open('photos/credits.json'));O={}
R=dict(zebus3=('zebu2',.088,.10,.9),mains=('raphia_tressage',.36,.44,1.0),chevre_c=('chevre',.03,.47,.97),mouton_c=('mouton',.14,.30,.94),raphia_fibres_c=('raphia_fibres',.12,.34,.80),samudra_coque=('samudra_raksa',0,.43,1),pierre_c=('pierre',0,.2,.9))
for n,q in C.items():
    if os.path.exists(f'photos/{n}.jpg'): R.setdefault(n,(n,0,0,1))
for n,(s,x0,y0,x1) in R.items():
    if not os.path.exists(f'photos/{s}.jpg'): print('manque',s);continue
    q=C[s];im=Image.open(f'photos/{s}.jpg').convert('RGB');w,h=im.size
    if n!=s:
        W=(x1-x0)*w;H=W*9/16;y=min(y0*h,h-H);im=im.crop((int(x0*w),int(y),int(x1*w),int(y+H)))
    if n=='raphia_objet':   # photo carrée sur fond blanc : posée sur une feuille blanche au format vidéo
        o=Image.new('RGB',(1920,1080),(252,252,252));q2=im.resize((1080,1080),Image.LANCZOS);o.paste(q2,(140,0));im=o
    if im.width<1920: im=im.resize((1920,round(im.height*1920/im.width)),Image.LANCZOS)
    if im.width>2600: im=im.resize((2600,round(im.height*2600/im.width)),Image.LANCZOS)
    im.save(f'assets/p_{n}.jpg',quality=92);O['p_'+n]=dict(titre=q['titre'],musee=q['auteur'].replace('\n',' ').replace(' (photograph)',' / ').replace(' Pareanom (based on photograph)','').split(' Pareanom')[0].replace('. Photographe','').replace(' from Slovenia','').replace(' from Paris, France','')[:40]+', '+q['licence'].replace('Public domain','domaine public'),page=q['page'])
json.dump(O,open('assets/credits.json','w'),ensure_ascii=False,indent=1);print(len(O),*O)
