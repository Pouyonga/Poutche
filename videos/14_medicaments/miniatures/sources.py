# Sources des miniatures : plaquette détourée (photo The Drug Users Bible, CC BY 2.0), flammes Mixkit, pharmacie (flightlog, CC BY 2.0)
import sys,subprocess
from PIL import Image,ImageDraw,ImageFilter,ImageChops,ImageEnhance
im=Image.open(sys.argv[1]).convert('RGB').crop((0,0,1152,1080)); D='../../miniatures/sources/'
# efface le numéro de lot et la date imprimés dans l'alu (texture recopiée du bord bas)
pa=im.crop((1026,716,1092,836)); m=Image.new('L',pa.size,0); ImageDraw.Draw(m).rectangle((9,14,57,106),fill=255); m=m.filter(ImageFilter.GaussianBlur(6))
for y in range(640,200,-78): im.paste(pa,(1026-int((716-y)*.045),y),m)
im.save('assets/ph_entamee.jpg',quality=94)
P=[(135,215),(140,175),(160,145),(195,132),(470,118),(700,112),(1035,124),(1068,136),(1084,165),(1100,420),(1119,825),(1108,850),(1082,861),(600,878),(135,886),(105,872),(84,845),(82,815),(105,520)]
k=Image.new('L',(1152*2,1080*2),0); ImageDraw.Draw(k).polygon([(x*2,y*2) for x,y in P],fill=255); k=k.resize((1152,1080),Image.LANCZOS).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.2))
b=ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.25)).enhance(1.12); b.putalpha(k); b=b.crop((70,100,1130,900)); b.save('miniatures/plaquette.png')
def fl(clip,t,f):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',f'assets/v_{clip}.mp4','-frames:v','1',f],check=True); return Image.open(f).convert('RGB')
F=fl('flammes2',1,'/tmp/f1.png').resize((1280,720)); G=fl('flammes',9,'/tmp/f2.png').resize((1280,720))
def pose(bg,larg,ang,x,y,ombre=True):
    q=b.resize((larg,int(larg*b.height/b.width)),Image.LANCZOS).rotate(ang,expand=True,resample=Image.BICUBIC)
    if ombre:
        o=Image.new('RGBA',bg.size,(0,0,0,0)); o.paste((0,0,0,210),(x+10,y+16),q.getchannel('A')); bg=Image.alpha_composite(bg.convert('RGBA'),o.filter(ImageFilter.GaussianBlur(14)))
    bg=bg.convert('RGBA'); bg.alpha_composite(q,(x,y)); return bg.convert('RGB')
# A : la plaquette dans les flammes
a=pose(ImageEnhance.Brightness(F).enhance(1.0),760,-9,585,-45)
bas=ImageChops.screen(a,G); mk=Image.linear_gradient('L').resize((1280,720)).point(lambda v:max(0,min(255,int((v-105)*2.6))))
Image.composite(bas,a,mk).save(D+'medicaments_feu.jpg',quality=94)
# C : la plaquette devant une pharmacie
c=Image.open('assets/ph_pharma.jpg').convert('RGB'); s=1500/c.width; c=c.resize((1500,int(c.height*s))).crop((110,230,1390,950)) if c.height*s>950 else c.resize((1280,720))
pose(c,640,8,640,210).save(D+'medicaments_pharmacie.jpg',quality=94)
# B : deux plaquettes de 10, soit une boîte de 20, sur fond clair
g=Image.linear_gradient('L').resize((1280,720)); w=Image.composite(Image.new('RGB',(1280,720),(120,190,160)),Image.new('RGB',(1280,720),(236,250,243)),g)
w=pose(w,640,14,640,-60); pose(w,700,-7,600,235).save(D+'medicaments_vingt.jpg',quality=94)
