# photos/*.jpg + photos/credits.json -> assets/p_*.jpg (recadrées en 16/9) + assets/credits.json
import json
from PIL import Image
C=json.load(open('photos/credits.json'));O={}
R=dict(facade1=(.16,.27,.84),gare_nord=(.0,.11,1),gare_lazare=(.02,.02,.98),gare_est=(.02,.13,.98),nice=(.135,.13,.865),rouen=(.03,.30,.97),depute2=(.155,.22,.86),depute=(.15,.15,.85),monet=(0,.2,1),greenwich=(.06,.09,.94),reveil=(0,.16,1),fiacre=(.05,.12,.95),valise=(0,.0,1),billet1=(-.12,-.1,1.12),observatoire=(.17,.24,.83))
T=dict(facade1='Gare du Nord, Paris, XIXe siècle',gare_nord='Gare du Nord, Paris, vers 1910',gare_lazare='Gare Saint-Lazare, Paris, vers 1910',gare_est='Gare de l’Est, Paris, vers 1910',fiacre='Fiacre devant Saint-Lazare, 1905',nice='Nice, avenue de la Gare, vers 1880',rouen='Rouen, le Gros-Horloge, 1908',greenwich='Greenwich, 1824',depute='Chambre des députés, XIXe siècle',depute2='Palais-Bourbon, XIXe siècle',monet='Claude Monet, 1877',reveil='Réveil Junghans',valise='Valise ancienne (Suède)',billet1='Billet suédois, 3e classe',observatoire='Observatoire de Paris, gravure')
A=dict(facade1='TU Berlin',gare_nord='E.L.D.',gare_lazare='E.L.D.',gare_est='E.L.D.',fiacre='A. Roussel, Rijksmuseum',nice='Rijksmuseum',rouen='S. Curman, Tekniska museet',greenwich='Wellcome Collection',depute='TU Berlin',depute2='Léon & Lévy, TU Berlin',monet='Art Institute of Chicago',reveil='Musée de Västernorrland',valise='Musée de Vänersborg',billet1='Musée de Vänersborg',observatoire='Rijksmuseum')
for n,(x0,y0,x1) in R.items():
    q=C[n];im=Image.open(f'photos/{n}.jpg').convert('RGB');w,h=im.size;W=(x1-x0)*w;H=W*9/16
    if x0<0:
        o=Image.new('RGB',(int(W),int(H)),im.getpixel((2,2)));o.paste(im,(int(-x0*w),int((H-h)/2)));im=o
    else:
        y=min(y0*h,h-H);im=im.crop((int(x0*w),int(y),int(x1*w),int(y+H)))
    im=im.resize((2400,1350) if W>1900 else (1920,1080),Image.LANCZOS);im.save(f'assets/p_{n}.jpg',quality=92)
    O['p_'+n]=dict(titre=T[n],musee=A[n]+', '+q['licence'].replace(' (présumé)','').replace('Domaine','domaine'),page=q['page'])
json.dump(O,open('assets/credits.json','w'),ensure_ascii=False,indent=1);print(len(O))
