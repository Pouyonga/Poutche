# mixe voix + musique discrète + quelques bruitages -> mix.wav
import subprocess,numpy as np,soundfile as sf
SR=44100;F='../../fabrique/'
def L(f): 
    x=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(x,np.float32).reshape(-1,2).astype(float)
v=L('voice.wav');DUR=87.5;N=int(DUR*SR);v=np.vstack([v,np.zeros((N,2))])[:N]
v*=.17/np.sqrt((v[np.abs(v).max(1)>.02]**2).mean())
m=L(F+'musiques/conclusion_1.mp3');m=np.vstack([m]*(N//len(m)+1))[:N]
m*=10**(-25/20)*.35/np.sqrt((m**2).mean());m[:SR]*=np.linspace(0,1,SR)[:,None];m[-3*SR:]*=np.linspace(1,0,3*SR)[:,None]
y=v+m*.6
for n,t,g in [('pop',.4,.12),('impact',24.5,.25),('whoosh',31.3,.1),('whoosh',54.7,.08),('ching',65.2,.12),('impact',80.4,.2)]:
    x=L(F+f'sons/{n}.mp3');w=np.abs(x).max(1);x=x[np.argmax(w>.03*w.max()):];x=x/np.abs(x).max()*g;i=int(t*SR);j=min(N,i+len(x));y[i:j]+=x[:j-i]
y=np.tanh(y*1.05)/1.05
sf.write('mix.wav',y*min(1,.89/np.abs(y).max()),SR)
