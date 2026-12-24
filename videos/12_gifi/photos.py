# Recadre l'enseigne Action (à relancer quand les originaux Wikimedia pleine taille remplacent les aperçus)
from PIL import Image
q=Image.open('assets/ph_action_leipzig.jpg').convert('RGB'); w=q.width; x0,l=.03*w,.86*w
c=q.crop((round(x0),0,round(x0+l),round(l*9/16))); c=c.resize((2496,1404),Image.LANCZOS); c.save('assets/ph_action_enseigne.jpg',quality=88)
