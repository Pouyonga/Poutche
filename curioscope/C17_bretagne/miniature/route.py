# fond : vraie route de Tourc'h (SDEF, Panoramax, licence ouverte), floutée. python3 miniature/route.py <photo>
import sys
from PIL import Image,ImageFilter,ImageEnhance
a=Image.open(sys.argv[1]).convert('RGB').crop((0,330,800,780)).resize((1280,720)).filter(ImageFilter.GaussianBlur(7))
ImageEnhance.Color(a).enhance(1.55).save('miniature/t_route.jpg',quality=95)
