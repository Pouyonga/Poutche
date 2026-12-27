import json,re,html,os,shutil
T='rendus/top/'; O='page/'; os.makedirs(O,exist_ok=True)
for f in ('carte','japon','abidjan'): shutil.copy(f'rendus/images/final/{f}.jpg',O)
ordre='carte noms est euros jumeau japon ghana abidjan midway gares'.split()
dates=dict(carte='sam. 16 janvier',noms='mer. 27 janvier',est='sam. 30 janvier',euros='sam. 23 janvier',jumeau='en réserve',japon='mer. 10 février',ghana='mer. 17 février',abidjan='sam. 6 février',midway='sam. 13 février',gares='sam. 20 février')
def net(s):
    s=re.sub(r'Image faite : images/final/\w+\.jpg\. ','',s)
    s=re.sub(r"Concept changé : aucune photo.*?Nouvelle image : ",'',s)
    s=re.sub(r"\s*Données et essai faits par le vérificateur : \S+\.png[^.]*\.?",'',s)
    s=re.sub(r"[^.(]*\(?\s*(?:/tmp/)?[\w/.-]*(?:verif_\w+\.py|droits\.md|attaque\.md|calcul_jumeau)[^.]*\.",'',s)
    s=s.replace(', voir droits.md','').replace('« ','«\u00a0').replace(' »','\u00a0»').replace(' ?','\u00a0?').replace(' !','\u00a0!')
    return s.replace('—',',').strip()
def m(o):
    if isinstance(o,str):return net(o)
    if isinstance(o,list):return [m(x) for x in o]
    if isinstance(o,dict):return {k:m(v) for k,v in o.items()}
    return o
L=[]
for k in ordre:
    j=m(json.load(open(T+k+'.json')))
    if k=='japon': j['note_clic']="7,5/10 : l'éclair accroche tout de suite. Mais le Japon est fin en petit et, sans le titre, on peut penser à un séisme."
    if k=='abidjan': j['note_clic']="7/10 : très lisible en petit. Mais ce n'est que du texte, et c'est faible pour qui ne connaît pas le mot."
    if k=='carte': j['note_clic']="8/10 : l'anomalie se voit sans lire. Mais une partie du public connaît déjà l'erreur du Groenland, et l'actualité a presque quatre mois."
    j['date']=dates[k]; j['img']=k in('carte','japon','abidjan')
    for x in('titres_ecartes','miniatures_ecartees'): j.pop(x,None)
    L.append(j)
s=json.dumps(L,ensure_ascii=False).replace('</','<\\/')
print(set(re.findall(r'\S*(?:/tmp|rendus|\.md|\.py|scratchpad)\S*',s)))
open(O+'index.html','w').write(open('modele.html').read().replace('/*SUJETS*/[]',s))
