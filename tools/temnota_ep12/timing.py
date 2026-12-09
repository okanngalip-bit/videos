import numpy as np, json
from scipy.io import wavfile

FPS = 30
# Word timings come from ElevenLabs scribe transcription of the chosen take (seconds inside the clip).
# (file, start time in episode, speaker, [(word, t_in_clip)], keywords)
LINES = [
    ("01_narr", 1.2, "narr", [("Файер", 0.24), ("погас.", 0.64), ("И", 1.76), ("в", 1.88), ("подвале", 2.0), ("стало", 2.52), ("совсем", 2.84), ("темно.", 3.28)], ["ПОГАС.", "ТЕМНО."]),
    ("02_girl", 5.9, "girl", [("Подождите…", 0.08), ("у", 1.28), ("меня", 1.36), ("зажигалка.", 1.6)], ["ЗАЖИГАЛКА."]),
    ("03_gosha", 10.3, "gosha", [("Вован?", 0.38), ("Ты", 0.96), ("живой?", 1.16), ("Скажи", 2.0), ("что-нибудь.", 2.4)], ["ЖИВОЙ?"]),
    ("04_vovan", 14.1, "vovan", [("Холодно…", 0.32), ("Как", 1.52), ("будто", 1.76), ("меня…", 2.12), ("стало", 2.8), ("меньше.", 3.28)], ["ХОЛОДНО…", "МЕНЬШЕ."]),
    ("05_girl", 19.5, "girl", [("Ребята…", 0.24), ("у", 1.44), ("него", 1.52), ("нет", 1.84), ("тени.", 2.16)], ["НЕТ", "ТЕНИ."]),
    ("06_narr", 24.0, "narr", [("А", 0.08), ("тень", 0.24), ("Вована", 0.56), ("уже", 1.36), ("ползла", 1.68), ("по", 2.16), ("полу.", 2.4), ("Прямо", 3.2), ("к", 3.64), ("двери.", 3.72)], ["ПОЛЗЛА", "ДВЕРИ."]),
    ("07_gosha", 29.8, "gosha", [("Она", 0.08), ("к", 0.36), ("засову!", 0.44), ("Держи", 1.36), ("её!", 1.84)], ["ЗАСОВУ!"]),
    ("08_narr", 33.0, "narr", [("Тени", 0.227), ("не", 0.68), ("могут", 0.84), ("ничего", 1.28), ("трогать.", 1.76), ("Но", 2.8), ("эта…", 3.12), ("смогла.", 4.0)], ["ТРОГАТЬ.", "СМОГЛА."]),
    ("09_vovan", 43.0, "vovan", [("Она", 0.16), ("открыла", 0.48), ("им", 1.08), ("дверь.", 1.24)], ["ОТКРЫЛА", "ДВЕРЬ."]),
]


def envelope(path):
    sr, a = wavfile.read(path)
    a = a.astype(np.float32) / 32768.0
    hop = sr // FPS
    n = len(a) // hop
    env = np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2) + 1e-12) for i in range(n)])
    env = env / (env.max() + 1e-9)
    return env, len(a) / sr


def build():
    out = []
    for f, st, spk, words, keys in LINES:
        env, dur = envelope(f"vo/{f}.wav")
        out.append(dict(file=f, start=st, spk=spk, dur=dur, env=env.tolist(),
                        words=[dict(w=w.upper(), t=st + t, key=(w.upper() in keys)) for w, t in words]))
    json.dump(out, open("timing.json", "w"), ensure_ascii=False)
    for o in out:
        print(o["file"], round(o["start"], 2), round(o["start"] + o["dur"], 2), [(w["w"], round(w["t"], 2)) for w in o["words"]])


if __name__ == "__main__":
    build()
