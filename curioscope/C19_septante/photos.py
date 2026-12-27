# photos libres -> assets/p_*.jpg + credits.json. python3 photos.py <dossier des originaux> <carte ALF 1240 en grand>
import sys,json
from PIL import Image
S=sys.argv[1]+'/';CR={}
def cr(n,src,box,titre,mus):
    im=Image.open(src if src.startswith('/') else S+src).convert('RGB');W,H=im.size;x0,y0,x1,y1=box
    im=im.crop([int(x0*W),int(y0*H),int(x1*W),int(y1*H)]);w,h=im.size
    if w/h>16/9:d=int((w-h*16/9)/2);im=im.crop([d,0,w-d,h])
    im=im.resize((1920,round(1920*im.height/im.width)),Image.LANCZOS);im.save(f'assets/p_{n}.jpg',quality=92);CR['p_'+n]=dict(titre=titre,musee=mus);print(n,w,h)
cr('classe','classe_epinay.jpg',(0.02,.03,.98,.95),'Une classe à Épinay, carte ancienne','domaine public')
cr('pupitres','pupitres_ardoises_1.jpg',(0,.05,1,.95),'Ancienne classe, Cardaillac (Lot)','Unuaiga, Wikimedia Commons, CC BY-SA 4.0')
cr('porche','quinzevingts_porche.jpg',(0,.2,1,.8),'Hôpital des Quinze-Vingts, Paris','Mbzt, Wikimedia Commons, CC BY-SA 3.0')
cr('q1567','quinzevingts_1567.jpg',(.01,.02,.99,.9),'Les Quinze-Vingts en 1567, carte ancienne','domaine public')
cr('salon','rambouillet_salon.jpg',(0,.05,1,.95),'François Debon, L’hôtel de Rambouillet','Wikimedia Commons, CC0')
cr('vaugelas','rue_vaugelas.jpg',(.02,.23,.98,.727),'Rue Vaugelas, Paris','Chabe01, Wikimedia Commons, CC BY-SA 4.0')
cr('condorcet','condorcet_statue.jpg',(0,.0,1,.42),'Statue de Condorcet, Louvre','Jastrow, Wikimedia Commons, CC BY 3.0')
cr('garlaban','garlaban_hd.jpg',(0,0,1,1),'Le Garlaban, en Provence','Clementp.fr, Wikimedia Commons, CC BY-SA 4.0')
cr('kigali','kigali_marche.jpg',(0,.05,1,.95),'Marché de Kigali, Rwanda','Katie Taylor, Flickr, CC BY 2.0')
cr('dakar','dakar_independance.jpg',(0,.05,1,.95),'Place de l’Indépendance, Dakar','mostroneddo, Flickr, CC BY 2.0')
Image.MAX_IMAGE_PIXELS=None
cr('sons',sys.argv[2],(.665,.80,.815,.875),'Atlas linguistique de la France, carte 1240','cartodialect')
json.dump(CR,open('assets/credits.json','w'),ensure_ascii=False,indent=1)
