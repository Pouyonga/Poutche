# Captures PDF (H&M, CCI Paris) surlignées. usage : python3 docs.py <dossier des PDF>
import sys,json,pymupdf as fitz
S=sys.argv[1]
def cap(nom,pdf,page,clip,hl,z=4):
    d=fitz.open(f'{S}/{pdf}'); p=d[page-1]; c=fitz.Rect(clip); r=fitz.Rect()
    for t in hl:
        q=[x for x in p.search_for(t) if x.intersects(c)]
        if not q: print('!!',nom,'introuvable :',t)
        for x in q: r|=x; a=p.add_highlight_annot(x); a.set_colors(stroke=(1,.93,.45)); a.update()
    p.get_pixmap(matrix=fitz.Matrix(z,z),clip=c).save(f'assets/{nom}.png')
    json.dump({'hl':{'x':(r.x0-c.x0)/c.width,'y':(r.y0-c.y0)/c.height,'w':r.width/c.width,'h':r.height/c.height}},open(f'assets/{nom}.json','w')); print(nom,r)
H='hm25q.pdf'; C='cci26.pdf'
cap('hm_stock',H,9,(45,140,560,340),['The stock-in-trade in SEK represented 15.5 percent (17.2) of','rolling 12 months sales'],4)
cap('hm_marge',H,3,(45,372,560,462),['This corresponds to a gross margin of 53.4 percent (53.4).'],4)
cap('hm_net',H,3,(45,412,470,505),['The result after tax increased to SEK 12,085 m'],4)
cap('cci_76',C,1,(50,358,300,441.5),['76 % des commerçants parisiens ont enregistré','une hausse de chiffre d’affaires lors des soldes de','cet hiver'],6)
cap('cci_42',C,1,(50,466.5,300,532),['54 % des commerçants','se disent satisfaits de ce résultat','souligner que les commerçants indépendants ne','sont, pour leur part, que 42 % à se déclarer'],6)
