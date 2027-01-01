import subprocess,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
from scipy.ndimage import maximum_filter1d,uniform_filter1d
exec(open('render.py').read().split("IMG={}")[0].replace("import json,sys","import json,sys"));src=open('render.py').read()
i=src.index("# image, start");j=src.index("YY,XX=");exec(src[i:j])
SR=44100;N=int(SR*DUR);rng=np.random.default_rng(5);t=np.arange(N)/SR
m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','music.mp3','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).T.astype(float)
while m.shape[1]<N:                                              # music shorter than the video: crossfade-loop from 8 s in
    X=int(2*SR);o=int(8*SR);r=np.linspace(0,1,X);m=np.concatenate([m[:,:-X],m[:,-X:]*(1-r)+m[:,o:o+X]*r,m[:,o+X:]],1)
m=m[:,:N];m/=np.sqrt((m**2).mean())
f=lambda x,fr,k,o=2:sosfilt(butter(o,fr,k,fs=SR,output='sos'),x)
_,v=wavfile.read('vo.wav');v=f(v/32768.,80,'high');v/=np.sqrt((v[np.abs(v)>.02]**2).mean());vb=np.zeros(N);i=int(VO*SR);vb[i:i+len(v)]=v[:N-i]
env=np.maximum(f(np.abs(vb),6,'low'),np.roll(f(np.abs(vb),6,'low'),-int(.06*SR)));sp=np.clip(env*3,0,1)
mid=np.array([f(f(c,350,'high',1),3800,'low',1) for c in m]);mus=(m-.45*mid*sp)*(1-.45*sp);g=np.ones(N);back=S[10]['t']+.05
g=np.minimum(g,np.interp(t,[S[9]['t']-.15,S[9]['t']+.35,back,back+.03],[1,0,0,1]));g*=np.clip((DUR-t)/.9,0,1);mus=mus*g*.12
fx=np.zeros((2,N))
def add(s,t0,a,pan=0):
    i=int(t0*SR);j=min(N,i+len(s))
    if j>i>=0:
        for c,q in((0,1-pan),(1,1+pan)): fx[c,i:j]+=s[:j-i]*a*q
def whoosh(t0,d=.7,a=.03,pan=0):
    n=int(d*SR);q=np.arange(n)/SR;x=rng.normal(0,1,n);add((f(x,[250,1400],'band')*(1-q/d)+f(x,[900,4200],'band')*(q/d)*.6)*np.sin(np.pi*q/d)**2,t0,a*3,pan)
def boom(t0,a=.22):
    n=int(1.3*SR);q=np.arange(n)/SR;add(np.sin(2*np.pi*(42*q+50/12*(1-np.exp(-12*q))))*np.exp(-q/.35),t0,a)
def shim(t0,a=.02,base=880):                                    # soft glass shimmer for the thread
    n=int(2.2*SR);q=np.arange(n)/SR;add(sum(np.sin(2*np.pi*base*r*q+k)*np.exp(-q/(.9-.12*k))*np.clip(q/.05,0,1)/(k+1) for k,r in enumerate((1,1.5,2,2.67,3))),t0,a,.2)
for k,s in enumerate(S[1:]): whoosh(s['t']-.38,.75,.032,.3*(-1)**k)
shim(.45);shim(T('покраснеет'),.018,988);shim(T('адреналин'),.02,1175);shim(T('дарвин'),.018,880);shim(T('доверяли'),.024,1318);shim(T('извинение'),.02,1175);shim(S[12]['t']+.1,.018,988)
boom(T('покраснел'),.14);boom(T('кнопку'),.18);boom(T('адреналин'),.2)
boom(T('доверяли'),.24);n=int(1.6*SR);q=np.arange(n)/SR;add(f(rng.normal(0,1,n),[1800,7000],'band')*np.exp(-q/.5)*np.clip(q/.15,0,1),S[9]['t']+.05,.03);boom(back,.16)
out=np.array([vb*.15+mus[c]+fx[c] for c in(0,1)])*2.0;pk=np.abs(out).max(0)
gr=np.minimum(1,.84/np.maximum(maximum_filter1d(pk,int(.008*SR)),1e-6));gr=uniform_filter1d(np.minimum(gr,np.exp(uniform_filter1d(np.log(gr),int(.05*SR)))),int(.006*SR));out=np.clip(out*gr,-.89,.89)
wavfile.write('mix.wav',SR,(out.T*32767).astype(np.int16));db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);on=sp>.6;print('voice',db(vb[on]*.15),'music',db(mus[0][on]))
