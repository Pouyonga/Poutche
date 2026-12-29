# Texte de la vidéo. MOTS : écriture « comme ça se prononce » pour la voix -> vraie orthographe (sous-titres, relecture).
import json,re
MOTS={'Grinitch':'Greenwich','Bayo':'Baillaud','Inoui':'INOUI','Gapayard':'Gapaillard'}
def vrai(t):
    for a,b in MOTS.items(): t=re.sub(r'(?<!\w)'+a+r'(?!\w)',b,t)
    return t
P=[
# --- ouverture (45 s)
("Tu cours. Dehors, sur la gare, il est huit heures deux. Tu passes la porte : sept heures cinquante-sept.",.3),
("Ce n'est pas une panne. Cinq minutes d'écart : c'est écrit dans ce guide de voyage de 1907. Et c'est fait exprès.",.4),
("Pourquoi les gares françaises mentaient sur l'heure ?",.5),
("Tu as ton billet. Ton train est à huit heures. Raté, ou pas ? Décide maintenant.",2.2),
("Et le jour où la France arrête de mentir, elle vote une loi où il manque un mot. Tu vas le trouver.",.5),
("Alors, ce train ? Tu ne l'as pas raté. Dedans, il est sept heures cinquante-sept, et le train part à l'heure du dedans. Il te reste trois minutes.",.35),
("Et ce mensonge n'avait rien de secret : tout le monde pouvait le lire.",.6),
# --- 1. la règle du quai
("Le guide est très clair. Les cadrans de l'intérieur « marquent seuls l'heure exacte du départ des trains ». Et la belle horloge de la façade ? Elle donne l'heure « à titre de renseignement ».",.45),
("À la page suivante, il ajoute que si elle marche mal, la compagnie n'est pas responsable. La plus grosse horloge de la gare ne compte pas pour ton train !",.45),
("Et pourtant, la façade dit vrai : c'est l'heure de Paris, l'heure de la loi. C'est l'horloge du dedans qui retarde. Elle ment, et c'est elle que ton train suit.",.5),
("Deux heures dans une seule gare, c'est déjà bizarre. Mais avant, il y en avait trois. Il a fallu deux lois pour en venir à bout. C'est dans la deuxième qu'il manque un mot.",.7),
# --- 2. chaque ville a son midi (50 s au plus)
("Avant le train, chaque ville a son midi : le moment où le soleil est au plus haut, chez elle. Il passe d'abord à Nice. Vingt minutes plus tard, à Paris. Et vingt-sept minutes après, à Brest.",.4),
("À cheval, ça ne gêne personne. Avec le train, si. Alors, peu à peu, les compagnies prennent l'heure de Paris, pour toutes leurs lignes.",.6),
# --- 3. trois heures à Brest
("Te voilà à Brest, avant 1891. Ton train part à midi. Au clocher, il est onze heures trente-trois. Sur la gare, à l'heure de Paris, midi. Sur le quai, onze heures cinquante-cinq. Il te reste combien de temps ?",3.2),
("Cinq minutes ! Seul le quai compte. Et si tu attends que midi sonne au clocher, ton train est parti depuis vingt-deux minutes. À Nice, c'est l'inverse : tu as le temps de déjeuner.",.5),
("Certaines horloges portaient même deux aiguilles des minutes : une pour l'heure de la ville, une pour l'heure de Paris. Bon courage aux myopes.",.5),
("En 1891, première loi : l'heure de Paris, pour tout le pays. Le clocher finit par rentrer dans le rang. L'horloge du quai, non. Elle garde ses cinq minutes de retard. Pour la faire taire, il faudra l'autre loi, celle du mot manquant. Vingt ans plus tard.",.7),
# --- 4. la raison
("Pourquoi cinq ? L'historien Lucien Bayo a cherché. Le réseau du Nord, lui, se contentait de trois. En 1887, tout le monde passe à cinq.",.4),
("C'est lui aussi qui rapporte la formule d'un ingénieur, Nordling. À quoi sert ce retard ? À « donner des jambes aux voyageurs attardés ».",.6),
("Tu connais cette ruse : c'est ton réveil, avancé de cinq minutes. La gare te la jouait à l'envers. Dehors, la bonne heure. Dedans, une horloge en retard, et ton train avec elle. Tu te croyais en retard ? Il te restait cinq minutes.",.6),
("Mais si tout le monde le sait, est-ce que ça marche ? Même les Anglais en vacances étaient prévenus, dans leur indicateur de trains. À mon avis, oui. Quand tu cours, tu ne calcules pas : tu vois l'heure sur la façade, et tu accélères.",.6),
("Qui a eu l'idée ? Je n'ai trouvé aucun nom sûr. Mais j'ai trouvé une deuxième raison, et celle-là arrange surtout la compagnie. Je te la donne à minuit, sur le quai.",.7),
# --- 5. l'heure de Rouen
("En attendant, une question bête : l'heure du quai, c'est l'heure d'où ? Cinq minutes de retard sur Paris, c'est un peu plus à l'ouest. Trace la ligne. Elle passe tout près de Rouen.",.35),
("On a fini par l'appeler l'heure de Rouen. C'est un surnom. Mais à Marseille, à Lille, à Brest, ton train partait à l'heure de Rouen.",.7),
# --- 6. le mot absent
("Mars 1911. Voici la deuxième loi, comme elle est parue au Journal officiel. Lis avec moi.",.3),
("« L'heure légale en France et en Algérie est l'heure, temps moyen de Paris, retardée de neuf minutes vingt et une secondes. »",.6),
("En clair : on prend l'heure de Paris, et on enlève neuf minutes vingt et une secondes. Vingt et une secondes ! Qui choisit un chiffre pareil ? Il manque le nom d'un lieu. Cherche.",3.6),
("Grinitch. À côté de Londres. Paris, moins neuf minutes vingt et une secondes, c'est l'heure de Grinitch. Une bonne partie de l'Europe règle déjà ses horloges d'après elle. La France vient de s'y mettre, sans le dire.",.5),
("Le titre de la loi parle bien de fuseaux horaires, et personne n'est dupe. Mais Grinitch n'est écrit nulle part. Et ça, c'est voulu.",.4),
("En 1896, un député ose écrire Grinitch dans son projet. Écarté. Un autre propose la même heure, mais sans le mot qui fâche. En 1898, les députés votent sans discuter. Et après, le Sénat fait traîner treize ans.",.45),
("Ce qui débloque l'affaire, d'après l'historien Jacques Gapayard, c'est la tour Eiffel. Depuis 1910, elle envoie l'heure par radio aux bateaux, à des milliers de kilomètres. Une heure que les autres pays n'utilisent pas. Gênant.",.5),
("Un journal des Hautes-Pyrénées, lui, a trouvé plus près que Londres. La ligne de Grinitch traverse aussi la France, et elle passe à Lourdes. La nouvelle heure, écrit-il, c'est l'heure de Lourdes !",.5),
("Et le quai, dans tout ça ? La France doit reculer d'un peu plus de neuf minutes. Lui, il a déjà cinq minutes de retard : il ne lui en manque plus que quatre. Tu te souviens, je t'ai donné rendez-vous. Il va être minuit.",.8),
# --- 7. la nuit
("Nuit du dix au onze mars 1911. Dans les gares de France et d'Algérie, horlogers et cheminots sont à leur poste. Un journal raconte des gens montre en main, prêts à la régler.",.4),
("À minuit, heure de Paris, on arrête l'horloge de la façade. Dedans, il est minuit moins cinq : celle-là continue. Écoute les minutes.",5.6),
("Minuit, sur le quai aussi. L'horloge du dehors a attendu l'autre. On arrête celle du dedans. Plus aucune aiguille ne tourne. Encore quatre minutes. Le temps de te donner la deuxième raison.",.4),
("Les deux historiens la donnent : éviter les réclamations. Quelqu'un arrive furieux, il a raté son train ? Monsieur, on vous avait laissé cinq minutes.",4.6),
("Et les deux horloges repartent, ensemble. Neuf minutes d'arrêt dehors, quatre dedans. Neuf moins quatre : les cinq minutes ont disparu.",1.2),
("Voilà pourquoi les gares mentaient sur l'heure : pour que tu attrapes ton train. Et si tu le ratais quand même, pour que tu ne viennes pas te plaindre.",.9),
# --- 8. aujourd'hui
("Maintenant, recommence. Tu cours. Dehors, huit heures deux. Tu passes la porte. Dedans, huit heures deux. Et ton train de huit heures ?",.9),
("Parti.",.7),
("Et si c'est un TGV Inoui, il faut même arriver plus tôt : l'accès est ouvert « jusqu'à deux minutes avant le départ ». Sept heures cinquante-huit.",.4),
("En 1907, billet en poche, tu pouvais monter jusqu'à huit heures cinq, à l'horloge de la rue. Aujourd'hui, sept heures cinquante-huit. On t'a repris sept minutes.",.7),
("Et toi, ton réveil, il ment de combien ?",.9),
("La gare mentait. Mais elle t'attendait.",1.2),
]
json.dump(dict(voice_id="O31r762Gb3WFygrEOGh0",model_id="eleven_v4",voice_settings={"stability":.45},tempo=1.04,paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    n=sum(len(p) for p,_ in P);T=sum(len(p)/17.34 for p,_ in P)+sum(q for _,q in P);print(sum(len(p.split()) for p,_ in P),'mots',n,'signes',len(P),'par.',sum(q for _,q in P),'s de silence, environ',int(T//60),int(T%60),'| ouverture',sum(len(p.split()) for p,_ in P[:7]),'mots');t=0
    with open('texte_relecture.md','w') as f:
        for i,(p,q) in enumerate(P):f.write(f'{i+1}. [{int(t//60)}:{int(t%60):02d}, {t/T*100:.0f} %] {vrai(p)}  _(silence {q} s)_\n');t+=len(p)/17.34+q
