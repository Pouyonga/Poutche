# usage : python3 enregistrer.py <prise> [scène ...]. Accord du 2 janvier 2027 : 3 000 crédits au maximum pour ce film (solde de départ 7 535).
import sys,json,base64,os,time
ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI+'/../00_test')
import voix; from voix import appel,solde
from texte import TXT
MAX=3000;PLANCHER=7535-3000
V=dict(CONTEUR=voix.V['CONTEUR'],PHILO=voix.V['DEDE'],SENA=voix.V['AFI'],FIRMIN=voix.V['KOSSI'],BASILE='LyP5UoOYPUqzd2tEP5jc')
p=sys.argv[1];J=ICI+'/credits.csv'
if not os.path.exists(J):open(J,'w').write('quoi,avant,apres,cout\n')
print('total prévu',sum(len(r[1]) for n,s in TXT for r in s)/2)
for nom,s in TXT:
    if sys.argv[2:] and nom not in sys.argv[2:]:continue
    f=f'{ICI}/voix/{nom}_{p}'
    if os.path.exists(f+'.mp3'):continue
    est=-(-sum(len(r[1]) for r in s)//2);moi=sum(float(l.rsplit(',',1)[1]) for l in open(J).readlines()[1:]);a=solde()
    if moi+est>MAX or a-est<PLANCHER:raise SystemExit(f'STOP budget : {moi}, solde {a}')
    d=appel('text-to-dialogue/with-timestamps?output_format=mp3_44100_192',dict(inputs=[dict(text=r[1],voice_id=V[r[0]]) for r in s],model_id='eleven_v3',language_code='fr',seed=200+ord(p),settings=dict(stability=.5)))
    open(f+'.mp3','wb').write(base64.b64decode(d.pop('audio_base64')));json.dump(d,open(f+'.json','w'),ensure_ascii=False)
    time.sleep(1);b=solde();open(J,'a').write(f'{nom} prise {p},{a},{b},{est}\n');print(nom,est,'solde',b,'total',moi+est,flush=True)
