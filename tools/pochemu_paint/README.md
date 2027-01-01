Живописный формат (образец одобрен хозяином 01.01.2027).
Порядок: voice.py (паузы, words.json из scribe.json + take1.mp3) → картинки в img/NN.png → список S в render.py → `python3 render.py sheet out.jpg t1 t2 …` (проверка кадров) → audio.py → `bash make.sh OUT.mp4`.
Нужен opencv: `pip install --break-system-packages opencv-python-headless`. music.mp3 — постоянная тема. img/00.png — образец стиля и героя. primer.jpg — раскадровка готового ролика.
Картинки 01–12 в репозиторий не положены, для нового ролика рисуются свои.
