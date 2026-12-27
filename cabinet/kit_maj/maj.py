import json,sys
S='/tmp/claude-0/s/122503316524/scratchpad/kit.txt'
K={}
for l in open(S):
    try: d=json.loads(l)
    except: continue
    if 'id' in d: K[d['id']]=d
P=json.load(open('plan_avant.json'))
titres={'shein':"Shein : comment ils vendent si PEU CHER (et pourquoi la France veut les freiner)",
'soldes':"Soldes : qui gagne encore de l'argent à −50 % ?",'nike':"Nike : l'erreur qui lui a coûté cher",'gifi':"GiFi : pourquoi ses fans sont partis",
'medicaments':"Médicaments : environ 517 millions d'euros remboursés pour rien",'marques':"Brandt, Thomson, Camaïeu : qui se cache vraiment derrière ?",
'mdd':"Deux marques, un prix différent, la même usine",'parfums':"Montblanc, Lacoste, Jimmy Choo : ils ne fabriquent pas leur parfum",
'ecoles':"Écoles privées à but lucratif : où part vraiment votre argent ?",'coca':"Coca-Cola : pourquoi vous payez presque le double",
'tesla':"Tesla : le neuf baisse de 8 500 €, et le vôtre ?",'decathlon':"Decathlon : 13 € en magasin, 6,41 € à la sortie de l'usine",'temu':"Temu : ce que l'Europe a trouvé dans les colis"}
dates={'marques':('2027-01-29T18:00:00+01:00','vendredi 29 janvier 2027','Vendredi 29 janvier à 18 h : décalée de trois jours pour laisser le 26 janvier à Takata.'),
'mdd':('2027-04-13T18:00:00+02:00','mardi 13 avril 2027','Mardi 13 avril à 18 h : sa place du 29 janvier va à la vidéo Marques disparues.'),
'ecoles':('2027-04-20T18:00:00+02:00','mardi 20 avril 2027','Mardi 20 avril à 18 h : sa place du 19 février va à la vidéo Supermarché.')}
coupes={'costco':'5:19','banques':'7:15','medicaments':'8:44','marques':'7:34','iphone':'6:46','paques':'6:07','mdd':'8:40','ecoles':'6:14'}
fin={'banques':'07:00','medicaments':'08:28'}
mini={'parfums','ikea','ecoles','tesla','ubereats','assurance','lunettes','temu','gifi'}
autres={'assurance':["Dans l'Éditeur de Studio, couper « un courtier voyou ? » (0:22 à 0:23) et « le courtier voyou » (2:21 à 2:22)"],
'ski':["Avant le 2 février : licence des 28 clips à relire (Claude)"]}
desc={}
def rep(i,*p):
    t=desc.get(i,K[i]['data']['description'])
    for a,b in p: assert a in t,(i,a); t=t.replace(a,b,1)
    desc[i]=t
rep('assurance',('un courtier voyou ?','un courtier sanctionné ?'),('le courtier voyou','le courtier'))
for i,x in {'decathlon':"Prix d'usine de 2021 et salaires de 2020, selon des documents internes publiés par Disclose.",'iphone':'Prix relevés le 24 décembre 2026.',
 'roses':"Bouquet type du guide Interflora, mai 2024. Marketing : publicité comprise, mais pas seulement."}.items(): desc[i]=x+'\n\n'+K[i]['data']['description']
