import numpy as np, json
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
DUR = 53.6
N = int(SR*DUR)
rng = np.random.default_rng(15)
mix = np.zeros(N)
tt = np.arange(N)/SR
T = json.load(open('timing.json'))
ST = {L['file']: L['start'] for L in T}
W = {(L['file'], w['w']): w['t'] for L in T for w in L['words']}
END = ST['09_palych'] + [L for L in T if L['file'] == '09_palych'][0]['dur'] + 0.1 + 2.6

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

t_rise = W[('04_narr', 'ПОДНЯЛАСЬ')]; t_should = W[('04_narr', 'ШИРОКИЕ')]; t_whistle = W[('04_narr', 'СВИСТОК')]
t_stuchit = W[('06_palych', 'СТУЧИТ')]; t_vstal = W[('07_narr', 'ВСТАЛ.')]; t_tall = W[('07_narr', 'ВЫСОКИЙ,')]
t_idite = W[('08_palych', 'ИДИТЕ')]; t_notme = [L for L in T if L['file'] == '09_palych'][0]['words'][2]['t']
fin = ST['09_palych'] + [L for L in T if L['file'] == '09_palych'][0]['dur'] + 0.1

# ---- drone / music ----
swell = np.ones(N)*0.55
for (c, w, h) in [(3.0, 2.0, 0.4), (t_should, 2.0, 0.8), (t_whistle, 1.0, 0.6), (t_stuchit, 1.0, 0.6), (t_tall, 1.2, 0.9),
                  (t_notme, 1.0, 0.8), (fin + 1.2, 1.2, 1.3)]:
    swell += h*np.exp(-((tt - c)/w)**2)
swell *= 1 - smoothstep((tt - END)/0.6)
swell *= smoothstep(tt/1.0)
drone = (np.sin(2*np.pi*55*tt) + 0.7*np.sin(2*np.pi*58.3*tt + 1) + 0.4*np.sin(2*np.pi*82.4*tt) + 0.25*np.sin(2*np.pi*110.5*tt*(1 + 0.002*np.sin(tt*0.7))))
drone *= 0.6 + 0.4*np.sin(2*np.pi*0.13*tt)
air = bp(rng.normal(0, 1, N), 200, 900)*0.6
mix += (drone*0.05 + air*0.05)*swell
# low tension pulse under the rising shadow and the doorway
tens = sum(np.sin(2*np.pi*f*tt*(1 + 0.004*np.sin(tt*2.3 + f))) for f in (146.8, 155.6))*0.014
tens *= (0.6 + 0.4*np.sin(2*np.pi*2.0*tt))*(smoothstep((tt - (t_rise - 1))/1.5)*(1 - smoothstep((tt - ST['05_vovan'])/0.8))
                                           + smoothstep((tt - ST['07_narr'])/1.5)*(1 - smoothstep((tt - END)/0.4)))
mix += tens
# sad music-box-ish chord while Palych's shadow speaks (false comfort)
chord = sum(np.sin(2*np.pi*f*tt*(1 + 0.003*np.sin(tt*1.7 + f))) for f in (220, 261.6, 329.6))*0.010
mix += chord*smoothstep((tt - ST['06_palych'])/1.0)*(1 - smoothstep((tt - (ST['07_narr'] - 0.3))/0.6))
eerie = np.sin(2*np.pi*(1244 + 15*np.sin(tt*2.1))*tt)*0.012
mask = smoothstep((tt - (t_should - 0.5))/1.0)*(1 - smoothstep((tt - ST['05_vovan'])/0.5)) + smoothstep((tt - ST['08_palych'])/1.5)*(1 - smoothstep((tt - END)/0.4))
mix += eerie*mask

# ---- heartbeat ----
def beat(t0, g=1.0):
    n = int(0.25*SR); t = np.arange(n)/SR
    s = np.sin(2*np.pi*48*t)*np.exp(-t/0.06) + 0.6*np.sin(2*np.pi*40*(t-0.13))*np.exp(-np.maximum(0, t-0.13)/0.06)*(t > 0.13)
    add(lp(s, 200), t0, 0.5*g)
for a, b in ((0.6, ST['04_narr']), (ST['07_narr'] + 0.5, END - 0.3)):
    t = a
    while t < b:
        beat(t, 0.7 + 0.5*(t-a)/(b-a)); t += max(0.42, 0.85 - (t-a)*0.05)

