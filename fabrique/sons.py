# Bruitages synchronisés avec l'image : posés automatiquement à partir de scenes.json (rien à écrire à la main).
#   changement de scène -> whoosh (ou montée + impact si "impact": true)    texte, étape, bandeau -> pop
#   gros mot (black, >= 90 px), chute finale -> impact                       compteur, stats, barres -> tic-tac puis « ching »
#   passage entouré dans un document -> coup de marqueur                     notification -> "son": "notif"
# Réglages dans scenes.json : "bruitages": false (tout couper), "volume_bruitages": 0.8 ; sur un élément : "son": "pop" / "aucun".
import os, subprocess, numpy as np
from temps import resolve
DOSSIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sons')
GAIN = dict(whoosh=-13, impact=-9, ching=-13, pop=-14, tick=-18, scratch=-15, riser=-14, typewriter=-17, notif=-14)   # dB, crête
PRIO = dict(impact=5, ching=4, riser=4, typewriter=3, scratch=3, notif=3, whoosh=2, pop=1, tick=0)
def evenements(spec, tim):
    R = lambda r: resolve(r, tim); ev = []
    for i, sc in enumerate(spec['scenes']):
        a = R(sc['start'])
        if sc.get('impact') and i: ev += [('riser', a - 1.9), ('impact', a)]
        elif i: ev.append(('whoosh', a - .2))
        if 'entourer' in sc: ev.append(('scratch', R(sc['entourer'])))   # coup de marqueur
        for e in sc.get('elements', []):
            k = e['type']; son = e.get('son')
            if son == 'aucun' or k in ('source', 'tag', 'soustitres'): continue
            if son: ev.append((son, R(e['at']))); continue
            if k == 'texte':
                if e.get('weight') == 'kicker': continue   # petits titres : silencieux
                ev.append(('impact' if e.get('weight') == 'black' and e.get('size', 60) >= 90 else 'pop', R(e['at'])))
            elif k in ('etapes', 'stats', 'barres'):
                for it in e['items']:
                    t = R(it['at'])
                    if k == 'etapes': ev.append(('pop', t))
                    else: ev += [('tick', t + .1 * j) for j in range(9)] + [('ching', t + 1.0)]
            elif k == 'compteur': ev += [('tick', R(e['at']) + .1 * j) for j in range(11)] + [('ching', R(e['at']) + 1.2)]
            elif k == 'final': ev += [('riser', R(e['at_fin']) - 1.9), ('impact', R(e['at_fin']))]
            else: ev.append(('pop', R(e['at'])))
    # jamais deux sons collés : à moins de 0,3 s, on garde le plus important (le tic-tac et la montée passent dessous)
    garde = []
    for n, t in sorted(ev, key=lambda x: -PRIO[x[0]]):
        if n in ('tick', 'riser') or all(abs(t - u) >= (1. if m == n == 'impact' else .3) for m, u in garde if m not in ('tick', 'riser')): garde.append((n, max(0, t)))
    return sorted(garde, key=lambda x: x[1])
def piste(spec, tim, N, SR):
    out = np.zeros((N, 2))
    if spec.get('bruitages') is False: return out
    S = {}
    for n in GAIN:
        raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', os.path.join(DOSSIER, n + '.mp3'), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
        x = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(float); w = np.abs(x).max(1)
        x = x[np.argmax(w > .03 * w.max()):]; S[n] = x / np.abs(x).max() * 10 ** (GAIN[n] / 20)   # sans silence au début : calé à l'image
    S['tick'] = S['tick'][:int(.08 * SR)] * np.linspace(1, 0, int(.08 * SR))[:, None]
    ev = evenements(spec, tim)
    for n, t in ev:
        i = int(t * SR); j = min(N, i + len(S[n]))
        if j > i: out[i:j] += S[n][:j - i]
    print('bruitages :', {n: sum(1 for m, _ in ev if m == n) for n in GAIN})
    return out * spec.get('volume_bruitages', 1.0)
