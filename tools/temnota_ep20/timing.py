import numpy as np, json
from scipy.io import wavfile

FPS = 30
# Word timings: ElevenLabs word alignment of the generated takes (vo_raw/words_align.json), cross-checked with an
# independent faster-whisper large-v3 transcription (transcribe.py -> vo_raw/words_whisper.json) and speech onsets.
CHOSEN = [  # (out name, take, speaker, extra pause before, keywords)
    ("01_narr", "01_narr_a", "narr", 0.0, ["ВВЕРХ.", "СУЩЕСТВО"]),
    ("02_girl", "02_girl_a", "girl", 0.3, ["ОТВЕСТИ", "ГЛАЗА!"]),
    ("03_gosha", "03_gosha_a", "gosha", 0.1, ["ПРИРОСЛИ!"]),
    ("04_narr", "04_narr_a", "narr", 0.3, ["ВОВАН.", "ТЕНИ."]),
    ("05_shadow", "05_shadow_a", "shadow", 0.3, ["ТЕНИ.", "СВЕТ,"]),
    ("06_vovan", "06_vovan_a", "vovan", 0.2, ["ПОГАСИТЬ", "СВЕТ?!"]),
    ("07_narr", "07_narr_a", "narr", 0.7, ["ЩЕЛЧОК.", "СПРЫГНУЛО"]),
    ("08_girl", "08_girl_a", "girl", 0.5, ["ОТПУСТИЛО!", "ВКЛЮЧАЙ"]),
    ("09_narr", "09_narr_a", "narr", 0.4, ["ПРОЖЕКТОРЫ", "ПУСТО."]),
    ("10_gosha", "10_gosha_c", "gosha", 0.3, ["ЕСТЬ", "ТЕНЬ!"]),
    ("11_vovan", "11_vovan_a", "vovan", 0.2, ["МОЯ?"]),
    ("12_girl", "12_girl_a", "girl", 0.4, ["ВОСЬМИ", "РУК."]),
]
T0 = 0.8   # first line start
GAP = 0.35 # silence between last word of a line and first word of next


def take_words(take, al):
    return [(w["text"], w["start"]) for w in al[take]]


def envelope(a, sr):
    hop = sr // FPS
    n = len(a) // hop
    env = np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2) + 1e-12) for i in range(n)])
    return env / (env.max() + 1e-9)


def build():
    al = json.load(open("vo_raw/words_align.json"))
    out, t, prev_end = [], T0, None
    for name, take, spk, pause, keys in CHOSEN:
        sr, a = wavfile.read(f"vo_raw/{take}.wav")
        wavfile.write(f"vo/{name}.wav", sr, a)
        words = take_words(take, al)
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
