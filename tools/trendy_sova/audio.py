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
def sea(t0, d, g=0.12, per=1.9):
    """surf: low noise that swells and falls"""
    n = int(d*SR); t = np.arange(n)/SR; env = 0.45 + 0.55*np.sin(np.pi*t/per)**2
    add((lp(rng.normal(0, 1, n), 700, 2)*2.2 + 0.25*bp(rng.normal(0, 1, n), 900, 3500, 2))*env*np.minimum(1, t/0.25)*np.minimum(1, (d - t)/0.25), t0, g)
def beatheart(t0, g=0.4): thud(t0, g); thud(t0 + 0.16, g*0.7)
def shimmer(t0, d=1.2, g=0.06):
    """déjà-vu: reversed bell swell"""
    n = int(d*SR); t = np.arange(n)/SR; s = (np.sin(2*np.pi*660*t) + 0.6*np.sin(2*np.pi*990*t) + 0.4*np.sin(2*np.pi*1320*t))*np.exp(-(d - t)/0.35)
    add(s*np.minimum(1, (d - t)/0.05), t0, g)
def jet_unused(t0, d, g=0.06):
    n = int(d*SR); t = np.arange(n)/SR
    add(lp(rng.normal(0, 1, n), 500, 2)*2*np.minimum(1, t/0.6)*np.minimum(1, (d - t)/0.4), t0, g)
def chime(t0, g=0.08):
    """icy crystalline glissando"""
    for i, f in enumerate((1760, 2093, 2637, 3136, 3520)):
        n = int(0.5*SR); tt2 = np.arange(n)/SR
        add(np.sin(2*np.pi*f*tt2)*np.exp(-tt2/0.12), t0 + i*0.05, g)
def gulp(t0, g=0.3):
    n = int(0.18*SR); t = np.arange(n)/SR
    add(np.sin(2*np.pi*np.cumsum(300 - 900*t)/SR)*np.sin(np.pi*t/0.18), t0, g)
def splash(t0, d=1.0, g=0.12):
    n = int(d*SR); t = np.arange(n)/SR
    add(bp(rng.normal(0, 1, n), 600, 6000)*np.exp(-t/0.3), t0, g)
def fire(t0, d=1.2, g=0.1):
    n = int(d*SR); t = np.arange(n)/SR
    add(lp(rng.normal(0, 1, n), 1200, 2)*2*(0.6 + 0.4*np.sin(2*np.pi*7*t))*np.minimum(1, t/0.1)*np.minimum(1, (d - t)/0.3), t0, g)
def zap(t0, g=0.35):
    n = int(0.35*SR); t = np.arange(n)/SR
    add(bp(rng.normal(0, 1, n), 1500, 9000)*np.exp(-t/0.05)*(1 + np.sign(np.sin(2*np.pi*60*t))*0.5), t0, g)
    add(np.sin(2*np.pi*(1800*np.exp(-t*20) + 200)*t)*np.exp(-t/0.04), t0, g*0.5)
def drop(t0, g=0.25):
    n = int(0.15*SR); t = np.arange(n)/SR
    add(np.sin(2*np.pi*np.cumsum(700 + 1400*t/0.15)/SR)*np.exp(-t/0.04), t0, g)
def windy(t0, d, g=0.06):
    n = int(d*SR); t = np.arange(n)/SR
    add(bp(rng.normal(0, 1, n), 300, 1500, 2)*(0.6 + 0.4*np.sin(2*np.pi*0.7*t))*np.minimum(1, t/0.4)*np.minimum(1, (d - t)/0.4), t0, g)
def squeak(t0, d=0.22, g=0.10, f0=1400):
    """snow squeak: short rough high chirp"""
    n = int(d*SR); t = np.arange(n)/SR; f = f0*(1 + 0.25*np.sin(np.pi*t/d)) + 120*rng.normal(0, 1, n).cumsum()/np.sqrt(n)
    ph = 2*np.pi*np.cumsum(f)/SR
    sig = (np.sin(ph) + 0.4*np.sign(np.sin(3*ph)))*(0.7 + 0.3*np.abs(np.sin(2*np.pi*90*t)))
    add(bp(sig, 600, 6000)*np.sin(np.pi*t/d)**0.6, t0, g)
