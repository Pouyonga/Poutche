import json
# (qui, texte, pause). V = Victoire ; LUI = vraie voix enregistrée au téléphone (texte espéré : on garde SES mots).
# {PRENOM} : son prénom seulement s'il est d'accord, sinon « un habitant d'Abidjan ».
PRENOM=None
P=[
("LUI","Ce soir, on va s'enjailler !",.3),
("V","S'enjailler, c'est faire la fête. Regarde ce que le Larousse écrit à côté : « mot nouchi ». Le nouchi, c'est l'argot d'Abidjan, en Côte d'Ivoire.",.3),
("V","Alors, comment un mot de la rue, à Abidjan, a-t-il fini dans ton dictionnaire ?",.6),
("V","Voici un Larousse de mille neuf cent neuf. On cherche. Enjabler. Enjablure. Et juste après, enjaler. S'enjailler irait pile entre les deux. Il n'y a rien.",.5),
("V","Tu entends peut-être l'anglais « enjoy » là-dedans. Le Larousse d'aujourd'hui aussi. Mais plus bas, sur cette même page, il manque un deuxième mot. Garde-le en tête : on y reviendra… avec un roi.",.8),

("V","D'abord, un petit test. Voici quatre mots qu'on entend à Abidjan. Trois sont dans le Larousse en ligne. Un seul n'y est pas. Écoute les quatre, puis choisis.",.4),
("LUI","Cadeauter.",1.0),("LUI","Siester.",1.0),("LUI","Zouglou.",1.0),("LUI","Gaou.",.8),
("V","Alors, lequel ?",2.8),
("V","Cadeauter, offrir un cadeau : il y est. Siester, faire la sieste : il y est aussi. Le zouglou, une musique née à Abidjan : oui, avec une belle définition.",.35),
("V","L'intrus, c'est gaou. Un gaou, c'est quelqu'un de naïf, qui se fait avoir. Tu connais peut-être Premier Gaou, de Magic System, un groupe d'Abidjan. En deux mille deux, c'était un énorme tube en France. Et pourtant, le jour où j'ai cherché, le mot n'y était pas !",.6),

("V","S'enjailler, lui, part d'ici. Abidjan. Plusieurs millions d'habitants, des tours au bord de l'eau, des taxis orange. Et sur les taxis, des phrases. Sur celui-ci : « Le pardon ».",.4),
("V","Le français y est arrivé avec la colonisation. Il n'a pas été choisi. En mille neuf cent soixante, à l'indépendance, il reste la langue officielle, dans un pays qui en parle plus de soixante autres.",.4),
("V","Dans les années soixante-dix ou quatre-vingt, des jeunes d'Abidjan se mettent à inventer. Ils prennent des mots partout, et ils les assemblent. Écoute celui-ci.",.3),
("LUI","Bramôgô.",.9),
("V","On le démonte. Bras, c'est du français. Môgô, c'est « homme », en dioula, une langue d'Afrique de l'Ouest. Ton bramôgô, c'est ton ami. Celui qui est comme ton bras.",.5),
("V","À Abidjan, même des mots que tu connais changent de vie. Maquis, par exemple. Tu penses à la forêt ? Aux résistants ? Le Larousse ajoute une ligne : « En Afrique, bar, dancing. » On y mange aussi, dehors, du poisson braisé, avec la musique à fond. Là, prendre le maquis, ça donne faim.",.5),
("V","Revenons au nouchi. Personne ne sait exactement qui l'a commencé, et les chercheurs discutent encore. Mais au début, ces mots n'étaient pas faits pour finir dans un dictionnaire.",.6),

("V","Ils servaient aussi à ne pas être compris. Ni par les parents, ni par le professeur. Le problème, c'est que tout le monde finit par comprendre. Alors, il faut changer la serrure.",.4),
("V","Une étude de deux mille vingt raconte comment. En nouchi, « djor », ça veut dire rentrer. Tout le monde le sait ? Très bien. Certains remplacent le mot par un nom célèbre qui commence pareil. Djor devient… Djorkaeff. Comme le footballeur !",.3),
("LUI","Bon, moi, je vais Djorkaeff.",.5),
("V","Traduction : je rentre. À ton tour. Si on te dit : « Attention, tu vas Tombouctou »… qu'est-ce qui va t'arriver ? Trois secondes.",3.0),
("V","Tu vas tomber. Tombouctou, tomber. Voilà comment on brouille un message, avec une ville du Mali et un champion du monde.",.4),
("V","Un secret, normalement, ça reste dans son quartier. S'enjailler a traversé la mer. Avant de revenir à notre page et à son deuxième trou, j'ai cherché sa trace en France.",.7),

("V","On remonte le temps. Petit Robert, édition deux mille dix-sept : le mot y est. L'éditeur s'amuse même à écrire cette phrase : « Si vous vous enjaillez en faisant la chouille, vous risquez d'être en chien le lendemain. » En clair : trop de fête ce soir, et demain, tu es en manque. Et ça vient d'un éditeur de dictionnaires.",.4),
("V","Les jeunes n'avaient pas attendu le dictionnaire. Regarde cette chanson de rap. Les Neg'Marrons, un groupe de la région parisienne. « L'excès de curiosité était tel qu'on s'enjaillait. » À ton avis, elle date de quand ? Deux mille quinze ? Deux mille huit ?",2.0),
("V","Deux mille. Deux ans avant que Premier Gaou devienne un tube en France. Le mot était donc déjà arrivé en région parisienne. Par un cousin en vacances ? Un voisin de palier ? C'est possible. J'ai cherché, et je n'ai trouvé personne qui puisse le prouver.",.5),
("V","Un journal américain raconte une petite scène, il y a une dizaine d'années. Un Ivoirien vient d'arriver en France. Il entend quelqu'un dire : « Je m'enjaille ! » Il se retourne, sûr de voir un compatriote. Et il voit… un jeune Français.",.7),

("V","Et qui garde la porte du dictionnaire ? On imagine des messieurs en costume, qui prennent les mots qui leur plaisent. Il y a bien un comité, qui décide. Mais il a des règles.",.4),
("V","Pour le Petit Robert, il faut que le mot soit beaucoup utilisé, et un peu partout : dans les livres, les journaux, sur les réseaux. Et il faut qu'il dure. C'est là que beaucoup de mots à la mode tombent. S'enjailler, lui, était toujours là.",.4),
("V","Maintenant, compare les deux fiches gratuites, en ligne. Celle du Robert dit : « S'amuser, faire la fête. » Pas un mot sur Abidjan. Celle du Larousse en parle dès la première ligne. Même mot, deux fiches, et une seule raconte d'où il vient.",.5),
("V","Enfin… une partie du chemin. Parce que sur la page de mille neuf cent neuf, il reste une place vide. Et une question que le Larousse ne pose pas : « enjoy »… il vient d'où, lui ?",.8),

("V","On ouvre un dictionnaire américain. Enjoy. On descend. Et là, on lit : « enjoir ». Un vieux verbe français, fabriqué avec un mot que tu connais très bien. Joie.",1.0),
("V","Retourne à la vieille page. Enjoindre. Enjointé. Et après, enjôlement. Entre les deux, il y aurait la place pour enjoir. Le deuxième mot manquant, c'est lui. S'enjailler n'était pas encore né. Enjoir, lui, était déjà oublié.",.6),
("V","On le disait en Angleterre, au temps où les nobles parlaient français. Et regarde ce vers, composé il y a plus de huit cents ans. Le roi s'émerveille, et très fort, il… s'enjoi. Il se réjouit. Pour un peu, le roi s'enjaillait !",.6),
("V","Je mets les dictionnaires bout à bout. Le vieux français avait enjoir. L'anglais en a fait enjoy. D'après le Larousse, Abidjan en a fait s'enjailler. Et la France l'a repris, sans reconnaître son vieux cousin.",.6),
("V","Attention, ça ne veut pas dire que le mot était français depuis le début. Enjoir, plus personne ne le disait. À Abidjan, on a pris de l'anglais, on l'a conjugué, je m'enjaille, tu t'enjailles, et on en a fait un mot que personne n'avait.",.8),

("V","Une précaution, quand même. Pour enjoy, un journal suisse écrit « peut-être ». D'autres pensent à un mot de l'ouest de la France, la jaille. Un mot né dans la rue, ça n'a pas d'acte de naissance.",.6),
("V",f"La voix que tu entends depuis le début, c'est {PRENOM or '[PRÉNOM]'}, d'Abidjan. Je lui ai demandé ce que ça lui fait, d'entendre des Français dire s'enjailler.",.4),
("LUI","[sa réponse à lui, 10 à 15 secondes, telle quelle]",.8),
("V","Regarde encore cette page. En mille neuf cent neuf, entre enjablure et enjaler, il n'y avait rien. Aujourd'hui, il y a un mot. Et il vient d'Abidjan.",.4),
("LUI","S'enjailler.",.6),
("V","Et toi, quel mot de chez toi manque encore au dictionnaire ? Écris-le-moi, avec sa définition.",.8)]
# Graphie envoyée SEULEMENT à la voix (à régler sur l'enregistrement reçu) ; l'écran et les sous-titres gardent la vraie orthographe
DIRE=[("nouchi","noutchi"),("m'enjaille","m'enjaye"),("t'enjailles","t'enjayes"),("enjaillait","enjayait"),("enjaillez","enjayez"),("enjailler","enjayer"),("Djorkaeff","Djorkaèf"),("môgô","môgo"),("Môgô","Môgo"),("s'enjoi.","s'enjoï."),("enjoir","enjoïr"),("Enjoir","Enjoïr")]
def dire(t):
    for a,b in DIRE:t=t.replace(a,b)
    return t
json.dump(dict(voice_id="O31r762Gb3WFygrEOGh0",model_id="eleven_v4",voice_settings={"stability":.45},tempo=1.04,qui=[q for q,_,_ in P],paragraphs=[t for _,t,_ in P],voix=[dire(t) for _,t,_ in P],pauses=[s for *_,s in P]),open('script.json','w'),ensure_ascii=False,indent=1)
open('texte_relecture.md','w').write("\n\n".join(f"{i+1}. [{q}] {t}" for i,(q,t,_) in enumerate(P))+"\n")
L=[(len(t)/16.5 if q=="V" else (13 if t[0]=="[" else 1.5))+s for q,t,s in P];tot=sum(L);c=0
for (q,t,_),l in zip(P,L):
    if any(k in t for k in("Alors, comment","petit test","Bramôgô.","Djorkaeff. Comme","On remonte","On ouvre un","La voix que")):print(f"{int(c//60)}:{int(c%60):02d} {c/tot:.0%}",t[:45])
    c+=l
print("total",round(tot/60,2),"min ; signes V",sum(len(t) for q,t,_ in P if q=="V"))
