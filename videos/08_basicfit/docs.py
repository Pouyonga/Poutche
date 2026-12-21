# Captures officielles + position des passages à entourer. usage : python3 docs.py <dossier des PDF et de la capture du site>
import sys,json,fitz
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
S=sys.argv[1]
def cap(nom,pdf,page,clip,hl,z=3,jaune=True):
    """clip et hl en points PDF ; hl : texte(s) à chercher dans le clip, ou rectangle"""
    d=fitz.open(f'{S}/{pdf}'); p=d[page-1]; c=fitz.Rect(clip) if clip else p.rect
    if isinstance(hl,(str,list)):
        r=fitz.Rect()
        for t in ([hl] if isinstance(hl,str) else hl):
            q=[x for x in p.search_for(t) if x.intersects(c)]
            if not q: print('!!',nom,'introuvable :',t); continue
            for x in q:
                r|=x
                if jaune: a=p.add_highlight_annot(x); a.set_colors(stroke=(1,.93,.45)); a.update()
    else: r=fitz.Rect(hl)
    p.get_pixmap(matrix=fitz.Matrix(z,z),clip=c).save(f'assets/{nom}.png')
    json.dump({'hl':{'x':(r.x0-c.x0)/c.width,'y':(r.y0-c.y0)/c.height,'w':r.width/c.width,'h':r.height/c.height}},open(f'assets/{nom}.json','w'))
    print(nom,[round(v) for v in c],[round(v) for v in r])
if __name__=='__main__':
    d=fitz.open(f'{S}/ip.pdf'); print(d[7].rect); 
    for t in ('SLEEPING MEMBER DEVELOPMENT','Sleeping members are defined','11.1%','14.9%','Frictionless'): print(t,d[7].search_for(t))
    for t in ('zero incremental cost','Every additional member','cost, enhancing','€300','> €150M'): print(t,d[30].search_for(t))
    print(d[4].search_for('3,035'),d[26].search_for('1500 members'),d[26].search_for('Superior club'))
    a=fitz.open(f'{S}/ar.pdf')
    for t in ('Visits per member per week','key to this is','Our retention department','three full-time','a relatively low cost','tennis','1.33 million per club','Net profit','Total revenue'):
        for i in range(len(a)):
            q=a[i].search_for(t)
            if q and i<125: print(t,i+1,a[i].rect[2:],[[round(v) for v in x] for x in q][:3])
    g=fitz.open(f'{S}/gym.pdf'); print(g[0].rect,g[0].search_for('Paying Not to Go to the Gym'),g[0].search_for('4.3 times'),g[0].search_for('Second, consumers'))
    print('---')
    B='ip.pdf'
    cap('doc_dormants',B,8,(48,40,958,525),(565,322,850,492),2.6,False)
    cap('doc_dormants_def',B,8,(48,40,958,525),'* Sleeping members are defined as members who have not visited a club in more than 6 months',5)
    cap('doc_zero',B,31,(48,40,955,475),'zero incremental cost',2.6,False)
    cap('doc_zero2',B,31,(48,40,955,475),(808,420,950,472),2.6,False)
    cap('doc_150',B,31,(48,340,955,475),(776,374,944,420),2.6,False)
    cap('doc_club',B,5,(48,40,912,500),(284,150,462,392),2.6,False)
    cap('doc_1500',B,27,(180,140,860,500),['Superior club','economics: cash','flow breakeven at','1500 members per'],2.6)
    A='ar.pdf'
    cap('doc_visites',A,64,(45,150,420,248),(50,196,416,210),5,False)
    cap('doc_retention',A,22,(45,435,425,545),['possible and key to this is','to get members to visit a club on a regular basis'],5)
    cap('doc_staff',A,18,(430,218,815,305),['at a relatively low cost with approximately three full-time equivalents (FTEs)'],5)
    cap('doc_net',A,20,(45,180,420,440),(50,422,415,436),5,False)
    cap('doc_etude','gym.pdf',1,(20,15,425,222),'Paying Not to Go to the Gym',5)
    im=Image.open(f'{S}/home_full.png').convert('RGB'); y0=3050
    def prix(nom,box,hl):
        im.crop((box[0]*2,y0+box[1]*2,box[2]*2,y0+box[3]*2)).save(f'assets/{nom}.png'); w,h=box[2]-box[0],box[3]-box[1]
        json.dump({'hl':{'x':(hl[0]-box[0])/w,'y':(hl[1]-box[1])/h,'w':(hl[2]-hl[0])/w,'h':(hl[3]-hl[1])/h}},open(f'assets/{nom}.json','w'))
    prix('doc_52',(130,50,1270,640),(392,246,1008,268))
    prix('doc_4sem',(130,280,1270,560),(178,360,426,400))
    prix('doc_gel',(130,640,1270,1000),(178,890,480,955))
    prix('doc_flex',(330,50,1070,430),(700,192,812,240))
