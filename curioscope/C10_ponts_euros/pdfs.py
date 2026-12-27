# pages de PDF officiels, phrase surlignée : python3 pdfs.py <dossier des PDF>
import sys,re,json,subprocess,html
from PIL import Image,ImageChops,ImageDraw
D=sys.argv[1]
L=[('d_livret_ponts','became_fr',31,'les ponts, les fenêtres et les portails ont dû être modifiés afin qu’ils ne ressemblent à aucun monument existant'),
('d_livret_poids','became_fr',31,'supporter le poids du trafic'),
('d_sondage','became_fr',25,'seul un petit nombre d’entre elles ont déclaré qu’ils leur rappelaient une région ou un pays en particulier'),
('d_pieces','became_fr',29,'Chaque pièce devait comporter une « face européenne commune » et une « face nationale »'),
('d_jury_titre','jury',1,'CONFIDENTIAL'),('d_jury','jury',1,'the avoidance of any national bias')]
n=lambda s:re.sub(r'[^\w]','',s.lower().replace('’',"'"))
for out,pdf,pg,ph in L:
    f=f'{D}/{pdf}.pdf';x=subprocess.run(['pdftotext','-bbox-layout','-f',str(pg),'-l',str(pg),f,'-'],capture_output=True,text=True).stdout
    pw,phh=map(float,re.search(r'<page width="([\d.]+)" height="([\d.]+)"',x).groups())
    W=[(*map(float,m[:4]),html.unescape(m[4])) for m in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)<',x)]
    W=[w for w in W if n(w[4])];T=[n(t) for t in ph.split() if n(t)];hit=None
    for i in range(len(W)):
        j=i;s='';c=''.join(T)
        while j<len(W) and len(s)<len(c) and c.startswith(s+n(W[j][4])): s+=n(W[j][4]);j+=1
        if s==c: hit=W[i:j];break
    if not hit: print('introuvable',out);continue
    R=300;k=R/72;subprocess.run(['pdftoppm','-r',str(R),'-f',str(pg),'-l',str(pg),'-singlefile','-png',f,f'{D}/_{out}'],check=True)
    im=Image.open(f'{D}/_{out}.png').convert('RGB');h=Image.new('RGB',im.size,'white');d=ImageDraw.Draw(h);lig={}
    for w in hit: lig.setdefault(round(w[1]/4),[]).append(w)
    for v in lig.values(): d.rectangle([(min(w[0] for w in v)-2)*k,(min(w[1] for w in v)-1)*k,(max(w[2] for w in v)+2)*k,(max(w[3] for w in v)+1)*k],fill=(255,233,92))
    im=ImageChops.multiply(im,h)
    b=[min(w[0] for w in hit),min(w[1] for w in hit),max(w[2] for w in hit),max(w[3] for w in hit)]
    lw=300 if pdf!='jury' else 520;cx=(b[0]+b[2])/2;x0=max(0,min(pw-lw,cx-lw/2)) if pdf=='jury' else (max(0,b[0]-26) if b[2]-b[0]>120 else max(0,cx-lw/2));hh=lw*.52;cy=(b[1]+b[3])/2;y0=max(0,min(phh-hh,cy-hh/2))
    c=im.crop((int(x0*k),int(y0*k),int((x0+lw)*k),int((y0+hh)*k)));c.save(f'assets/{out}.png')
    json.dump(dict(hl=dict(x=(b[0]-x0)/lw,y=(b[1]-y0)/hh,w=(b[2]-b[0])/lw,h=(b[3]-b[1])/hh)),open(f'assets/{out}.json','w'));print(out,c.size)
