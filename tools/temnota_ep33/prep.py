import subprocess, json, glob, numpy as np
from scipy.io import wavfile
offs = {}; parts = []; t = 0.0; SR = 44100
for m in sorted(glob.glob('vo_raw/*.mp3')):
    if 'all' in m: continue
    k = m.split('/')[-1][:-4]
    subprocess.run(['ffmpeg','-v','error','-y','-i',m,'-af','atempo=1.07','-ar',str(SR),'-ac','1',f'vo_raw/{k}_f.wav'],check=True)
    sr, a = wavfile.read(f'vo_raw/{k}_f.wav')
    offs[k] = round(t, 4); parts += [a, np.zeros(int(1.0*SR), a.dtype)]; t += len(a)/SR + 1.0
    print(k, round(len(a)/SR,2))
wavfile.write('vo_raw/all.wav', SR, np.concatenate(parts))
json.dump(offs, open('vo_raw/offsets.json','w'), indent=0)
subprocess.run(['ffmpeg','-v','error','-y','-i','vo_raw/all.wav','-b:a','128k','vo_raw/all.mp3'],check=True)
