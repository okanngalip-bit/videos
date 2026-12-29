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
rng = np.random.default_rng(30)
mix = np.zeros(N)
tt = np.arange(N)/SR
t_push, t_smile, t_blink, t_fl, t_dark, t_last = R.T_PUSH, R.T_SMILE, R.T_BLINK, R.T_FL, R.T_DARK, R.T_LAST
t_fin = t_last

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

# ---- drone / music ----
swell = np.ones(N)*0.55
for (c, w, h) in [(1.0, 1.4, 0.9), (R.T_LIFT, 1.6, 1.2), (t_smile, 1.6, 1.4), (t_blink, 1.0, 1.2), (t_fl, 1.6, 1.3), (ST['11_narr'] + 2, 2.0, 1.5)]:
    swell += h*np.exp(-((tt - c)/w)**2)
swell *= 1 - smoothstep((tt - END)/0.6)
swell *= smoothstep(tt/1.0)
drone = (np.sin(2*np.pi*55*tt) + 0.7*np.sin(2*np.pi*58.3*tt + 1) + 0.4*np.sin(2*np.pi*82.4*tt) + 0.25*np.sin(2*np.pi*110.5*tt*(1 + 0.002*np.sin(tt*0.7))))
drone *= 0.6 + 0.4*np.sin(2*np.pi*0.13*tt)
air = bp(rng.normal(0, 1, N), 200, 900)*0.6
mix += (drone*0.05 + air*0.05)*swell
tens = sum(np.sin(2*np.pi*f*tt*(1 + 0.004*np.sin(tt*2.3 + f))) for f in (146.8, 155.6))*0.014
tens *= (0.6 + 0.4*np.sin(2*np.pi*2.0*tt))*(smoothstep(tt/2.0)*(1 - smoothstep((tt - END)/0.4)))
mix += tens
eerie = np.sin(2*np.pi*(1244 + 15*np.sin(tt*2.1))*tt)*0.012
mix += eerie*(smoothstep((tt - t_smile)/0.5)*(1 - smoothstep((tt - END)/0.4)))

# ---- heartbeat ----
def beat(t0, g=1.0):
    n = int(0.25*SR); t = np.arange(n)/SR
    s = np.sin(2*np.pi*48*t)*np.exp(-t/0.06) + 0.6*np.sin(2*np.pi*40*(t-0.13))*np.exp(-np.maximum(0, t-0.13)/0.06)*(t > 0.13)
    add(lp(s, 200), t0, 0.5*g)
for a, b in ((0.6, ST['03_gosha']), (t_smile, END - 0.3)):
    t = a
    while t < b:
        beat(t, 0.7 + 0.5*(t-a)/(b-a)); t += max(0.40, 0.85 - (t-a)*0.06)

def whoosh(t0, d, g, f0=300, f1=3000):
    n = int(d*SR); t = np.arange(n)/SR
    env = np.sin(np.pi*t/d)**2
    add(bp(rng.normal(0, 1, n), f0, f1)*env, t0, g)
for name in [L['file'] for L in T[1:]]:
    whoosh(ST[name] - 0.2 - 0.35, 0.7, 0.1, 200, 1500)
whoosh(t_smile - 0.2, 0.6, 0.15, 300, 3000)

def boom(t0, g=1.0, dur=1.8):
    n = int(dur*SR); t = np.arange(n)/SR
    f = 80*np.exp(-t*1.6) + 30
    ph = 2*np.pi*np.cumsum(f)/SR
    s = np.sin(ph)*np.exp(-t/0.6) + lp(rng.normal(0, 1, n), 1500)*np.exp(-t/0.12)*0.8
    add(np.tanh(s*1.6)*0.8, t0, g)
boom(0.5, 0.5, 2.0)
boom(R.T_LIFT, 0.5, 2.0)
boom(t_smile, 0.9, 2.4)
boom(t_blink, 0.6, 2.0)
for a_, d_ in R.OFFS: boom(a_, 0.45, 1.6)
boom(t_last, 1.0, 2.4)
for t0, d in ((R.T_LIFT - 1.0, 1.0), (t_smile - 1.0, 1.0), (t_last - 1.0, 1.0)):
    n = int(d*SR); t = np.arange(n)/SR
    rs = (bp(rng.normal(0, 1, n), 300, 3000)*0.6 + np.sin(2*np.pi*233*t)*0.3 + np.sin(2*np.pi*247*t)*0.3)*(t/d)**3
    add(rs, t0, 0.28)
# electric crackle whenever sparks fly
for i in range(int(DUR*30)):
    tq = i/30
    if R.sparking(tq) and rng.random() < 0.7:
        n = int(0.04*SR); t = np.arange(n)/SR
        add(hp(rng.normal(0, 1, n), 2000)*np.exp(-t/0.006), tq + rng.uniform(0, 0.03), 0.22 + 0.2*rng.random())
# relay clicks when the light dies / comes back
prev = R.on(0)
for i in range(1, int(DUR*100)):
    cur = R.on(i/100)
    if (cur < 0.05) != (prev < 0.05):
        n = int(0.08*SR); t = np.arange(n)/SR
        add(lp(rng.normal(0, 1, n), 2500)*np.exp(-t/0.015) + np.sin(2*np.pi*90*t)*np.exp(-t/0.04), i/100, 0.25)
    prev = cur
# the shadow slithers across the floor, the whistle scrapes along
d = R.T_PUSH + 1.1 - R.T_CRAWL; n = int(d*SR); t = np.arange(n)/SR
add(lp(rng.normal(0, 1, n), 700)*(0.5 + 0.5*np.sin(2*np.pi*1.6*t))**2*np.minimum(1, t/0.6), R.T_CRAWL, 0.07)
n = int(1.1*SR); t = np.arange(n)/SR
add(bp(rng.normal(0, 1, n), 1500, 5000)*np.exp(-t/0.5), R.T_PUSH, 0.08)
def step(t0, g, f=95, wet=0.4):
    n = int(0.2*SR); t = np.arange(n)/SR
    add(reverb(lp(rng.normal(0, 1, n), 900)*np.exp(-t/0.025) + np.sin(2*np.pi*f*t)*np.exp(-t/0.045), wet), t0, g)
for a_, d_ in R.OFFS: step(a_ + 0.15, 0.16, 95, 0.5)          # her steps in the dark
step(t_dark + 0.2, 0.18, 95, 0.5)
hum = np.tanh(3*np.sin(2*np.pi*100*tt))*0.5 + 0.3*np.sin(2*np.pi*300*tt)
pw = np.array([R.power(i/100) for i in range(int(DUR*100) + 2)])
pw = np.interp(tt, np.arange(len(pw))/100, pw)
mix += lp(hum, 1500)*0.012*np.clip(pw, 0, 1.2)
for t0, g0 in ((t_smile, 0.12), (t_last, 0.14)):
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
    elif L['spk'] == 'palych':   # Palych's voice out of the girl in the doorway
        a = reverb(lp(a, 6000), 0.45); g = 0.92
    elif L['spk'] == 'girl':   # from the dark doorway
        a = reverb(lp(a, 5000), 0.5); g = 0.88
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
