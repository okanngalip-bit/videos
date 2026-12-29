import json, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
exec(open('render.py').read().split("if __name__")[0])
SR = 44100; N = int(SR*DUR)
rng = np.random.default_rng(29); tt = np.arange(N)/SR; mix = np.zeros(N)
def lp(x, f, o=4): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def bp(x, a, b, o=4): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def add(sig, t0, g=1.0):
    i = int(t0*SR); j = min(N, i + len(sig))
    if j > i: mix[i:j] += sig[:j-i]*g
def ss(x): x = np.clip(x, 0, 1); return x*x*(3 - 2*x)
beat = 60/108
scale = [261.63, 293.66, 329.63, 392.0, 440.0, 523.25]
pattern = [0, 2, 4, 5, 3, 4, 2, 1]
def pluck(f, d=0.5):
    n = int(d*SR); t = np.arange(n)/SR
    return (np.sin(2*np.pi*f*t) + 0.3*np.sin(2*np.pi*2*f*t))*np.exp(-t/0.18)
k = 0; t = 0.3
while t < DUR - 1.0:
    add(pluck(scale[pattern[k % 8]]), t, 0.045)
    if k % 4 == 0: add(pluck(scale[pattern[k % 8]]/2, 0.9), t, 0.05)
    k += 1; t += beat/2
pad = (np.sin(2*np.pi*130.81*tt) + np.sin(2*np.pi*196*tt)*0.7)*0.02
pad *= ss(tt/1.5)*(1 - ss((tt - (DUR - 1.2))/1.2)); mix += pad
def kick():
    n = int(0.25*SR); t = np.arange(n)/SR
    return np.sin(2*np.pi*(55 + 60*np.exp(-t*30))*t)*np.exp(-t/0.08)
t = 0.3
while t < DUR - 1.0: add(kick(), t, 0.07); t += beat
def whoosh(t0, d=0.45, g=0.25):
    n = int(d*SR); t = np.arange(n)/SR
    add(bp(rng.normal(0, 1, n), 400, 5000)*np.sin(np.pi*t/d)**2, t0, g)
def pop(t0, g=0.25):
    n = int(0.12*SR); t = np.arange(n)/SR
    add(np.sin(2*np.pi*(500 + 900*np.exp(-t*40))*t)*np.exp(-t/0.03), t0, g)
def ding(t0, g=0.25):
    n = int(1.2*SR); t = np.arange(n)/SR
    add((np.sin(2*np.pi*880*t) + 0.5*np.sin(2*np.pi*1320*t))*np.exp(-t/0.4), t0, g)
def thud(t0, g=0.5):
    n = int(0.4*SR); t = np.arange(n)/SR
    add(np.sin(2*np.pi*(45 + 70*np.exp(-t*25))*t)*np.exp(-t/0.1), t0, g)
def fall(t0, d=1.5, g=0.12):
    n = int(d*SR); t = np.arange(n)/SR; f = 1400*np.exp(-t*1.2)
    add(np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1, t/0.05)*np.minimum(1, (d - t)/0.1), t0, g)
def wind(t0, d, g=0.12):
    n = int(d*SR); t = np.arange(n)/SR
    add(bp(rng.normal(0, 1, n), 200, 1200)*ss(t/0.4)*ss((d - t)/0.4)*(0.7 + 0.3*np.sin(2*np.pi*0.7*t)), t0, g)
def click(t0, g=0.15):
    n = int(0.03*SR); add(rng.normal(0, 1, n)*np.exp(-np.arange(n)/SR/0.005), t0, g)
def mew(t0, d=0.6, g=0.10, f0=560):
    n = int(d*SR); t = np.arange(n)/SR; f = f0*(1 + 0.35*np.sin(np.pi*t/d)); ph = 2*np.pi*np.cumsum(f)/SR
    add((np.sin(ph) + 0.6*np.sin(2*ph) + 0.35*np.sin(3*ph))*np.sin(np.pi*t/d)**0.7, t0, g)
for c in CUTS: whoosh(c - 0.2)
fall(0.2, 2.3, 0.1); thud(2.55, 0.55); pop(0.3); pop(T('приземляется')); ding(T('как') - 0.05, 0.18)
pop(SC[1] + 0.1); pop(T('француз') - 0.1); [click(T('заснял') - 0.1 + 0.25*i) for i in range(5)]
pop(T('воздухе') - 0.1); thud(T('нельзя') - 0.1, 0.35); pop(T('гибкий') - 0.1); pop(T('сгибается'))
whoosh(T('быстро') - 0.2, 0.8, 0.3); whoosh(T('задняя'), 0.8, 0.15); whoosh(T('потом'), 0.7, 0.3)
thud(SC[5] + 0.45, 0.55); ding(SC[5] + 0.45, 0.16); ding(T('поворот') - 0.1, 0.2); thud(T('поворот') - 0.15, 0.4)
pop(T('ветеринары') - 0.1); pop(T('сто') - 0.1, 0.3); fall(SC[7], 1.3, 0.08); thud(SC[7] + 1.3, 0.3); pop(T('реже') - 0.15, 0.3)
wind(SC[8], SC[9] - SC[8], 0.16); pop(T('парашют') - 0.15, 0.3)
pop(SC[9] + 0.1); pop(T('разбившихся') - 0.1); thud(SC[10] + 1.0, 0.35); pop(T('а', 2) - 0.1); pop(T('пишите') - 0.1); mew(DUR - 1.6, 0.5, 0.12)
sr, v = wavfile.read('vo.wav'); v = v.astype(np.float64); v = v if v.ndim == 1 else v.mean(1); v /= np.abs(v).max()
vb = np.zeros(N); i = int(VO_OFF*SR); j = min(N, i + len(v)); vb[i:j] = v[:j-i]*0.85
env = lp(np.abs(vb), 8, 2); duck = 1 - 0.55*np.clip(env*6, 0, 1)
out = mix*duck + vb
out = np.tanh(out*1.1)/np.tanh(1.1); out /= np.abs(out).max()/0.95
wavfile.write('mix.wav', SR, (np.stack([out, out], 1)*32767).astype(np.int16))
print('ok', DUR)
