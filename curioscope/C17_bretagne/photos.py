# images libres -> assets/p_*.jpg + credits.json : python3 photos.py <dossier des originaux>
import sys,json
from PIL import Image,ImageFilter,ImageDraw,ImageEnhance,ImageChops
S=sys.argv[1]+'/';CR={};O=lambda n:Image.open(S+n).convert('RGB')
def ok(n,im,t,m):
    im.save(f'assets/p_{n}.jpg',quality=93);CR['p_'+n]=dict(titre=t,musee=m)
def cadre(im,cx,cy,w,L=1920,H=1080):   # recadrage centré (fractions) de largeur w
    W,Hh=im.size;pw=w*W;ph=pw*H/L;x0=min(max(0,cx*W-pw/2),W-pw);y0=min(max(0,cy*Hh-ph/2),Hh-ph)
    return im.crop([round(x0),round(y0),round(x0+pw),round(y0+ph)]).resize((L,H),Image.LANCZOS)
def clair(im,g=.62,s=1.25): return ImageEnhance.Color(im.point([round(255*(v/255)**g) for v in range(256)]*3)).enhance(s)
ok('sat',clair(cadre(O('manche_satellite_modis.jpg'),.52,.55,.92,2880,1620)),'La Manche vue par satellite, 25 mars 2020','NASA')
ok('terres',clair(cadre(O('deux_terres_bluemarble.jpg'),.5,.74,1,2880,1620),.55),'Vue satellite « Blue Marble »','NASA')
c=O('carte_albion_titre.jpg');ok('titre',cadre(c,.48,.42,.62,2400,1350),'Robert de Vaugondy, 1750','Boston Public Library (Leventhal)')
ok('irl1750',cadre(O('carte_albion_irlande.jpg'),.45,.52,1,2400,1350),'Robert de Vaugondy, 1750','Boston Public Library (Leventhal)')
ok('piece',cadre(O('piece_jacques1_laurel.jpg'),.27,.5,.88,2880,1620),'Pièce d’or de Jacques Ier, 1619-1620','Cleveland Museum of Art, CC0')
ok('congo',cadre(O('congo_deux_capitales.jpg'),.4,.55,.9),'Le fleuve Congo entre les deux capitales, 2003','NASA')
# les trois vrais panneaux, côte à côte
bg=ImageChops.multiply(Image.open('anim/papier.png').convert('RGB').resize((1920,1080)),Image.new('RGB',(1920,1080),(39,48,94)));sh=Image.new('L',bg.size,0);d=ImageDraw.Draw(sh);X=[40,660,1280]
for x in X:d.rectangle([x+8,96,x+608,956],fill=170)
bg.paste((8,10,28),mask=sh.filter(ImageFilter.GaussianBlur(16)))
for x,(n,cx,cy,w) in zip(X,[('elliant',.515,.42,.29),('langolen',.5,.49,.27),('tourch',.5,.47,.27)]):
    im=ImageEnhance.Contrast(clair(cadre(O(f'panneau_{n}.jpg'),cx,cy,w,576,816),.8,1.15)).enhance(1.06);bg.paste((255,250,240),[x,80,x+600,920]);bg.paste(im,(x+12,92))
ok('trois',bg,'Vues de rue SDEF, 2021 et 2025','Panoramax / IGN, licence ouverte Etalab 2.0')
im=O('panneau_llanbradach_llydaw.jpg');h=960;im=im.resize((round(im.width*h/im.height),h),Image.LANCZOS)
bg=ImageChops.multiply(Image.open('anim/papier.png').convert('RGB').resize((1920,1080)),Image.new('RGB',(1920,1080),(21,97,106)));x=(1920-im.width)//2;sh=Image.new('L',bg.size,0);ImageDraw.Draw(sh).rectangle([x-4,60,x+im.width+18,1060],fill=190);bg.paste((4,28,32),mask=sh.filter(ImageFilter.GaussianBlur(18)));bg.paste((255,250,240),[x-12,28,x+im.width+12,1052-28]);bg.paste(im,(x,40))
ok('llydaw',bg,'Llanbradach, pays de Galles','Jaggery, Geograph, CC BY-SA 2.0')
ImageChops.multiply(Image.open('anim/papier.png').convert('RGB').resize((1920,1080)),Image.new('RGB',(1920,1080),(21,97,106))).save('assets/fond.png')
json.dump(CR,open('assets/credits.json','w'),ensure_ascii=False,indent=1)
