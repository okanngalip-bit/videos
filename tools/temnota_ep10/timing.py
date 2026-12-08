import numpy as np, json
from scipy.io import wavfile

FPS = 30
# (file, start time, speaker, text, keywords)
LINES = [
    ("01_vovan", 5.4, "vovan", "Гош… а ты где был, когда мы на склад шли?", ["ГДЕ", "БЫЛ"]),
    ("02_copy", 9.6, "copy", "С тобой. Как всегда.", ["КАК", "ВСЕГДА."]),
    ("03_girl", 14.4, "girl", "Отойди от него…", ["ОТОЙДИ"]),
    ("04_gosha_vent", 24.3, "gosha", "Вован… сколько батареек?", ["БАТАРЕЕК?"]),
    ("05_vovan_shout", 27.9, "vovan", "Мало… как всегда!", ["МАЛО…", "ВСЕГДА!"]),
    ("06_gosha", 35.6, "gosha", "Оно не копирует нас, Вован… Оно забирает тени. И потом ходит в них.", ["ЗАБИРАЕТ", "ТЕНИ.", "ХОДИТ"]),
    ("07_narr", 42.2, "narr", "Свою тень Гоша вернул. Но вернулась она… не одна.", ["НЕ", "ОДНА."]),
]


def envelope(path):
    sr, a = wavfile.read(path)
    a = a.astype(np.float32) / 32768.0
    hop = sr // FPS
    n = len(a) // hop
    env = np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2) + 1e-12) for i in range(n)])
    env = env / (env.max() + 1e-9)
    return env, len(a) / sr


def word_times(env, dur, words):
    voiced = env > 0.12
    # voiced segments
    segs = []
    i = 0
    while i < len(voiced):
        if voiced[i]:
            j = i
            while j < len(voiced) and (voiced[j] or (j+4 < len(voiced) and voiced[j:j+5].any())):
                j += 1
            segs.append((i / FPS, j / FPS))
            i = j
        else:
            i += 1
    total = sum(b - a for a, b in segs)
    weights = [len(w) + 2 for w in words]
    W = sum(weights)
    times = []
    acc = 0
    for w in weights:
        target = acc / W * total
        # map target voiced-time to real time
        t = segs[0][0]
        rem = target
        for a, b in segs:
            if rem <= b - a:
                t = a + rem
                break
            rem -= b - a
            t = b
        times.append(t)
        acc += w
    return times


def build():
    out = []
    for f, st, spk, text, keys in LINES:
        env, dur = envelope(f"vo/{f}.wav")
        words = text.upper().split()
        wt = word_times(env, dur, words)
        out.append(dict(file=f, start=st, spk=spk, dur=dur, env=env.tolist(),
                        words=[dict(w=w, t=st + t, key=(w in keys)) for w, t in zip(words, wt)]))
    json.dump(out, open("timing.json", "w"), ensure_ascii=False)
    for o in out:
        print(o["file"], round(o["start"], 2), round(o["start"] + o["dur"], 2), [(w["w"], round(w["t"], 2)) for w in o["words"]])


if __name__ == "__main__":
    build()
