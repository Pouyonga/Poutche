# Fiches du Kit : miniatures choisies par le cabinet. usage : python3 jury.py <export jsonl de la collection videos>
import json,sys,os
D={}
for l in open(sys.argv[1]):
    try:d=json.loads(l)
    except Exception:continue
    if 'id' in d:D[d['id']]=d
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'jury');os.makedirs(O,exist_ok=True)
M={'parfums':('V19','8c6678426a0c0f5a0c58356d7d56b260','100 € / ≈ 1 € DE PARFUM','Choc de prix','8,5','24 experts sur 24'),
'ikea':('V20','e47301cc7fcc3eab4176bb35678d843b','JUSTE UN TRUC ?','Humour','8,4','23 experts sur 24'),
'ecoles':('V22','cba4e70672245c2927f7af1a3ac6b2aa','ÉCOLE POST-BAC, 10 000 €, POUR QUOI ?','Question','8,1','24 experts sur 24'),
'tesla':('V24','df803bebe0138cae03339150a2713443','−8 500 € EN UNE NUIT','Perte','8,5','24 experts sur 24'),
'ubereats':('V25','989220e3018f0e0a37787cd9012a655e','15 € COMPTOIR, 22 € LIVRÉ','Choc de prix','8,5','24 experts sur 24'),
'assurance':('V28','2bb2d8bbedad154b2cca0d5a8a913a25','10 € PAYÉS, ≈ 2 € RENDUS','Perte','8,2','24 experts sur 24'),
'lunettes':('V31','741c29f9bb503800d65b2444311bd2c7','RAY-BAN + PRADA, MÊME FABRICANT','Étonnement','8,5','24 experts sur 24'),
'temu':('V32','d3a623761ed6171355f32d2df462bb31','26 SUR 27 CHARGEURS RECALÉS','Preuve','8,6','24 experts sur 24')}
out=[]
for i,(c,b,t,lev,n,p) in M.items():
    d=D[i]['data'];k=d['kitFiles'];u='/_blob/'+b
    k['thumbs']=[{'letter':'A','lever':lev,'name':c+'-miniature.jpg','path':u,'preview':u,'text':t}]
    nb=0;ck=[]
    for x in d['checklist']:
        if 'remplacer la miniature dans YouTube Studio' in x['label']:
            nb+=1;x={'done':False,'label':f'NOUVEAU : si la vidéo est déjà programmée, remplacer la miniature dans YouTube Studio par « {t} » (version du cabinet)'}
        ck.append(x)
    assert nb==1,i
    w={'kitFiles':k,'checklist':ck,'thumbTestHow':f'Une seule miniature par vidéo, sans « Tester et comparer ». Note du cabinet : {n}/10 en moyenne sur 24 avis, préférée à une ancienne version par {p} (experts simulés par IA : un avis, pas une mesure).'}
    if i=='tesla':
        w['title']='Tesla baisse ses prix : ce que perd la vôtre';w['titles']=[w['title']]
    if i=='parfums':
        o='Visuels des marques : rapport annuel Interparfums 2025.';assert d['description'].count(o)==1
        w['description']=d['description'].replace(o,o+' Flacons de la miniature : photos Lacoste et Jimmy Choo.')
        w['checklist'].insert(2,{'done':False,'label':'NOUVEAU : recoller la description (crédit des photos de la miniature)'})
    f=f'{O}/{i}.json';json.dump(w,open(f,'w'),ensure_ascii=False,indent=1)
    out.append({'op':'merge','path':'videos/'+i,'file_path':f,'ifVersion':D[i]['version']})
print(json.dumps(out))
