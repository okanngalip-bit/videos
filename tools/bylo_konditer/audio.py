import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100; DUR = 41.9; N = int(SR*DUR); VO_OFF = 0.4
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
scale = [293.66, 349.23, 392.0, 440.0, 523.25, 587.33, 698.46]  # D minor pentatonic-ish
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
def bark(t0, g=0.25):
    for d in (0, 0.22):
        n = int(0.14*SR); t = np.arange(n)/SR
        f = 420 + 300*np.exp(-t*20)
        add(np.tanh(4*np.sin(2*np.pi*np.cumsum(f)/SR))*np.sin(np.pi*t/0.14)*0.6 + bp(rng.normal(0, 1, n), 400, 2500)*np.sin(np.pi*t/0.14)*0.4, t0 + d, g)
def steps(t0, t1, dt=0.25, g=0.12):
    t = t0
    while t < t1:
        n = int(0.08*SR); add(lp(rng.normal(0, 1, n), 700)*np.exp(-np.arange(n)/SR/0.02), t, g); t += dt
def drone(t0, t1, g=0.05):
    n = int((t1 - t0)*SR); q = np.arange(n)/SR
    sig = (np.sin(2*np.pi*72*q) + 0.5*np.sin(2*np.pi*144*q + np.sin(2*np.pi*3*q)) + 0.3*lp(rng.normal(0, 1, n), 300))
    add(sig*ss(q/0.4)*ss((t1 - t0 - q)/0.4), t0, g)
def tick(t0, g=0.2):
    n = int(0.04*SR); add(hp(rng.normal(0, 1, n), 4000)*np.exp(-np.arange(n)/SR/0.006), t0, g)

def flaps(t0, t1, g=0.12):
    t = t0
    while t < t1:
        n = int(0.07*SR); add(bp(rng.normal(0, 1, n), 300, 2500)*np.sin(np.pi*np.arange(n)/n), t, g); t += 0.11
CUTS = [3.2, 4.7, 7.8, 12.55, 17.65, 18.85, 22.1, 24.75, 28.9, 31.05, 34.25, 36.6, 39.7]
for c in CUTS: whoosh(c - 0.2, g=0.2)
pop(1.82, .35); boom(1.82, .2); pop(2.66, .35)
pop(3.26, .35)
pop(4.72, .35); pop(5.54, .35); ding(5.55, .12)
bang(8.34, .3); boom(8.4, .2); click(8.6, .3); click(8.9, .3); pop(9.78, .35); steps(10.7, 12.3, 0.25, .12); pop(11.35, .35)
pop(13.5, .35); coin(13.55, .2); pop(15.32, .3); pop(16.53, .35); ding(16.6, .12)
pop(18.16, .4); boom(18.16, .2)
pop(19.34, .3); boom(20.89, .35); pop(20.92, .35); ding(21.0, .15)
pop(22.91, .3); boom(23.2, .3); pop(23.2, .35); coin(23.25, .2)
pop(24.94, .35); waves_part = None; pop(27.78, .35); ding(27.8, .12)
boom(29.06, .6); boom(29.7, .55); boom(30.3, .45); pop(30.36, .35)
steps(31.3, 33.2, 0.2, .14); pop(31.53, .35); bang(33.29, .5); boom(33.3, .5); pop(33.73, .35)
drone(34.3, 36.6, .04); pop(34.67, .3); pop(35.38, .35)
pop(38.66, .35); coin(37.5, .2); coin(38.0, .2); coin(38.7, .25); ding(38.7, .15)
pop(39.75, .35); ding(40.0, .18)
sr, v = wavfile.read('vo.wav'); v = v.astype(np.float64)/32768; v /= np.abs(v).max()
vb = np.zeros(N); i = int(VO_OFF*SR); j = min(N, i + len(v)); vb[i:j] = v[:j-i]*0.85
env = lp(np.abs(vb), 8, 2); duck = 1 - 0.55*np.clip(env*6, 0, 1)
out = mix*duck + vb
out = np.tanh(out*1.1)/np.tanh(1.1); out /= np.abs(out).max()/0.95
wavfile.write('mix.wav', SR, (np.stack([out, out], 1)*32767).astype(np.int16))
print('ok')
