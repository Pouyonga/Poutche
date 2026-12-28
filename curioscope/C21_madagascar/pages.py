# vraies pages de rapports (PDF) -> assets/<nom>.png + position de la phrase surlignée. python3 pages.py [nom…]
import sys,json,fitz
from PIL import Image,ImageDraw,ImageChops
U=dict(adelaar16='https://tufs.repo.nii.ac.jp/record/1402/files/04Adelaar.pdf',blench='https://sil-philippines-languages.org/ical/papers/Blench-Malagasy%20animal%20names.pdf')
PP=lambda t:next(i for i,p in enumerate(fitz.open('sources/blench.pdf')) if p.search_for(t))
Q=dict(
 r_avent=('adelaar16',8,['joined the maritime adventures']),
 r_poule=('blench',PP('cannot be definitely assigned'),['cannot be definitely assigned to Bantu or Austronesian']),
 r_omby=('blench',PP('anghombe'),['< Coastal Bantu']),
 r_malais=('adelaar16',4,['actively involved in maritime contacts with East Africa']),
 r_est=('adelaar16',8,['A settlement of Madagascar from East Africa']),
 r_gram=('adelaar16',9,['grammar where Bantu influence made itself']),
)
a,b=0,1
for n,(f,pg,ph) in Q.items():
    if sys.argv[1:] and n not in sys.argv[1:]:continue
    d=fitz.open(f'sources/{f}.pdf');p=d[pg];W,H=p.rect.width,p.rect.height;R=[]
    for q in ph:
        R=p.search_for(q)
        if R:break
    if not R:print('introuvable',n,p.get_text()[:60].replace('\n',' '));continue
    r=R[0]
    if n=='r_manque':w=r.width;r=fitz.Rect(r.x0-.45*w,r.y0,r.x1+1.2*w,r.y1);R=[r]   # « environ 10 millions de kW » en entier
    # colonne : blocs de texte proches
    B=[x for x in p.get_text('blocks') if x[6]==0 and x[0]<=r.x0+1 and x[2]>=r.x1-1 and x[1]<=r.y1 and x[3]>=r.y0]
    x0,x1=(min(x[0] for x in B),max(x[2] for x in B)) if B else (0,W)
    if (x1-x0)<W*.3:x0,x1=max(0,r.x0-W*.25),min(W,r.x1+W*.25)
    if (a,b)!=(0,1):x0,x1=a*W,b*W
    m=(x1-x0)*(.06 if n=='r_dix' else .035);x0=max(0,x0-m);x1=min(W,x1+m);L=x1-x0;h=L*760/1640;y0=max(0,min(H-h,(r.y0+r.y1)/2-h*.5));k=2300/L
    px=p.get_pixmap(matrix=fitz.Matrix(k,k),clip=fitz.Rect(x0,y0,x1,y0+h));im=Image.frombytes('RGB',(px.width,px.height),px.samples)
    o=Image.new('RGB',im.size,'white');g=ImageDraw.Draw(o)
    S=[z for z in R if abs(z.y0-r.y0)<(r.y1-r.y0)*2][:1]
    for z in S:g.rectangle([(z.x0-x0)*k-4,(z.y0-y0)*k,(z.x1-x0)*k+4,(z.y1-y0)*k],fill=(255,194,176))
    for q in range(64):   # bas et haut de page en fondu : pas de ligne tranchée
        fo=q/64
        for yy in (q,im.size[1]-1-q):
            l=im.crop((0,yy,im.size[0],yy+1));im.paste(Image.blend(Image.new('RGB',l.size,'white'),l,fo),(0,yy))
    ImageChops.multiply(im,o).save(f'assets/{n}.png')
    json.dump(dict(hl=dict(x=(r.x0-x0)/L,y=(r.y0-y0)/h,w=(r.x1-r.x0)/L,h=(r.y1-r.y0)/h),url=U[f],page=pg+1,vraie_capture=True),open(f'assets/{n}.json','w'));print(n,im.size)
