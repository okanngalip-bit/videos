import json,sys,os,math,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
W,H,FPS=1080,1920,30;VO=.15
WORDS=[]
for w in json.load(open('words.json'))['words']:
    if w['text'] in('—','-'):
        WORDS[-1]['brk']=True; continue
    w['start']+=VO;w['end']+=VO;WORDS.append(w)
cl=lambda s:s.lower().strip('.,?!:«»')
def T(s,n=0): return [w for w in WORDS if cl(w['text'])==s][n]['start']
sm=lambda t:(lambda u:u*u*(3-2*u))(min(1,max(0,t)))
ss=lambda a:np.clip(a,0,1)**2*(3-2*np.clip(a,0,1))
DUR=round(WORDS[-1]['end']+.95,2)
KEYS={'последний','оборвалась','двое','четверо','тысяча','двадцать','четыре','миллиона','войны','голод','чума','одного','нет','каждый','встретить','род','краснеете','подпишитесь'}
IW,IH=1440,2560
def load(n):
    a=cv2.imread(f'img/{n:02d}.png')[...,::-1];a=cv2.resize(a,(IW,IH),interpolation=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(a,(0,0),2.2)
    a=np.clip(a.astype(np.float32)*1.45-b.astype(np.float32)*.45,0,255)
    y=a.max(2);warm=np.clip((a[...,0]-a[...,2]*1.15)/90,0,1)*np.clip((y-178)/60,0,1)       # glowing threads, lamps, fire
    g=cv2.GaussianBlur(warm,(0,0),16);return (a/255).astype(np.float32),np.dstack([warm,g]).astype(np.float32)
IMG={}
def im(n):
    if n not in IMG: IMG[n]=load(n)
    return IMG[n]
t1=T('одного')
# image, start, camera (time, zoom, cx, cy)..., subject centre + size for the 2.5D push, transition length, particles
S=[(0,0,[(0,1.50,.70,.44),(.55,1.46,.68,.44),(2.75,1.50,.30,.26),(3.7,1.60,.30,.25)],(.82,.42,.26),0,'spark'),
   (1,T('чтобы')-.05,[(0,1.16,.5,.42),(3.2,1.02,.5,.46)],(.5,.42,.30),.6,'dust'),
   (2,T('четверо')-.05,[(0,1.05,.5,.42),(2.2,1.17,.5,.38)],(.5,.36,.34),.55,'dust'),
   (3,T('десять')-.05,[(0,1.55,.5,.70),(3.0,1.02,.5,.5),(4.3,1.0,.5,.5)],(.5,.74,.16),.6,'spark'),
   (4,T('двадцать',1)-.05,[(0,1.42,.5,.58),(1.9,1.03,.5,.5),(2.4,1.0,.5,.5)],(.5,.62,.24),.6,'spark'),
   (5,T('войны')-.05,[(0,1.04,.5,.42),(1.1,1.17,.52,.36)],(.55,.36,.3),.4,'ember'),
   (6,T('голод')-.07,[(0,1.04,.5,.42),(1.1,1.15,.5,.36)],(.45,.34,.3),.38,'snow'),
   (7,T('чума')-.07,[(0,1.03,.5,.42),(1.3,1.18,.42,.32)],(.45,.36,.28),.38,'fog'),
   (0,T('убери')-.05,[(0,1.02,.5,.48),(t1-T('убери')+.35,1.42,.36,.30),(1.6,1.44,.36,.30)],(.24,.2,.2),.5,'spark'),
   (8,t1+.42,[(0,1.44,.36,.30),(.35,1.42,.37,.31),(1.75,1.03,.5,.48),(2.4,1.0,.5,.5)],(.24,.2,.2),.45,'ash'),
   (9,T('но')-.05,[(0,1.03,.5,.44),(3.1,1.24,.5,.34)],(.5,.37,.3),.6,'ember'),
   (10,T('а',0)-.05,[(0,1.42,.72,.44),(.55,1.38,.70,.43),(1.9,1.03,.5,.42)],(.74,.45,.2),.5,'dust'),
   (11,T('откуда')-.05,[(0,1.02,.5,.44),(2.3,1.17,.56,.36)],(.64,.38,.28),.55,'spark'),
   (12,T('а',1)-.05,[(0,1.02,.5,.44),(3.3,1.20,.52,.34)],(.55,.32,.32),.55,'dust')]
S=[dict(n=a,t=b,cam=c,sub=d,tr=e,p=f) for a,b,c,d,e,f in S]
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
def cam(s,u):
    k=s['cam']
    if u<=k[0][0]: return k[0][1:]
    for a,b in zip(k,k[1:]):
        if u<=b[0]: q=(u-a[0])/(b[0]-a[0]);q=.55*sm(q)+.45*q;return [a[i]+(b[i]-a[i])*q for i in(1,2,3)]
    a,b=k[-2],k[-1];v=.35*(u-b[0]);r=max(.5,b[0]-a[0]);return [b[i]+(b[i]-a[i])*v/r for i in(1,2,3)]
def shot(s,t,kick=1.0):
    u=t-s['t'];z,cx,cy=cam(s,u);z=max(1.0,z*kick);A=im(s['n']);span=max(1.2,s['cam'][-1][0])
    cx=min(1-.5/z,max(.5/z,cx));cy=min(1-.5/z,max(.5/z,cy));sx,sy,sg=s['sub']
    px=(XX/W-.5)/z+cx;py=(YY/H-.5)/z+cy                                        # source coords 0..1
    d=np.exp(-(((px-sx)/sg)**2+((py-sy)*1.78/(sg*1.5))**2)/2)
    k=.055*(u/span-.3)*d                                                        # subject comes towards us faster than the background
    px=px-(px-sx)*k;py=py-(py-sy)*k
    mx,my=(px*IW-.5).astype(np.float32),(py*IH-.5).astype(np.float32)
    o=np.dstack([cv2.remap(A[0],mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT),cv2.remap(A[1],mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)])
    wave=.5+.5*np.sin(14*py+6*px-t*5.2);pl=.5+.5*math.sin(t*3.1)
    return np.clip(o[...,:3],0,1)+ (o[...,3]*(.10+.34*wave**4))[...,None]*np.array([1,.82,.45],np.float32)+(o[...,4]*(.16+.08*pl))[...,None]*np.array([1,.62,.22],np.float32)
rng=np.random.default_rng(3);PR=rng.random((90,6))
def spr(r):
    n=int(r*3)|1;a=cv2.getGaussianKernel(n*2+1,r);k=a@a.T;return (k/k.max()).astype(np.float32)
SP={r:spr(r) for r in(1.6,2.4,3.6,6,11)}
def parts(f,kind,t,al):
    C={'spark':(1,.78,.36),'dust':(1,.86,.62),'ember':(1,.45,.14),'snow':(.85,.92,1),'fog':(.5,.8,.45),'ash':(.62,.60,.66)}[kind];n={'spark':46,'dust':30,'ember':64,'snow':60,'fog':26,'ash':80}[kind]
    for a,b,c,d,e,g in PR[:n]:
        v={'ember':-.16,'snow':.10,'ash':-.05}.get(kind,-.025)*(.6+c);x=((a+.02*math.sin(t*(.6+d)+e*6)+(.03*t if kind in('ember','ash') else .006*t)*(.5+g))%1.06-.03)*W;y=((b+v*t)%1.06-.03)*H
        r=(1.6,2.4,3.6,6,11)[int(d*(5 if kind!='fog' else 4.99))] ;q=al*(.25+.75*abs(math.sin(t*(1+2*e)+g*6)))*(.75 if r<5 else .22)*(.6 if y>H*.72 else 1)
        k=SP[r];h=k.shape[0]//2;xi,yi=int(x),int(y)
        if xi-h<0 or yi-h<0 or xi+h+1>W or yi+h+1>H: continue
        f[yi-h:yi+h+1,xi-h:xi+h+1]+=k[...,None]*q*np.array(C,np.float32)
FP='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf';_f={}
def font(s):
    s=int(s)
    if s not in _f: f=ImageFont.truetype(FP,s);f.set_variation_by_name('ExtraBold');_f[s]=f
    return _f[s]
_d=ImageDraw.Draw(Image.new('RGB',(9,9)));G=[];c=[];cw=0
for w in WORDS:
    ww=_d.textlength(w['text'].upper()+' ',font=font(80))
    if c and(cw+ww>970 or len(c)==3): G.append(c);c=[];cw=0
    c.append(w);cw+=ww
    if w['text'][-1] in '.?!,:' or w.get('brk'): G.append(c);c=[];cw=0
if c: G.append(c)
def captions(p,t):
    for i,g in enumerate(G):
        e=min(G[i+1][0]['start'] if i+1<len(G) else 1e9,g[-1]['end']+.6)
        if g[0]['start']-.02<=t<e: break
    else: return
    d=ImageDraw.Draw(p);b=80;tx=[w['text'].upper() for w in g]
    while sum(d.textlength(x+' ',font=font(b)) for x in tx)>960: b-=3
    x=(W-sum(d.textlength(q+' ',font=font(b)) for q in tx)+d.textlength(' ',font=font(b)))/2
    for w,q in zip(g,tx):
        if w['start']-.02<=t:
            s=1+.07*max(0,1-(t-w['start'])/.1);f=font(b*s);o=(d.textlength(q,font=font(b))-d.textlength(q,font=f))/2
            d.text((x+o,1515-(s-1)*b/2),q,font=f,fill=(244,190,60) if cl(w['text']) in KEYS else (255,255,255),stroke_width=9,stroke_fill=(8,5,10))
        x+=d.textlength(q+' ',font=font(b))
def number(p,txt,t,a,b,size):
    if not a<=t<b: return p
    al=sm((t-a)/.25)*(1-sm((t-b+.3)/.3));s=1+.05*math.exp(-(t-a)*5);f=font(size*s);L=Image.new('L',(W,420),0);d=ImageDraw.Draw(L);d.text((W/2,210),txt,font=f,fill=255,anchor='mm');m=np.asarray(L).astype(np.float32)/255
    y0=150;A=np.asarray(p).astype(np.float32)/255;r=A[y0:y0+420];sh=np.clip(cv2.GaussianBlur(m,(0,0),22)*1.5,0,1)*al;r=r*(1-.72*sh[...,None]);gl=cv2.GaussianBlur(m,(0,0),9)*al*.5;r=r+gl[...,None]*np.array([1,.6,.15])
    gr=np.linspace(1,0,420)[:,None,None]*np.array([.16,.14,.2])+np.array([.97,.76,.28]);r=r*(1-m[...,None]*al)+gr*m[...,None]*al;A=A.copy();A[y0:y0+420]=r;return Image.fromarray((np.clip(A,0,1)*255).astype(np.uint8))
VIG=(1-.34*np.clip(((XX-W/2)/(W*.86))**2+((YY-H*.45)/(H*.72))**2,0,1))[...,None]*(1-.42*ss((YY-1330)/330))[...,None]
GR=[rng.normal(0,.010,(H,W,1)).astype(np.float32) for _ in range(5)]
def frame(t):
    i=max(k for k,s in enumerate(S) if t>=s['t']-s['tr']/2);s=S[i];p=1. if i==0 else min(1,(t-s['t']+s['tr']/2)/s['tr'])
    same=i in(9,)                                                               # knight disappears inside the same picture: no zoom kick
    a=shot(s,t,1 if same else 1+.16*(1-ss(p))**2)
    if p<1:
        o=S[i-1];b=shot(o,t,1 if same else 1+.22*ss(p)*p)
        if not same and .05<p<.95: k=1+2*int(5*math.sin(math.pi*p));b=cv2.GaussianBlur(b,(k*2+1,k*2+1),0)
        lum=cv2.GaussianBlur(a.mean(2),(0,0),14);m=ss(p*1.7-.7*(1-np.clip(lum*2.2,0,1)))[...,None];f=b*(1-m)+a*m
        if not same: f=f*(1+.10*math.sin(math.pi*p))
        parts(f,o['p'],t,1-p);parts(f,s['p'],t,p)
    else: f=a;parts(f,s['p'],t,1)
    f=f*VIG+GR[int(t*FPS)%5]
    if t>DUR-.35: f=f*(1-sm((t-DUR+.35)/.35))
    P=Image.fromarray((np.clip(f,0,1)*255).astype(np.uint8))
    P=number(P,'1024',t,T('тысяча')+.1,S[4]['t']+.05,250);P=number(P,'1 048 576',t,T('миллиона')-.05,S[5]['t']+.12,168)
    captions(P,t);return np.asarray(P)
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        ts=[float(x) for x in sys.argv[3:]];C=7;R=-(-len(ts)//C);M=Image.new('RGB',(C*360,R*640))
        for i,t in enumerate(ts): M.paste(Image.fromarray(frame(t)).resize((356,633),Image.LANCZOS),(i%C*360,i//C*640))
        M.save(sys.argv[2],quality=90)
    elif sys.argv[1]=='info': print(DUR,[(s['n'],round(s['t'],2)) for s in S])
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];q=o[:-4]+'.tmp.mp4'
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',q],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close()
        if p.wait()==0: os.rename(q,o)
