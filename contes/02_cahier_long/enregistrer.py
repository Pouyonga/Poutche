# Enregistre les nouvelles répliques de texte.py (text-to-dialogue, eleven_v3). usage : python3 enregistrer.py <prise> [scène ...]
# Accord du 1er janvier 2027 : 1 700 crédits au maximum pour ce film (solde de départ 8 722).
import sys,json,base64,os,time
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../00_test'))
import voix; from voix import appel,solde
from texte import TXT
ICI=os.path.dirname(os.path.abspath(__file__));MAX=1700;PLANCHER=8722-1700
V=dict(CONTEUR=voix.V['CONTEUR'],AYOKO=voix.V['DEDE'],AFI=voix.V['AFI'],KOSSI=voix.V['KOSSI'])
p=sys.argv[1]
for nom,s in TXT:
    if sys.argv[2:] and nom not in sys.argv[2:]:continue
    ix=[i for i,r in enumerate(s) if r[0]=='+']
    if not ix:continue
    f=f'{ICI}/voix/{nom}_{p}'
    if os.path.exists(f+'.mp3'):print('déjà là',nom);continue
    est=-(-sum(len(s[i][2]) for i in ix)//2);moi=sum(float(l.rsplit(',',1)[1]) for l in open(ICI+'/credits.csv').readlines()[1:]);a=solde()
    if moi+est>MAX or a-est<PLANCHER:raise SystemExit(f'STOP budget : dépensé {moi}, solde {a}')
    d=appel('text-to-dialogue/with-timestamps?output_format=mp3_44100_192',dict(inputs=[dict(text=s[i][2],voice_id=V[s[i][1]]) for i in ix],model_id='eleven_v3',language_code='fr',seed=200+ord(p),settings=dict(stability=.5)))
    for g in d['voice_segments']:g['dialogue_input_index']=ix[g['dialogue_input_index']]
    open(f+'.mp3','wb').write(base64.b64decode(d.pop('audio_base64')));json.dump(d,open(f+'.json','w'),ensure_ascii=False)
    time.sleep(1);b=solde();open(ICI+'/credits.csv','a').write(f'{nom} prise {p},{a},{b},{est}\n');print(nom,est,'solde',b,'total',moi+est,flush=True)
