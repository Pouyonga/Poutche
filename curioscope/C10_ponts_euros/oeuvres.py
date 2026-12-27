# œuvres du domaine public (Rijksmuseum, Met, Cleveland, Art Institute) -> assets/p_*.jpg en 16:9 : python3 oeuvres.py <dossier cache>
import json,os,sys,urllib.request as u,concurrent.futures as c
from PIL import Image,ImageFilter,ImageEnhance
Image.MAX_IMAGE_PIXELS=None;S=sys.argv[1];W,H=2560,1440
R=lambda k:f'https://iiif.micr.io/{k}/full/max/0/default.jpg'
M=lambda k:f'https://images.metmuseum.org/CRDImages/{k}.jpg'
C=lambda k:f'https://openaccess-cdn.clevelandart.org/{k}/{k}_print.jpg'
RM,MT,CL='Rijksmuseum','The Met','Cleveland Museum of Art'
# nom : (url, musée, titre, mode, cadrage vertical, boîte)
N=dict(
 rialtoc=(R('uJCaN'),RM,'Pont du Rialto, photo coloriée, XIXe siècle','plein',.5,(.118,.18,.825,.815)),
 carte=(R('bzvUj'),RM,'Le Rialto, carte postale ancienne','plein',.9,(.027,.10,.97,.99)),
 carte2=(R('uogfD'),RM,'Le Rialto, carte postale ancienne','plein',.6,(.03,.09,.97,.97)),
 rialtov=(R('uBKbK'),RM,'Le Rialto, photo du XIXe siècle','plein',.5,(.11,.10,.89,.90)),
 canaletto=(R('tgRMF'),RM,'Le Grand Canal et le Rialto','plein',.6),
 canal2=(M('ep/original/Wrightsman16'),MT,'Le Grand Canal vers le Rialto, Canaletto, vers 1730','plein',.5,(.03,.05,.97,.94)),
 segovie=(R('OzRqJ'),RM,'Aqueduc de Ségovie, photo du XIXe siècle','plein',.35,(.2,.2,.79,.8)),
 segovie2=(M('dp/original/DP822096'),MT,'Aqueduc de Ségovie, vers 1545','plein',.3,(.01,.01,.99,.47)),
 cologne=(R('NJimz'),RM,'Pont de bateaux à Cologne','plein',.5,(.11,.09,.49,.92)),
 burke=(C('2024.6.e'),CL,'Pont de bateaux de Khairabad, John Burke, vers 1879','plein',.6),
 hokusai=(M('as/original/DP141239'),MT,'Pont de bateaux de Sano, Hokusai, vers 1830','plein',.6),
 hunger=(M('ph/original/DP148631'),MT,'Pont de Hungerford, Londres, vers 1845','plein',.4),
 forth=(M('dp/original/DP861142'),MT,'Pont du Forth, Écosse, vers 1890','plein',.5,(.15,.2,.88,.76)),
 pontneuf=(M('dp/original/DP813135'),MT,'Le Pont-Neuf, Charles Meryon, 1853','plein',.6,(.09,.07,.9,.86)),
 beaunant=(C('1995.233'),CL,'Aqueduc romain de Beaunant, vers 1857','plein',.6),
 caserta=(C('2011.116'),CL,'L’aqueduc de Caserte, 1789','plein',.4,(.02,.03,.98,.95)),
 ouilly=(M('ph/original/DP259469'),MT,'Pont d’Ouilly, 1850','plein',.45),
 reichstag=(R('HTiYx'),RM,'Le Reichstag, vue ancienne','plein',.3,(.095,.08,.49,.9)),
 eiffel=(R('VrYlx'),RM,'La tour Eiffel, photo ancienne','plein',.3),
 europe=(R('zAnUE'),RM,'Carte satirique de l’Europe, 1870','plein',.45,(.05,.13,.95,.83)),
 reine=(R('DBvoA'),RM,'L’Europe en reine, carte ancienne','plein',.4,(.02,.02,.98,.98)),
 pontlevis=(R('ufPqb'),RM,'Pont-levis à Noorden, Jan Hendrik Weissenbruch','plein',.6),
 martin=(R('HSLJe'),RM,'Martin-pêcheur','plein',0),
 grue=(R('RKRDY'),RM,'Martin-pêcheur','plein',.05,(.06,.04,.94,.96)),
 marieschi=(C('1978.136.18'),CL,'Le Grand Canal, Marieschi, 1741','plein',.5,(.03,.03,.97,.93)))
def f(x):
    n,(url,m,t,mode,cy,*b)=x;p=f'{S}/{n}.jpg'
    try:
        if not os.path.exists(p):
            d=u.urlopen(u.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read();open(p,'wb').write(d)
        a=Image.open(p).convert('RGB')
        if b:w,h=a.size;q=b[0];a=a.crop((int(q[0]*w),int(q[1]*h),int(q[2]*w),int(q[3]*h)))
        w,h=a.size;k=max(W/w,H/h);g=a.resize((round(w*k),round(h*k)),3);xx=(g.width-W)//2;y=int((g.height-H)*cy);g.crop((xx,y,xx+W,y+H)).save(f'assets/p_{n}.jpg',quality=92)
        return n,(w,h)
    except Exception as e:return n,repr(e)[:90]
with c.ThreadPoolExecutor(8) as e:
    for r in e.map(f,N.items()):print(*r)
json.dump({'p_'+n:dict(titre=v[2],musee=v[1],licence='domaine public / CC0') for n,v in N.items()},open('assets/credits.json','w'),ensure_ascii=False,indent=1)
