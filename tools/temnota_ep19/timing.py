import numpy as np, json
from scipy.io import wavfile

FPS = 30
# Word timings: ElevenLabs scribe (eleven_scribe_v1) transcription of all takes, concatenated
# into one file (vo_raw/all.wav, 16 kHz, 1.8 s of silence between takes, offsets in vo_raw/offsets.json).
CHOSEN = [  # (out name, take, speaker, extra pause before, keywords)
    ("01_narr", "01_narr_a", "narr", 0.0, ["СПОРТЗАЛА", "СВИСТОК."]),
    ("02_gosha", "02_gosha_a", "gosha", 0.2, ["ПАРОЛЬ!", "БАТАРЕЕК?"]),
    ("03_narr", "03_narr_a", "narr", 0.4, ["ТИШИНА.", "СВИСТ,"]),
    ("04_vovan", "04_vovan_a", "vovan", 0.2, ["ПРОЖЕКТОРЫ!", "ДЁРГАЙ!"]),
    ("05_narr", "05_narr_a", "narr", 0.2, ["ЩЕЛЧОК!", "СВЕТОМ."]),
    ("06_gosha", "06_gosha_a", "gosha", 0.3, ["РАБОТАЕТ!", "НИКОГО."]),
    ("07_girl", "07_girl_a", "girl", 0.3, ["ТРИ", "ТЕНИ?"]),
    ("08_narr", "08_narr_a", "narr", 0.2, ["ТРЕТЬЯ", "СВИСТОК."]),
    ("09_vovan", "09_vovan_a", "vovan", 0.2, ["МОЯ", "ТЕНЬ!"]),
    ("10_narr", "10_narr_a", "narr", 0.2, ["РУКУ", "ПОТОЛОК."]),
    ("11_shadow", "11_shadow_a", "shadow", 0.3, ["НЕ", "ВВЕРХ."]),
]
T0 = 0.8   # first line start
GAP = 0.35 # silence between last word of a line and first word of next
FIX = {"двери.": "двери,", "Дергай!": "дёргай!", "нее": "неё", "нет.": "нет!", "вернулась.": "вернулась!"}  # transcript drops ё; the voice says it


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
