from maq import *
im=page('../sources/larousse1909_titre.jpg',60,375,2500)
for z in((440,330,1500,500),(230,580,1720,680),(600,740,1400,1078)):im=efface(im,*z)
im=np.clip(im*np.array([1.0,1.04,1.06]),0,1);im=lumiere(im,.2)
im=etiquette(im,[("NÉ À ABIDJAN",232,196)],(238,52,28),(255,252,244),850,822,1340,350,1.5)
im=etiquette(im,[("S’ENJAILLER",372,180)],(255,250,236),(14,27,62),945,468,1780,376,2.3)
fin(im,'C12_miniature.jpg')
