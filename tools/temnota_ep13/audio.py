import numpy as np, json
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
DUR = 54.0
N = int(SR*DUR)
rng = np.random.default_rng(13)
mix = np.zeros(N)
tt = np.arange(N)/SR
T = json.load(open('timing.json'))
ST = {L['file']: L['start'] for L in T}
W = {(L['file'], w['w']): w['t'] for L in T for w in L['words']}
END = ST['13_vovan'] + 3.25
T_CLICK = ST['04_narr'] + 0.25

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

t_teni = W[('07_narr', 'ТЕНИ.')]; t_des = W[('07_narr', 'ДЕСЯТКИ.')]
t_legla = W[('09_narr', 'ЛЕГЛА')]
t_shup = ST['12_narr'] + 0.4; t_vup = ST['12_narr'] + 2.5
t_beg = W[('13_vovan', 'БЕГИТЕ!')]
t_blink = ST['04_narr'] + 2.35

# ---- drone / music ----
swell = np.ones(N)*0.5
for (c, w, h) in [(5.0, 2.0, 0.5), (T_CLICK, 0.8, 0.6), (t_teni, 1.5, 0.6), (t_des, 1.2, 0.8), (t_shup, 1.2, 0.9), (t_vup, 1.5, 1.0), (t_beg, 1.2, 1.2)]:
    swell += h*np.exp(-((tt - c)/w)**2)
warm = smoothstep((tt - (ST['10_vovan'] - 0.3))/0.6)*(1 - smoothstep((tt - ST['11_girl'])/0.5))
swell *= 1 - 0.5*warm
swell *= 1 - smoothstep((tt - END)/0.6)
swell *= smoothstep(tt/1.2)
drone = (np.sin(2*np.pi*55*tt) + 0.7*np.sin(2*np.pi*58.3*tt + 1) + 0.4*np.sin(2*np.pi*82.4*tt) + 0.25*np.sin(2*np.pi*110.5*tt*(1 + 0.002*np.sin(tt*0.7))))
drone *= 0.6 + 0.4*np.sin(2*np.pi*0.13*tt)
air = bp(rng.normal(0, 1, N), 200, 900)*0.6
mix += (drone*0.05 + air*0.05)*swell
# false relief: a soft (slightly detuned) warm chord while Vovan warms up
chord = sum(np.sin(2*np.pi*f*tt*(1 + 0.003*np.sin(tt*1.7 + f))) for f in (220, 277.2, 329.6))*0.012
mix += chord*warm
eerie = np.sin(2*np.pi*(1244 + 15*np.sin(tt*2.1))*tt)*0.012
mask = smoothstep((tt - (t_teni - 1.5))/1.5)*(1 - smoothstep((tt - ST['08_gosha'])/0.5)) + smoothstep((tt - ST['12_narr'])/1.5)*(1 - smoothstep((tt - END)/0.4))
mix += eerie*mask

# ---- many footsteps approaching in the dark (scene 1) ----
def step(t0, g=0.4, f=700):
    n = int(0.3*SR); t2 = np.arange(n)/SR
    s = lp(rng.normal(0, 1, n), f)*np.exp(-t2/0.03) + np.sin(2*np.pi*70*t2)*np.exp(-t2/0.05)
    add(reverb(s, 0.5), t0, g)
for feet in range(5):
    t = 1.6 + feet*0.21
    while t < ST['02_girl'] + 0.6:
        prog = (t - 1.6)/(ST['02_girl'] - 1.0)
        step(t + rng.uniform(-0.05, 0.05), 0.04 + 0.16*prog, 500 + 400*prog)
        t += rng.uniform(0.75, 1.0)

# ---- heartbeat ----
def beat(t0, g=1.0):
    n = int(0.25*SR); t = np.arange(n)/SR
    s = np.sin(2*np.pi*48*t)*np.exp(-t/0.06) + 0.6*np.sin(2*np.pi*40*(t-0.13))*np.exp(-np.maximum(0, t-0.13)/0.06)*(t > 0.13)
    add(lp(s, 200), t0, 0.5*g)
for a, b in ((ST['02_girl'], T_CLICK - 0.2), (ST['11_girl'], END - 0.3)):
    t = a
    while t < b:
        beat(t, 0.7 + 0.5*(t-a)/(b-a)); t += max(0.42, 0.85 - (t-a)*0.07)

