import json,sys
r,f=sys.argv[1:3]
d=json.load(open(f));d=d.get('result',d);K=json.load(open(f'cle_{r}.json'))
for v,L in d['par'].items():
    n=K[v].index('version');m=[a['note_'+'AB'[n]] for a in L];o=[a['note_'+'AB'[1-n]] for a in L]
    print(f"\n## {v} version {sum(m)/len(m):.2f} (min {min(m)}, max {max(m)}) ancienne {sum(o)/len(o):.2f} choisie {sum(a['choix']=='AB'[n] for a in L)}/{len(L)}")
    if len(sys.argv)>3:
        for a in L: print('-',a['jure'],a['choix'],'|',a['defaut_principal'][:170],'>>',a['correction'][:190])
