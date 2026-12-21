# Dark documentary bed: detuned pads, sub pulse, sparse piano, soft impacts. Then mix with voice.
import numpy as np, soundfile as sf, json, subprocess
from scipy import signal
SR=44100; v,_=sf.read('voice.wav',dtype='float32'); N=len(v); DUR=N/SR
rng=np.random.default_rng(3); tt=np.arange(N)/SR
def lp(x,f,o=2): return signal.sosfilt(signal.butter(o,f,'low',fs=SR,output='sos'),x,axis=0)
def hp(x,f,o=2): return signal.sosfilt(signal.butter(o,f,'high',fs=SR,output='sos'),x,axis=0)
def mtof(m): return 440*2**((m-69)/12)
TIM=json.load(open('timings.json'))
# chord changes on sentence starts: Dm, Bb, F, C, Gm, A ...
CH=[[50,57,62,65],[46,53,58,62],[50,57,62,65],[41,48,53,57],[43,50,55,58],[46,53,58,62],[38,45,50,53],[45,52,57,61],[50,57,62,65]]
starts=[0.0]+[s['start']-0.3 for s in TIM[1:]]+[DUR]
pad=np.zeros((N,2))
for k,ch in enumerate(CH):
    a=int(starts[k]*SR); b=min(N,int((starts[k+1]+1.5)*SR)); n=b-a; t=np.arange(n)/SR
    env=np.minimum(1,t/1.2)*np.minimum(1,(n/SR-t)/1.5).clip(0)
    for m in ch:
        for det,pan in [(-0.08,0.2),(0.08,0.8)]:
            f=mtof(m)*2**(det/12); ph=rng.uniform(0,6.28)
            saw=sum(np.sin(2*np.pi*f*h*t+ph*h)/h for h in range(1,7))
            pad[a:b,0]+=saw*env*(1-pan)*0.05; pad[a:b,1]+=saw*env*pan*0.05
pad=lp(pad,900,3)
# slow filter breathing
pad*= (0.8+0.2*np.sin(2*np.pi*tt/7))[:,None]
# sub pulse (heartbeat) from 0 to end, 70 bpm, quieter during the 50s section
pulse=np.zeros(N); beat=60/70
for bt in np.arange(0.6,DUR-2,beat):
    i=int(bt*SR); n=int(0.5*SR); t=np.arange(n)/SR
    f=48*np.exp(-t*6)+38; s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7)
    j=min(N,i+n); pulse[i:j]+=s[:j-i]*0.35
# sparse piano notes (D minor), additive with decay
piano=np.zeros(N)
notes=[74,72,69,77,76,74,69,72]
for q,bt in enumerate(np.arange(2.0,DUR-3,beat*4)):
    m=notes[q%len(notes)]; i=int(bt*SR); n=int(3*SR); t=np.arange(n)/SR; f=mtof(m)
    s=sum(np.sin(2*np.pi*f*h*t)*np.exp(-t*(1.2+h*0.9))/h**1.3 for h in range(1,6))
    j=min(N,i+n); piano[i:j]+=s[:j-i]*0.09
# reverb on piano
ir=rng.standard_normal(int(2.5*SR))*np.exp(-np.arange(int(2.5*SR))/SR*2.2); ir=lp(ir,4000); ir/=np.sqrt((ir**2).sum())
pw=signal.fftconvolve(piano,ir)[:N]*1.5
# impacts at key moments (scene changes)
imp=np.zeros(N)
for s in [TIM[1]['start']-0.4, TIM[2]['start']-0.4, TIM[6]['start']-0.4, TIM[7]['start']-0.4, TIM[8]['start']-0.4]:
    i=int(s*SR); n=int(2*SR); t=np.arange(n)/SR
    boom=np.sin(2*np.pi*(55*np.exp(-t*3)+30)*t)*np.exp(-t*2.5)
    air=lp(rng.standard_normal(n),2500)*np.exp(-t*4)*0.15
    j=min(N,i+n); imp[i:j]+=(boom*0.5+air)[:j-i]
mus=pad+np.stack([pulse+piano*0.6+pw*0.5+imp]*2,1)
mus[:,0]+=piano*0.2; mus[:,1]+=pw*0.2
# fades
fi=np.minimum(1,tt/1.0); fo=np.clip((DUR-tt)/2.5,0,1); mus*= (fi*fo)[:,None]
mus=hp(mus,30)
mus/=np.abs(mus).max()
# ducking under voice
envv=np.convolve(np.abs(v),np.ones(int(.08*SR))/(.08*SR),'same'); envv=lp(envv,4)
duck=1-0.45*np.clip(envv/0.05,0,1)
mix=mus*0.28*duck[:,None]+np.stack([v,v],1)*1.0
sf.write('music_only.wav',(mus*0.5).astype(np.float32),SR)
sf.write('mix_pre.wav',mix.astype(np.float32),SR)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','mix_pre.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','mix.wav'],check=True)
print('ok',DUR)