# ---- whooshes on scene changes ----
def whoosh(t0, d, g, f0=300, f1=3000):
    n = int(d*SR); t = np.arange(n)/SR
    env = np.sin(np.pi*t/d)**2
    add(bp(rng.normal(0, 1, n), f0, f1)*env, t0, g)
for name in ('02_girl', '03_gosha', '05_vovan', '06_girl', '07_narr', '08_gosha', '09_narr', '10_vovan', '11_girl', '12_narr', '13_vovan'):
    whoosh(ST[name] - 0.2 - 0.35, 0.7, 0.1, 200, 1500)
whoosh(T_CLICK + 0.35 - 0.35, 0.7, 0.12, 200, 1500)

# ---- backpack rummage (zip + rustle) ----
n = int(1.7*SR); t = np.arange(n)/SR
add(bp(rng.normal(0, 1, n), 1200, 6000)*(0.4 + 0.6*np.abs(np.sin(2*np.pi*4.5*t)))*np.sin(np.pi*t/1.7), ST['03_gosha'] + 0.5, 0.06)
# ---- torch click + soft light swell ----
def click(t0, g=0.5):
    n = int(0.05*SR); s = hp(rng.normal(0, 1, n), 1500)*np.exp(-np.arange(n)/SR/0.006)
    add(s, t0, g)
click(T_CLICK - 0.02, 0.8)
n = int(1.2*SR); t = np.arange(n)/SR
add((np.sin(2*np.pi*880*t) + 0.5*np.sin(2*np.pi*1320*t))*np.exp(-t/0.5)*np.minimum(1, t/0.02)*0.04, T_CLICK, 1.0)

# ---- impact boom ----
def boom(t0, g=1.0, dur=1.8):
    n = int(dur*SR); t = np.arange(n)/SR
    f = 80*np.exp(-t*1.6) + 30
    ph = 2*np.pi*np.cumsum(f)/SR
    s = np.sin(ph)*np.exp(-t/0.6) + lp(rng.normal(0, 1, n), 1500)*np.exp(-t/0.12)*0.8
    add(np.tanh(s*1.6)*0.8, t0, g)
boom(t_blink, 0.3, 1.4)
boom(t_des, 0.45, 1.6)
boom(t_shup, 0.5, 1.8)
boom(t_vup, 0.75, 2.0)
boom(t_beg, 0.9, 2.4)

# ---- reverse swells before scares ----
for t0, d in ((t_blink - 1.1, 1.1), (t_des - 1.3, 1.3), (t_vup - 1.3, 1.3), (t_beg - 1.2, 1.2)):
    n = int(d*SR); t = np.arange(n)/SR
    rs = (bp(rng.normal(0, 1, n), 300, 3000)*0.6 + np.sin(2*np.pi*233*t)*0.3 + np.sin(2*np.pi*247*t)*0.3)*(t/d)**3
    add(rs, t0, 0.3)

# ---- whispers from the ring of shadows ----
n = int(6.0*SR); t = np.arange(n)/SR
w = bp(rng.normal(0, 1, n), 2500, 7000)*(0.5 + 0.5*np.sin(2*np.pi*1.3*t))*np.minimum(1, t/1.0)*np.minimum(1, (6.0 - t)/0.4)
add(w, ST['07_narr'] + 0.3, 0.045)

# ---- shadow crawling: wet scrape ----
d = 3.9; n = int(d*SR); t = np.arange(n)/SR
scr = lp(rng.normal(0, 1, n), 900)*(0.6 + 0.4*np.sin(2*np.pi*3.3*t))*np.sin(np.pi*t/d)
add(scr, ST['09_narr'] + 0.8, 0.22)
# attach: low soft thud
n = int(0.8*SR); t = np.arange(n)/SR
add(lp(np.sin(2*np.pi*45*t)*np.exp(-t/0.25), 150), t_legla + 0.6, 0.35)

# ---- arm jerk on the wall: cloth swish + bone creak ----
whoosh(t_vup + 0.05, 0.5, 0.25, 400, 3500)

# ---- torch flicker buzz at the end ----
n = int(0.7*SR); t = np.arange(n)/SR
buzz = np.sign(np.sin(2*np.pi*100*t))*0.3*(np.sin(2*np.pi*53/(2*np.pi)*t*6.28) > -0.2)
add(bp(buzz, 200, 3000), ST['13_vovan'] + 2.7, 0.08)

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
print('ok', out.shape, END)
