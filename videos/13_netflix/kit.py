# usage : python3 kit.py <fiches jsonl> <plan jsonl> <blobs vidéo…> ; écrit kit/fiche.json et kit/plan.json
import json,sys,os,glob
R=lambda f:[json.loads(l) for l in open(f)]
s=next(r['data'] for r in R(sys.argv[1]) if r['id']=='ikea'); p=next(r['data'] for r in R(sys.argv[2]) if r['id']=='plan'); Y=json.load(open('youtube.json'))
parts=[dict(path='/_blob/'+a,size=os.path.getsize(f)) for a,f in zip(sys.argv[3:],sorted(glob.glob('kit/V13-netflix_*.mp4')),strict=True)]
mini='/_blob/a2ba731c7ea03c332f34876511dad8cb'
s.pop('season',None); s.pop('videoNote',None)
s.update(title=Y['title'],titles=[Y['title']],description=Y['description'],tags=Y['tags'],pinnedComment=Y['pinnedComment'],code='V13',order=13,durationSec=503,
 publishAt='2027-01-19T18:00:00+01:00',publishWhy="Mardi 19 janvier à 18 h. À vérifier la veille : le Standard est toujours à 14,99 € sur netflix.com/fr.",status='programmée')
for c in s['checklist']: c['done']=False; c['label']=c['label'].replace('08:06','08:03').replace('vendredi 12 février 2027','mardi 19 janvier 2027')
s['checklist'].insert(0,dict(done=False,label='La veille : vérifier que le Standard est toujours à 14,99 €'))
s['kitFiles']=dict(srt=dict(name='V13-netflix.fr.txt',path='/_blob/c59841e92911d2779c38263533fcc4d8',rename='V13-netflix.fr.srt'),
 thumbs=[dict(letter='A',lever='Émotion',name='V13-miniature.jpg',path=mini,preview=mini,text='8,99 € → 14,99 €')],
 video=dict(name='V13-netflix.mp4',parts=parts,size=sum(x['size'] for x in parts)))
assert s['kitFiles']['video']['size']==os.path.getsize('V13-netflix.mp4')
json.dump(s,open('kit/fiche.json','w'),ensure_ascii=False)
i=[x for x in p['items'] if x.get('code')=='V13']; assert len(i)==1; i[0].update(title=Y['title'],status='programmée'); json.dump(p,open('kit/plan.json','w'),ensure_ascii=False)
print({k:v for k,v in s.items() if k not in('description','pinnedComment','kitFiles')},i)
