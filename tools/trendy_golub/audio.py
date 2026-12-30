import json, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
exec(open('render.py').read().split("if __name__")[0])
SR = 44100; N = int(SR*DUR)
rng = np.random.default_rng(5); tt = np.arange(N)/SR; mix = np.zeros(N)
def bp(x, a, b, o=4): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def lp(x, f, o=4): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def add(sig, t0, g=1.0):
    i = int(t0*SR); j = min(N, i + len(sig))
    if j > i: mix[i:j] += sig[:j-i]*g
def ss(x): x = np.clip(x, 0, 1); return x*x*(3 - 2*x)
beat = 60/108; scale = [261.63, 293.66, 329.63, 392.0, 440.0, 523.25]; pattern = [0, 2, 4, 2, 5, 4, 3, 1]
def pluck(f, d=0.5):
    n = int(d*SR); t = np.arange(n)/SR
    return (np.sin(2*np.pi*f*t) + 0.3*np.sin(2*np.pi*2*f*t))*np.exp(-t/0.18)
k = 0; t = 0.3
while t < DUR - 1.0:
    add(pluck(scale[pattern[k % 8]]), t, 0.045)
    if k % 4 == 0: add(pluck(scale[pattern[k % 8]]/2, 0.9), t, 0.05)
    k += 1; t += beat/2
pad = (np.sin(2*np.pi*130.81*tt) + np.sin(2*np.pi*196*tt)*0.7)*0.02
mix += pad*ss(tt/1.5)*(1 - ss((tt - (DUR - 1.2))/1.2))
def kick():
    n = int(0.25*SR); t = np.arange(n)/SR
    return np.sin(2*np.pi*(55 + 60*np.exp(-t*30))*t)*np.exp(-t/0.08)
t = 0.3
while t < DUR - 1.0: add(kick(), t, 0.07); t += beat
def whoosh(t0, d=0.45, g=0.22):
    n = int(d*SR); t = np.arange(n)/SR
    add(bp(rng.normal(0, 1, n), 400, 5000)*np.sin(np.pi*t/d)**2, t0, g)
def pop(t0, g=0.15):
    n = int(0.12*SR); t = np.arange(n)/SR
    add(np.sin(2*np.pi*(500 + 900*np.exp(-t*40))*t)*np.exp(-t/0.03), t0, g)
def click(t0, g=0.12):
    n = int(0.04*SR); t = np.arange(n)/SR
    add(bp(rng.normal(0, 1, n), 2000, 9000)*np.exp(-t/0.008), t0, g)
def coo(t0, g=0.08):
    n = int(0.5*SR); t = np.arange(n)/SR; f = 320*(1 + 0.15*np.sin(np.pi*t/0.5))
    add(lp(np.sin(2*np.pi*np.cumsum(f)/SR)*(0.6 + 0.4*np.sin(2*np.pi*18*t)), 900)*np.sin(np.pi*t/0.5), t0, g)
def tap(t0, g=0.06):
    n = int(0.05*SR); t = np.arange(n)/SR
    add(bp(rng.normal(0, 1, n), 1500, 6000)*np.exp(-t/0.01), t0, g)
for c in CUTS: whoosh(c - 0.2)
coo(0.2, 0.09); pop(T('это') - 0.1)
for k in range(int((SC[2] - SC[1])/P)): tap(SC[1] + k*P + 0.62*P, 0.07)
pop(T('глаза') - 0.1)
pop(T('зёрнышко') - 0.1); pop(T('кошку') - 0.1, 0.2)
for k in range(int((SC[5] - SC[4])/P) + 1): click(SC[4] + k*P, 0.14)
pop(T('беговую') - 0.1)
n = int((SC[7] - SC[6])*SR); add(lp(rng.normal(0, 1, n), 300, 2)*0.8, SC[6], 0.05)
pop(T('перестаёт') - 0.1, 0.2); pop(T('держит') - 0.1); coo(SC[8] + 0.2, 0.08); pop(T('пиши') - 0.1, 0.2)
sr, v = wavfile.read('vo.wav'); v = v.astype(np.float64); v = v if v.ndim == 1 else v.mean(1); v /= max(1e-9, np.abs(v).max())
vb = np.zeros(N); i = int(VO_OFF*SR); j = min(N, i + len(v)); vb[i:j] = v[:j-i]*0.85
env = lp(np.abs(vb), 8, 2); duck = 1 - 0.55*np.clip(env*6, 0, 1)
out = mix*duck + vb
out = np.tanh(out*1.1)/np.tanh(1.1); out /= np.abs(out).max()/0.95
wavfile.write('mix.wav', SR, (np.stack([out, out], 1)*32767).astype(np.int16))
print('ok', DUR)
