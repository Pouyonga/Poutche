import json
# (qui, texte, pause). V = Victoire ; LUI = la vraie voix enregistrée au téléphone (le texte est ce qu'on espère, on garde SES mots)
P=[
("LUI","Ce soir, on va s'enjailler !",.3),
("V","S'enjailler, c'est faire la fête. Et ce mot n'est pas né à Paris. Regarde le Larousse : « mot nouchi ». Le nouchi, c'est l'argot d'Abidjan, en Côte d'Ivoire.",.35),
("V","Alors, comment un mot de la rue, à Abidjan, a-t-il fini dans ton dictionnaire ?",.6),
("V","Voici un Larousse de mille neuf cent neuf. On cherche. Enjabler… enjablure… et tout de suite après, enjaler. S'enjailler devrait être juste là. Il n'y a rien.",.5),
("V","Facile, tu me diras : c'est l'anglais « enjoy », un peu déformé. Le Larousse d'aujourd'hui le dit aussi. Mais sur cette vieille page, plus bas, il manque un deuxième mot. Et celui-là change toute l'histoire.",.8),

("V","Avant de le chercher, un petit test. Voici quatre mots qu'on entend à Abidjan. Trois sont dans le Larousse en ligne. Un seul n'y est pas. Lève la main quand tu l'entends.",.4),
("LUI","Cadeauter.",.9),("LUI","Siester.",.9),("LUI","Zouglou.",.9),("LUI","Gaou.",2.6),
("V","Cadeauter, offrir un cadeau : il y est. Siester, faire la sieste : il y est aussi. Le zouglou, une musique née à Abidjan : oui, avec une belle définition.",.35),
("V","L'intrus, c'est gaou. Un gaou, c'est quelqu'un de naïf, qui se fait avoir. Tu connais peut-être la chanson Premier Gaou : c'était un énorme tube en France, en deux mille deux. Et pourtant, le jour où j'ai cherché, le mot n'y était pas !",.4),
("V","Donc un tube ne suffit pas. S'enjailler a réussi autrement.",.7),

("V","Pour comprendre, il faut aller là où il est né. Abidjan. Plusieurs millions d'habitants, des tours au bord de l'eau, des taxis orange. Et sur les taxis, des phrases entières. Ici, même les voitures ont quelque chose à dire !",.4),
("V","Le français est arrivé avec la colonisation. Il n'a pas été choisi. En mille neuf cent soixante, à l'indépendance, il est resté la langue officielle, dans un pays qui en parle une soixantaine d'autres.",.4),
("V","Alors, dans les années soixante-dix ou quatre-vingt, des jeunes d'Abidjan se mettent à bricoler. Ils prennent des mots partout, et ils les assemblent. Écoute celui-ci.",.3),
("LUI","Bramôgô.",.9),
("V","On le démonte. Bras, c'est du français. Môgô, c'est « homme », en dioula. Ton bramôgô, c'est ton ami. Celui qui est comme ton bras.",.5),
("V","Et ce bricolage, Abidjan le fait même avec de vieux mots français. Maquis, par exemple. Tu penses à la forêt ? Aux résistants ? Dans le Larousse, il y a une ligne de plus : en Afrique, un maquis, c'est un bar où l'on danse. À Abidjan, on y mange du poisson braisé, dehors, avec la musique à fond. Tu ne prendras plus jamais le maquis de la même façon.",.5),
("V","C'est ça, le nouchi. Personne ne sait exactement qui l'a commencé, et les chercheurs discutent encore. Mais une chose est sûre : au début, ces mots n'étaient pas faits pour toi.",.7),

("V","Un argot, ça sert aussi à ne pas être compris. Des parents, par exemple. Ou du professeur ! Sauf que tout le monde finit par comprendre. Alors, il faut changer la serrure.",.4),
("V","Une étude raconte une astuce géniale. En nouchi, « djor », ça veut dire rentrer. Tout le monde le sait ? Très bien. On ne dit plus djor. On dit… Djorkaeff. Comme le footballeur !",.3),
("LUI","Bon, moi, je vais Djorkaeff.",.5),
("V","Traduction : je rentre chez moi. À ton tour. Si quelqu'un te dit : « Attention, tu vas Tombouctou »… qu'est-ce qui va t'arriver ? Trois secondes.",3.0),
("V","Tu vas tomber ! Tombouctou, tomber. Voilà comment on garde un secret, avec une ville du Mali et un champion du monde.",.4),
("V","Mais un secret, c'est fait pour rester dans son quartier. S'enjailler, lui, a traversé la mer. On a retrouvé sa trace.",.7),

("V","On remonte le temps. Deux mille dix-sept : le mot est dans le Petit Robert. L'éditeur s'amuse même à écrire cette phrase : « Si vous vous enjaillez en faisant la chouille, vous risquez d'être en chien le lendemain. » C'est un dictionnaire qui parle, hein !",.4),
("V","Mais les jeunes n'ont pas attendu le dictionnaire. Regarde cette chanson de rap. Les Neg'Marrons, un groupe de la région parisienne. « L'excès de curiosité était tel qu'on s'enjaillait. » L'année ? Deux mille.",.4),
("V","Deux mille ! Deux ans avant que Premier Gaou devienne un tube en France. Le mot était donc déjà là, dans les quartiers, chez les cousins, les voisins, les copains de classe. Qui l'a apporté le premier ? Je n'ai trouvé personne qui puisse le prouver.",.5),
("V","Un journal américain raconte une petite scène. Un Ivoirien marche dans la rue, en France. Derrière lui, une voix dit : « Je m'enjaille ! » Il se retourne, content : un compatriote ! Et il voit… un jeune Français, qui n'a peut-être jamais mis les pieds à Abidjan.",.7),

("V","Voilà pour le voyage. Mais qui garde la porte du dictionnaire ? On imagine des messieurs en costume, qui choisissent les beaux mots. En fait, ils comptent.",.4),
("V","Pour entrer dans le Petit Robert, il faut trois choses. Que le mot soit beaucoup utilisé. Qu'on le croise partout : dans les livres, les journaux, sur les réseaux. Et surtout, qu'il dure. S'enjailler a tenu bon. Le dictionnaire n'a pas décidé : il a suivi.",.4),
("V","Mais regarde bien les deux fiches. Le Robert en ligne écrit : « S'amuser, faire la fête. » Et c'est tout. Pas un mot sur Abidjan ! Le Larousse, lui, le dit dès la première ligne. Même mot, deux dictionnaires… et un seul raconte d'où il vient.",.5),
("V","On pourrait s'arrêter là. Un mot anglais, passé par Abidjan, arrivé en France. Mais il nous reste une place vide. Et une question que le Larousse ne pose pas : « enjoy »… il vient d'où, lui ?",.8),

("V","On ouvre un dictionnaire américain. Enjoy. On descend. Et là, on lit : « enjoir ». Un vieux verbe français, fabriqué avec un mot que tu connais très bien. Joie.",1.0),
("V","Retourne à la page de mille neuf cent neuf. Enjoindre… enjointé… et enjôlement. « Enjoir » devrait être là. Le deuxième mot manquant, c'est lui.",.6),
("V","On le parlait en Angleterre, après Guillaume le Conquérant. Et regarde ce vers, écrit il y a plus de huit cents ans. Le roi est si content qu'il « s'enjoi ». S'enjoi ! Il se réjouit. Le roi s'enjaille, presque !",.6),
("V","Je mets les dictionnaires bout à bout. Le vieux français avait enjoir. L'anglais en a fait enjoy. Abidjan en a fait s'enjailler. Et la France l'a repris, sans reconnaître son vieux cousin.",.6),
("V","Attention, ça ne veut pas dire que le mot était français. Ce dictionnaire, lui, avait laissé la place vide. C'est Abidjan qui a pris un mot anglais, qui l'a tordu, qui lui a donné du rythme, et qui en a fait un mot neuf.",.8),

("V","Une précaution, quand même. Le lien avec enjoy, c'est le Larousse qui le donne. Un journal suisse écrit « peut-être ». Et d'autres pensent à un vieux mot de l'ouest de la France, la jaille. Un mot né dans la rue, ça n'a pas d'acte de naissance.",.6),
("V","Alors, j'ai demandé à quelqu'un d'Abidjan ce que ça lui fait, d'entendre des Français dire s'enjailler.",.4),
("LUI","[sa réponse à lui, 10 à 15 secondes, telle quelle]",.8),
("V","Voilà. En mille neuf cent neuf, entre enjablure et enjaler, il n'y avait rien. Aujourd'hui, il y a un mot. Et il vient d'Abidjan.",.4),
("LUI","S'enjailler.",.6),
("V","Et toi, quel mot de chez toi manque encore au dictionnaire ? Écris-le-moi, avec sa définition.",.8)]
json.dump(dict(voice_id="O31r762Gb3WFygrEOGh0",model_id="eleven_v4",voice_settings={"stability":.45},tempo=1.04,qui=[q for q,_,_ in P],paragraphs=[t for _,t,_ in P],pauses=[s for *_,s in P]),open('script.json','w'),ensure_ascii=False,indent=1)
v=[t for q,t,_ in P if q=="V"];n=sum(map(len,v));est=n/17+sum(s for *_,s in P)+25
print(sum(len(t.split()) for t in v),n,len(v),"durée estimée",round(est/60,2))
c=0
for q,t,s in P:
    c+=(len(t)/17 if q=="V" else (13 if t[0]=="[" else 1.5))+s
    if any(k in t for k in("Alors, comment un","Bramôgô.","On remonte le temps","On ouvre un","Une précaution")):print(round(c),t[:40])
