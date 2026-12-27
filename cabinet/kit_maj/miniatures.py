# Fiches du Kit : 8 nouvelles miniatures + dernières descriptions. usage : python3 miniatures.py <export de la base>
import json,sys,os
D={}
for l in open(sys.argv[1]):
    try: d=json.loads(l)
    except Exception: continue
    if 'id' in d: D[d['id']]=d
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'miniatures')
M={ # id : (code, blob, texte, levier, note)
'parfums':('V19','e6b68cb735cd5dca3579e9e7c3cd48ea','FAIT PAR QUI ?','Question','7/10. Il manque une photo de vrai flacon Lacoste ou Montblanc'),
'ikea':('V20','8b941012f094941c3bb3b6cb17c8287e','JUSTE UN TRUC ?','Humour','8/10. Il manque une photo de votre sac bleu Ikea plein'),
'ecoles':('V22','d94e7a1ebd6f8a15d9ec856a4a7998d5','25 % POUR LES SALAIRES','Chiffre','7,5/10. Le sujet « école » se lit bien, le chiffre demande une seconde de réflexion'),
'tesla':('V24','41e9679f2acd89819262500aaaa1929f','−8 500 € EN JANVIER 2023','Perte','8,5/10. Très claire, mais sans émotion humaine'),
'ubereats':('V25','6bd74280a972fa3855ec282f68ffe535','30 % POUR QUI ?','Question','9/10'),
'assurance':('V28','de720bcbcbb33ea53f9856af036322fd','2 € SUR 10 REVIENNENT AUX CLIENTS','Perte','9/10'),
'lunettes':('V31','405b1d8298b661c2ccbcb164f30451ec','340 € EN MOYENNE','Étonnement','9/10'),
'temu':('V32','8d30b336c675c2db45d82dcc800f463d','26 SUR 27 CHARGEURS RECALÉS','Preuve','8/10. Il manque une photo de votre propre chargeur')}
def sub(t,a,b): assert t.count(a)==1,(a,t.count(a)); return t.replace(a,b)
W={}
for i,(c,blob,t,lev,n) in M.items():
    d=D[i]['data']; k=d['kitFiles']; u='/_blob/'+blob
    k['thumbs']=[{'letter':'A','lever':lev,'name':c+'-miniature.jpg','path':u,'preview':u,'text':t}]
    ck=[x if x['label']!='NOUVEAU : nouvelle miniature à venir (Claude)' else {'done':False,'label':f'NOUVEAU : si la vidéo est déjà programmée, remplacer la miniature dans YouTube Studio par « {t} »'} for x in d['checklist']]
    assert ck!=d['checklist']
    W[i]={'kitFiles':k,'checklist':ck,'thumbTestHow':f'Une seule miniature par vidéo, sans « Tester et comparer ». Note de Claude : {n} (un avis, pas une mesure).'}
W['ikea']['description']=sub(D['ikea']['data']['description'],'Photo de la miniature et photos des produits : ikea.com.','Photo de la miniature : « Flat Packs », Michael Coghlan, Flickr, licence CC BY-SA 2.0, recadrée et détourée (https://www.flickr.com/photos/mikecogh/53588715560/). Photos des produits : ikea.com.')
def new(i,l): return [{'done':False,'label':'NOUVEAU : '+l}]+D[i]['data']['checklist']
g=D['gta6']['data']['description']
g=sub(g,"GTA 6 a coûté plus d'un milliard de dollars… et l'avait déjà remboursé en précommandes avant sa sortie.","GTA 6 aurait coûté plus d'un milliard de dollars, et l'aurait déjà remboursé en précommandes avant sa sortie, selon des estimations.")
g=sub(g,"Les chiffres de vente de GTA 6 cités sont des estimations : Take-Two n'avait pas publié de chiffres officiels au moment de la réalisation.","Mise à jour : le 20 novembre 2026, l'éditeur Take-Two a annoncé 3,79 milliards de dollars de ventes au détail le premier jour, selon ses propres estimations : https://www.take2games.com/ir/news/grand-theft-auto-vi-shatters-entertainment-box-office-records\nLes chiffres de vente cités dans la vidéo sont des estimations, faites avant cette annonce.")
W['gta6']={'description':g,'checklist':new('gta6','recoller la description')}
W['ski']={'description':sub(D['ski']['data']['description'],"En dix-sept ans, la journée de ski a pris 40 % en France, inflation déjà retirée.","En dix-sept ans, la journée de ski a pris 40 % en France, inflation déjà retirée (recette moyenne par journée vendue, pas le prix affiché)."),'checklist':new('ski','recoller la description')}
t="Lidl : pourquoi c'est vraiment moins cher"
W['lidl']={'title':t,'titles':[t],'checklist':new('lidl','coller le nouveau titre')}
m=D['mcdonalds']['data']; ls=m['description'].split('\n'); j=[n for n,x in enumerate(ls) if 'colle ici le lien' in x]; assert len(j)==1; del ls[j[0]]
W['mcdonalds']={'description':'\n'.join(ls).replace('\n\n\n','\n\n'),'checklist':[{'done':False,'label':'NOUVEAU : recoller la description (elle contenait « colle ici le lien »)'}]+[x for x in m['checklist'] if 'coller le lien de la vidéo Black Friday' not in x['label']]}
out=[]
for i,w in W.items():
    f=f'{O}/{i}.json'; json.dump(w,open(f,'w'),ensure_ascii=False,indent=1); out.append({'op':'merge','path':'videos/'+i,'file_path':f,'ifVersion':D[i]['version']})
print(json.dumps(out))
