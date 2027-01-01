# prise m = seulement le conteur (Mbayo) et l'oncle (Koffi), les autres répliques restent celles des prises b et c.
# Enregistre les scènes en vrais dialogues (text-to-dialogue, eleven_v3). usage : python3 enregistrer.py <prise> [scène ...]
import sys; from voix import *
V['AYOKO']=V.pop('DEDE'); N,A,F,K='CONTEUR','AYOKO','AFI','KOSSI'
SC={
'01':[(N,"[grave] Afi est entrée dans le feu… pour sauver le cahier de sa dette.")],
'02':[(N,"[calme] Lomé, au Togo. 1974. La mère d'Afi vient de mourir. Elle vendait des pagnes au Grand Marché. Les frères de sa mère emportent tout. [pause] Même les marmites."),
      (N,"Alors Maman Ayoko, la plus riche des marchandes, sort le cahier de la morte."),
      (A,"[froide] Elle laisse aussi une dette. Trois cent mille francs. [pause] Qui la prend ?"),
      (N,"Les oncles regardent leurs chaussures."),(A,"[sèche] Bien. C'est la petite qui paiera.")],
'03':[(N,"[calme] Afi a quatorze ans. Elle porte les ballots. Elle apprend à ne jamais donner son prix la première. Chaque samedi, elle pose ses pièces. Maman Ayoko écrit… et referme le cahier."),
      (N,"Au marché, on l'appelle « la fille de la dette »."),(F,"[lasse] Il reste combien ?"),(A,"[froide] Le cahier n'est pas fini.")],
'04':[(N,"Chaque année, l'oncle Kossi passe saluer."),(K,"[mielleux] Quand la petite aura fini de payer, elle rentre chez moi. [pause] Avec ce qu'elle gagne."),(A,"[sèche] Pas encore.")],
'05':[(N,"[à voix basse] Un soir, Afi lit par-dessus son épaule. Le chiffre n'a pas baissé. [pause] Il a monté."),(F,"[colère contenue] Voleuse. Vous me volez."),(A,"[calme] Apprends à compter.")],
'06':[(N,"[tendu] Et puis, la dixième année, une nuit, le feu. Le cahier est resté dedans."),(A,"[crie] Laisse-le brûler !"),
      (N,"Afi n'a qu'à ne pas bouger. Demain, elle ne devra plus rien."),(F,"[bouleversée] Sans lui… qui croira que ma mère a payé ?")],
'07':[(N,"[à voix basse] Elle ressort. Elle ouvre le cahier. Première page.")],
'08':[(N,"[ému] L'écriture de sa mère. [pause] « Pour Afi. »"),
      (A,"[doucement] Ta mère ne me devait rien. C'était mon associée. Sa part, tes pièces… tout est à la banque. Pour toi."),
      (F,"[voix brisée] Dix ans que je vous déteste."),(A,"[doucement] Il le fallait. [pause] Un héritage, tes oncles l'auraient pris. Une dette… personne n'en a voulu.")],
'09':[(N,"[calme] Au matin, l'oncle Kossi arrive en courant."),(K,"[essoufflé, mielleux] Ma fille ! Il paraît que ta mère t'a laissé quelque chose ?"),(F,"[calme, sourire froid] Oui, mon oncle. Une dette. [pause] Qui la prend ?")],
}
if __name__=='__main__':
    p=sys.argv[1]
    for k in sys.argv[2:] or SC:
        f=f'{ICI}/voix/{k}_{p}'; ix=[i for i,(q,_) in enumerate(SC[k]) if p not in 'mno' or q in (N,K)]; l=[SC[k][i] for i in ix]; tot=sum(len(t) for _,t in l)
        d=payer(f'dialogue {k} prise {p}',tot,'text-to-dialogue/with-timestamps?output_format=mp3_44100_192',
          dict(inputs=[dict(text=t,voice_id=V[q]) for q,t in l],model_id='eleven_v3',language_code='fr',seed=100+ord(p),settings=dict(stability=.5)))
        for g in d['voice_segments']: g['dialogue_input_index']=ix[g['dialogue_input_index']]
        open(f+'.mp3','wb').write(base64.b64decode(d.pop('audio_base64'))); json.dump(d,open(f+'.json','w'),ensure_ascii=False)
