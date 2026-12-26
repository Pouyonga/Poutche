# avion vu de dos (Mixkit 7477, image à 4 s) : détourage, aile complétée, train d'atterrissage retiré, lumière d'orage
# usage : python3 avion.py image.png sortie.png
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from rembg import remove,new_session
i=Image.open(sys.argv[1]).convert('RGB');a=np.asarray(remove(i,session=new_session('isnet-general-use')).getchannel('A')).astype(float)
a=np.clip((a-60)/150,0,1)*255;al=Image.fromarray(a.astype('uint8'));d=ImageDraw.Draw(al)
d.polygon([(330,386),(400,386),(470,387),(530,388),(532,470),(420,440),(340,410)],fill=255)
d.polygon([(714,494),(719,480),(780,465),(822,454),(831,470),(836,500),(850,600),(700,600)],fill=0)
d.polygon([(527,494),(520,480),(468,467),(443,462),(442,480),(430,502),(414,518),(410,600),(530,600)],fill=0)
d.rectangle((596,488,690,530),fill=0);d.rectangle((0,0,200,300),fill=0)
al=al.filter(ImageFilter.MinFilter(3)).resize((2560,1440),3).filter(ImageFilter.GaussianBlur(1.6))
c=np.asarray(i.resize((2560,1440),3).filter(ImageFilter.UnsharpMask(3,110,2))).astype(float)/255
c=np.clip((c-.2)/.8,0,1)**1.5*np.array([.80,.92,1.06])   # contraste et teinte froide
o=Image.fromarray((np.clip(c,0,1)*255).astype('uint8'));o.putalpha(al);o.save(sys.argv[2])
