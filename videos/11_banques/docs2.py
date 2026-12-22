# Captures complémentaires des PDF officiels (OTB, BNP Paribas, Société Générale), zones surlignées à la main
import fitz,json
def c(nom,pdf,pg,clip,hl,src):
    d=fitz.open(f'sec/{pdf}.pdf');p=d[pg-1];r=fitz.Rect()
    for h in hl:
        h=fitz.Rect(h);a=p.add_highlight_annot(h);a.set_colors(stroke=(1,.93,.35));a.update();r|=h
    k=fitz.Rect(clip);z=2200/k.width
    p.get_pixmap(matrix=fitz.Matrix(z,z),clip=k).save(f'assets/{nom}.png')
    json.dump({'hl':{'x':(r.x0-k.x0)/k.width,'y':(r.y0-k.y0)/k.height,'w':r.width/k.width,'h':r.height/k.height},'source':src},open(f'assets/{nom}.json','w'))
c('d_otbtc','otb',12,(48,192,538,382),[(54,256,112,269),(386,256,424,269)],'OTB 2026')
c('d_otbcb','otb',12,(48,434,538,540),[(54,446,140,482),(386,469,424,482)],'OTB 2026')
c('d_otb93','otb',17,(374,441,544,538),[(457,470,530,482),(381,482,533,495)],'OTB 2026')
S='Société Générale T4 2025'
c('d_sg','sg_t4-2025',9,(28,78,552,235),[(384,100,410,112),(384,115,410,142)],S)
c('d_sg2','sg_t4-2025',9,(28,78,552,235),[(384,145,410,157),(384,220,410,233)],S)
c('d_sgmarge','sg_t4-2025',10,(20,254,567,336),[(65,289,114,302)],S)
c('d_sg_titre','sg_t4-2025',1,(0,20,595,370),[],S)
