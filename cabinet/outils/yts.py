import sys,re,json,urllib.parse,subprocess
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/130 Safari/537.36'
def get(u):
    return subprocess.run(['curl','-sL','-m','30','-A',UA,'-H','Accept-Language: fr-FR,fr;q=0.9','-H','Cookie: SOCS=CAI; CONSENT=YES+',u],capture_output=True,text=True).stdout
def data(h):
    m=re.search(r'ytInitialData = (\{.*?\});</script>',h); return json.loads(m.group(1)) if m else None
def walk(o,k,r):
    if isinstance(o,dict):
        if k in o:r.append(o[k])
        for x in o.values():walk(x,k,r)
    elif isinstance(o,list):
        for x in o:walk(x,k,r)
    return r
def search(q,sp=''):
    d=data(get('https://www.youtube.com/results?hl=fr&gl=FR&search_query='+urllib.parse.quote(q)+('&sp='+sp if sp else '')))
    if not d: print('BLOQUE (pas de donnees)');return
    for v in walk(d,'videoRenderer',[]):
        ch=v.get('ownerText',{}).get('runs',[{}])[0]
        print('|'.join([v['videoId'],v['title']['runs'][0]['text'],ch.get('text',''),ch.get('navigationEndpoint',{}).get('browseEndpoint',{}).get('canonicalBaseUrl',''),v.get('viewCountText',{}).get('simpleText','?'),v.get('publishedTimeText',{}).get('simpleText','?'),v.get('lengthText',{}).get('simpleText','?')]).replace('\xa0',' ').replace('\u202f',' '))
    for c in walk(d,'channelRenderer',[]): print('CHAINE|'+c['title']['simpleText']+'|'+c['navigationEndpoint']['browseEndpoint'].get('canonicalBaseUrl','')+'|'+str(c.get('videoCountText',{}).get('simpleText')))
def channel(u,tab='videos'):
    h=get('https://www.youtube.com/'+u.strip('/')+'/'+tab+'?hl=fr&gl=FR'); d=data(h)
    if not d: print('BLOQUE (pas de donnees)');return
    s=json.dumps(d,ensure_ascii=False).replace('\xa0',' ').replace('\u202f',' ')
    print('CHAINE', re.findall(r'<title>(.*?)</title>',h)[:1], re.findall(r'"accessibilityLabel":\s*"([^"]*abonné[^"]*)"',s)[:1])
    for l in walk(d,'lockupViewModel',[]):
        t=json.dumps(l,ensure_ascii=False).replace('\xa0',' ').replace('\u202f',' ')
        c=re.findall(r'"content": "([^"]+)"',t); print(l.get('contentId'),'|','|'.join(c[:4]),'|',(re.findall(r'"text": "([\d:]+)"',t) or ['?'])[0])
if __name__=='__main__':
    if sys.argv[1]=='search': search(' '.join(sys.argv[2:]))
    elif sys.argv[1]=='channel': channel(sys.argv[2],*sys.argv[3:])
    elif sys.argv[1]=='suggest':
        print(get('https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=fr&gl=fr&q='+urllib.parse.quote(' '.join(sys.argv[2:]))))