rep('mcdonalds')
ops=[]
def titre_old(i): return K[i]['data']['title']
for i in sorted(set(titres)|set(dates)|set(coupes)|mini|set(autres)|set(desc)):
    v=K[i]['data']; o={}; add=[]
    ck=[dict(c) for c in v['checklist']]
    if i in dates:
        iso,j,w=dates[i]; o['publishAt']=iso; o['publishWhy']=w
        ck=[c for c in ck if not c['label'].startswith('Programmer :')]
        add.append(f'Dans Studio, changer la date de publication : {j}, 18 h')
    if i in coupes: add.append(f"Dans l'Éditeur de Studio, couper de {coupes[i]} jusqu'à la fin (la vidéo annoncée ne suit plus), puis vérifier l'écran de fin")
    if i in titres and titres[i]!=v['title']:
        assert len(titres[i])<=100
        o['title']=titres[i]; o['titles']=[titres[i]]
        if i!='gifi': add.append('Coller le nouveau titre')
    if i in desc and desc[i]!=v['description']: o['description']=desc[i]; add.append('Recoller la description corrigée')
    if i in mini and i!='gifi': add.append('Nouvelle miniature à venir (Claude)')
    add+=autres.get(i,[])
    for c in ck:
        if c['label'].startswith('Écran de fin'):
            if i in fin: c['label']=c['label'].split(' à partir de ')[0]+f' à partir de {fin[i]} : '+c['label'].split(' : ',1)[1]
            if 'GiFi' in c['label']: c['label']=c['label'].replace('vidéo GiFi','« Meilleure pour le spectateur »')
    if i=='ecoles': ck=[c for c in ck if 'Qui se sert' not in c['label']]
    if i=='gifi':
        o['publishAt']={'__delete__':True}; o['season']={'__delete__':True}; o['publishWhy']="En réserve. Sa place du 15 janvier va à Renault. À reprendre quand le repreneur sera connu."
        ck=[c for c in ck if not c['label'].startswith('Programmer :')]
    o['checklist']=[{'done':False,'label':'NOUVEAU : '+a[0].lower()+a[1:] if a[0]!='D' else 'NOUVEAU : '+a} for a in add]+ck
    if i=='mcdonalds': continue
    json.dump(o,open(i+'.json','w'),ensure_ascii=False,indent=1); ops.append({'op':'merge','path':'videos/'+i,'file_path':f'/home/user/Poutche/cabinet/kit_maj/{i}.json','ifVersion':K[i]['version']})
# calendrier
par={K[i]['data']['code']:i for i in K}
items=[]
for x in P['items']:
    c=x.get('code'); i=par.get(c)
    if c in('V30','V33','V34','V35') or (not c and '2027-04-01'<x['date']<'2027-05-01'): continue
    x=dict(x)
    if i in titres: x['title']=titres[i]
    if i in dates: x['date']=dates[i][0][:10]; x.pop('season',None)
    if c=='V06': x['status']='Publiée'
    if c=='V12': x['date']=''; x['status']='En réserve'; x.pop('season',None)
    items.append(x)
for c,d,t,s in [('V33','2027-01-15','Clio à 200 € par mois : à qui appartient la voiture ?',''),('V34','2027-01-26',"Airbag Takata : l'argent ne viendra pas tout seul",'Ouverture des demandes le 27 janvier'),
 ('V35','2027-02-19',"Au supermarché, le rayon du steak perd de l'argent",''),('V36','2027-03-19','Chez le véto, certains prix se décident sans lui',''),
 ('V37','2027-03-30','Ryanair : 26 € de carburant pour un billet à 16 €','Vacances de printemps, dès le 3 avril'),('V38','2027-04-02','Ouigo : le train pas cher a pris 30 % depuis 2019','Vacances de printemps, dès le 3 avril'),
 ('V39','2027-04-06','Spasfon et règles douloureuses : ce qui manque au dossier',''),('V40','2027-04-27','Permis : le forfait dit 20 heures, la moyenne dit 34','')]:
    items.append({k:v for k,v in dict(code=c,date=d,title=t,season=s,status='À faire').items() if v})
items.append(dict(date='2027-06-01',title='Perrier : ce que les agents ont vu dans les armoires',status='À faire'))
items.sort(key=lambda x:x['date'])
ds=[x['date'] for x in items]; assert len(ds)==len(set(ds)),[d for d in ds if ds.count(d)>1]
json.dump({'items':items,'updatedAt':'2026-12-27'},open('plan.json','w'),ensure_ascii=False,indent=1)
ops.append({'op':'merge','path':'channel/plan','file_path':'/home/user/Poutche/cabinet/kit_maj/plan.json','ifVersion':32})
print(json.dumps(ops))
import datetime


# plan editorial
md='\n'.join(f"| {x.get('code','')} | {x['date']} | {x['title']} | {x.get('season','')} | {x['status']} |" for x in items)
open('plan.md','w').write(md)
