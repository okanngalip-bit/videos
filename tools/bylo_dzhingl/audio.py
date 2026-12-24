import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100; DUR = 38.0; N = int(SR*DUR); VO_OFF = 0.4
rng = np.random.default_rng(5)
tt = np.arange(N)/SR
mix = np.zeros(N)
def lp(x, f, o=4): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=4): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b, o=4): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def add(sig, t0, g=1.0):
    i = int(t0*SR); j = min(N, i + len(sig))
    if j > i: mix[i:j] += sig[:j-i]*g
def ss(x): x = np.clip(x, 0, 1); return x*x*(3 - 2*x)

# light pentatonic plucks (D major pentatonic, koto-like), soft pad
bpm = 116; beat = 60/bpm
scale = [293.66, 329.63, 369.99, 440.0, 493.88, 587.33, 659.25]  # D E F# A B D E
pattern = [0, 2, 4, 2, 3, 4, 5, 4, 3, 2, 1, 2, 0, 4, 1, 0]
def pluck(f, d=0.4):
    n = int(d*SR); t = np.arange(n)/SR
    return (np.sin(2*np.pi*f*t) + 0.5*np.sin(2*np.pi*2*f*t) + 0.25*np.sin(2*np.pi*3*f*t))*np.exp(-t/0.12)
k = 0; t = 0.3
while t < DUR - 1.0:
    f = scale[pattern[k % 16]]
    add(pluck(f), t, 0.04); add(pluck(f, 0.2), t + beat/4, 0.025)
    if k % 2 == 0: add(pluck(f/2, 0.7), t, 0.04)
    k += 1; t += beat/2
pad = (np.sin(2*np.pi*73.42*tt) + np.sin(2*np.pi*110*tt)*0.6 + np.sin(2*np.pi*146.83*tt)*0.4)*0.02
pad *= ss(tt/1.5)*(1 - ss((tt - (DUR - 1.2))/1.2))
mix += pad
def kick():
    n = int(0.25*SR); t = np.arange(n)/SR
    return np.sin(2*np.pi*(55 + 60*np.exp(-t*30))*t)*np.exp(-t/0.08)
t = 0.3
while t < DUR - 1.0:
    add(kick(), t, 0.07); t += beat

# SFX
def whoosh(t0, d=0.45, g=0.25):
    n = int(d*SR); t = np.arange(n)/SR
    add(bp(rng.normal(0, 1, n), 400, 5000)*np.sin(np.pi*t/d)**2, t0, g)
def pop(t0, g=0.25):
    n = int(0.12*SR); t = np.arange(n)/SR
    add(np.sin(2*np.pi*(500 + 900*np.exp(-t*40))*t)*np.exp(-t/0.03), t0, g)
def boom(t0, g=0.6):
    n = int(1.2*SR); t = np.arange(n)/SR
    f = 70*np.exp(-t*2) + 35
    add(np.tanh(1.5*(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/0.4) + lp(rng.normal(0, 1, n), 1200)*np.exp(-t/0.08)*0.6)), t0, g)
def ding(t0, g=0.25):
    n = int(1.2*SR); t = np.arange(n)/SR
    add((np.sin(2*np.pi*880*t) + 0.5*np.sin(2*np.pi*1320*t))*np.exp(-t/0.4), t0, g)
def door(t0, g=0.45):
    n = int(0.5*SR); t = np.arange(n)/SR
    s = lp(rng.normal(0, 1, n), 900)*np.exp(-t/0.12)*0.6 + np.sin(2*np.pi*90*t)*np.exp(-t/0.06)
    add(s, t0 + 0.25, g)
    add(hp(rng.normal(0, 1, int(0.3*SR)), 2000)*0.15*np.exp(-np.arange(int(0.3*SR))/SR/0.15), t0, g)
def click(t0, g=0.3):
    n = int(0.06*SR); add(hp(rng.normal(0, 1, n), 2500)*np.exp(-np.arange(n)/SR/0.01), t0, g)
def chime_station(t0):
    for i, f in enumerate((659.25, 523.25, 587.33, 392.0)):
        n = int(0.6*SR); t = np.arange(n)/SR
        add(np.sin(2*np.pi*f*t)*np.exp(-t/0.35), t0 + i*0.28, 0.12)

