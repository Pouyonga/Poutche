# photos/*.jpg + photos/credits.json -> assets/p_*.jpg + assets/credits.json (numéros de série masqués)
import json,os
from PIL import Image,ImageDraw,ImageFilter
C=json.load(open('photos/credits.json'));O={}
def ok(n,im,q):
    im=im.convert('RGB')
    if im.width>2600: im=im.resize((2600,int(im.height*2600/im.width)),Image.LANCZOS)
    im.save(f'assets/p_{n}.jpg',quality=92);O['p_'+n]=dict(titre=q['titre'],musee=q['auteur'].replace('\n',' ')[:40]+', '+q['licence'],page=q['page'])
for n,q in C.items():
    f=f'photos/{n}.jpg'
    if not os.path.exists(f): continue
    im=Image.open(f).convert('RGB')
    if n=='etiquette_nec':
        ImageDraw.Draw(im).rectangle((1622,974,2114,1116),fill=(222,205,190))
        ok('etiquette_nec2',im.crop((900,920,2640,1899)).resize((2600,1463),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,60,2)),q)
    if n=='etiquette_hp':   # haut de l'étiquette seulement : le numéro de série est plus bas
        w,h=im.size;x0,y0=int(.06*w),int(.07*h);im=im.crop((x0,y0,x0+int(.86*w),y0+int(.86*w*9/16)))
    if n=='etiquette_lenovo':
        w,h=im.size;x0,y0=int(.09*w),int(.133*h);r=(int(.56*w),int(.28*h),w*2//3,int(.6*h));im.paste(im.crop(r).filter(ImageFilter.GaussianBlur(w//60)),r[:2]);im=im.crop((x0,y0,x0+int(.8*w),y0+int(.8*w*9/16)))
    ok(n,im,q)
json.dump(O,open('assets/credits.json','w'),ensure_ascii=False,indent=1);print(len(O),*O)
