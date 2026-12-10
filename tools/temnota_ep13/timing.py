import numpy as np, json
from scipy.io import wavfile

FPS = 30
# Word timings: ElevenLabs scribe (eleven_scribe_v1) transcription of the chosen takes.
# 01_narr_a was transcribed alone; the other takes were transcribed together in one file
# (vo_raw/all.wav, 1.8 s of silence between takes, offsets in vo_raw/offsets.json).
CHOSEN = [  # (out name, take, speaker, extra pause before, keywords)
    ("01_narr", "01_narr_a", "narr", 0.0, ["ПОГАСЛА.", "ГЛАЗ", "БЛИЖЕ."]),
    ("02_girl", "02_girl_a", "girl", 0.25, ["ШЕВЕЛИТЕСЬ."]),
    ("03_gosha", "03_gosha_a", "gosha", 0.15, ["ФОНАРИК."]),
    ("04_narr", "04_narr_a", "narr", 0.35, ["ЩЕЛЧОК", "ИСЧЕЗЛИ."]),
    ("05_vovan", "05_vovan_b", "vovan", 0.15, ["ДЕЛИСЬ?"]),
    ("06_girl", "06_girl_a", "girl", 0.1, ["ПОЛ."]),
    ("07_narr", "07_narr_a", "narr", 0.3, ["ТЕНИ.", "ХОЗЯЕВ.", "ДЕСЯТКИ."]),
    ("08_gosha", "08_gosha_a", "gosha", 0.15, ["ЗДЕСЬ."]),
    ("09_narr", "09_narr_a", "narr", 0.3, ["ТЕНЬ", "НОГИ."]),
    ("10_vovan", "10_vovan_a", "vovan", 0.3, ["ТЕПЛО."]),
    ("11_girl", "11_girl_a", "girl", 0.15, ["РУКУ!"]),
    ("12_narr", "12_narr_a", "narr", 0.2, ["ТЕНЬ", "СЛЕДОМ."]),
    ("13_vovan", "13_vovan_a", "vovan", 0.1, ["БЕГИТЕ!"]),
]
T0 = 0.8   # first line start
GAP = 0.25 # silence between last word of a line and first word of next

FIRST = [{"text": w, "start": s} for w, s in [("Зажигалка", 0.24), ("погасла.", 0.9), ("В", 2.06), ("темноте", 2.14), ("десятки", 3.1),
         ("глаз.", 3.66), ("И", 4.62), ("шаги…", 4.74), ("всё", 5.62), ("ближе.", 5.9)]]


def take_words(take, allw, offs):
    if take == "01_narr_a":
        return [(w["text"], w["start"]) for w in FIRST]
    s, a = wavfile.read(f"vo_raw/{take}.wav")
    o = offs[take]; d = len(a)/s
    return [(w["text"], round(w["start"] - o, 3)) for w in allw if w["type"] == "word" and w["text"] != "-" and o - 0.05 <= w["start"] < o + d]


def envelope(a, sr):
    hop = sr // FPS
    n = len(a) // hop
    env = np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2) + 1e-12) for i in range(n)])
    return env / (env.max() + 1e-9)


def build():
    allw = json.load(open("vo_raw/words_all.json"))["words"]
    offs = json.load(open("vo_raw/offsets.json"))
    out, t, prev_end = [], T0, None
    for name, take, spk, pause, keys in CHOSEN:
        sr, a = wavfile.read(f"vo_raw/{take}.wav")
        wavfile.write(f"vo/{name}.wav", sr, a)
        words = take_words(take, allw, offs)
        if prev_end is not None:
            t = prev_end + GAP + pause - words[0][1]
        a = a.astype(np.float32)/32768
        dur = len(a)/sr
        # last word end ~ time where the envelope finally falls
        env = envelope(a, sr)
        last = (np.nonzero(env > 0.06)[0].max() + 1)/FPS
        out.append(dict(file=name, start=round(t, 3), spk=spk, dur=dur, env=env.tolist(),
                        words=[dict(w=w.upper(), t=round(t + s, 3), key=(w.upper() in keys)) for w, s in words]))
        prev_end = t + last
    json.dump(out, open("timing.json", "w"), ensure_ascii=False)
    for o in out:
        print(o["file"], o["start"], round(o["start"] + o["dur"], 2), " ".join(f'{w["w"]}@{w["t"]:.2f}' for w in o["words"]))


if __name__ == "__main__":
    build()
