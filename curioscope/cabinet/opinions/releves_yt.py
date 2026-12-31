import re,json,sys,urllib.parse,subprocess
k,q=sys.argv[1].split('|')
c=['curl','-sL','--max-time','25','-H','Accept-Language: fr-FR','-H','Cookie: SOCS=CAI','-A','Mozilla/5.0']
h=subprocess.run(c+['https://www.youtube.com/results?hl=fr&gl=FR&search_query='+urllib.parse.quote(q)],capture_output=True,text=True).stdout
m=re.search(r'var ytInitialData = (\{.*?\});</script>',h); r=[]
def w(o):
    if isinstance(o,dict):
        if 'videoRenderer' in o: yield o['videoRenderer']
        for v in o.values(): yield from w(v)
    elif isinstance(o,list):
        for v in o: yield from w(v)
t=lambda x:(x or {}).get('simpleText') or ''.join(z['text'] for z in (x or {}).get('runs',[]))
if m:
    for v in w(json.loads(m[1])):
        n=re.sub(r'\D','',t(v.get('viewCountText')))
        r.append(dict(titre=t(v.get('title')),chaine=t(v.get('ownerText')),vues=int(n or 0),age=t(v.get('publishedTimeText')).replace('\xa0',' '),duree=t(v.get('lengthText')),url='https://youtu.be/'+v['videoId']))
json.dump(dict(cle=k,requete=q,ok=bool(m),videos=r),open(k+'.json','w'),ensure_ascii=False)
