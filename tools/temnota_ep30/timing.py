import numpy as np, json
from scipy.io import wavfile

FPS = 30
# Word timings: ElevenLabs scribe (eleven_scribe_v1) transcription of all takes of episode 30 (sped up x1.07 with atempo before transcription) (vo_raw/all.wav + offsets.json).
# Punctuation and the letter ё come from the script; the words themselves were checked against scribe one by one.
CHOSEN = [  # (out name, take, speaker, extra pause before, keywords, script)
    ("01_narr", "01_narr_a", "narr", 0.0, ["ТЁМНОЙ", "НЕ", "ВЫХОДИЛА."], "Девочка стояла в тёмной двери и махала им рукой. Но в свет не выходила."),
    ("02_vovan", "02_vovan_a", "vovan", 0.25, ["ЖИВАЯ!"], "Это она! Она живая! Гоша, я за ней!"),
    ("03_gosha", "03_gosha_a", "gosha", 0.15, ["СТОЙ,", "ПРОВОД!"], "Стой, Вован! Я не могу отпустить провод!"),
    ("04_girl", "04_girl_a", "girl", 0.4, ["ЗАМЁРЗЛА."], "Иди ко мне, Вован. Я так замёрзла."),
    ("05_narr", "05_narr_a", "narr", 0.35, ["ТЕНЬ", "ГОЛОВУ.", "СВИСТКУ"], "И тут её тень на полу подняла голову. Подползла к свистку у порога и толкнула его прямо к Вовану."),
    ("06_vovan", "06_vovan_a", "vovan", 0.3, ["СВИСТОК?", "СВИСТНУЛ?"], "Свисток? Она хочет, чтобы я свистнул?"),
    ("07_palych", "07_palych_a", "palych", 0.4, ["ПОЛОЖИ", "МЕСТО."], "Положи свисток, Вован. Положи на место."),
    ("08_gosha", "08_gosha_a", "gosha", 0.3, ["НЕ", "ПАЛЫЧА!"], "Это не её голос… Это голос Палыча!"),
    ("09_narr", "09_narr_a", "narr", 0.35, ["ОДНО.", "РАЗНЫХ", "МИГНУЛ."], "Оно было одно. Просто ходило в разных телах. Вован поднёс свисток к губам. Но прожектор вдруг мигнул."),
    ("10_gosha", "10_gosha_a", "gosha", 0.2, ["РАСХОДИТСЯ!", "НЕ", "УДЕРЖУ!"], "Вован! Провод расходится! Я его больше не удержу!"),
    ("11_narr", "11_narr_a", "narr", 0.4, ["ВСПЫШКОЙ", "БЛИЖЕ."], "И с каждой вспышкой девочка в двери стояла на шаг ближе."),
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
