# images ajoutées après coup (NASA : domaine public ; Art Institute of Chicago : CC0) -> assets/p_*.jpg
import json,sys,urllib.request as u,io
from PIL import Image
from concurrent.futures import ThreadPoolExecutor as X
A='https://www.artic.edu/iiif/2/%s/full/1686,/0/default.jpg'
R=json.load(open(sys.argv[1]));C=json.load(open('assets/credits.json'))
N=dict(pilote=(4,.3),secours=(5,.5),fruit=(8,.7),foret=(17,.7),salon=(15,.5),londres=(23,.5),paysans=(42,.45,(.08,.08,.92,.8)))
def f(k):
    i,cy,*b=N[k];s,q,id,t,l=R[i]
    g=lambda a:Image.open(io.BytesIO(u.urlopen(u.Request(a.replace(' ','%20').replace('http:','https:'),headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read())).convert('RGB')
    if s=='nasa':
        for z in('~large.jpg','~orig.jpg','~medium.jpg'):
            try:a=g(l.split('~')[0]+z);break
            except Exception:pass
    else:a=g(l.replace('/400,/','/1686,/'))
    if b:w,h=a.size;q=b[0];a=a.crop((int(q[0]*w),int(q[1]*h),int(q[2]*w),int(q[3]*h)))
    s0=a.size;r=max(2560/a.width,1440/a.height);a=a.resize((round(a.width*r),round(a.height*r)),3);x=(a.width-2560)//2;y=int((a.height-1440)*cy);a.crop((x,y,x+2560,y+1440)).save(f'assets/p_{k}.jpg',quality=92)
    if s=='nasa':return k,s0,dict(titre=t,date='2025',artiste='NASA',musee='NASA',licence='domaine public')
    t,d,ar=t.split(' | ');return k,s0,dict(titre=t,date=d,artiste=ar,musee='Art Institute of Chicago',licence='CC0 / domaine public')
for k,s0,c in X(7).map(f,N):print(k,s0);C['p_'+k]=c
json.dump(C,open('assets/credits.json','w'),ensure_ascii=False,indent=1)
# écureuil : détail de la marge d'un psautier (Cleveland, CC0), recadré avec : convert 13.jpg -crop 1150x647+118+2395 -resize 2560x1440!
C['p_ecureuil']=dict(titre="Psautier, bordure à l'écureuil (détail)",date='vers 1524',artiste='',musee='Cleveland Museum of Art',licence='CC0 / domaine public')
json.dump(C,open('assets/credits.json','w'),ensure_ascii=False,indent=1)
