# pages d'archives sans texte propre : cadrage et surlignage à la main. python3 mains.py <dossier faits>
import sys,json,subprocess
from PIL import Image,ImageDraw,ImageChops,ImageOps
S=sys.argv[1]+'/'
def page(n,src,crop,hl,teinte=None,url='',R=None,cadre=False):
    im=Image.open(src).convert('RGB');x0,y0,x1,y1=crop
    im=im.crop(crop);r=2300/im.width;im=im.resize((2300,round(im.height*r)),Image.LANCZOS)
    if teinte:
        g=ImageOps.grayscale(im);im=ImageOps.colorize(g,(38,28,22),teinte)
    o=Image.new('RGB',im.size,'white');d=ImageDraw.Draw(o)
    for a,b,c,e in hl:d.rectangle([(a-x0)*r,(b-y0)*r,(c-x0)*r,(e-y0)*r],fill=(255,222,70))
    im=ImageChops.multiply(im,o);im.save(f'assets/{n}.png')
    a=min(h[0] for h in hl);b=min(h[1] for h in hl);c=max(h[2] for h in hl);e=max(h[3] for h in hl)
    json.dump(dict(hl=dict(x=(a-x0)/(x1-x0),y=(b-y0)/(y1-y0),w=(c-a)/(x1-x0),h=(e-b)/(y1-y0)),url=url,vraie_capture=True),open(f'assets/{n}.json','w'));print(n,im.size)
P=S+'preuves/';k=1947/900
page('v_dire',P+'vaugelas1647_p420.png',[int(v*k) for v in(236,222,730,482)],[[v*k for v in h] for h in((483,404,714,430),(254,431,464,458))],(240,228,205))

# Constitution du Sénégal, article 28 : page nette, cadrée sur la phrase
pdf=sys.argv[1]+'/pdf/'+SN if (SN:=next((f for f in __import__('os').listdir(sys.argv[1]+'/pdf') if 'enegal' in f.lower() or f.upper().startswith('SEN')),None)) else None
if pdf:
    z=6;subprocess.run(['pdftoppm','-r',str(72*z),'-f','6','-l','6','-png','-singlefile',pdf,'/tmp/_sn'])
    page('s_75','/tmp/_sn.png',[v*z for v in(26,24,402,198)],[[v*z for v in(180,91.5,315.5,103.5)]],url='https://extranet.who.int/cpcd/sites/default/files/public_file_repository/SEN_Senegal_Constitution_2001asof2018.pdf')
