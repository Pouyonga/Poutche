import json,random,math,statistics as S
random.seed(7)
V=json.load(open('/home/user/Poutche/curioscope/cabinet/tour3/releves/tests_vues_2025.json'))
med=S.median(V);g=lambda x:S.mean(map(math.log,x))
N=8000
print('A. vraie formule x3 (ou x10) parmi K; choisie = meilleure moyenne géom.')
for K,n in((12,1),(6,2),(4,3),(3,4),(4,8),(4,15)):
  o=[]
  for m in(1,3,10):
    hit=0;
    for _ in range(N):
      s=[g([random.choice(V)*(m if k==0 else 1) for _ in range(n)]) for k in range(K)]
      hit+=s[0]==max(s)
    o.append(round(100*hit/N))
  print(K,n,'hasard',round(100/K),'x1,x3,x10:',o)
print('B. contre témoin 17 videos: P(mediane formule>=3x mediane temoin)')
for n in(1,2,3,4,8):
  print(n,[round(100*sum(S.median(random.choice(V)*m for _ in range(n))>=3*S.median(random.choices(V,k=17)) for _ in range(N))/N) for m in(1,3,10)])
print('C. au moins 1 video a 1000 parmi n, formule ordinaire; 2 sur 3 a 300')
p=sum(x>=1000 for x in V)/len(V);q=sum(x>=300 for x in V)/len(V);p5=sum(x>=500 for x in V)/len(V)
print(p,q,p5,[round(100*(1-(1-p)**n)) for n in(1,3,4,12)])
for m in(1,3,10):
  q=sum(x*m>=300 for x in V)/len(V);r=3*q*q*(1-q)+q**3;p=sum(x*m>=1000 for x in V)/len(V);print(m,'q300',round(q,2),'2/3',round(r,2),'au moins une formule/4',round(1-(1-r)**4,2),'p1000',round(p,2))
# heures
acc=lambda t:t/(t+45) if t>0 else 0
def H(dates,end,m,sec=178,base=0):
  return base+sum(random.choice(V)*m*acc(end-d)*sec/3600 for d in dates)
def q(x):x=sorted(x);return [round(x[int(len(x)*f)]) for f in(.1,.5,.9)]
mar,dec=90,365
g2=lambda a,b:list(range(a,b,2))
p1=g2(2,mar);p2=g2(2,dec)            # tous les 2 jours
r=g2(2,59)+[59+round(3.5*i) for i in range(1,100) if 59+3.5*i<dec] # puis 2/sem
print(len([x for x in p2 if x<=90]),len(p2),len([x for x in r if x<=90]),len(r))
for m in(.3,1,3,10):
  for nm,pl in(('2j',p2),('2j puis 2/sem',r)):
    a=[H([d for d in pl if d<=90],90,m,base=85+20) for _ in range(4000)]
    b=[H(pl,365,m,base=146) for _ in range(4000)]
    print(m,nm,'mars',q(a),'>3000',sum(x>=3000 for x in a)/40,'dec',q(b),'>3000',sum(x>=3000 for x in b)/40,'>8000',sum(x>=8000 for x in b)/40)
print('moyenne vues',S.mean(V), 'engagees pour 3000/8000', 3000*3600/178,8000*3600/178,8000*3600/178/len(p2), 3000*3600/178/len(p2))
def wil(k,n):
  p=k/n;z=1.96;c=(p+z*z/2/n)/(1+z*z/n);h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n);return round(100*(c-h),1),round(100*(c+h),1)
for k,n in((1,65),(2,100),(6,200),(15,500),(30,1000),(20,1000),(60,1000),(60,2000)):print(k,n,wil(k,n))
