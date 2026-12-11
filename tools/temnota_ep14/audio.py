import numpy as np, json
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
DUR = 52.5
N = int(SR*DUR)
rng = np.random.default_rng(14)
mix = np.zeros(N)
tt = np.arange(N)/SR
T = json.load(open('timing.json'))
ST = {L['file']: L['start'] for L in T}
W = {(L['file'], w['w']): w['t'] for L in T for w in L['words']}
END = ST['10_girl'] + 4.0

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

t_grab = W[('04_narr', 'СОМКНУЛИСЬ')]; t_jerk = W[('04_narr', 'ДЁРНУЛСЯ')]
t_wide = W[('04_narr', 'И')] - 0.15; t_blizhe = W[('04_narr', 'БЛИЖЕ.')]
t_hit = W[('06_narr', 'УДАРИЛ')]; t_hiss = W[('06_narr', 'ЗАШИПЕЛА')]
t_slide = W[('09_narr', 'СКОЛЬЗНУЛА')]; t_lie = W[('09_narr', 'ЛЕГЛА')]
t_two = W[('10_girl', 'ДВЕ')]

# ---- drone / music ----
swell = np.ones(N)*0.55
for (c, w, h) in [(3.0, 2.0, 0.4), (t_jerk, 1.0, 0.7), (t_blizhe, 1.5, 0.8), (t_hit, 1.0, 0.8), (t_lie, 1.5, 0.8), (t_two, 1.2, 1.2)]:
    swell += h*np.exp(-((tt - c)/w)**2)
calm = smoothstep((tt - (ST['07_vovan'] + 1.0))/0.6)*(1 - smoothstep((tt - ST['09_narr'])/0.8))
swell *= 1 - 0.45*calm
swell *= 1 - smoothstep((tt - END)/0.6)
swell *= smoothstep(tt/1.0)
drone = (np.sin(2*np.pi*55*tt) + 0.7*np.sin(2*np.pi*58.3*tt + 1) + 0.4*np.sin(2*np.pi*82.4*tt) + 0.25*np.sin(2*np.pi*110.5*tt*(1 + 0.002*np.sin(tt*0.7))))
drone *= 0.6 + 0.4*np.sin(2*np.pi*0.13*tt)
air = bp(rng.normal(0, 1, N), 200, 900)*0.6
mix += (drone*0.05 + air*0.05)*swell
# struggle: low pulsing string-like tension (scenes 1-4)
tens = sum(np.sin(2*np.pi*f*tt*(1 + 0.004*np.sin(tt*2.3 + f))) for f in (146.8, 155.6))*0.014
tens *= (0.6 + 0.4*np.sin(2*np.pi*2.0*tt))*smoothstep((tt - 0.5)/1.5)*(1 - smoothstep((tt - ST['05_girl'])/0.6))
mix += tens
# false relief while Vovan gets his hand back
chord = sum(np.sin(2*np.pi*f*tt*(1 + 0.003*np.sin(tt*1.7 + f))) for f in (220, 261.6, 329.6))*0.011
mix += chord*calm
eerie = np.sin(2*np.pi*(1244 + 15*np.sin(tt*2.1))*tt)*0.012
mask = smoothstep((tt - (t_wide - 0.5))/1.0)*(1 - smoothstep((tt - ST['05_girl'])/0.5)) + smoothstep((tt - ST['09_narr'])/1.5)*(1 - smoothstep((tt - END)/0.4))
mix += eerie*mask

# ---- heartbeat ----
def beat(t0, g=1.0):
    n = int(0.25*SR); t = np.arange(n)/SR
    s = np.sin(2*np.pi*48*t)*np.exp(-t/0.06) + 0.6*np.sin(2*np.pi*40*(t-0.13))*np.exp(-np.maximum(0, t-0.13)/0.06)*(t > 0.13)
    add(lp(s, 200), t0, 0.5*g)
for a, b in ((0.6, t_grab), (ST['09_narr'] + 1.0, END - 0.3)):
    t = a
    while t < b:
        beat(t, 0.7 + 0.5*(t-a)/(b-a)); t += max(0.42, 0.85 - (t-a)*0.06)

