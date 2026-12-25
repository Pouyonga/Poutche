# Pose le bandeau blanc de la chaîne. usage : python3 texte.py rendu.png sortie.jpg "ENCORE ?" "#0a4bd0" 150
import sys,os;from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
E,S,t,c,z=sys.argv[1:6];D=os.path.dirname(os.path.abspath(__file__))
f=next(p for p in(D+'/Anton-Regular.ttf',D+'/../polices/Anton-Regular.ttf') if os.path.exists(p))
im=Image.open(E).convert('RGB').resize((1280,720),Image.LANCZOS);im=ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.12)).enhance(1.15)
f=ImageFont.truetype(f,3*int(z));b=f.getbbox(t);q=Image.new('RGBA',(b[2]-b[0]+192,b[3]-b[1]+132),(255,255,255,255));ImageDraw.Draw(q).text((96-b[0],60-b[1]),t,font=f,fill=c)
q=q.rotate(2.5,expand=True,resample=Image.BICUBIC);q=q.resize((q.width//3,q.height//3),Image.LANCZOS);x,y=34,698-q.height
o=Image.new('RGBA',im.size);o.paste((0,0,0,190),(x+4,y+12),q.split()[3]);o=o.filter(ImageFilter.GaussianBlur(12));im.paste(o,(0,0),o);im.paste(q,(x,y),q);im.save(S,quality=94)
