# mosaïque IGN WMTS : python ign.py couche lat lon z largeur hauteur sortie
import sys,math,io,urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
L={'auj':('HR.ORTHOIMAGERY.ORTHOPHOTOS','image/jpeg','normal'),'vieux':('ORTHOIMAGERY.ORTHOPHOTOS.1950-1965','image/png','normal'),'em':('GEOGRAPHICALGRIDSYSTEMS.ETATMAJOR40','image/jpeg','normal')}
def xy(lat,lon,z):
    n=2**z;return (lon+180)/360*n*256,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n*256
def mosa(couche,lat,lon,z,w,h):
    lay,fmt,st=L[couche];cx,cy=xy(lat,lon,z);x0,y0=cx-w/2,cy-h/2;o=Image.new('RGB',(w,h),(90,110,120));J=[(a,b) for a in range(int(x0//256),int((x0+w)//256)+1) for b in range(int(y0//256),int((y0+h)//256)+1)];miss=[]
    def g(t):
        u=f'https://data.geopf.fr/wmts?SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER={lay}&STYLE={st}&TILEMATRIXSET=PM&FORMAT={fmt}&TILEMATRIX={z}&TILECOL={t[0]}&TILEROW={t[1]}'
        for k in range(3):
            try:return t,Image.open(io.BytesIO(urllib.request.urlopen(u,timeout=20).read())).convert('RGB')
            except Exception as e:err=e
        miss.append(t);return t,None
    with ThreadPoolExecutor(8) as ex:
        for t,im in ex.map(g,J):
            if im:o.paste(im,(int(t[0]*256-x0),int(t[1]*256-y0)))
    return o,len(miss),len(J)
if __name__=='__main__':
    c,la,lo,z,w,h,s=sys.argv[1:];im,m,n=mosa(c,float(la),float(lo),int(z),int(w),int(h));im.save(s,quality=92);print(s,'manquantes',m,'/',n)
