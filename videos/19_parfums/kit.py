# usage : python3 kit.py <fiche roses jsonl> <plan jsonl> ; écrit kit/fiche.json et kit/plan.json
import json,sys,os,glob
s=json.loads(open(sys.argv[1]).readline())['data']; p=json.loads(open(sys.argv[2]).readline())['data']; Y=json.load(open('youtube.json'))
B='ca7689401736d9a445f55380e6ed0c92 82027a65e99b3d3fb6496694926f550b 6d017a55cd6703fd7536f4eeac408c40 8ad97bb7f680d864025121cfb7788fbb 447a9b28d03620285687c6db47c04e45 94109a4a29d3adda6159a1734ab7b92c 92352911574b189cae17fc968899886b 4c838f8a12762f5fd0ba1885ae231cd9 21bc778d5a2006bf5af74e36b1435739 5820a573be83ad730b0914601617bee7'.split()
P=['/_blob/'+b for b in B]+[f'fichiers/pa_video.part{i}.mp4' for i in (10,11,12)]
parts=[dict(path=a,size=os.path.getsize(f)) for a,f in zip(P,sorted(glob.glob('kit/V19-parfums_*.mp4')),strict=True)]
mini='/_blob/62247efca47b4f489ee1932f8240197d'
s.update(title=Y['title'],titles=[Y['title']],description=Y['description'],tags=Y['tags'],pinnedComment=Y['pinnedComment'],code='V19',order=19,durationSec=563,
 publishAt='2027-02-09T18:00:00+01:00',publishWhy='Mardi 9 février à 18 h : cinq jours avant la Saint-Valentin, quand on achète un parfum à offrir.',season='Saint-Valentin',status='programmée')
for c in s['checklist']: c['done']=False; c['label']=c['label'].replace('08:59','09:03').replace('09:19','09:23').replace('vendredi 5 février 2027','mardi 9 février 2027')
s['kitFiles']=dict(srt=dict(name='V19-parfums.fr.txt',path='/_blob/95c57f53dd7166327c36e5d46c7b7be5',rename='V19-parfums.fr.srt'),
 thumbs=[dict(letter='A',lever='Curiosité',name='V19-miniature.jpg',path=mini,preview=mini,text='100 € / 1 € DE PARFUM')],
 video=dict(name='V19-parfums.mp4',parts=parts,size=sum(x['size'] for x in parts)))
json.dump(s,open('kit/fiche.json','w'),ensure_ascii=False)
i=[x for x in p['items'] if x.get('code')=='V19']; assert len(i)==1; print(i); i[0].update(title=Y['title'],status='programmée'); json.dump(p,open('kit/plan.json','w'),ensure_ascii=False)
print({k:v for k,v in s.items() if k not in('description','pinnedComment','kitFiles')},s['kitFiles']['video']['size'])
