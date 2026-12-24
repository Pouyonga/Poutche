# usage : python3 kit.py <liste des fiches jsonl> <plan jsonl> ; part de la fiche parfums, écrit kit/fiche.json et kit/plan.json
import json,sys,os,glob
s=next(r['data'] for r in map(json.loads,open(sys.argv[1])) if r['id']=='parfums'); p=json.loads(open(sys.argv[2]).readline())['data']; Y=json.load(open('youtube.json'))
B='b6f501edbac4db0e4be0d518dc23b265 1bf2e48b8f009e38b3a0e5c2f56de51a daafcb2dada8833f46248bf20b953424 111734ba8d9ab6c9579b04f0790607e3 51177679a705193113f4f2828548eba6 b2fb2420631a3e52bf99d816e5b1146b c4f07c46ae967c98b7591df701257350 a6d16d7f1f42aadb37bb1b17113a8bd1 852040a28d77e6f3f0647ac1cd20b357 45f9753a4558d109c7708329cdbe702a d0825b26db3a7e384c67fecda26c2366'.split()
P=['/_blob/'+b for b in B]+['fichiers/ik_video.part11.mp4']
parts=[dict(path=a,size=os.path.getsize(f)) for a,f in zip(P,sorted(glob.glob('kit/V20-ikea_*.mp4')),strict=True)]
mini='/_blob/170623d051dd05822c80ebd9d5037661'
s.pop('season',None)
s.update(title=Y['title'],titles=[Y['title']],description=Y['description'],tags=Y['tags'],pinnedComment=Y['pinnedComment'],code='V20',order=20,durationSec=506,
 publishAt='2027-02-12T18:00:00+01:00',publishWhy='Vendredi 12 février à 18 h : juste avant le week-end, quand on va chez Ikea.',status='programmée')
for c in s['checklist']: c['done']=False; c['label']=c['label'].replace('09:03','08:06').replace('mardi 9 février 2027','vendredi 12 février 2027')
s['kitFiles']=dict(srt=dict(name='V20-ikea.fr.txt',path='/_blob/74ebb7428f84e3738839a5dbd6d0cff4',rename='V20-ikea.fr.srt'),
 thumbs=[dict(letter='A',lever='Curiosité',name='V20-miniature.jpg',path=mini,preview=mini,text='JUSTE UN TRUC ?!')],
 video=dict(name='V20-ikea.mp4',parts=parts,size=sum(x['size'] for x in parts)))
assert s['kitFiles']['video']['size']==os.path.getsize('V20-ikea.mp4')
json.dump(s,open('kit/fiche.json','w'),ensure_ascii=False)
i=[x for x in p['items'] if x.get('code')=='V20']; assert len(i)==1; i[0].update(title=Y['title'],status='programmée'); json.dump(p,open('kit/plan.json','w'),ensure_ascii=False)
print({k:v for k,v in s.items() if k not in('description','pinnedComment','kitFiles')},i)
