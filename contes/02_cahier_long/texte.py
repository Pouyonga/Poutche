# Texte complet de la version longue. ('=', scène.indice) = réplique déjà enregistrée (00_test) ; ('+', qui, texte) = nouvelle réplique.
N,A,F,K='CONTEUR','AYOKO','AFI','KOSSI'
TXT=[
('accroche',[('=','01.0'),('+',N,"[grave] Ce cahier, elle le haïssait depuis dix ans.")]),
('deuil',[('=','02.0'),('=','02.1'),('=','02.2'),('=','02.3'),('=','02.4'),
  ('+',N,"[à voix basse] Avant de mourir, sa mère lui avait soufflé : « Va chez Ayoko. » [pause] Afi avait cru que c'était pour être consolée.")]),
('premier_soir',[('+',N,"[calme] Le premier soir, Afi refuse de manger."),('+',A,"[sèche] Mange. Une dette maigre ne rapporte rien."),
  ('+',N,"[calme] La nuit, elle a froid. Au matin, un pagne neuf est posé sur ses épaules."),('+',A,"[froide] C'est pour les souris. Elles allaient me l'abîmer.")]),
('apprendre',[('=','03.0'),('=','03.1'),('=','03.2'),('=','03.3')]),
('cliente',[('+',N,"[amusé] À dix-sept ans, une cliente lui rit au nez. « Trop cher, petite. » Afi ne répond pas. Elle replie le pagne, lentement. Elle compte jusqu'à dix. [pause] À neuf, la cliente paie."),
  ('+',A,"[sèche] Tu as souri trop tôt."),
  ('+',N,"[calme] Ce soir-là, Maman Ayoko ouvre le cahier, et elle écrit longtemps. [pause] Bien trop longtemps, pour une seule vente.")]),
('visite',[('=','04.0'),('=','04.1'),('=','04.2'),('+',K,"[mielleux, plus bas] Et si ce cahier… n'existait plus ?"),('+',A,"[glaciale] Il existe, Kossi.")]),
('tabouret',[('+',N,"[calme] Une fois par an, toujours le même jour, Maman Ayoko ferme la boutique. Elle dit que c'est l'inventaire. Mais elle ne compte rien. Elle reste assise, devant un tabouret vide."),
  ('+',F,"[douce] C'est pour qui ?"),('+',A,"[bas] Pour une cliente. [pause] Elle est en retard.")]),
('chiffre',[('=','05.0'),('=','05.1'),('=','05.2')]),
('portail',[('+',N,"[à voix basse] Cette nuit-là, Afi fait son ballot. Elle pousse le portail. Il n'est pas fermé à clé. [pause] Il ne l'a jamais été. La rue est vide. Elle pourrait courir. Mais si elle part, sa mère restera, pour toujours, celle qui n'a pas payé."),
  ('+',N,"Alors Afi rentre."),('+',F,"[froide] Je paierai tout. Et après, je ne vous connaîtrai plus."),('+',A,"[bas] Alors, compte bien.")]),
('feu',[('=','06.0'),('=','06.1'),('=','06.2'),('=','06.3'),
  ('+',N,"[tendu] Dedans, on ne voit plus rien. Mais cette boutique, Afi la connaît par cœur. Douze pas jusqu'au comptoir. Elle les compte, comme on le lui a appris. Dix. Onze. [pause] Le tiroir est brûlant. Elle enroule sa main dans un pagne, et elle tire."),
  ('+',N,"[tendu] Dehors, la plus riche des marchandes ne regarde pas sa boutique. Elle hurle un nom."),('+',A,"[crie, désespérée] Afi !")]),
('page',[('=','07.0'),('=','08.0'),
  ('+',N,"[ému] Puis une autre écriture. Celle de Maman Ayoko. Chaque samedi, chaque pièce. Et dans la marge, des mots minuscules. « Elle a vendu sans baisser les yeux. » [pause] « Aujourd'hui, elle a ri. »")]),
('aveu',[('=','08.1'),('+',F,"[perdue] Mais le chiffre… il montait."),('+',A,"[doucement] Ce n'était pas ce que tu devais. [pause] C'était ce que tu avais."),
  ('=','08.2'),('=','08.3'),('+',F,"[voix brisée] Pourquoi ne m'avoir rien dit ?"),
  ('+',A,"[doucement] Tu n'aurais pas su mentir à ton oncle. [pause] Et moi… je n'aurais pas su te regarder partir.")]),
('matin',[('=','09.0'),('+',N,"[à voix basse] Ses sandales… sentent encore le pétrole."),('=','09.1'),('=','09.2'),('+',N,"[calme] L'oncle Kossi regarde ses chaussures.")]),
('fin',[('+',N,"[chaleureux] Afi a rebâti la boutique. Au-dessus de la porte, elle a fait peindre deux noms. Le sien, et celui d'Ayoko. [pause] Et le soir, c'est elle, maintenant, qui écrit dans le cahier."),
  ('+',N,"Et vous ? À sa place… est-ce que vous auriez pardonné ?")]),
]
if __name__=='__main__':
    import json,collections
    L={f"{l['sc']}.{l['i']}":l for l in json.load(open('../00_test/lignes.json'))};c=collections.Counter();vieux=0
    for _,s in TXT:
        for r in s:
            if r[0]=='=':vieux+=L[r[1]]['fin']-L[r[1]]['debut']
            else:c[r[1]]+=len(r[2])
    n=sum(c.values());print(dict(c),'signes',n,'crédits',n/2,'| voix déjà là',round(vieux),'s, nouvelles ~',round(n/13.5),'s')
    assert {r[1] for _,s in TXT for r in s if r[0]=='='}==set(L),set(L)-{r[1] for _,s in TXT for r in s if r[0]=='='}