def crunch(t0, d=0.25, g=0.12):
    n = int(d*SR); t = np.arange(n)/SR
    add(bp(rng.normal(0, 1, n), 200, 2500)*(rng.random(n) < 0.3)*np.exp(-t/0.1), t0, g)
def click(t0, g=0.12):
    n = int(0.03*SR); t = np.arange(n)/SR
    add(bp(rng.normal(0, 1, n), 2000, 9000)*np.exp(-t/0.006), t0, g)
def chatter(t0, d, g=0.07):
    """teeth chattering: fast clicks"""
    k = 0.0
    while k < d:
        click(t0 + k, g*(0.7 + 0.3*rng.random())); k += 0.06 + 0.02*rng.random()
def hoot(t0, g=0.12, f=330):
    for k, d in ((0, 0.35), (0.5, 0.6)):
        n = int(d*SR); t = np.arange(n)/SR
        add(lp(np.sin(2*np.pi*f*t*(1 - 0.08*t/d)) + 0.15*rng.normal(0, 1, n), 1200, 2)*np.sin(np.pi*t/d)**1.5, t0 + k, g)
def crickets(t0, d, g=0.02):
    n = int(d*SR); t = np.arange(n)/SR
    env = (np.sin(2*np.pi*14*t) > 0.3)*(np.sin(2*np.pi*0.8*t) > -0.2)
    add(np.sin(2*np.pi*4300*t)*env*np.minimum(1, t/0.5)*np.minimum(1, (d - t)/0.5), t0, g)
def creak(t0, d=1.2, g=0.06):
    n = int(d*SR); t = np.arange(n)/SR; f = 180 + 60*np.sin(2*np.pi*t/d)
    add(bp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)), 200, 2500)*np.sin(np.pi*t/d), t0, g)
windy(0.0, DUR, 0.04); crickets(0.0, DUR, 0.012)
hoot(0.2, 0.1); slide(1.9, 1.4, 0.08); ding(3.05, 0.08)
pop(SC[1] + 0.1, 0.14); buzz(T('порвать') - 0.1, 0.08); pop(T('сове') - 0.1, 0.12); ding(T('хоть'), 0.07); pop(T('как') - 0.1, 0.2)
pop(SC[2] + 0.1, 0.14); pop(T('шарики') - 0.15, 0.14); buzz(T('а', 1) - 0.1, 0.06); pop(T('трубки') - 0.15, 0.16); pop(T('черепе') - 0.3, 0.16)
buzz(T('двигать') - 0.1, 0.06); creak(T('крутит') - 0.15, 1.2, 0.05)
pop(SC[3] + 0.1, 0.16)
for i in range(12): pop(T('дюжину') - 0.15 + i*0.06, 0.07)
sparkle(T('секреты') - 0.1, 0.7, 0.07)
for i in range(14): click(T('четырнадцать') - 0.35 + i*0.04, 0.1)
for i in range(7): click(T('семь') - 0.25 + i*0.04, 0.1)
pop(T('четырнадцать') + 0.15, 0.12); pop(T('семь') + 0.05, 0.12)
pop(SC[5] + 0.1, 0.14); pop(T('десять') - 0.1, 0.18); ding(T('шире'), 0.06); slide(T('гнуться') - 0.3, 0.9, 0.07)
pop(SC[6] + 0.1, 0.14); beatheart(T('раздуваются'), 0.35); beatheart(T('раздуваются') + 0.8, 0.3); pop(T('запасные') - 0.1, 0.14)
beatheart(T('мозг'), 0.3); pop(T('мозг') - 0.15, 0.14)
hoot(SC[7] + 0.3, 0.08); pop(T('страховкой') - 0.2, 0.18); ding(T('страховкой'), 0.08); pop(T('пиши') - 0.1, 0.2)
sr, v = wavfile.read('vo.wav'); v = v.astype(np.float64); v = v if v.ndim == 1 else v.mean(1); v /= max(1e-9, np.abs(v).max())
vb = np.zeros(N); i = int(VO_OFF*SR); j = min(N, i + len(v)); vb[i:j] = v[:j-i]*0.85
env = lp(np.abs(vb), 8, 2); duck = 1 - 0.55*np.clip(env*6, 0, 1)
out = mix*duck + vb
out = np.tanh(out*1.1)/np.tanh(1.1); out /= np.abs(out).max()/0.95
wavfile.write('mix.wav', SR, (np.stack([out, out], 1)*32767).astype(np.int16))
print('ok', DUR)
