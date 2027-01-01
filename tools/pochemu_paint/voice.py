import json,subprocess,numpy as np
from scipy.io import wavfile
SR=44100
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','take1.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
d=json.load(open('scribe.json'));W=d['words'] if isinstance(d,dict) else d
W=[w for w in W if w['type']=='word']
# (search window, added pause): cut at the quietest point between words
CUTS=[(2.984,3.228,.25),(5.677,5.851,.12),(7.256,7.43,.12),(11.029,11.238,.3),(13.003,13.119,.3),(13.525,13.585,.40),(13.91,13.965,.40),(14.37,14.47,.25),(15.15,15.31,.55),(15.86,15.97,.5),(18.40,18.48,.35),(19.78,19.85,.4),(21.48,21.56,.3),(23.30,23.41,.2)]
r=np.sqrt(np.convolve(x**2,np.ones(441)/441,'same'));pts=[]
for a,b,p in CUTS:
    i=int(a*SR);j=int(b*SR);pts.append((i+int(r[i:j].argmin()),p))
out=[];prev=0;F=int(.006*SR)
for c,p in pts:
    s=x[prev:c].copy();s[:F]*=np.linspace(0,1,F);G=F if r[c]<.01 else 7*F;s[-G:]*=np.linspace(1,0,G)**1.5;out+=[s,np.zeros(int(p*SR))];prev=c
s=x[prev:].copy();s[:F]*=np.linspace(0,1,F);out.append(s);v=np.concatenate(out);v/=np.abs(v).max()/.95
for w in W:
    mid=(w['start']+w['end'])/2;o=sum(p for c,p in pts if c/SR<=mid);w['start']=round(w['start']+o,3);w['end']=round(w['end']+o,3)
json.dump({'words':W},open('words.json','w'),ensure_ascii=False,indent=0)
wavfile.write('vo.wav',SR,(v*32767).astype(np.int16))
print(len(v)/SR,[(w['text'],w['start']) for w in W if w['text'][0].isupper()],[round(20*np.log10(r[c]+1e-9)) for c,p in pts])
