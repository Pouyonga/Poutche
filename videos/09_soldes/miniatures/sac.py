# Sac « soldes » détouré au polygone (bords nets) pour la miniature A. usage : python3 sac.py <4.jpg>
import sys
from PIL import Image,ImageDraw,ImageFilter
im=Image.open(sys.argv[1]).convert('RGB'); z=3; im=im.resize((im.width*z,im.height*z),Image.LANCZOS).filter(ImageFilter.UnsharpMask(4,90,2)); im.save('src_sac.jpg',quality=95); print(im.size)
