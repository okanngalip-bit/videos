import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100; DUR = 38.0; N = int(SR*DUR); VO_OFF = 0.4
rng = np.random.default_rng(11)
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
bpm = 104; beat = 60/bpm
scale = [392.0, 440.0, 493.88, 587.33, 659.25, 783.99, 880.0]  # G A B D E G A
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
pad = (np.sin(2*np.pi*98.0*tt) + np.sin(2*np.pi*146.83*tt)*0.6 + np.sin(2*np.pi*196.0*tt)*0.4)*0.02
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
def squawk(t0, g=0.18, d=0.28):
    n = int(d*SR); t = np.arange(n)/SR
    f = 1400 + 900*np.sin(2*np.pi*9*t) + rng.uniform(-200, 200)
    add(np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR))*np.sin(np.pi*t/d)*(0.7 + 0.3*rng.normal(0, 1, n)), t0, g)
def crickets(t0, t1, g=0.05):
    t = t0
    while t < t1:
        n = int(0.05*SR); q = np.arange(n)/SR
        add(np.sin(2*np.pi*4500*q)*np.sin(np.pi*q/0.05), t, g); t += 0.12
def drone(t0, t1, g=0.05):
    n = int((t1 - t0)*SR); q = np.arange(n)/SR
    sig = (np.sin(2*np.pi*72*q) + 0.5*np.sin(2*np.pi*144*q + np.sin(2*np.pi*3*q)) + 0.3*lp(rng.normal(0, 1, n), 300))
    add(sig*ss(q/0.4)*ss((t1 - t0 - q)/0.4), t0, g)
CUTS = [4.25, 5.75, 8.25, 12.1, 14.35, 15.5, 17.95, 20.45, 22.6, 24.35, 26.65, 29.25, 32.05, 35.7]
for c in CUTS: whoosh(c - 0.2, g=0.2)
pop(1.65, .35); bang(3.76, .3); jingle(3.8, .12); pop(3.76, .35)
pop(4.36, .35); pop(4.92, .3)
pop(5.85, .35); ding(5.9, .1); pop(6.46, .3)
pop(8.39, .35); pop(10.35, .35); pop(11.0, .3); laugh(11.1, .6, .04)
pop(12.71, .3); pop(13.54, .35); ding(13.6, .1)
steps(14.4, 15.4, .12); pop(14.6, .3); splash(14.5, .9, .05)
click(16.05, .5); pop(15.9, .3); jingle(16.4, .12); pop(17.29, .4); ding(17.35, .15); jingle(17.4, .1)
pop(18.02, .3); drone(18.0, 20.4, .04); bang(19.9, .3); pop(19.9, .35)
drone(20.45, 22.6, .06); pop(20.65, .3); pop(20.94, .35); pop(21.66, .3)
boom(22.68, .3); pop(22.68, .35); ding(22.8, .15); jingle(23.0, .1)
pop(24.5, .35); jingle(24.56, .12); pop(24.56, .3); pop(25.91, .3)
pop(26.93, .35); boom(28.54, .25); pop(28.54, .35)
snip(29.5, .4); pop(29.85, .35); pop(30.93, .35); clang(30.95, .12)
pop(32.3, .35); pop(34.0, .35); bang(34.94, .25); jingle(35.0, .1)
pop(35.81, .35); ding(35.9, .18); jingle(36.2, .1)
sr, v = wavfile.read('vo.wav'); v = v.astype(np.float64)/32768; v /= np.abs(v).max()
vb = np.zeros(N); i = int(VO_OFF*SR); j = min(N, i + len(v)); vb[i:j] = v[:j-i]*0.85
env = lp(np.abs(vb), 8, 2); duck = 1 - 0.55*np.clip(env*6, 0, 1)
out = mix*duck + vb
out = np.tanh(out*1.1)/np.tanh(1.1); out /= np.abs(out).max()/0.95
wavfile.write('mix.wav', SR, (np.stack([out, out], 1)*32767).astype(np.int16))
print('ok')
