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
for (c, w, h) in [(11.7, 1.0, 0.6), (21.6, 1.5, 0.8), (31.55, 1.5, 1.0), (46.4, 1.6, 1.0)]:
    swell += h*np.exp(-((tt - c)/w)**2)
swell *= 1 - smoothstep((tt - 50.5)/1.4)
swell *= smoothstep(tt/1.2)
drone = (np.sin(2*np.pi*55*tt) + 0.7*np.sin(2*np.pi*58.3*tt + 1) + 0.4*np.sin(2*np.pi*82.4*tt) + 0.25*np.sin(2*np.pi*110.5*tt*(1 + 0.002*np.sin(tt*0.7))))
drone *= 0.6 + 0.4*np.sin(2*np.pi*0.13*tt)
air = bp(rng.normal(0, 1, N), 200, 900)*0.6
mix += (drone*0.05 + air*0.05)*swell
# high eerie tone in tense parts
eerie = np.sin(2*np.pi*(1244 + 15*np.sin(tt*2.1))*tt)*0.012
mask = smoothstep((tt-9.5)/1.5)*(1-smoothstep((tt-22)/0.5)) + smoothstep((tt-41.5)/2)*(1-smoothstep((tt-48)/0.4))
mix += eerie*mask

# ---- flare hiss ----
def flare_power(t):
    p = np.zeros_like(t)
    p[(t < 18.2)] = 1
    m = (t >= 18.2) & (t < 22.2)
    base = 1 - smoothstep((t[m]-18.2)/3.6)
    flick = 0.55 + 0.45*np.abs(np.sin(t[m]*23))*np.where((np.floor(t[m]*14) % 5) > 0, 1, 0.2)
    p[m] = base*flick
    m2 = (t >= 27.75) & (t < 48.3)
    p[m2] = smoothstep((t[m2]-27.75)/0.25)
    p[t >= 48.3] = 0
    return p
hiss = hp(rng.normal(0, 1, N), 2500)*0.5 + bp(rng.normal(0, 1, N), 600, 2000)*0.4
crackle = (rng.random(N) > 0.9993)*rng.normal(0, 1, N)*3
hiss = hiss + lp(crackle, 6000)
hiss_gain = flare_power(tt)*0.05
# closeups louder
for a, b, g in [(5, 9.2, 1.6), (27.6, 31, 1.8), (41.3, 48.3, 1.3)]:
    hiss_gain *= np.where((tt >= a) & (tt < b), g, 1)
mix += hiss*hiss_gain

# ---- heartbeat ----
def beat(t0, g=1.0):
    n = int(0.25*SR); t = np.arange(n)/SR
    s = np.sin(2*np.pi*48*t)*np.exp(-t/0.06) + 0.6*np.sin(2*np.pi*40*(t-0.13))*np.exp(-np.maximum(0, t-0.13)/0.06)*(t > 0.13)
    add(lp(s, 200), t0, 0.5*g)
t = 13.2
while t < 21.8:
    beat(t, 0.8 + 0.4*(t-13)/9); t += max(0.45, 0.85 - (t-13.2)*0.05)
t = 41.5
while t < 47.6:
    beat(t, 0.7 + 0.5*(t-41.5)/6); t += max(0.42, 0.8 - (t-41.5)*0.06)

# ---- knocks on vent ----
def knock(t0):
    n = int(0.6*SR); t = np.arange(n)/SR
    s = (np.sin(2*np.pi*190*t)*0.8 + np.sin(2*np.pi*437*t)*0.5 + np.sin(2*np.pi*1210*t)*0.25)*np.exp(-t/0.09)
    s += rng.normal(0, 1, n)*np.exp(-t/0.008)*0.6
    add(reverb(s, 0.5), t0, 0.55)
for k in (22.8, 23.3, 23.8): knock(k)

