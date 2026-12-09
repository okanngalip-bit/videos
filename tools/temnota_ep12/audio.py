import numpy as np, json
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
DUR = 51.0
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
for (c, w, h) in [(2.0, 1.5, 0.4), (21.6, 2.0, 0.6), (26.0, 2.0, 0.6), (37.3, 1.2, 1.0), (42.0, 2.0, 0.9), (45.4, 1.0, 1.2)]:
    swell += h*np.exp(-((tt - c)/w)**2)
swell *= 1 - smoothstep((tt - 46.0)/1.0)
swell *= smoothstep(tt/1.2)
drone = (np.sin(2*np.pi*55*tt) + 0.7*np.sin(2*np.pi*58.3*tt + 1) + 0.4*np.sin(2*np.pi*82.4*tt) + 0.25*np.sin(2*np.pi*110.5*tt*(1 + 0.002*np.sin(tt*0.7))))
drone *= 0.6 + 0.4*np.sin(2*np.pi*0.13*tt)
air = bp(rng.normal(0, 1, N), 200, 900)*0.6
mix += (drone*0.05 + air*0.05)*swell
eerie = np.sin(2*np.pi*(1244 + 15*np.sin(tt*2.1))*tt)*0.012
mask = smoothstep((tt-23.6)/2)*(1-smoothstep((tt-29.6)/0.4)) + smoothstep((tt-33)/2)*(1-smoothstep((tt-46)/0.4))
mix += eerie*mask

# ---- dying flare at the start ----
hiss = hp(rng.normal(0, 1, N), 2500)*0.5 + bp(rng.normal(0, 1, N), 600, 2000)*0.4
fp = np.clip(1 - tt/2.4, 0, 1)*(0.6 + 0.4*np.abs(np.sin(tt*23)))
mix += hiss*fp*0.05

# ---- lighter: flint click + soft flame hiss while lit ----
def click(t0, g=0.5):
    n = int(0.05*SR); s = hp(rng.normal(0, 1, n), 1500)*np.exp(-np.arange(n)/SR/0.006)
    add(s, t0, g)
click(8.1, 0.3); click(8.5, 0.6)
flame = bp(rng.normal(0, 1, N), 300, 1500)*0.5
fl_on = smoothstep((tt - 8.5)/0.1)*(1 - smoothstep((tt - 45.5)/0.2))
mix += flame*fl_on*0.012
# lighter blown out
n = int(0.6*SR); add(bp(rng.normal(0, 1, n), 200, 2500)*np.exp(-np.arange(n)/SR/0.15), 45.45, 0.35)

# ---- heartbeat ----
def beat(t0, g=1.0):
    n = int(0.25*SR); t = np.arange(n)/SR
    s = np.sin(2*np.pi*48*t)*np.exp(-t/0.06) + 0.6*np.sin(2*np.pi*40*(t-0.13))*np.exp(-np.maximum(0, t-0.13)/0.06)*(t > 0.13)
    add(lp(s, 200), t0, 0.5*g)
for a, b in ((18.8, 23.4), (39.6, 45.3)):
    t = a
    while t < b:
        beat(t, 0.7 + 0.5*(t-a)/(b-a)); t += max(0.42, 0.85 - (t-a)*0.07)

# ---- whooshes on scene changes ----
def whoosh(t0, d, g, f0=300, f1=3000):
    n = int(d*SR); t = np.arange(n)/SR
    x = rng.normal(0, 1, n)
    env = np.sin(np.pi*t/d)**2
    add(bp(x, f0, f1)*env, t0, g)
for c in (5.6, 10.0, 13.8, 18.6, 23.6, 29.6, 32.6, 39.4):
    whoosh(c - 0.35, 0.7, 0.12, 200, 1500)
whoosh(30.1, 0.5, 0.3, 300, 4000)

