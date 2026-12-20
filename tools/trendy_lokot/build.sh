R=../trendy_komary/render.py
{ echo '"""Тренды: «Почему удар локтем бьёт током». Фирменный плоский стиль канала."""'; sed -n '2,612p' $R; cat scenes.py; echo; sed -n '893,$p' $R; } > render.py
