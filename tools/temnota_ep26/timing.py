import numpy as np, json
from scipy.io import wavfile

FPS = 30
# Word timings: ElevenLabs scribe (eleven_scribe_v1) transcription of all takes of episode 25 (sped up x1.07 with atempo before transcription) (vo_raw/all.wav + offsets.json).
# Punctuation and the letter ё come from the script; the words themselves were checked against scribe one by one.
CHOSEN = [  # (out name, take, speaker, extra pause before, keywords, script)
    ("01_narr", "01_narr_a", "narr", 0.0, ["ТЕМНОТЕ.", "СПИНОЙ"], "Тело Палыча стояло в темноте. Прямо за спиной у ребят."),
    ("02_girl", "02_girl_a", "girl", 0.6, ["ПРОЖЕКТОР!"], "Гоша! Разворачивай прожектор!"),
    ("03_narr", "03_narr_a", "narr", 0.2, ["РВАНУЛ", "ТЁМНУЮ"], "Гоша рванул прожектор назад. Луч ударил в тёмную половину зала."),
    ("04_gosha", "04_gosha_a", "gosha", 1.0, ["ПУСТО…", "НЕТ!"], "Пусто… Его там нет!"),
    ("05_palych", "05_palych_a", "palych", 2.0, ["ТУТ,"], "Я тут, Гоша."),
    ("06_vovan", "06_vovan_a", "vovan", 0.4, ["ДВЕРИ!", "БЫСТРО?"], "Он в двери! Как он так быстро?"),
    ("07_girl", "07_girl_a", "girl", 0.4, ["ТЕМНОТЕ.", "ТЕМНО,"], "Он ходит по темноте. Где темно, там он и есть."),
    ("08_narr", "08_narr_a", "narr", 0.6, ["СВЕТ", "ИСЧЕЗЛО."], "Гоша навёл свет на дверь. И тело снова исчезло."),
    ("09_gosha", "09_gosha_a", "gosha", 1.1, ["ПРЯТАТЬСЯ?", "СВЕТЛО!"], "Ну и где ему теперь прятаться? Тут везде светло!"),
    ("10_palych", "10_palych_b", "palych", 1.2, ["НЕ", "НОГИ."], "Не везде, Гоша. Посмотри себе под ноги."),
    ("11_narr", "11_narr_a", "narr", 1.4, ["ТЕНИ", "БЕЛЫЕ", "ГЛАЗА."], "В тени Гоши на полу открылись белые глаза."),
]
SPLICE = {}
T0 = 0.8
GAP = 0.35


def norm(s): return ''.join(c for c in s.lower().replace('ё', 'е') if c.isalnum())


def envelope(a, sr):
    hop = sr // FPS
    n = len(a) // hop
    env = np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2) + 1e-12) for i in range(n)])
    return env / (env.max() + 1e-9)


def build():
    allw = [w for w in json.load(open("vo_raw/words_all.json"))["words"] if w["type"] == "word"]
    offs = json.load(open("vo_raw/offsets.json"))
    out, t, prev_end = [], T0, None
    for name, take, spk, pause, keys, script in CHOSEN:
        sr, a = wavfile.read(f"vo_raw/{take}_f.wav")
        o = offs[take]; d = len(a)/sr
        heard = [w for w in allw if o - 0.05 <= w["start"] < o + d + 0.1]
        sw = script.split()
        assert [norm(w["text"]) for w in heard] == [norm(w) for w in sw], (name, heard)
        words = [(s, max(0, w["start"] - o - 0.04)) for s, w in zip(sw, heard)]
        if name in SPLICE:
            at, gap = SPLICE[name]; i = int(at*sr)
            print('splice level', np.abs(a[i-400:i+400]).max())
            a = np.concatenate([a[:i], np.zeros(int(gap*sr), a.dtype), a[i:]])
            words = [(w, s + gap if s > at else s) for w, s in words]
        wavfile.write(f"vo/{name}.wav", sr, a)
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