# ---- whooshes ----
def whoosh(t0, d, g, f0=300, f1=3000):
    n = int(d*SR); t = np.arange(n)/SR
    x = rng.normal(0, 1, n)
    env = np.sin(np.pi*t/d)**2
    y = bp(x, f0, f1)*env
    add(y, t0, g)
for c in (5.0, 9.2, 13.1, 17.2, 35.0, 41.3):
    whoosh(c - 0.35, 0.7, 0.12, 200, 1500)
whoosh(27.7, 0.5, 0.35, 800, 8000)   # relight burst
whoosh(30.0, 0.6, 0.4, 300, 4000)    # throw
whoosh(31.0, 0.5, 0.25, 200, 2000)   # camera whip

# ---- impact boom ----
def boom(t0, g=1.0, dur=1.8):
    n = int(dur*SR); t = np.arange(n)/SR
    f = 80*np.exp(-t*1.6) + 30
    ph = 2*np.pi*np.cumsum(f)/SR
    s = np.sin(ph)*np.exp(-t/0.6) + lp(rng.normal(0, 1, n), 1500)*np.exp(-t/0.12)*0.8
    add(np.tanh(s*1.6)*0.8, t0, g)
boom(31.55, 0.9)
boom(11.65, 0.45, 1.4)
boom(21.75, 0.6, 2.2)   # darkness drop
boom(46.4, 0.85, 2.2)
boom(47.9, 0.6, 2.5)

# ---- reverse swell before shadow eyes ----
n = int(1.4*SR); t = np.arange(n)/SR
rs = (bp(rng.normal(0, 1, n), 300, 3000)*0.6 + np.sin(2*np.pi*233*t)*0.3 + np.sin(2*np.pi*247*t)*0.3)*(t/1.4)**3
add(rs, 45.0, 0.35)
n = int(1.0*SR); t = np.arange(n)/SR
add(((np.sin(2*np.pi*120*t)+np.sin(2*np.pi*127*t)) * bp(rng.normal(0, 1, n), 200, 2000)*0.5)*(t/1.0)**3, 10.65, 0.3)

# ---- screech ----
n = int(1.7*SR); t = np.arange(n)/SR
f = 900 + 600*np.sin(2*np.pi*7*t) + 500*t
ph = 2*np.pi*np.cumsum(f)/SR
sc = (np.sign(np.sin(ph))*0.5 + np.sin(ph*1.5)*0.4 + bp(rng.normal(0, 1, n), 1500, 6000)*0.6)
sc = np.tanh(sc*2)*np.minimum(1, t/0.03)*np.exp(-t/0.7)
add(reverb(bp(sc, 400, 7000), 0.4), 31.62, 0.28)

# ---- scuttle clicks ----
t = 32.1
while t < 34.6:
    n = int(0.04*SR); s = hp(rng.normal(0, 1, n), 1500)*np.exp(-np.arange(n)/SR/0.006)
    add(s, t, 0.25 + 0.15*rng.random()); t += rng.uniform(0.04, 0.11)

# ---- copy step footsteps ----
def step(t0, g=0.4):
    n = int(0.3*SR); tt2 = np.arange(n)/SR
    s = lp(rng.normal(0, 1, n), 700)*np.exp(-tt2/0.03) + np.sin(2*np.pi*70*tt2)*np.exp(-tt2/0.05)
    add(reverb(s, 0.4), t0, g)
for k in (17.8, 18.9, 20.0, 21.0): step(k, 0.5)
for k in (13.5, 14.3, 15.2): step(k, 0.3)   # vovan backing away
# body drop from vent
step(36.3, 0.8); boom(36.32, 0.25, 0.6)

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
    if L['file'] == '04_gosha_vent':
        a = reverb(lp(a, 2200), 0.7); g = 0.8
    elif L['file'] == '02_copy':
        a = reverb(a, 0.35)
    elif L['file'] in ('01_vovan', '03_girl'):
        g = 0.9
    elif L['file'] == '07_narr':
        a = reverb(a, 0.2)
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
