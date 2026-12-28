import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100; DUR = 39.6; N = int(SR*DUR); VO_OFF = 0.4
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
CUTS = [3.15, 4.45, 7.35, 11.05, 12.95, 15.95, 19.3, 22.5, 24.75, 27.75, 30.1, 33.05, 34.95, 36.95]
for c in CUTS: whoosh(c - 0.2, g=0.2)
flaps(0.1, 3.1, .1); pop(1.56, .35); pop(2.71, .35); ding(2.75, .12)
pop(3.23, .35); pop(3.7, .3)
pop(4.5, .35); pop(5.24, .3); steps(4.5, 7.3, 0.2, .1)
pop(7.4, .35); pop(9.29, .35); boom(10.09, .3); pop(10.09, .35)
pop(11.15, .35); pop(11.96, .3)
for b in (13.2, 13.75, 14.3, 14.8, 15.3): boom(b, .5)
pop(14.69, .35); bang(15.0, .25)
pop(16.48, .35); pop(17.45, .35); ding(17.5, .12)
pop(19.42, .3); pop(20.22, .35); bang(21.76, .15); pop(21.76, .35)
flaps(22.6, 24.7, .14); pop(22.95, .3); pop(23.73, .35)
t = 23.73
while t < 24.7: bang(t, .22); t += 0.2
bang(24.86, .4); pop(24.86, .35); flaps(24.9, 27.7, .1); pop(25.84, .3); pop(26.58, .3)
pop(28.2, .35)
for k in range(8): tick(28.0 + k*0.15, .2)
flaps(28.6, 29.6, .1); pop(29.7, .35); ding(29.75, .15)
pop(30.63, .35); pop(31.65, .35); ding(31.7, .15)
pop(33.37, .35); pop(34.0, .3); ding(34.58, .2)
pop(35.69, .35); pop(36.27, .35)
flaps(37.0, 39.0, .08); pop(37.04, .35); ding(37.1, .18)
sr, v = wavfile.read('vo.wav'); v = v.astype(np.float64)/32768; v /= np.abs(v).max()
vb = np.zeros(N); i = int(VO_OFF*SR); j = min(N, i + len(v)); vb[i:j] = v[:j-i]*0.85
env = lp(np.abs(vb), 8, 2); duck = 1 - 0.55*np.clip(env*6, 0, 1)
out = mix*duck + vb
out = np.tanh(out*1.1)/np.tanh(1.1); out /= np.abs(out).max()/0.95
wavfile.write('mix.wav', SR, (np.stack([out, out], 1)*32767).astype(np.int16))
print('ok')
