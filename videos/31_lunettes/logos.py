# Découpe les grilles de logos du rapport EssilorLuxottica (pages imprimées 10 et 12) et surligne en jaune les noms cités.
import json,glob
from PIL import Image,ImageChops,ImageDraw
a=Image.open(glob.glob('sec/img/pg12*.png')[0]).convert('RGB');b=Image.open(glob.glob('sec/img/pg14*.png')[0]).convert('RGB');s=a.width/1000
def g(im,n,box,hls):
    m=Image.new('RGB',im.size,'white');d=ImageDraw.Draw(m)
    for h in hls: d.rectangle([v*s for v in h],fill=(255,232,70))
    o=ImageChops.multiply(im,m).crop([int(v*s) for v in box]);k=2200/o.width;o.resize((2200,int(o.height*k)),Image.LANCZOS).save(f'assets/{n}.png');print(n,o.size)
    json.dump({},open(f'assets/{n}.json','w')) if 0 else None
# cases : x des colonnes, y des lignes (repère 1000 px de large)
X=[(108,252),(272,412),(430,576),(596,740),(760,894)];Y=lambda i:(432+53*i,480+53*i)
c=lambda col,l:(X[col][0],Y(l)[0],X[col][1],Y(l)[1])
box=(92,424,908,908)
g(a,'g_marques',box,[])
g(a,'g_maison',box,[c(0,7),c(2,5),c(4,5)])
g(a,'g_luxe',box,[c(3,1),c(4,3),c(3,8),c(2,1),c(3,6),c(2,4),c(1,6)])
o=1008 # décalage de la page 14 dans la planche
bx=(92,520,918,955)
g(b,'g_enseignes',bx,[])
g(b,'g_go',bx,[(576,594,728,626)])
g(b,'g_grand',bx,[(576,594,728,626),(800,598,904,626)])
