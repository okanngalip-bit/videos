import numpy as np, json
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
DUR = 52.0
N = int(SR*DUR)
rng = np.random.default_rng(3)
mix = np.zeros(N)
tt = np.arange(N)/SR

def lp(x, f, o=4): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=4): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b, o=4): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)

def add(sig, t0, gain=1.0):
    i = int(t0*SR)
    j = min(N, i + len(sig))
    if j > i: mix[i:j] += sig[:j-i]*gain

def env_ad(n, a, d):
    t = np.arange(n)/SR
    return np.minimum(1, t/max(a, 1e-4)) * np.exp(-np.maximum(0, t-a)/d)

def smoothstep(x): x = np.clip(x, 0, 1); return x*x*(3-2*x)

IR = rng.normal(0, 1, int(SR*1.2)) * np.exp(-np.arange(int(SR*1.2))/SR/0.35)
IR = lp(IR, 5000); IR /= np.abs(IR).sum()**0.5 * 6

def reverb(x, wet=0.3):
    y = fftconvolve(x, IR)[:len(x) + len(IR)]
    out = np.zeros(len(y)); out[:len(x)] += x
    return out + wet*y

# ---- drone / music ----
swell = np.ones(N)*0.5
for (c, w, h) in [(4.2, 1.0, 0.5), (16.5, 2.0, 0.5), (23.5, 1.5, 0.9), (32.8, 1.5, 0.9), (46.0, 1.6, 1.0)]:
    swell += h*np.exp(-((tt - c)/w)**2)
swell *= 1 - smoothstep((tt - 48.4)/1.4)
swell *= smoothstep(tt/1.2)
drone = (np.sin(2*np.pi*55*tt) + 0.7*np.sin(2*np.pi*58.3*tt + 1) + 0.4*np.sin(2*np.pi*82.4*tt) + 0.25*np.sin(2*np.pi*110.5*tt*(1 + 0.002*np.sin(tt*0.7))))
drone *= 0.6 + 0.4*np.sin(2*np.pi*0.13*tt)
air = bp(rng.normal(0, 1, N), 200, 900)*0.6
mix += (drone*0.05 + air*0.05)*swell
eerie = np.sin(2*np.pi*(1244 + 15*np.sin(tt*2.1))*tt)*0.012
mask = (smoothstep((tt-15)/2)*(1-smoothstep((tt-28)/0.6)) + smoothstep((tt-32.6)/1)*(1-smoothstep((tt-38.4)/0.6))
        + smoothstep((tt-41)/2)*(1-smoothstep((tt-48)/0.4)))
mix += eerie*mask

# ---- flare hiss (flare lies on the floor all episode, sputters at the end) ----
def flare_power(t):
    p = np.ones_like(t)
    m = t >= 46.4
    base = 1 - 0.75*smoothstep((t[m]-46.4)/1.6)
    p[m] = base*(0.6 + 0.4*np.abs(np.sin(t[m]*21))*np.where((np.floor(t[m]*13) % 4) > 0, 1, 0.3))
    p[t >= 48.3] = 0
    return p
hiss = hp(rng.normal(0, 1, N), 2500)*0.5 + bp(rng.normal(0, 1, N), 600, 2000)*0.4
crackle = (rng.random(N) > 0.9993)*rng.normal(0, 1, N)*3
hiss = hiss + lp(crackle, 6000)
hiss_gain = flare_power(tt)*0.04
for a, b, g in [(0, 5.8, 1.5), (14.8, 23.4, 1.3), (38.4, 48.3, 1.5)]:
    hiss_gain *= np.where((tt >= a) & (tt < b), g, 1)
mix += hiss*hiss_gain

# ---- heartbeat ----
def beat(t0, g=1.0):
    n = int(0.25*SR); t = np.arange(n)/SR
    s = np.sin(2*np.pi*48*t)*np.exp(-t/0.06) + 0.6*np.sin(2*np.pi*40*(t-0.13))*np.exp(-np.maximum(0, t-0.13)/0.06)*(t > 0.13)
    add(lp(s, 200), t0, 0.5*g)
t = 20.0
while t < 27.6:
    beat(t, 0.7 + 0.5*(t-20)/7.6); t += max(0.45, 0.85 - (t-20)*0.05)
t = 41.5
while t < 47.8:
    beat(t, 0.7 + 0.5*(t-41.5)/6); t += max(0.42, 0.8 - (t-41.5)*0.06)

# ---- whooshes on scene changes ----
def whoosh(t0, d, g, f0=300, f1=3000):
    n = int(d*SR); t = np.arange(n)/SR
    x = rng.normal(0, 1, n)
    env = np.sin(np.pi*t/d)**2
    add(bp(x, f0, f1)*env, t0, g)
