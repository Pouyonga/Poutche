# vraies pages de rapports (PDF) -> assets/<nom>.png + position de la phrase surlignée. python3 pages.py [nom…]
import sys,json,fitz
from PIL import Image,ImageDraw,ImageChops
U=dict(meti0325='https://jcsc.or.jp/wpjcsc/wp-content/uploads/2015/09/gov110328.pdf',fdma='https://www.fdma.go.jp/disaster/higashinihon/item/higashinihon001_23_03-08.pdf',muroran='https://muroran-it.repo.nii.ac.jp/record/8647/files/201209_72.pdf',oshima='http://www2.iee.or.jp/~fms/tech_a/ahee/newsletters/pdf/n83.pdf',kajima2016='https://kitakyushu.repo.nii.ac.jp/record/110/',occto_103='https://www.occto.or.jp/assets/iinkai/kouikikeitouseibi/103/seibi_103_04_01.pdf',sakuma='',jr='')
# nom : (pdf, page, phrase, x0, x1 de la bande gardée, 0 à 1)
Q=dict(
 r_manque=('meti0325',0,['約 1,000 万 kW','約1,000 万 kW','約 1,000 万','1,000 万 kW','1,000'],0,1),
 r_trois=('meti0325',0,['最大３時間','最大 3 時間','３時間'],0,1),
 r_tokyo=('meti0325',1,['東京２３区','東京 23 区','東京23区'],0,1),
 r_dix=('fdma',3,['最終的に計10'],0,1),
 r_reacteur=('muroran',2,['一基分相当','原子力発電所の一基分'],0,1),
 r_osaka=('oshima',1,['125 Hz','125 Hz，30 kW'],0,1),
 r_kyushu=('kajima2016',11,['閣議決定が行'],0,1),
 r_fini=('kajima2016',17,['漸く完了した'],0,.5),
 r_2031=('occto_103',2,['2031年11月'],.42,1),
 r_300=('occto_103',2,['300万kW','300万'],0,.7),
 r_sakuma=('sakuma',0,['世界初の電気事業用周波数変換設備','世界初'],0,1),
 r_jr=('jr',0,['全線にわたって周波数６０Ｈｚ','全線にわたって周波数'],0,1),
)
for n,(f,pg,ph,a,b) in Q.items():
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