# ---- impact boom ----
def boom(t0, g=1.0, dur=1.8):
    n = int(dur*SR); t = np.arange(n)/SR
    f = 80*np.exp(-t*1.6) + 30
    ph = 2*np.pi*np.cumsum(f)/SR
    s = np.sin(ph)*np.exp(-t/0.6) + lp(rng.normal(0, 1, n), 1500)*np.exp(-t/0.12)*0.8
    add(np.tanh(s*1.6)*0.8, t0, g)
boom(21.66, 0.4, 1.6)
boom(37.35, 0.7, 2.0)
boom(45.35, 0.9, 2.4)

# ---- reverse swells before scares ----
for t0, d in ((20.3, 1.3), (36.0, 1.3), (44.0, 1.3)):
    n = int(d*SR); t = np.arange(n)/SR
    rs = (bp(rng.normal(0, 1, n), 300, 3000)*0.6 + np.sin(2*np.pi*233*t)*0.3 + np.sin(2*np.pi*247*t)*0.3)*(t/d)**3
    add(rs, t0, 0.3)

# ---- shadow sliding on the floor: wet scrape; climbing the door ----
n = int(5.0*SR); t = np.arange(n)/SR
scr = lp(rng.normal(0, 1, n), 900)*(0.6 + 0.4*np.sin(2*np.pi*3.3*t))*np.sin(np.pi*t/5.0)
add(scr, 23.9, 0.22)
n = int(2.2*SR); t = np.arange(n)/SR
add(lp(rng.normal(0, 1, n), 700)*np.sin(np.pi*t/2.2), 33.0, 0.2)

# ---- footsteps (gosha lunges) ----
def step(t0, g=0.4):
    n = int(0.3*SR); tt2 = np.arange(n)/SR
    s = lp(rng.normal(0, 1, n), 700)*np.exp(-tt2/0.03) + np.sin(2*np.pi*70*tt2)*np.exp(-tt2/0.05)
    add(reverb(s, 0.4), t0, g)
step(30.35, 0.5); step(30.7, 0.45)

# ---- metal bolt sliding + clank ----
n = int(0.45*SR); t = np.arange(n)/SR
add(bp(rng.normal(0, 1, n), 1500, 5000)*(0.5 + 0.5*np.sin(2*np.pi*40*t))*0.5, 37.15, 0.35)
n = int(0.6*SR); t = np.arange(n)/SR
clank = (np.sin(2*np.pi*620*t) + 0.6*np.sin(2*np.pi*1480*t) + 0.4*np.sin(2*np.pi*2310*t))*np.exp(-t/0.12)
add(reverb(clank, 0.4), 37.6, 0.35)

# ---- door creak ----
n = int(2.0*SR); t = np.arange(n)/SR
f = 180 + 70*np.sin(2*np.pi*0.7*t) + 30*np.sin(2*np.pi*5.3*t)
cr = np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.5
cr = bp(cr, 300, 3000)*np.sin(np.pi*t/2.0)**0.5
add(reverb(cr, 0.5), 39.6, 0.12)

# ---- whispering from the doorway ----
n = int(4.0*SR); t = np.arange(n)/SR
w = bp(rng.normal(0, 1, n), 2500, 7000)*(0.5 + 0.5*np.sin(2*np.pi*1.3*t))*np.minimum(1, t/0.8)*np.minimum(1, (4.0 - t)/0.3)
add(w, 41.4, 0.05)

# ---- typewriter on end card ----
txt_n = len("ПРОДОЛЖЕНИЕ СЛЕДУЕТ…")
for i in range(txt_n):
    n = int(0.03*SR); s = hp(rng.normal(0, 1, n), 2000)*np.exp(-np.arange(n)/SR/0.005)
    add(s, 46.9 + i*1.2/txt_n, 0.18)

# ---- voices ----
T = json.load(open('timing.json'))
voice_bus = np.zeros(N)
for L in T:
    sr, a = wavfile.read(f"vo/{L['file']}.wav")
    a = a.astype(np.float64)/32768
    a /= np.abs(a).max() + 1e-9
    g = 0.78
    if L['spk'] == 'narr':
        a = reverb(a, 0.2)
    elif L['file'] in ('02_girl', '04_vovan', '05_girl', '09_vovan'):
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
