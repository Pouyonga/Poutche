# Texte de la vidéo. Les mots malgaches sont écrits « comme ils se prononcent » pour la voix (o se dit ou) ; MOTS donne la vraie orthographe (sous-titres, relecture).
import json
MOTS={'massouanndrou':'masoandro','massou':'maso','anndrou':'andro','télou':'telo','dimi':'dimy','fitou':'fito','vatou':'vato','voulana':'volana','lanitch':'lanitra','walou':'walu','valou':'valo','woulou':'wulu','voulou':'volo','oumbi':'omby','oussi':'osy','oundri':'ondry','ammboua':'amboa','avaratch':'avaratra','sammbou':'sambo','ranou':'rano','Ranoumafane':'Ranomafana','mafane':'mafana','noussi':'nosy','Bé':'Be','Ammbatoulammpi':'Ambatolampy','Ammbatounndrazak':'Ambatondrazaka','kibouchi':'kibushi','Ma-anyanes':'Maanyans','ma-anyane':'maanyan','Ma-anyane':'Maanyan','Adelar':'Adelaar','baratt':'barat','tatou':'tatu','torou':'toru'}
def vrai(t):
    import re
    for a,b in MOTS.items(): t=re.sub(r'(?<!\w)'+a+r'(?!\w)',b,t); t=re.sub(r'(?<!\w)'+a[0].upper()+a[1:]+r'(?!\w)',b[0].upper()+b[1:],t)
    return t
