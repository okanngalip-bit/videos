# local word-level transcription (faster-whisper), no ElevenLabs credits needed
import glob, json, numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
m=WhisperModel('large-v3',device='cpu',compute_type='int8')
R={}
for f in sorted(glob.glob('vo_raw/*_a.wav')):
    s,_=m.transcribe(resample_poly(wavfile.read(f)[1].astype(np.float32)/32768,160,441).astype(np.float32),language='ru',word_timestamps=True,beam_size=5)
    R[f[7:-4]]=[dict(text=w.word.strip(),start=round(w.start,3),end=round(w.end,3)) for g in s for w in g.words]
    print(f[7:-4],[(w['text'],w['start']) for w in R[f[7:-4]]],flush=True)
json.dump(R,open('vo_raw/words_whisper.json','w'),ensure_ascii=False)
