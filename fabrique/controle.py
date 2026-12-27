# Contrôle du montage AVANT le rendu : répétitions, preuves à l'écran, bruitages.
# Un graphique dessiné dans une animation (clip a_*.mp4) n'est pas visible d'ici : le plan le déclare avec "analyse": true.
# usage : python3 controle.py <dossier_video>    (code de sortie 1 si une règle n'est pas respectée)
# Pour suivre un même sujet filmé sous plusieurs angles (façade, logo…), mettre "sujet": "siege" sur les scènes.
import sys, os, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from temps import resolve; import sons
D = sys.argv[1]; SC = json.load(open(os.path.join(D, 'scenes.json'))); TIM = json.load(open(os.path.join(D, 'timings.json')))
MAX_PART, MIN_PREUVES, MAX_SONS, MIN_ANALYSES = 8, 20, 8, 4
S = SC['scenes']; DUR = TIM[-1]['end']; st = [resolve(s['start'], TIM) for s in S] + [DUR + 1]
duree = collections.Counter(); passages = collections.Counter(); limite = {}; preuves = analyses = 0
for s, a, b in zip(S, st, st[1:]):
    typ = s.get('type', 'photo')
    if typ == 'doc': preuves += b - a
    if typ in ('photo', 'video'):   # les fonds floutés derrière un document ou un graphique ne comptent pas : on ne les reconnaît pas
        k = s.get('sujet') or s['src']; duree[k] += b - a; passages[k] += 1; limite[k] = 3 if typ == 'video' else 2   # une vidéo peut revenir une fois de plus, à un autre moment du clip
    analyses += bool(s.get('analyse')) or any(e['type'] in ('tableau', 'courbe', 'repartition', 'barres', 'stats', 'etapes') for e in s.get('elements', []))
ko = []
# repères de temps : chaque élément doit tomber dans son plan, et « sN/w:mot » dans la phrase N
def refs(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ('at', 'out', 'at_fin', 'dim_at', 'entourer', 'monter') : yield k, v
            else: yield from refs(v)
    elif isinstance(o, list):
        for v in o: yield from refs(v)
err = []
def fichiers(o):
    if isinstance(o, dict):
        for v in o.values(): yield from fichiers(v)
    elif isinstance(o, list):
        for v in o: yield from fichiers(v)
    elif isinstance(o, str) and o.startswith('assets/'): yield o
for f in sorted(set(fichiers(S))):
    if not os.path.exists(os.path.join(D, f)): err.append(f'fichier manquant : {f}')   # sinon le montage tourne sans fin
for i, (s, a, b) in enumerate(zip(S, st, st[1:])):
    if b <= a: err.append(f'plan {i} ({s["start"]}) : durée négative')
    for k, r in refs(s):
        try: t = resolve(r, TIM)
        except (KeyError, IndexError): err.append(f'plan {i} ({s["start"]}) : repère introuvable {r}'); continue
        if not a - .3 <= t <= b: err.append(f'plan {i} ({s["start"]}) : {k} {r} = {t:.1f} s, hors du plan ({a:.1f} à {b:.1f})')
# preuves de presse : seulement de vraies captures de site ; l'ancienne version de capture_web.js réécrivait l'article (json avec url, sans vraie_capture)
for f in sorted({s['src'] for s in S if s.get('type') == 'doc'}):
    j = os.path.join(D, f[:-4] + '.json')
    if os.path.exists(j):
        m = json.load(open(j))
        if m.get('url') and not m.get('vraie_capture'): ko.append(f'article réécrit : {f} ; refaire la capture du vrai site')
if err: print('\n'.join('✗ ' + x for x in err)); sys.exit(1)
for k, d in duree.most_common():
    if passages[k] > limite[k] or d / DUR * 100 > MAX_PART: ko.append(f"trop vu : {k} ({passages[k]} passages, {d:.0f} s, {d / DUR * 100:.0f} %) ; maximum {limite[k]} passages et {MAX_PART} %")
if preuves / DUR * 100 < MIN_PREUVES: ko.append(f'preuves à l’écran : {preuves / DUR * 100:.0f} % du temps ; minimum {MIN_PREUVES} %')
if analyses < MIN_ANALYSES: ko.append(f'tableaux et graphiques : {analyses} ; minimum {MIN_ANALYSES}')
ev = sons.evenements(SC, TIM); spm = len(ev) / DUR * 60
if spm > MAX_SONS: ko.append(f'bruitages : {spm:.1f} par minute ; maximum {MAX_SONS}')
print(f'{DUR:.0f} s, {len(S)} plans, {len(duree)} photos et vidéos différentes, preuves {preuves / DUR * 100:.0f} %, analyses {analyses}, bruitages {spm:.1f}/min')
print('\n'.join('✗ ' + x for x in ko) or '✓ tout est bon'); sys.exit(bool(ko))
