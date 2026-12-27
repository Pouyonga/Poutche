# Rialto (photo coloriée vers 1870, Rijksmuseum, domaine public) découpé en calques -> assets/ri_*.png + miniature/ri.json (contours)
import sys,json
from PIL import Image,ImageDraw,ImageEnhance,ImageFilter
a=Image.open(sys.argv[1]).convert('RGB');a=ImageEnhance.Color(a).enhance(1.35);a=ImageEnhance.Contrast(a).enhance(1.12);a=ImageEnhance.Brightness(a).enhance(1.12)
haut_toit=[(148,655),(215,605),(350,562),(560,492),(720,447),(880,402),(1060,350),(1275,302),(1272,235),(1235,222),(1470,108),(1800,250),(1765,285),(1830,305),(2080,368),(2280,398),(2430,430),(2700,500),(2890,520),(2960,545),(3010,600),(3045,620)]
bas_toit=[(3045,645),(2930,620),(2730,582),(2530,532),(2330,492),(2130,442),(1930,388),(1690,335),(1690,238),(1475,150),(1265,242),(1275,345),(1000,425),(720,515),(400,620),(150,675)]
h_ramb=[(50,925),(410,825),(790,730),(1190,612),(1270,605),(1610,605),(1730,638),(1830,660),(2030,707),(2130,735),(2330,782),(2530,830),(2730,874),(2930,935),(2992,945)]
b_ramb=[(2992,1002),(2930,998),(2730,950),(2530,897),(2330,850),(2130,800),(2030,772),(1730,702),(1610,676),(1270,672),(1190,682),(800,787),(400,897),(55,992)]
P=dict(toit=haut_toit+bas_toit,bout=bas_toit[::-1]+[(3045,950),(2992,945)]+h_ramb[::-1][1:-1]+[(150,898)],ramb=h_ramb+b_ramb,arche=b_ramb[::-1]+[(2895,1000),(2740,1046),(2735,1165),(62,1165)])
trou=[(1095,1170),(1100,1100),(1230,1000),(1400,915),(1550,862),(1700,842),(1870,848),(1990,890),(2130,965),(2230,1040),(2320,1110),(2362,1170)]
ciel=[(1452,335),(1490,290),(1600,250),(1612,262),(1480,338)]
def masque(ks,tr=True):
    m=Image.new('L',a.size,0);d=ImageDraw.Draw(m)
    for k in ks:d.polygon(P[k],fill=255)
    if tr:d.polygon(trou,fill=0);d.polygon(ciel,fill=0)
    return m.filter(ImageFilter.GaussianBlur(1.2))
for n,ks in dict(toit=['toit'],bout=['bout'],ramb=['ramb'],arche=['arche'],entier=list(P)).items():
    o=a.copy();o.putalpha(masque(ks));(o if n=='entier' else o.resize((1590,665),3)).save(f'assets/ri_{n}.png')
contour=haut_toit+[(3045,950),(2992,945),(2992,1002),(2895,1000),(2740,1046),(2735,1165),(2362,1165)]+trou[::-1][1:]+[(62,1165),(55,992),(50,925),(150,898)]
json.dump(dict(contour=contour,**P,trou=trou),open('miniature/ri.json','w'))