def snip(t0, g=0.5):
    for d in (0, 0.07):
        n = int(0.05*SR); add(hp(rng.normal(0, 1, n), 3000)*np.exp(-np.arange(n)/SR/0.008), t0 + d, g)
def coin(t0, g=0.25):
    n = int(0.9*SR); t = np.arange(n)/SR
    add((np.sin(2*np.pi*2100*t) + 0.6*np.sin(2*np.pi*3150*t) + 0.3*np.sin(2*np.pi*4700*t))*np.exp(-t/0.18), t0, g)
def tamb(t0, g=0.08):
    n = int(0.15*SR); add(hp(rng.normal(0, 1, n), 5000)*np.exp(-np.arange(n)/SR/0.04), t0, g)
t = 0.3
while t < DUR - 1.0:
    tamb(t + beat/2); t += beat
def waves(g=0.05):
    n = N; w = lp(rng.normal(0, 1, n), 600)*(0.6 + 0.4*np.sin(2*np.pi*tt/5.0))
    mix[:] += w*g

def bang(t0, g=0.7):
    n = int(0.9*SR); t = np.arange(n)/SR
    add(np.tanh(3*(hp(rng.normal(0, 1, n), 300)*np.exp(-t/0.05) + np.sin(2*np.pi*60*t)*np.exp(-t/0.15))), t0, g)
def cough(t0, g=0.35):
    for d in (0, 0.28, 0.52):
        n = int(0.18*SR); t = np.arange(n)/SR
        add(bp(rng.normal(0, 1, n), 300, 2500)*np.exp(-t/0.05), t0 + d, g)
def tick(t0, g=0.25):
    n = int(0.04*SR); add(hp(rng.normal(0, 1, n), 4000)*np.exp(-np.arange(n)/SR/0.006), t0, g)
def horn(t0, g=0.2):
    for f in (330, 415):
        n = int(0.35*SR); t = np.arange(n)/SR
        add(np.sign(np.sin(2*np.pi*f*t))*np.exp(-t/0.25)*0.5, t0, g)

def jingle(t0, g=0.08):
    for d in (0, 0.06, 0.12):
        n = int(0.25*SR); t = np.arange(n)/SR
        add(hp(rng.normal(0, 1, n), 6000)*np.exp(-t/0.05) + 0.3*np.sin(2*np.pi*3520*t)*np.exp(-t/0.08), t0 + d, g)
def shiver(t0, d=1.2, g=0.12):
    n = int(d*SR); t = np.arange(n)/SR
    add(bp(rng.normal(0, 1, n), 2000, 6000)*(0.5 + 0.5*np.sign(np.sin(2*np.pi*14*t)))*np.sin(np.pi*t/d), t0, g)
def splash(t0, d=0.8, g=0.12):
    n = int(d*SR); t = np.arange(n)/SR
    add(bp(rng.normal(0, 1, n), 1500, 7000)*np.exp(-t/0.35), t0, g)

# march-like snare + steps
def snare(t0, g=0.12):
    n = int(0.12*SR); add(hp(rng.normal(0, 1, n), 1500)*np.exp(-np.arange(n)/SR/0.035), t0, g)
def steps(t0, t1, g=0.16):
    t = t0
    while t < t1: bang(t, g*0.35); t += 0.314
def laugh(t0, d=1.0, g=0.10):  # crowd-like "ha-ha" bursts
    for v, f in enumerate((190, 240, 310, 150)):
        t = t0 + v*0.05
        while t < t0 + d:
            n = int(0.1*SR); q = np.arange(n)/SR
            add(bp(np.sign(np.sin(2*np.pi*f*q*(1 - q))) + rng.normal(0, 0.4, n), 500, 2600)*np.sin(np.pi*q/0.1), t, g*0.5); t += 0.17 + 0.01*v
def chuff(t0, t1, g=0.09):
    t = t0
    while t < t1:
        n = int(0.16*SR); add(bp(rng.normal(0, 1, n), 300, 2500)*np.exp(-np.arange(n)/SR/0.05), t, g); t += 0.2


