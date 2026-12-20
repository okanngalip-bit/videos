import json, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
exec(open('render.py').read().split("if __name__")[0])
SR = 44100; N = int(SR*DUR)
rng = np.random.default_rng(21); tt = np.arange(N)/SR; mix = np.zeros(N)
def lp(x, f, o=4): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def bp(x, a, b, o=4): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def add(sig, t0, g=1.0):
    i = int(t0*SR); j = min(N, i + len(sig))
    if j > i: mix[i:j] += sig[:j-i]*g
def ss(x): x = np.clip(x, 0, 1); return x*x*(3 - 2*x)
beat = 60/104
scale = [261.63, 293.66, 329.63, 392.0, 440.0, 523.25]
pattern = [0, 3, 2, 4, 5, 4, 2, 1]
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
def buzz(t0, g=0.15):
    n = int(0.35*SR); t = np.arange(n)/SR
    add(np.sign(np.sin(2*np.pi*110*t))*np.exp(-t/0.15), t0, g)
def hum(t0, d, g=0.12, cut=False):
    n = int(d*SR); t = np.arange(n)/SR
    sig = lp(np.sign(np.sin(2*np.pi*140*t))*0.5 + np.sin(2*np.pi*140*t), 900)
    env = np.minimum(1, t/0.05)*(np.exp(-np.maximum(0, t - d*0.4)/0.08) if cut else np.minimum(1, (d - t)/0.1))
    add(sig*env, t0, g)
def hiss(t0, d=0.8, g=0.1):
    n = int(d*SR); t = np.arange(n)/SR
    add(bp(rng.normal(0, 1, n), 800, 3000)*np.sin(np.pi*t/d), t0, g)
def sparkle(t0, d=0.8, g=0.08):
    for i in range(10):
        n = int(0.05*SR); tt2 = np.arange(n)/SR
        f = rng.uniform(2500, 5000)
        add(np.sin(2*np.pi*f*tt2)*np.exp(-tt2/0.012), t0 + rng.uniform(0, d), g)
for c in CUTS: whoosh(c - 0.2)
def slide(t0, d=1.1, g=0.14):
    n = int(d*SR); t = np.arange(n)/SR; f = 900*np.exp(-t*1.5)
    add(np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1, t/0.05)*np.minimum(1, (d - t)/0.1), t0, g)
def thud(t0, g=0.5):
    n = int(0.4*SR); t = np.arange(n)/SR
    add(np.sin(2*np.pi*(45 + 70*np.exp(-t*25))*t)*np.exp(-t/0.1), t0, g)
def alarm(t0, d, g=0.05):
    n = int(d*SR); t = np.arange(n)/SR
    f = np.where((t*4).astype(int) % 2 == 0, 660, 880); add(np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1, (d - t)/0.1), t0, g)
def whine(t0, d, g=0.035, f0=560, seed=0):
    n = int(d*SR); t = np.arange(n)/SR; f = f0*(1 + 0.09*np.sin(2*np.pi*1.7*t + seed) + 0.03*np.sin(2*np.pi*5.1*t))
    ph = 2*np.pi*np.cumsum(f)/SR; add((np.sin(ph) + 0.5*np.sin(2*ph) + 0.25*np.sin(3*ph))*ss(t/0.15)*ss((d - t)/0.2), t0, g)
def purr(t0, d, g=0.16, f=27):
    n = int(d*SR); t = np.arange(n)/SR; br = 0.6 + 0.4*np.sin(2*np.pi*t/1.3)
    p = np.maximum(0, np.sin(2*np.pi*f*t))**3*(bp(rng.normal(0, 1, n), 90, 700)*1.6 + 0.6*np.sin(2*np.pi*110*t))
    add(p*br*np.minimum(1, t/0.15)*np.minimum(1, (d - t)/0.2), t0, g)
def mew(t0, d=0.6, g=0.10, f0=560):
    n = int(d*SR); t = np.arange(n)/SR; f = f0*(1 + 0.35*np.sin(np.pi*t/d)); ph = 2*np.pi*np.cumsum(f)/SR
    add((np.sin(ph) + 0.6*np.sin(2*ph) + 0.35*np.sin(3*ph))*np.sin(np.pi*t/d)**0.7, t0, g)
purr(0.1, SC[1] - 0.1, 0.3); pop(0.3); pop(T('урчит') - 0.1)
thud(SC[1] + 0.1, 0.6); purr(SC[1], SC[2] - SC[1], 0.35, 19); pop(T('обычно') - 0.2); thud(SC[2] + 0.2, 0.35); ding(T('четыре') - 0.1, 0.16)
pop(SC[3] + 0.1); [pop(T('командует') + k*0.12, 0.08) for k in range(22)]; pop(T('тридцать') - 0.1, 0.3); ding(T('вены') - 0.1, 0.14); purr(SC[4], SC[5] - SC[4], 0.14)
buzz(T('не') - 0.1, 0.18); thud(T('не') - 0.1, 0.4); pop(SC[6] + 0.1); pop(T('особые') - 0.1, 0.3); pop(T('особые') + 0.05, 0.3); purr(SC[7], SC[8] - SC[7], 0.38, 24)
ding(T('поворот'), 0.2); thud(T('поворот') - 0.1, 0.4); pop(T('хочет') - 0.2); purr(T('урчит', 1), SC[10] - T('урчит', 1), 0.22); mew(T('по-другому') - 0.1, 0.7, 0.09)
purr(SC[10], 2.0, 0.2); sparkle(T('тонкий') - 0.1, 0.5, 0.05); mew(T('плач') - 0.1, 0.55, 0.09, 430); mew(T('плач') + 0.5, 0.6, 0.09, 450); pop(T('англии') - 0.2)
alarm(T('чувствуют'), SC[13] - T('чувствуют') - 0.1, 0.045); [thud(SC[12] + 0.1 + k*0.22, 0.2) for k in range(8)]; pop(T('надо') - 0.1)
sparkle(SC[13], 0.8, 0.08); purr(SC[13], SC[14] - SC[13], 0.2); buzz(T('не', 1) - 0.1, 0.12); thud(SC[14] + 0.05, 0.55); pop(T('управляет') - 0.2, 0.3); pop(SC[15] + 0.05); purr(SC[15], 3.0, 0.2); pop(T('пиши') - 0.1); mew(DUR - 1.5, 0.5, 0.12)
sr, v = wavfile.read('vo.wav'); v = v.astype(np.float64); v = v if v.ndim == 1 else v.mean(1); v /= np.abs(v).max()
vb = np.zeros(N); i = int(VO_OFF*SR); j = min(N, i + len(v)); vb[i:j] = v[:j-i]*0.85
env = lp(np.abs(vb), 8, 2); duck = 1 - 0.55*np.clip(env*6, 0, 1)
out = mix*duck + vb
out = np.tanh(out*1.1)/np.tanh(1.1); out /= np.abs(out).max()/0.95
wavfile.write('mix.wav', SR, (np.stack([out, out], 1)*32767).astype(np.int16))
print('ok', DUR)
