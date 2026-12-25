# Écrit kit/fiche.json et kit/plan.json d'une vidéo, d'après kit.json (code, date, dateTexte, publishWhy, finEcran, avant[], miniTexte, mini, srt).
# usage (dans le dossier de la vidéo) : python3 ../../fabrique/kit.py <NOM ex. V21-iphone> <plan jsonl> <blobs vidéo dans l'ordre…>
import json,sys,os,glob
nom=sys.argv[1];K=json.load(open('kit.json'));Y=json.load(open('youtube.json'));T=json.load(open('timings.json'))
p=next(r['data'] for r in map(json.loads,open(sys.argv[2])) if r['id']=='plan')
parts=[dict(path='/_blob/'+a,size=os.path.getsize(f)) for a,f in zip(sys.argv[3:],sorted(glob.glob(f'kit/{nom}_*.mp4')),strict=True)]
C=[*K['avant'],'Téléverser la vidéo et la miniature','Coller le titre, la description et les tags','Catégorie Éducation, langue française, « pas conçue pour les enfants »','Importer les sous-titres (.srt)','Ajouter à la playlist « Ce que vous payez vraiment »',f"Écran de fin à partir de {K['finEcran']} : « Meilleure pour le spectateur » + S'abonner",f"Programmer : {K['dateTexte']}, 18 h",'Épingler le commentaire']
s=dict(title=Y['title'],titles=[Y['title']],description=Y['description'],tags=Y['tags'],pinnedComment=Y['pinnedComment'],code=K['code'],order=int(K['code'][1:]),durationSec=round(K['duree']),
 publishAt=f"{K['date']}T18:00:00+01:00",publishWhy=K['publishWhy'],status='programmée',category='Éducation',playlist='Ce que vous payez vraiment',thumbTestHow='Une seule miniature par vidéo, sans « Tester et comparer ». Note de Claude : 9/10 (un avis, pas une mesure).',
 checklist=[dict(done=False,label=c) for c in C],
 kitFiles=dict(srt=dict(name=nom+'.fr.txt',path='/_blob/'+K['srt'],rename=nom+'.fr.srt'),thumbs=[dict(letter='A',lever='Émotion',name=K['code']+'-miniature.jpg',path='/_blob/'+K['mini'],preview='/_blob/'+K['mini'],text=K['miniTexte'])],video=dict(name=nom+'.mp4',parts=parts,size=sum(x['size'] for x in parts))))
assert s['kitFiles']['video']['size']==os.path.getsize(nom+'.mp4')
i=[x for x in p['items'] if x.get('code')==K['code']]; assert len(i)==1 and i[0]['date']==K['date'],i
i[0].update(title=Y['title'],status='programmée')
json.dump(s,open('kit/fiche.json','w'),ensure_ascii=False);json.dump(p,open('kit/plan.json','w'),ensure_ascii=False);print('ok',i,len(parts))
