# Captures des PDF officiels (BNP Paribas, OTB), phrase surlignée
import json,fitz,re
def cap(nom,pdf,debut,fin,av=60,ap=60,x0=None,x1=None,titre=False):
    d=fitz.open(f'sec/{pdf}.pdf')
    for p in d:
        a=p.search_for(debut)
        if not a: continue
        b=[x for x in p.search_for(fin) if x.y0>=a[0].y0-2]
        if not b: continue
        y0,y1=a[0].y0,b[0].y1; X0=x0 or 40; X1=x1 or p.rect.width-40; r=fitz.Rect()
        for l in [l for bl in p.get_text('dict')['blocks'] for l in bl.get('lines',[])]:
            w=fitz.Rect(l['bbox'])
            if w.y0>=y0-3 and w.y1<=y1+3 and w.width>5 and w.x0>=X0-5 and w.x1<=X1+5 and not titre:
                x=fitz.Rect(max(w.x0,a[0].x0) if abs(w.y0-y0)<5 else w.x0,w.y0,min(w.x1,b[0].x1) if abs(w.y1-y1)<5 else w.x1,w.y1)
                if x.width<=2: continue
                h=p.add_highlight_annot(x); h.set_colors(stroke=(1,.93,.35)); h.update(); r|=x
        if titre: r=a[0]
        c=fitz.Rect(X0,max(0,y0-av),X1,min(p.rect.height,y1+ap)); z=2200/c.width
        p.get_pixmap(matrix=fitz.Matrix(z,z),clip=c).save(f'assets/{nom}.png')
        json.dump({'hl':{'x':(r.x0-c.x0)/c.width,'y':(r.y0-c.y0)/c.height,'w':r.width/c.width,'h':r.height/c.height},'source':pdf},open(f'assets/{nom}.json','w')); print(nom,'page',p.number+1,[round(v) for v in p.rect]); return
    print('!!',nom)
cap('d_bnp','bnp_4t25-cp','ce trimestre est marqu','non rémunérés',60,50)
cap('d_bnp_titre','bnp_4t25-cp','RESULTATS DU QUATRIEME','Paris, le 5',50,330,titre=True)
cap('d_bnp3','bnp_3t26-cp','Les revenus d’intérêt','dépôts à vue',60,60)
cap('d_bnp3_titre','bnp_3t26-cp','RESULTATS AU 30','Paris, le 28',50,330,titre=True)
cap('d_bnpm','bnp_4t25-cp','partiellement compensé','crédits immobiliers',60,60)
cap('d_otb93','otb','93 établissements','de 8 euros',90,90,395,560)
cap('d_otb_titre','otb','de l’Observatoire','2026',200,200,titre=True)
cap('d_otbtc','otb','le prix moyen annuel des frais de tenue','euro)',60,60,40,310)
