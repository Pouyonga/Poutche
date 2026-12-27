# photos libres -> assets/p_*.jpg + credits.json. python3 photos.py <dossier des originaux>
import sys,json
from PIL import Image,ImageFilter,ImageDraw,ImageChops
S=sys.argv[1]+'/G_';CR={}
def cr(n,src,box,titre,mus,flou=()):
    im=Image.open(S+src+'.jpg').convert('RGB');W,H=im.size
    for x0,y0,x1,y1 in flou:   # plaques et visages adoucis
        m=Image.new('L',im.size,0);ImageDraw.Draw(m).ellipse([x0*W,y0*H,x1*W,y1*H],fill=255);im=Image.composite(im.filter(ImageFilter.GaussianBlur(9)),im,m.filter(ImageFilter.GaussianBlur(3)))
    x0,y0,x1,y1=box;im=im.crop([int(x0*W),int(y0*H),int(x1*W),int(y1*H)]);w,h=im.size
    if w/h>16/9:d=int((w-h*16/9)/2);im=im.crop([d,0,w-d,h])
    im=im.resize((1920,round(1920*im.height/im.width)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))
    im.save(f'assets/ph_{n}.jpg',quality=92);CR['ph_'+n]=dict(titre=titre,musee=mus)
A=', Flickr, CC BY 2.0';B=', Flickr, CC BY-SA 2.0'
cr('monaco','monaco2',(0,.12,1,.95),'Monaco','Richard Whitaker'+A)
cr('monaco2','monaco0',(0,0,1,.95),'Port de Fontvieille, Monaco','Kurayba'+B)
cr('monaco3','monaco6',(0,.1,1,1),'Monaco','Tiomax80'+A)
cr('nuuk','nuuk3',(0,.2,1,.98),'Nuuk, Groenland','amanderson2'+A)
cr('nuuk2','nuuk6',(0,.05,1,.85),'Nuuk, Groenland','amanderson2'+A)
cr('accra','accra5',(0,.2,1,.98),'Accra','Benjamin Welle'+A)
cr('abidjan','abidjan3',(0,.02,1,.9),'Abidjan, le Plateau','abdallahh'+A,[(.23,.74,.41,.83)])
cr('abidjan2','abidjan4',(0,.05,1,.95),'Abidjan, le Plateau','abdallahh'+A,[(.86,.79,.92,.86),(.58,.76,.63,.82)])
cr('kigali','kigali0',(0,.08,.77,.76),'Kigali','lorihowesm'+A)
cr('vaduz','vaduz4',(0,.15,1,1),'Château de Vaduz, Liechtenstein','vauvau'+A)
cr('diego','diego0',(0,0,1,1),'Diego Garcia, vue d’avion','Serendigity, Flickr, domaine public')
cr('jersey','jersey4',(0,.12,1,.95),'Mont Orgueil, Jersey','Bob Linsdell'+A)
cr('norfolk','norfolk3',(0,0,1,1),'Île Norfolk','DrBob317'+B)
cr('maurice','maurice6',(0,.1,1,1),'Port-Louis, Maurice','air babble'+A,[(.28,.66,.36,.73)])
json.dump(CR,open('assets/credits.json','w'),ensure_ascii=False,indent=1)
# fond papier prune
g=Image.open('anim/papier.png').convert('RGB').resize((1920,1080));ImageChops.multiply(g,Image.new('RGB',g.size,(66,32,70))).save('assets/fond.png')
