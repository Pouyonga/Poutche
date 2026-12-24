# usage : python3 kit.py <fiche ski jsonl> <plan jsonl> <assets.json> ; écrit kit/fiche.json et kit/plan.json
import json,sys,glob
s=json.loads(open(sys.argv[1]).readline())['data']; p=json.loads(open(sys.argv[2]).readline())['data']; A=json.load(open(sys.argv[3])); Y=json.load(open('youtube.json'))
s.update(title=Y['title'],titles=[Y['title']],description=Y['description'],tags=Y['tags'],pinnedComment=Y['pinnedComment'],code='V18',order=18,durationSec=559,
 publishAt='2027-02-05T18:00:00+01:00',publishWhy="Vendredi 5 février à 18 h : neuf jours avant la Saint-Valentin, quand on commence à chercher un bouquet.",season='Saint-Valentin',status='programmée')
for c in s['checklist']: c['done']=False; c['label']=c['label'].replace('07:49','08:59').replace('mardi 2 février 2027','vendredi 5 février 2027')
s['kitFiles']=dict(srt=dict(name='V18-roses.fr.txt',path=A['srt'],rename='V18-roses.fr.srt'),
 thumbs=[dict(letter='A',lever='Curiosité',name='V18-miniature.jpg',path=A['mini'],preview=A['mini'],text='74 € DONT 15 € DE FLEURS ?!')],
 video=dict(name='V18-roses.mp4',parts=A['parts'],size=sum(x['size'] for x in A['parts'])))
json.dump(s,open('kit/fiche.json','w'),ensure_ascii=False)
i=[x for x in p['items'] if x.get('code')=='V18']; assert len(i)==1; i[0].update(title=Y['title'],status='programmée'); json.dump(p,open('kit/plan.json','w'),ensure_ascii=False)
print(s['title'],s['kitFiles']['video']['size'],[c['label'] for c in s['checklist']])
