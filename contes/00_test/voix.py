# Voix ElevenLabs avec plafond de crédits (6 000 pour tout le test). Chaque appel lit le solde avant et après et l'inscrit dans credits.csv (le solde a quelques minutes de retard).
import json,os,subprocess,base64,time,urllib.request,urllib.error
ICI=os.path.dirname(os.path.abspath(__file__)); API='https://api.elevenlabs.io/v1/'
PLANCHER=8555   # accord du 1er janvier 2027 : 700 crédits au plus pour changer de conteur, même sous la réserve de CurioScope (solde de départ 9 255)
MAX=2738   # dépense propre à ce test, comptée à 0,5 crédit par signe (tarif vérifié dans /v1/history)
V=dict(CONTEUR='W7cPrdsmulsYkUzeQZYe',DEDE='BOeZBA6bLPZ8ilXiFzKW',AFI='2mKBTbY0l488i1XZBHuM',KOSSI='US7JNDBXysgQy5N58jgS')
def appel(chemin,corps=None,brut=False):
    r=urllib.request.Request(API+chemin,data=json.dumps(corps).encode() if corps is not None else None,headers={'Content-Type':'application/json','xi-api-key':'x'})
    try: d=urllib.request.urlopen(r,timeout=180).read()
    except urllib.error.HTTPError as e: raise SystemExit(f'{e.code} {e.read()[:600]}')
    return d if brut else json.loads(d)
def solde():
    d=appel('user/subscription'); return d['character_limit']-d['character_count']
def payer(quoi,estime,chemin,corps,brut=False):
    a=solde()
    moi=sum(float(l.rsplit(',',1)[1]) for l in open(ICI+'/credits.csv').readlines()[1:]); estime=-(-estime//2)
    if a-estime<PLANCHER or moi+estime>MAX: raise SystemExit(f'STOP budget : solde {a}, plancher {PLANCHER}')
    d=appel(chemin,corps,brut); time.sleep(2); b=solde()
    with open(ICI+'/credits.csv','a') as f: f.write(f'{quoi},{a},{b},{estime}\n')
    print(quoi,'coût',estime,'solde',b,'dépense du test',moi+estime); return d
