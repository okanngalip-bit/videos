import numpy as np, json
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
DUR = 52.6
N = int(SR*DUR)
rng = np.random.default_rng(16)
mix = np.zeros(N)
tt = np.arange(N)/SR
T = json.load(open('timing.json'))
ST = {L['file']: L['start'] for L in T}
W = {(L['file'], w['w']): w['t'] for L in T for w in L['words']}
L9 = [L for L in T if L['file'] == '09_palych'][0]
END = L9['start'] + L9['dur'] + 0.1 + 4.0
fin = L9['start'] + L9['dur'] + 0.1
t_shvat = W[('01_narr', 'СХВАТИЛ')]; t_derzhu = W[('02_vovan', 'ДЕРЖУ!')]; t_mign = W[('03_narr', 'МИГНУЛ')]
t_pogas = W[('03_narr', 'ПОГАС')]; t_chirk = W[('06_narr', 'ЧИРКНУЛ')]; t_ship = W[('06_narr', 'ЗАШИПЕЛА')]
t_skolz = W[('07_narr', 'СКОЛЬЗНУЛА')]; t_legla = W[('07_narr', 'ЛЕГЛА')]; t_poyav = W[('08_narr', 'ПОЯВИЛАСЬ')]
t_snova = W[('08_narr', 'СНОВА')]; t_begite = W[('09_palych', 'БЕГИТЕ!')]
back = fin + 2.2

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
for (c, w, h) in [(t_shvat, 1.2, 0.7), (t_pogas, 1.5, 0.9), (t_ship, 1.0, 0.8), (t_legla, 1.5, 0.8), (t_snova, 1.5, 0.6),
                  (back, 1.2, 1.3)]:
    swell += h*np.exp(-((tt - c)/w)**2)
swell *= 1 - smoothstep((tt - END)/0.6)
swell *= smoothstep(tt/1.0)
drone = (np.sin(2*np.pi*55*tt) + 0.7*np.sin(2*np.pi*58.3*tt + 1) + 0.4*np.sin(2*np.pi*82.4*tt) + 0.25*np.sin(2*np.pi*110.5*tt*(1 + 0.002*np.sin(tt*0.7))))
drone *= 0.6 + 0.4*np.sin(2*np.pi*0.13*tt)
air = bp(rng.normal(0, 1, N), 200, 900)*0.6
mix += (drone*0.05 + air*0.05)*swell
tens = sum(np.sin(2*np.pi*f*tt*(1 + 0.004*np.sin(tt*2.3 + f))) for f in (146.8, 155.6))*0.014
tens *= (0.6 + 0.4*np.sin(2*np.pi*2.0*tt))*(smoothstep(tt/2.0)*(1 - smoothstep((tt - ST['08_narr'])/0.8))
                                           + smoothstep((tt - back)/0.3)*(1 - smoothstep((tt - END)/0.4)))
mix += tens
# sad, warm chord when Palych is himself again
chord = sum(np.sin(2*np.pi*f*tt*(1 + 0.003*np.sin(tt*1.7 + f))) for f in (220, 261.6, 329.6))*0.011
mix += chord*smoothstep((tt - t_snova)/1.0)*(1 - smoothstep((tt - back)/0.3))
eerie = np.sin(2*np.pi*(1244 + 15*np.sin(tt*2.1))*tt)*0.012
mask = smoothstep((tt - t_pogas)/0.5)*(1 - smoothstep((tt - t_chirk)/0.5)) + smoothstep((tt - back)/0.5)*(1 - smoothstep((tt - END)/0.4))
mix += eerie*mask

# ---- heartbeat ----
def beat(t0, g=1.0):
    n = int(0.25*SR); t = np.arange(n)/SR
    s = np.sin(2*np.pi*48*t)*np.exp(-t/0.06) + 0.6*np.sin(2*np.pi*40*(t-0.13))*np.exp(-np.maximum(0, t-0.13)/0.06)*(t > 0.13)
    add(lp(s, 200), t0, 0.5*g)
for a, b in ((0.6, ST['02_vovan']), (t_pogas, ST['06_narr']), (back - 0.5, END - 0.3)):
    t = a
    while t < b:
        beat(t, 0.7 + 0.5*(t-a)/(b-a)); t += max(0.40, 0.85 - (t-a)*0.06)

# ---- whooshes on scene changes ----
def whoosh(t0, d, g, f0=300, f1=3000):
    n = int(d*SR); t = np.arange(n)/SR
    env = np.sin(np.pi*t/d)**2
    add(bp(rng.normal(0, 1, n), f0, f1)*env, t0, g)
