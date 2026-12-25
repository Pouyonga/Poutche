from pdfcap import cap,mots
def t(*a,**k):
    try: cap(*a,**k)
    except Exception as e: print('ECHEC',a[2],type(e).__name__)
D,U,S,C='sec/d21.pdf','sec/urd.pdf','sec/vp.pdf','sec/ca21.pdf'
def pg(f,s,a=1,n=300):
    for i in range(a,n):
        if s in ' '.join(x[4] for x in mots(f,i)[2]): return i
    print('introuvable',s)
import subprocess
t(D,1,'d_une','Décision',page=True)
t(D,134,'d_internet','J’aimerais pratiquer les prix Internet que pratiquent les pure player Internet mais tous les fabricants m’en empêchent.',40,30,cx=(.385,.93))
t(D,134,'d_marges','Je souhaiterais baisser mes marges pour éviter de perdre de ventes.',52,18,cx=(.385,.93))
t(D,134,'d_page','baisser mes marges pour éviter de perdre de ventes.',page=True)
t(D,74,'d_coef','l’optique il est d’environ 2.5.',55,60,cx=(.452,.93))
t(D,74,'d_coef2','fortement conseillés par les fabricants.',55,60,cx=(.452,.93))
t(D,115,'d_police','véritable police des prix.',118,12,cx=(.385,.93))
t(D,109,'d_90','permettraient d’être livrés pour Ray Ban (autour de 90 € minimum',60,50,cx=(.385,.93))
t(D,138,'d_comptes','les comptes chanel des magasins suivants sont bloqués',70,75)
t(D,138,'d_2x1','750898 OC CHAMPS ELYSEES pour devis 2X1',70,60)
p=pg(D,'vingt distributeurs ont déclaré',130);print(p)
t(D,p,'d_vingt','319. Enfin, si vingt distributeurs ont déclaré',30,90)
t(U,1,'d_urd','2025',page=True)
t(U,58,'d_redev','Groupe est tenu de payer une redevance allant de 6 % à 13 % et',50,50,cx=(.05,.505))
t(U,58,'d_licence','Marques sous licence. Les lignes de créateurs sont produites et',20,70,cx=(.05,.505))
t(U,12,'d_marques','portefeuille de marques inégalé, comprenant Ray-Ban, Oakley,',45,110,cx=(.5,.945))
t(U,12,'d_luxe','sous licence, notamment Giorgio Armani, Brooks Brothers,',60,75,cx=(.5,.945))
t(U,16,'d_go','Générale d’Optique',90,90)
t(U,135,'d_brute','60,6 %',75,75,cx=(.08,.93))
t(U,104,'d_appel','confirmée par la Cour d’appel de Paris le 12 décembre 2024.',70,30,cx=(.05,.505))
t(U,104,'d_cass','Le Groupe s’est pourvu en Cour de cassation le 13 janvier 2025',50,60,cx=(.05,.505))
t(S,1,'d_sante','2025',page=True)
t(S,153,'d_69','69 % de ces dépenses et les ménages 26 %.',75,45)
t(S,155,'d_28','28,1',130,60)
t(S,153,'d_58','100 % santé (panier A) continue d’augmenter, tout en restant minoritaire (5,8 %).',70,40)
t(S,pg(S,'dont prix (en %)',150,158),'d_prix','dont prix (en %)',150,40)
F='sec/fas.pdf'
t(F,pg(F,'panacher',1,12),'d_mix','Il est possible de panacher les types de produits :',60,60,cx=(.5,1))