def clang(t0, g=0.3):
    n = int(1.0*SR); t = np.arange(n)/SR
    add((np.sin(2*np.pi*1800*t) + .6*np.sin(2*np.pi*2710*t) + .4*np.sin(2*np.pi*4130*t))*np.exp(-t/0.25) + hp(rng.normal(0, 1, n), 3000)*np.exp(-t/0.02), t0, g)
def swish(t0, g=0.35):
    n = int(0.35*SR); t = np.arange(n)/SR
    add(bp(rng.normal(0, 1, n), 1500, 8000)*np.sin(np.pi*t/0.35)**3, t0, g)
def scribble(t0, t1, g=0.05):
    t = t0
    while t < t1:
        n = int(0.09*SR); add(bp(rng.normal(0, 1, n), 2500, 7000)*np.sin(np.pi*np.arange(n)/n), t, g); t += 0.13
CUTS = [5.2, 6.7, 9.0, 11.8, 13.8, 16.2, 19.9, 22.9, 24.4, 27.2, 31.0, 33.8, 36.0]
for c in CUTS: whoosh(c - 0.2, g=0.2)
jingle(1.0, .1); jingle(1.4, .1); pop(3.08, .35); boom(3.08, .3); pop(4.32, .35)
pop(5.3, .35); pop(5.92, .3)
pop(6.82, .35)
n = int(2.2*SR); q = np.arange(n)/SR; add(lp(rng.normal(0, 1, n), 500)*np.minimum(1, q/0.4)*np.exp(-np.maximum(0, q - 1.2)/0.5), 7.6, .35); boom(7.9, .35)
pop(9.08, .3); pop(10.36, .35); ding(10.4, .1)
pop(12.0, .3); pop(13.04, .3)
pop(14.88, .3); pop(15.54, .35); jingle(15.6, .1)
click(17.0, .3); boom(17.96, .3); pop(17.96, .35); swish(18.84, .3)
for k in range(8): pop(20.32 + k*.07, .18)
jingle(20.5, .12); pop(22.2, .35); boom(22.2, .3)
pop(22.98, .3); boom(23.84, .4); pop(23.84, .3)
pop(26.34, .35); ding(26.4, .12)
# «Jingle Bells» (народная мелодия 1857) — гармошка, тихо под голосом
def reed(f, d):
    n = int(d*SR); t = np.arange(n)/SR
    w = np.sign(np.sin(2*np.pi*f*t))*0.4 + np.sin(2*np.pi*f*t) + 0.3*np.sin(2*np.pi*2*f*t)
    return lp(w, 3000)*np.minimum(1, t/0.03)*np.exp(-t/0.9)*(1 + 0.15*np.sin(2*np.pi*5.5*t))
E, D, C, G, F = 659.25, 587.33, 523.25, 783.99, 698.46
mel = [(E,1),(E,1),(E,2),(E,1),(E,1),(E,2),(E,1),(G,1),(C,1.5),(D,.5),(E,4),(F,1),(F,1),(F,1.5),(F,.5),(F,1),(E,1),(E,1),(E,.5),(E,.5),(E,1),(D,1),(D,1),(E,1),(D,2),(G,2)]
bt = 0.22; t0 = 26.6
for f, d in mel:
    if t0 > 35.5: break
    add(reed(f/2, d*bt*1.1), t0, .1); t0 += d*bt
t0 = 26.6
while t0 < 35.5:
    jingle(t0, .05); t0 += bt*2
pop(28.96, .3); pop(30.48, .3); jingle(30.5, .14)
pop(31.66, .35); boom(32.54, .3); pop(32.54, .3)
pop(34.8, .3); pop(35.22, .3)
pop(36.16, .35); ding(36.3, .18); jingle(36.3, .12)
sr, v = wavfile.read('vo.wav'); v = v.astype(np.float64)/32768; v /= np.abs(v).max()
vb = np.zeros(N); i = int(VO_OFF*SR); j = min(N, i + len(v)); vb[i:j] = v[:j-i]*0.85
env = lp(np.abs(vb), 8, 2); duck = 1 - 0.55*np.clip(env*6, 0, 1)
out = mix*duck + vb
out = np.tanh(out*1.1)/np.tanh(1.1); out /= np.abs(out).max()/0.95
wavfile.write('mix.wav', SR, (np.stack([out, out], 1)*32767).astype(np.int16))
print('ok')
