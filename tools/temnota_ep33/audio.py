import numpy as np, json
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
T = json.load(open('timing.json'))
ST = {L['file']: L['start'] for L in T}
W = {(L['file'], w['w']): w['t'] for L in T for w in L['words']}
import render as R
END = R.END
DUR = R.DUR
N = int(SR*DUR)
rng = np.random.default_rng(33)
mix = np.zeros(N)
tt = np.arange(N)/SR

def lp(x, f, o=4): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=4): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b, o=4): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def add(sig, t0, gain=1.0):
    i = int(t0*SR); j = min(N, i + len(sig))
    if j > i: mix[i:j] += sig[:j-i]*gain
def smoothstep(x): x = np.clip(x, 0, 1); return x*x*(3-2*x)

IR = rng.normal(0, 1, int(SR*1.2)) * np.exp(-np.arange(int(SR*1.2))/SR/0.35)
IR = lp(IR, 5000); IR /= np.abs(IR).sum()**0.5 * 6
def reverb(x, wet=0.3):
    y = fftconvolve(x, IR)[:len(x) + len(IR)]
    out = np.zeros(len(y)); out[:len(x)] += x
    return out + wet*y

t_tilt, t_rel, t_free, t_eyes, t_drop = R.T_TILT, R.T_REL, R.T_FREE, R.T_EYES, R.T_DROP

# ---- drone / music ----
swell = np.ones(N)*0.55
for (c, w, h) in [(1.0, 1.4, 1.2), (ST['02_palych'] + 0.5, 1.6, 1.1), (t_tilt, 1.0, 1.4), (t_eyes, 1.5, 1.5), (ST['11_palych'] + 1, 1.6, 1.4), (t_drop + 1, 2.0, 1.8)]:
    swell += h*np.exp(-((tt - c)/w)**2)
swell *= 1 - smoothstep((tt - END)/0.6)
swell *= smoothstep(tt/0.3)
swell *= 1 - 0.45*np.exp(-((tt - (ST['08_narr'] + 1.4))/1.6)**2)   # a breath of calm before the ceiling
drone = (np.sin(2*np.pi*55*tt) + 0.7*np.sin(2*np.pi*58.3*tt + 1) + 0.4*np.sin(2*np.pi*82.4*tt) + 0.25*np.sin(2*np.pi*110.5*tt*(1 + 0.002*np.sin(tt*0.7))))
drone *= 0.6 + 0.4*np.sin(2*np.pi*0.13*tt)
air = bp(rng.normal(0, 1, N), 200, 900)*0.6
mix += (drone*0.05 + air*0.05)*swell
tens = sum(np.sin(2*np.pi*f*tt*(1 + 0.004*np.sin(tt*2.3 + f))) for f in (146.8, 155.6))*0.014
tens *= (0.6 + 0.4*np.sin(2*np.pi*2.0*tt))*(smoothstep(tt/2.0)*(1 - smoothstep((tt - END)/0.4)))
tens *= (1 - 0.5*smoothstep((tt - t_rel)/1.0) + 1.3*smoothstep((tt - t_eyes + 2)/3.0))
mix += tens
eerie = np.sin(2*np.pi*(1244 + 15*np.sin(tt*2.1))*tt)*0.012
eer = smoothstep((tt - 0.5)/0.5)*(1 - smoothstep((tt - END)/0.4))
mix += eerie*eer

# ---- heartbeat, faster as the shadows pull ----
def beat(t0, g=1.0):
    n = int(0.25*SR); t = np.arange(n)/SR
    s = np.sin(2*np.pi*48*t)*np.exp(-t/0.06) + 0.6*np.sin(2*np.pi*40*(t-0.13))*np.exp(-np.maximum(0, t-0.13)/0.06)*(t > 0.13)
    add(lp(s, 200), t0, 0.5*g)
t = 0.6
while t < END - 0.3:
    if t < t_rel: k = 0.8
    elif t < ST['09_girl']: k = 0.0
    else: k = np.clip((t - ST['09_girl'])/(END - ST['09_girl']), 0, 1)
    beat(t, 0.7 + 0.6*k); t += 0.85 - 0.42*k

def whoosh(t0, d, g, f0=300, f1=3000):
    n = int(d*SR); t = np.arange(n)/SR
    env = np.sin(np.pi*t/d)**2
    add(bp(rng.normal(0, 1, n), f0, f1)*env, t0, g)
for name in [L['file'] for L in T[1:]]:
    whoosh(ST[name] - 0.2 - 0.35, 0.7, 0.1, 200, 1500)
whoosh(t_tilt - 0.1, 0.8, 0.22, 300, 2500)        # the floodlight swung up
whoosh(t_rel, 1.0, 0.16, 150, 1200)               # the shadows snap back under the feet

def boom(t0, g=1.0, dur=1.8):
    n = int(dur*SR); t = np.arange(n)/SR
    f = 80*np.exp(-t*1.6) + 30
    ph = 2*np.pi*np.cumsum(f)/SR
    s = np.sin(ph)*np.exp(-t/0.6) + lp(rng.normal(0, 1, n), 1500)*np.exp(-t/0.12)*0.8
    add(np.tanh(s*1.6)*0.8, t0, g)
