# Références de temps dans scenes.json :
#   12.5          -> secondes
#   "s3"          -> début de la phrase n°3 (voir la liste affichée par voix.py)
#   "s3:fin"      -> fin de la phrase n°3
#   "w:loyers"    -> premier mot « loyers » (sans ponctuation ni casse) ; "w:loyers#2" = 2e occurrence
#   "s3/w:loyers" -> mot « loyers » cherché à partir de la phrase 3
#   suffixe "+0.4" / "-0.3" -> décalage en secondes, ex. "s3-0.3"
import re, unicodedata
def _n(w): return re.sub(r"[^\w%]", "", unicodedata.normalize('NFC', w.lower()))
def resolve(ref, tim):
    if isinstance(ref, (int, float)): return float(ref)
    m = re.match(r"^(.*?)([+-]\d+(?:\.\d+)?)?$", ref.strip()); base, off = m.group(1), float(m.group(2) or 0)
    s0 = 0
    if '/' in base:
        a, base = base.split('/', 1); s0 = int(a[1:])
    if base.startswith('s'):
        if base.endswith(':fin'): return tim[int(base[1:-4])]['end'] + off
        return tim[int(base[1:])]['start'] + off
    if base.startswith('w:'):
        w = base[2:]; k = 1
        if '#' in w: w, k = w.split('#'); k = int(k)
        target = _n(w); c = 0
        for s in tim[s0:]:
            for st, en, word in s['words']:
                if _n(word) == target or _n(word).startswith(target) and len(target) >= 4:
                    c += 1
                    if c == k: return st + off
        raise KeyError(f"mot introuvable : {ref}")
    raise ValueError(f"référence de temps inconnue : {ref}")
