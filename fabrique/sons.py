# Bruitages sobres, calés sur l'image, posés automatiquement à partir de scenes.json.
# Règle du créateur (retour sur Vinted, 27 sons par minute) : un bruitage souligne un moment fort, jamais chaque apparition.
#   "impact": true sur une scène, chute finale -> impact        compteur, stats, barres -> un seul « ching » par élément
#   passage entouré dans un document -> coup de marqueur         texte, étapes, bandeau, changement de plan -> silence
# Au plus un son toutes les ECART secondes (le plus important gagne) et niveau réduit de BAISSE dB.
# Réglages dans scenes.json : "bruitages": false (tout couper), "volume_bruitages": 0.8 ; sur un élément : "son": "pop" / "aucun".
import os, subprocess, numpy as np
from temps import resolve
DOSSIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sons')
GAIN = dict(whoosh=-13, impact=-9, ching=-13, pop=-14, tick=-18, scratch=-15, riser=-14, typewriter=-17, notif=-14)   # dB, crête
ECART, BAISSE = 6.0, 5
PRIO = dict(impact=5, ching=4, riser=4, typewriter=3, scratch=3, notif=3, whoosh=2, pop=1, tick=0)
def evenements(spec, tim):
    R = lambda r: resolve(r, tim); ev = []
    for i, sc in enumerate(spec['scenes']):
        if sc.get('impact') and i: ev.append(('impact', R(sc['start'])))
        if 'entourer' in sc: ev.append(('scratch', R(sc['entourer'])))   # coup de marqueur
        for e in sc.get('elements', []):
            k = e['type']; son = e.get('son')
            if son == 'aucun': continue
            if son: ev.append((son, R(e['at'])))
            elif k in ('stats', 'barres'): ev.append(('ching', R(e['items'][-1]['at']) + 1.0))
            elif k == 'compteur': ev.append(('ching', R(e['at']) + 1.2))
            elif k == 'final': ev.append(('impact', R(e['at_fin'])))
    garde = []
    for n, t in sorted(ev, key=lambda x: (-PRIO[x[0]], x[1])):
        if all(abs(t - u) >= ECART for _, u in garde): garde.append((n, max(0, t)))
    return sorted(garde, key=lambda x: x[1])
def piste(spec, tim, N, SR):
    out = np.zeros((N, 2))
    if spec.get('bruitages') is False: return out
    S = {}
    for n in GAIN:
        raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', os.path.join(DOSSIER, n + '.mp3'), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
        x = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(float); w = np.abs(x).max(1)
        x = x[np.argmax(w > .03 * w.max()):]; S[n] = x / np.abs(x).max() * 10 ** ((GAIN[n] - BAISSE) / 20)   # sans silence au début : calé à l'image
    S['tick'] = S['tick'][:int(.08 * SR)] * np.linspace(1, 0, int(.08 * SR))[:, None]
    ev = evenements(spec, tim)
    for n, t in ev:
        i = int(t * SR); j = min(N, i + len(S[n]))
        if j > i: out[i:j] += S[n][:j - i]
    print('bruitages :', {n: sum(1 for m, _ in ev if m == n) for n in GAIN})
    return out * spec.get('volume_bruitages', 1.0)