boom(0.15, 0.6, 2.0)
boom(R.WT('02_palych', 'ДРУЗЬЯ?'), 0.5, 2.0)
boom(t_tilt + 0.1, 0.8, 2.0)
boom(t_eyes, 0.8, 2.2)
boom(t_drop + 0.2, 0.8, 2.2)
boom(R.LEND(R.LAST) + 0.6, 1.0, 2.4)
for t0, d in ((t_eyes - 1.0, 1.0), (R.LEND(R.LAST) - 0.4, 1.0)):
    n = int(d*SR); t = np.arange(n)/SR
    rs = (bp(rng.normal(0, 1, n), 300, 3000)*0.6 + np.sin(2*np.pi*233*t)*0.3 + np.sin(2*np.pi*247*t)*0.3)*(t/d)**3
    add(rs, t0, 0.28)

# the pull breaking: a hiss from the doorway, then a slither back into the dark
def hiss(t0, d, g):
    n = int(d*SR); t = np.arange(n)/SR
    add(bp(rng.normal(0, 1, n), 2500, 7000)*np.minimum(1, t/0.05)*np.exp(-t/(d*0.5)), t0, g)
hiss(t_rel + 0.05, 0.9, 0.12)
def slither(t0, d, g):
    n = int(d*SR); t = np.arange(n)/SR
    add(lp(rng.normal(0, 1, n), 700)*(0.5 + 0.5*np.sin(2*np.pi*1.6*t))**2*np.minimum(1, t/0.2)*np.minimum(1, (d - t)/0.3), t0, g)
slither(0.2, 2.5, 0.08)
slither(t_rel, 1.2, 0.09)
def step(t0, g, f=95, wet=0.4):
    n = int(0.2*SR); t = np.arange(n)/SR
    add(reverb(lp(rng.normal(0, 1, n), 900)*np.exp(-t/0.025) + np.sin(2*np.pi*f*t)*np.exp(-t/0.045), wet), t0, g)
for i in range(3): step(t_free + 0.2 + i*0.42, 0.16, 90, 0.4)      # Vovan steps back from the door
# the lamp's bracket creaks as it swings up
n = int(0.5*SR); tq = np.arange(n)/SR
add(np.sin(2*np.pi*np.cumsum(420 + 200*tq)/SR)*bp(rng.normal(0, 1, n), 300, 1800)*np.sin(np.pi*tq/0.5)*0.8, t_tilt - 0.05, 0.12)
# dozens of eyes: soft wet clicks across the ceiling
for i in range(26):
    n = int(0.05*SR); tq = np.arange(n)/SR
    add(reverb(bp(rng.normal(0, 1, n), 1500, 4000)*np.exp(-tq/0.01), 0.5), t_eyes + rng.uniform(0, 0.9), 0.05)
# peeling off the ceiling: stretching, tearing
for i in range(5):
    n = int(1.2*SR); tq = np.arange(n)/SR
    add(lp(rng.normal(0, 1, n), 500)*(tq/1.2)**2*(0.6 + 0.4*np.sin(2*np.pi*7*tq)), t_drop + 0.25*i, 0.07)
hum = np.tanh(3*np.sin(2*np.pi*100*tt))*0.5 + 0.3*np.sin(2*np.pi*300*tt)
mix += lp(hum, 1500)*0.012
for t0, g0 in ((ST['11_palych'], 0.10), (R.LEND(R.LAST) + 0.3, 0.14)):
    d = 2.0; n = int(d*SR); t = np.arange(n)/SR
    g = np.sin(2*np.pi*np.cumsum(70 - 15*t/d + 8*np.sin(2*np.pi*19*t))/SR)
    add(lp(np.tanh(g*4), 700)*np.sin(np.pi*t/d), t0, g0)

# ---- typewriter on end card ----
txt_n = len("ПРОДОЛЖЕНИЕ СЛЕДУЕТ…")
for i in range(txt_n):
    n = int(0.03*SR); s = hp(rng.normal(0, 1, n), 2000)*np.exp(-np.arange(n)/SR/0.005)
    add(s, END + 0.3 + i*1.2/txt_n, 0.18)

# ---- voices ----
voice_bus = np.zeros(N)
for L in T:
    sr, a = wavfile.read(f"vo/{L['file']}.wav")
    a = a.astype(np.float64)/32768
    a /= np.abs(a).max() + 1e-9
    g = 0.78
    if L['spk'] == 'narr':
        a = reverb(a, 0.2)
    elif L['spk'] == 'palych':   # from the dark corridor
        a = reverb(lp(a, 5000), 0.6); g = 0.92
    elif L['spk'] == 'girl':
        a = reverb(a, 0.15); g = 0.92
    else:
        a = reverb(a, 0.15); g = 0.9
    i = int(L['start']*SR); j = min(N, i + len(a))
    voice_bus[i:j] += a[:j-i]*g

venv = lp(np.abs(voice_bus), 8, 2)
duck = 1 - 0.5*np.clip(venv*6, 0, 1)
out = mix*duck + voice_bus
out = np.tanh(out*1.1)/np.tanh(1.1)
out /= np.abs(out).max()/0.95
st = np.stack([out, out], 1)
wavfile.write('mix.wav', SR, (st*32767).astype(np.int16))
print('ok', out.shape, END, DUR)
