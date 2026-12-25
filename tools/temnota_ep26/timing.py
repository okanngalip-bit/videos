import numpy as np, json
from scipy.io import wavfile

FPS = 30
# Word timings: ElevenLabs scribe (eleven_scribe_v1) transcription of all takes of episode 26 (sped up x1.07 with atempo before transcription) (vo_raw/all.wav + offsets.json).
# Punctuation and the letter ё come from the script; the words themselves were checked against scribe one by one.
CHOSEN = [  # (out name, take, speaker, extra pause before, keywords, script)
    ("01_narr", "01_narr_a", "narr", 0.0, ["БЕЛЫЕ", "ГЛАЗА."], "Из тени Гоши на полу смотрели белые глаза."),
    ("02_gosha", "02_gosha_a", "gosha", 0.6, ["ПОШЕВЕЛИТЬСЯ!"], "Ребята… Я не могу пошевелиться!"),
    ("03_girl", "03_girl_a", "girl", 0.3, ["СВЕТИ", "НОГИ!"], "Вован! Свети ему под ноги!"),
    ("04_narr", "04_narr_a", "narr", 0.3, ["ОПУСТИЛ", "ТЕНЬ"], "Вован опустил прожектор. Луч ударил прямо в тень Гоши."),
    ("05_gosha", "05_gosha_a", "gosha", 1.3, ["ОТПУСТИЛО!", "ДЕЛОСЬ?"], "Отпустило! Куда оно делось?"),
    ("06_girl", "06_girl_a", "girl", 0.6, ["ТЕМНЕЕ"], "Тихо. Где сейчас темнее всего?"),
    ("07_vovan", "07_vovan_a", "vovan", 0.5, ["ПРОЖЕКТОРОМ.", "ДОСТАЁТ."], "За самим прожектором. Туда свет не достаёт."),
    ("08_narr", "08_narr_a", "narr", 0.9, ["ЧЁРНАЯ", "РУКА."], "Из-за прожектора медленно вытянулась чёрная рука."),
    ("09_palych", "09_palych_a", "palych", 1.5, ["УМНИЦА,", "САМ"], "Умница, Вован. Свет не светит сам на себя."),
    ("10_narr", "10_narr_a", "narr", 0.6, ["СТЕКЛО"], "Рука легла прямо на стекло прожектора."),
    ("11_girl", "11_girl_a", "girl", 0.5, ["НЕТ!", "СВЕТ!"], "Нет! Только не свет!"),
    ("12_narr", "12_narr_a", "narr", 1.4, ["ТЕМНО."], "И в спортзале стало совсем темно."),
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
