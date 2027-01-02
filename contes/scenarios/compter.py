# Compte les signes dits (indications entre crochets comprises) de chaque scénario. Usage : python3 compter.py [fichier.md ...]
import re,sys,glob,collections
def lire(f):
    s=open(f,encoding='utf-8').read()
    if f.endswith('.md'):
        m=re.search(r"```python\n(.*?)```",s,re.S)
        if not m:return None
        s=m.group(1)
    e={};exec(s.split("if __name__")[0],e);return e['TXT']
for f in (sys.argv[1:] or sorted(glob.glob('*.md'))):
    T=lire(f)
    if not T:continue
    c=collections.Counter()
    for _,sc in T:
        for q,t,_s in sc:c[q]+=len(t)
    n=sum(c.values());sil=sum(r[2] for _,sc in T for r in sc)
    ok='OK' if 7000<=n<=7800 else ('court' if n<7000 else 'TROP LONG')
    if 'bande_annonce' in f:ok='bande-annonce, 35 s visées'
    print(f"{f}: {n} signes ({ok}), {len(T)} scènes, {len(c)} voix, conteur {100*c.get('CONTEUR',0)//n} %, ~{(n/13.5+sil)/60:.1f} min, crédits ~{n//2}")
    print('   ',dict(c))
