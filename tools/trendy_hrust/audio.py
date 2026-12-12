import json, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
exec(open('render.py').read().split("# ---------- character ----------")[0])  # WORDS, helpers
st = lambda x: x.lower().strip('.,?!:«»—')
def T(sub, n=0):
    hits = [w for w in WORDS if st(w['text']) == sub.lower()] or [w for w in WORDS if sub.lower() in w['text'].lower()]
    return hits[n]['start']
SR = 44100; DUR = round(WORDS[-1]['end'] + 1.3, 2); N = int(SR*DUR)
rng = np.random.default_rng(11); tt = np.arange(N)/SR; mix = np.zeros(N)
def lp(x, f, o=4): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def bp(x, a, b, o=4): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def add(sig, t0, g=1.0):
    i = int(t0*SR); j = min(N, i + len(sig))
    if j > i: mix[i:j] += sig[:j-i]*g
def ss(x): x = np.clip(x, 0, 1); return x*x*(3 - 2*x)
beat = 60/100
scale = [293.66, 329.63, 369.99, 440.0, 493.88, 587.33]
pattern = [0, 2, 4, 3, 5, 3, 2, 1]
def pluck(f, d=0.5):
    n = int(d*SR); t = np.arange(n)/SR
    return (np.sin(2*np.pi*f*t) + 0.3*np.sin(2*np.pi*2*f*t))*np.exp(-t/0.18)
k = 0; t = 0.3
while t < DUR - 1.0:
    add(pluck(scale[pattern[k % 8]]), t, 0.045)
    if k % 4 == 0: add(pluck(scale[pattern[k % 8]]/2, 0.9), t, 0.05)
    k += 1; t += beat/2
pad = (np.sin(2*np.pi*146.83*tt) + np.sin(2*np.pi*220*tt)*0.7)*0.02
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
def splash(t0, g=0.2):
    n = int(0.6*SR); t = np.arange(n)/SR
    add(bp(rng.normal(0, 1, n), 800, 7000)*np.exp(-t/0.15), t0, g)
exec(open('render.py').read().split("# ---------- captions ----------")[0].split("# ---------- character ----------")[1].replace("DUR = ", "_D = "))
def crack(t0, g=0.35):
    for k, dt in enumerate((0, 0.035, 0.07)):
        n = int(0.05*SR); t = np.arange(n)/SR
        add(bp(rng.normal(0, 1, n), 1500, 9000)*np.exp(-t/0.006), t0 + dt, g*(1 - 0.25*k))
def bubble(t0, g=0.2):
    n = int(0.18*SR); t = np.arange(n)/SR
    add(np.sin(2*np.pi*(300 + 1400*t/0.18)*t)*np.exp(-t/0.06), t0, g)
for c in CUTS: whoosh(c - 0.2)
crack(0.4 + 0.08); crack(T('Хрусь.'), 0.4); pop(T('пальце?'))
pop(T('косточками')); pop(T('капсула')); pop(T('жидкостью,')); bubble(T('газ,')); bubble(T('газ,') + 0.3); pop(T('газировке.'))
whoosh(T('расходятся,') - 0.1, 0.5, 0.15); buzz(T('давление'), 0.08); bubble(T('собирается'), 0.25)
pop(T('2015-м')); ding(T('томографе'), 0.1); bubble(T('хрустом'), 0.25)
pop(T('Хотя')); buzz(T('щёлкает,'), 0.08)
ding(T('двадцать.'), 0.15)
pop(T('Унгер')); pop(T('шестидесяти')); crack(T('левой'), 0.3); buzz(T('Правую'), 0.1)
ding(T('нет'), 0.15); pop(T('нет') + 0.15); ding(T('Шнобелевскую'), 0.25)
pop(T('хрустишь')); pop(T('Пиши'))
sr, v = wavfile.read('vo.wav'); v = v.astype(np.float64); v = v if v.ndim == 1 else v.mean(1); v /= np.abs(v).max()
vb = np.zeros(N); i = int(VO_OFF*SR); j = min(N, i + len(v)); vb[i:j] = v[:j-i]*0.85
env = lp(np.abs(vb), 8, 2); duck = 1 - 0.55*np.clip(env*6, 0, 1)
out = mix*duck + vb
out = np.tanh(out*1.1)/np.tanh(1.1); out /= np.abs(out).max()/0.95
wavfile.write('mix.wav', SR, (np.stack([out, out], 1)*32767).astype(np.int16))
print('ok', DUR)
