import sys,json,glob,os
from PIL import Image,ImageDraw,ImageFont
r=sys.argv[1];only=sys.argv[2].split(',') if len(sys.argv)>2 else None
V='/tmp/claude-0/s/122503316524/scratchpad/repo/videos/'
T={'parfums':('19',"Montblanc, Lacoste, Jimmy Choo : ils ne fabriquent pas leur parfum"),'ikea':('20',"IKEA : pourquoi vous repartez avec plus que prévu"),'ecoles':('22',"Écoles privées à but lucratif : où part vraiment votre argent ?"),'tesla':('24',"Tesla baisse ses prix : ce que perd la vôtre"),'ubereats':('25',"Uber Eats : pourquoi votre burger coûte plus cher qu'au comptoir"),'assurance':('28',"Assurance téléphone : ce que le vendeur ne vous dit pas"),'lunettes':('31',"Ray-Ban, Prada, Oakley : à qui achetez-vous vraiment vos lunettes ?"),'temu':('32',"Temu : ce que l'Europe a trouvé dans les colis")}
F=ImageFont.truetype('sources/Anton-Regular.ttf',26);O=f'jury_{r}';os.makedirs(O,exist_ok=True);K={}
for n,(i,(c,t)) in enumerate(T.items()):
    if only and i not in only: continue
    o=[('ancienne',glob.glob(V+c+'_*/miniatures/V*-miniature.jpg')[0]),('version',f'out/{i}.jpg')]
    if (n+len(r))%2:o.reverse()
    K[i]=[x[0] for x in o];s=Image.new('RGB',(1320,590),'#0f0f0f');d=ImageDraw.Draw(s)
    for k,(a,p) in enumerate(o):
        j=Image.open(p).convert('RGB');s.paste(j.resize((640,360),1),(10+660*k,50));s.paste(j.resize((168,94),1),(10+660*k,425));d.text((10+660*k,8),'Option '+'AB'[k],fill='white',font=F)
    d.text((10,540),t,fill='white',font=F);s.save(f'{O}/{i}.png')
json.dump(K,open(f'cle_{r}.json','w'));print(K)
