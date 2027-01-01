# mixe voix + musique discrète + quelques bruitages -> mix.wav
import subprocess,numpy as np,soundfile as sf
SR=44100;F='../../fabrique/'
def L(f): 
    x=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(x,np.float32).reshape(-1,2).astype(float)
v=L('voice.wav');DUR=393.4;N=int(DUR*SR);v=np.vstack([v,np.zeros((N,2))])[:N]
v*=.17/np.sqrt((v[np.abs(v).max(1)>.02]**2).mean())
# musique : les morceaux s'enchaînent avec un fondu de 3 s
m=np.zeros((N+100*SR,2));X=3*SR;p=0
for k in [1,2,3,1,2]:
    x=L(F+f'musiques/conclusion_{k}.mp3');x*=.01182/np.sqrt((x**2).mean());r=np.linspace(0,1,X)[:,None];x[:X]*=r;x[-X:]*=r[::-1]
    if p<N: m[p:p+len(x)]+=x
    p+=len(x)-X
m=m[:N];m[-3*SR:]*=np.linspace(1,0,3*SR)[:,None]
y=v+m
ev=[('pop',.1,.1),('impact',24.3,.25),('whoosh',37,.09),('whoosh',64,.07),('ching',75.1,.11),('impact',90.3,.2),('ching',110.5,.1),('ching',156.1,.11),('pop',167,.1),('ching',202.9,.11),('scratch',220.4,.1),('whoosh',18,.06),('scratch',235.8,.1),('scratch',244.5,.1),('ching',273.8,.11),('whoosh',287.5,.09),('ching',343.4,.11),('whoosh',370.1,.09),('impact',372.9,.25)]
for n,t,g in ev:
    x=L(F+f'sons/{n}.mp3');w=np.abs(x).max(1);x=x[np.argmax(w>.03*w.max()):];x=x/np.abs(x).max()*g;i=int(t*SR);j=min(N,i+len(x));y[i:j]+=x[:j-i]
y=np.tanh(y*1.05)/1.05
sf.write('mix.wav',y*min(1,.89/np.abs(y).max()),SR)
