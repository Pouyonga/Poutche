# Pose le texte. usage : python3 piege_texte.py rendu.png sortie.jpg 150 1  (1 = bandeau blanc, 0 = bandeau bleu)
import sys;from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
FD,FT=[((11,79,214,255),'white'),((255,255,255,255),(8,60,175))][int(sys.argv[4])]
im=Image.open(sys.argv[1]).convert('RGB').resize((1280,720),Image.LANCZOS)
im=ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.12)).enhance(1.15)
f=ImageFont.truetype('/home/user/Poutche/miniatures/polices/Anton-Regular.ttf',3*int(sys.argv[3]));t="L’APPÂT ?"
b=f.getbbox(t);w,h=b[2]-b[0],b[3]-b[1];q=Image.new('RGBA',(w+192,h+132),FD);ImageDraw.Draw(q).text((96-b[0],60-b[1]),t,font=f,fill=FT)
q=q.rotate(2.5,expand=True,resample=Image.BICUBIC);q=q.resize((q.width//3,q.height//3),Image.LANCZOS);x,y=34,720-q.height-22
o=Image.new('RGBA',im.size);o.paste((0,0,0,190),(x+4,y+12),q.split()[3]);im.paste(o.filter(ImageFilter.GaussianBlur(12)),(0,0),o.filter(ImageFilter.GaussianBlur(12)))
im.paste(q,(x,y),q);im.save(sys.argv[2],quality=94)
