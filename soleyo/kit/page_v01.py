import json,hashlib,re
f='/root/.claude/projects/-home-user-Poutche/35c54474-505a-546b-b5f8-745e8b893880.jsonl'
def walk(o):
    if isinstance(o,str):
        if len(o)>14000 and '<untrusted-document-' in o and 'const VIDEOS=JSON' in o and '<!doctype html>' in o and 'chainedata' in o: yield o
    elif isinstance(o,dict):
        for v in o.values(): yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
b=None
for l in open(f):
    if 'chainedata' in l:
        for o in walk(json.loads(l)): b=b or o
a=b.index('<!doctype html>'); h=b[a:b.index('</untrusted-document',a)]
d=h.encode(); print(len(d),hashlib.sha256(d).hexdigest()[:12])
def rep(o,n):
    global h
    assert h.count(o)==1,(h.count(o),o[:60]); h=h.replace(o,n)
v=json.load(open('S01_always/kit.json')); v['taille']='TAILLE'; v['parts']='PARTS'
import glob,os
P=sorted(glob.glob('kit/p/V01_part*.mp4')); v['parts']=[p[4:] for p in P]; v['taille']=f"{round(sum(map(os.path.getsize,P))/1e6)} Mo"
i=h.index('<script id="data"'); j=h.index('</script>',i); k=h.index('>',i)+1
L=json.loads(h[k:j]); L=[x for x in L if x['id']!='V01']+[v]; h=h[:k]+json.dumps(L,ensure_ascii=False).replace('</','<\\/')+h[j:]
i=h.index('<script id="chainedata"'); j=h.index('</script>',i); k=h.index('>',i)+1
C={"quand":"Nouvelle direction, à partir du 30 décembre 2026",
"description":"Vous connaissez la chanson. Pas ce qu'elle cache.\n\nSOLEYO raconte les histoires vraies derrière la musique : ce que cachent les tubes que tout le monde chante, le destin des artistes, les grands scandales, les télé-crochets et les performances entrées dans l'histoire. En français, avec les documents et les articles montrés à l'écran.\n\n🎧 Deux nouvelles vidéos par semaine, le mercredi et le dimanche à 19h.\n💬 Une chanson ou un artiste dont vous voulez connaître l'histoire ? Dites-le en commentaire.",
"playlists":"L'histoire vraie de…\nLe destin des artistes\nLes scandales de la musique",
"todo":"1. Remplacer la description de la chaîne par celle-ci (YouTube Studio → Personnalisation).\n2. Créer les playlists.\n3. Programmer la vidéo V01 le mercredi 30 décembre 2026 à 19h00, avec sa miniature.\n4. Épingler le commentaire dès la mise en ligne.\n\nLes reprises déjà en ligne restent publiques. On en reparle avant la demande de monétisation."}
h=h[:k]+json.dumps(C,ensure_ascii=False)+h[j:]
rep("<h3>2 · Les miniatures (« Tester et comparer »)</h3>","<h3>${v.miniB?'2 · Les miniatures (« Tester et comparer »)':'2 · La miniature'}</h3>")
rep('>Télécharger la miniature A</button>',">Télécharger la miniature${v.miniB?' A':''}</button>")
i=h.index('<figure><img src="${v.miniB}"'); j=h.index('</figure>',i)+9; h=h[:i]+'${v.miniB?`'+h[i:j]+"`:''}"+h[j:]
rep("Télécharger la miniature B</button></figure>`:''}</div>","Télécharger la miniature B</button></figure>`:''}</div>${v.note?`<p class=\"status\">${esc(v.note)}</p>`:''}")
rep("<h3>3 · Titres à tester</h3>${v.titres.map((t,j)=>field('Titre '+(j+1)+(j?'':' (titre principal)')","<h3>${v.titres.length>1?'3 · Titres à tester':'3 · Le titre'}</h3>${v.titres.map((t,j)=>field(v.titres.length<2?'Titre':'Titre '+(j+1)+(j?'':' (titre principal)')")
rep("renomme-le en","renommez-le en"); rep("<h3>3 · Avant la pilote</h3>","<h3>3 · À faire</h3>"); rep("La nouvelle identité de SOLEYO","SOLEYO, documentaires sur la musique")
rep("<title>Kit SOLEYO</title>",'<title>Kit SOLEYO</title>\n<meta name="claude:search" content="Kit de publication de la chaîne YouTube SOLEYO, documentaires sur la musique. Une fiche par vidéo : vidéo, miniature et sous-titres à télécharger, titre, description, tags et commentaire à copier, date et playlist.">')
open('kit/index.html','w').write(h); print(len(h),v['taille'],v['parts'])
