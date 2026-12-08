import json, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
exec(open('render.py').read().split("# ---------- scenes ----------")[0].split("# ---------- character ----------")[0])  # WORDS, helpers
st = lambda x: x.lower().strip('.,?!:«»—')
def T(sub, n=0):
    hits = [w for w in WORDS if st(w['text']) == sub.lower()] or [w for w in WORDS if sub.lower() in w['text'].lower()]
    return hits[n]['start']
SR = 44100; DUR = round(WORDS[-1]['end'] + 1.3, 2); N = int(SR*DUR)
rng = np.random.default_rng(7); tt = np.arange(N)/SR; mix = np.zeros(N)
def lp(x, f, o=4): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=4): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b, o=4): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def add(sig, t0, g=1.0):
    i = int(t0*SR); j = min(N, i + len(sig))
    if j > i: mix[i:j] += sig[:j-i]*g
def ss(x): x = np.clip(x, 0, 1); return x*x*(3 - 2*x)
# sleepy lullaby-ish bed, 88 bpm
beat = 60/88
scale = [261.63, 293.66, 329.63, 392.0, 440.0, 523.25]
pattern = [5, 3, 4, 2, 3, 1, 2, 0]
def pluck(f, d=0.6):
    n = int(d*SR); t = np.arange(n)/SR
    return (np.sin(2*np.pi*f*t) + 0.3*np.sin(2*np.pi*2*f*t))*np.exp(-t/0.22)
k = 0; t = 0.3
while t < DUR - 1.0:
    add(pluck(scale[pattern[k % 8]]), t, 0.045)
    if k % 4 == 0: add(pluck(scale[pattern[k % 8]]/2, 1.0), t, 0.05)
    k += 1; t += beat/2
pad = (np.sin(2*np.pi*130.81*tt) + np.sin(2*np.pi*196*tt)*0.7 + np.sin(2*np.pi*261.63*tt)*0.4)*0.02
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
def slide(t0, d=1.0, g=0.12, f0=300, f1=180):  # cartoon "yawn" slide whistle
    n = int(d*SR); t = np.arange(n)/SR
    f = f0 + (f1 - f0)*(t/d); env = np.sin(np.pi*t/d)
    add(np.sin(2*np.pi*np.cumsum(f)/SR)*env, t0, g)
def boing(t0, g=0.2):
    n = int(0.5*SR); t = np.arange(n)/SR
    add(np.sin(2*np.pi*(180 + 120*np.sin(t*40)*np.exp(-t*5))*t)*np.exp(-t/0.15), t0, g)
O = 0.4
cuts = [T('Зевота') - 0.1, T('Хватит') - 0.1, T('Или') - 0.1, T('Уже') - 0.1, T('Учёные') - 0.1,
        [w for w in WORDS if w['text'] == 'И'][-1]['start'] - 0.1, T('собаки') - 0.4, T('вот') - 0.15, T('Так') - 0.1]
for c in cuts: whoosh(c - 0.2)
pop(T('Спорим') + 0.1); slide(T('Смотри') + 0.3, 1.4, 0.10, 420, 200)
pop(T('Зевота') - 0.1)
for i in range(4): slide(T('Увидел') + i*0.9, 0.9, 0.06, 380 - i*20, 220)
boing(T('шесть')); pop(T('шесть'), 0.3)
pop(T('Хватит')); pop(T('прочитать') + 0.1); pop(T('прочитать'), 0.3)
pop(T('зеркальные') - 0.05); slide(T('повторяет'), 1.0, 0.07, 400, 220)
pop(cuts[5] + 0.2); slide(T('Шимпанзе') + 0.3, 1.2, 0.05, 500, 300); slide(T('Шимпанзе') + 1.6, 1.4, 0.08, 330, 180)
pop(T('собаки')); slide(T('хозяином') - 0.9, 1.0, 0.06, 380, 220); slide(T('хозяином') + 0.2, 1.0, 0.07, 600, 350)
pop(T('психопата') - 0.05, 0.3)
slide(cuts[8] + 0.1, 1.2, 0.08, 400, 200); ding(T('поздравляю'), 0.25); pop(T('поздравляю')); pop(T('Пиши'))
sr, v = wavfile.read('vo.wav'); v = v.astype(np.float64)/32768; v /= np.abs(v).max()
vb = np.zeros(N); i = int(O*SR); j = min(N, i + len(v)); vb[i:j] = v[:j-i]*0.85
env = lp(np.abs(vb), 8, 2); duck = 1 - 0.55*np.clip(env*6, 0, 1)
out = mix*duck + vb
out = np.tanh(out*1.1)/np.tanh(1.1); out /= np.abs(out).max()/0.95
wavfile.write('mix.wav', SR, (np.stack([out, out], 1)*32767).astype(np.int16))
print('ok', DUR)
