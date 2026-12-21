# Contrôle du montage AVANT le rendu : répétitions, preuves à l'écran, bruitages.
# usage : python3 controle.py <dossier_video>    (code de sortie 1 si une règle n'est pas respectée)
# Pour suivre un même sujet filmé sous plusieurs angles (façade, logo…), mettre "sujet": "siege" sur les scènes.
import sys, os, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from temps import resolve; import sons
D = sys.argv[1]; SC = json.load(open(os.path.join(D, 'scenes.json'))); TIM = json.load(open(os.path.join(D, 'timings.json')))
MAX_PART, MIN_PREUVES, MAX_SONS, MIN_ANALYSES = 8, 20, 8, 4
S = SC['scenes']; DUR = TIM[-1]['end']; st = [resolve(s['start'], TIM) for s in S] + [DUR]
duree = collections.Counter(); passages = collections.Counter(); limite = {}; preuves = analyses = 0
for s, a, b in zip(S, st, st[1:]):
    typ = s.get('type', 'photo')
    if typ == 'doc': preuves += b - a
    if typ in ('photo', 'video'):   # les fonds floutés derrière un document ou un graphique ne comptent pas : on ne les reconnaît pas
        k = s.get('sujet') or s['src']; duree[k] += b - a; passages[k] += 1; limite[k] = 3 if typ == 'video' else 2   # une vidéo peut revenir une fois de plus, à un autre moment du clip
    analyses += any(e['type'] in ('tableau', 'courbe', 'repartition', 'barres', 'stats', 'etapes') for e in s.get('elements', []))
ko = []
for k, d in duree.most_common():
    if passages[k] > limite[k] or d / DUR * 100 > MAX_PART: ko.append(f"trop vu : {k} ({passages[k]} passages, {d:.0f} s, {d / DUR * 100:.0f} %) ; maximum {limite[k]} passages et {MAX_PART} %")
if preuves / DUR * 100 < MIN_PREUVES: ko.append(f'preuves à l’écran : {preuves / DUR * 100:.0f} % du temps ; minimum {MIN_PREUVES} %')
if analyses < MIN_ANALYSES: ko.append(f'tableaux et graphiques : {analyses} ; minimum {MIN_ANALYSES}')
ev = sons.evenements(SC, TIM); spm = len(ev) / DUR * 60
if spm > MAX_SONS: ko.append(f'bruitages : {spm:.1f} par minute ; maximum {MAX_SONS}')
print(f'{DUR:.0f} s, {len(S)} plans, {len(duree)} photos et vidéos différentes, preuves {preuves / DUR * 100:.0f} %, analyses {analyses}, bruitages {spm:.1f}/min')
print('\n'.join('✗ ' + x for x in ko) or '✓ tout est bon'); sys.exit(bool(ko))
