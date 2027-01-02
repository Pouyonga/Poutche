# Texte de la vidéo. MOTS : écriture « comme ça se prononce » pour la voix -> vraie orthographe.
import json,re
MOTS={}
def vrai(t):
    for a,b in MOTS.items(): t=re.sub(r'(?<!\w)'+a+r'(?!\w)',b,t)
    return t
P=[
# --- ouverture
("Félicitations, tu es maire. Tu as l'écharpe, le budget, et plus de mille hectares de territoire. Il te manque juste un détail : des habitants.",.45),
("Regarde le fichier de l'Insee. Fleury-devant-Douaumont, dans la Meuse. Population en 2025 : zéro. Et pourtant, la commune existe, et quelqu'un la dirige.",.45),
("En France, elles sont six comme ça. Six communes à zéro habitant, toutes autour de Verdun. Alors à quoi sert un maire, quand il n'y a personne ?",.5),
("On va prendre ta place au sérieux. Je te donne un an, avec de vrais documents et de vraies journées, prises dans ces six villages. À la fin, tu me diras si on garde ton poste, ou si on le supprime.",.7),
# --- janvier : devenir maire
("Janvier. D'abord, comment tu as eu la place ? Pas par une élection : pour voter, il faut des électeurs.",.4),
("Tu as écrit une lettre de motivation. Oui, comme pour un stage. Et le préfet t'a nommé, pour six ans.",.5),
("La règle a plus de cent ans. Regarde ce débat du Sénat, en octobre 1919 : le préfet nomme une commission de trois personnes, et son président a les pouvoirs d'un maire. Sur le papier, tu es donc président. Mais tout le monde t'appelle madame ou monsieur le maire.",.5),
("Il te manque quand même deux choses. D'après le maire de Beaumont, tu ne votes pas aux sénatoriales, et tu ne peux pas parrainer un candidat à la présidentielle.",.6),
# --- février : ce qui s'est passé
("Février. C'est le mois où tout a basculé. En 1911, ces six villages comptent mille deux cent soixante-seize habitants.",.45),
("Le 21 février 1916, la bataille de Verdun commence. À Fleury, on donne l'ordre d'évacuer, sous la neige.",.6),
("Voici Fleury, quelques mois plus tard. Les panneaux du village racontent qu'il a été pris et repris seize fois, en deux mois.",.8),
("Après la guerre, sous la terre, il reste des obus et des morts. On classe le secteur en zone rouge. Neuf villages ont été détruits ici. Six n'ont jamais été reconstruits.",.5),
("Mais on ne les a pas effacés. Ils gardent leur nom, leurs limites, et quelqu'un pour s'en occuper. Cette année, c'est toi.",.7),
# --- mars : le budget
("Mars. Le budget. À ton avis, combien Fleury reçoit en un an, sans un seul habitant ? A, zéro euro. B, trois mille cinq cents. C, trente-cinq mille. Trois secondes.",3.1),
("Réponse C. Presque trente-cinq mille euros, en 2025. Ce sont les comptes officiels, et tout le monde peut les lire.",.45),
("Une partie vient de l'État. Mais il y a plus étonnant : onze mille euros d'impôts locaux. Personne n'habite là, et la commune touche quand même des impôts, sans doute grâce aux terrains.",.5),
("Et ça part où ? D'abord, dans l'entretien des chemins. Ensuite, dans les indemnités de la commission : un peu plus de huit mille euros sur l'année.",.45),
("Tous ne dépensent pas pareil. En 2024, Cumières a tenu toute l'année avec mille cinq cent vingt-neuf euros. À peu près cent vingt-sept euros par mois, pour une commune entière.",.6),
# --- avril : la tonte
("Avril. L'herbe pousse. Ça a l'air banal, et pourtant ça coûte cher. À l'époque, en 2014, le maire de Fleury disait y mettre la moitié de son budget.",.45),
("Ailleurs, on tond pour que ce soit joli. Lui tond pour que les trous d'obus restent visibles. Sinon, la forêt recouvre tout.",.5),
("Et on ne creuse pas n'importe où. D'après Slate, les démineurs de Metz traitent encore entre vingt et quarante tonnes d'explosifs par an. Plus de cent ans après.",.6),
("Maintenant, regarde les bornes, le long du sentier. Depuis 1972, chacune marque une maison disparue. En tondant, tu gardes les rues du village visibles.",.7),
# --- mai : le téléphone
("Mai. Ton téléphone sonne. Sur ta commune, quelqu'un a trouvé des os.",.9),
("En mai 2013, à Fleury, on retrouve vingt-six soldats dans un abri de dix mètres carrés. Sept seulement retrouvent leur nom, grâce à leur plaque.",.6),
("L'un d'eux s'appelait Jean Peyrelongue. Il est mort le 31 mai 1916. D'après le maire, on l'a retrouvé un 31 mai, quatre-vingt-dix-sept ans plus tard, jour pour jour.",1.0),
("Quand on retrouve un soldat ici, le maire fait partie des gens qu'on appelle.",1.4),
# --- juillet : un mariage
("Juillet. Un couple veut se marier chez toi. Problème : tu n'as pas de mairie. À Bezonvaux, par exemple, le maire reçoit dans la chapelle.",.45),
("Ça paraît impossible, et c'est arrivé. Le maire de Fleury raconte que son prédécesseur a célébré un mariage ici, et que lui a fait un baptême républicain. Souvent, ce sont des descendants des familles du village.",.5),
("À Beaumont, même la place de maire se transmet en famille. Un grand-père, un oncle, une mère, puis Pierre Libert, et aujourd'hui son fils. Cinq maires de la même famille, pour un village détruit.",.7),
# --- août : Ornes
("Août. Tu vas voir ton voisin, le maire d'Ornes. Son village aussi a été détruit. Avant la guerre, il était même plus gros que le tien : sept cent dix-huit habitants. Devine combien il en reste.",1.6),
("Six. Six personnes. Et ça change tout : parce qu'il a des habitants, Ornes a des électeurs, et donc un vrai maire élu. Toi, avec zéro, c'est le préfet qui choisit.",.7),
# --- septembre : la couleur, le retour
("Septembre. Au musée Albert-Kahn, il y a une photo qui ne colle pas avec ton histoire. Elle est en couleur. Elle date d'août 1922. Et la légende dit : la première maison reconstruite, près de la gare de Fleury.",.8),
("Une maison reconstruite ? Je t'ai pourtant dit que ces villages ne l'avaient jamais été. Pour le village, c'est vrai. Mais des gens ont essayé.",.5),
("On retourne au fichier de l'Insee, et on suit la ligne de Fleury. 1911 : quatre cent vingt-deux habitants. 1921 : douze. Et en 1926 : quatre-vingt-dix.",.6),
("Quatre-vingt-dix personnes vivent là, sur un champ de bataille. En 1931, elles sont encore soixante-dix-sept. Et en 1936 : zéro.",.9),
("Pourquoi il n'y a plus personne ? Je n'ai pas trouvé de document solide qui l'explique, alors je ne vais rien inventer. Si ta famille vient de là, raconte-moi en commentaire.",.6),
("Après, le fichier compte encore quelques personnes, par moments. Cinq à Fleury, en 1990. Et à Cumières, la même année, une seule. Depuis 1999, c'est zéro partout.",.8),
# --- octobre : la fête, le vote
("Octobre. Premier dimanche du mois, à Cumières. Et là, surprise : il y a du monde ! Chaque année, le maire rassemble les descendants des anciens habitants.",.45),
("Leurs grands-parents, ou leurs arrière-grands-parents, avaient une maison ici. Pendant quelques heures, le village à zéro habitant est plein. Et le soir, tout le monde rentre chez soi.",.7),
("Quelques jours plus tard, tu votes de l'argent pour une école maternelle. Et tu n'as pas un seul enfant dans ta commune.",.6),
("Ta commune fait partie de l'agglomération de Verdun, donc tu as une voix. Voici la délibération du 8 octobre 2026 : les six noms y sont, trois présents, trois représentés. Et dans ce budget, il y a l'agrandissement d'une maternelle.",.5),
("Tu trouves ça beau, ou tu trouves ça bizarre ?",.8),
("Les deux se défendent. Une voix pour zéro habitant, c'est étrange. Mais il y a des chemins, des chapelles, des visiteurs. Il faut bien que quelqu'un s'en occupe.",.7),
# --- novembre : le verdict
("Novembre. L'heure du verdict. Est-ce qu'on supprime ton poste ? Sur la carte, ce serait simple. On donne tes terres au voisin, et on efface une ligne.",.45),
("Dans l'Aisne, d'après Wikipédia, c'est arrivé à d'autres villages détruits. Et le maire de Louvemont le disait déjà en 2014 : il ne faudrait pas qu'un jour, un redécoupage décide que ces villages ne servent à rien.",.5),
("Regarde ce qu'il te reste. Plus de mairie, plus d'école. Une chapelle, des bornes, et un nom sur un panneau.",.8),
("Ce nom, d'ailleurs, existe aussi en Normandie. Là-bas, une commune s'appelait Allemagne. En pleine guerre, c'était difficile à porter. Alors elle a pris le nom de Fleury, en hommage. C'est aujourd'hui Fleury-sur-Orne.",.6),
# --- décembre : chute
("Décembre. Ton année est finie. Tu as fait tondre, voté un budget, marié un couple, répondu au téléphone. Et tu n'as pas croisé un seul habitant.",.5),
("Alors, à quoi sert le maire d'un village de zéro habitant ? À ce que l'endroit garde son nom, que les traces restent visibles, et que quelqu'un réponde quand on retrouve un soldat.",1.0),
("Maintenant, à toi de voter. On garde ton poste, ou on le supprime ? Dis-moi pourquoi en commentaire. Moi, je le garde.",.6),
]
if __name__=='__main__':
    T=[vrai(t) for t,_ in P]
    json.dump(dict(voice_id='O31r762Gb3WFygrEOGh0',model_id='eleven_v4',voice_settings={'stability':.45},tempo=1.04,paragraphs=[t for t,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
    n=len('\n\n'.join(t for t,_ in P));s=n/17.1+sum(q for _,q in P)*.96   # débit mesuré sur la Camargue
    o=f'# Texte à relire : {n} caractères, environ {int(s//60)} min {int(s%60):02d}\n\n';c=0
    for i,(t,q) in enumerate(P,1): o+=f'{i}. [{int(c//60)}:{int(c%60):02d}] {vrai(t)}\n';c+=len(t)/17.1+q*.96
    open('texte_relecture.md','w').write(o);print(o.split('\n')[0])
