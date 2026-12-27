# photos libres -> assets/p_*.jpg + credits.json. python3 photos.py <dossier des originaux>
import sys,json,os
from PIL import Image,ImageFilter,ImageDraw,ImageOps
S=sys.argv[1]+'/';CR={}
def cr(n,src,box,titre,mus,flou=()):
    im=Image.open(S+src).convert('RGB');W,H=im.size
    for x,y,r in flou:   # visages reconnaissables adoucis
        m=Image.new('L',im.size,0);ImageDraw.Draw(m).ellipse([(x-r)*W,y*H-r*W,(x+r)*W,y*H+r*W],fill=255);im=Image.composite(im.filter(ImageFilter.GaussianBlur(r*W*.45)),im,m.filter(ImageFilter.GaussianBlur(r*W*.15)))
    x0,y0,x1,y1=box;im=im.crop([int(x0*W),int(y0*H),int(x1*W),int(y1*H)]);w,h=im.size
    if w/h>16/9:d=int((w-h*16/9)/2);im=im.crop([d,0,w-d,h])
    im=im.resize((1920,round(1920*im.height/im.width)),Image.LANCZOS)
    im.save(f'assets/p_{n}.jpg',quality=92);CR['p_'+n]=dict(titre=titre,musee=mus)
LOC='Library of Congress (coll. Bain), sans restriction connue'
cr('requis','f5939635653.jpg',(.05,.09,.95,.9),'Autos réquisitionnées, Paris',LOC)
cr('trou','f5693556361.jpg',(.06,.07,.95,.93),'Un taxi sorti d’un trou, Paris',LOC)
cr('dion','f54216584231.jpg',(.05,.05,.95,.86),'Une De Dion au départ de New York-Paris, 1908',LOC)
cr('mill','f44677049621.jpg',(.06,.06,.94,.42),'Alexandre Millerand',LOC)
cr('bois','f7988276139.jpg',(.02,.06,.98,.92),'Avenue du Bois, Paris, carte postale','roger4336, Flickr, CC BY-SA 2.0')
cr('vendome','f9319624923.jpg',(0,.12,1,1),'Place Vendôme, Paris, carte ancienne','pellethepoet, Flickr, CC BY 2.0')
cr('galien','f44987313505.jpg',(0,.05,1,1),'Eugène Galien-Laloue, Paris l’hiver, vers 1900-1910','domaine public')
cr('renault','f32217172195.jpg',(0,.03,.9,.75),'Renault 20 HP, 1912','Txemai Argazki, Flickr, CC0')
cr('dedion13','f52606786557.jpg',(0,.05,1,.72),'De Dion-Bouton, 1913','loudumo, Flickr, CC BY 2.0')
cr('keep','f8135585016.jpg',(0,.1,1,.9),'Panneau anglais d’aujourd’hui','satguru, Flickr, CC BY 2.0')
cr('keep2','f5161282739.jpg',(0,.05,1,.8),'Panneau anglais d’aujourd’hui','satguru, Flickr, CC BY 2.0')
cr('accra','f3587916998.jpg',(0,.05,1,.95),'Accra, 2009','Francisco Anzola, Flickr, CC BY 2.0',flou=[(.553,.3,.025)])
cr('aflao','aflao.jpg',(.2,0,.74,.54),'Frontière d’Aflao, 2016','Enock4seth, Wikimedia Commons, CC BY-SA 4.0',flou=[(.703,.475,.03),(.56,.5,.02),(.165,.585,.018),(.275,.56,.018),(.74,.47,.015)])
cr('foin','f3773808267.jpg',(.12,.38,.88,.95),'Charrette de foin, Roumanie','Adam Jones, Flickr, CC BY 2.0')
# la Zedel détourée sur carton
bg=Image.open('anim/papier.png').convert('RGB').resize((1920,1080));from PIL import ImageChops
bg=ImageChops.multiply(bg,Image.new('RGB',bg.size,(222,196,150)));z=Image.open('assets/zedel.png').convert('RGBA');z=z.resize((1130,round(1130*z.height/z.width)),Image.LANCZOS)
om=Image.new('RGBA',bg.size,(40,25,10,0));a=Image.new('L',bg.size,0);a.paste(z.split()[3],(425,52));om.putalpha(a.point(lambda v:v*150//255).filter(ImageFilter.GaussianBlur(16)));bg=bg.convert('RGBA');bg.alpha_composite(om);bg.alpha_composite(z,(400,36));bg.convert('RGB').save('assets/p_zedel.jpg',quality=93)
CR['p_zedel']=dict(titre='Zedel, 1912, marque française',musee='Matthew Paul Argall, archive.org, CC BY 4.0, détourée')
json.dump(CR,open('assets/credits.json','w'),ensure_ascii=False,indent=1)
