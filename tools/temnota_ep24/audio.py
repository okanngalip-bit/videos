import numpy as np, json
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
T = json.load(open('timing.json'))
ST = {L['file']: L['start'] for L in T}
W = {(L['file'], w['w']): w['t'] for L in T for w in L['words']}
import render as R
fin = R.S('12_final')
END = R.END
DUR = R.DUR
N = int(SR*DUR)
rng = np.random.default_rng(24)
mix = np.zeros(N)
tt = np.arange(N)/SR
t_wh, t_pull2, t_run, t_turn, t_hit, t_back, t_off, t_pal = R.T_WH, R.T_PULL2, R.T_RUN, R.T_TURN, R.T_HIT, R.T_BACK, R.T_OFF, R.T_PAL
t_eyes = fin + 1.2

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
for (c, w, h) in [(1.0, 1.4, 0.8), (t_wh, 1.0, 0.9), (ST['04_palych'], 1.4, 1.0), (t_pull2, 1.6, 1.0), (t_hit, 1.0, 1.2), (t_off, 1.2, 1.2), (t_pal, 1.6, 1.2), (t_eyes, 1.4, 1.5)]:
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
mix += eerie*(smoothstep((tt - t_pal)/0.5)*(1 - smoothstep((tt - END)/0.4)))
# warm pad when his shadow comes back
pad = sum(np.sin(2*np.pi*f*tt) for f in (220, 277.2, 329.6))*0.012
mix += pad*smoothstep((tt - t_hit - 0.6)/1.0)*(1 - smoothstep((tt - ST['09_girl'])/0.8))

# ---- heartbeat ----
def beat(t0, g=1.0):
    n = int(0.25*SR); t = np.arange(n)/SR
    s = np.sin(2*np.pi*48*t)*np.exp(-t/0.06) + 0.6*np.sin(2*np.pi*40*(t-0.13))*np.exp(-np.maximum(0, t-0.13)/0.06)*(t > 0.13)
    add(lp(s, 200), t0, 0.5*g)
for a, b in ((0.6, t_wh - 0.2), (t_pull2, t_hit), (t_off - 0.3, END - 0.3)):
    t = a
    while t < b:
        beat(t, 0.7 + 0.5*(t-a)/(b-a)); t += max(0.40, 0.85 - (t-a)*0.06)

# ---- whooshes on scene changes ----
def whoosh(t0, d, g, f0=300, f1=3000):
    n = int(d*SR); t = np.arange(n)/SR
    env = np.sin(np.pi*t/d)**2
    add(bp(rng.normal(0, 1, n), f0, f1)*env, t0, g)
for name in [L['file'] for L in T[1:]]:
    whoosh(ST[name] - 0.2 - 0.35, 0.7, 0.1, 200, 1500)
whoosh(fin - 0.35, 0.7, 0.12, 200, 1500)

# ---- impacts ----
def boom(t0, g=1.0, dur=1.8):
    n = int(dur*SR); t = np.arange(n)/SR
    f = 80*np.exp(-t*1.6) + 30
    ph = 2*np.pi*np.cumsum(f)/SR
    s = np.sin(ph)*np.exp(-t/0.6) + lp(rng.normal(0, 1, n), 1500)*np.exp(-t/0.12)*0.8
    add(np.tanh(s*1.6)*0.8, t0, g)
boom(0.5, 0.5, 2.0)
boom(ST['04_palych'] - 0.2, 0.4, 2.0)
boom(t_pull2, 0.5, 2.0)
boom(t_hit, 0.8, 2.0)
boom(t_off + 0.4, 0.7, 2.0)
boom(t_eyes, 0.9, 2.4)
for t0, d in ((t_hit - 1.2, 1.2), (t_off - 0.8, 0.8), (t_eyes - 1.0, 1.0)):
    n = int(d*SR); t = np.arange(n)/SR
    rs = (bp(rng.normal(0, 1, n), 300, 3000)*0.6 + np.sin(2*np.pi*233*t)*0.3 + np.sin(2*np.pi*247*t)*0.3)*(t/d)**3
    add(rs, t0, 0.28)

def step(t0, g, f=95, wet=0.4):
    n = int(0.2*SR); t = np.arange(n)/SR
    add(reverb(lp(rng.normal(0, 1, n), 900)*np.exp(-t/0.025) + np.sin(2*np.pi*f*t)*np.exp(-t/0.045), wet), t0, g)
for k in range(6): step(t_run + 0.1 + k*0.27, 0.16, 95, 0.4)        # Gosha runs to the floodlight
for k in range(6): step(t_back + 0.1 + k*0.27, 0.15, 85, 0.4)       # Vovan runs back
for k in range(4): step(t_pal - 1.4 + k*0.55, 0.09, 75, 0.6)        # slow steps in the dark behind them
# drag: scraping on the floor while the arm pulls him
for a0, a1, g in ((0.3, ST['02_vovan'], 0.07), (t_pull2, t_hit, 0.11)):
    i, j = int(a0*SR), int(a1*SR)
    sc = bp(rng.normal(0, 1, j - i), 300, 1800)*(0.5 + 0.5*np.abs(np.sin(2*np.pi*1.7*tt[i:j])))
    mix[i:j] += sc*g*smoothstep((tt[i:j] - a0)/0.4)*(1 - smoothstep((tt[i:j] - a1 + 0.3)/0.3))
# ---- the whistle: a pea-whistle trill (it doesn't work this time) ----
d = 1.4; n = int(d*SR); t = np.arange(n)/SR
env = np.clip(t/0.03, 0, 1)*np.clip((d - t)/0.15, 0, 1)
ph = 2*np.pi*np.cumsum(2900 + 160*np.sin(2*np.pi*28*t))/SR
wh = (np.sin(ph) + 0.3*np.sin(2*ph))*(0.75 + 0.25*np.sin(2*np.pi*28*t))*env
add(reverb(wh, 0.5), t_wh, 0.32)
# ---- the floodlight turning: metal creak, then the hiss of the arm in the light ----
d = 1.2; n = int(d*SR); t = np.arange(n)/SR
cr = np.sin(2*np.pi*np.cumsum(300 + 120*np.sin(2*np.pi*3*t) + 40*rng.normal(0, 1, n))/SR)*np.sin(np.pi*t/d)
add(bp(cr, 200, 2500), t_turn, 0.08)
d = 1.5; n = int(d*SR); t = np.arange(n)/SR
add(hp(rng.normal(0, 1, n), 3000)*np.exp(-t/0.5)*np.clip(t/0.05, 0, 1), t_hit, 0.22)
# ---- the second floodlight dies: electric buzz and clunk ----
d = 0.9; n = int(d*SR); t = np.arange(n)/SR
bz = np.sign(np.sin(2*np.pi*100*t))*(np.sin(2*np.pi*11*t) > 0)*(1 - t/d)
add(lp(bz, 2500), t_off - 0.5, 0.06)
hum = np.tanh(3*np.sin(2*np.pi*100*tt))*0.5 + 0.3*np.sin(2*np.pi*300*tt) + 0.15*np.sin(2*np.pi*600*tt)
mix += lp(hum, 1500)*(1 - smoothstep((tt - t_off - 0.3)/0.2))*0.018
# ---- low growl ----
for t0, g0 in ((ST['04_palych'] + 1.5, 0.08), (t_pal, 0.12), (t_eyes, 0.14)):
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
    elif L['spk'] == 'palych':   # from the doorway / from the dark
        a = reverb(lp(a, 6000), 0.4); g = 0.85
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
