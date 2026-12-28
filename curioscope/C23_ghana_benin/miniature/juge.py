# planche à taille téléphone (168 px) : candidates à côté des trois miniatures précédentes
from PIL import Image
import sys
C=sys.argv[2:];P=['../C19_septante/miniature/C19_septante.jpg','../C20_japon/miniature/C20_japon.jpg','../C21_madagascar/miniature/C21_madagascar.jpg']
import os;P=[p if os.path.exists(p) else '../../cabinet/miniatures_recentes/'+os.path.basename(p) for p in P]
L=[*C,*P];o=Image.new('RGB',(4*188+20,((len(L)+3)//4)*116+20),(15,15,15))
for i,f in enumerate(L):o.paste(Image.open(f).convert('RGB').resize((168,94),Image.LANCZOS),(20+i%4*188,20+i//4*116))
o.save(sys.argv[1])
