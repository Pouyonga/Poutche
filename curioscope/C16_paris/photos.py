# photos libres -> assets/p_*.jpg + credits.json. python3 photos.py <dossier des originaux>
import sys,json,os
from PIL import Image,ImageFilter,ImageDraw
S=sys.argv[1]+'/';CR={}
def cr(n,src,box,titre,mus,flou=(),nom=None):
    if not os.path.exists(S+src):print('manque',src);return
    im=Image.open(S+src).convert('RGB');W,H=im.size
    for x,y,r in flou:   # visages reconnaissables adoucis
        m=Image.new('L',im.size,0);ImageDraw.Draw(m).ellipse([(x-r)*W,y*H-r*W,(x+r)*W,y*H+r*W],fill=255);im=Image.composite(im.filter(ImageFilter.GaussianBlur(r*W*.45)),im,m.filter(ImageFilter.GaussianBlur(r*W*.15)))
    x0,y0,x1,y1=box;im=im.crop([int(x0*W),int(y0*H),int(x1*W),int(y1*H)]);w,h=im.size
    if w/h>16/9:d=int((w-h*16/9)/2);im=im.crop([d,0,w-d,h])
    im=im.resize((1920,round(1920*im.height/im.width)),Image.LANCZOS);im.save(f'assets/{nom or "p_"+n}.jpg',quality=92);CR['p_'+n]=dict(titre=titre,musee=mus)
BNF='agence Rol, BnF, domaine public';PM='Paris Musées, CC0'
cr('haus','C_yvon_haussmann_annexion.jpg',(.05,.315,.955,.685),'Adolphe Yvon, Haussmann reçoit le décret d’annexion, 1865','musée Carnavalet, '+PM)
cr('goyon','B_goyon_pioche.jpg',(.01,.1,.985,.95),'Début des démolitions, porte de Clignancourt, 1919',BNF)
cr('mur','D_enfants.jpg',(.02,.13,.965,.92),'Enfants sur les fortifications de Paris',BNF)
AIC='Art Institute of Chicago, CC0'
cr('montmartre','E_montmartre.jpg',(.035,.13,.96,.87),'Hippolyte Bayard, moulins de Montmartre, années 1840',AIC)
cr('r1848','E_1848.jpg',(.03,.2,.97,.93),'Hippolyte Bayard, restes des barricades de 1848',AIC)
cr('zonier','B1_zonier_atget.jpg',(.02,.2,.98,.92),'Eugène Atget, porte d’Ivry, vers 1910','musée Carnavalet, '+PM)
FL=lambda a,l='CC BY 2.0':f'{a}, Flickr, {l}'
for n,src,box,t,m in json.load(open('sources/flickr.json')) if os.path.exists('sources/flickr.json') else []:cr(n,src,box,t,m)
json.dump(CR,open('assets/credits.json','w'),ensure_ascii=False,indent=1)
