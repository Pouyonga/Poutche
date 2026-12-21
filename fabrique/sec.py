# Rapports officiels SEC (10-K) : téléchargement, recherche de passages, captures surlignées.
# python3 sec.py telecharger <TICKER> <dossier>          -> <dossier>/10k.htm + 10k.txt
# python3 sec.py chercher <dossier> "motif regex" [...]  -> affiche les passages
# python3 sec.py capture <dossier> <sortie.png> tableau "Titre du tableau" "Ligne à surligner"
# python3 sec.py capture <dossier> <sortie.png> phrase "phrase exacte à surligner"
import sys, os, re, json, html, subprocess, urllib.request
UA = {"User-Agent": "research-script/1.0 admin@example.com"}
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers=UA)).read()
cmd = sys.argv[1]
if cmd == 'telecharger':
    tk, D = sys.argv[2].upper(), sys.argv[3]; os.makedirs(D, exist_ok=True)
    m = json.loads(get("https://www.sec.gov/files/company_tickers.json"))
    cik = next(v['cik_str'] for v in m.values() if v['ticker'] == tk)
    r = json.loads(get(f"https://data.sec.gov/submissions/CIK{cik:010d}.json"))['filings']['recent']
    i = next(k for k, f in enumerate(r['form']) if f in ('10-K', '20-F'))
    acc = r['accessionNumber'][i].replace('-', ''); doc = r['primaryDocument'][i]
    raw = get(f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc}/{doc}")
    open(os.path.join(D, '10k.htm'), 'wb').write(raw)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', raw.decode('utf8', 'ignore'))); t = re.sub(r'\s+', ' ', t)
    open(os.path.join(D, '10k.txt'), 'w').write(t)
    print(f"{tk} : {r['form'][i]} déposé le {r['filingDate'][i]} ({doc}), {len(t)//1000} k caractères")
elif cmd == 'chercher':
    t = open(os.path.join(sys.argv[2], '10k.txt')).read()
    for pat in sys.argv[3:]:
        for m in list(re.finditer(pat, t))[:3]: print(f">> {pat} | {t[max(0,m.start()-250):m.end()+300]}\n")
elif cmd == 'capture':
    D, out, mode = sys.argv[2], sys.argv[3], sys.argv[4]
    js = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'capture.js')
    subprocess.run(['node', js, os.path.abspath(os.path.join(D, '10k.htm')), os.path.abspath(out), mode] + sys.argv[5:], check=True)