# ---- whooshes on scene changes ----
def whoosh(t0, d, g, f0=300, f1=3000):
    n = int(d*SR); t = np.arange(n)/SR
    env = np.sin(np.pi*t/d)**2
    add(bp(rng.normal(0, 1, n), f0, f1)*env, t0, g)
for name in ('02_gosha', '03_girl', '04_narr', '05_vovan', '06_palych', '07_narr', '08_palych', '09_palych'):
    whoosh(ST[name] - 0.2 - 0.35, 0.7, 0.1, 200, 1500)
whoosh(fin - 0.35, 0.7, 0.12, 200, 1500)

# ---- impact boom ----
def boom(t0, g=1.0, dur=1.8):
    n = int(dur*SR); t = np.arange(n)/SR
    f = 80*np.exp(-t*1.6) + 30
    ph = 2*np.pi*np.cumsum(f)/SR
    s = np.sin(ph)*np.exp(-t/0.6) + lp(rng.normal(0, 1, n), 1500)*np.exp(-t/0.12)*0.8
    add(np.tanh(s*1.6)*0.8, t0, g)
boom(t_should, 0.45, 1.6)
boom(t_whistle, 0.35, 1.4)
boom(t_tall, 0.6, 1.8)
boom(t_notme, 0.45, 1.6)
boom(fin + 1.2, 0.9, 2.4)

# ---- reverse swells before scares ----
for t0, d in ((t_should - 1.0, 1.0), (t_tall - 1.1, 1.1), (fin + 1.2 - 1.3, 1.3)):
    n = int(d*SR); t = np.arange(n)/SR
    rs = (bp(rng.normal(0, 1, n), 300, 3000)*0.6 + np.sin(2*np.pi*233*t)*0.3 + np.sin(2*np.pi*247*t)*0.3)*(t/d)**3
    add(rs, t0, 0.3)

# ---- the shadow peels off the floor and climbs the wall: a long wet drag ----
d = t_should + 0.6 - (t_rise - 0.3); n = int(d*SR); t = np.arange(n)/SR
add(lp(rng.normal(0, 1, n), 900)*(0.6 + 0.4*np.sin(2*np.pi*2.7*t))*np.sin(np.pi*t/d), t_rise - 0.3, 0.22)
add(bp(rng.normal(0, 1, n), 2500, 7000)*(0.5 + 0.5*np.sin(2*np.pi*1.1*t))*np.sin(np.pi*t/d), t_rise - 0.3, 0.04)

# ---- distant knocks on «стучит в двери» ----
def knock(t0, g):
    n = int(0.35*SR); t = np.arange(n)/SR
    s = lp(np.sin(2*np.pi*110*t)*np.exp(-t/0.05) + rng.normal(0, 1, n)*np.exp(-t/0.015)*0.6, 900)
    add(reverb(s, 0.6), t0, g)
for i in range(3):
    knock(t_stuchit + 0.15 + i*0.32, 0.35)

# ---- heavy footsteps in the corridor, then one step over the threshold ----
def step(t0, g):
    n = int(0.4*SR); t = np.arange(n)/SR
    s = lp(np.sin(2*np.pi*70*t)*np.exp(-t/0.07) + rng.normal(0, 1, n)*np.exp(-t/0.03)*0.5, 700)
    s += hp(rng.normal(0, 1, n), 2500)*np.exp(-t/0.02)*0.15   # grit under the sole
    add(reverb(s, 0.5), t0, g)
for i in range(4):
    step(ST['07_narr'] - 0.2 + i*0.62, 0.18 + 0.07*i)
step(fin + 1.15, 0.55)

# ---- a gym whistle from the doorway: thin and wrong, on the final shock ----
d = 1.1; n = int(d*SR); t = np.arange(n)/SR
f = 2900 + 60*np.sin(2*np.pi*38*t)
wh = np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1, t/0.04)*np.exp(-t/0.5) + hp(rng.normal(0, 1, n), 3000)*0.15*np.exp(-t/0.4)
add(reverb(wh, 0.5), fin + 1.2, 0.12)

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
    elif L['spk'] == 'palych':   # the shadow: hollow, close whisper
        a = reverb(a, 0.4); g = 0.85
    elif L['spk'] == 'door':     # the body in the doorway: further away
        a = reverb(lp(a, 5000), 0.45); g = 0.8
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