for name in ('02_vovan', '03_narr', '04_gosha', '05_girl', '06_narr', '07_narr', '08_narr', '09_palych'):
    whoosh(ST[name] - 0.2 - 0.35, 0.7, 0.1, 200, 1500)
whoosh(fin - 0.35, 0.7, 0.12, 200, 1500)

# ---- impact boom ----
def boom(t0, g=1.0, dur=1.8):
    n = int(dur*SR); t = np.arange(n)/SR
    f = 80*np.exp(-t*1.6) + 30
    ph = 2*np.pi*np.cumsum(f)/SR
    s = np.sin(ph)*np.exp(-t/0.6) + lp(rng.normal(0, 1, n), 1500)*np.exp(-t/0.12)*0.8
    add(np.tanh(s*1.6)*0.8, t0, g)
boom(t_shvat, 0.45, 1.5)
boom(t_pogas, 0.5, 1.8)
boom(t_ship, 0.4, 1.4)
boom(t_legla, 0.45, 1.6)
boom(back + 0.1, 0.9, 2.4)

# ---- reverse swells before scares ----
for t0, d in ((t_pogas - 1.0, 1.0), (t_legla - 1.0, 1.0), (back + 0.1 - 1.3, 1.3)):
    n = int(d*SR); t = np.arange(n)/SR
    rs = (bp(rng.normal(0, 1, n), 300, 3000)*0.6 + np.sin(2*np.pi*233*t)*0.3 + np.sin(2*np.pi*247*t)*0.3)*(t/d)**3
    add(rs, t0, 0.3)

# ---- the shadow hisses in the flame ----
d = 1.3; n = int(d*SR); t = np.arange(n)/SR
add(hp(rng.normal(0, 1, n), 3000)*np.sin(np.pi*t/d)**0.5*(0.7 + 0.3*np.sin(2*np.pi*23*t)), t_ship - 0.05, 0.12)

# ---- torch blinks and dies; dead switch clicks ----
def click(t0, g):
    n = int(0.04*SR); s = bp(rng.normal(0, 1, n), 1500, 6000)*np.exp(-np.arange(n)/SR/0.006)
    add(s, t0, g)
for dt in (-0.05, 0.15, 0.4, 0.5):
    click(t_mign + dt, 0.18)
click(t_pogas - 0.1, 0.2); click(t_pogas + 0.15, 0.2)
for k in range(5):
    click(ST['04_gosha'] + 0.1 + k*0.45, 0.22)
d = 1.6; n = int(d*SR); t = np.arange(n)/SR
add(np.sin(2*np.pi*(4200 - 2600*t/d)*t)*np.exp(-t/0.7)*0.5, t_pogas, 0.02)

# ---- lighter: flint strikes, then the flame catches ----
for dt in (-0.15, 0.0, 0.15):
    n = int(0.06*SR); s = hp(rng.normal(0, 1, n), 2500)*np.exp(-np.arange(n)/SR/0.012)
    add(s, t_chirk + dt, 0.3)
d = 0.6; n = int(d*SR); t = np.arange(n)/SR
add(bp(rng.normal(0, 1, n), 300, 2000)*np.exp(-t/0.25), t_chirk + 0.25, 0.15)
d = END - t_chirk - 0.3; n = int(d*SR); t = np.arange(n)/SR
add(lp(rng.normal(0, 1, n), 600)*(0.7 + 0.3*np.sin(2*np.pi*3.3*t)), t_chirk + 0.3, 0.025)

# ---- the shadow slides across the floor ----
d = t_legla + 0.4 - t_skolz + 0.2; n = int(d*SR); t = np.arange(n)/SR
add(lp(rng.normal(0, 1, n), 900)*(0.6 + 0.4*np.sin(2*np.pi*2.7*t))*np.sin(np.pi*t/d), t_skolz - 0.1, 0.24)
# girl's shoes scrape while she is dragged
d = t_shvat + 0.1; n = int(d*SR); t = np.arange(n)/SR
add(bp(rng.normal(0, 1, n), 1500, 5000)*(0.5 + 0.5*np.sign(np.sin(2*np.pi*3.1*t)))*np.minimum(1, t/0.3), 0.0, 0.05)

# ---- distant gym whistle when he becomes himself ----
d = 1.1; n = int(d*SR); t = np.arange(n)/SR
f = 2900 + 60*np.sin(2*np.pi*38*t)
wh = np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1, t/0.04)*np.exp(-t/0.5) + hp(rng.normal(0, 1, n), 3000)*0.15*np.exp(-t/0.4)
add(reverb(wh, 0.5), t_snova + 0.3, 0.06)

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
    elif L['spk'] == 'palych':   # the real Palych speaking from the doorway
        a = reverb(lp(a, 6000), 0.35); g = 0.85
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
