# photos/*.jpg + photos/credits.json -> assets/p_*.jpg en 16/9 + assets/credits.json. R : nom=(x0,y0,x1) gardés
import json
from PIL import Image
C=json.load(open('photos/credits.json'));O={}
for n,q in C.items():
    x0,y0,x1=q['cadre'];im=Image.open(f'photos/{n}.jpg').convert('RGB');w,h=im.size;L=(x1-x0)*w;H=L*9/16;y=max(0,min(y0*h,h-H))
    if x0<0:o=Image.new('RGB',(int(L),int(H)),im.getpixel((3,3)));o.paste(im,(int(-x0*w),int(-y0*h)));im=o
    else:im=im.crop((int(x0*w),int(y),int(x1*w),int(y+H)))
    im.resize((2400,1350) if L>1900 else (1920,1080),Image.LANCZOS).save(f'assets/p_{n}.jpg',quality=92);O['p_'+n]=dict(titre=q['titre'],musee=q['auteur']+', '+q['licence'],page=q['page'])
json.dump(O,open('assets/credits.json','w'),ensure_ascii=False,indent=1);print(len(O),'photos')