# ---- whooshes on scene changes ----
def whoosh(t0, d, g, f0=300, f1=3000):
    n = int(d*SR); t = np.arange(n)/SR
    env = np.sin(np.pi*t/d)**2
    add(bp(rng.normal(0, 1, n), f0, f1)*env, t0, g)
for name in ('02_gosha', '03_vovan', '04_narr', '05_girl', '06_narr', '08_gosha', '09_narr', '10_girl'):
    whoosh(ST[name] - 0.2 - 0.35, 0.7, 0.1, 200, 1500)
whoosh(ST['07_vovan'] - 0.1 - 0.35, 0.7, 0.1, 200, 1500)
whoosh(t_wide - 0.35, 0.7, 0.12, 200, 1500)

# ---- struggle: cloth strain + creak (scene 1, 3) ----
for t0, d in ((1.0, 4.8), (ST['03_vovan'], 2.8)):
    n = int(d*SR); t = np.arange(n)/SR
    add(bp(rng.normal(0, 1, n), 800, 4000)*(0.3 + 0.7*np.abs(np.sin(2*np.pi*1.15*t)))*np.sin(np.pi*t/d), t0, 0.035)

# ---- grab: plastic squeeze ----
n = int(0.25*SR); t = np.arange(n)/SR
add(bp(rng.normal(0, 1, n), 1500, 5000)*np.exp(-t/0.06), t_grab + 0.1, 0.25)

# ---- impact boom ----
def boom(t0, g=1.0, dur=1.8):
    n = int(dur*SR); t = np.arange(n)/SR
    f = 80*np.exp(-t*1.6) + 30
    ph = 2*np.pi*np.cumsum(f)/SR
    s = np.sin(ph)*np.exp(-t/0.6) + lp(rng.normal(0, 1, n), 1500)*np.exp(-t/0.12)*0.8
    add(np.tanh(s*1.6)*0.8, t0, g)
boom(t_jerk, 0.45, 1.5)
boom(t_wide + 0.15, 0.35, 1.5)
boom(t_hit, 0.6, 1.8)
boom(t_lie, 0.5, 1.8)
boom(t_two, 0.9, 2.4)

# ---- reverse swells before scares ----
for t0, d in ((t_jerk - 1.1, 1.1), (t_hit - 1.0, 1.0), (t_two - 1.3, 1.3)):
    n = int(d*SR); t = np.arange(n)/SR
    rs = (bp(rng.normal(0, 1, n), 300, 3000)*0.6 + np.sin(2*np.pi*233*t)*0.3 + np.sin(2*np.pi*247*t)*0.3)*(t/d)**3
    add(rs, t0, 0.3)

# ---- the ring of shadows slides in: many wet scrapes + whispers ----
d = 2.4; n = int(d*SR); t = np.arange(n)/SR
add(lp(rng.normal(0, 1, n), 1100)*(0.5 + 0.5*np.sin(2*np.pi*4.1*t))*np.sin(np.pi*t/d), t_wide + 0.2, 0.2)
add(bp(rng.normal(0, 1, n), 2500, 7000)*(0.5 + 0.5*np.sin(2*np.pi*1.3*t))*np.sin(np.pi*t/d), t_wide + 0.2, 0.05)

# ---- the hiss of the shrinking shadow ----
d = 1.8; n = int(d*SR); t = np.arange(n)/SR
hiss = hp(rng.normal(0, 1, n), 3000)*np.minimum(1, t/0.08)*np.exp(-t/0.7)*(0.7 + 0.3*np.sin(2*np.pi*13*t))
add(hiss, t_hiss, 0.16)

# ---- the shadow slides to the girl: scrape, soft thud when it lies down ----
d = t_lie + 0.6 - t_slide; n = int(d*SR); t = np.arange(n)/SR
add(lp(rng.normal(0, 1, n), 900)*(0.6 + 0.4*np.sin(2*np.pi*3.3*t))*np.sin(np.pi*t/d), t_slide - 0.2, 0.22)
n = int(0.8*SR); t = np.arange(n)/SR
add(lp(np.sin(2*np.pi*45*t)*np.exp(-t/0.25), 150), t_lie + 0.5, 0.35)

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
