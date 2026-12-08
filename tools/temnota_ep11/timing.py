import numpy as np, json
from scipy.io import wavfile

FPS = 30
# Word timings come from ElevenLabs scribe transcription of the chosen take (seconds inside the clip).
# (file, start time in episode, speaker, [(word, t_in_clip)], keywords)
LINES = [
    ("01_vovan", 5.8, "vovan", [("Гош…", 0.16), ("не", 0.96), ("двигайся.", 1.12), ("Твоя", 2.24), ("тень…", 2.64), ("смотрит", 3.28), ("на", 3.76), ("меня.", 3.84)], ["ТЕНЬ…", "СМОТРИТ"]),
    ("02_gosha", 11.0, "gosha", [("Да", 0.48), ("брось.", 0.72), ("Обычная", 1.6), ("тень.", 2.16), ("Смотри.", 2.8)], ["ОБЫЧНАЯ"]),
    ("03_girl", 16.4, "girl", [("Она", 0.08), ("опаздывает…", 0.52), ("на", 1.76), ("целую", 2.0), ("секунду.", 2.4)], ["ОПАЗДЫВАЕТ…", "СЕКУНДУ."]),
    ("04_narr", 20.4, "narr", [("А", 0.16), ("потом", 0.4), ("тень", 1.12), ("заговорила.", 1.44)], ["ЗАГОВОРИЛА."]),
    ("05_shadow", 23.6, "shadow", [("Вован…", 0.24), ("сколько", 1.44), ("батареек?", 2.04)], ["БАТАРЕЕК?"]),
    ("06_vovan", 28.1, "vovan", [("Мало…", 0.32), ("как", 1.2), ("всегда.", 1.36)], ["МАЛО…"]),
    ("07_girl", 30.5, "girl", [("Не", 0.16), ("отвечай", 0.32), ("ему!", 0.96)], ["НЕ", "ОТВЕЧАЙ"]),
    ("08_shadow", 32.9, "shadow", [("Спасибо,", 0.24), ("Вован.", 1.013), ("Теперь", 2.0), ("и", 2.44), ("твоя", 2.56), ("тень…", 3.12), ("моя.", 3.84)], ["ТЕНЬ…", "МОЯ."]),
    ("09_narr", 39.6, "narr", [("И", 0.08), ("тень", 0.28), ("Вована…", 0.6), ("медленно", 1.76), ("оторвалась", 2.36), ("от", 2.987), ("его", 3.12), ("ног.", 3.36)], ["ОТОРВАЛАСЬ"]),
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
