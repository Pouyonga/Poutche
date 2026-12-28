# Texte de la vidéo. Quelques noms propres sont écrits « comme ils se prononcent » pour la voix ; MOTS donne la vraie orthographe (sous-titres, relecture).
import json,re
MOTS={"N'krouma":'Nkrumah','Kouamé':'Kwame','Braïma':'Braimah','Dankoua':'Danquah','Béhanzain':'Béhanzin','Mbokolo':"M'Bokolo"}
def vrai(t):
    for a,b in MOTS.items(): t=re.sub(r'(?<!\w)'+a+r'(?!\w)',b,t)
    return t
P=[
# --- ouverture (45 s)
("Le Ghana porte le nom d'un empire… qui n'était pas au Ghana.",.3),
("À Londres, le gouvernement l'a dit lui-même, en mille neuf cent cinquante-six : c'était un ancien royaume, au sud du Sahara, en territoire alors français.",.35),
("Et le Bénin ? Le royaume des célèbres bronzes du Bénin était dans l'actuel Nigeria.",.35),
("Alors, pourquoi le Ghana et le Bénin portent le nom d'un royaume étranger ?",.5),
("On dirait une erreur de carte. Sauf qu'au Ghana, des députés en ont débattu, et l'un d'eux a protesté.",.35),
("Et sous le nom Bénin, il y a un vieux décret français. Sa date change tout.",.5),
("À toi de jouer. Voici l'étiquette Ghana, et une carte sans un seul nom. Le pays d'aujourd'hui est ici, au bord de l'eau. L'empire, lui, touchait le Sahara. Tu la poses où ?",3.2),
# --- la mesure
("Là : dans le sud de la Mauritanie et l'ouest du Mali. Si tu as visé le Burkina Faso, tu t'es arrêté à mi-chemin.",.4),
("On mesure. Des ruines de l'empire jusqu'à Accra, la capitale du Ghana : mille quatre cents kilomètres à vol d'oiseau. Un peu plus que Paris-Varsovie. Et même en s'arrêtant à la frontière, il en reste plus de sept cents.",.6),
# --- le vrai Ghana
("Au départ, d'ailleurs, « ghana » n'était pas un pays. C'était le titre du roi. Comme si la France s'appelait… Majesté. Ses habitants, les Soninkés, parlent plutôt du Wagadou. Un empire riche du commerce de l'or, et connu jusqu'en Espagne.",.45),
("C'est de là-bas qu'écrit Al-Bakri, un savant du onzième siècle. Il n'est jamais venu : il recopiait, et il interrogeait des voyageurs. Il décrit une grande ville, douze mosquées, et à une dizaine de kilomètres, la ville du roi. En Mauritanie, des archéologues ont trouvé une grande ville de pierre. La ville du roi, on la cherche encore.",.6),
# --- la dispute
("Alors, comment ce nom a sauté mille quatre cents kilomètres ? Et pourquoi un député n'en voulait pas ?",.35),
("Avant, le Ghana est une colonie britannique. Elle s'appelle Gold Coast, la Côte-de-l'Or. Ce sont les Européens qui l'ont nommée comme ça, d'après ce qu'ils venaient y chercher.",.4),
("À la fin des années mille neuf cent vingt, un avocat, J. B. Dankoua, veut un autre nom. Il pense d'abord à celui de son peuple, les Akans. On lui répond : et tous les autres ? Plus tard, il regarde vers l'ancien Ghana. Certains croyaient que les Akans en descendaient. Les historiens n'en ont pas trouvé la preuve.",.6),
("Mille neuf cent cinquante-six. Le Premier ministre, Kouamé N'krouma, veut Ghana. D'abord, on vote pour demander l'indépendance : soixante-douze voix pour, zéro contre. C'est plus facile quand l'opposition n'est pas venue.",.5),
("Mais pour le nom, elle est là. D'après un livre qui cite les débats, un député du Nord, J. A. Braïma, se lève. Il dit, en gros : cet empire, nos ancêtres l'ont battu. Pourquoi on prendrait son nom ?",.5),
("Son récit de la bataille, les historiens ne le racontent pas comme ça. Mais sa question, je la trouve bonne : dans un pays de plusieurs peuples, on prend les ancêtres de qui ?",.5),
("Un autre député rappelle que des conseils du pays préféraient garder Gold Coast. En face, le parti de N'krouma réplique : ce nom, c'est vous qui l'avez proposé les premiers !",.4),
("Et ça pique, parce que le chef de l'opposition avait dirigé un parti qui s'appelait… le parti du Congrès du Ghana.",.5),
("On passe au vote. Et toi, tu votes quoi : Gold Coast, ou Ghana ?",2.6),
("Toujours d'après ce livre, Ghana l'emporte.",.6),
# --- pourquoi ce nom
("À Londres, un député avoue qu'il regrettera Gold Coast. Il lui trouve quelque chose de « romantique », depuis sa jeunesse.",.35),
("N'krouma avait répondu d'avance, dès mille neuf cent cinquante-trois. Il proposait de prendre le nom de Ghana, « non par romantisme, mais comme une inspiration pour l'avenir ».",.6),
("Le six mars mille neuf cent cinquante-sept, le pays est libre. Et regarde ce timbre. En haut : Gold Coast. Et par-dessus, à l'encre noire : Ghana, indépendance. On n'a pas jeté les vieux timbres. On a imprimé le nouveau nom sur l'ancien.",1.0),
("C'était il y a soixante-dix ans. Bon anniversaire, le Ghana !",1.2),
# --- le Dahomey
("Le Bénin aussi a un nom posé sur un autre. Sauf que là, il y a trois couches. Et tout en dessous, notre décret.",.5),
("Jusqu'en mille neuf cent soixante-quinze, le Bénin s'appelle le Dahomey. Et le Dahomey, c'était un vrai royaume, puissant, sur place : ses palais sont toujours à Abomey.",.4),
("Donc le pays quitte le nom d'un royaume qui est chez lui, pour celui d'un royaume qui est chez le voisin. À ton avis, pourquoi ? Un : pour ne plus porter le nom d'un seul royaume. Deux : pour la gloire. Vas-y, parie.",2.8),
("Si tu as hésité, tu as bien fait : on trouve les deux. L'explication la plus courante : Dahomey, c'était le royaume des Fons, autour d'Abomey. Or le pays a d'autres peuples, et d'autres royaumes : Porto-Novo au sud, Nikki au nord. Il fallait un nom où chacun ait sa place.",.4),
("Et pour l'historien congolais Elikia Mbokolo, ce nom fait référence au passé glorieux de l'Afrique d'avant la colonisation.",.35),
("J'ai cherché le discours du président de l'époque, Mathieu Kérékou, pour trancher. Je n'ai pas réussi à le lire. Alors je te laisse les deux.",.5),
# --- l'autre Bénin
("Deuxième étiquette : Bénin. Pas le pays, l'ancien royaume. Celui qui a fait ces bronzes. Tu la poses où ?",2.8),
("Ici, au Nigeria. Le palais était à Benin City, une ville qui existe toujours, à plus de trois cents kilomètres de Porto-Novo, la capitale du Bénin.",.4),
("Et ces plaques décoraient le palais. En mille huit cent quatre-vingt-dix-sept, des soldats britanniques l'ont pillé. Voilà pourquoi tu en vois autant dans les musées d'Europe et d'Amérique. En deux mille vingt-cinq, les Pays-Bas en ont rendu plus de cent au Nigeria.",.6),
("Alors, que fait ce nom chez le voisin ? Il est temps de fouiller.",.5),
# --- le nom sous le nom
("Sur le dessus : Bénin, mille neuf cent soixante-quinze.",.6),
("Dessous : Dahomey, mille huit cent quatre-vingt-quatorze.",.6),
("Et dessous ?",3.0),
("Bénin. Déjà. Le dix mars mille huit cent quatre-vingt-treize, un décret français crée la « colonie du Bénin ». Quatre-vingt-deux ans avant.",1.3),
("Et un an plus tard, on l'efface. Le ministre des Colonies explique pourquoi au président. Lis bien : le mot Bénin « s'applique plus justement aux vastes territoires anglais » d'à côté. C'est dans l'actuel Nigeria !",.5),
("Donc à Paris, on colle un nom, puis on le décolle, pour « éviter des erreurs géographiques ». Les habitants, eux ? Dans son rapport, pas un mot sur leur avis.",.5),
("Il ajoute une autre raison : « consacrer le souvenir de la conquête ». L'armée française venait de vaincre Béhanzain, le roi du Dahomey. Et la colonie prend le nom de son royaume, un peu comme on garde un trophée.",.5),
("Mais sur le site de la présidence du Bénin, le même nom raconte l'inverse : Dahomey, c'était le royaume le plus résistant à l'occupation.",1.2),
# --- la mer
("En mille neuf cent soixante-quinze, est-ce qu'on a voulu reprendre ce vieux nom ? Un journal béninois le raconte comme ça : le pays aurait retrouvé sa première dénomination. Moi, je n'ai pas trouvé de texte de l'époque qui le confirme.",.4),
("Et attention, Bénin n'est pas un nom français. La France l'avait emprunté à un royaume africain. Il était arrivé par la mer : le royaume a donné son nom à tout un golfe, le golfe du Bénin. Le pays est au bord de ce golfe. Le nom était déjà écrit sur les cartes, juste devant sa plage.",.6),
# --- le Mali
("Et ça ne tombe pas toujours à côté. Le Mali aussi porte le nom d'un vieil empire. Mais lui est posé dessus, au moins en partie. Au départ, il l'a même partagé avec le Sénégal. Deux mois après l'indépendance, le Sénégal s'en va. Et le Mali, lui, garde le nom.",.6),
# --- la réponse
("Alors, pourquoi un royaume étranger ? Au Ghana, N'krouma voulait un grand ancêtre, même lointain, pour donner de l'élan au pays. Au Bénin, le nom était déjà celui du golfe, venu du royaume d'à côté. Et on lui trouve deux qualités : plus large que Dahomey, et glorieux.",.6),
("Donc non, ni le Ghana ni le Bénin ne se sont trompés de carte. Un nom de pays, ça ne dit pas toujours où tu es. Des fois, ça dit ce que tu veux devenir.",.9),
("Et toi, si ton pays changeait de nom demain, tu l'appellerais comment ?",2.0)]
json.dump(dict(voice_id="O31r762Gb3WFygrEOGh0",model_id="eleven_v4",voice_settings={"stability":.45},tempo=1.04,paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    n=sum(len(p) for p,_ in P);T=sum(len(p)/17.34 for p,_ in P)+sum(q for _,q in P);print(sum(len(p.split()) for p,_ in P),'mots',n,'signes',len(P),'par.',sum(q for _,q in P),'s de silence, environ',int(T//60),int(T%60),'| ouverture',sum(len(p.split()) for p,_ in P[:7]),'mots');t=0
    with open('texte_relecture.md','w') as f:
        for i,(p,q) in enumerate(P):f.write(f'{i+1}. [{int(t//60)}:{int(t%60):02d}, {t/T*100:.0f} %] {vrai(p)}  _(silence {q} s)_\n');t+=len(p)/17.34+q
