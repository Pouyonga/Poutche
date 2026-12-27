# instants d'aperçu : juste avant la fin de chaque plan -> python3 temps_plans.py [début] [fin]
import json,sys;sys.path.insert(0,'../../fabrique')
from temps import resolve
T=json.load(open('timings.json'));S=json.load(open('scenes.json'))['scenes'];s=[resolve(x['start'],T) for x in S]+[T[-1]['end']]
a,b=[int(v) for v in (sys.argv[1:] or (0,999))];print(*[f'{y-.25:.2f}' for y in s[1:]][a:b])
