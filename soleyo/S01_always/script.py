import json
P=[ # (texte, pause après)
("[dramatic] Mille neuf cent soixante-treize, Nashville. Un homme pleure dans son bureau. En face de lui, une jeune femme de vingt-sept ans vient de lui chanter une chanson qu'elle a écrite la veille.",.35),
("Cette chanson, vous la connaissez. Elle s'appelle I Will Always Love You. Je t'aimerai toujours.",.35),
("Vous l'avez peut-être entendue à un mariage. Vous avez peut-être dansé dessus.",.3),
("Seulement voilà. Cet homme n'était pas son mari. Ce n'était pas son amant. C'était son patron. Et elle venait lui dire… qu'elle s'en allait.",.9),
("Six ans plus tard, ce même homme la poursuit en justice. Il lui réclame trois millions de dollars.",.4),
("Alors, comment une lettre de démission est-elle devenue la chanson d'amour la plus célèbre du monde ? Pourquoi Elvis Presley ne l'a-t-il jamais enregistrée ? Et surtout : comment s'est terminée l'histoire, entre elle et lui ?",.35),
("Parce que cette chanson, elle la lui a chantée une dernière fois. Et ce jour-là, il était en train de mourir.",1.0),
# 1
("Pour comprendre, il faut remonter au Tennessee, en mille neuf cent quarante-six. Dolly Parton naît dans une cabane d'une seule pièce. Quatrième de douze enfants.",.35),
("Le lendemain de son diplôme, à dix-huit ans, elle part pour Nashville. La capitale de la country. Et elle n'arrive pas les mains vides : elle écrit des chansons.",.35),
("Trois ans plus tard, un homme lui tend la main. Porter Wagoner. À l'époque, c'est une énorme vedette. Costumes à paillettes, tournées, et sa propre émission de télévision.",.35),
("Il cherche une nouvelle chanteuse. Il choisit Dolly.",.35),
("Au début, c'est terrible. Le public réclame l'ancienne chanteuse, Norma Jean. Dans la salle, certains scandent son nom… pendant que Dolly est sur scène.",.35),
("Porter ne la lâche pas. Il chante avec elle, en duo. Il convainc sa maison de disques de la signer. Et petit à petit, le public l'adopte.",.35),
("Il lui a ouvert toutes les portes. Et c'est exactement ça, le problème.",.8),
# 2
("Car Dolly ne veut pas rester la chanteuse de Porter. Elle veut être Dolly Parton.",.35),
("Au bout de sept ans, elle essaie de partir. Ils se disputent, encore et encore. Elle le racontera plus tard : il ne voulait rien entendre.",.35),
("Alors un soir, elle rentre chez elle. Elle s'assoit près de la cheminée. Et elle se dit : la seule façon de me faire comprendre… c'est d'écrire une chanson.",.35),
("En deux heures, c'est fini. Et le plus fou, c'est que ce soir-là, elle dit avoir écrit une autre chanson. Son titre ? Jolene.",.35),
("Elle précisera ensuite que c'était peut-être à quelques jours d'écart. Mais tout de même. Deux des plus grandes chansons du siècle, presque d'un seul coup.",.4),
("Relisez le titre avec ça en tête. Je t'aimerai toujours… mais je pars. Ce n'est pas une déclaration d'amour. C'est un adieu.",.35),
("Le lendemain matin, elle entre dans le bureau de Porter. Et elle chante.",.7),
("Voici ce qu'elle a raconté. Je l'ai chantée, et il pleurait. Et il m'a dit : d'accord, tu peux partir. À condition que ce soit moi qui produise ce disque.",.4),
("En juin mille neuf cent soixante-quatorze, la chanson est numéro un des ventes country. Tout est bien qui finit bien. Enfin… c'est ce qu'on croit.",.8),
# 3 Elvis
("La même année, Dolly reçoit un appel. Quelqu'un adore sa chanson, et veut l'enregistrer. Ce quelqu'un, c'est Elvis Presley.",.35),
("Pour une autrice, on ne peut pas rêver mieux. Tout est prêt. Mais la veille de l'enregistrement, le téléphone sonne encore. C'est le colonel Parker, l'impresario d'Elvis.",.35),
("Il lui explique la règle de la maison : Elvis n'enregistre rien, sans récupérer au moins la moitié des droits d'édition.",.35),
("Les droits d'édition, c'est simple. À chaque fois qu'une chanson est vendue, ou diffusée, son auteur touche de l'argent. Le colonel en veut la moitié. Pour toujours.",.35),
("Que feriez-vous ? Dire non à Elvis ? Autour d'elle, on lui répète qu'elle est folle.",.8),
("Elle a dit non.",.5),
("Et elle a pleuré toute la nuit. Parce qu'elle l'imaginait déjà, Elvis, en train de la chanter.",.35),
("Elvis est mort trois ans plus tard, sans jamais l'avoir enregistrée. À ce moment-là, ce refus ressemble à l'erreur de sa vie. Retenez-le bien.",.8),
# 4 procès
("Car entre-temps, Dolly est devenue une star. Et Porter, lui, regarde ça de loin.",.35),
("Le vingt et un mars mille neuf cent soixante-dix-neuf, il l'attaque en justice. Trois millions de dollars, pour rupture de contrat.",.35),
("Dans le détail, il réclame quinze pour cent de ce qu'elle a gagné depuis son départ. Et quinze pour cent des ventes de ses disques.",.35),
("L'homme qui pleurait en écoutant cette chanson… veut maintenant être payé pour son départ.",.4),
("L'affaire se règle sans procès. Et Dolly aura cette phrase : j'ai mis du temps à le rembourser, mais il a eu le premier million de dollars que j'ai gagné.",.35),
("En mille neuf cent quatre-vingt sort un dernier album de duos. Sur la pochette, ils sont côte à côte. Sauf que c'est un montage. Ils ne se parlaient plus. On a collé deux photos.",.8),
# 5 Whitney
("Douze ans passent. Hollywood prépare un film : Bodyguard. L'histoire d'une chanteuse et de son garde du corps. Dans les rôles principaux, Kevin Costner, et une femme qui n'a encore jamais joué au cinéma : Whitney Houston.",.35),
("Il manque la grande chanson du film. Costner en propose une. Elle tombe à plat. Alors il en propose une autre. Une vieille chanson country : I Will Always Love You.",.35),
("Et il a une deuxième idée. Il veut que Whitney commence seule. Sans aucun instrument.",.35),
("Le producteur, David Foster, trouve ça ridicule. Il l'avouera lui-même : j'ai pensé que commencer sans musique, c'était une idée stupide.",.35),
("Il avait tort. Aujourd'hui, c'est ce silence que tout le monde reconnaît.",.4),
("De son côté, Dolly a donné son accord… puis plus rien. Pas de nouvelles. Jusqu'au jour où elle est au volant, et où elle allume la radio.",.35),
("Une voix, seule. Elle met un moment à comprendre. Et quand elle reconnaît sa chanson, elle dit avoir failli avoir un accident.",.35),
("La suite, ce sont des chiffres. Quatorze semaines numéro un aux États-Unis. Huit semaines en France. Plus de vingt-quatre millions d'exemplaires. Le single le plus vendu au monde par une chanteuse.",.8),
# 6 argent
("Et maintenant, souvenez-vous du colonel Parker, et de cette moitié des droits que Dolly a refusé de lui donner.",.35),
("Selon le magazine Forbes, la chanson lui a rapporté dix millions de dollars, rien que dans les années quatre-vingt-dix. Si elle avait dit oui à Elvis, elle aurait dû partager.",.35),
("Elle en a fait une blague : quand la version de Whitney est sortie, j'ai gagné assez d'argent pour acheter Graceland. Graceland, c'est la maison d'Elvis.",.35),
("Avec une partie de cet argent, elle a acheté un immeuble, dans un quartier noir de Nashville. En hommage à Whitney. Elle l'appelait : la maison que Whitney a construite.",.9),
# 7 fin
("Il reste une question. Porter.",.5),
("Mai deux mille sept. Le Grand Ole Opry, la scène la plus célèbre de la country, fête les cinquante ans de carrière de Porter Wagoner sur ses planches. Il a soixante-dix-neuf ans.",.35),
("Dolly est là. Elle s'avance, et elle dit au public : cette chanson, c'était mon adieu à Porter. Et elle la chante. Devant lui.",.4),
("Cinq mois plus tard, un cancer du poumon l'emporte.",.4),
("Dolly était venue le voir ce jour-là. Elle a raconté : j'étais avec lui et ses enfants, quelques heures avant sa mort. Et je lui ai chanté un peu de I Will Always Love You.",1.1),
("[whispers] La même chanson. Le même homme. Trente-quatre ans plus tard.",.8),
("La première fois, elle la chantait pour partir. La dernière fois, c'est lui qui partait.",1.0),
("Dolly Parton s'est éteinte à son tour, le vingt-cinq août deux mille vingt-six. Elle avait quatre-vingts ans. Et dans les jours qui ont suivi, sa version de mille neuf cent soixante-quatorze est revenue dans le classement américain.",.4),
("Alors la prochaine fois que vous l'entendrez à un mariage, vous saurez. Ce n'est pas la chanson de ceux qui restent. C'est celle de ceux qui s'en vont… et qui aiment quand même.",.6),
("Et vous, quelle version vous touche le plus : celle de Dolly, ou celle de Whitney ? Dites-le en commentaire.",.6),
]
# on laisse respirer le procès (chiffres) et surtout la fin (émotion)
_z=None; _Q=[]
for a,b in P:
    if a.startswith("Le vingt et un mars"): _z=.2
    elif a.startswith("Douze ans passent"): _z=None
    elif a.startswith("Mai deux mille sept"): _z=.3
    _Q.append((a,round(b+(_z or 0),2)))
P=_Q
json.dump(dict(voice_id="998HqMPADqk0al83Y4Uy",model_id="eleven_v3",voice_settings=dict(stability=0.0,similarity_boost=.85,use_speaker_boost=True),tempo=1.06,paragraphs=[a for a,_ in P],pauses=[b for _,b in P]),open('script.json','w'),ensure_ascii=False,indent=1)
print(len(P),sum(len(a) for a,_ in P),sum(len(a.split()) for a,_ in P))
