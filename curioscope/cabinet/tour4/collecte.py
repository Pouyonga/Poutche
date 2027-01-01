# relevés YouTube : 3 requêtes à la fois, cache, reprise possible. usage: collecte.py recherches|chaines <cache> <max secondes>
import re,json,sys,os,time,hashlib,subprocess,urllib.parse,csv
from concurrent.futures import ThreadPoolExecutor
mode,C,MAX=sys.argv[1],sys.argv[2],int(sys.argv[3]); T=time.time(); stop=[0]
def get(u):
    f=f"{C}/{hashlib.md5(u.encode()).hexdigest()}.json"
    if os.path.exists(f): return json.load(open(f))
    if stop[0]>=5 or time.time()-T>MAX: return None
    h=subprocess.run(['curl','-sL','--max-time','20','-H','Accept-Language: fr-FR','-H','Cookie: SOCS=CAI','-A','Mozilla/5.0',u],capture_output=True,text=True,errors='replace').stdout
    m=re.search(r'var ytInitialData = (\{.*?\});</script>',h)
    if not m:
        if '/sorry/' in h or 'unusual traffic' in h: stop[0]=99; print('CONTROLE YOUTUBE : arret')
        stop[0]+=1; time.sleep(5); return None
    stop[0]=0; time.sleep(.6); d=json.loads(m[1]); r=parse(d); json.dump(r,open(f,'w'),ensure_ascii=False); return r
t=lambda x:(x or {}).get('simpleText') or ''.join(z['text'] for z in (x or {}).get('runs',[])) or (x or {}).get('content','')
def w(o,k):
    if isinstance(o,dict):
        if k in o: yield o[k]
        for v in o.values(): yield from w(v,k)
    elif isinstance(o,list):
        for v in o: yield from w(v,k)
def num(s):
    s=re.sub(r'mille','k',re.sub(r'milliards?','Md',re.sub(r'millions?','M',s or ''))).replace('\xa0',' ').replace('\u202f',' ')
    m=re.search(r'(\d[\d ]*(?:[.,]\d+)?)\s*(Md|M|k)?(?![a-z])',s)
    if not m: return 0 if 'ucune' in s else None
    return int(float(m[1].replace(' ','').replace(',','.'))*{'k':1e3,'M':1e6,'Md':1e9}.get(m[2],1))
def parse(d):
    out=[];
    for v in w(d,'videoRenderer'):
        cid=next(w(v.get('ownerText'),'browseId'),None)
        out.append(dict(id=v['videoId'],titre=t(v.get('title')),chaine=t(v.get('ownerText')),cid=cid,vues=num(t(v.get('viewCountText'))),age=t(v.get('publishedTimeText')).replace('\xa0',' '),duree=t(v.get('lengthText'))))
    for v in w(d,'lockupViewModel'):
        md=next(w(v,'lockupMetadataViewModel'),{}); parts=[p for r in w(md,'metadataRows') for x in r for p in x.get('metadataParts',[])]
        lab=[(p.get('accessibilityLabel') or p.get('text',{}).get('content','')).replace('\xa0',' ').replace('\u202f',' ') for p in parts]
        vu=next((p for p in lab if 'vue' in p),None); ag=next((p.get('text',{}).get('content','') for p in parts if 'il y a' in p.get('text',{}).get('content','')),'')
        out.append(dict(id=v.get('contentId'),titre=md.get('title',{}).get('content',''),vues=num(vu),vues_txt=vu,age=ag.replace('\xa0',' '),duree=next((b.get('text','') for b in w(v,'thumbnailBadgeViewModel')),'')))
    hd=json.dumps(d.get('header',{}),ensure_ascii=False).replace('\xa0',' ').replace('\u202f',' ')
    e=re.search(r'"([^"]*\d[^"]*abonn[^"]*)"',hd); e=e[1] if e else ''
    a=re.search(r'([\d][\d ,.]*(?: ?(?:k|M|Md|millions?|milliards?))?) ?(?:d[\'’])?abonn',e); n=re.search(r'([\d][\d ,.]*(?: ?k)?) vid',hd)
    a=a and [0,re.sub(r'millions?','M',a[1])]; 
    return dict(entete=e,videos=out,abonnes=num(a[1]) if a else None,nb_videos=num(n[1]) if n else None)
if mode=='recherches':
    J=[]
    for lang,fn in (('fr','formules.json'),('etr','etranger.json')):
        for k,qs in json.load(open(fn)).items():
            for q in qs:
                for per,sp in (('annee','EgQIBRAB'),('mois','EgQIBBAB'),('semaine','EgQIAxAB')): J.append((lang,k,q,per,sp))
    def go(j):
        l,k,q,p,sp=j; return j,get(f"https://www.youtube.com/results?hl=fr&gl={'FR' if l=='fr' else 'US'}&search_query={urllib.parse.quote(q)}&sp={sp}")
    R=list(ThreadPoolExecutor(3).map(go,J)); ok=[x for x in R if x[1]]
    print(len(ok),'/',len(J),'blocages',stop[0])
    with open('releves/recherches.csv','w',newline='') as f:
        c=csv.writer(f,delimiter='|'); c.writerow('langue formule requete periode id titre chaine cid vues age duree'.split())
        for (l,k,q,p,_),r in ok:
            for v in r['videos']: c.writerow([l,k,q,p,v['id'],v['titre'].replace('|','/'),v['chaine'].replace('|','/'),v.get('cid'),v['vues'],v['age'],v['duree']])
else:
    ids=json.load(open('releves/chaines_a_lire.json'))
    R=list(ThreadPoolExecutor(3).map(lambda i:(i,get(f'https://www.youtube.com/channel/{i}/videos?hl=fr&gl=FR&x=2')),ids)); ok=[x for x in R if x[1]]
    for _,r in ok:
        m=re.search(r'([\d][\d ,.]*(?: ?(?:mille|k|M|millions?))?) ?(?:d[\'’])?abonn',r['entete']); r['abonnes']=num(m[1]) if m else None
        for v in r['videos']: v['vues']=num(v.pop('vues_txt'))
    print(len(ok),'/',len(ids),'blocages',stop[0]); json.dump({i:r for i,r in ok},open('releves/chaines.json','w'),ensure_ascii=False)