for c in (5.8, 10.6, 14.8, 20.0, 27.8, 38.4):
    whoosh(c - 0.35, 0.7, 0.12, 200, 1500)
whoosh(23.1, 0.5, 0.25, 300, 4000)
whoosh(30.1, 0.5, 0.3, 300, 4000)
whoosh(32.3, 0.5, 0.25, 300, 4000)

# ---- impact boom ----
def boom(t0, g=1.0, dur=1.8):
    n = int(dur*SR); t = np.arange(n)/SR
    f = 80*np.exp(-t*1.6) + 30
    ph = 2*np.pi*np.cumsum(f)/SR
    s = np.sin(ph)*np.exp(-t/0.6) + lp(rng.normal(0, 1, n), 1500)*np.exp(-t/0.12)*0.8
    add(np.tanh(s*1.6)*0.8, t0, g)
boom(4.2, 0.35, 1.4)
boom(23.5, 0.6, 2.0)
boom(32.75, 0.7, 2.0)
boom(46.0, 0.85, 2.2)
boom(47.9, 0.6, 2.5)

# ---- reverse swells before scares ----
for t0, d in ((22.1, 1.4), (44.6, 1.4), (31.6, 1.0)):
    n = int(d*SR); t = np.arange(n)/SR
    rs = (bp(rng.normal(0, 1, n), 300, 3000)*0.6 + np.sin(2*np.pi*233*t)*0.3 + np.sin(2*np.pi*247*t)*0.3)*(t/d)**3
    add(rs, t0, 0.3)

# ---- whispering air around the shadow ----
for a, b in ((23.4, 27.8), (32.6, 38.4)):
    n = int((b - a)*SR); t = np.arange(n)/SR
    w = bp(rng.normal(0, 1, n), 2500, 7000)*(0.5 + 0.5*np.sin(2*np.pi*0.9*t))*np.minimum(1, t/0.5)*np.minimum(1, (b - a - t)/0.5)
    add(w, a, 0.035)

# ---- footsteps ----
def step(t0, g=0.4):
    n = int(0.3*SR); tt2 = np.arange(n)/SR
    s = lp(rng.normal(0, 1, n), 700)*np.exp(-tt2/0.03) + np.sin(2*np.pi*70*tt2)*np.exp(-tt2/0.05)
    add(reverb(s, 0.4), t0, g)
step(30.6, 0.5); step(30.95, 0.4)        # girl lunges
for k in (13.7, 14.3): step(k, 0.2)       # gosha shifts

# ---- shadow peeling off the floor: slow wet scrape ----
n = int(3.0*SR); t = np.arange(n)/SR
scr = lp(rng.normal(0, 1, n), 900)*(0.6 + 0.4*np.sin(2*np.pi*3.3*t))*np.sin(np.pi*t/3.0)
add(scr, 41.9, 0.25)

# ---- typewriter on end card ----
txt_n = len("ПРОДОЛЖЕНИЕ СЛЕДУЕТ…")
for i in range(txt_n):
    n = int(0.03*SR); s = hp(rng.normal(0, 1, n), 2000)*np.exp(-np.arange(n)/SR/0.005)
    add(s, 48.6 + i*1.2/txt_n, 0.18)

# ---- voices ----
T = json.load(open('timing.json'))
voice_bus = np.zeros(N)
for L in T:
    sr, a = wavfile.read(f"vo/{L['file']}.wav")
    a = a.astype(np.float64)/32768
    a /= np.abs(a).max() + 1e-9
    g = 0.78
    if L['spk'] == 'shadow':
        d = int(0.023*SR)
        dbl = np.concatenate([np.zeros(d), a])[:len(a)]
        a = reverb(lp(a*0.75 + dbl*0.5, 4500), 0.7); a /= np.abs(a).max() + 1e-9; g = 0.85
    elif L['spk'] == 'narr':
        a = reverb(a, 0.2)
    elif L['file'] in ('01_vovan', '03_girl', '06_vovan'):
        a = reverb(a, 0.15); g = 0.92
    else:
        a = reverb(a, 0.15)
    i = int(L['start']*SR); j = min(N, i + len(a))
    voice_bus[i:j] += a[:j-i]*g

# duck everything under voice
venv = np.abs(voice_bus)
venv = lp(venv, 8, 2)
duck = 1 - 0.5*np.clip(venv*6, 0, 1)
out = mix*duck + voice_bus
out = np.tanh(out*1.1)/np.tanh(1.1)
out /= np.abs(out).max()/0.95
# stereo with slight width on ambience
st = np.stack([out, out], 1)
wavfile.write('mix.wav', SR, (st*32767).astype(np.int16))
print('ok', out.shape)
