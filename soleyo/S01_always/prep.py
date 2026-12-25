# photos (Wikimedia Commons) -> images 1920x1080 : plein cadre, ou photo encadrée sur fond flou
import sys,os
from PIL import Image,ImageFilter,ImageEnhance,ImageOps,ImageDraw
I=sys.argv[1]
def cadre(src,out,x=.5,h=.84,crop=None,bri=.42,rot=0):
    im=ImageOps.exif_transpose(Image.open(f'{I}/{src}')).convert('RGB')
    if crop: im=im.crop([int(crop[0]*im.width),int(crop[1]*im.height),int(crop[2]*im.width),int(crop[3]*im.height)])
    bg=ImageOps.fit(im,(1920,1080),centering=(.5,.35)).filter(ImageFilter.GaussianBlur(38)); bg=ImageEnhance.Brightness(bg).enhance(bri)
    H=int(1080*h); w=int(im.width*H/im.height); im=im.resize((w,H),Image.LANCZOS); m=16
    c=Image.new('RGBA',(w+2*m,H+2*m),(240,236,226,255)); c.paste(im,(m,m)); c=c.rotate(rot,Image.BICUBIC,expand=True)
    s=Image.new('RGBA',(1920,1080),(0,0,0,0)); px,py=int(1920*x-c.width/2),(1080-c.height)//2
    a=Image.new('RGBA',c.size,(0,0,0,190)); a.putalpha(c.getchannel('A').point(lambda v:int(v*.75))); s.paste(a,(px+14,py+18)); s=s.filter(ImageFilter.GaussianBlur(20))
    bg=bg.convert('RGBA'); bg.alpha_composite(s); bg.paste(c,(px,py),c); bg.convert('RGB').save(f'assets/{out}.jpg',quality=93)
def plein(src,out,c=(.5,.5),crop=None):
    im=ImageOps.exif_transpose(Image.open(f'{I}/{src}')).convert('RGB')
    if crop: im=im.crop([int(crop[0]*im.width),int(crop[1]*im.height),int(crop[2]*im.width),int(crop[3]*im.height)])
    ImageOps.fit(im,(2304,1296),Image.LANCZOS,centering=c).save(f'assets/{out}.jpg',quality=93)
def scene(src,out,x,h,y=1.0,bri=.8):  # photo sur fond noir : fondue dans le noir (concert)
    im=ImageOps.exif_transpose(Image.open(f'{I}/{src}')).convert('RGB'); H=int(1080*h); w=int(im.width*H/im.height); im=im.resize((w,H),Image.LANCZOS)
    m=Image.new('L',(w,H),0); ImageDraw.Draw(m).rectangle((70,50 if h<1 else -99,w-70,H+99),fill=255); m=m.filter(ImageFilter.GaussianBlur(36))
    bg=ImageEnhance.Brightness(ImageOps.fit(im,(1920,1080)).filter(ImageFilter.GaussianBlur(60))).enhance(.1); bg.paste(im,(int(1920*x-w/2),int((1080-H)*y)),m); bg.save(f'assets/{out}.jpg',quality=93)
L=[
 (scene,'2323841475.jpg','p_whit94',dict(x=.66,h=1.35,y=.0)),
 (scene,'2309670833.jpg','p_whit86',dict(x=.34,h=1.2,y=.0)),
 (scene,'2310475988.jpg','p_whit99',dict(x=.65,h=1.25,y=.0)),
 (cadre,'3563864650.jpg','p_dolly88',dict(x=.32,h=.8)),
 (cadre,'14997953927.jpg','p_costner',dict(x=.7,h=.84)),
 (plein,'27013642161.jpg','p_opry',dict(c=(.5,.5))),
 (plein,'27048895946.jpg','p_opry2',dict(c=(.5,.5))),
 (plein,'17325220426.jpg','p_opry_salle',dict(c=(.5,.6))),
 (plein,'27048715986.jpg','p_opry_entree',dict(c=(.5,.4))),
 (plein,'824922457.jpg','p_graceland',dict(c=(.5,.5))),
 (plein,'149318469.jpg','p_graceland2',dict(c=(.5,.6))),
 (plein,'8384042526.jpg','p_elvis_costumes',dict(c=(.5,.5))),
 (plein,'1812306889.jpg','p_ryman',dict(c=(.5,.5))),
 (cadre,'Elvis_Presley_promoting_Jailhouse_Rock.jpg','p_elvis',dict(x=.7,crop=(.2,.0,.8,.56))),
 (cadre,'Elvis_Presley_and_Colonel_Tom_Parker_1969.jpg','p_parker',dict(x=.6,h=.8)),
 (scene,'Whitney_Houston_Welcome_Heroes_7.JPEG','p_whit91b',dict(x=.34,h=1.7,y=.3)),
 (scene,'Whitney_Houston_cropped3.JPEG','p_whit91',dict(x=.3,h=1.25,y=.1)),
 (plein,'Young-Dolly-Parton_higher_quality_scan_cropped.jpg','p_dollyjean',dict(c=(.5,.38))),
 (cadre,'Young-Dolly-Parton_higher_quality_scan_cropped.jpg','p_dollyjean2',dict(x=.7)),
 (cadre,'Dolly_Parton_-_RCA_Press_Photo_1970_cropped.jpg','p_dolly70',dict(x=.3)),
 (plein,'Dolly_Parton_-_RCA_Press_Photo_1970_cropped.jpg','p_dolly70b',dict(c=(.5,.3))),
 (plein,'Porter_Wagoner_and_Dolly_Parton_1969.jpg','p_duo69',dict(c=(.5,.1))),
 (cadre,'Porter_Wagoner_and_Dolly_Parton_1969.jpg','p_duo69b',dict(x=.5,h=.9)),
 (cadre,'Porter_Wagoner_and_Dolly_Parton_1969.jpg','p_porter',dict(x=.7,crop=(.2,.06,.56,.45))),
 (cadre,'Porter_Wagoner_and_Dolly_Parton,_1971_cropped.png','p_duo71',dict(h=.72,rot=-2)),
 (cadre,'Porter_Wagoner_3467619052_cropped.jpg','p_porter_vieux',dict(x=.3,h=.78)),
 (cadre,'Dolly_Parton_in_Nashville_april_2005.jpg','p_dolly05',dict(x=.68,h=.88)),
 (plein,'Dolly_Parton_in_Nashville_april_2005.jpg','p_dolly05b',dict(c=(.5,.12))),
]
for f,s,o,k in L:
    try: f(s,o,**k)
    except Exception as e: print('✗',s,e)
# captures : on retire les publicités sur les côtés
for n,b in {'d_crying_titre':(200,60,1420,880),'d_car_titre':(120,690,1420,1290),'d_house_titre':(0,0,1700,740),'d_10m_titre':(0,0,1420,756)}.items():
    im=Image.open(f'assets/{n}.png'); im.crop(b).save(f'assets/{n[:-6]}_t.png')
