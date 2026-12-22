# Captures des transcriptions officielles de Nike (PDF, site investisseurs), phrase surlignée. usage : python3 docs.py <dossier des PDF>
import sys,json,fitz
S=sys.argv[1]
def cap(nom,pdf,debut,fin,av=70,ap=70):
    d=fitz.open(f'{S}/{pdf}.pdf')
    for p in d:
        a=p.search_for(debut)
        if not a: continue
        b=[x for x in p.search_for(fin) if x.y0>=a[0].y0-2]
        if not b: continue
        y0,y1=a[0].y0,b[0].y1; r=fitz.Rect()
        for w in [fitz.Rect(l['bbox']) for bl in p.get_text('dict')['blocks'] for l in bl.get('lines',[])]:
            if w.y0>=y0-3 and w.y1<=y1+3 and w.width>5:
                x=fitz.Rect(max(w.x0,a[0].x0) if abs(w.y0-y0)<5 else w.x0,w.y0,min(w.x1,b[0].x1) if abs(w.y1-y1)<5 else w.x1,w.y1)
                if x.width<=2: continue
                h=p.add_highlight_annot(x); h.set_colors(stroke=(1,.93,.35)); h.update(); r|=x
        c=fitz.Rect(40,max(0,y0-av),p.rect.width-40,min(p.rect.height,y1+ap))
        p.get_pixmap(matrix=fitz.Matrix(4.2,4.2),clip=c).save(f'assets/{nom}.png')
        json.dump({'hl':{'x':(r.x0-c.x0)/c.width,'y':(r.y0-c.y0)/c.height,'w':r.width/c.width,'h':r.height/c.height},'source':pdf},open(f'assets/{nom}.json','w')); print(nom,'page',p.number+1); return
    print('!!',nom)
cap('t_sport','Q2FY25','We lost our obsession with sport','with sport'); cap('t_promo','Q2FY25','The result is we','push model')
cap('t_5050','Q2FY25','Entering the year','sales'); cap('t_classic','Q3FY25','It will take time to reach the volume','indexed on')
cap('t_30j','Q3FY25','went from over 30 promotional','days to zero'); cap('t_milliard','Q4FY25','accelerated to more than 30%','headwind to revenue')
