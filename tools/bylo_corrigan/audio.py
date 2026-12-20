import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100; DUR = 41.0; N = int(SR*DUR); VO_OFF = 0.4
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

V = lambda r: r/1.12 + VO_OFF   # сырое время озвучки -> время ролика
def drone(r0, r1, g=0.05, f0=92):
    t0, t1 = V(r0), V(r1); n = int((t1 - t0)*SR); t = np.arange(n)/SR
    s = np.sign(np.sin(2*np.pi*f0*t + 1.5*np.sin(2*np.pi*5*t)))*(0.6 + 0.4*np.sin(2*np.pi*23*t)) + 0.4*rng.normal(0, 1, n)
    e = np.clip(np.minimum(t, t[-1] - t)/0.2, 0, 1); add(lp(s, 420)*e, t0, g)
def boing(t0, g=0.2):
    n = int(0.5*SR); t = np.arange(n)/SR; add(np.sin(2*np.pi*(180 + 90*np.sin(2*np.pi*9*t)*np.exp(-t*5))*t)*np.exp(-t/0.14), t0, g)
def baa(t0, g=0.1):
    n = int(0.55*SR); t = np.arange(n)/SR; add(bp(np.sign(np.sin(2*np.pi*310*t + 2.2*np.sin(2*np.pi*8*t))), 500, 2300)*np.sin(np.pi*t/0.55), t0, g)
for c in [4.2, 6.02, 8.62, 11.95, 13.45, 15.4, 18.4, 21.3, 23.15, 25.66, 27.15, 28.65, 29.8, 30.74, 33.67, 34.83, 37.87, 40.71, 43.1]: whoosh(V(c) - 0.2, g=0.2)
drone(-0.4, 4.2); drone(18.4, 21.3, 0.07, 104); drone(21.3, 25.66, 0.03); drone(25.66, 29.8, 0.055); drone(43.1, 44.6, 0.03)
pop(V(2.1), .35); boom(V(3.34), .5); pop(V(3.34), .35); pop(V(4.3), .3); pop(V(4.4), .2); ding(V(5.3), .15)
pop(V(6.2), .3); pop(V(7.14), .35); horn(V(6.6), .03)
pop(V(8.75), .35); ding(V(8.8), .12)
for k in range(12): tick(V(10.1 + k*.125), .1)
pop(V(10.55), .25); pop(V(11.15), .25); bang(V(12.7), .2); boom(V(12.75), .5)
boom(V(14.45), .45); boing(V(14.5)); boing(V(14.95), .12); pop(V(17.1), .3); pop(V(17.65), .35)
pop(V(18.55), .3); pop(V(19.4), .35); pop(V(20.5), .3)
splash(V(21.6), .8, .08); boom(V(22.1), .45); pop(V(22.1), .3); pop(V(23.92), .35); coin(V(23.95), .08)
for r in (24.65, 25.0, 25.35): bang(V(r), .14)
pop(V(24.75), .3); splash(V(25.8), 1.2, .08)
for k in range(9): tick(V(27.2 + k*.16), .14)
pop(V(27.55), .35); bang(V(29.15), .15); boing(V(29.2), .1)
ding(V(30.0), .2); pop(V(30.0), .35); baa(V(30.45)); pop(V(32.2), .3); pop(V(32.95), .35)
for k in range(8): tick(V(33.7 + k*.14), .14)
boom(V(35.5), .4); pop(V(35.5), .3); pop(V(36.5), .3); ding(V(36.88), .22); pop(V(36.88), .35)
n = int((V(40.71) - V(37.87))*SR); e = np.clip(np.minimum(np.arange(n), n - np.arange(n))/SR/0.25, 0, 1)
add(bp(rng.normal(0, 1, n), 500, 2200)*e*(0.7 + 0.3*np.sin(np.arange(n)/SR*9)), V(37.87), .10)   # crowd roar
pop(V(38.95), .35); pop(V(39.9), .35); jingle(V(38.0), .1); horn(V(38.1), .03)
for r in (41.0, 41.4, 41.8): click(V(r), .12)
pop(V(42.2), .35); ding(V(42.75), .18); pop(V(43.2), .35); ding(V(43.3), .18); jingle(V(43.3), .1)
# voice
sr, v = wavfile.read('vo.wav'); v = v.astype(np.float64)/32768; v /= np.abs(v).max()
vb = np.zeros(N); i = int(VO_OFF*SR); j = min(N, i + len(v)); vb[i:j] = v[:j-i]*0.85
env = lp(np.abs(vb), 8, 2); duck = 1 - 0.55*np.clip(env*6, 0, 1)
out = mix*duck + vb
out = np.tanh(out*1.1)/np.tanh(1.1); out /= np.abs(out).max()/0.95
wavfile.write('mix.wav', SR, (np.stack([out, out], 1)*32767).astype(np.int16))
print('ok')
