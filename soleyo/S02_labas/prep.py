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
CO='Couloir_Station_Châtelet_Métro_Paris_-_Paris_I_(FR75)_-_2026-03-10_-_'
L=[
 (plein,'Quai_de_Valmy_at_night,_Paris,_2016.jpg','p_valmy',dict(c=(.5,.4))),
 (plein,'Canal_Saint_Martin_de_nuit_à_Paris.jpg','p_canalnuit',{}),
 (plein,'Canal_Saint_Martin_-_Paris_X_(FR75)_-_2026-12-07_-_1.jpg','p_canal',dict(c=(.5,.5))),
 (plein,CO+'1.jpg','p_couloir',dict(c=(.5,.45))),
 (plein,CO+'16.jpg','p_couloir2',dict(c=(.5,.45))),
 (plein,'Gare_Châtelet_Halles_Paris_1.jpg','p_halles1',{}),
 (plein,'Gare_Châtelet_Halles_Paris_3.jpg','p_halles3',{}),
 (plein,'Gare_Châtelet_Halles_Paris_5.jpg','p_halles5',{}),
 (plein,'Chatelet_les_Halles_-_les_escaliers_mécaniques.jpg','p_escal',dict(c=(.5,.4))),
 (plein,'Riverside_-_Isleworth_-_London,_UK_-_DSC07239.jpg','p_isle',{}),
 (plein,'Church_Street,_Isleworth_-_geograph.org.uk_-_4605739.jpg','p_isle2',dict(c=(.5,.6))),
 (plein,'Sundown_Gampaha.jpg','p_sri',dict(c=(.5,.6))),
 (plein,'Gampaha,_Sri_Lanka_-_panoramio_(5).jpg','p_sri2',dict(c=(.5,.5))),
 (cadre,'Céline_Dion_2012.jpg','p_celine',dict(x=.7,crop=(0,0,1,.75))),
 (scene,'gold2002.jpg','p_gold',dict(x=.68,h=1.25,y=.35)),
 (scene,'gold2002.jpg','p_gold2',dict(x=.28,h=1.9,y=.2)),
 # photos envoyées par le créateur (droits réservés) : toujours encadrées, petites, créditées
 (cadre,'sir_duo.jpg','p_sirduo',dict(x=.66,h=.78)),
 (cadre,'sir_sourire.jpg','p_sirsourire',dict(x=.64,h=.72)),
 (cadre,'sir_clip1.jpg','p_sirclip1',dict(x=.5,h=.66)),
 (cadre,'sir_clip2.jpg','p_sirclip2',dict(x=.62,h=.66)),
 (cadre,'sir_guitare.jpg','p_sirguitare',dict(x=.66,h=.72)),
]
for f,s,o,k in L:
    try: f(s,o,**k)
    except Exception as e: print('✗',s,e)
Image.open('../../videos/01_costco/assets/p_caddie.jpg').convert('RGB').save('assets/p_caddie.jpg',quality=92)