P=[
# --- ouverture (45 s)
("Trois, à Madagascar : télou. Trois, à Bornéo ? Le même mot.",.3),
("Des chercheurs l'écrivent : la langue la plus proche du malgache se parle à Bornéo, en Asie.",.35),
("Madagascar est en Afrique. Alors, pourquoi sa langue vient d'Asie ?",.5),
("Tu imagines des marins de Bornéo qui traversent l'océan. C'est la première idée qui vient.",.3),
("Sauf que ce peuple de Bornéo, les Ma-anyanes, vit dans les terres. Il cultive du riz. Et il n'est pas connu pour naviguer en haute mer.",.4),
("Alors on va suivre les mots. Un mot de malgache est peut-être dans ton placard.",.45),
("Commence par celui-ci. Massou, c'est l'œil. Anndrou, le jour. Massouanndrou, l'œil du jour, c'est quoi ?",1.7),
("Le soleil ! Garde ce mot dans ta poche : il cache la fin de l'histoire.",.7),
# --- le placard
("Maintenant, le placard. Un chapeau de plage, un cabas, la ficelle pour attacher les tomates. Cette fibre, c'est du raphia. Et raphia… c'est du malgache.",.4),
("Un grand dictionnaire du français l'écrit : emprunté au malgache. Tu parlais donc déjà un mot de malgache, et personne ne t'avait prévenu.",.6),
("Mais raphia a voyagé tout seul, avec la marchandise. Entre Madagascar et Bornéo, c'est autre chose. À gauche, le malgache. À droite, le ma-anyane. Regarde.",.5),
("La pierre : vatou.",1.0),
("La lune : voulana.",1.0),
("Le ciel : lanitch.",1.0),
("Cinq, dimi. Et sept, fitou.",1.2),
("Regarde les lettres. À Bornéo, un W ; à Madagascar, un V. Et le P de Bornéo devient un F. Ce n'est pas du hasard : ça revient mot après mot, presque comme une règle. Teste-la. Huit, à Bornéo, se dit walou. Et en malgache ?",1.6),
("Valou ! Un autre : les cheveux. À Bornéo, woulou. Et à Madagascar ?",1.6),
("Voulou ! Tu viens de deviner deux mots dans une langue que tu ne parles pas. Et anndrou, le jour, celui de ta poche ? Lui aussi a son jumeau à Bornéo.",.6),
("On emprunte facilement un mot pour un chapeau. Beaucoup moins pour dire la lune ou la pierre. Ces mots-là, d'habitude, on les tient de ses parents.",.35),
("Pour les linguistes, ce sont deux cousines. Pas des jumelles ! Un Malgache et un Ma-anyane qui se rencontrent ne se comprennent pas pour autant. Mais leurs langues descendent d'une même langue, parlée autrefois à Bornéo.",.7),
# --- la réponse évidente
("Bon. Et nos marins de Bornéo, alors ? De là-bas à Madagascar, il y a plus de sept mille kilomètres à vol d'oiseau. En gros, Paris-Bombay. Depuis l'Afrique : environ quatre cents.",.4),
("C'est faisable. Sur un temple de Java, un bateau est sculpté dans la pierre depuis plus de mille ans. En deux mille trois, des passionnés en ont construit un pareil. Partis d'Indonésie, ils sont passés par Madagascar, et ils ont fini au Ghana.",.4),
("Mais un bateau, il faut savoir le mener. Autrefois, la mer entrait peut-être beaucoup plus loin dans Bornéo, et ce peuple vivait peut-être plus près de la côte. Ça n'en fait pas des capitaines.",.5),
("Bornéo explique la langue. Il reste deux questions. Qui tenait la barre ? Et pourquoi cette langue est restée, si près de l'Afrique ?",.8),
# --- les Malais
("Pour la barre, il y a un indice. Prends une boussole. Le nord, en malgache, se dit avaratch. D'après le linguiste Alexander Adelar, ça vient du malais baratt. Et baratt, en malais, veut dire… l'ouest !",.8),
("L'ouest est devenu le nord ? Au départ, baratt, c'était un vent : la mousson d'ouest. Un mot de marin. Comment il a tourné jusqu'au nord, je n'ai pas trouvé d'explication sûre. Alors je ne vais pas l'inventer.",.4),
("Le bateau, sammbou, vient aussi du malais. Et les Malais, eux, étaient des marins. Ils faisaient du commerce jusque dans l'océan Indien.",.4),
("L'hypothèse d'Adelar : des gens de Bornéo ont embarqué sur des bateaux menés par des Malais. Équipage, passagers, associés ? On ne le sait pas. Mais ils sont partis avec leur langue.",.8),
# --- la carte
("On débarque. Et maintenant, tu peux lire la carte. Ammbatoulammpi, Ammbatounndrazak : cherche vatou, la pierre. Le V est devenu un B, mais elle est là. Et Ranoumafane ? Ranou, c'est l'eau, comme à Bornéo. Mafane, c'est chaud. À ton avis, qu'est-ce qu'on trouve à Ranoumafane ?",1.6),
("Des sources d'eau chaude. C'était écrit dessus. Et au nord, Noussi Bé ? Noussi, une île. Bé, grande. Une grande île, tout simplement.",.7),
# --- la ferme
("Tous les mots viennent d'Asie, alors ? Viens à la ferme. Je te donne l'animal, tu me dis d'où vient son nom. Asie, ou Afrique ?",.5),
("Oumbi, le zébu.",1.3),
("Afrique !",.5),
("Oussi, la chèvre.",1.1),
("Afrique.",.4),
("Oundri, le mouton. Et ammboua, un des deux mots pour le chien ?",1.2),
("Afrique, et encore Afrique. Ces noms viennent des langues bantoues, celles de la côte d'en face. La poule, je l'ai laissée dehors : les spécialistes ne sont pas d'accord sur son nom.",.5),
("Et maintenant, compte les zébus. Trois zébus : oumbi télou. Un mot d'Afrique, un mot d'Asie. Et dans ta poche, massouanndrou, c'est pareil : un des deux morceaux vient d'Afrique. Je te laisse chercher lequel.",.8),
("Même l'assiette raconte quelque chose. Dans des fouilles vieilles de plus de mille ans, sur la côte africaine, on trouve surtout des plantes africaines, comme le sorgho. À Madagascar et aux Comores : surtout du riz, venu d'Asie.",.6),
# --- le paradoxe
("Et là, quelque chose coince. Des chercheurs ont parcouru deux cent cinquante-sept villages de l'île. Chez sept cents habitants, ils ont lu l'ADN en détail. En moyenne, la plus grande part vient d'Afrique : cinquante-neuf pour cent. Et trente-sept d'Asie.",.4),
("Ça change beaucoup d'une région à l'autre. Mais regarde. En face, sur la côte africaine, en swahili, trois se dit tatou. Alors pourquoi, à Madagascar, on ne dit pas tatou ?",1.3),
# --- la réponse
("Parce qu'une langue ne se transmet pas comme un gène. Une langue, ça s'apprend. Et souvent, on apprend celle qu'on trouve en arrivant.",.5),
("La France a connu un peu la même chose. Elle porte le nom des Francs, qui parlaient une langue germanique. Ils ont pris le pouvoir, et ils nous ont laissé la guerre, la hache et le bleu. Les mots, hein ! Et pourtant, toi et moi, on parle une langue qui vient du latin.",.6),
("Maintenant, regarde l'île. Voici un premier scénario. Il y a plus de mille ans, un petit groupe, des hommes et des femmes, s'installe avec la langue de Bornéo. Combien ? Un modèle donne une trentaine de femmes, avec une marge énorme. Retiens juste : peu de monde.",.6),
("Leurs enfants parlent cette langue. Et de village en village, elle gagne toute l'île.",1.8),
("Ensuite, imagine : tu arrives d'Afrique. Au village, l'eau se dit ranou. Tu as soif. Tu demandes quoi ?",1.4),
("Ranou. Mais ton zébu, tu gardes son nom : oumbi. Et regarde. Les premiers mots ne s'éteignent pas. Les tiens s'allument à côté.",1.4),
("Ce scénario, l'Asie d'abord, l'Afrique ensuite, c'est celui d'une équipe de généticiens. Adelar en doute. Pour lui, le mélange a commencé avant, sans doute sur la côte africaine : ceux qui ont débarqué étaient déjà mêlés.",.4),
("Le débat est ouvert. Mais dans les deux cas, la langue de départ vient de Bornéo. Et l'Afrique y a mis sa marque, jusque dans la grammaire.",.7),
# --- en France aussi
("Et cette famille de langues, tu l'as aussi en France. À Mayotte, près d'un habitant sur cinq, à partir de quinze ans, déclare maîtriser le kibouchi, le malgache de l'île. Trois, en kibouchi ? Télou. Et à Tahiti, à l'autre bout du monde ? Torou. La famille va de Madagascar à l'île de Pâques.",.8),
# --- fin
("Et le mot dans ta poche ? Massouanndrou, l'œil du jour. En indonésien, le soleil se dit matahari. Mata, l'œil. Hari, le jour. La même image ! Anndrou, le jour, a son jumeau à Bornéo. Et massou, l'œil ? D'après Adelar, lui, il vient d'Afrique.",.6),
("Un œil d'Afrique, un jour d'Asie. Et pour faire le soleil, il faut les deux.",1.2),
("Alors, pourquoi la langue de Madagascar vient d'Asie ? Un petit groupe l'a apportée de Bornéo, probablement avec des marins malais. Des gens venus d'Afrique l'ont apprise, y ont mis leurs mots, et ensemble, ils en ont fait le malgache.",.8),
("Au début, tu connaissais un mot de malgache : raphia. Maintenant, tu en as plus de vingt. Alors, trois, à Madagascar ? Télou. Et chez toi, dans la langue de ta famille, trois, ça se dit comment ?",.8)]
json.dump(dict(voice_id="O31r762Gb3WFygrEOGh0",model_id="eleven_v4",voice_settings={"stability":.45},tempo=1.04,paragraphs=[p for p,_ in P],pauses=[q for _,q in P]),open('script.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    n=sum(len(p) for p,_ in P);T=sum(len(p)/17.34 for p,_ in P)+sum(q for _,q in P);print(sum(len(p.split()) for p,_ in P),'mots',n,'signes',len(P),'par.',sum(q for _,q in P),'s de silence, environ',int(T//60),int(T%60),'| ouverture',sum(len(p.split()) for p,_ in P[:8]),'mots');t=0
    with open('texte_relecture.md','w') as f:
        for i,(p,q) in enumerate(P):f.write(f'{i+1}. [{int(t//60)}:{int(t%60):02d}, {t/T*100:.0f} %] {vrai(p)}  _(silence {q} s)_\n');t+=len(p)/17.34+q
