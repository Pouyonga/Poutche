import json,re,html,os
R=os.path.dirname(os.path.abspath(__file__))+'/..'
e=lambda s:html.escape(str(s),quote=False)
def md(s):
    s=e(s); s=re.sub(r'\bPARI\b','Pari',s); s=re.sub(r'\bPROUVÉ\b','Prouvé',s); s=re.sub(r'\bPROBABLE\b','Probable',s); s=re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)',r'<a href="\2">\1</a>',s); return re.sub(r'\*\*([^*]+)\*\*',r'<b>\1</b>',s)
def tab(h,rows,cl='stack',raw=False):
    f=(lambda x:x) if raw else md
    return f'<div class="scroll"><table class="{cl}"><thead><tr>'+''.join(f'<th>{x}</th>' for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{f(c)}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def mdtab(path,start):
    L=open(f'{R}/rapports/{path}').read().split('\n'); i=next(k for k,l in enumerate(L) if l.startswith(start)); o=[]
    for l in L[i:]:
        if not l.startswith('|'): break
        o.append([c.strip() for c in l.strip().strip('|').split('|')])
    return o[0],o[2:]
clean=lambda s:re.sub(r'(Image (déjà montée|existante) : )?/home/user/Poutche/cabinet/miniatures/\w+\.jpg(, 1280 x 720)?\. ?','',str(s)).replace('Image déjà montée : miniatures/permis.jpg, 1280 x 720. ','').replace("miniatures/sources_images.txt","la liste des crédits")
li=lambda a:'<ul>'+''.join(f'<li>{md(x)}</li>' for x in (a if isinstance(a,list) else [a]))+'</ul>'
P=json.load(open(R+'/page/bulletin.json'))

# premiere seconde faible, relevee dans les audits
w={}
for f in('audit_1.md','audit_2.md'):
    for b in re.split(r'\n### ',open(f'{R}/rapports/{f}').read())[1:]:
        c=re.match(r'V(\d\d)',b); m=re.search(r'[Pp]remière seconde faible[^\d]{0,14}(\d+:\d\d)',b)
        if c and m: w['V'+c[1]]=m[1]
PLACE={'V12':'réserve','V13':'19/01','V15':'29/01','V16':'13/04','V22':'20/04','V30':'retirée'}
bul=[]
for v,n,d,note,fo,fa,ac in P:
    bul.append([f'<b>{e(n)}</b><small>{v}, {PLACE.get(v,d)}</small>',f'<span class="n">{note}</span>',e(fo),e(fa)+(f'<small>Première seconde faible : {w[v]}</small>' if v in w else ''),e(ac)])

IDS=[('takata','26 janvier',75),('renault','15 janvier',75),('perrier','réserve, 1er juin',72),('veterinaires','19 mars',69),('supermarche','19 février',69),('spasfon','6 avril',68),('ryanair','30 mars',68),('permis','27 avril',65),('agence','réserve',61),('darty_seb','réserve',55)]
IDS.sort(key=lambda x:(-x[2],x[0]!='renault'))
S={i:json.load(open(f'{R}/sujets/{i}.json')) for i,_,_ in IDS}
AV={'takata':82,'renault':80,'perrier':75,'veterinaires':83,'supermarche':82,'spasfon':79,'ryanair':74,'permis':82,'agence':78,'darty_seb':77}
COURT={'takata':'Airbags Takata','renault':'Renault et la Clio louée','perrier':'Perrier','veterinaires':'Vétérinaires','supermarche':'Rayon du supermarché','spasfon':'Spasfon','ryanair':'Ryanair','permis':'Permis de conduire','agence':'Agence immobilière','darty_seb':'Darty, Boulanger et SEB'}
VERD={
'renault':'Votre premier pari. La demande est prouvée, le terrain est occupé.',
'takata':'La suite du premier pari. Dater au jour près.',
'perrier':'Fort, mais des procédures sont en cours. Au début de l’été.',
'veterinaires':'Presque personne ne tient ce sujet. La demande n’est pas prouvée.',
'supermarche':'Le tableau n’a pas été trouvé ailleurs. Aucun titre ne dit combien vous perdez.',
'spasfon':'Un avis officiel de 2017, à dater dès la première phrase.',
'ryanair':'Sujet usé, mais le même vol à trois prix est à nous.',
'permis':'Seulement avec un vrai contrat d’auto-école, noms cachés.',
'agence':'Le document est solide, l’envie de cliquer est faible. Pas maintenant.',
'darty_seb':'À sortir seulement quand la cour d’appel aura jugé.'}
det=[]
for i,dat,_ in IDS:
    d=S[i]; m=d['miniature']; p=d['preuve']; c=d['calcul']; dr=d['droit']; nf=d['note_finale']
    img=f'<img src="{i}.jpg" alt="Miniature d’essai : {e(m["mots"])}" width="1280" height="720" loading="lazy">' if i in('renault','permis','perrier') else ''
    o=''.join(f'<tr><td class="t">{e(x["temps"])}</td><td><q>{e(x["voix"])}</q><small>{md(x["image"])}</small></td></tr>' for x in d['ouverture'])
    pl=''.join(f'<li><b>{e(x["temps"])} : {e(x["titre"])}</b> {md(x["contenu"])}</li>' for x in d['plan'])
    su=''.join(f'<li><b>{e(x["nom"])}.</b> {md(x["pourquoi_on_y_croit"])} <em>Ce que dit le document :</em> {md(x["document_qui_ecarte"])} '+' '.join(f'<a href="{l.strip()}">Document</a>' for l in x['lien'].split(' ; '))+f', p. {e(x["page"])}</li>' for x in d['suspects']) or '<li>Aucun, volontairement : dix vidéos au même plan se ressembleraient trop. Celle-ci répond tout de suite, puis explique.</li>'
    ps=lambda a,b:f'<div><b>{md(a)}</b><p>{md(b)}</p></div>'
    ca=f'<p>{md(c["hypotheses"])}</p>'+('' if c['profil1']=='Retiré' else f'<div class="duo">{ps(c["profil1"],c["resultat1"])}{ps(c["profil2"],c["resultat2"])}</div>')+f'<p><b>Limites.</b> {md(c["limites"])}</p>'
    so=''.join(f'<li><a href="{x["lien"]}">{e(x["nom"])}</a><small>{e(x["page"])}</small></li>' for x in d['sources'])
    ks=[(k,v) for k,v in nf.get('detail',nf).items() if isinstance(v,(int,float)) and k!='total']
    mx=[30,20,15,15,10,5,5]; nm=['Clic','Demande','Rétention','Preuve','Originalité','Durée de vie','Faisabilité']
    nn=', '.join(f'{a} {v}/{z}' for a,(k,v),z in zip(nm,ks,mx))
    det.append(f'''<details id="s-{i}"><summary><span class="n">{nf["total"]}</span><span><b>{e(d["titre"])}</b><small>{COURT[i]}, {dat}, {e(d["duree"].split(".")[0])}. Feu {d["feu"]}.</small></span></summary><div class="in">
<p class="big">{VERD[i]}</p><p><b>{md(d["croyance"])}</b><br>{md(d["document_dit"])}</p>
<h4>La miniature</h4>{img}<p class="mot">{e(m["mots"])}</p><p>{md(clean(m["description"]))}</p>
<h4>Les 45 premières secondes, mot à mot</h4><table class="ouv"><tbody>{o}</tbody></table>
<h4>Le plan, minute par minute</h4><ol class="plan">{pl}</ol>
<h4>Faux suspects et idées fausses</h4><ul>{su}</ul>
<h4>Le moment « La preuve »</h4><blockquote><mark>{e(p["phrase_exacte"])}</mark></blockquote><p><a href="{p["lien"]}">{e(p["document"])}</a>, p. {e(p["page"])}. À {e(p["moment"])}.</p><p>{md(p["mise_en_scene"])}</p>
<h4>Le calcul pour le spectateur</h4>{ca}
<h4>Le moment qui étonne</h4><p>{md(d["wow"])}</p>
<h4>La fin et le commentaire à épingler</h4><p>{md(d["fin"])}</p><p><b>À épingler :</b> {md(d["question_epinglee"])}</p>
<h4>Ce que l’on peut dire, et ne pas dire</h4><p><b>Permis</b></p>{li(list(dict.fromkeys(dr["permis"])) if isinstance(dr["permis"],list) else dr["permis"])}<p><b>Interdit</b></p>{li(list(dict.fromkeys(dr["interdit"])) if isinstance(dr["interdit"],list) else dr["interdit"])}<p><b>Réponse de la marque.</b> {md(dr["reponse_de_la_marque"])}</p><p><b>Recours.</b> {md(dr["recours"])}</p>
<h4>Le concurrent jaloux, et notre parade</h4><p>{md(d["concurrent"])}</p><p><b>Parade.</b> {md(d["parade"])}</p>
<h4>Ce qui reste un pari</h4>{li(d["pari"])}
<h4>Sources</h4><ul class="src">{so}</ul>
<p class="soft">Note : {nn}. Elle était de {AV[i]} avant le tribunal. C’est un jugement, pas une mesure.</p></div></details>''')

haut=[]
for k,(i,dat,_) in enumerate(IDS,1):
    d=S[i]; p=d['preuve']
    haut.append([str(k),f'<a href="#s-{i}"><b>{COURT[i]}</b></a><small>{e(d["document_dit"])}</small>',f'<span class="n">{d["note_finale"]["total"]}</span>',f'<a href="{p["lien"]}">{e(p["document"])}</a>, p. {e(p["page"])}'])
bas=[
('Fruits et légumes bio',74,'+57 % au supermarché, +12,5 % en circuit court. Mais le non bio y coûte 23 % de plus.','https://www.senat.fr/rap/r25-632-1/r25-632-11.pdf','Sénat, rapport 632, mai 2026, p. 89 et 257'),
('Ouigo',73,'Prix aux 100 km : +30 % depuis 2019, contre +9 % pour les autres TGV.','https://www.autorite-transports.fr/wp-content/uploads/2026/06/art-bilan-ferroviaire-france-premiers-chiffres-2025.pdf','Autorité des transports, chiffres 2025, PDF p. 5'),
('Alarmes Verisure',72,'48,1 € encaissés par mois et par client, 12,3 € pour le servir (tout le groupe).','https://mb.cision.com/Main/5387/4418856/4351689.pdf','Verisure, 3e trimestre 2026, PDF p. 9 et 11'),
('Argent oublié (Ciclade)',70,'En 2025, 89 millions versés à l’État après trente ans d’oubli.','https://www.banquedesterritoires.fr/comptes-et-contrats-inactifs-ciclade-restitue-164-millions-deuros-aux-beneficiaires-en-2025','Banque des Territoires, 17 mars 2026, page web'),
('Eau du robinet',69,'Un litre sur cinq repart dans la nature. Le rapport contient trois erreurs à faire confirmer.','https://www.eaufrance.fr/sites/default/files/documents/rapport_sispea_2024_vf.pdf','Observatoire de l’eau, données 2024, PDF p. 54'),
('Baguette',69,'Le blé ne pèse que 6,2 % du prix hors taxe. *','https://www.franceagrimer.fr/sites/default/files/2026-12/12_2026_Section_7_pain_V3.pdf','Observatoire des prix 2026, section 7, PDF p. 3 à 5'),
('Autoroutes',68,'La formule de hausse des péages est signée par l’État.','https://www.ecologie.gouv.fr/politiques-publiques/peages-autoroutes-france','Ministère des Transports, page web'),
('Réparations sans pièce',68,'Plus d’une réparation sur deux se fait sans changer une pièce.','https://www.fnacdarty.com/wp-content/uploads/2025/10/cp-fnac-darty-baromeetre-sav-2025-vf.pdf','Fnac Darty, baromètre 2025, p. 1'),
('Appareil auditif',68,'Revendu 3 à 3,5 fois son prix d’achat. Chiffres de 2016. *','https://www.autoritedelaconcurrence.fr/fr/entityprint/pdf/node/614','Autorité de la concurrence, 2016, p. 1 et 2'),
('Recharge électrique',68,'Des tarifs jugés « opaques », et variables sur une même borne. *','https://autoritedelaconcurrence.fr/sites/default/files/integral_texts/2024-06/24a03_wcouv.pdf','Autorité de la concurrence, avis 24-A-03, p. 6 et 87'),
('Panier de légumes',67,'Environ la moitié du prix s’ajoute après l’expédition. *','https://www.franceagrimer.fr/sites/default/files/2026-12/14_2026_Section_9_Fruits%20et%20L%C3%A9gumes%20%26%20pomme%20de%20terre.pdf','Observatoire des prix 2026, section 9, PDF p. 12 et 13'),
('Timbre',65,'1,67 € au 1er janvier 2027. *','https://www.arcep.fr/uploads/tx_gsavis/26-1295.pdf','Arcep, avis 2026-1295, p. 3 à 5'),
('Copie privée',65,'16,80 € compris dans le prix d’un téléphone neuf de 64 Go ou plus.','https://www.culture.gouv.fr/en/mc/content/download/394712/file/CR%20du%2019%20juin%202026.pdf?version=2','Commission copie privée, 19 juin 2026, p. 12'),
('Heures creuses',64,'11 millions de foyers voient leurs heures changer. *','https://www.cre.fr/fileadmin/Documents/Communiques_de_presse/2025/250206_FAQ_HP-HC.pdf','Commission de l’énergie, février 2025, p. 2 et 3'),
('Prime énergie',63,'Chaque ménage l’a financée à hauteur de 164 € en 2023.','https://www.ccomptes.fr/sites/default/files/2024-09/20240917-Certificats-economie-energie_0.pdf','Cour des comptes, 2024, p. 11')]
basr=[[str(k),f'<b>{n}</b><small>{t}</small>',f'<span class="n">{x}</span>',f'<a href="{l}">{dd}</a>'] for k,(n,x,t,l,dd) in enumerate(bas,11)]

N='<b class="new">Nouvelle</b>'
cal=[
('29 déc.','Costco','Coupez de 5:19 à la fin : la suite annoncée est fausse.'),
('1er janv.','Basic-Fit',''),
('5 janv.','Soldes : qui gagne encore de l’argent à −50 % ?','Titre corrigé.'),
('8 janv.','Nike : l’erreur qui lui a coûté cher','Titre corrigé.'),
('12 janv.','Banques','Annonce de fin à couper : GiFi ne suit plus.'),
('15 janv.',N+'Clio à 200 € par mois : à qui appartient la voiture ?','À la place de GiFi, qui n’est pas encore programmée.'),
('19 janv.','Netflix','Vérifier le prix la veille.'),
('22 janv.','Médicaments','Annonce de fin à couper.'),
('26 janv.',N+'Airbag Takata : l’argent ne viendra pas tout seul','La veille de l’ouverture des demandes.'),
('29 janv.','Marques disparues','Décalée de trois jours. Annonce de fin à couper.'),
('2 févr.','Forfait de ski','Lire la licence de 28 clips avant.'),
('5 févr.','Roses',''),('9 févr.','Montblanc, Lacoste, Jimmy Choo : ils ne fabriquent pas leur parfum','Titre et photo corrigés.'),
('12 févr.','IKEA','Miniature avec votre propre photo.'),('16 févr.','iPhone','Annonce de fin à couper.'),
('19 févr.',N+'Au supermarché, le rayon du steak perd de l’argent','À la place d’Écoles, la moins bien notée de février.'),
('23 févr.','Coca-Cola : pourquoi vous payez presque le double','Titre corrigé.'),
('26 févr.','Tesla : le neuf baisse de 8 500 €, et le vôtre ?','Titre corrigé.'),
('2 mars','Uber Eats','Miniature corrigée.'),('5 mars','Imprimantes','Vérifier l’audience Epson du 25 février.'),
('9 mars','Decathlon : 13 € en magasin, 6,41 € à la sortie de l’usine','Titre corrigé.'),
('12 mars','Assurance téléphone','Retirer « voyou ».'),('16 mars','Œufs de Pâques','Annonce de fin à couper.'),
('19 mars',N+'Chez le véto, certains prix se décident sans lui','À la place de la seconde vidéo Lidl, dont le titre est faux.'),
('23 mars','Lunettes','Changer le visage.'),('26 mars','Temu : 26 chargeurs sur 27 recalés, dans les colis','Miniature corrigée.'),
('30 mars',N+'Ryanair : 26 € de carburant pour un billet à 16 €','Date déjà prévue, titre et preuve refaits.'),
('2 avril',N+'Ouigo : le train pas cher a pris 30 % depuis 2019','Duo voyage avec Ryanair. Fiche détaillée à écrire.'),
('6 avril',N+'Spasfon et règles douloureuses : ce qui manque au dossier','Écrire aux deux laboratoires avant le 26 mars.'),
('13 avril','Marques de distributeur','Venue du 29 janvier. Annonce de fin à couper.'),
('20 avril','Écoles de commerce','Venue du 19 février. Titre et fin corrigés.'),
('27 avril',N+'Permis : le forfait dit 20 heures, la moyenne dit 34','Seulement avec un vrai contrat.')]
T={'Temu : 26 chargeurs sur 27 recalés, dans les colis':'Temu'}
calr=[[f'<b>{a}</b>',T.get(b,b),c or 'Rien ne change.'] for a,b,c in cal]

en=[
('GTA 6','1 100','0,7 %','23','non affiché','**Sujet et titre.** Le titre ne dit pas ce que vous y perdez.'),
('Black Friday','826','1,4 %','32','2:11 (32 %)','**Titre neutre et miniature chargée**, puis ouverture : environ 48 % des gens restants à 0:32.'),
('Vinted','731','1,6 %','75','3:19 (47 %)','**Clic, puis début trop lent.** 88 % à 0:10, 44 % à 1:04. Le 19 % promis arrive à 2:58.'),
('Lidl','344','3,2 %','97','1:47 (32 %)','**Le début.** Environ 88 % puis 58 à 62 % entre 0:10 et 0:13.'),
('Shein','240','4,6 %','18','2:39 (51 %)','Pas de problème visible. Trop peu montrée pour conclure.'),
('McDonald’s','172','4,1 %','29','4:16 (58 %)','**Votre meilleure.** YouTube la propose à côté d’autres vidéos de restauration rapide.')]
barres=''.join(f'<div class="bar"><span>{n}</span><i style="width:{float(c.split()[0].replace(",","."))/4.6*100:.0f}%"></i><b>{c}</b></div>' for n,_,c,_,_,_ in en)

frh,frr=mdtab('veille_fr.md','| Chaîne | Abonnés | Vidéos')
fr=[[r[0],r[1],r[3],r[5],r[6]] for r in frr]
anh,anr=mdtab('veille_fr.md','| Chaîne | Titre | Vues'); an=[[f'**{r[0]}** '+r[1],r[2],r[4],r[5]] for r in anr]
M=open(f'{R}/rapports/veille_monde.md').read().split('### Plus de 50 000')
mo1=mdtab('veille_monde.md','| Chaîne (pays)')[1]
import tempfile
open('/tmp/_m.md','w').write(M[1]); L=[l for l in M[1].split('\n') if l.startswith('|')]
mo2=[]
for l in L[2:]:
    c=[x.strip() for x in l.strip().strip('|').split('|')]
    if len(c)!=5: break
    mo2.append(c)
os.remove('/tmp/_m.md')
nb=len(fr)+len(mo1)+len(mo2)

lec=[
('Renversez une croyance, ne racontez pas une marque.','Probable','« Le faux fromage ? » et Lidl « pas cher » qui ruine ont marché. Contre-exemple : Fynora fait presque pareil et obtient 824 vues.','Écrire « Vous croyez que… Le document dit que… » avant chaque vidéo.'),
('Le sujet pèse plus que la recette.','Prouvé sur cet échantillon','La même chaîne fait 57 000 ou 58 vues avec le même style. 51 petites chaînes, 589 vidéos : 220 vues au milieu du classement, 6,6 % à 10 000 ou plus.','Choisir le sujet et la miniature avant d’écrire.'),
('Copier un gagnant ne donne rien.','Prouvé','Auchan : 151 000 vues et 38 vues avec le même titre.','Prendre l’idée, jamais le titre ni l’image.'),
('« Qui fabrique vraiment… » est usé.','Probable','12 vidéos de petites chaînes, aucune à 10 000. Contre-exemple : les moteurs Dacia, 73 000. Sept des douze viennent d’une seule chaîne.','Titres refaits pour les marques de distributeur, Coca-Cola et Decathlon.'),
('Une seule chose connue, énorme, et une contradiction visible.','Probable','Poulet cuit moins cher que le cru : 154 000 vues, 8 150 abonnés. 158 miniatures regardées. Mais des vidéos ratées ont aussi un objet énorme.','Un objet, une étiquette, trois mots au plus.'),
('« Comment ils gagnent de l’argent » ne suffit pas.','Prouvé sur cet échantillon','530 des 2 915 vidéos étrangères ont moins de 100 vues, dont beaucoup de prix expliqués.','Partir de ce que le spectateur croit, jamais du modèle économique.'),
('Quand une vidéo part, on fait la voisine, pas la même.','Probable','McDo : 813 000 puis 11 000. BHV : 58 000 puis 270. À l’inverse, Monde Capital enchaîne Renault (33 000) puis Stellantis (57 000) avec 199 abonnés.','Renault le 15 janvier, Takata le 26 janvier.')]
lecr=''.join(f'<li><h3>{a}</h3><p><b>{b}.</b> {c}</p><p><b>Pour nous.</b> {d}</p></li>' for a,b,c,d in lec)

seu=[
('48 heures','Moins de 300 affichages','Ne rien toucher : il n’y a rien à lire.'),
('48 heures','300 à 499 affichages, 3 clics ou moins','Attendre 500.'),
('48 heures','500 affichages, 7 clics ou moins (1,5 %)','**Changer la miniature**, une seule fois.'),
('48 heures','500 affichages, 8 à 19 clics','**Garder.** Zone grise.'),
('48 heures','500 affichages, 20 clics ou plus (4 %)','**Garder**, et préparer une suite.'),
('7 jours','1 000 affichages, dont 500 depuis le changement, et moins de 2 %','**Changer le titre**, sans toucher à l’image.'),
('7 jours','50 vues engagées, moins de 30 % des gens encore là à 0:30','L’ouverture est ratée. La corriger dans la suivante, pas dans celle-ci.'),
('28 jours','1 500 affichages, moins de 2 % après les deux essais','**Classer.** On n’y revient plus.'),
('28 jours','100 vues engagées, plus de 40 % regardés, moins de 2 % de clics','Bonne vidéo mal emballée : refaire titre **et** miniature.'),
('28 jours','Trois fois plus d’affichages que nos autres vidéos','**Faire une suite** du même type, avec une marque voisine.'),
('4 vidéos','2 500 affichages au total, toujours sous 2 %','**Abandonner ce type de titre.**'),
('8 vidéos','5 000 affichages au total, aucun progrès de clic ni de durée','**Abandonner le format** documentaire tel qu’il est. Pas avant.')]
expe=[
('La nouvelle méthode','Les nouvelles vidéos contre les anciennes sorties la même période.','Clics additionnés par groupe, le 5 mars. Il faut environ 2 800 affichages de chaque côté.','Si les nouvelles ne font pas mieux : la croyance renversée n’est pas la bonne clé. On suit alors la demande, avec des marques déjà recherchées.'),
('L’étiquette','Sur une vidéo sous 7 clics pour 500 affichages : seule la miniature change, pour la version à étiquette. Même titre.','Les 500 affichages suivants. À refaire sur trois vidéos.','Moins de deux réussites sur trois : on garde l’objet seul, sans étiquette.'),
('Le titre seul','Au 7e jour, sur une vidéo sous 2 % : seul le titre change, pour « Vous croyez / le document dit ».','500 affichages après le changement.','Si rien ne bouge sur deux vidéos : le problème est le sujet. On arrête de retoucher.'),
('Le duo de sujets voisins','Renault, puis Takata onze jours après. Rien d’autre de spécial.','Dans Studio, « Suggestions » : les vidéos voisines de Takata parlent-elles d’auto ?','Si, à 28 jours, moins d’une vidéo voisine sur trois parle d’auto : les duos ne servent à rien.'),
('La demande d’abonnement','Juste après « La preuve » dans Renault et Supermarché, à la fin dans Takata et Vétérinaires.','Vues pour un abonné. Objectif : 250.','Pas de verdict avant 5 000 vues cumulées. Au-delà de 400 vues par abonné : changer la phrase.')]
aut=[
('La nouvelle stratégie est restée dans un dossier','19 des 20 vidéos du stock ont le même plan.','Trois nouvelles vidéos sortent avant le 20 février, et leurs miniatures passent avant leur texte.','Moins de deux nouvelles sorties au 5 février.'),
('Trop peu de clics','Environ 60 clics pour 3 413 affichages, soit 1,8 %, sur vos six vidéos.','Chaque miniature est posée à côté de trois rivales, en taille téléphone. Sous 9 sur 10, on refait.','Au 19 janvier, trois des cinq dernières sorties à 7 clics ou moins sur 500.'),
('Rien ne distingue la chaîne','17 chaînes portent votre nom. YouTube écarte de la publicité les vidéos interchangeables.','L’étiquette retournée, un sous-titre unique, trois plans différents, une phrase d’avis à chaque fin.','Fin février, plus de 400 vues pour un abonné.'),
('Les gens partent avant l’histoire','44 % seulement encore là à 1:04 sur Vinted.','Le fait du titre dit avant 0:08. Aucune histoire de l’entreprise avant 1:30.','Moins de la moitié des gens à 0:45 sur deux vidéos.'),
('Plus personne au volant après le 23 janvier','Prix, taux et procès vont bouger pendant que le stock sort seul.','Une liste de vérifications datées, deux minutes chacune, et deux suites écrites d’avance.','Une erreur signalée en commentaire, sans réponse pendant trois jours.')]
ver=['18 janvier : prix de Netflix','26 janvier au matin : Takata (ouverture, enquête, bilan). Si l’ouverture est repoussée, on ne publie pas','1er février : nouveau taux du Livret A, à mettre dans le commentaire épinglé de Banques','26 février : audience Epson','1er mars : tarifs affichés par Uber Eats','15 mars : cacao et prix des œufs','18 mars : règle d’affichage des vétérinaires, et réponse éventuelle des réseaux','29 mars : les deux prix d’août chez Ryanair','3 avril : avis, prix et taux du Spasfon','26 avril : prix du code et heures obligatoires du permis']

ctx=dict(bul=tab(['Vidéo','Note','Point fort','Point faible','Action'],bul,raw=True),en=tab(['Vidéo','Affichages','Clics','Vues','Regardé','Ce qui a coincé'],en),barres=barres,
fr=tab(['Chaîne','Abonnés','Vues habituelles','Meilleure','Pire'],fr),an=tab(['Vidéo','Vues','Âge','Durée'],an),mo=tab(['Chaîne','Abonnés','Vues habituelles','Vidéos hors norme','Ratés'],mo1+mo2),
nb=nb,nfr=len(fr),nmo=len(mo1)+len(mo2),nan=len(an),lec=lecr,
haut=tab(['Rang','Sujet et document','Note','Preuve'],haut,raw=True),bas=tab(['Rang','Sujet et document','Note','Preuve'],basr,raw=True),det=''.join(det),
r0=''.join(f'<p><q>{e(x["voix"])}</q></p>' for x in S['renault']['ouverture'][:6]),
cal=tab(['Date, 18 h','Vidéo','Ce qui change'],calr,raw=True),seu=tab(['Quand','Ce que vous lisez','Décision'],seu),
expe=''.join(f'<li><h3>{a}</h3><p>{b}</p><p><b>On regarde.</b> {c}</p><p><b>On change d’avis.</b> {d}</p></li>' for a,b,c,d in expe),
aut=tab(['Cause','Pourquoi c’est crédible','Ce qui change maintenant','Le signe à surveiller'],[[f'**{a}**',b,c,d] for a,b,c,d in aut]),ver=li(ver),date='27 décembre 2026')
t=open('modele.html').read()
for k,v in ctx.items(): t=t.replace('{{'+k+'}}',str(v))
assert '{{' not in t,re.findall(r'\{\{\w+\}\}',t)
h,m0=t.split('<main>')
def typo(x):
    if x.startswith('<'): return x
    x=re.sub(r"(?<=\w)'(?=\w)",'’',x); x=re.sub(r' (?=[»€%:?!;])','\u00a0',x); x=x.replace('« ','«\u00a0'); return re.sub(r'(?<=\d) (?=\d{3}\b)','\u202f',x)
t=h+'<main>'+''.join(typo(x) for x in re.split(r'(<[^>]+>)',m0))
os.makedirs('sortie',exist_ok=True); open('sortie/index.html','w').write(t)
import shutil
for i in('renault','permis','perrier'): shutil.copy(f'{R}/miniatures/{i}.jpg','sortie/')
print(len(t),nb,len(an),len(w),[len(x) for x in(fr,mo1,mo2)])
