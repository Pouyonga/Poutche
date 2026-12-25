# Détoure une personne ou un objet : photo -> PNG transparent. usage : python3 detourer.py <photo> <sortie.png> [x0,y0,x1,y1 en fractions]
# Modèle IS-Net (licence Apache 2.0, projet rembg), téléchargé une fois dans ~/.cache/detourer.
import sys,os,subprocess,numpy as np,onnxruntime as ort
from PIL import Image
M=os.path.expanduser('~/.cache/detourer/isnet.onnx')
if not os.path.exists(M):
    os.makedirs(os.path.dirname(M),exist_ok=True)
    subprocess.run(['curl','-sSfL','-m','300','-o',M,'https://github.com/danielgatis/rembg/releases/download/v0.0.0/isnet-general-use.onnx'],check=True)
im=Image.open(sys.argv[1]).convert('RGB')
if len(sys.argv)>3: a,b,c,d=map(float,sys.argv[3].split(','));im=im.crop((int(a*im.width),int(b*im.height),int(c*im.width),int(d*im.height)))
im.thumbnail((2000,2000),Image.LANCZOS)
x=np.asarray(im.resize((1024,1024),Image.LANCZOS)).astype('f4');x=(x/x.max()-.5).transpose(2,0,1)[None]
o=ort.SessionOptions();o.intra_op_num_threads=2;s=ort.InferenceSession(M,o)
m=s.run(None,{s.get_inputs()[0].name:x})[0][0,0];m=(m-m.min())/(m.max()-m.min());m=np.clip((m-.15)/.7,0,1)
im.putalpha(Image.fromarray((m*255).astype('u1')).resize(im.size,Image.LANCZOS));im=im.crop(im.getchannel('A').point(lambda v:255*(v>20)).getbbox());im.save(sys.argv[2]);print(sys.argv[2],im.size)
