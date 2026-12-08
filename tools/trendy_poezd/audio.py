import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100; DUR = 36.2; N = int(SR*DUR); VO_OFF = 0.4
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

# light music bed: pentatonic plucks + soft pad (Japanese-ish), 100 bpm
bpm = 100; beat = 60/bpm
scale = [293.66, 329.63, 392.0, 440.0, 493.88, 587.33]
pattern = [0, 2, 3, 5, 3, 2, 4, 1]
def pluck(f, d=0.5):
    n = int(d*SR); t = np.arange(n)/SR
    return (np.sin(2*np.pi*f*t) + 0.3*np.sin(2*np.pi*2*f*t))*np.exp(-t/0.18)
k = 0; t = 0.3
while t < DUR - 1.0:
    add(pluck(scale[pattern[k % 8]]), t, 0.05)
    if k % 4 == 0: add(pluck(scale[pattern[k % 8]]/2, 0.9), t, 0.05)
    k += 1; t += beat/2
pad = (np.sin(2*np.pi*146.83*tt) + np.sin(2*np.pi*220*tt)*0.7 + np.sin(2*np.pi*293.66*tt)*0.4)*0.02
pad *= ss(tt/1.5)*(1 - ss((tt - (DUR - 1.2))/1.2))
mix += pad
# soft kick on beats
def kick():
    n = int(0.25*SR); t = np.arange(n)/SR
    return np.sin(2*np.pi*(55 + 60*np.exp(-t*30))*t)*np.exp(-t/0.08)
t = 0.3
while t < DUR - 1.0:
    add(kick(), t, 0.08); t += beat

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

cuts = [5.3, 10.9, 14.7, 16.3, 20.7, 26.5, 31.8]
for c in cuts: whoosh(c - 0.2)
pop(2.4); pop(3.6, 0.3)
chime_station(5.6); pop(5.6)
door(12.75); pop(13.0, 0.3)
boom(14.8, 0.6); boom(15.5, 0.4)
for c in (16.5, 17.45, 18.6): ding(c, 0.15); pop(c, 0.2)
pop(23.0, 0.3)
r = np.random.default_rng(9)
for i in range(16): click(20.8 + i*0.36 + r.uniform(0, 0.2), 0.2)
pop(28.9, 0.3)
# bus: engine rumble + brakes hiss
n = int(1.6*SR); t = np.arange(n)/SR
add(lp(rng.normal(0, 1, n), 200)*0.8*np.minimum(1, t/0.4)*np.exp(-np.maximum(0, t - 0.9)/0.3), 30.2, 0.35)
add(bp(rng.normal(0, 1, int(0.7*SR)), 3000, 8000)*np.exp(-np.arange(int(0.7*SR))/SR/0.25), 31.0, 0.2)
whoosh(32.2, 1.6, 0.35)  # bullet train
# wind in snow scene
wind = bp(rng.normal(0, 1, N), 300, 1200)*0.05*((tt > 26.5) & (tt < 31.8))
mix += wind

# voice
sr, v = wavfile.read('vo.wav'); v = v.astype(np.float64)/32768; v /= np.abs(v).max()
vb = np.zeros(N); i = int(VO_OFF*SR); j = min(N, i + len(v)); vb[i:j] = v[:j-i]*0.85
env = lp(np.abs(vb), 8, 2); duck = 1 - 0.55*np.clip(env*6, 0, 1)
out = mix*duck + vb
out = np.tanh(out*1.1)/np.tanh(1.1); out /= np.abs(out).max()/0.95
wavfile.write('mix.wav', SR, (np.stack([out, out], 1)*32767).astype(np.int16))
print('ok')
