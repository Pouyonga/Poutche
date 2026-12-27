# Clips Mixkit AUTORISÉS sur YouTube seulement. La « Restricted License » interdit YouTube : ces clips sont refusés.
# La licence se lit clip par clip : data-license="videoFree" ET mention "Free" sur la page du clip.
# usage : python3 mixkit.py --titres ocean globe …            (titres seulement, tags en anglais)
#         python3 mixkit.py --prendre assets globe-xx-123 …   (contrôle la licence, télécharge en m123.mp4, note licences.json)
# Mixkit bloque vite (429) : peu de demandes à la fois.
import sys,re,json,os,subprocess
from concurrent.futures import ThreadPoolExecutor
UA='Mozilla/5.0 (X11; Linux x86_64) Chrome/120'
page=lambda u:subprocess.run(['curl','-sL','-m','25','-A',UA,u],capture_output=True,text=True).stdout
def licence(slug):
    h=page(f'https://mixkit.co/free-stock-video/{slug}/')
    return re.findall(r'data-license="(\w+)"',h)[:1]==['videoFree'] and re.findall(r'"copyrightNotice":"([^"]+)"',h)[:1]==['Free'],h
def prendre(slug,d):
    i=slug.rsplit('-',1)[1]; ok,_=licence(slug)
    if not ok: return i,slug,'REFUSÉ'
    for q in('1080','720'):
        if not subprocess.run(['curl','-sfL','-m','90','-A',UA,'-o',f'{d}/m{i}.mp4',f'https://assets.mixkit.co/videos/{i}/{i}-{q}.mp4']).returncode: return i,slug,'libre '+q
    return i,slug,'téléchargement impossible'
if __name__=='__main__':
    if sys.argv[1]=='--titres':
        with ThreadPoolExecutor(4) as e:
            for t,h in zip(sys.argv[2:],e.map(lambda t:page(f'https://mixkit.co/free-stock-video/{t}/'),sys.argv[2:])): print(f'## {t}\n'+' '.join(sorted(set(re.findall(r'/free-stock-video/([a-z0-9-]+-\d+)/',h)))))
    else:
        d=sys.argv[2]; j=f'{d}/licences.json'; L=json.load(open(j)) if os.path.exists(j) else {}
        with ThreadPoolExecutor(3) as e:
            for i,s,r in e.map(lambda s:prendre(s,d),sys.argv[3:]):
                print(i,r,s)
                if r.startswith('libre'): L['m'+i]=dict(page=f'https://mixkit.co/free-stock-video/{s}/',licence='Mixkit Free License')
        json.dump(L,open(j,'w'),indent=1)
