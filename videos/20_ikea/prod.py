# pages produits ikea.com/fr : prix affiché et photos officielles (à créditer)
import re,json,urllib.request,concurrent.futures as cf
P=dict(billy='billy-bibliotheque-blanc-20522046',frakta='frakta-grand-sac-bleu-20611108',glimma='glimma-bougie-chauffe-plat-non-parfumee-50097995',serv='fantastisk-serviettes-en-papier-blanc-50035752',gurli='gurli-housse-de-coussin-bleu-vif-50598775',fejka='fejka-plante-artificielle-interieur-exterieur-a-accrocher-monstera-20608403',samla='samla-boite-transparent-40102978',tasse='faergklar-tasse-mat-vert-40478189')
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=40).read()
def f(k):
    s=get(f'https://www.ikea.com/fr/fr/p/{P[k]}/').decode('utf8','ignore'); open(f'sec/prod/{k}.html','w').write(s)
    im=[]
    for m in re.findall(r'https://www\.ikea\.com/fr/fr/images/products/[^"?& ]+?\.jpg',s):
        if m not in im and P[k].split('-')[0] in m: im.append(m)
    pr=re.search(r'"price":\s*"?([\d.]+)',s); n=0
    for u in im[:12]:
        try: open(f'sec/prod/{k}_{n}.jpg','wb').write(get(u.replace('_s5.jpg','_s5.jpg')+'?f=xxxl')); n+=1
        except Exception as e: pass
    return k,pr and pr.group(1),len(im),n
with cf.ThreadPoolExecutor(8) as x:
    for r in x.map(f,P): print(r)
