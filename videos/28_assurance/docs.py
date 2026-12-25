from pdfcap import cap,mots
import sys
def t(*a,**k):
    try: cap(*a,**k)
    except StopIteration: print('ECHEC',a[2])
M,N,I,V='sec/med24.pdf','sec/ni.pdf','sec/ipid.pdf','sec/cavp.pdf'
pg=lambda f,s:next(i for i in range(1,140) if s in ' '.join(x[4] for x in mots(f,i)[2]))
a=pg(M,'constitue principalement une');b=pg(M,'taux de commissionnement dépasse');c=pg(M,'constaté que ce dernier était vide')
print(a,b,c)
t(M,b,'d_preuve','source de revenus pour la chaîne de distribution et ne présente qu’un intérêt marginal pour le client.',30,60)
t(M,b,'d_page','source de revenus pour la chaîne de distribution et ne présente qu’un intérêt marginal pour le client.',page=True)
t(M,b,'d_75','De même lorsque le taux de commissionnement dépasse 75 %',50,40)
t(M,a,'d_debut','« Il arrive que le produit constitue principalement une',60,20)
t(M,1,'d_une','RAPPORT',page=True)
t(M,c,'d_vide','il a été constaté que ce dernier était vide.',70,40)
t(M,a,'d_liq','mis en liquidation judiciaire par le tribunal de commerce de Paris le 24 avril 2024',26,26)
t(N,pg(N,'Aucune franchise'),'d_franchise','Aucune franchise à payer !',40,30)
t(I,1,'d_perte','La perte (y compris celle faisant suite à un évènement de',60,60)
t(I,1,'d_ipid','Assurance Mobile Plus',page=True)
t(I,1,'d_visible','Le vol de l’appareil garanti laissé visible dans un endroit',50,50)
t(I,2,'d_30','vous pouvez renoncer dans les 30 jours calendaires suivant la',40,50)
t(I,2,'d_resil','à tout moment au-delà de votre 1ère année d’engagement.',40,40)
t(V,pg(V,'4.2 Garantie Shopping'),'d_visa','Vol avec Agression sur votre personne.',110,20)
