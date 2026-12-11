import numpy as np, json
from scipy.io import wavfile

FPS = 30
# Word timings: ElevenLabs scribe (eleven_scribe_v1) transcription of all takes, concatenated
# into one file (vo_raw/all.wav, 16 kHz, 1.8 s of silence between takes, offsets in vo_raw/offsets.json).
CHOSEN = [  # (out name, take, speaker, extra pause before, keywords)
    ("01_narr", "01_narr_a", "narr", 0.0, ["ФОНАРИКУ,", "СИЛ."]),
    ("02_gosha", "02_gosha_a", "gosha", 0.2, ["ДЕРЖИСЬ!", "РУКУ."]),
    ("03_vovan", "03_vovan_a", "vovan", 0.15, ["СИЛЬНЕЕ"]),
    ("04_narr", "04_narr_a", "narr", 0.3, ["ФОНАРИКЕ.", "ТЕНИ", "БЛИЖЕ."]),
    ("05_girl", "05_girl_a", "girl", 0.15, ["НОГИ,", "ТЕНЬ!"]),
    ("06_narr", "06_narr_a", "narr", 0.25, ["ЛУЧОМ", "ЗАШИПЕЛА", "СЪЁЖИЛАСЬ."]),
    ("07_vovan", "07_vovan_a", "vovan", 1.8, ["ОТПУСТИЛА.", "МОЯ."]),
    ("08_gosha", "08_gosha_a", "gosha", 0.15, ["ДЕЛАСЬ?"]),
    ("09_narr", "09_narr_a", "narr", 0.3, ["ИСЧЕЗЛА.", "ДЕВОЧКЕ", "СОБСТВЕННОЙ."]),
    ("10_girl", "10_girl_a", "girl", 0.35, ["ДВЕ", "ТЕНИ."]),
]
T0 = 0.8   # first line start
GAP = 0.25 # silence between last word of a line and first word of next
# 07_vovan_a opens with a 1.5 s gasp before «Отпустила», hence its larger pause
FIX = {"дернулся": "дёрнулся", "ее": "её"}  # transcript drops ё; the voice says it


def take_words(take, allw, offs):
    s, a = wavfile.read(f"vo_raw/{take}.wav")
    o = offs[take]; d = len(a)/s
    return [(FIX.get(w["text"], w["text"]), round(w["start"] - o, 3)) for w in allw
            if w["type"] == "word" and w["text"] != "-" and o - 0.05 <= w["start"] < o + d]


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
