import numpy as np, json
from scipy.io import wavfile

FPS = 30
# Word timings: ElevenLabs scribe (eleven_scribe_v1) transcription of all takes (vo_raw/all.wav + offsets.json).
# Punctuation and the letter ё come from the script; the words themselves were checked against scribe one by one.
CHOSEN = [  # (out name, take, speaker, extra pause before, keywords, script)
    ("01_narr", "01_narr_a", "narr", 0.0, ["ТЕНЬ.", "ВОСЕМЬ", "ЕГО."], "За спиной Вована стояла тень. Восемь рук. И ни одной его."),
    ("02_vovan", "02_vovan_a", "vovan", 0.2, ["ПОШЕВЕЛИТЬСЯ!"], "Ребята… я не могу пошевелиться!"),
    ("03_narr", "03_narr_a", "narr", 0.2, ["ВВЕРХ", "ОТОРВАЛИСЬ"], "Тень поползла вверх по стене. И ноги Вована оторвались от пола."),
    ("04_girl", "04_girl_a", "girl", 0.4, ["ПОТОЛКУ!", "СВЕТ!"], "Оно тащит его к потолку! Гоша, гаси свет!"),
    ("05_narr", "05_narr_a", "narr", 0.1, ["РУБИЛЬНИКУ.", "РУКА"], "Гоша бросился к рубильнику. Но чёрная рука легла на рычаг первой."),
    ("06_gosha", "06_gosha_a", "gosha", 0.2, ["РЫЧАГ!"], "Не поддаётся! Оно держит рычаг!"),
    ("07_narr", "07_narr_a", "narr", 0.3, ["СВИСТОК"], "И тут девочка увидела на полу свисток Палыча."),
    ("08_vovan", "08_vovan_a", "vovan", 0.3, ["СВИСТИ!", "СКОРЕЕ!"], "Свисти! Свисти скорее!"),
    ("09_narr", "09_narr_a", "narr", 0.3, ["СВИСТ!", "РУХНУЛ"], "Резкий свист! Восемь рук разжались. И Вован рухнул на пол."),
    ("10_gosha", "10_gosha_a", "gosha", 0.8, ["БОИТСЯ", "СВИСТКА!"], "Сработало! Оно боится свистка!"),
    ("11_girl", "11_girl_a", "girl", 0.5, ["КТО-ТО"], "Тихо… В коридоре кто-то идёт."),
    ("12_palych", "12_palych_a", "palych", 1.1, ["СВИСТНУЛИ,", "ПОТЕРЯЛ."], "Спасибо, что свистнули, ребята. А то я вас потерял."),
]
SPLICE = {"09_narr": (1.40, 0.7)}     # room for the whistle blast: silence inserted between two sentences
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
        sr, a = wavfile.read(f"vo_raw/{take}.wav")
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
